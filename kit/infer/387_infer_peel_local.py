#!/usr/bin/env python
"""Showers of variant v-peelbp (386_train_peel_local.py) for the ruler: 375_infer_peel.py with the network class of 386
in place of 365's. The arguments, the loop, the shower building, the shower head and the output are 375's; the
switches (bias, patch) are read from the names of the saved weights. Run by 351_p7_showers.sh with
INFER=387_infer_peel_local.py. Files of a final part or of the test split are refused (375).

  python kit/infer/387_infer_peel_local.py --model <run>/model.pt --head <head.pt> --assembly plain --out-dir <folder> <343 file> [...]
"""
import importlib.util
from pathlib import Path

import torch

HERE = Path(__file__).resolve().parent
import sys as _sys; _sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from kitpaths import kit_file  # noqa: E402  the kit's scripts sit in several folders; kit_file finds a sibling by name


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, kit_file(file))
    module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    return module


infer = load("infer_peel", "375_infer_peel.py")
mod = load("peel_local", "386_train_peel_local.py")


def load_model(path, device):
    c = torch.load(path, map_location=device)
    model = mod.PeelLocalNet(**c["config"], **mod.switches_of(c["model"])).to(device)
    model.load_state_dict(c["model"]); model.eval()
    return model


infer.load_model = load_model

if __name__ == "__main__":
    infer.main()
