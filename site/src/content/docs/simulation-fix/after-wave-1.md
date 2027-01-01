---
title: "After wave 1"
description: "All criteria and plots of the simulation, state: after wave 1."
---

The simulation with the two accepted fixes of wave 1: [crystal pulse time spread by pulse height](../cards/crystal-pulse-time-spread/) and [recorded random triggers](../cards/random-triggers/). HDGeant4 `d254de11`, halld_sim `def4058c`, hdds `a325c2f6`.

Data: 49 runs of the 2025-01 run period, default calibration of the collaboration (`default` variation, with the load of 23 December). Simulation: `mc` variation. Both: database copy `ccdb-2026-12-27.sqlite`, calibration time 2026-12-27 12:00:00, reconstruction `halld_recon` `c9d9ff4f9`.

Points are data. The line is the simulation, scaled to the number of data entries in the drawn range. The lower part of a panel is simulation minus data, divided by the combined statistical error. Dashed curves are fits. How the plots are made: [Framework](../framework/#how-to-read-the-plots). ILRECO is the second shower finder of the collaboration. Criteria marked ILRECO use its showers, all others the standard finder.

A bin passes when its distance from data plus 2 errors is inside the tolerance. It fails when the distance minus 3 errors is outside. It is open in between. It has no value when a peak fit or a median finds too few events on one side.

## Summary

<div style="overflow-x:auto">

| Family | Pass | Open | Fail | No value |
|---|---|---|---|---|
| Time | 51 → 45 | 17 → 44 | 78 → 57 | 9 → 9 |
| Hits | 16 → 16 | 8 → 10 | 18 → 16 | 8 → 8 |
| Showers | 69 → 69 | 13 → 13 | 8 → 8 | 6 → 6 |
| Reference decays | 3 → 2 | 18 → 19 | 13 → 13 | 0 → 0 |
| Boundary | 1 → 1 | 6 → 6 | 5 → 5 | 0 → 0 |
| Event level | 0 → 1 | 2 → 2 | 2 → 1 | 0 → 0 |
| All 351 bins | 140 → 134 | 64 → 94 | 124 → 100 | 23 → 23 |

</div>

Before any fix → after wave 1.

## Time

<a id="T01-C"></a><a id="T02-C"></a>

### Crystals: centre of the time of hits in π⁰ photons against the bunch and width of hits in π⁰ photons against the bunch

Centre of the time of hits in π⁰ photons against the bunch (`T01-C`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| crystals, 30-100 MeV | 0.7267 | 1.209 | 1.212 | +2.42 | fail → fail |
| crystals, 0.1-0.3 GeV | 1.041 | 1.224 | 1.225 | +0.92 | pass → pass |
| crystals, 0.3-1 GeV | 1.276 | 1.285 | 1.286 | +0.05 | pass → pass |
| crystals, above 1 GeV | 1.488 | 1.359 | 1.364 | -0.62 | pass → pass |

</div>

Width of the time of hits in π⁰ photons against the bunch (`T02-C`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| crystals, 30-100 MeV | 0.7285 | 0.4224 | 0.847 | +1.63 | fail → fail |
| crystals, 0.1-0.3 GeV | 0.3688 | 0.42 | 0.3905 | +0.59 | fail → pass |
| crystals, 0.3-1 GeV | 0.2647 | 0.4249 | 0.2627 | -0.08 | fail → pass |
| crystals, above 1 GeV | 0.2354 | 0.4173 | 0.201 | -1.46 | fail → fail |

</div>

<img src="../../figs/simulation-fix/after-wave-1/T01-C.webp" alt="Crystals: centre of the time of hits in π⁰ photons against the bunch, 30-100 MeV: 1.21 ns in simulation, 0.727 ns in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/T01-C-trend.webp" alt="Crystals: centre of the time of hits in π⁰ photons against the bunch, 30-100 MeV: 1.21 ns in simulation, 0.727 ns in data" loading="lazy" />

*Entries in a panel: data 460 052 to 2 116 502, simulation 72 776 to 328 954. Outside the drawn range: 0.5 to 2.9% of data.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/T01-C.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/T01-C-trend.csv)

<a id="T03-C"></a>

### Crystals: share of hits in π⁰ photons more than 4 ns from the bunch

Reference (`T03-C`):

<div style="overflow-x:auto">

| Bin | Data (%) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| crystals, 30-100 MeV | 3.067 | 0.03446 | 0.3469 | -1.77 | fail → fail |
| crystals, 0.1-0.3 GeV | 0.6268 | 0.001297 | 0.07505 | -1.76 | fail → fail |
| crystals, 0.3-1 GeV | 0.1632 | 0 | 0.05221 | -1.36 | fail → open |
| crystals, above 1 GeV | 0.134 | 0 | 0.0508 | -1.24 | fail → open |

</div>

<img src="../../figs/simulation-fix/after-wave-1/T03-C.webp" alt="Crystals: share of hits in π⁰ photons more than 4 ns from the bunch, 30-100 MeV: 0.347% in simulation, 3.07% in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/T03-C-trend.webp" alt="Crystals: share of hits in π⁰ photons more than 4 ns from the bunch, 30-100 MeV: 0.347% in simulation, 3.07% in data" loading="lazy" />

*Entries in a panel: data 460 052 to 2 116 502, simulation 72 776 to 328 954.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/T03-C.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/T03-C-trend.csv)

<a id="T04-C"></a>

### Crystals: time of a photon's hits against its largest hit, width by distance

Reference (`T04-C`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| crystals, below 1.5 pitches | 0.5779 | 0.5722 | 0.607 | +0.50 | pass → pass |
| crystals, 1.5-3 pitches | 0.9621 | 0.5824 | 1.19 | +2.37 | fail → fail |
| crystals, above 3 pitches | 1.247 | - | - | - | no value → no value |

</div>

<img src="../../figs/simulation-fix/after-wave-1/T04-C.webp" alt="Crystals: time of a photon's hits against its largest hit, width by distance, 1.5-3 pitches: 1.19 ns in simulation, 0.962 ns in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/T04-C-trend.webp" alt="Crystals: time of a photon's hits against its largest hit, width by distance, 1.5-3 pitches: 1.19 ns in simulation, 0.962 ns in data" loading="lazy" />

*Entries in a panel: data 1 242 280 to 3 009 326, simulation 257 968 to 496 886. No spectrum, under 1 000 simulated entries: crystals, above 3 pitches. Outside the drawn range: 2.1% of data.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/T04-C.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/T04-C-trend.csv)

<a id="T05-C"></a>

### Crystals: time of a photon's hits against its largest hit, centre by hit energy

Reference (`T05-C`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| crystals, 30-100 MeV | -0.8271 | -0.1704 | -0.1689 | +3.29 | fail → fail |
| crystals, 0.1-0.3 GeV | -0.5117 | -0.1553 | -0.1553 | +1.78 | fail → fail |
| crystals, 0.3-1 GeV | -0.2831 | -0.1164 | -0.1171 | +0.83 | pass → pass |
| crystals, above 1 GeV | -0.1216 | -0.06078 | -0.06737 | +0.27 | pass → pass |

</div>

<img src="../../figs/simulation-fix/after-wave-1/T05-C.webp" alt="Crystals: time of a photon's hits against its largest hit, centre by hit energy, 30-100 MeV: -0.169 ns in simulation, -0.827 ns in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/T05-C-trend.webp" alt="Crystals: time of a photon's hits against its largest hit, centre by hit energy, 30-100 MeV: -0.169 ns in simulation, -0.827 ns in data" loading="lazy" />

*Entries in a panel: data 115 999 to 2 116 042, simulation 16 953 to 328 886. Outside the drawn range: 2.7% of data.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/T05-C.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/T05-C-trend.csv)

<a id="T06-C"></a>

### Crystals: slope of the hit time against the logarithm of the hit energy

Reference (`T06-C`):

<div style="overflow-x:auto">

| Bin | Data | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| crystals | 0.2238 | 0.04517 | 0.0457 | -1.78 | fail → fail |

</div>

<img src="../../figs/simulation-fix/after-wave-1/T06-C-values.webp" alt="Crystals: slope of the hit time against the logarithm of the hit energy: 0.0457 in simulation, 0.224 in data" loading="lazy" />

*The points are the values of the criterion with their errors.* [Numbers of the values](../../figs/simulation-fix/after-wave-1/T06-C-values.csv)

<a id="T07-C"></a>

### Crystals: spread of the block-to-block time offsets

Reference (`T07-C`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| all | 0.04898 | 0.01223 | 0.01515 | -1.46 | open → fail |

</div>

<img src="../../figs/simulation-fix/after-wave-1/T07-C.webp" alt="Crystals: spread of the block-to-block time offsets: 0.0152 ns in simulation, 0.049 ns in data" loading="lazy" />

*Entries: data 1 579, simulation 1 354.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/T07-C.csv)

<a id="T08-C"></a><a id="T09-C"></a>

### Crystals: centre of the photon time against the bunch, the collaboration's showers and width of the photon time against the bunch, the collaboration's showers

Centre of the photon time against the bunch, the collaboration's showers (`T08-C`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| crystals, 0.5-1 GeV | -0.1537 | -0.02899 | -0.02667 | +1.27 | fail → fail |
| crystals, 1-2 GeV | -0.03744 | -0.02736 | -0.02084 | +0.17 | pass → pass |
| crystals, 2-4 GeV | 0.05219 | -0.02675 | -0.02206 | -0.74 | pass → pass |
| crystals, above 4 GeV | 0.1345 | -0.02965 | -0.02521 | -1.60 | fail → fail |

</div>

Width of the photon time against the bunch, the collaboration's showers (`T09-C`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| crystals, 0.5-1 GeV | 0.2705 | 0.4162 | 0.2469 | -0.87 | fail → open |
| crystals, 1-2 GeV | 0.2457 | 0.4068 | 0.2016 | -1.79 | fail → fail |
| crystals, 2-4 GeV | 0.2341 | 0.416 | 0.1919 | -1.80 | fail → fail |
| crystals, above 4 GeV | 0.2336 | 0.41 | 0.188 | -1.95 | fail → fail |

</div>

<img src="../../figs/simulation-fix/after-wave-1/T08-C.webp" alt="Crystals: width of the photon time against the bunch, the collaboration's showers, above 4 GeV: 0.188 ns in simulation, 0.234 ns in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/T08-C-trend.webp" alt="Crystals: width of the photon time against the bunch, the collaboration's showers, above 4 GeV: 0.188 ns in simulation, 0.234 ns in data" loading="lazy" />

*Entries in a panel: data 20 776 to 246 790, simulation 3 657 to 40 356.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/T08-C.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/T08-C-trend.csv)

<a id="T08i-C"></a><a id="T09i-C"></a>

### Crystals: centre of the photon time against the bunch, ILRECO showers and width of the photon time against the bunch, ILRECO showers

