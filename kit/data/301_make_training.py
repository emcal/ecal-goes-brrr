#!/usr/bin/env python
"""Training files of the ecal loop's network (Phase 4a): hits, candidate cells and true shares, one file per task.

Input: a simulation task folder (reco-image/ecal.root with the hit record and DMCThrown; block_truth.txt[.gz], the
per-particle block truth). Output: <out_dir>/<campaign>-<sample>-<task>.npz with, for every selected hit:
  hit_feat   (n, 6)  x/100, y/100 (cm), ln E (GeV), is crystal, is glass, cell size/4 (cm)
  hit_key    (n, 4)  detector, row, column, event index
  hit_E      (n,)    GeV; hit_t (n,) ns relative to the detector's highest hit (not a 4a input)
  hit_rec    (n,)    index of the hit in the event's hit record (ecal.root), for the links of the showers file
  hit_xy     (n, 2)  x, y of the block centre, cm
  cand_exists (n, 49) the 7 x 7 cells of the hit's own detector around it, row-major from (-3, -3): a real cell
  cand_hit   (n, 49) index (within the event) of the selected hit sitting in that cell, -1 when none
  target     (n, 51) true share of the hit's energy per column: 49 candidate centre cells, then "no shower"
                     (deposits of particles that are not thrown photons, and hits without truth), then "centre outside"
                     (a photon whose centre cell is not in the window: other detector, beyond 3 cells, outside the array)
  event_offsets (n_events + 1,), run, event, task: keys (event numbers repeat in every task)
  photons    (n_photons, 8): event index, E, x, y (face point), detector, row, column of the centre cell, converted
Centre cell of a photon: the block holding its largest deposit, from the side-file energies E. True shares
of a hit: each owner's part of the hit energy as mcsmear builds it, E + 13.5 Elg in glass (the light-guide term, CCDB
FCAL/fcal_lightguide_scale_factor), E in crystals. Hit selection as the ILRECO method (record threshold, good
block, within 10 ns of the event's highest hit of the same detector), so both methods see the same hits.
The training files on disk (p4-train, p4-train-thr) were made before the light-guide term and the first audit wave
(face planes, track-id flag): they change at their next regeneration.

Mixed events (Phase 10; --mixed-with, default off: the files are those of before, array for array). A task
of the mixed campaign holds two records of the same simulated events: the mixed one (one real random-trigger event laid
on, reco-image-mix/ecal.root) and the pure one (reco-image/ecal.root). With --mixed-with <pure record> the maker reads
the mixed record (--record, default reco-image-mix/ecal.root in this mode) as its input, with the hit selection
unchanged, and the pure record of the same task; events are matched by event number (an event missing from the pure
record stops the maker). Per kept hit: E_bg = max(E_mix - E_pure, 0), E_pure the energy of the same block in the same
event of the pure record (0 when the pure record has no hit there; with two hits of one block in the mixed record the
pure energy goes to the one nearest in time). The target gains a 52nd column OTHER ("other event"): the simulated
columns are today's shares times (E_mix - E_bg) / E_mix, OTHER is E_bg / E_mix (a hit of the other event alone: 1).
A hit with E_bg = 0 has today's target, OTHER 0. The file then also holds hit_E_bg (n,) GeV, mixed = True,
n_classes = 52 and pure_record (the path read). A simulated deposit below the record threshold in the pure record
but above it in the mixed one has E_pure = 0 and counts as other event in full.

  uv run --with uproot --with awkward --with numpy --with pyyaml python kit/data/301_make_training.py \
      --out <training folder> <task folder> [...]
"""
import argparse
import gzip
import importlib.util
from collections import defaultdict
from pathlib import Path

import awkward as ak
import numpy as np
import uproot
import yaml

