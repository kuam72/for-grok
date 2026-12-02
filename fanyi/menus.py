"""A week of ordinary Chinese home meals sized to a daily energy and protein target. No model is involved.

Each day is written as dishes with a base amount of every food. Eggs, milk, vegetables, fruit and oil stay
as written; the meat, fish and tofu are scaled until the day reaches the protein target, then the staple
foods are scaled until it reaches the energy target.

Energy and protein per 100 g are rounded figures for the edible part, in line with the China Food
Composition Tables; real foods vary by ten percent or more, so every number shown is approximate.
"""

from __future__ import annotations

# food: (kcal per 100 g, protein g per 100 g, how to picture an amount: (grams of one, what one is called))
FOODS = {
    "米饭（熟）": (116, 2.6, (150, "小碗")), "杂粮饭（熟）": (120, 3.2, (150, "小碗")), "馒头": (223, 7.0, (100, "个")),
    "全麦面包": (250, 9.0, (35, "片")), "燕麦片（干）": (370, 13.0, (20, "大勺（满满的）")), "玉米（玉米粒）": (112, 4.0, (150, "根玉米的粒")),
    "红薯": (90, 1.5, (200, "个中等大小的")), "土豆": (80, 2.2, (150, "个中等大小的")), "面条（煮熟）": (120, 3.0, (200, "碗")),
    "小米粥": (46, 1.4, (300, "碗")),
    "鸡蛋": (144, 13.3, (50, "个")), "低脂牛奶": (43, 3.4, (250, "杯")), "无糖豆浆": (31, 3.0, (300, "大杯")), "无糖酸奶": (70, 3.0, (150, "小杯")),
    "鸡胸肉（生重）": (120, 23.0, (100, "块手掌心大小、一指厚的")), "瘦牛肉（生重）": (110, 21.0, (100, "块手掌心大小、一指厚的")),
    "瘦猪肉（生重）": (143, 20.3, (100, "块手掌心大小、一指厚的")), "鱼肉（净肉）": (108, 18.0, (120, "块手掌大小的")),
    "虾仁": (90, 18.0, (8, "只中等大小的虾")), "北豆腐": (116, 9.2, (400, "盒")), "豆腐干": (140, 16.2, (50, "块（巴掌心大小）")),
    "豆腐皮（千张）": (262, 24.5, (60, "张（两个巴掌大）")), "腐竹（干）": (460, 44.0, (25, "根")), "毛豆（去壳）": (131, 13.0, (100, "小碗")),
    "鹰嘴豆（干）": (364, 20.0, (40, "小把")), "扁豆（干）": (350, 25.0, (40, "小把")),
    "绿叶蔬菜": (25, 2.0, (200, "碗（煮熟后）")), "西兰花": (33, 3.5, (200, "碗（煮熟后）")), "番茄": (15, 0.9, (150, "个")), "黄瓜": (16, 0.8, (150, "根")),
    "菌菇": (25, 2.5, (100, "把")), "胡萝卜": (39, 1.0, (100, "根")), "青椒": (22, 1.0, (100, "个")), "芹菜": (17, 0.8, (100, "把")),
    "大白菜": (18, 1.5, (200, "碗（煮熟后）")),
    "苹果": (53, 0.3, (200, "个")), "香蕉": (93, 1.4, (120, "根")), "橙子": (48, 0.8, (200, "个")),
    "坚果": (600, 18.0, (15, "小把")), "烹调油": (899, 0.0, (10, "瓷勺")),
}
STAPLE, PROTEIN, FIXED = "主食", "蛋白", "固定"


def _d(dish, *items):
    return {"dish": dish, "items": list(items)}