Centre of the photon time against the bunch, ILRECO showers (`T08i-C`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| crystals, 0.5-1 GeV | -0.3153 | -0.1087 | -0.1066 | +2.09 | fail → fail |
| crystals, 1-2 GeV | -0.2046 | -0.1088 | -0.1031 | +1.01 | open → open |
| crystals, 2-4 GeV | -0.115 | -0.1091 | -0.1053 | +0.10 | pass → pass |
| crystals, above 4 GeV | -0.02723 | -0.1097 | -0.1052 | -0.78 | pass → pass |

</div>

Width of the photon time against the bunch, ILRECO showers (`T09i-C`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| crystals, 0.5-1 GeV | 0.2406 | 0.3175 | 0.2187 | -0.91 | fail → open |
| crystals, 1-2 GeV | 0.2099 | 0.2989 | 0.1713 | -1.84 | fail → fail |
| crystals, 2-4 GeV | 0.1904 | 0.2974 | 0.1542 | -1.90 | fail → fail |
| crystals, above 4 GeV | 0.1832 | 0.2892 | 0.1454 | -2.06 | fail → fail |

</div>

<img src="../../figs/simulation-fix/after-wave-1/T08i-C.webp" alt="Crystals: centre of the photon time against the bunch, ILRECO showers, 0.5-1 GeV: -0.107 ns in simulation, -0.315 ns in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/T08i-C-trend.webp" alt="Crystals: centre of the photon time against the bunch, ILRECO showers, 0.5-1 GeV: -0.107 ns in simulation, -0.315 ns in data" loading="lazy" />

*Entries in a panel: data 21 184 to 260 507, simulation 3 732 to 44 005.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/T08i-C.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/T08i-C-trend.csv)

<a id="T10-C"></a>

### Crystals: photon time in units of its stated error, width

Reference (`T10-C`):

<div style="overflow-x:auto">

| Bin | Data | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| crystals, 0.5-1 GeV | 0.9018 | 1.391 | 0.8247 | -0.85 | fail → open |
| crystals, 1-2 GeV | 0.8197 | 1.357 | 0.6729 | -1.79 | fail → fail |
| crystals, 2-4 GeV | 0.7811 | 1.388 | 0.6415 | -1.79 | fail → fail |
| crystals, above 4 GeV | 0.7794 | 1.367 | 0.6272 | -1.95 | fail → fail |

</div>

<img src="../../figs/simulation-fix/after-wave-1/T10-C.webp" alt="Crystals: photon time in units of its stated error, width, above 4 GeV: 0.627 in simulation, 0.779 in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/T10-C-trend.webp" alt="Crystals: photon time in units of its stated error, width, above 4 GeV: 0.627 in simulation, 0.779 in data" loading="lazy" />

*Entries in a panel: data 20 699 to 246 421, simulation 3 652 to 40 316.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/T10-C.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/T10-C-trend.csv)

<a id="T15-C"></a><a id="T16-C"></a>

### Crystals: centre of the photon time against the bunch, away from the boundary and next to it and width of the photon time against the bunch, away from the boundary and next to it

Centre of the photon time against the bunch, away from the boundary and next to it (`T15-C`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| inner, 0.5-1 GeV | -0.1525 | -0.02851 | -0.02545 | +1.27 | fail → fail |
| inner, 1-2 GeV | -0.0365 | -0.027 | -0.02003 | +0.16 | pass → pass |
| inner, 2-4 GeV | 0.05226 | -0.02636 | -0.02179 | -0.74 | pass → pass |
| inner, above 4 GeV | 0.1345 | -0.02958 | -0.02517 | -1.60 | fail → fail |
| at boundary, 0.5-1 GeV | -0.185 | -0.07 | -0.04 | +1.45 | open → open |
| at boundary, 1-2 GeV | -0.08 | -0.04667 | -0.04813 | +0.32 | pass → pass |
| at boundary, 2-4 GeV | 0.03917 | - | - | - | no value → no value |
| at boundary, above 4 GeV | 0.104 | - | - | - | no value → no value |

</div>

Width of the photon time against the bunch, away from the boundary and next to it (`T16-C`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| inner, 0.5-1 GeV | 0.2688 | 0.417 | 0.2468 | -0.82 | fail → open |
| inner, 1-2 GeV | 0.2442 | 0.4059 | 0.201 | -1.77 | fail → fail |
| inner, 2-4 GeV | 0.2338 | 0.4162 | 0.1919 | -1.79 | fail → fail |
| inner, above 4 GeV | 0.2336 | 0.4101 | 0.188 | -1.95 | fail → fail |
| at boundary, 0.5-1 GeV | 0.2992 | 0.3957 | 0.267 | -1.08 | open → open |
| at boundary, 1-2 GeV | 0.2895 | 0.4529 | 0.2275 | -2.14 | fail → fail |
| at boundary, 2-4 GeV | 0.2643 | - | - | - | no value → no value |
| at boundary, above 4 GeV | 0.2663 | - | - | - | no value → no value |

</div>

<img src="../../figs/simulation-fix/after-wave-1/T15-C.webp" alt="Crystals: width of the photon time against the bunch, inner, above 4 GeV: 0.188 ns in simulation, 0.234 ns in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/T15-C-trend.webp" alt="Crystals: width of the photon time against the bunch, at boundary, 1-2 GeV: 0.228 ns in simulation, 0.29 ns in data" loading="lazy" />

*Entries in a panel: data 19 714 to 246 626, simulation 3 523 to 40 348. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV; at boundary, 1-2 GeV; at boundary, 2-4 GeV. Not drawn, under 1 000 entries in data: at boundary, above 4 GeV.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/T15-C.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/T15-C-trend.csv)

<a id="T17-C"></a>

### Crystals: share of photons more than 2 ns from the bunch, away from the boundary and next to it

Reference (`T17-C`):

<div style="overflow-x:auto">

| Bin | Data (%) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| inner, 0.5-1 GeV | 0.3957 | 0.1013 | 0.1419 | -1.10 | open → open |
| inner, 1-2 GeV | 0.1885 | 0.05128 | 0.06844 | -1.27 | open → open |
| inner, 2-4 GeV | 0.1868 | 0.02659 | 0.07893 | -1.15 | fail → open |
| inner, above 4 GeV | 0.1707 | 0.03566 | 0.09914 | -0.84 | fail → open |
| at boundary, 0.5-1 GeV | 0.8475 | 0 | 0 | -0.57 | open → open |
| at boundary, 1-2 GeV | 1.23 | 0 | 0 | -0.71 | open → open |
| at boundary, 2-4 GeV | 1.587 | - | - | - | no value → no value |
| at boundary, above 4 GeV | 1.22 | - | - | - | no value → no value |

</div>

<img src="../../figs/simulation-fix/after-wave-1/T17-C.webp" alt="Crystals: share of photons more than 2 ns from the bunch, inner, 1-2 GeV: 0.0684% in simulation, 0.188% in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/T17-C-trend.webp" alt="Crystals: share of photons more than 2 ns from the bunch, inner, 1-2 GeV: 0.0684% in simulation, 0.188% in data" loading="lazy" />

*Entries in a panel: data 19 714 to 246 626, simulation 3 523 to 40 348. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV; at boundary, 1-2 GeV; at boundary, 2-4 GeV. Not drawn, under 1 000 entries in data: at boundary, above 4 GeV.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/T17-C.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/T17-C-trend.csv)

<a id="T19-C"></a><a id="T20-C"></a>

### Crystals: share of photons above 1 GeV two accelerator slots late (1.0 to 1.7 ns) and share of photons above 1 GeV two accelerator slots early (1.0 to 1.7 ns)

Share of photons above 1 GeV two accelerator slots late (1.0 to 1.7 ns) (`T19-C`):

<div style="overflow-x:auto">

| Bin | Data (%) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| crystals, above 1 GeV | 0.8449 | 0.5756 | 0 | -1.35 | pass → open |

</div>

Share of photons above 1 GeV two accelerator slots early (1.0 to 1.7 ns) (`T20-C`):

<div style="overflow-x:auto">

| Bin | Data (%) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| crystals, above 1 GeV | 0.1701 | 1.021 | 0.001436 | -0.82 | fail → open |

</div>

<img src="../../figs/simulation-fix/after-wave-1/T19-C.webp" alt="Crystals: share of photons above 1 GeV two accelerator slots late (1.0 to 1.7 ns): 0% in simulation, 0.845% in data" loading="lazy" />

*Entries: data 425 006, simulation 69 649.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/T19-C.csv)

<a id="T11-C"></a>

### Crystals: share of the hit energy more than 10 ns from the bunch

Reference (`T11-C`):

<div style="overflow-x:auto">

| Bin | Data (%) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| all | 19.49 | 0.02422 | 16 | -1.16 | fail → open |

</div>

<img src="../../figs/simulation-fix/after-wave-1/T11-C.webp" alt="Crystals: share of the hit energy more than 10 ns from the bunch: 16% in simulation, 19.5% in data" loading="lazy" />

*Entries: data 55 534 867, simulation 4 249. Neighbouring bins with under 10 simulated entries are joined; where a joined bin still has under 10, the line is left open.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/T11-C.csv)

<a id="T12-C"></a>

### Crystals: share of hits more than 10 ns from the bunch, by hit energy

Reference (`T12-C`):

<div style="overflow-x:auto">

| Bin | Data (%) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| crystals, 30-100 MeV | 52.92 | 0.2392 | 48.78 | -1.38 | fail → open |
| crystals, 0.1-0.3 GeV | 40.24 | 0 | 33.65 | -2.20 | fail → open |
| crystals, 0.3-1 GeV | 20.74 | 0 | 15.6 | -1.71 | fail → open |
| crystals, above 1 GeV | 9.218 | 0 | 3.911 | -1.77 | fail → open |

</div>

<img src="../../figs/simulation-fix/after-wave-1/T12-C.webp" alt="Crystals: share of hits more than 10 ns from the bunch, by hit energy, 30-100 MeV: 48.8% in simulation, 52.9% in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/T12-C-trend.webp" alt="Crystals: share of hits more than 10 ns from the bunch, by hit energy, 0.1-0.3 GeV: 33.6% in simulation, 40.2% in data" loading="lazy" />

*Entries: data 27 691 806, simulation 1 974. No spectrum, under 1 000 simulated entries: crystals, 0.1-0.3 GeV; crystals, 0.3-1 GeV; crystals, above 1 GeV. Neighbouring bins with under 10 simulated entries are joined; where a joined bin still has under 10, the line is left open.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/T12-C.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/T12-C-trend.csv)

<a id="T13-C"></a>

### Crystals: share of blocks with two or more pulses

Reference (`T13-C`):

<div style="overflow-x:auto">

| Bin | Data (%) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| crystals, 10-100 MeV | 1.909 | 0.2161 | 1.447 | -1.72 | fail → open |
| crystals, above 100 MeV | 15.1 | 0 | 2.791 | -8.15 | fail → fail |

</div>

<img src="../../figs/simulation-fix/after-wave-1/T13-C.webp" alt="Crystals: share of blocks with two or more pulses, above 100 MeV: 2.79% in simulation, 15.1% in data" loading="lazy" />

*Entries in a panel: data 15 186 950 to 40 478 412, simulation 1 075 to 3 178.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/T13-C.csv)

<a id="T01-G"></a><a id="T02-G"></a>

### Glass: centre of the time of hits in π⁰ photons against the bunch and width of hits in π⁰ photons against the bunch

Centre of the time of hits in π⁰ photons against the bunch (`T01-G`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| glass, 30-100 MeV | 1.868 | 1.716 | 1.717 | -0.75 | pass → pass |
| glass, 0.1-0.3 GeV | 1.625 | 1.697 | 1.698 | +0.36 | pass → pass |
| glass, 0.3-1 GeV | 1.71 | 1.804 | 1.803 | +0.47 | pass → pass |
| glass, above 1 GeV | 1.519 | 1.842 | 1.841 | +1.61 | fail → fail |

</div>

Width of the time of hits in π⁰ photons against the bunch (`T02-G`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| glass, 30-100 MeV | 1.218 | 0.4485 | 0.4483 | -6.32 | fail → fail |
| glass, 0.1-0.3 GeV | 0.7406 | 0.4541 | 0.4548 | -3.86 | fail → fail |
| glass, 0.3-1 GeV | 0.5948 | 0.4837 | 0.4839 | -1.86 | fail → fail |
| glass, above 1 GeV | 0.4544 | 0.4465 | 0.4475 | -0.15 | pass → pass |

</div>

<img src="../../figs/simulation-fix/after-wave-1/T01-G.webp" alt="Glass: width of the time of hits in π⁰ photons against the bunch, 30-100 MeV: 0.448 ns in simulation, 1.22 ns in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/T01-G-trend.webp" alt="Glass: width of the time of hits in π⁰ photons against the bunch, 30-100 MeV: 0.448 ns in simulation, 1.22 ns in data" loading="lazy" />

*Entries in a panel: data 175 795 to 637 620, simulation 31 413 to 129 014. Outside the drawn range: 7.2% of data.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/T01-G.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/T01-G-trend.csv)

<a id="T03-G"></a>

### Glass: share of hits in π⁰ photons more than 4 ns from the bunch

Reference (`T03-G`):

<div style="overflow-x:auto">

| Bin | Data (%) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| glass, 30-100 MeV | 13.21 | 0.01219 | 0.09456 | -4.37 | fail → fail |
| glass, 0.1-0.3 GeV | 0.4172 | 0.005954 | 0.08679 | -1.58 | fail → fail |
| glass, 0.3-1 GeV | 0.2567 | 0.007761 | 0.08627 | -1.33 | fail → open |
| glass, above 1 GeV | 0.2201 | 0.0059 | 0.08277 | -1.25 | fail → open |

</div>

<img src="../../figs/simulation-fix/after-wave-1/T03-G.webp" alt="Glass: share of hits in π⁰ photons more than 4 ns from the bunch, 30-100 MeV: 0.0946% in simulation, 13.2% in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/T03-G-trend.webp" alt="Glass: share of hits in π⁰ photons more than 4 ns from the bunch, 30-100 MeV: 0.0946% in simulation, 13.2% in data" loading="lazy" />

*Entries in a panel: data 175 795 to 637 620, simulation 31 413 to 129 014.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/T03-G.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/T03-G-trend.csv)

