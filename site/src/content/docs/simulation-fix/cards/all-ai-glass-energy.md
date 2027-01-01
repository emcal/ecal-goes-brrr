---
title: "All-AI correction: energy of lead-glass hits"
description: "Simulation fix: problem, fix, pros and cons, plots."
---

**Status: open.** Tested 2026-12-30, Phase 1C. Reference: `chk-1`. [Meaning of the status](../../waves-and-phases/#results-in-phase-1c).

Simulation code. Before: HDGeant4 `d254de11`, halld_sim `def4058c`, hdds `a325c2f6`. With the fix: HDGeant4 `d254de11`, halld_sim `4312cbda`, hdds `a325c2f6`.

All-AI is the program that trains one network for photon reconstruction on simulated hits. It corrects the simulated hits so that they look like data. This card shows what its correction does to the simulation after wave 1.

ILRECO is the second shower finder of the collaboration. Criteria marked ILRECO use its showers, all others the standard finder.

Constants. With the fix, the simulation is reconstructed with the table `FCAL/shower_calib_piecewise` of data in place of the one for simulation. ILRECO kept its energy curves for simulation.

## Problem

At the same photon energy, simulated blocks in lead glass hold more energy than real ones. For photon pairs of 3 to 4 GeV the real hit sum is 0.915 of the simulated one (standard finder) and 0.908 (ILRECO).

## Fix tried

All-AI scales simulated glass hits with the ratio of the shower energy corrections of data and simulation: 0.95 at low energy, 0.906 at 4 GeV. The simulation is then reconstructed with the glass table of data.

## Pros and cons

- **Pro:** The summed distance of the glass hit criteria falls from 13.1 to 5.4 tolerances. None of these criteria was used to make the correction. At 3 to 4 GeV the hit sum then agrees with data for ILRECO within 0.2%.

- **Con:** A separate sample of 40 000 simulated photon pairs shows the step 1.3% (standard finder) and 2.4% (ILRECO) too weak at 1 to 1.5 GeV and right within 0.7% from 2 to 4 GeV, with an uncertainty of 0.5%. Its π⁰ peak in glass is 1.2% above data at 0.5 to 1 GeV (before 0.9%) and 1.3% at 1 to 2 GeV (before 1.5%), and its η peak stays 1.3% above. In the [run with all four corrections](../all-ai-four-corrections/) and all constants of data, the π⁰ below 2 GeV is 1.3 to 1.9% above data with both finders. ILRECO needs its energy curves for data as well, otherwise its peaks in glass fall 7.5 to 9.8% below data.

## What went up and what went down

Of the criteria that decide a verdict, 17 bins moved toward data and 4 away, by more than 3 times the noise and at least 0.1 tolerance. A change is counted in tolerances of the criterion: minus is closer to data. The tables show at most 8 bins each, the largest changes first.

### Closer to data

<div style="overflow-x:auto">

| Criterion | Bin | Data | Before | After | Change, tolerances | Before → after |
|---|---|---|---|---|---|---|
| glass: blocks above 30 MeV in a π⁰ photon (`H04-G`) | inner, above 4 GeV | 10.08 | 11.36 | 10.87 | -2.0 | fail → fail |
| glass: median energy of the blocks of π⁰ photons in MeV (`H01-G`) | glass, above 4 GeV | 65.59 | 75.58 | 70.38 | -1.6 | fail → fail |
| glass: blocks above 30 MeV in a π⁰ photon (`H04-G`) | inner, 2-4 GeV | 7.283 | 8.242 | 7.851 | -1.6 | fail → fail |
| π⁰ with a photon next to the boundary: peak width in MeV (`B04`) | at boundary | 7.263 | 6.754 | 7.207 | -1.2 | open → pass |
| π⁰, both photons in glass: peak width in MeV (`D02-G`) | both photons in glass, 2-4 GeV | 7.99 | 7.289 | 7.664 | -0.9 | fail → open |
| π⁰ with one photon on each side: peak width in MeV (`B02`) | one photon on each side, all | 6.963 | 6.642 | 6.967 | -0.9 | open → pass |
| glass: blocks above 10 MeV in a π⁰ photon (`H03-G`) | inner, 2-4 GeV | 9.968 | 10.93 | 10.63 | -0.9 | fail → fail |
| glass: median energy of the blocks of π⁰ photons in MeV (`H01-G`) | glass, 2-4 GeV | 55.84 | 58.22 | 55.7 | -0.8 | open → pass |

</div>

### Further from data

<div style="overflow-x:auto">

| Criterion | Bin | Data | Before | After | Change, tolerances | Before → after |
|---|---|---|---|---|---|---|
| π⁰ with a photon next to the boundary: peak position in MeV (`B03`) | at boundary | 136.8 | 137.7 | 138.3 | +0.9 | open → fail |
| π⁰ with one photon on each side: peak position in MeV (`B01`) | one photon on each side, all | 137 | 137.3 | 137.8 | +0.7 | pass → open |
| glass: blocks above 10 MeV in a π⁰ photon (`H03-G`) | at boundary, above 4 GeV | 7.314 | 7.318 | 7.138 | +0.5 | pass → pass |
| glass: median energy of the blocks of π⁰ photons in MeV (`H01-G`) | glass, 1-2 GeV | 53.14 | 51.02 | 50.3 | +0.3 | open → open |

</div>

## Plots

Left: before. Right: with this fix. Points are data. The line is the simulation, scaled to the number of data entries in the drawn range. The lower part of a panel is simulation minus data, divided by the combined statistical error. Dashed curves are fits. How the plots are made: [Framework](../../framework/#how-to-read-the-plots).

Data: 49 runs of the 2025-01 run period, default calibration of the collaboration (`default` variation, with the load of 23 December). Simulation: `mc` variation. Both: database copy `ccdb-2026-12-27.sqlite`, calibration time 2026-12-27 12:00:00, reconstruction `halld_recon` `c9d9ff4f9`.

### glass: blocks above 30 MeV in a π⁰ photon

<img src="../../../figs/simulation-fix/chk-1/H04-G.webp" alt="Glass: blocks above 30 MeV in a π⁰ photon, inner, above 4 GeV: 11.4 before, 10.9 with the fix, 10.1 in data" loading="lazy" />

<img src="../../../figs/simulation-fix/chk-1/H04-G-trend.webp" alt="Glass: blocks above 30 MeV in a π⁰ photon, inner, above 4 GeV: 11.4 before, 10.9 with the fix, 10.1 in data" loading="lazy" />

*Entries in a panel: data 33 491 to 53 464, simulation 6 467 to 9 376. Shown: the three bins that move most. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV.* [Numbers of the spectrum](../../../figs/simulation-fix/chk-1/H04-G.csv), [numbers of the values](../../../figs/simulation-fix/chk-1/H04-G-trend.csv)

### glass: median energy of the blocks of π⁰ photons

<img src="../../../figs/simulation-fix/chk-1/H01-G.webp" alt="Glass: median energy of the blocks of π⁰ photons, above 4 GeV: 75.6 MeV before, 70.4 MeV with the fix, 65.6 MeV in data" loading="lazy" />

<img src="../../../figs/simulation-fix/chk-1/H01-G-trend.webp" alt="Glass: median energy of the blocks of π⁰ photons, above 4 GeV: 75.6 MeV before, 70.4 MeV with the fix, 65.6 MeV in data" loading="lazy" />

*Entries in a panel: data 205 036 to 931 296, simulation 40 405 to 178 723. Shown: the three bins that move most. Outside the drawn range: 18.1 to 19.4% of data, 16.3 to 18.5% of the simulation.* [Numbers of the spectrum](../../../figs/simulation-fix/chk-1/H01-G.csv), [numbers of the values](../../../figs/simulation-fix/chk-1/H01-G-trend.csv)

### glass: blocks above 10 MeV in a π⁰ photon

<img src="../../../figs/simulation-fix/chk-1/H03-G.webp" alt="Glass: blocks above 10 MeV in a π⁰ photon, inner, 2-4 GeV: 10.9 before, 10.6 with the fix, 9.97 in data" loading="lazy" />

<img src="../../../figs/simulation-fix/chk-1/H03-G-trend.webp" alt="Glass: blocks above 10 MeV in a π⁰ photon, inner, 2-4 GeV: 10.9 before, 10.6 with the fix, 9.97 in data" loading="lazy" />

*Entries in a panel: data 33 491 to 53 464, simulation 6 467 to 9 376. Shown: the three bins that move most. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV.* [Numbers of the spectrum](../../../figs/simulation-fix/chk-1/H03-G.csv), [numbers of the values](../../../figs/simulation-fix/chk-1/H03-G-trend.csv)

### π⁰, both photons in glass: peak position and peak width

<img src="../../../figs/simulation-fix/chk-1/D01-G.webp" alt="π⁰, both photons in glass: peak width, 2-4 GeV: 7.289 MeV before, 7.664 MeV with the fix, 7.99 MeV in data" loading="lazy" />

<img src="../../../figs/simulation-fix/chk-1/D01-G-trend.webp" alt="π⁰, both photons in glass: peak width, 2-4 GeV: 7.289 MeV before, 7.664 MeV with the fix, 7.99 MeV in data" loading="lazy" />

*Entries in a panel: data 7 871 to 30 214, simulation 1 501 to 5 531. Outside the drawn range: 41 to 47.3% of data, 0.5 to 2.2% of the simulation.* [Numbers of the spectrum](../../../figs/simulation-fix/chk-1/D01-G.csv), [numbers of the values](../../../figs/simulation-fix/chk-1/D01-G-trend.csv)

## Not verified

Below 3 GeV the size of the correction could not be measured, because the simulation has under 1 000 pairs in each bin. Why simulated glass gives more signal at high energy is not known. Rows of ILRECO are left out of the tables here, because this run used its energy curves for simulation. The card of the four corrections together has them. The run was not repeated with other random numbers and not read on separate runs.

## Sources

Score table `space-simulation/perf/table-c1.csv`, plan and verdict `space-simulation/checks/c1-allai-corrections/`.
