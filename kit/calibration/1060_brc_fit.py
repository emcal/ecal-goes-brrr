#!/usr/bin/env python
"""Phase 13 step 0 (plan.md): per-block energy recalibration of the
forward calorimeter, the fit. One table, fitted on the existing reconstruction's showers of the fit runs (the non-blind
Phase 8 skim runs outside the 13 comparison runs), applied later to every method alike (1062). Real data: runs on the
farm; the per-photon extracts stay there, only the table, its summary and block maps (medians, counts) leave it.

Showers: the existing reconstruction's in-time, track-vetoed photon list (methods/ref-veto-intime/records, key photons).
Each photon's hit links come from the dump of the same pass (base/p8-<run>/cNN/reco-*/ecal.root: lk_sh, lk_hit, lk_E;
lk_E = -1 means the shower takes the whole block, then the hit energy is used, as 1035 does). w_b = the energy the shower
takes from block b, over the shower's summed taken energy. A photon belongs to the block of its largest link.

  Compton point  gamma p -> gamma p photons, 1045's selection (one proton, exactly one shower >= 0.25 GeV in crystals or
                 glass, none other above 0.05 GeV, a beam photon >= 8 GeV with |MM2| < 0.15 GeV2 and the shower within
                 4 mrad of the missing momentum; in time weight 1, out of time 6-18 ns weight -1/6): per block the
                 weighted median of E x f / E_miss.
  pi0 point      one proton (852's rule), exactly two photons (852's thresholds 0.25 GeV crystals, 0.10 GeV glass, no
                 curve: the existing reconstruction has none), pair mass 110-160 MeV; a photon of 1-3 GeV whose
                 partner's largest block is another block is an entry of its block: per block the median of
                 m x sqrt(f1 f2) / peak, peak = the median of all entries.
  f              E_corr / E = sum_b w_b / s_b(E) of the current table (1 at pass 0).
The selection (rows, entries, the 110-160 MeV window, the 1-3 GeV band) is made once on the uncorrected energies and
kept for every pass, so the passes differ only in the table.

Model per block b: s_b(E) = s_lo for E <= E_lo, s_hi for E >= E_hi, linear in ln E between (E_lo: median energy of the
block's pi0 entries, E_hi: median E_miss of its Compton rows). Only a pi0 point: s_lo at all energies; only a Compton
point: s_hi at all energies; neither: 1. A point exists when its count passes --min-compton (effective entries,
(sum w)^2 / sum w^2) or --min-pi0 (entries).
Iteration: pass k applies the table of pass k-1 with the shares to every photon, then s_hi <- s_hi x r_hi (r_hi: the
block median over the detector's median), s_lo <- s_lo x r_lo^2 (a block scale s moves the photon's pair mass by
sqrt(s)), then each detector's points are divided by their photon-weighted median, so the table carries the block
pattern only and every method keeps its own energy scale (its curve). Stop when no block moves by more than --tol, or
after --passes passes.

  extract  one fit run -> <out>/extract/<run>.npz (per photon: energy, links; per Compton row and pi0 pair)
  fit      all extracts -> <out>/fit/blockcorr-table.txt, blockcorr-summary.yaml, blockcorr-maps.npz
  guard    (workstation, on the fit's own files) a block whose two points disagree by more than --max-ratio
           (|s_hi / s_lo - 1|) keeps its pi0 point alone (constant): the Compton iteration ran away there. Rewrites the
           table, its errors file and the maps, and adds the list to the summary.
"""
import argparse
import hashlib
import importlib.util
import re
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
import sys as _sys; _sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from kitpaths import kit_file  # noqa: E402  the kit's scripts sit in several folders; kit_file finds a sibling by name
sys.path.insert(0, str(HERE))
import blind_guard  # noqa: E402

blind_guard.install()
import yaml  # noqa: E402

COMPARISON = (132195, 132272, 132273, 132298, 132308, 132345, 132368, 132429, 132447, 132462, 132464, 133583, 133597)
GRID = {1: (40, 40), 2: (59, 59)}
NB1 = 40 * 40
NBLK = NB1 + 59 * 59
DUMP_BR = ["run", "event", "hit_det", "hit_row", "hit_col", "hit_E", "sh_method", "sh_E", "sh_x", "lk_sh", "lk_hit", "lk_E"]
PI0_WIN = (110.0, 160.0)
PI0_BAND = (1.0, 3.0)
R_EDGES = np.linspace(0.6, 1.4, 1601)      # Compton ratio, 0.05% bins (medians interpolated inside the bin)
M_EDGES = np.linspace(0.8, 1.2, 1601)      # pi0 mass ratio, 0.025% bins


def load_script(name, file):
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, kit_file(file))
    mod = importlib.util.module_from_spec(spec); sys.modules[name] = mod; spec.loader.exec_module(mod)
    return mod


def utc_now():
    return subprocess.run(["date", "-u", "+%Y-%m-%dT%H:%M:%SZ"], capture_output=True, text=True).stdout.strip()


# ---------------------------------------------------------------------------------------------------------------------
# blocks, links, the table (shared with 1062)


def block_id(det, row, col):
    det = np.asarray(det); row = np.asarray(row).astype(np.int64); col = np.asarray(col).astype(np.int64)
    assert np.all(np.isin(det, (1, 2))), "a hit outside the crystals and the glass"
    assert np.all((row >= 0) & (col >= 0) & (row < np.where(det == 1, 40, 59)) & (col < np.where(det == 1, 40, 59))), "row or column outside the grid"
    return np.where(det == 1, row * 40 + col, NB1 + row * 59 + col).astype(np.int32)


def block_drc(b):
    b = np.asarray(b, np.int64)
    det = np.where(b < NB1, 1, 2)
    loc = np.where(det == 1, b, b - NB1); n = np.where(det == 1, 40, 59)
    return det, loc // n, loc % n


