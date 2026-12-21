#!/usr/bin/env python3
"""Per-block fit distributions for the calibration explorer (site/src/content/docs/internal/calibration-explorer.mdx).

Reads the pipeline's blockhist-<range>.npz (scripts/ecal/1101_p14_calib.py blockhist: the entries the block-table fit used,
before and after the fitted table) and writes site/public/calib-explorer/hist-<range>.json, one entry per block of
index.json (same order), null where the block has no entry:
  pb, pa   pi0 pairs per 2 MeV bin of the pair mass (90-180 MeV), before / after the table; an entry is a photon of 1-3 GeV
           (after the table) whose largest deposit is in this block, from a pair inside the fit's 110-160 MeV window
           widened to 90-180 MeV for the picture
  peak     per detector (1 crystals, 2 glass): the median pair mass of all entries in the window after the table
  cmed     per detector: the weighted median of all Compton ratios after the table
  peak0, cmed0  the same before the table
  cb, ca   Compton photons per 0.01 bin of measured / expected energy (0.80-1.20), before / after, weighted with the
           accidental-subtraction weights (rounded to 0.1)

usage: python3 calib-explorer-hists.py --bh DIR(blockhist npz) --out public/calib-explorer
"""
import argparse
import json
from pathlib import Path

import numpy as np

NB1 = 1600


def block_id(det, row, col):
    return row * 40 + col if det == 1 else NB1 + row * 59 + col


def trim(a, as_int):
    a = np.asarray(a)
    if not np.any(a):
        return None
    return [int(v) for v in a] if as_int else [round(float(v), 1) for v in a]


def hmedian(h, edges):
    """median of a histogram, linear inside the bin"""
    c = np.cumsum(h); t = c[-1] / 2; k = int(np.searchsorted(c, t)); prev = c[k - 1] if k else 0.0
    return float(edges[k] + (t - prev) / max(h[k], 1e-12) * (edges[k + 1] - edges[k]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bh", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    ix = json.loads((a.out / "index.json").read_text())
    for rg in ix["ranges"]:
        f = a.bh / f"blockhist-{rg['name']}.npz"
        z = np.load(f)
        me, re_ = z["mass_edges"], z["ratio_edges"]
        out = {"name": rg["name"], "mass": [float(me[0]), float(me[-1]), float(me[1] - me[0])],
               "ratio": [float(re_[0]), float(re_[-1]), round(float(re_[1] - re_[0]), 4)],
               "window": [float(x) for x in z["pi0_window"]], "band": [float(x) for x in z["pi0_band"]],
               "runs": [int(x) for x in z["runs"]], "pb": [], "pa": [], "cb": [], "ca": []}
        for det, row, col, *_ in ix["blocks"]:
            b = block_id(det, row, col)
            out["pb"].append(trim(z["pi0_before"][b], True)); out["pa"].append(trim(z["pi0_after"][b], True))
            out["cb"].append(trim(z["compton_before"][b], False)); out["ca"].append(trim(z["compton_after"][b], False))
        # the common levels the fit equalises to (after the table): per detector, the median pair mass of all entries inside
        # the window, and the weighted median of all Compton ratios
        dets = np.array([d for d, *_ in ix["blocks"]]); ids = np.array([block_id(d, r, c) for d, r, c, *_ in ix["blocks"]])
        out["peak"], out["cmed"], out["peak0"], out["cmed0"] = {}, {}, {}, {}
        for d in (1, 2):
            sel = ids[dets == d]
            hm = z["pi0_after"][sel].sum(0); mc = 0.5 * (me[1:] + me[:-1]); w = (mc > out["window"][0]) & (mc < out["window"][1])
            out["peak"][d] = round(hmedian(hm * w, me), 2)
            out["peak0"][d] = round(hmedian(z["pi0_before"][sel].sum(0) * w, me), 2)
            hc0 = np.clip(z["compton_before"][sel].sum(0), 0, None)
            out["cmed0"][d] = round(hmedian(hc0, re_), 4) if hc0.sum() > 0 else None
            hc = np.clip(z["compton_after"][sel].sum(0), 0, None)
            out["cmed"][d] = round(hmedian(hc, re_), 4) if hc.sum() > 0 else None
        p = a.out / f"hist-{rg['name']}.json"
        p.write_text(json.dumps(out, separators=(",", ":")))
        print(p, round(p.stat().st_size / 1e6, 2), "MB")


if __name__ == "__main__":
    main()
