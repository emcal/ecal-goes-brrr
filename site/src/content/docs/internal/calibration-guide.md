---
title: "Calibration: how to run it"
description: "For a calibrator: how to make new ECAL crystal gains, FCAL lead-glass gains and the crystal energy curve for a GlueX run period (for example a 2026 run) with the program's scripts, by hand, step by step: where everything is, what to change, what each check must show, and what is not covered yet."
tableOfContents:
  maxHeadingLevel: 3
---

<div class="report">

This page is for a calibrator who wants to calibrate a run period, for example one of 2026, with the pipeline the ECAL program built and ran for 2025-01, and without the program's AI agents. It covers:
- where the scripts and inputs are;
- what to change for a new period;
- what to run, in which order;
- what each check must show;
- what the program's scripts do not cover yet.

Why the method works and what it gave for 2025-01: [Calibration](../calibration/). How the 2025-01 run went: [Calibration automation](../calibration-automation/).

:::caution[State on 22 December 2026]
The pipeline has run once, for 2025-01, operated by the program. Nobody outside the program has followed this page yet.
- The setup and the task files were tested on 22 December, on 2025-01 and on a made-up 2026 period. No farm job was run from the kit.
- Making a skim for a new period is not covered.
- The scripts assume one change of the gain set inside the period (step 2).

Plan for a few days of a person's time on top of the farm time.
:::

## What you get

For each run range of the period, in the collaboration's text formats:

- `/ECAL/gains`: one gain for each of the 1600 crystal channels (lead tungstate, PbWO₄);
- `/FCAL/gains`: one gain for each of the 2800 lead-glass channels;
- `/ECAL/E_correction_parms1`: the crystal energy curve, which is the curve in force times one factor;
- a README, a `MANIFEST.sha256` of every file, and the `ccdb add` commands, all commented out.

Before anything is loaded, the new constants are scored once on held-out runs against the constants in use. The pipeline itself never writes to the calibration database.

**Two reactions with a known photon energy set the gains:**
- **Compton scattering, γp → γp.** The photon energy is predicted from the tagged beam energy and the recoil proton. It sets the crystal gains near the beam energy (8-11.6 GeV).
- **π⁰ → γγ.** The pair mass must equal the π⁰ mass, 134.977 MeV. It sets the gains near 1-3 GeV, in both detectors.

The η → γγ peak is only a check and never enters a fit.

## What you need

- A farm account that can submit to Slurm account `halld`, and the `ifarm` login nodes. You must be in group `halld` to read the container images.
- **Event data with a recoil proton and calorimeter photons.**
  - 2025-01 used a pre-selected skim made by a collaborator: a proton candidate and a calorimeter energy sum above 6 GeV, which keeps about 10% of the raw π⁰p events.
  - For a new period you need a similar skim. No procedure for making one is written here.
- **One copy of the calibration database** (an sqlite file), frozen for the whole pass, with its sha256 in a file beside it (`<file>.sqlite.sha256`).
- **On the workstation:** Python 3 with `uv` (the commands below use `uv run --with ...`) and a copy of the same database file.
- **About 1 GB on `/work`** for the copied software, plus the reconstruction outputs.
- **Farm time.** For 2025-01, about 4 870 core-hours in all:
  - the reconstruction pass, about 4 700 core-hours: 34 core-hours per million events, 110 runs;
  - everything after it, under 200.

## Where things are

`$ECAL` below is the program's farm folder, `/work/halld/home/romanov/data-halld-goes-brrr/ecal`. `$MY` is the folder you make for your period, for example `/work/halld/home/$USER/calib-2026/ecal`.

