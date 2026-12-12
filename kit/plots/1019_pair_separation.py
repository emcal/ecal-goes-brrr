#!/usr/bin/env python
"""Two-photon separation set of the comparison report: per simulated photon pair, what each method
made of it, from the same ruler reading as the comparison table.

The comparison table holds one separation quantity (pair_resolved_fraction against the distance in cm). The earlier
pages of the program had a richer set (ECAL-45, ECAL-51, ECAL-53, the ILRECO pair residuals); this script redraws it
for the four methods of the report on the same test events:
  outcomes   resolved / merged into one shower / a third shower near a photon / otherwise lost, against the distance
             in block widths, per region
  bars       pairs told apart at 1-1.5, 1.5-2 and 2-3 block widths, per region and method, numbers on the bars
  widths     energy resolution and position resolution of a photon of a resolved pair against the distance
  sharing    median and width of the energy-share error of the weaker photon, and the median position error along the
             line joining the pair (negative: pulled toward the partner)
  asymmetry  resolved share against the distance in three ranges of the energy ratio of the two photons

Nothing of the ruler is re-implemented: entries are read by 1018's read_entry and scored by 400's score_sim with
records_out; the pair outcome "resolved" is 400's pair_resolved definition (both photons have a shower within the match
radius, distinct showers, each within pair_energy_tolerance). Check (exit 1 when it fails): the resolved fraction per
region and cm bin recomputed from the pairs equals the table's pair_resolved_fraction row (value and n).

  extract: nice -n 19 uv run --with uproot --with awkward --with numpy --with pyyaml --with scipy python \
      kit/plots/1019_pair_separation.py extract --inputs <inputs.yaml> --table <table.yaml> --kind pure --jobs 4 \
      --out <folder>/pairs-pure.npz
  plot:    uv run --with numpy --with matplotlib --with pyyaml python kit/plots/1019_pair_separation.py plot \
      --pairs <folder>/pairs-pure.npz <folder>/pairs-mixed.npz --out <figure folder> --first-id 7 [--titles titles.yaml]
"""
import argparse
import csv
import importlib.util
import sys
import textwrap
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import yaml

HERE = Path(__file__).resolve().parent
import sys as _sys; _sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from kitpaths import kit_file  # noqa: E402  the kit's scripts sit in several folders; kit_file finds a sibling by name


def _load(name, file):
    spec = importlib.util.spec_from_file_location(name, kit_file(file))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


METHODS = [("ref-fixed-neutral", "existing reconstruction (neutral list)", "#5b5f66", "s"),
           ("ILRECO-fair", "ILRECO", "#1f77b4", "o"),
           ("AI-{net}-start", "stitched network, start copy", "#e0a030", "^"),
           ("AI-{net}-mt", "stitched network, tuned on mixed events", "#c0392b", "D")]
REGIONS = [("crystals", "both photons in crystals"), ("glass", "both photons in lead glass"),
           ("boundary", "both photons at the crystal-glass boundary")]
PITCH = {"crystals": 2.09, "glass": 4.01, "boundary": 4.01}   # 400_score.yaml pitch_cm; boundary in glass widths
UBINS = [0, 0.5, 1, 1.5, 2, 2.5, 3, 4, 6, 10]   # distance in block widths
KINDS = {"pure": "simulated events alone", "mixed": "with a real random-trigger event laid on"}
FIELDS = ("region", "d", "E_lo", "E_hi", "ok", "has_lo", "has_hi", "same", "n_lo", "n_hi", "dE_lo", "dE_hi",
          "share_err", "along_lo", "along_hi")


