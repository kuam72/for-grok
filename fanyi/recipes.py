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
from . import kitchen_pics

# The parts of the collection, in the order the page lists their cuisines.
NAMES = ["basics", "diet_cn", "diet_veg", "diet_world", "cn_home", "cn_west", "cn_chuanyu2", "cn_midwest2", "cn_south", "cn_yue2", "cn_east2", "cn_north", "cn_north2", "cn_special", "cn_sweet",
         "cat_home", "cat_regional", "cat_south", "cat_inland", "cat_snacks", "cat_jpkr", "cat_sea", "cat_west", "cat_west2", "jp_kr", "jp_kr2", "asia_south", "sea2", "europe", "west_south",
         "eu_south2", "eu_north2", "americas2", "oceania"]
PARTS, BROKEN = [], []
for _n in NAMES:                        # a part that cannot be read is left out, not the whole collection; a test requires none
    try:
        PARTS.append(importlib.import_module(f"{__package__}.recipes_{_n}"))
    except (SyntaxError, ImportError, ValueError):
        BROKEN.append(_n)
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
# What a person who has never cooked learns first, in the order to learn it: rice, noodles, an egg, then a stir-fry and a soup.
FIRST = {key(_r): _i + 1 for _part in PARTS if _part.__name__.endswith(".recipes_basics") for _i, _r in enumerate(_part.RECIPES)}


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
    if cuisine.startswith("减脂") or cuisine == "我的菜谱":
        return ""
    return "中国" if cuisine.startswith("中国") else _REGION.get(cuisine, "其他")


# What the owner of the app does not want in it: whole parts of the world, and single cuisines elsewhere. The files
# keep what was written; it is simply not loaded, neither as dishes written out nor as names in the catalogue.
LEFT_OUT_REGIONS = {"南亚", "非洲"}
LEFT_OUT = {"缅甸老挝柬埔寨", "也门", "阿富汗", "伊拉克", "塔吉克斯坦与土库曼斯坦"}
# Dishes from those places filed under a label that names no place (the diet sets, 减脂·各国): left out by name.
LEFT_OUT_DISHES = {"印度扁豆汤", "坦都里烤鸡", "鹰嘴豆菠菜咖喱（少油版）", "北非蛋"}


def left_out(cuisine: str) -> bool:
    return cuisine in LEFT_OUT or region(cuisine) in LEFT_OUT_REGIONS


for _k in [k for k, r in RECIPES.items() if left_out(r["cuisine"]) or r["name"] in LEFT_OUT_DISHES]:
    del RECIPES[_k]
CUISINES = [c for c in CUISINES if not left_out(c)]
REGIONS = [g for g in REGIONS if g not in LEFT_OUT_REGIONS]


