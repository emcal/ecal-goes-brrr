#!/usr/bin/env python
"""Local-contrast variants of the one-detector network (Phase 7 variant campaign, package W1): one class with three
switches on the base network of 344 (od3p: second pass, summed-energy term). Everything of 344 is re-exported, with
OneDetNet replaced, so 345-style training, 347 and 355 run with this module in place of 344.

  bias     (v-bias)    distance-aware attention: a learned bias per attention head, b(dx, dy, dist, ln(dist + 0.5)) of
                       the vector from hit i to hit j in cm, from one small MLP (4 -> 16 -> heads) shared by all
                       encoder layers and the second pass's layer, added to the attention logits. Its output layer
                       starts at zero: the network starts as the base.
  patch    (v-patch)   every hit gets a 7 x 7 patch of fixed 2 cm bins centred on its block centre (+-7 cm), 3 channels:
                       energy  the energy of the event's hits under the bin by overlap area (E_block x overlap / block area),
                       cover   the fraction of the bin covered by blocks of the calorimeter (0 in the beam hole, beyond
                               the rim, in a gap; 1 under a block that gave no hit),
                       size    the overlap-weighted size of the blocks under the bin, in units of 4 cm.
                       147 numbers -> MLP (147 -> 128 -> d) -> added to the hit embedding. No bin knows crystal from
                       glass except through the size channel. Computed on the GPU inside forward: cover and size are a
                       table per block (built once from 361_w1_blocks.csv, kept in the weights file), the energy
                       channel is one product of x overlaps and y overlaps per batch.
  scalars  (v-scalars) five HAND-MADE local numbers per hit, from the hits whose blocks touch its block (343's touch
                       rule: squares closer than TOUCH_GAP_CM): the fraction of touching hits with a higher energy
                       density (E / block area), a flag "no touching hit has more energy", ln(1 + their summed
                       energy / 10 MeV) / 4, their count / 8, ln(largest touching energy / own energy) clipped to
                       +-4 (-4 without a touching hit). MLP (5 -> 32 -> d) -> added to the hit embedding.
Second forms, after the outside assessment (phase7/external-reviews/variant-w1.md), each behind its own switch so that
runs of the first forms stay reproducible:
  bias_per_layer  (with bias)     the 4 -> 16 trunk is kept, but every encoder layer and the second pass's layer has
                       its own output 16 -> heads (one distance profile per layer; the first form shares one over all
                       layers), without the constant per head (it cancels in the softmax of the attention).
  scalar_density  (with scalars)  the flag and the ratio use the energy density too: "no touching hit has a higher
                       energy density" and ln(largest touching density / own density) clipped to +-4 and divided by 4
                       (-1 without a touching hit). In the first form they compare energies, which sets a crystal
                       beside a glass block of 3.7 times its area at a disadvantage, and the ratio spans +-4.
Third form, after the finding of batch p7-6 (in every trained patch network 1 to 7 of the 128 units of the
patch branch were alive, and in the peeling network of 386 none):
  patch_centre  (with patch)  every one of the patch's inputs has its mean over training hits subtracted before the
                       first layer. The inputs are all positive (mean 0.5 over 147 numbers), so a small common step of
                       the first layer's weights moves every unit's input by the same large amount; in the first 50
                       training steps that switched all units off together, and a unit that is off for every hit gets
                       no gradient again. The means are taken over the hits of CENTRE_FORWARDS training batches before
                       the first optimiser step and are fixed from then on; they are kept in the weights file.
Fourth form, an idea of 2026-11-29 ("the cluster found earlier as an input of the network"):
  rounds  (with passes=2)  the second pass becomes a loop. The base answers twice: the second time every hit is told
                       how much energy the first answer gave it as a centre. With rounds = R the network answers R
                       times; before every answer after the first, the hits are told the showers of the answer before,
                       the same layer (the second pass's) runs on the running state, and the same pointer head answers.
                       One set of weights for every round; a loss on every answer. rounds = 2 is the base.
  rounds_anchor (with rounds)  every round starts again from the encoder's output plus what the hits are told (the
                       base's second pass applied to the latest answer); without it the layer runs on the state the
                       round before left (the outside assessment's worry: that state may drift from the hit features).
  told_rich (with passes=2)  what a hit is told of the found showers, beside the base's two numbers (the energy it
                       collected as a centre, and that energy against its own): the part of its energy it gave to no
                       shower, its largest share, the share-weighted energy of the showers it gave to, the
                       share-weighted vector to their centre hits in units of 8 cm, and the entropy of its shares
                       (after the outside assessment: smooth numbers in place of a hard pick of one centre, which jumps
                       at a tie and says nothing of a second centre; no threshold flag).
                       Through its own zero-initialised layer, so the untrained network is the base.
The added branches end in zero-initialised layers, so with any switch on the untrained network equals the base one and
od3p's weights load into it (same parameter names as torch's encoder layer).

The encoder layer is written by hand (pre-norm, as torch's with norm_first=True) on
torch.nn.functional.scaled_dot_product_attention with a float mask (B, heads, N, N): the bias plus -1e9 on padded
keys (-inf since the second forms; the same numbers in float32). A padded row keeps finite values (it attends to the real hits; 344's collate gives every event one hit).
"""
import copy
import importlib.util
from pathlib import Path

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

