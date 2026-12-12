"""Phase 13 wave A (ecal-phase13.md; design.md): the real-label term of the fine-tuning
trainers 311, 345, 362 and 365 (386 runs 365's main). Option --real-term, default off: without it a trainer runs as before
and refuses real files.

Real files (1082_p13_real_files.py) hold overlays of one or two real photons of gamma p -> gamma p. What is known per photon:
its label (E_miss from the tagged beam and the recoil proton; direction of the missing momentum from the proton vertex), the
label errors, the accidental weight (+1 in time, -1/6 out of time), its centre block (its own largest hit), and which part
of each hit's energy came from its source event (hit_own0: the share of the photon of slot 0). Nothing is known about how a
hit's energy splits between the photon and the background of its own event, so the real hits carry no share target: they
are written with the mixed-file convention at o = 1 (hit_other = 1, or the OTHER column = 1 in the block form), which the
trainers' --mask-other turns into weight 0. The only loss on a real event is this term.

The term, per real photon q: the photon as the parent reconstructs it from the network's answer, through the parent's own
frozen energy step, against the label:
  one-detector and peeling networks  taken energies e_i = E_i A_i,c (c = the photon's centre hit; peeling: the energy the
      step anchored on the photon takes), assembled and passed through the parent's frozen shower head (344 ShowerHead, the
      head 853 uses for that network) as 347 does: E = S exp(o0), (x, y) = log-weighted centroid + (o1, o2), at the plane
      z = taken-energy mean of the hits' face z; the head's own widths exp(o3..o5) are the model errors.
  block form (old-xj4)  e_i = E_i A_i,col(i) over the hits of the centre's detector within 3 cells (the centre cell's
      column of each hit); E = S x scale(ln S) of the parent's calibration table (211 format, the one 853 uses), position
      the log-weighted centroid (W0 = 4) at the depth z = face + a + b ln S (312); the table's sigma_E_rel and sigma_x_cm
      at ln S are the model errors.
  chi2_q = 1/2 [ (ln E - ln E_miss)^2 / (s_E^2 + s_Elab^2) + sum over x, y (p - p_lab)^2 / (s_x^2 + s_lab^2) ]
with p_lab the point where the missing-momentum line from the proton vertex crosses the plane z, s_lab = the direction error
(mrad) x the path length, and the model errors detached (the network cannot lower the term by making the head unsure).
The batch term = --real-weight x sum_q w_q min(chi2_q, --real-cap) / (number of real photons of the batch): the accidental
weights enter as weights, the normalisation is a count (a sum of weights with -1/6 entries can be near 0). The cap (
default 25) acts per photon before the weights, so the sideband subtraction stays unbiased (it holds for any per-row function)
and out-of-time tails do not drive the gradient. Energy level: ln E - ln E_miss - offset, the offset a constant per
detector of the photon's centre (--real-offset-ecal for the crystals, --real-offset-fcal for the glass): the start copy's
weighted median on the real validation runs (1086), so the term rewards shape and resolution, not the level.
"""
import importlib.util
import math
from pathlib import Path

import numpy as np
import torch

HERE = Path(__file__).resolve().parent
import sys as _sys; _sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from kitpaths import kit_file  # noqa: E402  the kit's scripts sit in several folders; kit_file finds a sibling by name


def _load(name, file):
    spec = importlib.util.spec_from_file_location(name, kit_file(file))
    module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    return module


od = _load("onedet_real_term", "344_onedet_net.py")   # ShowerHead, MAX_SHOWER_HITS, HEAD_MIN_PART, LOG_WEIGHT_W0
LOG_W0_BLOCK = 4.0                                    # 310 LOG_WEIGHT_W0
FACE_Z_BLOCK = {1: 637.54, 2: 625.25}                 # 312 FACE_Z
DEPTH_BLOCK = {1: (4.0, 0.9), 2: (12.0, 3.0)}         # 312 DEPTH: z = face + a + b ln S
HALF = 3
MAX_OTHER_DET = 0.03   # block form: a photon with more of its window energy in the other detector is left out (the block
                       # form's crystal-glass join, 310 "+out+xjoin", is not followed here)


