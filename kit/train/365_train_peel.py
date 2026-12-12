#!/usr/bin/env python
"""Variant v-peel of the Phase 7 campaign: peeling. The network and its training; 375_infer_peel.py imports
the network, the state bookkeeping and the loop from here. The calorimeter is one detector: nothing branches on
crystal or glass.

The form. A state of an event is the energy still left in every hit (R_i; at the start the hit energy). One step:
  anchor     the hit with the most energy left: it names the photon to take next, "the photon that holds the largest
             part of the brightest remaining hit" (with equal photons "the brightest photon" has no single answer;
             the brightest hit has one);
  network    the base's encoder (344: the same embedding width, layers, heads) over all hits, each with its base
             features, the energy left in it, and its place relative to the anchor; then for every hit the fraction
             of its LEFT energy that belongs to the anchor's photon (a pointer head with one centre, the anchor), and
             one score: is this a new shower (1), or no shower at all / the rest of a shower taken before (0);
  subtract   the hits lose what was taken; the next step sees the rest.
The loop (peel) ends when less than SHOWER_MIN_GEV is left in the event or after MAX_STEPS steps. An object with a
score of at least 0.5 and at least SHOWER_MIN_GEV is a shower: its hits and taken energies go to the shower head as in
347. What a hit gives over all steps never exceeds its energy: the fractions are consistent per hit by construction.

Truth of a state (same labels as the base: files of 343, a shower is named by its centre hit). The state keeps, per
hit, what is left of every true shower and of "no shower". The target of a step is the true shower with the largest
part left in the anchor hit; if no shower has anything left there, the target is "no shower" in all hits at once
(score 0). A shower that was begun before and has a rest is a target with score 0 (its rest is taken and dropped).

Training, --states (2) states per event and pass. The first is the intact event, as the loop meets it. The second
is a teacher state: the event with a set of true showers already taken completely, half of the time the k brightest,
half a random set (so that a wrong order at inference is no new sight), pure no-shower hits removed in half of them;
from pass --self-from-epoch on, half of the second states are instead the intact event after 1 to 3 steps of the
network's own answer, with the loop's rules (what it took is booked on the true showers: first on the target, the
surplus on the others in proportion), so that it meets its own leftovers.
Loss per state: energy-weighted cross-entropy of the fractions + --sum-weight x |taken - true| + --steal-weight x
the energy taken from other true showers beyond the target (all three over the energy left in the batch) + 0.2 x
cross-entropy of the score. Split of 345: tasks t%10 <= 7 train, 8 validation, 9 never read; files of
--extra-train all train. AdamW, cosine schedule, clip 1, batch 64. A resumed run draws new random states.
Writes <out>/model.pt (the last pass; weights and configuration), <out>/train.log (epoch <n> train <loss> val
<loss> ...: the fraction loss; val_own: the whole loss after own steps), <out>/config.json; resumes from <out>/checkpoint.pt.

  python kit/train/365_train_peel.py --data <folder of 343 files> [--extra-train <folder> ...] --out <run dir> --epochs 12 --seed 1

Other event (Phase 10; --other-class, default off: the network, states and losses of before). Mixed files of
343 --mixed-with (hit_other) give the state a column OTHER after "no shower": the energy of the laid-on real event
left in every hit. OTHER is never a shower: a step whose anchor holds no true shower takes "no shower" and OTHER
together (score 0), the teacher states drop hits that hold no shower at all (no shower and OTHER), and the stolen
energy counts true showers only. The network gains one per-hit logit (other_head: zero weights, bias -4 at the start),
the fraction of a hit's LEFT energy that is the other event's, trained by the energy-weighted (energy left)
cross-entropy against the state's OTHER column and added to the loss with weight 1; the loop does not read it (the
fractions and the score are those of before, so a model.pt of before starts as itself through --init). Mixed files
are refused without --other-class, files of before with it. --init <model.pt>: start from a stored model's weights.

Masked background (--mask-other, in place of --other-class; default off): the network of before on mixed
files. The state keeps the OTHER column, so the energy left in every hit (the network's input) holds the background as
at inference, and the truth and the booking of the states are those above (OTHER is never a shower). The loss reads
the simulated part only: per hit left_sim = left - OTHER left; the fraction target is the target's own simulated energy
left / left_sim; the fraction loss, the summed-energy term and the stolen-energy term weigh by left_sim (the summed term
compares the taken fraction of the simulated part with the target's simulated energy); the score of a state weighs
1 - o of its anchor (the other event's share of the anchor's left energy), so an anchor of the other event alone is
neither rewarded nor penalised. A pure file has o = 0 everywhere: the losses of before. The first line and train.log
say which and the options in force; every epoch line ends with the share of hits of weight 0 and of hit energy masked
(on the intact events), training and validation.
--max-hits and --hit-stats: as 345 (the events above the limit are dropped in 345's batches; the test split
is never opened here, so it is not counted).
"""
import argparse
import importlib.util
import json
import random
import time
from pathlib import Path

