#!/usr/bin/env python
"""The one-detector network of Phase 7 and its shower assembly; imported by 345 (training), 346 (the shower
head) and 347 (inference). The calorimeter is one detector: nothing here branches on crystal or glass.

Share network. Hit features (343_make_onedet_training.py: x, y, ln E, is crystal, is glass, block size: properties of
the block a hit sits in) -> linear embedding -> pre-norm transformer encoder layers over all hits of the event, both
detectors in one pass -> the pointer head: every hit i gives a score to every hit j of the event (itself included)
as the centre of the shower it belongs to, and one score to "no shower". Score of the pair = MLP(embedding of i,
embedding of j, the vector from i to j in cm). A softmax over the centres and "no shower" gives the shares of hit i:
A_ij >= 0, sum_j A_ij + A_i,none = 1. A shower is named by its centre hit, anywhere on the face.
  - POINTER_RADIUS_CM: a hit may name centres up to this distance, one number in cm for the whole face, fixed from the
    measured reach of showers. It limits the work, it is no property of the boundary.

Assembly (assemble). S_j = sum_i E_i A_ij is the energy the hits give to centre hit j; every centre with S_j of at
least SHOWER_MIN_GEV is a shower, made of the hits i with their taken energies E_i A_ij. That is the whole "plain"
assembly: one threshold. Mode "merge" adds one rule that knows no geometry: a shower joins a larger one when the same
hits feed both (overlap of their taken energies above MERGE_OVERLAP), repeated from the smallest up; it removes the
double a network makes when it spreads one photon over two centre hits. The rule's gain is reported as the rule's.

Shower head (ShowerHead). A second small network turns an assembled shower (its hits, their taken energies and block
properties) into the photon: energy = S x a learned factor, position = the taken-energy centroid plus a learned shift,
at the plane z = the taken-energy mean of the hits' face z. It replaces the per-detector calibration table, the
per-detector depth formula and the fixed centroid of the closed loop. It reads the assembled shower only, so true
shares pass through the same assembly and the same head (the ceiling). There is no head-off route: without the head a
shower has no calibrated energy, and a calibration table would be a per-detector hand rule.

Other event (Phase 10; other_class=True, default off: the network of before): a column after "no shower",
OTHER, the share of a hit's energy from a laid-on real event (mixed files of 343 --mixed-with: hit_other). Columns of
the answer: N centre hits, "no shower" (N), OTHER (N + 1). Its score comes from its own head (other_head, d -> 1) with
zero weights and bias OTHER_INIT_BIAS at the start, so a model.pt of before loads into it and starts as itself. The
assembly reads the centre columns only; the summed-energy term and the second pass's feedback never count OTHER.

Masked background (Phase 10, --mask-other in the trainers; replaces the other-event class, which stays in the
code unused): the network keeps its 51 (block) or N + 1 (one-detector) columns and reads the mixed files; per hit
o = the other event's share. mask_other turns a mixed target into the columns of before divided by (1 - o) (the
simulated shares renormalised over the simulated part) and the hit's loss energy into E (1 - o): a hit of the other
event alone (o = 1) has no target and weight 0 but stays in the input. A pure file (51 columns) under --mask-other
has o = 0 for every hit: the same code path, the values of before.
The summed-energy term then compares sum_i E_i (1 - o_i) A_ij with sum_i E_i (1 - o_i) T'_ij = the simulated energy of
centre j: the background part of a hit is neither rewarded nor penalised.
"""
import math

import numpy as np
import torch
import torch.nn as nn

POINTER_RADIUS_CM = 25.0   # reach of a hit's pointer: beyond it lie under 0.1% of the energy and 1% of the hits of an unconverted photon, in every zone up to 20 GeV
SHOWER_MIN_GEV = 0.05      # a centre with less summed energy is no shower (the closed loop's value)
MERGE_OVERLAP = 0.5        # mode "merge": overlap of taken energies above which two centres are one shower
LOG_WEIGHT_W0 = 4.0        # centroid fallback: weights max(0, W0 + ln(e_i / S))
GEO_SCALE_CM = 8.0         # the pair vector is given to the head in units of this length
N_FEAT = 6
MAX_SHOWER_HITS = 48       # the shower head reads the largest hits of a shower up to this number
HEAD_MIN_PART = 0.002      # ... and only hits that give the shower at least this fraction of its energy
OTHER_INIT_BIAS = -4.0     # other_class: the start of the OTHER score (its share starts small, the other columns as the copy's)


