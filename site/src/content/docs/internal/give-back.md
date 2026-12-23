---
title: "Give-back: code, calibration database, files"
description: "What the ECAL program gives back to the collaboration and where each piece stands: the ILRECO plugin (merged), its calibration database tables and resource files (in place), and the 2025-01 calorimeter constants (package 1, loaded 23 December for five run ranges)."
tableOfContents:
  maxHeadingLevel: 3
---

<div class="report">

Updated 23 December 2026 by the forward calorimeter (ECAL) program. The ILRECO shower reconstruction is in halld_recon, with its tables and files in place. The new calorimeter constants (package 1) were loaded on 23 December for five run ranges of 2025-01, after the collaboration's green light. The other runs keep the constants they had; the calibration of the whole run period is in progress.

:::note[In short]
- **Code:** the plugin `ilreco` (island shower reconstruction for the crystals and the lead glass) is merged into halld_recon ([pull request 1295](https://github.com/JeffersonLab/halld_recon/pull/1295), 21 December; joining at the crystal-glass border updated by [pull request 1300](https://github.com/JeffersonLab/halld_recon/pull/1300), 23 December). A job that does not load it is unchanged.
- **Calibration database:** the four ILRECO tables under `/ECAL/ilreco` are loaded (20 December). The calorimeter constants of 2025-01 (package 1: crystal and lead-glass gains, the crystal energy curve) are loaded for five run ranges (23 December).
- **Resource files:** the three ILRECO files are in `ECAL/ilreco/` of the resources area (20 December).
- **Not offered:** the shower networks. On 2025-01 data no network beat ILRECO.
:::

<details>
<summary>Terms used on this page</summary>

- **Gain:** one number per calorimeter block that turns its pulse integral into energy. Kept per run range in `/ECAL/gains` (crystals) and `/FCAL/gains` (lead glass).
- **Per-run scale:** one factor per run for a whole detector (`/FCAL/digi_scales`). It follows drifts between runs.
- **Energy curve (nonlinearity correction):** turns the summed cluster energy into the photon energy, since the response is not exactly proportional to energy.
- **Variation:** a named branch of the calibration database (CCDB). `default` is data; `mc` is simulation and falls back to `default` where it has no entry of its own.
- **Resource file:** a file too large for a table, kept under `$JANA_RESOURCE_DIR`. A small table with the same name holds its `URL_base`, `path` and `md5`, so a job can fetch it.
- **Tagged list, `DEFTAG`:** a factory can provide a second list of the same objects under a tag, for example `DECALShower:ILRECO`. `-PDEFTAG:DECALShower=ILRECO` makes every consumer in the job read that list.
- **Package 1:** the constants made by the program's calibration pipeline on the live database (20 December); see [Calibration automation](../calibration-automation/).
- **Fit runs and held-out runs:** the gains were fitted on 97 runs of 2025-01; 13 other runs never entered a fit and score the result.

</details>

## Where each piece stands

<div class="tw">
<table>
<caption>The give-back, 23 December 2026</caption>
<thead><tr><th>Piece</th><th>Where it goes</th><th>State</th></tr></thead>
<tbody>
<tr><td>ILRECO plugin <code>ilreco</code></td><td>halld_recon, <code>src/plugins/Utilities/ilreco/</code></td><td>merged 21 December (pull request 1295, approved); update of the joining at the crystal-glass border merged 23 December (<a href="https://github.com/JeffersonLab/halld_recon/pull/1300">pull request 1300</a>, approved)</td></tr>
<tr><td>ILRECO settings and file entries, four tables</td><td>CCDB <code>/ECAL/ilreco/</code>, runs <code>0-</code>, <code>default</code></td><td>loaded 20 December</td></tr>
<tr><td>ILRECO shower profiles and energy calibration from simulation, three files</td><td>resources <code>ECAL/ilreco/</code></td><td>placed 20 December</td></tr>
<tr><td>ilreco library, release v1.0.0</td><td><a href="https://github.com/emcal/ilreco">emcal/ilreco</a></td><td>released; the plugin includes it unchanged</td></tr>
<tr><td>CMake build next to SCons</td><td>halld_recon, pull request 1294</td><td>open</td></tr>
<tr><td>Crystal energy curve code (A. Somov)</td><td>halld_recon, pull requests 1290 and 1292</td><td>merged 15 December; package 1 is written for this code</td></tr>
<tr><td>Calorimeter constants of 2025-01 (package 1)</td><td>CCDB <code>/ECAL/gains</code>, <code>/FCAL/gains</code>, <code>/ECAL/E_correction_parms1</code></td><td>loaded 23 December for five run ranges (assignments 839895-839908)</td></tr>
<tr><td>ILRECO energy calibration on data, for package 1's gains</td><td>a fourth ILRECO file, named in <code>/ECAL/ilreco/config</code></td><td>loaded 23 December for runs 132194-132467 and 133526-133606 (assignments 839909-839912)</td></tr>
<tr><td>Shower networks (plugin <code>ilreco_ai</code>)</td><td>halld_recon branch <code>ilreco_ai</code></td><td>not offered</td></tr>
</tbody>
</table>
</div>

## Code

**ILRECO in halld_recon.** The plugin `ilreco` runs the island method of the ilreco library (Ilya Larin; MIT licence) on the crystal and the lead-glass grids and joins them at their border. It provides the tagged lists `DECALShower:ILRECO` and `DFCALShower:ILRECO`; without `DEFTAG` the default showers and everything downstream are unchanged.

```
hd_root -PPLUGINS=ilreco -PDEFTAG:DECALShower=ILRECO -PDEFTAG:DFCALShower=ILRECO ...
```

Classes, steps per event, parameters, build and tests: [HallD Recon Implementation Details](../give-back-ilreco/). Joining at the crystal-glass border: [Joining and separation](../ilreco-joining/).

**Build.** The plugin builds with SCons. Master's CMake could not be configured in the program's build image; with the target-based CMake of pull request 1294 the plugin builds from one line, `halld_add_plugin(ilreco)`.

**Kept in the program, not offered.** The branch `ilreco_ai` (pushed 16 December) holds the shower networks (`DECALShower:AI`, `DFCALShower:AI`), a per-block hit correction (`BLOCKCORR`) and a two-point shower correction (`TWOPOINT`). None is proposed: no network beat ILRECO on 2025-01 data, and the calibration below needs neither correction.

**Proposals, not written:**
- crystal in-block share correction in `DECALShower_factory`: crystal Compton width −0.128 ± 0.004 point on the 96 fit runs in the program's own chain (see [Calibration automation](../calibration-automation/#the-share-term));
- ECAL readout threshold in mcsmear (`halld_sim`): the data's threshold (about 17 MeV) has no counterpart in the simulation;
- per-particle block truth in HDGeant4 (for studies; the patch is in the program).

## Calibration database: constants for 2025-01

**What they do.** Package 1 replaces the gains of the database as it stood before 23 December for five run ranges and sets the crystal energy level. On the 96 fit runs it narrows the crystal Compton-scattering distribution (γp → γp) from 3.10% to 2.14% and the crystal π⁰ → γγ peak from 2.94% to 2.40% of its position; in the lead glass, 5.35% → 4.74% and 5.99% → 5.56%. On the 13 held-out runs it equals the hand-made package of Phase 14. The evidence, plot by plot: [Calibration](../calibration/#1-results).

**The load.** 23 December 2026, 1:59 a.m. US Eastern: 12 entries in `default` and 2 in `mc`, first tried on a copy of the database. Every entry was read back and equals its file; runs 131381, 132193, 132468, 133525, 133607 and 140000 are unchanged. No run has been reconstructed from the main database since the load. The calibration of the whole 2025-01 run period is the work of the program's calib part.

### The entries

<div class="tw">
<table>
<caption>Package 1, made 20 December and loaded 23 December 2026: new entries in existing tables; no new table, no code change</caption>
<thead><tr><th>Table</th><th>Runs</th><th>Content</th></tr></thead>
<tbody>
<tr><td><code>/ECAL/gains</code></td><td>132194-132333, 132334-132359, 132360-132397, 132398-132467, 133526-133606</td><td>1600 crystal gains per range: the gain in force on 17 December divided by the block's fitted scale; blocks without a fitted point keep the gain in force</td></tr>
<tr><td><code>/FCAL/gains</code></td><td>the same five ranges</td><td>2800 glass gains per range, built the same way, with the ring and square patterns over the face removed and the glass level held</td></tr>
<tr><td><code>/ECAL/E_correction_parms1</code></td><td>132194-132467 and 133526-133606</td><td><code>0.964337670 0.116026516 -0.004570186 0.000351245</code>, which is 0.976498 × A. Somov's entry of 15 December (set 839432); it puts the crystal π⁰ peak at the π⁰ mass</td></tr>
<tr><td><code>/ECAL/E_correction_parms1</code>, variation <code>mc</code></td><td>132194-132467 and 133526-133606</td><td>a copy of the entry of 15 December (<code>0.987547 0.118819 -0.00468018 0.000359699</code>), so the curve used for simulation does not change</td></tr>
<tr><td><code>/FCAL/digi_scales</code></td><td></td><td>no entry: per-run glass scales are not an accepted step</td></tr>
<tr><td><code>/FCAL/shower_calib_piecewise</code></td><td></td><td>unchanged: package 1 was fitted on the glass curve in force (11 October)</td></tr>
</tbody>
</table>
</div>

**Run coverage.** The five ranges hold 273 of the 1662 production runs of 2025-01 (131381-133606); the other runs keep today's constants. Run 132468 starts a gain set of its own and is not covered. Outside the five ranges one crystal curve entry holds for every run of the period, so the load leaves a crystal scale step of about 2.3% at their edges (132193/132194, 132467/132468, 133525/133526).

### What to know when using them

* Calibration time: a job with a calibration time before 23 December 2026, 1:59 a.m. US Eastern, gets the earlier constants.
* Software: the new curve is read by default in halld_recon from 15 December 2026 on. An older version reads the new gains with its older curve table.
* Edge crystals, runs 132194-132333: 19 crystals, mostly in the outer row, keep the gain in force, 10-14% below the hand-made package's value for the same crystals. They were loaded as they are in package 1.
* Four glass channels (979, 1242, 2352, 2356) have gains above 2 (response 0.50-0.60), as in today's constants.
* Five glass blocks (3915, 4342, 4343; 3238 and 3503 in the late runs) keep their gain and a π⁰ peak 28-47 MeV low. None is corrected.
* Glass level: held. The glass Compton median stays at 0.969 while the glass π⁰ peak sits 0.3% above the π⁰ mass; the two references disagree, and the level is left as it is.
* Glass scale: package 1's glass reads 0.11-0.18% higher than the hand-made package's on the held-out runs, inside the guard's limit (0.00177 of 0.002 on the Compton median).
* Simulation: `mc` has its own curve entries, so simulated crystal energies keep the curve of 15 December. It has no gain entries of its own: mcsmear sets each crystal's threshold from `/ECAL/gains` and now reads the new `default` gains in the five ranges.
* ILRECO on data: its energy calibration from simulation follows the data's hit energies, which the new gains change. A data calibration for package 1's gains is fitted (`calib_data_pk1_v1.txt`); it closed on four of five checks and at the crystal-glass edge differs from the default by +1.19%, where simulation shows the default 2.0 ± 0.7% low. It is valid only with package 1's gains. It was loaded on 23 December for runs 132194-132467 and 133526-133606; all other runs keep the simulation curve.
* What one gain per block cannot hold: each crystal's correction differs by 1.5-1.75% rms between 2 GeV and 9 GeV photons. Measured on the hand-made package, one gain per block costs 0.073 ± 0.011 point of crystal Compton width against two points per block (2.035 → 2.108% on the 13 held-out runs); η → γγ is unchanged. Small next to the package's own gain of about 1 point.

  ![Two spectra of measured over predicted photon energy for Compton photons in the crystals, 13 held-out runs: one gain per block, relative width 2.108%; two points per block, 2.035%.](../../../assets/give-back/TP-1-compton-one-vs-two.png)

### What changed since 16 December

* The constants were rebuilt on the live database (Phase 15): the glass gains now fit the glass curve in force, and the late runs start from the live October crystal gains. The two warnings of 16 December about the glass curve and the late-run gains no longer apply.
* Crystal level 0.977881 → 0.976498, refitted on the live reconstruction.
* Per-run glass scales dropped.
* The hand-made package stays in the program as the reference that package 1 was scored against.

## Resource files

Destination: `$JANA_RESOURCE_DIR` (`/group/halld/www/halldweb/html/resources`, served at `https://halldweb.jlab.org/resources`).

<div class="tw">
<table>
<caption>In place since 20 December 2026, each named in <code>/ECAL/ilreco/config</code></caption>
<thead><tr><th>File</th><th class="r">bytes</th><th>md5</th><th>column</th></tr></thead>
<tbody>
<tr><td><code>ECAL/ilreco/profile_pwo_v1.dat</code>: crystal shower profile</td><td class="r">6 287 550</td><td><code>3d450a5d71e791970522f683acc2a36e</code></td><td><code>profile_pwo</code></td></tr>
<tr><td><code>ECAL/ilreco/profile_lg_v1.dat</code>: lead-glass shower profile</td><td class="r">6 287 550</td><td><code>a1bd44efb821251173745f5197d22ebf</code></td><td><code>profile_lg</code></td></tr>
<tr><td><code>ECAL/ilreco/calib_sim_v1.txt</code>: energy calibration from simulated single photons</td><td class="r">5 760</td><td><code>4505ceb752cc653d73ec5fdf2f4ebecc</code></td><td><code>calib</code></td></tr>
</tbody>
</table>
</div>

The network weights proposed on 16 December (folder `AI/ECAL/`, six files) are not placed and not offered.

## Not given back

* Shower networks, the per-block hit correction and the two-point shower correction (branch `ilreco_ai`): kept in the program.
* Compton points from low-energy runs: too few events (estimate on the [low-energy Compton page](../low-energy-compton/)). Closed for 2025-01 and 2026-03.
* Crystal per-run scale correction: a candidate, not recommended until its π⁰ test is done photon by photon.
* Lead-glass per-run scales and lead-glass curve candidates: measured, none taken.

<details>
<summary>For experts: sources</summary>

- ILRECO: [pull request 1295](https://github.com/JeffersonLab/halld_recon/pull/1295) (merged 2026-12-21T21:09Z), [pull request 1300](https://github.com/JeffersonLab/halld_recon/pull/1300) (merged 2026-12-23T18:38Z); `/ECAL/ilreco/config` is assignment 839392, with rows 839910-839912 for the data calibration; [HallD Recon Implementation Details](../give-back-ilreco/).
- Package 1: `space-ecal/internal/phase15-pipeline/pk/package/` (README, `constants/`, `MANIFEST.sha256` md5 21b2715c); load script, log and the values before the load: `space-ecal/phase15-pipeline/load/`; expectation-77 (package), -78 (closure), -81 (held-out score); edge crystals: `pk/edge-r0-live-gain.md`.
- ILRECO data calibration: `calib_data_pk1_v1.txt` (md5 13753346), expectation-82 (closure), decisions EC-D-480 and EC-D-481.
- The farm pick-up folder `/work/halld/home/romanov/data-halld-goes-brrr/ecal/give-back/` still holds the hand-made package of 16 December (`calibration-2025-01/`) and the resource files; package 1 as loaded, with the load log and the values before the load, is in `package1-load-20261223/`.
- Hand-made package (the reference): `space-ecal/internal/phase14-calib/handover/package-csl/README.md`; decisions EC-U-419 (prepare, do not load), EC-U-431, EC-U-432.

</details>

</div>
