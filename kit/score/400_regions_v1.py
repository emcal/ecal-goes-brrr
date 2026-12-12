#!/usr/bin/env python
"""The ruler's acceptance and regions as they were before the audit (frozen; decisions/section 7, item 0).

A verbatim copy of `Acceptance` and `region_of` of 400_score.py before the change (grid acceptance by `covered`, the
8-neighbour rim test, inner_edge exempt), with the bands, match radii and position tolerances of that time as
constants. It imports nothing from 400_score.py and reads no yaml, so the scripts that must keep the old rule do not
move when the live ruler changes:
  211_ilreco_calibrate.py   the single-photon calibration selection of ILRECO and AI (runners 330_ai_evaluate.sh,
                            216_ilreco_profiles_campaign.sh): its constants stay those of the old selection
  711_face_point.py         the offset study of the audit, a study of the old rule
  731_headline_rows.py      the retired region "rim" (code 4) of the /24 caches

Frame: the block table below is `kit/geometry/blocks.csv` as it stands (the GitHub geometry, 0.189 / 0.022 cm
off the simulated calorimeter in x / y, change 5). The old rule used it unshifted; so does this copy.
"""
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[2]
BLOCKS_CSV = REPO / "kit/geometry/blocks.csv"
REGIONS_V1 = {"inner_edge": [0.0, 6.3], "crystals": [6.3, 37.6], "boundary": [37.6, 45.8], "glass": [45.8, 112.0]}
MATCH_RADIUS_V1 = {"crystals": 4.2, "inner_edge": 4.2, "boundary": 8.0, "glass": 8.0, "rim": 8.0}
POSITION_V1 = {"crystals": 2.09, "inner_edge": 2.09, "boundary": 4.0, "glass": 4.0, "rim": 4.0}
# face planes and the crystal half width of the old rule (400_score.yaml before change 5)
FACE_Z_V1 = {"crystals": 637.54, "glass": 625.25}
CRYSTAL_HALF_V1 = 41.8


# ---- verbatim from 400_score.py (sha256 0fd9307b619d...), lines 71-117 -------------------------------------------------
class Acceptance:
    """Which face points lie on a real block (crystal or glass), from the block table of the 2025-01 geometry."""

    def __init__(self, blocks_csv):
        import csv
        rows = list(csv.DictReader(open(blocks_csv)))
        self.grids = {}
        for kind in ("crystal", "glass"):
            xy = np.array([(float(r["x_cm"]), float(r["y_cm"])) for r in rows if r["type"] == kind])
            # pitch from the span of the block centres over the grid (40 crystal, 59 glass columns: hit record);
            # spacings between neighbours jitter by up to 0.1 cm in the geometry, so no median of differences
            n_cols = 40 if kind == "crystal" else 59
            pitch = float(xy[:, 0].max() - xy[:, 0].min()) / (n_cols - 1)
            x0, y0 = xy[:, 0].min(), xy[:, 1].min()
            cells = set(zip(np.rint((xy[:, 0] - x0) / pitch).astype(int).tolist(), np.rint((xy[:, 1] - y0) / pitch).astype(int).tolist()))
            self.grids[kind] = (x0, y0, pitch, cells)

    def covered(self, x, y):
        for x0, y0, pitch, cells in self.grids.values():
            if (int(round((x - x0) / pitch)), int(round((y - y0) / pitch))) in cells:
                return True
        return False

    def pitch_at(self, x, y):
        x0, y0, pitch, cells = self.grids["crystal"]
        return pitch if (int(round((x - x0) / pitch)), int(round((y - y0) / pitch))) in cells else self.grids["glass"][2]


def region_of(x, y, regions, acceptance=None):
    """Region of each face point by max(|x|, |y|); with an acceptance map, a point on no block is outside ("") and a
    point whose 8 neighbours one pitch away are not all on blocks is "rim" (outer edge of the glass; the beam-hole
    border keeps its inner_edge region)."""
    r = np.maximum(np.abs(x), np.abs(y))
    out = np.full(len(r), "", dtype=object)
    for name, (lo, hi) in regions.items():
        out[(r >= lo) & (r < hi)] = name
    if acceptance is not None:
        for i in range(len(r)):
            if not acceptance.covered(x[i], y[i]):
                out[i] = ""
                continue
            if out[i] == "inner_edge":
                continue
            p = acceptance.pitch_at(x[i], y[i])
            if not all(acceptance.covered(x[i] + dx * p, y[i] + dy * p) for dx in (-1, 0, 1) for dy in (-1, 0, 1)):
                out[i] = "rim"
    return out