def gather(off, idx):
    """Links of the items idx (offsets off): new offsets and the source positions."""
    idx = np.asarray(idx, np.int64)
    cnt = (off[idx + 1] - off[idx]).astype(np.int64)
    noff = np.r_[0, np.cumsum(cnt)].astype(np.int64)
    src = np.repeat(off[idx] - noff[:-1], cnt) + np.arange(noff[-1], dtype=np.int64)
    return noff, src


def largest_block(off, blk, w):
    """Per item: the block of its largest link (-1 without links), and that link's share of the item's sum."""
    n = len(off) - 1
    cnt = np.diff(off); item = np.repeat(np.arange(n), cnt)
    out = np.full(n, -1, np.int32); share = np.zeros(n)
    if len(blk):
        o = np.lexsort((-w, item))
        first = np.r_[True, item[o][1:] != item[o][:-1]]
        out[item[o][first]] = blk[o][first]
        tot = np.bincount(item, weights=w, minlength=n)
        share[item[o][first]] = w[o][first] / np.where(tot[item[o][first]] > 0, tot[item[o][first]], 1)
    return out, share


def dump_path(W, run, stem):
    c = stem.rsplit("-", 1)[1]
    files = sorted((W / "base" / f"p8-{run}" / c).glob("reco-*/ecal.root"))
    assert len(files) == 1, f"run {run} {c}: {len(files)} dumps"
    return blind_guard.check(files[0])


def dump_links(path, run_ids, event_ids, tags):
    """Per tag (dump method name): its showers in dump order after 664.read's (run, event) sort, with their links
    (offsets, block id, taken energy)."""
    import awkward as ak
    import uproot
    f = uproot.open(blind_guard.check(path))
    cfg = f["hgb_ecal_dump_config"].member("fTitle")
    names = re.search(r"METHODS=([^\n]*)", cfg).group(1).split(",")
    kidx = {m: i for i, m in enumerate(names)}
    a = f["ecal"].arrays(DUMP_BR)
    run = ak.to_numpy(a["run"]); event = ak.to_numpy(a["event"])
    order = np.lexsort((event, run))
    assert np.array_equal(run[order], run_ids) and np.array_equal(event[order], event_ids), f"{path}: the dump holds other events than the record"
    if not np.array_equal(order, np.arange(len(order))):
        a = a[order]
    nev = len(order)
    fl = lambda x: ak.to_numpy(ak.flatten(x))  # noqa: E731
    nh = ak.to_numpy(ak.num(a["hit_E"])); hstart = np.r_[0, np.cumsum(nh)[:-1]]
    hblk = block_id(fl(a["hit_det"]), fl(a["hit_row"]), fl(a["hit_col"]))
    hE = fl(a["hit_E"]).astype(np.float64)
    nsh = ak.to_numpy(ak.num(a["sh_E"])); sstart = np.r_[0, np.cumsum(nsh)[:-1]]
    smeth = fl(a["sh_method"]); sE = fl(a["sh_E"]); sx = fl(a["sh_x"])
    sev = np.repeat(np.arange(nev), nsh)
    nl = ak.to_numpy(ak.num(a["lk_sh"])); lev = np.repeat(np.arange(nev), nl)
    lsh0 = fl(a["lk_sh"]).astype(np.int64); lhit0 = fl(a["lk_hit"]).astype(np.int64); lE = fl(a["lk_E"]).astype(np.float64)
    valid = (lsh0 >= 0) & (lhit0 >= 0)
    lsh = sstart[lev] + lsh0; lhit = hstart[lev] + lhit0
    out = {}
    for tag in tags:
        assert tag in kidx, f"{path}: no method {tag} in {names}"
        sel = smeth == kidx[tag]
        g2t = np.where(sel, np.cumsum(sel) - 1, -1)
        lt = np.where(valid, g2t[np.where(valid, lsh, 0)], -1)
        m = lt >= 0
        hh = lhit[m]
        own = np.where(lE[m] >= 0, np.minimum(lE[m], hE[hh]), hE[hh])
        o = np.argsort(lt[m], kind="stable")
        n = int(sel.sum())
        sh_of = lt[m][o]
        off = np.r_[0, np.cumsum(np.bincount(sh_of, minlength=n))].astype(np.int64)
        out[tag] = dict(ev=sev[sel].astype(np.int64), E=sE[sel].astype(np.float32), x=sx[sel].astype(np.float32), off=off,
                        blk=hblk[hh][o].astype(np.int32), w=own[o].astype(np.float32))
    return out


def shower_key(ev, E, x):
    e = np.ascontiguousarray(E, np.float32).view(np.uint32).astype(np.int64)
    xx = np.ascontiguousarray(x, np.float32).view(np.uint32).astype(np.int64)
    return (np.asarray(ev, np.int64) << 40) ^ (e << 8) ^ (xx & 0xFFFFFFFF)


def photon_links(rec, T):
    """Links of the record's photons (rec['photons'] a subsequence of rec['showers'], which is the dump tag's list):
    offsets, block ids, shares; the photon -> shower index."""
    S, P = rec["showers"], rec["photons"]
    assert len(S["E"]) == len(T["E"]), f"record has {len(S['E'])} showers, dump tag {len(T['E'])}"
    assert np.array_equal(S["ev"].astype(np.int64), T["ev"]) and np.array_equal(np.asarray(S["E"], np.float32), T["E"]), "record showers differ from the dump's"
    ks = shower_key(S["ev"], S["E"], S["x"]); kp = shower_key(P["ev"], P["E"], P["x"])
    o = np.argsort(ks, kind="stable"); pos = np.searchsorted(ks[o], kp)
    pos = np.minimum(pos, len(ks) - 1)
    assert np.all(ks[o][pos] == kp), "a photon is not among the record's showers"
    idx = o[pos]
    assert len(np.unique(idx)) == len(idx), "two photons matched one shower"
    noff, src = gather(T["off"], idx)
    return noff, T["blk"][src], T["w"][src], idx


