"""Recipes from around the world, precise to the step, with amounts that follow the cook.

Two sets: dishes for the time of losing weight (cuisines that start with 减脂), and the everyday dishes of the
world's kitchens. Every recipe lists each ingredient and seasoning in grams and gives its steps in order; a step
does not carry numbers of its own but refers to the list ({生抽}, or {盐:1} for one gram of the salt), so that
when the number of people or the weight of a main ingredient changes, every amount in every step changes with it.

Not everything grows with the food: the oil in the pan and whole spices grow more slowly ("缓"), the water for
blanching and the oil for deep-frying not at all ("定").
"""

from __future__ import annotations

import re

from . import (recipes_asia_south, recipes_cn_home, recipes_cn_north, recipes_cn_south, recipes_cn_west, recipes_diet_cn, recipes_diet_world,
               recipes_europe, recipes_jp_kr, recipes_west_south)
from .foodtable import FOOD, OILS, SALT

PARTS = [recipes_diet_cn, recipes_diet_world, recipes_cn_home, recipes_cn_west, recipes_cn_south, recipes_cn_north, recipes_jp_kr, recipes_asia_south,
         recipes_europe, recipes_west_south]
KINDS = ["主菜", "主食", "蔬菜", "汤", "早餐", "小食", "甜点"]
ROLES = ["主料", "配料", "调料"]
REF = re.compile(r"\{([^{}:]+)(?::([\d.]+))?\}")
SLOW = 0.75          # an amount marked 缓 grows with the food to this power: twice the food, 1.7 times the oil


def key(r: dict) -> str:
    return r["cuisine"] + "/" + r["name"]


RECIPES: dict[str, dict] = {}
for _part in PARTS:
    for _r in _part.RECIPES:
        RECIPES[key(_r)] = _r
CUISINES = [c for part in PARTS for c in part.CUISINES]


def group(r: dict) -> str:
    return "减脂" if r["cuisine"].startswith("减脂") else "日常"


def eaten(item: tuple) -> float:
    """Of the listed grams, how many are eaten: of deep-frying oil about a tenth, of blanching water nothing."""
    name, grams = item[0], item[1]
    if len(item) > 3 and item[3] == "定":
        return grams * 0.1 if name in OILS else 0.0
    return grams


def nutrition(r: dict) -> dict:
    """What one person gets when the dish is shared among the people it is written for."""
    tot = [0.0, 0.0, 0.0, 0.0]
    salt = oil = 0.0
    for it in r["items"]:
        g = eaten(it)
        v = FOOD.get(it[0], (0, 0, 0, 0))
        for i in range(4):
            tot[i] += v[i] * g / 100
        salt += SALT.get(it[0], 0) * g / 100
        if it[0] in OILS:
            oil += g
    n = r["serves"]
    return {"kcal": round(tot[0] / n), "protein": round(tot[1] / n, 1), "fat": round(tot[2] / n, 1), "carb": round(tot[3] / n, 1),
            "salt": round(salt / n, 1), "oil": round(oil / n, 1)}


def scale(grams: float, factor: float, flag: str = "") -> float:
    """An amount when the dish is made `factor` times as large."""
    return grams if flag == "定" else grams * factor ** SLOW if flag == "缓" else grams * factor


def show(grams: float) -> str:
    """Grams the way a kitchen scale can follow them."""
    near = lambda x: int(x + 0.5)                   # halves go up, as on the page  # noqa: E731
    g = near(grams * 2) / 2 if grams < 10 else near(grams) if grams < 100 else near(grams / 5) * 5 if grams < 1000 else near(grams / 10) * 10
    if grams > 0 and g == 0:
        g = 0.5
    return f"{g:g}"


def made(r: dict, factor: float = 1.0) -> dict:
    """The recipe written out for `factor` times its amounts: the list, and the steps with their amounts filled in."""
    flags = {it[0]: (it[3] if len(it) > 3 else "") for it in r["items"]}
    items = [{"name": it[0], "grams": scale(it[1], factor, flags[it[0]]), "role": it[2], "scaling": flags[it[0]]} for it in r["items"]]
    base = {it[0]: it[1] for it in r["items"]}

    def fill(m):
        name, part = m.group(1), m.group(2)
        return f"{name} {show(scale(float(part) if part else base[name], factor, flags[name]))} 克"

    return {"items": items, "steps": [REF.sub(fill, s) for s in r["steps"]], "people": round(r["serves"] * factor * 2) / 2}


