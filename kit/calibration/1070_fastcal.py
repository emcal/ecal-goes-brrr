#!/usr/bin/env python
"""Fast per-block pi0 calibration, prototype (plan.md).

The pair table is the block recalibration's extract (1060 extract: per photon its energy and its blocks with the shares
w_b; per pair the uncorrected mass m0), made once. A calibration round with block scales s_b (s = E_measured / E_true,
as 1060 and the plugin) gives each photon f = sum_b w_b / s_b and each pair m = m0 sqrt(f1 f2): seconds, no
reconstruction pass. Energy only: positions and opening angles are not recomputed (the extract holds no positions).

Two methods on the same pairs (one photon 1-3 GeV with its partner in another block, pair 110-160 MeV on the
uncorrected masses, as 1060):
  median   1060's pi0 point alone (fit_tables with the Compton point switched off): per block the median of m / peak
           of the photons whose largest block it is; s <- s x r^2; per-detector normalisation; up to 10 passes.
  joint    all block scales in one robust least-squares fit: unknowns d_b = ln s_b of every block a pair touches,
           residual ln(m / peak) with the current scales, Gauss-Newton with the exact Jacobian
           d ln m / d d_b = -0.5 (w1b/s_b/f1 + w2b/s_b/f2), Tukey weights (c = 3 robust sigma, re-centred on the corrected
           peak each round), sparse LSQR with a weak prior (damp) pulling unconstrained blocks to 0, per-detector
           normalisation to the median scale of the entries (as 1060). Error per block sigma / sqrt(sum W J^2).

  toy    (workstation) injected crystal gains, 3x3 footprints, flat background: recovery slope, pulls, both methods
  scan   (farm) the decision records' scans: fit settings, the two-point table held out, strength, bootstrap, periods
  run    (farm) early-period fit and test halves, late runs a separate row: both methods, learning curve, held-out
         pi0 block spread and peak widths, held-out gamma p -> gamma p crystal width and block scatter, seconds per round

  uv run --with numpy --with scipy --with pyyaml python kit/calibration/1070_fastcal.py toy --out <yaml>
  python 1070_fastcal.py run --extract <dir> --out <dir>      (inside the container on the farm)
"""
import argparse
import importlib.util
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
import sys as _sys; _sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from kitpaths import kit_file  # noqa: E402  the kit's scripts sit in several folders; kit_file finds a sibling by name
sys.path.insert(0, str(HERE))
import blind_guard  # noqa: E402

blind_guard.install()
import yaml  # noqa: E402
from scipy.sparse import csr_matrix  # noqa: E402
from scipy.sparse.linalg import lsqr  # noqa: E402

GAIN_CHANGE = 133526        # crystal gains set again from this run on (calibration report)


def load_script(name, file):
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, kit_file(file))
    mod = importlib.util.module_from_spec(spec); sys.modules[name] = mod; spec.loader.exec_module(mod)
    return mod


F = load_script("brcfit", "1060_brc_fit.py")
NB1, NBLK = F.NB1, F.NBLK
KEYS = ("ph_E", "ph_det", "ph_lb", "ph_lshare", "ph_nlink", "lk_blk", "lk_w", "c_ph", "c_w", "c_Emiss", "c_region", "p_i1", "p_i2", "p_m0")


# ---------------------------------------------------------------------------------------------------------------------
# data handling: each extract read once, subsets concatenated in memory


def read_once(files):
    out = []
    for f in files:
        z = np.load(f)
        d = {k: z[k] for k in KEYS}; d["run"] = int(z["run"])
        out.append(d)
    return out


def concat(parts):
    L = {k: [] for k in KEYS}; nph = 0
    for d in parts:
        for k in KEYS:
            v = d[k]
            if k in ("c_ph", "p_i1", "p_i2"):
                v = v + nph
            L[k].append(v)
        nph += len(d["ph_E"])
    D = {k: np.concatenate(v) for k, v in L.items()}
    D["ph_off"] = np.r_[0, np.cumsum(D["ph_nlink"])].astype(np.int64)
    return D


def pair_set(D, f=None):
    """1060's pi0 entries and the pairs behind them (frozen on uncorrected masses). With f (per photon E_corr / E), the
    window and the photon band are applied to the corrected values (v2's outer iteration); m0 stays uncorrected."""
    E = D["ph_E"].astype(float); lb = D["ph_lb"].astype(np.int64)
    i1, i2, m0 = D["p_i1"], D["p_i2"], D["p_m0"].astype(float)
    ms = m0 if f is None else m0 * np.sqrt(f[i1] * f[i2])
    if f is not None:
        E = E * f
    win = (ms > F.PI0_WIN[0]) & (ms < F.PI0_WIN[1])
    ent_ph, ent_pr = [], []
    for a_, b_ in ((i1, i2), (i2, i1)):
        ok = win & (E[a_] >= F.PI0_BAND[0]) & (E[a_] < F.PI0_BAND[1]) & (lb[a_] >= 0) & (lb[b_] >= 0) & (lb[a_] != lb[b_])
        ent_ph.append(a_[ok]); ent_pr.append(np.flatnonzero(ok))
    ent_ph = np.concatenate(ent_ph); ent_pr = np.concatenate(ent_pr)
    pairs = np.unique(ent_pr)
    return dict(i1=i1[pairs], i2=i2[pairs], m0=m0[pairs], ent_ph=ent_ph, ent_pr=ent_pr, pairs=pairs)


def photon_links(D, photons):
    """The links of the given photons: row (index into photons), block, w (the energy the shower takes from the block,
    GeV, as 1060 stores it) and the photon's summed w."""
    noff, src = F.gather(D["ph_off"], photons)
    blk = D["lk_blk"][src].astype(np.int64); w = D["lk_w"][src].astype(float)
    row = np.repeat(np.arange(len(photons)), np.diff(noff))
    wsum = np.bincount(row, weights=w, minlength=len(photons))
    return row, blk, w, wsum


def photon_factor(D, s, photons, L=None):
    """f = E_corr / E = sum_b w_b / s_b / sum_b w_b per photon (1060's Table.factor; 1 without links); also the links
    and the unnormalised sum_b w_b / s_b."""
    row, blk, w, wsum = L if L is not None else photon_links(D, photons)
    num = np.bincount(row, weights=w / s[blk], minlength=len(photons))
    f = np.where(wsum > 0, num / np.where(wsum > 0, wsum, 1.0), 1.0)
    return f, row, blk, w, num


# ---------------------------------------------------------------------------------------------------------------------
# the joint fit


def robust_sigma(x):
    q16, q50, q84 = np.percentile(x, [16, 50, 84])
    return q50, 0.5 * (q84 - q16)