class OneDetNet(nn.Module):
    """passes = 1: the network above. passes = 2 (batch p7-2): after the first answer every hit is told how much energy
    the hits gave it as a centre (S_j of the first answer), one more encoder layer runs, and the same pointer head
    answers again; forward(..., all_passes=True) returns both answers (a loss on each). The second pass lets the hits
    agree on one centre: a learned form of what the same-hits merge rule does by hand."""

    def __init__(self, d_model=64, n_layers=3, n_heads=4, d_ff=128, dropout=0.0, radius_cm=POINTER_RADIUS_CM, passes=1, other_class=False):
        super().__init__()
        self.radius_cm = radius_cm
        self.passes = passes
        self.other_class = other_class
        if passes == 2:
            self.feedback = nn.Linear(2, d_model)
            self.refine = nn.TransformerEncoderLayer(d_model, n_heads, d_ff, dropout=dropout, activation="relu", batch_first=True, norm_first=True)
            self.norm2 = nn.LayerNorm(d_model)
        self.embed = nn.Linear(N_FEAT, d_model)
        layer = nn.TransformerEncoderLayer(d_model, n_heads, d_ff, dropout=dropout, activation="relu", batch_first=True, norm_first=True)
        self.encoder = nn.TransformerEncoder(layer, n_layers, enable_nested_tensor=False)
        self.norm = nn.LayerNorm(d_model)
        # pointer head: the first layer of an MLP on (h_i, h_j, geometry), written as three linear maps that are summed
        self.from_hit = nn.Linear(d_model, d_model)
        self.from_centre = nn.Linear(d_model, d_model, bias=False)
        self.from_geo = nn.Linear(3, d_model, bias=False)
        self.pair_out = nn.Sequential(nn.ReLU(), nn.Linear(d_model, 1))
        self.none_head = nn.Linear(d_model, 1)
        if other_class:   # created last, so the random draws of a fresh network stay the same for the parts of before
            self.other_head = zero_other(nn.Linear(d_model, 1))

    def forward(self, feat, pad, xy, all_passes=False):
        """feat (B, N, 6), pad (B, N) True where padding, xy (B, N, 2) block centres in cm.
        Returns log-shares (B, N, N + 1): column j < N is centre hit j, column N is "no shower" (the last pass; with
        all_passes=True the list of the passes); other_class: (B, N, N + 2), column N + 1 OTHER."""
        N = feat.shape[1]
        delta = (xy.unsqueeze(1) - xy.unsqueeze(2)) / GEO_SCALE_CM              # (B, i, j, 2): from hit i to centre j
        dist = delta.norm(dim=-1, keepdim=True)
        geo = self.from_geo(torch.cat([delta, dist], -1))
        allowed = (dist.squeeze(-1) * GEO_SCALE_CM <= self.radius_cm) & ~pad.unsqueeze(1)

        def answer(h):
            scores = self.pair_out(self.from_hit(h).unsqueeze(2) + self.from_centre(h).unsqueeze(1) + geo).squeeze(-1)
            extra = [self.none_head(h)] + ([self.other_head(h)] if self.other_class else [])
            return torch.log_softmax(torch.cat([scores.masked_fill(~allowed, float("-inf"))] + extra, dim=-1), dim=-1)

        h = self.encoder(self.embed(feat), src_key_padding_mask=pad)
        first = answer(self.norm(h))
        if self.passes == 1:
            return [first] if all_passes else first
        energy = feat[..., 2].exp() * (~pad)                                      # hit energy, GeV (feature 2 is ln E)
        S = (first[..., :N].exp() * energy.unsqueeze(-1)).sum(1)                  # (B, j): energy given to centre j by the first answer (centres only)
        told = torch.stack([torch.log1p(S / SHOWER_MIN_GEV), S / (S + energy + 1e-6)], -1)
        second = answer(self.norm2(self.refine(h + self.feedback(told), src_key_padding_mask=pad)))
        return [first, second] if all_passes else second


def zero_other(layer):
    """The OTHER head at its start: zero weights, bias OTHER_INIT_BIAS."""
    nn.init.zeros_(layer.weight); nn.init.constant_(layer.bias, OTHER_INIT_BIAS)
    return layer


