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

import importlib

from .foodtable import FOOD, OILS, SALT

# The parts of the collection, in the order the page lists their cuisines.
NAMES = ["diet_cn", "diet_world", "cn_home", "cn_west", "cn_chuanyu2", "cn_midwest2", "cn_south", "cn_yue2", "cn_east2", "cn_north", "cn_special", "cn_sweet",
         "jp_kr", "jp_kr2", "asia_south", "sea2", "europe", "west_south"]
PARTS = [importlib.import_module(f"{__package__}.recipes_{n}") for n in NAMES]
for _part in PARTS:                     # a part may bring foods the table does not have yet
    for _name, _v in getattr(_part, "FOODS", {}).items():
        FOOD.setdefault(_name, tuple(float(x) for x in _v))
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
CUISINES = list(dict.fromkeys(c for part in PARTS for c in part.CUISINES))


# The world in the order the page shows it. A cuisine's region is looked up here; a part may add its own in REGIONS.
REGIONS = ["中国", "东亚", "东南亚", "南亚", "中亚与西亚", "欧洲", "北美", "拉丁美洲与加勒比", "非洲", "大洋洲"]
_REGION = {"日本": "东亚", "韩国": "东亚", "蒙古与中亚": "中亚与西亚", "泰国": "东南亚", "越南": "东南亚", "缅甸老挝柬埔寨": "东南亚", "马来西亚与新加坡": "东南亚",
           "印度尼西亚与菲律宾": "东南亚", "印度与南亚": "南亚", "意大利": "欧洲", "法国": "欧洲", "西班牙与葡萄牙": "欧洲", "希腊与地中海": "欧洲", "德国与中欧": "欧洲",
           "英国与北欧": "欧洲", "俄罗斯与东欧": "欧洲", "美国与加拿大": "北美", "墨西哥与中美洲": "拉丁美洲与加勒比", "南美": "拉丁美洲与加勒比", "中东": "中亚与西亚",
           "北非与非洲": "非洲"}
for _part in PARTS:
    _REGION.update(getattr(_part, "REGIONS", {}))


def region(cuisine: str) -> str:
    """Which part of the world a cuisine belongs to (the dishes for losing weight are a set, not a place)."""
    if cuisine.startswith("减脂"):
        return ""
    return "中国" if cuisine.startswith("中国") else _REGION.get(cuisine, "其他")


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
        out.append({"id": k, "name": r["name"], "cuisine": r["cuisine"], "region": region(r["cuisine"]), "kind": r["kind"], "set": group(r), "serves": r["serves"], "minutes": r["minutes"],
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
            "steps": r["steps"], "more": r["more"], "tips": r["tips"], "taste": r.get("taste"), "nutrition": nutrition(r), "pairs": pairs(r), "slow": SLOW}


HEATS = ["最小火", "中小火", "中大火", "大火", "中火", "小火", "关火", "离火"]
TOOLS = ["不粘锅", "平底锅", "炒锅", "汤锅", "砂锅", "蒸锅", "电饭锅", "高压锅", "烤箱", "空气炸锅", "微波炉", "料理机", "破壁机", "烤盘", "擀面杖", "深锅", "奶锅"]
_TIME = re.compile(r"(\d+(?:\.\d+)?)\s*(?:(?:到|至|～|-)\s*(\d+(?:\.\d+)?)\s*)?(秒|分半钟|分半|分钟|小时)")
_UNIT = {"秒": 1, "分钟": 60, "小时": 3600}


def plan(r: dict, factor: float = 1.0) -> list[dict]:
    """The steps as a program: for each step what goes in (name and grams, in order), the heat, the oven temperature,
    how long, with what, and the words a person reads. Taken from the step's own words, which is why every step
    states its heat and its time. A machine can execute this list; a person never has to look at it."""
    flags = {it[0]: (it[3] if len(it) > 3 else "") for it in r["items"]}
    base = {it[0]: it[1] for it in r["items"]}
    out = []
    for n, s in enumerate(made(r, factor)["steps"], 1):
        raw = r["steps"][n - 1]
        adds = [{"name": name, "grams": round(scale(float(part) if part else base[name], factor, flags[name]), 1)} for name, part in REF.findall(raw)]
        words = REF.sub("", raw)
        times = []
        for a, b, unit in _TIME.findall(words):
            half = 30 if unit.startswith("分半") else 0
            k = 60 if unit.startswith("分") else _UNIT[unit]
            lo = float(a) * k + half
            times.append([round(lo), round(float(b) * k + half) if b else round(lo)])
        heat = []
        rest = words
        for h in HEATS:                              # longest names first, so that 中小火 is not read as 小火
            if h in rest:
                heat.append((words.index(h), h))
                rest = rest.replace(h, "…" * len(h))
        celsius = [int(x) for x in re.findall(r"(\d{2,3})\s*摄氏度", words)]
        heat = [h for _, h in sorted(heat)]
        carried = False
        if not heat and not celsius and times and out and out[-1]["stage"] == "cook" and out[-1]["heat"][-1:] not in (["关火"], ["离火"], []) \
                and not re.search(r"腌|泡|醒|发酵|静置|放凉|冷藏|浸|晾", words):
            heat, carried = out[-1]["heat"][-1:], True      # the pan is still on the heat the step before left it on
        out.append({"step": n, "say": s, "add": adds, "heat": heat, "carried": carried, "celsius": celsius, "seconds": times,
                    "tools": [t for t in TOOLS if t in words], "stage": "cook" if heat or celsius else "prepare"})
    return out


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
        if not 4 <= len(r["steps"]) <= 12:
            no("number of steps")
        t = r.get("taste")
        if t is not None and not (set(t) == {"is", "fix"} and t["is"].strip() and 3 <= len(t["fix"]) <= 5 and all("：" in x[:10] for x in t["fix"])):
            no("taste")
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
        text = r["name"] + "".join(r["steps"]) + r["more"] + r["tips"] + "".join(items) + (r["taste"]["is"] + "".join(r["taste"]["fix"]) if r.get("taste") else "")
        if re.search(r"[A-Za-z]", text) or re.search(r"适量|少许|若干", text):
            no("Latin letters or an amount left open")
    return bad
