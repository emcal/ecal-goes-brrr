---
title: "Method comparison: simulation"
description: The existing reconstruction, ILRECO and the stitched network on single photons, photon pairs and close pairs, in simulation alone and with a real random-trigger event laid on.
---

Four reconstructions of the GlueX forward calorimeter read exactly the same simulated hits and are scored by one ruler. This page is the simulation part of the program's comparison report.

**Photon pairs.** The stitched network finds more photons of a pair once and right in every region and at every energy: over the whole detector at 1-2 GeV 67.2% of photons, against 61.5% for ILRECO and 60.3% for the existing reconstruction (simulation alone). At the crystal-glass boundary it separates two photons from about 4.5 cm on, the other two methods from about 8 cm.

**Peaks.** In simulation the π⁰ → γγ peak is 4.24 MeV wide with the network, 4.62 MeV with ILRECO and 4.84 MeV with the existing reconstruction; the η → γγ peak 20.8, 22.0 and 22.8 MeV.

**Resolution on the same photons.** On the photons every method found right, ILRECO and the network measure energy equally well at 1-2 GeV (pair photons 3.5% against 4.1% for the existing reconstruction); at 4-12 GeV the network is best in energy (2.6% against 2.7% and 3.0%) and position (0.21 cm against 0.22-0.23 cm). On single photons at 1-2 GeV the network's position is the coarsest (0.34 cm against 0.31-0.32 cm).

**Single photons.** Above 0.75 GeV all methods find photons alike. Below 0.5 GeV the existing reconstruction misses about half of them.

**With a real background event laid on**, the network copy tuned on such events keeps all of this; the copy trained on simulation alone loses part of its lead at low energy.

**Close pairs.** At 1.5-2 block widths apart the networks tell 75 of 100 pairs apart in the crystals (existing reconstruction 62, ILRECO 43), 60 in the glass (51, 29) and 80 at the crystal-glass boundary (24, 34). With a real background event laid on, the copy tuned on mixed events keeps 69, 58 and 77; the copy trained on simulation alone drops to 41 and 33 in crystals and glass.

:::note[The real-data part of this comparison]
The program also reads these methods on real GlueX data. The whole comparison, real-data part included, is the Hall D internal page [Methods compared, with real data](../internal/methods-compared/), which is not for sharing outside the collaboration.
:::

## Methods and samples

Four reconstructions read the same simulated calorimeter hits.

