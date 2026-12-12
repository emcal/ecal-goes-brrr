#!/usr/bin/env python
"""Write the ruler's inputs for the test split of a pulled simulation campaign (tasks with t%10 == 9).

One entry per sample and method; an entry lists the records, truth files and (offline methods) showers files of all
test tasks of the sample. Methods: the two references (per-detector and neutral lists) and every offline showers file
name given with --offline NAME=FILE (e.g. ILRECO-s1=ilreco-s1.root, AI-4a=ai-4a.root).

  uv run --with pyyaml python kit/score/404_campaign_inputs.py <campaign folder> \
      --offline ILRECO-s1=ilreco-s1.root --out p4-test.yaml
"""
import argparse
from pathlib import Path

MASS = {"pi0": "pi0", "eta-gg": "eta"}


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("campaign", type=Path)
    p.add_argument("--offline", action="append", default=[])
    p.add_argument("--split", default="test", choices=["test", "val"])
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args()
    want = 9 if a.split == "test" else 8
    lines = [f"# {a.split} split (t%10 == {want}) of {a.campaign} (written by kit/score/404_campaign_inputs.py)"]
    for sample_dir in sorted(d for d in a.campaign.iterdir() if d.is_dir()):
        tasks = [t for t in sorted(sample_dir.glob("t*")) if (t / "DONE").exists() and int(t.name[1:]) % 10 == want]
        if not tasks:
            continue
        s = sample_dir.name
        extra = (f"mass: {MASS[s]}, " if s in MASS else "") + ("pairs: true, " if s == "gun-pair" else "")
        truth = [str(t / "block_truth.txt.gz") for t in tasks]
        for tree, m in (("image", "ref-released"), ("r590-fix", "ref-fixed")):
            files = [str(t / f"reco-{tree}" / "ecal.root") for t in tasks]
            if not all(Path(f).exists() for f in files):
                continue
            lines.append(f"- {{sample: {s}, kind: sim, split: {a.split}, {extra}method: {m}, tag_index: 0, file: {files}, truth: {truth}}}")
            lines.append(f"- {{sample: {s}, kind: sim, split: {a.split}, {extra}method: {m}-neutral, tag_index: neutral, file: {files}, truth: {truth}}}")
        files = [str(t / "reco-image" / "ecal.root") for t in tasks]
        for spec in a.offline:
            name, fname = spec.split("=")
            showers = [str(t / fname) for t in tasks]
            if all(Path(x).exists() for x in showers):
                lines.append(f"- {{sample: {s}, kind: sim, split: {a.split}, {extra}method: {name}, tag_index: 0, showers: {showers}, file: {files}, truth: {truth}}}")
    a.out.write_text("\n".join(lines) + "\n")
    print(f"wrote {a.out}: {len(lines) - 1} entries")


if __name__ == "__main__":
    main()
