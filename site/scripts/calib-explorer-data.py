#!/usr/bin/env python3
"""Data files of the calibration explorer page (site/src/content/docs/internal/calibration-explorer.mdx).

Reads the program's per-block energy-scale tables and gain files (Phase 15 pipeline) and writes static JSON into
site/public/calib-explorer/:
  index.json        blocks (detector, row, column, position, size), the measured run ranges, the temperature periods
  range-<name>.json per block of one measured run range: the scale s at the middle energy, the two fitted points with
                    their errors and counts, and the gain in force and the proposed gain of every gain set inside it

Meaning (pipeline script 1172_p14_handover_gains.py): s is the block's measured pi0 energy scale under the calibration
in force (database snapshot of 2026-12-17); s > 1 means the block reads high. Crystals: proposed gain = gain in force / s
at E_ref = sqrt(E_lo x E_hi); glass: the package also removes ring and square patterns and holds the glass level. The
proposed gains are read from the package (pk/package/constants). A table line "1 1.8 1 1.8" means no fitted point.

usage: python3 calib-explorer-data.py --pk PK_DIR --periods PERIODS_MD --geometry ../kit/geometry/blocks.csv
"""
import argparse
import csv
import json
import math
import re
from pathlib import Path



def read_rows(path):
    return [l.split() for l in Path(path).read_text().splitlines() if l.strip() and not l.startswith("#")]


def fcal_channels():
    # DFCALGeometry channel order (as in 1172): 59 x 59 grid inside 120.471 cm, outside the 3-block beam hole
    size, rout = 4.0157, 120.471
    rin = (3 - 1) / 2.0 * size * math.sqrt(2.0) * 1.01
    return [(row, col) for row in range(59) for col in range(59)
            if rin < math.hypot((col - 29) * size, (row - 29) * size) < rout]


MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def dates(t):
    # "5/8 - 5/13" (2025, month/day) -> "8-13 May 2025"; "8/29 -" -> "from 29 Aug 2025"
    d = [x.strip() for x in t.split("-")]
    md = [tuple(int(v) for v in x.split("/")) for x in d if x]
    if len(md) == 1:
        return f"from {md[0][1]} {MON[md[0][0] - 1]} 2025"
    (m0, d0), (m1, d1) = md
    if (m0, d0) == (m1, d1):
        return f"{d0} {MON[m0 - 1]} 2025"
    return f"{d0}-{d1} {MON[m0 - 1]} 2025" if m0 == m1 else f"{d0} {MON[m0 - 1]} - {d1} {MON[m1 - 1]} 2025"


