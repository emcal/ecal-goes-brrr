---
title: "Method comparison: real data"
description: The existing reconstruction, ILRECO and the networks on the same events, in simulation and on real reference processes.
tableOfContents:
  maxHeadingLevel: 3
---

:::danger[Hall D internal]
Hall D internal. Do not share outside the collaboration. Real data of the GlueX 2025-01 run period.
:::

*The program's comparison report of 10 December 2026, carried here whole, real-data part included. The simulation part alone is the page Method comparison: simulation.*

<style>
.sl-markdown-content .r-methods-compared {--bg:#f6f6f2;--panel:#fff;--fg:#1b1e24;--muted:#5a5f69;--line:#d8d9d2;--acc:#a14b12;--warn-bg:#fbe7c6;--warn-fg:#6a3d00;--code:#eeefe9}
:root[data-theme="dark"] .sl-markdown-content .r-methods-compared {--bg:#14171b;--panel:#1b1f25;--fg:#e8e8e3;--muted:#a2a7b0;--line:#323741;--acc:#f0a36b;--warn-bg:#3e2d10;--warn-fg:#f6d49a;--code:#242931}
.sl-markdown-content .r-methods-compared {display:flex;flex-direction:column;gap:14px}
.sl-markdown-content .r-methods-compared p, .sl-markdown-content .r-methods-compared li {max-width:70ch}
.sl-markdown-content .r-methods-compared p {margin:0}
.sl-markdown-content .r-methods-compared ul {margin:0;padding-left:22px;display:flex;flex-direction:column;gap:4px}
.sl-markdown-content .r-methods-compared .answer {background:var(--panel);border:1px solid var(--line);border-left:5px solid var(--acc);border-radius:8px;padding:14px 18px;display:flex;flex-direction:column;gap:9px}
.sl-markdown-content .r-methods-compared .answer p {max-width:none}
.sl-markdown-content .r-methods-compared figure {margin:4px 0;background:var(--panel);border:1px solid var(--line);border-radius:8px;padding:10px;display:flex;flex-direction:column;gap:8px}
.sl-markdown-content .r-methods-compared figure img {width:100%;height:auto;background:#fff;border-radius:4px}
.sl-markdown-content .r-methods-compared figcaption {font-size:.9rem;color:var(--muted)}
.sl-markdown-content .r-methods-compared .tw {overflow-x:auto;border:1px solid var(--line);border-radius:8px;background:var(--panel)}
.sl-markdown-content .r-methods-compared table {border-collapse:collapse;width:100%;font-size:.9rem}
.sl-markdown-content .r-methods-compared th, .sl-markdown-content .r-methods-compared td {padding:6px 9px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
.sl-markdown-content .r-methods-compared th {background:var(--code);font-weight:600}
.sl-markdown-content .r-methods-compared td.n {text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
.sl-markdown-content .r-methods-compared tr:last-child td {border-bottom:none}
.sl-markdown-content .r-methods-compared .ref {font-family:"IBM Plex Mono",ui-monospace,monospace;font-size:.8em;color:var(--muted)}
.sl-markdown-content .r-methods-compared details {background:var(--panel);border:1px solid var(--line);border-radius:8px;padding:10px 14px}
.sl-markdown-content .r-methods-compared details>summary {cursor:pointer;font-weight:600}
</style>

<div class="report r-methods-compared">

<div class="answer">
<p><strong>Photon pairs.</strong> The stitched network finds more photons of a pair once and right in every region and at every energy: over the whole detector at 1—2 GeV 67.2% of photons, against 61.5% for ILRECO and 60.3% for the existing reconstruction (simulation alone). At the crystal-glass boundary it separates two photons from about 4.5 cm on, the other two methods from about 8 cm.</p>
<p><strong>Peaks.</strong> The π⁰ → γγ peak is 4.24 MeV wide with the network, 4.62 MeV with ILRECO and 4.84 MeV with the existing reconstruction; the η → γγ peak 20.8, 22.0 and 22.8 MeV.</p>
<p><strong>Resolution on the same photons.</strong> On the photons every method found right, ILRECO and the network measure energy equally well at 1—2 GeV (pair photons 3.5% against 4.1% for the existing reconstruction); at 4—12 GeV the network is best in energy (2.6% against 2.7% and 3.0%) and position (0.21 cm against 0.22—0.23 cm). On single photons at 1—2 GeV the network's position is the coarsest (0.34 cm against 0.31—0.32 cm).</p>
<p><strong>Single photons.</strong> Above 0.75 GeV all methods find photons alike. Below 0.5 GeV the existing reconstruction misses about half of them.</p>
<p><strong>With a real background event laid on</strong>, the network copy tuned on such events keeps all of this; the copy trained on simulation alone loses part of its lead at low energy.</p>
<p><strong>Close pairs.</strong> At 1.5—2 block widths apart the networks tell 75 of 100 pairs apart in the crystals (existing reconstruction 62, ILRECO 43), 60 in the glass (51, 29) and 80 at the crystal-glass boundary (24, 34). With a real background event laid on, the copy tuned on mixed events keeps 69, 58 and 77; the copy trained on simulation alone drops to 41 and 33 in crystals and glass.</p>
<p><strong>Real data</strong> (11 runs no network trained on): the networks fit 15% more π⁰ → γγ, 17—21% more η → γγ and 30% more η → 3π⁰ signal than the existing reconstruction (ILRECO 11, 14 and 17% more), with peaks as wide as the existing reconstruction's (π⁰ 6.54 against 6.57 MeV; ILRECO 6.42). The background under the peaks rises too (π⁰ signal over background 23.1 → 19.3), so the precision of the fitted yield gains 6% on π⁰ and η → γγ and 19% on η → 3π⁰. The narrower peaks of the simulation do not carry over to data: the program's central open question.</p>
<p><strong>Not yet here:</strong> the real-data mass spectra (recount running), the other four networks.</p>
</div>

## Methods and samples

Four reconstructions read the same simulated calorimeter hits. The **existing reconstruction** is the collaboration's default (release 5.9.0 with the calorimeter fixes used for the 2025 data). It makes two per-detector lists (DECALShower, DFCALShower); analyses read the neutral list built from them (DNeutralShower: showers matched to no track, ECAL and FCAL showers at the border joined). This page shows the neutral list throughout, on both sides; the per-detector lists are one extra row in the table and in the data files. **ILRECO** is the island method of the ilreco library with tuned shower profiles. The **stitched network** gives each hit's energy to shower centres and joins crystal and glass showers within 4 cm; shown are its start copy (trained on simulation) and the copy tuned on events with a real random-trigger event laid on.

The events are the test sample of the mixed-tuning campaign: single photons, photon pairs, π⁰, η and η → 3π⁰, 42 test tasks, each kept twice: simulation alone, and with one real random-trigger event from a 2025 tuning run laid on (real background). The hits are the same for all methods (checked: every hit identical between the records). One ruler scores everything in one pass; the regions are its own: the crystal insert, the lead glass, the crystal-glass boundary (two outer crystal rings and the first glass ring), the inner edge next to the beam hole, and the whole detector.

<div class="tw"><table>
<thead><tr><th>Quantity (ruler name)</th><th>Events</th><th class="n">Existing (neutral list)</th><th class="n">ILRECO</th><th class="n">Network, start</th><th class="n">Network, tuned on mixed</th></tr></thead>
<tbody>
<tr><td>pair photons found right one-to-one, 1—2 GeV <span class="ref">found_right_1to1</span></td><td>alone</td><td class="n">60.3%</td><td class="n">61.5%</td><td class="n">66.5%</td><td class="n">67.2%</td></tr>
<tr><td></td><td>with background</td><td class="n">59.1%</td><td class="n">60.3%</td><td class="n">59.5%</td><td class="n">65.1%</td></tr>
<tr><td>the same, existing reconstruction's per-detector lists <span class="ref">ref-fixed</span></td><td>alone / with background</td><td class="n">60.7% / 60.0%</td><td class="n">-</td><td class="n">-</td><td class="n">-</td></tr>
<tr><td>π⁰ → γγ peak width <span class="ref">pi0_mass_width_GeV</span></td><td>alone</td><td class="n">4.84 MeV</td><td class="n">4.62 MeV</td><td class="n">4.24 MeV</td><td class="n">4.27 MeV</td></tr>
<tr><td>η → γγ peak width <span class="ref">eta_mass_width_GeV</span></td><td>alone</td><td class="n">22.8 MeV</td><td class="n">22.0 MeV</td><td class="n">20.8 MeV</td><td class="n">20.8 MeV</td></tr>
<tr><td>single photons σ_E/E, 1—2 GeV <span class="ref">energy_resolution</span></td><td>alone</td><td class="n">5.2%</td><td class="n">4.7%</td><td class="n">4.8%</td><td class="n">4.8%</td></tr>
<tr><td>single photons σ_x, 1—2 GeV <span class="ref">x_cm_resolution</span></td><td>alone</td><td class="n">0.37 cm</td><td class="n">0.37 cm</td><td class="n">0.40 cm</td><td class="n">0.40 cm</td></tr>
<tr><td>extra showers per shower, single photons <span class="ref">fake_showers_per_shower</span></td><td>alone</td><td class="n">0.088</td><td class="n">0.122</td><td class="n">0.097</td><td class="n">0.106</td></tr>
</tbody></table></div>

Whole detector. Statistical errors are 0.5 points on the fractions and 1—2% of the value on the widths; every number with its error is in the plotted-points file.

## Single photons

One photon per event, 0.1—12 GeV. Each column is a region, each row a quantity against the photon's energy: the share of photons with a shower (found), the energy resolution σ\_E/E and the energy bias (both robust: half the 16—84% range and the median of the relative energy error), and the position resolution σ\_x. A point needs at least 50 photons.

![Single photons, simulation alone, five regions by four quantities, four methods](../../../assets/methods-compared/CMP-1-single-pure.png)

<p class="figcap">CMP-1. Simulation alone. The existing reconstruction's energies are 2—14% low in the crystals in this simulation; ILRECO and the network were calibrated on simulation. A scale offset does not widen the relative resolution.</p>

![Single photons with a real background event, same layout](../../../assets/methods-compared/CMP-3-single-mixed.png)

<p class="figcap">CMP-3. With a real random-trigger event laid on. At 0.3 GeV the network's start copy finds 49% of glass photons, the tuned copy 66%.</p>

## Photon pairs

Two photons per event at distances from touching to 20 cm: the hard case for any method. The top row is the share of photons found right in the one-to-one assignment of showers to photons (a shower that took both photons counts for one of them). The two rows below are the resolutions over those photons only. These widths are over each method's own successful photons, and a method that splits fewer, easier pairs looks sharper there; the table below compares the methods on the same photons.

![Photon pairs, simulation alone, five regions by three quantities](../../../assets/methods-compared/CMP-2-pairs-pure.png)

<p class="figcap">CMP-2. Simulation alone.</p>

![Photon pairs with a real background event](../../../assets/methods-compared/CMP-4-pairs-mixed.png)

<p class="figcap">CMP-4. With a real random-trigger event laid on.</p>

## Resolution on the same photons

To compare widths fairly, take only the photons that every method found right (one-to-one), and measure each method on exactly those. "Found right" is each method's own share; "on its own photons" is the width over the photons it alone found right (the figures above); "on the common photons" is the fair comparison. Whole detector; width errors about 0.04 points at 1—2 GeV and 0.03 at 4—12 GeV.

<div class="tw"><table>
<thead><tr><th>Photons</th><th>Method</th><th class="n">Found right</th><th class="n">σ_E/E on its own photons</th><th class="n">σ_E/E on the common photons</th><th class="n">σ_x on the common photons</th></tr></thead>
<tbody>
<tr><td rowspan="4">pairs, 1—2 GeV, alone<br/><span class="ref">common: 5173 of 10038</span></td><td>existing (neutral list)</td><td class="n">60.3%</td><td class="n">4.58%</td><td class="n">4.15%</td><td class="n">0.290 cm</td></tr>
<tr><td>ILRECO</td><td class="n">61.5%</td><td class="n">3.99%</td><td class="n">3.53%</td><td class="n">0.288 cm</td></tr>
<tr><td>network, start</td><td class="n">66.5%</td><td class="n">4.08%</td><td class="n">3.49%</td><td class="n">0.298 cm</td></tr>
<tr><td>network, tuned on mixed</td><td class="n">67.2%</td><td class="n">4.12%</td><td class="n">3.45%</td><td class="n">0.296 cm</td></tr>
<tr><td rowspan="4">pairs, 1—2 GeV, with background<br/><span class="ref">common: 4675 of 10038</span></td><td>existing (neutral list)</td><td class="n">59.1%</td><td class="n">4.65%</td><td class="n">4.14%</td><td class="n">0.286 cm</td></tr>
<tr><td>ILRECO</td><td class="n">60.3%</td><td class="n">4.02%</td><td class="n">3.47%</td><td class="n">0.286 cm</td></tr>
<tr><td>network, start</td><td class="n">59.5%</td><td class="n">4.27%</td><td class="n">3.70%</td><td class="n">0.310 cm</td></tr>
<tr><td>network, tuned on mixed</td><td class="n">65.1%</td><td class="n">4.24%</td><td class="n">3.43%</td><td class="n">0.299 cm</td></tr>
<tr><td rowspan="4">pairs, 4—12 GeV, alone<br/><span class="ref">common: 5603 of 10156</span></td><td>existing (neutral list)</td><td class="n">67.2%</td><td class="n">3.55%</td><td class="n">3.08%</td><td class="n">0.225 cm</td></tr>
<tr><td>ILRECO</td><td class="n">71.1%</td><td class="n">2.97%</td><td class="n">2.74%</td><td class="n">0.228 cm</td></tr>
<tr><td>network, start</td><td class="n">78.3%</td><td class="n">2.92%</td><td class="n">2.56%</td><td class="n">0.207 cm</td></tr>
<tr><td>network, tuned on mixed</td><td class="n">78.3%</td><td class="n">2.93%</td><td class="n">2.58%</td><td class="n">0.205 cm</td></tr>
<tr><td rowspan="4">single photons, 1—2 GeV, alone<br/><span class="ref">common: 1718 of 2297</span></td><td>existing (neutral list)</td><td class="n">81.9%</td><td class="n">4.35%</td><td class="n">4.11%</td><td class="n">0.309 cm</td></tr>
<tr><td>ILRECO</td><td class="n">84.9%</td><td class="n">3.82%</td><td class="n">3.53%</td><td class="n">0.316 cm</td></tr>
<tr><td>network, start</td><td class="n">84.6%</td><td class="n">3.96%</td><td class="n">3.50%</td><td class="n">0.340 cm</td></tr>
<tr><td>network, tuned on mixed</td><td class="n">84.6%</td><td class="n">3.95%</td><td class="n">3.50%</td><td class="n">0.339 cm</td></tr>
</tbody></table></div>

These widths come from the one-to-one assignment (the found-right photons), so they are tighter than the "σ\_E/E" of the single-photon figures, which take every photon with a shower. In this simulation the existing reconstruction's energies are about 3.4% low at 1—2 GeV; the others are within 0.8%.

## Two-photon separation

The share of pairs where each photon is found right, against the distance of the two photons on the calorimeter face. The distance where the curve passes 50% is the method's two-photon resolution.

![Separation curves, simulation alone, four regions](../../../assets/methods-compared/CMP-5-separation-pure.png)

<p class="figcap">CMP-5. Simulation alone.</p>

![Separation curves with a real background event](../../../assets/methods-compared/CMP-6-separation-mixed.png)

<p class="figcap">CMP-6. With a real random-trigger event laid on.</p>

### Close pairs per method

The figures below take the same 28 027 simulated photon pairs of the test files (each photon 0.3—8 GeV, the two up to 20 cm apart) and measure the distance in block widths: 2.09 cm in the crystals, 4.01 cm in the lead glass and at the boundary, so that one block apart means the same in both detectors. For each pair one of four things happens: the method *resolves* it (two showers, each near its photon with the energy within 30%); it *merges* both photons into one shower; it makes a *third shower* near a photon; or a photon is *otherwise lost* (no shower near it, or its energy off by more than 30%).

![Four outcomes of a pair against the distance, three regions, four methods](../../../assets/methods-compared/CMP-7-outcomes-pure.png)

<p class="figcap">CMP-7. Simulation alone. Rows: share of pairs resolved, merged, with a third shower, otherwise lost; the four rows add to 100% at each distance. Columns: both photons in the crystals, in the lead glass, at the crystal-glass boundary. A point needs 50 pairs. Reading: at the boundary the existing reconstruction and ILRECO merge most pairs closer than 2 block widths; the networks resolve them. Far apart in the glass, a fifth of the pairs stay unresolved for every method because a photon has no shower within the match radius; this is common to all four and is not yet broken down further.</p>

### Separation at 1-3 block widths

The same numbers as bars in the three distance bands where the methods differ most, with the value on each bar.

![Bars: pairs told apart at 1-1.5, 1.5-2 and 2-3 block widths, per method and region](../../../assets/methods-compared/CMP-8-told-apart-pure.png)

<p class="figcap">CMP-8. Simulation alone. Out of 100 pairs, how many are resolved; three bars per method (1—1.5, 1.5—2 and 2—3 block widths apart); the pair counts of the three bands are in each panel's title. Errors are binomial.</p>

### Resolution in close pairs

A photon with a partner nearby shares blocks with it: part of its energy sits in the partner's shower and the other way round. This figure takes the resolved pairs only and shows the energy resolution (half the 16—84% range of reconstructed over true energy) and the position resolution along the line joining the two photons, against the distance. The far points are the photon practically alone.

![Energy and position resolution of a resolved photon against the distance to its partner](../../../assets/methods-compared/CMP-9-widths-pure.png)

<p class="figcap">CMP-9. Simulation alone, resolved pairs only, both photons of each pair. Each method is measured over the pairs it resolved itself: close up the networks keep more of the hard pairs, so their widths there are over a harder set (the common-photon table above compares on the same photons).</p>

### Energy sharing and position pull

Two things can go wrong in a resolved pair. The energy can be shared wrongly: the share of the weaker photon, reconstructed minus true, is shown as its median (a bias) and its width (top two rows, in percentage points of the pair's energy). And a photon's position can be pulled toward its partner or pushed away from it: the bottom row shows the median position error along the line joining the two (negative: toward the partner).

![Energy-share bias and width, and the position pull along the pair line, against the distance](../../../assets/methods-compared/CMP-10-sharing-pure.png)

<p class="figcap">CMP-10. Simulation alone, resolved pairs. The share bias stays within 1 percentage point for every method. In the glass, close to one block width apart, the existing reconstruction and ILRECO place each photon 0.35—0.6 cm too far from its partner; the networks show no pull there.</p>

### Pairs of unequal energy

In a π⁰ decay the two photons often have very different energies, and the weak one is the hard one to see beside the strong one. The resolved share is split by the ratio of the two photon energies (weaker over stronger).

![Resolved share against distance in three ranges of the energy ratio](../../../assets/methods-compared/CMP-11-asymmetry-pure.png)

<p class="figcap">CMP-11. Simulation alone. Rows: energy ratio 0.5—1 (similar energies), 0.2—0.5, below 0.2 (one photon at most a fifth of the other). The networks' lead grows for the unequal pairs in the glass; ILRECO loses most there.</p>

### Close pairs with real background

The same 28 027 pairs, each with the hits of one real random-trigger event added (the pile-up an analysis meets). The copy of the network trained on simulation alone loses much of its lead here: it splits off extra showers and takes energy from the weaker photon. The copy tuned on mixed events keeps nearly all of it.

![Pair outcomes with background](../../../assets/methods-compared/CMP-12-outcomes-mixed.png)

<p class="figcap">CMP-12. With a real random-trigger event laid on; read as CMP-7.</p>

![Pairs told apart with background](../../../assets/methods-compared/CMP-13-told-apart-mixed.png)

<p class="figcap">CMP-13. With background; read as CMP-8.</p>

![Resolution of a resolved photon with background](../../../assets/methods-compared/CMP-14-widths-mixed.png)

<p class="figcap">CMP-14. With background; read as CMP-9.</p>

![Energy sharing and pull with background](../../../assets/methods-compared/CMP-15-sharing-mixed.png)

<p class="figcap">CMP-15. With background; read as CMP-10.</p>

![Equal and unequal energies with background](../../../assets/methods-compared/CMP-16-asymmetry-mixed.png)

<p class="figcap">CMP-16. With background; read as CMP-11.</p>

## Real data: reference processes

### Learned, hand-made and fitted steps per method

Every real-data number on this page comes from a chain of steps. This table says, per method, which step is learned from simulation, which is a hand-written rule, and which was fitted on real data, so a gain can be traced to the step that made it.

<div class="tw"><table><thead><tr><th>step</th><th>existing reconstruction</th><th>ILRECO</th><th>stitched network (stored, start, tuned)</th></tr></thead><tbody>
<tr><td>hit energies</td><td colspan="3">the collaboration's per-block gains from its calibration database, the same hits for every method (input, shared; the 2.06% block-to-block scale scatter of lives here)</td></tr>
<tr><td>hit time selection</td><td>hand rule: in-time window (veto-intime)</td><td>hand rule: in-time window (veto-intime)</td><td>hand rule: bunch time rule</td></tr>
<tr><td>splitting hits into showers</td><td>hand rules: island clustering</td><td>hand rules: profile-fit island algorithm, stitching of crystals and glass</td><td>learned: attention network shares (trained on simulation)</td></tr>
<tr><td>assembling showers</td><td>hand rules</td><td>hand rules</td><td>hand rules: cohere + out, and the crystal-glass join (xjoin, 4 cm): switched off, the network's signal moves by −0.1 to −0.2%; added to the existing reconstruction, +5.7% π⁰</td></tr>
<tr><td>energy and position of a shower</td><td>hand rule (collaboration's)</td><td>hand rule (profile fit)</td><td>learned shower sums, calibrated on simulation per copy</td></tr>
<tr><td>energy curve on real data</td><td>none</td><td>fitted on data: one curve per detector, run 132404, to the existing reconstruction's π⁰ position</td><td>fitted on data: the same, per copy (stopped at the 30-iteration cap)</td></tr>
<tr><td>charged-track veto</td><td colspan="3">hand rule, the same for all</td></tr>
</tbody></table></div>

The network's own row is the one with the fewest hand rules: its learned steps are the shares and the shower sums. The choice of which network copies become parents of the next phase is provisional until its decision record and a cold review exist.

<div class="answer"><p><strong>The signal gain is the network's, not its hand-written join.</strong> The network's shower assembly ends with a hand rule that joins a crystal shower and a glass shower closer than 4 cm. Measured on the same 11 runs with that join switched off, the network keeps its signal (−0.1 to −0.2% in every reaction). The existing reconstruction with the same join added gains 5.7% on π⁰ → γγ: its split cross-detector showers are real and the join recovers part of them. Against the existing reconstruction with the join, the network's own gain is π⁰ → γγ +8.6 ± 0.2%, η → γγ +10.3 ± 0.7%, ω → π⁰γ +3.8 ± 1.2%, η → 3π⁰ +17.7 ± 2.5% (± from the run-to-run spread). The join changes widths by at most 0.04 MeV. Against ILRECO the network's own gain is +3.5% π⁰, +3.1% η and −5.2% ω.</p><p><strong>Width on the same photon pairs.</strong> In 883 691 of 883 940 events that all three methods select in the π⁰ window, they use the same two photons. On those pairs the π⁰ width is 6.54 ± 0.01 MeV for the existing reconstruction, 6.38 for ILRECO and 6.37 for the network: the network is 2.6% narrower than the existing reconstruction (4.2% in the exclusive selection) and equal to ILRECO. In simulation it was 8% narrower than ILRECO (4.24 against 4.62 MeV). η → γγ on 125 423 same pairs: 21.51 / 20.94 / 20.81 MeV. The pairs only the network adds are wider (7.42 MeV) and bring its total back to 6.56 MeV.</p></div>

<div class="answer"><p><strong>The open question.</strong> In simulation the network's π⁰ → γγ peak is 12% narrower than the existing reconstruction's (4.24 against 4.84 MeV). On real data it is not: 6.54 against 6.57 MeV. A better measured photon should give a narrower peak on data too, so something that sets the peak width on data is missing from the simulation, or the network's gain in simulation rests on something data do not have. Finding which is the program's central question; it is not answered here.</p></div>

The same methods on 11 production runs of 2025—01 that no network saw in training, not even as background (132195 to 132464; two late runs, 133583 and 133597, are shown apart). Events with one proton track and photon candidates in the forward calorimeters; the peaks of π⁰ → γγ, η → γγ, ω → π⁰γ and η → 3π⁰ are fitted run by run. Each method has its own energy calibration from one development run (132404), which places its π⁰ peak at the same mass, so peak positions do not tell methods apart; widths and signal counts do.

**Simulation against data: unlike samples.** The simulated widths quoted on this page (π⁰ 4.24 / 4.62 / 4.84 MeV) come from single-π⁰ and single-η simulated samples without the data's selection; the real-data widths come from events with one proton, the charged-track veto of the existing reconstruction's list, in-time photons and every reaction that makes the photons. The simulation-to-data comparison of widths is therefore indicative only; simulation passed through the same selection is owed (Phase 12).

![Mass spectra per method and reaction on real data](../../../assets/methods-compared/CMP-38-data-spectra.png)

<p class="figcap">CMP-38. Real data, 11 tuning runs summed, events with one proton, all photon combinations (unweighted, as the fits). Rows: π⁰ → γγ, η → γγ, ω → π⁰γ, η → 3π⁰; columns: the existing reconstruction (its recount with the masses kept, yields checked equal to the stored count in 11 of 13 runs, the other two differ only in one accidental η → 3π⁰ fit), ILRECO, the stitched network's start copy and its copy tuned on mixed events. Numbers: the run-averaged fitted width, the summed signal and signal over background of each panel. The network columns include its crystal-glass join, which changes their signal by 0.1—0.2%.</p>

![Peak widths per method on real data](../../../assets/methods-compared/CMP-17-data-widths.png)

<p class="figcap">CMP-17. Real data. Bars: fitted peak width (Gaussian sigma, MeV) averaged over the 11 runs; error: run-to-run spread / √11. Selection "one proton" (all photon combinations of events with one proton). In the exclusive selection (energy and momentum balanced) the π⁰ widths are 5.43 MeV for the existing reconstruction, 5.34 for ILRECO and 5.41 for the tuned network: the same ordering.</p>

On data the network's π⁰ and η peaks are as wide as the existing reconstruction's, while in simulation they were 12% narrower (4.24 against 4.84 MeV). What sets the width on data is not in the simulation (block-to-block calibration, beam spot, the real detector); which of these dominates is not yet measured. Where the network wins on data is in signal found:

![Fitted signal per method relative to the existing reconstruction](../../../assets/methods-compared/CMP-18-data-yields.png)

<p class="figcap">CMP-18. Real data, the same 11 runs. Bars: fitted signal summed over the runs, in % of the existing reconstruction's; S/B: signal over background within two sigma, averaged over runs.</p>

More signal alone does not rank the methods: the networks' π⁰ → γγ signal is 15% higher, but the background under the peak rises by 37% (signal over background 23.1 → 19.3; η → γγ 2.57 → 2.27). Two measures that weigh both: S/√B, and the precision of the fitted yield, S / δS, with δS the fit's own error (it includes the background). The higher S / δS, the smaller the statistical error of a measurement from that peak.

<div class="tw"><table><thead><tr><th>process</th><th>method</th><th>signal S</th><th>background B (±2σ)</th><th>S/B</th><th>S/√B</th><th>S / δS</th></tr></thead><tbody>
<tr><td>π⁰ → γγ</td><td>existing reconstruction</td><td class="n">836,278</td><td class="n">36,270</td><td class="n">23.1</td><td class="n">4,391</td><td class="n"><strong>835</strong></td></tr>
<tr><td></td><td>ILRECO</td><td class="n">928,506</td><td class="n">44,461</td><td class="n">20.9</td><td class="n">4,404</td><td class="n"><strong>876</strong></td></tr>
<tr><td></td><td>network, tuned on mixed events</td><td class="n">960,775</td><td class="n">49,738</td><td class="n">19.3</td><td class="n">4,308</td><td class="n"><strong>883</strong></td></tr>
<tr><td>η → γγ</td><td>existing reconstruction</td><td class="n">60,908</td><td class="n">23,658</td><td class="n">2.57</td><td class="n">396</td><td class="n"><strong>130</strong></td></tr>
<tr><td></td><td>ILRECO</td><td class="n">69,157</td><td class="n">26,331</td><td class="n">2.63</td><td class="n">426</td><td class="n"><strong>141</strong></td></tr>
<tr><td></td><td>network, tuned on mixed events</td><td class="n">71,242</td><td class="n">31,415</td><td class="n">2.27</td><td class="n">402</td><td class="n"><strong>137</strong></td></tr>
<tr><td>ω → π⁰γ</td><td>existing reconstruction</td><td class="n">77,772</td><td class="n">24,735</td><td class="n">3.14</td><td class="n">495</td><td class="n"><strong>115</strong></td></tr>
<tr><td></td><td>ILRECO</td><td class="n">91,737</td><td class="n">28,405</td><td class="n">3.23</td><td class="n">544</td><td class="n"><strong>129</strong></td></tr>
<tr><td></td><td>network, tuned on mixed events</td><td class="n">87,008</td><td class="n">28,923</td><td class="n">3.01</td><td class="n">512</td><td class="n"><strong>123</strong></td></tr>
<tr><td>η → 3π⁰</td><td>existing reconstruction</td><td class="n">10,315</td><td class="n">1,858</td><td class="n">5.55</td><td class="n">239</td><td class="n"><strong>77</strong></td></tr>
<tr><td></td><td>ILRECO</td><td class="n">11,212</td><td class="n">1,541</td><td class="n">7.28</td><td class="n">286</td><td class="n"><strong>85</strong></td></tr>
<tr><td></td><td>network, tuned on mixed events</td><td class="n">12,455</td><td class="n">1,451</td><td class="n">8.58</td><td class="n">327</td><td class="n"><strong>92</strong></td></tr>
</tbody></table></div>

CMP-T1. Real data, 11 early tuning runs summed, selection "one proton". Reading: by S / δS the network is 6% better than the existing reconstruction on π⁰ → γγ and η → γγ, 7% on ω → π⁰γ and 19% on η → 3π⁰; ILRECO is equal to it on π⁰ and better on η → γγ and ω → π⁰γ. By S/√B the network equals the existing reconstruction on π⁰ and η → γγ and leads only on η → 3π⁰. The start and the other network copies are within 1% of the tuned copy. The extra background does not come from extra showers: the networks have 8% fewer photons per one-proton event than the existing reconstruction (2.20 against 2.39), and between the tuned and the start copy (+1% photons) the background under the π⁰ peak does not change (49 738 against 49 796). Where the extra pairs under the peak come from is not yet looked at.

### Shared photon pairs and extra background

The decisive comparison takes only events where every method found the same two photons, so the difference is in how each method measures them. A second figure locates the extra background under the network's π⁰ peak by the distance between the two photons.

![pi0 width and position on the same photon pairs per region](../../../assets/methods-compared/EXP-12-A2-pi0-region.png)

<p class="figcap">EXP-12. Real data, 11 runs, one proton. Top: π⁰ width per region of the pair for the same 883 691 pairs (existing reconstruction, ILRECO, network) and for the pairs only the network has. Bottom: peak position. The network equals ILRECO in every region and is 1-4% narrower than the existing reconstruction; its extra pairs are wider, most of all at the outer edge.</p>

![pi0 background by pair separation](../../../assets/methods-compared/EXP-16-A4-pi0-sep.png)

<p class="figcap">EXP-16. Real data, same runs. Top: fitted background within ±2σ of the π⁰ peak against the distance between the two photons; bottom: signal over background. No π⁰ pair here is closer than 3 block widths, so the close-pair separation that the network wins in simulation does not enter this sample. The network's extra background (13 800 over the existing reconstruction) sits in widely separated pairs (8 300 at 15 block widths and more). Traced pair by pair it is mostly soft photons the existing reconstruction does not have (median 0.12 GeV, median 3.5 ns from the event time) and split showers; a Crystal Ball refit does not absorb it, so it is real background and not signal tails.</p>

### π⁰ peak by energy, region and run

The inclusive widths hide where each method gains or loses. These figures split the π⁰ peak by the energy of the lower-energy photon and by where the two photons land, follow it run by run, and count photons per event. Each method has its own energy curve, fitted to put its π⁰ at the existing reconstruction's position energy bin by energy bin, so a shift common to all methods is the existing reconstruction's own scale.

![pi0 position and width against photon energy per region](../../../assets/methods-compared/CMP-20-pi0-vs-energy-low.png)

<p class="figcap">CMP-20. Real data, 11 runs, one proton. Top: π⁰ peak position over the nominal mass, minus 1; bottom: width, against the energy of the lower-energy photon, per region. Every method climbs from −4% (glass, soft photons) to +2.4—2.6% (crystals, 4—6 GeV): a shared energy scale, not a network effect. In the crystals the network is 0.2—0.35% higher and 1—4% narrower above 1 GeV (3.64 against 3.79 MeV at 4—6 GeV); in the glass it is 2—4% narrower; at the crystal-glass boundary above 1.5 GeV it is 2—4% wider.</p>

![pi0 position and width per run](../../../assets/methods-compared/CMP-25-pi0-per-run.png)

<p class="figcap">CMP-25. Real data, per run (11 early runs, 2 late runs apart). All methods move together from run to run (the existing reconstruction +0.7 to +1.6% above the nominal mass, run-to-run spread 0.26%); the networks sit a steady 0.27—0.30% higher (±0.01%), ILRECO 0.07% higher and 0.15 MeV narrower.</p>

![photons per one-proton event per method](../../../assets/methods-compared/CMP-27-photons-per-event.png)

<p class="figcap">CMP-27. Real data, one-proton events. The networks see fewer photons per event (2.20 against 2.39), mostly fewer soft ones (below 0.5 GeV: 0.29 against 0.41 per event); 43% of their events have exactly two photons against 38%, so 17% more events enter the exactly-two-photon π⁰ selection.</p>

### Mixed-event tuning on real data

The question fixed before the data were read (2026-12-09 19:24 UTC): does the copy tuned on events with a real background laid on give narrower peaks and fewer extra photons on data than its start copy? Each run is read as tuned copy minus start copy, so run-to-run changes cancel.

![Tuned copies against the start copy run by run](../../../assets/methods-compared/CMP-19-data-item4.png)

<p class="figcap">CMP-19. Real data, per run. Red: the copy tuned on mixed events; green: the control copy tuned the same way on simulation without background. Bands: mean of the 11 early runs ± its error. The widths do not change (within 0.003 MeV for π⁰). The tuned copy finds 0.2% more π⁰ signal and 0.021 more photons per one-proton event (2.18 to 2.20, +1%). The expectation said fewer photons; it also said more would not surprise, since the network keeps real background showers (it was not taught to drop them). The η signal is 1.8 ± 0.3% lower with a better signal over background (+0.11 ± 0.02).</p>

## Limits and next steps

- The simulation part rests on the simulation's detector response; the real-data part shows the width gain does not carry over to data, and why is not yet measured.
- With background, the extra-shower count includes the real photons of the laid-on event (no truth for them), so it is no fake rate there; the background accounting is on the retraining page.
- Only the stitched network so far; the one-detector parent, the picture network and the two peeling networks enter when each is tuned on mixed events.
- The network rows come from the offline route of the studies; the halld\_recon plugin gives the same showers (checked shower for shower).

</div>