<div class="tw">
<table>
<caption>Files and folders on the farm</caption>
<thead><tr><th>What</th><th>Where</th></tr></thead>
<tbody>
<tr><td>The kit (group <code>halld</code>; <code>MD5SUMS</code> and a README inside)</td><td><code>$ECAL/give-back/calibration-kit/</code></td></tr>
<tr><td>Stage-by-stage commands with every option, as run for 2025-01</td><td><code>calibration-kit/runbook.md</code></td></tr>
<tr><td>Period file of 2025-01, the template for a new period</td><td><code>calibration-kit/periods/2025-01.yaml</code></td></tr>
<tr><td>A scripts folder in the layout the scripts check for: <code>scripts/ecal/</code> and <code>space-skim/parameters/</code>. The pipeline uses 664, 850, 851, 860, 862, 864, 1060-1062, 1070, 1101-1104, 1172-1178, 1190-1198 and 1300-1339; the rest are earlier studies.</td><td><code>calibration-kit/tag/</code></td></tr>
<tr><td>Setup script: puts your folders and your period's run numbers into the scripts</td><td><code>1338_p15_setup_period.py</code> in <code>calibration-kit/tag/scripts/ecal/</code></td></tr>
<tr><td>Task writer: farm task files, submit files and the workstation chain, from the period file</td><td><code>1339_p15_write_tasks.py</code>, same folder</td></tr>
<tr><td>Identity curve, identity table and placeholder tables the task lines name</td><td><code>calibration-kit/inputs-kit/</code></td></tr>
<tr><td>Task lines and build script as they ran for 2025-01</td><td><code>calibration-kit/examples-2025-01/</code></td></tr>
<tr><td>Run guard that refuses nothing: the kit's <code>blind_guard.py</code>. The program's own guard is kept as <code>blind_guard_program.py</code>.</td><td><code>calibration-kit/tag/scripts/ecal/</code></td></tr>
<tr><td>Run list holding <code>0</code>, for the scripts' <code>BLIND=</code> lines</td><td><code>calibration-kit/blind-runs-none.txt</code></td></tr>
<tr><td>Check every job script passes before it is submitted</td><td><code>calibration-kit/check_job.sh</code></td></tr>
<tr><td>Finished output of 2025-01, to compare yours with</td><td><code>calibration-kit/package-1-example/</code></td></tr>
<tr><td>Container images: <code>halld-full.sif</code> for reconstruction, <code>ecal-train.sif</code> for the analysis lines (group <code>halld</code>)</td><td><code>$ECAL/image/</code></td></tr>
<tr><td>The halld_recon build used, and its reconstruction plugin</td><td><code>$ECAL/src/r590-fix14sn/</code>, <code>$ECAL/build/plugins-tiefix/r590-fix14sn/</code></td></tr>
<tr><td>Python helpers the analysis lines import</td><td><code>$ECAL/pylib/</code></td></tr>
<tr><td>Skim tables of 2025-01, one line per run: <code>&lt;evio file&gt; p8-&lt;run&gt;</code></td><td><code>$ECAL/internal/p8-wide-{a,b,c,d}.table</code></td></tr>
<tr><td>Event counts of 2025-01, one file per run: <code>p8-&lt;run&gt;.count</code></td><td><code>$ECAL/data/p8w-count/counts/</code></td></tr>
<tr><td>Database snapshot used for 2025-01, sha256 beside it</td><td><code>$ECAL/inputs/ccdb-live/ccdb-2026-12-17.sqlite</code></td></tr>
<tr><td>Program repository. It is private and does not hold the Phase 15 scripts yet, so use the kit.</td><td><code>JeffersonLab/halld-goes-brrr</code>, <code>scripts/ecal/</code></td></tr>
</tbody>
</table>
</div>

## The stages at a glance

