---
title: "All-AI: the four corrections together"
description: "Simulation fix: problem, fix, pros and cons, plots."
---

**Status: combined run, without a result of its own.** Tested 2026-12-30, Phase 1C. Reference: `chk-7`. [Meaning of the status](../../waves-and-phases/#results-in-phase-1c).

Simulation code. Before: HDGeant4 `d254de11`, halld_sim `def4058c`, hdds `a325c2f6`. With the fix: HDGeant4 `d254de11`, halld_sim `4312cbda`, hdds `a325c2f6`.

All-AI is the program that trains one network for photon reconstruction on simulated hits. It corrects the simulated hits so that they look like data. This card shows what its correction does to the simulation after wave 1.

ILRECO is the second shower finder of the collaboration. Criteria marked ILRECO use its showers, all others the standard finder.

Constants. With the fix, the simulation is reconstructed with three tables of data in place of those for simulation: `FCAL/shower_calib_piecewise`, `ECAL/E_correction_parms1` and `FCAL/shower_timing_correction`. ILRECO reads its energy curves for data.

## Problem

The hits have to look like data in energy and time at once. The run shows whether the four corrections work together.

## Fix tried

All four corrections in one run, with all constants of data that belong to them: the energy tables of glass and crystals, the energy curves of ILRECO, and the time correction of glass photons.

## Pros and cons

- **Pro:** Of the criteria the corrections were not made from, 44 bins move toward data and 21 away (beyond 3 times the noise and 0.1 tolerance). With the constants of data both shower finders give the same π⁰ peak in glass within 0.5%. In data they agree within 0.3%, in the simulation before they were 1.2 to 1.6% apart.

- **Con:** In glass the π⁰ peak below 2 GeV and the η peak are 1.3 to 1.9% above data. The ILRECO η peak in crystals is 2.2% above, before 1.6%. The summed distance of the π⁰ and η criteria grows from 7.4 to 13.0 tolerances in glass and from 12.5 to 14.7 in crystals, that of the crystal hits from 14.1 to 14.9.

## What went up and what went down

Of the criteria that decide a verdict, 63 bins moved toward data and 31 away, by more than 3 times the noise and at least 0.1 tolerance. A change is counted in tolerances of the criterion: minus is closer to data. The tables show at most 8 bins each, the largest changes first.

### Closer to data

<div style="overflow-x:auto">

| Criterion | Bin | Data | Before | After | Change, tolerances | Before → after |
|---|---|---|---|---|---|---|
| glass: blocks above 30 MeV in a π⁰ photon (`H04-G`) | inner, above 4 GeV | 10.08 | 11.36 | 10.87 | -2.0 | fail → fail |
| time difference of the two photons of a π⁰ in crystals: width in ns (`T14-C`) | crystals, 0.5-1 GeV | 0.4999 | 0.3088 | 0.3985 | -1.8 | fail → fail |
| crystals: time of a photon's hits against its largest hit, centre by hit energy in ns (`T05-C`) | crystals, 0.1-0.3 GeV | -0.5117 | -0.1553 | -0.4828 | -1.6 | fail → pass |
| glass: median energy of the blocks of π⁰ photons in MeV (`H01-G`) | glass, above 4 GeV | 65.59 | 75.58 | 70.36 | -1.6 | fail → fail |
| glass: blocks above 30 MeV in a π⁰ photon (`H04-G`) | inner, 2-4 GeV | 7.283 | 8.242 | 7.851 | -1.6 | fail → fail |
| crystals: centre of the photon time against the bunch, the collaboration's showers in ns (`T08-C`) | crystals, above 4 GeV | 0.1345 | -0.02521 | 0.1404 | -1.5 | fail → pass |
| crystals: centre of the photon time against the bunch, away from the boundary and next to it in ns (`T15-C`) | inner, above 4 GeV | 0.1345 | -0.02517 | 0.1404 | -1.5 | fail → pass |
| crystals: time of a photon's hits against its largest hit, centre by hit energy in ns (`T05-C`) | crystals, 30-100 MeV | -0.8271 | -0.1689 | -0.4424 | -1.4 | fail → fail |

</div>

### Further from data

<div style="overflow-x:auto">

| Criterion | Bin | Data | Before | After | Change, tolerances | Before → after |
|---|---|---|---|---|---|---|
| π⁰, both photons in glass: peak position, ILRECO in MeV (`D01i-G`) | both photons in glass, 0.5-1 GeV | 134.3 | 134.1 | 136.9 | +3.5 | open → fail |
| π⁰, both photons in glass: peak position, ILRECO in MeV (`D01i-G`) | both photons in glass, 1-2 GeV | 135 | 135.1 | 137.3 | +3.2 | pass → fail |
| η, both photons in glass: peak position, ILRECO in MeV (`D03i-G`) | both photons in glass | 549.6 | 548.2 | 558 | +2.6 | open → fail |
| π⁰ with a photon next to the boundary: peak position, ILRECO in MeV (`B03i`) | at boundary | 135.8 | 136 | 137.4 | +2.1 | open → fail |
| glass: centre of the photon time against the bunch, the collaboration's showers in ns (`T08-G`) | glass, above 4 GeV | -0.06895 | -0.07074 | 0.04506 | +1.1 | pass → open |
| glass: centre of the photon time against the bunch, away from the boundary and next to it in ns (`T15-G`) | inner, above 4 GeV | -0.07352 | -0.04819 | 0.06394 | +1.1 | pass → fail |
| η, both photons in crystals: peak position, ILRECO in MeV (`D03i-C`) | both photons in crystals | 541.4 | 550.2 | 553.1 | +1.1 | fail → fail |
| π⁰ with a photon next to the boundary: peak position in MeV (`B03`) | at boundary | 136.8 | 137.7 | 138.3 | +1.0 | open → fail |

</div>

## Plots

Left: before. Right: with this fix. Points are data. The line is the simulation, scaled to the number of data entries in the drawn range. The lower part of a panel is simulation minus data, divided by the combined statistical error. Dashed curves are fits. How the plots are made: [Framework](../../framework/#how-to-read-the-plots).

Data: 49 runs of the 2025-01 run period, default calibration of the collaboration (`default` variation, with the load of 23 December). Simulation: `mc` variation. Both: database copy `ccdb-2026-12-27.sqlite`, calibration time 2026-12-27 12:00:00, reconstruction `halld_recon` `c9d9ff4f9`.

### π⁰, both photons in glass: peak position, ILRECO and peak width, ILRECO

<img src="../../../figs/simulation-fix/chk-7/D01i-G.webp" alt="π⁰, both photons in glass: peak position, ILRECO, 0.5-1 GeV: 134.1 MeV before, 136.9 MeV with the fix, 134.3 MeV in data" loading="lazy" />

<img src="../../../figs/simulation-fix/chk-7/D01i-G-trend.webp" alt="π⁰, both photons in glass: peak position, ILRECO, 0.5-1 GeV: 134.1 MeV before, 136.9 MeV with the fix, 134.3 MeV in data" loading="lazy" />

*Entries in a panel: data 6 790 to 26 077, simulation 1 203 to 4 522. Outside the drawn range: 40.5 to 46.2% of data, 0.7 to 0.9% of the simulation.* [Numbers of the spectrum](../../../figs/simulation-fix/chk-7/D01i-G.csv), [numbers of the values](../../../figs/simulation-fix/chk-7/D01i-G-trend.csv)

### π⁰, both photons in crystals: peak position, ILRECO and peak width, ILRECO

<img src="../../../figs/simulation-fix/chk-7/D01i-C.webp" alt="π⁰, both photons in crystals: peak position, ILRECO, 2-4 GeV: 135.7 MeV before, 136.2 MeV with the fix, 134.7 MeV in data" loading="lazy" />

<img src="../../../figs/simulation-fix/chk-7/D01i-C-trend.webp" alt="π⁰, both photons in crystals: peak position, ILRECO, 2-4 GeV: 135.7 MeV before, 136.2 MeV with the fix, 134.7 MeV in data" loading="lazy" />

*Entries in a panel: data 20 220 to 112 215, simulation 3 215 to 18 456. Outside the drawn range: 3 to 9.4% of data, 0.5 to 2.3% of the simulation.* [Numbers of the spectrum](../../../figs/simulation-fix/chk-7/D01i-C.csv), [numbers of the values](../../../figs/simulation-fix/chk-7/D01i-C-trend.csv)

### glass: blocks above 30 MeV in a π⁰ photon

<img src="../../../figs/simulation-fix/chk-7/H04-G.webp" alt="Glass: blocks above 30 MeV in a π⁰ photon, inner, above 4 GeV: 11.4 before, 10.9 with the fix, 10.1 in data" loading="lazy" />

<img src="../../../figs/simulation-fix/chk-7/H04-G-trend.webp" alt="Glass: blocks above 30 MeV in a π⁰ photon, inner, above 4 GeV: 11.4 before, 10.9 with the fix, 10.1 in data" loading="lazy" />

*Entries in a panel: data 33 491 to 53 464, simulation 6 471 to 9 376. Shown: the three bins that move most. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV.* [Numbers of the spectrum](../../../figs/simulation-fix/chk-7/H04-G.csv), [numbers of the values](../../../figs/simulation-fix/chk-7/H04-G-trend.csv)

### time difference of the two photons of a π⁰ in crystals: width

<img src="../../../figs/simulation-fix/chk-7/T14-C.webp" alt="Time difference of the two photons of a π⁰ in crystals: width, 0.5-1 GeV: 0.309 ns before, 0.399 ns with the fix, 0.5 ns in data" loading="lazy" />

<img src="../../../figs/simulation-fix/chk-7/T14-C-trend.webp" alt="Time difference of the two photons of a π⁰ in crystals: width, 0.5-1 GeV: 0.309 ns before, 0.399 ns with the fix, 0.5 ns in data" loading="lazy" />

*Entries in a panel: data 16 789 to 100 878, simulation 2 738 to 16 057. Outside the drawn range: 0.6% of data.* [Numbers of the spectrum](../../../figs/simulation-fix/chk-7/T14-C.csv), [numbers of the values](../../../figs/simulation-fix/chk-7/T14-C-trend.csv)

## Not verified

The run was not repeated with other random numbers and not read on separate runs.

## Sources

Score table `space-simulation/perf/table-c1.csv`, plan and verdict `space-simulation/checks/c1-allai-corrections/`.
