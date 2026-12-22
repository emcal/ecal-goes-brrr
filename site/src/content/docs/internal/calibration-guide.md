---
title: "Calibration: how to run it"
description: "For a calibrator: how to make new ECAL crystal gains, FCAL lead-glass gains and the crystal energy curve for a GlueX run period (for example a 2026 run) with the program's scripts, by hand, step by step: where everything is, what to change, what each check must show, and where hand work is still needed."
tableOfContents:
  maxHeadingLevel: 3
---

<div class="report">

This page is for a calibrator who wants to calibrate a run period, for example one of 2026, with the pipeline the ECAL program built and ran for 2025-01, and without the program's AI agents. It covers:
- where the scripts and inputs are;
- what to change for a new period;
- what to run, in which order;
- what each check must show;
- which stages still need farm commands written by hand.

Why the method works and what it gave for 2025-01: [Calibration](../calibration/). How the 2025-01 run went: [Calibration automation](../calibration-automation/).

:::caution[State on 22 December 2026]
The pipeline has run once, for 2025-01, operated by the program. Nobody outside the program has followed this page yet.
- The scripts carry the program's own folders and several 2025-01 run numbers. Step 2 says how to change them.
- Most farm stages after the reconstruction need task lines written by hand (step 11).
- Making a skim for a new period is not covered.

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
- **One copy of the calibration database** (an sqlite file), frozen for the whole pass, and its sha256.
- **On the workstation:** Python 3 with `uv` (the commands below use `uv run --with ...`), and a folder at the path `/data/halld-goes-brrr/ecal`. It can be a link to any folder; step 2 says why.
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
<tr><td>The kit (readable by all farm users; <code>MD5SUMS</code> and a README inside)</td><td><code>$ECAL/give-back/calibration-kit/</code></td></tr>
<tr><td>Stage-by-stage commands with every option, as run for 2025-01</td><td><code>calibration-kit/runbook.md</code></td></tr>
<tr><td>Period file of 2025-01, the template for a new period</td><td><code>calibration-kit/periods/2025-01.yaml</code></td></tr>
<tr><td>A scripts folder in the layout the scripts check for: <code>scripts/ecal/</code> and <code>space-skim/parameters/</code>. The pipeline uses 664, 850, 851, 860, 862, 864, 1060, 1101-1104, 1127, 1172-1178, 1190-1198 and 1300-1337; the rest are earlier studies.</td><td><code>calibration-kit/tag/</code></td></tr>
<tr><td>Run guard that refuses nothing: the kit's <code>blind_guard.py</code>. The program's own guard is kept as <code>blind_guard_program.py</code>.</td><td><code>calibration-kit/tag/scripts/ecal/</code></td></tr>
<tr><td>Run list holding <code>0</code>, for the scripts' <code>BLIND=</code> lines</td><td><code>calibration-kit/blind-runs-none.txt</code></td></tr>
<tr><td>Check every job script passes before it is submitted</td><td><code>calibration-kit/check_job.sh</code></td></tr>
<tr><td>Finished output of 2025-01, to compare yours with</td><td><code>calibration-kit/package-1-example/</code></td></tr>
<tr><td>Container images: <code>halld-full.sif</code> for reconstruction, <code>ecal-train.sif</code> for the analysis lines (group <code>halld</code>)</td><td><code>$ECAL/image/</code></td></tr>
<tr><td>Reconstruction plugins built for <code>halld-full.sif</code></td><td><code>$ECAL/build/plugins-tiefix/</code></td></tr>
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
<tr><td>S4 block tables</td><td>per block and run range: the median ratio of measured to expected energy at two energies, fitted in 10 passes, then one gain per block</td><td>farm, then workstation</td><td>recovery test: the fit recovers a known block deviation within 1-2 sd of 1.0</td></tr>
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

On the farm:

```bash
MY=/work/halld/home/$USER/calib-2026/ecal
mkdir -p $MY/{inputs,internal,data,phase14,logs}
cp -a /work/halld/home/romanov/data-halld-goes-brrr/ecal/give-back/calibration-kit $MY/kit
cd $MY/kit && md5sum -c --quiet MD5SUMS                      # no output: every file intact
ln -s /work/halld/home/romanov/data-halld-goes-brrr/ecal/{image,build,pylib} $MY/
cp $MY/kit/blind-runs-none.txt $MY/
```