def add_args(p):
    p.add_argument("--real-term", action="store_true", help="Phase 13: train on real files (1082) with the real-label term (1083); default off = the trainer of before, real files refused")
    p.add_argument("--real-weight", type=float, default=1.0, help="weight of the real-label term (with --real-term)")
    p.add_argument("--real-head", type=Path, default=None, help="one-detector and peeling: the parent's shower head (head.pt), frozen")
    p.add_argument("--real-calib", type=Path, default=None, help="block form: the parent's calibration table (211 yaml), frozen")
    p.add_argument("--real-cap", type=float, default=25.0, help="per-photon chi2 cap of the real term, before the accidental weights")
    p.add_argument("--real-offset-ecal", type=float, default=0.0, help="constant subtracted from ln(E/E_miss) of photons centred in the crystals (1086)")
    p.add_argument("--real-offset-fcal", type=float, default=0.0, help="the same for photons centred in the glass")
    p.add_argument("--real-chosen", default="sum", choices=["sum", "sim"],
                   help="the validation quantity of the best copy and the plateau stop: sum = the parent's quantity + --real-weight x the real term (what the training minimises); sim = the parent's quantity alone (the real term only logged)")


CAP = 25.0
OFFSET = {1: 0.0, 2: 0.0}


def configure(a):
    """The trainer's --real-cap and --real-offset-* (module settings of the term); returns the line for the log."""
    global CAP
    CAP = float(a.real_cap); OFFSET[1] = float(a.real_offset_ecal); OFFSET[2] = float(a.real_offset_fcal)
    return f"real-term settings: cap {CAP:g}, ln E offsets crystals {OFFSET[1]:+.5f} glass {OFFSET[2]:+.5f}"


def is_real(data):
    return bool(np.asarray(data.get("real", False)))


def split_files(files, on):
    """(simulation files, real files); real files without --real-term stop the trainer."""
    real = [(d, p) for d, p in files if is_real(d)]
    if real and not on:
        raise SystemExit(f"{real[0][1]}: a real file (1082) needs --real-term")
    return [(d, p) for d, p in files if not is_real(d)], real


def load_head(path, device):
    if path is None:
        raise SystemExit("--real-term needs --real-head (the parent's shower head)")
    head = od.ShowerHead().to(device)
    head.load_state_dict(torch.load(path, map_location=device)["model"]); head.eval()
    for q in head.parameters():
        q.requires_grad_(False)
    return head


def load_calib(path, device):
    if path is None:
        raise SystemExit("--real-term needs --real-calib (the parent's calibration table)")
    import yaml
    c = yaml.safe_load(Path(path).read_text())
    out = {}
    for det, kind in ((1, "crystals"), (2, "glass")):
        rows = c[kind]
        out[det] = {k: torch.tensor([float(r[k]) for r in rows], device=device) for k in ("logE", "scale", "sigma_E_rel", "sigma_x_cm")}
    return out


def interp(x, xp, fp):
    """np.interp in torch (clamped at the ends), differentiable in x."""
    i = torch.searchsorted(xp, x.detach().contiguous()).clamp(1, len(xp) - 1)
    x0, x1, f0, f1 = xp[i - 1], xp[i], fp[i - 1], fp[i]
    t = ((x - x0) / (x1 - x0)).clamp(0.0, 1.0)
    return f0 + t * (f1 - f0)


