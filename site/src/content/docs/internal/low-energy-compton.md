---
title: "Low-energy Compton scattering"
description: "Can beam photons below 8 GeV give the calorimeter blocks single-photon energy points at 1-4 GeV? Which runs exist, where the photons land, what it would cost, and what a statistics pass on 51 million triggers measured."
tableOfContents:
  maxHeadingLevel: 3
---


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

<p class="small">Opened and closed 16 December 2026 by the forward calorimeter (ECAL) program, Phase 14 (calibration), item 2, after three trials on single raw files. Reopened 18 December at the user's request for a statistics pass on 28 raw files; read on 19 December 2026. The answer below gives the current result. The first answer is kept under it, with dated corrections.</p>

<div class="answer">
<p><b>The statistics pass found 1 150 ± 58 single photons at 2.5-6 GeV beam energy in four low photon-peak runs: per trigger, 0.383 ± 0.024 of what regular runs give at 8-11.7 GeV. Whether a lower beam energy by itself gives more Compton scattering per beam photon is not yet measured.</b></p>
<p>In <b>Compton scattering</b> (γp → γp) a beam photon scatters off a proton of the hydrogen target. The tagger measures the beam photon's energy, and that predicts the outgoing photon's energy. The pass reconstructed 28 raw files of 2025-01 runs, about 51 million triggers: four runs with a low photon peak (133189-133201, 24.3 million triggers), run 130962 on its own (5.2 million), and five regular runs (21.5 million).</p>
<ul>
<li><b>Count.</b> In the four low runs, 1 150 ± 58 single photons carry the energy of a tagged beam photon of 2.5-6 GeV (3 072 in time, before accidental subtraction). 267 ± 18 of them (23%) pass the full Compton selection with a detected proton.</li>
<li><b>Per trigger.</b> That is 0.383 ± 0.024 of the regular runs' rate at 8-11.7 GeV. Per low run it is 0.040 to 0.87, in the order of the runs' tagged photons per trigger. This replaces the 6% of the first trials, which rested on 4 events. With 130962 the low side gives 0.429 ± 0.025.</li>
<li><b>Per tagged beam photon.</b> The low runs give more single photons per tag than the regular runs, and most of that comes with the runs themselves. At the same beam energy, 8-11.7 GeV, the four low runs still give 2.00 ± 0.15 times the regular runs' rate, and run 130962 gives 0.76 ± 0.11 times. Inside the same runs, 2.5-6 GeV gives 2.29 ± 0.19 times the rate of 8-11.7 GeV (130962: 3.8 ± 0.7). That part may come from the beam energy; it is provisional. The regular runs record no tagged photon below 7 GeV, and the reason is not settled.</li>
<li><b>Run 130962.</b> Its single photons are counted (412 ± 46). None of its 1 863 in-time single photons passes the full selection. The losses sit in the track steps; the cause is not known, and its full selection is not usable.</li>
<li><b>Not redone.</b> The projection to Compton points per newly reached block (further down) still rests on the first trials. It was not recomputed with these numbers.</li>
</ul>
<p class="small">Calibration database for every number of the pass: Phase 8's repaired copy at calibration time 30 November 2026, with the 17 August shower correction. The live database was not used. On run 132281 (the same events read with both databases) the live database moved the single-photon count by about +1.5%.</p>

<p class="small"><b>The first answer (16-18 December, three trials of one raw file each), kept with dated corrections:</b></p>
<p><b>Low-energy runs give too few Compton events to calibrate blocks: under 10 per newly reached block, where a block needs about 50.</b> Compton photons from lower beam energies would land on blocks that have no Compton point today: 296 crystal corner blocks and about 2 330 lead-glass blocks (2 630 in all). Three trials on raw files, 160 000 triggers each, measured the yield. No full pass is run, and this item is closed for both run periods. <span class="small"><i>Correction, 19 December 2026:</i> a statistics pass on 28 raw files was run at the user's request of 18 December (above). Its four low runs alone hold 1 150 ± 58 single photons, in 24.3 million of the 2.1 × 10⁸ triggers of the 13 runs, against about 1 800 projected here for all 13 runs. The per-block projection was not redone.</span></p>
<p><b>2025-01, the 13 runs with a low photon peak</b> (130962, 133189-133201; 2.1 × 10⁸ triggers). Compton scattering per tagged beam photon is the same as in a production run (1.8 ± 2.0 against 1.4 ± 0.4 per 10⁴ tags). <span class="small"><i>Correction, 19 December 2026:</i> with the pass's statistics the two differ (4.02 ± 0.20 per 10⁴ tags at 2.5-6 GeV against 0.882 ± 0.031 at 8-11.7 GeV), and at the same beam energy the low runs still give 2.00 ± 0.15 times the regular rate. A per-tag comparison across runs does not isolate the beam energy (see "Per tagged beam photon" above).</span> But these runs record only 0.062 in-time tagged photons per trigger at 2.5-6 GeV, against 1.40 at 8-11.7 GeV in production. All 13 runs together would hold about 1 800 events, under one per newly reached block (90% upper bound 10 500, about 4 per block), for about 5 800 core-hours.</p>
<p><b>2026-03, hydrogen runs at a 3.8 GeV electron beam</b> (140788-140860). These record 0.60 in-time tags per trigger, 55% of them in the photon peak at 1.0-1.2 GeV, where Compton photons go to the outer glass. Above 2.5 GeV the single-photon count is 4.9 ± 2.6 per 10⁴ tags. A 5 000 core-hour pass would give about 4 events per newly reached block (90% bound 9). With a detected proton there were no candidates in the crystals.</p>
<p><b>What limits the count is the number of tagged beam photons, not the proton.</b> Compton events per tagged photon are normal; the low photon-peak runs simply record few tagged photons at 2.5-6 GeV. <span class="small"><i>Correction, 19 December 2026:</i> "per tagged photon are normal" is withdrawn (see the correction above). Few tagged photons per trigger still holds: 0.037 to 0.256 in the four low runs at 2.5-6 GeV, against 1.40 in the regular runs at 8-11.7 GeV.</span></p>
<p><b>Both counts are upper estimates, and the proton step is not broken.</b> On a production raw file the full Compton selection keeps about 18% of the simple count (5.7 ± 2.9 of 31.7 ± 8.6 events). <span class="small"><i>Update, 19 December 2026:</i> on 21.5 million regular triggers it keeps 16.9% (450.5 of 2 658); in the four low runs 23.2% (267.3 of 1 150).</span> A step-by-step count on that file (18 December) splits the loss into four parts of similar size, each under 2 standard deviations on its own:</p>
<ul>
<li>about a quarter of the simple count is Compton scattering at so small a momentum transfer that the proton never leaves the target;</li>
<li>above that floor a good proton is found in 17.3 of 23.5 events;</li>
<li>some events with a proton fall outside the Compton windows;</li>
<li>the selection's rule of exactly one track in the event drops events that have a good proton and pass the windows but carry 1-2 more tracks. Allowing them would keep 10.3 instead of 5.7.</li>
</ul>
<p>This rests on 68 in-time events from one file. A larger sample is needed before the one-track rule is changed (see "Where the full selection loses events").</p>
<p><b>Side result:</b> the 2025 reconstruction crashes on 2026 data. The GEM-TRD is marked installed for runs 140000-149999, and its position is missing from the 2026 geometry. The trial ran with a local database copy that marks it not installed.</p>
</div>