HERE = Path(__file__).resolve().parent
import sys as _sys; _sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from kitpaths import kit_file  # noqa: E402  the kit's scripts sit in several folders; kit_file finds a sibling by name
spec = importlib.util.spec_from_file_location("ruler", kit_file("400_score.py"))
ruler = importlib.util.module_from_spec(spec); spec.loader.exec_module(ruler)
HALF = 3
OFFSETS = [(dr, dc) for dr in range(-HALF, HALF + 1) for dc in range(-HALF, HALF + 1)]   # row-major from (-3, -3)
NO_SHOWER, OUTSIDE = 49, 50
OTHER = 51   # mixed files only: the share of the hit's energy from the laid-on real event
TIME_WINDOW_NS = 10.0
GRID = {1: (40, 40, 2.0905), 2: (59, 59, 4.0052)}   # rows, columns, pitch (cm) of crystals and glass


def existing_cells(acc):
    """(detector, row, col) of every real block, from the ruler's block table (columns from -x, rows from -y)."""
    cells = set()
    for det, kind in ((1, "crystal"), (2, "glass")):
        cells |= {(det, r, c) for c, r in acc.grids[kind][3]}
    return cells


def read_truth(folder, light_guide=0.0):
    """Side file: (event, det, row, col) -> owner -> E. With light_guide > 0 also the shares map, whose glass entries
    hold E + light_guide x Elg: returns (map of E, shares map)."""
    path = folder / "block_truth.txt"
    opener = open if path.exists() else gzip.open
    path = path if path.exists() else folder / "block_truth.txt.gz"
    out = defaultdict(lambda: defaultdict(float))   # (event, det, row, col) -> owner -> E
    shares = defaultdict(lambda: defaultdict(float))
    with opener(path, "rt") as f:
        for line in f:
            run, event, det, row, col, hit, owner, E, Elg, t = line.split()
            out[(int(event), int(det), int(row), int(col))][int(owner)] += float(E)
            if light_guide:
                shares[(int(event), int(det), int(row), int(col))][int(owner)] += float(E) + (light_guide * float(Elg) if int(det) == 2 else 0.0)
    return (out, shares) if light_guide else out


def read_pure(path):
    """Pure record of a mixed task: event number -> (det, row, col) -> (E, t) of every hit (no selection)."""
    arrays = uproot.open(path)["ecal"].arrays(["event", "hit_det", "hit_row", "hit_col", "hit_E", "hit_t"])
    out = {}
    for ev in range(len(arrays)):
        det, row, col, E, t = (np.asarray(arrays[b][ev]) for b in ("hit_det", "hit_row", "hit_col", "hit_E", "hit_t"))
        out[int(arrays.event[ev])] = {(int(d), int(r), int(c)): (float(e), float(tt)) for d, r, c, e, tt in zip(det, row, col, E, t)}
    return out


def background_energy(pure_event, det, row, col, E, t):
    """E_bg (GeV) of every hit of one event of the mixed record: max(E_mix - E_pure, 0), E_pure of the same block in
    the pure record's event (0 when absent); two mixed hits of one block: the pure energy goes to the one nearest in time."""
    e_pure = np.zeros(len(E))
    nearest = {}
    for i in range(len(E)):
        key = (int(det[i]), int(row[i]), int(col[i]))
        if key in pure_event:
            dt = abs(float(t[i]) - pure_event[key][1])
            if key not in nearest or dt < nearest[key][0]:
                nearest[key] = (dt, i)
    for key, (_, i) in nearest.items():
        e_pure[i] = pure_event[key][0]
    return np.maximum(np.asarray(E, np.float64) - e_pure, 0.0)


