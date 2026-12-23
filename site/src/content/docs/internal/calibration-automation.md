---
title: Calibration automation
description: The calibration rebuilt as a script pipeline and run for the 2025-01 run period on the live database; how its package compares with the hand-made one and with the database as it stands, and what is still missing.
tableOfContents:
  maxHeadingLevel: 3
---

<div class="report">

<div class="answer">

## The answer

<dl>
<dt>What was done</dt>
<dd>The program's calibration of the forward calorimeter (crystal block gains, lead-glass block gains, the crystal energy level) was rebuilt as a pipeline of scripted stages with checks between them, and run for the 2025-01 run period on the collaboration's live database (snapshot of 17 December 2026). Earlier passes had used a database copy pinned to August. The output, package 1, is a folder of constants in the collaboration's file formats.</dd>
<dt>In the database since 23 December 2026</dt>
<dd>After the collaboration's green light, package 1 was loaded into the collaboration's calibration database for five run ranges: 132194-132333, 132334-132359, 132360-132397, 132398-132467 and 133526-133606. They hold 273 of the 1662 physics runs of 2025-01; the other runs keep their earlier constants. The entries, and what to know when using them: <a href="../give-back/#calibration-database-constants-for-2025-01">Give-back</a>. The calibration of the whole run period is in progress.</dd>
<dt>Same as the hand-made package</dt>
<dd>On 13 held-out runs that no fit saw, package 1 and the hand-made package of the previous phase are equal within limits fixed before the measurement: crystal Compton relative width 2.106% → 2.105% (limit 0.05 point), crystal and glass π⁰ width over position within 0.005 point (limit 0.07 point). Package 1's glass energy scale sits 0.11-0.18% higher, close to the limit of its guard.</dd>
<dt>Far better than the database as it stands</dt>
<dd>On the 96 runs the gains were fitted on (in sample), package 1 narrows the crystal Compton distribution from 3.10% to 2.14% and the crystal π⁰ peak from 2.96% to 2.42% of its position. The narrowing comes from the block gains; the one-factor level step moves the scale but not the widths.</dd>
<dt>What is missing</dt>
<dd>No held-out measurement against the database as it stands exists on today's reconstruction. The scripts that write the job lines were added after this run and checked against it, with no farm job run from them yet; nobody outside the program has run the pipeline on a second period. The effect of each accepted change has not been measured by removing it from package 1. No run has been reconstructed from the main database since the load. The phase was closed with these gaps listed (22 December); they carry over to the next phase.</dd>
</dl>

</div>

The methods, the per-block fits and the comparison plots in detail are on the [Calibration](../calibration/) page; every block's numbers are in the [calibration explorer](../calibration-explorer/).

## The calibrations compared

<div class="tw">
<table>
<caption>Names used on this page</caption>
<thead><tr><th>Name</th><th>What it is</th></tr></thead>
<tbody>
<tr><td><b>the database as it stands</b></td><td>the collaboration's calibration database as of 17 December 2026, before package 1 was loaded; no program constants</td></tr>
<tr><td><b>the hand-made package, today's pass</b></td><td>the previous phase's package, built step by step by hand, applied on the reconstruction made with the live database</td></tr>
<tr><td><b>the hand-made package, August pass</b></td><td>the same package on the older reconstruction made with the August database copy (other glass energy curve, older reconstruction code)</td></tr>
<tr><td><b>package 1</b></td><td>the pipeline's output</td></tr>
<tr><td><b>package 1 + share term</b></td><td>package 1 with the program's share term, a correction that depends on how a shower splits its energy between blocks; it has no place in the database and is not part of the package</td></tr>
</tbody>
</table>
</div>

## The pipeline

A stage starts when the stage before it has passed its check, written down before the stage runs.

