---
title: Calibration
description: How the program calibrates the GlueX forward calorimeter block by block (crystals and lead glass) on the 2025-01 run period, and the evidence, plot by plot, that the new constants measure energies better than the constants in use.
tableOfContents:
  maxHeadingLevel: 3
---

<div class="report">

<div class="answer">

## The answer

<dl>
<dt>What this is</dt>
<dd>New constants for the forward calorimeter of GlueX: one gain per block for the 1596 lead-tungstate crystals and the lead-glass blocks, and one energy-level factor for the crystal energy curve, for runs 132194-132467 and 133526-133606 of the 2025-01 run period. They are fitted from two reactions whose photon energies are known without the calorimeter: π⁰ → γγ and Compton scattering γp → γp.</dd>
<dt>Why they are needed</dt>
<dd>Under the database as it stands, the crystals read off from each other by 3.1-3.5% rms and the glass blocks by 6.1-6.7% rms, ten times the statistical error of one block. In the crystals, two independent reactions find the same blocks off (correlation 0.86-0.90 block by block).</dd>
<dt>What they do</dt>
<dd>Against the database as it stands, on the 96 fit runs, package 1 narrows the crystal Compton-scattering distribution from 3.10% to 2.14% (−31%), the crystal π⁰ peak from 2.94% to 2.40% of its position (−18%) and the glass π⁰ peak from 5.99% to 5.56% (−7%), and moves the crystal π⁰ peak from 138.35 MeV to the π⁰ mass. These runs were used in the fit; on 11 runs that no fit saw, the first block correction narrows the Compton-scattering energy distribution in the crystals from 3.15% to 2.31% (−27%), the π⁰ peak from 6.54 to 6.00 MeV (−8%) and the η peak, never used in any fit, from 21.48 to 19.78 MeV (−8%). Every one of the 13 comparison runs narrows. The pipeline that makes these constants automatically (package 1) gives the same result as the hand-made constants on 13 held-out runs: every measured line within its limit.</dd>
<dt>What is open</dt>
<dd>Package 1 against the database as it stands has not been measured on the held-out runs (that would be a second read of them; the user decides). How the pipeline was run, its limits and what it still lacks: <a href="../calibration-automation/">Calibration automation</a>. Package 1 was loaded into the collaboration's calibration database on 23 December 2026 for its five run ranges (<a href="../give-back/#calibration-database-constants-for-2025-01">Give-back</a>); "the database as it stands" on this page means the database before that load. Five glass blocks with a π⁰ peak 28-47 MeV low are not corrected (they are listed). Of the 1662 production runs of 2025-01, the collaboration has reconstructed 209; package 1 covers 208 of them.</dd>
</dl>

</div>

The [calibration explorer](../calibration-explorer/) shows every block's numbers and the distributions its fit used. Earlier pages carry the full history: [Calibration, early report](../block-calibration/), [Crystal energy corrections](../energy-ecal/), [Lead-glass energy corrections](../energy-fcal/), [Give-back](../give-back/).

## Four sets of constants on this page

Every comparison on this page names which constants it compares. There are four, always called by the same name.

<div class="tw">
<table>
<caption>The constants compared on this page</caption>
<thead><tr><th>Name on this page</th><th>What it is</th><th>Where it comes from</th></tr></thead>
<tbody>
<tr><td><b>the database as it stands</b></td><td>the collaboration's calibration database as of 17 December 2026 (calibration time 2026-12-17 00:00): block gains, per-run scales, the crystal curve entered on 15 December</td><td>the default before package 1 was loaded (23 December); runs outside package 1's ranges still use it</td></tr>
<tr><td><b>the earlier pass</b></td><td>the gains with which the collaboration's skim (a pre-selected subset of 2025-01 events) was reconstructed</td><td>the "before" of the comparison runs (December 10); older than the database as it stands</td></tr>
<tr><td><b>the hand-made package</b></td><td>gains and level factor built step by step by hand in Phase 14 (11-19 December), on the earlier database copies</td><td>the program's first full set</td></tr>
<tr><td><b>package 1</b></td><td>the same steps run as one script pipeline on the database as it stands (Phase 15, 20 December)</td><td>the set loaded into the database on 23 December</td></tr>
</tbody>
</table>
</div>

## 1. Results