def r(x, n=5):
    return round(x, n)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pk", required=True)
    ap.add_argument("--periods", required=True)
    ap.add_argument("--geometry", required=True)
    ap.add_argument("--out", default=str(Path(__file__).resolve().parent.parent / "public" / "calib-explorer"))
    a = ap.parse_args()
    pk, out = Path(a.pk), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)

    # blocks drawn: the survey geometry of the kit (1596 crystals, 2360 glass blocks)
    blocks = []
    geo = list(csv.DictReader(open(a.geometry)))
    cx = [g for g in geo if g["type"] == "crystal"]
    cp = float(cx[1]["x_cm"]) - float(cx[0]["x_cm"])
    for g in geo:
        x, y, sz = float(g["x_cm"]), float(g["y_cm"]), float(g["size_cm"])
        if g["type"] == "crystal":
            det, row, col = 1, round(y / cp + 19.5), round(x / cp + 19.5)
        else:
            det, row, col = 2, round(y / 4.0157 + 29), round(x / 4.0157 + 29)
        blocks.append([det, row, col, r(x, 2), r(y, 2), r(sz, 3)])
    index = {(b[0], b[1], b[2]): i for i, b in enumerate(blocks)}
    assert len(index) == len(blocks)
    fch = {rc: ch for ch, rc in enumerate(fcal_channels())}

    # temperature periods of the 2025-01 run period (collaboration wiki)
    periods = []
    for line in Path(a.periods).read_text().splitlines():
        m = re.match(r"\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|\s*(\d+)\s*-\s*(\d*)\s*\|", line)
        if m:
            periods.append({"n": int(m[1]), "dates": dates(m[2]), "first": int(m[3]),
                            "last": int(m[4]) if m[4] else None})

    # measured run ranges: table bounds and the gain sets inside them
    bounds = {}
    for row in read_rows(pk / "ranges.txt"):
        name = Path(row[2]).stem.replace("blockcorr-table-median-nl-", "")
        bounds[name] = (int(row[0]), int(row[1]))
    gainsets = {}
    for row in read_rows(pk / "gains-mid" / "manifest.txt"):
        gainsets.setdefault(row[0], []).append((int(row[1]), int(row[2])))

    ranges = []
    import yaml
    for name, (lo, hi) in bounds.items():
        rf = yaml.safe_load(open(pk / "on-rs1kh2" / f"refit-{name}.yaml"))
        runs = rf["runs"]
        tab = {(int(q[0]), int(q[1]), int(q[2])): q for q in read_rows(pk / "on-rs1kh2" / f"blockcorr-table-median-nl-{name}.txt")}
        err = {(int(q[0]), int(q[1]), int(q[2])): q for q in read_rows(pk / "on-rs1kh2" / f"blockcorr-table-median-nl-{name}-errors.txt")}
        mid = {(int(q[0]), int(q[1]), int(q[2])): q for q in read_rows(pk / "c1-tables-mid" / f"blockcorr-table-median-nl-{name}.txt")}
        cols = {k: [] for k in ("s", "slo", "elo", "shi", "ehi", "dlo", "nlo", "dhi", "nhi")}
        for b in blocks:
            k = tuple(b[:3])
            t, e, m = tab.get(k), err.get(k), mid.get(k)
            fitted = t is not None and not (float(t[3]) == 1 and float(t[5]) == 1)
            cols["s"].append(r(float(m[3])) if fitted and m else None)
            cols["slo"].append(r(float(t[3])) if fitted else None)
            cols["elo"].append(r(float(t[4]), 3) if fitted else None)
            two = fitted and float(t[6]) != float(t[4])
            cols["shi"].append(r(float(t[5])) if two else None)
            cols["ehi"].append(r(float(t[6]), 3) if two else None)
            cols["dlo"].append(r(float(e[3])) if e and fitted else None)
            cols["nlo"].append(round(float(e[4])) if e else None)
            cols["dhi"].append(r(float(e[5])) if e and two else None)
            cols["nhi"].append(round(float(e[6])) if e and two else None)
        sets = []
        for g0, g1 in gainsets.get(name, []):
            d = pk / "gains-mid" / f"{name}-{g0}-{g1}"
            oe = [float(x) for x in (d / "old-ecal-gains.txt").read_text().split()]
            of = [float(x) for x in (d / "old-fcal-gains.txt").read_text().split()]
            # proposed gains: the package's files (glass: ring and square patterns removed, level held); gain sets the
            # package does not cover get none
            pe = pk / "package" / "constants" / "ECAL-gains" / f"ecal-gains-{g0}-{g1}.txt"
            pf = pk / "package" / "constants" / "FCAL-gains" / f"fcal-gains-{g0}-{g1}.txt"
            ne = [float(x) for x in pe.read_text().split()] if pe.exists() else [None] * len(oe)
            nf = [float(x) for x in pf.read_text().split()] if pf.exists() else [None] * len(of)
            old, new = [], []
            for b in blocks:
                if b[0] == 1:
                    ch = b[1] * 40 + b[2]
                    old.append(r(oe[ch])); new.append(r(ne[ch]) if ne[ch] is not None else None)
                else:
                    ch = fch.get((b[1], b[2]))
                    old.append(r(of[ch]) if ch is not None else None)
                    new.append(r(nf[ch]) if ch is not None and nf[ch] is not None else None)
            sets.append({"first": g0, "last": g1, "old": old, "new": new})
        per = [p["n"] for p in periods if p["first"] <= hi and (p["last"] is None or p["last"] >= lo)]
        meta = {"name": name, "first": lo, "last": hi, "periods": per,
                "fit_runs": len(runs), "fit_first": runs[0], "fit_last": runs[-1],
                "gainsets": [[g0, g1] for g0, g1 in gainsets.get(name, [])]}
        ranges.append(meta)
        (out / f"range-{name}.json").write_text(json.dumps({**meta, **cols, "sets": sets}, separators=(",", ":")))
    (out / "index.json").write_text(json.dumps(
        {"blocks": blocks, "ranges": ranges, "periods": periods,
         "snapshot": "collaboration calibration database as of 2026-12-17"}, separators=(",", ":")))
    for m in ranges:
        print(m["name"], m["first"], m["last"], "periods", m["periods"], "fit runs", m["fit_runs"], m["gainsets"])


if __name__ == "__main__":
    main()
