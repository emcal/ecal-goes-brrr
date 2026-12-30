---
title: "Crystal readout echo, second test"
description: "Simulation fix: problem, fix, pros and cons, plots."
---

**Status: deferred.** Tested 2026-12-30, wave 2. Reference: `w2-07`. [Meaning of the status](../../waves-and-phases/#results).

Simulation code. Before: HDGeant4 `d254de11`, halld_sim `def4058c`, hdds `a325c2f6`. With the fix: HDGeant4 `d254de11`, halld_sim `6807fb7a`, hdds `a325c2f6`.

## Problem

Some glass photons next to the crystals are about 4 ns late in data. The reconstruction merges crystal and glass showers without comparing times, so a crystal echo can make a photon late.

## Fix tried

Large pulses in the outer crystals get a copy 181 ns later with 2.3% of the energy, as in the [first test](../crystal-echo-first-test/). A new criterion measures the size of the delay.

## Pros and cons

- **Pro:** The echo makes these late photons, in 8.3% of the photons above 4 GeV next to the crystals against 9.2% in data.

- **Con:** The delay is 3.59 ns against 3.86 ns in data. The verdict waits for a criterion that counts every pulse of a block.

## What went up and what went down

Of the criteria that decide a verdict, 4 bins moved toward data and 0 away, by more than 3 times the noise and at least 0.1 tolerance. A change is counted in tolerances of the criterion: minus is closer to data. The tables show at most 8 bins each, the largest changes first.

### Closer to data

<div style="overflow-x:auto">

| Criterion | Bin | Data | Before | After | Change, tolerances | Before → after |
|---|---|---|---|---|---|---|
| crystals: share of blocks with two or more pulses in % (`T13-C`) | crystals, above 100 MeV | 15.1 | 2.791 | 10.38 | -5.0 | fail → fail |
| glass: share of photons more than 2 ns from the bunch, away from the boundary and next to it in % (`T17-G`) | at boundary, above 4 GeV | 9.232 | 0.08534 | 8.254 | -4.1 | fail → pass |
| glass: share of photons more than 2 ns from the bunch, away from the boundary and next to it in % (`T17-G`) | at boundary, 2-4 GeV | 2.758 | 0.07851 | 1.492 | -0.8 | fail → open |
| time difference of the two photons of a π⁰ in glass: width in ns (`T14-G`) | glass, 2-4 GeV | 0.399 | 0.3899 | 0.3951 | -0.1 | pass → pass |

</div>

### Further from data

None.

## Plots

Left: before. Right: with this fix. Points are data. The line is the simulation, scaled to the number of data entries in the drawn range. The lower part of a panel is simulation minus data, divided by the combined statistical error. Dashed curves are fits. How the plots are made: [Framework](../../framework/#how-to-read-the-plots).

Data: 49 runs of the 2025-01 run period, default calibration of the collaboration (`default` variation, with the load of 23 December). Simulation: `mc` variation. Both: database copy `ccdb-2026-12-27.sqlite`, calibration time 2026-12-27 12:00:00, reconstruction `halld_recon` `c9d9ff4f9`.

### glass: share of photons more than 2 ns from the bunch, away from the boundary and next to it

<img src="../../../figs/simulation-fix/w2-07/T17-G.webp" alt="Glass: share of photons more than 2 ns from the bunch, at boundary, above 4 GeV: 0.0853% before, 8.25% with the fix, 9.23% in data" loading="lazy" />

<img src="../../../figs/simulation-fix/w2-07/T17-G-trend.webp" alt="Glass: share of photons more than 2 ns from the bunch, at boundary, above 4 GeV: 0.0853% before, 8.25% with the fix, 9.23% in data" loading="lazy" />

*Entries in a panel: data 19 507 to 53 464, simulation 3 820 to 9 376. Shown: the three bins that move most. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV.* [Numbers of the spectrum](../../../figs/simulation-fix/w2-07/T17-G.csv), [numbers of the values](../../../figs/simulation-fix/w2-07/T17-G-trend.csv)

### glass: how late the late photons next to the crystals are (median between 2 and 5 ns)

<img src="../../../figs/simulation-fix/w2-07/T18-G-values.webp" alt="Glass: how late the late photons next to the crystals are (median between 2 and 5 ns), above 4 GeV: no value before, 3.59 ns with the fix, 3.86 ns in data" loading="lazy" />

*No spectrum, under 1 000 simulated entries: at boundary, above 4 GeV. The points are the values of the criterion with their errors.* [Numbers of the values](../../../figs/simulation-fix/w2-07/T18-G-values.csv)

### crystals: share of blocks with two or more pulses

<img src="../../../figs/simulation-fix/w2-07/T13-C.webp" alt="Crystals: share of blocks with two or more pulses, above 100 MeV: 2.79% before, 10.4% with the fix, 15.1% in data" loading="lazy" />

*Entries in a panel: data 15 186 950 to 40 478 412, simulation 1 075 to 3 188.* [Numbers of the spectrum](../../../figs/simulation-fix/w2-07/T13-C.csv)

## Not verified

By estimate, an echo with 2.47% of the energy in place of 2.29% would close the difference in delay. This was not run.

## Sources

Score table `space-simulation/perf/table-w2.csv`, plan and verdict `space-simulation/waves/w2/07-*/expectation.md`.
