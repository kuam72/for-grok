"""Weight-loss planning from standard formulas. No model is involved.

Sources of the numbers used here:
- Resting energy: the Mifflin-St Jeor equation.
- Activity multipliers: the usual 1.2 / 1.375 / 1.55 / 1.725 scale.
- 7700 kcal per kilogram of body fat.
- Weight classes: the Chinese adult standard (24 overweight, 28 obese).
- Activity targets: WHO 2020 guidelines (150 to 300 minutes of moderate
  aerobic activity a week, strength training on two days).
- Food amounts: the Chinese Dietary Guidelines (2022).
- Exercise intensities: MET values from the Compendium of Physical Activities.

This is general guidance for healthy adults, not medical advice.
"""

from __future__ import annotations

ACTIVITY = {"久坐（基本不运动）": 1.2, "轻度（每周运动 1 到 3 天）": 1.375, "中度（每周运动 3 到 5 天）": 1.55, "高度（每周运动 6 到 7 天）": 1.725}
KCAL_PER_KG = 7700
FLOOR = {"男": 1500, "女": 1200}  # do not plan below this without medical supervision

LIMITS = ["膝盖", "脚踝或足部", "髋部", "腰背", "肩或手臂", "心肺或血压问题", "体重较大不便跑跳"]

# name, MET, kind, body parts it loads (so it is left out when that part is a problem), note
EXERCISES = [
    ("快走", 4.3, "有氧", {"脚踝或足部", "髋部"}, "每分钟 100 步以上，微微出汗、还能说话"),
    ("慢跑", 7.0, "有氧", {"膝盖", "脚踝或足部", "髋部", "腰背", "心肺或血压问题", "体重较大不便跑跳"}, "体重较大或关节不好时先不要跑"),
    ("游泳", 6.0, "有氧", {"肩或手臂"}, "水的浮力托住体重，对下肢关节和腰最友好"),
    ("水中行走", 4.5, "有氧", set(), "站在齐胸深的水里走，关节几乎不受力"),
    ("骑固定自行车", 6.8, "有氧", {"髋部"}, "坐着运动，膝盖受力小；阻力从低开始，座椅调高一些"),
    ("椭圆机", 5.0, "有氧", {"脚踝或足部"}, "脚不离踏板，没有落地冲击"),
    ("划船机", 7.0, "有氧", {"腰背", "膝盖", "肩或手臂", "心肺或血压问题"}, "全身参与，但对腰和动作要求高"),
    ("手摇车（上肢功率车）", 4.0, "有氧", {"肩或手臂"}, "只用上肢，下肢完全不方便时的主要有氧方式"),
    ("坐姿健身操", 3.0, "有氧", set(), "坐在椅子上做，适合起步阶段和下肢不便"),
    ("太极拳或瑜伽", 3.0, "有氧", set(), "强度低，改善柔韧和平衡，可作为恢复日的活动"),
    ("跳绳", 11.0, "有氧", {"膝盖", "脚踝或足部", "髋部", "腰背", "心肺或血压问题", "体重较大不便跑跳"}, "冲击大，体重降下来之后再考虑"),
    ("上肢力量训练（坐姿推举、弹力带划船）", 3.5, "力量", {"肩或手臂"}, "每个动作 2 到 3 组，每组 8 到 12 次"),
    ("下肢力量训练（坐站起立、臀桥、靠墙静蹲）", 3.5, "力量", {"膝盖", "髋部"}, "动作慢，膝盖不超过无痛范围"),
    ("核心训练（平板支撑、死虫式）", 3.0, "力量", {"腰背"}, "腰不舒服时只做不引起疼痛的动作"),
    ("坐姿或仰卧的下肢训练（直腿抬高、踝泵）", 2.5, "力量", set(), "关节不负重，膝或踝不便时保持腿部肌肉"),
]


def bmi_class(bmi: float) -> str:
    if bmi < 18.5:
        return "偏瘦"
    if bmi < 24:
        return "正常"
    if bmi < 28:
        return "超重"
    return "肥胖"


LEVELS = ["自动判断", "刚开始练", "练过一段时间"]