<div class="tw">
<table>
<caption>From a run period to a package of constants. Where the 2025-01 cost is not shown, the stage took minutes to an hour.</caption>
<thead><tr><th>Stage</th><th>What happens to the data</th><th>Where</th><th>Check before the next stage</th></tr></thead>
<tbody>
<tr><td>S0 inputs</td><td>period file: runs, run ranges, database snapshot, calibration time</td><td>workstation</td><td>driver <code>check</code> passes</td></tr>
<tr><td>S1 reconstruction</td><td>the collaboration's reconstruction of every fit and held-out run on the frozen database; records of photons, Compton events and π⁰ pairs</td><td>farm, about 4 700 core-hours</td><td>canary runs: cost, memory, events written, π⁰ peak per detector</td></tr>
<tr><td>S2 extract</td><td>per fit run: photons with their blocks, Compton rows, π⁰ pairs</td><td>farm</td><td>one file per fit run</td></tr>
<tr><td>S4 block tables</td><td>per block and run range: the median ratio of measured to expected energy at two energies, fitted in 10 passes, then one gain per block</td><td>farm, then workstation</td><td>recovery test: the share of a block's true deviation that the fit recovers is within 1-2 sd of 1.0</td></tr>
<tr><td>S3 crystal level</td><td>one factor on the crystal curve that puts the crystal π⁰ peak at 134.977 MeV</td><td>workstation</td><td>peak at the π⁰ mass</td></tr>
<tr><td>S5 glass gains</td><td>glass tables with ring and square patterns over the face removed; glass level held</td><td>workstation</td><td>pattern removed in the maps</td></tr>
<tr><td>S7 package</td><td>files in the collaboration's formats, README, checksums</td><td>workstation and farm</td><td>sanity counts</td></tr>
<tr><td>S8 closure</td><td>the package loaded into a database copy and reconstructed; compared shower by shower with the tables applied directly</td><td>farm</td><td>the core of the per-shower residual at 0.000%; the tail over 1 MeV stated</td></tr>
<tr><td>S9 score</td><td>new constants against the constants in use, on the held-out runs, by rules written before the job; read once</td><td>farm</td><td>no scored line worse than its limit</td></tr>
</tbody>
</table>
</div>

S3 comes after S4, because the level is set on the crystal π⁰ peak of the fitted tables. S6, an in-block share term, is a study and is not part of the package.

## Step by step

### 1. Make your folder and copy the kit

On the farm login node, in `bash`:

```bash
ECAL=/work/halld/home/romanov/data-halld-goes-brrr/ecal
MY=/work/halld/home/$USER/calib-2026/ecal
mkdir -p $MY/{inputs,internal,data,phase8,phase14,logs,jobs,src,build/plugins-tiefix} /farm_out/$USER/halld-goes-brrr/ecal
cp -a $ECAL/give-back/calibration-kit $MY/kit
cd $MY/kit && md5sum -c --quiet MD5SUMS        # no output: every file intact
ln -s $ECAL/image $MY/image
cp -a $ECAL/src/r590-fix14sn $MY/src/
cp -a $ECAL/build/plugins-tiefix/r590-fix14sn $MY/build/plugins-tiefix/
cp -a $ECAL/pylib $MY/
cp $MY/kit/blind-runs-none.txt $MY/
cp -a $MY/kit/inputs-kit $MY/inputs/kit
```

- **Copy the software, do not link it.** The jobs see your folder inside a container as `/data/halld-goes-brrr/ecal`, and a link to the program's folder leads nowhere there. Only the images are read from outside the container, so only they can be a link.
- **The log folder must exist.** Slurm drops a job without a message when its `/farm_out` folder is missing.
- **Database.** Put your snapshot under `$MY/inputs/`, for example `$MY/inputs/ccdb/ccdb-2026.sqlite`, and write its checksum: `sha256sum ccdb-2026.sqlite > ccdb-2026.sqlite.sha256`.

Copy the kit to your workstation too. The workstation steps read summaries pulled back from the farm; real event files stay on the farm.

### 2. Choose the runs and write the period file

Copy `periods/2025-01.yaml` to `<period>.yaml` and fill it in.

