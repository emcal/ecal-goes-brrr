---
title: "Crystal readout threshold"
description: "Simulation fix: problem, fix, pros and cons, plots."
---

**Status: accepted.** Tested 2026-12-30, wave 2. Reference: `w2-03`. [Meaning of the status](../../waves-and-phases/#results).

Simulation code. Before: HDGeant4 `d254de11`, halld_sim `def4058c`, hdds `a325c2f6`. With the fix: HDGeant4 `d254de11`, halld_sim `3fd5b378`, hdds `a325c2f6`.

ILRECO is the second shower finder of the collaboration. Criteria marked ILRECO use its showers, all others the standard finder.

## Problem

The readout keeps a crystal pulse when its highest sample reaches 107 counts. The simulation cuts at 106 counts with one pedestal and one energy per count for all blocks, so photons have too many soft blocks.

## Fix tried

The simulation cuts at 107 counts with the measured pedestal and energy per count of each block.

## Pros and cons

- **Pro:** The number of blocks and the block energies move toward data, by a quarter to two thirds of the gap. Confirmed on separate runs.

- **Con:** Photon energy falls by 0.2 to 0.4% and the energy scale was not set again. The η → 3π⁰ peak (549.0 to 547.9 MeV, data 549.4) and one boundary π⁰ peak move away from data, by 2.1 and 2.8 times the noise, below the limit of the tables here. The energy scale is set again with the threshold in.

## What went up and what went down

Of the criteria that decide a verdict, 23 bins moved toward data and 0 away, by more than 3 times the noise and at least 0.1 tolerance. A change is counted in tolerances of the criterion: minus is closer to data. The tables show at most 8 bins each, the largest changes first.

### Closer to data

<div style="overflow-x:auto">

| Criterion | Bin | Data | Before | After | Change, tolerances | Before → after |
|---|---|---|---|---|---|---|
| crystals: blocks above 10 MeV in a π⁰ photon (`H03-C`) | inner, above 4 GeV | 13.06 | 13.99 | 13.39 | -1.7 | fail → open |
| crystals: median energy of the blocks of π⁰ photons in MeV (`H01-C`) | crystals, 0.5-1 GeV | 77.47 | 60.52 | 66.58 | -1.6 | fail → fail |
| crystals: median energy of the blocks of π⁰ photons in MeV (`H01-C`) | crystals, above 4 GeV | 68.25 | 58.02 | 62.23 | -1.2 | fail → fail |
| crystals: median energy of the blocks of π⁰ photons in MeV (`H01-C`) | crystals, 2-4 GeV | 64.93 | 54.12 | 58.06 | -1.2 | fail → fail |
| crystals: blocks above 10 MeV in a π⁰ photon (`H03-C`) | inner, 2-4 GeV | 8.77 | 9.495 | 9.082 | -1.2 | fail → open |
| crystals: median energy of the blocks of π⁰ photons in MeV (`H01-C`) | crystals, 1-2 GeV | 68.98 | 55.38 | 59.44 | -1.2 | fail → fail |
| crystals: lower edge of the block energies of π⁰ photons (5% point) in MeV (`H02-C`) | crystals | 21.63 | 17.88 | 18.76 | -0.8 | fail → fail |
| π⁰, both photons in crystals: peak position, ILRECO in MeV (`D01i-C`) | both photons in crystals, 0.5-1 GeV | 134.5 | 135.3 | 134.8 | -0.8 | open → pass |

</div>

### Further from data

None.

## Plots

Left: before. Right: with this fix. Points are data. The line is the simulation, scaled to the number of data entries in the drawn range. The lower part of a panel is simulation minus data, divided by the combined statistical error. Dashed curves are fits. How the plots are made: [Framework](../../framework/#how-to-read-the-plots).

Data: 49 runs of the 2025-01 run period, default calibration of the collaboration (`default` variation, with the load of 23 December). Simulation: `mc` variation. Both: database copy `ccdb-2026-12-27.sqlite`, calibration time 2026-12-27 12:00:00, reconstruction `halld_recon` `c9d9ff4f9`.

### crystals: blocks above 10 MeV in a π⁰ photon

<img src="../../../figs/simulation-fix/w2-03/H03-C.webp" alt="Crystals: blocks above 10 MeV in a π⁰ photon, inner, above 4 GeV: 14 before, 13.4 with the fix, 13.1 in data" loading="lazy" />

<img src="../../../figs/simulation-fix/w2-03/H03-C-trend.webp" alt="Crystals: blocks above 10 MeV in a π⁰ photon, inner, above 4 GeV: 14 before, 13.4 with the fix, 13.1 in data" loading="lazy" />

*Entries in a panel: data 51 463 to 246 626, simulation 8 725 to 40 348. Shown: the three bins that move most. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV; at boundary, 1-2 GeV; at boundary, 2-4 GeV. Not drawn, under 1 000 entries in data: at boundary, above 4 GeV.* [Numbers of the spectrum](../../../figs/simulation-fix/w2-03/H03-C.csv), [numbers of the values](../../../figs/simulation-fix/w2-03/H03-C-trend.csv)

### crystals: median energy of the blocks of π⁰ photons

<img src="../../../figs/simulation-fix/w2-03/H01-C.webp" alt="Crystals: median energy of the blocks of π⁰ photons, 0.5-1 GeV: 60.5 MeV before, 66.6 MeV with the fix, 77.5 MeV in data" loading="lazy" />

<img src="../../../figs/simulation-fix/w2-03/H01-C-trend.webp" alt="Crystals: median energy of the blocks of π⁰ photons, 0.5-1 GeV: 60.5 MeV before, 66.6 MeV with the fix, 77.5 MeV in data" loading="lazy" />

*Entries in a panel: data 79 179 to 3 227 082, simulation 14 485 to 565 591. Shown: the three bins that move most. Outside the drawn range: 17.4 to 19% of data, 15.6 to 17.9% of the simulation.* [Numbers of the spectrum](../../../figs/simulation-fix/w2-03/H01-C.csv), [numbers of the values](../../../figs/simulation-fix/w2-03/H01-C-trend.csv)

### crystals: lower edge of the block energies of π⁰ photons (5% point)

<img src="../../../figs/simulation-fix/w2-03/H02-C.webp" alt="Crystals: lower edge of the block energies of π⁰ photons (5% point): 17.9 MeV before, 18.8 MeV with the fix, 21.6 MeV in data" loading="lazy" />

*Entries in a panel: data 4 706 688 to 4 706 688, simulation 789 826 to 830 063. Outside the drawn range: 39.5% of data, 35.7 to 37.3% of the simulation.* [Numbers of the spectrum](../../../figs/simulation-fix/w2-03/H02-C.csv)

### π⁰, both photons in crystals: peak position and peak width

<img src="../../../figs/simulation-fix/w2-03/D01-C.webp" alt="π⁰, both photons in crystals: peak position, 0.5-1 GeV: 134.8 MeV before, 134.3 MeV with the fix, 134.3 MeV in data" loading="lazy" />

<img src="../../../figs/simulation-fix/w2-03/D01-C-trend.webp" alt="π⁰, both photons in crystals: peak position, 0.5-1 GeV: 134.8 MeV before, 134.3 MeV with the fix, 134.3 MeV in data" loading="lazy" />

*Entries in a panel: data 18 179 to 101 986, simulation 2 795 to 15 967. Outside the drawn range: 2.9 to 30.8% of data, 0.9 to 6.7% of the simulation.* [Numbers of the spectrum](../../../figs/simulation-fix/w2-03/D01-C.csv), [numbers of the values](../../../figs/simulation-fix/w2-03/D01-C-trend.csv)

## Not verified

The energy scale was not set again after the soft hits were removed, so the better π⁰ position in crystals does not count as a gain.

## Sources

Score table `space-simulation/perf/table-w2.csv`, plan and verdict `space-simulation/waves/w2/03-*/expectation.md`.
