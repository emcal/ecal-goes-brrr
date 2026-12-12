#!/usr/bin/env python
"""Showers of a local-contrast variant (361_w1_local_net.py; v-bias, v-patch, v-biaspatch, v-scalars) for the ruler.

347_infer_onedet.py with the network class of 361 in place of 344's: the arguments, the assembly, the shower head and
the output are 347's (the switches of the variant are read from model.pt's configuration). Run by 351_p7_showers.sh
with INFER=371_infer_w1_local.py.

  python kit/infer/371_infer_w1_local.py --model <run>/model.pt --head <head.pt> --assembly plain \
      --campaign <campaign folder> --out-name ai-v-bias-s1.root <343 file> [...]
"""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
import sys as _sys; _sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from kitpaths import kit_file  # noqa: E402  the kit's scripts sit in several folders; kit_file finds a sibling by name


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, kit_file(file))
    module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    return module


infer = load("infer_onedet", "347_infer_onedet.py")
infer.net = load("local_net", "361_w1_local_net.py")   # 344 with OneDetNet replaced; 347 builds net.OneDetNet(**config)

if __name__ == "__main__":
    infer.main()
