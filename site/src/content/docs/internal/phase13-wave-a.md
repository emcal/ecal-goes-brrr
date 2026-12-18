---
title: "Fine-tuning on real Compton photons, wave A"
description: "Real data and simulation: five forward-calorimeter shower networks fine-tuned with a loss term from real Compton photons, first round (wave A), compared with their parents, ILRECO and the existing reconstruction."
tableOfContents:
  maxHeadingLevel: 3
---


*The program's report of 12 December 2026, carried here as it stood. Its full title: Forward calorimeter shower networks fine-tuned on real Compton photons: Phase 13, first round (wave A). Decision records and file paths are kept in the part for experts only.*

*Note, 18 December:* the plan for wave B below was superseded later on 12 December: wave B was stopped, and it waits until the user has validated the calibration; it restarts only on the user's word. The calibration it is to use is being rebuilt on the live database since 17 December.

Report of 2026-12-12. Real data of the 2025-01 run period (13 comparison runs) and simulation. Every number below carries its source; the full list of files, jobs and scripts is in "For experts".

## The answer

**Asked.** Five shower networks of the forward calorimeter, trained on simulation, were fine-tuned with a small extra loss term from real photons of Compton scattering (γp → γp), whose energy is known from the beam and the recoil proton. Does this make any network measure real photons better, without spoiling what it does on simulation?

**Found.**
- **No network got better than ILRECO.** In the crystals the narrowest Compton peak after wave A belongs to the stitched network at 2.035%, level with ILRECO at 2.034% (relative width, range tables). Its own change is -0.005 ± 0.003 points, which is noise level.
- **The peeling networks narrowed the most.** The peeling network went from 2.273% to 2.189% (-0.084 ± 0.006 points) and the peeling network with touching labels from 2.243% to 2.184% (-0.058 ± 0.006). Both still sit 0.15 points above ILRECO.
- **The other two moved little.** The one-detector network changed by -0.023 ± 0.004 points and the picture network by -0.013 ± 0.004.
- **How the errors were made.** Errors are paired run-bootstrap standard deviations (sd) over the 11 early comparison runs.
- **The narrowing is not the simulation tuning; most likely it is the real-data term.** On the same 11 runs the Phase 10 mixed-tuned copies, which never saw real data, do not narrow the crystal peak (peeling network +0.017 ± 0.005 points, wider). Wave A minus the mixed-tuned copy is -0.101 ± 0.008 (peeling), -0.051 ± 0.005 (peeling, touching labels), -0.017 ± 0.003 (one-detector). What wave A adds on top of that step is the real term plus the pure simulation files; the pure-file part alone was not scored on data, so "real term" stays likely, not shown.
- **What it repairs.** The peeling network over-read photons near crystal borders on real data (median 1.0226 at u 0.85-0.95, against 0.998 at the centre). Wave A lowers them (1.0195), narrows the border peak (2.51 -> 2.35% at u 0.85-0.95, 3.20 -> 2.81% at the border), halves the photons that end up as two showers (2.4 -> 1.3 per 100 at the border) and leaves the centre unchanged. The summed energy of all showers within 8 cm narrows as much as the matched shower (2.254 -> 2.177%), so no energy was moved into extra showers. On simulation this border defect is three times smaller (+0.7% against +2.3% on data), which is why the simulation plots could not show the repair.
- **Elsewhere nothing improved.**
  - No gain in the lead glass or in the crystal-glass transition band.
  - The π⁰ and η peaks move by under 0.06% in position.
  - On simulation the peeling networks lose 0.39-0.42 points of energy resolution at 4-12 GeV. That loss comes with the simulation tuning.

**Not known yet.**
- Whether the pure simulation files of wave A's tuning contribute; wave B's arm without the real term answers it. One seed only.
- Late runs: there are two, quoted as point values without errors.

## The idea of wave A

**The detector.** The forward calorimeter of GlueX measures photons with two kinds of blocks: lead-tungstate crystals (2 × 2 cm) in the middle and lead-glass blocks (4 × 4 cm) around them. A photon makes a shower that spreads over several blocks. A reconstruction turns the block energies into photon energies and positions. Five neural networks of this program do that job. Each was trained on simulation, where the true photon is known. Simulation never copies the detector exactly, so a network can learn shower shapes that real showers do not have.

**The label.** Real data rarely tell you the true photon energy, with one clean exception: Compton scattering, γp → γp, a beam photon bouncing off a proton. The tagger measures the beam photon's energy and the tracker measures the recoil proton. Energy conservation then predicts the scattered photon's energy, E_miss = E_beam + m_p - E_p, to 0.1-0.2%. Its direction comes from the same kinematics. These photons are labelled real showers.

**The test.** Wave A adds a small term to each network's training loss. The term compares the network's photon with this label on real Compton showers. Simulation still makes up 80% of the training events. If the networks pick up something about real shower shapes, the Compton peak (measured over predicted energy) should get narrower on runs the networks never saw, while the simulation scores stay put.

<div class="diagram">
<svg viewBox="0 0 900 300" role="img" aria-label="Wave A: the real term and the simulation loss make the fine-tuning loss" xmlns="http://www.w3.org/2000/svg">
<defs><marker id="p13a-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="fillacc"/></marker></defs>
<g class="lbl">
<rect class="box" x="10" y="10" width="200" height="44" rx="6"/><text x="110" y="37" text-anchor="middle">tagged beam photon E_beam</text>
<rect class="box" x="10" y="70" width="200" height="44" rx="6"/><text x="110" y="97" text-anchor="middle">recoil proton E_p, track</text>
<rect class="box" x="250" y="40" width="240" height="44" rx="6"/><text x="370" y="60" text-anchor="middle">kinematic label:</text><text x="370" y="76" text-anchor="middle">E_miss and direction</text>
<rect class="box" x="10" y="140" width="200" height="54" rx="6"/><text x="110" y="162" text-anchor="middle">real calorimeter hits</text><text x="110" y="180" text-anchor="middle">of the Compton photon</text>
<rect class="boxnet" x="250" y="140" width="240" height="54" rx="6"/><text x="370" y="162" text-anchor="middle">network + its frozen</text><text x="370" y="180" text-anchor="middle">shower head</text>
<rect class="box" x="250" y="220" width="240" height="44" rx="6"/><text x="370" y="247" text-anchor="middle">photon energy and position</text>
<rect class="boxrule" x="530" y="110" width="200" height="70" rx="6"/><text x="630" y="132" text-anchor="middle">real term: chi2 of</text><text x="630" y="150" text-anchor="middle">ln E/E_miss and position,</text><text x="630" y="168" text-anchor="middle">capped at 25</text>
<rect class="box" x="530" y="230" width="200" height="54" rx="6"/><text x="630" y="252" text-anchor="middle">simulation events, 80%:</text><text x="630" y="270" text-anchor="middle">network's own loss</text>
<rect class="boxnet" x="770" y="175" width="120" height="54" rx="6"/><text x="830" y="197" text-anchor="middle">fine-tuning</text><text x="830" y="215" text-anchor="middle">loss</text>
</g>
<g class="strokeacc" fill="none" stroke-width="1.6" marker-end="url(#p13a-ar)">
<path d="M210,32 L250,55"/><path d="M210,92 L250,70"/><path d="M210,167 L250,167"/><path d="M370,194 L370,220"/>
<path d="M490,242 L530,160"/><path d="M490,62 L530,125"/><path d="M730,145 L770,195"/><path d="M730,257 L770,212"/>
</g>
</svg>
</div>

| network | what it does | starting copy in wave A |
|---|---|---|
| stitched network | one network per detector, stitched at the crystal-glass border | mixed-tuned copy |
| one-detector network | one network over both detectors | original copy |
| picture network | the detector read as an image | mixed-tuned copy |
| peeling network | takes photons out one by one, brightest first | original copy |
| peeling network with touching labels | the same, trained with labels that mark touching showers | original copy |

The two starting copies:
- **Mixed-tuned copy (`mt`).** The Phase 10 copy fine-tuned on simulated events with a real random-trigger event laid on top.
- **Original copy (`start`).** The copy before that tuning.



## Results

### 1. Does the real Compton peak get narrower in the crystals, and does any network pass ILRECO?

**The measurement.** Every method sees the same Compton events of the 11 early comparison runs (runs 132195-132464). For each photon the measured energy is divided by E_miss. The relative width is half the 16-84% spread of that ratio over its median, in percent. Smaller is better. "Points" are percentage points of that width.