<a id="T04-G"></a>

### Glass: time of a photon's hits against its largest hit, width by distance

Reference (`T04-G`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| glass, below 1.5 pitches | 1.079 | 0.5876 | 0.5868 | -4.56 | fail → fail |
| glass, 1.5-3 pitches | 1.754 | 0.6034 | 0.6027 | -6.56 | fail → fail |
| glass, above 3 pitches | - | - | - | - | no value → no value |

</div>

<img src="../../figs/simulation-fix/after-wave-1/T04-G.webp" alt="Glass: time of a photon's hits against its largest hit, width by distance, 1.5-3 pitches: 0.603 ns in simulation, 1.75 ns in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/T04-G-trend.webp" alt="Glass: time of a photon's hits against its largest hit, width by distance, 1.5-3 pitches: 0.603 ns in simulation, 1.75 ns in data" loading="lazy" />

*Entries in a panel: data 398 018 to 1 101 451, simulation 94 287 to 201 908. Not drawn, under 1 000 entries in data: glass, above 3 pitches. Outside the drawn range: 2.4 to 6.9% of data.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/T04-G.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/T04-G-trend.csv)

<a id="T05-G"></a>

### Glass: time of a photon's hits against its largest hit, centre by hit energy

Reference (`T05-G`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| glass, 30-100 MeV | 0.2746 | -0.1717 | -0.1703 | -2.22 | fail → fail |
| glass, 0.1-0.3 GeV | 0.04096 | -0.1822 | -0.1815 | -1.11 | fail → fail |
| glass, 0.3-1 GeV | -0.003004 | -0.1448 | -0.1426 | -0.70 | pass → pass |
| glass, above 1 GeV | -0.02645 | -0.07961 | -0.07968 | -0.27 | pass → pass |

</div>

<img src="../../figs/simulation-fix/after-wave-1/T05-G.webp" alt="Glass: time of a photon's hits against its largest hit, centre by hit energy, 30-100 MeV: -0.17 ns in simulation, 0.275 ns in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/T05-G-trend.webp" alt="Glass: time of a photon's hits against its largest hit, centre by hit energy, 30-100 MeV: -0.17 ns in simulation, 0.275 ns in data" loading="lazy" />

*Entries in a panel: data 46 281 to 613 672, simulation 7 984 to 126 396. Outside the drawn range: 7.3% of data.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/T05-G.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/T05-G-trend.csv)

<a id="T06-G"></a>

### Glass: slope of the hit time against the logarithm of the hit energy

Reference (`T06-G`):

<div style="overflow-x:auto">

| Bin | Data | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| glass | -0.08511 | 0.04303 | 0.04245 | +1.28 | fail → fail |

</div>

<img src="../../figs/simulation-fix/after-wave-1/T06-G-values.webp" alt="Glass: slope of the hit time against the logarithm of the hit energy: 0.0424 in simulation, -0.0851 in data" loading="lazy" />

*The points are the values of the criterion with their errors.* [Numbers of the values](../../figs/simulation-fix/after-wave-1/T06-G-values.csv)

<a id="T07-G"></a>

### Glass: spread of the block-to-block time offsets

Reference (`T07-G`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| all | 0.05374 | 0 | 0 | -10.00 | fail → fail |

</div>

<img src="../../figs/simulation-fix/after-wave-1/T07-G-values.webp" alt="Glass: spread of the block-to-block time offsets: 0 ns in simulation, 0.0537 ns in data" loading="lazy" />

*No spectrum, under 1 000 simulated entries: all. The points are the values of the criterion with their errors.* [Numbers of the values](../../figs/simulation-fix/after-wave-1/T07-G-values.csv)

<a id="T08-G"></a><a id="T09-G"></a>

### Glass: centre of the photon time against the bunch, the collaboration's showers and width of the photon time against the bunch, the collaboration's showers

Centre of the photon time against the bunch, the collaboration's showers (`T08-G`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| glass, 0.5-1 GeV | -0.1163 | -0.09086 | -0.09278 | +0.23 | pass → pass |
| glass, 1-2 GeV | -0.08524 | -0.08173 | -0.08347 | +0.02 | pass → pass |
| glass, 2-4 GeV | -0.06576 | -0.07901 | -0.08076 | -0.15 | pass → pass |
| glass, above 4 GeV | -0.06895 | -0.07142 | -0.07074 | -0.02 | pass → pass |

</div>

Width of the photon time against the bunch, the collaboration's showers (`T09-G`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| glass, 0.5-1 GeV | 0.42 | 0.3139 | 0.3087 | -2.65 | fail → fail |
| glass, 1-2 GeV | 0.3287 | 0.3044 | 0.2877 | -1.25 | pass → open |
| glass, 2-4 GeV | 0.2876 | 0.3026 | 0.2715 | -0.56 | pass → pass |
| glass, above 4 GeV | 0.3057 | 0.3131 | 0.2645 | -1.35 | pass → fail |

</div>

<img src="../../figs/simulation-fix/after-wave-1/T08-G.webp" alt="Glass: width of the photon time against the bunch, the collaboration's showers, 0.5-1 GeV: 0.309 ns in simulation, 0.42 ns in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/T08-G-trend.webp" alt="Glass: width of the photon time against the bunch, the collaboration's showers, 0.5-1 GeV: 0.309 ns in simulation, 0.42 ns in data" loading="lazy" />

*Entries in a panel: data 20 842 to 86 955, simulation 3 612 to 16 407. Outside the drawn range: 1 to 3.3% of data.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/T08-G.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/T08-G-trend.csv)

<a id="T08i-G"></a><a id="T09i-G"></a>

### Glass: centre of the photon time against the bunch, ILRECO showers and width of the photon time against the bunch, ILRECO showers

Centre of the photon time against the bunch, ILRECO showers (`T08i-G`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| glass, 0.5-1 GeV | -0.05643 | -0.1467 | -0.1463 | -0.90 | open → open |
| glass, 1-2 GeV | -0.07091 | -0.1342 | -0.1358 | -0.65 | pass → pass |
| glass, 2-4 GeV | -0.09564 | -0.1328 | -0.1343 | -0.39 | pass → pass |
| glass, above 4 GeV | -0.1321 | -0.1226 | -0.1235 | +0.09 | pass → pass |

</div>

Width of the photon time against the bunch, ILRECO showers (`T09i-G`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| glass, 0.5-1 GeV | 0.3383 | 0.3138 | 0.3133 | -0.74 | open → open |
| glass, 1-2 GeV | 0.2988 | 0.2959 | 0.2967 | -0.07 | pass → pass |
| glass, 2-4 GeV | 0.2866 | 0.2865 | 0.2871 | +0.02 | pass → pass |
| glass, above 4 GeV | 0.3014 | 0.2904 | 0.2887 | -0.42 | pass → pass |

</div>

<img src="../../figs/simulation-fix/after-wave-1/T08i-G.webp" alt="Glass: centre of the photon time against the bunch, ILRECO showers, 0.5-1 GeV: -0.146 ns in simulation, -0.0564 ns in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/T08i-G-trend.webp" alt="Glass: centre of the photon time against the bunch, ILRECO showers, 0.5-1 GeV: -0.146 ns in simulation, -0.0564 ns in data" loading="lazy" />

*Entries in a panel: data 19 946 to 71 716, simulation 3 552 to 12 448. Outside the drawn range: 0.6% of data.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/T08i-G.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/T08i-G-trend.csv)

<a id="T10-G"></a>

### Glass: photon time in units of its stated error, width

Reference (`T10-G`):

<div style="overflow-x:auto">

| Bin | Data | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| glass, 0.5-1 GeV | 1.509 | 1.131 | 1.113 | -2.62 | fail → fail |
| glass, 1-2 GeV | 1.182 | 1.094 | 1.037 | -1.23 | pass → open |
| glass, 2-4 GeV | 1.037 | 1.092 | 0.9802 | -0.54 | pass → pass |
| glass, above 4 GeV | 1.095 | 1.128 | 0.9532 | -1.30 | pass → fail |

</div>

<img src="../../figs/simulation-fix/after-wave-1/T10-G.webp" alt="Glass: photon time in units of its stated error, width, 0.5-1 GeV: 1.11 in simulation, 1.51 in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/T10-G-trend.webp" alt="Glass: photon time in units of its stated error, width, 0.5-1 GeV: 1.11 in simulation, 1.51 in data" loading="lazy" />

*Entries in a panel: data 20 777 to 83 957, simulation 3 606 to 16 391. Outside the drawn range: 1.2 to 3.7% of data.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/T10-G.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/T10-G-trend.csv)

<a id="T15-G"></a><a id="T16-G"></a>

### Glass: centre of the photon time against the bunch, away from the boundary and next to it and width of the photon time against the bunch, away from the boundary and next to it

Centre of the photon time against the bunch, away from the boundary and next to it (`T15-G`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| inner, 0.5-1 GeV | -0.115 | -0.08543 | -0.08631 | +0.29 | pass → pass |
| inner, 1-2 GeV | -0.07172 | -0.06197 | -0.06308 | +0.09 | pass → pass |
| inner, 2-4 GeV | -0.05459 | -0.05918 | -0.06142 | -0.07 | pass → pass |
| inner, above 4 GeV | -0.07352 | -0.04708 | -0.04819 | +0.25 | pass → pass |
| at boundary, 0.5-1 GeV | -0.123 | -0.1209 | -0.1232 | -0.00 | pass → pass |
| at boundary, 1-2 GeV | -0.1172 | -0.1315 | -0.1289 | -0.12 | pass → pass |
| at boundary, 2-4 GeV | -0.09176 | -0.1247 | -0.1113 | -0.20 | pass → pass |
| at boundary, above 4 GeV | -0.0596 | -0.1147 | -0.09593 | -0.36 | pass → pass |

</div>

Width of the photon time against the bunch, away from the boundary and next to it (`T16-G`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| inner, 0.5-1 GeV | 0.4162 | 0.3036 | 0.3026 | -2.73 | fail → fail |
| inner, 1-2 GeV | 0.3183 | 0.2857 | 0.2869 | -0.99 | open → open |
| inner, 2-4 GeV | 0.2704 | 0.2808 | 0.28 | +0.36 | pass → pass |
| inner, above 4 GeV | 0.2716 | 0.2821 | 0.2793 | +0.28 | pass → pass |
| at boundary, 0.5-1 GeV | 0.4366 | 0.3586 | 0.3387 | -2.24 | open → fail |
| at boundary, 1-2 GeV | 0.3473 | 0.3396 | 0.2836 | -1.83 | pass → fail |
| at boundary, 2-4 GeV | 0.3254 | 0.3379 | 0.2546 | -2.18 | pass → fail |
| at boundary, above 4 GeV | 0.3826 | 0.353 | 0.2435 | -3.64 | open → fail |

</div>

<img src="../../figs/simulation-fix/after-wave-1/T15-G.webp" alt="Glass: width of the photon time against the bunch, at boundary, above 4 GeV: 0.243 ns in simulation, 0.383 ns in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/T15-G-trend.webp" alt="Glass: width of the photon time against the bunch, at boundary, above 4 GeV: 0.243 ns in simulation, 0.383 ns in data" loading="lazy" />

*Entries in a panel: data 9 819 to 53 464, simulation 1 873 to 9 376. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV. Outside the drawn range: 0.8 to 8% of data.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/T15-G.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/T15-G-trend.csv)

<a id="T17-G"></a>

### Glass: share of photons more than 2 ns from the bunch, away from the boundary and next to it

Reference (`T17-G`):

<div style="overflow-x:auto">

| Bin | Data (%) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| inner, 0.5-1 GeV | 0.367 | 0 | 0.1747 | -1.05 | fail → open |
| inner, 1-2 GeV | 0.3299 | 0 | 0.07366 | -1.55 | fail → open |
| inner, 2-4 GeV | 0.3611 | 0.01422 | 0.06085 | -1.66 | fail → open |
| inner, above 4 GeV | 0.3853 | 0.009931 | 0.128 | -1.34 | fail → open |
| at boundary, 0.5-1 GeV | 0.7348 | 0.1212 | 0.1333 | -1.40 | open → open |
| at boundary, 1-2 GeV | 0.9879 | 0 | 0.1068 | -0.59 | pass → pass |
| at boundary, 2-4 GeV | 2.758 | 0 | 0.07851 | -1.55 | fail → fail |
| at boundary, above 4 GeV | 9.232 | 0 | 0.08534 | -4.57 | fail → fail |

</div>

<img src="../../figs/simulation-fix/after-wave-1/T17-G.webp" alt="Glass: share of photons more than 2 ns from the bunch, at boundary, above 4 GeV: 0.0853% in simulation, 9.23% in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/T17-G-trend.webp" alt="Glass: share of photons more than 2 ns from the bunch, at boundary, above 4 GeV: 0.0853% in simulation, 9.23% in data" loading="lazy" />

*Entries in a panel: data 9 819 to 53 464, simulation 1 873 to 9 376. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/T17-G.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/T17-G-trend.csv)

