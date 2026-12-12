---
title: Extra π⁰ and η decays
description: "Real data: why the networks find more π⁰ and η decays than the existing reconstruction, where on the calorimeter, and whether they are real."
tableOfContents:
  maxHeadingLevel: 3
---

:::danger[Hall D internal]
Hall D internal. Do not share outside the collaboration. Real data of the GlueX 2025-01 run period.
:::

*The program's report of 10 December 2026, carried here as it stood.*

<style>
.sl-markdown-content .r-extra-mesons {
  --bg: #f6f7f9; --surface: #ffffff; --fg: #1b2028; --muted: #5a6372; --line: #d9dde4;
  --net: #c0392b; --ref: #5b5f66; --ilreco: #1f77b4; --banner-bg: #fbe9e7; --banner-fg: #8a1f14;
  --plate: #ffffff; --code-bg: #eef1f5;
  --font-display: "Space Grotesk", "Segoe UI", system-ui, sans-serif;
  --font-body: "IBM Plex Sans", "Segoe UI", system-ui, sans-serif;
  --font-mono: "IBM Plex Mono", ui-monospace, "SFMono-Regular", Menlo, monospace}
:root[data-theme="dark"] .sl-markdown-content .r-extra-mesons {
  --bg: #13161b; --surface: #1b1f26; --fg: #e6e9ee; --muted: #a2abb8; --line: #2e343e;
  --net: #e8705f; --ref: #aab0b9; --ilreco: #62a8df; --banner-bg: #3a1b17; --banner-fg: #ffb4a8;
  --plate: #ffffff; --code-bg: #232831}
.sl-markdown-content .r-extra-mesons .sub {color: var(--muted); margin: 0 0 1.6rem;}
.sl-markdown-content .r-extra-mesons p, .sl-markdown-content .r-extra-mesons li {max-width: 68ch;}
.sl-markdown-content .r-extra-mesons .answer {background: var(--surface); border: 1px solid var(--line); border-left: 4px solid var(--net); border-radius: 6px;
  padding: 1.1rem 1.3rem; display: grid; gap: 0.6rem;}
.sl-markdown-content .r-extra-mesons .answer p {margin: 0;}
.sl-markdown-content .r-extra-mesons .answer .open {color: var(--muted); font-size: 0.95rem;}
.sl-markdown-content .r-extra-mesons .legend {display: flex; flex-wrap: wrap; gap: 0.5rem 1.2rem; font-size: 0.92rem; margin: 0.6rem 0 0;}
.sl-markdown-content .r-extra-mesons .legend span {display: inline-flex; align-items: center; gap: 0.4rem;}
.sl-markdown-content .r-extra-mesons .sw {width: 12px; height: 12px; border-radius: 2px; display: inline-block;}
.sl-markdown-content .r-extra-mesons figure {margin: 1.2rem 0 1.4rem;}
.sl-markdown-content .r-extra-mesons figure img {display: block; background: var(--plate); border-radius: 4px; border: 1px solid var(--line); max-width: 100%; height: auto; margin: 0 auto;}
.sl-markdown-content .r-extra-mesons figure img.mid {max-width: 640px; width: 100%;}
.sl-markdown-content .r-extra-mesons figcaption {font-size: 0.9rem; color: var(--muted); margin-top: 0.5rem; max-width: 68ch;}
.sl-markdown-content .r-extra-mesons figcaption b {color: var(--fg); font-weight: 600;}
.sl-markdown-content .r-extra-mesons .reading {font-weight: 500;}
.sl-markdown-content .r-extra-mesons .tbl {overflow-x: auto; margin: 1rem 0 1.2rem;}
.sl-markdown-content .r-extra-mesons table {border-collapse: collapse; font-size: 0.92rem; min-width: 100%;}
.sl-markdown-content .r-extra-mesons th, .sl-markdown-content .r-extra-mesons td {padding: 0.45rem 0.6rem; border-bottom: 1px solid var(--line); text-align: right; white-space: nowrap;}
.sl-markdown-content .r-extra-mesons th:first-child, .sl-markdown-content .r-extra-mesons td:first-child {text-align: left; white-space: normal;}
.sl-markdown-content .r-extra-mesons th {font-weight: 600; color: var(--muted); font-size: 0.85rem;}
.sl-markdown-content .r-extra-mesons td {font-variant-numeric: tabular-nums;}
.sl-markdown-content .r-extra-mesons td.up {color: var(--net); font-weight: 600;}
.sl-markdown-content .r-extra-mesons .tid {font-family: var(--font-mono); font-size: 0.78rem; color: var(--muted);}
.sl-markdown-content .r-extra-mesons code, .sl-markdown-content .r-extra-mesons .ref {font-family: var(--font-mono); font-size: 0.82em; background: var(--code-bg); padding: 0.05em 0.35em; border-radius: 3px; overflow-wrap: anywhere;}
.sl-markdown-content .r-extra-mesons details {background: var(--surface); border: 1px solid var(--line); border-radius: 6px; padding: 0.7rem 1rem; margin: 0.8rem 0;}
.sl-markdown-content .r-extra-mesons details summary {cursor: pointer; font-weight: 600; font-family: var(--font-display);}
.sl-markdown-content .r-extra-mesons details[open] summary {margin-bottom: 0.6rem;}
.sl-markdown-content .r-extra-mesons ol.steps {padding-left: 1.3rem; display: grid; gap: 0.4rem;}
.sl-markdown-content .r-extra-mesons dl.gloss {display: grid; grid-template-columns: max-content 1fr; gap: 0.4rem 1rem;}
.sl-markdown-content .r-extra-mesons dl.gloss dt {font-weight: 600;}
.sl-markdown-content .r-extra-mesons dl.gloss dd {margin: 0; min-width: 0;}
@media (max-width: 560px) {
.sl-markdown-content .r-extra-mesons dl.gloss {grid-template-columns: 1fr;}
.sl-markdown-content .r-extra-mesons dl.gloss dd {margin-bottom: 0.5rem;}
}
.sl-markdown-content .r-extra-mesons .diagram {background: var(--surface); border: 1px solid var(--line); border-radius: 6px; padding: 0.8rem; overflow-x: auto;}
.sl-markdown-content .r-extra-mesons .diagram svg {display: block; width: 100%; min-width: 560px; height: auto; color: var(--fg);}
.sl-markdown-content .r-extra-mesons summary:focus-visible {outline: 2px solid var(--ilreco); outline-offset: 2px;}
</style>

<div class="report r-extra-mesons">

<p class="sub">Real data of the GlueX forward calorimeter, 11 tuning runs of January 2025. Three shower finders on the same events.</p>

<div class="answer">
<p><b>What was asked.</b> On real data the attention network finds about 15% more π⁰ → γγ than the existing reconstruction. Which events are these, and what showers do they hold?</p>
<p><b>What was found.</b> Most of the extra events are events where the existing reconstruction splits one photon's shower into the photon and a small satellite shower. The event then shows one photon too many and fails the selection. Of the π⁰ found only by the network, 89% are this case (146 145 of 163 527). The satellite carries a median 0.36 GeV and sits 2.5 cm from the photon; half of these satellites are in the other detector, at the boundary between crystals and lead glass.</p>
<p><b>How much is the network itself.</b> Joining such crystal and glass pieces by a simple 4 cm rule gives the existing reconstruction 5.7 of the network's 14.8 percentage points of π⁰. The network keeps +8.6 ± 0.2% π⁰ over that joined reconstruction, and +3.5% over ILRECO. On the same photon pairs its π⁰ peak is 2.6% narrower than the existing reconstruction's, and as narrow as ILRECO's.</p>
<p class="open"><b>Not yet known.</b> The network's background under the π⁰ peak is 37% higher. It comes with the added events: soft, very unequal, widely separated photon pairs, partly photons the network makes where the existing reconstruction has no shower at all. What those photons are is not tested. No simulation truth was used here.</p>
</div>

<div aria-label="Colours used for the three methods in every figure" class="legend">
<span><i class="sw" style="background:var(--ref)"></i>existing reconstruction (the collaboration's)</span>
<span><i class="sw" style="background:var(--ilreco)"></i>ILRECO (a hand-written island method)</span>
<span><i class="sw" style="background:var(--net)"></i>attention network (trained on simulation)</span>
</div>

## The idea

A photon that enters the calorimeter makes a shower: its energy spreads over a few neighbouring blocks. Reconstruction groups the struck blocks into showers, ideally one shower per photon, and measures each shower's energy and position. The inner part of the calorimeter is made of lead tungstate crystals (2.09 cm blocks), the outer part of lead glass (4.01 cm blocks). The existing reconstruction clusters the two parts separately.

A decay like π⁰ → γγ is selected by counting photons exactly: an event with one proton and exactly two photons, whose pair mass lies near the π⁰ mass. If a reconstruction splits one photon into two showers, the event has three photons and is not counted, although the decay is there. The question of this page is how often that happens, where, and how much of the network's gain it explains.

<figure class="diagram">
<svg aria-label="One π⁰ event: the existing reconstruction splits a photon near the crystal-glass boundary into two showers, giving three photons and a rejected event; the network gives two photons and the event is kept." role="img" viewbox="0 0 760 300">
<defs><marker id="ar" markerheight="7" markerwidth="7" orient="auto-start-reverse" refx="9" refy="5" viewbox="0 0 10 10"><path d="M0,0 L10,5 L0,10 z" fill="currentColor"></path></marker></defs>
<!-- calorimeter face -->
<text fill="currentColor" font-size="13" font-weight="600" text-anchor="middle" x="150" y="22">the same event on the calorimeter face</text>
<rect fill="none" height="200" stroke="currentColor" stroke-opacity="0.5" width="240" x="30" y="40"></rect>
<rect fill="currentColor" fill-opacity="0.06" height="200" stroke="none" width="130" x="30" y="40"></rect>
<line stroke="currentColor" stroke-dasharray="4 3" x1="160" x2="160" y1="40" y2="240"></line>
<text fill="currentColor" font-size="12" text-anchor="middle" x="95" y="258">crystals</text>
<text fill="currentColor" font-size="12" text-anchor="middle" x="215" y="258">lead glass</text>
<text fill="currentColor" fill-opacity="0.75" font-size="11" text-anchor="middle" x="160" y="276">boundary</text>
<circle cx="80" cy="95" fill-opacity="0.35" r="16" stroke="currentColor" style="fill:var(--ref)"></circle>
<text fill="currentColor" font-size="12" text-anchor="middle" x="80" y="99">γ1</text>
<circle cx="148" cy="170" fill-opacity="0.35" r="18" stroke="currentColor" style="fill:var(--ref)"></circle>
<text fill="currentColor" font-size="12" text-anchor="middle" x="148" y="174">γ2</text>
<circle cx="176" cy="176" fill-opacity="0.75" r="7" stroke="currentColor" style="fill:var(--net)"></circle>
<text fill="currentColor" font-size="11" x="200" y="205">satellite piece</text>
<!-- existing path -->
<line marker-end="url(#ar)" stroke="currentColor" x1="280" x2="380" y1="110" y2="85"></line>
<text fill="currentColor" font-size="11" text-anchor="middle" x="330" y="84">existing</text>
<rect fill="none" height="62" rx="4" stroke-width="1.5" style="stroke:var(--ref)" width="165" x="385" y="55"></rect>
<text fill="currentColor" font-size="12" text-anchor="middle" x="467" y="78">3 showers:</text>
<text fill="currentColor" font-size="12" text-anchor="middle" x="467" y="96">γ1, γ2 and the satellite</text>
<line marker-end="url(#ar)" stroke="currentColor" x1="550" x2="595" y1="86" y2="86"></line>
<text fill="currentColor" font-size="12" x="600" y="80">needs exactly 2:</text>
<text font-size="12" font-weight="600" style="fill:var(--net)" x="600" y="97">event not counted</text>
<!-- network path -->
<line marker-end="url(#ar)" stroke="currentColor" x1="280" x2="380" y1="175" y2="200"></line>
<text fill="currentColor" font-size="11" text-anchor="middle" x="330" y="208">network</text>
<rect fill="none" height="62" rx="4" stroke-width="1.5" style="stroke:var(--net)" width="165" x="385" y="170"></rect>
<text fill="currentColor" font-size="12" text-anchor="middle" x="467" y="193">2 showers:</text>
<text fill="currentColor" font-size="12" text-anchor="middle" x="467" y="211">γ1, and γ2 with its piece</text>
<line marker-end="url(#ar)" stroke="currentColor" x1="550" x2="595" y1="201" y2="201"></line>
<text fill="currentColor" font-size="12" x="600" y="195">pair mass near 135 MeV:</text>
<text fill="currentColor" font-size="12" font-weight="600" x="600" y="212">π⁰ counted</text>
</svg>
<figcaption>The mechanism this page measures, drawn by hand. The satellite in the drawing is in the lead glass beside a crystal photon; on data this cross-detector case is half of all satellites, the other half lie in the same detector as the photon.</figcaption>
</figure>

## Count of extra decays

Each method selects its own candidates. Comparing them event by event splits the candidates into three sets: events both methods select, events only the network selects, and events only the existing reconstruction selects. If the network's extra events were noise, the set only it selects would show no peak at the π⁰ mass. The figure shows the mass of the two photons in each set, with a fit of a peak on a smooth background; the box gives the fitted number of decays (signal), the peak width and position, and the background under the peak.

![Three π⁰ mass spectra: both methods, only the network, only the existing reconstruction, each with its fit.](../../../assets/extra-mesons/EXP-1.png)

<p class="figcap"><b>EXP-1.</b> Two-photon mass, one-proton events, 11 runs. Top: events both methods select (the network's masses). Middle: events only the network selects. Bottom: events only the existing reconstruction selects. Points with statistical errors, solid line the fit, dashed line its background. Fit: Gaussian peak on a second-order polynomial, 70—200 MeV.</p>

The events only the network selects hold a real π⁰ peak: 163 527 ± 495 decays, 7.42 MeV wide, against 35 151 ± 219 in the events only the existing reconstruction selects.

The same holds in every channel the program counts. The table gives each method's total, summed over the 11 runs, and the mean of the 11 per-run ratios with its run-to-run error.

<div class="tbl"><table>
<thead><tr><th>reaction (one proton)</th><th>existing → network</th><th>change</th><th>significance</th></tr></thead>
<tbody>
<tr><td>π⁰ → γγ</td><td>836 278 → 960 775</td><td class="up">+14.8 ± 0.2%</td><td>74σ</td></tr>
<tr><td>η → γγ</td><td>60 908 → 71 242</td><td class="up">+16.6 ± 0.9%</td><td>19σ</td></tr>
<tr><td>ω → π⁰γ</td><td>77 772 → 87 008</td><td class="up">+10.8 ± 1.8%</td><td>6σ</td></tr>
<tr><td>η → 3π⁰</td><td>10 315 → 13 423</td><td class="up">+28.7 ± 2.7%</td><td>11σ</td></tr>
</tbody>
</table></div>

## Decays missed by the existing reconstruction

The first clue is the number of photons each method sees in the same event. The grid counts one-proton events by the photons of the existing reconstruction (across) and of the network (up). Events on the diagonal agree; the cell at "3 across, 2 up" holds the events the network sees as a two-photon event and the existing reconstruction as a three-photon event.

![Grid of one-proton events by photon number: network against existing reconstruction.](../../../assets/extra-mesons/EXP-10.png)

<p class="figcap"><b>EXP-10.</b> One-proton events of the 11 runs, counted by photon number of each method (no mass selection). Darker cells hold more events.</p>

250 847 events have 3 photons in the existing reconstruction and 2 in the network; 50 855 go the other way.

To learn why, each photon of the network is matched on the calorimeter face to the existing reconstruction's photons in the same event (within 4.2 cm in the crystals, 8 cm in the glass). The first rule that holds names the reason: the other method merged two photons into one, split off an extra shower beside a photon, has an extra shower elsewhere, lost a photon, or has the same photons but a different mass. The bars give the fitted π⁰ signal of each reason as a share of the class.

![Bar charts: reasons why one method lacks a candidate, per channel.](../../../assets/extra-mesons/EXP-5.png)

<p class="figcap"><b>EXP-5.</b> Candidates only one method selects, split by what the method that lacks the candidate did with the same photons. Red: the network has the candidate. Grey hatched: the existing reconstruction has it. Reasons with fewer than 1000 candidates or no fitted peak are left out, so bars need not add to 100%.</p>

89% of the network-only π⁰ signal is the split case. In the other direction, 76% of the existing-only signal is events where the network has an extra soft shower far from the photons (median 0.12 GeV, 94% in the lead glass): this costs the network 26 722 π⁰.

## The satellite shower

A satellite could be part of the photon's own shower that was cut off, or a real extra particle. Two measurements tell them apart: where and how big the satellite is, and what happens to the existing reconstruction's own mass when the satellite is added back to its photon.

![Satellite detector pairs, energy and distance from the photon.](../../../assets/extra-mesons/EXP-11.png)

<p class="figcap"><b>EXP-11.</b> The split case for π⁰ and η. Top: which detector holds the photon and which holds the satellite, as shares of the fitted split signal. Middle and bottom: satellite energy and distance from the network's photon (events in the peak band minus scaled sidebands, with the two match radii drawn).</p>

![Existing reconstruction's mass without and with its satellite added.](../../../assets/extra-mesons/EXP-21.png)

<p class="figcap"><b>EXP-21.</b> Events only the network selects where the existing reconstruction has three photons, two of them matching the network's. Dashed: the existing reconstruction's mass of those two photons. Solid: the same two with the third shower added. A suggestion of the outside review (see the expert part).</p>

The satellite is small and close (median 0.36 GeV, 2.5 cm; 76% within 4.2 cm), and in 51% of the signal it lies in the other detector. Adding it back moves the existing reconstruction's π⁰ from 129.2 to 138.3 MeV and narrows it from 9.4 to 7.2 MeV: it is energy of the photon. Satellites beyond 4.2 cm (30% of these events) overshoot when added and are more likely extra deposits.

## Position on the calorimeter

If the cause is the split between crystals and glass, the extra events should crowd at the boundary. Each candidate is placed in one region: the first of beam-hole edge, outer edge, crystal—glass transition (37.6—45.8 cm from the centre), crystals + glass, lead glass, crystals that any of its photons is in. The second figure asks the same about the distance between the two photons, which is where a better separation of close photons would show.

![Share of signal by region: network-only against both methods.](../../../assets/extra-mesons/EXP-6.png)

<p class="figcap"><b>EXP-6.</b> Fitted signal by region, as shares of each set: only the network (red) and both methods (pink hatched). Regions use the program's standard bands, measured on the calorimeter face.</p>

![Share of signal by photon distance: network-only against both methods.](../../../assets/extra-mesons/EXP-7.png)

<p class="figcap"><b>EXP-7.</b> Fitted signal by the smallest distance between two photons of the candidate, in block widths (2.09 cm crystals, 4.01 cm glass). Rows where neither set has a fitted peak are left out.</p>

56% of the network-only π⁰ signal is at the crystal—glass transition, against 22% of the events both select. The photon distance is the same in both sets (6—8 block widths: 19% against 20%); under 4 block widths there is 0.8% of the network-only signal. The gain does not come from separating close photons.

## Network or hand rule

The network's shower assembly ends with a hand-written rule: a crystal shower and a glass shower closer than 4 cm become one photon. That rule could be doing the work at the boundary. Two runs test it on the same events: the network with that rule switched off, and the existing reconstruction with the same rule switched on. Everything else (selection, fits) stays as before.

<div class="tbl"><table>
<thead><tr><th>fitted signal, one proton, 11 runs</th><th>π⁰ → γγ</th><th>η → γγ</th><th>ω → π⁰γ</th><th>η → 3π⁰</th></tr></thead>
<tbody>
<tr><td>network, as used (join on)</td><td>960 775</td><td>71 242</td><td>87 008</td><td>13 423</td></tr>
<tr><td>network, join off</td><td>958 680 <span class="tid">(−0.2%)</span></td><td>71 176 <span class="tid">(−0.1%)</span></td><td>86 855 <span class="tid">(−0.2%)</span></td><td>13 406 <span class="tid">(−0.1%)</span></td></tr>
<tr><td>existing reconstruction</td><td>836 278</td><td>60 908</td><td>77 772</td><td>10 315</td></tr>
<tr><td>existing reconstruction + 4 cm join</td><td>884 165 <span class="tid">(+5.7%)</span></td><td>64 394 <span class="tid">(+5.6%)</span></td><td>83 402 <span class="tid">(+6.8%)</span></td><td>11 288 <span class="tid">(+9.3%)</span></td></tr>
<tr><td>ILRECO</td><td>928 506</td><td>69 157</td><td>91 737</td><td>12 121</td></tr>
<tr><td><b>network's own gain</b> (network / existing + join)</td><td class="up">+8.6 ± 0.2%</td><td class="up">+10.3 ± 0.7%</td><td class="up">+3.8 ± 1.2%</td><td class="up">+17.7 ± 2.5%</td></tr>
</tbody>
</table></div>

Switching the rule off costs the network 0.1—0.2%: its own showers rarely leave a piece in the other detector. The same rule gives the existing reconstruction 5.7 of the 14.8 points. The network's own gain is the rest, +8.6% for π⁰. The rule changes no peak width by more than 0.04 MeV.

## Resolution on the same photons

A narrower π⁰ peak means better photon energies and positions. Comparing whole samples mixes this with the choice of events, so here the comparison uses only events where all three methods select a π⁰ candidate and each finds the same two photons (883 691 events). The points give each method's fitted width and peak position on exactly these pairs, by region and by photon distance; the pale triangles give the network on the pairs only it finds.

![π⁰ width and position on the same pairs by region, three methods.](../../../assets/extra-mesons/EXP-12.png)

<p class="figcap"><b>EXP-12.</b> Fitted π⁰ width and position on the same photon pairs, by region of the pair. Missing points: the fit found no free peak there, or the bin has fewer than 1000 candidates.</p>

![π⁰ width and position on the same pairs by photon distance.](../../../assets/extra-mesons/EXP-13.png)

<p class="figcap"><b>EXP-13.</b> The same by distance between the two photons in block widths.</p>

<div class="tbl"><table>
<thead><tr><th>width on the same photon pairs</th><th>existing</th><th>ILRECO</th><th>network</th><th>network against existing</th></tr></thead>
<tbody>
<tr><td>π⁰, one proton (883 691 pairs)</td><td>6.54 ± 0.01 MeV</td><td>6.38 ± 0.01</td><td>6.37 ± 0.01</td><td class="up">−2.6%</td></tr>
<tr><td>π⁰, exclusive (145 095 pairs)</td><td>5.42 ± 0.01</td><td>5.22 ± 0.01</td><td>5.19 ± 0.01</td><td class="up">−4.2%</td></tr>
<tr><td>η, one proton (125 423 pairs)</td><td>21.51 ± 0.15</td><td>20.94 ± 0.15</td><td>20.81 ± 0.15</td><td class="up">−3.3%</td></tr>
</tbody>
</table></div>

On the same photons the network is 2—4% narrower than the existing reconstruction in every region but the beam-hole edge and at every distance, and as narrow as ILRECO. The pairs only it finds are 0.9—1.6 MeV wider, which brings its whole-sample width back to the existing reconstruction's (6.54 against 6.57 MeV). In simulation the network was 12% narrower; this gap is open.

## Origin of the extra background

Under the π⁰ peak sit pairs of photons that are not from a π⁰ (background). Fitted run by run, the network has 49 738 such pairs within ±2 widths of the peak against 36 270 for the existing reconstruction (+37%), although it has 8% fewer photons per event. The breakdown below fits the summed spectrum (49 720 against 35 927) and splits it by event set and by the reason found above.

![Background under the π⁰ peak by event set and by reason.](../../../assets/extra-mesons/EXP-9.png)

<p class="figcap"><b>EXP-9.</b> Top: fitted background of each set in the method's ±2σ window. Bottom: for events only the network selects, background by reason from the sidebands (70—100 and 170—200 MeV taken as flat). The sideband estimate is lower than the fit for the same set (9 856 against 14 557); the order of the reasons is the same.</p>

Then the photon pairs themselves: the next figures give each method's fitted background against the distance between the two photons and against the energy asymmetry |E1 − E2| / (E1 + E2), which is near 1 when one photon is much softer than the other.

![π⁰ background per method by photon distance.](../../../assets/extra-mesons/EXP-16.png)

<p class="figcap"><b>EXP-16.</b> Fitted background in ±2σ (top) and signal over background (bottom) per method, by distance between the photons. No method has a pair under 2 block widths.</p>

![π⁰ background per method by energy asymmetry.](../../../assets/extra-mesons/EXP-17.png)

<p class="figcap"><b>EXP-17.</b> The same by energy asymmetry.</p>

The extra background comes with the events only the network selects (+14 355 there, +753 in the events both select). It sits in widely separated pairs (15 block widths and more: 8 300 of the 13 800 extra), in very unequal pairs (asymmetry above 0.8: 8 300) and with a soft photon (below 0.25 GeV: +6 400). The network photons where the existing reconstruction has no shower at all are soft (median 0.12 GeV) and 3.5 ns off the event time: these carry about a third of the extra background with little signal.

<details>
<summary>More background checks: timing, charged tracks, signal tails</summary>
<div class="in">

<summary>More background checks: timing, charged tracks, signal tails</summary>

![π⁰ background by photon time offset.](../../../assets/extra-mesons/EXP-19.png)

<p class="figcap"><b>EXP-19.</b> Background per method by the larger photon time offset from the method's median. 2 ns or more: 4 000 of the extra 13 800.</p>

![π⁰ background by distance to a charged track, proton plus pions.](../../../assets/extra-mesons/EXP-18.png)

<p class="figcap"><b>EXP-18.</b> In one-proton events no photon has a charged track at the calorimeter, so this uses events with the proton and charged pions (961 251 events; the network was run on them for this). Near a track every method loses purity alike (signal over background 7.1—8.3 within 15 cm).</p>

![Signal over background and width by event sample.](../../../assets/extra-mesons/EXP-20.png)

<p class="figcap"><b>EXP-20.</b> Signal over background and width with only the proton, with other charged tracks (network not run there), and with charged pions only. With pions: π⁰ +14.7%, background +37.6% for the network, the same pattern as with the proton alone.</p>

Signal tails: a refit with a peak shape that has a low-mass tail keeps the excess (background ratio network over existing 1.42, against 1.38 with the Gaussian). The background density near the peak (100—115, 155—170 MeV) over far from it (70—100, 170—200 MeV) is 2.24 for the network, 2.29 for ILRECO and 2.40 for the existing reconstruction: the network's extra background is flatter, not hidden signal.

</div>
</details>

## Method

<ol class="steps">
<li><b>Same events, three methods.</b> The 11 early tuning runs (about 10 million events; 3.5 million with exactly one charged track, the recoil proton). The existing reconstruction's and ILRECO's showers come from the stored records. The network's showers were made again on the farm's CPUs for the one-proton events, because they had been deleted after counting; on a test sample they equal the stored GPU showers event by event.</li>
<li><b>Each method's own selection.</b> Photons are rebuilt exactly as the program's standard count does (thresholds 0.25 GeV crystals, 0.10 GeV glass; track veto 8 cm; each method's energy calibration). Check: every count in every mass window equals the stored count, run by run.</li>
<li><b>Event by event.</b> Each channel needs an exact photon number, so an event either is a candidate of a method or not; this gives the three sets. Spectra of a set are fitted with the program's standard peak fit. Sets under 1000 candidates are not fitted.</li>
<li><b>Photon matching.</b> Photons are carried from the proton vertex to the face of their detector and matched within the program's match radius (4.2 cm crystals, 8 cm transition and glass). This gives the reasons, the regions and the distances. Matching and the reason rules are new here; the selection and fits are the program's established ones.</li>
<li><b>Join test and same-pair test.</b> The network re-assembled without its crystal—glass rule; the same rule applied to the existing reconstruction's showers; the same-pair comparison on events where all three methods find the same two photons.</li>
<li><b>Only summaries leave the farm.</b> Histograms and counts come to the workstation; event lists and hits stay on the farm.</li>
</ol>

## Limits and open questions

- No simulation truth: "split" and "extra photon" are read from data alone (matching, masses). The split test supports the split reading for satellites within 4.2 cm.
- The network photons where the existing reconstruction has no shower (soft, out of time) carry a third of the extra background; whether any are real photons is not tested. An exclusive tag (beam and proton predict the photon) would test it.
- The network's soft extra glass showers cost it 26 722 π⁰; removing them is the next gain to look for.
- The network is 12% narrower in simulation and 2.6% narrower on the same data pairs; this gap is open.
- Fits of subsets do not add exactly (2—3% in the π⁰ breakdown); sideband and fitted backgrounds differ in level.
- The network's energy calibration was fitted with its crystal—glass rule on and was kept for the run without it.
- The two late tuning runs (133583, 133597) were not used.

## For experts

<details>
<summary>Spectra of the other channels</summary>
<div class="in">

<summary>Spectra of the other channels</summary>

![η mass spectra by set.](../../../assets/extra-mesons/EXP-2.png)

<p class="figcap"><b>EXP-2.</b> η → γγ. Only the network: 15 792 ± 366 (26.7 MeV wide); only the existing reconstruction: 1 172 ± 60.</p>

![ω mass spectra by set.](../../../assets/extra-mesons/EXP-3.png)

<p class="figcap"><b>EXP-3.</b> ω → π⁰γ. Only the network: 23 432 ± 595; only the existing reconstruction: 13 604 ± 513 (54% of it photons the network lost with no shower at all).</p>

![η to three π⁰ mass spectra by set.](../../../assets/extra-mesons/EXP-4.png)

<p class="figcap"><b>EXP-4.</b> η → 3π⁰. Only the network: 3 640 ± 88; only the existing reconstruction: a broad bump, no free peak (679 ± 48 at fixed shape, an undercount).</p>

![η width on the same pairs by region.](../../../assets/extra-mesons/EXP-14.png)

<p class="figcap"><b>EXP-14.</b> η on the same photon pairs by region.</p>

![Signal share by lowest photon energy.](../../../assets/extra-mesons/EXP-8.png)

<p class="figcap"><b>EXP-8.</b> Network-only and common signal by the lower photon energy: 15% of the network-only π⁰ signal has a photon below 0.5 GeV, against 10%.</p>

</div>
</details>

<details>
<summary>Selections, samples and errors</summary>
<ul>
<li>Runs 132195 132272 132273 132298 132308 132345 132368 132429 132447 132462 132464; none on the blind list. Selection "one proton": exactly one charged track, positive, proton hypothesis, vertex 50—80 cm along the beam and within 1 cm of it. "Exclusive": an in-time tagged beam photon balances proton + photons.</li>
<li>Fit windows: π⁰ 70—200 MeV, η 400—700 MeV, ω three-photon mass 634.8—934.8 MeV with a pair at 110—160 MeV, η → 3π⁰ six-photon mass 400—700 MeV with all pairs at 110—160 MeV.</li>
<li>Totals in the first table and the join table: sums of per-run fits; errors: run-to-run (standard deviation of the per-run ratios / √11). Set spectra (EXP-1 to EXP-9): one fit of the summed spectrum; errors: fit errors.</li>
<li>Same-pair widths: one fit of the summed spectrum per method. Common-event widths per run (mean ± fit error ± run-to-run error): π⁰ network 6.39 ± 0.01 ± 0.02, existing 6.56 ± 0.01 ± 0.02 MeV; η 20.70 ± 0.19 ± 0.32 against 21.46 ± 0.20 ± 0.27 MeV.</li>
<li>CPU against GPU network showers: run 132404, 7 203 one-proton events, equal shower numbers in every event, largest energy difference 0.11 MeV. Closure: every window count equal to the stored count; the network's photon-number table differs by one event in two runs.</li>
</ul>
</details>

<details>
<summary>Outside review</summary>
<p>The reading was sent, as numbers only, to two outside models (Codex and Antigravity). Taken from them: ILRECO's net gain is 74% of the network's (an earlier "90%" was a share of ILRECO's own extra events); the split test of EXP-21; the join test; the caution that subset fits do not add. Answers are kept beside the results.</p>
</details>

## Glossary

<dl class="gloss">
<dt>shower</dt><dd>The group of calorimeter blocks one particle lights up; reconstruction turns it into one photon with an energy and a position.</dd>
<dt>satellite</dt><dd>A small extra shower right next to a photon's shower, made by cutting the photon's energy into two pieces.</dd>
<dt>signal, background</dt><dd>Fitted number of true decays in the mass peak; photon pairs under the peak that are not from the decay.</dd>
<dt>width</dt><dd>The fitted spread of the mass peak (one standard deviation); narrower means better photon measurement.</dd>
<dt>one proton</dt><dd>Events with exactly one charged track, the recoil proton.</dd>
<dt>exclusive</dt><dd>Events where an in-time beam photon balances energy and momentum with the proton and the photons.</dd>
<dt>block width</dt><dd>2.09 cm in the crystals, 4.01 cm in the lead glass.</dd>
<dt>energy asymmetry</dt><dd>|E1 − E2| / (E1 + E2): 0 for equal photons, near 1 when one is much softer.</dd>
<dt>ILRECO</dt><dd>A hand-written island clustering method, the third reference.</dd>
<dt>σ (significance)</dt><dd>A difference divided by its error.</dd>
</dl>

</div>
