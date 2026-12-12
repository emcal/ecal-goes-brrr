#!/usr/bin/env python
"""Resolution on a common subset of photons (follow-up): each method's energy and x widths over the true
photons that EVERY compared method of one record kind finds right in the one-to-one assignment.

A method's energy_resolution_right1to1 row of the ruler is over the photons that method found right; a method that
splits fewer, easier pairs looks sharper there. Here the photon set is fixed: per sample and record kind (pure, mixed),
the photons found right one-to-one by every compared method (default ref-fixed, ref-fixed-neutral, ILRECO-fair,
AI-<net>-start, AI-<net>-mt); the other methods of the kind (AI-<net>-pt) are reported on the same set without entering
it.

Nothing of the ruler is re-implemented: 400_score.py is imported as a module, every entry is read as 400's main reads
it (the same branches, file order and event sort) and scored by its score_sim with the optional records_out list,
which hands back the per-photon records the rows are built from (region, true E, found_right_1to1, dE, dx of the
nearest shower within the match radius, as the ruler's *_right1to1 rows use them). Statistics are 400's robust() and
fraction(), rounded by round_sig(), in 400's regions (plus shadow and "all" = all_regions) and energy bins.
A photon is keyed (task folder, run, event, thrown-photon id).

Checks, each a failure (exit 1) when it does not hold:
  rows       every row score_sim writes for an entry equals that entry's row of the comparison table (value, err, n)
  fraction   found_right_1to1 recomputed from the per-photon records equals the table's row (value, err, n)
  own        energy/x_cm bias and resolution _right1to1 recomputed from the records equal the table's rows
  keys       keys unique per entry; the same keys, true energies and regions in every method of a sample and kind

Rows of the output (flat, as the ruler's): per sample, region, ebin, method
  found_right_1to1                          over all scored photons (the table's row)
  {energy,x_cm}_{bias,resolution}_right1to1 over the method's own right photons (the table's rows)
  {energy,x_cm}_{bias,resolution}_common    over the common subset (for a method outside the intersection: the common
                                            photons it also found right one-to-one)
  {energy,x_cm}_{bias,resolution}_common_any  over the common photons that have a shower of the method within the match
                                            radius (equal to _common for the compared methods)
  method "common": common_subset_fraction   common photons over all scored photons

  nice -n 19 uv run --with uproot --with awkward --with numpy --with pyyaml --with scipy python kit/score/1018_common_subset.py \
      --inputs inputs.yaml --table table.yaml \
      --kind pure --jobs 4 --out common-subset-pure.yaml
"""
import argparse
import hashlib
import importlib.util
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import yaml

HERE = Path(__file__).resolve().parent
import sys as _sys; _sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from kitpaths import kit_file  # noqa: E402  the kit's scripts sit in several folders; kit_file finds a sibling by name
spec = importlib.util.spec_from_file_location("ruler", kit_file("400_score.py"))
ruler = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ruler)

ROW_FIELDS = ("method", "sample", "split", "kind", "region", "ebin", "quantity", "value", "err", "n")


def read_entry(entry):
    """The entry's record as 400_score.main reads it: branches, files in order with their index as src, events sorted on
    (src, run, event)."""
    import awkward as ak
    import uproot
    branches = ["run", "event"] + ruler.SHOWER_BRANCHES + ruler.NEUTRAL_BRANCHES + (ruler.TRUTH_BRANCHES if entry["kind"] == "sim" else [])
    if entry.get("truth"):
        branches += ["hit_det", "hit_row", "hit_col", "hit_E", "hit_x", "hit_y", "lk_sh", "lk_hit", "lk_E"]
    if entry["kind"] in ("data", "simdata"):
        branches += ["hit_det", "hit_E", "hit_t", "hit_flag", "lk_sh", "lk_hit", "lk_E"]
    branches = list(dict.fromkeys(branches))
    files = entry["file"] if isinstance(entry["file"], list) else [entry["file"]]
    arrays = ak.concatenate([ak.with_field(uproot.open(f)["ecal"].arrays(branches), k, "src") for k, f in enumerate(files)])
    arrays = arrays[np.lexsort((np.asarray(arrays.event), np.asarray(arrays.run), np.asarray(arrays.src)))]
    return arrays, files


