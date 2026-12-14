---
title: "Lead-glass energy corrections (FCAL)"
description: "Real data: why lead glass needs an energy curve, the four glass correction methods of the reconstruction, the PrimEx per-ring curves, other lead-glass experiments, and the glass candidates tested on held-out runs."
tableOfContents:
  maxHeadingLevel: 3
---

:::danger[Hall D internal]
Hall D internal. Do not share outside the collaboration. Real data of the GlueX 2025-01 run period.
:::

<style>
.sl-markdown-content .r-energy-fcal {--in:#dcebdc;--now:#f3e7c4;--fg:#1d2326;--muted:#59646b;--line:#d6dbd8;--plate:#ffffff;--acc:#1f5aa6}
:root[data-theme="dark"] .sl-markdown-content .r-energy-fcal {--in:#22402a;--now:#4a3d1c;--fg:#e3e7e8;--muted:#a2adb2;--line:#34393c;--plate:#ffffff;--acc:#7fb0ec}
.sl-markdown-content .r-energy-fcal .answer{border-left:4px solid var(--acc);padding:4px 0 4px 16px;margin:16px 0}
.sl-markdown-content .r-energy-fcal .answer p{margin:8px 0}
.sl-markdown-content .r-energy-fcal p, .sl-markdown-content .r-energy-fcal li{max-width:70ch}
.sl-markdown-content .r-energy-fcal img{display:block;width:100%;background:var(--plate);border-radius:6px;border:1px solid var(--line)}
.sl-markdown-content .r-energy-fcal .figcap{color:var(--muted);margin-top:8px}
.sl-markdown-content .r-energy-fcal figure{margin:16px 0 24px}
.sl-markdown-content .r-energy-fcal figcaption{color:var(--muted);margin-top:8px}
.sl-markdown-content .r-energy-fcal .reading{font-weight:500}
.sl-markdown-content .r-energy-fcal .tablewrap{overflow-x:auto;margin:12px 0 20px}
.sl-markdown-content .r-energy-fcal table{border-collapse:collapse;font-size:15px;min-width:560px;display:table}
.sl-markdown-content .r-energy-fcal th, .sl-markdown-content .r-energy-fcal td{text-align:left;vertical-align:top;padding:6px 10px;border-bottom:1px solid var(--line)}
.sl-markdown-content .r-energy-fcal th{font-weight:600}
.sl-markdown-content .r-energy-fcal td.num{font-variant-numeric:tabular-nums;white-space:nowrap}
.sl-markdown-content .r-energy-fcal .flow{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:12px 0;font-size:15px}
.sl-markdown-content .r-energy-fcal .flow span{border:1px solid var(--line);border-radius:6px;padding:6px 10px;background:var(--plate);color:#1d2326}
.sl-markdown-content .r-energy-fcal .flow b{color:var(--muted);font-weight:400}
.sl-markdown-content .r-energy-fcal details{border-top:1px solid var(--line);padding:10px 0}
.sl-markdown-content .r-energy-fcal summary{cursor:pointer;font-weight:600}
.sl-markdown-content .r-energy-fcal code, .sl-markdown-content .r-energy-fcal .ref{font-family:"IBM Plex Mono",ui-monospace,monospace;font-size:13px}
.sl-markdown-content .r-energy-fcal .small{font-size:15px;color:var(--muted)}
.sl-markdown-content .r-energy-fcal .st{display:inline-block;padding:1px 8px;border-radius:10px;font-size:13px;white-space:nowrap;border:1px solid var(--line)}
.sl-markdown-content .r-energy-fcal .st.in{background:var(--in)}
.sl-markdown-content .r-energy-fcal .st.now{background:var(--now)}
.sl-markdown-content .r-energy-fcal .st.cand{border-style:dashed}
.sl-markdown-content .r-energy-fcal .st.no, .sl-markdown-content .r-energy-fcal .st.old{color:var(--muted)}
.sl-markdown-content .r-energy-fcal details.explain{border:1px solid var(--line);border-radius:6px;padding:8px 12px;margin:12px 0}
.sl-markdown-content .r-energy-fcal h2.part{border-top:3px solid var(--fg);padding-top:14px;margin-top:3rem}
@media(max-width:600px){.sl-markdown-content .r-energy-fcal .stack{min-width:0}.sl-markdown-content .r-energy-fcal .stack thead{display:none}.sl-markdown-content .r-energy-fcal .stack tr{display:grid;padding-block:10px;border-bottom:1px solid var(--line)}.sl-markdown-content .r-energy-fcal .stack td{display:flow-root;border:0;padding:3px 0;padding-inline-start:7.5em}.sl-markdown-content .r-energy-fcal .stack td::before{content:attr(data-l);float:inline-start;width:7em;margin-inline-start:-7.5em;color:var(--muted);font-size:13px}}
</style>

<div class="report r-energy-fcal">

<p class="small">Updated 14 December 2026 (UTC) by the forward calorimeter (ECAL) program, Phase 14 (calibration). One of three reports: the calibration overview (a separate report page) holds the package for your validation and the run-by-run terms (the glass run-scale term among them); the <a href="../energy-ecal/">crystal page</a> holds the crystal corrections.</p>

<div class="answer">
<p><b>The glass energy correction stays as today: the collaboration's single curve.</b> With it the glass π⁰ rises against the crystal π⁰ by about 1 MeV from 1 to 3 GeV photons, and glass Compton photons read 0.914 of their predicted energy.</p>
<p><b>Our two glass candidates did not fix it.</b> Both multiply one energy curve by one level per glass ring. The better one met every written line on the 13 held-out runs, but a test on the fit runs showed it only averages two kinds of photon pairs: at matched energies of both photons, pairs whose photons sit in glass rings that do not touch rise 1.51 ± 0.15 MeV more than pairs in the same or neighbouring rings, with either candidate. It is not recommended.</p>
<p><b>The collaboration already measured this kind of effect, and built per-ring corrections for it.</b> For the PrimEx-η experiment (2019-2023), which needed the glass energy right to 1% at every angle, I. Jaeglé fitted a separate energy curve for each ring of the glass (rings 5 cm wide) and reached a bias below 0.2% in rings 2-21. Those curves are in the database (method II below); they differ in shape from ring to ring by up to several percent between 2 and 11 GeV. For the 2025-01 run period the reconstruction uses one curve for all glass. This program did not study the per-ring methods before fitting its own glass candidates; that is corrected on this page.</p>
<p><b>Proposed next step, waiting for your word:</b> a per-ring glass curve in the PrimEx form, fitted on the fit runs, tested first on the two pair classes, then read once on the held-out runs.</p>
</div>

<h2>The idea: why lead glass needs an energy curve</h2>
<p>Lead glass does not scintillate. A photon entering a block starts an electromagnetic shower, and the shower's fast electrons and positrons, moving faster than light does in glass, emit Cherenkov light (a cone of light, the optical analogue of a sonic boom). The light travels along the 45 cm block to a photomultiplier at the back. The amount of light measures the energy, but not in exact proportion, for four reasons:</p>
<ol>
<li><b>Thresholds.</b> Each block is recorded only above a threshold, so a small shower, whose outer blocks hold little energy, loses a larger share. The response is low at low energy.</li>
<li><b>Shower depth and light attenuation.</b> The shower's maximum moves deeper with energy (as the logarithm of energy), so the light of a high-energy shower starts closer to the photomultiplier and crosses less glass. Glass absorbs some light on the way, so a high-energy shower gives more light per GeV. RadPhi and NOMAD measured this rise (sources below).</li>
<li><b>Leakage.</b> Energy escapes through the back of the block at high energy and through the sides at the edges of the detector: next to the crystal insert and at the outer edge.</li>
<li><b>Angle of incidence.</b> The blocks point along the beam, so a photon far from the beam enters at an angle (up to about 11° at the outer edge, 120 cm from the beam and about 6 m from the target). Its shower runs at a slant, which shifts where its light is made and which blocks share it. RadPhi found its correction depends strongly on this angle.</li>
</ol>
<figure>
<div class="tablewrap" style="margin:0">
<svg viewBox="0 0 760 270" role="img" aria-label="A lead-glass block seen from the side: the photon enters at the front, the shower maximum sits deeper for higher energy, Cherenkov light travels to the photomultiplier at the back and is attenuated on the way; thresholds and leakage remove energy" style="width:100%;min-width:620px;height:auto;color:var(--fg)">
<defs><marker id="ar2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="currentColor"/></marker></defs>
<g font-family="IBM Plex Sans,system-ui,sans-serif" font-size="12" fill="currentColor">
<rect x="120" y="70" width="450" height="90" rx="4" fill="none" stroke="currentColor"/>
<text x="345" y="60" text-anchor="middle" font-weight="600">lead-glass block, 4 × 4 × 45 cm (radiation length X₀ = 3.1 cm)</text>
<rect x="570" y="82" width="70" height="66" rx="6" fill="var(--now)" stroke="currentColor"/><text x="605" y="112" text-anchor="middle">photo-</text><text x="605" y="127" text-anchor="middle">multiplier</text>
<line x1="20" y1="115" x2="118" y2="115" stroke="currentColor" marker-end="url(#ar2)"/><text x="22" y="106">photon</text>
<ellipse cx="190" cy="115" rx="40" ry="20" fill="none" stroke="currentColor" stroke-dasharray="4 3"/><text x="190" y="185" text-anchor="middle">1 GeV: shower maximum</text><text x="190" y="200" text-anchor="middle">about 13.5 cm deep</text>
<ellipse cx="275" cy="115" rx="52" ry="24" fill="var(--in)" fill-opacity="0.6" stroke="currentColor"/><text x="285" y="225" text-anchor="middle">10 GeV: about 20.6 cm deep,</text><text x="285" y="240" text-anchor="middle">closer to the photomultiplier</text>
<line x1="275" y1="200" x2="275" y2="142" stroke="currentColor" stroke-width="0.8"/><line x1="190" y1="170" x2="190" y2="137" stroke="currentColor" stroke-width="0.8"/>
<line x1="330" y1="105" x2="565" y2="105" stroke="currentColor" stroke-dasharray="6 4" marker-end="url(#ar2)"/><text x="450" y="98" text-anchor="middle">Cherenkov light, attenuated on its way</text>
<text x="660" y="190" font-size="11">less glass to cross</text><text x="660" y="204" font-size="11">→ more light per GeV</text><text x="660" y="218" font-size="11">at high energy</text>
<text x="20" y="258" font-size="11">Edge blocks also lose energy sideways (leakage); each block is read only above a threshold, which removes more of a small shower.</text>
</g></svg></div>
<figcaption>Why the glass response is not proportional to energy. Shower depths from the reconstruction's own formula z = X₀ [ln(E/E<sub>crit</sub>) + 1] with X₀ = 3.1 cm and E<sub>crit</sub> = 35 MeV (the values in the collaboration's database).</figcaption>
</figure>
<p>An energy curve corrects reasons 1 and 2 on average. Reasons 3 and 4 depend on where the photon lands, which is why the collaboration's precision analyses moved from one curve to one curve per ring. One more effect sits in the calibration procedure itself (M. Shepherd, May 2020): block gains are set with π⁰ peaks, and outer blocks see lower-energy photons than inner blocks, so a gain fit done without an energy curve, or with a wrong one, puts a false radius dependence into the gains.</p>

<h2>Correction methods for the glass</h2>
<p>The reconstruction (<span class="ref">DFCALShower_factory.cc</span>) has four methods. The database table <span class="ref">/FCAL/nonlinear_correction_type</span> picks one per run period. E<sub>c</sub> is the cluster energy (the sum of the shower's blocks), E the corrected photon energy, and a ring is the radius of the shower's highest-energy block divided by 5 cm.</p>
<div class="tablewrap"><table class="stack">
<thead><tr><th>Method</th><th>Formula</th><th>What it does, in plain words</th><th>Used for</th></tr></thead>
<tbody>
<tr><td data-l="Method">I. One curve (type 0)</td><td data-l="Formula">below a cutoff: E = E<sub>c</sub>/(aE<sub>c</sub> + b); above: E = E<sub>c</sub>/(A − e<sup>−BE<sub>c</sub>+C</sup>)</td><td data-l="What it does, in plain words">The same curve for every glass block. It raises low energies (threshold losses) and flattens towards a constant factor 1/A at high energy. Simple and robust; it cannot follow a difference between rings.</td><td data-l="Used for">2025-01 (in force: A 1.068, B 0.176, C −1.819, entry 2026-08-17), and run periods before 60000, 70000-79999, 90000-99999</td></tr>
<tr><td data-l="Method">II. PrimEx curve per ring (type 1)</td><td data-l="Formula">E = E<sub>c</sub>/(A<sub>r</sub> − e<sup>−B<sub>r</sub>E<sub>c</sub>+C<sub>r</sub></sup>), own A, B, C for each of 9 ring groups out to 120 cm</td><td data-l="What it does, in plain words">Method I's curve, but each ring group gets its own, because rings differ in photon energies, angles and leakage. Fitted with π⁰ pairs of nearly equal photon energies, ring by ring, in iterations with the gains.</td><td data-l="Used for">Tables for PrimEx-η phases 1 (2020), 2 (2022) and 3 (2023) in <span class="ref">/FCAL/energy_dependence_correction_vs_ring</span>; no run range selects it in the current database. Showers beyond 120 cm get no correction.</td></tr>
<tr><td data-l="Method">III. Curve per inner ring (type 2)</td><td data-l="Formula">E = E<sub>c</sub>/(A − Be<sup>−CE<sub>c</sub>+D</sup> − E′/(F + Ge<sup>−HE<sub>c</sub>+I</sup>)), own nine parameters for rings 1, 2, 3, 4 and one set for 25 cm and out</td><td data-l="What it does, in plain words">A more flexible curve, with separate curves only for the four innermost rings (5-25 cm, where leakage into the beam hole matters); all glass from 25 cm out shares one curve. Applied to 2025 glass (from about 46 cm) it would be one curve.</td><td data-l="Used for">Run periods 60000-69999, 80000-89999, 110000-119999 (the PrimEx-η periods), table <span class="ref">/FCAL/nonlinear_correction</span></td></tr>
<tr><td data-l="Method">CPP: curve per detector square (type 3)</td><td data-l="Formula">method I, then a factor (1 + p<sub>1</sub>E + p<sub>2</sub>E²)/shift, shift from an arctan in energy, own constants for each of 14 squares</td><td data-l="What it does, in plain words">Corrects by region of the detector face rather than by ring.</td><td data-l="Used for">Runs 100000-101622 (CPP/NPP, 2022)</td></tr>
<tr><td data-l="Method">This program: one extra curve × ring levels (<span class="ref">M5</span>)</td><td data-l="Formula">method I's energies × a factor on energy knots × one level per glass ring (4 rings: 46-55-65-85-125 cm)</td><td data-l="What it does, in plain words">One extra curve for all glass plus a constant per ring, fitted to clean π⁰ pairs in same or neighbouring rings and to the glass Compton.</td><td data-l="Used for"><span class="st no">missed its held-out line</span> (+0.88 MeV at 2-3 GeV, line 0.8)</td></tr>
<tr><td data-l="Method">This program: the same, fitted with all pairs (<span class="ref">M6</span>)</td><td data-l="Formula">the form above, refitted with all ring pairs</td><td data-l="What it does, in plain words">The same form, more pairs.</td><td data-l="Used for"><span class="st no">passed its lines, not recommended</span>: it averages two pair classes</td></tr>
</tbody></table></div>
<p class="small">Shower depth (position, all methods): z = X<sub>0</sub>[ln(E/E<sub>crit</sub>) + 1] behind the face, X<sub>0</sub> = 3.1 cm, E<sub>crit</sub> = 35 MeV (<span class="ref">/FCAL/depth_correction_params</span>, since 2019). M. Kornicer (GlueX note, 2008) changed these from RadPhi's 14 MeV and 2 to reconstruct the photon angle in simulation; his simulation found no angle dependence of the energy curve.</p>

<h2>What PrimEx-η did, and what its curves show</h2>
<p>PrimEx-η measures the decay width Γ(η → γγ) through the Primakoff effect (an η made by a photon in the electric field of a nucleus), aiming at 3.2%. That needs the glass energy right to 1% for every η energy and every angle below 7°. I. Jaeglé's procedure (slides of 30 April 2020):</p>
<ol>
<li>Calibrate block gains with π⁰ peaks per block, without an energy curve.</li>
<li>Group showers into rings by the radius of their highest-energy block divided by 5 cm (25 rings).</li>
<li>Keep π⁰ pairs whose two cluster energies differ by less than 100 MeV, so each photon carries half the pair energy and the peak can be read against one photon energy.</li>
<li>Per ring, fit the π⁰ peak over its mass against photon energy and fit a curve to it; apply it and repeat (two iterations for data, six for simulation).</li>
<li>Result: rings 2-21 within 0.2% of the π⁰ mass at all energies; the innermost and outermost rings needed more work. Simulation previously used one curve, fitted only between 20 and 100 cm.</li>
</ol>
<p>The mailing-list discussion of May 2020 adds three points. C. Gleason's one-curve fit excluded the three innermost and outermost rings, which left the π⁰ mass 1-2% low out to ring 10-11. M. Shepherd argued that a threshold-driven nonlinearity should be measured away from leakage, and that it should be stable over the years because it depends on glass attenuation and thresholds. I. Jaeglé wrote that it remained to be proven that one function and one set of parameters can serve all rings, and asked that gains and curve be iterated until both converge.</p>
<p>The figure compares the shape of the stored per-ring curves with the one curve in force for 2025-01. Each curve is divided by its own value at 2 GeV, so only the energy dependence is compared (the overall level sits in the gains). Only the rings that are still glass in 2025 are drawn.</p>

![PrimEx per-ring glass curves against the 2025-01 single curve, relative to 2 GeV](../../../assets/energy-fcal/FCAL-1-primex-ring-curves.png)

<p class="figcap">Method II curves from the collaboration's database for the three PrimEx-η phases, four ring groups between 50 and 120 cm, and the method I curve in force for 2025-01 (black). The change from 2 to 11 GeV is printed at the right of each curve. Database values only, no event data.</p>

<p class="reading">From 2 to 11 GeV the 2025-01 curve changes by −8.7%; the PrimEx ring curves between 50 and 105 cm change by −0.8% to −5.6%, and the outermost group (105-120 cm) by −2.3% to −10.2% depending on the phase. The rings bend differently at the same energy, by a few percent between 5 and 11 GeV. Caveats: the PrimEx periods had no crystal insert, other targets and triggers, and each curve also absorbs that period's gain convention.</p>
<p>What this means for our measurement (an interpretation): every far-ring pair has one photon in the outer glass ring (85-125 cm). If the outer glass bends with energy differently from the inner glass, as the PrimEx ring curves do, one curve times one level per ring cannot follow it, and the far-ring pairs drift from the close pairs with energy, as measured. A curve per ring can represent that; a radial position shift from the shower depth (the angle of incidence) could add to it and would need its own test.</p>

<h2>Other lead-glass calorimeters</h2>
<p>Lead glass has served many photon experiments, often with the same blocks: the GlueX glass came from Brookhaven's E852 and RadPhi, and COMPASS uses blocks from GAMS. The table lists what each found about the energy response and how it corrected it. The column "how read" says how sure the row is: <b>read</b> means the passage was read in the source; <b>summary</b> means a fetch tool's summary of the page was read; <b>snippet</b> means only a search result was seen because the source refused automated access.</p>
<div class="tablewrap"><table class="stack">
<thead><tr><th>Experiment</th><th>Correction</th><th>What it found, and why</th><th>Size</th><th>How read</th></tr></thead>
<tbody>
<tr><td data-l="Experiment">RadPhi lead-glass detector (Jefferson Lab Hall B, 4×4×45 cm blocks about 1 m from the target, angles up to 27°)</td><td data-l="Correction">First a power law in energy; in 2001 replaced by a light yield depending on angle and energy, and a shower-depth fit z = z<sub>0</sub> + X<sub>0</sub>[ln(E/E<sub>crit</sub>) + 3.0] with an angle term</td><td data-l="What it found, and why">Light grows faster than energy because the shower gets deeper (as ln E) and light is absorbed on its way to the photomultiplier; leakage out of the back works the other way and wins above about 20°. The correction is a strong function of angle. Fixing the depth, not the energy exponent, brought the π⁰ and η masses right.</td><td data-l="Size">Gains drop up to about 10% between 10° and 20°; uncorrected π⁰ peak 135, 142, 147 MeV for pairs below 3.5, 3.5-4.5, above 4.5 GeV</td><td data-l="How read">summary, equations read</td></tr>
<tr><td data-l="Experiment">GlueX forward calorimeter (2800 glass blocks)</td><td data-l="Correction">Empirical corrections that flatten the π⁰ mass against energy; readout threshold about 12 MeV per block</td><td data-l="What it found, and why">Energy-dependent nonlinearities in both calorimeters; radiation damage lowered the violet-light response about 10% in the two block layers around the beam hole, at the upstream end.</td><td data-l="Size">no numbers given</td><td data-l="How read">read</td></tr>
<tr><td data-l="Experiment">GlueX note (M. Kornicer, 2008)</td><td data-l="Correction">Simulation-based curve in the RadPhi form; shower depth X<sub>0</sub>[ln(E/E<sub>crit</sub>) + 1], E<sub>crit</sub> changed from RadPhi's 14 to 35 MeV</td><td data-l="What it found, and why">Simulation with 100 cm light attenuation and 5 MeV thresholds; no evidence that the curve depends on the angle in simulation.</td><td data-l="Size">resolution 5.5%/√E ⊕ 0.2%</td><td data-l="How read">read</td></tr>
<tr><td data-l="Experiment">GlueX and PrimEx-η (I. Jaeglé, 2020)</td><td data-l="Correction">Gains first, then one curve per ring (radius/5 cm): a polynomial in the slides; the reconstruction applies E<sub>c</sub>/(A − e<sup>−BE<sub>c</sub>+C</sup>) per ring group</td><td data-l="What it found, and why">One curve for all rings left ring-dependent π⁰ mass errors at the percent level needed by PrimEx.</td><td data-l="Size">rings 2-21 within 0.2% after two iterations</td><td data-l="How read">read</td></tr>
<tr><td data-l="Experiment">GlueX mailing lists (M. Shepherd, E. Chudakov, May 2020)</td><td data-l="Correction">Order of gain fit and energy curve</td><td data-l="What it found, and why">Outer blocks see softer π⁰ photons, so gain matching without the curve makes a false position dependence that later looks like ring dependence (Shepherd). Threshold losses belong to the cluster and fall roughly as 1/E²; channel thresholds scatter by about 5 MeV (Chudakov).</td><td data-l="Size">called small</td><td data-l="How read">read (Shepherd), summary (Chudakov)</td></tr>
<tr><td data-l="Experiment">PRad and PrimEx HyCal (glass part)</td><td data-l="Correction">A linear energy term per module</td><td data-l="What it found, and why">The glass gain depends on energy, the crystals' does not; attributed to the readout hardware.</td><td data-l="Size">up to about 30%</td><td data-l="How read">snippet</td></tr>
<tr><td data-l="Experiment">PHENIX lead-glass calorimeter (RHIC, 4×4×40 cm)</td><td data-l="Correction">Angle and nonlinearity correction from test beam and simulation</td><td data-l="What it found, and why">Lead glass depends more on energy and angle than the lead-scintillator sampling calorimeter.</td><td data-l="Size">factor 1.05 at 1 GeV, 0.975 at 10 GeV; 5% less energy at 20° than at normal incidence</td><td data-l="How read">read</td></tr>
<tr><td data-l="Experiment">WA98 LEDA (CERN SPS, 10 080 blocks)</td><td data-l="Correction">Nonlinearity from 3-20 GeV electrons; positions corrected for shower depth and non-projective geometry</td><td data-l="What it found, and why">Detector halves tilted so no photon is more than 9° off normal incidence.</td><td data-l="Size">5.5%/√E ⊕ 0.8%</td><td data-l="How read">read</td></tr>
<tr><td data-l="Experiment">HERMES (DESY, 9×9×50 cm blocks)</td><td data-l="Correction">No angle correction</td><td data-l="What it found, and why">Big blocks: cluster energy independent of position and angle within 1%.</td><td data-l="Size">linear within 1% over 1-30 GeV, except at 1 GeV</td><td data-l="How read">read</td></tr>
<tr><td data-l="Experiment">COMPASS ECAL1 and ECAL2 (CERN, GAMS blocks)</td><td data-l="Correction">A factor per block and per 2 GeV energy slice from π⁰ fits: a full block × energy table</td><td data-l="What it found, and why">Most blocks show a slight energy dependence, some photomultipliers saturate.</td><td data-l="Size">below 1 MeV residual up to 160 GeV</td><td data-l="How read">read</td></tr>
<tr><td data-l="Experiment">Hyperon-M LGD2 (IHEP Protvino)</td><td data-l="Correction">A polynomial in ln E minimising π⁰ mass deviations</td><td data-l="What it found, and why">Causes listed: depth growing as ln E with light attenuation, leakage, thresholds, photomultiplier and ADC response.</td><td data-l="Size">π⁰ mass drift with energy 1.17% → 0.19%, η 2.98% → 0.23%</td><td data-l="How read">read</td></tr>
<tr><td data-l="Experiment">E852, GAMS-2000/4000, NOMAD, OPAL</td><td data-l="Correction">E852 software has a photon nonlinearity mode; NOMAD tilted modules to study the angle</td><td data-l="What it found, and why">GAMS: shower maximum grows as ln E.</td><td data-l="Size">not retrieved</td><td data-l="How read">snippet</td></tr>
</tbody></table></div>
<p class="reading">Across experiments, lead glass needs a correction that depends on energy and on angle or position together, and the experiments that reached a few tenths of a percent (PrimEx-η, COMPASS, Hyperon-M) used one curve per ring or one factor per block and energy slice.</p>
<details class="explain"><summary>What the literature suggests for the far-ring gap (interpretations, to be tested)</summary>
<ol>
<li><b>Why one curve times one ring level cannot close it.</b> At fixed energies of both photons a true π⁰ has a fixed opening angle, so far-ring and close pairs differ mainly in orientation (along the radius or around it). A correction made of an energy curve times a ring factor, applied to each photon, is fitted to make each ring right and leaves no gap between orientations; a gap that stays means an effect where energy and position do not separate, or an effect on the pair.</li>
<li><b>Shower depth and the radial position.</b> At an angle the shower's light is made z(E)·tanθ further out than where the photon entered. An error in that depth shifts radial separations more than separations around a ring, and grows with ln E. A 1.5 MeV shift is 1.1% of the mass, which needs about a 1% error in the separation. RadPhi found the depth terms fixed its masses.</li>
<li><b>A response curve that changes with angle.</b> RadPhi and PHENIX find attenuation and leakage trade off differently at each angle; the PrimEx ring curves differ in shape (figure above).</li>
<li><b>Threshold losses on spread-out showers.</b> Slanted showers in the outer glass spread over more blocks near the threshold, a loss falling about as 1/E² that a ring constant cannot absorb.</li>
<li><b>Splitting of overlapping showers.</b> Slanted showers are stretched along the radius but split with a round profile, so radial pairs share energy differently.</li>
<li><b>A check that tells them apart.</b> At fixed energies of both photons, the π⁰ peak against the pair's orientation and against the energy ratio: depth and splitting effects depend on orientation, while ring-dependent response would be fixed by a curve per ring.</li>
</ol>
</details>

<h2>What this program tested on the glass</h2>
<p>Two kinds of glass corrections were fitted on the 97 fit runs and read on the 13 held-out runs: one energy factor alone, then one energy factor times one level per glass ring (rings at 46-55-65-85-125 cm from the beam). The questions below follow the order in which they were asked.</p>
<h3>Can one correction hold both the glass Compton and the glass π⁰?</h3>
<p>In the glass the problem runs the other way from the crystals. Glass Compton photons (7-10 GeV, in the glass next to the insert) read 0.914 of their predicted energy; glass π⁰ pairs (0.5-4 GeV, mostly in the outer glass) read 136.1-137.9 MeV. A correction must raise the first by 9% and lower the second by 1-2%.</p>

![piecewise glass factor on held-out runs](../../../assets/energy-fcal/CAL14-24-glass.png)

<p class="figcap">A glass energy factor fitted on the fit runs, read on the 13 held-out runs. Top: glass and crystal-glass border Compton. Middle: π⁰ of glass pairs against the lower photon's energy. Bottom: η peak of the same events (never a fit input; 98.6% of pairs have a glass photon). Collaboration's reconstruction, run bootstrap 50.</p>

<p class="reading">The factor brings the glass Compton to 0.996 and the border Compton from 0.972 to 0.996, and narrows the η by 4%, but the glass π⁰ still rises from 135.5 to 137.0 MeV: it missed its pass line (within 1 MeV in every bin) and was not put in use.</p>
<p>The next candidates added one level per glass ring (by distance from the beam) to the energy factor, fitted on the fit runs with clean π⁰ events (both photons below 3 GeV).</p>

![glass ring levels and energy dependence](../../../assets/energy-fcal/CAL14-34-glass-clean-summary.png)

<p class="figcap">Left: π⁰ of same-ring glass pairs by ring; rings with fewer than 1 000 pairs (x) are not used. Right: clean pairs by the lower photon's energy, glass with the energy factor only, glass with ring levels, and crystals. 13 held-out runs, run bootstrap 50.</p>

<p class="reading">The ring levels bring the three well-filled rings within 0.19 MeV of each other (energy factor alone: 1.65 MeV), but the glass π⁰ still rises 1.3-1.5 MeV from 0.5 to 3 GeV, and that rise is already present on the fit runs.</p>

![clean pi0 spectra per energy bin, glass and crystals](../../../assets/energy-fcal/CAL14-36-clean-bins.png)

<p class="figcap">Clean π⁰ spectra per bin of the lower photon's energy on the 13 held-out runs, glass (two candidates) and crystals, with fits. About 16 000 glass pairs per bin; the crystal 0.5-0.75 GeV bin has 837 pairs and is shown as counts only.</p>

<p class="reading">With the best candidate the glass sits +0.88 MeV above the crystals at 2-3 GeV (paired run-bootstrap error 0.25 MeV; line 0.8) and rises 0.96 ± 0.15 MeV relative to the crystals from 0.75-1 GeV to 2-3 GeV (line 0.6). You decided the glass stays as today until a candidate passes.</p>
<h3>What does the π⁰ probe see that the glass fit does not?</h3>
<p>The best glass candidate leaves the glass π⁰ rising about 0.74 MeV against the crystals from photons of 0.75-1 GeV to photons of 2-3 GeV, on the fit runs as on the held-out runs. The probe that shows this and the fit that builds the correction look at the pairs differently: the fit uses only pairs whose two photons sit in the same or neighbouring radius rings (glass rings at 46-55-65-85-125 cm), only cells with at least 300 pairs, and fits each cell's peak in 100-170 MeV; the probe sums all pairs by the lower photon's energy and fits in 70-200 MeV. The figure takes those differences away one at a time.</p>

![glass minus crystals by lower photon energy for five steps from the probe to the fit](../../../assets/energy-fcal/CAL14-46-probe-vs-fit.png)

<p class="figcap">97 fit runs, best glass candidate applied per photon, crystals as in use. Each panel one step from the probe (left) to the fit's own view (right); the rise from 0.75-1 to 2-3 GeV and its change from the previous panel are printed. Errors from resampling the runs.</p>

<p class="reading">Removing the pairs whose rings do not touch (31% of the glass pairs) takes the rise from 0.74 ± 0.08 to 0.28 ± 0.08 MeV (change −0.46 ± 0.05); the cell threshold, the peak window and per-cell peaks change nothing (within 0.03). So the rise sits in the far-ring pairs the fit never saw. A curve refitted with all ring pairs met its line on the fit runs (rise 0.39 MeV), though it fits poorly (χ² per degree of freedom 3.3), which may mean the far-ring pairs carry an effect that an energy correction cannot represent. Its one reading on the held-out runs follows.</p>
<h3>Does the curve fitted with all ring pairs hold on the held-out runs?</h3>
<p>The lines were written before the fit: on the 13 held-out runs, glass minus crystals within 0.8 MeV in every bin from 0.75 to 3 GeV, the glass Compton within 0.3% of the previous candidate's overall and per ring, the η within 1 MeV and no more than 2% wider, the same-ring π⁰ within 0.7 MeV of 134.98 with a spread of at most 0.8 MeV, and no glass width more than 2% wider. The first figure shows the spectra and fits behind the probe, the second the probe against its line for the previous candidate and the new one.</p>

![clean pi0 spectra per energy bin, previous glass candidate, new glass curve, crystals](../../../assets/energy-fcal/CAL14-47-clean-bins-M6.png)

<p class="figcap">Clean π⁰ spectra summed over the 13 held-out runs, per bin of the lower photon's energy (2-3 GeV on the left). Top: glass with the previous candidate; middle: glass with the curve fitted on all ring pairs; bottom: crystals as in use (two crystal fits are flagged by the minimiser and are used only as counts or, at 0.75-1 GeV, quoted as flagged). Fit: Gaussian plus quadratic background.</p>

![glass minus crystals per energy bin for the previous and the new glass curve, with the 0.8 MeV line](../../../assets/energy-fcal/CAL14-48-glass-m6-line2.png)

<p class="figcap">Glass π⁰ peak minus crystal π⁰ peak on the 13 held-out runs, by the lower photon's energy. Left: previous candidate (fitted with touching ring pairs only); right: the curve fitted with all ring pairs. Green band: the written line, ±0.8 MeV. Errors: paired run bootstrap (200 draws; glass and crystals from the same resampled runs).</p>

<p class="reading">All lines are met: glass minus crystals +0.11 / +0.03 / +0.13 / +0.63 MeV (the 0.75-1 GeV value rests on a flagged crystal fit), glass Compton +0.001% overall and within 0.07% per ring, η 548.62 → 548.10 MeV, same-ring π⁰ spread 0.23 MeV, no width wider by more than 0.24%. The same change moved glass minus crystals at 2-3 GeV by −0.17 MeV on the fit runs and −0.25 MeV on the held-out runs. Whether that is an energy correction is the next question.</p>
<h3>Is the new curve an energy correction, or does it absorb an effect of the opening angle?</h3>
<p>An energy correction acts on each photon by its energy alone. If the remaining rise were an energy effect, a better curve would flatten close pairs (both photons in the same or neighbouring glass rings) and far-ring pairs (photons in rings that do not touch) alike. If the rise belonged to the far-ring pairs as such, the two classes would stay apart at the same photon energies, whatever the curve. The test was written before it ran and uses the 97 fit runs only.</p>

![glass minus crystals for touching and non-touching ring pairs, previous and new glass curve](../../../assets/energy-fcal/CAL14-49-angle-test.png)

<p class="figcap">97 fit runs. Glass π⁰ peak minus crystal π⁰ peak by the lower photon's energy, for pairs whose two photons sit in the same or neighbouring glass rings (left, 69% of pairs) and for the rest (right, 31%), with the previous glass candidate (top) and the curve fitted with all ring pairs (bottom). The rise from 0.75-1 to 2-3 GeV is printed on each panel. Errors from resampling the runs.</p>

<p class="reading">The two classes stay apart: at the same lower-photon energies the far-ring pairs rise 1.56 ± 0.10 MeV more than the close pairs with the new curve, 1.59 ± 0.11 with the previous one. The new curve lowers both classes by about the same amount (−0.35 and −0.38 MeV in the rise); the close pairs, nearly flat before (+0.28), now fall (−0.07), and only their weighted sum looks flatter. The rule written before the test calls this an angle effect absorbed into the energy curve; the next test corrects that name. The new curve is not recommended; the glass stays as today.</p>
<h3>Is the gap only the higher photon's energy?</h3>
<p>Binning by the lower photon leaves the higher photon free, and the two classes might hold different higher-photon energies. Two outside reviewers (Codex and Antigravity, shown numbers only) proposed comparing the classes at matched energies of both photons. The rule was written before: if the gap's rise fell within 2 standard deviations of zero, the reading above would be withdrawn. 97 fit runs; for each pair of energy bins with at least 300 pairs in each class, the far-ring peak minus the close-pair peak, then averaged per lower-photon bin.</p>
<div class="tablewrap"><table><tr><th>Lower photon (GeV)</th><th>0.5-0.75</th><th>0.75-1</th><th>1-1.5</th><th>1.5-2</th><th>2-3</th><th>Rise 0.75-1 → 2-3</th></tr><tr><td>Previous glass curve</td><td>−0.49 ± 0.13</td><td>−0.60 ± 0.11</td><td>−0.17 ± 0.07</td><td>+0.50 ± 0.06</td><td>+0.87 ± 0.06</td><td>1.47 ± 0.14</td></tr><tr><td>Curve fitted with all pairs</td><td>−0.57 ± 0.13</td><td>−0.60 ± 0.12</td><td>−0.22 ± 0.07</td><td>+0.50 ± 0.06</td><td>+0.90 ± 0.07</td><td>1.51 ± 0.15</td></tr></table></div>
<p class="small">Far-ring minus close-pair π⁰ peak in MeV at matched energies of both photons. Errors from 30 run resamplings. Cells where both photons are in the same bin, alone: rise 0.81 ± 0.76 MeV, too few far-ring pairs (about 970 at 0.75-1 GeV) to decide.</p>
<p class="reading">The gap stays at matched energies, 10 standard deviations from zero, so it is not the higher photon's energy, and the new curve stays not recommended. At fixed energies of both photons the π⁰ mass fixes the opening angle, so the two classes have nearly the same opening angle (far-ring pairs are 26-36% of every cell): the difference is where the two photons sit, across rings that do not touch. Possible causes (interpretations): a response that depends on the ring in a way one level per ring cannot follow, a radial position shift from the shower depth in the glass, or leakage at ring borders.</p>
<h3>Is the gap between fit runs and held-out runs a fitting artefact?</h3>

![glass minus crystals by groups of runs](../../../assets/energy-fcal/CAL14-37-gap-by-run.png)

<p class="figcap">Glass, crystals and their difference at 2-3 GeV for groups of three fit runs per run range, with one held-out group per range.</p>

<p class="reading">No: fits read on the half of the runs they did not see give the same result as on their own runs (difference +0.06 and −0.10 MeV). Glass minus crystals moves with the run range (+0.23, +0.34, +0.52, +0.89 MeV) and between groups of three runs by 0.55 MeV against 0.14 MeV errors, so the gap is run-to-run movement.</p>

<h2>Limits and open questions</h2>
<ul>
<li><b>The far-ring gap is not explained.</b> Measured: 1.51 ± 0.15 MeV at matched energies (97 fit runs). Candidates (interpretations): a ring-dependent energy response (as in the PrimEx per-ring curves), a radial position shift from the shower depth at the angle of incidence, leakage at the inner and outer edges, and a false radius dependence put into the block gains by the π⁰ gain fit.</li>
<li><b>The PrimEx curves are not ours.</b> They were fitted for other run periods, without the crystal insert, with different targets; they show the size and kind of ring dependence, not values for 2025-01.</li>
<li><b>Glass Compton covers one region.</b> Glass Compton photons (7-10.4 GeV) land only next to the insert (46-75 cm); the outer glass at high energy is constrained only by the π⁰.</li>
<li><b>Held-out runs are being used up.</b> 18 readings of the 13 held-out runs so far, six of them glass candidates. A per-ring candidate would be tested on the fit runs first.</li>
</ul>

<details><summary>For experts: figures not shown above, and sources</summary>
<h3>Figures not shown above</h3>

![glass clean spectra by ring](../../../assets/energy-fcal/CAL14-33-glass-ring-clean-spectra.png)

<p class="figcap">Clean π⁰ spectra of same-ring glass pairs by ring, the glass candidates, 13 held-out runs.</p>

![glass checks](../../../assets/energy-fcal/CAL14-35-glass-checks.png)

<p class="figcap">Checks of the glass rise: on the fit runs the glass rise is 1.03 MeV (energy factor) and 1.36 MeV (ring levels), so it is in the fit's target and does not come from the held-out runs; the crystals read up to +0.33 MeV on the fit runs and 0.1-0.3 MeV more on the held-out runs.</p>

<h3>Sources</h3>
<ul>
<li>I. Jaeglé, FCAL energy calibration, for GlueX and PrimEx-D, 30 April 2020: <a href="https://halldweb.jlab.org/wiki/images/3/32/Primexd-igal-jaegle-30042020.pdf">halldweb.jlab.org slides</a> (read for this page).</li>
<li>Mailing lists, May 2020: <a href="https://mailman.jlab.org/pipermail/halld-cal/2020-May/001658.html">halld-cal: FCAL non-linear correction</a> (I. Jaeglé, logbook entry 3810625), <a href="https://mailman.jlab.org/pipermail/halld-cal/2020-May/001646.html">halld-cal: FCAL calibration follow-up</a> (M. Shepherd on gain balancing and stability), <a href="https://mailman.jlab.org/pipermail/primexd/2020-May/000776.html">primexd: C. Gleason and M. Shepherd on fiducial cuts and leakage</a>.</li>
<li>M. Kornicer, Non-linear photon energy corrections in the FCAL, GlueX note, 15 July 2008: <a href="https://halldweb1.jlab.org/wiki/images/8/8b/Nonlin.pdf">halldweb1.jlab.org</a> (read for this page).</li>
<li>I. Jaeglé, FCAL energy calibration (LED gain monitoring), 19 January 2023: <a href="https://wiki.jlab.org/epsciwiki/images/c/c4/Primexd-igal-jaegle-190102023.pdf">wiki.jlab.org</a> (read; about gain stability, not the energy curve).</li>
<li>Other lead-glass calorimeters (survey of 14 December 2026; how each was read is in the table): GlueX detector paper, <a href="https://arxiv.org/abs/2005.14272">arXiv:2005.14272</a>; GlueX FCAL beam test, <a href="https://arxiv.org/abs/1304.4999">arXiv:1304.4999</a>; RadPhi notes, <a href="https://zeus.phys.uconn.edu/radphi/note2001-201/report/report.html">note 2001-201</a>, <a href="https://zeus.phys.uconn.edu/radphi/lincor-2-2001">nonlinearity and depth correction</a>, <a href="https://zeus.phys.uconn.edu/radphi/calibration/lgd.shtml">LGD calibration</a>, and R. T. Jones et al., NIM A 566 (2006) 366, <a href="https://doi.org/10.1016/j.nima.2006.07.061">doi:10.1016/j.nima.2006.07.061</a> (not read); E. Chudakov, <a href="https://mailman.jlab.org/pipermail/primexd/2020-May/000774.html">primexd, May 2020</a>; M. Shepherd, <a href="https://mailman.jlab.org/pipermail/halld-cal/2020-May/001647.html">halld-cal 001647</a>; PHENIX, <a href="https://arxiv.org/abs/nucl-ex/0611006">arXiv:nucl-ex/0611006</a> and NIM A 499 (2003) 521, <a href="https://doi.org/10.1016/S0168-9002(02)01954-X">doi</a> (not read); WA98, <a href="https://arxiv.org/abs/nucl-ex/0006007">arXiv:nucl-ex/0006007</a>; HERMES, <a href="https://arxiv.org/abs/hep-ex/9810004">arXiv:hep-ex/9810004</a>; COMPASS, <a href="https://arxiv.org/abs/1410.1797">arXiv:1410.1797</a>; Hyperon-M, <a href="https://arxiv.org/abs/1102.3649">arXiv:1102.3649</a>; Hall C, <a href="https://arxiv.org/abs/1204.6413">arXiv:1204.6413</a>, <a href="https://arxiv.org/abs/1707.07750">arXiv:1707.07750</a>; NOMAD, NIM A 387 (1997) 352, and E852, NIM A 387 (1997) 377 (not retrieved).</li>

<li>Reconstruction: halld_recon master <span class="ref">72854dd6a</span>, <span class="ref">src/libraries/FCAL/DFCALShower_factory.cc</span>: method choice from <span class="ref">/FCAL/nonlinear_correction_type</span> (lines 180-217), ring number radius/5 cm (line 372), methods II, III, I and CPP (lines 551-660), shower depth from <span class="ref">/FCAL/depth_correction_params</span>.</li>
<li>Database: workstation copy <span class="ref">/data/halld-goes-brrr/farm/copies/ccdb/ccdb.sqlite</span>, default variation: <span class="ref">/FCAL/nonlinear_correction_type</span> per run period (0 for 130000-139999, entry 2025-07-30), <span class="ref">/FCAL/energy_dependence_correction_vs_ring</span> (runs 61321-61956, 81331-81716, 110637-112001, latest entry; earlier entries from 110476), <span class="ref">/FCAL/nonlinear_correction</span>, <span class="ref">/FCAL/nonlinear_correction_cpp</span>, <span class="ref">/FCAL/shower_calib_piecewise</span>.</li>
<li>Records: decisions EC-D-439 and its notes; expectations 23, 25 and 26 in <span class="ref">space-ecal/phase14-calib/glass/</span>; outside readings <span class="ref">internal/decisions/EC-D-439/outside/</span>; PrimEx curves <span class="ref">internal/phase14-calib/glass/primex/fcal-ring-methods.yaml</span>.</li>
<li>Scripts (<span class="ref">scripts/ecal/</span>): 1116 (CAL14-24), 1117 (glass ring fits), 1137 (CAL14-36, -47), 1139 (paired bootstrap), 1140 (CAL14-37), 1160 (CAL14-46), 1163 (CAL14-48), 1165 (factor ratio), 1166 (CAL14-49), 1167 (matched energies), 1169 (FCAL-1).</li>
</ul>
</details>

</div>
