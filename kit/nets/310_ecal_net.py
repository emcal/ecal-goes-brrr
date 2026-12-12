"""The ecal loop's network (Phase 4a, the plainest version) and its shower assembly; imported by 311_train.py and
312_infer.py, mirrored by the AI factory of plugins/hgb_ecal_reco.

Network: hit features (301_make_training.py: x, y, ln E, detector, cell size) -> linear embedding -> a few pre-norm
transformer encoder layers over the hits of the event -> per hit a score for each of its 49 candidate centre cells
(7 x 7 of its own detector) and for "no shower" and "centre outside". Candidate score = MLP(hit embedding, embedding
of the hit sitting in that cell or zeros, cell offset). A candidate that is no real cell is removed before the softmax,
so a hit's shares add up to 1 over real cells and the two extra columns (ecal-loop.md, cell-anchored shares).

Assembly (the same in Python and in the factory): S_cell = sum over hits of E_i * A_i,cell; a cell with S above
SHOWER_MIN_GEV is a shower; its position is the log-weighted centroid of the hits' taken energies (weights
max(0, W0 + ln(E_i A_i,cell / S))), its time the energy-weighted hit time; its energy S times the calibration of its
detector (fit on simulation like ilreco's, 211_ilreco_calibrate.py).

Virtual cells (batch 5; form "vcell"; the default form "block" is the network above, unchanged): each candidate
block is split into 3 x 3 virtual cells, so a hit has 441 + 2 columns (block j's virtual cells at 9 j .. 9 j + 8, row-major
along the block's rows then columns, then "no shower" and "centre outside"). The candidate head gives 9 scores per block
instead of 1; a block that is no real cell masks its 9 virtual cells. The training label of block j's 9 virtual cells is
target[i, j] split over the photons centred in that block (side file of 306_vcell_truth.py) and spread over the 9 cells
by a Gaussian kernel of width sigma (block pitches) around the photon's depth-corrected face point, truncated to the
block and normalised there: summed over the 9 cells it is target[i, j]. Assembly "vmax" over virtual cells:
batch-05.md, Build (virtual cells).

Other event (Phase 10; other_class=True, form "block" only, default off: the network of before): one more
column, OTHER (index 51), the share of a hit's energy from a laid-on real event (mixed training files of 301
--mixed-with). Its score comes from its own head (other_head, d -> 1), whose weights start at zero and bias at
OTHER_INIT_BIAS, so a 51-class model.pt loads into it unchanged and starts as the copy it came from. The assembly reads
the 49 centre columns and "centre outside" by index and never OTHER: callers pass the 52 columns or the first 51 alike.

Masked background (Phase 10, --mask-other in the trainers; replaces the other-event class, which stays in the
code unused): the network keeps its 51 (block) or N + 1 (one-detector) columns and reads the mixed files; per hit
o = the other event's share. mask_other turns a mixed target into the columns of before divided by (1 - o) (the
simulated shares renormalised over the simulated part) and the hit's loss energy into E (1 - o): a hit of the other
event alone (o = 1) has no target and weight 0 but stays in the input. A pure file (51 columns) under --mask-other
has o = 0 for every hit: the same code path, the values of before.
"""
import math

import numpy as np
import torch
import torch.nn as nn

