#!/usr/bin/env python
"""The ruler of the ecal loop: one table that scores every shower reconstruction the same way.

Reads the event records (ecal.root, written by the plugin hgb_ecal_reco, processor hgb_ecal_dump) listed in an inputs
file and writes table.yaml: one row per method, sample, region, energy bin and quantity, each with its
value, error and sample size. A verdict is a row of this table (ecal-loop.md, Ruler); nothing else selects.

Inputs file (YAML), one entry per scored job:
    - {sample: eta-gg-00, kind: sim, split: dry, method: ref-released, tag_index: 0, file: <run>/ecal.root, time: <run>/recon.time}
  method     column name of the table (ref-released, ref-fixed, ref-released-neutral, ILRECO-<stitching>, AI-<variant>)
  showers    optional: a showers file of a method run outside the job (210_ilreco_offline.py); then
             tag_index is ignored
  tag_index  index of the method in the job's METHODS list (sh_method); "neutral" scores the default chain's
             DNeutralShower list (ECAL and FCAL showers merged near the boundary, track-matched showers removed)
  kind       sim (scored against truth), data (two-photon peaks, hit spectra, shower shapes, rates) or simdata (the
             data rows on a simulated record)
  compare    optional group name: data and simdata entries of one group give ratio rows (kind "ratio", data/sim)
  truth      optional (sim): the per-particle block truth side file of the job (HDGeant4 of the ecal loop); adds the
             share rows (share_error, share_energy)

Definitions (regions, energy bins, matching, data windows): kit/score/400_score.yaml. Errors: binomial for
fractions, 1.2533 sigma/sqrt(n) for medians, sigma/sqrt(2(n-1)) for the robust width (half the 16-84% range).

The first audit wave of the program's ruler, each change in its
own named piece:
  own_truth_shower_time (the flag by track id), true_photons (face switch about the centre), landed_flags and
           depth_correction ("does not land", row found_right_1to1_landed); the simulated frame in the yaml
  read_block_truth(path, light_guide): the shares of share_stats with the light-guide term
  face_map, map_lookup, region_of (closed calorimeter map, absorber, shadow; "all" = all_regions)
  found_right_loose (row found_right_1to1_loose); the isolated class below
  shower_owners, one_to_one, photon_match_radius (every thrown photon owns showers), partner_distance and
           distance_class (rows found_right_1to1_close / _1to2radii / _isolated), the pair-level row close_pair_both_right
The rule before the wave: 400_regions_v1.py (frozen); 407_wave1_checks.py scores entries under either.
The table is written with sorted keys and fixed rounding, so two identical runs give identical bytes (repeat check).

  uv run --with uproot --with awkward --with numpy --with pyyaml --with scipy python kit/score/400_score.py \
      --inputs inputs.yaml --out table.yaml
"""
import argparse
import hashlib
from pathlib import Path

import awkward as ak
import numpy as np
import uproot
import yaml

REPO = Path(__file__).resolve().parents[2]   # the root of ecal-goes-brrr (paths of 400_score.yaml are relative to it)
DEFINITIONS = Path(__file__).with_suffix(".yaml")
SHOWER_BRANCHES = ["sh_method", "sh_det", "sh_E", "sh_x", "sh_y", "sh_z", "sh_t", "sh_sE", "sh_sx", "sh_sy", "sh_st", "sh_match"]
NEUTRAL_BRANCHES = ["neu_sys", "neu_E", "neu_x", "neu_y", "neu_z", "neu_t", "neu_sh", "neu_sh2"]
TRUTH_BRANCHES = ["tsh_primary", "tsh_itrack", "tsh_t", "thr_pdg", "thr_id", "thr_E", "thr_px", "thr_py", "thr_pz", "thr_vx", "thr_vy", "thr_vz"]


# ---- statistics -----------------------------------------------------------------------------------------------------
def robust(values):
    """Median, robust width (half the 16-84% range) and their errors; None when fewer than 10 values."""
    v = np.asarray(values, dtype=float)
    v = v[np.isfinite(v)]
    n = len(v)
    if n < 10:
        return None
    q16, q50, q84 = np.percentile(v, [16, 50, 84])
    width = 0.5 * (q84 - q16)
    return {"median": q50, "median_err": 1.2533 * width / np.sqrt(n), "width": width, "width_err": width / np.sqrt(2 * (n - 1)), "n": n}


def fraction(k, n):
    if n == 0:
        return None
    p = k / n
    return {"value": p, "err": np.sqrt(max(p * (1 - p), 1.0 / n) / n), "n": int(n)}


def round_sig(x, digits=5):
    if x is None or not np.isfinite(x):
        return None
    return float(f"{x:.{digits}g}")


# ---- geometry -------------------------------------------------------------------------------------------------------
class Acceptance:
    """Which face points lie on a real block (crystal or glass), from the block table of the 2025-01 geometry.

    The ruler no longer calls it (the acceptance is the closed calorimeter map); it stays for the scripts that
    read the block grid (`grids`: 301, 717, 727, 300, 725). The old acceptance and rim rule live on, frozen, in
    400_regions_v1.py."""

    def __init__(self, blocks_csv):
        import csv
        rows = list(csv.DictReader(open(blocks_csv)))
        self.grids = {}
        for kind in ("crystal", "glass"):
            xy = np.array([(float(r["x_cm"]), float(r["y_cm"])) for r in rows if r["type"] == kind])
            # pitch from the span of the block centres over the grid (40 crystal, 59 glass columns: hit record);
            # spacings between neighbours jitter by up to 0.1 cm in the geometry, so no median of differences
            n_cols = 40 if kind == "crystal" else 59
            pitch = float(xy[:, 0].max() - xy[:, 0].min()) / (n_cols - 1)
            x0, y0 = xy[:, 0].min(), xy[:, 1].min()
            cells = set(zip(np.rint((xy[:, 0] - x0) / pitch).astype(int).tolist(), np.rint((xy[:, 1] - y0) / pitch).astype(int).tolist()))
            self.grids[kind] = (x0, y0, pitch, cells)

    def covered(self, x, y):
        for x0, y0, pitch, cells in self.grids.values():
            if (int(round((x - x0) / pitch)), int(round((y - y0) / pitch))) in cells:
                return True
        return False

    def pitch_at(self, x, y):
        x0, y0, pitch, cells = self.grids["crystal"]
        return pitch if (int(round((x - x0) / pitch)), int(round((y - y0) / pitch))) in cells else self.grids["glass"][2]


def calorimeter_centre(defs):
    """(x, y) of the simulated calorimeter's centre in the frame of the event record (change 5)."""
    cx, cy = defs.get("calorimeter_centre_cm", (0.0, 0.0))
    return float(cx), float(cy)


_FACE_MAPS = {}


def face_map(defs):
    """The acceptance map of the face: zone codes on a square grid (0 = outside the closed calorimeter, the
    beam hole or a missing block) and the distance (cm) of every grid point to the outside of the calorimeter (the
    code-0 area connected to the edge of the mesh, as 502_zone_borders.geometry builds it). Built once per process."""
    spec = defs["acceptance_map"]
    key = (spec["file"], float(spec["x0_cm"]), float(spec["grid_cm"]))
    if key not in _FACE_MAPS:
        from scipy import ndimage
        codes = np.load(REPO / spec["file"])
        lab, _ = ndimage.label(codes == 0)
        edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]).tolist())) - {0}
        outside = np.isin(lab, sorted(edge))
        d_out = ndimage.distance_transform_edt(~outside) * key[2]
        _FACE_MAPS[key] = (codes, d_out, key[1], key[2])
    return _FACE_MAPS[key]


