#!/usr/bin/env python
"""Train the ecal loop's network (310_ecal_net.py) on training files of 301_make_training.py.

Split by generated file (task): t%10 in 0-7 train, 8 validation, 9 test (the test part is read only by the ruler).
Files without a task number (development samples) are split by event: 80% train, 10% validation.
Checkpoint after every epoch (<out>/checkpoint.pt, resumable) and the best validation loss (<out>/model.pt with its
configuration); the GPU's use is printed per epoch (ecal-loop.md, Farm: a held GPU must be busy).

  python kit/train/311_train.py --data <training folder> --out <run dir> [--epochs 20] [--seed 1]

Form "vcell" (batch 5, virtual cells; --form vcell): every training file needs its side file of 306_vcell_truth.py,
by default in the folder <training folder>-vc beside it (--vc-dirs to name others); the labels are built per batch
(310 vcell_labels) with --vc-sigma, --vc-centre and --vc-fallback, which go into config.json and model.pt ("label").
The default form "block" runs exactly as before.

--other-class (Phase 10; default off: the model and the loss of before): the network gains the 52nd column
OTHER (310, other_class) and trains on mixed files of 301 --mixed-with (52 target columns), with the same
energy-weighted cross-entropy over 52 columns (every hit weighted by its whole energy). Files of 52 columns are refused
without it and files of 51 with it. --init <model.pt> starts from a stored model's weights (default off); a 51-class
model starts the 52-class one with the OTHER head at zero weights and bias -4 (310 OTHER_INIT_BIAS).
--mask-other (in place of --other-class; default off): the network of before on mixed files, the target
over the simulated part and every hit weighted by E (1 - o) (310 mask_other); a pure file (51 columns) has o = 0 for
every hit (the control runs through the same path). The run's first line and train.log say which, the options in force,
and every epoch line ends with the share of hits of weight 0 and of hit energy removed, training and validation.
--max-hits N (default 0 = off): events with more than N hits in the network's input are dropped before
batching, in training and validation alike; the run's first line and train.log say, per split, events kept and dropped,
the dropped share and the largest hit count. --hit-stats prints the hits per event of every split and exits.
--hit-budget B (default 0 = off): batches are built by hit count (budget_batches): at most --batch events and
at most B padded pair cells (events x the batch's largest hit count squared); an event alone above B is a batch of one.
Every event is seen once per pass; pure and mixed files alike. The loss is the trainer's own: each step is
energy-weighted within its batch and every step counts once, so a busy event alone in its batch weighs one whole step.
A batch that still runs out of GPU memory is skipped (OOMGuard: memory freed, its events logged by file, event index
and hits); every epoch line ends with the skips, the largest event and the peak GPU memory, train.log with the total.
The run's first line and train.log give B, the batches, the events per batch and the largest event.
"""
import argparse
import importlib.util
import json
import random
import re
import time
from pathlib import Path

import numpy as np
import sys
import torch

HERE = Path(__file__).resolve().parent
import sys as _sys; _sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from kitpaths import kit_file  # noqa: E402  the kit's scripts sit in several folders; kit_file finds a sibling by name
spec = importlib.util.spec_from_file_location("ecal_net", kit_file("310_ecal_net.py"))
net = importlib.util.module_from_spec(spec); spec.loader.exec_module(net)
spec = importlib.util.spec_from_file_location("real_term", kit_file("1083_real_term.py"))
rt = importlib.util.module_from_spec(spec); spec.loader.exec_module(rt)   # Phase 13 --real-term (default off: nothing of it runs)


EXTRA_TRAIN = set()   # files of --extra-train: every event is training

MAX_HITS = 0   # --max-hits: an event with more hits in the network's input is dropped before batching, in every split; 0 = off


