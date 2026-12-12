#!/usr/bin/env python
"""Run the ecal loop's network on training files and write showers files the ruler scores (offline route of AI).

For each training file (301_make_training.py) of a sample task, the network gives every hit its shares, the shower
assembly of 310_ecal_net.py makes the showers, and a showers file in the form of 210_ilreco_offline.py is written
(tree "showers": run, event, sh_*, lk_* with record hit indices), next to the task's event record. The AI factory of
plugins/hgb_ecal_reco must give the same showers on the same hits.

  python kit/infer/312_infer.py --model <run dir>/model.pt [--calib <calib.yaml>] --out-name ai-<tag>.root \
      [--assembly threshold|localmax|localmax2|relmax] [--shares-dir <dir>] [--workers N] \
      <training file> <task folder> [<training file> <task folder> ...]

A model of form "vcell" (batch 5, virtual cells; its config says so) gives 443 shares per hit, rounded to float16 in the
direct pass and in --shares-dir alike (so the showers of both agree and a cache holds half the bytes); assembly "vmax"
(+out, +xjoin) reads them as they are, and --sum-to-blocks sums each block's 9 virtual cells first, so any block assembly
applies (the control of batch 5: --sum-to-blocks --assembly cohere+out+xjoin). The same --shares-dir serves both.
--oracle-vcell <side-file folder> (without --model): the true virtual-cell labels (310 vcell_labels with --vc-sigma,
--vc-centre, --vc-fallback) take the place of the network's shares, the virtual-cell oracle of batch 5.
--truth-for mixed|single|all|mixed-split (block form, batch 6 diagnosis): the true shares replace the network's for the
hits of one class (mixed: the second largest true photon column holds at least --mixed-min; single: the others);
mixed-split keeps the network's shares of a mixed hit except that the share it puts on the hit's true photon columns
is divided among them as the truth divides it.
"""
import argparse
import importlib.util
import math
import os
from pathlib import Path

import numpy as np
import torch
import yaml

HERE = Path(__file__).resolve().parent
import sys as _sys; _sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from kitpaths import kit_file  # noqa: E402  the kit's scripts sit in several folders; kit_file finds a sibling by name
spec = importlib.util.spec_from_file_location("ecal_net", kit_file("310_ecal_net.py"))
net = importlib.util.module_from_spec(spec); spec.loader.exec_module(net)
FACE_Z = {1: 637.54, 2: 625.25}
DEPTH = {1: (4.0, 0.9), 2: (12.0, 3.0)}   # z = face + a + b ln E, as the ilreco method (210_ilreco.yaml)
ORACLE_VC = None   # --oracle-vcell: dict(dir, sigma, centre, fallback)
PHOTON_COLS = list(range(49)) + [50]


def substitute(shares, target, which, mixed_min=0.1):
    """Batch 6 diagnosis: the true shares in place of the network's for one class of hits (see the docstring)."""
    if not which:
        return shares
    T = target.astype(np.float32)
    second = np.sort(T[:, PHOTON_COLS], axis=1)[:, -2]
    mixed = second >= mixed_min
    out = shares.copy()
    if which == "all":
        return T
    if which in ("mixed", "single"):
        sel = mixed if which == "mixed" else ~mixed
        out[sel] = T[sel]
        return out
    if which == "mixed-split":
        tp = np.zeros_like(T); tp[:, PHOTON_COLS] = T[:, PHOTON_COLS] * (T[:, PHOTON_COLS] > 0)
        m = mixed & (tp.sum(1) > 0)
        mass = (shares[m] * (tp[m] > 0)).sum(1, keepdims=True)
        out[m] = np.where(tp[m] > 0, mass * tp[m] / tp[m].sum(1, keepdims=True), shares[m])
        return out
    raise SystemExit(f"--truth-for {which}?")


def load(npz):
    """A training file, with its side file when the virtual-cell oracle is asked for."""
    data = net.load_npz(npz)
    if ORACLE_VC:
        net.attach_vcell(data, Path(ORACLE_VC["dir"]) / Path(npz).name)
    return data


