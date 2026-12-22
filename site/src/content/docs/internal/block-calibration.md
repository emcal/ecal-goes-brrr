---
title: Calibration, early report (10 December)
description: Correcting the block-to-block energy scale of the GlueX forward calorimeter with Compton scattering and pi0 decays, real data of the 2025-01 run period (Hall D internal).
tableOfContents:
  maxHeadingLevel: 3
---


*The program's block calibration report, carried here as it stood on 2026-12-10, 10:48 pm ET.*

*Note, 18 December:* since this report the joint fit was kept as a candidate only (11 December, after a cold review), and median tables per run range (three early ranges and the late range) passed their check on the 13 runs and became the tables in use (11 December). Phase 14 built on them a crystal energy curve, one gain per block for the database and new lead-glass gains (pages [Give-back](../give-back/), [Crystal energy corrections](../energy-ecal/), [Lead-glass energy corrections](../energy-fcal/)). Since 17 December the whole calibration is being rebuilt on the live calibration database. Statements below that the joint fit is adopted or still running describe the evening of 10 December.

<div class="report">

<a id="preface"></a>

## π⁰ mass per block in the monitoring pass

The standard calorimeter calibration sets each block's **gain** so that π⁰ → γγ pairs with a photon centred on that block peak at the π⁰ mass (135.0 MeV). The collaboration's monitoring pass already records this check block by block: its calibration plugin **cal\_cal** fills, for every run, the two-photon mass against the central block of each photon (histograms `ecal_mgg_v_blk` for the crystals, `fcal_mgg_v_blk` for the lead glass). Summing them over 78 early and 26 late runs and fitting one peak per block shows how well that pass's gains were set, before any table of this page.

![Two-photon mass spectra of one crystal block and one lead-glass block with a Gaussian peak on a straight background: 133.1 MeV, width 3.7 MeV; 136.5 MeV, width 7.5 MeV.](../../../assets/block-calibration/PB-example-fits.png)

