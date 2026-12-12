#!/usr/bin/env python
"""Showers of variant v-peel (Phase 7 campaign) for the ruler: the peeling loop of 365_train_peel.py -> shower head, on
files of 343. The arguments of 347; the files are written by 347.write.

Steps, the same for every hit and every shower (card v-peel.md):
  loop     365.peel: the network (--model) takes the photon of the brightest remaining hit, the hits lose its part,
           until under 0.05 GeV is left or 16 steps; --oracle puts the true answer of every step in the network's
           place (the ceiling of the form: true showers peeled through the same loop and shower building)
  showers  an object with a score of at least 0.5 and at least 0.05 GeV; its hits with their taken energies
           (hits that give under 0.1% of the object are left out of the file)
  photon   energy, position and errors from the shower head (--head), as 347
--assembly is accepted for 351 and must be "plain". Files of a final part or of the test split are refused unless
--allow-test is given (the final score on the test split).

  python kit/infer/375_infer_peel.py --model <run>/model.pt --head <head.pt> --assembly plain --out-dir <folder> <343 file> [...]
"""
import argparse
import importlib.util
import re
import time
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


pl = load("train_peel", "365_train_peel.py")
infer = load("infer_onedet", "347_infer_onedet.py")
net = pl.net
SCORE_MIN = 0.5      # an object below this score is no shower (no shower, or the rest of a shower taken before)
FILE_MIN_PART = 1e-3


def closed_part(path):
    name = Path(path).name; t = int(re.search(r"-t(\d+)\.npz$", name).group(1))
    if name.startswith("zone-val-"):
        return t >= 4
    if name.startswith(("p7-xpairs-", "p7-strip-")):
        return t % 5 == 4
    return t % 10 == 9


def run_file(model, head, data, device, batch=128, stats=None):
    """Showers per event in the form of 347.run_file. model None: the true answer in every step."""
    events = net.events_of(data)
    per_event = [[] for _ in events]; pending = []
    with torch.no_grad():
        for b0 in range(0, len(events), batch):
            sl = events[b0:b0 + batch]
            feat, pad, xy, tgt, en = net.collate(data, sl, device)
            on_stuck = None
            if model is None:
                state = list(pl.start_state(tgt, en))   # the books of the truth, kept in step with the loop's own remainder

                def step(left, active):
                    _, frac, score, col, _, _ = pl.truth_of(state[0], state[1])
                    state[0], state[1] = pl.book(state[0], state[1], state[2], left * frac * active[:, None], col)
                    return frac, score, left.argmax(1)

                def on_stuck(rows, hits):
                    state[0][rows, hits] = 0.0
            else:
                def step(left, active):
                    logit, score, anchor = model(feat, pad, xy, left)
                    return torch.sigmoid(logit), torch.sigmoid(score), anchor
            steps = pl.peel(step, en, pad, on_stuck=on_stuck)
            if stats is not None:
                stats["steps"] = stats.get("steps", 0) + sum(int(s[3].sum()) for s in steps); stats["events"] = stats.get("events", 0) + len(sl)
            for taken, score, anchor, active in steps:
                keep = (active & (score >= SCORE_MIN)).cpu().numpy()
                taken = taken.cpu().numpy()
                for k in np.flatnonzero(keep):
                    a, z = sl[k]; n = z - a
                    t = taken[k, :n]; idx = np.flatnonzero(t >= FILE_MIN_PART * t.sum())
                    if len(idx) == 0 or t[idx].sum() < net.SHOWER_MIN_GEV:   # the threshold on what the shower keeps
                        continue
                    # "centre" is bookkeeping (the detector field of the file): the hit that gives the shower most
                    sh = dict(centre=int(idx[np.argmax(t[idx])]), S=float(t[idx].sum()), hits=idx.astype(np.int64), taken=t[idx].astype(np.float32))
                    b = net.shower_basics(sh, data["hit_xy"][a:z], data["hit_z"][a:z], data["hit_t"][a:z])
                    tokens = net.shower_tokens(sh, b, data["hit_feat"][a:z], data["hit_xy"][a:z])
                    sh.update(b, det=int(data["hit_key"][a + sh["centre"], 0]), hits=sh["hits"] + a)
                    per_event[b0 + k].append(sh); pending.append((sh, tokens))
        for i in range(0, len(pending), 2048):
            chunk = pending[i:i + 2048]
            out = head(*net.collate_showers([t for _, t in chunk], device)).cpu().numpy()
            for (sh, _), o in zip(chunk, out):
                sig = np.exp(np.clip(o[3:], -7.0, 3.0))
                sh["E"] = float(sh["S"] * np.exp(o[0])); sh["x"] = float(sh["x_log"] + o[1]); sh["y"] = float(sh["y_log"] + o[2])
                sh["sE"] = float(sh["E"] * sig[0]); sh["sx"] = float(sig[1]); sh["sy"] = float(sig[2])
    return per_event


def load_model(path, device):
    c = torch.load(path, map_location=device)
    model = pl.PeelNet(**c["config"]).to(device); model.load_state_dict(c["model"]); model.eval()
    return model


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--model", type=Path, default=None)
    p.add_argument("--oracle", action="store_true", help="the true answer of every step in the network's place (the ceiling)")
    p.add_argument("--head", type=Path, required=True)
    p.add_argument("--assembly", default="plain", choices=["plain"])
    p.add_argument("--out-dir", type=Path, default=None)
    p.add_argument("--campaign", type=Path, default=None)
    p.add_argument("--out-name", default="ai-vpeel.root")
    p.add_argument("--cpu", action="store_true")
    p.add_argument("--time-file", type=Path, default=None)
    p.add_argument("--allow-test", action="store_true",
                   help="also run on test-split files (task number ending in 9); the program kept them closed while it chose its designs")
    p.add_argument("files", nargs="+", type=Path)
    a = p.parse_args()
    if a.oracle == (a.model is not None):
        raise SystemExit("give --model or --oracle")
    if (a.out_dir is None) == (a.campaign is None):
        raise SystemExit("give --out-dir or --campaign")
    for path in a.files:
        if closed_part(path) and not a.allow_test:
            raise SystemExit(f"{path.name}: a final part or the test split; refused")
    if a.cpu:
        torch.set_num_threads(1)
    device = "cuda" if torch.cuda.is_available() and not a.cpu else "cpu"
    model = load_model(a.model, device) if a.model else None
    head = net.ShowerHead().to(device); head.load_state_dict(torch.load(a.head, map_location=device)["model"]); head.eval()
    if a.out_dir:
        a.out_dir.mkdir(parents=True, exist_ok=True)
    seconds, events, stats = 0.0, 0, {}
    for path in a.files:
        data = net.load_npz(path)
        t0 = time.time()
        per_event = run_file(model, head, data, device, stats=stats)
        seconds += time.time() - t0; events += len(per_event)
        if a.campaign:
            sample, task = path.stem[len(a.campaign.name) + 1:].rsplit("-", 1)
            out = a.campaign / sample / task / a.out_name
        else:
            out = a.out_dir / (path.stem + ".root")
        infer.write(out, data, per_event)
        print(f"{path.stem}: {sum(len(s) for s in per_event)} showers in {len(per_event)} events", flush=True)
    if a.time_file:
        a.time_file.write_text(f"ms_per_event: {1000 * seconds / max(events, 1):.3f}\nevents: {events}\ndevice: {device}\nthreads: {torch.get_num_threads()}\n"
                               f"steps_per_event: {stats.get('steps', 0) / max(stats.get('events', 1), 1):.2f}\n")


if __name__ == "__main__":
    main()