def hits_by_split(files, split):
    """{split: hit counts per event (array)}; split(path, i, n) names the split of event i of the n events of a file."""
    out = {}
    for data, path in files:
        n = np.diff(data["event_offsets"])
        for i, k in enumerate(n):
            out.setdefault(split(path, i, len(n)), []).append(int(k))
    return {s: np.array(v, np.int64) for s, v in sorted(out.items())}


HIT_BUDGET = 0   # --hit-budget: the padded pair cells (events x largest hits^2) of a batch; 0 = off


def budget_batches(groups, batch_size, shuffle, rng, budget):
    """--hit-budget: groups [(file data, event slices of the split)] -> [(file data, batch)]. The events of a file are
    shuffled (training), then ordered by bucket of hit count (half octaves; the shuffle stays within a bucket), and a
    batch is filled until batch_size events or until (events) x (largest hits)^2 would pass budget; an event alone above
    the budget is a batch of one, never dropped. The batches of all files are then shuffled (training)."""
    res = []
    for data, ev in groups:
        ev = list(ev)
        if shuffle:
            rng.shuffle(ev)
        ev.sort(key=lambda s: int(2 * np.log2(max(int(s[1] - s[0]), 1))))   # stable: the shuffled order within a bucket
        batch, n_max = [], 1
        for a, z in ev:
            n_new = max(n_max, int(z - a))
            if batch and (len(batch) >= batch_size or (len(batch) + 1) * n_new * n_new > budget):
                res.append((data, batch)); batch, n_new = [], max(int(z - a), 1)
            batch.append((a, z)); n_max = n_new
        if batch:
            res.append((data, batch))
    if shuffle:
        rng.shuffle(res)
    return res


def budget_line(budget, parts):
    """The start line of --hit-budget: per split the number of batches, the quantiles of events per batch, the largest
    event and the largest padded cost of a batch. parts: {split: [(data, batch)]}."""
    out = [f"hit-budget {budget:g}"]
    for s, bl in parts.items():
        size = np.array([len(b) for _, b in bl]) if bl else np.zeros(1)
        big = max((int(z - a) for _, b in bl for a, z in b), default=0)
        cost = max((len(b) * max(int(z - a) for a, z in b) ** 2 for _, b in bl), default=0)
        q = np.quantile(size, [0.01, 0.1, 0.5, 0.9])
        out.append(f"{s} batches {len(bl)}, events per batch q1 {q[0]:.0f} q10 {q[1]:.0f} q50 {q[2]:.0f} q90 {q[3]:.0f} max {int(size.max())}, largest event {big} hits, largest padded cost {cost}")
    return "; ".join(out)


class OOMGuard:
    """--hit-budget: a batch that runs out of GPU memory in forward or backward is skipped, not fatal (on = False:
    the error is raised as before). Per epoch: skips, the largest event seen, the peak GPU memory (reset per epoch)."""

    def __init__(self, on, log, device):
        self.on, self.log, self.device, self.total = on, log, device, 0
        self.start_epoch()

    def start_epoch(self):
        self.skips, self.largest = 0, 0
        if self.on and self.device == "cuda":
            torch.cuda.reset_peak_memory_stats()

    def seen(self, ev):
        if self.on:
            self.largest = max(self.largest, max(int(z - a) for a, z in ev))

    def catches(self, error):
        return self.on and isinstance(error, torch.OutOfMemoryError)

    def skip(self, data, ev, model, opt, where):
        """Free the memory and log the events of the batch (file, event index, hits)."""
        if opt is not None:
            opt.zero_grad(set_to_none=True)
        model.zero_grad(set_to_none=True)
        import gc
        gc.collect()
        if self.device == "cuda":
            torch.cuda.empty_cache()
        off = data["event_offsets"]
        name = str(data["task"]) if "task" in data else "?"
        events = ", ".join(f"event {int(np.searchsorted(off, a))} ({int(z - a)} hits)" for a, z in ev)
        line = f"out of GPU memory in {where}: skipped {name}: {events}"
        print(line, flush=True); self.log.write(line + "\n"); self.log.flush()
        self.skips += 1; self.total += 1

    def text(self):
        peak = torch.cuda.max_memory_allocated() / 1e9 if self.device == "cuda" else 0.0
        return f" oom_skips {self.skips} largest_event {self.largest} peak_gpu_gb {peak:.2f}" if self.on else ""

    def end(self):
        if self.on:
            self.log.write(f"out-of-memory skips over the run: {self.total}\n"); self.log.flush()


