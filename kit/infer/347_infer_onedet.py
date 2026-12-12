#!/usr/bin/env python
"""Showers of the one-detector method (Phase 7) for the ruler: share network -> assembly -> shower head, on files of 343.

One showers file per input file, in the format the ruler reads (tree "showers": run, event, sh{det, E, x, y, z, t,
sE, sx, sy, st, nblk}, lk{sh, hit, E}), written into the simulation task folder the input file was made from
(--campaign <pulled campaign folder>: <campaign>/<sample>/<task>/<--out-name>), where 404_campaign_inputs.py and the
zone and separation tools look for offline showers by name; or into --out-dir as <input name>.root. Steps, the same for every hit and every shower (steps.md):
  shares     the network's (--model) or the true ones (--oracle: the ceiling; the labels through the same assembly)
  assembly   --assembly plain (one threshold) or merge (plus the same-hits rule, a hand rule with its own row)
  photon     energy, position and their errors from the shower head (--head)
The shower's "det" field is the detector of its centre hit, written for bookkeeping; no step reads it.
--time-file writes network + assembly + head milliseconds per event on this machine (one CPU thread with --cpu).

  python kit/infer/347_infer_onedet.py --model <run>/model.pt --head <run>/head.pt --assembly plain \
      --campaign <campaign folder> --out-name ai-od1-s1.root <343 file> [...]
"""
import argparse
import importlib.util
import time
from pathlib import Path

import numpy as np
import torch

HERE = Path(__file__).resolve().parent
import sys as _sys; _sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from kitpaths import kit_file  # noqa: E402  the kit's scripts sit in several folders; kit_file finds a sibling by name
spec = importlib.util.spec_from_file_location("onedet", kit_file("344_onedet_net.py"))
net = importlib.util.module_from_spec(spec); spec.loader.exec_module(net)


def event_shares(model, data, device, batch=128):
    """Yields (a, z, shares (n, n + 1)) per event: the network's shares, or the true ones when model is None."""
    events = net.events_of(data)
    if model is None:
        for a, z in events:
            yield a, z, net.true_shares(data, a, z)
        return
    with torch.no_grad():
        for b0 in range(0, len(events), batch):
            sl = events[b0:b0 + batch]
            feat, pad, xy, _, _ = net.collate(data, sl, device)
            out = model(feat, pad, xy).exp().cpu().numpy()
            n_max = out.shape[1]
            for k, (a, z) in enumerate(sl):
                n = z - a
                yield a, z, np.concatenate([out[k, :n, :n], out[k, :n, n_max:n_max + 1]], axis=1)


def run_file(model, head, data, device, mode):
    """Showers per event: list of lists of dicts (E, x, y, z, t, sE, sx, sy, det, S, hits, taken)."""
    per_event, pending = [], []   # pending: (event index, shower, basics, tokens) of the file, for one head pass
    for a, z, shares in event_shares(model, data, device):
        E = data["hit_E"][a:z]; xy = data["hit_xy"][a:z]; feat = data["hit_feat"][a:z]
        showers = net.assemble(shares, E, mode) if z > a else []
        for sh in showers:
            b = net.shower_basics(sh, xy, data["hit_z"][a:z], data["hit_t"][a:z])
            sh.update(b, det=int(data["hit_key"][a + sh["centre"], 0]), hits=sh["hits"] + a)
            pending.append((sh, net.shower_tokens(dict(sh, hits=sh["hits"] - a), b, feat, xy)))
        per_event.append(showers)
    with torch.no_grad():
        for i in range(0, len(pending), 2048):
            chunk = pending[i:i + 2048]
            out = head(*net.collate_showers([t for _, t in chunk], device)).cpu().numpy()
            for (sh, _), o in zip(chunk, out):
                sig = np.exp(np.clip(o[3:], -7.0, 3.0))
                sh["E"] = float(sh["S"] * np.exp(o[0])); sh["x"] = float(sh["x_log"] + o[1]); sh["y"] = float(sh["y_log"] + o[2])
                sh["sE"] = float(sh["E"] * sig[0]); sh["sx"] = float(sig[1]); sh["sy"] = float(sig[2])
    return per_event


