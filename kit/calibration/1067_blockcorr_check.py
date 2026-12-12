#!/usr/bin/env python
"""Phase 13 step 0: checks of the ilreco_ai plugin's BLOCKCORR hit factories on event records (hgb_ecal_dump
format, ALL_HITS=1) of the same simulated events.

  tables <record> <folder>   test tables from a record without correction: ones.txt (every grid position of both
                             detectors, scale 1), one105.txt (the ECAL block and the FCAL block with most hits above 0.1 GeV
                             at scale 1.05), slope.txt (the same two blocks, s = 1.02 at 1.8 GeV to 1.06 at 9.5 GeV)
  same <A> <B>               every branch of the two records equal, value for value (hits, showers, links, neutrals, ...)
  scaled <ref> <B> <table> <E_ref>
                             B against the uncorrected record ref: hit counts and order equal; in a block of the table
                             every hit energy is float32(E / s(E_ref)), every other field equal; outside, every hit field
                             equal (the pass condition). Showers per method, reported: those that take no energy from a
                             corrected block (equal or changed, e.g. through shared energy in ILRECO or the network's
                             attention), and the energy ratio of those that do, against the nearest shower of ref.
  uv run --with uproot --with awkward --with numpy python kit/calibration/1067_blockcorr_check.py same A/ecal.root B/ecal.root
"""
import math
import sys
import numpy as np
import uproot

def tree(path):
    f = uproot.open(path)
    return f[[k for k, c in f.classnames().items() if c == "TTree"][0]]

def table_rows(path):
    out = {}
    for line in open(path):
        v = line.split("#")[0].split()
        if len(v) == 7 and int(v[0]) != 0:
            out[(int(v[0]), int(v[1]), int(v[2]))] = tuple(float(x) for x in v[3:])
    return out

def scale_at(s_lo, E_lo, s_hi, E_hi, E):   # the plugin's BlockScale::At
    if E_hi <= E_lo or E <= E_lo: return s_lo
    if E >= E_hi: return s_hi
    return s_lo + (s_hi - s_lo) * math.log(E / E_lo) / math.log(E_hi / E_lo)