class Table:
    """s_b(E) of the module text, evaluated as the halld_recon plugin's BlockScale::At (BlockCorr.cc,
    blockcorr.md): s = s_lo for E <= E_lo or when E_hi <= E_lo, s_hi for E >= E_hi, linear in
    ln E between. Arrays over NBLK blocks; has_lo / has_hi say which fitted points a block has (the fit's bookkeeping).
    s = E_measured / E_true: the correction divides by s."""

    def __init__(self, s_lo=None, s_hi=None, E_lo=None, E_hi=None, has_lo=None, has_hi=None):
        self.s_lo = np.ones(NBLK) if s_lo is None else np.asarray(s_lo, float)
        self.s_hi = np.ones(NBLK) if s_hi is None else np.asarray(s_hi, float)
        self.E_lo = np.full(NBLK, 1.8) if E_lo is None else np.asarray(E_lo, float)
        self.E_hi = np.full(NBLK, 9.5) if E_hi is None else np.asarray(E_hi, float)
        self.has_lo = np.zeros(NBLK, bool) if has_lo is None else np.asarray(has_lo, bool)
        self.has_hi = np.zeros(NBLK, bool) if has_hi is None else np.asarray(has_hi, bool)

    def plugin_columns(self):
        """(s_lo, E_lo, s_hi, E_hi) in the plugin's sense: a block with one point gets a constant scale (E_hi = E_lo,
        s_hi = s_lo), a block with none the constant 1."""
        lo, hi = self.has_lo, self.has_hi
        sl = np.where(lo, self.s_lo, np.where(hi, self.s_hi, 1.0))
        sh = np.where(hi & lo, self.s_hi, sl)
        el = np.where(lo, self.E_lo, np.where(hi, self.E_hi, 1.8))
        eh = np.where(hi & lo, self.E_hi, el)
        return sl, el, sh, eh

    def scale(self, blk, E):
        blk = np.asarray(blk, np.int64); E = np.maximum(np.asarray(E, float), 1e-6)
        sl, el, sh, eh = (c[blk] for c in self.plugin_columns())
        lin = (eh > el) & (E > el)
        t = np.where(lin, np.log(E / el) / np.log(np.where(eh > el, eh / el, 2.0)), 0.0)
        return np.where(lin & (E >= eh), sh, np.where(lin, sl + (sh - sl) * t, sl))

    def factor(self, E, off, blk, w):
        """Per shower: E_corr / E = sum_b w_b / s_b(E) / sum_b w_b (1 without links)."""
        n = len(off) - 1
        cnt = np.diff(off); item = np.repeat(np.arange(n), cnt)
        if not len(blk):
            return np.ones(n)
        s = self.scale(blk, np.asarray(E, float)[item])
        num = np.bincount(item, weights=w / s, minlength=n); den = np.bincount(item, weights=w, minlength=n)
        return np.where(den > 0, num / np.where(den > 0, den, 1.0), 1.0)

    def write(self, path, header, s_lo_err, n_lo, s_hi_err, n_hi):
        """The plugin's positional file (detector row col s_lo E_lo s_hi E_hi) and, beside it, <stem>-errors.txt
        (detector row col s_lo_err n_lo s_hi_err n_hi; a point that is not fitted has error 0)."""
        det, row, col = block_drc(np.arange(NBLK))
        sl, el, sh, eh = self.plugin_columns()
        L = [f"# {h}" for h in header] + ["# columns (positional, the plugin's order): detector row col s_lo E_lo s_hi E_hi",
                                          "# one fitted point: constant scale (E_hi = E_lo, s_hi = s_lo); none: constant 1"]
        for b in range(NBLK):
            L.append(f"{det[b]} {row[b]} {col[b]} {sl[b]:.5f} {el[b]:.4f} {sh[b]:.5f} {eh[b]:.4f}")
        Path(path).write_text("\n".join(L) + "\n")
        E2 = [f"# errors and counts of {Path(path).name}: statistical error of each fitted point (energy scale), its count "
              "(pi0: entries; Compton: effective entries (sum w)^2 / sum w^2 after the accidental subtraction)",
              "# columns: detector row col s_lo_err n_lo s_hi_err n_hi"]
        for b in range(NBLK):
            E2.append(f"{det[b]} {row[b]} {col[b]} {s_lo_err[b] if self.has_lo[b] else 0.0:.5f} {int(n_lo[b])} {s_hi_err[b] if self.has_hi[b] else 0.0:.5f} {n_hi[b]:.1f}")
        Path(path).with_name(Path(path).stem + "-errors.txt").write_text("\n".join(E2) + "\n")

    @classmethod
    def read(cls, path):
        """The plugin's 7-column file; rows with detector 0 (padding) are skipped; absent blocks keep 1."""
        rows = np.loadtxt(path, comments="#", ndmin=2)
        rows = rows[rows[:, 0] > 0]
        b = block_id(rows[:, 0].astype(int), rows[:, 1].astype(int), rows[:, 2].astype(int))
        assert len(np.unique(b)) == len(b), f"{path}: a block listed twice"
        assert np.all(np.isfinite(rows[:, 3:7]) & (rows[:, 3:7] > 0)), f"{path}: s or E not finite or <= 0"
        t = cls()
        t.s_lo[b], t.E_lo[b], t.s_hi[b], t.E_hi[b] = rows[:, 3], rows[:, 4], rows[:, 5], rows[:, 6]
        t.has_lo[b] = True; t.has_hi[b] = True
        return t


# ---------------------------------------------------------------------------------------------------------------------
# extract (one fit run)


def one_proton(R, sel):
    """852's proton rule with the stored settings: mask, proton momentum, vertex."""
    m852 = load_script("m852", "852_p8_count.py")
    oneP, pp, vtx, _ = m852.tracks(R, sel)
    return oneP, pp, vtx


