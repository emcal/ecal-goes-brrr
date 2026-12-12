#!/usr/bin/env python
"""Variant v-peelbp of Phase 7 (batch p7-6): the peeling form of 365_train_peel.py with the local input of
361_w1_local_net.py. Two screened changes at two different steps, put together and nothing else:

  answer form   peeling, exactly as 365: the state, the truth of a state, the loss, the loop, the training states
  input         the two switches of v-biaspatch, the same for every hit of the calorimeter:
    bias   every attention layer of the encoder gets an additive term per pair of hits and per head, an MLP of the
           pair's offset (dx, dy, distance, ln distance), its last layer starting at zero (361, --bias --bias-per-layer)
    patch  every hit gets the 7 x 7 picture of 2 cm bins around its block centre (361: energy by overlap area, cover,
           block size). The peeling network knows two energies of a hit, the measured one and the one still left in
           this state, so the picture carries both: 4 channels (energy, energy left, cover, size), 196 numbers ->
           MLP (196 -> 128 -> d) added to the hit embedding, its last layer starting at zero.
No bin, no pair term and no step knows crystal from glass except through the block size, a property of the block.

The network class is here; the training is 365's main with this class in place of PeelNet (all arguments of 365).
--no-bias and --no-patch switch one input off (with both off the network is 365's with 361's hand-written layers).
--other-class, --mask-other, --init, --max-hits and --hit-stats are 365's (the per-hit OTHER logit, mixed files of 343 --mixed-with).
--patch-centre: the patch inputs minus their fixed means over training hits (361's third form). Without it the
patch branch of this network switches off in the first 50 training steps and stays off: the runs of batch p7-6 named
v-peelbp were, in effect, peeling with the distance bias alone.
model.pt holds the weights and 365's configuration; which switches are on is read from the weights' names
(387_infer_peel_local.py).

  python kit/train/386_train_peel_local.py --data <folder of 343 files> [--extra-train <folder> ...] --out <run dir> --epochs 36 --seed 1
"""
import importlib.util
import json
import sys
from pathlib import Path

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


pl = load("train_peel", "365_train_peel.py")
local = load("local_net", "361_w1_local_net.py")
net = pl.net
N_CHANNELS = 4   # energy, energy left, cover, size