def cmd_tables(record, folder):
    t = tree(record)
    a = t.arrays(["ah_det", "ah_row", "ah_col", "ah_E"], library="np")
    det = np.concatenate(a["ah_det"]); row = np.concatenate(a["ah_row"]); col = np.concatenate(a["ah_col"]); E = np.concatenate(a["ah_E"])
    pick = {}
    for d in (1, 2):
        m = (det == d) & (E > 0.1)
        keys, counts = np.unique(row[m] * 100 + col[m], return_counts=True)
        k = int(keys[np.argmax(counts)]); pick[d] = (k // 100, k % 100, int(counts.max()))
        print(f"detector {d}: block row {k // 100} col {k % 100}, {counts.max()} hits above 0.1 GeV")
    with open(f"{folder}/ones.txt", "w") as f:
        f.write("# every grid position, scale 1\n")
        for d, n in ((1, 40), (2, 59)):
            for r in range(n):
                for c in range(n): f.write(f"{d} {r} {c} 1 1.8 1 9.5\n")
    with open(f"{folder}/one105.txt", "w") as f:
        f.write("# the busiest ECAL block and FCAL block at scale 1.05\n")
        for d in (1, 2): f.write(f"{d} {pick[d][0]} {pick[d][1]} 1.05 1.8 1.05 9.5\n")
    with open(f"{folder}/slope.txt", "w") as f:
        f.write("# the same two blocks, s = 1.02 at 1.8 GeV to 1.06 at 9.5 GeV\n")
        for d in (1, 2): f.write(f"{d} {pick[d][0]} {pick[d][1]} 1.02 1.8 1.06 9.5\n")

def cmd_same(pa, pb):
    ta, tb = tree(pa), tree(pb)
    ka, kb = sorted(ta.keys()), sorted(tb.keys())
    if ka != kb: print("SAME FAIL: branch lists differ", set(ka) ^ set(kb)); return False
    a, b = ta.arrays(ka, library="np"), tb.arrays(kb, library="np")
    bad, nval = [], 0
    for k in ka:
        if len(a[k]) != len(b[k]): bad.append(f"{k}: {len(a[k])} vs {len(b[k])} events"); continue
        if a[k].dtype == object:
            for i, (x, y) in enumerate(zip(a[k], b[k])):
                nval += len(x)
                if len(x) != len(y) or not np.array_equal(x, y, equal_nan=x.dtype.kind == "f"):
                    bad.append(f"{k}: event {i}"); break
        else:
            nval += len(a[k])
            if not np.array_equal(a[k], b[k]): bad.append(k)
    print(f"events {len(a['event'])}, branches {len(ka)}, values {nval}; "
          f"hits {sum(len(x) for x in a['ah_E'])}, showers {sum(len(x) for x in a['sh_E'])}")
    print("SAME", "PASS: every value equal" if not bad else "FAIL: " + "; ".join(bad[:10]))
    return not bad

def cmd_scaled(pref, pb, ptable, e_ref):
    rows = table_rows(ptable)
    factor = {k: scale_at(*v, e_ref) for k, v in rows.items() if not (v[0] == 1 and v[2] == 1)}
    print("corrected blocks:", {k: round(f, 6) for k, f in factor.items()})
    hk = ["ah_det", "ah_row", "ah_col", "ah_E", "ah_t", "ah_peak", "ah_integral", "ah_qf", "ah_ped", "ah_nped", "ah_nint", "ah_src"]
    sk = ["sh_method", "sh_det", "sh_E", "sh_x", "sh_y", "sh_z", "sh_t", "lk_sh", "lk_hit", "lk_E", "hit_det", "hit_row", "hit_col", "hit_E"]
    a = tree(pref).arrays(hk + sk + ["event"], library="np"); b = tree(pb).arrays(hk + sk + ["event"], library="np")
    ok = np.array_equal(a["event"], b["event"])
    n_hit = n_corr = n_bad = 0
    for i in range(len(a["event"])):
        if len(a["ah_E"][i]) != len(b["ah_E"][i]): n_bad += 1; continue
        det, row, col = a["ah_det"][i], a["ah_row"][i], a["ah_col"][i]
        f = np.array([factor.get((int(d), int(r), int(c)), 1.0) for d, r, c in zip(det, row, col)])
        corr = f != 1.0
        expect = np.where(corr, (a["ah_E"][i].astype(np.float64) / f).astype(np.float32), a["ah_E"][i])
        n_hit += len(f); n_corr += int(corr.sum())
        if not np.array_equal(b["ah_E"][i], expect): n_bad += 1
        for k in hk:
            if k != "ah_E" and not np.array_equal(a[k][i], b[k][i]): n_bad += 1
    print(f"hits: {n_hit} in {len(a['event'])} events, {n_corr} in corrected blocks; events with any hit field off the "
          f"expectation (E = float32(E_ref_record / s), all else equal): {n_bad}")
    ok &= n_bad == 0
    # showers: a shower touches a corrected block when one of its links points at a recorded hit of such a block
    for m in sorted(set(np.concatenate(a["sh_method"]).tolist())):
        same = moved = touched = count_changed = 0; ratios = []; expected = []; worst = 0.0
        for i in range(len(a["event"])):
            def split(r):
                idx = np.flatnonzero(r["sh_method"][i] == m)
                hit_key = [(int(d), int(rr), int(c)) for d, rr, c in zip(r["hit_det"][i], r["hit_row"][i], r["hit_col"][i])]
                touch = np.zeros(len(r["sh_E"][i]), bool)
                for s, h in zip(r["lk_sh"][i], r["lk_hit"][i]):
                    if h >= 0 and hit_key[h] in factor: touch[s] = True
                return idx, touch
            ia, ta_ = split(a); ib, tb_ = split(b)
            # expected energy ratio of each reference shower from its hit links: 1 - sum_b w_b (1 - 1/s_b), w_b its energy
            # share in block b (the energy it takes from the hit, or the hit energy when the method records no shares)
            hk_a = [(int(d), int(rr), int(c)) for d, rr, c in zip(a["hit_det"][i], a["hit_row"][i], a["hit_col"][i])]
            tot, corr_e = {}, {}
            for s_, h, e in zip(a["lk_sh"][i], a["lk_hit"][i], a["lk_E"][i]):
                if h < 0: continue
                e = a["hit_E"][i][h] if e < 0 else e
                tot[s_] = tot.get(s_, 0.0) + e
                if hk_a[h] in factor: corr_e[s_] = corr_e.get(s_, 0.0) + e * (1 - 1 / factor[hk_a[h]])
            if len(ia) != len(ib): count_changed += 1; continue
            if not len(ib): continue
            ea, eb = a["sh_E"][i][ia], b["sh_E"][i][ib]
            xa, ya = a["sh_x"][i][ia], a["sh_y"][i][ia]; xb, yb = b["sh_x"][i][ib], b["sh_y"][i][ib]
            for j in range(len(ib)):   # pair each shower with the nearest one of the reference record
                k = int(np.argmin((xa - xb[j]) ** 2 + (ya - yb[j]) ** 2))
                if tb_[ib[j]] or ta_[ia[k]]:
                    touched += 1; ratios.append(eb[j] / ea[k])
                    t_ = tot.get(ia[k], 0.0)
                    expected.append(1 - corr_e.get(ia[k], 0.0) / t_ if t_ > 0 else np.nan)
                elif eb[j] == ea[k] and xb[j] == xa[k] and yb[j] == ya[k]:
                    same += 1
                else:
                    moved += 1; worst = max(worst, abs(eb[j] / ea[k] - 1))
        r = np.array(ratios) if ratios else np.array([np.nan])
        q = r / np.array(expected) if ratios else np.array([np.nan])
        print(f"method {m}: showers without energy from a corrected block: {same} equal, {moved} changed (largest "
              f"|dE/E| {worst:.2e}); with energy from one: {touched}, E ratio median {np.nanmedian(r):.5f}, range "
              f"[{np.nanmin(r):.5f}, {np.nanmax(r):.5f}]; ratio / expected (1 - sum_b w_b (1 - 1/s_b)): median "
              f"{np.nanmedian(q):.5f}, within 1e-3 for {int(np.sum(np.abs(q - 1) < 1e-3))} of {len(q)}, range "
              f"[{np.nanmin(q):.5f}, {np.nanmax(q):.5f}]; events with a different shower count {count_changed}")
    print("SCALED", "PASS" if ok else "FAIL")
    return ok

if __name__ == "__main__":
    c = sys.argv[1]
    if c == "tables": cmd_tables(sys.argv[2], sys.argv[3])
    elif c == "same": sys.exit(0 if cmd_same(sys.argv[2], sys.argv[3]) else 1)
    elif c == "scaled": sys.exit(0 if cmd_scaled(sys.argv[2], sys.argv[3], sys.argv[4], float(sys.argv[5])) else 1)