def check_init(result, other_class, head="other_head"):
    """After model.load_state_dict(..., strict=False) from --init: with other_class only the OTHER head may be missing
    (a start of before) and no OTHER weights may be left over; without it, a start that has an OTHER head is refused."""
    missing, unexpected = list(result.missing_keys), list(result.unexpected_keys)
    if other_class and (any(not k.startswith(head + ".") for k in missing) or any(k.startswith(head + ".") for k in unexpected)):
        raise SystemExit(f"--init with --other-class: missing {missing}, unexpected {unexpected}; only {head}.* may be missing")
    if not other_class and any(k.startswith(head + ".") for k in unexpected):
        raise SystemExit("--init: the starting model has the other-event class; give --other-class")


def check_files(files, other_class, mask_other=False):
    """Mixed files (343 --mixed-with: hit_other) only with --other-class or --mask-other, and only they."""
    if other_class and mask_other:
        raise SystemExit("--other-class and --mask-other exclude each other")
    for data, pth in files:
        if mask_other:   # files of both kinds: a pure file has o = 0 for every hit
            continue
        if ("hit_other" in data) != other_class:
            raise SystemExit(f"{pth}: " + ("--other-class needs mixed files (343 --mixed-with)" if other_class else "a mixed file (hit_other) needs --mask-other (or --other-class)"))


def mask_other(tgt, en, pad=None, stats=None):
    """--mask-other: a mixed target (B, N, N + 2) and the hit energies -> the N + 1 columns of before over
    the simulated part (divided by 1 - o, o = column OTHER; 0 where o = 1) and the loss energies E (1 - o). A target
    of N + 1 columns (a pure file) has o = 0: returned as it is. stats (with pad): mask_stats accumulates the facts."""
    if tgt.shape[-1] == tgt.shape[1] + 1:
        if stats is not None:
            mask_stats(stats, en, torch.ones_like(en), pad)
        return tgt, en
    keep = (1.0 - tgt[..., -1]).clamp(min=0.0)
    if stats is not None:
        mask_stats(stats, en, keep, pad)
    return torch.where(keep.unsqueeze(-1) > 0, tgt[..., :-1] / keep.clamp(min=1e-12).unsqueeze(-1), torch.zeros_like(tgt[..., :-1])), en * keep


def collate_masked(data, event_slices, device, mask, stats=None):
    """collate, then with mask (--mask-other) the target and loss energies of mask_other; the inputs are unchanged.
    stats: a dict that accumulates the hit-weighting facts (mask_stats)."""
    feat, pad, xy, tgt, en = collate(data, event_slices, device)
    if mask:
        tgt, en = mask_other(tgt, en, pad, stats)
    return feat, pad, xy, tgt, en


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


def without_other(log_shares, target, other_class):
    """The columns of before (centres and "no shower") of an answer and its target: what the summed-energy term reads."""
    return (log_shares[..., :-1], target[..., :-1]) if other_class else (log_shares, target)


def share_loss(log_shares, target, energy, pad):
    """L = - sum_i E_i sum_j T_ij log A_ij / sum_i E_i over the real hits of the batch (0 log 0 counts 0)."""
    ll = torch.where(target > 0, target * log_shares.clamp(min=-100.0), torch.zeros_like(target)).sum(-1)
    w = energy * (~pad)
    return -(w * ll).sum() / w.sum().clamp(min=1e-9)


def sum_loss(log_shares, target, energy, pad):
    """Training-only target of batch p7-2: the summed energy per centre. L = sum_j |S_j - S_j true| / sum_i E_i, with
    S_j = sum_i E_i A_ij over the centres and "no shower". The share loss alone lets fringe hits leak a few percent of
    a photon to a neighbouring centre (their energies weigh little); this term counts every GeV on a wrong centre."""
    w = (energy * (~pad)).unsqueeze(-1)
    S = (log_shares.exp() * w).sum(1); S_true = (target * w).sum(1)
    return (S - S_true).abs().sum() / w.sum().clamp(min=1e-9)


# ---------------------------------------------------------------------------------------------------------------------
# data


def load_npz(path):
    d = np.load(path, allow_pickle=False)
    return {k: d[k] for k in d.files}


def events_of(data):
    off = data["event_offsets"]
    return [(int(off[e]), int(off[e + 1])) for e in range(len(off) - 1)]