def map_lookup(grid_values, x0, step, x, y):
    """Value of a square-grid map at the nearest grid point (change 5; a searchsorted lookup reads the next
    point up, +step/2 on average)."""
    i = np.clip(np.rint((np.asarray(x, float) - x0) / step).astype(int), 0, grid_values.shape[0] - 1)
    j = np.clip(np.rint((np.asarray(y, float) - x0) / step).astype(int), 0, grid_values.shape[1] - 1)
    return grid_values[i, j]


def region_of(x, y, defs, accept=True):
    """Region of each face point: the bands of `regions` by max(|x - cx|, |y - cy|) about the calorimeter
    centre, then "shadow" for a point outside the crystal square closer than shadow_from_outside_cm to the outside of
    the acceptance map, then, with `accept`, "" for a point outside the map (beam hole, missing block, outside)."""
    x = np.asarray(x, float); y = np.asarray(y, float)
    cx, cy = calorimeter_centre(defs)
    r = np.maximum(np.abs(x - cx), np.abs(y - cy))
    out = np.full(len(r), "", dtype=object)
    for name, (lo, hi) in defs["regions"].items():
        out[(r >= lo) & (r < hi)] = name
    codes, d_out, x0, step = face_map(defs)
    shadow = (r >= defs["crystal_half_width_cm"]) & (map_lookup(d_out, x0, step, x, y) < defs["shadow_from_outside_cm"])
    out[shadow] = "shadow"
    if accept:
        out[map_lookup(codes, x0, step, x, y) == 0] = ""
    return out


def project_from_vertex(x, y, z, z_plane, vx, vy, vz):
    """Carry a shower position along the line from the true vertex to the plane z = z_plane (simulation)."""
    scale = (z_plane - vz) / np.where(np.abs(z - vz) > 1, z - vz, 1.0)
    return vx + (x - vx) * scale, vy + (y - vy) * scale


def project_to_plane(x, y, z, z_plane, z_target):
    """Carry a shower position along the line from the target centre to the plane z = z_plane."""
    scale = (z_plane - z_target) / np.where(np.abs(z - z_target) > 1, z - z_target, 1.0)
    return x * scale, y * scale


# ---- reading one job ------------------------------------------------------------------------------------------------
def read_showers(arrays, entry):
    """Per-event lists of showers (E, x, y, z, t, sE, sx, sy, st) of the method this entry scores."""
    if entry.get("showers"):
        # a method run outside the job (offline route): its showers file holds run, event and sh_* per event
        ext = read_ext(entry, arrays)
        sh = ext["sh"]   # uproot writes the zipped shower record as branches sh_<field> and reads it back as one record
        return {k: sh[k] for k in ("E", "x", "y", "z", "t", "sE", "sx", "sy", "st")}
    if entry["tag_index"] == "neutral":
        keep = arrays.neu_sys != 0   # BCAL never written; 0 would be SYS_NULL
        E, x, y, z, t = (arrays[f"neu_{k}"][keep] for k in "Exyzt")
        # errors of a neutral shower are those of its base shower (merged showers: the bug hunt's R1-11h)
        base = arrays.neu_sh[keep]
        safe = ak.where(base >= 0, base, 0)
        sE, sx, sy, st = (ak.where(base >= 0, arrays[f"sh_{k}"][safe], 0.0) for k in ("sE", "sx", "sy", "st"))
    else:
        keep = arrays.sh_method == int(entry["tag_index"])
        E, x, y, z, t, sE, sx, sy, st = (arrays[f"sh_{k}"][keep] for k in ("E", "x", "y", "z", "t", "sE", "sx", "sy", "st"))
    return dict(E=E, x=x, y=y, z=z, t=t, sE=sE, sx=sx, sy=sy, st=st)


def read_ext(entry, arrays):
    """The showers file(s) of an offline method in the event order of `arrays`. With lists, file k of `showers` belongs
    to file k of `file` (one per task): events are matched by (file, run, event), since event numbers repeat in every
    task of a campaign."""
    files = entry["showers"] if isinstance(entry["showers"], list) else [entry["showers"]]
    ext = ak.concatenate([ak.with_field(uproot.open(f)["showers"].arrays(), k, "src") for k, f in enumerate(files)])
    index = {(int(k), int(r), int(e)): i for i, (k, r, e) in enumerate(zip(np.asarray(ext.src), np.asarray(ext.run), np.asarray(ext.event)))}
    order = np.array([index[(int(k), int(r), int(e))] for k, r, e in zip(np.asarray(arrays.src), np.asarray(arrays.run), np.asarray(arrays.event))])
    return ext[order]


def event_links(entry, arrays, ext_links, ev):
    """Links of one event as (k, hit, E): k = index into the event's shower list of read_showers, hit = record index,
    E = energy the shower takes from the hit (-1: the method links the hit without saying how much it takes)."""
    if ext_links is not None:
        lk = ext_links[ev]
        return np.asarray(lk["sh"]), np.asarray(lk["hit"]), np.asarray(lk["E"])
    lk_sh, lk_hit, lk_E = (np.asarray(arrays[k][ev]) for k in ("lk_sh", "lk_hit", "lk_E"))
    if entry["tag_index"] == "neutral":
        keep = np.asarray(arrays.neu_sys[ev]) != 0
        bases = [(np.asarray(arrays.neu_sh[ev])[keep], 0), (np.asarray(arrays.neu_sh2[ev])[keep], 1)]
        k_of_global = {}
        for base, _ in bases:
            for k, g in enumerate(base):
                if g >= 0:
                    k_of_global.setdefault(int(g), k)
    else:
        method = np.asarray(arrays.sh_method[ev])
        globals_ = np.flatnonzero(method == int(entry["tag_index"]))
        k_of_global = {int(g): k for k, g in enumerate(globals_)}
    sel = np.array([int(g) in k_of_global for g in lk_sh], dtype=bool)
    k = np.array([k_of_global[int(g)] for g in lk_sh[sel]], dtype=int)
    return k, lk_hit[sel], lk_E[sel]


_PROFILE = {}


def ilreco_profile_file(name):
    """ilreco's shower-profile table prof_<name>.dat (https://github.com/emcal/ilreco, folder data/). Only the
    reference methods that link hits without energies need it; AI methods never do. Folder: env ILRECO_DATA."""
    import os
    folder = Path(os.environ.get("ILRECO_DATA", REPO / "external" / "ilreco" / "data"))
    path = folder / f"prof_{name}.dat"
    if not path.exists():
        raise SystemExit(f"{path} not found: set ILRECO_DATA to the data/ folder of a clone of https://github.com/emcal/ilreco")
    return path


def profile_fraction(dx_cells, dy_cells, name="pwo"):
    """Mean cell fraction of ilreco's shower-profile table (bilinear, 0 beyond 5 cells), the rule the ruler uses to
    split hits a method links without energies (the reference ECAL, EF1)."""
    if name not in _PROFILE:
        data = np.loadtxt(ilreco_profile_file(name))
        table = np.zeros((502, 502))
        i, j = data[:, 0].astype(int), data[:, 1].astype(int)
        table[i, j] = data[:, 2]; table[j, i] = data[:, 2]
        _PROFILE[name] = table
    t = _PROFILE[name]
    ax, ay = np.abs(dx_cells * 100.0), np.abs(dy_cells * 100.0)
    i, j = ax.astype(int), ay.astype(int)
    inside = (i < 500) & (j < 500)
    i, j = np.minimum(i, 499), np.minimum(j, 499)
    wx, wy = ax - i, ay - j
    f = t[i, j] * (1 - wx) * (1 - wy) + t[i + 1, j] * wx * (1 - wy) + t[i, j + 1] * (1 - wx) * wy + t[i + 1, j + 1] * wx * wy
    return np.where(inside, f, 0.0)


