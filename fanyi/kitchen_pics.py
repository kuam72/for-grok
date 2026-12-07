"""Drawings of kitchen techniques for beginners: how thin a slice is, what 滚刀块 looks like, how small bubbles look.

A step of a recipe that uses a technique shows its drawing next to the words and in the spoken walk-through. The
techniques, the words in a step that call for each, and one sentence said with the drawing are listed here; the
drawings themselves are in kitchen_pics_<part>.py ({name: inline SVG}) and served one at a time (/api/kitchen/pic).
"""

from __future__ import annotations

import importlib
import re

PARTS = ["cut", "cook"]        # every file is named here, so a packaged app finds them without listing a folder

# (name, the words in a step that call for it, one sentence said with the drawing); more particular ones first,
# since a step shows at most two
TECHNIQUES = [
    ("滚刀块", r"滚刀", "滚刀块：每切一刀，把菜往自己这边滚四分之一圈再切，切出来是带斜面的不规则块。"),
    ("切丁", r"切(?:成)?[^，。；]{0,10}丁", "切丁：先切厚片，再切成条，最后横着切成小方块，边长按菜谱说的几厘米。"),
    ("切丝", r"切(?:成)?[^，。；]{0,10}丝", "切丝：先切成薄片，把几片叠起来斜着摆开，再顺着切成细丝。"),
    ("切末", r"切(?:成)?[^，。；]{0,4}末|剁(?:成)?[^，。；]{0,4}末|切碎|剁碎", "切末：先切丝，再横着切成米粒大小的碎末，刀尖按住，刀跟上下剁几遍更细。"),
    ("切段", r"切(?:成)?[^，。；]{0,12}段", "切段：横着切成一节一节的长段，长度按菜谱说的几厘米。"),
    ("切片", r"切(?:成)?[^，。；]{0,10}片", "切片：左手指尖弯起来按住菜，指关节抵着刀面，刀一下一下往下切，厚薄一样。"),
    ("切块", r"切(?:成)?[^，。；]{0,12}块", "切块：先切成厚条，再横着切成大小差不多的块，大小一样才能同时熟。"),
    ("拍扁", r"拍扁|拍碎|拍松|拍裂", "拍扁：把刀平放在蒜或姜上，刀刃朝外，用手掌在刀面上用力一拍。"),
    ("焯水", r"焯", "焯水：水烧开后把菜放进去，煮到菜谱说的时间就捞出来，去掉血水、涩味或者让菜断生。"),
    ("过冷水", r"过冷水|过凉|冰水|冷水冲", "过冷水：捞出来马上放进冷水或冰水里，让它停止变熟，颜色保持鲜亮、口感脆。"),
    ("沥干吸干", r"沥干|吸干|控干", "沥干：倒进漏勺让水流走；吸干：用厨房纸按在表面把水吸掉，下油锅才不溅油。"),
    ("腌", r"腌", "腌：把调料和肉抓匀，让每一块都裹上，放着等菜谱说的时间，让味道进去。"),
    ("打散鸡蛋", r"打散", "打散：用筷子在碗里快速画圈搅，搅到蛋黄蛋白完全混匀、没有一团团的蛋清。"),
    ("水淀粉勾芡", r"水淀粉|勾芡", "勾芡：淀粉和冷水先在碗里调匀，转圈淋进锅里，边淋边推，汤汁变稠变亮就好。"),
    ("看油温", r"油温|筷子[^。]{0,8}(?:插|伸|放)(?:进|入)油|插入筷子", "看油温：把干的木筷子插进油里，四周冒小泡是五六成热，冒大泡、很密是七八成热。"),
    ("小火微沸", r"冒小泡|微沸|微微(?:冒泡|翻滚)", "微沸：锅里只是边上和底下冒小泡，表面轻轻动，不是整锅大翻滚。"),
    ("撇浮沫", r"浮沫", "撇浮沫：水开后表面浮起灰白色的沫，用勺子贴着水面把它舀掉。"),
    ("收汁", r"收汁|收浓|汤汁[^，。]{0,6}(?:浓稠|变稠|收)", "收汁：开大火让汤汁冒大泡、变少变稠，能挂在食材上，勺子划过锅底能看到一道痕。"),
    ("煎和翻面", r"煎", "煎：锅和油先热，食材放下后先别动，底面煎成金黄能自己松开时再翻面。"),
    ("翻炒", r"翻炒|炒匀|快炒|炒散", "翻炒：铲子从锅底铲起来往上翻，不停地动，让每一块都碰到热锅。"),
    ("爆香", r"爆香|炒(?:出)?香", "爆香：油热后先放葱姜蒜，用中小火炒到闻到香味、边上微微发黄，不要炒焦。"),
    ("炸", r"(?:下锅|入锅|油)炸|炸(?:至|到|成|好)|复炸", "炸：油要多到能没过食材，一次少放几块，炸到菜谱说的颜色再捞出来。"),
    ("盖盖小火炖焖", r"炖|焖|煨", "炖和焖：盖上锅盖，小火让汤保持微微冒泡，时间够长，肉才会软烂。"),
    ("蒸", r"蒸(?!发|汽)", "蒸：锅里的水先烧开冒出大量蒸汽，再把东西放上去，盖好盖子开始计时。"),
    ("炒糖色", r"糖色|焦糖", "炒糖色：糖和少量油或水用小火慢慢化开，颜色从白变成浅黄、再到枣红色就停，再晚就苦了。"),
    ("揉面", r"揉", "揉面：用手掌根把面团往前推开，再折回来，转个方向再推，揉到表面光滑。"),
    ("醒面", r"醒(?:面|发|一会|半小时|\d|好|制)|饧", "醒面：揉好的面团盖上保鲜膜或湿布放着，让它变软、好擀。"),
    ("擀皮", r"擀", "擀皮：左手转面片，右手的擀面杖从边上往中间擀，转一下擀一下，边薄中间厚。"),
    ("包和捏边", r"捏紧|捏合|捏边|捏出|对折", "包：馅放在皮的中间，皮对折，从一头开始把边捏紧，不能留口子。"),
    ("看熟没熟", r"牙签|插进[^。]{0,8}(?:中心|最厚|中间)|竹签", "看熟没熟：把牙签或筷子插进最厚的地方，拔出来是干的、流出的汁是清的，就熟了。"),
    ("打发", r"打发", "打发：用打蛋器高速打，打到提起来能拉出直立的小尖角。"),
    ("过筛", r"过筛|筛入|筛进|筛一遍", "过筛：粉放进细网筛，轻轻拍筛子边，让粉像雪一样落下去，没有疙瘩。"),
    ("烤箱预热", r"预热", "预热：烤箱要先空着加热到菜谱说的温度，灯灭或提示音响了再放东西进去。"),
]
_FIND = [(n, re.compile(w), s) for n, w, s in TECHNIQUES]
NAMES = [n for n, _, _ in TECHNIQUES]
_ALL: dict | None = None


def all_pics() -> dict:
    global _ALL
    if _ALL is None:
        _ALL = {}
        for part in PARTS:
            try:
                module = importlib.import_module(f"{__package__}.kitchen_pics_{part}")
            except ImportError:
                continue
            _ALL.update({k: v for k, v in module.PICS.items() if k in NAMES})
    return _ALL


def get(name: str) -> str | None:
    return all_pics().get(name)


def for_step(text: str, most: int = 2) -> list[dict]:
    """The techniques a step uses that have a drawing, at most `most`: [{"name", "say"}]."""
    have, got = all_pics(), []
    text = re.sub(r"\{([^{}:]+)(?::[\d.]+)?\}", r"\1", text)
    for name, rx, say in _FIND:
        if name in have and rx.search(text):
            got.append({"name": name, "say": say})
            if len(got) >= most:
                break
    return got
