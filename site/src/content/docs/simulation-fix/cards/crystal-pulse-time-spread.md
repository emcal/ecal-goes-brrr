---
title: "Crystal pulse time spread by pulse height"
description: "Simulation fix: problem, fix, pros and cons, plots."
---

**Status: accepted.** Tested 2026-12-27, wave 1. Reference: `w1-01`. [Meaning of the status](../../waves-and-phases/#results).

Simulation code. Before: HDGeant4 `d254de11`, halld_sim `5686ed19`, hdds `a325c2f6`. With the fix: HDGeant4 `d254de11`, halld_sim `def4058c`, hdds `a325c2f6`.

ILRECO is the second shower finder of the collaboration. Criteria marked ILRECO use its showers, all others the standard finder.

## Problem

The simulation gives every crystal pulse the same 0.4 ns time spread. In data the time of a large pulse is known much better than that of a small one, so simulated photon times above 1 GeV were about twice too wide.

## Fix tried

The spread is a function of pulse height (`mcsmear`). Its size comes from time differences of neighbouring blocks in tuning runs.

## Pros and cons

- **Pro:** Largest gain in crystal time of all fixes so far. The simulation agrees much better with data in hit time, photon time and the time difference of two photons.

- **Con:** Photon times are now 8 to 21% too narrow against the bunch. Glass photon times lose 1.3 tolerances, because the old constant hid a missing spread at the crystal-glass boundary. The combined run with random triggers covers this.

## What went up and what went down

Of the criteria that decide a verdict, 27 bins moved toward data and 12 away, by more than 3 times the noise and at least 0.1 tolerance. A change is counted in tolerances of the criterion: minus is closer to data. The tables show at most 8 bins each, the largest changes first.

### Closer to data

<div style="overflow-x:auto">

| Criterion | Bin | Data | Before | After | Change, tolerances | Before → after |
|---|---|---|---|---|---|---|
| time difference of the two photons of a π⁰ in crystals: width in ns (`T14-C`) | crystals, 2-4 GeV | 0.3013 | 0.585 | 0.2677 | -8.3 | fail → open |
| crystals: width of the time of hits in π⁰ photons against the bunch in ns (`T02-C`) | crystals, above 1 GeV | 0.2354 | 0.418 | 0.2006 | -6.3 | fail → fail |
| crystals: width of the photon time against the bunch, away from the boundary and next to it in ns (`T16-C`) | inner, 2-4 GeV | 0.2338 | 0.417 | 0.1921 | -6.1 | fail → fail |
| crystals: photon time in units of its stated error, width (`T10-C`) | crystals, 2-4 GeV | 0.7811 | 1.391 | 0.6428 | -6.0 | fail → fail |
| crystals: width of the photon time against the bunch, the collaboration's showers in ns (`T09-C`) | crystals, 2-4 GeV | 0.2341 | 0.4169 | 0.1922 | -6.0 | fail → fail |
| crystals: width of the time of hits in π⁰ photons against the bunch in ns (`T02-C`) | crystals, 0.3-1 GeV | 0.2647 | 0.4246 | 0.2617 | -5.9 | fail → pass |
| crystals: width of the photon time against the bunch, away from the boundary and next to it in ns (`T16-C`) | inner, above 4 GeV | 0.2336 | 0.4101 | 0.1877 | -5.6 | fail → fail |
| crystals: width of the photon time against the bunch, the collaboration's showers in ns (`T09-C`) | crystals, above 4 GeV | 0.2336 | 0.4101 | 0.1877 | -5.6 | fail → fail |

</div>

### Further from data

<div style="overflow-x:auto">

| Criterion | Bin | Data | Before | After | Change, tolerances | Before → after |
|---|---|---|---|---|---|---|
| glass: width of the photon time against the bunch, away from the boundary and next to it in ns (`T16-G`) | at boundary, above 4 GeV | 0.3826 | 0.3535 | 0.244 | +2.9 | open → fail |
| time difference of the two photons of a π⁰ in crystals: width in ns (`T14-C`) | crystals, 0.5-1 GeV | 0.4999 | 0.5704 | 0.3089 | +2.4 | open → fail |
| glass: width of the photon time against the bunch, away from the boundary and next to it in ns (`T16-G`) | at boundary, 2-4 GeV | 0.3254 | 0.3355 | 0.252 | +1.9 | pass → fail |
| glass: width of the photon time against the bunch, away from the boundary and next to it in ns (`T16-G`) | at boundary, 1-2 GeV | 0.3473 | 0.3394 | 0.2858 | +1.5 | pass → fail |
| glass: width of the photon time against the bunch, the collaboration's showers in ns (`T09-G`) | glass, above 4 GeV | 0.3057 | 0.3137 | 0.2652 | +1.1 | pass → fail |
| glass: photon time in units of its stated error, width (`T10-G`) | glass, above 4 GeV | 1.095 | 1.131 | 0.9561 | +0.9 | pass → fail |
| glass: width of the photon time against the bunch, the collaboration's showers in ns (`T09-G`) | glass, 1-2 GeV | 0.3287 | 0.3027 | 0.2863 | +0.5 | pass → fail |
| glass: photon time in units of its stated error, width (`T10-G`) | glass, 1-2 GeV | 1.182 | 1.088 | 1.031 | +0.5 | open → fail |

</div>

## Plots

Left: before. Right: with this fix. Points are data. The line is the simulation, scaled to the number of data entries in the drawn range. The lower part of a panel is simulation minus data, divided by the combined statistical error. Dashed curves are fits. How the plots are made: [Framework](../../framework/#how-to-read-the-plots).

Data: 49 runs of the 2025-01 run period, default calibration of the collaboration (`default` variation, with the load of 23 December). Simulation: `mc` variation. Both: database copy `ccdb-2026-12-27.sqlite`, calibration time 2026-12-27 12:00:00, reconstruction `halld_recon` `c9d9ff4f9`.

### crystals: centre of the time of hits in π⁰ photons against the bunch and width of the time of hits in π⁰ photons against the bunch

<img src="../../../figs/simulation-fix/w1-01/T01-C.webp" alt="Crystals: width of the time of hits in π⁰ photons against the bunch, above 1 GeV: 0.418 ns before, 0.201 ns with the fix, 0.235 ns in data" loading="lazy" />

<img src="../../../figs/simulation-fix/w1-01/T01-C-trend.webp" alt="Crystals: width of the time of hits in π⁰ photons against the bunch, above 1 GeV: 0.418 ns before, 0.201 ns with the fix, 0.235 ns in data" loading="lazy" />

*Entries in a panel: data 460 052 to 2 116 502, simulation 70 396 to 317 980. Shown: the three bins that move most. Outside the drawn range: 2.9% of data.* [Numbers of the spectrum](../../../figs/simulation-fix/w1-01/T01-C.csv), [numbers of the values](../../../figs/simulation-fix/w1-01/T01-C-trend.csv)

### crystals: centre of the photon time against the bunch, the collaboration's showers and width of the photon time against the bunch, the collaboration's showers

<img src="../../../figs/simulation-fix/w1-01/T08-C.webp" alt="Crystals: width of the photon time against the bunch, the collaboration's showers, 2-4 GeV: 0.417 ns before, 0.192 ns with the fix, 0.234 ns in data" loading="lazy" />

<img src="../../../figs/simulation-fix/w1-01/T08-C-trend.webp" alt="Crystals: width of the photon time against the bunch, the collaboration's showers, 2-4 GeV: 0.417 ns before, 0.192 ns with the fix, 0.234 ns in data" loading="lazy" />

*Entries in a panel: data 53 008 to 246 790, simulation 8 664 to 39 025. Shown: the three bins that move most.* [Numbers of the spectrum](../../../figs/simulation-fix/w1-01/T08-C.csv), [numbers of the values](../../../figs/simulation-fix/w1-01/T08-C-trend.csv)

### time difference of the two photons of a π⁰ in crystals: width

<img src="../../../figs/simulation-fix/w1-01/T14-C.webp" alt="Time difference of the two photons of a π⁰ in crystals: width, 2-4 GeV: 0.585 ns before, 0.268 ns with the fix, 0.301 ns in data" loading="lazy" />

<img src="../../../figs/simulation-fix/w1-01/T14-C-trend.webp" alt="Time difference of the two photons of a π⁰ in crystals: width, 2-4 GeV: 0.585 ns before, 0.268 ns with the fix, 0.301 ns in data" loading="lazy" />

*Entries in a panel: data 16 789 to 100 878, simulation 2 721 to 15 538. Outside the drawn range: 0.6% of data.* [Numbers of the spectrum](../../../figs/simulation-fix/w1-01/T14-C.csv), [numbers of the values](../../../figs/simulation-fix/w1-01/T14-C-trend.csv)

### glass: centre of the photon time against the bunch, the collaboration's showers and width of the photon time against the bunch, the collaboration's showers

<img src="../../../figs/simulation-fix/w1-01/T08-G.webp" alt="Glass: width of the photon time against the bunch, the collaboration's showers, above 4 GeV: 0.314 ns before, 0.265 ns with the fix, 0.306 ns in data" loading="lazy" />

<img src="../../../figs/simulation-fix/w1-01/T08-G-trend.webp" alt="Glass: width of the photon time against the bunch, the collaboration's showers, above 4 GeV: 0.314 ns before, 0.265 ns with the fix, 0.306 ns in data" loading="lazy" />

*Entries in a panel: data 31 950 to 86 955, simulation 5 632 to 15 382. Shown: the three bins that move most. Outside the drawn range: 1 to 3.3% of data.* [Numbers of the spectrum](../../../figs/simulation-fix/w1-01/T08-G.csv), [numbers of the values](../../../figs/simulation-fix/w1-01/T08-G-trend.csv)

## Not verified

Hits of 30-100 MeV come out at 0.85 ns, against 0.73 ns in data. Later measurements find two missing parts in the photon time: a shift of 0.08 ns common to all crystals of an event, and time offsets of single blocks.

## Sources

Score table `space-simulation/perf/table-w1.csv`, plan and verdict `space-simulation/waves/w1/01-*/expectation.md`.
