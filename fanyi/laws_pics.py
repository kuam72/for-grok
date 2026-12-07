"""Teaching drawings for common laws: {law name: inline SVG}, from laws_pics_<part>.py.

Served one at a time (/api/law/pic) so the list of laws stays small; the law card and its talk show the drawing."""

from __future__ import annotations

import importlib

PARTS = ["phy", "gen"]          # every file is named here, so a packaged app finds them without listing a folder
_ALL: dict | None = None


def all_pics() -> dict:
    global _ALL
    if _ALL is None:
        _ALL = {}
        for part in PARTS:
            try:
                module = importlib.import_module(f"{__package__}.laws_pics_{part}")
            except ImportError:
                continue
            _ALL.update(module.PICS)
    return _ALL


def get(name: str) -> str | None:
    return all_pics().get(name)
