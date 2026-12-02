"""The catalogue: names of the dishes of the world, by cuisine.

The collection in recipes.py holds dishes written out to the gram. The world has far more dishes than that: this is
the list of their names, each with its cuisine, its kind and one line saying what it is. A name in the catalogue has
no recipe of its own; the page offers to have the cook's model write it (recipes.compose), in the form of the
collection and through the same checks.

A part is a module `dishes_<name>.py` with DISHES, a text of lines `菜系|类别|菜名|一句话`, and optionally REGIONS,
which says in which part of the world a cuisine lies that the collection does not know yet.
"""

from __future__ import annotations

import importlib
import re

from . import recipes

# Listed by name, not found by looking at the folder: inside the packaged apps the modules are not files on disk.
NAMES = ["cn_seed", "cn_chuan", "cn_yue", "cn_jiangzhe", "cn_lujing", "cn_central", "cn_south2", "cn_northwest", "cn_common",
         "jp", "kr_th_vn", "sea_south", "west_asia", "eu_south", "eu_north", "americas", "africa_oceania"]
LINE = re.compile(r"^([^|]+)\|([^|]+)\|([^|]+)\|([^|]*)$")


def _read() -> tuple[list[tuple[str, str, str, str]], list[str]]:
    """Every line of every part, the first of a name within a cuisine winning; and what is wrong with the rest."""
    out, bad, seen = [], [], set()
    for n in NAMES:
        part = importlib.import_module(f"{__package__}.dishes_{n}")
        recipes._REGION.update(getattr(part, "REGIONS", {}))
        for i, line in enumerate(part.DISHES.strip().splitlines(), 1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            m = LINE.match(line)
            if not m:
                bad.append(f"{n} line {i}: not 菜系|类别|菜名|一句话")
                continue
            cuisine, kind, name, note = (x.strip() for x in m.groups())
            if recipes.left_out(cuisine):             # not wanted in the app: see recipes.LEFT_OUT
                continue
            if kind not in recipes.KINDS:
                bad.append(f"{n} line {i}: kind {kind}")
            elif recipes.region(cuisine) in ("", "其他"):
                bad.append(f"{n} line {i}: {cuisine} has no part of the world")
            elif not 2 <= len(name) <= 16 or re.search(r"[A-Za-z|{}]", name + note) or not 4 <= len(note) <= 40:
                bad.append(f"{n} line {i}: name or note of {name}")
            elif (cuisine, name) not in seen:
                seen.add((cuisine, name))
                out.append((cuisine, kind, name, note))
    return out, bad


ALL, _BAD = _read()
CUISINES = list(dict.fromkeys(recipes.CUISINES + [d[0] for d in ALL]))


def _written() -> set[str]:
    return {r["name"] for r in recipes.RECIPES.values() if recipes.group(r) == "日常"}


def problems() -> list[str]:
    return list(_BAD)


def counts() -> list[dict]:
    """How many names each cuisine has in the catalogue beyond the dishes written out, in the order of the cuisines."""
    have, n, kinds = _written(), {}, {}
    for cuisine, kind, name, _ in ALL:
        if name not in have:
            n[cuisine] = n.get(cuisine, 0) + 1
            k = kinds.setdefault(cuisine, {})
            k[kind] = k.get(kind, 0) + 1
    return [{"cuisine": c, "region": recipes.region(c), "count": n[c], "kinds": kinds[c]} for c in CUISINES if c in n]


def find(cuisine: str = "", region: str = "", kind: str = "", q: str = "", offset: int = 0, limit: int = 60) -> dict:
    """Names of the catalogue that have no recipe in the collection. One the cook has had written carries its id."""
    have = _written()
    mine = {r["name"]: k for k, r in recipes.MINE_RECIPES.items()}
    words = q.split()
    hit = [d for d in ALL if d[2] not in have and (not cuisine or d[0] == cuisine) and (not kind or d[1] == kind)
           and (not region or recipes.region(d[0]) == region) and all(w in d[2] or w in d[3] or w in d[0] for w in words)]
    page = hit[max(0, offset):max(0, offset) + max(1, min(200, limit))]
    return {"total": len(hit), "dishes": [{"cuisine": c, "kind": k, "name": n, "note": t, **({"id": mine[n]} if n in mine else {})} for c, k, n, t in page]}


def about(name: str, cuisine: str = "") -> str:
    """What the catalogue says a dish is: handed to the model that writes it, so that it writes the right one."""
    for c, k, n, t in ALL:
        if n == name and (not cuisine or c == cuisine):
            return f"{c.replace('中国·', '中国 ')}，{k}：{t}"
    return ""