- **Production runs.** From the run database (RCDB): the runs of the period whose `daq_run` starts with `PHYSICS`. For 2025-01, 1662 of the period's 2793 runs.
- **Four run ranges, named `r0`, `r1`, `r2` and `late`.** The scripts know these four names only.
  - `late` starts at the run where the gain set changes (`gain_change`). `r0`, `r1` and `r2` split the fit runs before it into three groups with equal numbers of runs.
  - Find the gain sets in the snapshot; for each run, the newest assignment in `default` that covers it is in force:

    ```bash
    ccdb -c sqlite:///<snapshot>.sqlite vers /ECAL/gains
    ccdb -c sqlite:///<snapshot>.sqlite vers /FCAL/gains
    ```

  - A period without a gain change can use any run as `gain_change`, for example the first run of its last quarter. This case has not been tried.
  - A smaller change inside a range is handled later: the package is split wherever the gains in force change. For 2025-01, four ranges gave five sets of gains.
  - Each range needs enough fit runs to give a block 200 π⁰ entries and 50 Compton entries. For 2025-01, 22-25 fit runs per range.
- **Fit runs and held-out runs.**
  - Pick the held-out runs by a rule written down before you look at any number, for example every run whose number ends in 7. Each range needs at least one.
  - Held-out runs never enter a fit and are scored once.
  - 2025-01 used 97 fit runs and 13 held-out runs.
- **Canary runs.** Three fit runs spread over the period, reconstructed first to measure cost and memory. For 2025-01: 132284, 132426, 133548.
- **Glass curve.** `1307_p15_glass_curve.py --db <sqlite> --calibtime "<time>" --run <run>` prints the curve in force (C, D, E0).
- **Skim tables and event counts.**
  - Write one line per run, `<skim file> p8-<run>`, into tables under `$MY/internal/`. Name each skim file `<run>.<anything>`: the jobs read the run number from the first six characters.
  - Write one file per run, `p8-<run>.count`, holding `p8-<run> <events in that file>`. The launcher stops on a run without its count.

<div class="tw">
<table>
<caption>The period file, key by key</caption>
<thead><tr><th>Key</th><th>What it holds</th></tr></thead>
<tbody>
<tr><td><code>calibration.database</code>, <code>calibtime</code>, <code>glass_curve</code></td><td>the sqlite snapshot (path under your farm folder), the calibration time every job reads, the glass curve C D E0 from 1307</td></tr>
<tr><td><code>reconstruction.tree</code>, <code>image</code>, <code>plugins_dir</code></td><td>keep: <code>r590-fix14sn</code>, which is halld_recon 5.9.0 with the program's fixes and pull requests 1290 and 1292; <code>halld-full.sif</code>; <code>build/plugins-tiefix</code></td></tr>
<tr><td><code>reconstruction.campaign</code>, <code>records_dir</code></td><td>folder names for this pass's reconstruction outputs and records</td></tr>
<tr><td><code>reconstruction.nproc</code>, <code>open_window</code></td><td>keep: 8 chunks per run (the fit code requires 8), and the setting of the first pass</td></tr>
<tr><td><code>skim.tables</code>, <code>skim.counts</code></td><td>the skim tables and the folder of <code>.count</code> files, both relative to your farm folder</td></tr>
<tr><td><code>ranges</code>, <code>tables.parts</code></td><td>first and last fit run of each range; the same numbers in both</td></tr>
<tr><td><code>tables.bounds</code></td><td>the runs each table applies to; <code>late</code> starts at <code>gain_change</code> and runs to the end of its gain set</td></tr>
<tr><td><code>gain_change</code></td><td>the first run of the last gain set</td></tr>
<tr><td><code>canary</code>, <code>fit_runs</code>, <code>heldout_runs</code></td><td>the run lists</td></tr>
<tr><td><code>tables.collapse_eref</code>, <code>level_target_MeV</code>, <code>glass_variant</code></td><td>keep: <code>mid</code>; 134.977; <code>CSL</code></td></tr>
<tr><td><code>package.not_covered</code>, <code>last</code>, <code>curve_ranges</code></td><td>sets of gains left out of the package (step 8 prints the names; start with <code>[]</code>); the last run of the package; the run ranges of the crystal curve entries</td></tr>
<tr><td><code>blind_list</code>, <code>package.unmeasured_from</code></td><td>not read; leave them</td></tr>
</tbody>
</table>
</div>

