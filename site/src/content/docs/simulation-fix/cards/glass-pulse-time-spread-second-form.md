---
title: "Glass pulse time spread by pulse height, second form"
description: "Simulation fix: problem, fix, pros and cons, plots."
---

**Status: waiting.** Tested 2026-12-30, wave 2. Reference: `w2-06`. [Meaning of the status](../../waves-and-phases/#results).

Simulation code. Before: HDGeant4 `d254de11`, halld_sim `def4058c`, hdds `a325c2f6`. With the fix: HDGeant4 `d254de11`, halld_sim `e8f195ff`, hdds `a325c2f6`.

ILRECO is the second shower finder of the collaboration. Criteria marked ILRECO use its showers, all others the standard finder.

## Problem

The simulation gives every glass pulse a 0.4 ns time spread, while small real pulses scatter by more than 1 ns. The [first form](../glass-pulse-time-spread/) of a spread by pulse height made whole photons too wide.

## Fix tried

The size now comes from block pairs that hold the largest block of a photon, which leaves out the spread of the shower itself.

## Pros and cons

- **Pro:** Glass time gains almost as much as with the first form, seen in both runs.

- **Con:** Photon times above 4 GeV away from the crystal boundary get too wide. Data are late for small pulses and early for large ones, and a symmetric spread cannot make that. The decision is open.

## What went up and what went down

Of the criteria that decide a verdict, 19 bins moved toward data and 6 away, by more than 3 times the noise and at least 0.1 tolerance. A change is counted in tolerances of the criterion: minus is closer to data. The tables show at most 8 bins each, the largest changes first.

### Closer to data

<div style="overflow-x:auto">

| Criterion | Bin | Data | Before | After | Change, tolerances | Before → after |
|---|---|---|---|---|---|---|
| glass: width of the time of hits in π⁰ photons against the bunch in ns (`T02-G`) | glass, 30-100 MeV | 1.218 | 0.4483 | 0.9834 | -4.4 | fail → fail |
| glass: time of a photon's hits against its largest hit, width by distance in ns (`T04-G`) | glass, 1.5-3 pitches | 1.754 | 0.6027 | 1.26 | -3.7 | fail → fail |
| glass: time of a photon's hits against its largest hit, width by distance in ns (`T04-G`) | glass, below 1.5 pitches | 1.079 | 0.5868 | 0.9118 | -3.0 | fail → fail |
| glass: width of the time of hits in π⁰ photons against the bunch in ns (`T02-G`) | glass, 0.1-0.3 GeV | 0.7406 | 0.4548 | 0.6396 | -2.5 | fail → fail |
| glass: width of the photon time against the bunch, away from the boundary and next to it in ns (`T16-G`) | inner, 0.5-1 GeV | 0.4162 | 0.3026 | 0.3457 | -1.0 | fail → fail |
| glass: width of the photon time against the bunch, the collaboration's showers in ns (`T09-G`) | glass, 0.5-1 GeV | 0.42 | 0.3087 | 0.3498 | -1.0 | fail → fail |
| glass: photon time in units of its stated error, width (`T10-G`) | glass, 0.5-1 GeV | 1.509 | 1.113 | 1.26 | -1.0 | fail → fail |
| time difference of the two photons of a π⁰ in glass: width in ns (`T14-G`) | glass, 0.5-1 GeV | 0.514 | 0.414 | 0.4622 | -0.9 | fail → open |

</div>

### Further from data

<div style="overflow-x:auto">

| Criterion | Bin | Data | Before | After | Change, tolerances | Before → after |
|---|---|---|---|---|---|---|
| glass: width of the photon time against the bunch, away from the boundary and next to it in ns (`T16-G`) | inner, above 4 GeV | 0.2716 | 0.2793 | 0.3009 | +0.8 | pass → open |
| glass: width of the photon time against the bunch, ILRECO showers in ns (`T09i-G`) | glass, 2-4 GeV | 0.2866 | 0.2871 | 0.3032 | +0.6 | pass → pass |
| glass: width of the photon time against the bunch, away from the boundary and next to it in ns (`T16-G`) | inner, 2-4 GeV | 0.2704 | 0.28 | 0.2948 | +0.5 | pass → open |
| glass: width of the photon time against the bunch, ILRECO showers in ns (`T09i-G`) | glass, 1-2 GeV | 0.2988 | 0.2967 | 0.3128 | +0.4 | pass → pass |
| glass: width of the time of hits in π⁰ photons against the bunch in ns (`T02-G`) | glass, above 1 GeV | 0.4544 | 0.4475 | 0.4708 | +0.2 | pass → pass |
| time difference of the two photons of a π⁰ in glass: width in ns (`T14-G`) | glass, 2-4 GeV | 0.399 | 0.3899 | 0.4141 | +0.2 | pass → pass |

</div>

## Plots

Left: before. Right: with this fix. Points are data. The line is the simulation, scaled to the number of data entries in the drawn range. The lower part of a panel is simulation minus data, divided by the combined statistical error. Dashed curves are fits. How the plots are made: [Framework](../../framework/#how-to-read-the-plots).

Data: 49 runs of the 2025-01 run period, default calibration of the collaboration (`default` variation, with the load of 23 December). Simulation: `mc` variation. Both: database copy `ccdb-2026-12-27.sqlite`, calibration time 2026-12-27 12:00:00, reconstruction `halld_recon` `c9d9ff4f9`.

### glass: centre of the time of hits in π⁰ photons against the bunch and width of the time of hits in π⁰ photons against the bunch

<img src="../../../figs/simulation-fix/w2-06/T01-G.webp" alt="Glass: width of the time of hits in π⁰ photons against the bunch, 30-100 MeV: 0.448 ns before, 0.983 ns with the fix, 1.22 ns in data" loading="lazy" />

<img src="../../../figs/simulation-fix/w2-06/T01-G-trend.webp" alt="Glass: width of the time of hits in π⁰ photons against the bunch, 30-100 MeV: 0.448 ns before, 0.983 ns with the fix, 1.22 ns in data" loading="lazy" />

*Entries in a panel: data 175 795 to 637 620, simulation 31 413 to 129 014. Shown: the three bins that move most. Outside the drawn range: 7.2% of data.* [Numbers of the spectrum](../../../figs/simulation-fix/w2-06/T01-G.csv), [numbers of the values](../../../figs/simulation-fix/w2-06/T01-G-trend.csv)

### glass: centre of the photon time against the bunch, the collaboration's showers and width of the photon time against the bunch, the collaboration's showers

<img src="../../../figs/simulation-fix/w2-06/T08-G.webp" alt="Glass: width of the photon time against the bunch, the collaboration's showers, 0.5-1 GeV: 0.309 ns before, 0.35 ns with the fix, 0.42 ns in data" loading="lazy" />

<img src="../../../figs/simulation-fix/w2-06/T08-G-trend.webp" alt="Glass: width of the photon time against the bunch, the collaboration's showers, 0.5-1 GeV: 0.309 ns before, 0.35 ns with the fix, 0.42 ns in data" loading="lazy" />

*Entries in a panel: data 20 842 to 86 955, simulation 3 612 to 16 407. Shown: the three bins that move most. Outside the drawn range: 3.3% of data.* [Numbers of the spectrum](../../../figs/simulation-fix/w2-06/T08-G.csv), [numbers of the values](../../../figs/simulation-fix/w2-06/T08-G-trend.csv)

### glass: centre of the photon time against the bunch, away from the boundary and next to it and width of the photon time against the bunch, away from the boundary and next to it

<img src="../../../figs/simulation-fix/w2-06/T15-G.webp" alt="Glass: width of the photon time against the bunch, inner, 0.5-1 GeV: 0.303 ns before, 0.346 ns with the fix, 0.416 ns in data" loading="lazy" />

<img src="../../../figs/simulation-fix/w2-06/T15-G-trend.webp" alt="Glass: width of the photon time against the bunch, inner, 0.5-1 GeV: 0.303 ns before, 0.346 ns with the fix, 0.416 ns in data" loading="lazy" />

*Entries in a panel: data 16 623 to 53 464, simulation 2 862 to 9 376. Shown: the three bins that move most. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV.* [Numbers of the spectrum](../../../figs/simulation-fix/w2-06/T15-G.csv), [numbers of the values](../../../figs/simulation-fix/w2-06/T15-G-trend.csv)

### glass: centre of the photon time against the bunch, ILRECO showers and width of the photon time against the bunch, ILRECO showers

<img src="../../../figs/simulation-fix/w2-06/T08i-G.webp" alt="Glass: width of the photon time against the bunch, ILRECO showers, 0.5-1 GeV: 0.313 ns before, 0.353 ns with the fix, 0.338 ns in data" loading="lazy" />

<img src="../../../figs/simulation-fix/w2-06/T08i-G-trend.webp" alt="Glass: width of the photon time against the bunch, ILRECO showers, 0.5-1 GeV: 0.313 ns before, 0.353 ns with the fix, 0.338 ns in data" loading="lazy" />

*Entries in a panel: data 19 946 to 71 716, simulation 3 552 to 12 448. Shown: the three bins that move most. Outside the drawn range: 0.6% of data.* [Numbers of the spectrum](../../../figs/simulation-fix/w2-06/T08i-G.csv), [numbers of the values](../../../figs/simulation-fix/w2-06/T08i-G-trend.csv)

## Not verified

The form with a late tail was not tried.

## Sources

Score table `space-simulation/perf/table-w2.csv`, plan and verdict `space-simulation/waves/w2/06-*/expectation.md`.