def group(r: dict) -> str:
    return "减脂" if r["cuisine"].startswith("减脂") else "我的" if r["cuisine"] == "我的菜谱" else "日常"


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
    for k, r in list(RECIPES.items()) + list(MINE_RECIPES.items()):
        n = nutrition(r)
        out.append({"id": k, "name": r["name"], "cuisine": r["cuisine"], "region": region(r["cuisine"]), "kind": r["kind"], "set": group(r), "serves": r["serves"], "minutes": r["minutes"],
                    "kcal": n["kcal"], "protein": n["protein"], "main": [it[0] for it in r["items"] if it[2] == "主料"],
                    "has": "".join(it[0] for it in r["items"]) + r.get("asked", "") + r.get("origin", "")})
        if r.get("origin"):
            out[-1]["origin"] = r["origin"]
        if k in FIRST:
            out[-1]["first"] = FIRST[k]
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
    mine = group(r) == "我的"                 # a dish of the cook's own keeps company with the collection
    side = ("减脂" if r.get("diet") else "日常") if mine else group(r)
    if mine and r.get("origin"):
        region = r["origin"].split("·")[0]
    out = []
    for kind in want:
        pool = [(k, x) for k, x in RECIPES.items() if x["kind"] == kind and group(x) == side and x is not r]
        near = [p for p in pool if p[1]["cuisine"] == r["cuisine"]] or [p for p in pool if p[1]["cuisine"].split("·")[0] == region] or pool
        if not near:
            continue
        near.sort(key=lambda p: p[0])
        if side == "减脂" and len(near) > 3:                         # losing weight: the company comes from the lighter half
            light = sorted(near, key=lambda p: (nutrition(p[1])["kcal"], p[0]))[: (len(near) + 1) // 2]
            near = sorted(light, key=lambda p: p[0])
        k, x = near[sum(map(ord, r["name"])) % len(near)]          # the same dish always gets the same company
        out.append({"id": k, "name": x["name"], "kind": kind, "kcal": nutrition(x)["kcal"], "protein": nutrition(x)["protein"]})
    return out


def full(k: str) -> dict | None:
    r = lookup(k)
    if not r:
        return None
    mine = {"mine": True, "origin": r.get("origin", ""), "model": r.get("model", ""), "made": r.get("made", ""), "diet": bool(r.get("diet")), "about": r.get("about", "")} if group(r) == "我的" else {}
    return {**mine, "id": k, "name": r["name"], "cuisine": r["cuisine"], "kind": r["kind"], "set": group(r), "serves": r["serves"], "minutes": r["minutes"],
            "items": [{"name": it[0], "grams": it[1], "role": it[2], "scaling": it[3] if len(it) > 3 else ""} for it in r["items"]],
            "steps": r["steps"], "more": r["more"], "tips": r["tips"], "taste": r.get("taste"), "nutrition": nutrition(r), "pairs": pairs(r), "slow": SLOW,
            "how": [kitchen_pics.for_step(s) for s in r["steps"]]}       # per step: the techniques it uses that have a drawing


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
        for p in plan(r):                           # where a flame is on, the step says for how long (a machine will follow it)
            if p["stage"] == "cook" and set(p["heat"]) - {"关火", "离火"} and not p["seconds"]:
                no(f"step {p['step']} has the heat on but no time")
        text = r["name"] + "".join(r["steps"]) + r["more"] + r["tips"] + "".join(items) + (r["taste"]["is"] + "".join(r["taste"]["fix"]) if r.get("taste") else "")
        if re.search(r"[A-Za-z]", text) or re.search(r"适量|少许|若干", text):
            no("Latin letters or an amount left open")
    return bad


# ------------------------------------------------------------------ a dish the collection does not have
# The cook names any dish; the model they have set up writes it in the same form as the collection (grams, steps that
# refer to the list, heat and time in every cooking step, how it should taste), the same checks are run on it, and it
# is kept in the cook's own data folder. It is the model's writing and nobody has cooked from it: the page says so.
MINE = "我的菜谱"
MINE_RECIPES: dict[str, dict] = {}

_SYSTEM = ("You write recipes for a person who has never cooked, precise enough that a machine could follow them. "
           "You know how each dish is really made where it comes from, and you never leave an amount open.")
_SHAPE = """{"name": "菜的中文名", "origin": "哪国或哪个菜系，如 意大利、中国·川菜、墨西哥",
 "kind": "主菜" | "主食" | "蔬菜" | "汤" | "早餐" | "小食" | "甜点", "serves": 2, "minutes": 30,
 "items": [{"name": "鸡腿肉", "grams": 300, "role": "主料" | "配料" | "调料", "scaling": "" | "缓" | "定", "per100": [181, 16.0, 13.0, 0.0]}],
 "steps": ["把{鸡腿肉}切成 2 厘米见方的块，加{生抽:10}抓匀，腌 10 分钟。", "…"],
 "about": "这道菜是什么、哪里的、什么时候吃，一两句。", "more": "做的人多了或少了，锅、时间、火候要注意什么，一两句。", "tips": "最容易失败的地方和怎么避免，一两句。",
 "taste": {"is": "做好应该是什么味道和口感，一句。", "fix": ["太咸：……", "太淡：……", "太干：……"]}}"""
_RULES = """Rules, all of them checked by a program:
1. Everything in Simplified Chinese. No Latin letters anywhere: write 摄氏度, 厘米, 毫米, 克, never the abbreviations.
2. items: every single thing that goes in, including oil, water (call it 清水) and salt, each with its weight in grams as a
   number. Never 适量, 少许, 若干. Liquids in grams too. Each name once. role: 主料 for what the dish is made of, 配料 for
   aromatics and side ingredients, 调料 for seasonings, oil and water. scaling: "缓" for what does not grow in proportion
   when the dish is made larger (oil in the pan, whole spices, water for braising), "定" for what does not grow at all
   (oil for deep-frying, water for blanching or boiling noodles), "" for everything else. per100: energy in kilocalories,
   protein, fat and carbohydrate in grams, per 100 grams of that item as it is weighed.
3. steps: 5 to 12, in the order they are done, one stage of work per step. A step never contains an amount of its own
   (no number followed by 克, 毫升, 勺, 汤匙, 茶匙). Instead it names each item in braces exactly as in the list: {鸡腿肉} means
   all of it; {盐:1} means 1 gram of the salt when the salt goes in at more than one moment. Every item must be used. An
   item used whole appears in braces once only (after that, write its name without braces). When an item is split, every
   use carries its part and the parts add up to the listed weight. The order in which things go into the pan must be
   the order of the words.
4. Every step where the heat is on says which heat in exactly one of these words: 大火, 中大火, 中火, 中小火, 小火, 最小火
   (and 关火 when the heat goes off), or the oven temperature in 摄氏度; how long, in 秒 or 分钟; and what it looks, smells
   or feels like when the step is done. Sizes of cuts in 厘米 or 毫米.
5. The reader has never cooked: the first time a kitchen word appears (焯水, 勾芡, 煸炒, 收汁, 打发 and the like), say in
   the same sentence what one actually does.
6. taste.fix: 3 to 5 lines; each begins with what is wrong in at most eight characters, then the full-width colon ：,
   then what to do about it now.
7. serves between 1 and 6, minutes (all of it, waiting included) between 5 and 240.
8. Teach it the way a patient person standing next to the reader would: step 1 begins with 先, the middle steps begin
   with 再, 然后, 接着, 等……之后 or 同时, the last step begins with 最后. Name the pot or pan the first time it is used
   (炒锅, 不粘平底锅, 带盖的汤锅, 蒸锅, 电饭锅 …) and say whether the lid is on. For meat, fish, eggs and beans say how to
   tell they are cooked through. No counts or spoonfuls of your own (两勺, 一汤匙): the app shows them next to the grams."""


def mine_path():
    import os
    from pathlib import Path

    from . import config

    return Path(os.environ.get("FANYI_DATA") or config.config_path().parent) / "recipes_mine.json"


def lookup(k: str) -> dict | None:
    return RECIPES.get(k) or MINE_RECIPES.get(k)


def _register(r: dict) -> None:
    for name, v in (r.get("foods") or {}).items():
        FOOD.setdefault(name, tuple(float(x) for x in v))
    r["items"] = [tuple(it) for it in r["items"]]
    MINE_RECIPES[key(r)] = r


def load_mine() -> None:
    """Read the cook's own recipes from their data folder. A file that cannot be read is left alone, and a recipe in
    it that no longer passes the checks is not shown."""
    import json

    MINE_RECIPES.clear()
    try:
        saved = json.loads(mine_path().read_text(encoding="utf-8")).get("recipes", [])
    except (OSError, ValueError, AttributeError):
        return
    for r in saved:
        try:
            _register(r)
            if problems([r]):
                MINE_RECIPES.pop(key(r), None)
        except (KeyError, TypeError, ValueError, IndexError):
            continue


def restore_mine(saved) -> int:
    """Take the cook's own recipes from a backup: those that pass the checks are added to the ones already here
    (a dish of the same name is replaced). Returns how many were taken."""
    taken = 0
    for r in saved if isinstance(saved, list) else []:
        try:
            if not isinstance(r, dict) or r.get("cuisine") != MINE or not isinstance(r.get("foods", {}), dict):
                continue
            was = MINE_RECIPES.get(key(r))
            _register(r)
            if problems([r]):
                MINE_RECIPES.pop(key(r), None)
                if was:
                    MINE_RECIPES[key(was)] = was
                continue
            taken += 1
        except (KeyError, TypeError, ValueError, IndexError, AttributeError):
            continue
    if taken:
        _save_mine()
    return taken


def _save_mine() -> None:
    import json

    path = mine_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps({"recipes": list(MINE_RECIPES.values())}, ensure_ascii=False, indent=1), encoding="utf-8")
    tmp.replace(path)