<a id="T18-G"></a>

### Glass: how late the late photons next to the crystals are (median between 2 and 5 ns)

Reference (`T18-G`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| at boundary, above 4 GeV | 3.863 | - | - | - | no value → no value |

</div>

<img src="../../figs/simulation-fix/after-wave-1/T18-G.webp" alt="Glass: how late the late photons next to the crystals are (median between 2 and 5 ns): the simulation gives no value" loading="lazy" />

*Entries: data 33 491, simulation 7 031. Outside the drawn range: 91.9% of data, 100% of the simulation.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/T18-G.csv)

<a id="T21-G"></a>

### Merged photons more than 1 ns later than the energy-weighted time of their two showers, by share of the crystal shower

This criterion (`T21-G`) was added after this state was scored. It has no value here.

<a id="T19-G"></a><a id="T20-G"></a>

### Glass: share of photons above 1 GeV two accelerator slots late (1.0 to 1.7 ns) and share of photons above 1 GeV two accelerator slots early (1.0 to 1.7 ns)

Share of photons above 1 GeV two accelerator slots late (1.0 to 1.7 ns) (`T19-G`):

<div style="overflow-x:auto">

| Bin | Data (%) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| glass, above 1 GeV | 0.7658 | 0.05341 | 0.01527 | -1.30 | open → open |

</div>

Share of photons above 1 GeV two accelerator slots early (1.0 to 1.7 ns) (`T20-G`):

<div style="overflow-x:auto">

| Bin | Data (%) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| glass, above 1 GeV | 1.604 | 0.3092 | 0.171 | -3.64 | fail → fail |

</div>

<img src="../../figs/simulation-fix/after-wave-1/T19-G.webp" alt="Glass: share of photons above 1 GeV two accelerator slots early (1.0 to 1.7 ns): 0.171% in simulation, 1.6% in data" loading="lazy" />

*Entries: data 174 970, simulation 32 747. Outside the drawn range: 2% of data.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/T19-G.csv)

<a id="T11-G"></a>

### Glass: share of the hit energy more than 10 ns from the bunch

Reference (`T11-G`):

<div style="overflow-x:auto">

| Bin | Data (%) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| all | 10.49 | 0.02873 | 7.463 | -1.01 | fail → open |

</div>

<img src="../../figs/simulation-fix/after-wave-1/T11-G.webp" alt="Glass: share of the hit energy more than 10 ns from the bunch: 7.46% in simulation, 10.5% in data" loading="lazy" />

*Entries: data 47 697 687, simulation 4 071. Neighbouring bins with under 10 simulated entries are joined; where a joined bin still has under 10, the line is left open.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/T11-G.csv)

<a id="T12-G"></a>

### Glass: share of hits more than 10 ns from the bunch, by hit energy

Reference (`T12-G`):

<div style="overflow-x:auto">

| Bin | Data (%) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| glass, 30-100 MeV | 23.64 | 0.1927 | 17.33 | -2.10 | fail → open |
| glass, 0.1-0.3 GeV | 26.26 | 0 | 18.12 | -2.71 | fail → open |
| glass, 0.3-1 GeV | 4.654 | 0 | 3.3 | -0.45 | fail → open |
| glass, above 1 GeV | 4.513 | 0 | 3.727 | -0.26 | open → open |

</div>

<img src="../../figs/simulation-fix/after-wave-1/T12-G.webp" alt="Glass: share of hits more than 10 ns from the bunch, by hit energy, 30-100 MeV: 17.3% in simulation, 23.6% in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/T12-G-trend.webp" alt="Glass: share of hits more than 10 ns from the bunch, by hit energy, 0.1-0.3 GeV: 18.1% in simulation, 26.3% in data" loading="lazy" />

*Entries: data 16 298 996, simulation 1 503. No spectrum, under 1 000 simulated entries: glass, 0.1-0.3 GeV; glass, 0.3-1 GeV; glass, above 1 GeV. Neighbouring bins with under 10 simulated entries are joined; where a joined bin still has under 10, the line is left open.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/T12-G.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/T12-G-trend.csv)

<a id="T13-G"></a>

### Glass: share of blocks with two or more pulses

Reference (`T13-G`):

<div style="overflow-x:auto">

| Bin | Data (%) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| glass, 10-100 MeV | 4.633 | 0.1501 | 2.07 | -0.90 | fail → open |
| glass, above 100 MeV | 39.89 | 0.2205 | 1.78 | -9.55 | fail → fail |

</div>

<img src="../../figs/simulation-fix/after-wave-1/T13-G.webp" alt="Glass: share of blocks with two or more pulses, above 100 MeV: 1.78% in simulation, 39.9% in data" loading="lazy" />

*Entries in a panel: data 14 320 998 to 33 431 702, simulation 1 180 to 2 898.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/T13-G.csv)

<a id="T14-C"></a>

### Time difference of the two photons of a π⁰ in crystals: width

Reference (`T14-C`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| crystals, 0.5-1 GeV | 0.4999 | 0.5755 | 0.3088 | -3.82 | fail → fail |
| crystals, 1-2 GeV | 0.3706 | 0.5812 | 0.2759 | -2.55 | fail → fail |
| crystals, 2-4 GeV | 0.3013 | 0.5817 | 0.2664 | -1.16 | fail → open |

</div>

<img src="../../figs/simulation-fix/after-wave-1/T14-C.webp" alt="Time difference of the two photons of a π⁰ in crystals: width, 0.5-1 GeV: 0.309 ns in simulation, 0.5 ns in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/T14-C-trend.webp" alt="Time difference of the two photons of a π⁰ in crystals: width, 0.5-1 GeV: 0.309 ns in simulation, 0.5 ns in data" loading="lazy" />

*Entries in a panel: data 16 789 to 100 878, simulation 2 738 to 15 956. Outside the drawn range: 0.6% of data.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/T14-C.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/T14-C-trend.csv)

<a id="T14-G"></a>

### Time difference of the two photons of a π⁰ in glass: width

Reference (`T14-G`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| glass, 0.5-1 GeV | 0.514 | 0.444 | 0.414 | -1.95 | open → fail |
| glass, 1-2 GeV | 0.4409 | 0.425 | 0.3962 | -1.01 | pass → open |
| glass, 2-4 GeV | 0.399 | 0.4177 | 0.3899 | -0.23 | pass → pass |

</div>

<img src="../../figs/simulation-fix/after-wave-1/T14-G.webp" alt="Time difference of the two photons of a π⁰ in glass: width, 0.5-1 GeV: 0.414 ns in simulation, 0.514 ns in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/T14-G-trend.webp" alt="Time difference of the two photons of a π⁰ in glass: width, 0.5-1 GeV: 0.414 ns in simulation, 0.514 ns in data" loading="lazy" />

*Entries in a panel: data 7 331 to 29 413, simulation 1 473 to 5 468. Outside the drawn range: 1.7 to 3.3% of data.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/T14-G.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/T14-G-trend.csv)

## Hits

<a id="H01-C"></a>

### Crystals: median energy of the blocks of π⁰ photons

Reference (`H01-C`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| crystals, 0.5-1 GeV | 77.47 | 61.05 | 60.52 | -4.38 | fail → fail |
| crystals, 1-2 GeV | 68.98 | 55.48 | 55.38 | -3.94 | fail → fail |
| crystals, 2-4 GeV | 64.93 | 54.12 | 54.12 | -3.33 | fail → fail |
| crystals, above 4 GeV | 68.25 | 58.05 | 58.02 | -3.00 | fail → fail |

</div>

<img src="../../figs/simulation-fix/after-wave-1/H01-C.webp" alt="Crystals: median energy of the blocks of π⁰ photons, 0.5-1 GeV: 60.5 MeV in simulation, 77.5 MeV in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/H01-C-trend.webp" alt="Crystals: median energy of the blocks of π⁰ photons, 0.5-1 GeV: 60.5 MeV in simulation, 77.5 MeV in data" loading="lazy" />

*Entries in a panel: data 79 179 to 3 227 082, simulation 15 046 to 565 591. Outside the drawn range: 17.4 to 21% of data, 15.6 to 18.7% of the simulation.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/H01-C.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/H01-C-trend.csv)

<a id="H02-C"></a>

### Crystals: lower edge of the block energies of π⁰ photons (5% point)

Reference (`H02-C`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| crystals | 21.63 | 17.89 | 17.88 | -3.42 | fail → fail |

</div>

<img src="../../figs/simulation-fix/after-wave-1/H02-C.webp" alt="Crystals: lower edge of the block energies of π⁰ photons (5% point): 17.9 MeV in simulation, 21.6 MeV in data" loading="lazy" />

*Entries: data 4 706 688, simulation 830 063. Outside the drawn range: 39.5% of data, 35.7% of the simulation.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/H02-C.csv)

<a id="H03-C"></a>

### Crystals: blocks above 10 MeV in a π⁰ photon

Reference (`H03-C`):

<div style="overflow-x:auto">

| Bin | Data | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| inner, 0.5-1 GeV | 3.836 | 4.11 | 4.125 | +0.83 | pass → pass |
| inner, 1-2 GeV | 5.739 | 6.253 | 6.259 | +1.48 | fail → fail |
| inner, 2-4 GeV | 8.77 | 9.482 | 9.495 | +2.07 | fail → fail |
| inner, above 4 GeV | 13.06 | 13.98 | 13.99 | +2.66 | fail → fail |
| at boundary, 0.5-1 GeV | 3.232 | 3.454 | 3.478 | +0.70 | open → open |
| at boundary, 1-2 GeV | 4.614 | 4.885 | 4.765 | +0.43 | open → pass |
| at boundary, 2-4 GeV | 6.495 | - | - | - | no value → no value |
| at boundary, above 4 GeV | 8.835 | - | - | - | no value → no value |

</div>

<img src="../../figs/simulation-fix/after-wave-1/H03-C.webp" alt="Crystals: blocks above 10 MeV in a π⁰ photon, inner, above 4 GeV: 14 in simulation, 13.1 in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/H03-C-trend.webp" alt="Crystals: blocks above 10 MeV in a π⁰ photon, inner, above 4 GeV: 14 in simulation, 13.1 in data" loading="lazy" />

*Entries in a panel: data 19 714 to 246 626, simulation 3 523 to 40 348. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV; at boundary, 1-2 GeV; at boundary, 2-4 GeV. Not drawn, under 1 000 entries in data: at boundary, above 4 GeV.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/H03-C.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/H03-C-trend.csv)