<h2 class="part">The statistics pass: 28 raw files, about 51 million triggers</h2>
<p>The first trials read one raw file per run, and the low-energy rate rested on 4 events. On 18 December the user asked for more: about 20 million triggers on each side, five low-energy runs taken across the run range, tape as needed. The plan, with the expected range of every number, was written down before any file was read (18 December, 11:13 a.m. Eastern). The reading followed on 19 December; run 130962 came last, at 8:20 p.m.</p>

<h3>Words used in this section</h3>
<ul>
<li><b>Trigger:</b> the detector's decision to record an event. "Per trigger" means per recorded event.</li>
<li><b>Tagged beam photon:</b> the beam photons come from electrons passing a thin diamond. The tagger detects each electron after it has radiated, and so measures the photon's energy. A tag is <b>in time</b> when it belongs to the beam bunch of the event.</li>
<li><b>Accidental subtraction:</b> at high beam current, tags from other electrons fall into the same bunch by chance. Tags 6-18 ns away from the event measure that chance rate; their events are subtracted with weight 1/6. Counts below are after this subtraction, with the in-time count before it in brackets. Errors are the square root of the summed squared weights.</li>
<li><b>Single photon</b> (the simple count): an event with exactly one forward photon above 0.25 GeV and no other forward shower above 0.05 GeV, where the photon carries 0.85-1.10 of an in-time tagged beam photon's energy. It sets no condition on tracks.</li>
<li><b>Full selection:</b> the calibration's own Compton selection. It needs exactly one track, positive, identified as a proton, with its vertex in the target. Then come two windows. The <b>missing mass</b> squared is computed from the beam photon, the target proton, the detected photon and the detected proton; for Compton scattering nothing is missing and it sits near 0. The angle window (4 mrad) was set for 8 GeV beams and is not scaled to lower beam energies in this count.</li>
</ul>

<h3>What ran</h3>
<div class="tablewrap"><table class="stack">
<caption class="small">LE-T1. The runs of the pass (all 2025-01, hydrogen target, diamond radiator).</caption>
<thead><tr><th>runs</th><th>photon peak, beam current</th><th>raw files</th><th>triggers</th><th>tagged beam range read</th></tr></thead>
<tbody>
<tr><td data-l="runs">low photon peak: 133189, 133198, 133199, 133201</td><td data-l="peak, current">4.2, 3.9, 3.2, 3.2 GeV; low side 5-18 nA</td><td class="num" data-l="raw files">10</td><td class="num" data-l="triggers">24 311 537</td><td data-l="beam read">2.5-6 GeV (all bins for the checks)</td></tr>
<tr><td data-l="runs">low photon peak, on its own: 130962</td><td data-l="peak, current">4.17 GeV; 18 nA; another trigger</td><td class="num" data-l="raw files">3</td><td class="num" data-l="triggers">5 167 388</td><td data-l="beam read">2.5-6 GeV (all bins for the checks)</td></tr>
<tr><td data-l="runs">regular: 132281, 133180, 133182, 133202, 133206</td><td data-l="peak, current">8.9 GeV; 185-200 nA</td><td class="num" data-l="raw files">15</td><td class="num" data-l="triggers">21 526 185</td><td data-l="beam read">8-11.7 GeV (below 7 GeV: no tags)</td></tr>
</tbody></table></div>
<ul>
<li><b>Reconstruction.</b> Every file was reconstructed whole with the collaboration's reconstruction, on Phase 8's frozen settings, on the farm. Files came from tape where needed.</li>
<li><b>Calibration database.</b> Phase 8's repaired copy at calibration time 30 November 2026, with the 17 August shower correction. The live database was not used.</li>
<li><b>Regular side.</b> Four regular runs (133180-133206) are the diamond runs nearest in time to 133189-133201; 132281 ties the pass back to the first trial. Three of them, 133180, 133182 and 133202, are held-out runs of the program's data split: runs kept out of every fit, so that the calibration can be graded on them. They were read for this count only, on the user's word <span class="ref">(EC-U-449)</span>, and enter nothing else.</li>
<li><b>Run 130962.</b> This run was taken in April 2025, some 2 200 runs before the others, and no regular run near it used a diamond radiator, so it is shown on its own beside the sum of the other four low runs. Its first attempts crashed inside the collaboration's reconstruction, in a lookup of the GEM-TRD geometry (a test detector that sat in the beam line at that time). On the user's word <span class="ref">(EC-U-451)</span> it was rerun with the collaboration's later fix of the two geometry functions; nothing else changed.</li>
<li><b>Cost.</b> 1 889.1 core-hours for the pass (0.148 core-seconds per trigger), 2 066 with the 130962 rerun, under the stop line of 2 500.</li>
</ul>