# ---- extract --------------------------------------------------------------------------------------------------------
def pairs_of_entry(entry):
    ruler = _load("ruler", "400_score.py")
    common = _load("common", "1018_common_subset.py")
    defs = yaml.safe_load(ruler.DEFINITIONS.read_text())
    arrays, _ = common.read_entry(entry)
    rows, recs = [], []
    ruler.score_sim(entry, arrays, defs, rows, records_out=recs)
    truth = ruler.true_photons(arrays, defs)
    index = {(int(s), int(r), int(e)): k for k, (s, r, e) in
             enumerate(zip(np.asarray(arrays.src), np.asarray(arrays.run), np.asarray(arrays.event)))}
    by_event = {}
    for r in recs:
        by_event.setdefault((r["src"], r["run"], r["event"]), {})[r["i"]] = r["rec"]
    tolE = defs["pair_energy_tolerance"]
    out = {f: [] for f in FIELDS}
    for key, ev_recs in by_event.items():
        tr = truth[index[key]]
        if len(tr["E"]) != 2 or set(ev_recs) != {0, 1}:   # 400's pair rows: two thrown photons, both scored
            continue
        lo, hi = (0, 1) if tr["E"][0] <= tr["E"][1] else (1, 0)
        a, b = ev_recs[lo], ev_recs[hi]
        tx, ty = np.asarray(tr["x"], float), np.asarray(tr["y"], float)
        d = float(np.hypot(tx[0] - tx[1], ty[0] - ty[1]))
        ok = all("dE" in r and abs(r["dE"]) < tolE for r in (a, b)) and a.get("j") != b.get("j")
        same = "j" in a and "j" in b and a["j"] == b["j"]
        out["region"].append(a["region"] if a["region"] == b["region"] else "mixed")
        out["d"].append(d); out["E_lo"].append(float(tr["E"][lo])); out["E_hi"].append(float(tr["E"][hi]))
        out["ok"].append(ok); out["has_lo"].append("dE" in a); out["has_hi"].append("dE" in b); out["same"].append(same)
        out["n_lo"].append(a["n_inside"]); out["n_hi"].append(b["n_inside"])
        out["dE_lo"].append(a.get("dE", np.nan)); out["dE_hi"].append(b.get("dE", np.nan))
        if ok:
            share_rec = a["Erec"] / (a["Erec"] + b["Erec"])
            out["share_err"].append(share_rec - tr["E"][lo] / (tr["E"][lo] + tr["E"][hi]))
            along = []
            for me, other, r in ((lo, hi, a), (hi, lo, b)):   # error along the unit vector from the partner to the photon
                u = np.array([tx[me] - tx[other], ty[me] - ty[other]]) / max(d, 1e-9)
                along.append(float(r["dx"] * u[0] + r["dy"] * u[1]))
            out["along_lo"].append(along[0]); out["along_hi"].append(along[1])
        else:
            out["share_err"].append(np.nan); out["along_lo"].append(np.nan); out["along_hi"].append(np.nan)
    return entry["method"], {k: np.asarray(v) for k, v in out.items()}, rows


def extract(a):
    methods = [m.format(net=a.net) + f"-{a.kind}" for m, *_ in METHODS]
    entries = [e for e in yaml.safe_load(a.inputs.read_text()) if e["sample"] == "gun-pair" and e["method"] in methods]
    if sorted(e["method"] for e in entries) != sorted(methods):
        raise SystemExit(f"inputs: expected one gun-pair entry per method {methods}")
    table = yaml.load(a.table.read_text(), Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))
    trows = {(r["method"], r["region"], r["ebin"]): r for r in table["rows"]
             if r["sample"] == "gun-pair" and r["quantity"] == "pair_resolved_fraction" and r["method"] in methods}
    with ProcessPoolExecutor(a.jobs) as ex:
        results = list(ex.map(pairs_of_entry, entries))
    save, bad = {}, 0
    for method, cols, rows in results:
        for k, v in cols.items():
            save[f"{method}|{k}"] = v
        # check: the resolved fraction per region and cm bin equals the table's row
        for (m, reg, ebin), r in trows.items():
            if m != method or reg not in PITCH:
                continue
            lo, hi = (float(v) for v in ebin[:-2].split("-"))
            sel = (cols["region"] == reg) & (cols["d"] >= lo) & (cols["d"] < hi)
            n, k = int(sel.sum()), int(cols["ok"][sel].sum())
            if n != r["n"] or (n and abs(k / n - r["value"]) > 1e-4 * max(1, r["value"])):
                bad += 1
                print(f"CHECK FAIL {method} {reg} {ebin}: pairs {k}/{n}, table {r['value']} n {r['n']}")
        print(f"{method}: {len(cols['d'])} pairs, {int(cols['ok'].sum())} resolved")
    a.out.parent.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(a.out, kind=a.kind, net=a.net, **save)
    print("checks:", "all equal to the table" if not bad else f"{bad} FAILED", "->", a.out)
    sys.exit(1 if bad else 0)


