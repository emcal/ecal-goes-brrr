---
title: "Glass pulse time spread by pulse height, first form"
description: "Simulation fix: problem, fix, pros and cons, plots."
---

**Status: not accepted.** Tested 2026-12-27, wave 1. Reference: `w1-02`. [Meaning of the status](../../waves-and-phases/#results).

Simulation code. Before: HDGeant4 `d254de11`, halld_sim `5686ed19`, hdds `a325c2f6`. With the fix: HDGeant4 `d254de11`, halld_sim `e482b8ea`, hdds `a325c2f6`.

ILRECO is the second shower finder of the collaboration. Criteria marked ILRECO use its showers, all others the standard finder.

## Problem

Glass hits also get one 0.4 ns spread at every height, while small real pulses scatter by more than 1 ns.

## Fix tried

The spread is a function of pulse height, drawn separately for every block. Its size comes from pairs of outer blocks.

## Pros and cons

- **Pro:** Single hits agree with data much better.

- **Con:** Whole photons do not. Isolated ILRECO photons get too wide at 1-2 GeV and too narrow above 4 GeV, in both runs. Part of the spread is shared by all blocks of a photon, and this form has no such part.

## What went up and what went down

Of the criteria that decide a verdict, 13 bins moved toward data and 11 away, by more than 3 times the noise and at least 0.1 tolerance. A change is counted in tolerances of the criterion: minus is closer to data. The tables show at most 8 bins each, the largest changes first.

### Closer to data

<div style="overflow-x:auto">

| Criterion | Bin | Data | Before | After | Change, tolerances | Before → after |
|---|---|---|---|---|---|---|
| glass: time of a photon's hits against its largest hit, width by distance in ns (`T04-G`) | glass, 1.5-3 pitches | 1.754 | 0.6029 | 1.911 | -5.7 | fail → pass |
| glass: width of the time of hits in π⁰ photons against the bunch in ns (`T02-G`) | glass, 30-100 MeV | 1.218 | 0.4485 | 1.39 | -4.9 | fail → fail |
| glass: time of a photon's hits against its largest hit, width by distance in ns (`T04-G`) | glass, below 1.5 pitches | 1.079 | 0.5876 | 1.104 | -4.3 | fail → pass |
| glass: width of the time of hits in π⁰ photons against the bunch in ns (`T02-G`) | glass, 0.1-0.3 GeV | 0.7406 | 0.4541 | 0.7271 | -3.7 | fail → pass |
| glass: width of the photon time against the bunch, away from the boundary and next to it in ns (`T16-G`) | inner, 0.5-1 GeV | 0.4162 | 0.3032 | 0.4178 | -2.7 | fail → pass |
| glass: width of the photon time against the bunch, the collaboration's showers in ns (`T09-G`) | glass, 0.5-1 GeV | 0.42 | 0.3159 | 0.424 | -2.4 | fail → pass |
| glass: photon time in units of its stated error, width (`T10-G`) | glass, 0.5-1 GeV | 1.509 | 1.136 | 1.536 | -2.3 | fail → pass |
| glass: share of hits in π⁰ photons more than 4 ns from the bunch in % (`T03-G`) | glass, 30-100 MeV | 13.21 | 0.00663 | 6.9 | -2.3 | fail → fail |

</div>

### Further from data

<div style="overflow-x:auto">

| Criterion | Bin | Data | Before | After | Change, tolerances | Before → after |
|---|---|---|---|---|---|---|
| glass: width of the photon time against the bunch, ILRECO showers in ns (`T09i-G`) | glass, 1-2 GeV | 0.2988 | 0.2945 | 0.3625 | +2.0 | pass → fail |
| glass: width of the photon time against the bunch, ILRECO showers in ns (`T09i-G`) | glass, 0.5-1 GeV | 0.3383 | 0.316 | 0.4254 | +1.9 | open → fail |
| glass: width of the photon time against the bunch, ILRECO showers in ns (`T09i-G`) | glass, above 4 GeV | 0.3014 | 0.2902 | 0.2542 | +1.2 | pass → fail |
| glass: width of the time of hits in π⁰ photons against the bunch in ns (`T02-G`) | glass, above 1 GeV | 0.4544 | 0.4459 | 0.4184 | +0.6 | pass → pass |
| glass: width of the photon time against the bunch, away from the boundary and next to it in ns (`T16-G`) | inner, above 4 GeV | 0.2716 | 0.2818 | 0.2458 | +0.6 | pass → open |
| glass: width of the photon time against the bunch, away from the boundary and next to it in ns (`T16-G`) | at boundary, above 4 GeV | 0.3826 | 0.3535 | 0.334 | +0.5 | open → open |
| glass: width of the photon time against the bunch, the collaboration's showers in ns (`T09-G`) | glass, above 4 GeV | 0.3057 | 0.3137 | 0.2828 | +0.5 | pass → pass |
| glass: photon time in units of its stated error, width (`T10-G`) | glass, above 4 GeV | 1.095 | 1.131 | 1.02 | +0.4 | pass → pass |

</div>

## Plots

Left: before. Right: with this fix. Points are data. The line is the simulation, scaled to the number of data entries in the drawn range. The lower part of a panel is simulation minus data, divided by the combined statistical error. Dashed curves are fits. How the plots are made: [Framework](../../framework/#how-to-read-the-plots).

Data: 49 runs of the 2025-01 run period, default calibration of the collaboration (`default` variation, with the load of 23 December). Simulation: `mc` variation. Both: database copy `ccdb-2026-12-27.sqlite`, calibration time 2026-12-27 12:00:00, reconstruction `halld_recon` `c9d9ff4f9`.

### glass: centre of the time of hits in π⁰ photons against the bunch and width of the time of hits in π⁰ photons against the bunch

<img src="../../../figs/simulation-fix/w1-02/T01-G.webp" alt="Glass: width of the time of hits in π⁰ photons against the bunch, 30-100 MeV: 0.448 ns before, 1.39 ns with the fix, 1.22 ns in data" loading="lazy" />

<img src="../../../figs/simulation-fix/w1-02/T01-G-trend.webp" alt="Glass: width of the time of hits in π⁰ photons against the bunch, 30-100 MeV: 0.448 ns before, 1.39 ns with the fix, 1.22 ns in data" loading="lazy" />

*Entries in a panel: data 188 566 to 637 620, simulation 33 524 to 120 665. Shown: the three bins that move most. Outside the drawn range: 7.2% of data.* [Numbers of the spectrum](../../../figs/simulation-fix/w1-02/T01-G.csv), [numbers of the values](../../../figs/simulation-fix/w1-02/T01-G-trend.csv)

### glass: time of a photon's hits against its largest hit, width by distance

<img src="../../../figs/simulation-fix/w1-02/T04-G.webp" alt="Glass: time of a photon's hits against its largest hit, width by distance, 1.5-3 pitches: 0.603 ns before, 1.91 ns with the fix, 1.75 ns in data" loading="lazy" />

<img src="../../../figs/simulation-fix/w1-02/T04-G-trend.webp" alt="Glass: time of a photon's hits against its largest hit, width by distance, 1.5-3 pitches: 0.603 ns before, 1.91 ns with the fix, 1.75 ns in data" loading="lazy" />

*Entries in a panel: data 398 018 to 1 101 451, simulation 88 046 to 188 945. Not drawn, under 1 000 entries in data: glass, above 3 pitches. Outside the drawn range: 2.4 to 6.9% of data, 1% of the simulation.* [Numbers of the spectrum](../../../figs/simulation-fix/w1-02/T04-G.csv), [numbers of the values](../../../figs/simulation-fix/w1-02/T04-G-trend.csv)

### glass: centre of the photon time against the bunch, ILRECO showers and width of the photon time against the bunch, ILRECO showers

<img src="../../../figs/simulation-fix/w1-02/T08i-G.webp" alt="Glass: width of the photon time against the bunch, ILRECO showers, 0.5-1 GeV: 0.316 ns before, 0.425 ns with the fix, 0.338 ns in data" loading="lazy" />

<img src="../../../figs/simulation-fix/w1-02/T08i-G-trend.webp" alt="Glass: width of the photon time against the bunch, ILRECO showers, 0.5-1 GeV: 0.316 ns before, 0.425 ns with the fix, 0.338 ns in data" loading="lazy" />

*Entries in a panel: data 19 946 to 71 716, simulation 3 332 to 11 591. Shown: the three bins that move most. Outside the drawn range: 0.6% of data.* [Numbers of the spectrum](../../../figs/simulation-fix/w1-02/T08i-G.csv), [numbers of the values](../../../figs/simulation-fix/w1-02/T08i-G-trend.csv)

## Not verified

Only this form is ruled out. A spread with a narrow core, a late tail and a shared part was not tried.

## Sources

Score table `space-simulation/perf/table-w1.csv`, plan and verdict `space-simulation/waves/w1/02-*/expectation.md`.
