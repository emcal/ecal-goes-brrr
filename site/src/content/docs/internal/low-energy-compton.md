---
title: "Low-energy Compton scattering"
description: "Can beam photons below 8 GeV give the calorimeter blocks single-photon energy points at 1-4 GeV? Which runs exist, where the photons land, and what it would cost."
tableOfContents:
  maxHeadingLevel: 3
---

:::danger[Hall D internal]
Hall D internal. Do not share outside the collaboration. Run metadata of the GlueX 2025-01 and 2026-03 run periods and real data of the 2025-01 run period.
:::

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

<p class="small">Opened 16 December 2026 by the forward calorimeter (ECAL) program, Phase 14 (calibration), item 2. No low-energy event file has been read yet: everything below is run metadata, kinematics, and the 2025-01 fit runs' own Compton photons.</p>

<div class="answer">
<p><b>Lower beam energies can add Compton points that the calibration does not have today, mostly in the lead glass and in the corners of the crystal insert.</b> Today the program's Compton photons (7.5-11.6 GeV) give a point to 859 of 1600 crystal blocks and 43 glass blocks, all within about 55 cm of the beam.</p>
<p><b>At a 3.8 GeV beam the photons land outside 43 cm.</b> That is 296 crystal corner blocks (one has a Compton point today) and the lead glass. Only beam photons above 2.84 GeV reach the crystals. The limit is the proton: it must get enough momentum (|t| ≥ 0.08 GeV², measured on the 2025-01 runs) to leave the target and be detected.</p>
<p><b>The best runs are in January 2025, on tape.</b> Thirteen runs (130962, 133189-133201) used the usual 11.6 GeV electron beam with the photon peak set at 3.2-4.2 GeV, on hydrogen. They share the gains of the runs the tables were fitted on, so a point there can set a block's level. Of the March 2026 runs (3.8 GeV electrons), 156 of the 199 with cached files used deuterium, which blurs the energy label. 42 hydrogen runs remain.</p>
<p><b>Not known yet:</b> how many Compton photons a raw file gives per block, and the cost. These are raw files (every trigger), so a full pass may cost thousands of core-hours. A trial on a fixed number of triggers comes first.</p>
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

<h2>How it was done</h2>
<ol>
<li>Run metadata: RCDB conditions (beam energy, photon peak, radiator, target, solenoid, trigger count) for all runs; EPICS beam energy per run; the list of raw files on the disk cache.</li>
<li>Floor: on the 97 fit runs' stored Compton photons (accidentals subtracted by their weights), the photon's distance from the beam (centre of its largest block) and |t| = 2EE′(1 − cos θ) per bin of E′, with θ seen from the target centre.</li>
<li>Reach: two-body kinematics γp → γp at the floor, with the face planes of the crystals and the glass, and the block layout.</li>
</ol>

<h2>Limits and open questions</h2>
<ul>
<li>No low-energy event has been reconstructed. The photon yield per block, the event selection at 3-4 GeV (energy-balance windows scaled to the beam) and the background are unknown.</li>
<li>The floor was measured at 7.5-11.6 GeV. At 3-4 GeV the proton is slower for the same |t|, and its detection may need a higher floor; the reach would then shrink.</li>
<li>The outer end is set by counts: the cross section falls with |t|.</li>
<li>An earlier statement on this work, "no crystal can get a low-energy Compton point", read the floor from one block (0.122 GeV²). It is withdrawn.</li>
</ul>

<details><summary>For experts: sources</summary>
<p class="small">Record: <code>space-ecal/phase14-calib/low-energy-compton/README.md</code>; log <code>phase14-calib/item2-low-energy-runs.md</code>. Scripts 1100 and 1108 (run metadata), 1212 (floor, on <code>phase13/block-recal/extract</code>, 97 fit runs), 1213 (figures). Floor table <code>internal/phase14-calib/item2/floor.yaml</code>: |t| p1 0.08, p5 0.10 GeV² for E′ 8-12 GeV; radius p1 23.5, 20.5, 18.5, 16.5, 15.5 cm for E′ 7-8 … 11-12 GeV. Face planes 636.909 cm (crystals), 624.620 cm (glass), target centre 65 cm; crystal pitch 2.09 cm, glass 4.0157 cm. Block tables: range r0 of the program's tables refitted on SomovNew energies. Decisions EC-U-400, EC-D-402, EC-U-401, EC-U-434, EC-U-435.</p>
</details>

</div>