import numpy as np
import sys
import torch
import torch.nn as nn
import torch.nn.functional as F

HERE = Path(__file__).resolve().parent
import sys as _sys; _sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from kitpaths import kit_file  # noqa: E402  the kit's scripts sit in several folders; kit_file finds a sibling by name


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, kit_file(file))
    module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    return module


net = load("onedet", "344_onedet_net.py")
base_train = load("train_onedet", "345_train_onedet.py")   # split_of, batches, EXTRA_TRAIN: the base's split and batching
rt = load("real_term", "1083_real_term.py")   # Phase 13 --real-term (default off: nothing of it runs)

MAX_STEPS = 16          # steps of the loop per event (eta to 3 pi0 holds 5.7 true showers per event, at most 12)
LEFT_FLOOR_GEV = 1e-3   # inside the logarithm of the energy left
DUST = 1e-3             # a true shower holding less than this fraction of the anchor hit's left energy is not its target
STUCK_GEV = 0.01        # a step that takes less than this removes the anchor hit, so that the loop moves on
N_STATE = 8             # features of the state added to the 6 of the base


class PeelNet(nn.Module):
    def __init__(self, d_model=64, n_layers=3, n_heads=4, d_ff=128, dropout=0.0, other_class=False):
        super().__init__()
        self.embed = nn.Linear(net.N_FEAT + N_STATE, d_model)
        layer = nn.TransformerEncoderLayer(d_model, n_heads, d_ff, dropout=dropout, activation="relu", batch_first=True, norm_first=True)
        self.encoder = nn.TransformerEncoder(layer, n_layers, enable_nested_tensor=False)
        self.norm = nn.LayerNorm(d_model)
        # the base's pointer head with one centre, the anchor
        self.from_hit = nn.Linear(d_model, d_model)
        self.from_anchor = nn.Linear(d_model, d_model, bias=False)
        self.from_geo = nn.Linear(3, d_model, bias=False)
        self.frac_out = nn.Sequential(nn.ReLU(), nn.Linear(d_model, 1))
        self.score_out = nn.Sequential(nn.Linear(2 * d_model, d_model), nn.ReLU(), nn.Linear(d_model, 1))
        self.other_class = other_class
        if other_class:   # created last, so the random draws of a fresh network stay the same for the parts of before
            self.other_head = net.zero_other(nn.Linear(d_model, 1))

    def forward(self, feat, pad, xy, left, with_other=False):
        """feat (B, N, 6), pad (B, N), xy (B, N, 2) cm, left (B, N) GeV left in every hit.
        Returns logits of the fractions (B, N), logit of the score (B,), the anchor index (B,); with_other (other_class)
        also the logits of the other event's fraction of every hit's left energy (B, N)."""
        left = left * (~pad)
        anchor = left.argmax(1)
        rows = torch.arange(len(anchor), device=feat.device)
        delta = (xy - xy[rows, anchor][:, None]) / net.GEO_SCALE_CM
        dist = delta.norm(dim=-1, keepdim=True)
        geo = torch.cat([delta, dist], -1)
        energy = feat[..., 2].exp() * (~pad)
        total = left.sum(1, keepdim=True)
        state = torch.stack([(left + LEFT_FLOOR_GEV).log(), left / (energy + 1e-6), F.one_hot(anchor, feat.shape[1]).float(),
                             (left[rows, anchor][:, None] + LEFT_FLOOR_GEV).log().expand_as(left), (total + LEFT_FLOOR_GEV).log().expand_as(left)], -1)
        h = self.norm(self.encoder(self.embed(torch.cat([feat, state, geo], -1)), src_key_padding_mask=pad))
        ha = h[rows, anchor]
        frac = self.frac_out(self.from_hit(h) + self.from_anchor(ha)[:, None] + self.from_geo(geo)).squeeze(-1)
        w = (left / total.clamp(min=1e-9)).unsqueeze(-1)
        score = self.score_out(torch.cat([ha, (h * w).sum(1)], -1)).squeeze(-1)
        if with_other:
            return frac.masked_fill(pad, -30.0), score, anchor, self.other_head(h).squeeze(-1).masked_fill(pad, -30.0)
        return frac.masked_fill(pad, -30.0), score, anchor