def score_entry(entry):
    """Rows and per-photon columns of one entry (run in a worker process)."""
    defs = yaml.safe_load(ruler.DEFINITIONS.read_text())
    arrays, files = read_entry(entry)
    rows, recs = [], []
    ruler.score_sim(entry, arrays, defs, rows, records_out=recs)
    task = [f"{Path(f).parents[1].parent.name}/{Path(f).parents[1].name}" for f in files]   # <sample>/<task folder>
    cols = {
        "task": np.array([task[r["src"]] for r in recs]),
        "run": np.array([r["run"] for r in recs], dtype=np.int64),
        "event": np.array([r["event"] for r in recs], dtype=np.int64),
        "id": np.array([r["id"] for r in recs], dtype=np.int64),
        "region": np.array([r["rec"]["region"] for r in recs]),
        "E": np.array([r["rec"]["E"] for r in recs], dtype=float),
        "right": np.array([bool(r["rec"]["found_right_1to1"]) for r in recs]),
        "has": np.array(["dE" in r["rec"] for r in recs]),
        "dE": np.array([r["rec"].get("dE", np.nan) for r in recs], dtype=float),
        "dx": np.array([r["rec"].get("dx", np.nan) for r in recs], dtype=float),
    }
    return entry["method"], rows, cols, len(arrays)


def row(sample, kind, region, ebin, method, quantity, stat, value_key="value", err_key="err"):
    if stat is None:
        return None
    return {"sample": sample, "kind": kind, "region": region, "ebin": ebin, "method": method, "quantity": quantity,
            "value": ruler.round_sig(stat[value_key]), "err": ruler.round_sig(stat[err_key]), "n": int(stat["n"])}


def width_rows(sample, kind, region, ebin, method, suffix, cols, sel):
    """Bias and width rows of dE and dx over the photons in sel (400's rule: robust() needs 10 values)."""
    out = []
    if int(sel.sum()) < 10:
        return out
    for name, k in (("energy", "dE"), ("x_cm", "dx")):
        s_ = ruler.robust(cols[k][sel])
        if s_:
            out.append(row(sample, kind, region, ebin, method, f"{name}_bias_{suffix}", s_, "median", "median_err"))
            out.append(row(sample, kind, region, ebin, method, f"{name}_resolution_{suffix}", s_, "width", "width_err"))
    return out