def plan(sex: str, age: float, height_cm: float, weight_kg: float, target_kg: float,
         activity: str = "久坐（基本不运动）", limits: list | None = None,
         focus: list | None = None, place: str = "", level: str = "", avoid: list | None = None) -> dict:
    """A plan computed from the person's numbers and limitations: energy, a week of meals, a week of training."""
    from . import menus, training

    out = _plan(sex, age, height_cm, weight_kg, target_kg, activity, limits, training.PLACES.index(place) if place in training.PLACES else 0)

    limits = [x for x in (limits or []) if x in LIMITS]
    bmi = out["now"]["bmi"]
    # Someone who already moves a lot and has no reason for caution starts from the fuller programme.
    base = 1 if level == LEVELS[2] else 0 if level == LEVELS[1] else int(
        activity.startswith(("中度", "高度")) and bmi < 30 and age < 60 and "心肺或血压问题" not in limits)
    where = training.PLACES.index(place) if place in training.PLACES else 0
    pairs = [(c["name"], c["note"]) for c in out["exercise"]["cardio"]]
    out["programme"] = training.programme(out["mode"], base, where, focus or [], limits, pairs, out["exercise"]["minutes_per_week"], age)
    out["menu"] = menus.week(out["energy"]["intake"], out["food"]["protein_g"], out["mode"], avoid)
    out["today"] = __import__("datetime").date.today().weekday()        # 0 is Monday
    return out


# What an activity needs that not everybody has at hand: a pool, a machine, a rope.
NEEDS = {"游泳": "pool", "水中行走": "pool", "骑固定自行车": "machine", "椭圆机": "machine", "划船机": "machine", "手摇车（上肢功率车）": "machine", "跳绳": "kit"}


def within_reach(exercises: list, where: int) -> list:
    """The activities that can be done where the person trains: 0 at home with nothing, 1 at home with some kit,
    2 in a gym. At home the machines go; the pool is kept only when little else is left, and then says so."""
    if where >= 2:
        return exercises
    keep = [e for e in exercises if NEEDS.get(e[0]) is None or (NEEDS[e[0]] == "kit" and where >= 1)]
    if len([e for e in keep if e[2] == "有氧"]) < 2:      # joints that rule out walking and running: the water is the usual answer
        keep += [(e[0], e[1], e[2], e[3], e[4] + "（需要去泳池）") for e in exercises if NEEDS.get(e[0]) == "pool"]
    return keep


