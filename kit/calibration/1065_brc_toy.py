#!/usr/bin/env python
"""Phase 13 step 0: a toy of the block recalibration, no data. Block gains g_b(E) (high-energy scatter
--sig-hi, an energy-dependent piece --sig-dep between 1.8 and 9.5 GeV, regional and random parts) are put into showers
that share their energy over a 3 x 3 block footprint (largest block --share), then 1060's fit_tables and the table's
factor are run on them exactly as on data. Checks: the fitted s_hi and s_lo against the injected gains (normalised as
the fit normalises), and the Compton and pi0 block scatters and widths before and after the correction.

  python 1065_brc_toy.py [--seed 1] [--out <yaml>]
"""
import argparse
import importlib.util
import sys
from pathlib import Path

import numpy as np
import yaml

HERE = Path(__file__).resolve().parent
import sys as _sys; _sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from kitpaths import kit_file  # noqa: E402  the kit's scripts sit in several folders; kit_file finds a sibling by name


def load_script(name, file):
    spec = importlib.util.spec_from_file_location(name, kit_file(file))
    mod = importlib.util.module_from_spec(spec); sys.modules[name] = mod; spec.loader.exec_module(mod)
    return mod


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--sig-hi", type=float, default=0.021)
    ap.add_argument("--sig-dep", type=float, default=0.010)
    ap.add_argument("--share", type=float, default=0.75)
    ap.add_argument("--compton-per-block", type=int, default=150)
    ap.add_argument("--pairs", type=int, default=1_200_000)
    ap.add_argument("--out", type=Path)
    a = ap.parse_args()
    F = load_script("brcfit", "1060_brc_fit.py")
    rng = np.random.default_rng(a.seed)
    NB1, NBLK = F.NB1, F.NBLK
    # crystal blocks only carry gains here (the glass keeps 1, as a check that it stays near 1)
    rows, cols = np.divmod(np.arange(NB1), 40)
    region = 0.012 * np.sin(rows / 7.0) * np.cos(cols / 9.0)            # a coherent pattern on the face
    g_hi = np.ones(NBLK); g_lo = np.ones(NBLK)
    g_hi[:NB1] = 1 + region + rng.normal(0, np.sqrt(max(a.sig_hi ** 2 - np.var(region), 0)), NB1)
    g_lo[:NB1] = g_hi[:NB1] + rng.normal(0, a.sig_dep, NB1)

    def gain(b, E):
        t = np.clip((np.log(E) - np.log(1.8)) / (np.log(9.5) - np.log(1.8)), 0, 1)
        return g_lo[b] + t * (g_hi[b] - g_lo[b])

    def footprint(c):
        """3 x 3 links around crystal block c: largest share a.share, the rest over the existing neighbours."""
        r, q = np.divmod(c, 40)
        offs = [(dr, dc) for dr in (-1, 0, 1) for dc in (-1, 0, 1) if (dr, dc) != (0, 0)]
        nb = []
        for dr, dc in offs:
            rr, cc = r + dr, q + dc
            ok = (rr >= 0) & (rr < 40) & (cc >= 0) & (cc < 40)
            nb.append(np.where(ok, rr * 40 + cc, -1))
        nb = np.stack(nb, 1)
        wn = np.where(nb >= 0, rng.uniform(0.5, 1.5, nb.shape), 0.0)
        wn = wn / wn.sum(1, keepdims=True) * (1 - a.share)
        blk = np.concatenate([c[:, None], nb], 1); w = np.concatenate([np.full((len(c), 1), a.share), wn], 1)
        return blk, w

    def photons(c, Etrue, res):
        blk, w = footprint(c)
        g = np.where(blk >= 0, gain(np.maximum(blk, 0), np.repeat(Etrue[:, None], blk.shape[1], 1)), 0.0)
        Emeas = Etrue * (g * w).sum(1) * rng.normal(1, res, len(c))
        keep = blk >= 0
        nl = keep.sum(1)
        return Emeas, blk[keep].astype(np.int32), w[keep].astype(np.float32), nl
    # Compton rows: 8-11 GeV, 2.3% unexplained resolution, label 0.15%
    nC = NB1 * a.compton_per_block
    cC = rng.integers(0, NB1, nC); EtC = rng.uniform(8, 11.5, nC)
    EmC, bC, wC, nlC = photons(cC, EtC, 0.023)
    Emiss = EtC * rng.normal(1, 0.0015, nC)
    # pi0 pairs: photon energies 0.5-5 GeV, partner anywhere, 3% mass resolution per pair
    nP = a.pairs
    c1 = rng.integers(0, NB1, nP); c2 = rng.integers(0, NB1, nP)
    E1 = rng.uniform(0.5, 5.0, nP); E2 = rng.uniform(0.5, 5.0, nP)
    Em1, b1, w1, nl1 = photons(c1, E1, 0.0)
    Em2, b2, w2, nl2 = photons(c2, E2, 0.0)
    m0 = 134.977 * np.sqrt(Em1 / E1 * Em2 / E2) * rng.normal(1, 0.03, nP)
    # extract layout (photon table: Compton, pi0 first photons, pi0 second photons)
    D = {"ph_E": np.r_[EmC, Em1, Em2].astype(np.float32), "ph_det": np.ones(nC + 2 * nP, np.int8),
         "ph_nlink": np.r_[nlC, nl1, nl2].astype(np.int32), "lk_blk": np.r_[bC, b1, b2], "lk_w": np.r_[wC, w1, w2],
         "c_ph": np.arange(nC), "c_w": np.ones(nC, np.float32), "c_Emiss": Emiss.astype(np.float32), "c_region": np.full(nC, 2, np.int8),
         "p_i1": nC + np.arange(nP), "p_i2": nC + nP + np.arange(nP), "p_m0": m0.astype(np.float32)}
    D["ph_off"] = np.r_[0, np.cumsum(D["ph_nlink"])].astype(np.int64)
    D["ph_lb"], D["ph_lshare"] = F.largest_block(D["ph_off"], D["lk_blk"], D["lk_w"])
    T, errs, cnt, info = F.fit_tables(D, 50, 200, 5e-4, 10, log=lambda r: print(r))
    # compare with the injected gains, each normalised to its median over the crystal blocks
    m = T.has_hi[:NB1] & T.has_lo[:NB1]
    gh = g_hi[:NB1] / np.median(g_hi[:NB1]); gl = g_lo[:NB1] / np.median(g_lo[:NB1])
    res = {"settings": vars(a) | {"out": str(a.out)}, "converged": info["converged"], "passes": len(info["passes"]) - 1,
           "injected_scatter_hi": float(np.std(gh)), "injected_scatter_lo": float(np.std(gl)),
           "fitted_vs_injected_hi": {"pearson": float(np.corrcoef(T.s_hi[:NB1][m], gh[m])[0, 1]), "rms_difference": float(np.std(T.s_hi[:NB1][m] - gh[m])),
                                     "mean_stat_error": float(np.mean(errs["s_hi_err"][:NB1][m]))},
           "fitted_vs_injected_lo": {"pearson": float(np.corrcoef(T.s_lo[:NB1][m], gl[m])[0, 1]), "rms_difference": float(np.std(T.s_lo[:NB1][m] - gl[m])),
                                     "mean_stat_error": float(np.mean(errs["s_lo_err"][:NB1][m]))},
           "glass_points": int(T.has_hi[NB1:].sum() + T.has_lo[NB1:].sum()),
           "iteration": info["passes"]}
    # apply to fresh photons (independent sample): Compton width before / after, at 9.5 GeV and at 1.8 GeV
    for Etest in (1.8, 4.0, 9.5):
        n = NB1 * 60
        c = rng.integers(0, NB1, n); Et = np.full(n, Etest)
        Em, bb, ww, nl = photons(c, Et, 0.0)
        off = np.r_[0, np.cumsum(nl)]
        fct = T.factor(Em, off, bb, ww)
        rb, ra = Em / Et, Em * fct / Et
        res[f"fresh_photons_{Etest}GeV"] = {"spread_before": float(np.std(rb / np.median(rb))), "spread_after": float(np.std(ra / np.median(ra))),
                                            "median_before": float(np.median(rb)), "median_after": float(np.median(ra))}
    txt = yaml.safe_dump(res, sort_keys=False, width=160)
    print(txt)
    if a.out:
        a.out.write_text(txt)


if __name__ == "__main__":
    main()