<div class="tw">
<table>
<caption>The stages, as run for 2025-01</caption>
<thead><tr><th>Stage</th><th>What happens to the data</th><th>Where</th></tr></thead>
<tbody>
<tr><td>inputs</td><td>run lists (97 fit runs, 13 held-out runs), run ranges, database snapshot, calibration time, reconstruction code</td><td>a configuration file</td></tr>
<tr><td>reconstruction</td><td>the collaboration's reconstruction of 110 runs on the live database; records of photons, Compton events and π⁰ pairs</td><td>farm, 4 573 core-hours</td></tr>
<tr><td>extract</td><td>per fit run: photons with their block contributions, Compton events, π⁰ pairs</td><td>farm</td></tr>
<tr><td>block tables</td><td>per block and run range, the median ratio of measured to expected energy at two energies, collapsed to one gain per block</td><td>farm, then workstation</td></tr>
<tr><td>crystal level</td><td>the crystal energy curve times one factor (0.976498), set so that the crystal π⁰ peak sits at the π⁰ mass</td><td>workstation</td></tr>
<tr><td>glass gains</td><td>glass tables with ring and square patterns removed; glass level held</td><td>workstation</td></tr>
<tr><td>package</td><td>gains and curve file in the collaboration's text formats, README, checksums</td><td>workstation</td></tr>
<tr><td>closure</td><td>the package loaded into a database copy and reconstructed, compared shower by shower with the program's own chain</td><td>farm</td></tr>
<tr><td>score</td><td>the package against the hand-made one on the 13 held-out runs, by a rule written before the measurement, read once</td><td>farm</td></tr>
</tbody>
</table>
</div>

**Closure.** On four fit runs, the loaded package and the program's chain agree shower by shower: crystal median residual at most 0.016%, spread (IQR) at most 0.22%, glass 0.000%, 98.9-99.4% of showers matched. 7-8% of glass showers and 20-25% of crystal showers differ by more than 1 MeV; for crystal showers of several GeV that is inside the 0.22% spread.

## Automated constants against hand-made constants, on runs no fit saw

**How to read.** Three lines decide: the crystal Compton relative width, and the π⁰ width over position in crystals and in glass. Five guards must hold: the π⁰ peak positions in crystals and glass, the Compton medians in crystals and glass, and the change of the crystal Compton width between early and late runs. Each line is the change from the hand-made package to package 1 (positive is worse), compared with a limit fixed in advance. Its noise comes from 400 sets of fit runs sized like the held-out set. Both packages are measured on the same reconstruction and the same 13 runs.

![Each scored line as change over its limit, with noise bars](../../../assets/calibration/S9-1-lines.png)

<p class="figcap"><b>Every line sits inside its limit: package 1 equals the hand-made package on the held-out runs.</b> Each point is the change from the hand-made package to package 1 in units of the line's limit (worse to the right), with its noise as an error bar. The closest to its limit is the glass Compton median (0.00177 against 0.002).</p>

<div class="tw">
<table>
<caption>The held-out score, 13 runs (change = package 1 − hand-made package)</caption>
<thead><tr><th>Line</th><th class="r">change</th><th class="r">limit</th><th class="r">noise</th><th>result</th></tr></thead>
<tbody>
<tr><td>crystal Compton relative width, point</td><td class="r">−0.0017</td><td class="r">0.05</td><td class="r">0.0069</td><td>equal</td></tr>
<tr><td>crystal π⁰ width / position, point</td><td class="r">−0.0047</td><td class="r">0.07</td><td class="r">0.0041</td><td>equal</td></tr>
<tr><td>glass π⁰ width / position, point</td><td class="r">+0.0052</td><td class="r">0.07</td><td class="r">0.0022</td><td>equal</td></tr>
<tr><td>crystal π⁰ position, 0.5-1 / 1-2 / 2-4 GeV, MeV</td><td class="r">−0.030 / −0.018 / +0.022</td><td class="r">0.25</td><td class="r">0.03-0.04</td><td>kept</td></tr>
<tr><td>glass π⁰ position, 0.5-4 GeV, MeV</td><td class="r">+0.161</td><td class="r">0.25</td><td class="r">0.034</td><td>kept</td></tr>
<tr><td>crystal Compton median (after the declared level change)</td><td class="r">+0.00100</td><td class="r">0.002</td><td class="r">0.00010</td><td>kept</td></tr>
<tr><td>glass Compton median</td><td class="r">+0.00177</td><td class="r">0.002</td><td class="r">0.00026</td><td>kept</td></tr>
<tr><td>late − early crystal Compton width, point</td><td class="r">+0.0089</td><td class="r">0.15</td><td class="r">0.0079</td><td>kept</td></tr>
</tbody>
</table>
</div>

