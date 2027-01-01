---
title: "Framework"
description: "The criteria that compare simulation with data, their plots and the reason for each."
---

The framework compares simulation with 2025-01 data in 103 criteria. A criterion is one quantity with one selection, one statistic and one tolerance, the same on both sides. Every criterion has at least one plot against data, drawn for every fix. The link of each criterion opens its plot on the [Initial](../initial/) page.

- **Samples and constants:** Data: 49 runs of the 2025-01 run period, default calibration of the collaboration (`default` variation, with the load of 23 December). Simulation: `mc` variation. Both: database copy `ccdb-2026-12-27.sqlite`, calibration time 2026-12-27 12:00:00, reconstruction `halld_recon` `c9d9ff4f9`. Simulation code before any fix, the reference of wave 1: HDGeant4 `d254de11`, halld_sim `5686ed19`, hdds `a325c2f6`. After wave 1, the reference of wave 2 and of Phase 1C: HDGeant4 `d254de11`, halld_sim `def4058c`, hdds `a325c2f6`. The code of each fix is on its card.
- **Runs:** the 49 runs are the tuning runs. A second set of runs confirms accepted fixes and is read once per wave.
- **Simulation:** 424 units of 1 000 generated events: inclusive photoproduction (`bggen`) and the exclusive reactions with π⁰, η → 2γ and η → 3π⁰.
- **Pass, open, fail:** a bin passes when its distance from data plus 2 errors is inside the tolerance. It fails when the distance minus 3 errors is outside. Everything between is open. No value means that a peak fit or a median finds too few events on one side.
- **Tolerance:** the number in the tables below, or the run-to-run spread of the data where that is larger. For small shares it is capped at half of the value in data. All distances on these pages are in units of the tolerance used.
- **Noise:** each fix runs on the same generated events as the reference, in 8 blocks. The noise of a change is the larger of the spread of the 8 differences and the change seen when only the random numbers differ.
- **Level:** 1 decides about a photon (energy, shape, time, π⁰ and η peaks). 2 tests one mechanism. 3 is context and never blocks a fix.
- **Harm:** a fix that makes a group of level 1 criteria worse beyond the noise, twice, is not accepted. A gain in one group does not pay for damage in another.

The criteria start from 53 lines of the earlier forward calorimeter program. Time against the beam bunch, the crystal-glass boundary and several single-mechanism tests were added.

## How to read the plots

- **Distribution:** one panel for each bin. Points are data with statistical errors, the line is one simulation. The simulated histogram is scaled to the number of data entries in the drawn range, so only the shape is compared. Position, width and other values are written above the panel, with errors from whole runs (data) and blocks of events (simulation).
- **Lower part of a panel:** simulation minus data, divided by the combined statistical error. With millions of entries a small difference gives a large value there; the tolerance decides, not this panel.
- **Trend:** the value of each bin against energy or distance. The grey box is the tolerance around the data.
- **Dotted lines and grey bands** mark the cut or range that a share is counted in. For block energies the dotted lines are the medians.
- **Title:** the bin with the largest distance from data in tolerances.
- **Under 1 000 entries** a distribution is not drawn. The table still gives its value.
- **Events outside the drawn range** are named under the plot.

**Places:** "at boundary" means that the largest block of the photon is in the outer ring of crystals or in the glass blocks next to them (within 46 cm of the beam axis in x and y). "Inner" is everything else. A pitch is the size of one block.

**Criteria added later:** 98 criteria were set in Phase 0. The delay of late photons was added on 30 December before wave 2, the two shares of early and late beam after it. The simulation before any fix was scored again on all 103.
- **Finders:** ILRECO is the second shower finder of the collaboration. Criteria marked ILRECO use its showers, all others the standard finder.

## Time

Time comes first in this program. The hit time, the photon time and the choice of the beam bunch depend on each other, so each step has its own criterion, with and without the bunch time.

<div style="overflow-x:auto">

