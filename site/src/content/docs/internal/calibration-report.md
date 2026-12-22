---
title: Calibration, first report (9 December)
description: "Block by block, run by run and inside one run: the π⁰ peak, the database's per-run energy scales and the shower energy corrections in data and simulation, as of 9 December 2026."
tableOfContents:
  maxHeadingLevel: 3
---


*The program's calibration report of 9 December 2026, carried here as it stood. The block-by-block correction that followed is on the page on block calibration.*

*Note, 18 December:* since 17 December the program reconstructs 2025-01 on the live calibration database (snapshot of 17 December), no longer on the two repaired copies read at 30 November. Several items of the further calibration work below have since been done: the block tables and the joint fit (page [Calibration, early report](../block-calibration/)), the crystal energy curve and new glass gains ([Give-back](../give-back/)), the glass per-run scale term (there, as a candidate). The Calibration Faults page named below is not carried on this site.

<style>
.sl-markdown-content .r-calibration-report {--bg:#f7f8f6;--fg:#1d2326;--muted:#59646b;--line:#d6dbd8;--plate:#ffffff;--acc:#1f5aa6;--warn-bg:#fbeee6;--warn-fg:#7a2f12;--code:#eef0ee}
:root[data-theme="dark"] .sl-markdown-content .r-calibration-report {--bg:#15191b;--fg:#e3e7e8;--muted:#a2adb2;--line:#34393c;--plate:#ffffff;--acc:#7fb0ec;--warn-bg:#3a2418;--warn-fg:#f4c4ab;--code:#22282a}
.sl-markdown-content .r-calibration-report p, .sl-markdown-content .r-calibration-report li {max-width:70ch}
.sl-markdown-content .r-calibration-report .answer {border-left:4px solid var(--acc);padding:4px 0 4px 16px;margin:16px 0}
.sl-markdown-content .r-calibration-report .answer p {margin:8px 0}
.sl-markdown-content .r-calibration-report figure {margin:16px 0 24px}
.sl-markdown-content .r-calibration-report figure img {display:block;width:100%;background:var(--plate);border-radius:6px;border:1px solid var(--line)}
.sl-markdown-content .r-calibration-report figcaption {font-size:14px;color:var(--muted);margin-top:8px}
.sl-markdown-content .r-calibration-report .reading {font-weight:500}
.sl-markdown-content .r-calibration-report .tablewrap {overflow-x:auto;margin:12px 0 20px}
.sl-markdown-content .r-calibration-report table {border-collapse:collapse;font-size:14px;min-width:560px}
.sl-markdown-content .r-calibration-report th, .sl-markdown-content .r-calibration-report td {text-align:left;vertical-align:top;padding:6px 10px;border-bottom:1px solid var(--line)}
.sl-markdown-content .r-calibration-report th {font-weight:600}
.sl-markdown-content .r-calibration-report td.num {font-variant-numeric:tabular-nums;white-space:nowrap}
.sl-markdown-content .r-calibration-report .flow {display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:12px 0;font-size:14px}
.sl-markdown-content .r-calibration-report .flow span {border:1px solid var(--line);border-radius:6px;padding:6px 10px;background:var(--plate);color:#1d2326}
.sl-markdown-content .r-calibration-report .flow b {color:var(--muted);font-weight:400}
.sl-markdown-content .r-calibration-report details {border-top:1px solid var(--line);padding:10px 0}
.sl-markdown-content .r-calibration-report summary {cursor:pointer;font-weight:600}
.sl-markdown-content .r-calibration-report code, .sl-markdown-content .r-calibration-report .ref {font-family:"IBM Plex Mono",ui-monospace,monospace;font-size:13px}
.sl-markdown-content .r-calibration-report .small {font-size:14px;color:var(--muted)}
</style>

<div class="report r-calibration-report">

Report of 9 December 2026 by the forward calorimeter (ECAL) program, from measurements already on disk. It collects the calibration figures of Phases 8 and 9: the collaboration's own per-block π⁰ calibration histograms (cal\_cal), the π⁰ peak run by run, the database's per-run energy scales, and the energy corrections of data and simulation. The list of faults and their fixes is on the page Hall D Calibration Faults.

<div class="answer">
<p><strong>Block by block, the calibration is good to about 1%.</strong> The collaboration's calibration plugin (cal_cal) gives one π⁰ peak per block. Away from the edges, blocks scatter by 0.93% (crystals) and 1.13% (lead glass) in the early runs, and by 1.23% and 1.58% in the late runs, after the statistical error of each fit (0.13-0.22% for crystals) is removed. Crystal blocks at the edges come out 4-5% low.</p>
<p><strong>Run by run, the glass follows a scale that looks like noise.</strong> The π⁰ peak moves by 0.3-0.4% from run to run, four to eight times its error, and each calorimeter moves on its own. In the glass the peak follows the database's per-run glass energy scale with a slope of 0.6, measured the same way in two independent samples. That scale jumps from run to run with no memory of the previous run, as noise does, while a slow real glass drift is left uncorrected. The crystals' per-run scale does follow a real slow drift and corrects it: that drift follows temperature (+4.9% per °C early, −2.0% late). A first look inside runs finds the peak moving there too: in the crystals by 0.28% from start to end of a run, up or down; in the glass rising by 0.17% on average. In two early runs the crystal peak follows a darkroom temperature sensor (correlation +0.96 and +0.87, about +4-5% per °C); the one late run with a larger swing goes the other way (−0.85). Across runs the database's per-run crystal scale follows temperature with the same coefficients (+4.9% per °C early, −2.0% late): the per-run crystal calibration is in effect a temperature correction, which a temperature-based correction inside runs could extend.</p>
<p><strong>Data and simulation correct shower energies differently.</strong> The data's reconstruction raises crystal showers 1-3% and glass showers 6-9% more than the simulation's. The simulation's own energies are right to 0.3% against the true energies, so the difference sits on the data side or in the real detector's raw response, and is not yet assigned.</p>
<p class="small">Not known yet: why the glass per-run scale carries noise (a farm test of four runs re-reconstructed with one glass scale per period will measure how much the scale moves the peak); the cause of the late runs' wider block-to-block spread; whether the glass energy correction or the glass raw response is off. Further calibration work the measurements point to (per run, within a run, rate, edges, timing) and a faster calibration procedure are proposed in the last two sections; neither has been tried.</p>
</div>

## The idea

A calorimeter block reports a pulse; calibration turns pulses into energy. Three layers of numbers do that, each stored in the collaboration's calibration database: a gain per block (how many GeV per unit of pulse in that block), an energy scale per run for the whole detector (to follow slow changes such as temperature or high voltage), and an energy correction per shower that depends on energy (it puts back the energy lost to leakage and thresholds). The forward calorimeter has two parts with separate numbers: an insert of lead-tungstate crystals (2.09 cm blocks) in the middle and lead-glass blocks (4.0 cm) around it.

<div class="flow"><span>pulse in a block</span><b>× gain of the block</b><span>block energy</span><b>× scale of the run</b><b>→ sum over the shower</b><span>shower sum</span><b>× correction (energy)</b><span>photon energy</span></div>

The standard check is the π⁰ meson, which decays into two photons with a known mass of 134.98 MeV. Two photons measured with the right energies give that mass; a block whose gain is 1% high makes the pairs through it 0.5% high (the mass goes with the square root of the product of the two energies). So the π⁰ peak per block, per run and per energy bin tells which layer is off.

## Per block: the cal\_cal plugin

The collaboration's monitoring pass fills, for every run, the two-photon mass against the block of each photon (plugin <span class="ref">cal_cal</span>, histograms <span class="ref">ecal_mgg_v_blk</span> and <span class="ref">fcal_mgg_v_blk</span>). ECAL summed these histograms over the early runs (78) and the late runs (26, after the crystal gains changed at run 133526), fitted the π⁰ peak per block, and mapped the result. Only pairs with both photons in one detector are used. The calibration behind these histograms is the one the monitoring pass used (<span class="ref">mon_ver26</span>), not ECAL's repaired database copies.

![Map of the fitted π⁰ mass per crystal block, early and late runs; most blocks near 135 MeV, edge blocks blue (low)](../../../assets/calibration-report/PB-ecal-map.png)

<p class="figcap">π⁰ mass per crystal block, early runs (left) and late runs (right); white: too few pairs or no fit; the hole in the middle is the beam opening. How to read: grey is the right mass, red high, blue low. Fitted blocks: 1486 and 1440 of 1600.</p>

![Map of the fitted π⁰ mass per lead-glass block, early and late runs, scattered red and blue blocks at the outer edge](../../../assets/calibration-report/PB-fcal-map.png)

<p class="figcap">The same for the lead glass (the crystal insert is the empty square). Fitted blocks: 1990 and 1858 of 2800 in the drawn grid. The outer ring has few pairs and wider fits.</p>

In the crystals the interior is flat; the outermost columns and rows come out low (median of edge blocks 129.2 MeV early, 127.8 MeV late, against 134.6 MeV inside): a shower there loses energy over the edge, and the gain cannot put it back. The lead glass shows single high or low blocks scattered over the face, more at its outer edge.

![Histograms of block π⁰ mass over the detector median: crystals 0.93% early and 1.23% late, glass 1.13% and 1.58%](../../../assets/calibration-report/PB-spread.png)

<p class="figcap">Distribution of each block's π⁰ mass relative to the median of its detector. The printed spread is half the 16-84% range for interior blocks (every neighbour present), with the statistical error of the fits removed in quadrature. Values beyond ±10% are drawn at the edge.</p>

Block-to-block spread, interior blocks: crystals 0.93% (early) and 1.23% (late), glass 1.13% and 1.58%. The fit errors are 0.13-0.30%, so almost all of the spread is real miscalibration of single blocks. Blocks more than 2% off: 81 crystals and 280 glass blocks early, 161 and 404 late; more than 5% off: 1 and 108 early.

![Histogram of late over early π⁰ mass per crystal block, median -0.07%, spread 0.95%](../../../assets/calibration-report/PB-ecal-late-over-early.png)

<p class="figcap">Per crystal block, the late runs' π⁰ mass over the early runs' (1403 blocks fitted in both). The crystal gains were set again for the late runs.</p>

The new late-run gains keep the average (median −0.07%) but move single blocks by 0.95% against the early set (extremes −6.8% and +3.8%), and the late spread is wider: the late gains are less uniform than the early ones, or the late runs (26 against 78) give each block fewer pairs to fit the gain on.

## Per run: π⁰ peak and database scale

A well calibrated detector puts the π⁰ peak at the same mass in every run. This is measured on ECAL's own reconstruction of the 68 tuning runs, with the final database copies.

![π⁰ peak per tuning run in four panels, early and late runs with their means; run 133599 high in the crystals](../../../assets/calibration-report/CAL-2-pi0-per-run.png)

<p class="figcap">CAL-2. Fitted π⁰ peak per tuning run, both photons in one detector, bins of the softer photon's energy. Lines: weighted mean of each period. Error bars: statistical.</p>

The two periods differ by 0.3% or less. Inside a period runs scatter by 0.3-0.4%, four to eight times their errors. Run 133599 sits 0.75% high in the crystals; its cause is open.

![Scatter plots of per-run peak shifts: crystal energy bins move together, crystals and glass do not](../../../assets/calibration-report/CAL-3-run-correlation.png)

<p class="figcap">CAL-3. Each point one run: the peak shift in two groups of photon pairs. Left two crystal energy bins (correlation 0.89), right crystals against glass (−0.01). Noise level of a correlation from statistics alone: 0.13.</p>

Each calorimeter drifts on its own: a cause common to the whole event (beam energy, background, the fit) is not the main source.

The database holds one energy scale per run for each calorimeter. A scale that follows a real change of the detector leaves the corrected peak flat; a scale that moves without a real change behind it moves the peak one for one.

![Glass peak shift rises with the per-run glass scale (slope 0.62); crystal peak flat against the crystal scale (slope 0.03)](../../../assets/calibration-report/CAL-4-glass-scale.png)

<p class="figcap">CAL-4. Each point one tuning run: database scale of the run (shift from its period mean) against the π⁰ peak shift, softer photon 1-2 GeV. Line: straight-line fit.</p>

The glass peak follows the glass scale with slope 0.62 ± 0.08 (68 runs; error by resampling blocks of consecutive runs); the crystal peak does not follow the crystal scale (0.03 ± 0.04 at 1-2 GeV), which there corrects real change. Run order says the same: the crystal scale changes smoothly from run to run like a slow drift, the glass scale jumps like noise, and the glass peak left after the scale drifts slowly.

![Left: glass peak against glass scale for early runs, aluminium-radiator runs high on both; right: glass slope 0.6 in three measurements and three energy bins](../../../assets/calibration-report/CAL-5-glass-scale-tests.png)

<p class="figcap">CAL-5. Left: early tuning runs only (slope 0.56 here; 0.62 with both periods), diamond-radiator runs (blue) and aluminium-radiator runs, which are also the high-current runs (orange). Right: the glass slope per energy bin from the first per-run fit, the same events with the background subtracted from side bands, and an independent sample of clean single-π⁰ events (100-1000 times fewer pairs per run). Errors: resampling over runs.</p>

The slope is about 0.6 in every measurement (clean events pooled 0.58 ± 0.10), so the fit method plays no part and the effect is in every glass photon. The aluminium/high-current runs carry a 0.38% higher glass scale and the peak follows it (+0.47%); the peak minus the full scale differs by only +0.09%, so the excess sits in the scale, not in the photons.

## Fluctuations within a run

Each tuning run's π⁰ pairs were cut into ten consecutive parts of equal size, and the peak fitted in each part. If nothing changed within a run, the parts would scatter by their statistical errors alone.

![Per tuning run, the change of the π⁰ peak from the first to the last tenth of the run: crystals scatter ±0.3-0.9% around zero, glass mostly positive](../../../assets/calibration-report/CAL-6-within-run.png)

<p class="figcap">CAL-6. Each point one tuning run: the π⁰ peak change from the first to the last tenth of its pairs (a straight line through the ten parts), both photons in the crystals (left, 66 runs) or in the glass (right, 68 runs), photons above 0.5 GeV. Error bars: statistical. Limits: the pairs are taken in the order the records were read (file after file, events in time order within a file); this order was not checked against event time stamps, and no temperature or current was read.</p>

Crystals: the ten parts of a run scatter 3.0 times their errors (χ² 5787 for 594 degrees of freedom); the change from start to end of a run scatters by 0.28% between runs against an error of 0.06%, up and down, with no common direction (39 of 66 runs beyond three errors). Glass: 1.6 times the errors, and the peak rises within a run on average (+0.17%, first tenth −0.17%, last +0.12%). So part of the 0.3-0.4% run-to-run scatter happens inside runs, and a per-run constant cannot remove it.

### Temperature dependence in two runs

The two runs with the smoothest trends (132355 rising, 132290 falling) were compared with the forward-calorimeter darkroom's temperature sensors in the EPICS archive (16 channels: <span class="ref">FC:i::FCAL_Darkroom-FC_RTD_0..10</span>, <span class="ref">FC_Temp_1..4</span>, <span class="ref">FCAL_DARKROOM_TEMP</span>). Each sensor was averaged over the same tenths of the run (run start and end from the run database) and set against the crystal π⁰ peak of that tenth.

![Two scatter plots: crystal π⁰ peak per tenth of the run against darkroom sensor FC_RTD_6; both runs on a rising line, correlation 0.96 and 0.87](../../../assets/calibration-report/CAL-7-peak-vs-temperature.png)

<p class="figcap">CAL-7. Each point one tenth of the run, numbered in order: the crystal π⁰ peak against the darkroom sensor <span class="ref">FC_RTD_6</span> averaged over the same tenth. Line: straight-line fit. Limits: two runs; the sensor's position relative to the crystal insert is not known here; the tenths are cut in the order the records were read, mapped to time by the run's start and end.</p>

Yes: inside a run the crystal π⁰ peak follows temperature. With sensor FC\_RTD\_6 the correlation is +0.96 (run 132355, peak +0.5% for +0.10 °C) and +0.87 (run 132290, peak −0.4% for −0.09 °C), about +4-5% per °C in both runs; other darkroom sensors with a change in the run follow the same sign (correlations +0.66 to +0.94 in one or both runs). The sign is the opposite of lead tungstate's own light yield (about −2% per °C), and the size is twice as large, so this sensor most likely tracks something that changes with temperature in the readout (for example the photodetector or electronics gain) rather than the crystals' light output itself; which sensor sits where, and what is read out, has to come from the detector group.

Other slow-controls readings in the same two runs, averaged over the same tenths (a sample of channels spread over each face):

<div class="tablewrap"><table>
<thead><tr><th>Reading</th><th>Channels</th><th>Change within the run</th><th>Correlation with the crystal peak (132355 / 132290)</th></tr></thead>
<tbody>
<tr><td>crystal high voltage, <span class="ref">ECAL:hv:x:y:vmon</span>, and current</td><td class="num">20 + 10 of 1596</td><td>none: constant in 132355, no change archived in 132290</td><td>-</td></tr>
<tr><td>glass high voltage, <span class="ref">FCAL:hv:x:y:vmon</span></td><td class="num">20 of 2800</td><td>at most 0.08%, in 4 channels</td><td class="num">−0.03 / +0.09</td></tr>
<tr><td>glass PMT base temperature, <span class="ref">FCAL:hv:x:y:temp</span></td><td class="num">20 of 2800 (6-7 report)</td><td>±0.1-0.2 °C</td><td class="num">−0.53 / −0.70 (glass peak −0.26 / −0.77)</td></tr>
<tr><td>beam current, <span class="ref">IBCAD00CRCUR6</span></td><td class="num">1</td><td>178-200 nA from tenth to tenth</td><td class="num">−0.05 / +0.03</td></tr>
<tr><td>darkroom sensor <span class="ref">FC_RTD_6</span> (CAL-7)</td><td class="num">1</td><td>±0.1 °C</td><td class="num">+0.96 / +0.87</td></tr>
</tbody></table></div>

High voltage and beam current do not explain the drift inside a run: the crystal high voltage does not move, and the current varies without the peak following it. The glass PMT bases' temperature moves against the peaks, but not the same way in both runs. The darkroom sensor is the one reading that follows the crystal peak in both.

Across the tuning runs: 44 of 66 have the sensor's reading in every tenth of the run (the sensor reports in steps of 0.1 °C, the size of a typical change within a run). In them the crystal peak's correlation with FC\_RTD\_6 over the tenths has a median of +0.59 and is above +0.5 in 59% of runs, so the two runs above are typical rather than exceptions. From run to run the start-to-end change of the peak follows the sensor's change only weakly (correlation +0.25), which the 0.1 °C steps limit.

### Runs with larger temperature swings

The darkroom sensor's whole history over the run period (392 705 readings, May to September 2025) was matched to the runs through the archived run number (<span class="ref">HD:coda:daq:run_number</span>). For each of 1134 production runs, the change of FC\_RTD\_6 from the start of the run to the start of the next one was taken (5-minute medians at both ends).

![Left: darkroom sensor over June-September 2025 with dips of about 2 °C between runs and the tuning runs marked; right: run 133528, crystal peak falling as the sensor rises](../../../assets/calibration-report/CAL-8-temperature-swings.png)

<p class="figcap">CAL-8. Left: FC_RTD_6 from June to early September 2025. The dips of 1-2 °C fall between runs (beam stops, hall accesses); the level steps up by about 1.5 °C at the start of August. Blue: starts of the tuning runs; red ticks: the five runs with the largest change in their window, 132899 (development run, not reconstructed here, −1.35 °C), 132468 (locked, −0.90 °C), 132361 (selection, −0.70 °C), 132940 (development, −0.55 °C), 132178 (not on the development list, −0.50 °C). Right: run 133528, the tuning run with the largest change (+0.2 °C), crystal π⁰ peak per tenth against the sensor.</p>

Swings of 0.5 °C or more inside a run window are rare (5 of 1134 runs; median change 0.0 °C) and none falls in a tuning run, the only runs read here. The one readable run with a change of 0.2 °C, 133528 (late period), goes the other way: correlation −0.85, about −1.5% per °C, the sign of lead tungstate's own light yield. Split by period, the early runs follow the sensor with a positive sign (22 runs with a moving sensor, median correlation +0.64, about +4% per °C), the late runs are mixed (5 runs, median +0.07). So the temperature link inside a run is real in the early runs but not one fixed coefficient; the runs that would decide it (changes of 0.5-1.35 °C) are development runs not reconstructed here or runs in the closed selection and locked parts.

### Temperature swings within runs

For every production run of the 2025 period (1128 of 1154 with a sensor reading and at least 10 minutes long), the sensor FC\_RTD\_6 between the run's own start and end from the run database.

![Histograms over 1128 production runs: start-to-end temperature change mostly 0 or 0.1 °C, one run at 0.55 °C; range inside runs median 0.1 °C](../../../assets/calibration-report/CAL-10-run-swing-histogram.png)

<p class="figcap">CAL-10. Left: the change of FC_RTD_6 from the start to the end of each run (5-minute medians at both ends). Right: the range inside the run (highest minus lowest reading). Logarithmic vertical axis; the sensor reports in steps of 0.1 °C.</p>

Inside runs the temperature hardly moves: 912 runs show no change, 195 a change of about 0.1 °C, 21 runs 0.15-0.35 °C and one run 0.55 °C (132940, a development run). The four runs with 0.3 °C or more (132940, 133066, 132945, 132799) have no data on disk (no raw files, calibration skims or monitoring histograms on the cache), so their π⁰ peak cannot be read without tape.

![Temperature around run 132899: flat during the run, air dip and spike around 10:00-11:00, slow fall of the sensor from 31 to 29.4 °C until 14:00](../../../assets/calibration-report/CAL-9-run132899-temperature.png)

<p class="figcap">CAL-9. Darkroom sensors around run 132899 (shaded, 06:00-07:01 on 23 July 2025): FC_RTD_6 above, darkroom air below.</p>

Large swings happen between runs: around run 132899 the darkroom air dips to 16.5 °C and jumps to 20 °C at about 10:00-11:00, three hours after the run (a door or hall access is the likely reading), and FC\_RTD\_6 then falls by 1.5 °C until 14:00. No run was taken during the fall; the next runs started at 15:55.

### Per-run crystal scale and temperature

Across runs the darkroom level changes by more than inside any run (0.7 °C in the early tuning runs, 1.4 °C in the late ones). The database's per-run crystal scale is the per-run correction of the crystal energies; if the crystals' response depends on temperature and the scale corrects it, the scale should follow the run's mean temperature with the opposite sign.

![Two scatter plots of the crystal response the per-run scale removes against run-mean temperature: early runs rise +4.9% per °C (r 0.83), late runs fall -2.0% per °C (r -0.88)](../../../assets/calibration-report/CAL-11-scale-vs-temperature.png)

<p class="figcap">CAL-11. Each point one tuning run: the crystal response the database's per-run scale removes (minus the scale's shift from its period mean) against FC_RTD_6 averaged over the run. Line: straight-line fit. Limits: a correlation over runs; the late-period slope rests mostly on 2-4 runs at lower temperature after a cold spell; time order and temperature are not separated.</p>

Early runs: the crystal response the scale removes rises with temperature by +4.9% per °C (correlation +0.83, 51 runs), the same coefficient as inside runs 132355 and 132290 (+4 to +5% per °C); after the scale the crystal π⁰ peak no longer follows temperature (correlation +0.04). Late runs: it falls by −2.0% per °C (−0.88, 17 runs), the same as inside run 133528 (−1.5% per °C). So the database's per-run crystal calibration acts, in effect, as a temperature correction, with a coefficient that changes sign between the periods (with the late crystal gains); inside a run the same coefficient applies and a per-run constant cannot follow it. Why the sign changes between the periods is not known.

Beam stops and hall access: the tuning runs cannot test whether runs after long stops drift more. Only 2 of the 66 start after a stop longer than an hour (median stop before a run 0.14 h, longest 6.2 h), and neither drifts more than the rest. Development runs that follow long stops or accesses, or the slow-controls record of hall access, would test it.

## Shower energy corrections: data and simulation

After summing a shower's blocks, the reconstruction multiplies by a correction that depends on energy. Data and simulation read different entries of the database for it.

![Ratio of the correction applied in data to that in simulation against shower energy: crystals 1-3% above, glass 6-9% above](../../../assets/calibration-report/DIAG1-1-applied-correction.png)

<p class="figcap">Correction applied in data over that in simulation, per shower energy; median per bin, tuning runs against the matching simulation.</p>

![Simulated measured energy over true energy: within 0.3% over 1-4 GeV after correction](../../../assets/calibration-report/DIAG1-2-simulation-truth.png)

<p class="figcap">The simulation's measured energy over its true energy, after (blue) and before (orange) the correction. Grey band: 1-4 GeV, where most π⁰ photons are.</p>

![Per-photon response data over simulation: glass +6% at 0.2 GeV falling to -2.4% at 4-8 GeV; crystals a 1-1.4% dip at 0.8-3 GeV](../../../assets/calibration-report/DIAG1-5-photon-response.png)

<p class="figcap">Energy response of one photon, data over simulation, from fitted π⁰ peaks in clean γp → π⁰p events solved for each photon's response (68 tuning runs against 225 simulated tasks). Errors scaled by 2.3 for the fit quality.</p>

The data's correction raises crystal showers 1-3% and glass showers 6-9% more than the simulation's; the simulation's energies are right against its truth. Photon by photon, real glass photons respond 6% more at 0.2 GeV and 2.4% less at 4-8 GeV than simulated ones; the crystals show a 1-1.4% dip at 0.8-3 GeV. About 1% of these values belongs to the method itself, and part of the shape changes between the two run periods, so part of it is the data's calibration over time.

## Database copies used

ECAL reconstructs real data with two repaired copies of the database, read at the calibration time of 30 November 2026: one for runs before 133526 and one for runs 133526-133606 (the late crystal gains). The distributed database put a 0.445 GeV floor under every crystal shower (a correction entry of 11 October 2026), which the copies remove. All of ECAL's real-data products were checked file by file to have read the right copy (0 of 1010 files wrong). The simulation reads the database at 24 December 2025 with the simulation's own entries. The faults found on the way, and what fixes each, are on the Calibration Faults page.

## Further calibration work

The measurements above say where the present constants fall short. Each item below names what was seen, how large it is, and what would test or fix it. None of them has been done.

- **Per-run glass scale.** The glass scale in the database (<span class="ref">/FCAL/digi_scales</span>) changes from run to run like noise: it moves the π⁰ peak with slope 0.6 of its own change, and its run-to-run changes have no correlation with the neighbouring run's (lag-1 autocorrelation +0.06 early, −0.17 late), while the glass peak left after the scale drifts slowly (+0.51 early). A smoother per-run scale, or one scale per period plus a slow drift, should take the glass run-to-run scatter from 0.37% to about 0.25-0.30%. A farm test of four early runs re-reconstructed with one glass scale per period (two diamond-radiator and two aluminium-radiator runs, high and low scale) will measure how much the scale moves the peak.
- **Per-run crystal scale.** It follows a real slow drift, and that drift is temperature: across runs the scale follows the darkroom sensor FC\_RTD\_6 with +4.9% per °C in the early runs and −2.0% per °C in the late runs (CAL-11). Its effect also rises with photon energy (slope 0.24 ± 0.04 above 4 GeV), so one factor per run does not fit all energies. A temperature-based correction with a coefficient per period (and per energy if needed), fitted on the π⁰ peaks, could be the fix; the sign change between the periods has to be understood first.
- **Within a run.** The π⁰ peak moves inside runs (section "Inside one run fluctuations", CAL-6): crystals by 0.28% from start to end of a run, glass rising by 0.17% on average. In two early runs it follows the darkroom sensor with the same coefficient as the per-run scale (CAL-7, CAL-11); swings inside runs are small (CAL-10: 99% of runs change by 0.2 °C or less). A correction inside runs from the archived temperature, with the per-period coefficient, could be the fix; a finer or closer temperature reading (a sensor on the crystal insert or its electronics, or the LED monitor) would show how much of the remaining drift is temperature below the sensor's 0.1 °C step.
- **Rate.** The aluminium-radiator runs, taken at higher beam current (283 against 192 nA), carry a 0.38% higher glass scale and a 0.47% higher glass peak; within the diamond runs alone the current dependence is weak (correlation +0.26, 1.6 times the noise level). Radiator and current cannot be told apart in these runs. A run set with one radiator at several currents would separate a rate-dependent glass gain from the radiator's photon spectrum.
- **Edges.** Crystal blocks at the outer edge and at the beam opening come out 4-5% low; this is most likely shower leakage rather than gain, but no test has separated the two yet. A position-dependent correction near the edges, rather than a block gain, could be the fix; applying it to simulated edge showers would show how much of the 4-5% it accounts for.
- **Late-run gains.** The block-to-block spread of the late runs (1.23% crystals, 1.58% glass) is wider than the early runs' (0.93%, 1.13%); the late crystal gains move single blocks by 0.95% against the early set. A refit of the late gains, with the joint fit below, could be the fix; run 133599 sits 0.75% high in the crystals with no known cause.
- **Energy correction curves.** The data's shower correction raises glass showers 6-9% more than the simulation's while the simulation's energies are right against truth; either the data's correction or the real glass response is off. The photon-by-photon response (figure above) is the measurement; its 1% method uncertainty and its change between run periods have to be understood first.
- **Timing.** The crystals' block time offsets move from run to run by more than statistics allow: their run-to-run spread stays at 0.91 of itself when runs are grouped by four, where statistics alone would halve it. A per-run time offset map is a candidate as well.

## Proposal: faster calibration

The per-block π⁰ gain calibration is usually iterated: set gains, reconstruct, fit a peak per block, correct, and repeat, with a reconstruction pass over the data in every round. Two changes would remove most of that cost and should not lose precision.

- **A pair table, made once.** This is not a new skim of raw data: it is a small derived table built in one pass over reconstructed π⁰-candidate events (from the reconstruction records ECAL already writes, which keep every block hit and its link to its shower, or from any π⁰ calibration skim the collaboration already makes). Per photon pair it stores, for each photon, the list of its blocks with the block's ungained signal (its energy divided by the gain it was reconstructed with), the block positions, the vertex and the run. At about 20 blocks per pair and a few bytes per block it is of order 100-200 bytes per pair, some GB for 10<sup>7</sup>-10<sup>8</sup> pairs. With it, a calibration round recomputes every pair's mass for new gains (each photon's energy as the sum of gain × signal over its blocks, its position from the same weighted blocks, the opening angle from the positions and the vertex) in seconds on one machine. What it cannot follow is a block entering or leaving a cluster because its gain changed near the clustering threshold; one ordinary reconstruction pass at the end checks that, and the shower energy correction is applied as a fixed function as in the reconstruction.
- **All gains in one fit.** A peak per block counts each pair for one block, although its energy comes from several. A joint least-squares fit of all block gains to all pair masses (with one scale per run if wanted) uses every block a pair touches, converges in a few iterations, and gives each gain's error directly. On the same pairs its statistical precision is at least that of the per-block peaks, better for blocks that are mostly the neighbours of a shower's central block.

The fit errors above (0.13-0.30% per block) are already far below the 1% spread, so a better method mainly removes real miscalibration and can do so with fewer runs. A proof would fit on half of a run set, measure the block-to-block spread of the π⁰ peak on the other half against the cal\_cal result and the database constants, and time one round. The same table serves the per-run and within-run calibrations listed above: a per-run or per-time-slice scale is one more set of parameters in the same fit.

</div>