N_CAND, N_COLS = 49, 51
NO_SHOWER, OUTSIDE, OTHER = 49, 50, 51   # the extra columns of form "block"; OTHER only with other_class (52 columns)
OTHER_INIT_BIAS = -4.0   # the start of the OTHER score: its share starts small, the other columns as the copy's
HALF = 3
OFFSETS = np.array([(dr, dc) for dr in range(-HALF, HALF + 1) for dc in range(-HALF, HALF + 1)], np.float32)
SHOWER_MIN_GEV = 0.05
LOG_WEIGHT_W0 = 4.0
OUTSIDE_RADIUS_CM = 8.0   # assembly "+out": the reach of a hit's centre-outside energy to a shower (two glass pitches)
COHERE_OVERLAP = 0.5   # assembly "cohere": overlap of the hits feeding two neighbouring cells above which they are one shower
XJOIN_CM = float(__import__('os').environ.get('HGB_XJOIN_CM', '4.0'))   # assembly "+xjoin" (batch 3, A3): a crystal and a glass
# shower closer than this on the face are one photon split by the two detectors' separate 7 x 7 windows; env HGB_XJOIN_CM scans it
XJOIN_MODE = __import__('os').environ.get('HGB_XJOIN_MODE', 'mean')   # "+xjoin" merge: 'mean' (A3, energy sum,
# energy-weighted mean position) or 'recompute' (batch 4, J2: position from the log-weighted hits of both pieces; each
# piece calibrated at the joined shower's total S instead of its own)
XJOIN_RATIO = float(__import__('os').environ.get('HGB_XJOIN_RATIO', '1.0'))   # "+xjoin" (batch 3b, A3b): join only when the
# smaller shower holds at most this fraction of the larger one's energy; 1.0 (default) joins every close pair, as A3
RELMAX_FRACTION = 0.3   # assembly "relmax": a maximum below this fraction of a larger one within two cells joins it
N_SUB = 9   # virtual cells per block (form "vcell")
N_VCAND, N_VCOLS = N_CAND * N_SUB, N_CAND * N_SUB + 2
SUB_OFFSETS = np.array([((sr - 1) / 3.0, (sc - 1) / 3.0) for sr in range(3) for sc in range(3)], np.float32)   # (row, column) in pitches
VJOIN_DIP = float(__import__('os').environ.get('HGB_VJOIN_DIP', '0.8'))   # assembly "vmax": two maxima two virtual cells apart
# join when the highest virtual cell next to both holds at least this fraction of the smaller maximum (no valley between)


class EcalNet(nn.Module):
    """loop = 0: n_layers distinct encoder layers (4a). loop = T > 0: one encoder layer applied T times with the same
    weights (looped layers, /15); forward(..., passes=k) runs k passes and, with all_passes=True, returns the
    log-shares after every pass (a loss after every pass makes every pass a valid answer)."""

    def __init__(self, d_model=64, n_layers=3, n_heads=4, d_ff=128, loop=0, dropout=0.0, form="block", other_class=False):
        super().__init__()
        assert not (other_class and form == "vcell"), "the other-event class exists in form block only"
        self.loop = loop
        self.form = form
        self.other_class = other_class
        n_sub = N_SUB if form == "vcell" else 1
        self.embed = nn.Linear(6, d_model)
        # dropout acts in training only (model.eval() at inference; the factory's forward pass has none)
        layer = nn.TransformerEncoderLayer(d_model, n_heads, d_ff, dropout=dropout, activation="relu", batch_first=True, norm_first=True)
        self.encoder = nn.TransformerEncoder(layer, 1 if loop else n_layers, enable_nested_tensor=False)
        self.norm = nn.LayerNorm(d_model)
        self.cand_head = nn.Sequential(nn.Linear(2 * d_model + 3, d_model), nn.ReLU(), nn.Linear(d_model, n_sub))
        self.extra_head = nn.Linear(d_model, 2)
        if other_class:   # created after the parts of before, so the random draws of a fresh network stay the same for them
            self.other_head = nn.Linear(d_model, 1)
            nn.init.zeros_(self.other_head.weight); nn.init.constant_(self.other_head.bias, OTHER_INIT_BIAS)
        self.register_buffer("offsets", torch.tensor(OFFSETS) / HALF)

    def forward(self, feat, pad, cand_exists, cand_hit, passes=None, all_passes=False):
        """feat (B, N, 6), pad (B, N) True where padding, cand_exists (B, N, 49) bool, cand_hit (B, N, 49) long (-1 none).
        Returns log-shares (B, N, 51) (form "vcell": (B, N, 443)), or their list over the passes (looped network, all_passes=True)."""
        h = self.embed(feat)
        if not self.loop:
            return self.head(self.norm(self.encoder(h, src_key_padding_mask=pad)), cand_exists, cand_hit)
        layer = self.encoder.layers[0]
        outs = []
        for _ in range(passes or self.loop):
            h = layer(h, src_key_padding_mask=pad)
            if all_passes:
                outs.append(self.head(self.norm(h), cand_exists, cand_hit))
        return outs if all_passes else self.head(self.norm(h), cand_exists, cand_hit)

    def head(self, h, cand_exists, cand_hit):
        B, N, D = h.shape
        idx = cand_hit.clamp(min=0)
        neighbour = torch.gather(h.unsqueeze(1).expand(B, N, N, D), 2, idx.unsqueeze(-1).expand(B, N, N_CAND, D)) if N > 0 else h.new_zeros(B, N, N_CAND, D)
        neighbour = neighbour * (cand_hit >= 0).unsqueeze(-1)
        occupied = (cand_hit >= 0).float().unsqueeze(-1)
        offs = self.offsets.view(1, 1, N_CAND, 2).expand(B, N, N_CAND, 2)
        x = torch.cat([h.unsqueeze(2).expand(B, N, N_CAND, D), neighbour, offs, occupied], dim=-1)
        if self.form == "vcell":   # 9 scores per block; a block that is no real cell masks its 9 virtual cells
            cand_scores = self.cand_head(x).masked_fill(~cand_exists.unsqueeze(-1), float("-inf")).reshape(B, N, N_VCAND)
        else:
            cand_scores = self.cand_head(x).squeeze(-1).masked_fill(~cand_exists, float("-inf"))
        scores = torch.cat([cand_scores, self.extra_head(h)] + ([self.other_head(h)] if self.other_class else []), dim=-1)
        return torch.log_softmax(scores, dim=-1)