def cmd_extract(a):
    run = a.run
    blind_guard.refuse([run])
    assert run not in COMPARISON, f"run {run} is a comparison run: never fitted"
    M45 = load_script("m1045", "1045_p12b_compton_methods.py")
    m852 = load_script("m852", "852_p8_count.py")
    X = load_script("x1030", "1030_extra_physics.py")
    W = a.skim / str(run)
    sel = X.settings_of(W / "count" / "ref-veto-intime" / "count.yaml")
    assert sel.curve is None and sel.key == "photons", "the existing reconstruction's count has a curve or another list"
    assert sel.e_scale == 1.0 and sel.e_scale_ecal == 1.0 and sel.e_scale_fcal == 1.0, "the existing reconstruction's count scales its energies"
    chunks = blind_guard.glob(W / "methods/ref-veto-intime/records", f"p8-{run}-c[0-9][0-9].npz")
    assert len(chunks) == 8, f"run {run}: {len(chunks)} records"
    Ph = {k: [] for k in ("E", "det", "lb", "lshare", "off", "blk", "w")}
    C = {k: [] for k in ("ph", "w", "Emiss", "region")}
    P = {k: [] for k in ("i1", "i2", "m0")}
    nph = 0; counts = {"compton_rows": 0, "pi0_pairs_70_200": 0, "photons_without_links": 0, "chunks": len(chunks)}

    def add_photons(off, blk, w, E, det):
        nonlocal nph
        lb, ls = largest_block(off, blk, w)
        Ph["E"].append(np.asarray(E, np.float32)); Ph["det"].append(np.asarray(det, np.int8)); Ph["lb"].append(lb); Ph["lshare"].append(ls.astype(np.float32))
        Ph["off"].append(np.diff(off).astype(np.int32)); Ph["blk"].append(blk); Ph["w"].append(w)
        counts["photons_without_links"] += int((lb < 0).sum())
        first = nph; nph += len(E)
        return first

    for chunk in chunks:
        R = M45.load(chunk)
        assert np.all(R["run"] == run)
        T = dump_links(dump_path(W, run, chunk.stem), R["run"], R["event"], ("default",))["default"]
        off, blk, w, _ = photon_links(R, T)
        ph = R["photons"]
        E = ph["E"].astype(float); det = ph["det"].astype(int)
        # Compton rows
        evs, rows = M45.select(R)
        k = rows["refidx"]
        if len(k):
            uniq, inv = np.unique(k, return_inverse=True)
            noff, src = gather(off, uniq)
            first = add_photons(noff, blk[src], w[src], E[uniq], det[uniq])
            _, _, rr = M45.face(ph["x"][k].astype(float), ph["y"][k].astype(float), ph["z"][k].astype(float), det[k], rows["vz"])
            C["ph"].append(first + inv); C["w"].append(rows["w"].astype(np.float32)); C["Emiss"].append(rows["Emiss"].astype(np.float32))
            C["region"].append(M45.region_of(rr)); counts["compton_rows"] += len(k)
        # pi0 pairs: one proton, exactly two photons (852's thresholds, no curve), 70-200 MeV
        oneP, pp, vtx = one_proton(R, sel)
        n = len(R["run"])
        keep = np.isin(det, (1, 2)) & (E >= np.where(det == 1, sel.e_ecal, sel.e_fcal)) & oneP[ph["ev"].astype(int)]
        kev = ph["ev"].astype(int)[keep]
        ng = np.bincount(kev, minlength=n)
        two = np.flatnonzero(keep & (ng[ph["ev"].astype(int)] == 2))
        if len(two):
            i1, i2 = two[0::2], two[1::2]
            ev = ph["ev"].astype(int)[i1]
            assert np.array_equal(ev, ph["ev"].astype(int)[i2])
            v = vtx[ev]
            u1 = np.stack([ph["x"][i1], ph["y"][i1], ph["z"][i1]], 1).astype(float) - v; u1 /= np.linalg.norm(u1, axis=1)[:, None]
            u2 = np.stack([ph["x"][i2], ph["y"][i2], ph["z"][i2]], 1).astype(float) - v; u2 /= np.linalg.norm(u2, axis=1)[:, None]
            m0 = np.sqrt(np.maximum(2 * E[i1] * E[i2] * (1 - (u1 * u2).sum(1)), 0)) * 1000.0
            ok = (m0 > 70) & (m0 < 200)
            i1, i2, m0 = i1[ok], i2[ok], m0[ok]
            both = np.r_[i1, i2]
            noff, src = gather(off, both)
            first = add_photons(noff, blk[src], w[src], E[both], det[both])
            P["i1"].append(first + np.arange(len(i1))); P["i2"].append(first + len(i1) + np.arange(len(i1))); P["m0"].append(m0.astype(np.float32))
            counts["pi0_pairs_70_200"] += len(i1)
        print(f"{chunk.stem}: {len(k)} Compton rows, {len(i1) if len(two) else 0} pairs", flush=True)
    cat = lambda L, dt: np.concatenate(L).astype(dt) if L else np.zeros(0, dt)  # noqa: E731
    out = dict(run=np.array(run), ph_E=cat(Ph["E"], np.float32), ph_det=cat(Ph["det"], np.int8), ph_lb=cat(Ph["lb"], np.int32), ph_lshare=cat(Ph["lshare"], np.float32),
               ph_nlink=cat(Ph["off"], np.int32), lk_blk=cat(Ph["blk"], np.int32), lk_w=cat(Ph["w"], np.float32),
               c_ph=cat(C["ph"], np.int64), c_w=cat(C["w"], np.float32), c_Emiss=cat(C["Emiss"], np.float32), c_region=cat(C["region"], np.int8),
               p_i1=cat(P["i1"], np.int64), p_i2=cat(P["i2"], np.int64), p_m0=cat(P["m0"], np.float32))
    (a.out / "extract").mkdir(parents=True, exist_ok=True)
    tmp = a.out / "extract" / f"{run}.tmp.npz"
    np.savez_compressed(tmp, **out); tmp.rename(a.out / "extract" / f"{run}.npz")
    print(f"EXTRACT DONE {run}: " + ", ".join(f"{k} {v}" for k, v in counts.items()), flush=True)


# ---------------------------------------------------------------------------------------------------------------------
# fit


