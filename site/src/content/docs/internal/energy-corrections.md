---
title: "Energy corrections: Default and Somov"
description: "Real data: the crystal energy correction in use and the switched-off Somov correction, checked with Compton scattering and the π⁰ peak, with and without the block tables."
tableOfContents:
  maxHeadingLevel: 3
---


*The program's report of 11 December 2026 for the ECAL experts, carried here as it stood. The block tables are those of the page on block calibration.*

*Note, 18 December:* since 15 December the collaboration's default crystal correction is A. Somov's updated form (SomovNew), read from `/ECAL/E_correction_parms1` without any setting. The held-out comparison and the low-energy Compton question were done later (pages [Crystal energy corrections](../energy-ecal/) and [Low-energy Compton scattering](../low-energy-compton/)); the photon-finding efficiency figures were produced and wait for review. The constants listed as in force are those of the program's August database copy; the live database has a different glass curve, and the calibration is being rebuilt on it since 17 December.

<style>
.sl-markdown-content .r-energy-corrections {
  --bg: #f5f7f9;
  --surface: #ffffff;
  --fg: #17212b;
  --muted: #55626f;
  --rule: #d5dce3;
  --default: #1f5fa8;
  --somov: #c2410c;
  --warn-bg: #fbeaea;
  --warn-fg: #8f1d1d;
  --answer-bg: #e8eef5;
  --f-display: "IBM Plex Sans Condensed", "Arial Narrow", system-ui, sans-serif;
  --f-body: "IBM Plex Sans", system-ui, -apple-system, "Segoe UI", sans-serif;
  --f-mono: "IBM Plex Mono", ui-monospace, "SFMono-Regular", Menlo, monospace}
