<p align="center"><img src="logo/logo-512.png" alt="ecal goes brrr: calorimeter hits, an attention network, showers, photons and the pi0 they came from" width="256"></p>

# ecal goes brrr

Attention networks that reconstruct photon showers in the GlueX forward calorimeter of Hall D: the lead-tungstate
crystal insert (ECAL) and the lead-glass blocks around it (FCAL), read together as one hybrid calorimeter. This
repository lets you **train the networks**, export them for **halld_recon**, score them against the existing
reconstruction and ILRECO, and **make the same plots** as the program's reports. It also holds the **website** with
those reports: the simulation part, and the program's real-data pages marked Hall D internal.

It is the collaborator kit of the program *halld goes brrr*: the scripts are copies of the program's own, sorted into
steps, with the program's paths and bookkeeping taken out.

| folder | what |
|---|---|
| `kit/data/` | make training files from simulated events |
| `kit/nets/` | the network definitions (stitched, one-detector, local picture, peeling) |
| `kit/train/` | one trainer per network family, and the shower head |
| `kit/infer/` | run a trained network on files and write showers files; energy calibration |
| `kit/export/` | write the weights as `.safetensors` for the C++ plugin in halld_recon |
| `kit/score/` | the ruler: one table that scores every method the same way |
| `kit/plots/` | the comparison figures |
| `kit/calibration/` | the per-block energy calibration of the crystals and the glass (real data), and the plugin part that applies it |
| `kit/geometry/` | block positions and the acceptance map the ruler and the file makers read |
| `examples/smoke/` | three small simulated tasks and a script that runs the whole chain on a CPU |
| `simulation/` | the HDGeant4 patch and the halld_recon plugin that write the files the kit reads |
| `logo/` | the logo and the script that draws it |
| `site/` | the website (Astro, pages in Markdown), built by GitLab CI |

<!-- train:start -->
## Quick start