def _plan(sex: str, age: float, height_cm: float, weight_kg: float, target_kg: float,
          activity: str = "久坐（基本不运动）", limits: list | None = None, where: int = 2) -> dict:
    limits = [x for x in (limits or []) if x in LIMITS]
    if sex not in FLOOR:
        raise ValueError("请选择性别。")
    if not 14 <= age <= 100:
        raise ValueError("请填写年龄。" if not age else "这里的算法只适用于 14 到 100 岁。儿童和少年还在长身体，体重管理请听儿科医生的。" if age < 14 else "请检查年龄是否填写正确。")
    if not 120 <= height_cm <= 230:
        raise ValueError("身高请按厘米填写，范围 120 到 230，例如 170。")
    if not (30 <= weight_kg <= 300 and 30 <= target_kg <= 300):
        raise ValueError("体重请填 30 到 300 公斤（60 到 600 斤）之间的数，并确认单位选对了。")
    h = height_cm / 100
    bmi, target_bmi = weight_kg / h ** 2, target_kg / h ** 2
    healthy_low, healthy_high = 18.5 * h ** 2, 23.9 * h ** 2
    bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age + (5 if sex == "男" else -161)
    tdee = bmr * ACTIVITY.get(activity, 1.2)
    warnings = []
    if target_bmi < 18.5:
        warnings.append(f"目标体重对应的 BMI 只有 {target_bmi:.1f}，低于健康下限 18.5。你的身高对应的健康体重下限约为 {healthy_low:.1f} 公斤（{healthy_low * 2:.0f} 斤），本方案只计划到这个下限，不会再往下减。")
        target_kg = healthy_low
        target_bmi = 18.5
    to_lose = weight_kg - target_kg
    if to_lose < 0:
        return _gain(sex, age, height_cm, weight_kg, target_kg, activity, limits, bmi, target_bmi, bmr, tdee, healthy_low, healthy_high, warnings, where)
    if to_lose > 0 and bmi < 24:
        warnings.append("你现在的体重已经在健康范围内。如果只是想让体形更好，增加力量训练、保持体重往往比继续减重更有效。")
    if to_lose <= 0:
        warnings.append("目标体重与现在相同，下面给出的是保持体重的方案。")

    # Diet deficit: a quarter of expenditure, between 300 and 750 kcal, never below the floor.
    deficit = 0.0 if to_lose <= 0 else max(300.0, min(750.0, 0.25 * tdee))
    intake = max(tdee - deficit, FLOOR[sex])
    deficit = max(0.0, tdee - intake)
    if to_lose > 0 and tdee - FLOOR[sex] < 300:
        warnings.append("你的日常消耗不高，单靠少吃能制造的热量缺口有限，需要更多依靠增加活动量；不要把每日摄入降到下限以下。")

    # Exercise: leave out anything that loads a body part the person named, and what cannot be done where they train.
    chosen = within_reach([e for e in EXERCISES if not (e[3] & set(limits))], where)
    cardio = sorted([e for e in chosen if e[2] == "有氧"], key=lambda e: -e[1])
    strength = [e for e in chosen if e[2] == "力量"]
    gentle = "心肺或血压问题" in limits or bmi >= 32 or activity.startswith("久坐")
    picks = [e for e in cardio if e[1] <= 7.0][:4] if not gentle else [e for e in cardio if e[1] <= 6.0][:4]
    minutes = 150 if gentle else 210
    main_met = sum(e[1] for e in picks[:2]) / max(1, len(picks[:2])) if picks else 3.0
    exercise_kcal_week = main_met * weight_kg * minutes / 60 + 3.5 * weight_kg * (2 * 30) / 60
    # MET counts total energy; about 1 MET of it would have been spent anyway.
    extra_week = exercise_kcal_week - 1.0 * weight_kg * (minutes + 60) / 60
    weekly_loss = (deficit * 7 + max(0.0, extra_week)) / KCAL_PER_KG if to_lose > 0 else 0.0
    if weekly_loss > 1.0:
        weekly_loss = 1.0
    weeks = to_lose / weekly_loss if weekly_loss > 0 else 0
    if to_lose > 0 and weekly_loss / weight_kg > 0.01:
        warnings.append("每周减重不宜超过体重的 1%，减得太快容易掉肌肉和反弹。")

    protein_g = 1.4 * min(weight_kg, healthy_high + 10)
    fat_g = 0.25 * intake / 9
    carb_g = max(0.0, (intake - protein_g * 4 - fat_g * 9) / 4)

    if bmi >= 35:
        warnings.append("你的 BMI 在 35 以上，建议先到医院的营养科或减重门诊评估，在医生指导下进行。")
    if age < 18:
        warnings.append("未成年人处在生长发育期，不要自行节食减重，请由家长陪同咨询医生。")
    if age >= 65:
        warnings.append("65 岁以上减重要特别注意保住肌肉和骨量，运动前请先咨询医生，蛋白质不要减少。")
    if "心肺或血压问题" in limits:
        warnings.append("有心脏、肺或血压方面的问题，开始运动前必须先经医生评估，运动中出现胸闷、头晕、心悸要立刻停下。")
    if limits:
        warnings.append("关节或腰背的问题如果伴有持续疼痛、肿胀或夜间痛，请先就医明确原因；运动以不引起疼痛为准。")

    return {
        "mode": "减重" if to_lose > 0 else "保持",
        "now": {"weight_kg": round(weight_kg, 1), "bmi": round(bmi, 1), "class": bmi_class(bmi)},
        "target": {"weight_kg": round(target_kg, 1), "bmi": round(target_bmi, 1), "class": bmi_class(target_bmi), "to_lose_kg": round(max(0, to_lose), 1)},
        "healthy_range_kg": [round(healthy_low, 1), round(healthy_high, 1)],
        "energy": {"bmr": round(bmr), "tdee": round(tdee), "intake": int(round(intake / 10) * 10), "deficit": round(deficit)},
        "pace": {"kg_per_week": round(weekly_loss, 2), "weeks": int(round(weeks)), "months": round(weeks / 4.345, 1)},
        "food": {
            "protein_g": round(protein_g), "fat_g": round(fat_g), "carb_g": round(carb_g), "water_ml": int(round(30 * weight_kg / 100) * 100),
            "meals": [{"name": n, "kcal": int(round(intake * share / 10) * 10), "protein_g": round(protein_g * share)}
                      for n, share in (("早餐", 0.30), ("午餐", 0.40), ("晚餐", 0.30))],
            "daily": ["蔬菜 300 到 500 克，深色蔬菜占一半；每餐蔬菜占餐盘的一半", "水果 200 到 350 克，吃整果不喝果汁",
                      f"瘦肉、鱼、蛋、豆制品合计提供约 {round(protein_g)} 克蛋白质：一个手掌大小的瘦肉或鱼约 20 到 25 克蛋白质，一个鸡蛋约 6 到 7 克，一杯牛奶约 8 克",
                      "主食每餐约一个拳头大小，其中三分之一以上换成全谷物、杂豆或薯类", "烹调油每天不超过 25 克（约两瓷勺半），盐不超过 5 克",
                      "不喝含糖饮料，尽量不饮酒；饿的时候加餐选牛奶、无糖酸奶、一小把坚果或水果"],
        },
        "exercise": {
            "minutes_per_week": minutes,
            "cardio": [{"name": e[0], "met": e[1], "kcal_30min": round(e[1] * weight_kg * 0.5), "note": e[4]} for e in picks],
            "strength": [{"name": e[0], "note": e[4]} for e in strength],
            "avoid": [e[0] for e in EXERCISES if e[3] & set(limits)],
            "week": _week(picks, strength, minutes),
            "steps": "除专门运动外，尽量每天多走动；下肢不便时改为每坐一小时起来活动几分钟或做坐姿动作。",
        },
        "warnings": warnings,
        "notes": ["体重每天会有一两斤的波动，每周固定一天早晨空腹称重，看几周的趋势。", "每晚睡够 7 小时，睡眠不足会让人更饿、更难坚持。",
                  "连续三四周体重不动属于正常的平台期，先检查实际吃的量和活动量，再小幅调整，不要大幅节食。",
                  "体重每下降 5 公斤重新算一次，因为身体的消耗会随体重下降。", "孕期、哺乳期、有慢性病、正在服药或有进食障碍病史的人不适用本方案，请咨询医生。"],
    }


