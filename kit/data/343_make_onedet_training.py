#!/usr/bin/env python
"""Training files of the one-detector network (Phase 7): hits of both detectors and, for every hit, its true
shares among the photons of the event, each photon named by its centre hit. No per-detector window, no candidate cells.

A shower is named by a HIT of the event (a block that was read out and selected), crystal or glass alike. The centre
hit of a photon is the selected hit that holds the photon's largest part of the measured hit energy (hit energy x the
photon's true share of the hit). A hit near the
crystal-glass boundary names a centre hit in the other detector the same way as one in its own.

Input: a simulation task folder (reco-image/ecal.root with the hit record and the thrown particles;
block_truth.txt[.gz], the per-particle block truth). Output: <out_dir>/<campaign>-<sample>-<task>.npz with
  hit_feat   (n, 6)  x/100, y/100 (cm), ln E (GeV), is crystal, is glass, block size/4 (cm): the inputs of 301, unchanged
  hit_key    (n, 4)  detector, row, column, event index (bookkeeping; no step of the method reads the detector)
  hit_E      (n,)    GeV;  hit_t (n,) ns relative to the event's highest selected hit;  hit_rec (n,) index in the hit record
  hit_xy     (n, 2)  block centre, cm;  hit_z (n,) z of the block's front face, cm (geometry of the block)
  event_offsets (n_events + 1,), run, event
  photons    (n_photons, 10): event index, E, face x, face y, face z, vertex x, y, z, centre hit (index into the file's
             hit arrays, -1 when no selected hit holds any of the photon), converted
  part_hit, part_centre, part_share, part_photon (m,): the sparse truth: hit part_hit gives the fraction part_share of
             its energy to the shower named by the hit part_centre (both index the file's hit arrays); part_photon is
             the photon (an index into photons) the energy comes from. What is left of a hit (1 - the sum of its parts)
             is "no shower": deposits of other particles and hits without truth.
  label_radius_cm: the reach of a shower from its centre hit (below).
Pieces of a photon. A photon that converts before the calorimeter leaves deposits far apart (1.4% of the hit energy of
photon pairs lies more than 20 cm from the photon's centre hit, up to a metre). Such a far deposit is a shower of its
own on the calorimeter. So the hits of one photon are grouped from the largest part down: the largest part not yet
named is a centre, and it takes the photon's hits within --radius-cm of it (the pointer's reach, one number in cm for
the whole face); this repeats until every hit of the photon is named. The first piece holds the photon's centre hit.
With --pieces touching (batch p7-4) the pieces are the photon's groups of touching hits instead (touching_pieces): a
separate clump is a shower of its own at any distance, so the same hit pattern never carries two labels.
True shares as 301 builds them: each owner's part of the hit energy as mcsmear builds it, E + 13.5 Elg in glass (the
light-guide term), E in crystals.
Hit selection: record threshold, good block, within 10 ns of the event's highest hit (--time-ref event, the Phase 7
rule: one reference for the whole calorimeter) or of the highest hit of the hit's own detector (--time-ref detector,
the rule of 301 and of the ILRECO method, kept to measure the difference).
Mixed events (Phase 10; --mixed-with <pure record>, default off: the files are those of before): as 301 (its
docstring; --record, default reco-image-mix/ecal.root in this mode). The input is the mixed record, the selection
unchanged; per kept hit E_bg = max(E_mix - E_pure, 0) (301 background_energy), and the hit's simulated parts are
today's shares times (E_mix - E_bg) / E_mix: part_share is scaled, and so is the part that picks a photon's centre hit
and orders its pieces (a hit of the other event cannot become a photon's centre). The rest of a hit is now split:
hit_other (n,) = E_bg / E_mix is the share of the other event ("other event", a column after "no shower" in 344's
targets), "no shower" is 1 - sum of the parts - hit_other. Added keys: hit_E_bg (n,) GeV, hit_other, mixed = True,
label_columns = "centres,none,other", pure_record.

  uv run --with uproot --with awkward --with numpy --with pyyaml python kit/data/343_make_onedet_training.py \
      --out <training folder> <task folder> [...]
"""
import argparse
import importlib.util
from collections import defaultdict
from pathlib import Path

