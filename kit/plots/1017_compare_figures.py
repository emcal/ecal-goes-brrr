#!/usr/bin/env python
"""Comparison report, simulation part: figures from one ruler table of the mixed-tuning test events.
Methods (at most four per panel): the existing reconstruction (its neutral list, what analyses use), ILRECO, the
stitched network's start copy and its copy tuned on mixed events. One column per region of 400_score.yaml
(crystals, glass, boundary, inner_edge, all). Every number plotted is a row of the table (quantity names of 400).
  python kit/plots/1017_compare_figures.py --table <table.yaml> --out <folder> [--title-file titles.yaml]
Writes CMP-<n>-<name>.png and CMP-<n>-<name>.csv (the plotted rows).
"""
import argparse
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import yaml

METHODS = [("ref-fixed-neutral", "existing reconstruction (neutral list)", "#5b5f66", "s"),
           ("ILRECO-fair", "ILRECO", "#1f77b4", "o"),
           ("AI-oldxj4-start", "stitched network, start copy", "#e0a030", "^"),
           ("AI-oldxj4-mt", "stitched network, tuned on mixed events", "#c0392b", "D")]
REGIONS = [("crystals", "crystals"), ("glass", "lead glass"), ("boundary", "crystal-glass boundary"),
           ("inner_edge", "inner edge (beam hole)"), ("all", "whole detector")]
EBINS = ["0.1-0.5", "0.5-1", "1-2", "2-4", "4-12"]
ECENT = {"0.1-0.5": 0.3, "0.5-1": 0.75, "1-2": 1.5, "2-4": 3.0, "4-12": 8.0}


def load(path):
    rows = [yaml.safe_load(line[2:]) for line in open(path) if line.startswith("- {method:")]
    return {(r["method"], r["sample"], r["region"], r["ebin"], r["quantity"]): r for r in rows}


def series(T, method, rec, sample, region, quantity, bins):
    xs, ys, es, ns = [], [], [], []
    for b in bins:
        r = T.get((f"{method}-{rec}", sample, region, b, quantity))
        if r is None or r["n"] < 50:   # fewer than 50 photons or pairs behind a point: not drawn
            continue
        xs.append(b); ys.append(r["value"]); es.append(r["err"]); ns.append(r["n"])
    return xs, ys, es, ns