def hist2(rows, x, w, edges, nrow):
    """2D histogram (row, bin of x) of weights w and w^2; x outside the edges is dropped."""
    nb = len(edges) - 1
    b = np.floor((x - edges[0]) / (edges[1] - edges[0])).astype(np.int64)
    ok = (b >= 0) & (b < nb) & (rows >= 0)
    idx = rows[ok].astype(np.int64) * nb + b[ok]
    h = np.bincount(idx, weights=w[ok], minlength=nrow * nb).reshape(nrow, nb)
    h2 = np.bincount(idx, weights=w[ok] ** 2, minlength=nrow * nb).reshape(nrow, nb)
    return h, h2


def quantiles2(h, edges, qs=(0.16, 0.5, 0.84)):
    """Per row: the quantiles of a weighted histogram, negative bins set to 0 (1047's rule), linear inside the bin."""
    y = np.clip(h, 0, None)
    cs = np.cumsum(y, 1); tot = cs[:, -1]
    out = []
    for q in qs:
        tgt = q * tot
        i = np.argmax(cs >= tgt[:, None], 1)
        prev = np.where(i > 0, cs[np.arange(len(i)), np.maximum(i - 1, 0)], 0.0)
        yi = y[np.arange(len(i)), i]
        frac = np.where(yi > 0, (tgt - prev) / np.where(yi > 0, yi, 1), 0.5)
        out.append(np.where(tot > 0, edges[i] + frac * (edges[1] - edges[0]), np.nan))
    return out


def block_stats(rows, x, w, edges, nrow):
    h, h2 = hist2(rows, x, w, edges, nrow)
    q16, q50, q84 = quantiles2(h, edges)
    sw, sw2 = h.sum(1), h2.sum(1)
    neff = np.where(sw2 > 0, sw ** 2 / np.where(sw2 > 0, sw2, 1), 0.0)
    width = 0.5 * (q84 - q16)
    err = 1.2533 * width / np.sqrt(np.maximum(neff, 1))
    return dict(median=q50, width=width, err=err, neff=neff, sum=sw)


def all_stats(x, w, edges):
    s = block_stats(np.zeros(len(x), np.int64), x, w, edges, 1)
    return {k: float(v[0]) for k, v in s.items()}


def true_scatter(med, err):
    ok = np.isfinite(med) & np.isfinite(err)
    if ok.sum() < 3:
        return None, None, int(ok.sum())
    obs = float(np.var(med[ok], ddof=1)); st = float(np.mean(err[ok] ** 2))
    return float(np.sqrt(max(obs - st, 0.0))), float(np.sqrt(obs)), int(ok.sum())


def wmedian(x, w):
    if not len(x):
        return 1.0
    o = np.argsort(x); c = np.cumsum(w[o])
    return float(x[o][np.searchsorted(c, 0.5 * c[-1])])


def load_extracts(files):
    """All fit runs' extracts in one set of arrays (photon indices shifted)."""
    keys = ("ph_E", "ph_det", "ph_lb", "ph_lshare", "ph_nlink", "lk_blk", "lk_w", "c_ph", "c_w", "c_Emiss", "c_region", "p_i1", "p_i2", "p_m0")
    L = {k: [] for k in keys}; runs = []; nph = 0
    for f in files:
        z = np.load(f)
        d = {k: z[k] for k in keys}
        runs.append(int(z["run"]))
        for k in ("c_ph", "p_i1", "p_i2"):
            d[k] = d[k] + nph
        nph += len(d["ph_E"])
        for k in keys:
            L[k].append(d[k])
    D = {k: np.concatenate(v) for k, v in L.items()}
    D["ph_off"] = np.r_[0, np.cumsum(D["ph_nlink"])].astype(np.int64)
    return D, runs