- **The existing reconstruction** is the collaboration's default (halld_recon release 5.9.0 with the calorimeter fixes used for the 2025 data). It makes two per-detector lists (`DECALShower`, `DFCALShower`); analyses read the neutral list built from them (`DNeutralShower`: showers matched to no track, ECAL and FCAL showers at the border joined). This page shows the neutral list throughout. [Calorimeter objects in halld_recon](../calorimeter-objects/) explains these lists.
- **ILRECO** is the island method of the [ilreco library](https://github.com/emcal/ilreco) with tuned shower profiles.
- **The stitched network** gives each hit's energy to shower centres and joins crystal and glass showers within 4 cm ([how it works](../how-the-network-works/)). Shown are its start copy (trained on simulation) and the copy tuned on events with a real random-trigger event laid on.

The events are a test sample: single photons, photon pairs, π⁰, η and η → 3π⁰, 42 test tasks, each kept twice: simulation alone, and with the hits of one real random-trigger event recorded by GlueX laid on (real background). The hits are the same for all methods (checked: every hit identical between the records). One ruler ([`kit/score/400_score.py`](../train/#step-5-score)) scores everything in one pass; the regions are its own: the crystal insert, the lead glass, the crystal-glass boundary (two outer crystal rings and the first glass ring), the inner edge next to the beam hole, and the whole detector.

| Quantity (ruler name) | Events | Existing (neutral list) | ILRECO | Network, start | Network, tuned on mixed |
|---|---|---|---|---|---|
| pair photons found right one-to-one, 1-2 GeV (`found_right_1to1`) | alone | 60.3% | 61.5% | 66.5% | 67.2% |
| | with background | 59.1% | 60.3% | 59.5% | 65.1% |
| the same, existing reconstruction's per-detector lists (`ref-fixed`) | alone / with background | 60.7% / 60.0% | - | - | - |
| π⁰ → γγ peak width (`pi0_mass_width_GeV`) | alone | 4.84 MeV | 4.62 MeV | 4.24 MeV | 4.27 MeV |
| η → γγ peak width (`eta_mass_width_GeV`) | alone | 22.8 MeV | 22.0 MeV | 20.8 MeV | 20.8 MeV |
| single photons σ_E/E, 1-2 GeV (`energy_resolution`) | alone | 5.2% | 4.7% | 4.8% | 4.8% |
| single photons σ_x, 1-2 GeV (`x_cm_resolution`) | alone | 0.37 cm | 0.37 cm | 0.40 cm | 0.40 cm |
| extra showers per shower, single photons (`fake_showers_per_shower`) | alone | 0.088 | 0.122 | 0.097 | 0.106 |

Whole detector. Statistical errors are 0.5 points on the fractions and 1-2% of the value on the widths.

## Single photons

One photon per event, 0.1-12 GeV. Each column is a region, each row a quantity against the photon's energy: the share of photons with a shower (found), the energy resolution σ_E/E and the energy bias (both robust: half the 16-84% range and the median of the relative energy error), and the position resolution σ_x. A point needs at least 50 photons.

![Single photons, simulation alone: found fraction, energy resolution, energy bias and position resolution against energy, per region](../../assets/comparison/CMP-1-single-pure.png)

*Simulation alone (CMP-1). The existing reconstruction's energies are 2-14% low in the crystals in this simulation; ILRECO and the network were calibrated on simulation. A scale offset does not widen the relative resolution.*

![Single photons with a real random-trigger event laid on](../../assets/comparison/CMP-3-single-mixed.png)

*With a real random-trigger event laid on (CMP-3). At 0.3 GeV the network's start copy finds 49% of glass photons, the tuned copy 66%.*

## Photon pairs

Two photons per event at distances from touching to 20 cm: the hard case for any method. The top row is the share of photons found right in the one-to-one assignment of showers to photons (a shower that took both photons counts for one of them). The two rows below are the resolutions over those photons only. These widths are over each method's own successful photons, and a method that splits fewer, easier pairs looks sharper there; the next section compares the methods on the same photons.

![Photon pairs, simulation alone: photons found right and the resolution over them](../../assets/comparison/CMP-2-pairs-pure.png)

*Simulation alone (CMP-2).*

![Photon pairs with a real random-trigger event laid on](../../assets/comparison/CMP-4-pairs-mixed.png)

*With a real random-trigger event laid on (CMP-4).*

## Resolution on the same photons

To compare widths fairly, take only the photons that every method found right (one-to-one), and measure each method on exactly those. "Found right" is each method's own share; "on its own photons" is the width over the photons it alone found right (the figures above); "on the common photons" is the fair comparison. Whole detector; width errors about 0.04 points at 1-2 GeV and 0.03 at 4-12 GeV.

| Photons | Common photons | Method | Found right | σ_E/E on its own photons | σ_E/E on the common photons | σ_x on the common photons |
|---|---|---|---|---|---|---|
| pairs, 1-2 GeV, alone | 5173 of 10038 | existing (neutral list) | 60.3% | 4.58% | 4.15% | 0.290 cm |
| | | ILRECO | 61.5% | 3.99% | 3.53% | 0.288 cm |
| | | network, start | 66.5% | 4.08% | 3.49% | 0.298 cm |
| | | network, tuned on mixed | 67.2% | 4.12% | 3.45% | 0.296 cm |
| pairs, 1-2 GeV, with background | 4675 of 10038 | existing (neutral list) | 59.1% | 4.65% | 4.14% | 0.286 cm |
| | | ILRECO | 60.3% | 4.02% | 3.47% | 0.286 cm |
| | | network, start | 59.5% | 4.27% | 3.70% | 0.310 cm |
| | | network, tuned on mixed | 65.1% | 4.24% | 3.43% | 0.299 cm |
| pairs, 4-12 GeV, alone | 5603 of 10156 | existing (neutral list) | 67.2% | 3.55% | 3.08% | 0.225 cm |
| | | ILRECO | 71.1% | 2.97% | 2.74% | 0.228 cm |
| | | network, start | 78.3% | 2.92% | 2.56% | 0.207 cm |
| | | network, tuned on mixed | 78.3% | 2.93% | 2.58% | 0.205 cm |
| single photons, 1-2 GeV, alone | 1718 of 2297 | existing (neutral list) | 81.9% | 4.35% | 4.11% | 0.309 cm |
| | | ILRECO | 84.9% | 3.82% | 3.53% | 0.316 cm |
| | | network, start | 84.6% | 3.96% | 3.50% | 0.340 cm |
| | | network, tuned on mixed | 84.6% | 3.95% | 3.50% | 0.339 cm |

These widths come from the one-to-one assignment (the found-right photons), so they are tighter than the σ_E/E of the single-photon figures, which take every photon with a shower. In this simulation the existing reconstruction's energies are about 3.4% low at 1-2 GeV; the others are within 0.8%.

## Two-photon separation

The share of pairs where each photon is found right, against the distance of the two photons on the calorimeter face. The distance where the curve passes 50% is the method's two-photon resolution.

![Two-photon separation, simulation alone: at the crystal-glass boundary the networks resolve half the pairs at about 4.5 cm](../../assets/comparison/CMP-5-separation-pure.png)

*Simulation alone (CMP-5).*

![Two-photon separation with a real random-trigger event laid on](../../assets/comparison/CMP-6-separation-mixed.png)

*With a real random-trigger event laid on (CMP-6).*

## Close pairs per method

The figures below take the same 28 027 simulated photon pairs of the test files (each photon 0.3-8 GeV, the two up to 20 cm apart) and measure the distance in block widths: 2.09 cm in the crystals, 4.01 cm in the lead glass and at the boundary, so that one block apart means the same in both detectors. For each pair one of four things happens: the method resolves it (two showers, each near its photon with the energy within 30%); it merges both photons into one shower; it makes a third shower near a photon; or a photon is otherwise lost (no shower near it, or its energy off by more than 30%).

![Outcomes of close pairs, simulation alone](../../assets/comparison/CMP-7-outcomes-pure.png)

*Simulation alone (CMP-7). Rows: share of pairs resolved, merged, with a third shower, otherwise lost; the four rows add to 100% at each distance. Columns: both photons in the crystals, in the lead glass, at the crystal-glass boundary. A point needs 50 pairs. At the boundary the existing reconstruction and ILRECO merge most pairs closer than 2 block widths; the networks resolve them. Far apart in the glass, a fifth of the pairs stay unresolved for every method because a photon has no shower within the match radius; this is common to all four and is not yet broken down further.*

### Separation at 1-3 block widths

The same numbers as bars in the three distance bands where the methods differ most, with the value on each bar.

![Pairs told apart out of 100, one to three block widths apart, simulation alone](../../assets/comparison/CMP-8-told-apart-pure.png)

*Simulation alone (CMP-8). Out of 100 pairs, how many are resolved; three bars per method (1-1.5, 1.5-2 and 2-3 block widths apart); the pair counts of the three bands are in each panel's title. Errors are binomial.*

### Resolution in close pairs

A photon with a partner nearby shares blocks with it: part of its energy sits in the partner's shower and the other way round. This figure takes the resolved pairs only and shows the energy resolution (half the 16-84% range of reconstructed over true energy) and the position resolution along the line joining the two photons, against the distance. The far points are the photon practically alone.

![Energy and position resolution of resolved close pairs, simulation alone](../../assets/comparison/CMP-9-widths-pure.png)

*Simulation alone, resolved pairs only, both photons of each pair (CMP-9). Each method is measured over the pairs it resolved itself: close up the networks keep more of the hard pairs, so their widths there are over a harder set (the common-photon table above compares on the same photons).*

### Energy sharing and position pull

Two things can go wrong in a resolved pair. The energy can be shared wrongly: the share of the weaker photon, reconstructed minus true, is shown as its median (a bias) and its width (top two rows, in percentage points of the pair's energy). And a photon's position can be pulled toward its partner or pushed away from it: the bottom row shows the median position error along the line joining the two (negative: toward the partner).

![Energy sharing and position pull in resolved pairs, simulation alone](../../assets/comparison/CMP-10-sharing-pure.png)

*Simulation alone, resolved pairs (CMP-10). The share bias stays within 1 percentage point for every method. In the glass, close to one block width apart, the existing reconstruction and ILRECO place each photon 0.35-0.6 cm too far from its partner; the networks show no pull there.*

### Pairs of unequal energy

In a π⁰ decay the two photons often have very different energies, and the weak one is the hard one to see beside the strong one. The resolved share is split by the ratio of the two photon energies (weaker over stronger).

![Resolved pairs by energy ratio, simulation alone](../../assets/comparison/CMP-11-asymmetry-pure.png)

*Simulation alone (CMP-11). Rows: energy ratio 0.5-1 (similar energies), 0.2-0.5, below 0.2 (one photon at most a fifth of the other). The networks' lead grows for the unequal pairs in the glass; ILRECO loses most there.*

## Close pairs with real background

The same 28 027 pairs, each with the hits of one real random-trigger event added (the pile-up an analysis meets). The copy of the network trained on simulation alone loses much of its lead here: it splits off extra showers and takes energy from the weaker photon. The copy tuned on mixed events keeps nearly all of it.

![Outcomes of close pairs with background](../../assets/comparison/CMP-12-outcomes-mixed.png)

*With a real random-trigger event laid on; read as CMP-7 (CMP-12).*

![Pairs told apart with background](../../assets/comparison/CMP-13-told-apart-mixed.png)

*With background; read as CMP-8 (CMP-13).*

![Resolution of resolved close pairs with background](../../assets/comparison/CMP-14-widths-mixed.png)

*With background; read as CMP-9 (CMP-14).*

![Energy sharing and pull with background](../../assets/comparison/CMP-15-sharing-mixed.png)

*With background; read as CMP-10 (CMP-15).*

![Resolved pairs by energy ratio with background](../../assets/comparison/CMP-16-asymmetry-mixed.png)

*With background; read as CMP-11 (CMP-16).*

## Limits

- Everything on this page rests on the simulation's detector response. Whether a gain in simulation carries over to real data is a separate question, studied inside the collaboration.
- With background, the extra-shower count includes the real photons of the laid-on event (no truth for them), so it is no fake rate there.
- Only the stitched network so far; the one-detector network, the picture network and the two peeling networks enter when each is tuned on mixed events.
- The network rows come from the offline route of the studies (the Python inference of the kit); the halld_recon plugin gives the same showers (checked shower for shower).

## Method

With the kit of this repository ([Training the networks](../train/)):

- the table: `kit/score/400_score.py` (one pass over all methods and samples);
- the figures CMP-1 to CMP-6: `kit/plots/1017_compare_figures.py`;
- the close-pair set CMP-7 onward: `kit/plots/1019_pair_separation.py` (per pair, from the ruler's own records; its resolved fraction equals the table's `pair_resolved_fraction` row in every region and distance bin);
- the common-photon table: `kit/score/1018_common_subset.py` (the ruler's per-photon records; rows identical to the table).