def joint_fit(D, P, rounds=5, damp=20.0, tukey_c=3.0, iter_lim=300, min_entries=200, log=print, fix_unfitted=False, class_sigma=False,
              band_only=False):
    """Returns (s, err, fitted, info): s over NBLK (1 where unfitted), err, per-round log with seconds.
    damp is LSQR's damping of each round's step (Levenberg-like), not a prior on the scales.
    v2 options (review): fix_unfitted holds blocks under min_entries at 1 during the fit (v1 let them float and
    reset them to 1 at output); class_sigma gives crystal-crystal, mixed and glass-glass pairs their own robust sigma for
    the weights, the Tukey cut and the errors (v1: one global sigma). band_only (F7 test): only the blocks of photons
    inside the 1-3 GeV band carry derivatives, so the fit learns from the same photons as the median method (the
    partners still enter the masses with their current scales)."""
    i1, i2, m0 = P["i1"], P["i2"], P["m0"]
    npair = len(m0)
    photons = np.r_[i1, i2]
    pidx = np.r_[np.arange(npair), np.arange(npair)]
    d = np.zeros(NBLK)
    # blocks fitted: those with at least min_entries entries as the photon's largest block (as the median method), the
    # rest touched by pairs are free in the fit but pulled to 0 by the prior and reported as unfitted (scale 1)
    eb = D["ph_lb"].astype(np.int64)[P["ent_ph"]]
    n_ent = np.bincount(eb, minlength=NBLK)
    fitted = n_ent >= min_entries
    info = {"rounds": [], "pairs": int(npair)}
    lbp = D["ph_lb"].astype(np.int64)
    cls = np.where(lbp[i1] < NB1, 0, 1) + np.where(lbp[i2] < NB1, 0, 1)      # 0 crystal-crystal, 1 mixed, 2 glass-glass
    free = fitted.astype(float) if fix_unfitted else np.ones(NBLK)
    Eph = D["ph_E"].astype(float)[photons]
    inband = ((Eph >= F.PI0_BAND[0]) & (Eph < F.PI0_BAND[1])).astype(float) if band_only else np.ones(len(photons))

    def sigmas(lr, mu):
        if not class_sigma:
            return np.full(npair, robust_sigma(lr)[1])
        sg = np.empty(npair)
        for c in (0, 1, 2):
            k = cls == c
            sg[k] = robust_sigma(lr[k])[1] if k.sum() > 100 else robust_sigma(lr)[1]
        return sg
    sig = None
    tl = time.time()
    L = photon_links(D, photons)
    info["seconds_links"] = round(time.time() - tl, 2)
    for r in range(rounds):
        t0 = time.time()
        s = np.exp(d)
        f, row, blk, w, num = photon_factor(D, s, photons, L)
        jac = -0.5 * (w / s[blk]) / np.where(num[row] > 0, num[row], 1.0) * free[blk] * inband[row]   # d ln m / d d_b for each link
        m = m0 * np.sqrt(f[:npair] * f[npair:])
        lr = np.log(m)
        mu, sig0 = robust_sigma(lr)
        sig = sigmas(lr, mu) if class_sigma else sig0
        res = lr - mu
        u = res / (tukey_c * sig)
        W = np.where(np.abs(u) < 1, (1 - u ** 2) ** 2, 0.0)  # Tukey biweight
        sw = np.sqrt(W) / sig
        rows = pidx[row]
        t1 = time.time()
        A = csr_matrix((jac * sw[rows], (rows, blk)), shape=(npair, NBLK))
        b = -res * sw
        t2 = time.time()
        sol = lsqr(A, b, damp=damp, iter_lim=iter_lim, atol=1e-8, btol=1e-8)
        t3 = time.time()
        dd = sol[0]
        d = d + dd
        # per-detector normalisation to the median scale of the entries (1060's rule for the pi0 point)
        for det, sl in ((1, slice(0, NB1)), (2, slice(NB1, NBLK))):
            sel = (eb >= sl.start) & (eb < sl.stop) & fitted[eb]
            if sel.any():
                med_ = float(np.median(d[eb[sel]]))
                if fix_unfitted:
                    seg = d[sl]; seg[fitted[sl]] -= med_
                else:
                    d[sl] -= med_
        dt = time.time() - t0
        row_log = {"round": r, "seconds": round(dt, 2), "seconds_build": round(t2 - t1, 2), "seconds_solve": round(t3 - t2, 2), "lsqr_iterations": int(sol[2]), "robust_sigma_ln_m": round(float(sig0), 5),
                   "peak_MeV": round(float(np.exp(mu)), 3), "pairs_with_weight": int((W > 0).sum()),
                   "robust_sigma_by_class": [round(float(robust_sigma(lr[cls == c])[1]), 5) if (cls == c).sum() > 100 else None for c in (0, 1, 2)],
                   "largest_fitted_move": round(float(np.max(np.abs(dd[fitted]), initial=0.0)), 6),
                   "largest_unfitted_move": round(float(np.max(np.abs(d[~fitted]), initial=0.0)), 6)}
        info["rounds"].append(row_log); log(row_log)
    # errors: sigma / sqrt(sum W J^2) per block (diagonal approximation)
    s = np.exp(d)
    f, row, blk, w, num = photon_factor(D, s, photons, L)
    jac = -0.5 * (w / s[blk]) / np.where(num[row] > 0, num[row], 1.0)
    m = m0 * np.sqrt(f[:npair] * f[npair:]); mu, sig = robust_sigma(np.log(m))
    sgp = sigmas(np.log(m), mu)
    u = (np.log(m) - mu) / (tukey_c * sgp); W = np.where(np.abs(u) < 1, (1 - u ** 2) ** 2, 0.0)
    info_b = np.bincount(blk, weights=W[pidx[row]] * jac ** 2 / sgp[pidx[row]] ** 2, minlength=NBLK)
    err = np.where(info_b > 0, s / np.sqrt(np.maximum(info_b, 1e-30)), np.inf)
    s_out = np.where(fitted, s, 1.0)
    info["fitted_blocks"] = {"crystals": int(fitted[:NB1].sum()), "glass": int(fitted[NB1:].sum())}
    info["seconds_total"] = round(sum(x["seconds"] for x in info["rounds"]), 2)
    return s_out, np.where(fitted, err, 0.0), fitted, info


def median_fit(D, passes=10, min_entries=200, log=print):
    t0 = time.time()
    T, errs, cnt, info = F.fit_tables(D, 1e18, min_entries, 5e-4, passes, log=lambda r: None)
    dt = time.time() - t0
    s = np.where(T.has_lo, T.s_lo, 1.0)
    out = {"seconds_total": round(dt, 2), "passes": len(info["passes"]) - 1, "converged": bool(info["converged"]),
           "largest_move_per_pass": [r_.get("largest_block_move_to_next_pass") for r_ in info["passes"]],
           "seconds_per_pass": round(dt / max(len(info["passes"]), 1), 2),
           "fitted_blocks": {"crystals": int(T.has_lo[:NB1].sum()), "glass": int(T.has_lo[NB1:].sum())}}
    log(out)
    return s, errs["s_lo_err"], T.has_lo.copy(), out


def table_of(s):
    T = F.Table(s_lo=s, s_hi=s, has_lo=np.ones(NBLK, bool), has_hi=np.zeros(NBLK, bool))
    return T


# ---------------------------------------------------------------------------------------------------------------------
# measures on a held-out set


def measures(D, s, min_block=25):
    """s: constant scales over NBLK, or a 1060 Table (s_b(E) at each photon's energy). pi0 per-block spread (1047 estimator), pi0 robust widths by detector pair, gamma p -> gamma p crystal width and
    block scatter, with constant scales s (1 = uncorrected)."""
    E = D["ph_E"].astype(float); lb = D["ph_lb"].astype(np.int64)
    allph = np.arange(len(E))
    if isinstance(s, F.Table):
        f = s.factor(E, D["ph_off"], D["lk_blk"].astype(np.int64), D["lk_w"].astype(float))
    else:
        f = photon_factor(D, s, allph)[0]
    P = pair_set(D)
    m = P["m0"] * np.sqrt(f[P["i1"]] * f[P["i2"]])
    out = {}
    # entries: m of the entry's pair (index into the pair list)
    pos = np.searchsorted(P["pairs"], P["ent_pr"])
    mq = m[pos]; eb = lb[P["ent_ph"]]
    peak = float(np.median(mq))
    ps = F.block_stats(eb, mq / peak, np.ones(len(eb)), F.M_EDGES, NBLK)
    for name, sl in (("crystals", slice(0, NB1)), ("glass", slice(NB1, NBLK))):
        ok = ps["sum"][sl] >= min_block
        sc, so, nb = F.true_scatter(ps["median"][sl][ok], ps["err"][sl][ok])
        out[f"pi0 block spread, {name} (mass ratio, statistical part removed)"] = {"true": rnd(sc), "observed": rnd(so), "blocks": nb}
    # robust width of m / peak, pairs of the set, by detector of both photons' largest blocks
    d1 = np.where(lb[P["i1"]] < NB1, 1, 2); d2 = np.where(lb[P["i2"]] < NB1, 1, 2)
    for name, sel in (("crystal-crystal", (d1 == 1) & (d2 == 1)), ("glass-glass", (d1 == 2) & (d2 == 2)), ("all", np.ones(len(m), bool))):
        x = m[sel] / peak
        if len(x) > 100:
            q16, q50, q84 = np.percentile(x, [16, 50, 84])
            out[f"pi0 robust width in the window, {name} pairs"] = {"width": rnd(0.5 * (q84 - q16)), "pairs": int(len(x))}
    out["pi0 entries peak MeV"] = round(peak, 3)
    # gamma p -> gamma p (Compton rows, net weights), crystals by the photon's largest block
    cph = D["c_ph"]; okc = lb[cph] >= 0
    cph = cph[okc]; cw = D["c_w"].astype(float)[okc]; cb = lb[cph]
    rC = E[cph] * f[cph] / D["c_Emiss"].astype(float)[okc]
    cr = cb < NB1
    st = F.all_stats(rC[cr], cw[cr], F.R_EDGES)
    bs = F.block_stats(cb[cr], rC[cr], cw[cr], F.R_EDGES, NB1)
    ok = bs["neff"] >= min_block
    sc, so, nb = F.true_scatter(bs["median"][ok] / st["median"], bs["err"][ok] / st["median"])
    out["gamma p crystal robust width"] = rnd(st["width"]); out["gamma p crystal median"] = rnd(st["median"])
    # interior against edge crystals (outer ring of the insert, and the blocks within two of the beam hole), by the largest block
    _, rr, cc = F.block_drc(cb[cr])
    edge = (rr == 0) | (rr == 39) | (cc == 0) | (cc == 39) | ((np.abs(rr - 19.5) <= 2.5) & (np.abs(cc - 19.5) <= 2.5))
    for nm, sel in (("interior", ~edge), ("edge", edge)):
        if sel.sum() > 100:
            out[f"gamma p crystal robust width, {nm}"] = rnd(F.all_stats(rC[cr][sel], cw[cr][sel], F.R_EDGES)["width"])
    out["gamma p crystal block scatter"] = {"true": rnd(sc), "observed": rnd(so), "blocks": nb}
    out["gamma p crystal rows, net"] = round(float(cw[cr].sum()), 1)
    return out


def rnd(x):
    return None if x is None or not np.isfinite(x) else round(float(x), 5)


def compare(sa, sb, ma, mb, sel_det):
    ok = ma & mb & sel_det
    if ok.sum() < 3:
        return None
    a, b = sa[ok], sb[ok]
    return {"blocks": int(ok.sum()), "pearson": rnd(np.corrcoef(a, b)[0, 1]), "rms_difference": rnd(np.std(a - b))}


# ---------------------------------------------------------------------------------------------------------------------
# toy