def summaries() -> list[dict]:
    out = []
    for k, r in RECIPES.items():
        n = nutrition(r)
        out.append({"id": k, "name": r["name"], "cuisine": r["cuisine"], "kind": r["kind"], "set": group(r), "serves": r["serves"], "minutes": r["minutes"],
                    "kcal": n["kcal"], "protein": n["protein"], "main": [it[0] for it in r["items"] if it[2] == "主料"],
                    "has": "".join(it[0] for it in r["items"])})
    return out


def find(dish: str) -> str:
    """The recipe for a dish named in a menu, or an empty string. A dish for losing weight is preferred."""
    hits = [k for k, r in RECIPES.items() if r["name"] == dish]
    hits.sort(key=lambda k: (not k.startswith("减脂"), k))
    return hits[0] if hits else ""


def pairs(r: dict) -> list[dict]:
    """What goes with a dish to make a meal: for a main dish a staple, a vegetable and a soup, and so on,
    from the same set and, where there is one, the same part of the world."""
    want = {"主菜": ["主食", "蔬菜", "汤"], "主食": ["蔬菜", "汤"], "蔬菜": ["主菜", "主食"], "汤": ["主菜", "主食"], "早餐": ["小食"], "小食": [], "甜点": []}[r["kind"]]
    region = r["cuisine"].split("·")[0]
    out = []
    for kind in want:
        pool = [(k, x) for k, x in RECIPES.items() if x["kind"] == kind and group(x) == group(r) and x is not r]
        near = [p for p in pool if p[1]["cuisine"] == r["cuisine"]] or [p for p in pool if p[1]["cuisine"].split("·")[0] == region] or pool
        if not near:
            continue
        near.sort(key=lambda p: p[0])
        k, x = near[sum(map(ord, r["name"])) % len(near)]          # the same dish always gets the same company
        out.append({"id": k, "name": x["name"], "kind": kind, "kcal": nutrition(x)["kcal"], "protein": nutrition(x)["protein"]})
    return out


def full(k: str) -> dict | None:
    r = RECIPES.get(k)
    if not r:
        return None
    return {"id": k, "name": r["name"], "cuisine": r["cuisine"], "kind": r["kind"], "set": group(r), "serves": r["serves"], "minutes": r["minutes"],
            "items": [{"name": it[0], "grams": it[1], "role": it[2], "scaling": it[3] if len(it) > 3 else ""} for it in r["items"]],
            "steps": r["steps"], "more": r["more"], "tips": r["tips"], "nutrition": nutrition(r), "pairs": pairs(r), "slow": SLOW}


def problems(recipes: list | None = None) -> list[str]:
    """What is wrong with the form of the recipes: every amount in grams, every item used in the steps,
    parts adding up, nothing left open. An empty list when all is well."""
    bad = []
    for k, r in (RECIPES.items() if recipes is None else [(key(r), r) for r in recipes]):
        def no(msg, k=k):
            bad.append(f"{k}: {msg}")

        if r["kind"] not in KINDS or not (1 <= r["serves"] <= 6) or not (5 <= r["minutes"] <= 240):
            no("kind, serves or minutes")
        items = {}
        for it in r["items"]:
            if len(it) not in (3, 4) or it[2] not in ROLES or not (0 < it[1] <= 5000) or (len(it) == 4 and it[3] not in ("缓", "定")) or it[0] in items:
                no(f"item {it!r}")
            items[it[0]] = float(it[1])
            if it[0] not in FOOD:
                no(f"{it[0]} is not in the food table")
        if not any(it[2] == "主料" for it in r["items"]):
            no("no main ingredient")
        if not 4 <= len(r["steps"]) <= 10:
            no("number of steps")
        used: dict[str, list] = {}
        for i, s in enumerate(r["steps"]):
            for name, part in REF.findall(s):
                if name not in items:
                    no(f"step {i + 1} refers to {name}")
                used.setdefault(name, []).append(float(part) if part else None)
            rest = REF.sub("", s)
            if re.search(r"\d+(\.\d+)?\s*(克|毫升|汤匙|茶匙|勺)", rest) or "{" in rest or "}" in rest:
                no(f"step {i + 1} carries an amount of its own")
        for name, grams in items.items():
            parts = used.get(name)
            if not parts:
                no(f"{name} is never used")
            elif any(p is not None for p in parts) and (any(p is None for p in parts) or abs(sum(parts) - grams) > max(0.26, grams * 0.03)):
                no(f"the parts of {name} do not add up to {grams:g}")
            elif all(p is None for p in parts) and len(parts) > 1:
                no(f"{name} is used whole more than once")
        text = r["name"] + "".join(r["steps"]) + r["more"] + r["tips"] + "".join(items)
        if re.search(r"[A-Za-z]", text) or re.search(r"适量|少许|若干", text):
            no("Latin letters or an amount left open")
    return bad