def sha256(path):
    return ruler.sha256(path)


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--inputs", type=Path, required=True, help="the comparison's inputs.yaml")
    p.add_argument("--table", type=Path, required=True, help="the comparison's table.yaml (the checks)")
    p.add_argument("--kind", required=True, help="record kind: the method-name suffix (pure, mixed)")
    p.add_argument("--samples", default="gun-pair,gun-single")
    p.add_argument("--net", default="oldxj4")
    p.add_argument("--compared", default="ref-fixed,ref-fixed-neutral,ILRECO-fair,AI-{net}-start,AI-{net}-mt",
                   help="methods (without the kind suffix) whose right photons are intersected")
    p.add_argument("--also", default="AI-{net}-pt", help="methods reported on the common subset, not intersected")
    p.add_argument("--jobs", type=int, default=4)
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args()
    samples = a.samples.split(",")
    compared = [f"{m.format(net=a.net)}-{a.kind}" for m in a.compared.split(",")]
    also = [f"{m.format(net=a.net)}-{a.kind}" for m in a.also.split(",") if m]
    methods = compared + also
    defs = yaml.safe_load(ruler.DEFINITIONS.read_text())
    regions_out = list(defs["regions"]) + ["shadow", "all"]
    all_regions = set(defs["all_regions"])
    bins = defs["energy_bins_GeV"]

    entries = [e for e in yaml.safe_load(a.inputs.read_text()) if e["sample"] in samples and e["method"] in methods]
    found = {(e["sample"], e["method"]) for e in entries}
    missing = [(s, m) for s in samples for m in methods if (s, m) not in found]
    if missing or len(entries) != len(found):
        raise SystemExit(f"inputs: missing {missing} or duplicate entries")
    table = yaml.load(a.table.read_text(), Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))
    trows = {}
    for r in table["rows"]:
        if r["sample"] in samples and r["method"] in methods and r["kind"] == "sim":
            trows.setdefault((r["sample"], r["method"]), {})[(r["region"], r["ebin"], r["quantity"])] = r
    print(f"scoring {len(entries)} entries with {a.jobs} processes", flush=True)
    with ProcessPoolExecutor(a.jobs) as pool:
        results = list(pool.map(score_entry, entries))

    checks = {"rows": [], "fraction": [], "own": [], "keys": []}
    n_checked = {k: 0 for k in checks}
    out_rows = []
    summary = {}
    by = {}
    for e, (method, rows, cols, n_events) in zip(entries, results):
        by[(e["sample"], method)] = cols
        # check rows: every row of score_sim against the table's row of the entry
        want = trows.get((e["sample"], method), {})
        got = {(r["region"], r["ebin"], r["quantity"]): r for r in rows}
        for k, r in got.items():
            n_checked["rows"] += 1
            t = want.get(k)
            if t is None or any(t[f] != r[f] for f in ROW_FIELDS):
                checks["rows"].append({"sample": e["sample"], "method": method, "row": list(k), "ours": [r["value"], r["err"], r["n"]],
                                       "table": [t["value"], t["err"], t["n"]] if t else None})
        extra = [k for k in want if k not in got and k[2] != "job_seconds_per_event"]
        if extra:
            checks["rows"].append({"sample": e["sample"], "method": method, "table_rows_not_written": len(extra)})
        # check keys unique
        keys = list(zip(cols["task"].tolist(), cols["run"].tolist(), cols["event"].tolist(), cols["id"].tolist()))
        n_checked["keys"] += 1
        if len(set(keys)) != len(keys):
            checks["keys"].append({"sample": e["sample"], "method": method, "duplicate_keys": len(keys) - len(set(keys))})
        print(f"  {e['sample']} {method}: {n_events} events, {len(keys)} scored photons, {len(rows)} rows", flush=True)

    for s in samples:
        ref = by[(s, methods[0])]
        order0 = np.lexsort((ref["id"], ref["event"], ref["run"], ref["task"]))
        base = {k: v[order0] for k, v in ref.items()}
        aligned = {}
        for m in methods:
            c = by[(s, m)]
            o = np.lexsort((c["id"], c["event"], c["run"], c["task"]))
            c = {k: v[o] for k, v in c.items()}
            n_checked["keys"] += 1
            same = (len(c["id"]) == len(base["id"]) and all(np.array_equal(c[k], base[k]) for k in ("task", "run", "event", "id", "region"))
                    and np.array_equal(c["E"], base["E"]))
            if not same:
                checks["keys"].append({"sample": s, "method": m, "photons": len(c["id"]), "photons_first_method": len(base["id"])})
                continue
            aligned[m] = c
        if len(aligned) != len(methods):
            continue
        common = np.logical_and.reduce([aligned[m]["right"] for m in compared])
        region, E = base["region"], base["E"]
        summary[s] = {"photons": int(len(E)), "photons_all_regions": int(np.isin(region, sorted(all_regions)).sum()),
                      "common": int(common.sum()), "common_all_regions": int((common & np.isin(region, sorted(all_regions))).sum())}
        for reg in regions_out:
            in_reg = np.isin(region, sorted(all_regions)) if reg == "all" else (region == reg)
            for b_i in range(len(bins) - 1):
                lo, hi = bins[b_i], bins[b_i + 1]
                ebin = f"{lo:g}-{hi:g}"
                sel = in_reg & (E >= lo) & (E < hi)
                n = int(sel.sum())
                if not n:
                    continue
                out_rows.append(row(s, a.kind, reg, ebin, "common", "common_subset_fraction", ruler.fraction(int((sel & common).sum()), n)))
                for m in methods:
                    c = aligned[m]
                    st = ruler.fraction(int((sel & c["right"]).sum()), n)
                    out_rows.append(row(s, a.kind, reg, ebin, m, "found_right_1to1", st))
                    # check fraction: against the table's row
                    t = trows.get((s, m), {}).get((reg, ebin, "found_right_1to1"))
                    n_checked["fraction"] += 1
                    mine = (ruler.round_sig(st["value"]), ruler.round_sig(st["err"]), st["n"])
                    if t is None or (t["value"], t["err"], t["n"]) != mine:
                        checks["fraction"].append({"sample": s, "method": m, "region": reg, "ebin": ebin, "ours": list(mine),
                                                   "table": [t["value"], t["err"], t["n"]] if t else None})
                    # own right photons (400: found photons with a shower within the radius, at least 10 of them, then right)
                    found_sel = sel & c["has"]
                    own = width_rows(s, a.kind, reg, ebin, m, "right1to1", c, found_sel & c["right"]) if found_sel.sum() >= 10 else []
                    out_rows += own
                    for r in own:
                        t = trows.get((s, m), {}).get((reg, ebin, r["quantity"]))
                        n_checked["own"] += 1
                        if t is None or (t["value"], t["err"], t["n"]) != (r["value"], r["err"], r["n"]):
                            checks["own"].append({"sample": s, "method": m, "region": reg, "ebin": ebin, "quantity": r["quantity"],
                                                  "ours": [r["value"], r["err"], r["n"]], "table": [t["value"], t["err"], t["n"]] if t else None})
                    # the table's own rows this selection did not write
                    for q in ("energy_resolution_right1to1", "x_cm_resolution_right1to1"):
                        if trows.get((s, m), {}).get((reg, ebin, q)) and not any(r["quantity"] == q for r in own):
                            checks["own"].append({"sample": s, "method": m, "region": reg, "ebin": ebin, "quantity": q, "ours": None})
                    out_rows += width_rows(s, a.kind, reg, ebin, m, "common", c, sel & common & c["right"])
                    out_rows += width_rows(s, a.kind, reg, ebin, m, "common_any", c, sel & common & c["has"])

    out_rows = [r for r in out_rows if r is not None]
    out_rows.sort(key=lambda r: (r["sample"], r["region"], r["ebin"], r["quantity"], r["method"]))
    status = {k: ("pass" if not v else "FAIL") for k, v in checks.items()}
    header = {
        "schema": "ecal common subset v1",
        "written_by": "kit/score/1018_common_subset.py",
        "script_sha256": sha256(Path(__file__)), "ruler_sha256": sha256(kit_file("400_score.py")),
        "definitions_sha256": sha256(ruler.DEFINITIONS),
        "inputs": str(a.inputs), "inputs_sha256": sha256(a.inputs), "table": str(a.table), "table_sha256": sha256(a.table),
        "table_script_sha256": table["header"]["script_sha256"],
        "kind": a.kind, "samples": samples, "compared": compared, "also_reported": also,
        "photon_key": "(sample/task folder, run, event, thrown-photon id)",
        "per_photon_values": "400 score_sim records: dE = (E_shower - E_true)/E_true, dx (cm) of the nearest shower within the match radius",
        "photons": summary,
        "checks": {k: {"status": status[k], "compared": n_checked[k], "failures": checks[k][:50], "n_failures": len(checks[k])} for k in checks},
    }
    text = "# Common-subset resolution of the comparison methods. Written by kit/score/1018_common_subset.py; never edit by hand.\n"
    text += yaml.safe_dump({"header": header}, sort_keys=False, width=200)
    text += yaml.safe_dump({"rows": out_rows}, sort_keys=False, width=200, default_flow_style=None)
    a.out.parent.mkdir(parents=True, exist_ok=True)
    tmp = a.out.with_suffix(".part")
    tmp.write_text(text)
    tmp.rename(a.out)
    print(f"wrote {a.out}: {len(out_rows)} rows; checks " + ", ".join(f"{k} {status[k]} ({n_checked[k]} compared, {len(checks[k])} failed)" for k in checks))
    sys.exit(0 if all(v == "pass" for v in status.values()) else 1)


if __name__ == "__main__":
    main()