def build(folder, cells, defs, record="reco-image/ecal.root", pure_record=None):
    """pure_record None: the files of before. A path: mixed mode (module docstring), `record` is then the mixed record."""
    pure = read_pure(pure_record) if pure_record is not None else None
    arrays = uproot.open(folder / record)["ecal"].arrays(
        ["run", "event", "hit_det", "hit_row", "hit_col", "hit_E", "hit_t", "hit_x", "hit_y", "hit_flag"] + ruler.TRUTH_BRANCHES)
    photons_all = ruler.true_photons(arrays, defs)
    truth, share_truth = read_truth(folder, defs["share_light_guide_scale"])   # centre cells on E, target shares with the light guide
    feats, keys, Es, ts, exists, chit, targets, offsets, photons, recs, E_bgs = [], [], [], [], [], [], [], [0], [], [], []
    for ev in range(len(arrays)):
        event = int(arrays.event[ev])
        det, row, col, E, t, x, y, flag = (np.asarray(arrays[b][ev]) for b in ("hit_det", "hit_row", "hit_col", "hit_E", "hit_t", "hit_x", "hit_y", "hit_flag"))
        if pure is not None:
            if event not in pure:
                raise SystemExit(f"{folder}: event {event} of the mixed record is not in the pure record {pure_record}")
            E_bg = background_energy(pure[event], det, row, col, E, t)
        use = ((flag & 3) == 0)
        for d in (1, 2):   # time window around the highest hit of the detector (as ILRECO)
            m = use & (det == d)
            if m.any():
                t_ref = t[m][np.argmax(E[m])]
                use &= ~((det == d) & (np.abs(t - t_ref) > TIME_WINDOW_NS))
        idx = np.flatnonzero(use)
        # photons of the event and their centre cells
        pids = {int(p) for p in np.asarray(arrays.thr_id[ev])[np.asarray(arrays.thr_pdg[ev]) == 22]}
        deposit = defaultdict(dict)   # photon -> block -> E
        for (e_, d_, r_, c_), owners in ((k, v) for k, v in truth.items() if k[0] == event):
            for o, e in owners.items():
                if o in pids:
                    deposit[o][(d_, r_, c_)] = e
        centre = {p: max(b, key=b.get) for p, b in deposit.items()}
        pa = photons_all[ev]
        for i in range(len(pa["E"])):
            pid = int(pa["id"][i])
            c = centre.get(pid, (0, -1, -1))
            photons.append([len(offsets) - 1, pa["E"][i], pa["x"][i], pa["y"][i], c[0], c[1], c[2], float(pa["converted"][i])])
        cell_to_hit = {(int(det[i]), int(row[i]), int(col[i])): k for k, i in enumerate(idx)}
        for k, i in enumerate(idx):
            d, r, c = int(det[i]), int(row[i]), int(col[i])
            pitch = GRID[d][2]
            feats.append([x[i] / 100.0, y[i] / 100.0, np.log(E[i]), float(d == 1), float(d == 2), pitch / 4.0])
            keys.append([d, r, c, len(offsets) - 1]); recs.append(i); Es.append(E[i]); ts.append(t[i] - t[idx][np.argmax(E[idx] * (det[idx] == d))])
            exists.append([(d, r + dr, c + dc) in cells for dr, dc in OFFSETS])
            chit.append([cell_to_hit.get((d, r + dr, c + dc), -1) for dr, dc in OFFSETS])
            target = np.zeros(51 if pure is None else 52)
            owners = share_truth.get((event, d, r, c))
            total = sum(owners.values()) if owners else 0.0
            if total <= 0:
                target[NO_SHOWER] = 1.0
            else:
                for o, e in owners.items():
                    share = e / total
                    if o in centre:
                        cd, cr, cc = centre[o]
                        if cd == d and abs(cr - r) <= HALF and abs(cc - c) <= HALF:
                            target[(cr - r + HALF) * (2 * HALF + 1) + (cc - c + HALF)] += share
                        else:
                            target[OUTSIDE] += share
                    else:
                        target[NO_SHOWER] += share
            if pure is not None:   # the other event's part of the hit energy; the simulated shares keep the rest
                bg = min(float(E_bg[i]) / float(E[i]), 1.0) if E[i] > 0 else 0.0
                if bg > 0:
                    target[:OTHER] *= 1.0 - bg
                    target[OTHER] = bg
                E_bgs.append(E_bg[i])
            targets.append(target)
        offsets.append(len(Es))
    out = dict(hit_feat=np.array(feats, np.float32).reshape(-1, 6), hit_key=np.array(keys, np.int32).reshape(-1, 4),
               hit_E=np.array(Es, np.float32), hit_t=np.array(ts, np.float32), hit_rec=np.array(recs, np.int32),
               hit_xy=np.array([[f[0] * 100.0, f[1] * 100.0] for f in feats], np.float32).reshape(-1, 2),
               cand_exists=np.array(exists, bool).reshape(-1, 49), cand_hit=np.array(chit, np.int32).reshape(-1, 49),
               target=np.array(targets, np.float16).reshape(-1, 51 if pure is None else 52), event_offsets=np.array(offsets, np.int64),
               run=np.asarray(arrays.run).astype(np.int64), event=np.asarray(arrays.event).astype(np.int64),
               photons=np.array(photons, np.float32).reshape(-1, 8))
    if pure is not None:
        out.update(hit_E_bg=np.array(E_bgs, np.float32), mixed=np.array(True), n_classes=np.array(52), pure_record=np.array(str(pure_record)))
    return out