### 3. Set up the scripts for your period

The program's scripts carry its own folders and the 2025-01 run numbers, and they refuse any other run. `1338` replaces both in your copy. On the login node:

```bash
cp -a $MY/kit/tag $MY/inputs/scripts-2026a
python3 $MY/kit/tag/scripts/ecal/1338_p15_setup_period.py --config <period>.yaml --my $MY --tag $MY/inputs/scripts-2026a
python3 $MY/inputs/scripts-2026a/scripts/ecal/1300_p15_driver.py check --config <period>.yaml
```

- **`1338` stops and writes nothing** when the ranges do not fit step 2, or when a script does not look as expected.
- It then lists the 2025-01 run numbers that remain. They are defaults that the written commands override, and examples in comments.
- **`1300 check`** confirms that the fit and held-out lists do not overlap, that the canary runs are fit runs, and that every run sits in exactly one range.
- **After a change of the period file,** copy the tag again under a new name and set that one up. Jobs may still be reading the old one.
- **Blind runs.** The program keeps 95 runs of 2025-01 unread for another study. The kit's guard refuses no run and its lists hold only `0`. The scripts stop on a missing list, so leave those files in place.

Set up the workstation copy the same way, with the same `--my` value and `--tag <kit>/tag`.

### 4. Reconstruct the canary runs (S1)

On the login node:

```bash
cd $MY/jobs
python3 $MY/inputs/scripts-2026a/scripts/ecal/1300_p15_driver.py s1 --config <period>.yaml --set canary --scripts-tag scripts-2026a --out .
bash $MY/inputs/scripts-2026a/scripts/ecal/1301_p15_s1.sh s1-canary.env s1-canary.runs reco --dry   # checks only: prints the sbatch line
bash $MY/inputs/scripts-2026a/scripts/ecal/1301_p15_s1.sh s1-canary.env s1-canary.runs reco         # reconstruction array: 8 CPUs, 24000M (28000M late runs), 10 h
bash $MY/inputs/scripts-2026a/scripts/ecal/1301_p15_s1.sh s1-canary.env s1-canary.runs records      # when every run shows DONE: records, five runs per task
bash $MY/inputs/scripts-2026a/scripts/ecal/1301_p15_s1.sh s1-canary.env s1-canary.runs status       # one line per run
```

**What `--dry` checks before anything is submitted:**
- the run list, against the run guard;
- every run's skim file and event count;
- the tag's layout;
- that the scripts import inside the image.

**Check after the canary:**
- core-hours per million events (2025-01: 34);
- peak memory per chunk;
- events written against events asked;
- the π⁰ peak in each detector.

Then size the whole pass against your budget.

### 5. Reconstruct the other runs (S1)

Repeat step 4 with `--set rest`. Split the run list into batches, one `.runs` file each, and give every batch its own `SET` name in a copy of the env file. Watch the jobs and the core-hours yourself.

For 2025-01 a feeder script (`1308_p15_s1_feeder.py`) submitted the batches. It is written around that period's runs and budget, so do not use it as it is.

**Failures:**
- A chunk killed for memory makes its task `FAILED`. Rerun only those chunks with `ONLY_CHUNKS="c03 c05"`.
- A whole job killed for memory: rerun it at 36000M.

### 6. Extract, fit and test (S2, S4)

Write the task files, then submit them one step at a time:

```bash
cd $MY
python3 inputs/scripts-2026a/scripts/ecal/1339_p15_write_tasks.py fit --config <period>.yaml --tag scripts-2026a --out jobs/cal-<period>
bash jobs/cal-<period>/submit-fit.sh extract      # when every fit run has its records
bash jobs/cal-<period>/submit-fit.sh fit          # when every extract is written
```

