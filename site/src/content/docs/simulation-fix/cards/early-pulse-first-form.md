---
title: "Small pulse ahead of a large pulse, first form"
description: "Simulation fix: problem, fix, pros and cons, plots."
---

**Status: parked.** Tested 2026-12-27, wave 1. Reference: `w1-03`. [Meaning of the status](../../waves-and-phases/#results).

Simulation code. Before: HDGeant4 `d254de11`, halld_sim `5686ed19`, hdds `a325c2f6`. With the fix: HDGeant4 `d254de11`, halld_sim `b378da74`, hdds `a325c2f6`.

## Problem

In data 1 to 25% of the pulses have a small pulse 6 to 10 ns ahead in the same block, with 2 to 12% of the energy. The simulation has none. The cause is not known.

## Fix tried

The simulation adds the small pulse at the measured rate and size.

## Pros and cons

- **Pro:** The early bump in glass hit times appears, at 43% of its size in data.

- **Con:** The added pulse brings extra energy, so glass photons get too many blocks. Seen in both runs.

## What went up and what went down

Of the criteria that decide a verdict, 18 bins moved toward data and 32 away, by more than 3 times the noise and at least 0.1 tolerance. A change is counted in tolerances of the criterion: minus is closer to data. The tables show at most 8 bins each, the largest changes first.

### Closer to data

<div style="overflow-x:auto">

| Criterion | Bin | Data | Before | After | Change, tolerances | Before → after |
|---|---|---|---|---|---|---|
| glass: share of blocks with two or more pulses in % (`T13-G`) | glass, above 100 MeV | 39.89 | 0.2205 | 9.813 | -2.4 | fail → fail |
| crystals: share of blocks with two or more pulses in % (`T13-C`) | crystals, above 100 MeV | 15.1 | 0 | 3.198 | -2.1 | fail → fail |
| glass: width of the photon time against the bunch, away from the boundary and next to it in ns (`T16-G`) | inner, 0.5-1 GeV | 0.4162 | 0.3032 | 0.3902 | -2.1 | fail → pass |
| glass: share of hits in π⁰ photons more than 4 ns from the bunch in % (`T03-G`) | glass, 30-100 MeV | 13.21 | 0.00663 | 5.634 | -1.9 | fail → fail |
| glass: photon time in units of its stated error, width (`T10-G`) | glass, 0.5-1 GeV | 1.509 | 1.136 | 1.413 | -1.8 | fail → open |
| glass: width of the photon time against the bunch, the collaboration's showers in ns (`T09-G`) | glass, 0.5-1 GeV | 0.42 | 0.3159 | 0.3931 | -1.8 | fail → open |
| crystals: share of hits in π⁰ photons more than 4 ns from the bunch in % (`T03-C`) | crystals, 0.1-0.3 GeV | 0.6268 | 0.001491 | 0.7168 | -1.7 | fail → pass |
| crystals: share of hits in π⁰ photons more than 4 ns from the bunch in % (`T03-C`) | crystals, 30-100 MeV | 3.067 | 0.03428 | 2.546 | -1.6 | fail → pass |

</div>

### Further from data

<div style="overflow-x:auto">

| Criterion | Bin | Data | Before | After | Change, tolerances | Before → after |
|---|---|---|---|---|---|---|
| glass: blocks above 10 MeV in a π⁰ photon (`H03-G`) | inner, above 4 GeV | 12.8 | 13.51 | 14 | +1.4 | fail → fail |
| glass: blocks above 30 MeV in a π⁰ photon (`H04-G`) | inner, above 4 GeV | 10.08 | 11.37 | 11.68 | +1.3 | fail → fail |
| glass: median energy of the blocks of π⁰ photons in MeV (`H01-G`) | glass, 0.5-1 GeV | 52.86 | 52.19 | 48.97 | +1.2 | pass → open |
| glass: blocks above 10 MeV in a π⁰ photon (`H03-G`) | inner, 2-4 GeV | 9.968 | 10.94 | 11.23 | +0.8 | fail → fail |
| glass: blocks above 30 MeV in a π⁰ photon (`H04-G`) | inner, 2-4 GeV | 7.283 | 8.248 | 8.442 | +0.8 | fail → fail |
| glass: blocks above 30 MeV in a π⁰ photon (`H04-G`) | inner, 1-2 GeV | 4.986 | 5.362 | 5.553 | +0.8 | fail → fail |
| η, both photons in glass: peak position in MeV (`D03-G`) | both photons in glass | 550.1 | 557.1 | 559.2 | +0.8 | fail → fail |
| glass: blocks above 10 MeV in a π⁰ photon (`H03-G`) | inner, 1-2 GeV | 7.071 | 7.697 | 7.955 | +0.7 | fail → fail |

</div>

## Plots

Left: before. Right: with this fix. Points are data. The line is the simulation, scaled to the number of data entries in the drawn range. The lower part of a panel is simulation minus data, divided by the combined statistical error. Dashed curves are fits. How the plots are made: [Framework](../../framework/#how-to-read-the-plots).

Data: 49 runs of the 2025-01 run period, default calibration of the collaboration (`default` variation, with the load of 23 December). Simulation: `mc` variation. Both: database copy `ccdb-2026-12-27.sqlite`, calibration time 2026-12-27 12:00:00, reconstruction `halld_recon` `c9d9ff4f9`.

### glass: share of hits in π⁰ photons more than 4 ns from the bunch

<img src="../../../figs/simulation-fix/w1-03/T03-G.webp" alt="Glass: share of hits in π⁰ photons more than 4 ns from the bunch, 30-100 MeV: 0.00663% before, 5.63% with the fix, 13.2% in data" loading="lazy" />

<img src="../../../figs/simulation-fix/w1-03/T03-G-trend.webp" alt="Glass: share of hits in π⁰ photons more than 4 ns from the bunch, 30-100 MeV: 0.00663% before, 5.63% with the fix, 13.2% in data" loading="lazy" />

*Entries in a panel: data 188 566 to 637 620, simulation 33 524 to 129 787. Shown: the three bins that move most.* [Numbers of the spectrum](../../../figs/simulation-fix/w1-03/T03-G.csv), [numbers of the values](../../../figs/simulation-fix/w1-03/T03-G-trend.csv)

### glass: share of blocks with two or more pulses

<img src="../../../figs/simulation-fix/w1-03/T13-G.webp" alt="Glass: share of blocks with two or more pulses, 10-100 MeV: 0.15% before, 0.15% with the fix, 4.63% in data" loading="lazy" />

*Entries in a panel: data 33 431 702 to 33 431 702, simulation 1 999 to 1 999. No spectrum, under 1 000 simulated entries: glass, above 100 MeV.* [Numbers of the spectrum](../../../figs/simulation-fix/w1-03/T13-G.csv)

### glass: blocks above 10 MeV in a π⁰ photon

<img src="../../../figs/simulation-fix/w1-03/H03-G.webp" alt="Glass: blocks above 10 MeV in a π⁰ photon, inner, above 4 GeV: 13.5 before, 14 with the fix, 12.8 in data" loading="lazy" />

<img src="../../../figs/simulation-fix/w1-03/H03-G-trend.webp" alt="Glass: blocks above 10 MeV in a π⁰ photon, inner, above 4 GeV: 13.5 before, 14 with the fix, 12.8 in data" loading="lazy" />

*Entries in a panel: data 22 131 to 53 464, simulation 3 829 to 8 810. Shown: the three bins that move most. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV.* [Numbers of the spectrum](../../../figs/simulation-fix/w1-03/H03-G.csv), [numbers of the values](../../../figs/simulation-fix/w1-03/H03-G-trend.csv)

## Not verified

What makes the early pulse is not known: electronics or light in the glass.

## Sources

Score table `space-simulation/perf/table-w1.csv`, plan and verdict `space-simulation/waves/w1/03-*/expectation.md`.