![pi0 mass on the held-out runs, hand-made package and package 1, crystals and glass, with fits](../../../assets/calibration-pipeline/S9-2-mass.png)

<p class="figcap"><b>π⁰ → γγ on the 13 held-out runs: the two packages give the same peaks; package 1 moves the glass peak up by 0.16 MeV.</b> Photons of 0.5-4 GeV, crystals above, glass below; left the hand-made package, right package 1; fit curve, position and width on each panel.</p>

![Compton ratio on the held-out runs, hand-made package and package 1](../../../assets/calibration-pipeline/S9-3-compton.png)

<p class="figcap"><b>Compton scattering on the 13 held-out runs: the same widths in both packages.</b> Measured over predicted photon energy, crystals and glass; median and relative width on each panel.</p>

The glass scale of package 1 sits 0.11-0.18% higher than the hand-made package's. It is attributed to the re-selection of π⁰ pairs in the block fit (a declared step of package 1), from a comparison of the glass gains of the changed blocks (+0.12% early runs, +0.23% late runs); the step has not been removed and measured on its own. Two outside readings (Codex, Antigravity) of the score agree on "equal" and both flag this shift.

## Five calibrations on the same 96 fit runs

**How to read.** Each bar is one calibration measured on the same 96 fit runs; smaller is better. These are the runs the gains were fitted on, so the comparison is in sample. The August-pass bars come from the older reconstruction, which uses another glass energy curve and selects slightly different events (crystal pairs +0.8%, glass pairs +1.3%). Width over position of the π⁰ is the pair-weighted mean of six energy bins, 0.5-4 GeV.

![Bar charts of four widths for five calibrations](../../../assets/calibration-pipeline/R-1-rows.png)

<p class="figcap"><b>Package 1 and the hand-made package give the same widths, far below the database as it stands; the share term narrows only the crystal Compton peak.</b> Values on the bars, in %.</p>

<div class="tw">
<table>
<caption>Paired changes, 96 fit runs, with the run-to-run error (200 resamplings of the runs), in points</caption>
<thead><tr><th>Comparison</th><th class="r">crystal Compton width</th><th class="r">crystal π⁰ w/p</th><th class="r">glass Compton width</th><th class="r">glass π⁰ w/p</th></tr></thead>
<tbody>
<tr><td>package 1 − the database as it stands</td><td class="r">−0.964 ± 0.013</td><td class="r">−0.542 ± 0.009</td><td class="r">−0.610 ± 0.029</td><td class="r">−0.440 ± 0.005</td></tr>
<tr><td>hand-made package: August pass − today's pass</td><td class="r">−0.000 ± 0.001</td><td class="r">+0.000 ± 0.0003</td><td class="r">−0.175 ± 0.011</td><td class="r">+0.074 ± 0.002</td></tr>
<tr><td>share term: package 1 + share term − package 1</td><td class="r">−0.128 ± 0.004</td><td class="r">+0.012 ± 0.001</td><td class="r">0.000</td><td class="r">0.000</td></tr>
</tbody>
</table>
</div>

The hand-made package and package 1 agree within 0.006 point on the crystal widths and the glass π⁰; on the glass Compton width they differ by 0.017 point (4.723% against 4.739%).

### Where the narrowing comes from

A package differs from the database as it stands in two ways: the per-block gains, and one factor on the crystal energy curve (the level step). A control on the hand-made package took its block gains without its level step and compared them with the database and with the full package (50 resamplings of the runs):

