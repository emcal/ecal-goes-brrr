---
title: "Crystal readout echo, first test"
description: "Simulation fix: problem, fix, pros and cons, plots."
---

**Status: deferred.** Tested 2026-12-27, wave 1. Reference: `w1-04`. [Meaning of the status](../../waves-and-phases/#results).

Simulation code. Before: HDGeant4 `d254de11`, halld_sim `5686ed19`, hdds `a325c2f6`. With the fix: HDGeant4 `d254de11`, halld_sim `50998727`, hdds `a325c2f6`.

## Problem

Large pulses in the outer crystals come back 181 ns later with 2.3% of the energy. The simulation has no echo.

## Fix tried

The simulation adds the copy to the outer crystals.

## Pros and cons

- **Pro:** The share of crystal blocks above 100 MeV with a second pulse rises from 0 to 0.125, against 0.151 in data. That row was used to size the echo.

- **Con:** The planned test could not see the effect, because its criteria count one pulse per block. No verdict was possible.

## What went up and what went down

Of the criteria that decide a verdict, 3 bins moved toward data and 0 away, by more than 3 times the noise and at least 0.1 tolerance. A change is counted in tolerances of the criterion: minus is closer to data. The tables show at most 8 bins each, the largest changes first.

### Closer to data

<div style="overflow-x:auto">

| Criterion | Bin | Data | Before | After | Change, tolerances | Before → after |
|---|---|---|---|---|---|---|
| crystals: share of blocks with two or more pulses in % (`T13-C`) | crystals, above 100 MeV | 15.1 | 0 | 12.5 | -8.3 | fail → open |
| glass: share of photons more than 2 ns from the bunch, away from the boundary and next to it in % (`T17-G`) | at boundary, above 4 GeV | 9.232 | 0 | 7.735 | -3.9 | fail → open |
| glass: share of photons more than 2 ns from the bunch, away from the boundary and next to it in % (`T17-G`) | at boundary, 2-4 GeV | 2.758 | 0 | 1.816 | -1.1 | fail → open |

</div>

### Further from data

None.

## Plots

Left: before. Right: with this fix. Points are data. The line is the simulation, scaled to the number of data entries in the drawn range. The lower part of a panel is simulation minus data, divided by the combined statistical error. Dashed curves are fits. How the plots are made: [Framework](../../framework/#how-to-read-the-plots).

Data: 49 runs of the 2025-01 run period, default calibration of the collaboration (`default` variation, with the load of 23 December). Simulation: `mc` variation. Both: database copy `ccdb-2026-12-27.sqlite`, calibration time 2026-12-27 12:00:00, reconstruction `halld_recon` `c9d9ff4f9`.

### crystals: share of blocks with two or more pulses

<img src="../../../figs/simulation-fix/w1-04/T13-C.webp" alt="Crystals: share of blocks with two or more pulses, 10-100 MeV: 0.216% before, 0.216% with the fix, 1.91% in data" loading="lazy" />

*Entries in a panel: data 40 478 412 to 40 478 412, simulation 1 388 to 1 388. No spectrum, under 1 000 simulated entries: crystals, above 100 MeV.* [Numbers of the spectrum](../../../figs/simulation-fix/w1-04/T13-C.csv)

### glass: share of photons more than 2 ns from the bunch, away from the boundary and next to it

<img src="../../../figs/simulation-fix/w1-04/T17-G.webp" alt="Glass: share of photons more than 2 ns from the bunch, at boundary, above 4 GeV: 0% before, 7.73% with the fix, 9.23% in data" loading="lazy" />

<img src="../../../figs/simulation-fix/w1-04/T17-G-trend.webp" alt="Glass: share of photons more than 2 ns from the bunch, at boundary, above 4 GeV: 0% before, 7.73% with the fix, 9.23% in data" loading="lazy" />

*Entries in a panel: data 19 507 to 53 464, simulation 3 689 to 8 669. Shown: the three bins that move most. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV.* [Numbers of the spectrum](../../../figs/simulation-fix/w1-04/T17-G.csv), [numbers of the values](../../../figs/simulation-fix/w1-04/T17-G-trend.csv)

## Not verified

The channel list was not read, so the source of the echo is not confirmed.

## Sources

Score table `space-simulation/perf/table-w1.csv`, plan and verdict `space-simulation/waves/w1/04-*/expectation.md`.