import numpy as np
import uproot
import yaml

HERE = Path(__file__).resolve().parent
import sys as _sys; _sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from kitpaths import kit_file  # noqa: E402  the kit's scripts sit in several folders; kit_file finds a sibling by name


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, kit_file(file))
    module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    return module


ruler = load("ruler", "400_score.py")
old = load("make_training", "301_make_training.py")   # read_truth, GRID, TIME_WINDOW_NS: the same truth and block sizes


PIECE_MIN_GEV = 0.05   # a group of touching hits with less of the photon's energy joins the photon's nearest larger group
TOUCH_GAP_CM = 0.3     # two blocks touch when their squares come this close (edges and corners; covers the gaps of the stack)


def touching_pieces(parts, x, y, size):
    """Pieces of one photon by --pieces touching: its hits are grouped by touch (blocks sharing an edge or a corner,
    whatever their size), each group is a shower centred on its largest part; a group holding less than PIECE_MIN_GEV
    joins the nearest larger group. parts: [(energy part, hit index in the event)], largest first.
    Returns {hit index: centre hit index}. No distance in cm enters besides the blocks' own sizes."""
    ks = [k for _, k in parts]; e = {k: p for p, k in parts}
    group = {k: k for k in ks}

    def root(k):
        while group[k] != k:
            group[k] = group[group[k]]; k = group[k]
        return k

    for a_i, a in enumerate(ks):
        for b in ks[a_i + 1:]:
            reach = 0.5 * (size[a] + size[b]) + TOUCH_GAP_CM
            if abs(x[a] - x[b]) <= reach and abs(y[a] - y[b]) <= reach:
                group[root(a)] = root(b)
    members = {}
    for k in ks:
        members.setdefault(root(k), []).append(k)
    centre = {r: max(m, key=lambda k: (e[k], -k)) for r, m in members.items()}
    total = {r: sum(e[k] for k in m) for r, m in members.items()}
    large = [r for r in members if total[r] >= PIECE_MIN_GEV] or [max(total, key=total.get)]
    out = {}
    for r, m in members.items():
        c = centre[r]
        if r not in large:   # a stray hit below the shower threshold: to the nearest larger group of the same photon
            c = centre[min(large, key=lambda q: np.hypot(x[centre[q]] - x[centre[r]], y[centre[q]] - y[centre[r]]))]
        for k in m:
            out[k] = c
    return out