def remove_mine(k: str) -> bool:
    if MINE_RECIPES.pop(k, None) is None:
        return False
    _save_mine()
    return True


def _shape(got: dict, asked: str) -> dict:
    """The model's reply as a recipe of the collection. What can be put right without guessing is put right here:
    an item named whole a second time loses its braces, and a split item weighs what its parts add up to."""
    def num(x) -> float:
        try:
            return float(x)
        except (TypeError, ValueError):
            return 0.0                              # an amount in words is no amount: the checks will say so

    name = str(got.get("name") or asked).strip()[:30]
    items, foods, seen = [], {}, set()
    for it in got.get("items") or []:
        n = str(it.get("name", "")).strip()
        if not n or n in seen:
            continue
        seen.add(n)
        flag = it.get("scaling") if it.get("scaling") in ("缓", "定") else ""
        items.append([n, num(it.get("grams")), str(it.get("role", "")), flag] if flag else [n, num(it.get("grams")), str(it.get("role", ""))])
        v = it.get("per100")
        if n not in FOOD and isinstance(v, list) and len(v) == 4:
            v = [num(x) for x in v]
            if 0 <= v[0] <= 900 and all(0 <= x <= 100 for x in v[1:]) and sum(v[1:]) <= 101:
                foods[n] = v
    steps = [str(s).replace("℃", " 摄氏度").replace("°C", " 摄氏度") for s in got.get("steps") or []]
    whole: set[str] = set()
    parts: dict[str, list] = {}
    for i, s in enumerate(steps):
        def once(m):
            n, part = m.group(1), m.group(2)
            parts.setdefault(n, []).append(float(part) if part else None)
            if part:
                return m.group(0)
            if n in whole:
                return n
            whole.add(n)
            return m.group(0)

        steps[i] = REF.sub(once, s)
    for it in items:
        ps = parts.get(it[0]) or []
        if ps and all(p is not None for p in ps) and sum(ps) > 0:
            it[1] = round(sum(ps), 1)
    taste = got.get("taste") if isinstance(got.get("taste"), dict) else {}
    r = {"name": name, "cuisine": MINE, "origin": str(got.get("origin", "")).strip()[:20], "kind": str(got.get("kind", "")),
         "serves": int(num(got.get("serves"))), "minutes": int(num(got.get("minutes"))), "items": [tuple(it) for it in items], "steps": steps,
         "about": str(got.get("about", "")).strip()[:300], "more": str(got.get("more", "")), "tips": str(got.get("tips", "")),
         "taste": {"is": str(taste.get("is", "")), "fix": [str(x) for x in taste.get("fix") or []]}, "foods": foods, "asked": asked}
    return r