def share_loss(log_shares, target, energy, pad):
    """L = - sum_i E_i sum_j T_ij log A_ij / sum_i E_i over the real hits of the batch (0 log 0 counts 0)."""
    t = target.float()
    ll = torch.where(t > 0, t * log_shares, torch.zeros_like(t)).sum(-1)
    w = energy * (~pad)
    return -(w * ll).sum() / w.sum().clamp(min=1e-9)



def assemble(shares, hit_E, hit_key, hit_xy, hit_t, calib=None, mode="threshold"):
    """Showers of one event from the per-hit shares (n, 51) (numpy). hit_key (n, 3): detector, row, column.
    mode "threshold" (4a): every cell with S above SHOWER_MIN is a shower. mode "localmax" (4b variant): each cell's
    taken energies move to the neighbouring cell (8 neighbours, same detector) of largest S, repeatedly, so that only
    local maxima of S remain; those above SHOWER_MIN are the showers. "localmax2": the same over the 24 cells within
    two cells (maxima at least three cells apart). "relmax": localmax, then a maximum below RELMAX_FRACTION of a larger
    maximum within two cells of the same detector joins that maximum (a relative threshold on the neighbourhood).
    "cohere": a cell joins its neighbour of larger S when the same hits feed both (COHERE_OVERLAP).
    A suffix "+out" (e.g. "localmax+out") gives each hit's centre-outside energy to the nearest shower within
    OUTSIDE_RADIUS_CM (a photon centred in the other detector at the boundary). A suffix "+xjoin" (after "+out" if
    both, e.g. "cohere+out+xjoin") then joins a crystal shower and a glass shower closer than XJOIN_CM on the face into
    one: energies add (each calibrated in its own detector), the position is their energy-weighted mean, the centre cell
    is the larger shower's (batch 3, A3: the boundary splits of one photon seen through two windows).
    mode "vmax" (form "vcell", shares (n, 443)): S over virtual cells on one fine grid per detector (3 per block pitch,
    so neighbouring virtual cells across a block border are neighbours), each virtual cell's taken energies climb to the
    8-neighbour of largest S until only local maxima remain, then two maxima two virtual cells apart join when the
    highest virtual cell next to both holds at least VJOIN_DIP of the smaller maximum (no valley: one shower); the
    suffixes act as for the block modes. A shower's row and col are its block; vrow, vcol its virtual cell (fine grid).
    Returns a list of dicts: det, row, col (centre cell), E, x, y, t, hits (indices), taken (GeV)."""
    mode, _, extra = mode.partition("+")
    extras = set(extra.split("+")) if extra else set()
    fine = mode == "vmax"
    cells = vmax_cells(shares, hit_E, hit_key) if fine else {}
    for i in range(0 if fine else len(hit_E)):
        d, r, c = (int(v) for v in hit_key[i])
        for j in range(N_CAND):
            a = shares[i, j]
            if a <= 0:
                continue
            key = (d, r + int(OFFSETS[j, 0]), c + int(OFFSETS[j, 1]))
            cells.setdefault(key, []).append((i, a * hit_E[i]))
    if mode in ("localmax", "localmax2", "relmax"):
        S_of = {k: sum(e for _, e in v) for k, v in cells.items()}
        reach = range(-2, 3) if mode == "localmax2" else range(-1, 2)

        def climb(k):
            while True:
                d, r, c = k
                best = max(((d, r + dr, c + dc) for dr in reach for dc in reach), key=lambda q: (S_of.get(q, 0.0), q == k))
                if best == k or S_of.get(best, 0.0) <= S_of[k]:
                    return k
                k = best
        merged = {}
        for k in sorted(cells):
            merged.setdefault(climb(k), []).extend(cells[k])
        cells = merged
        if mode == "relmax":
            S_max = {k: sum(e for _, e in v) for k, v in cells.items()}
            for k in sorted(S_max, key=lambda q: (S_max[q], q)):   # smallest maxima first
                d, r, c = k
                big = [m for m in S_max if m != k and m[0] == d and max(abs(m[1] - r), abs(m[2] - c)) <= 2
                       and S_max[m] > S_max[k] and m in cells]
                if not big:
                    continue
                m = max(big, key=lambda q: (S_max[q], q))
                if S_max[k] < RELMAX_FRACTION * S_max[m]:
                    cells[m].extend(cells.pop(k))
    if mode == "cohere":
        # a cell joins its 8-neighbour of larger S when the same hits feed both: overlap = sum over hits of
        # min(taken by this cell, taken by the neighbour) / S of this cell above COHERE_OVERLAP (one photon whose shares
        # the network spread over two cells); a real neighbour pair is fed by different hits and stays two showers
        def taken_by(parts):
            out = {}
            for i, e in parts:
                out[i] = out.get(i, 0.0) + e
            return out
        for k in sorted(cells, key=lambda q: (sum(e for _, e in cells[q]), q)):   # smallest cells first
            if k not in cells:
                continue
            d, r, c = k
            tk = taken_by(cells[k]); Sk = sum(tk.values())
            best, best_o = None, 0.0
            for dr in (-1, 0, 1):
                for dc in (-1, 0, 1):
                    q = (d, r + dr, c + dc)
                    if q == k or q not in cells:
                        continue
                    tq = taken_by(cells[q])
                    if sum(tq.values()) <= Sk:
                        continue
                    o = sum(min(e, tq.get(i, 0.0)) for i, e in tk.items()) / max(Sk, 1e-12)
                    if o > best_o:
                        best, best_o = q, o
            if best is not None and best_o > COHERE_OVERLAP:
                cells[best].extend(cells.pop(k))
    showers = []
    for key in sorted(cells):
        parts = cells[key]
        S = sum(e for _, e in parts)
        if S < SHOWER_MIN_GEV:
            continue
        idx = np.array([i for i, _ in parts]); taken = np.array([e for _, e in parts])
        w = np.maximum(0.0, LOG_WEIGHT_W0 + np.log(np.maximum(taken, 1e-12) / S))
        if w.sum() <= 0:
            w = taken
        x = float(np.sum(w * hit_xy[idx, 0]) / w.sum()); y = float(np.sum(w * hit_xy[idx, 1]) / w.sum())
        t = float(np.sum(taken * hit_t[idx]) / S)
        E = S * calibration(calib, key[0], S)
        row, col = (key[1] // 3, key[2] // 3) if fine else (key[1], key[2])
        showers.append(dict(det=key[0], row=row, col=col, E=E, S=S, x=x, y=y, t=t, hits=idx.tolist(), taken=taken.tolist()))
        if fine:
            showers[-1].update(vrow=key[1], vcol=key[2])
    if "out" in extras and showers:
        # "+out": a hit's "centre outside" energy (a photon centred in the other detector or beyond the window) goes to
        # the nearest shower within OUTSIDE_RADIUS_CM of the hit, of either detector; position and time stay those of
        # the cells, the energy is S plus the outside energy, then calibrated
        sx = np.array([q["x"] for q in showers]); sy = np.array([q["y"] for q in showers])
        out_col = N_VCOLS - 1 if fine or shares.shape[1] == N_VCOLS else OUTSIDE   # "centre outside" by index: never OTHER (column 51 of a 52-column model)
        for i in np.flatnonzero(shares[:, out_col] > 0):   # "centre outside", in both forms
            d = np.hypot(sx - hit_xy[i, 0], sy - hit_xy[i, 1])
            k = int(np.argmin(d))
            if d[k] < OUTSIDE_RADIUS_CM:
                e = float(shares[i, out_col] * hit_E[i])
                showers[k]["S"] += e; showers[k]["hits"].append(int(i)); showers[k]["taken"].append(e)
        for q in showers:
            q["E"] = q["S"] * calibration(calib, q["det"], q["S"])
    if "xjoin" in extras and len(showers) > 1:
        # closest crystal-glass pairs first; a shower joins at most once per pass, repeat until nothing joins
        while True:
            best = None
            for a in range(len(showers)):
                for b in range(a + 1, len(showers)):
                    if showers[a]["det"] == showers[b]["det"]:
                        continue
                    d = math.hypot(showers[a]["x"] - showers[b]["x"], showers[a]["y"] - showers[b]["y"])
                    Ea, Eb = showers[a]["E"], showers[b]["E"]
                    if d < XJOIN_CM and min(Ea, Eb) <= XJOIN_RATIO * max(Ea, Eb) and (best is None or d < best[0]):
                        best = (d, a, b)
            if best is None:
                break
            _, a, b = best
            big, small = (a, b) if showers[a]["E"] >= showers[b]["E"] else (b, a)
            P, Q = showers[big], showers[small]
            if XJOIN_MODE == "recompute":
                Stot = P["S"] + Q["S"]
                E = P["S"] * calibration(calib, P["det"], Stot) + Q["S"] * calibration(calib, Q["det"], Stot)
                idx = np.array(P["hits"] + Q["hits"]); taken = np.array(P["taken"] + Q["taken"])
                w = np.maximum(0.0, LOG_WEIGHT_W0 + np.log(np.maximum(taken, 1e-12) / max(Stot, 1e-12)))
                if w.sum() <= 0:
                    w = taken
                P["x"] = float(np.sum(w * hit_xy[idx, 0]) / w.sum()); P["y"] = float(np.sum(w * hit_xy[idx, 1]) / w.sum())
            else:
                E = P["E"] + Q["E"]
                P["x"] = (P["x"] * P["E"] + Q["x"] * Q["E"]) / max(E, 1e-12)
                P["y"] = (P["y"] * P["E"] + Q["y"] * Q["E"]) / max(E, 1e-12)
            P["t"] = (P["t"] * P["S"] + Q["t"] * Q["S"]) / max(P["S"] + Q["S"], 1e-12)
            P["E"] = E; P["S"] += Q["S"]; P["hits"] += Q["hits"]; P["taken"] += Q["taken"]
            showers.pop(small)
    return showers


def vmax_cells(shares, hit_E, hit_key):
    """Assembly "vmax" before the shower step: {(det, fine row, fine col): [(hit, taken GeV), ...]} of the maxima."""
    cells = {}
    n = len(hit_E)
    if n:
        sub = shares[:, :N_VCAND].reshape(n, N_CAND, 3, 3)
        ii, jj, sr, sc = np.nonzero(sub > 0)
        d = hit_key[ii, 0].astype(int)
        R = 3 * (hit_key[ii, 1].astype(int) + OFFSETS[jj, 0].astype(int)) + sr
        C = 3 * (hit_key[ii, 2].astype(int) + OFFSETS[jj, 1].astype(int)) + sc
        taken = sub[ii, jj, sr, sc] * hit_E[ii]
        for i, k, e in zip(ii.tolist(), zip(d.tolist(), R.tolist(), C.tolist()), taken.tolist()):
            cells.setdefault(k, []).append((i, e))
    S_of = {k: sum(e for _, e in v) for k, v in cells.items()}

    def climb(k):
        while True:
            d, r, c = k
            best = max(((d, r + dr, c + dc) for dr in (-1, 0, 1) for dc in (-1, 0, 1)), key=lambda q: (S_of.get(q, 0.0), q == k))
            if best == k or S_of.get(best, 0.0) <= S_of[k]:
                return k
            k = best
    merged = {}
    for k in sorted(cells):
        merged.setdefault(climb(k), []).extend(cells[k])
    # equal neighbours both stay maxima under the climb (a plateau): they join here, as distance 1 has no valley
    for k in sorted(merged, key=lambda q: (S_of[q], q)):   # smallest maxima first
        if k not in merged:
            continue
        d, r, c = k
        best = None
        for m in merged:
            if m == k or m[0] != d or (S_of[m], m) < (S_of[k], k):
                continue
            dist = max(abs(m[1] - r), abs(m[2] - c))
            if dist > 2:
                continue
            if dist == 2:
                common = [(d, r + dr, c + dc) for dr in (-1, 0, 1) for dc in (-1, 0, 1)
                          if (dr, dc) != (0, 0) and max(abs(r + dr - m[1]), abs(c + dc - m[2])) <= 1]
                if max(S_of.get(q, 0.0) for q in common) < VJOIN_DIP * S_of[k]:
                    continue
            if best is None or (S_of[m], m) > (S_of[best], best):
                best = m
        if best is not None:
            merged[best].extend(merged.pop(k))
    return merged


def vcell_to_blocks(shares):
    """Virtual-cell shares (n, 443) summed back to the block form (n, 51): the control of batch 5."""
    n = len(shares)
    return np.concatenate([shares[:, :N_VCAND].reshape(n, N_CAND, N_SUB).sum(-1), shares[:, N_VCAND:]], axis=1)


def vcell_kernel(ux, uy, sigma):
    """(m, 9) weights of the 9 virtual cells of a block for label centres (ux, uy) in pitches from the block centre (x along
    columns, y along rows): Gaussian of width sigma (pitches), truncated to the block and normalised there."""
    dy = uy[:, None] - SUB_OFFSETS[None, :, 0]; dx = ux[:, None] - SUB_OFFSETS[None, :, 1]
    lw = -(dx * dx + dy * dy) / (2.0 * sigma * sigma)
    w = np.exp(lw - lw.max(axis=1, keepdims=True))
    return (w / w.sum(axis=1, keepdims=True)).astype(np.float32)


VC_CENTRES = {"corrected": ("vc_ux", "vc_uy"), "face": ("vc_fx", "vc_fy"), "deposit": ("vc_cx", "vc_cy")}


def vcell_centre(data, e0, e1, centre="corrected", fallback=1.0):
    """Label centres (ux, uy) of the side-file entries e0..e1: the chosen point; with fallback > 0 an entry whose point
    lies more than fallback pitches outside its block (Chebyshev, beyond 0.5 + fallback) takes the deposit centroid."""
    ux, uy = (data[k][e0:e1] for k in VC_CENTRES[centre])
    if fallback > 0 and centre != "deposit":
        far = np.maximum(np.abs(ux), np.abs(uy)) > 0.5 + fallback
        ux = np.where(far, data["vc_cx"][e0:e1], ux); uy = np.where(far, data["vc_cy"][e0:e1], uy)
    return ux, uy


def vcell_labels(data, a, z, sigma=0.2, centre="corrected", fallback=1.0):
    """Virtual-cell targets (z - a, 443) float32 of the hits a..z of one training file with its side file (keys vc_*):
    block j's 9 cells hold target[i, j] x the photon's fraction of it x the kernel; the two extra columns are copied."""
    tgt = data["target"][a:z].astype(np.float32)
    out = np.zeros((z - a, N_VCOLS), np.float32)
    out[:, N_VCAND:] = tgt[:, N_CAND:]
    h = data["vc_hit"]
    e0, e1 = np.searchsorted(h, a), np.searchsorted(h, z)
    if e1 > e0:
        hi = h[e0:e1] - a; j = data["vc_col"][e0:e1].astype(np.int64)
        w = vcell_kernel(*vcell_centre(data, e0, e1, centre, fallback), sigma)
        val = (tgt[hi, j] * data["vc_frac"][e0:e1])[:, None] * w
        np.add.at(out, (hi[:, None], j[:, None] * N_SUB + np.arange(N_SUB)[None, :]), val)
    return out


def vcell_labels_batch(data, event_slices, n_max, sigma=0.2, centre="corrected", fallback=1.0):
    """vcell_labels of a batch of events at once, padded: (B, n_max, 443) float32 (one kernel call, one scatter)."""
    B = len(event_slices)
    out = np.zeros((B, n_max, N_VCOLS), np.float32)
    a = np.array([s[0] for s in event_slices], np.int64); z = np.array([s[1] for s in event_slices], np.int64)
    n = z - a
    b_of = np.repeat(np.arange(B), n); hit = np.concatenate([np.arange(x, y) for x, y in event_slices]) if B else np.zeros(0, np.int64)
    pos = hit - np.repeat(a, n)
    out[b_of, pos, N_VCAND:] = data["target"][hit, N_CAND:].astype(np.float32)
    h = data["vc_hit"]
    e0, e1 = np.searchsorted(h, a), np.searchsorted(h, z)
    m = e1 - e0
    if m.sum():
        ent = np.concatenate([np.arange(x, y) for x, y in zip(e0, e1)])
        eb = np.repeat(np.arange(B), m); hi = h[ent].astype(np.int64); j = data["vc_col"][ent].astype(np.int64)
        ux, uy = (data[k][ent] for k in VC_CENTRES[centre])
        if fallback > 0 and centre != "deposit":
            far = np.maximum(np.abs(ux), np.abs(uy)) > 0.5 + fallback
            ux = np.where(far, data["vc_cx"][ent], ux); uy = np.where(far, data["vc_cy"][ent], uy)
        w = vcell_kernel(ux, uy, sigma)
        val = (data["target"][hi, j].astype(np.float32) * data["vc_frac"][ent])[:, None] * w
        flat = ((eb * n_max + (hi - a[eb])) * N_VCOLS)[:, None] + j[:, None] * N_SUB + np.arange(N_SUB)[None, :]
        out.reshape(-1)[:] += np.bincount(flat.ravel(), weights=val.ravel(), minlength=out.size).astype(np.float32)
    return out


def attach_vcell(data, path):
    """Add the side file of 306_vcell_truth.py (keys vc_hit, vc_col, vc_frac, vc_ux, ...) to a loaded training file."""
    side = np.load(path, allow_pickle=False)
    order = np.argsort(side["ent_hit"], kind="stable")
    for k in ("hit", "col", "frac", "ux", "uy", "fx", "fy", "cx", "cy"):
        data["vc_" + k] = side["ent_" + k][order]
    return data


def calibration(calib, det, S):
    """Energy scale from a 211-style table (bins in ln S); 1 without a table."""
    if not calib:
        return 1.0
    tab = calib["crystals" if det == 1 else "glass"]
    return float(np.interp(math.log(max(S, 1e-3)), [b["logE"] for b in tab], [b["scale"] for b in tab]))


def check_init(result, other_class, head="other_head"):
    """After model.load_state_dict(..., strict=False) from --init: with other_class only the OTHER head may be missing
    (a 51-class start) and nothing may be left over; without it, a start that has an OTHER head is refused."""
    missing, unexpected = list(result.missing_keys), list(result.unexpected_keys)
    if other_class and (any(not k.startswith(head + ".") for k in missing) or unexpected):
        raise SystemExit(f"--init with --other-class: missing {missing}, unexpected {unexpected}; only {head}.* may be missing")
    if not other_class and any(k.startswith(head + ".") for k in unexpected):
        raise SystemExit("--init: the starting model has the other-event class; give --other-class")


def mask_other(tgt, en, pad=None, stats=None):
    """--mask-other: a mixed target (..., 52) and the hit energies -> the 51 columns of before over the
    simulated part (divided by 1 - o, o = column OTHER; 0 where o = 1) and the loss energies E (1 - o). A target of
    51 columns (a pure file) has o = 0: returned as it is. stats (with pad): mask_stats accumulates the facts."""
    if tgt.shape[-1] == N_COLS:
        if stats is not None:
            mask_stats(stats, en, torch.ones_like(en), pad)
        return tgt, en
    keep = (1.0 - tgt[..., -1]).clamp(min=0.0)
    if stats is not None:
        mask_stats(stats, en, keep, pad)
    return torch.where(keep.unsqueeze(-1) > 0, tgt[..., :-1] / keep.clamp(min=1e-12).unsqueeze(-1), torch.zeros_like(tgt[..., :-1])), en * keep


def mask_stats(stats, en, keep, pad):
    """Accumulate the hit-weighting facts of --mask-other: real hits, hits of weight 0, hit energy, energy masked."""
    real = ~pad
    stats["hits"] = stats.get("hits", 0) + int(real.sum()); stats["zero"] = stats.get("zero", 0) + int(((keep <= 0) & real).sum())
    stats["E"] = stats.get("E", 0.0) + float((en * real).sum()); stats["E_removed"] = stats.get("E_removed", 0.0) + float((en * (1.0 - keep) * real).sum())


def mask_text(train, val):
    """The epoch line's part of --mask-other: share of hits with weight 0 and of hit energy removed, training and validation."""
    f = lambda s, k, n: s.get(k, 0) / max(s.get(n, 0), 1e-12)
    return (f" mask_train_w0 {f(train, 'zero', 'hits'):.4f} mask_train_E_removed {f(train, 'E_removed', 'E'):.4f}"
            f" mask_val_w0 {f(val, 'zero', 'hits'):.4f} mask_val_E_removed {f(val, 'E_removed', 'E'):.4f}")


def mask_header(files, mixed_of, a):
    """The first line of a --mask-other run (stdout and train.log): the background column and the options in force."""
    n_mixed = sum(bool(mixed_of(d)) for d, _ in files)
    col = ("background column present" if n_mixed == len(files) else "background column absent, o = 0 for all hits" if n_mixed == 0
           else f"background column present in {n_mixed} of {len(files)} files, o = 0 for all hits of the others")
    return f"mask-other on: {col}; options: mask_other on, init {a.init if a.init else 'none'}, lr {a.lr:g}"


def file_columns(data):
    """Columns of a training file's target: 51, or 52 for a mixed file (301 --mixed-with)."""
    n = int(data["target"].shape[1])
    if bool(data.get("mixed", False)) != (n == 52):
        raise SystemExit(f"a training file with {n} target columns and mixed = {bool(data.get('mixed', False))}")
    return n


def load_npz(path):
    d = np.load(path, allow_pickle=False)
    return {k: d[k] for k in d.files}


def events_of(data):
    """Per event: slices of the hit arrays (cand_hit indices are local to the event)."""
    off = data["event_offsets"]
    return [(off[e], off[e + 1]) for e in range(len(off) - 1)]


def collate(data, event_slices, device, form="block", vc=None):
    """Pad a list of events of one training file into tensors. Form "vcell": the target is (B, N, 443), built here from
    the block target and the side file (vcell_labels with the options vc = dict(sigma, centre, fallback)); a file
    without its side file stops. Form "block": the target has the file's columns (51, or 52 for a mixed file)."""
    n_max = max(max(b - a for a, b in event_slices), 1)
    B = len(event_slices)
    feat = torch.zeros(B, n_max, 6); pad = torch.ones(B, n_max, dtype=torch.bool)
    ex = torch.zeros(B, n_max, N_CAND, dtype=torch.bool); ch = torch.full((B, n_max, N_CAND), -1, dtype=torch.long)
    if form == "vcell":   # the labels of the whole batch at once (vcell_labels_batch)
        if "vc_hit" not in data:
            raise RuntimeError("form vcell: a training file without its side file (306_vcell_truth.py)")
        tgt = torch.from_numpy(vcell_labels_batch(data, event_slices, n_max, **(vc or {})))
    else:
        tgt = torch.zeros(B, n_max, data["target"].shape[1])
    en = torch.zeros(B, n_max)
    for b, (a, z) in enumerate(event_slices):
        n = z - a
        if n == 0:
            continue
        feat[b, :n] = torch.from_numpy(data["hit_feat"][a:z]); pad[b, :n] = False
        ex[b, :n] = torch.from_numpy(data["cand_exists"][a:z]); ch[b, :n] = torch.from_numpy(data["cand_hit"][a:z].astype(np.int64))
        if form != "vcell":
            tgt[b, :n] = torch.from_numpy(data["target"][a:z].astype(np.float32))
        en[b, :n] = torch.from_numpy(data["hit_E"][a:z])
    # a padded hit gets one allowed column so its softmax is defined; it carries no weight in the loss
    ex[pad] = False
    return [x.to(device) for x in (feat, pad, ex, ch, tgt, en)]