Copy the kit to your workstation too. The workstation steps (S3, S5, S7 and the score) read summaries pulled back from the farm; real event files stay on the farm.

### 2. Point the scripts at your folders

The scripts carry the program's folders as literal paths. Change them in your copy of `kit/tag` on the farm:

```bash
cd $MY/kit/tag/scripts/ecal
grep -rl 'romanov/data-halld-goes-brrr/skim/parameters/blind-runs.txt' . | xargs sed -i "s#/w/work/halld/home/romanov/data-halld-goes-brrr/skim/parameters/blind-runs.txt#$MY/blind-runs-none.txt#g"
grep -rl 'romanov/data-halld-goes-brrr/ecal' . | xargs sed -i "s#/w/work/halld/home/romanov/data-halld-goes-brrr/ecal#$MY#g; s#/work/halld/home/romanov/data-halld-goes-brrr/ecal#$MY#g"
grep -rl '/farm_out/romanov/' . | xargs sed -i "s#/farm_out/romanov/#/farm_out/$USER/#g"
```

- **Do not change `/data/halld-goes-brrr/ecal`.** Inside the containers it is where your farm folder is mounted (`-B $MY:/data/halld-goes-brrr/ecal`). On the workstation the scripts write their summaries there, so make that path a folder or a link.
- **Blind runs.** The program keeps 95 runs of 2025-01 unread for another study.
  - The kit's `blind_guard.py` refuses no run, and the lists hold only `0`.
  - The scripts stop on a missing or empty list, so keep those files in place.
- **2025-01 run numbers in the code.** These are literal and must be changed to your period's values:
  - the gain-change run `133526` (where the late gain set starts): in 1101, 1172, 1173, 1175, 1178, 1306, 1316, 1327 and 1330;
  - the range bounds `132194`, `132333` and `132467`: in 1173, 1178 and 1306;
  - the defaults of `1327_p15_score_a.py`: `--strata-bounds`, `--sizes`, `--level-ratio` and `--late-from`;
  - the defaults of `1172_p14_handover_gains.py`: `--calibtime` and `--bound`;
  - 8 chunks per run, in 1060 and 1062.

  To find every 2025-01 run number in the scripts the pipeline uses:

  ```bash
  grep -nE '\b13[123][0-9]{3}\b' 664* 85[01]* 86[024]* 1060* 110[1-4]* 1127* 117[2-8]* 119[058]* 13[0-3][0-9]_p15*
  ```

Then copy the tag to a new, unused name. `ls -d $MY/inputs/<tag>` must fail first, because `cp -a` into an existing folder nests the copy.

```bash
cp -a $MY/kit/tag $MY/inputs/scripts-2026a
```

### 3. Choose the runs and write the period file

Copy `periods/2025-01.yaml` to `periods/<period>.yaml` and fill it in.

- **Production runs.** From the run database (RCDB): the runs of the period whose `daq_run` starts with `PHYSICS`. For 2025-01, 1662 of the period's 2793 runs.
- **Run ranges (`ranges`, `tables.bounds`).**
  - Start from the gain sets in the database snapshot. For each run, take the newest assignment in `default` whose run range covers it:

    ```bash
    ccdb -c sqlite:///<snapshot>.sqlite vers /ECAL/gains
    ccdb -c sqlite:///<snapshot>.sqlite vers /FCAL/gains
    ```

  - Then split a long gain set into parts with similar event counts, so the gains can follow drifts inside it.
  - Each range needs enough fit runs to give a block 200 π⁰ entries and 50 Compton entries.
  - For 2025-01 there was one gain change (run 133526, `gain_change`), and the early gain set was split into three parts of equal event count, so four ranges with 22-25 fit runs each.
- **Fit runs and held-out runs.**
  - Pick the held-out runs by a rule written down before you look at any number, for example every run whose number ends in 7.
  - Held-out runs never enter a fit and are scored once.
  - 2025-01 used 97 fit runs and 13 held-out runs.
- **Canary runs.** Three fit runs spread over the period, reconstructed first to measure cost and memory. For 2025-01: 132284, 132426, 133548.
- **Glass curve.** On the login node, `1307_p15_glass_curve.py --db <sqlite> --calibtime "<time>" --run <run>` prints the curve in force (C, D, E0). Every later job refuses a database whose curve differs from these three numbers.
- **Skim tables and event counts.**
  - Write one line per run, `<evio file> p8-<run>`, into tables under `$MY/internal/`.
  - Write one file per run, `p8-<run>.count`, holding `p8-<run> <events in that file>`. The launcher stops on a run without its count.