def read_block_truth(path, light_guide=0.0):
    """Side file of the ecal loop's HDGeant4: {(event, det, row, col): {owner: E}} summed over the block's hit slots.

    With light_guide > 0 it returns two maps: this one and the shares map, whose glass entries hold
    E + light_guide x Elg (the owner's part of the hit energy as mcsmear builds it); crystals keep E. Users that split
    a hit's energy among owners take the shares map; users that sum a photon's deposits keep E."""
    out, shares = {}, {}
    data = np.loadtxt(path, usecols=(1, 2, 3, 4, 6, 7, 8), ndmin=2)   # np.loadtxt reads .gz files directly
    for event, det, row, col, owner, E, Elg in data:
        key = (int(event), int(det), int(row), int(col))
        d = out.setdefault(key, {})
        d[int(owner)] = d.get(int(owner), 0.0) + E
        if light_guide:
            s_ = shares.setdefault(key, {})
            s_[int(owner)] = s_.get(int(owner), 0.0) + E + (light_guide * Elg if int(det) == 2 else 0.0)
    return (out, shares) if light_guide else out


def own_truth_shower_time(arrays, ev, ids):
    """Earliest time of the truth shower of each photon's own track at a face, NaN when it has none (change 1):
    every row with tsh_itrack == id counts. tsh_primary is Geant4's parent == 0 and is false for every photon HDGeant4
    creates in a decay (pi0 -> gamma gamma of eta -> 3 pi0, eta-pi0gg, bggen), although such a photon carries its own
    positive id; requiring it flagged every decay photon."""
    itrack = np.asarray(arrays.tsh_itrack[ev]); tsh_t = np.asarray(arrays.tsh_t[ev])
    return np.array([tsh_t[itrack == i].min() if np.any(itrack == i) else np.nan for i in ids])


def true_photons(arrays, defs):
    """Thrown photons carried in a straight line from their vertex to the face of the detector they point at.

    Per event: E, x, y (on the face), z_face, vertex, momentum, time at the face (from the photon's own truth shower,
    NaN otherwise) and converted. The flag `converted` means "interacted upstream of the block fronts": no truth shower
    of the photon's own track at a face (simulated fronts 636.91 / 624.62 cm). On generator photons that is a pair
    conversion, or for 0.08% of photons a scatter off the line (99.4%); it does not mean "lost": a photon
    converted a few tens of cm before the face lands as one shower (the "does not land" flag, landed_flags, says that).
    The face switch (crystal face inside the crystal square) is taken about the calorimeter centre."""
    faces, half = defs["face_z_cm"], defs["crystal_half_width_cm"]
    cx, cy = calorimeter_centre(defs)
    out = []
    for ev in range(len(arrays)):
        pdg = np.asarray(arrays.thr_pdg[ev]); E = np.asarray(arrays.thr_E[ev])
        sel = (pdg == 22) & (E >= defs["true_photon_min_GeV"])
        ids = np.asarray(arrays.thr_id[ev])[sel]
        px, py, pz = (np.asarray(arrays[f"thr_p{c}"][ev])[sel] for c in "xyz")
        vx, vy, vz = (np.asarray(arrays[f"thr_v{c}"][ev])[sel] for c in "xyz")
        ok = pz > 0
        zf = np.full(len(ids), faces["crystals"])
        xe = vx + px / np.where(ok, pz, 1) * (zf - vz); ye = vy + py / np.where(ok, pz, 1) * (zf - vz)
        glass = np.maximum(np.abs(xe - cx), np.abs(ye - cy)) >= half
        zf = np.where(glass, faces["glass"], zf)
        x = vx + px / np.where(ok, pz, 1) * (zf - vz); y = vy + py / np.where(ok, pz, 1) * (zf - vz)
        t = own_truth_shower_time(arrays, ev, ids)
        out.append(dict(E=E[sel][ok], x=x[ok], y=y[ok], z=zf[ok], vx=vx[ok], vy=vy[ok], vz=vz[ok], t=t[ok], converted=np.isnan(t[ok]), id=ids[ok],
                        px=px[ok], py=py[ok], pz=pz[ok]))
    return out


# ---- "does not land" (change 2) ------------------------------------------------------------------------------
def depth_correction(defs, det, E, tan, threshold, face_z):
    """Radial shift (cm) of a photon's deposit centre from its face point by the shower depth: a(E) + D(E) tan(theta),
    nodes of 400_score.yaml landed.depth_nodes interpolated in ln E and extrapolated linearly in ln E beyond the end
    nodes (as 711_face_point.radial_correction); D is carried from the face planes it was measured behind to face_z."""
    L = defs["landed"]
    q = L["depth_nodes"]["threshold" if threshold else "twins"][det]
    lx = np.log(np.asarray(q["E"], float)); le = np.log(np.clip(np.asarray(E, float), 0.02, None))

    def lin(vals):
        vals = np.asarray(vals, float)
        v = np.interp(le, lx, vals)
        lo, hi = le < lx[0], le > lx[-1]
        v[lo] = vals[0] + (vals[1] - vals[0]) / (lx[1] - lx[0]) * (le[lo] - lx[0])
        v[hi] = vals[-1] + (vals[-1] - vals[-2]) / (lx[-1] - lx[-2]) * (le[hi] - lx[-1])
        return v
    face_shift = np.where(np.asarray(face_z) > 630.0, L["measured_at_face_z_cm"]["crystals"] - defs["face_z_cm"]["crystals"],
                          L["measured_at_face_z_cm"]["glass"] - defs["face_z_cm"]["glass"])
    return lin(q["a1"]) + (lin(q["D1"]) + face_shift) * np.asarray(tan, float)


def landed_flags(entry, arrays, truth, block_truth, defs):
    """Per event, whether each thrown photon lands as one shower at its face point (change 2), from the block
    truth alone: response-scaled deposit in read-out blocks >= containment_min x E, and the deposit centre of its main
    detector within one pitch of the face point after the depth correction (radial along the photon's transverse
    direction; the tangential offset counts whole). The response per detector and energy bin comes from this entry's
    own unflagged photons of the core region. None when a detector's core holds fewer than 30 such photons above 0.5 GeV
    (the row is then not written)."""
    L = defs["landed"]
    files = entry["file"] if isinstance(entry["file"], list) else [entry["file"]]
    threshold = any(m in str(f) for f in files for m in L["threshold_campaigns"])
    rbins = np.asarray(L["response_ebins_GeV"], float)
    cols = {k: [] for k in ("E", "x", "y", "z", "px", "py", "pz", "converted", "region", "dep1", "dep2", "c1x", "c1y", "c2x", "c2y")}
    n_per_event = []
    for ev in range(len(arrays)):
        tr = truth[ev]
        n_per_event.append(len(tr["E"]))
        if not len(tr["E"]):
            continue
        src, event = int(arrays.src[ev]), int(arrays.event[ev])
        hd, hr, hc, hx, hy = (np.asarray(arrays[b][ev]) for b in ("hit_det", "hit_row", "hit_col", "hit_x", "hit_y"))
        owners = [block_truth.get((src, event, int(d), int(r), int(c)), {}) for d, r, c in zip(hd, hr, hc)]
        for k in ("E", "x", "y", "z", "px", "py", "pz", "converted"):
            cols[k] += list(tr[k])
        cols["region"] += list(region_of(tr["x"], tr["y"], defs))
        for pid in tr["id"]:
            e_own = np.array([o.get(int(pid), 0.0) for o in owners])
            for det in (1, 2):
                m = (hd == det) & (e_own > 0)
                s_ = float(e_own[m].sum())
                cols[f"dep{det}"].append(s_)
                cols[f"c{det}x"].append(float(np.sum(e_own[m] * hx[m]) / s_) if s_ > 0 else np.nan)
                cols[f"c{det}y"].append(float(np.sum(e_own[m] * hy[m]) / s_) if s_ > 0 else np.nan)
    c = {k: np.asarray(v) for k, v in cols.items()}
    if not len(c["E"]):
        return None
    E = c["E"].astype(float)
    rbin = np.clip(np.searchsorted(rbins, E, side="right") - 1, 0, len(rbins) - 2)
    response = {}
    for det, core in ((1, "crystals"), (2, "glass")):
        frac = c[f"dep{det}"] / E
        sel = (c["region"] == core) & ~c["converted"].astype(bool)
        above = sel & (E > 0.5)
        if above.sum() < 30:
            return None
        whole = float(np.median(frac[above]))
        per_bin = np.array([float(np.median(frac[sel & (rbin == b)])) if np.sum(sel & (rbin == b)) >= 30 else whole for b in range(len(rbins) - 1)])
        response[det] = per_bin[rbin]
    s1, s2 = c["dep1"] / response[1], c["dep2"] / response[2]
    containment = (s1 + s2) / E
    main_crystal = s1 >= s2
    cx_ = np.where(main_crystal, c["c1x"], c["c2x"]); cy_ = np.where(main_crystal, c["c1y"], c["c2y"])
    pt = np.hypot(c["px"], c["py"])
    ux = np.where(pt > 0, c["px"] / np.where(pt > 0, pt, 1), 1.0); uy = np.where(pt > 0, c["py"] / np.where(pt > 0, pt, 1), 0.0)
    tan = pt / c["pz"]
    rad = (cx_ - c["x"]) * ux + (cy_ - c["y"]) * uy
    tng = -(cx_ - c["x"]) * uy + (cy_ - c["y"]) * ux
    corr = np.where(main_crystal, depth_correction(defs, "crystals", E, tan, threshold, c["z"]),
                    depth_correction(defs, "glass", E, tan, threshold, c["z"]))
    pitch = np.where(main_crystal, L["pitch_cm"]["crystals"], L["pitch_cm"]["glass"])
    with np.errstate(invalid="ignore"):
        lands = (containment >= L["containment_min"]) & (np.hypot(rad - corr, tng) < pitch)
    lands = np.where(np.isfinite(cx_), lands, False)
    return np.split(lands, np.cumsum(n_per_event)[:-1])