- `<period>` in the folder name is the `period` value of the period file.
- **`extract`** writes, for each fit run, the photons with their blocks, the Compton rows and the π⁰ pairs. 97 runs took about 15 minutes.
- **`fit`** submits two jobs:
  - the block tables of the four ranges and the crystal π⁰ histograms (42 minutes for 2025-01);
  - the recovery test (about 10 minutes).
- Before each submit, every task line is parsed inside the image, and a task expected to run under 10 minutes is refused.

**What the fit does:**
- 10 passes of per-block medians at two energy points;
- one re-selection of the π⁰ pairs on corrected energies;
- a block that loses its π⁰ point only through the re-selection keeps its first point and is held fixed;
- blocks below 200 π⁰ or 50 Compton entries keep the gain in force.

**Check:**
- The recovery test fits odd-numbered runs and scores even-numbered runs. It measures the share of each block's true deviation that the fit recovers, which must be within 1-2 sd of 1.0. The program measured 0.995 ± 0.011 on the August database copy.
- The fit's `converged` flag reads false on real data. It reports a step size and gates nothing.

### 7. Pull the fit to the workstation

Copy `$MY/phase14/cal-<period>-fit/` (folders `tables/` and `hist/`) to the workstation, for example with `rsync -a`.

### 8. Level, gains, glass and package (S3-S7)

On the workstation, one command writes the chain and one runs it:

```bash
uv run --with pyyaml python <kit>/tag/scripts/ecal/1339_p15_write_tasks.py chain --config <period>.yaml --db <snapshot>.sqlite --factor <kit>/inputs-kit/identity-curve.txt --from-farm <pulled fit folder> --out package-work
bash package-work/s3-s7.sh
```

It takes a few minutes and stops at the first step that fails, with the end of that step's log. In order:

1. **Crystal level.** One factor on the crystal curve in force puts the crystal π⁰ peak at 134.977 MeV. For 2025-01: 0.976498, from a peak of 138.23 MeV on 4.0 million pairs.
2. **One gain per block** from the two energy points, for every set of gains in force. The chain prints the names of these sets. Put the ones you do not want in `package.not_covered`, then write and run the chain again into a new folder.
3. **Glass gains.** Ring and square-band patterns are removed and the glass level is held.
4. **Package.** The gains and the crystal curve in the collaboration's formats, `ccdb-add-commands.sh` and `MANIFEST.sha256`. A README is yours to write.
5. **Counts.** `sanity.yaml` holds the unfitted blocks and the gains outside 0.5-2. Compare it with the 2025-01 package in `package-1-example/`.
6. **`on-db/`,** the package as tables for the closure and the score.

Write down the MANIFEST md5 printed at the end. The score holds only for that exact package.

### 9. Closure (S8)

Copy `package-work/on-db/` to `$MY/phase14/cal-<period>-package/on-db/`. Then on the login node:

```bash
cd $MY
python3 inputs/scripts-2026a/scripts/ecal/1339_p15_write_tasks.py score --config <period>.yaml --tag scripts-2026a --ranges phase14/cal-<period>-package/on-db/ranges.txt --level <level from step 8> --farm $MY --out jobs/cal-<period>
bash jobs/cal-<period>/submit-score.sh closure
```

The job takes one fit run per set of gains, loads the package into a copy of the database, reconstructs 8000 events, and compares them shower by shower with the tables applied directly. Read `phase14/cal-<period>-closure/c2-<run>.yaml`.

The standard: the core of the per-shower residual at 0.000%, and the tail of showers more than 1 MeV off stated. For 2025-01 the median residual was within 0.016%, the spread under 0.22%, and 98.9-99.4% of showers matched. Do not score a package that has not closed.

### 10. Score (S9)

1. **Rules first.** Write down which lines decide and each line's limit before any job. For 2025-01:
   - deciding lines: the crystal Compton width, and the crystal and glass π⁰ width over position;
   - limits: 0.05 and 0.07 point.