HERE = Path(__file__).resolve().parent
import sys as _sys; _sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from kitpaths import kit_file  # noqa: E402  the kit's scripts sit in several folders; kit_file finds a sibling by name
_spec = importlib.util.spec_from_file_location("onedet", kit_file("344_onedet_net.py"))
base = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(base)
globals().update({k: v for k, v in vars(base).items() if not k.startswith("__")})   # collate, losses, assembly, shower head: 344's

BLOCKS_CSV = kit_file("361_w1_blocks.csv")   # x, y, size of every block in the frame of the hits
PATCH_BINS = 7          # bins per side
PATCH_BIN_CM = 2.0      # bin size, one number for the whole face
ENERGY_UNIT_GEV = 0.01  # energies enter as ln(1 + E / 10 MeV) / 4
CENTRE_FORWARDS = 200   # training calls whose hits set the means of patch_centre
TOUCH_GAP_CM = 0.3      # 343's: two blocks touch when their squares come this close
N_SCALARS = 5
N_TOLD_RICH = 6            # told_rich: numbers a hit is told of the found showers beside the base's two


def overlap_1d(centres, block_x, block_size):
    """Overlap length (cm) of the PATCH_BINS bins around each centre with each block, along one axis.
    centres (..., n), block_x (..., m), block_size (..., m) -> (..., n, PATCH_BINS, m)."""
    off = (torch.arange(PATCH_BINS, device=centres.device, dtype=centres.dtype) - (PATCH_BINS - 1) / 2) * PATCH_BIN_CM
    c = centres.unsqueeze(-1).unsqueeze(-1) + off.view(-1, 1)            # (..., n, 7, 1) bin centres
    bx = block_x.unsqueeze(-2).unsqueeze(-2); half = 0.5 * block_size.unsqueeze(-2).unsqueeze(-2)   # (..., 1, 1, m)
    return (torch.minimum(c + PATCH_BIN_CM / 2, bx + half) - torch.maximum(c - PATCH_BIN_CM / 2, bx - half)).clamp(min=0.0)


def block_table(csv_path=BLOCKS_CSV):
    """(block x, y (n, 2); per block the cover and size channels of its patch (n, 49, 2)) from the block list."""
    b = torch.from_numpy(np.loadtxt(csv_path, delimiter=",", skiprows=3, dtype=np.float32))
    x, y, s = b[:, 0], b[:, 1], b[:, 2]
    chans = []
    for i in range(0, len(b), 256):
        ox = overlap_1d(x[i:i + 256], x, s); oy = overlap_1d(y[i:i + 256], y, s)     # (n, 7, m)
        area = torch.einsum("nkj,nlj->nlk", ox, oy)                                   # (n, y bin, x bin) cm^2 covered
        size = torch.einsum("nkj,nlj,j->nlk", ox, oy, s) / area.clamp(min=1e-6)
        chans.append(torch.stack([(area / PATCH_BIN_CM ** 2).clamp(max=1.0), size / 4.0], -1).flatten(1, 2))
    return b[:, :2].clone(), torch.cat(chans)


