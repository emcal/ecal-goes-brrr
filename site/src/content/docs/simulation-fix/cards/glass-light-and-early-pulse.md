---
title: "Cherenkov light and early pulse in glass together"
description: "Simulation fix: problem, fix, pros and cons, plots."
---

**Status: parked.** Tested 2026-12-30, wave 2. Reference: `w2-05`. [Meaning of the status](../../waves-and-phases/#results).

Simulation code. Before: HDGeant4 `d254de11`, halld_sim `def4058c`, hdds `a325c2f6`. With the fix: HDGeant4 `b1701b0b`, halld_sim `cd48811f`, hdds `a325c2f6`.

ILRECO is the second shower finder of the collaboration. Criteria marked ILRECO use its showers, all others the standard finder.

## Problem

Alone, the [Cherenkov light](../glass-cherenkov-light/) removes blocks and the [early pulse](../early-pulse-second-form/) adds blocks. Each one made another criterion worse.

## Fix tried

Both in one run, to see whether the two effects add up.

## Pros and cons

- **Pro:** They do. Above 4 GeV the number of glass blocks agrees with data within tolerance.

- **Con:** Two errors cancel in the block count. The largest block still holds too much energy, and the π⁰ peak of the standard shower finder is 2.6 MeV high below 2 GeV.

## What went up and what went down

Of the criteria that decide a verdict, 71 bins moved toward data and 39 away, by more than 3 times the noise and at least 0.1 tolerance. A change is counted in tolerances of the criterion: minus is closer to data. The tables show at most 8 bins each, the largest changes first.

### Closer to data

<div style="overflow-x:auto">

| Criterion | Bin | Data | Before | After | Change, tolerances | Before → after |
|---|---|---|---|---|---|---|
| glass: blocks above 30 MeV in a π⁰ photon (`H04-G`) | inner, above 4 GeV | 10.08 | 11.36 | 9.922 | -4.5 | fail → pass |
| glass: blocks above 30 MeV in a π⁰ photon (`H04-G`) | inner, 2-4 GeV | 7.283 | 8.242 | 7.125 | -3.2 | fail → pass |
| crystals: width of a π⁰ photon's shower, ILRECO (`S02i-C`) | at boundary, above 4 GeV | 0.9034 | 1 | 0.8987 | -2.0 | fail → pass |
| glass: share of hits in π⁰ photons more than 4 ns from the bunch in % (`T03-G`) | glass, 30-100 MeV | 13.21 | 0.09456 | 6.171 | -2.0 | fail → fail |
| glass: width of the photon time against the bunch, away from the boundary and next to it in ns (`T16-G`) | inner, 0.5-1 GeV | 0.4162 | 0.3026 | 0.3832 | -1.9 | fail → open |
| glass: share of blocks with two or more pulses in % (`T13-G`) | glass, above 100 MeV | 39.89 | 1.78 | 9.316 | -1.9 | fail → fail |
| crystals: width of a π⁰ photon's shower, ILRECO (`S02i-C`) | at boundary, 2-4 GeV | 0.8125 | 0.8917 | 0.8151 | -1.9 | fail → pass |
| glass: photon time in units of its stated error, width (`T10-G`) | glass, 0.5-1 GeV | 1.509 | 1.113 | 1.392 | -1.8 | fail → open |

</div>

### Further from data

<div style="overflow-x:auto">

| Criterion | Bin | Data | Before | After | Change, tolerances | Before → after |
|---|---|---|---|---|---|---|
| glass: share of a π⁰ photon's energy in its largest block, ILRECO (`S01i-G`) | inner, above 4 GeV | 0.5653 | 0.5719 | 0.6141 | +1.5 | pass → fail |
| glass: share of a π⁰ photon's energy in its largest block (`S01-G`) | inner, above 4 GeV | 0.5696 | 0.5828 | 0.6187 | +1.3 | pass → fail |
| glass: share of a π⁰ photon's energy in its largest block (`S01-G`) | inner, 2-4 GeV | 0.5894 | 0.5885 | 0.6252 | +1.2 | pass → fail |
| glass: blocks above 10 MeV in a π⁰ photon (`H03-G`) | at boundary, above 4 GeV | 7.314 | 7.318 | 6.897 | +1.2 | pass → open |
| π⁰, both photons in glass: peak position, ILRECO in MeV (`D01i-G`) | both photons in glass, 2-4 GeV | 136.7 | 135.8 | 135 | +1.1 | open → fail |
| glass: share of a π⁰ photon's energy in its largest block (`S01-G`) | inner, 1-2 GeV | 0.6088 | 0.6096 | 0.6419 | +1.1 | pass → open |
| glass: median energy of the blocks of π⁰ photons in MeV (`H01-G`) | glass, 0.5-1 GeV | 52.86 | 52.35 | 56.11 | +1.0 | pass → open |
| glass: share of a π⁰ photon's energy in its largest block, ILRECO (`S01i-G`) | inner, 2-4 GeV | 0.5875 | 0.5807 | 0.6232 | +1.0 | pass → fail |

</div>

## Plots

Left: before. Right: with this fix. Points are data. The line is the simulation, scaled to the number of data entries in the drawn range. The lower part of a panel is simulation minus data, divided by the combined statistical error. Dashed curves are fits. How the plots are made: [Framework](../../framework/#how-to-read-the-plots).

Data: 49 runs of the 2025-01 run period, default calibration of the collaboration (`default` variation, with the load of 23 December). Simulation: `mc` variation. Both: database copy `ccdb-2026-12-27.sqlite`, calibration time 2026-12-27 12:00:00, reconstruction `halld_recon` `c9d9ff4f9`.

### glass: blocks above 30 MeV in a π⁰ photon

<img src="../../../figs/simulation-fix/w2-05/H04-G.webp" alt="Glass: blocks above 30 MeV in a π⁰ photon, inner, above 4 GeV: 11.4 before, 9.92 with the fix, 10.1 in data" loading="lazy" />

<img src="../../../figs/simulation-fix/w2-05/H04-G-trend.webp" alt="Glass: blocks above 30 MeV in a π⁰ photon, inner, above 4 GeV: 11.4 before, 9.92 with the fix, 10.1 in data" loading="lazy" />

*Entries in a panel: data 22 131 to 53 464, simulation 4 073 to 9 495. Shown: the three bins that move most. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV.* [Numbers of the spectrum](../../../figs/simulation-fix/w2-05/H04-G.csv), [numbers of the values](../../../figs/simulation-fix/w2-05/H04-G-trend.csv)

### glass: blocks above 10 MeV in a π⁰ photon

<img src="../../../figs/simulation-fix/w2-05/H03-G.webp" alt="Glass: blocks above 10 MeV in a π⁰ photon, inner, 2-4 GeV: 10.9 before, 9.51 with the fix, 9.97 in data" loading="lazy" />

<img src="../../../figs/simulation-fix/w2-05/H03-G-trend.webp" alt="Glass: blocks above 10 MeV in a π⁰ photon, inner, 2-4 GeV: 10.9 before, 9.51 with the fix, 9.97 in data" loading="lazy" />

*Entries in a panel: data 22 131 to 53 464, simulation 4 073 to 9 495. Shown: the three bins that move most. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV.* [Numbers of the spectrum](../../../figs/simulation-fix/w2-05/H03-G.csv), [numbers of the values](../../../figs/simulation-fix/w2-05/H03-G-trend.csv)

### glass: share of a π⁰ photon's energy in its largest block

<img src="../../../figs/simulation-fix/w2-05/S01-G.webp" alt="Glass: share of a π⁰ photon's energy in its largest block, at boundary, above 4 GeV: 0.6 before, 0.65 with the fix, 0.625 in data" loading="lazy" />

<img src="../../../figs/simulation-fix/w2-05/S01-G-trend.webp" alt="Glass: share of a π⁰ photon's energy in its largest block, at boundary, above 4 GeV: 0.6 before, 0.65 with the fix, 0.625 in data" loading="lazy" />

*Entries in a panel: data 19 507 to 53 464, simulation 3 563 to 9 495. Shown: the three bins that move most. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV.* [Numbers of the spectrum](../../../figs/simulation-fix/w2-05/S01-G.csv), [numbers of the values](../../../figs/simulation-fix/w2-05/S01-G-trend.csv)

### π⁰, both photons in glass: peak position and peak width

<img src="../../../figs/simulation-fix/w2-05/D01-G.webp" alt="π⁰, both photons in glass: peak position, 1-2 GeV: 137.3 MeV before, 137.8 MeV with the fix, 135.2 MeV in data" loading="lazy" />

<img src="../../../figs/simulation-fix/w2-05/D01-G-trend.webp" alt="π⁰, both photons in glass: peak position, 1-2 GeV: 137.3 MeV before, 137.8 MeV with the fix, 135.2 MeV in data" loading="lazy" />

*Entries in a panel: data 7 871 to 30 214, simulation 1 471 to 5 531. Outside the drawn range: 41 to 47.3% of data, 0.5 to 2.2% of the simulation.* [Numbers of the spectrum](../../../figs/simulation-fix/w2-05/D01-G.csv), [numbers of the values](../../../figs/simulation-fix/w2-05/D01-G-trend.csv)

## Not verified

No repair of the light in the central block was tried.

## Sources

Score table `space-simulation/perf/table-w2.csv`, plan and verdict `space-simulation/waves/w2/05-*/expectation.md`.