This chapter comes first because it shows why the calibration was made. How the constants are made follows in sections 2-8, where the terms used here (Compton scattering, π⁰ → γγ, run ranges, the per-block table, the level) are explained. After the three comparisons, the results are gathered by detector: [ECAL, the crystals](#ecal-lead-tungstate-crystals) and [FCAL, the lead glass](#fcal-lead-glass-blocks).

<a id="against-the-database-as-it-stands"></a>

### Against the database as it stands

**How far blocks are off today.** Under the database as it stands, the block scales fitted on the 97 fit runs spread by 3.1-3.5% rms in the crystals and 6.1-6.7% in the glass; 677-767 crystals and 745-849 glass blocks per run range read more than 2% off. The statistical error of one block is 0.3% (crystals) and 0.6% (glass), so in the crystals the spread is the detector's, not the fit's; Figure CAL-2 in section 5 shows that two independent reactions see the same crystal pattern. In the glass, neighbouring blocks often carry offsets of opposite sign (for example +10.2% next to −31%) that largely cancel in a shower's energy, so the glass spread overstates what a photon sees; for the glass the measure that counts is the narrower π⁰ peak below.

![Histograms of block offsets under the database as it stands, crystals and glass, four run ranges](../../../assets/calibration/CAL-1-offsets.png)

<p class="figcap"><b>Under the database as it stands, blocks read off by 3.1-3.5% (crystals) and 6.1-6.7% (glass) rms.</b> Each histogram: (s − 1) at the middle energy for every block with a fitted point, one run range per column. Grey band: ± the median statistical error of one block. In the glass, offsets of opposite sign in neighbouring blocks cancel in part within a shower. The same numbers per block are in the calibration explorer.</p>

<!-- L0-RESULT -->
**The full chain against the database as it stands.** The 96 fit runs were reconstructed once with the database as it stands. The same showers were then measured twice: with the energies as the database gives them, and with package 1 applied (new block gains through the fitted tables, the crystal level factor 0.976498, the glass construction). Each version selects its own photons and pairs on its own energies; the counts differ by under 2%. The tables were fitted on these runs, so this is an in-sample measurement; the out-of-sample evidence follows in the next two sections and shows changes of the same size.

<div class="tw">
<table>
<caption>The database as it stands → package 1, 96 fit runs, the collaboration's reconstruction (fit errors below 0.01 MeV and 0.01 point; errors from the run-to-run scatter in the next table)</caption>
<thead><tr><th>Reaction and measurement</th><th class="r">database as it stands → package 1</th><th class="r">change</th><th class="r">sample</th></tr></thead>
<tbody>
<tr><td>γp → γp, crystals: relative width of E/E_miss</td><td class="r"><span class="b">3.10%</span> → <span class="a">2.14%</span></td><td class="r">−31%</td><td class="r">607 700 net photons</td></tr>
<tr><td>γp → γp, lead glass: relative width of E/E_miss</td><td class="r"><span class="b">5.35%</span> → <span class="a">4.74%</span></td><td class="r">−11%</td><td class="r">45 900 net photons</td></tr>
<tr><td>π⁰ → γγ, both photons in crystals, 0.5-4 GeV: width / position</td><td class="r"><span class="b">2.94%</span> → <span class="a">2.40%</span></td><td class="r">−18%</td><td class="r">3.01 / 3.06 million pairs</td></tr>
<tr><td>π⁰ → γγ, both photons in glass, 0.5-4 GeV: width / position</td><td class="r"><span class="b">5.99%</span> → <span class="a">5.56%</span></td><td class="r">−7%</td><td class="r">2.07 million pairs</td></tr>
<tr><td>π⁰ → γγ, crystals: peak position</td><td class="r"><span class="b">138.35 MeV</span> → <span class="a">135.00 MeV</span></td><td class="r">π⁰ mass 134.977</td><td class="r"></td></tr>
<tr><td>π⁰ → γγ, glass: peak position</td><td class="r"><span class="b">135.35 MeV</span> → <span class="a">135.44 MeV</span></td><td class="r">glass level held</td><td class="r"></td></tr>
</tbody>
</table>
</div>

The crystal π⁰ peak of the database as it stands sits 2.5% high (138.35 MeV); package 1 puts it at 135.00 MeV through the level factor. The widths below are given as width over position, so the level change does not enter them.

![pi0 mass spectra of the database as it stands and package 1 with fits, crystals and glass](../../../assets/calibration/L0-1-mass.png)

<p class="figcap"><b>π⁰ → γγ: package 1 narrows the crystal peak by 18% and the glass peak by 7% (width over position) and moves the crystal peak to the π⁰ mass.</b> Pairs with both photons of 0.5-4 GeV in the crystals (top) or in the glass (bottom), events with one proton, 96 fit runs. Left: the database as it stands; right: package 1. Red: the fit (Gaussian peak and quadratic background), with position and width on each panel; dotted: the background; dashed: 134.977 MeV. The Gaussian lies slightly under the highest bins in both versions.</p>

![Compton ratio distributions of the database as it stands and package 1, crystals and glass](../../../assets/calibration/L0-2-compton.png)

<p class="figcap"><b>Compton scattering: the crystal distribution narrows from 3.10% to 2.14% and its peak rises by half on the same number of photons; the glass from 5.35% to 4.74%.</b> E/E_miss of single Compton photons, accidental beam photons subtracted, 96 fit runs. Red line: the median with its error; dotted: ratio 1. The crystal median moves from 1.010 to 0.988 with the level factor (set on the π⁰ peak); the glass median stays at 0.969.</p>

![Bar charts of pi0 width over position per lower photon energy bin, crystals and glass](../../../assets/calibration/L0-3-bins.png)

<p class="figcap"><b>The gain is there at every photon energy and grows with energy in the crystals: −11% at 0.5-0.75 GeV, −20% at 2-4 GeV.</b> π⁰ width over position per bin of the lower photon's energy, each bin fitted separately, 96 fit runs; the number above each pair is the change with package 1. Glass: −6% to −8% in every bin. A gain that grows with energy is what correcting block-to-block errors (a constant term of the resolution) should give.</p>

**How sure.** The errors above are statistical errors of the fits; runs differ from each other by more than that. Resampling the 96 runs (200 draws with replacement, the same draw for both versions) gives the error of each change from the run-to-run scatter. Every change is 20-75 times that error.

<div class="tw">
<table>
<caption>Change from the database as it stands to package 1 with its run-to-run error, 96 fit runs (π⁰ widths here are the pair-weighted mean of six energy bins 0.5-4 GeV, each bin fitted, so they differ slightly from the single fit above)</caption>
<thead><tr><th>Reaction and measurement</th><th class="r">database as it stands</th><th class="r">package 1</th><th class="r">change ± error</th><th class="r">in errors</th></tr></thead>
<tbody>
<tr><td>γp → γp, crystals: relative width</td><td class="r">3.105%</td><td class="r">2.141%</td><td class="r">−0.964 ± 0.013 point</td><td class="r">75</td></tr>
<tr><td>γp → γp, lead glass: relative width</td><td class="r">5.349%</td><td class="r">4.739%</td><td class="r">−0.610 ± 0.029 point</td><td class="r">21</td></tr>
<tr><td>π⁰ → γγ, crystals: width / position</td><td class="r">2.957%</td><td class="r">2.415%</td><td class="r">−0.542 ± 0.009 point</td><td class="r">63</td></tr>
<tr><td>π⁰ → γγ, lead glass: width / position</td><td class="r">6.004%</td><td class="r">5.564%</td><td class="r">−0.440 ± 0.005 point</td><td class="r">83</td></tr>
<tr><td>π⁰ → γγ, crystals: peak position, 0.5-4 GeV</td><td class="r">138.35 MeV</td><td class="r">135.00 MeV</td><td class="r">−3.35 ± 0.01 MeV</td><td class="r"></td></tr>
<tr><td>γp → γp, lead glass: median</td><td class="r">0.9694</td><td class="r">0.9693</td><td class="r">−0.0001 ± 0.0003</td><td class="r">0.3</td></tr>
</tbody>
</table>
</div>

The hand-made package gives the same changes within these errors (crystal Compton width −0.962, crystal π⁰ −0.536, glass π⁰ −0.445 point), as the held-out score found.

**Where the narrowing comes from.** A package changes two things: the per-block gains and one factor on the crystal energy curve (the level). A control on the hand-made package took its block gains without the level and compared them with the database as it stands and with the full package, on the same 96 fit runs (50 resamplings of the runs). The block gains alone narrow the crystal Compton width by 0.963 ± 0.011 point and the crystal π⁰ width over position by 0.536 ± 0.008 point; adding the level changes them by +0.001 ± 0.001 and +0.000 ± 0.001 point while it moves the crystal π⁰ peak from 138.08 to 135.02 MeV. The narrowing is the block gains'; the level sets the scale. The same rows with the share term and with the older August reconstruction are on the [Calibration automation](../calibration-automation/#five-calibrations-on-the-same-96-fit-runs) page.

### On runs no fit saw: the block correction

These numbers are from the first block correction (December 10; one table for all runs, fitted on the 97 fit runs), applied to the 13 comparison runs that the fit never saw. "Before" is the earlier pass. The same photons and the same pairs enter before and after.

<div class="tw">
<table>
<caption>One table, 11 early comparison runs, the collaboration's reconstruction (statistical errors 0.01 point for Compton, 0.01 MeV for π⁰, 0.12-0.15 MeV for η)</caption>
<thead><tr><th>Measurement</th><th class="r">earlier pass → block correction</th><th class="r">change</th><th class="r">sample</th></tr></thead>
<tbody>
<tr><td>Compton scattering γp → γp, crystals: relative width of E/E_miss</td><td class="r"><span class="b">3.15%</span> → <span class="a">2.31%</span></td><td class="r">−26.7%</td><td class="r">42 791 net photons</td></tr>
<tr><td>block-to-block scatter of the Compton median, crystals</td><td class="r"><span class="b">2.06%</span> → <span class="a">0.63%</span></td><td class="r">−69%</td><td class="r">same photons</td></tr>
<tr><td>π⁰ → γγ peak width, same pairs</td><td class="r"><span class="b">6.54 MeV</span> → <span class="a">6.00 MeV</span></td><td class="r">−8.3%</td><td class="r">874 707 pairs</td></tr>
<tr><td>η → γγ peak width, same pairs (never fitted)</td><td class="r"><span class="b">21.48 MeV</span> → <span class="a">19.78 MeV</span></td><td class="r">−7.9%</td><td class="r">124 382 pairs</td></tr>
</tbody>
</table>
</div>

The η peak, which gave the fit no input, narrows as much as the π⁰: the correction measures the blocks, not the π⁰ mass. The two late comparison runs change the same way (Compton 3.25-3.32% → 2.38-2.42%, π⁰ −7.9%). Three other reconstruction methods tested at the time narrow by the same amounts.

![Bar charts: Compton width and block scatter before and after for four methods](../../../assets/block-calibration/BRC-3.png)

<p class="figcap"><b>Compton scattering in the crystals: width −27% and block scatter 2.06% → 0.63%, every method alike.</b> Before (grey), after (blue); 42 791 net photons, 11 early comparison runs.</p>

![Four histograms of E measured over E expected, before and after](../../../assets/block-calibration/R221-1-compton-spectra.png)

<p class="figcap"><b>The distributions behind the widths: the peak narrows and both tails shrink.</b> E/E_miss of Compton photons in the crystals, before (grey) and after (blue), 42 791 net photons per method; leftmost column: the collaboration's reconstruction.</p>

![Bar charts of pi0 and eta peak widths before and after on the same pairs](../../../assets/block-calibration/BRC-6.png)

<p class="figcap"><b>π⁰ → γγ −8.3% and η → γγ −7.9% on the same photon pairs.</b> 874 707 π⁰ pairs and 124 382 η pairs, events with one proton, 11 early comparison runs.</p>

![pi0 and eta mass spectra before and after for four methods with fitted widths](../../../assets/block-calibration/R221-2-mass-spectra.png)

<p class="figcap"><b>The mass spectra behind the π⁰ and η numbers, with their fits.</b> Upper row π⁰, lower row η; each column one reconstruction method (leftmost: the collaboration's); the same events before and after; fitted σ in the legends.</p>

![Per-run changes of Compton width and pi0 width for 13 runs and four methods](../../../assets/block-calibration/R221-3-run-by-run.png)

<p class="figcap"><b>Every one of the 13 comparison runs narrows, in every method.</b> Paired change per run. Compton width, collaboration's reconstruction: −0.90 ± 0.05 point over the 11 early runs (run-to-run sd 0.16; without the outlier 132464, which has the fewest photons, −0.85 ± 0.016). π⁰ width −0.54 ± 0.015 MeV.</p>

![Compton width by expected energy and pi0 crystal-pair width by lower photon energy, before and after](../../../assets/block-calibration/R221-4-energy.png)

<p class="figcap"><b>The gain grows with energy, as a constant term in the resolution should.</b> Compton 3.11 → 2.28% at 8-9 GeV and 3.16 → 2.30% at 10-11.6 GeV; π⁰ crystal pairs −5% at 0.25-0.5 GeV, −14% at 1-1.5 GeV, −18% at 4-6 GeV. Same pairs in all methods.</p>

### On runs no fit saw: automated constants against hand-made constants

Package 1 runs the hand-made package's steps as one script pipeline, on the database as it stands (page [Calibration automation](../calibration-automation/)). On the 13 held-out runs, read once with a scoring rule fixed before the read, the two are equal: every scored line is inside its limit. The crystal Compton relative width goes 2.106% → 2.105% (limit 0.05 point), and the π⁰ width over position changes by under 0.005 point in crystals and glass (limit 0.07 point). Package 1's glass energy scale sits 0.11-0.18% higher. The score, its figures and the guard lines are on the [Calibration automation](../calibration-automation/#automated-constants-against-hand-made-constants-on-runs-no-fit-saw) page.

Package 1 measures the same on the held-out runs as on the fit runs, so the improvement measured in sample on the fit runs carries over to runs the fit never saw:

<div class="tw">
<table>
<caption>Package 1 on the fit runs and on the held-out runs (same fits: Gaussian peak and quadratic background; photons 0.5-4 GeV)</caption>
<thead><tr><th>Measurement</th><th class="r">96 fit runs</th><th class="r">13 held-out runs</th><th class="r">database as it stands, 96 fit runs</th></tr></thead>
<tbody>
<tr><td>π⁰ → γγ, crystals: width / position</td><td class="r">2.403%</td><td class="r">2.398%</td><td class="r">2.944%</td></tr>
<tr><td>π⁰ → γγ, glass: width / position</td><td class="r">5.558%</td><td class="r">5.556%</td><td class="r">5.994%</td></tr>
<tr><td>γp → γp, crystals: relative width</td><td class="r">2.14%</td><td class="r">2.11%</td><td class="r">3.10%</td></tr>
<tr><td>γp → γp, glass: relative width</td><td class="r">4.74%</td><td class="r">4.87%</td><td class="r">5.35%</td></tr>
</tbody>
</table>
</div>


### ECAL: lead-tungstate crystals

The 1596 lead-tungstate crystals of the inner insert. The numbers of the sections above, gathered for this detector.

<div class="tw">
<table>
<caption>ECAL crystals: the database as it stands → package 1 on the 96 fit runs (in sample), and package 1 on the 13 held-out runs (out of sample). π⁰ photons 0.5-4 GeV, one fit each; errors of the change from 200 resamplings of the runs.</caption>
<thead><tr><th>Reaction and measurement</th><th class="r">database as it stands, fit runs</th><th class="r">package 1, fit runs</th><th class="r">change</th><th class="r">in errors</th><th class="r">package 1, held-out runs</th></tr></thead>
<tbody>
<tr><td>γp → γp: relative width of E/E_miss</td><td class="r"><span class="b">3.10%</span></td><td class="r"><span class="a">2.14%</span></td><td class="r">−31% (−0.964 ± 0.013 point)</td><td class="r">75</td><td class="r">2.11%</td></tr>
<tr><td>π⁰ → γγ: width / position</td><td class="r"><span class="b">2.94%</span></td><td class="r"><span class="a">2.40%</span></td><td class="r">−18% (−0.542 ± 0.009 point)</td><td class="r">63</td><td class="r">2.40%</td></tr>
<tr><td>π⁰ → γγ: peak position (π⁰ mass 134.977 MeV)</td><td class="r"><span class="b">138.35 MeV</span></td><td class="r"><span class="a">135.00 MeV</span></td><td class="r">−2.4% (−3.35 ± 0.01 MeV)</td><td class="r"></td><td class="r">134.96 MeV</td></tr>
<tr><td>γp → γp: median of E/E_miss</td><td class="r"><span class="b">1.010</span></td><td class="r"><span class="a">0.988</span></td><td class="r">set by the level factor</td><td class="r"></td><td class="r">0.986</td></tr>
</tbody>
</table>
</div>

- **Why the crystals needed it.** Under the database as it stands, crystal scales spread by 3.1-3.5% rms (677-767 crystals per run range more than 2% off), ten times the 0.3% error of one block. Two independent reactions find the same crystals off.
- **Out of sample.** On 11 early comparison runs the fit never saw, the first block correction (10 December, against the earlier pass) narrows the Compton width 3.15% → 2.31% (−27%) and the block-to-block scatter of the Compton median 2.06% → 0.63%. Package 1 measures the same widths on the held-out runs as on the fit runs.
- **Energy dependence.** The π⁰ narrowing grows from −11% at 0.5-0.75 GeV to −20% at 2-4 GeV, as a correction of block-to-block errors (a constant term of the resolution) should.
- **Scale.** The crystal π⁰ peak sat 2.5% high; one factor on the crystal energy curve (0.976498) puts it at the π⁰ mass. It moves the scale and leaves the widths unchanged.
- **Open.** In the first gain set (runs 132194-132333), 19 crystals, mostly in the edge row, keep the gain in force, 10-14% below the hand-made package's.


### FCAL: lead-glass blocks

The lead-glass blocks around the insert. The numbers of the sections above, gathered for this detector.

<div class="tw">
<table>
<caption>FCAL lead glass: the database as it stands → package 1 on the 96 fit runs (in sample), and package 1 on the 13 held-out runs (out of sample). π⁰ photons 0.5-4 GeV, one fit each; errors of the change from 200 resamplings of the runs.</caption>
<thead><tr><th>Reaction and measurement</th><th class="r">database as it stands, fit runs</th><th class="r">package 1, fit runs</th><th class="r">change</th><th class="r">in errors</th><th class="r">package 1, held-out runs</th></tr></thead>
<tbody>
<tr><td>γp → γp: relative width of E/E_miss</td><td class="r"><span class="b">5.35%</span></td><td class="r"><span class="a">4.74%</span></td><td class="r">−11% (−0.610 ± 0.029 point)</td><td class="r">21</td><td class="r">4.87%</td></tr>
<tr><td>π⁰ → γγ: width / position</td><td class="r"><span class="b">5.99%</span></td><td class="r"><span class="a">5.56%</span></td><td class="r">−7% (−0.440 ± 0.005 point)</td><td class="r">83</td><td class="r">5.56%</td></tr>
<tr><td>π⁰ → γγ: peak position (π⁰ mass 134.977 MeV)</td><td class="r"><span class="b">135.35 MeV</span></td><td class="r"><span class="a">135.44 MeV</span></td><td class="r">level held</td><td class="r"></td><td class="r">135.84 MeV</td></tr>
<tr><td>γp → γp: median of E/E_miss</td><td class="r"><span class="b">0.9694</span></td><td class="r"><span class="a">0.9693</span></td><td class="r">−0.0001 ± 0.0003</td><td class="r">0.3</td><td class="r">0.9658</td></tr>
</tbody>
</table>
</div>

- **Why the glass needed it.** Under the database as it stands, glass scales spread by 6.1-6.7% rms (745-849 blocks per run range more than 2% off). Neighbouring blocks often carry offsets of opposite sign that cancel in part within a shower, so the narrower π⁰ peak is the measure that counts for the glass.
- **Energy dependence.** The glass π⁰ narrows by 6-8% in every photon-energy bin.
- **Scale.** The glass level is held (section 7): the Compton median stays at 0.969, about 3% low, while the π⁰ peak sits 0.3% above the π⁰ mass. The two reactions disagree on the glass level, and that disagreement is open.
- **Coverage.** 1300-1526 of the 2360 glass positions get a fitted value; outer blocks see too few photons and keep their gain, and blocks under the insert have no data. Five glass blocks (3915, 4342, 4343; 3238 and 3503 in the late runs) keep a π⁰ peak 28-47 MeV low.

## 2. What is calibrated

The forward calorimeter is a wall of blocks facing the beam. Its centre is an insert of lead-tungstate (PbWO₄) crystals of about 2 cm (the ECAL, 40 × 40 positions, 1596 crystals, a 2 × 2 beam hole); around it are lead-glass blocks of 4.0157 cm on a 59 × 59 grid (the FCAL; its gain table has 2800 rows, of which about 2360 positions lie outside the insert). A photon makes a shower that spreads over several blocks. The reconstruction groups the blocks of one shower into a cluster and turns their signals into one photon energy in three steps:

<div class="formula">E_b = g_b · c_run · A_b                       block energy: gain × per-run scale × signal amplitude
E_c = Σ_b E_b                              cluster sum
E_γ = F(E_c)                               energy curve: corrects leakage and readout thresholds
F(E) = p1·E + p2·√E + p3/E + p4/E²          crystals; p = (0.987547, 0.118819, −0.00468018, 0.000359699) in the database as it stands</div>

This calibration produces the block gains g_b (both detectors) and a level factor for the crystal curve (one number multiplying p1-p4). It keeps the shape of both curves, the per-run scales and the glass curve of the database as it stands.

**Why the gains have to be right to a few tenths of a percent.** A wrong gain shifts every photon whose shower touches the block by the block's share of the error. The toy calculation below adds a random error to every gain and recomputes two widths: a 1% random gain error widens the crystal Compton distribution by 0.12 percentage point, twice the smallest change the program's scoring rule counts.

![Bar chart: increase of the crystal pi0 width and the Compton width for random gain errors of 0.5 to 3 percent](../../../assets/calibration/XR-T1.png)

<p class="figcap"><b>Gain errors of 1% already cost a visible part of the resolution (toy simulation).</b> 400 000 toy photons per bar; start values: crystal π⁰ width 2.95 MeV, crystal Compton relative width 2.11%. Assumed energy sharing: 70% in the largest block, 7.5% in each of four neighbours. Shows the order of magnitude only.</p>

## 3. Two reactions with known photon energy

A calibration needs photons whose energy is known without the calorimeter.

- **π⁰ → γγ.** The two-photon mass m = √(2E₁E₂(1 − cos θ₁₂)) must equal the π⁰ mass, 134.977 MeV. If a block reads high by a factor s, the mass of a pair with one photon in that block comes out high by √s. The opening angle comes from the shower positions and the vertex, so the mass constrains the product of the two energies. Photons of 1-3 GeV are used; their median energy in a block, E_lo, is about 1.8 GeV.
- **Compton scattering γp → γp.** A beam photon of known energy (from the tagger, at least 8 GeV) scatters off a target proton; the recoil proton is measured by the tracking detectors, so the scattered photon's energy E_miss follows from energy and momentum conservation before the calorimeter is read. The ratio E/E_miss measures the block directly, near 9.5 GeV (E_hi). Few photons reach the glass at these energies: only blocks near the insert get a Compton point.
- **η → γγ** (548 MeV) is used in no fit. It is the independent check: if the constants were tuned to the π⁰ peak only, the η peak would not narrow.

<details>
<summary>Exact selections</summary>
<div class="in">

**Photons.** The collaboration's reconstruction's photons in time with the beam bunch; showers matched to charged tracks are removed. Each photon's block energies (its links) come from the hit dump of the same reconstruction pass; w_b is the energy the shower takes from block b over the shower's summed taken energy. A photon belongs to the block of its largest link.

**Compton scattering (the high-energy point):** one proton; exactly one shower of at least 0.25 GeV in the crystals or glass and no other above 0.05 GeV; a tagged beam photon of at least 8 GeV with missing mass squared |MM²| < 0.15 GeV²; the shower within 4 mrad of the missing momentum. Accidental beam photons are subtracted: in-time combinations weigh +1, out-of-time ones (6-18 ns, six bunches) weigh −1/6. In this one-photon sample 34% of the in-time combinations are accidental. A block's count is the effective number of entries (Σw)²/Σw².

**π⁰ → γγ (the low-energy point):** one proton; exactly two photons above 0.25 GeV in the crystals or 0.10 GeV in the glass; pair mass 110-160 MeV on the energies of the current pass. Each photon of 1-3 GeV whose partner's largest block is a different block is an **entry** of its own block.

</div>
</details>

## 4. Runs and run ranges

All data are production runs of the 2025-01 run period (11.7 GeV beam, hydrogen target) from the collaboration's skim. 110 runs are used: 97 **fit runs** that the constants are fitted on and 13 **held-out runs** (132195 132272 132273 132298 132308 132345 132368 132429 132447 132462 132464 133583 133597) that no fit sees and that are read once per decision. The database changes its gain sets at runs 132334, 132360, 132398 and 133526; the fit uses four **run ranges** and fits one table per range.

<div class="tw">
<table>
<caption>Run ranges, fit runs and the gain sets the new gains are written for</caption>
<thead><tr><th>Run range</th><th>Fit runs</th><th class="r">Number</th><th>Gain sets of the database it covers</th></tr></thead>
<tbody>
<tr><td>132194-132333</td><td>132251-132331</td><td class="r">25</td><td>132194-132333</td></tr>
<tr><td>132334-132397</td><td>132335-132396</td><td class="r">25</td><td>132334-132359 and 132360-132397</td></tr>
<tr><td>132398-132467</td><td>132399-132468</td><td class="r">25</td><td>132398-132467 (fit run 132468 has a gain set of its own in the database and is not in the package)</td></tr>
<tr><td>133526-133606</td><td>133528-133604</td><td class="r">22</td><td>133526-133606</td></tr>
</tbody>
</table>
</div>

![Every run used, at its run number, with its number of pre-selected events; fit and held-out runs marked, run ranges labelled, gain changes drawn](../../../assets/calibration/XR-1.png)

<p class="figcap"><b>The 110 runs, their run ranges and the gain changes of the database.</b> Event counts are of the pre-selected sample. Between the two panels the sample has no runs.</p>

One table per run range is used because the calibration signals move little from run to run inside a range: the per-run scatter below is 0.3-0.5%, against block offsets of several percent. The crystal Compton level drifts smoothly by up to about 1.4% inside a range; this calibration does not correct per run.

![Per-run deviation of three signals from their run-range mean, for the 97 fit runs](../../../assets/calibration/XR-22.png)

<p class="figcap"><b>The three calibration signals scatter from run to run by 0.33% (crystal π⁰), 0.47% (glass π⁰) and 0.48% (crystal Compton).</b> Deviation from the run-range mean, per fit run in run order; dotted lines separate the run ranges. The crystal Compton level drifts smoothly; the π⁰ peaks jump from run to run. Made on the previous pass with the database constants of that time; 97 fit runs, no held-out run.</p>

The second range straddles the database's gain change at 132360. The fit measures one table for it and writes it into both gain sets; two tables split at 132360 were tried and dropped (decisions EC-D-431, EC-D-437).

![For each block, the database gain valid from run 132360 divided by the gain valid before](../../../assets/calibration/XR-13.png)

<p class="figcap"><b>What changed at run 132360 in the database.</b> Gain from 132360 divided by the gain before, per block; upper panel crystals, lower panel glass rows. Stored constants only.</p>

<a id="the-per-block-fit"></a>

## 5. The per-block fit

### Model

Each block b gets an energy scale s_b(E): the factor by which it reads high (s > 1) or low (s < 1) under the constants in use. It is measured at two energies when both reactions reach the block and is linear in ln E between them:

<div class="formula">s_b(E) = s_lo                                         E ≤ E_lo  (median energy of the block's π⁰ entries, about 1.8 GeV)
s_b(E) = s_lo + (s_hi − s_lo)·ln(E/E_lo)/ln(E_hi/E_lo)   E_lo < E < E_hi
s_b(E) = s_hi                                         E ≥ E_hi  (median E_miss of the block's Compton photons, about 9.5 GeV)
only a π⁰ point: s_lo at all energies; only a Compton point: s_hi; neither: 1 (the block keeps its gain)
corrected photon energy: E' = E · Σ_b w_b / s_b(E) / Σ_b w_b</div>

A point exists when the block has at least 200 π⁰ entries or at least 50 effective Compton entries. One crystal (row 22, column 7) is masked.

### Algorithm

The fit is iterative because a π⁰ pair involves two blocks: correcting one block moves its partners' masses too.

1. **Extraction, per fit run.** Each photon with its links, each Compton row (with its accidental weight) and each π⁰ pair is written once (farm, one file per run).
2. **Pass 0.** No table: every block has s = 1.
3. **Pass k.** Apply the table of pass k − 1 to every photon (the formula above). For each block:
   - Compton point: r_hi = weighted median of E'/E_miss of its photons, divided by the detector's median; s_hi ← s_hi · r_hi.
   - π⁰ point: r_lo = median of m·√(f₁f₂)/peak over its entries, where f₁, f₂ are the two photons' current corrections and peak is the median over all entries; s_lo ← s_lo · r_lo² (a block scale s moves the pair mass by √s).
4. **Normalise.** Each detector's points are divided by their photon-weighted median, so the table carries the block pattern only; the overall energy level is set afterwards by the energy curve (section 5).
5. **Repeat** for 10 passes or until no block moves by more than the tolerance.
6. **One re-selection round.** The π⁰ pairs are selected again on the corrected energies (110-160 MeV on the corrected mass, 1-3 GeV on the corrected energy) and the fit is repeated. A block that loses its π⁰ point only through the re-selection keeps its first-round point (the **keep-first fallback**). Then one more fit runs on the last selection with those blocks **held** at their values, so that their neighbours are fitted against them (the **hold**).
7. **Guard.** A block whose two points disagree by more than 25% keeps its π⁰ point alone.

Medians are used instead of means so that the non-Gaussian tails of the distributions (shower leakage, background under the π⁰ peak, accidental Compton rows) do not pull the result.

### What the fit sees in one block

The next figure shows the raw material for two glass blocks: the pair masses of the pairs in which a 1-3 GeV photon has its largest deposit in the block. A normally responding block has its peak inside the window; the second block sits 25-28 MeV low and keeps most of its pairs below the window's lower edge.

![Two-photon mass for two single glass blocks, a normal one and block 4343](../../../assets/calibration/XR-6.png)

<p class="figcap"><b>The π⁰ peak of one block, before any table.</b> Upper panel: a normally responding glass block. Lower panel: glass block 4343 (two positions away). Shaded: the 110-160 MeV window inside which the fit counts entries. 97 fit runs.</p>

The [calibration explorer](../calibration-explorer/) shows the same distributions for every block and run range, before and after its table: tap a block, and below its card the π⁰ pair mass and the Compton ratio E/E_miss of that block are drawn with their medians.

### How many entries a block has

![Number of pi0 entries per block in the 25 fit runs 132251-132331](../../../assets/calibration/XR-7.png)

<p class="figcap"><b>Nearly all crystals have 600-800 π⁰ entries per run range; glass blocks range from a handful to more than 1400.</b> Dashed: the 200 entries a block needs for a π⁰ point. 25 fit runs 132251-132331; counts from the draft tables of this pass (one re-selection round).</p>

<div class="tw">
<table>
<caption>Blocks with a fitted point in package 1 (a block without a point keeps the gain in force)</caption>
<thead><tr><th>Run range</th><th class="r">Crystals with a point (of 1596)</th><th class="r">of which with a Compton point</th><th class="r">Glass blocks with a point (of 2360)</th><th class="r">of which with a Compton point</th></tr></thead>
<tbody>
<tr><td>132194-132333</td><td class="r">1434</td><td class="r">848</td><td class="r">1526</td><td class="r">39</td></tr>
<tr><td>132334-132397</td><td class="r">1427</td><td class="r">765</td><td class="r">1415</td><td class="r">23</td></tr>
<tr><td>132398-132467</td><td class="r">1427</td><td class="r">717</td><td class="r">1309</td><td class="r">18</td></tr>
<tr><td>133526-133606</td><td class="r">1426</td><td class="r">673</td><td class="r">1300</td><td class="r">6</td></tr>
</tbody>
</table>
</div>

### The re-selection and its fallback

The first round selects pairs on uncorrected energies. A block far off has its pairs partly outside the 110-160 MeV window, so its first value is biased toward the window. The re-selection round fixes that; where the re-selected block falls under 200 entries, the first-round value is kept. The figure tests this on the 40 block-and-range readings concerned.

![Peak positions of 40 block readings re-selected without and with the fallback](../../../assets/calibration/BS-kept-first.png)

<p class="figcap"><b>With the keep-first fallback, all 40 readings land within 1 MeV of the normal blocks; without it, 10 of 40.</b> 40 block and run-range readings, 178-213 pairs each in 110-160 MeV. Red line: the level of normal blocks; shaded: the middle 68% of normal blocks.</p>

### Blocks the fit cannot reach

Five glass blocks have a real π⁰ peak 28-47 MeV below the π⁰ mass before any table: 3915, 4342 and 4343 in every run range (peak near 107 MeV), 3238 (near 95 MeV) and 3503 (near 88 MeV) in the late runs only. Their pairs lie mostly under the window, so the fit gives them no correct point. Package 1 keeps their gain in force and lists them; whether they stop the hand-over is a decision of the user.

![pi0 mass of five far-off glass blocks in the four run ranges, before any table](../../../assets/calibration/FW-nl.png)

<p class="figcap"><b>Five glass blocks peak 28-47 MeV low; 3238 and 3503 lost about 30% of their response at or after run 133526.</b> Rows: the blocks; columns: the four run ranges. Orange: the 110-160 MeV window; black line: 134.977 MeV. 97 fit runs, before any table.</p>

### Two independent reactions agree

The strongest check of the block pattern uses the crystals that have both points. The π⁰ point (photons near 1.8 GeV) and the Compton point (photons near 9.5 GeV) come from different events, different reactions and different photon energies. If the offsets were noise or an artefact of one reaction, the two would not agree.

![Scatter of the pi0 point against the Compton point per crystal in the four run ranges](../../../assets/calibration/CAL-2-two-points.png)

<p class="figcap"><b>The two reactions find the same crystals off: correlation 0.86-0.90 over 673-848 crystals per run range.</b> Each dot is one crystal with both points under the database as it stands; dashed: equal values; red: straight-line fit (slope 0.88-0.91). The rms difference, 1.6-1.9%, is larger than the combined statistical error of about 0.5%: part of a block's offset depends on energy, which is why the model keeps two points.</p>

## 6. Crystal energy curve and level

The table carries the block pattern with a median of 1 per detector, so a separate step sets the energy level. The crystal curve of the database as it stands (entered 15 December) keeps its shape; all four parameters are multiplied by one level factor so that the crystal π⁰ peak of the 97 fit runs, after the block tables, sits at 134.977 MeV:

<div class="formula">peak after the tables, 97 fit runs, 4 017 584 pairs:  138.2255 ± 0.0018 MeV
level factor = 134.977 / 138.2255 = 0.976498       new parameters = 0.976498 × (p1, p2, p3, p4)</div>

![The crystal curve as photon energy over cluster sum, as stored and times a level factor](../../../assets/calibration/XR-17.png)

<p class="figcap"><b>The curve adds 10% to a 1 GeV cluster sum and 3% to a 9 GeV sum; the level factor shifts it by one common number.</b> Upper: the curve as stored. Lower: times a level factor. Shaded: the energies the two reactions cover. The lower panel was drawn with the previous pass's factor 0.977881; package 1 uses 0.976498 (0.14% lower).</p>

The shape is checked on pairs of two photons of nearly equal energy (where the π⁰ peak measures each photon's energy directly) and on Compton photons.

![Crystal pi0 peak position for equal-energy pairs against energy, and Compton median](../../../assets/calibration/XR-23.png)

<p class="figcap"><b>Shape check of the crystal curve.</b> Upper: fitted crystal π⁰ peak position for pairs of two photons of nearly equal energy, against that energy, with the number of pairs per point. Lower: median E/E_miss of Compton photons in the crystals. Made on the previous pass with an earlier curve; the database as it stands already holds the corrected curve of 15 December.</p>

## 7. Lead glass: ring and square patterns, level held

Most glass blocks get only a π⁰ point, and their table values show smooth patterns over the face: a trend with the distance from the beam and an excess along the axes at 68-84 cm. Smooth structure of this kind belongs to the energy curve and the shower leakage, and the block fit cannot fix it; the block table should carry the block-to-block pattern only. Package 1 therefore builds the glass gains in three steps (construction "CSL"), from the table files only:

1. **Circular radius.** r_b = 4.0157 cm × √((row − 29)² + (col − 29)²). At knots 45, 50, …, 115 cm, L(knot) = median of ln s over the fitted glass blocks within ±7.5 cm (knots with fewer than 40 blocks dropped); ln k(r) is piecewise linear between the knots and constant beyond; s′ = s / k(r_b).
2. **Square radius.** q_b = 4.0157 cm × max(|row − 29|, |col − 29|), knots 44, 48, …, 112 cm, window ±6 cm, the same median rule; three rounds of backfitting alternate the square and the circular function.
3. **Level.** Each range's fitted glass rows are multiplied by exp(c_r), where c_r is the π⁰-entry-weighted mean of ln(1/s′) over the range's fitted glass blocks. Afterwards photons see on average no change of the glass energy scale, so the glass curve of the database stays valid. c_r = +0.29%, +0.49%, +0.50%, +0.37% in the four run ranges (1300-1526 fitted glass blocks, 0.70-1.00 million π⁰ entries per range).

The figures of this construction are on the page [Lead-glass energy corrections](../energy-fcal/).

## 8. From tables to gains

<div class="formula">new gain_b = gain in force_b / s_b(E_ref),    E_ref = √(E_lo · E_hi)   (the geometric middle of the two points)
crystals: as written;   glass: after ring and square removal and level hold
blocks without a point: the gain in force</div>

The database holds one gain per block, so the two-point scale is collapsed at the middle energy. The package has one gain file per detector and gain set (five sets: 132194-132333, 132334-132359, 132360-132397, 132398-132467, 133526-133606), the crystal curve times 0.976498, and no per-run glass scales. Run 132468 and runs from 133607 on are not covered. 19 crystals of the first gain set (mostly the edge row) have 150-199 π⁰ entries, under the 200 floor, and keep the gain in force; their gain in package 1 is 0.86-0.90 of the hand-made package's, which fitted them (the low tail in the next figure).

![Histograms of new gain over the hand-made package's gain, per gain set and detector](../../../assets/calibration/PK-1.png)

<p class="figcap"><b>Package 1 against the hand-made package: the typical gain moves by less than 0.3%, the spread is 0.6-1.9%.</b> Every channel's gain in package 1 divided by its gain in the hand-made package, minus one; columns: gain sets, rows: detectors; logarithmic counts, values beyond ±10% piled at the edges. The crystals of the first gain set have a low tail (19 channels beyond 10%, mostly the edge row); four glass channels have gains between 2.0 and 2.9 in both packages.</p>

## 9. Limits and open items

- **In the database for five run ranges only.** Package 1 was loaded on 23 December 2026 for 132194-132467 and 133526-133606; the other runs of 2025-01 keep the earlier constants, so the crystal scale steps by about 2.3% at the edges.
- **Fit runs and held-out runs.** The direct comparison with the database as it stands is on the 96 fit runs, in sample; the same comparison on the 13 held-out runs would be a second read of them, which the user decides. The out-of-sample evidence is the earlier pass against the block correction on the comparison runs (same size of change) and package 1 equal to the hand-made package on the held-out runs.
- **Far-off glass blocks.** Five glass blocks (3915, 4342, 4343; 3238 and 3503 in the late runs) keep their gain in force and stay 28-47 MeV low in their π⁰ peak.
- **Glass coverage.** 1300-1526 of the 2360 glass positions get a fitted value; the outer blocks see too few photons and keep their gain. Glass blocks under the insert (max(|x|, |y|) < 41.8 cm) have no data.
- **Run coverage.** Of the 1662 production runs of 2025-01, the collaboration has reconstructed 209 (the skim); package 1 covers 208 of them (not run 132468, which has a gain set of its own in the database). The other 1453 runs have no reconstruction to fit or check.
- **Nothing is calibrated per run.** One table holds for its run range; the per-run scales of the database stay as they are. Per-crystal Compton medians move from run to run by 0.43%, against 2.06% from crystal to crystal (earlier pass).
- **ILRECO.** The energy curve of the program's island reconstruction (ILRECO) for package 1 is fitted and closed on four of five checks; at the edge between crystals and glass it differs from the default by +1.19%, where simulation shows the default 2.0 ± 0.7% low. It was loaded on 23 December for runs 132194-132467 and 133526-133606 ([Calibration automation](../calibration-automation/#ilreco-calibration-file)).

![Run coverage of the 2025-01 run period by the constants](../../../assets/calibration/COV-1-coverage.png)

<p class="figcap"><b>Which runs the constants cover, by gain set.</b> Blue: reconstructed by the collaboration and covered by package 1. Red (run 132468, too small to see): reconstructed, not covered. Grey: no collaboration reconstruction yet; dark grey runs are marked good in the run conditions database, light grey are not. Triggers from the run conditions database as of 2026-12-11.</p>

<details>
<summary>For experts: scripts, files and records</summary>
<div class="in">

All paths are in the program's repository (halld-goes-brrr) unless marked.

- **Extraction and fit:** `scripts/ecal/1060_brc_fit.py` (model, iteration, guard), `scripts/ecal/1070_fastcal.py` (re-selection, keep-first, hold), `scripts/ecal/1101_p14_calib.py refit` (the Phase 15 fit), farm extracts `phase14/p15-s2/extract/<run>.npz`.
- **Tables:** `space-ecal/internal/phase15-pipeline/pk/on-rs1kh2/blockcorr-table-median-nl-<range>.txt` with `-errors.txt` and `refit-<range>.yaml` (fit run lists). Table line: block, s_lo, E_lo, s_hi, E_hi; "1 1.8 1 1.8" = no point.
- **Level:** `pk/level/level.yaml` (peak 138.2255 MeV, 4 017 584 pairs, level 0.976498).
- **Glass construction:** `pk/glass/construction-CSL.yaml`, scripts 1190, 1198, 1195.
- **Package:** `pk/package/constants/` (one file per database entry and gain set, `MANIFEST.sha256`), build script `pk/build.sh`.
- **Held-out score:** scorer `scripts/ecal/1327_p15_score_a.py`, noise file `sa/sigma0.yaml`, result `sa/score.yaml` (md5 c61350d6); decision record `internal/decisions/S9-package1/`.
- **Comparison with the database as it stands:** expectation 83 (`space-ecal/phase15-pipeline/expectation-83.md`); farm job 17304253 (1101 measure with the identity curve on the 96 fit runs, 21 December), copied by `1189` so that its 'before' histograms read as a version; package 1 = the L2p histograms of job 17277950; figures and fits `scripts/ecal/1337_p15_l0_figs.py` (1110's peak fit, quadratic background, as the held-out score), run-to-run errors `scripts/ecal/1336_p15_l0_read.py` (200 resamplings of the 96 runs). Numbers: `/data/halld-goes-brrr/ecal/phase15/l0/figs/L0-figs.yaml`, `l0/read/`.
- **Per-block distributions in the explorer:** `1101_p14_calib.py blockhist` on the fit runs of each range, converted by `site/scripts/calib-explorer-hists.py` (this site).
- **Figures CAL-1 and CAL-2:** drawn from the explorer's block tables (`site/public/calib-explorer/range-*.json`).
- **Decisions:** EC-D-449 (blocks without a point keep the gain in force), EC-D-472 (re-selection, keep-first, hold), EC-D-478 (far-off blocks, draft), EC-U-456 (the scoring rule), expectation-75 (level), -77 (package), -78 (closure), -81 (held-out score).

</div>
</details>

</div>
