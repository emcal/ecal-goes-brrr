"""The one blind-run guard of the ECAL scripts.

A blind analysis's list of runs is never read. In the program three routes reached blind runs on
2026-12-04 although every script checked its own run list: a run list built before the blind list existed, a reviewer's
brief that named a file holding blind rows, and a glob over a records folder. So the check sits where files are opened:

  import blind_guard; blind_guard.install()     # at the top of every script that reads real data

install() wraps builtins.open, io.open and os.scandir/os.listdir results: opening a path that names a blind run, or
lies under a held folder (blind-held, blind-quarantine-2026-12-04, BLIND-NOT-TO-BE-READ-2026-12-04), stops the
script; listing a folder silently leaves those entries out. numpy.load and pathlib reads go through io.open and are
covered; ROOT/uproot readers are not (use check() on the path first).

  refuse(runs)        stop if any run is blind
  check(path)         stop if the path names a blind run or a held folder
  run_dirs(root)      numeric run folders of root, blind ones left out
  glob(root, pattern) Path.glob with blind and held paths left out
"""
import builtins
import io
import os
import re
from pathlib import Path

# The kit reads the blind list from the file named by BLIND_RUNS_FILE (run numbers separated by white space).
# Without it no run is blind: set it before reading real data of a period that has a blind analysis.
LIST = Path(os.environ["BLIND_RUNS_FILE"]) if os.environ.get("BLIND_RUNS_FILE") else None
HELD = ("blind-held", "blind-quarantine-2026-12-04", "BLIND-NOT-TO-BE-READ-2026-12-04")


def _load():
    if LIST is None:
        return set()
    runs = set(LIST.read_text().split())
    if not runs:
        raise SystemExit(f"blind list {LIST} is empty")
    return runs


BLIND = _load()
_RX = re.compile(r"(?<!\d)(" + "|".join(sorted(BLIND)) + r")(?!\d)") if BLIND else re.compile(r"(?!x)x")


def is_blind_path(p):
    s = os.fspath(p) if not isinstance(p, int) else ""
    if not isinstance(s, str):
        s = s.decode(errors="ignore")
    if any(h in s for h in HELD):
        return True
    for part in re.split(r"[/\\]", s):
        if len(re.findall(r"(?<!\d)\d{6}(?!\d)", part)) >= 2:   # a range ("...-131593-133606.csv") names no single run
            continue
        if _RX.search(part):
            return True
    return False


def refuse(runs):
    bad = sorted({str(r) for r in runs if str(r) in BLIND})
    if bad:
        raise SystemExit("All-AI blind runs refused: " + " ".join(bad))


def check(path):
    if is_blind_path(path):
        raise SystemExit(f"blind run or held folder refused: {path}")
    return path


def run_dirs(root):
    return sorted(p for p in Path(root).iterdir() if p.is_dir() and p.name.isdigit() and p.name not in BLIND)


def glob(root, pattern):
    return sorted(p for p in Path(root).glob(pattern) if not is_blind_path(p))


_installed = False


def install():
    """Guard every open of this process (see the module text)."""
    global _installed
    if _installed:
        return
    _open, _scandir, _listdir = builtins.open, os.scandir, os.listdir

    def guarded_open(file, *a, **k):
        if not isinstance(file, int):
            check(file)
        return _open(file, *a, **k)

    class _Scan:
        def __init__(self, it):
            self.it = it

        def __iter__(self):
            return (e for e in self.it if not is_blind_path(e.path))

        def __enter__(self):
            return self

        def __exit__(self, *exc):
            close = getattr(self.it, "close", None)
            if close:
                close()

        def close(self):
            self.__exit__()

    def guarded_scandir(path="."):
        return _Scan(_scandir(path))

    def guarded_listdir(path="."):
        base = os.fspath(path) if not isinstance(path, int) else ""
        return [n for n in _listdir(path) if not is_blind_path(os.path.join(base, n) if isinstance(base, str) else n)]

    builtins.open = guarded_open
    io.open = guarded_open
    os.scandir = guarded_scandir
    os.listdir = guarded_listdir
    _installed = True
