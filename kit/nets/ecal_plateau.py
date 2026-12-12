"""Open-ended training for the trainers 311, 345, 362 and 365 (--plateau; "no time limit, we train until they train").

A cosine schedule needs the number of epochs in advance. With --plateau the trainer keeps its learning rate, multiplies it by
FACTOR when the quantity the trainer chooses its model by has not improved by THRESHOLD (relative) for PATIENCE epochs, and
stops after MAX_REDUCTIONS reductions once STOP_AFTER epochs have passed without improvement. --epochs stays a hard upper
bound. The state (scheduler, best value, its epoch) rides in the trainer's checkpoint, so a run cut by the end of an
allocation resumes where it stopped.
"""
import math

import torch

FACTOR, PATIENCE, THRESHOLD, MAX_REDUCTIONS, STOP_AFTER = 0.3, 5, 1e-3, 3, 10


class PlateauStop:
    def __init__(self, opt, lr0):
        self.opt, self.lr0 = opt, lr0
        self.sched = torch.optim.lr_scheduler.ReduceLROnPlateau(opt, mode="min", factor=FACTOR, patience=PATIENCE,
                                                                threshold=THRESHOLD, threshold_mode="rel")
        self.best, self.best_epoch = math.inf, -1

    def step(self, *args):
        """The trainers call sched.step() once per epoch before validation; the decision needs the validation value, so
        that call does nothing here and observe() does the work."""

    def observe(self, epoch, value):
        self.sched.step(value)
        if value < self.best * (1 - THRESHOLD):
            self.best, self.best_epoch = value, epoch

    def reductions(self):
        return round(math.log(self.opt.param_groups[0]["lr"] / self.lr0) / math.log(FACTOR))

    def done(self, epoch):
        return self.reductions() >= MAX_REDUCTIONS and epoch - self.best_epoch >= STOP_AFTER

    def status(self, epoch):
        return f"plateau lr {self.opt.param_groups[0]['lr']:.2e} reductions {self.reductions()} best_epoch {self.best_epoch}"

    def state_dict(self):
        return {"sched": self.sched.state_dict(), "best": self.best, "best_epoch": self.best_epoch, "lr0": self.lr0}

    def load_state_dict(self, s):
        if "sched" not in s:
            raise SystemExit("checkpoint holds a cosine schedule: a --plateau run starts in a new folder")
        self.sched.load_state_dict(s["sched"]); self.best, self.best_epoch, self.lr0 = s["best"], s["best_epoch"], s["lr0"]