# ---- matching of showers to thrown photons ------------------------------------------------------------------------------
def photon_match_radius(regions_of_photons, faces_z, defs):
    """Match radius of each thrown photon: the radius of its region; a photon outside the acceptance (region "") gets
    the radius of the face it points at (crystal face: crystals, else glass)."""
    radius = defs["match_radius_cm"]
    unscored = np.where(np.asarray(faces_z) > 630.0, radius["crystals"], radius["glass"])
    return np.array([radius[r] if r else u for r, u in zip(regions_of_photons, unscored)], dtype=float)


def shower_owners(scored):
    """Which thrown photons own showers in the one-to-one assignment, in the nearest-shower test of found_once_right
    and in the fake count (owner change): every thrown photon, scored or not. A photon outside the acceptance
    (in the beam hole, beyond the glass) still produces its shower; with only scored photons as owners, that shower
    counted as an extra shower (a split) of a scored neighbour, or as a fake. Only scored photons are counted."""
    return np.ones(len(scored), dtype=bool)


def one_to_one(dist, radius, takes_part):
    """Greedy one-to-one assignment, nearest pairs first, of showers to the photons that take part, within each
    photon's radius. dist[i] = face distance of every shower to photon i. Returns {photon: shower}, {shower: photon}."""
    cand = sorted((float(dist[a][j]), a, int(j)) for a in range(len(dist)) if takes_part[a] for j in np.flatnonzero(dist[a] < radius[a]))
    shower_of, owner_of = {}, {}
    for _, a, j in cand:
        if a not in shower_of and j not in owner_of:
            shower_of[a] = j; owner_of[j] = a
    return shower_of, owner_of


def partner_distance(tx, ty):
    """Distance on the face from each thrown photon to the nearest other thrown photon of the event (inf when alone)."""
    n = len(tx)
    if n < 2:
        return np.full(n, np.inf)
    d = np.hypot(tx[:, None] - tx[None, :], ty[:, None] - ty[None, :])
    np.fill_diagonal(d, np.inf)
    return d.min(axis=1)


def distance_class(partner_d, radius):
    """distance classes of found_right_1to1: the nearest other thrown photon inside the match radius ("close"),
    one to two radii ("1to2radii"), or two radii and beyond, or none ("isolated", 's guard row)."""
    if partner_d < radius:
        return "close"
    return "1to2radii" if partner_d < 2 * radius else "isolated"


def entry_definitions(entry, defs):
    """The definitions for one entry: a sample whose photons start in front of the calorimeter sets its own
    shadow_from_outside_cm in its score-inputs entry (the calorimeter's own edge, about 3 cm); every other
    value comes from 400_score.yaml."""
    if entry.get("shadow_from_outside_cm") is None:
        return defs
    return {**defs, "shadow_from_outside_cm": float(entry["shadow_from_outside_cm"])}