**Block corrections.** All methods get block-by-block energy corrections in two versions:
- one table for all early runs: the stamped reading, and the table wave A trained with;
- tables per run range: three ranges inside the early runs, the calibration in use.

**Reading the figure.** P13A-1 compares each network before (grey, the parent) and after wave A (black). A narrower peak shows as black above grey at the top and below it on the flanks.

![P13A-1](../../../assets/phase13-wave-a/P13A-1-compton-crystals.png)

*P13A-1.*
- **What is plotted.** Real data, 11 early runs summed; Compton photons in the crystals, range tables; 26 836-26 906 effective events per network.
- **How to read it.** Events are weighted +1 for in-time beam photons and -1/6 for out-of-time ones (accidental subtraction). "Effective" is the equivalent unweighted count. The lower strip shows wave A minus parent in % of the parent's peak bin, with ±1 sd from resampling runs.
- **Limits.** The legend still says "fine-tuned on real Compton showers", and the last caption line still lists all five families as changing beyond 2 sd. Read wave A as "real term plus Phase 10 simulation tuning". The stitched change (2 sd) is at noise level (cold review, finding 1).

**Reading.** The peeling network narrows the most: -0.084 ± 0.006 points (2.273% → 2.189%). The change sits on the high side: entries at 1.03-1.05 move toward the peak.

P13A-2 puts the best methods side by side against the predicted photon energy. Today's reconstruction is one of the rows.

![P13A-2](../../../assets/phase13-wave-a/P13A-2-methods-vs-emiss.png)

*P13A-2.*
- **What is plotted.** Real data, 11 early runs, the same events for every method, range tables. Top: relative width. Bottom: scale (median measured/predicted energy) in bins of E_miss.
- **How to read it.** Error bars are statistical, from the effective event count. All methods share events, so their differences are better known than the bars suggest.
- **Limits.**
  - The title's "peeling network wave A 2.18%" is the peeling network with touching labels (2.184%), the narrowest of the four single-network families.
  - Each method's scale is that of its own energy curve. The four one-detector-family networks use a borrowed curve, so their absolute scale can sit 0.3-1% off; parent-to-wave-A differences are unaffected.

**Reading.**
- ILRECO and the stitched network after wave A have the same crystal width within errors in every E_miss bin: 1.873 / 2.009 / 2.011 / 2.091% against 1.914 / 2.006 / 2.011 / 2.098%.
- The peeling network with touching labels lies 0.12-0.25 points above them in every bin.

**Table P13A-T1a, crystals** (changes with paired run-bootstrap sd)

| network | parent, one table (%) | wave A, one table (%) | change, one table (points) | parent, range tables (%) | wave A, range tables (%) | change, range tables (points) |
|---|---|---|---|---|---|---|
| stitched network | 2.201 | 2.195 | -0.006 ± 0.002 | 2.040 | 2.035 | -0.005 ± 0.003 |
| one-detector network | 2.419 | 2.392 | -0.027 ± 0.004 | 2.280 | 2.256 | -0.023 ± 0.004 |
| picture network | 2.414 | 2.402 | -0.012 ± 0.005 | 2.282 | 2.269 | -0.013 ± 0.004 |
| peeling network | 2.408 | 2.336 | -0.073 ± 0.006 | 2.273 | 2.189 | -0.084 ± 0.006 |
| peeling network with touching labels | 2.382 | 2.332 | -0.051 ± 0.006 | 2.243 | 2.184 | -0.058 ± 0.006 |
| ILRECO (fixed reference) | 2.188 | | | 2.034 | | |
| collaboration's reconstruction (fixed reference) | 2.236 | | | 2.073 | | |

**Run by run** (cold review, finding 6, range tables):
- The peeling network narrows in 11 of 11 runs (-0.064 to -0.114), and so does the one-detector network.
- The peeling network with touching labels narrows in 10 of 11 runs (run 132464: +0.068).
- The stitched network narrows in 8 of 11 runs and the picture network in 7 of 11.
- The picture network's mean of per-run differences is -0.0067 ± 0.0053 (1.3 sd).
- Read the stitched and picture changes as noise level.

**Against ILRECO and late runs:**
- **Wave A minus ILRECO** (range tables; difference of the two levels above): stitched +0.001, one-detector +0.222, picture +0.235, peeling +0.154, peeling with touching labels +0.150 points. A paired sd against ILRECO: not measured (cold review, finding 3).
- **Share of each parent's gap to ILRECO closed** (range tables): peeling 0.084 of 0.238 (35%), peeling with touching labels 0.058 of 0.208 (28%), one-detector 0.023 of 0.245 (9%), picture 0.013 of 0.248 (5%). The stitched parent started 0.006 above ILRECO.
- **Without any block table** the peeling network already narrows, by -0.061 ± 0.004 points (P13A-T1a).
- **Late runs** (133583, 133597; one table; point values, direction only; P13A-T2 and the 13-run read, late group). All five narrow:
  - stitched 1.967 → 1.959%;
  - one-detector 2.173 → 2.156%;
  - picture 2.169 → 2.159%;
  - peeling 2.160 → 2.104%;
  - peeling with touching labels 2.137 → 2.099%.
  - References: ILRECO 1.954%, collaboration's reconstruction 2.003%.
- **Crystal scale** (wave A relative to parent, per 1-GeV E_miss bin, P13A-T1b): within 0.12% for every network. The largest moves are peeling with touching labels -0.112 ± 0.014% at 10-11.6 GeV (one table) and picture -0.093% at 10-11.6 GeV.

### 2. Do the π⁰ and η peaks move or change width?

**Why look.** The networks never saw a label on π⁰ → γγ or η → γγ photons. Those photons are mostly 1-4 GeV, below the 7-11.6 GeV Compton labels. These peaks therefore show whether the real term bends the networks where no label exists.

**Same pairs.** Only photon pairs found by all four methods of a family are used: ILRECO, the collaboration's reconstruction, the parent and wave A. The fit is a Gaussian peak on a smooth background.

![P13A-3](../../../assets/phase13-wave-a/P13A-3-pi0-same-pairs.png)

*P13A-3.*
- **What is plotted.** Real data, 11 early runs, events with one proton, one table for all early runs; 836 410-880 122 π⁰ pairs in the window per family. Left: parent. Right: wave A.
- **How to read it.** Each panel prints the fitted position and width, with the change and its paired sd.
- **Limits.**
  - The fit misses the peak: the data at the top lie about 15-20% above the Gaussian, and the 150-165 MeV tail lies above the fit in all ten panels (cold review, finding 7).
  - The width is the fit's sigma, to be compared between columns only.
  - Fit quality (chi2/ndf) and a fit-free width were not measured.

**Reading.**
- Positions move -0.013% to +0.027% (picture network +0.0274 ± 0.0005%).
- Widths change from +0.05 ± 0.02% (stitched) to -0.27 ± 0.06% (peeling with touching labels) with one table, and down to -0.33 ± 0.07% with range tables (P13A-T1c).

![P13A-4](../../../assets/phase13-wave-a/P13A-4-eta-same-pairs.png)

*P13A-4.*
- **What is plotted.** As P13A-3, for η → γγ: 117 241-123 101 pairs in the window per family.
- **How to read it.** As P13A-3. The η fits describe the data well (cold review, finding 7).
- **Limits.** Fit quality is not printed.

**Reading.**
- No η width narrows beyond 2 sd.
- The peeling network's η width goes up by +0.28 ± 0.13% (one table) and +0.35 ± 0.14% (range tables), 2.2-2.5 sd.
- The stitched network's η position moves +0.057 ± 0.006% (about 10 sd), small but resolved.
- The stitched network's η yield over its own pairs moves +1.96 ± 0.23% (one table), on the stamped 2% line. Its same-pair yield moves +0.40 ± 0.13%.
- Neither stitched move is explained (cold review, finding 5).

**Table P13A-T1c** (one table for all early runs). Changes of wave A relative to parent, in %.

| network | π⁰ width | π⁰ position | π⁰ yield (own pairs) | η width | η position | η yield (own pairs) |
|---|---|---|---|---|---|---|
| stitched network | +0.05 ± 0.02 | -0.008 ± 0.001 | -0.01 ± 0.02 | -0.01 ± 0.14 | +0.057 ± 0.006 | +1.96 ± 0.23 |
| one-detector network | -0.08 ± 0.02 | -0.012 ± 0.001 | +0.03 ± 0.02 | -0.00 ± 0.06 | +0.001 ± 0.001 | +0.27 ± 0.13 |
| picture network | -0.19 ± 0.03 | +0.027 ± 0.000 | +0.29 ± 0.03 | -0.00 ± 0.03 | +0.001 ± 0.000 | -0.40 ± 0.10 |
| peeling network | -0.21 ± 0.04 | +0.003 ± 0.001 | +0.53 ± 0.03 | +0.28 ± 0.13 | -0.019 ± 0.003 | +1.00 ± 0.24 |
| peeling network with touching labels | -0.27 ± 0.06 | -0.013 ± 0.002 | +1.34 ± 0.05 | -0.54 ± 0.28 | +0.009 ± 0.006 | +1.26 ± 0.22 |

