---
title: Simulation tuning against data
description: "The simulation of the forward calorimeter compared with real data while a tuning loop changed it: which comparisons pass, how far each is from data, and what each change taught."
tableOfContents:
  maxHeadingLevel: 3
---

:::danger[Hall D internal]
Hall D internal. Do not share outside the collaboration. Real data of the GlueX 2025-01 run period.
:::

*The program's report of 9 December 2026 to its lead, carried here as it stood; 'you' in the text is the program lead.*

<style>
.sl-markdown-content .r-simulation-against-data {
  --bg: #f7f8f6; --fg: #1d2326; --muted: #59646b; --line: #d6dbd8; --plate: #ffffff;
  --data: #1f5aa6; --sim: #c0582b; --warn-bg: #fbeee6; --warn-fg: #7a2f12; --ok: #3d7f47;
  --serif: "IBM Plex Serif", Georgia, serif; --sans: "IBM Plex Sans", system-ui, sans-serif; --mono: "IBM Plex Mono", ui-monospace, monospace}
:root[data-theme="dark"] .sl-markdown-content .r-simulation-against-data {
  --bg: #15191b; --fg: #e3e7e8; --muted: #a2adb2; --line: #34393c; --plate: #ffffff;
  --data: #7fb0ec; --sim: #ee9a73; --warn-bg: #3a2418; --warn-fg: #f4c4ab; --ok: #8fc79a}
.sl-markdown-content .r-simulation-against-data p, .sl-markdown-content .r-simulation-against-data li {max-width: 68ch;}
.sl-markdown-content .r-simulation-against-data .answer {border-left: 4px solid var(--sim); padding: 4px 0 4px 16px; margin: 16px 0;}
.sl-markdown-content .r-simulation-against-data .answer p {margin: 8px 0;}
.sl-markdown-content .r-simulation-against-data figure {margin: 16px 0 24px;}
.sl-markdown-content .r-simulation-against-data figure img {display: block; width: 100%; background: var(--plate); border-radius: 6px; border: 1px solid var(--line);}
.sl-markdown-content .r-simulation-against-data figcaption {font-size: 14px; color: var(--muted); margin-top: 8px;}
.sl-markdown-content .r-simulation-against-data .reading {font-weight: 500;}
.sl-markdown-content .r-simulation-against-data .tablewrap {overflow-x: auto; margin: 12px 0 20px;}
.sl-markdown-content .r-simulation-against-data table {border-collapse: collapse; font-size: 14px; min-width: 560px;}
.sl-markdown-content .r-simulation-against-data th, .sl-markdown-content .r-simulation-against-data td {text-align: left; vertical-align: top; padding: 6px 10px; border-bottom: 1px solid var(--line);}
.sl-markdown-content .r-simulation-against-data th {font-weight: 600;}
.sl-markdown-content .r-simulation-against-data td.num {font-variant-numeric: tabular-nums; white-space: nowrap;}
.sl-markdown-content .r-simulation-against-data .state {display: inline-block; font-size: 12px; font-weight: 600; padding: 1px 8px; border-radius: 10px; border: 1px solid currentColor; white-space: nowrap;}
.sl-markdown-content .r-simulation-against-data .no {color: var(--sim);}
.sl-markdown-content .r-simulation-against-data .partly {color: #b08a1e;}
.sl-markdown-content .r-simulation-against-data .yes {color: var(--ok);}
.sl-markdown-content .r-simulation-against-data .flow {display: flex; flex-wrap: wrap; gap: 8px; align-items: center; margin: 12px 0; font-size: 14px;}
.sl-markdown-content .r-simulation-against-data .flow span {border: 1px solid var(--line); border-radius: 6px; padding: 6px 10px; background: var(--plate); color: #1d2326;}
.sl-markdown-content .r-simulation-against-data .flow b {color: var(--muted); font-weight: 400;}
.sl-markdown-content .r-simulation-against-data details {border-top: 1px solid var(--line); padding: 10px 0;}
.sl-markdown-content .r-simulation-against-data summary {cursor: pointer; font-weight: 600;}
.sl-markdown-content .r-simulation-against-data code, .sl-markdown-content .r-simulation-against-data .ref {font-family: var(--mono); font-size: 13px;}
.sl-markdown-content .r-simulation-against-data .small {font-size: 14px; color: var(--muted);}
</style>

<div class="report r-simulation-against-data">

The forward calorimeter's simulation compared with real data while the tuning loop changes it. Restarted 8 December 2026 on your word (update of 9 December in its own section below), under the changed loop rules: the first step was a review of every change tried so far, in the section "What each change taught" below (checked independently), and the first diagnosis measurements are in, in the section "First diagnosis results". Before that, at the Phase 9 gate (01:23 UTC), the loop had stopped by its old rule after batches 4, 5 and 6 accepted nothing; one change is accepted (batch 3), and the 20 locked runs were read once. The figures below are on those locked runs; the review uses only the tuning and selection runs.

## Passing rows, as released and now

The comparison table has 53 lines (hits, timing, showers, reference decays), split into 543 rows: crystals and lead glass apart, and bins of energy or region. A row passes when data and simulation agree within the line's tolerance including twice the error, and fails when they differ by more than the tolerance plus three errors; the rest are inconclusive. The tolerances were frozen on 7 December before they were read. Here the table is read on the 20 locked runs: real-data runs that no step of the loop looked at, kept for this one final read. Each family has two bars: the simulation as released (hatched) and the current one.

![Stacked bars of pass, inconclusive, fail and not-filled rows for four families, as released and now](../../../assets/simulation-against-data/ECAL-66-scorecard.png)

<p class="figcap">ECAL-66. Rows of the comparison table per family and verdict, against the 20 locked real-data runs and the matching fifth of the simulation (150 000 events). Hatched: the simulation as released; plain: the current one (accepted in batch 3: crystal readout threshold 24 MeV, a per-block crystal gain map from data, crystal and glass energy scales). Grey: rows not filled.</p>

On the locked runs, passing rows went from 93 to 125 of 413 (the 543-row table less 16 rows of the duplicate shower line, explained below, and 114 rows that need separate pulse and random-trigger runs, which exist for the tuning runs only, or the run-to-run spread over many runs). The reference decays went from 2 to 24 passing rows. The timing family did not move: 124 of its 166 rows fail. The tuning runs give the same picture (187 → 217 passing).

## Distance of each required line from data

22 of the 53 lines are required: the tuning would be complete only when all of them pass. A 23rd, the largest-block share of a shower, is the same number as the largest-block share of a photon and is counted once. For each, the figure shows the distance of the simulation from data in units of the line's tolerance: the difference divided by the tolerance, as the median over the line's bins. At 1 the simulation sits exactly at the tolerance; the shaded side is inside it. The open grey point is the simulation as released, the filled blue point the current one, joined by an arrow when it moved. Crystals, glass and pairs with one photon in each are separate rows. The barrel program draws the same figure for its lines.

![Dot chart: for each required line and detector part, distance from data in tolerance units, as released and now, on a logarithmic axis](../../../assets/simulation-against-data/ECAL-67-distance-to-data.png)

<p class="figcap">ECAL-67. Distance from real data in tolerances (logarithmic axis), the 20 locked real-data runs against the matching part of the simulation. Right: today's verdict and how many of the line's bins pass. Three required lines are not drawn: showers lost to the reconstruction's time cut (the event records do not hold them), the π⁰ mass spread per block (the per-block fit was never run on the simulation, so there is nothing to compare) and the random-trigger line (random-trigger runs exist for the tuning runs only). The largest-block share of a shower is drawn once, as the largest-block share of a photon: the two are the same number. A median over bins can sit inside the tolerance while single bins fail, so the verdict on the right is the one that counts.</p>

10 of 41 sat within tolerance as released, 26 now. The crystal π⁰ position moved from 9.2 to 0.0 tolerances and its width from 11.4 to 0.5; the η → γγ position passes for every photon location. Still far: pairs with one photon in each part (π⁰ position 3.5), η → 3π⁰ position (3.2), and every timing and background line (up to 12 tolerances), which needs beam background in the simulation.

<div class="answer">
<p><strong>One accepted change, and it holds on runs nobody looked at.</strong> Batch 3 raised the crystal readout threshold to 24 MeV, added a per-block crystal gain map measured from data and corrected the crystal and glass energy scales. On the 20 locked runs, read once at the end, the required rows pass 76 times against 48 for the simulation as released, and fail 85 times against 123. No row that passed as released fails with the change. The tuning runs (87 against 62 passing) and the selection runs (71 against 48) show the same order. The largest gain is in the reference decays: 19 of their 34 required rows pass, against 2.</p>
<p><strong>The loop has stopped.</strong> Batches 4, 5 and 6 tried shower sharing, beam background and pulse timing, and none met its own written prediction, so the loop stopped by its rule of three batches in a row without an accepted change.</p>
<p><strong>What the simulation still lacks.</strong> Energy from other beam bunches: in data 35% of crystal energy arrives more than 10 ns from the event's bunch, in the simulation 6%, and all of that 6% comes from the 12% of simulated events in which the reconstruction finds no bunch (0.3% in data). Glass showers that spread over more, softer blocks. The share of showers between crystals and glass (1.55 against 1.04 per event in the crystals, 1.08 against 1.62 in the glass). Every timing line, the π⁰ peak for pairs with one photon in each part (3.5 tolerances off) and the η → 3π⁰ position (2.2%, 3.2 tolerances) fail for both simulations alike.</p>
<p><strong>Upstream.</strong> The batch 3 change now meets every condition the loop sets. Its threshold is a code setting; its gain map and scales are calibration-type corrections that may belong in the calibration database for simulation. Nothing goes upstream without your word. The check of a possible smearing defect in the detector-response code is still waiting for your A (check now) or B (wait).</p>
<p class="small">Not checked at the gate: the neural networks on the locked runs, a second generated sample, the smearing check. Data: the collaboration's reconstruction, 113 runs split 68 / 25 / 20. Simulation: 750 000 generated exclusive events, split the same way. Errors from resampling whole runs.</p>
</div>

<a id="update-1209"></a>

## Update of 9 December: background side as real data

Random triggers record the detector at random moments of the same runs, so they measure the beam background without an event. Until now ECAL read them through the simulation's path with the simulation's calibration. They have now been reconstructed as real data, with the final calibration of each run: 63 files of the tuning runs, 112 772 events with beam. Two comparisons were read again on them.

<div class="tablewrap"><table>
<thead><tr><th>Quantity</th><th>Before (simulation path)</th><th>Now (as real data)</th><th>What it says</th></tr></thead>
<tbody>
<tr><td>background energy per random event, crystals</td><td class="num">0.578 GeV</td><td class="num">0.609 GeV</td><td>18% above the background the simulation lays on (0.497 GeV); the line still passes its tolerance</td></tr>
<tr><td>background energy per random event, glass</td><td class="num">0.173 GeV</td><td class="num">0.170 GeV</td><td>now equal to the simulation's (difference 0.3%)</td></tr>
<tr><td>late energy above 1 GeV, triggered over random, crystals</td><td class="num">2.92</td><td class="num">2.83</td><td rowspan="2">the reading of the late-energy figure below stands: plain random background gives only a third to a half of the late energy in triggered events</td></tr>
<tr><td>late energy above 1 GeV, triggered over random, glass</td><td class="num">1.90</td><td class="num">1.90</td></tr>
</tbody></table></div>

The real-data reading moves the crystal background up by about 5% and leaves the glass where it was; no verdict changes. The late-energy figure further down still shows the older random side; its numbers move by at most 5%.

The background events that are laid on simulated events were converted again on the final calibration as well (947 files). Checked event by event, their crystal and glass hits equal the real-data reconstruction, and their crystal timing needs a shift of only 0.07 ns (early runs) and 0.15 ns (late runs) to sit on the simulation's bunch pattern; the old files needed 1.4-1.6 ns. Their barrel-calorimeter pulses are stored in another form than before and make 70% of events vote for a wrong beam bunch, so they are left out whenever these files are laid on simulation. New simulation with them has not been made for this page; that waits for your word.

The run-to-run calibration findings of 9 December (the π⁰ peak per run against the database's per-run glass scale) are on the page Hall D Calibration Faults.

## Reference decays, before and after

The π⁰ and η decays are the standard check of a calorimeter's energy scale: their masses are known, so the peak position and width in data and simulation must agree. Each cell is data divided by simulation, minus one, on the 20 locked runs; the error comes from resampling whole runs. The σ column gives the same number in units of its error, as released → with the batch 3 change.

<div class="tablewrap"><table>
<thead><tr><th>Reaction</th><th>Photons in</th><th>Quantity</th><th>As released</th><th>Batch 3 change</th><th>In σ</th><th>Tolerance</th><th>Verdict now</th></tr></thead>
<tbody>
<tr><td>π⁰ → γγ</td><td>crystals</td><td>peak position</td><td class="num">+4.61% ± 0.08</td><td class="num">−0.01% ± 0.08</td><td class="num">+54.9 → −0.1</td><td class="num">±0.5%</td><td>pass</td></tr>
<tr><td>π⁰ → γγ</td><td>glass</td><td>peak position</td><td class="num">−1.20% ± 0.17</td><td class="num">+0.03% ± 0.18</td><td class="num">−6.9 → +0.2</td><td class="num">±0.5%</td><td>pass</td></tr>
<tr><td>π⁰ → γγ</td><td>one in each</td><td>peak position</td><td class="num">+3.26% ± 0.13</td><td class="num">+1.75% ± 0.13</td><td class="num">+24.7 → +13.3</td><td class="num">±0.5%</td><td>fail</td></tr>
<tr><td>π⁰ → γγ</td><td>crystals</td><td>peak width</td><td class="num">+56.80% ± 1.90</td><td class="num">+2.42% ± 1.21</td><td class="num">+29.8 → +2.0</td><td class="num">±5%</td><td>pass</td></tr>
<tr><td>π⁰ → γγ</td><td>glass</td><td>peak width</td><td class="num">+4.09% ± 2.76</td><td class="num">+5.88% ± 2.91</td><td class="num">+1.5 → +2.0</td><td class="num">±5%</td><td>inconclusive</td></tr>
<tr><td>π⁰ → γγ</td><td>one in each</td><td>peak width</td><td class="num">+22.31% ± 2.37</td><td class="num">+14.31% ± 2.16</td><td class="num">+9.4 → +6.6</td><td class="num">±5%</td><td>fail</td></tr>
<tr><td>η → γγ</td><td>crystals</td><td>peak position</td><td class="num">+3.67% ± 0.14</td><td class="num">+0.02% ± 0.15</td><td class="num">+25.3 → +0.1</td><td class="num">±0.54%</td><td>pass</td></tr>
<tr><td>η → γγ</td><td>glass</td><td>peak position</td><td class="num">−1.10% ± 0.14</td><td class="num">+0.18% ± 0.14</td><td class="num">−8.0 → +1.3</td><td class="num">±0.58%</td><td>pass</td></tr>
<tr><td>η → γγ</td><td>one in each</td><td>peak position</td><td class="num">+2.12% ± 0.10</td><td class="num">+0.21% ± 0.10</td><td class="num">+21.2 → +2.2</td><td class="num">±0.5%</td><td>pass</td></tr>
<tr><td>η → γγ</td><td>crystals</td><td>peak width</td><td class="num">+58.13% ± 7.66</td><td class="num">+8.93% ± 4.95</td><td class="num">+7.6 → +1.8</td><td class="num">±19%</td><td>inconclusive</td></tr>
<tr><td>η → γγ</td><td>glass</td><td>peak width</td><td class="num">−3.93% ± 3.35</td><td class="num">−3.67% ± 3.38</td><td class="num">−1.2 → −1.1</td><td class="num">±12%</td><td>pass</td></tr>
<tr><td>η → γγ</td><td>one in each</td><td>peak width</td><td class="num">+18.09% ± 2.21</td><td class="num">+7.28% ± 1.96</td><td class="num">+8.2 → +3.7</td><td class="num">±8.9%</td><td>inconclusive</td></tr>
<tr><td>η → 3π⁰</td><td>all six</td><td>peak position</td><td class="num">+3.91% ± 0.14</td><td class="num">+2.25% ± 0.14</td><td class="num">+28.8 → +16.6</td><td class="num">±0.7%</td><td>fail</td></tr>
<tr><td>η → 3π⁰</td><td>all six</td><td>peak width</td><td class="num">+8.14% ± 3.39</td><td class="num">+8.12% ± 3.59</td><td class="num">+2.4 → +2.3</td><td class="num">±9%</td><td>inconclusive</td></tr>
</tbody></table></div>

In the crystals the π⁰ peak went from 4.6% off (55σ) to 0.01% and its width from 57% to 2.4%; the η → γγ position now matches in every part. Pairs with one photon in each part (π⁰ position +1.75%, 13σ) and η → 3π⁰ (+2.25%, 17σ) still fail.

## The idea

A detector simulation turns generated particles into the signals a real detector would record: Geant4 tracks the particles through the material, and a detector-response step turns deposited energy into hits with the readout's thresholds, smearing and timing. The same reconstruction then runs on simulated and real events. If the simulation is right, the two give the same peaks, widths and shower shapes.

<div class="flow"><span>generated decays</span><b>→</b><span>Geant4 (energy deposits)</span><b>→</b><span>detector response (hits)</span><b>→</b><span>the collaboration's reconstruction</span><b>⇄ compare ⇄</b><span>real data, same reconstruction</span></div>

The tuning loop changes the simulation in small, physical steps, one mechanism per variant: a timing model, beam background laid on top, a gain map, an energy response. Each step is judged by one comparison table of 53 lines: hits, timing, showers and reference decays, crystals and lead glass apart, each with a tolerance written before it is read. A change is kept only when the lines it aims at move as predicted and no passing line breaks. Nothing is trained in this phase; neural networks are not a target.

## Final result on the locked runs

The 113 real-data runs were split, before any tuning, into three parts by whole run: 68 runs to tune on, 25 to choose between designs, and 20 locked runs that stay unread until the end. The simulation is split the same way. The locked runs show whether the accepted change only fits the runs it was tuned on. They are read once, for the simulation as released and for the accepted change.

A required row is one bin of one of the 22 required lines, with crystals and glass apart. The counts below are pass / inconclusive / fail / not filled.

<div class="tablewrap"><table>
<thead><tr><th>Runs</th><th>As released</th><th>With the batch 3 change</th></tr></thead>
<tbody>
<tr><td>tuning (68 runs)</td><td class="num">62 / 14 / 149 / 20</td><td class="num">87 / 27 / 111 / 17</td></tr>
<tr><td>selection (25 runs)</td><td class="num">48 / 25 / 139 / 29</td><td class="num">71 / 34 / 107 / 29</td></tr>
<tr><td><strong>locked (20 runs)</strong></td><td class="num">48 / 22 / 123 / 29</td><td class="num"><strong>76 / 32 / 85 / 29</strong></td></tr>
</tbody></table></div>

The π⁰ mass spread per block is left out of these counts: its simulated side holds a placeholder zero, because the per-block fit was never run on the simulation. Row by row, no row that passes as released fails with the change; three go from pass to inconclusive (two bins of the crystal block-energy spectrum and one glass edge row), each about one tolerance from data.

The change wins on every part, and by the most on the locked runs. On the locked runs the reference-decay rows go from 2 / 8 / 23 to 19 / 11 / 3.

The 29 rows not filled on the locked runs are photon bins with fewer than 1000 photons in 20 runs, and the glass π⁰ peak above 4 GeV, whose simulated fit fails on every part. The random-trigger and pulse lines are not read on the locked runs: their special runs were taken for the tuning part only.

### Failing lines on the locked runs

The size of a miss is the difference between data and simulation divided by the line's tolerance: 1 is at the tolerance. Only lines with a failing or inconclusive row are listed.

<div class="tablewrap"><table>
<thead><tr><th>Line</th><th>Rows pass / inc. / fail</th><th>Size (median, largest)</th><th>As released: pass / inc. / fail</th></tr></thead>
<tbody>
<tr><td>π⁰ → γγ peak position</td><td class="num">2 / 0 / 1</td><td class="num">3.5 (one photon in each part)</td><td class="num">0 / 0 / 3</td></tr>
<tr><td>π⁰ → γγ peak width</td><td class="num">1 / 1 / 1</td><td class="num">2.0, 2.9</td><td class="num">0 / 1 / 2</td></tr>
<tr><td>η → γγ peak width</td><td class="num">1 / 2 / 0</td><td class="num">0.6, 0.8</td><td class="num">1 / 0 / 2</td></tr>
<tr><td>η → 3π⁰ peak position</td><td class="num">0 / 0 / 1</td><td class="num">3.2</td><td class="num">0 / 0 / 1</td></tr>
<tr><td>η → 3π⁰ peak width</td><td class="num">0 / 1 / 0</td><td class="num">0.9</td><td class="num">0 / 1 / 0</td></tr>
<tr><td>island method follows the reference</td><td class="num">5 / 7 / 0</td><td class="num">1.2, 1.8</td><td class="num">1 / 3 / 8</td></tr>
<tr><td>block energy spectrum</td><td class="num">13 / 13 / 10</td><td class="num">1.2, 6.7</td><td class="num">10 / 6 / 20</td></tr>
<tr><td>readout threshold edge</td><td class="num">2 / 0 / 2</td><td class="num">2.4, 2.6 (glass)</td><td class="num">1 / 0 / 3</td></tr>
<tr><td>blocks above 10 MeV per photon</td><td class="num">8 / 1 / 3</td><td class="num">1.7, 2.3</td><td class="num">5 / 1 / 6</td></tr>
<tr><td>blocks above 30 MeV per photon</td><td class="num">8 / 2 / 2</td><td class="num">2.0, 6.0</td><td class="num">8 / 2 / 2</td></tr>
<tr><td>largest block's share of a photon</td><td class="num">11 / 1 / 0</td><td class="num">1.0</td><td class="num">11 / 1 / 0</td></tr>
<tr><td>blocks per shower</td><td class="num">7 / 2 / 3</td><td class="num">1.3, 1.5</td><td class="num">3 / 2 / 7</td></tr>
<tr><td>hit time: in-time peak</td><td class="num">7 / 0 / 13</td><td class="num">2.5, 9.1</td><td class="num">7 / 0 / 13</td></tr>
<tr><td>hit time: tails beyond 4, 10, 50 ns</td><td class="num">0 / 0 / 30</td><td class="num">7.6, 20.1</td><td class="num">0 / 0 / 30</td></tr>
<tr><td>hit energy out of time</td><td class="num">0 / 0 / 2</td><td class="num">8.6, 9.0</td><td class="num">0 / 0 / 2</td></tr>
<tr><td>blocks with two or more pulses</td><td class="num">0 / 0 / 10</td><td class="num">9.8, 10.0</td><td class="num">0 / 0 / 10</td></tr>
<tr><td>shower time minus bunch time</td><td class="num">1 / 2 / 7</td><td class="num">3.7, 9.8</td><td class="num">1 / 2 / 7</td></tr>
</tbody></table></div>

Passing in full: the π⁰ position against the softer photon's energy (7 of 7) and the η → γγ position (3 of 3). The timing lines are untouched by the change and sit 3 to 20 tolerances from data.

### Timing verdict and events without a bunch

In 12% of simulated events the reconstruction finds no beam bunch from the particles and places one 190-513 ns away from the hits, so all their hits count as out of time. In data this happens in 0.3% of events. The table below reads the timing lines on the locked runs both ways: with those events, as the rules count them, and with them left out.

<div class="tablewrap"><table>
<thead><tr><th>Line, locked runs</th><th>Data</th><th>Simulation, as counted</th><th>Simulation, events with a bunch only</th><th>Verdict</th></tr></thead>
<tbody>
<tr><td>crystal energy more than 10 ns from the bunch</td><td class="num">35.4%</td><td class="num">6.20%</td><td class="num">0.15%</td><td>fail both ways (9.0 and 10.9 tolerances)</td></tr>
<tr><td>glass energy more than 10 ns from the bunch</td><td class="num">25.6%</td><td class="num">1.19%</td><td class="num">0.06%</td><td>fail both ways (8.1 and 8.5)</td></tr>
<tr><td>crystal hits 0-30 MeV beyond 10 ns</td><td class="num">63.8%</td><td class="num">5.90%</td><td class="num">0.20%</td><td>fail both ways</td></tr>
<tr><td>crystal hits above 1 GeV beyond 10 ns</td><td class="num">30.8%</td><td class="num">5.89%</td><td class="num">0.15%</td><td>fail both ways</td></tr>
<tr><td>glass hits 0-30 MeV beyond 4 ns</td><td class="num">46.2%</td><td class="num">8.34%</td><td class="num">7.06%</td><td>fail both ways</td></tr>
</tbody></table></div>

All 32 hit-time and out-of-time rows fail either way. The events without a bunch are the simulation's only out-of-time energy; leaving them out moves it further from data.

### Two duplicate lines

The largest block's share of a shower and the largest block's share of a photon are computed from the same quantity and agree in all 704 row pairs of every table. The figures and counts show the line once. Removing the duplicate from the required set (22 lines in place of 23) needs your word.

## Batches and verdicts

Each batch tried up to three designs, one written by this session and one each by two outside models (Codex and Antigravity). Before any result, each design's expected moves were written down. A design is accepted when its aimed lines move as written, no passing line breaks, the island method follows, and the selection runs confirm it; then an independent cold review checks the decision.

<div class="tablewrap"><table>
<thead><tr><th>Batch</th><th>What was tried</th><th>Verdict</th></tr></thead>
<tbody>
<tr><td>1, timing</td><td>random-trigger events laid on, their crystal hits shifted onto the bunch comb; glass hit-time smearing; per-block time offsets</td><td><span class="state no">none</span> the overlay met its written failure and fell short on out-of-time energy; the other two broke passing lines</td></tr>
<tr><td>2, energy</td><td>per-block crystal gain map; crystal energy scale; crystal threshold 24 MeV</td><td><span class="state no">none</span> the gain map closed the crystal widths but broke the island-method guard by the letter; no design passed the guard on every row</td></tr>
<tr><td>3, energy</td><td>threshold 24 MeV with gain map and scales; glass threshold; per-event crystal gain</td><td><span class="state yes">accepted</span> threshold with gain map and scales; cold review passed; the other two missed their written moves</td></tr>
<tr><td>4, shower sharing</td><td>crystal-glass boundary; softer glass response; trigger acceptance</td><td><span class="state no">none</span> boundary short of its prediction; soft glass broke the glass π⁰ position; trigger moved the shower share the wrong way</td></tr>
<tr><td>5, background</td><td>four random-trigger events per event; glass energy curve</td><td><span class="state no">none</span> the laid-on energy was too soft and broke a crystal line above 4 GeV; the energy curve moved the glass π⁰ by 3 errors</td></tr>
<tr><td>6, pulses</td><td>a 3% pulse echo; out-of-time pulses of real triggered events; narrower glass time smearing</td><td><span class="state no">none</span> the echo reached the reconstruction; real pulses brought the glass to data but left crystals short on the selection runs (24.6% of crystal energy out of time; data about 35%); glass time widths reached data but two aimed widths landed 11-15 errors outside their written range</td></tr>
</tbody></table></div>

<a id="taught"></a>

## Lessons per change

The loop's rules changed on 8 December: a change is now tried to learn what moves what, and a change that teaches something without being kept is a result too. So the first step was a second look at all 18 changes tried in the six batches, from the tables already made on the tuning and selection runs (no new simulation, no locked run). An independent check of this review found the numbers right and asked for 15 changes to the wording; all are in. Codex and Antigravity then read it; their answers are below.

How to read the table. Each comparison row compares one quantity between data and simulation. For each change, the cells count the rows that came closer to data and the rows that went further from data, by more than three standard errors, against the simulation it was compared with (closer includes a row that moved through the data value and landed nearer). The families: the π⁰ and η peaks through the collaboration's reconstruction (40 rows); the same peaks through the island method (a second clustering, calibrated on simulation; 18 rows, shown apart because its calibration was refitted between batches); hits in single blocks (147); showers (34); and hit and shower times (253).

<div class="tablewrap"><table>
<thead><tr><th>Change (batch)</th><th>π⁰ and η peaks</th><th>Island method</th><th>Hits</th><th>Showers</th><th>Times</th><th>Passing rows</th><th>Now</th></tr></thead>
<tbody>
<tr><td>one recorded random trigger laid on (1)</td><td class="num">0 / 0</td><td class="num">2 / 0</td><td class="num">4 / 5</td><td class="num">0 / 0</td><td class="num">91 / 1</td><td class="num">187 → 205</td><td><span class="state yes">kept for a bundle</span></td></tr>
<tr><td>narrower glass time smearing (1)</td><td class="num">0 / 0</td><td class="num">0 / 0</td><td class="num">7 / 1</td><td class="num">0 / 0</td><td class="num">23 / 3</td><td class="num">187 → 193</td><td><span class="state no">withdrawn (fitted)</span></td></tr>
<tr><td>random time offset per crystal (1)</td><td class="num">0 / 0</td><td class="num">0 / 0</td><td class="num">0 / 0</td><td class="num">0 / 0</td><td class="num">7 / 10</td><td class="num">187 → 187</td><td><span class="state partly">undecided</span></td></tr>
<tr><td>crystal gain map (2)</td><td class="num">28 / 0</td><td class="num">6 / 4</td><td class="num">1 / 0</td><td class="num">0 / 1</td><td class="num">1 / 0</td><td class="num">187 → 205</td><td><span class="state yes">in the parent via batch 3</span></td></tr>
<tr><td>one energy factor per detector (2)</td><td class="num">26 / 0</td><td class="num">3 / 4</td><td class="num">1 / 0</td><td class="num">0 / 1</td><td class="num">1 / 0</td><td class="num">187 → 200</td><td><span class="state no">withdrawn</span></td></tr>
<tr><td>crystal threshold 24 MeV (2)</td><td class="num">0 / 11</td><td class="num">0 / 3</td><td class="num">24 / 6</td><td class="num">4 / 2</td><td class="num">1 / 3</td><td class="num">187 → 198</td><td><span class="state yes">in the parent via batch 3</span></td></tr>
<tr><td><strong>threshold + gain map (3, the parent)</strong></td><td class="num">28 / 0</td><td class="num">9 / 1</td><td class="num">23 / 5</td><td class="num">4 / 1</td><td class="num">2 / 2</td><td class="num">187 → 217</td><td><span class="state yes">taken</span></td></tr>
<tr><td>soft glass threshold (3)</td><td class="num">0 / 0</td><td class="num">0 / 0</td><td class="num">1 / 4</td><td class="num">0 / 0</td><td class="num">2 / 0</td><td class="num">187 → 179</td><td><span class="state no">not taken</span></td></tr>
<tr><td>one crystal gain per event (3)</td><td class="num">9 / 4</td><td class="num">4 / 2</td><td class="num">0 / 0</td><td class="num">0 / 0</td><td class="num">1 / 1</td><td class="num">187 → 187</td><td><span class="state no">rejected</span></td></tr>
<tr><td>gain at the crystal-glass edge (4)</td><td class="num">2 / 0</td><td class="num">1 / 0</td><td class="num">0 / 0</td><td class="num">0 / 0</td><td class="num">0 / 0</td><td class="num">217 → 213</td><td><span class="state no">withdrawn (fitted)</span></td></tr>
<tr><td>softer glass below 1 GeV (4)</td><td class="num">4 / 9</td><td class="num">2 / 1</td><td class="num">0 / 0</td><td class="num">0 / 0</td><td class="num">0 / 1</td><td class="num">217 → 210</td><td><span class="state no">withdrawn (fitted)</span></td></tr>
<tr><td>emulated trigger, fitted weights (4)</td><td class="num">0 / 0</td><td class="num">0 / 0</td><td class="num">0 / 0</td><td class="num">0 / 0</td><td class="num">0 / 0</td><td class="num">217 → 217</td><td><span class="state no">withdrawn (fitted)</span></td></tr>
<tr><td>3.75 random triggers laid on (5)</td><td class="num">0 / 0</td><td class="num">2 / 0</td><td class="num">0 / 16</td><td class="num">0 / 0</td><td class="num">84 / 15</td><td class="num">217 → 240</td><td><span class="state no">withdrawn</span></td></tr>
<tr><td>glass response against photon energy (5)</td><td class="num">3 / 0</td><td class="num">1 / 0</td><td class="num">0 / 0</td><td class="num">0 / 0</td><td class="num">0 / 0</td><td class="num">217 → 215</td><td><span class="state no">withdrawn (fitted)</span></td></tr>
<tr><td>dead glass channels (5)</td><td colspan="6">not run: no glass block is silent in the random triggers</td><td><span class="state no">rejected</span></td></tr>
<tr><td>out-of-time pulses of real triggered events (6)</td><td class="num">0 / 0</td><td class="num">2 / 0</td><td class="num">2 / 8</td><td class="num">0 / 0</td><td class="num">66 / 2</td><td class="num">217 → 222</td><td><span class="state partly">undecided</span></td></tr>
<tr><td>3% readout echo (6)</td><td colspan="6">stopped at its first small run: the echo hits changed the reconstruction</td><td><span class="state partly">undecided</span></td></tr>
<tr><td>glass time smearing refitted (6)</td><td class="num">0 / 0</td><td class="num">0 / 0</td><td class="num">7 / 1</td><td class="num">0 / 0</td><td class="num">22 / 0</td><td class="num">217 → 228</td><td><span class="state no">withdrawn (fitted)</span></td></tr>
</tbody></table></div>

Tuning runs; each cell is rows closer / rows further from data. Batches 1-3 are compared with the simulation as released, batches 4-6 with the batch 3 parent. "Passing rows" counts all 494 compared rows. Measured against its own control (the same single random trigger without the recorded pulses), the triggered-event pulses cost 10 passing rows on the tuning runs (passes 227 → 214), mostly soft glass hits that overshoot.

What was right. The crystal threshold and crystal gain map, now the parent: they closed the crystal block counts and the crystal η width, which they were not fitted on. One recorded random trigger laid on: it brought the soft out-of-time hits and the bunch offsets to data, and the accidental beam photons in (too many of them). The parent's two energy factors were fitted to the π⁰ peaks and still need a measured source.

What is ruled out, only for the form and size tried. One crystal gain per event of 4% (it spreads crystal pairs far beyond data; about 1% is not ruled out); glass blocks that are silent all the time (edge, noisy or intermittent channels were not tested); the glass threshold shape as the cause of the η → 3π⁰ gap.

What was withdrawn. Stand-ins: 3.75 random triggers in place of the hard out-of-time energy, and a common energy factor per detector. Six changes had their size fitted to the very comparison rows they were judged on (both glass time tables, the softer glass response, the glass response curve, the edge gain, the trigger curve); under the new rules a fitted size is not a repair, so they are withdrawn and their mechanisms stay open.

What is undecided, with the measurement that decides it.

- The hard out-of-time energy in the crystals: energy per event against time and energy, in triggered and random events of the same runs matched in beam rate, by trigger type and distance from the beam (the next step). The recorded triggered-event pulses match the glass, but only on rows they feed themselves.
- The glass time resolution: the time difference of two blocks of one shower against energy.
- The glass response against photon energy: it moved η → 3π⁰ part of the way (30% of the gap on a row it was not fitted on) and was stopped by the glass π⁰ position, which passes only because the parent's glass factor was fitted to it. Decided by the glass response photon by photon, with the glass factor refitted in the same bundle.
- The crystal-glass edge (0.6 of the 2.6 MeV mixed-pair gap): mixed-pair mass against opening angle and distance to the edge.
- The parent's energy factors: the correction the reconstruction applies per shower, data against simulation.
- The run's own trigger with the event mix of the simulated sample (both outside models: the likeliest cause of the shower-count swap); the 12% of simulated events that get no beam bunch; the readout echo.

Outside readings. Codex and Antigravity agree with the two "right" entries and with doing the diagnosis first. Both ask to repair the missing beam bunch alone before anything else, to test the run's real trigger together with the event mix, and to compare out-of-time energy at matched beam rate, not only matched run. The next step's plan takes all of this in.

What stopped them. Six of the changes not taken were stopped by a row that measured something else or that the parent had been fitted on: the share of events without a beam bunch (a separate defect), an island-method row calibrated on data on one side only, a guard defined after the tables existed, and three times the glass π⁰ position. Three were stopped by a real change of a photon's time or shower. Nine had a condition of their own written failure list fire; three fell short of their written size; ten carried a size fitted to a comparison row.

A correction found while writing it: the three-batch review's count of moved rows compared batches 1-3 with a parent whose island-method rows were recalibrated later, so those counts include moves that are not the changes' own.

<a id="diagnosis"></a>

## Diagnosis: energy corrections of the two reconstructions

Before any new change to the simulation, the new rules ask for measurements that separate causes. The first two are in, from the 68 tuning runs (78 million real events) and the 225 simulated tuning tasks of the current simulation.

**The energy correction.** The collaboration's reconstruction does not report a shower's energy as the plain sum of its blocks: it multiplies the sum by a correction that depends on energy, read from the calibration database. The simulation and the data read different entries of that database. The figure compares, shower by shower, the correction actually applied in data with the one applied in simulation. If both sides applied the same correction, every point would sit on the dashed line.

![Ratio of the energy correction applied in data to that applied in simulation, against shower energy, for crystals and lead glass](../../../assets/simulation-against-data/DIAG1-1-applied-correction.png)

<p class="figcap">What: for every in-time shower, corrected energy over the sum of its block energies; the median per energy bin in data divided by the same in simulation. Left the crystal insert, right the lead-glass wall (interior blocks; the edges give the same numbers). How to read: +2.4% means the data's reconstruction raises a shower 2.4% more than the simulation's does. Limits: the error bar is the histogram bin (0.25%); tuning runs only.</p>

The data's reconstruction raises crystal showers 1 to 3% more than the simulation's, more at higher energy, and glass showers 6 to 9% more, most at 2-3 GeV. The calibration tables read directly give the same curves above 0.8 GeV. The current simulation's two fitted energy factors (crystals ×1.0525, glass ×0.987) are constants standing in for this difference and for any difference of the raw response, and a constant cannot follow its energy dependence. The next figure uses the simulation's known true photon energies to tell which side's table matches its own detector.

This also bears on All-AI's finding that real η masses come out 5% low with energies taken from summed blocks: a method trained on simulated block sums meets real block sums that the data's own reconstruction raises 1-9% more, with the same rise over 0.5-3 GeV.

**The events without a beam bunch.** In 12% of simulated events the reconstruction assigns no beam bunch (0.3% in data), and their hits then look far out of time. The cause is now shown: in those events the recoil proton is too soft to make a track (98% below 0.4 GeV), and the fallback vote by neutral showers counts only the lead glass and the barrel calorimeter, never the crystal insert, and needs two showers; every one of these events has fewer than two glass showers. The reconstruction then keeps the raw accelerator clock time, usually more than 50 ns away. Real data almost never meet this case because the data's events were selected with a proton track.

<div class="tablewrap"><table>
<thead><tr><th>Simulated events</th><th>no reconstructed track</th><th>fewer than two glass showers</th><th>thrown proton below 0.4 GeV</th><th>bunch more than 50 ns off</th></tr></thead>
<tbody>
<tr><td>without a bunch vote (12.0%)</td><td class="num">85%</td><td class="num">100%</td><td class="num">98%</td><td class="num">90%</td></tr>
<tr><td>with a vote</td><td class="num">2%</td><td class="num">66%</td><td class="num">25%</td><td class="num">0%</td></tr>
</tbody></table></div>

The first change to try is therefore not to the detector: the simulated events should be selected the way the data's events were (with a proton).

**Where the simulation's two energy factors come from.** The simulation knows each photon's true energy, so its measured energy can be compared with the truth directly. With the two factors applied, the simulation's corrected energy equals the true energy to within 0.3% over 1-4 GeV, where most π⁰ photons are. The factors that would make it exactly equal there are 1.050 for crystals and 0.987 for glass, against the fitted 1.0525 and 0.9871. So the two factors, first found by matching the π⁰ peak to data, are the simulation's own calibration to its true energies: a source outside the comparison table. What a constant cannot fix is visible too: the simulated crystal energy still rises 3% from 1 to 8 GeV.

![Simulated measured energy over true energy against true energy, crystals and glass, before and after the reconstruction's correction](../../../assets/simulation-against-data/DIAG1-2-simulation-truth.png)

<p class="figcap">What: for each simulated photon matched to a reconstructed shower, the measured energy divided by its true energy; blue after the reconstruction's correction, orange the plain sum of block energies. Grey band: 1-4 GeV, where most π⁰ photons are. How to read: on the dotted line the energy is right. Limits: the current simulation with its two factors; median per bin; error bar the histogram bin.</p>

Put together with the first figure: the data's reconstruction raises real showers 1-3% (crystals) and 6-9% (glass) more than the simulation's, and the simulation's corrected energies are right. If the data's are right too, real glass blocks give 6-9% less raw signal per GeV than simulated glass, depending on energy. That is a property of the detector or of the data's calibration, and the next diagnosis step has to tell which.

**Why the shower counts are swapped between crystals and glass.** Selecting the simulated events with a proton, as the data were, does not remove the swap (crystals 1.69 against 1.04 showers per event, glass 1.19 against 1.62). The angles show why: simulated photons fly more forward than real ones, so more of them land in the crystal insert, which covers only the inner 4.3°. The simulated protons go out at larger angles (median 70° against 54°). Both point to the mix of events: the simulation has three clean reactions with little momentum transfer, while the data's sample keeps every reaction with a proton and calorimeter energy.

![Polar angle distribution of photons in data and simulation](../../../assets/simulation-against-data/DIAG1-3-photon-angle.png)

<p class="figcap">What: polar angle of in-time photons above 0.5 GeV in events with a proton candidate; data (blue, 68 tuning runs) and simulation (orange dashed, 225 tasks), each normalised to one. The dotted line is the edge of the crystal insert. Limits: the data sample is not restricted to one reaction; the comparison in clean events of one reaction is the next step.</p>

So the shower-count rows compare different mixes of events, not different detectors; they cannot judge a detector change until both sides use events of one reaction.

That check is now done. In clean γp → π⁰p events, selected the same way on both sides (554 000 real, 101 000 simulated), the kinematics agree: photon angle median 3.35° against 3.45°, proton angle 71° against 73°, the same momentum transfer. So the simulated reaction is right, and the swap in all events comes from the data sample's mix of reactions. What remains in the clean sample is smaller and belongs to the detector: the simulation has more pairs with one photon in each detector (32% against 24%) and more extra crystal showers (0.25 against 0.17 per event), the data more pairs in the glass (19% against 14%).

**Where the late energy comes from.** In real events about a third of the crystal energy arrives more than 10 ns away from the event, and the simulation has almost none. The plain explanation would be accidental beam particles from other beam bunches. Random triggers, which record the detector at random moments in the same runs, measure exactly that background. Both samples see the same beam rate (63 tagged beam photons per event).

![Late energy per event in triggered and random events, and its time structure in triggered events](../../../assets/simulation-against-data/DIAG1-4-late-energy.png)

<p class="figcap">What: left, energy per event outside the event's 20 ns window, all hits and hits above 1 GeV, triggered events (68 tuning runs, 2.7 million events) against random triggers of the same runs (115 000); right, the time structure of the triggered events' energy in hits above 0.3 GeV. How to read: the bold factors under the bars are triggered over random. Limits: random triggers have no event, so their time reference is arbitrary and only their totals are compared.</p>

Triggered events carry 2.9 times (crystals) and 1.9 times (glass) the hard late energy of random triggers at the same beam rate, and the amount does not grow with the rate. Plain accidental background supplies only a third to a half. The rest comes with the trigger: most likely a hard shower from another bunch that helped the calorimeter trigger fire, which fits the narrow excess at +30 to +50 ns. Late activity of the event itself or the electronics is not yet ruled out; the trigger type of each event and a pulse-by-pulse check are needed to separate them. For the simulation this means one random trigger laid on brings the right third, and the other two thirds must come from recorded triggered events, sized per event.

**The glass response photon by photon.** Using the clean two-photon events again, every combination of the two photons' detectors and energies gives the product of their two responses (data over simulation); solving all 34 combinations together gives each photon's response separately. The π⁰ peak of each combination is now fitted (a Gaussian on a straight-line background), in data and simulation apart, in place of the mean mass in a fixed window used first.

![Per-photon energy response, data over simulation, against photon energy for lead glass and crystals](../../../assets/simulation-against-data/DIAG1-5-photon-response.png)

<p class="figcap">What: the energy response of one photon in real data divided by the same in simulation, per detector and energy bin, from fitted π⁰ peaks in clean γp → π⁰p events (68 tuning runs against 225 simulated tasks). How to read: 1.046 means a real glass photon of 0.3-0.5 GeV gives 4.6% more measured energy, relative to its true energy, than a simulated one. Horizontal bars: the energy bin. Error bars: statistical, scaled up by 2.3 because the fit of all combinations is not perfect (χ² 92 for 17 degrees of freedom). The crystal value at 4-8 GeV is set by events with both crystal photons at 4-8 GeV, where data and simulation peak at the same mass.</p>

Real glass photons respond 6% more than simulated ones at 0.2 GeV, 3% more just below 1 GeV, the same at 1-4 GeV and 2.4% less at 4-8 GeV. Crystals show a 1-1.4% dip at 0.8-3 GeV. That shape makes masses built from soft glass photons (η → 3π⁰, mixed pairs) come out about 2% low in simulation while the ordinary glass π⁰ passes. Other fit windows (0.095-0.175 or 0.07-0.20 GeV) and a curved background change no value above 0.5 GeV by more than 0.002. The shape is reproduced with fitted peaks, but the model of one response per detector and energy is incomplete: most of the remaining misfit sits in pairs that include a 4-8 GeV photon and in pairs with one photon in each detector, so the response of a hard photon depends on its partner (opening angle or shower overlap, or a response that changes inside the wide 4-8 GeV bin). Until that is understood the curve is not used as the source of a simulation change. A first check rules out two easy explanations: splitting the 4-8 GeV bin in two shows the glass response falling further (0.983 at 4-6 GeV, 0.968 at 6-8 GeV) but leaves the misfit as large, and the opening angle cannot be tested this way because in a π⁰ pair it is fixed by the two energies. The values per bin also move by up to 1.1% when the bins change, so they carry about 1% uncertainty from the method itself. Two further checks each explain part of it. By position: glass photons one to three blocks out from the crystal insert respond 1.5-2.8% more, relative to simulation, than glass photons right at the insert or further out (at 1-4 GeV). By time: the runs after the crystal gains changed respond 1-3% lower than the earlier runs below 2 GeV, in both detectors, against the same simulation. A difference between run periods cannot come from the simulation, so part of the curve belongs to the data's calibration over time. Neither part alone accounts for the whole misfit. Nor does it say which side is off: the simulated glass light response, or the data's own energy correction, which the first figure of this section showed raises glass showers 6-9% more than the simulation's.

**Next: which comparison rows matter for a photon.** The new rules rank the comparison rows in three tiers before the next round: rows that decide a photon's measured energy, position, time or identification (tier 1, they gate a change), rows that test one mechanism (tier 2), and rows that depend on the event mix (tier 3, never blocking). Two measurements decide the ranking and are now running on the farm. First, the six stored networks are run on all 16 earlier simulation variants, to see which changes move their π⁰ and η peaks. Second, single photons are fired into the calorimeter with each known defect switched on alone, with and without one random-trigger event laid on, to see which defects change a photon. The rule that turns these numbers into tiers was written and fingerprinted before any of them existed.

The third measurement, a plain classifier that tries to tell real showers from simulated ones, is in. It tells them apart almost perfectly, and only through the two differences already known: the out-of-time energy real showers sit in, and the larger energy correction the data's reconstruction applies. Taking those two away, in clean γp → π⁰p events the shape of a shower (how many blocks, how much in the largest, how wide) does not tell data from simulation; its timing does (the shower's time against the beam bunch, and the spread of its hits' times). So the shower shapes the networks read are simulated well, and the timing is not. Laying one random-trigger event on the simulation does not change that.

The second measurement fired single photons of known energy into the simulated calorimeter, about 14 600 per setting, with each known defect switched on alone, and with one random-trigger event laid on. Because the simulation knows every photon's true energy, position and time, it shows directly what each defect does to a photon. A change counts when it is larger than a stated threshold (0.3% in energy, 5% in a width, 1 mm, 0.2 ns, one point of found or split share) and three times its uncertainty.

<div class="tablewrap"><table><thead><tr><th>defect switched on</th><th>compared with</th><th>what it changes for one photon (cells changed)</th><th>largest change</th></tr></thead><tbody>
<tr><td>accepted parent (threshold 24 MeV, gain map, two scales)</td><td>parent</td><td>energy median (12), raw block sum (12), energy width (5), found share (1), split share (1)</td><td>energy width +61.9% (crystals, 4.0-10.0 GeV)</td></tr>
<tr><td>crystal and glass scales</td><td>parent</td><td>energy median (12), raw block sum (12), found share (1), energy width (1)</td><td>energy median +7.7% (crystals, 0.1-0.3 GeV)</td></tr>
<tr><td>the scales at half size</td><td>parent</td><td>energy median (12), raw block sum (12), found share (1)</td><td>energy median +4.1% (crystals, 0.1-0.3 GeV)</td></tr>
<tr><td>crystal threshold 24 MeV</td><td>parent</td><td>raw block sum (6), found share (3), energy median (5), energy width (1), split share (1)</td><td>energy width +8.4% (crystals, 0.5-1.0 GeV)</td></tr>
<tr><td>crystal gain spread</td><td>parent</td><td>energy median (12), raw block sum (12), found share (2), energy width (5)</td><td>energy width +61.3% (crystals, 4.0-10.0 GeV)</td></tr>
<tr><td>glass time resolution</td><td>parent</td><td>time width (6)</td><td>time width -55.2% (glass, 4.0-10.0 GeV)</td></tr>
<tr><td>readout echo</td><td>accepted parent</td><td>raw block sum (3), energy width (1), split share (1)</td><td>raw block sum -48.0% (crystals, 4.0-10.0 GeV)</td></tr>
<tr><td>boundary gain</td><td>accepted parent</td><td>energy median (7), raw block sum (6), energy width (2)</td><td>energy width -9.3% (crystals, 2.0-4.0 GeV)</td></tr>
<tr><td>glass energy curve</td><td>accepted parent</td><td>energy median (6), raw block sum (6)</td><td>raw block sum +1.8% (glass, 0.3-0.5 GeV)</td></tr>
<tr><td>one random trigger laid on</td><td>parent</td><td>energy width (1), position 68% (1), found share (1), split share (6)</td><td>split share +6.9 points (crystals, 0.3-0.5 GeV)</td></tr>
<tr><td>3.75 random triggers</td><td>parent + one trigger</td><td>energy median (1), raw block sum (4), position 68% (1), found share (1), split share (6), energy width (1)</td><td>split share +12.3 points (crystals, 1.0-2.0 GeV)</td></tr>
<tr><td>out-of-time pulse library</td><td>parent + one trigger</td><td>none at its single point: unresolved (not shown insensitive)</td><td>-</td></tr>
</tbody></table></div>

Every defect except one changes something a photon carries. The energy defects (the two scales, the crystal gain spread, the threshold) move the measured energy in every energy bin, and the gain spread widens hard crystal photons by 61%. The glass time resolution narrows glass photon times by 35-55% and changes nothing else. Random-trigger events split photons more often (7-12 points more). The out-of-time pulse library changes nothing at its one setting; under the rules that leaves its rows unresolved, not harmless. The readout echo's large drop of the block sum of hard crystal photons (48%) turned out to be an artifact of how the event record keeps one pulse per block: the corrected photon energy is unchanged (1.021 against 1.022 of the true energy); what the echo really does is split photons more often and widen hard crystal energies by 10%. Photons for this scan were run on 12 of 20 tasks: the other 8 had random-trigger events from runs this phase may not read, a mistake of mine found before any number was formed, and left out.

## Released simulation in detail

The figures below show the starting point, before any change: where the gaps were and why the loop chose its first designs.

### π⁰ peak positions

The π⁰ decays to two photons. Their combined mass shows how well the calorimeter measures energy. Below are the exclusive π⁰ events used in the physics analyses (one proton, beam photons of at least 8 GeV), split by where the two photons land. Each panel shows its own fit; compare the numbers across a row.

![Six panels of two-photon mass spectra: data and simulation for crystals, lead glass and one photon in each](../../../assets/simulation-against-data/pi0-peaks.png)

<p class="figcap">Two-photon mass of exclusive π⁰ candidates, left real data (68 runs), right simulation (the tuning part of 300 000 generated π⁰), with a Gaussian plus a straight line fitted. Errors are statistical; the data errors are below 0.01 MeV. The dotted line is the π⁰ mass, 135.0 MeV. Not shown: per-run variation (0.3% in data).</p>

Crystals: 137.06 against 131.11 MeV (+4.5%), width 3.86 against 2.44 MeV. Lead glass: 133.15 against 134.91 MeV (−1.3%), width 7.75 against 7.68 MeV.

### Per decay

Three reference decays are compared: π⁰ → γγ, η → γγ and η → 3π⁰ (six photons). Each bar is the relative difference of data from simulation. The grey band is the tolerance.

![Bars of peak position and peak width differences for seven decay and photon-location combinations](../../../assets/simulation-against-data/decay-summary.png)

<p class="figcap">Peak position (top) and width (bottom), data over simulation minus one, in percent, with errors from resampling runs. Dark blue: both photons in the crystals; light blue: one in each; grey: lead glass, or all photons for η → 3π⁰. Grey bands: tolerances ±0.5% (position) and ±5% (width).</p>

Every decay with photons in the crystals comes out 2-4.5% too light and 20-70% too narrow in simulation; the lead glass alone is 1.1-1.3% too heavy with matching widths.

### Single scale factor check

If the simulated crystals were simply miscalibrated by one factor, the gap would be the same at every photon energy. Splitting the π⁰ by the energy of its softer photon tests that.

![Two panels: relative peak difference against photon energy for crystals and lead glass](../../../assets/simulation-against-data/pi0-position-vs-energy.png)

<p class="figcap">π⁰ peak, data over simulation minus one, against the energy of the softer photon (bins 0.5-1, 1-2, 2-4 and above 4 GeV), crystals (top) and lead glass (bottom). Errors from resampling runs; the crystal errors are smaller than the markers. Grey band: tolerance ±1%.</p>

The crystal gap grows from +4.1% to +4.8% with energy, so a fix needs an energy-dependent response as well as a scale. The lead glass sits at −1.2% to −2.6%.

### Timing and other beam bunches

The beam arrives in bunches 4 ns apart. The readout records far longer than one bunch, so a real event also holds energy from other bunches. Today's simulation has one bunch. Its hit times come from a time-response table fitted to data at the earlier calibration.

![Hit-time widths against hit energy for crystals and glass, and bars of the out-of-time energy share](../../../assets/simulation-against-data/timing.png)

<p class="figcap">Top two panels: width of the in-time peak of hit times against hit energy (bins 0-30 MeV, 30-100 MeV, 0.1-0.3, 0.3-1, above 1 GeV), data and simulation. Bottom: share of all hit energy more than 10 ns from the event's beam bunch. Data: 68 runs. The simulation's 6% in the crystals comes mostly from events where the reconstruction picked a wrong bunch: 12.0% of simulated events have no bunch vote, against 0.3% in data.</p>

Data carry 34.7% (crystals) and 25.3% (glass) of hit energy from other bunches, the simulation 6.1% and 1.3%. Above 30 MeV the simulated hit times are now wider than the data's: up to 0.92 against 0.48 ns in the glass.

Two more timing facts from the table: in data, 60% of crystal hits above 1 GeV and 64% of glass hits at 0.3-1 GeV share their block with a second hit in the same readout; the simulation never has this. Tagged beam photons within 2 ns of the bunch: 1.55 per event in data, 0.85 in simulation.

## Missing items and test order

The accepted change fixed the crystal energy response. The gaps that remain are not detector constants: no setting tried in six batches moved them. Two outside models (Codex and Antigravity) read the numbers of all six batches and agree on what to test first.

- **Energy from other bunches.** Real events hold 35% of crystal energy out of time; the simulation holds none on events with a bunch. Real triggered events' own late pulses give the right amount in the glass and too little at high energy in the crystals (0.186 against 0.299 above 1 GeV). Both models suspect the trigger favours extra beam interactions. The first test needs only existing data: hit time against energy in triggered and random events from the same runs.
- **Open: late pulses already include the random background.** Recorded triggered events contain the random accidentals too, so their late pulses cannot be added on top of a random-trigger overlay without counting the accidentals twice. A next step adds only what they hold beyond one random trigger.
- **Open: the crystal/glass shower swap is a redistribution.** Simulated events have 1.55 showers in the crystals and 1.08 in the glass; real events 1.04 and 1.62. The totals agree (2.63 against 2.66), so showers are moved from glass to crystals, not lost. Both models rank the event mix first: the simulated sample may send its photons at smaller angles than real triggered events do. That is checked by reweighting the sample's kinematics before any detector tuning.
- **Glass showers too wide and soft.** Possibly the simulation counts deposited energy from soft electrons that make little light in lead glass, or the clustering of small blocks differs.
- **Pairs across the boundary and η → 3π⁰, about 2% low.** The best glass design closed half of the η → 3π⁰ gap and broke the glass π⁰. The all-glass η → 3π⁰ separates a glass non-linearity (it would also be low) from geometry or shower depth (it would not).

## Readiness for simulation pull requests

A change goes upstream only after the loop has accepted it: it moved the lines it aimed at as predicted, broke none, held on the selection runs, passed a cold review and holds on the locked runs. The batch 3 change now has all five. Anything sent upstream also needs your word: the program files nothing by itself.

<div class="tablewrap"><table>
<thead><tr><th>Candidate change to the simulation</th><th>What it fixes</th><th>Evidence now</th><th>State</th></tr></thead>
<tbody>
<tr><td>Crystal readout threshold 24 MeV in the detector-response program (the program's local patch; it is commented out upstream)</td><td>small hits, block counts</td><td>threshold edge in data at 24.4 MeV; part of the accepted change, holds on the locked runs</td><td><span class="state yes">ready</span></td></tr>
<tr><td>Per-block crystal gain spread and crystal and glass energy scales</td><td>π⁰ and η peaks in the crystals: positions 4.5% off → within 0.1%, widths 58% off → within tolerance</td><td>part of the accepted change, holds on the locked runs; these are calibration-type corrections and may belong in the calibration database for simulation rather than in code</td><td><span class="state yes">ready</span> where it lives is your call</td></tr>
<tr><td>Crystal energy smearing in the detector-response program</td><td>simulated crystal peaks too narrow</td><td>code reading: with the code's default constants, crystal blocks below about 0.21 GeV get no smearing; the database values decide whether this applies</td><td><span class="state partly">to check</span> waiting for your A or B</td></tr>
<tr><td>Beam background from other bunches (recorded events laid on)</td><td>out-of-time energy, two pulses per block</td><td>three designs in batches 1, 5 and 6; real triggered pulses bring the glass to data, crystals stay short</td><td><span class="state no">not accepted</span></td></tr>
<tr><td>Glass hit-time resolution refitted</td><td>glass hit, shower and photon time widths</td><td>widths reach data (batch 6) but two aimed widths missed their written ranges</td><td><span class="state partly">candidate</span> for a new round</td></tr>
</tbody></table></div>

## Method

1. The 113 runs outside the blind list were split, by whole run inside each gain period, into a tuning part (68), a selection part (25) and a locked part (20). Designs were tuned on the first, chosen on the second; the third was read once, at the end.
2. 750 000 exclusive events (π⁰, η → γγ, η → 3π⁰) were simulated with today's settings, and the Geant4 output was kept so that later variants only redo the detector response and reconstruction.
3. Both sides went through the same reconstruction. A histogram script on the farm filled hit, timing and shower histograms and photon-pair tables; real event files stayed on the farm.
4. A comparison script computed each line, its error by resampling whole runs, and the verdict against its tolerance. The decay lines used the exclusive selection of the earlier analysis with beam photons of at least 8 GeV on both sides.

Established practice: the selection, the fits, the reconstruction. New here: the comparison table, its verdict rule and the run split.

## Limits and open items

- Tolerances were frozen on 7 December 2026 at 03:25 UTC, before batch 3 was read. Some tolerances in force are run-to-run spreads that turned out to be counting statistics (11 of the 19 marked rows) and some real changes between runs (8); this is open with the user.
- The locked runs are 20 runs: 29 of their required rows have too few photons to fill. The tuning and selection runs give the same order, so the conclusion does not rest on the locked runs alone.
- The neural networks were not read on the locked runs; their check on the accepted change used the tuning runs (their gain over the reference is about 9% larger on simulation than on data).
- Two required lines are not judged: showers removed by the reconstruction's time cut (the event records do not hold them) and the per-block π⁰ mass spread (not yet measured on the simulation variants).
- The island method's absolute ratios are not like for like: its energy curve is applied on data only. As a guard it is read as a change from one variant to the next.
- The simulation is exclusive production only: no hadronic background, so signal-over-background lines cannot be filled.
- The per-block gain map of the accepted change is measured on the same tuning runs it is judged on; the selection runs are the check.

## For experts

<details><summary>Samples and selections</summary>
<p>Data: 68 tuning runs of the 2025-01 run (early period 51, late 17), the collaboration's reconstruction at calibration time 2026-11-30 on the repaired database copy, August crystal gains for the late runs, track veto and shower time window as in the earlier real-data phase. Decay lines: one proton, exclusive, in-time entries, beam ≥ 8 GeV. Simulation: exclusive γp → meson p, beam 8.0-11.6 GeV, crystal threshold 20 MeV (soft edge 5.5 MeV), fitted hit-time tables, tasks 0-2 of every 5 (tuning part).</p>
</details>

<details><summary>Decay lines in numbers</summary>
<div class="tablewrap"><table><thead><tr><th>Decay, photons</th><th>Position data / sim − 1</th><th>Width data / sim − 1</th></tr></thead><tbody>
<tr><td>π⁰, crystals</td><td class="num">+4.54% ± 0.06</td><td class="num">+58.5% ± 1.4</td></tr>
<tr><td>π⁰, lead glass</td><td class="num">−1.31% ± 0.09</td><td class="num">+0.9% ± 1.6</td></tr>
<tr><td>π⁰, one in each</td><td class="num">+3.43% ± 0.07</td><td class="num">+24.1% ± 1.6</td></tr>
<tr><td>η → γγ, crystals</td><td class="num">+3.53% ± 0.08</td><td class="num">+70.5% ± 5.3</td></tr>
<tr><td>η → γγ, lead glass</td><td class="num">−1.13% ± 0.09</td><td class="num">−7.5% ± 2.0</td></tr>
<tr><td>η → γγ, one in each</td><td class="num">+2.05% ± 0.04</td><td class="num">+19.9% ± 1.0</td></tr>
<tr><td>η → 3π⁰</td><td class="num">+3.94% ± 0.07</td><td class="num">+8.2% ± 1.9</td></tr>
</tbody></table></div>
<p class="small">The crystal π⁰ gap is +4.6% in the early runs and +4.4% in the late runs. The run-to-run spread of the π⁰ position is 0.31% and 0.34%.</p>
</details>

## Glossary

<ul class="small">
<li><strong>π⁰, η:</strong> light neutral mesons; their two-photon mass peaks are the standard check of a calorimeter's energy scale.</li>
<li><strong>Crystals, lead glass:</strong> the two parts of the forward calorimeter: 1596 lead-tungstate crystals in the centre and the lead-glass blocks around them.</li>
<li><strong>Beam bunch:</strong> the electron beam, and so the photon beam, arrives in bunches 4 ns apart; each event is assigned one.</li>
<li><strong>Detector response:</strong> the simulation step that turns deposited energy into hits, with smearing, thresholds and timing.</li>
<li><strong>Random-trigger events:</strong> real events recorded at random times; they hold beam background and noise without a physics event.</li>
<li><strong>Locked runs:</strong> 20 real-data runs set aside before tuning and read once at the end, to show the accepted change does not only fit the runs it was tuned on.</li>
<li><strong>Required line:</strong> one of the 22 lines that must all pass before the tuning is complete.</li>
<li><strong>Cold review:</strong> a check of a decision by a reviewer with no part in it, reading only the written records.</li>
<li><strong>Island method:</strong> a second shower reconstruction, used as a guard: a change must move it the same way as the reference reconstruction.</li>
<li><strong>Tolerance:</strong> the largest data-simulation difference a line accepts, written before the line is read.</li>
</ul>

</div>