def max_hits_line(counts, max_hits):
    """The start line of --max-hits: per split, events kept and dropped, the dropped share, the largest hit count seen."""
    return f"max-hits {max_hits}: " + "; ".join(
        f"{s} kept {int((c <= max_hits).sum())} dropped {int((c > max_hits).sum())} ({float((c > max_hits).mean()) if len(c) else 0.0:.4%}) largest {int(c.max()) if len(c) else 0}"
        for s, c in counts.items())


def hit_stats_text(counts):
    """--hit-stats: per split, the quantiles of the hits per event and the events above 200, 400, 800 and 1600 hits."""
    lines = []
    for s, c in counts.items():
        q = np.quantile(c, [0.5, 0.9, 0.99, 0.999]) if len(c) else np.zeros(4)
        lines.append(f"hit-stats {s}: events {len(c)}; hits per event q50 {q[0]:.0f} q90 {q[1]:.0f} q99 {q[2]:.0f} q99.9 {q[3]:.0f} max {int(c.max()) if len(c) else 0}; "
                     + " ".join(f"above{t} {int((c > t).sum())}" for t in (200, 400, 800, 1600)))
    return "\n".join(lines)


def split_of(path, event_i, n_events):
    if path in EXTRA_TRAIN:
        return "train"
    m = re.search(r"-t(\d+)\.npz$", path.name)
    if m:
        k = int(m.group(1)) % 10
        return "train" if k <= 7 else ("val" if k == 8 else "test")
    f = event_i / max(n_events, 1)
    return "train" if f < 0.8 else ("val" if f < 0.9 else "test")