| Criterion | What is compared | Why it is there | Parts | Sample | Tolerance | Level |
|---|---|---|---|---|---|---|
| [T01](../initial/#T01-C) | centre of the time of hits in π⁰ photons against the bunch | Offset of single hits from the beam bunch, by hit energy. Shows time walk and wrong constants. | crystals, lead glass | π⁰ | 0.2 ns | 1 |
| [T02](../initial/#T02-C) | width of the time of hits in π⁰ photons against the bunch | Time resolution of single hits. The direct test of the time spread in the simulation. | crystals, lead glass | π⁰ | 10% | 1 |
| [T03](../initial/#T03-C) | share of hits in π⁰ photons more than 4 ns from the bunch | Hits far from the bunch inside a photon. Found the small pulses ahead of large ones in glass. | crystals, lead glass | π⁰ | 3 %, at most 50% of the data value | 1 |
| [T04](../initial/#T04-C) | time of a photon's hits against its largest hit, width by distance | Resolution without the bunch time, by distance from the largest block. Separates the pulse from the shower. | crystals, lead glass | π⁰ | 10% | 1 |
| [T05](../initial/#T05-C) | time of a photon's hits against its largest hit, centre by hit energy | Time walk that is left after the corrections, without the bunch time. | crystals, lead glass | π⁰ | 0.2 ns | 1 |
| [T06](../initial/#T06-C) | slope of the hit time against the logarithm of the hit energy | One number for the time walk over all hit energies. | crystals, lead glass | π⁰ | 0.1 | 2 |
| [T07](../initial/#T07-C) | spread of the block-to-block time offsets | Quality of the block time offsets. The simulation has none. | crystals, lead glass | π⁰ | 10% | 2 |
| [T08](../initial/#T08-C) | centre of the photon time against the bunch, the collaboration's showers | The time the physics analysis uses. Its offset shifts every timing cut. | crystals, lead glass | π⁰ | 0.1 ns | 1 |
| [T09](../initial/#T09-C) | width of the photon time against the bunch, the collaboration's showers | The photon time resolution, which decides how well the bunch is chosen. | crystals, lead glass | π⁰ | 10% | 1 |
| [T08i](../initial/#T08i-C) | centre of the photon time against the bunch, ILRECO showers | The same offset with ILRECO, to separate the finder from the pulse. | crystals, lead glass | π⁰ | 0.1 ns | 1 |
| [T09i](../initial/#T09i-C) | width of the photon time against the bunch, ILRECO showers | The same resolution with ILRECO. | crystals, lead glass | π⁰ | 10% | 1 |
| [T10](../initial/#T10-C) | photon time in units of its stated error, width | Tests the errors given to photon times. They weigh the vote for the bunch. | crystals, lead glass | π⁰ | 10% | 2 |
| [T15](../initial/#T15-C) | centre of the photon time against the bunch, away from the boundary and next to it | T08 mixes single photons with photons merged at the boundary. This one separates them. | crystals, lead glass | π⁰ | 0.1 ns | 2 |
| [T16](../initial/#T16-C) | width of the photon time against the bunch, away from the boundary and next to it | The same separation for the resolution. | crystals, lead glass | π⁰ | 10% | 2 |
| [T17](../initial/#T17-C) | share of photons more than 2 ns from the bunch, away from the boundary and next to it | Photons far from the bunch, mostly crystal echoes merged into boundary photons. | crystals, lead glass | π⁰ | 2 %, at most 50% of the data value | 2 |
| [T19](../initial/#T19-C) | share of photons above 1 GeV two accelerator slots late (1.0 to 1.7 ns) | Part of the beam arrives 1.336 ns late in some runs. Tests that share. | crystals, lead glass | π⁰ | 0.3 %, at most 50% of the data value | 2 |
| [T20](../initial/#T20-C) | share of photons above 1 GeV two accelerator slots early (1.0 to 1.7 ns) | The same for the part that arrives early. | crystals, lead glass | π⁰ | 0.3 %, at most 50% of the data value | 2 |
| [T11](../initial/#T11-C) | share of the hit energy more than 10 ns from the bunch | Energy from other bunches in the readout window. | crystals, lead glass | inclusive (`bggen`) | 3 % | 2 |
| [T12](../initial/#T12-C) | share of hits more than 10 ns from the bunch, by hit energy | Hits from other bunches, by hit energy. | crystals, lead glass | inclusive (`bggen`) | 3 % | 2 |
| [T13](../initial/#T13-C) | share of blocks with two or more pulses | Second pulses in one block, from pile-up, echoes and early pulses. | crystals, lead glass | inclusive (`bggen`) | 10% | 2 |
| [T18](../initial/#T18-G) | how late the late photons next to the crystals are (median between 2 and 5 ns) | The share and the delay of late photons are independent. This one tests the delay. | lead glass | π⁰ | 0.4 ns | 2 |
| [T21](../initial/#T21-G) | merged photons more than 1 ns later than the energy-weighted time of their two showers, by share of the crystal shower | A large crystal pulse is followed by a small copy 181 ns later. When the copy is added to a photon shared by crystals and lead glass, the photon comes out late. This happens more often when the crystals hold most of the energy, so the two shares test the cause of the late photons. | lead glass | π⁰ | 2 %, at most 50% of the data value | 2 |
| [T14](../initial/#T14-C) | time difference of the two photons of a π⁰: width | Time resolution from two photons of one π⁰. The bunch time cancels. | crystals, lead glass | π⁰ | 10% | 1 |

</div>

## Hits

The blocks of a photon are the input of every shower finder and of the networks. Thresholds, noise and light yield show up here first.

<div style="overflow-x:auto">

| Criterion | What is compared | Why it is there | Parts | Sample | Tolerance | Level |
|---|---|---|---|---|---|---|
| [H01](../initial/#H01-C) | median energy of the blocks of π⁰ photons | Typical block energy in a photon. Tests light sharing and energy scale of single blocks. | crystals, lead glass | π⁰ | 5% | 1 |
| [H02](../initial/#H02-C) | lower edge of the block energies of π⁰ photons (5% point) | The lowest energies the readout keeps. Tests the threshold. | crystals, lead glass | π⁰ | 5% | 2 |
| [H03](../initial/#H03-C) | blocks above 10 MeV in a π⁰ photon | Number of soft blocks. Sensitive to the threshold and the shower tails. | crystals, lead glass | π⁰ | 0.35 | 1 |
| [H04](../initial/#H04-C) | blocks above 30 MeV in a π⁰ photon | Number of blocks well above threshold. Tests the shower width without the threshold. | crystals, lead glass | π⁰ | 0.25 | 1 |
| [H05](../initial/#H05-C) | hits in time per event | Total number of hits from the event itself. | crystals, lead glass | inclusive (`bggen`) | 5% | 2 |
| [H06](../initial/#H06-C) | hits out of time per event | Total number of hits from other bunches. | crystals, lead glass | inclusive (`bggen`) | 5% | 2 |
| [H07](../initial/#H07-C) | pulse integral over peak | Pulse shape. The simulation converts between height and integral with this ratio. | crystals, lead glass | inclusive (`bggen`) | 5% | 2 |

</div>

## Showers

The shape of a shower decides how photons are told from hadrons and how close photons are separated. Each criterion is read for the standard finder and, where marked with i, for ILRECO.

<div style="overflow-x:auto">

| Criterion | What is compared | Why it is there | Parts | Sample | Tolerance | Level |
|---|---|---|---|---|---|---|
| [S01](../initial/#S01-C) | share of a π⁰ photon's energy in its largest block | How compact a shower is. The strongest single input for telling photons from hadrons. | crystals, lead glass | π⁰ | 5% | 1 |
| [S02](../initial/#S02-C) | width of a π⁰ photon's shower | Shower width, the second shape variable of photon selections. | crystals, lead glass | π⁰ | 5% | 1 |
| [S03](../initial/#S03-C) | share of the energy within one pitch of the centre | Energy near the shower axis. Separates a wrong core from wrong tails. | crystals, lead glass | π⁰ | 5% | 2 |
| [S01i](../initial/#S01i-C) | share of a π⁰ photon's energy in its largest block, ILRECO | The same compactness with ILRECO. | crystals, lead glass | π⁰ | 5% | 1 |
| [S02i](../initial/#S02i-C) | width of a π⁰ photon's shower, ILRECO | The same width with ILRECO. | crystals, lead glass | π⁰ | 5% | 1 |
| [S03i](../initial/#S03i-C) | share of the energy within one pitch of the centre, ILRECO | The same core energy with ILRECO. | crystals, lead glass | π⁰ | 5% | 2 |

</div>

## Reference decays

The π⁰ and η masses are known, so the peaks test energy scale and resolution together. They can stop a fix on their own.

<div style="overflow-x:auto">

| Criterion | What is compared | Why it is there | Parts | Sample | Tolerance | Level |
|---|---|---|---|---|---|---|
| [D01](../initial/#D01-C) | π⁰, both photons: peak position | Energy scale of photons, by energy. | crystals, lead glass | π⁰ | 0.5% | 1 |
| [D02](../initial/#D02-C) | π⁰, both photons: peak width | Energy resolution of photons, with the position resolution. | crystals, lead glass | π⁰ | 5% | 1 |
| [D03](../initial/#D03-C) | η, both photons: peak position | Energy scale at higher photon energies and larger angles between photons. | crystals, lead glass | η → 2γ | 0.5% | 1 |
| [D04](../initial/#D04-C) | η, both photons: peak width | Resolution at higher photon energies. | crystals, lead glass | η → 2γ | 5% | 1 |
| [D01i](../initial/#D01i-C) | π⁰, both photons: peak position, ILRECO | Energy scale with ILRECO. | crystals, lead glass | π⁰ | 0.5% | 1 |
| [D02i](../initial/#D02i-C) | π⁰, both photons: peak width, ILRECO | Resolution with ILRECO. | crystals, lead glass | π⁰ | 5% | 1 |
| [D03i](../initial/#D03i-C) | η, both photons: peak position, ILRECO | Energy scale at higher energies with ILRECO. | crystals, lead glass | η → 2γ | 0.5% | 1 |
| [D04i](../initial/#D04i-C) | η, both photons: peak width, ILRECO | Resolution at higher energies with ILRECO. | crystals, lead glass | η → 2γ | 5% | 1 |
| [D05](../initial/#D05) | η → 3π⁰: peak position | Six photons at once. A small error of the scale adds up here. | all | η → 3π⁰ | 0.7% | 1 |
| [D06](../initial/#D06) | η → 3π⁰: peak width | Resolution for six photons. | all | η → 3π⁰ | 7% | 1 |

</div>

## Boundary

Photons that share crystals and glass go through both corrections and a merging step.

<div style="overflow-x:auto">

| Criterion | What is compared | Why it is there | Parts | Sample | Tolerance | Level |
|---|---|---|---|---|---|---|
| [B01](../initial/#B01) | π⁰ with one photon on each side: peak position | Relative energy scale of crystals and glass. | crystal-glass boundary | π⁰ | 0.5% | 1 |
| [B02](../initial/#B02) | π⁰ with one photon on each side: peak width | Resolution with one photon in each detector. | crystal-glass boundary | π⁰ | 5% | 1 |
| [B03](../initial/#B03) | π⁰ with a photon next to the boundary: peak position | Energy scale of photons that hit the last blocks before the boundary. | crystal-glass boundary | π⁰ | 0.5% | 1 |
| [B04](../initial/#B04) | π⁰ with a photon next to the boundary: peak width | Resolution of these photons. | crystal-glass boundary | π⁰ | 5% | 1 |
| [B01i](../initial/#B01i) | π⁰ with one photon on each side: peak position, ILRECO | Relative scale with ILRECO. | crystal-glass boundary | π⁰ | 0.5% | 1 |
| [B02i](../initial/#B02i) | π⁰ with one photon on each side: peak width, ILRECO | Resolution across the boundary with ILRECO. | crystal-glass boundary | π⁰ | 5% | 1 |
| [B03i](../initial/#B03i) | π⁰ with a photon next to the boundary: peak position, ILRECO | Photons at the boundary with ILRECO. | crystal-glass boundary | π⁰ | 0.5% | 1 |
| [B04i](../initial/#B04i) | π⁰ with a photon next to the boundary: peak width, ILRECO | Resolution of photons at the boundary with ILRECO. | crystal-glass boundary | π⁰ | 5% | 1 |
| [B05](../initial/#B05) | time of the crystal photon minus the glass photon in a π⁰: centre | Time offset between the two detectors, without the bunch time. | crystal-glass boundary | π⁰ | 0.1 ns | 1 |
| [B06](../initial/#B06) | time of the crystal photon minus the glass photon in a π⁰: width | Joint time resolution of both detectors, without the bunch time. | crystal-glass boundary | π⁰ | 10% | 1 |
| [B07](../initial/#B07) | photons next to the boundary whose crystal and glass parts were merged: share | How often a photon at the boundary is found as one object from two parts. | crystal-glass boundary | π⁰ | 3 % | 1 |
| [B08](../initial/#B08) | merged photons: crystal part time minus glass part time, width | Time difference of the two parts of a merged photon. They are merged without a time check. | crystal-glass boundary | π⁰ | 10% | 2 |

</div>

## Event level

These show whether both sides select the same kind of events. They are read beside every criterion that depends on lost events.

<div style="overflow-x:auto">

| Criterion | What is compared | Why it is there | Parts | Sample | Tolerance | Level |
|---|---|---|---|---|---|---|
| [E01](../initial/#E01) | events accepted without any vote for the bunch | Events with no photon or track to choose the bunch. Their photon times have no reference. | all | inclusive (`bggen`) | 1 % | 2 |
| [E02](../initial/#E02) | votes for the bunch per event | How many votes decide the bunch. | all | inclusive (`bggen`) | 10% | 3 |
| [E03](../initial/#E03) | neutral showers per event | Follows the mix of reactions in the simulation, so it only gives context. | all | inclusive (`bggen`) | 5% | 3 |
| [E04](../initial/#E04) | beam photons per event within 10 ns | Beam photons near the bunch. Checks the beam rate behind the random background. | all | inclusive (`bggen`) | 5% | 3 |

</div>

## Not verified

The simulated sample holds few inclusive events, so criteria on out-of-time hits have errors of 1 to 3%. No criterion tests the barrel calorimeter. The tolerances are choices of this program and were not reviewed by the collaboration.

## Sources

`space-simulation/criteria/criteria.yaml` (definitions), `scripts/simulation/400_score.py` (scores), `scripts/simulation/702_site_plots.py` (plots).