<div class="tw">
<table>
<caption>The period file, key by key</caption>
<thead><tr><th>Key</th><th>What it holds</th></tr></thead>
<tbody>
<tr><td><code>calibration.database</code>, <code>calibtime</code>, <code>glass_curve</code></td><td>the sqlite snapshot (path under your farm folder), the calibration time every job reads, the glass curve C D E0 from 1307</td></tr>
<tr><td><code>reconstruction.tree</code>, <code>image</code>, <code>plugins_dir</code></td><td>the halld_recon build used. 2025-01: <code>r590-fix14sn</code>, which is 5.9.0 with the program's fixes and pull requests 1290 and 1292; image <code>halld-full.sif</code>; <code>build/plugins-tiefix</code></td></tr>
<tr><td><code>reconstruction.campaign</code>, <code>records_dir</code></td><td>folder names for this pass's reconstruction outputs and records</td></tr>
<tr><td><code>reconstruction.nproc</code>, <code>open_window</code></td><td>8 chunks per run; the reconstruction setting kept from the first pass</td></tr>
<tr><td><code>skim.tables</code>, <code>skim.counts</code></td><td>the skim tables and the folder of <code>.count</code> files, both relative to your farm folder</td></tr>
<tr><td><code>ranges</code>, <code>gain_change</code></td><td>first and last fit run of each range; the run where the database's gain set changes</td></tr>
<tr><td><code>blind_list</code></td><td>not read by the kit's guard; leave it</td></tr>
<tr><td><code>canary</code>, <code>fit_runs</code>, <code>heldout_runs</code></td><td>the run lists</td></tr>
<tr><td><code>tables.parts</code></td><td>the fit runs that make each range's table</td></tr>
<tr><td><code>tables.bounds</code></td><td>the runs each table applies to; the last range runs to the end of its gain set</td></tr>
<tr><td><code>tables.collapse_eref</code>, <code>level_target_MeV</code>, <code>glass_variant</code></td><td><code>mid</code>; 134.977; <code>CSL</code>. Keep them.</td></tr>
<tr><td><code>package.not_covered</code>, <code>last</code>, <code>curve_ranges</code>, <code>unmeasured_from</code></td><td>runs left out of the package; the last run of the late gain set; the run ranges of the crystal curve entries; where blocks without a point take their gain (the database)</td></tr>
</tbody>
</table>
</div>

Check the file:

```bash
uv run --with pyyaml python kit/tag/scripts/ecal/1300_p15_driver.py check --config periods/<period>.yaml
```

The check confirms that:
- the fit and held-out lists do not overlap;
- no run is in the blind list;
- the canary runs are fit runs;
- every run sits in exactly one range.

### 4. Reconstruct the canary runs (S1)

On the workstation, write the S1 inputs:

```bash
uv run --with pyyaml python kit/tag/scripts/ecal/1300_p15_driver.py s1 --config periods/<period>.yaml --set canary --scripts-tag scripts-2026a --out work/
```

This writes `s1-canary.runs` and `s1-canary.env`. The env file names the scripts as `/data/halld-goes-brrr/ecal/inputs/scripts-2026a/scripts/ecal`, which is the in-container path of the tag from step 2. Copy the two files to the farm, then run on the login node:

```bash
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

Repeat step 4 with `--set rest`.
- **With the feeder.** For 2025-01, `1308_p15_s1_feeder.py round` ran every 10 minutes from a local loop. It submits batches within the farm's request limits, puts the held-out runs first, stops at a core-hour limit you set, and stops the loop on a failed, killed or slow task.
- **By hand.** Submitting `1301 ... reco` yourself in batches gives none of these: watch the jobs and the core-hours yourself.

**Failures:**
- A chunk killed for memory makes its task `FAILED`. Rerun only those chunks with `ONLY_CHUNKS="c03 c05"`.
- A whole job killed for memory: rerun it at 36000M.

### 6. Extract the fit runs (S2)

For each fit run:

```
1060_brc_fit.py extract --run <run> --skim <records dir> --out <dir>
```

- Write these lines into a task file under `$MY`.
- Pack several runs into each array task, so that no task runs shorter than about 10 minutes.
- Submit through `1104_p15_line_submit.sh`. It first parses every task line inside the image, then refuses an array task expected to run under 600 s:

```bash
SV=scripts-2026a TASKS=<tasks file under $MY> OUTN=<output folder under $MY/phase14> LINE_SECONDS=<seconds of the shortest line> \
  PACK=<pack file under $MY> SCRIPT=1060_brc_fit.py \
  bash $MY/inputs/scripts-2026a/scripts/ecal/1104_p15_line_submit.sh --array=0-<n> -J ecal-extract --cpus-per-task=12 --mem=<M> --time=<h>