def true_shares(data, a, z):
    """Dense true shares of the hits a..z of one event: (n, n + 1), column j = centre hit j (local), last = no shower.
    A mixed file (hit_other): (n, n + 2), column n = no shower, n + 1 = OTHER (the other event's share)."""
    n = z - a
    mixed = "hit_other" in data
    T = np.zeros((n, n + 1 + mixed), np.float32)
    lo, hi = np.searchsorted(data["part_hit"], [a, z])
    hit = data["part_hit"][lo:hi] - a
    centre = data["part_centre"][lo:hi].astype(np.int64) - a
    np.add.at(T, (hit, centre), data["part_share"][lo:hi])
    if mixed:
        T[:, n + 1] = data["hit_other"][a:z]
        T[:, n] = np.clip(1.0 - T[:, :n].sum(1) - T[:, n + 1], 0.0, 1.0)
    else:
        T[:, n] = np.clip(1.0 - T[:, :n].sum(1), 0.0, 1.0)
    return T


def collate(data, event_slices, device):
    """Pad a list of events of one training file: feat, pad, xy, target (B, N, N + 1) (a mixed file: (B, N, N + 2),
    the last column OTHER), energy."""
    n_max = max(max(z - a for a, z in event_slices), 1)
    B = len(event_slices)
    mixed = "hit_other" in data
    feat = np.zeros((B, n_max, N_FEAT), np.float32); pad = np.ones((B, n_max), bool)
    xy = np.zeros((B, n_max, 2), np.float32); tgt = np.zeros((B, n_max, n_max + 1 + mixed), np.float32); en = np.zeros((B, n_max), np.float32)
    for b, (a, z) in enumerate(event_slices):
        n = z - a
        if n == 0:   # an event without hits keeps one stand-in hit of no energy: a row of padding alone gives NaN in the encoder
            pad[b, 0] = False; feat[b, 0, 2] = -20.0; tgt[b, 0, n_max] = 1.0
            continue
        feat[b, :n] = data["hit_feat"][a:z]; pad[b, :n] = False; xy[b, :n] = data["hit_xy"][a:z]; en[b, :n] = data["hit_E"][a:z]
        T = true_shares(data, a, z)
        tgt[b, :n, :n] = T[:, :n]; tgt[b, :n, n_max] = T[:, n]
        if mixed:
            tgt[b, :n, n_max + 1] = T[:, n + 1]
    return tuple(torch.from_numpy(v).to(device) for v in (feat, pad, xy, tgt, en))


# ---------------------------------------------------------------------------------------------------------------------
# assembly: from shares to showers, the same for the network's shares and for the true ones


def assemble(shares, hit_E, mode="plain"):
    """shares (n, n + 1) of one event (column j = centre hit j, last = no shower), hit_E (n,).
    Returns a list of showers, each dict(centre=j, S=summed energy, hits=indices, taken=GeV per hit)."""
    n = len(hit_E)
    taken = shares[:, :n] * hit_E[:, None]            # (hit, centre) GeV
    S = taken.sum(0)
    centres = [int(j) for j in np.flatnonzero(S > 0)]
    parts = {j: {int(i): float(taken[i, j]) for i in np.flatnonzero(taken[:, j] > 0)} for j in centres}
    if mode == "merge":   # the same hits feed two centres: one shower (no distance, no detector)
        for j in sorted(parts, key=lambda q: (sum(parts[q].values()), q)):
            Sj = sum(parts[j].values())
            best, best_overlap = None, MERGE_OVERLAP
            for k, pk in parts.items():
                if k == j or sum(pk.values()) <= Sj:
                    continue
                overlap = sum(min(e, pk.get(i, 0.0)) for i, e in parts[j].items()) / max(Sj, 1e-12)
                if overlap > best_overlap:
                    best, best_overlap = k, overlap
            if best is not None:
                for i, e in parts.pop(j).items():
                    parts[best][i] = parts[best].get(i, 0.0) + e
    elif mode != "plain":
        raise ValueError(f"assembly mode {mode}")
    showers = []
    for j in sorted(parts):
        Sj = sum(parts[j].values())
        if Sj < SHOWER_MIN_GEV:
            continue
        idx = np.array(sorted(parts[j]), np.int64)
        showers.append(dict(centre=j, S=Sj, hits=idx, taken=np.array([parts[j][int(i)] for i in idx], np.float32)))
    return showers