class Attention(nn.Module):
    """Multi-head self-attention with the parameter names of torch.nn.MultiheadAttention and an additive float mask."""

    def __init__(self, d, heads):
        super().__init__()
        self.heads = heads
        self.in_proj_weight = nn.Parameter(torch.empty(3 * d, d)); self.in_proj_bias = nn.Parameter(torch.zeros(3 * d))
        self.out_proj = nn.Linear(d, d)
        nn.init.xavier_uniform_(self.in_proj_weight); nn.init.zeros_(self.out_proj.bias)   # torch's initialisation

    def forward(self, x, mask):
        B, N, d = x.shape
        q, k, v = (t.view(B, N, self.heads, d // self.heads).transpose(1, 2) for t in F.linear(x, self.in_proj_weight, self.in_proj_bias).chunk(3, -1))
        return self.out_proj(F.scaled_dot_product_attention(q, k, v, attn_mask=mask).transpose(1, 2).reshape(B, N, d))


class Layer(nn.Module):
    """Pre-norm encoder layer (torch.nn.TransformerEncoderLayer with norm_first=True, relu, no dropout), same names."""

    def __init__(self, d, heads, d_ff):
        super().__init__()
        self.self_attn = Attention(d, heads)
        self.linear1 = nn.Linear(d, d_ff); self.linear2 = nn.Linear(d_ff, d)
        self.norm1 = nn.LayerNorm(d); self.norm2 = nn.LayerNorm(d)

    def forward(self, x, mask):
        x = x + self.self_attn(self.norm1(x), mask)
        return x + self.linear2(F.relu(self.linear1(self.norm2(x))))


class Encoder(nn.Module):
    def __init__(self, d, heads, d_ff, n_layers):
        super().__init__()
        layer = Layer(d, heads, d_ff)
        self.layers = nn.ModuleList([copy.deepcopy(layer) for _ in range(n_layers)])   # as torch.nn.TransformerEncoder: the layers start as copies of one


class PatchCentre(nn.Module):
    """The fixed mean of every patch input over training hits (patch_centre). __call__ subtracts it; while the owner
    is in training mode, the first CENTRE_FORWARDS calls add their hits to the mean. The trainers (362, 365) make
    those calls on training batches before the first optimiser step, so the reference is fixed from step 0 on. With
    empty = True every hit gets the average picture instead of its own (a check: what the network answers without the
    picture's information)."""

    def __init__(self, n_inputs, centre):
        super().__init__()
        self.centre, self.empty, self.n_calls = centre, False, CENTRE_FORWARDS
        if centre:
            self.register_buffer("mean", torch.zeros(n_inputs)); self.register_buffer("hits", torch.zeros(())); self.register_buffer("calls", torch.zeros(()))

    @torch.no_grad()
    def forward(self, x, pad):
        real = ~pad
        if self.centre:
            if self.training and self.calls < CENTRE_FORWARDS:
                rows = x[real]
                self.mean.copy_((self.mean * self.hits + rows.sum(0)) / (self.hits + len(rows)).clamp(min=1)); self.hits += len(rows); self.calls += 1
            x = x - self.mean
        if self.empty:   # centred: the fixed training mean (zero after centring), the same for every batch; otherwise the batch's average picture
            x = torch.zeros_like(x) if self.centre else x[real].mean(0).expand_as(x)
        return x * real.unsqueeze(-1)


def zero_last(seq):
    nn.init.zeros_(seq[-1].weight)
    if seq[-1].bias is not None:
        nn.init.zeros_(seq[-1].bias)
    return seq


class OneDetNet(nn.Module):
    """344.OneDetNet (same arguments, same call, same parameter names) with the switches bias, patch, scalars."""

    def __init__(self, d_model=64, n_layers=3, n_heads=4, d_ff=128, dropout=0.0, radius_cm=base.POINTER_RADIUS_CM, passes=1,
                 bias=False, patch=False, scalars=False, bias_per_layer=False, scalar_density=False, patch_centre=False, rounds=0, told_rich=False, rounds_anchor=False,
                 other_class=False):
        super().__init__()
        self.other_class = other_class   # 344's other-event column after "no shower"
        assert dropout == 0.0, "the hand-written layer has no dropout (the base trains without)"
        assert patch or not patch_centre, "patch_centre is a form of the patch"
        assert passes == 2 or (rounds == 0 and not told_rich), "rounds and told_rich are forms of the second pass"
        assert rounds == 0 or rounds >= 2, "rounds counts the answers: 2 is the base's two passes"
        self.rounds, self.told_rich, self.rounds_anchor = rounds, told_rich, rounds_anchor
        self.radius_cm, self.passes, self.n_heads = radius_cm, passes, n_heads
        self.use_bias, self.use_patch, self.use_scalars = bias, patch, scalars
        self.bias_per_layer, self.scalar_density = bias_per_layer, scalar_density
        self.n_attn = n_layers + (passes == 2)   # attention layers: the encoder's and the second pass's
        if passes == 2:
            self.feedback = nn.Linear(2, d_model)
            self.refine = Layer(d_model, n_heads, d_ff)
            self.norm2 = nn.LayerNorm(d_model)
            if told_rich:
                self.feedback_rich = nn.Linear(N_TOLD_RICH, d_model)
                nn.init.zeros_(self.feedback_rich.weight); nn.init.zeros_(self.feedback_rich.bias)
        self.embed = nn.Linear(base.N_FEAT, d_model)
        self.encoder = Encoder(d_model, n_heads, d_ff, n_layers)
        self.norm = nn.LayerNorm(d_model)
        self.from_hit = nn.Linear(d_model, d_model)
        self.from_centre = nn.Linear(d_model, d_model, bias=False)
        self.from_geo = nn.Linear(3, d_model, bias=False)
        self.pair_out = nn.Sequential(nn.ReLU(), nn.Linear(d_model, 1))
        self.none_head = nn.Linear(d_model, 1)
        if bias:
            out = nn.Linear(16, self.n_attn * n_heads, bias=False) if bias_per_layer else nn.Linear(16, n_heads)
            self.attn_bias = zero_last(nn.Sequential(nn.Linear(4, 16), nn.ReLU(), out))
        if patch:
            block_xy, block_patch = block_table()
            self.register_buffer("block_xy", block_xy); self.register_buffer("block_patch", block_patch)
            self.patch_net = zero_last(nn.Sequential(nn.Linear(3 * PATCH_BINS ** 2, 128), nn.ReLU(), nn.Linear(128, d_model)))
            self.patch_centre = PatchCentre(3 * PATCH_BINS ** 2, patch_centre)   # without patch_centre: no state, the picture as before
        if scalars:
            self.scalar_net = zero_last(nn.Sequential(nn.Linear(N_SCALARS, 32), nn.ReLU(), nn.Linear(32, d_model)))
        if other_class:   # created last, so the random draws of a fresh network stay the same for the parts of before
            self.other_head = base.zero_other(nn.Linear(d_model, 1))

    @torch.no_grad()
    def patches(self, xy, size, energy, pad):
        """(B, N, 147): per hit the 7 x 7 bins x (energy, cover, size). xy cm, size cm, energy GeV (0 on padding)."""
        B, N, _ = xy.shape
        ox = overlap_1d(xy[..., 0], xy[..., 0], size); oy = overlap_1d(xy[..., 1], xy[..., 1], size)    # (B, i, 7, j)
        e_bin = torch.einsum("bikj,bilj,bj->bilk", ox, oy, energy / size.clamp(min=1e-3) ** 2)          # (B, i, y bin, x bin) GeV
        block = torch.cdist(xy.reshape(-1, 2), self.block_xy).argmin(1)                                 # the block a hit sits in
        static = self.block_patch[block].view(B, N, PATCH_BINS ** 2, 2)
        out = torch.cat([torch.log1p(e_bin / ENERGY_UNIT_GEV).reshape(B, N, -1, 1) / 4.0, static], -1).flatten(2)
        return self.patch_centre(out, pad)

    @torch.no_grad()
    def local_scalars(self, xy, size, energy, pad):
        """(B, N, 5): the hand-made numbers of the module text, from the touching hits of every hit."""
        reach = 0.5 * (size.unsqueeze(1) + size.unsqueeze(2)) + TOUCH_GAP_CM
        real = ~pad
        touch = ((xy.unsqueeze(1) - xy.unsqueeze(2)).abs() <= reach.unsqueeze(-1)).all(-1) & real.unsqueeze(1) & real.unsqueeze(2)
        touch &= ~torch.eye(xy.shape[1], dtype=torch.bool, device=xy.device)
        t = touch.float(); count = t.sum(-1)
        dens = energy / size.clamp(min=1e-3) ** 2
        higher = (t * (dens.unsqueeze(1) > dens.unsqueeze(2))).sum(-1) / count.clamp(min=1.0)
        own = dens if self.scalar_density else energy                              # what the flag and the ratio compare
        e_max = (t * own.unsqueeze(1)).max(-1).values
        ratio = torch.where(count > 0, torch.log(e_max.clamp(min=1e-6) / own.clamp(min=1e-6)).clamp(-4.0, 4.0), torch.full_like(count, -4.0))
        if self.scalar_density:
            ratio = ratio / 4.0
        out = torch.stack([higher, (e_max <= own).float(), torch.log1p((t * energy.unsqueeze(1)).sum(-1) / ENERGY_UNIT_GEV) / 4.0, count / 8.0, ratio], -1)
        return out * real.unsqueeze(-1)

    def forward(self, feat, pad, xy, all_passes=False):
        """As 344.OneDetNet.forward: log-shares (B, N, N + 1) (other_class: N + 2, the last OTHER), or the list of the passes."""
        delta_cm = xy.unsqueeze(1) - xy.unsqueeze(2)                              # (B, i, j, 2): from hit i to hit j
        dist_cm = delta_cm.norm(dim=-1, keepdim=True)
        geo = self.from_geo(torch.cat([delta_cm, dist_cm], -1) / base.GEO_SCALE_CM)
        allowed = (dist_cm.squeeze(-1) <= self.radius_cm) & ~pad.unsqueeze(1)
        B, N = pad.shape
        keys = torch.zeros(B, 1, 1, N, device=xy.device, dtype=geo.dtype).masked_fill(pad[:, None, None, :], float("-inf"))   # padded keys
        masks = [keys.expand(-1, self.n_heads, N, -1)] * self.n_attn                # one float mask (B, heads, N, N) per attention layer
        if self.use_bias:
            b = self.attn_bias(torch.cat([delta_cm / 4.0, dist_cm / 4.0, torch.log(dist_cm + 0.5)], -1))       # (B, i, j, heads [x layers])
            b = b.view(B, N, N, -1, self.n_heads).permute(3, 0, 4, 1, 2)                                     # (layers or 1, B, heads, i, j)
            masks = [b[k if self.bias_per_layer else 0] + keys for k in range(self.n_attn)]

        def answer(h):
            scores = self.pair_out(self.from_hit(h).unsqueeze(2) + self.from_centre(h).unsqueeze(1) + geo).squeeze(-1)
            extra = [self.none_head(h)] + ([self.other_head(h)] if self.other_class else [])
            return torch.log_softmax(torch.cat([scores.masked_fill(~allowed, float("-inf"))] + extra, dim=-1), dim=-1)

        energy = feat[..., 2].exp() * (~pad)                                      # hit energy, GeV (feature 2 is ln E)
        size = feat[..., 5] * 4.0 + pad * 4.0                                     # block size, cm (padding: any positive number)
        h = self.embed(feat)
        if self.use_patch:
            h = h + self.patch_net(self.patches(xy, size, energy, pad))
        if self.use_scalars:
            h = h + self.scalar_net(self.local_scalars(xy, size, energy, pad))
        for layer, mask in zip(self.encoder.layers, masks):
            h = layer(h, mask)
        first = answer(self.norm(h))
        if self.passes == 1:
            return [first] if all_passes else first

        def told_of(ans):
            """What every hit is told of the showers of the answer before: (B, N, d)."""
            S = (ans[..., :N].exp() * energy.unsqueeze(-1)).sum(1)                # (B, j): energy given to centre j by that answer (centres only, never OTHER)
            told = self.feedback(torch.stack([torch.log1p(S / base.SHOWER_MIN_GEV), S / (S + energy + 1e-6)], -1))
            if self.told_rich:
                p = ans[..., :N].exp()                                            # (B, i, j): share of hit i to centre j
                to_showers = torch.einsum("bij,bijc->bic", p, delta_cm) / base.GEO_SCALE_CM   # share-weighted vector from hit i to its centres
                own = ans[..., :N + 1] if self.other_class else ans               # centres and "no shower" (other_class: OTHER left out; the whole tensor otherwise, the sums of before bit for bit)
                spread = -(own.exp() * own.clamp(min=-30.0)).sum(-1) / 3.0        # entropy of the hit's shares ("no shower" included): 0 = one owner
                rich = torch.stack([ans[..., N].exp(), p.max(-1).values, torch.log1p((p * S.unsqueeze(1)).sum(-1) / base.SHOWER_MIN_GEV),
                                    to_showers[..., 0], to_showers[..., 1], spread], -1)
                told = told + self.feedback_rich(rich * (~pad).unsqueeze(-1))
            return told

        outs, state = [first], h
        for _ in range(max(self.rounds, 2) - 1):                                  # rounds 0 or 2: the base's second pass, once
            state = self.refine((h if self.rounds_anchor else state) + told_of(outs[-1]), masks[-1])
            outs.append(answer(self.norm2(state)))
        return outs if all_passes else outs[-1]
