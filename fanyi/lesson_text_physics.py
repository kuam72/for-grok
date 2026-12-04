"""Built-in lesson texts: 物理."""

TEXTS = {
    "物理": {
        "位移、速度、加速度": """## 从“走了多远”说起

从家走到学校，地图显示路线长 1.2 km。可如果你从家出发，绕着小区走一圈又回到家门口，你确实走了不少路，位置却一点没变。物理学把这两件事分开来说：

- **路程**：实际走过的路线有多长，只有大小，没有方向。
- **位移**：从起点指向终点的有向线段，既有大小，又有方向。绕一圈回到原地，位移是 0。

<svg viewBox="0 0 520 170" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d0453a"/></marker></defs>
<polygon points="34,82 65,56 96,82" fill="#d08a1d"/>
<rect x="40" y="82" width="50" height="40" fill="none" stroke="#1d2a25" stroke-width="2"/>
<rect x="58" y="100" width="14" height="22" fill="#1d2a25"/>
<text x="65" y="145" text-anchor="middle" fill="#1d2a25">家（起点）</text>
<rect x="420" y="72" width="64" height="50" fill="none" stroke="#1d2a25" stroke-width="2"/>
<line x1="452" y1="72" x2="452" y2="40" stroke="#1d2a25" stroke-width="2"/>
<polygon points="452,40 476,47 452,54" fill="#2f8f5b"/>
<text x="452" y="145" text-anchor="middle" fill="#1d2a25">学校（终点）</text>
<path d="M92,105 C150,45 220,150 280,80 S385,55 418,98" fill="none" stroke="#3a7bd5" stroke-width="2.5" stroke-dasharray="7,5"/>
<text x="255" y="32" text-anchor="middle" fill="#3a7bd5">路程：实际走过的路线长度</text>
<line x1="92" y1="118" x2="416" y2="118" stroke="#d0453a" stroke-width="3" marker-end="url(#r)"/>
<text x="255" y="140" text-anchor="middle" fill="#d0453a">位移：从起点指向终点</text>
</svg>

位移的单位是米（m）。物体沿一条直线运动时，先规定一个正方向（比如向东为正），方向就能用正负号表示：向东 30 m 写成 +30 m，向西 30 m 写成 -30 m。

## 速度：位置变化有多快

**平均速度**等于位移除以所用的时间：`v = Δx / Δt`。

- Δ（读作“德尔塔”）表示“变化量”：Δx = 末位置 - 初位置，Δt = 末时刻 - 初时刻。
- 单位是 m/s，日常也用 km/h。1 m/s = 3.6 km/h，因为 1 小时有 3600 秒、1 千米有 1000 米。
- 平均速度有方向，和位移的方向相同。

日常说的“平均速度”常常是路程除以时间，严格地说叫**平均速率**。在 400 m 跑道上跑一圈用了 80 s，平均速率是 5 m/s；但跑回了起点，位移为 0，平均速度也是 0。

**瞬时速度**是某一时刻的速度，汽车速度表上的数字就是它的大小。怎样得到“某一时刻”的速度？把时间间隔取得越来越短：1 s、0.1 s、0.01 s……这一小段里的平均速度会越来越接近一个确定的值，这个值就是瞬时速度。所以说：**速度是位移对时间的变化率**。

## 加速度：速度变化有多快

加速度等于速度的变化量除以时间：`a = Δv / Δt`，单位是 m/s^2（读作“米每二次方秒”），意思是“每秒钟速度改变多少 m/s”。a = 2 m/s^2，就是每过 1 秒速度增加 2 m/s。

同样有平均加速度和瞬时加速度。**加速度是速度对时间的变化率**，正如速度是位移对时间的变化率。

三点最容易想错：

- 加速度描述速度**变化**的快慢，与速度大小无关。高空匀速巡航的飞机速度很大，加速度却是 0；刚起跑的运动员速度很小，加速度却很大。
- 加速度有方向。取运动方向为正，加速时 a 为正，减速时 a 为负。
- 速度为 0 时加速度不一定为 0。向上抛出的球到最高点的一瞬间速度为 0，下一刻就往下落，速度仍在变化。

## 读懂两种图像

<svg viewBox="0 0 620 270" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<defs><marker id="k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<text x="160" y="24" text-anchor="middle" font-size="15" fill="#1d2a25">速度-时间图（v-t 图）</text>
<polygon points="50,210 122,90 194,90 266,210" fill="#2f8f5b" fill-opacity="0.18"/>
<line x1="50" y1="210" x2="290" y2="210" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#k)"/>
<line x1="50" y1="210" x2="50" y2="50" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#k)"/>
<polyline points="50,210 122,90 194,90 266,210" fill="none" stroke="#3a7bd5" stroke-width="3"/>
<line x1="50" y1="90" x2="122" y2="90" stroke="#1d2a25" stroke-dasharray="3,3"/>
<text x="44" y="94" text-anchor="end" fill="#1d2a25">8</text>
<text x="58" y="50" fill="#1d2a25">v /(m/s)</text>
<text x="286" y="232" fill="#1d2a25">t /s</text>
<text x="122" y="228" text-anchor="middle" fill="#1d2a25">4</text>
<text x="194" y="228" text-anchor="middle" fill="#1d2a25">8</text>
<text x="266" y="228" text-anchor="middle" fill="#1d2a25">12</text>
<text x="158" y="80" text-anchor="middle" fill="#3a7bd5">匀速</text>
<text x="234" y="150" fill="#d0453a">斜率 = 加速度</text>
<text x="158" y="165" text-anchor="middle" fill="#2f8f5b">面积 = 位移</text>
<text x="158" y="183" text-anchor="middle" fill="#2f8f5b">16 + 32 + 16 = 64 m</text>
<text x="470" y="24" text-anchor="middle" font-size="15" fill="#1d2a25">位移-时间图（x-t 图）</text>
<line x1="350" y1="210" x2="590" y2="210" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#k)"/>
<line x1="350" y1="210" x2="350" y2="50" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#k)"/>
<polyline points="350,210 368,208.1 386,202.5 404,193.1 422,180 494,120 512,106.9 530,97.5 548,91.9 566,90" fill="none" stroke="#3a7bd5" stroke-width="3"/>
<line x1="350" y1="180" x2="422" y2="180" stroke="#1d2a25" stroke-dasharray="3,3"/>
<line x1="350" y1="120" x2="494" y2="120" stroke="#1d2a25" stroke-dasharray="3,3"/>
<line x1="350" y1="90" x2="566" y2="90" stroke="#1d2a25" stroke-dasharray="3,3"/>
<text x="344" y="184" text-anchor="end" fill="#1d2a25">16</text>
<text x="344" y="124" text-anchor="end" fill="#1d2a25">48</text>
<text x="344" y="94" text-anchor="end" fill="#1d2a25">64</text>
<text x="358" y="50" fill="#1d2a25">x /m</text>
<text x="586" y="232" fill="#1d2a25">t /s</text>
<text x="422" y="228" text-anchor="middle" fill="#1d2a25">4</text>
<text x="494" y="228" text-anchor="middle" fill="#1d2a25">8</text>
<text x="566" y="228" text-anchor="middle" fill="#1d2a25">12</text>
<text x="470" y="160" fill="#d0453a">斜率 = 速度</text>
<text x="310" y="258" text-anchor="middle" fill="#1d2a25">同一辆车：先加速 4 s，再以 8 m/s 匀速 4 s，最后减速 4 s 停下</text>
</svg>

### 位移-时间图（x-t 图）

横轴是时间 t，纵轴是位置 x。图线的**斜率**（倾斜程度）就是速度：越陡越快；水平线表示静止不动；向下倾斜表示朝负方向运动。直线表示匀速；弯曲的线表示速度在变，某一点切线的斜率就是那一刻的瞬时速度。上图右边，中间一段是直线（匀速），两头是弯的（在加速或减速）。

### 速度-时间图（v-t 图）

横轴是时间 t，纵轴是速度 v。图线的**斜率**是加速度；水平线表示匀速。图线与时间轴围成的**面积**等于这段时间内的位移（在时间轴下方的面积算负值）。上图左边，三块面积 16 m + 32 m + 16 m = 64 m，正好是右图最后到达的位置。

千万别把两种图混淆：x-t 图上的水平线是“停着不动”，v-t 图上的水平线是“匀速前进”。

## 小结

- 位移看起点和终点，路程看走过的路线。
- 速度 = 位移的变化率，单位 m/s；加速度 = 速度的变化率，单位 m/s^2。
- x-t 图的斜率是速度；v-t 图的斜率是加速度，面积是位移。

下面的例题用高铁算一算平均速度和平均加速度。

### 自测

1. 在 400 m 跑道上跑两圈回到起点，用时 160 s。平均速率和平均速度各是多少？
2. 汽车的速度在 4 s 内从 20 m/s 均匀减小到 12 m/s，加速度是多少？
3. v-t 图上一条斜向上的直线表示什么运动？x-t 图上一条斜向上的直线呢？

答案：1. 平均速率 = 800 ÷ 160 = 5 m/s；位移为 0，平均速度为 0。2. a = (12 - 20) ÷ 4 = -2 m/s^2，负号表示加速度与运动方向相反，车在减速。3. 前者是速度均匀增大、加速度不变的运动；后者是匀速运动。
""",
        "匀变速直线运动": """## 加速度不变的运动

踩住油门平稳起步的汽车、松手落下的苹果、在跑道上加速的飞机，它们的速度都在变，但变得很“均匀”：每过一秒，速度增加（或减少）同样多。加速度大小和方向都保持不变的直线运动，叫做**匀变速直线运动**。它的 v-t 图是一条倾斜的直线，斜率就是加速度 a。

本节用到的符号：

- v0：开始计时时的速度（初速度），单位 m/s
- v：经过时间 t 后的速度（末速度），单位 m/s
- a：加速度，单位 m/s^2
- t：经过的时间，单位 s
- x：这段时间内的位移，单位 m

## 三个公式从哪里来

**公式一：`v = v0 + a*t`**

加速度是“每秒速度的变化量”。每秒增加 a，t 秒就增加 `a*t`，再加上原来的 v0。

**公式二：`x = v0*t + a*t^2/2`**

上一课说过，v-t 图线下的面积等于位移。匀变速运动的这块面积是一个梯形，可以切成两块：

<svg viewBox="0 0 520 290" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="60" y="180" width="360" height="60" fill="#3a7bd5" fill-opacity="0.2"/>
<polygon points="60,180 420,180 420,60" fill="#2f8f5b" fill-opacity="0.22"/>
<line x1="60" y1="240" x2="480" y2="240" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#k)"/>
<line x1="60" y1="240" x2="60" y2="30" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#k)"/>
<line x1="60" y1="180" x2="420" y2="60" stroke="#d0453a" stroke-width="3"/>
<line x1="60" y1="60" x2="420" y2="60" stroke="#1d2a25" stroke-dasharray="4,4"/>
<line x1="420" y1="60" x2="420" y2="240" stroke="#1d2a25" stroke-dasharray="4,4"/>
<text x="52" y="185" text-anchor="end" fill="#1d2a25">v0</text>
<text x="52" y="65" text-anchor="end" fill="#1d2a25">v</text>
<text x="70" y="34" fill="#1d2a25">速度 v</text>
<text x="470" y="262" fill="#1d2a25">时间</text>
<text x="420" y="262" text-anchor="middle" fill="#1d2a25">t</text>
<text x="240" y="216" text-anchor="middle" fill="#3a7bd5">矩形面积 = v0*t</text>
<text x="335" y="168" text-anchor="middle" font-size="13" fill="#2f8f5b">三角形面积 = a*t^2/2</text>
<text x="428" y="118" fill="#1d2a25">增加</text>
<text x="428" y="136" fill="#1d2a25">a*t</text>
<text x="160" y="128" fill="#d0453a">斜率 = a</text>
<text x="260" y="284" text-anchor="middle" fill="#1d2a25">总面积 = 位移 x = v0*t + a*t^2/2</text>
</svg>

- 下面的矩形：宽 t，高 v0，面积 `v0*t`。这是“如果一直保持 v0”会走的距离。
- 上面的三角形：底 t，高是速度增加的部分 `a*t`，面积 `t × a*t / 2 = a*t^2/2`。这是“因为加速而多走的距离”。

由同一张图还能看出：匀变速运动的平均速度正好是 `(v0 + v)/2`，所以也可以写 `x = (v0 + v)/2 × t`。

**公式三：`v^2 = v0^2 + 2*a*x`**

它是前两个公式消去 t 得到的。由公式一，`t = (v - v0)/a`，代入 `x = (v0 + v)/2 × t`：

`x = (v + v0)(v - v0) / (2*a) = (v^2 - v0^2) / (2*a)`，整理即得。

## 怎样挑公式

每个公式都缺一个量，题目不给也不问哪个量，就用缺它的那个公式：

| 公式 | 不含的量 |
|---|---|
| `v = v0 + a*t` | 位移 x |
| `x = v0*t + a*t^2/2` | 末速度 v |
| `v^2 = v0^2 + 2*a*x` | 时间 t |

解题步骤：规定正方向 → 列出已知量（统一成 m、s、m/s）→ 看缺什么、选公式 → 代入计算 → 检查结果是否合理。

**例：飞机起飞。**飞机从静止开始以 2.5 m/s^2 的加速度沿跑道加速，速度达到 75 m/s（270 km/h）时离地。

- 加速多久？`t = (75 - 0) ÷ 2.5 = 30 s`。
- 跑道至少多长？不涉及时间，用公式三：`x = 75^2 ÷ (2 × 2.5) = 5625 ÷ 5 = 1125 m`。
- 用公式二验算：`2.5 × 30^2 ÷ 2 = 1125 m`，一致。
- 前 10 s 只跑了 `2.5 × 10^2 ÷ 2 = 125 m`，是全程的 1/9：从静止出发时，位移与时间的平方成正比。

## 自由落体

物体只在重力作用下、从静止开始下落，叫**自由落体**。伽利略发现：在同一地点，不计空气阻力时，所有物体下落的加速度都相同，叫**重力加速度** g，约 9.8 m/s^2，方向竖直向下。羽毛比铁球落得慢只是因为空气阻力；在抽成真空的玻璃管里，它们同时落到底。

自由落体就是 v0 = 0、a = g 的匀变速运动，取向下为正：

`v = g*t`，`h = g*t^2/2`，`v^2 = 2*g*h`（h 是下落的高度）。

<svg viewBox="0 0 540 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<line x1="150" y1="20" x2="150" y2="285" stroke="#1d2a25" stroke-dasharray="2,4"/>
<circle cx="150" cy="30" r="9" fill="#d08a1d"/>
<circle cx="150" cy="57" r="9" fill="#d08a1d"/>
<circle cx="150" cy="137" r="9" fill="#d08a1d"/>
<circle cx="150" cy="270" r="9" fill="#d08a1d"/>
<text x="172" y="35" fill="#1d2a25">t = 0，v = 0</text>
<text x="172" y="62" fill="#1d2a25">t = 1 s，v = 9.8 m/s，已落下 4.9 m</text>
<text x="172" y="142" fill="#1d2a25">t = 2 s，v = 19.6 m/s，已落下 19.6 m</text>
<text x="172" y="275" fill="#1d2a25">t = 3 s，v = 29.4 m/s，已落下 44.1 m</text>
<path d="M120,32 L112,32 L112,55 L120,55" fill="none" stroke="#3a7bd5" stroke-width="2"/>
<path d="M120,59 L112,59 L112,135 L120,135" fill="none" stroke="#3a7bd5" stroke-width="2"/>
<path d="M120,139 L112,139 L112,268 L120,268" fill="none" stroke="#3a7bd5" stroke-width="2"/>
<text x="106" y="48" text-anchor="end" fill="#3a7bd5">第 1 秒 4.9 m</text>
<text x="106" y="102" text-anchor="end" fill="#3a7bd5">第 2 秒 14.7 m</text>
<text x="106" y="208" text-anchor="end" fill="#3a7bd5">第 3 秒 24.5 m</text>
<text x="360" y="200" text-anchor="middle" fill="#d0453a">每秒落下的距离之比 1 : 3 : 5</text>
</svg>

上图是每隔 1 s 拍一次的落球位置（按比例画）。速度均匀增大，所以每一秒落下的距离越来越长。

一个小应用：请朋友捏住直尺上端，你张开手指等在零刻度处，他松手后你立刻捏住。若尺子落下 20 cm，你的反应时间是 `t = sqrt(2*h/g) = sqrt(2 × 0.2 ÷ 9.8) ≈ 0.20 s`。

## 常见错误

- **刹车问题不看停车时间。**车以 20 m/s 行驶、以 5 m/s^2 减速，4 s 就停了。问 6 s 内的位移，若直接代入 `20 × 6 - 5 × 6^2 ÷ 2` 得 30 m，等于假设车停下后又倒着开。正确答案是停车前的 `20^2 ÷ (2 × 5) = 40 m`。
- **正负号。**减速时 a 与 v0 方向相反，取 v0 为正，a 就要代负值。
- **单位。**km/h 先除以 3.6 换成 m/s。
- 三个公式只适用于加速度不变的运动。

### 自测

1. 汽车以 10 m/s 行驶，以 2 m/s^2 的加速度加速 5 s，末速度和这段位移各是多少？
2. 物体从静止自由下落 3 s，下落了多高？（g 取 9.8 m/s^2）
3. 以同样的加速度从静止加速到 v 需要距离 x，加速到 2v 需要多远？

答案：1. v = 10 + 2 × 5 = 20 m/s；x = 10 × 5 + 2 × 5^2 ÷ 2 = 75 m。2. h = 9.8 × 3^2 ÷ 2 = 44.1 m。3. 4x，因为由 v^2 = 2*a*x，距离与速度的平方成正比。
""",
        "抛体运动": """## 一条弯曲的路线，两个简单的运动

投篮、踢球、水管里喷出的水柱，飞出去的路线都是一条漂亮的弧线。弧线看上去复杂，诀窍是：**把运动拆成水平和竖直两个方向，分别处理**。

做个实验：在桌边用尺子一拨，让一枚硬币水平飞出，同时让另一枚硬币从同一高度自由落下。你会听到两枚硬币“嗒”的一声同时落地。水平飞出并没有让它落得更慢或更快。

<svg viewBox="0 0 520 280" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<line x1="20" y1="250" x2="500" y2="250" stroke="#1d2a25" stroke-width="2"/>
<polyline points="60,40 95,43 130,52 165,67 200,88 235,115 270,148 305,187 340,232" fill="none" stroke="#3a7bd5" stroke-width="2" stroke-dasharray="5,4"/>
<g stroke="#1d2a25" stroke-dasharray="2,4"><line x1="40" y1="52" x2="130" y2="52"/><line x1="40" y1="88" x2="200" y2="88"/><line x1="40" y1="148" x2="270" y2="148"/><line x1="40" y1="232" x2="340" y2="232"/></g>
<g fill="#d08a1d"><circle cx="40" cy="40" r="7"/><circle cx="40" cy="52" r="7"/><circle cx="40" cy="88" r="7"/><circle cx="40" cy="148" r="7"/><circle cx="40" cy="232" r="7"/></g>
<g fill="#3a7bd5"><circle cx="60" cy="40" r="7"/><circle cx="130" cy="52" r="7"/><circle cx="200" cy="88" r="7"/><circle cx="270" cy="148" r="7"/><circle cx="340" cy="232" r="7"/></g>
<text x="30" y="24" fill="#d08a1d">自由下落</text>
<text x="100" y="24" fill="#3a7bd5">水平抛出</text>
<text x="360" y="100" fill="#1d2a25">每隔相同时间拍一次：</text>
<text x="360" y="124" fill="#1d2a25">· 同一时刻，两球一样高</text>
<text x="360" y="148" fill="#1d2a25">· 蓝球的水平间隔都相等</text>
<text x="200" y="272" text-anchor="middle" fill="#1d2a25">竖直方向：自由落体　　水平方向：匀速</text>
</svg>

这说明：**水平方向和竖直方向的运动互不影响**。不计空气阻力时：

- 水平方向不受力，做**匀速**运动；
- 竖直方向只受重力，加速度是 g = 9.8 m/s^2（向下），就是上一课的匀变速运动。

## 速度的分解与合成

物体以速度 v0、与水平方向成 θ 角抛出（θ 读作“西塔”）。把 v0 分成两个分量：

- 水平分速度 `vx = v0*cos(θ)`，整个飞行过程中**保持不变**；
- 竖直分速度 `vy = v0*sin(θ) - g*t`，取向上为正，每秒减少 9.8 m/s；上升时为正，到最高点为 0，下落时为负。

任一时刻的实际速度由两个分量合成，它们互相垂直，用勾股定理：

`速度大小 v = sqrt(vx^2 + vy^2)`，方向与水平面的夹角 α 满足 `tan(α) = vy / vx`。

位置也一样分开算：`x = v0*cos(θ)*t`，`y = v0*sin(θ)*t - g*t^2/2`。

<svg viewBox="0 0 600 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs>
<marker id="b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#3a7bd5"/></marker>
<marker id="r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d0453a"/></marker>
<marker id="k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker>
</defs>
<line x1="20" y1="252" x2="580" y2="252" stroke="#1d2a25" stroke-width="2"/>
<path d="M50,250 Q290,-110 530,250" fill="none" stroke="#2f8f5b" stroke-width="2.5"/>
<line x1="50" y1="250" x2="100" y2="175" stroke="#1d2a25" stroke-width="2.5" marker-end="url(#k)"/>
<line x1="50" y1="250" x2="100" y2="250" stroke="#3a7bd5" stroke-width="2.5" marker-end="url(#b)"/>
<line x1="50" y1="250" x2="50" y2="175" stroke="#d0453a" stroke-width="2.5" marker-end="url(#r)"/>
<path d="M72,250 A22,22 0 0 0 62,232" fill="none" stroke="#1d2a25"/>
<text x="76" y="240" fill="#1d2a25">θ</text>
<text x="104" y="178" fill="#1d2a25">v0</text>
<text x="34" y="172" fill="#d0453a">vy</text>
<text x="104" y="246" fill="#3a7bd5">vx</text>
<line x1="290" y1="70" x2="340" y2="70" stroke="#3a7bd5" stroke-width="2.5" marker-end="url(#b)"/>
<text x="290" y="56" text-anchor="middle" fill="#1d2a25">最高点：vy = 0，只剩 vx</text>
<line x1="290" y1="74" x2="290" y2="250" stroke="#1d2a25" stroke-dasharray="4,4"/>
<text x="296" y="170" fill="#1d2a25">最大高度 H</text>
<line x1="434" y1="135" x2="484" y2="180" stroke="#1d2a25" stroke-width="2.5" marker-end="url(#k)"/>
<line x1="434" y1="135" x2="484" y2="135" stroke="#3a7bd5" stroke-width="2.5" marker-end="url(#b)"/>
<line x1="434" y1="135" x2="434" y2="180" stroke="#d0453a" stroke-width="2.5" marker-end="url(#r)"/>
<text x="490" y="132" fill="#3a7bd5">vx 不变</text>
<text x="380" y="196" fill="#d0453a">vy 向下</text>
<line x1="50" y1="272" x2="530" y2="272" stroke="#1d2a25"/>
<line x1="50" y1="264" x2="50" y2="280" stroke="#1d2a25"/>
<line x1="530" y1="264" x2="530" y2="280" stroke="#1d2a25"/>
<text x="290" y="292" text-anchor="middle" fill="#1d2a25">射程 R</text>
<text x="20" y="26" fill="#1d2a25">蓝：水平分速度　红：竖直分速度</text>
</svg>

## 轨迹为什么是抛物线

由 `x = vx*t` 得 `t = x / vx`，代入竖直方向的位置公式：

`y = tan(θ)*x - g*x^2 / (2*vx^2)`

y 是 x 的二次函数，二次函数的图像就是抛物线，“抛物线”这个名字正是由此而来。水平方向均匀前进，竖直方向的下落量随时间的平方增长，两者合起来就弯成了这个形状。

## 飞行时间、最大高度、射程

抛出点和落地点在同一高度时：

- **飞行时间**：上升到最高点用 `t上 = v0*sin(θ)/g`，下落用同样的时间，`T = 2*v0*sin(θ)/g`。
- **最大高度**：最高点 vy = 0，由 `vy0^2 = 2*g*H` 得 `H = (v0*sin(θ))^2 / (2*g)`。
- **射程**：水平匀速飞行时间 T，`R = vx*T = v0^2*sin(2θ)/g`。

sin(2θ) 在 θ = 45° 时最大，所以同样的速度下 45° 抛得最远。以 20 m/s 抛出：45° 时射程 400 ÷ 9.8 ≈ 40.8 m；30° 和 60° 的射程相同，都约 35.3 m，因为 sin(60°) = sin(120°)。

## 完整例题：楼顶水平抛球

从 19.6 m 高的楼顶以 15 m/s 水平抛出一个球，g 取 9.8 m/s^2，不计空气阻力。

1. **竖直方向决定时间。**v0 是水平的，竖直方向就是自由落体：`19.6 = 9.8 × t^2 ÷ 2`，t^2 = 4，t = 2 s。
2. **水平距离。**`x = 15 × 2 = 30 m`。
3. **落地速度。**vx = 15 m/s 不变；vy = 9.8 × 2 = 19.6 m/s（向下）。大小 `sqrt(15^2 + 19.6^2) = sqrt(609.16) ≈ 24.7 m/s`。
4. **方向。**`tan(α) = 19.6 ÷ 15 ≈ 1.31`，α ≈ 52.6°，斜向下。

注意：如果球从同一高度自由落下，同样是 2 s 落地。水平速度只决定落多远，不影响落多久。下面的例题是斜向上踢出的足球，可以用上面的公式再练一遍。

## 常见错误

- 在最高点速度为 0？错，只是 vy = 0，vx 还在。
- θ 是与**水平面**的夹角；计算器要处在“度”的模式。
- 射程公式 `R = v0^2*sin(2θ)/g` 只适用于抛出点与落地点等高的情况，楼顶抛物不能直接套用。
- 实际的球受空气阻力，射程比计算值小，轨迹也不再对称。

### 自测

1. 从同一高度，一颗子弹水平射出，另一颗同时自由落下，谁先落地？
2. 以 10 m/s 竖直分速度抛出的物体，经过多长时间到达最高点？（g 取 9.8 m/s^2）
3. 某时刻 vx = 6 m/s，vy = 8 m/s，速度大小是多少？

答案：1. 同时落地（不计空气阻力），竖直运动与水平速度无关。2. t = 10 ÷ 9.8 ≈ 1.02 s。3. sqrt(36 + 64) = 10 m/s。
""",
        "牛顿三定律": """## 公交车上的一个踉跄

公交车突然刹车，站着的乘客会向前冲；车突然起动，人又会向后仰。没有人推你，为什么身体会“自己”动？前几课我们只描述了运动（位移、速度、加速度），这一课回答：**运动为什么会改变**。答案是牛顿的三条定律。

## 第一定律：惯性

两千年前，亚里士多德认为物体要一直受推才会一直动，不推就会停下。伽利略注意到：地面越光滑，推出去的小球滚得越远。如果完全没有阻力，它会永远滚下去。牛顿把这总结为**第一定律**：

> 物体在不受力或所受合力为零时，总保持静止或匀速直线运动状态。

物体保持原来运动状态的性质叫**惯性**。车刹车时，脚随车停下，上身由于惯性还要以原来的速度前进，于是向前冲。

- **质量是惯性大小的量度**：质量越大，越难改变它的运动状态。推动一辆空购物车很容易，推动一辆满载的卡车很难。
- 惯性不是力。不能说“受到惯性的作用”，只能说“由于惯性”。
- 惯性与速度无关。高速的车更难停下，是因为要改变的速度更多，而不是惯性更大。
- 力不是维持运动的原因，而是**改变运动状态的原因**。东西会停下，是因为有摩擦和空气阻力。

## 第二定律：F = m*a

力越大，速度变得越快；物体越重，速度越难改变。定量地说：

`F = m*a`

- F：物体所受的**合力**（所有力加起来的结果），单位牛顿（N）
- m：质量，单位 kg
- a：加速度，单位 m/s^2，**方向与合力方向相同**

1 N 就是让 1 kg 的物体产生 1 m/s^2 加速度的力，1 N = 1 kg·m/s^2。

自由下落时物体只受重力，加速度是 g，所以重力 `G = m*g`。1 kg 的物体重约 9.8 N。

**用法一：由力求运动。**一辆 20 kg 的购物车，你用 50 N 的力水平推它，地面阻力 10 N。合力 = 50 - 10 = 40 N，`a = 40 ÷ 20 = 2 m/s^2`。从静止推 3 s，速度 `v = a*t = 6 m/s`。

**用法二：由运动求力。**1000 kg 的汽车在 4 s 内从 20 m/s 刹停，`a = (0 - 20) ÷ 4 = -5 m/s^2`，需要的合力 `F = 1000 × (-5) = -5000 N`，负号表示与运动方向相反。

第二定律是一座桥：一端是力，一端是前几课的运动公式。

## 第三定律：作用力与反作用力

用手拍桌子，手也会疼：你对桌子施力，桌子同时对你施力。

> 两个物体之间的作用力和反作用力，大小相等、方向相反、在同一直线上，分别作用在两个物体上。

它们同时产生、同时消失，而且是同一种力。例子：

- 走路时脚向后蹬地，地面向前推脚，人才前进。在光滑的冰上蹬不着，就走不动。
- 划船时桨向后推水，水向前推船。
- 火箭向下喷出燃气，燃气向上推火箭，太空里没有空气也能加速。

<svg viewBox="0 0 600 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs>
<marker id="b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#3a7bd5"/></marker>
<marker id="r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d0453a"/></marker>
<marker id="o" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d08a1d"/></marker>
</defs>
<text x="160" y="28" text-anchor="middle" fill="#1d2a25">书放在桌上</text>
<rect x="110" y="120" width="100" height="40" fill="#2f8f5b" fill-opacity="0.25" stroke="#1d2a25" stroke-width="2"/>
<text x="160" y="145" text-anchor="middle" fill="#1d2a25">书</text>
<rect x="40" y="160" width="250" height="12" fill="#d08a1d" fill-opacity="0.35" stroke="#1d2a25" stroke-width="2"/>
<rect x="55" y="172" width="12" height="70" fill="#1d2a25"/>
<rect x="263" y="172" width="12" height="70" fill="#1d2a25"/>
<line x1="160" y1="166" x2="160" y2="222" stroke="#d08a1d" stroke-width="3" marker-end="url(#o)"/>
<text x="170" y="214" fill="#d08a1d">N′：书压桌面</text>
<text x="160" y="268" text-anchor="middle" fill="#d08a1d">（作用在桌子上）</text>
<line x1="330" y1="30" x2="330" y2="250" stroke="#1d2a25" stroke-dasharray="3,5"/>
<text x="460" y="28" text-anchor="middle" fill="#1d2a25">只画书受的力（受力图）</text>
<rect x="420" y="125" width="80" height="34" fill="#2f8f5b" fill-opacity="0.25" stroke="#1d2a25" stroke-width="2"/>
<line x1="460" y1="142" x2="460" y2="60" stroke="#3a7bd5" stroke-width="3" marker-end="url(#b)"/>
<line x1="460" y1="142" x2="460" y2="224" stroke="#d0453a" stroke-width="3" marker-end="url(#r)"/>
<text x="470" y="72" fill="#3a7bd5">N：桌面支持书</text>
<text x="470" y="206" fill="#d0453a">G = m*g</text>
<text x="470" y="226" fill="#d0453a">地球吸引书</text>
<text x="350" y="258" fill="#1d2a25">G 与 N：同在书上，是一对平衡力</text>
<text x="350" y="282" fill="#1d2a25">N 与 N′：书与桌之间，作用与反作用</text>
</svg>

**别把它和“平衡力”弄混。**书静止在桌上，受重力 G 和支持力 N，二者大小相等、方向相反，是一对**平衡力**，因为它们作用在**同一本书**上。N 的反作用力是书压桌面的力 N′，作用在桌子上；G 的反作用力是书吸引地球的力，作用在地球上。作用力和反作用力作用在不同物体上，永远不能相互抵消。

那么马拉车，车也拉马，两力相等，车为什么能动？因为判断车动不动，只看**车受的力**：马的拉力大于地面对车的阻力，车就加速。车拉马的力作用在马身上，与车的运动无关。

## 画受力图的步骤

用牛顿定律解题，第一步永远是画受力图：

1. **选对象、隔离出来**：只画你关心的那个物体，把周围的东西拿掉。
2. **先画重力** `m*g`，竖直向下，画在物体中心。
3. **再找接触**：每一个与它接触的物体（地面、绳子、手……）都可能对它施力。支持力垂直于接触面，绳的拉力沿着绳。摩擦力后面专门讲。
4. **只画“别人对它”的力**。每个力都要说得出施力物体，说不出的力（比如“冲力”“惯性力”）不存在。
5. **建坐标、列方程**：通常一个轴沿加速度方向，在每个方向写出“合力 = m*a”。

下面的例题用这几步分析电梯里的体重秤。

### 自测

1. 2 kg 的物体所受合力为 10 N，加速度多大？
2. 鸡蛋碰石头，鸡蛋破了。是石头对鸡蛋的力更大吗？
3. 汽车在平直公路上匀速行驶，所受合力是多少？

答案：1. a = 10 ÷ 2 = 5 m/s^2。2. 不是，两力大小相等；鸡蛋破是因为它能承受的力小。3. 合力为零，牵引力与阻力平衡。
""",
        "重力与摩擦力": """## 身边最常见的三种力

一个箱子放在地上，它受到三种最常见的力：地球的**重力**、地面的**支持力**，你推它时还有**摩擦力**。上一课学会了画受力图，这一课把这三种力逐一弄清楚。

## 重力

重力是地球对物体的吸引，大小 `G = m*g`，方向**竖直向下**，作用点可以看作在物体的重心。g ≈ 9.8 N/kg，与上一课的 9.8 m/s^2 是同一个数，单位写法不同而已。

**质量和重力不是一回事：**

- 质量 m 是物体所含物质的多少，也是惯性的量度，单位 kg，到哪里都不变。
- 重力是一个力，单位 N，随地点变化。月球表面的 g 约为地球的 1/6，60 kg 的宇航员在地球上重 588 N，在月球上只重约 98 N，质量仍是 60 kg。
- 体重秤显示的“千克”，其实是测出你压它的力，再除以 9.8 换算出来的。

## 支持力

书放在桌上，桌面被压得发生极微小的形变，它要恢复原状，就向上推书，这就是**支持力**（属于弹力）。方向**垂直于接触面**，指向被支持的物体。

支持力**不一定等于重力**：用手往下按书，支持力变大；用绳子往上提一点，支持力变小；在斜面上，支持力只等于重力的一部分（见后文）。它的大小要由受力平衡或 `F = m*a` 求出来。

## 摩擦力

### 滑动摩擦力

两个物体相对滑动时，接触面上阻碍相对滑动的力：

`f = μ*N`

- μ（读作“缪”）：动摩擦因数，没有单位，由两种材料和表面状况决定。木头与木头约 0.3，轮胎与干燥沥青约 0.7，冰刀与冰面约 0.02。
- N：**支持力**（压在接触面上的力），不是重力。
- 方向：与**相对滑动**的方向相反。
- 大小与接触面积基本无关，与速度也基本无关。

### 静摩擦力

用不大的力推一个重箱子，推不动，说明有一个力和你的推力抵消了，这就是**静摩擦力**。它出现在“想滑而没滑”的时候，特点是**要多少给多少**：你推 30 N，它就是 30 N；推 80 N，它就是 80 N。但它有上限，叫最大静摩擦力，约为 `μs*N`，μs 是静摩擦因数，通常比动摩擦因数略大。

**例：推箱子。**50 kg 的箱子放在水平地面上，μs = 0.4，μ = 0.3。支持力 N = 50 × 9.8 = 490 N。

- 最大静摩擦力 = 0.4 × 490 = 196 N。推力不超过 196 N，箱子不动，摩擦力等于推力。
- 一旦滑动，摩擦力变为 0.3 × 490 = 147 N。所以“推起来难，推着走容易”。
- 若一直用 196 N 推，滑动后 `a = (196 - 147) ÷ 50 = 0.98 m/s^2`。

<svg viewBox="0 0 540 280" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<line x1="60" y1="230" x2="510" y2="230" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#k)"/>
<line x1="60" y1="230" x2="60" y2="30" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#k)"/>
<line x1="60" y1="230" x2="334" y2="73" stroke="#3a7bd5" stroke-width="3"/>
<line x1="334" y1="73" x2="334" y2="112" stroke="#1d2a25" stroke-dasharray="4,3"/>
<line x1="334" y1="112" x2="490" y2="112" stroke="#d0453a" stroke-width="3"/>
<line x1="60" y1="73" x2="334" y2="73" stroke="#1d2a25" stroke-dasharray="2,4"/>
<line x1="60" y1="112" x2="334" y2="112" stroke="#1d2a25" stroke-dasharray="2,4"/>
<line x1="334" y1="112" x2="334" y2="230" stroke="#1d2a25" stroke-dasharray="2,4"/>
<text x="54" y="77" text-anchor="end" fill="#1d2a25">196</text>
<text x="54" y="116" text-anchor="end" fill="#1d2a25">147</text>
<text x="334" y="248" text-anchor="middle" fill="#1d2a25">196</text>
<text x="70" y="34" fill="#1d2a25">摩擦力 f /N</text>
<text x="440" y="252" fill="#1d2a25">推力 F /N</text>
<text x="140" y="196" fill="#3a7bd5">静摩擦：推多少，给多少</text>
<text x="350" y="64" fill="#1d2a25">最大静摩擦 196 N</text>
<text x="350" y="100" fill="#d0453a">滑动摩擦 μ*N = 147 N</text>
<text x="200" y="272" text-anchor="middle" fill="#1d2a25">箱子不动</text>
<text x="420" y="272" text-anchor="middle" fill="#1d2a25">箱子滑动</text>
</svg>

**摩擦力不一定是阻力。**走路时脚向后蹬，鞋底相对地面有向后滑的趋势，地面给脚的静摩擦力**向前**，正是它推人前进。传送带把箱子往上运，靠的也是静摩擦力。

## 斜面上的物体

斜面倾角为 θ。重力竖直向下，不沿斜面也不垂直斜面，所以把它分解成两个分力：

- 沿斜面向下：`m*g*sin(θ)`，它让物体有下滑的趋势；
- 垂直斜面向里：`m*g*cos(θ)`，它把物体压在斜面上。

<svg viewBox="0 0 560 320" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs>
<marker id="r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d0453a"/></marker>
<marker id="b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#3a7bd5"/></marker>
<marker id="g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#2f8f5b"/></marker>
<marker id="o" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d08a1d"/></marker>
</defs>
<polygon points="60,290 500,290 60,36" fill="#1d2a25" fill-opacity="0.06" stroke="#1d2a25" stroke-width="2"/>
<path d="M455,290 A45,45 0 0 1 461,268" fill="none" stroke="#1d2a25"/>
<text x="432" y="282" fill="#1d2a25">θ</text>
<polygon points="250.5,146 302.5,176 332.5,124 280.5,94" fill="#d08a1d" fill-opacity="0.25" stroke="#1d2a25" stroke-width="2"/>
<line x1="291.5" y1="135" x2="291.5" y2="235" stroke="#d0453a" stroke-width="3" marker-end="url(#r)"/>
<line x1="291.5" y1="135" x2="334.8" y2="160" stroke="#d08a1d" stroke-width="2.5" stroke-dasharray="6,3" marker-end="url(#o)"/>
<line x1="291.5" y1="135" x2="248.2" y2="210" stroke="#d08a1d" stroke-width="2.5" stroke-dasharray="6,3" marker-end="url(#o)"/>
<line x1="334.8" y1="160" x2="291.5" y2="235" stroke="#1d2a25" stroke-dasharray="2,3"/>
<line x1="248.2" y1="210" x2="291.5" y2="235" stroke="#1d2a25" stroke-dasharray="2,3"/>
<line x1="291.5" y1="135" x2="334.8" y2="60" stroke="#3a7bd5" stroke-width="3" marker-end="url(#b)"/>
<line x1="291.5" y1="135" x2="256.9" y2="115" stroke="#2f8f5b" stroke-width="3" marker-end="url(#g)"/>
<text x="300" y="256" fill="#d0453a">G = m*g</text>
<text x="344" y="172" fill="#d08a1d">m*g*sin(θ)</text>
<text x="150" y="226" fill="#d08a1d">m*g*cos(θ)</text>
<text x="342" y="58" fill="#3a7bd5">支持力 N = m*g*cos(θ)</text>
<text x="150" y="56" fill="#2f8f5b">摩擦力 f</text>
<text x="150" y="76" fill="#2f8f5b">沿斜面向上</text>
</svg>

垂直斜面方向物体不动，支持力与压向斜面的分力平衡：`N = m*g*cos(θ)`，比 m*g 小。沿斜面方向：

- **静止**：静摩擦力沿斜面向上，大小等于 `m*g*sin(θ)`。能静止的条件是 `m*g*sin(θ) ≤ μs*m*g*cos(θ)`，即 `tan(θ) ≤ μs`。与质量无关，坡越陡越容易滑。
- **下滑**：滑动摩擦力 `μ*m*g*cos(θ)` 沿斜面向上，加速度 `a = g*(sin(θ) - μ*cos(θ))`。

**例：滑梯。**倾角 30°，小孩与滑梯间 μ = 0.2。`a = 9.8 × (0.5 - 0.2 × 0.866) ≈ 3.2 m/s^2`。从顶端静止滑下 4 m，到底的速度 `v = sqrt(2 × 3.2 × 4) ≈ 5.1 m/s`。下面的例题看一个**不滑**的箱子。

## 常见错误

- 把 `f = μ*N` 用在静摩擦上。静摩擦力要按受力平衡算，μs*N 只是它的上限。
- 把 N 当成 m*g。斜面上、被按住或被提着时都不相等。
- 以为摩擦力总与运动方向相反。它反对的是**相对滑动**（或相对滑动的趋势）。

### 自测

1. 质量 60 kg 的人到了月球，质量和重力各是多少？
2. 用 30 N 的水平力推地上的箱子没推动，箱子受的摩擦力多大？
3. 物块在倾角 θ 的斜面上恰好匀速下滑，动摩擦因数是多少？

答案：1. 质量仍是 60 kg；重力约为地球上的 1/6，约 98 N。2. 30 N，静摩擦力与推力平衡。3. 匀速时合力为零，m*g*sin(θ) = μ*m*g*cos(θ)，μ = tan(θ)。
""",
        "圆周运动": """## 转圈的东西都在加速

旋转木马、洗衣机的滚筒、转弯的汽车、绕地球飞行的空间站，都在做圆周运动。如果转得很均匀，速度的**大小**一直不变，这叫**匀速圆周运动**。但速度是有方向的，而圆周上每一点的速度方向都不同，所以速度一直在变，物体一直有加速度。“匀速圆周运动”其实是变速运动，这是本课最重要的一句话。

## 描述转动快慢的量

- **周期 T**：转一圈用的时间，单位 s。**频率 f = 1/T**：每秒转几圈，单位 Hz。洗衣机标的“1200 转/分”就是每秒 20 圈，f = 20 Hz。
- **角速度 ω**（读作“欧米伽”）：半径每秒扫过的角度，`ω = Δφ / Δt`，单位 rad/s。
- **弧度（rad）**：圆心角所对的弧长除以半径。转一整圈是 2π rad（= 360°），1 rad 约 57.3°。所以 `ω = 2π/T = 2π*f`。
- **线速度 v**：沿圆周走过的弧长除以时间，单位 m/s。一圈走 2π*r，所以 `v = 2π*r/T = ω*r`。

同一个转盘上，所有点的 ω 相同；离圆心越远，r 越大，线速度越大。所以甩干时贴在滚筒壁上的衣服跑得最快。

线速度的方向总是沿着圆的**切线**。用绳子甩一个小球，绳子突然断了，小球会沿断开那一刻的切线方向飞出去，而不是沿半径向外飞。

## 向心加速度 v^2/r

<svg viewBox="0 0 600 310" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs>
<marker id="b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#3a7bd5"/></marker>
<marker id="r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d0453a"/></marker>
<marker id="g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#2f8f5b"/></marker>
</defs>
<circle cx="170" cy="160" r="110" fill="none" stroke="#1d2a25" stroke-width="2"/>
<circle cx="170" cy="160" r="3" fill="#1d2a25"/>
<text x="150" y="182" fill="#1d2a25">圆心</text>
<line x1="170" y1="160" x2="60" y2="160" stroke="#1d2a25" stroke-dasharray="4,3"/>
<text x="110" y="152" text-anchor="middle" fill="#1d2a25">r</text>
<circle cx="170" cy="50" r="7" fill="#d08a1d"/>
<circle cx="225" cy="64.7" r="7" fill="#d08a1d"/>
<line x1="170" y1="50" x2="260" y2="50" stroke="#3a7bd5" stroke-width="3" marker-end="url(#b)"/>
<line x1="225" y1="64.7" x2="303" y2="109.7" stroke="#3a7bd5" stroke-width="3" marker-end="url(#b)"/>
<line x1="170" y1="50" x2="170" y2="112" stroke="#d0453a" stroke-width="3" marker-end="url(#r)"/>
<line x1="225" y1="64.7" x2="195" y2="116.7" stroke="#d0453a" stroke-width="3" marker-end="url(#r)"/>
<text x="150" y="36" fill="#3a7bd5">vA</text>
<text x="308" y="118" fill="#3a7bd5">vB</text>
<text x="88" y="100" fill="#d0453a">a 指向圆心</text>
<circle cx="265.3" cy="215" r="7" fill="#d08a1d"/>
<line x1="265.3" y1="215" x2="221" y2="292" stroke="#2f8f5b" stroke-width="2.5" stroke-dasharray="6,4" marker-end="url(#g)"/>
<text x="16" y="296" fill="#2f8f5b">绳断后：沿切线飞出</text>
<text x="300" y="196" fill="#1d2a25">顺时针转动</text>
<line x1="380" y1="30" x2="380" y2="290" stroke="#1d2a25" stroke-dasharray="3,5"/>
<text x="490" y="40" text-anchor="middle" fill="#1d2a25">把 vA、vB 平移到同一起点</text>
<line x1="410" y1="110" x2="500" y2="110" stroke="#3a7bd5" stroke-width="3" marker-end="url(#b)"/>
<line x1="410" y1="110" x2="488" y2="155" stroke="#3a7bd5" stroke-width="3" marker-end="url(#b)"/>
<line x1="500" y1="110" x2="489" y2="152" stroke="#d0453a" stroke-width="3" marker-end="url(#r)"/>
<text x="504" y="104" fill="#3a7bd5">vA</text>
<text x="440" y="160" fill="#3a7bd5">vB</text>
<text x="500" y="140" fill="#d0453a">Δv</text>
<text x="490" y="210" text-anchor="middle" fill="#1d2a25">大小相同，方向不同</text>
<text x="490" y="234" text-anchor="middle" fill="#d0453a">速度的变化 Δv</text>
<text x="490" y="256" text-anchor="middle" fill="#d0453a">指向圆心</text>
</svg>

上图把相邻两个时刻的速度 vA、vB 平移到同一起点，它们一样长，只是转过了一个角度。从 vA 的箭头到 vB 的箭头，就是速度的变化 Δv，它指向圆心。所以匀速圆周运动的加速度**始终指向圆心**，叫**向心加速度**。

它有多大？速度矢量本身也在“转圈”：它的长度是 v，每秒转过的角度和半径一样，是 ω。一个长 v、角速度 ω 的箭头，箭头尖的移动速度是 `v*ω`（正如半径 r 的点线速度是 `ω*r`），这就是速度的变化率：

`a = v*ω = v^2/r = ω^2*r`

- 速度加倍，向心加速度变成 4 倍，所以弯道上车速影响特别大。
- 速度一样时，半径越小（弯越急），加速度越大。

**例：洗衣机甩干。**滚筒半径 0.25 m，每分钟 1200 转。f = 20 Hz，`ω = 2π × 20 ≈ 125.7 rad/s`，`v = ω*r ≈ 31.4 m/s`，`a = v^2/r ≈ 3950 m/s^2`，约为 g 的 400 倍。滚筒壁能推着衣服转圈，却拉不住水，水就从小孔沿切线甩了出去。

## 向心力从哪里来

由牛顿第二定律，产生向心加速度需要指向圆心的合力：

`F = m*v^2/r`

这个合力叫**向心力**。关键在于：**向心力不是一种新的力**，而是按效果起的名字。它总是由重力、弹力、摩擦力这些实实在在的力（或它们的合力）来提供。画受力图时不要另外画一个“向心力”。

- 绳子甩小球（链球）：绳的拉力提供。
- 汽车在水平路面转弯、转盘上的硬币：静摩擦力提供（下面的例题会算）。
- 汽车过拱桥顶：重力和支持力的合力提供。

<svg viewBox="0 0 520 230" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs>
<marker id="b2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#3a7bd5"/></marker>
<marker id="r2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d0453a"/></marker>
</defs>
<path d="M30,200 Q260,0 490,200" fill="none" stroke="#1d2a25" stroke-width="3"/>
<rect x="232" y="76" width="56" height="24" rx="5" fill="#d08a1d" fill-opacity="0.5" stroke="#1d2a25" stroke-width="2"/>
<line x1="260" y1="88" x2="260" y2="170" stroke="#d0453a" stroke-width="3" marker-end="url(#r2)"/>
<line x1="260" y1="88" x2="260" y2="40" stroke="#3a7bd5" stroke-width="3" marker-end="url(#b2)"/>
<text x="270" y="166" fill="#d0453a">重力 G = m*g</text>
<text x="270" y="42" fill="#3a7bd5">支持力 N（比 G 小）</text>
<text x="20" y="30" fill="#1d2a25">拱桥顶上：合力 G - N 向下，指向圆心</text>
<text x="20" y="52" fill="#1d2a25">m*g - N = m*v^2/r</text>
<text x="260" y="222" text-anchor="middle" fill="#1d2a25">圆心在桥面下方</text>
</svg>

过拱桥顶时，`m*g - N = m*v^2/r`，所以 `N = m*g - m*v^2/r`，车对桥的压力小于车重。1000 kg 的车以 10 m/s 通过半径 40 m 的桥顶，N = 1000 × (9.8 - 100 ÷ 40) = 7300 N。速度达到 `sqrt(g*r) ≈ 19.8 m/s` 时 N = 0，车就要“飞”起来了。

## 常见错误

- **以为有“离心力”把水甩出去。**站在地面上看，并没有向外的力；是向心力不够，水才沿切线离开圆周。
- **把向心力当成额外的一个力。**它就是那些真实力的合力。
- 角速度用“度每秒”或“转每分”代入公式。公式里的 ω 必须用 rad/s。

### 自测

1. 钟表分针的角速度是多少？
2. 半径不变，速度加倍，所需的向心力变为原来的几倍？
3. 用绳子甩动的小球在绳断的瞬间，会沿什么方向飞出？

答案：1. 分针 3600 s 转一圈，ω = 2π ÷ 3600 ≈ 1.75 × 10^-3 rad/s。2. 4 倍，因为 F = m*v^2/r。3. 沿那一刻圆的切线方向。
""",
        "万有引力": """## 苹果和月亮

苹果会掉到地上，月亮却挂在天上不掉下来。牛顿的想法是：拉苹果的力和拉月亮的力是**同一种力**。上一课说过，做圆周运动需要指向圆心的力；月亮绕地球转圈，这个力就是地球对它的引力。

牛顿还验算了一下。月亮离地心约 3.84 × 10^8 m，约为地球半径的 60 倍；它 27.3 天绕地球一圈，由圆周运动算出的向心加速度约 0.00272 m/s^2。如果引力与距离的平方成反比，月亮那里的加速度应是 9.8 ÷ 60^2 ≈ 0.00272 m/s^2，两个数完全对上。

## 万有引力定律

任何两个物体之间都有相互吸引的力：

`F = G*m1*m2 / r^2`

- m1、m2：两个物体的质量，单位 kg
- r：两者之间的距离，单位 m（球体从球心算起）
- G：引力常量，`G = 6.67 × 10^-11 N·m^2/kg^2`，一百多年后由卡文迪许用扭秤测出
- F：引力，单位 N，沿两者连线，互相吸引；两物体受的力大小相等（第三定律）

要点：

- **平方反比**：距离变为 2 倍，引力变为 1/4；距离变为 10 倍，引力变为 1/100。
- G 极小，所以普通物体之间的引力微不足道。两个 60 kg 的人相距 1 m，引力只有 `6.67 × 10^-11 × 60 × 60 ÷ 1^2 ≈ 2.4 × 10^-7 N`，比一粒灰尘的重量还小。只有地球、太阳这样巨大的质量，引力才显著。
- 地面上的重力就是地球的引力：`m*g = G*M*m/R^2`，所以 `g = G*M/R^2`。代入地球质量 M = 5.97 × 10^24 kg、半径 R = 6.37 × 10^6 m，得 g ≈ 9.8 m/s^2。离地心越远，g 越小。

## 卫星为什么不掉下来

牛顿设想：在高山顶上架一门大炮，水平发射炮弹。速度小，炮弹落在山脚；速度越大，落得越远。地球是圆的，炮弹飞得越远，地面就向下弯得越多。速度大到某个值时，炮弹下落的程度正好跟上地面弯下去的程度，它就永远落不到地面，绕地球转起来了。

<svg viewBox="0 0 540 400" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<circle cx="230" cy="215" r="145" fill="none" stroke="#2f8f5b" stroke-width="2.5" stroke-dasharray="8,5"/>
<circle cx="230" cy="215" r="110" fill="#3a7bd5" fill-opacity="0.15" stroke="#3a7bd5" stroke-width="2"/>
<text x="230" y="222" text-anchor="middle" font-size="16" fill="#1d2a25">地球</text>
<polygon points="210,107 230,70 250,107" fill="#1d2a25" fill-opacity="0.6"/>
<path d="M230,70 Q262,70 276.5,115.3" fill="none" stroke="#d0453a" stroke-width="2.5"/>
<path d="M230,70 Q305,70 320.1,151.9" fill="none" stroke="#d08a1d" stroke-width="2.5"/>
<path d="M230,70 C300,70 352,120 338.3,234.1" fill="none" stroke="#1d2a25" stroke-width="2.5"/>
<text x="30" y="40" fill="#1d2a25">高山顶上的“大炮”水平发射炮弹</text>
<text x="395" y="100" fill="#d0453a">速度小：落在近处</text>
<text x="395" y="130" fill="#d08a1d">速度大：落得更远</text>
<text x="395" y="160" fill="#1d2a25">再大：绕过一大段</text>
<text x="395" y="178" fill="#1d2a25">地面才落地</text>
<text x="395" y="300" fill="#2f8f5b">约 7.9 km/s：</text>
<text x="395" y="320" fill="#2f8f5b">永远落不到地面，</text>
<text x="395" y="340" fill="#2f8f5b">绕地球转圈（虚线）</text>
</svg>

算一个直观的数：以 7.9 km/s 水平飞行，1 秒内物体下落约 4.9 m（自由落体），同时前进 7.9 km。而地球表面在 7.9 km 的距离上，恰好也向下弯了约 4.9 m。所以**卫星一直在下落，只是一直落不到地面**。

用公式说：卫星做圆周运动，地球引力提供向心力，

`G*M*m / r^2 = m*v^2 / r`，得 `v = sqrt(G*M/r)`

r 是卫星到地心的距离。卫星的质量 m 约掉了：轨道上的速度与卫星本身多重无关。r 越大，所需的速度越小，所以**轨道越高，卫星飞得越慢**，绕一圈也越久。中国空间站在约 400 km 高处，r ≈ 6.77 × 10^6 m，`v = sqrt(3.99 × 10^14 ÷ 6.77 × 10^6) ≈ 7.7 km/s`，约 92 分钟绕地球一圈。地球同步卫星在约 36000 km 高处，速度只有约 3.1 km/s，一天转一圈，看起来停在天上不动。

## 第一宇宙速度

把轨道半径取成地球半径（贴着地面飞，忽略空气），就得到第一宇宙速度：

`v1 = sqrt(G*M/R) = sqrt(6.67 × 10^-11 × 5.97 × 10^24 ÷ 6.37 × 10^6) ≈ 7.9 × 10^3 m/s`

即约 7.9 km/s。它是航天器绕地球做圆周运动所需的**最小发射速度**，也是所有圆形轨道中**最大的运行速度**。下面的例题用 `m*g = m*v^2/R` 换一种方法估算它，结果相同。速度达到 11.2 km/s（第二宇宙速度）可以脱离地球，16.7 km/s（第三宇宙速度）可以飞出太阳系。

## 常见错误

- **以为空间站里没有重力。**400 km 高处 g 仍有约 8.7 m/s^2，是地面的 89%。宇航员“失重”，是因为他们和空间站一起在自由下落，彼此之间没有压力。
- **以为轨道越高速度越快。**恰好相反，`v = sqrt(G*M/r)`。
- r 从**地心**算起，不是离地面的高度。

### 自测

1. 两个物体之间的距离变为原来的 3 倍，引力变为原来的几分之几？
2. 两颗卫星在同一圆轨道上，一颗 1 吨，一颗 5 吨，谁的速度大？
3. 为什么说卫星“一直在下落”？

答案：1. 1/9。2. 一样大，轨道速度与卫星质量无关。3. 引力一直把它的速度方向往地心拉弯；它在下落，但水平速度足够大，地面以同样的弯曲程度“躲开”了它。
""",
        "功和功率": """## 物理学里的“做功”

搬着一箱书上楼，很累；站着提着同一箱书一动不动，手也很酸。日常说法里两件事都很“费劲”，但在物理学里，只有前一件**做了功**。物理学里的功要同时满足两个条件：**有力，并且物体在力的方向上移动了一段距离**。推墙推得满头大汗，墙没动，功是零。

从这一课开始进入“能量与动量”。功是联系力和能量的第一座桥。

## 功的定义

力 F 作用在物体上，物体发生位移 s，力与位移方向的夹角为 θ，则力做的功：

`W = F*s*cos(θ)`

- W：功，单位焦耳（J），1 J = 1 N·m，即 1 N 的力推动物体移动 1 m 所做的功
- F：力的大小，单位 N；s：位移的大小，单位 m
- `F*cos(θ)` 正是力**沿位移方向的分量**。垂直于位移的那部分力 `F*sin(θ)` 不做功

<svg viewBox="0 0 560 250" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs>
<marker id="k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker>
<marker id="b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#3a7bd5"/></marker>
<marker id="r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d0453a"/></marker>
<marker id="g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#2f8f5b"/></marker>
</defs>
<line x1="30" y1="180" x2="530" y2="180" stroke="#1d2a25" stroke-width="2"/>
<rect x="120" y="130" width="70" height="50" rx="6" fill="#d08a1d" fill-opacity="0.35" stroke="#1d2a25" stroke-width="2"/>
<rect x="380" y="130" width="70" height="50" rx="6" fill="none" stroke="#1d2a25" stroke-dasharray="5,4"/>
<line x1="190" y1="150" x2="200" y2="150" stroke="#1d2a25" stroke-width="2"/>
<line x1="200" y1="150" x2="255" y2="54.7" stroke="#1d2a25" stroke-width="3" marker-end="url(#k)"/>
<line x1="200" y1="150" x2="255" y2="150" stroke="#3a7bd5" stroke-width="3" marker-end="url(#b)"/>
<line x1="200" y1="150" x2="200" y2="56" stroke="#d0453a" stroke-width="3" marker-end="url(#r)"/>
<line x1="255" y1="54.7" x2="255" y2="150" stroke="#1d2a25" stroke-dasharray="3,3"/>
<line x1="200" y1="54.7" x2="255" y2="54.7" stroke="#1d2a25" stroke-dasharray="3,3"/>
<path d="M224,150 A24,24 0 0 0 212,129" fill="none" stroke="#1d2a25"/>
<text x="228" y="140" fill="#1d2a25">θ</text>
<text x="262" y="56" fill="#1d2a25">拉力 F</text>
<text x="264" y="125" fill="#3a7bd5">F*cos(θ)：沿位移方向，做功</text>
<text x="30" y="80" fill="#d0453a">F*sin(θ)：垂直位移，</text>
<text x="30" y="100" fill="#d0453a">不做功</text>
<line x1="120" y1="212" x2="380" y2="212" stroke="#2f8f5b" stroke-width="3" marker-end="url(#g)"/>
<text x="250" y="236" text-anchor="middle" fill="#2f8f5b">位移 s</text>
</svg>

**例：拉行李箱。**用 50 N 的力斜向上拉行李箱，拉力与水平方向成 60°，箱子沿水平地面前进 100 m。拉力做的功 `W = 50 × 100 × cos(60°) = 50 × 100 × 0.5 = 2500 J`。拉力有一半“浪费”在向上提箱子上了，那部分不做功。

## 正功、负功与零功

cos(θ) 可正可负，所以功有正负：

- **θ < 90°，正功**：力帮助物体运动。如推车前进的推力、下落物体受的重力。
- **θ = 90°，不做功**：力与运动方向垂直。如水平运动时的支持力；匀速圆周运动中指向圆心的力，它只改变速度方向，不改变速度大小。
- **θ > 90°，负功**：力阻碍物体运动。如刹车时的摩擦力、上抛物体受的重力。某力做负功，也常说成物体“克服这个力做功”：重力对上升的物体做 -100 J 的功，就是物体克服重力做了 100 J 的功。

功只有大小和正负，没有方向，是**标量**。几个力同时作用时，**总功**等于各个力做功的代数和，也等于合力做的功。

## 变力做功：图线下的面积

功是力在位移方向上的**累积**。力不变时就是“力 × 位移”；力在变化时，把位移切成许多小段，每一小段内力近似不变，功 ≈ F × Δx，再加起来。在“力-位移”图上，这正是图线下的**面积**，和上一章“v-t 图的面积是位移”是同一个道理。

<svg viewBox="0 0 520 240" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="k2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<path d="M60,200 L60,150 C160,60 260,60 440,120 L440,200 Z" fill="#2f8f5b" fill-opacity="0.18"/>
<rect x="185" y="84" width="20" height="116" fill="#3a7bd5" fill-opacity="0.35" stroke="#3a7bd5"/>
<path d="M60,150 C160,60 260,60 440,120" fill="none" stroke="#1d2a25" stroke-width="3"/>
<line x1="60" y1="200" x2="490" y2="200" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#k2)"/>
<line x1="60" y1="200" x2="60" y2="30" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#k2)"/>
<text x="70" y="34" fill="#1d2a25">沿位移方向的力 F /N</text>
<text x="488" y="222" text-anchor="end" fill="#1d2a25">位移 x /m</text>
<text x="320" y="172" text-anchor="middle" fill="#2f8f5b">总面积 = 力做的功 W</text>
<text x="195" y="222" text-anchor="middle" fill="#3a7bd5">一小段：F*Δx</text>
</svg>

## 功率：做功的快慢

两台起重机都把同样的货物吊到同样的高度，做的功相同，但一台用 10 s，一台用 1 min，前者“更厉害”。描述做功快慢的量叫**功率**：

`P = W / t`

- P：功率，单位瓦特（W），1 W = 1 J/s
- 常用千瓦（kW）。电费按“度”计，1 度 = 1 kW·h = 1000 W × 3600 s = 3.6 × 10^6 J
- 老单位“马力”：1 马力约 735 W

**例：起重机。**把 500 kg 的货物匀速吊高 12 m，用时 20 s。匀速时拉力等于重力 500 × 9.8 = 4900 N，做功 `W = 4900 × 12 = 58800 J`，功率 `P = 58800 ÷ 20 = 2940 W`，约 2.9 kW。

物体以速度 v 运动、力 F 沿运动方向时，瞬时功率 `P = F*v`（由 W = F*s，两边除以时间得到）。汽车发动机的功率有上限，所以爬坡需要大牵引力时要换低速挡：P 一定，v 小了 F 才能大。例如 60 kW 的汽车以 30 m/s 匀速行驶，牵引力 F = 60000 ÷ 30 = 2000 N，正好等于它受到的阻力。

## 常见错误

- 有力不一定做功：力的方向上没有位移就不做功。
- 把 s 当成路程。功里的 s 是**力作用点的位移**；力与位移不同向时还要乘 cos(θ)。
- 功多不等于功率大，还要看用了多少时间。下面的例题用爬楼梯把两者对比一下。

### 自测

1. 提着 10 kg 的水桶沿水平路面走 50 m，手的提力做了多少功？
2. 用 300 N 的力沿运动方向推着车以 2 m/s 匀速前进，推力的功率是多少？
3. 1 度电相当于多少焦耳？

答案：1. 0，提力竖直向上，位移水平，二者垂直。2. P = F*v = 300 × 2 = 600 W。3. 3.6 × 10^6 J。
""",
        "动能与势能": """## 能量：做功的本领

挥动的锤子能把钉子砸进木头；打桩机把重锤升高，松开后重锤落下就能把桩打进地里；压紧的弹簧一松手就能把小球弹出去。它们都能**做功**。一个物体能够做功，就说它具有**能量**。能量的单位和功一样，也是焦耳（J）。

上一课讲了功，这一课讲三种机械能：运动物体的**动能**、被举高物体的**重力势能**、发生形变物体的**弹性势能**，以及把功和速度联系起来的**动能定理**。

## 动能 m*v^2/2

一个质量 m 的物体，在恒定合力 F 的作用下移动距离 x，速度从 v0 变为 v。合力做的功 `W = F*x = m*a*x`。由匀变速运动的公式 `v^2 - v0^2 = 2*a*x`，得 `a*x = (v^2 - v0^2)/2`，所以：

`W = m*v^2/2 - m*v0^2/2`

右边出现了一个只和质量、速度有关的量，我们把它叫做**动能**：

`Ek = m*v^2/2`

- m：质量，kg；v：速度大小，m/s；Ek：动能，J
- 动能没有方向，永远不是负数
- 动能与速度的**平方**成正比：速度变为 2 倍，动能变为 4 倍

比一比：一颗 10 g 的子弹以 800 m/s 飞行，动能 `0.01 × 800^2 ÷ 2 = 3200 J`；一个 60 kg 的人以 5 m/s 奔跑，动能 `60 × 5^2 ÷ 2 = 750 J`。子弹轻得多，动能却是奔跑者的 4 倍多，因为速度平方的作用很大。

## 动能定理

上面的推导写成一句话，就是**动能定理**：

`W合 = Ek2 - Ek1`

**合力**对物体做的功（即所有力做功的总和），等于物体动能的变化。

- 合力做正功，动能增加，物体变快；做负功，动能减少，物体变慢；不做功（如匀速圆周运动），动能不变。
- 虽然是用恒力和直线运动推出来的，但它对变力、曲线运动同样成立，因为任何运动都可以切成许多小段，每段都成立。
- 它的好处是不必管中间过程的细节，只看开头和结尾。

**例：刹车距离。**汽车以 20 m/s 行驶，紧急刹车时车轮抱死，路面摩擦因数 0.7。只有摩擦力做功（负功），`-μ*m*g*x = 0 - m*v^2/2`，质量约掉：`x = v^2 / (2*μ*g) = 400 ÷ (2 × 0.7 × 9.8) ≈ 29 m`。车速加倍，刹车距离变成 4 倍。

## 重力势能 m*g*h

把质量 m 的物体举高 h，要克服重力做功 `m*g*h`。这部分功没有消失，而是“储存”在了物体和地球组成的系统里，物体落下时重力会把它“还”回来。这就是**重力势能**：

`Ep = m*g*h`

- h：物体相对于某个**参考平面**的高度，单位 m。参考平面可以任选（地面、桌面……），选的不同，势能的数值不同，但两个位置之间的势能**差**不变。物理上有意义的只是这个差。
- 物体在参考平面以下，h 为负，势能也为负。
- 重力做的功等于重力势能的**减少量**：`W重 = Ep1 - Ep2`。物体下降，重力做正功，势能减少；上升则相反。

<svg viewBox="0 0 600 270" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<line x1="20" y1="220" x2="300" y2="220" stroke="#1d2a25" stroke-width="2"/>
<line x1="20" y1="70" x2="80" y2="70" stroke="#1d2a25" stroke-width="2"/>
<circle cx="70" cy="62" r="8" fill="#d08a1d"/>
<line x1="70" y1="72" x2="70" y2="218" stroke="#d0453a" stroke-width="2.5"/>
<line x1="72" y1="72" x2="270" y2="218" stroke="#3a7bd5" stroke-width="2.5"/>
<polyline points="74,72 104,72 104,102 134,102 134,132 164,132 164,162 194,162 194,192 224,192 224,218" fill="none" stroke="#2f8f5b" stroke-width="2.5"/>
<line x1="34" y1="72" x2="34" y2="218" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="28" y1="72" x2="40" y2="72" stroke="#1d2a25"/>
<line x1="28" y1="218" x2="40" y2="218" stroke="#1d2a25"/>
<text x="26" y="150" text-anchor="end" fill="#1d2a25">h</text>
<text x="160" y="36" text-anchor="middle" fill="#1d2a25">竖直落下、走斜坡、下台阶</text>
<text x="160" y="250" text-anchor="middle" fill="#1d2a25">重力做功都是 m*g*h，与路径无关</text>
<line x1="340" y1="220" x2="580" y2="220" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#k)"/>
<line x1="350" y1="230" x2="350" y2="40" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#k)"/>
<polygon points="350,220 530,220 530,100" fill="#3a7bd5" fill-opacity="0.2"/>
<line x1="350" y1="220" x2="545" y2="90" stroke="#3a7bd5" stroke-width="3"/>
<line x1="530" y1="100" x2="530" y2="220" stroke="#1d2a25" stroke-dasharray="3,3"/>
<text x="360" y="46" fill="#1d2a25">弹簧的弹力 F /N</text>
<text x="596" y="242" text-anchor="end" fill="#1d2a25">形变量</text>
<text x="530" y="238" text-anchor="middle" fill="#1d2a25">x</text>
<text x="478" y="122" text-anchor="end" fill="#3a7bd5">F = k*x</text>
<text x="470" y="200" text-anchor="middle" fill="#3a7bd5">面积 = k*x^2/2</text>
<text x="465" y="266" text-anchor="middle" fill="#1d2a25">拉伸弹簧做的功 = 弹性势能</text>
</svg>

重力做功**只与起点和终点的高度差有关，与路径无关**。坐电梯还是走楼梯，从一楼到十楼，克服重力做的功一样多。正因为这样，才能定义“位置决定的能量”，也就是势能。

**例：**2 kg 的书放在 1.5 m 高的书架上。以地面为参考平面，`Ep = 2 × 9.8 × 1.5 = 29.4 J`；以 0.8 m 高的桌面为参考平面，`Ep = 2 × 9.8 × 0.7 = 13.72 J`。两个数不同，但书掉到地上时重力做的功都是 29.4 J。

## 弹性势能 k*x^2/2

拉伸或压缩弹簧，弹簧的弹力与形变量成正比（胡克定律）：`F = k*x`，k 是劲度系数，单位 N/m，弹簧越“硬” k 越大；x 是伸长或压缩的长度，m。

拉伸的过程中力在不断增大，用上一课“力-位移图线下的面积就是功”：图线是过原点的直线，面积是三角形 `x × k*x / 2`。这份功储存为**弹性势能**：

`Ep弹 = k*x^2/2`

例如 k = 200 N/m 的弹簧压缩 0.1 m，储存 `200 × 0.1^2 ÷ 2 = 1 J`。弓、跳板、蹦床、机械表的发条，都把能量存成弹性势能。

## 常见错误

- 动能定理里的 W 是**合力**的功（所有力做功之和），不是某一个力的功。
- 重力势能的数值取决于参考平面，不要忘了说明以哪里为零。
- 速度加倍，动能是 4 倍，不是 2 倍。

下面的例题用动能定理求汽车加速时的平均合力。

### 自测

1. 2 kg 的物体以 3 m/s 运动，动能是多少？
2. 合力对物体做了 -50 J 的功，物体的动能怎样变化？
3. 同一物体从同一高度 h 分别沿光滑斜面滑下和竖直落下，重力做的功一样吗？

答案：1. Ek = 2 × 3^2 ÷ 2 = 9 J。2. 动能减少 50 J。3. 一样，都是 m*g*h，重力做功与路径无关。
""",
        "机械能守恒": """## 荡秋千里的能量交换

荡秋千时，到最高点那一瞬间人几乎停住了，然后越荡越快，到最低点速度最大，再往上又慢下来。高度和速度此消彼长，好像在互相“兑换”。上一课学了动能、重力势能和弹性势能，这一课说明：在一定条件下，它们的**总和保持不变**。

## 机械能守恒定律

动能与势能（重力势能、弹性势能）之和叫**机械能**：`E = Ek + Ep`。

> 只有重力或弹力做功时，物体的动能和势能互相转化，机械能的总量保持不变。

写成式子：`Ek1 + Ep1 = Ek2 + Ep2`，即 `m*v1^2/2 + m*g*h1 = m*v2^2/2 + m*g*h2`。

它从动能定理来：只有重力做功时，重力做的功一方面等于动能的增加，另一方面等于重力势能的减少，所以动能增加多少，势能就减少多少，总和不变。

**条件要看准**：“只有重力或弹力做功”，并不是“只受重力”。物体还可以受别的力，只要那些力**不做功**。例如单摆的绳子拉力、过山车轨道的支持力，都始终与运动方向垂直，不做功，机械能仍然守恒。

## 过山车

<svg viewBox="0 0 600 380" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<line x1="20" y1="248" x2="580" y2="248" stroke="#1d2a25" stroke-width="1"/>
<path d="M30,60 L60,60 C120,60 170,240 250,240 C320,240 370,150 430,150 C480,150 520,240 580,240" fill="none" stroke="#1d2a25" stroke-width="3"/>
<line x1="20" y1="60" x2="580" y2="60" stroke="#2f8f5b" stroke-dasharray="6,5"/>
<text x="300" y="50" text-anchor="middle" fill="#2f8f5b">没有摩擦时，机械能总量对应的高度</text>
<circle cx="60" cy="52" r="8" fill="#d08a1d"/>
<circle cx="250" cy="232" r="8" fill="#d08a1d"/>
<circle cx="430" cy="142" r="8" fill="#d08a1d"/>
<text x="60" y="86" text-anchor="middle" fill="#1d2a25">A 最高点</text>
<text x="250" y="270" text-anchor="middle" fill="#1d2a25">B 最低点</text>
<text x="430" y="132" text-anchor="middle" fill="#1d2a25">C 一半高</text>
<line x1="20" y1="350" x2="580" y2="350" stroke="#1d2a25"/>
<rect x="36" y="290" width="22" height="60" fill="#3a7bd5"/>
<rect x="62" y="349" width="22" height="1" fill="#d0453a"/>
<rect x="226" y="349" width="22" height="1" fill="#3a7bd5"/>
<rect x="252" y="290" width="22" height="60" fill="#d0453a"/>
<rect x="406" y="320" width="22" height="30" fill="#3a7bd5"/>
<rect x="432" y="320" width="22" height="30" fill="#d0453a"/>
<text x="60" y="370" text-anchor="middle" fill="#1d2a25">A</text>
<text x="250" y="370" text-anchor="middle" fill="#1d2a25">B</text>
<text x="430" y="370" text-anchor="middle" fill="#1d2a25">C</text>
<rect x="490" y="280" width="14" height="14" fill="#3a7bd5"/>
<text x="510" y="292" fill="#1d2a25">势能</text>
<rect x="490" y="304" width="14" height="14" fill="#d0453a"/>
<text x="510" y="316" fill="#1d2a25">动能</text>
<text x="140" y="300" fill="#1d2a25">两条柱子加起来</text>
<text x="140" y="320" fill="#1d2a25">始终一样高</text>
</svg>

过山车从最高点 A 由静止出发，以最低点 B 所在高度为参考平面：在 A，全是势能；冲到 B，势能全部变成动能，速度最大；爬上一半高度的 C，势能和动能各占一半。只要没有摩擦，它到哪里的速度只由“比起点低了多少”决定：`v = sqrt(2*g*Δh)`，与轨道弯成什么形状无关。这就是用能量解题的威力：不需要知道每一段的加速度。

**过山车的圆环**要多高才能安全通过？设圆环半径为 R。在环的顶端，车要不掉下来，重力不能超过所需的向心力：`m*g ≤ m*v^2/R`，即 `v^2 ≥ g*R`。从高 h 处由静止出发，到环顶（高 2R）时，由机械能守恒：`m*g*h = m*g*2R + m*v^2/2`。代入 `v^2 = g*R`，得 `h = 2.5R`。所以出发点至少要比环底高出 2.5 倍半径。R = 10 m 的圆环，起点至少高 25 m。

## 单摆

<svg viewBox="0 0 520 250" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<line x1="150" y1="30" x2="250" y2="30" stroke="#1d2a25" stroke-width="3"/>
<path d="M84.3,167.9 A180,180 0 0 0 315.7,167.9" fill="none" stroke="#1d2a25" stroke-dasharray="3,4"/>
<line x1="200" y1="30" x2="84.3" y2="167.9" stroke="#1d2a25" stroke-width="1.5" stroke-dasharray="5,4"/>
<line x1="200" y1="30" x2="200" y2="210" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="200" y1="30" x2="315.7" y2="167.9" stroke="#1d2a25" stroke-width="1.5" stroke-dasharray="5,4"/>
<circle cx="84.3" cy="167.9" r="10" fill="#3a7bd5"/>
<circle cx="200" cy="210" r="10" fill="#d0453a"/>
<circle cx="315.7" cy="167.9" r="10" fill="#3a7bd5"/>
<line x1="96" y1="167.9" x2="186" y2="167.9" stroke="#1d2a25" stroke-dasharray="2,3"/>
<text x="176" y="194" text-anchor="end" fill="#1d2a25">h</text>
<line x1="180" y1="168" x2="180" y2="210" stroke="#1d2a25"/>
<text x="20" y="204" fill="#3a7bd5">最高点：速度为 0</text>
<text x="20" y="224" fill="#3a7bd5">势能最大</text>
<text x="200" y="240" text-anchor="middle" fill="#d0453a">最低点：速度最大，动能最大</text>
<text x="335" y="150" fill="#1d2a25">没有阻力时，</text>
<text x="335" y="170" fill="#1d2a25">两边摆到同样高</text>
<text x="335" y="190" fill="#1d2a25">绳的拉力不做功</text>
</svg>

**例：**摆长 1 m 的单摆，从偏离竖直方向 60° 处由静止释放。最低点比释放点低 `h = 1 - 1 × cos(60°) = 0.5 m`。由 `m*g*h = m*v^2/2`：`v = sqrt(2 × 9.8 × 0.5) ≈ 3.1 m/s`。小球的质量又一次约掉了。

## 有摩擦时，能量去了哪里

现实中秋千不推就会越荡越低，皮球每次弹起都比上次矮。比如皮球从 1 m 高落下只弹回 0.8 m，每次都有 20% 的机械能“不见了”。

它们并没有消失，而是通过摩擦、空气阻力、形变，变成了**内能**（物体内部分子运动的能量，表现为温度升高），还有一部分变成声音。刹车后摸一摸刹车盘会烫手，就是汽车的动能变成了内能。

- 有摩擦等阻力做功时，**机械能不守恒**，减少的机械能等于克服阻力做的功。
- 但把内能、声能等都算进去，**能量的总量守恒**。能量只会从一种形式转化成另一种形式，从一个物体转移到另一个物体，不会凭空产生，也不会凭空消失。这是整个物理学最基本的定律之一。

电动汽车的“动能回收”，就是刹车时用电机把动能变回电能存起来，而不是全部变成刹车片的热量。

下面的例题算一算真实过山车有多少机械能变成了内能。

### 自测

1. 从 5 m 高处由静止滑下光滑的滑梯，到底端时速度多大？（g 取 9.8 m/s^2）
2. 单摆摆到最高点时，动能是多少？
3. 皮球从 2 m 高处落下，弹起 1.5 m，损失了百分之几的机械能？到哪里去了？

答案：1. v = sqrt(2 × 9.8 × 5) ≈ 9.9 m/s。2. 0，速度为零，势能最大。3. 势能与高度成正比，损失 (2 - 1.5) ÷ 2 = 25%，变成了内能和声音。
""",
        "动量与碰撞": """## 同样的速度，不同的“冲劲”

一个乒乓球和一个铅球以同样的速度飞过来，你更愿意接哪个？一辆自行车和一辆卡车以同样的速度驶来，哪个更难停下？显然，运动的“冲劲”不只与速度有关，还与质量有关。

## 动量：质量乘以速度

`p = m*v`

- p：动量，单位 kg·m/s
- m：质量，kg；v：速度，m/s
- 动量**有方向**，与速度方向相同。在一条直线上规定正方向后，用正负号表示方向。

一个 50 kg 的人以 2 m/s 跑步，动量 100 kg·m/s；一颗 10 g 的子弹以 400 m/s 飞行，动量只有 4 kg·m/s。注意它和动能 `m*v^2/2` 不同：动量与速度成正比、有方向；动能与速度平方成正比、没有方向。

## 冲量改变动量

由牛顿第二定律 `F = m*a = m*Δv/Δt`，两边乘以 Δt：

`F*Δt = m*Δv = Δp`

左边的 `F*Δt` 叫**冲量**，单位 N·s（与 kg·m/s 相同），方向与力相同。这条关系叫**动量定理**：物体所受合力的冲量，等于它动量的变化。

它告诉我们：**同样的动量变化，作用时间越长，力越小。**

**例：**一个 60 g 的鸡蛋以 5 m/s 落下，要让它停住，动量变化都是 `0.06 × 5 = 0.3 kg·m/s`。落在硬地面上，约 0.002 s 停下，平均冲击力约 `0.3 ÷ 0.002 = 150 N`，蛋必碎；落在厚软垫上，约 0.1 s 停下，冲击力只有约 `0.3 ÷ 0.1 = 3 N`，就可能完好。（这里没算鸡蛋自身约 0.6 N 的重力。）

汽车安全气囊、跳远的沙坑、跳下时屈膝、快递的泡沫填充，都是延长作用时间来减小冲击力。反过来，钉锤、冲压机则让作用时间极短，得到很大的力。

## 动量守恒

两个物体相互作用时，由牛顿第三定律，它们彼此的作用力大小相等、方向相反、作用时间相同，所以给对方的冲量也大小相等、方向相反：一个增加多少动量，另一个就减少多少。于是：

> 一个系统不受外力，或所受外力的合力为零时，系统的总动量保持不变。

常用的几种情况：

- 光滑水平面上的物体相撞：竖直方向重力与支持力平衡，水平方向没有外力。
- 碰撞、爆炸这类极短的过程：内力极大，外力（如摩擦力）相比之下可以忽略，碰撞前后瞬间动量近似守恒。
- 只在某一个方向上不受外力：这个方向上的动量守恒。

**反冲**就是动量守恒：站在光滑冰面上的两人互相一推，原来总动量为零，推开后仍为零，两人向相反方向滑开，质量小的速度大。枪的后坐、火箭喷气前进，都是同一道理。

## 碰撞：动量总守恒，动能不一定

<svg viewBox="0 0 600 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs>
<marker id="b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#3a7bd5"/></marker>
<marker id="o" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d08a1d"/></marker>
<marker id="k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker>
</defs>
<text x="20" y="26" fill="#1d2a25" font-size="15">弹性碰撞：两个相同的台球正碰</text>
<text x="150" y="52" text-anchor="middle" fill="#1d2a25">碰前</text>
<text x="450" y="52" text-anchor="middle" fill="#1d2a25">碰后</text>
<circle cx="70" cy="90" r="16" fill="#3a7bd5"/>
<line x1="90" y1="90" x2="140" y2="90" stroke="#3a7bd5" stroke-width="3" marker-end="url(#b)"/>
<text x="70" y="128" text-anchor="middle" fill="#3a7bd5">A：2 m/s</text>
<circle cx="220" cy="90" r="16" fill="#d08a1d"/>
<text x="220" y="128" text-anchor="middle" fill="#d08a1d">B：静止</text>
<line x1="275" y1="90" x2="325" y2="90" stroke="#1d2a25" stroke-width="2" marker-end="url(#k)"/>
<circle cx="380" cy="90" r="16" fill="#3a7bd5"/>
<text x="380" y="128" text-anchor="middle" fill="#3a7bd5">A：静止</text>
<circle cx="480" cy="90" r="16" fill="#d08a1d"/>
<line x1="500" y1="90" x2="550" y2="90" stroke="#d08a1d" stroke-width="3" marker-end="url(#o)"/>
<text x="480" y="128" text-anchor="middle" fill="#d08a1d">B：2 m/s</text>
<line x1="20" y1="150" x2="580" y2="150" stroke="#1d2a25" stroke-dasharray="3,5"/>
<text x="20" y="180" fill="#1d2a25" font-size="15">完全非弹性碰撞：子弹嵌入木块（光滑冰面）</text>
<rect x="40" y="228" width="22" height="8" fill="#1d2a25"/>
<line x1="68" y1="232" x2="120" y2="232" stroke="#1d2a25" stroke-width="3" marker-end="url(#k)"/>
<text x="40" y="270" fill="#1d2a25">10 g，400 m/s</text>
<rect x="160" y="208" width="70" height="48" fill="#d08a1d" fill-opacity="0.4" stroke="#1d2a25" stroke-width="2"/>
<text x="195" y="282" text-anchor="middle" fill="#1d2a25">2 kg，静止</text>
<line x1="275" y1="232" x2="325" y2="232" stroke="#1d2a25" stroke-width="2" marker-end="url(#k)"/>
<rect x="400" y="208" width="70" height="48" fill="#d08a1d" fill-opacity="0.4" stroke="#1d2a25" stroke-width="2"/>
<rect x="404" y="228" width="16" height="8" fill="#1d2a25"/>
<line x1="476" y1="232" x2="526" y2="232" stroke="#d08a1d" stroke-width="3" marker-end="url(#o)"/>
<text x="470" y="282" text-anchor="middle" fill="#1d2a25">一起以约 1.99 m/s 运动</text>
<text x="300" y="318" text-anchor="middle" fill="#d0453a">动能从 800 J 剩下约 4 J，其余变成内能和形变</text>
</svg>

碰撞时动量总是守恒的，区别在于动能：

- **弹性碰撞**：碰后动能也不减少。钢球、台球的碰撞接近这种情况。
- **非弹性碰撞**：一部分动能变成了内能（发热）、声音和形变。日常的碰撞大多如此。
- **完全非弹性碰撞**：碰后两物体粘在一起，以共同速度运动，动能损失最多。

**算一例弹性碰撞：**质量都是 m 的两个台球，A 以 2 m/s 正面撞上静止的 B。设碰后速度为 vA、vB：

- 动量守恒：`m × 2 = m*vA + m*vB`，即 `vA + vB = 2`
- 动能守恒：`m × 2^2/2 = m*vA^2/2 + m*vB^2/2`，即 `vA^2 + vB^2 = 4`

把第一式平方得 `vA^2 + 2*vA*vB + vB^2 = 4`，减去第二式得 `vA*vB = 0`。vB 不可能为 0（A 不能穿过 B），所以 **vA = 0，vB = 2 m/s**：两球交换速度。打台球时母球撞正后停住、目标球飞走，就是这个原因。

**算一例非弹性碰撞：**10 g 的子弹以 400 m/s 射入静止在光滑冰面上的 2 kg 木块并留在里面。

- 动量守恒：`0.01 × 400 = (0.01 + 2) × v`，`v = 4 ÷ 2.01 ≈ 1.99 m/s`
- 碰前动能：`0.01 × 400^2 ÷ 2 = 800 J`；碰后：`2.01 × 1.99^2 ÷ 2 ≈ 4 J`

99% 以上的动能变成了木块和子弹的内能（发热）以及木块的形变。动量一点没少，动能却几乎全没了：**动量守恒和机械能守恒是两回事**，前者在碰撞中总成立，后者要看碰撞类型。

下面的例题用两辆小车，把粘在一起和弹性碰撞两种情况放在一起比较。

## 常见错误

- 忘了动量的方向：反向运动的速度要代负值。
- 以为碰撞中动能也守恒。只有弹性碰撞才守恒。
- 有明显外力（比如持续的摩擦力）作用很长时间时，不能用动量守恒。

### 自测

1. 50 kg 的人以 2 m/s 奔跑，动量是多少？
2. 光滑冰面上，静止的 60 kg 的人和 40 kg 的人互推，60 kg 的人以 1 m/s 后退，40 kg 的人速度多大？
3. 跳远时落在沙坑里为什么不疼？

答案：1. 100 kg·m/s。2. 总动量为零：60 × 1 = 40 × v，v = 1.5 m/s，方向相反。3. 沙子让人减速的时间变长，动量变化相同，冲击力就小了。
""",
        "转动": """## 推门的学问

推门时，你会推离门轴最远的门把手那一侧。试试在靠近门轴的地方推，同样的门要费好几倍的力气。拧螺丝用长扳手，跷跷板上轻的小孩坐得远一点就能和大人平衡。这些都说明：让物体**转动**，不仅要看力多大，还要看力作用在哪里。

前面我们研究的物体都可以看成一个点。这一课研究会转动的物体，比如车轮、风扇、陀螺，它们有大小，每一部分都绕着同一根转轴做圆周运动。

## 描述转动：三个“角”量

- **角位移 θ**：物体转过的角度，单位 rad（弧度），转一圈是 2π rad。
- **角速度 ω**：`ω = Δθ / Δt`，单位 rad/s。圆周运动那一课已经用过它，转动物体上每一点的 ω 都相同。
- **角加速度 α**（读作“阿尔法”）：角速度的变化率，`α = Δω / Δt`，单位 rad/s^2。

它们和直线运动的位移、速度、加速度一一对应，公式也一样。例如角加速度不变时，`ω = ω0 + α*t`。转动物体上离轴 r 处的点，线速度 `v = ω*r`。

## 力矩：让物体转起来的原因

<svg viewBox="0 0 560 230" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d0453a"/></marker></defs>
<rect x="74" y="164" width="310" height="12" rx="4" fill="#d08a1d" fill-opacity="0.4" stroke="#1d2a25" stroke-width="2"/>
<circle cx="80" cy="170" r="7" fill="#1d2a25"/>
<text x="80" y="204" text-anchor="middle" fill="#1d2a25">转轴 O</text>
<line x1="380" y1="170" x2="290" y2="14" stroke="#d0453a" stroke-dasharray="4,4"/>
<line x1="380" y1="170" x2="330" y2="83.4" stroke="#d0453a" stroke-width="3.5" marker-end="url(#r)"/>
<text x="350" y="100" fill="#d0453a">F</text>
<line x1="80" y1="170" x2="305" y2="40.1" stroke="#2f8f5b" stroke-width="2.5" stroke-dasharray="6,4"/>
<polyline points="296.3,45.1 291.3,36.4 300,31.4" fill="none" stroke="#1d2a25"/>
<text x="20" y="40" fill="#2f8f5b">力臂 d</text>
<text x="20" y="62" fill="#2f8f5b">（轴到力的作用线的垂直距离）</text>
<text x="400" y="150" fill="#1d2a25">力矩 M = F*d</text>
<text x="400" y="200" fill="#1d2a25">作用点离轴越远、</text>
<text x="400" y="220" fill="#1d2a25">力越垂直，d 越大</text>
</svg>

让物体转动的效果叫**力矩**：

`M = F*d`

- F：力的大小，N
- d：**力臂**，从转轴到力的作用线的**垂直距离**，m。不是转轴到作用点的距离（除非力与杆垂直）
- M：力矩，单位 N·m。力矩有转向：让物体逆时针转或顺时针转

**例：**在离门轴 0.8 m 的门把手处垂直推 10 N，力矩 8 N·m；在离门轴 0.1 m 处，要产生同样的力矩得推 80 N。如果沿门板方向（指向门轴）推，力臂为零，推多大力门也不转。

一个物体不转动（或匀速转动），作用在它上面的各个力矩要互相抵消，顺时针的力矩之和等于逆时针的力矩之和。跷跷板上，30 kg 的小孩坐在离支点 2 m 处，60 kg 的大人坐在另一侧离支点 1 m 处，`30 × 9.8 × 2 = 60 × 9.8 × 1`，正好平衡。

## 转动惯量：转动的“惯性”

直线运动中，质量越大越难加速。转动中，难易程度不只取决于质量，还取决于**质量离轴有多远**。描述它的量叫**转动惯量**：

`I = Σ m*r^2`

意思是把物体分成许多小块，每块的质量乘以它到转轴距离的平方，再全部加起来（Σ 读作“西格玛”，表示求和）。单位 kg·m^2。几种常见形状（质量 m，半径 R）：

| 物体（绕中心轴） | 转动惯量 |
|---|---|
| 细圆环 | `m*R^2` |
| 实心圆盘 | `m*R^2/2` |
| 细杆，长 L，绕中点 | `m*L^2/12` |

同样的质量，分布得越靠外，I 越大，越难转起来，转起来后也越难停下。走钢丝的人手持长杆，就是用很大的转动惯量让身体不容易倾倒。

转动版的牛顿第二定律：

`M = I*α`

**例：**一个 2 kg、半径 0.2 m 的实心圆盘，`I = 2 × 0.2^2 ÷ 2 = 0.04 kg·m^2`。施加 0.4 N·m 的力矩，`α = 0.4 ÷ 0.04 = 10 rad/s^2`，3 s 后 `ω = 30 rad/s`，约每秒 4.8 圈。

转动物体也有动能：`Ek = I*ω^2/2`，与 `m*v^2/2` 形式完全对应。

## 角动量守恒

对应动量 `p = m*v`，转动有**角动量**：

`L = I*ω`，单位 kg·m^2/s

> 物体所受的合外力矩为零时，它的角动量保持不变。

所以，如果 I 变小，ω 就必须变大。

<svg viewBox="0 0 560 220" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#3a7bd5"/></marker></defs>
<text x="140" y="24" text-anchor="middle" fill="#1d2a25">张开双臂（俯视）</text>
<line x1="50" y1="105" x2="230" y2="105" stroke="#1d2a25" stroke-width="5"/>
<circle cx="50" cy="105" r="8" fill="#d08a1d"/>
<circle cx="230" cy="105" r="8" fill="#d08a1d"/>
<ellipse cx="140" cy="105" rx="26" ry="16" fill="#2f8f5b" fill-opacity="0.35" stroke="#1d2a25" stroke-width="2"/>
<circle cx="140" cy="105" r="9" fill="#1d2a25"/>
<path d="M200,55 A70,70 0 0 1 205,150" fill="none" stroke="#3a7bd5" stroke-width="2.5" marker-end="url(#b)"/>
<text x="140" y="180" text-anchor="middle" fill="#1d2a25">I 大 → ω 小，转得慢</text>
<text x="420" y="24" text-anchor="middle" fill="#1d2a25">收拢双臂（俯视）</text>
<ellipse cx="420" cy="105" rx="26" ry="16" fill="#2f8f5b" fill-opacity="0.35" stroke="#1d2a25" stroke-width="2"/>
<line x1="396" y1="105" x2="444" y2="105" stroke="#1d2a25" stroke-width="5"/>
<circle cx="396" cy="105" r="8" fill="#d08a1d"/>
<circle cx="444" cy="105" r="8" fill="#d08a1d"/>
<circle cx="420" cy="105" r="9" fill="#1d2a25"/>
<path d="M455,65 A45,45 0 0 1 458,148" fill="none" stroke="#3a7bd5" stroke-width="2.5" marker-end="url(#b)"/>
<path d="M385,145 A45,45 0 0 1 382,62" fill="none" stroke="#3a7bd5" stroke-width="2.5" marker-end="url(#b)"/>
<text x="420" y="180" text-anchor="middle" fill="#1d2a25">I 小 → ω 大，转得快</text>
<text x="280" y="210" text-anchor="middle" fill="#d0453a">冰面摩擦力矩很小：L = I*ω 保持不变</text>
</svg>

**花样滑冰**是最漂亮的例子。运动员张开双臂开始旋转，然后把双臂和一条腿收拢到身体旁边，手臂的质量离转轴近了，转动惯量变小，转速随之急剧加快；要停下来时再把手臂张开，转速又慢下来。冰面的摩擦力矩很小，整个过程角动量几乎不变。下面的例题会算出她的转速和动能怎样变化。

同样的道理：跳水运动员在空中抱膝团身就能翻得更快；坐在转椅上，双手各拿一个哑铃，伸开和收回时转速明显不同；自转的天体收缩时会越转越快，坍缩成中子星后每秒能转几百圈。

## 常见错误

- 把力臂当成转轴到作用点的距离。力臂是到力的**作用线**的垂直距离。
- 以为转动惯量只由质量决定。质量的分布同样重要。
- 角动量守恒时，转动动能不一定守恒。收拢手臂时肌肉做了功，动能会增加。

### 自测

1. 用 20 N 的力在离门轴 0.5 m 处垂直推门，力矩是多少？
2. 质量和半径都相同的细圆环和实心圆盘，绕中心轴谁的转动惯量大？
3. 坐在转椅上旋转的人把手中的哑铃向外伸出，转速会怎样变化？

答案：1. M = 20 × 0.5 = 10 N·m。2. 圆环大（m*R^2 对 m*R^2/2），它的质量全在边缘。3. 变慢，转动惯量变大而角动量不变。
""",
        "温度与热量": """## 摸起来冷，就一定更冷吗？

冬天在室外，铁栏杆和木头长椅放了一整夜，温度其实一样，可摸铁栏杆冷得多。一浴缸 40 ℃ 的洗澡水和一杯 90 ℃ 的热茶，哪个“热”更多？这一课要分清三个经常被混用的词：**温度、内能、热量**。

## 温度：分子运动的剧烈程度

物体由大量分子组成，它们一刻不停地做无规则运动。把一滴墨水滴进清水，不搅拌也会慢慢散开；热水里散得更快。在显微镜下，水中的花粉微粒不停地乱颤（布朗运动），那是四面八方的水分子不均匀地撞它。

**温度是分子无规则运动剧烈程度的量度**：温度越高，分子平均动能越大，运动越剧烈。

- 摄氏温度 t，单位 ℃：一个大气压下冰水混合物为 0 ℃，沸水为 100 ℃。
- 热力学温度 T，单位开尔文（K）：`T = t + 273.15`。0 K = -273.15 ℃ 叫**绝对零度**，是温度的下限，永远达不到。温度**差**用 ℃ 和 K 表示数值相同，升高 1 ℃ 就是升高 1 K。

**内能**是物体内所有分子的动能和分子间势能的总和。它与温度有关，也与物体有多少有关：一浴缸温水的内能远比一杯热茶多，尽管温度低。

## 热量：传递的能量

把热茶放在桌上，它会变凉，周围空气稍稍变暖，直到温度相同（热平衡）为止。由于温度差而转移的那部分能量叫**热量**，符号 Q，单位焦耳（J）。

- 热量总是自发地从高温物体传向低温物体。
- 热量描述的是**过程**中转移了多少能量。不能说“物体含有多少热量”，只能说“吸收或放出了多少热量”。物体含有的是内能。

## 比热容：升温的难易

同样的太阳晒一下午，沙滩烫脚，海水却只是微温。不同物质升高同样的温度，需要的热量不同：

`Q = c*m*ΔT`

- Q：吸收（或放出）的热量，J
- c：**比热容**，1 kg 物质升高 1 ℃ 所需的热量，单位 J/(kg·℃)
- m：质量，kg；ΔT：温度变化，℃

几种常见物质的比热容：水 4.2 × 10^3，冰 2.1 × 10^3，砂石约 0.92 × 10^3，铝约 0.88 × 10^3，铁约 0.46 × 10^3（单位均为 J/(kg·℃)）。水的比热容特别大，所以沿海地区昼夜温差小，暖气和发动机冷却都用水。

**例：混合热水。**把 0.2 kg、90 ℃ 的热水倒进 0.3 kg、20 ℃ 的凉水里，不计热损失，混合后温度 T 满足“热水放出的热量 = 凉水吸收的热量”：

`4200 × 0.2 × (90 - T) = 4200 × 0.3 × (T - 20)`

约去 4200：18 - 0.2T = 0.3T - 6，得 T = 48 ℃。

## 潜热：温度不变的吸热

给一锅冰水加热，冰在融化的整个过程中温度一直是 0 ℃；水烧开后继续加热，温度一直停在 100 ℃，热量都用来把水变成水蒸气了。物质在改变状态（熔化、汽化）时吸收、而温度不变的热量叫**潜热**：

`Q = L*m`

L 是 1 kg 物质完成状态变化所需的热量，单位 J/kg。冰的熔化热约 3.34 × 10^5 J/kg，水的汽化热约 2.26 × 10^6 J/kg。反过来凝固、液化时放出同样多的热。

<svg viewBox="0 0 600 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<line x1="60" y1="250" x2="585" y2="250" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#k)"/>
<line x1="60" y1="260" x2="60" y2="30" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#k)"/>
<line x1="60" y1="220" x2="580" y2="220" stroke="#1d2a25" stroke-dasharray="2,4"/>
<line x1="60" y1="80" x2="580" y2="80" stroke="#1d2a25" stroke-dasharray="2,4"/>
<polyline points="60,234 90,220 190,220 310,80 540,80 570,58" fill="none" stroke="#d0453a" stroke-width="3"/>
<text x="54" y="225" text-anchor="end" fill="#1d2a25">0</text>
<text x="54" y="85" text-anchor="end" fill="#1d2a25">100</text>
<text x="70" y="34" fill="#1d2a25">温度 /℃</text>
<text x="580" y="272" text-anchor="end" fill="#1d2a25">吸收的热量</text>
<text x="140" y="210" text-anchor="middle" fill="#3a7bd5">冰熔化</text>
<text x="140" y="196" text-anchor="middle" fill="#3a7bd5">3.34 × 10^5 J</text>
<text x="225" y="150" text-anchor="end" fill="#1d2a25">水升温</text>
<text x="225" y="168" text-anchor="end" fill="#1d2a25">4.2 × 10^5 J</text>
<text x="425" y="70" text-anchor="middle" fill="#3a7bd5">水沸腾汽化：2.26 × 10^6 J</text>
<text x="425" y="104" text-anchor="middle" fill="#1d2a25">两段平台上温度不变</text>
<text x="310" y="292" text-anchor="middle" fill="#1d2a25">1 kg 冰从 -10 ℃ 加热成水蒸气（横轴未按比例）</text>
</svg>

从上图可以看出，把 1 kg 水从 0 ℃ 烧到 100 ℃ 要 4.2 × 10^5 J，而把它全部烧干要 2.26 × 10^6 J，是前者的 5 倍多。所以 100 ℃ 的水蒸气烫伤比 100 ℃ 的开水更严重：它碰到皮肤液化时还要放出大量潜热。出汗能降温，也是汗水蒸发带走了潜热。

## 三种传热方式

<svg viewBox="0 0 600 250" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs>
<marker id="r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d0453a"/></marker>
<marker id="b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#3a7bd5"/></marker>
<marker id="o" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d08a1d"/></marker>
</defs>
<path d="M200,90 L200,190 L380,190 L380,90" fill="#3a7bd5" fill-opacity="0.12" stroke="#1d2a25" stroke-width="3"/>
<line x1="200" y1="110" x2="380" y2="110" stroke="#3a7bd5"/>
<path d="M250,180 C240,140 240,130 250,122" fill="none" stroke="#d0453a" stroke-width="2.5" marker-end="url(#r)"/>
<path d="M330,122 C340,130 340,140 330,180" fill="none" stroke="#3a7bd5" stroke-width="2.5" marker-end="url(#b)"/>
<path d="M262,120 L318,120" fill="none" stroke="#d0453a" stroke-width="2" marker-end="url(#r)"/>
<path d="M318,184 L262,184" fill="none" stroke="#3a7bd5" stroke-width="2" marker-end="url(#b)"/>
<line x1="350" y1="170" x2="450" y2="40" stroke="#1d2a25" stroke-width="5"/>
<line x1="390" y1="118" x2="440" y2="53" stroke="#d0453a" stroke-width="2" marker-end="url(#r)"/>
<polygon points="240,196 252,215 262,196 272,218 290,196 302,216 316,196 328,215 340,196 340,222 240,222" fill="#d08a1d"/>
<line x1="210" y1="222" x2="370" y2="222" stroke="#1d2a25" stroke-width="3"/>
<path d="M190,208 q-8,-6 -16,0 t-16,0 t-16,0" fill="none" stroke="#d08a1d" stroke-width="2.5" marker-end="url(#o)"/>
<path d="M190,226 q-8,-6 -16,0 t-16,0 t-16,0" fill="none" stroke="#d08a1d" stroke-width="2.5" marker-end="url(#o)"/>
<text x="460" y="40" fill="#d0453a">传导：</text>
<text x="460" y="60" fill="#d0453a">金属勺柄变烫</text>
<text x="400" y="160" fill="#3a7bd5">对流：</text>
<text x="400" y="180" fill="#3a7bd5">热水上升，冷水下沉</text>
<text x="20" y="180" fill="#d08a1d">辐射：</text>
<text x="20" y="200" fill="#d08a1d">站在旁边</text>
<text x="20" y="220" fill="#d08a1d">脸被烤热</text>
</svg>

- **传导**：热量沿物体从高温部分传到低温部分，物质本身不移动。金属是热的良导体；空气、羽绒、木头、塑料是不良导体。开头那个问题的答案就在这里：铁和木头温度一样，但铁把手上的热量导走得快得多，所以摸起来冷。
- **对流**：液体和气体受热膨胀变轻而上升，冷的部分下沉补充，形成循环流动，把热量带走。烧水时底部加热，暖气装在低处、空调装在高处，都是为了利用对流。
- **辐射**：物体以电磁波（主要是红外线）的形式向外发射能量，不需要任何介质，所以太阳的热能穿过真空到达地球。颜色深、表面粗糙的物体吸收和发射辐射都更强。

保温瓶三种方式全挡：双层玻璃之间抽成真空，挡住传导和对流；玻璃内壁镀银，把辐射反射回去。

下面的例题用电热水壶把比热容和汽化热连起来算一遍。

### 自测

1. 同样质量的水和沙子吸收同样多的热量，谁的温度升得更高？
2. 把 2 kg 的水从 20 ℃ 加热到 70 ℃，需要多少热量？
3. 冰在熔化时一直吸热，为什么温度不升高？

答案：1. 沙子，它的比热容小得多。2. Q = 4200 × 2 × 50 = 4.2 × 10^5 J。3. 吸收的热量用来改变状态（拆开分子间的排列），而不是加快分子运动，这就是潜热。
""",
        "理想气体": """## 气体为什么会“推”

给自行车打气，越打越难压下去；夏天暴晒的汽车轮胎压力会升高；把瘪了的乒乓球放进热水里，它会鼓起来。气体看不见摸不着，却总在用力推着容器的壁。这个推力从哪里来？它和体积、温度有什么关系？

## 压强来自分子的碰撞

**压强**是单位面积上受到的压力：`p = F/S`，单位帕斯卡（Pa），1 Pa = 1 N/m^2。地面附近的大气压约 1.013 × 10^5 Pa，叫 1 个标准大气压（1 atm），相当于每平方厘米上压着约 1 kg 物体的重量。

上一课说过，分子在不停地无规则运动。容器里的气体分子数量极多，每秒有无数个分子撞到器壁上又弹回来。每次碰撞，分子的动量都改变了方向，由动量定理，器壁就受到一个小小的冲量。就像密集的雨点打在伞上，单个雨点感觉不到，成千上万个合起来就是持续的压力。

<svg viewBox="0 0 560 250" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#3a7bd5"/></marker>
<marker id="r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d0453a"/></marker></defs>
<path d="M300,40 L40,40 L40,210 L300,210" fill="none" stroke="#1d2a25" stroke-width="4"/>
<rect x="300" y="38" width="22" height="174" fill="#d08a1d" fill-opacity="0.5" stroke="#1d2a25" stroke-width="2"/>
<line x1="322" y1="125" x2="380" y2="125" stroke="#1d2a25" stroke-width="6"/>
<g fill="#3a7bd5">
<circle cx="80" cy="80" r="6"/><circle cx="140" cy="160" r="6"/><circle cx="200" cy="90" r="6"/><circle cx="250" cy="170" r="6"/><circle cx="110" cy="120" r="6"/><circle cx="230" cy="130" r="6"/><circle cx="170" cy="60" r="6"/><circle cx="70" cy="180" r="6"/><circle cx="280" cy="75" r="6"/><circle cx="190" cy="190" r="6"/>
</g>
<g stroke="#3a7bd5" stroke-width="2">
<line x1="80" y1="80" x2="105" y2="62" marker-end="url(#b)"/><line x1="140" y1="160" x2="118" y2="180" marker-end="url(#b)"/><line x1="200" y1="90" x2="228" y2="100" marker-end="url(#b)"/><line x1="250" y1="170" x2="268" y2="150" marker-end="url(#b)"/><line x1="110" y1="120" x2="86" y2="110" marker-end="url(#b)"/><line x1="230" y1="130" x2="236" y2="104" marker-end="url(#b)"/><line x1="170" y1="60" x2="148" y2="72" marker-end="url(#b)"/><line x1="70" y1="180" x2="56" y2="160" marker-end="url(#b)"/><line x1="190" y1="190" x2="214" y2="200" marker-end="url(#b)"/>
</g>
<line x1="294" y1="75" x2="272" y2="90" stroke="#d0453a" stroke-width="2" marker-end="url(#r)"/>
<line x1="286" y1="60" x2="296" y2="72" stroke="#3a7bd5" stroke-width="2" stroke-dasharray="3,2"/>
<text x="400" y="60" fill="#d0453a">分子撞到活塞</text>
<text x="400" y="80" fill="#d0453a">又被弹回</text>
<text x="400" y="120" fill="#1d2a25">无数次碰撞</text>
<text x="400" y="140" fill="#1d2a25">= 持续的压力</text>
<text x="170" y="238" text-anchor="middle" fill="#1d2a25">分子越密、跑得越快（温度越高），压强越大</text>
</svg>

由此可以猜到：单位体积里的分子越多，每秒撞墙的次数越多，压强越大；温度越高，分子跑得越快，撞得越频繁也越重，压强也越大。

## 理想气体

为了研究方便，物理学家设想一种**理想气体**：分子本身的大小可以忽略，分子之间除了碰撞没有别的相互作用。空气、氧气、氢气这些常见气体，在压强不太大、温度不太低时，都和理想气体非常接近。

## 三条实验定律

对**一定质量**的气体（不漏气、也不打气），压强 p、体积 V、温度 T 三者中固定一个，另两个的关系很简单。注意：下面所有式子里的温度都必须用**热力学温度**（K）。

**玻意耳定律（温度不变）：`p*V = 常量`**，即 `p1*V1 = p2*V2`。把注射器出口堵住，把活塞推进一半，里面的压强变成原来的 2 倍。潜水员在 10 m 深处（水压加大气压约为 2 个大气压）呼出一个 1 cm^3 的气泡，升到水面时会胀成约 2 cm^3（忽略水温变化）。

<svg viewBox="0 0 560 290" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<line x1="60" y1="250" x2="540" y2="250" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#k)"/>
<line x1="60" y1="250" x2="60" y2="40" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#k)"/>
<polyline points="105.0,70.0 114.0,100.0 123.0,121.4 132.0,137.5 141.0,150.0 150.0,160.0 159.0,168.2 168.0,175.0 177.0,180.8 186.0,185.7 195.0,190.0 217.5,198.6 240.0,205.0 262.5,210.0 285.0,214.0 307.5,217.3 330.0,220.0 352.5,222.3 375.0,224.3 397.5,226.0 420.0,227.5 442.5,228.8 465.0,230.0 487.5,231.1 510.0,232.0" fill="none" stroke="#3a7bd5" stroke-width="3"/>
<polyline points="132.0,70.0 141.0,90.0 150.0,106.0 159.0,119.1 168.0,130.0 177.0,139.2 186.0,147.1 195.0,154.0 217.5,167.7 240.0,178.0 262.5,186.0 285.0,192.4 307.5,197.6 330.0,202.0 352.5,205.7 375.0,208.9 397.5,211.6 420.0,214.0 442.5,216.1 465.0,218.0 487.5,219.7 510.0,221.2" fill="none" stroke="#d0453a" stroke-width="3"/>
<g stroke="#1d2a25" stroke-dasharray="3,3"><line x1="60" y1="160" x2="150" y2="160"/><line x1="150" y1="160" x2="150" y2="250"/><line x1="60" y1="205" x2="240" y2="205"/><line x1="240" y1="205" x2="240" y2="250"/></g>
<circle cx="150" cy="160" r="5" fill="#1d2a25"/><circle cx="240" cy="205" r="5" fill="#1d2a25"/>
<text x="54" y="165" text-anchor="end" fill="#1d2a25">p</text>
<text x="54" y="210" text-anchor="end" fill="#1d2a25">p/2</text>
<text x="150" y="268" text-anchor="middle" fill="#1d2a25">V</text>
<text x="240" y="268" text-anchor="middle" fill="#1d2a25">2V</text>
<text x="70" y="44" fill="#1d2a25">压强 p</text>
<text x="530" y="272" text-anchor="end" fill="#1d2a25">体积 V</text>
<text x="420" y="246" fill="#3a7bd5">温度 T1</text>
<text x="420" y="200" fill="#d0453a">温度 T2（更高）</text>
<text x="300" y="90" fill="#1d2a25">每条曲线上温度相同：</text>
<text x="300" y="112" fill="#1d2a25">体积加倍，压强减半</text>
</svg>

**查理定律（体积不变）：`p/T = 常量`**。密闭容器加热，压强与热力学温度成正比。轮胎晒热后压力升高（见下面的例题），高压锅加热时压强升高，都是这个道理。

**盖-吕萨克定律（压强不变）：`V/T = 常量`**。把一个在 27 ℃（300 K）房间里吹好的气球放进 -3 ℃（270 K）的冰箱，体积会缩到原来的 270/300 = 90%。

为什么非用 K 不可？实验中把一定压强下气体的体积随摄氏温度的变化画成直线，延长下去，所有直线都在 -273 ℃ 处体积为零。以那里为零点，比例关系才成立。若错用摄氏度，从 10 ℃ 升到 20 ℃ 就会算成“体积加倍”，这显然荒谬。

## 合成一个方程：p*V = n*R*T

把三条定律合起来，一定质量的气体满足 `p*V/T = 常量`。这个常量与气体的多少成正比，写成：

`p*V = n*R*T`

- p：压强，Pa
- V：体积，m^3（1 L = 10^-3 m^3）
- n：气体的物质的量，单位摩尔（mol），1 mol 含有约 6.02 × 10^23 个分子
- R：气体常量，`R = 8.314 J/(mol·K)`，对所有气体都一样
- T：热力学温度，K

固定其中两个量，就回到了上面的三条定律。

**例 1：**1 mol 气体在 0 ℃、1 个标准大气压下占多大体积？`V = n*R*T/p = 1 × 8.314 × 273.15 ÷ 101325 ≈ 0.0224 m^3`，即 22.4 L。无论是氧气、氮气还是二氧化碳，都一样。

**例 2：**一间 3 m × 4 m × 2.5 m 的房间（30 m^3），室温 20 ℃，气压 1 atm，有多少空气？`n = p*V/(R*T) = 101325 × 30 ÷ (8.314 × 293.15) ≈ 1250 mol`。空气每摩尔约 29 g，合计约 36 kg，相当于一个小学生的体重。

## 常见错误

- 温度用了摄氏度。所有气体定律都必须用 K。
- 体积单位没换成 m^3，压强没换成 Pa。
- 用了胎压计的读数。胎压计显示的是比大气压高出多少（表压），定律里要用绝对压强 = 表压 + 大气压。
- 漏气或打气时气体的量变了，`p1*V1 = p2*V2` 这类式子不再成立，要用 `p*V = n*R*T`。

### 自测

1. 温度不变，把气体压缩到原来体积的 1/3，压强变为原来的几倍？
2. 压强不变，气体从 27 ℃ 加热到 127 ℃，体积变为原来的几倍？
3. 一个 0.5 L 的瓶子里，压强 1.0 × 10^5 Pa、温度 300 K 的气体约有多少摩尔？

答案：1. 3 倍。2. 400 K ÷ 300 K = 4/3 倍，不是 127/27 倍。3. n = 1.0 × 10^5 × 0.5 × 10^-3 ÷ (8.314 × 300) ≈ 0.020 mol。
""",
        "热力学第一定律": """## 让东西变热的两条路

冬天手冷，可以放在暖气片上烤，也可以使劲搓。两种办法都让手变热，但一个是**传热**，一个是**做功**。用打气筒给车胎打气，打一会儿筒壁就发烫，那是你推活塞对空气做了功；反过来，喷雾罐连续喷一阵，罐身会变凉。

19 世纪 40 年代，焦耳让重物下落带动水里的叶片搅水，精确测出：做同样多的功，水升高的温度总是一样，和直接加热的效果毫无区别。功和热量是改变内能的两种等价方式，都以焦耳为单位。

## 热力学第一定律

一个系统（比如气缸里的气体）的**内能**变化，等于它吸收的热量加上外界对它做的功：

`ΔU = Q + W`

- ΔU：内能的变化，J。增加为正，减少为负
- Q：系统**吸收**的热量，J。吸热为正，放热为负
- W：**外界对系统**做的功，J。气体被压缩时外界对它做功，W 为正；气体膨胀、对外做功时，W 为负

同一件事也常说成：`吸收的热量 = 内能的增加 + 对外做的功`。两种写法只是功的正负约定不同，一定要先弄清式子里的 W 指谁对谁做功。

**它就是能量守恒。**热量是传进来的能量，功是外界给的能量，内能是系统里存着的能量。进来多少，就增加多少，不会凭空多出或消失。所以，“不消耗任何能量却能不断对外做功”的机器（第一类永动机）不可能造出来。

## 气体做的功和 p-V 图

气缸里的气体在压强 p 下推着活塞移动，活塞面积 S，移动距离 Δx。气体的推力 `F = p*S`，做功 `F*Δx = p*S*Δx = p*ΔV`。所以**等压膨胀时气体对外做功 `p*ΔV`**。

压强变化时，仍然可以用“图线下的面积”：在 p-V 图上，过程曲线下方的面积就是气体对外做的功（膨胀为正，压缩为负）。

<svg viewBox="0 0 560 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="260" y="120" width="200" height="140" fill="#d08a1d" fill-opacity="0.15"/>
<line x1="60" y1="260" x2="540" y2="260" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#k)"/>
<line x1="60" y1="260" x2="60" y2="30" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#k)"/>
<line x1="260" y1="120" x2="460" y2="120" stroke="#d08a1d" stroke-width="3"/>
<line x1="260" y1="120" x2="260" y2="50" stroke="#d0453a" stroke-width="3"/>
<polyline points="260.0,120.0 280.0,132.7 300.0,143.3 320.0,152.3 340.0,160.0 360.0,166.7 380.0,172.5 400.0,177.6 420.0,182.2 440.0,186.3 460.0,190.0" fill="none" stroke="#3a7bd5" stroke-width="3"/>
<polyline points="260.0,120.0 280.0,137.5 300.0,151.5 320.0,163.0 340.0,172.6 360.0,180.6 380.0,187.5 400.0,193.4 420.0,198.5 440.0,203.0 460.0,206.9" fill="none" stroke="#2f8f5b" stroke-width="3"/>
<circle cx="260" cy="120" r="6" fill="#1d2a25"/>
<text x="248" y="114" text-anchor="end" fill="#1d2a25">起点</text>
<text x="270" y="56" fill="#d0453a">等容：W = 0</text>
<text x="470" y="124" fill="#d08a1d">等压</text>
<text x="470" y="194" fill="#3a7bd5">等温</text>
<text x="470" y="214" fill="#2f8f5b">绝热</text>
<text x="360" y="240" text-anchor="middle" fill="#d08a1d">等压线下的面积 = 对外做功 p*ΔV</text>
<text x="70" y="34" fill="#1d2a25">压强 p</text>
<text x="530" y="282" text-anchor="end" fill="#1d2a25">体积 V</text>
<text x="70" y="290" fill="#1d2a25">从同一状态出发的四种过程（膨胀方向）</text>
</svg>

## 四种典型过程

理想气体的分子之间没有相互作用，它的内能只是分子动能的总和，所以**只由温度决定**：温度升高内能增加，温度不变内能不变。用这一点，第一定律就能分析各种过程：

- **等容过程**（体积不变）：气体不做功，W = 0，所以 `ΔU = Q`。吸收的热量全部用来升温。例如密闭的高压锅加热。
- **等压过程**（压强不变）：吸收的热量一部分用来升温，一部分用来对外做功 `p*ΔV`。所以让同样的气体升高同样的温度，等压比等容需要更多的热量。
- **等温过程**（温度不变）：内能不变，ΔU = 0，所以吸收的热量**全部**变成对外做的功。气体在恒温环境中缓慢膨胀就是这样：边吸热边做功，温度保持不变。
- **绝热过程**（与外界不交换热量，Q = 0）：`ΔU = W`。过程很快、来不及传热，或者容器隔热良好，都可以看作绝热。**绝热压缩，温度升高**：打气筒发烫；柴油机把空气迅速压缩到原体积的约 1/15 到 1/20，温度高到足以点燃喷入的柴油，不需要火花塞。**绝热膨胀，温度降低**：喷雾罐变凉；湿润空气上升到高空膨胀降温，水汽凝结成云。

从图中看：从同一起点膨胀到同一体积，绝热线比等温线更陡，因为绝热膨胀时气体对外做功消耗自身内能，温度下降，压强降得更快。

## 算一算

- 用力快速压缩气体，外界做功 300 J，同时气体向外放热 100 J：`ΔU = (-100) + 300 = +200 J`，内能增加，温度升高。
- 气体等温膨胀时吸收 400 J 热量：ΔU = 0，所以它对外做功 400 J。
- 下面的例题算一个等压膨胀，并与等容加热比较。

## 常见错误

- 把 W 的正负弄反。先说清楚是“外界对气体”还是“气体对外”。
- 以为吸热温度就一定升高。等温膨胀时吸热，温度不变；如果对外做功比吸热还多，温度甚至会降低。
- 以为温度升高一定是吸了热。绝热压缩时没有吸热，温度照样升高。

### 自测

1. 气体吸收 200 J 热量，同时对外做功 50 J，内能变化多少？
2. 用打气筒迅速压缩空气，空气的温度怎样变化？为什么？
3. 理想气体等温膨胀时，内能变化是多少？吸收的热量去了哪里？

答案：1. ΔU = 200 - 50 = +150 J，增加 150 J。2. 升高。过程很快近似绝热，Q = 0，外界做的功全部变成内能。3. 内能不变；吸收的热量全部用来对外做功。
""",
        "热力学第二定律与熵": """## 倒着放的电影

把一段视频倒过来放：碎玻璃自己飞起来拼成杯子，散开的墨水自己聚回一滴，桌上的温咖啡自己变得滚烫、周围空气变凉。你一眼就知道是倒放的。可是，这些倒过来的过程并不违反能量守恒（热力学第一定律），能量一点没少。到底是什么规律禁止它们发生？这就是热力学第二定律。

## 热只会自发地从高温流向低温

> 热量不能自发地从低温物体传到高温物体。（克劳修斯表述）

“自发”是关键。冰箱、空调确实能把热量从冷的地方搬到热的地方，但必须消耗电能，让压缩机做功。没有外界帮忙，热量只会从热的流向冷的，直到温度相同。

## 热机的效率有上限

汽车发动机、火力发电厂的汽轮机都是**热机**：从高温热源吸收热量 Q1，把其中一部分变成功 W，剩下的热量 Q2 排放给低温环境（排气、冷却水）。由能量守恒 `W = Q1 - Q2`，效率：

`η = W / Q1 = 1 - Q2/Q1`

<svg viewBox="0 0 600 290" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="r" viewBox="0 0 10 10" refX="10" refY="5" markerUnits="userSpaceOnUse" markerWidth="20" markerHeight="20" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d0453a"/></marker>
<marker id="b" viewBox="0 0 10 10" refX="10" refY="5" markerUnits="userSpaceOnUse" markerWidth="20" markerHeight="20" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#3a7bd5"/></marker>
<marker id="g" viewBox="0 0 10 10" refX="10" refY="5" markerUnits="userSpaceOnUse" markerWidth="20" markerHeight="20" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#2f8f5b"/></marker></defs>
<text x="150" y="20" text-anchor="middle" fill="#1d2a25" font-size="15">热机</text>
<rect x="50" y="30" width="200" height="36" rx="6" fill="#d0453a" fill-opacity="0.18" stroke="#d0453a"/>
<text x="150" y="53" text-anchor="middle" fill="#d0453a">高温热源 T热</text>
<line x1="150" y1="68" x2="150" y2="111" stroke="#d0453a" stroke-width="9" marker-end="url(#r)"/>
<text x="172" y="94" fill="#d0453a">Q1</text>
<circle cx="150" cy="145" r="32" fill="none" stroke="#1d2a25" stroke-width="2.5"/>
<text x="150" y="150" text-anchor="middle" fill="#1d2a25">热机</text>
<line x1="182" y1="145" x2="255" y2="145" stroke="#2f8f5b" stroke-width="4" marker-end="url(#g)"/>
<text x="210" y="134" fill="#2f8f5b">功 W</text>
<line x1="150" y1="177" x2="150" y2="220" stroke="#3a7bd5" stroke-width="6" marker-end="url(#b)"/>
<text x="170" y="204" fill="#3a7bd5">Q2</text>
<rect x="50" y="222" width="200" height="36" rx="6" fill="#3a7bd5" fill-opacity="0.18" stroke="#3a7bd5"/>
<text x="150" y="245" text-anchor="middle" fill="#3a7bd5">低温环境 T冷</text>
<text x="150" y="282" text-anchor="middle" fill="#1d2a25">Q1 = W + Q2，Q2 不可能为零</text>
<line x1="300" y1="20" x2="300" y2="270" stroke="#1d2a25" stroke-dasharray="3,5"/>
<text x="450" y="20" text-anchor="middle" fill="#1d2a25" font-size="15">冰箱、空调、热泵</text>
<rect x="350" y="30" width="200" height="36" rx="6" fill="#d0453a" fill-opacity="0.18" stroke="#d0453a"/>
<text x="450" y="53" text-anchor="middle" fill="#d0453a">室外（较热）</text>
<line x1="450" y1="112" x2="450" y2="68" stroke="#d0453a" stroke-width="9" marker-end="url(#r)"/>
<text x="472" y="98" fill="#d0453a">Q1</text>
<circle cx="450" cy="145" r="32" fill="none" stroke="#1d2a25" stroke-width="2.5"/>
<text x="450" y="150" text-anchor="middle" fill="#1d2a25">压缩机</text>
<line x1="565" y1="145" x2="483" y2="145" stroke="#2f8f5b" stroke-width="4" marker-end="url(#g)"/>
<text x="508" y="134" fill="#2f8f5b">电功 W</text>
<line x1="450" y1="220" x2="450" y2="178" stroke="#3a7bd5" stroke-width="6" marker-end="url(#b)"/>
<text x="470" y="206" fill="#3a7bd5">Q2</text>
<rect x="350" y="222" width="200" height="36" rx="6" fill="#3a7bd5" fill-opacity="0.18" stroke="#3a7bd5"/>
<text x="450" y="245" text-anchor="middle" fill="#3a7bd5">冰箱内（较冷）</text>
<text x="450" y="282" text-anchor="middle" fill="#1d2a25">消耗功，把热从冷处搬到热处</text>
</svg>

能不能把 Q2 减到零，让吸收的热全部变成功？第二定律的另一种说法回答：不能。

> 不可能从单一热源吸收热量，使之完全变成功，而不产生其他影响。（开尔文表述）

热机必须向低温处排热，效率一定小于 100%。卡诺证明，工作在热力学温度 T热 和 T冷 之间的热机，效率最高只能达到：

`η最大 = 1 - T冷 / T热`

这个上限只由两个温度决定，与用什么机器、什么工作物质无关。例如在 100 ℃ 的沸水（373 K）和 0 ℃ 的冰水（273 K）之间工作的热机，效率不会超过 `1 - 273/373 ≈ 27%`。想提高效率，就要让高温更高、低温更低。现代汽油机的实际效率约 30% 到 40%，大部分燃料能量都随废气和冷却水散掉了，这不是工程师不够聪明，而是第二定律划下的界线。

## 熵：无序程度的量度

为什么热总从高温流向低温，墨水总会散开？想象一个盒子分成左右两半，里面有 4 个分子在乱跑。每个分子在左边或右边的机会相等，4 个分子共有 2^4 = 16 种分布方式：

<svg viewBox="0 0 560 260" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<line x1="60" y1="210" x2="520" y2="210" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="85" y="186" width="50" height="24" fill="#3a7bd5"/>
<rect x="175" y="114" width="50" height="96" fill="#3a7bd5"/>
<rect x="265" y="66" width="50" height="144" fill="#2f8f5b"/>
<rect x="355" y="114" width="50" height="96" fill="#3a7bd5"/>
<rect x="445" y="186" width="50" height="24" fill="#3a7bd5"/>
<text x="110" y="180" text-anchor="middle" fill="#1d2a25">1 种</text>
<text x="200" y="108" text-anchor="middle" fill="#1d2a25">4 种</text>
<text x="290" y="60" text-anchor="middle" fill="#1d2a25">6 种</text>
<text x="380" y="108" text-anchor="middle" fill="#1d2a25">4 种</text>
<text x="470" y="180" text-anchor="middle" fill="#1d2a25">1 种</text>
<text x="110" y="230" text-anchor="middle" fill="#1d2a25">4 左 0 右</text>
<text x="200" y="230" text-anchor="middle" fill="#1d2a25">3 左 1 右</text>
<text x="290" y="230" text-anchor="middle" fill="#1d2a25">2 左 2 右</text>
<text x="380" y="230" text-anchor="middle" fill="#1d2a25">1 左 3 右</text>
<text x="470" y="230" text-anchor="middle" fill="#1d2a25">0 左 4 右</text>
<text x="290" y="254" text-anchor="middle" fill="#1d2a25">4 个分子的 16 种分布：均匀分开的方式最多</text>
<text x="60" y="30" fill="#2f8f5b">分子越多，“均匀”的方式占压倒性多数</text>
</svg>

“全在左边”只有 1 种方式，概率 1/16；“两边各 2 个”有 6 种，最常见。分子数增加时，差距急剧拉大：100 个分子全挤在左边的概率是 1/2^100，约 8 × 10^-31；一杯水里有约 10^25 个分子，这种事在宇宙的整个历史中都不会出现。

**熵**（符号 S）就是对“一个宏观状态对应多少种微观排列方式”的量度：方式越多，越无序，熵越大。玻尔兹曼的公式是 `S = k*ln(Ω)`，Ω 是排列方式的数目，k = 1.38 × 10^-23 J/K。从宏观上，物体在温度 T 下吸收热量 Q，熵增加约 `Q/T`，单位 J/K。

用熵来说，第二定律就是：

> 孤立系统的熵永不减少。自发过程总是朝着熵增大的方向进行。

热从高温流向低温时，高温物体失去的熵 Q/T热 小于低温物体得到的熵 Q/T冷，总熵增加，所以它能自发发生；反过来总熵减少，就不会发生。下面的例题会算出具体数字。

局部的熵可以减少：冰箱里结冰、生物长成有序的身体，但代价是周围环境的熵增加得更多。

## 时间为什么有方向

两个台球相撞的录像，正放倒放看起来都合理：单个分子的运动规律不分过去和未来。可是大量分子组成的世界，总是从排列方式少的状态走向排列方式多的状态，因为后者的可能性大得压倒一切。我们的宇宙起源于一个熵极低的状态，此后熵一直在增加。“过去”和“未来”的区别，鸡蛋能打碎却不能复原，记得昨天却不记得明天，归根结底来自熵的增加。物理学家把它叫做**时间之箭**。

### 自测

1. 冰箱把热量从冷的内部搬到较热的厨房，违反第二定律吗？
2. 一台热机工作在 500 K 和 300 K 之间，效率最多是多少？
3. 盒子里 10 个分子全部跑到左半边的概率是多少？

答案：1. 不违反，它消耗了电功，并且厨房得到的熵比冰箱内失去的多，总熵增加。2. 1 - 300/500 = 40%。3. (1/2)^10 = 1/1024，约 0.1%。
""",
        "电荷与电场": """## 头发和气球

用气球在头发上蹭几下，头发会一根根飘起来追着气球跑，气球还能“粘”在墙上。冬天脱毛衣时噼啪作响，摸门把手会被“电”一下。这些都是**静电**现象。从这一课开始进入“电与磁”。

## 两种电荷

摩擦过的物体会带上**电荷**。实验发现电荷只有两种，富兰克林把它们叫做**正电荷**和**负电荷**：

- **同种电荷互相排斥，异种电荷互相吸引。**
- 物质由原子组成，原子中心是带正电的原子核，外面是带负电的电子。平时正负电荷一样多，物体不显电性。
- 摩擦起电并没有创造电荷，只是让电子从一个物体**转移**到另一个物体：得到电子的带负电，失去电子的带正电。电荷总量不变，这叫**电荷守恒**。
- 电荷量的单位是库仑（C）。自然界中电荷都是**元电荷** `e = 1.6 × 10^-19 C` 的整数倍，一个电子带 -e，一个质子带 +e。1 C 相当于约 6.25 × 10^18 个电子的电荷。

金属里有能自由移动的电子，是**导体**；橡胶、玻璃、塑料里的电子被束缚着，是**绝缘体**。

带电的气球为什么能吸住不带电的纸屑和墙？带电体靠近时，会把对方内部的电荷轻微地“拉开”，靠近的一侧出现异种电荷，远的一侧出现同种电荷。异种电荷离得近，吸引力就胜过了排斥力。

## 库仑定律

<svg viewBox="0 0 520 215" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<text x="20" y="30" fill="#1d2a25">同种电荷：互相排斥</text>
<circle cx="200" cy="60" r="16" fill="#d0453a"/><text x="200" y="66" text-anchor="middle" fill="#ffffff" font-size="18">+</text>
<circle cx="340" cy="60" r="16" fill="#d0453a"/><text x="340" y="66" text-anchor="middle" fill="#ffffff" font-size="18">+</text>
<line x1="182" y1="60" x2="130" y2="60" stroke="#1d2a25" stroke-width="3" marker-end="url(#k)"/>
<line x1="358" y1="60" x2="410" y2="60" stroke="#1d2a25" stroke-width="3" marker-end="url(#k)"/>
<text x="20" y="120" fill="#1d2a25">异种电荷：互相吸引</text>
<circle cx="200" cy="150" r="16" fill="#d0453a"/><text x="200" y="156" text-anchor="middle" fill="#ffffff" font-size="18">+</text>
<circle cx="340" cy="150" r="16" fill="#3a7bd5"/><text x="340" y="156" text-anchor="middle" fill="#ffffff" font-size="18">−</text>
<line x1="218" y1="150" x2="268" y2="150" stroke="#1d2a25" stroke-width="3" marker-end="url(#k)"/>
<line x1="322" y1="150" x2="272" y2="150" stroke="#1d2a25" stroke-width="3" marker-end="url(#k)"/>
<line x1="200" y1="185" x2="340" y2="185" stroke="#2f8f5b"/>
<line x1="200" y1="178" x2="200" y2="192" stroke="#2f8f5b"/><line x1="340" y1="178" x2="340" y2="192" stroke="#2f8f5b"/>
<text x="270" y="200" text-anchor="middle" fill="#2f8f5b">距离 r</text>
<text x="440" y="110" text-anchor="middle" fill="#1d2a25">F = k*q1*q2/r^2</text>
<text x="440" y="134" text-anchor="middle" fill="#1d2a25">两个力大小相等</text>
</svg>

1785 年，库仑用扭秤测出了两个点电荷之间的作用力：

`F = k*q1*q2 / r^2`

- q1、q2：两个电荷的电荷量，C
- r：两者之间的距离，m
- k：静电力常量，`k = 9.0 × 10^9 N·m^2/C^2`
- F：库仑力，N，沿两电荷的连线，同种相斥、异种相吸

**例：**两个各带 1 μC（1 × 10^-6 C）的小球相距 10 cm：`F = 9.0 × 10^9 × 10^-6 × 10^-6 ÷ 0.1^2 = 0.9 N`。1 μC 已经算很多静电了。如果是两个 1 C 的电荷相距 1 km，`F = 9.0 × 10^9 × 1 × 1 ÷ 1000^2 = 9000 N`，接近一辆小汽车的重量。可见 1 C 是非常大的电荷量。

## 与万有引力的类比

库仑定律和万有引力定律长得几乎一样：

| | 万有引力 | 库仑力 |
|---|---|---|
| 公式 | `F = G*m1*m2/r^2` | `F = k*q1*q2/r^2` |
| 来源 | 质量 | 电荷 |
| 方向 | 只有吸引 | 同种相斥，异种相吸 |
| 常量 | G = 6.67 × 10^-11，极小 | k = 9.0 × 10^9，极大 |

两者都与距离的平方成反比。但电力比引力强得多：在原子里，电子和质子之间的电力约是引力的 10^39 倍（下面的例题会算出来）。那为什么日常感受到的主要是引力？因为物体里正负电荷几乎精确抵消，电力相互抵消掉了；引力只会相加，不会抵消，于是在天体尺度上称王。

## 电场：电荷周围的一种物质

两个电荷没有接触，力是怎么传过去的？法拉第提出：电荷在它周围的空间产生**电场**，另一个电荷处在这个电场里，是电场对它施力。电场看不见，但它是真实存在的**物质**：它具有能量，变化时以有限的速度（光速）传播，这在后面的课里会看到。

描述电场强弱和方向的量叫**电场强度** E：在某点放一个很小的正电荷 q（试探电荷），它受的力是 F，则

`E = F / q`

- E 的单位是 N/C，方向规定为**正电荷**在该点受力的方向
- 电场强度由产生电场的电荷决定，与放不放试探电荷无关
- 电荷 q 在电场中受力 `F = q*E`。负电荷受力与 E 的方向相反
- 点电荷 Q 在距离 r 处产生的电场：`E = k*Q / r^2`

这与引力也完全对应：地面附近的“重力场”g = F/m（单位 N/kg）告诉你每千克受多少重力，电场 E = F/q 告诉你每库仑受多少电力。

## 电场线

为了“看见”电场，法拉第画出**电场线**：

- 从正电荷出发，终止于负电荷（或无穷远）；
- 线上每一点的切线方向就是该点电场的方向；
- 线越密，电场越强；
- 任意两条电场线都不相交（一点只有一个电场方向）。

<svg viewBox="0 0 600 320" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<g fill="none" stroke="#1d2a25" stroke-width="1.6">
<path d="M180,160 L420,160"/><path d="M178,152 Q300,90 422,152"/><path d="M174,148 Q300,20 426,148"/><path d="M170,148 Q300,-50 430,148"/><path d="M164,152 C120,-20 480,-20 436,152"/><path d="M178,168 Q300,230 422,168"/><path d="M174,172 Q300,300 426,172"/><path d="M170,172 Q300,370 430,172"/><path d="M164,168 C120,340 480,340 436,168"/>
<path d="M152,160 L30,160"/><path d="M448,160 L570,160"/>
</g>
<g fill="#1d2a25">
<polygon points="295,155 306,160 295,165"/><polygon points="295,116 306,121 295,126"/><polygon points="295,79 306,84 295,89"/><polygon points="295,44 306,49 295,54"/><polygon points="295,17 306,22 295,27"/><polygon points="295,194 306,199 295,204"/><polygon points="295,231 306,236 295,241"/><polygon points="295,266 306,271 295,276"/><polygon points="295,293 306,298 295,303"/>
<polygon points="86,155 75,160 86,165"/><polygon points="516,155 505,160 516,165"/>
</g>
<circle cx="160" cy="160" r="16" fill="#d0453a"/><text x="160" y="167" text-anchor="middle" fill="#ffffff" font-size="20">+</text>
<circle cx="440" cy="160" r="16" fill="#3a7bd5"/><text x="440" y="167" text-anchor="middle" fill="#ffffff" font-size="20">−</text>
<text x="20" y="300" fill="#1d2a25">一对等量异种电荷的电场线：</text>
<text x="20" y="318" fill="#1d2a25">从 + 出发，到 − 终止</text>
</svg>

上图中，两电荷之间电场线最密，电场最强；远处稀疏，电场弱。两块平行的、带等量异种电荷的金属板之间，电场线是一组等间距的平行线，各处电场大小方向都相同，叫**匀强电场**。

## 常见错误

- 以为电场强度由试探电荷决定。E = F/q 只是测量的方法，换一个试探电荷，F 跟着变，比值不变。
- 把电场线当成电荷运动的路径。电场线只表示受力方向，电荷的轨迹还和它的初速度有关。
- 库仑定律只适用于点电荷（带电体的大小比距离小得多）。

### 自测

1. 两个点电荷的距离减为原来的一半，库仑力变为原来的几倍？
2. 在电场中某点放 2 × 10^-6 C 的正电荷，受力 4 × 10^-3 N，该点电场强度多大？换成负电荷，电场强度变吗？
3. 两条电场线能相交吗？为什么？

答案：1. 4 倍。2. E = 4 × 10^-3 ÷ (2 × 10^-6) = 2000 N/C；不变，只是负电荷受力方向与 E 相反。3. 不能，否则交点处会有两个电场方向。
""",
        "电势与电容": """## 电压到底是什么

电池上写着 1.5 V，手机充电器写着 5 V，家里插座是 220 V，高压线有几十万伏。“伏特”天天见，它到底量的是什么？借助学过的重力势能来理解最方便。

## 电势能：电场中的“高度”

把一块石头举高，要克服重力做功，石头获得重力势能；松手后重力做功，势能变成动能。电场也一样：把一个正电荷逆着电场方向推，要克服电场力做功，电荷获得**电势能**；放开它，电场力推着它顺着电场方向运动，电势能变成动能。

和重力做功一样，静电力做功只与起点和终点的位置有关，与路径无关，所以可以定义电势能 Ep，并且：**电场力做的功等于电势能的减少量**。

## 电势和电势差

电势能与电荷量成正比：电荷量加倍，电势能也加倍。把电势能除以电荷量，得到一个只由电场本身决定的量，叫**电势**：

`φ = Ep / q`

单位伏特（V），1 V = 1 J/C。电势就像“每库仑的高度”。和高度一样，电势的数值取决于把哪里定为零（通常取大地或无穷远处为 0 V），真正有意义的是两点之间的**电势差**，也就是**电压**：

`U_AB = φA - φB = W_AB / q`

W_AB 是电荷 q 从 A 移到 B 时电场力做的功。

**电压的含义：每库仑电荷从一点移到另一点时，电场力对它做多少焦耳的功。**1.5 V 的电池，意味着每 1 C 电荷流过外电路，能释放 1.5 J 的能量；220 V 的插座，每库仑释放 220 J。

- 正电荷自发地从高电势向低电势运动，电子则从低电势向高电势运动。
- 电场线总是从高电势指向低电势。
- 电势相等的点连成的面叫**等势面**，它总与电场线垂直，电荷沿等势面移动时电场力不做功。

**电子伏特**：一个电子经过 1 V 电压加速获得的能量，`1 eV = 1.6 × 10^-19 J`。研究原子、电子时常用它做能量单位。例如老式电视的显像管用约 2 万伏加速电子；即使只用 1000 V，电子获得 1000 eV = 1.6 × 10^-16 J 的动能，由 `m*v^2/2` 算出速度约 1.9 × 10^7 m/s，是光速的 6%。

## 匀强电场中 U = E*d

<svg viewBox="0 0 600 290" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d0453a"/></marker>
<marker id="k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="52" y="50" width="10" height="180" fill="#d0453a"/>
<rect x="238" y="50" width="10" height="180" fill="#3a7bd5"/>
<g stroke="#d0453a" stroke-width="2"><line x1="66" y1="80" x2="232" y2="80" marker-end="url(#r)"/><line x1="66" y1="120" x2="232" y2="120" marker-end="url(#r)"/><line x1="66" y1="160" x2="232" y2="160" marker-end="url(#r)"/><line x1="66" y1="200" x2="232" y2="200" marker-end="url(#r)"/></g>
<g stroke="#2f8f5b" stroke-width="1.5" stroke-dasharray="5,4"><line x1="104" y1="56" x2="104" y2="224"/><line x1="150" y1="56" x2="150" y2="224"/><line x1="196" y1="56" x2="196" y2="224"/></g>
<text x="57" y="40" text-anchor="middle" fill="#d0453a">10 V</text>
<text x="104" y="40" text-anchor="middle" fill="#2f8f5b">7.5</text>
<text x="150" y="40" text-anchor="middle" fill="#2f8f5b">5</text>
<text x="196" y="40" text-anchor="middle" fill="#2f8f5b">2.5</text>
<text x="243" y="40" text-anchor="middle" fill="#3a7bd5">0 V</text>
<line x1="57" y1="248" x2="243" y2="248" stroke="#1d2a25"/>
<line x1="57" y1="241" x2="57" y2="255" stroke="#1d2a25"/><line x1="243" y1="241" x2="243" y2="255" stroke="#1d2a25"/>
<text x="150" y="268" text-anchor="middle" fill="#1d2a25">板间距 d，U = E*d</text>
<text x="150" y="286" text-anchor="middle" fill="#2f8f5b">虚线：等势面，与电场线垂直</text>
<line x1="290" y1="20" x2="290" y2="280" stroke="#1d2a25" stroke-dasharray="3,5"/>
<polygon points="340,230 520,230 520,90" fill="#d08a1d" fill-opacity="0.25"/>
<line x1="340" y1="230" x2="580" y2="230" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#k)"/>
<line x1="340" y1="230" x2="340" y2="30" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#k)"/>
<line x1="340" y1="230" x2="540" y2="74" stroke="#d08a1d" stroke-width="3"/>
<line x1="520" y1="90" x2="520" y2="230" stroke="#1d2a25" stroke-dasharray="3,3"/>
<line x1="340" y1="90" x2="520" y2="90" stroke="#1d2a25" stroke-dasharray="3,3"/>
<text x="350" y="34" fill="#1d2a25">电荷量 Q</text>
<text x="580" y="220" text-anchor="end" fill="#1d2a25">电压 U</text>
<text x="334" y="95" text-anchor="end" fill="#1d2a25">Q</text>
<text x="520" y="250" text-anchor="middle" fill="#1d2a25">U</text>
<text x="440" y="118" text-anchor="middle" fill="#d08a1d">Q = C*U</text>
<text x="465" y="200" text-anchor="middle" fill="#1d2a25">面积 = Q*U/2</text>
<text x="465" y="276" text-anchor="middle" fill="#1d2a25">电容器充电：面积 = 储存的能量</text>
</svg>

两块平行金属板之间是匀强电场。把正电荷 q 从正极板移到负极板，距离 d，电场力 `q*E` 做功 `q*E*d`；按电压的定义，这个功又等于 `q*U`。所以：

`U = E*d`

由此电场强度也可以用 **V/m** 作单位（1 V/m = 1 N/C）。两板相距 2 mm、电压 10 V，板间 `E = 10 ÷ 0.002 = 5000 V/m`。

干燥空气大约在 3 × 10^6 V/m 时被击穿，发生放电。冬天手指离门把手几毫米就“啪”地打出火花，说明你身上积累的电压可以达到几千伏，只是电荷量很少，所以不危险。

## 电容器：储存电荷和能量

两块彼此绝缘、靠得很近的导体（比如两片金属箔夹一层绝缘膜）就构成**电容器**。接上电源，一块板带上 +Q，另一块带上 -Q，两板间建立电场。断开电源，电荷还留在板上，电容器就把电荷“存”了起来。

实验发现 Q 与电压 U 成正比，比值叫**电容**：

`C = Q / U`

- C 的单位是法拉（F），1 F = 1 C/V。法拉很大，常用微法（1 μF = 10^-6 F）和皮法（1 pF = 10^-12 F）
- 电容由电容器本身的构造决定：极板面积越大、间距越小、中间的绝缘材料越合适，电容越大。它与带了多少电、加了多少电压无关

**电容器储存的能量**：`E = Q*U/2 = C*U^2/2`。为什么有个 1/2？充电时，第一份电荷搬上去时板间几乎没有电压，最后一份要克服整个电压 U，平均只有 U/2。在上图右边的 Q-U 图上，这就是三角形的面积。

电容器的用途到处都是：相机闪光灯、除颤器先把能量慢慢存进电容，再在瞬间放出；手机触摸屏靠手指改变电容来感知位置；电脑内存用微小的电容存放 0 和 1。下面的例题算一只闪光灯电容存了多少能量。

## 常见错误

- 把电势和电势差混为一谈。某点电势是多少要看零点选在哪里，两点间的电压与零点无关。
- 以为电容 C 随电压变化。C 是器件的属性，电压加倍，电荷量加倍，C 不变。
- 能量与电压的**平方**成正比：电压加倍，储能变为 4 倍。

### 自测

1. 把 2 C 的电荷从 A 移到 B，电场力做功 12 J，A、B 间的电压是多少？
2. 两块平行板相距 5 mm，电压 100 V，板间电场强度多大？
3. 一个电容器的电压加倍，它的电荷量和储存的能量各变为原来的几倍？

答案：1. U = 12 ÷ 2 = 6 V。2. E = 100 ÷ 0.005 = 2 × 10^4 V/m。3. 电荷量 2 倍，能量 4 倍。
""",
        "电流与电路": """## 开关一按，灯就亮

按下开关，房间另一头的灯立刻亮了。电从哪里来？是电子从开关一路跑到灯泡吗？其实金属导线里的电子平时就挤满了整根导线，只是在乱跑。接通电路的一瞬间，电场以接近光速沿导线建立起来，导线里**所有**的自由电子几乎同时开始朝一个方向挪动，灯就亮了。电子本身挪得很慢，一般每秒还不到 1 mm。

## 电流：电荷的定向移动

电荷的定向移动形成**电流**。电流的大小用单位时间内通过导线某一横截面的电荷量表示：

`I = Q / t`

单位安培（A），1 A = 1 C/s。手机充电电流约 1 到 3 A，家用电热水壶约 5 到 8 A。

规定**正电荷定向移动的方向为电流方向**。金属里实际移动的是带负电的电子，所以电子的运动方向与电流方向相反。在电源外部，电流从正极流出，经过用电器回到负极。

## 欧姆定律与电阻

导体两端加电压，就有电流。对金属导体（温度不变时），电流与电压成正比：

`I = U / R`

R 叫**电阻**，单位欧姆（Ω），表示导体对电流的阻碍作用。电阻由导体本身决定：越长、越细，电阻越大；还与材料有关，铜、铝电阻小，用来做导线；镍铬合金电阻大，用来做电热丝。

## 电动势与内阻

电池为什么能让电流一直流？在电源外部，正电荷从高电势流向低电势，像水从高处流下；在电源内部，必须有东西把电荷从低电势“抬”回高电势，像水泵把水抽上去。电池靠化学反应，发电机靠电磁作用，做这件事。

**电动势** E 描述电源“抬”电荷的本领：电源把 1 C 正电荷从负极搬到正极，非静电力做的功（即转化成电能的能量）。单位也是伏特。一节干电池 E = 1.5 V。

电源内部也有电阻，叫**内阻** r。电流流过内阻也要消耗电压，所以电源两端实际的电压（**路端电压**）比电动势小：

`I = E / (R + r)`（闭合电路欧姆定律），`U = E - I*r`

R 是外电路的总电阻。外电路电流越大，内阻上分掉的电压越多，路端电压越低。老旧电池内阻变大，接上负载电压就“掉”得厉害。外电路短路时（R ≈ 0），`I = E/r` 很大，电池会发热甚至起火。

## 串联和并联

**串联**（一个接一个）：

- 各处电流相同；
- 总电阻 `R = R1 + R2 + …`；
- 总电压等于各部分电压之和，电阻大的分得的电压多。

**并联**（并排接在两点之间）：

- 各支路两端电压相同；
- 总电流等于各支路电流之和，电阻小的支路电流大；
- 总电阻 `1/R = 1/R1 + 1/R2 + …`，并联后的总电阻比任何一个支路都小。两个相同的电阻并联，总电阻是一个的一半。

家里的电器都是**并联**的，所以每个电器都得到 220 V，各自开关互不影响；但同时开的电器越多，总电流越大，所以大功率电器不要挤在一个插线板上。

## 电功率

电流通过用电器时，电场力对电荷做功，电能转化为光、热、机械能等。电功 `W = U*I*t`，电功率：

`P = U*I`

对纯电阻（电炉、灯丝），结合欧姆定律还有 `P = I^2*R = U^2/R`。例如“220 V 1000 W”的电热水壶，正常工作时电流 `I = 1000 ÷ 220 ≈ 4.5 A`，电热丝电阻 `R = 220^2 ÷ 1000 = 48.4 Ω`，工作 1 小时耗电 1 kW·h，即 1 度。

## 一个完整电路的计算

<svg viewBox="0 0 560 290" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="r" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="4.5" markerHeight="4.5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d0453a"/></marker></defs>
<g fill="none" stroke="#1d2a25" stroke-width="2.5">
<polyline points="100,104 100,60 440,60 440,110"/><polyline points="440,170 440,230 100,230 100,196"/>
<line x1="300" y1="60" x2="300" y2="110"/><line x1="300" y1="170" x2="300" y2="230"/>
<line x1="100" y1="120" x2="100" y2="146"/>
</g>
<line x1="76" y1="104" x2="124" y2="104" stroke="#1d2a25" stroke-width="3"/>
<line x1="88" y1="118" x2="112" y2="118" stroke="#1d2a25" stroke-width="6"/>
<rect x="89" y="146" width="22" height="50" fill="#ffffff" stroke="#1d2a25" stroke-width="2.5"/>
<rect x="50" y="88" width="100" height="122" fill="none" stroke="#2f8f5b" stroke-dasharray="5,4"/>
<text x="130" y="100" fill="#1d2a25">+</text>
<text x="20" y="80" fill="#2f8f5b">电源 E = 6 V</text>
<text x="158" y="176" fill="#1d2a25">r = 1 Ω</text>
<rect x="288" y="110" width="24" height="60" fill="#ffffff" stroke="#1d2a25" stroke-width="2.5"/>
<rect x="428" y="110" width="24" height="60" fill="#ffffff" stroke="#1d2a25" stroke-width="2.5"/>
<text x="250" y="146" text-anchor="end" fill="#1d2a25">R1 = 10 Ω</text>
<text x="462" y="146" fill="#1d2a25">R2 = 10 Ω</text>
<line x1="190" y1="60" x2="212" y2="60" stroke="#d0453a" stroke-width="3" marker-end="url(#r)"/>
<text x="200" y="48" text-anchor="middle" fill="#d0453a">I = 1 A</text>
<line x1="300" y1="78" x2="300" y2="98" stroke="#d0453a" stroke-width="3" marker-end="url(#r)"/>
<line x1="440" y1="78" x2="440" y2="98" stroke="#d0453a" stroke-width="3" marker-end="url(#r)"/>
<text x="308" y="92" fill="#d0453a">0.5 A</text>
<text x="448" y="92" fill="#d0453a">0.5 A</text>
<line x1="222" y1="230" x2="200" y2="230" stroke="#d0453a" stroke-width="3" marker-end="url(#r)"/>
<text x="370" y="260" text-anchor="middle" fill="#3a7bd5">并联部分电压 = 路端电压 U = 5 V</text>
<text x="370" y="282" text-anchor="middle" fill="#1d2a25">并联总电阻 5 Ω，回路总电阻 6 Ω</text>
</svg>

电池电动势 6 V、内阻 1 Ω，外接两个 10 Ω 的小灯泡（看作电阻），并联。

1. **并联电阻**：`1/R = 1/10 + 1/10`，R = 5 Ω。
2. **总电流**：`I = E/(R + r) = 6 ÷ (5 + 1) = 1 A`。
3. **路端电压**：`U = E - I*r = 6 - 1 × 1 = 5 V`，也等于 `I*R = 1 × 5 = 5 V`。
4. **每个灯的电流**：两支路电压都是 5 V，`5 ÷ 10 = 0.5 A`，加起来正好 1 A。
5. **功率**：每个灯 `P = U*I = 5 × 0.5 = 2.5 W`；电源总共提供 `E*I = 6 W`，其中内阻消耗 `I^2*r = 1 W`，外电路得到 5 W。能量收支平衡。

**拧掉一个灯会怎样？**外电阻变成 10 Ω，`I = 6 ÷ 11 ≈ 0.55 A`，路端电压 `6 - 0.55 × 1 ≈ 5.45 V`，剩下那个灯的功率 `5.45^2 ÷ 10 ≈ 3.0 W`，反而比原来亮了一点：外电路电流变小，内阻分掉的电压变少了。

下面的例题是一个串并联混合的电路，可以按同样的步骤练习。

## 常见错误

- 以为电流流过用电器会被“用掉”变小。串联电路各处电流相同，用掉的是电能，不是电荷。
- 并联总电阻算成相加。并联越多，总电阻越**小**。
- 忽略内阻：把电动势直接当成用电器两端的电压。

### 自测

1. 3 Ω 和 6 Ω 的电阻串联和并联，总电阻各是多少？
2. 一台“220 V 1100 W”的电暖器正常工作时电流多大？
3. 电动势 3 V、内阻 0.5 Ω 的电源接 2.5 Ω 的电阻，电流和路端电压各是多少？

答案：1. 串联 9 Ω；并联 1/R = 1/3 + 1/6 = 1/2，R = 2 Ω。2. I = 1100 ÷ 220 = 5 A。3. I = 3 ÷ (2.5 + 0.5) = 1 A，U = 3 - 1 × 0.5 = 2.5 V。
""",
        "磁场": """## 指南针为什么会转

冰箱贴吸在门上，指南针总指向南北，耳机、电动机、硬盘里都有磁铁。磁现象和电现象看起来是两回事。1820 年，奥斯特在讲课时偶然发现：导线通电的瞬间，旁边的小磁针转了一下。电流也能产生磁场！从此人们知道，电和磁是一家。

## 磁铁和电流都产生磁场

磁铁有两个**磁极**：N 极（北极）和 S 极（南极）。同名磁极相斥，异名磁极相吸。与电荷不同，磁极总是成对出现：把一根条形磁铁从中间折断，得到的是两根各有 N、S 极的小磁铁，永远得不到单独的 N 极。

磁铁周围存在**磁场**，它对放入其中的磁铁和电流施力。磁场的方向规定为小磁针静止时 **N 极所指的方向**。地球本身就是一块大磁铁，地理北极附近是地磁场的 S 极，所以指南针的 N 极指北。

**电流也产生磁场。**通电直导线周围的磁感线是一圈圈以导线为中心的同心圆，方向用**右手螺旋定则（安培定则）**判断：右手握住导线，拇指指向电流方向，弯曲的四指就是磁感线环绕的方向。把导线绕成螺线管，通电后它的磁场就和条形磁铁一样，铁芯插进去还能大大加强，这就是**电磁铁**，可以随时通断、调节强弱。

其实，磁铁的磁性也来自电荷的运动：原子中电子的运动（以及电子自身的“自旋”）就是一个个小电流。**一切磁现象都来源于运动的电荷。**

## 磁感线与磁感应强度

<svg viewBox="0 0 600 270" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<g fill="none" stroke="#1d2a25" stroke-width="1.6">
<path d="M62,120 C20,60 260,60 218,120"/><path d="M60,118 C-10,10 290,10 220,118"/>
<path d="M62,140 C20,200 260,200 218,140"/><path d="M60,142 C-10,250 290,250 220,142"/>
<line x1="56" y1="130" x2="14" y2="130"/><line x1="266" y1="130" x2="224" y2="130"/>
</g>
<g fill="#1d2a25">
<polygon points="134,70 145,75 134,80"/><polygon points="134,32 145,37 134,42"/><polygon points="134,180 145,185 134,190"/><polygon points="134,218 145,223 134,228"/>
<polygon points="34,125 23,130 34,135"/><polygon points="250,125 239,130 250,135"/>
</g>
<rect x="60" y="115" width="80" height="30" fill="#d0453a"/><rect x="140" y="115" width="80" height="30" fill="#3a7bd5"/>
<text x="100" y="136" text-anchor="middle" fill="#ffffff" font-size="16">N</text>
<text x="180" y="136" text-anchor="middle" fill="#ffffff" font-size="16">S</text>
<text x="140" y="262" text-anchor="middle" fill="#1d2a25">条形磁铁：外部从 N 到 S，内部从 S 到 N</text>
<line x1="300" y1="20" x2="300" y2="250" stroke="#1d2a25" stroke-dasharray="3,5"/>
<g fill="none" stroke="#3a7bd5" stroke-width="1.8"><circle cx="450" cy="125" r="35"/><circle cx="450" cy="125" r="65"/><circle cx="450" cy="125" r="95"/></g>
<g fill="#3a7bd5"><polygon points="455,85 444,90 455,95"/><polygon points="455,55 444,60 455,65"/><polygon points="455,25 444,30 455,35"/>
<polygon points="445,155 456,160 445,165"/><polygon points="445,185 456,190 445,195"/><polygon points="445,215 456,220 445,225"/></g>
<circle cx="450" cy="125" r="10" fill="#ffffff" stroke="#d0453a" stroke-width="2.5"/>
<circle cx="450" cy="125" r="3.5" fill="#d0453a"/>
<text x="450" y="262" text-anchor="middle" fill="#1d2a25">直导线（电流垂直纸面向外）：同心圆</text>
</svg>

像电场线一样，可以画**磁感线**表示磁场：线上每点的切线方向是磁场方向，线越密磁场越强。但磁感线有一个与电场线根本不同的特点：它们**没有起点和终点，总是闭合的曲线**。在条形磁铁外部从 N 极到 S 极，在内部从 S 极回到 N 极。这正是“没有单独磁极”的图像表达。

磁场的强弱用**磁感应强度** B 表示，单位特斯拉（T）。地磁场约 5 × 10^-5 T，冰箱贴约 0.005 T，医院的核磁共振仪 1.5 到 3 T。通电长直导线在距离 r 处的磁场 `B = 2 × 10^-7 × I / r`：10 A 的电流在 1 cm 处产生 2 × 10^-4 T，是地磁场的 4 倍，所以奥斯特的磁针会转。

## 磁场对电流的力

把通电导线放进磁场，导线会受力，这个力叫**安培力**。导线与磁场垂直时：

`F = B*I*L`

- B：磁感应强度，T；I：电流，A；L：导线在磁场中的长度，m；F：力，N
- 导线与磁场平行时不受力；斜着放时只算垂直于磁场的那部分
- 方向用**左手定则**：伸开左手，让磁感线垂直穿入掌心，四指指向电流方向，拇指所指就是受力方向。力总是同时垂直于电流和磁场

例如 0.5 m 长的导线通 3 A 电流，垂直放在 0.2 T 的磁场中，受力 `0.2 × 3 × 0.5 = 0.3 N`。

## 磁场对运动电荷的力

电流是电荷的定向移动，安培力其实是磁场对每个运动电荷的力的总和。单个电荷 q 以速度 v 垂直于磁场运动时，受**洛伦兹力**：

`F = q*v*B`

它的方向始终垂直于速度（正电荷用左手定则，四指指向运动方向；负电荷反过来），所以**洛伦兹力不做功**，只改变速度方向，不改变速度大小。结果是带电粒子在匀强磁场里做匀速圆周运动，洛伦兹力提供向心力：`q*v*B = m*v^2/r`，半径 `r = m*v/(q*B)`。

例如电子以 1 × 10^7 m/s 垂直进入 1 × 10^-3 T 的磁场：`r = 9.1 × 10^-31 × 10^7 ÷ (1.6 × 10^-19 × 10^-3) ≈ 0.057 m`，约 5.7 cm。质谱仪利用这一点按质量分开粒子；太阳射来的带电粒子被地磁场偏转，沿磁感线涌向两极，撞击高层大气，形成**极光**。

## 电动机怎样转起来

<svg viewBox="0 0 560 290" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#2f8f5b"/></marker>
<marker id="g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="30" y="60" width="70" height="160" fill="#d0453a"/><text x="65" y="146" text-anchor="middle" fill="#ffffff" font-size="22">N</text>
<rect x="460" y="60" width="70" height="160" fill="#3a7bd5"/><text x="495" y="146" text-anchor="middle" fill="#ffffff" font-size="22">S</text>
<g stroke="#1d2a25" stroke-width="1" stroke-dasharray="4,4"><line x1="106" y1="80" x2="452" y2="80"/><line x1="106" y1="200" x2="452" y2="200"/></g>
<text x="115" y="40" fill="#1d2a25">磁场 B：从 N 指向 S（虚线）</text>
<line x1="190" y1="140" x2="370" y2="140" stroke="#d08a1d" stroke-width="5"/>
<circle cx="280" cy="140" r="5" fill="#1d2a25"/>
<circle cx="190" cy="140" r="14" fill="#ffffff" stroke="#1d2a25" stroke-width="2.5"/>
<line x1="181" y1="131" x2="199" y2="149" stroke="#1d2a25" stroke-width="2.5"/><line x1="199" y1="131" x2="181" y2="149" stroke="#1d2a25" stroke-width="2.5"/>
<circle cx="370" cy="140" r="14" fill="#ffffff" stroke="#1d2a25" stroke-width="2.5"/><circle cx="370" cy="140" r="4" fill="#1d2a25"/>
<line x1="190" y1="158" x2="190" y2="225" stroke="#2f8f5b" stroke-width="3.5" marker-end="url(#k)"/>
<line x1="370" y1="122" x2="370" y2="55" stroke="#2f8f5b" stroke-width="3.5" marker-end="url(#k)"/>
<text x="198" y="222" fill="#2f8f5b">F 向下</text>
<text x="378" y="62" fill="#2f8f5b">F 向上</text>
<path d="M330,95 A62,62 0 0 0 240,100" fill="none" stroke="#1d2a25" stroke-width="2" marker-end="url(#g)"/>
<text x="280" y="122" text-anchor="middle" fill="#1d2a25">转轴</text>
<text x="190" y="112" text-anchor="middle" fill="#1d2a25">电流流入</text>
<text x="370" y="180" text-anchor="middle" fill="#1d2a25">电流流出</text>
<text x="280" y="256" text-anchor="middle" fill="#1d2a25">线圈的两条边电流相反，受力相反，形成力矩</text>
<text x="280" y="280" text-anchor="middle" fill="#d0453a">每转半圈，换向器把电流反向，转动方向保持不变</text>
</svg>

电动机就是安培力的应用。把一个矩形线圈放在磁场中，线圈可以绕中间的轴转动。上图是沿转轴方向看过去的样子：线圈的两条长边一条电流流入纸面，一条流出纸面。电流方向相反，受力方向也相反，一个向下、一个向上，两个力形成**力矩**，线圈就转了起来。

但线圈转过磁场垂直的位置后，如果电流方向不变，力矩会反过来把它往回拉，线圈只会来回摆动。所以直流电动机在转轴上装了**换向器**：一个分成两半的铜环，每转半圈就自动把线圈中的电流反向一次，力矩方向始终不变，线圈得以持续转动。实际电动机用多组线圈和铁芯，转得又稳又有力。下面的例题会算出这样一个线圈受到的力矩。

## 常见错误

- 把左手定则和右手螺旋定则用混。判断电流产生的磁场用右手，判断磁场对电流的力用左手。
- 以为洛伦兹力能让带电粒子加速。它与速度垂直，只改变方向。
- 以为磁感线从 N 极出发、到 S 极就结束了。磁感线是闭合的。

### 自测

1. 通电导线与磁场方向平行时，受到的安培力多大？
2. 洛伦兹力对运动电荷做功吗？
3. 把一根条形磁铁从中间折断，会得到什么？

答案：1. 0。2. 不做功，它始终与速度垂直。3. 两根各有 N 极和 S 极的小磁铁。
""",
        "电磁感应": """## 磁能不能生电？

奥斯特发现电流能产生磁场之后，很多人反过来想：磁场能不能产生电流？法拉第试了将近十年。把磁铁放在线圈里，电流计一动不动。直到 1831 年，他注意到：**在磁铁插入或拔出的那一刻**，电流计的指针才会偏转；磁铁停在线圈里不动，就没有电流。产生电流的关键不是磁场，而是磁场的**变化**。

今天几乎所有的电都是这样“生”出来的：发电厂的发电机、电动车的能量回收、电磁炉、无线充电、变压器，都基于电磁感应。

## 磁通量

先要有一个量来描述“穿过线圈的磁场有多少”。磁场 B 垂直穿过面积为 S 的平面时，定义**磁通量**：

`Φ = B*S`

单位韦伯（Wb），1 Wb = 1 T·m^2。可以理解为穿过这个面的磁感线条数。平面与磁场不垂直时，只算垂直穿过的部分；平面与磁场平行时，Φ = 0。

改变磁通量有三种办法：改变磁场强弱（磁铁靠近或远离、电流变化），改变面积，或者改变线圈与磁场的夹角（让线圈转动）。

## 法拉第电磁感应定律

> 穿过闭合电路的磁通量发生变化时，电路中就产生感应电动势和感应电流。

感应电动势的大小与磁通量的**变化率**成正比：

`E = N*ΔΦ/Δt`

- N：线圈匝数，每一匝都产生同样的电动势，串起来相加
- ΔΦ/Δt：每秒磁通量变化多少，Wb/s
- E：感应电动势，V

变化越快，电动势越大。所以磁铁插得越快，电流计偏得越大。

**导体切割磁感线：**长 L 的导体棒以速度 v 垂直于磁场 B 滑动，每秒扫过面积 `L*v`，磁通量每秒变化 `B*L*v`，所以电动势 `E = B*L*v`。例如 0.5 m 长的棒以 4 m/s 在 0.2 T 的磁场中运动，`E = 0.2 × 0.5 × 4 = 0.4 V`。

## 楞次定律：感应电流的方向

<svg viewBox="0 0 600 240" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d0453a"/></marker>
<marker id="b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#3a7bd5"/></marker>
<marker id="k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="30" y="95" width="70" height="40" fill="#3a7bd5"/><rect x="100" y="95" width="70" height="40" fill="#d0453a"/>
<text x="65" y="121" text-anchor="middle" fill="#ffffff" font-size="16">S</text>
<text x="135" y="121" text-anchor="middle" fill="#ffffff" font-size="16">N</text>
<line x1="60" y1="160" x2="140" y2="160" stroke="#1d2a25" stroke-width="2.5" marker-end="url(#k)"/>
<text x="100" y="182" text-anchor="middle" fill="#1d2a25">磁铁向右靠近</text>
<g fill="none" stroke="#d08a1d" stroke-width="2.5">
<ellipse cx="250" cy="115" rx="9" ry="42"/><ellipse cx="275" cy="115" rx="9" ry="42"/><ellipse cx="300" cy="115" rx="9" ry="42"/><ellipse cx="325" cy="115" rx="9" ry="42"/><ellipse cx="350" cy="115" rx="9" ry="42"/><ellipse cx="375" cy="115" rx="9" ry="42"/>
<polyline points="250,157 250,195 297,195"/><polyline points="375,157 375,195 333,195"/>
</g>
<circle cx="315" cy="195" r="18" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<text x="315" y="201" text-anchor="middle" fill="#1d2a25">G</text>
<line x1="180" y1="102" x2="236" y2="102" stroke="#d0453a" stroke-width="2.5" marker-end="url(#r)"/>
<text x="150" y="70" fill="#d0453a">磁铁的磁场向右，正在增强</text>
<line x1="400" y1="128" x2="196" y2="128" stroke="#3a7bd5" stroke-width="2.5" marker-end="url(#b)"/>
<text x="410" y="120" fill="#3a7bd5">感应电流的磁场向左：</text>
<text x="410" y="140" fill="#3a7bd5">线圈左端变成 N 极，</text>
<text x="410" y="160" fill="#3a7bd5">推开靠近的磁铁</text>
<text x="300" y="236" text-anchor="middle" fill="#1d2a25">磁铁停住不动，电流计 G 不偏转</text>
</svg>

> 感应电流的磁场总要**阻碍**引起感应电流的磁通量的变化。

磁铁 N 极靠近线圈，穿过线圈向右的磁通量在增大，感应电流就产生向左的磁场去“抵消”这个增大，线圈靠近磁铁的一端变成 N 极，推开磁铁。磁铁拔出时，磁通量减小，感应电流的磁场又去“补充”它，线圈那一端变成 S 极，拉住磁铁。简单记作：**来拒去留**。

为什么一定是“阻碍”？这是能量守恒的要求。如果感应电流反而帮助磁铁靠近，磁铁会越跑越快，电流越来越大，凭空产生能量，这不可能。正因为有阻碍，你推磁铁时必须克服它做功，这份功才变成了电能。

几个有趣的现象：强磁铁在铜管里下落得非常慢，因为铜管壁中的感应电流（涡流）一直在阻碍它；电磁炉用快速变化的磁场在锅底产生涡流，让锅自己发热；一些列车用电磁制动，把动能变成电能或热。

## 发电机

让线圈在磁场里匀速转动，穿过线圈的磁通量就周期性地变大变小、方向来回改变，线圈里就产生方向周期性变化的电流，即**交流电**。电动势随时间按正弦规律变化。发电机就是这样把转动的机械能变成电能的：水轮机、汽轮机、风车带着线圈（或磁铁）转。

我国电网是 50 Hz 的交流电，每秒变化 50 个周期。“220 V”指的是**有效值**，即与它发热效果相同的直流电压；电压的峰值约为 220 × 1.414 ≈ 311 V。

注意：发电机的线圈接上用电器后，感应电流在磁场中受力，形成阻碍转动的力矩。用电越多，越难转动，就要烧更多的煤、放更多的水。这又是楞次定律和能量守恒。

## 变压器

<svg viewBox="0 0 560 250" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<path d="M150,40 L410,40 L410,210 L150,210 Z M185,75 L375,75 L375,175 L185,175 Z" fill="#1d2a25" fill-opacity="0.25" fill-rule="evenodd" stroke="#1d2a25" stroke-width="2"/>
<g fill="none" stroke="#d0453a" stroke-width="3">
<path d="M140,85 L195,95 M140,100 L195,110 M140,115 L195,125 M140,130 L195,140 M140,145 L195,155 M140,160 L195,170"/>
<polyline points="140,85 80,85 80,105"/><polyline points="140,160 80,160 80,145"/>
</g>
<circle cx="80" cy="125" r="20" fill="#ffffff" stroke="#d0453a" stroke-width="2.5"/>
<path d="M68,125 q6,-12 12,0 t12,0" fill="none" stroke="#d0453a" stroke-width="2"/>
<g fill="none" stroke="#3a7bd5" stroke-width="3">
<path d="M365,105 L420,115 M365,125 L420,135 M365,145 L420,155"/>
<polyline points="420,115 480,115 480,112"/><polyline points="420,155 480,155 480,140"/>
</g>
<circle cx="480" cy="126" r="14" fill="#d08a1d" fill-opacity="0.4" stroke="#1d2a25" stroke-width="2"/>
<line x1="470" y1="116" x2="490" y2="136" stroke="#1d2a25"/><line x1="490" y1="116" x2="470" y2="136" stroke="#1d2a25"/>
<text x="80" y="200" text-anchor="middle" fill="#d0453a">原线圈 N1 匝</text>
<text x="80" y="218" text-anchor="middle" fill="#d0453a">接交流电 U1</text>
<text x="480" y="190" text-anchor="middle" fill="#3a7bd5">副线圈 N2 匝</text>
<text x="480" y="208" text-anchor="middle" fill="#3a7bd5">输出 U2</text>
<text x="280" y="130" text-anchor="middle" fill="#1d2a25">铁芯</text>
<text x="280" y="242" text-anchor="middle" fill="#1d2a25">变化的磁通量穿过两个线圈：U1/U2 = N1/N2</text>
</svg>

两个线圈绕在同一个闭合铁芯上。原线圈接交流电，它产生的磁场不断变化，铁芯把变化的磁通量引过副线圈，副线圈里就感应出电动势。每一匝感受到的磁通量变化相同，所以每匝的电压相同，电压与匝数成正比：

`U1 / U2 = N1 / N2`

理想变压器不损耗能量，输入功率等于输出功率：`U1*I1 = U2*I2`。升压时电流变小，降压时电流变大。变压器只能用于交流电：直流电产生的磁通量不变化，副线圈里就没有电动势。

**为什么要高压输电？**输电线有电阻，损耗的功率是 `I^2*R`。假设要通过电阻 10 Ω 的线路输送 100 kW：用 1000 V，电流 100 A，损耗 `100^2 × 10 = 100 kW`，电全在路上发热了；用 10 kV，电流 10 A，损耗只有 1 kW；用 100 kV，电流 1 A，损耗仅 10 W。所以电厂先用变压器升到几十万伏远距离输送，到城市里再一级级降到 220 V。

下面的例题算一个线圈中的感应电动势和充电器变压器的匝数。

### 自测

1. 磁铁静止地放在线圈里，线圈中有感应电流吗？
2. 变压器原、副线圈匝数比为 10 : 1，原线圈接 220 V 交流电，副线圈输出多少伏？
3. 把磁铁的 N 极快速靠近一个悬挂的铝环，铝环会被推开还是吸过来？

答案：1. 没有，磁通量不变化就没有感应电流。2. 22 V。3. 被推开，感应电流的磁场阻碍磁铁靠近（来拒去留）。
""",
        "麦克斯韦方程组": """## 把电和磁写进四句话

前面几课学了一连串发现：库仑发现电荷之间的力，奥斯特发现电流产生磁场，法拉第发现变化的磁场产生电流。19 世纪 60 年代，麦克斯韦把这些规律整理成一组方程，并补上了关键的一块拼图。结果出人意料：方程不仅统一了电和磁，还预言了一种以光速传播的波，并且告诉我们**光就是这种波**。

麦克斯韦方程组原本是用矢量微积分写的，但每个方程说的事情都可以用文字和图像讲清楚。

## 四个方程各说了什么

<svg viewBox="0 0 600 350" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d0453a"/></marker>
<marker id="b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#3a7bd5"/></marker></defs>
<line x1="300" y1="10" x2="300" y2="340" stroke="#1d2a25" stroke-dasharray="3,5"/>
<line x1="10" y1="175" x2="590" y2="175" stroke="#1d2a25" stroke-dasharray="3,5"/>
<text x="20" y="28" fill="#1d2a25">① 电荷产生电场</text>
<g stroke="#d0453a" stroke-width="2"><line x1="100" y1="100" x2="160" y2="100" marker-end="url(#r)"/><line x1="100" y1="100" x2="40" y2="100" marker-end="url(#r)"/><line x1="100" y1="100" x2="100" y2="45" marker-end="url(#r)"/><line x1="100" y1="100" x2="100" y2="155" marker-end="url(#r)"/><line x1="100" y1="100" x2="142" y2="58" marker-end="url(#r)"/><line x1="100" y1="100" x2="58" y2="58" marker-end="url(#r)"/><line x1="100" y1="100" x2="142" y2="142" marker-end="url(#r)"/><line x1="100" y1="100" x2="58" y2="142" marker-end="url(#r)"/></g>
<circle cx="100" cy="100" r="13" fill="#d0453a"/><text x="100" y="106" text-anchor="middle" fill="#ffffff" font-size="17">+</text>
<text x="180" y="90" fill="#1d2a25">电场线从</text>
<text x="180" y="110" fill="#1d2a25">正电荷发出</text>
<text x="320" y="28" fill="#1d2a25">② 没有单独的磁极</text>
<g fill="none" stroke="#3a7bd5" stroke-width="1.8"><ellipse cx="420" cy="100" rx="70" ry="30"/><ellipse cx="420" cy="100" rx="95" ry="55"/></g>
<rect x="380" y="90" width="40" height="20" fill="#d0453a"/><rect x="420" y="90" width="40" height="20" fill="#3a7bd5"/>
<text x="400" y="105" text-anchor="middle" fill="#ffffff" font-size="12">N</text><text x="440" y="105" text-anchor="middle" fill="#ffffff" font-size="12">S</text>
<text x="420" y="168" text-anchor="middle" fill="#1d2a25">磁感线总是闭合的</text>
<text x="20" y="198" fill="#1d2a25">③ 变化的磁场产生电场</text>
<g stroke="#3a7bd5" stroke-width="2.5"><line x1="110" y1="320" x2="110" y2="225" marker-end="url(#b)"/><line x1="140" y1="320" x2="140" y2="225" marker-end="url(#b)"/><line x1="170" y1="320" x2="170" y2="225" marker-end="url(#b)"/></g>
<ellipse cx="140" cy="272" rx="70" ry="18" fill="none" stroke="#d0453a" stroke-width="2.5"/>
<polygon points="146,285 134,290 146,295" fill="#d0453a"/>
<text x="185" y="232" fill="#3a7bd5">B 在增强</text>
<text x="215" y="300" fill="#d0453a">环绕的</text>
<text x="215" y="318" fill="#d0453a">电场 E</text>
<text x="320" y="198" fill="#1d2a25">④ 电流和变化的电场产生磁场</text>
<rect x="370" y="220" width="100" height="6" fill="#1d2a25"/><rect x="370" y="318" width="100" height="6" fill="#1d2a25"/>
<g stroke="#d0453a" stroke-width="2.5"><line x1="395" y1="230" x2="395" y2="312" marker-end="url(#r)"/><line x1="420" y1="230" x2="420" y2="312" marker-end="url(#r)"/><line x1="445" y1="230" x2="445" y2="312" marker-end="url(#r)"/></g>
<ellipse cx="420" cy="272" rx="72" ry="18" fill="none" stroke="#3a7bd5" stroke-width="2.5"/>
<polygon points="426,285 414,290 426,295" fill="#3a7bd5"/>
<text x="482" y="232" fill="#d0453a">充电时 E 在变</text>
<text x="500" y="300" fill="#3a7bd5">环绕的</text>
<text x="500" y="318" fill="#3a7bd5">磁场 B</text>
</svg>

**① 电场的高斯定律：电荷产生电场。**电场线从正电荷发出，终止于负电荷。用一个闭合的面把电荷包起来，穿出这个面的电场线“净条数”与面内的电荷量成正比。这和库仑定律说的是同一件事：电场的源头是电荷。

**② 磁场的高斯定律：没有单独的磁极。**磁感线没有起点也没有终点，总是闭合的。任意一个闭合面，穿进去多少条磁感线，就穿出来多少条。这就是为什么把磁铁折断永远得不到单独的 N 极。

**③ 法拉第定律：变化的磁场产生电场。**磁场变化时，周围会产生一圈圈环绕的电场，即使那里根本没有导线。有导线时，这个电场推动电荷形成感应电流，这就是电磁感应。环绕方向满足楞次定律的“阻碍变化”。

**④ 安培-麦克斯韦定律：电流和变化的电场都产生磁场。**电流产生环绕的磁场，这是奥斯特的发现。麦克斯韦补上的关键一块是：**变化的电场也产生磁场**。给电容器充电时，两块极板之间没有电荷流过，但电场在变化，那里同样存在环绕的磁场。

| 方程 | 一句话 | 来自哪里 |
|---|---|---|
| ① | 电荷产生电场 | 库仑定律、电场线 |
| ② | 磁感线闭合，没有磁单极 | 磁铁、磁感线 |
| ③ | 变化的磁场产生电场 | 法拉第的电磁感应 |
| ④ | 电流和变化的电场产生磁场 | 奥斯特 + 麦克斯韦的补充 |

## 互相激发：电磁波

把 ③ 和 ④ 放在一起看，出现了一种奇妙的对称：变化的磁场产生电场，变化的电场产生磁场。

设想某处的电场突然变化（比如天线里的电子来回振荡）。变化的电场在旁边激发出变化的磁场；这个变化的磁场又在更远处激发出变化的电场；新的电场再激发磁场……电场和磁场像接力一样，一环套一环向外传播出去，不再需要电荷和电流跟着走。这就是**电磁波**。

<svg viewBox="0 0 600 270" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<g stroke="#d0453a" stroke-width="1" stroke-opacity="0.6"><line x1="50.0" y1="130" x2="50.0" y2="110.6"/><line x1="70.0" y1="130" x2="70.0" y2="77.0"/><line x1="90.0" y1="130" x2="90.0" y2="57.6"/><line x1="110.0" y1="130" x2="110.0" y2="57.6"/><line x1="130.0" y1="130" x2="130.0" y2="77.0"/><line x1="150.0" y1="130" x2="150.0" y2="110.6"/><line x1="180.0" y1="130" x2="180.0" y2="167.5"/><line x1="200.0" y1="130" x2="200.0" y2="195.0"/><line x1="220.0" y1="130" x2="220.0" y2="205.0"/><line x1="240.0" y1="130" x2="240.0" y2="195.0"/><line x1="260.0" y1="130" x2="260.0" y2="167.5"/><line x1="290.0" y1="130" x2="290.0" y2="110.6"/><line x1="310.0" y1="130" x2="310.0" y2="77.0"/><line x1="330.0" y1="130" x2="330.0" y2="57.6"/><line x1="350.0" y1="130" x2="350.0" y2="57.6"/><line x1="370.0" y1="130" x2="370.0" y2="77.0"/><line x1="390.0" y1="130" x2="390.0" y2="110.6"/><line x1="420.0" y1="130" x2="420.0" y2="167.5"/><line x1="440.0" y1="130" x2="440.0" y2="195.0"/><line x1="460.0" y1="130" x2="460.0" y2="205.0"/><line x1="480.0" y1="130" x2="480.0" y2="195.0"/><line x1="500.0" y1="130" x2="500.0" y2="167.5"/></g>
<g stroke="#3a7bd5" stroke-width="1" stroke-opacity="0.6"><line x1="50.0" y1="130" x2="39.3" y2="138.2"/><line x1="70.0" y1="130" x2="40.8" y2="152.3"/><line x1="90.0" y1="130" x2="50.2" y2="160.4"/><line x1="110.0" y1="130" x2="70.2" y2="160.4"/><line x1="130.0" y1="130" x2="100.8" y2="152.3"/><line x1="150.0" y1="130" x2="139.3" y2="138.2"/><line x1="180.0" y1="130" x2="200.6" y2="114.3"/><line x1="200.0" y1="130" x2="235.7" y2="102.7"/><line x1="220.0" y1="130" x2="261.2" y2="98.5"/><line x1="240.0" y1="130" x2="275.7" y2="102.7"/><line x1="260.0" y1="130" x2="280.6" y2="114.3"/><line x1="290.0" y1="130" x2="279.3" y2="138.2"/><line x1="310.0" y1="130" x2="280.8" y2="152.3"/><line x1="330.0" y1="130" x2="290.2" y2="160.4"/><line x1="350.0" y1="130" x2="310.2" y2="160.4"/><line x1="370.0" y1="130" x2="340.8" y2="152.3"/><line x1="390.0" y1="130" x2="379.3" y2="138.2"/><line x1="420.0" y1="130" x2="440.6" y2="114.2"/><line x1="440.0" y1="130" x2="475.7" y2="102.7"/><line x1="460.0" y1="130" x2="501.2" y2="98.5"/><line x1="480.0" y1="130" x2="515.7" y2="102.7"/><line x1="500.0" y1="130" x2="520.6" y2="114.2"/></g>
<polyline points="40.0,130.0 46.0,118.3 52.0,106.8 58.0,96.0 64.0,85.9 70.0,77.0 76.0,69.3 82.0,63.2 88.0,58.7 94.0,55.9 100.0,55.0 106.0,55.9 112.0,58.7 118.0,63.2 124.0,69.3 130.0,77.0 136.0,85.9 142.0,96.0 148.0,106.8 154.0,118.3 160.0,130.0 166.0,141.7 172.0,153.2 178.0,164.0 184.0,174.1 190.0,183.0 196.0,190.7 202.0,196.8 208.0,201.3 214.0,204.1 220.0,205.0 226.0,204.1 232.0,201.3 238.0,196.8 244.0,190.7 250.0,183.0 256.0,174.1 262.0,164.0 268.0,153.2 274.0,141.7 280.0,130.0 286.0,118.3 292.0,106.8 298.0,96.0 304.0,85.9 310.0,77.0 316.0,69.3 322.0,63.2 328.0,58.7 334.0,55.9 340.0,55.0 346.0,55.9 352.0,58.7 358.0,63.2 364.0,69.3 370.0,77.0 376.0,85.9 382.0,96.0 388.0,106.8 394.0,118.3 400.0,130.0 406.0,141.7 412.0,153.2 418.0,164.0 424.0,174.1 430.0,183.0 436.0,190.7 442.0,196.8 448.0,201.3 454.0,204.1 460.0,205.0 466.0,204.1 472.0,201.3 478.0,196.8 484.0,190.7 490.0,183.0 496.0,174.1 502.0,164.0 508.0,153.2 514.0,141.7 520.0,130.0" fill="none" stroke="#d0453a" stroke-width="2.5"/>
<polyline points="40.0,130.0 39.5,134.9 39.3,139.7 39.3,144.3 39.8,148.5 40.8,152.3 42.6,155.5 45.2,158.1 48.8,160.0 53.3,161.1 58.8,161.5 65.3,161.1 72.8,160.0 81.2,158.1 90.6,155.5 100.8,152.3 111.8,148.5 123.3,144.3 135.3,139.7 147.5,134.9 160.0,130.0 172.5,125.1 184.7,120.3 196.7,115.7 208.2,111.5 219.2,107.7 229.4,104.5 238.8,101.9 247.2,100.0 254.7,98.9 261.2,98.5 266.7,98.9 271.2,100.0 274.8,101.9 277.4,104.5 279.2,107.7 280.2,111.5 280.7,115.7 280.7,120.3 280.5,125.1 280.0,130.0 279.5,134.9 279.3,139.7 279.3,144.3 279.8,148.5 280.8,152.3 282.6,155.5 285.2,158.1 288.8,160.0 293.3,161.1 298.8,161.5 305.3,161.1 312.8,160.0 321.2,158.1 330.6,155.5 340.8,152.3 351.8,148.5 363.3,144.3 375.3,139.7 387.5,134.9 400.0,130.0 412.5,125.1 424.7,120.3 436.7,115.7 448.2,111.5 459.2,107.7 469.4,104.5 478.8,101.9 487.2,100.0 494.7,98.9 501.2,98.5 506.7,98.9 511.2,100.0 514.8,101.9 517.4,104.5 519.2,107.7 520.2,111.5 520.7,115.7 520.7,120.3 520.5,125.1 520.0,130.0" fill="none" stroke="#3a7bd5" stroke-width="2.5"/>
<line x1="30" y1="130" x2="580" y2="130" stroke="#1d2a25" stroke-width="2" marker-end="url(#k)"/>
<text x="592" y="162" text-anchor="end" fill="#1d2a25">传播方向 c</text>
<text x="100" y="40" fill="#d0453a">电场 E（竖直方向振动）</text>
<text x="200" y="250" fill="#3a7bd5">磁场 B（水平方向振动，与 E 垂直）</text>
<line x1="280" y1="212" x2="520" y2="212" stroke="#1d2a25"/>
<line x1="280" y1="206" x2="280" y2="218" stroke="#1d2a25"/><line x1="520" y1="206" x2="520" y2="218" stroke="#1d2a25"/>
<text x="400" y="206" text-anchor="middle" fill="#1d2a25">一个波长 λ</text>
</svg>

电磁波的特点：

- 电场 E 和磁场 B 互相垂直，并且都与传播方向垂直，所以电磁波是**横波**。
- 它不需要介质，可以在真空中传播。
- 由方程可以算出它在真空中的速度：`c = 1 / sqrt(μ0*ε0)`。ε0 是电学测量中出现的常量（库仑定律里的 k 就等于 `1/(4π*ε0)`），μ0 是磁学测量中出现的常量。两个都是在实验室里用电荷、电流测出来的，与光毫无关系。

## 光是电磁波

麦克斯韦把 ε0 和 μ0 代进去，得到约 3 × 10^8 m/s（下面的例题会把这个数算出来）。这正是当时已经测得的光速！他断定：**光就是一种电磁波**。这是物理学史上最伟大的统一之一：电、磁、光原来是同一回事。

1887 年，赫兹用电火花在实验室里产生并接收到了电磁波，证实了它和光一样会反射、折射，速度也等于光速。几年后，无线电通信就诞生了。今天的广播、手机信号、Wi-Fi、微波炉、X 光，都是麦克斯韦方程组的后代。

## 常见错误

- 以为电磁波要靠空气传播。它不需要任何介质，真空中传得最好。
- 以为只有导线里才有感应电场。变化的磁场在空间各处都产生电场，导线只是让它推出了电流。
- 以为静止的电荷周围有磁场。静止电荷只有电场；电荷运动或电场变化才有磁场。

### 自测

1. 哪个方程说明不存在单独的磁极？
2. 麦克斯韦为什么认为光是电磁波？
3. 电磁波中电场、磁场和传播方向三者是什么关系？

答案：1. 磁场的高斯定律（磁感线总是闭合）。2. 他由方程算出的电磁波速度，只用到电学和磁学测得的常量，结果恰好等于测得的光速。3. 两两互相垂直，所以电磁波是横波。
""",
        "机械波": """## 波浪来了，树叶却没走

往平静的池塘扔一块石头，一圈圈水波向外扩散。水面上漂着的一片树叶，波经过时只是上下起伏，并没有被波带到岸边。体育场里观众站起又坐下，“人浪”绕场一周，但每个人都留在自己的座位上。

这就是波的本质：**波传播的是振动的形式和能量，介质本身并不随波前进。**每一小部分介质只在自己原来的位置附近来回振动，并带动旁边的部分跟着振动，振动就这样一个接一个传了出去。海啸能在大洋上传播几千千米、摧毁远方的海岸，靠的正是波携带的能量，而不是一整片海水冲过去。

产生机械波需要两个条件：**振源**（引起振动的东西）和**介质**（传播振动的物质，如绳子、水、空气、岩石）。

## 横波与纵波

<svg viewBox="0 0 600 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker>
<marker id="o" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#d08a1d"/></marker></defs>
<text x="20" y="20" fill="#1d2a25">横波：绳上各点只上下振动，波形向右传</text>
<line x1="30" y1="90" x2="570" y2="90" stroke="#1d2a25" stroke-dasharray="2,4"/>
<polyline points="40,90.0 45,84.5 50,79.2 55,74.1 60,69.4 65,65.3 70,61.7 75,58.8 80,56.7 85,55.4 90,55.0 95,55.4 100,56.7 105,58.8 110,61.7 115,65.3 120,69.4 125,74.1 130,79.2 135,84.5 140,90.0 145,95.5 150,100.8 155,105.9 160,110.6 165,114.7 170,118.3 175,121.2 180,123.3 185,124.6 190,125.0 195,124.6 200,123.3 205,121.2 210,118.3 215,114.7 220,110.6 225,105.9 230,100.8 235,95.5 240,90.0 245,84.5 250,79.2 255,74.1 260,69.4 265,65.3 270,61.7 275,58.8 280,56.7 285,55.4 290,55.0 295,55.4 300,56.7 305,58.8 310,61.7 315,65.3 320,69.4 325,74.1 330,79.2 335,84.5 340,90.0 345,95.5 350,100.8 355,105.9 360,110.6 365,114.7 370,118.3 375,121.2 380,123.3 385,124.6 390,125.0 395,124.6 400,123.3 405,121.2 410,118.3 415,114.7 420,110.6 425,105.9 430,100.8 435,95.5 440,90.0 445,84.5 450,79.2 455,74.1 460,69.4 465,65.3 470,61.7 475,58.8 480,56.7 485,55.4 490,55.0 495,55.4 500,56.7 505,58.8 510,61.7 515,65.3 520,69.4 525,74.1 530,79.2 535,84.5 540,90.0 545,95.5 550,100.8 555,105.9 560,110.6" fill="none" stroke="#3a7bd5" stroke-width="3"/>
<g stroke="#d08a1d" stroke-width="2"><line x1="140" y1="112" x2="140" y2="68" marker-start="url(#o)" marker-end="url(#o)"/><line x1="190" y1="147" x2="190" y2="103" marker-start="url(#o)" marker-end="url(#o)"/><line x1="240" y1="112" x2="240" y2="68" marker-start="url(#o)" marker-end="url(#o)"/></g><circle cx="140" cy="90.0" r="4.5" fill="#d08a1d"/><circle cx="190" cy="125.0" r="4.5" fill="#d08a1d"/><circle cx="240" cy="90.0" r="4.5" fill="#d08a1d"/>
<line x1="90" y1="150" x2="290" y2="150" stroke="#1d2a25"/><line x1="90" y1="143" x2="90" y2="157" stroke="#1d2a25"/><line x1="290" y1="143" x2="290" y2="157" stroke="#1d2a25"/>
<line x1="90" y1="58" x2="90" y2="143" stroke="#1d2a25" stroke-dasharray="2,3"/><line x1="290" y1="58" x2="290" y2="143" stroke="#1d2a25" stroke-dasharray="2,3"/>
<text x="190" y="172" text-anchor="middle" fill="#1d2a25">波长 λ（相邻两个波峰的距离）</text>
<line x1="490" y1="90" x2="490" y2="55" stroke="#d0453a" stroke-width="2"/>
<text x="498" y="76" fill="#d0453a">振幅 A</text>
<line x1="470" y1="150" x2="560" y2="150" stroke="#1d2a25" stroke-width="2.5" marker-end="url(#k)"/>
<text x="470" y="172" fill="#1d2a25">传播方向</text>
<text x="20" y="204" fill="#1d2a25">纵波（弹簧、声音）：各圈前后振动，形成疏密相间</text>
<g stroke="#2f8f5b" stroke-width="2.2"><line x1="40.0" y1="218" x2="40.0" y2="266"/><line x1="51.5" y1="218" x2="51.5" y2="266"/><line x1="62.7" y1="218" x2="62.7" y2="266"/><line x1="73.6" y1="218" x2="73.6" y2="266"/><line x1="83.8" y1="218" x2="83.8" y2="266"/><line x1="93.3" y1="218" x2="93.3" y2="266"/><line x1="102.0" y1="218" x2="102.0" y2="266"/><line x1="109.8" y1="218" x2="109.8" y2="266"/><line x1="116.7" y1="218" x2="116.7" y2="266"/><line x1="122.8" y1="218" x2="122.8" y2="266"/><line x1="128.2" y1="218" x2="128.2" y2="266"/><line x1="133.2" y1="218" x2="133.2" y2="266"/><line x1="137.8" y1="218" x2="137.8" y2="266"/><line x1="142.2" y1="218" x2="142.2" y2="266"/><line x1="146.8" y1="218" x2="146.8" y2="266"/><line x1="151.8" y1="218" x2="151.8" y2="266"/><line x1="157.2" y1="218" x2="157.2" y2="266"/><line x1="163.3" y1="218" x2="163.3" y2="266"/><line x1="170.2" y1="218" x2="170.2" y2="266"/><line x1="178.0" y1="218" x2="178.0" y2="266"/><line x1="186.7" y1="218" x2="186.7" y2="266"/><line x1="196.2" y1="218" x2="196.2" y2="266"/><line x1="206.4" y1="218" x2="206.4" y2="266"/><line x1="217.3" y1="218" x2="217.3" y2="266"/><line x1="228.5" y1="218" x2="228.5" y2="266"/><line x1="240.0" y1="218" x2="240.0" y2="266"/><line x1="251.5" y1="218" x2="251.5" y2="266"/><line x1="262.7" y1="218" x2="262.7" y2="266"/><line x1="273.6" y1="218" x2="273.6" y2="266"/><line x1="283.8" y1="218" x2="283.8" y2="266"/><line x1="293.3" y1="218" x2="293.3" y2="266"/><line x1="302.0" y1="218" x2="302.0" y2="266"/><line x1="309.8" y1="218" x2="309.8" y2="266"/><line x1="316.7" y1="218" x2="316.7" y2="266"/><line x1="322.8" y1="218" x2="322.8" y2="266"/><line x1="328.2" y1="218" x2="328.2" y2="266"/><line x1="333.2" y1="218" x2="333.2" y2="266"/><line x1="337.8" y1="218" x2="337.8" y2="266"/><line x1="342.2" y1="218" x2="342.2" y2="266"/><line x1="346.8" y1="218" x2="346.8" y2="266"/><line x1="351.8" y1="218" x2="351.8" y2="266"/><line x1="357.2" y1="218" x2="357.2" y2="266"/><line x1="363.3" y1="218" x2="363.3" y2="266"/><line x1="370.2" y1="218" x2="370.2" y2="266"/><line x1="378.0" y1="218" x2="378.0" y2="266"/><line x1="386.7" y1="218" x2="386.7" y2="266"/><line x1="396.2" y1="218" x2="396.2" y2="266"/><line x1="406.4" y1="218" x2="406.4" y2="266"/><line x1="417.3" y1="218" x2="417.3" y2="266"/><line x1="428.5" y1="218" x2="428.5" y2="266"/><line x1="440.0" y1="218" x2="440.0" y2="266"/><line x1="451.5" y1="218" x2="451.5" y2="266"/><line x1="462.7" y1="218" x2="462.7" y2="266"/><line x1="473.6" y1="218" x2="473.6" y2="266"/><line x1="483.8" y1="218" x2="483.8" y2="266"/><line x1="493.3" y1="218" x2="493.3" y2="266"/><line x1="502.0" y1="218" x2="502.0" y2="266"/><line x1="509.8" y1="218" x2="509.8" y2="266"/><line x1="516.7" y1="218" x2="516.7" y2="266"/><line x1="522.8" y1="218" x2="522.8" y2="266"/><line x1="528.2" y1="218" x2="528.2" y2="266"/><line x1="533.2" y1="218" x2="533.2" y2="266"/><line x1="537.8" y1="218" x2="537.8" y2="266"/><line x1="542.2" y1="218" x2="542.2" y2="266"/><line x1="546.8" y1="218" x2="546.8" y2="266"/><line x1="551.8" y1="218" x2="551.8" y2="266"/></g>
<text x="140" y="290" text-anchor="middle" fill="#2f8f5b">密部</text>
<text x="340" y="290" text-anchor="middle" fill="#2f8f5b">密部</text>
<text x="240" y="290" text-anchor="middle" fill="#2f8f5b">疏部</text>
<text x="440" y="290" text-anchor="middle" fill="#2f8f5b">疏部</text>
<line x1="470" y1="314" x2="560" y2="314" stroke="#1d2a25" stroke-width="2.5" marker-end="url(#k)"/>
<text x="460" y="319" text-anchor="end" fill="#1d2a25">传播方向</text>
</svg>

- **横波**：介质各点的振动方向与波的传播方向**垂直**。抖动一根长绳，绳上出现一个个凸起的**波峰**和凹下的**波谷**向前跑。
- **纵波**：振动方向与传播方向**平行**。把一根长弹簧（彩虹圈）的一端前后推拉，弹簧上出现一段段挤紧的**密部**和拉开的**疏部**向前传。声音就是空气中的纵波。

气体和液体只能传纵波（它们无法抵抗“错动”，传不了横向的振动），固体两种都能传。地震时，纵波（P 波）在地壳中约 6 km/s，横波（S 波）约 3.5 km/s，纵波先到，人先感到上下颠，后感到左右晃。地震预警正是利用了这个时间差。

## 波长、频率、波速

- **振幅 A**：质点离开平衡位置的最大距离，m。振幅越大，波携带的能量越多。
- **周期 T**：每个质点完成一次全振动的时间，s；**频率 f = 1/T**，单位 Hz。
- **波长 λ**（读作“兰姆达”）：相邻两个波峰（或两个密部）之间的距离，m。
- **波速 v**：波形向前传播的速度，m/s。

每过一个周期 T，波源完成一次振动，波形恰好向前推进一个波长 λ。所以：

`v = λ / T = λ*f`

**例 1：**海面上每隔 2 s 有一个浪峰经过船头，相邻浪峰相距 3 m，则 `v = 3 ÷ 2 = 1.5 m/s`。

**例 2：**空气中声速约 340 m/s，440 Hz 的“拉”音波长 `λ = 340 ÷ 440 ≈ 0.77 m`。

要点：**波速由介质决定，频率由波源决定。**波从一种介质进入另一种介质时，频率不变，波速变了，波长跟着变。

## 波的叠加

两列波相遇时，在重叠的地方，介质质点的位移等于两列波各自引起的位移之**和**，这叫**叠加原理**。

- 波峰遇上波峰，振动加强；波峰遇上波谷，互相抵消。
- 相遇过后，两列波各自保持原来的形状继续前进，好像从没碰见过。两束手电筒的光交叉，互不干扰；房间里很多人同时说话，你仍能分辨每个人的声音。

降噪耳机就是利用叠加：麦克风采集外界噪声，耳机发出一个波峰波谷正好相反的声波，二者叠加后相互抵消。

## 驻波

让一列波沿绳子传到固定端反射回来，入射波和反射波频率相同、方向相反，叠加后会出现一种奇特的图样：有些点始终不动，叫**波节**；有些点振动最强，叫**波腹**。波形不再向前跑，只在原地起伏，所以叫**驻波**。

<svg viewBox="0 0 600 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<rect x="92" y="20" width="8" height="240" fill="#1d2a25"/><rect x="500" y="20" width="8" height="240" fill="#1d2a25"/>
<line x1="100" y1="60" x2="500" y2="60" stroke="#1d2a25" stroke-dasharray="2,4"/>
<polyline points="100,60.0 108,58.2 116,56.5 124,54.8 132,53.0 140,51.3 148,49.7 156,48.1 164,46.5 172,45.0 180,43.5 188,42.2 196,40.8 204,39.6 212,38.4 220,37.3 228,36.4 236,35.5 244,34.7 252,34.0 260,33.4 268,32.9 276,32.5 284,32.2 292,32.1 300,32.0 308,32.1 316,32.2 324,32.5 332,32.9 340,33.4 348,34.0 356,34.7 364,35.5 372,36.4 380,37.3 388,38.4 396,39.6 404,40.8 412,42.2 420,43.5 428,45.0 436,46.5 444,48.1 452,49.7 460,51.3 468,53.0 476,54.8 484,56.5 492,58.2 500,60.0" fill="none" stroke="#3a7bd5" stroke-width="2.5"/>
<polyline points="100,60.0 108,61.8 116,63.5 124,65.2 132,67.0 140,68.7 148,70.3 156,71.9 164,73.5 172,75.0 180,76.5 188,77.8 196,79.2 204,80.4 212,81.6 220,82.7 228,83.6 236,84.5 244,85.3 252,86.0 260,86.6 268,87.1 276,87.5 284,87.8 292,87.9 300,88.0 308,87.9 316,87.8 324,87.5 332,87.1 340,86.6 348,86.0 356,85.3 364,84.5 372,83.6 380,82.7 388,81.6 396,80.4 404,79.2 412,77.8 420,76.5 428,75.0 436,73.5 444,71.9 452,70.3 460,68.7 468,67.0 476,65.2 484,63.5 492,61.8 500,60.0" fill="none" stroke="#3a7bd5" stroke-width="2" stroke-dasharray="6,4"/><circle cx="100" cy="60" r="4.5" fill="#d0453a"/><circle cx="500" cy="60" r="4.5" fill="#d0453a"/>
<text x="20" y="54" fill="#1d2a25">n = 1</text><text x="20" y="74" fill="#1d2a25">L = λ/2</text>
<text x="515" y="65" fill="#1d2a25">频率 f1</text><line x1="100" y1="150" x2="500" y2="150" stroke="#1d2a25" stroke-dasharray="2,4"/>
<polyline points="100,150.0 108,146.5 116,143.0 124,139.7 132,136.5 140,133.5 148,130.8 156,128.4 164,126.4 172,124.7 180,123.4 188,122.5 196,122.1 204,122.1 212,122.5 220,123.4 228,124.7 236,126.4 244,128.4 252,130.8 260,133.5 268,136.5 276,139.7 284,143.0 292,146.5 300,150.0 308,153.5 316,157.0 324,160.3 332,163.5 340,166.5 348,169.2 356,171.6 364,173.6 372,175.3 380,176.6 388,177.5 396,177.9 404,177.9 412,177.5 420,176.6 428,175.3 436,173.6 444,171.6 452,169.2 460,166.5 468,163.5 476,160.3 484,157.0 492,153.5 500,150.0" fill="none" stroke="#3a7bd5" stroke-width="2.5"/>
<polyline points="100,150.0 108,153.5 116,157.0 124,160.3 132,163.5 140,166.5 148,169.2 156,171.6 164,173.6 172,175.3 180,176.6 188,177.5 196,177.9 204,177.9 212,177.5 220,176.6 228,175.3 236,173.6 244,171.6 252,169.2 260,166.5 268,163.5 276,160.3 284,157.0 292,153.5 300,150.0 308,146.5 316,143.0 324,139.7 332,136.5 340,133.5 348,130.8 356,128.4 364,126.4 372,124.7 380,123.4 388,122.5 396,122.1 404,122.1 412,122.5 420,123.4 428,124.7 436,126.4 444,128.4 452,130.8 460,133.5 468,136.5 476,139.7 484,143.0 492,146.5 500,150.0" fill="none" stroke="#3a7bd5" stroke-width="2" stroke-dasharray="6,4"/><circle cx="100" cy="150" r="4.5" fill="#d0453a"/><circle cx="300" cy="150" r="4.5" fill="#d0453a"/><circle cx="500" cy="150" r="4.5" fill="#d0453a"/>
<text x="20" y="144" fill="#1d2a25">n = 2</text><text x="20" y="164" fill="#1d2a25">L = λ</text>
<text x="515" y="155" fill="#1d2a25">频率 2f1</text><line x1="100" y1="240" x2="500" y2="240" stroke="#1d2a25" stroke-dasharray="2,4"/>
<polyline points="100,240.0 108,234.8 116,229.7 124,225.0 132,220.8 140,217.3 148,214.7 156,212.9 164,212.1 172,212.2 180,213.4 188,215.5 196,218.4 204,222.2 212,226.5 220,231.3 228,236.5 236,241.8 244,247.0 252,251.9 260,256.5 268,260.4 276,263.6 284,266.0 292,267.5 300,268.0 308,267.5 316,266.0 324,263.6 332,260.4 340,256.5 348,251.9 356,247.0 364,241.8 372,236.5 380,231.3 388,226.5 396,222.2 404,218.4 412,215.5 420,213.4 428,212.2 436,212.1 444,212.9 452,214.7 460,217.3 468,220.8 476,225.0 484,229.7 492,234.8 500,240.0" fill="none" stroke="#3a7bd5" stroke-width="2.5"/>
<polyline points="100,240.0 108,245.2 116,250.3 124,255.0 132,259.2 140,262.7 148,265.3 156,267.1 164,267.9 172,267.8 180,266.6 188,264.5 196,261.6 204,257.8 212,253.5 220,248.7 228,243.5 236,238.2 244,233.0 252,228.1 260,223.5 268,219.6 276,216.4 284,214.0 292,212.5 300,212.0 308,212.5 316,214.0 324,216.4 332,219.6 340,223.5 348,228.1 356,233.0 364,238.2 372,243.5 380,248.7 388,253.5 396,257.8 404,261.6 412,264.5 420,266.6 428,267.8 436,267.9 444,267.1 452,265.3 460,262.7 468,259.2 476,255.0 484,250.3 492,245.2 500,240.0" fill="none" stroke="#3a7bd5" stroke-width="2" stroke-dasharray="6,4"/><circle cx="100" cy="240" r="4.5" fill="#d0453a"/><circle cx="233" cy="240" r="4.5" fill="#d0453a"/><circle cx="367" cy="240" r="4.5" fill="#d0453a"/><circle cx="500" cy="240" r="4.5" fill="#d0453a"/>
<text x="20" y="234" fill="#1d2a25">n = 3</text><text x="20" y="254" fill="#1d2a25">L = 3λ/2</text>
<text x="515" y="245" fill="#1d2a25">频率 3f1</text>
<text x="300" y="196" text-anchor="middle" fill="#d0453a">● 波节：始终不动</text>
<text x="300" y="290" text-anchor="middle" fill="#1d2a25">两端固定的弦：实线和虚线是振动的两个极端位置，中间鼓起处是波腹</text>
</svg>

相邻两个波节相距半个波长 λ/2。两端固定的弦，两端必须是波节，所以弦长 L 只能装下整数个半波长：

`L = n*λ/2`，即 `λ = 2L/n`，`f = n*v/(2L)`，n = 1, 2, 3……

所以一根弦只能以一系列特定的频率振动：最低的 f1 叫**基频**，其余是它的整数倍，叫**谐波**（泛音）。吉他、二胡、钢琴就是靠弦上的驻波发声；按住弦改变 L，或拧紧弦改变 v，音高就变了。下面的例题会用吉他弦把这几个关系算一遍。

## 常见错误

- 以为介质跟着波一起跑。跑的是振动的形式和能量。
- 以为提高频率能让波跑得更快。同一介质中波速基本不变，频率越高，波长越短。
- 把质点的振动速度和波的传播速度混为一谈。前者时刻在变，后者是常数。

### 自测

1. 某列波的波速 340 m/s，频率 170 Hz，波长是多少？
2. 水波经过时，水面上的树叶会随波漂走吗？
3. 两端固定、长 1 m 的弦，第三谐波（n = 3）的波长是多少？

答案：1. λ = 340 ÷ 170 = 2 m。2. 基本不会，它只在原地上下振动。3. λ = 2 × 1 ÷ 3 ≈ 0.67 m。
""",
        "声音": """## 声音是怎样传过来的

说话时摸摸喉咙，能感到声带在振动；音箱的纸盆在前后抖动；敲一下鼓，鼓面在颤。**声音由振动产生。**振动的物体推挤旁边的空气，使空气一会儿被压紧（密部）、一会儿变稀疏（疏部），这种疏密变化一层层向外传开，传到耳朵里推动鼓膜，我们就听到了声音。所以，**声音是空气中的纵波**。

声音的传播需要介质。把正在响的闹钟放进玻璃罩，抽出空气，铃声越来越小，最后听不见。太空中没有空气，再大的爆炸也是无声的。声音也能在液体和固体中传播，而且更快：

- 空气中约 340 m/s（15 ℃ 时；温度每升高 1 ℃ 约快 0.6 m/s）
- 水中约 1500 m/s
- 钢铁中约 5000 m/s 以上

光速约 3 × 10^8 m/s，比声速快近百万倍。看到闪电后数一数几秒听到雷声，乘以 340 m 就是雷电离你的距离：隔 3 s，约 1 km。

## 音调、响度、音色

<svg viewBox="0 0 600 370" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<line x1="180" y1="55" x2="580" y2="55" stroke="#1d2a25" stroke-dasharray="2,4"/><polyline points="180,55.0 184,50.9 188,46.9 192,43.2 196,39.9 200,37.2 204,35.1 208,33.7 212,33.0 216,33.2 220,34.1 224,35.7 228,38.0 232,41.0 236,44.4 240,48.2 244,52.2 248,56.4 252,60.5 256,64.4 260,67.9 264,71.0 268,73.6 272,75.5 276,76.6 280,77.0 284,76.6 288,75.5 292,73.6 296,71.0 300,67.9 304,64.4 308,60.5 312,56.4 316,52.2 320,48.2 324,44.4 328,41.0 332,38.0 336,35.7 340,34.1 344,33.2 348,33.0 352,33.7 356,35.1 360,37.2 364,39.9 368,43.2 372,46.9 376,50.9 380,55.0 384,59.1 388,63.1 392,66.8 396,70.1 400,72.8 404,74.9 408,76.3 412,77.0 416,76.8 420,75.9 424,74.3 428,72.0 432,69.0 436,65.6 440,61.8 444,57.8 448,53.6 452,49.5 456,45.6 460,42.1 464,39.0 468,36.4 472,34.5 476,33.4 480,33.0 484,33.4 488,34.5 492,36.4 496,39.0 500,42.1 504,45.6 508,49.5 512,53.6 516,57.8 520,61.8 524,65.6 528,69.0 532,72.0 536,74.3 540,75.9 544,76.8 548,77.0 552,76.3 556,74.9 560,72.8 564,70.1 568,66.8 572,63.1 576,59.1 580,55.0" fill="none" stroke="#3a7bd5" stroke-width="2.5"/><text x="16" y="60" fill="#3a7bd5">基准</text><line x1="180" y1="140" x2="580" y2="140" stroke="#1d2a25" stroke-dasharray="2,4"/><polyline points="180,140.0 184,131.9 188,124.9 192,120.1 196,118.0 200,119.1 204,123.0 208,129.4 212,137.2 216,145.5 220,152.9 224,158.6 228,161.6 232,161.6 236,158.6 240,152.9 244,145.5 248,137.2 252,129.4 256,123.0 260,119.1 264,118.0 268,120.1 272,124.9 276,131.9 280,140.0 284,148.1 288,155.1 292,159.9 296,162.0 300,160.9 304,157.0 308,150.6 312,142.8 316,134.5 320,127.1 324,121.4 328,118.4 332,118.4 336,121.4 340,127.1 344,134.5 348,142.8 352,150.6 356,157.0 360,160.9 364,162.0 368,159.9 372,155.1 376,148.1 380,140.0 384,131.9 388,124.9 392,120.1 396,118.0 400,119.1 404,123.0 408,129.4 412,137.2 416,145.5 420,152.9 424,158.6 428,161.6 432,161.6 436,158.6 440,152.9 444,145.5 448,137.2 452,129.4 456,123.0 460,119.1 464,118.0 468,120.1 472,124.9 476,131.9 480,140.0 484,148.1 488,155.1 492,159.9 496,162.0 500,160.9 504,157.0 508,150.6 512,142.8 516,134.5 520,127.1 524,121.4 528,118.4 532,118.4 536,121.4 540,127.1 544,134.5 548,142.8 552,150.6 556,157.0 560,160.9 564,162.0 568,159.9 572,155.1 576,148.1 580,140.0" fill="none" stroke="#d0453a" stroke-width="2.5"/><text x="16" y="145" fill="#d0453a">音调更高：频率大</text><line x1="180" y1="225" x2="580" y2="225" stroke="#1d2a25" stroke-dasharray="2,4"/><polyline points="180,225.0 184,217.9 188,211.0 192,204.6 196,199.0 200,194.3 204,190.6 208,188.2 212,187.1 216,187.3 220,188.9 224,191.7 228,195.7 232,200.8 236,206.7 240,213.3 244,220.2 248,227.4 252,234.5 256,241.2 260,247.3 264,252.7 268,257.1 272,260.3 276,262.3 280,263.0 284,262.3 288,260.3 292,257.1 296,252.7 300,247.3 304,241.2 308,234.5 312,227.4 316,220.2 320,213.3 324,206.7 328,200.8 332,195.7 336,191.7 340,188.9 344,187.3 348,187.1 352,188.2 356,190.6 360,194.3 364,199.0 368,204.6 372,211.0 376,217.9 380,225.0 384,232.1 388,239.0 392,245.4 396,251.0 400,255.7 404,259.4 408,261.8 412,262.9 416,262.7 420,261.1 424,258.3 428,254.3 432,249.2 436,243.3 440,236.7 444,229.8 448,222.6 452,215.5 456,208.8 460,202.7 464,197.3 468,192.9 472,189.7 476,187.7 480,187.0 484,187.7 488,189.7 492,192.9 496,197.3 500,202.7 504,208.8 508,215.5 512,222.6 516,229.8 520,236.7 524,243.3 528,249.2 532,254.3 536,258.3 540,261.1 544,262.7 548,262.9 552,261.8 556,259.4 560,255.7 564,251.0 568,245.4 572,239.0 576,232.1 580,225.0" fill="none" stroke="#2f8f5b" stroke-width="2.5"/><text x="16" y="230" fill="#2f8f5b">响度更大：振幅大</text><line x1="180" y1="310" x2="580" y2="310" stroke="#1d2a25" stroke-dasharray="2,4"/><polyline points="180,304.9 184,296.9 188,291.0 192,288.2 196,288.7 200,292.1 204,297.2 208,302.7 212,307.0 216,309.5 220,309.6 224,308.0 228,305.3 232,302.8 236,301.3 240,301.4 244,303.1 248,306.0 252,309.3 256,312.4 260,314.7 264,316.2 268,317.2 272,318.2 276,319.7 280,322.1 284,325.2 288,328.3 292,330.6 296,331.0 300,328.8 304,323.8 308,316.5 312,307.8 316,299.4 320,292.7 324,288.8 328,288.2 332,290.7 336,295.4 340,300.9 344,305.8 348,308.9 352,309.8 356,308.7 360,306.3 364,303.6 368,301.6 372,301.2 376,302.4 380,304.9 384,308.2 388,311.4 392,314.0 396,315.8 400,316.9 404,317.8 408,319.1 412,321.2 416,324.1 420,327.3 424,330.0 428,331.2 432,329.9 436,325.8 440,319.1 444,310.8 448,302.1 452,294.6 456,289.7 460,288.0 464,289.6 468,293.7 472,299.1 476,304.3 480,308.1 484,309.8 488,309.3 492,307.2 496,304.4 500,302.1 504,301.1 508,301.8 512,303.9 516,307.1 520,310.4 524,313.3 528,315.3 532,316.6 536,317.5 540,318.6 544,320.4 548,323.1 552,326.2 556,329.2 560,331.0 564,330.6 568,327.5 572,321.6 576,313.7 580,304.9" fill="none" stroke="#d08a1d" stroke-width="2.5"/><text x="16" y="315" fill="#d08a1d">音色不同：波形不同</text>
<text x="380" y="362" text-anchor="middle" fill="#1d2a25">横轴是时间，纵轴是某处空气压强的起伏（示意）</text>
</svg>

一个声音有三个特征，分别由声波的不同性质决定：

- **音调**（高低）由**频率**决定。频率越高，音调越高。女高音的频率比男低音高；“拉”音是 440 Hz，高八度就是频率加倍到 880 Hz。人耳能听到约 20 Hz 到 20000 Hz 的声音。低于 20 Hz 的叫次声波（地震、大象交流），高于 20000 Hz 的叫超声波（蝙蝠定位、医院的 B 超）。
- **响度**（大小）由**振幅**决定，还与离声源的远近有关。振幅越大，声波携带的能量越多，越响。
- **音色**（音质）由**波形**决定。同样是 440 Hz 的“拉”，钢琴和小提琴听起来完全不同：除了基频，乐器还同时发出许多频率为基频整数倍的泛音（上一课的谐波），各个泛音的强弱搭配不同，波形就不同。我们靠音色分辨不同的人和乐器。

## 分贝：给响度打分

声音的强弱用**声强** I（每平方米面积上每秒通过的声能，W/m^2）衡量。人耳能听到的范围大得惊人：最响的声音（开始让人耳痛）的声强是刚能听到的声音的约 10^12 倍。用这么大跨度的数字很不方便，而且人耳对声音的感觉也不是按倍数线性增加的。于是用对数刻度的**声强级**，单位分贝（dB）：

`L = 10 × log10(I / I0)`

I0 = 10^-12 W/m^2，是人耳刚能听到的声强，对应 0 dB。关键在于：

- 每增加 **10 dB**，声强变为 **10 倍**；增加 20 dB 是 100 倍，30 dB 是 1000 倍。
- 每增加约 **3 dB**，声强变为 **2 倍**。两台同样的机器一起开，比一台响 3 dB，而不是分贝数翻倍。

常见的声音：耳语约 30 dB，正常交谈约 60 dB，繁忙街道约 80 dB，演唱会约 110 dB，120 dB 以上会让人耳痛。长时间处在 85 dB 以上的环境中会损伤听力，戴耳机时音量不要开得太大。

## 共鸣

推秋千时，只有顺着秋千自己的节奏推，才能越荡越高。每个物体都有自己容易振动的频率，叫**固有频率**。外界驱动的频率与固有频率相同时，振幅变得最大，这叫**共振**；声音的共振叫**共鸣**。

- 两个频率相同的音叉，敲响一个，另一个会跟着响起来。
- 吉他、小提琴的木头琴身和里面的空气与琴弦共鸣，把微弱的弦振动放大成响亮的声音。
- 对着瓶口吹气会发出“呜呜”声，是瓶中空气柱在共鸣。一端封闭的管子，最低的共鸣是管长等于四分之一波长：一根 25 cm 长、一端封闭的管子，共鸣波长约 1 m，频率约 `340 ÷ 1 = 340 Hz`。往瓶里加水，空气柱变短，音调变高。
- 歌唱家用特定的音调能震碎玻璃杯，军队过桥要便步走，都与共振有关。

## 多普勒效应

<svg viewBox="0 0 620 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<g fill="none" stroke="#3a7bd5" stroke-width="2"><circle cx="270" cy="160" r="150"/><circle cx="285" cy="160" r="120"/><circle cx="300" cy="160" r="90"/><circle cx="315" cy="160" r="60"/><circle cx="330" cy="160" r="30"/></g>
<g fill="#1d2a25" fill-opacity="0.35"><circle cx="270" cy="160" r="3"/><circle cx="285" cy="160" r="3"/><circle cx="300" cy="160" r="3"/><circle cx="315" cy="160" r="3"/><circle cx="330" cy="160" r="3"/></g>
<circle cx="345" cy="160" r="9" fill="#d0453a"/>
<line x1="358" y1="160" x2="398" y2="160" stroke="#d0453a" stroke-width="3" marker-end="url(#k)"/>
<text x="345" y="140" text-anchor="middle" fill="#d0453a">声源</text>
<text x="440" y="140" fill="#1d2a25">前方：波面挤在一起，</text>
<text x="440" y="160" fill="#1d2a25">波长短，频率高，</text>
<text x="440" y="180" fill="#1d2a25">听到的音调变高</text>
<text x="10" y="140" fill="#1d2a25">后方：</text>
<text x="10" y="160" fill="#1d2a25">波长长，</text>
<text x="10" y="180" fill="#1d2a25">音调变低</text>
<text x="310" y="325" text-anchor="middle" fill="#1d2a25">小点：声源先前发出各个波面时的位置；每个圆是一个波面</text>
</svg>

救护车鸣笛开过身边时，音调会突然由高变低。这是因为声源在运动：它朝你开来时，每发出一个波面都比上一个离你更近，波面在前方被“挤”在一起，你听到的波长变短、频率变高；它远离时，后方的波面被“拉”开，频率变低。声源本身的频率并没有变。

声源以速度 vs 运动、听者静止时，听到的频率 `f' = f × v / (v ∓ vs)`，靠近取减号，远离取加号，v 是声速。听者运动、声源不动时也有类似效应：`f' = f × (v ± vo) / v`，vo 是听者的速度，靠近取加号。下面的例题会算出救护车靠近和远离时的具体频率。

多普勒效应用处很多：交警的测速雷达、医院的彩色多普勒超声测血流速度、天文学家根据星系光谱的偏移判断它们在远离还是靠近我们。

## 常见错误

- 把“声音大”说成“音调高”。响度看振幅，音调看频率。
- 以为分贝数翻倍，声音就强一倍。从 60 dB 到 120 dB，声强增加了 10^6 倍。
- 以为多普勒效应中声源的频率真的变了。变的只是听者接收到的频率。

### 自测

1. 看到闪电 5 s 后听到雷声，雷电离你大约多远？
2. 60 dB 和 90 dB 的声音，声强相差多少倍？
3. 钢琴和小提琴奏出同一个音，我们靠什么分辨它们？

答案：1. 340 × 5 = 1700 m，约 1.7 km。2. 相差 30 dB，即 10^3 = 1000 倍。3. 音色，即波形不同（泛音的组成不同）。
""",
        "光的反射与折射": """## 镜子、水池和眼镜

照镜子时，镜子里的你好像站在镜子后面；把筷子斜插进一碗水，筷子在水面处像被折断了；站在泳池边看，池水显得比实际浅；眼镜、相机、投影仪靠一块块透镜把光“掰弯”成像。这一课讲光遇到物体表面时的两种行为：**反射**和**折射**。

在均匀的介质中，光沿直线传播，所以有影子、小孔能成像。用一条带箭头的直线表示光的传播方向，叫**光线**。

## 反射定律与平面镜

光射到物体表面被反射回来。过入射点作一条垂直于表面的直线，叫**法线**。光线与法线的夹角叫入射角、反射角。**反射定律**：

- 反射光线、入射光线和法线在同一平面内，反射光线和入射光线分居法线两侧；
- **反射角等于入射角**。

镜面光滑，平行光反射后仍平行，叫镜面反射；纸、墙壁表面粗糙，光被反射到各个方向，叫漫反射。正是漫反射，让我们从各个角度都能看见不发光的物体。

**平面镜成像**：物体发出的光经镜子反射后进入眼睛，眼睛逆着光线看去，觉得光来自镜子后面的一点。所以平面镜成的是**虚像**（没有光真正会聚在那里），像与物大小相等，像到镜面的距离等于物到镜面的距离，左右相反。要在镜子里看到自己的全身，镜子只需要有身高的一半那么高。

## 折射定律

<svg viewBox="0 0 560 290" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d0453a"/></marker></defs>
<rect x="20" y="150" width="520" height="130" fill="#3a7bd5" fill-opacity="0.15"/>
<line x1="20" y1="150" x2="540" y2="150" stroke="#1d2a25" stroke-width="2"/>
<line x1="300" y1="30" x2="300" y2="280" stroke="#1d2a25" stroke-dasharray="6,5"/>
<text x="306" y="44" fill="#1d2a25">法线</text>
<line x1="208.1" y1="58.1" x2="298" y2="148" stroke="#d0453a" stroke-width="3" marker-end="url(#r)"/>
<line x1="300" y1="150" x2="391.9" y2="58.1" stroke="#d0453a" stroke-width="2" stroke-opacity="0.55" marker-end="url(#r)"/>
<line x1="300" y1="150" x2="369.1" y2="260.1" stroke="#d0453a" stroke-width="3" marker-end="url(#r)"/>
<path d="M300,110 A40,40 0 0 0 271.7,121.7" fill="none" stroke="#1d2a25"/>
<path d="M300,110 A40,40 0 0 1 328.3,121.7" fill="none" stroke="#1d2a25"/>
<path d="M300,195 A45,45 0 0 0 323.9,188.1" fill="none" stroke="#1d2a25"/>
<text x="250" y="104" fill="#1d2a25">θ1</text>
<text x="330" y="104" fill="#1d2a25">反射角</text>
<text x="312" y="222" fill="#1d2a25">θ2</text>
<text x="40" y="60" fill="#1d2a25">空气 n1 ≈ 1</text>
<text x="40" y="200" fill="#3a7bd5">水 n2 = 1.33</text>
<text x="120" y="110" fill="#d0453a">入射光</text>
<text x="400" y="70" fill="#d0453a" fill-opacity="0.8">反射光</text>
<text x="380" y="250" fill="#d0453a">折射光：偏向法线</text>
<text x="40" y="270" fill="#1d2a25">θ1 = 45° 时，θ2 ≈ 32°</text>
</svg>

光从一种介质斜射入另一种介质时，传播方向在界面处发生偏折，这叫**折射**。原因是光在不同介质中的速度不同。光在真空中速度为 c，在介质中速度为 v，定义介质的**折射率**：

`n = c / v`

n 总不小于 1。空气约 1.00，水 1.33，普通玻璃约 1.5，钻石 2.42。折射率越大，光在其中走得越慢：玻璃中光速约 `3 × 10^8 ÷ 1.5 = 2 × 10^8 m/s`。

**折射定律**（斯涅尔定律）：

`n1*sin(θ1) = n2*sin(θ2)`

θ1、θ2 分别是入射角和折射角，都是光线与**法线**的夹角。光从折射率小的介质进入折射率大的介质（如空气进入水），折射角小于入射角，光线**偏向法线**；反过来则偏离法线。光垂直射入时不偏折。

池水显得浅，就是因为水底的光射出水面时偏离法线，眼睛逆着折射光看去，觉得光来自更浅的地方。从正上方看，看起来的深度约为实际深度除以 1.33：2 m 深的水池看上去只有约 1.5 m，不要贸然跳下去。

## 全反射与光纤

光从水、玻璃这类折射率大的介质射向空气时，折射角比入射角大。入射角增大到某个值，折射角达到 90°，折射光贴着界面跑；入射角再大，就**完全没有折射光**，光全部被反射回来，这叫**全反射**。折射角正好等于 90° 时的入射角叫**临界角** θc：

`sin(θc) = n2 / n1`（n1 > n2）

玻璃射向空气：sin(θc) = 1/1.5，θc ≈ 41.8°。钻石 θc 只有约 24.4°，射进钻石的光在里面多次全反射才出来，所以它闪闪发亮。

<svg viewBox="0 0 600 170" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<rect x="40" y="40" width="520" height="90" fill="#2f8f5b" fill-opacity="0.12" stroke="#1d2a25"/>
<rect x="40" y="58" width="520" height="54" fill="#3a7bd5" fill-opacity="0.2"/>
<polyline points="40,85 102,58 220,112 338,58 456,112 560,64" fill="none" stroke="#d0453a" stroke-width="2.5"/>
<text x="160" y="28" text-anchor="middle" fill="#2f8f5b">外层包层：折射率较低</text>
<text x="440" y="28" text-anchor="middle" fill="#3a7bd5">中间纤芯：折射率较高</text>
<text x="300" y="155" text-anchor="middle" fill="#1d2a25">光每次以大于临界角的角度射到界面，全部反射回纤芯</text>
</svg>

**光纤**利用的就是全反射：细如发丝的玻璃纤芯外面包一层折射率略低的包层，光在纤芯内一次次全反射，沿着弯曲的光纤传到几十千米外而损失很小。今天的互联网数据，绝大部分都以光脉冲的形式在海底和地下的光纤里传输。医生用的内窥镜也是一束光纤。

## 透镜成像

中间厚、边缘薄的**凸透镜**能把平行光会聚到一点，这一点叫**焦点** F，焦点到透镜中心的距离叫**焦距** f。中间薄、边缘厚的**凹透镜**使光发散。

**作图**：从物体顶端画三条特殊光线中的两条，它们（或延长线）的交点就是像的顶端。

1. 平行于主光轴的光线，折射后通过另一侧的焦点；
2. 通过透镜中心（光心）的光线，方向不变；
3. 通过这一侧焦点的光线，折射后平行于主光轴。

<svg viewBox="0 0 560 260" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d08a1d"/></marker>
<marker id="g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#2f8f5b"/></marker></defs>
<line x1="20" y1="170" x2="540" y2="170" stroke="#1d2a25"/>
<path d="M300,60 Q322,170 300,240 Q278,170 300,60 Z" fill="#3a7bd5" fill-opacity="0.25" stroke="#3a7bd5" stroke-width="2"/>
<g fill="#1d2a25"><circle cx="240" cy="170" r="3.5"/><circle cx="360" cy="170" r="3.5"/><circle cx="180" cy="170" r="3.5"/><circle cx="420" cy="170" r="3.5"/></g>
<text x="240" y="190" text-anchor="middle" fill="#1d2a25">F</text><text x="360" y="190" text-anchor="middle" fill="#1d2a25">F</text>
<text x="180" y="190" text-anchor="middle" fill="#1d2a25">2F</text><text x="430" y="190" text-anchor="middle" fill="#1d2a25">2F</text>
<line x1="120" y1="170" x2="120" y2="112" stroke="#2f8f5b" stroke-width="3.5" marker-end="url(#g)"/>
<text x="120" y="98" text-anchor="middle" fill="#2f8f5b">物体</text>
<g stroke="#d0453a" stroke-width="2" fill="none">
<polyline points="120,110 300,110 400,210"/>
<line x1="120" y1="110" x2="410" y2="207"/>
<polyline points="120,110 300,200 400,200"/>
</g>
<line x1="390" y1="170" x2="390" y2="198" stroke="#d08a1d" stroke-width="3.5" marker-end="url(#k)"/>
<text x="398" y="234" fill="#d08a1d">倒立、缩小的实像</text>
<text x="20" y="40" fill="#1d2a25">f = 10 cm，物距 u = 30 cm → 像距 v = 15 cm</text>
<text x="20" y="62" fill="#1d2a25">三条光线交于一点：像的顶端</text>
</svg>

**透镜成像公式**：

`1/u + 1/v = 1/f`

- u：物距，物体到透镜的距离；v：像距，像到透镜的距离；f：焦距。单位统一即可（如都用 cm）
- 放大率 `m = v/u`，等于像高与物高之比
- v 为正：像在透镜另一侧，是光线真实会聚成的**实像**，倒立，能用光屏接到；v 为负：**虚像**，正立，在物体同侧

**例：**焦距 10 cm 的凸透镜，物体放在 30 cm 处：`1/v = 1/10 - 1/30 = 2/30`，v = 15 cm，m = 15/30 = 0.5，倒立、缩小的实像（上图）。物体移到 5 cm 处（焦点以内）：`1/v = 1/10 - 1/5 = -1/10`，v = -10 cm，m = 2，正立、放大的虚像，这就是放大镜。

规律：物体在 2 倍焦距以外，成缩小实像（照相机、眼睛）；在 1 倍到 2 倍焦距之间，成放大实像（投影仪）；在焦点以内，成放大虚像（放大镜）。

下面的例题算一算光从空气进入水中的折射角和水的临界角。

## 常见错误

- 入射角、折射角量成光线与**界面**的夹角。它们都从**法线**量起。
- 以为光从空气射向水也会全反射。全反射只发生在从折射率大的介质射向折射率小的介质时。
- 透镜公式中虚像的像距忘了取负。

### 自测

1. 入射角为 30° 时，反射光线与入射光线的夹角是多少？
2. 光从空气射入折射率 1.5 的玻璃，光速变为多少？
3. 焦距 10 cm 的凸透镜，物体在 20 cm 处，像在哪里？是什么像？

答案：1. 60°。2. 3 × 10^8 ÷ 1.5 = 2 × 10^8 m/s。3. 1/v = 1/10 - 1/20 = 1/20，v = 20 cm，倒立、等大的实像。
""",
        "干涉与衍射": """## 光加光，可能变暗

肥皂泡、水面上的油膜、光盘的背面，都泛着彩虹般的颜色，可它们本身是无色的。透过两根并拢手指之间的细缝看灯，会看到细细的明暗条纹。这些现象都在说同一件事：**光是一种波**。这一课讲波最有标志性的两种行为：**干涉**和**衍射**。

## 干涉：加强与抵消

学机械波时讲过叠加：两列波相遇，位移相加。如果两列波**频率相同、步调关系固定**，叠加的结果在空间里会形成稳定的图样，这就是**干涉**：

- 两列波到达某点的**路程差**是波长的整数倍（0、λ、2λ……），波峰遇波峰，振动**加强**；
- 路程差是半波长的奇数倍（λ/2、3λ/2……），波峰遇波谷，振动**抵消**。

在水槽里用两个同步振动的小球拍打水面，会看到一条条始终平静的线和一条条起伏最大的线，交替排列。降噪耳机让噪声“消失”，也是相消干涉。

## 双缝实验：光是波

<svg viewBox="0 0 620 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d0453a"/></marker></defs>
<g fill="none" stroke="#3a7bd5" stroke-width="1.3" stroke-opacity="0.7"><path d="M150.0,90 A25,25 0 0 1 150.0,140"/><path d="M150.0,65 A50,50 0 0 1 150.0,165"/><path d="M150.0,40 A75,75 0 0 1 150.0,190"/><path d="M150.0,15 A100,100 0 0 1 150.0,215"/><path d="M225.0,15 A125,125 0 0 1 150.0,240"/><path d="M261.8,15 A150,150 0 0 1 150.0,265"/><path d="M293.6,15 A175,175 0 0 1 227.3,272"/><path d="M323.2,15 A200,200 0 0 1 273.9,272"/><path d="M351.6,15 A225,225 0 0 1 311.2,272"/><path d="M379.1,15 A250,250 0 0 1 344.6,272"/><path d="M406.2,15 A275,275 0 0 1 375.8,272"/><path d="M432.8,15 A300,300 0 0 1 405.6,272"/><path d="M459.2,15 A325,325 0 0 1 434.6,272"/><path d="M150.0,140 A25,25 0 0 1 150.0,190"/><path d="M150.0,115 A50,50 0 0 1 150.0,215"/><path d="M150.0,90 A75,75 0 0 1 150.0,240"/><path d="M150.0,65 A100,100 0 0 1 150.0,265"/><path d="M150.0,40 A125,125 0 0 1 214.6,272"/><path d="M150.0,15 A150,150 0 0 1 255.1,272"/><path d="M240.1,15 A175,175 0 0 1 288.5,272"/><path d="M282.3,15 A200,200 0 0 1 319.0,272"/><path d="M317.7,15 A225,225 0 0 1 347.9,272"/><path d="M350.0,15 A250,250 0 0 1 375.9,272"/><path d="M380.5,15 A275,275 0 0 1 403.3,272"/><path d="M409.8,15 A300,300 0 0 1 430.3,272"/><path d="M438.3,15 A325,325 0 0 1 456.9,272"/></g>
<g fill="#1d2a25"><rect x="144" y="10" width="10" height="100"/><rect x="144" y="120" width="10" height="40"/><rect x="144" y="170" width="10" height="110"/></g>
<g stroke="#d0453a" stroke-width="2"><line x1="30" y1="100" x2="130" y2="100" marker-end="url(#k)"/><line x1="30" y1="140" x2="130" y2="140" marker-end="url(#k)"/><line x1="30" y1="180" x2="130" y2="180" marker-end="url(#k)"/></g>
<text x="30" y="80" fill="#d0453a">单色光</text>
<text x="150" y="296" text-anchor="middle" fill="#1d2a25">双缝（间距 d）</text>
<rect x="510" y="20" width="18" height="240" fill="none" stroke="#1d2a25"/>
<rect x="512" y="18" width="14" height="4" fill="#d0453a" fill-opacity="0.30"/><rect x="512" y="22" width="14" height="4" fill="#d0453a" fill-opacity="0.27"/><rect x="512" y="26" width="14" height="4" fill="#d0453a" fill-opacity="0.16"/><rect x="512" y="38" width="14" height="4" fill="#d0453a" fill-opacity="0.11"/><rect x="512" y="42" width="14" height="4" fill="#d0453a" fill-opacity="0.31"/><rect x="512" y="46" width="14" height="4" fill="#d0453a" fill-opacity="0.48"/><rect x="512" y="50" width="14" height="4" fill="#d0453a" fill-opacity="0.50"/><rect x="512" y="54" width="14" height="4" fill="#d0453a" fill-opacity="0.37"/><rect x="512" y="58" width="14" height="4" fill="#d0453a" fill-opacity="0.15"/><rect x="512" y="66" width="14" height="4" fill="#d0453a" fill-opacity="0.06"/><rect x="512" y="70" width="14" height="4" fill="#d0453a" fill-opacity="0.31"/><rect x="512" y="74" width="14" height="4" fill="#d0453a" fill-opacity="0.59"/><rect x="512" y="78" width="14" height="4" fill="#d0453a" fill-opacity="0.74"/><rect x="512" y="82" width="14" height="4" fill="#d0453a" fill-opacity="0.64"/><rect x="512" y="86" width="14" height="4" fill="#d0453a" fill-opacity="0.36"/><rect x="512" y="90" width="14" height="4" fill="#d0453a" fill-opacity="0.08"/><rect x="512" y="98" width="14" height="4" fill="#d0453a" fill-opacity="0.22"/><rect x="512" y="102" width="14" height="4" fill="#d0453a" fill-opacity="0.59"/><rect x="512" y="106" width="14" height="4" fill="#d0453a" fill-opacity="0.88"/><rect x="512" y="110" width="14" height="4" fill="#d0453a" fill-opacity="0.90"/><rect x="512" y="114" width="14" height="4" fill="#d0453a" fill-opacity="0.62"/><rect x="512" y="118" width="14" height="4" fill="#d0453a" fill-opacity="0.24"/><rect x="512" y="126" width="14" height="4" fill="#d0453a" fill-opacity="0.09"/><rect x="512" y="130" width="14" height="4" fill="#d0453a" fill-opacity="0.45"/><rect x="512" y="134" width="14" height="4" fill="#d0453a" fill-opacity="0.83"/><rect x="512" y="138" width="14" height="4" fill="#d0453a" fill-opacity="1.00"/><rect x="512" y="142" width="14" height="4" fill="#d0453a" fill-opacity="0.83"/><rect x="512" y="146" width="14" height="4" fill="#d0453a" fill-opacity="0.45"/><rect x="512" y="150" width="14" height="4" fill="#d0453a" fill-opacity="0.09"/><rect x="512" y="158" width="14" height="4" fill="#d0453a" fill-opacity="0.24"/><rect x="512" y="162" width="14" height="4" fill="#d0453a" fill-opacity="0.62"/><rect x="512" y="166" width="14" height="4" fill="#d0453a" fill-opacity="0.90"/><rect x="512" y="170" width="14" height="4" fill="#d0453a" fill-opacity="0.88"/><rect x="512" y="174" width="14" height="4" fill="#d0453a" fill-opacity="0.59"/><rect x="512" y="178" width="14" height="4" fill="#d0453a" fill-opacity="0.22"/><rect x="512" y="186" width="14" height="4" fill="#d0453a" fill-opacity="0.08"/><rect x="512" y="190" width="14" height="4" fill="#d0453a" fill-opacity="0.36"/><rect x="512" y="194" width="14" height="4" fill="#d0453a" fill-opacity="0.64"/><rect x="512" y="198" width="14" height="4" fill="#d0453a" fill-opacity="0.74"/><rect x="512" y="202" width="14" height="4" fill="#d0453a" fill-opacity="0.59"/><rect x="512" y="206" width="14" height="4" fill="#d0453a" fill-opacity="0.31"/><rect x="512" y="210" width="14" height="4" fill="#d0453a" fill-opacity="0.06"/><rect x="512" y="218" width="14" height="4" fill="#d0453a" fill-opacity="0.15"/><rect x="512" y="222" width="14" height="4" fill="#d0453a" fill-opacity="0.37"/><rect x="512" y="226" width="14" height="4" fill="#d0453a" fill-opacity="0.50"/><rect x="512" y="230" width="14" height="4" fill="#d0453a" fill-opacity="0.48"/><rect x="512" y="234" width="14" height="4" fill="#d0453a" fill-opacity="0.31"/><rect x="512" y="238" width="14" height="4" fill="#d0453a" fill-opacity="0.11"/><rect x="512" y="250" width="14" height="4" fill="#d0453a" fill-opacity="0.16"/><rect x="512" y="254" width="14" height="4" fill="#d0453a" fill-opacity="0.27"/><rect x="512" y="258" width="14" height="4" fill="#d0453a" fill-opacity="0.30"/>
<polyline points="553.7,20 553.6,22 552.4,24 550.1,26 547.1,28 544.1,30 541.6,32 540.2,34 540.2,36 541.8,38 544.9,40 549.1,42 553.8,44 558.1,46 561.4,48 563.0,50 562.7,52 560.4,54 556.4,56 551.6,58 546.6,60 542.6,62 540.3,64 540.3,66 542.8,68 547.5,70 553.7,72 560.5,74 566.8,76 571.3,78 573.4,80 572.6,82 569.0,84 563.1,86 556.1,88 549.2,90 543.6,92 540.4,94 540.4,96 543.7,98 549.9,100 557.9,102 566.5,104 574.1,106 579.6,108 581.8,110 580.4,112 575.5,114 568.1,116 559.4,118 550.9,120 544.2,122 540.5,124 540.5,126 544.2,128 551.2,130 560.0,132 569.4,134 577.5,136 583.0,138 585.0,140 583.0,142 577.5,144 569.4,146 560.0,148 551.2,150 544.2,152 540.5,154 540.5,156 544.2,158 550.9,160 559.4,162 568.1,164 575.5,166 580.4,168 581.8,170 579.6,172 574.1,174 566.5,176 557.9,178 549.9,180 543.7,182 540.4,184 540.4,186 543.6,188 549.2,190 556.1,192 563.1,194 569.0,196 572.6,198 573.4,200 571.3,202 566.8,204 560.5,206 553.7,208 547.5,210 542.8,212 540.3,214 540.3,216 542.6,218 546.6,220 551.6,222 556.4,224 560.4,226 562.7,228 563.0,230 561.4,232 558.1,234 553.8,236 549.1,238 544.9,240 541.8,242 540.2,244 540.2,246 541.6,248 544.1,250 547.1,252 550.1,254 552.4,256 553.6,258 553.7,260" fill="none" stroke="#d0453a" stroke-width="2"/>
<text x="519" y="285" text-anchor="middle" fill="#1d2a25">屏</text>
<text x="590" y="296" text-anchor="end" fill="#d0453a">亮度</text>
<text x="330" y="296" text-anchor="middle" fill="#3a7bd5">两组波面交叠</text>
</svg>

1801 年，托马斯·杨让一束单色光照到开有两条很近的细缝的挡板上，在后面的屏上看到的不是两条亮线，而是一排**明暗相间、间隔均匀的条纹**。

两条缝像两个步调一致的新光源。屏上某点到两缝的路程差为 λ 的整数倍时出现亮纹，为半波长的奇数倍时出现暗纹。若两缝间距为 d，屏到缝的距离为 L，相邻亮纹的间距：

`Δx = λ*L / d`

关键是那些**暗纹**：单独打开任意一条缝，暗纹处都是亮的；两条缝同时打开，那里反而黑了。“光 + 光 = 黑暗”，如果光是一粒粒小球，这绝不可能；如果光是波，就是波峰和波谷相互抵消。双缝实验成为光的波动说最有力的证据，还第一次测出了光的波长：红光约 700 nm，紫光约 400 nm（1 nm = 10^-9 m）。下面的例题用激光笔具体算一算条纹间距。

## 衍射：波会绕弯

波遇到障碍物或穿过小孔时，会绕到障碍物的“阴影”里去，这叫**衍射**。隔着墙能听到别人说话，就是声波绕过了墙角。

衍射明显不明显，取决于障碍物或孔的尺寸与波长相比：两者差不多大或孔更小时，衍射显著；孔比波长大得多时，波基本直线前进。声波波长约 1 m，与门窗相当，所以绕弯很明显；可见光波长只有约 0.5 μm，日常物体比它大得多，所以光看起来走直线，影子轮廓清晰。只有让光通过极窄的缝，才看得到它明显地展开。

## 衍射限制了分辨本领

光通过透镜、瞳孔这样的圆孔时也会衍射，一个点光源成的像不是一个点，而是一个中央亮斑外加几圈暗淡的光环。两个点靠得太近，它们的亮斑就重叠成一团，分辨不开。能分辨的最小角度约为：

`θ ≈ 1.22*λ / D`

θ 以弧度计，D 是透镜或孔的直径。

**例：**人眼瞳孔直径约 3 mm，对 550 nm 的绿光，`θ ≈ 1.22 × 550 × 10^-9 ÷ (3 × 10^-3) ≈ 2.2 × 10^-4 rad`。在 25 cm 远处，这对应约 0.06 mm 的间隔，再细的东西眼睛在原理上就看不清了。

所以天文望远镜要越造越大，D 大，分辨率高；光学显微镜最多看清约 200 nm 的细节，更小的病毒要用电子显微镜；芯片光刻机为了刻出更细的线路，用上了波长只有 13.5 nm 的极紫外光。

## 薄膜的彩色

<svg viewBox="0 0 560 250" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d0453a"/></marker>
<marker id="b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#3a7bd5"/></marker></defs>
<rect x="40" y="120" width="430" height="50" fill="#d08a1d" fill-opacity="0.25" stroke="#1d2a25"/>
<line x1="90" y1="30" x2="196" y2="118" stroke="#d0453a" stroke-width="3" marker-end="url(#r)"/>
<line x1="200" y1="120" x2="306" y2="32" stroke="#d0453a" stroke-width="2.5" marker-end="url(#r)"/>
<line x1="200" y1="120" x2="238" y2="168" stroke="#d0453a" stroke-width="2" stroke-dasharray="5,3"/>
<line x1="238" y1="170" x2="276" y2="122" stroke="#3a7bd5" stroke-width="2" stroke-dasharray="5,3"/>
<line x1="276" y1="120" x2="382" y2="32" stroke="#3a7bd5" stroke-width="2.5" marker-end="url(#b)"/>
<line x1="485" y1="120" x2="485" y2="170" stroke="#1d2a25"/>
<line x1="479" y1="120" x2="491" y2="120" stroke="#1d2a25"/><line x1="479" y1="170" x2="491" y2="170" stroke="#1d2a25"/>
<text x="496" y="150" fill="#1d2a25">厚度 t</text>
<text x="60" y="150" fill="#1d2a25">薄膜（折射率 n）</text>
<text x="70" y="24" fill="#d0453a">入射光</text>
<text x="300" y="24" fill="#d0453a">上表面反射</text>
<text x="390" y="50" fill="#3a7bd5">下表面反射</text>
<text x="280" y="205" text-anchor="middle" fill="#1d2a25">第二束多走了约 2*n*t 的光程，两束反射光叠加：</text>
<text x="280" y="228" text-anchor="middle" fill="#1d2a25">某种颜色恰好加强，这里就呈现那种颜色</text>
</svg>

肥皂泡、油膜的颜色来自**薄膜干涉**。光照到薄膜上，一部分在上表面反射，一部分进入膜内、在下表面反射后再出来。两束反射光来自同一束光，步调关系固定，可以干涉。第二束多走的路程约为膜厚的两倍（膜内还要乘折射率 n）。

白光含有各种波长。对某一厚度，某种颜色的两束反射光恰好加强，另一些颜色相互削弱，这一处就显出那种颜色。膜的厚度各处不同（肥皂泡上薄下厚，还在流动），于是出现一圈圈变幻的彩带。

反过来也可以让反射消失：眼镜和相机镜头表面镀一层增透膜，厚度约为光在膜中波长的四分之一，两束反射光正好相互抵消，更多的光透进镜片。常用的氟化镁（n = 1.38）对 550 nm 的绿光，膜厚约 `550 ÷ (4 × 1.38) ≈ 100 nm`。因为只能照顾一部分颜色，镀膜镜片看起来会带一点紫色或绿色的反光。

## 常见错误

- 以为任意两束光都能干涉。两盏普通灯发出的光步调关系杂乱，看不到条纹；要用同一光源分出的两束光，或者用激光。
- 以为暗纹处的光能“消失”了。能量只是重新分配，暗纹处少的，都到了亮纹处。
- 把衍射当成“光被缝的边缘反射”。衍射是波本身的性质，任何波都有。

### 自测

1. 两列相干波到达某点的路程差是 1.5 个波长，该点振动加强还是减弱？
2. 双缝实验中，把两缝的间距 d 增大，条纹变密还是变疏？
3. 为什么声音能绕过墙角，而光看起来不能？

答案：1. 减弱，1.5λ 是半波长的奇数倍（3 × λ/2）。2. 变密，Δx = λ*L/d，d 越大间距越小。3. 声波波长约 1 m，与墙、门的尺寸相当，衍射明显；光的波长不到 1 μm，远小于日常障碍物。
""",
        "电磁波": """## 收音机、微波炉和 X 光是同一种东西

收音机接收的广播、手机和 Wi-Fi 的信号、微波炉加热饭菜的微波、遥控器发出的红外线、我们看见的光、让皮肤晒黑的紫外线、医院拍片的 X 射线、核反应放出的 γ 射线，看起来是完全不同的东西。麦克斯韦方程组告诉我们：它们**都是电磁波**，是互相激发、向外传播的电场和磁场，唯一的区别是**频率**（或波长）不同。

所有电磁波在真空中都以同样的速度传播，`c ≈ 3.00 × 10^8 m/s`，并且满足波的基本关系：

`c = λ*f`

频率越高，波长越短。把所有电磁波按频率排成一列，就是**电磁波谱**。

## 电磁波谱

<svg viewBox="0 0 600 260" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<defs><marker id="k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="30" y="60" width="108" height="36" fill="#3a7bd5" fill-opacity="0.35"/>
<rect x="138" y="60" width="108" height="36" fill="#2f8f5b" fill-opacity="0.35"/>
<rect x="246" y="60" width="112" height="36" fill="#d0453a" fill-opacity="0.35"/>
<rect x="358" y="60" width="11" height="36" fill="#d08a1d"/>
<rect x="369" y="60" width="57" height="36" fill="#7a3ad5" fill-opacity="0.35"/>
<rect x="426" y="60" width="108" height="36" fill="#1d2a25" fill-opacity="0.25"/>
<rect x="534" y="60" width="36" height="36" fill="#1d2a25" fill-opacity="0.5"/>
<rect x="30" y="60" width="540" height="36" fill="none" stroke="#1d2a25"/>
<text x="84" y="50" text-anchor="middle" fill="#1d2a25">无线电波</text>
<text x="192" y="50" text-anchor="middle" fill="#1d2a25">微波</text>
<text x="302" y="50" text-anchor="middle" fill="#1d2a25">红外线</text>
<text x="363" y="26" text-anchor="middle" fill="#d08a1d">可见光</text>
<line x1="363" y1="30" x2="363" y2="58" stroke="#d08a1d"/>
<text x="398" y="50" text-anchor="middle" fill="#1d2a25">紫外线</text>
<text x="480" y="50" text-anchor="middle" fill="#1d2a25">X 射线</text>
<text x="552" y="50" text-anchor="middle" fill="#1d2a25">γ</text>
<g stroke="#1d2a25"><line x1="30" y1="96" x2="30" y2="104"/><line x1="138" y1="96" x2="138" y2="104"/><line x1="246" y1="96" x2="246" y2="104"/><line x1="354" y1="96" x2="354" y2="104"/><line x1="462" y1="96" x2="462" y2="104"/><line x1="570" y1="96" x2="570" y2="104"/></g>
<text x="30" y="118" text-anchor="middle" fill="#1d2a25">1 km</text>
<text x="138" y="118" text-anchor="middle" fill="#1d2a25">1 m</text>
<text x="246" y="118" text-anchor="middle" fill="#1d2a25">1 mm</text>
<text x="354" y="118" text-anchor="middle" fill="#1d2a25">1 μm</text>
<text x="462" y="118" text-anchor="middle" fill="#1d2a25">1 nm</text>
<text x="570" y="118" text-anchor="middle" fill="#1d2a25">1 pm</text>
<text x="100" y="146" text-anchor="middle" fill="#1d2a25">波长（每格相差 1000 倍）</text>
<line x1="358" y1="96" x2="150" y2="168" stroke="#d08a1d" stroke-dasharray="3,3"/>
<line x1="369" y1="96" x2="450" y2="168" stroke="#d08a1d" stroke-dasharray="3,3"/>
<rect x="150" y="168" width="43" height="30" fill="#e0302a"/><rect x="193" y="168" width="43" height="30" fill="#f08a1d"/><rect x="236" y="168" width="43" height="30" fill="#f2d02a"/><rect x="279" y="168" width="43" height="30" fill="#3aa84a"/><rect x="322" y="168" width="43" height="30" fill="#2fb6c8"/><rect x="365" y="168" width="43" height="30" fill="#3a5bd5"/><rect x="408" y="168" width="42" height="30" fill="#7a3ad5"/>
<text x="150" y="214" text-anchor="middle" fill="#1d2a25">760 nm</text>
<text x="450" y="214" text-anchor="middle" fill="#1d2a25">380 nm</text>
<text x="300" y="214" text-anchor="middle" fill="#1d2a25">可见光只占极窄的一段</text>
<line x1="120" y1="244" x2="480" y2="244" stroke="#1d2a25" stroke-width="2" marker-end="url(#k)"/>
<text x="300" y="236" text-anchor="middle" fill="#1d2a25">波长越来越短，频率越来越高</text>
</svg>

| 波段 | 大致波长 | 来源和用途 |
|---|---|---|
| 无线电波 | 1 m 以上 | 天线中振荡的电流产生；广播、电视、对讲机、导航 |
| 微波 | 1 mm 到 1 m | 手机通信、Wi-Fi、卫星、雷达；微波炉（2.45 GHz）使食物中的水分子振动发热 |
| 红外线 | 760 nm 到 1 mm | 一切有温度的物体都在发射，人体主要发出约 10 μm 的红外线；测温枪、热成像、夜视仪、遥控器 |
| 可见光 | 380 到 760 nm | 太阳、灯；从红到紫波长依次变短，人眼只对这一段敏感 |
| 紫外线 | 10 到 380 nm | 太阳；杀菌消毒、验钞荧光、促进维生素 D 生成；过量会晒伤皮肤 |
| X 射线 | 约 0.01 到 10 nm | 高速电子撞击金属靶；医学透视、CT、安检、研究晶体结构 |
| γ 射线 | 0.01 nm 以下 | 原子核衰变、宇宙天体；放射治疗、食品和医疗器械灭菌 |

几点值得注意：

- 各波段的界线是人为划的，并不截然分开，它们是一个连续的整体。
- 频率越高，电磁波越容易穿透物体，对生物的伤害也越大。紫外线的较高频部分、X 射线和 γ 射线能把原子中的电子打出来（电离），会破坏细胞和 DNA，要控制剂量；无线电波和微波不会电离，主要效果是发热。
- 大气层对可见光和一部分无线电波是透明的，却挡住了大部分紫外线（臭氧层）、X 射线和 γ 射线，保护了地面上的生命。所以 X 射线天文望远镜必须放在卫星上。
- 产生电磁波的根本原因是电荷做加速运动：天线里来回振荡的电子、原子中跃迁的电子、高温物体中剧烈运动的带电粒子。

## 光的偏振

电磁波是**横波**：电场的振动方向与传播方向垂直。但垂直于传播方向的方向有无数个（上下、左右、斜向……）。太阳、灯泡发出的光，电场在各个方向上振动的都有，而且杂乱无章，叫**自然光**。如果光的电场只在某一个方向上振动，就叫**偏振光**。

<svg viewBox="0 0 600 210" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#d0453a"/></marker></defs>
<line x1="20" y1="100" x2="580" y2="100" stroke="#1d2a25" stroke-dasharray="4,4"/>
<g stroke="#d0453a" stroke-width="2.5"><line x1="80" y1="70" x2="80" y2="130" marker-start="url(#r)" marker-end="url(#r)"/><line x1="50" y1="100" x2="110" y2="100" marker-start="url(#r)" marker-end="url(#r)"/><line x1="59" y1="79" x2="101" y2="121" marker-start="url(#r)" marker-end="url(#r)"/><line x1="101" y1="79" x2="59" y2="121" marker-start="url(#r)" marker-end="url(#r)"/></g>
<text x="80" y="160" text-anchor="middle" fill="#1d2a25">自然光</text>
<text x="80" y="180" text-anchor="middle" fill="#1d2a25">各方向都有</text>
<rect x="170" y="40" width="70" height="120" fill="#3a7bd5" fill-opacity="0.15" stroke="#1d2a25"/>
<g stroke="#1d2a25"><line x1="185" y1="48" x2="185" y2="152"/><line x1="198" y1="48" x2="198" y2="152"/><line x1="211" y1="48" x2="211" y2="152"/><line x1="224" y1="48" x2="224" y2="152"/></g>
<text x="205" y="30" text-anchor="middle" fill="#1d2a25">偏振片 1（竖直）</text>
<line x1="310" y1="70" x2="310" y2="130" stroke="#d0453a" stroke-width="2.5" marker-start="url(#r)" marker-end="url(#r)"/>
<text x="310" y="160" text-anchor="middle" fill="#1d2a25">只剩竖直振动</text>
<text x="310" y="180" text-anchor="middle" fill="#1d2a25">亮度减半</text>
<rect x="380" y="40" width="70" height="120" fill="#3a7bd5" fill-opacity="0.15" stroke="#1d2a25"/>
<g stroke="#1d2a25"><line x1="388" y1="58" x2="442" y2="58"/><line x1="388" y1="80" x2="442" y2="80"/><line x1="388" y1="102" x2="442" y2="102"/><line x1="388" y1="124" x2="442" y2="124"/><line x1="388" y1="146" x2="442" y2="146"/></g>
<text x="415" y="30" text-anchor="middle" fill="#1d2a25">偏振片 2（水平）</text>
<text x="520" y="105" text-anchor="middle" fill="#1d2a25">没有光</text>
<text x="300" y="204" text-anchor="middle" fill="#1d2a25">两片偏振片互相垂直：光被完全挡住</text>
</svg>

**偏振片**只让某一个方向振动的光通过。自然光通过一片偏振片，变成偏振光，亮度减为一半。再放第二片：两片方向平行，光几乎全部通过；转动第二片，光逐渐变暗；两片互相垂直时，光被完全挡住。夹角为 θ 时，透过的光强是第一片后的 cos^2(θ) 倍。例如夹角 60°，cos^2(60°) = 1/4，最后的亮度是原来自然光的 1/2 × 1/4 = 1/8。

偏振现象证明光是横波：纵波沿传播方向振动，无论怎么转偏振片都一样，声波就不能被偏振。

偏振的应用：

- **偏光太阳镜**：从水面、路面反射的眩光主要是水平方向的偏振光，镜片只让竖直方向的光通过，挡住了刺眼的反光。
- **液晶屏幕**：手机、电脑的液晶屏前后各有一片偏振片，液晶分子在电压控制下改变光的偏振方向，从而控制每个像素的明暗。戴着偏光太阳镜看手机，转动屏幕时会发现它忽明忽暗。
- **3D 电影眼镜**：两只镜片的偏振方向不同，左右眼各自看到为它准备的画面。

下面的例题用 c = λ*f 算出几种电磁波的波长和频率。

## 常见错误

- 以为不同的电磁波速度不同。在真空中全都是 c，不同的只是频率和波长。
- 一听“辐射”就害怕。无线电波、微波、可见光也是电磁辐射，危险的是能电离的高频部分（紫外线、X 射线、γ 射线）。
- 以为偏振片是按颜色过滤光。它挑的是电场的振动方向，不是波长。

### 自测

1. X 射线和无线电波在真空中谁传得快？
2. 声波能发生偏振吗？为什么？
3. 两片偏振片互相垂直时，自然光能透过吗？

答案：1. 一样快，都是光速 c。2. 不能，声波是纵波，只有横波才有偏振。3. 不能，第一片只留下一个方向的振动，正好被第二片挡住。
""",
        "狭义相对论": """## 追不上的光

在匀速行驶的高铁上，你往前扔一个球，车上的人测得球速 10 m/s；站台上的人测得的是车速加 10 m/s。这是我们熟悉的速度相加。那么在车上打开手电筒向前照，站台上的人测到的光速是不是“光速加车速”？

麦克斯韦方程组算出的光速是一个固定的数 c，没说相对于谁。19 世纪末，迈克耳孙和莫雷用极精密的实验测量地球顺着和横着公转方向的光速，想找出差别，结果**完全没有差别**。1905 年，26 岁的爱因斯坦提出：不必找了，光速对谁都一样。由此建立了**狭义相对论**。

## 两条基本原理

1. **相对性原理**：物理规律在所有惯性参考系（静止或匀速直线运动的参考系）中都相同。在平稳行驶、拉上窗帘的列车里，你做任何实验都无法判断车是在动还是停着。
2. **光速不变原理**：真空中的光速对所有惯性参考系中的观察者都相同，都是 c ≈ 3 × 10^8 m/s，与光源和观察者的运动无关。

第二条和日常经验冲突，但它是被无数实验证实的事实。接受它，就必须修改我们对时间和空间的认识。

## 同时是相对的

一节车厢正中间有一盏灯，车厢以很高的速度向右行驶。灯闪一下：

- **车上的人看**：光以速度 c 向前后两壁跑，距离一样，所以光**同时**到达前壁和后壁。
- **站台上的人看**：光仍以 c 向两边跑（光速不变），但后壁正迎着光跑来，前壁正远离光而去，所以光**先到后壁，后到前壁**。

两个人都没错。在一个参考系中同时发生的两件事，在另一个相对运动的参考系中可能不同时。**“同时”不是绝对的**，没有一个全宇宙共用的“现在”。

## 用光钟推出时间膨胀

<svg viewBox="0 0 600 290" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d0453a"/></marker>
<marker id="k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<text x="90" y="28" text-anchor="middle" fill="#1d2a25">车上看：静止的光钟</text>
<rect x="55" y="54" width="70" height="7" fill="#3a7bd5"/><rect x="55" y="220" width="70" height="7" fill="#3a7bd5"/>
<line x1="82" y1="218" x2="82" y2="66" stroke="#d0453a" stroke-width="2.5" marker-end="url(#r)"/>
<line x1="98" y1="63" x2="98" y2="215" stroke="#d0453a" stroke-width="2.5" marker-end="url(#r)"/>
<text x="140" y="145" fill="#1d2a25">d</text>
<text x="90" y="256" text-anchor="middle" fill="#1d2a25">一来一回：</text>
<text x="90" y="276" text-anchor="middle" fill="#1d2a25">Δt0 = 2d/c</text>
<line x1="190" y1="20" x2="190" y2="280" stroke="#1d2a25" stroke-dasharray="3,5"/>
<text x="400" y="28" text-anchor="middle" fill="#1d2a25">站台上看：光钟以速度 v 向右运动</text>
<rect x="235" y="220" width="50" height="7" fill="#3a7bd5" fill-opacity="0.45"/><rect x="235" y="54" width="50" height="7" fill="#3a7bd5" fill-opacity="0.45"/>
<rect x="375" y="54" width="50" height="7" fill="#3a7bd5"/><rect x="375" y="220" width="50" height="7" fill="#3a7bd5" fill-opacity="0.45"/>
<rect x="515" y="220" width="50" height="7" fill="#3a7bd5"/><rect x="515" y="54" width="50" height="7" fill="#3a7bd5" fill-opacity="0.45"/>
<line x1="260" y1="218" x2="397" y2="66" stroke="#d0453a" stroke-width="2.5" marker-end="url(#r)"/>
<line x1="403" y1="63" x2="537" y2="213" stroke="#d0453a" stroke-width="2.5" marker-end="url(#r)"/>
<line x1="400" y1="62" x2="400" y2="219" stroke="#1d2a25" stroke-dasharray="5,4"/>
<line x1="260" y1="236" x2="400" y2="236" stroke="#1d2a25"/>
<line x1="260" y1="230" x2="260" y2="242" stroke="#1d2a25"/><line x1="400" y1="230" x2="400" y2="242" stroke="#1d2a25"/>
<text x="330" y="256" text-anchor="middle" fill="#1d2a25">v*Δt/2</text>
<text x="408" y="150" fill="#1d2a25">d</text>
<text x="300" y="130" text-anchor="end" fill="#d0453a">c*Δt/2</text>
<line x1="470" y1="270" x2="560" y2="270" stroke="#1d2a25" stroke-width="2" marker-end="url(#k)"/>
<text x="460" y="275" text-anchor="end" fill="#1d2a25">v</text>
</svg>

**光钟**是一个思想实验：两面平行的镜子相距 d，一束光在中间上下来回反射，每来回一次“嘀嗒”一声。

- **跟光钟一起运动的人看**：光上下走了 2d，一次嘀嗒的时间 `Δt0 = 2d/c`。
- **站台上的人看**：光钟在向右运动，光要走一条斜线才能追上上面的镜子。设他测得一次嘀嗒用了 Δt，那么在半个嘀嗒里，镜子向右移动了 `v*Δt/2`，光沿斜边走了 `c*Δt/2`（光速仍是 c！），上下的距离仍是 d。

由勾股定理：`(c*Δt/2)^2 = d^2 + (v*Δt/2)^2`。解出：

`Δt = (2d/c) / sqrt(1 - v^2/c^2) = γ*Δt0`，其中 `γ = 1 / sqrt(1 - v^2/c^2)`

γ（读作“伽马”）叫**洛伦兹因子**，总大于等于 1。站台上的人测得光钟的嘀嗒变长了：**运动的钟走得慢**，这叫**时间膨胀**。这不是光钟的毛病，任何钟、心跳、化学反应、原子衰变，在运动时都同样变慢，否则车上的人就能用不同的钟比较出自己在动，违反相对性原理。

| v | 0.1c | 0.5c | 0.9c | 0.99c |
|---|---|---|---|---|
| γ | 1.005 | 1.155 | 2.29 | 7.09 |

日常速度下 γ 与 1 的差别小到无法察觉，所以我们从来没注意到。但证据确凿：宇宙射线在高空产生的 μ 子平均寿命只有 2.2 μs，即使以 0.995c 飞行，若不计相对论效应，平均只能飞约 660 m 就衰变了；实际上大量 μ 子能穿过十几千米的大气到达地面，因为 γ ≈ 10，它们的“钟”在我们看来慢了 10 倍。把原子钟放上飞机绕地球飞，回来后也确实与地面的钟差了预言的那么多。

## 长度收缩

那么从 μ 子自己看呢？它的寿命就是 2.2 μs，没有变长。它能到地面，是因为在它看来，迎面扑来的大气层变薄了。运动物体沿运动方向的长度会缩短：

`L = L0 / γ`

L0 是物体静止时的长度（固有长度）。只有沿运动方向的尺寸缩短，垂直方向不变。下面的例题算一艘以 0.8c 飞行的飞船的时间膨胀和长度收缩。

## 质能方程

相对论还告诉我们，质量和能量是同一种东西的两种表现。静止的物体也具有能量：

`E = m*c^2`

c^2 是一个巨大的数，所以一点点质量对应巨大的能量：1 g 质量对应 `0.001 × (3 × 10^8)^2 = 9 × 10^13 J`，约等于 2500 万度电。太阳每秒钟把约 400 万吨质量转化为光和热；核电站和原子弹释放的能量，也来自原子核反应前后微小的质量亏损。

## 为什么不能超过光速

- 物体速度接近 c 时，γ 趋于无穷大，物体的动能 `(γ - 1)*m*c^2` 也趋于无穷大。要把有质量的物体加速到光速，需要无穷多的能量，所以永远做不到。粒子加速器能把质子加速到 0.999999c 以上，但始终差那么一点点。
- 速度也不再简单相加：飞船以 0.5c 飞行，向前发射一枚相对飞船 0.5c 的探测器，地面上测得探测器的速度是 `(0.5c + 0.5c) / (1 + 0.5 × 0.5) = 0.8c`，而不是 1c。
- 如果信号能超光速，在某些参考系中就会出现“结果先于原因”的怪事。光速是因果关系传播的最高速度。

## 常见误解

- “时间膨胀只是看起来慢”。不是错觉，也不是钟坏了，是时间本身的流逝在两个参考系中不同。
- “相对论说一切都是相对的”。恰恰相反，它的出发点是两样绝对的东西：物理规律和光速。
- “运动的人觉得自己的钟变慢了”。每个人看自己的钟都正常，看对方的钟才变慢。

### 自测

1. 你以 0.5c 的速度追赶一束光，测得这束光相对你的速度是多少？
2. v = 0.6c 时，γ 是多少？
3. 1 kg 质量完全转化为能量，是多少焦耳？

答案：1. 仍然是 c。2. γ = 1 ÷ sqrt(1 - 0.36) = 1 ÷ 0.8 = 1.25。3. E = 1 × (3 × 10^8)^2 = 9 × 10^16 J。
""",
        "光的粒子性": """## 波动说的两朵乌云

到 19 世纪末，干涉、衍射、偏振和麦克斯韦方程组，把“光是电磁波”证明得无懈可击。但有两个看似不起眼的实验，波动理论怎么也解释不了：**发热物体的光谱**和**光电效应**。正是它们逼出了一个革命性的想法：光的能量是一份一份的。

## 黑体辐射：能量是一份一份的

把铁棒放进炉火，它先发暗红光，温度升高变成橙色、黄色，最后发白。任何物体都在向外辐射电磁波，辐射的强弱和颜色分布只取决于温度。能完全吸收照到它上面的一切光的理想物体叫**黑体**，它发出的辐射最“纯粹”，只由温度决定（太阳很接近黑体）。

<svg viewBox="0 0 600 290" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="123" y="40" width="64" height="210" fill="#d08a1d" fill-opacity="0.15"/>
<text x="155" y="270" text-anchor="middle" fill="#d08a1d">可见光</text>
<line x1="60" y1="250" x2="580" y2="250" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#k)"/>
<line x1="60" y1="250" x2="60" y2="30" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#k)"/>
<polyline points="76.7,250.0 80.8,249.9 85.0,248.9 89.2,244.9 93.3,235.5 97.5,219.4 101.7,197.6 105.8,172.2 110.0,145.9 114.2,121.0 118.3,99.1 122.5,81.2 126.7,67.5 130.8,58.1 135.0,52.4 139.2,50.1 143.3,50.6 147.5,53.2 151.7,57.6 155.8,63.3 160.0,69.9 164.2,77.2 168.3,84.8 172.5,92.6 176.7,100.4 180.8,108.2 185.0,115.7 189.2,123.1 193.3,130.1 197.5,136.9 201.7,143.3 205.8,149.4 210.0,155.2 214.2,160.7 218.3,165.8 222.5,170.7 226.7,175.2 230.8,179.5 235.0,183.5 239.2,187.3 243.3,190.8 247.5,194.2 251.7,197.3 255.8,200.2 260.0,202.9 264.2,205.4 268.3,207.8 272.5,210.1 276.7,212.2 280.8,214.2 285.0,216.0 289.2,217.8 293.3,219.4 297.5,221.0 301.7,222.4 305.8,223.8 310.0,225.1 314.2,226.3 318.3,227.4 322.5,228.5 326.7,229.5 330.8,230.4 335.0,231.4 339.2,232.2 343.3,233.0 347.5,233.8 351.7,234.5 355.8,235.2 360.0,235.8 364.2,236.4 368.3,237.0 372.5,237.6 376.7,238.1 380.8,238.6 385.0,239.0 389.2,239.5 393.3,239.9 397.5,240.3 401.7,240.7 405.8,241.1 410.0,241.4 414.2,241.8 418.3,242.1 422.5,242.4 426.7,242.7 430.8,242.9 435.0,243.2 439.2,243.4 443.3,243.7 447.5,243.9 451.7,244.1 455.8,244.3 460.0,244.5 464.2,244.7 468.3,244.9 472.5,245.1 476.7,245.2 480.8,245.4 485.0,245.6 489.2,245.7 493.3,245.8 497.5,246.0 501.7,246.1 505.8,246.2 510.0,246.4 514.2,246.5 518.3,246.6 522.5,246.7 526.7,246.8 530.8,246.9 535.0,247.0 539.2,247.1 543.3,247.2 547.5,247.3 551.7,247.3 555.8,247.4 560.0,247.5" fill="none" stroke="#3a7bd5" stroke-width="2.5"/><polyline points="76.7,250.0 80.8,250.0 85.0,250.0 89.2,249.7 93.3,248.7 97.5,246.4 101.7,242.3 105.8,236.4 110.0,229.0 114.2,220.5 118.3,211.7 122.5,203.0 126.7,195.1 130.8,188.0 135.0,182.1 139.2,177.5 143.3,174.0 147.5,171.6 151.7,170.2 155.8,169.6 160.0,169.9 164.2,170.7 168.3,172.0 172.5,173.8 176.7,175.8 180.8,178.1 185.0,180.6 189.2,183.1 193.3,185.7 197.5,188.3 201.7,190.9 205.8,193.5 210.0,196.0 214.2,198.5 218.3,200.9 222.5,203.2 226.7,205.4 230.8,207.5 235.0,209.6 239.2,211.5 243.3,213.4 247.5,215.2 251.7,216.8 255.8,218.4 260.0,220.0 264.2,221.4 268.3,222.8 272.5,224.1 276.7,225.3 280.8,226.5 285.0,227.6 289.2,228.6 293.3,229.6 297.5,230.5 301.7,231.4 305.8,232.3 310.0,233.1 314.2,233.8 318.3,234.5 322.5,235.2 326.7,235.9 330.8,236.5 335.0,237.1 339.2,237.6 343.3,238.1 347.5,238.6 351.7,239.1 355.8,239.5 360.0,240.0 364.2,240.4 368.3,240.8 372.5,241.1 376.7,241.5 380.8,241.8 385.0,242.1 389.2,242.4 393.3,242.7 397.5,243.0 401.7,243.3 405.8,243.5 410.0,243.8 414.2,244.0 418.3,244.2 422.5,244.4 426.7,244.6 430.8,244.8 435.0,245.0 439.2,245.2 443.3,245.3 447.5,245.5 451.7,245.7 455.8,245.8 460.0,245.9 464.2,246.1 468.3,246.2 472.5,246.3 476.7,246.5 480.8,246.6 485.0,246.7 489.2,246.8 493.3,246.9 497.5,247.0 501.7,247.1 505.8,247.2 510.0,247.3 514.2,247.3 518.3,247.4 522.5,247.5 526.7,247.6 530.8,247.7 535.0,247.7 539.2,247.8 543.3,247.9 547.5,247.9 551.7,248.0 555.8,248.0 560.0,248.1" fill="none" stroke="#2f8f5b" stroke-width="2.5"/><polyline points="76.7,250.0 80.8,250.0 85.0,250.0 89.2,250.0 93.3,250.0 97.5,249.9 101.7,249.6 105.8,249.0 110.0,248.1 114.2,246.8 118.3,245.1 122.5,243.1 126.7,240.9 130.8,238.6 135.0,236.3 139.2,234.1 143.3,232.0 147.5,230.1 151.7,228.5 155.8,227.1 160.0,226.0 164.2,225.1 168.3,224.4 172.5,224.0 176.7,223.7 180.8,223.7 185.0,223.7 189.2,223.9 193.3,224.3 197.5,224.7 201.7,225.2 205.8,225.7 210.0,226.3 214.2,226.9 218.3,227.6 222.5,228.2 226.7,228.9 230.8,229.6 235.0,230.3 239.2,231.0 243.3,231.7 247.5,232.3 251.7,233.0 255.8,233.6 260.0,234.2 264.2,234.8 268.3,235.4 272.5,236.0 276.7,236.5 280.8,237.0 285.0,237.5 289.2,238.0 293.3,238.5 297.5,238.9 301.7,239.3 305.8,239.8 310.0,240.2 314.2,240.5 318.3,240.9 322.5,241.2 326.7,241.6 330.8,241.9 335.0,242.2 339.2,242.5 343.3,242.8 347.5,243.1 351.7,243.3 355.8,243.6 360.0,243.8 364.2,244.0 368.3,244.2 372.5,244.4 376.7,244.6 380.8,244.8 385.0,245.0 389.2,245.2 393.3,245.4 397.5,245.5 401.7,245.7 405.8,245.8 410.0,246.0 414.2,246.1 418.3,246.2 422.5,246.4 426.7,246.5 430.8,246.6 435.0,246.7 439.2,246.8 443.3,246.9 447.5,247.0 451.7,247.1 455.8,247.2 460.0,247.3 464.2,247.4 468.3,247.5 472.5,247.5 476.7,247.6 480.8,247.7 485.0,247.8 489.2,247.8 493.3,247.9 497.5,248.0 501.7,248.0 505.8,248.1 510.0,248.1 514.2,248.2 518.3,248.2 522.5,248.3 526.7,248.3 530.8,248.4 535.0,248.4 539.2,248.5 543.3,248.5 547.5,248.6 551.7,248.6 555.8,248.6 560.0,248.7" fill="none" stroke="#d0453a" stroke-width="2.5"/>
<polyline points="243.3,37.2 247.5,55.5 251.7,71.8 255.8,86.5 260.0,99.7 264.2,111.6 268.3,122.4 272.5,132.1 276.7,140.9 280.8,148.9 285.0,156.2 289.2,162.8 293.3,168.9 297.5,174.4 301.7,179.5 305.8,184.2 310.0,188.4 314.2,192.4 318.3,196.0 322.5,199.4 326.7,202.4 330.8,205.3 335.0,208.0 339.2,210.4 343.3,212.7 347.5,214.8 351.7,216.8 355.8,218.6 360.0,220.3 364.2,221.9 368.3,223.4 372.5,224.8 376.7,226.1 380.8,227.3 385.0,228.4 389.2,229.5 393.3,230.5 397.5,231.5 401.7,232.4 405.8,233.2 410.0,234.0 414.2,234.7 418.3,235.4 422.5,236.1 426.7,236.7 430.8,237.3 435.0,237.8 439.2,238.4 443.3,238.9 447.5,239.3 451.7,239.8 455.8,240.2 460.0,240.6 464.2,241.0 468.3,241.4 472.5,241.7 476.7,242.0 480.8,242.3 485.0,242.6 489.2,242.9 493.3,243.2 497.5,243.4 501.7,243.7 505.8,243.9 510.0,244.1 514.2,244.3 518.3,244.6 522.5,244.7 526.7,244.9 530.8,245.1 535.0,245.3 539.2,245.4 543.3,245.6 547.5,245.7 551.7,245.9 555.8,246.0 560.0,246.2" fill="none" stroke="#1d2a25" stroke-width="2" stroke-dasharray="6,4"/>
<text x="152" y="46" fill="#3a7bd5">6000 K</text><text x="169" y="166" fill="#2f8f5b">5000 K</text><text x="193" y="220" fill="#d0453a">4000 K</text>
<text x="250" y="52" fill="#1d2a25">虚线：经典理论对 6000 K 的预言，</text>
<text x="250" y="72" fill="#1d2a25">波长越短越强，趋于无穷大</text>
<text x="70" y="34" fill="#1d2a25">辐射强度</text>
<text x="590" y="287" text-anchor="end" fill="#1d2a25">波长 /nm</text>
<text x="227" y="268" text-anchor="middle" fill="#1d2a25">1000</text>
<text x="393" y="268" text-anchor="middle" fill="#1d2a25">2000</text>
<text x="560" y="268" text-anchor="middle" fill="#1d2a25">3000</text>
<text x="300" y="150" fill="#1d2a25">温度越高：越亮，峰值向短波长移动</text>
</svg>

实验测得的黑体辐射曲线如上图：每个温度都有一个峰值，温度越高，总辐射越强，峰值越向短波方向移动。峰值波长与温度成反比：`λ峰 × T ≈ 2.9 × 10^-3 m·K`。太阳表面约 5800 K，峰值约 500 nm，正在可见光中间；人体约 310 K，峰值约 9.4 μm，在红外区，所以热成像仪能“看见”人。

问题是，用当时的经典理论（把电磁波当作能量可以任意连续变化的波）去算，得到的却是图中的虚线：波长越短辐射越强，在紫外区趋于无穷大。一块烧红的铁会放出无穷多的能量，这显然荒谬，被称为“紫外灾难”。

1900 年，普朗克提出一个大胆的假设：物体发射或吸收电磁辐射时，能量不是连续的，而是一份一份的，每一份的能量是

`E = h*f`

- f：电磁波的频率，Hz
- h：**普朗克常量**，`h = 6.63 × 10^-34 J·s`
- E：一份能量（一个**能量子**），J

频率越高，一份能量越大。短波（高频）的一份太“贵”，物体很难凑出足够能量把它发出来，于是短波辐射被压了下去。用这个假设算出的曲线与实验完美吻合。普朗克本人起初只把它当成数学技巧。

## 光电效应：光是一粒粒的

用光照射金属表面，有时会打出电子，这叫**光电效应**。实验发现的规律让波动说束手无策：

1. 每种金属都有一个**截止频率** f0。光的频率低于 f0，无论光多强、照多久，一个电子也打不出来。
2. 频率高于 f0 时，即使光很弱，电子也几乎**瞬间**飞出。
3. 飞出的电子的最大动能只与光的**频率**有关，与光的强弱无关；光越强，只是打出的电子**越多**。

按波动说，光越强能量越大，应该总能把电子“晃”出来，弱光也应该需要时间积累能量。实验结果却完全不是这样。

1905 年，爱因斯坦把普朗克的想法推进一步：**光本身就是由一个个能量子组成的**，后来叫**光子**。每个光子的能量 `E = h*f`。一个光子只能把能量交给一个电子，电子要挣脱金属的束缚需要至少一定的能量 W（**逸出功**），剩下的变成动能：

`Ek最大 = h*f - W`

<svg viewBox="0 0 560 280" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<line x1="60" y1="200" x2="540" y2="200" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#k)"/>
<line x1="60" y1="260" x2="60" y2="30" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#k)"/>
<line x1="200" y1="200" x2="480" y2="60" stroke="#3a7bd5" stroke-width="3"/>
<line x1="300" y1="200" x2="520" y2="90" stroke="#d0453a" stroke-width="3"/>
<line x1="60" y1="270" x2="200" y2="200" stroke="#3a7bd5" stroke-width="1.5" stroke-dasharray="5,4"/>
<circle cx="200" cy="200" r="4" fill="#3a7bd5"/><circle cx="300" cy="200" r="4" fill="#d0453a"/>
<text x="200" y="240" text-anchor="middle" fill="#3a7bd5">f0（金属甲）</text>
<text x="310" y="222" fill="#d0453a">f0（金属乙）</text>
<text x="70" y="34" fill="#1d2a25">电子最大动能 Ek</text>
<text x="535" y="190" text-anchor="end" fill="#1d2a25">光的频率 f</text>
<text x="380" y="80" text-anchor="end" fill="#3a7bd5">斜率 = h，各种金属都一样</text>
<text x="54" y="274" text-anchor="end" fill="#3a7bd5">-W</text>
<text x="70" y="140" fill="#1d2a25">低于 f0：再强的光</text>
<text x="70" y="160" fill="#1d2a25">也打不出电子</text>
</svg>

这个方程把三条规律都解释了：光子能量 h*f 小于 W，一个光子不够，再多光子也没用（一个电子几乎不可能同时吃到两个光子）；光子一到电子就能飞出，无须积累；光强只代表光子的数目。1916 年密立根的精密实验证实了它，图线斜率正好是 h。爱因斯坦因此获得了 1921 年诺贝尔物理学奖。

## 光子有多小

在原子世界常用电子伏特：1 eV = 1.6 × 10^-19 J。一个方便的换算：光子能量（eV）≈ 1240 ÷ 波长（nm）。可见光的光子能量约 1.8 到 3.1 eV，红光约 1.8 eV，紫光约 3.1 eV。

一支 1 mW 的红色激光笔（650 nm），每个光子的能量约 3.06 × 10^-19 J，每秒发出约 `10^-3 ÷ (3.06 × 10^-19) ≈ 3.3 × 10^15` 个光子。数量如此之多，所以平时光看起来是连续的。

光子的概念还解释了为什么紫外线会晒伤皮肤、红外线只让人觉得暖：紫外光子能量大，单个光子就能打断 DNA 分子中的化学键；红外光子能量小，再多也只是让分子振动发热。光子不但有能量，还有动量 `p = h/λ`，所以光照在物体上会产生微小的压力，“太阳帆”就靠它推动。

## 光既是波，又是粒子

干涉、衍射、偏振说明光是波；黑体辐射、光电效应说明光是一份一份的粒子。哪个对？**都对。**光在传播时表现出波动性，在与物质交换能量时表现出粒子性。用极弱的光做双缝实验，屏上的感光点一个一个随机出现，像粒子；积累足够多以后，这些点排成了干涉条纹，像波。这叫**波粒二象性**。连接两种图像的，正是 `E = h*f` 和 `p = h/λ`：左边是粒子的量，右边是波的量。

### 自测

1. 光子的频率变为 2 倍，它的能量变为几倍？
2. 某金属用红光照射打不出电子，把红光调得更强能打出吗？
3. 波长 400 nm 的紫光，一个光子的能量约多少电子伏特？

答案：1. 2 倍，E = h*f。2. 不能，每个光子的能量不变，只是光子更多。3. 约 1240 ÷ 400 = 3.1 eV。
""",
        "原子结构": """## 霓虹灯为什么是那种颜色

霓虹灯管里充的气体不同，发出的光颜色就不同：氖气发红橙色，汞蒸气发蓝白色，钠灯发橙黄色。用三棱镜把这些光分开，看到的不是彩虹那样连续的色带，而是几条分立的亮线，而且每种元素的亮线位置都是固定的，像指纹一样。为什么？要回答这个问题，就得弄清原子内部是什么样子。

## 从汤姆孙到卢瑟福

<svg viewBox="0 0 600 260" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<circle cx="100" cy="135" r="70" fill="#d0453a" fill-opacity="0.18" stroke="#d0453a"/>
<circle cx="80" cy="105" r="5" fill="#3a7bd5"/><circle cx="115" cy="95" r="5" fill="#3a7bd5"/><circle cx="70" cy="145" r="5" fill="#3a7bd5"/><circle cx="105" cy="135" r="5" fill="#3a7bd5"/><circle cx="140" cy="125" r="5" fill="#3a7bd5"/><circle cx="95" cy="170" r="5" fill="#3a7bd5"/><circle cx="130" cy="165" r="5" fill="#3a7bd5"/><circle cx="60" cy="120" r="5" fill="#3a7bd5"/>
<text x="100" y="30" text-anchor="middle" fill="#1d2a25">汤姆孙（1904）</text>
<text x="100" y="230" text-anchor="middle" fill="#1d2a25">正电荷均匀分布，</text>
<text x="100" y="250" text-anchor="middle" fill="#1d2a25">电子嵌在里面</text>
<ellipse cx="300" cy="135" rx="80" ry="30" fill="none" stroke="#1d2a25" stroke-dasharray="4,4"/>
<ellipse cx="300" cy="135" rx="45" ry="70" fill="none" stroke="#1d2a25" stroke-dasharray="4,4"/>
<circle cx="300" cy="135" r="5" fill="#d0453a"/>
<circle cx="380" cy="135" r="5" fill="#3a7bd5"/><circle cx="300" cy="65" r="5" fill="#3a7bd5"/>
<text x="300" y="30" text-anchor="middle" fill="#1d2a25">卢瑟福（1911）</text>
<text x="300" y="230" text-anchor="middle" fill="#1d2a25">极小的原子核在中心，</text>
<text x="300" y="250" text-anchor="middle" fill="#1d2a25">电子绕核运动</text>
<path d="M476 116h1M483 143h1M499 137h1M515 151h1M511 155h1M508 129h1M528 129h1M488 143h1M485 149h1M463 162h1M523 148h1M474 143h1M468 142h1M483 114h1M470 132h1M471 212h1M506 158h1M474 107h1M530 96h1M471 122h1M510 103h1M477 92h1M509 96h1M479 116h1M493 140h1M492 122h1M479 144h1M512 115h1M478 199h1M511 116h1M492 151h1M487 167h1M488 137h1M476 100h1M475 105h1M492 126h1M429 184h1M472 114h1M480 150h1M480 147h1M485 131h1M481 147h1M505 114h1M516 154h1M502 113h1M505 138h1M513 109h1M458 171h1M474 132h1M500 192h1M528 84h1M486 73h1M478 150h1M482 115h1M496 153h1M505 124h1M450 78h1M499 91h1M513 184h1M509 78h1M486 108h1M499 148h1M505 133h1M448 122h1M458 149h1M509 210h1M491 155h1M456 154h1M481 146h1M515 118h1M461 135h1M525 139h1M520 136h1M460 124h1M468 127h1M484 171h1M437 113h1M438 154h1M450 132h1M444 125h1M480 105h1M485 214h1M510 104h1M476 140h1M499 140h1M526 108h1M482 122h1M505 132h1M475 146h1M506 107h1M474 133h1M480 157h1M526 139h1M466 133h1M492 125h1M494 114h1M471 145h1M508 125h1M522 155h1M482 139h1M483 127h1M512 124h1M469 131h1M500 152h1M487 143h1M484 157h1M471 162h1M496 136h1M509 183h1M515 155h1M425 137h1M422 132h1M464 174h1M446 84h1M516 144h1M489 121h1M508 145h1M457 74h1M484 156h1M461 145h1M511 131h1M525 127h1M513 135h1M463 135h1M508 136h1M473 147h1M470 123h1M471 106h1M452 167h1M504 154h1M539 149h1M442 86h1M523 175h1M508 105h1M436 104h1M537 144h1M501 144h1M443 86h1M449 138h1M490 132h1M472 107h1M490 145h1M489 124h1M508 132h1M458 139h1M455 104h1M516 169h1M483 154h1M525 149h1M483 115h1M444 130h1M513 156h1M492 130h1M510 128h1M501 149h1M513 160h1M539 93h1M529 106h1M522 136h1M480 166h1M484 148h1M529 172h1M516 135h1M455 152h1M507 148h1M498 154h1M510 118h1M544 102h1M491 83h1M531 148h1M481 165h1M487 187h1M449 119h1M504 158h1M472 135h1M509 135h1M501 163h1M500 141h1M472 127h1M462 131h1M514 145h1M505 150h1M512 110h1M490 154h1M516 127h1M561 145h1M496 131h1M521 135h1M502 111h1M491 208h1M477 133h1M482 89h1M448 146h1M497 100h1M478 120h1M490 158h1M522 162h1M481 130h1M468 119h1M486 136h1M509 130h1M538 142h1M461 151h1M508 126h1M480 151h1M499 162h1M429 133h1M483 152h1M485 153h1M475 144h1M517 171h1M517 131h1M504 140h1M510 117h1M537 113h1M512 126h1M459 167h1M514 135h1M511 129h1M494 148h1M501 112h1M461 140h1M499 159h1M515 140h1M493 107h1M490 145h1M462 180h1M474 121h1M482 154h1M454 94h1M509 130h1M470 136h1M517 80h1M463 185h1M495 112h1M490 124h1M510 139h1M526 131h1M507 147h1M459 146h1M476 122h1M516 98h1M514 97h1M474 151h1M491 187h1M505 122h1M460 158h1M479 119h1M507 108h1M498 156h1M509 128h1M481 126h1M502 149h1M475 125h1" stroke="#3a7bd5" stroke-width="3" stroke-linecap="round" fill="none"/>
<circle cx="490" cy="135" r="4" fill="#d0453a"/>
<text x="490" y="30" text-anchor="middle" fill="#1d2a25">量子力学：电子云</text>
<text x="490" y="230" text-anchor="middle" fill="#1d2a25">点越密，在那里</text>
<text x="490" y="250" text-anchor="middle" fill="#1d2a25">找到电子的概率越大</text>
</svg>

**汤姆孙（1897 年发现电子）**：原子里有带负电的电子，原子整体不带电，那正电荷在哪？他设想原子是一团均匀的正电荷，电子像葡萄干一样嵌在里面（“葡萄干布丁”模型）。

**卢瑟福（1909 至 1911 年）**：他让 α 粒子（带正电、比电子重约 7000 倍的粒子）轰击极薄的金箔。按汤姆孙模型，正电荷均匀摊开，α 粒子应该几乎笔直穿过。结果绝大多数确实直穿而过，但有极少数（约八千分之一）被大角度弹开，甚至被弹回来。卢瑟福说，这就像“用炮弹打一张纸，炮弹却被弹了回来”。

唯一的解释是：原子的正电荷和几乎全部质量集中在中心一个极小的**原子核**里。原子半径约 10^-10 m，原子核只有约 10^-15 m，小了 10 万倍。如果原子有一座体育场那么大，原子核只是场中央的一颗绿豆，原子内部几乎全是空的。电子在核外绕核运动，像行星绕太阳。

但这个“行星模型”有个致命问题：按电磁理论，绕核转圈的电子在做加速运动，会不断辐射电磁波、损失能量，在约 10^-11 s 内就会螺旋着掉进原子核。原子应该瞬间坍缩，而且发出的光谱应该是连续的。现实中原子却很稳定，光谱是一条条线。

## 玻尔模型：能级和光谱线

1913 年，玻尔把普朗克和爱因斯坦的“能量一份一份”的思想用到原子上，提出：

1. 电子只能在一些特定的轨道上运动，对应特定的能量，叫**能级**。在这些轨道上运动时，电子不辐射能量。
2. 电子从高能级 Em 跳到低能级 En 时，放出一个光子，光子能量恰好等于两能级之差：`h*f = Em - En`。反过来，吸收恰好这么多能量的光子，电子就跳上高能级。

氢原子的能级：`En = -13.6 / n^2 eV`，n = 1, 2, 3……n = 1 是能量最低的**基态**，-13.6 eV；能量为负，表示电子被束缚着。能量升到 0，电子就脱离原子，所以 13.6 eV 是氢的电离能。

<svg viewBox="0 0 600 340" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs>
<marker id="v" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#7a3ad5"/></marker>
<marker id="r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d0453a"/></marker>
<marker id="g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#2f8f5b"/></marker>
<marker id="o" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d08a1d"/></marker></defs>
<g stroke="#1d2a25" stroke-width="2"><line x1="120" y1="300" x2="560" y2="300"/><line x1="120" y1="105" x2="560" y2="105"/><line x1="120" y1="69" x2="560" y2="69"/><line x1="120" y1="56" x2="560" y2="56"/></g>
<line x1="120" y1="40" x2="560" y2="40" stroke="#1d2a25" stroke-dasharray="5,4"/>
<text x="110" y="305" text-anchor="end" fill="#1d2a25">n=1  -13.6 eV</text>
<text x="110" y="110" text-anchor="end" fill="#1d2a25">n=2  -3.40 eV</text>
<text x="110" y="74" text-anchor="end" fill="#1d2a25">n=3  -1.51</text>
<text x="110" y="56" text-anchor="end" fill="#1d2a25">n=4  -0.85</text>
<text x="110" y="38" text-anchor="end" fill="#1d2a25">∞  0</text>
<line x1="160" y1="105" x2="160" y2="298" stroke="#7a3ad5" stroke-width="2.5" marker-end="url(#v)"/>
<line x1="200" y1="69" x2="200" y2="298" stroke="#7a3ad5" stroke-width="2.5" marker-end="url(#v)"/>
<text x="168" y="210" fill="#7a3ad5">122 nm</text>
<text x="208" y="250" fill="#7a3ad5">103 nm</text>
<text x="150" y="325" fill="#7a3ad5">莱曼系：紫外</text>
<line x1="320" y1="69" x2="320" y2="103" stroke="#d0453a" stroke-width="2.5" marker-end="url(#r)"/>
<line x1="360" y1="56" x2="360" y2="103" stroke="#2f8f5b" stroke-width="2.5" marker-end="url(#g)"/>
<text x="310" y="140" text-anchor="end" fill="#d0453a">656 nm 红</text>
<text x="368" y="140" fill="#2f8f5b">486 nm 蓝绿</text>
<text x="300" y="170" fill="#1d2a25">巴耳末系：可见光</text>
<line x1="500" y1="56" x2="500" y2="67" stroke="#d08a1d" stroke-width="2.5" marker-end="url(#o)"/>
<text x="508" y="92" fill="#d08a1d">1875 nm</text>
<text x="460" y="170" fill="#d08a1d">帕邢系：红外</text>
</svg>

电子落回 n = 1 的一组谱线都在紫外区（莱曼系）；落回 n = 2 的一组有四条在可见光区（巴耳末系），其中 3 → 2 是著名的 656 nm 红线（下面的例题会算），4 → 2 是 486 nm 的蓝绿线。再算一条：2 → 1，光子能量 `13.6 × (1 - 1/4) = 10.2 eV`，波长 `1240 ÷ 10.2 ≈ 122 nm`，在紫外。

能级是分立的，能级差也是分立的，所以原子只发出特定波长的光：这就是线状光谱的来历。白光穿过冷气体时，特定波长被吸收，彩色光谱上会出现暗线。天文学家正是靠这些“指纹”知道遥远恒星由什么元素组成。氦就是先在太阳光谱中发现、后来才在地球上找到的。

## 电子云

玻尔模型对氢很成功，对多电子原子就不行了。后来的量子力学指出，电子并没有确定的轨道，我们只能说电子出现在某处的**概率**有多大。把这种概率分布画出来，像一团云：点越密的地方，越可能找到电子，叫**电子云**。玻尔的“轨道半径”，大致是电子云最浓的位置。电子云有球形的、哑铃形的等各种形状，叫原子轨道，它们决定了原子怎样结合成分子。

## 泡利原理与元素周期表

一个原子里有很多电子时，为什么不都挤到能量最低的 n = 1 层去？因为**泡利不相容原理**：一个原子中不能有两个电子处于完全相同的量子状态。每个原子轨道最多只能容纳两个电子（它们的“自旋”相反）。于是第 n 层最多容纳 `2*n^2` 个电子：第一层 2 个，第二层 8 个，第三层 18 个……电子从能量最低的位置开始逐个往上填。

这一条原理解释了整张元素周期表：

- 周期表的每一行对应电子开始填一个新的壳层，各行的元素数是 2、8、8、18、18、32（第三行只有 8 个，是因为能量更高的 3d 轨道要等到第四行才填）。
- 同一列的元素最外层电子数相同，化学性质就相似。锂、钠、钾最外层都只有 1 个电子，很容易失去它，都是活泼金属；氦、氖、氩外层填满，几乎不发生化学反应。

如果没有泡利原理，所有电子都会落到最低能级，各种元素的化学性质差不多，世界上就不会有丰富的化学，也就不会有我们。

### 自测

1. 卢瑟福实验中，绝大多数 α 粒子笔直穿过金箔，说明了什么？
2. 把处于 n = 2 能级的氢原子电离，至少需要多少能量？
3. 钠和钾的化学性质为什么相似？

答案：1. 原子内部绝大部分是空的，原子核极小。2. 3.40 eV（从 -3.40 eV 升到 0）。3. 它们的最外层都只有 1 个电子。
""",
        "波函数与不确定性": """## 电子也会干涉

讲光的粒子性时说过，光既是波又是粒子。1924 年，德布罗意反过来问：电子这样的“粒子”会不会也是波？他提出，动量为 p 的粒子有一个波长：

`λ = h / p`

h 是普朗克常量。一个经过 100 V 电压加速的电子，动量约 5.4 × 10^-24 kg·m/s，波长约 1.2 × 10^-10 m，和晶体中原子的间距差不多。1927 年，戴维森和革末用电子束照射镍晶体，果然得到了衍射图样。而一个 0.145 kg、以 40 m/s 飞行的棒球，波长只有约 10^-34 m，小到没有任何办法察觉，所以日常物体看不出波动性。

最能说明问题的是**电子的双缝实验**。让电子枪发射得极慢，保证每次只有一个电子在路上：

<svg viewBox="0 0 610 240" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<text x="305" y="24" text-anchor="middle" fill="#1d2a25">电子一个一个通过双缝，在屏上留下的点（模拟）</text>
<rect x="20" y="40" width="175" height="150" fill="#1d2a25" fill-opacity="0.04" stroke="#1d2a25"/><path d="M85 133h1M31 163h1M132 134h1M88 127h1M137 166h1M86 118h1M133 123h1M109 146h1M62 183h1M111 46h1M131 133h1M82 149h1" stroke="#3a7bd5" stroke-width="3" stroke-linecap="round" fill="none"/><text x="107.5" y="212" text-anchor="middle" fill="#1d2a25">12 个电子</text><rect x="215" y="40" width="175" height="150" fill="#1d2a25" fill-opacity="0.04" stroke="#1d2a25"/><path d="M279 96h1M257 106h1M271 162h1M275 85h1M354 93h1M242 178h1M331 85h1M275 54h1M357 172h1M316 150h1M331 103h1M275 166h1M277 120h1M358 156h1M359 133h1M307 111h1M351 52h1M303 89h1M276 127h1M278 91h1M280 155h1M324 97h1M302 104h1M337 104h1M351 57h1M246 163h1M355 153h1M304 59h1M257 79h1M284 100h1M276 56h1M303 103h1M346 142h1M305 135h1M270 142h1M282 95h1M299 110h1M255 146h1M310 83h1M331 170h1M374 178h1M348 140h1M309 114h1M277 140h1M328 69h1M295 69h1M303 153h1M277 101h1M247 103h1M282 127h1M331 118h1M296 119h1M328 124h1M324 95h1M256 121h1M300 50h1M280 129h1M254 74h1M352 109h1M249 68h1M286 48h1M301 47h1M253 111h1M276 51h1M275 141h1M283 141h1M300 145h1M280 101h1M257 66h1M328 46h1M309 69h1M235 181h1M276 107h1M300 122h1M328 74h1M274 56h1M253 176h1M300 102h1M247 147h1M327 150h1M287 66h1M308 68h1M247 105h1M274 122h1M325 174h1M356 63h1M304 122h1M306 70h1M277 158h1M306 165h1" stroke="#3a7bd5" stroke-width="3" stroke-linecap="round" fill="none"/><text x="302.5" y="212" text-anchor="middle" fill="#1d2a25">90 个电子</text><rect x="410" y="40" width="175" height="150" fill="#1d2a25" fill-opacity="0.04" stroke="#1d2a25"/><path d="M517 126h1M570 139h1M475 171h1M479 63h1M445 119h1M523 52h1M543 71h1M504 59h1M495 88h1M430 168h1M544 121h1M499 89h1M473 183h1M523 181h1M474 122h1M473 116h1M448 131h1M466 48h1M529 169h1M476 170h1M425 94h1M478 105h1M520 106h1M531 107h1M422 112h1M479 135h1M502 56h1M526 73h1M518 153h1M465 168h1M447 49h1M497 165h1M556 101h1M478 80h1M470 75h1M517 151h1M487 156h1M494 167h1M446 152h1M471 125h1M480 83h1M493 81h1M445 184h1M568 144h1M541 109h1M543 139h1M551 121h1M522 152h1M498 164h1M445 183h1M516 63h1M478 185h1M517 144h1M467 108h1M469 125h1M498 176h1M494 175h1M482 111h1M444 150h1M499 56h1M578 54h1M493 95h1M524 180h1M493 92h1M452 58h1M474 83h1M448 72h1M476 105h1M523 174h1M454 179h1M453 177h1M468 75h1M553 80h1M446 182h1M525 80h1M470 91h1M468 113h1M477 164h1M476 96h1M494 108h1M456 121h1M506 171h1M426 162h1M499 74h1M532 71h1M527 147h1M501 89h1M546 54h1M448 94h1M497 114h1M547 165h1M445 63h1M496 156h1M466 133h1M470 123h1M474 93h1M521 151h1M550 150h1M472 150h1M472 76h1M565 136h1M495 125h1M472 172h1M526 124h1M500 183h1M524 146h1M502 128h1M519 88h1M518 119h1M502 166h1M495 104h1M480 182h1M545 121h1M520 102h1M445 153h1M449 144h1M488 94h1M523 170h1M472 68h1M520 60h1M491 182h1M515 77h1M514 178h1M465 81h1M477 66h1M506 149h1M529 118h1M497 86h1M443 112h1M501 97h1M437 180h1M482 69h1M475 94h1M519 135h1M524 114h1M542 145h1M520 165h1M481 152h1M427 60h1M453 163h1M468 168h1M501 100h1M445 133h1M542 165h1M480 156h1M573 108h1M494 87h1M474 183h1M499 92h1M474 75h1M567 103h1M424 138h1M533 78h1M476 83h1M525 172h1M472 55h1M452 116h1M447 150h1M493 141h1M491 180h1M502 161h1M488 84h1M524 78h1M522 114h1M515 109h1M521 117h1M498 79h1M501 94h1M466 116h1M515 128h1M551 172h1M519 71h1M555 56h1M503 146h1M476 90h1M499 62h1M524 85h1M541 99h1M453 95h1M500 178h1M521 160h1M490 94h1M505 129h1M524 78h1M478 44h1M417 89h1M500 101h1M497 86h1M567 183h1M545 74h1M524 174h1M522 66h1M502 174h1M498 57h1M551 142h1M505 84h1M492 55h1M445 120h1M502 134h1M500 185h1M542 171h1M501 82h1M499 72h1M448 179h1M425 53h1M418 171h1M472 121h1M548 117h1M471 101h1M520 82h1M519 108h1M516 139h1M493 50h1M451 85h1M503 151h1M476 148h1M525 139h1M547 131h1M443 48h1M524 69h1M521 69h1M497 138h1M470 98h1M449 65h1M473 95h1M468 143h1M492 123h1M503 81h1M448 176h1M525 76h1M525 126h1M514 105h1M508 95h1M526 177h1M497 154h1M516 157h1M525 51h1M475 141h1M496 166h1M517 68h1M499 45h1M500 139h1M505 176h1M453 69h1M465 46h1M441 74h1M475 106h1M426 104h1M488 100h1M488 155h1M528 93h1M489 46h1M456 151h1M501 66h1M552 136h1M476 120h1M524 49h1M499 65h1M491 156h1M474 138h1M463 181h1M472 84h1M476 172h1M500 83h1M515 65h1M504 52h1M502 95h1M424 174h1M493 127h1M553 147h1M520 63h1M547 111h1M516 61h1M529 137h1M442 184h1M520 139h1M477 90h1M472 164h1M497 75h1M519 166h1M468 149h1M499 92h1M550 85h1M526 99h1M471 121h1M566 71h1M468 173h1M517 126h1M471 55h1M500 178h1M420 142h1M468 97h1M451 163h1M476 84h1M501 65h1M455 131h1M493 99h1M465 162h1M523 151h1M549 64h1M449 118h1M468 94h1M493 181h1M544 53h1M474 109h1M451 85h1M450 176h1M503 47h1M549 127h1M547 137h1M520 67h1M495 78h1M524 60h1M421 117h1M547 140h1M482 98h1M568 122h1M427 107h1M505 69h1M472 48h1M524 149h1M524 76h1M449 46h1M469 76h1M519 63h1M545 133h1M521 59h1M500 92h1M518 68h1M471 117h1M503 144h1M530 172h1M518 45h1M518 79h1M520 73h1M470 92h1M549 55h1M551 170h1M478 138h1M495 67h1M445 179h1M521 115h1M527 177h1M450 124h1M474 61h1M453 105h1M455 146h1M503 144h1M499 46h1M566 134h1M505 142h1M495 62h1M542 184h1M471 134h1M494 173h1M548 52h1M501 113h1M550 181h1M467 76h1M499 120h1M495 109h1M525 164h1M499 111h1M500 80h1M544 57h1M496 76h1M515 63h1M450 164h1M496 178h1M475 132h1M448 107h1M516 120h1M499 90h1M541 113h1M498 119h1M453 107h1M466 73h1M574 51h1M468 186h1M549 153h1M525 154h1M497 169h1M471 160h1M545 174h1M477 49h1M502 89h1M521 178h1M526 85h1M445 148h1M476 171h1M495 171h1M474 164h1M544 88h1M496 158h1M498 71h1M455 90h1M517 158h1M439 79h1M422 175h1M466 49h1M571 107h1M577 169h1M545 119h1M492 166h1M475 172h1M527 56h1M496 78h1M492 62h1M547 114h1M491 166h1M473 74h1M497 135h1M555 102h1M498 167h1M471 179h1M418 112h1M466 151h1M525 75h1M527 125h1M471 70h1M532 118h1M516 58h1M455 127h1M509 125h1M476 169h1M467 122h1M492 146h1M441 73h1M528 109h1M450 141h1M427 152h1M471 148h1M488 121h1M518 167h1M501 179h1M480 116h1M451 123h1M549 79h1M469 52h1M469 171h1M523 164h1M471 143h1M519 108h1M489 165h1M496 64h1M472 145h1M498 166h1M446 126h1M577 91h1M527 104h1M477 52h1M541 104h1M477 94h1M469 84h1M492 53h1M430 111h1M504 141h1M526 59h1M478 181h1M493 126h1M519 140h1M491 54h1M531 153h1M497 102h1M490 72h1M490 159h1M521 184h1M525 115h1M444 159h1M513 53h1M517 103h1M450 124h1M522 153h1M475 90h1M468 120h1M450 142h1M467 164h1M468 92h1M498 71h1M437 132h1" stroke="#3a7bd5" stroke-width="3" stroke-linecap="round" fill="none"/><text x="497.5" y="212" text-anchor="middle" fill="#1d2a25">480 个电子</text>
<text x="305" y="234" text-anchor="middle" fill="#1d2a25">每个点的位置都是随机的，积累多了却排成干涉条纹</text>
</svg>

- 每个电子打到屏上，都只留下**一个点**，像一颗粒子。
- 点出现在哪里，**无法预言**，看起来完全随机。
- 但电子多了以后，这些点排成了**明暗相间的干涉条纹**。条纹暗的地方，电子几乎从不去。

每次只有一个电子，没有别的电子和它干涉，那么它是在和谁干涉？答案是：它在和**它自己**干涉。单个电子以某种方式“同时经过了两条缝”。

## 波函数：概率的波

量子力学用**波函数** ψ（读作“普西”）描述一个粒子的状态。ψ 是遍布空间的一种波，它本身不是能直接看见的东西，但它决定了测量结果的概率：

> 在某处找到粒子的概率，正比于该处波函数的平方 |ψ|^2。（玻恩的解释）

这就解释了双缝实验：

- 电子的波函数从两条缝同时通过，变成两部分 ψ1 和 ψ2，在屏上相遇叠加为 ψ1 + ψ2。
- 叠加时有的地方波峰遇波峰，|ψ1 + ψ2|^2 大，是亮纹；有的地方波峰遇波谷，相互抵消为零，是暗纹。
- 每一个电子落在哪里是随机的，但大量电子的分布严格服从 |ψ|^2。

所以量子力学能精确预言的是**概率**，而不是单个事件的结果。这不是因为我们知道得不够多，而是自然本身在这一层就是概率性的。

## 测量的作用

<svg viewBox="0 0 600 220" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<line x1="30" y1="150" x2="290" y2="150" stroke="#1d2a25"/>
<polyline points="40.0,150.0 42.0,149.8 44.0,149.1 46.0,148.0 48.0,146.4 50.0,144.5 52.0,142.5 54.0,140.5 56.0,139.0 58.0,138.0 60.0,137.8 62.0,138.5 64.0,140.0 66.0,142.2 68.0,144.8 70.0,147.2 72.0,149.1 74.0,150.0 76.0,149.4 78.0,147.3 80.0,143.5 82.0,138.3 84.0,132.2 86.0,125.8 88.0,120.1 90.0,115.6 92.0,113.2 94.0,113.3 96.0,115.9 98.0,120.9 100.0,127.5 102.0,134.9 104.0,141.9 106.0,147.2 108.0,149.9 110.0,149.1 112.0,144.5 114.0,136.4 116.0,125.5 118.0,113.0 120.0,100.4 122.0,89.5 124.0,81.6 126.0,78.0 128.0,79.3 130.0,85.4 132.0,95.6 134.0,108.4 136.0,122.2 138.0,134.8 140.0,144.4 142.0,149.5 144.0,149.1 146.0,143.0 148.0,132.0 150.0,117.3 152.0,100.9 154.0,85.0 156.0,71.8 158.0,63.1 160.0,60.0 162.0,63.1 164.0,71.8 166.0,85.0 168.0,100.9 170.0,117.3 172.0,132.0 174.0,143.0 176.0,149.1 178.0,149.5 180.0,144.4 182.0,134.8 184.0,122.2 186.0,108.4 188.0,95.6 190.0,85.4 192.0,79.3 194.0,78.0 196.0,81.6 198.0,89.5 200.0,100.4 202.0,113.0 204.0,125.5 206.0,136.4 208.0,144.5 210.0,149.1 212.0,149.9 214.0,147.2 216.0,141.9 218.0,134.9 220.0,127.5 222.0,120.9 224.0,115.9 226.0,113.3 228.0,113.2 230.0,115.6 232.0,120.1 234.0,125.8 236.0,132.2 238.0,138.3 240.0,143.5 242.0,147.3 244.0,149.4 246.0,150.0 248.0,149.1 250.0,147.2 252.0,144.8 254.0,142.2 256.0,140.0 258.0,138.5 260.0,137.8 262.0,138.0 264.0,139.0 266.0,140.5 268.0,142.5 270.0,144.5 272.0,146.4 274.0,148.0 276.0,149.1 278.0,149.8 280.0,150.0" fill="none" stroke="#3a7bd5" stroke-width="2.5"/>
<text x="160" y="30" text-anchor="middle" fill="#3a7bd5">不去测电子走哪条缝</text>
<text x="160" y="176" text-anchor="middle" fill="#1d2a25">干涉条纹：ψ1 + ψ2 先相加，</text>
<text x="160" y="198" text-anchor="middle" fill="#1d2a25">再平方</text>
<line x1="310" y1="150" x2="570" y2="150" stroke="#1d2a25"/>
<polyline points="320.0,150.0 322.0,150.0 324.0,150.0 326.0,150.0 328.0,150.0 330.0,150.0 332.0,150.0 334.0,150.0 336.0,150.0 338.0,150.0 340.0,150.0 342.0,150.0 344.0,150.0 346.0,150.0 348.0,150.0 350.0,150.0 352.0,150.0 354.0,150.0 356.0,150.0 358.0,150.0 360.0,150.0 362.0,150.0 364.0,150.0 366.0,150.0 368.0,149.9 370.0,149.9 372.0,149.9 374.0,149.9 376.0,149.8 378.0,149.8 380.0,149.7 382.0,149.6 384.0,149.5 386.0,149.4 388.0,149.2 390.0,149.0 392.0,148.7 394.0,148.4 396.0,148.0 398.0,147.6 400.0,147.0 402.0,146.4 404.0,145.6 406.0,144.8 408.0,143.8 410.0,142.6 412.0,141.3 414.0,139.8 416.0,138.1 418.0,136.3 420.0,134.2 422.0,132.0 424.0,129.6 426.0,127.0 428.0,124.2 430.0,121.2 432.0,118.2 434.0,115.0 436.0,111.7 438.0,108.3 440.0,105.0 442.0,101.7 444.0,98.5 446.0,95.3 448.0,92.4 450.0,89.7 452.0,87.2 454.0,85.0 456.0,83.2 458.0,81.7 460.0,80.7 462.0,80.0 464.0,79.8 466.0,80.0 468.0,80.7 470.0,81.7 472.0,83.2 474.0,85.0 476.0,87.2 478.0,89.7 480.0,92.4 482.0,95.3 484.0,98.5 486.0,101.7 488.0,105.0 490.0,108.3 492.0,111.7 494.0,115.0 496.0,118.2 498.0,121.2 500.0,124.2 502.0,127.0 504.0,129.6 506.0,132.0 508.0,134.2 510.0,136.3 512.0,138.1 514.0,139.8 516.0,141.3 518.0,142.6 520.0,143.8 522.0,144.8 524.0,145.6 526.0,146.4 528.0,147.0 530.0,147.6 532.0,148.0 534.0,148.4 536.0,148.7 538.0,149.0 540.0,149.2 542.0,149.4 544.0,149.5 546.0,149.6 548.0,149.7 550.0,149.8 552.0,149.8 554.0,149.9 556.0,149.9 558.0,149.9 560.0,149.9" fill="none" stroke="#d0453a" stroke-width="1.5" stroke-dasharray="5,4"/>
<polyline points="320.0,149.9 322.0,149.9 324.0,149.9 326.0,149.9 328.0,149.8 330.0,149.8 332.0,149.7 334.0,149.6 336.0,149.5 338.0,149.4 340.0,149.2 342.0,149.0 344.0,148.7 346.0,148.4 348.0,148.0 350.0,147.6 352.0,147.0 354.0,146.4 356.0,145.6 358.0,144.8 360.0,143.8 362.0,142.6 364.0,141.3 366.0,139.8 368.0,138.1 370.0,136.3 372.0,134.2 374.0,132.0 376.0,129.6 378.0,127.0 380.0,124.2 382.0,121.2 384.0,118.2 386.0,115.0 388.0,111.7 390.0,108.3 392.0,105.0 394.0,101.7 396.0,98.5 398.0,95.3 400.0,92.4 402.0,89.7 404.0,87.2 406.0,85.0 408.0,83.2 410.0,81.7 412.0,80.7 414.0,80.0 416.0,79.8 418.0,80.0 420.0,80.7 422.0,81.7 424.0,83.2 426.0,85.0 428.0,87.2 430.0,89.7 432.0,92.4 434.0,95.3 436.0,98.5 438.0,101.7 440.0,105.0 442.0,108.3 444.0,111.7 446.0,115.0 448.0,118.2 450.0,121.2 452.0,124.2 454.0,127.0 456.0,129.6 458.0,132.0 460.0,134.2 462.0,136.3 464.0,138.1 466.0,139.8 468.0,141.3 470.0,142.6 472.0,143.8 474.0,144.8 476.0,145.6 478.0,146.4 480.0,147.0 482.0,147.6 484.0,148.0 486.0,148.4 488.0,148.7 490.0,149.0 492.0,149.2 494.0,149.4 496.0,149.5 498.0,149.6 500.0,149.7 502.0,149.8 504.0,149.8 506.0,149.9 508.0,149.9 510.0,149.9 512.0,149.9 514.0,150.0 516.0,150.0 518.0,150.0 520.0,150.0 522.0,150.0 524.0,150.0 526.0,150.0 528.0,150.0 530.0,150.0 532.0,150.0 534.0,150.0 536.0,150.0 538.0,150.0 540.0,150.0 542.0,150.0 544.0,150.0 546.0,150.0 548.0,150.0 550.0,150.0 552.0,150.0 554.0,150.0 556.0,150.0 558.0,150.0 560.0,150.0" fill="none" stroke="#d0453a" stroke-width="1.5" stroke-dasharray="5,4"/>
<polyline points="320.0,149.9 322.0,149.9 324.0,149.9 326.0,149.9 328.0,149.8 330.0,149.8 332.0,149.7 334.0,149.6 336.0,149.5 338.0,149.4 340.0,149.2 342.0,149.0 344.0,148.7 346.0,148.4 348.0,148.0 350.0,147.6 352.0,147.0 354.0,146.4 356.0,145.6 358.0,144.8 360.0,143.7 362.0,142.6 364.0,141.3 366.0,139.8 368.0,138.1 370.0,136.2 372.0,134.1 374.0,131.9 376.0,129.4 378.0,126.7 380.0,123.9 382.0,120.8 384.0,117.6 386.0,114.3 388.0,110.9 390.0,107.3 392.0,103.7 394.0,100.1 396.0,96.5 398.0,92.9 400.0,89.4 402.0,86.1 404.0,82.8 406.0,79.8 408.0,77.0 410.0,74.3 412.0,72.0 414.0,69.8 416.0,68.0 418.0,66.3 420.0,64.9 422.0,63.7 424.0,62.8 426.0,62.0 428.0,61.4 430.0,60.9 432.0,60.5 434.0,60.3 436.0,60.1 438.0,60.0 440.0,60.0 442.0,60.0 444.0,60.1 446.0,60.3 448.0,60.5 450.0,60.9 452.0,61.4 454.0,62.0 456.0,62.8 458.0,63.7 460.0,64.9 462.0,66.3 464.0,68.0 466.0,69.8 468.0,72.0 470.0,74.3 472.0,77.0 474.0,79.8 476.0,82.8 478.0,86.1 480.0,89.4 482.0,92.9 484.0,96.5 486.0,100.1 488.0,103.7 490.0,107.3 492.0,110.9 494.0,114.3 496.0,117.6 498.0,120.8 500.0,123.9 502.0,126.7 504.0,129.4 506.0,131.9 508.0,134.1 510.0,136.2 512.0,138.1 514.0,139.8 516.0,141.3 518.0,142.6 520.0,143.7 522.0,144.8 524.0,145.6 526.0,146.4 528.0,147.0 530.0,147.6 532.0,148.0 534.0,148.4 536.0,148.7 538.0,149.0 540.0,149.2 542.0,149.4 544.0,149.5 546.0,149.6 548.0,149.7 550.0,149.8 552.0,149.8 554.0,149.9 556.0,149.9 558.0,149.9 560.0,149.9" fill="none" stroke="#d0453a" stroke-width="2.5"/>
<text x="440" y="30" text-anchor="middle" fill="#d0453a">在缝旁测出它走哪条缝</text>
<text x="440" y="176" text-anchor="middle" fill="#1d2a25">条纹消失：两条缝各自的分布</text>
<text x="440" y="198" text-anchor="middle" fill="#1d2a25">（虚线）直接相加</text>
</svg>

如果在缝边装一个探测器，看清每个电子到底走了哪一条缝，会怎样？结果每次都只在一条缝里探测到完整的电子，而屏上的**干涉条纹消失了**，只剩一片平滑的分布：正是两条缝各自的分布直接相加，就像弹珠分别从两个洞里射出来那样，没有任何相互抵消。

测量不是被动地“看一眼”。为了知道电子的位置，探测器必须与它相互作用（比如用光子去撞它），这会改变电子的状态：测量之后，波函数“坍缩”到与测量结果对应的那一部分，ψ1 和 ψ2 不再同时存在，也就没有了干涉。只要电子走哪条缝的信息被记录下来（不管有没有人去看），干涉就会消失。

## 不确定性原理

1927 年，海森堡发现：一个粒子的位置和动量不能同时有确定的值。它们的不确定量满足：

`Δx * Δp ≥ ħ/2`

- Δx：位置的不确定量，m
- Δp：动量的不确定量，kg·m/s
- ħ（读作“h 拔”）= h/(2π) ≈ 1.055 × 10^-34 J·s

**它的含义**：位置越确定，动量就越不确定，反之亦然。这来自粒子的波动性。一列波长确定（动量确定）的波必须在空间中延伸得很长，没有确定的位置；要把波限制在一小块地方，就必须把许多不同波长叠加起来，动量就不确定了。让电子穿过一条缝也是这样：缝越窄（Δx 越小），电子穿过后散开得越厉害（横向动量越不确定）。

它有实实在在的后果：原子不会坍缩。电子若被压缩到原子核那么小的范围里，动量的不确定量会大到使它的动能远远超过电力能束缚住的程度。原子的大小，正是电子的势能和这种“不确定性动能”平衡的结果。

## 常见误解

- **“只是测量仪器太粗糙，干扰了粒子。”**不对。即使用理想的仪器，粒子本来就不同时具有确定的位置和动量，下面的例题会算出它对电子有多大影响。
- **“量子力学说一切都不确定，怎么都行。”**不对。它对概率分布的预言精确到小数点后十几位，是人类最精确的理论之一。
- **“宏观物体也明显受影响。”**不对。ħ 极小，对棒球、汽车这样的物体，不确定量小到毫无意义。
- **“测量需要有意识的观察者。”**不对。任何能记录信息的物理相互作用都起作用。

### 自测

1. 单个电子穿过双缝后落在屏上哪一点，能预言吗？
2. 在缝旁探测电子究竟走了哪条缝，屏上的干涉条纹会怎样？
3. 把电子限制在更小的区域里，它的动量不确定量会怎样变化？

答案：1. 不能，只能预言它落在各处的概率，概率正比于 |ψ|^2。2. 消失，变成两条缝各自分布的简单相加。3. 变大，因为 Δx * Δp ≥ ħ/2。
""",
        "薛定谔方程": """## 波函数也要服从一个方程

在牛顿力学里，知道了物体受的力，用 `F = m*a` 就能算出它以后怎样运动。上一课说，量子世界里粒子的状态由波函数 ψ 描述。那么 ψ 怎样随时间变化？在一个给定的环境（比如原子核的电场）中，ψ 是什么形状、粒子能有哪些能量？1926 年，薛定谔写出了回答这些问题的方程。它在量子力学中的地位，相当于 `F = m*a` 在经典力学中的地位。

## 方程在说什么

能量确定的状态（叫**定态**，比如原子中电子的各个能级）满足的方程，一维情形写成：

`-(ħ^2/(2*m)) * ψ'' + V*ψ = E*ψ`

- ψ：波函数，随位置 x 变化
- ψ''：ψ 的“弯曲程度”（数学上叫二阶导数）。波长越短，波弯得越厉害，ψ'' 越大
- m：粒子质量；ħ = h/(2π)
- V：势能，随位置变化，描述粒子所处的环境（比如电子在原子核附近的电势能）
- E：粒子的总能量

不懂微积分也能读懂它的意思：**动能 + 势能 = 总能量**，只是每一项都作用在波函数上。左边第一项就是动能：由德布罗意关系 p = h/λ，波长越短动量越大，动能越大；而波长越短，波函数弯得越厉害。所以“弯曲程度”代表动能。

由此能看出波函数的大致形状：

- 在 **E > V** 的地方（经典物理允许粒子去的地方），动能为正，ψ 像正弦波一样起伏振荡。E - V 越大，振荡越密。
- 在 **E < V** 的地方（经典物理认为粒子绝对去不了的地方），ψ 不振荡，而是迅速地**指数衰减**，但并不立刻变成零。

还有一个要求：ψ 必须处处连续、平滑，不能突然断开。正是这个要求，加上边界条件，让能量变得分立。

## 无限深势阱：能量为什么是分立的

<svg viewBox="0 0 600 310" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<rect x="130" y="20" width="20" height="270" fill="#1d2a25" fill-opacity="0.6"/><rect x="450" y="20" width="20" height="270" fill="#1d2a25" fill-opacity="0.6"/>
<line x1="150" y1="290" x2="450" y2="290" stroke="#1d2a25" stroke-width="2"/>
<line x1="150" y1="250" x2="450" y2="250" stroke="#1d2a25" stroke-dasharray="3,4"/><polyline points="150,250.0 155,248.5 160,247.1 165,245.6 170,244.2 175,242.8 180,241.3 185,240.0 190,238.6 195,237.3 200,236.0 205,234.8 210,233.5 215,232.4 220,231.3 225,230.2 230,229.2 235,228.2 240,227.3 245,226.5 250,225.8 255,225.1 260,224.4 265,223.9 270,223.4 275,223.0 280,222.6 285,222.3 290,222.2 295,222.0 300,222.0 305,222.0 310,222.2 315,222.3 320,222.6 325,223.0 330,223.4 335,223.9 340,224.4 345,225.1 350,225.8 355,226.5 360,227.3 365,228.2 370,229.2 375,230.2 380,231.3 385,232.4 390,233.5 395,234.8 400,236.0 405,237.3 410,238.6 415,240.0 420,241.3 425,242.8 430,244.2 435,245.6 440,247.1 445,248.5 450,250.0" fill="none" stroke="#3a7bd5" stroke-width="2.5"/><text x="478" y="255" fill="#3a7bd5">n = 1：E1</text><line x1="150" y1="185" x2="450" y2="185" stroke="#1d2a25" stroke-dasharray="3,4"/><polyline points="150,185.0 155,182.1 160,179.2 165,176.3 170,173.6 175,171.0 180,168.5 185,166.3 190,164.2 195,162.3 200,160.8 205,159.4 210,158.4 215,157.6 220,157.2 225,157.0 230,157.2 235,157.6 240,158.4 245,159.4 250,160.8 255,162.3 260,164.2 265,166.3 270,168.5 275,171.0 280,173.6 285,176.3 290,179.2 295,182.1 300,185.0 305,187.9 310,190.8 315,193.7 320,196.4 325,199.0 330,201.5 335,203.7 340,205.8 345,207.7 350,209.2 355,210.6 360,211.6 365,212.4 370,212.8 375,213.0 380,212.8 385,212.4 390,211.6 395,210.6 400,209.2 405,207.7 410,205.8 415,203.7 420,201.5 425,199.0 430,196.4 435,193.7 440,190.8 445,187.9 450,185.0" fill="none" stroke="#2f8f5b" stroke-width="2.5"/><text x="478" y="190" fill="#2f8f5b">n = 2：4*E1</text><line x1="150" y1="85" x2="450" y2="85" stroke="#1d2a25" stroke-dasharray="3,4"/><polyline points="150,85.0 155,80.6 160,76.3 165,72.3 170,68.5 175,65.2 180,62.3 185,60.1 190,58.4 195,57.3 200,57.0 205,57.3 210,58.4 215,60.1 220,62.3 225,65.2 230,68.5 235,72.3 240,76.3 245,80.6 250,85.0 255,89.4 260,93.7 265,97.7 270,101.5 275,104.8 280,107.7 285,109.9 290,111.6 295,112.7 300,113.0 305,112.7 310,111.6 315,109.9 320,107.7 325,104.8 330,101.5 335,97.7 340,93.7 345,89.4 350,85.0 355,80.6 360,76.3 365,72.3 370,68.5 375,65.2 380,62.3 385,60.1 390,58.4 395,57.3 400,57.0 405,57.3 410,58.4 415,60.1 420,62.3 425,65.2 430,68.5 435,72.3 440,76.3 445,80.6 450,85.0" fill="none" stroke="#d0453a" stroke-width="2.5"/><text x="478" y="90" fill="#d0453a">n = 3：9*E1</text>
<text x="20" y="40" fill="#1d2a25">无限高的“墙”</text>
<text x="20" y="60" fill="#1d2a25">粒子出不去</text>
<text x="300" y="306" text-anchor="middle" fill="#1d2a25">阱宽 L：两端 ψ = 0，只能放下整数个半波长</text>
<text x="478" y="40" fill="#1d2a25">能量</text>
<text x="478" y="58" fill="#1d2a25">（未按比例）</text>
</svg>

最简单的例子：一个粒子被关在宽度为 L 的一维“盒子”里，盒壁高到无穷大，粒子绝对出不去。盒子外 ψ = 0，ψ 又必须连续，所以在两面墙上 **ψ = 0**。

这和两端固定的琴弦一模一样！琴弦两端是波节，只能形成整数个半波长的驻波。这里也一样：

- 只能放下整数个半波长：`L = n*λ/2`，即 `λ = 2L/n`，n = 1, 2, 3……
- 动量 `p = h/λ = n*h/(2L)`
- 能量（全是动能）`E = p^2/(2m)`，得 `En = n^2 * h^2 / (8*m*L^2)`

能量只能取 E1、4E1、9E1……这些分立的值。能量的**量子化**并不是额外硬加的规定，而是波必须恰好装进盒子的自然结果。原子里电子的能级也是这样来的，只是“盒子”换成了原子核的电场，形状复杂些。

还有几点值得注意：

- 没有 n = 0：那意味着 ψ 处处为零，盒子里根本没有粒子。所以最低能量 E1 > 0，粒子永远不能完全静止。这与不确定性原理一致：位置被限制在 L 以内，动量就不可能确定为零。
- E 与 L^2 成反比：盒子越小，能级间隔越大。下面的例题算一个 1 nm 宽的势阱，这正是“量子点”的原理：量子点越小，发出的光越偏蓝。
- E 与 m 成反比：质量越大，能级越密。把一颗 1 g 的珠子关在 1 cm 的盒子里，`E1 = (6.63 × 10^-34)^2 ÷ (8 × 10^-3 × 10^-4) ≈ 5.5 × 10^-61 J`，小到能量看起来完全连续，所以宏观世界察觉不到量子化。
- 看 n = 2 的波函数：阱的正中间 ψ = 0，粒子永远不会在那里被发现，却能出现在两侧。经典的小球做不到这一点。

## 隧穿效应

<svg viewBox="0 0 600 260" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<rect x="280" y="60" width="60" height="150" fill="#d08a1d" fill-opacity="0.3" stroke="#1d2a25"/>
<line x1="20" y1="150" x2="580" y2="150" stroke="#1d2a25" stroke-dasharray="3,4"/>
<polyline points="30,186.0 34,189.8 38,188.6 42,182.4 46,172.0 50,158.9 54,144.6 58,131.0 62,119.9 66,112.6 70,110.0 74,112.6 78,119.9 82,131.0 86,144.6 90,158.9 94,172.0 98,182.4 102,188.6 106,189.8 110,186.0 114,177.6 118,165.7 122,151.8 126,137.6 130,125.1 134,115.7 138,110.6 142,110.6 146,115.7 150,125.1 154,137.6 158,151.8 162,165.7 166,177.6 170,186.0 174,189.8 178,188.6 182,182.4 186,172.0 190,158.9 194,144.6 198,131.0 202,119.9 206,112.6 210,110.0 214,112.6 218,119.9 222,131.0 226,144.6 230,158.9 234,172.0 238,182.4 242,188.6 246,189.8 250,186.0 254,177.6 258,165.7 262,151.8 266,137.6 270,125.1 274,115.7 278,110.6" fill="none" stroke="#3a7bd5" stroke-width="2.5"/>
<polyline points="280,110.0 284,113.8 288,117.3 292,120.4 296,123.2 300,125.7 304,128.0 308,130.1 312,132.0 316,133.7 320,135.3 324,136.7 328,138.0 332,139.1 336,140.1 340,141.1" fill="none" stroke="#d0453a" stroke-width="2.5"/>
<polyline points="340,141.1 344,141.7 348,143.3 352,145.8 356,148.8 360,152.0 364,154.9 368,157.2 372,158.6 376,158.9 380,158.0 384,156.2 388,153.5 392,150.4 396,147.2 400,144.5 404,142.4 408,141.2 412,141.2 416,142.4 420,144.5 424,147.2 428,150.4 432,153.5 436,156.2 440,158.0 444,158.9 448,158.6 452,157.2 456,154.9 460,152.0 464,148.8 468,145.8 472,143.3 476,141.7 480,141.1 484,141.7 488,143.3 492,145.8 496,148.8 500,152.0 504,154.9 508,157.2 512,158.6 516,158.9 520,158.0 524,156.2 528,153.5 532,150.4 536,147.2 540,144.5 544,142.4 548,141.2 552,141.2 556,142.4 560,144.5 564,147.2 568,150.4" fill="none" stroke="#3a7bd5" stroke-width="2.5"/>
<text x="140" y="90" text-anchor="middle" fill="#3a7bd5">射向势垒的波</text>
<text x="310" y="50" text-anchor="middle" fill="#1d2a25">势垒（比粒子的能量高）</text>
<text x="310" y="232" text-anchor="middle" fill="#d0453a">在里面迅速衰减，但不为零</text>
<text x="460" y="120" text-anchor="middle" fill="#3a7bd5">穿过去的波：振幅很小</text>
<text x="460" y="190" text-anchor="middle" fill="#1d2a25">穿过的概率 ∝ 振幅的平方</text>
</svg>

如果墙不是无限高，而是一道有限高、有限厚的**势垒**，并且粒子的能量 E 低于势垒高度 V，经典物理说：粒子一定被弹回来，就像推不上山顶的小球。

但薛定谔方程说：在势垒里 E < V，波函数不振荡而是指数衰减，可它并不立刻变为零。如果势垒足够薄，波函数在另一侧还剩下一点点，于是粒子有一定的**概率出现在势垒另一侧**，好像从山里打了一条隧道穿过去。这就是**量子隧穿**。

穿透概率对势垒的厚度和高度极其敏感，大致随厚度**指数**减小：厚度增加一点，概率就降低很多倍。它的应用和表现：

- **扫描隧道显微镜**：让极细的针尖在样品表面上方不到 1 nm 处扫描，电子从针尖隧穿到样品形成电流。间隙每变化约 0.1 nm，电流就变化约 10 倍，因此能“摸”出一个个原子的起伏。
- **闪存**（U 盘、手机存储、固态硬盘）：写入和擦除数据时，让电子隧穿过一层极薄的绝缘层，进入或离开一个被隔离的导体，电荷存在那里，断电也不丢失。
- **太阳发光**：太阳中心约 1500 万 K，按经典物理，质子的能量远不足以克服彼此的电排斥而聚变；靠隧穿，聚变才得以发生。
- 某些原子核的 α 衰变，也是 α 粒子隧穿出原子核的结果。

## 常见误解

- **“粒子借来能量翻过了势垒。”**不是。隧穿是波的性质，粒子在势垒两侧的能量相同。
- **“量子化是因为能量被切成了小块。”**更准确地说，是被束缚的波只能以特定的驻波形式存在。

### 自测

1. 无限深势阱的宽度加倍，基态能量变为原来的几分之几？
2. 为什么势阱中粒子的最低能量不是 0？
3. 势垒变厚时，隧穿概率怎样变化？

答案：1. 1/4，因为 E 与 L^2 成反比。2. n = 0 意味着 ψ 处处为零，没有粒子；最低是 n = 1，能量 E1 > 0（也可用不确定性原理解释）。3. 急剧减小，大致按指数规律减小。
""",
        "原子核": """## 原子中心的那颗“绿豆”

卢瑟福的实验告诉我们，原子的质量几乎全集中在中心极小的原子核里。核里有什么？是什么把它们捆在一起？为什么有的原子核会自己“碎掉”，放出射线？太阳和核电站的能量又从哪里来？这一课走进原子核。

## 质子、中子和强相互作用

原子核由**质子**（带一个正电荷）和**中子**（不带电）组成，二者统称**核子**，质量差不多，都约是电子的 1840 倍。

- **质子数 Z** 决定是什么元素：Z = 6 是碳，Z = 92 是铀。
- **质量数 A** = 质子数 + 中子数。写作“碳-12”“碳-14”。
- 质子数相同、中子数不同的原子互为**同位素**，化学性质相同，核的性质可能大不相同：碳-12 稳定，碳-14 有放射性。

问题来了：核里的质子都带正电，挤在约 10^-15 m 的范围内，相互排斥力大得惊人。两个质子相距 1 × 10^-15 m 时，库仑斥力约 230 N，作用在一个质量只有 1.7 × 10^-27 kg 的粒子上！一定有更强的力把它们拉住，这就是**强相互作用**（核力）：

- 它比电磁力强得多，在核子之间是吸引力；
- 作用距离极短，只有约 10^-15 m，超过几个这样的距离就几乎消失，所以我们在日常生活中感觉不到它；
- 质子与质子、中子与中子、质子与中子之间都有，与电荷无关。

中子提供核力的“胶水”却不添排斥，所以重的原子核需要更多的中子才能稳定。铅-208 有 82 个质子，却有 126 个中子。

## 三种放射性衰变和半衰期

有些原子核不稳定，会自发地放出射线变成别的原子核，这叫**放射性衰变**。

- **α 衰变**：放出一个氦-4 原子核（2 个质子 + 2 个中子）。新核的 Z 减 2，A 减 4。例如铀-238 → 钍-234 + α。
- **β 衰变**：核内一个中子变成质子，同时放出一个电子（β 粒子）和一个几乎不与物质作用的反中微子。Z 加 1，A 不变。例如碳-14 → 氮-14 + 电子 + 反中微子。
- **γ 衰变**：处在高能状态的原子核放出一个能量很高的光子（γ 射线），Z 和 A 都不变，常常伴随前两种衰变发生。

衰变前后，电荷数和质量数都守恒。

<svg viewBox="0 0 600 220" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d0453a"/></marker>
<marker id="b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#3a7bd5"/></marker>
<marker id="g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#2f8f5b"/></marker></defs>
<circle cx="50" cy="110" r="22" fill="#d08a1d" fill-opacity="0.5" stroke="#1d2a25"/>
<text x="50" y="150" text-anchor="middle" fill="#1d2a25">放射源</text>
<line x1="75" y1="65" x2="196" y2="65" stroke="#d0453a" stroke-width="3" marker-end="url(#r)"/>
<line x1="75" y1="110" x2="326" y2="110" stroke="#3a7bd5" stroke-width="3" marker-end="url(#b)"/>
<line x1="75" y1="155" x2="456" y2="155" stroke="#2f8f5b" stroke-width="3"/>
<line x1="470" y1="155" x2="570" y2="155" stroke="#2f8f5b" stroke-width="1.5" stroke-dasharray="5,4" marker-end="url(#g)"/>
<text x="90" y="56" fill="#d0453a">α</text><text x="90" y="101" fill="#3a7bd5">β</text><text x="90" y="146" fill="#2f8f5b">γ</text>
<rect x="198" y="40" width="4" height="140" fill="#1d2a25" fill-opacity="0.5"/>
<rect x="328" y="40" width="12" height="140" fill="#1d2a25" fill-opacity="0.35"/>
<rect x="456" y="40" width="14" height="140" fill="#1d2a25" fill-opacity="0.8"/>
<text x="200" y="30" text-anchor="middle" fill="#1d2a25">一张纸</text>
<text x="334" y="30" text-anchor="middle" fill="#1d2a25">几毫米铝板</text>
<text x="463" y="30" text-anchor="middle" fill="#1d2a25">厚铅板、混凝土</text>
<text x="520" y="145" text-anchor="middle" fill="#2f8f5b">大大减弱</text>
<text x="300" y="210" text-anchor="middle" fill="#1d2a25">穿透本领：α 最弱，β 居中，γ 最强</text>
</svg>

单个原子核什么时候衰变，完全无法预言，就像上两课讲的量子概率。但对大量原子核，衰变掉一半所需的时间是确定的，叫**半衰期**。经过 t 时间，剩下的比例：

`N / N0 = (1/2)^(t / T½)`

T½ 是半衰期。不同核素差别极大：氡-222 约 3.8 天，碘-131 约 8 天，碳-14 约 5730 年，铀-238 约 45 亿年。半衰期不受温度、压强、化学状态影响。

**例：碳-14 测年。**活着的生物不断吸收碳，体内碳-14 的比例与大气相同；死后不再补充，碳-14 按半衰期减少。某块骨头的碳-14 只剩活体的 25%，即 (1/2)^2，过了 2 个半衰期，约 `2 × 5730 = 11460` 年。

## 结合能曲线

精确称量发现：原子核的质量总比组成它的质子和中子分开时的总质量**小**。例如氘核（1 个质子 + 1 个中子）比二者之和少了 0.002388 u（u 是原子质量单位），按 `E = m*c^2`，相当于 2.22 MeV 的能量。这份能量就是把核子结合在一起时放出的**结合能**，要把它们拆开，必须给回这么多能量。

<svg viewBox="0 0 600 320" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker>
<marker id="r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d0453a"/></marker>
<marker id="b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#3a7bd5"/></marker></defs>
<line x1="60" y1="275" x2="570" y2="275" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#k)"/>
<line x1="60" y1="275" x2="60" y2="30" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#k)"/>
<g stroke="#1d2a25" stroke-dasharray="2,4"><line x1="60" y1="99" x2="540" y2="99"/><line x1="60" y1="187" x2="540" y2="187"/></g>
<text x="54" y="104" text-anchor="end" fill="#1d2a25">8</text>
<text x="54" y="192" text-anchor="end" fill="#1d2a25">4</text>
<text x="54" y="280" text-anchor="end" fill="#1d2a25">0</text>
<polyline points="64,250.6 66,217.8 68,119.5 72,157.7 74,151.6 78,132.9 84,106.0 92,99.4 100,98.3 116,89.1 140,86.9 172,81.6 184,81.6 228,83.2 300,88.0 336,90.4 476,101.9 536,108.5" fill="none" stroke="#2f8f5b" stroke-width="2.5"/>
<circle cx="64" cy="250.6" r="3" fill="#1d2a25"/><circle cx="68" cy="119.5" r="3" fill="#1d2a25"/><circle cx="72" cy="157.7" r="3" fill="#1d2a25"/><circle cx="74" cy="151.6" r="3" fill="#1d2a25"/><circle cx="78" cy="132.9" r="3" fill="#1d2a25"/><circle cx="84" cy="106.0" r="3" fill="#1d2a25"/><circle cx="92" cy="99.4" r="3" fill="#1d2a25"/><circle cx="100" cy="98.3" r="3" fill="#1d2a25"/><circle cx="116" cy="89.1" r="3" fill="#1d2a25"/><circle cx="140" cy="86.9" r="3" fill="#1d2a25"/><circle cx="172" cy="81.6" r="3" fill="#1d2a25"/><circle cx="184" cy="81.6" r="3" fill="#1d2a25"/><circle cx="228" cy="83.2" r="3" fill="#1d2a25"/><circle cx="300" cy="88.0" r="3" fill="#1d2a25"/><circle cx="336" cy="90.4" r="3" fill="#1d2a25"/><circle cx="476" cy="101.9" r="3" fill="#1d2a25"/><circle cx="530" cy="108.0" r="3" fill="#1d2a25"/><circle cx="536" cy="108.5" r="3" fill="#1d2a25"/>
<text x="70" y="30" fill="#1d2a25">每个核子的结合能 /MeV</text>
<text x="565" y="297" text-anchor="end" fill="#1d2a25">质量数 A</text>
<text x="260" y="297" text-anchor="middle" fill="#1d2a25">100</text>
<text x="460" y="297" text-anchor="middle" fill="#1d2a25">200</text>
<line x1="71" y1="123" x2="118" y2="172" stroke="#1d2a25"/>
<text x="122" y="176" fill="#1d2a25">氦-4：特别稳定的尖峰</text>
<text x="192" y="70" text-anchor="middle" fill="#1d2a25">铁-56 附近最高（最稳定）</text>
<text x="530" y="96" text-anchor="middle" fill="#1d2a25">铀-235</text>
<line x1="110" y1="255" x2="190" y2="200" stroke="#d0453a" stroke-width="3" marker-end="url(#r)"/>
<text x="200" y="240" fill="#d0453a">聚变：轻核合成，放能</text>
<line x1="520" y1="170" x2="380" y2="140" stroke="#3a7bd5" stroke-width="3" marker-end="url(#b)"/>
<text x="560" y="200" text-anchor="end" fill="#3a7bd5">裂变：重核分裂，放能</text>
</svg>

把结合能除以核子数，得到“每个核子的结合能”，它越大，原子核越稳定。这条曲线是核能的钥匙：

- 曲线在**铁-56 附近最高**（约 8.8 MeV），铁、镍的原子核最稳定；
- 很轻的核（氢、氦）在左边低处，**合成**更重的核，向峰顶靠近，会放出能量：**聚变**；
- 很重的核（铀）在右边稍低处，**分裂**成两个中等的核，也向峰顶靠近，同样放出能量：**裂变**。

## 裂变与聚变

**裂变**：铀-235 吸收一个中子后分裂成两个中等质量的核，同时放出 2 到 3 个中子和约 200 MeV 的能量。新放出的中子又能引起别的铀核裂变，形成**链式反应**。核电站用控制棒吸收多余的中子，让反应稳定进行；原子弹则让它在瞬间失控。1 kg 铀-235 完全裂变放出约 8 × 10^13 J，相当于燃烧约 2800 吨煤。

**聚变**：氢的同位素氘和氚聚合成氦，放出 17.6 MeV。太阳的能量就来自氢聚变成氦。要让带正电的核靠得足够近，需要上亿摄氏度的高温，所以受控聚变极难实现。中国的 EAST、国际合作的 ITER 等装置正在攻关，它的燃料来自海水，几乎取之不尽，放射性废物也少得多。

## 辐射防护的基本常识

- 辐射对人体的影响用**剂量**衡量，单位希沃特（Sv），常用毫希沃特（mSv）。每个人每年从天然环境（岩石、空气中的氡、宇宙射线、食物）受到约 2 到 3 mSv。拍一次胸部 X 光约 0.02 到 0.1 mSv，做一次 CT 约几 mSv。职业人员的限值是平均每年 20 mSv。短时间受到 1 Sv 以上才会出现急性放射病。
- 防护三原则：**时间**（尽量缩短接触时间）、**距离**（离点状放射源越远越好，剂量随距离平方减小）、**屏蔽**（按射线种类选择材料，见上图）。
- α 射线在体外几乎无害，一张纸、皮肤表层就能挡住；但如果吸入或吃进体内，危害很大。所以要防止放射性物质进入体内，例如地下室注意通风排氡。
- 看到三叶形的电离辐射警示标志，或来历不明的金属物件，不要捡拾，及时报告。
- 用 γ 射线辐照灭菌的食品不会因此带有放射性，就像被光照过的东西不会自己发光一样。

### 自测

1. 铀-238 发生 α 衰变后，新核的质子数和质量数各是多少？
2. 一种放射性元素经过 3 个半衰期，还剩原来的几分之几？
3. 为什么轻核聚变和重核裂变都能放出能量？

答案：1. 质子数 92 - 2 = 90（钍），质量数 238 - 4 = 234。2. (1/2)^3 = 1/8。3. 两者都使原子核向铁附近靠近，每个核子的结合能变大，多出的结合能被释放出来。
""",
        "广义相对论": """## 电梯里的思想实验

坐电梯时，电梯启动上升的一瞬间你觉得身体变重，下降时觉得变轻。如果电梯的钢缆断了，电梯和你一起自由下落，你会飘起来，就像空间站里的宇航员。1907 年，爱因斯坦想到：一个自由下落的人，感觉不到自己的重量。他后来说这是他“一生中最快乐的想法”。由此出发，他用了八年时间建立了**广义相对论**，一种全新的引力理论。

## 等效原理

<svg viewBox="0 0 600 290" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d0453a"/></marker>
<marker id="k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="60" y="40" width="170" height="170" fill="none" stroke="#1d2a25" stroke-width="2.5"/>
<rect x="20" y="212" width="250" height="20" fill="#2f8f5b" fill-opacity="0.35"/>
<text x="145" y="252" text-anchor="middle" fill="#1d2a25">静止在地面上</text>
<circle cx="110" cy="115" r="9" fill="#d08a1d"/>
<line x1="110" y1="130" x2="110" y2="185" stroke="#d0453a" stroke-width="2.5" marker-end="url(#r)"/>
<text x="120" y="165" fill="#d0453a">球以 g 落下</text>
<path d="M62,70 Q145,78 228,94" fill="none" stroke="#d08a1d" stroke-width="2" stroke-dasharray="5,4"/>
<text x="145" y="62" text-anchor="middle" fill="#d08a1d">光线（向下弯）</text>
<rect x="360" y="40" width="170" height="170" fill="none" stroke="#1d2a25" stroke-width="2.5"/>
<polygon points="410,212 445,212 427,258" fill="#d08a1d" fill-opacity="0.6"/>
<polygon points="450,212 485,212 467,258" fill="#d08a1d" fill-opacity="0.6"/>
<line x1="560" y1="180" x2="560" y2="70" stroke="#1d2a25" stroke-width="3" marker-end="url(#k)"/>
<text x="566" y="200" fill="#1d2a25">a = g</text>
<circle cx="410" cy="115" r="9" fill="#d08a1d"/>
<line x1="410" y1="130" x2="410" y2="185" stroke="#d0453a" stroke-width="2.5" marker-end="url(#r)"/>
<text x="420" y="165" fill="#d0453a">球也以 g“落下”</text>
<path d="M362,70 Q445,78 528,94" fill="none" stroke="#d08a1d" stroke-width="2" stroke-dasharray="5,4"/>
<text x="445" y="62" text-anchor="middle" fill="#d08a1d">光线（向下弯）</text>
<text x="445" y="280" text-anchor="middle" fill="#1d2a25">太空中加速上升的火箭</text>
<text x="300" y="24" text-anchor="middle" fill="#1d2a25">关在箱子里，做任何实验都分不出这两种情况</text>
</svg>

想象你关在一个没有窗的箱子里。左边：箱子静止在地面上，松手的球以 g 落向地板。右边：箱子在远离一切星球的太空中，被火箭以加速度 g 向上推，松开的球保持原来的速度，地板加速追上它，在你看来球同样以 g“落下”。你站在地板上的感觉也一模一样。

> **等效原理**：在一个小范围内，引力的效果与加速运动的效果无法区分。

它的根基是一个早已知道却从未被解释的事实：所有物体在引力场中下落的加速度都相同（伽利略），即决定引力大小的“引力质量”和决定惯性大小的“惯性质量”完全相等。现代实验已在 10^-15 的精度上验证了这一点。反过来，自由下落的箱子里引力的效果完全消失，这就是“失重”。

再看光：光从左往右水平穿过加速上升的箱子，光走过去的这段时间里地板向上加速，所以在箱内的人看来，光线向下弯了。根据等效原理，**引力也会使光线弯曲**。

## 引力就是时空的弯曲

既然所有物体在引力中都一样地下落，与它们是什么无关，爱因斯坦认为：引力不是一种普通的力，而是**时空本身的弯曲**。

- **物质和能量告诉时空如何弯曲；弯曲的时空告诉物质如何运动。**
- 不受其他力的物体沿着弯曲时空中“最直”的路线运动。地球绕太阳转，并不是被一根看不见的绳子拉着，而是在太阳造成的弯曲时空中走它能走的最直的路。

一个类比：两个人从赤道上相距 100 km 的两点同时出发，都笔直地向正北走，从不转弯，他们却越走越近，最后在北极相遇。没有任何力把他们拉到一起，是地球表面本身是弯的。常见的“重物压弯橡皮膜”的图只是帮助想象，它本身还用到了地球引力，不能当真。

## 三个经典检验和引力使时间变慢

**光线弯曲**：星光经过太阳边缘会偏折约 1.75 角秒（1 角秒是 1/3600 度），正好是牛顿理论算出的两倍。1919 年日全食时，爱丁顿观测到太阳附近的恒星位置偏离了预言的那么多，爱因斯坦从此举世闻名。今天，天文学家常看到远处星系的光被前方星系团弯曲，形成多重像和光弧，叫**引力透镜**。

<svg viewBox="0 0 600 210" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<circle cx="300" cy="160" r="45" fill="#d08a1d" fill-opacity="0.7"/>
<text x="300" y="166" text-anchor="middle" fill="#1d2a25">太阳</text>
<polyline points="40,128 300,108 560,160" fill="none" stroke="#d0453a" stroke-width="2.5"/>
<line x1="300" y1="108" x2="40" y2="56" stroke="#1d2a25" stroke-dasharray="5,4"/>
<circle cx="40" cy="128" r="6" fill="#d0453a"/>
<circle cx="40" cy="56" r="6" fill="none" stroke="#1d2a25" stroke-width="2"/>
<circle cx="560" cy="160" r="8" fill="#3a7bd5"/>
<text x="52" y="146" fill="#d0453a">恒星的真实位置</text>
<text x="52" y="46" fill="#1d2a25">看起来的位置</text>
<text x="560" y="190" text-anchor="middle" fill="#3a7bd5">地球</text>
<text x="300" y="20" text-anchor="middle" fill="#1d2a25">光经过太阳附近被弯曲（角度被极度夸大，实际只有 1.75 角秒）</text>
</svg>

**水星近日点进动**：水星的椭圆轨道本身也在慢慢转动。扣除其他行星的影响后，每百年还多出 43 角秒，牛顿理论解释不了。1915 年，爱因斯坦用广义相对论算出的正好是 43 角秒。

**引力使时间变慢**：离大质量物体越近（引力越强），时钟走得越慢。地面附近，高度每增加 1 m，时钟每秒约快 `g*h/c^2 = 9.8 × 1 ÷ (3 × 10^8)^2 ≈ 1.1 × 10^-16` 秒。住在 1000 m 高山上的人，一年比海边的人多过约 3.4 微秒。今天的光学原子钟已经能测出高度只差几十厘米的两只钟的快慢差别。

**卫星定位为什么要做相对论修正**：北斗、GPS 卫星靠精确的原子钟广播时间，接收机用“光速 × 信号传播时间”算出距离。卫星在高空，引力弱，时钟每天快约 45 微秒；同时它高速运动，按狭义相对论每天慢约 7 微秒；净效应是每天快约 38 微秒。光在 38 微秒内走约 11 km，不修正的话，定位误差每天会累积到十几千米，导航系统一天就失效了。下面的例题会把这笔账算清楚。

## 黑洞和引力波

**黑洞**：如果一个天体的质量压缩到足够小的区域里，时空弯曲得极其厉害，连光也逃不出来，就形成黑洞。它的边界叫**事件视界**，半径 `R = 2*G*M/c^2`。太阳若被压缩成黑洞，半径只有约 3 km；地球则只有约 9 mm。大质量恒星死亡时会坍缩成黑洞，星系中心还有质量为太阳几百万到几十亿倍的超大质量黑洞。2019 年，事件视界望远镜公布了人类拍到的第一张黑洞照片（M87 星系中心）。

**引力波**：大质量天体剧烈加速运动时，会让时空本身产生涟漪，以光速向外传播。2015 年，美国的 LIGO 首次直接探测到引力波，来自 13 亿光年外两个黑洞的并合。信号到达地球时，让 4 km 长的探测臂长度改变不到质子直径的千分之一。2017 年，又探测到两颗中子星并合，同时被望远镜看到了它的光，开启了“多信使天文学”。

### 自测

1. 在自由下落的电梯里，你会有什么感觉？为什么？
2. 山顶的钟和山脚的钟，哪个走得快？
3. 如果把太阳压缩成黑洞，事件视界的半径大约多大？

答案：1. 失重。你和电梯以相同的加速度下落，引力的效果在局部被完全抵消（等效原理）。2. 山顶的钟走得快，那里引力较弱。3. 约 3 km（R = 2*G*M/c^2）。
""",
        "粒子物理标准模型": """## 世界由什么构成

把一块石头不断往小里分：石头由分子组成，分子由原子组成，原子由原子核和电子组成，原子核由质子和中子组成。再往下呢？20 世纪后半叶，物理学家用越来越大的加速器把粒子撞碎来看，最终总结出一套描述物质最小组成单元和它们之间相互作用的理论，叫**粒子物理标准模型**。它是迄今为止被检验得最精确的科学理论之一。

## 物质粒子：夸克和轻子

<svg viewBox="0 0 600 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<text x="112" y="28" text-anchor="middle" fill="#1d2a25">第一代</text><text x="204" y="28" text-anchor="middle" fill="#1d2a25">第二代</text><text x="296" y="28" text-anchor="middle" fill="#1d2a25">第三代</text>
<text x="402" y="28" text-anchor="middle" fill="#d0453a">传递力</text>
<text x="20" y="108" fill="#2f8f5b" transform="rotate(-90 20 108)" text-anchor="middle">夸克</text>
<text x="20" y="240" fill="#3a7bd5" transform="rotate(-90 20 240)" text-anchor="middle">轻子</text>
<line x1="34" y1="42" x2="34" y2="164" stroke="#2f8f5b" stroke-width="2"/><line x1="34" y1="172" x2="34" y2="296" stroke="#3a7bd5" stroke-width="2"/>
<rect x="70" y="40" width="84" height="60" rx="8" fill="#2f8f5b" fill-opacity="0.15" stroke="#2f8f5b" stroke-width="1.5"/><text x="112" y="67" text-anchor="middle" font-size="20" fill="#2f8f5b">u</text><text x="112" y="90" text-anchor="middle" font-size="13" fill="#1d2a25">上 +2/3</text><rect x="162" y="40" width="84" height="60" rx="8" fill="#2f8f5b" fill-opacity="0.15" stroke="#2f8f5b" stroke-width="1.5"/><text x="204" y="67" text-anchor="middle" font-size="20" fill="#2f8f5b">c</text><text x="204" y="90" text-anchor="middle" font-size="13" fill="#1d2a25">粲 +2/3</text><rect x="254" y="40" width="84" height="60" rx="8" fill="#2f8f5b" fill-opacity="0.15" stroke="#2f8f5b" stroke-width="1.5"/><text x="296" y="67" text-anchor="middle" font-size="20" fill="#2f8f5b">t</text><text x="296" y="90" text-anchor="middle" font-size="13" fill="#1d2a25">顶 +2/3</text><rect x="70" y="106" width="84" height="60" rx="8" fill="#2f8f5b" fill-opacity="0.15" stroke="#2f8f5b" stroke-width="1.5"/><text x="112" y="133" text-anchor="middle" font-size="20" fill="#2f8f5b">d</text><text x="112" y="156" text-anchor="middle" font-size="13" fill="#1d2a25">下 -1/3</text><rect x="162" y="106" width="84" height="60" rx="8" fill="#2f8f5b" fill-opacity="0.15" stroke="#2f8f5b" stroke-width="1.5"/><text x="204" y="133" text-anchor="middle" font-size="20" fill="#2f8f5b">s</text><text x="204" y="156" text-anchor="middle" font-size="13" fill="#1d2a25">奇 -1/3</text><rect x="254" y="106" width="84" height="60" rx="8" fill="#2f8f5b" fill-opacity="0.15" stroke="#2f8f5b" stroke-width="1.5"/><text x="296" y="133" text-anchor="middle" font-size="20" fill="#2f8f5b">b</text><text x="296" y="156" text-anchor="middle" font-size="13" fill="#1d2a25">底 -1/3</text><rect x="70" y="172" width="84" height="60" rx="8" fill="#3a7bd5" fill-opacity="0.15" stroke="#3a7bd5" stroke-width="1.5"/><text x="112" y="199" text-anchor="middle" font-size="20" fill="#3a7bd5">e</text><text x="112" y="222" text-anchor="middle" font-size="13" fill="#1d2a25">电子 -1</text><rect x="162" y="172" width="84" height="60" rx="8" fill="#3a7bd5" fill-opacity="0.15" stroke="#3a7bd5" stroke-width="1.5"/><text x="204" y="199" text-anchor="middle" font-size="20" fill="#3a7bd5">μ</text><text x="204" y="222" text-anchor="middle" font-size="13" fill="#1d2a25">μ 子 -1</text><rect x="254" y="172" width="84" height="60" rx="8" fill="#3a7bd5" fill-opacity="0.15" stroke="#3a7bd5" stroke-width="1.5"/><text x="296" y="199" text-anchor="middle" font-size="20" fill="#3a7bd5">τ</text><text x="296" y="222" text-anchor="middle" font-size="13" fill="#1d2a25">τ 子 -1</text><rect x="70" y="238" width="84" height="60" rx="8" fill="#3a7bd5" fill-opacity="0.15" stroke="#3a7bd5" stroke-width="1.5"/><text x="112" y="265" text-anchor="middle" font-size="20" fill="#3a7bd5">νe</text><text x="112" y="288" text-anchor="middle" font-size="13" fill="#1d2a25">电子中微子 0</text><rect x="162" y="238" width="84" height="60" rx="8" fill="#3a7bd5" fill-opacity="0.15" stroke="#3a7bd5" stroke-width="1.5"/><text x="204" y="265" text-anchor="middle" font-size="20" fill="#3a7bd5">νμ</text><text x="204" y="288" text-anchor="middle" font-size="13" fill="#1d2a25">μ 中微子 0</text><rect x="254" y="238" width="84" height="60" rx="8" fill="#3a7bd5" fill-opacity="0.15" stroke="#3a7bd5" stroke-width="1.5"/><text x="296" y="265" text-anchor="middle" font-size="20" fill="#3a7bd5">ντ</text><text x="296" y="288" text-anchor="middle" font-size="13" fill="#1d2a25">τ 中微子 0</text><rect x="360" y="40" width="84" height="60" rx="8" fill="#d0453a" fill-opacity="0.15" stroke="#d0453a" stroke-width="1.5"/><text x="402" y="67" text-anchor="middle" font-size="20" fill="#d0453a">g</text><text x="402" y="90" text-anchor="middle" font-size="13" fill="#1d2a25">胶子 0</text><rect x="360" y="106" width="84" height="60" rx="8" fill="#d0453a" fill-opacity="0.15" stroke="#d0453a" stroke-width="1.5"/><text x="402" y="133" text-anchor="middle" font-size="20" fill="#d0453a">γ</text><text x="402" y="156" text-anchor="middle" font-size="13" fill="#1d2a25">光子 0</text><rect x="360" y="172" width="84" height="60" rx="8" fill="#d0453a" fill-opacity="0.15" stroke="#d0453a" stroke-width="1.5"/><text x="402" y="199" text-anchor="middle" font-size="20" fill="#d0453a">Z</text><text x="402" y="222" text-anchor="middle" font-size="13" fill="#1d2a25">Z 玻色子 0</text><rect x="360" y="238" width="84" height="60" rx="8" fill="#d0453a" fill-opacity="0.15" stroke="#d0453a" stroke-width="1.5"/><text x="402" y="265" text-anchor="middle" font-size="20" fill="#d0453a">W</text><text x="402" y="288" text-anchor="middle" font-size="13" fill="#1d2a25">W 玻色子 ±1</text><rect x="466" y="40" width="84" height="126" rx="8" fill="#d08a1d" fill-opacity="0.18" stroke="#d08a1d" stroke-width="1.5"/><text x="508" y="100" text-anchor="middle" font-size="22" fill="#d08a1d">H</text><text x="508" y="126" text-anchor="middle" font-size="13" fill="#1d2a25">希格斯粒子</text>
<text x="300" y="322" text-anchor="middle" fill="#1d2a25">格子下方的数是电荷（以元电荷 e 为单位）；每种费米子还有对应的反粒子</text>
<text x="538" y="196" text-anchor="middle" fill="#d08a1d">给其他粒子</text>
<text x="538" y="214" text-anchor="middle" fill="#d08a1d">质量</text>
</svg>

构成物质的基本粒子分两大类，各有 6 种，按质量从小到大分成三“代”：

**夸克**：上（u）、下（d）、粲（c）、奇（s）、顶（t）、底（b）。

- 夸克带分数电荷：u、c、t 带 +2/3，d、s、b 带 -1/3（以元电荷 e 为单位）。
- 质子由 uud 组成，中子由 udd 组成（下面的例题会验证它们的电荷）。
- 夸克从来不单独出现，总是三个一组（如质子、中子）或一正一反两个一组（如 π 介子），这叫**夸克禁闭**。把两个夸克拉开，拉开所花的能量会变成一对新的夸克和反夸克，结果还是成组的粒子。

**轻子**：电子（e）、μ 子、τ 子，各带 -1 电荷；以及三种对应的**中微子**（ν），不带电，质量极小，几乎不与任何物质发生作用，每秒有数以万亿计的太阳中微子穿过你的身体而毫无察觉。

我们周围的一切物质，只用到第一代：u、d 夸克组成质子和中子，再加上电子。第二、三代粒子更重、不稳定，在宇宙射线和加速器中产生后很快衰变成第一代粒子。为什么偏偏有三代，至今没有人知道。每种粒子还有电荷相反的**反粒子**，比如电子的反粒子是正电子。

## 四种基本相互作用

自然界所有的力，归根结底只有四种：

| 相互作用 | 作用于 | 传递的粒子 | 相对强度（约） | 作用距离 |
|---|---|---|---|---|
| 强相互作用 | 夸克、胶子 | 胶子 g | 1 | 约 10^-15 m |
| 电磁相互作用 | 带电粒子 | 光子 γ | 1/137 | 无限远 |
| 弱相互作用 | 夸克和轻子 | W、Z 玻色子 | 10^-6 | 约 10^-18 m |
| 引力 | 一切有能量的东西 | （引力子，尚未发现） | 10^-38 | 无限远 |

- **强相互作用**把夸克束缚成质子和中子，它的“剩余”效果就是上一课把质子和中子捆在原子核里的核力。
- **电磁相互作用**决定了原子的结构、化学反应和几乎所有日常现象：摩擦力、支持力、弹力，本质都是原子间的电磁力。
- **弱相互作用**能让一种粒子变成另一种，比如 β 衰变中 d 夸克变成 u 夸克，中子变成质子。太阳中氢聚变的第一步也要靠它，所以它很“慢”，太阳才能稳定燃烧上百亿年。
- **引力**最弱，但它只有吸引、作用无限远，又作用于一切，所以在宇宙尺度上称王。

在标准模型里，力是通过**交换粒子**来传递的。可以想象两个溜冰的人互相抛一个重球，抛的人和接的人都会被推开。电荷之间交换光子，夸克之间交换胶子。物理学家还发现，在极高的能量下，电磁相互作用和弱相互作用是同一种“电弱相互作用”的两个侧面。

## 希格斯粒子

标准模型最初有一个大麻烦：按它的数学结构，所有粒子都应该没有质量，这显然不对。1964 年，希格斯等人提出：宇宙中处处充满一种场（希格斯场），粒子在其中运动时与它相互作用，就像在糖浆中行走受到阻碍，表现出质量。与希格斯场作用越强的粒子质量越大：顶夸克作用最强，质量约是质子的 185 倍；光子和胶子完全不与它作用，没有质量。

场的振动就是粒子。如果希格斯场存在，就应该有一种对应的粒子。2012 年，欧洲核子研究中心的大型强子对撞机（LHC）发现了它，质量约 125 GeV，约是质子的 133 倍。希格斯因此获得 2013 年诺贝尔物理学奖。

但要注意：希格斯机制给了夸克和电子质量，可质子的质量中，三个夸克本身的质量只占约 1%，其余 99% 来自夸克的动能和把它们束缚在一起的强相互作用能量（`E = m*c^2`）。你的体重绝大部分来自这里。

## 标准模型还解释不了什么

- **引力**：标准模型不包含引力。广义相对论和量子力学至今无法统一成一个“量子引力”理论。
- **暗物质**：宇宙中有比普通物质多约五倍的看不见的物质，标准模型里没有任何粒子能扮演它的角色。
- **暗能量**：推动宇宙加速膨胀的东西是什么，完全不清楚。
- **中微子的质量**：实验发现中微子会在三种之间互相转变（振荡），说明它们有质量，而最初的标准模型认为它们没有。
- **为什么物质比反物质多**：宇宙诞生时两者应该一样多，相遇就湮灭成光。如今剩下的几乎全是物质，原因不明。
- 为什么有三代粒子，各个粒子的质量为什么是那些数值，标准模型都无法预言，只能靠实验测量后填进去。

### 自测

1. 质子和中子分别由哪些夸克组成？
2. 传递电磁相互作用的是什么粒子？
3. 举出两个标准模型解释不了的问题。

答案：1. 质子 uud，中子 udd。2. 光子。3. 例如：引力、暗物质、暗能量、中微子质量、物质为什么多于反物质（任选两个）。
""",
        "凝聚态物理": """## 多了，就不一样

一个水分子没有温度，不会结冰，也谈不上“湿”；10^23 个水分子聚在一起，就有了冰、水、水蒸气，有了表面张力和沸腾。一个铁原子没有磁性可言；大量铁原子排成晶体，它们的电子自旋在一定温度以下会自发地朝同一个方向排列，铁就变成了磁铁（加热到约 770 ℃ 以上，这种排列被热运动打乱，磁性消失）。

**大量粒子聚在一起，会出现单个粒子根本没有的新性质和新现象**，这叫“演生”。研究固体、液体等大量粒子集体行为的学科叫**凝聚态物理**，它是今天物理学中研究人员最多的分支。导电、磁性、超导、液晶、半导体……都是它的研究对象，而芯片、激光、硬盘、显示屏，都是它的成果。

## 能带理论：导体、半导体、绝缘体

为什么铜导电而玻璃不导电？铜里每立方厘米有约 10^23 个可以移动的电子，玻璃里电子也一样多，区别在哪？答案来自量子力学。

前面学过，单个原子中的电子只能处在一些分立的能级上。当大量原子靠近排成晶体时，相邻原子的电子波函数相互重叠，每一个能级都分裂成许多靠得极近的能级，多到可以看成一段连续的能量范围，叫**能带**。能带之间可能有电子不能具有的能量范围，叫**带隙** Eg（也叫禁带）。

电子按泡利原理从低到高填充能级。关键看最上面的能带填得怎样：

<svg viewBox="0 0 600 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<line x1="22" y1="250" x2="22" y2="30" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#k)"/>
<text x="30" y="40" fill="#1d2a25">能量</text>
<rect x="60" y="80" width="100" height="140" fill="none" stroke="#1d2a25" stroke-width="2"/>
<rect x="60" y="150" width="100" height="70" fill="#3a7bd5" fill-opacity="0.55"/>
<text x="110" y="120" text-anchor="middle" fill="#1d2a25">空的能级</text>
<text x="110" y="190" text-anchor="middle" fill="#ffffff">已填满</text>
<text x="110" y="250" text-anchor="middle" fill="#1d2a25">导体（金属）</text>
<text x="110" y="270" text-anchor="middle" fill="#1d2a25">能带只填了一部分</text>
<rect x="250" y="60" width="100" height="60" fill="none" stroke="#1d2a25" stroke-width="2"/>
<rect x="250" y="160" width="100" height="60" fill="#3a7bd5" fill-opacity="0.55" stroke="#1d2a25" stroke-width="2"/>
<circle cx="275" cy="110" r="5" fill="#3a7bd5"/><circle cx="320" cy="112" r="5" fill="#3a7bd5"/>
<circle cx="285" cy="170" r="5" fill="#ffffff" stroke="#1d2a25"/><circle cx="330" cy="168" r="5" fill="#ffffff" stroke="#1d2a25"/>
<text x="300" y="92" text-anchor="middle" fill="#1d2a25">导带</text>
<text x="300" y="200" text-anchor="middle" fill="#ffffff">价带</text>
<line x1="365" y1="120" x2="365" y2="160" stroke="#d0453a" stroke-width="2"/>
<text x="372" y="145" fill="#d0453a">Eg ≈ 1 eV</text>
<text x="300" y="250" text-anchor="middle" fill="#1d2a25">半导体（硅 1.12 eV）</text>
<text x="300" y="270" text-anchor="middle" fill="#1d2a25">少数电子跳上导带，留下空穴</text>
<rect x="450" y="40" width="100" height="50" fill="none" stroke="#1d2a25" stroke-width="2"/>
<rect x="450" y="170" width="100" height="50" fill="#3a7bd5" fill-opacity="0.55" stroke="#1d2a25" stroke-width="2"/>
<text x="500" y="70" text-anchor="middle" fill="#1d2a25">导带（空）</text>
<text x="500" y="200" text-anchor="middle" fill="#ffffff">价带（满）</text>
<line x1="565" y1="90" x2="565" y2="170" stroke="#d0453a" stroke-width="2"/>
<text x="560" y="136" text-anchor="end" fill="#d0453a">Eg 很大</text>
<text x="500" y="250" text-anchor="middle" fill="#1d2a25">绝缘体（金刚石 5.5 eV）</text>
<text x="500" y="270" text-anchor="middle" fill="#1d2a25">电子跳不过去</text>
<text x="300" y="295" text-anchor="middle" fill="#1d2a25">蓝色：被电子占据的能级；空心圆：空穴</text>
</svg>

- **导体（金属）**：最上面的能带只填了一部分，紧挨着已占据能级的上方就有大量空能级。加一点电压，电子就能获得一点点能量跳上去，定向移动起来，所以导电性好。
- **绝缘体**：最上面被填满的能带（**价带**）上方，隔着一道很宽的带隙才是空的**导带**。满带里的电子没有空位可挪，无法定向移动；要跳过带隙又需要几个电子伏特的能量，常温下热运动的能量只有约 0.026 eV，远远不够。所以不导电。金刚石的带隙约 5.5 eV。
- **半导体**：结构和绝缘体一样，但带隙较窄，约 1 eV（硅 1.12 eV，砷化镓 1.42 eV）。常温下有少量电子靠热运动跳上导带，可以导电；价带里留下的空位叫**空穴**，相当于带正电的载流子，也能导电。温度升高，跳上去的电子更多，半导体的电阻反而**减小**，这与金属相反（金属的电阻随温度升高而增大）。

半导体真正的威力在于可以人为控制。在硅中掺入极少量的磷（每百万个硅原子中掺几个），磷比硅多一个外层电子，多出的电子很容易进入导带，成为 **n 型**半导体；掺入硼，少一个电子，产生空穴，成为 **p 型**半导体。导电能力因此可以改变成千上万倍。把 p 型和 n 型拼在一起，就得到二极管、发光二极管（LED）、太阳能电池；再巧妙地组合，就得到**晶体管**，一个能用电压控制的电流开关。

## 超导

<svg viewBox="0 0 560 240" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<line x1="60" y1="200" x2="530" y2="200" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#k)"/>
<line x1="60" y1="200" x2="60" y2="30" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#k)"/>
<path d="M60,150 C150,148 200,140 500,60" fill="none" stroke="#1d2a25" stroke-width="2" stroke-dasharray="6,4"/>
<path d="M500,52 C300,104 230,128 200,136 L200,200 L60,200" fill="none" stroke="#3a7bd5" stroke-width="3"/>
<line x1="200" y1="200" x2="200" y2="212" stroke="#1d2a25"/>
<text x="200" y="228" text-anchor="middle" fill="#3a7bd5">临界温度 Tc</text>
<text x="70" y="34" fill="#1d2a25">电阻</text>
<text x="525" y="225" text-anchor="end" fill="#1d2a25">温度</text>
<text x="90" y="64" fill="#3a7bd5">超导体（蓝线）：低于 Tc 电阻突然变为零</text>
<text x="300" y="140" fill="#1d2a25">普通金属：降温后电阻减小，</text>
<text x="300" y="160" fill="#1d2a25">但始终不为零</text>
</svg>

1911 年，昂内斯把水银冷却到 4.2 K（约 -269 ℃），发现它的电阻**突然完全消失**。这就是**超导**。超导体有两个标志：

- **零电阻**：在超导环中激发的电流，可以几年不衰减地流下去。
- **完全抗磁性**（迈斯纳效应）：超导体会把磁场排斥出去，所以磁铁能悬浮在超导体上方。

为什么会超导？1957 年的 BCS 理论解释：在极低温下，电子通过晶格的振动两两结成“库珀对”，所有电子对步调一致地集体运动，不再被晶格一个一个地散射，电阻就没了。这又是一个只在大量粒子中才出现的现象。

1986 年发现的铜氧化物“高温超导体”，临界温度可达 90 K 以上，超过液氮的 77 K，冷却成本大大降低。但目前所有超导体仍需低温（或极高压），常温常压下的超导至今没有被可靠地证实。超导已经用在医院的核磁共振成像仪、大型粒子加速器、可控核聚变装置的强磁体和超导磁悬浮列车上。

## 与芯片和新材料的关系

- **芯片**：一块手机芯片上集成了上百亿个晶体管，每个只有几十纳米大小。它们都建立在能带理论和掺杂技术之上。
- **光电器件**：LED 的发光颜色由半导体的带隙决定（光子能量约等于 Eg）；太阳能电池、手机摄像头的感光芯片，则把光子变成电流。
- **磁存储**：硬盘读头利用“巨磁阻效应”（2007 年诺贝尔奖），让微小的磁场变化引起明显的电阻变化。
- **新材料**：只有一个原子厚的石墨烯（2010 年诺贝尔奖）、表面导电而内部绝缘的拓扑绝缘体、各种新的超导体和磁性材料，都是今天的研究前沿。

下面的例题用带隙解释为什么硅片不透明而金刚石透明。

### 自测

1. 温度升高时，半导体的电阻怎样变化？金属呢？
2. 金刚石为什么是绝缘体？
3. 超导体的两个基本特征是什么？

答案：1. 半导体电阻减小（更多电子跳上导带）；金属电阻增大。2. 它的带隙约 5.5 eV，很宽，常温下电子几乎无法从价带跳到导带。3. 零电阻和完全抗磁性（排斥磁场）。
""",
        "宇宙学": """## 宇宙在变大

夜空看起来亘古不变。可 1929 年，哈勃把星系的距离和它们光谱的变化放在一起，发现了一个惊人的事实：**几乎所有星系都在远离我们，而且越远的星系退行得越快。**宇宙在膨胀。

## 膨胀的证据：红移和哈勃定律

前面学过，每种元素的原子只发出特定波长的光，光谱上是一条条固定位置的谱线。观测遥远星系时，这些熟悉的谱线整体向长波（红色）方向移动了，叫**红移**。定义红移量 `z = Δλ / λ`，λ 是谱线原来的波长，Δλ 是移动的量。速度不太大时，星系退行的速度 `v ≈ c*z`。

把退行速度和距离画在一起，得到**哈勃定律**：

`v = H0 * d`

- v：星系退行速度，km/s
- d：星系的距离，常用百万秒差距（Mpc），1 Mpc ≈ 326 万光年
- H0：哈勃常数，约 70 km/s 每 Mpc

**例：**某星系中氢的红色谱线本来在 656.3 nm，观测到 669.4 nm。`z = 13.1 ÷ 656.3 ≈ 0.020`，`v ≈ 3 × 10^5 × 0.020 ≈ 6000 km/s`，距离 `d = 6000 ÷ 70 ≈ 86 Mpc`，约 2.8 亿光年。

<svg viewBox="0 0 600 230" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<text x="20" y="30" fill="#1d2a25">现在</text>
<line x1="60" y1="60" x2="300" y2="60" stroke="#1d2a25" stroke-dasharray="2,4"/>
<g fill="#3a7bd5"><circle cx="60" cy="60" r="9"/><circle cx="140" cy="60" r="9"/><circle cx="220" cy="60" r="9"/><circle cx="300" cy="60" r="9"/></g>
<g fill="#1d2a25"><text x="60" y="88" text-anchor="middle">A</text><text x="140" y="88" text-anchor="middle">B</text><text x="220" y="88" text-anchor="middle">C</text><text x="300" y="88" text-anchor="middle">D</text></g>
<text x="330" y="66" fill="#1d2a25">A 到 B、C、D：1、2、3 个单位</text>
<text x="20" y="125" fill="#1d2a25">1 小时后，空间各处都放大到 2 倍</text>
<line x1="60" y1="155" x2="540" y2="155" stroke="#1d2a25" stroke-dasharray="2,4"/>
<g fill="#3a7bd5"><circle cx="60" cy="155" r="9"/><circle cx="220" cy="155" r="9"/><circle cx="380" cy="155" r="9"/><circle cx="540" cy="155" r="9"/></g>
<g fill="#1d2a25"><text x="60" y="183" text-anchor="middle">A</text><text x="220" y="183" text-anchor="middle">B</text><text x="380" y="183" text-anchor="middle">C</text><text x="540" y="183" text-anchor="middle">D</text></g>
<text x="300" y="212" text-anchor="middle" fill="#d0453a">从 A 看：B、C、D 每小时分别远离 1、2、3 个单位，越远退得越快</text>
</svg>

为什么越远退得越快？想象一个正在烤的葡萄干面包，整个面团均匀地胀大。站在任何一颗葡萄干上看，其他葡萄干都在离你而去，距离越远的，在同样时间里拉开的距离越多，退得越快。上图就是这个道理。

所以宇宙膨胀**不是**星系从某个中心向外飞散，而是**空间本身在均匀地伸展**。没有中心，从任何一个星系看出去，都会看到同样的哈勃定律。红移也主要不是星系“跑”出来的多普勒效应，而是光在路上走的时候，空间伸展把它的波长也拉长了。星系、太阳系内部靠引力紧紧束缚着，并不跟着膨胀。

## 大爆炸与宇宙微波背景

既然宇宙在膨胀，把时间倒回去，过去的宇宙就更小、更密、更热。追溯到约 138 亿年前，宇宙处在极高温、极高密度的状态，此后不断膨胀、冷却，这就是**大爆炸理论**。“大爆炸”不是在空间中某一点发生的爆炸，而是整个空间的膨胀从那时开始。

它有三大证据：

1. **宇宙膨胀**（哈勃定律）。
2. **宇宙微波背景辐射**：早期宇宙是一锅炽热的等离子体，光被自由电子不停地散射，宇宙不透明。大约 38 万年后，温度降到约 3000 K，电子和原子核结合成中性原子，光从此畅通无阻。那时发出的光一直飞到今天，波长被宇宙膨胀拉长了约 1100 倍，变成温度只有 2.725 K 的微波，峰值波长约 1 mm，从天空各个方向均匀地射来。1965 年，彭齐亚斯和威尔逊在调试天线时意外发现了它。它的温度在各个方向上只差约十万分之一，这些微小的起伏，就是后来星系形成的种子。
3. **轻元素的丰度**：理论算出，宇宙最初几分钟里合成的元素，按质量约 75% 是氢、25% 是氦，外加微量的锂，与观测完全吻合。

## 宇宙的年龄和组成

综合宇宙微波背景、星系分布、超新星等观测，今天测得宇宙的年龄约 **138 亿年**。宇宙中能量的组成大约是：

- **普通物质**：约 5%。恒星、行星、气体、我们自己，元素周期表上的一切。
- **暗物质**：约 27%。
- **暗能量**：约 68%。

我们熟悉的一切只占宇宙的二十分之一。

## 暗物质：看不见，但有引力

<svg viewBox="0 0 560 250" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<line x1="60" y1="210" x2="530" y2="210" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#k)"/>
<line x1="60" y1="210" x2="60" y2="30" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#k)"/>
<path d="M60,210 C80,110 110,80 150,78 C220,76 400,80 510,79" fill="none" stroke="#3a7bd5" stroke-width="3"/>
<path d="M150,78 C200,95 300,130 510,160" fill="none" stroke="#d0453a" stroke-width="2.5" stroke-dasharray="7,5"/>
<text x="70" y="34" fill="#1d2a25">恒星绕星系中心的速度</text>
<text x="525" y="232" text-anchor="end" fill="#1d2a25">离星系中心的距离</text>
<text x="300" y="66" fill="#3a7bd5">实际观测：外围恒星照样转得很快</text>
<text x="290" y="170" fill="#d0453a">只算看得见的物质的预期：</text>
<text x="290" y="190" fill="#d0453a">越往外越慢</text>
</svg>

20 世纪 70 年代，鲁宾测量了许多旋涡星系中恒星绕中心转动的速度。在万有引力那一课中我们算过，绕中心转动的速度 `v = sqrt(G*M/r)`：如果星系的质量主要集中在明亮的中心，外围的恒星应该越远转得越慢。实际却发现，直到星系最边缘，恒星转得几乎一样快（上图）。外围一定还有大量看不见的质量在提供引力。

其他证据也指向同一结论：星系团里的星系运动太快，可见物质的引力拉不住它们；星系团造成的引力透镜（广义相对论那一课）显示的质量远多于可见物质；宇宙微波背景的起伏图样也需要暗物质才能解释。

**暗物质**不发光、不吸收光，也不和普通物质发生电磁作用，只通过引力显露自己。它不是暗的气体、尘埃或黑洞，这些已经被观测排除了大部分。多数科学家认为它是标准模型之外的某种新粒子，世界各地（包括中国四川锦屏山下的地下实验室）都在寻找它，至今尚未直接探测到。

## 暗能量：让膨胀加速

按引力的直觉，宇宙膨胀应该被物质的相互吸引逐渐拖慢。1998 年，两个研究小组观测遥远的 Ia 型超新星（亮度几乎一样，可以当作“标准烛光”来测距离），发现它们比预期的暗，也就是更远：宇宙的膨胀**在加速**（2011 年诺贝尔奖）。

推动加速膨胀的东西叫**暗能量**。它均匀地充满空间，具有一种“反引力”的效果。最简单的解释是真空本身具有能量（爱因斯坦方程中的宇宙学常数），但它到底是什么，是当代物理学最大的谜之一。

### 自测

1. 哈勃定律说明了什么？
2. 宇宙微波背景辐射是宇宙大约多大年龄时发出的光？
3. 我们熟悉的普通物质，约占宇宙组成的百分之几？

答案：1. 星系退行速度与距离成正比，越远退得越快，说明空间本身在均匀膨胀。2. 约 38 万年。3. 约 5%。
""",
        "量子信息": """## 把量子力学变成技术

前面几课里，量子力学的那些“怪”性质，叠加、测量会改变状态、概率，看起来只是微观世界的哲学难题。过去三十年，物理学家发现它们可以被**利用**：用来计算某些经典计算机算不动的问题，用来做原理上无法被破解的保密通信。这个新领域叫**量子信息**。

## 量子比特与叠加

普通计算机的基本单位是**比特**：一个开关，要么是 0，要么是 1。

**量子比特**是一个有两个基本状态的量子系统，记作 |0> 和 |1>。它可以是光子的两种偏振方向（竖直、水平）、电子自旋的“向上”和“向下”、原子的两个能级，或者超导电路中的两种电流状态。和普通比特不同，它可以处于两者的**叠加态**：

`|ψ> = a*|0> + b*|1>`

a、b 叫概率幅，满足 `|a|^2 + |b|^2 = 1`。

<svg viewBox="0 0 600 260" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d0453a"/></marker></defs>
<text x="110" y="28" text-anchor="middle" fill="#1d2a25">普通比特：只有两种可能</text>
<rect x="50" y="60" width="50" height="50" rx="6" fill="#3a7bd5" fill-opacity="0.2" stroke="#3a7bd5" stroke-width="2"/>
<text x="75" y="93" text-anchor="middle" font-size="20" fill="#3a7bd5">0</text>
<text x="110" y="93" text-anchor="middle" fill="#1d2a25">或</text>
<rect x="120" y="60" width="50" height="50" rx="6" fill="#3a7bd5" fill-opacity="0.2" stroke="#3a7bd5" stroke-width="2"/>
<text x="145" y="93" text-anchor="middle" font-size="20" fill="#3a7bd5">1</text>
<line x1="240" y1="20" x2="240" y2="250" stroke="#1d2a25" stroke-dasharray="3,5"/>
<text x="420" y="28" text-anchor="middle" fill="#1d2a25">量子比特：球面上的任意一点</text>
<circle cx="420" cy="140" r="85" fill="#2f8f5b" fill-opacity="0.08" stroke="#1d2a25" stroke-width="2"/>
<ellipse cx="420" cy="140" rx="85" ry="24" fill="none" stroke="#1d2a25" stroke-dasharray="4,4"/>
<circle cx="420" cy="55" r="5" fill="#1d2a25"/><circle cx="420" cy="225" r="5" fill="#1d2a25"/>
<text x="430" y="50" fill="#1d2a25">|0></text>
<text x="430" y="245" fill="#1d2a25">|1></text>
<line x1="420" y1="140" x2="478" y2="78" stroke="#d0453a" stroke-width="3" marker-end="url(#r)"/>
<text x="484" y="76" fill="#d0453a">a*|0> + b*|1></text>
<text x="360" y="148" text-anchor="end" fill="#1d2a25">赤道：</text>
<text x="360" y="166" text-anchor="end" fill="#1d2a25">0、1 各半</text>
<text x="110" y="160" text-anchor="middle" fill="#1d2a25">测量量子比特：</text>
<text x="110" y="182" text-anchor="middle" fill="#1d2a25">以 |a|^2 的概率得 0，</text>
<text x="110" y="204" text-anchor="middle" fill="#1d2a25">以 |b|^2 的概率得 1，</text>
<text x="110" y="226" text-anchor="middle" fill="#1d2a25">之后叠加态就不在了</text>
</svg>

关键是**测量**：去读一个量子比特，结果只会是 0 或 1，得到 0 的概率是 |a|^2，得到 1 的概率是 |b|^2，而且测量之后它就真的变成了那个结果，原来的叠加态消失了。所以“量子比特同时是 0 和 1”的说法只对了一半：叠加态是真实存在的，但你无法把 a 和 b 直接“读出来”。

n 个量子比特的叠加态需要 2^n 个概率幅来描述：2 个比特 4 个，10 个比特 1024 个，50 个比特约 10^15 个。这正是量子计算能力的来源，也是普通计算机难以模拟它的原因（下面的例题会算出需要多少内存）。

## 纠缠

两个量子比特可以处于这样的状态：`(|00> + |11>) / sqrt(2)`。单独测量其中任何一个，得到 0 或 1 的概率都是一半，完全随机；但两个的结果**总是相同**。一个得 0，另一个必定是 0，哪怕它们相隔千里。这种无法分解成各自独立状态的关联叫**量子纠缠**，爱因斯坦称之为“鬼魅般的超距作用”。

纠缠不能用来超光速传递消息：每一方看到的都是一串随机的 0 和 1，只有通过普通通信把双方的结果拿来比较，才能发现关联。贝尔提出了检验方法，后来的一系列实验证明，这种关联无法用“粒子出发时就各自带好了答案”来解释。阿斯佩、克劳泽和蔡林格因此获得 2022 年诺贝尔物理学奖。

## 量子计算能做什么、不能做什么

量子计算机用一系列操作（量子门）让许多概率幅同时演化，再巧妙地安排它们干涉：错误答案的概率幅相互抵消，正确答案的相互加强，最后测量时以很大的概率得到正确答案。只有某些结构特殊的问题能这样处理：

- **大数分解**：肖尔算法能比已知的经典算法**指数级**地更快地分解大整数。现在网上银行、网站加密广泛使用的 RSA 密码，安全性正依赖于大数难以分解，所以各国已经开始换用“抗量子”的新密码。
- **模拟量子系统**：分子、新材料、化学反应本身就是量子的，用量子计算机来模拟最自然，这是费曼最早的设想，可能对新药和新材料研发帮助最大。
- **无序搜索**：格罗弗算法，只有**平方级**加速：N 个条目经典要查约 N/2 次，量子约 sqrt(N) 次。

它**不能**做的：不是所有问题都能加速，日常的文字处理、看视频、玩游戏不会因此变快；目前普遍认为它也不能高效解决所有的“难题”；它不会取代你的手机和电脑，更可能像超级计算机一样，作为专门解决特定问题的工具。

## 量子密钥分发

量子通信最成熟的应用是**量子密钥分发**（如 1984 年提出的 BB84 协议）。发送方用单个光子发送一串随机的 0 和 1，每个光子随机选用两种偏振“基”之一（“+”基：竖直、水平；“×”基：两个斜向）。接收方也随机选基去测量，之后双方公开比对各自用的是什么基（不公开结果），只保留基相同的那部分，得到一串只有双方知道的随机数，用作密钥。

<svg viewBox="0 0 600 200" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<rect x="20" y="50" width="100" height="56" rx="8" fill="#3a7bd5" fill-opacity="0.15" stroke="#3a7bd5" stroke-width="2"/>
<text x="70" y="84" text-anchor="middle" fill="#3a7bd5">发送方</text>
<rect x="480" y="50" width="100" height="56" rx="8" fill="#2f8f5b" fill-opacity="0.15" stroke="#2f8f5b" stroke-width="2"/>
<text x="530" y="84" text-anchor="middle" fill="#2f8f5b">接收方</text>
<line x1="120" y1="78" x2="480" y2="78" stroke="#1d2a25" stroke-dasharray="3,4"/>
<g stroke="#d08a1d" stroke-width="3"><line x1="170" y1="64" x2="170" y2="92"/><line x1="216" y1="78" x2="244" y2="78"/><line x1="280" y1="88" x2="300" y2="68"/><line x1="340" y1="68" x2="360" y2="88"/><line x1="410" y1="64" x2="410" y2="92"/></g>
<text x="300" y="40" text-anchor="middle" fill="#d08a1d">单个光子，偏振方向代表 0 或 1</text>
<rect x="250" y="130" width="100" height="44" rx="8" fill="#d0453a" fill-opacity="0.15" stroke="#d0453a" stroke-width="2"/>
<text x="300" y="157" text-anchor="middle" fill="#d0453a">窃听者</text>
<path d="M300,82 L300,128" stroke="#d0453a" stroke-width="2" stroke-dasharray="4,3"/>
<text x="360" y="150" fill="#d0453a">测量会扰动光子，</text>
<text x="360" y="170" fill="#d0453a">留下可被发现的误码</text>
<text x="20" y="150" fill="#1d2a25">单个光子无法</text>
<text x="20" y="170" fill="#1d2a25">被完美复制</text>
</svg>

窃听者想偷看，就必须测量这些光子；她不知道每个光子用的是哪种基，猜错时测量会改变光子的状态，量子力学又保证单个未知量子态不能被完美复制。于是窃听必然在接收方的结果中引入误码。双方拿出一部分结果公开比对，误码率异常就说明有人窃听，丢掉这批密钥重来。这种安全性来自物理定律，而不是“计算太难”。

中国在这方面走在前列：2016 年发射了量子科学实验卫星“墨子号”，实现了千公里级的星地量子密钥分发，并在 2017 年完成了中国与奥地利之间的洲际量子保密视频通话；2017 年开通了约 2000 km 的“京沪干线”。

## 目前的进展和困难

- **规模**：目前最大的量子处理器有一百到一千多个物理量子比特，载体有超导电路、离子阱、中性原子、光子等多条路线，中国的“九章”“祖冲之”系列、美国谷歌和 IBM 的芯片都是代表。
- **退相干**：量子叠加极其脆弱，环境中的一点热、振动、电磁干扰都会破坏它。超导量子比特要冷却到约 0.01 K，相干时间也只有约千分之一秒量级。
- **错误率与纠错**：每次操作约有千分之一到百分之一的出错概率。要做有用的大规模计算，需要用许多物理量子比特编码一个受保护的“逻辑量子比特”。近几年，已有团队演示了扩大纠错规模后逻辑错误率反而下降，这是重要的里程碑。
- **离破解密码还很远**：估计破解 2048 位 RSA 需要数十万到上百万个高质量的物理量子比特，比现有的多出几个数量级。
- 量子密钥分发也受限于距离（光子在光纤中会损耗）、成码率和设备的不完美。

### 自测

1. 测量处于 a*|0> + b*|1> 的量子比特，会得到什么结果？
2. 量子纠缠能用来超光速发送信息吗？
3. 量子密钥分发中，窃听为什么会被发现？

答案：1. 以 |a|^2 的概率得到 0，以 |b|^2 的概率得到 1，测量后叠加态消失。2. 不能，每一方单独看到的都是随机结果，必须靠普通通信比对。3. 窃听者必须测量光子，猜错基时会改变光子状态（而且无法复制光子），在接收方结果中留下可检测的误码。
""",
    },
}
