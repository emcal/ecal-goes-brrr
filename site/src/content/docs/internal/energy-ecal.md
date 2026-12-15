---
title: "Crystal energy corrections (ECAL)"
description: "Real data: the crystal energy curve, the share term and the run-scale term of the 2025-01 calibration, with the correction methods of the collaboration's reconstruction explained."
tableOfContents:
  maxHeadingLevel: 3
---

:::danger[Hall D internal]
Hall D internal. Do not share outside the collaboration. Real data of the GlueX 2025-01 run period.
:::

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

<p class="small">Updated 14 December 2026 (UTC) by the forward calorimeter (ECAL) program, Phase 14 (calibration). One of three reports: the calibration overview (a separate report page) holds the package for your validation, the run-by-run terms and the 9 December measurements; the <a href="../energy-fcal/">lead-glass page</a> holds the glass corrections. Nothing here has gone back to the collaboration's database.</p>

<div class="answer">
<p><b>A new crystal energy curve is in use (provisional), and the crystal π⁰ now sits at its mass at every photon energy.</b> On 13 held-out runs that entered no fit, the π⁰ → γγ peak of crystal pairs is flat at 134.9-135.0 MeV for photons of 0.5 to 4 GeV (old calibration: 135.7-137.0 MeV, rising with energy). The η → γγ of crystal pairs lands 0.20 ± 0.10% below its mass (old: 1.69% above). Compton photons read 0.98-0.99 of their predicted energy, so π⁰ and Compton disagree on the overall level by about 1%; the level is set by the π⁰ until the experts choose. A toy simulation with a perfect calibration, fitted to the crystal data, shows that binning the π⁰ by measured photon energy biases the pooled level by only −0.02%, so binning is not the main cause of the 1%; its shifts per photon energy (−0.16% to +0.07% from 0.5 to 4 GeV), carried through the curve fit to Compton energies, are not yet computed (estimated at most about 0.2%). The cause is open.</p>
<p><b>A share term is in use for now, by your decision.</b> It corrects each crystal shower by the share of its energy in its largest crystal and narrows the crystal Compton width from 2.035% to 1.907% (−0.128 ± 0.008 point) for every reconstruction method. Simulation shows the opposite trend, so its cause is open.</p>
<p><b>A run-scale term is a candidate, not recommended.</b> It takes back the part of each run's database crystal scale that the detector did not follow; on the held-out runs the crystal Compton follows the scale with slope 0.65 ± 0.09 (0.47 on the fit runs). A cold review found that its held-out π⁰ test gave both photons of a pair the lower photon's correction, so that test did not test it, and that most of its gain comes from one run range. Its measurements are on the overview, Section "Run by run".</p>
<p><b>For the collaboration's database, a package is drafted and not loaded.</b> The curve goes into the reconstruction's second correction form (<code>/ECAL/E_correction_parms1</code> with <code>ECAL:ENERGY_CORRECTION_TYPE=2</code>, which needs halld_recon commit f9b19e851 of 23 September 2026 or later; run once in a build with it on three fit runs, the reconstruction gives the program's crystal energies within 0.05% from 0.25 to 12 GeV), the block tables into one gain per block and run range (<code>/ECAL/gains</code>; costs 0.068 ± 0.004 point of Compton width). Against the reconstruction as it runs today on the program's repaired database copy (the live database's newer crystal entry was not measured), on the 97 fit runs: crystal Compton width 3.20% → 2.15%, π⁰ 136.74 → 134.96 MeV; on the 13 held-out runs, scored as it would be loaded: 3.114% → 2.108% (−1.006 point), 0.073 ± 0.011 point wider than the two-parameter tables, crystal π⁰ within 0.02 MeV of them at every energy. The share term and the run-scale term have no slot and are written up as proposals.</p>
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
<tr><td data-l="Method">Default form (type 1)</td><td data-l="Formula">E = p<sub>1</sub>E<sub>c</sub> + p<sub>2</sub>/√E<sub>c</sub> + p<sub>3</sub>/E<sub>c</sub></td><td data-l="What it does, in plain words">p<sub>1</sub> is the overall scale; the two other terms add energy at low E<sub>c</sub>, where thresholds remove most. At high energy the curve is almost a constant factor.</td><td data-l="Where it lives and status">Database table <span class="ref">/ECAL/E_correction_parms</span>. Entries: 2025-12-01 (p<sub>1</sub> 1.0635), 2026-08-17 (p<sub>1</sub> 1.035, in force in our database copy), 2026-10-11 (p<sub>1</sub> 1.0157, removed in our repaired copy).</td></tr>
<tr><td data-l="Method">Somov form (type 2)</td><td data-l="Formula">E = p<sub>1</sub>E<sub>c</sub> + p<sub>2</sub>√E<sub>c</sub> + p<sub>3</sub>/E<sub>c</sub></td><td data-l="What it does, in plain words">Shape taken from simulation of showers with a 6-count flash-ADC threshold (A. Somov, September 2026). The √E<sub>c</sub> term lets the factor keep changing at high energy.</td><td data-l="Where it lives and status">Database table <span class="ref">/ECAL/E_correction_parms1</span> (2026-09-23); chosen by a reconstruction option, not by the database.</td></tr>
<tr><td data-l="Method">This program: Somov × 0.977881</td><td data-l="Formula">E = 0.977881 × F<sub>Somov</sub>(E<sub>c</sub>)</td><td data-l="What it does, in plain words">The Somov shape with one factor that puts the π⁰ at its mass, fitted on the 97 fit runs.</td><td data-l="Where it lives and status"><span class="st in">in use, provisional</span> (Section 1)</td></tr>
<tr><td data-l="Method">Block tables (two points per crystal)</td><td data-l="Formula">per crystal, a factor at about 2 GeV (π⁰) and at about 9 GeV (Compton), straight in ln E between</td><td data-l="What it does, in plain words">Makes crystals equal at both energies; one table per run range (r0, r1, r2, late).</td><td data-l="Where it lives and status"><span class="st in">in use, provisional</span></td></tr>
<tr><td data-l="Method">Share term</td><td data-l="Formula">a factor of about 1.8-2.2% over largest-crystal shares 0.4-0.8</td><td data-l="What it does, in plain words">A shower centred on one crystal and a shower spread over four lose different amounts; the share of the largest crystal tells them apart.</td><td data-l="Where it lives and status"><span class="st now">in use for now</span> (Section 2)</td></tr>
<tr><td data-l="Method">Run-scale term</td><td data-l="Formula">E → E / (1 + k(E) c), k(E) = −0.163 + 0.285 ln(E/GeV)</td><td data-l="What it does, in plain words">Takes back the part of each run's database scale deviation c that the detector did not follow.</td><td data-l="Where it lives and status"><span class="st no">candidate, not recommended</span> (overview)</td></tr>
</tbody></table></div>
<p class="small">Shower depth (position only, not energy): the reconstruction places the shower at z = X<sub>0</sub>(0.5 + ln(E/E<sub>crit</sub>)) behind the crystal face, with X<sub>0</sub> = 0.89 cm and E<sub>crit</sub> = 9.64 MeV for lead tungstate; this enters the photon direction and so the pair mass.</p>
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

<p class="reading">The term narrows the simulation-trained networks by 0.22 point, about twice the collaboration's reconstruction (0.12), and their real-data copies by 0.04-0.06 point less. About half to all of wave A's crystal Compton gain is reproduced by this hand-made term, so wave B's gain will be measured with it in front, on both sides of every comparison.</p>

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