def batches(files, part, batch_size, shuffle, rng):
    """(file data, list of event slices) of one split, files kept in memory."""
    out = []
    for data, path in files:
        ev = [s for i, s in enumerate(net.events_of(data)) if split_of(path, i, len(data["event"])) == part and (MAX_HITS <= 0 or s[1] - s[0] <= MAX_HITS)]
        if HIT_BUDGET > 0:
            out.append((data, ev))
            continue
        if shuffle:
            rng.shuffle(ev)
        out += [(data, ev[i:i + batch_size]) for i in range(0, len(ev), batch_size)]
    if HIT_BUDGET > 0:
        return budget_batches(out, batch_size, shuffle, rng, HIT_BUDGET)
    if shuffle:
        rng.shuffle(out)
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--data", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--epochs", type=int, default=20)
    p.add_argument("--plateau", action="store_true", help="open-ended: learning rate cut on a validation plateau, stop after the third cut (ecal_plateau.py); --epochs is the upper bound")
    p.add_argument("--batch", type=int, default=64)
    p.add_argument("--lr", type=float, default=1e-3)
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--d-model", type=int, default=64)
    p.add_argument("--layers", type=int, default=3)
    p.add_argument("--max-files", type=int, default=0, help="0 = all")
    p.add_argument("--extra-train", type=Path, default=None, help="a folder of training files that are all training (p4-train2)")
    p.add_argument("--dropout", type=float, default=0.0, help="dropout of the encoder layers (4b batch 2)")
    p.add_argument("--weight-decay", type=float, default=0.01, help="AdamW weight decay (0.01 = torch's default, the 4a value)")
    p.add_argument("--loop", type=int, default=0, help="looped layers: one layer applied up to this many times (0 = distinct layers)")
    p.add_argument("--form", default="block", choices=["block", "vcell"], help="output form: block (49 + 2 columns) or vcell (441 + 2, batch 5)")
    p.add_argument("--vc-sigma", type=float, default=0.2, help="form vcell: kernel width of the soft label, block pitches")
    p.add_argument("--vc-centre", default="corrected", choices=["corrected", "face", "deposit"], help="form vcell: centre of the soft label")
    p.add_argument("--vc-fallback", type=float, default=1.0, help="form vcell: a centre further than this (pitches) outside its block takes the deposit centroid; 0 = never")
    p.add_argument("--vc-dirs", default="", help="form vcell: comma-separated folders of side files (default: <folder>-vc of --data and --extra-train)")
    p.add_argument("--other-class", action="store_true", help="the 52nd column OTHER, the other event's share, for mixed files of 301 --mixed-with")
    p.add_argument("--init", type=Path, default=None, help="start from the weights of a model.pt (a 51-class model starts the --other-class network as itself)")
    p.add_argument("--hit-budget", type=float, default=0, help="batches of at most this many padded pair cells (events x largest hits^2), events bucketed by hit count; a larger event alone; a batch out of GPU memory is skipped and logged (0 = off)")
    p.add_argument("--max-hits", type=int, default=0, help="drop every event with more hits than this before batching, training and validation alike (0 = off)")
    p.add_argument("--hit-stats", action="store_true", help="print the hits per event of every split (quantiles, events above 200/400/800/1600) and exit")
    p.add_argument("--mask-other", action="store_true", help="mixed files with the background masked: targets over the simulated part, loss energy E (1 - o); the network of before")
    rt.add_args(p)
    a = p.parse_args()
    if a.real_term and not a.mask_other:
        raise SystemExit("--real-term needs --mask-other (the real hits carry weight 0 through it)")
    if a.other_class and a.mask_other:
        raise SystemExit("--other-class and --mask-other exclude each other")
    if (a.other_class or a.mask_other) and a.form != "block":
        raise SystemExit("--other-class exists in form block only")
    torch.manual_seed(a.seed); rng = random.Random(a.seed); np.random.seed(a.seed)
    device = "cuda" if torch.cuda.is_available() else "cpu"
    paths = sorted(a.data.glob("*.npz"))[: a.max_files or None]
    extra = set(sorted(a.extra_train.glob("*.npz"))) if a.extra_train else set()
    EXTRA_TRAIN.update(extra)
    files = [(net.load_npz(pth), pth) for pth in sorted(set(paths) | extra)]
    files_sim, files_real = rt.split_files(files, a.real_term)   # without --real-term: files_sim is files, files_real empty
    if a.hit_stats or a.max_hits > 0:
        counts = hits_by_split(files, split_of)
        if a.hit_stats:
            print(hit_stats_text(counts), flush=True); return
        global MAX_HITS
        MAX_HITS = a.max_hits
        hits_line = max_hits_line(counts, a.max_hits); print(hits_line, flush=True)
    print(f"{len(files)} files, device {device} ({torch.cuda.get_device_name() if device == 'cuda' else 'cpu'})", flush=True)
    for data, pth in files:   # mixed files (52 columns) only with --other-class, and only they
        if not a.mask_other and (net.file_columns(data) == 52) != a.other_class:   # --mask-other takes both kinds (pure: o = 0)
            raise SystemExit(f"{pth}: {net.file_columns(data)} target columns; " + ("--other-class needs mixed files (301 --mixed-with)" if a.other_class else "a mixed file needs --mask-other (or --other-class)"))
    config = dict(d_model=a.d_model, n_layers=a.layers, n_heads=4, d_ff=2 * a.d_model, loop=a.loop, dropout=a.dropout)
    if a.other_class:   # only then in the configuration: the stored recipes of before build the same network
        config["other_class"] = True
    vc, label = None, {}
    if a.form == "vcell":   # the side file of every training file, from the -vc folders
        config["form"] = "vcell"
        vc = dict(sigma=a.vc_sigma, centre=a.vc_centre, fallback=a.vc_fallback)
        dirs = [Path(d) for d in a.vc_dirs.split(",") if d] or [Path(str(a.data) + "-vc")] + ([Path(str(a.extra_train) + "-vc")] if a.extra_train else [])
        for data, pth in files:
            side = next((d / pth.name for d in dirs if (d / pth.name).exists()), None)
            if side is None:
                raise SystemExit(f"no side file for {pth.name} in {', '.join(map(str, dirs))}")
            net.attach_vcell(data, side)
        label = dict(label=dict(vc, dirs=[str(d) for d in dirs]))
        print(f"form vcell: side files from {', '.join(map(str, dirs))}; label {vc}", flush=True)
    model = net.EcalNet(**config).to(device)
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
    log = open(a.out / "train.log", "a")
    if a.max_hits > 0:
        log.write(hits_line + "\n"); log.flush()
    if a.hit_budget > 0:
        global HIT_BUDGET
        HIT_BUDGET = a.hit_budget
        line = budget_line(a.hit_budget, {s: batches(files, s, a.batch if s == "train" else 256, False, random.Random(0)) for s in ("train", "val")})
        print(line, flush=True); log.write(line + "\n"); log.flush()
    guard = OOMGuard(a.hit_budget > 0, log, device)
    if a.real_term:   # Phase 13: the real-label term on the real files (1083); the simulation batches run as before
        calib = rt.load_calib(a.real_calib, device)
        set_line = rt.configure(a); print(set_line, flush=True); log.write(set_line + "\n"); log.flush()
        head_line = f"real-term on: {len(files_real)} real files, weight {a.real_weight:g}, calibration {a.real_calib}"
        print(head_line, flush=True); log.write(head_line + "\n"); log.flush()

        def real_loss(data, ev, stats):
            feat, pad, ex, ch, tgt, en = net.collate(data, ev, device, a.form, vc)
            R = rt.RealBatch(data, ev, device)
            c2, valid, rE, rp = rt.block_photons(R, model(feat, pad, ex, ch), calib)
            stats.add(c2, valid, R, rE, rp)
            return rt.batch_loss(c2, valid, R, a.real_weight)
    if a.mask_other:
        header = net.mask_header(files, lambda d: net.file_columns(d) == 52, a)
        print(header, flush=True); log.write(header + "\n"); log.flush()
    for epoch in range(start, a.epochs):
        t0 = time.time(); model.train(); tot, n = 0.0, 0; t_collate = 0.0; mtrain, mval = {}, {}; guard.start_epoch()
        rtrain, rval = (rt.Stats(), rt.Stats()) if a.real_term else (None, None)
        for data, ev in batches(files, "train", a.batch, True, rng):
            if a.real_term and rt.is_real(data):   # a real batch: the real-label term alone (its hits have weight 0 in the share loss)
                loss = real_loss(data, ev, rtrain)
                opt.zero_grad(); loss.backward(); torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0); opt.step()
                continue
            guard.seen(ev)
            try:
                tc = time.time()
                feat, pad, ex, ch, tgt, en = net.collate(data, ev, device, a.form, vc)
                if a.mask_other:
                    tgt, en = net.mask_other(tgt, en, pad, mtrain)
                t_collate += time.time() - tc
                if a.loop:   # a random number of passes per batch, a loss after every pass
                    outs = model(feat, pad, ex, ch, passes=rng.randint(1, a.loop), all_passes=True)
                    loss = sum(net.share_loss(o, tgt, en, pad) for o in outs) / len(outs)
                else:
                    loss = net.share_loss(model(feat, pad, ex, ch), tgt, en, pad)
                opt.zero_grad(); loss.backward(); torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0); opt.step()
                tot += loss.item() * len(ev); n += len(ev)
            except Exception as error:   # --hit-budget: a batch out of GPU memory is skipped (OOMGuard)
                if not guard.catches(error):
                    raise
                failed = True
            else:
                failed = False
            if failed:
                loss = outs = feat = tgt = en = None
                guard.skip(data, ev, model, opt, "training")
                continue
        sched.step()
        model.eval(); vtot, vn = 0.0, 0
        with torch.no_grad():
            for data, ev in batches(files_sim, "val", 256, False, rng):
                guard.seen(ev)
                try:
                    feat, pad, ex, ch, tgt, en = net.collate(data, ev, device, a.form, vc)
                    if a.mask_other:
                        tgt, en = net.mask_other(tgt, en, pad, mval)
                    vtot += net.share_loss(model(feat, pad, ex, ch), tgt, en, pad).item() * len(ev); vn += len(ev)
                except Exception as error:   # --hit-budget: a batch out of GPU memory is skipped (OOMGuard)
                    if not guard.catches(error):
                        raise
                    failed = True
                else:
                    failed = False
                if failed:
                    feat = tgt = en = None
                    guard.skip(data, ev, model, None, "validation")
                    continue
        val = vtot / max(vn, 1)
        chosen = val
        if a.real_term:   # the real validation photons, apart; the quantity the training minimises adds them with their weight
            with torch.no_grad():
                for data, ev in batches(files_real, "val", 256, False, rng):
                    real_loss(data, ev, rval)
            chosen = val + a.real_weight * rval.mean_c2() if a.real_chosen == "sum" else val
        try:   # needs nvidia-ml-py; -1 when the environment lacks it
            gpu = torch.cuda.utilization() if device == "cuda" else -1
        except Exception:
            gpu = -1
        line = f"epoch {epoch} train {tot / max(n, 1):.5f} val {val:.5f} events {n}/{vn} s {time.time() - t0:.0f} gpu_util {gpu}"
        if a.form == "vcell":   # the label building is CPU work in the training loop: its time and the GPU memory peak
            line += f" collate_s {t_collate:.0f} gpu_mem_gb {torch.cuda.max_memory_allocated() / 1e9 if device == 'cuda' else 0:.2f}"
        if a.mask_other:
            line += net.mask_text(mtrain, mval)
        line += guard.text()
        if a.real_term:
            line += rtrain.text("train") + rval.text("val") + f" val_chosen {chosen:.5f}"
        print(line, flush=True); log.write(line + "\n"); log.flush()
        if chosen < best:   # chosen = val without --real-term
            best = chosen
            torch.save({"model": model.state_dict(), "config": config, "epoch": epoch, "val": val, **label}, a.out / "model.pt")
        if a.plateau:
            sched.observe(epoch, chosen); log.write(sched.status(epoch) + "\n"); log.flush(); print(sched.status(epoch), flush=True)
        torch.save({"model": model.state_dict(), "opt": opt.state_dict(), "sched": sched.state_dict(), "epoch": epoch, "best": best}, ckpt)
        if a.plateau and sched.done(epoch):
            print(f"plateau stop after epoch {epoch}", flush=True); log.write(f"plateau stop after epoch {epoch}\n"); log.flush(); break
    guard.end()
    (a.out / "config.json").write_text(json.dumps({**config, **label, "epochs": a.epochs, "lr": a.lr, "batch": a.batch, "seed": a.seed, "data": str(a.data), "files": len(files), "best_val": best, **({"init": str(a.init)} if a.init else {}), **({"mask_other": True} if a.mask_other else {}), **({"real_term": True, "real_weight": a.real_weight, "real_chosen": a.real_chosen, "real_cap": a.real_cap, "real_offset_ecal": a.real_offset_ecal, "real_offset_fcal": a.real_offset_fcal, "real_calib": str(a.real_calib), "real_files": len(files_real)} if a.real_term else {})}, indent=1))


if __name__ == "__main__":
    main()