<a id="H04-C"></a>

### Crystals: blocks above 30 MeV in a π⁰ photon

Reference (`H04-C`):

<div style="overflow-x:auto">

| Bin | Data | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| inner, 0.5-1 GeV | 3.218 | 3.04 | 3.041 | -0.71 | pass → pass |
| inner, 1-2 GeV | 4.754 | 4.55 | 4.548 | -0.83 | open → open |
| inner, 2-4 GeV | 7.301 | 6.957 | 6.963 | -1.16 | open → open |
| inner, above 4 GeV | 11.02 | 10.6 | 10.6 | -1.03 | open → open |
| at boundary, 0.5-1 GeV | 2.728 | 2.697 | 2.672 | -0.22 | pass → pass |
| at boundary, 1-2 GeV | 4.01 | 3.981 | 3.893 | -0.47 | pass → pass |
| at boundary, 2-4 GeV | 5.599 | - | - | - | no value → no value |
| at boundary, above 4 GeV | 7.549 | - | - | - | no value → no value |

</div>

<img src="../../figs/simulation-fix/after-wave-1/H04-C.webp" alt="Crystals: blocks above 30 MeV in a π⁰ photon, inner, 2-4 GeV: 6.96 in simulation, 7.3 in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/H04-C-trend.webp" alt="Crystals: blocks above 30 MeV in a π⁰ photon, inner, 2-4 GeV: 6.96 in simulation, 7.3 in data" loading="lazy" />

*Entries in a panel: data 19 714 to 246 626, simulation 3 523 to 40 348. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV; at boundary, 1-2 GeV; at boundary, 2-4 GeV. Not drawn, under 1 000 entries in data: at boundary, above 4 GeV.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/H04-C.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/H04-C-trend.csv)

<a id="H05-C"></a>

### Crystals: hits in time per event

Reference (`H05-C`):

<div style="overflow-x:auto">

| Bin | Data | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| all | 9.282 | 10.96 | 10.89 | +3.48 | open → open |

</div>

<img src="../../figs/simulation-fix/after-wave-1/H05-C-values.webp" alt="Crystals: hits in time per event: 10.9 in simulation, 9.28 in data" loading="lazy" />

*No spectrum, under 1 000 simulated entries: all. The points are the values of the criterion with their errors.* [Numbers of the values](../../figs/simulation-fix/after-wave-1/H05-C-values.csv)

<a id="H06-C"></a>

### Crystals: hits out of time per event

Reference (`H06-C`):

<div style="overflow-x:auto">

| Bin | Data | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| all | 8.667 | 0.02645 | 7.841 | -1.41 | fail → open |

</div>

<img src="../../figs/simulation-fix/after-wave-1/H06-C-values.webp" alt="Crystals: hits out of time per event: 7.84 in simulation, 8.67 in data" loading="lazy" />

*No spectrum, under 1 000 simulated entries: all. The points are the values of the criterion with their errors.* [Numbers of the values](../../figs/simulation-fix/after-wave-1/H06-C-values.csv)

<a id="H07-C"></a>

### Crystals: pulse integral over peak

Reference (`H07-C`):

<div style="overflow-x:auto">

| Bin | Data | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| crystals, 10-100 MeV | 14.67 | - | - | - | no value → no value |
| crystals, above 100 MeV | 11.22 | - | - | - | no value → no value |

</div>

<img src="../../figs/simulation-fix/after-wave-1/H07-C.webp" alt="Crystals: pulse integral over peak: the simulation gives no value" loading="lazy" />

*Entries in a panel: data 15 382 642 to 43 555 457, simulation 0 to 0.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/H07-C.csv)

<a id="H01-G"></a>

### Glass: median energy of the blocks of π⁰ photons

Reference (`H01-G`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| glass, 0.5-1 GeV | 52.86 | 52.12 | 52.35 | -0.19 | pass → pass |
| glass, 1-2 GeV | 53.14 | 51.26 | 51.02 | -0.80 | pass → open |
| glass, 2-4 GeV | 55.84 | 58.16 | 58.22 | +0.86 | open → open |
| glass, above 4 GeV | 65.59 | 75.29 | 75.58 | +3.05 | fail → fail |

</div>

<img src="../../figs/simulation-fix/after-wave-1/H01-G.webp" alt="Glass: median energy of the blocks of π⁰ photons, above 4 GeV: 75.6 MeV in simulation, 65.6 MeV in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/H01-G-trend.webp" alt="Glass: median energy of the blocks of π⁰ photons, above 4 GeV: 75.6 MeV in simulation, 65.6 MeV in data" loading="lazy" />

*Entries in a panel: data 98 426 to 931 296, simulation 17 875 to 178 723. Outside the drawn range: 13.1 to 19.4% of data, 13.7 to 18.5% of the simulation.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/H01-G.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/H01-G-trend.csv)

<a id="H02-G"></a>

### Glass: lower edge of the block energies of π⁰ photons (5% point)

Reference (`H02-G`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| glass | 16.16 | 16.75 | 16.78 | +0.77 | pass → pass |

</div>

<img src="../../figs/simulation-fix/after-wave-1/H02-G.webp" alt="Glass: lower edge of the block energies of π⁰ photons (5% point): 16.8 MeV in simulation, 16.2 MeV in data" loading="lazy" />

*Entries: data 1 719 466, simulation 334 103. Outside the drawn range: 38.3% of data, 39.4% of the simulation.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/H02-G.csv)

<a id="H03-G"></a>

### Glass: blocks above 10 MeV in a π⁰ photon

Reference (`H03-G`):

<div style="overflow-x:auto">

| Bin | Data | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| inner, 0.5-1 GeV | 4.897 | 5.163 | 5.178 | +0.80 | pass → pass |
| inner, 1-2 GeV | 7.071 | 7.687 | 7.695 | +1.78 | fail → fail |
| inner, 2-4 GeV | 9.968 | 10.94 | 10.93 | +2.76 | fail → fail |
| inner, above 4 GeV | 12.8 | 13.5 | 13.51 | +2.04 | fail → fail |
| at boundary, 0.5-1 GeV | 3.899 | 3.876 | 3.876 | -0.07 | pass → pass |
| at boundary, 1-2 GeV | 4.843 | 5.015 | 5.012 | +0.48 | pass → pass |
| at boundary, 2-4 GeV | 6.078 | 6.317 | 6.311 | +0.67 | pass → pass |
| at boundary, above 4 GeV | 7.314 | 7.279 | 7.318 | +0.01 | pass → pass |

</div>

<img src="../../figs/simulation-fix/after-wave-1/H03-G.webp" alt="Glass: blocks above 10 MeV in a π⁰ photon, inner, 2-4 GeV: 10.9 in simulation, 9.97 in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/H03-G-trend.webp" alt="Glass: blocks above 10 MeV in a π⁰ photon, inner, 2-4 GeV: 10.9 in simulation, 9.97 in data" loading="lazy" />

*Entries in a panel: data 9 819 to 53 464, simulation 1 873 to 9 376. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/H03-G.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/H03-G-trend.csv)

<a id="H04-G"></a>

### Glass: blocks above 30 MeV in a π⁰ photon

Reference (`H04-G`):

<div style="overflow-x:auto">

| Bin | Data | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| inner, 0.5-1 GeV | 3.451 | 3.552 | 3.573 | +0.49 | pass → pass |
| inner, 1-2 GeV | 4.986 | 5.356 | 5.354 | +1.47 | fail → fail |
| inner, 2-4 GeV | 7.283 | 8.244 | 8.242 | +3.83 | fail → fail |
| inner, above 4 GeV | 10.08 | 11.35 | 11.36 | +5.13 | fail → fail |
| at boundary, 0.5-1 GeV | 2.776 | 2.743 | 2.759 | -0.07 | pass → pass |
| at boundary, 1-2 GeV | 3.446 | 3.527 | 3.521 | +0.30 | pass → pass |
| at boundary, 2-4 GeV | 4.363 | 4.574 | 4.574 | +0.84 | open → open |
| at boundary, above 4 GeV | 5.463 | 5.604 | 5.644 | +0.73 | pass → pass |

</div>

<img src="../../figs/simulation-fix/after-wave-1/H04-G.webp" alt="Glass: blocks above 30 MeV in a π⁰ photon, inner, above 4 GeV: 11.4 in simulation, 10.1 in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/H04-G-trend.webp" alt="Glass: blocks above 30 MeV in a π⁰ photon, inner, above 4 GeV: 11.4 in simulation, 10.1 in data" loading="lazy" />

*Entries in a panel: data 9 819 to 53 464, simulation 1 873 to 9 376. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/H04-G.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/H04-G-trend.csv)

<a id="H05-G"></a>

### Glass: hits in time per event

Reference (`H05-G`):

<div style="overflow-x:auto">

| Bin | Data | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| all | 11.91 | 15.33 | 14.94 | +5.10 | fail → fail |

</div>

<img src="../../figs/simulation-fix/after-wave-1/H05-G-values.webp" alt="Glass: hits in time per event: 14.9 in simulation, 11.9 in data" loading="lazy" />

*No spectrum, under 1 000 simulated entries: all. The points are the values of the criterion with their errors.* [Numbers of the values](../../figs/simulation-fix/after-wave-1/H05-G-values.csv)

<a id="H06-G"></a>

### Glass: hits out of time per event

Reference (`H06-G`):

<div style="overflow-x:auto">

| Bin | Data | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| all | 3.461 | 0.04233 | 3.022 | -1.70 | fail → open |

</div>

<img src="../../figs/simulation-fix/after-wave-1/H06-G-values.webp" alt="Glass: hits out of time per event: 3.02 in simulation, 3.46 in data" loading="lazy" />

*No spectrum, under 1 000 simulated entries: all. The points are the values of the criterion with their errors.* [Numbers of the values](../../figs/simulation-fix/after-wave-1/H06-G-values.csv)

<a id="H07-G"></a>

### Glass: pulse integral over peak

Reference (`H07-G`):

<div style="overflow-x:auto">

| Bin | Data | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| glass, 10-100 MeV | 14.69 | - | - | - | no value → no value |
| glass, above 100 MeV | 9.763 | - | - | - | no value → no value |

</div>

<img src="../../figs/simulation-fix/after-wave-1/H07-G.webp" alt="Glass: pulse integral over peak: the simulation gives no value" loading="lazy" />

*Entries in a panel: data 14 340 058 to 42 305 222, simulation 0 to 0.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/H07-G.csv)

## Showers

<a id="S01-C"></a>

### Crystals: share of a π⁰ photon's energy in its largest block

Reference (`S01-C`):

<div style="overflow-x:auto">

| Bin | Data | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| inner, 0.5-1 GeV | 0.6913 | 0.6984 | 0.6984 | +0.21 | pass → pass |
| inner, 1-2 GeV | 0.6715 | 0.6756 | 0.6752 | +0.11 | pass → pass |
| inner, 2-4 GeV | 0.6577 | 0.6645 | 0.6645 | +0.21 | pass → pass |
| inner, above 4 GeV | 0.6482 | 0.6584 | 0.6582 | +0.31 | pass → pass |
| at boundary, 0.5-1 GeV | 0.75 | 0.7391 | 0.7386 | -0.30 | open → open |
| at boundary, 1-2 GeV | 0.6958 | 0.6853 | 0.6931 | -0.08 | pass → pass |
| at boundary, 2-4 GeV | 0.6365 | - | - | - | no value → no value |
| at boundary, above 4 GeV | 0.5768 | - | - | - | no value → no value |

</div>

<img src="../../figs/simulation-fix/after-wave-1/S01-C.webp" alt="Crystals: share of a π⁰ photon's energy in its largest block, inner, above 4 GeV: 0.658 in simulation, 0.648 in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/S01-C-trend.webp" alt="Crystals: share of a π⁰ photon's energy in its largest block, inner, above 4 GeV: 0.658 in simulation, 0.648 in data" loading="lazy" />

*Entries in a panel: data 19 714 to 246 626, simulation 3 523 to 40 348. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV; at boundary, 1-2 GeV; at boundary, 2-4 GeV. Not drawn, under 1 000 entries in data: at boundary, above 4 GeV.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/S01-C.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/S01-C-trend.csv)

