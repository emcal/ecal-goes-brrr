#!/usr/bin/env python
"""Train a local-contrast variant of the one-detector network (361_w1_local_net.py; Phase 7 variant campaign, W1).

345_train_onedet.py with the network class of 361 and its three switches; everything else (recipe, split, batches,
losses, log lines, checkpoint, the choice of model.pt) is 345's, copied line by line so that the switch is the only
change against the base (345 --sum-weight 10 --passes 2):
  v-bias       --bias --bias-per-layer             distance-aware attention, one distance profile per layer
  v-patch      --patch                             7 x 7 patch of 2 cm bins per hit (needs 361_w1_blocks.csv beside this script)
  v-biaspatch  --bias --bias-per-layer --patch
  v-scalars    --scalars --scalar-density          five hand-made local numbers per hit, by energy density
Without --bias-per-layer and --scalar-density the first forms of the bias and of the numbers train (361's text).
With no switch the network is the base one (the control of the proxy).

  python kit/train/362_train_w1_local.py --data <folder of 343 files> [--extra-train <folder> ...] --out <run dir> \
      --epochs 12 --seed 1 --sum-weight 10 --passes 2 --bias

--other-class (Phase 10; default off): as 345 --other-class (the column OTHER after "no shower", mixed files
of 343 --mixed-with only, the summed-energy term without OTHER, --init from a model.pt of before starts as itself).
--mask-other (in place of --other-class): as 345 --mask-other. --max-hits and --hit-stats: as 345.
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

HERE = Path(__file__).resolve().parent
import sys as _sys; _sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from kitpaths import kit_file  # noqa: E402  the kit's scripts sit in several folders; kit_file finds a sibling by name


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, kit_file(file))
    module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    return module


net = load("local_net", "361_w1_local_net.py")   # 344 with OneDetNet replaced
base_train = load("train_onedet", "345_train_onedet.py")
EXTRA_TRAIN, split_of, batches = base_train.EXTRA_TRAIN, base_train.split_of, base_train.batches   # 345's split and batches
rt = load("real_term", "1083_real_term.py")   # Phase 13 --real-term (default off: nothing of it runs)


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--data", type=Path, required=True)
    p.add_argument("--extra-train", type=Path, action="append", default=[], help="a folder of training files that are all training")
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--epochs", type=int, default=12)
    p.add_argument("--plateau", action="store_true", help="open-ended: learning rate cut on a validation plateau, stop after the third cut (ecal_plateau.py); --epochs is the upper bound")
    p.add_argument("--batch", type=int, default=64)
    p.add_argument("--lr", type=float, default=1e-3)
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--d-model", type=int, default=64)
    p.add_argument("--layers", type=int, default=3)
    p.add_argument("--dropout", type=float, default=0.0)
    p.add_argument("--weight-decay", type=float, default=0.01)
    p.add_argument("--radius-cm", type=float, default=net.POINTER_RADIUS_CM, help="reach of the pointer (one number for the whole face)")
    p.add_argument("--max-files", type=int, default=0, help="0 = all (a smoke run takes a few)")
    p.add_argument("--sum-weight", type=float, default=0.0, help="weight of the summed-energy-per-centre loss term (batch p7-2; 0 = off)")
    p.add_argument("--passes", type=int, default=1, choices=[1, 2], help="2: a second pass that is told the first answer's energy per centre (batch p7-2)")
    p.add_argument("--bias", action="store_true", help="v-bias: distance-aware attention")
    p.add_argument("--patch", action="store_true", help="v-patch: a 7 x 7 patch of 2 cm bins per hit")
    p.add_argument("--patch-centre", action="store_true", help="with --patch: the patch inputs minus their fixed means over training hits (third form)")
    p.add_argument("--scalars", action="store_true", help="v-scalars: five hand-made local numbers per hit")
    p.add_argument("--bias-per-layer", action="store_true", help="with --bias: one distance profile per attention layer (second form; without it one shared profile)")
    p.add_argument("--scalar-density", action="store_true", help="with --scalars: the flag and the ratio compare energy densities, ratio / 4 (second form)")
    p.add_argument("--rounds", type=int, default=0, help="with --passes 2: the number of answers; before each after the first the hits are told the showers of the answer before, one set of weights (fourth form; 0 or 2 = the base)")
    p.add_argument("--rounds-anchor", action="store_true", help="with --rounds: every round starts from the encoder's output, not from the state of the round before")
    p.add_argument("--told-rich", action="store_true", help="with --passes 2: a hit is told more of the found showers (its main shower's energy and direction, its share to it and to no shower, whether it is a shower)")
    p.add_argument("--init", type=Path, default=None, help="start from the weights of a model.pt (short proxy runs; a batch variant trains from scratch)")
    p.add_argument("--hit-budget", type=float, default=0, help="batches of at most this many padded pair cells (events x largest hits^2), events bucketed by hit count; a larger event alone; a batch out of GPU memory is skipped and logged (0 = off)")
    p.add_argument("--max-hits", type=int, default=0, help="drop every event with more hits than this before batching, training and validation alike (0 = off)")
    p.add_argument("--hit-stats", action="store_true", help="print the hits per event of every split (quantiles, events above 200/400/800/1600) and exit")
    p.add_argument("--mask-other", action="store_true", help="mixed files with the background masked: targets over the simulated part, loss energy E (1 - o); the network of before")
    p.add_argument("--other-class", action="store_true", help="the column OTHER (the other event's share) for mixed files of 343 --mixed-with")
    rt.add_args(p)
    a = p.parse_args()
    if a.real_term and not a.mask_other:
        raise SystemExit("--real-term needs --mask-other (the real hits carry weight 0 through it)")
    torch.manual_seed(a.seed); rng = random.Random(a.seed); np.random.seed(a.seed)
    device = "cuda" if torch.cuda.is_available() else "cpu"
    paths = sorted(a.data.glob("*.npz"))[: a.max_files or None]
    extra = {pth for folder in a.extra_train for pth in sorted(folder.glob("*.npz"))}
    EXTRA_TRAIN.update(extra)
    files = [(net.load_npz(pth), pth) for pth in sorted(set(paths) | extra)]
    files_sim, files_real = rt.split_files(files, a.real_term)   # without --real-term: files_sim is files, files_real empty
    if a.hit_stats or a.max_hits > 0:
        counts = base_train.hits_by_split(files, lambda pth, i, n: split_of(pth))
        if a.hit_stats:
            print(base_train.hit_stats_text(counts), flush=True); return
        base_train.MAX_HITS = a.max_hits   # 345's batches drop the events above it
        hits_line = base_train.max_hits_line(counts, a.max_hits); print(hits_line, flush=True)
    if a.hit_budget > 0:   # before any batch is built (the patch means too)
        base_train.HIT_BUDGET = a.hit_budget
    print(f"{len(files)} files, device {device} ({torch.cuda.get_device_name() if device == 'cuda' else 'cpu'})", flush=True)
    config = dict(d_model=a.d_model, n_layers=a.layers, n_heads=4, d_ff=2 * a.d_model, dropout=a.dropout, radius_cm=a.radius_cm, passes=a.passes, bias=a.bias, patch=a.patch, scalars=a.scalars, bias_per_layer=a.bias_per_layer, scalar_density=a.scalar_density)
    if a.patch_centre:   # only then in the configuration: a model of the earlier forms keeps its configuration as it was
        config["patch_centre"] = True
    if a.rounds:
        config["rounds"] = a.rounds
    if a.told_rich:
        config["told_rich"] = True
    if a.rounds_anchor:
        config["rounds_anchor"] = True
    net.check_files(files, a.other_class, a.mask_other)
    if a.other_class:   # only then in the configuration: the stored recipes of before build the same network
        config["other_class"] = True
    model = net.OneDetNet(**config).to(device)

    def set_patch_means():
        """patch_centre: the means of the patch inputs over the hits of net.CENTRE_FORWARDS training batches, fixed before the first step."""
        model.train()
        with torch.no_grad():
            for data, ev in batches(files_sim, "train", a.batch, True, random.Random(a.seed + 1000)):
                if float(model.patch_centre.calls) >= net.CENTRE_FORWARDS:
                    break
                feat, pad, xy, tgt, en = net.collate_masked(data, ev, device, a.mask_other)
                model.patches(xy, feat[..., 5] * 4.0 + pad * 4.0, feat[..., 2].exp() * (~pad), pad)
        print(f"patch means fixed over {int(model.patch_centre.hits)} hits of {int(model.patch_centre.calls)} batches: {float(model.patch_centre.mean.min()):.3f} to {float(model.patch_centre.mean.max()):.3f}", flush=True)
    if a.init:
        result = model.load_state_dict(torch.load(a.init, map_location=device)["model"], strict=False)
        print("init:", result, flush=True)
        net.check_init(result, a.other_class)

    def loss_of(feat, pad, xy, tgt, en):
        """Share loss (and the summed-energy term) averaged over the passes; returns (total, share loss of the last pass)."""
        outs = model(feat, pad, xy, all_passes=True)
        shares = [net.share_loss(o, tgt, en, pad) for o in outs]
        # weights of the answers: the last one half, the earlier ones share the other half (two answers: the base's plain mean)
        w = [1.0] if len(outs) == 1 else [0.5 / (len(outs) - 1)] * (len(outs) - 1) + [0.5]
        total = sum(wi * sh for wi, sh in zip(w, shares))
        if a.sum_weight:
            total = total + a.sum_weight * sum(wi * net.sum_loss(*net.without_other(o, tgt, a.other_class), en, pad) for wi, o in zip(w, outs))
        return total, shares[-1]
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
    if a.patch_centre and float(model.patch_centre.calls) == 0:   # not on a resumed run: its means came with the checkpoint
        set_patch_means()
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
            """The real-label term on every answer, with the share loss's weights of the answers."""
            feat, pad, xy, tgt, en = net.collate_masked(data, ev, device, a.mask_other)
            R = rt.RealBatch(data, ev, device)
            outs = model(feat, pad, xy, all_passes=True)
            w = [1.0] if len(outs) == 1 else [0.5 / (len(outs) - 1)] * (len(outs) - 1) + [0.5]
            total = 0.0
            for wi, o in zip(w, outs):
                c2, valid, rE, rp = rt.head_photons(R, rt.onedet_taken(R, o), head)
                total = total + wi * rt.batch_loss(c2, valid, R, a.real_weight)
            stats.add(c2, valid, R, rE, rp)   # the last answer
            return total
    if a.mask_other:
        header = net.mask_header(files, lambda d: "hit_other" in d, a)
        print(header, flush=True); log.write(header + "\n"); log.flush()
    for epoch in range(start, a.epochs):
        t0 = time.time(); model.train(); tot, n = 0.0, 0; mtrain, mval = {}, {}; guard.start_epoch()
        rtrain, rval = (rt.Stats(), rt.Stats()) if a.real_term else (None, None)
        for data, ev in batches(files, "train", a.batch, True, rng):
            if a.real_term and rt.is_real(data):   # a real batch: the real-label term alone (its hits have weight 0 in the share loss)
                loss = real_loss(data, ev, rtrain)
                opt.zero_grad(); loss.backward(); torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0); opt.step()
                continue
            guard.seen(ev)
            try:
                feat, pad, xy, tgt, en = net.collate_masked(data, ev, device, a.mask_other, mtrain)
                loss, share = loss_of(feat, pad, xy, tgt, en)
                opt.zero_grad(); loss.backward(); torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0); opt.step()
                tot += share.item() * len(ev); n += len(ev)
            except Exception as error:   # --hit-budget: a batch out of GPU memory is skipped (OOMGuard)
                if not guard.catches(error):
                    raise
                failed = True
            else:
                failed = False
            if failed:
                loss = share = feat = tgt = en = None
                guard.skip(data, ev, model, opt, "training")
                continue
        sched.step()
        model.eval(); vtot, vn, vsum, vround = 0.0, 0, 0.0, None
        with torch.no_grad():
            for data, ev in batches(files_sim, "val", 256, False, rng):
                guard.seen(ev)
                try:
                    feat, pad, xy, tgt, en = net.collate_masked(data, ev, device, a.mask_other, mval)
                    outs = model(feat, pad, xy, all_passes=True); out = outs[-1]
                    vtot += net.share_loss(out, tgt, en, pad).item() * len(ev); vn += len(ev)
                    vsum += net.sum_loss(*net.without_other(out, tgt, a.other_class), en, pad).item() * len(ev)
                    per = [net.share_loss(o, tgt, en, pad).item() * len(ev) for o in outs]
                    vround = per if vround is None else [x + y for x, y in zip(vround, per)]
                except Exception as error:   # --hit-budget: a batch out of GPU memory is skipped (OOMGuard)
                    if not guard.catches(error):
                        raise
                    failed = True
                else:
                    failed = False
                if failed:
                    outs = out = feat = tgt = en = None
                    guard.skip(data, ev, model, None, "validation")
                    continue
        val = vtot / max(vn, 1)
        rounds_text = " val_rounds " + "/".join(f"{x / max(vn, 1):.5f}" for x in vround) if a.rounds or a.told_rich else ""   # the share loss of every answer: does a later round answer better?
        nopic = ""
        if a.patch:   # the same validation with every hit given the average picture of its batch: equal losses = the patch branch is not used
            model.patch_centre.empty = True; etot = 0.0
            with torch.no_grad():
                for data, ev in batches(files_sim, "val", 256, False, rng):
                    feat, pad, xy, tgt, en = net.collate_masked(data, ev, device, a.mask_other)
                    etot += net.share_loss(model(feat, pad, xy), tgt, en, pad).item() * len(ev)
            model.patch_centre.empty = False
            pre = model.patch_net[0](model.patches(xy, feat[..., 5] * 4.0 + pad * 4.0, feat[..., 2].exp() * (~pad), pad))[~pad]
            nopic = f" val_no_picture {etot / max(vn, 1):.5f} patch_units_live {int((pre > 0).any(0).sum())} patch_units_active {float((pre > 0).float().mean()):.3f}"
        try:   # needs nvidia-ml-py; -1 when the environment lacks it
            gpu = torch.cuda.utilization() if device == "cuda" else -1
        except Exception:
            gpu = -1
        line = (f"epoch {epoch} train {tot / max(n, 1):.5f} val {val:.5f} events {n}/{vn} s {time.time() - t0:.0f} gpu_util {gpu} "
                f"gpu_mem_gb {torch.cuda.max_memory_allocated() / 1e9 if device == 'cuda' else 0:.2f} val_sum {vsum / max(vn, 1):.5f}{nopic}{rounds_text}")
        if a.mask_other:
            line += net.mask_text(mtrain, mval)
        line += guard.text()
        chosen = val + a.sum_weight * vsum / max(vn, 1)   # the quantity the training minimises, on the validation split
        if a.real_term:   # the real validation photons, apart; the chosen quantity adds them with their weight
            with torch.no_grad():
                for data, ev in batches(files_real, "val", 256, False, rng):
                    real_loss(data, ev, rval)
            chosen = chosen + a.real_weight * rval.mean_c2() if a.real_chosen == "sum" else chosen
            line += rtrain.text("train") + rval.text("val") + f" val_chosen {chosen:.5f}"
        print(line, flush=True); log.write(line + "\n"); log.flush()
        if chosen < best:
            best = chosen
            torch.save({"model": model.state_dict(), "config": config, "epoch": epoch, "val": val}, a.out / "model.pt")
        if a.plateau:
            sched.observe(epoch, chosen); log.write(sched.status(epoch) + "\n"); log.flush(); print(sched.status(epoch), flush=True)
        torch.save({"model": model.state_dict(), "opt": opt.state_dict(), "sched": sched.state_dict(), "epoch": epoch, "best": best}, ckpt)
        if a.plateau and sched.done(epoch):
            print(f"plateau stop after epoch {epoch}", flush=True); log.write(f"plateau stop after epoch {epoch}\n"); log.flush(); break
    guard.end()
    (a.out / "config.json").write_text(json.dumps({**config, "epochs": a.epochs, "lr": a.lr, "batch": a.batch, "seed": a.seed, "sum_weight": a.sum_weight, "init": str(a.init) if a.init else None, **({"mask_other": True} if a.mask_other else {}), **({"real_term": True, "real_weight": a.real_weight, "real_chosen": a.real_chosen, "real_cap": a.real_cap, "real_offset_ecal": a.real_offset_ecal, "real_offset_fcal": a.real_offset_fcal, "real_head": str(a.real_head), "real_files": len(files_real)} if a.real_term else {}), "data": str(a.data),
                                                   "extra_train": [str(f) for f in a.extra_train], "files": len(files), "best_val": best}, indent=1))


if __name__ == "__main__":
    main()
