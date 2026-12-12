#!/usr/bin/env python
"""Export the one-detector network (344_onedet_net.py OneDetNet) and its shower head for the C++ port in the
ilreco_ai plugin (OneDetNet.h/.cc, SafeTensors.h/.cc), and write the PyTorch reference the port is checked against.

Weights file (--out, .safetensors; https://huggingface.co/docs/safetensors): an 8-byte little-endian header length,
a JSON header {"<name>": {"dtype": "F32", "shape": [...], "data_offsets": [begin, end]}, ..., "__metadata__": {...}}
padded with spaces to a multiple of 8 bytes, then the raw little-endian float32 data in header order. Written with
struct/json/numpy (no safetensors package). Tensors: the network's state_dict under its own names, the shower head's
under "head.". Metadata (all strings): type onedet, format_version 1, the network's sizes (d_model, n_layers, n_heads,
d_ff, passes, radius_cm, other_class), the constants of 344 the C++ reads (geo_scale_cm, feedback_scale_gev = the
second pass's S scale, shower_min_gev, log_weight_w0, head_min_part, max_shower_hits), the head's sizes (head_d,
head_token_size, head_global_size, head_outputs), assembly plain, and the source files (run folder/file name).

Reference (--reference <343 file> --events N --ref-out <prefix>): the first N events of the file
  <prefix>.inputs.bin   the C++ driver's input: int64 n_events, int64 offsets[n_events + 1], then per hit 12 float64
                        (6 features, x, y, z, t, E, detector), the file's single-precision values widened exactly
  <prefix>.ref.npz      the PyTorch outputs, twice: "64" = model, head and every numpy step of 344/347 in float64 (the
                        pass gate of the port: same function, double precision), "32" = 347 run_file unchanged (float32,
                        what production runs). Per run: ls<p> the log-shares per event (n x (n + 1), row-major,
                        concatenated), sh<p> one row per shower (event, centre, det, S, E, x, y, z, t, sE, sx, sy,
                        x_log, y_log, n hits), hits<p> one row per shower hit (shower row, hit index in the event, taken GeV).
The float64 run is 347 run_file itself, with the 344 and 347 modules' np.float32 mapped to float64 (a module-level
shim, nothing copied), the file's float32 arrays widened to float64, and the model and head in double.

  python kit/export/1012_export_onedet.py \
      --model <run>/model.pt --head <head run>/head.pt --out <file>.safetensors \
      [--reference <343 file> --events 1000 --ref-out <prefix>]
"""
import argparse
import importlib.util
import json
import struct
from pathlib import Path

import numpy as np
import torch

HERE = Path(__file__).resolve().parent
import sys as _sys; _sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from kitpaths import kit_file  # noqa: E402  the kit's scripts sit in several folders; kit_file finds a sibling by name


