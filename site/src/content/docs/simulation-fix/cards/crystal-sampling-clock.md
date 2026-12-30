---
title: "Crystal time and the 4 ns sampling clock"
description: "Simulation fix: problem, fix, pros and cons, plots."
---

**Status: accepted.** Tested 2026-12-30, wave 2. Reference: `w2-01`. [Meaning of the status](../../waves-and-phases/#results).

Simulation code. Before: HDGeant4 `d254de11`, halld_sim `def4058c`, hdds `a325c2f6`. With the fix: HDGeant4 `d254de11`, halld_sim `5beb5357`, hdds `a325c2f6`.

ILRECO is the second shower finder of the collaboration. Criteria marked ILRECO use its showers, all others the standard finder.

## Problem

The flash ADC samples a pulse every 4 ns, so the measured time shifts with the place of the pulse between two samples. The blocks of one event share part of this shift. The simulation drew it at random for each pulse.

## Fix tried

The simulation applies the measured shift curve with one phase per event and the known delays of the blocks.

## Pros and cons

- **Pro:** Photon times in crystals agree better with data, confirmed in a repeat and on separate runs.

- **Con:** Hits of 0.3-1 GeV get slightly too wide. The late shoulder of real photons above 2 GeV is still missing.

## What went up and what went down

Of the criteria that decide a verdict, 23 bins moved toward data and 7 away, by more than 3 times the noise and at least 0.1 tolerance. A change is counted in tolerances of the criterion: minus is closer to data. The tables show at most 8 bins each, the largest changes first.

### Closer to data

<div style="overflow-x:auto">

| Criterion | Bin | Data | Before | After | Change, tolerances | Before → after |
|---|---|---|---|---|---|---|
| crystals: width of the photon time against the bunch, ILRECO showers in ns (`T09i-C`) | crystals, above 4 GeV | 0.1832 | 0.1454 | 0.1809 | -1.9 | fail → pass |
| crystals: width of the photon time against the bunch, ILRECO showers in ns (`T09i-C`) | crystals, 2-4 GeV | 0.1904 | 0.1542 | 0.1903 | -1.9 | fail → pass |
| crystals: width of the photon time against the bunch, ILRECO showers in ns (`T09i-C`) | crystals, 1-2 GeV | 0.2099 | 0.1713 | 0.2059 | -1.6 | fail → pass |
| crystals: width of the photon time against the bunch, away from the boundary and next to it in ns (`T16-C`) | inner, 1-2 GeV | 0.2442 | 0.201 | 0.2377 | -1.5 | fail → pass |
| crystals: photon time in units of its stated error, width (`T10-C`) | crystals, 1-2 GeV | 0.8197 | 0.6729 | 0.792 | -1.5 | fail → pass |
| crystals: width of the photon time against the bunch, the collaboration's showers in ns (`T09-C`) | crystals, 1-2 GeV | 0.2457 | 0.2016 | 0.2373 | -1.5 | fail → pass |
| crystals: time of a photon's hits against its largest hit, width by distance in ns (`T04-C`) | crystals, 1.5-3 pitches | 0.9621 | 1.19 | 1.07 | -1.3 | fail → open |
| crystals: width of the photon time against the bunch, away from the boundary and next to it in ns (`T16-C`) | inner, 2-4 GeV | 0.2338 | 0.1919 | 0.2213 | -1.3 | fail → pass |

</div>

### Further from data

<div style="overflow-x:auto">

| Criterion | Bin | Data | Before | After | Change, tolerances | Before → after |
|---|---|---|---|---|---|---|
| crystals: width of the time of hits in π⁰ photons against the bunch in ns (`T02-C`) | crystals, 0.3-1 GeV | 0.2647 | 0.2627 | 0.2812 | +0.5 | pass → pass |
| crystals: centre of the photon time against the bunch, away from the boundary and next to it in ns (`T15-C`) | inner, above 4 GeV | 0.1345 | -0.02517 | -0.04248 | +0.2 | fail → fail |
| crystals: centre of the photon time against the bunch, the collaboration's showers in ns (`T08-C`) | crystals, above 4 GeV | 0.1345 | -0.02521 | -0.04251 | +0.2 | fail → fail |
| crystals: centre of the photon time against the bunch, the collaboration's showers in ns (`T08-C`) | crystals, 2-4 GeV | 0.05219 | -0.02206 | -0.03836 | +0.2 | pass → pass |
| crystals: centre of the photon time against the bunch, away from the boundary and next to it in ns (`T15-C`) | inner, 2-4 GeV | 0.05226 | -0.02179 | -0.038 | +0.2 | pass → pass |
| glass: centre of the photon time against the bunch, away from the boundary and next to it in ns (`T15-G`) | at boundary, above 4 GeV | -0.0596 | -0.09593 | -0.1091 | +0.1 | pass → pass |
| crystals: centre of the photon time against the bunch, ILRECO showers in ns (`T08i-C`) | crystals, above 4 GeV | -0.02723 | -0.1052 | -0.1171 | +0.1 | pass → pass |

</div>

## Plots

Left: before. Right: with this fix. Points are data. The line is the simulation, scaled to the number of data entries in the drawn range. The lower part of a panel is simulation minus data, divided by the combined statistical error. Dashed curves are fits. How the plots are made: [Framework](../../framework/#how-to-read-the-plots).

Data: 49 runs of the 2025-01 run period, default calibration of the collaboration (`default` variation, with the load of 23 December). Simulation: `mc` variation. Both: database copy `ccdb-2026-12-27.sqlite`, calibration time 2026-12-27 12:00:00, reconstruction `halld_recon` `c9d9ff4f9`.

### crystals: centre of the photon time against the bunch, ILRECO showers and width of the photon time against the bunch, ILRECO showers

<img src="../../../figs/simulation-fix/w2-01/T08i-C.webp" alt="Crystals: width of the photon time against the bunch, ILRECO showers, above 4 GeV: 0.145 ns before, 0.181 ns with the fix, 0.183 ns in data" loading="lazy" />

<img src="../../../figs/simulation-fix/w2-01/T08i-C-trend.webp" alt="Crystals: width of the photon time against the bunch, ILRECO showers, above 4 GeV: 0.145 ns before, 0.181 ns with the fix, 0.183 ns in data" loading="lazy" />

*Entries in a panel: data 55 619 to 260 507, simulation 9 470 to 44 008. Shown: the three bins that move most.* [Numbers of the spectrum](../../../figs/simulation-fix/w2-01/T08i-C.csv), [numbers of the values](../../../figs/simulation-fix/w2-01/T08i-C-trend.csv)

### crystals: centre of the photon time against the bunch, the collaboration's showers and width of the photon time against the bunch, the collaboration's showers

<img src="../../../figs/simulation-fix/w2-01/T08-C.webp" alt="Crystals: width of the photon time against the bunch, the collaboration's showers, 1-2 GeV: 0.202 ns before, 0.237 ns with the fix, 0.246 ns in data" loading="lazy" />

<img src="../../../figs/simulation-fix/w2-01/T08-C-trend.webp" alt="Crystals: width of the photon time against the bunch, the collaboration's showers, 1-2 GeV: 0.202 ns before, 0.237 ns with the fix, 0.246 ns in data" loading="lazy" />

*Entries in a panel: data 53 008 to 246 790, simulation 8 954 to 40 358. Shown: the three bins that move most.* [Numbers of the spectrum](../../../figs/simulation-fix/w2-01/T08-C.csv), [numbers of the values](../../../figs/simulation-fix/w2-01/T08-C-trend.csv)

### time difference of the two photons of a π⁰ in crystals: width

<img src="../../../figs/simulation-fix/w2-01/T14-C.webp" alt="Time difference of the two photons of a π⁰ in crystals: width, 2-4 GeV: 0.266 ns before, 0.276 ns with the fix, 0.301 ns in data" loading="lazy" />

<img src="../../../figs/simulation-fix/w2-01/T14-C-trend.webp" alt="Time difference of the two photons of a π⁰ in crystals: width, 2-4 GeV: 0.266 ns before, 0.276 ns with the fix, 0.301 ns in data" loading="lazy" />

*Entries in a panel: data 16 789 to 100 878, simulation 2 738 to 15 956. Outside the drawn range: 0.6% of data.* [Numbers of the spectrum](../../../figs/simulation-fix/w2-01/T14-C.csv), [numbers of the values](../../../figs/simulation-fix/w2-01/T14-C-trend.csv)

### crystals: centre of the time of hits in π⁰ photons against the bunch and width of the time of hits in π⁰ photons against the bunch

<img src="../../../figs/simulation-fix/w2-01/T01-C.webp" alt="Crystals: width of the time of hits in π⁰ photons against the bunch, above 1 GeV: 0.201 ns before, 0.226 ns with the fix, 0.235 ns in data" loading="lazy" />

<img src="../../../figs/simulation-fix/w2-01/T01-C-trend.webp" alt="Crystals: width of the time of hits in π⁰ photons against the bunch, above 1 GeV: 0.201 ns before, 0.226 ns with the fix, 0.235 ns in data" loading="lazy" />

*Entries in a panel: data 460 052 to 2 116 502, simulation 72 776 to 328 979. Shown: the three bins that move most. Outside the drawn range: 2.9% of data.* [Numbers of the spectrum](../../../figs/simulation-fix/w2-01/T01-C.csv), [numbers of the values](../../../figs/simulation-fix/w2-01/T01-C-trend.csv)

## Not verified

The time of real photons still changes by 0.28 ns with energy. The simulation does not show this.

## Sources

Score table `space-simulation/perf/table-w2.csv`, plan and verdict `space-simulation/waves/w2/01-*/expectation.md`.