def file_shares(model, data, device, batch=256):
    """Per-hit shares (n_hits, 51) of one training file, float32 (form "vcell": (n_hits, 443), values rounded to
    float16); model None: the true shares (the oracle)."""
    if model is None and ORACLE_VC:
        return net.vcell_labels(data, 0, len(data["hit_E"]), ORACLE_VC["sigma"], ORACLE_VC["centre"], ORACLE_VC["fallback"])
    if model is None:   # a mixed file's OTHER column (52nd) is no shower's: the 51 columns of before
        return data["target"][:, :net.N_COLS].astype(np.float32)
    events = net.events_of(data)
    vcell = getattr(model, "form", "block") == "vcell"
    out = np.zeros((len(data["hit_E"]), net.N_VCOLS if vcell else net.N_COLS), np.float32)
    model.eval()
    with torch.no_grad():
        for b0 in range(0, len(events), batch):
            sl = events[b0:b0 + batch]
            feat, pad, ex, ch, tgt, en = net.collate(data, sl, device)
            shares = model(feat, pad, ex, ch).exp().cpu().numpy()
            for k, (a, z) in enumerate(sl):
                out[a:z] = shares[k, :z - a, :out.shape[1]]   # a model with the other-event class (52 columns): OTHER is dropped here, no shower takes it
    return out.astype(np.float16).astype(np.float32) if vcell else out


def run_file(model, data, calib, device, batch=256, mode="threshold", shares=None, sum_blocks=False, truth_for=None):
    """Showers per event of one training file. model None: the oracle, the true shares of the file (target) go
    through the same assembly, which shows what the assembly and the ruler give for a perfect network.
    sum_blocks: virtual-cell shares summed to blocks before the assembly (the control of batch 5)."""
    if shares is None:
        shares = file_shares(model, data, device, batch)
    shares = substitute(shares, data["target"][:, :net.N_COLS], truth_for)
    if sum_blocks:
        if shares.shape[1] != net.N_VCOLS:
            raise SystemExit("--sum-to-blocks needs a model of form vcell")
        shares = net.vcell_to_blocks(shares)
    if mode.startswith("vmax") and shares.shape[1] != net.N_VCOLS:
        raise SystemExit("assembly vmax needs the shares of a model of form vcell")
    return [net.assemble(shares[a:z], data["hit_E"][a:z], data["hit_key"][a:z, :3], data["hit_xy"][a:z], data["hit_t"][a:z], calib, mode)
            for a, z in net.events_of(data)]


def assemble_and_write(job):
    """Worker of --workers: assembly and showers file of one training file from its shares."""
    npz, folder, shares_path, out_name, calib, mode, sum_blocks, truth_for = job
    data = net.load_npz(npz)
    shares = np.load(shares_path)["shares"].astype(np.float32)
    showers = run_file(None, data, calib, "cpu", mode=mode, shares=shares, sum_blocks=sum_blocks, truth_for=truth_for)
    out = Path(folder) / out_name
    write(out, data, showers, calib)
    return f"{out}: {sum(len(s) for s in showers)} showers in {len(showers)} events"


def write(path, data, showers_per_event, calib):
    import awkward as ak
    import uproot
    rec = data["hit_rec"]
    off = data["event_offsets"]
    fields = {k: [] for k in ("det", "E", "x", "y", "z", "t", "sE", "sx", "sy", "st", "nblk")}
    lk = {"sh": [], "hit": [], "E": []}
    for e, showers in enumerate(showers_per_event):
        showers = sorted(showers, key=lambda s: -s["E"])
        for k in fields:
            fields[k].append([])
        for k in lk:
            lk[k].append([])
        for j, s in enumerate(showers):
            a, b = DEPTH[s["det"]]
            sig = sigmas(calib, s["det"], s["S"])
            vals = dict(det=s["det"], E=s["E"], x=s["x"], y=s["y"], z=FACE_Z[s["det"]] + a + b * math.log(max(s["S"], 1e-3)), t=s["t"],
                        sE=sig[0] * s["E"], sx=sig[1], sy=sig[1], st=0.3 / math.sqrt(max(s["S"], 0.05)), nblk=len(s["hits"]))
            for k in fields:
                fields[k][-1].append(vals[k])
            for i, t in zip(s["hits"], s["taken"]):
                lk["sh"][-1].append(j); lk["hit"][-1].append(int(rec[off[e] + i])); lk["E"][-1].append(t)
    with uproot.recreate(path) as f:
        f["showers"] = {"run": data["run"], "event": data["event"], "sh": ak.zip({k: ak.Array(v) for k, v in fields.items()}),
                        "lk": ak.zip({k: ak.Array(v) for k, v in lk.items()})}