def fit_tables(D, min_compton, min_pi0, tol, passes, log=print, mask=None, guard=None):
    """The fit on the arrays of load_extracts (or a toy of the same layout). Returns (Table, errors, counts, info).
    mask: blocks held at scale 1 with no point (out of the iteration; review: crystal 22,7). guard: inside the
    iteration, a block whose Compton point departs from its pi0 point by more than this fraction loses the Compton point
    and the passes continue, so its neighbours are refitted without it (the post-fit guard of cmd_guard left them as they
    were iterated against the run-away value)."""
    E = D["ph_E"].astype(float); det_ph = D["ph_det"].astype(int); lb = D["ph_lb"].astype(np.int64); off = D["ph_off"]
    blk = D["lk_blk"].astype(np.int64); w = D["lk_w"].astype(float)
    # Compton rows (a row whose photon has no links has no block and is left out)
    cph = D["c_ph"]; okc = lb[cph] >= 0
    cph = cph[okc]; cw = D["c_w"].astype(float)[okc]; cE = E[cph]; cEm = D["c_Emiss"].astype(float)[okc]; cb = lb[cph]
    cdet = np.where(cb < NB1, 1, 2)
    # pi0 entries (frozen on uncorrected values)
    i1, i2, m0 = D["p_i1"], D["p_i2"], D["p_m0"].astype(float)
    win = (m0 > PI0_WIN[0]) & (m0 < PI0_WIN[1])
    ent_ph, ent_pr = [], []
    for a_, b_ in ((i1, i2), (i2, i1)):
        ok = win & (E[a_] >= PI0_BAND[0]) & (E[a_] < PI0_BAND[1]) & (lb[a_] >= 0) & (lb[b_] >= 0) & (lb[a_] != lb[b_])
        ent_ph.append(a_[ok]); ent_pr.append(np.flatnonzero(ok))
    ent_ph = np.concatenate(ent_ph); ent_pr = np.concatenate(ent_pr)
    eb = lb[ent_ph]; edet = np.where(eb < NB1, 1, 2)
    # counts and the energies of the points (fixed)
    cs0 = block_stats(cb, cE / cEm, cw, R_EDGES, NBLK)
    n_hi = cs0["neff"]
    n_lo = np.bincount(eb, minlength=NBLK).astype(float)
    has_hi = n_hi >= min_compton; has_lo = n_lo >= min_pi0
    if mask is not None:
        has_hi = has_hi & ~mask; has_lo = has_lo & ~mask
    guard_dropped = []
    E_hi = np.full(NBLK, 9.5); E_lo = np.full(NBLK, 1.8)
    for b, x, ww, tgt in ((cb, cEm, cw, E_hi), (eb, E[ent_ph], np.ones(len(eb)), E_lo)):
        o = np.lexsort((x, b)); bs, xs, ws = b[o], x[o], np.clip(ww[o], 0, None)
        starts = np.flatnonzero(np.r_[True, bs[1:] != bs[:-1]]) if len(bs) else np.zeros(0, int)
        ends = np.r_[starts[1:], len(bs)]
        for s0, e0 in zip(starts, ends):
            c = np.cumsum(ws[s0:e0])
            if c[-1] > 0:
                tgt[bs[s0]] = xs[s0:e0][min(np.searchsorted(c, 0.5 * c[-1]), e0 - s0 - 1)]
    T = Table(E_lo=E_lo, E_hi=E_hi, has_lo=has_lo, has_hi=has_hi)
    info = {"passes": []}
    pass0 = {}
    k = 0; stop_after = passes; converged = False
    while True:
        f = T.factor(E, off, blk, w)
        rC = cE * f[cph] / cEm
        cs = block_stats(cb, rC, cw, R_EDGES, NBLK)
        ref_det = {d: all_stats(rC[cdet == d], cw[cdet == d], R_EDGES) for d in (1, 2)}
        m = m0 * np.sqrt(f[i1] * f[i2])
        mq = m[ent_pr]
        peak = float(np.median(mq)) if len(mq) else 135.0
        ps = block_stats(eb, mq / peak, np.ones(len(eb)), M_EDGES, NBLK)
        row = {"pass": k, "compton_crystal_median": r5(ref_det[1]["median"]), "compton_crystal_robust_width": r5(ref_det[1]["width"]),
               "pi0_entries_peak_MeV": round(peak, 3)}
        c25 = cs["neff"][:NB1] >= 25
        sc, so, nb = true_scatter((cs["median"] / ref_det[1]["median"])[:NB1][c25], (cs["err"] / ref_det[1]["median"])[:NB1][c25])
        row["compton_crystal_block_scatter_true_25plus"] = r5(sc)
        row["compton_crystal_blocks_25plus"] = nb
        sc, so, nb = true_scatter(ps["median"][:NB1][has_lo[:NB1]], ps["err"][:NB1][has_lo[:NB1]])
        row["pi0_crystal_mass_ratio_block_scatter_true"] = r5(sc)
        if k == 0:
            pass0 = dict(compton=cs, compton_det=ref_det, pi0=ps, peak=peak)
        if k >= stop_after:
            info["passes"].append(row); log(row)
            break
        # update
        new_hi = T.s_hi.copy(); new_lo = T.s_lo.copy()
        for d, sl in ((1, slice(0, NB1)), (2, slice(NB1, NBLK))):
            r = cs["median"][sl] / ref_det[d]["median"]
            hh = has_hi[sl] & np.isfinite(r)
            seg = new_hi[sl]; seg[hh] = T.s_hi[sl][hh] * r[hh]
            rl = ps["median"][sl]
            ll = has_lo[sl] & np.isfinite(rl)
            seg = new_lo[sl]; seg[ll] = T.s_lo[sl][ll] * rl[ll] ** 2
        # normalise each detector's points to a photon-weighted median of 1
        norm = {}
        for d in (1, 2):
            cm = (cdet == d) & has_hi[cb]
            nh_ = wmedian(new_hi[cb[cm]], np.clip(cw[cm], 0, None)) if cm.any() else 1.0
            em = (edet == d) & has_lo[eb]
            nl_ = float(np.median(new_lo[eb[em]])) if em.any() else 1.0
            sl = slice(0, NB1) if d == 1 else slice(NB1, NBLK)
            new_hi[sl] /= nh_; new_lo[sl] /= nl_
            norm[d] = (nh_, nl_)
        if guard is not None:
            both = has_hi & has_lo
            bad = np.flatnonzero(both & (np.abs(new_hi / np.where(new_lo > 0, new_lo, 1.0) - 1) > guard))
            if len(bad):
                has_hi[bad] = False; T.has_hi = has_hi
                new_hi[bad] = new_lo[bad]
                guard_dropped += [{"block": int(b), "pass": k, "s_hi": r5(T.s_hi[b] * 1.0), "s_lo": r5(new_lo[b])} for b in bad]
                converged = False; stop_after = max(stop_after, k + 3)   # at least two more passes with the point gone
        move = max(float(np.max(np.abs(new_hi - T.s_hi)[has_hi], initial=0.0)), float(np.max(np.abs(new_lo - T.s_lo)[has_lo], initial=0.0)))
        row["largest_block_move_to_next_pass"] = round(move, 6)
        row["normalisation_crystal_hi_lo"] = [r5(norm[1][0]), r5(norm[1][1])]
        row["normalisation_glass_hi_lo"] = [r5(norm[2][0]), r5(norm[2][1])]
        info["passes"].append(row); log(row)
        T.s_hi, T.s_lo = new_hi, new_lo
        k += 1
        if move < tol and not converged:
            converged = True; stop_after = k     # one more pass reports the converged state
    # errors from the last pass's spreads (energy scale: twice the mass ratio's)
    s_hi_err = np.where(has_hi, T.s_hi * cs["err"] / np.where(np.isfinite(cs["median"]) & (cs["median"] > 0), cs["median"], 1.0), 0.0)
    s_lo_err = np.where(has_lo, 2 * T.s_lo * ps["err"], 0.0)
    info["converged"] = converged
    info["guard_dropped"] = guard_dropped
    info["masked"] = [] if mask is None else [int(b) for b in np.flatnonzero(mask)]
    info["pass0"] = pass0
    info["final"] = dict(compton=cs, compton_det=ref_det, pi0=ps, peak=peak, factor=f)
    return T, dict(s_hi_err=s_hi_err, s_lo_err=s_lo_err), dict(n_hi=n_hi, n_lo=n_lo), info


def r5(x):
    return None if x is None or not np.isfinite(x) else round(float(x), 5)