# ---- simulation rows ------------------------------------------------------------------------------------------------
def score_sim(entry, arrays, defs, rows, records_out=None):
    """records_out (optional list): receives one item per scored true photon, {src, run, event, id, i, rec}, rec the
    photon's record of the rows below (1018_common_subset.py); the rows do not depend on it."""
    defs = entry_definitions(entry, defs)
    regions, bins = defs["regions"], defs["energy_bins_GeV"]
    all_regions = set(defs["all_regions"])
    showers = read_showers(arrays, entry)
    truth = true_photons(arrays, defs)

    block_truth = share_truth = None
    if entry.get("truth"):   # keyed (file index, event, det, row, col) when the entry holds several tasks
        truths = entry["truth"] if isinstance(entry["truth"], list) else [entry["truth"]]
        block_truth, share_truth = {}, {}
        light_guide = defs["share_light_guide_scale"]
        for k, path in enumerate(truths):
            sums, shares_map = read_block_truth(path, light_guide) if light_guide else (read_block_truth(path),) * 2
            for key, owners in sums.items():
                block_truth[(k,) + key] = owners
            for key, owners in shares_map.items():
                share_truth[(k,) + key] = owners
    lands = landed_flags(entry, arrays, truth, block_truth, defs) if block_truth is not None else None
    ext_links = read_ext(entry, arrays)["lk"] if entry.get("showers") else None   # same event order as read_showers

    tol, loose = defs["found_right"], defs["found_right_loose"]
    records = []   # one per scored true photon
    pair_records = []   # one per two-photon event (pair samples)
    close_pairs = []   # pairs of scored photons closer than the larger of their match radii (pair-level row)
    event_masses = []   # two-photon decays: mass of the two matched showers, None when not both found
    fake_count, merged_count, shower_count = 0, 0, 0
    n_events = len(arrays)
    for ev in range(n_events):
        tr = truth[ev]
        tE, tx, ty, tz, tt = tr["E"], tr["x"], tr["y"], tr["z"], tr["t"]
        sh = {k: np.asarray(v[ev]) for k, v in showers.items()}
        good = sh["E"] >= defs["shower_min_GeV"]
        shares = event_shares(entry, arrays, ext_links, ev, sh) if share_truth is not None else None
        sh = {k: v[good] for k, v in sh.items()}
        k_of_good = np.flatnonzero(good)
        n_sh = len(sh["E"])
        shower_count += n_sh
        treg = region_of(tx, ty, defs)
        scored = treg != ""
        owners = shower_owners(scored)
        radius = photon_match_radius(treg, tz, defs)
        partner_d = partner_distance(tx, ty)
        dist, off_x, off_y = [], [], []
        for i in range(len(tE)):
            px, py = project_from_vertex(sh["x"], sh["y"], sh["z"], tz[i], tr["vx"][i], tr["vy"][i], tr["vz"][i])
            dist.append(np.hypot(px - tx[i], py - ty[i])); off_x.append(px - tx[i]); off_y.append(py - ty[i])
        shower_of, owner_of = one_to_one(dist, radius, owners)
        not_counted = {j for j, a in owner_of.items() if not scored[a]}   # showers given to unscored photons
        # nearest shower within the radius: of each scored photon among all showers (efficiency, residuals, split and
        # merged showers), and among the showers that count for found_once_right
        matched_showers = np.zeros(n_sh, dtype=int)
        once_nearest = {}
        for i in np.flatnonzero(scored):
            inside = np.flatnonzero(dist[i] < radius[i])
            if len(inside):
                matched_showers[inside[np.argmin(dist[i][inside])]] += 1
            counted = np.array([j for j in inside if int(j) not in not_counted], dtype=int)
            if len(counted):
                once_nearest[i] = (int(counted[np.argmin(dist[i][counted])]), len(counted))
        # a shower is a fake when it is the nearest within the radius of no photon that owns showers
        near_any = set()
        for i in np.flatnonzero(owners):
            inside = np.flatnonzero(dist[i] < radius[i])
            if len(inside):
                near_any.add(int(inside[np.argmin(dist[i][inside])]))
        fake_count += n_sh - len(near_any)
        merged_count += int(np.sum(matched_showers >= 2))   # nearest shower of two or more scored photons
        once_shared = {}
        for j, _ in once_nearest.values():
            once_shared[j] = once_shared.get(j, 0) + 1
        right_1to1 = {}
        ev_records = {}
        for i in np.flatnonzero(scored):
            d = dist[i]
            inside = np.flatnonzero(d < radius[i])
            rec = {"region": treg[i], "E": tE[i], "n_inside": len(inside), "converted": bool(tr["converted"][i]),
                   "class": distance_class(partner_d[i], radius[i])}
            if lands is not None:
                rec["landed"] = bool(lands[ev][i])
            if len(inside):
                j = inside[np.argmin(d[inside])]
                rec.update(j=int(j), dE=(sh["E"][j] - tE[i]) / tE[i], dx=off_x[i][j], dy=off_y[i][j], dt=sh["t"][j] - tt[i],
                           sE=sh["sE"][j], sx=sh["sx"][j], sy=sh["sy"][j], st=sh["st"][j], Erec=sh["E"][j])
                if shares is not None:
                    rec.update(share_stats(shares, k_of_good[j], tr["id"][i], arrays, ev, share_truth))
            # headline of the autoresearch loop: found once (one counted shower within the match radius, and that
            # shower is the nearest of no other scored photon) and right (energy and position within the tolerances)
            ok = False
            if i in once_nearest:
                j1, n_counted = once_nearest[i]
                if n_counted == 1 and once_shared[j1] == 1:
                    ok = abs((sh["E"][j1] - tE[i]) / tE[i]) < tol["energy_rel"] and d[j1] < tol["position_cm"][treg[i]]
            rec["found_right"] = ok
            # one-to-one version: a photon is right when it holds a shower, no shower that went to no photon
            # lies within its radius, and energy and position are within the tolerances (loose: per region)
            ok = ok_loose = False
            if i in shower_of:
                j = shower_of[i]
                extra = [k for k in inside if int(k) not in owner_of]
                dE1 = abs((sh["E"][j] - tE[i]) / tE[i])
                near = d[j] < tol["position_cm"][treg[i]]
                ok = not extra and near and dE1 < tol["energy_rel"]
                ok_loose = not extra and near and dE1 < loose["energy_rel"][treg[i]]
            rec["found_right_1to1"] = ok
            rec["found_right_1to1_loose"] = ok_loose
            right_1to1[i] = ok
            ev_records[i] = rec
            records.append(rec)
            if records_out is not None:
                records_out.append({"src": int(arrays.src[ev]), "run": int(arrays.run[ev]), "event": int(arrays.event[ev]),
                                    "id": int(tr["id"][i]), "i": int(i), "rec": rec})
        # pair-level row: both photons of a close pair right; per pair, by the lower energy
        idx = np.flatnonzero(scored)
        for a_ in range(len(idx)):
            for b_ in range(a_ + 1, len(idx)):
                i, k = idx[a_], idx[b_]
                if np.hypot(tx[i] - tx[k], ty[i] - ty[k]) < max(radius[i], radius[k]):
                    close_pairs.append({"E": float(min(tE[i], tE[k])), "both": right_1to1[i] and right_1to1[k],
                                        "in_all": treg[i] in all_regions and treg[k] in all_regions})
        if entry.get("mass") in ("eta", "pi0") and len(tE) == 2:
            ev_recs = [ev_records[0], ev_records[1]] if all(scored) else []
            if len(ev_recs) == 2 and all("dE" in r for r in ev_recs) and ev_recs[0]["j"] != ev_recs[1]["j"]:
                j0, j1 = ev_recs[0]["j"], ev_recs[1]["j"]
                vz = float(tr["vz"][0])
                event_masses.append(pair_mass(sh["E"][j0], sh["x"][j0], sh["y"][j0], sh["z"][j0], sh["E"][j1], sh["x"][j1], sh["y"][j1], sh["z"][j1], vz))
            else:
                event_masses.append(None)
        if entry.get("pairs") and len(tE) == 2 and all(scored):
            # two-photon separation: both photons found by distinct showers, each within the energy tolerance
            ev_recs = [ev_records[0], ev_records[1]]
            ok = all("dE" in r and abs(r["dE"]) < defs["pair_energy_tolerance"] for r in ev_recs) and ev_recs[0].get("j") != ev_recs[1].get("j")
            pair_records.append({"d": float(np.hypot(tx[0] - tx[1], ty[0] - ty[1])), "ok": ok,
                                 "region": treg[0] if treg[0] == treg[1] else "mixed", "E": float(min(tE)),
                                 "in_all": treg[0] in all_regions and treg[1] in all_regions})

    key = {"method": entry["method"], "sample": entry["sample"], "split": entry["split"], "kind": "sim"}
    def add(region, ebin, quantity, stat, value_key="value", err_key="err"):
        if stat is None:
            return
        rows.append({**key, "region": region, "ebin": ebin, "quantity": quantity,
                     "value": round_sig(stat[value_key]), "err": round_sig(stat[err_key]), "n": int(stat["n"])})

    add("all", "all", "fake_showers_per_shower", fraction(fake_count, shower_count))
    add("all", "all", "merged_showers_per_shower", fraction(merged_count, shower_count))
    for region in list(regions) + ["shadow", "all"]:
        for b_i in range(len(bins) - 1):
            lo, hi = bins[b_i], bins[b_i + 1]
            ebin = f"{lo:g}-{hi:g}"
            sel = [r for r in records if (r["region"] in all_regions if region == "all" else r["region"] == region) and lo <= r["E"] < hi]
            if not sel:
                continue
            found = [r for r in sel if "dE" in r]
            add(region, ebin, "efficiency", fraction(len(found), len(sel)))
            add(region, ebin, "found_once_right", fraction(sum(r["found_right"] for r in sel), len(sel)))
            add(region, ebin, "found_right_1to1", fraction(sum(r["found_right_1to1"] for r in sel), len(sel)))
            add(region, ebin, "found_right_1to1_loose", fraction(sum(r["found_right_1to1_loose"] for r in sel), len(sel)))
            for cls in ("close", "1to2radii", "isolated"):
                in_cls = [r for r in sel if r["class"] == cls]
                add(region, ebin, f"found_right_1to1_{cls}", fraction(sum(r["found_right_1to1"] for r in in_cls), len(in_cls)))
            if lands is not None:
                landed = [r for r in sel if r["landed"]]
                add(region, ebin, "found_right_1to1_landed", fraction(sum(r["found_right_1to1"] for r in landed), len(landed)))
            add(region, ebin, "split_fraction", fraction(sum(r["n_inside"] >= 2 for r in sel), len(sel)))
            add(region, ebin, "converted_fraction", fraction(sum(r["converted"] for r in sel), len(sel)))
            if len(found) < 10:
                continue
            a = {k: np.array([r[k] for r in found]) for k in ("dE", "dx", "dy", "dt", "sE", "sx", "sy", "st", "Erec", "E")}
            for name, vals in (("energy", a["dE"]), ("x_cm", a["dx"]), ("y_cm", a["dy"]), ("time_ns", a["dt"])):
                s = robust(vals)
                if s:
                    add(region, ebin, f"{name}_bias", s, "median", "median_err")
                    add(region, ebin, f"{name}_resolution", s, "width", "width_err")
            # the same widths over the photons found right in the one-to-one assignment only (a pair photon whose
            # shower also took its neighbour is left out: "successfully split"); added rows, the rows above unchanged
            right = [r for r in found if r["found_right_1to1"]]
            if len(right) >= 10:
                for name, k_ in (("energy", "dE"), ("x_cm", "dx"), ("y_cm", "dy")):
                    s_ = robust(np.array([r[k_] for r in right]))
                    if s_:
                        add(region, ebin, f"{name}_bias_right1to1", s_, "median", "median_err")
                        add(region, ebin, f"{name}_resolution_right1to1", s_, "width", "width_err")
            # pulls: residual over the method's own error; an error of zero is counted, not divided by
            for name, resid, err in (("energy", a["Erec"] - a["E"], a["sE"]), ("x", a["dx"], a["sx"]),
                                     ("y", a["dy"], a["sy"]), ("time", a["dt"], a["st"])):
                add(region, ebin, f"{name}_error_zero_fraction", fraction(int(np.sum(err <= 0)), len(err)))
                ok = err > 0
                s = robust(resid[ok] / err[ok])
                if s:
                    add(region, ebin, f"{name}_pull_width", s, "width", "width_err")
                    add(region, ebin, f"{name}_pull_mean", s, "median", "median_err")
            # shares against the per-particle truth (side file): energy-weighted share error, energy rebuilt from shares
            with_shares = [r for r in found if r.get("share_err") is not None]
            if len(with_shares) >= 10:
                for name, key_ in (("share_error", "share_err"), ("share_energy", "share_dE")):
                    st_ = robust([r[key_] for r in with_shares])
                    if st_:
                        add(region, ebin, f"{name}_median", st_, "median", "median_err")
                        add(region, ebin, f"{name}_width", st_, "width", "width_err")
            # calibration of the error bands: share of truths inside the +-1 sigma band (0.68 expected)
            for name, resid, err in (("energy", a["Erec"] - a["E"], a["sE"]), ("x", a["dx"], a["sx"])):
                ok = err > 0
                add(region, ebin, f"{name}_band68_coverage", fraction(int(np.sum(np.abs(resid[ok]) < err[ok])), int(np.sum(ok))))
    # pair-level row of the close class: close pairs of photons of all_regions, both right
    for b_i in range(len(bins) - 1):
        lo, hi = bins[b_i], bins[b_i + 1]
        sel = [p for p in close_pairs if p["in_all"] and lo <= p["E"] < hi]
        add("all", f"{lo:g}-{hi:g}", "close_pair_both_right", fraction(sum(p["both"] for p in sel), len(sel)))

    # two-photon separation: fraction of pairs resolved per distance bin on the face, and the distance of 50%
    if pair_records:
        edges = defs["pair_distance_bins_cm"]
        for region in ("crystals", "glass", "boundary", "all"):
            sel = [r for r in pair_records if (r["in_all"] if region == "all" else r["region"] == region)]
            if len(sel) < 20:
                continue
            fr = []
            for lo, hi in zip(edges[:-1], edges[1:]):
                b = [r for r in sel if lo <= r["d"] < hi]
                st = fraction(sum(r["ok"] for r in b), len(b))
                add(region, f"{lo:g}-{hi:g}cm", "pair_resolved_fraction", st)
                fr.append((0.5 * (lo + hi), st["value"] if st else None))
            # first crossing of 0.5 from below, linear between bin centres
            d50 = None
            for (d0, f0), (d1, f1) in zip(fr[:-1], fr[1:]):
                if f0 is not None and f1 is not None and f0 < 0.5 <= f1:
                    d50 = d0 + (0.5 - f0) * (d1 - d0) / (f1 - f0)
                    break
            if d50 is not None:
                rows.append({**key, "region": region, "ebin": "all", "quantity": "pair_distance_50pct_cm", "value": round_sig(d50), "err": None, "n": len(sel)})

    # two-photon decays (pi0, eta -> gamma gamma): mass of the two showers matched to the two true photons, so that the
    # row measures the mass resolution of the method; the share of events with both photons found is its efficiency
    if entry.get("mass") in ("eta", "pi0"):
        masses = [m for m in event_masses if m is not None]
        s_ = robust(masses)
        add("all", "all", f"{entry['mass']}_mass_peak_GeV", s_, "median", "median_err")
        add("all", "all", f"{entry['mass']}_mass_width_GeV", s_, "width", "width_err")
        add("all", "all", "both_photons_found_fraction", fraction(len(masses), len(event_masses)))


