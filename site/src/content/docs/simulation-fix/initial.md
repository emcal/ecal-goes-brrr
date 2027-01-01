---
title: "Initial: before any fix"
description: "All criteria and plots of the simulation, state: initial: before any fix."
---

The simulation before any fix of this program: HDGeant4 `d254de11`, halld_sim `5686ed19`, hdds `a325c2f6`, the JeffersonLab state of 27 December 2026.

Data: 49 runs of the 2025-01 run period, default calibration of the collaboration (`default` variation, with the load of 23 December). Simulation: `mc` variation. Both: database copy `ccdb-2026-12-27.sqlite`, calibration time 2026-12-27 12:00:00, reconstruction `halld_recon` `c9d9ff4f9`.

Points are data. The line is the simulation, scaled to the number of data entries in the drawn range. The lower part of a panel is simulation minus data, divided by the combined statistical error. Dashed curves are fits. How the plots are made: [Framework](../framework/#how-to-read-the-plots). ILRECO is the second shower finder of the collaboration. Criteria marked ILRECO use its showers, all others the standard finder.

A bin passes when its distance from data plus 2 errors is inside the tolerance. It fails when the distance minus 3 errors is outside. It is open in between. It has no value when a peak fit or a median finds too few events on one side.

## Summary

<div style="overflow-x:auto">

| Family | Pass | Open | Fail | No value |
|---|---|---|---|---|
| Time | 51 | 17 | 78 | 9 |
| Hits | 16 | 8 | 18 | 8 |
| Showers | 69 | 13 | 8 | 6 |
| Reference decays | 3 | 18 | 13 | 0 |
| Boundary | 1 | 6 | 5 | 0 |
| Event level | 0 | 2 | 2 | 0 |
| All 351 bins | 140 | 64 | 124 | 23 |

</div>

## Time

<a id="T01-C"></a><a id="T02-C"></a>

### Crystals: centre of the time of hits in π⁰ photons against the bunch and width of hits in π⁰ photons against the bunch

Centre of the time of hits in π⁰ photons against the bunch (`T01-C`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| crystals, 30-100 MeV | 0.7267 | 1.209 | +2.41 | fail |
| crystals, 0.1-0.3 GeV | 1.041 | 1.224 | +0.91 | pass |
| crystals, 0.3-1 GeV | 1.276 | 1.285 | +0.04 | pass |
| crystals, above 1 GeV | 1.488 | 1.359 | -0.65 | pass |

</div>

Width of the time of hits in π⁰ photons against the bunch (`T02-C`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| crystals, 30-100 MeV | 0.7285 | 0.4224 | -4.20 | fail |
| crystals, 0.1-0.3 GeV | 0.3688 | 0.42 | +1.39 | fail |
| crystals, 0.3-1 GeV | 0.2647 | 0.4249 | +6.05 | fail |
| crystals, above 1 GeV | 0.2354 | 0.4173 | +7.73 | fail |

</div>

<img src="../../figs/simulation-fix/initial/T01-C.webp" alt="Crystals: width of the time of hits in π⁰ photons against the bunch, above 1 GeV: 0.417 ns in simulation, 0.235 ns in data" loading="lazy" />

<img src="../../figs/simulation-fix/initial/T01-C-trend.webp" alt="Crystals: width of the time of hits in π⁰ photons against the bunch, above 1 GeV: 0.417 ns in simulation, 0.235 ns in data" loading="lazy" />

*Entries in a panel: data 460 052 to 2 116 502, simulation 80 979 to 365 602. Outside the drawn range: 0.5 to 2.9% of data.* [Numbers of the spectrum](../../figs/simulation-fix/initial/T01-C.csv), [numbers of the values](../../figs/simulation-fix/initial/T01-C-trend.csv)

<a id="T03-C"></a>

### Crystals: share of hits in π⁰ photons more than 4 ns from the bunch

Reference (`T03-C`):

<div style="overflow-x:auto">

| Bin | Data (%) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| crystals, 30-100 MeV | 3.067 | 0.03446 | -1.98 | fail |
| crystals, 0.1-0.3 GeV | 0.6268 | 0.001297 | -2.00 | fail |
| crystals, 0.3-1 GeV | 0.1632 | 0 | -2.00 | fail |
| crystals, above 1 GeV | 0.134 | 0 | -2.00 | fail |

</div>

<img src="../../figs/simulation-fix/initial/T03-C.webp" alt="Crystals: share of hits in π⁰ photons more than 4 ns from the bunch, above 1 GeV: 0% in simulation, 0.134% in data" loading="lazy" />

<img src="../../figs/simulation-fix/initial/T03-C-trend.webp" alt="Crystals: share of hits in π⁰ photons more than 4 ns from the bunch, above 1 GeV: 0% in simulation, 0.134% in data" loading="lazy" />

*Entries in a panel: data 460 052 to 2 116 502, simulation 80 979 to 365 602.* [Numbers of the spectrum](../../figs/simulation-fix/initial/T03-C.csv), [numbers of the values](../../figs/simulation-fix/initial/T03-C-trend.csv)

<a id="T04-C"></a>

### Crystals: time of a photon's hits against its largest hit, width by distance

Reference (`T04-C`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| crystals, below 1.5 pitches | 0.5779 | 0.5722 | -0.10 | pass |
| crystals, 1.5-3 pitches | 0.9621 | 0.5824 | -3.95 | fail |
| crystals, above 3 pitches | 1.247 | - | - | no value |

</div>

<img src="../../figs/simulation-fix/initial/T04-C.webp" alt="Crystals: time of a photon's hits against its largest hit, width by distance, 1.5-3 pitches: 0.582 ns in simulation, 0.962 ns in data" loading="lazy" />

<img src="../../figs/simulation-fix/initial/T04-C-trend.webp" alt="Crystals: time of a photon's hits against its largest hit, width by distance, 1.5-3 pitches: 0.582 ns in simulation, 0.962 ns in data" loading="lazy" />

*Entries in a panel: data 1 242 280 to 3 009 326, simulation 286 416 to 552 741. No spectrum, under 1 000 simulated entries: crystals, above 3 pitches. Outside the drawn range: 2.1% of data.* [Numbers of the spectrum](../../figs/simulation-fix/initial/T04-C.csv), [numbers of the values](../../figs/simulation-fix/initial/T04-C-trend.csv)

<a id="T05-C"></a>

### Crystals: time of a photon's hits against its largest hit, centre by hit energy

Reference (`T05-C`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| crystals, 30-100 MeV | -0.8271 | -0.1704 | +3.28 | fail |
| crystals, 0.1-0.3 GeV | -0.5117 | -0.1553 | +1.78 | fail |
| crystals, 0.3-1 GeV | -0.2831 | -0.1164 | +0.83 | pass |
| crystals, above 1 GeV | -0.1216 | -0.06078 | +0.30 | pass |

</div>

<img src="../../figs/simulation-fix/initial/T05-C.webp" alt="Crystals: time of a photon's hits against its largest hit, centre by hit energy, 30-100 MeV: -0.17 ns in simulation, -0.827 ns in data" loading="lazy" />

<img src="../../figs/simulation-fix/initial/T05-C-trend.webp" alt="Crystals: time of a photon's hits against its largest hit, centre by hit energy, 30-100 MeV: -0.17 ns in simulation, -0.827 ns in data" loading="lazy" />

*Entries in a panel: data 115 999 to 2 116 042, simulation 18 761 to 365 595. Outside the drawn range: 2.7% of data.* [Numbers of the spectrum](../../figs/simulation-fix/initial/T05-C.csv), [numbers of the values](../../figs/simulation-fix/initial/T05-C-trend.csv)

<a id="T06-C"></a>

### Crystals: slope of the hit time against the logarithm of the hit energy

Reference (`T06-C`):

<div style="overflow-x:auto">

| Bin | Data | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| crystals | 0.2238 | 0.04517 | -1.79 | fail |

</div>

<img src="../../figs/simulation-fix/initial/T06-C-values.webp" alt="Crystals: slope of the hit time against the logarithm of the hit energy: 0.0452 in simulation, 0.224 in data" loading="lazy" />

*The points are the values of the criterion with their errors.* [Numbers of the values](../../figs/simulation-fix/initial/T06-C-values.csv)

<a id="T07-C"></a>

### Crystals: spread of the block-to-block time offsets

Reference (`T07-C`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| all | 0.04898 | 0.01223 | -1.58 | open |

</div>

<img src="../../figs/simulation-fix/initial/T07-C.webp" alt="Crystals: spread of the block-to-block time offsets: 0.0122 ns in simulation, 0.049 ns in data" loading="lazy" />

*Entries: data 1 579, simulation 1 373.* [Numbers of the spectrum](../../figs/simulation-fix/initial/T07-C.csv)

<a id="T08-C"></a><a id="T09-C"></a>

### Crystals: centre of the photon time against the bunch, the collaboration's showers and width of the photon time against the bunch, the collaboration's showers

Centre of the photon time against the bunch, the collaboration's showers (`T08-C`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| crystals, 0.5-1 GeV | -0.1537 | -0.02899 | +1.25 | fail |
| crystals, 1-2 GeV | -0.03744 | -0.02736 | +0.10 | pass |
| crystals, 2-4 GeV | 0.05219 | -0.02675 | -0.79 | pass |
| crystals, above 4 GeV | 0.1345 | -0.02965 | -1.64 | fail |

</div>

Width of the photon time against the bunch, the collaboration's showers (`T09-C`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| crystals, 0.5-1 GeV | 0.2705 | 0.4162 | +5.39 | fail |
| crystals, 1-2 GeV | 0.2457 | 0.4068 | +6.56 | fail |
| crystals, 2-4 GeV | 0.2341 | 0.416 | +7.78 | fail |
| crystals, above 4 GeV | 0.2336 | 0.41 | +7.55 | fail |

</div>

<img src="../../figs/simulation-fix/initial/T08-C.webp" alt="Crystals: width of the photon time against the bunch, the collaboration's showers, 2-4 GeV: 0.416 ns in simulation, 0.234 ns in data" loading="lazy" />

<img src="../../figs/simulation-fix/initial/T08-C-trend.webp" alt="Crystals: width of the photon time against the bunch, the collaboration's showers, 2-4 GeV: 0.416 ns in simulation, 0.234 ns in data" loading="lazy" />

*Entries in a panel: data 20 776 to 246 790, simulation 4 102 to 44 877.* [Numbers of the spectrum](../../figs/simulation-fix/initial/T08-C.csv), [numbers of the values](../../figs/simulation-fix/initial/T08-C-trend.csv)

<a id="T08i-C"></a><a id="T09i-C"></a>

### Crystals: centre of the photon time against the bunch, ILRECO showers and width of the photon time against the bunch, ILRECO showers

Centre of the photon time against the bunch, ILRECO showers (`T08i-C`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| crystals, 0.5-1 GeV | -0.3153 | -0.1087 | +2.07 | fail |
| crystals, 1-2 GeV | -0.2046 | -0.1088 | +0.96 | open |
| crystals, 2-4 GeV | -0.115 | -0.1091 | +0.06 | pass |
| crystals, above 4 GeV | -0.02723 | -0.1097 | -0.82 | pass |

</div>

Width of the photon time against the bunch, ILRECO showers (`T09i-C`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| crystals, 0.5-1 GeV | 0.2406 | 0.3175 | +3.20 | fail |
| crystals, 1-2 GeV | 0.2099 | 0.2989 | +4.24 | fail |
| crystals, 2-4 GeV | 0.1904 | 0.2974 | +5.62 | fail |
| crystals, above 4 GeV | 0.1832 | 0.2892 | +5.79 | fail |

</div>

<img src="../../figs/simulation-fix/initial/T08i-C.webp" alt="Crystals: width of the photon time against the bunch, ILRECO showers, above 4 GeV: 0.289 ns in simulation, 0.183 ns in data" loading="lazy" />

<img src="../../figs/simulation-fix/initial/T08i-C-trend.webp" alt="Crystals: width of the photon time against the bunch, ILRECO showers, above 4 GeV: 0.289 ns in simulation, 0.183 ns in data" loading="lazy" />

*Entries in a panel: data 21 184 to 260 507, simulation 4 184 to 48 928.* [Numbers of the spectrum](../../figs/simulation-fix/initial/T08i-C.csv), [numbers of the values](../../figs/simulation-fix/initial/T08i-C-trend.csv)

<a id="T10-C"></a>

### Crystals: photon time in units of its stated error, width

Reference (`T10-C`):

<div style="overflow-x:auto">

| Bin | Data | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| crystals, 0.5-1 GeV | 0.9018 | 1.391 | +5.42 | fail |
| crystals, 1-2 GeV | 0.8197 | 1.357 | +6.55 | fail |
| crystals, 2-4 GeV | 0.7811 | 1.388 | +7.77 | fail |
| crystals, above 4 GeV | 0.7794 | 1.367 | +7.54 | fail |

</div>

<img src="../../figs/simulation-fix/initial/T10-C.webp" alt="Crystals: photon time in units of its stated error, width, 2-4 GeV: 1.39 in simulation, 0.781 in data" loading="lazy" />

<img src="../../figs/simulation-fix/initial/T10-C-trend.webp" alt="Crystals: photon time in units of its stated error, width, 2-4 GeV: 1.39 in simulation, 0.781 in data" loading="lazy" />

*Entries in a panel: data 20 699 to 246 421, simulation 4 098 to 44 861.* [Numbers of the spectrum](../../figs/simulation-fix/initial/T10-C.csv), [numbers of the values](../../figs/simulation-fix/initial/T10-C-trend.csv)

<a id="T15-C"></a><a id="T16-C"></a>

### Crystals: centre of the photon time against the bunch, away from the boundary and next to it and width of the photon time against the bunch, away from the boundary and next to it

Centre of the photon time against the bunch, away from the boundary and next to it (`T15-C`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| inner, 0.5-1 GeV | -0.1525 | -0.02851 | +1.24 | fail |
| inner, 1-2 GeV | -0.0365 | -0.027 | +0.09 | pass |
| inner, 2-4 GeV | 0.05226 | -0.02636 | -0.79 | pass |
| inner, above 4 GeV | 0.1345 | -0.02958 | -1.64 | fail |
| at boundary, 0.5-1 GeV | -0.185 | -0.07 | +1.15 | open |
| at boundary, 1-2 GeV | -0.08 | -0.04667 | +0.33 | pass |
| at boundary, 2-4 GeV | 0.03917 | - | - | no value |
| at boundary, above 4 GeV | 0.104 | - | - | no value |

</div>

Width of the photon time against the bunch, away from the boundary and next to it (`T16-C`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| inner, 0.5-1 GeV | 0.2688 | 0.417 | +5.51 | fail |
| inner, 1-2 GeV | 0.2442 | 0.4059 | +6.62 | fail |
| inner, 2-4 GeV | 0.2338 | 0.4162 | +7.80 | fail |
| inner, above 4 GeV | 0.2336 | 0.4101 | +7.56 | fail |
| at boundary, 0.5-1 GeV | 0.2992 | 0.3957 | +3.23 | open |
| at boundary, 1-2 GeV | 0.2895 | 0.4529 | +5.64 | fail |
| at boundary, 2-4 GeV | 0.2643 | - | - | no value |
| at boundary, above 4 GeV | 0.2663 | - | - | no value |

</div>

<img src="../../figs/simulation-fix/initial/T15-C.webp" alt="Crystals: width of the photon time against the bunch, inner, 2-4 GeV: 0.416 ns in simulation, 0.234 ns in data" loading="lazy" />

<img src="../../figs/simulation-fix/initial/T15-C-trend.webp" alt="Crystals: width of the photon time against the bunch, inner, 2-4 GeV: 0.416 ns in simulation, 0.234 ns in data" loading="lazy" />

*Entries in a panel: data 19 714 to 246 626, simulation 3 950 to 44 869. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV; at boundary, 1-2 GeV; at boundary, 2-4 GeV. Not drawn, under 1 000 entries in data: at boundary, above 4 GeV.* [Numbers of the spectrum](../../figs/simulation-fix/initial/T15-C.csv), [numbers of the values](../../figs/simulation-fix/initial/T15-C-trend.csv)

<a id="T17-C"></a>

### Crystals: share of photons more than 2 ns from the bunch, away from the boundary and next to it

Reference (`T17-C`):

<div style="overflow-x:auto">

| Bin | Data (%) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| inner, 0.5-1 GeV | 0.3957 | 0.1013 | -1.28 | open |
| inner, 1-2 GeV | 0.1885 | 0.05128 | -1.46 | open |
| inner, 2-4 GeV | 0.1868 | 0.02659 | -1.72 | fail |
| inner, above 4 GeV | 0.1707 | 0.03566 | -1.58 | fail |
| at boundary, 0.5-1 GeV | 0.8475 | 0 | -0.57 | open |
| at boundary, 1-2 GeV | 1.23 | 0 | -0.71 | open |
| at boundary, 2-4 GeV | 1.587 | - | - | no value |
| at boundary, above 4 GeV | 1.22 | - | - | no value |

</div>

<img src="../../figs/simulation-fix/initial/T17-C.webp" alt="Crystals: share of photons more than 2 ns from the bunch, inner, 2-4 GeV: 0.0266% in simulation, 0.187% in data" loading="lazy" />

<img src="../../figs/simulation-fix/initial/T17-C-trend.webp" alt="Crystals: share of photons more than 2 ns from the bunch, inner, 2-4 GeV: 0.0266% in simulation, 0.187% in data" loading="lazy" />

*Entries in a panel: data 19 714 to 246 626, simulation 3 950 to 44 869. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV; at boundary, 1-2 GeV; at boundary, 2-4 GeV. Not drawn, under 1 000 entries in data: at boundary, above 4 GeV.* [Numbers of the spectrum](../../figs/simulation-fix/initial/T17-C.csv), [numbers of the values](../../figs/simulation-fix/initial/T17-C-trend.csv)

<a id="T19-C"></a><a id="T20-C"></a>

### Crystals: share of photons above 1 GeV two accelerator slots late (1.0 to 1.7 ns) and share of photons above 1 GeV two accelerator slots early (1.0 to 1.7 ns)

Share of photons above 1 GeV two accelerator slots late (1.0 to 1.7 ns) (`T19-C`):

<div style="overflow-x:auto">

| Bin | Data (%) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| crystals, above 1 GeV | 0.8449 | 0.5756 | -0.43 | pass |

</div>

Share of photons above 1 GeV two accelerator slots early (1.0 to 1.7 ns) (`T20-C`):

<div style="overflow-x:auto">

| Bin | Data (%) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| crystals, above 1 GeV | 0.1701 | 1.021 | +4.12 | fail |

</div>

<img src="../../figs/simulation-fix/initial/T19-C.webp" alt="Crystals: share of photons above 1 GeV two accelerator slots early (1.0 to 1.7 ns): 1.02% in simulation, 0.17% in data" loading="lazy" />

*Entries: data 425 006, simulation 77 478.* [Numbers of the spectrum](../../figs/simulation-fix/initial/T19-C.csv)

<a id="T11-C"></a>

### Crystals: share of the hit energy more than 10 ns from the bunch

Reference (`T11-C`):

<div style="overflow-x:auto">

| Bin | Data (%) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| all | 19.49 | 0.02422 | -6.49 | fail |

</div>

<img src="../../figs/simulation-fix/initial/T11-C.webp" alt="Crystals: share of the hit energy more than 10 ns from the bunch: 0.0242% in simulation, 19.5% in data" loading="lazy" />

*Entries: data 55 534 867, simulation 2 074. Neighbouring bins with under 10 simulated entries are joined; where a joined bin still has under 10, the line is left open.* [Numbers of the spectrum](../../figs/simulation-fix/initial/T11-C.csv)

<a id="T12-C"></a>

### Crystals: share of hits more than 10 ns from the bunch, by hit energy

Reference (`T12-C`):

<div style="overflow-x:auto">

| Bin | Data (%) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| crystals, 30-100 MeV | 52.92 | 0.2392 | -17.56 | fail |
| crystals, 0.1-0.3 GeV | 40.24 | 0 | -13.41 | fail |
| crystals, 0.3-1 GeV | 20.74 | 0 | -6.91 | fail |
| crystals, above 1 GeV | 9.218 | 0 | -3.07 | fail |

</div>

<img src="../../figs/simulation-fix/initial/T12-C-trend.webp" alt="Crystals: share of hits more than 10 ns from the bunch, by hit energy, 30-100 MeV: 0.239% in simulation, 52.9% in data" loading="lazy" />

*No spectrum, under 1 000 simulated entries: crystals, 30-100 MeV; crystals, 0.1-0.3 GeV; crystals, 0.3-1 GeV; crystals, above 1 GeV.* [Numbers of the values](../../figs/simulation-fix/initial/T12-C-trend.csv)

<a id="T13-C"></a>

### Crystals: share of blocks with two or more pulses

Reference (`T13-C`):

<div style="overflow-x:auto">

| Bin | Data (%) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| crystals, 10-100 MeV | 1.909 | 0.2161 | -6.29 | fail |
| crystals, above 100 MeV | 15.1 | 0 | -10.00 | fail |

</div>

<img src="../../figs/simulation-fix/initial/T13-C.webp" alt="Crystals: share of blocks with two or more pulses, 10-100 MeV: 0.216% in simulation, 1.91% in data" loading="lazy" />

*Entries: data 40 478 412, simulation 1 388. No spectrum, under 1 000 simulated entries: crystals, above 100 MeV.* [Numbers of the spectrum](../../figs/simulation-fix/initial/T13-C.csv)

<a id="T01-G"></a><a id="T02-G"></a>

### Glass: centre of the time of hits in π⁰ photons against the bunch and width of hits in π⁰ photons against the bunch

Centre of the time of hits in π⁰ photons against the bunch (`T01-G`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| glass, 30-100 MeV | 1.868 | 1.716 | -0.76 | pass |
| glass, 0.1-0.3 GeV | 1.625 | 1.697 | +0.36 | pass |
| glass, 0.3-1 GeV | 1.71 | 1.804 | +0.47 | pass |
| glass, above 1 GeV | 1.519 | 1.842 | +1.62 | fail |

</div>

Width of the time of hits in π⁰ photons against the bunch (`T02-G`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| glass, 30-100 MeV | 1.218 | 0.4485 | -6.32 | fail |
| glass, 0.1-0.3 GeV | 0.7406 | 0.4541 | -3.87 | fail |
| glass, 0.3-1 GeV | 0.5948 | 0.4837 | -1.87 | fail |
| glass, above 1 GeV | 0.4544 | 0.4465 | -0.17 | pass |

</div>

<img src="../../figs/simulation-fix/initial/T01-G.webp" alt="Glass: width of the time of hits in π⁰ photons against the bunch, 30-100 MeV: 0.448 ns in simulation, 1.22 ns in data" loading="lazy" />

<img src="../../figs/simulation-fix/initial/T01-G-trend.webp" alt="Glass: width of the time of hits in π⁰ photons against the bunch, 30-100 MeV: 0.448 ns in simulation, 1.22 ns in data" loading="lazy" />

*Entries in a panel: data 175 795 to 637 620, simulation 33 898 to 139 467. Outside the drawn range: 7.2% of data.* [Numbers of the spectrum](../../figs/simulation-fix/initial/T01-G.csv), [numbers of the values](../../figs/simulation-fix/initial/T01-G-trend.csv)

<a id="T03-G"></a>

### Glass: share of hits in π⁰ photons more than 4 ns from the bunch

Reference (`T03-G`):

<div style="overflow-x:auto">

| Bin | Data (%) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| glass, 30-100 MeV | 13.21 | 0.01219 | -4.40 | fail |
| glass, 0.1-0.3 GeV | 0.4172 | 0.005954 | -1.97 | fail |
| glass, 0.3-1 GeV | 0.2567 | 0.007761 | -1.94 | fail |
| glass, above 1 GeV | 0.2201 | 0.0059 | -1.95 | fail |

</div>

<img src="../../figs/simulation-fix/initial/T03-G.webp" alt="Glass: share of hits in π⁰ photons more than 4 ns from the bunch, 30-100 MeV: 0.0122% in simulation, 13.2% in data" loading="lazy" />

<img src="../../figs/simulation-fix/initial/T03-G-trend.webp" alt="Glass: share of hits in π⁰ photons more than 4 ns from the bunch, 30-100 MeV: 0.0122% in simulation, 13.2% in data" loading="lazy" />

*Entries in a panel: data 175 795 to 637 620, simulation 33 898 to 139 467.* [Numbers of the spectrum](../../figs/simulation-fix/initial/T03-G.csv), [numbers of the values](../../figs/simulation-fix/initial/T03-G-trend.csv)

<a id="T04-G"></a>

### Glass: time of a photon's hits against its largest hit, width by distance

Reference (`T04-G`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| glass, below 1.5 pitches | 1.079 | 0.5876 | -4.55 | fail |
| glass, 1.5-3 pitches | 1.754 | 0.6034 | -6.56 | fail |
| glass, above 3 pitches | - | - | - | no value |

</div>

<img src="../../figs/simulation-fix/initial/T04-G.webp" alt="Glass: time of a photon's hits against its largest hit, width by distance, 1.5-3 pitches: 0.603 ns in simulation, 1.75 ns in data" loading="lazy" />

<img src="../../figs/simulation-fix/initial/T04-G-trend.webp" alt="Glass: time of a photon's hits against its largest hit, width by distance, 1.5-3 pitches: 0.603 ns in simulation, 1.75 ns in data" loading="lazy" />

*Entries in a panel: data 398 018 to 1 101 451, simulation 101 618 to 218 313. Not drawn, under 1 000 entries in data: glass, above 3 pitches. Outside the drawn range: 2.4 to 6.9% of data.* [Numbers of the spectrum](../../figs/simulation-fix/initial/T04-G.csv), [numbers of the values](../../figs/simulation-fix/initial/T04-G-trend.csv)

<a id="T05-G"></a>

### Glass: time of a photon's hits against its largest hit, centre by hit energy

Reference (`T05-G`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| glass, 30-100 MeV | 0.2746 | -0.1717 | -2.23 | fail |
| glass, 0.1-0.3 GeV | 0.04096 | -0.1822 | -1.12 | fail |
| glass, 0.3-1 GeV | -0.003004 | -0.1448 | -0.71 | pass |
| glass, above 1 GeV | -0.02645 | -0.07961 | -0.27 | pass |

</div>

<img src="../../figs/simulation-fix/initial/T05-G.webp" alt="Glass: time of a photon's hits against its largest hit, centre by hit energy, 30-100 MeV: -0.172 ns in simulation, 0.275 ns in data" loading="lazy" />

<img src="../../figs/simulation-fix/initial/T05-G-trend.webp" alt="Glass: time of a photon's hits against its largest hit, centre by hit energy, 30-100 MeV: -0.172 ns in simulation, 0.275 ns in data" loading="lazy" />

*Entries in a panel: data 46 281 to 613 672, simulation 8 565 to 136 539. Outside the drawn range: 7.3% of data.* [Numbers of the spectrum](../../figs/simulation-fix/initial/T05-G.csv), [numbers of the values](../../figs/simulation-fix/initial/T05-G-trend.csv)

<a id="T06-G"></a>

### Glass: slope of the hit time against the logarithm of the hit energy

Reference (`T06-G`):

<div style="overflow-x:auto">

| Bin | Data | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| glass | -0.08511 | 0.04303 | +1.28 | fail |

</div>

<img src="../../figs/simulation-fix/initial/T06-G-values.webp" alt="Glass: slope of the hit time against the logarithm of the hit energy: 0.043 in simulation, -0.0851 in data" loading="lazy" />

*The points are the values of the criterion with their errors.* [Numbers of the values](../../figs/simulation-fix/initial/T06-G-values.csv)

<a id="T07-G"></a>

### Glass: spread of the block-to-block time offsets

Reference (`T07-G`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| all | 0.05374 | 0 | -10.00 | fail |

</div>

<img src="../../figs/simulation-fix/initial/T07-G-values.webp" alt="Glass: spread of the block-to-block time offsets: 0 ns in simulation, 0.0537 ns in data" loading="lazy" />

*No spectrum, under 1 000 simulated entries: all. The points are the values of the criterion with their errors.* [Numbers of the values](../../figs/simulation-fix/initial/T07-G-values.csv)

<a id="T08-G"></a><a id="T09-G"></a>

### Glass: centre of the photon time against the bunch, the collaboration's showers and width of the photon time against the bunch, the collaboration's showers

Centre of the photon time against the bunch, the collaboration's showers (`T08-G`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| glass, 0.5-1 GeV | -0.1163 | -0.09086 | +0.25 | pass |
| glass, 1-2 GeV | -0.08524 | -0.08173 | +0.04 | pass |
| glass, 2-4 GeV | -0.06576 | -0.07901 | -0.13 | pass |
| glass, above 4 GeV | -0.06895 | -0.07142 | -0.02 | pass |

</div>

Width of the photon time against the bunch, the collaboration's showers (`T09-G`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| glass, 0.5-1 GeV | 0.42 | 0.3139 | -2.52 | fail |
| glass, 1-2 GeV | 0.3287 | 0.3044 | -0.74 | pass |
| glass, 2-4 GeV | 0.2876 | 0.3026 | +0.52 | pass |
| glass, above 4 GeV | 0.3057 | 0.3131 | +0.24 | pass |

</div>

<img src="../../figs/simulation-fix/initial/T08-G.webp" alt="Glass: width of the photon time against the bunch, the collaboration's showers, 0.5-1 GeV: 0.314 ns in simulation, 0.42 ns in data" loading="lazy" />

<img src="../../figs/simulation-fix/initial/T08-G-trend.webp" alt="Glass: width of the photon time against the bunch, the collaboration's showers, 0.5-1 GeV: 0.314 ns in simulation, 0.42 ns in data" loading="lazy" />

*Entries in a panel: data 20 842 to 86 955, simulation 3 905 to 17 781. Outside the drawn range: 1 to 3.3% of data.* [Numbers of the spectrum](../../figs/simulation-fix/initial/T08-G.csv), [numbers of the values](../../figs/simulation-fix/initial/T08-G-trend.csv)

<a id="T08i-G"></a><a id="T09i-G"></a>

### Glass: centre of the photon time against the bunch, ILRECO showers and width of the photon time against the bunch, ILRECO showers

Centre of the photon time against the bunch, ILRECO showers (`T08i-G`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| glass, 0.5-1 GeV | -0.05643 | -0.1467 | -0.90 | open |
| glass, 1-2 GeV | -0.07091 | -0.1342 | -0.63 | pass |
| glass, 2-4 GeV | -0.09564 | -0.1328 | -0.37 | pass |
| glass, above 4 GeV | -0.1321 | -0.1226 | +0.09 | pass |

</div>

Width of the photon time against the bunch, ILRECO showers (`T09i-G`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| glass, 0.5-1 GeV | 0.3383 | 0.3138 | -0.72 | open |
| glass, 1-2 GeV | 0.2988 | 0.2959 | -0.10 | pass |
| glass, 2-4 GeV | 0.2866 | 0.2865 | -0.00 | pass |
| glass, above 4 GeV | 0.3014 | 0.2904 | -0.37 | pass |

</div>

<img src="../../figs/simulation-fix/initial/T08i-G.webp" alt="Glass: centre of the photon time against the bunch, ILRECO showers, 0.5-1 GeV: -0.147 ns in simulation, -0.0564 ns in data" loading="lazy" />

<img src="../../figs/simulation-fix/initial/T08i-G-trend.webp" alt="Glass: centre of the photon time against the bunch, ILRECO showers, 0.5-1 GeV: -0.147 ns in simulation, -0.0564 ns in data" loading="lazy" />

*Entries in a panel: data 19 946 to 71 716, simulation 3 833 to 13 406. Outside the drawn range: 0.6% of data.* [Numbers of the spectrum](../../figs/simulation-fix/initial/T08i-G.csv), [numbers of the values](../../figs/simulation-fix/initial/T08i-G-trend.csv)

<a id="T10-G"></a>

### Glass: photon time in units of its stated error, width

Reference (`T10-G`):

<div style="overflow-x:auto">

| Bin | Data | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| glass, 0.5-1 GeV | 1.509 | 1.131 | -2.51 | fail |
| glass, 1-2 GeV | 1.182 | 1.094 | -0.75 | pass |
| glass, 2-4 GeV | 1.037 | 1.092 | +0.54 | pass |
| glass, above 4 GeV | 1.095 | 1.128 | +0.29 | pass |

</div>

<img src="../../figs/simulation-fix/initial/T10-G.webp" alt="Glass: photon time in units of its stated error, width, 0.5-1 GeV: 1.13 in simulation, 1.51 in data" loading="lazy" />

<img src="../../figs/simulation-fix/initial/T10-G-trend.webp" alt="Glass: photon time in units of its stated error, width, 0.5-1 GeV: 1.13 in simulation, 1.51 in data" loading="lazy" />

*Entries in a panel: data 20 777 to 83 957, simulation 3 904 to 17 780. Outside the drawn range: 1.2 to 3.7% of data.* [Numbers of the spectrum](../../figs/simulation-fix/initial/T10-G.csv), [numbers of the values](../../figs/simulation-fix/initial/T10-G-trend.csv)

<a id="T15-G"></a><a id="T16-G"></a>

### Glass: centre of the photon time against the bunch, away from the boundary and next to it and width of the photon time against the bunch, away from the boundary and next to it

Centre of the photon time against the bunch, away from the boundary and next to it (`T15-G`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| inner, 0.5-1 GeV | -0.115 | -0.08543 | +0.30 | pass |
| inner, 1-2 GeV | -0.07172 | -0.06197 | +0.10 | pass |
| inner, 2-4 GeV | -0.05459 | -0.05918 | -0.05 | pass |
| inner, above 4 GeV | -0.07352 | -0.04708 | +0.26 | pass |
| at boundary, 0.5-1 GeV | -0.123 | -0.1209 | +0.02 | pass |
| at boundary, 1-2 GeV | -0.1172 | -0.1315 | -0.14 | pass |
| at boundary, 2-4 GeV | -0.09176 | -0.1247 | -0.33 | pass |
| at boundary, above 4 GeV | -0.0596 | -0.1147 | -0.55 | pass |

</div>

Width of the photon time against the bunch, away from the boundary and next to it (`T16-G`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| inner, 0.5-1 GeV | 0.4162 | 0.3036 | -2.70 | fail |
| inner, 1-2 GeV | 0.3183 | 0.2857 | -1.02 | open |
| inner, 2-4 GeV | 0.2704 | 0.2808 | +0.38 | pass |
| inner, above 4 GeV | 0.2716 | 0.2821 | +0.39 | pass |
| at boundary, 0.5-1 GeV | 0.4366 | 0.3586 | -1.79 | open |
| at boundary, 1-2 GeV | 0.3473 | 0.3396 | -0.22 | pass |
| at boundary, 2-4 GeV | 0.3254 | 0.3379 | +0.38 | pass |
| at boundary, above 4 GeV | 0.3826 | 0.353 | -0.77 | open |

</div>

<img src="../../figs/simulation-fix/initial/T15-G.webp" alt="Glass: width of the photon time against the bunch, inner, 0.5-1 GeV: 0.304 ns in simulation, 0.416 ns in data" loading="lazy" />

<img src="../../figs/simulation-fix/initial/T15-G-trend.webp" alt="Glass: width of the photon time against the bunch, inner, 0.5-1 GeV: 0.304 ns in simulation, 0.416 ns in data" loading="lazy" />

*Entries in a panel: data 9 819 to 53 464, simulation 2 070 to 10 069. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV. Outside the drawn range: 0.8 to 8% of data.* [Numbers of the spectrum](../../figs/simulation-fix/initial/T15-G.csv), [numbers of the values](../../figs/simulation-fix/initial/T15-G-trend.csv)

<a id="T17-G"></a>

### Glass: share of photons more than 2 ns from the bunch, away from the boundary and next to it

Reference (`T17-G`):

<div style="overflow-x:auto">

| Bin | Data (%) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| inner, 0.5-1 GeV | 0.367 | 0 | -2.00 | fail |
| inner, 1-2 GeV | 0.3299 | 0 | -2.00 | fail |
| inner, 2-4 GeV | 0.3611 | 0.01422 | -1.92 | fail |
| inner, above 4 GeV | 0.3853 | 0.009931 | -1.95 | fail |
| at boundary, 0.5-1 GeV | 0.7348 | 0.1212 | -1.42 | open |
| at boundary, 1-2 GeV | 0.9879 | 0 | -0.67 | pass |
| at boundary, 2-4 GeV | 2.758 | 0 | -1.59 | fail |
| at boundary, above 4 GeV | 9.232 | 0 | -4.62 | fail |

</div>

<img src="../../figs/simulation-fix/initial/T17-G.webp" alt="Glass: share of photons more than 2 ns from the bunch, at boundary, above 4 GeV: 0% in simulation, 9.23% in data" loading="lazy" />

<img src="../../figs/simulation-fix/initial/T17-G-trend.webp" alt="Glass: share of photons more than 2 ns from the bunch, at boundary, above 4 GeV: 0% in simulation, 9.23% in data" loading="lazy" />

*Entries in a panel: data 9 819 to 53 464, simulation 2 070 to 10 069. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV.* [Numbers of the spectrum](../../figs/simulation-fix/initial/T17-G.csv), [numbers of the values](../../figs/simulation-fix/initial/T17-G-trend.csv)

<a id="T18-G"></a>

### Glass: how late the late photons next to the crystals are (median between 2 and 5 ns)

Reference (`T18-G`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| at boundary, above 4 GeV | 3.863 | - | - | no value |

</div>

<img src="../../figs/simulation-fix/initial/T18-G.webp" alt="Glass: how late the late photons next to the crystals are (median between 2 and 5 ns): the simulation gives no value" loading="lazy" />

*Entries: data 33 491, simulation 7 712. Outside the drawn range: 91.9% of data, 100% of the simulation.* [Numbers of the spectrum](../../figs/simulation-fix/initial/T18-G.csv)

<a id="T21-G"></a>

### Merged photons more than 1 ns later than the energy-weighted time of their two showers, by share of the crystal shower

This criterion (`T21-G`) was added after this state was scored. It has no value here.

<a id="T19-G"></a><a id="T20-G"></a>

### Glass: share of photons above 1 GeV two accelerator slots late (1.0 to 1.7 ns) and share of photons above 1 GeV two accelerator slots early (1.0 to 1.7 ns)

Share of photons above 1 GeV two accelerator slots late (1.0 to 1.7 ns) (`T19-G`):

<div style="overflow-x:auto">

| Bin | Data (%) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| glass, above 1 GeV | 0.7658 | 0.05341 | -1.23 | open |

</div>

Share of photons above 1 GeV two accelerator slots early (1.0 to 1.7 ns) (`T20-G`):

<div style="overflow-x:auto">

| Bin | Data (%) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| glass, above 1 GeV | 1.604 | 0.3092 | -3.29 | fail |

</div>

<img src="../../figs/simulation-fix/initial/T19-G.webp" alt="Glass: share of photons above 1 GeV two accelerator slots early (1.0 to 1.7 ns): 0.309% in simulation, 1.6% in data" loading="lazy" />

*Entries: data 174 970, simulation 35 575. Outside the drawn range: 2% of data.* [Numbers of the spectrum](../../figs/simulation-fix/initial/T19-G.csv)

<a id="T11-G"></a>

### Glass: share of the hit energy more than 10 ns from the bunch

Reference (`T11-G`):

<div style="overflow-x:auto">

| Bin | Data (%) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| all | 10.49 | 0.02873 | -3.49 | fail |

</div>

<img src="../../figs/simulation-fix/initial/T11-G.webp" alt="Glass: share of the hit energy more than 10 ns from the bunch: 0.0287% in simulation, 10.5% in data" loading="lazy" />

*Entries: data 47 697 687, simulation 2 899. Neighbouring bins with under 10 simulated entries are joined; where a joined bin still has under 10, the line is left open.* [Numbers of the spectrum](../../figs/simulation-fix/initial/T11-G.csv)

<a id="T12-G"></a>

### Glass: share of hits more than 10 ns from the bunch, by hit energy

Reference (`T12-G`):

<div style="overflow-x:auto">

| Bin | Data (%) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| glass, 30-100 MeV | 23.64 | 0.1927 | -7.81 | fail |
| glass, 0.1-0.3 GeV | 26.26 | 0 | -8.75 | fail |
| glass, 0.3-1 GeV | 4.654 | 0 | -1.55 | fail |
| glass, above 1 GeV | 4.513 | 0 | -1.50 | open |

</div>

<img src="../../figs/simulation-fix/initial/T12-G.webp" alt="Glass: share of hits more than 10 ns from the bunch, by hit energy, 30-100 MeV: 0.193% in simulation, 23.6% in data" loading="lazy" />

<img src="../../figs/simulation-fix/initial/T12-G-trend.webp" alt="Glass: share of hits more than 10 ns from the bunch, by hit energy, 0.1-0.3 GeV: 0% in simulation, 26.3% in data" loading="lazy" />

*Entries: data 16 298 996, simulation 1 036. No spectrum, under 1 000 simulated entries: glass, 0.1-0.3 GeV; glass, 0.3-1 GeV; glass, above 1 GeV. Neighbouring bins with under 10 simulated entries are joined; where a joined bin still has under 10, the line is left open.* [Numbers of the spectrum](../../figs/simulation-fix/initial/T12-G.csv), [numbers of the values](../../figs/simulation-fix/initial/T12-G-trend.csv)

<a id="T13-G"></a>

### Glass: share of blocks with two or more pulses

Reference (`T13-G`):

<div style="overflow-x:auto">

| Bin | Data (%) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| glass, 10-100 MeV | 4.633 | 0.1501 | -1.57 | fail |
| glass, above 100 MeV | 39.89 | 0.2205 | -9.94 | fail |

</div>

<img src="../../figs/simulation-fix/initial/T13-G.webp" alt="Glass: share of blocks with two or more pulses, 10-100 MeV: 0.15% in simulation, 4.63% in data" loading="lazy" />

*Entries: data 33 431 702, simulation 1 999. No spectrum, under 1 000 simulated entries: glass, above 100 MeV.* [Numbers of the spectrum](../../figs/simulation-fix/initial/T13-G.csv)

<a id="T14-C"></a>

### Time difference of the two photons of a π⁰ in crystals: width

Reference (`T14-C`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| crystals, 0.5-1 GeV | 0.4999 | 0.5755 | +1.51 | fail |
| crystals, 1-2 GeV | 0.3706 | 0.5812 | +5.68 | fail |
| crystals, 2-4 GeV | 0.3013 | 0.5817 | +9.31 | fail |

</div>

<img src="../../figs/simulation-fix/initial/T14-C.webp" alt="Time difference of the two photons of a π⁰ in crystals: width, 2-4 GeV: 0.582 ns in simulation, 0.301 ns in data" loading="lazy" />

<img src="../../figs/simulation-fix/initial/T14-C-trend.webp" alt="Time difference of the two photons of a π⁰ in crystals: width, 2-4 GeV: 0.582 ns in simulation, 0.301 ns in data" loading="lazy" />

*Entries in a panel: data 16 789 to 100 878, simulation 3 115 to 17 823. Outside the drawn range: 0.6% of data.* [Numbers of the spectrum](../../figs/simulation-fix/initial/T14-C.csv), [numbers of the values](../../figs/simulation-fix/initial/T14-C-trend.csv)

<a id="T14-G"></a>

### Time difference of the two photons of a π⁰ in glass: width

Reference (`T14-G`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| glass, 0.5-1 GeV | 0.514 | 0.444 | -1.36 | open |
| glass, 1-2 GeV | 0.4409 | 0.425 | -0.36 | pass |
| glass, 2-4 GeV | 0.399 | 0.4177 | +0.47 | pass |

</div>

<img src="../../figs/simulation-fix/initial/T14-G.webp" alt="Time difference of the two photons of a π⁰ in glass: width, 0.5-1 GeV: 0.444 ns in simulation, 0.514 ns in data" loading="lazy" />

<img src="../../figs/simulation-fix/initial/T14-G-trend.webp" alt="Time difference of the two photons of a π⁰ in glass: width, 0.5-1 GeV: 0.444 ns in simulation, 0.514 ns in data" loading="lazy" />

*Entries in a panel: data 7 331 to 29 413, simulation 1 569 to 5 880. Outside the drawn range: 1.7 to 3.3% of data.* [Numbers of the spectrum](../../figs/simulation-fix/initial/T14-G.csv), [numbers of the values](../../figs/simulation-fix/initial/T14-G-trend.csv)

## Hits

<a id="H01-C"></a>

### Crystals: median energy of the blocks of π⁰ photons

Reference (`H01-C`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| crystals, 0.5-1 GeV | 77.47 | 61.05 | -4.24 | fail |
| crystals, 1-2 GeV | 68.98 | 55.48 | -3.91 | fail |
| crystals, 2-4 GeV | 64.93 | 54.12 | -3.33 | fail |
| crystals, above 4 GeV | 68.25 | 58.05 | -2.99 | fail |

</div>

<img src="../../figs/simulation-fix/initial/H01-C.webp" alt="Crystals: median energy of the blocks of π⁰ photons, 0.5-1 GeV: 61.1 MeV in simulation, 77.5 MeV in data" loading="lazy" />

<img src="../../figs/simulation-fix/initial/H01-C-trend.webp" alt="Crystals: median energy of the blocks of π⁰ photons, 0.5-1 GeV: 61.1 MeV in simulation, 77.5 MeV in data" loading="lazy" />

*Entries in a panel: data 79 179 to 3 227 082, simulation 16 814 to 628 625. Outside the drawn range: 17.4 to 21% of data, 15.6 to 18.7% of the simulation.* [Numbers of the spectrum](../../figs/simulation-fix/initial/H01-C.csv), [numbers of the values](../../figs/simulation-fix/initial/H01-C-trend.csv)

<a id="H02-C"></a>

### Crystals: lower edge of the block energies of π⁰ photons (5% point)

Reference (`H02-C`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| crystals | 21.63 | 17.89 | -3.41 | fail |

</div>

<img src="../../figs/simulation-fix/initial/H02-C.webp" alt="Crystals: lower edge of the block energies of π⁰ photons (5% point): 17.9 MeV in simulation, 21.6 MeV in data" loading="lazy" />

*Entries: data 4 706 688, simulation 922 716. Outside the drawn range: 39.5% of data, 35.7% of the simulation.* [Numbers of the spectrum](../../figs/simulation-fix/initial/H02-C.csv)

<a id="H03-C"></a>

### Crystals: blocks above 10 MeV in a π⁰ photon

Reference (`H03-C`):

<div style="overflow-x:auto">

| Bin | Data | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| inner, 0.5-1 GeV | 3.836 | 4.11 | +0.78 | pass |
| inner, 1-2 GeV | 5.739 | 6.253 | +1.47 | fail |
| inner, 2-4 GeV | 8.77 | 9.482 | +2.03 | fail |
| inner, above 4 GeV | 13.06 | 13.98 | +2.64 | fail |
| at boundary, 0.5-1 GeV | 3.232 | 3.454 | +0.64 | open |
| at boundary, 1-2 GeV | 4.614 | 4.885 | +0.77 | open |
| at boundary, 2-4 GeV | 6.495 | - | - | no value |
| at boundary, above 4 GeV | 8.835 | - | - | no value |

</div>

<img src="../../figs/simulation-fix/initial/H03-C.webp" alt="Crystals: blocks above 10 MeV in a π⁰ photon, inner, above 4 GeV: 14 in simulation, 13.1 in data" loading="lazy" />

<img src="../../figs/simulation-fix/initial/H03-C-trend.webp" alt="Crystals: blocks above 10 MeV in a π⁰ photon, inner, above 4 GeV: 14 in simulation, 13.1 in data" loading="lazy" />

*Entries in a panel: data 19 714 to 246 626, simulation 3 950 to 44 869. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV; at boundary, 1-2 GeV; at boundary, 2-4 GeV. Not drawn, under 1 000 entries in data: at boundary, above 4 GeV.* [Numbers of the spectrum](../../figs/simulation-fix/initial/H03-C.csv), [numbers of the values](../../figs/simulation-fix/initial/H03-C-trend.csv)

<a id="H04-C"></a>

### Crystals: blocks above 30 MeV in a π⁰ photon

Reference (`H04-C`):

<div style="overflow-x:auto">

| Bin | Data | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| inner, 0.5-1 GeV | 3.218 | 3.04 | -0.71 | pass |
| inner, 1-2 GeV | 4.754 | 4.55 | -0.82 | open |
| inner, 2-4 GeV | 7.301 | 6.957 | -1.18 | open |
| inner, above 4 GeV | 11.02 | 10.6 | -1.05 | open |
| at boundary, 0.5-1 GeV | 2.728 | 2.697 | -0.12 | pass |
| at boundary, 1-2 GeV | 4.01 | 3.981 | -0.12 | pass |
| at boundary, 2-4 GeV | 5.599 | - | - | no value |
| at boundary, above 4 GeV | 7.549 | - | - | no value |

</div>

<img src="../../figs/simulation-fix/initial/H04-C.webp" alt="Crystals: blocks above 30 MeV in a π⁰ photon, inner, 2-4 GeV: 6.96 in simulation, 7.3 in data" loading="lazy" />

<img src="../../figs/simulation-fix/initial/H04-C-trend.webp" alt="Crystals: blocks above 30 MeV in a π⁰ photon, inner, 2-4 GeV: 6.96 in simulation, 7.3 in data" loading="lazy" />

*Entries in a panel: data 19 714 to 246 626, simulation 3 950 to 44 869. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV; at boundary, 1-2 GeV; at boundary, 2-4 GeV. Not drawn, under 1 000 entries in data: at boundary, above 4 GeV.* [Numbers of the spectrum](../../figs/simulation-fix/initial/H04-C.csv), [numbers of the values](../../figs/simulation-fix/initial/H04-C-trend.csv)

<a id="H05-C"></a>

### Crystals: hits in time per event

Reference (`H05-C`):

<div style="overflow-x:auto">

| Bin | Data | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| all | 9.282 | 10.96 | +3.61 | open |

</div>

<img src="../../figs/simulation-fix/initial/H05-C-values.webp" alt="Crystals: hits in time per event: 11 in simulation, 9.28 in data" loading="lazy" />

*No spectrum, under 1 000 simulated entries: all. The points are the values of the criterion with their errors.* [Numbers of the values](../../figs/simulation-fix/initial/H05-C-values.csv)

<a id="H06-C"></a>

### Crystals: hits out of time per event

Reference (`H06-C`):

<div style="overflow-x:auto">

| Bin | Data | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| all | 8.667 | 0.02645 | -14.80 | fail |

</div>

<img src="../../figs/simulation-fix/initial/H06-C-values.webp" alt="Crystals: hits out of time per event: 0.0265 in simulation, 8.67 in data" loading="lazy" />

*No spectrum, under 1 000 simulated entries: all. The points are the values of the criterion with their errors.* [Numbers of the values](../../figs/simulation-fix/initial/H06-C-values.csv)

<a id="H07-C"></a>

### Crystals: pulse integral over peak

Reference (`H07-C`):

<div style="overflow-x:auto">

| Bin | Data | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| crystals, 10-100 MeV | 14.67 | - | - | no value |
| crystals, above 100 MeV | 11.22 | - | - | no value |

</div>

<img src="../../figs/simulation-fix/initial/H07-C.webp" alt="Crystals: pulse integral over peak: the simulation gives no value" loading="lazy" />

*Entries in a panel: data 15 382 642 to 43 555 457, simulation 0 to 0.* [Numbers of the spectrum](../../figs/simulation-fix/initial/H07-C.csv)

<a id="H01-G"></a>

### Glass: median energy of the blocks of π⁰ photons

Reference (`H01-G`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| glass, 0.5-1 GeV | 52.86 | 52.12 | -0.28 | pass |
| glass, 1-2 GeV | 53.14 | 51.26 | -0.71 | pass |
| glass, 2-4 GeV | 55.84 | 58.16 | +0.83 | open |
| glass, above 4 GeV | 65.59 | 75.29 | +2.96 | fail |

</div>

<img src="../../figs/simulation-fix/initial/H01-G.webp" alt="Glass: median energy of the blocks of π⁰ photons, above 4 GeV: 75.3 MeV in simulation, 65.6 MeV in data" loading="lazy" />

<img src="../../figs/simulation-fix/initial/H01-G-trend.webp" alt="Glass: median energy of the blocks of π⁰ photons, above 4 GeV: 75.3 MeV in simulation, 65.6 MeV in data" loading="lazy" />

*Entries in a panel: data 98 426 to 931 296, simulation 19 254 to 192 709. Outside the drawn range: 13.1 to 19.4% of data, 13.8 to 18.5% of the simulation.* [Numbers of the spectrum](../../figs/simulation-fix/initial/H01-G.csv), [numbers of the values](../../figs/simulation-fix/initial/H01-G-trend.csv)

<a id="H02-G"></a>

### Glass: lower edge of the block energies of π⁰ photons (5% point)

Reference (`H02-G`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| glass | 16.16 | 16.75 | +0.73 | pass |

</div>

<img src="../../figs/simulation-fix/initial/H02-G.webp" alt="Glass: lower edge of the block energies of π⁰ photons (5% point): 16.7 MeV in simulation, 16.2 MeV in data" loading="lazy" />

*Entries: data 1 719 466, simulation 361 079. Outside the drawn range: 38.3% of data, 39.3% of the simulation.* [Numbers of the spectrum](../../figs/simulation-fix/initial/H02-G.csv)

<a id="H03-G"></a>

### Glass: blocks above 10 MeV in a π⁰ photon

Reference (`H03-G`):

<div style="overflow-x:auto">

| Bin | Data | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| inner, 0.5-1 GeV | 4.897 | 5.163 | +0.76 | pass |
| inner, 1-2 GeV | 7.071 | 7.687 | +1.76 | fail |
| inner, 2-4 GeV | 9.968 | 10.94 | +2.76 | fail |
| inner, above 4 GeV | 12.8 | 13.5 | +2.01 | fail |
| at boundary, 0.5-1 GeV | 3.899 | 3.876 | -0.06 | pass |
| at boundary, 1-2 GeV | 4.843 | 5.015 | +0.49 | pass |
| at boundary, 2-4 GeV | 6.078 | 6.317 | +0.68 | pass |
| at boundary, above 4 GeV | 7.314 | 7.279 | -0.10 | pass |

</div>

<img src="../../figs/simulation-fix/initial/H03-G.webp" alt="Glass: blocks above 10 MeV in a π⁰ photon, inner, 2-4 GeV: 10.9 in simulation, 9.97 in data" loading="lazy" />

<img src="../../figs/simulation-fix/initial/H03-G-trend.webp" alt="Glass: blocks above 10 MeV in a π⁰ photon, inner, 2-4 GeV: 10.9 in simulation, 9.97 in data" loading="lazy" />

*Entries in a panel: data 9 819 to 53 464, simulation 2 070 to 10 069. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV.* [Numbers of the spectrum](../../figs/simulation-fix/initial/H03-G.csv), [numbers of the values](../../figs/simulation-fix/initial/H03-G-trend.csv)

<a id="H04-G"></a>

### Glass: blocks above 30 MeV in a π⁰ photon

Reference (`H04-G`):

<div style="overflow-x:auto">

| Bin | Data | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| inner, 0.5-1 GeV | 3.451 | 3.552 | +0.41 | pass |
| inner, 1-2 GeV | 4.986 | 5.356 | +1.48 | fail |
| inner, 2-4 GeV | 7.283 | 8.244 | +3.85 | fail |
| inner, above 4 GeV | 10.08 | 11.35 | +5.09 | fail |
| at boundary, 0.5-1 GeV | 2.776 | 2.743 | -0.13 | pass |
| at boundary, 1-2 GeV | 3.446 | 3.527 | +0.32 | pass |
| at boundary, 2-4 GeV | 4.363 | 4.574 | +0.85 | open |
| at boundary, above 4 GeV | 5.463 | 5.604 | +0.56 | pass |

</div>

<img src="../../figs/simulation-fix/initial/H04-G.webp" alt="Glass: blocks above 30 MeV in a π⁰ photon, inner, above 4 GeV: 11.4 in simulation, 10.1 in data" loading="lazy" />

<img src="../../figs/simulation-fix/initial/H04-G-trend.webp" alt="Glass: blocks above 30 MeV in a π⁰ photon, inner, above 4 GeV: 11.4 in simulation, 10.1 in data" loading="lazy" />

*Entries in a panel: data 9 819 to 53 464, simulation 2 070 to 10 069. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV.* [Numbers of the spectrum](../../figs/simulation-fix/initial/H04-G.csv), [numbers of the values](../../figs/simulation-fix/initial/H04-G-trend.csv)

<a id="H05-G"></a>

### Glass: hits in time per event

Reference (`H05-G`):

<div style="overflow-x:auto">

| Bin | Data | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| all | 11.91 | 15.33 | +5.76 | fail |

</div>

<img src="../../figs/simulation-fix/initial/H05-G-values.webp" alt="Glass: hits in time per event: 15.3 in simulation, 11.9 in data" loading="lazy" />

*No spectrum, under 1 000 simulated entries: all. The points are the values of the criterion with their errors.* [Numbers of the values](../../figs/simulation-fix/initial/H05-G-values.csv)

<a id="H06-G"></a>

### Glass: hits out of time per event

Reference (`H06-G`):

<div style="overflow-x:auto">

| Bin | Data | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| all | 3.461 | 0.04233 | -13.22 | fail |

</div>

<img src="../../figs/simulation-fix/initial/H06-G-values.webp" alt="Glass: hits out of time per event: 0.0423 in simulation, 3.46 in data" loading="lazy" />

*No spectrum, under 1 000 simulated entries: all. The points are the values of the criterion with their errors.* [Numbers of the values](../../figs/simulation-fix/initial/H06-G-values.csv)

<a id="H07-G"></a>

### Glass: pulse integral over peak

Reference (`H07-G`):

<div style="overflow-x:auto">

| Bin | Data | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| glass, 10-100 MeV | 14.69 | - | - | no value |
| glass, above 100 MeV | 9.763 | - | - | no value |

</div>

<img src="../../figs/simulation-fix/initial/H07-G.webp" alt="Glass: pulse integral over peak: the simulation gives no value" loading="lazy" />

*Entries in a panel: data 14 340 058 to 42 305 222, simulation 0 to 0.* [Numbers of the spectrum](../../figs/simulation-fix/initial/H07-G.csv)

## Showers

<a id="S01-C"></a>

### Crystals: share of a π⁰ photon's energy in its largest block

Reference (`S01-C`):

<div style="overflow-x:auto">

| Bin | Data | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| inner, 0.5-1 GeV | 0.6913 | 0.6984 | +0.20 | pass |
| inner, 1-2 GeV | 0.6715 | 0.6756 | +0.12 | pass |
| inner, 2-4 GeV | 0.6577 | 0.6645 | +0.21 | pass |
| inner, above 4 GeV | 0.6482 | 0.6584 | +0.31 | pass |
| at boundary, 0.5-1 GeV | 0.75 | 0.7391 | -0.29 | open |
| at boundary, 1-2 GeV | 0.6958 | 0.6853 | -0.30 | pass |
| at boundary, 2-4 GeV | 0.6365 | - | - | no value |
| at boundary, above 4 GeV | 0.5768 | - | - | no value |

</div>

<img src="../../figs/simulation-fix/initial/S01-C.webp" alt="Crystals: share of a π⁰ photon's energy in its largest block, inner, above 4 GeV: 0.658 in simulation, 0.648 in data" loading="lazy" />

<img src="../../figs/simulation-fix/initial/S01-C-trend.webp" alt="Crystals: share of a π⁰ photon's energy in its largest block, inner, above 4 GeV: 0.658 in simulation, 0.648 in data" loading="lazy" />

*Entries in a panel: data 19 714 to 246 626, simulation 3 950 to 44 869. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV; at boundary, 1-2 GeV; at boundary, 2-4 GeV. Not drawn, under 1 000 entries in data: at boundary, above 4 GeV.* [Numbers of the spectrum](../../figs/simulation-fix/initial/S01-C.csv), [numbers of the values](../../figs/simulation-fix/initial/S01-C-trend.csv)

<a id="S02-C"></a>

### Crystals: width of a π⁰ photon's shower

Reference (`S02-C`):

<div style="overflow-x:auto">

| Bin | Data | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| inner, 0.5-1 GeV | 0.5216 | 0.5243 | +0.11 | pass |
| inner, 1-2 GeV | 0.5653 | 0.5719 | +0.23 | pass |
| inner, 2-4 GeV | 0.6084 | 0.6152 | +0.23 | pass |
| inner, above 4 GeV | 0.6555 | 0.6587 | +0.10 | pass |
| at boundary, 0.5-1 GeV | 0.4477 | 0.4686 | +0.93 | open |
| at boundary, 1-2 GeV | 0.515 | 0.5312 | +0.63 | open |
| at boundary, 2-4 GeV | 0.5808 | - | - | no value |
| at boundary, above 4 GeV | 0.6302 | - | - | no value |

</div>

<img src="../../figs/simulation-fix/initial/S02-C.webp" alt="Crystals: width of a π⁰ photon's shower, inner, 1-2 GeV: 0.572 in simulation, 0.565 in data" loading="lazy" />

<img src="../../figs/simulation-fix/initial/S02-C-trend.webp" alt="Crystals: width of a π⁰ photon's shower, at boundary, 0.5-1 GeV: 0.469 in simulation, 0.448 in data" loading="lazy" />

*Entries in a panel: data 19 714 to 246 626, simulation 3 950 to 44 869. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV; at boundary, 1-2 GeV; at boundary, 2-4 GeV. Not drawn, under 1 000 entries in data: at boundary, above 4 GeV.* [Numbers of the spectrum](../../figs/simulation-fix/initial/S02-C.csv), [numbers of the values](../../figs/simulation-fix/initial/S02-C-trend.csv)

<a id="S03-C"></a>

### Crystals: share of the energy within one pitch of the centre

Reference (`S03-C`):

<div style="overflow-x:auto">

| Bin | Data | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| inner, 0.5-1 GeV | 0.9407 | 0.9371 | -0.08 | pass |
| inner, 1-2 GeV | 0.9141 | 0.9102 | -0.09 | pass |
| inner, 2-4 GeV | 0.8902 | 0.8869 | -0.07 | pass |
| inner, above 4 GeV | 0.8731 | 0.8721 | -0.02 | pass |
| at boundary, 0.5-1 GeV | 0.9647 | 0.9602 | -0.09 | pass |
| at boundary, 1-2 GeV | 0.9443 | 0.9376 | -0.14 | pass |
| at boundary, 2-4 GeV | 0.9225 | - | - | no value |
| at boundary, above 4 GeV | 0.9072 | - | - | no value |

</div>

<img src="../../figs/simulation-fix/initial/S03-C.webp" alt="Crystals: share of the energy within one pitch of the centre, inner, 1-2 GeV: 0.91 in simulation, 0.914 in data" loading="lazy" />

<img src="../../figs/simulation-fix/initial/S03-C-trend.webp" alt="Crystals: share of the energy within one pitch of the centre, at boundary, 1-2 GeV: 0.938 in simulation, 0.944 in data" loading="lazy" />

*Entries in a panel: data 19 714 to 246 626, simulation 3 950 to 44 869. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV; at boundary, 1-2 GeV; at boundary, 2-4 GeV. Not drawn, under 1 000 entries in data: at boundary, above 4 GeV.* [Numbers of the spectrum](../../figs/simulation-fix/initial/S03-C.csv), [numbers of the values](../../figs/simulation-fix/initial/S03-C-trend.csv)

<a id="S01i-C"></a>

### Crystals: share of a π⁰ photon's energy in its largest block, ILRECO

Reference (`S01i-C`):

<div style="overflow-x:auto">

| Bin | Data | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| inner, 0.5-1 GeV | 0.6938 | 0.7002 | +0.18 | pass |
| inner, 1-2 GeV | 0.6738 | 0.6768 | +0.09 | pass |
| inner, 2-4 GeV | 0.66 | 0.6641 | +0.12 | pass |
| inner, above 4 GeV | 0.6483 | 0.6562 | +0.24 | pass |
| at boundary, 0.5-1 GeV | 0.694 | 0.6703 | -0.68 | open |
| at boundary, 1-2 GeV | 0.6701 | 0.6594 | -0.32 | pass |
| at boundary, 2-4 GeV | 0.6561 | 0.6498 | -0.19 | pass |
| at boundary, above 4 GeV | 0.6345 | 0.6285 | -0.19 | pass |

</div>

<img src="../../figs/simulation-fix/initial/S01i-C.webp" alt="Crystals: share of a π⁰ photon's energy in its largest block, ILRECO, inner, above 4 GeV: 0.656 in simulation, 0.648 in data" loading="lazy" />

<img src="../../figs/simulation-fix/initial/S01i-C-trend.webp" alt="Crystals: share of a π⁰ photon's energy in its largest block, ILRECO, at boundary, 0.5-1 GeV: 0.67 in simulation, 0.694 in data" loading="lazy" />

*Entries in a panel: data 7 332 to 250 949, simulation 1 568 to 46 712. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV; at boundary, 1-2 GeV.* [Numbers of the spectrum](../../figs/simulation-fix/initial/S01i-C.csv), [numbers of the values](../../figs/simulation-fix/initial/S01i-C-trend.csv)

<a id="S02i-C"></a>

### Crystals: width of a π⁰ photon's shower, ILRECO

Reference (`S02i-C`):

<div style="overflow-x:auto">

| Bin | Data | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| inner, 0.5-1 GeV | 0.5134 | 0.5177 | +0.17 | pass |
| inner, 1-2 GeV | 0.5611 | 0.5695 | +0.30 | pass |
| inner, 2-4 GeV | 0.6087 | 0.619 | +0.34 | pass |
| inner, above 4 GeV | 0.6612 | 0.6702 | +0.27 | pass |
| at boundary, 0.5-1 GeV | 0.6643 | 0.7023 | +1.15 | open |
| at boundary, 1-2 GeV | 0.7432 | 0.8033 | +1.62 | open |
| at boundary, 2-4 GeV | 0.8125 | 0.8899 | +1.90 | fail |
| at boundary, above 4 GeV | 0.9034 | 0.9982 | +2.10 | fail |

</div>

<img src="../../figs/simulation-fix/initial/S02i-C.webp" alt="Crystals: width of a π⁰ photon's shower, ILRECO, at boundary, above 4 GeV: 0.998 in simulation, 0.903 in data" loading="lazy" />

<img src="../../figs/simulation-fix/initial/S02i-C-trend.webp" alt="Crystals: width of a π⁰ photon's shower, ILRECO, at boundary, above 4 GeV: 0.998 in simulation, 0.903 in data" loading="lazy" />

*Entries in a panel: data 7 332 to 250 949, simulation 1 568 to 46 712. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV; at boundary, 1-2 GeV. Outside the drawn range: 0.8% of the simulation.* [Numbers of the spectrum](../../figs/simulation-fix/initial/S02i-C.csv), [numbers of the values](../../figs/simulation-fix/initial/S02i-C-trend.csv)

<a id="S03i-C"></a>

### Crystals: share of the energy within one pitch of the centre, ILRECO

Reference (`S03i-C`):

<div style="overflow-x:auto">

| Bin | Data | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| inner, 0.5-1 GeV | 0.945 | 0.9404 | -0.10 | pass |
| inner, 1-2 GeV | 0.9159 | 0.9115 | -0.10 | pass |
| inner, 2-4 GeV | 0.8905 | 0.8867 | -0.09 | pass |
| inner, above 4 GeV | 0.8727 | 0.871 | -0.04 | pass |
| at boundary, 0.5-1 GeV | 0.9461 | 0.9385 | -0.16 | pass |
| at boundary, 1-2 GeV | 0.9229 | 0.9118 | -0.24 | pass |
| at boundary, 2-4 GeV | 0.9009 | 0.888 | -0.29 | pass |
| at boundary, above 4 GeV | 0.8839 | 0.8681 | -0.36 | pass |

</div>

<img src="../../figs/simulation-fix/initial/S03i-C.webp" alt="Crystals: share of the energy within one pitch of the centre, ILRECO, at boundary, above 4 GeV: 0.868 in simulation, 0.884 in data" loading="lazy" />

<img src="../../figs/simulation-fix/initial/S03i-C-trend.webp" alt="Crystals: share of the energy within one pitch of the centre, ILRECO, at boundary, above 4 GeV: 0.868 in simulation, 0.884 in data" loading="lazy" />

*Entries in a panel: data 7 332 to 250 949, simulation 1 568 to 46 712. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV; at boundary, 1-2 GeV.* [Numbers of the spectrum](../../figs/simulation-fix/initial/S03i-C.csv), [numbers of the values](../../figs/simulation-fix/initial/S03i-C-trend.csv)

<a id="S01-G"></a>

### Glass: share of a π⁰ photon's energy in its largest block

Reference (`S01-G`):

<div style="overflow-x:auto">

| Bin | Data | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| inner, 0.5-1 GeV | 0.6337 | 0.6328 | -0.03 | pass |
| inner, 1-2 GeV | 0.6088 | 0.6089 | +0.00 | pass |
| inner, 2-4 GeV | 0.5894 | 0.5885 | -0.03 | pass |
| inner, above 4 GeV | 0.5696 | 0.5832 | +0.48 | pass |
| at boundary, 0.5-1 GeV | 0.7144 | 0.7119 | -0.07 | pass |
| at boundary, 1-2 GeV | 0.6955 | 0.6807 | -0.43 | pass |
| at boundary, 2-4 GeV | 0.6671 | 0.6389 | -0.85 | pass |
| at boundary, above 4 GeV | 0.6253 | 0.599 | -0.84 | pass |

</div>

<img src="../../figs/simulation-fix/initial/S01-G.webp" alt="Glass: share of a π⁰ photon's energy in its largest block, at boundary, 2-4 GeV: 0.639 in simulation, 0.667 in data" loading="lazy" />

<img src="../../figs/simulation-fix/initial/S01-G-trend.webp" alt="Glass: share of a π⁰ photon's energy in its largest block, at boundary, 2-4 GeV: 0.639 in simulation, 0.667 in data" loading="lazy" />

*Entries in a panel: data 9 819 to 53 464, simulation 2 070 to 10 069. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV.* [Numbers of the spectrum](../../figs/simulation-fix/initial/S01-G.csv), [numbers of the values](../../figs/simulation-fix/initial/S01-G-trend.csv)

<a id="S02-G"></a>

### Glass: width of a π⁰ photon's shower

Reference (`S02-G`):

<div style="overflow-x:auto">

| Bin | Data | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| inner, 0.5-1 GeV | 0.5767 | 0.605 | +0.98 | open |
| inner, 1-2 GeV | 0.6281 | 0.6562 | +0.89 | open |
| inner, 2-4 GeV | 0.6701 | 0.7011 | +0.92 | pass |
| inner, above 4 GeV | 0.6981 | 0.7199 | +0.62 | pass |
| at boundary, 0.5-1 GeV | 0.4901 | 0.514 | +0.97 | open |
| at boundary, 1-2 GeV | 0.5327 | 0.5628 | +1.13 | open |
| at boundary, 2-4 GeV | 0.5784 | 0.6231 | +1.55 | fail |
| at boundary, above 4 GeV | 0.6308 | 0.6772 | +1.47 | fail |

</div>

<img src="../../figs/simulation-fix/initial/S02-G.webp" alt="Glass: width of a π⁰ photon's shower, at boundary, 2-4 GeV: 0.623 in simulation, 0.578 in data" loading="lazy" />

<img src="../../figs/simulation-fix/initial/S02-G-trend.webp" alt="Glass: width of a π⁰ photon's shower, at boundary, 2-4 GeV: 0.623 in simulation, 0.578 in data" loading="lazy" />

*Entries in a panel: data 9 819 to 53 464, simulation 2 070 to 10 069. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV. Outside the drawn range: 0.6% of the simulation.* [Numbers of the spectrum](../../figs/simulation-fix/initial/S02-G.csv), [numbers of the values](../../figs/simulation-fix/initial/S02-G-trend.csv)

<a id="S03-G"></a>

### Glass: share of the energy within one pitch of the centre

Reference (`S03-G`):

<div style="overflow-x:auto">

| Bin | Data | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| inner, 0.5-1 GeV | 0.9183 | 0.9019 | -0.36 | pass |
| inner, 1-2 GeV | 0.8913 | 0.8719 | -0.43 | pass |
| inner, 2-4 GeV | 0.8706 | 0.8506 | -0.46 | pass |
| inner, above 4 GeV | 0.8591 | 0.8432 | -0.37 | pass |
| at boundary, 0.5-1 GeV | 0.9481 | 0.94 | -0.17 | pass |
| at boundary, 1-2 GeV | 0.9323 | 0.9187 | -0.29 | pass |
| at boundary, 2-4 GeV | 0.912 | 0.89 | -0.48 | pass |
| at boundary, above 4 GeV | 0.8887 | 0.8606 | -0.63 | pass |

</div>

<img src="../../figs/simulation-fix/initial/S03-G.webp" alt="Glass: share of the energy within one pitch of the centre, at boundary, above 4 GeV: 0.861 in simulation, 0.889 in data" loading="lazy" />

<img src="../../figs/simulation-fix/initial/S03-G-trend.webp" alt="Glass: share of the energy within one pitch of the centre, at boundary, above 4 GeV: 0.861 in simulation, 0.889 in data" loading="lazy" />

*Entries in a panel: data 9 819 to 53 464, simulation 2 070 to 10 069. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV.* [Numbers of the spectrum](../../figs/simulation-fix/initial/S03-G.csv), [numbers of the values](../../figs/simulation-fix/initial/S03-G-trend.csv)

<a id="S01i-G"></a>

### Glass: share of a π⁰ photon's energy in its largest block, ILRECO

Reference (`S01i-G`):

<div style="overflow-x:auto">

| Bin | Data | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| inner, 0.5-1 GeV | 0.6395 | 0.632 | -0.23 | pass |
| inner, 1-2 GeV | 0.6112 | 0.604 | -0.23 | pass |
| inner, 2-4 GeV | 0.5875 | 0.5808 | -0.23 | pass |
| inner, above 4 GeV | 0.5653 | 0.5724 | +0.25 | pass |
| at boundary, 0.5-1 GeV | 0.6924 | 0.6792 | -0.38 | pass |
| at boundary, 1-2 GeV | 0.6735 | 0.6597 | -0.41 | pass |
| at boundary, 2-4 GeV | 0.659 | 0.6395 | -0.59 | pass |
| at boundary, above 4 GeV | 0.637 | 0.6305 | -0.20 | pass |

</div>

<img src="../../figs/simulation-fix/initial/S01i-G.webp" alt="Glass: share of a π⁰ photon's energy in its largest block, ILRECO, at boundary, 2-4 GeV: 0.639 in simulation, 0.659 in data" loading="lazy" />

<img src="../../figs/simulation-fix/initial/S01i-G-trend.webp" alt="Glass: share of a π⁰ photon's energy in its largest block, ILRECO, at boundary, 2-4 GeV: 0.639 in simulation, 0.659 in data" loading="lazy" />

*Entries in a panel: data 7 511 to 53 164, simulation 1 533 to 9 919. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV.* [Numbers of the spectrum](../../figs/simulation-fix/initial/S01i-G.csv), [numbers of the values](../../figs/simulation-fix/initial/S01i-G-trend.csv)

<a id="S02i-G"></a>

### Glass: width of a π⁰ photon's shower, ILRECO

Reference (`S02i-G`):

<div style="overflow-x:auto">

| Bin | Data | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| inner, 0.5-1 GeV | 0.5853 | 0.6078 | +0.77 | pass |
| inner, 1-2 GeV | 0.6466 | 0.6838 | +1.15 | open |
| inner, 2-4 GeV | 0.7076 | 0.7641 | +1.60 | fail |
| inner, above 4 GeV | 0.7493 | 0.8043 | +1.47 | fail |
| at boundary, 0.5-1 GeV | 0.5187 | 0.5428 | +0.93 | open |
| at boundary, 1-2 GeV | 0.5633 | 0.597 | +1.20 | open |
| at boundary, 2-4 GeV | 0.6054 | 0.6577 | +1.73 | fail |
| at boundary, above 4 GeV | 0.6484 | 0.6959 | +1.46 | fail |

</div>

<img src="../../figs/simulation-fix/initial/S02i-G.webp" alt="Glass: width of a π⁰ photon's shower, ILRECO, at boundary, 2-4 GeV: 0.658 in simulation, 0.605 in data" loading="lazy" />

<img src="../../figs/simulation-fix/initial/S02i-G-trend.webp" alt="Glass: width of a π⁰ photon's shower, ILRECO, at boundary, 2-4 GeV: 0.658 in simulation, 0.605 in data" loading="lazy" />

*Entries in a panel: data 7 511 to 53 164, simulation 1 533 to 9 919. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV. Outside the drawn range: 0.8 to 1.1% of the simulation.* [Numbers of the spectrum](../../figs/simulation-fix/initial/S02i-G.csv), [numbers of the values](../../figs/simulation-fix/initial/S02i-G-trend.csv)

<a id="S03i-G"></a>

### Glass: share of the energy within one pitch of the centre, ILRECO

Reference (`S03i-G`):

<div style="overflow-x:auto">

| Bin | Data | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| inner, 0.5-1 GeV | 0.9169 | 0.9022 | -0.32 | pass |
| inner, 1-2 GeV | 0.8869 | 0.8657 | -0.48 | pass |
| inner, 2-4 GeV | 0.8627 | 0.8379 | -0.58 | pass |
| inner, above 4 GeV | 0.8497 | 0.827 | -0.53 | pass |
| at boundary, 0.5-1 GeV | 0.9098 | 0.8946 | -0.33 | pass |
| at boundary, 1-2 GeV | 0.888 | 0.868 | -0.45 | pass |
| at boundary, 2-4 GeV | 0.8712 | 0.8452 | -0.60 | pass |
| at boundary, above 4 GeV | 0.861 | 0.8354 | -0.60 | pass |

</div>

<img src="../../figs/simulation-fix/initial/S03i-G.webp" alt="Glass: share of the energy within one pitch of the centre, ILRECO, at boundary, 2-4 GeV: 0.845 in simulation, 0.871 in data" loading="lazy" />

<img src="../../figs/simulation-fix/initial/S03i-G-trend.webp" alt="Glass: share of the energy within one pitch of the centre, ILRECO, at boundary, 2-4 GeV: 0.845 in simulation, 0.871 in data" loading="lazy" />

*Entries in a panel: data 7 511 to 53 164, simulation 1 533 to 9 919. No spectrum, under 1 000 simulated entries: at boundary, 0.5-1 GeV.* [Numbers of the spectrum](../../figs/simulation-fix/initial/S03i-G.csv), [numbers of the values](../../figs/simulation-fix/initial/S03i-G-trend.csv)

## Reference decays

<a id="D01-C"></a><a id="D02-C"></a>

### Pi0, both photons in crystals: peak position and peak width

Peak position (`D01-C`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| both photons in crystals, 0.5-1 GeV | 134.3 | 134.7 | +0.67 | open |
| both photons in crystals, 1-2 GeV | 134.4 | 135.1 | +1.00 | open |
| both photons in crystals, 2-4 GeV | 134.5 | 135.2 | +0.98 | open |

</div>

Peak width (`D02-C`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| both photons in crystals, 0.5-1 GeV | 4.855 | 4.018 | -3.45 | fail |
| both photons in crystals, 1-2 GeV | 3.943 | 3.504 | -2.23 | fail |
| both photons in crystals, 2-4 GeV | 3.675 | 3.341 | -1.82 | fail |

</div>

<img src="../../figs/simulation-fix/initial/D01-C.webp" alt="π⁰, both photons in crystals: peak width, 0.5-1 GeV: 4.018 MeV in simulation, 4.855 MeV in data" loading="lazy" />

<img src="../../figs/simulation-fix/initial/D01-C-trend.webp" alt="π⁰, both photons in crystals: peak width, 0.5-1 GeV: 4.018 MeV in simulation, 4.855 MeV in data" loading="lazy" />

*Entries in a panel: data 18 179 to 101 986, simulation 3 170 to 17 833. Outside the drawn range: 2.9 to 30.8% of data, 0.9 to 6.3% of the simulation.* [Numbers of the spectrum](../../figs/simulation-fix/initial/D01-C.csv), [numbers of the values](../../figs/simulation-fix/initial/D01-C-trend.csv)

<a id="D03-C"></a><a id="D04-C"></a>

### Eta, both photons in crystals: peak position and peak width

Peak position (`D03-C`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| both photons in crystals | 543.7 | 547.6 | +1.43 | open |

</div>

Peak width (`D04-C`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| both photons in crystals | 12.56 | 12.15 | -0.65 | open |

</div>

<img src="../../figs/simulation-fix/initial/D03-C.webp" alt="η, both photons in crystals: peak position: 547.6 MeV in simulation, 543.7 MeV in data" loading="lazy" />

*Entries: data 2 302, simulation 1 268. Outside the drawn range: 99.1% of data, 28.2% of the simulation.* [Numbers of the spectrum](../../figs/simulation-fix/initial/D03-C.csv)

<a id="D01i-C"></a><a id="D02i-C"></a>

### Pi0, both photons in crystals: peak position, ILRECO and peak width, ILRECO

Peak position, ILRECO (`D01i-C`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| both photons in crystals, 0.5-1 GeV | 134.5 | 135.3 | +1.15 | open |
| both photons in crystals, 1-2 GeV | 134.6 | 135.5 | +1.41 | fail |
| both photons in crystals, 2-4 GeV | 134.7 | 135.7 | +1.41 | fail |

</div>

Peak width, ILRECO (`D02i-C`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| both photons in crystals, 0.5-1 GeV | 4.719 | 4.033 | -2.91 | fail |
| both photons in crystals, 1-2 GeV | 3.84 | 3.524 | -1.65 | fail |
| both photons in crystals, 2-4 GeV | 3.499 | 3.294 | -1.17 | open |

</div>

<img src="../../figs/simulation-fix/initial/D01i-C.webp" alt="π⁰, both photons in crystals: peak width, ILRECO, 0.5-1 GeV: 4.033 MeV in simulation, 4.719 MeV in data" loading="lazy" />

<img src="../../figs/simulation-fix/initial/D01i-C-trend.webp" alt="π⁰, both photons in crystals: peak width, ILRECO, 0.5-1 GeV: 4.033 MeV in simulation, 4.719 MeV in data" loading="lazy" />

*Entries in a panel: data 20 220 to 112 215, simulation 3 589 to 20 537. Outside the drawn range: 3 to 9.4% of data, 1.5% of the simulation.* [Numbers of the spectrum](../../figs/simulation-fix/initial/D01i-C.csv), [numbers of the values](../../figs/simulation-fix/initial/D01i-C-trend.csv)

<a id="D03i-C"></a><a id="D04i-C"></a>

### Eta, both photons in crystals: peak position, ILRECO and peak width, ILRECO

Peak position, ILRECO (`D03i-C`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| both photons in crystals | 541.4 | 550.4 | +3.34 | fail |

</div>

Peak width, ILRECO (`D04i-C`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| both photons in crystals | 13.38 | 11.33 | -3.06 | fail |

</div>

<img src="../../figs/simulation-fix/initial/D03i-C.webp" alt="η, both photons in crystals: peak position, ILRECO: 550.4 MeV in simulation, 541.4 MeV in data" loading="lazy" />

*Entries: data 3 898, simulation 2 765. Outside the drawn range: 98.6% of data, 1.5% of the simulation.* [Numbers of the spectrum](../../figs/simulation-fix/initial/D03i-C.csv)

<a id="D01-G"></a><a id="D02-G"></a>

### Pi0, both photons in glass: peak position and peak width

Peak position (`D01-G`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| both photons in glass, 0.5-1 GeV | 134.7 | 136.1 | +2.12 | open |
| both photons in glass, 1-2 GeV | 135.2 | 137.3 | +3.05 | fail |
| both photons in glass, 2-4 GeV | 136.6 | 137.4 | +1.24 | open |

</div>

Peak width (`D02-G`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| both photons in glass, 0.5-1 GeV | 8.302 | 8.255 | -0.12 | open |
| both photons in glass, 1-2 GeV | 7.888 | 7.405 | -1.22 | open |
| both photons in glass, 2-4 GeV | 7.99 | 7.256 | -1.84 | fail |

</div>

<img src="../../figs/simulation-fix/initial/D01-G.webp" alt="π⁰, both photons in glass: peak position, 1-2 GeV: 137.3 MeV in simulation, 135.2 MeV in data" loading="lazy" />

<img src="../../figs/simulation-fix/initial/D01-G-trend.webp" alt="π⁰, both photons in glass: peak position, 1-2 GeV: 137.3 MeV in simulation, 135.2 MeV in data" loading="lazy" />

*Entries in a panel: data 7 871 to 30 214, simulation 1 602 to 5 953. Outside the drawn range: 41 to 47.3% of data, 0.6 to 1.9% of the simulation.* [Numbers of the spectrum](../../figs/simulation-fix/initial/D01-G.csv), [numbers of the values](../../figs/simulation-fix/initial/D01-G-trend.csv)

<a id="D03-G"></a><a id="D04-G"></a>

### Eta, both photons in glass: peak position and peak width

Peak position (`D03-G`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| both photons in glass | 550.1 | 557.2 | +2.57 | fail |

</div>

Peak width (`D04-G`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| both photons in glass | 24.59 | 25.49 | +0.65 | open |

</div>

<img src="../../figs/simulation-fix/initial/D03-G.webp" alt="η, both photons in glass: peak position: 557.2 MeV in simulation, 550.1 MeV in data" loading="lazy" />

*Entries: data 35 457, simulation 18 723. Outside the drawn range: 77.9% of data, 1.1% of the simulation.* [Numbers of the spectrum](../../figs/simulation-fix/initial/D03-G.csv)

<a id="D01i-G"></a><a id="D02i-G"></a>

### Pi0, both photons in glass: peak position, ILRECO and peak width, ILRECO

Peak position, ILRECO (`D01i-G`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| both photons in glass, 0.5-1 GeV | 134.3 | 134.2 | -0.15 | open |
| both photons in glass, 1-2 GeV | 135 | 135.1 | +0.21 | pass |
| both photons in glass, 2-4 GeV | 136.7 | 135.8 | -1.29 | open |

</div>

Peak width, ILRECO (`D02i-G`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| both photons in glass, 0.5-1 GeV | 8.065 | 8.207 | +0.35 | open |
| both photons in glass, 1-2 GeV | 7.746 | 7.283 | -1.19 | open |
| both photons in glass, 2-4 GeV | 7.887 | 7.105 | -1.98 | fail |

</div>

<img src="../../figs/simulation-fix/initial/D01i-G.webp" alt="π⁰, both photons in glass: peak width, ILRECO, 2-4 GeV: 7.105 MeV in simulation, 7.887 MeV in data" loading="lazy" />

<img src="../../figs/simulation-fix/initial/D01i-G-trend.webp" alt="π⁰, both photons in glass: peak width, ILRECO, 2-4 GeV: 7.105 MeV in simulation, 7.887 MeV in data" loading="lazy" />

*Entries in a panel: data 6 790 to 26 077, simulation 1 267 to 4 820. Outside the drawn range: 40.5 to 46.2% of data, 0.6% of the simulation.* [Numbers of the spectrum](../../figs/simulation-fix/initial/D01i-G.csv), [numbers of the values](../../figs/simulation-fix/initial/D01i-G-trend.csv)

<a id="D03i-G"></a><a id="D04i-G"></a>

### Eta, both photons in glass: peak position, ILRECO and peak width, ILRECO

Peak position, ILRECO (`D03i-G`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| both photons in glass | 549.6 | 548.4 | -0.42 | pass |

</div>

Peak width, ILRECO (`D04i-G`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| both photons in glass | 25.11 | 25.97 | +0.69 | open |

</div>

<img src="../../figs/simulation-fix/initial/D03i-G.webp" alt="η, both photons in glass: peak width, ILRECO: 25.97 MeV in simulation, 25.11 MeV in data" loading="lazy" />

*Entries: data 28 401, simulation 14 134. Outside the drawn range: 79% of data.* [Numbers of the spectrum](../../figs/simulation-fix/initial/D03i-G.csv)

<a id="D05"></a><a id="D06"></a>

### Eta to three π⁰: peak position and peak width

Peak position (`D05`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| all | 549.4 | 549.2 | -0.06 | pass |

</div>

Peak width (`D06`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| all | 17.62 | 18.03 | +0.33 | open |

</div>

<img src="../../figs/simulation-fix/initial/D05.webp" alt="η → 3π⁰: peak width: 18.03 MeV in simulation, 17.62 MeV in data" loading="lazy" />

*Entries: data 6 466, simulation 1 298. Outside the drawn range: 17.5% of data.* [Numbers of the spectrum](../../figs/simulation-fix/initial/D05.csv)

## Boundary

<a id="B01"></a><a id="B02"></a>

### Pi0 with one photon on each side: peak position and peak width

Peak position (`B01`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| one photon on each side, all | 137 | 137.3 | +0.36 | pass |

</div>

Peak width (`B02`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| one photon on each side, all | 6.963 | 6.621 | -0.98 | open |

</div>

<img src="../../figs/simulation-fix/initial/B01.webp" alt="π⁰ with one photon on each side: peak width: 6.621 MeV in simulation, 6.963 MeV in data" loading="lazy" />

*Entries: data 87 842, simulation 17 203. Outside the drawn range: 41.3% of data.* [Numbers of the spectrum](../../figs/simulation-fix/initial/B01.csv)

<a id="B03"></a><a id="B04"></a>

### Pi0 with a photon next to the boundary: peak position and peak width

Peak position (`B03`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| at boundary | 136.8 | 137.7 | +1.30 | open |

</div>

Peak width (`B04`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| at boundary | 7.263 | 6.754 | -1.40 | open |

</div>

<img src="../../figs/simulation-fix/initial/B03.webp" alt="π⁰ with a photon next to the boundary: peak width: 6.754 MeV in simulation, 7.263 MeV in data" loading="lazy" />

*Entries: data 69 900, simulation 14 731. Outside the drawn range: 25.7% of data.* [Numbers of the spectrum](../../figs/simulation-fix/initial/B03.csv)

<a id="B01i"></a><a id="B02i"></a>

### Pi0 with one photon on each side: peak position, ILRECO and peak width, ILRECO

Peak position, ILRECO (`B01i`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| one photon on each side, all | 137 | 135.8 | -1.73 | fail |

</div>

Peak width, ILRECO (`B02i`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| one photon on each side, all | 7.32 | 6.85 | -1.28 | open |

</div>

<img src="../../figs/simulation-fix/initial/B01i.webp" alt="π⁰ with one photon on each side: peak position, ILRECO: 135.8 MeV in simulation, 137 MeV in data" loading="lazy" />

*Entries: data 79 213, simulation 15 001. Outside the drawn range: 46.4% of data.* [Numbers of the spectrum](../../figs/simulation-fix/initial/B01i.csv)

<a id="B03i"></a><a id="B04i"></a>

### Pi0 with a photon next to the boundary: peak position, ILRECO and peak width, ILRECO

Peak position, ILRECO (`B03i`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| at boundary | 135.8 | 136 | +0.29 | open |

</div>

Peak width, ILRECO (`B04i`):

<div style="overflow-x:auto">

| Bin | Data (MeV) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| at boundary | 7.017 | 6.572 | -1.27 | open |

</div>

<img src="../../figs/simulation-fix/initial/B03i.webp" alt="π⁰ with a photon next to the boundary: peak width, ILRECO: 6.572 MeV in simulation, 7.017 MeV in data" loading="lazy" />

*Entries: data 65 140, simulation 12 672. Outside the drawn range: 25.6% of data.* [Numbers of the spectrum](../../figs/simulation-fix/initial/B03i.csv)

<a id="B05"></a><a id="B06"></a>

### Time of the crystal photon minus the glass photon in a π⁰: centre and width

Centre (`B05`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| one photon on each side, all | 0.209 | 0.07245 | -1.37 | fail |

</div>

Width (`B06`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| one photon on each side, all | 0.4205 | 0.5205 | +2.38 | fail |

</div>

<img src="../../figs/simulation-fix/initial/B05.webp" alt="Time of the crystal photon minus the glass photon in a π⁰: width: 0.521 ns in simulation, 0.42 ns in data" loading="lazy" />

*Entries: data 84 632, simulation 17 006. Outside the drawn range: 2.3% of data.* [Numbers of the spectrum](../../figs/simulation-fix/initial/B05.csv)

<a id="B07"></a>

### Photons next to the boundary whose crystal and glass parts were merged: share

Reference (`B07`):

<div style="overflow-x:auto">

| Bin | Data (%) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| at boundary | 66.51 | 77.96 | +3.82 | fail |

</div>

<img src="../../figs/simulation-fix/initial/B07.webp" alt="Photons next to the boundary whose crystal and glass parts were merged: share: 78% in simulation, 66.5% in data" loading="lazy" />

*Entries: data 70 815, simulation 15 330.* [Numbers of the spectrum](../../figs/simulation-fix/initial/B07.csv)

<a id="B08"></a>

### Merged photons: crystal part time minus glass part time, width

Reference (`B08`):

<div style="overflow-x:auto">

| Bin | Data (ns) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| all | 0.9386 | 0.6016 | -1.52 | fail |

</div>

<img src="../../figs/simulation-fix/initial/B08.webp" alt="Merged photons: crystal part time minus glass part time, width: 0.602 ns in simulation, 0.939 ns in data" loading="lazy" />

*Entries: data 46 960, simulation 12 128. Outside the drawn range: 1.7% of data.* [Numbers of the spectrum](../../figs/simulation-fix/initial/B08.csv)

## Event level

<a id="E01"></a><a id="E02"></a>

### Events accepted without any vote for the bunch and votes for the bunch per event

Events accepted without any vote for the bunch (`E01`):

<div style="overflow-x:auto">

| Bin | Data (%) | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| all | 0.002422 | 0 | -0.00 | open |

</div>

Votes for the bunch per event (`E02`):

<div style="overflow-x:auto">

| Bin | Data | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| all | 1.163 | 1.571 | +3.51 | fail |

</div>

<img src="../../figs/simulation-fix/initial/E01-values.webp" alt="Votes for the bunch per event: 1.57 in simulation, 1.16 in data" loading="lazy" />

*No spectrum, under 1 000 simulated entries: all. The points are the values of the criterion with their errors.* [Numbers of the values](../../figs/simulation-fix/initial/E01-values.csv)

<a id="E03"></a>

### Neutral showers per event

Reference (`E03`):

<div style="overflow-x:auto">

| Bin | Data | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| all | 1.987 | 2.233 | +2.47 | open |

</div>

<img src="../../figs/simulation-fix/initial/E03-values.webp" alt="Neutral showers per event: 2.23 in simulation, 1.99 in data" loading="lazy" />

*No spectrum, under 1 000 simulated entries: all. The points are the values of the criterion with their errors.* [Numbers of the values](../../figs/simulation-fix/initial/E03-values.csv)

<a id="E04"></a>

### Beam photons per event within 10 ns

Reference (`E04`):

<div style="overflow-x:auto">

| Bin | Data | Simulation | Distance, tolerances | Result |
|---|---|---|---|---|
| all | 6.371 | 1 | -16.86 | fail |

</div>

<img src="../../figs/simulation-fix/initial/E04-values.webp" alt="Beam photons per event within 10 ns: 1 in simulation, 6.37 in data" loading="lazy" />

*No spectrum, under 1 000 simulated entries: all. The points are the values of the criterion with their errors.* [Numbers of the values](../../figs/simulation-fix/initial/E04-values.csv)

## Not verified

The criteria are read on the tuning runs, the same runs that give fixes their size. Agreement here is confirmed on separate runs only for accepted fixes. The simulation has no value for the pulse integral over peak, because it does not make a pulse shape.

## Sources

Score table `space-simulation/perf/table-states.csv`, criteria `space-simulation/criteria/criteria.md`.