class RealBatch:
    """The real photons of a batch of one real file, padded like the trainers' collate (n_max = the largest event)."""

    def __init__(self, data, event_slices, device):
        n_max = max(max(z - a for a, z in event_slices), 1)
        B = len(event_slices)
        E = np.zeros((B, n_max), np.float32); xy = np.zeros((B, n_max, 2), np.float32); z = np.zeros((B, n_max), np.float32)
        feat = np.zeros((B, n_max, 6), np.float32); own0 = np.zeros((B, n_max), np.float32); key = np.zeros((B, n_max, 3), np.int64)
        pad = np.ones((B, n_max), bool)
        rp_ev = data["rp_event"]
        sel, b_of, centre = [], [], []
        for b, (a, zz) in enumerate(event_slices):
            n = zz - a
            E[b, :n] = data["hit_E"][a:zz]; xy[b, :n] = data["hit_xy"][a:zz]; feat[b, :n] = data["hit_feat"][a:zz]
            own0[b, :n] = data["hit_own0"][a:zz]; key[b, :n] = data["hit_key"][a:zz, :3]; pad[b, :n] = False
            if "hit_z" in data:
                z[b, :n] = data["hit_z"][a:zz]
            ev = int(data["hit_key"][a, 3]) if n else -1
            for q in np.flatnonzero(rp_ev == ev):
                sel.append(q); b_of.append(b); centre.append(int(data["rp_centre"][q]) - a)
        sel = np.array(sel, np.int64)
        t = lambda v, dt=torch.float32: torch.as_tensor(np.asarray(v), dtype=dt, device=device)
        self.E, self.xy, self.z, self.feat, self.own0, self.key, self.pad = t(E), t(xy), t(z), t(feat), t(own0), t(key, torch.long), t(pad, torch.bool)
        self.b, self.c = t(b_of, torch.long).reshape(-1), t(centre, torch.long).reshape(-1)
        self.slot = t(data["rp_slot"][sel], torch.long)
        self.E_lab, self.sig_rel = t(data["rp_E"][sel]), t(data["rp_sig_E_rel"][sel])
        self.u, self.vtx = t(data["rp_u"][sel]).reshape(-1, 3), t(data["rp_vtx"][sel]).reshape(-1, 3)
        self.sig_mrad, self.w, self.det = t(data["rp_sig_dir_mrad"][sel]), t(data["rp_w"][sel]), t(data["rp_det"][sel], torch.long)
        self.P = len(sel)

    def own(self):
        """(P, N) the share of every hit of the photon's event that came from the photon's own source event."""
        o0 = self.own0[self.b]
        return torch.where(self.slot[:, None] == 0, o0, 1.0 - o0) * (~self.pad[self.b])

    def label_point(self, zpl):
        """The missing-momentum line from the proton vertex at the plane z: (x, y) and the label error (cm)."""
        L = (zpl - self.vtx[:, 2]) / self.u[:, 2].clamp(min=1e-3)
        return self.vtx[:, :2] + self.u[:, :2] * L[:, None], self.sig_mrad * 1e-3 * L / self.u[:, 2].clamp(min=1e-3)   # path L, on the plane


def chi2(R, lnE, pos, zpl, sE_model, sx_model):
    """Per photon: 1/2 [(ln E - ln E_lab)^2 / (sE^2 + s_lab^2) + |pos - pos_lab|^2 / (sx^2 + s_lab_pos^2)], model errors detached."""
    p_lab, s_lab = R.label_point(zpl)
    rE = lnE - torch.log(R.E_lab) - torch.where(R.det == 1, OFFSET[1], OFFSET[2])
    s2E = sE_model.detach() ** 2 + R.sig_rel ** 2
    s2x = sx_model.detach() ** 2 + (s_lab ** 2)[:, None]
    return 0.5 * (rE ** 2 / s2E + ((pos - p_lab) ** 2 / s2x).sum(1)), rE, pos - p_lab


def head_photons(R, e, head):
    """e (P, N) taken energies of each photon over its event's hits -> chi2 (P,), valid (P,), ln E residual, position residual.
    Assembly, tokens and head as 344 shower_basics / shower_tokens and 347 run_file, in torch."""
    pad = R.pad[R.b]; xy = R.xy[R.b]; z = R.z[R.b]; feat = R.feat[R.b]
    e = e * (~pad)
    S = e.sum(1).clamp(min=1e-6)
    w = torch.relu(od.LOG_WEIGHT_W0 + torch.log(e.clamp(min=1e-12) / S[:, None])) * (e > 0)
    w = torch.where((w.sum(1) > 0)[:, None], w, e)
    xlog = (w[..., None] * xy).sum(1) / w.sum(1).clamp(min=1e-12)[:, None]
    zpl = (e * z).sum(1) / S
    k = min(od.MAX_SHOWER_HITS, e.shape[1])
    val, idx = e.topk(k, dim=1)
    tpad = (val < od.HEAD_MIN_PART * S[:, None]) | (val <= 0)
    xy_t = torch.gather(xy, 1, idx[..., None].expand(-1, -1, 2)); f_t = torch.gather(feat, 1, idx[..., None].expand(-1, -1, 6))
    tok = torch.cat([(xy_t - xlog[:, None]) / 4.0, torch.log(val.clamp(min=1e-6))[..., None], (val / S[:, None])[..., None], f_t[..., 3:6]], -1)
    ntok = (~tpad).sum(1)
    valid = (ntok > 0) & (S > 1e-3)
    glob = torch.stack([torch.log(S.clamp(min=1e-3)), xlog[:, 0] / 100.0, xlog[:, 1] / 100.0, torch.log(ntok.clamp(min=1).float())], -1)
    tpad = tpad.clone(); tpad[~valid, 0] = False   # an empty shower keeps one token (no NaN in the pooling); valid leaves it out
    out = head(tok * (~tpad)[..., None], tpad, glob)
    sig = torch.exp(out[:, 3:].clamp(-7.0, 3.0))
    c2, rE, rp = chi2(R, torch.log(S) + out[:, 0], xlog + out[:, 1:3], zpl, sig[:, 0], sig[:, 1:3])
    return c2, valid, rE, rp