S, P, F = STAPLE, PROTEIN, FIXED
# Seven days; each day: breakfast, lunch, dinner, snack. An item is (food, base grams, role).
WEEK = [
    {"早餐": _d("牛奶燕麦粥、水煮蛋", ("燕麦片（干）", 40, S), ("低脂牛奶", 250, F), ("鸡蛋", 50, F)),
     "午餐": _d("西兰花炒鸡胸肉、米饭", ("米饭（熟）", 150, S), ("鸡胸肉（生重）", 110, P), ("西兰花", 200, F), ("烹调油", 8, F)),
     "晚餐": _d("清蒸鱼、蒜蓉青菜、蒸红薯", ("红薯", 150, S), ("鱼肉（净肉）", 140, P), ("绿叶蔬菜", 250, F), ("烹调油", 7, F)),
     "加餐": _d("苹果、无糖酸奶", ("苹果", 200, F), ("无糖酸奶", 150, F))},
    {"早餐": _d("全麦面包、煎蛋、牛奶、番茄", ("全麦面包", 70, S), ("鸡蛋", 100, F), ("低脂牛奶", 250, F), ("番茄", 150, F), ("烹调油", 3, F)),
     "午餐": _d("番茄炖牛肉、青菜、杂粮饭", ("杂粮饭（熟）", 150, S), ("瘦牛肉（生重）", 110, P), ("番茄", 150, F), ("绿叶蔬菜", 200, F), ("烹调油", 8, F)),
     "晚餐": _d("黄瓜炒虾仁、煮玉米", ("玉米（玉米粒）", 150, S), ("虾仁", 140, P), ("黄瓜", 200, F), ("烹调油", 7, F)),
     "加餐": _d("橙子", ("橙子", 200, F))},
    {"早餐": _d("馒头、豆浆、水煮蛋、拍黄瓜", ("馒头", 60, S), ("无糖豆浆", 300, F), ("鸡蛋", 50, F), ("黄瓜", 100, F)),
     "午餐": _d("青菜鸡丝汤面", ("面条（煮熟）", 200, S), ("鸡胸肉（生重）", 110, P), ("绿叶蔬菜", 200, F), ("烹调油", 7, F)),
     "晚餐": _d("豆腐炖鱼、清炒西兰花、米饭", ("米饭（熟）", 100, S), ("鱼肉（净肉）", 110, P), ("北豆腐", 100, F), ("西兰花", 200, F), ("烹调油", 8, F)),
     "加餐": _d("橙子、无糖酸奶", ("橙子", 200, F), ("无糖酸奶", 150, F))},
    {"早餐": _d("小米粥、鸡蛋、全麦面包", ("小米粥", 300, F), ("全麦面包", 35, S), ("鸡蛋", 100, F)),
     "午餐": _d("胡萝卜炒肉片、青菜、米饭", ("米饭（熟）", 150, S), ("瘦猪肉（生重）", 100, P), ("胡萝卜", 100, F), ("绿叶蔬菜", 200, F), ("烹调油", 8, F)),
     "晚餐": _d("白灼虾、凉拌豆腐、蒸土豆", ("土豆", 200, S), ("虾仁", 120, P), ("北豆腐", 100, F), ("黄瓜", 150, F), ("烹调油", 5, F)),
     "加餐": _d("苹果、一小把坚果", ("苹果", 200, F), ("坚果", 15, F))},
    {"早餐": _d("牛奶燕麦粥、水煮蛋、香蕉", ("燕麦片（干）", 40, S), ("低脂牛奶", 250, F), ("鸡蛋", 50, F), ("香蕉", 100, F)),
     "午餐": _d("香菇蒸鸡胸、清炒青菜、杂粮饭", ("杂粮饭（熟）", 150, S), ("鸡胸肉（生重）", 120, P), ("菌菇", 100, F), ("绿叶蔬菜", 200, F), ("烹调油", 8, F)),
     "晚餐": _d("番茄牛肉汤、蒸红薯", ("红薯", 150, S), ("瘦牛肉（生重）", 110, P), ("番茄", 200, F), ("绿叶蔬菜", 150, F), ("烹调油", 6, F)),
     "加餐": _d("苹果、无糖酸奶", ("苹果", 150, F), ("无糖酸奶", 150, F))},
    {"早餐": _d("全麦面包、蔬菜炒蛋、豆浆", ("全麦面包", 70, S), ("鸡蛋", 100, F), ("绿叶蔬菜", 100, F), ("无糖豆浆", 300, F), ("烹调油", 4, F)),
     "午餐": _d("清蒸鱼、蒜蓉西兰花、米饭", ("米饭（熟）", 150, S), ("鱼肉（净肉）", 150, P), ("西兰花", 200, F), ("烹调油", 8, F)),
     "晚餐": _d("菌菇豆腐鸡肉汤、煮玉米", ("玉米（玉米粒）", 150, S), ("鸡胸肉（生重）", 80, P), ("北豆腐", 150, F), ("菌菇", 100, F), ("绿叶蔬菜", 100, F), ("烹调油", 5, F)),
     "加餐": _d("橙子、一小把坚果", ("橙子", 200, F), ("坚果", 15, F))},
    {"早餐": _d("馒头、牛奶、水煮蛋、番茄", ("馒头", 60, S), ("低脂牛奶", 250, F), ("鸡蛋", 50, F), ("番茄", 150, F)),
     "午餐": _d("黄瓜炒牛肉、青菜、米饭", ("米饭（熟）", 150, S), ("瘦牛肉（生重）", 120, P), ("黄瓜", 150, F), ("绿叶蔬菜", 200, F), ("烹调油", 8, F)),
     "晚餐": _d("虾仁蔬菜汤面", ("面条（煮熟）", 150, S), ("虾仁", 130, P), ("绿叶蔬菜", 200, F), ("菌菇", 50, F), ("烹调油", 6, F)),
     "加餐": _d("苹果、无糖酸奶", ("苹果", 200, F), ("无糖酸奶", 150, F))},
]
# The same week for someone who eats no meat or fish: dishes of their own, not meat dishes with the meat taken out.
# The protein comes from tofu, dried tofu, tofu sheets, dried bean curd sticks, green soybeans, chickpeas and lentils,
# two of them in most meals so that no single one has to be eaten by the pound; eggs and milk are at breakfast and
# in the snack only, where the ordinary replacements (soy milk, tofu) take their place for those who eat neither.
WEEK_VEG = [
    {"早餐": _d("牛奶燕麦粥、水煮蛋", ("燕麦片（干）", 40, S), ("低脂牛奶", 250, F), ("鸡蛋", 100, F)),
     "午餐": _d("青椒炒豆腐干、米饭", ("米饭（熟）", 150, S), ("豆腐干", 130, P), ("青椒", 100, F), ("烹调油", 6, F)),
     "晚餐": _d("香菇烧豆腐、凉拌千张、蒸红薯", ("红薯", 150, S), ("北豆腐", 180, P), ("豆腐皮（千张）", 50, P), ("菌菇", 60, F), ("黄瓜", 80, F), ("烹调油", 8, F)),
     "加餐": _d("苹果、无糖酸奶", ("苹果", 200, F), ("无糖酸奶", 150, F))},
    {"早餐": _d("全麦面包、煎蛋、牛奶、番茄", ("全麦面包", 70, S), ("鸡蛋", 100, F), ("低脂牛奶", 250, F), ("番茄", 150, F), ("烹调油", 3, F)),
     "午餐": _d("腐竹烧木耳、清炒青菜、杂粮饭", ("杂粮饭（熟）", 150, S), ("腐竹（干）", 45, P), ("胡萝卜", 40, F), ("黄瓜", 80, F), ("绿叶蔬菜", 200, F), ("烹调油", 9, F)),
     "晚餐": _d("毛豆烧豆腐、拍黄瓜、煮玉米", ("玉米（玉米粒）", 150, S), ("毛豆（去壳）", 80, P), ("北豆腐", 180, P), ("黄瓜", 150, F), ("烹调油", 7, F)),
     "加餐": _d("橙子、豆浆", ("橙子", 200, F), ("无糖豆浆", 300, F))},
    {"早餐": _d("馒头、豆浆、水煮蛋、拍黄瓜", ("馒头", 60, S), ("无糖豆浆", 300, F), ("鸡蛋", 100, F), ("黄瓜", 100, F)),
     "午餐": _d("豆腐蔬菜汤面、凉拌千张", ("面条（煮熟）", 200, S), ("北豆腐", 180, P), ("豆腐皮（千张）", 50, P), ("绿叶蔬菜", 200, F), ("菌菇", 50, F), ("烹调油", 6, F)),
     "晚餐": _d("芹菜炒千张、清炒西兰花、米饭", ("米饭（熟）", 100, S), ("豆腐皮（千张）", 80, P), ("芹菜", 120, F), ("西兰花", 200, F), ("烹调油", 9, F)),
     "加餐": _d("香蕉、无糖酸奶", ("香蕉", 120, F), ("无糖酸奶", 150, F))},
    {"早餐": _d("小米粥、鸡蛋、全麦面包", ("小米粥", 300, F), ("全麦面包", 35, S), ("鸡蛋", 100, F)),
     "午餐": _d("素麻婆豆腐、凉拌千张、清炒青菜、米饭", ("米饭（熟）", 150, S), ("北豆腐", 200, P), ("豆腐皮（千张）", 40, P), ("黄瓜", 60, F), ("绿叶蔬菜", 150, F), ("烹调油", 7, F)),
     "晚餐": _d("鹰嘴豆番茄炖菜、豆腐干炒西兰花、蒸土豆", ("土豆", 120, S), ("鹰嘴豆（干）", 45, P), ("豆腐干", 80, P), ("番茄", 150, F), ("西兰花", 150, F), ("烹调油", 6, F)),
     "加餐": _d("苹果、豆浆", ("苹果", 200, F), ("无糖豆浆", 300, F))},
    {"早餐": _d("牛奶燕麦粥、水煮蛋、香蕉", ("燕麦片（干）", 40, S), ("低脂牛奶", 250, F), ("鸡蛋", 100, F), ("香蕉", 100, F)),
     "午餐": _d("豆腐干炒西兰花、杂粮饭", ("杂粮饭（熟）", 150, S), ("豆腐干", 130, P), ("西兰花", 200, F), ("烹调油", 6, F)),
     "晚餐": _d("番茄炖豆腐、凉拌千张、蒸红薯", ("红薯", 150, S), ("北豆腐", 180, P), ("豆腐皮（千张）", 50, P), ("番茄", 150, F), ("黄瓜", 80, F), ("烹调油", 8, F)),
     "加餐": _d("苹果、无糖酸奶", ("苹果", 150, F), ("无糖酸奶", 150, F))},
    {"早餐": _d("全麦面包、蔬菜炒蛋、豆浆", ("全麦面包", 70, S), ("鸡蛋", 100, F), ("绿叶蔬菜", 100, F), ("无糖豆浆", 300, F), ("烹调油", 4, F)),
     "午餐": _d("白菜炖豆腐、青椒炒豆腐干、米饭", ("米饭（熟）", 150, S), ("北豆腐", 180, P), ("豆腐干", 70, P), ("大白菜", 150, F), ("青椒", 60, F), ("烹调油", 8, F)),
     "晚餐": _d("菌菇豆腐汤、凉拌千张、煮玉米", ("玉米（玉米粒）", 150, S), ("北豆腐", 150, P), ("豆腐皮（千张）", 60, P), ("菌菇", 100, F), ("黄瓜", 80, F), ("烹调油", 5, F)),
     "加餐": _d("橙子、一小把坚果", ("橙子", 200, F), ("坚果", 15, F))},
    {"早餐": _d("馒头、牛奶、水煮蛋、番茄", ("馒头", 60, S), ("低脂牛奶", 250, F), ("鸡蛋", 100, F), ("番茄", 150, F)),
     "午餐": _d("印度扁豆汤、豆腐干炒西兰花、米饭", ("米饭（熟）", 120, S), ("扁豆（干）", 45, P), ("豆腐干", 70, P), ("西兰花", 200, F), ("番茄", 80, F), ("烹调油", 6, F)),
     "晚餐": _d("香菇烧豆腐、芹菜炒千张、蒸土豆", ("土豆", 150, S), ("北豆腐", 180, P), ("豆腐皮（千张）", 50, P), ("菌菇", 60, F), ("芹菜", 80, F), ("烹调油", 9, F)),
     "加餐": _d("苹果、无糖酸奶", ("苹果", 200, F), ("无糖酸奶", 150, F))},
]

