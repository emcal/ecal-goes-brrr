#!/bin/bash
# Fetch the two shower-profile tables of ilreco (https://github.com/emcal/ilreco, MIT licence) that the ruler
# (400_score.py) reads to split the hits of a reference shower that links hits without energies.
# They are 6 MB each, so they are fetched rather than kept in this repository.
#
#   kit/score/get_ilreco_profiles.sh [folder]      default: external/ilreco/data (the ruler's default; or set ILRECO_DATA)
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
DEST="${1:-$ROOT/external/ilreco/data}"
COMMIT=fdcd4a1c983ca1c42bb47220e6be9dae794a82d6   # the ilreco version the program scored with
mkdir -p "$DEST"
for name in prof_pwo.dat prof_lg.dat; do
  if [ -s "$DEST/$name" ]; then echo "have $DEST/$name"; continue; fi
  curl -fsSL -o "$DEST/$name.part" "https://raw.githubusercontent.com/emcal/ilreco/$COMMIT/data/$name"
  mv "$DEST/$name.part" "$DEST/$name"
  echo "fetched $DEST/$name"
done