:root[data-theme="dark"] .sl-markdown-content .r-energy-corrections {
  --bg: #11171d; --surface: #1a222a; --fg: #e3e9ef; --muted: #9aa7b3; --rule: #2e3943;
  --default: #79aee8; --somov: #f08a55; --warn-bg: #3a1a1a; --warn-fg: #f3b4b4; --answer-bg: #1c2733}
.sl-markdown-content .r-energy-corrections { display: flex; flex-direction: column; gap: 1.1rem}
.sl-markdown-content .r-energy-corrections p, .sl-markdown-content .r-energy-corrections ul, .sl-markdown-content .r-energy-corrections ol {margin: 0;}
.sl-markdown-content .r-energy-corrections ul, .sl-markdown-content .r-energy-corrections ol {padding-left: 1.3rem; display: flex; flex-direction: column; gap: 0.35rem;}
.sl-markdown-content .r-energy-corrections .sub {color: var(--muted); font-size: 0.95rem;}
.sl-markdown-content .r-energy-corrections .eyebrow {font-family: var(--f-mono); font-size: 0.78rem; letter-spacing: 0.06em; text-transform: uppercase; color: var(--muted);}
.sl-markdown-content .r-energy-corrections .answer {background: var(--answer-bg); border-radius: 6px; padding: 1rem 1.2rem; display: flex; flex-direction: column; gap: 0.6rem;}
.sl-markdown-content .r-energy-corrections .answer ul {gap: 0.5rem;}
.sl-markdown-content .r-energy-corrections .d {color: var(--default); font-weight: 600;}
.sl-markdown-content .r-energy-corrections .s {color: var(--somov); font-weight: 600;}
.sl-markdown-content .r-energy-corrections .num, .sl-markdown-content .r-energy-corrections td, .sl-markdown-content .r-energy-corrections th {font-variant-numeric: tabular-nums;}
.sl-markdown-content .r-energy-corrections code, .sl-markdown-content .r-energy-corrections .mono {font-family: var(--f-mono); font-size: 0.86em;}
.sl-markdown-content .r-energy-corrections figure {margin: 0.3rem 0; display: flex; flex-direction: column; gap: 0.5rem;}
.sl-markdown-content .r-energy-corrections figure .plate {background: #ffffff; border: 1px solid var(--rule); border-radius: 4px; padding: 6px;}
.sl-markdown-content .r-energy-corrections figure img {display: block; width: 100%; height: auto;}
.sl-markdown-content .r-energy-corrections figcaption {font-size: 0.9rem; color: var(--muted); line-height: 1.5;}
.sl-markdown-content .r-energy-corrections figcaption b {color: var(--fg);}
.sl-markdown-content .r-energy-corrections .reading {border-left: 3px solid var(--rule); padding-left: 0.8rem;}
.sl-markdown-content .r-energy-corrections .tablewrap {overflow-x: auto; border: 1px solid var(--rule); border-radius: 4px; background: var(--surface);}
.sl-markdown-content .r-energy-corrections table {border-collapse: collapse; width: 100%; font-size: 0.9rem; min-width: 34rem;}
.sl-markdown-content .r-energy-corrections th, .sl-markdown-content .r-energy-corrections td {padding: 0.45rem 0.6rem; text-align: right; border-bottom: 1px solid var(--rule); vertical-align: top;}
.sl-markdown-content .r-energy-corrections th:first-child, .sl-markdown-content .r-energy-corrections td:first-child {text-align: left;}
.sl-markdown-content .r-energy-corrections thead th {font-weight: 600; font-size: 0.82rem; color: var(--muted);}
.sl-markdown-content .r-energy-corrections tbody tr:last-child td {border-bottom: 0;}
.sl-markdown-content .r-energy-corrections .diagram {overflow-x: auto; background: var(--surface); border: 1px solid var(--rule); border-radius: 4px; padding: 0.6rem;}
.sl-markdown-content .r-energy-corrections .diagram svg {display: block; min-width: 600px; width: 100%; height: auto;}
.sl-markdown-content .r-energy-corrections .diagram text {font-family: var(--f-body); fill: var(--fg);}
.sl-markdown-content .r-energy-corrections .diagram .box {fill: var(--bg); stroke: var(--rule);}
.sl-markdown-content .r-energy-corrections .diagram .arrow {stroke: var(--muted); fill: none;}
.sl-markdown-content .r-energy-corrections .diagram .ah {fill: var(--muted);}
.sl-markdown-content .r-energy-corrections .diagram .sm {fill: var(--muted); font-size: 12px;}
.sl-markdown-content .r-energy-corrections details {border: 1px solid var(--rule); border-radius: 4px; background: var(--surface); padding: 0.6rem 0.9rem;}
.sl-markdown-content .r-energy-corrections details[open] {padding-bottom: 0.9rem;}
.sl-markdown-content .r-energy-corrections summary {cursor: pointer; font-weight: 600;}
.sl-markdown-content .r-energy-corrections summary:focus-visible {outline: 2px solid var(--default); outline-offset: 2px;}
.sl-markdown-content .r-energy-corrections details > *:not(summary) {margin-top: 0.6rem;}
.sl-markdown-content .r-energy-corrections dl {display: grid; grid-template-columns: minmax(7rem, max-content) 1fr; gap: 0.35rem 1rem; margin: 0;}
.sl-markdown-content .r-energy-corrections dt {font-weight: 600;}
.sl-markdown-content .r-energy-corrections dd {margin: 0; min-width: 0;}
@media (max-width: 520px) {
.sl-markdown-content .r-energy-corrections dl {grid-template-columns: 1fr;}
.sl-markdown-content .r-energy-corrections dd {margin-bottom: 0.4rem;}
}
</style>

<div class="report r-energy-corrections">

<section aria-label="The answer" class="answer">
<p><b>The question.</b> The collaboration's code holds a second crystal energy correction, called here the <span class="s">Somov correction</span>, switched off by default. Does it remove the strong energy dependence that the <span class="d">Default correction</span> leaves, with and without our per-block calibration tables?</p>
<ul>
<li><b>For soft photons it does.</b> The π⁰ → γγ peak in the crystals is flat with the Somov correction and our block tables: 138.1–138.4 MeV for photons of 1.2–4.9 GeV. With the Default correction and the same tables it climbs from 133.9 ± 0.1 to 137.6 ± 0.01 MeV over the same range. The Somov energies remove the rise, so it is mostly an energy-scale effect; we had attributed it to the photons' opening angle.</li>
<li><b>The overall level is still high.</b> The flat peak sits 2.3% above the π⁰ mass (134.98 MeV). From 0.7 to 5 GeV our data-driven correction matches the Somov shape within 0.4% once one common factor of 0.976 is applied.</li>
<li><b>At high energy it is not enough.</b> For Compton photons at 8–11 GeV the Somov correction lowers the crystal response by 0.6–1.2%. With tables the response still falls from 1.016 to 1.005 across 8 to 11.2 GeV, and the data ask for 0.6–1.9% more than the Somov correction gives above 7.5 GeV.</li>
<li><b>Our block tables barely smooth the picture.</b> They tilt the Compton response by about −1% across 8–11 GeV for both corrections, and with the Default correction they shrink the π⁰ rise only from 4.9 to 3.6 MeV. Tables refitted on Somov energies change Compton by at most 0.05% and π⁰ by at most 0.02 MeV.</li>
<li><b>The lead glass is unchanged.</b> The Somov correction acts on crystals only, and the glass Compton response stays near 0.92 → 0.89 (8 → 10.4 GeV).</li>
</ul>
<p><b>Not yet known.</b> The resolution on the 13 comparison runs with the Somov correction has not been measured. The data-driven curve has no uncertainty yet (no run bootstrap). A per-hit effect (CAL14-4) shows that no shower-energy-only correction can be the whole answer; separating it needs simulation. The photon-finding efficiency figures are still being produced.</p>
</section>

## The idea

A photon entering the calorimeter makes a shower that spreads over several blocks. The reconstruction adds up the energy seen in each block of the cluster. That sum, called *E*<sub>c</sub> here, is smaller than the photon's energy and not by a fixed fraction: blocks whose signal falls under the readout threshold are dropped, and part of the shower leaks out. A **nonlinearity correction** is a function *E* = *F*(*E*<sub>c</sub>) that turns the sum into the photon's energy. If *F* has the wrong shape, soft and hard photons come out with different scales.

The <span class="d">Default correction</span> (type 1) was fitted to data. The <span class="s">Somov correction</span> (type 2) is the shape that the GEANT simulation gives for a 6-count flash-ADC threshold, with no electronics model beyond that threshold. Our block tables then multiply each shower by a per-block factor from the Phase 13 calibration.

<div aria-label="Chain from crystal signals to photon energy: per-block gains, summed cluster energy, nonlinearity correction Default or Somov, block table, photon energy" class="diagram" role="img">
<svg viewbox="0 0 760 150" xmlns="http://www.w3.org/2000/svg">
<defs><marker id="m" markerheight="7" markerwidth="7" orient="auto" refx="9" refy="5" viewbox="0 0 10 10"><path class="ah" d="M0,0 L10,5 L0,10 z"></path></marker></defs>
<rect class="box" height="64" rx="4" width="122" x="6" y="30"></rect>
<text font-size="14" text-anchor="middle" x="67" y="56">block signals</text>
<text class="sm" text-anchor="middle" x="67" y="76">× per-block gain</text>
<path class="arrow" d="M128,62 L160,62" marker-end="url(#m)"></path>
<rect class="box" height="64" rx="4" width="128" x="162" y="30"></rect>
<text font-size="14" text-anchor="middle" x="226" y="56">sum over cluster</text>
<text class="sm" text-anchor="middle" x="226" y="76">E_c</text>
<path class="arrow" d="M290,62 L322,62" marker-end="url(#m)"></path>
<rect class="box" height="110" rx="4" width="196" x="324" y="8"></rect>
<text font-size="14" text-anchor="middle" x="422" y="30">nonlinearity correction</text>
<text font-size="13" style="fill:var(--default);font-weight:600" text-anchor="middle" x="422" y="58">Default: p₁E_c + p₂/√E_c + p₃/E_c</text>
<text font-size="13" style="fill:var(--somov);font-weight:600" text-anchor="middle" x="422" y="86">Somov: p₁E_c + p₂√E_c + p₃/E_c</text>
<text class="sm" text-anchor="middle" x="422" y="108">one or the other, per shower</text>
<path class="arrow" d="M520,62 L552,62" marker-end="url(#m)"></path>
<rect class="box" height="64" rx="4" width="110" x="554" y="30"></rect>
<text font-size="14" text-anchor="middle" x="609" y="56">block table</text>
<text class="sm" text-anchor="middle" x="609" y="76">on or off</text>
<path class="arrow" d="M664,62 L696,62" marker-end="url(#m)"></path>
<text font-size="14" font-weight="600" x="702" y="58">E</text>
<text class="sm" x="702" y="76">photon</text>
<text class="sm" text-anchor="middle" x="380" y="142">2 corrections × 2 table settings = the four versions compared below (plus tables refitted on Somov)</text>
</svg>
</div>

Two kinds of events check the scale, each in its own energy range.

- **Compton scattering**, γp → γp, a beam photon bouncing off a proton. The tagger gives the beam photon's energy, and the recoil proton is measured, so the scattered photon's energy can be predicted (*E*<sub>miss</sub>, known to 0.1–0.2%) without the calorimeter. The ratio measured / predicted should be 1. These photons have 8–11.6 GeV.
- **The π⁰ → γγ peak.** The two photons' energies and opening angle give their pair mass, which should peak at 134.98 MeV. These photons have 0.5–5 GeV.

## Results

### Four versions compared

Each row is one version of the shower energy, applied to the same events. Compton columns give measured / predicted energy (median, statistical error in the last digit about ±0.0002). π⁰ columns give the peak position for pairs whose two photons fall in the same energy bin, both in the crystals.

<div class="tablewrap">
<table>
<thead><tr><th>version</th><th>crystal Compton<br/>8.0 GeV</th><th>crystal Compton<br/>11.2 GeV</th><th>π⁰ peak, photons<br/>1.22 GeV (MeV)</th><th>π⁰ peak, photons<br/>4.90 GeV (MeV)</th><th>glass Compton<br/>8.0 → 10.4 GeV</th></tr></thead>
<tbody>
<tr><td><span class="d">Default</span>, no table</td><td>1.0177</td><td>1.0218</td><td>133.15 ± 0.11</td><td>138.05 ± 0.01</td><td>0.921 → 0.892</td></tr>
<tr><td><span class="d">Default</span>, block tables in use</td><td>1.0233</td><td>1.0172</td><td>133.95 ± 0.10</td><td>137.59 ± 0.01</td><td>0.925 → 0.893</td></tr>
<tr><td><span class="s">Somov</span>, no table</td><td>1.0111</td><td>1.0097</td><td>137.06 ± 0.13</td><td>138.57 ± 0.01</td><td>0.921 → 0.892</td></tr>
<tr><td><span class="s">Somov</span>, block tables in use</td><td>1.0166</td><td>1.0051</td><td>138.13 ± 0.11</td><td>138.13 ± 0.01</td><td>0.925 → 0.893</td></tr>
<tr><td><span class="s">Somov</span>, tables refitted on Somov</td><td>1.0163</td><td>1.0056</td><td>138.13 ± 0.11</td><td>138.14 ± 0.01</td><td>0.924 → 0.893</td></tr>
</tbody>
</table>
</div>

Reading: the Somov correction moves the π⁰ at 1.22 GeV up by 4 MeV and the Compton at 8–11 GeV down by 0.6–1.2%. The tables refitted on Somov energies agree with today's tables within 0.0005 in Compton and 0.02 MeV in the π⁰.

### π⁰ peak and photon energy

If the energy scale were right at every energy, the π⁰ peak would sit at the same mass whatever the photons' energy. The figure bins pairs by the energy of each photon (both photons in the same bin) and fits the peak in each bin. Left: without block tables; right: with them. The horizontal line is the π⁰ mass.

![CAL14-2: pi0 peak position against photon energy in the crystals; Somov flat near 138 MeV with tables, Default rising from 133.9 to 137.6 MeV](../../../assets/energy-corrections/CAL14-2-pi0-crystals.png)

<p class="figcap"><b>CAL14-2 (version 2).</b> Real data: 97 runs of the 2025-01 run period, events with one proton and exactly two photons, both in the crystals. Each point is a fitted peak position with its statistical error (often smaller than the marker); pairs per bin go from about 2 000 at 1.22 GeV to about 237 000 at 4.90 GeV. Blue circles: Default; orange squares: Somov. Limit: the pair mass also depends on the opening angle; this figure cannot separate a position bias from an energy bias, only show that the Somov energies remove the trend.</p>

Reading: with the Somov correction and the tables the peak stays within 138.1–138.4 MeV from 1.2 to 4.9 GeV; with the Default correction it rises by 3.6 MeV (2.7%).

### Compton photons at 8-11 GeV

Each point is the median of measured / predicted energy for crystal photons in a 0.4 GeV bin of predicted energy. A correct scale gives 1 at every energy (black line).

![CAL14-1: crystal Compton measured over predicted energy, 8 to 11.2 GeV; Somov about 1% lower than Default; with tables both fall by about 1% across the range](../../../assets/energy-corrections/CAL14-1-compton-crystals.png)

<p class="figcap"><b>CAL14-1 (version 2).</b> Real data: the same 97 runs; γp → γp with beam photons of at least 8 GeV, accidental beam photons subtracted (out-of-time weight −1/6); about 341 000 weighted crystal photons. Errors are statistical (±0.0001–0.0003). Right panel, orange: tables refitted on Somov energies. Limit: the crystal region only (the crystal-glass boundary and the inner edge are separate regions); the glass is in the table above.</p>

Reading: the Somov correction brings the crystal Compton from about 1.02 down to about 1.01. With tables it falls from 1.016 at 8 GeV to 1.005 at 11.2 GeV, a 1.1% slope that neither correction removes.

### Data-driven correction shape

We also fitted, from these same runs, the factor the Default energies need so that Compton gives 1 and the π⁰ gives its mass, as a smooth curve in ln *E* with 8 knots from 0.35 to 11.5 GeV. Top: the two correction functions. Bottom: our fitted factor divided by 0.976 (black dots), and the ratio Somov / Default for the same summed energy (orange line). If the Somov shape were exactly right, the dots would lie on the line.

![CAL14-3: the two correction functions and the data-driven factor compared with Somov over Default; agreement 0.7 to 5 GeV, data above Somov at high energy](../../../assets/energy-corrections/CAL14-3-forms.png)

<p class="figcap"><b>CAL14-3 (version 2).</b> Real data, same 97 runs. The fit used 71 observations (Compton bins, and π⁰ bins with both photons at 0.5–3 GeV) with χ²/observation 4.8; Compton errors floored at 0.001, π⁰ at 0.2 MeV. Limits: no uncertainty band (the run bootstrap was not run); the point at 0.35 GeV rests on few pairs; the common factor 0.976 is fitted, not predicted.</p>

Reading: from 0.7 to 5 GeV the data follow the Somov shape within 0.4%. At 7.5, 9.5 and 11.5 GeV the data ask for 0.6%, 1.2% and 1.9% more than Somov gives.

### Response and the largest block's share

Both corrections depend only on the summed energy of the shower. If that were the whole story, photons of the same energy would read the same however the energy is shared among the blocks. The figure sorts Compton photons by the largest block's share of the shower energy (a shower centred on one block has a large share; one hitting a block edge has a small share) at fixed predicted energy.

![CAL14-4: response against the largest block's share; crystals fall 3 percent and glass 6 percent from low to high share](../../../assets/energy-corrections/CAL14-4-largest-share.png)

<p class="figcap"><b>CAL14-4.</b> Real data, same 97 runs, Default correction with tables. Three bands of predicted energy (6–8, 8–9.5, 9.5–11.6 GeV); points with fewer than about 500 photons are noisy. Errors statistical. Limit: the share is tied to where the photon hits the block, so this figure cannot tell a per-hit nonlinearity from a position effect; simulation with the readout threshold is needed to separate them.</p>

Reading: at 8–9.5 GeV the crystal response falls from 1.0385 to 1.0104 as the share goes from 0.35 to 0.85, and the glass from 0.942 to 0.888 as the share goes from 0.35 to 0.75. A shower-energy-only correction, Default or Somov, cannot remove this.

## Method

1. **Find the correction.** The Somov correction is in the collaboration's reconstruction (halld\_recon commit `f9b19e851`: "Add ECAL non-linearity correction switching and the MC correction shape for a realistic FADC threshold"). It is selected by the parameter `ECAL:ENERGY_CORRECTION_TYPE` = 2 and reads `/ECAL/E_correction_parms1`. The default is type 1. Every pass of this program so far used type 1.
2. **Take the events.** The 97 fit runs of the 2025-01 run period (runs 132251–132331, 132335–132396, 132399–132468 and 133528–133604), the same runs that fitted the Phase 13 block tables. The 13 comparison runs and the blind runs are not used. Showers come from the collaboration's reconstruction with the Default correction, as stored in the program's skim.
3. **Switch to Somov without re-running the reconstruction.** Both corrections act on the same summed energy *E*<sub>c</sub>. For each crystal shower, *E*<sub>c</sub> is recovered by inverting the Default function, and the shower energy is multiplied by *F*<sub>Somov</sub>(*E*<sub>c</sub>) / *F*<sub>Default</sub>(*E*<sub>c</sub>). The ratio is 1.035 at 1 GeV, 1.007 at 4 GeV and 0.988 at 11.5 GeV. This is exact for every shower that both versions keep; a cut on the corrected energy could keep slightly different showers. The shortcut is new here and has not been checked against a full re-reconstruction with type 2.
4. **Apply the block tables.** Today's tables (Phase 13, median tables per run range) and tables refitted on the Somov energies with the same fit code (10 passes, which did not converge, as for today's tables).
5. **Measure.** Compton: γp → γp with beam ≥ 8 GeV, accidentals subtracted, median of measured / predicted per 0.4 GeV bin. π⁰: one proton, exactly two photons, both in the crystals, peak fitted per bin of photon energy. Both are established in this program (Phases 8 and 13).
6. **Fit the data-driven factor.** A smooth factor in ln *E* on the Default energies, constrained by Compton = 1 and π⁰ = 134.977 MeV at once, with a smoothness term.

## Limits and open questions

- Energy resolution and the block-to-block scatter with the Somov correction have not been measured on the 13 comparison runs (paired run bootstrap, planned next after the experts' review).
- The high-energy gap (0.6–1.9% above 7.5 GeV) and the per-hit trend (CAL14-4) may share a cause. Only simulation with the readout threshold can tell.
- The glass needs its own work: its correction falls 8.3% from 2 to 10 GeV and its Compton response is 0.89–0.92. A response-against-radius check is still running on the farm.
- Lower-energy Compton: only the 2026-03 runs at 3.8 GeV beam exist with the ECAL (1749 raw files cached in 199 runs). They could test the crystal shape at 1–3.8 GeV, where the π⁰ alone cannot separate energy from angle. Nothing is submitted; the program is paused for the experts.

## For experts

<details>
<summary>Constants in force</summary>
<dl>
<dt>Default (type 1)</dt><dd><code>/ECAL/E_correction_parms</code>: <i>E</i> = p₁<i>E</i><sub>c</sub> + p₂/√<i>E</i><sub>c</sub> + p₃/<i>E</i><sub>c</sub>, p = 1.035, 0.048, −0.0175 (entry 2026-08-17). E/<i>E</i><sub>c</sub> = 1.065, 1.048, 1.039, 1.036 at 1, 2, 5, 10 GeV.</dd>
<dt>Somov (type 2)</dt><dd><code>/ECAL/E_correction_parms1</code>: <i>E</i> = p₁<i>E</i><sub>c</sub> + p₂√<i>E</i><sub>c</sub> + p₃/<i>E</i><sub>c</sub>, p = 0.989132, 0.115422, −0.00304133 (entry 2026-09-23). Code comment: MC shape for a 6-count flash-ADC amplitude threshold.</dd>
<dt>Default, "mc" variation</dt><dd>1.03879, 0.0878362, −0.036137 (2026-09-10), not used here.</dd>
<dt>Glass</dt><dd><code>/FCAL/shower_calib_piecewise</code>: <i>E</i><sub>c</sub>/(A − exp(−B<i>E</i><sub>c</sub> + C)), A 1.068, B 0.176, C −1.819 (2026-08-17). Database: the program's repaired copy, 2026-10-11 entries deleted.</dd>
</dl>
</details>

<details>
<summary>Samples and selections</summary>
<ul>
<li>Runs: 25 + 25 + 25 + 22 = 97, ranges r0 132251–132331, r1 132335–132396, r2 132399–132468, late 133528–133604.</li>
<li>Compton: weighted crystal photons 341 360–341 390 per version (8–11.4 GeV); glass 31 665–31 675. Bins 0.4 GeV in E<sub>miss</sub>, ratio histogram 0.6–1.4 in 400 bins.</li>
<li>π⁰: pair classes both crystals / both glass / one each; photon-energy edges 0.1, 0.25, 0.5, 0.75, 1, 1.5, 2, 3, 4, 6, 12 GeV; mass 70–200 MeV in 1 MeV bins. Table on this page: "both in the same bin" diagonal; the yaml also holds pairs with the partner fixed at 1–1.5 GeV.</li>
<li>Data-driven factor (crystals, abs variant), knots 0.35, 0.7, 1.4, 2.8, 5, 7.5, 9.5, 11.5 GeV: 1.0234, 1.0125, 1.0012, 0.9889, 0.9808, 0.9773, 0.9792, 0.9830. Somov/Default at the same knots: 1.0299, 1.0368, 1.0295, 1.0150, 1.0027, 0.9951, 0.9910, 0.9880.</li>
<li>Refitted tables: points crystals_lo 1526, crystals_hi 859, glass_lo 1556, glass_hi 43 (r0); masked block 887; not converged in 10 passes; 7.4 core-hours.</li>
</ul>
</details>

</div>
