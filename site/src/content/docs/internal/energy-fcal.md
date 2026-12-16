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

<p class="small">Updated 15 December 2026 (UTC) by the forward calorimeter (ECAL) program, Phase 14 (calibration). One of three reports: the calibration overview (a separate report page) holds the package for your validation and the run-by-run terms (the glass run-scale term among them); the <a href="../energy-ecal/">crystal page</a> holds the crystal corrections.</p>

<div class="answer">
<p><b>New glass block gains go into the hand-over package (15 December).</b> Gains that remove the round and square patterns of the glass tables narrow the glass π⁰ peak on the 13 held-out runs (5.97% → 5.55% of its mass at 2-3 GeV) and make the glass more even from ring to ring; they work inside the collaboration's reconstruction (within 0.041% on seven runs). Known limit, written in the package: the innermost ring (46-55 cm) moves 0.30-0.35 MeV down, toward the other rings on the fit runs but away from them on the held-out runs, where it already sat lower; the per-run glass scale cannot change this, since it is one factor for all glass in a run. Every step and figure: <a href="#part-1">Part 1</a>.</p>
<p><b>The glass energy correction stays as today: the collaboration's single curve.</b> With it the glass π⁰ rises against the crystal π⁰ by about 1 MeV from 1 to 3 GeV photons, and glass Compton photons read 0.914 of their predicted energy.</p>
<p><b>Our two glass candidates did not fix it.</b> Both multiply one energy curve by one level per glass ring. The better one met every written line on the 13 held-out runs, but on the fit runs it only averages two kinds of photon pairs: pairs whose photons sit in glass rings that do not touch rise 1.51 ± 0.15 MeV more than pairs in the same or neighbouring rings. A factor on each photon enters the pair mass as the average of the two photons' factors, so a correction of photon energies by ring cannot remove a gap between pair classes (<a href="#glass-tests">tests below</a>).</p>
<p><b>The collaboration already built per-ring corrections.</b> For PrimEx-η (2019-2023) I. Jaeglé fitted one energy curve per 5 cm glass ring, with a bias below 0.2% in rings 2-21; those curves are in the database (method II below). The 2025-01 reconstruction uses one curve for all glass.</p>
</div>

<h2 class="part" id="part-1">Part 1. Recalibrating the glass block gains, step by step (14-15 December)</h2>