2. **Fit runs.** `bash jobs/cal-<period>/submit-score.sh measure-fit` measures the constants in force and the new ones on the fit runs.
3. **Noise.** Pull `phase14/cal-<period>-score/` to the workstation and run the first command of `score-workstation.txt`. It draws 400 sets of fit runs the size of the held-out set.
4. **Held-out runs.** `submit-score.sh measure-heldout`, then the second command of `score-workstation.txt`.
5. **Read the result once.** Do not refit after reading it.

## Loading the result

The package's `ccdb-add-commands.sh` holds one `ccdb add` per table and run range, all commented out:

1. Set `VARIATION` to a test variation.
2. Remove the `# ` of the lines to load.
3. Reconstruct one run from the test variation and compare it with the closure.
4. Only then load into `default`.

For 2025-01 (loaded 23 December 2026) the program used a script in place of steps 1-4: it saves the values in force, adds the entries, reads each one back and checks runs outside the ranges. It was run on a copy of the database first. It is written for package 1's ranges: `$ECAL/give-back/package1-load-20261223/load_package1.sh`.

Things to know before loading:
- **A stale line.** Package 1's file also tells the reconstruction to set `ECAL:ENERGY_CORRECTION_TYPE=2`. That line is a leftover of an earlier package: the 2025-01 closure ran with the default correction type. Do not copy it into your package.
- **The crystal curve.** The database's default is a single entry for all runs. Loading a new curve on some run ranges only leaves a scale step at their edges: for 2025-01, about 2.3%.
- **Simulation.** Where `mc` has no entry of its own, simulation at the period's run numbers falls back to the new `default`. For 2025-01 the curve in force before the load was first copied into `mc` for the same run ranges, so simulation kept it. mcsmear also takes each crystal's threshold from `/ECAL/gains`.
- **ILRECO.** If ILRECO is used, its energy calibration on data follows the new gains. Refit it with `864_p8_energy_refit.py` and check it with 1333; the runbook has the commands.

## Farm rules that matter

- Account `halld`. Run every job script through `check_job.sh` before `sbatch`.
- No array task shorter than about 10 minutes. Pack short steps together; `1104` refuses shorter ones.
- The jobs copy the database file to node scratch. Keep that in anything you add: about 1 400 jobs reading one file on `/work` ran 10 times slower.
- The login shell is tcsh. Start `bash` before you paste the commands of this page.
- Logs go to `/farm_out`, never to `/work`.
- A new scripts tag must have a new name.
- Some nodes ran tasks 10-200 times slower in December 2026. `1301_p15_s1.sh` and `1104_p15_line_submit.sh` exclude them by name. If a task runs late, compare its times with its siblings'.

<details>
<summary>For experts: sources</summary>

- Kit: `$ECAL/give-back/calibration-kit/`, second build of 2026-12-22 (882 files), made by `1340_p15_build_kit.sh` from `scripts/ecal/` as of that date, `runbook.md` version 1, `periods/2025-01.yaml` and package 1 (MANIFEST md5 21b2715c).
- Tests of 22 December, with no job submitted:
  - for 2025-01, `1339` writes the same fit, recovery and held-out lines for the new constants as the jobs that ran, apart from folder names;
  - for 2025-01, the workstation chain gives the ten gain files of package 1 byte for byte, and the same four curve numbers;
  - for a made-up period with every run number shifted by 10 000, steps 1-4 passed on the login node up to `reco --dry`, and the fit, recovery and held-out lines passed the parse check.
- Not tested: a reconstruction or fit job from a kit copy, the closure and score jobs as `1339` writes them, and a period without a gain change.
- For 2025-01 the score compared package 1 with an earlier hand-made package. `1339` compares with the constants in force in the database.
- The run these instructions describe: expectation-53 (pipeline), -75 (level), -77 (package), -78 (closure) and -81 (score); decisions EC-D-449, EC-D-454, EC-D-457 and EC-D-472.

</details>

</div>