<p class="figcap"><b>What is fitted per block.</b> The two-photon mass of pairs with a shower centred on one block, 78 early runs, a Gaussian peak on a straight background (dashed), 80—200 MeV in 2 MeV bins. One crystal: peak 133.1 ± 0.1 MeV, width 3.7 MeV, 3806 entries in 110—160 MeV. One lead-glass block: 136.5 ± 0.2 MeV, width 7.5 MeV, 8433 entries. A block gets a fit when it holds at least 400 weighted entries in 110—160 MeV (in-time pairs +1, each out-of-time beam bunch −0.1). Pairs: both photons above 0.5 GeV in one detector, no time-of-flight hit matched (neutral showers), the central block holding a large share of the shower (the plugin's step 4).</p>

![Two maps of the fitted pi0 mass per crystal, early and late runs, mostly grey near 135 MeV with a blue outer ring and a white beam hole.](../../../assets/block-calibration/PB-ecal-map.png)

<p class="figcap"><b>Crystals: even inside within about 1%, low at the edges.</b> π⁰ mass per crystal, early runs (left) and late runs (right); grey near 135 MeV, red high, blue low; white: too few entries or no fit, the white square in the middle is the beam hole. 1486 and 1440 of 1600 crystals fitted. The outermost rows and columns read low (edge median 129.2 MeV early, 127.8 MeV late, against 134.6 MeV inside): showers there lose energy over the edge, which a gain cannot put back. The late map has warmer patches right of centre that the early map does not.</p>

![Two maps of the fitted pi0 mass per lead-glass block, early and late runs, with single red and blue blocks scattered over the face and a noisy outer rim.](../../../assets/block-calibration/PB-fcal-map.png)

<p class="figcap"><b>Lead glass: single blocks high or low all over the face.</b> The same for the lead glass, the crystal insert left empty. 1990 and 1858 of 2800 blocks fitted. The outer rim has few pairs and wider fits.</p>

![Four histograms of block pi0 mass over the detector median: crystals and glass, early and late runs, interior spreads 0.93, 1.23, 1.13 and 1.58 percent.](../../../assets/block-calibration/PB-spread.png)

<p class="figcap"><b>Block-to-block spread of the π⁰ mass: 0.93% (crystals, early runs) to 1.58% (glass, late runs).</b> Each block's mass over its detector median. The printed spread is half the 16—84% range of the interior blocks (every neighbour present), with the fit errors (0.13—0.30%) removed in quadrature; almost all of it is block miscalibration. Crystals 0.93% early and 1.23% late, glass 1.13% and 1.58%. Blocks more than 2% off: 81 crystals and 280 glass blocks early, 161 and 404 late. Values beyond ±10% are drawn at the edge.</p>

**The same block pattern as this page corrects.** Crystal by crystal, the monitoring's π⁰ mass offset correlates 0.87 with the π⁰ point of this page's early-run table and 0.81 with its Compton-scattering point (1267 and 1088 interior crystals). A transposed or flipped map gives 0.14 or less, so the block numbering matches. Statistical noise alone would allow a correlation of about 0.98, so the patterns are largely shared and not identical: the monitoring pass and the skim may differ in gains and selection. The monitoring mass moves 0.29 times the table's block scale, because a shower spreads over its neighbours (about two thirds in the central block) and the pair mass takes half of a photon's energy error.

*The histograms carry the calibration of that monitoring pass (launch `mon_ver26`); the 104 runs are non-blind runs of the 2025-01 run period.*

<section aria-labelledby="ans" class="answer">
<h2 id="ans">Answer</h2>
<dl>
<dt>Question</dt>
<dd>Real photons from <a href="#g-compton">Compton scattering</a> (γp → γp) measure the forward calorimeter's crystal energies 3.09—3.15% wide in every reconstruction method, against 1.5—2.2% in simulation with the same cut. How much of that width is the energy scale of individual blocks, and does a per-block calibration remove it?</dd>
<dt>Found</dt>
<dd>A <a href="#g-scatter">block-to-block</a> energy-scale scatter of 2.06% accounts for 44% of the squared width. It is the same in all four methods, because every method sums the same gain-scaled hits. A per-block energy table with two points per block (π⁰ → γγ photons near 2 GeV, Compton-scattering photons near 9 GeV), fitted on 97 runs with one table for the early and one for the late runs (<a href="#g-period">gain change</a>) and applied to finished <a href="#g-shower">showers</a>, narrows every method alike on 13 runs that no fit used. Compton-scattering photons in the crystals go from 3.09—3.15% to <b>2.22—2.28%</b> on the 11 early comparison runs and from 3.25—3.32% to <b>1.98—2.04%</b> on the 2 late comparison runs (statistical errors 0.01 and 0.02 point). The block-to-block scatter left on the early runs is consistent with zero. On the same photon pairs the π⁰ → γγ peak narrows 8.6% (6.54 → 5.98 MeV, the collaboration's reconstruction, early runs), and the η → γγ peak, which gave the fit no input, narrows 8.2%.</dd>
<dt>Reference</dt>
<dd>The expected photon energy comes from the tagged beam photon and the recoil proton. It is known to 0.1—0.2%; the tagger was checked counter by counter and the proton against a calculation that uses no calorimeter energy.</dd>
<dt>Not yet known</dt>
<dd>(1) One least-squares fit of both samples over every block of every photon narrows held-out photons a further 0.03 point (early) and 0.21—0.26 point (late). It was adopted on 10 December and kept as a candidate on 11 December after a cold review; median tables per run range are in use. (2) Each method's energy curve must be refitted by region and energy before any width or peak position is final. (3) After calibration, ILRECO and the networks stay 1.6% (in quadrature) wider than their own simulation; about 1.3% of that remains after every calibration term found here. (4) The table has been applied to finished showers only; applying it to hits before clustering has not run on data.</dd>
</dl>
</section>

<div aria-label="Main numbers, 13 comparison runs, crystals" class="kpis" role="list">
<div class="kpi" role="listitem"><div class="v"><span class="b">3.15%</span> → <span class="a">2.28%</span></div><div class="l">Compton-scattering photon width, collaboration's reconstruction, 11 early runs (raw robust width)</div></div>
<div class="kpi" role="listitem"><div class="v"><span class="b">3.32%</span> → <span class="a">2.04%</span></div><div class="l">the same, 2 late runs</div></div>
<div class="kpi" role="listitem"><div class="v"><span class="b">2.06%</span> → <span class="a">0</span></div><div class="l">block-to-block scale scatter, early runs (0.51% observed, 0.65% expected from statistics alone)</div></div>
<div class="kpi" role="listitem"><div class="v"><span class="b">6.54</span> → <span class="a">5.98 MeV</span></div><div class="l">π⁰ → γγ peak width, same 874 707 pairs, early runs</div></div>
</div>

<a id="idea"></a>

## Block gains and shower energies

The forward calorimeter is an insert of 1600 lead-tungstate crystals (2 cm, a 40 × 40 grid with a hole for the beam), the ECAL, inside the lead-glass FCAL (4 cm blocks on a 59 × 59 grid, about 2800 blocks). A photon makes an electromagnetic shower that spreads over several blocks; for the 9 GeV photons used here the block it hits holds two thirds of the energy (median share 0.67) and the neighbours the rest. Each block's signal becomes energy through its **gain**, a per-block constant from the collaboration's calibration database.

A reconstruction groups the hits into showers (clusters) and sums their energies. Four methods are compared on this page. They share hits between nearby showers differently, but all of them sum the same gain-scaled hits. A gain error is therefore common to every method: a block whose gain is 4% high makes every shower centred on it read about 3% high, the neighbours diluting it. A per-block table that divides each block's part of the shower by that block's own scale removes it for every method at once.

<figure>
<div class="diagram">
<svg aria-label="A shower spreads over nine crystals; the measured energy is the share-weighted average of the crystals' gain errors, 1.03 in this example; dividing each crystal's share by its fitted scale returns 1.00." role="img" viewbox="0 0 800 260">
<defs>
<marker id="arr1" markerheight="7" markerwidth="7" orient="auto-start-reverse" refx="9" refy="5" viewbox="0 0 10 10"><path d="M0,0 L10,5 L0,10 z" fill="currentColor"></path></marker>
</defs>
<text fill="currentColor" font-size="13" font-weight="600" x="20" y="22">1. One photon lights about nine crystals</text>
<g fill="currentColor" font-size="12">
<g fill="none" stroke="currentColor" stroke-opacity="0.45">
<rect height="60" width="60" x="20" y="36"></rect><rect height="60" width="60" x="80" y="36"></rect><rect height="60" width="60" x="140" y="36"></rect>
<rect height="60" width="60" x="20" y="96"></rect><rect height="60" stroke-opacity="0.9" stroke-width="2.5" width="60" x="80" y="96"></rect><rect height="60" width="60" x="140" y="96"></rect>
<rect height="60" width="60" x="20" y="156"></rect><rect height="60" width="60" x="80" y="156"></rect><rect height="60" width="60" x="140" y="156"></rect>
</g>
<g font-size="14" font-weight="600" text-anchor="middle">
<text x="50" y="64">4%</text><text x="110" y="64">8%</text><text x="170" y="64">3%</text>
<text x="50" y="124">6%</text><text x="110" y="124">67%</text><text x="170" y="124">5%</text>
<text x="50" y="184">2%</text><text x="110" y="184">4%</text><text x="170" y="184">1%</text>
</g>
<g class="svg-accent" font-size="12" text-anchor="middle">
<text x="50" y="84">×0.98</text><text x="110" y="84">×1.01</text><text x="170" y="84">×0.96</text>
<text x="50" y="144">×1.02</text><text x="110" y="144">×1.04</text><text x="170" y="144">×0.99</text>
<text x="50" y="204">×1.03</text><text x="110" y="204">×0.97</text><text x="170" y="204">×1.00</text>
</g>
<text font-size="11.5" x="20" y="238">bold: share of the shower energy</text>
<text class="svg-accent" font-size="11.5" x="20" y="253">blue: that crystal's gain error</text>
</g>
<line marker-end="url(#arr1)" stroke="currentColor" stroke-width="1.6" x1="208" x2="302" y1="126" y2="126"></line>
<text fill="currentColor" font-size="12" text-anchor="middle" x="255" y="116">every method</text>
<text fill="currentColor" font-size="12" text-anchor="middle" x="255" y="145">sums the hits</text>
<text fill="currentColor" font-size="13" font-weight="600" text-anchor="middle" x="395" y="22">2. Measured energy</text>
<rect fill="none" height="80" rx="4" stroke="currentColor" stroke-opacity="0.6" width="170" x="310" y="86"></rect>
<text fill="currentColor" font-size="16" font-weight="600" text-anchor="middle" x="395" y="118">true × 1.03</text>
<text fill="currentColor" font-size="11.5" text-anchor="middle" x="395" y="140">share-weighted mean</text>
<text fill="currentColor" font-size="11.5" text-anchor="middle" x="395" y="155">of the nine gain errors</text>
<line marker-end="url(#arr1)" stroke="currentColor" stroke-width="1.6" x1="488" x2="622" y1="126" y2="126"></line>
<text class="svg-accent" font-size="12" text-anchor="middle" x="555" y="116">divide each share</text>
<text class="svg-accent" font-size="12" text-anchor="middle" x="555" y="145">by its block's scale</text>
<text fill="currentColor" font-size="13" font-weight="600" text-anchor="middle" x="710" y="22">3. Corrected energy</text>
<rect class="svg-accent-stroke" fill="none" height="80" rx="4" stroke-width="2" width="156" x="632" y="86"></rect>
<text class="svg-accent" font-size="16" font-weight="600" text-anchor="middle" x="710" y="124">true × 1.00</text>
<text fill="currentColor" font-size="11.5" text-anchor="middle" x="710" y="146">for every method</text>
</svg>
</div>
<figcaption><b>How a crystal's gain error reaches the photon energy, and how the table removes it.</b> The shares and gains drawn are an example (their weighted mean is 1.026). The measured values are below: gains scatter 3.3—3.8% from crystal to crystal, which shows on showers as a 2.06% scatter because each shower averages over its neighbours.</figcaption>
</figure>

<details class="def">
<summary>The four reconstruction methods, and the names used inside the figures</summary>
<div class="in">
<p>The four methods compared on the 13 comparison runs:</p>
<ul>
<li><b>The collaboration's existing reconstruction</b> (in figures: "collaboration", "existing reconstruction").</li>
<li><b>ILRECO</b>, the profile-fit island reconstruction.</li>
<li><b>The stitched network, start copy</b> ("network start"): an attention network trained on simulation that shares each hit's energy among showers.</li>
<li><b>The stitched network tuned on mixed events</b> ("network mt", "mixed-tuned"): the same network tuned on simulation with a real background event laid on.</li>
</ul>
<p>Each method keeps its own energy curve, its energy correction fitted to put the π⁰ peak at the π⁰ mass, per detector. Figure STUDY-6 also shows a fifth, older stored network copy. Other figure names: "single photons" are the Compton-scattering photons; "per-block peaks" and "median" are the per-block median method and "joint fit" the joint least-squares fit (both in the fast-calibration section); "seed 0—3" are four ways of splitting runs into fit and held-out halves; "joint v1/v2" are the first and the corrected version of the joint fit.</p>
</div>
</details>

<a id="ruler"></a>

## Compton energy reference

In **Compton scattering (γp → γp)** a beam photon scatters elastically off a target proton. The **tagger** measures the beam photon's energy E<sub>beam</sub>, the tracking measures the recoil proton, and energy conservation predicts the outgoing photon's energy:

<div class="formula">E_miss = E_beam + m_p − E_p</div>

E<sub>miss</sub> is known to 0.1—0.2% (0.11% for crystal photons in a toy of the standard kinematics), 20—30 times finer than the calorimeter's resolution. The ratio E<sub>measured</sub>/E<sub>miss</sub> of each photon is therefore a direct reading of the calorimeter. These photons have 7—11.6 GeV and fall on the ring of crystals around the beam hole.

**Width** on this page is the robust width: half the 16—84% range of E<sub>measured</sub>/E<sub>miss</sub>, equal to σ for a Gaussian and insensitive to tails. The **raw** width is that number as it stands; the **relative** width divides it by the median (1.01—1.02 here). Every table says which one it shows. Changes of width are given in **points**, percentage points of width: 3.15% → 2.28% is a change of −0.87 point.

<div class="tw">
<table>
<caption>Before any table: Compton-scattering photons in the crystals, 7—11.5 GeV, 11 early comparison runs, about 42 790 net photons per method (raw widths)</caption>
<thead><tr><th>Method</th><th class="r">Width on real data</th><th class="r">Block-to-block scatter</th><th class="r">Width in simulation, same cut</th></tr></thead>
<tbody>
<tr><td>collaboration's reconstruction</td><td class="r">3.15 ± 0.01%</td><td class="r">2.06%</td><td class="r">2.04—2.17%</td></tr>
<tr><td>ILRECO</td><td class="r">3.09 ± 0.01%</td><td class="r">2.06%</td><td class="r">1.50 ± 0.05%</td></tr>
<tr><td>network, start copy</td><td class="r">3.10 ± 0.01%</td><td class="r">2.07%</td><td class="r">1.56%</td></tr>
<tr><td>network, tuned on mixed events</td><td class="r">3.10 ± 0.01%</td><td class="r">2.05%</td><td class="r">1.57%</td></tr>
</tbody>
</table>
</div>

Block-to-block scatter: the spread of the per-crystal medians of E/E<sub>miss</sub> over the 499 crystals with 25 or more photons, with the statistical part (0.68%) removed. Simulation: each method's own width with the same cut, 500 simulated photons of 7—10 GeV (the simulated sample ends at 10 GeV); the collaboration's reconstruction gives 2.17% with its per-detector list and 2.04% with its neutral list. In simulation ILRECO and the networks are narrower than the collaboration's reconstruction; on real photons all four are equal.

![Map of per-crystal median energy offsets around the beam hole, a scatter plot of block medians between methods on one line, and width against position in the block, flat within 0.2%.](../../../assets/block-calibration/STUDY-6-blocks.png)

<p class="figcap"><b>The block pattern is the same in every method.</b> Top: the per-crystal median of E/E<sub>miss</sub> minus the all-crystal median, collaboration's reconstruction; only the 499 crystals with 25 or more photons are coloured, the ring around the beam hole where these photons land. The scatter is 2.05—2.07% in all five methods shown (the four of this page and an older stored network copy), 44% of the 3.1% width in quadrature; from run to run the medians move only 0.42—0.44%. Bottom left: the crystal medians of the other methods against the collaboration's (correlation 0.998—0.9999). Bottom right: the width barely depends on where in the crystal the photon lands (about 0.2%), and all methods move together, so shower shape does not make the method-independent part.</p>

Compton scattering only gives 8—11 GeV photons. The π⁰ → γγ decay gives many 1—3 GeV photons, and the standard calorimeter calibration uses its peak. The pair mass goes with √(E₁E₂), so a crystal reading 2% high moves the mass of its pairs by about 1%. Comparing the two patterns tells whether one constant per crystal serves both energies.

![Three scatter plots of per-crystal pi0 mass offset against Compton offset, correlation 0.79 to 0.80, slope 0.40 to 0.41.](../../../assets/block-calibration/STUDY-7-pi0-vs-compton-blocks.png)

<p class="figcap"><b>Most of the pattern is shared; part of it depends on energy.</b> Each point is a crystal: the π⁰ pair mass over its peak (photons of 1—3 GeV) against the Compton-scattering median (8—11 GeV). Correlation 0.79—0.80 where an identical pattern would give 0.92—0.93 after statistical noise, and slope 0.40—0.41 where 0.5 is expected. The table therefore carries two points per block.</p>

<a id="data"></a>

## Data used

All data are GlueX production runs of the 2025-01 run period, from the program's skim (a pre-selected subset of the run's events, stored with the collaboration's reconstruction, ILRECO and the hit dumps). Runs qualify when all eight chunk records of the collaboration's reconstruction and the hit dumps of the same reconstruction pass are present. The crystal gains were set again at run 133526, which splits this work's runs into **early runs** and **late runs**. Three run sets are used; every table names its set.

<div class="tw">
<table>
<caption>Run sets</caption>
<thead><tr><th>Set</th><th>Early runs (before run 133526)</th><th>Late runs (from run 133526)</th><th>Used for</th></tr></thead>
<tbody>
<tr><td><b>Comparison runs</b> (13), never fitted</td><td>11 runs: 132195 132272 132273 132298 132308 132345 132368 132429 132447 132462 132464</td><td>2 runs: 133583 133597</td><td>every before/after number of the per-block table</td></tr>
<tr><td><b>Fit runs</b> (97)</td><td>75 runs, 132251—132468</td><td>22 runs, 133528—133604</td><td>fitting the tables</td></tr>
<tr><td><b>Fit halves</b> (held-out tests)</td><td>the 75 sorted and split alternately: 38 fit, 37 held out; three random splits besides</td><td>the 22 split 11 / 11, two ways</td><td>comparing fit methods on runs the fit did not see</td></tr>
</tbody>
</table>
</div>

100 runs were listed for fitting; 133540, 133553 and 133599 were dropped by the fit's own check (their records and hit dumps come from different passes, so the hits cannot be joined to the showers). The run list was saved before the fit; it overlaps neither the 13 comparison runs nor the 95-run blind list.

**Where these runs sit among all runs with the crystal insert.** Three run periods have the crystal insert (ECAL) in the readout so far: 2025-01 (11.7 GeV beam, hydrogen target), 2026-03 (3.8 GeV beam, mostly deuterium) and 2026-06 (11.7 GeV, hydrogen). Every production run of all three is on tape; only a small part of the raw data is on disk, and the collaboration's skim (a proton candidate plus more than 6 GeV in the calorimeters, about a tenth of the raw π⁰ events) exists for 209 runs of 2025-01 only, all of them on disk since mid-December. The fit, comparison and blind runs of this program are 205 of those 209. The calibration constants cover the two run ranges of the fit runs' gain sets, 132194-132467 and 133526-133606 (230 production runs); they are not loaded into the calibration database and wait for validation. Today's pass (Phase 15) re-derives them from the skim on 108 runs. The figure shows each set against run number; reading more runs means staging raw data or the skim from tape.

![Run coverage of the three ECAL-era run periods: triggers per run on top; below, one row per data set (production runs, raw data on tape, raw data on disk, skim on tape and disk, fit, comparison and blind runs, low photon-peak runs, low-energy trial files, today's pass, runs our constants cover), with counts at the right](../../../assets/block-calibration/RUNS-1-run-coverage.png)

<p class="figcap"><b>Our constants cover 230 of the 1647 production runs of 2025-01; 2026-03 has one trial file and 2026-06 is untouched.</b> Top: triggers per run (millions) for every production run with the crystal insert in readout (run conditions database: run type hd_all, more than 10 million events, full target, the FCAL-BCAL-PS trigger). Bottom: which runs exist on tape, on the farm's disk cache, in the collaboration's skim (on tape and on disk), and which are this program's 97 fit, 13 comparison and 95 blind runs; the 13 runs with a low photon peak (3.2-4.2 GeV) and the three one-file low-energy trials (see the low-energy Compton page); today's pass (108 runs planned, 105 sent, 87 with records on 18 December); and the runs the constants cover. The count of runs is at the right of each row. 2025-01: 1647 production runs, 445 billion triggers; 2026-03: 432 runs, 75 billion; 2026-06: 330 runs, 92 billion. The 14 December version showed 1333 runs and 388 billion triggers for 2025-01 because its run axis started at 131500 and left out the first 314 runs. Farm listing of 18 December 2026; bookkeeping only, no event data.</p>

**Nothing here is calibrated per run.** One table holds for all runs it is applied to. The "before" energies use the collaboration's gains as applied in the skim's reconstruction pass. Measured on Compton-scattering photons, the per-crystal medians move from run to run by 0.43%, against 2.06% from crystal to crystal. Variation inside a run is not measured.

### Selections

**Showers.** The collaboration's reconstruction's photons in time with the beam bunch, with showers matched to charged tracks removed (track veto). Each photon's hits come from the hit dump of the same pass, with the energy the shower takes from each block (its **links**). A photon belongs to the block of its largest link.

**Compton scattering γp → γp** (the high-energy point): one proton; exactly one shower of at least 0.25 GeV in the crystals or glass and no other above 0.05 GeV; a tagged beam photon of at least 8 GeV with missing mass squared |MM²| below 0.15 GeV²; the shower within 4 mrad of the missing momentum. Accidental beam photons are subtracted: in-time combinations weigh +1, out-of-time ones (6—18 ns, six bunches) weigh −1/6. In this one-photon sample 34% of the in-time combinations are accidental (11 runs of the earlier clean-shower study).

**π⁰ → γγ** (the low-energy point): one proton; exactly two photons above 0.25 GeV in the crystals or 0.10 GeV in the glass; pair mass stored at 70—200 MeV. A pair enters the fit when its uncorrected mass is 110—160 MeV; each of its photons with 1—3 GeV whose partner's largest block is a different block becomes an **entry** of its own block. The π⁰ mass is used as a calibration constraint (the standard method), never in network training. The η → γγ peak is kept out of every fit as the independent check.

<div class="tw">
<table>
<caption>Sample sizes</caption>
<thead><tr><th>Sample</th><th class="r">97 fit runs</th><th class="r">11 early comparison runs</th><th class="r">2 late comparison runs</th></tr></thead>
<tbody>
<tr><td>photons stored with their links</td><td class="r">22 995 319</td><td class="r">—</td><td class="r">—</td></tr>
<tr><td>Compton-scattering rows (net after accidental subtraction)</td><td class="r">4 061 159 (690 955)</td><td class="r">42 791 net, crystals</td><td class="r">about 10 300 net, crystals</td></tr>
<tr><td>π⁰ candidate pairs, 70—200 MeV</td><td class="r">10 888 798</td><td class="r">874 707 same pairs in all four methods</td><td class="r">197 973 same pairs</td></tr>
<tr><td>η candidate pairs, same in all four methods</td><td class="r">—</td><td class="r">124 382</td><td class="r">28 421</td></tr>
<tr><td>π⁰ pairs in the fast-calibration fit half</td><td class="r">2.35 M (38 early runs); 0.70 M (11 late runs)</td><td class="r">—</td><td class="r">—</td></tr>
</tbody>
</table>
</div>

<a id="method"></a>

## Per-block table: model, algorithm, files

Each block b gets an energy scale s<sub>b</sub>(E) = E<sub>measured</sub>/E<sub>true</sub> with two points: s<sub>lo</sub> at E<sub>lo</sub> from its π⁰ entries and s<sub>hi</sub> at E<sub>hi</sub> from its Compton-scattering photons, linear in ln E between and constant outside. In the two-point table E<sub>lo</sub> and E<sub>hi</sub> are each block's median energies (crystal medians 2.0 and 8.7 GeV); the joint fit described later fixes them at 1.8 and 9.5 GeV. A shower with links w<sub>b</sub> (the energy it takes from block b) is corrected as

<div class="formula">E_corr = E · f ,   f = Σ_b ( w_b / s_b(E) ) / Σ_b w_b
m_corr = m · √(f₁ f₂)            (a two-photon mass)</div>

Each detector's points are normalised to a median of 1, so the table carries only the block pattern and every method keeps its own energy scale through its energy curve. The algorithm has three steps; A and C are standard bookkeeping, B is the per-block median iteration (the established π⁰ method, here with a second, Compton-scattering point).

### A. Extraction per fit run

<ol class="steps col">
<li>Read the run's eight chunk records of the collaboration's reconstruction and the hit dump of the same pass. Match each photon to its dump shower (same event, energy and position); every photon must match exactly one shower.</li>
<li>For each photon keep its energy E, detector, links (block id, energy taken in GeV; when the dump marks "whole block" the hit energy is used), its largest block and that block's share.</li>
<li>Select the Compton-scattering rows with their weight and E<sub>miss</sub>, and the π⁰ candidate pairs with their uncorrected mass m₀ = √(2E₁E₂(1 − cos θ₁₂)), θ₁₂ from the photon positions and the event vertex.</li>
<li>Write one compressed file per run. Real events stay on the farm; only tables, summaries and maps leave it.</li>
</ol>

### B. Two-point table

<ol class="steps col">
<li>Freeze the selection on uncorrected values: Compton rows, π⁰ entries, the 110—160 MeV window, the 1—3 GeV band. Every pass uses the same rows and entries.</li>
<li>Decide which points exist: a Compton point when the block has at least 50 effective Compton entries ((Σw)²/Σw²), a π⁰ point when it has at least 200 entries. A block with one point gets a constant scale; with none, 1.</li>
<li>Pass k: compute f for every photon with the table of pass k−1 (pass 0: all scales 1).</li>
<li>Compton point: per block the weighted median of E·f/E<sub>miss</sub>, over the detector's median, gives r<sub>hi</sub>; set s<sub>hi</sub> ← s<sub>hi</sub>·r<sub>hi</sub>.</li>
<li>π⁰ point: per block the median of m<sub>corr</sub>/peak over its entries (peak = median of all entries) gives r<sub>lo</sub>; set s<sub>lo</sub> ← s<sub>lo</sub>·r<sub>lo</sub>² (a block scale moves the pair mass by its square root).</li>
<li>Normalise each detector's s<sub>hi</sub> and s<sub>lo</sub> to median 1.</li>
<li>Repeat until no block moves by more than 0.05%, or 10 passes. The first table stopped at 10 passes with a last largest move of 0.34% (not converged).</li>
<li>Guard against run-away points. As first run: after the 10 passes, a block whose two points differed by more than 15% kept only its π⁰ point, without refitting its neighbours. As corrected after the cold review: the weak crystal (22, 7) is held at 1, and the guard runs inside the passes at 25%, so the neighbours are refitted without the run-away value.</li>
<li>Write the table and its statistical errors (from the spread of each point's last pass).</li>
</ol>

### C. Application on 13 comparison runs

<ol class="steps col">
<li>For each method and run take the method's showers with their links (the networks are rerun on CPU for the one-proton events to keep the links), each energy after the method's own energy curve.</li>
<li><b>Before:</b> the stored counts. <b>After:</b> the same photons and pairs, each energy multiplied by f and each mass by √(f₁f₂). <b>Reselect:</b> the program's selection run again on the corrected energies.</li>
<li>Histogram per run: E/E<sub>miss</sub> of Compton-scattering photons per region, beam-energy bin and block; π⁰ and η mass spectra by pair region and lower photon energy, on the same pairs in all four methods, for events with one proton, for the exclusive subset, and for the out-of-time sample used to subtract accidental beam photons; the π⁰ mass per block.</li>
<li>Merge the runs and fit: a Gaussian peak on a second-order background by binned likelihood for π⁰ and η; robust width and median for Compton scattering. Closure: the "before" counts equal the stored counts in all four methods and all 13 runs.</li>
</ol>

<details>
<summary>Data formats: extraction files, table files, measurement files</summary>
<div class="in">
<p>Block numbering everywhere: crystals (detector 1, ECAL) b = row·40 + col, 0—1599; lead glass (detector 2, FCAL) b = 1600 + row·59 + col; row and column as in the hit dump.</p>
<h4>Per-run extraction file <code>extract/&lt;run&gt;.npz</code> (farm only, NumPy compressed)</h4>
<div class="tw"><table>
<thead><tr><th>Key</th><th>Type</th><th>Meaning</th></tr></thead>
<tbody>
<tr><td><code>run</code></td><td>int</td><td>run number</td></tr>
<tr><td><code>ph_E</code></td><td>float32</td><td>photon energy, GeV, uncorrected (the collaboration's reconstruction has no energy curve)</td></tr>
<tr><td><code>ph_det</code></td><td>int8</td><td>detector (1 crystals, 2 glass)</td></tr>
<tr><td><code>ph_nlink</code></td><td>int32</td><td>number of links of the photon; links of photon i start at the cumulative sum</td></tr>
<tr><td><code>ph_lb</code>, <code>ph_lshare</code></td><td>int32, float32</td><td>largest block and its share of the photon</td></tr>
<tr><td><code>lk_blk</code>, <code>lk_w</code></td><td>int32, float32</td><td>per link: block id and the energy the shower takes from it, GeV</td></tr>
<tr><td><code>c_ph</code>, <code>c_w</code>, <code>c_Emiss</code>, <code>c_region</code></td><td>int64, float32, float32, int8</td><td>Compton-scattering rows: photon index, weight (+1 in time, −1/6 out of time), E<sub>miss</sub> in GeV, face region</td></tr>
<tr><td><code>p_i1</code>, <code>p_i2</code>, <code>p_m0</code></td><td>int64, int64, float32</td><td>π⁰ candidate pairs: the two photon indices and m₀ in MeV (70—200)</td></tr>
</tbody>
</table></div>
<h4>The table <code>blockcorr-table.txt</code> and its companions</h4>
<ul>
<li><code>blockcorr-table.txt</code>: header lines start with <code>#</code> (run-list hash, settings, guard list); then 5081 rows, one per block, positional columns <code>detector row col s_lo E_lo s_hi E_hi</code> (scales dimensionless, energies GeV). One fitted point: E_hi = E_lo, s_hi = s_lo; none: 1. This is the format the hit-level reconstruction plugin reads (factories <code>DECALHit:BLOCKCORR</code> and <code>DFCALHit:BLOCKCORR</code> in the <code>ilreco_ai</code> plugin of the program's halld_recon branch; on the program's halld_recon branch ilreco_ai, pushed 16 December 2026). The early and late tables have the same format (<code>blockcorr-table-early.txt</code>, <code>-late.txt</code>, <code>-both.txt</code>; joint fit: <code>blockcorr-table-joint-late.txt</code>).</li>
<li><code>blockcorr-table-errors.txt</code>: <code>detector row col s_lo_err n_lo s_hi_err n_hi</code> (statistical errors; π⁰ entries; effective Compton entries).</li>
<li><code>blockcorr-maps.npz</code>: arrays over the 5081 blocks: s_lo, s_hi, E_lo, E_hi, has_lo, has_hi, their errors and counts, the pass-0 and final per-block medians, the run list.</li>
<li><code>blockcorr-summary.yaml</code>: settings, sample counts, the per-pass log (crystal Compton width, block scatter, largest move, normalisations), the guarded blocks, per-detector statistics.</li>
</ul>
<h4>Measurement files (comparison runs)</h4>
<ul>
<li><code>measure-runs/&lt;run&gt;/brc-hists.npz</code>: histograms keyed <code>method|version|sample|channel</code>; methods <code>ref</code>, <code>ilreco</code>, <code>r10-start</code>, <code>r10-mt</code>; versions <code>before</code>, <code>after</code>, <code>reselect</code>. π⁰ mass 70—200 MeV in 65 bins, η 400—700 MeV in 60; pair region × lower-photon energy × mass; 1600 crystals × 100 bins of 110—160 MeV for the π⁰ block pattern; E/E<sub>miss</sub> 0.6—1.4 in 400 bins per region with a twin of squared weights for errors; 1600 crystals × 110 bins of 0.80—1.24. <code>brc-run.yaml</code>: closure against the stored counts, correction-factor quantiles, timings.</li>
<li><code>brc-measure-early.yaml</code> and <code>-late.yaml</code>: merged fits per method, version, channel, region and energy bin (position, width, yield, errors).</li>
<li>Fast calibration and joint fit: <code>fastcal-&lt;task&gt;.yaml</code> (run lists, settings, per-round log, held-out measures, bootstrap) and <code>.npz</code> (scales, errors, fitted flags over the 5081 blocks).</li>
</ul>
</div>
</details>

<a id="table"></a>

## The fitted table

The first table was fitted on all 97 fit runs, early and late together. Its maps show what the calibration corrects; the tables in use now (one for the early runs, one for the late runs, next sections) correlate 0.987 with it on the early runs.

![Three maps of fitted block scales: crystals at 8.7 GeV, crystals at 2.0 GeV, lead glass at 1.9 GeV.](../../../assets/block-calibration/BRC-1.png)

<p class="figcap"><b>Fitted scales per block.</b> Crystal gains spread by 3.3% at the Compton-scattering point (median 8.7 GeV, 1147 crystals fitted) and 3.8% at the π⁰ point (2.0 GeV, 1580 crystals); glass by 6.3% (1.9 GeV, 1825 of about 2800 blocks fitted; the others keep 1). These spreads exceed the 2.06% seen on showers because each shower averages over its neighbours. Two features are not shown to be gain: the dark outer crystal ring at 2 GeV (median 0.925, part of a smooth fall with radius from 1.029 near the centre to 0.994 beyond 15 blocks), and the extreme glass blocks (0.52—1.39; the highest cannot be leakage). Both are held at 1 in any exported or hit-level table until checked. Compton-scattering photons reach only the ring around the beam hole, so the edge blocks and the glass have no 9 GeV check.</p>

![Scatter of each crystal's 2 GeV scale against its 8.7 GeV scale, correlation 0.91, slope 0.87.](../../../assets/block-calibration/BRC-2.png)

<p class="figcap"><b>One constant per crystal is not enough.</b> A crystal's two points correlate 0.91 (0.995 if equal after statistics) and differ by 1.3% per crystal (statistical part 0.32%), four times their error; the straight-line slope is 0.87.</p>

![Scatter of crystal scales from fit runs against the early comparison runs, correlation 0.95.](../../../assets/block-calibration/BRC-5.png)

<p class="figcap"><b>The pattern carries from the fit runs to other runs, among runs with the same gains.</b> Each crystal's 9 GeV scale on the fit runs against the same crystal on the 11 early comparison runs: correlation 0.95, as high as statistics allow (0.95). The π⁰ pattern gives 0.95 against 0.97 on the early runs, but 0.71 against 0.90 on the late runs: the gains were set again at run 133526, and one table across early and late runs removes only part of the late pattern.</p>

<a id="result"></a>

## Before and after, 13 comparison runs

The one-table result (early and late runs fitted together) established that the correction works for every method. Step C applied it to the finished showers of each method. The Compton-scattering rows use the same photons before and after; the π⁰ and η rows use the same photon pairs in all four methods. The separate early and late tables (next section) improve on these numbers.

<div class="tw">
<table>
<caption>One table, 11 early comparison runs, raw widths (statistical errors 0.01 point, 0.01 MeV for π⁰, 0.12—0.15 MeV for η). Block scatter before is from this re-measurement; the earlier study gave 2.07% for the start copy.</caption>
<thead><tr><th>Method</th><th class="r">Compton scattering, crystal width</th><th class="r">Block-to-block scatter</th><th class="r">π⁰ → γγ, same pairs</th><th class="r">η → γγ, same pairs</th></tr></thead>
<tbody>
<tr><td>collaboration's reconstruction</td><td class="r"><span class="b">3.15</span> → <span class="a">2.31%</span> (−26.7%)</td><td class="r"><span class="b">2.06</span> → <span class="a">0.63%</span></td><td class="r"><span class="b">6.54</span> → <span class="a">6.00 MeV</span> (−8.3%)</td><td class="r"><span class="b">21.48</span> → <span class="a">19.78 MeV</span> (−7.9%)</td></tr>
<tr><td>ILRECO</td><td class="r"><span class="b">3.09</span> → <span class="a">2.24%</span> (−27.4%)</td><td class="r"><span class="b">2.06</span> → <span class="a">0.67%</span></td><td class="r"><span class="b">6.38</span> → <span class="a">5.85 MeV</span> (−8.3%)</td><td class="r"><span class="b">20.89</span> → <span class="a">19.03 MeV</span> (−8.9%)</td></tr>
<tr><td>network, start copy</td><td class="r"><span class="b">3.10</span> → <span class="a">2.24%</span> (−27.6%)</td><td class="r"><span class="b">2.06</span> → <span class="a">0.66%</span></td><td class="r"><span class="b">6.37</span> → <span class="a">5.84 MeV</span> (−8.3%)</td><td class="r"><span class="b">20.81</span> → <span class="a">18.97 MeV</span> (−8.8%)</td></tr>
<tr><td>network, tuned on mixed events</td><td class="r"><span class="b">3.10</span> → <span class="a">2.25%</span> (−27.5%)</td><td class="r"><span class="b">2.05</span> → <span class="a">0.61%</span></td><td class="r"><span class="b">6.36</span> → <span class="a">5.84 MeV</span> (−8.3%)</td><td class="r"><span class="b">20.72</span> → <span class="a">18.87 MeV</span> (−8.9%)</td></tr>
</tbody>
</table>
</div>

The η gave the fit no calibration point and narrows as much as the π⁰: the strongest check against circular reasoning. The two late runs change the same way: Compton scattering 3.25—3.32% → 2.38—2.42%, π⁰ −7.9%. Against the expectation written before the fit: the Compton width came out better than the expected 2.4—2.6%, the block scatter below 0.8% as expected, and the π⁰ and η peaks narrowed 8—9% where 3—6% was expected; the stated failure lines (fit-to-comparison correlation below 0.5, width above 2.9%) were not met.

![Bar charts: Compton width and block scatter before and after for four methods.](../../../assets/block-calibration/BRC-3.png)

<p class="figcap"><b>Compton scattering in the crystals, every method alike.</b> Raw widths and the block-to-block scatter before (grey) and after (blue) the one-table correction, 42 791 net photons, 11 early comparison runs.</p>

![Four histograms of E measured over E expected, before and after, each narrower after.](../../../assets/block-calibration/R221-1-compton-spectra.png)

<p class="figcap"><b>The distributions behind the widths.</b> E/E<sub>miss</sub> of Compton-scattering photons in the crystals, before (grey) and after (blue), 42 791 net photons per method. Widths in the legends are relative: 3.05—3.09% → 2.21—2.26%. The peak narrows and both tails shrink.</p>

![Bar charts of pi0 and eta peak widths before and after on the same pairs in four methods.](../../../assets/block-calibration/BRC-6.png)

<p class="figcap"><b>π⁰ → γγ and η → γγ on the same photon pairs in every method</b> (874 707 π⁰ pairs and 124 382 η pairs, events with one proton, 11 early comparison runs).</p>

![Per-run changes of Compton width and pi0 width for 13 runs and four methods, all negative.](../../../assets/block-calibration/R221-3-run-by-run.png)

<p class="figcap"><b>Every one of the 13 runs narrows, in every method.</b> Paired change per run. Compton-scattering width, collaboration's reconstruction: −0.90 ± 0.05 point over the 11 early runs (run-to-run sd 0.16). Run 132464 is the outlier at −1.36: it has 497 net photons, the fewest, and its width estimate is pulled by clipped negative bins of the accidental subtraction; without it −0.85 ± 0.016 point (sd 0.05). π⁰ width −0.54 ± 0.015 MeV. The π⁰ change steps by about 0.08 MeV between runs 132195—132368 and 132429—132464 in all methods (a lead found after looking at this figure; see below). The two late runs change like the early ones.</p>

<details>
<summary>More figures: the mass spectra, and the change by region and by energy</summary>
<div class="in">

![pi0 and eta mass spectra before and after for four methods with fitted widths.](../../../assets/block-calibration/R221-2-mass-spectra.png)

<p class="figcap"><b>The mass spectra behind the π⁰ and η numbers.</b> π⁰ → γγ (top) and η → γγ (bottom), events with one proton, the same events before and after, each method's own pairs (0.97—1.15 M entries in the π⁰ window); fitted σ in the legends. On each method's own pairs the change spreads −8.2 to −9.1% (π⁰) and −7.3 to −9.4% (η); the same-pairs table above is the like-for-like comparison.</p>

![pi0 widths by pair region before and after for four methods.](../../../assets/block-calibration/BRC-4.png)

<p class="figcap"><b>π⁰ width on the same pairs by where both photons land:</b> crystals −15.5%, glass −6.0% (a third of the glass blocks keep scale 1, and the glass resolution is coarser), crystal-glass boundary −9%, mixed −6% (mean of four methods).</p>

![pi0 width of crystal pairs against lower photon energy, before and after, two methods.](../../../assets/block-calibration/BRC-7.png)

<p class="figcap"><b>Crystal pairs against the lower photon's energy, each method's own pairs.</b> The gain is largest above 2 GeV (3.79 → 3.20 MeV in the highest bin, collaboration's reconstruction), where the block error outweighs the shower's own fluctuation.</p>

![Compton width by expected energy and pi0 crystal-pair width by lower photon energy, before and after.](../../../assets/block-calibration/R221-4-energy.png)

<p class="figcap"><b>The same against energy, same pairs in all methods.</b> Compton scattering 3.11 → 2.28% at 8—9 GeV and 3.16 → 2.30% at 10—11.6 GeV (collaboration's reconstruction); π⁰ crystal pairs −5% at 0.25—0.5 GeV, −14% at 1—1.5 GeV, −18% at 4—6 GeV. The gain grows with energy, as a constant term in the resolution should. (The values differ from the previous figure's because these are the same pairs in all methods.)</p>

</div>
</details>

### Redone selection and peak positions

With the selection run again on the corrected energies, the fitted π⁰ signal stays within 0.23% and the η signal rises by 1.2—1.9%. Peak positions move: on the same pairs π⁰ +0.43 MeV and η +2.6 MeV in all methods, but by region from −1.6 MeV (beam-hole edge) to +1.2 MeV (glass), and the Compton-scattering scale tilts by about 0.6% across 8—11.6 GeV. Each method's energy curve has to be refitted by region and energy before any width or position is final. In the glass, Compton-scattering photons narrow from 4.82—4.91% to 4.44—4.56%.

<a id="review"></a>

## Review: drifting crystal, early and late tables

Each decision of the program gets a **cold review**: a reviewer who did not do the analysis rereads the record, recomputes numbers from the files and lists findings. The review of the table found 12 items, two of them blocking, with the verdict "holds with a change": the claim that a per-block table applied after reconstruction narrows all methods alike holds; the table as fitted does not hold as an input for later steps.

**Crystal (22, 7) ran away.** It is a weak channel: in the fit runs it collects 0.4—0.5 of its neighbours' Compton-scattering photons, in the comparison runs about one eighth. During the 10 passes its high-energy scale ran to 1.77, and its eight neighbours were fitted against that value, ending with their high point 1.7—5.0% below their low point. The guard dropped the crystal's point after the fit but did not refit the neighbours. Crystal (10, 31) is the opposite case: it reads 10—15% high at high energy in both the fit and the comparison runs, and the guard dropped that real point.

![Twenty small histograms of E over E expected for single crystals before and after.](../../../assets/block-calibration/R221-5-blocks.png)

<p class="figcap"><b>Twenty crystals picked by rule, one-table correction</b> (collaboration's reconstruction, 11 early runs; grey before, blue after, dotted the detector median). Of the 478 crystals with 40 or more photons: the 10 largest corrections, the 5 that moved most away from the median, 5 at random; 375 of 478 move closer to the median, and the large corrections are right. The panel titles carry the reading made before the review. The "moved away most" crystals (23, 6) and (21, 7) are neighbours of (22, 7): the fit moved them, and a change between runs does not explain them. Crystal (10, 31) shows a single point 0.986 because the guard dropped its measured 1.153; its histogram is cut at 1.24, so its median 1.141 is biased low.</p>

**The fix.** The table was refitted with (22, 7) held at 1 and the guard inside the passes at 25%; (10, 31) keeps both points (0.986 / 1.153). With (22, 7) held, nothing else ran away: the guard dropped no point in the held-out fits and only glass (21, 17)'s high point (0.61 against 0.74) in the early-and-late table. In the refitted early-and-late table the neighbours' two points now agree: (21, 7) 0.989 / 0.989, (22, 8) 1.039 / 1.038, (23, 7) 1.084 / 1.076.

**Separate early and late tables.** The stated test: fit tables on the fit halves and measure the held-out halves; if the late-only table beats the early-and-late table on the late held-out runs, use one table per run raniod. It does, by 0.17 point.

<div class="tw">
<table>
<caption>Separate early and late tables against one table, held-out fit halves, Compton scattering in the crystals (raw widths)</caption>
<thead><tr><th>Held-out runs</th><th class="r">uncorrected</th><th class="r">table of the same runs (early or late)</th><th class="r">early-and-late table</th><th class="r">table of the other runs (late or early)</th></tr></thead>
<tbody>
<tr><td>late (11 runs)</td><td class="r">3.379%</td><td class="r"><span class="a">2.342%</span></td><td class="r">2.509%</td><td class="r">2.781%</td></tr>
<tr><td>early (37 runs)</td><td class="r">3.202%</td><td class="r"><span class="a">2.337%</span></td><td class="r">2.368%</td><td class="r">3.082%</td></tr>
</tbody>
</table>
</div>

Late-only and early-only crystal scales correlate 0.68 (1304 crystals, rms difference 2.9%). The paired bootstrap that the stated test asked for did not run (the job ran out of memory in its last step); 0.17 point against a test noise of about 0.02—0.04 point for 11 runs is read as passed. The tables for use were then fitted on all early runs (75) and all late runs (22) and the 13 comparison runs measured again on the same events with the same selection.

<div class="tw">
<table>
<caption>Re-measurement on the 13 comparison runs: before → one table → early and late tables (raw widths; Compton errors 0.01 point early, 0.02 late)</caption>
<thead><tr><th>Method</th><th class="r">Compton, 11 early runs</th><th class="r">Compton, 2 late runs</th><th class="r">π⁰ same pairs, early</th><th class="r">π⁰ same pairs, late</th></tr></thead>
<tbody>
<tr><td>collaboration's reconstruction</td><td class="r"><span class="b">3.15</span> → 2.31 → <span class="a">2.28%</span></td><td class="r"><span class="b">3.32</span> → 2.42 → <span class="a">2.04%</span></td><td class="r"><span class="b">6.54</span> → 6.00 → <span class="a">5.98 MeV</span></td><td class="r"><span class="b">6.66</span> → 6.14 → <span class="a">5.96 MeV</span></td></tr>
<tr><td>ILRECO</td><td class="r"><span class="b">3.09</span> → 2.24 → <span class="a">2.22%</span></td><td class="r"><span class="b">3.25</span> → 2.38 → <span class="a">1.98%</span></td><td class="r"><span class="b">6.38</span> → 5.85 → <span class="a">5.83 MeV</span></td><td class="r"><span class="b">6.54</span> → 6.02 → <span class="a">5.79 MeV</span></td></tr>
<tr><td>network, start copy</td><td class="r"><span class="b">3.10</span> → 2.24 → <span class="a">2.22%</span></td><td class="r"><span class="b">3.26</span> → 2.38 → <span class="a">1.98%</span></td><td class="r"><span class="b">6.37</span> → 5.84 → <span class="a">5.83 MeV</span></td><td class="r"><span class="b">6.51</span> → 6.00 → <span class="a">5.77 MeV</span></td></tr>
<tr><td>network, tuned on mixed events</td><td class="r"><span class="b">3.10</span> → 2.25 → <span class="a">2.23%</span></td><td class="r"><span class="b">3.27</span> → 2.39 → <span class="a">1.99%</span></td><td class="r"><span class="b">6.36</span> → 5.84 → <span class="a">5.82 MeV</span></td><td class="r"><span class="b">6.50</span> → 5.99 → <span class="a">5.77 MeV</span></td></tr>
</tbody>
</table>
</div>

On the early runs the block-to-block scatter left is consistent with zero: 0.51% observed against 0.65% expected from statistics alone (one table: 0.63% after removing statistics). The neighbours of crystal (22, 7) sit within −1.1% to +1.6% of the median (one table: +0.7% to +4.6%). Every method changes alike, within 0.03 point. Against the one table, η peaks change by −0.3 to −0.5% on the early runs and by −1.4 to −2.8% on the late runs. The late gain beat the expectation written before the job (2.25—2.32% expected, 1.98—2.04% measured).

<div class="tw">
<table>
<caption>The effect, per reaction: collaboration's reconstruction, early and late tables, 13 comparison runs, same events before and after</caption>
<thead><tr><th>Reaction and sample</th><th class="r">Before → after</th><th class="r">Change</th><th class="r">Standard deviations</th></tr></thead>
<tbody>
<tr><td>γp → γp, crystals, 11 early runs (raw width)</td><td class="r">3.15 ± 0.01 → 2.28 ± 0.01%</td><td class="r">−27.6%</td><td class="r">52</td></tr>
<tr><td>γp → γp, crystals, 2 late runs</td><td class="r">3.32 ± 0.03 → 2.04 ± 0.02%</td><td class="r">−38.5%</td><td class="r">37</td></tr>
<tr><td>π⁰ → γγ, 874 707 same pairs, early</td><td class="r">6.54 ± 0.01 → 5.98 ± 0.01 MeV</td><td class="r">−8.6%</td><td class="r">53</td></tr>
<tr><td>π⁰ → γγ, 197 973 same pairs, late</td><td class="r">6.66 ± 0.02 → 5.96 ± 0.02 MeV</td><td class="r">−10.5%</td><td class="r">31</td></tr>
<tr><td>η → γγ, 124 382 same pairs, early (no calibration input)</td><td class="r">21.48 ± 0.15 → 19.72 ± 0.13 MeV</td><td class="r">−8.2%</td><td class="r">8.7</td></tr>
<tr><td>η → γγ, 28 421 same pairs, late</td><td class="r">21.58 ± 0.32 → 19.57 ± 0.27 MeV</td><td class="r">−9.3%</td><td class="r">4.8</td></tr>
</tbody>
</table>
</div>

Standard deviations: the change over the before and after errors added in quadrature. Before and after use the same events, so this treats correlated numbers as independent and understates the significance; the paired run-by-run change (−0.85 ± 0.016 point for one table, above) is the stricter measure.

<p class="note"><b>A lead, open:</b> the two late runs are now narrower than the early ones (relative widths 1.95—2.00% against 2.19—2.24%). The late table comes from runs close in time to its two test runs; the early table spans 75 runs. Together with the π⁰ step in the run-by-run figure, this points to a drift within the early runs. A table per run or per shorter run range is the test.</p>

<details>
<summary>The other review findings, all accepted</summary>
<div class="in">
<ul>
<li><b>Second route.</b> A second estimate first quoted (correlation 0.98) compared two π⁰-only fits on the same runs. This table against the joint fit correlates 0.84 block by block (rms 2.3% against 0.35% statistical). The two routes agree on the effect, while block by block they differ beyond statistics: the per-block values are validated as a shower-level correction only.</li>
<li><b>The Compton point</b> is judged on Compton-scattering photons, the quantity it is fitted to (on other runs). On the same held-out runs it is worth 0.20 point (2.337% with it, 2.533% with the π⁰ point alone). A one-point against two-point comparison on η and on π⁰ by energy is still owed. <i>Dated note, 16 December 2026:</i> done on the same 13 held-out runs with each block fixed at the middle of its two points (the hand-over gains) against the two-point tables, paired run bootstrap 50: crystal π⁰ width +0.044 / +0.036 / +0.035 / +0.018 / +0.010 / +0.005 MeV with the lower photon at 0.5-0.75 / 0.75-1 / 1-1.5 / 1.5-2 / 2-3 / 3-4 GeV (sd 0.002-0.010), π⁰ positions within 0.02 MeV, η → γγ width +0.02 ± 0.013 MeV (no change), Compton width +0.073 ± 0.011 point. The <a href="../give-back/">give-back page</a> carries the reading.</li>
<li><b>Width definitions</b> were mixed; this page labels raw and relative widths. <b>Convergence</b> (last move 0.34%) was not stated in the record; it is above.</li>
<li><b>Event displays</b> of showers centred on (22, 7) and (10, 31) are owed if the raw-hit records of the comparison runs are on the workstation.</li>
</ul>
</div>
</details>

<a id="fast"></a>

## Fast calibration from a pair table

A π⁰ calibration round normally needs a reconstruction pass of all events: reconstruct, fit the π⁰ peak per block, update the gains, reconstruct again. The extraction files of step A already hold, for every π⁰ pair, both photons' links and the uncorrected mass. Stored once as a **pair table**, they let a round recompute every pair mass from trial block scales without reconstruction.

<figure>
<div class="diagram">
<svg aria-label="Usual calibration loop: reconstruct all events, fit the pi0 peak per block, update gains, repeat; hours per round. Pair-table loop: extract once, then each round computes f per photon from trial scales, recomputes the pair masses and fits the scales; seconds to a minute per round." role="img" viewbox="0 0 800 262">
<defs>
<marker id="arr2" markerheight="7" markerwidth="7" orient="auto-start-reverse" refx="9" refy="5" viewbox="0 0 10 10"><path d="M0,0 L10,5 L0,10 z" fill="currentColor"></path></marker>
</defs>
<g fill="currentColor" font-size="12">
<text font-size="13" font-weight="600" x="10" y="22">Usual: a reconstruction pass in every round</text>
<rect fill="none" height="48" rx="4" stroke="currentColor" stroke-opacity="0.6" width="190" x="10" y="36"></rect>
<text text-anchor="middle" x="105" y="56">reconstruct all events</text>
<text font-size="11" text-anchor="middle" x="105" y="73">gains → hits → showers</text>
<rect fill="none" height="48" rx="4" stroke="currentColor" stroke-opacity="0.6" width="190" x="260" y="36"></rect>
<text text-anchor="middle" x="355" y="56">π⁰ mass per block</text>
<text font-size="11" text-anchor="middle" x="355" y="73">peak or matrix fit</text>
<rect fill="none" height="48" rx="4" stroke="currentColor" stroke-opacity="0.6" width="150" x="510" y="36"></rect>
<text text-anchor="middle" x="585" y="64">new gains</text>
<line marker-end="url(#arr2)" stroke="currentColor" stroke-width="1.5" x1="200" x2="258" y1="60" y2="60"></line>
<line marker-end="url(#arr2)" stroke="currentColor" stroke-width="1.5" x1="450" x2="508" y1="60" y2="60"></line>
<path d="M585,84 L585,100 L105,100 L105,86" fill="none" marker-end="url(#arr2)" stroke="currentColor" stroke-width="1.5"></path>
<text font-size="11.5" text-anchor="middle" x="345" y="115">next round: hours of farm time</text>
<text class="svg-accent" font-size="13" font-weight="600" x="10" y="150">Pair table: store once, then seconds to a minute per round</text>
<rect class="svg-accent-stroke" fill="none" height="56" rx="4" stroke-width="1.8" width="190" x="10" y="164"></rect>
<text text-anchor="middle" x="105" y="184">once: per pair the two</text>
<text text-anchor="middle" x="105" y="199">photons' blocks, energy</text>
<text text-anchor="middle" x="105" y="214">taken from each, m₀</text>
<rect fill="none" height="56" rx="4" stroke="currentColor" stroke-opacity="0.6" width="160" x="250" y="164"></rect>
<text text-anchor="middle" x="330" y="188">f per photon</text>
<text font-size="11" text-anchor="middle" x="330" y="205">Σ(w_b/s_b)/Σw_b</text>
<rect fill="none" height="56" rx="4" stroke="currentColor" stroke-opacity="0.6" width="150" x="450" y="164"></rect>
<text text-anchor="middle" x="525" y="188">pair masses</text>
<text font-size="11" text-anchor="middle" x="525" y="205">m = m₀√(f₁f₂)</text>
<rect fill="none" height="56" rx="4" stroke="currentColor" stroke-opacity="0.6" width="150" x="640" y="164"></rect>
<text text-anchor="middle" x="715" y="188">fit block scales</text>
<text font-size="11" text-anchor="middle" x="715" y="205">median or joint</text>
<line marker-end="url(#arr2)" stroke="currentColor" stroke-width="1.5" x1="200" x2="248" y1="192" y2="192"></line>
<line marker-end="url(#arr2)" stroke="currentColor" stroke-width="1.5" x1="410" x2="448" y1="192" y2="192"></line>
<line marker-end="url(#arr2)" stroke="currentColor" stroke-width="1.5" x1="600" x2="638" y1="192" y2="192"></line>
<path class="svg-accent-stroke" d="M715,220 L715,246 L330,246 L330,222" fill="none" marker-end="url(#arr2)" stroke-width="1.5"></path>
<text class="svg-accent" font-size="11.5" text-anchor="middle" x="522" y="238">next round: no reconstruction</text>
</g>
</svg>
</div>
<figcaption><b>The usual loop and the pair-table loop.</b> Only the stored energies are recomputed: positions and opening angles stay as reconstructed, and blocks entering or leaving a shower when a gain changes are not followed.</figcaption>
</figure>

### Two fits

Both fits exist in the collaboration's reconstruction software (halld\_recon) for the lead-glass FCAL, run there with a reconstruction pass between iterations:

- **Per-block method** (the collaboration's `FCAL_Pi0HFA` plugin fills a π⁰ mass histogram per channel and fits one peak per block). Here: step B with only the π⁰ point, the per-block median, 10 passes. This is the reference.
- **Matrix method** (the collaboration's `FCALgains` plugin): for every π⁰ pair it adds the energy fractions f of all blocks of both photons into one matrix, C = Σ f<sub>i</sub> f<sub>j</sub> m⁴ and D = Σ (m² − m<sub>π⁰</sub>²) m² f<sub>i</sub> over 2800 channels, and solves for all gains together. Here this mathematics runs as a **joint fit** on the pair table.

What is new here is the stored pair table (no reconstruction pass per round), robust weights, and later the Compton-scattering point in the same fit.

<details>
<summary>The joint fit, step by step</summary>
<div class="in">
<ol class="steps">
<li>Unknowns: d<sub>b</sub> = ln s<sub>b</sub> for every block that any pair touches.</li>
<li>Residual per pair: ln(m/peak) with m = m₀√(f₁f₂) and f = Σ(w<sub>b</sub>/s<sub>b</sub>)/Σw<sub>b</sub>. Exact derivative for each photon touching block b: ∂ln m/∂d<sub>b</sub> = −½ (w<sub>b</sub>/s<sub>b</sub>) / Σ<sub>b′</sub>(w<sub>b′</sub>/s<sub>b′</sub>).</li>
<li>Each round (Gauss-Newton): Tukey biweight per pair, W = (1 − u²)² for |u| &lt; 1 with u = residual / (3 robust σ), centred on the corrected peak, so background pairs far from the peak get no weight; solve the sparse weighted least-squares step with LSQR (damping 20 on the step); add the step; normalise each detector to the median scale of its entries. 5 rounds.</li>
<li>Blocks with fewer than 200 entries are reported as unfitted (scale 1). Errors: σ/√(Σ W J²) per block, a diagonal approximation and a lower bound.</li>
<li>Corrected version after the cold review: unfitted blocks held at 1 during the fit (the first version let them float and reset them at the end); a separate robust σ for crystal-crystal, mixed and glass-glass pairs (one global σ cut glass pairs at 2σ and crystal pairs at 5σ); one outer iteration that re-selects the window and band on corrected values and refits.</li>
</ol>
</div>
</details>

### Results on held-out runs

![Bar charts comparing before, per-block peaks and joint fit on held-out early and late runs.](../../../assets/block-calibration/FC-1-held-out.png)

<p class="figcap"><b>Held-out runs, first version of the joint fit.</b> The fits used only π⁰ pairs, so the Compton-scattering panels are an independent check. Early (37 held-out runs): Compton width 3.20 → 2.42% (joint) / 2.51% (per-block median), block scatter 2.35 → 0.80 / 1.03%; π⁰ crystal pairs 2.94 → 2.44 / 2.46%; glass pairs 6.17 → 5.75 / 5.78%. Late (11 held-out runs): Compton 3.38 → 2.27 / 2.45%. Raw widths.</p>

<div class="tw">
<table>
<caption>Corrected joint fit against the per-block median method, four fit splits of the 75 early runs, held-out Compton-scattering photons in the crystals (raw widths)</caption>
<thead><tr><th>Fit split</th><th class="r">uncorrected</th><th class="r">joint fit</th><th class="r">per-block median</th><th class="r">π⁰ per-block spread, crystals: joint / median</th></tr></thead>
<tbody>
<tr><td>standard halves (38 fit, 37 held out)</td><td class="r">3.202%</td><td class="r">2.417%</td><td class="r">2.509%</td><td class="r">0.624 / 0.610%</td></tr>
<tr><td>random halves 1</td><td class="r">3.200%</td><td class="r">2.425%</td><td class="r">2.508%</td><td class="r">0.594 / 0.576%</td></tr>
<tr><td>random halves 2</td><td class="r">3.212%</td><td class="r">2.436%</td><td class="r">2.526%</td><td class="r">0.663 / 0.651%</td></tr>
<tr><td>random halves 3</td><td class="r">3.195%</td><td class="r">2.422%</td><td class="r">2.496%</td><td class="r">0.610 / 0.585%</td></tr>
</tbody>
</table>
</div>

Over the four splits the joint fit leaves held-out Compton-scattering photons 0.085 ± 0.008 point narrower (sd over splits; the halves overlap, so this is a lower bound), and its π⁰ per-block spread 0.017 ± 0.006 point larger. The per-block spread was the measure written before the test, with "joint above the median" as the failure line: **the joint fit failed its stated test** (about 3 sd). The Compton-scattering width was chosen as the judge after the result. Swapping the halves keeps the order (first version of the joint fit: 2.458% against 2.528%).

**The deciding test, written before it ran.** The joint fit uses the blocks of both photons of every pair, often a partner above 3 GeV; the median method uses only the 1—3 GeV photons. Rerun the joint fit with only the 1—3 GeV photons' blocks free. If it keeps at least two thirds of its lead, the joint fit is the better estimator; if its lead vanishes, the lead came from the partner photons.

<div class="tw">
<table>
<caption>The partner-photon test, held-out Compton-scattering photons in the crystals (raw widths; paired test noise 0.002—0.003 point)</caption>
<thead><tr><th>Fit split</th><th class="r">joint fit</th><th class="r">joint fit, only 1—3 GeV photons' blocks free</th><th class="r">per-block median</th></tr></thead>
<tbody>
<tr><td>standard halves</td><td class="r">2.417%</td><td class="r">2.502%</td><td class="r">2.509%</td></tr>
<tr><td>random halves 1</td><td class="r">2.425%</td><td class="r">2.512%</td><td class="r">2.508%</td></tr>
<tr><td>standard halves, by E<sub>miss</sub>: 7—8.5 / 8.5—9.5 / 9.5—10.5 / 10.5—11.6 GeV</td><td class="r">2.32 / 2.42 / 2.48 / 2.56%</td><td class="r">2.40 / 2.50 / 2.58 / 2.66%</td><td class="r">2.40 / 2.52 / 2.58 / 2.66%</td></tr>
</tbody>
</table>
</div>

The lead vanishes: it came from the partner photons' blocks, and the joint fit is not a better estimator of the same information. The lead is the same in every energy bin (0.08—0.10 point), so the test cannot tell the partners' higher energy from their extra photons. For a π⁰-only calibration the per-block median method stays the reference. Both π⁰-only fits are wider than the two-point table with the Compton-scattering point on the same held-out runs (2.337%). The conclusion is to put the extra information into the fit explicitly: the next section.

Learning curve (first version, first runs in run order): 10 fit runs 2.59% (joint) against 2.71% (median), 20 runs 2.58% against 2.70%, 38 runs 2.42% against 2.51%. The expectation "the joint fit needs half the runs" did not hold. The number of fitted crystals also changes along the curve (1370, 1432, 1557), so it mixes run count and the 200-entry threshold.

<details>
<summary>Checks of the fast calibration: settings scan, block-by-block agreement, timings</summary>
<div class="in">

![Bar chart of held-out width for each joint-fit setting, and width against applied strength alpha for both fits.](../../../assets/block-calibration/R223-2-scans.png)

<p class="figcap"><b>Settings and strength (first version, standard halves).</b> Left: one setting changed at a time (damping 5 / 20 / 80, Tukey cut 2 / 3 / 5 σ, entry threshold 50 / 100 / 200 / 400, 5 or 10 rounds): all 2.418—2.433%. Right: the scales applied as s<sup>α</sup>; both fits are best at α = 1, so neither shrinks nor overshoots. The ± in the title is the noise of the held-out runs only (paired bootstrap, 30 resamples); the spread over fit samples is in the four-split table above. This scan grades on the held-out runs, so no setting is chosen from it. The π⁰ per-block spread falls from 0.64% (200 entries) to 0.41% (100) and 0.37% (50), because unfitted blocks stay at 1 but are counted: that measure mostly tracks which blocks were fitted.</p>

![Scatter of joint-fit scales against per-block-median scales, crystals and glass.](../../../assets/block-calibration/FC-3-scales.png)

<p class="figcap"><b>Block by block the two fits agree to an rms of 0.85% (crystals, 1557 blocks) and 1.28% (glass, 1638 blocks)</b>, first version, the same 38 runs. The title's correlation 0.98 compares two π⁰-only fits on the same runs; it is no second route for the two-point table (that comparison gives 0.84).</p>

![Histogram of scale differences, histogram of pulls, and a crystal map of differences.](../../../assets/block-calibration/R223-1-scale-differences.png)

<p class="figcap"><b>How far the two fits differ.</b> Left: robust sd of the difference 0.50% (crystals) and 1.02% (glass). Middle: the difference over both reported errors has a robust sd of 1.18 and 1.39. Both fits use the same pairs, so this should be well below 1: the methods differ as much as two fits on independent samples would. Right: the crystal map; the outer ring sits 0.36% lower in the joint fit, and the largest differences are next to blocks with too few entries (which the first version let float) and around crystal (22, 7) (joint 1.80, median 1.55 on the early runs; neither is its scale, since the fixed 110—160 MeV window cuts a block that far from 1; the late runs give 0.93).</p>

![Bar chart of fit times from two separate farm jobs.](../../../assets/block-calibration/FC-2-time.png)

<p class="figcap"><b>The first timing, withdrawn.</b> 93 s against 1556 s came from two separate farm jobs on possibly different machines; the "17 times faster" reading is withdrawn, because the next figure shows that the machine set the difference.</p>

![Bar chart of fit times measured inside one job for four splits.](../../../assets/block-calibration/R223-3-time-same-job.png)

<p class="figcap"><b>Timed inside one job:</b> the joint fit takes 99—216 s, the median method's 10 passes 51—632 s, and the order flips between machines. Neither fit is shown faster. Both take minutes; a calibration round with reconstruction takes hours of farm time. The speed of the procedure is the pair table.</p>

</div>
</details>

<a id="joint"></a>

## Joint fit of both samples

Asked whether the calibration can be improved, three designs were written independently: this analysis's own and two outside language models' (Codex and Antigravity), from a brief that held numbers only. Codex and Antigravity ranked the same change first: fit the π⁰ pairs and the Compton-scattering photons in one system, using every block of every photon. This analysis's own design had listed it last of eight; it was put first after reading the two outside designs. It replaces the median iteration of step B.

<ol class="steps col">
<li>Per block two unknowns: ln s at 1.8 GeV and at 9.5 GeV, linear in ln E between.</li>
<li>Residuals: ln(m/m<sub>peak</sub>) for every π⁰ pair, with all blocks of both photons and a robust σ per pair class (crystal-crystal, mixed, glass-glass); ln(E·f/E<sub>miss</sub>) for every in-time Compton row (out-of-time rows are left out; the Tukey cut removes most wrong-beam rows).</li>
<li>A prior holding the difference of the two points near 0, σ = 1.5% (the measured per-block difference, fixed before any test).</li>
<li>Blocks below 200 π⁰ entries and 50 effective Compton entries held at 1; weak channels frozen by an occupancy rule (below), and crystal (22, 7).</li>
<li>Gauss-Newton with LSQR (damping 5 on the step), Tukey weights at 3 robust σ, one normalisation shift per detector, until the largest move is under 0.05%.</li>
</ol>

On a toy with injected 3.2% gains it recovers them with slope 0.993—0.994 and an rms difference of 0.7%.

<div class="tw">
<table>
<caption>Held-out Compton-scattering photons in the crystals, relative widths (each divided by its own median), against the two-point table fitted on the same runs</caption>
<thead><tr><th>Held-out split</th><th class="r">uncorrected</th><th class="r">two-point table</th><th class="r">one fit of both samples</th><th class="r">π⁰ crystal pairs, table → joint</th></tr></thead>
<tbody>
<tr><td>early, standard halves (38 fit, 37 held out)</td><td class="r">3.15%</td><td class="r">2.294%</td><td class="r"><span class="a">2.268%</span> (−0.03)</td><td class="r">2.500 → 2.469% (−1.2%)</td></tr>
<tr><td>late, split 1 (11 fit, 11 held out)</td><td class="r">3.37%</td><td class="r">2.331%</td><td class="r"><span class="a">2.071%</span> (−0.26)</td><td class="r">2.436 → 2.373% (−2.6%)</td></tr>
<tr><td>late, split 2</td><td class="r">3.39%</td><td class="r">2.307%</td><td class="r"><span class="a">2.094%</span> (−0.21)</td><td class="r">2.432 → 2.376% (−2.3%)</td></tr>
</tbody>
</table>
</div>

Relative widths are used here because the joint fit leaves the Compton median at 0.99—1.01 and the table at 1.02; a raw width would favour the lower scale by about 3% of itself. Paired test noise: sd 0.007—0.013 point. Glass pairs are equal within 0.3%. The gain is small with 38 fit runs and large with 11: using every photon of every pair and every Compton row matters most when data are few. Against the expectation written before the job: narrower on every split, held (late beyond the stated 0.02—0.08 point); π⁰ crystal pairs narrower, held; the remaining tilt of the Compton median below 0.4%, not held (0.55—0.66%, against the table's 0.21—0.64%). The stated failure line was not met. Two more expectations written before the job were not met on the early split: the block scatter came out 0.94% where 0.4—0.7% was expected (the two-point table gives 0.84%), and the π⁰ peak of all pairs (crystal and glass together) is 2.1% wider than with the table (4.27 against 4.18%), while crystal pairs are 1.1% narrower; on the late splits both are equal or better. **Decided: the joint fit of both samples is the table method, on one condition:** its early and late tables, measured on the 13 comparison runs, must keep π⁰ and η within 1% of the two-point tables and the Compton width no wider; otherwise the two-point early and late tables stay in use.

### Convergence and a corrected rule

**Speed.** The first farm runs took 330—2100 s per round; the early split stopped at the 15-round cap without converging. A profile of one late split showed the solve took 4 s, while rebuilding a 29-million-entry matrix from scratch took 604 s of the 665 s first round. The matrix pattern never changes between rounds, so it is now built once and only its values are refilled. The early split then converged in 22 rounds of 37—39 s (97 million matrix entries, solve 33 s per round), with the same held-out width (2.268%). A late table for use converged in 19 rounds of about 16 s, under the old freeze rule; it is being refitted (below). No GPU is needed for fits of this size.

**The weak-channel rule.** The rule froze a block whose occupancy (photons with it as largest block) was under half the median of its 8 neighbours. It froze 249—294 blocks, among them 146—147 of the 152 outer-ring crystals and most of the glass blocks bordering the crystal insert: their occupancy is low for geometric reasons (edges, the beam hole, the insert border) while the channels themselves work. The held-out results above do not change (Compton-scattering photons do not reach those blocks), but the tables for use would have left the edges uncorrected. The rule now tests only blocks with all 8 neighbours present and occupied; on a toy it still freezes a planted weak crystal at (22, 7) and leaves the outer ring alone.

**Tables for use.** The joint early and late tables, on all early and all late fit runs, are being fitted with the corrected rule and 48 GB of memory (the early table had run out of memory at 24 GB): running since 2026-12-10, 10:29 pm ET, about 1—1.5 h expected. Expected, written before the job: frozen blocks 1—10 per table, convergence within 25 rounds, the early table correlating above 0.95 with the median-iteration early table at the 2 GeV point, the outer ring fitted near 0.92—0.95. Measured on the 13 comparison runs, they are expected 0.01—0.05 point below the median early and late tables early and 0.1—0.25 point below late. Until then the early and late median-iteration tables are the tables in use.

<a id="precision"></a>

## Precision: reference, constants, error budget

Three questions: how well the reference energy of Compton scattering is known, how well the block constants are known, and what the remaining width is made of.

### Reference energy E<sub>miss</sub>

The **tagger** assigns each beam photon the energy of the counter that fired: the microscope (fine counters, 8—9 GeV) and the hodoscope (9—11.5 GeV), about 215 counters. A counter-by-counter tagger error shows as a step between neighbouring counters; the calorimeter's own non-linearity shows as a smooth trend, since the calorimeter cannot know which counter fired. For each counter: the median of E/E<sub>miss</sub> of Compton-scattering photons in the crystals (collaboration's reconstruction, no correction), 97 fit runs, 1000—4000 photons per counter. The energy assigned to a counter moves by up to about 9 MeV (0.1%) between run groups, so counters are matched across runs before they are added.

![Median E over E_miss per tagger counter for early and late runs with a smooth quadratic and residuals showing two dips.](../../../assets/block-calibration/TAG-1-tagger-counters.png)

<p class="figcap"><b>No tagger counter steps out.</b> Top: one point per counter with a smooth quadratic fitted outside the shaded regions; bottom: the residuals. 0 of 213 (early) and 0 of 204 (late) neighbour steps beyond 3σ; χ²/ndf 0.65 outside the shaded regions; scatter beyond statistics 0.05% early, 0 late. Two local dips in early and late runs: where the microscope and hodoscope meet (8.85—9.25 GeV, 26 counters, 8% of the photons) −0.28 ± 0.04% early and −0.24 ± 0.07% late; at the top end (above 11.3 GeV, 1.5% of the photons) −0.15 ± 0.07% and −0.40 ± 0.13%. The smooth trend from 8 to 11.5 GeV is +0.15—0.19% (uncorrected energies).</p>

The tagger is good enough for this calibration. The dips shift 8% of the photons by about −0.3%, adding about 0.08% in quadrature to the reference; no tagger correction is applied, and the dips are noted for the tagger experts. Against the expectation written before the check: no steps and scatter under 0.1%, held; "joining within 0.2%", about held (a 0.24—0.28% dip around the join); the expected smooth trend of −0.5 to −1% did not appear (+0.15%).

The **recoil proton** enters through its kinetic energy, about 0.1 GeV. Against the proton's momentum the median of E/E<sub>miss</sub> falls by 2.9% from 0.25 to 1.0 GeV/c in early and late runs. That alone cannot separate the proton from the calorimeter: at a fixed beam energy two-body kinematics tie the proton's momentum to the photon's angle, so a faster proton also means a photon farther from the beam line, where the uncorrected crystals read lower.

![Median E over E_miss against recoil proton momentum, falling by about 2.9 percent.](../../../assets/block-calibration/TAG-2-proton.png)

<p class="figcap"><b>Against the recoil proton's momentum</b> (crystals, uncorrected): slope −4.8% (early) and −5.0% (late) per GeV/c. Photon position and proton momentum are tied together here, so the next test removes the calorimeter.</p>

The clean test uses no calorimeter energy. Two-body Compton kinematics give the photon energy from the beam energy and the photon angle alone, E<sub>θ</sub> = E<sub>beam</sub> / (1 + (E<sub>beam</sub>/m<sub>p</sub>)(1 − cos θ)), which is compared with E<sub>miss</sub>, the energy that uses the proton.

![Median and width of E_miss over E_theta against proton momentum, flat median, width rising from 0.045 to 0.2 percent.](../../../assets/block-calibration/TAG-3-proton-kinematics.png)

<p class="figcap"><b>The proton is a good reference.</b> The two references agree within 0.03% from 0.3 to 1.2 GeV/c (median 0.99993—1.00024, early and late runs); their spread grows from 0.045% to 0.20% with the proton's momentum, as the momentum resolution does. The 2.9% trend of the previous figure is the calorimeter's response against position, which the block table removes.</p>

<div class="tw">
<table>
<caption>The reference energy: what limits it</caption>
<thead><tr><th>Source</th><th>Size</th><th>Effect on E<sub>miss</sub> near 9.5 GeV</th><th>Basis</th></tr></thead>
<tbody>
<tr><td>tagger counter width (σ = spacing/√12)</td><td>microscope counters 10—12 MeV apart, hodoscope 18—21 MeV</td><td>0.03—0.06% per photon</td><td>measured counter spacing</td></tr>
<tr><td>tagger energy scale</td><td>design accuracy 0.1%</td><td>a common offset cancels (each detector is normalised to median 1); the join dip adds about 0.08% in quadrature</td><td>measured counter by counter: no steps, two dips</td></tr>
<tr><td>recoil proton</td><td>kinetic energy about 0.1 GeV</td><td>E<sub>miss</sub> agrees with E<sub>θ</sub> within 0.03%; spread 0.045—0.20%</td><td>measured without the calorimeter</td></tr>
<tr><td>all inputs together, per photon</td><td>—</td><td>0.11% (crystal photons), 0.21% (glass)</td><td>toy of the standard kinematics, beam 8—9 GeV</td></tr>
</tbody>
</table>
</div>

### Block constants

<div class="tw">
<table>
<caption>How well the per-block scales are known</caption>
<thead><tr><th>Quantity</th><th>Crystals</th><th>Lead glass</th><th>Basis</th></tr></thead>
<tbody>
<tr><td>statistical error per block, 97 runs (median over blocks)</td><td>0.16% (2 GeV point), 0.22% (8.7 GeV point)</td><td>0.36%, 0.67%</td><td>the table's error file; these errors ignore that a block holds only part of the shower and are too small (the two fast fits differ by 1.2—1.4 times their errors on the same pairs)</td></tr>
<tr><td>reproducibility between fit samples of 37—38 runs</td><td>0.42% (median method), 0.34% (joint fit)</td><td>0.86%, 0.62%</td><td>π⁰-only scales of the four fit splits, rms difference over √2; a lower bound (the halves share about half their runs)</td></tr>
<tr><td>block-to-block scatter left on runs not fitted</td><td>0.61—0.67% (one table, 13 runs); 0 within statistics (early and late tables, 11 early runs); 0.85% (early or late table fitted on 38 runs, 37 held out)</td><td>—</td><td>Compton-scattering medians per crystal, statistical part removed</td></tr>
<tr><td>run-to-run stability</td><td>0.43%</td><td>—</td><td>per-run Compton-scattering medians, 11 runs</td></tr>
<tr><td>change at the gain change, early to late runs (2 GeV point)</td><td>2.9% rms, correlation 0.68</td><td>4.4% rms, correlation 0.75</td><td>late-only against early-only table; hence separate early and late tables</td></tr>
<tr><td>energy dependence per block</td><td>1.3% between 2 and 8.7 GeV</td><td>—</td><td>the two points of 1147 crystals (correlation 0.91)</td></tr>
<tr><td>dependence on the reconstruction method</td><td>correlation 0.998—0.9999</td><td>—</td><td>per-crystal medians, four methods</td></tr>
<tr><td>convergence</td><td>first table: last move 0.34% (10 passes); joint fit: under 0.05%</td><td>same</td><td>fit logs</td></tr>
<tr><td>absolute energy scale</td><td colspan="2">not set by the table (each detector normalised to median 1); set by each method's energy curve on the π⁰ position</td><td>by construction</td></tr>
</tbody>
</table>
</div>

### Error budget of the measured width

Each effect shifts a photon's measured energy by a small random amount, E<sub>meas</sub>/E<sub>true</sub> = 1 + δ₁ + δ₂ + … with spreads σ₁, σ₂, …. For independent shifts the cross terms average to zero, so variances add: σ<sub>tot</sub>² = σ₁² + σ₂² + … (**adding in quadrature**; exact for Gaussians). Subtracting a known sum in quadrature from the measured width leaves the part no listed term explains. The budget below is for the one-table result on the 11 early comparison runs (relative widths); it has not been redone for the early and late tables.

<div class="tw">
<table>
<caption>Compton scattering, crystals, after the one-table correction, 11 early comparison runs, relative widths</caption>
<thead><tr><th>Term</th><th class="r">collaboration</th><th class="r">ILRECO</th><th class="r">network, start</th><th class="r">network, tuned</th><th>Basis</th></tr></thead>
<tbody>
<tr><td>calorimeter and reconstruction</td><td class="r">2.22 ± 0.07%</td><td class="r">1.50 ± 0.05%</td><td class="r">1.57 ± 0.05%</td><td class="r">1.58 ± 0.05%</td><td>each method in simulation, same cut (500 photons, 7—10 GeV)</td></tr>
<tr><td>block-to-block scatter left</td><td class="r">0.63%</td><td class="r">0.67%</td><td class="r">0.66%</td><td class="r">0.61%</td><td>measured</td></tr>
<tr><td>run-to-run variation</td><td class="r" colspan="4">0.43%</td><td>measured</td></tr>
<tr><td>response across the block (about 1% higher toward the edge)</td><td class="r" colspan="4">0.29%</td><td>estimate: 1% spread evenly, 1%/√12</td></tr>
<tr><td>energy tilt left (0.6% across 8—11.6 GeV)</td><td class="r" colspan="4">0.17%</td><td>estimate: 0.6%/√12</td></tr>
<tr><td>reference energy</td><td class="r" colspan="4">0.11%</td><td>kinematics toy</td></tr>
<tr class="sum"><td>sum in quadrature</td><td class="r">2.37%</td><td class="r">1.73%</td><td class="r">1.79%</td><td class="r">1.78%</td><td></td></tr>
<tr><td>measured</td><td class="r">2.26 ± 0.01%</td><td class="r">2.21 ± 0.01%</td><td class="r">2.22 ± 0.01%</td><td class="r">2.22 ± 0.01%</td><td>the spectra figure of the results section</td></tr>
<tr><td><b>unexplained, in quadrature</b></td><td class="r">none (sum 0.11 point above)</td><td class="r"><b>1.37%</b></td><td class="r"><b>1.31%</b></td><td class="r"><b>1.32%</b></td><td>estimate; uncertainty about 0.1—0.2 point, mostly from the estimated terms</td></tr>
</tbody>
</table>
</div>

Example, ILRECO: 1.50² + 0.67² + 0.43² + 0.29² + 0.17² + 0.11² = 3.01, √3.01 = 1.73%; measured 2.21² = 4.88; unexplained √(4.88 − 3.01) = 1.37%.

**Reading.** For the collaboration's reconstruction the budget closes: its data width is what its own simulation plus the listed calibration terms give (the sum is 0.11 point high, within the errors of the estimates, which may overlap: run drift and block scatter are partly the same thing). For ILRECO and the networks about 1.3—1.4% in quadrature is not explained by any listed term. Removing all of the 0.67% block scatter left would take ILRECO only from 2.21% to √(2.21² − 0.67²) = 2.11%, and removing every listed calibration term to about 2.03%. Further calibration can therefore gain little; the remaining width points to shower shapes and hit sharing (real crystal showers are 4—11% wider than simulated in their radial moment), which is why the next tests apply the table before clustering and compare fixed hit sums with simulation.

**Limits of the arithmetic.** The robust width equals σ only for a Gaussian; tails make the sums approximate, to about 0.1 point here. Correlated terms add a covariance 2ρσ₁σ₂. A common shift moves the median and leaves the width; the table's normalisation removes it.

<a id="status"></a>

## Result status

Status words on this page:

- <span class="pill ok">measured</span> the number is final for its sample and its named checks are done.
- <span class="pill adopt">adopted</span> decided as the method on held-out tests; its numbers for use are not yet measured.
- <span class="pill pend">provisional</span> a named check is still owed; it is listed beside it.
- <span class="pill no">measured: no</span> the claim was tested and does not hold.

Nothing provisional is used downstream: neither in the training sets of the next program phase nor in the export of the procedure to the program's `ecal-goes-brrr` repository.

<div class="tw">
<table>
<caption>Results, their status, and what closes them</caption>
<thead><tr><th>Result</th><th>Status</th><th>What closes it</th></tr></thead>
<tbody>
<tr><td>Block-to-block scale is 2.06% of the 3.1% width, the same in every method</td><td><span class="pill ok">measured</span></td><td>—</td></tr>
<tr><td>A per-block table applied to finished showers narrows every method alike on runs not fitted</td><td><span class="pill ok">measured</span> cold-reviewed</td><td>—</td></tr>
<tr><td>Widths with the early and late tables, crystal (22, 7) held, guard inside the fit: early 2.22—2.28%, late 1.98—2.04% (raw, 13 comparison runs)</td><td><span class="pill ok">measured</span></td><td>— (the tables in use until the joint tables are measured)</td></tr>
<tr><td>Separate early and late tables are needed (late held-out runs 0.17 point narrower with the late-only table)</td><td><span class="pill pend">provisional</span></td><td>the paired bootstrap of that test, which did not run; read as passed against an estimated test noise of 0.02—0.04 point</td></tr>
<tr><td>The table values as an export or a hit-level input</td><td><span class="pill pend">provisional</span></td><td>each method's energy curve refitted by region and energy; outer crystal ring and extreme glass blocks checked (held at 1 until then); crystals (22, 7), (10, 31) and glass (21, 17), (22, 17), (21, 18), (22, 18) looked at by the experts</td></tr>
<tr><td>Tagger as the reference energy, counter by counter</td><td><span class="pill ok">measured</span></td><td>— (two dips of 0.15—0.40% noted for the tagger experts)</td></tr>
<tr><td>Recoil proton as the reference energy</td><td><span class="pill ok">measured</span></td><td>—</td></tr>
<tr><td>Pair table: calibration rounds without a reconstruction pass</td><td><span class="pill ok">measured</span></td><td>—</td></tr>
<tr><td>π⁰-only joint fit better than the per-block median method</td><td><span class="pill no">measured: no</span></td><td>its lead came from the partner photons; the per-block median stays the π⁰-only reference</td></tr>
<tr><td>Either π⁰-only fit faster than the other</td><td><span class="pill no">measured: no</span></td><td>timings in one job flip between machines</td></tr>
<tr><td>One fit of both samples better than the two-point table (held out: early −0.03, late −0.21 to −0.26 point)</td><td><span class="pill adopt">candidate</span></td><td>adoption withdrawn 11 December after a cold review; median tables per run range in use, then measured on the 13 comparison runs</td></tr>
<tr><td>Error budget: about 1.3% unexplained for ILRECO and the networks</td><td><span class="pill pend">provisional</span></td><td>three terms are estimates; redo with the early and late tables or the joint tables</td></tr>
</tbody>
</table>
</div>

<a id="open"></a>

## Open work

<ol class="steps col">
<li><b>Joint early and late tables.</b> Fitted the night of 10 December; the joint fit is now a candidate. Then measured on the 13 comparison runs for all four methods.</li>
<li><b>Energy curves by region and energy.</b> Each method's energy curve refitted with region and energy dependence, with a table of peak positions before and after; only then is any width or position final.</li>
<li><b>Drift within the early runs.</b> The late runs are now narrower than the early ones, and the π⁰ change steps between runs 132195—132368 and 132429—132464. Test: a table per run or per shorter run range.</li>
<li><b>The table applied to hits, with reclustering.</b> The hit-level factories exist and pass tests on 2000 simulated π⁰ events (one factor per block, s<sub>b</sub> at 2.0 GeV by default). Run on the 13 comparison runs for all four methods; this tests whether ILRECO and the networks recover part of their simulated advantage once raw gains no longer distort how hits are shared between showers. Its cost is measured on one run first.</li>
<li><b>The remaining ~1.3% for ILRECO and the networks.</b> No calibration term explains it. Candidates: real showers wider than simulated, raw gains distorting hit sharing, noise and pile-up. Tests: the hit-level run above, and fixed hit sums (3 × 3, 5 × 5, 7 × 7 blocks) on data against simulation for lateral containment.</li>
<li><b>Smaller terms.</b> The 0.55—0.66% tilt of the Compton-scattering median across energy left after the joint fit, and the in-block response map (expected 0—0.05 point each).</li>
<li><b>Expert looks.</b> Crystal (22, 7) (weak, or dead in part of the runs; on the late runs it fits an ordinary 0.93), crystal (10, 31) (10—15% high at high energy), the alternating glass blocks next to the insert, the outer crystal ring, the tagger dips. The calibration set behind the "before" gains is to be named.</li>
</ol>

<a id="glossary"></a>

## Glossary

<details open="">
<summary>Terms used on this page</summary>
<div class="in">
<dl class="gloss">
<dt>Gain</dt><dd>The per-block constant that turns a block's signal into energy; from the collaboration's calibration database.</dd>
<dt id="g-shower">Shower, cluster, link</dt><dd>A photon's energy deposit over several blocks; the reconstruction's group of hits for one photon; one (block, energy taken) entry of a shower.</dd>
<dt>Block scale s<sub>b</sub></dt><dd>E<sub>measured</sub>/E<sub>true</sub> for photons centred on block b, relative to the detector median.</dd>
<dt id="g-compton">Compton scattering, γp → γp</dt><dd>A beam photon scattering elastically off a target proton; with the tagged beam energy and the recoil proton, the outgoing photon's energy E<sub>miss</sub> is known to 0.1—0.2%.</dd>
<dt>Tagger</dt><dd>The spectrometer that measures each beam photon's energy: the microscope (8—9 GeV) and the hodoscope (9—11.5 GeV). Out-of-time tagger hits estimate the accidental beam photons, which are subtracted.</dd>
<dt>Missing mass squared, MM²</dt><dd>The squared mass of what beam, target and proton leave for the photon; near 0 for Compton scattering.</dd>
<dt>π⁰ → γγ calibration</dt><dd>The standard calorimeter calibration: adjust each block's gain until the two-photon mass of its photons sits at the π⁰ mass.</dd>
<dt>Entry</dt><dd>A 1—3 GeV π⁰ photon counted for its largest block, with a partner centred on another block.</dd>
<dt id="g-width">Robust width; raw, relative; point</dt><dd>Half the 16—84% range of a distribution (σ for a Gaussian, insensitive to tails); raw as measured, relative divided by the median. A change of width in points is in percentage points.</dd>
<dt id="g-scatter">Block-to-block scatter</dt><dd>The spread of the per-block medians over blocks, with the part expected from statistics removed in quadrature.</dd>
<dt>Comparison, fit, held-out, blind runs</dt><dd>Runs kept out of every fit for measuring; runs the tables are fitted on; the half of the fit runs kept out in a split test; runs nobody looks at until the end.</dd>
<dt id="g-period">Gain change, early and late runs</dt><dd>The collaboration set new crystal gains at run 133526. Early runs are the runs of this work before it (132195—132468), late runs the runs from it (133528—133604). Both are run ranges inside the 2025-01 run period, which holds 1154 production runs.</dd>
<dt>Energy curve</dt><dd>Each method's energy correction against the photon energy, fitted to put the π⁰ peak at its mass.</dd>
<dt>Pair table</dt><dd>The stored π⁰ pairs with each photon's blocks and energies, from which a calibration round recomputes masses without reconstruction.</dd>
<dt>Per-block median method, joint fit</dt><dd>Updating each block from the median of its own entries; fitting all block scales at once to all pairs (and, in the adopted version, all Compton-scattering photons) by least squares.</dd>
<dt>Tukey biweight, LSQR, Gauss-Newton</dt><dd>A weight that falls to zero for residuals beyond a cut; an iterative solver for sparse least squares; repeating a linearised least-squares fit until it settles.</dd>
<dt>In quadrature</dt><dd>Adding independent spreads as the square root of the sum of their squares.</dd>
<dt>Cold review</dt><dd>A check of a decision record by someone who did not do the analysis.</dd>
</dl>
</div>
</details>

</div>
