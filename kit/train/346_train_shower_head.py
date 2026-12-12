#!/usr/bin/env python
"""Train the shower head of the one-detector method (344_onedet_net.py ShowerHead, Phase 7): from an assembled shower
(its hits, taken energies and block properties) to the photon's energy and position, with their widths.

Training showers come from the TRUE shares through the plain assembly (344 assemble), so the head never sees which
network made a shower, and true shares and network shares pass through the same head at inference. A shower enters
when its centre hit is the centre hit of exactly one thrown photon that did not convert before the calorimeter.
Targets: ln(E_photon / S); the photon's straight line from its vertex, evaluated at the shower's plane z (the
taken-energy mean of its hits' face z), minus the shower's log-weighted centroid, in cm.
Split by generated file as everywhere: t%10 0-7 train, 8 validation, 9 never read here.

  python kit/train/346_train_shower_head.py --data <folder of 343 files> [--data ...] --out <run dir> --epochs 20 --seed 1
"""
import argparse
import importlib.util
import json
import random
import re
import time
from pathlib import Path

import numpy as np
import torch

HERE = Path(__file__).resolve().parent
import sys as _sys; _sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from kitpaths import kit_file  # noqa: E402  the kit's scripts sit in several folders; kit_file finds a sibling by name
spec = importlib.util.spec_from_file_location("onedet", kit_file("344_onedet_net.py"))
net = importlib.util.module_from_spec(spec); spec.loader.exec_module(net)


spec = importlib.util.spec_from_file_location("infer", kit_file("347_infer_onedet.py"))
infer = importlib.util.module_from_spec(spec); spec.loader.exec_module(infer)


def showers_of_file(data, model=None, device="cpu"):
    """[(tokens, globals, target (3,))] of one training file, from the true shares (model None) or from a share
    network's own shares (--model: the head then learns on showers as that network builds them, close pairs included)."""
    out = []
    ph = data["photons"]
    owners_of_centre = {}
    for row in ph:
        if row[8] >= 0:
            owners_of_centre.setdefault(int(row[8]), []).append(row)
    for a, z, shares in infer.event_shares(model, data, device):
        if z == a:
            continue
        E = data["hit_E"][a:z]; xy = data["hit_xy"][a:z]; hz = data["hit_z"][a:z]; ht = data["hit_t"][a:z]; feat = data["hit_feat"][a:z]
        for sh in net.assemble(shares, E, "plain"):
            owners = owners_of_centre.get(a + sh["centre"], [])
            if len(owners) != 1 or owners[0][9] != 0:
                continue
            _, Eg, fx, fy, fz, vx, vy, vz, _, _ = owners[0]
            b = net.shower_basics(sh, xy, hz, ht)
            f = (b["z"] - vz) / (fz - vz)   # along the photon's line: 1 at its face point
            target = np.array([np.log(Eg / sh["S"]), vx + (fx - vx) * f - b["x_log"], vy + (fy - vy) * f - b["y_log"]], np.float32)
            out.append((*net.shower_tokens(sh, b, feat, xy), target))
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--data", type=Path, action="append", required=True)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--epochs", type=int, default=20)
    p.add_argument("--batch", type=int, default=512)
    p.add_argument("--lr", type=float, default=1e-3)
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--max-files", type=int, default=0)
    p.add_argument("--model", type=Path, default=None, help="share network whose own showers train the head (default: showers from true shares)")
    p.add_argument("--truth-too", action="store_true", help="with --model: add the showers from true shares as well")
    a = p.parse_args()
    torch.manual_seed(a.seed); rng = random.Random(a.seed); np.random.seed(a.seed)
    device = "cuda" if torch.cuda.is_available() else "cpu"
    parts = {"train": [], "val": []}
    paths = [pth for folder in a.data for pth in sorted(folder.glob("*.npz"))][: a.max_files or None]
    model = None
    if a.model:
        c = torch.load(a.model, map_location=device)
        model = net.OneDetNet(**c["config"]).to(device); model.load_state_dict(c["model"]); model.eval()
    for pth in paths:
        k = int(re.search(r"-t(\d+)\.npz$", pth.name).group(1)) % 10
        if k <= 8:
            data = net.load_npz(pth)
            parts["train" if k <= 7 else "val"] += showers_of_file(data, model, device)
            if model is not None and a.truth_too:
                parts["train" if k <= 7 else "val"] += showers_of_file(data)
    print(f"{len(paths)} files: {len(parts['train'])} training showers, {len(parts['val'])} validation showers, device {device}", flush=True)
    head = net.ShowerHead().to(device)
    opt = torch.optim.AdamW(head.parameters(), lr=a.lr)
    sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, T_max=a.epochs)
    a.out.mkdir(parents=True, exist_ok=True)
    log = open(a.out / "head-train.log", "a")
    best = float("inf")

    def run(rows, train):
        tot, n = 0.0, 0
        order = list(range(len(rows)))
        if train:
            rng.shuffle(order)
        for i in range(0, len(order), a.batch):
            chunk = [rows[j] for j in order[i:i + a.batch]]
            tok, pad, glob = net.collate_showers([(t, g) for t, g, _ in chunk], device)
            target = torch.from_numpy(np.stack([t for _, _, t in chunk])).to(device)
            loss = net.head_loss(head(tok, pad, glob), target)
            if train:
                opt.zero_grad(); loss.backward(); torch.nn.utils.clip_grad_norm_(head.parameters(), 1.0); opt.step()
            tot += loss.item() * len(chunk); n += len(chunk)
        return tot / max(n, 1)

    for epoch in range(a.epochs):
        t0 = time.time(); head.train(); tr = run(parts["train"], True); sched.step()
        head.eval()
        with torch.no_grad():
            val = run(parts["val"], False)
        line = f"epoch {epoch} train {tr:.5f} val {val:.5f} showers {len(parts['train'])}/{len(parts['val'])} s {time.time() - t0:.0f}"
        print(line, flush=True); log.write(line + "\n"); log.flush()
        if val < best:
            best = val
            torch.save({"model": head.state_dict(), "epoch": epoch, "val": val}, a.out / "head.pt")
    (a.out / "head-config.json").write_text(json.dumps({"epochs": a.epochs, "lr": a.lr, "batch": a.batch, "seed": a.seed, "data": [str(d) for d in a.data],
                                                        "files": len(paths), "best_val": best, "selection": "one unconverted photon per centre hit",
                                                        "showers_from": str(a.model) if a.model else "true shares", "truth_too": a.truth_too}, indent=1))


if __name__ == "__main__":
    main()