# ---------------------------------------------------------------------------------------------------------------------
# the state with its truth: rem (B, N, N + 1) = GeV left of every true shower (column = its centre hit) and of "no shower" (last column) in every hit;
# mixed files (--other-class): rem (B, N, N + 2), column N "no shower", column N + 1 OTHER (the other event), never a shower


def start_state(tgt, en):
    """tgt (B, N, N + 1) true shares, en (B, N) hit energies -> the intact event: rem; begun (B, N + 1) False; S0 (B, N + 1) the energy of every true shower."""
    rem = en.unsqueeze(-1) * tgt
    return rem, torch.zeros(tgt.shape[0], tgt.shape[2], dtype=torch.bool, device=tgt.device), rem.sum(1)


def truth_of(rem, begun):
    """Target of the next step. Returns left (B, N), target fractions (B, N), score target (B,), target column (B,),
    valid (B,) = at least SHOWER_MIN_GEV left (where the loop would still take a step), stolen (B, N) = the energy of
    OTHER true showers in every hit (what a step must not take)."""
    left = rem.sum(-1)
    B, N = left.shape
    rows = torch.arange(B, device=rem.device)
    anchor = left.argmax(1)
    at_anchor = rem[rows, anchor][:, :N]                       # what every true shower has left in the anchor hit
    col = at_anchor.argmax(1)
    none = at_anchor[rows, col] <= DUST * left[rows, anchor]   # no shower has anything left there (dust of an earlier step does not count)
    col = torch.where(none, torch.full_like(col, N), col)
    mine = rem[rows, :, col]
    if rem.shape[-1] == N + 2:   # other event: a step aimed at no shower takes OTHER too
        mine = mine + none[:, None] * rem[:, :, N + 1]
    frac = mine / left.clamp(min=1e-9)
    score = (~none & ~begun[rows, col]).float()
    other = rem[:, :, :N].sum(-1) - torch.where(none[:, None], torch.zeros_like(mine), mine)
    return left, frac.clamp(0.0, 1.0), score, col, left.sum(1) >= net.SHOWER_MIN_GEV, other.clamp(min=0.0)


def book(rem, begun, S0, taken, col):
    """The state after a step that took `taken` (B, N) GeV with the target `col`: booked on the target first, the
    surplus on what else the hit holds in proportion. A true shower counts as begun (its rest is no new shower) when
    the step took at least SHOWER_MIN_GEV of it as the target, or when it has lost more than half of its energy
    (a soft photon swallowed by a step aimed at its neighbour)."""
    B = rem.shape[0]; rows = torch.arange(B, device=rem.device)
    rem = rem.clone()
    N = rem.shape[1]
    if rem.shape[-1] == N + 2:   # other event: the target "no shower" is no shower and OTHER together, booked on both in proportion
        none = (col == N)[:, None]
        aimed = rem[rows, :, col] + none * rem[:, :, N + 1]
        on_target = torch.minimum(taken, aimed)
        cut = 1.0 - on_target / aimed.clamp(min=1e-9)
        new_col = torch.where(none, rem[rows, :, col] * cut, rem[rows, :, col] - on_target)
        rem[:, :, N + 1] = torch.where(none, rem[:, :, N + 1] * cut, rem[:, :, N + 1])
        rem[rows, :, col] = new_col
    else:
        on_target = torch.minimum(taken, rem[rows, :, col])
        rem[rows, :, col] = rem[rows, :, col] - on_target
    rest = rem.sum(-1)
    keep = (1.0 - (taken - on_target) / rest.clamp(min=1e-9)).clamp(0.0, 1.0)
    rem = rem * keep.unsqueeze(-1)
    begun = begun | ((rem.sum(1) < 0.5 * S0) & (S0 > 0))
    hit_target = on_target.sum(1) >= net.SHOWER_MIN_GEV
    begun[rows[hit_target], col[hit_target]] = True
    return rem, begun