def onedet_taken(R, log_shares):
    """One-detector answer (B, N, N + 1): the energy each hit gives to the photon's centre hit."""
    A = log_shares[R.b, :, R.c].exp()                       # (P, N): share of every hit of the event to the centre
    return R.E[R.b] * A


def block_photons(R, log_shares, calib):
    """Block-form answer (B, N, 51 or 52): chi2 per photon through the calibration table, and the photons kept."""
    key = R.key[R.b]                                        # (P, N, 3) det, row, col
    cen = R.key[R.b, R.c]                                   # (P, 3)
    dr = cen[:, 1:2] - key[..., 1]; dc = cen[:, 2:3] - key[..., 2]
    inwin = (key[..., 0] == cen[:, :1]) & (dr.abs() <= HALF) & (dc.abs() <= HALF) & (~R.pad[R.b])
    col = ((dr + HALF) * (2 * HALF + 1) + (dc + HALF)).clamp(0, (2 * HALF + 1) ** 2 - 1)
    A = torch.gather(log_shares[R.b], 2, col[..., None]).squeeze(-1).exp()
    e = R.E[R.b] * A * inwin
    own = R.own() * R.E[R.b]
    other_det = (own * (key[..., 0] != cen[:, :1])).sum(1) / own.sum(1).clamp(min=1e-9)
    S = e.sum(1).clamp(min=1e-6)
    lnS = torch.log(S)
    w = torch.relu(LOG_W0_BLOCK + torch.log(e.clamp(min=1e-12) / S[:, None])) * (e > 0)
    w = torch.where((w.sum(1) > 0)[:, None], w, e)
    xy = R.xy[R.b]
    pos = (w[..., None] * xy).sum(1) / w.sum(1).clamp(min=1e-12)[:, None]
    det = cen[:, 0]
    scale, sE, sx, zpl = (torch.zeros_like(S) for _ in range(4))
    for d in (1, 2):
        m = det == d
        if m.any():
            t = calib[d]
            scale = torch.where(m, interp(lnS, t["logE"], t["scale"]), scale)
            sE = torch.where(m, interp(lnS, t["logE"], t["sigma_E_rel"]), sE)
            sx = torch.where(m, interp(lnS, t["logE"], t["sigma_x_cm"]), sx)
            a, b = DEPTH_BLOCK[d]
            zpl = torch.where(m, FACE_Z_BLOCK[d] + a + b * lnS, zpl)
    c2, rE, rp = chi2(R, lnS + torch.log(scale.clamp(min=1e-6)), pos, zpl, sE, sx[:, None].expand(-1, 2))
    valid = (other_det <= MAX_OTHER_DET) & (S > 1e-3)
    return c2, valid, rE, rp


def batch_loss(c2, valid, R, weight):
    """--real-weight x sum_q w_q min(chi2_q, cap) / (photons of the batch): the count normalisation (module text)."""
    n = max(R.P, 1)
    return weight * (torch.where(valid, R.w * c2.clamp(max=CAP), torch.zeros_like(c2))).sum() / n