def cmd_toy(a):
    rng = np.random.default_rng(a.seed)
    g = np.ones(NBLK)
    rows, cols = np.divmod(np.arange(NB1), 40)
    g[:NB1] = 1 + 0.012 * np.sin(rows / 7.0) * np.cos(cols / 9.0) + rng.normal(0, a.sig, NB1)

    def footprint(c):
        r, q = np.divmod(c, 40)
        nb = []
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if (dr, dc) == (0, 0):
                    continue
                rr, cc = r + dr, q + dc
                nb.append(np.where((rr >= 0) & (rr < 40) & (cc >= 0) & (cc < 40), rr * 40 + cc, -1))
        nb = np.stack(nb, 1)
        wn = np.where(nb >= 0, rng.uniform(0.5, 1.5, nb.shape), 0.0)
        wn = wn / wn.sum(1, keepdims=True) * (1 - a.share)
        return np.concatenate([c[:, None], nb], 1), np.concatenate([np.full((len(c), 1), a.share), wn], 1)

    def sample(npair, ncomp):
        def photons(c, Et):
            blk, wt = footprint(c)
            gg = np.where(blk >= 0, g[np.maximum(blk, 0)], 0.0)
            Em = Et * (gg * wt).sum(1)
            # measured shares: the true deposit times the block's gain, renormalised (what a reconstruction stores)
            wm = np.where(blk >= 0, wt * gg, 0.0) * Et[:, None]   # GeV taken from each block, as the extracts store it
            keep = blk >= 0
            return Em, blk[keep].astype(np.int32), wm[keep].astype(np.float32), keep.sum(1)
        c1 = rng.integers(0, NB1, npair); c2 = rng.integers(0, NB1, npair)
        E1 = rng.uniform(0.6, 4.0, npair); E2 = rng.uniform(0.6, 4.0, npair)
        Em1, b1, w1, n1 = photons(c1, E1); Em2, b2, w2, n2 = photons(c2, E2)
        m0 = 134.977 * np.sqrt(Em1 / E1 * Em2 / E2) * rng.normal(1, a.res, npair)
        bkg = rng.random(npair) < a.bkg
        m0 = np.where(bkg, rng.uniform(70, 200, npair), m0)
        cC = rng.integers(0, NB1, ncomp); EtC = rng.uniform(8, 11.5, ncomp)
        EmC, bC, wC, nC = photons(cC, EtC)
        EmC = EmC * rng.normal(1, 0.023, ncomp)
        nc = ncomp
        D = {"ph_E": np.r_[EmC, Em1, Em2].astype(np.float32), "ph_det": np.ones(nc + 2 * npair, np.int8),
             "ph_nlink": np.r_[nC, n1, n2].astype(np.int32), "lk_blk": np.r_[bC, b1, b2], "lk_w": np.r_[wC, w1, w2],
             "c_ph": np.arange(nc), "c_w": np.ones(nc, np.float32), "c_Emiss": (EtC * rng.normal(1, 0.0015, nc)).astype(np.float32),
             "c_region": np.full(nc, 2, np.int8), "p_i1": nc + np.arange(npair), "p_i2": nc + npair + np.arange(npair), "p_m0": m0.astype(np.float32)}
        D["ph_off"] = np.r_[0, np.cumsum(D["ph_nlink"])].astype(np.int64)
        D["ph_lb"], D["ph_lshare"] = F.largest_block(D["ph_off"], D["lk_blk"], D["lk_w"])
        return D
    Dfit = sample(a.pairs, NB1 * 40); Dtest = sample(a.pairs, NB1 * 40)
    P = pair_set(Dfit)
    sj, ej, mj, ij = joint_fit(Dfit, P, rounds=a.rounds, log=lambda r: print("joint", r, flush=True))
    sm, em, mm, im = median_fit(Dfit, log=lambda r: print("median", r, flush=True))
    gn = g / np.median(g[:NB1])
    crys = np.zeros(NBLK, bool); crys[:NB1] = True
    res = {"settings": {k: v for k, v in vars(a).items() if k != "func"} | {"out": str(a.out)}, "injected_scatter": rnd(np.std(gn[:NB1]))}
    for name, s, e, mk, inf in (("joint", sj, ej, mj, ij), ("median", sm, em, mm, im)):
        ok = mk & crys
        x, y = gn[ok], s[ok] / np.median(s[ok])
        slope = float(np.polyfit(x - 1, y - 1, 1)[0])
        dif = y - x
        res[name] = {"blocks": int(ok.sum()), "slope_fitted_vs_injected": rnd(slope), "pearson": rnd(np.corrcoef(x, y)[0, 1]),
                     "rms_difference": rnd(np.std(dif)), "mean_reported_error": rnd(np.mean(e[ok])),
                     "pull_rms": rnd(np.std(dif / np.where(e[ok] > 0, e[ok], np.nan))) if name == "joint" else None,
                     "seconds_total": inf["seconds_total"]}
    res["held_out"] = {"uncorrected": measures(Dtest, np.ones(NBLK)), "median": measures(Dtest, sm), "joint": measures(Dtest, sj),
                       "true gains": measures(Dtest, gn)}
    txt = yaml.safe_dump(res, sort_keys=False, width=160)
    print(txt)
    if a.out:
        a.out.write_text(txt)


# ---------------------------------------------------------------------------------------------------------------------
# run on the extracts


def cmd_run(a):
    """One task of the farm array (each writes its own yaml as soon as its part is done):
      joint    early period: joint fit on the fit half; held-out and in-sample measures (uncorrected and joint)
      median   early period: per-block median fit on the same fit half; held-out and in-sample measures (median)
      curve    early period: both methods on the first 5, 10, 20 fit runs; held-out pi0 and gamma p measures
      late     late period: joint and median on its own odd/even halves; held-out measures"""
    files = sorted(a.extract.glob("[0-9]*.npz"), key=lambda p: int(p.stem))
    runs = [int(p.stem) for p in files]
    blind_guard.refuse(runs)
    assert not set(runs) & set(F.COMPARISON), "a comparison run among the extracts"
    early = [f for f in files if int(f.stem) < GAIN_CHANGE]; late = [f for f in files if int(f.stem) >= GAIN_CHANGE]
    out = a.out; out.mkdir(parents=True, exist_ok=True)
    fl = late if a.task == "late" else early
    fit_f, test_f = fl[0::2], fl[1::2]
    t0 = time.time()
    res = {"task": a.task, "written": None, "settings": {"rounds": a.rounds, "damp": a.damp, "min_entries": a.min_entries, "passes": a.passes},
           "fit_runs": [int(f.stem) for f in fit_f], "test_runs": [int(f.stem) for f in test_f]}
    path = out / f"fastcal-{a.task}.yaml"

    def save():
        res["written"] = F.utc_now(); res["seconds_wall"] = round(time.time() - t0, 1)
        path.write_text(yaml.safe_dump(res, sort_keys=False, width=200))

    def timed_measures(D, s, name):
        tm = time.time(); m = measures(D, s); print(f"measures {name}: {round(time.time() - tm, 1)} s", flush=True)
        return m
    fit_parts = read_once(fit_f); test_parts = read_once(test_f)
    res["seconds_to_read"] = round(time.time() - t0, 1)
    Dt = concat(test_parts)
    if a.task in ("joint", "median", "late"):
        Df = concat(fit_parts); P = pair_set(Df)
        res["fit pairs"] = int(len(P["pairs"])); res["fit entries"] = int(len(P["ent_ph"]))
        print(f"{a.task}: {len(fit_f)} fit runs, {len(test_f)} test runs, {len(P['pairs'])} pairs", flush=True)
        methods = {"joint": ["joint"], "median": ["median"], "late": ["joint", "median"]}[a.task]
        held = {}; insample = {}
        if a.task in ("joint", "late"):
            held["uncorrected"] = timed_measures(Dt, np.ones(NBLK), "test uncorrected"); save()
        S = {}
        for meth in methods:
            if meth == "joint":
                s_, e_, m_, inf = joint_fit(Df, P, rounds=a.rounds, damp=a.damp, min_entries=a.min_entries, log=lambda r: print("joint", r, flush=True))
            else:
                s_, e_, m_, inf = median_fit(Df, passes=a.passes, min_entries=a.min_entries, log=lambda r: print("median", r, flush=True))
            S[meth] = (s_, e_, m_)
            res[meth] = inf
            np.savez_compressed(out / f"fastcal-{a.task}-{meth}.npz", s=s_, e=e_, fitted=m_)
            held[meth] = timed_measures(Dt, s_, f"test {meth}")
            res["held-out test half"] = held; save()
            insample[meth] = timed_measures(Df, s_, f"fit {meth}")
            res["in-sample fit half"] = insample; save()
        if len(S) == 2:
            crys = np.zeros(NBLK, bool); crys[:NB1] = True
            (sj, _, mj), (sm, _, mm) = S["joint"], S["median"]
            res["joint vs median scales"] = {"crystals": compare(sj, sm, mj, mm, crys), "glass": compare(sj, sm, mj, mm, ~crys)}
        if a.task in ("joint", "late"):
            insample["uncorrected"] = timed_measures(Df, np.ones(NBLK), "fit uncorrected"); save()
    else:
        lc = []
        for n in a.curve:
            if n >= len(fit_parts):
                continue
            Dn = concat(fit_parts[:n]); Pn = pair_set(Dn)
            sjn, _, _, ijn = joint_fit(Dn, Pn, rounds=a.rounds, damp=a.damp, min_entries=a.min_entries, log=lambda r: None)
            smn, _, _, imn = median_fit(Dn, passes=a.passes, min_entries=a.min_entries, log=lambda r: None)
            row = {"fit_runs": n, "pairs": int(len(Pn["pairs"])), "joint_seconds": ijn["seconds_total"], "median_seconds": imn["seconds_total"],
                   "joint_fitted": ijn["fitted_blocks"], "median_fitted": imn["fitted_blocks"]}
            for name, s_ in (("joint", sjn), ("median", smn)):
                m_ = measures(Dt, s_)
                row[name] = {k: m_[k] for k in m_ if k.startswith("pi0 block spread") or k.startswith("gamma p crystal block") or k == "gamma p crystal robust width"}
            lc.append(row); print("curve", row, flush=True)
            res["learning curve (held-out test half)"] = lc; save()
    save()
    print(f"FASTCAL DONE {a.task}", flush=True)


