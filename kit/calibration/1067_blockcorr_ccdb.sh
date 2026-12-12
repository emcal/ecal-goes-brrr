#!/bin/bash
# Phase 13 step 0: load a per-block energy correction table into one of our calibration database copies, as the
# table /ECAL/blockcorr that the ilreco_ai plugin's BLOCKCORR hit factories read (BlockCorr.h of the plugin).
# Needs the ccdb command line tool (a halld_recon environment).
#   bash 1067_blockcorr_ccdb.sh <sqlite> <table file>
#   env VARIATION=<name> (default: default), RUNS=<min>-<max> (default: 0-, every run)
# <table file>: one line per block, "detector row col s_lo E_lo s_hi E_hi" ('#' comments); detector 1 = ECAL crystals
# (40 x 40), 2 = FCAL glass (59 x 59); s = E_measured / E_true at the photon energies E_lo and E_hi (GeV), linear in
# log E between them; a block not listed has scale 1.
# 1. creates the table type once: 5081 rows (one per grid position of both detectors: 1600 + 3481), because a
#    calibration database table has a fixed row count; a shorter table is padded with rows "0 0 0 1 1 1 1" (detector 0 =
#    padding, ignored by the plugin); a longer one or a malformed line stops the script;
# 2. adds the table for the run range;
# 3. jobs read constants as of their calibration time (simulation 2025-12-24, data 2026-11-30): in our copies only, the new
#    entry is dated 2020-01-01 00:00:00 plus k seconds, k = the number of earlier /ECAL/blockcorr entries, so that every
#    calibration time sees it and a later load replaces an earlier one (no tie between two back-dated entries).
# A job then runs with JANA_CALIB_URL=sqlite:///<sqlite> and -PDEFTAG:DECALHit=BLOCKCORR -PDEFTAG:DFCALHit=BLOCKCORR.
set -euo pipefail
DB=$1 TABLE=$2
VARIATION=${VARIATION:-default} RUNS=${RUNS:-0-}
NROWS=5081
export CCDB_USER=ilreco_ai
U=sqlite:///$DB
c() { ccdb -c "$U" "$@" 2>&1 | command grep -v "SyntaxWarning\|re.compile\|ANSI_RE" || true; }
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
python3 - "$TABLE" "$T/table.txt" "$NROWS" <<'PY'
import math, sys
src, out, nrows = sys.argv[1], sys.argv[2], int(sys.argv[3])
rows, seen = [], set()
for n, line in enumerate(open(src), 1):
    line = line.split("#")[0].split()
    if not line: continue
    if len(line) != 7: sys.exit(f"{src} line {n}: expected detector row col s_lo E_lo s_hi E_hi")
    det, row, col = (int(v) for v in line[:3]); s_lo, E_lo, s_hi, E_hi = (float(v) for v in line[3:])
    if det == 0: continue
    size = {1: 40, 2: 59}.get(det)
    if size is None or not (0 <= row < size and 0 <= col < size): sys.exit(f"{src} line {n}: no such block")
    if (det, row, col) in seen: sys.exit(f"{src} line {n}: block listed twice")
    if not all(math.isfinite(v) and v > 0 for v in (s_lo, E_lo, s_hi, E_hi)): sys.exit(f"{src} line {n}: values must be positive")
    if E_hi <= E_lo and s_hi != s_lo: sys.exit(f"{src} line {n}: E_hi <= E_lo (constant) needs s_hi = s_lo")
    seen.add((det, row, col)); rows.append(f"{det} {row} {col} {s_lo!r} {E_lo!r} {s_hi!r} {E_hi!r}")
if len(rows) > nrows: sys.exit(f"{src}: {len(rows)} blocks, more than the {nrows} grid positions")
changed = sum(1 for r in rows if float(r.split()[3]) != 1 or float(r.split()[5]) != 1)
rows += ["0 0 0 1 1 1 1"] * (nrows - len(rows))
open(out, "w").write("\n".join(rows) + "\n")
print(f"table {src}: {len(seen)} blocks ({changed} with a scale other than 1), padded to {nrows} rows")
PY
if [ -z "$(python3 - "$DB" <<'PY'
import sqlite3, sys
c = sqlite3.connect(sys.argv[1])
ecal = c.execute("select id from directories where name='ECAL' and parentId=0").fetchone()[0]
print(c.execute("select id from typeTables where directoryId=? and name='blockcorr'", (ecal,)).fetchone() or "")
PY
)" ]; then
  c user --create ilreco_ai
  c mktbl /ECAL/blockcorr -r $NROWS detector=int row=int col=int s_lo=double E_lo=double s_hi=double E_hi=double \
    "#per-block energy scale of ECAL (detector 1) and FCAL (detector 2) blocks: s = E_measured/E_true, linear in log E between (E_lo, s_lo) and (E_hi, s_hi), constant outside; detector 0 = padding; ilreco_ai plugin, BLOCKCORR hits"
fi
[ "$VARIATION" = default ] || c mkvar "$VARIATION" -p default
c add /ECAL/blockcorr -v "$VARIATION" -r "$RUNS" "$T/table.txt" "#$(basename "$TABLE") $(sha256sum < "$TABLE" | cut -c1-12)"
python3 - "$DB" <<'PY'
import sqlite3, sys
db = sqlite3.connect(sys.argv[1]); c = db.cursor()
ecal = c.execute("select id from directories where name='ECAL' and parentId=0").fetchone()[0]
t = c.execute("select id from typeTables where directoryId=? and name='blockcorr'", (ecal,)).fetchone()[0]
a = [r[0] for r in c.execute("select a.id from assignments a join constantSets s on a.constantSetId=s.id where s.constantTypeId=? order by a.id", (t,))]
k = len(a) - 1
c.execute(f"update assignments set created=datetime('2020-01-01 00:00:00', '+{k} seconds'), modified=datetime('2020-01-01 00:00:00', '+{k} seconds') where id=?", (a[-1],))
db.commit(); print(f"/ECAL/blockcorr: entry {a[-1]} dated 2020-01-01 00:00:00 + {k} s ({len(a)} entries in all)")
PY
c -v "$VARIATION" -r 132404 dump /ECAL/blockcorr | command grep -v "^ *0 *0 *0 " | head -8
