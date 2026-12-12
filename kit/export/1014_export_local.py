#!/usr/bin/env python
"""Export the local-contrast one-detector network (361_w1_local_net.py OneDetNet, run as 371_infer_w1_local.py does:
347's pipeline with 361's network; METHODS "vbpc" of 853) and its shower head for the C++ port in the ilreco_ai plugin
(LocalNet.h/.cc on OneDetNet.h/.cc, NetBlocks.h/.cc, SafeTensors.h/.cc), and write the PyTorch reference the port is
checked against.

Weights file (--out, .safetensors): the layout of 1012_export_onedet.py (its writer), metadata type "local" with every
key of 1012's "onedet" plus: bias (0/1), bias_per_layer (1), patch (0/1), patch_centre (0/1), patch_bins (7),
patch_bin_cm, patch_energy_unit_gev, attention_layers. Tensors: the network's state_dict (with the block table
block_xy, block_patch and, with patch_centre, patch_centre.mean; without the two counters of the patch centring) and
the shower head's under "head.". Ported: the switches bias (one output per layer, the second form) and patch (with or
without patch_centre), on passes 1 or 2; refused: scalars, told_rich, rounds other than the base's, the other-event
column, the bias with one output shared by all layers.

Reference (--reference <343 file> --events N --ref-out <prefix>): 1012's reference run on 371's pipeline (347 with
361's network), float64 (pass gate; the 344, 347 and 361 modules' np.float32 mapped to float64) and float32
(production), the same files as 1012 (<prefix>.inputs.bin, <prefix>.ref.npz). Added to the .ref.npz: patch64, the
picture inputs (n x 147 per event, concatenated) of the first --patch-events events from the float64 network's own
patches(), which the C++ check compares input by input.

  python kit/export/1014_export_local.py \
      --model <run>/model.pt --head <head run>/head.pt --out <file>.safetensors \
      [--reference <343 file> --events 1000 --ref-out <prefix>]
"""
import argparse
import importlib.util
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


def load_371(name):
    """A fresh 347 module with a fresh 361 module as its network (what 371 does); the float64 run's modules read
    np.float32 as float64."""
    m = load(name, "347_infer_onedet.py")
    m.net = load(name + "_local", "361_w1_local_net.py")
    if name == "infer64":
        m.net.base.np = e1012._Numpy64()   # 344's functions, re-exported by 361, read their own module's np
    return m


e1012.load_347 = load_371   # 1012's reference() and export() now run 371's pipeline


def check_config(config):
    bad = [k for k in ("scalars", "told_rich", "other_class") if config.get(k)]
    if config.get("rounds", 0) not in (0, 2):
        bad.append(f"rounds {config['rounds']}")
    if config.get("bias") and not config.get("bias_per_layer"):
        bad.append("bias shared by all layers")
    if bad:
        raise SystemExit(f"not ported: {', '.join(bad)}")


def export(a):
    net = load_371("infer_export").net
    model, head, config = e1012.load_models(a.model, a.head, net)
    check_config(config)
    skip = ("patch_centre.hits", "patch_centre.calls")
    tensors = {k: v.detach().cpu().numpy() for k, v in model.state_dict().items() if k not in skip}
    tensors.update({"head." + k: v.detach().cpu().numpy() for k, v in head.state_dict().items()})
    assert all(v.dtype == np.float32 for v in tensors.values())
    base = net.base
    meta = dict(type="local", format_version=1, d_model=config["d_model"], n_layers=config["n_layers"], n_heads=config["n_heads"],
                d_ff=config["d_ff"], passes=config.get("passes", 1), radius_cm=repr(float(model.radius_cm)), other_class=0,
                geo_scale_cm=repr(float(base.GEO_SCALE_CM)), feedback_scale_gev=repr(float(base.SHOWER_MIN_GEV)),
                shower_min_gev=repr(float(base.SHOWER_MIN_GEV)), log_weight_w0=repr(float(base.LOG_WEIGHT_W0)),
                head_min_part=repr(float(base.HEAD_MIN_PART)), max_shower_hits=base.MAX_SHOWER_HITS,
                head_d=head.per_hit[0].weight.shape[0], head_token_size=7, head_global_size=4, head_outputs=6, assembly="plain",
                bias=int(bool(config.get("bias"))), bias_per_layer=int(bool(config.get("bias_per_layer"))),
                patch=int(bool(config.get("patch"))), patch_centre=int(bool(config.get("patch_centre"))),
                patch_bins=net.PATCH_BINS, patch_bin_cm=repr(float(net.PATCH_BIN_CM)), patch_energy_unit_gev=repr(float(net.ENERGY_UNIT_GEV)),
                attention_layers=model.n_attn,
                source_model=f"{a.model.parent.name}/{a.model.name}", source_head=f"{a.head.parent.name}/{a.head.name}")
    e1012.write_safetensors(a.out, tensors, meta)
    print(f"wrote {a.out}: {len(tensors)} tensors, {sum(v.size for v in tensors.values())} weights; "
          f"bias {meta['bias']} patch {meta['patch']} patch_centre {meta['patch_centre']} passes {meta['passes']}")


def patch_reference(a):
    """The float64 network's picture inputs of the first --patch-events events, appended to the .ref.npz."""
    m = load_371("infer64")
    m.np = e1012._Numpy64(); m.net.np = e1012._Numpy64()
    model, _, config = e1012.load_models(a.model, a.head, m.net)
    model.double()
    if not config.get("patch"):
        return
    data = m.net.load_npz(a.reference)
    data = {k: v.astype(np.float64) if v.dtype == np.float32 else v for k, v in data.items()}
    rows = []
    with torch.no_grad():
        for ev in m.net.events_of(data)[:a.patch_events]:
            if ev[1] == ev[0]:
                continue
            feat, pad, xy, _, _ = m.net.collate(data, [ev], "cpu")
            assert feat.dtype == torch.float64 and xy.dtype == torch.float64
            energy = feat[..., 2].exp() * (~pad)
            size = feat[..., 5] * 4.0 + pad * 4.0
            rows.append(model.patches(xy, size, energy, pad)[0].numpy())
    path = f"{a.ref_out}.ref.npz"
    out = dict(np.load(path)); out["patch64"] = np.concatenate(rows); out["patch_events"] = np.array(a.patch_events)
    np.savez(path, **out)
    print(f"added patch64: {len(out['patch64'])} hits of the first {a.patch_events} events")


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--model", type=Path, required=True)
    p.add_argument("--head", type=Path, required=True)
    p.add_argument("--out", type=Path, default=None, help="weights file to write (.safetensors)")
    p.add_argument("--reference", type=Path, default=None, help="343 file whose first --events events give the reference")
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
        e1012.reference(a)
        patch_reference(a)


if __name__ == "__main__":
    main()
