---
title: "Low-energy Compton scattering"
description: "Can beam photons below 8 GeV give the calorimeter blocks single-photon energy points at 1-4 GeV? Which runs exist, where the photons land, and what it would cost."
tableOfContents:
  maxHeadingLevel: 3
---


<style>
.sl-markdown-content .r-lowe {--in:#dcebdc;--now:#f3e7c4;--fg:#1d2326;--muted:#59646b;--line:#d6dbd8;--plate:#ffffff;--acc:#1f5aa6}
:root[data-theme="dark"] .sl-markdown-content .r-lowe {--in:#22402a;--now:#4a3d1c;--fg:#e3e7e8;--muted:#a2adb2;--line:#34393c;--plate:#ffffff;--acc:#7fb0ec}
.sl-markdown-content .r-lowe .answer{border-left:4px solid var(--acc);padding:4px 0 4px 16px;margin:16px 0}
.sl-markdown-content .r-lowe .answer p{margin:8px 0}
.sl-markdown-content .r-lowe p, .sl-markdown-content .r-lowe li{max-width:70ch}
.sl-markdown-content .r-lowe img{display:block;width:100%;background:var(--plate);border-radius:6px;border:1px solid var(--line)}
.sl-markdown-content .r-lowe .figcap{color:var(--muted);margin-top:8px}
.sl-markdown-content .r-lowe figure{margin:16px 0 24px}
.sl-markdown-content .r-lowe figcaption{color:var(--muted);margin-top:8px}
.sl-markdown-content .r-lowe .reading{font-weight:500}
.sl-markdown-content .r-lowe .tablewrap{overflow-x:auto;margin:12px 0 20px}
.sl-markdown-content .r-lowe table{border-collapse:collapse;font-size:15px;min-width:560px;display:table}
.sl-markdown-content .r-lowe th, .sl-markdown-content .r-lowe td{text-align:left;vertical-align:top;padding:6px 10px;border-bottom:1px solid var(--line)}
.sl-markdown-content .r-lowe th{font-weight:600}
.sl-markdown-content .r-lowe td.num{font-variant-numeric:tabular-nums;white-space:nowrap}
.sl-markdown-content .r-lowe .flow{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:12px 0;font-size:15px}
.sl-markdown-content .r-lowe .flow span{border:1px solid var(--line);border-radius:6px;padding:6px 10px;background:var(--plate);color:#1d2326}
.sl-markdown-content .r-lowe .flow b{color:var(--muted);font-weight:400}
.sl-markdown-content .r-lowe details{border-top:1px solid var(--line);padding:10px 0}
.sl-markdown-content .r-lowe summary{cursor:pointer;font-weight:600}
.sl-markdown-content .r-lowe code, .sl-markdown-content .r-lowe .ref{font-family:"IBM Plex Mono",ui-monospace,monospace;font-size:13px}
.sl-markdown-content .r-lowe .small{font-size:15px;color:var(--muted)}
.sl-markdown-content .r-lowe .st{display:inline-block;padding:1px 8px;border-radius:10px;font-size:13px;white-space:nowrap;border:1px solid var(--line)}
.sl-markdown-content .r-lowe .st.in{background:var(--in)}
.sl-markdown-content .r-lowe .st.now{background:var(--now)}
.sl-markdown-content .r-lowe .st.cand{border-style:dashed}
.sl-markdown-content .r-lowe .st.no, .sl-markdown-content .r-lowe .st.old{color:var(--muted)}
.sl-markdown-content .r-lowe details.explain{border:1px solid var(--line);border-radius:6px;padding:8px 12px;margin:12px 0}
.sl-markdown-content .r-lowe h2.part{border-top:3px solid var(--fg);padding-top:14px;margin-top:3rem}
@media(max-width:600px){.sl-markdown-content .r-lowe .stack{min-width:0}.sl-markdown-content .r-lowe .stack thead{display:none}.sl-markdown-content .r-lowe .stack tr{display:grid;padding-block:10px;border-bottom:1px solid var(--line)}.sl-markdown-content .r-lowe .stack td{display:flow-root;border:0;padding:3px 0;padding-inline-start:7.5em}.sl-markdown-content .r-lowe .stack td::before{content:attr(data-l);float:inline-start;width:7em;margin-inline-start:-7.5em;color:var(--muted);font-size:13px}}
</style>

<div class="report r-lowe">

<p class="small">Opened and closed 16 December 2026 by the forward calorimeter (ECAL) program, Phase 14 (calibration), item 2. Three trials on raw files were read; the result is in the answer below and in "What the raw files gave".</p>

<div class="answer">
<p><b>Low-energy runs give too few Compton events to calibrate blocks: under 10 per newly reached block, where a block needs about 50.</b> Compton photons from lower beam energies would land on blocks that have no Compton point today: 296 crystal corner blocks and about 2 330 lead-glass blocks (2 630 in all). Three trials on raw files, 160 000 triggers each, measured the yield. No full pass is run, and this item is closed for both run periods.</p>
<p><b>2025-01, the 13 runs with a low photon peak</b> (130962, 133189-133201; 2.1 × 10⁸ triggers). Compton scattering per tagged beam photon is the same as in a production run (1.8 ± 2.0 against 1.4 ± 0.4 per 10⁴ tags). But these runs record only 0.062 in-time tagged photons per trigger at 2.5-6 GeV, against 1.40 at 8-11.7 GeV in production. All 13 runs together would hold about 1 800 events, under one per newly reached block (90% upper bound 10 500, about 4 per block), for about 5 800 core-hours.</p>
<p><b>2026-03, hydrogen runs at a 3.8 GeV electron beam</b> (140788-140860). These record 0.60 in-time tags per trigger, 55% of them in the photon peak at 1.0-1.2 GeV, where Compton photons go to the outer glass. Above 2.5 GeV the single-photon count is 4.9 ± 2.6 per 10⁴ tags. A 5 000 core-hour pass would give about 4 events per newly reached block (90% bound 9). With a detected proton there were no candidates in the crystals.</p>
<p><b>Both counts are upper estimates.</b> On a production raw file the full Compton selection keeps only about 18% of this simple count (5.6 of 31.7 events); the cause is not found. It would reopen the question only if that loss were recovered.</p>
<p><b>Side result:</b> the 2025 reconstruction crashes on 2026 data. The GEM-TRD is marked installed for runs 140000-149999, and its position is missing from the 2026 geometry. The trial ran with a local database copy that marks it not installed.</p>
</div>

<h2>The idea</h2>
<p>In <b>Compton scattering</b> (γp → γp, a photon bouncing off a proton) the beam photon's energy is measured by the tagger, and the proton's recoil is measured by the tracker. Together they predict the scattered photon's energy to 0.1-0.2%, without the calorimeter. Dividing the calorimeter's energy by this prediction measures each block's response directly, one photon at a time. The π⁰ → γγ peak instead tests a pair of photons and mixes energy with their opening angle.</p>
<p>The calibration uses Compton photons of 7.5-11.6 GeV from the 2025-01 runs. A block that never sees one is set by the π⁰ alone, and the energy curves are tested at 1-4 GeV only through pairs. Lower beam photons would give single photons of 1-4 GeV, on other blocks.</p>

<details class="explain"><summary>Momentum transfer and why it sets where the photons land</summary>
<p>The <b>momentum transfer</b> |t| is the momentum the proton receives. Small |t| means a photon scattered at a small angle and a slow proton that stays in the target and is never seen. The selection needs a detected proton, so it keeps only |t| above a floor. For a fixed |t|, the photon's angle grows as the beam energy falls (roughly θ ≈ √|t| / E), so at lower beam energy the photons land further from the beam.</p>
</details>

<h2>Which beam energies exist with the calorimeter?</h2>
<p>The beam energy of every run was read from two sources: the run database (RCDB) and the accelerator's beam-energy record (EPICS). The figure counts runs by electron beam energy.</p>

![runs by electron beam energy: 3.8 GeV or 11.6-11.7 GeV only](../../../assets/low-energy-compton/CAL14-12-epics-per-run.png)

<p class="reading">All 2880 calorimeter runs with beam triggers and more than a million triggers ran at 3.8 GeV (523 runs, March 2026) or at 11.6-11.7 GeV. None ran near 6 GeV. The 7.33 GeV the machine delivered since August 2026 never reached the Hall D target: there are no physics runs with a target, and the beam current stayed at noise level.</p>
<p>The electron energy is only the upper end of the photon spectrum. The tagger measures photons down to about a quarter of it, so the 11.6 GeV runs also contain photons of 3-7.5 GeV. The program's skim (a calorimeter energy sum above 6 GeV) removed most of those events.</p>

<h2>Where do Compton photons land? Measured on the 2025-01 runs</h2>
<p>For each Compton photon of the 97 fit runs (2025-01, runs that the calibration was fitted on) we take its distance from the beam line and its expected energy E′. If the inner edge comes from the proton's momentum floor, it should move outward as E′ falls, along a curve of constant |t|. If it came from the detector's shape, it would stay put.</p>

![inner edge of Compton photons against expected photon energy, with the constant-momentum-transfer curve](../../../assets/low-energy-compton/LE-1-compton-inner-edge.png)

<p class="reading">The edge moves from 15 cm at 11-12 GeV to 23 cm at 7-8 GeV and follows |t| = 0.08 GeV². At the 1st percentile |t| is 0.08 GeV² in every bin, at the 5th percentile 0.10 GeV². That is the floor used below.</p>

<h2>Which blocks could a 3.8 GeV beam reach?</h2>
<p>With that floor, two-body kinematics gives the inner edge at any beam energy. The map shows the calorimeter face. Green blocks already have a Compton point; orange blocks can be reached at a 3.8 GeV beam.</p>

![calorimeter face map: blocks with a Compton point today and blocks reachable at 3.8 GeV](../../../assets/low-energy-compton/LE-2-face-map-3p8GeV.png)

<p class="reading">At 3.8 GeV the photons start at 43 cm: the 296 crystal blocks in the corners of the square insert (block centres 43-58 cm from the beam) and the lead glass. One of the 296 has a Compton point today.</p>

<h2>Which beam photons reach the crystals?</h2>
<p>The inner edge falls as the beam photon energy rises. The crystals end at 42 cm on the sides and 58 cm at the corners.</p>

![inner edge of Compton photons against beam photon energy, with detector edges](../../../assets/low-energy-compton/LE-3-inner-edge-vs-beam.png)

<p class="reading">Beam photons above 2.84 GeV reach the crystal corners, so the crystal test is narrow: photons of 2.8-3.8 GeV in the corners. The March 2026 runs had their photon peak at 1.1-1.4 GeV, which sends Compton photons beyond 100 cm, to the outer glass.</p>

<h2>Which runs to use</h2>
<div class="tablewrap"><table>
<thead><tr><th>runs</th><th>beam</th><th>target</th><th>size</th><th>files</th><th>gains</th></tr></thead>
<tbody>
<tr><td>2025-01, 130962 and 133189-133201 (13 runs)</td><td>11.6 GeV electrons, photon peak 3.2-4.2 GeV</td><td>hydrogen</td><td class="num">2.1 × 10⁸ triggers</td><td>tape (128 raw files)</td><td>same as the fit runs: level and shape</td></tr>
<tr><td>2025-01 production</td><td>11.6 GeV, photon peak 8.9 GeV (1368 runs); tagger down to about 3 GeV</td><td>hydrogen</td><td class="num">many</td><td>raw on tape; skim has only events above 6 GeV</td><td>same as the fit runs</td></tr>
<tr><td>2026-03, 140788-140860 (42 runs)</td><td>3.8 GeV electrons, peak 1.1-1.4 GeV</td><td>hydrogen</td><td class="num">7 × 10⁸ triggers cached</td><td>273 cached of 2166</td><td>another gain period: shape only</td></tr>
<tr><td>2026-03, 156 other cached runs</td><td>3.8 GeV</td><td>deuterium</td><td colspan="2">not used: Fermi motion blurs the energy label</td><td>-</td></tr>
</tbody></table></div>
<p>The user allowed tape reads for this work (16 December). The January 2025 runs come first, because a point there can set a block's level as well as its shape.</p>

<h2>What the raw files gave</h2>
<p>Each trial reconstructed one raw file of 160 000 triggers with the collaboration's reconstruction, then counted two things:</p>
<ul>
<li><b>The simple count:</b> events with exactly one forward photon above 0.25 GeV, no other shower above 0.05 GeV and no track, where the photon carries 0.85-1.10 of an in-time tagged beam photon's energy. Accidental tags (6-18 ns away) are subtracted with weight −1/6.</li>
<li><b>The full selection:</b> one detected proton and the energy-balance and angle windows of the calibration, scaled to the beam energy.</li>
</ul>
<p>Results, one trial at a time:</p>
<ul>
<li><b>Run 133199</b> (2025-01, photon peak 3.2 GeV):
<ul>
<li>tags: 0.062 in time per trigger at 2.5-6 GeV; the tagger records beam photons from 2.5 GeV up (the skim's 7.5 GeV floor was the skim's own cut)</li>
<li>simple count at 2.5-6 GeV: 4 in time, 1.8 after accidentals; 90% upper bound 8 events, 5.0 per 10⁵ triggers</li>
<li>full selection: 0 candidates in every beam bin</li>
<li>trigger: single forward photons are recorded from 0.25 GeV up with no step, so the trigger does not explain the low count</li>
<li>speed: 0.10 s per trigger</li>
</ul></li>
<li><b>Run 132281</b> (2025-01 production, photon peak 8.9 GeV; the check that the chain sees Compton events at all):
<ul>
<li>tags: 1.40 in time per trigger at 8-11.7 GeV</li>
<li>simple count at 8-11.7 GeV: 68 in time, 31.7 after accidentals (1.4 ± 0.4 per 10⁴ tags)</li>
<li>full selection: 5.6 events, so it keeps about 18% of the simple count</li>
<li>speed: 0.155 s per trigger</li>
</ul></li>
<li><b>Run 140797</b> (2026-03, hydrogen, 3.8 GeV electrons):
<ul>
<li>tags: 0.60 in time per trigger, 95 772 in the file; 52 460 at 1.0-1.2 GeV, 11 858 above 2.5 GeV</li>
<li>simple count at 2.5-3.5 GeV: 4.9 ± 2.6 per 10⁴ tags</li>
<li>full selection: 0 crystal candidates (90% bound 2.3 per file), no Compton peak in the missing mass below 2.5 GeV</li>
<li>calorimeter activity: about 0.07 forward showers per trigger, too few photon pairs to judge the 2026 calibration from this sample</li>
<li>speed: 0.045 s per trigger</li>
</ul></li>
</ul>
<p class="reading">Projected to a full pass of the 13 low-peak 2025-01 runs or of 5 000 core-hours of 2026-03 hydrogen files, every newly reached block gets fewer than 10 events even at the 90% upper bound and before the selection loss. A block-level Compton point needs about 50 events (a 1% level with a 7% single-photon width). The rule written before the 2026-03 trial asked for at least 50 events on each of at least 100 newly reached crystal or inner-glass blocks within 5 000 core-hours, so at least 5 000 events. The 2026-03 projection is 10 500 events (90% bound 23 200) spread over 2 630 blocks; after the selection's 18% keep even the bound is about 4 100. The three trials used about 17 core-hours.</p>

<h2>How it was done</h2>
<ol>
<li>Run metadata: RCDB conditions (beam energy, photon peak, radiator, target, solenoid, trigger count) for all runs; EPICS beam energy per run; the list of raw files on the disk cache.</li>
<li>Floor: on the 97 fit runs' stored Compton photons (accidentals subtracted by their weights), the photon's distance from the beam (centre of its largest block) and |t| = 2EE′(1 − cos θ) per bin of E′, with θ seen from the target centre.</li>
<li>Reach: two-body kinematics γp → γp at the floor, with the face planes of the crystals and the glass, and the block layout.</li>
</ol>

<h2>Limits and open questions</h2>
<ul>
<li>Each period was measured on one raw file. The 2025-01 estimate rests on 4 in-time events (hence the 90% bound); the 2026-03 one on a few tens.</li>
<li>Why the full selection keeps only about 18% of the simple count on raw files is not known (track reconstruction on raw files, or the vertex and identification cuts). The simple count is an upper estimate of Compton events.</li>
<li>Why run 133199 records so few tagged photons per trigger was not checked (it ran at 8.2 nA; beam current, tagger readout or trigger mix).</li>
<li>The floor was measured at 7.5-11.6 GeV. At 3-4 GeV the proton is slower for the same |t|, and its detection may need a higher floor; the reach would then shrink.</li>
<li>An earlier statement on this work, "no crystal can get a low-energy Compton point", read the floor from one block (0.122 GeV²). It is withdrawn.</li>
</ul>

<details><summary>For experts: sources</summary>
<p class="small">Record: <code>space-ecal/phase14-calib/low-energy-compton/README.md</code>; log <code>phase14-calib/item2-low-energy-runs.md</code>. Scripts 1100 and 1108 (run metadata), 1212 (floor, on <code>phase13/block-recal/extract</code>, 97 fit runs), 1213 (figures). Floor table <code>internal/phase14-calib/item2/floor.yaml</code>: |t| p1 0.08, p5 0.10 GeV² for E′ 8-12 GeV; radius p1 23.5, 20.5, 18.5, 16.5, 15.5 cm for E′ 7-8 … 11-12 GeV. Face planes 636.909 cm (crystals), 624.620 cm (glass), target centre 65 cm; crystal pitch 2.09 cm, glass 4.0157 cm. Block tables: range r0 of the program's tables refitted on SomovNew energies. Decisions EC-U-400, EC-D-402, EC-U-401, EC-U-434, EC-U-435. Trials: expectation and reading 45 (run 133199, job 16935407), 46 (run 132281, job 16937596), 47 (run 140797, jobs 16958814 and 16960048; decisions EC-D-447 local copy with the GEM-TRD marked not installed, EC-D-448 item closed for 2026-03). Scripts 850 (reconstruction, tree r590-fix14), 860 (records), 1214 (counts), 1215 (one-allocation trial chain), 1217 (trigger).</p>
</details>

</div>
