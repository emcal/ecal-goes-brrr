#!/usr/bin/env python
"""Export the peeling network with the local input (386_train_peel_local.py PeelLocalNet, run as
387_infer_peel_local.py does: 375_infer_peel.py's loop with 386's network; METHODS "vpeelbpe36" and "vpeelbpte36" of
853) and its shower head for the C++ port in the ilreco_ai plugin (PeelReco.h/.cc on LocalNet.h/.cc, OneDetNet.h/.cc,
NetBlocks.h/.cc, SafeTensors.h/.cc), and write the PyTorch reference the port is checked against.

Weights file (--out, .safetensors): the layout of 1012_export_onedet.py (its writer), metadata type "peel_local",
format_version 1, d_model, n_layers, n_heads, d_ff, n_inputs (14), other_class 0, the constants of 365/375 the C++ reads
(geo_scale_cm, left_floor_gev, max_steps, stuck_gev, shower_min_gev = the stop and the shower threshold, score_min,
hit_min_part = the part of a step's energy a hit must give to belong to its shower), the switches (bias, patch,
patch_centre, from the names of the saved weights as 387 reads them), the picture's constants (patch_bins,
patch_bin_cm, patch_energy_unit_gev), the shower head's (log_weight_w0, head_min_part, max_shower_hits, head_d, ...).
Tensors: the network's state_dict (with the block table) and the shower head's under "head.".

Reference (--reference <343 file> --events N --ref-out <prefix>): <prefix>.inputs.bin as 1012 writes it, and
<prefix>.ref.npz with 375 run_file run twice, "64" (the 344, 361, 365, 375 and 386 modules' np.float32 mapped to
float64, the file's float32 arrays widened, model and head in double: the pass gate) and "32" (unchanged: production):
  sh<p>, hits<p>   one row per shower / shower hit, as 1012 (showers in the loop's order)
  st<p>            one row per active step: event, step, anchor, score, energy left before the step, energy taken
  tk<p>            the energy taken from every hit in every active step (n per row of st<p>, concatenated)
  patch64          the picture inputs (n x 196) of the first --patch-events events at the state before their second
                   step (the first when there is one step), from the float64 network's own patches()
  live_units       units of the picture branch's first layer that are on for at least one hit of those states (of 128)

  python kit/export/1015_export_peel.py \
      --model <run>/model.pt --head <head run>/head.pt --out <file>.safetensors \
      [--reference <343 file> --events 1000 --ref-out <prefix>]
"""
import argparse
import importlib.util
import struct
from pathlib import Path

import numpy as np
import torch

HERE = Path(__file__).resolve().parent
import sys as _sys; _sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from kitpaths import kit_file  # noqa: E402  the kit's scripts sit in several folders; kit_file finds a sibling by name


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, kit_file(file))
    module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    return module


e1012 = load("export_onedet", "1012_export_onedet.py")


def load_387(name, double=False):
    """A fresh 375 module (its own 365 and 344) and a fresh 386 module (its own 361); with double, every module's np
    reads np.float32 as float64."""
    infer = load(name, "375_infer_peel.py")
    mod = load(name + "_peel_local", "386_train_peel_local.py")
    if double:
        for m in (infer, infer.pl, infer.net, infer.infer, mod, mod.local, mod.local.base):
            m.np = e1012._Numpy64()
    return infer, mod


def load_models(infer, mod, model_path, head_path):
    c = torch.load(model_path, map_location="cpu")
    if c["config"].get("other_class"):
        raise SystemExit("the other-event column is not ported")
    switches = mod.switches_of(c["model"])
    model = mod.PeelLocalNet(**c["config"], **switches); model.load_state_dict(c["model"]); model.eval()
    head = infer.net.ShowerHead(); head.load_state_dict(torch.load(head_path, map_location="cpu")["model"]); head.eval()
    return model, head, c["config"], switches


