"""What every letter in a formula of the reference stands for, and in what unit it is measured.

SYMBOLS[name of the law] = [(symbol as written in the formula, what it is, unit or "" when it has none), ...]
in the order the symbols appear in the formula. The parts are listed by name: inside the packaged apps the
modules are not files on disk. A test checks that every symbol listed appears in its formula.
"""

from __future__ import annotations

import importlib

PARTS = ["a", "b", "c", "d"]

SYMBOLS: dict[str, list[tuple[str, str, str]]] = {}
for _p in PARTS:
    try:
        _m = importlib.import_module(f"{__package__}.laws_symbols_{_p}")
    except ModuleNotFoundError:          # a part not written yet
        continue
    for _name, _rows in _m.SYMBOLS.items():
        SYMBOLS[_name] = [tuple(r) for r in _rows]