def sigmas(calib, det, S):
    """Relative energy error and position error from the calibration table; placeholders without one."""
    if not calib:
        return (0.05, 0.5) if det == 1 else (0.08, 1.0)
    tab = calib["crystals" if det == 1 else "glass"]
    le = math.log(max(S, 1e-3))
    xs = [b["logE"] for b in tab]
    return float(np.interp(le, xs, [b["sigma_E_rel"] for b in tab])), float(np.interp(le, xs, [b["sigma_x_cm"] for b in tab]))


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--model", type=Path, default=None, help="none = the oracle (true shares)")
    p.add_argument("--calib", type=Path, default=None)
    p.add_argument("--out-name", default="ai.root")
    p.add_argument("--assembly", default="threshold", choices=[m + o for m in ("threshold", "localmax", "localmax2", "relmax", "cohere", "vmax") for o in ("", "+out", "+out+xjoin")])
    p.add_argument("--oracle-vcell", type=Path, default=None, help="without --model: the true virtual-cell labels from the side files of this folder")
    p.add_argument("--vc-sigma", type=float, default=0.2)
    p.add_argument("--vc-centre", default="corrected", choices=["corrected", "face", "deposit"])
    p.add_argument("--vc-fallback", type=float, default=1.0)
    p.add_argument("--truth-for", default=None, choices=["mixed", "single", "all", "mixed-split"], help="batch 6 diagnosis: true shares for one class of hits")
    p.add_argument("--sum-to-blocks", action="store_true", help="form vcell: sum each block's 9 virtual cells before a block assembly (the control)")
    p.add_argument("--shares-dir", type=Path, default=None,
                   help="keep the network's shares per training file here (<file stem>.npz, float32, so the showers equal those of a direct pass) and reuse them: "
                        "an assembly or calibration change then needs no network pass")
    p.add_argument("--workers", type=int, default=1, help="processes for the assembly and the showers files")
    p.add_argument("pairs", nargs="+")
    a = p.parse_args()
    device = "cuda" if torch.cuda.is_available() else "cpu"
    model = None
    if a.model:
        ck = torch.load(a.model, map_location=device)
        model = net.EcalNet(**ck["config"]).to(device); model.load_state_dict(ck["model"])
    calib = yaml.safe_load(a.calib.read_text()) if a.calib else None
    global ORACLE_VC
    if a.oracle_vcell:
        if model is not None:
            raise SystemExit("--oracle-vcell replaces the network: no --model")
        ORACLE_VC = dict(dir=str(a.oracle_vcell), sigma=a.vc_sigma, centre=a.vc_centre, fallback=a.vc_fallback)
    pairs = list(zip(a.pairs[0::2], a.pairs[1::2]))
    if a.shares_dir is None and a.workers <= 1:
        for npz, folder in pairs:
            data = load(npz)
            showers = run_file(model, data, calib, device, mode=a.assembly, sum_blocks=a.sum_to_blocks, truth_for=a.truth_for)
            out = Path(folder) / a.out_name
            write(out, data, showers, calib)
            print(f"{out}: {sum(len(s) for s in showers)} showers in {len(showers)} events")
        return
    import tempfile
    tmp = None
    sdir = a.shares_dir
    if sdir is None:
        tmp = tempfile.TemporaryDirectory(dir=Path(pairs[0][1]).parent.parent)
        sdir = Path(tmp.name)
    sdir.mkdir(parents=True, exist_ok=True)
    jobs = []
    for npz, folder in pairs:   # the network pass in this process (one GPU context), the assembly in the workers
        sp = sdir / (Path(npz).stem + ".npz")
        if not sp.exists():
            data = load(npz)
            tmp_sp = sp.with_name(f"{sp.stem}.{os.getpid()}.tmp.npz")   # complete files only: parallel runs may share the folder
            sh = file_shares(model, data, device)
            np.savez(tmp_sp, shares=sh.astype(np.float16) if sh.shape[1] == net.N_VCOLS and model is not None else sh)   # vcell model: float16, exact (rounded in file_shares); oracle labels float32
            os.replace(tmp_sp, sp)
        jobs.append((npz, folder, sp, a.out_name, calib, a.assembly, a.sum_to_blocks, a.truth_for))
    if a.workers > 1:
        import multiprocessing as mp
        with mp.get_context("fork").Pool(a.workers) as pool:
            for line in pool.imap(assemble_and_write, jobs):
                print(line)
    else:
        for job in jobs:
            print(assemble_and_write(job))
    if tmp:
        tmp.cleanup()


if __name__ == "__main__":
    main()
