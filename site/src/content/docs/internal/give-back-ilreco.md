---
title: "Give-back: ILRECO alone"
description: "The ILRECO shower reconstruction offered to the collaboration on its own, from current halld_recon master: the branch, its build-file lines, the new calibration database tables and resource files, how to test it, and what stays for later. Prepared; nothing pushed or loaded."
tableOfContents:
  maxHeadingLevel: 3
---

:::danger[Hall D internal]
Hall D internal. Do not share outside the collaboration. Real data of the GlueX 2025-01 run period.
:::

Prepared 20 December 2026 by the forward calorimeter (ECAL) program. This page covers ILRECO only: no shower network, no detector calibration. The branch is local and uncommitted, waiting for review. Nothing has been pushed to GitHub, loaded into the collaboration's calibration database (CCDB) or copied into the resources area. The full package with the networks and the calibrations is on [Give-back: files, CCDB, code](../give-back/).

:::note[In short]
- **Code:** one optional plugin, `ilreco`, in `src/plugins/Utilities/ilreco` of `JeffersonLab/halld_recon`, on a local branch `ilreco` made from master at `3999b4275`. It touches two build files with 4 lines and adds 14 files. It clusters the pulses in time slices and asks for no beam-bunch time, so `DEFTAG` gives the same lists as reading them by tag. A job that does not select it is unchanged.
- **Calibration database:** one new folder `/ECAL/ilreco` with four one-row tables: the settings table `/ECAL/ilreco/config` and three resource entries.
- **Resource files:** three files (12.6 MB) for a new folder `ECAL/ilreco/` of the resources area.
- **Tested:** before time slices, the plugin gave the same showers as the ILRECO part of the earlier `ilreco_ai` plugin, to the last printed digit. Time slices change the choice of hits by design; they were then measured against that first version on two blocks of 20 000 events ([below](#after-time-slices)).
:::

<details>
<summary>Terms used on this page</summary>

- **Shower:** the reconstructed photon (or electron) in a calorimeter: energy, position on the face, time. Built from the energies of neighbouring blocks.
- **ECAL and FCAL:** the forward calorimeter of GlueX is lead glass (FCAL, 59 × 59 grid) with an insert of lead-tungstate crystals near the beam (ECAL, 40 × 40 grid).
- **Tagged list, `DEFTAG`:** a factory can provide a second list of the same objects under a tag, here `DECALShower:ILRECO` and `DFCALShower:ILRECO`. `-PDEFTAG:DECALShower=ILRECO` makes every consumer in the job, `DNeutralShower` included, read that list.
- **Resource file:** a file too large for a table, kept under `$JANA_RESOURCE_DIR`. A small table with the same name holds its `URL_base`, `path` and `md5`, so a job can fetch it. Existing examples: `/DIRC/LUT/<file>`, `/CDC/dedx_theta/<file>`.
- **Shower profile:** the mean fraction of a shower's energy that a block receives at each offset from the shower's centre. ILRECO fits positions with it and shares the energy of a block between two nearby showers with it.
- **Stitching:** a photon near the crystal–glass border leaves energy in both grids. ILRECO reconstructs the two grids separately; stitching joins a crystal shower and a glass shower closer than 8.94 cm on the glass face into one shower.
- **Development run:** a run of the 2025-01 run period that the program uses for tests; the held-out runs are kept for the final scores and are not used here.

</details>

## The pull request

The pull request to `JeffersonLab/halld_recon` opens with what it needs outside the code, ahead of the code:

:::caution[ILRECO adds CCDB records and resource files]
- **CCDB:** a new folder `/ECAL/ilreco` with four new one-row tables (`/ECAL/ilreco/config` and three resource entries), run range `0-`, variation `default`. No existing table changes. [Tables and load commands](#calibration-database-ccdb).
- **Resource files:** a new folder `ECAL/ilreco/` under `$JANA_RESOURCE_DIR` with three files, 12.6 MB. [Files and md5](#resource-files).
- Jobs that do not load the plugin read none of these. A job that loads it for a run without `/ECAL/ilreco/config`, and without `-PILRECO:PROFILE_DIR` and `-PILRECO:CALIB`, stops with an error that names the table.
:::

The pull request points to this page for the records and the tests, and to [ILRECO in halld_recon: pulses, time slices and the bunch](../ilreco-timing/) for the choice of hits. Its draft text is in the program's `space-ecal/ilreco-branch/PR.md`; nothing is opened before the user's word.

## What ILRECO is

ILRECO is the island method of shower reconstruction from Ilya Larin's library [ilreco](https://github.com/emcal/ilreco) (MIT licence), first written for the PrimEx HyCal calorimeter. Touching blocks form an island, local maxima above a seed threshold become peaks, block energies are shared between peaks with the shower profile, and each shower's position is fitted to the profile. The steps and how the program uses ILRECO are on the [ILRECO page](../../ilreco/).

The plugin runs ILRECO on the crystal grid with the crystal profile and on the glass grid with the glass profile, then stitches the two lists at the border. It turns each result into a standard `DECALShower` or `DFCALShower`, with:

- a cluster holding the shower's hits, which track matching reads as it reads the clusters of the default showers;
- an `ilreco::DShowerHitShares` holding the energy the shower takes from each block (one block can feed two showers).

Use:

```
hd_root -PPLUGINS=ilreco -PDEFTAG:DECALShower=ILRECO -PDEFTAG:DFCALShower=ILRECO ...
```

Without the two `DEFTAG` options the default showers, tracking and the RF bunch are unchanged, and analysis code reads the ILRECO lists by tag: the recommended use. With them every consumer, `DNeutralShower`, tracking and the bunch finder included, reads the ILRECO lists. A full reconstruction with them was run on the branch (3000 events): it completes and REST holds the ILRECO lists, but the RF bunch moves to pile-up bunches in part of the events, so this mode is not ready ([full chain with DEFTAG](../ilreco-timing/#full-chain-with-deftag)).

:::note[`DEFTAG` and the bunch time (found and fixed 20 December 2026)]
The first version of the plugin chose, per block, the pulse nearest the RF bunch time and took that time from `DEventRFBunch`. That factory matches tracks to calorimeter showers, and with `DEFTAG` those showers were ILRECO's own: the request looped back to ILRECO, JANA stopped it with "Encountered a cycle in the factory dependency graph!", and ILRECO caught the exception without a message. The plugin now cuts the pulses into time slices and reads no bunch time; with and without `DEFTAG` its lists are identical in 19 997 of 19 997 events, and gdb shows no exception through ILRECO. The whole study is on [ILRECO in halld_recon: pulses, time slices and the bunch](../ilreco-timing/).
:::

## Branch

* repository `JeffersonLab/halld_recon`, local branch `ilreco` from `origin/master` at `3999b4275` (fetched 20 December), not pushed
* taken from the plugin `ilreco_ai` (branch `ilreco_ai`, commit `ed1e50e3e`): the ILRECO part only. Left out: the networks and their weight reader, the per-block hit correction (`BLOCKCORR`), the per-block shower correction (`TWOPOINT`), and the plugin's own `CMakeLists.txt`
* the ilreco library is copied unchanged from `ilreco_ai` (`ilreco_c.inc`: ilreco.c of upstream commit `fdcd4a1` with one fix: the χ² position search also ends on a tie). It is compiled twice, once per material (`ilreco_pwo.c`, `ilreco_lg.c`), because the seed threshold scaling is a compile-time constant
* changes against master (16 files, 2718 lines added, none removed):

```
 src/plugins/Utilities/CMakeLists.txt            |    3 +
 src/plugins/Utilities/SConscript                |    1 +
 src/plugins/Utilities/ilreco/DIlrecoShower.h    |   39 +
 src/plugins/Utilities/ilreco/DShowerHitShares.h |   35 +
 src/plugins/Utilities/ilreco/ILRECO_LICENSE     |   21 +
 src/plugins/Utilities/ilreco/IlrecoFactories.cc |  420 +
 src/plugins/Utilities/ilreco/IlrecoFactories.h  |  113 +
 src/plugins/Utilities/ilreco/IlrecoGrid.cc      |   85 +
 src/plugins/Utilities/ilreco/IlrecoGrid.h       |   42 +
 src/plugins/Utilities/ilreco/README.md          |  135 +
 src/plugins/Utilities/ilreco/SConscript         |   11 +
 src/plugins/Utilities/ilreco/ilreco.h           |  139 +
 src/plugins/Utilities/ilreco/ilreco_c.inc       | 1628 +
 src/plugins/Utilities/ilreco/ilreco_lg.c        |   19 +
 src/plugins/Utilities/ilreco/ilreco_plugin.cc   |   21 +
 src/plugins/Utilities/ilreco/ilreco_pwo.c       |    6 +
```

### Build-file changes

* `src/plugins/Utilities/SConscript`: one line, `optdirs.extend(['ilreco'])`. Like `Pi0Finder` beside it, the plugin is optional: after the tree is built, run `scons -u install` in its folder
* `src/plugins/Utilities/CMakeLists.txt`: `ilreco` in the list of plugins, and `target_sources(ilreco PRIVATE ilreco/ilreco_pwo.c ilreco/ilreco_lg.c)`, because the list's loop compiles only `*.cc` files. **Not built yet:** no CMake build of the branch was run; only SCons was
* no new external dependency

## Calibration database (CCDB)

New folder `/ECAL/ilreco`, four tables of one row each, every column a `string`. Proposed run range: all runs (`0-`), variation `default`; the calibrators may narrow it to the runs with the crystal insert. A job reads these tables only when it loads the plugin.

| table | columns | row |
|---|---|---|
| `/ECAL/ilreco/config` | `profile_pwo` `profile_lg` `calib` `stitching` `merge_radius` | `/ECAL/ilreco/ecal_ilreco_profile_pwo_v1.dat` `/ECAL/ilreco/ecal_ilreco_profile_lg_v1.dat` `/ECAL/ilreco/ecal_ilreco_calib_sim_v1.txt` `2` `8.94` |
| `/ECAL/ilreco/ecal_ilreco_profile_pwo_v1.dat` | `URL_base` `path` `md5` | `https://halldweb.jlab.org/resources` `ECAL/ilreco/ecal_ilreco_profile_pwo_v1.dat` `3d450a5d71e791970522f683acc2a36e` |
| `/ECAL/ilreco/ecal_ilreco_profile_lg_v1.dat` | `URL_base` `path` `md5` | `https://halldweb.jlab.org/resources` `ECAL/ilreco/ecal_ilreco_profile_lg_v1.dat` `a1bd44efb821251173745f5197d22ebf` |
| `/ECAL/ilreco/ecal_ilreco_calib_sim_v1.txt` | `URL_base` `path` `md5` | `https://halldweb.jlab.org/resources` `ECAL/ilreco/ecal_ilreco_calib_sim_v1.txt` `4505ceb752cc653d73ec5fdf2f4ebecc` |

* `config` columns:
  * `profile_pwo`, `profile_lg`, `calib`: the names of the three resource tables; `calib` may be `none` (raw ilreco energies, see [ILRECO's energy calibration](#ilrecos-energy-calibration))
  * `stitching`: `0` two separate grids; `1` join a crystal and a glass shower closer than `merge_radius` on the glass face; `2` the same, with the joined energy taken from the block energies of both showers and calibrated once (the setting the program uses)
  * `merge_radius`: in cm
  * when a value is missing, the code takes `stitching` 1 and `merge_radius` 8.94
* load commands (the same for any database; nothing run on the collaboration's):

```
ccdb mkdir /ECAL/ilreco
ccdb mktbl /ECAL/ilreco/config -r 1 profile_pwo=string profile_lg=string calib=string stitching=string merge_radius=string "#ILRECO shower reconstruction (plugin ilreco)"
ccdb add /ECAL/ilreco/config -r 0- ilreco_config.txt
ccdb mktbl /ECAL/ilreco/<file> -r 1 URL_base=string path=string md5=string "#resource file of the ILRECO shower reconstruction"
ccdb add /ECAL/ilreco/<file> -r 0- resource_<file>.txt        # once per resource file
```

* the table files and a script that runs these commands and reads the tables back: `space-ecal/ilreco-branch/ccdb/` of the program (`load_ccdb.sh <connection>`; it has no default connection). It was run on a private copy of the collaboration's sqlite file only
* read without change: `/ECAL/bad_block` and `/FCAL/block_quality` (blocks left out), `ECAL/ecal_parms`, `FCAL/fcal_parms` and `FCAL/shower_timing_correction` (time corrections, as the default showers read them), and the ECAL and FCAL geometry
* not needed for ILRECO alone: `/ECAL/ai/config`, `/ECAL/ai/networks`, `/ECAL/blockcorr`, `/ECAL/blockcorr_shower`

## Resource files

Destination: `$JANA_RESOURCE_DIR/ECAL/ilreco/`. `$JANA_RESOURCE_DIR` is `/group/halld/www/halldweb/html/resources`, served at `https://halldweb.jlab.org/resources`; today it has no `ECAL` folder. Pick-up: `give-back/resources/ECAL/ilreco/` in the program's farm folder, with `MD5SUMS` (the same files as on the [full give-back page](../give-back/)).

| file | bytes | md5 | content |
|---|---|---|---|
| `ecal_ilreco_profile_pwo_v1.dat` | 6 287 550 | `3d450a5d71e791970522f683acc2a36e` | crystal shower profile: mean energy fraction and its variance per offset, 501 × 501 nodes 0.01 block apart (one triangle, 125 751 lines) |
| `ecal_ilreco_profile_lg_v1.dat` | 6 287 550 | `a1bd44efb821251173745f5197d22ebf` | lead-glass shower profile, same layout |
| `ecal_ilreco_calib_sim_v1.txt` | 5 760 | `4505ceb752cc653d73ec5fdf2f4ebecc` | ILRECO's energy response per grid: scale E_true/E_ilreco, relative energy resolution and position resolution against log E, 12 bins per grid, fitted on simulated single photons |

## JANA parameters

All optional, `-PILRECO:<name>=<value>`. A parameter given on the command line replaces the table's value.

| parameter | default | meaning |
|---|---|---|
| `CALIB` | the table's `calib` | energy calibration file; `none` for raw ilreco energies |
| `PROFILE_DIR` | the table's two profiles | folder holding `prof_pwo.dat` and `prof_lg.dat` |
| `STITCHING` | the table's value, else 1 | 0, 1 or 2 as in the table |
| `MERGE_RADIUS` | the table's value, else 8.94 | cm |
| `MIN_HIT_E` | 0.010 | block threshold, GeV |
| `TIME_WINDOW` | 10 | ns: a time slice takes, per block, the pulse nearest its seed within this |
| `SLICE_SEED_E` | 0.030 | GeV: a pulse above this starts a time slice |
| `STITCH_DT` | 10 | ns: a crystal and a glass shower merge only if their times differ by at most this |
| `TIME_CORRECTION` | 1 | 1: shower times corrected as the default showers' are (light path from the shower depth to the back of the block; FCAL energy polynomial), from the existing tables `ECAL/ecal_parms`, `FCAL/fcal_parms`, `FCAL/shower_timing_correction`; 0: energy-weighted hit time |
| `MIN_SHOWER_E` | 0 | GeV: showers below this, after stitching and calibration, are dropped (the default showers drop below 50 MeV) |

A job that selects ILRECO with no `/ECAL/ilreco/config` for its run, and without `PROFILE_DIR` and `CALIB`, stops with an error that names the table.

## How it was tested

These tests were made before time slices, with the first version of the plugin, which chose hits as `ilreco_ai` does. Time slices put a loop around the same clustering; where they hand ILRECO the same hits, the showers are identical to 17 digits (32 of 32 events, [after time slices](#after-time-slices)). The question: does the plugin, cut out of `ilreco_ai`, give the same showers as the ILRECO part of `ilreco_ai`? Both plugins ran on the same events of run 132404, a development run of the 2025-01 run period, single-threaded, on one halld_recon build. A small printer plugin wrote every ILRECO shower with its energy, position, time, block count, shape ratios, errors and the energy it takes from each block, to 17 significant digits. The printouts were then compared line by line.

![Two scatter plots, crystals and lead glass: shower energy from the plugin ilreco against the plugin ilreco_ai for 15 186 showers of 3000 events; every point lies on the line of equal energies, and the largest difference of every printed quantity is 0.](../../../assets/give-back-ilreco/IL-1-same-showers.png)

| events | halld_recon build | database | setting | showers | joined at the border | result |
|---|---|---|---|---|---|---|
| first 3000 of raw file 000 | the program's 5.9.0-based tree, in its container | collaboration sqlite of 18 November | files given, energy calibration on | 15 186 (7126 crystal, 8060 glass) | 205 | same, 0 differ |
| same | same | same | files given, energy calibration off | 15 010 on the 2960 events both jobs read | 205 | same, 0 differ |
| same | same | test copy with the four new tables | no ILRECO option: everything from `/ECAL/ilreco/config` | 15 186 | 205 | same as with the files given |
| 68 events of the π⁰-pair and two-photon skims of file 000 | same | collaboration sqlite | all three settings above | 454 (105 crystal, 349 glass) | 4 | same, 0 differ |
| same 68 | **master `3999b4275` with the branch**, built on a farm node with the collaboration's version set 7.10.0 | live collaboration database | files given, calibration on and off | 452 (105 crystal, 347 glass) | 4 | same, 0 differ |

* "same" means the two printouts hold the same lines. The empty record of event number 0 can come at another place in the file, and with an event limit two jobs can read slightly different events (40 of 3000 in one pair), so the lines are compared on the events both jobs read
* the energy calibration acts: with it off, crystal energies drop and glass energies rise (figure below)
* master does not build in the program's own container: master's trigger library needs RCDB 2.4.0, the container has 0.09.01. On the farm, in the collaboration's environment (SCons, g++ 11.5), the whole tree built with no failed target, and the plugin's build log has no warning. In the container (g++ 13) the plugin's own code gives no warning; the build passes a C++-only option to the two C files, which gives two `cc1` warnings
* 452 instead of 454 showers on master: not traced. Both the code (master against the 5.9.0-based tree) and the database (live against the copy of 18 November) differ. Both plugins agree within each build
* the scripts (build, runs, comparison, figures) are in the program's `space-ecal/ilreco-branch/scripts/`

### After time slices

Time slices change which hits ILRECO clusters, so the lists differ from `ilreco_ai` by design. On two blocks of 20 000 events of run 132404, in the dev container (master `3999b4275` with the branch, CCDB 2.5.0, collaboration sqlite of 18 November):

* `DEFTAG` and reading by tag give the same lists: 19 997 of 19 997 events, 226 712 showers;
* gdb `catch throw` on a `DEFTAG` job: no exception through ILRECO (19, all from reading the geometry XML);
* under a stand-in for the analysis's photon timing cut (±2.5 ns of the bunch plus a constant offset per detector), time slices keep 99.4% (crystals) and 99.3% (glass) of the energy that arrived with the event's bunch, against 94.6% and 97.7% for the first version, with 5.0% and 6.7% from other bunches against 4.2% and 6.0%; the π⁰ peak is unchanged;
* the lists are longer: 6.6 crystal and 4.7 glass showers per event against 2.5 and 2.7.
* **full chain:** A full reconstruction with `DEFTAG` (3000 events) runs to the end, and REST holds exactly the ILRECO lists. ILRECO shower times carry the island factories' time corrections (light path from the shower depth to the back of the block; FCAL energy polynomial) and agree with island times within 0.2 ns. **But `DEFTAG` is not ready:** the RF bunch differs from the default reconstruction in 271 of 2997 events (9.0%; 385 before the time correction). In 137 of them the default has no voting track and keeps its fallback bunch (within 2 ns of zero in 99%), while DEFTAG votes for a bunch more than 40 ns away in 72% of them, against 7% of the bunches in events where the two agree: tracks take times from out-of-time ILRECO showers. In 118 more, both vote and disagree. Read the lists by tag, `event->Get(list, "ILRECO")`, which leaves tracking, matching and the bunch unchanged. Details: [full chain with DEFTAG](../ilreco-timing/#full-chain-with-deftag).
* where time slices hand ILRECO the same hits as the first version, the showers are identical to 17 digits (32 of 32 events); over all events 96.4% of the first version's showers come back exactly.

Details and figures: [ILRECO in halld_recon: pulses, time slices and the bunch](../ilreco-timing/#time-slices-in-the-plugin).

## How to test it

1. Build the plugin in a halld_recon tree of the branch: after the tree, `scons -u install` in `src/plugins/Utilities/ilreco` (SCons; the CMake lines have not been built yet).
2. Without the database tables, give the files directly:

```
hd_root -PPLUGINS=ilreco -PDEFTAG:DECALShower=ILRECO -PDEFTAG:DFCALShower=ILRECO \
  -PILRECO:PROFILE_DIR=<folder with prof_pwo.dat and prof_lg.dat> \
  -PILRECO:CALIB=<path>/ecal_ilreco_calib_sim_v1.txt -PILRECO:STITCHING=2 -PILRECO:MERGE_RADIUS=8.94 <file.evio>
```

3. With the tables loaded into a test copy of the database: `JANA_CALIB_URL=sqlite:///<copy>` and `JANA_RESOURCE_DIR=<folder holding ECAL/ilreco/>`, and only the first line's options. A job reads an entry only if the entry was made before the job's calibration time (`JANA_CALIB_CONTEXT "calibtime=..."`), so a test copy may need its new entries dated back.
4. In analysis code, read the lists by tag (the same lists as with `DEFTAG`): `event->Get(ecal_showers, "ILRECO")` for `DECALShower` and `DFCALShower`; the energy each shower takes from each block: `shower->Get(shares)` with `std::vector<const ilreco::DShowerHitShares*> shares`.

## Left for later

* **The shower networks** (`DECALShower:AI`, `DFCALShower:AI`): their factories, the weight reader, the tables `/ECAL/ai/config` and `/ECAL/ai/networks`, and six weight and calibration files for `AI/ECAL/`. They stay on branch `ilreco_ai` and on the [full give-back page](../give-back/).
* **The calibrations:** crystal and lead-glass gains, per-run scales, the crystal energy curve, and the per-block corrections `BLOCKCORR` and `TWOPOINT` with their tables `/ECAL/blockcorr` and `/ECAL/blockcorr_shower`. They are being rebuilt on the live database ([Give-back](../give-back/); a calibration hand-over page is in preparation).
* **An output threshold for ILRECO showers:** with time slices most of the extra showers are small pile-up showers (57% below 0.1 GeV). The island factories drop showers below 50 MeV; `ILRECO:MIN_SHOWER_E` (off by default) does the same and would leave 4.7 crystal and 3.1 glass showers per event, dropping in-time photons below 50 MeV too. Whether to switch it on is open.
* **ILRECO as the default shower list (`DEFTAG`):** not ready; tracks vote for pile-up bunches through out-of-time ILRECO showers ([details](../ilreco-timing/#full-chain-with-deftag)).
* **The CMake build:** the CMake lines have not been built.
* **The pull request itself:** the branch is local. Opening it needs a commit and a push, done only on the user's word.

## ILRECO's energy calibration

The branch carries no detector calibration constants (gains, per-run scales, energy curves of the default showers, per-block corrections). ILRECO's own energy response, the third resource file, is part of ILRECO and goes with it: it turns ilreco's energy into the photon energy, the counterpart of the default showers' nonlinearity correction. `calib = none` (or `-PILRECO:CALIB=none`) switches it off.

![Two panels, crystals and lead glass: calibrated over raw ilreco energy against the raw energy for about 7000 showers each. Crystals: 1.21 below 0.2 GeV, falling to 1.02 at 8 GeV, median 1.087 above 0.5 GeV. Glass: 1.10 below 0.2 GeV, 0.98 at 0.7 GeV, 0.88 at 7 GeV, median 0.971 above 0.5 GeV.](../../../assets/give-back-ilreco/IL-2-energy-calibration.png)

The table multiplies each raw energy by the scale E_true/E_ilreco measured on simulated single photons. It raises crystal energies at every energy, by 21% below 0.2 GeV and by 2% at 8 GeV. It raises glass energies by up to 10% below 0.6 GeV and lowers them above, by 12% at 7 GeV. Without the table, ILRECO's energies carry these offsets. The showers' positions do not depend on it; only for joined showers, whose position is energy-weighted, it moves the position.