# ---- plot -----------------------------------------------------------------------------------------------------------
def fraction(k, n):
    if n == 0:
        return np.nan, np.nan
    p = k / n
    return p, np.sqrt(max(p * (1 - p), 1.0 / n) / n)


def robust(v):
    v = np.asarray(v, float); v = v[np.isfinite(v)]
    if len(v) < 30:
        return None
    q16, q50, q84 = np.percentile(v, [16, 50, 84])
    w = 0.5 * (q84 - q16)
    return {"median": q50, "median_err": 1.2533 * w / np.sqrt(len(v)), "width": w, "width_err": w / np.sqrt(2 * (len(v) - 1)), "n": len(v)}


def load_pairs(path):
    z = np.load(path, allow_pickle=False)
    kind, net = str(z["kind"]), str(z["net"])
    P = {}
    for m, *_ in METHODS:
        name = m.format(net=net) + f"-{kind}"
        P[m] = {f: z[f"{name}|{f}"] for f in FIELDS}
        P[m]["u"] = P[m]["d"] / np.array([PITCH.get(r, np.nan) for r in P[m]["region"]])
    return kind, net, P


def ubin_centres():
    return [(UBINS[i] + UBINS[i + 1]) / 2 for i in range(len(UBINS) - 1)]


def per_bin(c, region, extra=None):
    """Masks per distance bin (block widths) of one region."""
    base = c["region"] == region
    if extra is not None:
        base = base & extra
    return [base & (c["u"] >= UBINS[i]) & (c["u"] < UBINS[i + 1]) for i in range(len(UBINS) - 1)]


def draw_series(ax, k, x, y, e, col, mk, label):
    x = np.asarray(x, float) + 0.06 * (k - 1.5)   # small sideways offsets so error bars do not hide each other
    ax.errorbar(x, y, yerr=e, marker=mk, ms=4.5, lw=1.2, color=col, label=label, capsize=2)


def figure_grid(nr, nc, title, rowlabels, xlabel):
    import matplotlib.pyplot as plt
    fig, axs = plt.subplots(nr, nc, figsize=(3.4 * nc + 0.6, 2.7 * nr + 1.2), squeeze=False, sharex=True, sharey="row")
    for j, (reg, rl) in enumerate(REGIONS[:nc]):
        axs[0][j].set_title(rl, fontsize=10)
    for i, lab in enumerate(rowlabels):
        axs[i][0].set_ylabel(lab, fontsize=9.5)
    fig.supxlabel(xlabel, fontsize=9.5, y=0.045)
    for row in axs:
        for ax in row:
            ax.grid(alpha=0.25); ax.tick_params(labelsize=8.5)
    fig.suptitle(textwrap.fill(title, 105 if nc == 3 else 72), fontsize=11.5, x=0.01, ha="left")
    return fig, axs