class PeelLocalNet(nn.Module):
    """365.PeelNet (same call, same answer) with 361's attention bias and patch. Parameter names of 365 where the part is 365's."""

    def __init__(self, d_model=64, n_layers=3, n_heads=4, d_ff=128, dropout=0.0, bias=True, patch=True, patch_centre=False, other_class=False):
        super().__init__()
        assert dropout == 0.0, "the hand-written layer of 361 has no dropout (365 trains without)"
        self.n_heads, self.n_layers, self.use_bias, self.use_patch = n_heads, n_layers, bias, patch
        self._kept = {}
        self.embed = nn.Linear(net.N_FEAT + pl.N_STATE, d_model)
        self.encoder = local.Encoder(d_model, n_heads, d_ff, n_layers)
        self.norm = nn.LayerNorm(d_model)
        self.from_hit = nn.Linear(d_model, d_model)
        self.from_anchor = nn.Linear(d_model, d_model, bias=False)
        self.from_geo = nn.Linear(3, d_model, bias=False)
        self.frac_out = nn.Sequential(nn.ReLU(), nn.Linear(d_model, 1))
        self.score_out = nn.Sequential(nn.Linear(2 * d_model, d_model), nn.ReLU(), nn.Linear(d_model, 1))
        if bias:
            self.attn_bias = local.zero_last(nn.Sequential(nn.Linear(4, 16), nn.ReLU(), nn.Linear(16, n_layers * n_heads, bias=False)))
        if patch:
            block_xy, block_patch = local.block_table()
            self.register_buffer("block_xy", block_xy); self.register_buffer("block_patch", block_patch)
            self.patch_net = local.zero_last(nn.Sequential(nn.Linear(N_CHANNELS * local.PATCH_BINS ** 2, 128), nn.ReLU(), nn.Linear(128, d_model)))
            self.patch_centre = local.PatchCentre(N_CHANNELS * local.PATCH_BINS ** 2, patch_centre)   # 361: the inputs minus their fixed means
        self.other_class = other_class
        if other_class:   # 365's per-hit OTHER logit, created last so the random draws of the parts of before stay the same
            self.other_head = net.zero_other(nn.Linear(d_model, 1))

    def kept(self, name, xy, make):
        """A quantity that depends on the event's hits only, the same in every step of the loop: computed once per
        batch at inference (the loop calls the network with the same xy tensor in every step), every time in training."""
        if self.training:
            return make()
        if self._kept.get("xy") is not xy:
            self._kept = {"xy": xy}
        if name not in self._kept:
            self._kept[name] = make()
        return self._kept[name]

    @torch.no_grad()
    def patches(self, xy, size, energy, left, pad):
        """(B, N, 196): per hit the 7 x 7 bins x (energy, energy left, cover, size). xy cm, size cm, energies GeV (0 on padding)."""
        B, N, _ = xy.shape
        ox, oy = self.kept("overlaps", xy, lambda: (local.overlap_1d(xy[..., 0], xy[..., 0], size), local.overlap_1d(xy[..., 1], xy[..., 1], size)))   # (B, i, 7, j) cm
        dens = torch.stack([energy, left], 1) / size.clamp(min=1e-3).unsqueeze(1) ** 2                             # (B, 2, j) GeV / cm^2
        e_bin = torch.einsum("bikj,bilcj->bilkc", ox, torch.einsum("bilj,bcj->bilcj", oy, dens))                   # (B, i, y bin, x bin, 2) GeV
        static = self.kept("static", xy, lambda: self.block_patch[torch.cdist(xy.reshape(-1, 2), self.block_xy).argmin(1)].view(B, N, local.PATCH_BINS ** 2, 2))   # by the block a hit sits in
        out = torch.cat([torch.log1p(e_bin / local.ENERGY_UNIT_GEV).reshape(B, N, -1, 2) / 4.0, static], -1).flatten(2)
        return self.patch_centre(out, pad)

    @torch.no_grad()
    def live_patch_units(self, feat, pad, xy, left):
        """For the log: units of the patch branch that are on for at least one hit of this batch (of 128), and the fraction of (hit, unit) pairs that are on."""
        energy = feat[..., 2].exp() * (~pad)
        pre = self.patch_net[0](self.patches(xy, feat[..., 5] * 4.0 + pad * 4.0, energy, left * (~pad), pad))[~pad]
        return f"patch_units_live {int((pre > 0).any(0).sum())} patch_units_active {float((pre > 0).float().mean()):.3f}"

    def pair_bias(self, xy, B, N):
        delta_cm = xy.unsqueeze(1) - xy.unsqueeze(2)                              # (B, i, j, 2): from hit i to hit j
        dist_cm = delta_cm.norm(dim=-1, keepdim=True)
        b = self.attn_bias(torch.cat([delta_cm / 4.0, dist_cm / 4.0, torch.log(dist_cm + 0.5)], -1))        # (B, i, j, layers x heads)
        return b.view(B, N, N, self.n_layers, self.n_heads).permute(3, 0, 4, 1, 2)                          # (layers, B, heads, i, j)

    def forward(self, feat, pad, xy, left, with_other=False):
        """As 365.PeelNet.forward: logits of the fractions (B, N), logit of the score (B,), the anchor index (B,); with_other
        (other_class) also the logits of the other event's fraction of every hit's left energy (B, N)."""
        left = left * (~pad)
        B, N = pad.shape
        anchor = left.argmax(1)
        rows = torch.arange(B, device=feat.device)
        delta = (xy - xy[rows, anchor][:, None]) / net.GEO_SCALE_CM
        geo = torch.cat([delta, delta.norm(dim=-1, keepdim=True)], -1)
        energy = feat[..., 2].exp() * (~pad)
        total = left.sum(1, keepdim=True)
        state = torch.stack([(left + pl.LEFT_FLOOR_GEV).log(), left / (energy + 1e-6), F.one_hot(anchor, N).float(),
                             (left[rows, anchor][:, None] + pl.LEFT_FLOOR_GEV).log().expand_as(left), (total + pl.LEFT_FLOOR_GEV).log().expand_as(left)], -1)
        h = self.embed(torch.cat([feat, state, geo], -1))
        if self.use_patch:
            size = feat[..., 5] * 4.0 + pad * 4.0                                 # block size, cm (padding: any positive number)
            h = h + self.patch_net(self.patches(xy, size, energy, left, pad))
        keys = torch.zeros(B, 1, 1, N, device=xy.device, dtype=h.dtype).masked_fill(pad[:, None, None, :], float("-inf"))   # padded keys
        masks = [keys.expand(-1, self.n_heads, N, -1)] * self.n_layers
        if self.use_bias:
            b = self.kept("bias", xy, lambda: self.pair_bias(xy, B, N))             # the pair term does not depend on the state
            masks = [b[k] + keys for k in range(self.n_layers)]
        for layer, mask in zip(self.encoder.layers, masks):
            h = layer(h, mask)
        h = self.norm(h)
        ha = h[rows, anchor]
        frac = self.frac_out(self.from_hit(h) + self.from_anchor(ha)[:, None] + self.from_geo(geo)).squeeze(-1)
        w = (left / total.clamp(min=1e-9)).unsqueeze(-1)
        score = self.score_out(torch.cat([ha, (h * w).sum(1)], -1)).squeeze(-1)
        if with_other:
            return frac.masked_fill(pad, -30.0), score, anchor, self.other_head(h).squeeze(-1).masked_fill(pad, -30.0)
        return frac.masked_fill(pad, -30.0), score, anchor


def switches_of(state_dict):
    """Which inputs a saved network has, from the names of its weights."""
    return dict(bias="attn_bias.0.weight" in state_dict, patch="patch_net.0.weight" in state_dict, patch_centre="patch_centre.mean" in state_dict)


if __name__ == "__main__":
    flags = dict(bias="--no-bias" not in sys.argv, patch="--no-patch" not in sys.argv, patch_centre="--patch-centre" in sys.argv)
    sys.argv = [a for a in sys.argv if a not in ("--no-bias", "--no-patch", "--patch-centre")]
    print(f"peeling with the local input: {flags}", flush=True)
    pl.PeelNet = lambda **config: PeelLocalNet(**config, **flags)
    pl.main()
    cfg = Path(sys.argv[sys.argv.index("--out") + 1]) / "config.json"   # 365 wrote it; the switches are added for the record
    cfg.write_text(json.dumps({**json.loads(cfg.read_text()), **flags, "network": "386 PeelLocalNet"}, indent=1))
