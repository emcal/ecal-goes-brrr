---
title: "Cherenkov light in lead glass"
description: "Simulation fix: problem, fix, pros and cons, plots."
---

**Status: parked.** Tested 2026-12-27, wave 1. Reference: `w1-06`. [Meaning of the status](../../waves-and-phases/#results).

Simulation code. Before: HDGeant4 `d254de11`, halld_sim `5686ed19`, hdds `a325c2f6`. With the fix: HDGeant4 `b1701b0b`, halld_sim `5686ed19`, hdds `a325c2f6`.

ILRECO is the second shower finder of the collaboration. Criteria marked ILRECO use its showers, all others the standard finder.

## Problem

Lead glass measures Cherenkov light, so slow electrons give no signal. HDGeant4 uses the deposited energy of every electron, which spreads glass showers over too many blocks.

## Fix tried

HDGeant4 computes the Cherenkov light of each step. The scale is set on simulated single photons.

## Pros and cons

- **Pro:** The number of glass blocks and the shower width move toward data.

- **Con:** The light is about a third too concentrated in the central block, so the block energies at 0.5-1 GeV and the share of the largest block above 4 GeV get worse. Seen in both runs.

## What went up and what went down

Of the criteria that decide a verdict, 51 bins moved toward data and 37 away, by more than 3 times the noise and at least 0.1 tolerance. A change is counted in tolerances of the criterion: minus is closer to data. The tables show at most 8 bins each, the largest changes first.

### Closer to data

<div style="overflow-x:auto">

| Criterion | Bin | Data | Before | After | Change, tolerances | Before → after |
|---|---|---|---|---|---|---|
| glass: hits in time per event (`H05-G`) | all | 11.91 | 15.33 | 12.95 | -4.0 | fail → open |
| glass: blocks above 30 MeV in a π⁰ photon (`H04-G`) | inner, above 4 GeV | 10.08 | 11.37 | 9.669 | -3.5 | fail → fail |
| glass: blocks above 30 MeV in a π⁰ photon (`H04-G`) | inner, 2-4 GeV | 7.283 | 8.248 | 6.959 | -2.6 | fail → fail |
| crystals: width of a π⁰ photon's shower, ILRECO (`S02i-C`) | at boundary, above 4 GeV | 0.9034 | 1 | 0.9015 | -2.1 | fail → pass |
| crystals: width of a π⁰ photon's shower, ILRECO (`S02i-C`) | at boundary, 2-4 GeV | 0.8125 | 0.8924 | 0.8138 | -1.9 | fail → pass |
| crystals: width of a π⁰ photon's shower, ILRECO (`S02i-C`) | at boundary, 1-2 GeV | 0.7432 | 0.8036 | 0.732 | -1.3 | open → pass |
| glass: width of a π⁰ photon's shower, ILRECO (`S02i-G`) | at boundary, 2-4 GeV | 0.6054 | 0.6579 | 0.5923 | -1.3 | fail → pass |
| photons next to the boundary whose crystal and glass parts were merged: share in % (`B07`) | at boundary | 66.51 | 77.9 | 74.46 | -1.1 | fail → fail |

</div>

### Further from data

<div style="overflow-x:auto">

| Criterion | Bin | Data | Before | After | Change, tolerances | Before → after |
|---|---|---|---|---|---|---|
| glass: median energy of the blocks of π⁰ photons in MeV (`H01-G`) | glass, 0.5-1 GeV | 52.86 | 52.19 | 60.86 | +2.8 | pass → fail |
| glass: blocks above 10 MeV in a π⁰ photon (`H03-G`) | at boundary, above 4 GeV | 7.314 | 7.304 | 6.691 | +1.8 | pass → fail |
| glass: median energy of the blocks of π⁰ photons in MeV (`H01-G`) | glass, 1-2 GeV | 53.14 | 51.27 | 59.34 | +1.6 | pass → fail |
| glass: share of a π⁰ photon's energy in its largest block, ILRECO (`S01i-G`) | inner, above 4 GeV | 0.5653 | 0.5731 | 0.6162 | +1.5 | pass → fail |
| glass: share of a π⁰ photon's energy in its largest block (`S01-G`) | inner, above 4 GeV | 0.5696 | 0.5839 | 0.6225 | +1.4 | pass → fail |
| glass: median energy of the blocks of π⁰ photons in MeV (`H01-G`) | glass, 2-4 GeV | 55.84 | 58.21 | 61.89 | +1.3 | open → fail |
| glass: share of a π⁰ photon's energy in its largest block (`S01-G`) | inner, 2-4 GeV | 0.5894 | 0.5886 | 0.6273 | +1.3 | pass → fail |
| glass: share of a π⁰ photon's energy in its largest block (`S01-G`) | inner, 1-2 GeV | 0.6088 | 0.6076 | 0.6448 | +1.1 | pass → open |

</div>

## Plots

Left: before. Right: with this fix. Points are data. The line is the simulation, scaled to the number of data entries in the drawn range. The lower part of a panel is simulation minus data, divided by the combined statistical error. Dashed curves are fits. How the plots are made: [Framework](../../framework/#how-to-read-the-plots).

Data: 49 runs of the 2025-01 run period, default calibration of the collaboration (`default` variation, with the load of 23 December). Simulation: `mc` variation. Both: database copy `ccdb-2026-12-27.sqlite`, calibration time 2026-12-27 12:00:00, reconstruction `halld_recon` `c9d9ff4f9`.

### glass: hits in time per event

<img src="../../../figs/simulation-fix/w1-06/H05-G-values.webp" alt="Glass: hits in time per event: 15.3 before, 12.9 with the fix, 11.9 in data" loading="lazy" />

*No spectrum, under 1 000 simulated entries: all. The points are the values of the criterion with their errors.* [Numbers of the values](../../../figs/simulation-fix/w1-06/H05-G-values.csv)

### glass: blocks above 30 MeV in a π⁰ photon

<img src="../../../figs/simulation-fix/w1-06/H04-G.webp" alt="Glass: blocks above 30 MeV in a π⁰ photon, inner, above 4 GeV: 11.4 before, 9.67 with the fix, 10.1 in data" loading="lazy" />

<img src="../../../figs/simulation-fix/w1-06/H04-G-trend.webp" alt="Glass: blocks above 30 MeV in a π⁰ photon, inner, above 4 GeV: 11.4 before, 9.67 with the fix, 10.1 in data" loading="lazy" />

*Entries in a panel: data 22 131 to 53 464, simulation 3 829 to 8 965. Shown: the three bins that move most. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV.* [Numbers of the spectrum](../../../figs/simulation-fix/w1-06/H04-G.csv), [numbers of the values](../../../figs/simulation-fix/w1-06/H04-G-trend.csv)

### glass: share of a π⁰ photon's energy in its largest block

<img src="../../../figs/simulation-fix/w1-06/S01-G.webp" alt="Glass: share of a π⁰ photon's energy in its largest block, at boundary, above 4 GeV: 0.6 before, 0.651 with the fix, 0.625 in data" loading="lazy" />

<img src="../../../figs/simulation-fix/w1-06/S01-G-trend.webp" alt="Glass: share of a π⁰ photon's energy in its largest block, at boundary, above 4 GeV: 0.6 before, 0.651 with the fix, 0.625 in data" loading="lazy" />

*Entries in a panel: data 19 507 to 53 464, simulation 3 433 to 8 965. Shown: the three bins that move most. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV.* [Numbers of the spectrum](../../../figs/simulation-fix/w1-06/S01-G.csv), [numbers of the values](../../../figs/simulation-fix/w1-06/S01-G-trend.csv)

### glass: median energy of the blocks of π⁰ photons

<img src="../../../figs/simulation-fix/w1-06/H01-G.webp" alt="Glass: median energy of the blocks of π⁰ photons, 0.5-1 GeV: 52.2 MeV before, 60.9 MeV with the fix, 52.9 MeV in data" loading="lazy" />

<img src="../../../figs/simulation-fix/w1-06/H01-G-trend.webp" alt="Glass: median energy of the blocks of π⁰ photons, 0.5-1 GeV: 52.2 MeV before, 60.9 MeV with the fix, 52.9 MeV in data" loading="lazy" />

*Entries in a panel: data 98 426 to 484 708, simulation 14 750 to 90 278. Shown: the three bins that move most. Outside the drawn range: 13.1 to 18.3% of data, 13.9 to 19.9% of the simulation.* [Numbers of the spectrum](../../../figs/simulation-fix/w1-06/H01-G.csv), [numbers of the values](../../../figs/simulation-fix/w1-06/H01-G-trend.csv)

## Not verified

Simulated photons with lower production cuts would show whether lost light of slow electrons is the reason. This was not run.

## Sources

Score table `space-simulation/perf/table-w1.csv`, plan and verdict `space-simulation/waves/w1/06-*/expectation.md`.