def record_paths(folder, record, mixed_with):
    """(input record relative to the folder, pure record path or None) of one task folder (--record, --mixed-with)."""
    if mixed_with is None:
        return record or "reco-image/ecal.root", None
    record = record or "reco-image-mix/ecal.root"
    pure = mixed_with if mixed_with.is_absolute() else folder / mixed_with
    if (folder / record).resolve() == pure.resolve():
        raise SystemExit(f"{folder}: --record and --mixed-with name the same record {pure}")
    return record, pure


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--mixed-with", type=Path, default=None,
                   help="mixed mode: the PURE record of the same task, relative to each task folder (e.g. reco-image/ecal.root) or absolute (one folder); off = the files of before")
    p.add_argument("--record", default=None, help="the input record relative to the task folder (default reco-image/ecal.root; with --mixed-with reco-image-mix/ecal.root)")
    p.add_argument("folders", nargs="+", type=Path)
    a = p.parse_args()
    if a.mixed_with is not None and a.mixed_with.is_absolute() and len(a.folders) > 1:
        raise SystemExit("an absolute --mixed-with names the pure record of one task: give one folder, or a path relative to the task folders")
    defs = yaml.safe_load((kit_file("400_score.yaml")).read_text())
    cells = existing_cells(ruler.Acceptance(ruler.REPO / defs["acceptance_blocks"]))
    a.out.mkdir(parents=True, exist_ok=True)
    for folder in a.folders:
        parts = folder.resolve().parts
        name = "-".join(parts[-3:]) if parts[-1].startswith("t") else "-".join(parts[-2:])
        record, pure = record_paths(folder, a.record, a.mixed_with)
        data = build(folder, cells, defs, record, pure)
        data["task"] = np.array(name)
        np.savez_compressed(a.out / f"{name}.npz", **data)
        t = data["target"].astype(np.float32)
        other = f", other event {np.sum(data['hit_E'] * t[:, OTHER]) / data['hit_E'].sum():.3f} (E_bg {data['hit_E_bg'].sum():.2f} GeV)" if pure is not None else ""
        print(f"{name}: {len(data['event'])} events, {len(data['hit_E'])} hits; energy-weighted target: in window "
              f"{np.sum(data['hit_E'][:, None] * t[:, :49]) / data['hit_E'].sum():.3f}, no shower {np.sum(data['hit_E'] * t[:, 49]) / data['hit_E'].sum():.3f}, "
              f"outside {np.sum(data['hit_E'] * t[:, 50]) / data['hit_E'].sum():.3f}{other}; target rows summing to 1: {np.mean(np.abs(t.sum(1) - 1) < 1e-2):.4f}")


if __name__ == "__main__":
    main()