On the JLab farm (tcsh, no uv; astral.sh is blocked there, GitHub is not), install [uv](https://docs.astral.sh/uv/)
into `~/.local/bin` with one line:

```sh
mkdir -p ~/.local/bin && curl -LsSf https://github.com/astral-sh/uv/releases/latest/download/uv-x86_64-unknown-linux-gnu.tar.gz | tar xz -C ~/.local/bin --strip-components=1 && setenv PATH ~/.local/bin:$PATH
```

The `setenv` lasts for this login; add `setenv PATH ~/.local/bin:$PATH` to `~/.cshrc` for the next ones. Elsewhere,
the usual installer is `curl -LsSf https://astral.sh/uv/install.sh | sh`. uv brings Python and every package. From
the root of the repository:

```bash
uv sync
examples/smoke/run_smoke.sh
```

The first run downloads the Python packages (PyTorch is the big one) and two shower-profile tables of
[ilreco](https://github.com/emcal/ilreco) (12 MB, into `external/`). Then it runs every step of the chain on three
small simulated tasks (2000 events each, two photons per event) on the CPU, with two threads, in about a minute:
training files, a share network and its shower head trained for two epochs, the export for halld_recon, the showers
of the test task, the score table and the figures. Everything lands in `examples/smoke/out/`; the last line says
`SMOKE-DONE`. The network of the smoke run is trained for two epochs on 2000 events: it checks that the chain runs,
its numbers mean nothing.

## Input files

The kit works on **simulation task folders**, one folder per simulation job, sorted by campaign and sample:

```text
<campaign>/<sample>/t000/            task number: t000, t001, ...
    reco-image/ecal.root             the event record (tree "ecal")
    block_truth.txt.gz               who left how much energy in every block (or block_truth.txt)
    sample.json                      what was simulated (optional; read by nothing in the kit)
    DONE                             marks a finished task (kit/score/404_campaign_inputs.py looks for it)
```

**The task number decides the split everywhere in the kit:** last digit 0-7 training, 8 validation, 9 test. Keep it
when you simulate your own tasks.

- **The event record** `ecal.root` is written by the processor `hgb_ecal_dump` of the halld_recon plugin
  `hgb_ecal_reco` (source in `simulation/plugin-hgb_ecal_reco/`). Per event it holds the calorimeter hits
  (`hit_det` 1 = ECAL, 2 = FCAL, `hit_row`, `hit_col`, `hit_E`, `hit_t`, `hit_x`, `hit_y`, `hit_flag`), the showers of the
  reconstructions named in the job (`sh_*`, with the energy each shower takes from each hit, `lk_*`), the neutral
  showers of the default chain (`neu_*`) and, for simulation, the thrown particles (`thr_*`) and the truth at the
  calorimeter face (`tsh_*`, `thit_*`).
- **The block truth** is a side file written by HDGeant4 with the patch `simulation/HDGeant4-3.2.1-block-truth.patch`
  when the environment variable `HGB_BLOCK_TRUTH` names it. One line per block hit and particle:
  `run event det row column hit owner E_GeV Elg_GeV t_ns`, where `owner` is the thrown particle the energy descends
  from (the `DMCThrown` id downstream). It is what makes the true shares a network learns from.

## Step 1: simulation

The program simulates with the GlueX chain, one task folder per job:

1. generate events (a particle gun, or `genEtaRegge` for η decays) into `gen.hddm`;
2. run HDGeant4 3.2.1 built with the block-truth patch, with `HGB_BLOCK_TRUTH=<task>/block_truth.txt`;
3. run `mcsmear` (the program applies the ECAL readout threshold there, 20 MeV with a soft edge of 5.5 MeV);
4. reconstruct with `hd_root -PPLUGINS=hgb_ecal_reco -PNTHREADS=1 -Phgb_ecal_dump:OUTPUT=ecal.root
   -Phgb_ecal_dump:METHODS=default <smeared.hddm>` in `<task>/reco-image/`, with the calibration context
   `variation=mc` of the run you simulate;
5. gzip `block_truth.txt` and touch `DONE`.

Two parts of this chain are not ready-made here. The plugin `hgb_ecal_reco` is built out of tree against your
halld_recon with the collaboration's `SConstruct.plugin`, with ilreco's `src/ilreco/ilreco.c` copied beside it as
`ilreco_c.inc` and `ilreco.h` next to it (the program builds it inside its container; no build script is shipped). And
the soft ECAL threshold of step 3 comes from the program's own patches of `mcsmear`, which are not in this repository;
a stock `mcsmear` gives the collaboration's default threshold.

The program's networks were trained on about 1300 such tasks of 2000 events: single photons and photon pairs from a
gun (0.3-8 GeV, pairs up to 20 cm apart), π⁰, η → γγ, η → π⁰γγ and η → 3π⁰. If you are in the collaboration,
ask for the simulated campaign instead of simulating it again.

## Step 2: training files

Two file forms, one per network family (see the table in step 3). Each maker takes task folders and writes one `.npz`
per task, named `<campaign>-<sample>-<task>.npz`:

```bash
# the stitched network's form: 7 x 7 candidate cells per hit, true shares per cell
uv run python kit/data/301_make_training.py --out train-files/stitched <campaign>/*/t*

# the one-detector form (one-detector, picture and peeling networks): every hit, its photon parts
uv run python kit/data/343_make_onedet_training.py --out train-files/od <campaign>/*/t*
uv run python kit/data/343_make_onedet_training.py --pieces touching --out train-files/odt <campaign>/*/t*
```

`--pieces touching` makes the "touching labels" (a photon's hits are grouped by touching blocks instead of a radius
around its centre); two of the five networks use them.

### Mixed events

The program also trains on **mixed** tasks: the same simulated events with the hits of one random-trigger event laid
on (real background). A mixed task holds two records, `reco-image-mix/ecal.root` (mixed) and `reco-image/ecal.root`
(simulation alone); `--mixed-with reco-image/ecal.root` makes training files whose targets know which part of each
hit's energy came from the other event. The trainers then use `--mask-other`: the background energy carries no
training weight, so the network stays a general reconstruction. Random-trigger events are real data of the
collaboration and are not part of this repository.

## Step 3: training

### The network families

| network | network file | training files | trainer and its settings |
|---|---|---|---|
| stitched network (crystals and glass in one list, 4 cm border join) | `nets/310_ecal_net.py` | 301 | `train/311_train.py` |
| one-detector network (centres anywhere in the calorimeter), touching labels | `nets/344_onedet_net.py` | 343 `--pieces touching` | `train/345_train_onedet.py --radius-cm 25 --passes 2 --sum-weight 10` |
| picture + distance bias (a picture of each hit's neighbourhood) | `nets/361_w1_local_net.py` | 343 | `train/362_train_w1_local.py --radius-cm 25 --passes 2 --sum-weight 10 --bias --patch --patch-centre --bias-per-layer` |
| peeling (one photon at a time) | `train/386_train_peel_local.py` | 343 | `train/386_train_peel_local.py --sum-weight 1 --steal-weight 1 --states 2 --self-from-epoch 4` |
| peeling, touching labels | the same | 343 `--pieces touching` | the same |

Every trainer takes `--data <folder of training files>` (and `--extra-train <folder>` for folders whose files are all
training), `--out <run folder>`, `--seed`, and `--epochs`. With `--plateau` it trains until the validation loss stops
improving: the step size is cut to 0.3 of itself after 5 passes without a 0.1% gain, and training stops 10 passes
after the third cut; `--epochs` is then only an upper bound. The run folder gets `model.pt` (the best validation pass),
`checkpoint.pt` (resumable after every pass: rerun the same command), `config.json` and `train.log`, one line per pass:
the learning curve.

```bash
uv run python kit/train/345_train_onedet.py --data train-files/odt --out runs/od4t-s1 \
    --radius-cm 25 --passes 2 --sum-weight 10 --epochs 1000 --plateau --seed 1
```

On one A800 a pass over 2.4 million training events takes about 10 minutes for the stitched network; the program's
runs took 30 to 80 passes. `--hit-budget 1e7` builds batches by hit count, so that busy events fit in GPU memory.
Without a GPU the trainers run on the CPU (the smoke example does), far slower.

The one-detector, picture and peeling networks give each hit's energy to shower centres; a separate small network,
the **shower head**, turns each assembled shower into the photon's energy and position. Train it once per training
form (it learns from the true shares, so any share network can use it):

```bash
uv run python kit/train/346_train_shower_head.py --data train-files/odt --out runs/head-odt --epochs 20
```

**Fine-tuning on real photons (new, off by default).** The trainers 311, 345, 362 and 365 take `--real-term`: next to
the simulated events they then read files of real Compton-scattering photons (γp → γp), whose energy and direction
are known from the tagged beam photon and the recoil proton, and add a term that pulls the network's photon towards
that label (`train/1083_real_term.py`; `--real-weight`, `--real-cap`, `--real-head` for the share networks,
`--real-calib` for the stitched network). It needs `--mask-other`. The real files are made by the program's own
tools from recorded data and are not part of this kit; without `--real-term` the trainers run as before.

## Step 4: export

The C++ plugin `ilreco_ai` of halld_recon (branch `ilreco_ai`, folder `src/plugins/Utilities/ilreco_ai/`) runs these
networks inside the reconstruction with no extra library: it reads `.safetensors` weights with its own small reader.
Write them with:

| network | export | plugin type |
|---|---|---|
| stitched | `kit/export/313_export_weights.py --model <run>/model.pt --out net.safetensors` | `ecalnet` |
| one-detector | `kit/export/1012_export_onedet.py --model <run>/model.pt --head <head>/head.pt --out net.safetensors` | `onedet` |
| picture + distance bias | `kit/export/1014_export_local.py --model ... --head ... --out net.safetensors` | `local` |
| peeling | `kit/export/1015_export_peel.py --model ... --head ... --out net.safetensors` | `peel_local` |

With `--reference <training file> --ref-out <prefix>` the export also writes the inputs and the Python answers of the
first events, so the C++ side can be checked number by number. In a halld_recon job:

```bash
hd_root -PPLUGINS=ilreco_ai -PAI:WEIGHTS=net.safetensors -PAI:TYPE=onedet \
    -PDEFTAG:DECALShower=AI -PDEFTAG:DFCALShower=AI <file>
```

`DEFTAG` makes every later step (track matching, `DNeutralShower`, analyses) read the network's showers; see the
site page "Calorimeter objects in halld_recon". With `WEIGHTS` the plugin reads no database table; the energy
calibration of the stitched network is a separate file (`-PAI:CALIB=<file>.txt`, or `none` for uncorrected
energies). This command follows the plugin's parameters but was not run as part of this kit's checks.

## Step 5: score

The same network can be scored without halld_recon: the inference scripts run it on training files and write a
showers file per task in the form the ruler reads.

```bash
uv run python kit/infer/347_infer_onedet.py --model runs/od4t-s1/model.pt --head runs/head-odt/head.pt \
    --assembly plain --campaign <campaign> --out-name ai-od4t.root train-files/odt/*-t??9.npz
```

(`312_infer.py --assembly cohere+out+xjoin` for the stitched network, taking pairs of training file and task folder,
with `--calib` from `211_ilreco_calibrate.py` run on its uncalibrated showers of single-photon training tasks;
`371_infer_w1_local.py` for the picture network; `387_infer_peel_local.py` for the peeling networks.) Then list what to
score and run the ruler:

```bash
uv run python kit/score/404_campaign_inputs.py <campaign> --split test --offline AI-od4t=ai-od4t.root --out inputs.yaml
uv run python kit/score/400_score.py --inputs inputs.yaml --out table.yaml
```

`table.yaml` has one row per method, sample, region, energy bin and quantity (photons found, found once and right,
energy and position resolution and bias, pair separation, fake showers, π⁰ and η peak widths, ...), each with its
error and sample size. The regions are the crystal insert, the lead glass, the crystal-glass boundary, the inner edge
next to the beam hole, and the whole detector. Definitions: `kit/score/400_score.yaml`. The existing reconstruction
is scored from the same record (`ref-released`, and its neutral list `ref-released-neutral`).

## Step 6: plots

```bash
uv run python kit/plots/1017_compare_figures.py --table table.yaml --out figures --records pure \
    --method ref-released-neutral "existing reconstruction (neutral list)" --method AI-od4t "one-detector network"
uv run python kit/score/1018_common_subset.py --help      # resolution on the photons every method found right
uv run python kit/plots/1019_pair_separation.py --help    # what each method makes of a close pair
```

`1017` draws single photons, photon pairs and two-photon separation per region against energy (up to four methods;
method names in the table end in `-pure` or `-mixed`). `1018` makes the common-photon table (`--compared` the
methods whose right photons are intersected, `--also ""` for none more) and checks itself against the table;
`1019 extract` then `1019 plot` make the close-pair figures, with the same `--method` options as `1017`.
The peeling inference refuses test-split files (task number ending in 9) unless `--allow-test` is given: the program
kept them closed while it chose its designs.

## Step 7: block calibration

Every reconstruction method reads the same gain-calibrated hits, so a block whose gain is off by 2% is off by 2% in
every method. `kit/calibration/` corrects that once for all methods: a table with one energy scale per block,
s = E_measured / E_true, measured at two photon energies. The low point comes from π⁰ → γγ pairs near 2 GeV (pair
mass against the π⁰ mass); the high point comes from Compton scattering γp → γp near 9.5 GeV, where the tagged beam
photon and the recoil proton give the photon's energy to 0.1-0.2%. Between the two points the scale is linear in
log E. The results, real data of the 2025-01 run period, are on the website page "Block calibration of the forward
calorimeter" (Hall D internal).

| file | what it does |
|---|---|
| `1060_brc_fit.py` | `fit`: the two-point table from per-run extracts (per-block median iteration); `guard`: a block whose two points disagree by more than 15% keeps its π⁰ point alone. `extract` makes the per-run extracts from the program's reconstruction passes and needs program scripts that are not in this kit |
| `1070_fastcal.py` | the fast π⁰ calibration: all block scales in one robust least-squares fit of a stored pair table (seconds per round, no reconstruction pass); `toy` runs it on injected gains |
| `1065_brc_toy.py` | a toy of `1060`: injected gains in 3 × 3 showers, fitted back, block scatters before and after |
| `1067_blockcorr_ccdb.sh` | loads a table into a calibration database copy as `/ECAL/blockcorr` (5081 rows) |
| `1067_blockcorr_check.py` | checks that the plugin's corrected hits are the uncorrected ones divided by the table's scale |
| `plugin-ilreco_ai-blockcorr/` | the `BLOCKCORR` hit factories of the `ilreco_ai` plugin: `-PDEFTAG:DECALHit=BLOCKCORR -PDEFTAG:DFCALHit=BLOCKCORR` gives every method the corrected hits |
| `blind_guard.py` | refuses to open files of blind runs: set `BLIND_RUNS_FILE` to the list before reading real data of a period with a blind analysis (without it no run is blind) |

The table file has one line per block, `detector row col s_lo E_lo s_hi E_hi` (detector 1 = crystals, 2 = glass). It is
applied in one of two ways. At shower level the analysis computes E_corr = E Σ w_b / s_b(E), where w_b is the shower's
energy share in block b; this is the reference. At hit level the plugin divides each hit by s(E_REF) of its block,
with E_REF = 2 GeV by default.

```bash
uv run python kit/calibration/1070_fastcal.py toy --out runs/fastcal-toy.yaml   # median and joint fit on injected gains
uv run python kit/calibration/1065_brc_toy.py --out runs/brc-toy.yaml          # the two-point table on injected gains
```

## Tests run

On the workstation, CPU only, two threads: the smoke example (343, 345, 346, 1012, 347, 400, 1017), and once on the
smoke files every other family and tool: 345 with `--plateau`; 362, 371 and 1014; 386, 387 and 1015; 301, 311,
312 `--assembly cohere+out+xjoin` and 313; 404, 1018 and 1019. Not run here: `211_ilreco_calibrate.py` (it needs
single-photon tasks, the smoke has pairs only), a training to convergence, the simulation chain, the C++ plugin
with exported weights, and the GitLab CI job on JLab runners (its steps were replayed locally on a copy of the files git would carry,
last on 2026-12-11 with `CI_PAGES_URL=https://pages.jlab.org/halld/ecal-goes-brrr`).

On 2026-12-11, after the trainers 311, 345, 362 and 365 gained the real-photon option (`1083_real_term.py`): the
smoke example again (passed), and two passes each of 311 (after 301), 362 and 386 (which runs 365's training loop) on the smoke files (validation loss
falls in each; no training to convergence). The real-photon option itself (`--real-term`) was not run: it needs real
events. Calibration (Step 7): both toys ran. `1065_brc_toy.py` follows the injected per-block scales (correlation
0.988 at the Compton point and 0.985 at the π⁰ point, residual 0.33% and 0.42% per block against 2.2% and 2.4%
injected spread), though it ends its 10 passes without meeting its convergence test (the
largest block still moves 0.06% per pass, a quarter of the per-block statistical error); `1070_fastcal.py toy` recovers an injected 3.4% block-to-block spread
over 1600 blocks with slope 0.993, a residual of 0.45% per block against a reported error of 0.41% (pull width 1.08).
Not run here: `1060 extract` (needs program modules not shipped), the BLOCKCORR plugin, and the database loader.
<!-- train:end -->

## The website

`site/` is an [Astro](https://astro.build) site with [Starlight](https://starlight.astro.build); the pages are
Markdown in `site/src/content/docs/`. Its look is the theme of the SRO AI website (sroai.github.io, a VitePress site)
carried over to Starlight: `site/src/styles/sroai.css`. The page "Training the networks" is made from this README
(the part between the `train:start` and `train:end` markers) before every build.

```bash
cd site
npm ci
npm run dev       # http://localhost:4321
npm run build     # static site in site/dist/
```

`.gitlab-ci.yml` builds it and publishes it with GitLab Pages on every push to the default branch: the job `pages`
sets the site address and base path from `CI_PAGES_URL` and publishes `site/dist` as `public/`. The repository is
`git@code.jlab.org:halld/ecal-goes-brrr.git`; its pages will be at https://pages.jlab.org/halld/ecal-goes-brrr/
(base path `/halld/ecal-goes-brrr/`, the build was checked with it). Merge requests build the site without publishing.

### Real data on the website, and what it leaves out

Since 2026-12-11 the website carries the program's updates, real data included. Real-data pages sit under
"Hall D internal (real data)" in `site/src/content/docs/internal/`, each with the banner "Hall D internal. Do not
share outside the collaboration." They are the program's report pages of 9-11 December 2026, carried as they stood:

| Page | What it shows |
| --- | --- |
| Block calibration | the block-to-block energy scale from Compton scattering and π⁰ decays, the table, before and after for every method |
| Calibration report, 9 December | block by block, run by run and inside one run: π⁰ peak, database scales, temperature, shower energy corrections |
| Method comparison: real data | the whole comparison, its real-data part included (CMP-17 to CMP-19, the significance table CMP-T1) |
| Extra π⁰ and η decays | why the networks find more π⁰ and η decays on real data, and whether they are real |
| Simulation tuning against data | the simulation tuning loop: which comparisons with data pass, how far each is, what each change taught |
| Energy corrections: Default and Somov | the crystal energy correction in use against the switched-off Somov correction, with and without the block tables, on Compton photons (8-11 GeV) and the π⁰ peak (0.5-5 GeV) |

Each keeps its figures, tables and expert notes; dropped are the source lists (program paths, scripts, farm job
numbers), decision ids and links to the program's private pages.
They are made from the report pages by a converter kept outside this repository. Not carried: the
program's "calibration faults" page of 8-9 December (a to-do list for the program lead during a farm hold; its three
measurements are in the calibration report) and the program's pages from before 9 December (earlier π⁰
calibration, the reconstruction story, the network phases), which the pages above supersede.

**Keep the GitLab project and its Pages visible to project members only** (Settings, General, Visibility: Pages "Only
project members"); one other halld project checked on pages.jlab.org asks for a JLab sign-in, which is what this
setting gives.

Left out of the simulation pages under Results: their real-data parts (now on the internal page "Methods compared,
with real data"); the plotted-points files (CSV) of the comparison; from the retraining page, the plan for the
real-data reading and the farm bookkeeping; everywhere, farm job numbers, decision ids and program paths.

Not shipped, for the user to decide: the program's `mcsmear` patches (soft ECAL threshold, hit-time response) and
a build script for the plugin `hgb_ecal_reco`.

Kept, for the user to confirm: the "mixed" figures of the comparison (CMP-3, 4, 6, 12-16) and the mixed-tuning numbers
of the retraining page are simulation with the hits of one real random-trigger event laid on per event. They show no
physics of real events, but they do use recorded data as background.


## Where the files come from

The kit is copied from `scripts/ecal/` of the program (December 2026). File names keep the program's numbers, so a
script here can be matched with its original; each one loads its siblings through `kit/kitpaths.py` instead of its own
folder. Changes against the originals: paths (geometry files under `kit/geometry/`, ilreco profiles from
`external/ilreco/data` or `ILRECO_DATA`, no default output into the program's folders), the program's decision ids
and folders removed from comments and help texts, `--method` added to `1017_compare_figures.py` and
`1019_pair_separation.py` (and `--records` to `1017`) so they plot any network, and `--allow-test` added to
`375_infer_peel.py`. `train/1083_real_term.py` came with the trainers of 2026-12-11. In `kit/calibration/`:
`1060_brc_fit.py extract` needs `--skim` (no default folder), and `blind_guard.py` reads its run list from
`BLIND_RUNS_FILE`. `1060` keeps the program's 13 comparison runs of the 2025-01 run period as a list in the code: they
are never fitted, so the comparison stays independent of the calibration (the one run list in the repository). The files of `plugin-ilreco_ai-blockcorr/` are copied unchanged from the plugin apart from comments.
Apart from these, no line of the networks, the trainers, the ruler or the calibration changed.

## Licence and credits

The ilreco shower profiles are fetched from [emcal/ilreco](https://github.com/emcal/ilreco) (MIT licence). The block
geometry follows the GlueX geometry (HDDS). No licence has been chosen for this repository yet.