def event_shares(entry, arrays, ext_links, ev, sh):
    """Matrix of the energy each shower of the event takes from each record hit (GeV), shape (n_hits, n_showers).
    Links without energies (the reference ECAL, EF1) are split among the showers linking the hit by E_k times the
    PbWO4 profile fraction at the hit."""
    hit_E = np.asarray(arrays.hit_E[ev])
    taken = np.zeros((len(hit_E), len(sh["E"])))
    k, hit, E = event_links(entry, arrays, ext_links, ev)
    ok = (hit >= 0) & (k < len(sh["E"]))
    k, hit, E = k[ok], hit[ok], E[ok]
    split = E >= 0
    np.add.at(taken, (hit[split], k[split]), E[split])
    if np.any(~split):
        hx, hy = np.asarray(arrays.hit_x[ev]), np.asarray(arrays.hit_y[ev])
        kk, hh = k[~split], hit[~split]
        w = sh["E"][kk] * profile_fraction((hx[hh] - sh["x"][kk]) / 2.087, (hy[hh] - sh["y"][kk]) / 2.087)
        norm = np.zeros(len(hit_E)); np.add.at(norm, hh, w)
        frac = np.divide(w, norm[hh], out=np.zeros_like(w), where=norm[hh] > 0)
        np.add.at(taken, (hh, kk), frac * hit_E[hh])
    return taken


def share_stats(taken, k, photon_id, arrays, ev, block_truth):
    """Energy-weighted share error of shower k against the true shares of the photon (sum over hits of
    E_i |S_ik - T_ip| over sum of E_i T_ip), and the shower energy rebuilt from its shares against the photon's true
    deposit in the record hits (relative)."""
    event, src = int(arrays.event[ev]), int(arrays.src[ev])
    det, row, col, hit_E = (np.asarray(arrays[b][ev]) for b in ("hit_det", "hit_row", "hit_col", "hit_E"))
    T = np.zeros(len(hit_E))
    for i in range(len(hit_E)):
        owners = block_truth.get((src, event, int(det[i]), int(row[i]), int(col[i])))
        if owners:
            total = sum(owners.values())
            T[i] = owners.get(int(photon_id), 0.0) / total if total > 0 else 0.0
    S = np.divide(taken[:, k], hit_E, out=np.zeros(len(hit_E)), where=hit_E > 0)
    true_dep = float(np.sum(T * hit_E))
    if true_dep <= 0:
        return {"share_err": None}
    return {"share_err": float(np.sum(hit_E * np.abs(S - T)) / true_dep), "share_dE": float(np.sum(S * hit_E)) / true_dep - 1.0}


