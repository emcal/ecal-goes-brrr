---
title: Are the wiki's temperature groups good for calibration?
description: Check of the 2025-01 temperature groups with the π⁰ peak, run by run - where the crystal and glass response moves, which group boundaries are real, and the run groups used for the new gains.
tableOfContents:
  maxHeadingLevel: 3
---

:::danger[Hall D internal]
Hall D internal. Do not share outside the collaboration. Real data of the GlueX 2025-01 run period.
:::

<div class="report">

<div class="answer">

## The answer

<dl>
<dt>Question</dt>
<dd>The collaboration's wiki divides the 2025-01 run period into groups of runs with stable temperature. Can each group share one set of calorimeter gains?</dd>
<dt>Yes, with a separate energy scale for every run</dt>
<dd>One fixed gain set per group is not enough for the crystals. Their response stays within the 0.6 % limit in 6 of the 18 wiki groups that contain production runs, moves more in 11, and one group has no beam data. The worst groups move by 3–4 %. These are mostly shifts of all crystals together, which one number per run corrects.</dd>
<dt>Boundaries kept, one group split</dt>
<dd>4 of the 20 tested boundaries show a clear step and one more a changed block pattern. 4 are hints and 11 cannot be decided with these data. No groups were merged. Group 4 is split at run 131449, where crystal high voltages were raised. With the runs between the wiki groups this gives 33 groups for all 1662 production runs.</dd>
<dt>Not yet shown</dt>
<dd>A shared gain set also needs the blocks to keep their gains relative to each other inside a group. This was checked directly in groups 12, 13 and 21 only, where it holds to about 0.1 %. Several groups had only 2–10 runs to read. About 150 more runs have been reconstructed to test the per-run scale; they are not in this report.</dd>
</dl>

</div>

## The idea

The forward calorimeter measures photon energies with 1596 lead-tungstate crystals (ECAL) surrounded by 2360 lead-glass blocks (FCAL). Each block has a **gain**, the factor that turns its signal into energy. Fitting a gain for every block needs many runs, so runs are grouped and share one set.

The test uses π⁰ → γγ decays. The mass computed from the two photons must peak at the π⁰ mass, 134.98 MeV. If the photon energies drift by 1 %, the peak moves by 1 %. The peak of each run therefore shows how the detector responds in that run.

Two kinds of change have different cures:

- **All blocks move together.** One **scale** per run corrects it and the gains stay valid.
- **Blocks move against each other** (the block pattern changes). A new gain set is needed.

In the figures, the gains and per-run scales stored in the collaboration's database (CCDB) are divided out. What remains is the response of the detector itself.

## Is the temperature stable inside the groups?

The groups are defined by temperature and most of their limits are power stops. After a stop the detector warms up again, and lead tungstate gives less light when warm.

![Crystal frame and glass phototube housing temperature for every production run, with the wiki groups marked](../../../assets/calib-wiki-groups/CB-10.png)

<p class="figcap"><b>Inside most groups the temperature is steady; groups 10, 11 and 17–21 include a warm-up.</b> Mean temperature during each run, averaged over four sensors on the crystal frame (top) and two on the glass phototube housing (bottom). Numbers name the wiki group. Eight runs with a much colder frame lie below the axes, six of them in group 6. The sensors sit on the frame, so they follow the crystal temperature only indirectly.</p>

## Is the response stable inside a group?

### Crystals

Each point is one run. A flat row of points inside a group means a single gain set would do by itself.

![Crystal response per run in three panels, with the expectation from temperature](../../../assets/calib-wiki-groups/CB-8.png)

<p class="figcap"><b>Crystals drift by up to 4 % inside a group, mostly with temperature.</b> π⁰ peak from two photons in the crystals, the softer one at 1–5 GeV; 100 000 triggers per run, bars are fit errors. Red: −2 % per °C times the crystal frame temperature, placed at the mean of each group and not fitted. g: runs between wiki groups.</p>

- **Temperature:** in groups 6–11 and 17–21 the response follows the frame temperature with −2.1 ± 0.3 % per °C. The time since power-on changes together with the temperature, so the two effects are not separated.
- **High voltage:** in group 4 the response rises by 2.1 ± 0.4 % from run 131449, after 1098 crystal voltages were raised.
- **Unknown:** in group 15 it steps up by 1.7 ± 0.4 % between runs 132636 and 132655 (10–11 July 2025), with no change of voltage or temperature.
- **Day cycle:** in groups 12 and 13 it follows the time of day, with amplitudes of 0.5 % and 0.3 %.

### Lead glass

![Glass response per run in three panels](../../../assets/calib-wiki-groups/CB-9.png)