<h3>The numbers</h3>
<div class="tablewrap"><table class="stack">
<caption class="small">LE-T2. Single photons per side. Each side is read in its own tagged beam range, so the "per 10⁴ tags" column compares two beam ranges and two sets of runs at once (next sections). Database: Phase 8 repaired copy at 30 November 2026; live database not used.</caption>
<thead><tr><th>runs, tagged beam range</th><th>triggers</th><th>in-time tags per trigger</th><th>single photons (in time)</th><th>per 10⁵ triggers</th><th>per 10⁴ tags</th><th>full selection kept</th></tr></thead>
<tbody>
<tr><td data-l="runs">five regular runs, 8-11.7 GeV</td><td class="num" data-l="triggers">21 526 185</td><td class="num" data-l="tags per trigger">1.400</td><td class="num" data-l="single photons">2 658 ± 95 (8 060)</td><td class="num" data-l="per 10⁵ triggers">12.35 ± 0.44</td><td class="num" data-l="per 10⁴ tags">0.882 ± 0.031</td><td class="num" data-l="full selection">450.5 ± 29.2 (16.9%)</td></tr>
<tr><td data-l="runs">four low runs, 2.5-6 GeV</td><td class="num" data-l="triggers">24 311 537</td><td class="num" data-l="tags per trigger">0.1175</td><td class="num" data-l="single photons">1 150 ± 58 (3 072)</td><td class="num" data-l="per 10⁵ triggers">4.73 ± 0.24</td><td class="num" data-l="per 10⁴ tags">4.02 ± 0.20</td><td class="num" data-l="full selection">267.3 ± 17.6 (23.2%)</td></tr>
<tr><td data-l="runs">run 130962, 2.5-6 GeV</td><td class="num" data-l="triggers">5 167 388</td><td class="num" data-l="tags per trigger">0.312</td><td class="num" data-l="single photons">412.5 ± 45.9 (1 863)</td><td class="num" data-l="per 10⁵ triggers">7.98 ± 0.89</td><td class="num" data-l="per 10⁴ tags">2.56 ± 0.28</td><td class="num" data-l="full selection">not usable: 0 of 1 863 in time</td></tr>
<tr><td data-l="runs">all five low runs, 2.5-6 GeV (only with the 130962 row beside it)</td><td class="num" data-l="triggers">29 478 925</td><td class="num" data-l="tags per trigger">0.152</td><td class="num" data-l="single photons">1 562 ± 74 (4 935)</td><td class="num" data-l="per 10⁵ triggers">5.30 ± 0.25</td><td class="num" data-l="per 10⁴ tags">3.50 ± 0.17</td><td class="num" data-l="full selection">not quoted</td></tr>
</tbody></table></div>
<p>Low over regular, per trigger: 0.383 ± 0.024 for the four low runs, 0.429 ± 0.025 for all five. Per tag, each side in its own beam range: 4.56 ± 0.28 and 3.96 ± 0.24. That per-tag ratio mixes beam energy with run conditions and is not a measure of the beam-energy effect; the next sections take it apart. The per-run numbers are in "For experts: per run" at the end of this section.</p>

<h3>Per trigger, the yield follows the runs' tagged photons</h3>
<p>A count per trigger says how many single photons a recorded event yields. It depends on how many tagged beam photons each trigger carries in the range read, and that depends on the beam current and on the tagger. So the per-trigger rate is first a property of the runs chosen. The figure shows it run by run.</p>

<figure>

![single photons per 100 000 triggers and in-time tagged beam photons per trigger, run by run](../../../assets/low-energy-compton/LE-5-per-run-per-trigger.png)

<figcaption>LE-5. Real data, the 28 raw files of the pass (10 runs). Top: single photons per 100 000 triggers after accidental subtraction, regular runs at 8-11.7 GeV (blue) and low photon-peak runs at 2.5-6 GeV (orange; 130962 hatched, purple); the in-time count is in brackets; the dashed line is the regular sum. Bottom: in-time tagged beam photons per trigger in the same beam range. Error bars: 1 sd from the summed squared weights. Limits: the beam current, radiator and trigger of each run were read for 133206 and 133189 only, so the tag rate is a reading of the spread and has not been shown to be its cause. Numbers: <code>LE-5-per-run-per-trigger.csv</code>.</figcaption>
</figure>

<p class="reading">The regular runs agree with each other (11.2 to 12.8 per 10⁵ triggers). The four low runs range from 0.50 to 10.75, that is 0.040 to 0.87 of the regular rate, in the same order as their tags per trigger (0.037 to 0.256). Run 133189 alone gives 60% of the four runs' single photons. Run 130962 has the most tags of the low runs (0.312 per trigger) but gives fewer single photons than 133189.</p>
<p class="small">Correction, 19 December 2026: the earlier figure of 6% for single photons per trigger, low over regular, came from one low run with 4 in-time events (1.8 ± 2.0 after accidentals), so it was 0.06 ± 0.06. It is replaced by 0.383 ± 0.024 for the four low runs, with the per-run range 0.040 to 0.87 beside it.</p>

<h3>Per tagged beam photon, the runs differ before the beam energy does</h3>
<p>Dividing by the number of tags removes the tag rate. But the low runs at 2.5-6 GeV and the regular runs at 8-11.7 GeV differ in two ways at once: the beam energy and the run conditions (beam current, tagger readout, trigger). The low runs also record tags at 8-11.7 GeV. In that shared window the beam energy is the same on both sides, so any gain that comes from the beam energy alone must disappear there: the ratio must be 1.</p>

<figure>

![single photons per 10 000 tags in the shared 8-11.7 GeV window, per run and per group](../../../assets/low-energy-compton/LE-6-same-window-per-tag.png)