<a id="S02-C"></a>

### Crystals: width of a π⁰ photon's shower

Reference (`S02-C`):

<div style="overflow-x:auto">

| Bin | Data | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| inner, 0.5-1 GeV | 0.5216 | 0.5243 | 0.5259 | +0.17 | pass → pass |
| inner, 1-2 GeV | 0.5653 | 0.5719 | 0.5725 | +0.26 | pass → pass |
| inner, 2-4 GeV | 0.6084 | 0.6152 | 0.6155 | +0.23 | pass → pass |
| inner, above 4 GeV | 0.6555 | 0.6587 | 0.6589 | +0.10 | pass → pass |
| at boundary, 0.5-1 GeV | 0.4477 | 0.4686 | 0.4688 | +0.94 | open → open |
| at boundary, 1-2 GeV | 0.515 | 0.5312 | 0.5248 | +0.38 | open → pass |
| at boundary, 2-4 GeV | 0.5808 | - | - | - | no value → no value |
| at boundary, above 4 GeV | 0.6302 | - | - | - | no value → no value |

</div>

<img src="../../figs/simulation-fix/after-wave-1/S02-C.webp" alt="Crystals: width of a π⁰ photon's shower, inner, 1-2 GeV: 0.573 in simulation, 0.565 in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/S02-C-trend.webp" alt="Crystals: width of a π⁰ photon's shower, at boundary, 0.5-1 GeV: 0.469 in simulation, 0.448 in data" loading="lazy" />

*Entries in a panel: data 19 714 to 246 626, simulation 3 523 to 40 348. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV; at boundary, 1-2 GeV; at boundary, 2-4 GeV. Not drawn, under 1 000 entries in data: at boundary, above 4 GeV.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/S02-C.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/S02-C-trend.csv)

<a id="S03-C"></a>

### Crystals: share of the energy within one pitch of the centre

Reference (`S03-C`):

<div style="overflow-x:auto">

| Bin | Data | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| inner, 0.5-1 GeV | 0.9407 | 0.9371 | 0.9362 | -0.10 | pass → pass |
| inner, 1-2 GeV | 0.9141 | 0.9102 | 0.9099 | -0.09 | pass → pass |
| inner, 2-4 GeV | 0.8902 | 0.8869 | 0.887 | -0.07 | pass → pass |
| inner, above 4 GeV | 0.8731 | 0.8721 | 0.872 | -0.02 | pass → pass |
| at boundary, 0.5-1 GeV | 0.9647 | 0.9602 | 0.962 | -0.06 | pass → pass |
| at boundary, 1-2 GeV | 0.9443 | 0.9376 | 0.9419 | -0.05 | pass → pass |
| at boundary, 2-4 GeV | 0.9225 | - | - | - | no value → no value |
| at boundary, above 4 GeV | 0.9072 | - | - | - | no value → no value |

</div>

<img src="../../figs/simulation-fix/after-wave-1/S03-C.webp" alt="Crystals: share of the energy within one pitch of the centre, inner, 0.5-1 GeV: 0.936 in simulation, 0.941 in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/S03-C-trend.webp" alt="Crystals: share of the energy within one pitch of the centre, inner, 0.5-1 GeV: 0.936 in simulation, 0.941 in data" loading="lazy" />

*Entries in a panel: data 19 714 to 246 626, simulation 3 523 to 40 348. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV; at boundary, 1-2 GeV; at boundary, 2-4 GeV. Not drawn, under 1 000 entries in data: at boundary, above 4 GeV.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/S03-C.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/S03-C-trend.csv)

<a id="S01i-C"></a>

### Crystals: share of a π⁰ photon's energy in its largest block, ILRECO

Reference (`S01i-C`):

<div style="overflow-x:auto">

| Bin | Data | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| inner, 0.5-1 GeV | 0.6938 | 0.7002 | 0.7013 | +0.22 | pass → pass |
| inner, 1-2 GeV | 0.6738 | 0.6768 | 0.6763 | +0.07 | pass → pass |
| inner, 2-4 GeV | 0.66 | 0.6641 | 0.664 | +0.12 | pass → pass |
| inner, above 4 GeV | 0.6483 | 0.6562 | 0.6559 | +0.23 | pass → pass |
| at boundary, 0.5-1 GeV | 0.694 | 0.6703 | 0.6664 | -0.79 | open → open |
| at boundary, 1-2 GeV | 0.6701 | 0.6594 | 0.6639 | -0.19 | pass → pass |
| at boundary, 2-4 GeV | 0.6561 | 0.6498 | 0.6493 | -0.21 | pass → pass |
| at boundary, above 4 GeV | 0.6345 | 0.6285 | 0.6276 | -0.22 | pass → pass |

</div>

<img src="../../figs/simulation-fix/after-wave-1/S01i-C.webp" alt="Crystals: share of a π⁰ photon's energy in its largest block, ILRECO, inner, above 4 GeV: 0.656 in simulation, 0.648 in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/S01i-C-trend.webp" alt="Crystals: share of a π⁰ photon's energy in its largest block, ILRECO, at boundary, 0.5-1 GeV: 0.666 in simulation, 0.694 in data" loading="lazy" />

*Entries in a panel: data 7 332 to 250 949, simulation 1 420 to 41 990. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV; at boundary, 1-2 GeV.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/S01i-C.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/S01i-C-trend.csv)

<a id="S02i-C"></a>

### Crystals: width of a π⁰ photon's shower, ILRECO

Reference (`S02i-C`):

<div style="overflow-x:auto">

| Bin | Data | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| inner, 0.5-1 GeV | 0.5134 | 0.5177 | 0.5175 | +0.16 | pass → pass |
| inner, 1-2 GeV | 0.5611 | 0.5695 | 0.5703 | +0.33 | pass → pass |
| inner, 2-4 GeV | 0.6087 | 0.619 | 0.6193 | +0.35 | pass → pass |
| inner, above 4 GeV | 0.6612 | 0.6702 | 0.6704 | +0.28 | pass → pass |
| at boundary, 0.5-1 GeV | 0.6643 | 0.7023 | 0.7082 | +1.32 | open → open |
| at boundary, 1-2 GeV | 0.7432 | 0.8033 | 0.7966 | +1.44 | open → open |
| at boundary, 2-4 GeV | 0.8125 | 0.8899 | 0.8917 | +1.95 | fail → fail |
| at boundary, above 4 GeV | 0.9034 | 0.9982 | 1 | +2.14 | fail → fail |

</div>

<img src="../../figs/simulation-fix/after-wave-1/S02i-C.webp" alt="Crystals: width of a π⁰ photon's shower, ILRECO, at boundary, above 4 GeV: 1 in simulation, 0.903 in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/S02i-C-trend.webp" alt="Crystals: width of a π⁰ photon's shower, ILRECO, at boundary, above 4 GeV: 1 in simulation, 0.903 in data" loading="lazy" />

*Entries in a panel: data 7 332 to 250 949, simulation 1 420 to 41 990. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV; at boundary, 1-2 GeV. Outside the drawn range: 0.9% of the simulation.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/S02i-C.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/S02i-C-trend.csv)

<a id="S03i-C"></a>

### Crystals: share of the energy within one pitch of the centre, ILRECO

Reference (`S03i-C`):

<div style="overflow-x:auto">

| Bin | Data | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| inner, 0.5-1 GeV | 0.945 | 0.9404 | 0.9403 | -0.10 | pass → pass |
| inner, 1-2 GeV | 0.9159 | 0.9115 | 0.9112 | -0.10 | pass → pass |
| inner, 2-4 GeV | 0.8905 | 0.8867 | 0.8868 | -0.08 | pass → pass |
| inner, above 4 GeV | 0.8727 | 0.871 | 0.8709 | -0.04 | pass → pass |
| at boundary, 0.5-1 GeV | 0.9461 | 0.9385 | 0.9372 | -0.19 | pass → pass |
| at boundary, 1-2 GeV | 0.9229 | 0.9118 | 0.9134 | -0.21 | pass → pass |
| at boundary, 2-4 GeV | 0.9009 | 0.888 | 0.8885 | -0.28 | pass → pass |
| at boundary, above 4 GeV | 0.8839 | 0.8681 | 0.8674 | -0.37 | pass → pass |

</div>

<img src="../../figs/simulation-fix/after-wave-1/S03i-C.webp" alt="Crystals: share of the energy within one pitch of the centre, ILRECO, at boundary, above 4 GeV: 0.867 in simulation, 0.884 in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/S03i-C-trend.webp" alt="Crystals: share of the energy within one pitch of the centre, ILRECO, at boundary, above 4 GeV: 0.867 in simulation, 0.884 in data" loading="lazy" />

*Entries in a panel: data 7 332 to 250 949, simulation 1 420 to 41 990. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV; at boundary, 1-2 GeV.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/S03i-C.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/S03i-C-trend.csv)

<a id="S01-G"></a>

### Glass: share of a π⁰ photon's energy in its largest block

Reference (`S01-G`):

<div style="overflow-x:auto">

| Bin | Data | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| inner, 0.5-1 GeV | 0.6337 | 0.6328 | 0.6309 | -0.09 | pass → pass |
| inner, 1-2 GeV | 0.6088 | 0.6089 | 0.6096 | +0.03 | pass → pass |
| inner, 2-4 GeV | 0.5894 | 0.5885 | 0.5885 | -0.03 | pass → pass |
| inner, above 4 GeV | 0.5696 | 0.5832 | 0.5828 | +0.47 | pass → pass |
| at boundary, 0.5-1 GeV | 0.7144 | 0.7119 | 0.709 | -0.15 | pass → pass |
| at boundary, 1-2 GeV | 0.6955 | 0.6807 | 0.6811 | -0.42 | pass → pass |
| at boundary, 2-4 GeV | 0.6671 | 0.6389 | 0.6391 | -0.84 | pass → pass |
| at boundary, above 4 GeV | 0.6253 | 0.599 | 0.6001 | -0.81 | pass → pass |

</div>

<img src="../../figs/simulation-fix/after-wave-1/S01-G.webp" alt="Glass: share of a π⁰ photon's energy in its largest block, at boundary, 2-4 GeV: 0.639 in simulation, 0.667 in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/S01-G-trend.webp" alt="Glass: share of a π⁰ photon's energy in its largest block, at boundary, 2-4 GeV: 0.639 in simulation, 0.667 in data" loading="lazy" />

*Entries in a panel: data 9 819 to 53 464, simulation 1 873 to 9 376. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/S01-G.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/S01-G-trend.csv)

<a id="S02-G"></a>

### Glass: width of a π⁰ photon's shower

Reference (`S02-G`):

<div style="overflow-x:auto">

| Bin | Data | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| inner, 0.5-1 GeV | 0.5767 | 0.605 | 0.607 | +1.05 | open → open |
| inner, 1-2 GeV | 0.6281 | 0.6562 | 0.656 | +0.89 | open → open |
| inner, 2-4 GeV | 0.6701 | 0.7011 | 0.701 | +0.92 | pass → pass |
| inner, above 4 GeV | 0.6981 | 0.7199 | 0.7202 | +0.63 | pass → pass |
| at boundary, 0.5-1 GeV | 0.4901 | 0.514 | 0.5156 | +1.04 | open → open |
| at boundary, 1-2 GeV | 0.5327 | 0.5628 | 0.5615 | +1.08 | open → open |
| at boundary, 2-4 GeV | 0.5784 | 0.6231 | 0.623 | +1.54 | fail → fail |
| at boundary, above 4 GeV | 0.6308 | 0.6772 | 0.6766 | +1.45 | fail → fail |

</div>

<img src="../../figs/simulation-fix/after-wave-1/S02-G.webp" alt="Glass: width of a π⁰ photon's shower, at boundary, 2-4 GeV: 0.623 in simulation, 0.578 in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/S02-G-trend.webp" alt="Glass: width of a π⁰ photon's shower, at boundary, 2-4 GeV: 0.623 in simulation, 0.578 in data" loading="lazy" />

