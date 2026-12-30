---
title: "All-AI correction: time of crystal blocks"
description: "Simulation fix: problem, fix, pros and cons, plots."
---

**Status: bridge.** Tested 2026-12-30, Phase 1C. Reference: `chk-3`. [Meaning of the status](../../waves-and-phases/#results-in-phase-1c).

Simulation code. Before: HDGeant4 `d254de11`, halld_sim `def4058c`, hdds `a325c2f6`. With the fix: HDGeant4 `d254de11`, halld_sim `4312cbda`, hdds `a325c2f6`.

All-AI is the program that trains one network for photon reconstruction on simulated hits. It corrects the simulated hits so that they look like data. This card shows what its correction does to the simulation after wave 1.

ILRECO is the second shower finder of the collaboration. Criteria marked ILRECO use its showers, all others the standard finder.

Constants. The constants are the same before and with the fix.

## Problem

Small crystal pulses come early in data and not in the simulation. The reconstruction of data subtracts a time that depends on pulse height. The pulses themselves need about a quarter of it.

## Fix tried

All-AI shifts simulated crystal blocks by the measured difference between data and simulation, from -0.2 ns at 0.15 GeV to +0.17 ns at 2.7 GeV.

## Pros and cons

- **Pro:** Crystal time comes closer to data: the summed distance falls from 20.9 to 12.2 tolerances. No group of criteria gets worse.

- **Con:** About three quarters of the shift copies a constant of the reconstruction. 4.6 of the 8.7 tolerances are in criteria that show the same shift it was made from. Hits of 30 to 100 MeV stay 0.36 to 0.39 ns off.

## What went up and what went down

Of the criteria that decide a verdict, 29 bins moved toward data and 9 away, by more than 3 times the noise and at least 0.1 tolerance. A change is counted in tolerances of the criterion: minus is closer to data. The tables show at most 8 bins each, the largest changes first.

### Closer to data

<div style="overflow-x:auto">

| Criterion | Bin | Data | Before | After | Change, tolerances | Before → after |
|---|---|---|---|---|---|---|
| time difference of the two photons of a π⁰ in crystals: width in ns (`T14-C`) | crystals, 0.5-1 GeV | 0.4999 | 0.3088 | 0.403 | -1.9 | fail → fail |
| crystals: time of a photon's hits against its largest hit, centre by hit energy in ns (`T05-C`) | crystals, 0.1-0.3 GeV | -0.5117 | -0.1553 | -0.4808 | -1.6 | fail → pass |
| crystals: centre of the photon time against the bunch, the collaboration's showers in ns (`T08-C`) | crystals, above 4 GeV | 0.1345 | -0.02521 | 0.1403 | -1.5 | fail → pass |
| crystals: centre of the photon time against the bunch, away from the boundary and next to it in ns (`T15-C`) | inner, above 4 GeV | 0.1345 | -0.02517 | 0.1403 | -1.5 | fail → pass |
| crystals: time of a photon's hits against its largest hit, centre by hit energy in ns (`T05-C`) | crystals, 30-100 MeV | -0.8271 | -0.1689 | -0.441 | -1.4 | fail → fail |
| time difference of the two photons of a π⁰ in crystals: width in ns (`T14-C`) | crystals, 1-2 GeV | 0.3706 | 0.2759 | 0.3124 | -1.0 | fail → fail |
| time of the crystal photon minus the glass photon in a π⁰: centre in ns (`B05`) | one photon on each side, all | 0.209 | 0.0687 | 0.1617 | -0.9 | fail → pass |
| crystals: centre of the photon time against the bunch, ILRECO showers in ns (`T08i-C`) | crystals, 0.5-1 GeV | -0.3153 | -0.1066 | -0.1989 | -0.9 | fail → open |

</div>

### Further from data

<div style="overflow-x:auto">

| Criterion | Bin | Data | Before | After | Change, tolerances | Before → after |
|---|---|---|---|---|---|---|
| crystals: centre of the photon time against the bunch, ILRECO showers in ns (`T08i-C`) | crystals, 2-4 GeV | -0.115 | -0.1053 | -0.05211 | +0.5 | pass → pass |
| glass: centre of the photon time against the bunch, the collaboration's showers in ns (`T08-G`) | glass, above 4 GeV | -0.06895 | -0.07074 | -0.02536 | +0.4 | pass → pass |
| crystals: centre of the photon time against the bunch, away from the boundary and next to it in ns (`T15-C`) | inner, 1-2 GeV | -0.0365 | -0.02003 | 0.01448 | +0.3 | pass → pass |
| crystals: centre of the photon time against the bunch, the collaboration's showers in ns (`T08-C`) | crystals, 1-2 GeV | -0.03744 | -0.02084 | 0.0136 | +0.3 | pass → pass |
| crystals: width of the time of hits in π⁰ photons against the bunch in ns (`T02-C`) | crystals, 0.3-1 GeV | 0.2647 | 0.2627 | 0.275 | +0.3 | pass → pass |
| crystals: time of a photon's hits against its largest hit, width by distance in ns (`T04-C`) | crystals, below 1.5 pitches | 0.5779 | 0.607 | 0.621 | +0.2 | pass → pass |
| glass: centre of the photon time against the bunch, away from the boundary and next to it in ns (`T15-G`) | at boundary, above 4 GeV | -0.0596 | -0.09593 | -0.001686 | +0.2 | pass → pass |
| crystals: centre of the time of hits in π⁰ photons against the bunch in ns (`T01-C`) | crystals, 0.3-1 GeV | 1.276 | 1.286 | 1.233 | +0.2 | pass → pass |

</div>

## Plots

Left: before. Right: with this fix. Points are data. The line is the simulation, scaled to the number of data entries in the drawn range. The lower part of a panel is simulation minus data, divided by the combined statistical error. Dashed curves are fits. How the plots are made: [Framework](../../framework/#how-to-read-the-plots).

Data: 49 runs of the 2025-01 run period, default calibration of the collaboration (`default` variation, with the load of 23 December). Simulation: `mc` variation. Both: database copy `ccdb-2026-12-27.sqlite`, calibration time 2026-12-27 12:00:00, reconstruction `halld_recon` `c9d9ff4f9`.

### crystals: time of a photon's hits against its largest hit, centre by hit energy

<img src="../../../figs/simulation-fix/chk-3/T05-C.webp" alt="Crystals: time of a photon's hits against its largest hit, centre by hit energy, 0.1-0.3 GeV: -0.155 ns before, -0.481 ns with the fix, -0.512 ns in data" loading="lazy" />

<img src="../../../figs/simulation-fix/chk-3/T05-C-trend.webp" alt="Crystals: time of a photon's hits against its largest hit, centre by hit energy, 0.1-0.3 GeV: -0.155 ns before, -0.481 ns with the fix, -0.512 ns in data" loading="lazy" />

*Entries in a panel: data 407 792 to 2 116 042, simulation 63 608 to 328 886. Shown: the three bins that move most. Outside the drawn range: 2.7% of data.* [Numbers of the spectrum](../../../figs/simulation-fix/chk-3/T05-C.csv), [numbers of the values](../../../figs/simulation-fix/chk-3/T05-C-trend.csv)

### crystals: centre of the photon time against the bunch, the collaboration's showers and width of the photon time against the bunch, the collaboration's showers

<img src="../../../figs/simulation-fix/chk-3/T08-C.webp" alt="Crystals: centre of the photon time against the bunch, the collaboration's showers, above 4 GeV: -0.0252 ns before, 0.14 ns with the fix, 0.134 ns in data" loading="lazy" />

<img src="../../../figs/simulation-fix/chk-3/T08-C-trend.webp" alt="Crystals: centre of the photon time against the bunch, the collaboration's showers, above 4 GeV: -0.0252 ns before, 0.14 ns with the fix, 0.134 ns in data" loading="lazy" />

*Entries in a panel: data 20 776 to 246 790, simulation 3 656 to 40 356. Shown: the three bins that move most.* [Numbers of the spectrum](../../../figs/simulation-fix/chk-3/T08-C.csv), [numbers of the values](../../../figs/simulation-fix/chk-3/T08-C-trend.csv)

### time difference of the two photons of a π⁰ in crystals: width

<img src="../../../figs/simulation-fix/chk-3/T14-C.webp" alt="Time difference of the two photons of a π⁰ in crystals: width, 0.5-1 GeV: 0.309 ns before, 0.403 ns with the fix, 0.5 ns in data" loading="lazy" />

<img src="../../../figs/simulation-fix/chk-3/T14-C-trend.webp" alt="Time difference of the two photons of a π⁰ in crystals: width, 0.5-1 GeV: 0.309 ns before, 0.403 ns with the fix, 0.5 ns in data" loading="lazy" />

*Entries in a panel: data 16 789 to 100 878, simulation 2 737 to 15 956. Outside the drawn range: 0.6% of data.* [Numbers of the spectrum](../../../figs/simulation-fix/chk-3/T14-C.csv), [numbers of the values](../../../figs/simulation-fix/chk-3/T14-C-trend.csv)

### time of the crystal photon minus the glass photon in a π⁰: centre and width

<img src="../../../figs/simulation-fix/chk-3/B05.webp" alt="Time of the crystal photon minus the glass photon in a π⁰: centre: 0.0687 ns before, 0.162 ns with the fix, 0.209 ns in data" loading="lazy" />

*Entries in a panel: data 84 632 to 84 632, simulation 15 455 to 15 456. Outside the drawn range: 2.3% of data.* [Numbers of the spectrum](../../../figs/simulation-fix/chk-3/B05.csv)

## Not verified

The gain disappears when the constant in the reconstruction is corrected. The part that the pulses really need was not run alone. The run was not repeated with other random numbers and not read on separate runs.

## Sources

Score table `space-simulation/perf/table-c1.csv`, plan and verdict `space-simulation/checks/c1-allai-corrections/`.