<p class="figcap"><b>The glass response falls by about 2 % between June and August.</b> π⁰ peak from two photons in the glass, the softer one at 0.5–3 GeV; same runs and notation as above.</p>

The mean peak is 135.3 MeV in May and June, 133.9 MeV in July and 132.8 ± 0.2 MeV in August. No step inside a group is clear at three standard deviations. The cause of the fall is not established.

### What a scale per run does

![Run-to-run scatter per group for crystals and glass, before and after the per-run scale](../../../assets/calib-wiki-groups/CB-11.png)

<p class="figcap"><b>With the per-run scale already stored in the database, crystal scatter falls below 0.6 % in every group but 4 and 15.</b> Blue: detector response. Red: the same runs with the database's gains and per-run scales applied. Grey: the error of one run's fit, the smallest scatter that can be seen. Group 4 has no per-run crystal scale in the database.</p>

In the glass the stored scale increases the scatter in 14 of the 21 groups shown. The plan is therefore one constant glass scale per group.

For runs without a stored value, the crystal scale can be measured from 100 000 triggers and smoothed over neighbouring runs. A test on groups 12, 13 and 21 left a scatter of 0.18–0.20 %, against 0.48–0.76 % with no scale.

## Are the boundaries real?

For each boundary, the mean response of the runs after it is compared with the runs before it. With 80 such comparisons a few large differences appear by chance, so a "clear step" must hold after allowing for all 80.

![Change of the crystal and glass response at the 20 tested boundaries](../../../assets/calib-wiki-groups/CB-12.png)

<p class="figcap"><b>A clear step at 4 boundaries, a changed block pattern at 1; 4 are hints and 11 cannot be decided.</b> Difference of the group means, bars are one standard deviation. "gap" is a set of runs between two wiki groups; gaps with fewer than two runs read are skipped, so 4|6 compares groups 4 and 6.</p>

The four clear steps are in the crystals, and all are shifts of the whole detector:

- **4 to 6** (+2.2 ± 0.5 %) is mostly the voltage change inside group 4. From the second part of group 4 the change is about +0.8 ± 0.3 %.
- **Around the gap between 8 and 9** (+1.1 % and −0.7 %) the steps match a warm-up: −2 % per °C explains them to within 0.2 %.
- **18 to 19** (−4.4 ± 0.8 %) goes with a large rise in temperature.

A per-run scale can carry such shifts. A changed block pattern is what makes separate gain sets necessary.

### Where the block pattern changed

![Map of the crystal shift from group 12 to 13](../../../assets/calib-wiki-groups/CB-7.png)

<p class="figcap"><b>From group 12 to 13, regions of the crystals moved by −1.3 to +1.5 % against the average.</b> Each square is 5 × 5 crystals. 40 runs before and 37 after, from a pre-selected sample with far more π⁰ per run. Statistical error 0.02 %, systematic error 0.1 %; the chance of such a pattern from shuffled runs is below 0.001. The boundary run 132360 was not read (it is reserved for a blind test).</p>

![Map of the crystal and glass shift from group 8 to 9](../../../assets/calib-wiki-groups/CB-6.png)

<p class="figcap"><b>From group 8 to 9 the crystal pattern changed (chance 0.001), the glass pattern did not (chance 0.4).</b> 23 runs before and 27 after; error per square about 0.4 % (crystals) and 0.3 % (glass). The mass window is fixed, so the squares understate the shifts.</p>

A third change of the crystal pattern is at the boundary 19 to 20 (chance 0.001). At the other boundaries the pattern test finds no clear change or has too few photons to look.

## The groups used for the new gains

