---
title: "All-AI correction: energy of crystal hits"
description: "Simulation fix: problem, fix, pros and cons, plots."
---

**Status: open, leaning to refused.** Tested 2026-12-30, Phase 1C. Reference: `chk-2`. [Meaning of the status](../../waves-and-phases/#results-in-phase-1c).

Simulation code. Before: HDGeant4 `d254de11`, halld_sim `def4058c`, hdds `a325c2f6`. With the fix: HDGeant4 `d254de11`, halld_sim `4312cbda`, hdds `a325c2f6`.

All-AI is the program that trains one network for photon reconstruction on simulated hits. It corrects the simulated hits so that they look like data. This card shows what its correction does to the simulation after wave 1.

ILRECO is the second shower finder of the collaboration. Criteria marked ILRECO use its showers, all others the standard finder.

Constants. With the fix, the simulation is reconstructed with the table `ECAL/E_correction_parms1` of data in place of the one for simulation. ILRECO kept its energy curves for simulation.

## Problem

At the same photon energy, real crystal blocks hold more energy than simulated ones: 1.8 to 2.2% with the standard finder and 1.2 to 1.4% with ILRECO, for photon pairs of 3 to 7 GeV.

## Fix tried

All-AI scales simulated crystal hits up by 2.5% and uses the crystal table of data.

## Pros and cons

- **Pro:** The sign agrees with data. The number of blocks above 30 MeV comes closer to data.

- **Con:** The step is 0.4 to 1.3% too large. More weak hits pass 10 MeV, so photons get still more blocks: 14.2 above 4 GeV, before 14.0, data 13.1. The summed distance of the crystal hit criteria grows from 14.1 to 14.9 tolerances.

## What went up and what went down

Of the criteria that decide a verdict, 3 bins moved toward data and 3 away, by more than 3 times the noise and at least 0.1 tolerance. A change is counted in tolerances of the criterion: minus is closer to data. The tables show at most 8 bins each, the largest changes first.

### Closer to data

<div style="overflow-x:auto">

| Criterion | Bin | Data | Before | After | Change, tolerances | Before → after |
|---|---|---|---|---|---|---|
| crystals: blocks above 30 MeV in a π⁰ photon (`H04-C`) | inner, above 4 GeV | 11.02 | 10.6 | 10.75 | -0.4 | open → pass |
| crystals: blocks above 30 MeV in a π⁰ photon (`H04-C`) | inner, 2-4 GeV | 7.301 | 6.963 | 7.07 | -0.4 | open → open |
| crystals: blocks above 30 MeV in a π⁰ photon (`H04-C`) | inner, 0.5-1 GeV | 3.218 | 3.041 | 3.085 | -0.2 | pass → pass |

</div>

### Further from data

<div style="overflow-x:auto">

| Criterion | Bin | Data | Before | After | Change, tolerances | Before → after |
|---|---|---|---|---|---|---|
| crystals: blocks above 10 MeV in a π⁰ photon (`H03-C`) | inner, above 4 GeV | 13.06 | 13.99 | 14.16 | +0.5 | fail → fail |
| crystals: blocks above 10 MeV in a π⁰ photon (`H03-C`) | inner, 2-4 GeV | 8.77 | 9.495 | 9.626 | +0.4 | fail → fail |
| π⁰, both photons in crystals: peak position in MeV (`D01-C`) | both photons in crystals, 1-2 GeV | 134.4 | 135.1 | 135.2 | +0.1 | open → open |

</div>

## Plots

Left: before. Right: with this fix. Points are data. The line is the simulation, scaled to the number of data entries in the drawn range. The lower part of a panel is simulation minus data, divided by the combined statistical error. Dashed curves are fits. How the plots are made: [Framework](../../framework/#how-to-read-the-plots).

Data: 49 runs of the 2025-01 run period, default calibration of the collaboration (`default` variation, with the load of 23 December). Simulation: `mc` variation. Both: database copy `ccdb-2026-12-27.sqlite`, calibration time 2026-12-27 12:00:00, reconstruction `halld_recon` `c9d9ff4f9`.

### crystals: blocks above 10 MeV in a π⁰ photon

<img src="../../../figs/simulation-fix/chk-2/H03-C.webp" alt="Crystals: blocks above 10 MeV in a π⁰ photon, inner, above 4 GeV: 14 before, 14.2 with the fix, 13.1 in data" loading="lazy" />

<img src="../../../figs/simulation-fix/chk-2/H03-C-trend.webp" alt="Crystals: blocks above 10 MeV in a π⁰ photon, inner, above 4 GeV: 14 before, 14.2 with the fix, 13.1 in data" loading="lazy" />

*Entries in a panel: data 51 463 to 246 626, simulation 8 767 to 40 399. Shown: the three bins that move most. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV; at boundary, 1-2 GeV; at boundary, 2-4 GeV. Not drawn, under 1 000 entries in data: at boundary, above 4 GeV.* [Numbers of the spectrum](../../../figs/simulation-fix/chk-2/H03-C.csv), [numbers of the values](../../../figs/simulation-fix/chk-2/H03-C-trend.csv)

### crystals: blocks above 30 MeV in a π⁰ photon

<img src="../../../figs/simulation-fix/chk-2/H04-C.webp" alt="Crystals: blocks above 30 MeV in a π⁰ photon, inner, above 4 GeV: 10.6 before, 10.8 with the fix, 11 in data" loading="lazy" />

<img src="../../../figs/simulation-fix/chk-2/H04-C-trend.webp" alt="Crystals: blocks above 30 MeV in a π⁰ photon, inner, above 4 GeV: 10.6 before, 10.8 with the fix, 11 in data" loading="lazy" />

*Entries in a panel: data 51 463 to 246 626, simulation 8 767 to 40 399. Shown: the three bins that move most. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV; at boundary, 1-2 GeV; at boundary, 2-4 GeV. Not drawn, under 1 000 entries in data: at boundary, above 4 GeV.* [Numbers of the spectrum](../../../figs/simulation-fix/chk-2/H04-C.csv), [numbers of the values](../../../figs/simulation-fix/chk-2/H04-C-trend.csv)

### crystals: median energy of the blocks of π⁰ photons

<img src="../../../figs/simulation-fix/chk-2/H01-C.webp" alt="Crystals: median energy of the blocks of π⁰ photons, 0.5-1 GeV: 60.5 MeV before, 60.4 MeV with the fix, 77.5 MeV in data" loading="lazy" />

<img src="../../../figs/simulation-fix/chk-2/H01-C-trend.webp" alt="Crystals: median energy of the blocks of π⁰ photons, 0.5-1 GeV: 60.5 MeV before, 60.4 MeV with the fix, 77.5 MeV in data" loading="lazy" />

*Entries in a panel: data 79 179 to 3 227 082, simulation 15 046 to 573 147. Shown: the three bins that move most. Outside the drawn range: 17.4 to 19% of data, 15.6 to 17.4% of the simulation.* [Numbers of the spectrum](../../../figs/simulation-fix/chk-2/H01-C.csv), [numbers of the values](../../../figs/simulation-fix/chk-2/H01-C-trend.csv)

### π⁰, both photons in crystals: peak position and peak width

<img src="../../../figs/simulation-fix/chk-2/D01-C.webp" alt="π⁰, both photons in crystals: peak position, 1-2 GeV: 135.1 MeV before, 135.2 MeV with the fix, 134.4 MeV in data" loading="lazy" />

<img src="../../../figs/simulation-fix/chk-2/D01-C-trend.webp" alt="π⁰, both photons in crystals: peak position, 1-2 GeV: 135.1 MeV before, 135.2 MeV with the fix, 134.4 MeV in data" loading="lazy" />

*Entries in a panel: data 18 179 to 101 986, simulation 2 795 to 16 002. Outside the drawn range: 2.9 to 30.8% of data, 0.8 to 6.7% of the simulation.* [Numbers of the spectrum](../../../figs/simulation-fix/chk-2/D01-C.csv), [numbers of the values](../../../figs/simulation-fix/chk-2/D01-C-trend.csv)

## Not verified

Whether the difference is a unit of the calibration or a property of the crystals is not known. It was not tested together with the measured readout threshold. Rows of ILRECO are left out of the tables here, because this run used its energy curves for simulation. The run was not repeated with other random numbers and not read on separate runs.

## Sources

Score table `space-simulation/perf/table-c1.csv`, plan and verdict `space-simulation/checks/c1-allai-corrections/`.