# Building muscle needs more food: a second snack every day.
SECOND_SNACK = [_d("香蕉、牛奶、坚果", ("香蕉", 120, F), ("低脂牛奶", 250, F), ("坚果", 20, F)), _d("全麦面包夹鸡蛋、牛奶", ("全麦面包", 70, S), ("鸡蛋", 50, F), ("低脂牛奶", 250, F)),
                _d("酸奶燕麦杯、坚果", ("无糖酸奶", 200, F), ("燕麦片（干）", 30, S), ("坚果", 15, F))]

# What a person may leave out, and the foods each choice covers.
AVOID = {"奶制品": ["低脂牛奶", "无糖酸奶"], "鸡蛋": ["鸡蛋"], "鱼和虾": ["鱼肉（净肉）", "虾仁"], "牛肉": ["瘦牛肉（生重）"], "猪肉": ["瘦猪肉（生重）"],
         "鸡肉": ["鸡胸肉（生重）"], "坚果": ["坚果"], "所有肉类（吃素）": ["鱼肉（净肉）", "虾仁", "瘦牛肉（生重）", "瘦猪肉（生重）", "鸡胸肉（生重）"]}
# What takes the place of a food that is left out: the first of these the person does eat.
INSTEAD = {"低脂牛奶": ["无糖豆浆"], "无糖酸奶": ["无糖豆浆", "苹果"], "鸡蛋": ["豆腐干", "北豆腐", "鸡胸肉（生重）"], "坚果": [],
           "鱼肉（净肉）": ["鸡胸肉（生重）", "瘦牛肉（生重）", "瘦猪肉（生重）", "豆腐干", "北豆腐"], "虾仁": ["鸡胸肉（生重）", "瘦牛肉（生重）", "瘦猪肉（生重）", "豆腐干", "北豆腐"],
           "瘦牛肉（生重）": ["鸡胸肉（生重）", "瘦猪肉（生重）", "鱼肉（净肉）", "豆腐干", "北豆腐"], "瘦猪肉（生重）": ["鸡胸肉（生重）", "瘦牛肉（生重）", "鱼肉（净肉）", "豆腐干", "北豆腐"],
           "鸡胸肉（生重）": ["瘦牛肉（生重）", "瘦猪肉（生重）", "鱼肉（净肉）", "豆腐干", "北豆腐"]}