def grid(T, rec, sample, quantities, regions, title, out, csvrows, scale=None, xbins=EBINS, xcent=ECENT, xlabel="photon energy (GeV)", logx=True):
    nr, nc = len(quantities), len(regions)
    fig, axs = plt.subplots(nr, nc, figsize=(3.1 * nc + 0.6, 2.75 * nr + 1.1), squeeze=False, sharex=True)
    for i, (q, qlabel) in enumerate(quantities):
        for j, (reg, rlabel) in enumerate(regions):
            ax = axs[i][j]
            k = 0
            for m, mlabel, col, mk in METHODS:
                xs, ys, es, ns = series(T, m, rec, sample, reg, q, xbins)
                if not xs:
                    continue
                f = (scale or {}).get(q, 1.0)
                x = np.array([xcent[b] for b in xs]) * (1 + 0.04 * (k - 1.5))   # small sideways offsets so error bars do not hide each other
                ax.errorbar(x, np.array(ys) * f, yerr=np.array(es) * f, marker=mk, ms=4.5, lw=1.2, color=col, label=mlabel, capsize=2)
                for b, y, e, n in zip(xs, ys, es, ns):
                    csvrows.append([rec, sample, reg, q, m, b, y, e, n])
                k += 1
            if logx:
                ax.set_xscale("log")
            if i == 0:
                ax.set_title(rlabel, fontsize=10.5)
            if j == 0:
                ax.set_ylabel(qlabel, fontsize=10)
            if i == nr - 1:
                ax.set_xlabel(xlabel, fontsize=9.5)
            ax.grid(alpha=0.25)
            ax.tick_params(labelsize=8.5)
    if logx:
        for ax in axs[-1]:
            ax.set_xticks([0.3, 0.75, 1.5, 3, 8]); ax.set_xticklabels(["0.3", "0.75", "1.5", "3", "8"]); ax.xaxis.set_minor_formatter(plt.NullFormatter())
    h, l = axs[0][0].get_legend_handles_labels()
    fig.legend(h, l, loc="lower center", ncol=4, fontsize=9, frameon=False)
    fig.suptitle(title, fontsize=11.5, x=0.01, ha="left")
    fig.tight_layout(rect=(0, 0.05, 1, 0.95))
    fig.savefig(out, dpi=115)
    plt.close(fig)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--table", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--titles", type=Path, default=None, help="yaml: figure id -> title (the finding)")
    ap.add_argument("--method", nargs=2, action="append", metavar=("NAME", "LABEL"), default=None,
                    help="a method column of the table (without its -pure/-mixed ending) and its legend label; repeat, at most four (default: the four of the comparison report)")
    ap.add_argument("--records", nargs="+", default=["pure", "mixed"], choices=["pure", "mixed"],
                    help="which records to draw: pure (simulated events alone) and/or mixed (a random-trigger event laid on)")
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    if a.method:
        colours, marks = ["#5b5f66", "#1f77b4", "#e0a030", "#c0392b"], ["s", "o", "^", "D"]
        METHODS[:] = [(m, lab, colours[i % 4], marks[i % 4]) for i, (m, lab) in enumerate(a.method[:4])]
    T = load(a.table)
    titles = yaml.safe_load(a.titles.read_text()) if a.titles else {}
    pct = {"efficiency": 100, "found_right_1to1": 100, "energy_resolution": 100, "energy_bias": 100,
           "energy_resolution_right1to1": 100, "pair_resolved_fraction": 100}
    figs = []
    for rec, rlabel in [r for r in (("pure", "simulated events alone"), ("mixed", "with a real random-trigger event laid on")) if r[0] in a.records]:
        figs.append((f"single-{rec}", "gun-single", rec,
                     [("efficiency", "photon found (%)"), ("energy_resolution", "σ_E / E (%)"),
                      ("energy_bias", "energy bias (%)"), ("x_cm_resolution", "σ_x (cm)")],
                     f"Single photons, {rlabel}"))
        figs.append((f"pairs-{rec}", "gun-pair", rec,
                     [("found_right_1to1", "found right, one-to-one (%)"), ("energy_resolution_right1to1", "σ_E / E of those (%)"),
                      ("x_cm_resolution_right1to1", "σ_x of those (cm)")],
                     f"Photon pairs, {rlabel}: photons found right and the resolution over them"))
    csvrows = []
    for n, (fid, sample, rec, quantities, title) in enumerate(figs, 1):
        grid(T, rec, sample, quantities, REGIONS, titles.get(fid, title), a.out / f"CMP-{n}-{fid}.png", csvrows, scale=pct)
    # two-photon separation: share of pairs resolved against the distance of the two photons on the face
    dbins = ["0-1cm", "1-2cm", "2-3cm", "3-4cm", "4-5cm", "5-6cm", "6-8cm", "8-10cm", "10-12cm", "12-15cm", "15-20cm"]
    dcent = {b: np.mean([float(v) for v in b[:-2].split("-")]) for b in dbins}
    for rec, rlabel in [r for r in (("pure", "simulated events alone"), ("mixed", "with a real random-trigger event laid on")) if r[0] in a.records]:
        n = len(figs) + (1 if rec == "pure" else 2)
        grid(T, rec, "gun-pair", [("pair_resolved_fraction", "pairs resolved (%)")],
             [("crystals", "crystals"), ("glass", "lead glass"), ("boundary", "crystal-glass boundary"), ("all", "whole detector")],
             titles.get(f"separation-{rec}", f"Two-photon separation, {rlabel}"), a.out / f"CMP-{n}-separation-{rec}.png", csvrows,
             scale=pct, xbins=dbins, xcent=dcent, xlabel="distance of the two photons on the face (cm)", logx=False)
    with open(a.out / "CMP-plotted.csv", "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(["record", "sample", "region", "quantity", "method", "bin", "value", "err", "n"]); w.writerows(csvrows)
    print("wrote", len(figs) + 2, "figures,", len(csvrows), "plotted points")


if __name__ == "__main__":
    main()