def export(a):
    infer, mod = load_387("infer_export")
    model, head, config, sw = load_models(infer, mod, a.model, a.head)
    tensors = {k: v.detach().cpu().numpy() for k, v in model.state_dict().items() if k not in ("patch_centre.hits", "patch_centre.calls")}
    tensors.update({"head." + k: v.detach().cpu().numpy() for k, v in head.state_dict().items()})
    assert all(v.dtype == np.float32 for v in tensors.values())
    pl, net, local = infer.pl, infer.net, mod.local
    n_inputs = model.embed.weight.shape[1]
    assert n_inputs == net.N_FEAT + 5 + 3, "6 base features, 5 numbers of the state, 3 of the place"
    meta = dict(type="peel_local", format_version=1, d_model=config["d_model"], n_layers=config["n_layers"], n_heads=config["n_heads"],
                d_ff=config["d_ff"], n_inputs=n_inputs, other_class=0,
                geo_scale_cm=repr(float(net.GEO_SCALE_CM)), left_floor_gev=repr(float(pl.LEFT_FLOOR_GEV)), max_steps=pl.MAX_STEPS,
                stuck_gev=repr(float(pl.STUCK_GEV)), shower_min_gev=repr(float(net.SHOWER_MIN_GEV)), score_min=repr(float(infer.SCORE_MIN)),
                hit_min_part=repr(float(infer.FILE_MIN_PART)),
                bias=int(sw["bias"]), patch=int(sw["patch"]), patch_centre=int(sw["patch_centre"]),
                patch_bins=local.PATCH_BINS, patch_bin_cm=repr(float(local.PATCH_BIN_CM)), patch_energy_unit_gev=repr(float(local.ENERGY_UNIT_GEV)),
                log_weight_w0=repr(float(net.LOG_WEIGHT_W0)), head_min_part=repr(float(net.HEAD_MIN_PART)), max_shower_hits=net.MAX_SHOWER_HITS,
                head_d=head.per_hit[0].weight.shape[0], head_token_size=7, head_global_size=4, head_outputs=6,
                source_model=f"{a.model.parent.name}/{a.model.name}", source_head=f"{a.head.parent.name}/{a.head.name}")
    e1012.write_safetensors(a.out, tensors, meta)
    print(f"wrote {a.out}: {len(tensors)} tensors, {sum(v.size for v in tensors.values())} weights; bias {meta['bias']} patch {meta['patch']} "
          f"patch_centre {meta['patch_centre']}")


def recorded_run(infer, model, head, data, batch=128):
    """375 run_file with the loop's steps recorded: (per_event showers, list of (lefts per step, steps, batch start))."""
    record, orig = [], infer.pl.peel

    def peel(step, en, pad, max_steps=infer.pl.MAX_STEPS, on_stuck=None):
        lefts = []

        def step_rec(left, active):
            lefts.append(left.clone())
            return step(left, active)
        steps = orig(step_rec, en, pad, max_steps=max_steps, on_stuck=on_stuck)
        record.append((lefts, steps))
        return steps
    infer.pl.peel = peel
    per_event = infer.run_file(model, head, data, "cpu", batch=batch)
    infer.pl.peel = orig
    return per_event, record


def step_rows(record, events, batch):
    rows, taken = [], []
    for b, (lefts, steps) in enumerate(record):
        sl = events[b * batch:(b + 1) * batch]
        for s, ((t, score, anchor, active), left) in enumerate(zip(steps, lefts)):
            t, score, anchor, active, left = (v.cpu().numpy() for v in (t, score, anchor, active, left))
            for k in np.flatnonzero(active):
                n = sl[k][1] - sl[k][0]
                rows.append((b * batch + k, s, anchor[k], score[k], left[k, :n].astype(np.float64).sum(), t[k, :n].astype(np.float64).sum()))
                taken.append(t[k, :n].astype(np.float64))
    return np.array(rows, np.float64).reshape(-1, 6), (np.concatenate(taken) if taken else np.zeros(0))