def detector_stats(T, errs):
    det = np.where(np.arange(NBLK) < NB1, 1, 2)
    out = {}
    for d, name in ((1, "crystals"), (2, "glass")):
        m = det == d
        both = m & T.has_lo & T.has_hi
        entry = {"blocks": int(m.sum()), "both_points": int(both.sum()), "pi0_point_only": int((m & T.has_lo & ~T.has_hi).sum()),
                 "compton_point_only": int((m & T.has_hi & ~T.has_lo).sum()), "neither_(kept_1)": int((m & ~T.has_lo & ~T.has_hi).sum())}
        for nm, s, e, h in (("s_hi", T.s_hi, errs["s_hi_err"], T.has_hi), ("s_lo", T.s_lo, errs["s_lo_err"], T.has_lo)):
            sel = m & h
            tr, ob, nb = true_scatter(s[sel], e[sel])
            entry[nm] = {"blocks": nb, "scatter_observed": r5(ob), "statistical_part": r5(np.sqrt(np.mean(e[sel] ** 2))) if sel.any() else None,
                         "scatter_true": r5(tr), "min_max": [r5(s[sel].min()), r5(s[sel].max())] if sel.any() else None,
                         "median_E_GeV": r5(np.median((T.E_hi if nm == "s_hi" else T.E_lo)[sel])) if sel.any() else None}
        if both.sum() > 5:
            x, y = T.s_lo[both], T.s_hi[both]
            ex, ey = errs["s_lo_err"][both], errs["s_hi_err"][both]
            vx, vy = np.var(x, ddof=1), np.var(y, ddof=1)
            tx, ty = max(vx - np.mean(ex ** 2), 0), max(vy - np.mean(ey ** 2), 0)
            entry["s_lo_vs_s_hi"] = {"blocks": int(both.sum()), "pearson": r5(np.corrcoef(x, y)[0, 1]),
                                     "expected_if_identical": r5(np.sqrt(tx / vx * ty / vy)) if vx > 0 and vy > 0 else None,
                                     "slope_s_lo_per_s_hi": r5(np.polyfit(y, x, 1)[0]),
                                     "scatter_of_difference": r5(np.std(x - y, ddof=1)), "statistical_part_of_difference": r5(np.sqrt(np.mean(ex ** 2 + ey ** 2)))}
        out[name] = entry
    return out


def cmd_fit(a):
    files = blind_guard.glob(a.out / "extract", "[0-9]*.npz")
    files = [f for f in files if not f.name.endswith(".tmp.npz")]
    runs_wanted = [int(x) for x in Path(a.runs_file).read_text().split() if x.isdigit()] if a.runs_file else None
    D, runs = load_extracts(files)
    blind_guard.refuse(runs)
    assert not set(runs) & set(COMPARISON), "a comparison run among the extracts"
    missing = sorted(set(runs_wanted) - set(runs)) if runs_wanted else []
    log_lines = []
    T, errs, cnt, info = fit_tables(D, a.min_compton, a.min_pi0, a.tol, a.passes, log=lambda r: (log_lines.append(r), print(r, flush=True)))
    out = a.out / "fit"; out.mkdir(parents=True, exist_ok=True)
    runs_sha = hashlib.sha256(" ".join(map(str, sorted(runs))).encode()).hexdigest()[:16]
    header = [f"/ECAL/blockcorr: per-block energy correction of the forward calorimeter (Phase 13 step 0), written {utc_now()}",
              f"fitted on {len(runs)} runs (sorted list sha256 prefix {runs_sha}; list in fit-runs.txt), existing reconstruction's in-time track-vetoed photons, links of the dump",
              "use: E_corr = E x sum_b w_b / s_b(E), w_b the shower's taken energy in block b; s_b(E) = s_lo (E <= E_lo), s_hi (E >= E_hi), linear in ln E between",
              f"points: Compton (gamma p -> gamma p, weighted median of E/E_miss, n_hi = effective entries >= {a.min_compton}), pi0 (1-3 GeV photon, partner in another block, "
              f"110-160 MeV, median of m/peak squared, n_lo = entries >= {a.min_pi0}); each detector's points normalised to a photon-weighted median of 1",
              f"iteration: {len(info['passes']) - 1} passes, tolerance {a.tol}, converged {info['converged']}",
              "detector 1 = crystals (40 x 40), 2 = lead glass (59 x 59); row, col as the hit dump"]
    T.write(out / "blockcorr-table.txt", header, errs["s_lo_err"], cnt["n_lo"], errs["s_hi_err"], cnt["n_hi"])
    # summary
    det = np.where(np.arange(NBLK) < NB1, 1, 2)
    summ = {"written": utc_now(), "runs": len(runs), "runs_sha256_prefix": runs_sha, "missing_runs": missing,
            "settings": {"min_compton_effective": a.min_compton, "min_pi0_entries": a.min_pi0, "tolerance": a.tol, "max_passes": a.passes,
                         "pi0_window_MeV": list(PI0_WIN), "pi0_photon_band_GeV": list(PI0_BAND)},
            "samples": {"photons": int(len(D["ph_E"])), "compton_rows": int(len(D["c_ph"])), "compton_rows_net_weight": r5(D["c_w"].sum()),
                        "pi0_pairs_70_200": int(len(D["p_m0"])), "photons_without_links": int((D["ph_lb"] < 0).sum()),
                        "largest_block_share_median_compton": r5(np.median(D["ph_lshare"][D["c_ph"]])) if len(D["c_ph"]) else None},
            "iteration": log_lines, "converged": info["converged"], "detectors": {}}
    summ["detectors"] = detector_stats(T, errs)
    p0 = info["pass0"]; fin = info["final"]
    c0 = p0["compton_det"][1]["median"]
    ok = (p0["compton"]["neff"][:NB1] >= 25) & np.isfinite(p0["compton"]["median"][:NB1])
    tr, ob, nb = true_scatter(p0["compton"]["median"][:NB1][ok] / c0, p0["compton"]["err"][:NB1][ok] / c0)
    summ["pass0_compton_crystal_block_scatter"] = {"estimator": "1047: per-block weighted median of E/E_miss over the crystal median, blocks with >= 25 effective entries, statistical part removed in quadrature",
                                                   "blocks": nb, "scatter_true": r5(tr), "scatter_observed": r5(ob), "crystal_median": r5(c0),
                                                   "crystal_robust_width": r5(p0["compton_det"][1]["width"]), "glass_median": r5(p0["compton_det"][2]["median"]),
                                                   "glass_robust_width": r5(p0["compton_det"][2]["width"])}
    c1 = fin["compton_det"][1]["median"]
    ok1 = (fin["compton"]["neff"][:NB1] >= 25) & np.isfinite(fin["compton"]["median"][:NB1])
    tr1, ob1, nb1 = true_scatter(fin["compton"]["median"][:NB1][ok1] / c1, fin["compton"]["err"][:NB1][ok1] / c1)
    summ["in_sample_after_correction"] = {"note": "the fit runs themselves (not a test): Compton crystal width and block scatter with the final table",
                                          "compton_crystal_median": r5(c1), "compton_crystal_robust_width": r5(fin["compton_det"][1]["width"]),
                                          "compton_crystal_block_scatter_true": r5(tr1), "blocks": nb1,
                                          "compton_glass_median": r5(fin["compton_det"][2]["median"]), "compton_glass_robust_width": r5(fin["compton_det"][2]["width"])}
    (out / "blockcorr-summary.yaml").write_text(yaml.safe_dump(summ, sort_keys=False, width=180))
    np.savez_compressed(out / "blockcorr-maps.npz", s_lo=T.s_lo, s_hi=T.s_hi, E_lo=T.E_lo, E_hi=T.E_hi, has_lo=T.has_lo, has_hi=T.has_hi,
                        s_lo_err=errs["s_lo_err"], s_hi_err=errs["s_hi_err"], n_lo=cnt["n_lo"], n_hi=cnt["n_hi"],
                        pass0_compton_median=p0["compton"]["median"], pass0_compton_err=p0["compton"]["err"], pass0_compton_neff=p0["compton"]["neff"],
                        pass0_compton_crystal_median=np.array(c0), pass0_pi0_median=p0["pi0"]["median"], pass0_pi0_err=p0["pi0"]["err"],
                        final_compton_median=fin["compton"]["median"], final_compton_err=fin["compton"]["err"], final_pi0_median=fin["pi0"]["median"],
                        runs=np.array(sorted(runs)))
    print("FIT DONE", len(runs), "runs", flush=True)