*Entries in a panel: data 9 819 to 53 464, simulation 1 873 to 9 376. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV. Outside the drawn range: 0.6% of the simulation.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/S02-G.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/S02-G-trend.csv)

<a id="S03-G"></a>

### Glass: share of the energy within one pitch of the centre

Reference (`S03-G`):

<div style="overflow-x:auto">

| Bin | Data | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| inner, 0.5-1 GeV | 0.9183 | 0.9019 | 0.9012 | -0.37 | pass → pass |
| inner, 1-2 GeV | 0.8913 | 0.8719 | 0.8716 | -0.44 | pass → pass |
| inner, 2-4 GeV | 0.8706 | 0.8506 | 0.8509 | -0.45 | pass → pass |
| inner, above 4 GeV | 0.8591 | 0.8432 | 0.8431 | -0.37 | pass → pass |
| at boundary, 0.5-1 GeV | 0.9481 | 0.94 | 0.9399 | -0.17 | pass → pass |
| at boundary, 1-2 GeV | 0.9323 | 0.9187 | 0.9192 | -0.28 | pass → pass |
| at boundary, 2-4 GeV | 0.912 | 0.89 | 0.8898 | -0.49 | pass → pass |
| at boundary, above 4 GeV | 0.8887 | 0.8606 | 0.8608 | -0.63 | pass → pass |

</div>

<img src="../../figs/simulation-fix/after-wave-1/S03-G.webp" alt="Glass: share of the energy within one pitch of the centre, at boundary, above 4 GeV: 0.861 in simulation, 0.889 in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/S03-G-trend.webp" alt="Glass: share of the energy within one pitch of the centre, at boundary, above 4 GeV: 0.861 in simulation, 0.889 in data" loading="lazy" />

*Entries in a panel: data 9 819 to 53 464, simulation 1 873 to 9 376. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/S03-G.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/S03-G-trend.csv)

<a id="S01i-G"></a>

### Glass: share of a π⁰ photon's energy in its largest block, ILRECO

Reference (`S01i-G`):

<div style="overflow-x:auto">

| Bin | Data | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| inner, 0.5-1 GeV | 0.6395 | 0.632 | 0.63 | -0.30 | pass → pass |
| inner, 1-2 GeV | 0.6112 | 0.604 | 0.6049 | -0.21 | pass → pass |
| inner, 2-4 GeV | 0.5875 | 0.5808 | 0.5807 | -0.23 | pass → pass |
| inner, above 4 GeV | 0.5653 | 0.5724 | 0.5719 | +0.24 | pass → pass |
| at boundary, 0.5-1 GeV | 0.6924 | 0.6792 | 0.6744 | -0.52 | pass → pass |
| at boundary, 1-2 GeV | 0.6735 | 0.6597 | 0.6594 | -0.42 | pass → pass |
| at boundary, 2-4 GeV | 0.659 | 0.6395 | 0.6395 | -0.59 | pass → pass |
| at boundary, above 4 GeV | 0.637 | 0.6305 | 0.6304 | -0.21 | pass → pass |

</div>

<img src="../../figs/simulation-fix/after-wave-1/S01i-G.webp" alt="Glass: share of a π⁰ photon's energy in its largest block, ILRECO, at boundary, 2-4 GeV: 0.639 in simulation, 0.659 in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/S01i-G-trend.webp" alt="Glass: share of a π⁰ photon's energy in its largest block, ILRECO, at boundary, 2-4 GeV: 0.639 in simulation, 0.659 in data" loading="lazy" />

*Entries in a panel: data 7 511 to 53 164, simulation 1 399 to 9 232. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/S01i-G.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/S01i-G-trend.csv)

<a id="S02i-G"></a>

### Glass: width of a π⁰ photon's shower, ILRECO

Reference (`S02i-G`):

<div style="overflow-x:auto">

| Bin | Data | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| inner, 0.5-1 GeV | 0.5853 | 0.6078 | 0.6104 | +0.86 | pass → open |
| inner, 1-2 GeV | 0.6466 | 0.6838 | 0.6835 | +1.14 | open → open |
| inner, 2-4 GeV | 0.7076 | 0.7641 | 0.7637 | +1.59 | fail → fail |
| inner, above 4 GeV | 0.7493 | 0.8043 | 0.8053 | +1.49 | fail → fail |
| at boundary, 0.5-1 GeV | 0.5187 | 0.5428 | 0.5462 | +1.06 | open → open |
| at boundary, 1-2 GeV | 0.5633 | 0.597 | 0.5966 | +1.18 | open → open |
| at boundary, 2-4 GeV | 0.6054 | 0.6577 | 0.658 | +1.74 | fail → fail |
| at boundary, above 4 GeV | 0.6484 | 0.6959 | 0.6961 | +1.47 | fail → fail |

</div>

<img src="../../figs/simulation-fix/after-wave-1/S02i-G.webp" alt="Glass: width of a π⁰ photon's shower, ILRECO, at boundary, 2-4 GeV: 0.658 in simulation, 0.605 in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/S02i-G-trend.webp" alt="Glass: width of a π⁰ photon's shower, ILRECO, at boundary, 2-4 GeV: 0.658 in simulation, 0.605 in data" loading="lazy" />

*Entries in a panel: data 7 511 to 53 164, simulation 1 399 to 9 232. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV. Outside the drawn range: 0.8 to 1.1% of the simulation.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/S02i-G.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/S02i-G-trend.csv)

<a id="S03i-G"></a>

### Glass: share of the energy within one pitch of the centre, ILRECO

Reference (`S03i-G`):

<div style="overflow-x:auto">

| Bin | Data | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| inner, 0.5-1 GeV | 0.9169 | 0.9022 | 0.901 | -0.35 | pass → pass |
| inner, 1-2 GeV | 0.8869 | 0.8657 | 0.8655 | -0.48 | pass → pass |
| inner, 2-4 GeV | 0.8627 | 0.8379 | 0.8383 | -0.57 | pass → pass |
| inner, above 4 GeV | 0.8497 | 0.827 | 0.8267 | -0.54 | pass → pass |
| at boundary, 0.5-1 GeV | 0.9098 | 0.8946 | 0.8936 | -0.36 | pass → pass |
| at boundary, 1-2 GeV | 0.888 | 0.868 | 0.8684 | -0.44 | pass → pass |
| at boundary, 2-4 GeV | 0.8712 | 0.8452 | 0.8454 | -0.59 | pass → pass |
| at boundary, above 4 GeV | 0.861 | 0.8354 | 0.8354 | -0.60 | pass → pass |

</div>

<img src="../../figs/simulation-fix/after-wave-1/S03i-G.webp" alt="Glass: share of the energy within one pitch of the centre, ILRECO, at boundary, above 4 GeV: 0.835 in simulation, 0.861 in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/S03i-G-trend.webp" alt="Glass: share of the energy within one pitch of the centre, ILRECO, at boundary, above 4 GeV: 0.835 in simulation, 0.861 in data" loading="lazy" />

*Entries in a panel: data 7 511 to 53 164, simulation 1 399 to 9 232. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/S03i-G.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/S03i-G-trend.csv)

## Reference decays

<a id="D01-C"></a><a id="D02-C"></a>

### Pi0, both photons in crystals: peak position and peak width