def swap(food: str, grams: float, out: set) -> tuple[str, float] | None:
    """The food to use in place of one that is left out, in the amount that brings the same protein
    (the same energy for foods that are not eaten for their protein). None: simply leave it out."""
    for other in INSTEAD.get(food, []):
        if other not in out:
            by = 1 if FOODS[food][1] >= 3 and FOODS[other][1] >= 3 else 0      # 1: by protein, 0: by energy
            return other, grams * FOODS[food][by] / FOODS[other][by]
    return None


MORE = [("加餐", "坚果", 15), ("午餐", "烹调油", 5), ("晚餐", "烹调油", 5), ("加餐二", "坚果", 15), ("早餐", "坚果", 10), ("加餐", "香蕉", 120),
        ("晚餐", "低脂牛奶", 250), ("加餐二", "香蕉", 120), ("午餐", "烹调油", 5), ("早餐", "低脂牛奶", 250), ("加餐", "无糖酸奶", 150)]

SWAPS = [
    "蛋白质食物可以互换，下面每一份的蛋白质大致相同（约 23 克）：鸡胸肉 100 克、瘦牛肉 110 克、瘦猪肉 115 克、鱼肉 130 克、虾仁 130 克、北豆腐 250 克、鸡蛋 3 个半。其中豆腐、鸡蛋、猪肉的热量更高一些，换了之后主食或油略减",
    "主食可以互换，下面每一份的热量大致相同（约 175 千卡）：米饭 150 克、杂粮饭 145 克、馒头 80 克、全麦面包 70 克（两片）、煮熟的面条 145 克、红薯 195 克、土豆 220 克、玉米粒 155 克",
    "蔬菜之间随意互换，只多不少；水果之间互换，每天 200 到 350 克",
    "肉、鱼、虾写的是生的净重，米饭、面条写的是煮熟后的重量。没有秤的时候看括号里的参照",
    "做法以蒸、煮、炖、快炒、凉拌为主，不油炸、不勾厚芡；醋、葱姜蒜、辣椒随意；酱油也算盐，少放，盐每天合计不超过 5 克",
]


