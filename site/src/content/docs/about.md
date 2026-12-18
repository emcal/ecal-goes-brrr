---
title: About this site
description: What the repository holds, how the site is built and published, where the kit's files come from, and the licence.
---

The repository [emcal/ecal-goes-brrr](https://github.com/emcal/ecal-goes-brrr) holds the reconstruction kit of the GlueX forward calorimeter and this website. The whole site is Hall D internal: do not share it outside the collaboration. Every page opens with a bar saying so (it can be closed, and comes back after 30 days); real-data figures keep their own internal label. Publishing it on GitHub Pages, with this bar, was agreed with the spokesperson.

## The repository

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
| `site/` | the website (Astro, pages in Markdown), built by GitHub Actions |

## The website

`site/` is an [Astro](https://astro.build) site with [Starlight](https://starlight.astro.build); the pages are Markdown in `site/src/content/docs/`. The look follows the SRO AI website, recoloured in the gold of the logo (`site/src/styles/sroai.css` and `brrr.css`).

```bash
cd site
npm ci
npm run dev       # http://localhost:4321
npm run build     # static site in site/dist/
```

`.github/workflows/site.yml` builds the site and publishes it with GitHub Pages on every push to `main`: the site address and base path come from the Pages settings of the repository (`https://emcal.github.io/ecal-goes-brrr/`), and `site/dist` is uploaded as the Pages artifact. Pull requests build the site without publishing. Until December 2026 the repository lived on code.jlab.org and the site on pages.jlab.org, published by GitLab CI.

The real-data pages are the program's report pages, carried as they stood, with their figures, tables and expert notes. The source lists of the program (paths, scripts, farm job numbers), and links to its private pages are left out, except in a report's part for experts where the report keeps them. The blog and a few report pages name the program's decision ids (such as EC-D-449) where a reader may want to look them up.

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