def finish(fig, axs, out, fid):
    h, l = axs[0][0].get_legend_handles_labels()
    fig.legend(h, l, loc="lower center", ncol=4, fontsize=8.8, frameon=False, bbox_to_anchor=(0.5, -0.005))
    fig.text(0.995, 0.005, fid, ha="right", va="bottom", fontsize=8, color="#666")
    fig.tight_layout(rect=(0, 0.075, 1, 0.92))
    fig.savefig(out, dpi=115)
    import matplotlib.pyplot as plt
    plt.close(fig)


XLAB = "distance of the two photons on the face (block widths: 2.09 cm crystals, 4.01 cm glass and boundary)"


def fig_outcomes(P, net, kind, out, fid, title, csvrows):
    rows = [("resolved", "resolved (%)"), ("merged", "merged into one shower (%)"),
            ("third", "a third shower near a photon (%)"), ("other", "otherwise lost (%)")]
    fig, axs = figure_grid(len(rows), 3, title, [r[1] for r in rows], XLAB)
    xc = ubin_centres()
    for k, (m, ml, col, mk) in enumerate(METHODS):
        c = P[m]
        third = (c["n_lo"] >= 2) | (c["n_hi"] >= 2)
        flags = {"resolved": c["ok"], "merged": c["same"] & ~c["ok"], "third": third & ~c["ok"] & ~c["same"],
                 "other": ~c["ok"] & ~c["same"] & ~third}
        for j, (reg, _) in enumerate(REGIONS):
            masks = per_bin(c, reg)
            for i, (q, _) in enumerate(rows):
                xs, ys, es = [], [], []
                for x, s in zip(xc, masks):
                    n = int(s.sum())
                    if n < 50:
                        continue
                    p, e = fraction(int(flags[q][s].sum()), n)
                    xs.append(x); ys.append(100 * p); es.append(100 * e)
                    csvrows.append([fid, kind, reg, q, m, x, 100 * p, 100 * e, n])
                draw_series(axs[i][j], k, xs, ys, es, col, mk, ml)
    for row in axs:
        for ax in row:
            ax.set_ylim(-3, 103)
    finish(fig, axs, out, fid)


def fig_bars(P, net, kind, out, fid, title, csvrows):
    import matplotlib.pyplot as plt
    bands = [(1, 1.5, "1-1.5 block widths", "///"), (1.5, 2, "1.5-2 block widths", ""), (2, 3, "2-3 block widths", "..")]
    fig, axs = plt.subplots(3, 1, figsize=(8.2, 10.5), sharex=True)
    for j, (reg, rl) in enumerate(REGIONS):
        ax = axs[j]
        ns = []
        for k, (m, ml, col, mk) in enumerate(METHODS):
            c = P[m]
            for b, (lo, hi, bl, hatch) in enumerate(bands):
                s = (c["region"] == reg) & (c["u"] >= lo) & (c["u"] < hi)
                n = int(s.sum())
                p, e = fraction(int(c["ok"][s].sum()), n)
                y = k * 4 + b
                ax.barh(y, 100 * p, xerr=100 * e, color=col, alpha=0.55 + 0.2 * b, hatch=hatch, edgecolor="white",
                        error_kw={"capsize": 2, "lw": 1})
                ax.text(100 * p + 100 * e + 1.2, y, f"{100 * p:.0f} ± {100 * e:.0f}", va="center", fontsize=8.5, fontweight="bold")
                csvrows.append([fid, kind, reg, f"resolved {bl}", m, (lo + hi) / 2, 100 * p, 100 * e, n])
                if k == 0:
                    ns.append(n)
        ax.set_yticks([k * 4 + 1 for k in range(len(METHODS))])
        ax.set_yticklabels([ml.replace(", ", ",\n") for _, ml, _, _ in METHODS], fontsize=8.8)
        ax.invert_yaxis()
        ax.set_title(f"{rl}: " + " / ".join(f"{n}" for n in ns) + " pairs in the three bands", fontsize=10, loc="left")
        ax.set_xlim(0, 112); ax.grid(axis="x", alpha=0.25)
    axs[-1].set_xlabel("pairs told apart, out of 100\nbars of each method, top to bottom: 1-1.5, 1.5-2 (solid), 2-3 block widths apart", fontsize=9)
    fig.suptitle(textwrap.fill(title, 72), fontsize=11.5, x=0.01, ha="left")
    fig.text(0.995, 0.005, fid, ha="right", va="bottom", fontsize=8, color="#666")
    fig.tight_layout(rect=(0, 0.01, 1, 0.95))
    fig.savefig(out, dpi=115)
    plt.close(fig)


