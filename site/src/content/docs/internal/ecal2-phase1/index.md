---
title: "Networks, ILRECO and the collaboration's reconstruction on the new calibration"
description: Twelve network versions, ILRECO and the collaboration's reconstruction measured on the same real events with the calibration of 24 December 2026. A measurement; nothing was trained or selected.
tableOfContents:
  maxHeadingLevel: 3
---

<style>
.sl-markdown-content .r-ecal2p1 {--bg:#f6f6f2;--panel:#fff;--fg:#1b1e24;--muted:#5a5f69;--line:#d8d9d2;--acc:#a14b12;--warn-bg:#fbe7c6;--warn-fg:#6a3d00;--code:#eeefe9}
:root[data-theme="dark"] .sl-markdown-content .r-ecal2p1 {--bg:#14171b;--panel:#1b1f25;--fg:#e8e8e3;--muted:#a2a7b0;--line:#323741;--acc:#f0a36b;--warn-bg:#3e2d10;--warn-fg:#f6d49a;--code:#242931}
.sl-markdown-content .r-ecal2p1 p, .sl-markdown-content .r-ecal2p1 li {max-width:72ch}
.sl-markdown-content .r-ecal2p1 .answer {background:var(--panel);border:1px solid var(--line);border-left:5px solid var(--acc);border-radius:8px;padding:14px 18px;display:flex;flex-direction:column;gap:9px}
.sl-markdown-content .r-ecal2p1 .answer p {max-width:none;margin:0}
.sl-markdown-content .r-ecal2p1 .internal {background:var(--warn-bg);color:var(--warn-fg);border-radius:8px;padding:8px 14px;font-size:.92rem}
.sl-markdown-content .r-ecal2p1 img {width:100%;height:auto;background:#fff;border-radius:4px;border:1px solid var(--line)}
.sl-markdown-content .r-ecal2p1 .figcap {font-size:.9rem;color:var(--muted);margin-top:4px}
.sl-markdown-content .r-ecal2p1 .tw {overflow-x:auto;border:1px solid var(--line);border-radius:8px;background:var(--panel)}
.sl-markdown-content .r-ecal2p1 table {border-collapse:collapse;width:100%;font-size:.9rem;margin:0}
.sl-markdown-content .r-ecal2p1 th, .sl-markdown-content .r-ecal2p1 td {padding:6px 9px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
.sl-markdown-content .r-ecal2p1 th {background:var(--code);font-weight:600}
.sl-markdown-content .r-ecal2p1 td.n, .sl-markdown-content .r-ecal2p1 th.n {text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
.sl-markdown-content .r-ecal2p1 tr:last-child td {border-bottom:none}
.sl-markdown-content .r-ecal2p1 .ref {font-family:"IBM Plex Mono",ui-monospace,monospace;font-size:.8em;color:var(--muted)}
.sl-markdown-content .r-ecal2p1 details {background:var(--panel);border:1px solid var(--line);border-radius:8px;padding:10px 14px}
.sl-markdown-content .r-ecal2p1 details>summary {cursor:pointer;font-weight:600}
.sl-markdown-content .r-ecal2p1 .flow {display:flex;flex-wrap:wrap;gap:8px;align-items:stretch}
.sl-markdown-content .r-ecal2p1 .flow>div {flex:1 1 150px;background:var(--panel);border:1px solid var(--line);border-radius:8px;padding:8px 10px;font-size:.88rem}
.sl-markdown-content .r-ecal2p1 .flow>div b {display:block;color:var(--acc)}
</style>

<div class="report r-ecal2p1">

<p class="internal"><strong>Hall D internal.</strong> Real-data results; do not share outside the GlueX collaboration. Report of 25 December 2026.</p>

<div class="answer">
<p><strong>Asked.</strong> The calorimeter was recalibrated on 24 December 2026. Do the photon-finding networks, taken as they are and never retrained, measure photons better than ILRECO and the collaboration's reconstruction on real data with the new constants?</p>
<p><strong>Crystals: no.</strong> On 13 runs that tuned nothing, the best network (the stitched one) is level with ILRECO in the width of the Compton energy ratio (2.077% against 2.079%, difference −0.002 ± 0.005 point) and 0.011 ± 0.002 point wider in the π⁰ → γγ peak averaged over photon energy (2.349% against 2.338%). The other four networks are 0.15 to 0.21 point wider on Compton photons. One exception by energy: the one-detector network's π⁰ peak is 0.06 to 0.10 point narrower than ILRECO's below 1 GeV, by one of two width estimates.</p>
<p><strong>Lead glass: a narrower π⁰ peak, a wider Compton peak.</strong> The one-detector network gives a π⁰ peak 0.134 ± 0.008 point narrower than ILRECO (5.350% against 5.484%, 2.4% of the width), clearly so above 1 GeV. The picture and peeling networks gain 0.05 to 0.06 point, and below 1.5 GeV that gain depends on how the width is estimated. The η → γγ peak in glass, which the energy curve was not tuned on, agrees in sign for four of the five networks (−0.03 to −0.09 point; two of them under two errors). Compton photons in glass (8 to 11.6 GeV) are 0.12 to 0.22 point wider with every network. Most of the π⁰ gain was already in the networks trained on simulation; tuning on real photons added it only for the picture network.</p>
<p><strong>Mesons found: ILRECO first.</strong> The networks find 2.1% (stitched) to 10.8% (peeling with hit times) fewer π⁰ than ILRECO. For η the stitched network is level with ILRECO (−0.7 ± 0.2% on the 13 runs, +0.1 ± 0.2% on the 93 tuning runs); the others find 4.2 to 7.4% fewer.</p>
<p><strong>Not verified.</strong> Why three runs lose 10% of the pairs of two networks (a hypothesis: extra low-energy network photons; no lost pair was traced); whether hit-time handling explains the network with hit times; how much the networks' peak shape, which differs from ILRECO's, moves a Gaussian width. A "point" here is a percentage point of a relative width.</p>
</div>

## The idea

The forward calorimeter is a wall of blocks that light up when a photon hits them: lead-tungstate crystals in the middle (ECAL), lead glass around them (FCAL). A photon spreads its energy over several neighbouring blocks, a *shower*. **Reconstruction** is the step that turns the lit blocks ("hits") of one event into a list of photons, each with an energy and a position. When two photons land close together their showers overlap, and the methods differ in how they divide the shared blocks.

Three kinds of reconstruction read the same hits here. The **collaboration's reconstruction** is the default of halld_recon. **ILRECO** is an island algorithm: it fits known shower shapes to each group of touching blocks. The **networks** are small neural networks that read all hits of an event at once; they were trained on simulated photons, and five of them were then tuned on real photons. Their designs are on [Networks](../../networks/).

Two reference processes tell how well a method measures photons, without knowing the truth of any single event:

- **Compton scattering** (γp → γp): one photon in the calorimeter whose energy is fixed by the beam energy and the angles. The measure is the width of the ratio of measured to predicted energy: narrower means better energy resolution.
- **π⁰ → γγ and η → γγ**: two photons whose invariant mass must come out at the meson mass (134.977 and 547.86 MeV). The measure is the width of the mass peak divided by its position, and the number of mesons in the peak.

<div class="flow">
<div><b>1. Hits</b>one event, the blocks that lit up, with the calibration of 24 December 2026</div>
<div><b>2. Three kinds of reconstruction</b>the collaboration's, ILRECO, 12 network versions: all on the same events</div>
<div><b>3. Photons</b>energy and position; a network's energy is multiplied by an energy curve</div>
<div><b>4. Reference processes</b>Compton γp → γp, π⁰ → γγ, η → γγ</div>
<div><b>5. Measures</b>peak width, peak position, mesons found, by detector region and photon energy</div>
</div>

**The energy curve.** A network's raw energy is off by a few percent, differently in crystals and glass and at different energies. A curve (one factor per energy, nine points per detector) corrects it. The curve is tuned on one set of runs so that the network's π⁰ peak sits on the π⁰ mass in every energy bin, and judged on other runs.

## Results

All numbers in this part are from the **13 comparison runs**: runs that fitted neither the calibration nor any energy curve, 4 288 995 selected events (one proton track, the beam photon tagged). Errors come from resampling the runs; a difference between two methods is taken on the same resamples, so its error is smaller than the errors of the two values.

### π⁰ by detector region and photon energy

The next two figures use one layout: a column per region of the detector, a row per quantity, the energy of the softer photon along x. Top row: π⁰ found, relative to a reference method. Middle: peak width over position. Bottom: peak position relative to the π⁰ mass. The first figure compares the collaboration's reconstruction, ILRECO and two networks; the second ILRECO and the other three networks.

![π⁰ by region and energy: collaboration's reconstruction, ILRECO, stitched and picture networks](./E2-1.png)

<p class="figcap">E2-1. At the crystal-glass line ILRECO and the networks find 35 to 85% more π⁰ than the collaboration's reconstruction. The positions of the networks are flat in energy because their energy curve was tuned to make them so; a position decides nothing here.</p>

![π⁰ by region and energy: ILRECO and the one-detector, peeling and peeling-with-time networks](./E2-2.png)

<p class="figcap">E2-2. Counts are relative to ILRECO here. In lead glass the one-detector network is narrower than ILRECO in every energy bin, beyond three errors above 1 GeV (−0.08 to −0.23 point), and finds 8.1% fewer π⁰ there. The network with hit times is the widest below 2 GeV and finds the fewest; above 2 GeV in glass it is 0.05 to 0.09 point narrower than ILRECO.</p>

### The three widths, every method

Each row is one method; each panel one width in percent, smaller is better. Filled markers are the networks tuned on real photons, open ones the same networks before that tuning and two trained on simulation only. The dashed line is the collaboration's reconstruction.

![Three widths for fifteen methods: Compton energy ratio in the crystals, π⁰ peak in the crystals, π⁰ peak in lead glass](./E2-3.png)

<p class="figcap">E2-3. Left: Compton photons in the crystals. Middle and right: π⁰ → γγ with both photons in the crystals or both in lead glass, softer photon 0.5 to 4 GeV. In the crystals ILRECO and the stitched network are the narrowest; in lead glass the one-detector network is. The open markers lie close to the filled ones: the networks before tuning on real photons already had most of the glass gain (one-detector −0.120 ± 0.008 before, −0.134 after).</p>

### How many π⁰ and η each method finds

The count is the area of the fitted peak. It is shown relative to the collaboration's reconstruction, which finds the fewest: under the new calibration it has no π⁰ peak when a glass photon is below 0.25 GeV, and it loses pairs at the crystal-glass line. Read the distances between ILRECO and the networks.

![π⁰ and η found by every method, relative to the collaboration's reconstruction](./E2-4.png)

<p class="figcap">E2-4. ILRECO finds 23.4 ± 0.2% more π⁰ than the collaboration's reconstruction, the stitched network 20.8%, the others 10 to 17%. Against ILRECO that is −2.1% to −10.8%.</p>

### The peaks themselves

Two-photon mass spectra of four methods on the same events, with the fit used for every number above: a Gaussian on a smooth background.

![π⁰ and η mass spectra with fits for four methods](./E2-6.png)

<p class="figcap">E2-6. All regions and energies together. The error on an absolute count (about 11%) comes from resampling 13 runs of very different size; ratios between methods carry errors of 0.1 to 0.5%.</p>

### π⁰ against the distance between the two photons

Overlapping showers are the hard case. The x axis is the distance of the two photons in block widths; y is π⁰ found relative to the collaboration's reconstruction.

![π⁰ found against the distance of the two photons, ILRECO and two networks](./E2-7.png)

<p class="figcap">E2-7. The stitched network finds 6 to 10% more π⁰ than ILRECO beyond 20 block widths and 2 to 3% fewer below 15. No method has a fitted peak below 3 block widths in this selection.</p>

### What tuning on real photons changed

Each network was first trained on simulation and then tuned on real Compton photons. The figure shows the tuned network minus the same network before tuning.

![Tuned on real photons minus before, five networks](./E2-5.png)

<p class="figcap">E2-5. The largest changes are 0.075 point: the peeling network on Compton photons and the picture network in lead glass (−0.073). The stitched network did not move.</p>

### What the energy curve changed

The same network with the curve tuned onto the π⁰ mass on the new calibration, minus the same network with the curve it had before.

![New energy curve minus the previous one, five networks](./E2-9.png)

<p class="figcap">E2-9. The new curve gives 0.03 to 0.05 point of the lead-glass gain over ILRECO: with the previous curve the one-detector network was 0.094 point narrower than ILRECO in glass, with the new one 0.134. The stitched network's small gain (−0.023) exists only with the new curve.</p>

### Do the 13 runs agree with the runs that tuned the curves?

The energy curves were tuned on 93 other runs. If a result were an artefact of that tuning, it would be weaker on the 13.

![The 13 comparison runs beside the 93 runs used for calibration and tuning](./E2-8.png)

<p class="figcap">E2-8. Every headline width on the 13 runs is within 0.044 point of its value on the 93 runs, for every method. Before the 13 runs were opened, 92 cells in which a tuned network beat ILRECO on the 93 runs were written down; 74 hold on the 13, 8 keep their sign below two errors, 1 changes sign, 9 have no error estimate.</p>

## How it was done

1. **One reconstruction pass per run** with a frozen copy of the calibration database (24 December 2026). It writes the collaboration's photons, ILRECO's photons and the calibrated hits. Established practice.
2. **Networks on the stored hits.** Each of the 12 network versions reads the hits of the same events. New in this program: no network was retrained; they are the versions of the earlier ECAL program.
3. **Energy curve.** On the 93 tuning runs, the π⁰ peak of each network family is moved onto 134.977 MeV in each energy bin of each detector, iterated until every bin is within 0.035%. The 13 comparison runs take no part.
4. **Same selection for every method:** one proton track, a tagged beam photon in time, photons above 0.25 GeV (crystals) or 0.10 GeV (glass). An event enters the π⁰ sample by its number of photons above threshold.
5. **Fits.** Gaussian on a polynomial background for mass peaks; a robust width for the Compton ratio. Errors by resampling runs, 200 times.
6. **Order of reading.** Expected values were written down and time-stamped before each table was built. The cells to confirm were fixed on the 93 runs, the scripts frozen by checksum, and only then were the 13 runs read.
7. **Review.** A reviewer with no part in the work recomputed about 170 numbers from the tables, and two outside language models read a numbers-only summary. Their corrections are in this page: the crystal statement narrowed, the glass Compton result and the share of the gain present before tuning added, three causes reworded as unmeasured.

## Limits and open questions

- **Some gains depend on the width estimator.** A second estimate of the width (straight background from the sidebands, Gaussian on the core of the peak; no errors yet) agrees for the one-detector network in glass above 1 GeV. It disagrees in sign for the picture and peeling networks in glass at 0.75 to 1.5 GeV, and it does not show the one-detector network's advantage in the crystals below 1 GeV on the tuning runs.
- **Compton photons in lead glass are wider with every network** (+0.12 ± 0.05 to +0.22 ± 0.07 point on the 13 runs). The glass gain is a π⁰ and η result at 0.5 to 4 GeV; it does not extend to 8 to 11.6 GeV.
- **The glass gain is with fewer π⁰.** The one-detector, picture and peeling networks find 8.1, 9.1 and 9.6% fewer glass π⁰ than ILRECO. On the pairs both methods find the gain stays (−0.15, −0.10, −0.09 point), so it is not made by dropping pairs; the pairs only ILRECO finds were not looked at.
- **Against the collaboration's reconstruction the networks' gain in π⁰ found is at the crystal-glass line** (+51 to +64%). In lead glass alone they find +6.2% (stitched), +1.3% (one-detector), +0.3% (picture), −0.2% (peeling) and −5.1% (peeling with time) against it; ILRECO finds +10.3%.
- **Over all cells of the table** the tuned networks are beyond three errors better than ILRECO in 71 cells and worse in 374.
- **Widths summed over photon energy favour the networks by construction.** Their peak position is flat in energy after the curve; ILRECO's moves between 133.9 and 136.8 MeV in glass. The headline uses widths per energy bin and their mean.
- **Counts depend on the threshold.** Changing the energy curve moves a network's π⁰ count by +0.1 to −1.5% (by −0.8 to −4.9% with a defective curve tried first). The distance to ILRECO is larger than that with every curve.
- **Three of the 93 tuning runs lose 10 to 11% of the pairs of the picture and peeling networks.** In four runs the networks give 0.15 to 0.2 more photons per event than elsewhere; an extra low-energy photon that passes the glass threshold changes the photon count of the event. This is a hypothesis: no lost pair was traced, and a 1 to 2% change of the energy factor moving 10% of the pairs needs a sharp feature near 0.10 GeV in those runs. None of the 13 comparison runs shows the extra photons.
- **Peak positions depend on the estimator** for the networks (0.3 to 0.7% between two estimators), which says their peaks have another shape than ILRECO's. A Gaussian width of such a peak can be off by 0.01 to 0.02 point, the size of the stitched network's difference to ILRECO in the crystals.
- **Lead-glass π⁰ positions are 0.36 to 0.48% higher on the 13 runs than on the tuning runs** for every method, the collaboration's and ILRECO included: a property of the calibration on runs that did not fit it.
- **The network with hit times is the widest in the π⁰ and finds the fewest.** An earlier check of this phase found that the networks see only hits within 10 ns of the highest one; whether that explains it was not measured. It was as wide before the tuning on real photons (within 0.015 point).
- **The calibration's own effect on the networks was not measured:** no method was run on the old constants here.
- **Nothing was trained.** The question whether networks trained on the new calibration do better is open; this page is its baseline.

## For experts

<details>
<summary>Headline table, 13 comparison runs</summary>

<div class="tw"><table>
<thead><tr><th>Quantity</th><th class="n">Collaboration's</th><th class="n">ILRECO</th><th class="n">Stitched</th><th class="n">One-detector</th><th class="n">Picture</th><th class="n">Peeling</th><th class="n">Peeling with time</th></tr></thead>
<tbody>
<tr><td>Compton width, crystals, %</td><td class="n">2.104</td><td class="n">2.079</td><td class="n">2.077</td><td class="n">2.286</td><td class="n">2.292</td><td class="n">2.225</td><td class="n">2.229</td></tr>
<tr><td>minus ILRECO, point</td><td class="n"></td><td class="n"></td><td class="n">−0.002 ± 0.005</td><td class="n">+0.207 ± 0.009</td><td class="n">+0.214 ± 0.010</td><td class="n">+0.146 ± 0.010</td><td class="n">+0.150 ± 0.007</td></tr>
<tr><td>π⁰ width, crystals, 0.5 to 4 GeV, %</td><td class="n">2.416</td><td class="n">2.338</td><td class="n">2.349</td><td class="n">2.358</td><td class="n">2.415</td><td class="n">2.436</td><td class="n">2.498</td></tr>
<tr><td>minus ILRECO, point</td><td class="n"></td><td class="n"></td><td class="n">+0.011 ± 0.002</td><td class="n">+0.019 ± 0.009</td><td class="n">+0.077 ± 0.007</td><td class="n">+0.098 ± 0.007</td><td class="n">+0.159 ± 0.013</td></tr>
<tr><td>π⁰ width, lead glass, 0.5 to 4 GeV, %</td><td class="n">5.565</td><td class="n">5.484</td><td class="n">5.461</td><td class="n">5.350</td><td class="n">5.421</td><td class="n">5.437</td><td class="n">5.656</td></tr>
<tr><td>minus ILRECO, point</td><td class="n"></td><td class="n"></td><td class="n">−0.023 ± 0.008</td><td class="n">−0.134 ± 0.008</td><td class="n">−0.063 ± 0.007</td><td class="n">−0.047 ± 0.007</td><td class="n">+0.173 ± 0.022</td></tr>
<tr><td>the same on pairs both methods find, point</td><td class="n"></td><td class="n"></td><td class="n">−0.047</td><td class="n">−0.152</td><td class="n">−0.102</td><td class="n">−0.088</td><td class="n">+0.173</td></tr>
<tr><td>Compton width, lead glass, minus ILRECO, point</td><td class="n"></td><td class="n"></td><td class="n">+0.122 ± 0.049</td><td class="n">+0.144 ± 0.070</td><td class="n">+0.212 ± 0.060</td><td class="n">+0.216 ± 0.068</td><td class="n">+0.171 ± 0.071</td></tr>
<tr><td>η width, lead glass, minus ILRECO, point</td><td class="n"></td><td class="n"></td><td class="n">−0.050 ± 0.026</td><td class="n">−0.055 ± 0.027</td><td class="n">−0.034 ± 0.027</td><td class="n">−0.085 ± 0.022</td><td class="n">+0.082 ± 0.034</td></tr>
<tr><td>π⁰ glass width before tuning on real photons, minus ILRECO, point</td><td class="n"></td><td class="n"></td><td class="n">−0.024 ± 0.008</td><td class="n">−0.120 ± 0.008</td><td class="n">+0.009 ± 0.007</td><td class="n">−0.027 ± 0.008</td><td class="n">+0.163 ± 0.017</td></tr>
<tr><td>π⁰ found in lead glass, against ILRECO, %</td><td class="n"></td><td class="n"></td><td class="n">−3.8</td><td class="n">−8.1</td><td class="n">−9.1</td><td class="n">−9.6</td><td class="n">−14.0</td></tr>
<tr><td>π⁰ found, against ILRECO, %</td><td class="n">−19.0</td><td class="n"></td><td class="n">−2.1 ± 0.1</td><td class="n">−5.2 ± 0.1</td><td class="n">−6.6 ± 0.1</td><td class="n">−7.1 ± 0.1</td><td class="n">−10.8 ± 0.4</td></tr>
<tr><td>η found, against ILRECO, %</td><td class="n">−18.4</td><td class="n"></td><td class="n">−0.7 ± 0.2</td><td class="n">−4.2 ± 0.3</td><td class="n">−4.2 ± 0.3</td><td class="n">−5.5 ± 0.4</td><td class="n">−7.4 ± 0.3</td></tr>
</tbody></table></div>

On the 93 tuning runs the differences to ILRECO are: Compton +0.005, +0.228, +0.237, +0.172, +0.167; π⁰ glass −0.022, −0.143, −0.065, −0.046, +0.155; π⁰ found −2.0, −4.9, −6.7, −7.2, −10.3%.
</details>

<details>
<summary>Samples, selections and settings</summary>

- Calibration: package 1 of the calibration program, database snapshot of 24 December 2026, one calibration time for every run.
- Comparison runs (13, read whole): 132195, 132272, 132273, 132298, 132308, 132345, 132368, 132429, 132447, 132462, 132464, 133583, 133597. Tuning runs: 93 of the 96 calibration fit runs that are on disk, first 400 000 events each.
- Rows: the collaboration's reconstruction; ILRECO as merged upstream and its first version; five networks tuned on real photons (stitched, one-detector, picture, peeling, peeling with time), their five parents, two trained on simulation only.
- Three sets of energy curves were measured on all 106 runs: the previous curves; curves tuned onto the collaboration's π⁰ position (defective: that reconstruction has no π⁰ peak with a glass photon below 0.25 GeV and sits at 141.4 MeV at 0.25 to 0.5 GeV, so the curve has no point there); curves tuned onto the π⁰ mass (the headline).
- Runs with extra network photons: 133539, 133548, 133559, 133592 (tuning runs).
- Checked in all 106 runs: one event list for every method, one model file per network, the frozen curve files, one database snapshot.
</details>

<details>
<summary>Sources</summary>

<p class="ref">tables: /data/halld-goes-brrr/ecal2/phase1/table-comparison-masscurve, table-fit-masscurve, table-comparison-reftarget, table-fit-reftarget, table-fit-archive-curve · figures and their plotted points (CSV): figures-masscurve · curves: curves-2026-12-24-mass, curves-2026-12-24</p>
<p class="ref">scripts: scripts/ecal2/140_table.py, 160_figures.py, 170_curve_refit.py, 173_compare_hists.py, 180_reading.py, 181 to 183 (checks), 182_core_width.py (second width estimate)</p>
<p class="ref">records: space-ecal2/phase1/reading.md, expectations.md, expectations-refit.md, expectations-mass.md, expectations-mass-addendum.md, claims-fit-runs.yaml, cold-review.md, external-review/ · decisions E2-D-22 to E2-D-30 in space-ecal2/notes/DECISIONS.md · farm jobs in space-ecal2/farm-budget.yaml</p>
</details>

## Glossary

- **Compton scattering (γp → γp):** a beam photon scatters off a proton; the scattered photon's energy follows from the beam energy and the angle, so it tests the calorimeter's energy measurement.
- **π⁰ → γγ, η → γγ:** mesons that decay into two photons; the two photons' invariant mass shows a peak at the meson mass.
- **Relative width:** the width (Gaussian σ) of a peak divided by its position, in percent. **Point:** a percentage point of it.
- **ILRECO:** the island reconstruction for the calorimeter, merged into halld_recon.
- **Energy curve:** a factor per photon energy that scales a network's energy; tuned on the 93 tuning runs.
- **Comparison runs:** 13 runs kept out of every fit, used only to judge.
- **Softer photon:** the lower-energy photon of a pair; pairs are binned by its energy.
- **Block width:** the side of one calorimeter block (about 2 cm for a crystal, 4 cm for lead glass).

</div>