def shower_basics(shower, hit_xy, hit_z, hit_t):
    """Taken-energy centroid (x, y), mean face z and time of an assembled shower, and its log-weighted centroid."""
    e = shower["taken"]; idx = shower["hits"]; S = float(e.sum())
    w = np.maximum(0.0, LOG_WEIGHT_W0 + np.log(np.maximum(e, 1e-12) / S))
    if w.sum() <= 0:
        w = e
    lin = (e[:, None] * hit_xy[idx]).sum(0) / S
    logw = (w[:, None] * hit_xy[idx]).sum(0) / w.sum()
    return dict(x=float(lin[0]), y=float(lin[1]), z=float((e * hit_z[idx]).sum() / S), t=float((e * hit_t[idx]).sum() / S),
                x_log=float(logw[0]), y_log=float(logw[1]))


# ---------------------------------------------------------------------------------------------------------------------
# shower head: assembled shower -> photon energy and position


def shower_tokens(shower, basics, hit_feat, hit_xy):
    """Inputs of the shower head for one shower: per hit (dx, dy from the log-weighted centroid in units of 4 cm,
    ln taken energy, taken / S, is crystal, is glass, block size), the largest MAX_SHOWER_HITS hits; and the globals
    (ln S, x/100, y/100 of the centroid, ln number of hits)."""
    e = shower["taken"]; idx = shower["hits"]
    order = np.argsort(-e)[:MAX_SHOWER_HITS]
    order = order[e[order] >= HEAD_MIN_PART * shower["S"]]   # a network leaks tiny shares to every hit in reach; true shares do not
    e, idx = e[order], idx[order]
    S = shower["S"]
    tok = np.zeros((len(idx), 7), np.float32)
    tok[:, 0] = (hit_xy[idx, 0] - basics["x_log"]) / 4.0; tok[:, 1] = (hit_xy[idx, 1] - basics["y_log"]) / 4.0
    tok[:, 2] = np.log(np.maximum(e, 1e-6)); tok[:, 3] = e / S; tok[:, 4:7] = hit_feat[idx, 3:6]
    glob = np.array([math.log(max(S, 1e-3)), basics["x_log"] / 100.0, basics["y_log"] / 100.0, math.log(max(len(idx), 1))], np.float32)
    return tok, glob


class ShowerHead(nn.Module):
    """Deep-sets network over the hits of one shower: per-hit MLP, pooled by the share of the shower's energy and by
    the maximum, then an MLP with the globals. Output: ln(E / S), dx, dy (cm, from the log-weighted centroid) and the
    logarithms of their three widths (the stated errors of the shower)."""

    def __init__(self, d=64):
        super().__init__()
        self.per_hit = nn.Sequential(nn.Linear(7, d), nn.ReLU(), nn.Linear(d, d), nn.ReLU())
        self.out = nn.Sequential(nn.Linear(2 * d + 4, d), nn.ReLU(), nn.Linear(d, d), nn.ReLU(), nn.Linear(d, 6))

    def forward(self, tok, pad, glob):
        """tok (B, M, 7), pad (B, M) True where padding, glob (B, 4) -> (B, 6)."""
        f = self.per_hit(tok)
        w = (tok[..., 3] * (~pad)).unsqueeze(-1)
        mean = (f * w).sum(1) / w.sum(1).clamp(min=1e-9)
        mx = f.masked_fill(pad.unsqueeze(-1), float("-inf")).max(1).values
        return self.out(torch.cat([mean, mx, glob], -1))


def head_loss(out, target):
    """Gaussian negative log-likelihood per output (ln E/S, dx, dy) with the predicted log-widths; target (B, 3)."""
    mu, log_sigma = out[:, :3], out[:, 3:].clamp(-7.0, 3.0)
    return (0.5 * ((target - mu) / log_sigma.exp()) ** 2 + log_sigma).mean()


def collate_showers(tokens, device):
    """tokens: list of (tok (m, 7), glob (4,)) -> padded tensors."""
    M = max(len(t) for t, _ in tokens)
    tok = np.zeros((len(tokens), M, 7), np.float32); pad = np.ones((len(tokens), M), bool)
    for b, (t, _) in enumerate(tokens):
        tok[b, :len(t)] = t; pad[b, :len(t)] = False
    glob = np.stack([g for _, g in tokens])
    return torch.from_numpy(tok).to(device), torch.from_numpy(pad).to(device), torch.from_numpy(glob).to(device)
