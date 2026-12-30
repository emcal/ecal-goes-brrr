---
title: "Recorded random triggers on simulated events"
description: "Simulation fix: problem, fix, pros and cons, plots."
---

**Status: accepted.** Tested 2026-12-27, wave 1. Reference: `w1-05`. [Meaning of the status](../../waves-and-phases/#results).

Simulation code. Before: HDGeant4 `d254de11`, halld_sim `5686ed19`, hdds `a325c2f6`. With the fix: HDGeant4 `d254de11`, halld_sim `5686ed19`, hdds `a325c2f6`, the same code with recorded triggers added to the events.

## Problem

Real events hold pulses of other beam bunches inside the readout window. Simulated events had none.

## Fix tried

One recorded random trigger is laid on every simulated event. Nothing is fitted.

## Pros and cons

- **Pro:** Out-of-time hits appear at 42 to 92% of their rate in data.

- **Con:** 5 to 7% of the exclusive events are lost. Fewer events have exactly one vote for the beam bunch, 54% against 69% before and 92% in data.

## What went up and what went down

Of the criteria that decide a verdict, 14 bins moved toward data and 0 away, by more than 3 times the noise and at least 0.1 tolerance. A change is counted in tolerances of the criterion: minus is closer to data. The tables show at most 8 bins each, the largest changes first.

### Closer to data

<div style="overflow-x:auto">

| Criterion | Bin | Data | Before | After | Change, tolerances | Before → after |
|---|---|---|---|---|---|---|
| crystals: share of hits more than 10 ns from the bunch, by hit energy in % (`T12-C`) | crystals, 30-100 MeV | 52.92 | 0.2392 | 48.78 | -16.2 | fail → open |
| crystals: hits out of time per event (`H06-C`) | all | 8.667 | 0.02645 | 7.837 | -13.4 | fail → open |
| glass: hits out of time per event (`H06-G`) | all | 3.461 | 0.04233 | 3.022 | -11.5 | fail → open |
| crystals: share of hits more than 10 ns from the bunch, by hit energy in % (`T12-C`) | crystals, 0.1-0.3 GeV | 40.24 | 0 | 33.65 | -11.2 | fail → open |
| glass: share of hits more than 10 ns from the bunch, by hit energy in % (`T12-G`) | glass, 0.1-0.3 GeV | 26.26 | 0 | 18.12 | -6.0 | fail → open |
| glass: share of hits more than 10 ns from the bunch, by hit energy in % (`T12-G`) | glass, 30-100 MeV | 23.64 | 0.1927 | 17.33 | -5.7 | fail → open |
| crystals: share of the hit energy more than 10 ns from the bunch in % (`T11-C`) | all | 19.49 | 0.02422 | 15.99 | -5.3 | fail → open |
| crystals: share of hits more than 10 ns from the bunch, by hit energy in % (`T12-C`) | crystals, 0.3-1 GeV | 20.74 | 0 | 15.6 | -5.2 | fail → open |

</div>

### Further from data

None.

## Plots

Left: before. Right: with this fix. Points are data. The line is the simulation, scaled to the number of data entries in the drawn range. The lower part of a panel is simulation minus data, divided by the combined statistical error. Dashed curves are fits. How the plots are made: [Framework](../../framework/#how-to-read-the-plots).

Data: 49 runs of the 2025-01 run period, default calibration of the collaboration (`default` variation, with the load of 23 December). Simulation: `mc` variation. Both: database copy `ccdb-2026-12-27.sqlite`, calibration time 2026-12-27 12:00:00, reconstruction `halld_recon` `c9d9ff4f9`.

### crystals: hits out of time per event

<img src="../../../figs/simulation-fix/w1-05/H06-C-values.webp" alt="Crystals: hits out of time per event: 0.0265 before, 7.84 with the fix, 8.67 in data" loading="lazy" />

*No spectrum, under 1 000 simulated entries: all. The points are the values of the criterion with their errors.* [Numbers of the values](../../../figs/simulation-fix/w1-05/H06-C-values.csv)

### crystals: share of hits more than 10 ns from the bunch, by hit energy

<img src="../../../figs/simulation-fix/w1-05/T12-C.webp" alt="Crystals: share of hits more than 10 ns from the bunch, by hit energy, 30-100 MeV: 0.239% before, 48.8% with the fix, 52.9% in data" loading="lazy" />

<img src="../../../figs/simulation-fix/w1-05/T12-C-trend.webp" alt="Crystals: share of hits more than 10 ns from the bunch, by hit energy, 30-100 MeV: 0.239% before, 48.8% with the fix, 52.9% in data" loading="lazy" />

*Entries in a panel: data 27 691 806 to 27 691 806, simulation 836 to 1 974. No spectrum, under 1 000 simulated entries: crystals, 0.1-0.3 GeV; crystals, 0.3-1 GeV; crystals, above 1 GeV. Neighbouring bins with under 10 simulated entries are joined; where a joined bin still has under 10, the line is left open.* [Numbers of the spectrum](../../../figs/simulation-fix/w1-05/T12-C.csv), [numbers of the values](../../../figs/simulation-fix/w1-05/T12-C-trend.csv)

### glass: hits out of time per event

<img src="../../../figs/simulation-fix/w1-05/H06-G-values.webp" alt="Glass: hits out of time per event: 0.0423 before, 3.02 with the fix, 3.46 in data" loading="lazy" />

*No spectrum, under 1 000 simulated entries: all. The points are the values of the criterion with their errors.* [Numbers of the values](../../../figs/simulation-fix/w1-05/H06-G-values.csv)

### glass: share of hits more than 10 ns from the bunch, by hit energy

<img src="../../../figs/simulation-fix/w1-05/T12-G.webp" alt="Glass: share of hits more than 10 ns from the bunch, by hit energy, 30-100 MeV: 0.193% before, 17.3% with the fix, 23.6% in data" loading="lazy" />

<img src="../../../figs/simulation-fix/w1-05/T12-G-trend.webp" alt="Glass: share of hits more than 10 ns from the bunch, by hit energy, 0.1-0.3 GeV: 0% before, 18.1% with the fix, 26.3% in data" loading="lazy" />

*Entries in a panel: data 16 298 996 to 16 298 996, simulation 1 036 to 1 503. No spectrum, under 1 000 simulated entries: glass, 0.1-0.3 GeV; glass, 0.3-1 GeV; glass, above 1 GeV. Neighbouring bins with under 10 simulated entries are joined; where a joined bin still has under 10, the line is left open.* [Numbers of the spectrum](../../../figs/simulation-fix/w1-05/T12-G.csv), [numbers of the values](../../../figs/simulation-fix/w1-05/T12-G-trend.csv)

## Not verified

The missing part comes from the event itself or from what the merging drops. This is not separated.

## Sources

Score table `space-simulation/perf/table-w1.csv`, plan and verdict `space-simulation/waves/w1/05-*/expectation.md`.