# ---------------------------------------------------------------------------------------------------------------------
# scans for the decision records: fit settings around the chosen ones, the two-point table held
# out, a strength scan, a bootstrap over held-out runs, and the per-period table


KEEP = ("gamma p crystal robust width", "gamma p crystal robust width, interior", "gamma p crystal robust width, edge", "gamma p crystal block scatter", "pi0 robust width in the window, crystal-crystal pairs",
        "pi0 robust width in the window, glass-glass pairs", "pi0 robust width in the window, all pairs",
        "pi0 block spread, crystals (mass ratio, statistical part removed)", "pi0 block spread, glass (mass ratio, statistical part removed)")


def gp_by_energy_table(D, T):
    """gp_by_energy for a Table (energy-dependent scales)."""
    E = D["ph_E"].astype(float); lb = D["ph_lb"].astype(np.int64)
    f = T.factor(E, D["ph_off"], D["lk_blk"].astype(np.int64), D["lk_w"].astype(float))
    cph = D["c_ph"]; okc = lb[cph] >= 0; cph = cph[okc]; cw = D["c_w"].astype(float)[okc]; Em = D["c_Emiss"].astype(float)[okc]
    cr = lb[cph] < NB1; r = E[cph] * f[cph] / Em
    out = {}
    for lo, hi in ((7.0, 8.5), (8.5, 9.5), (9.5, 10.5), (10.5, 11.6)):
        k = cr & (Em >= lo) & (Em < hi)
        if k.sum() > 200:
            st = F.all_stats(r[k], cw[k], F.R_EDGES); out[f"{lo:g}-{hi:g} GeV"] = {"width": rnd(st["width"]), "median": rnd(st["median"]), "photons": int(k.sum())}
    return out


def gp_by_energy(D, s):
    """Gamma p crystal robust width and median by expected energy (E_miss) bins, constant scales s."""
    E = D["ph_E"].astype(float); lb = D["ph_lb"].astype(np.int64)
    f = photon_factor(D, s, np.arange(len(E)))[0]
    cph = D["c_ph"]; okc = lb[cph] >= 0; cph = cph[okc]; cw = D["c_w"].astype(float)[okc]; Em = D["c_Emiss"].astype(float)[okc]
    cr = lb[cph] < NB1; r = E[cph] * f[cph] / Em
    out = {}
    for lo, hi in ((7.0, 8.5), (8.5, 9.5), (9.5, 10.5), (10.5, 11.6)):
        k = cr & (Em >= lo) & (Em < hi)
        if k.sum() > 200:
            st = F.all_stats(r[k], cw[k], F.R_EDGES); out[f"{lo:g}-{hi:g} GeV"] = {"width": rnd(st["width"]), "median": rnd(st["median"]), "photons": int(k.sum())}
    return out


def flat(m):
    out = {}
    for k in KEEP:
        v = m.get(k)
        out[k] = v.get("true", v.get("width")) if isinstance(v, dict) else v
    return out


MASK = np.zeros(NBLK, bool)
GUARD = None


def table_fit(D, min_compton=50.0, min_pi0=200, passes=10, full=False):
    t0 = time.time()
    T, errs, cnt, info = F.fit_tables(D, min_compton, min_pi0, 5e-4, passes, log=lambda r: None, mask=MASK if MASK.any() else None, guard=GUARD)
    inf = {"seconds_total": round(time.time() - t0, 1), "passes": len(info["passes"]) - 1, "converged": bool(info["converged"]),
           "guard_dropped": [dict(g, row=int(F.block_drc(g["block"])[1]), col=int(F.block_drc(g["block"])[2]), detector=int(F.block_drc(g["block"])[0]))
                             for g in info["guard_dropped"]], "masked": info["masked"],
           "points": {"crystals_lo": int(T.has_lo[:NB1].sum()), "crystals_hi": int(T.has_hi[:NB1].sum()),
                      "glass_lo": int(T.has_lo[NB1:].sum()), "glass_hi": int(T.has_hi[NB1:].sum())}}
    if full:
        return T, inf, errs, cnt
    return T, inf


def strength(x, alpha):
    if isinstance(x, F.Table):
        return F.Table(s_lo=x.s_lo ** alpha, s_hi=x.s_hi ** alpha, E_lo=x.E_lo, E_hi=x.E_hi, has_lo=x.has_lo, has_hi=x.has_hi)
    return x ** alpha


def bootstrap(parts, sets, n, seed=7, log=print):
    """Resample held-out runs with replacement; per resample every scale set on the same resampled runs (paired)."""
    rng = np.random.default_rng(seed)
    rows = []
    for i in range(n):
        idx = rng.integers(0, len(parts), len(parts))
        Db = concat([parts[j] for j in idx])
        rows.append({name: flat(measures(Db, sv)) for name, sv in sets.items()})
        log(f"bootstrap {i + 1}/{n}")
    def sd(v):
        v = [x for x in v if x is not None]
        return rnd(np.std(v, ddof=1)) if len(v) > 1 else None

    def dif(x, y):
        return None if x is None or y is None else x - y
    out = {"resamples": n, "runs": len(parts), "sd": {}, "paired_difference_sd": {}}
    names = list(sets)
    for name in names:
        out["sd"][name] = {k: sd([r[name][k] for r in rows]) for k in KEEP}
    for a_ in names[1:]:
        for b_ in names[1:]:
            if a_ < b_:
                out["paired_difference_sd"][f"{a_} - {b_}"] = {k: sd([dif(r[a_][k], r[b_][k]) for r in rows]) for k in KEEP}
    return out


# ---------------------------------------------------------------------------------------------------------------------
# the joint fit of both calibration samples (own design, Codex and Antigravity ranked it first)


def freeze_rule(D, frac=0.5, min_neigh=50.0):
    """Weak channels: blocks whose occupancy (photons of the extract with this largest block) is under frac x the median
    of their 8 neighbours (same detector, neighbours' median at least min_neigh). Returns a bool mask over NBLK."""
    occ = np.bincount(D["ph_lb"][D["ph_lb"] >= 0].astype(np.int64), minlength=NBLK).astype(float)
    out = np.zeros(NBLK, bool)
    for sl, n in ((slice(0, NB1), 40), (slice(NB1, NBLK), 59)):
        g = occ[sl].reshape(n, n); pad = np.pad(g, 1, constant_values=np.nan)
        nb = np.stack([pad[1 + dr:n + 1 + dr, 1 + dc:n + 1 + dc] for dr in (-1, 0, 1) for dc in (-1, 0, 1) if (dr, dc) != (0, 0)])
        med = np.nanmedian(np.where(nb > 0, nb, np.nan), axis=0)
        # only blocks with all 8 neighbours present and occupied: at a detector edge, the beam hole or the crystal insert's
        # border the occupancy falls for geometric reasons (the first rule froze 146 of 152 outer-ring crystals)
        full = np.all(np.nan_to_num(nb, nan=0.0) > 0, axis=0)
        bad = full & (med >= min_neigh) & (g < frac * med)
        out[sl] = bad.ravel()
    return out