def teacher_state(tgt, en, pad, gen):
    """A state with a set of true showers taken completely (module docstring)."""
    rem, begun, S0 = start_state(tgt, en)
    B, N = en.shape
    S = S0[:, :N]
    is_shower = S > 0
    n_showers = is_shower.sum(1)
    rank = S.argsort(1, descending=True).argsort(1)            # 0 = the brightest
    k = (torch.rand(B, device=en.device, generator=gen) * (n_showers + 0.3)).floor().long()
    brightest = rank < k[:, None]
    random_set = torch.rand(B, N, device=en.device, generator=gen) < torch.rand(B, 1, device=en.device, generator=gen)
    taken = torch.where(torch.rand(B, 1, device=en.device, generator=gen) < 0.5, brightest, random_set) & is_shower
    rem[:, :, :N] = rem[:, :, :N] * (~taken)[:, None, :]
    begun[:, :N] = taken
    nothing = tgt[:, :, N] if tgt.shape[-1] == N + 1 else tgt[:, :, N] + tgt[:, :, N + 1]   # other event: no shower and OTHER, no shower's at all
    pure = (nothing >= 1.0 - 1e-6) & (torch.rand(B, 1, device=en.device, generator=gen) < 0.5)   # pure no-shower hits, gone in half of the states
    rem = rem * (~pure).unsqueeze(-1)
    return rem, begun, S0


def state_loss(model, feat, pad, xy, rem, begun, sum_weight, steal_weight, mask=False):
    left, t, y, col, valid, other = truth_of(rem, begun)
    with_other = getattr(model, "other_class", False)
    if with_other:
        logit, score, _, other_logit = model(feat, pad, xy, left, with_other=True)
    else:
        logit, score, _ = model(feat, pad, xy, left)
    f = torch.sigmoid(logit)
    ok = (~pad) * valid[:, None]
    w = left * ok
    N = rem.shape[1]
    masked = mask and rem.shape[-1] == N + 2   # --mask-other on a mixed file: the simulated part of the left energy only (module docstring)
    if masked:
        rows = torch.arange(rem.shape[0], device=rem.device)
        bg = rem[:, :, N + 1]
        left_sim = (left - bg).clamp(min=0.0)
        t = (rem[rows, :, col] / left_sim.clamp(min=1e-9)).clamp(0.0, 1.0) * (left_sim > 0)
        w = left_sim * ok
        anchor = left.argmax(1)
        sw = valid * (1.0 - bg[rows, anchor] / left[rows, anchor].clamp(min=1e-9)).clamp(0.0, 1.0)   # the weight of a state's score
    norm = w.sum().clamp(min=1e-9)
    frac_loss = (w * F.binary_cross_entropy_with_logits(logit, t, reduction="none")).sum() / norm
    sum_loss = (((f - t) * w).sum(1).abs()).sum() / norm
    # energy taken from OTHER true showers, beyond the target's own fraction: a merge of two photons is paid in full
    # even where a missed tail of the target would cancel it in the summed-energy term
    steal_loss = (other * (f - t).clamp(min=0.0) * ok).sum() / norm
    if masked:
        score_loss = (F.binary_cross_entropy_with_logits(score, y, reduction="none") * sw).sum() / sw.sum().clamp(min=1e-9)
    else:
        score_loss = (F.binary_cross_entropy_with_logits(score, y, reduction="none") * valid).sum() / valid.sum().clamp(min=1)
    total = frac_loss + sum_weight * sum_loss + steal_weight * steal_loss + 0.2 * score_loss
    if with_other:   # the other event's fraction of every hit's left energy, weighted by the energy left (as the fractions)
        t_other = (rem[:, :, -1] / left.clamp(min=1e-9)).clamp(0.0, 1.0)
        total = total + (w * F.binary_cross_entropy_with_logits(other_logit, t_other, reduction="none")).sum() / norm
    return total, frac_loss, sum_loss, score_loss, steal_loss


def own_steps(model, feat, pad, xy, tgt, en, steps):
    """The intact event after `steps` (B,) steps of the network's own answer, booked on the truth; with the loop's own
    rules (no step under SHOWER_MIN_GEV left; a step that takes under STUCK_GEV removes the anchor hit)."""
    rem, begun, S0 = start_state(tgt, en)
    rows = torch.arange(en.shape[0], device=en.device)
    with torch.no_grad():
        for s in range(int(steps.max())):
            left, _, _, col, _, _ = truth_of(rem, begun)
            go = (steps > s) & (left.sum(1) >= net.SHOWER_MIN_GEV)
            logit, _, anchor = model(feat, pad, xy, left)
            taken = left * torch.sigmoid(logit) * go[:, None]
            new_rem, new_begun = book(rem, begun, S0, taken, col)
            stuck = go & (taken.sum(1) < STUCK_GEV)
            new_rem[rows[stuck], anchor[stuck]] = 0.0
            rem = torch.where(go[:, None, None], new_rem, rem); begun = torch.where(go[:, None], new_begun, begun)
    return rem, begun, S0