### 3. Lead glass and the crystal-glass transition band

**Few photons land here.** The transition band is the ring where a shower spreads over crystals and glass: 37.6-45.8 cm from the beam axis, as max(|x|, |y|) of the collaboration's photon on the face.
- Training mix, net weights: 83 495 crystal photons, 6 307 glass, 2 262 transition band.
- Comparison sample: about 370 transition-band photons.

**Glass** 

| network | change, one table (points) | change, range tables (points) | wave A level, range tables (%) |
|---|---|---|---|
| stitched network | -0.007 ± 0.013 | -0.012 ± 0.015 | 4.746 |
| one-detector network | -0.011 ± 0.026 | -0.023 ± 0.031 | 4.978 |
| picture network | -0.019 ± 0.026 | +0.009 ± 0.030 | 4.961 |
| peeling network | -0.026 ± 0.078 | +0.088 ± 0.069 | 5.029 |
| peeling network with touching labels | +0.077 ± 0.051 | +0.037 ± 0.080 | 5.039 |
| ILRECO / collaboration's reconstruction | | | 4.667 / 4.754 |

- **Width.** No glass width changes beyond 2 sd with a table applied. Without a table the peeling network widens by +0.190 ± 0.074 points (2.6 sd).
- **Against ILRECO.** With one table the stitched network, parent and wave A alike, sits below ILRECO in the glass: 4.789% against 4.815%. With range tables ILRECO leads (4.667%).
- **Glass scale, peeling networks.** They read glass photons lower after wave A: -0.17 to -0.63% across the E_miss bins (cold review, finding 9). The largest move is peeling with touching labels at 7-8 GeV, one table: -0.634 ± 0.125%. That is beyond the stamped 0.3% line and under the 1% failure line.
- **Glass scale, other networks.** They move under 0.15%, except the one-detector network at 10-11.6 GeV with range tables: +0.30 ± 0.31% (P13A-T1b).
- **Absolute glass scale.** It lies 8-9% low in every method. Wave A cannot set it, because the real term removes a constant level per detector.

**Transition band** (13-run read, item "compton boundary")

| network | change, one table (points) | change, range tables (points) | wave A level, range tables (%) |
|---|---|---|---|
| stitched network | -0.032 ± 0.048 | -0.004 ± 0.041 | 5.660 |
| one-detector network | +0.007 ± 0.039 | +0.010 ± 0.038 | 5.343 |
| picture network | +0.021 ± 0.048 | +0.075 ± 0.076 | 5.151 |
| peeling network | +0.045 ± 0.072 | +0.168 ± 0.093 | 4.982 |
| peeling network with touching labels | +0.198 ± 0.074 | +0.167 ± 0.095 | 5.460 |
| ILRECO / collaboration's reconstruction | | | 5.016 / 6.223 |

- **No gain.** No network gains in the band.
- **Touching labels widen.** The peeling network with touching labels widens by +0.198 ± 0.074 points with one table (2.7 sd) and +0.167 ± 0.095 with range tables (1.8 sd).
  - The earlier 12-run read (run 132345 missing) gave +0.214 ± 0.076 with one table.
  - The good/bad table and the 13-run read record quote that preview as +0.21 (0.08).
- **Below ILRECO.** The peeling network sits below ILRECO in the band, parent and wave A alike. Wave A: 4.982% against 5.016% (range tables), 4.903% against 5.076% (one table). "No network passes ILRECO" therefore holds in the crystals only.
- **One run explains nothing here.** The physics look's single run has 15 band photons, each changing by under 0.25% of E_miss. The source of the widening is not named (physics look, finding 8).

### 4. What does wave A do on simulation, and where do those changes come from?