<figcaption>LE-6. Real data, the 28 raw files. Single photons per 10 000 in-time tags, counting only tags of 8-11.7 GeV on both sides, per run and per group; diamonds are the sums, the in-time count is in brackets, the dashed line is the regular sum. Error bars: 1 sd. Limits: the tag count is not accidental-subtracted (the summaries do not store tags outside the event's bunch), so the denominator holds chance tags whose share grows with beam current. Numbers: <code>LE-6-same-window-per-tag.csv</code>.</figcaption>
</figure>

<p class="reading">At the same beam energy the four low runs give 1.76 ± 0.11 single photons per 10⁴ tags, the regular runs 0.882 ± 0.031: a factor 2.00 ± 0.15 that the beam energy cannot cause. Run 130962 gives 0.671 ± 0.092, 0.76 ± 0.11 of the regular runs, so the factor is not even common to all low runs. The calibration database does not explain it: on run 132281's events the live database moves this count by about +1.5%.</p>
<p>One candidate fits the signs and is untested. In this window the regular runs carry 1.40 in-time tags per trigger, and 67% of their in-time single photons are accidentals; the low runs carry 0.065 and 10%. The single photons are accidental-subtracted, the tags are not, so at high current the denominator holds many chance tags. The clean test, a tag count with chance tags subtracted, needs tag times that the summaries do not hold: a new job, not started.</p>

<p>The beam-energy part can be read only inside the same runs, where the conditions are the same: the single photons per tag at 2.5-6 GeV over those at 8-11.7 GeV.</p>

<figure>

![single photons per 10 000 tags against tagged beam photon energy, for the four low runs, run 130962 and the regular runs](../../../assets/low-energy-compton/LE-7-per-beam-bin.png)

<figcaption>LE-7. Real data, the 28 raw files. Single photons per 10 000 in-time tags in five bins of tagged beam photon energy, one panel per group of runs, with the same axes; horizontal bars are the bin widths, the in-time count is in brackets. The regular runs record no tag below 7 GeV, so their 6-8 GeV point holds 7-8 GeV tags only. Error bars: 1 sd. Limits: the acceptance and the chance-tag rate change across the tagger's energy range, so the ratio inside a run is provisional. Numbers: <code>LE-7-per-beam-bin.csv</code>.</figcaption>
</figure>

<p class="reading">Inside the four low runs, single photons per tag at 2.5-6 GeV are 2.29 ± 0.19 times those at 8-11.7 GeV (4.02 ± 0.20 against 1.76 ± 0.11). Inside run 130962 the ratio is 3.8 ± 0.7. Both are provisional until the chance-tag question above is settled. (The reading quotes 2.28 ± 0.18 and, for the same-window factor, 2.00 ± 0.14, computed from rounded inputs; the figures use the unrounded sums.)</p>
<p><b>The 7 GeV gap.</b> None of the 15 regular files has an in-time tag below 7 GeV; the low runs have tags from 2.5 to 11.7 GeV. The tagger calibration in the database is the same for both (energy ranges, counter quality, gains and endpoint, compared for 133206 and 133189; only timing offsets differ). The run database shows the same data-taking setup, trigger file and electron energy (11.68 GeV) for both runs. But the tagger readout crates sent 7 to 48 times more data per event in the low run 133189 than in the regular run 133206, although 133189 had 13 times less beam (15.6 against 199.5 nA). So the tagger was read out in another configuration in the low run. That fits the gap, and it is not settled: which tagger counters were read in each run is not in these records.</p>

<h3>Run 130962: single photons, but no Compton protons</h3>
<p>The step-by-step count follows each single photon through the full selection and assigns it to the first step it fails. First the photon alone gives the momentum transfer |t|: below 0.08 GeV² the proton is too slow to leave the target. Above that floor the steps are: the number of tracks, the track's charge, proton identification, the vertex, the missing-mass window, and the angle window. Here the track count comes first, while in the earlier one-file count (LE-4, below) the one-track rule came after the windows, so the two "tracks" bars do not measure the same loss.</p>

<figure>

![where single photons are lost in the full selection: the four low runs against run 130962](../../../assets/low-energy-compton/LE-8-steps-130962.png)

<figcaption>LE-8. Real data, beam 2.5-6 GeV. Top: the four low runs together (1 150 ± 58 single photons, 3 072 in time). Bottom: run 130962 (412.5 ± 45.9, 1 863 in time). Each bar is the share of the single photons that fail first at that step; the bars of a panel add up to 100%; the in-time count is in brackets. Error bars: the counting error of that step alone, divided by the panel's total. Limits: the angle window was set for 8 GeV beams; the per-run shares of the four low runs are in the CSV (133201 has only 37 in-time single photons). Numbers: <code>LE-8-steps-130962.csv</code>.</figcaption>
</figure>

<p class="reading">In run 130962, 37.1% of the single photons carry two or more tracks (the other low runs: 3.5-10.1% per run) and 26.9% have one positive track that is not identified as a proton (2.6-6.9%). Another 13.8% have a proton but fall outside the missing-mass window, and only 8 in-time events reach the angle step, which takes 14-30% per run in the other low runs. None passes. In this run the tracks that the chain gives do not make Compton protons.</p>
<p>Candidate causes, none tested:</p>
<ul>
<li>the tracking constants that the repaired database copy holds for this April 2025 run;</li>
<li>the GEM-TRD in the beam line, marked installed for 130962 only among these runs;</li>
<li>the trigger: 130962 ran on another trigger than the other low runs.</li>
</ul>
<p>GEM-TRD hits do not enter the track fit in this reconstruction, so the geometry fix itself is not expected to move tracks. <b>The cause is not known.</b> The full selection of 130962 is not usable. Its single-photon count sets no condition on tracks and is read: 7.98 ± 0.89 per 10⁵ triggers, 2.56 ± 0.28 per 10⁴ tags, inside the per-run range of the other low runs (1.33 to 4.63).</p>

<h3>What was planned and what came out</h3>
<p>Each line was written before the pass with its expected range. Met: the result lies in the range. Missed: it lies outside. Unchecked: the comparison cannot be read as the line was written.</p>
<div class="tablewrap"><table class="stack">
<caption class="small">LE-T3. The plan's lines (written 18 December) against the result, as the reading states them.</caption>
<thead><tr><th>line</th><th>expected</th><th>result</th><th>status</th></tr></thead>
<tbody>
<tr><td data-l="line">every file reconstructed and counted</td><td data-l="expected">28 of 28</td><td data-l="result">25 of 28 at first; 130962's 3 files crashed in the reconstruction, then ran with the geometry fix</td><td data-l="status"><span class="st in">met after the rerun</span></td></tr>
<tr><td data-l="line">single photons per trigger, low over regular</td><td data-l="expected">0.06 (0.02-0.15); totals: regular 4 000-4 500, low 150-400</td><td data-l="result">0.383 ± 0.024; totals 2 658 and 1 150</td><td data-l="status"><span class="st no">missed</span></td></tr>
<tr><td data-l="line">single photons per tag: low (2.5-6 GeV) and regular (8-11.7 GeV) equal within 30%; both sides equal at 2.5-6 GeV</td><td data-l="expected">ratio 0.7-1.3</td><td data-l="result">4.56 ± 0.28; the regular runs have no tags at 2.5-6 GeV</td><td data-l="status"><span class="st no">missed as written; unchecked as physics</span></td></tr>
<tr><td data-l="line">in-time tags per trigger; per low run, following the beam current</td><td data-l="expected">low 0.03-0.15, regular 1.2-1.6</td><td data-l="result">0.1175 and 1.400 (130962 alone: 0.312); beam current per run not read</td><td data-l="status"><span class="st in">met</span> <span class="st cand">current: not checked</span></td></tr>
<tr><td data-l="line">full selection kept, and its step-by-step shares</td><td data-l="expected">regular 10-30%; low 10-40% (if at least 50 single photons)</td><td data-l="result">regular 16.9%, steps within 2 sd of the trial; four low runs 23.2%; 130962 0 of 1 863</td><td data-l="status"><span class="st in">met</span> <span class="st no">130962 not usable</span></td></tr>
<tr><td data-l="line">spread of single photons per tag across the low runs</td><td data-l="expected">within a factor 3</td><td data-l="result">1.33 to 4.63, a factor 3.5; the three runs with 175 or more in-time events lie within a factor 1.33</td><td data-l="status"><span class="st no">missed narrowly</span></td></tr>
<tr><td data-l="line">speed and cost</td><td data-l="expected">0.08-0.20 s per trigger; 1 300-2 000 core-hours; stop at 2 500</td><td data-l="result">0.148 s; 1 889.1 core-hours for the pass; 2 066 with the 130962 rerun</td><td data-l="status"><span class="st in">met for the pass</span> <span class="st cand">total above the range, under the stop</span></td></tr>
</tbody></table></div>
<p>The per-trigger and per-tag lines were set on the first trials (4 and 68 in-time events), whose errors allowed the outcome.</p>

<h3>What is open</h3>
<ul>
<li>Why the low runs give 2.0 times more single photons per tag than the regular runs at the same beam energy, and 130962 0.76 times. The chance-tag test needs a new job.</li>
<li>Why the regular runs record no tag below 7 GeV: the tagger readout settings of these runs and the hall logbook are not yet read.</li>
<li>Why run 130962's tracks do not make Compton protons.</li>
<li>Run 133201 is low per tag (1.33 ± 0.31 at 2.5-6 GeV, 1.06 ± 0.26 at 8-11.7 GeV). 133199 and 133201 share the 3.2 GeV peak and differ by 2.6 times per tag.</li>
<li>Beam current, radiator and trigger per run were read for 133206 and 133189 only.</li>
<li>The angle window is not scaled to the low beam energy; the four low runs' largest loss (19.4% at the angle step) carries that caveat.</li>
<li>The projection to Compton points per newly reached block was not redone, and the purity of the simple count is not known.</li>
</ul>

<details><summary>For experts: per run</summary>
<div class="tablewrap"><table class="stack">
<caption class="small">LE-T4. Per run. Single photons after accidental subtraction (in time); "per 10⁴ tags" in the run's own beam range; then in the shared 8-11.7 GeV window. Database: Phase 8 repaired copy at 30 November 2026.</caption>
<thead><tr><th>run</th><th>side, beam</th><th>triggers</th><th>tags per trigger</th><th>single photons</th><th>per 10⁵ triggers</th><th>per 10⁴ tags</th><th>per 10⁴ tags at 8-11.7 GeV</th><th>full selection kept</th></tr></thead>
<tbody>
<tr><td data-l="run">132281</td><td data-l="side, beam">regular, 8-11.7 GeV</td><td class="num" data-l="triggers">4 146 485</td><td class="num" data-l="tags per trigger">1.397</td><td class="num" data-l="single photons">531.3 ± 41.5 (1 555)</td><td class="num" data-l="per 10⁵ triggers">12.81 ± 1.00</td><td class="num" data-l="per 10⁴ tags">0.92 ± 0.07</td><td class="num" data-l="per 10⁴ tags at 8-11.7 GeV">0.92 ± 0.07 (1 555)</td><td class="num" data-l="full selection">62.7 (11.8%)</td></tr>
<tr><td data-l="run">133180</td><td data-l="side, beam">regular, 8-11.7 GeV</td><td class="num" data-l="triggers">4 277 525</td><td class="num" data-l="tags per trigger">1.419</td><td class="num" data-l="single photons">536.0 ± 42.8 (1 644)</td><td class="num" data-l="per 10⁵ triggers">12.53 ± 1.00</td><td class="num" data-l="per 10⁴ tags">0.88 ± 0.07</td><td class="num" data-l="per 10⁴ tags at 8-11.7 GeV">0.88 ± 0.07 (1 644)</td><td class="num" data-l="full selection">103.0 (19.2%)</td></tr>
<tr><td data-l="run">133182</td><td data-l="side, beam">regular, 8-11.7 GeV</td><td class="num" data-l="triggers">4 371 885</td><td class="num" data-l="tags per trigger">1.408</td><td class="num" data-l="single photons">552.2 ± 43.1 (1 669)</td><td class="num" data-l="per 10⁵ triggers">12.63 ± 0.99</td><td class="num" data-l="per 10⁴ tags">0.90 ± 0.07</td><td class="num" data-l="per 10⁴ tags at 8-11.7 GeV">0.90 ± 0.07 (1 669)</td><td class="num" data-l="full selection">116.0 (21.0%)</td></tr>
<tr><td data-l="run">133202</td><td data-l="side, beam">regular, 8-11.7 GeV</td><td class="num" data-l="triggers">4 322 165</td><td class="num" data-l="tags per trigger">1.424</td><td class="num" data-l="single photons">483.8 ± 41.9 (1 574)</td><td class="num" data-l="per 10⁵ triggers">11.19 ± 0.97</td><td class="num" data-l="per 10⁴ tags">0.79 ± 0.07</td><td class="num" data-l="per 10⁴ tags at 8-11.7 GeV">0.79 ± 0.07 (1 574)</td><td class="num" data-l="full selection">74.7 (15.4%)</td></tr>
<tr><td data-l="run">133206</td><td data-l="side, beam">regular, 8-11.7 GeV</td><td class="num" data-l="triggers">4 408 125</td><td class="num" data-l="tags per trigger">1.351</td><td class="num" data-l="single photons">554.8 ± 42.4 (1 618)</td><td class="num" data-l="per 10⁵ triggers">12.59 ± 0.96</td><td class="num" data-l="per 10⁴ tags">0.93 ± 0.07</td><td class="num" data-l="per 10⁴ tags at 8-11.7 GeV">0.93 ± 0.07 (1 618)</td><td class="num" data-l="full selection">94.2 (17.0%)</td></tr>
<tr><td data-l="run">133189</td><td data-l="side, beam">low, 2.5-6 GeV</td><td class="num" data-l="triggers">6 409 753</td><td class="num" data-l="tags per trigger">0.256</td><td class="num" data-l="single photons">689.3 ± 50.7 (2 301)</td><td class="num" data-l="per 10⁵ triggers">10.75 ± 0.79</td><td class="num" data-l="per 10⁴ tags">4.20 ± 0.31</td><td class="num" data-l="per 10⁴ tags at 8-11.7 GeV">1.58 ± 0.15 (156)</td><td class="num" data-l="full selection">165.5 (24.0%)</td></tr>
<tr><td data-l="run">133198</td><td data-l="side, beam">low, 2.5-6 GeV</td><td class="num" data-l="triggers">7 515 850</td><td class="num" data-l="tags per trigger">0.094</td><td class="num" data-l="single photons">325.3 ± 24.4 (559)</td><td class="num" data-l="per 10⁵ triggers">4.33 ± 0.33</td><td class="num" data-l="per 10⁴ tags">4.63 ± 0.35</td><td class="num" data-l="per 10⁴ tags at 8-11.7 GeV">2.57 ± 0.28 (93)</td><td class="num" data-l="full selection">78.3 (24.1%)</td></tr>
<tr><td data-l="run">133199</td><td data-l="side, beam">low, 2.5-6 GeV</td><td class="num" data-l="triggers">5 031 440</td><td class="num" data-l="tags per trigger">0.062</td><td class="num" data-l="single photons">108.7 ± 13.6 (175)</td><td class="num" data-l="per 10⁵ triggers">2.16 ± 0.27</td><td class="num" data-l="per 10⁴ tags">3.48 ± 0.44</td><td class="num" data-l="per 10⁴ tags at 8-11.7 GeV">1.74 ± 0.30 (39)</td><td class="num" data-l="full selection">18.7 (17.2%)</td></tr>
<tr><td data-l="run">133201</td><td data-l="side, beam">low, 2.5-6 GeV</td><td class="num" data-l="triggers">5 354 494</td><td class="num" data-l="tags per trigger">0.037</td><td class="num" data-l="single photons">26.7 ± 6.2 (37)</td><td class="num" data-l="per 10⁵ triggers">0.50 ± 0.12</td><td class="num" data-l="per 10⁴ tags">1.33 ± 0.31</td><td class="num" data-l="per 10⁴ tags at 8-11.7 GeV">1.06 ± 0.26 (20)</td><td class="num" data-l="full selection">4.8 (18.1%)</td></tr>
<tr><td data-l="run">130962</td><td data-l="side, beam">low, 2.5-6 GeV</td><td class="num" data-l="triggers">5 167 388</td><td class="num" data-l="tags per trigger">0.312</td><td class="num" data-l="single photons">412.5 ± 45.9 (1 863)</td><td class="num" data-l="per 10⁵ triggers">7.98 ± 0.89</td><td class="num" data-l="per 10⁴ tags">2.56 ± 0.28</td><td class="num" data-l="per 10⁴ tags at 8-11.7 GeV">0.67 ± 0.09 (124)</td><td class="num" data-l="full selection">not usable: 0 of 1 863 in time</td></tr>
</tbody></table></div>
<p class="small">Records: plan <code>space-ecal/phase14-calib/low-energy-compton/expectation-63.md</code> (stamped 2026-12-18T16:13:59Z) and reading <code>reading-63.md</code> with its dated notes (same-window check 06:59Z, L3 unchecked 07:02Z, run database 07:05Z, chance-tag candidate 08:00Z, held-file database check 16:33Z on 19 December; run 130962 01:20Z on 20 December UTC); run 130962 plan <code>expectation-68.md</code>. Sums: script 1235 to <code>stat-2026-12-20.yaml</code> (28 of 28 files) and <code>stat-2026-12-19.yaml</code> (the four low runs without 130962), from the per-file summaries of scripts 1214 (counts by beam bin) and 1232 (step by step) in <code>/data/halld-goes-brrr/ecal/phase14/p14-lowe/stat/</code>; file list <code>stat-lists/list-2026-12-18.txt</code>. Same-window numbers: <code>internal/phase14-calib/low-energy-stat/same_energy_130962.py</code> and <code>pertrig.py</code>. Figures LE-5 to LE-8 and their CSVs: <code>internal/phase14-calib/low-energy-stat/le5_figs.py</code>, which checks every plotted value against the reading. The reading quotes 2.28 ± 0.18 and 2.00 ± 0.14 from rounded inputs; the unrounded sums give 2.29 ± 0.19 and 2.00 ± 0.15. Chain: script 1234 (array lowe-p14-stat: 850 reconstruction on tree r590-fix14, 860 records, 1214, 1232; 8 cpus, one raw file per task); 130962 by 1239 on tree r590-fix14g (DGeometry GetGEMTRDz and GetGEMTRDxy_vec from halld_recon master, commit 3604163ee with pull request 1247's size checks), crash signature EF49. Database file <code>inputs/ccdb-p8/ccdb-2026-12-01-showercorr-2026-08-17.sqlite</code> (EC-D-469). Held-file check: 1214 on run 132281's skim records, 1 406 548 triggers, repaired copy 25 112.3 against live 25 482.7 single photons at 8-11.7 GeV (ratio 1.0147, uncorrelated bound about 1.5%). Run database (RCDB) for 133206 and 133189: radiator JD80-212 at 0/90 and 45/135, run types PHYSICS_DIRC and EXPERT, DAQ setup hd_all.tsg_HLN_TRD, trigger file FCAL_BCAL_PS_2025_mod_m9.conf; tagger crates ROCTAGH1 0.97 against 9.9 kB per event, ROCTAGM1 0.87 against 6.1, ROCTAGMH 0.42 against 20.0. 130962: GEM-TRD install status 1, LLN trigger (others HLN); track fit without TRD hits (TRKFIT:USE_TRD_HITS false). Decisions EC-U-447 (the request), EC-U-437, EC-U-434 (tape), EC-U-449 (held-out runs), EC-U-451 (130962 through the standard chain), EC-D-463, EC-D-469.</p>
</details>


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

<h2>What the raw files gave</h2>
<p>Each trial reconstructed one raw file of 160 000 triggers with the collaboration's reconstruction, then counted two things:</p>
<ul>
<li><b>The simple count:</b> events with exactly one forward photon above 0.25 GeV and no other forward shower above 0.05 GeV, where the photon carries 0.85-1.10 of an in-time tagged beam photon's energy. It sets no condition on tracks, so a fault in track reconstruction cannot hide events from it. Accidental tags (6-18 ns away) are subtracted with weight −1/6.</li>
<li><b>The full selection:</b> exactly one track in the event, positive, identified as a proton, with its vertex in the target; then the energy-balance and angle windows of the calibration, scaled to the beam energy. It is the same selection the calibration uses on the 2025-01 fit runs.</li>
</ul>
<p>Results, one trial at a time:</p>
<ul>
<li><b>Run 133199</b> (2025-01, photon peak 3.2 GeV):
<ul>
<li>tags: 0.062 in time per trigger at 2.5-6 GeV; the tagger records beam photons from 2.5 GeV up (the skim's 7.5 GeV floor was the skim's own cut)</li>
<li>simple count at 2.5-6 GeV: 4 in time, 1.8 after accidentals; 90% upper bound 8 events, 5.0 per 10⁵ triggers</li>
<li>full selection: 0 candidates in every beam bin</li>
<li>trigger: single forward photons are recorded from 0.25 GeV up with no step, so the trigger does not explain the low count</li>
<li>speed: 0.10 s per trigger</li>
</ul></li>
<li><b>Run 132281</b> (2025-01 production, photon peak 8.9 GeV; the check that the chain sees Compton events at all):
<ul>
<li>tags: 1.40 in time per trigger at 8-11.7 GeV</li>
<li>simple count at 8-11.7 GeV: 68 in time, 31.7 after accidentals (1.4 ± 0.4 per 10⁴ tags)</li>
<li>full selection: 5.6 events, so it keeps about 18% of the simple count</li>
<li>speed: 0.155 s per trigger</li>
</ul></li>
<li><b>Run 140797</b> (2026-03, hydrogen, 3.8 GeV electrons):
<ul>
<li>tags: 0.60 in time per trigger, 95 772 in the file; 52 460 at 1.0-1.2 GeV, 11 858 above 2.5 GeV</li>
<li>simple count at 2.5-3.5 GeV: 4.9 ± 2.6 per 10⁴ tags</li>
<li>full selection: 0 crystal candidates (90% bound 2.3 per file), no Compton peak in the missing mass below 2.5 GeV</li>
<li>calorimeter activity: about 0.07 forward showers per trigger, too few photon pairs to judge the 2026 calibration from this sample</li>
<li>speed: 0.045 s per trigger</li>
</ul></li>
</ul>
<p class="reading">Projected to a full pass of the 13 low-peak 2025-01 runs or of 5 000 core-hours of 2026-03 hydrogen files, every newly reached block gets fewer than 10 events even at the 90% upper bound and before the selection loss. A block-level Compton point needs about 50 events (a 1% level with a 7% single-photon width). The rule written before the 2026-03 trial asked for at least 50 events on each of at least 100 newly reached crystal or inner-glass blocks within 5 000 core-hours, so at least 5 000 events. The 2026-03 projection is 10 500 events (90% bound 23 200) spread over 2 630 blocks; after the selection's 18% keep even the bound is about 4 100. The three trials used about 17 core-hours.</p>
<p class="small"><i>Correction, 19 December 2026:</i> this projection rests on the one-file trials. The statistics pass measured 1 150 ± 58 single photons (267 ± 18 after the full selection) in four low runs of 24.3 million triggers, with per-run rates from 0.50 to 10.75 per 10⁵ triggers. The projection was not recomputed from these numbers.</p>

<h2>Where the full selection loses events</h2>
<p>The question: on a production raw file the full selection keeps only 18% of the simple count. Is the proton badly reconstructed, or does the loss come from somewhere else?</p>
<p>Each event of the simple count was followed through the full selection, step by step, on the stored records of run 132281 (beam 8-11.7 GeV). First, the photon alone gives the momentum transfer |t|, from its angle and the beam energy. Below 0.08 GeV² the proton is too slow to leave the target, so no selection with a detected proton can keep those events. Above the floor, each event is assigned to the first step it fails. A second, looser selection then asks for exactly one good proton but allows other tracks in the event. Each bar below is a disjoint part of the simple count.</p>

![where the full Compton selection loses single-photon events on run 132281: four losses of similar size](../../../assets/low-energy-compton/LE-4-selection-cutflow-132281.png)

<p class="reading">No single step explains the 18%. About a quarter of the simple count (8.2 ± 5.0) sits below the momentum-transfer floor. Above it, a good proton is found in 17.3 of 23.5 events (74%). The windows remove 7.0 ± 3.7 of the events with a proton, and the one-track rule removes 4.7 ± 2.5 more that have a good proton and pass the windows. Each loss is under 2 standard deviations on its own (68 in-time events).</p>
<p class="small"><i>Update, 19 December 2026:</i> on the five regular runs of the statistics pass (8 060 in-time single photons) the full selection keeps 16.9%. That count puts the track-count step first, so its shares are not the bars of this figure: below the floor 23.9%, no track or two or more tracks 32.6%, no good proton 10.2%, outside the windows 16.3%, passed 16.9% (shares of the 2 658 single photons). Each lies within 2 sd of this file's share.</p>
<p>The one-track rule is part of the calibration's own selection on the fit runs. If the extra tracks are noise (a split proton track, a track from another beam bunch), allowing them could add up to about 80% more Compton photons per block there, by this one file's numbers. What the extra tracks are was not looked at.</p>
<details class="explain"><summary>Why "a good proton is found in 74%" is not a proton efficiency</summary>
<p>The 6.2 events above the floor without a good proton may hold non-Compton single photons as well as Compton events whose proton was lost. The simple count's purity is not known, so this share is a lower limit on the proton-finding efficiency, measured on few events. On the fit runs the proton, when found, predicts the photon energy to better than 0.05% (Phase 13 tagger check).</p>
</details>
<p>On the two low-energy files the same count gives too few events to read: run 133199 at 2.5-6 GeV has 1.3 events above the floor, none passing; run 140797 at 2.5-3.8 GeV has 2.8 above the floor, 2.0 passing.</p>

<h2>How it was done</h2>
<ol>
<li>Run metadata: RCDB conditions (beam energy, photon peak, radiator, target, solenoid, trigger count) for all runs; EPICS beam energy per run; the list of raw files on the disk cache.</li>
<li>Step-by-step count (18 December): script <code>1232_p14_lowe_cutflow.py</code> on the trial records of runs 132281, 133199 and 140797 (login node, no job); figure by <code>1233_p14_lowe_cutflow_fig.py</code>. Counts only, no fit; errors are the square root of the summed squared weights.</li>
<li>Floor: on the 97 fit runs' stored Compton photons (accidentals subtracted by their weights), the photon's distance from the beam (centre of its largest block) and |t| = 2EE′(1 − cos θ) per bin of E′, with θ seen from the target centre.</li>
<li>Reach: two-body kinematics γp → γp at the floor, with the face planes of the crystals and the glass, and the block layout.</li>
</ol>

<h2>Limits and open questions</h2>
<ul>
<li>Each period was measured on one raw file. The 2025-01 estimate rests on 4 in-time events (hence the 90% bound); the 2026-03 one on a few tens. <span class="small"><i>Update, 19 December 2026:</i> for 2025-01 the statistics pass replaces this with 28 raw files (3 072 in-time single photons in four low runs).</span></li>
<li>The step-by-step count of the 18% keep rests on one raw file (68 in-time events): it shows four losses of similar size, none established alone. What the extra tracks in the one-track losses are, and how pure the simple count is, were not checked.</li>
<li>Why run 133199 records so few tagged photons per trigger was not checked (it ran at 8.2 nA; beam current, tagger readout or trigger mix). <span class="small"><i>Update, 19 December 2026:</i> still open. The run database shows the tagger read out in another configuration in low run 133189 than in regular run 133206 (see "The 7 GeV gap").</span></li>
<li>The floor was measured at 7.5-11.6 GeV. At 3-4 GeV the proton is slower for the same |t|, and its detection may need a higher floor; the reach would then shrink.</li>
<li>An earlier statement on this work, "no crystal can get a low-energy Compton point", read the floor from one block (0.122 GeV²). It is withdrawn.</li>
</ul>

<details><summary>For experts: sources</summary>
<p class="small">Record: <code>space-ecal/phase14-calib/low-energy-compton/README.md</code>; log <code>phase14-calib/item2-low-energy-runs.md</code>. Scripts 1100 and 1108 (run metadata), 1212 (floor, on <code>phase13/block-recal/extract</code>, 97 fit runs), 1213 (figures). Floor table <code>internal/phase14-calib/item2/floor.yaml</code>: |t| p1 0.08, p5 0.10 GeV² for E′ 8-12 GeV; radius p1 23.5, 20.5, 18.5, 16.5, 15.5 cm for E′ 7-8 … 11-12 GeV. Face planes 636.909 cm (crystals), 624.620 cm (glass), target centre 65 cm; crystal pitch 2.09 cm, glass 4.0157 cm. Block tables: range r0 of the program's tables refitted on SomovNew energies. Decisions EC-U-400, EC-D-402, EC-U-401, EC-U-434, EC-U-435. Trials: expectation and reading 45 (run 133199, job 16935407), 46 (run 132281, job 16937596), 47 (run 140797, jobs 16958814 and 16960048; decisions EC-D-447 local copy with the GEM-TRD marked not installed, EC-D-448 item closed for 2026-03). Scripts 850 (reconstruction, tree r590-fix14), 860 (records), 1214 (counts), 1215 (one-allocation trial chain), 1217 (trigger).</p>
</details>

</div>
