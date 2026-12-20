---
title: "Give-back: files, calibration database, code"
description: "Where each piece of the ECAL program's work goes in the collaboration: resource files, calibration database tables and entries, and halld_recon pull requests. Prepared; nothing loaded yet; the calibration is being rebuilt on the live database."
tableOfContents:
  maxHeadingLevel: 3
---

Updated 16 December 2026 by the forward calorimeter (ECAL) program. Every item below is prepared. Only the ILRECO part is in place (20 December 2026, see [HallD Recon Implementation Details](../give-back-ilreco/)): the four tables under `/ECAL/ilreco` in the collaboration's calibration database (CCDB) and its three files in `ECAL/ilreco/` of the resources area. Nothing else has been loaded or copied. The ECAL and FCAL calibrators decide what is loaded, and when.

:::note[Being rebuilt since 17 December]
The calibration constants below were made on the program's copy of the calibration database fixed in August, whose lead-glass energy curve differs from the live one. Since 17 December they are being rebuilt as a pipeline: the 2025-01 run period is reconstructed again on the live database, every constant refitted, and the result scored on the 13 held-out runs against this package. No held-out score of this package as it now stands exists yet.
:::

:::note[In short]
- **Code:** one optional plugin, `ilreco_ai`, on the halld_recon branch `ilreco_ai` (pushed 16 December; pull request not opened yet). A job that does not select it is unchanged.
- **Calibration of the 2025-01 run period:** crystal gains, lead-glass gains, lead-glass per-run scales (a candidate) and the crystal energy curve. New entries in four tables that exist today. No new table and no code change.
- **Resource files:** 9 files (21 MB) for two new folders, `ECAL/ilreco/` and `AI/ECAL/`. Only the plugin reads them.
- **Pick-up folder on the farm:** `/work/halld/home/romanov/data-halld-goes-brrr/ecal/give-back/` holds the constants, the load commands (all commented out), the resource files and their checksums.
:::

<details>
<summary>Terms used on this page</summary>

- **Gain:** one number per calorimeter block that turns its pulse integral into energy. Kept per run range in `/ECAL/gains` (crystals) and `/FCAL/gains` (lead glass).
- **Per-run scale:** one factor per run for a whole detector (`/FCAL/digi_scales`). It follows drifts between runs.
- **Energy curve (nonlinearity correction):** turns the summed cluster energy into the photon energy. The response is not exactly proportional to energy.
- **Variation:** a named branch of the calibration database. `default` is data; `mc` is simulation and falls back to `default` where it has no entry of its own.
- **Resource file:** a file too large for a table, kept under `$JANA_RESOURCE_DIR`. A small table with the same name holds its `URL_base`, `path` and `md5`, so a job can fetch it. Examples today: `/DIRC/LUT/<file>`, `/CCAL/profile_data/<file>`.
- **Tagged list, `DEFTAG`:** a factory can provide a second list of the same objects under a tag, for example `DECALShower:ILRECO`. `-PDEFTAG:DECALShower=ILRECO` makes every consumer in the job, `DNeutralShower` included, read that list.
- **Fit runs and held-out runs:** the calibration was fitted on 97 runs of 2025-01. Thirteen other runs (the held-out runs) never entered a fit and score the result.

</details>

## Pull requests (code)

