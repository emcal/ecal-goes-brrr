"""Find a file of the kit by its name, whatever kit folder holds it.

The scripts load their siblings by file name (for example 345_train_onedet.py loads 344_onedet_net.py). In the
original program they all sat in one folder; here they are sorted into data/, nets/, train/, infer/, export/,
score/ and plots/, and kit_file() looks the name up in all of them.
"""
from pathlib import Path

KIT = Path(__file__).resolve().parent
ROOT = KIT.parent
_INDEX = None


def kit_file(name):
    """Path of the kit file called `name` (a bare file name such as "344_onedet_net.py")."""
    global _INDEX
    if _INDEX is None:
        _INDEX = {}
        for p in sorted(KIT.rglob("*")):
            if p.is_file() and "__pycache__" not in p.parts:
                _INDEX.setdefault(p.name, p)
    if name not in _INDEX:
        raise FileNotFoundError(f"{name} is not part of the kit ({KIT})")
    return _INDEX[name]