def pair_mass(E1, x1, y1, z1, E2, x2, y2, z2, z_target):
    v1 = np.array([x1, y1, z1 - z_target]); v2 = np.array([x2, y2, z2 - z_target])
    cos = np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2))
    return float(np.sqrt(max(2 * E1 * E2 * (1 - cos), 0.0)))


# ---- data rows (also on simulated records, kind "simdata", for the data-over-simulation ratios) ----------------------
def score_data(entry, arrays, defs, rows):
    defs = entry_definitions(entry, defs)
    d, regions, z_target = defs["data"], defs["regions"], defs["target_z_cm"]
    all_regions = set(defs["all_regions"])
    showers = read_showers(arrays, entry)
    ebins = d["pair_energy_bins_GeV"]
    ebin_names = [f"{lo:g}-{hi:g}" for lo, hi in zip(ebins[:-1], ebins[1:])]
    pairs = {(ch, r, e): [] for ch in ("pi0", "eta") for r in list(regions) + ["shadow", "all"] for e in ebin_names + ["all"]}
    for ev in range(len(arrays)):
        sh = {k: np.asarray(v[ev]) for k, v in showers.items()}
        good = sh["E"] >= d["pair_min_GeV"]
        sh = {k: v[good] for k, v in sh.items()}
        n = len(sh["E"])
        if n < 2 or n > d["max_showers"]:
            continue
        # regions by the shower's position without the acceptance, so that a region means the same area of
        # the face in photon rows and in pair rows; "all" holds the pairs whose lower-energy photon is in all_regions
        sh_reg = region_of(sh["x"], sh["y"], defs, accept=False)
        for i in range(n):
            for j in range(i + 1, n):
                m = pair_mass(sh["E"][i], sh["x"][i], sh["y"][i], sh["z"][i], sh["E"][j], sh["x"][j], sh["y"][j], sh["z"][j], z_target)
                low = i if sh["E"][i] < sh["E"][j] else j
                reg = sh_reg[low]
                e_low = sh["E"][low]
                eb = next((nm for nm, lo, hi in zip(ebin_names, ebins[:-1], ebins[1:]) if lo <= e_low < hi), None)
                for channel in ("pi0", "eta"):
                    if channel == "eta" and e_low < d["eta_min_pair_GeV"]:
                        continue
                    for r_ in ([reg] if reg else []) + (["all"] if reg in all_regions else []):
                        pairs[(channel, r_, "all")].append(m)
                        if eb and channel == "pi0":
                            pairs[(channel, r_, eb)].append(m)
    kind = "simdata" if entry["kind"] == "simdata" else "data"
    key = {"method": entry["method"], "sample": entry["sample"], "split": entry["split"], "kind": kind}
    if entry.get("compare"):
        key["compare"] = entry["compare"]
    for (channel, region, ebin), masses in pairs.items():
        window = d["pi0_window_GeV"] if channel == "pi0" else d["eta_window_GeV"]
        fit = peak_fit(np.array(masses), window)
        if fit is None:
            continue
        for q in ("mean", "sigma", "signal"):
            rows.append({**key, "region": region, "ebin": ebin, "quantity": f"{channel}_peak_{q}", "value": round_sig(fit[q]),
                         "err": round_sig(fit[q + "_err"]), "n": int(fit["n"])})
    key = {**key, "ebin": "all"}
    # downstream check: share of default showers matched to a track (only the default chain carries the match)
    if entry["tag_index"] != "neutral" and not entry.get("showers"):
        sel = arrays.sh_method == int(entry["tag_index"])
        match = ak.flatten(arrays.sh_match[sel])
        known = match >= 0
        if ak.sum(known):
            st = fraction(int(ak.sum(match[known] == 1)), int(ak.sum(known)))
            rows.append({**key, "region": "all", "quantity": "track_matched_shower_fraction", "value": round_sig(st["value"]), "err": round_sig(st["err"]), "n": st["n"]})
    n_sh = int(ak.sum(ak.num(showers["E"])))
    rows.append({**key, "region": "all", "quantity": "showers_per_event", "value": round_sig(n_sh / max(len(arrays), 1)), "err": round_sig(np.sqrt(n_sh) / max(len(arrays), 1)), "n": len(arrays)})
    if "hit_E" in arrays.fields:
        hit_rows(entry, arrays, showers, defs, key, rows)


def hit_rows(entry, arrays, showers, defs, key, rows):
    """Detector-level rows for the simulation-against-data comparison (Phase 2): hit spectra and shower shapes."""
    det, E, t, flag = (ak.flatten(arrays[b]).to_numpy() for b in ("hit_det", "hit_E", "hit_t", "hit_flag"))
    ev = np.repeat(np.arange(len(arrays)), ak.num(arrays.hit_E).to_numpy())
    for d, name in ((1, "crystals"), (2, "glass")):
        m = (det == d) & ((flag & 3) == 0)   # the record proper: above 10 MeV, not a bad block
        if m.sum() < 10:
            continue
        rows.append({**key, "region": name, "quantity": "hits_per_event", "value": round_sig(m.sum() / len(arrays)), "err": round_sig(np.sqrt(m.sum()) / len(arrays)), "n": len(arrays)})
        q = np.percentile(E[m], [10, 50, 90])
        for pct, v in zip((10, 50, 90), q):
            rows.append({**key, "region": name, "quantity": f"hit_energy_p{pct}_GeV", "value": round_sig(v), "err": None, "n": int(m.sum())})
        st = fraction(int(np.sum(E[m] < 0.03)), int(m.sum()))
        rows.append({**key, "region": name, "quantity": "hit_fraction_below_30MeV", "value": round_sig(st["value"]), "err": round_sig(st["err"]), "n": st["n"]})
        # time structure: share of hits more than 10 ns from the event's highest hit of the detector (out of time)
        idx = np.flatnonzero(m)
        order = np.lexsort((-E[idx], ev[idx]))
        first = np.concatenate([[True], ev[idx][order][1:] != ev[idx][order][:-1]])
        ref = dict(zip(ev[idx][order][first], t[idx][order][first]))
        dt = t[idx] - np.array([ref[e] for e in ev[idx]])
        st = fraction(int(np.sum(np.abs(dt) > 10)), len(dt))
        rows.append({**key, "region": name, "quantity": "hit_fraction_out_of_time", "value": round_sig(st["value"]), "err": round_sig(st["err"]), "n": st["n"]})
    # shower shapes per region and energy: blocks with energy taken, largest share of the shower in one block
    if entry.get("showers") or "lk_sh" not in arrays.fields:
        return
    shapes = {}
    for evi in range(len(arrays)):
        sh = {k: np.asarray(v[evi]) for k, v in showers.items()}
        if len(sh["E"]) == 0:
            continue
        k, hit, Elk = event_links(entry, arrays, None, evi)
        hE = np.asarray(arrays.hit_E[evi])
        reg = region_of(sh["x"], sh["y"], defs, accept=False)
        for j in range(len(sh["E"])):
            sel = (k == j) & (hit >= 0)
            if not sel.any() or reg[j] == "":
                continue
            taken = np.where(Elk[sel] >= 0, Elk[sel], hE[hit[sel]])
            for lo, hi in ((1.0, 2.0), (2.0, 4.0)):
                if lo <= sh["E"][j] < hi:
                    shapes.setdefault((reg[j], f"{lo:g}-{hi:g}"), []).append((int(sel.sum()), float(taken.max() / max(taken.sum(), 1e-9))))
    for (region, ebin), v in shapes.items():
        v = np.array(v)
        for name, col in (("shower_blocks", 0), ("shower_max_block_fraction", 1)):
            s_ = robust(v[:, col])
            if s_:
                rows.append({**key, "region": region, "ebin": ebin, "quantity": f"{name}_median", "value": round_sig(s_["median"]), "err": round_sig(s_["median_err"]), "n": s_["n"]})