def peel(step, en, pad, max_steps=MAX_STEPS, on_stuck=None):
    """The loop. step(left, active) -> fractions (B, N), score (B,), anchor (B,). Returns a list of (taken (B, N),
    score (B,), anchor (B,), active (B,)) per step. Hand rules: the stop at SHOWER_MIN_GEV left, MAX_STEPS, and
    STUCK_GEV. on_stuck(rows, hits): told which anchor hits were removed (the true-answer route keeps its books by it)."""
    left = en * (~pad)
    rows = torch.arange(en.shape[0], device=en.device)
    out = []
    for _ in range(max_steps):
        active = left.sum(1) >= net.SHOWER_MIN_GEV
        if not active.any():
            break
        frac, score, anchor = step(left, active)
        taken = left * frac * active[:, None]
        left = left - taken
        stuck = active & (taken.sum(1) < STUCK_GEV)
        left[rows[stuck], anchor[stuck]] = 0.0
        if on_stuck is not None and stuck.any():
            on_stuck(rows[stuck], anchor[stuck])
        out.append((taken, score, anchor, active))
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--data", type=Path, required=True)
    p.add_argument("--extra-train", type=Path, action="append", default=[])
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--epochs", type=int, default=12)
    p.add_argument("--plateau", action="store_true", help="open-ended: learning rate cut on a validation plateau, stop after the third cut (ecal_plateau.py); --epochs is the upper bound")
    p.add_argument("--batch", type=int, default=64)
    p.add_argument("--lr", type=float, default=1e-3)
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--d-model", type=int, default=64)
    p.add_argument("--layers", type=int, default=3)
    p.add_argument("--weight-decay", type=float, default=0.01)
    p.add_argument("--sum-weight", type=float, default=1.0)
    p.add_argument("--steal-weight", type=float, default=1.0, help="weight of the energy taken from other true showers (0 = off)")
    p.add_argument("--states", type=int, default=2, help="states per event and pass (1 halves the time of a pass: the one state is then the intact event or the other kind, in turn at random)")
    p.add_argument("--self-from-epoch", type=int, default=4, help="from this pass (counted from 0) on, the second state of half of the batches is the event after 1 to 3 steps of the network's own answer; negative = never")
    p.add_argument("--max-files", type=int, default=0)
    p.add_argument("--cpu", action="store_true")
    p.add_argument("--init", type=Path, default=None, help="start from the weights of a model.pt (default: from scratch)")
    p.add_argument("--hit-budget", type=float, default=0, help="batches of at most this many padded pair cells (events x largest hits^2), events bucketed by hit count; a larger event alone; a batch out of GPU memory is skipped and logged (0 = off)")
    p.add_argument("--max-hits", type=int, default=0, help="drop every event with more hits than this before batching, training and validation alike (0 = off)")
    p.add_argument("--hit-stats", action="store_true", help="print the hits per event of every split (quantiles, events above 200/400/800/1600) and exit")
    p.add_argument("--mask-other", action="store_true", help="mixed files with the background masked: the loss reads the simulated part only; the network of before")
    p.add_argument("--other-class", action="store_true", help="mixed files of 343 --mixed-with: the state's OTHER column and the per-hit OTHER logit")
    rt.add_args(p)
    a = p.parse_args()
    if a.real_term and not a.mask_other:
        raise SystemExit("--real-term needs --mask-other (the real hits carry weight 0 through it)")
    torch.manual_seed(a.seed); rng = random.Random(a.seed); np.random.seed(a.seed)
    device = "cuda" if torch.cuda.is_available() and not a.cpu else "cpu"
    if device == "cpu":
        torch.set_num_threads(3)
    gen = torch.Generator(device=device); gen.manual_seed(a.seed)
    paths = sorted(a.data.glob("*.npz"))[: a.max_files or None]
    extra = {pth for folder in a.extra_train for pth in sorted(folder.glob("*.npz"))}
    base_train.EXTRA_TRAIN.update(extra)
    files = [(net.load_npz(pth), pth) for pth in sorted(set(paths) | extra) if base_train.split_of(pth) != "test"]   # the test split is never opened
    files_sim, files_real = rt.split_files(files, a.real_term)   # without --real-term: files_sim is files, files_real empty
    if a.hit_stats or a.max_hits > 0:
        counts = base_train.hits_by_split(files, lambda pth, i, n: base_train.split_of(pth))
        if a.hit_stats:
            print(base_train.hit_stats_text(counts), flush=True); return
        base_train.MAX_HITS = a.max_hits   # 345's batches drop the events above it
        hits_line = base_train.max_hits_line(counts, a.max_hits); print(hits_line, flush=True)
    if a.hit_budget > 0:   # before any batch is built (the patch means too)
        base_train.HIT_BUDGET = a.hit_budget
    print(f"{len(files)} files, device {device}", flush=True)
    net.check_files(files, a.other_class, a.mask_other)
    config = dict(d_model=a.d_model, n_layers=a.layers, n_heads=4, d_ff=2 * a.d_model, dropout=0.0)
    if a.other_class:   # only then in the configuration: the stored recipes of before build the same network
        config["other_class"] = True
    model = PeelNet(**config).to(device)
    if a.init:
        result = model.load_state_dict(torch.load(a.init, map_location=device)["model"], strict=False)
        print("init:", result, flush=True)
        net.check_init(result, a.other_class)
    opt = torch.optim.AdamW(model.parameters(), lr=a.lr, weight_decay=a.weight_decay)
    sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, T_max=a.epochs)
    if a.plateau:
        sys.path.insert(0, str(kit_file("ecal_plateau.py").parent)); import ecal_plateau
        sched = ecal_plateau.PlateauStop(opt, a.lr)
    a.out.mkdir(parents=True, exist_ok=True)
    start, best = 0, float("inf")
    ckpt = a.out / "checkpoint.pt"
    if ckpt.exists():
        c = torch.load(ckpt, map_location=device)
        model.load_state_dict(c["model"]); opt.load_state_dict(c["opt"]); sched.load_state_dict(c["sched"]); start, best = c["epoch"] + 1, c["best"]
        print(f"resumed after epoch {c['epoch']}", flush=True)
    centre = getattr(model, "patch_centre", None)
    if centre is not None and centre.centre and float(centre.calls) == 0:   # 386 --patch-centre: the means of the patch inputs, fixed before the first step (not on a resumed run)
        model.train(); pgen = torch.Generator(device=device); pgen.manual_seed(a.seed + 1000)
        with torch.no_grad():
            for data, ev in base_train.batches(files_sim, "train", a.batch, True, random.Random(a.seed + 1000)):
                if float(centre.calls) >= centre.n_calls:
                    break
                feat, pad, xy, tgt, en = net.collate(data, ev, device)
                for rem, begun, _ in (start_state(tgt, en), teacher_state(tgt, en, pad, pgen)):   # the two kinds of state of the first passes, in equal parts
                    model(feat, pad, xy, truth_of(rem, begun)[0])
        print(f"patch means fixed over {int(centre.hits)} hits of {int(centre.calls)} calls: {float(centre.mean.min()):.3f} to {float(centre.mean.max()):.3f}", flush=True)
    log = open(a.out / "train.log", "a")
    if a.max_hits > 0:
        log.write(hits_line + "\n"); log.flush()
    if a.hit_budget > 0:
        base_train.HIT_BUDGET = a.hit_budget   # 345's batches build the batches by the budget
        line = base_train.budget_line(a.hit_budget, {s: base_train.batches(files, s, a.batch if s == "train" else 256, False, random.Random(0)) for s in ("train", "val")})
        print(line, flush=True); log.write(line + "\n"); log.flush()
    guard = base_train.OOMGuard(a.hit_budget > 0, log, device)
    if a.real_term:   # Phase 13: the real-label term on the real files (1083); the simulation batches run as before
        head = rt.load_head(a.real_head, device)
        set_line = rt.configure(a); print(set_line, flush=True); log.write(set_line + "\n"); log.flush()
        head_line = f"real-term on: {len(files_real)} real files, weight {a.real_weight:g}, shower head {a.real_head}"
        print(head_line, flush=True); log.write(head_line + "\n"); log.flush()

        def real_loss(data, ev, stats):
            """Peeling: each real photon is taken in the state where the photons of its event with a brighter centre hit
            are gone (their known parts of every hit removed: hit_own0); the step's taken energies left x sigmoid(fraction)
            go to the frozen head. A photon whose step anchors on a hit it does not own (own < 0.5) is left out."""
            feat, pad, xy, tgt, en = net.collate(data, ev, device)
            R = rt.RealBatch(data, ev, device)
            e_all, ok = rt.peel_taken(R, model, feat, pad, xy)
            c2, valid, rE, rp = rt.head_photons(R, e_all, head)
            valid = valid & ok
            stats.add(c2, valid, R, rE, rp)
            return rt.batch_loss(c2, valid, R, a.real_weight)
    if a.mask_other:
        header = net.mask_header(files, lambda d: "hit_other" in d, a)
        print(header, flush=True); log.write(header + "\n"); log.flush()
    for epoch in range(start, a.epochs):
        t0 = time.time(); model.train(); tot = np.zeros(4); n = 0; mtrain, mval = {}, {}; guard.start_epoch()
        own = a.self_from_epoch >= 0 and epoch >= a.self_from_epoch
        rtrain, rval = (rt.Stats(), rt.Stats()) if a.real_term else (None, None)
        for data, ev in base_train.batches(files, "train", a.batch, True, rng):
            if a.real_term and rt.is_real(data):   # a real batch: the real-label term alone (its hits have weight 0 in the state losses)
                loss = real_loss(data, ev, rtrain)
                opt.zero_grad(); loss.backward(); torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0); opt.step()
                continue
            guard.seen(ev)
            try:
                feat, pad, xy, tgt, en = net.collate(data, ev, device)
                if a.mask_other:   # the facts of the mask on the intact events (the states keep tgt and en as they are)
                    net.mask_other(tgt, en, pad, mtrain)
                for k_state in range(a.states):
                    if k_state == 0 and (a.states > 1 or rng.random() < 0.5):      # the intact event, as the loop meets it first (with --states 1: in half of the batches)
                        rem, begun, _ = start_state(tgt, en)
                    elif own and rng.random() < 0.5:
                        model.eval()
                        rem, begun, _ = own_steps(model, feat, pad, xy, tgt, en, torch.randint(1, 4, (len(ev),), device=device, generator=gen))
                        model.train()
                    else:
                        rem, begun, _ = teacher_state(tgt, en, pad, gen)
                    loss, fl, sl, cl, tl = state_loss(model, feat, pad, xy, rem, begun, a.sum_weight, a.steal_weight, a.mask_other)
                    opt.zero_grad(); loss.backward(); torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0); opt.step()
                    tot += np.array([fl.item(), sl.item(), cl.item(), tl.item()]) * len(ev); n += len(ev)
            except Exception as error:   # --hit-budget: a batch out of GPU memory is skipped (OOMGuard)
                if not guard.catches(error):
                    raise
                failed = True
            else:
                failed = False
            if failed:
                loss = rem = feat = tgt = en = None
                guard.skip(data, ev, model, opt, "training")
                continue
        sched.step()
        model.eval(); vt = np.zeros(4); vo = np.zeros(2); vn = 0
        vgen = torch.Generator(device=device); vgen.manual_seed(1234)   # the same validation states in every pass
        with torch.no_grad():
            for data, ev in base_train.batches(files_sim, "val", 256, False, rng):
                guard.seen(ev)
                try:
                    feat, pad, xy, tgt, en = net.collate(data, ev, device)
                    if a.mask_other:
                        net.mask_other(tgt, en, pad, mval)
                    for k_state in range(2):   # the intact event and a teacher state
                        rem, begun, _ = start_state(tgt, en) if k_state == 0 else teacher_state(tgt, en, pad, vgen)
                        loss, fl, sl, cl, tl = state_loss(model, feat, pad, xy, rem, begun, a.sum_weight, a.steal_weight, a.mask_other)
                        vt += np.array([loss.item(), fl.item(), sl.item(), cl.item()]) * len(ev) / 2
                    # the event after one or two steps of the network's own answer: the only place the score of a leftover is seen
                    rem, begun, _ = own_steps(model, feat, pad, xy, tgt, en, torch.randint(1, 3, (len(ev),), device=device, generator=vgen))
                    loss, fl, sl, cl, tl = state_loss(model, feat, pad, xy, rem, begun, a.sum_weight, a.steal_weight, a.mask_other)
                    vo += np.array([loss.item(), cl.item()]) * len(ev); vn += len(ev)
                except Exception as error:   # --hit-budget: a batch out of GPU memory is skipped (OOMGuard)
                    if not guard.catches(error):
                        raise
                    failed = True
                else:
                    failed = False
                if failed:
                    loss = rem = feat = tgt = en = None
                    guard.skip(data, ev, model, None, "validation")
                    continue
        vt /= max(vn, 1); vo /= max(vn, 1); tot /= max(n, 1)
        nopic = ""
        if getattr(model, "use_patch", False):   # 386: the intact events again with every hit given the average picture of its batch; equal losses = the patch branch is not used
            model.patch_centre.empty = True; et, ef, en_ = 0.0, 0.0, 0
            with torch.no_grad():
                for data, ev in base_train.batches(files_sim, "val", 256, False, rng):
                    feat, pad, xy, tgt, en = net.collate(data, ev, device)
                    rem, begun, _ = start_state(tgt, en)
                    model.patch_centre.empty = True; e_loss = state_loss(model, feat, pad, xy, rem, begun, a.sum_weight, a.steal_weight, a.mask_other)[1].item()
                    model.patch_centre.empty = False; f_loss = state_loss(model, feat, pad, xy, rem, begun, a.sum_weight, a.steal_weight, a.mask_other)[1].item()
                    et += e_loss * len(ev); ef += f_loss * len(ev); en_ += len(ev)
            model.patch_centre.empty = False
            nopic = f" val_intact {ef / max(en_, 1):.5f} val_intact_no_picture {et / max(en_, 1):.5f} {model.live_patch_units(feat, pad, xy, truth_of(rem, begun)[0])}"
        line = (f"epoch {epoch} train {tot[0]:.5f} val {vt[1]:.5f} events {n // a.states}/{vn} s {time.time() - t0:.0f} train_sum {tot[1]:.5f} val_sum {vt[2]:.5f} "
                f"train_score {tot[2]:.5f} val_score {vt[3]:.5f} train_steal {tot[3]:.5f} val_own {vo[0]:.5f} val_own_score {vo[1]:.5f} own_states {int(own)} "
                f"gpu_mem_gb {torch.cuda.max_memory_allocated() / 1e9 if device == 'cuda' else 0:.2f}{nopic}")
        if a.mask_other:
            line += net.mask_text(mtrain, mval)
        line += guard.text()
        chosen = float(vt[0] + vo[0])   # the training's own quantity on the intact and teacher states plus on the states after own steps
        if a.real_term:   # the real validation photons, apart; the chosen quantity adds them with their weight
            with torch.no_grad():
                for data, ev in base_train.batches(files_real, "val", 256, False, rng):
                    real_loss(data, ev, rval)
            chosen = chosen + a.real_weight * rval.mean_c2() if a.real_chosen == "sum" else chosen
            line += rtrain.text("train") + rval.text("val") + f" val_chosen {chosen:.5f}"
        print(line, flush=True); log.write(line + "\n"); log.flush()
        best = min(best, chosen)
        # model.pt is the last pass: a "best" pass before the own-step states begin would never have met its own leftovers
        torch.save({"model": model.state_dict(), "config": config, "epoch": epoch, "val": chosen}, a.out / "model.pt")
        if a.plateau and epoch >= a.self_from_epoch:   # before it the own-step term is 0, so earlier epochs would set a best no later epoch can reach
            sched.observe(epoch, chosen); log.write(sched.status(epoch) + "\n"); log.flush(); print(sched.status(epoch), flush=True)
        torch.save({"model": model.state_dict(), "opt": opt.state_dict(), "sched": sched.state_dict(), "epoch": epoch, "best": best}, ckpt)
        if a.plateau and epoch >= a.self_from_epoch and sched.done(epoch):
            print(f"plateau stop after epoch {epoch}", flush=True); log.write(f"plateau stop after epoch {epoch}\n"); log.flush(); break
    guard.end()
    (a.out / "config.json").write_text(json.dumps({**config, "epochs": a.epochs, "lr": a.lr, "batch": a.batch, "seed": a.seed, "sum_weight": a.sum_weight, "steal_weight": a.steal_weight, "states": a.states,
                                                   "self_from_epoch": a.self_from_epoch, **({"init": str(a.init)} if a.init else {}), **({"mask_other": True} if a.mask_other else {}), **({"real_term": True, "real_weight": a.real_weight, "real_chosen": a.real_chosen, "real_cap": a.real_cap, "real_offset_ecal": a.real_offset_ecal, "real_offset_fcal": a.real_offset_fcal, "real_head": str(a.real_head), "real_files": len(files_real)} if a.real_term else {}), "data": str(a.data), "extra_train": [str(f) for f in a.extra_train], "files": len(files), "best_val": best}, indent=1))


if __name__ == "__main__":
    main()
