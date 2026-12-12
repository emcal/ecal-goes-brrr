#!/usr/bin/env python
"""Calibrate the ilreco method of the ecal loop on simulation: energy scale and error bands per grid and energy.

Reads ilreco showers files (210_ilreco_offline.py, written WITHOUT a calibration) and their event
records, matches showers to true single photons as the ruler does (kit/score/400_score.py: thrown photon carried to
the face, nearest shower within two pitches), and fits per grid (crystals, glass) in bins of log E:
  scale      median of E_true / E_ilreco               -> the energy correction (interpolated in log E)
  sigma_E    half the 16-84% range of E_true/E_corr - 1  -> relative energy error after the correction
  sigma_x    half the 16-84% range of the x residual    -> position error (cm)
Only photons without an upstream conversion and inside a region of the grid (not the boundary ring, not the inner
edge) enter: they define the response of a lone shower; the boundary and the merge are judged by the ruler.
Writes 210_ilreco_calib.yaml, which 210_ilreco_offline.py applies (--calib) and the factory reads.
Calibration samples are simulation only and must not be the ones the ruler's verdict is read on.
The selection is pinned to the ruler's rule before the first audit wave (400_regions_v1.py: grid acceptance, rim test,
old bands and radii, the face planes and frame of that time; section 7, item 9), so that the ILRECO and AI
constants do not move when the live ruler changes (its runners: 330_ai_evaluate.sh, 216_ilreco_profiles_campaign.sh).
The "converted" photons it drops come from the live true_photons, which takes the flag by track id alone (
change 1): identical on its gun-single calibration tasks, different on a sample of decay photons.

  uv run --with uproot --with awkward --with numpy --with pyyaml --with scipy python kit/infer/211_ilreco_calibrate.py \
      --pair <ecal.root> <ilreco showers.root> [--pair ...] --out 210_ilreco_calib.yaml
"""
import argparse
import importlib.util
from pathlib import Path

import numpy as np
import uproot
import yaml

HERE = Path(__file__).resolve().parent
import sys as _sys; _sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from kitpaths import kit_file  # noqa: E402  the kit's scripts sit in several folders; kit_file finds a sibling by name
spec = importlib.util.spec_from_file_location("ruler", kit_file("400_score.py"))
ruler = importlib.util.module_from_spec(spec); spec.loader.exec_module(ruler)
spec = importlib.util.spec_from_file_location("regions_v1", kit_file("400_regions_v1.py"))
v1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(v1)
LOG_E_EDGES = np.log(np.array([0.1, 0.2, 0.35, 0.5, 0.75, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0, 8.0, 12.0]))


def collect(record, showers_file, defs):
    import awkward as ak
    arrays = ak.with_field(uproot.open(record)["ecal"].arrays(["run", "event"] + ruler.TRUTH_BRANCHES), 0, "src")
    entry = {"showers": showers_file, "tag_index": 0}
    sh_all = ruler.read_showers(arrays, entry)
    ext = uproot.open(showers_file)["showers"].arrays()
    # the face planes and frame of the pinned rule: the live ones (change 5) would move the selection
    defs_v1 = {**defs, "face_z_cm": dict(v1.FACE_Z_V1), "crystal_half_width_cm": v1.CRYSTAL_HALF_V1, "calorimeter_centre_cm": [0.0, 0.0]}
    truth = ruler.true_photons(arrays, defs_v1)
    acc = v1.Acceptance(v1.BLOCKS_CSV)
    out = []
    for ev in range(len(arrays)):
        tr = truth[ev]
        if len(tr["E"]) != 1 or tr["converted"][0]:
            continue
        reg = v1.region_of(tr["x"], tr["y"], v1.REGIONS_V1, acc)[0]
        if reg not in ("crystals", "glass"):
            continue
        sh = {k: np.asarray(v[ev]) for k, v in sh_all.items()}
        if len(sh["E"]) == 0:
            continue
        px, py = ruler.project_from_vertex(sh["x"], sh["y"], sh["z"], tr["z"][0], tr["vx"][0], tr["vy"][0], tr["vz"][0])
        d = np.hypot(px - tr["x"][0], py - tr["y"][0])
        j = int(np.argmin(d))
        if d[j] > v1.MATCH_RADIUS_V1[reg]:
            continue
        out.append((reg, tr["E"][0], sh["E"][j], px[j] - tr["x"][0]))
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--pair", nargs=2, action="append", required=True, metavar=("RECORD", "SHOWERS"))
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args()
    defs = yaml.safe_load((kit_file("400_score.yaml")).read_text())
    rows = []
    for record, showers in a.pair:
        rows += collect(record, showers, defs)
    calib = {}
    for grid in ("crystals", "glass"):
        r = np.array([(e_true, e_rec, dx) for reg, e_true, e_rec, dx in rows if reg == grid])
        bins = []
        for lo, hi in zip(LOG_E_EDGES[:-1], LOG_E_EDGES[1:]):
            sel = (np.log(r[:, 1]) >= lo) & (np.log(r[:, 1]) < hi)   # binned in the reconstructed energy: the factory knows only that
            if sel.sum() < 30:
                continue
            ratio = r[sel, 0] / r[sel, 1]
            scale = float(np.median(ratio))
            q16, q84 = np.percentile(ratio / scale - 1, [16, 84])
            x16, x84 = np.percentile(r[sel, 2], [16, 84])
            bins.append({"logE": round(float(np.median(np.log(r[sel, 1]))), 4), "n": int(sel.sum()), "scale": round(scale, 5),
                         "sigma_E_rel": round(float(0.5 * (q84 - q16)), 5), "sigma_x_cm": round(float(0.5 * (x84 - x16)), 4)})
        calib[grid] = bins
        print(grid, len(r), "photons;", " ".join(f"E={np.exp(b['logE']):.2f}:{b['scale']:.3f}/{b['sigma_E_rel']:.3f}" for b in bins))
    header = ("# ilreco calibration of the ecal loop, written by kit/infer/211_ilreco_calibrate.py; never edit by hand.\n"
              "# Per grid, bins in log(E_ilreco/GeV): scale = median E_true/E_ilreco, sigma_E_rel and sigma_x_cm after the scale.\n"
              f"# Inputs: {[x for pair in a.pair for x in pair]}\n")
    a.out.write_text(header + yaml.safe_dump(calib, sort_keys=False))
    # the same table as plain text for the ILRECO factory (no YAML reader in the plugin): grid logE scale sigma_E_rel sigma_x_cm
    txt = a.out.with_suffix(".txt")
    txt.write_text(header + "".join(f"{grid} {b['logE']} {b['scale']} {b['sigma_E_rel']} {b['sigma_x_cm']}\n" for grid in calib for b in calib[grid]))
    print("wrote", a.out, "and", txt)


if __name__ == "__main__":
    main()