def ratio_rows(rows):
    """Data over simulation for every quantity both sides have (entries with the same `compare` group and method)."""
    sim = {(r["compare"], r["method"], r["region"], r["ebin"], r["quantity"]): r for r in rows if r.get("kind") == "simdata" and r.get("compare")}
    out = []
    for r in rows:
        if r.get("kind") != "data" or not r.get("compare"):
            continue
        s_ = sim.get((r["compare"], r["method"], r["region"], r["ebin"], r["quantity"]))
        if not s_ or not s_["value"] or r["value"] is None:
            continue
        v = r["value"] / s_["value"]
        err = None
        if r["err"] is not None and s_["err"] is not None and r["value"]:
            err = abs(v) * np.hypot(r["err"] / r["value"], s_["err"] / s_["value"])
        out.append({"method": r["method"], "sample": r["compare"], "split": r["split"], "kind": "ratio", "region": r["region"], "ebin": r["ebin"],
                    "quantity": r["quantity"], "value": round_sig(v), "err": round_sig(err), "n": min(r["n"], s_["n"])})
    return out


def peak_fit(masses, window):
    """Gaussian plus quadratic background, binned likelihood fit inside the window; None when too few entries or when
    the fit ends on a bound. The Gaussian is held near the known mass (pi0: 0.11-0.16 GeV, sigma 3-25 MeV; eta:
    0.50-0.60 GeV, sigma 8-60 MeV): on the data's large combinatorial background a free Gaussian slides to the window
    edge (Phase 2 test on smp-ref-pi0)."""
    from scipy.optimize import minimize
    m = masses[(masses >= window[0]) & (masses < window[1])]
    if len(m) < 50:
        return None
    counts, edges = np.histogram(m, bins=40, range=window)
    centres = 0.5 * (edges[1:] + edges[:-1])
    width = edges[1] - edges[0]
    mid = 0.5 * (window[0] + window[1])
    is_pi0 = window[1] < 0.3
    mu0 = 0.135 if is_pi0 else 0.548
    bounds = [(0, 10 * len(m)), (0.11, 0.16) if is_pi0 else (0.50, 0.60), (0.003, 0.025) if is_pi0 else (0.008, 0.060),
              (0, None), (None, None), (None, None)]

    def model(p):
        amp, mu, sig, b0, b1, b2 = p
        return np.clip(amp * width / (np.sqrt(2 * np.pi) * abs(sig)) * np.exp(-0.5 * ((centres - mu) / sig) ** 2)
                       + b0 + b1 * (centres - mid) + b2 * (centres - mid) ** 2, 1e-9, None)

    def nll(p):
        lam = model(p)
        return float(np.sum(lam - counts * np.log(lam)))

    best = None
    for sigma_start in (0.04, 0.07, 0.12):
        guess = [0.2 * len(m), mu0, sigma_start * mu0, max(np.median(counts), 1.0), 0.0, 0.0]
        res = minimize(nll, guess, method="L-BFGS-B", bounds=bounds)
        if best is None or res.fun < best.fun:
            best = res
    res = best
    on_bound = any(lo is not None and abs(v - lo) < 1e-6 * max(1, abs(lo)) or hi is not None and abs(v - hi) < 1e-6 * max(1, abs(hi))
                   for v, (lo, hi) in zip(res.x[:3], bounds[:3]))
    if not res.success or on_bound or res.x[0] <= 0:
        return None
    p = res.x
    n_par = len(p)
    h = np.zeros((n_par, n_par))
    steps = np.maximum(np.abs(p) * 1e-3, 1e-5)
    for i in range(n_par):
        for j in range(n_par):
            def f(di, dj):
                q = p.copy(); q[i] += di; q[j] += dj
                return nll(q)
            h[i, j] = (f(steps[i], steps[j]) - f(steps[i], -steps[j]) - f(-steps[i], steps[j]) + f(-steps[i], -steps[j])) / (4 * steps[i] * steps[j])
    try:
        errs = np.sqrt(np.abs(np.diag(np.linalg.inv(h))))
    except np.linalg.LinAlgError:
        errs = np.full(n_par, np.nan)
    return {"mean": p[1], "mean_err": errs[1], "sigma": abs(p[2]), "sigma_err": errs[2], "signal": p[0], "signal_err": errs[0], "n": len(m)}


# ---- jobs ------------------------------------------------------------------------------------------------------------
def score_time(entry, n_events, rows):
    if not entry.get("time") or not Path(entry["time"]).exists():
        return
    try:
        seconds = float(Path(entry["time"]).read_text().split()[0])
    except ValueError:   # a job whose timing line was not written
        return
    rows.append({"method": entry["method"], "sample": entry["sample"], "split": entry["split"], "kind": entry["kind"],
                 "region": "all", "ebin": "all", "quantity": "job_seconds_per_event", "value": round_sig(seconds / max(n_events, 1)), "err": None, "n": int(n_events)})


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--inputs", type=Path, required=True)
    parser.add_argument("--out", type=Path, default=Path("table.yaml"))
    args = parser.parse_args()
    defs = yaml.safe_load(DEFINITIONS.read_text())
    entries = yaml.safe_load(args.inputs.read_text())

    rows, sources = [], []
    for entry in entries:
        branches = ["run", "event"] + SHOWER_BRANCHES + NEUTRAL_BRANCHES + (TRUTH_BRANCHES if entry["kind"] == "sim" else [])
        if entry.get("truth"):
            branches += ["hit_det", "hit_row", "hit_col", "hit_E", "hit_x", "hit_y", "lk_sh", "lk_hit", "lk_E"]
        if entry["kind"] in ("data", "simdata"):
            branches += ["hit_det", "hit_E", "hit_t", "hit_flag", "lk_sh", "lk_hit", "lk_E"]
        branches = list(dict.fromkeys(branches))
        # a list of files is one sample (the skim files of a run set; the tasks of a simulation campaign)
        files = entry["file"] if isinstance(entry["file"], list) else [entry["file"]]
        arrays = ak.concatenate([ak.with_field(uproot.open(f)["ecal"].arrays(branches), k, "src") for k, f in enumerate(files)])
        # events in a fixed order: the record is keyed on file, run and event, never on the order a job wrote it in
        arrays = arrays[np.lexsort((np.asarray(arrays.event), np.asarray(arrays.run), np.asarray(arrays.src)))]
        (score_sim if entry["kind"] == "sim" else score_data)(entry, arrays, defs, rows)   # "data" and "simdata" both go to score_data
        score_time(entry, len(arrays), rows)
        sources.append({"method": entry["method"], "sample": entry["sample"], "file": entry["file"], "events": len(arrays),
                        "sha256": sha256(files[0]) if len(files) == 1 else hashlib.sha256("".join(sha256(f) for f in files).encode()).hexdigest()})

    rows += ratio_rows(rows)
    rows.sort(key=lambda r: (r["kind"], r["sample"], r["quantity"], r["region"], r["ebin"], r["method"]))
    header = {"schema": "ecal-ruler v1", "script_sha256": sha256(__file__), "definitions_sha256": sha256(DEFINITIONS),
              "inputs": str(args.inputs), "sources": sources}
    # job_seconds_per_event varies between identical runs: it is kept out of the part the repeat check compares
    text = "# The ruler of the ecal loop. Written by kit/score/400_score.py; never edit by hand.\n"
    text += yaml.safe_dump({"header": header}, sort_keys=False, width=200)
    text += yaml.safe_dump({"rows": rows}, sort_keys=False, width=200, default_flow_style=None)
    args.out.write_text(text)
    print(f"wrote {args.out}: {len(rows)} rows from {len(entries)} jobs")


if __name__ == "__main__":
    main()