def cmd_guard(a):
    d = a.fit
    z = dict(np.load(d / "blockcorr-maps.npz"))
    both = z["has_lo"] & z["has_hi"]
    q = np.where(both, z["s_hi"] / np.where(z["s_lo"] > 0, z["s_lo"], 1), 1.0)
    bad = np.flatnonzero(both & (np.abs(q - 1) > a.max_ratio))
    z["has_hi"] = z["has_hi"].copy(); z["has_hi"][bad] = False
    T = Table(z["s_lo"], z["s_hi"], z["E_lo"], z["E_hi"], z["has_lo"], z["has_hi"])
    head = [l[2:] for l in (d / "blockcorr-table.txt").read_text().splitlines() if l.startswith("# ") and not l.startswith(("# columns", "# one fitted point", "# guard"))]
    nb_all = int(((z["n_hi"] >= yaml.safe_load((d / "blockcorr-summary.yaml").read_text())["settings"]["min_compton_effective"]) & ~z["has_hi"]).sum())
    head.append(f"guard: {nb_all} blocks whose Compton point departs from their pi0 point by more than {100 * a.max_ratio:.0f}% keep the pi0 point alone")
    T.write(d / "blockcorr-table.txt", head, z["s_lo_err"], z["n_lo"], z["s_hi_err"], z["n_hi"])
    np.savez_compressed(d / "blockcorr-maps.npz", **z)
    S = yaml.safe_load((d / "blockcorr-summary.yaml").read_text())
    bad = np.flatnonzero((z["n_hi"] >= S["settings"]["min_compton_effective"]) & ~z["has_hi"])   # every guarded block (idempotent)
    det, row, col = block_drc(bad)
    S["guard"] = {"rule": f"|s_hi / s_lo - 1| > {a.max_ratio}: the Compton point is dropped, the block keeps its pi0 point (constant in E)",
                  "written": utc_now(), "blocks": [{"detector": int(det[i]), "row": int(row[i]), "col": int(col[i]), "s_lo": r5(z["s_lo"][b]), "s_hi_dropped": r5(z["s_hi"][b])}
                                                   for i, b in enumerate(bad)]}
    S["detectors"] = detector_stats(T, {"s_lo_err": z["s_lo_err"], "s_hi_err": z["s_hi_err"]})
    S["detectors_note"] = "after the guard"
    (d / "blockcorr-summary.yaml").write_text(yaml.safe_dump(S, sort_keys=False, width=180))
    print("GUARD", len(bad), "blocks")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    e = sub.add_parser("extract"); e.add_argument("--run", type=int, required=True)
    e.add_argument("--skim", type=Path, required=True, help="the skim folder of the reconstruction passes")
    e.add_argument("--out", type=Path, required=True); e.set_defaults(func=cmd_extract)
    f = sub.add_parser("fit"); f.add_argument("--out", type=Path, required=True); f.add_argument("--runs-file")
    f.add_argument("--min-compton", type=float, default=50.0); f.add_argument("--min-pi0", type=float, default=200.0)
    f.add_argument("--tol", type=float, default=5e-4); f.add_argument("--passes", type=int, default=10)
    f.set_defaults(func=cmd_fit)
    g = sub.add_parser("guard"); g.add_argument("--fit", type=Path, required=True); g.add_argument("--max-ratio", type=float, default=0.15)
    g.set_defaults(func=cmd_guard)
    a = ap.parse_args(); a.func(a)


if __name__ == "__main__":
    main()
