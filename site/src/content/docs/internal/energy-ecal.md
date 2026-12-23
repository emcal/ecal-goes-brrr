---
title: "Crystal energy corrections (ECAL)"
description: "Real data: the crystal energy curve, the share term and the run-scale term of the 2025-01 calibration, with the correction methods of the collaboration's reconstruction explained."
tableOfContents:
  maxHeadingLevel: 3
---


<style>
.sl-markdown-content .r-energy-ecal {--in:#dcebdc;--now:#f3e7c4;--fg:#1d2326;--muted:#59646b;--line:#d6dbd8;--plate:#ffffff;--acc:#1f5aa6}
:root[data-theme="dark"] .sl-markdown-content .r-energy-ecal {--in:#22402a;--now:#4a3d1c;--fg:#e3e7e8;--muted:#a2adb2;--line:#34393c;--plate:#ffffff;--acc:#7fb0ec}
.sl-markdown-content .r-energy-ecal .answer{border-left:4px solid var(--acc);padding:4px 0 4px 16px;margin:16px 0}
.sl-markdown-content .r-energy-ecal .answer p{margin:8px 0}
.sl-markdown-content .r-energy-ecal p, .sl-markdown-content .r-energy-ecal li{max-width:70ch}
.sl-markdown-content .r-energy-ecal img{display:block;width:100%;background:var(--plate);border-radius:6px;border:1px solid var(--line)}
.sl-markdown-content .r-energy-ecal .figcap{color:var(--muted);margin-top:8px}
.sl-markdown-content .r-energy-ecal figure{margin:16px 0 24px}
.sl-markdown-content .r-energy-ecal figcaption{color:var(--muted);margin-top:8px}
.sl-markdown-content .r-energy-ecal .reading{font-weight:500}
.sl-markdown-content .r-energy-ecal .tablewrap{overflow-x:auto;margin:12px 0 20px}
.sl-markdown-content .r-energy-ecal table{border-collapse:collapse;font-size:15px;min-width:560px;display:table}
.sl-markdown-content .r-energy-ecal th, .sl-markdown-content .r-energy-ecal td{text-align:left;vertical-align:top;padding:6px 10px;border-bottom:1px solid var(--line)}
.sl-markdown-content .r-energy-ecal th{font-weight:600}
.sl-markdown-content .r-energy-ecal td.num{font-variant-numeric:tabular-nums;white-space:nowrap}
.sl-markdown-content .r-energy-ecal .flow{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:12px 0;font-size:15px}
.sl-markdown-content .r-energy-ecal .flow span{border:1px solid var(--line);border-radius:6px;padding:6px 10px;background:var(--plate);color:#1d2326}
.sl-markdown-content .r-energy-ecal .flow b{color:var(--muted);font-weight:400}
.sl-markdown-content .r-energy-ecal details{border-top:1px solid var(--line);padding:10px 0}
.sl-markdown-content .r-energy-ecal summary{cursor:pointer;font-weight:600}
.sl-markdown-content .r-energy-ecal code, .sl-markdown-content .r-energy-ecal .ref{font-family:"IBM Plex Mono",ui-monospace,monospace;font-size:13px}
.sl-markdown-content .r-energy-ecal .small{font-size:15px;color:var(--muted)}
.sl-markdown-content .r-energy-ecal .st{display:inline-block;padding:1px 8px;border-radius:10px;font-size:13px;white-space:nowrap;border:1px solid var(--line)}
.sl-markdown-content .r-energy-ecal .st.in{background:var(--in)}
.sl-markdown-content .r-energy-ecal .st.now{background:var(--now)}
.sl-markdown-content .r-energy-ecal .st.cand{border-style:dashed}
.sl-markdown-content .r-energy-ecal .st.no, .sl-markdown-content .r-energy-ecal .st.old{color:var(--muted)}
.sl-markdown-content .r-energy-ecal details.explain{border:1px solid var(--line);border-radius:6px;padding:8px 12px;margin:12px 0}
.sl-markdown-content .r-energy-ecal h2.part{border-top:3px solid var(--fg);padding-top:14px;margin-top:3rem}
@media(max-width:600px){.sl-markdown-content .r-energy-ecal .stack{min-width:0}.sl-markdown-content .r-energy-ecal .stack thead{display:none}.sl-markdown-content .r-energy-ecal .stack tr{display:grid;padding-block:10px;border-bottom:1px solid var(--line)}.sl-markdown-content .r-energy-ecal .stack td{display:flow-root;border:0;padding:3px 0;padding-inline-start:7.5em}.sl-markdown-content .r-energy-ecal .stack td::before{content:attr(data-l);float:inline-start;width:7em;margin-inline-start:-7.5em;color:var(--muted);font-size:13px}}
</style>

<div class="report r-energy-ecal">

<p class="small">Updated 15 December 2026 (UTC) by the forward calorimeter (ECAL) program, Phase 14 (calibration). One of three reports: the calibration overview (a separate report page) holds the package for your validation, the run-by-run terms and the 9 December measurements; the <a href="../energy-fcal/">lead-glass page</a> holds the glass corrections. Nothing here has gone back to the collaboration's database.</p>
<p class="small"><b>Note, 18 December:</b> since 17 December the crystal level factor, block gains and package are being refitted on the live calibration database (Phase 15). The numbers below were made on the program's August database copy, and the held-out scores predate the new glass gains, the 16 December curve file and the late-run gain change: no held-out score of the package as it now stands exists yet.</p>

<div class="answer">
<p><b>SomovNew (15 December): the updated crystal correction of the collaboration's reconstruction, now the default.</b> Above 0.5 GeV it equals the September Somov form within 0.06% on crystal π⁰ and Compton photons, both in the stored selection (97 fit runs) and inside the reconstruction (10 fit runs). Below 0.15 GeV it keeps 31-38% more crystal showers than the old default (44.8 against 34.2 per 1000 events in a ±2 ns time window); the low-energy π⁰ needs more data. A code error in the first merged version (clusters of 50 MeV or less made into 1 GeV photons, 3.9 per 1000 events) was found here and fixed the same day. <a href="#somovnew">Section SomovNew</a>.</p>
<p><b>A new crystal energy curve is in use (provisional), and the crystal π⁰ now sits at its mass at every photon energy.</b> On 13 held-out runs that entered no fit, the π⁰ → γγ peak of crystal pairs is flat at 134.9-135.0 MeV for photons of 0.5 to 4 GeV (old calibration: 135.7-137.0 MeV, rising with energy). The η → γγ of crystal pairs lands 0.20 ± 0.10% below its mass (old: 1.69% above). Compton photons read 0.98-0.99 of their predicted energy, so π⁰ and Compton disagree on the overall level by about 1%; the level is set by the π⁰ until the experts choose. A toy simulation with a perfect calibration, fitted to the crystal data, shows that binning the π⁰ by measured photon energy biases the pooled level by only −0.02%, so binning is not the main cause of the 1%; its shifts per photon energy (−0.16% to +0.07% from 0.5 to 4 GeV), carried through the curve fit to Compton energies, are not yet computed (estimated at most about 0.2%). The cause is open.</p>
<p><b>A share term is in use for now, by your decision.</b> It corrects each crystal shower by the share of its energy in its largest crystal and narrows the crystal Compton width from 2.035% to 1.907% (−0.128 ± 0.008 point) for every reconstruction method. Simulation shows the opposite trend, so its cause is open.</p>
<p><b>A run-scale term is a candidate, not recommended.</b> It takes back the part of each run's database crystal scale that the detector did not follow; on the held-out runs the crystal Compton follows the scale with slope 0.65 ± 0.09 (0.47 on the fit runs). A cold review found that its held-out π⁰ test gave both photons of a pair the lower photon's correction, so that test did not test it, and that most of its gain comes from one run range. Its measurements are on the overview, Section "Run by run".</p>
<p><b>For the collaboration's database, a package was drafted here and not loaded; its successor, package 1, was loaded on 23 December 2026</b> (<a href="../give-back/">Give-back</a>). The curve goes into <code>/ECAL/E_correction_parms1</code> as 0.977881 × A. Somov's entry of 15 December (on halld_recon master after pull requests 1290 and 1292 the default reads it and no setting is needed; before them it needed <code>ECAL:ENERGY_CORRECTION_TYPE=2</code> and commit f9b19e851 of 23 September 2026 or later; run once in a build with it on three fit runs, the reconstruction gives the program's crystal energies within 0.05% from 0.25 to 12 GeV), the block tables into one gain per block and run range (<code>/ECAL/gains</code>; costs 0.068 ± 0.004 point of Compton width). Against the reconstruction as it runs today on the program's repaired database copy (the live database's newer crystal entry was not measured), on the 97 fit runs: crystal Compton width 3.20% → 2.15%, π⁰ 136.74 → 134.96 MeV; on the 13 held-out runs, as scored on 14 December against the reconstruction on the August copy: 3.114% → 2.108% (−1.006 point), 0.073 ± 0.011 point wider than the two-parameter tables, crystal π⁰ within 0.02 MeV of them at every energy. The share term and the run-scale term have no slot and are written up as proposals.</p>
</div>

<h2>The idea</h2>
<p>The insert is a square of lead-tungstate (PbWO<sub>4</sub>) crystals, 2.09 cm wide, around the beam hole. A photon entering a crystal starts an electromagnetic shower: a cascade of electrons, positrons and photons that spreads over several neighbouring crystals and stops within about 20 cm. The crystals scintillate, each crystal's light is read by a photomultiplier, and the reconstruction adds the crystals of one shower (a cluster) into a summed energy E<sub>c</sub>.</p>
<p>E<sub>c</sub> is a little less than the photon's energy, and the missing share depends on energy: each crystal's signal is recorded only above a threshold, so low-energy showers, whose edge crystals hold little energy, lose relatively more; some energy also leaves through the back and the sides. The <b>energy curve</b> (also called the nonlinearity correction) is a function that turns E<sub>c</sub> into the photon energy. Block gains (one number per crystal) make crystals equal; the curve then fixes the energy dependence; a run scale follows slow drifts.</p>
<details class="explain"><summary>Why the π⁰ and Compton photons test an energy curve</summary>
<p>The π⁰ decays into two photons with a known mass of 134.98 MeV; two photons measured with the right energies give that mass, and a 1% energy error moves the pair mass by 0.5%. Binning pairs by photon energy shows whether the curve is right at each energy from 0.5 to 4 GeV. In Compton scattering (γp → γp, a beam photon bouncing off a proton) the photon energy is predicted from the tagged beam photon and the recoil proton, so measured over predicted should be 1; it tests 6-11.6 GeV. The η → γγ (548 MeV) is an independent check that no fit uses.</p>
</details>

<h2>Correction methods for the crystals</h2>
<p>The collaboration's reconstruction (<span class="ref">DECALShower_factory.cc</span>) has two forms for the crystal energy curve; an option of the reconstruction picks one. This program kept the second form and added three terms after reconstruction.</p>
<div class="tablewrap"><table class="stack">
<thead><tr><th>Method</th><th>Formula</th><th>What it does, in plain words</th><th>Where it lives and status</th></tr></thead>
<tbody>
<tr><td data-l="Method">Default form (type 1)</td><td data-l="Formula">E = p<sub>1</sub>E<sub>c</sub> + p<sub>2</sub>/√E<sub>c</sub> + p<sub>3</sub>/E<sub>c</sub></td><td data-l="What it does, in plain words">p<sub>1</sub> is the overall scale; the two other terms add energy at low E<sub>c</sub>, where thresholds remove most. At high energy the curve is almost a constant factor.</td><td data-l="Where it lives and status">Database table <span class="ref">/ECAL/E_correction_parms</span>. Entries: 2025-12-01 (p<sub>1</sub> 1.0635), 2026-08-17 (p<sub>1</sub> 1.035, in force in our database copy), 2026-10-11 (p<sub>1</sub> 1.0157, removed in our repaired copy). Read only with option 2 since 15 December.</td></tr>
<tr><td data-l="Method">Somov form (type 2)</td><td data-l="Formula">E = p<sub>1</sub>E<sub>c</sub> + p<sub>2</sub>√E<sub>c</sub> + p<sub>3</sub>/E<sub>c</sub></td><td data-l="What it does, in plain words">Shape taken from simulation of showers with a 6-count flash-ADC threshold (A. Somov, September 2026). The √E<sub>c</sub> term lets the factor keep changing at high energy.</td><td data-l="Where it lives and status">Database table <span class="ref">/ECAL/E_correction_parms1</span> (2026-09-23); since 15 December (pull request 1290) the default option reads it, with the SomovNew constants.</td></tr>
<tr><td data-l="Method">This program: SomovNew × 0.977881 (the factor is being refitted on the live database)</td><td data-l="Formula">E = 0.977881 × F<sub>Somov</sub>(E<sub>c</sub>)</td><td data-l="What it does, in plain words">The Somov shape with one factor that puts the π⁰ at its mass, fitted on the 97 fit runs.</td><td data-l="Where it lives and status"><span class="st in">in use, provisional</span> (Section 1)</td></tr>
<tr><td data-l="Method">Block tables (two points per crystal)</td><td data-l="Formula">per crystal, a factor at about 2 GeV (π⁰) and at about 9 GeV (Compton), straight in ln E between</td><td data-l="What it does, in plain words">Makes crystals equal at both energies; one table per run range (r0, r1, r2, late).</td><td data-l="Where it lives and status"><span class="st in">in use, provisional</span></td></tr>
<tr><td data-l="Method">Share term</td><td data-l="Formula">a factor of about 1.8-2.2% over largest-crystal shares 0.4-0.8</td><td data-l="What it does, in plain words">A shower centred on one crystal and a shower spread over four lose different amounts; the share of the largest crystal tells them apart.</td><td data-l="Where it lives and status"><span class="st now">in use for now</span> (Section 2)</td></tr>
<tr><td data-l="Method">Run-scale term</td><td data-l="Formula">E → E / (1 + k(E) c), k(E) = −0.163 + 0.285 ln(E/GeV)</td><td data-l="What it does, in plain words">Takes back the part of each run's database scale deviation c that the detector did not follow.</td><td data-l="Where it lives and status"><span class="st no">candidate, not recommended</span> (overview)</td></tr>
</tbody></table></div>
<p class="small">Shower depth (position only, not energy): the reconstruction places the shower at z = X<sub>0</sub>(0.5 + ln(E/E<sub>crit</sub>)) behind the crystal face, with X<sub>0</sub> = 0.89 cm and E<sub>crit</sub> = 9.64 MeV for lead tungstate; this enters the photon direction and so the pair mass.</p>
<h2 id="somovnew">SomovNew: the updated crystal correction (15 December)</h2>
<p><b>What changed.</b> On 15 December A. Somov updated the crystal energy correction in the collaboration's reconstruction (halld_recon pull request 1290, commit <span class="ref">ad5fc53b72</span>), with new constants in the calibration database (<span class="ref">/ECAL/E_correction_parms1</span>, entry of 15 December, "First iteration"). We call it <b>SomovNew</b>. The default option of the reconstruction (type 1) now uses it, so no option needs to be set. The table of the old default form (<span class="ref">/ECAL/E_correction_parms</span>) is read only when option 2 is set.</p>
<div class="tablewrap"><table class="stack">
<thead><tr><th>Summed hit energy E<sub>c</sub></th><th>SomovNew: photon energy E</th><th>In plain words</th></tr></thead>
<tbody>
<tr><td data-l="Summed hit energy Ec">above 0.15 GeV</td><td data-l="SomovNew: photon energy E">E = p<sub>1</sub>E<sub>c</sub> + p<sub>2</sub>√E<sub>c</sub> + p<sub>3</sub>/E<sub>c</sub> + p<sub>4</sub>/E<sub>c</sub>², with 0.987547, 0.118819, −0.00468018, 0.000359699</td><td data-l="In plain words">the September Somov form (simulation shape for a 6-count readout threshold) with a fourth term that matters only at low energy</td></tr>
<tr><td data-l="Summed hit energy Ec">0.05-0.15 GeV</td><td data-l="SomovNew: photon energy E">E = 1.09411 (1.09297 − exp(−(E<sub>c</sub>/0.0364548)<sup>2.72648</sup>)) E<sub>c</sub></td><td data-l="In plain words">a fixed shape for the lowest showers, about 20% added; to be extracted from data later (code comment)</td></tr>
<tr><td data-l="Summed hit energy Ec">0.05 GeV and below</td><td data-l="SomovNew: photon energy E">E = E<sub>c</sub> (after the fix of pull request 1292)</td><td data-l="In plain words">no correction; such clusters stay under the 50 MeV shower threshold and are dropped</td></tr>
</tbody></table></div>
<p><b>Before and after, the rows compared.</b> Each row is a correction applied to the same crystal showers. "Before" is what the reconstruction gave until today: the default form, with the constants of the program's database copy (17 August entry) or of the live database (11 October entry). "After" is SomovNew. The September Somov form and this program's provisional curve are shown beside.</p>

<h3>The corrections as functions</h3>
<p>The upper panel shows how much each correction adds to the summed hit energy, against that energy. The lower panel shows SomovNew over the September Somov form for the same cluster. Above 0.3 GeV the two agree within 0.1%; the update is a low-energy change.</p>

![crystal energy corrections as functions of the summed hit energy; SomovNew over Somov](../../../assets/energy-ecal/SN-1-forms.png)

<p class="figcap">Formulas only, no data. Log energy axis from 0.05 to 12 GeV. The 11 October entry of the live database gives E = 1.0157 E<sub>c</sub> + 0.0401/√E<sub>c</sub> + 0.0304/E<sub>c</sub>: its last term grows at low energy, so a 0.12 GeV cluster becomes 0.49 GeV and a 0.05 GeV cluster 0.84 GeV. SomovNew no longer reads that table.</p>

<h3>π⁰ and Compton photons above 0.75 GeV: SomovNew equals the September Somov form</h3>
<p>The same 97 fit runs and the same selection as the 11 December comparison (one proton, exactly two photons in the crystals, each photon at least 0.25 GeV), with each correction applied to the stored showers. Left: one photon in the energy bin, the other at 1.0-1.5 GeV; right: both photons in the same bin. A right correction puts the peak at 134.98 MeV in every bin.</p>

![pi0 peak of crystal pairs against photon energy for four corrections](../../../assets/energy-ecal/SN-2-pi0-by-energy.png)

<p class="figcap">π⁰ peak position of crystal pairs (fit of the 100-170 MeV spectrum) against the photon energy, without block tables. About 2 100 pairs in the 1.0-1.5 GeV bin to 300 000 at 6 GeV; statistical errors are mostly smaller than the markers. No bin below 0.75 GeV has 1 000 pairs in this selection.</p>

![Compton response in the crystals for four corrections](../../../assets/energy-ecal/SN-3-compton.png)

<p class="figcap">Compton scattering (γp → γp) in the crystals: measured over predicted photon energy (median) against the predicted energy, beam photons of at least 8 GeV, accidental beam photons subtracted; about 341 000 weighted crystal photons.</p>

<div class="tablewrap"><table class="stack">
<thead><tr><th>Correction</th><th>π⁰ peak, photon 1.0-1.5 GeV (MeV)</th><th>2-3 GeV</th><th>4-6 GeV</th><th>Compton at 8 GeV</th><th>at 11.2 GeV</th></tr></thead>
<tbody>
<tr><td data-l="Correction">Before: default, 17 August (program's copy)</td><td data-l="π⁰ peak, photon 1.0-1.5 GeV (MeV)">133.15 ± 0.11</td><td data-l="2-3 GeV">135.11 ± 0.03</td><td data-l="4-6 GeV">135.76 ± 0.01</td><td data-l="Compton at 8 GeV">1.018</td><td data-l="at 11.2 GeV">1.022</td></tr>
<tr><td data-l="Correction">Before: default, 11 October (live database)</td><td data-l="π⁰ peak, photon 1.0-1.5 GeV (MeV)">134.23 ± 0.11</td><td data-l="2-3 GeV">134.90 ± 0.03</td><td data-l="4-6 GeV">135.23 ± 0.01</td><td data-l="Compton at 8 GeV">0.999</td><td data-l="at 11.2 GeV">1.003</td></tr>
<tr><td data-l="Correction">Somov, September</td><td data-l="π⁰ peak, photon 1.0-1.5 GeV (MeV)">137.07 ± 0.13</td><td data-l="2-3 GeV">138.35 ± 0.03</td><td data-l="4-6 GeV">138.06 ± 0.01</td><td data-l="Compton at 8 GeV">1.011</td><td data-l="at 11.2 GeV">1.010</td></tr>
<tr><td data-l="Correction"><b>After: SomovNew</b></td><td data-l="π⁰ peak, photon 1.0-1.5 GeV (MeV)"><b>137.15 ± 0.13</b></td><td data-l="2-3 GeV"><b>138.41 ± 0.03</b></td><td data-l="4-6 GeV"><b>138.09 ± 0.01</b></td><td data-l="Compton at 8 GeV"><b>1.011</b></td><td data-l="at 11.2 GeV"><b>1.009</b></td></tr>
<tr><td data-l="Correction">This program's curve (fitted on these runs)</td><td data-l="π⁰ peak, photon 1.0-1.5 GeV (MeV)">134.16 ± 0.12</td><td data-l="2-3 GeV">135.29 ± 0.03</td><td data-l="4-6 GeV">134.95 ± 0.01</td><td data-l="Compton at 8 GeV">0.989</td><td data-l="at 11.2 GeV">0.987</td></tr>
</tbody></table></div>
<p class="reading">Above 0.75 GeV SomovNew moves the crystal π⁰ by at most +0.08 MeV (0.06%) and the Compton response by −0.04% to −0.06% against the September form. Both Somov versions put the π⁰ 2-3.5 MeV above its mass and the Compton photons about 1% high. That level depends on the crystal gains in force: these are the program's database copy with the August gains, so the level is stated for that copy only, and one common factor would move it. The shape above 0.75 GeV is the result that does not depend on the gains: SomovNew is flatter than the 17 August default (which rises 3 MeV from 1 to 6 GeV) and as flat as the September form.</p>

<h3>Inside the reconstruction: more low-energy crystal showers; the low-energy π⁰ needs more data</h3>
<p>SomovNew differs from the September form only below about 0.2 GeV (+0.9% at 0.2 GeV, +3.8% at 0.15, +14% at 0.10), and the stored selection above keeps crystal photons above 0.25 GeV only. So the collaboration's reconstruction was run itself on 10 fit runs (132284, 132347, 132356, 132388, 132404, 132434, 132460, 133548, 133566, 133594; first 30 000 events of each run's pre-selected skim, 300 000 events in all), twice per event: once with the build in use (default form, 17 August entry) and once with pull requests 1290 and 1292 and the new database entry, with the shower threshold set to zero so that every cluster is kept. Every correction was then applied to the same clusters with the usual 50 MeV threshold. Selection: crystal showers in time with the beam bunch (within 2 ns of each run's peak), not matched to a track, events with 2-8 such showers for the π⁰ pairs.</p>
<p><b>Check first:</b> for every crystal shower found in both passes (774 011), the new build's energy equals SomovNew applied to the old build's summed hit energy within 1.2×10⁻⁷, so both builds read the constants intended. With the fix, no shower comes from a cluster of 50 MeV or less; the one shower within 10⁻⁶ of 1 GeV in 300 000 events is a 0.97 GeV cluster of the old build that SomovNew puts at 1 GeV by chance. The first merged version would have made 1157 such 1 GeV photons (3.9 per 1000 events).</p>

![crystal shower energy spectrum for four corrections and the ratio to the 17 August default](../../../assets/energy-ecal/SN-5-shower-spectrum.png)

<p class="figcap">Left: crystal showers per GeV per 1000 events against the shower energy, for each correction applied to the same clusters (log axes). Right: showers in each energy bin relative to the 17 August default; SomovNew values printed below 0.5 GeV. 10 fit runs, 300 000 events; in-time, track-unmatched crystal showers above 50 MeV.</p>

<p class="reading">SomovNew keeps 44.8 crystal showers of 0.05-0.15 GeV per 1000 events, against 34.2 with the 17 August default (+31%) and 41.0 with the September form; above 0.3 GeV the three agree within 2%. All crystal showers: 953.8 against 933.5 per 1000 events (+2.2%). The size depends on the time window, since soft showers are timed less precisely: with ±3 ns instead of ±2 ns around the peak, the low-energy showers go from 38.6 to 53.1 per 1000 events (+38%), all showers +2.7%. (±2 ns is used above because the neighbouring beam bunches, 4 ns apart, begin 2 ns from the peak.) The live database's default entry of 11 October puts no crystal shower below 0.35 GeV at all: every low-energy cluster becomes a 0.35-1 GeV photon (SomovNew no longer reads that entry).</p>

![crystal pi0 peak in the three cells with at least 1000 pairs, four corrections](../../../assets/energy-ecal/SN-6-pi0-cells.png)

<p class="figcap">Crystal π⁰ peak (fit of the 100-170 MeV spectrum, statistical errors) in the only three cells of lower and higher photon energy that hold at least 1000 pairs; all have the lower photon above 0.5 GeV. Same events and clusters for every correction.</p>

<p class="reading">Where the π⁰ can be read, inside the reconstruction SomovNew equals the September form within 0.04 MeV, as in the stored selection. The low-energy π⁰ cannot be read from these events: pairs of two crystal photons with one photon below 0.25 GeV number 151 in 300 000 events. A π⁰ with such a soft photon opens wide, and its partner mostly lands in the lead glass. Reading it needs crystal-glass pairs (which bring in the glass energy) or about 50 times more events.</p>

<h3>Code review of the update</h3>
<ul>
<li><b>Fixed (pull request 1292):</b> in the version first merged (pull request 1290), a cluster of 0.05 GeV or less got the energy 1, read as 1 GeV, and passed the 50 MeV shower threshold. Every crystal cluster of 35-50 MeV (the clustering's seed threshold is 35 MeV) would have become a 1 GeV photon. Found reading the code; A. Somov agreed and changed the line to return the cluster energy.</li>
<li><b>Small:</b> the two pieces do not quite meet at 0.15 GeV: just below, a cluster gets 0.17937 GeV; just above, 0.17894 GeV (0.24% lower). A shower energy in that 0.24% band can come from two cluster energies. Harmless for physics, worth smoothing in the next iteration.</li>
<li><b>Note (corrected 16 December 2026, master d6f9d886f):</b> option 1 of <span class="ref">ECAL:ENERGY_CORRECTION_TYPE</span>, the default, calls the new function and reads <span class="ref">/ECAL/E_correction_parms1</span>; option 2 still calls the old form and reads <span class="ref">/ECAL/E_correction_parms</span>, where the 11 October crystal entry lives, so that entry is read only when option 2 is set. The database table <span class="ref">/ECAL/E_correction_parms1</span> has only the default variation, so simulation also reads these constants.</li>
</ul>
<h2>1. The crystal energy curve</h2>
<h3>Which energy correction makes the crystal π⁰ flat?</h3>
<p>The collaboration's code holds two crystal energy corrections: the Default one (in use), fitted to data, and an alternative form switched off by default, called the Somov correction here, whose shape comes from the GEANT simulation with a 6-count readout threshold. Both turn the summed shower energy E<sub>c</sub> into the photon energy: Default p₁E<sub>c</sub> + p₂/√E<sub>c</sub> + p₃/E<sub>c</sub>, Somov p₁E<sub>c</sub> + p₂√E<sub>c</sub> + p₃/E<sub>c</sub>. The first two figures compare them on the 97 fit runs; each point is a fitted peak or a median.</p>

![pi0 peak of crystal pairs against photon energy for Default and Somov corrections](../../../assets/energy-ecal/CAL14-2-pi0-crystals.png)

<p class="figcap">π⁰ peak of crystal pairs against the photon energy, Default (blue circles) and Somov (orange squares), with and without the block tables. 97 fit runs, events with one proton and exactly two photons in the crystals; about 2 000 pairs per bin at 1.2 GeV to 237 000 at 4.9 GeV; statistical errors, often smaller than the markers.</p>

<p class="reading">With the Somov correction and the block tables the π⁰ is flat (138.1-138.4 MeV for photons of 1.2-4.9 GeV); with the Default correction it climbs from 133.9 to 137.6 MeV. The rise was an energy-scale effect, and the flat level sat 2.3% high before the common factor.</p>

![Compton response in the crystals against energy](../../../assets/energy-ecal/CAL14-1-compton-crystals.png)

<p class="figcap">Compton scattering in the crystals: measured over predicted photon energy (median) against the predicted energy, beam photons of at least 8 GeV, accidental beam photons subtracted (out-of-time weight −1/6), about 341 000 weighted crystal photons. Right panel, orange: tables refitted on Somov energies.</p>

<p class="reading">The Somov correction lowers the crystal Compton response by 0.6-1.2% at 8-11 GeV; the response still falls about 1% across that range.</p>

![data-driven correction against the Somov shape](../../../assets/energy-ecal/CAL14-3-forms.png)

<p class="figcap">A correction fitted freely to the fit runs' π⁰ and Compton points (71 observations, χ²/observation 4.8) against the Somov shape. No uncertainty band (no run bootstrap); the point at 0.35 GeV rests on few pairs.</p>

<p class="reading">From 0.7 to 5 GeV the data-driven curve follows the Somov shape within 0.4% once one common factor is applied, so the Somov form times one factor became the candidate.</p>

<h3>Does it hold on runs that entered no Phase 14 fit?</h3>
<p>The candidate is the Somov correction times 0.977881 (the factor that puts the fit runs' π⁰ at its mass), with the block tables refitted on the new energies. It was read once on the 13 held-out runs, all photon energies, with the collaboration's reconstruction.</p>

![held-out runs: new crystal calibration against the old one](../../../assets/energy-ecal/CAL14-23-form-compare.png)

<p class="figcap">13 held-out runs. Top: Compton photons in the crystals, measured over predicted energy in three beam-energy bins. Bottom: π⁰ peak of crystal pairs against the lower photon's energy. Blue, labelled "Default (in use)": the old calibration; grey, "candidate": the new one, now in use. Errors: run bootstrap (20 resamples).</p>

<p class="reading">The π⁰ is flat at 134.9-135.0 MeV within 0.15 MeV (old: 135.7-137.0); the crystal Compton reads 0.991-0.984 (old: 1.022-1.018). π⁰ and Compton disagree on the level by about 1%: a factor set by Compton (1/1.0099) would leave the π⁰ 1.0% high.</p>
<p>The narrower Compton width with the new curve (2.052% → 2.035%) is compression: a correction scales relative widths by its local slope, and the Somov/Default slope ratio (0.983-0.985 at 8-11 GeV) matches the measured width ratio (0.983-0.986). There is no resolution gain from the curve itself. On the same photons per bin, the π⁰ width divided by its peak moves by −0.32% to +0.10% across bins.</p>

![eta peak of crystal-crystal pairs, old and new calibration](../../../assets/energy-ecal/CAL14-25-eta-crystals.png)

<p class="figcap">η → γγ with both photons in the crystals, 13 held-out runs, 2 271 pairs in 400-700 MeV; the η was never used in any fit.</p>

<p class="reading">The η of crystal pairs sits at 546.79 ± 0.55 MeV, 0.20% below its mass of 547.86 MeV (old calibration: 557.14 ± 0.60 MeV, 1.69% above): an independent check of the π⁰-set level at the η's photon energies.</p>

<h2>2. The crystal share term</h2>
<h3>Does the crystal response depend on how the shower spreads over its blocks?</h3>
<p>The largest-block share is the fraction of a shower's energy in its most energetic block; it is high when the photon hits a block's centre and low near a corner. On data the crystal Compton response falls about 1.4-1.6% as the share rises from 0.46 to 0.74. A correction k(share, E), fitted on the fit runs' Compton photons, takes that trend back.</p>

![crystal Compton peak with and without the share term](../../../assets/energy-ecal/CAL14-27-compton-peak-share.png)

<p class="figcap">Crystal Compton ratio, 13 held-out runs, collaboration's reconstruction, with and without the share term; 53 098 and 53 096 photons.</p>

<p class="reading">The peak gets narrower and stays in place (median 0.9876 → 0.9883): width 2.035% → 1.907%, −0.128 point with a paired run-bootstrap error of 0.008.</p>

![Compton width of four methods with and without the share term](../../../assets/energy-ecal/CAL14-28-compton-width-methods-share.png)

<p class="figcap">Crystal Compton relative width for four reconstruction methods: the collaboration's reconstruction, its second clustering algorithm (ILRECO), and the stitched network before and after tuning on simulation mixed with real hits.</p>

<p class="reading">All four methods gain 0.10-0.13 point and end within 0.007 point of each other (1.900-1.907%); their ranking does not change.</p>

![pi0 width change with the share term](../../../assets/energy-ecal/CAL14-29-pi0-cost-share.png)

<p class="figcap">π⁰ peak and width with and without the share term, by the lower photon's energy, 13 held-out runs.</p>

<p class="reading">Low-energy pairs get narrower; pairs with a photon above 1.5 GeV get about 1% wider, where the term is extrapolated beyond its Compton fit. Over all pairs the π⁰ width grows 0.5%; positions move by 0.06-0.11 MeV.</p>

![share trend in data and simulation](../../../assets/energy-ecal/CAL14-30-share-trend-data-sim.png)

<p class="figcap">Response against largest-block share in data and in simulation (pure, and mixed with real random-trigger hits).</p>

<p class="reading">Data and simulation disagree in sign: over shares 0.5-0.8 data fall 1.2% and simulation rises 0.6%, and adding real random-trigger hits to simulation changes nothing. The cause is open; this is a finding for simulation tuning.</p>

![share term on the peeling networks](../../../assets/energy-ecal/CAL14-31-peeling-share.png)

<p class="figcap">The share term applied to the peeling networks (trained on simulation) and their copies fine-tuned on real showers (wave A).</p>

<p class="reading">The term narrows the simulation-trained networks by 0.22 point, about twice the collaboration's reconstruction (0.12), and their real-data copies by 0.04-0.06 point less. About half to all of wave A's crystal Compton gain is reproduced by this hand-made term, so if wave B runs (it is paused until the calibration is validated), its gain will be measured with it in front, on both sides of every comparison.</p>

![Compton peaks of all methods with the share term](../../../assets/energy-ecal/CAL14-32-compton-peaks-methods-share.png)

<p class="figcap">Crystal Compton peaks of every method with and without the share term, 11 early held-out runs.</p>

<p>You chose to carry this term for now. Its stamped expectation for the peeling networks (a gain of 0.06-0.13 point) was missed: the gain depends on the method (0.10 for ILRECO to 0.23 for the peeling parents), although it was fitted on the collaboration's showers.</p>

<h2>Limits and open questions</h2>
<ul>
<li><b>The overall level.</b> The crystal level is set by the π⁰; Compton reads 1.2% low at that level. Which one sets it is a choice for the experts; either is one common factor.</li>
<li><b>The share term's cause is open.</b> Simulation shows the opposite trend, and the π⁰ above 1.5 GeV widens about 1% with it.</li>
<li><b>One curve for all crystals.</b> The curve has no dependence on position in the insert; the block tables carry the position part at two energies only.</li>
</ul>

<details><summary>For experts: figures not shown above, and sources</summary>
<h3>Figures not shown above</h3>

![crystal response against largest-block share](../../../assets/energy-ecal/CAL14-4-largest-share.png)

<p class="figcap">Crystal Compton response against the largest-block share in three bands of predicted energy (6-8, 8-9.5, 9.5-11.6 GeV), 97 fit runs, old calibration. The share is tied to where the photon hits the block, so this cannot tell a per-hit nonlinearity from a position effect.</p>

![fitted formula against Somov on held-out runs](../../../assets/energy-ecal/CAL14-14-form-compare.png)

<p class="figcap">An earlier candidate (the Somov form plus a quadratic term fitted to Compton) on the 13 held-out runs: Compton at 0.999 in every beam bin, but the π⁰ bends down from 135.7 to 134.5 MeV and the Compton width grows 0.02-0.04 point. It failed its pass line.</p>

![Somov times a common factor on held-out runs](../../../assets/energy-ecal/CAL14-21-form-compare.png)

<p class="figcap">The Somov form times a common factor on the held-out runs, first version. The factor (0.978083) had been set on the held-out runs themselves, which the run split forbids; it was replaced by the fit-run factor 0.977881, which lowers every energy by 0.02%. Kept for the record.</p>

![same photons per bin](../../../assets/energy-ecal/CAL14-22-form-compare.png)

<p class="figcap">The candidate with pairs binned by the lower photon's old (Default) energy, so both versions hold the same photons per bin: the scale-free π⁰ width moves by −0.32% to +0.10%, and in MeV every bin is narrower.</p>

<h3>Sources</h3>
<ul>
<li>Reconstruction: halld_recon master <span class="ref">72854dd6a</span> (2026-11-13), <span class="ref">src/libraries/ECAL/DECALShower_factory.cc</span> (energy correction choice in Process, GetCorrectedEnergy, GetCorrectedEnergy1, GetCorrectedZ).</li>
<li>Database: workstation copy <span class="ref">/data/halld-goes-brrr/farm/copies/ccdb/ccdb.sqlite</span>, tables <span class="ref">/ECAL/E_correction_parms</span>, <span class="ref">/ECAL/E_correction_parms1</span>; inventory <span class="ref">space-ecal/internal/phase14-calib/inventory.md</span>.</li>
<li>Records: decisions EC-D-404 to EC-D-419, EC-D-438, EC-D-440 to EC-D-443 in <span class="ref">space-ecal/notes/DECISIONS.md</span>; expectations in <span class="ref">space-ecal/phase14-calib/</span> (form*, share, eta, glass/expectation-21).</li>
<li>Scripts (<span class="ref">scripts/ecal/</span>): 1101 (histograms), 1110 (held-out comparison, CAL14-14, -21 to -23), 1127/1131 (share term, CAL14-27 to -31), 1139 (paired bootstrap), 1161 (run-scale term on held-out runs).</li>
<li>Calibration files: farm <span class="ref">ecal/phase14/p14-candidate/</span> (nl-crystal sha256 8b24a6cb8fd899e5); share term <span class="ref">internal/phase14-calib/share/share-term.txt</span>.</li>
</ul>
</details>

</div>