<p>This part follows every step of the glass recalibration in the order it was done, with every figure, the number each step produced and what it is compared to.</p>
<div class="answer"><b>Where it stands (15 December, evening).</b> New glass gains that remove the round and square patterns of the package's tables narrow the glass π⁰ peak at 2-3 GeV on the 13 held-out runs from 5.97% to 5.55% of its mass and make the glass π⁰ more even from ring to ring (spread 0.46 → 0.26 MeV). Loaded into the collaboration's reconstruction they give the energies our chain computed, within 0.041% on seven runs. The written check that re-measures today's glass first failed by its own premise (the re-measurement used new crystal constants, which drop 0.05% of the glass π⁰ pairs from the selection). Repeated cleanly, with today's crystals, it reproduces the stored measurement exactly (difference 0 on every glass quantity), so that failure is explained in full and the comparison stands. One concern remains: the innermost glass ring (46-55 cm) moves 0.30-0.35 MeV down in every sample. On the 97 fit runs, where the gains were built, this brings it toward the other rings; on the 13 held-out runs it moves it away (inner-to-outer difference 0.93 → 1.23 MeV, 680 pairs). On 15 December the new gains were chosen for the hand-over package, with the inner-ring shift written as a known limit (the user's choice; <span class="ref">EC-Q69 A</span>).</div>

<details class="explain"><summary>Words used in this part</summary>
<ul>
<li><b>Block gain (block table).</b> One number per lead-glass block that scales the energy the block reports. The 2025-01 run period has 2800 glass channels; about 1340-1550 glass blocks per run range have enough π⁰ photons to fit. A block table divides a photon's energy by <i>s</i> for the block the photon hit; 100 ln(1/<i>s</i>) is the change in percent.</li>
<li><b>Fit runs and held-out runs.</b> 97 runs of the 2025-01 period on which everything is fitted; 13 runs (the "held-out runs") on which nothing is ever fitted, used only to read a finished candidate. Every reading of the 13 runs is counted (22 so far, about 11 of them choosing between candidates).</li>
<li><b>Compton scattering</b> (γp → γp: a beam photon bouncing off a proton). The beam photon's energy is known from the tagger, so the energy the scattered photon should have ("predicted energy", 8-11.6 GeV here) is known; measured over predicted is the energy scale.</li>
<li><b>π⁰ → γγ.</b> Two photons whose pair mass should be 134.98 MeV; the fitted peak position measures the scale at the photons' energies (here 1-3 GeV), its width the resolution.</li>
<li><b>Ring, square band.</b> Rings: circles around the beam at 46-55-65-85-125 cm. Square bands: the larger of |x|, |y| (the blocks are laid in a square grid around a square crystal insert).</li>
<li><b>Spread D.</b> How much the glass response changes from ring to ring (or band to band): the weighted RMS of the per-ring values around their mean. 0 for a perfectly flat glass. It has no sign, so it treats a rise and a fall alike.</li>
</ul>
</details>

<h3>Step 1. The block tables of the package narrow the glass peaks but tilt the glass outward</h3>
<p>The package fitted one gain per glass block on the 97 fit runs from π⁰ pairs. On the 13 held-out runs (read on 14 December; <span class="ref">reading 21</span>) it narrowed the glass π⁰ peak at 2-3 GeV from 8.13 to 7.64 MeV and the glass Compton peak from 5.36% to 4.79% of the energy, but it also lifted the glass π⁰ by 0.85 MeV (136.53 → 137.38 MeV) and made the glass response rise with distance from the beam: the π⁰ of pairs in the 65-85 cm ring minus pairs in the 46-55 cm ring went from +0.93 to +3.03 MeV (paired error 0.13 MeV).</p>

![Glass Compton energy scale against distance from the beam: today, package as built, first correction](../../../assets/energy-fcal/TILT-1-compton-by-distance.png)

<p class="figcap">Measured over predicted energy of single glass Compton photons (8.2-11.4 GeV) against the square distance of the photon from the beam, 97 fit runs (14 December). Left: today's glass; middle: the package as built; right: the first correction of Step 3. Dashed: today's glass for comparison. Error bars: one standard deviation over resampled runs.</p>

![Glass pi0 peak by ring: today, package as built, first correction](../../../assets/energy-fcal/TILT-2-pi0-by-ring.png)

<p class="figcap">Glass π⁰ peak position for pairs with both photons in one ring (lower photon 1-3 GeV), 97 fit runs, same three versions. The panel titles give the 65-85 cm ring minus the 46-55 cm ring. Dotted: the π⁰ mass, 134.98 MeV.</p>

<h3>Step 2. Where the tilt sits in the tables</h3>
<p>The tables themselves show it: the median block of the package rises by about 2% from 46 to 80 cm. The block-to-block pattern (spread 6.4%) is what the fit is for; the smooth outward rise is not something a block fit can pin down, because it is the same as a change in the glass energy curve with distance, which the block fit does not see separately.</p>

![Maps of the glass block gain tables: package, round tilt removed, level held, round and square removed](../../../assets/energy-fcal/RECAL-0-table-maps.png)

<p class="figcap">One run range (runs 132334-132397, 1461 fitted glass blocks), each block coloured by its gain change 100 ln(1/<i>s</i>) in %. The block-to-block pattern (spread about 6.4%) is the same in all four; what changes is the smooth part and the mean (written above each map).</p>

![Glass block gains against circular and square distance from the beam, four versions](../../../assets/energy-fcal/RECAL-0b-tables-vs-distance.png)

<p class="figcap">Grey: one dot per block; red: median per 4 cm. Top row: circular distance from the beam; bottom row: square distance (the larger of |x| and |y|). The package rises by about 2% outward; removing the round tilt leaves a square ripple of about ±0.7%; removing both leaves about ±0.4%.</p>

<h3>Step 3. First correction: remove the round tilt (14 December), and why its check was aimed wrong</h3>
<p>Each table was divided by a smooth function of the distance from the beam (the median of ln <i>s</i> within ±7.5 cm, every 5 cm from 45 to 115 cm). On the fit runs this kept all of the narrowing (105-122% of the package's) and removed about 80% of the tilt (Compton ring contrast +1.40% → +0.34%, π⁰ +2.11 → +0.41 MeV against no tables). Its written check then stopped it: the lines asked how far it moved the glass <i>from today's glass</i>, but today's glass is not flat itself, so a correct table could fail them. The lines had no physics reason for their limits. This is recorded as a fault of the check, which says nothing about the correction (<span class="ref">expectation-35</span>).</p>

<h3>Step 4. Why the tables moved the glass scale, and the level rule</h3>
<p>The tables are normalised so that the median block is 1. Photons do not hit blocks evenly: weighted by π⁰ photons, the average block raises energies by +0.43% to +0.59% (by run range). That lifted the glass π⁰ by 0.57 MeV (round tilt removed) and 1.01 MeV (package). The level rule multiplies every fitted block of a run range by one factor so that the π⁰-weighted average change is exactly 0. The energy scale then stays with the glass energy curve (unchanged, the 2026-08-17 entry).</p>

![The level rule: median block against the pi0-weighted average block](../../../assets/energy-fcal/RECAL-0c-level-rule.png)

<p class="figcap">Why the tables move the glass scale: with the round tilt removed, the median block changes by −0.02% but the average over π⁰ photons by +0.59% (photons hit some blocks more than others). The level rule sets the π⁰-weighted average to exactly 0 in each run range (the median block then sits at −0.62%).</p>

<h3>Step 5. A second variant: remove the square pattern too</h3>
<p>With the round tilt removed, the fit runs still showed the glass Compton higher by 0.5-1.7% at square distance 64-76 cm: a pattern along the axes of the block grid. The second variant removes the smooth part in both the circular and the square distance (three alternating passes), then applies the level rule. The block-to-block pattern changes by less than 0.1% (spread 6.39% → 6.38%).</p>

<h3>Step 6. The new check, written before any job</h3>
<p class="small">Written plan: <span class="ref">expectation-36</span>.</p>
<p>Stage 1 (the 97 fit runs) chooses between the two variants by four requirements with a physics reason each: the glass peaks get narrower (the reason to load a table at all); the glass does not become more ring- or band-dependent than today (spread D, four profiles); the glass π⁰ level does not move (within -0.25 to +0.10 MeV); the crystals do not change. Stage 2 (the 13 held-out runs) confirms the chosen variant: the narrowing must be shown; every other line fails only if the harm is demonstrated at 95%. Before the check was frozen it was read by an outside model twice (Codex), by two independent cold reads and by an advisor; each found faults that were fixed (listed in the expert part). The second outside model (Antigravity) could not run: its login has expired.</p>
<p><b>What the held-out read can and cannot show.</b> It can show the narrower peaks and catch a demonstrated harm. On 13 runs it cannot show the flatness gain: the variant was chosen and built on the fit runs, and the smallest change 13 runs can demonstrate (measured before the read by repeating the package-against-today comparison on them, 50 resamplings, two standard errors) is 0.07 MeV in the π⁰ ring spread, 0.27% in the Compton ring spread, 0.36 MeV in the π⁰ position and 0.045 points in the relative width. The package's own outward tilt shows in the π⁰ ring spread at 7.6 standard errors, so a tilt of that size would be seen; the 0.15 MeV gain chosen on the fit runs is about two of these smallest steps. One limit was found in that test: the narrowest ring at 1.5-2 GeV holds 343 π⁰ pairs and its fit failed in 13 of 50 resamplings; the minimum pairs per cell was raised from 300 to 600 and the ring spread is read at both cuts (a different verdict at the two cuts counts as inconclusive).</p>

<h3>Step 7. Stage 1 on the 97 fit runs: both variants pass, the rule picks the square variant</h3>
<p>Five glass versions were measured on the same 97 fit runs and the same events (one farm task, 12 minutes): today's glass, the package as built, the round tilt removed, and the two candidates. Every difference below is paired (same runs, same events) with its error from 200 resamplings of the runs.</p>
<p>The figure shows the glass response region by region for four of them. Each point is the response in one ring (or square band) minus the average over all of them; a flat glass gives points on the zero line. The spread D printed above each panel is the weighted RMS of the points.</p>

![Glass response profiles by ring and square band for four versions on the fit runs](../../../assets/energy-fcal/RECAL-1-flatness-profiles.png)

<p class="figcap">Each point: the glass response in one ring or square band minus the average over all of them (Compton in %, π⁰ in MeV), 97 fit runs. A flat glass lies on the zero line. D in each panel title is the spread (weighted RMS of the points).</p>

<p class="reading">The package (second column) tilts the glass outward on all four probes: the π⁰ in square bands rises by 2.3 MeV from 44 to 84 cm. Both candidates remove that tilt.</p>

![Change of the spread against today's glass, four probes, three versions](../../../assets/energy-fcal/RECAL-1-flatness-vs-today.png)

<p class="figcap">Spread of each version minus the spread of today's glass, on the same runs and events; below zero is flatter. Bars: 5th to 95th percentile over 200 resamplings of the 97 fit runs.</p>

<p class="reading">Against today's glass, the candidate with the round tilt removed and the level held makes the glass flatter on three probes (Compton by ring −0.095 ± 0.037%, π⁰ by ring −0.153 ± 0.016 MeV, π⁰ by square band −0.037 ± 0.020 MeV) and leaves the fourth unchanged (Compton by square band −0.001 ± 0.058%). The square variant is flatter on three (−0.090 ± 0.044%, −0.168 ± 0.014 MeV, −0.159 ± 0.008 MeV) and less flat on the Compton square bands (+0.062 ± 0.050%; expected lower: an expectation miss, recorded before the held-out read).</p>
<div class="tablewrap"><table>
<tr><th>Requirement (fit runs)</th><th>Round tilt removed, level held</th><th>Round and square removed, level held</th><th>Line</th></tr>
<tr><td>Glass π⁰ at 2-3 GeV, change from today (MeV)</td><td>−0.092 ± 0.007</td><td>−0.117 ± 0.006</td><td>within −0.25 to +0.10</td></tr>
<tr><td>Distance of the glass π⁰ from 134.98 MeV (today 0.621 MeV)</td><td>0.529</td><td>0.504</td><td>not more than today + 0.10</td></tr>
<tr><td>Glass π⁰ width at 2-3 GeV, relative, change (points of %; 95th percentile)</td><td>−0.309 (−0.295)</td><td>−0.311 (−0.297)</td><td>95th percentile below 0</td></tr>
<tr><td>Glass π⁰ width at 1-1.5 GeV, same</td><td>−0.313 (−0.301)</td><td>−0.305 (−0.293)</td><td>95th percentile below 0</td></tr>
<tr><td>Glass Compton width, relative, change (points of %)</td><td>−0.589 (−0.538)</td><td>−0.565 (−0.513)</td><td>95th percentile at most +0.10</td></tr>
<tr><td>Crystals</td><td>unchanged</td><td>unchanged</td><td>equal within 0.01%</td></tr>
<tr><td>Spread D, four probes</td><td>no probe worse at 97.5%</td><td>no probe worse at 97.5%</td><td>harm not shown at 97.5%</td></tr>
</table></div>
<p class="reading">Both meet every line. The written rule chooses between them by the change of the spread, each probe in units of its own error, summed: −6.46 for the square variant against the round one (limit −0.5), carried by the π⁰ square bands (−0.122 ± 0.016 MeV) against the Compton square bands (+0.063 ± 0.023%). In physical size the two are close (π⁰ −0.09%, Compton +0.06%); the rule weighs the π⁰ more because it is measured more precisely. The square variant goes to the held-out runs; the other is not read there.</p>
<h3>Step 8. Stage 2 on the 13 held-out runs: narrower peaks and a flatter glass, one failed check, one new concern</h3>
<p>The two glass versions, today's gains and the new gains, were measured on the 13 held-out runs with the same events: 26 farm lines (13 runs × 2 versions), 45 minutes to 1 hour each. Two farm nodes ran 3 to 7 times slower than normal; their unfinished lines were cancelled and run again on other nodes with the same scripts (a repeat of the same reading, not a new one). Every number below is a difference "new gains minus today's gains" on the same runs, with its error from 200 resamplings of the 13 runs; the package as built is shown beside for scale.</p>
<p><b>The reason to change the gains: narrower glass peaks.</b> The figure shows the two-photon mass of pairs with both photons in the glass and the lower photon at 2-3 GeV, summed over the 13 runs, with the fit (a Gaussian peak on a smooth background). The peak width divided by its position is the resolution figure the check requires to improve.</p>

![Glass pi0 peak at 2-3 GeV on the held-out runs for today's glass, the new gains and the package](../../../assets/energy-fcal/S2-1-pi0-peak-2-3GeV.png)

<p class="figcap">Two-photon mass of pairs with both photons in the glass and the lower photon at 2-3 GeV, 13 held-out runs, about 67 000 pairs in the window. Black: fit (Gaussian peak on a smooth background). Dashed line: 134.98 MeV. Errors on position and width are statistical.</p>

<p class="reading">The new gains narrow the peak from 5.97% to 5.55% (change −0.42 point, 95% of resamplings below −0.39): the required line is met. They keep all of the package's narrowing (package 5.56%). The peak moves from 136.26 to 136.13 MeV, 0.14 MeV closer to the π⁰ mass. The Compton peak narrows too (relative width −0.56 point).</p>
<p><b>Is the glass flatter from ring to ring?</b> Next, the π⁰ peak position in each ring when both photons sit in that ring, lower photon 2-3 GeV. A flat glass gives the same position in every ring. The number in brackets is the count of pairs in the fit window.</p>

![Glass pi0 position by ring at 2-3 GeV on the held-out runs](../../../assets/energy-fcal/S2-2-pi0-by-ring.png)

<p class="figcap">Fitted π⁰ peak position for pairs with both photons in one ring (ring by the shower position), lower photon 2-3 GeV, 13 held-out runs. Number above each point: position; in brackets: pairs in the fit window. Error bars: fit errors. The spread in the titles is for this energy bin only; the check combines three bins.</p>

<p class="reading">The spread over rings falls from 0.46 to 0.26 MeV when all three photon-energy bins are combined (change −0.20 MeV, shown at 97.5%; 190 of 200 resamplings defined). It falls because the outer rings come down: the outermost ring from 136.94 to 136.41 MeV. But the innermost ring (46-55 cm, 680 pairs) also moves down, from 135.00 to 134.70 MeV (−0.30, 95% interval −0.54 to −0.03), so the difference between the 65-85 cm ring and the innermost ring grows from 0.93 to 1.23 MeV (+0.30, 95% interval +0.01 to +0.53). The check reports this difference beside the spread; it does not choose by it. One of the check's physics reasons says a table must not make the ring trend larger, so this is a concern, found by the independent review of the reading. The package as built raises the same difference to 3.03 MeV.</p>
<p><b>Is the inner-ring shift real, or noise of 13 runs? Read on the 97 fit runs (15 December, evening).</b> The same quantity was read on the 97 fit runs, with the same paired resampling (200 draws). The sizes were written down before the number was computed: a change of at least +0.15 MeV with 97.5% of draws above zero counts as real, below +0.10 MeV as noise. The held-out reading puts a pair in a ring by the shower position; the first-stage histograms of the fit runs put it by the photon's largest block. To separate the two, a short fit-run job (about 10 minutes, no held-out run) added rings by the shower centroid (the mean of the glass block centres, weighted by each block's link to the shower) on the same events, with its outcome rules written first.</p>
<div class="tablewrap"><table>
<tr><th>Glass π⁰, lower photon 2-3 GeV, 97 fit runs</th><th>Today's gains</th><th>New gains</th><th>New minus today's (95% of draws)</th></tr>
<tr><td>Ring by largest block: innermost ring 46-55 cm (about 8800 pairs)</td><td>137.00 MeV</td><td>136.65 MeV</td><td>−0.35 (−0.48 to −0.18)</td></tr>
<tr><td>Ring by largest block: 65-85 cm minus 46-55 cm</td><td>−1.08 MeV</td><td>−0.64 MeV</td><td>+0.44 (+0.28 to +0.56)</td></tr>
<tr><td>Ring by centroid: innermost ring 46-55 cm (about 18 700 pairs)</td><td>135.79 MeV</td><td>135.45 MeV</td><td>−0.35 (−0.45 to −0.25)</td></tr>
<tr><td>Ring by centroid: 65-85 cm minus 46-55 cm</td><td>−0.54 MeV</td><td>−0.18 MeV</td><td>size −0.36 (−0.47 to −0.25)</td></tr>
<tr><td>Held-out runs, ring by shower position: 65-85 cm minus 46-55 cm (680 pairs in the inner ring)</td><td>+0.93 MeV</td><td>+1.23 MeV</td><td>+0.30 (+0.01 to +0.53)</td></tr>
</table></div>
<p class="reading">The shift is real: the new gains lower the innermost glass ring by 0.30-0.35 MeV in every reading. On the 97 fit runs today's innermost ring sits above the 65-85 cm ring by either definition, so the new gains bring it toward the rest (the difference shrinks from 0.54 to 0.18 MeV by centroid). Only on the 13 held-out runs does it sit below (by 0.93 MeV), and there the same shift moves it away. The disagreement comes from the sample (and from the different event selections of the two stages), not from how a pair is put in a ring. My written guess was the opposite (that the definition explained it); the data say otherwise. The check itself uses the spread, which has no sign; it falls in both samples. One limit of this reading: the fit runs are the runs the new gains were built on, so their reading is in-sample; the 13 held-out runs are the only independent sample, and the stored outputs cannot tell whether their opposite sign comes from the runs themselves or from the second stage's event selection and shower position.</p>
<p>The same by square band (the larger of |x| and |y|), the pattern the new gains were also built to remove. The package was measured before these histograms existed, so only today's and the new gains are shown.</p>

![Glass pi0 position by square band at 2-3 GeV on the held-out runs](../../../assets/energy-fcal/S2-3-pi0-by-square-band.png)

<p class="figcap">As above, by square band (the larger of |x| and |y| of the shower position). Today's glass and the new gains only: the package was measured before these histograms existed.</p>

<p class="reading">The square-band spread at 2-3 GeV falls from 0.36 to 0.22 MeV, the outer band from 137.02 to 136.54 MeV. The check could not test this line on the 13 runs: in 138 of 200 resamplings the fit of the outermost band failed. That band holds about 1600 pairs with almost no background, and the peak-plus-background fit fails to converge on such a clean peak in resamplings, while the fit on the full sample is fine (137.02 ± 0.20 MeV). In the check's words: the 13 comparison runs could not test this tilt; its removal rests on the 97 fit runs.</p>
<p><b>Compton photons by ring.</b> The median of measured over predicted energy of single glass photons (8-11.6 GeV), per ring of the block with the largest energy. The outermost ring holds 35 photons on these runs and is not shown.</p>

![Glass Compton median by ring on the held-out runs](../../../assets/energy-fcal/S2-4-compton-by-ring.png)

<p class="figcap">Median of measured over predicted energy for single glass Compton photons (predicted 8-11.6 GeV), per ring of the block with the largest energy, 13 held-out runs; photons per ring in brackets; error bars: statistical error of the median. The outermost ring (85-125 cm) holds 35 photons and is not shown.</p>

<p class="reading">No change beyond the errors: the Compton ring spread changes by −0.04% (95% interval −0.19 to +0.13). The 13 runs can only see a change above about 0.27% here (measured before the reading).</p>
<p><b>Every line of the check, as written before the measurement.</b> "Missed" means the data show the harm at 95%; "not missed" means they do not; "inconclusive" means the runs could not test it.</p>
<div class="tablewrap"><table>
<tr><th>What the line checks</th><th>New minus today's</th><th>Interval (resamplings)</th><th>Limit</th><th>Result</th></tr>
<tr><td>Re-measured today's glass equals its stored measurement (reproduction)</td><td>worst 0.85%</td><td>Compton exact, π⁰ differs</td><td>0.01%</td><td>missed: premise error, see below</td></tr>
<tr><td>Glass π⁰ relative width at 2-3 GeV (must improve)</td><td>−0.42 point</td><td>95th percentile −0.39</td><td>below 0</td><td>met</td></tr>
<tr><td>Glass Compton relative width</td><td>−0.56 point</td><td>5th percentile −0.70</td><td>at most +0.10</td><td>not missed</td></tr>
<tr><td>π⁰ ring spread (cells with 600 pairs; with the original 300: −0.18)</td><td>−0.20 MeV</td><td>2.5th −0.23, 97.5th −0.16</td><td>2.5th percentile at most 0</td><td>not missed (flatter)</td></tr>
<tr><td>Compton ring spread</td><td>−0.04%</td><td>2.5th −0.19, 97.5th +0.13</td><td>same</td><td>not missed</td></tr>
<tr><td>π⁰ square-band spread</td><td>−0.16 MeV</td><td>62 of 200 resamplings defined</td><td>same</td><td>inconclusive</td></tr>
<tr><td>Compton square-band spread</td><td>−0.01%</td><td>2.5th −0.31, 97.5th +0.08</td><td>same</td><td>not missed</td></tr>
<tr><td>Glass π⁰ position at 2-3 GeV</td><td>−0.14 MeV</td><td>−0.16 to −0.12</td><td>not wholly outside ±0.25</td><td>not missed</td></tr>
<tr><td>Distance of the glass π⁰ from 134.98 MeV</td><td>−0.14 MeV</td><td>5th percentile −0.16</td><td>at most +0.10</td><td>not missed (closer)</td></tr>
<tr><td>Glass Compton scale (median)</td><td>−0.19%</td><td>−0.38 to −0.003</td><td>not wholly outside ±0.25%</td><td>not missed</td></tr>
<tr><td>Crystals unchanged</td><td>0</td><td>-</td><td>0.01%</td><td>met</td></tr>
<tr><td>Glass-crystal boundary Compton width</td><td>−0.45 point</td><td>5th percentile −0.67</td><td>at most +0.15</td><td>not missed</td></tr>
<tr><td>Crystal-glass π⁰ pairs, against the shift the glass photon predicts</td><td>−0.06 MeV</td><td>−0.20 to +0.05</td><td>not wholly outside ±0.3</td><td>not missed</td></tr>
</table></div>
<p><b>The failed reproduction check, and why it failed.</b> The check re-measured today's glass on the 13 runs and required it to equal the stored measurement of today's glass within 0.01%. The Compton quantities agree exactly; the π⁰ quantities differ by up to 0.85%. The cause: the re-measurement used the package's crystal constants (the stored one used today's), and the event selection looks at all photons, crystal photons included. With the new crystal constants, 42 of the 78 798 glass π⁰ pairs in rings (0.05%) are no longer selected; none is added and none changes its mass. The glass energies are identical; the check's premise (that only glass constants would differ) was wrong. Today's and the new gains were measured with the same crystal constants and share every selected event, so their comparison above stands. The rule written before the measurement says the new gains go into the package only if this check is met; it is not, so the package kept today's glass gains until the check was repeated cleanly (next paragraph) and the user chose the new gains (Step 10).</p>
<p><b>The reproduction check repeated cleanly (15 December, evening).</b> The user asked for the check to be repeated before deciding. The same 13 lines were measured again on the farm with today's glass and today's crystals (every table row set to one, the crystal energy curve of today's reconstruction), a new written plan with its pass lines, fixed before the job (<span class="ref">expectation-38</span>). Four lines were set: (1) every glass quantity of the check equals the stored measurement within 0.01%; (2) the number of glass π⁰ pairs in rings is the same, and the earlier re-measurement has exactly 42 fewer; (3) the crystal quantities are the same; (4) the histograms before the tables equal the stored ones bin by bin. All four are met with no difference at all: glass π⁰ mass at 2-3 GeV 136.2647 MeV in both, 78 798 ring pairs in both (78 756 in the earlier re-measurement; 78 779 and 78 737 after the per-run glass correction, which moves 19 pairs out of the mass window), 71 of 71 corrected histograms and 3484 of 3484 run histograms identical. The crystal selection was the whole cause of the first failure.</p>
<p><b>Read by others before this page.</b> An independent review (a second Claude instance that read the files cold) confirmed every number and found the inner-ring concern. One outside model (Codex) read the numbers without the data: it agrees with the cause of the failed check, agrees that it does not spoil the comparison, and recommends repeating the reproduction cleanly before deciding. The second outside model (Antigravity) could not run: its login has expired.</p>

<h3>Step 9. The chosen gains inside the collaboration's reconstruction: the energies come out as computed</h3>
<p>Everything above is measured with the program's own chain: it takes the shower energies the collaboration's reconstruction wrote and multiplies each by the table factor of its blocks. The collaboration will not run that chain. It will load new block gains into its calibration database (CCDB, table <code>/FCAL/gains</code>) and run its reconstruction (<code>halld_recon</code>). This check, called closure, asks whether the two routes give the same glass energies. It was written into the check before any job, as for the package's glass earlier (<span class="ref">closures C4; C2, C3 for the package</span>).</p>
<ol>
<li>The table of the square variant is turned into one gain per glass block: new gain = gain in force ÷ the block's table factor at its reference energy (the "collapsed" table). The factor depends on the shower energy only weakly; collapsing it to one number per block is what a gain can hold.</li>
<li>Three fit runs (132347, 132356, 132466; already on disk, no held-out or blind run) are reconstructed twice, 4000 events each: pass A with the database as it is today, pass B with a copy of it that holds the package's constants and the square variant's glass gains.</li>
<li>Each pass-B shower is matched to its pass-A shower. The pass-A energy is carried through the program's chain with the collapsed table. The ratio of the two is compared, in bins of shower energy.</li>
</ol>
<div class="tablewrap"><table>
<tr><th>Line (written before the job)</th><th>Requirement</th><th>Result</th></tr>
<tr><td>Pass A unchanged</td><td>identical to the previous closure (C3)</td><td>identical in every summary: shower counts, selections, every crystal bin</td></tr>
<tr><td>Glass, reconstruction against the chain</td><td>median of ln(E<sub>B</sub>/E<sub>chain</sub>) within 0.1% in every bin 0.25-8 GeV, spread (IQR) at most 0.6%</td><td>median at most +0.032% (run 132347, 4-6 GeV), +0.028% and +0.014% in the other runs; IQR at most 0.158%</td></tr>
<tr><td>Crystals</td><td>as in C3 within 0.01%</td><td>equal in every bin (difference 0.000%)</td></tr>
<tr><td>Ranges without a cached run (the first and the late run ranges)</td><td>gain × table factor = gain in force within 10<sup>−5</sup>, every block</td><td>worst 5.0 × 10<sup>−6</sup></td></tr>
</table></div>
<p class="reading">Closes: the square variant's gains, loaded the way the collaboration loads gains, give the glass energies the chain computed, within 0.03%. Two items the check said to report are not in the reader's output: glass showers above 8 GeV (too few; no bin) and showers on the glass-crystal boundary. Neither holds the package back: they are reported quantities, not pass lines, and are listed as open in the package description. Against the package's glass, the same showers come out 0.4-0.9% lower (median per energy bin): that is the size of the change this variant makes to the glass scale, mostly the level rule of Step 4 (table mean +1.28% in the package, +0.22% here, in the run range of these runs).</p>

<p><b>The two ranges without a cached run, and one more run in each early range (15 December, on the user's choice to close every run range in the reconstruction; <span class="ref">EC-Q61 C</span>).</b> Four more fit runs were reconstructed the same way, 8000 events each: 132284 (first range), 132388 and 132434 (early ranges), 133548 (late range). Their skim files were already on disk; nothing came from tape. Both the package glass and the new gains were run. The figure shows the median difference between the reconstruction and our chain per energy bin, for every run.</p>

![Closure in the collaboration's reconstruction: glass energy difference per energy bin, seven runs, two glasses](../../../assets/energy-fcal/C-1-closure-glass.png)

<p class="figcap">Median of 100 ln(E reconstruction / E chain) for matched glass showers per energy bin (bins with at least 300 showers). Left: the package glass; right: the new gains. Top: the three runs of the earlier closures (4000 events each); bottom: the four runs added on 15 December (8000 events each). Dashed: the ±0.1% limit written before the jobs.</p>

<p class="reading">Every run closes for both glasses: largest difference 0.066% (package glass, run 132388 at 3-4 GeV) and 0.041% (new gains), limit 0.1%; crystals within 0.057%. The package glass was expected within 0.04%: in the three early runs its difference grows with energy to about −0.06%. These runs carry large glass run corrections (−0.9 to −1.25%), and the difference may come from how that correction meets the energy-dependent table; this is not tested. Every run range of the 2025-01 period now has a closure in the reconstruction.</p>
<h3>Step 10. What goes to the collaboration</h3>
<p>The new gains go into the hand-over package (the user's choice of 15 December; <span class="ref">EC-Q69 A</span>). The package's five glass gain files are replaced by the new gains; every other file (crystal gains, crystal curve, per-run glass correction) is unchanged, byte for byte. The package description states the inner-ring shift as a known limit: the innermost ring (46-55 cm) moves 0.30-0.35 MeV down in every sample, toward the other rings on the fit runs and away from them on the 13 held-out runs, where it already sat lower; the per-run glass correction is one factor for all glass in a run, so it cannot change a ring against the others. Whether that held-out offset comes from the runs or from the chain is not separated. A cold review of the new package found the constants right and asked for three changes to its description, all made: the 17 glass blocks whose gains change by 30-79% still need a look before loading; on the collaboration's newest reconstruction code (15 December) the crystal curve behaves differently below 0.15 GeV; and every old glass statement now says it describes the earlier gains. Two outside models (Codex, Antigravity) read the numbers and called the hand-over defensible with these limits; both name one further check: the same reconstruction chain for today's and the new gains on the held-out and on matching fit runs, inner ring per run. It has not been run. Nothing has been written to the collaboration's calibration database; the package waits for the user's validation.</p>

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
<p class="reading">Tested on 14 December: it is not the cause. A per-ring curve (in the PrimEx form, and even a free factor for every ring and energy cell) leaves the far-ring gap at 1.42-1.62 MeV, because a factor on each photon cannot make a pair-level difference. The radial position shift remains a candidate.</p>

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

<h3 id="glass-tests">Tests of one curve per glass ring: the far-ring gap, pair orientation and the selection</h3>
<p><b>Two tests of the far-ring gap (fit runs, 14 December).</b> First, a free energy factor for every glass ring and energy cell (20 values, no smoothness) leaves the far-ring gap at 1.47 ± 0.15 MeV (fitted on close pairs) and 1.42 ± 0.14 MeV (fitted on all pairs). This holds for the four wide rings used here (9 to 40 cm wide); a response varying inside a ring is not excluded (the collaboration's method II uses 5 cm rings). A factor on each photon enters the pair mass as the average of the two photons' factors, so no correction of photon energies by ring and energy can make far pairs differ from close ones: the gap belongs to the pair. Second, the PrimEx form, fitted per ring on our four rings, describes the glass π⁰ alone (χ²/dof 0.77) but not Compton photons, alone (13.8) or together with the π⁰ (29.7, parameters at their limits). Its factor can only fall with energy, while the 2025-01 glass needs one that rises from π⁰ to Compton energies. It leaves the far-ring gap at 1.62 ± 0.14 MeV and failed its fit-run line, so it was not read on the held-out runs. The collaboration's own 5 cm rings were not tried.</p>
<p><b>Pair orientation (fit runs, 14 December), a diagnostic.</b> It compares π⁰ pairs whose two photons lie around a glass ring with pairs whose photons lie along the radius, at the same photon energies. The written test is not decisive: it needed pairs along the radius with a lower photon of 0.75-1 GeV, and there are too few of them to fit a peak. What the data do show is larger than expected. In every ring class the mean pair mass falls by 2-3.5 MeV as the pair turns from around the ring to along the radius. Where both kinds of pairs exist (neighbouring rings), the peak of pairs along the radius sits 0.9 to 5.7 MeV below the peak of pairs around the ring, and the gap shrinks as the photons get harder. This is an observation with no expectation written before it, and its cause is open. It may come from the selection itself: the ring classes and the orientation are both cuts on how far apart the two showers sit, and inside a wide cell of measured energies a cut on separation is a cut on opening angle, which shifts the measured mass through the energy resolution alone, with no detector effect.</p>
<p><b>A toy simulation shows the selection makes part of both effects, not all.</b> The toy decays π⁰ mesons into two photons, smears each photon's energy and position, and applies the same glass-ring, orientation and energy cuts and the same peak fit as the data. Its calibration is perfect: no ring, angle or energy effect is put in. Its energy resolution was set so one peak width matches the data (2-3 GeV photons). With it, the selection alone makes a far-ring rise of 0.95 ± 0.07 MeV (data 1.74 ± 0.13) and an along-minus-around gap of −0.76 ± 0.08 MeV (data −2.10 ± 0.04, averaged over five energy cells). Both have the data's sign; neither reaches the data. Changing the toy's resolution, shower-merging distance, energy spectrum or radial profile moves its share between about a third and most of the far-ring rise, so the test as written beforehand is not decisive. No variant reproduces the along-around gap. The toy's resolution is also 10-20% too broad below 1.5 GeV, where the data's peaks are narrower. Reading: both effects are partly an artefact of selecting pairs by geometry inside wide energy cells, and partly something the toy does not hold.</p>

![Toy simulation against data: far-ring gap by lower photon energy, and along-minus-around gap per energy cell](../../../assets/energy-fcal/TOY-1-selection.png)

<p class="figcap">Black: data (97 fit runs). Blue: the toy with a perfect calibration and the resolution matched at 2-3 GeV. Left: peak of pairs in glass rings that do not touch minus pairs in touching rings, at matched photon energies, by the lower photon's energy; the rise is the change from 0.75-1 to 2-3 GeV. Right: neighbouring rings, pairs lying along the radius minus pairs lying around the ring. Toy errors from ten independent parts.</p>

<p>A side result of the toy matters beyond the glass. Even with a perfect calibration, a π⁰ peak fitted in cells of measured photon energy sits 0.3-2.2 MeV above the true mass, more at low energy: photons whose energy was measured too high migrate into a cell from below, where the spectrum is larger. The effect grows with the resolution, so it is larger in the glass than in the crystals. It falls with energy, so it cannot produce the glass-against-crystal π⁰ rise quoted at the top of this page (if anything, the rise would be larger without it). What it can affect is the overall level: a calibration level set on the π⁰ in cells of measured energy comes out too low, which could be part of why π⁰ and Compton photons disagree on the level by about 1%. For the crystals a second toy, with its resolution and energy spectrum fitted to the crystal data in 28 energy cells, rules this out: the level a π⁰-set fit would take is biased by only −0.02% pooled, against the 1.1% difference, because the crystal pairs are asymmetric and the two photons' migrations cancel; per photon energy the shifts run from −0.16% to +0.07%, and carried through the curve fit to Compton energies they are estimated at most about 0.2% (not computed). For the glass, with worse resolution and more symmetric pairs, it has not been tested. <span class="small">(Corrected 14 December: an earlier version of this paragraph had the sign wrong.)</span></p>

![Glass pi0 mass against the pair orientation, and the along-minus-around peak gap per energy cell](../../../assets/energy-fcal/ORIENT-2-gap-cells.png)

<p class="figcap">Left: mean pair mass in 110-160 MeV (background included) against |cos ψ|, the angle between the line joining the two photons and the radius (0: the pair lies around the ring; 1: along the radius), for pairs in the same ring, in neighbouring rings, and in rings that do not touch; bins with under 300 pairs are not drawn. Right: neighbouring rings only, the fitted π⁰ peak of pairs along the radius (|cos ψ| above 0.8) minus that of pairs around the ring (below 0.4), per cell of the two photon energies; only cells with at least 2000 pairs and a fitted peak on both sides. Error bars are fit errors (statistics only). 97 fit runs, glass as today.</p>

<p><b>What remains open:</b> the same far/close and orientation splits on simulation, which would tell a reconstruction effect from a detector effect: on the simulation that exists the far/close split is not decisive (uncertainties 1.3-2.7 MeV per energy bin; about 20 times more simulated π⁰ needed).</p>

<h2>Limits and open questions</h2>
<ul>
<li><b>The far-ring gap is not explained.</b> Measured: 1.51 ± 0.15 MeV at matched energies (97 fit runs); 1.42-1.74 MeV with every glass correction tried, including a free factor per ring and energy. A ring-dependent energy response is ruled out as its cause (a per-photon factor cannot make it). Remaining candidates (interpretations): a radial position shift from the shower depth at the angle of incidence, which changes the opening angle; shower overlap or splitting that depends on the pair geometry; a false radius dependence put into the block gains by the π⁰ gain fit.</li>
<li><b>The PrimEx curves are not ours.</b> They were fitted for other run periods, without the crystal insert, with different targets; they show the size and kind of ring dependence, not values for 2025-01.</li>
<li><b>Glass Compton covers one region.</b> Glass Compton photons (7-10.4 GeV) land only next to the insert (46-75 cm); the outer glass at high energy is constrained only by the π⁰.</li>
<li><b>Held-out runs are being used up.</b> 22 readings of the 13 held-out runs so far; the last (15 December) read the new glass block gains of Part 1. The per-ring PrimEx candidate failed on the fit runs and used none.</li>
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