def load_347(name):
    """A fresh 347 module with its own 344 module (net)."""
    spec = importlib.util.spec_from_file_location(name, kit_file("347_infer_onedet.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


class _Numpy64:
    """numpy with float32 read as float64: the 344/347 code run in double precision without a copy of it."""
    float32 = np.float64

    def __getattr__(self, k):
        return getattr(np, k)


def write_safetensors(path, tensors, metadata):
    header, chunks, offset = {"__metadata__": {k: str(v) for k, v in metadata.items()}}, [], 0
    for name, arr in tensors.items():
        b = np.ascontiguousarray(arr, dtype="<f4").tobytes(order="C")
        header[name] = {"dtype": "F32", "shape": list(arr.shape), "data_offsets": [offset, offset + len(b)]}
        chunks.append(b); offset += len(b)
    text = json.dumps(header, separators=(",", ":")).encode()
    text += b" " * (-len(text) % 8)
    with open(path, "wb") as f:
        f.write(struct.pack("<Q", len(text))); f.write(text)
        for b in chunks:
            f.write(b)


def load_models(model_path, head_path, net):
    ck = torch.load(model_path, map_location="cpu")
    config = dict(ck["config"])
    if config.get("other_class"):
        raise SystemExit("the other-event column is not ported")
    if config.get("passes", 1) not in (1, 2):
        raise SystemExit(f"passes {config.get('passes')} is not ported")
    model = net.OneDetNet(**config); model.load_state_dict(ck["model"]); model.eval()
    hs = torch.load(head_path, map_location="cpu")["model"]
    head = net.ShowerHead(d=hs["per_hit.0.weight"].shape[0]); head.load_state_dict(hs); head.eval()
    return model, head, config


def export(a, net):
    model, head, config = load_models(a.model, a.head, net)
    tensors = {k: v.detach().cpu().numpy() for k, v in model.state_dict().items()}
    tensors.update({"head." + k: v.detach().cpu().numpy() for k, v in head.state_dict().items()})
    d_head = head.per_hit[0].weight.shape[0]
    meta = dict(type="onedet", format_version=1, d_model=config["d_model"], n_layers=config["n_layers"], n_heads=config["n_heads"],
                d_ff=config["d_ff"], passes=config.get("passes", 1), radius_cm=repr(float(model.radius_cm)), other_class=0,
                geo_scale_cm=repr(float(net.GEO_SCALE_CM)), feedback_scale_gev=repr(float(net.SHOWER_MIN_GEV)),
                shower_min_gev=repr(float(net.SHOWER_MIN_GEV)), log_weight_w0=repr(float(net.LOG_WEIGHT_W0)),
                head_min_part=repr(float(net.HEAD_MIN_PART)), max_shower_hits=net.MAX_SHOWER_HITS,
                head_d=d_head, head_token_size=7, head_global_size=4, head_outputs=6, assembly="plain",
                source_model=f"{a.model.parent.name}/{a.model.name}", source_head=f"{a.head.parent.name}/{a.head.name}")
    write_safetensors(a.out, tensors, meta)
    print(f"wrote {a.out}: {len(tensors)} tensors, {sum(v.size for v in tensors.values())} weights; passes {meta['passes']}")


def log_shares(m, model, data, batch=128):
    """The network's log-shares per event, n x (n + 1), as 347 event_shares batches them (without the exp)."""
    events = m.net.events_of(data)
    out = []
    with torch.no_grad():
        for b0 in range(0, len(events), batch):
            sl = events[b0:b0 + batch]
            feat, pad, xy, _, _ = m.net.collate(data, sl, "cpu")
            ls = model(feat, pad, xy).cpu().numpy().astype(np.float64)
            n_max = ls.shape[1]
            for k, (a, z) in enumerate(sl):
                n = z - a
                out.append(np.concatenate([ls[k, :n, :n], ls[k, :n, n_max:n_max + 1]], axis=1).ravel())
    return np.concatenate(out) if out else np.zeros(0)


def shower_rows(per_event, offsets):
    rows, hits = [], []
    for e, showers in enumerate(per_event):
        for s in showers:
            local = np.asarray(s["hits"]) - offsets[e]
            for i, t in zip(local, s["taken"]):
                hits.append((len(rows), int(i), float(t)))
            rows.append((e, s["centre"], s["det"], s["S"], s["E"], s["x"], s["y"], s["z"], s["t"], s["sE"], s["sx"], s["sy"],
                         s["x_log"], s["y_log"], len(local)))
    return np.array(rows, np.float64).reshape(-1, 15), np.array(hits, np.float64).reshape(-1, 3)


def reference(a):
    m32, m64 = load_347("infer32"), load_347("infer64")
    m64.net.np = _Numpy64()
    m64.np = _Numpy64()
    model32, head32, _ = load_models(a.model, a.head, m32.net)
    model64, head64, _ = load_models(a.model, a.head, m64.net)
    model64.double(); head64.double()
    data = m32.net.load_npz(a.reference)
    off = data["event_offsets"][:a.events + 1]
    data = dict(data, event_offsets=off)
    n_hits = int(off[-1])
    cols = np.concatenate([data["hit_feat"][:n_hits].astype(np.float64), data["hit_xy"][:n_hits].astype(np.float64),
                           data["hit_z"][:n_hits, None].astype(np.float64), data["hit_t"][:n_hits, None].astype(np.float64),
                           data["hit_E"][:n_hits, None].astype(np.float64), data["hit_key"][:n_hits, :1].astype(np.float64)], axis=1)
    with open(f"{a.ref_out}.inputs.bin", "wb") as f:
        f.write(struct.pack("<q", len(off) - 1)); f.write(off.astype("<i8").tobytes()); f.write(np.ascontiguousarray(cols, "<f8").tobytes())
    # the float64 run reads the file's float32 arrays widened (exact): numpy keeps float32 in mixed steps such as
    # float32 array - Python float (the shower head's dx, dy), which would leave single-precision rounding in it
    data64 = {k: v.astype(np.float64) if v.dtype == np.float32 else v for k, v in data.items()}
    out = dict(offsets=off)
    for p, m, model, head, d in (("64", m64, model64, head64, data64), ("32", m32, model32, head32, data)):
        out["ls" + p] = log_shares(m, model, d)
        per_event = m.run_file(model, head, d, "cpu", "plain")
        out["sh" + p], out["hits" + p] = shower_rows(per_event, off)
    np.savez(f"{a.ref_out}.ref.npz", **out)
    print(f"wrote {a.ref_out}.inputs.bin and .ref.npz: {len(off) - 1} events, {n_hits} hits, "
          f"{len(out['sh64'])} showers (float64), {len(out['sh32'])} (float32)")


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--model", type=Path, required=True)
    p.add_argument("--head", type=Path, required=True)
    p.add_argument("--out", type=Path, default=None, help="weights file to write (.safetensors)")
    p.add_argument("--reference", type=Path, default=None, help="343 file whose first --events events give the reference")
    p.add_argument("--events", type=int, default=1000)
    p.add_argument("--ref-out", type=Path, default=None, help="prefix of the reference files")
    p.add_argument("--threads", type=int, default=4)
    a = p.parse_args()
    torch.set_num_threads(a.threads)
    if a.out is None and a.reference is None:
        raise SystemExit("give --out and/or --reference")
    if a.out is not None:
        export(a, load_347("infer_export").net)
    if a.reference is not None:
        if a.ref_out is None:
            raise SystemExit("--reference needs --ref-out")
        reference(a)


if __name__ == "__main__":
    main()
