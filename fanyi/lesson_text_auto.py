"""Built-in lesson texts: 汽车工程."""

TEXTS = {
    "汽车工程": {
        "汽车的五大系统": """## 从你坐过的车说起

坐进一辆车，你踩下加速踏板，车往前走；转动方向盘，车头转向；踩下制动踏板，车停下来；车门挡风挡雨，仪表盘上亮着各种灯。这几件看上去很平常的事，背后是几万个零件在配合。

工程师不会一个零件一个零件地记，而是把整车分成**五大系统**，每个系统负责一类任务。先把这张“地图”记住，后面每一课都在这张地图上的某一块里展开。

## 五大系统各做什么

1. **动力系统：产生动力。**燃油车是发动机，加上油箱、进气和排气；电动车是电机、电机控制器和动力电池。它把燃油或电里储存的能量变成转动的力。
2. **传动系统：把动力送到车轮。**包括变速器（电动车多为减速器）、差速器和左右半轴。它决定车轮得到多大的力、转多快，并让左右车轮在转弯时转速不同。
3. **底盘：让车跑得稳、转得动、停得住。**通常分成三部分：
   - 行驶系统：车轮、轮胎、悬架，把车身托起来，缓冲路面的颠簸；
   - 转向系统：方向盘、转向机、拉杆，让前轮偏转；
   - 制动系统：制动踏板、管路、制动器，把车速降下来。
4. **车身：装人、承力、保护。**车身骨架承受各个方向的力，碰撞时保护乘员；车门、座椅、内外饰也都属于车身。
5. **电子电气：感知、控制和供电。**包括低压蓄电池、线束、灯光、仪表，以及几十到上百个控制器和传感器。现代汽车里，几乎每个系统都由某个控制器指挥。

注意“底盘”这个词有两种用法：广义的底盘常把传动系统也包括进去，本课程把传动单独列出，因为它在燃油车和电动车上差别很大。

<svg viewBox="0 0 600 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<text x="60" y="24" fill="#1d2a25">燃油车（发动机前置、前轮驱动，俯视）</text>
<g fill="#2f8f5b"><rect x="95" y="32" width="50" height="16" rx="4"/><rect x="95" y="142" width="50" height="16" rx="4"/><rect x="345" y="32" width="50" height="16" rx="4"/><rect x="345" y="142" width="50" height="16" rx="4"/></g>
<rect x="60" y="45" width="380" height="100" rx="30" fill="none" stroke="#1d2a25" stroke-width="2.5"/>
<line x1="120" y1="48" x2="120" y2="142" stroke="#3a7bd5" stroke-width="4"/>
<rect x="72" y="70" width="64" height="50" fill="#f6e3c2" stroke="#d08a1d" stroke-width="2"/>
<text x="104" y="100" text-anchor="middle" fill="#1d2a25">发动机</text>
<rect x="140" y="76" width="54" height="38" fill="#dbe7f8" stroke="#3a7bd5" stroke-width="2"/>
<text x="167" y="100" text-anchor="middle" fill="#1d2a25" font-size="13">变速器</text>
<rect x="300" y="70" width="50" height="40" fill="#f6e3c2" stroke="#d08a1d" stroke-width="2"/>
<text x="325" y="95" text-anchor="middle" fill="#1d2a25">油箱</text>
<polyline points="150,128 420,128 452,128" fill="none" stroke="#d08a1d" stroke-width="3"/>
<text x="360" y="124" fill="#d08a1d" font-size="13">排气管</text>
<rect x="215" y="56" width="46" height="20" fill="#fbe1de" stroke="#d0453a" stroke-width="1.5"/>
<text x="238" y="71" text-anchor="middle" fill="#1d2a25" font-size="13">控制器</text>
<text x="60" y="186" fill="#1d2a25">纯电动车（电机后置、后轮驱动，俯视）</text>
<g fill="#2f8f5b"><rect x="95" y="194" width="50" height="16" rx="4"/><rect x="95" y="304" width="50" height="16" rx="4"/><rect x="345" y="194" width="50" height="16" rx="4"/><rect x="345" y="304" width="50" height="16" rx="4"/></g>
<rect x="60" y="207" width="380" height="100" rx="30" fill="none" stroke="#1d2a25" stroke-width="2.5"/>
<line x1="370" y1="210" x2="370" y2="304" stroke="#3a7bd5" stroke-width="4"/>
<rect x="128" y="222" width="190" height="70" fill="#f6e3c2" stroke="#d08a1d" stroke-width="2"/>
<text x="223" y="252" text-anchor="middle" fill="#1d2a25">动力电池包</text>
<text x="223" y="274" text-anchor="middle" fill="#1d2a25" font-size="13">（平铺在地板下）</text>
<rect x="340" y="230" width="60" height="22" fill="#f6e3c2" stroke="#d08a1d" stroke-width="2"/>
<text x="370" y="246" text-anchor="middle" fill="#1d2a25" font-size="13">电机</text>
<rect x="340" y="256" width="60" height="24" fill="#dbe7f8" stroke="#3a7bd5" stroke-width="2"/>
<text x="370" y="273" text-anchor="middle" fill="#1d2a25" font-size="13">减速器</text>
<rect x="72" y="240" width="46" height="20" fill="#fbe1de" stroke="#d0453a" stroke-width="1.5"/>
<text x="95" y="255" text-anchor="middle" fill="#1d2a25" font-size="13">控制器</text>
<circle cx="425" cy="230" r="6" fill="none" stroke="#d0453a" stroke-width="2"/>
<text x="450" y="226" fill="#d0453a" font-size="13">充电口</text>
<g font-size="14" fill="#1d2a25">
<rect x="470" y="48" width="14" height="14" fill="#f6e3c2" stroke="#d08a1d" stroke-width="2"/><text x="492" y="60">动力</text>
<rect x="470" y="72" width="14" height="14" fill="#dbe7f8" stroke="#3a7bd5" stroke-width="2"/><text x="492" y="84">传动</text>
<rect x="470" y="96" width="14" height="14" fill="#2f8f5b"/><text x="492" y="108">底盘（车轮等）</text>
<rect x="470" y="120" width="14" height="14" fill="none" stroke="#1d2a25" stroke-width="2"/><text x="492" y="132">车身</text>
<rect x="470" y="144" width="14" height="14" fill="#fbe1de" stroke="#d0453a" stroke-width="2"/><text x="492" y="156">电子电气</text>
<text x="450" y="262">电动车没有：</text>
<text x="450" y="282">发动机、多挡变速器、</text>
<text x="450" y="302">油箱、排气管</text>
</g>
</svg>

## 燃油车和电动车，差在哪里

五大系统两种车都有，变化最大的是动力和传动：

- **动力源不同。**燃油车的发动机只在一段转速范围内好用，需要进气、排气、冷却、燃油供给一整套附件；电动车的电机结构简单得多，能量来自几百公斤重的电池包。
- **传动变简单。**燃油车通常要多挡变速器和离合器（或液力变矩器）；电动车大多只用一个固定传动比的减速器。
- **布置不同。**发动机又大又重，一般放在车头；电池包又扁又大，平铺在地板下面，所以电动车重心低，车头可以做得短，前面还能多出一个储物箱。
- **电子电气更重要。**电动车多了一套几百伏的高压系统（电池、电机控制器、充电机、空调压缩机），电子电气在整车成本中占的比例明显更高。

底盘和车身两种车基本相同，只是电动车更重，悬架、制动和车身要为此加强，车身还要专门保护底部的电池。

## 常见误区

- 把“底盘”理解成车底下那块铁板。底盘是一组系统，不是一个零件。
- 以为电动车“没有变速器”就没有传动系统。减速器、差速器和半轴仍然在，仍然要设计。
- 以为电子电气只是“装个屏幕”。没有控制器，现代汽车的发动机、制动、转向都无法正常工作。

下面的例题会让你把具体零件归入五大系统，顺便算一算电池在整车里有多重。

### 自测

1. 悬架属于哪个系统的哪一部分？
2. 说出电动车动力系统的三个主要部件。
3. 为什么电动车的电池通常放在地板下面？

答案：1. 底盘中的行驶系统。2. 动力电池、电机、电机控制器。3. 电池包又大又重，平铺在地板下占用的乘坐空间最少，还能降低重心，碰撞时也离车身外缘较远。
""",
    },
}