def _gain(sex, age, height_cm, weight_kg, target_kg, activity, limits, bmi, target_bmi, bmr, tdee, healthy_low, healthy_high,
          said: list | None = None, where: int = 2) -> dict:
    """A plan for gaining weight, aimed at muscle rather than fat."""
    warnings = list(said or [])                    # what was already said about the target (one below a healthy weight was replaced)
    to_gain = target_kg - weight_kg
    surplus = 300.0 if bmi >= 22 else 450.0        # a small surplus keeps most of the gain lean
    intake = tdee + surplus
    weekly = surplus * 7 / KCAL_PER_KG
    weeks = to_gain / weekly
    protein_g = 1.8 * weight_kg
    fat_g = 0.28 * intake / 9
    carb_g = max(0.0, (intake - protein_g * 4 - fat_g * 9) / 4)
    if target_bmi >= 24:
        warnings.append(f"目标体重对应的 BMI 为 {target_bmi:.1f}，已超过健康体重上限（约 {healthy_high:.1f} 公斤）。除非增加的主要是肌肉，否则不建议增到这么重。")
    if bmi < 18.5:
        warnings.append("你现在的体重低于健康范围。如果是近期不明原因地变瘦，或伴有乏力、食欲差，请先去医院检查。")
    if age < 18:
        warnings.append("未成年人处在生长发育期，体重问题请由家长陪同咨询医生。")
    if age >= 65:
        warnings.append("65 岁以上增重的重点是保住和增加肌肉，力量训练前请先咨询医生。")
    if "心肺或血压问题" in limits:
        warnings.append("有心脏、肺或血压方面的问题，开始力量训练前必须先经医生评估，用力时不要憋气。")
    if limits:
        warnings.append("关节或腰背的问题如果伴有持续疼痛、肿胀或夜间痛，请先就医明确原因；训练以不引起疼痛为准。")
    chosen = within_reach([e for e in EXERCISES if not (e[3] & set(limits))], where)
    strength = [e for e in chosen if e[2] == "力量"]
    cardio = [e for e in sorted([e for e in chosen if e[2] == "有氧"], key=lambda e: e[1]) if e[1] <= 5.0][:2]
    s_names = "、".join(x[0].split("（")[0] for x in strength[:3]) or "不引起疼痛的力量练习"
    c_name = cardio[-1][0] if cardio else "轻松的活动"
    week = [{"day": "一", "plan": f"力量训练：{s_names}，约 45 分钟"}, {"day": "二", "plan": f"{c_name} 20 到 30 分钟"},
            {"day": "三", "plan": f"力量训练：{s_names}，约 45 分钟"}, {"day": "四", "plan": "休息"},
            {"day": "五", "plan": f"力量训练：{s_names}，约 45 分钟"}, {"day": "六", "plan": f"{c_name} 20 到 30 分钟"}, {"day": "日", "plan": "休息"}]
    return {
        "mode": "增重",
        "now": {"weight_kg": round(weight_kg, 1), "bmi": round(bmi, 1), "class": bmi_class(bmi)},
        "target": {"weight_kg": round(target_kg, 1), "bmi": round(target_bmi, 1), "class": bmi_class(target_bmi), "to_lose_kg": 0, "to_gain_kg": round(to_gain, 1)},
        "healthy_range_kg": [round(healthy_low, 1), round(healthy_high, 1)],
        "energy": {"bmr": round(bmr), "tdee": round(tdee), "intake": int(round(intake / 10) * 10), "deficit": -round(surplus)},
        "pace": {"kg_per_week": round(weekly, 2), "weeks": int(round(weeks)), "months": round(weeks / 4.345, 1)},
        "food": {
            "protein_g": round(protein_g), "fat_g": round(fat_g), "carb_g": round(carb_g), "water_ml": int(round(35 * weight_kg / 100) * 100),
            "meals": [{"name": n, "kcal": int(round(intake * share / 10) * 10), "protein_g": round(protein_g * share)}
                      for n, share in (("早餐", 0.25), ("午餐", 0.30), ("晚餐", 0.30), ("加餐（两次）", 0.15))],
            "daily": [f"每天蛋白质约 {round(protein_g)} 克，分到每一餐：瘦肉、鱼、蛋、奶、豆制品", "主食吃够：每餐一到两个拳头的米饭、面食或薯类，训练前后各有一餐含主食",
                      "两餐之间加餐：牛奶、酸奶、坚果、香蕉、全麦面包、鸡蛋", "增加热量靠多吃正餐和健康的加餐，不靠油炸食品、甜饮料和零食",
                      "蔬菜水果照常吃够，烹调油可以比减重时宽松，但仍以植物油为主", "胃口小就少量多餐，喝的比吃的容易：牛奶加燕麦、水果打成奶昔"],
        },
        "exercise": {
            "minutes_per_week": 135,
            "cardio": [{"name": e[0], "met": e[1], "kcal_30min": round(e[1] * weight_kg * 0.5), "note": e[4]} for e in cardio],
            "strength": [{"name": e[0], "note": e[4] + "；每两三周略微增加重量或次数"} for e in strength],
            "avoid": [e[0] for e in EXERCISES if e[3] & set(limits)],
            "week": week,
            "steps": "增重期间有氧运动保持少量即可，目的是维持心肺健康，不要做太多以免把多吃的热量消耗掉。",
        },
        "warnings": warnings,
        "notes": ["增重要慢：每周约 0.25 到 0.5 公斤。更快的话，多出来的主要是脂肪。", "肌肉是练出来再吃出来的：没有力量训练，多吃只会长脂肪。",
                  "每晚睡够 7 到 9 小时，肌肉在休息时生长。", "每周固定一天早晨称重；连续两三周不涨，每天再加 100 到 200 千卡。",
                  "有慢性病、消化吸收问题或正在服药的人请先咨询医生。"],
    }


def _week(cardio: list, strength: list, minutes: int) -> list[dict]:
    """Spread the weekly minutes over five cardio days, with two strength days and one easy day."""
    if not cardio:
        return [{"day": d, "plan": "请先咨询医生或康复治疗师，确定适合你的活动方式。"} for d in "一二三四五六日"]
    per = int(round(minutes / 5 / 5) * 5)
    a = cardio[0][0]
    b = cardio[1][0] if len(cardio) > 1 else a
    s = "、".join(x[0].split("（")[0] for x in strength[:2]) or "不引起疼痛的力量练习"
    return [
        {"day": "一", "plan": f"{a} {per} 分钟"}, {"day": "二", "plan": f"{s} 约 30 分钟"}, {"day": "三", "plan": f"{b} {per} 分钟"},
        {"day": "四", "plan": f"{a} {per} 分钟"}, {"day": "五", "plan": f"{s} 约 30 分钟，之后 {b} {per} 分钟"},
        {"day": "六", "plan": f"{a} {per} 分钟，状态好可以延长"}, {"day": "日", "plan": "休息，或做太极、拉伸等轻松活动"},
    ]
