---
title: "All-AI correction: time of lead-glass blocks"
description: "Simulation fix: problem, fix, pros and cons, plots."
---

**Status: candidate, with losses.** Tested 2026-12-30, Phase 1C. Reference: `chk-4`. [Meaning of the status](../../waves-and-phases/#results-in-phase-1c).

Simulation code. Before: HDGeant4 `d254de11`, halld_sim `def4058c`, hdds `a325c2f6`. With the fix: HDGeant4 `d254de11`, halld_sim `4312cbda`, hdds `a325c2f6`.

All-AI is the program that trains one network for photon reconstruction on simulated hits. It corrects the simulated hits so that they look like data. This card shows what its correction does to the simulation after wave 1.

ILRECO is the second shower finder of the collaboration. Criteria marked ILRECO use its showers, all others the standard finder.

Constants. With the fix, the simulation is reconstructed with the table `FCAL/shower_timing_correction` of data in place of the one for simulation.

## Problem

Large glass pulses come early in data, by 0.17 ns at 1.3 GeV and 0.35 ns at 2.7 GeV. The simulation does not have this.

## Fix tried

All-AI shifts large simulated glass blocks by this difference. This run also uses the time correction of glass photons from data. The two belong together.

## Pros and cons

- **Pro:** The time of single glass hits above 1 GeV agrees with data: 1.57 ns, before 1.84, data 1.52. No group of criteria gets worse.

- **Con:** Of the criteria it was not made from, 5 bins move toward data and 9 away (beyond 3 times the noise and 0.1 tolerance), among them the photon time above 4 GeV. Without the time correction from data, photons above 4 GeV come 0.14 ns too early.

## What went up and what went down

Of the criteria that decide a verdict, 10 bins moved toward data and 9 away, by more than 3 times the noise and at least 0.1 tolerance. A change is counted in tolerances of the criterion: minus is closer to data. The tables show at most 8 bins each, the largest changes first.

### Closer to data

<div style="overflow-x:auto">

| Criterion | Bin | Data | Before | After | Change, tolerances | Before → after |
|---|---|---|---|---|---|---|
| glass: centre of the time of hits in π⁰ photons against the bunch in ns (`T01-G`) | glass, above 1 GeV | 1.519 | 1.841 | 1.569 | -1.4 | fail → pass |
| glass: time of a photon's hits against its largest hit, centre by hit energy in ns (`T05-G`) | glass, 30-100 MeV | 0.2746 | -0.1703 | 0.08699 | -1.3 | fail → pass |
| glass: time of a photon's hits against its largest hit, centre by hit energy in ns (`T05-G`) | glass, 0.1-0.3 GeV | 0.04096 | -0.1815 | 0.1008 | -0.8 | fail → pass |
| glass: slope of the hit time against the logarithm of the hit energy (`T06-G`) | glass | -0.08511 | 0.04245 | -0.03159 | -0.7 | fail → pass |
| glass: centre of the photon time against the bunch, ILRECO showers in ns (`T08i-G`) | glass, 0.5-1 GeV | -0.05643 | -0.1463 | -0.08153 | -0.6 | open → pass |
| glass: centre of the photon time against the bunch, ILRECO showers in ns (`T08i-G`) | glass, 1-2 GeV | -0.07091 | -0.1358 | -0.08608 | -0.5 | pass → pass |
| glass: centre of the photon time against the bunch, ILRECO showers in ns (`T08i-G`) | glass, 2-4 GeV | -0.09564 | -0.1343 | -0.1033 | -0.3 | pass → pass |
| glass: width of the photon time against the bunch, away from the boundary and next to it in ns (`T16-G`) | at boundary, 2-4 GeV | 0.3254 | 0.2546 | 0.2627 | -0.2 | fail → fail |

</div>

### Further from data

<div style="overflow-x:auto">

| Criterion | Bin | Data | Before | After | Change, tolerances | Before → after |
|---|---|---|---|---|---|---|
| glass: centre of the photon time against the bunch, away from the boundary and next to it in ns (`T15-G`) | inner, above 4 GeV | -0.07352 | -0.04819 | 0.05321 | +1.0 | pass → fail |
| glass: centre of the photon time against the bunch, ILRECO showers in ns (`T08i-G`) | glass, above 4 GeV | -0.1321 | -0.1235 | -0.02946 | +0.9 | pass → open |
| glass: centre of the photon time against the bunch, away from the boundary and next to it in ns (`T15-G`) | inner, 0.5-1 GeV | -0.115 | -0.08631 | -0.02068 | +0.7 | pass → open |
| glass: centre of the photon time against the bunch, the collaboration's showers in ns (`T08-G`) | glass, 0.5-1 GeV | -0.1163 | -0.09278 | -0.0308 | +0.6 | pass → open |
| glass: centre of the photon time against the bunch, the collaboration's showers in ns (`T08-G`) | glass, above 4 GeV | -0.06895 | -0.07074 | -0.009177 | +0.6 | pass → pass |
| glass: centre of the photon time against the bunch, away from the boundary and next to it in ns (`T15-G`) | inner, 1-2 GeV | -0.07172 | -0.06308 | -0.007227 | +0.6 | pass → pass |
| glass: centre of the photon time against the bunch, the collaboration's showers in ns (`T08-G`) | glass, 1-2 GeV | -0.08524 | -0.08347 | -0.04041 | +0.4 | pass → pass |
| time of the crystal photon minus the glass photon in a π⁰: centre in ns (`B05`) | one photon on each side, all | 0.209 | 0.0687 | 0.02871 | +0.4 | fail → fail |

</div>

## Plots

Left: before. Right: with this fix. Points are data. The line is the simulation, scaled to the number of data entries in the drawn range. The lower part of a panel is simulation minus data, divided by the combined statistical error. Dashed curves are fits. How the plots are made: [Framework](../../framework/#how-to-read-the-plots).

Data: 49 runs of the 2025-01 run period, default calibration of the collaboration (`default` variation, with the load of 23 December). Simulation: `mc` variation. Both: database copy `ccdb-2026-12-27.sqlite`, calibration time 2026-12-27 12:00:00, reconstruction `halld_recon` `c9d9ff4f9`.

### glass: centre of the time of hits in π⁰ photons against the bunch and width of the time of hits in π⁰ photons against the bunch

<img src="../../../figs/simulation-fix/chk-4/T01-G.webp" alt="Glass: centre of the time of hits in π⁰ photons against the bunch, above 1 GeV: 1.84 ns before, 1.57 ns with the fix, 1.52 ns in data" loading="lazy" />

<img src="../../../figs/simulation-fix/chk-4/T01-G-trend.webp" alt="Glass: centre of the time of hits in π⁰ photons against the bunch, above 1 GeV: 1.84 ns before, 1.57 ns with the fix, 1.52 ns in data" loading="lazy" />

*Entries in a panel: data 175 795 to 637 620, simulation 31 413 to 129 015. Shown: the three bins that move most. Outside the drawn range: 7.2% of data.* [Numbers of the spectrum](../../../figs/simulation-fix/chk-4/T01-G.csv), [numbers of the values](../../../figs/simulation-fix/chk-4/T01-G-trend.csv)

### glass: time of a photon's hits against its largest hit, centre by hit energy

<img src="../../../figs/simulation-fix/chk-4/T05-G.webp" alt="Glass: time of a photon's hits against its largest hit, centre by hit energy, 0.1-0.3 GeV: -0.181 ns before, 0.101 ns with the fix, 0.041 ns in data" loading="lazy" />

<img src="../../../figs/simulation-fix/chk-4/T05-G-trend.webp" alt="Glass: time of a photon's hits against its largest hit, centre by hit energy, 0.1-0.3 GeV: -0.181 ns before, 0.101 ns with the fix, 0.041 ns in data" loading="lazy" />

*Entries in a panel: data 144 384 to 613 672, simulation 27 985 to 126 396. Shown: the three bins that move most. Outside the drawn range: 7.3% of data.* [Numbers of the spectrum](../../../figs/simulation-fix/chk-4/T05-G.csv), [numbers of the values](../../../figs/simulation-fix/chk-4/T05-G-trend.csv)

### glass: centre of the photon time against the bunch, the collaboration's showers and width of the photon time against the bunch, the collaboration's showers

<img src="../../../figs/simulation-fix/chk-4/T08-G.webp" alt="Glass: centre of the photon time against the bunch, the collaboration's showers, 0.5-1 GeV: -0.0928 ns before, -0.0308 ns with the fix, -0.116 ns in data" loading="lazy" />

<img src="../../../figs/simulation-fix/chk-4/T08-G-trend.webp" alt="Glass: centre of the photon time against the bunch, the collaboration's showers, 0.5-1 GeV: -0.0928 ns before, -0.0308 ns with the fix, -0.116 ns in data" loading="lazy" />

*Entries in a panel: data 20 842 to 86 955, simulation 3 612 to 16 407. Shown: the three bins that move most. Outside the drawn range: 3.3% of data.* [Numbers of the spectrum](../../../figs/simulation-fix/chk-4/T08-G.csv), [numbers of the values](../../../figs/simulation-fix/chk-4/T08-G-trend.csv)

## Not verified

What makes large glass pulses early is not known. The run was not repeated with other random numbers and not read on separate runs.

## Sources

Score table `space-simulation/perf/table-c1.csv`, plan and verdict `space-simulation/checks/c1-allai-corrections/`.