def _wrong(r: dict) -> tuple[list[str], list[str]]:
    """The problems of one written recipe, in words the model can act on: those that keep it out of the collection,
    and those it is asked to put right but that do not."""
    known = dict(FOOD)
    lacking = [it[0] for it in r["items"] if it[0] not in FOOD and it[0] not in r["foods"]]
    try:
        for n in lacking:
            FOOD[n] = (0.0, 0.0, 0.0, 0.0)
        for n, v in r["foods"].items():
            FOOD.setdefault(n, tuple(v))
        hard = [b.split(": ", 1)[1] for b in problems([r])]
        cooking = [p for p in plan(r) if p["stage"] == "cook"] if not hard else []
    finally:
        for n in list(r["foods"]) + lacking:
            if n not in known:
                FOOD.pop(n, None)
    hard += [f"per100 of {n} is missing or cannot be right (kilocalories, then protein, fat, carbohydrate in grams per 100 grams)" for n in lacking]
    soft = []
    if not hard and r["kind"] not in ("甜点", "小食", "早餐", "蔬菜") and not cooking:
        hard.append("no step names its heat (大火, 中火, 小火 …) or an oven temperature in 摄氏度")
    for p in cooking:
        if not p["seconds"] and not p["carried"] and p["heat"] != ["关火"]:
            soft.append(f"step {p['step']} has the heat on but does not say for how long (秒 or 分钟)")
    soft += _untaught(r["steps"])
    return hard, soft