def picture(food: str, grams: float) -> str:
    """An amount in words for someone without kitchen scales: "约 1.5 小碗", "约半盒", "3 片"."""
    base, unit = FOODS[food][2]
    n = grams / base
    if food in ("鸡蛋", "全麦面包", "燕麦片（干）", "虾仁"):      # things that are counted whole
        return f"{'约 ' if food not in ('鸡蛋', '全麦面包') else ''}{max(1, round(n))} {unit}"
    k = round(n * 2) / 2
    if k < 0.5:
        return f"约四分之一{unit}" if n >= 0.18 else "少量"
    return f"约{'半' if k == 0.5 else ' %g ' % k}{unit}"


def _round(food: str, grams: float) -> int:
    if food == "鸡蛋":
        return int(round(grams / 50) * 50)
    step = 1 if food in ("烹调油", "坚果") else 5 if grams < 60 else 10
    return int(round(grams / step) * step)


def week(kcal: float, protein: float, mode: str = "减重", avoid: list | None = None) -> dict:
    """Seven days of meals near `kcal` and `protein` a day, with a shopping list for the week.
    `avoid` names what the person does not eat (keys of AVOID); those foods are replaced or left out."""
    gone = {food for name in (avoid or []) for food in AVOID.get(name, [])}
    days, buy = [], {}
    meatless = "所有肉类（吃素）" in (avoid or [])
    for n, base in enumerate(WEEK_VEG if meatless else WEEK):
        meals = {k: v for k, v in base.items()}
        if mode == "增重":
            meals["加餐二"] = SECOND_SNACK[n % len(SECOND_SNACK)]
        if gone:                                  # replace what is not eaten, and say so next to the dish
            for meal, d in list(meals.items()):
                items, notes = [], []
                for food, grams, role in d["items"]:
                    if food not in gone:
                        items.append((food, grams, role))
                        continue
                    got = swap(food, grams, gone)
                    short = lambda f: f.split("（")[0].replace("低脂", "").replace("无糖", "")      # noqa: E731
                    if got is None:
                        notes.append("不放" + short(food))
                    else:
                        items.append((got[0], got[1], role))
                        notes.append(short(food) + "换成" + short(got[0]))
                meals[meal] = {"dish": d["dish"] + ("（" + "，".join(dict.fromkeys(notes)) + "）" if notes else ""), "items": items}
        items = [(meal, food, grams, role) for meal, d in meals.items() for food, grams, role in d["items"]]

        def total(scale_p: float, scale_s: float) -> tuple[float, float]:
            e = pr = 0.0
            for _, food, grams, role in items:
                g = grams * (scale_p if role == PROTEIN else scale_s if role == STAPLE else 1)
                e += FOODS[food][0] * g / 100
                pr += FOODS[food][1] * g / 100
            return e, pr

        def fit() -> tuple[float, float]:
            # protein first (the staples carry a little protein too, hence the rounds), then energy
            sp = ss = 1.0
            for _ in range(4):
                e, pr = total(sp, ss)
                p_var = sum(FOODS[f][1] * g / 100 for _, f, g, r in items if r == PROTEIN)
                sp = max(0.8 if mode == "增重" else 0.5, min(3.0, sp + (protein - pr) / max(p_var, 1e-6)))
                e, pr = total(sp, ss)
                e_var = sum(FOODS[f][0] * g / 100 for _, f, g, r in items if r == STAPLE)
                ss = max(0.3, min(3.2, ss + (kcal - e) / max(e_var, 1e-6)))
            return sp, ss

        sp, ss = fit()
        # A lot of energy is not eaten as mountains of rice: add nuts, oil, milk and fruit before the staples double.
        for meal, food, grams in MORE:
            if ss <= 1.7:
                break
            if food in gone:
                got = swap(food, grams, gone)
                if got is None:
                    continue
                food, grams = got
            if meal in meals:
                items.append((meal, food, grams, FIXED))
                short = food.split("（")[0].replace("低脂", "").replace("无糖", "")
                dish = meals[meal]["dish"] if short in meals[meal]["dish"] or food == "烹调油" else meals[meal]["dish"] + "，加" + short
                meals[meal] = {"dish": dish, "items": meals[meal]["items"] + [(food, grams, FIXED)]}
                sp, ss = fit()
        out, day_e, day_p = [], 0.0, 0.0
        for meal, d in meals.items():
            rows, me, mp = [], 0.0, 0.0
            for food, grams, role in d["items"]:
                g = _round(food, grams * (sp if role == PROTEIN else ss if role == STAPLE else 1))
                if g <= 0:
                    continue
                me += FOODS[food][0] * g / 100
                mp += FOODS[food][1] * g / 100
                buy[food] = buy.get(food, 0) + g
                same = next((r for r in rows if r["food"] == food), None)
                if same:
                    same["grams"] += g
                    same["about"] = picture(food, same["grams"])
                else:
                    rows.append({"food": food, "grams": g, "about": picture(food, g)})
            day_e += me
            day_p += mp
            out.append({"meal": meal.replace("加餐二", "加餐（下午或训练后）"), "dish": d["dish"], "items": rows, "kcal": int(round(me / 10) * 10), "protein_g": round(mp)})
        days.append({"day": "一二三四五六日"[n], "meals": out, "kcal": int(round(day_e / 10) * 10), "protein_g": round(day_p)})
    order = list(FOODS)
    shopping = [{"food": f, "grams": int(round(g / 50) * 50) or 50, "about": "约 %d 个" % round(g / 50) if f == "鸡蛋" else ""}
                for f, g in sorted(buy.items(), key=lambda kv: order.index(kv[0])) if f != "小米粥"]
    if "小米粥" in buy:
        shopping.append({"food": "小米（煮粥用）", "grams": int(round(buy["小米粥"] / 8 / 10) * 10) or 40, "about": ""})
    return {"days": days, "shopping": shopping, "swaps": SWAPS, "avoid": [a for a in (avoid or []) if a in AVOID],
            "note": "食物的热量和蛋白质因品种和做法不同会有一成左右的出入，这里的数字都是约数；按一周的平均来看就行，不必每一餐都精确。"
                    + ("　吃素时蛋白质主要靠豆腐、豆腐干、千张、腐竹和各种豆子，所以几乎每餐都有两样豆制品，量按你的蛋白质目标算好了。"
                       "肉、蛋、奶都不吃的话，食物里几乎没有维生素 B12，长期这样吃需要强化食品或补充剂，具体请问医生或营养师。" if meatless else "")}
