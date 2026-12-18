---
title: Retraining with open-ended stopping
description: The five best photon-finding networks trained again from scratch with an open-ended stopping rule, and the first network tuned on events with real background laid on.
---

The five best photon-finding networks of the program are trained again from scratch, two copies each, on large graphics cards (A800). The training data and the network designs are the stored ones. Only the stopping rule changes: no fixed length, training goes on until the loss stops improving.

*Note, 18 December:* the readings below are of 9 December. The tuned copies became the parents of the real-data fine-tuning; see [Fine-tuning on real Compton photons](../internal/phase13-wave-a/).

**Reading of 9 December 2026, 19:25 UTC.** Four of ten copies had stopped. The stitched network's seed 11 ends 0.9% below its old copy's best loss (0.0998 against 0.1008): its loss has been flat for the 10 passes after its best pass (44), through two more step-size cuts. Its seed 12 stopped 2.5% above. The other networks are within 0-2% of their old copies, some still training.

**First mixed-tuning result.** The stitched network tuned on simulated events with real background laid on finds more photons of a pair once and right under background (53.0% → 55.9% at 1-2 GeV) and measures their energy much better (22.6% → 15.2%), with no loss in photons found on pure events. It also makes more fake showers, on mixed and on pure events (about +6-7%), which was not expected.

**Not known yet:** whether longer training beats the old copies. That is decided at the end, on the full set of efficiency and resolution numbers.

## The idea

A network learns by small steps that lower its loss, a number that measures how far its answers are from the truth on simulated events. The old copies were trained for a fixed 12 or 36 passes (epochs), with a step size that shrank smoothly to zero at the end. That fixed length may have stopped some of them while they were still improving.

Now each copy keeps its step size until the loss on held-back validation events has not improved by 0.1% for 5 passes. Then the step is cut to 0.3 of itself. After the third cut, training stops once 10 more passes bring no new best. The best pass is kept. Nothing else differs from the stored recipe. In the kit this is the `--plateau` option of every trainer (`kit/nets/ecal_plateau.py`).

## Validation loss per pass

One panel per training copy, so no curves overlap. The dashed line is the best validation loss of the stored copy (the best of its seeds). Dotted vertical lines mark a cut of the step size. Losses compare only within a network: each network weighs its loss differently.

![Validation loss per epoch of ten retraining copies against the stored copies' best](../../assets/retraining/RT-1-curves.png)

*Validation loss after each pass over the 2.38 million training events (84 000 validation events, simulation), 9 December 2026, 19:25 UTC (RT-1). Title of each panel: the best so far against the stored best; "stopped" when the stopping rule ended the run.*

| network | what it is | seed 11 | seed 12 | stored best |
|---|---|---|---|---|
| stitched network | the early network with the 4 cm crystal-glass join | −0.9% (best pass 44, stopped) | +2.5% (46, stopped) | 0.1008 |
| one-detector network | crystals and glass as one detector, centres anywhere; touching labels | +1.7% (54) | +0.1% (59) | 0.1675 |
| picture + distance bias | a third mechanism: a picture of each hit's neighbourhood | −0.4% (27) | +0.6% (23, stopped) | 0.0924 |
| peeling | removes one photon at a time; fewest extra showers | +0.7% (31) | +2.0% (27) | 0.0462 |
| peeling, touching labels | the same with touching labels | +0.8% (23) | 0.0% (33) | 0.0445 |

Read by eye: each step-size cut gives a drop, then the loss flattens; after the third cut the passes jitter by 0.5-3% around a flat level. Best pass in brackets. The one-detector network and the picture network choose their stopping point on their own loss with an added term, so their best pass on this plain loss can differ from where they stop.

Which trainer of the kit makes which network: [Training networks](../train/#the-network-families).

## Stitched network tuned on mixed events

The stitched network was copied at its stopping point (seed 11, pass 44) and tuned further twice: on mixed events (simulated events with a real random-trigger event laid on; the background energy carries no training weight, so the network stays a general reconstruction) and, as a control, on the pure simulated events of the same campaign. Both were scored once on 42 test tasks of every sample, pure and mixed, by the program's ruler; "found once and right" uses the strict and the loose tolerances.

| Test events, sample | Quantity (ruler name) | Start copy | Tuned on mixed | Tuned on pure (control) |
|---|---|---|---|---|
| mixed, photon pairs, 1-2 GeV | found once and right (`found_once_right`) | 53.0 ± 0.5% | 55.9% (+3.0) | 52.9% (−0.1) |
| mixed, photon pairs, 1-2 GeV | found right in the one-to-one assignment (`found_right_1to1`) | 59.5 ± 0.5% | 65.1% (+5.6) | 60.1% (+0.6) |
| mixed, photon pairs, 4-12 GeV | found once and right; one-to-one | 60.6%; 74.5% | +1.0; +2.6 | 0.0; −0.6 |
| mixed, photon pairs | energy resolution 1-2 GeV / 4-12 GeV | 22.6% / 7.3% | 15.2% / 6.0% | 22.0% / 7.5% |
| pure, photon pairs, 1-2 GeV | found once and right; one-to-one; energy resolution | 57.2%; 66.5%; 15.2% | +0.4; +0.6; 14.7% | +0.2; +0.4; 14.9% |
| mixed, photon pairs | fake showers per shower (`fake_showers_per_shower`) | 0.317 ± 0.002 | 0.336 | 0.331 |
| pure, photon pairs | fake showers per shower | 0.103 ± 0.001 | 0.111 | 0.108 |
| mixed, single photons | fake showers per shower | 0.543 ± 0.003 | 0.584 | 0.558 |
| mixed, all samples | real background showers kept per event | 0.454 | +0.069 | +0.033 |
| pure and mixed, π⁰, η | found right, energy resolution, π⁰ and η width | - | unchanged within errors | |

What was expected and written down before the reading, and what came out:

- **Met.** On mixed events the copy tuned on mixed events finds more photons of a pair once and right (+3.0 points, 6 errors) and measures their energy much better (1-2 GeV: 22.6% → 15.2%). The control tuned on pure events gains nothing there, so this gain comes from the mixed data. On pure events nothing is lost in photons found or in resolution.
- **Missed.** The expectation was fewer fake showers on mixed events and no change on pure events. Fakes rose instead: on mixed events by about 6% (pairs 0.317 → 0.336, single photons 0.543 → 0.584), and on pure events by 7% (pairs 0.103 → 0.111, about 4 errors). The control rose too, less (pure pairs 0.108, mixed single photons 0.558), so part of the rise comes from more training and part from the mixing.
- **Failure conditions** (fewer photons found on pure events by more than 2 errors, or real background showers lost): neither happened.

## Next steps

Each network is copied at its stopping point and tuned on mixed and on pure events, as above; the other four follow when they stop. When all ten have stopped: the best copy of each network, then every efficiency and resolution of the ruler on the simulation test split, old copy beside new: photons found once and right, extra showers, close pairs, η → π⁰γγ with all four photons right, energy and position resolution by energy and zone, π⁰ and η widths.

## Settings

Stopping: `ReduceLROnPlateau`, factor 0.3, patience 5, relative threshold 0.001; stop after 3 cuts and 10 passes without a new best. The peeling networks watch it only from pass 4, where their own-leftover term starts. Tuning on mixed events: the trainers' `--mask-other` option on training files made with `--mixed-with` (see [Training networks](../train/#mixed-events)).