<div class="tw">
<table>
<caption>All 33 groups. Scatter: standard deviation from run to run, in %; the limit for "stable" is 0.6 % in the crystals. Stored scale: crystal scatter with the per-run scale of the database applied.</caption>
<thead><tr><th>Group</th><th>Runs</th><th class="r">Runs in<br>group</th><th class="r">Runs<br>read</th><th class="r">Crystal<br>scatter</th><th class="r">Stored<br>scale</th><th class="r">Glass<br>scatter</th><th style="min-width:15rem">Finding</th></tr></thead>
<tbody>
<tr><td>4, first part</td><td>131381–131448</td><td class="r">50</td><td class="r">9</td><td class="r">0.52</td><td class="r">–</td><td class="r">0.70</td><td>stable. Ends where 1098 crystal high voltages were raised</td></tr>
<tr><td>4, second part</td><td>131449–131459</td><td class="r">10</td><td class="r">4</td><td class="r">0.70</td><td class="r">–</td><td class="r">0.66</td><td>crystals 2.1 % higher than before the voltage change; no per-run scale in the database</td></tr>
<tr><td>gap</td><td>131460–131472</td><td class="r">2</td><td class="r">1</td><td class="r">–</td><td class="r">–</td><td class="r">–</td><td>one run read</td></tr>
<tr><td>5</td><td>131473–131473</td><td class="r">1</td><td class="r">0</td><td class="r">–</td><td class="r">–</td><td class="r">–</td><td>its only run had no beam; takes the gains of group 4, second part</td></tr>
<tr><td>gap</td><td>131474–131490</td><td class="r">10</td><td class="r">1</td><td class="r">–</td><td class="r">–</td><td class="r">–</td><td>one run read</td></tr>
<tr><td>6</td><td>131491–131535</td><td class="r">25</td><td class="r">2</td><td class="r">0.27</td><td class="r">0.22</td><td class="r">0.77</td><td>stable in the two runs read; six short runs (131508–131515) were taken with the frame 4–8 °C colder and were not read</td></tr>
<tr><td>7</td><td>131536–131595</td><td class="r">50</td><td class="r">9</td><td class="r">0.50</td><td class="r">0.57</td><td class="r">0.98</td><td>stable</td></tr>
<tr><td>gap</td><td>131597–131627</td><td class="r">26</td><td class="r">5</td><td class="r">0.70</td><td class="r">0.46</td><td class="r">0.61</td><td>warm-up</td></tr>
<tr><td>8</td><td>131628–131788</td><td class="r">125</td><td class="r">23</td><td class="r">0.40</td><td class="r">0.42</td><td class="r">0.40</td><td>stable</td></tr>
<tr><td>gap</td><td>131797–131816</td><td class="r">14</td><td class="r">8</td><td class="r">0.27</td><td class="r">0.35</td><td class="r">0.68</td><td>stable</td></tr>
<tr><td>9</td><td>131817–131940</td><td class="r">108</td><td class="r">27</td><td class="r">0.47</td><td class="r">0.40</td><td class="r">0.41</td><td>stable</td></tr>
<tr><td>gap</td><td>131944–131945</td><td class="r">2</td><td class="r">0</td><td class="r">–</td><td class="r">–</td><td class="r">–</td><td>no run read</td></tr>
<tr><td>10</td><td>131946–131994</td><td class="r">26</td><td class="r">9</td><td class="r">0.81</td><td class="r">0.34</td><td class="r">0.47</td><td>warm-up</td></tr>
<tr><td>11</td><td>131995–132071</td><td class="r">63</td><td class="r">14</td><td class="r">0.69</td><td class="r">0.26</td><td class="r">0.43</td><td>warm-up, and a 1.1 % change near run 132010 that temperature explains only in part</td></tr>
<tr><td>gap</td><td>132072–132095</td><td class="r">16</td><td class="r">6</td><td class="r">0.78</td><td class="r">0.50</td><td class="r">0.20</td><td>warm-up</td></tr>
<tr><td>12</td><td>132096–132359</td><td class="r">186</td><td class="r">4</td><td class="r">0.81</td><td class="r">0.39</td><td class="r">0.73</td><td>moves without a temperature change: a day cycle of 0.5 %</td></tr>
<tr><td>gap</td><td>132360–132360</td><td class="r">1</td><td class="r">0</td><td class="r">–</td><td class="r">–</td><td class="r">–</td><td>not read: reserved for a blind test</td></tr>
<tr><td>13</td><td>132361–132467</td><td class="r">95</td><td class="r">4</td><td class="r">0.64</td><td class="r">0.14</td><td class="r">0.83</td><td>moves without a temperature change: a day cycle of 0.3 %</td></tr>
<tr><td>gap</td><td>132468–132472</td><td class="r">2</td><td class="r">2</td><td class="r">0.82</td><td class="r">0.16</td><td class="r">0.59</td><td>only two runs read</td></tr>
<tr><td>14</td><td>132473–132592</td><td class="r">103</td><td class="r">6</td><td class="r">0.23</td><td class="r">0.23</td><td class="r">0.46</td><td>stable</td></tr>
<tr><td>15</td><td>132618–132689</td><td class="r">53</td><td class="r">6</td><td class="r">0.88</td><td class="r">0.83</td><td class="r">0.28</td><td>crystals step up by 1.7 ± 0.4 % between 132636 and 132655, cause unknown</td></tr>
<tr><td>gap</td><td>132690–132691</td><td class="r">2</td><td class="r">1</td><td class="r">–</td><td class="r">–</td><td class="r">–</td><td>one run read</td></tr>
<tr><td>16</td><td>132692–132775</td><td class="r">68</td><td class="r">5</td><td class="r">0.33</td><td class="r">0.41</td><td class="r">0.67</td><td>stable</td></tr>
<tr><td>gap</td><td>132777–132777</td><td class="r">1</td><td class="r">0</td><td class="r">–</td><td class="r">–</td><td class="r">–</td><td>no run read</td></tr>
<tr><td>17</td><td>132797–132899</td><td class="r">78</td><td class="r">7</td><td class="r">1.33</td><td class="r">0.56</td><td class="r">0.49</td><td>crystals fall 3 % in the warm-up</td></tr>
<tr><td>gap</td><td>132901–132902</td><td class="r">2</td><td class="r">1</td><td class="r">–</td><td class="r">–</td><td class="r">–</td><td>one run read</td></tr>
<tr><td>18</td><td>132903–133021</td><td class="r">101</td><td class="r">5</td><td class="r">1.22</td><td class="r">0.18</td><td class="r">0.59</td><td>crystals fall 3 % in the warm-up</td></tr>
<tr><td>gap</td><td>133024–133024</td><td class="r">1</td><td class="r">1</td><td class="r">–</td><td class="r">–</td><td class="r">–</td><td>one run read</td></tr>
<tr><td>19</td><td>133063–133162</td><td class="r">91</td><td class="r">8</td><td class="r">1.55</td><td class="r">0.43</td><td class="r">0.50</td><td>crystals fall 4 % in the warm-up</td></tr>
<tr><td>gap</td><td>133163–133163</td><td class="r">1</td><td class="r">1</td><td class="r">–</td><td class="r">–</td><td class="r">–</td><td>one run read</td></tr>
<tr><td>20</td><td>133166–133496</td><td class="r">262</td><td class="r">10</td><td class="r">0.97</td><td class="r">0.38</td><td class="r">0.66</td><td>crystals fall 2 % in the first day</td></tr>
<tr><td>gap</td><td>133497–133500</td><td class="r">4</td><td class="r">1</td><td class="r">–</td><td class="r">–</td><td class="r">–</td><td>one run read</td></tr>
<tr><td>21</td><td>133501–133606</td><td class="r">83</td><td class="r">4</td><td class="r">1.82</td><td class="r">0.26</td><td class="r">0.69</td><td>crystals fall 3.5 % in the warm-up</td></tr>
</tbody>
</table>
</div>

