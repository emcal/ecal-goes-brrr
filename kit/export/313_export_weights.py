#!/usr/bin/env python
"""Export the ecal loop's network (310_ecal_net.py) for the AI factory of plugins/hgb_ecal_reco.

The format follows the extension of --out.
  .safetensors  the layout of the one-detector export (1012_export_onedet.py; read by EcalNet.cc through
                SafeTensors.h/.cc): the state_dict without the "offsets" buffer as F32 tensors, and metadata type
                ecalnet, format_version 1, d_model, n_layers (layer applications: a looped network applies its one
                layer `loop` times), n_heads, d_ff, looped (0/1), source_model. Form "block" without the other-event
                column only (what EcalNet.cc computes).
  other         a plain binary file the factory reads without a library: a text header line
                  "ECALNET v1 d_model n_layers n_heads d_ff n_tensors looped"
                then per tensor a text line "<name> <ndim> <dim0> [dim1]" followed by its float32 values (little
                endian, row-major).
With --random it writes a network with random weights (seeded) and no training, for the factory-against-PyTorch check.
With --reference <training file> it also writes the shares PyTorch gives for the first events of that file
(<out>.ref.npz), which 314_check_ai_factory.py compares with the factory's.

  python kit/export/313_export_weights.py --model <run dir>/model.pt --out <file>.ecalnet
  python kit/export/313_export_weights.py --model <run dir>/model.pt --out <file>.safetensors
  python kit/export/313_export_weights.py --random 7 --out random7.ecalnet
  python kit/export/313_export_weights.py --random 7 --loop 3 --out <file>.safetensors   (a looped random network)
"""
import argparse
import importlib.util
from pathlib import Path

import numpy as np
import torch

HERE = Path(__file__).resolve().parent
import sys as _sys; _sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from kitpaths import kit_file  # noqa: E402  the kit's scripts sit in several folders; kit_file finds a sibling by name
spec = importlib.util.spec_from_file_location("ecal_net", kit_file("310_ecal_net.py"))
net = importlib.util.module_from_spec(spec); spec.loader.exec_module(net)


def write_safetensors(path, tensors, metadata):
    """The writer of 1012_export_onedet.py (struct/json/numpy, no safetensors package)."""
    spec = importlib.util.spec_from_file_location("export_onedet", kit_file("1012_export_onedet.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    m.write_safetensors(path, tensors, metadata)


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--model", type=Path)
    p.add_argument("--random", type=int, default=None, help="seed of a random network instead of --model")
    p.add_argument("--loop", type=int, default=0, help="with --random: a looped network applying its one layer this many times")
    p.add_argument("--out", type=Path, required=True, help=".safetensors: the safetensors layout; any other name: ECALNET v1")
    a = p.parse_args()
    if a.random is not None:
        torch.manual_seed(a.random)
        config = dict(d_model=64, n_layers=3, n_heads=4, d_ff=128)
        if a.loop:
            config["loop"] = a.loop
        model = net.EcalNet(**config)
        with torch.no_grad():   # break the default initialisation's symmetries so every term of the forward pass counts
            for prm in model.parameters():
                prm.add_(0.1 * torch.randn_like(prm))
        torch.save({"model": model.state_dict(), "config": config}, a.out.with_suffix(".pt"))
    else:
        ck = torch.load(a.model, map_location="cpu")
        config = ck["config"]
        model = net.EcalNet(**config); model.load_state_dict(ck["model"])
    state = {k: v for k, v in model.state_dict().items() if k != "offsets"}
    if a.out.suffix == ".safetensors":
        if config.get("form", "block") != "block" or config.get("other_class"):
            raise SystemExit(f"form {config.get('form', 'block')}, other_class {config.get('other_class', False)}: not computed by EcalNet.cc")
        tensors = {k: v.detach().cpu().numpy() for k, v in state.items()}
        assert all(v.dtype == np.float32 for v in tensors.values()), "every tensor must be float32 (written exactly)"
        meta = dict(type="ecalnet", format_version=1, d_model=config["d_model"], n_layers=config.get("loop") or config["n_layers"],
                    n_heads=config["n_heads"], d_ff=config["d_ff"], looped=1 if config.get("loop") else 0,
                    source_model="random seed %d" % a.random if a.random is not None else f"{a.model.parent.name}/{a.model.name}")
        write_safetensors(a.out, tensors, meta)
        print(f"wrote {a.out}: {len(tensors)} tensors, {sum(v.size for v in tensors.values())} weights (safetensors)")
        return
    with open(a.out, "wb") as f:
        # n_layers is the number of layer applications: a looped network applies its one layer `loop` times
        layers = config.get("loop") or config["n_layers"]
        f.write(f"ECALNET v1 {config['d_model']} {layers} {config['n_heads']} {config['d_ff']} {len(state)} {1 if config.get('loop') else 0}\n".encode())
        for name, t in state.items():
            arr = t.detach().cpu().numpy().astype("<f4")
            f.write(f"{name} {arr.ndim} {' '.join(map(str, arr.shape))}\n".encode())
            f.write(arr.tobytes(order="C"))
    print(f"wrote {a.out}: {len(state)} tensors, {sum(v.numel() for v in state.values())} weights")


if __name__ == "__main__":
    main()