def fig_widths(P, net, kind, out, fid, title, csvrows):
    rows = [("energy", "σ_E / E of a photon\nof a resolved pair (%)"), ("along", "σ of the position along\nthe pair line (cm)")]
    fig, axs = figure_grid(2, 3, title, [r[1] for r in rows], XLAB)
    xc = ubin_centres()
    for k, (m, ml, col, mk) in enumerate(METHODS):
        c = P[m]
        for j, (reg, _) in enumerate(REGIONS):
            for i, (q, _) in enumerate(rows):
                xs, ys, es = [], [], []
                for x, s in zip(xc, per_bin(c, reg, c["ok"])):
                    v = np.concatenate([c["dE_lo"][s], c["dE_hi"][s]]) if q == "energy" else np.concatenate([c["along_lo"][s], c["along_hi"][s]])
                    st = robust(v)
                    if st is None or st["n"] < 50:
                        continue
                    f = 100 if q == "energy" else 1
                    xs.append(x); ys.append(f * st["width"]); es.append(f * st["width_err"])
                    csvrows.append([fid, kind, reg, q + "_width", m, x, f * st["width"], f * st["width_err"], st["n"]])
                draw_series(axs[i][j], k, xs, ys, es, col, mk, ml)
    finish(fig, axs, out, fid)


def fig_sharing(P, net, kind, out, fid, title, csvrows):
    rows = [("share_med", "energy share of the weaker\nphoton: rec - true, median (points)"),
            ("share_w", "the same, width (points)"),
            ("along_med", "position along the pair line,\nmedian (cm; < 0: toward partner)")]
    fig, axs = figure_grid(3, 3, title, [r[1] for r in rows], XLAB)
    xc = ubin_centres()
    for k, (m, ml, col, mk) in enumerate(METHODS):
        c = P[m]
        for j, (reg, _) in enumerate(REGIONS):
            for i, (q, _) in enumerate(rows):
                xs, ys, es = [], [], []
                for x, s in zip(xc, per_bin(c, reg, c["ok"])):
                    v = c["share_err"][s] if q.startswith("share") else np.concatenate([c["along_lo"][s], c["along_hi"][s]])
                    st = robust(v)
                    if st is None or st["n"] < 50:
                        continue
                    key = "width" if q == "share_w" else "median"
                    f = 100 if q.startswith("share") else 1
                    xs.append(x); ys.append(f * st[key]); es.append(f * st[key + "_err"])
                    csvrows.append([fid, kind, reg, q, m, x, f * st[key], f * st[key + "_err"], st["n"]])
                draw_series(axs[i][j], k, xs, ys, es, col, mk, ml)
    for ax in list(axs[0]) + list(axs[2]):
        ax.axhline(0, color="#888", lw=0.8)
    finish(fig, axs, out, fid)