Groups marked "gap" hold the runs between two wiki groups. The wiki's groups 1–3 contain no production runs. Group 15 may be split near run 132655 once the step is located.

## How it was done

1. The 1662 production runs were assigned to the wiki groups, and runs in between to groups of their own.
2. 191 runs were read: 100 000 triggers from one raw-data file each, reconstructed with the collaboration's software (halld_recon). 184 of them give a usable response; the others had a high-voltage change during the run.
3. For each run the π⁰ peak was fitted separately for photon pairs in the crystals and in the glass. The typical error is 0.3 % (crystals) and 0.4 % (glass).
4. The database's gains and per-run scales were divided out hit by hit, including the effect of the energy-dependent correction.
5. The scatter inside each group and the step at each boundary were compared with limits written down before the data were read.
6. Block patterns were compared in squares of blocks; the chance values come from shuffling the runs between the two sides.

An independent review, run by a second AI agent that wrote its own code, reproduced the crystal numbers and made two claims weaker: the error of the group 15 step, and the count of clear boundary steps.

## Limits

- The response is judged with π⁰ photons of a few GeV. Changes at higher energy are not tested here.
- In group 6, six short runs (131508–131515, about 0.8 million events in total) were taken with the frame 4–8 °C colder than the rest. They were not read, and their response may be far from the group's.
- Groups 6 (2 runs), 12, 13 and 21 (4 runs each) rest on few raw-data runs. Groups 12, 13 and 21 were also read with 100 pre-selected runs.
- "Cannot be decided" does not mean that two groups are equal. The groups stay separate there because merging could not be justified.
- 14 of the 33 groups hold runs between the wiki groups, and most have one or two runs read or none.

<details>
<summary>For experts: data files and settings</summary>

- [Response per run](../../calib-wiki-groups/response-per-run.csv): π⁰ peak with the gains and per-run scales divided out, fit error, crystal frame temperature.
- [Scatter per group](../../calib-wiki-groups/scatter-per-group.csv), [steps at the boundaries](../../calib-wiki-groups/steps-at-boundaries.csv), [list of the 33 groups](../../calib-wiki-groups/groups.csv).
- Database: snapshot of 17 December 2026. Crystal scale: `/ECAL/digi_scales`; glass scale: `/FCAL/digi_scales`.
- Pair selection: both photons in the crystals with the softer at 1–5 GeV, or both in the glass with the softer at 0.5–3 GeV. Block patterns: mean pair mass in 120–150 MeV.
- Runs with a high-voltage change during the run are left out of the comparisons.
- In the data files, `P08` is wiki group 8 and `gap-04` is the fourth set of runs between groups.

</details>

</div>