def build(folder, defs, time_ref="event", radius_cm=25.0, pieces="radius", record="reco-image/ecal.root", pure_record=None):
    """pure_record None: the files of before. A path: mixed mode (module docstring), `record` is then the mixed record."""
    pure = old.read_pure(pure_record) if pure_record is not None else None
    face_z = {1: defs["face_z_cm"]["crystals"], 2: defs["face_z_cm"]["glass"]}
    arrays = uproot.open(folder / record)["ecal"].arrays(
        ["run", "event", "hit_det", "hit_row", "hit_col", "hit_E", "hit_t", "hit_x", "hit_y", "hit_flag"] + ruler.TRUTH_BRANCHES)
    photons_all = ruler.true_photons(arrays, defs)
    _, share_truth = old.read_truth(folder, defs["share_light_guide_scale"])
    truth_by_event = defaultdict(dict)   # event -> (det, row, col) -> owner -> part of the hit energy
    for (event, d, r, c), owners in share_truth.items():
        truth_by_event[event][(d, r, c)] = owners
    feats, keys, Es, ts, recs, zs, offsets, photons = [], [], [], [], [], [], [0], []
    part_hit, part_centre, part_photon, part_share, E_bgs, others = [], [], [], [], [], []
    for ev in range(len(arrays)):
        event = int(arrays.event[ev])
        det, row, col, E, t, x, y, flag = (np.asarray(arrays[b][ev]) for b in ("hit_det", "hit_row", "hit_col", "hit_E", "hit_t", "hit_x", "hit_y", "hit_flag"))
        if pure is not None:
            if event not in pure:
                raise SystemExit(f"{folder}: event {event} of the mixed record is not in the pure record {pure_record}")
            E_bg = old.background_energy(pure[event], det, row, col, E, t)
        use = ((flag & 3) == 0)
        if time_ref == "event":   # one time reference for the whole calorimeter
            if use.any():
                use &= np.abs(t - t[use][np.argmax(E[use])]) <= old.TIME_WINDOW_NS
        else:
            for d in (1, 2):
                m = use & (det == d)
                if m.any():
                    use &= ~((det == d) & (np.abs(t - t[m][np.argmax(E[m])]) > old.TIME_WINDOW_NS))
        idx = np.flatnonzero(use)
        size = np.where(det == 1, old.GRID[1][2], old.GRID[2][2])   # block size of every hit of the record, cm
        first_hit = len(Es)
        t_ref = t[idx][np.argmax(E[idx])] if len(idx) else 0.0
        owners_of_hit = []
        keep = []   # mixed mode: the simulated part of each selected hit's energy, (E_mix - E_bg) / E_mix
        for i in idx:
            d, r, c = int(det[i]), int(row[i]), int(col[i])
            feats.append([x[i] / 100.0, y[i] / 100.0, np.log(E[i]), float(d == 1), float(d == 2), old.GRID[d][2] / 4.0])
            keys.append([d, r, c, len(offsets) - 1]); recs.append(i); Es.append(E[i]); ts.append(t[i] - t_ref); zs.append(face_z[d])
            owners_of_hit.append(truth_by_event[event].get((d, r, c), {}))
            if pure is not None:
                bg = min(float(E_bg[i]) / float(E[i]), 1.0) if E[i] > 0 else 0.0
                keep.append(1.0 - bg); others.append(bg); E_bgs.append(E_bg[i])
        # centre hit of every thrown photon: the selected hit holding its largest part
        photon_ids = {int(p) for p in np.asarray(arrays.thr_id[ev])[np.asarray(arrays.thr_pdg[ev]) == 22]}
        hits_of = defaultdict(list)   # photon id -> [(part, hit index within the event)]
        for k, owners in enumerate(owners_of_hit):
            total = sum(owners.values())
            for o, e in owners.items():
                if o in photon_ids and e > 0:
                    part = float(E[idx[k]]) * e / total if pure is None else float(E[idx[k]]) * keep[k] * e / total   # mixed: of the simulated part
                    if pure is None or part > 0:   # mixed: a photon with nothing left of it in the hit after the other event names no centre there
                        hits_of[o].append((part, k))   # the photon's part of the measured hit energy (form b)
        best, centre_of = {}, {}   # photon id -> (part, centre hit in the file); (photon id, hit in the event) -> its piece's centre hit in the file
        for o, parts in hits_of.items():
            parts.sort(key=lambda q: (-q[0], q[1]))   # largest part first; a tie goes to the lower hit index
            best[o] = (parts[0][0], first_hit + parts[0][1])
            if pieces == "touching":
                for k, c in touching_pieces(parts, x[idx], y[idx], size[idx]).items():
                    centre_of[(o, k)] = first_hit + c
                continue
            left = [k for _, k in parts]   # largest part first
            while left:
                c = left[0]
                near = np.hypot(x[idx[left]] - x[idx[c]], y[idx[left]] - y[idx[c]]) <= radius_cm
                for k in np.array(left)[near]:
                    centre_of[(o, int(k))] = first_hit + c
                left = [k for k, n in zip(left, near) if not n]
        pa = photons_all[ev]
        photon_row = {}
        for i in range(len(pa["E"])):
            pid = int(pa["id"][i])
            photon_row[pid] = len(photons)
            photons.append([len(offsets) - 1, pa["E"][i], pa["x"][i], pa["y"][i], pa["z"][i], pa["vx"][i], pa["vy"][i], pa["vz"][i],
                            best.get(pid, (0.0, -1))[1], float(pa["converted"][i])])
        for k, owners in enumerate(owners_of_hit):
            total = sum(owners.values())
            if total <= 0:
                continue
            for o, e in owners.items():
                if (o, k) in centre_of and o in photon_row:
                    part_hit.append(first_hit + k); part_centre.append(centre_of[(o, k)]); part_photon.append(photon_row[o])
                    part_share.append(e / total if pure is None else e / total * keep[k])
        offsets.append(len(Es))
    feats = np.array(feats, np.float32).reshape(-1, 6)
    out = dict(hit_feat=feats, hit_key=np.array(keys, np.int32).reshape(-1, 4), hit_E=np.array(Es, np.float32),
                hit_t=np.array(ts, np.float32), hit_rec=np.array(recs, np.int32), hit_xy=(feats[:, :2] * 100.0).astype(np.float32),
                hit_z=np.array(zs, np.float32), event_offsets=np.array(offsets, np.int64),
                run=np.asarray(arrays.run).astype(np.int64), event=np.asarray(arrays.event).astype(np.int64),
                photons=np.array(photons, np.float32).reshape(-1, 10),
                part_hit=np.array(part_hit, np.int32), part_centre=np.array(part_centre, np.int32), part_photon=np.array(part_photon, np.int32),
                part_share=np.array(part_share, np.float32), label_radius_cm=np.array(radius_cm, np.float32))
    if pure is not None:
        out.update(hit_E_bg=np.array(E_bgs, np.float32), hit_other=np.array(others, np.float32), mixed=np.array(True),
                   label_columns=np.array("centres,none,other"), pure_record=np.array(str(pure_record)))
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--time-ref", default="event", choices=["event", "detector"], help="reference of the 10 ns hit window")
    p.add_argument("--radius-cm", type=float, default=25.0, help="reach of a shower from its centre hit: the pointer radius of 344")
    p.add_argument("--pieces", default="radius", choices=["radius", "touching"],
                   help="pieces of a photon: beyond --radius-cm of the centre (batches p7-1 to p7-3) or groups of touching hits (p7-4)")
    p.add_argument("--mixed-with", type=Path, default=None,
                   help="mixed mode: the PURE record of the same task, relative to each task folder (e.g. reco-image/ecal.root) or absolute (one folder); off = the files of before")
    p.add_argument("--record", default=None, help="the input record relative to the task folder (default reco-image/ecal.root; with --mixed-with reco-image-mix/ecal.root)")
    p.add_argument("folders", nargs="+", type=Path)
    a = p.parse_args()
    if a.mixed_with is not None and a.mixed_with.is_absolute() and len(a.folders) > 1:
        raise SystemExit("an absolute --mixed-with names the pure record of one task: give one folder, or a path relative to the task folders")
    defs = yaml.safe_load((kit_file("400_score.yaml")).read_text())
    a.out.mkdir(parents=True, exist_ok=True)
    for folder in a.folders:
        parts = folder.resolve().parts
        name = "-".join(parts[-3:]) if parts[-1].startswith("t") else "-".join(parts[-2:])
        if (a.out / f"{name}.npz").exists():
            continue
        record, pure = old.record_paths(folder, a.record, a.mixed_with)
        data = build(folder, defs, a.time_ref, a.radius_cm, a.pieces, record, pure)
        data["label_pieces"] = np.array(a.pieces)
        data["task"] = np.array(name)
        np.savez_compressed(a.out / f"{name}.npz", **data)
        E = data["hit_E"]
        named = np.bincount(data["part_hit"], weights=data["part_share"], minlength=len(E)) if len(E) else np.zeros(0)
        ph = data["photons"]
        print(f"{name}: {len(data['event'])} events, {len(E)} hits, {len(ph)} photons ({int((ph[:, 8] < 0).sum())} without a centre hit); "
              f"hit energy named to a centre hit {np.sum(E * named) / max(E.sum(), 1e-9):.4f}, no shower {1 - np.sum(E * named) / max(E.sum(), 1e-9) - (np.sum(E * data['hit_other']) / max(E.sum(), 1e-9) if 'hit_other' in data else 0.0):.4f}; "
              f"in a photon's first piece {np.sum(E[data['part_hit']] * data['part_share'] * (data['part_centre'] == ph[data['part_photon'], 8])) / max(E.sum(), 1e-9):.4f}; "
              f"hits whose parts exceed 1: {int((named > 1.001).sum())}"
              + (f"; other event {np.sum(E * data['hit_other']) / max(E.sum(), 1e-9):.4f} (E_bg {data['hit_E_bg'].sum():.2f} GeV)" if "hit_other" in data else ""), flush=True)


if __name__ == "__main__":
    main()