def write(path, data, per_event):
    import awkward as ak
    import uproot
    rec = data["hit_rec"]
    fields = {k: [] for k in ("det", "E", "x", "y", "z", "t", "sE", "sx", "sy", "st", "nblk")}
    links = {k: [] for k in ("sh", "hit", "E")}
    for showers in per_event:
        showers = sorted(showers, key=lambda s: -s["E"])
        for k in fields:
            fields[k].append([])
        for k in links:
            links[k].append([])
        for j, s in enumerate(showers):
            vals = dict(s, st=0.3 / np.sqrt(max(s["S"], 0.05)), nblk=len(s["hits"]))
            for k in fields:
                fields[k][-1].append(vals[k])
            for i, e in zip(s["hits"], s["taken"]):
                links["sh"][-1].append(j); links["hit"][-1].append(int(rec[i])); links["E"][-1].append(float(e))
    with uproot.recreate(path) as f:
        f["showers"] = {"run": data["run"], "event": data["event"], "sh": ak.zip({k: ak.Array(v) for k, v in fields.items()}),
                        "lk": ak.zip({k: ak.Array(v) for k, v in links.items()})}


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--model", type=Path, default=None)
    p.add_argument("--oracle", action="store_true", help="true shares in place of the network's (the ceiling)")
    p.add_argument("--head", type=Path, required=True)
    p.add_argument("--assembly", default="plain", choices=["plain", "merge"])
    p.add_argument("--out-dir", type=Path, default=None)
    p.add_argument("--campaign", type=Path, default=None, help="pulled campaign folder: showers go into its task folders")
    p.add_argument("--out-name", default="ai-od.root")
    p.add_argument("--cpu", action="store_true", help="one CPU thread (the time-per-event guard)")
    p.add_argument("--time-file", type=Path, default=None)
    p.add_argument("files", nargs="+", type=Path)
    a = p.parse_args()
    if a.oracle == (a.model is not None):
        raise SystemExit("give --model or --oracle")
    if a.cpu:
        torch.set_num_threads(1)
    device = "cuda" if torch.cuda.is_available() and not a.cpu else "cpu"
    model = None
    if a.model:
        c = torch.load(a.model, map_location=device)
        model = net.OneDetNet(**c["config"]).to(device); model.load_state_dict(c["model"]); model.eval()
    head = net.ShowerHead().to(device); head.load_state_dict(torch.load(a.head, map_location=device)["model"]); head.eval()
    if (a.out_dir is None) == (a.campaign is None):
        raise SystemExit("give --out-dir or --campaign")
    if a.out_dir:
        a.out_dir.mkdir(parents=True, exist_ok=True)
    seconds, events = 0.0, 0
    for path in a.files:
        data = net.load_npz(path)
        t0 = time.time()
        per_event = run_file(model, head, data, device, a.assembly)
        seconds += time.time() - t0; events += len(per_event)
        if a.campaign:   # <campaign>-<sample>-<task>.npz -> <campaign>/<sample>/<task>/<out name>
            sample, task = path.stem[len(a.campaign.name) + 1:].rsplit("-", 1)
            out = a.campaign / sample / task / a.out_name
        else:
            out = a.out_dir / (path.stem + ".root")
        write(out, data, per_event)
        print(f"{path.stem}: {sum(len(s) for s in per_event)} showers in {len(per_event)} events", flush=True)
    if a.time_file:
        a.time_file.write_text(f"ms_per_event: {1000 * seconds / max(events, 1):.3f}\nevents: {events}\ndevice: {device}\nthreads: {torch.get_num_threads()}\n")


if __name__ == "__main__":
    main()