def reference(a):
    i32, mod32 = load_387("infer32")
    i64, mod64 = load_387("infer64", double=True)
    model32, head32, _, _ = load_models(i32, mod32, a.model, a.head)
    model64, head64, _, _ = load_models(i64, mod64, a.model, a.head)
    model64.double(); head64.double()
    data = i32.net.load_npz(a.reference)
    off = data["event_offsets"][:a.events + 1]
    data = dict(data, event_offsets=off)
    n_hits = int(off[-1])
    cols = np.concatenate([data["hit_feat"][:n_hits].astype(np.float64), data["hit_xy"][:n_hits].astype(np.float64),
                           data["hit_z"][:n_hits, None].astype(np.float64), data["hit_t"][:n_hits, None].astype(np.float64),
                           data["hit_E"][:n_hits, None].astype(np.float64), data["hit_key"][:n_hits, :1].astype(np.float64)], axis=1)
    with open(f"{a.ref_out}.inputs.bin", "wb") as f:
        f.write(struct.pack("<q", len(off) - 1)); f.write(off.astype("<i8").tobytes()); f.write(np.ascontiguousarray(cols, "<f8").tobytes())
    data64 = {k: v.astype(np.float64) if v.dtype == np.float32 else v for k, v in data.items()}
    events = i32.net.events_of(data)
    out = dict(offsets=off)
    batch = 128
    with torch.no_grad():
        for p, infer, model, head, d in (("64", i64, model64, head64, data64), ("32", i32, model32, head32, data)):
            per_event, record = recorded_run(infer, model, head, d, batch)
            if p == "64":
                assert record[0][0][0].dtype == torch.float64, "the float64 run must peel in double"
            out["sh" + p], out["hits" + p] = e1012.shower_rows(per_event, off)
            out["st" + p], out["tk" + p] = step_rows(record, events, batch)
        # the picture inputs of the first events at the state before their second step (float64 network)
        if model64.use_patch:
            patches, live = [], np.zeros(128, bool)
            _, record = recorded_run(i64, model64, head64, {**data64, "event_offsets": off[:a.patch_events + 1]}, batch)
            lefts, steps = record[0]
            for k, (s0, s1) in enumerate(events[:a.patch_events]):
                n = s1 - s0
                if n == 0:
                    continue
                active = [bool(st[3][k]) for st in steps]
                s = 1 if len(active) > 1 and active[1] else 0
                feat, pad, xy, _, en = i64.net.collate(data64, [(s0, s1)], "cpu")
                left = lefts[s][k:k + 1, :n]
                energy = feat[..., 2].exp() * (~pad)
                pin = model64.patches(xy, feat[..., 5] * 4.0 + pad * 4.0, energy, left * (~pad), pad)
                patches.append(pin[0].numpy())
                live |= (model64.patch_net[0](pin)[0] > 0).any(0).numpy()
            out["patch64"] = np.concatenate(patches); out["patch_events"] = np.array(a.patch_events); out["live_units"] = np.array(int(live.sum()))
    np.savez(f"{a.ref_out}.ref.npz", **out)
    print(f"wrote {a.ref_out}.inputs.bin and .ref.npz: {len(off) - 1} events, {n_hits} hits, {len(out['sh64'])} showers and {len(out['st64'])} "
          f"steps (float64), {len(out['sh32'])} and {len(out['st32'])} (float32); picture units on: {out.get('live_units', 'no picture')}")


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--model", type=Path, required=True)
    p.add_argument("--head", type=Path, required=True)
    p.add_argument("--out", type=Path, default=None, help="weights file to write (.safetensors)")
    p.add_argument("--reference", type=Path, default=None, help="343 file (an open part) whose first --events events give the reference")
    p.add_argument("--events", type=int, default=1000)
    p.add_argument("--patch-events", type=int, default=50)
    p.add_argument("--ref-out", type=Path, default=None, help="prefix of the reference files")
    p.add_argument("--threads", type=int, default=4)
    a = p.parse_args()
    torch.set_num_threads(a.threads)
    if a.out is None and a.reference is None:
        raise SystemExit("give --out and/or --reference")
    if a.out is not None:
        export(a)
    if a.reference is not None:
        if a.ref_out is None:
            raise SystemExit("--reference needs --ref-out")
        if load("closed_check", "375_infer_peel.py").closed_part(a.reference):
            raise SystemExit(f"{a.reference.name}: a final part or the test split; refused")
        reference(a)


if __name__ == "__main__":
    main()
