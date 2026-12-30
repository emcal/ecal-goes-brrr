---
title: "Waves and phases"
description: "What was tried in each phase and wave, when, and what was accepted."
---

A phase is one stage of the program. A wave is a set of 6 to 10 fixes that are designed, run and judged together. After each wave the accepted fixes are combined, tested as one simulation and become the reference of the next wave.

## Results

Of the waves: accepted; not accepted; parked (the effect is real, the fix cannot stand alone yet); deferred (the test could not decide); waiting (tested, decision open).

Data: 49 runs of the 2025-01 run period, default calibration of the collaboration (`default` variation, with the load of 23 December). Simulation: `mc` variation. Both: database copy `ccdb-2026-12-27.sqlite`, calibration time 2026-12-27 12:00:00, reconstruction `halld_recon` `c9d9ff4f9`.

Simulation code before any fix, the reference of wave 1: HDGeant4 `d254de11`, halld_sim `5686ed19`, hdds `a325c2f6`. After wave 1, the reference of wave 2 and of Phase 1C: HDGeant4 `d254de11`, halld_sim `def4058c`, hdds `a325c2f6`. The code of each fix is on its card.

## Phase 0: framework

27 December 2026. The criteria, their plots and tolerances were set, real data were reconstructed on the same software as the simulation, and the noise was measured with repeated simulations. No fix was tried. State of the simulation: [Initial](../initial/).

## Phase 1, wave 1

Designed and run from 27 December, combined and accepted on 30 December 2026 (00:03 UTC). Two fixes entered the simulation. The combined run and its repeat were judged on 29 December: the effects add up and no group of criteria is harmed. The fixes were scored on 98 criteria. State after it: [After wave 1](../after-wave-1/).

<div style="overflow-x:auto">

| Card | Tested | Result | Reason |
|---|---|---|---|
| [Crystal pulse time spread by pulse height](../cards/crystal-pulse-time-spread/) | 2026-12-27 | accepted | Crystal time agrees much better, confirmed on separate runs. |
| [Glass pulse time spread by pulse height, first form](../cards/glass-pulse-time-spread/) | 2026-12-27 | not accepted | Single hits improve, whole photons get worse. |
| [Small pulse ahead of a large pulse, first form](../cards/early-pulse-first-form/) | 2026-12-27 | parked | Glass photons get too many blocks. |
| [Crystal readout echo, first test](../cards/crystal-echo-first-test/) | 2026-12-27 | deferred | The criteria could not see an echo. |
| [Recorded random triggers on simulated events](../cards/random-triggers/) | 2026-12-27 | accepted | Hits from other bunches appear without any fit. |
| [Cherenkov light in lead glass](../cards/glass-cherenkov-light/) | 2026-12-27 | parked | The π⁰ and η peaks in glass get worse, because the light is too concentrated in the central block. |

</div>

## Phase 1, wave 2

Designed and run on 30 December 2026. Two fixes are accepted, one waits for a decision. The combined run of the crystal clock and the readout threshold was judged on 30 December: 16 of 17 predicted bins move toward data and no group is harmed. The threshold was accepted on 30 December, so this combination becomes the reference of wave 3. This wave was scored on 99 criteria.

<div style="overflow-x:auto">

| Card | Tested | Result | Reason |
|---|---|---|---|
| [Crystal time and the 4 ns sampling clock](../cards/crystal-sampling-clock/) | 2026-12-30 | accepted | Crystal photon time agrees better, confirmed on separate runs. |
| [Small pulse ahead of a large glass pulse, second form](../cards/early-pulse-second-form/) | 2026-12-30 | parked | Glass photons still get too many blocks. |
| [Crystal readout threshold](../cards/crystal-readout-threshold/) | 2026-12-30 | accepted | All seven predicted criteria improve, but the energy scale was not set again. |
| [Cherenkov light and early pulse in glass together](../cards/glass-light-and-early-pulse/) | 2026-12-30 | parked | The π⁰ peak in glass gets worse. |
| [Glass pulse time spread by pulse height, second form](../cards/glass-pulse-time-spread-second-form/) | 2026-12-30 | waiting | Glass time improves strongly, photons above 4 GeV get too wide. |
| [Crystal readout echo, second test](../cards/crystal-echo-second-test/) | 2026-12-30 | deferred | The criteria count one pulse per block, so the size of the echo stays open. |

</div>

## Phase 1C: check of four corrections from All-AI

30 December 2026. All-AI trains one network for photon reconstruction on simulated hits and needs these hits to look like data. It corrects them with four curves made from the difference between data and simulation. The check ran each curve alone and all four together on the simulation after wave 1. No correction enters the simulation by this check. The two lead-glass corrections are tested again in wave 3, each with its own run and repeat, marked as stand-ins for a cause not yet found. The two crystal corrections stay out.

### Results in Phase 1C

- **Candidate:** an effect of the detector. The criteria it was not made from do not lose beyond the limits, and at least one gains. "With losses" means that more of their bins move away than toward data.
- **Bridge:** it works for single hits, but it copies a constant of the reconstruction or changes a unit. All-AI can use it, the simulation does not take it.
- **Refused:** it harms a group of criteria or a π⁰ or η peak, and the harm shows again in a repeat with new random numbers.
- **Open:** a peak got worse in the combined run, and no repeat was made. "Leaning to refused" says which way the numbers point.

<div style="overflow-x:auto">

| Card | Tested | Result | Reason |
|---|---|---|---|
| [All-AI correction: energy of lead-glass hits](../cards/all-ai-glass-energy/) | 2026-12-30 | open | Blocks in glass agree better. In the combined run the π⁰ and η peaks in glass end 1.3 to 1.9% above data. |
| [All-AI correction: energy of crystal hits](../cards/all-ai-crystal-energy/) | 2026-12-30 | open, leaning to refused | 0.4 to 1.3% larger than the measured difference, and photons get more blocks. |
| [All-AI correction: time of crystal blocks](../cards/all-ai-crystal-time/) | 2026-12-30 | bridge | Agrees better, mostly by copying a constant of the reconstruction. |
| [All-AI correction: time of lead-glass blocks](../cards/all-ai-glass-time/) | 2026-12-30 | candidate, with losses | A real pulse effect that harms no group. Its cause is not known, and photon times above 4 GeV get worse. |
| [All-AI: the four corrections together](../cards/all-ai-four-corrections/) | 2026-12-30 | combined run, without a result of its own | The effects add up, with the same weak points as the energy corrections alone. |

</div>

## Phase 1, wave 3

In design.