def joint2_fit(D, P, rounds=15, tol=5e-4, tukey_c=3.0, damp=5.0, prior_sig=0.015, min_pi0=200, min_compton=50.0, anchor_hi=True,
               E_lo=1.8, E_hi=9.5, freeze=None, log=print):
    """Per block d_lo = ln s(E_lo), d_hi = ln s(E_hi), ln s_b(E) linear in ln E between, constant outside. Residuals:
    every pi0 pair of P, ln(m0 sqrt(f1 f2)) - mu_pi (a robust sigma per pair class), and every in-time Compton row,
    ln(E f / E_miss) - mu_C (out-of-time rows are left out; the Tukey cut removes most wrong-beam rows); every block of
    every photon carries derivatives; a prior row (d_hi - d_lo) / prior_sig per block with both points; weak channels
    (freeze) and blocks under both thresholds held at 0. Gauss-Newton with LSQR (damping on the step), per-detector
    median normalisation of each point, until the largest move is under tol. Returns (Table, info)."""
    E = D["ph_E"].astype(float); lb = D["ph_lb"].astype(np.int64)
    i1, i2, m0 = P["i1"], P["i2"], P["m0"]; npair = len(m0)
    cph = D["c_ph"]; ok = (lb[cph] >= 0) & (D["c_w"] > 0)
    cph = cph[ok]; cEm = D["c_Emiss"].astype(float)[ok]; ncomp = len(cph)
    photons = np.r_[i1, i2, cph]
    L = photon_links(D, photons)
    row, blk, w, wsum = L
    tk = np.clip(np.log(E[photons] / E_lo) / np.log(E_hi / E_lo), 0.0, 1.0)
    eb = lb[P["ent_ph"]]
    n_lo = np.bincount(eb, minlength=NBLK).astype(float)
    cw = D["c_w"].astype(float)[ok]
    # Compton-point count as 1060 fit_tables counts it (review of finding 2): effective entries
    # (sum w)^2 / sum w^2 over every row of the block, in-time +1 and out-of-time -1/6 (the fit itself uses in-time rows)
    allc = D["c_ph"]; okc = lb[allc] >= 0; wall = D["c_w"].astype(float)[okc]; ball = lb[allc[okc]]
    sw = np.bincount(ball, weights=wall, minlength=NBLK); sw2 = np.bincount(ball, weights=wall ** 2, minlength=NBLK)
    n_hi = np.where(sw2 > 0, np.clip(sw, 0, None) ** 2 / np.where(sw2 > 0, sw2, 1.0), 0.0)
    frz = np.zeros(NBLK, bool) if freeze is None else freeze
    lo_ok = (n_lo >= min_pi0) & ~frz; hi_ok = (n_hi >= min_compton) & ~frz
    free = lo_ok | hi_ok
    both = lo_ok & hi_ok
    lbp = lb
    cls = np.where(lbp[i1] < NB1, 0, 1) + np.where(lbp[i2] < NB1, 0, 1)
    d_lo = np.zeros(NBLK); d_hi = np.zeros(NBLK)
    pb = np.flatnonzero(both); npri = len(pb)
    info = {"rounds": [], "pairs": int(npair), "compton_rows_in_time": int(ncomp), "frozen": [int(b) for b in np.flatnonzero(frz)],
            "points": {"crystals_lo": int(lo_ok[:NB1].sum()), "crystals_hi": int(hi_ok[:NB1].sum()), "glass_lo": int(lo_ok[NB1:].sum()), "glass_hi": int(hi_ok[NB1:].sum())}}
    t0all = time.time()
    # the matrix pattern is fixed: build it once (rows, columns, the order that sums duplicates), then only the values
    # change each round (the profile of 16695162: a fresh build per round cost 600 s on a busy node, the solve 4 s)
    prow = np.where(row < npair, row, np.where(row < 2 * npair, row - npair, npair + row - 2 * npair))
    half = np.where(row < 2 * npair, 0.5, 1.0)
    jlo = np.where(lo_ok[blk], np.where(hi_ok[blk], 1 - tk[row], 1.0), 0.0)
    jhi = np.where(hi_ok[blk], np.where(lo_ok[blk], tk[row], 1.0), 0.0)
    nrow = npair + ncomp + npri
    rows_ = np.r_[prow, prow, npair + ncomp + np.arange(npri), npair + ncomp + np.arange(npri)].astype(np.int64)
    cols_ = np.r_[blk, NBLK + blk, pb, NBLK + pb].astype(np.int64)
    key = rows_ * (2 * NBLK) + cols_
    order = np.argsort(key, kind="stable"); ks = key[order]
    first = np.r_[True, ks[1:] != ks[:-1]]; uid = np.cumsum(first) - 1          # entry -> unique (row, col) slot
    slot = np.empty(len(order), np.int64); slot[order] = uid
    u_rows = (ks[first] // (2 * NBLK)); u_cols = (ks[first] % (2 * NBLK))
    indptr = np.r_[0, np.cumsum(np.bincount(u_rows, minlength=nrow))].astype(np.int64)
    nuniq = int(first.sum())
    A = csr_matrix((np.zeros(nuniq), u_cols.astype(np.int32), indptr), shape=(nrow, 2 * NBLK))
    AT = A.T.tocsr()                                                                   # its pattern, once
    tpos = np.empty(nuniq, np.int64)                                                   # value slot of A -> slot of AT
    Acoo = A.tocoo(); At = csr_matrix((np.arange(nuniq, dtype=float) + 1, A.indices, A.indptr), shape=A.shape).T.tocsr()
    tpos[(At.data - 1).astype(np.int64)] = np.arange(nuniq)
    del Acoo, At, key, ks, order
    from scipy.sparse.linalg import LinearOperator
    for r in range(rounds):
        t0 = time.time()
        # a block with one point: the other follows it (constant scale)
        dl = np.where(lo_ok, d_lo, np.where(hi_ok, d_hi, 0.0)); dh = np.where(hi_ok, d_hi, dl)
        lns = dl[blk] * (1 - tk[row]) + dh[blk] * tk[row]
        sb = np.exp(lns)
        num = np.bincount(row, weights=w / sb, minlength=len(photons))
        f = np.where(wsum > 0, num / np.where(wsum > 0, wsum, 1.0), 1.0)
        base = -(w / sb) / np.where(num[row] > 0, num[row], 1.0)          # d ln f / d ln s_b for each link
        # pi0 residuals
        lm = np.log(m0 * np.sqrt(f[:npair] * f[npair:2 * npair]))
        mu_p = robust_sigma(lm)[0]
        sp = np.empty(npair)
        for c in (0, 1, 2):
            k = cls == c; sp[k] = robust_sigma(lm[k])[1] if k.sum() > 100 else robust_sigma(lm)[1]
        rp = lm - mu_p; up = rp / (tukey_c * sp); Wp = np.where(np.abs(up) < 1, (1 - up ** 2) ** 2, 0.0)
        # Compton residuals
        lc = np.log(E[cph] * f[2 * npair:] / cEm)
        mu_c, sc = robust_sigma(lc)
        rc = lc - mu_c; uc = rc / (tukey_c * sc); Wc = np.where(np.abs(uc) < 1, (1 - uc ** 2) ** 2, 0.0)
        # design matrix: rows 0..npair-1 pairs, then Compton rows, then prior rows; columns d_lo (0..NBLK-1), d_hi
        rw = np.where(row < 2 * npair, np.sqrt(Wp[np.where(row < 2 * npair, prow, 0)]) / sp[np.where(row < 2 * npair, prow, 0)],
                      np.sqrt(Wc[np.where(row >= 2 * npair, row - 2 * npair, 0)]) / sc)
        # derivative of ln s_b(E) w.r.t. d_lo / d_hi (jlo, jhi fixed); only the values are new each round
        v = base * half * rw
        vals_ = np.r_[v * jlo, v * jhi, -np.ones(npri) / prior_sig, np.ones(npri) / prior_sig]
        A.data[:] = np.bincount(slot, weights=vals_, minlength=nuniq)
        AT.data[tpos] = A.data
        Aop = LinearOperator(A.shape, matvec=lambda x: A @ x, rmatvec=lambda y: AT @ y, dtype=float)
        b = -np.r_[rp * np.sqrt(Wp) / sp, rc * np.sqrt(Wc) / sc, (d_hi[pb] - d_lo[pb]) / prior_sig]
        t_build = time.time() - t0
        sol = lsqr(Aop, b, damp=damp, iter_lim=400, atol=1e-8, btol=1e-8)
        t_solve = time.time() - t0 - t_build
        dd = sol[0]; step_lo = np.where(lo_ok, dd[:NBLK], 0.0); step_hi = np.where(hi_ok, dd[NBLK:], 0.0)
        d_lo += step_lo; d_hi += step_hi
        # one shift per detector for both points (the median of the low point over the pi0 entries): the Compton
        # residuals are centred, so only the prior ties the high point's level to the low one; separate shifts fight it
        shift = np.zeros(NBLK)
        for sl in (slice(0, NB1), slice(NB1, NBLK)):
            e_ = eb[(eb >= sl.start) & (eb < sl.stop)]; e_ = e_[lo_ok[e_]]
            if len(e_):
                shift[sl] = float(np.median(d_lo[e_]))
        d_lo = np.where(free, d_lo - shift, d_lo); d_hi = np.where(free, d_hi - shift, d_hi)
        move = float(max(np.max(np.abs(step_lo - np.where(lo_ok, shift, 0)), initial=0), np.max(np.abs(step_hi - np.where(hi_ok, shift, 0)), initial=0)))
        rl = {"round": r, "seconds": round(time.time() - t0, 2), "seconds_build": round(t_build, 2), "seconds_solve": round(t_solve, 2),
              "nnz": int(A.nnz), "lsqr_iterations": int(sol[2]), "pi0_sigma_by_class": [round(float(x), 5) for x in
              (np.median(sp[cls == 0]) if (cls == 0).any() else np.nan, np.median(sp[cls == 1]) if (cls == 1).any() else np.nan, np.median(sp[cls == 2]) if (cls == 2).any() else np.nan)],
              "compton_sigma": round(float(sc), 5), "compton_median": round(float(np.exp(mu_c)), 5), "largest_move": round(move, 6),
              "median_move": round(float(np.median(np.abs(np.r_[step_lo[lo_ok], step_hi[hi_ok]]))), 7) if free.any() else 0.0}
        info["rounds"].append(rl); log(rl)
        if move < tol:
            break
    info["seconds_total"] = round(time.time() - t0all, 1); info["converged"] = bool(move < tol)
    # the residuals are centred, so the fit leaves a common hi/lo slope per detector that only the prior holds (review of
    # finding 3: crystals +3.6 to +4.0%, glass -8%); report it and remove it, so the table carries the block
    # pattern only (the convention of the two-point median table; each method's energy curve keeps the energy scale)
    info["median_ln_hi_over_lo_before_anchor"] = {}
    for nm_, sl in (("crystals", slice(0, NB1)), ("glass", slice(NB1, NBLK))):
        bb = np.flatnonzero(both[sl]) + sl.start
        g = float(np.median(d_hi[bb] - d_lo[bb])) if len(bb) else 0.0
        info["median_ln_hi_over_lo_before_anchor"][nm_] = round(g, 5)
        if anchor_hi and len(bb):
            d_hi[sl] = np.where(hi_ok[sl], d_hi[sl] - g, d_hi[sl])
    info["anchored_hi"] = bool(anchor_hi)
    dl = np.where(lo_ok, d_lo, np.where(hi_ok, d_hi, 0.0)); dh = np.where(hi_ok, d_hi, dl)
    T = F.Table(s_lo=np.exp(dl), s_hi=np.exp(dh), E_lo=np.full(NBLK, E_lo), E_hi=np.full(NBLK, E_hi), has_lo=lo_ok | hi_ok, has_hi=both)
    return T, info


def cmd_scan(a):
    """Tasks scan-joint, scan-table, period (one yaml each, written as each part ends):
      scan-joint  early period, same halves as the joint task: joint fit with damp, Tukey cut, entry threshold and rounds
                  varied one at a time around the chosen (20, 3, 200, 5); strength scan s^alpha of the joint and median
                  scales; paired bootstrap of the held-out runs for uncorrected, joint and median
      scan-table  early period: the block recalibration's two-point table (1060 fit_tables, gamma p and pi0 points) fitted on
                  the fit half only and measured on the held-out half, thresholds varied; strength scan; bootstrap
      period      both periods: the two-point table fitted on the fit halves of both periods together (as the one table of
                  ) and on each period's fit half alone, each measured on each period's held-out half
      reverse     early period with the halves swapped (fit on the even positions, measure on the odd): joint and median
      v2          joint v1, joint v2 (unfitted held at 1, sigma per pair class, one outer re-selection) and median on one
                  split (--seed), timed in one process, paired bootstrap"""
    files = sorted(a.extract.glob("[0-9]*.npz"), key=lambda p: int(p.stem))
    runs = [int(p.stem) for p in files]
    blind_guard.refuse(runs)
    assert not set(runs) & set(F.COMPARISON), "a comparison run among the extracts"
    early = [f for f in files if int(f.stem) < GAIN_CHANGE]; late = [f for f in files if int(f.stem) >= GAIN_CHANGE]
    out = a.out; out.mkdir(parents=True, exist_ok=True)
    global GUARD
    GUARD = a.guard
    for m_ in a.mask or []:
        d_, r_, c_ = (int(x) for x in m_.split(":"))
        MASK[F.block_id(d_, r_, c_)] = True
    t0 = time.time()
    res = {"task": a.task, "written": None, "table fit": {"guard_inside": a.guard, "masked": a.mask or []}}
    path = out / (f"fastcal-{a.task}-seed{a.seed}.yaml" if a.task in ("v2", "f7", "joint2", "ranges") else f"fastcal-{a.task}.yaml")

    def save():
        res["written"] = F.utc_now(); res["seconds_wall"] = round(time.time() - t0, 1)
        path.write_text(yaml.safe_dump(res, sort_keys=False, width=200))

    def lg(x):
        print(f"[{round(time.time() - t0)} s] {x}", flush=True)
    if a.task in ("scan-joint", "scan-table"):
        fit_f, test_f = early[0::2], early[1::2]
        res["fit_runs"] = [int(f.stem) for f in fit_f]; res["test_runs"] = [int(f.stem) for f in test_f]
        fit_parts = read_once(fit_f); test_parts = read_once(test_f)
        Df = concat(fit_parts); Dt = concat(test_parts)
        res["held-out uncorrected"] = flat(measures(Dt, np.ones(NBLK))); save()
    if a.task == "scan-joint":
        P = pair_set(Df)
        chosen = dict(damp=20.0, tukey_c=3.0, min_entries=200, rounds=5)
        grid = [dict(chosen)]
        for k, vals in (("damp", [5.0, 80.0]), ("tukey_c", [2.0, 5.0]), ("min_entries", [50, 100, 400]), ("rounds", [10])):
            for v in vals:
                g = dict(chosen); g[k] = v; grid.append(g)
        rows = []; sj = None
        for g in grid:
            s_, e_, m_, inf = joint_fit(Df, P, rounds=g["rounds"], damp=g["damp"], tukey_c=g["tukey_c"], min_entries=g["min_entries"], log=lambda r: None)
            if g == chosen:
                sj = s_
            rows.append({"settings": g, "chosen": g == chosen, "seconds": inf["seconds_total"], "fitted_blocks": inf["fitted_blocks"],
                         "last_move": inf["rounds"][-1]["largest_fitted_move"], "held_out": flat(measures(Dt, s_))})
            lg(rows[-1]); res["joint settings scan"] = rows; save()
        sm = np.load(a.prior / "fastcal-median-median.npz")["s"]
        res["median scales"] = f"{a.prior.name}/fastcal-median-median.npz (task median of 16677610, same halves)"
        alphas = [0.0, 0.5, 0.75, 1.0, 1.25, 1.5]
        res["strength scan (held-out)"] = {name: [{"alpha": al, **flat(measures(Dt, strength(sv, al)))} for al in alphas]
                                           for name, sv in (("joint", sj), ("median", sm))}
        save()
        res["bootstrap over held-out runs"] = bootstrap(test_parts, {"uncorrected": np.ones(NBLK), "joint": sj, "median": sm}, a.boot, log=lg)
        save()
    elif a.task == "scan-table":
        rows = []; Tc = None
        for mc, mp in ((50.0, 200), (25.0, 100), (100.0, 400), (50.0, 100), (50.0, 400)):
            T, inf = table_fit(Df, mc, mp, a.passes)
            if (mc, mp) == (50.0, 200):
                Tc = T
            rows.append({"min_compton_effective": mc, "min_pi0_entries": mp, "chosen": (mc, mp) == (50.0, 200), **inf,
                         "held_out": flat(measures(Dt, T)), "held_out_pi0_point_only": flat(measures(Dt, np.where(T.has_lo, T.s_lo, 1.0)))})
            lg(rows[-1]); res["two-point table thresholds scan"] = rows; save()
        alphas = [0.0, 0.5, 0.75, 1.0, 1.25, 1.5]
        res["strength scan (held-out)"] = {"two-point table": [{"alpha": al, **flat(measures(Dt, strength(Tc, al)))} for al in alphas]}
        save()
        res["bootstrap over held-out runs"] = bootstrap(test_parts, {"uncorrected": np.ones(NBLK), "two-point table": Tc}, a.boot, log=lg)
        save()
    elif a.task == "v2":
        # review: joint v1 against joint v2 (unfitted held at 1, a sigma per pair class, one outer iteration that
        # re-selects the window and band on corrected values) against the median method, on one fit split of the early
        # runs (seed 0: the standard odd/even halves; seed k: a random half), timed in one process, paired bootstrap
        rng = np.random.default_rng(a.seed)
        if a.seed == 0:
            fit_f, test_f = early[0::2], early[1::2]
        else:
            perm = rng.permutation(len(early)); half = len(early) // 2
            fit_f = sorted([early[i] for i in perm[:half]], key=lambda p: int(p.stem)); test_f = sorted([early[i] for i in perm[half:]], key=lambda p: int(p.stem))
        res["seed"] = a.seed; res["fit_runs"] = [int(f.stem) for f in fit_f]; res["test_runs"] = [int(f.stem) for f in test_f]
        res["host"] = __import__("socket").gethostname()
        fit_parts = read_once(fit_f); test_parts = read_once(test_f)
        Df = concat(fit_parts); Dt = concat(test_parts); P = pair_set(Df)
        res["held-out uncorrected"] = flat(measures(Dt, np.ones(NBLK))); save()
        S = {}
        tj = time.time(); s1, _, m1, i1_ = joint_fit(Df, P, log=lambda r: None); tj = time.time() - tj
        S["joint v1"] = s1; res["joint v1"] = {"seconds_wall": round(tj, 1), "seconds_rounds": i1_["seconds_total"], "last_move": i1_["rounds"][-1]["largest_fitted_move"],
                                              "largest_unfitted_move": i1_["rounds"][-1]["largest_unfitted_move"], "held_out": flat(measures(Dt, s1))}
        lg(res["joint v1"]); save()
        tj = time.time()
        s2, _, m2, i2_ = joint_fit(Df, P, rounds=a.rounds, fix_unfitted=True, class_sigma=True, log=lambda r: None)
        f2 = photon_factor(Df, s2, np.arange(len(Df["ph_E"])))[0]
        P2 = pair_set(Df, f2)
        s2b, e2b, m2b, i2b = joint_fit(Df, P2, rounds=a.rounds, fix_unfitted=True, class_sigma=True, log=lambda r: None)
        tj = time.time() - tj
        S["joint v2"] = s2b
        res["joint v2"] = {"seconds_wall": round(tj, 1), "pairs_first": int(len(P["pairs"])), "pairs_reselected": int(len(P2["pairs"])),
                           "rounds_log_last": i2b["rounds"][-1], "fitted_blocks": i2b["fitted_blocks"],
                           "held_out_before_reselection": flat(measures(Dt, s2)), "held_out": flat(measures(Dt, s2b))}
        lg(res["joint v2"]); save()
        np.savez_compressed(out / f"fastcal-v2-seed{a.seed}.npz", s_v1=s1, s_v2=s2b, e_v2=e2b, fitted=m2b)
        if a.seed == 0:
            reps = []
            for _ in range(3):
                t_ = time.time(); joint_fit(Df, P2, rounds=a.rounds, fix_unfitted=True, class_sigma=True, log=lambda r: None); reps.append(round(time.time() - t_, 1))
            res["joint v2 repeats (one fit, seconds)"] = reps; save()
        tm = time.time(); sm, _, mm, im = median_fit(Df, passes=a.passes, log=lambda r: None); tm = time.time() - tm
        S["median"] = sm; res["median"] = {**im, "seconds_wall": round(tm, 1), "held_out": flat(measures(Dt, sm))}
        lg(res["median"]); save()
        np.savez_compressed(out / f"fastcal-v2-seed{a.seed}.npz", s_v1=s1, s_v2=s2b, e_v2=e2b, fitted=m2b, s_median=sm)
        res["bootstrap over held-out runs"] = bootstrap(test_parts, {"uncorrected": np.ones(NBLK), **S}, a.boot, log=lg)
        save()
    elif a.task == "tables2":
        # the period tables for use with the joint fit of both samples (all runs of each period), plugin format
        for name in ("late", "early"):
            fl = {"early": early, "late": late}[name]
            fp = read_once(fl); Dp = concat(fp); Pp = pair_set(Dp)
            frz = freeze_rule(Dp) | MASK
            T, inf = joint2_fit(Dp, Pp, freeze=frz, log=lg, rounds=max(a.rounds, 25))
            rl = sorted(d_["run"] for d_ in fp); del fp, Dp, Pp
            head = [f"/ECAL/blockcorr {name} runs, joint fit of both samples (pi0 pairs and Compton rows), {len(rl)} runs {rl[0]}-{rl[-1]} (1070 scan --task tables2, {F.utc_now()})",
                    "use: E_corr = E x sum_b w_b / s_b(E); s_b(E) = s_lo (E <= E_lo), s_hi (E >= E_hi), linear in ln E between",
                    f"frozen (held at 1): {[int(b) for b in np.flatnonzero(frz)]}; converged {inf['converged']} after {len(inf['rounds'])} rounds"]
            zero = np.zeros(NBLK)
            T.write(out / f"blockcorr-table-joint-{name}.txt", head, zero, zero, zero, zero)
            res.setdefault("tables for use", {})[name] = {"runs": rl, "converged": inf["converged"], "rounds": inf["rounds"][-3:],
                                                          "points": inf["points"], "frozen": len(inf["frozen"])}
            lg(("joint table for use", name, len(inf["rounds"]), inf["converged"])); save()
    elif a.task == "ranges":
        # drift test inside the early gain period (own-design-2.md, 2026-12-11): the early fit runs in run order cut into
        # three consecutive ranges of equal run count; --seed k fits range k with the joint fit of both samples, plugin format
        k = a.seed
        rng = [list(x) for x in np.array_split(np.array(early, dtype=object), 3)][k]
        fp = read_once(rng); Dp = concat(fp); Pp = pair_set(Dp)
        frz = freeze_rule(Dp) | MASK
        T, inf = joint2_fit(Dp, Pp, freeze=frz, log=lg, rounds=max(a.rounds, 25))
        rl = sorted(d_["run"] for d_ in fp); del fp, Dp, Pp
        head = [f"/ECAL/blockcorr early range {k}, joint fit of both samples (pi0 pairs and Compton rows), {len(rl)} runs {rl[0]}-{rl[-1]} (1070 scan --task ranges, {F.utc_now()})",
                "use: E_corr = E x sum_b w_b / s_b(E); s_b(E) = s_lo (E <= E_lo), s_hi (E >= E_hi), linear in ln E between",
                f"frozen (held at 1): {[int(b) for b in np.flatnonzero(frz)]}; converged {inf['converged']} after {len(inf['rounds'])} rounds"]
        zero = np.zeros(NBLK)
        T.write(out / f"blockcorr-table-joint-r{k}.txt", head, zero, zero, zero, zero)
        res["range"] = {"index": k, "runs": rl, "converged": inf["converged"], "rounds": inf["rounds"][-3:], "points": inf["points"], "frozen": len(inf["frozen"]),
                        "median_ln_hi_over_lo_before_anchor": inf.get("median_ln_hi_over_lo_before_anchor"), "anchored_hi": inf.get("anchored_hi")}
        save()
        # the same range with the method in use (two-point median table, 's settings), so the drift answer does not
        # depend on the candidate method (item 5)
        fp = read_once(rng)
        Tm, infm, errs, cnt = table_fit(concat(fp), 50.0, 200, a.passes, full=True); del fp
        headm = [f"/ECAL/blockcorr early range {k}, two-point median table, {len(rl)} runs {rl[0]}-{rl[-1]} (1070 scan --task ranges, {F.utc_now()})",
                 "use: E_corr = E x sum_b w_b / s_b(E); s_b(E) = s_lo (E <= E_lo), s_hi (E >= E_hi), linear in ln E between",
                 f"guard inside the iteration {GUARD}; masked blocks held at 1: {infm['masked']}"]
        Tm.write(out / f"blockcorr-table-median-r{k}.txt", headm, errs["s_lo_err"], cnt["n_lo"], errs["s_hi_err"], cnt["n_hi"])
        res["range median table"] = {k_: v_ for k_, v_ in infm.items() if k_ in ("passes", "converged", "guard_dropped", "masked", "points")}
        lg(("range table", k, rl[0], rl[-1], len(inf["rounds"]), inf["converged"])); save()
    elif a.task == "tables":
        # the tables for use only (each period on all its runs, both together), plugin format; the period task
        # ran out of memory here (16 GB); this task is run with more memory and reads each period alone
        for name in ("late", "early", "both"):
            fl = {"early": early, "late": late, "both": early + late}[name]
            fp = read_once(fl)
            T, inf, errs, cnt = table_fit(concat(fp), 50.0, 200, a.passes, full=True)
            rl = sorted(d_["run"] for d_ in fp); del fp
            head = [f"/ECAL/blockcorr {name} runs, fitted on {len(rl)} runs {rl[0]}-{rl[-1]} (1070 scan --task tables, {F.utc_now()})",
                    "use: E_corr = E x sum_b w_b / s_b(E); s_b(E) = s_lo (E <= E_lo), s_hi (E >= E_hi), linear in ln E between",
                    f"guard inside the iteration {GUARD}; masked blocks held at 1: {inf['masked']}"]
            T.write(out / f"blockcorr-table-{name}.txt", head, errs["s_lo_err"], cnt["n_lo"], errs["s_hi_err"], cnt["n_hi"])
            res.setdefault("tables for use", {})[name] = {"runs": rl, **inf}
            lg(("table for use", name, inf["passes"], len(inf["guard_dropped"]))); save()
    elif a.task == "joint2":
        # step 1: joint fit of both samples against the two-point median table, per gain period, one split
        per = "late" if a.seed >= 10 else "early"; sd = a.seed % 10
        fl = late if per == "late" else early
        rng = np.random.default_rng(sd)
        if sd == 0:
            fit_f, test_f = fl[0::2], fl[1::2]
        else:
            perm = rng.permutation(len(fl)); half = len(fl) // 2
            fit_f = sorted([fl[i] for i in perm[:half]], key=lambda p: int(p.stem)); test_f = sorted([fl[i] for i in perm[half:]], key=lambda p: int(p.stem))
        res["period"] = per; res["seed"] = sd; res["fit_runs"] = [int(f.stem) for f in fit_f]; res["test_runs"] = [int(f.stem) for f in test_f]
        fit_parts = read_once(fit_f); test_parts = read_once(test_f)
        Df = concat(fit_parts); Dt = concat(test_parts); P = pair_set(Df)
        frz = freeze_rule(Df) | MASK
        res["frozen by rule"] = [dict(zip(("detector", "row", "col"), (int(x) for x in F.block_drc(b)))) for b in np.flatnonzero(frz)]
        res["held-out uncorrected"] = flat(measures(Dt, np.ones(NBLK))); res["held-out uncorrected by energy"] = gp_by_energy(Dt, np.ones(NBLK)); save()
        S = {}
        if a.profile:
            import cProfile, io, pstats
            pr = cProfile.Profile(); pr.enable()
            Tj, ij = joint2_fit(Df, P, freeze=frz, log=lg, rounds=a.rounds)
            pr.disable(); buf = io.StringIO(); pstats.Stats(pr, stream=buf).sort_stats("cumulative").print_stats(30)
            (out / f"profile-joint2-seed{a.seed}.txt").write_text(buf.getvalue()); print(buf.getvalue()[:4000], flush=True)
            res["profile"] = f"profile-joint2-seed{a.seed}.txt"; save()
            print("FASTCAL DONE joint2 (profile only)", flush=True)
            return
        Tj, ij = joint2_fit(Df, P, freeze=frz, log=lg, rounds=max(a.rounds, 15))
        S["joint both samples"] = Tj
        res["joint both samples"] = {**{k: ij[k] for k in ("seconds_total", "converged", "points", "pairs", "compton_rows_in_time")},
                                     "rounds": ij["rounds"], "held_out": flat(measures(Dt, Tj)), "by energy": gp_by_energy_table(Dt, Tj)}
        save()
        keep = MASK.copy(); MASK[:] = frz
        Tt, it = table_fit(Df, 50.0, 200, a.passes)
        MASK[:] = keep
        S["two-point median table"] = Tt
        res["two-point median table"] = {**it, "held_out": flat(measures(Dt, Tt)), "by energy": gp_by_energy_table(Dt, Tt)}
        save()
        np.savez_compressed(out / f"fastcal-joint2-{per}-seed{sd}.npz", **{f"{n}_{c}": getattr(T_, c) for n, T_ in (("joint", Tj), ("table", Tt))
                                                                            for c in ("s_lo", "s_hi", "E_lo", "E_hi", "has_lo", "has_hi")}, frozen=frz)
        res["bootstrap over held-out runs"] = bootstrap(test_parts, {"uncorrected": np.ones(NBLK), **S}, a.boot, log=lg)
        save()
    elif a.task == "f7":
        # overseer 21:47Z / review F7: is the joint fit's gamma p gain a better estimator or a different energy point?
        # joint v2 against joint v2 with only the 1-3 GeV photons' blocks free (the median method's photons), against the
        # median method, on one split; gamma p by expected-energy bin and pi0 spread
        rng = np.random.default_rng(a.seed)
        if a.seed == 0:
            fit_f, test_f = early[0::2], early[1::2]
        else:
            perm = rng.permutation(len(early)); half = len(early) // 2
            fit_f = sorted([early[i] for i in perm[:half]], key=lambda p: int(p.stem)); test_f = sorted([early[i] for i in perm[half:]], key=lambda p: int(p.stem))
        res["seed"] = a.seed; res["fit_runs"] = [int(f.stem) for f in fit_f]; res["test_runs"] = [int(f.stem) for f in test_f]
        fit_parts = read_once(fit_f); test_parts = read_once(test_f)
        Df = concat(fit_parts); Dt = concat(test_parts); P = pair_set(Df)
        res["held-out uncorrected"] = flat(measures(Dt, np.ones(NBLK))); res["held-out uncorrected by energy"] = gp_by_energy(Dt, np.ones(NBLK)); save()
        S = {}
        for name, kw in (("joint v2", {}), ("joint v2, band photons only", {"band_only": True})):
            s_, _, _, inf = joint_fit(Df, P, fix_unfitted=True, class_sigma=True, log=lambda r: None, **kw)
            f_ = photon_factor(Df, s_, np.arange(len(Df["ph_E"])))[0]
            s_, _, _, inf = joint_fit(Df, pair_set(Df, f_), fix_unfitted=True, class_sigma=True, log=lambda r: None, **kw)
            S[name] = s_
            res[name] = {"last_move": inf["rounds"][-1]["largest_fitted_move"], "held_out": flat(measures(Dt, s_)), "by energy": gp_by_energy(Dt, s_)}
            lg((name, res[name]["held_out"])); save()
        prior = a.prior / "fastcal-median-median.npz"
        if a.seed == 0 and prior.exists():
            sm = np.load(prior)["s"]; res["median"] = {"source": "16677610 task median (same halves)"}
        else:
            sm, _, _, im = median_fit(Df, passes=a.passes, log=lambda r: None); res["median"] = {k: im[k] for k in ("passes", "converged")}
        S["median"] = sm
        res["median"].update({"held_out": flat(measures(Dt, sm)), "by energy": gp_by_energy(Dt, sm)}); save()
        np.savez_compressed(out / f"fastcal-f7-seed{a.seed}.npz", **{k.replace(" ", "_").replace(",", ""): v for k, v in S.items()})
        res["bootstrap over held-out runs"] = bootstrap(test_parts, {"uncorrected": np.ones(NBLK), **S}, a.boot, log=lg)
        save()
    elif a.task == "reverse":
        # Codex's check: the early halves swapped (fit on the 37 even-position runs, measure on the 38 odd), both methods
        fit_f, test_f = early[1::2], early[0::2]
        res["fit_runs"] = [int(f.stem) for f in fit_f]; res["test_runs"] = [int(f.stem) for f in test_f]
        fit_parts = read_once(fit_f); test_parts = read_once(test_f)
        Df = concat(fit_parts); Dt = concat(test_parts); P = pair_set(Df)
        res["held-out uncorrected"] = flat(measures(Dt, np.ones(NBLK))); save()
        sj, _, _, ij = joint_fit(Df, P, log=lambda r: None); res["joint"] = {"seconds": ij["seconds_total"], "fitted_blocks": ij["fitted_blocks"],
                                                                          "last_move": ij["rounds"][-1]["largest_fitted_move"], "held_out": flat(measures(Dt, sj))}
        lg(res["joint"]); save()
        sm, _, _, im = median_fit(Df, passes=a.passes, log=lambda r: None); res["median"] = {**im, "held_out": flat(measures(Dt, sm))}
        lg(res["median"]); save()
        res["bootstrap over held-out runs"] = bootstrap(test_parts, {"uncorrected": np.ones(NBLK), "joint": sj, "median": sm}, a.boot, log=lg)
        save()
    elif a.task == "period":
        halves = {"early": (early[0::2], early[1::2]), "late": (late[0::2], late[1::2])}
        res["runs"] = {k: {"fit": [int(f.stem) for f in v[0]], "test": [int(f.stem) for f in v[1]]} for k, v in halves.items()}
        parts = {k: (read_once(v[0]), read_once(v[1])) for k, v in halves.items()}
        Dtest = {k: concat(parts[k][1]) for k in parts}
        res["held-out uncorrected"] = {k: flat(measures(Dtest[k], np.ones(NBLK))) for k in parts}; save()
        tables = {}
        for name, fp in (("late only", parts["late"][0]), ("early only", parts["early"][0]), ("both periods", parts["early"][0] + parts["late"][0])):
            T, inf = table_fit(concat(fp), 50.0, 200, a.passes)
            tables[name] = T
            res.setdefault("tables", {})[name] = inf
            res.setdefault("held-out", {})[name] = {k: flat(measures(Dtest[k], T)) for k in parts}
            lg((name, res["held-out"][name])); save()
        crys = np.zeros(NBLK, bool); crys[:NB1] = True
        cmpo = {}
        for x, y in (("late only", "early only"), ("late only", "both periods"), ("early only", "both periods")):
            Tx, Ty = tables[x], tables[y]
            for pt in ("lo", "hi"):
                hx, hy = getattr(Tx, f"has_{pt}"), getattr(Ty, f"has_{pt}")
                cmpo[f"{x} vs {y}, {pt} point"] = {"crystals": compare(getattr(Tx, f"s_{pt}"), getattr(Ty, f"s_{pt}"), hx, hy, crys),
                                                   "glass": compare(getattr(Tx, f"s_{pt}"), getattr(Ty, f"s_{pt}"), hx, hy, ~crys)}
        res["table comparison"] = cmpo; save()
        np.savez_compressed(out / "fastcal-period-tables.npz", **{f"{n.replace(' ', '_')}_{c}": getattr(T, c) for n, T in tables.items()
                                                                     for c in ("s_lo", "s_hi", "E_lo", "E_hi", "has_lo", "has_hi")})
        # the tables for use: each period on all its runs, and both periods together, written in the plugin's format
        for name, fp in (("early", parts["early"][0] + parts["early"][1]), ("late", parts["late"][0] + parts["late"][1]),
                         ("both", parts["early"][0] + parts["early"][1] + parts["late"][0] + parts["late"][1])):
            T, inf, errs, cnt = table_fit(concat(fp), 50.0, 200, a.passes, full=True)
            rl = sorted(d_["run"] for d_ in fp)
            head = [f"/ECAL/blockcorr {name} runs, fitted on {len(rl)} runs {rl[0]}-{rl[-1]} (1070 scan --task period, {F.utc_now()})",
                    "use: E_corr = E x sum_b w_b / s_b(E); s_b(E) = s_lo (E <= E_lo), s_hi (E >= E_hi), linear in ln E between",
                    f"guard inside the iteration {GUARD}; masked blocks held at 1: {inf['masked']}"]
            T.write(out / f"blockcorr-table-{name}.txt", head, errs["s_lo_err"], cnt["n_lo"], errs["s_hi_err"], cnt["n_hi"])
            res.setdefault("tables for use", {})[name] = {"runs": rl, **inf}
            lg(("table for use", name, inf["passes"], len(inf["guard_dropped"]))); save()
        res["bootstrap over late held-out runs"] = bootstrap(parts["late"][1], {"uncorrected": np.ones(NBLK), "late only": tables["late only"],
                                                                                "both periods": tables["both periods"]}, a.boot, log=lg)
        save()
    print(f"FASTCAL DONE {a.task}", flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    t = sub.add_parser("toy")
    t.add_argument("--seed", type=int, default=1); t.add_argument("--sig", type=float, default=0.033); t.add_argument("--share", type=float, default=0.67)
    t.add_argument("--pairs", type=int, default=1_500_000); t.add_argument("--res", type=float, default=0.045); t.add_argument("--bkg", type=float, default=0.15)
    t.add_argument("--rounds", type=int, default=5); t.add_argument("--out", type=Path); t.set_defaults(func=cmd_toy)
    r = sub.add_parser("run")
    r.add_argument("--extract", type=Path, required=True); r.add_argument("--out", type=Path, required=True)
    r.add_argument("--rounds", type=int, default=5); r.add_argument("--damp", type=float, default=20.0)
    r.add_argument("--min-entries", type=int, default=200); r.add_argument("--passes", type=int, default=10)
    r.add_argument("--curve", type=int, nargs="*", default=[5, 10, 20])
    r.add_argument("--task", required=True, choices=["joint", "median", "curve", "late"])
    r.set_defaults(func=cmd_run)
    c = sub.add_parser("scan")
    c.add_argument("--extract", type=Path, required=True); c.add_argument("--out", type=Path, required=True)
    c.add_argument("--prior", type=Path, help="folder of the 16677610 outputs (median scales)")
    c.add_argument("--passes", type=int, default=10); c.add_argument("--boot", type=int, default=30)
    c.add_argument("--guard", type=float, default=None, help="two-point table fits: in-loop guard on |s_hi/s_lo - 1|")
    c.add_argument("--mask", nargs="*", help="blocks held at 1 in the two-point table fits, det:row:col")
    c.add_argument("--task", required=True, choices=["scan-joint", "scan-table", "period", "reverse", "v2", "f7", "tables", "joint2", "tables2", "ranges"])
    c.add_argument("--seed", type=int, default=0, help="v2: 0 the standard halves, k a random half of the early runs")
    c.add_argument("--rounds", type=int, default=5)
    c.add_argument("--profile", action="store_true", help="joint2: profile the fit for --rounds rounds and stop")
    c.set_defaults(func=cmd_scan)
    a = ap.parse_args()
    a.func(a)


if __name__ == "__main__":
    main()