def peel_taken(R, model, feat, pad, xy):
    """Peeling: each real photon is taken in the state where the photons of its event with a brighter centre hit are gone
    (their known parts of every hit removed: hit_own0); the step's taken energies left x sigmoid(fraction). Returns e (P, N)
    and ok (P,): the step anchored on a hit the photon owns (own >= 0.5)."""
    own = R.own()
    ce = R.E[R.b, R.c]
    same = R.b[:, None] == R.b[None, :]
    brighter = same & ((ce[None, :] > ce[:, None]) | ((ce[None, :] == ce[:, None]) & (R.slot[None, :] < R.slot[:, None])))   # [q, p]: p before q
    rank = brighter.sum(1)
    e_all = torch.zeros_like(own); ok = torch.zeros(R.P, dtype=torch.bool, device=own.device)
    rows = torch.arange(R.P, device=own.device)
    for r in range(int(rank.max()) + 1 if R.P else 0):
        gone = torch.zeros_like(R.E)
        for q in torch.nonzero(rank < r).flatten().tolist():
            gone[R.b[q]] += own[q]
        left = R.E * (1.0 - gone).clamp(0.0, 1.0) * (~R.pad)
        logit, score, anchor = model(feat, pad, xy, left)
        sel = rank == r
        e = left[R.b] * torch.sigmoid(logit[R.b])
        e_all = torch.where(sel[:, None], e, e_all)
        ok = ok | (sel & (own[rows, anchor[R.b]] >= 0.5))
    return e_all, ok


M_EDGES = np.linspace(-0.3, 0.3, 1201)   # ln E residual bins of the weighted medians (0.0005)


def wmedian(x, w):
    """Weighted median as the ruler takes it: a histogram with the weights, negative bins set to 0 (1045 robust)."""
    h = np.clip(np.histogram(np.clip(x, M_EDGES[0], M_EDGES[-1] - 1e-9), M_EDGES, weights=w)[0], 0, None)
    if h.sum() <= 0:
        return float("nan")
    c = 0.5 * (M_EDGES[1:] + M_EDGES[:-1]); cs = np.cumsum(h) / h.sum()
    return float(np.interp(0.5, cs, c))


class Stats:
    """Running sums of the real term for the epoch line: weighted chi2, weighted ln E residual (scale), its spread, photons."""

    def __init__(self):
        self.s = dict(n=0, kept=0, w=0.0, wc2=0.0, wr=0.0, wr2=0.0, wdx2=0.0, capped=0)
        self.r, self.ww, self.d = [], [], []

    def add(self, c2, valid, R, rE, rp):
        with torch.no_grad():
            w = R.w * valid
            self.s["n"] += R.P; self.s["kept"] += int(valid.sum()); self.s["w"] += float(w.sum())
            self.s["capped"] += int((valid & (c2 > CAP)).sum())
            self.r.append(rE[valid].cpu().numpy()); self.ww.append(R.w[valid].cpu().numpy()); self.d.append(R.det[valid].cpu().numpy())
            c2 = c2.clamp(max=CAP)
            self.s["wc2"] += float((w * c2.nan_to_num()).sum()); self.s["wr"] += float((w * rE.nan_to_num()).sum())
            self.s["wr2"] += float((w * rE.nan_to_num() ** 2).sum()); self.s["wdx2"] += float((w * (rp.nan_to_num() ** 2).sum(1)).sum())

    def mean_c2(self):
        """sum w chi2 / photons: the quantity of batch_loss over the whole split (count normalisation)."""
        return self.s["wc2"] / max(self.s["n"], 1)

    def medians(self):
        """Weighted medians of the ln E residual (offset removed) for photons centred in the crystals and in the glass."""
        if not self.r:
            return float("nan"), float("nan")
        r, w, d = np.concatenate(self.r), np.concatenate(self.ww), np.concatenate(self.d)
        return wmedian(r[d == 1], w[d == 1]), wmedian(r[d == 2], w[d == 2])

    def text(self, tag):
        s = self.s; W = max(s["w"], 1e-9)
        mc, mg = self.medians()
        m = s["wr"] / W; sd = math.sqrt(max(s["wr2"] / W - m * m, 0.0))
        return (f" {tag}_real_chi2 {self.mean_c2():.5f} {tag}_real_photons {s['n']} {tag}_real_kept {s['kept']} {tag}_real_lnE_mean {m:+.5f}"
                f" {tag}_real_lnE_sd {sd:.5f} {tag}_real_dpos_rms_cm {math.sqrt(max(s['wdx2'] / W, 0.0)):.3f}"
                f" {tag}_real_lnE_median_crystals {mc:+.5f} {tag}_real_lnE_median_glass {mg:+.5f} {tag}_real_capped {s['capped']}")