def fig_asymmetry(P, net, kind, out, fid, title, csvrows):
    ratios = [(0.5, 1.01, "energy ratio 0.5-1"), (0.2, 0.5, "energy ratio 0.2-0.5"), (0.0, 0.2, "energy ratio below 0.2")]
    fig, axs = figure_grid(3, 3, title, [f"resolved (%)\n{r[2]}" for r in ratios], XLAB)
    xc = ubin_centres()
    for k, (m, ml, col, mk) in enumerate(METHODS):
        c = P[m]
        ratio = c["E_lo"] / c["E_hi"]
        for j, (reg, _) in enumerate(REGIONS):
            for i, (lo, hi, rl) in enumerate(ratios):
                xs, ys, es = [], [], []
                for x, s in zip(xc, per_bin(c, reg, (ratio >= lo) & (ratio < hi))):
                    n = int(s.sum())
                    if n < 50:
                        continue
                    p, e = fraction(int(c["ok"][s].sum()), n)
                    xs.append(x); ys.append(100 * p); es.append(100 * e)
                    csvrows.append([fid, kind, reg, f"resolved, {rl}", m, x, 100 * p, 100 * e, n])
                draw_series(axs[i][j], k, xs, ys, es, col, mk, ml)
    for row in axs:
        for ax in row:
            ax.set_ylim(-3, 103)
    finish(fig, axs, out, fid)


def plot(a):
    import matplotlib
    matplotlib.use("Agg")
    a.out.mkdir(parents=True, exist_ok=True)
    titles = yaml.safe_load(a.titles.read_text()) if a.titles and a.titles.exists() else {}
    loaded = [load_pairs(p) for p in a.pairs]
    kinds = {kind: (net, P) for kind, net, P in loaded}
    figs = [("outcomes", fig_outcomes, "Photon pairs, {k}: what each method makes of two photons at a given distance"),
            ("told-apart", fig_bars, "Photon pairs, {k}: pairs told apart one to three block widths apart"),
            ("widths", fig_widths, "Photon pairs, {k}: resolution of a photon of a resolved pair against the distance"),
            ("sharing", fig_sharing, "Photon pairs, {k}: energy sharing and pull toward the partner"),
            ("asymmetry", fig_asymmetry, "Photon pairs, {k}: resolved share for equal and unequal energies")]
    csvrows = []
    for ki, kind in enumerate(("pure", "mixed")):   # fixed ids: pure first-id .. +4, mixed first-id+5 .. +9
        if kind not in kinds:
            continue
        net, P = kinds[kind]
        for fi, (name, fn, title) in enumerate(figs):
            fid = f"CMP-{a.first_id + 5 * ki + fi}"
            fn(P, net, kind, a.out / f"{fid}-{name}-{kind}.png", fid, titles.get(f"{name}-{kind}", title.format(k=KINDS[kind])), csvrows)
            print("wrote", fid, name, kind)
    with open(a.out / "CMP-separation-plotted.csv", "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(["figure", "record", "region", "quantity", "method", "x", "value", "err", "n"]); w.writerows([r[:4] + [r[4].format(net=net)] + r[5:] for r in csvrows])


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    e = sub.add_parser("extract")
    e.add_argument("--inputs", type=Path, required=True)
    e.add_argument("--table", type=Path, required=True)
    e.add_argument("--kind", required=True)
    e.add_argument("--net", default="oldxj4")
    e.add_argument("--jobs", type=int, default=4)
    e.add_argument("--out", type=Path, required=True)
    p = sub.add_parser("plot")
    p.add_argument("--pairs", type=Path, nargs="+", required=True)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--first-id", type=int, default=7)
    p.add_argument("--titles", type=Path, default=None)
    for q in (e, p):
        q.add_argument("--method", nargs=2, action="append", metavar=("NAME", "LABEL"), default=None,
                       help="a method column of the table (without its -pure/-mixed ending; {net} is replaced by --net) and its legend label; repeat, at most four, the same list for extract and plot (default: the four of the comparison report)")
    a = ap.parse_args()
    if a.method:
        colours, marks = ["#5b5f66", "#1f77b4", "#e0a030", "#c0392b"], ["s", "o", "^", "D"]
        METHODS[:] = [(m, lab, colours[i % 4], marks[i % 4]) for i, (m, lab) in enumerate(a.method[:4])]
    extract(a) if a.cmd == "extract" else plot(a)


if __name__ == "__main__":
    main()