Peak position (`D01-C`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| both photons in crystals, 0.5-1 GeV | 134.3 | 134.7 | 134.8 | +0.73 | open → open |
| both photons in crystals, 1-2 GeV | 134.4 | 135.1 | 135.1 | +1.05 | open → open |
| both photons in crystals, 2-4 GeV | 134.5 | 135.2 | 135.2 | +1.01 | open → open |

</div>

Peak width (`D02-C`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| both photons in crystals, 0.5-1 GeV | 4.855 | 4.018 | 4.032 | -3.39 | fail → fail |
| both photons in crystals, 1-2 GeV | 3.943 | 3.504 | 3.532 | -2.09 | fail → fail |
| both photons in crystals, 2-4 GeV | 3.675 | 3.341 | 3.346 | -1.79 | fail → fail |

</div>

<img src="../../figs/simulation-fix/after-wave-1/D01-C.webp" alt="π⁰, both photons in crystals: peak width, 0.5-1 GeV: 4.032 MeV in simulation, 4.855 MeV in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/D01-C-trend.webp" alt="π⁰, both photons in crystals: peak width, 0.5-1 GeV: 4.032 MeV in simulation, 4.855 MeV in data" loading="lazy" />

*Entries in a panel: data 18 179 to 101 986, simulation 2 795 to 15 967. Outside the drawn range: 2.9 to 30.8% of data, 0.9 to 6.7% of the simulation.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/D01-C.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/D01-C-trend.csv)

<a id="D03-C"></a><a id="D04-C"></a>

### Eta, both photons in crystals: peak position and peak width

Peak position (`D03-C`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| both photons in crystals | 543.7 | 547.6 | 547.4 | +1.33 | open → open |

</div>

Peak width (`D04-C`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| both photons in crystals | 12.56 | 12.15 | 12.06 | -0.79 | open → open |

</div>

<img src="../../figs/simulation-fix/after-wave-1/D03-C.webp" alt="η, both photons in crystals: peak position: 547.4 MeV in simulation, 543.7 MeV in data" loading="lazy" />

*Entries: data 2 302, simulation 1 113. Outside the drawn range: 99.1% of data, 30.6% of the simulation.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/D03-C.csv)

<a id="D01i-C"></a><a id="D02i-C"></a>

### Pi0, both photons in crystals: peak position, ILRECO and peak width, ILRECO

Peak position, ILRECO (`D01i-C`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| both photons in crystals, 0.5-1 GeV | 134.5 | 135.3 | 135.3 | +1.20 | open → open |
| both photons in crystals, 1-2 GeV | 134.6 | 135.5 | 135.5 | +1.45 | fail → fail |
| both photons in crystals, 2-4 GeV | 134.7 | 135.7 | 135.7 | +1.43 | fail → fail |

</div>

Peak width, ILRECO (`D02i-C`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| both photons in crystals, 0.5-1 GeV | 4.719 | 4.033 | 4.039 | -2.88 | fail → fail |
| both photons in crystals, 1-2 GeV | 3.84 | 3.524 | 3.532 | -1.61 | fail → fail |
| both photons in crystals, 2-4 GeV | 3.499 | 3.294 | 3.306 | -1.10 | open → open |

</div>

<img src="../../figs/simulation-fix/after-wave-1/D01i-C.webp" alt="π⁰, both photons in crystals: peak width, ILRECO, 0.5-1 GeV: 4.039 MeV in simulation, 4.719 MeV in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/D01i-C-trend.webp" alt="π⁰, both photons in crystals: peak width, ILRECO, 0.5-1 GeV: 4.039 MeV in simulation, 4.719 MeV in data" loading="lazy" />

*Entries in a panel: data 20 220 to 112 215, simulation 3 215 to 18 456. Outside the drawn range: 3 to 9.4% of data, 0.5 to 2.2% of the simulation.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/D01i-C.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/D01i-C-trend.csv)

<a id="D03i-C"></a><a id="D04i-C"></a>

### Eta, both photons in crystals: peak position, ILRECO and peak width, ILRECO

Peak position, ILRECO (`D03i-C`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| both photons in crystals | 541.4 | 550.4 | 550.2 | +3.26 | fail → fail |

</div>

Peak width, ILRECO (`D04i-C`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| both photons in crystals | 13.38 | 11.33 | 11.42 | -2.93 | fail → fail |

</div>

<img src="../../figs/simulation-fix/after-wave-1/D03i-C.webp" alt="η, both photons in crystals: peak position, ILRECO: 550.2 MeV in simulation, 541.4 MeV in data" loading="lazy" />

*Entries: data 3 898, simulation 2 454. Outside the drawn range: 98.6% of data, 3.4% of the simulation.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/D03i-C.csv)

<a id="D01-G"></a><a id="D02-G"></a>

### Pi0, both photons in glass: peak position and peak width

Peak position (`D01-G`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| both photons in glass, 0.5-1 GeV | 134.7 | 136.1 | 135.9 | +1.86 | open → open |
| both photons in glass, 1-2 GeV | 135.2 | 137.3 | 137.3 | +3.07 | fail → fail |
| both photons in glass, 2-4 GeV | 136.6 | 137.4 | 137.4 | +1.21 | open → open |

</div>

Peak width (`D02-G`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| both photons in glass, 0.5-1 GeV | 8.302 | 8.255 | 8.169 | -0.32 | open → open |
| both photons in glass, 1-2 GeV | 7.888 | 7.405 | 7.327 | -1.42 | open → open |
| both photons in glass, 2-4 GeV | 7.99 | 7.256 | 7.289 | -1.76 | fail → fail |

</div>

<img src="../../figs/simulation-fix/after-wave-1/D01-G.webp" alt="π⁰, both photons in glass: peak position, 1-2 GeV: 137.3 MeV in simulation, 135.2 MeV in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/D01-G-trend.webp" alt="π⁰, both photons in glass: peak position, 1-2 GeV: 137.3 MeV in simulation, 135.2 MeV in data" loading="lazy" />

*Entries in a panel: data 7 871 to 30 214, simulation 1 501 to 5 531. Outside the drawn range: 41 to 47.3% of data, 0.5 to 2.2% of the simulation.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/D01-G.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/D01-G-trend.csv)

<a id="D03-G"></a><a id="D04-G"></a>

### Eta, both photons in glass: peak position and peak width

Peak position (`D03-G`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| both photons in glass | 550.1 | 557.2 | 557.2 | +2.55 | fail → fail |

</div>

Peak width (`D04-G`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| both photons in glass | 24.59 | 25.49 | 25.45 | +0.61 | open → open |

</div>

<img src="../../figs/simulation-fix/after-wave-1/D03-G.webp" alt="η, both photons in glass: peak position: 557.2 MeV in simulation, 550.1 MeV in data" loading="lazy" />

*Entries: data 35 457, simulation 17 168. Outside the drawn range: 77.9% of data, 1.2% of the simulation.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/D03-G.csv)

<a id="D01i-G"></a><a id="D02i-G"></a>

### Pi0, both photons in glass: peak position, ILRECO and peak width, ILRECO

Peak position, ILRECO (`D01i-G`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| both photons in glass, 0.5-1 GeV | 134.3 | 134.2 | 134.1 | -0.38 | open → open |
| both photons in glass, 1-2 GeV | 135 | 135.1 | 135.1 | +0.25 | pass → pass |
| both photons in glass, 2-4 GeV | 136.7 | 135.8 | 135.8 | -1.34 | open → open |

</div>

Peak width, ILRECO (`D02i-G`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| both photons in glass, 0.5-1 GeV | 8.065 | 8.207 | 8.065 | +0.00 | open → open |
| both photons in glass, 1-2 GeV | 7.746 | 7.283 | 7.275 | -1.22 | open → open |
| both photons in glass, 2-4 GeV | 7.887 | 7.105 | 7.111 | -1.97 | fail → fail |

</div>

<img src="../../figs/simulation-fix/after-wave-1/D01i-G.webp" alt="π⁰, both photons in glass: peak width, ILRECO, 2-4 GeV: 7.111 MeV in simulation, 7.887 MeV in data" loading="lazy" />

<img src="../../figs/simulation-fix/after-wave-1/D01i-G-trend.webp" alt="π⁰, both photons in glass: peak width, ILRECO, 2-4 GeV: 7.111 MeV in simulation, 7.887 MeV in data" loading="lazy" />

*Entries in a panel: data 6 790 to 26 077, simulation 1 213 to 4 522. Outside the drawn range: 40.5 to 46.2% of data, 0.9% of the simulation.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/D01i-G.csv), [numbers of the values](../../figs/simulation-fix/after-wave-1/D01i-G-trend.csv)

<a id="D03i-G"></a><a id="D04i-G"></a>

### Eta, both photons in glass: peak position, ILRECO and peak width, ILRECO

Peak position, ILRECO (`D03i-G`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| both photons in glass | 549.6 | 548.4 | 548.2 | -0.49 | pass → open |

</div>

Peak width, ILRECO (`D04i-G`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| both photons in glass | 25.11 | 25.97 | 25.99 | +0.70 | open → open |

</div>

<img src="../../figs/simulation-fix/after-wave-1/D03i-G.webp" alt="η, both photons in glass: peak width, ILRECO: 25.99 MeV in simulation, 25.11 MeV in data" loading="lazy" />

*Entries: data 28 401, simulation 12 978. Outside the drawn range: 79% of data.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/D03i-G.csv)

<a id="D05"></a><a id="D06"></a>

### Eta to three π⁰: peak position and peak width

Peak position (`D05`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| all | 549.4 | 549.2 | 549 | -0.09 | pass → pass |

</div>

Peak width (`D06`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| all | 17.62 | 18.03 | 18.11 | +0.40 | open → open |

</div>

<img src="../../figs/simulation-fix/after-wave-1/D05.webp" alt="η → 3π⁰: peak width: 18.11 MeV in simulation, 17.62 MeV in data" loading="lazy" />

*Entries: data 6 466, simulation 1 156. Outside the drawn range: 17.5% of data.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/D05.csv)

## Boundary

<a id="B01"></a><a id="B02"></a>

### Pi0 with one photon on each side: peak position and peak width

Peak position (`B01`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| one photon on each side, all | 137 | 137.3 | 137.3 | +0.39 | pass → pass |

</div>

Peak width (`B02`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| one photon on each side, all | 6.963 | 6.621 | 6.642 | -0.92 | open → open |

</div>

<img src="../../figs/simulation-fix/after-wave-1/B01.webp" alt="π⁰ with one photon on each side: peak width: 6.642 MeV in simulation, 6.963 MeV in data" loading="lazy" />

*Entries: data 87 842, simulation 15 638. Outside the drawn range: 41.3% of data.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/B01.csv)

<a id="B03"></a><a id="B04"></a>

### Pi0 with a photon next to the boundary: peak position and peak width

Peak position (`B03`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| at boundary | 136.8 | 137.7 | 137.7 | +1.31 | open → open |

</div>

Peak width (`B04`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| at boundary | 7.263 | 6.754 | 6.754 | -1.40 | open → open |

</div>

<img src="../../figs/simulation-fix/after-wave-1/B03.webp" alt="π⁰ with a photon next to the boundary: peak width: 6.754 MeV in simulation, 7.263 MeV in data" loading="lazy" />

*Entries: data 69 900, simulation 13 368. Outside the drawn range: 25.7% of data.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/B03.csv)

<a id="B01i"></a><a id="B02i"></a>

### Pi0 with one photon on each side: peak position, ILRECO and peak width, ILRECO

Peak position, ILRECO (`B01i`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| one photon on each side, all | 137 | 135.8 | 135.8 | -1.72 | fail → fail |

</div>

Peak width, ILRECO (`B02i`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| one photon on each side, all | 7.32 | 6.85 | 6.903 | -1.14 | open → open |

</div>

<img src="../../figs/simulation-fix/after-wave-1/B01i.webp" alt="π⁰ with one photon on each side: peak position, ILRECO: 135.8 MeV in simulation, 137 MeV in data" loading="lazy" />

*Entries: data 79 213, simulation 13 615. Outside the drawn range: 46.4% of data.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/B01i.csv)

<a id="B03i"></a><a id="B04i"></a>

### Pi0 with a photon next to the boundary: peak position, ILRECO and peak width, ILRECO

Peak position, ILRECO (`B03i`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| at boundary | 135.8 | 136 | 136 | +0.27 | open → open |

</div>

Peak width, ILRECO (`B04i`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| at boundary | 7.017 | 6.572 | 6.598 | -1.19 | open → open |

</div>

<img src="../../figs/simulation-fix/after-wave-1/B03i.webp" alt="π⁰ with a photon next to the boundary: peak width, ILRECO: 6.598 MeV in simulation, 7.017 MeV in data" loading="lazy" />

*Entries: data 65 140, simulation 11 532. Outside the drawn range: 25.6% of data.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/B03i.csv)

<a id="B05"></a><a id="B06"></a>

### Time of the crystal photon minus the glass photon in a π⁰: centre and width

Centre (`B05`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| one photon on each side, all | 0.209 | 0.07245 | 0.0687 | -1.40 | fail → fail |

</div>

Width (`B06`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| one photon on each side, all | 0.4205 | 0.5205 | 0.3383 | -1.95 | fail → fail |

</div>

<img src="../../figs/simulation-fix/after-wave-1/B05.webp" alt="Time of the crystal photon minus the glass photon in a π⁰: width: 0.338 ns in simulation, 0.42 ns in data" loading="lazy" />

*Entries: data 84 632, simulation 15 455. Outside the drawn range: 2.3% of data.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/B05.csv)

<a id="B07"></a>

### Photons next to the boundary whose crystal and glass parts were merged: share

Reference (`B07`):

<div style="overflow-x:auto">

| Bin | Data (%) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| at boundary | 66.51 | 77.96 | 78 | +3.83 | fail → fail |

</div>

<img src="../../figs/simulation-fix/after-wave-1/B07.webp" alt="Photons next to the boundary whose crystal and glass parts were merged: share: 78% in simulation, 66.5% in data" loading="lazy" />

*Entries: data 70 815, simulation 13 872.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/B07.csv)

<a id="B08"></a>

### Merged photons: crystal part time minus glass part time, width

Reference (`B08`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| all | 0.9386 | 0.6016 | 0.5381 | -1.80 | fail → fail |

</div>

<img src="../../figs/simulation-fix/after-wave-1/B08.webp" alt="Merged photons: crystal part time minus glass part time, width: 0.538 ns in simulation, 0.939 ns in data" loading="lazy" />

*Entries: data 46 960, simulation 10 976. Outside the drawn range: 1.7% of data.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/B08.csv)

## Event level

<a id="E01"></a><a id="E02"></a>

### Events accepted without any vote for the bunch and votes for the bunch per event

Events accepted without any vote for the bunch (`E01`):

<div style="overflow-x:auto">

| Bin | Data (%) | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| all | 0.002422 | 0 | 0 | -0.00 | open → pass |

</div>

Votes for the bunch per event (`E02`):

<div style="overflow-x:auto">

| Bin | Data | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| all | 1.163 | 1.571 | 1.846 | +5.87 | fail → fail |

</div>

<img src="../../figs/simulation-fix/after-wave-1/E01-values.webp" alt="Votes for the bunch per event: 1.85 in simulation, 1.16 in data" loading="lazy" />

*No spectrum, under 1 000 simulated entries: all. The points are the values of the criterion with their errors.* [Numbers of the values](../../figs/simulation-fix/after-wave-1/E01-values.csv)

<a id="E03"></a>

### Neutral showers per event

Reference (`E03`):

<div style="overflow-x:auto">

| Bin | Data | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| all | 1.987 | 2.233 | 2.018 | +0.31 | open → open |

</div>

<img src="../../figs/simulation-fix/after-wave-1/E03-values.webp" alt="Neutral showers per event: 2.02 in simulation, 1.99 in data" loading="lazy" />

*No spectrum, under 1 000 simulated entries: all. The points are the values of the criterion with their errors.* [Numbers of the values](../../figs/simulation-fix/after-wave-1/E03-values.csv)

<a id="E04"></a>

### Beam photons per event within 10 ns

Reference (`E04`):

<div style="overflow-x:auto">

| Bin | Data | Before any fix | After wave 1 | Distance, tolerances | Result |
|---|---|---|---|---|---|
| all | 6.371 | 1 | 7 | +1.97 | fail → open |

</div>

<img src="../../figs/simulation-fix/after-wave-1/E04.webp" alt="Beam photons per event within 10 ns: 7 in simulation, 6.37 in data" loading="lazy" />

*Entries: data 37 592 408, simulation 2 924. Outside the drawn range: 82% of data, 81% of the simulation.* [Numbers of the spectrum](../../figs/simulation-fix/after-wave-1/E04.csv)

## Not verified

The criteria are read on the tuning runs, the same runs that give fixes their size. Agreement here is confirmed on separate runs only for accepted fixes. The simulation has no value for the pulse integral over peak, because it does not make a pulse shape.

## Sources

Score table `space-simulation/perf/table-states.csv`, criteria `space-simulation/criteria/criteria.md`.