<div class="tw">
<table>
<caption>Control on the hand-made package, 96 fit runs, in points</caption>
<thead><tr><th>Comparison</th><th class="r">crystal Compton width</th><th class="r">crystal π⁰ w/p</th></tr></thead>
<tbody>
<tr><td>block gains only − the database as it stands</td><td class="r">−0.963 ± 0.011</td><td class="r">−0.536 ± 0.008</td></tr>
<tr><td>full package − block gains only (the level step)</td><td class="r">+0.001 ± 0.001</td><td class="r">+0.000 ± 0.001</td></tr>
</tbody>
</table>
</div>

The narrowing in relative width is in the block gains. The level step moves the scale (crystal π⁰ peak 138.08 → 135.02 MeV, crystal Compton median 1.011 → 0.988) and changes the relative widths by under 0.002 point. Package 1's own level step was not removed in this way.

### The hand-made package on the August pass

![Compton ratio of the hand-made package on today's pass and on the August pass](../../../assets/calibration-pipeline/A-2-compton.png)

<p class="figcap"><b>Crystals unchanged; with the August glass curve the glass Compton median falls to 0.915 and the glass peak narrows (4.55% against 4.72%).</b> Hand-made package on today's pass (left) and on the August pass (right), 96 fit runs; crystals above, glass below.</p>

![pi0 width over position per energy bin, hand-made package on both passes](../../../assets/calibration-pipeline/A-3-bins.png)

<p class="figcap"><b>Crystals equal within 0.1% in every bin; with the August glass curve the glass π⁰ peak is 0.7-2.6% wider below 3 GeV.</b> π⁰ width over position per bin of the lower photon's energy; the number above each pair is the change.</p>

The October glass curve, which package 1 uses, is better on the scale (glass Compton median 0.968 against 0.915) and on the π⁰ peak. The August curve gives the narrower glass Compton peak (−0.175 point). These glass differences include the older reconstruction code and its slightly different event selection, not only the curve. The choice of glass curve stays open: the October curve is the collaboration's, and the program has not refitted it.

### The share term

![Compton ratio with package 1 and with package 1 plus the share term](../../../assets/calibration-pipeline/L2c-2-compton.png)

<p class="figcap"><b>The share term narrows the crystal Compton distribution from 2.14% to 2.01%; the glass does not change.</b> Package 1 (left) and package 1 + share term (right), 96 fit runs.</p>

![pi0 width over position per energy bin, package 1 with and without the share term](../../../assets/calibration-pipeline/L2c-3-bins.png)

<p class="figcap"><b>On the crystal π⁰ peak the term trades: 1.1-1.2% narrower below 1 GeV, 0.7-1.1% wider above 1.5 GeV.</b> Per bin of the lower photon's energy; glass unchanged.</p>

The term narrows the crystal Compton peak by 0.128 ± 0.004 point, as in the previous phase, and widens the crystal π⁰ width over position by 0.012 ± 0.001 point (small, but 20 times its error). It raises the crystal π⁰ peak by 0.07 MeV. It stays in the program's own chain: simulation gives it the opposite sign, and the database has no place for it.

## ILRECO calibration file

The program's island reconstruction (ILRECO) needs its own energy curve. It was fitted against the default reconstruction on the same events, with a glass threshold of 0.50 GeV (the default reconstruction has no usable glass π⁰ below about 0.25 GeV). The file is valid only with package 1's gains. Its closure test met four of five checks; for events with one photon in each detector the two reconstructions differ by +0.38%, and by +1.19% at the edge between crystals and glass. In simulation the default reconstruction reads 2.0 ± 0.7% low at that edge and ILRECO is within 0.2 ± 0.4%, so the file was handed to the ILRECO work as a candidate, with the edge noted. It was not loaded with package 1 but later the same day, 23 December, for runs 132194-132467 and 133526-133606 (assignments 839909-839912). The version of the ILRECO plugin it was fitted with was merged into halld_recon that day ([Joining and separation](../ilreco-joining/)).

## Limits and open items

- **In sample.** The comparison with the database as it stands is on fit runs. A held-out measurement of it on today's reconstruction would be a further use of the held-out runs; the user decides.
- **Glass scale.** Package 1's glass reads 0.11-0.18% above the hand-made package, near its guard. The glass Compton median reads 0.969 in both packages; the glass level is held by design.
- **Two crystal scales.** With the crystal π⁰ peak at the π⁰ mass (135.00 MeV), the crystal Compton median reads 0.988, 1.2% below 1. The level follows the π⁰ by design; the difference between the two reactions is measured, not explained.
- **Fit shrink.** In an injection test the block fit recovered 0.967-0.970 of a known crystal scale: it shrinks deviations by about 3%. Package 1 does not correct for it.
- **Effect of each change.** No accepted change (the live database pass, the level step, the π⁰ re-selection, the glass switch in the fit) was removed from package 1 and measured on its own.
- **Pipeline.** In this run several stages used hand-written job lines, and the gain-change run 133526, the run-range bounds and the 8 reconstruction chunks were written in the scripts. Since 22 December one script sets a new period's folders and run numbers and another writes the job lines ([Calibration how-to](../calibration-guide/)); for 2025-01 they reproduce the fit lines and the ten gain files. No farm job has been run from them, and nobody has run a second run period yet.
- **Coverage.** Package 1 covers five gain ranges, runs 132194-132467 and 133526-133606; run 132468 and runs from 133607 on are not covered.
- **Not read.** The η → γγ check listed for the score was not measured.

<details>
<summary>For experts: records, scripts and files</summary>
<div class="in">

All paths are in the program's repository (halld-goes-brrr). Record codes: EC-U user's words, EC-D decisions, EC-Q open questions; L0 database as it stands, L1 hand-made package on today's pass, A on the August pass, L2p package 1, L2c with the share term.

- **Phase report (record):** `space-ecal/internal/phase15-pipeline/report.md`; cold review `space-ecal/phase15-pipeline/cold-review-report.md`; outside readings of the fit-run rows `space-ecal/internal/decisions/P15-context-rows/`; table of all Phase 15 expectations, cold reviews and slips `space-ecal/internal/phase15-pipeline/report-sources/expectations-table.md` (37 files: 8 with every line met, 22 with some line missed).
- **Runbook:** `space-ecal/phase15-pipeline/runbook.md` (version 1, with the list of what the driver still lacks).
- **Held-out score:** rule `space-ecal/phase15-pipeline/expectation-81.md` (EC-U-456), scorer `scripts/ecal/1327_p15_score_a.py` (md5 b41626c9), noise `sa/sigma0.yaml` (56a2e767), result `sa/score.yaml` (c61350d6), mean of the deciding lines in units of their limit M = −0.009; figures `scripts/ecal/1329_p15_s9_figs.py`; record `space-ecal/internal/decisions/S9-package1/`.
- **Fit-run rows:** expectation-83 (L0, control K), -84 (A, glass switch off and on), -85 (share term for package 1 and L2c); reader `scripts/ecal/1336_p15_l0_read.py` (joint fit of a pair, paired run bootstrap); figures `1337_p15_l0_figs.py` (with version names), `1338_p15_report_rows.py`; numbers `/data/halld-goes-brrr/ecal/phase15/{l0,a,l2c}/read/`.
- **Closure:** expectation-78 (runs 132284, 132361, 132426, 133548; first 8000 events per skim file).
- **Package:** `space-ecal/internal/phase15-pipeline/pk/package/` (README, MANIFEST.sha256 md5 21b2715c). Loaded 23 December 2026, 1:59 a.m. US Eastern, assignments 839895-839908; script, log and the values before the load: `space-ecal/phase15-pipeline/load/`. Re-selection setting rs1kh (EC-D-472); blocks without a point keep the gain in force (EC-D-449).
- **ILRECO:** expectation-82, EC-D-480 (glass threshold), EC-D-481 (candidate with the edge note); file `calib_data_pk1_v1.txt`.
- **Fit shrink:** expectation-58, EC-D-458. **Event count of the pass:** expectation-51 (125 465 565 events planned, 110 runs).
- **Cost:** about 4 870 core-hours for the phase (reconstruction pass 4 573), program total 25 561 of 30 000 (22 December).
- **Phase closed:** EC-Q99 A (the user, 22 December): closed with the gaps listed, open items to Phase 16.

</div>
</details>

</div>
