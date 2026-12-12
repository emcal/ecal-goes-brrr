#!/bin/bash
# The smoke example: the whole chain of the kit on three small simulated tasks, on a CPU, in a few minutes.
#
#   examples/smoke/run_smoke.sh            (from the root of ecal-goes-brrr; needs uv)
#
# Input: examples/smoke/sim/smoke/gun-pair/t000, t008, t009, three tasks of 2000 simulated events each
# (two photons from a particle gun, 0.3-8 GeV, 0-20 cm apart, into the forward calorimeter). The task number
# decides the split everywhere in the kit: t%10 in 0-7 training, 8 validation, 9 test.
# Output: examples/smoke/out/ (training files, the trained network and shower head, the exported weights,
# the showers of the test task, the score table and the figures). The run takes a few minutes and trains for
# two epochs only: it checks that every step runs, the numbers it gives mean nothing.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$ROOT"
SIM=examples/smoke/sim/smoke
OUT=examples/smoke/out
rm -rf "$OUT"; mkdir -p "$OUT"

# CPU only, two threads, low priority: the smoke run must not disturb anything else on the machine
export CUDA_VISIBLE_DEVICES="" OMP_NUM_THREADS=2 MKL_NUM_THREADS=2
PY="nice -n 19 uv run -q python"

echo "== 1/7 training files (one-detector form) from the simulated tasks"
$PY kit/data/343_make_onedet_training.py --out "$OUT/train-files" $SIM/gun-pair/t000 $SIM/gun-pair/t008 $SIM/gun-pair/t009

echo "== 2/7 train the share network (two epochs)"
$PY kit/train/345_train_onedet.py --data "$OUT/train-files" --out "$OUT/net" --epochs 2 --seed 1 --passes 2 --sum-weight 10

echo "== 3/7 train the shower head (two epochs)"
$PY kit/train/346_train_shower_head.py --data "$OUT/train-files" --out "$OUT/head" --epochs 2 --seed 1

echo "== 4/7 export the weights for the C++ plugin (safetensors)"
mkdir -p "$OUT/export"
$PY kit/export/1012_export_onedet.py --model "$OUT/net/model.pt" --head "$OUT/head/head.pt" --out "$OUT/export/smoke.safetensors" \
    --reference "$OUT/train-files/smoke-gun-pair-t009.npz" --events 50 --ref-out "$OUT/export/smoke-ref" --threads 2

echo "== 5/7 showers of the test task"
$PY kit/infer/347_infer_onedet.py --model "$OUT/net/model.pt" --head "$OUT/head/head.pt" --assembly plain \
    --out-dir "$OUT/showers" "$OUT/train-files/smoke-gun-pair-t009.npz"

echo "== 6/7 score: the network against the existing reconstruction on the test task"
kit/score/get_ilreco_profiles.sh > /dev/null   # ilreco's profile tables, once (needs the network the first time)
T=$SIM/gun-pair/t009
cat > "$OUT/inputs.yaml" <<EOF
# The test task scored twice: the existing reconstruction (its neutral list, read from the event record) and the
# network's showers (an offline showers file). Method names end in -pure: simulated events alone.
- {sample: gun-pair, kind: sim, split: test, pairs: true, method: ref-released-neutral-pure, tag_index: neutral, file: [$T/reco-image/ecal.root], truth: [$T/block_truth.txt.gz]}
- {sample: gun-pair, kind: sim, split: test, pairs: true, method: AI-smoke-pure, tag_index: 0, showers: [$OUT/showers/smoke-gun-pair-t009.root], file: [$T/reco-image/ecal.root], truth: [$T/block_truth.txt.gz]}
EOF
$PY kit/score/400_score.py --inputs "$OUT/inputs.yaml" --out "$OUT/table.yaml"

echo "== 7/7 figures"
$PY kit/plots/1017_compare_figures.py --table "$OUT/table.yaml" --out "$OUT/figures" --records pure \
    --method ref-released-neutral "existing reconstruction (neutral list)" --method AI-smoke "smoke network (2 epochs)"

echo "SMOKE-DONE: $(ls "$OUT"/figures/*.png | wc -l) figures, $(command grep -c '^- {method:' "$OUT/table.yaml") table rows in $OUT"