```

The task lines are written by hand: take the 2025-01 lines from `runbook.md` and change runs and paths.

### 7. Fit the block tables (S4)

One farm task for the period, with one line per run range, through `1104`:

```
1101_p14_calib.py refit --extract <S2 dir> --nonlin <factor file> --part <range> --part-bounds <first> <last> \
    --glass-curve <C D E0> --reselect 1 --reselect-keep-first --reselect-hold --out <dir>
```

- **Factor file.** It comes from `1302_p15_crystal_curve.py factor`. On a database whose crystal curve you keep, it is the identity.
- **What the fit does:**
  - 10 passes of per-block medians at two energy points;
  - one re-selection of the π⁰ pairs on corrected energies;
  - a block that loses its π⁰ point only through the re-selection keeps its first point and is held fixed.
- **Floors:** 200 π⁰ entries and 50 Compton entries per block. Blocks below the floors keep the gain in force.
- **Then** `1172_p14_handover_gains.py --collapse <tables> --eref mid --out <dir>` turns each block's two points into one gain.

**Check:**
- Run `1312_p15_recovery.py` on the extracts, with the halves balanced by `--split compton` (options `--nonlin`, `--part`, `--part-bounds`, `--curve`; see `--help`).
- The fit must recover a known block deviation within 1-2 sd of 1.0. The program measured 0.995 ± 0.011 on the August database copy.
- The fit's `converged` flag reads false on real data. It reports a step size and gates nothing.

### 8. Set the crystal level (S3)

1. `1101 nlhist` on the S4 tables makes the crystal π⁰ histograms. Run it as a line in the same farm task as step 7.
2. On the workstation, `1302_p15_crystal_curve.py level` sets one factor so that the crystal π⁰ peak sits at 134.977 MeV.

For 2025-01 the factor was 0.976498, from a peak of 138.23 MeV on 4.0 million pairs. The level moves positions only: it changed the crystal widths by +0.001 ± 0.001 point. Redo it after any change of the tables.

### 9. Make the glass gains (S5) and the package (S7)

1. Run `1190`, then `1198`, then `1195` with variant `CSL`. Together they remove the ring and square-band patterns from the glass tables and hold the glass level. Their options are in each script's `--help`, and their 2025-01 command lines are in the runbook (the driver's `g3w` stage, steps W4a-c).
2. `1178_p14_handover_package.py` writes the gains in the collaboration's formats, the README and `MANIFEST.sha256`.
3. `1302_p15_crystal_curve.py entry` writes the crystal curve file.
4. `1304_p15_unmeasured_gains.py` (farm; `--gains`, `--table`, `--db`, `--calibtime`, `--run`) gives blocks without a measurement the gain in force.
5. `1311_p15_package_sanity.py --package <dir> --ranges <file> --out <yaml>` counts unfitted blocks, gains outside 0.5-2 and blocks against the detector configuration.

Compare your sanity counts with `package-1-example/`. Write the package's md5 down before any scoring job: the score holds only for that exact package.

### 10. Closure and score (S8, S9)

**Closure:**
1. `1176_p14_db_patch_handover.py` (with `--run`, `--gains` and `--calibtime` given) loads the package into a copy of the database.
2. `1175_p14_handover_c2.slurm.sh` reconstructs a few fit runs per range from that copy.
3. `1177_p14_handover_c2_pair.py` compares the result shower by shower with the tables applied directly.

The standard: the core of the per-shower residual at 0.000%, and the tail of showers more than 1 MeV off stated. For 2025-01 the median residual was within 0.016%, the spread under 0.22%, and 98.9-99.4% of showers matched.

**Score:**
1. **Rules first.** Write down which lines decide and each line's limit before any job. For 2025-01:
   - deciding lines: the crystal Compton width, and the crystal and glass π⁰ width over position;
   - limits: 0.05 and 0.07 point.
2. **Tables.** `1306_p15_package_on_db.py` turns the constants in use and the new package into tables for the same reconstruction.
3. **Measure.** Run `1101 measure` for both, as two jobs: one on the fit runs and one on the held-out runs.
4. **Noise.** `1327_p15_score_a.py sigma0 --l1 <in use, fit runs> --l2p <new, fit runs> --runs <fit runs> --out <dir>` computes the noise from 400 sets of fit runs the size of the held-out set. Set `--sizes`, `--strata-bounds`, `--late-from` and `--level-ratio` for your period.
5. **Score.** `1327_p15_score_a.py score --l1 <in use, held-out> --l2p <new, held-out> --sigma0 <file> --sigma0-md5 <md5> --out <dir>` compares them.
6. **Read the result once.** Do not refit after reading it.

### 11. Where you will write commands by hand

The driver checks the period file you write, and writes the S1 run list and env file. The following stages have no driver step yet:

- **Farm task lines:** S2 extract, S4 refit and nlhist, closure, and the score's measure jobs.
- **The workstation chain S3-S7.** The driver's `g3w` stage composes it from a replay file of stored 2025-01 inputs, so on new inputs every path is written by hand.

In each case, copy the 2025-01 line from `runbook.md` and change runs and paths. Every task file goes through `1104_p15_line_submit.sh`, which runs the line check `1103_p15_line_preflight.sh` first.

## Loading the result

The package's `ccdb-add-commands.sh` holds one `ccdb add` per table and run range, all commented out:

1. Set `VARIATION` to a test variation.
2. Remove the `# ` of the lines to load.
3. Reconstruct one run from the test variation and compare it with the closure.
4. Only then load into `default`.