_ORDER = ("再", "然后", "接着", "等", "同时", "这时", "趁", "之后", "随后", "另")
_SPOONS = re.compile(r"[两二三四五六七八九十几半]\s*(?:平|满|小|大)?(?:勺|汤勺)|[一两二三四五六七八九十几半]\s*(?:平|满|小|大)?(?:汤匙|茶匙)")   # 舀一勺面糊 portions; 两勺 measures


def _untaught(steps: list[str]) -> list[str]:
    """Where the steps do not yet teach a beginner: the order said in words, the pot named, no spoonfuls of their own."""
    out = []
    if not steps[0].startswith("先"):
        out.append("step 1 must begin with 先")
    if not steps[-1].startswith("最后"):
        out.append("the last step must begin with 最后")
    middle = steps[1:-1]
    if middle and sum(x.startswith(_ORDER) for x in middle) < len(middle) * 0.6:
        out.append("the middle steps must say the order in words: begin them with 再, 然后, 接着, 等……之后 or 同时")
    text = "".join(steps)
    if any(h in text for h in HEATS[:6]) and not any(t in text for t in TOOLS + ["锅", "烤箱"]):
        out.append("the heat is on but no pot or pan is named (炒锅, 不粘平底锅, 带盖的汤锅 …)")
    for i, x in enumerate(steps, 1):
        if _SPOONS.search(x):
            out.append(f"step {i} gives a spoonful of its own ({_SPOONS.search(x).group()}): name the item in braces or say 一点")
    return out


def compose(eng, dish: str, wishes: str = "", diet: bool = False, note=None, about: str = "") -> dict:
    """Have the model write `dish` in the form of the collection, check it, and keep it. Returns {"id": …}; a dish the
    collection already has is not written again."""
    from .engine import TranslationError

    dish = " ".join(str(dish).split())[:40]
    if not dish:
        raise TranslationError("请先填菜名。")
    have = [k for k, r in RECIPES.items() if r["name"] == dish and (group(r) == "减脂") == bool(diet)]
    if have:
        return {"id": have[0], "have": True}
    user = (f"Dish: {dish}\n" + (f"What it is, from a catalogue of dishes: {about.strip()[:120]}\n" if about.strip() else "")
            + (f"The cook's wishes: {wishes.strip()[:300]}\n" if wishes.strip() else "")
            + ("Write the version for someone who is losing weight: lean cuts, at most 8 grams of oil a person, no deep-frying, "
               "sugar only where the dish cannot do without it, and a serving that is a meal's worth. Say in `about` what was changed.\n" if diet else
               "Write it the way it is properly made at home where it comes from.\n")
            + "If this is not something to eat or drink, reply {\"name\": \"\"}.\n\n" + _RULES)
    bad, hard, r = [], [], None
    for attempt in range(3):
        ask = user
        if bad:
            if note:
                note(f"第 {attempt} 稿有 {len(bad)} 处没通过检查，正在让模型改…")
            ask += "\n\nYour previous answer did not pass the checks. Write the whole recipe again with these put right:\n" + "\n".join("- " + b for b in bad[:12])
        got = eng.complete_json(_SYSTEM, ask, _SHAPE)
        if not str(got.get("name", "")).strip() and not got.get("items"):
            raise TranslationError(f"“{dish}”看起来不是一道菜或饮品。换个菜名试试。")
        try:
            r = _shape(got, dish)
            hard, soft = _wrong(r)
        except (KeyError, TypeError, ValueError, AttributeError):
            hard, soft = ["the reply did not have the shape asked for"], []
        bad = hard + soft
        if not bad:
            break
    if hard or r is None:
        raise TranslationError(f"模型写了三稿，都有地方没通过检查（最后一稿还有 {len(hard)} 处，比如用量没写成克、步骤没说火候或时间）。"
                               "可以再点一次；如果总是这样，请在“设置”里给“大脑”换一个更强的模型。")
    import datetime

    r["diet"] = bool(diet)
    r["model"] = str(getattr(eng, "model", ""))
    r["made"] = datetime.date.today().isoformat()
    MINE_RECIPES.pop(key(r), None)
    _register(r)
    _save_mine()
    return {"id": key(r)}


load_mine()