* ILRECO and the shower networks as one plugin:
  * repository: `JeffersonLab/halld_recon`, branch `ilreco_ai`, commit `ed1e50e3e`
  * folder: `src/plugins/Utilities/ilreco_ai`, plus one line each in `Utilities/SConscript` and `Utilities/CMakeLists.txt`
  * adds `DECALShower:ILRECO` and `DFCALShower:ILRECO`: the island method of Ilya Larin's ilreco library (MIT licence, copied into the plugin), run on the crystal and glass grids and joined at their boundary
  * adds `DECALShower:AI` and `DFCALShower:AI`: attention networks that share each hit's energy among shower centres, written in plain C++ with no inference library
  * adds `DECALHit:BLOCKCORR` and `DFCALHit:BLOCKCORR`: a per-block hit correction from a table `/ECAL/blockcorr`. The calibration below does not need it
  * use: `hd_root -PPLUGINS=ilreco_ai -PDEFTAG:DECALShower=ILRECO -PDEFTAG:DFCALShower=ILRECO ...`; with `AI` in place of `ILRECO` for the default network
  * networks: `-PAI:NETWORK=<name>` picks one by name; `-PILRECO_AI:NETWORKS=<name>,<name>` runs more networks side by side, each as tag `AI_<name>`
  * without `DEFTAG`, the default showers and `DNeutralShower` are unchanged
  * state: pushed 16 December; pull request not opened. The branch starts from master of 9 December, before pull requests 1290 and 1292
  * builds: with SCons against the 5.9.0-based tree used for the 2025-01 data, and with the plugin's own `CMakeLists.txt` against an installed halld_recon. Master's own CMake did not configure on 9 December (20 errors in other parts of the tree)
  * checked against the code used in the studies, on 2000 simulated events per method:
    * ILRECO and the stitched network give the same showers, energies within 4 × 10⁻⁶
    * the other networks agree within 10⁻³
    * the C++ networks agree with PyTorch in double precision within 10⁻¹²
* Crystal energy curve code: `JeffersonLab/halld_recon` pull requests 1290 and 1292 (A. Somov, both merged 15 December). The calibration below is written for master after these two. No `ECAL:ENERGY_CORRECTION_TYPE` setting is needed.
* ilreco upstream (optional): `emcal/ilreco`, a one-line fix that also ends the chi-square position search on a tie. The copy in the plugin already has it.
* Proposals, not written:
  * crystal in-block share correction in `DECALShower_factory`: crystal Compton width −0.128 point in the program's own chain (13 held-out runs)
  * ECAL readout threshold in mcsmear (`halld_sim`): the data's threshold (about 17 MeV) has no counterpart in the simulation
  * per-particle block truth in HDGeant4 (for studies; the patch is in the program)

## Resource files

Destination: `$JANA_RESOURCE_DIR`, which is `/group/halld/www/halldweb/html/resources`, served at `https://halldweb.jlab.org/resources`.

- `ECAL/ilreco/` holds the three ILRECO files since 20 December 2026; `AI/` holds `AI/CPP/`.
- The folders and file names below are proposals. The branch reads whatever paths the plugin tables name.
- Pick-up: `give-back/resources/` on the farm, with `MD5SUMS`.

* ILRECO crystal shower profile:
  * file: `$JANA_RESOURCE_DIR/ECAL/ilreco/profile_pwo_v1.dat` (6 287 550 bytes, md5 `3d450a5d71e791970522f683acc2a36e`)
  * CCDB: `/ECAL/ilreco/profile_pwo_v1.dat` (`URL_base`, `path`, `md5`), named in `/ECAL/ilreco/config`, column `profile_pwo`
* ILRECO lead-glass shower profile:
  * file: `$JANA_RESOURCE_DIR/ECAL/ilreco/profile_lg_v1.dat` (6 287 550 bytes, md5 `a1bd44efb821251173745f5197d22ebf`)
  * CCDB: `/ECAL/ilreco/profile_lg_v1.dat`, named in `/ECAL/ilreco/config`, column `profile_lg`
* ILRECO energy calibration (fitted on simulated single photons):
  * file: `$JANA_RESOURCE_DIR/ECAL/ilreco/calib_sim_v1.txt` (5 760 bytes, md5 `4505ceb752cc653d73ec5fdf2f4ebecc`)
  * CCDB: `/ECAL/ilreco/calib_sim_v1.txt`, named in `/ECAL/ilreco/config`, column `calib`