Things to know before loading:
- **A stale line.** Package 1's file also tells the reconstruction to set `ECAL:ENERGY_CORRECTION_TYPE=2`. That line is a leftover of an earlier package: the 2025-01 closure ran with the default correction type. Do not copy it into your package.
- **The crystal curve.** It is a single entry for the whole period today. Loading the new curve on some run ranges only leaves a scale step at their edges: for 2025-01, about 2.3%.
- **Simulation.** `mc` has no entries of its own in these tables, so simulation at the period's run numbers falls back to the new `default`. mcsmear also takes each crystal's threshold from `/ECAL/gains`.
- **ILRECO.** If ILRECO is used, its energy calibration on data follows the new gains. Refit it with `864_p8_energy_refit.py` and check it with 1333; the runbook has the commands.

## Farm rules that matter

- Account `halld`. Run every job script through `check_job.sh` before `sbatch`.
- No array task shorter than about 10 minutes. Pack short steps together; `1104` refuses shorter ones.
- Copy the database sqlite to node scratch in each task: about 1 400 jobs reading one file on `/work` ran 10 times slower.
- The login shell is tcsh. Run scripts with `bash` explicitly.
- Logs go to `/farm_out`, never to `/work`.
- A new scripts tag must have a new name.
- Some nodes ran tasks 10-200 times slower in December 2026. `1301_p15_s1.sh` and `1104_p15_line_submit.sh` exclude them by name. If a task runs late, compare its times with its siblings'.

<details>
<summary>For experts: sources</summary>

- Kit: `$ECAL/give-back/calibration-kit/`, copied 2026-12-22 from the program's workstation: `scripts/ecal/` as of that date, `space-ecal/phase15-pipeline/runbook.md` version 1, `periods/2025-01.yaml`, and package 1 (MANIFEST md5 21b2715c). It was tested on 22 December:
  - the driver's `check` and `s1` ran from the kit layout;
  - a copy with the step 2 changes passed `1301_p15_s1.sh ... reco --dry` on the login node: table, run guard, tag layout and imports, with nothing submitted.
- The run these instructions describe: expectation-53 (pipeline), -75 (level), -77 (package), -78 (closure) and -81 (score); decisions EC-D-449, EC-D-454, EC-D-457 and EC-D-472.
- What the driver lacks: the end of `runbook.md` ("What the driver still lacks").

</details>

</div>
