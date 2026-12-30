---
title: "Small pulse ahead of a large glass pulse, second form"
description: "Simulation fix: problem, fix, pros and cons, plots."
---

**Status: parked.** Tested 2026-12-30, wave 2. Reference: `w2-02`. [Meaning of the status](../../waves-and-phases/#results).

Simulation code. Before: HDGeant4 `d254de11`, halld_sim `def4058c`, hdds `a325c2f6`. With the fix: HDGeant4 `d254de11`, halld_sim `cd48811f`, hdds `a325c2f6`.

ILRECO is the second shower finder of the collaboration. Criteria marked ILRECO use its showers, all others the standard finder.

## Problem

In real glass 1 to 25% of the pulses of 0.2 to 2 GeV have a small pulse 8 to 11 ns ahead in the same block, with 3 to 15% of the energy. The simulation has none. The [first form](../early-pulse-first-form/) added too many blocks.

## Fix tried

The small pulse comes 8 to 10 ns ahead, and the glass energy scale is set again so that the photon energy stays the same.

## Pros and cons

- **Pro:** In the window 5 to 10 ns before the bunch the simulation now has 5.5% of the hits of 30-100 MeV, against 6.6% in data. Before, it had none.

- **Con:** Glass photons above 4 GeV still get too many blocks, and their time moves 0.07 ns early.

## What went up and what went down

Of the criteria that decide a verdict, 17 bins moved toward data and 28 away, by more than 3 times the noise and at least 0.1 tolerance. A change is counted in tolerances of the criterion: minus is closer to data. The tables show at most 8 bins each, the largest changes first.

### Closer to data

<div style="overflow-x:auto">

| Criterion | Bin | Data | Before | After | Change, tolerances | Before → after |
|---|---|---|---|---|---|---|
| glass: share of blocks with two or more pulses in % (`T13-G`) | glass, above 100 MeV | 39.89 | 1.78 | 9.771 | -2.0 | fail → fail |
| glass: width of the photon time against the bunch, away from the boundary and next to it in ns (`T16-G`) | inner, 0.5-1 GeV | 0.4162 | 0.3026 | 0.3834 | -1.9 | fail → open |
| glass: share of hits in π⁰ photons more than 4 ns from the bunch in % (`T03-G`) | glass, 30-100 MeV | 13.21 | 0.09456 | 5.708 | -1.9 | fail → fail |
| glass: width of the photon time against the bunch, the collaboration's showers in ns (`T09-G`) | glass, 0.5-1 GeV | 0.42 | 0.3087 | 0.3839 | -1.8 | fail → open |
| glass: photon time in units of its stated error, width (`T10-G`) | glass, 0.5-1 GeV | 1.509 | 1.113 | 1.381 | -1.8 | fail → open |
| time difference of the two photons of a π⁰ in glass: width in ns (`T14-G`) | glass, 0.5-1 GeV | 0.514 | 0.414 | 0.4779 | -1.2 | fail → open |
| glass: median energy of the blocks of π⁰ photons in MeV (`H01-G`) | glass, above 4 GeV | 65.59 | 75.58 | 71.52 | -1.2 | fail → fail |
| glass: photon time in units of its stated error, width (`T10-G`) | glass, 1-2 GeV | 1.182 | 1.037 | 1.146 | -0.9 | open → pass |

</div>

### Further from data

<div style="overflow-x:auto">

| Criterion | Bin | Data | Before | After | Change, tolerances | Before → after |
|---|---|---|---|---|---|---|
| glass: blocks above 10 MeV in a π⁰ photon (`H03-G`) | inner, above 4 GeV | 12.8 | 13.51 | 13.99 | +1.4 | fail → fail |
| glass: blocks above 30 MeV in a π⁰ photon (`H04-G`) | inner, above 4 GeV | 10.08 | 11.36 | 11.67 | +1.2 | fail → fail |
| glass: median energy of the blocks of π⁰ photons in MeV (`H01-G`) | glass, 0.5-1 GeV | 52.86 | 52.35 | 49.22 | +1.2 | pass → open |
| η, both photons in glass: peak position, ILRECO in MeV (`D03i-G`) | both photons in glass | 549.6 | 548.2 | 545 | +1.2 | open → open |
| π⁰, both photons in glass: peak position, ILRECO in MeV (`D01i-G`) | both photons in glass, 2-4 GeV | 136.7 | 135.8 | 135 | +1.2 | open → fail |
| glass: blocks above 10 MeV in a π⁰ photon (`H03-G`) | inner, 2-4 GeV | 9.968 | 10.93 | 11.24 | +0.9 | fail → fail |
| glass: blocks above 30 MeV in a π⁰ photon (`H04-G`) | inner, 2-4 GeV | 7.283 | 8.242 | 8.441 | +0.8 | fail → fail |
| glass: blocks above 30 MeV in a π⁰ photon (`H04-G`) | inner, 1-2 GeV | 4.986 | 5.354 | 5.548 | +0.8 | fail → fail |

</div>

## Plots

Left: before. Right: with this fix. Points are data. The line is the simulation, scaled to the number of data entries in the drawn range. The lower part of a panel is simulation minus data, divided by the combined statistical error. Dashed curves are fits. How the plots are made: [Framework](../../framework/#how-to-read-the-plots).

Data: 49 runs of the 2025-01 run period, default calibration of the collaboration (`default` variation, with the load of 23 December). Simulation: `mc` variation. Both: database copy `ccdb-2026-12-27.sqlite`, calibration time 2026-12-27 12:00:00, reconstruction `halld_recon` `c9d9ff4f9`.

### glass: share of hits in π⁰ photons more than 4 ns from the bunch

<img src="../../../figs/simulation-fix/w2-02/T03-G.webp" alt="Glass: share of hits in π⁰ photons more than 4 ns from the bunch, 30-100 MeV: 0.0946% before, 5.71% with the fix, 13.2% in data" loading="lazy" />

<img src="../../../figs/simulation-fix/w2-02/T03-G-trend.webp" alt="Glass: share of hits in π⁰ photons more than 4 ns from the bunch, 30-100 MeV: 0.0946% before, 5.71% with the fix, 13.2% in data" loading="lazy" />

*Entries in a panel: data 188 566 to 637 620, simulation 35 587 to 135 124. Shown: the three bins that move most.* [Numbers of the spectrum](../../../figs/simulation-fix/w2-02/T03-G.csv), [numbers of the values](../../../figs/simulation-fix/w2-02/T03-G-trend.csv)

### glass: centre of the photon time against the bunch, the collaboration's showers and width of the photon time against the bunch, the collaboration's showers

<img src="../../../figs/simulation-fix/w2-02/T08-G.webp" alt="Glass: width of the photon time against the bunch, the collaboration's showers, 0.5-1 GeV: 0.309 ns before, 0.384 ns with the fix, 0.42 ns in data" loading="lazy" />

<img src="../../../figs/simulation-fix/w2-02/T08-G-trend.webp" alt="Glass: width of the photon time against the bunch, the collaboration's showers, 0.5-1 GeV: 0.309 ns before, 0.384 ns with the fix, 0.42 ns in data" loading="lazy" />

*Entries in a panel: data 20 842 to 56 065, simulation 3 602 to 10 394. Shown: the three bins that move most. Outside the drawn range: 1% of data.* [Numbers of the spectrum](../../../figs/simulation-fix/w2-02/T08-G.csv), [numbers of the values](../../../figs/simulation-fix/w2-02/T08-G-trend.csv)

### glass: blocks above 30 MeV in a π⁰ photon

<img src="../../../figs/simulation-fix/w2-02/H04-G.webp" alt="Glass: blocks above 30 MeV in a π⁰ photon, inner, above 4 GeV: 11.4 before, 11.7 with the fix, 10.1 in data" loading="lazy" />

<img src="../../../figs/simulation-fix/w2-02/H04-G-trend.webp" alt="Glass: blocks above 30 MeV in a π⁰ photon, inner, above 4 GeV: 11.4 before, 11.7 with the fix, 10.1 in data" loading="lazy" />

*Entries in a panel: data 22 131 to 53 464, simulation 4 073 to 9 376. Shown: the three bins that move most. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV.* [Numbers of the spectrum](../../../figs/simulation-fix/w2-02/H04-G.csv), [numbers of the values](../../../figs/simulation-fix/w2-02/H04-G-trend.csv)

## Not verified

What makes the early pulse is not known.

## Sources

Score table `space-simulation/perf/table-w2.csv`, plan and verdict `space-simulation/waves/w2/02-*/expectation.md`.