* Stitched network, the default network (weights):
  * file: `$JANA_RESOURCE_DIR/AI/ECAL/ecal_stitched_v1.safetensors` (442 972 bytes, md5 `08828004517892c067003b30a10c1627`)
  * CCDB: `/AI/ECAL/ecal_stitched_v1.safetensors`, named in `/ECAL/ai/networks`, column `weights`
* Stitched network (energy calibration):
  * file: `$JANA_RESOURCE_DIR/AI/ECAL/ecal_stitched_calib_v1.txt` (5 241 bytes, md5 `d0a1dfa15ccf37ed798c0a00731a6e3c`)
  * CCDB: `/AI/ECAL/ecal_stitched_calib_v1.txt`, named in `/ECAL/ai/networks`, column `calib`
* One-detector network:
  * file: `$JANA_RESOURCE_DIR/AI/ECAL/ecal_onedet_v1.safetensors` (651 440 bytes, md5 `0a1415660b01852c0eae278696d1b223`)
  * CCDB: `/AI/ECAL/ecal_onedet_v1.safetensors`, named in `/ECAL/ai/networks`
* Picture network (one-detector network with a picture of each hit's surroundings):
  * file: `$JANA_RESOURCE_DIR/AI/ECAL/ecal_picture_v1.safetensors` (2 345 732 bytes, md5 `f753f107a5710323cedf9b4bfa1edc6f`)
  * CCDB: `/AI/ECAL/ecal_picture_v1.safetensors`, named in `/ECAL/ai/networks`
* Peeling network (one shower at a time):
  * file: `$JANA_RESOURCE_DIR/AI/ECAL/ecal_peel_v1.safetensors` (2 268 584 bytes, md5 `14adeb6c152d6dc236c85c1487c2db61`)
  * CCDB: `/AI/ECAL/ecal_peel_v1.safetensors`, named in `/ECAL/ai/networks`
* Peeling network for touching showers:
  * file: `$JANA_RESOURCE_DIR/AI/ECAL/ecal_peel_touching_v1.safetensors` (2 268 592 bytes, md5 `bfc28cf7195af408357b55693f4fec80`)
  * CCDB: `/AI/ECAL/ecal_peel_touching_v1.safetensors`, named in `/ECAL/ai/networks`

Notes on the files:
- Weights format: safetensors. It is an 8-byte header length, a JSON header, then raw little-endian float32. PyTorch writes it; a small dependency-free reader in the plugin reads it.
- The weights are the copies the plugin was checked with on 9 December. Whether they go out as `v1` or wait for the next training is open.
- On 2025-01 data no network beat ILRECO.
- The ILRECO and network energy calibrations come from simulation. Their level on data follows the data's hit energies, which the new gains change, so re-read their π⁰ and Compton level on one run after loading.

## Calibration database (CCDB)

### Default reconstruction, 2025-01 run period: new entries in existing tables

Pick-up: `give-back/calibration-2025-01/` on the farm. It holds `README.md`, `constants/`, `ccdb-add-commands.sh` (every command commented out, the variation left to fill in) and `MANIFEST.sha256`.

* Crystal energy curve:
  * CCDB: `/ECAL/E_correction_parms1`, two entries: runs 132194-132467 and 133526-133606
  * values: `0.965703448 0.116190843 -0.004576659 0.000351743`, which is 0.977881 × A. Somov's entry of 15 December
  * file: `constants/ECAL-E_correction_parms1/ecal-E_correction_parms1.txt`
  * effect on the 13 held-out runs: the crystal π⁰ sits at 134.88-135.04 MeV from 0.5 to 4 GeV (August database copy: 135.68 rising to 137.33 MeV); crystal Compton photons read 0.987 of their predicted energy (August copy: 1.018). Scored on 14 December with the earlier curve file (equal above 0.5 GeV within 0.04 MeV) against the reconstruction on the program's August database copy; the package as it now stands has not been scored
* Crystal block gains:
  * CCDB: `/ECAL/gains`, five entries: 132194-132333, 132334-132359, 132360-132397, 132398-132467, 133526-133606
  * files: `constants/ECAL-gains/ecal-gains-<runs>.txt`, 1600 values each
  * effect on the 13 held-out runs: crystal Compton relative width 3.11% → 2.11% (scored 14 December against the reconstruction on the August database copy, before the new glass gains and the late-run gain change)
* Lead-glass block gains:
  * CCDB: `/FCAL/gains`, the same five run ranges
  * files: `constants/FCAL-gains/fcal-gains-<runs>.txt`
  * effect on the 13 held-out runs: glass π⁰ relative width at 2-3 GeV 5.97% → 5.55%; glass Compton relative width −0.56 point (measured with the August glass energy curve; the live database's curve differs)
* Lead-glass per-run scales (a candidate, not counted as an accepted change; left out of the rebuild unless the calibrators ask for it):
  * CCDB: `/FCAL/digi_scales`, 192 entries, one per run. Only runs whose own entry comes from the 25 October 2026 pass
  * files: `constants/FCAL-digi_scales/fcal-digi_scales-<run>.txt`
  * form: new = old ÷ (1 + 0.74 c), with c the relative deviation of the run's present scale from its run-range mean. Today's scales move the glass π⁰ by 0.74 of that deviation, more than the real drift between runs
* Lead-glass energy curve `/FCAL/shower_calib_piecewise`: unchanged.
* Not covered: run 132468 and runs 132469-133525 and from 133607 on. They have other gain sets and no fit runs.

### Before loading (for the calibrators)

* Order: load into a test variation, reconstruct one run from it, then load into `default`.
* Late runs 133526-133606 (done 16 December): the live database has a newer crystal gain set for these runs (11 October) than the program's copy (August). The block factors were measured on August-gain showers, so the file's values for the 1431 measured blocks are already the absolute gains to load. October already carries part of the same correction, so dividing it by the factors would correct twice. The 169 blocks without a point (167 on the outer edge or next to the beam hole) now take the live October gain, so loading leaves them as they are today. The other nine gain entries equal the live sets.
  * not rebuilt against the 11 October set as first asked: dividing October by the factors would correct twice
  * limit: the 169 October values are not measured by the program, and no reading of the package includes them. The held-out scores (two of the 13 held-out runs are late runs), the glass and inner-ring readings and every closure saw these blocks at their August gains
* Which glass curve is in force: every glass number here was made with the 17 August glass curve. The live database reads an 11 October glass curve for every 2025-01 run. Measured on 4 fit runs with the same clusters (16 December), it keeps the number of glass showers, lifts every 45-150 MeV cluster to 0.15-0.5 GeV, and puts the glass π⁰ 2.5 MeV lower at 0.75-1.5 GeV. The package glass gains are right only with the August curve. The program's answer (17 December): the 2025-01 run period is reconstructed again on the live database and the glass gains refitted on the October curve. The 11 October crystal entry is read only with the old option 2 of the crystal correction, not by master's default.

  ![Left: in-time glass showers per GeV against shower energy, August curve from 50 MeV, October curve starting at 0.15 GeV, same total. Right: glass-glass pi0 peak against the lower photon's energy; August near 135 MeV, October about 2.5 MeV lower at 0.75-1.5 GeV.](../../../assets/give-back/GC-1-glass-curves.png)

* 17 lead-glass blocks change gain by +29% to +73%: FCAL channels 596, 836, 921, 972, 979, 1034, 1091, 1242, 1499, 1587, 2044, 2134, 2356, 2363, 2396, 2400, 2405. Look at each.
* Crystal pair at row 10, columns 31 and 30 (runs 132334-132397): its two energy points differ by +16.1% and −4.5%. Look at it.
* Inner glass ring (46-55 cm from the beam): the new glass gains lower its π⁰ at 2-3 GeV by about 0.3 MeV. On the held-out runs that widens its gap to the 65-85 cm ring from 0.93 to 1.23 MeV. Treat the inner-ring scale as uncorrected and re-check it after loading.
* Simulation: `mc` has no entry of its own in these tables, so simulation made at 2025-01 run numbers falls back to the new `default` gains and curve. mcsmear also sets each crystal's threshold from `/ECAL/gains`. Tell the simulation team.
* What one gain per block cannot hold: each crystal's correction differs by 1.5-1.75% rms between 2 GeV and 9 GeV photons. One gain per block costs 0.073 ± 0.011 point of crystal Compton width against the program's own two-point tables (2.035 → 2.108% on the 13 held-out runs, 6.8 standard deviations); the crystal π⁰ width loses 0.044 MeV at 0.5-0.75 GeV, falling to 0.005 MeV at 3-4 GeV; η → γγ is unchanged. Real, and small next to the package's own gain of 1.0 point.
  * optional step (16 December): `DECALShower:TWOPOINT` in the `ilreco_ai` plugin multiplies each crystal shower by the weighted per-block factor at its energy, from a new table `/ECAL/blockcorr_shower` (two points per block, relative to the gains, 1600 rows). On 4 fit runs it reproduces the program's chain shower by shower (median within 0.06%, spread 0.06-0.08% at 8-12 GeV against 0.6-0.7% for one gain per block). The tables are in the package as an optional piece; loading them is the calibrators' choice.

  ![Two spectra of measured over predicted photon energy for Compton photons in the crystals, 13 held-out runs: one gain per block, relative width 2.108%; two points per block, 2.035%.](../../../assets/give-back/TP-1-compton-one-vs-two.png)


### Plugin tables (new; read only by `ilreco_ai`)

* `/ECAL/ilreco/config`, 1 row:
  * `profile_pwo`, `profile_lg`, `calib`: resource paths of the three ILRECO files above
  * `stitching` = 2, `merge_radius` = 8.94
* `/ECAL/ai/config`, 1 row: `default_network` = the stitched network
* `/ECAL/ai/networks`, one row per network (5 rows):
  * columns: `name`, `type`, `weights`, `calib`, `assembly`, `shower_min`, `log_w0`, `xjoin_cm`, `time_rule`
  * names today are the program's code names: `oldxj4-mt` (stitched), `od4t` (one-detector), `vbpc` (picture), `vpeelbpe36` and `vpeelbpte36` (peeling)
* Resource entries: one table per file above, columns `URL_base`, `path`, `md5`
* Run range `0-` in `default`; simulation inherits them through `mc`.
* `/ECAL/blockcorr`: not needed. The new glass gains go into `/FCAL/gains`.
* All names were checked free in the live database snapshot of 14 December.
* In the program's own database copy the resource tables carry the bare file names (`/ECAL/ilreco/prof_pwo.dat`, `/ECAL/ai/od4t.safetensors`). The versioned names above are the proposal.

## Not given back

* Compton points from low-energy runs: too few events (estimate on the [low-energy Compton page](../low-energy-compton/)). Closed for 2025-01 and 2026-03.
* Crystal per-run scale correction: a candidate, not recommended until its π⁰ test is done photon by photon.
* Lead-glass curve candidates: measured, none taken.

<details>
<summary>For experts: sources</summary>

- Calibration package: `space-ecal/internal/phase14-calib/handover/package-csl/README.md` (the farm copy is `give-back/calibration-2025-01/`).
- Give-back plan and CCDB list: `space-ecal/phase14-calib/handover/give-back-plan.md` and `ccdb-changes.md`. Both are superseded in part: the glass gains and the crystal curve follow the package README.
- Plugin checks: `space-ecal/phase11-branch/checks.md`; draft pull-request text: `phase11-branch/pr.md`.
- Held-out scores: `phase14-calib/handover/expectation-34.md` (crystals), `glass-tilt/stage2/reading.md` (glass); inner ring: expectation-42.
- Decisions: EC-U-419 (prepare, do not load), EC-U-431 (new glass gains), EC-U-432 (crystal curve = 0.977881 × the 15 December entry), EC-D-445 (package review).

</details>