**The ruler.** The ruler (the program's one scoring table) scores every network on the same simulated test events, in two records: simulation alone ("pure") and simulation with a real random-trigger event laid on ("mixed"). Rows used here:
- the energy resolution sigma_E/E;
- the share of photon pairs "found right one-to-one": one shower each, energy within 10%, position within one block width;
- the fake-shower rate.

**References.** For the three start-parent networks, re-stamp 4 adds two Phase 10 copies: the mixed-tuned copy and the pure-tuned copy (`pt`). Each was tuned on one half of the simulation files that wave A used, so together they bracket what the simulation tuning alone does.

**Table**. The parent is the starting copy in brackets. The sd is unpaired and therefore conservative: the copies share test events (cold review, finding 14).

| network (starting copy) | quantity | original copy | mixed-tuned copy | wave A | wave A minus parent (unpaired sd) |
|---|---|---|---|---|---|
| stitched network (mt) | pairs found right one-to-one, mixed record, 0.5-1 GeV (%) | 48.410 | 56.319 | 56.219 | -0.100 (0.704) |
| stitched network (mt) | sigma_E/E whole detector, pure record, 4-12 GeV (%) | 3.241 | 3.269 | 3.254 | -0.015 (0.059) |
| stitched network (mt) | sigma_E/E crystals, pure record, 4-12 GeV (%) | 1.556 | 1.580 | 1.572 | -0.008 (0.046) |
| one-detector network (start) | pairs found right one-to-one, mixed record, 0.5-1 GeV (%) | 58.020 | 59.982 | 60.022 | +2.002 (0.698) |
| one-detector network (start) | sigma_E/E whole detector, pure record, 4-12 GeV (%) | 3.532 | 3.665 | 3.615 | +0.083 (0.065) |
| one-detector network (start) | sigma_E/E crystals, pure record, 4-12 GeV (%) | 1.445 | 1.470 | 1.456 | +0.010 (0.042) |
| picture network (mt) | pairs found right one-to-one, mixed record, 0.5-1 GeV (%) | 55.132 | 59.459 | 60.093 | +0.634 (0.696) |
| picture network (mt) | sigma_E/E whole detector, pure record, 4-12 GeV (%) | 3.379 | 3.387 | 3.474 | +0.088 (0.063) |
| picture network (mt) | sigma_E/E crystals, pure record, 4-12 GeV (%) | 1.460 | 1.486 | 1.486 | -0.001 (0.043) |
| peeling network (start) | pairs found right one-to-one, mixed record, 0.5-1 GeV (%) | 54.599 | 59.368 | 59.479 | +4.880 (0.701) |
| peeling network (start) | sigma_E/E whole detector, pure record, 4-12 GeV (%) | 3.523 | 3.999 | 3.941 | +0.418 (0.068) |
| peeling network (start) | sigma_E/E crystals, pure record, 4-12 GeV (%) | 1.546 | 1.651 | 1.721 | +0.175 (0.048) |
| peeling network with touching labels (start) | pairs found right one-to-one, mixed record, 0.5-1 GeV (%) | 52.948 | 55.253 | 55.051 | +2.103 (0.707) |
| peeling network with touching labels (start) | sigma_E/E whole detector, pure record, 4-12 GeV (%) | 3.669 | 3.981 | 4.056 | +0.387 (0.071) |
| peeling network with touching labels (start) | sigma_E/E crystals, pure record, 4-12 GeV (%) | 1.492 | 1.542 | 1.631 | +0.139 (0.046) |

**Reading.**
- The stitched and picture networks (mixed-tuned starts) stay within 0.0-0.17 points of their parents in every row.
- The three original starts land on their mixed-tuned copies. They gain 2-5 points of pairs found right on mixed events. The peeling networks lose 0.39-0.42 points of sigma_E/E at 4-12 GeV.
- **The switch line is met.** The stamped switch line (4-O1, re-stamp 4) is met for both peeling networks: +0.42 ≥ 0.24 and +0.39 ≥ 0.16 points. So the original start bought no resolution once tuned on the Phase 10 files, and wave B starts the peeling networks from their mixed-tuned copies (or with a refitted head).
- **A hint at about 1 sd** (cold review, finding 4). The peeling network's crystal sigma_E/E at 4-12 GeV after wave A, 1.721%, lies just outside its tuning bracket: mixed-tuned 1.651%, pure-tuned 1.674%. That is the energy range where its real Compton width narrows. A paired sd for this row was not measured.

**Energy residuals (P13S-1 to P13S-5).** Simulated single photons of the pure record, one figure per network in the order stitched, one-detector, picture, peeling, peeling with touching labels. 20 000 photons were thrown and 18 934 scored. Medians and widths are ruler rows: 3810 rows were recomputed locally and 0 differ. Panels show region by energy (1-2 and 4-12 GeV) on logarithmic count axes. Tail shares use the parent's median ± 3 parent widths.

![P13S-1](../../../assets/phase13-wave-a/P13S-1-S1-energy-residuals-oldxj4.png)
![P13S-2](../../../assets/phase13-wave-a/P13S-2-S1-energy-residuals-od4t.png)
![P13S-3](../../../assets/phase13-wave-a/P13S-3-S1-energy-residuals-vbpc.png)
![P13S-4](../../../assets/phase13-wave-a/P13S-4-S1-energy-residuals-vpeelbpe36.png)
![P13S-5](../../../assets/phase13-wave-a/P13S-5-S1-energy-residuals-vpeelbpte36.png)

*P13S-1 to P13S-5.*
- **What is plotted.** Energy residual distributions per copy, pure record only.
- **How to read it.** One figure per network, in the order above.
- **Limits.** The transition-band and glass panels hold 600-900 photons, so a tail share carries about ±0.8 points. The printed errors are per copy, while the copies share photons.

**Reading.**
- Crystal width at 4-12 GeV, parent → (mixed-tuned →) wave A:
  - peeling 1.55 → 1.65 → 1.72% (±0.03);
  - peeling with touching labels 1.49 → 1.54 → 1.63%;
  - stitched, one-detector and picture unchanged within errors.
- The peeling network's low tail grows: 5.2 → 6.7% in the crystals at 4-12 GeV. Its glass median moves down by about 0.9%.
- More than half of each change is already in the mixed-tuned copy.
- **Transition band, simulation alone.** Widths change by -0.03 to +0.55 points ("boundary" rows; this sources the good/bad table row of cold review finding 15). Examples: peeling 1-2 GeV 5.73 → 6.27%; peeling with touching labels 4-12 GeV 4.17 → 4.57%.

**Position residuals (P13S-6 to P13S-10).** Same layout, x on the face, measured minus true.

![P13S-6](../../../assets/phase13-wave-a/P13S-6-S2-x-residuals-oldxj4.png)
![P13S-7](../../../assets/phase13-wave-a/P13S-7-S2-x-residuals-od4t.png)
![P13S-8](../../../assets/phase13-wave-a/P13S-8-S2-x-residuals-vbpc.png)
![P13S-9](../../../assets/phase13-wave-a/P13S-9-S2-x-residuals-vpeelbpe36.png)
![P13S-10](../../../assets/phase13-wave-a/P13S-10-S2-x-residuals-vpeelbpte36.png)

**Reading.**
- No position width changes beyond its error.
- Crystals at 4-12 GeV: 1.09-1.11 mm for the four one-detector-family networks; stitched 1.34 → 1.36 mm.
- The largest move is the picture network in glass at 4-12 GeV: 4.85 → 4.72 mm (1 error).

**Training curves (P13S-17, P13S-18).** P13S-17 shows the training and simulation validation loss per epoch, with the kept epoch, the learning-rate cuts and the plateau stop. P13S-18 (real data) shows the real-term chi2 per photon and the median ln(E/E_miss) per detector on the real validation photons.

![P13S-17](../../../assets/phase13-wave-a/P13S-17-S4a-learning-curves-sim.png)
![P13S-18](../../../assets/phase13-wave-a/P13S-18-S4b-learning-curves-real-rows.png)

| run | kept epoch / epochs | simulation selection number, epoch 0 → kept | real chi2 per photon, epoch 0 → kept |
|---|---|---|---|
| stitched network | 11 / 24 | 0.1101 → 0.1059 (-3.8%) | 0.576 → 0.554 |
| one-detector network | 13 / 26 | 0.5540 → 0.5324 (-3.9%) | 0.560 → 0.551 |
| picture network | 7 / 26 | 0.4715 → 0.4592 (-2.6%) | 0.527 → 0.552 |
| peeling network | 31 / 44 | 0.1585 → 0.1493 (-5.8%) | 0.502 → 0.472 |
| peeling network with touching labels | 12 / 25 | 0.1299 → 0.1281 (-1.4%) | 0.533 → 0.483 |

- **Flat curves.** The simulation validation curves are flat within their 2-5% epoch-to-epoch scatter, about the size of the gain. The kept epoch is the lowest point of a noisy curve. The stored model is that epoch in all five runs.
- **Picture network.** Its real term breaks after epoch 17 (chi2 0.52 → 0.85). Its kept epoch, 7, lies before the break.
- **Epoch 0.** Epoch 0 is logged after one full epoch of fine-tuning, so the curves do not show the parent's own value (simulation plots, S4).

**Close photon pairs (P13S-19, P13S-20).** Simulated pairs with both photons scored and in the same region. P13S-19 shows the share with both photons found right against their distance in block widths. P13S-20 shows wave A minus parent on the same pairs; the error comes from the pairs that changed outcome.

![P13S-19](../../../assets/phase13-wave-a/P13S-19-S5a-pairs-vs-distance.png)
![P13S-20](../../../assets/phase13-wave-a/P13S-20-S5b-pairs-change-vs-distance.png)

**Reading.**
- At 1-3 block widths no wave A network finds fewer close pairs right.
- The peeling networks gain 1.3-3.0 points in 5 of 6 region cells. The largest is peeling in the transition band: +3.0 ± 0.8.
- Most of that gain is already in the mixed-tuned copy. For peeling in the transition band: mixed-tuned minus original +1.8 ± 0.7, then wave A minus mixed-tuned +1.2 ± 0.6 (simulation plots, S5).

### 5. Where in the crystal does the change sit?

The peeling network's real-data narrowing comes from few photons, and they sit near crystal borders. Here u measures the place in the crystal: u = max(|dx|, |dy|) / 1.045 cm, the distance from the crystal centre over the half-width. So u = 0 is the centre and u = 1 the border with the next crystal.

**On real data (one run).** The physics look studied the 571 in-time crystal Compton photons of run 132464, about 1% of the comparison events. It covers the peeling network, the peeling network with touching labels and the stitched network. Everything below rests on that one run.

![PL-1](../../../assets/phase13-wave-a/PL-1.png)

*PL-1.*
- **What is plotted.** Real data, run 132464, 571 crystal Compton photons, one table. Top: photons per 100 whose wave A energy is lower (or higher) by more than 0.3% of E_miss, per u bin, with counts on the bars. Bottom: median hit energy within 8 cm left out of the photon's shower.
- **How to read it.** Bootstrap errors of the median.
- **Limits.** One run. The title and legend say "after real-data tuning"; read "after wave A" (physics look, corrections). u comes from the collaboration's photon position, which is pulled toward crystal centres.

**Reading.**
- 63 of 571 photons lose more than 0.3% and 15 gain; the median change is 0.000.
- Inside u = 0.7, 6 of 347 photons lose. Beyond it, 57 of 224 lose: 20%, 29% and 35% in the three outer bins.
- The left-out energy within 8 cm rises at the border. Median parent / wave A: 0.08% / 0.33% at u 0.85-0.95, and 0.23% / 0.44% at u 0.95-1 (physics look, finding 2).

![PL-5](../../../assets/phase13-wave-a/PL-5.png)

*PL-5.*
- **What is plotted.** Same run. Top: plain hit sum within 8 cm over E_miss against u. Bottom: network energy over that hit sum, parent and wave A, with the collaboration's reconstruction dashed.
- **How to read it.** Medians per photon with bootstrap errors.
- **Limits.** One run. "After real-data tuning" means "after wave A". The 8 cm sum misses leakage, so only comparisons between bins count.

**Reading.**
- The parent's energy over the hit sum rises from 1.019 ± 0.002 at the centre to 1.042 ± 0.004 at the border.
- The real hit sum over E_miss stays flat: 0.975 ± 0.003 → 0.979 ± 0.007 (finding 4).
- So the parent seems to read border photons about 2% high on real data. This is marked a guess (physics-look corrections; cold review, finding 8c): against the collaboration's E/E_miss the excess is about 1.1%, and two hit-sum estimators disagree at the border.

**Other physics-look figures,** all from run 132464:
- [PL-2](../../figs/phase13-wave-a/PL-2.png): the width change when only one class of photons gets wave A energies. The parent's 1.03-1.05 tail class gives -0.096 ± 0.036 points; every other class is consistent with 0.
- [PL-3](../../figs/phase13-wave-a/PL-3.png): the mean change against the nearest other shower, u, crystal count and E_miss.
- [PL-4](../../figs/phase13-wave-a/PL-4.png): the tail class and its mirror selection, separating a shift from a regression to the mean.
- 19 event displays, [PL-D01](../../figs/phase13-wave-a/PL-D01.png) to [PL-D19](../../figs/phase13-wave-a/PL-D19.png):
  - D01-D10: the largest peeling changes in the crystals;
  - D11-D15: the largest changes of the peeling network with touching labels in the transition band;
  - D16-D19: random crystal photons, plus D07 drawn again.

**Withdrawn after the cold review** (physics look, corrections):
- "energy does not move between showers": 13 of 571 photons change shower count, and the left-out energy rises at the border;
- the stamped tail prediction: the tail had been seen on the 12-run figure before the stamp, so it counts only as a description;
- the guess that the run bootstrap is optimistic by a factor of 2 (cold review, finding 6).

**On simulation (P13S-11 to P13S-16).** The same question on simulated crystal photons, where the truth is known: 14 734 photons, 3 062 of them at 4-12 GeV. The original copy, the mixed-tuned copy and wave A are compared for each start-parent network. P13S-12 is the main figure.

![P13S-12](../../../assets/phase13-wave-a/P13S-12-S3b-change-vs-place-face.png)

*P13S-12.*
- **What is plotted.** Simulation, single photons, pure record, crystals at 1-4 and 4-12 GeV. Mean per-photon change of the measured energy against u (true face point). Red: wave A over its parent. Blue: mixed-tuned copy over original copy.
- **How to read it.** Errors are a bootstrap over photons within one copy; the copies share photons.
- **Limits.** Isolated photons, with no neighbour shower and no real background. The real-data value in the title comes from one run.

**Reading.**
- For the peeling network at 4-12 GeV, wave A lowers border photons by -0.15 to -0.25%. That is about half of the 0.32-0.43% on data.
- The mixed-tuned copy, which saw no real data, gives 75-100% of the same drop.
- Paired, wave A minus mixed-tuned copy is -0.02 to -0.07% per bin, with no border pattern.
- The stitched network does not change.
- So on simulation the border drop comes with the Phase 10 simulation tuning. On data the border study shows the opposite (section 6).

**Peeling network, 4-12 GeV,** u from the collaboration's photon position, which is the data's definition (simulation plots, S3):

| | u 0-0.5 | 0.5-0.7 | 0.7-0.85 | 0.85-0.95 | 0.95-1.01 |
|---|---|---|---|---|---|
| wave A / original copy, mean change (%) | -0.043 ± 0.010 | -0.144 ± 0.024 | -0.163 ± 0.028 | -0.245 ± 0.056 | -0.152 ± 0.029 |
| mixed-tuned / original copy, mean change (%) | -0.016 ± 0.011 | -0.078 ± 0.017 | -0.146 ± 0.025 | -0.179 ± 0.029 | -0.195 ± 0.054 |
| wave A / mixed-tuned copy, paired (%) | -0.027 ± 0.009 | -0.065 ± 0.022 | -0.016 ± 0.021 | -0.069 ± 0.035 | +0.046 ± 0.039 |
| simulation, wave A / original: lose > 0.3% | 3.5% | 10.5% | 14.9% | 17.8% | 16.4% |
| real data, wave A / parent: lose > 0.3% (one run) | 0.5% (1/187) | 3% (5/160) | 20% (24/119) | 29% (19/65) | 35% (14/40) |

**A simulation-to-data difference at the border.** The original copy's energy over hit sum rises +0.7% from centre to border on simulation and +2.3% on data, about 4 errors apart. A difference between simulated and real shower shapes at the crystal border, acting through the shower head, would do this. It is marked "likely" (simulation plots, S3 reading 2).

**Companion figures.** Three definitions of u give the same answer:
- P13S-11: response against u, true face point;
- P13S-13 and P13S-14: u from the collaboration's photon position, the like-for-like definition;
- P13S-15 and P13S-16: u from the true point moved to the shower depth.

![P13S-11](../../../assets/phase13-wave-a/P13S-11-S3a-response-vs-place-face.png)
![P13S-13](../../../assets/phase13-wave-a/P13S-13-S3a-response-vs-place-ref.png)
![P13S-14](../../../assets/phase13-wave-a/P13S-14-S3b-change-vs-place-ref.png)
![P13S-15](../../../assets/phase13-wave-a/P13S-15-S3a-response-vs-place-deposit.png)
![P13S-16](../../../assets/phase13-wave-a/P13S-16-S3b-change-vs-place-deposit.png)

### 6. Border study and mixed-tuned copies on 11 runs

**The question.** Three networks (one-detector and both peeling networks) took two steps at once in wave A: the simulation tuning that made their Phase 10 mixed-tuned copies, and the real-data term. Which step narrowed the real Compton peak? The Phase 10 mixed-tuned copies exist and never saw real data, so scoring them on the same runs splits the two. The same job also tests whether the narrowing is energy moved into extra showers, and repeats the one-run border finding on all 11 early runs.

**How to read the figures.** BR-2 shows, per network, the crystal Compton relative width of the parent (grey), the mixed-tuned copy (orange) and wave A (blue), same events, range tables. BR-1 shows, for the peeling network, against the distance of the photon from its crystal centre (u: 0 centre, 1 border): how many photons each version lowers by more than 0.3%, the low tail (E/E_miss < 0.9) of the matched shower and of all showers within 8 cm, and how many photons have more than one shower within 8 cm.

![BR-2](../../../assets/phase13-wave-a/BR-2-three-way.png)

**Reading.** On real data the mixed-tuned copy does not narrow the crystal peak: +0.017 ± 0.005 points for the peeling network, -0.007 ± 0.005 and -0.007 ± 0.004 for the other two. Wave A minus the mixed-tuned copy is -0.101 ± 0.008, -0.051 ± 0.005 and -0.017 ± 0.003 points. The period tables give the same picture.

![BR-1 peeling](../../../assets/phase13-wave-a/BR-1-vpeelbpe36.png)

**Reading.** At the crystal centre (u < 0.5) the three versions are equal (width 1.88%, 0.6-0.9 photons per 100 lowered). Toward the border the parent over-reads (median 1.0226 at u 0.85-0.95), the mixed-tuned copy makes the border worse (more photons split into two showers: 3.9 per 100 at u > 0.95 against 2.4 for the parent; a larger low tail), and wave A repairs it (median 1.0195; width 2.51 -> 2.35% at u 0.85-0.95 and 3.20 -> 2.81% at u > 0.95; splits 1.3 per 100). 93% of the photons wave A lowers by more than 0.3% sit at u >= 0.7. The summed energy within 8 cm narrows as much as the matched shower (2.254 -> 2.177% against 2.273 -> 2.189%), and the photons with more than one shower nearby fall from 0.75 to 0.51 per 100: the narrowing is better energy per photon, not energy moved into neighbours. In the transition band wave A and the mixed-tuned copy lower energies alike and nothing narrows.

**Against the stamped expectation** (2026-12-12T05:07:59Z): (1) the border pattern recurs on 11 runs - held (93%, line 70%); (2) "if the real term is the cause, the mixed-tuned copy minus parent is near 0 and wave A minus the mixed-tuned copy keeps most of the change" - held for all three networks; (3) the summed width was expected to narrow less than the matched one if splits mattered - it narrows almost as much, so splits are not the mechanism.

**Why simulation said otherwise.** On simulation the mixed-tuned copy carried the border drop (P13S-12). On data the parent's border over-read is three times larger (+2.3% against +0.7% over the hit sum), a data-specific defect; the mixed-event tuning does not touch it and the wave A step does.

**Still open.** Wave A's simulation tuning also used the pure files, which the mixed-tuned copy did not; their part was not scored on data. Wave B's arm without the real term closes it.

## What got better, what got worse

From the good/bad table with the cold review's corrections (findings 5, 9, 15) applied. Real data: 11 early runs, paired sd. Simulation: points, unpaired.

| quantity | stitched | one-detector | picture | peeling | peeling, touching labels | stamped | held? |
|---|---|---|---|---|---|---|---|
| real Compton crystal width, range tables (points) | -0.005 (0.003) | -0.023 (0.004) | -0.013 (0.004) | **-0.084 (0.006)** | **-0.058 (0.006)** | -0.05 to -0.20 | both peeling networks yes; others no |
| real Compton crystal width after wave A, range tables | 2.035% | 2.256% | 2.269% | 2.189% | 2.184% | (ILRECO 2.034%) | none below ILRECO |
| real Compton glass width, range tables (points) | -0.012 (0.015) | -0.023 (0.031) | +0.009 (0.030) | +0.088 (0.069) | +0.037 (0.080) | -0.1 to -0.4 | no |
| real crystal scale (per E_miss bin) | under 0.01% | under 0.01% | up to -0.09% | -0.02 to -0.07% | -0.02 to -0.11% | within 0.3% | yes |
| real glass scale (per E_miss bin) | under 0.15% | -0.12 to +0.30% (+0.30 ± 0.31) | under 0.15% | **-0.17 to -0.53%** | **-0.18 to -0.63%** | within 0.3% (failure 1%) | peeling networks no, under failure line |
| real transition-band width, one table, 13 runs (points) | -0.032 (0.048) | +0.007 (0.039) | +0.021 (0.048) | +0.045 (0.072) | **+0.198 (0.074)** | not stamped | touching labels worse |
| real π⁰ same-pair width (%) | +0.05 (0.02) | -0.08 (0.02) | -0.19 (0.03) | -0.21 (0.04) | -0.27 (0.06) | within 2% | yes |
| real π⁰ position (%) | -0.008 | -0.012 | +0.027 | +0.003 | -0.013 | within 0.5% | yes |
| real η same-pair width (%) | -0.01 (0.14) | -0.00 (0.06) | -0.00 (0.03) | **+0.28 (0.13)** | -0.54 (0.28) | within 2% | yes; peeling up 2.2 sd |
| real η yield, own pairs (%) | **+1.96 (0.23)** | +0.27 (0.13) | -0.40 (0.10) | +1.00 (0.24) | +1.26 (0.22) | within 2% | yes; stitched on the line |
| sim pairs found right, mixed, 0.5-1 GeV (points) | -0.10 | +2.00 | +0.63 | +4.88 | +2.10 | within 0.5 | original starts take the mixed-tuned gain |
| sim sigma_E/E, pure, 4-12 GeV, whole detector (points) | -0.02 | +0.08 | +0.09 | **+0.42** | **+0.39** | within 0.5; switch 0.24 / 0.16 | switch line met for both peeling networks |
| sim sigma_E/E, pure, 4-12 GeV, crystals (points) | -0.01 | +0.01 | -0.00 | +0.18 | +0.14 | within 0.3 | yes |
| sim sigma_E/E, transition band, pure, 1-2 / 4-12 GeV (points) | +0.04 / -0.03 | +0.35 / +0.10 | +0.20 / +0.07 | +0.55 / +0.17 | +0.15 / +0.40 | not stamped | all same or worse |
| sim fake showers, pure (points) | -0.13 | +0.61 | +0.43 | +0.47 | +0.24 | not stamped | slight rise |

Sources:
- scale ranges: P13A-T1b, both tables (the peeling network's +0.015 ± 0.302 at 10-11.6 GeV with range tables is left out);
- transition-band simulation row: the energy-residual table of the simulation plots.

## Stamped expectations: held and failed

The expectation was first stamped at 2026-12-10T20:04:41Z, before any wave A job, and re-stamped up to 2026-12-12T05:07:59Z. Lines are judged with one table.

| stamped line | result | verdict |
|---|---|---|
| Crystal Compton width falls 0.05-0.20 points, every network | peeling -0.073, touching labels -0.051; others -0.006 to -0.027 | held for both peeling networks only |
| Glass width falls 0.1-0.4 points | no change beyond 2 sd | failed everywhere |
| Crystal scale within 0.3% of the parent (re-stamp 3) | largest -0.112 ± 0.014% | held |
| Glass level moves under 1% with an unchanged curve | peeling networks -0.17 to -0.63% | 0.3% line missed; 1% failure line not met |
| π⁰/η positions within 0.5% (failure 1%) | largest +0.057 ± 0.006% (stitched η) | held; stitched η move resolved, unexplained |
| π⁰/η widths and yields within 2% | stitched η yield +1.96 ± 0.23%; peeling η width +0.28 ± 0.13% | held; stitched yield on the line |
| Parents at 2.22-2.28% early, 1.98-2.04% late (re-stamp 2) | four one-detector-family parents 2.38-2.42% early, 2.14-2.17% late; stitched 2.20% / 1.97% | failed for four of five; cause not stated |
| Network order kept within 0.1 points | spread 0.21 points before and after | failed |
| Simulation rows move under 0.5 points in every bin | missed in four bins: touching labels mixed crystals 0.1-0.5 GeV +0.76 (0.28); peeling three resolution bins +0.52 to +0.55 | mostly held; misses inside the mixed-tuned bracket |
| Failure: more than 1 point lost on the simulation ruler | none | not met |
| Failure: no network narrows the real width beyond 2 paired sd | both peeling networks and the one-detector network narrow beyond 2 sd | not met; the border study shows the mixed-event step does not narrow on data; the pure-file part of the tuning is open |
| Failure: a π⁰/η peak moves by more than 1% | largest 0.057% | not met |
| Switch line 4-O1: peeling ≥ 0.24, touching labels ≥ 0.16 points lost at 4-12 GeV against the original copy | +0.42, +0.39 | met (stamped before the read) |
| Physics look: high tail (1.03-1.05) moves to the peak, at block edges | tail class -0.096 ± 0.036 points; 57 of 63 losses beyond u 0.7 | held on one run; tail part seen before the stamp |
| Physics look: shared showers near a neighbour | 8 of 571 share a crystal; nothing resolvable | not held |
| Physics look: transition-band changes are showers touching the glass | all 15 photons change by under 0.25% | not testable on one run |

Sources: the 13-run read, the good/bad table, cold review findings 5 and 8, the physics look.

## Outside readings and the cold review

**Own reading first** (2026-12-12T04:28:49Z, written before the outside answers). It made four points:
- Wave A gave no better method.
- The peeling networks close part of their own gap to ILRECO, through border photons.
- Nothing separates the real term from the simulation tuning.
- The Phase 14 calibration is the larger lever.

Its second point first credited the real term and was corrected to "wave A trims it".

**Outside readers.** Codex and Antigravity got the numbers only.
- Both agree on four points:
  - the peeling narrowing is a real reduction of a border over-read, still unattributed;
  - the deciding check is the summed energy of all showers in a fixed aperture around the predicted point, beside the matched shower, with tail fractions and shower counts, centre against border;
  - simulation profiles against the true place in the crystal are needed;
  - wave B arms should start from one mixed-tuned checkpoint, with a zero-real-weight control and matched seeds.
- Antigravity calls the "repairs a border defect" reading unsupported as stated. It proposes scoring the existing mixed-tuned copies on the same runs.
- For the next design, Codex proposes changing only the energy in the real loss to a fixed-aperture sum. Antigravity proposes a real π⁰ mass loss weighted toward glass, the transition band and close pairs.

**Taken:**
1. the summed-shower check;
2. the mixed-tuned copies on data;
3. border profiles on simulation;
4. tail fractions and left/right widths beside the robust width;
5. for wave B: arms from one mixed-tuned checkpoint, a zero-weight control, and at least 3 seeds on one architecture.

Items 1 and 2 were answered by the border study (section 6); item 3 is P13S-11 to P13S-16. "The real term is too weak" was not taken as fact, because no arm tests it.

**Cold review** (2026-12-12T04:38:06Z, by a reviewer outside wave A). Verdict: **holds with a change**.

What holds: every crystal level was recomputed from the per-run histograms; the same Compton rows enter for parent and wave A (99.997-100% matched); the bootstrap is paired; and "not a mechanism result" follows.

- **Blocking 1: five places credited the real term.** These were the label in the 13-run read, a line of the program log, the P13A-1 title, the PL-1/PL-5 titles and own-reading point 2. All were corrected at 2026-12-12T04:44:06Z. The P13A-1 legend and last caption line and the PL-1/PL-5 titles still carry the old wording, which this report flags.
- **Blocking 2: step 4 lacked the simulation plots** (predicted against true, response against the place in the crystal). Answered by P13S-1 to P13S-20. The shower-shape and per-block calibration plots named in the same finding were not made.
- **Accepted by the worker:**
  - scope the conclusion to the crystals, with wave A minus ILRECO rows;
  - list the missed stamped lines;
  - call the stitched and picture changes noise level;
  - show π⁰ fit quality and a fit-free check;
  - correct the physics look and replace it by the 11-run border study, which also scores the mixed-tuned copies.
- **Still open:**
  - wave A minus ILRECO with a paired sd (finding 3);
  - π⁰ chi2/ndf and a fit-free width (finding 7);
  - splits and merges per run (finding 11);
  - the stitched parent's re-measure differs from step 0 by 1-2 entries in 4-17 histogram keys on five runs, cause not named (finding 13);
  - paired simulation sd (finding 14).

## How it was done

1. **Training runs.** 100 Phase 8 skim runs outside the 13 comparison runs: 75 early (below run 133526) and 25 late. 10 of them are validation runs, every tenth of the sorted list. The overlap with the 13 comparison runs and with the 95 blind runs is 0. This is established practice here.
2. **Real Compton showers (new).**
   - Events: one proton, one shower ≥ 0.25 GeV, nothing else above 0.05 GeV.
   - Window: the photon's hits within a 7 × 7 crystal (5 × 5 glass) window are kept; the rest are removed.
   - Times: hits are aligned to the photon's bunch.
   - Calibration: each hit's energy is divided by its block's correction from one table per gain period.
3. **Labels from kinematics only.** E_miss = E_beam + m_p - E_p, plus the missing-momentum direction from the proton vertex. No calorimeter energy, π⁰ or η mass, or opening angle enters a label.
4. **Accidental subtraction.** Beam photons within 2 ns of the bunch count +1, those 6-18 ns away count -1/6, inside the loss. This is field practice for tagged photons.
5. **Training events.** Each event holds one real window (probability 0.4), or two windows from different events at least 4 block widths apart (probability 0.6). Real events are 20% of the mix. The rest are the parents' Phase 10 tuning files, pure and mixed in equal numbers.
6. **The real term (new).** The network's answer passes through its own frozen shower head (for the stitched network, its calibration table) to a photon energy and position. These are compared with the label:
   chi2 = ½ [ (ln E - ln E_miss - offset)² / (σ_E² + σ_Elab²) + Σ_{x,y} (p - p_lab)² / (σ_x² + σ_lab²) ]
   - Model widths are detached, so the network cannot shrink the term by making the head unsure.
   - The chi2 is capped at 25 per photon.
   - A constant per detector is subtracted: the original copy's median of ln(E/E_miss). The term then rewards shape and resolution and leaves the level where it was.
   - Each network has its own weight, set so that the real term per photon starts equal to its simulation loss.
7. **Fine-tuning.** One A800 run per network, with one seed and the parent's learning-rate schedule. The simulation score picks the kept epoch and the plateau stop.
8. **Scoring on simulation.** The ruler on the Phase 10 test split, pure and mixed, with the Phase 10 original, mixed-tuned and pure-tuned copies as references.
9. **Scoring on real data.**
   - The 13 comparison runs, every method on the same events.
   - Three energy versions: no table, one table, range tables. Parent and wave A are re-measured in the same pass.
   - Paired run bootstrap: the 11 early runs are resampled with replacement, the same draw for both; 2000 replicas for Compton, 200 for fits.
10. **Then.** The physics look, the simulation plots, the outside reading and the cold review, as above.

## Limits

- **No arm without the real term.**
  - For the three start-parent networks, the real term and the Phase 10 simulation tuning act together.
  - For the two mixed-tuned starts, the pure half of the simulation files was new.
  - Every change in this report therefore belongs to wave A as a whole.
  - The border study (section 6) shows the mixed-event step does not narrow on data; the pure-file part of the tuning remains, and wave B's term-off arm is the exact control.
- **One seed per network.** The bootstrap measures run-to-run variation of fixed models, not training variation.
- **11 early runs; 2 late runs as point values.**
  - With 11 runs, the run bootstrap is itself uncertain by about a quarter (figure captions).
  - The early range tables hold for runs 132251-132468 only.
- **The real term is 2.5-6% of the loss**, 0.10-0.26 of the minimised loss per event.
  - Weights were not scanned and came from the uncapped term.
  - A null result would not fail the idea.
- **Accidentals dominate the rows.** 72% of real photons are out-of-time rows, and 42% of in-time rows are accidental (build notes, open problem 2). The net weight per photon is about 0.17.
- **Start parents.** The original-copy choice is still provisional. On simulation it bought no resolution once tuned (switch line met).
- **Calibration.**
  - Wave A trained with one table per gain period, so the range-table columns score a calibration the networks never saw.
  - Phase 14's corrected nonlinearity is in no wave A number.
- **Borrowed energy curves.** For the four one-detector-family networks, absolute scales and peak positions can sit 0.3-1% off. Parent-to-wave-A differences are unaffected.
- **π⁰ fits miss the peak shape** (P13A-3); the widths are fit sigmas.
- **The physics look is one run** (1% of events); its findings wait for the 11-run study.
- **Simulation sd are unpaired** and therefore conservative.
- **Not made:**
  - shower-shape plots: crystals per shower, central-crystal share against u, real and simulation;
  - per-block calibration scatter plots (cold review, finding 2).

## What wave B will be

**The definition.** The user's definition, recorded at 2026-12-12T05:04:05Z: **the same networks on the best calibration (Phase 14), plus a control arm without the real term, and mixed-tuned starts for the three start-parent networks** (one-detector, peeling, peeling with touching labels).

**From the conversation:**
- **The user's decision of 03:27:21Z.**
  - Finish the calibration first: Phase 14's Somov nonlinearity shape times one factor, a time term and a per-hit correction.
  - Then retrain on calibrated showers: real windows rebuilt with the range tables and the corrected nonlinearity, networks from their mixed-tuned copies, plus a control arm without the real term.
  - Then pause and think on the results.
- **The user's decisions of 04:49-04:53Z.**
  - Wave B may run without another word from the user once it has a design, a stamped expectation and a cold review, and once Phase 14's calibration files exist.
  - The design is written only after wave A's step 4 is complete.
  - The three wave B drafts were written before that and stay drafts only.
- **The pause.** The user's pause moves to after wave B's reading.

**Carried in from wave A:**
- the term-off arm and a weight scan;
- the outside readers' design points;
- the switch line for the peeling starts;
- the border study's result: on data the wave A step, not the mixed-event step, repairs the peeling network's border over-read.

## For experts

### Samples and selections

- **Comparison runs**, 2025-01 run period, held out from every fit and from training:
  - early: 132195 132272 132273 132298 132308 132345 132368 132429 132447 132462 132464;
  - late: 133583 133597.
- **Compton selection** (`scripts/ecal/1045_p12b_compton_methods.py` `select`):
  - exactly one track: positive, proton identification, vertex z 50-80 cm, radial < 1 cm;
  - exactly one calorimeter shower ≥ 0.25 GeV and none other ≥ 0.05 GeV;
  - beam photon ≥ 8 GeV; in time |dt| < 2 ns (+1), out of time 6-18 ns (-1/6);
  - |MM²| < 0.15 GeV²;
  - shower-to-missing-momentum angle < 4 mrad.
- **Matching.** Methods are matched to the collaboration's photon (1091 `compton_match`): 99.997-100% matched (review.md).
- **Regions** (1045 `REGIONS`, max(|x|, |y|) on the face, cm): crystals 6.3-37.6; transition band 37.6-45.8; glass 45.8-112.
- **Relative width.** 100 × robust width / median of E/E_miss, where the robust width is half the 16-84% range (1062).
- **Crystal event counts.** Effective 26 836-26 906; weighted 42 663-42 769 (titles.yaml).
- **π⁰/η.**
  - Events with one proton; Gaussian peak on a smooth background (852 via 662).
  - Windows: 70-200 MeV for π⁰, 400-700 MeV for η.
  - Same pairs: over the family's four methods (1050's rule).
  - Yields: own pairs, and reselected on corrected energies (scoring-build.md).
- **Tables.**
  - One table per gain period: `phase13/fastcal-8/blockcorr-table-{early,late}.txt` (EC-D-235, EC-D-240).
  - Range tables: `phase13/fastcal-16/blockcorr-table-median-r{0,1,2}.txt` (EC-D-245); none for the late runs.
- **Training sample** (LEDGER 2026-12-11T07:11:48Z):
  - real: 341 000 training events (136 452 with one window, 204 548 with two; 545 548 photons) in 171 files, and 42 000 validation events;
  - net weights: crystals 83 495, glass 6 307, transition band 2 262;
  - simulation: 1 364 000 training events (682 000 pure + 682 000 mixed).
- **Settings.**
  - Real weights: stitched 0.05, one-detector 0.10, picture 0.15, peeling 0.08, touching labels 0.06.
  - Cap 25; `--real-chosen sim`.
  - Offsets: crystals +0.002 to +0.009, glass -0.191 to -0.200 (build.md, EC-D-241, LEDGER 2026-12-11T07:22:33Z).
- **Simulation test** (sim-plots.md). The Phase 10 test split (`p10-mt`), pure and mixed.
  - Single photons: 20 000 thrown, 18 934 scored.
  - Pairs: 30 000 events, 56 678 photons.

### Networks and copies

| name here | code | parent used | wave A slug | Phase 10 mixed-tuned copy |
|---|---|---|---|---|
| stitched network | `oldxj4` | `train/runs/r10-oldxj4-mt` | `p13-A1-stitching` | (is the parent) |
| one-detector network | `od4t` | `train/mt-start/od4t` | `p13-A2-one-detector` | `train/runs/r10-od4t-mt` |
| picture network | `vbpc` | `train/runs/r10-vbpc-mt` | `p13-A3-picture` | (is the parent) |
| peeling network | `vpeelbpe36` | `train/mt-start/vpeelbpe36` | `p13-A4-peel` | `train/runs/r10-vpeelbpe36-mt` |
| peeling network with touching labels | `vpeelbpte36` | `train/mt-start/vpeelbpte36` | `p13-A5-peel-touch` | `train/runs/r10-vpeelbpte36-mt` |

Heads and curves: `phase13-realtrain/A/scoring-build.md`, "Networks and curves".

### Jobs

| step | job | note |
|---|---|---|
| step 1 real windows | 16704823 | 10 tasks, 100 runs |
| step 2 training files | 16707306 | 3 min 47 s (recorded slip) |
| checks and offsets | 16707104 | 1087; flag off reproduces the trainers ×5 |
| fine-tuning | 16707786 | 5 A800 tasks, started 2026-12-11T10:26-10:29Z. Finished: stitched 12:40Z, one-detector 13:34Z, picture 13:54Z, touching labels 15:54Z, peeling 19:25Z (epoch 43, 8 h 57 min) |
| simulation scoring | 16726410, 16728518, 16734534 | 1090; one-detector/picture/touching labels; stitched; peeling |
| real-data smoke | 16729141 | run 132464, PASS (EC-D-253) |
| real-data scoring | 16730593, 16734535 | 7 out-of-memory tasks resubmitted as 16739333; run 132345 rerun as 16749386 |
| physics-look showers | 16749939 | KEEP=1, run 132464 |
| border study smoke | 16751619 | PASS 05:29:12Z |
| border study full | 16751781 | 10/10 COMPLETED; read EC-D-261 |

Build smokes: 16704007, 16704036, 16704039, 16704043, 16704448, 16704582 (build.md).

### Scripts (`scripts/ecal/`)

| script | what |
|---|---|
| 1081_p13_real_windows | step 1, real windows |
| 1082_p13_real_files | step 2, overlays and training files |
| 1083_real_term | the real-label term (311, 345, 362, 365 with `--real-term`) |
| 1084_p13_trainer_check | flag off against old trainers; flag on |
| 1085_p13_real_term_simcheck | term on simulation with truth labels |
| 1086_p13_real_offsets | per-detector offsets |
| 1087_p13_wa_checks | EC-D-241 checks in one job |
| 1088_p13a_sim_plots | P13S-1 to P13S-20 |
| 1090_p13a_assess | simulation ruler (1003 unchanged, copy p13a) |
| 1091_p13a_real_score, 1092 | real-data scoring and farm job |
| 1093_p13a_sim_read | → assess-4a yaml |
| 1094_p13a_real_read | paired bootstrap → read.yaml |
| 1095_p13a_real_figures | P13A-1 to P13A-4, p13a-tables.md |
| 1096_p13a_physics_look | physics look, run 132464 |
| 1097_p13a_border, 1098, 1099 | border study driver, job, reader (EC-D-261) |

No script 1089 exists.

### Decision records (`space-ecal/notes/DECISIONS.md`)

| record | topic |
|---|---|
| EC-D-241 | build choices |
| EC-D-246, EC-D-247 | corrections; cold reviews (term share, no term-off arm) |
| EC-D-250 | re-stamp 4 and the switch line |
| EC-D-251, EC-D-252, EC-D-254 | simulation reads |
| EC-D-253 | real-data smoke |
| EC-D-255 | per-period table bootstrap |
| EC-D-256 | 13-run real read |
| EC-D-257 | outside reading |
| EC-D-258 | cold review accepted |
| EC-D-259 | simulation plots |

User decisions: EC-U-149, EC-U-152, EC-U-153 (with its addendum), EC-U-154, EC-U-155, EC-U-156.

### Files

Under `space-ecal/`:

| file | what |
|---|---|
| `phase13-realtrain/A/design.md`, `expectation.md`, `build.md`, `scoring-build.md`, `border-build.md` | design, expectation, builds |
| `phase13-realtrain/A/assess-4a/sim-read-A1.yaml`, `sim-read-A2A3A5.yaml`, `sim-read-A4.yaml` | simulation reads |
| `internal/phase13-realtrain/A/real/read-13runs/read.yaml`, `real/read-12runs-b/read.yaml` | real-data reads (13 runs; 12-run preview) |
| `internal/phase13-realtrain/A/real/fig/` | P13A-1..4 PNG and CSV, `titles.yaml`, `p13a-tables.md` |
| `internal/phase13-realtrain/A/sim-plots/` | P13S-1..20, S1-S5 CSV, `summary.yaml`, `sim-plots.md` |
| `internal/phase13-realtrain/A/physics-look/` | `physics-look.md`, `look.yaml`, PL-1..5, PL-D01..D19 |
| `internal/phase13-realtrain/A/outside-reading/` | `own-reading.md`, `BRIEF.md`, Codex and Antigravity answers |
| `internal/phase13-realtrain/A/review.md`, `good-bad.md`, `train-runs.txt`, `val-runs.txt` | cold review, good/bad table, run lists |

## Glossary

- **Accidental subtraction.** Out-of-time beam photons get weight -1/6, which removes random tagger coincidences.
- **Block table.** Per-block energy corrections fitted on separate runs. "One table" means one table per gain period (for the early runs, one table for all of them). "Range tables" means one table per run range.
- **Cold review.** A check of the analysis by a reviewer who took no part in it.
- **Collaboration's reconstruction.** The standard GlueX calorimeter reconstruction.
- **Compton scattering.** γp → γp, a photon bouncing off a proton.
- **E_miss.** The predicted photon energy, E_beam + m_p - E_p.
- **Effective events.** The unweighted count with the same statistical power as the weighted sample.
- **Energy curve.** A method's energy-dependent correction applied after reconstruction.
- **Found right one-to-one.** A simulated photon gets exactly one shower, with energy within 10% and position within one block width.
- **ILRECO.** An improved island-clustering reconstruction.
- **Mixed record, pure record.** Simulation with a real random-trigger event laid on, and simulation alone.
- **Mixed-tuned (`mt`), pure-tuned (`pt`), original (`start`) copy.** The Phase 10 copies of a network: tuned on mixed simulation, tuned on pure simulation, and before either.
- **One-detector, picture, peeling, peeling with touching labels, stitched network.** The five shower networks (table in "The idea of wave A").
- **Paired run bootstrap, sd.** Resampling the 11 early runs with replacement, using the same draw for both methods; sd is the spread of the difference.
- **Points.** Percentage points.
- **Relative width.** Half the 16-84% spread of measured/predicted energy over its median, in %.
- **Ruler.** `400_score.py`, the program's one simulation scoring table.
- **Same pairs.** Photon pairs found by all four compared methods.
- **Shower head.** The frozen step after a network that gives the photon energy and position.
- **Stamped expectation.** Predictions with failure lines, written before the job that judges them.
- **Switch line (4-O1).** If the peeling networks lose ≥ 0.24 / 0.16 points of simulated resolution at 4-12 GeV against their original copies, wave B starts them from the mixed-tuned copies or a refitted head.
- **Transition band.** The ring 37.6-45.8 cm from the beam axis where showers cross from crystals to glass.
- **u.** Distance from the crystal centre over the half-width: 0 at the centre, 1 at the border.
- **Wave A, wave B.** The first and second rounds of real-data fine-tuning in Phase 13.

