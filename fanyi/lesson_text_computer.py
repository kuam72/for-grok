"""Built-in lesson texts: 计算机原理."""

TEXTS = {
    "计算机原理": {
        "二进制与十六进制": """## 为什么只用两个状态

电灯要么开、要么关；门要么锁上、要么没锁。计算机里的电路也是这样：一根导线上的电压只分“高”和“低”两种，高的记作 1，低的记作 0。照片、文字、音乐、程序，最后都变成一长串 0 和 1。

为什么不像人一样用十个数字？主要有三个原因：

- **抗干扰。**电压总会有一点噪声，忽高忽低。只分两档时，中间留出很宽的“不确定区”，信号偏了零点几伏也不会认错；如果一根线要分十档，每档只差零点一伏，稍有干扰就认错了。
- **容易制造。**晶体管当开关用，“通”和“断”两种状态最容易做得又小、又快、又稳定。
- **规则简单。**二进制的加法表只有 4 条（0+0、0+1、1+0、1+1），十进制有 100 条，电路自然简单得多。

<svg viewBox="0 0 620 240" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<rect x="60" y="30" width="360" height="52" fill="#e3f1e8"/>
<rect x="60" y="82" width="360" height="56" fill="#eeeeee"/>
<rect x="60" y="138" width="360" height="52" fill="#fbe9e6"/>
<line x1="60" y1="20" x2="60" y2="190" stroke="#1d2a25" stroke-width="2"/>
<line x1="60" y1="190" x2="430" y2="190" stroke="#1d2a25" stroke-width="2"/>
<text x="52" y="44" text-anchor="end" fill="#1d2a25">1 V</text>
<text x="52" y="87" text-anchor="end" fill="#1d2a25">0.7</text>
<text x="52" y="143" text-anchor="end" fill="#1d2a25">0.3</text>
<text x="52" y="194" text-anchor="end" fill="#1d2a25">0</text>
<text x="20" y="20" fill="#1d2a25">电压</text>
<line x1="60" y1="82" x2="420" y2="82" stroke="#1d2a25" stroke-dasharray="5,4"/>
<line x1="60" y1="138" x2="420" y2="138" stroke="#1d2a25" stroke-dasharray="5,4"/>
<polyline points="70,48 85,52 100,44 115,55 130,46 145,51 158,47 162,172 175,176 190,168 205,177 220,170 235,175 248,171 252,50 265,44 280,56 295,47 310,53 325,45 338,49 342,46 355,54 370,45 385,52 400,47 415,50" fill="none" stroke="#3a7bd5" stroke-width="2.5"/>
<g fill="#1d2a25" font-size="16" text-anchor="middle"><text x="115" y="214">1</text><text x="205" y="214">0</text><text x="295" y="214">1</text><text x="380" y="214">1</text></g>
<text x="240" y="234" text-anchor="middle" fill="#1d2a25">读出的位</text>
<text x="436" y="60" fill="#2f8f5b">高于 0.7 V：读作 1</text>
<text x="436" y="114" fill="#1d2a25">中间：不确定区</text>
<text x="436" y="168" fill="#d0453a">低于 0.3 V：读作 0</text>
</svg>

## 二进制：逢二进一

十进制的 305 是 `3×100 + 0×10 + 5×1`，每一位的“位权”是 10 的幂。二进制完全一样，只是位权换成 2 的幂：从右往左依次是 1、2、4、8、16、32、64、128……每一位只能是 0 或 1，满 2 就向左进一位。

所以二进制 1101 = `1×8 + 1×4 + 0×2 + 1×1` = 13。为了不和十进制混淆，程序里常把二进制写成 `0b1101`，十六进制写成 `0x` 开头。

**十进制转二进制：除 2 取余。**把 13 反复除以 2，记下余数：

1. 13 ÷ 2 = 6 余 1
2. 6 ÷ 2 = 3 余 0
3. 3 ÷ 2 = 1 余 1
4. 1 ÷ 2 = 0 余 1

把余数**从下往上**读，得到 1101。第一个余数是最低位，这一点最容易弄反。

## 十六进制：二进制的简写

二进制太长，一个 8 位的数 11010110 读起来很费眼。因为 `16 = 2^4`，**每 4 个二进制位正好对应 1 个十六进制位**，换算只要查表，不用做除法。十六进制用 0 到 9 再加上 A(10)、B(11)、C(12)、D(13)、E(14)、F(15) 共 16 个符号。

<svg viewBox="0 0 620 250" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<text x="20" y="56" fill="#1d2a25">位权</text>
<text x="20" y="96" fill="#1d2a25">位</text>
<g fill="#1d2a25" text-anchor="middle">
<text x="100" y="56">128</text><text x="160" y="56">64</text><text x="220" y="56">32</text><text x="280" y="56">16</text>
<text x="340" y="56">8</text><text x="400" y="56">4</text><text x="460" y="56">2</text><text x="520" y="56">1</text>
</g>
<g stroke="#1d2a25" stroke-width="1.5">
<rect x="72" y="70" width="56" height="40" fill="#e3f1e8"/><rect x="132" y="70" width="56" height="40" fill="#e3f1e8"/>
<rect x="192" y="70" width="56" height="40" fill="#ffffff"/><rect x="252" y="70" width="56" height="40" fill="#e3f1e8"/>
<rect x="312" y="70" width="56" height="40" fill="#ffffff"/><rect x="372" y="70" width="56" height="40" fill="#e3f1e8"/>
<rect x="432" y="70" width="56" height="40" fill="#e3f1e8"/><rect x="492" y="70" width="56" height="40" fill="#ffffff"/>
</g>
<g fill="#1d2a25" font-size="18" text-anchor="middle">
<text x="100" y="97">1</text><text x="160" y="97">1</text><text x="220" y="97">0</text><text x="280" y="97">1</text>
<text x="340" y="97">0</text><text x="400" y="97">1</text><text x="460" y="97">1</text><text x="520" y="97">0</text>
</g>
<path d="M74,122 L74,132 L306,132 L306,122" fill="none" stroke="#3a7bd5" stroke-width="2"/>
<path d="M314,122 L314,132 L546,132 L546,122" fill="none" stroke="#d08a1d" stroke-width="2"/>
<text x="190" y="156" text-anchor="middle" fill="#3a7bd5">1101 = 8+4+1 = 13 → D</text>
<text x="430" y="156" text-anchor="middle" fill="#d08a1d">0110 = 4+2 = 6 → 6</text>
<text x="310" y="196" text-anchor="middle" fill="#1d2a25">十进制：128 + 64 + 16 + 4 + 2 = 214</text>
<text x="310" y="226" text-anchor="middle" fill="#2f8f5b">十六进制：每 4 位一组，写作 0xD6</text>
</svg>

- **二进制转十六进制**：从右往左每 4 位一组，不够就在左边补 0。101101 补成 0010 1101，得 `0x2D`，等于 `2×16 + 13 = 45`。
- **十六进制转二进制**：每一位展开成 4 位。`0x3F` 就是 0011 1111，等于 63。
- **十六进制转十进制**：位权是 1、16、256、4096……`0x1A0 = 1×256 + 10×16 + 0 = 416`。

网页颜色 `#FF8800`、内存地址 `0x7ffd1234`、网卡地址，用的都是十六进制。

## 位、字节、千、兆

- **位**（bit，小写 b）：一个 0 或 1。n 位能表示 `2^n` 种不同的值。
- **字节**（Byte，大写 B）：8 位。一个字节有 `2^8 = 256` 种值，即 0 到 255，十六进制 `0x00` 到 `0xFF`，正好两个十六进制位。
- **二进制的千、兆**：`1 KiB = 2^10 = 1024 B`，`1 MiB = 2^20 = 1048576 B`，`1 GiB = 2^30 B`，`1 TiB = 2^40 B`。内存容量和操作系统常用这一套。
- **十进制的千、兆**：`1 KB = 1000 B`，`1 MB = 10^6 B`，`1 GB = 10^9 B`，`1 TB = 10^12 B`。硬盘厂商和网速用这一套。

所以一块标“1 TB”的硬盘有 10^12 字节，电脑按 2^30 去除，只显示约 931 GB，并没有缺斤短两。网速 100 Mbps 是每秒 100 兆**位**，除以 8 才是每秒 12.5 MB。

## 常见错误

- 位权从**最右边**的 1 开始算，不是从左边。
- 分组从**右边**开始每 4 位一组，从左边分组会全错。
- 小写 b 是位，大写 B 是字节，两者差 8 倍。
- 以为 KB 永远是 1024 字节。严格说 1024 字节写作 KiB，但日常写法很混乱，要看上下文。

### 自测

1. 二进制 100110 是十进制多少？
2. 把 `0xA7` 写成二进制和十进制。
3. 下载速度 80 Mbps，每秒大约下载多少 MB？

答案：1. 32 + 4 + 2 = 38。2. 1010 0111，十进制 `10×16 + 7 = 167`。3. 80 ÷ 8 = 10 MB。""",
        "整数与补码": """## 里程表的启示

老式汽车的里程表只有三位数字。开到 999 再走一公里，会变成 000；反过来，从 000 往回倒一格，会变成 999。在这个只有三位的世界里，999 的作用就像 -1：`5 + 999 = 1004`，三位只显示 004，正好等于 `5 - 1`。

计算机里的整数也是固定位数的，比如 8 位、32 位、64 位。超出位数的部分直接丢掉，就像里程表一样“绕一圈”。表示负数的**补码**，正是利用了这一点。

## 无符号数

如果只表示 0 和正数，n 位二进制就直接按上一课的位权来读，范围是 `0` 到 `2^n - 1`：

- 8 位：0 到 255
- 16 位：0 到 65535
- 32 位：0 到 4294967295（约 43 亿）

这叫**无符号数**，适合表示像素亮度、文件长度这类不会是负数的量。

## 有符号数：补码

最直接的想法是拿最高位当符号：0 表示正，1 表示负，其余位写绝对值。这样有两个麻烦：0 有两种写法（00000000 和 10000000），而且加法要先看符号再决定加还是减，电路很复杂。

计算机实际用的是**补码**。规则是：

- 正数和 0 照常写；
- 负数 -x 写成 `2^n - x` 的二进制（8 位时就是 `256 - x`）。

例如 8 位里：-1 写成 255，即 11111111；-5 写成 251，即 11111011；-128 写成 128，即 10000000。

手算有个快捷办法：**取反加一**。5 是 00000101，每位取反得 11111010，再加 1 得 11111011，就是 -5。

另一种看法更直观：补码里最高位的位权是**负的**。8 位时最高位代表 -128，所以 11111011 = `-128 + 64 + 32 + 16 + 8 + 2 + 1 = -5`。最高位是 1 的就是负数，因此它也叫**符号位**。n 位补码的范围是 `-2^(n-1)` 到 `2^(n-1) - 1`：8 位是 -128 到 127，16 位是 -32768 到 32767，32 位约正负 21 亿。

<svg viewBox="0 0 640 350" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<defs><marker id="c02m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d0453a"/></marker></defs>
<circle cx="190" cy="175" r="118" fill="none" stroke="#1d2a25" stroke-width="1.5"/>
<circle cx="190.0" cy="57.0" r="4" fill="#1d2a25"/>
<text x="190.0" y="35.0" text-anchor="middle" fill="#1d2a25">0000</text>
<text x="190.0" y="84.0" text-anchor="middle" fill="#3a7bd5">0</text>
<text x="190.0" y="110.0" text-anchor="middle" fill="#d0453a">0</text>
<circle cx="235.2" cy="66.0" r="4" fill="#1d2a25"/>
<text x="245.5" y="46.0" text-anchor="middle" fill="#1d2a25">0001</text>
<text x="226.7" y="91.3" text-anchor="middle" fill="#3a7bd5">1</text>
<text x="216.8" y="115.3" text-anchor="middle" fill="#d0453a">1</text>
<circle cx="273.4" cy="91.6" r="4" fill="#1d2a25"/>
<text x="292.5" y="77.5" text-anchor="middle" fill="#1d2a25">0010</text>
<text x="257.9" y="112.1" text-anchor="middle" fill="#3a7bd5">2</text>
<text x="239.5" y="130.5" text-anchor="middle" fill="#d0453a">2</text>
<circle cx="299.0" cy="129.8" r="4" fill="#1d2a25"/>
<text x="324.0" y="124.5" text-anchor="middle" fill="#1d2a25">0011</text>
<text x="278.7" y="143.3" text-anchor="middle" fill="#3a7bd5">3</text>
<text x="254.7" y="153.2" text-anchor="middle" fill="#d0453a">3</text>
<circle cx="308.0" cy="175.0" r="4" fill="#1d2a25"/>
<text x="335.0" y="180.0" text-anchor="middle" fill="#1d2a25">0100</text>
<text x="286.0" y="180.0" text-anchor="middle" fill="#3a7bd5">4</text>
<text x="260.0" y="180.0" text-anchor="middle" fill="#d0453a">4</text>
<circle cx="299.0" cy="220.2" r="4" fill="#1d2a25"/>
<text x="324.0" y="235.5" text-anchor="middle" fill="#1d2a25">0101</text>
<text x="278.7" y="216.7" text-anchor="middle" fill="#3a7bd5">5</text>
<text x="254.7" y="206.8" text-anchor="middle" fill="#d0453a">5</text>
<circle cx="273.4" cy="258.4" r="4" fill="#1d2a25"/>
<text x="292.5" y="282.5" text-anchor="middle" fill="#1d2a25">0110</text>
<text x="257.9" y="247.9" text-anchor="middle" fill="#3a7bd5">6</text>
<text x="239.5" y="229.5" text-anchor="middle" fill="#d0453a">6</text>
<circle cx="235.2" cy="284.0" r="4" fill="#1d2a25"/>
<text x="245.5" y="314.0" text-anchor="middle" fill="#1d2a25">0111</text>
<text x="226.7" y="268.7" text-anchor="middle" fill="#3a7bd5">7</text>
<text x="216.8" y="244.7" text-anchor="middle" fill="#d0453a">7</text>
<circle cx="190.0" cy="293.0" r="4" fill="#1d2a25"/>
<text x="190.0" y="325.0" text-anchor="middle" fill="#1d2a25">1000</text>
<text x="190.0" y="276.0" text-anchor="middle" fill="#3a7bd5">8</text>
<text x="190.0" y="250.0" text-anchor="middle" fill="#d0453a">-8</text>
<circle cx="144.8" cy="284.0" r="4" fill="#1d2a25"/>
<text x="134.5" y="314.0" text-anchor="middle" fill="#1d2a25">1001</text>
<text x="153.3" y="268.7" text-anchor="middle" fill="#3a7bd5">9</text>
<text x="163.2" y="244.7" text-anchor="middle" fill="#d0453a">-7</text>
<circle cx="106.6" cy="258.4" r="4" fill="#1d2a25"/>
<text x="87.5" y="282.5" text-anchor="middle" fill="#1d2a25">1010</text>
<text x="122.1" y="247.9" text-anchor="middle" fill="#3a7bd5">10</text>
<text x="140.5" y="229.5" text-anchor="middle" fill="#d0453a">-6</text>
<circle cx="81.0" cy="220.2" r="4" fill="#1d2a25"/>
<text x="56.0" y="235.5" text-anchor="middle" fill="#1d2a25">1011</text>
<text x="101.3" y="216.7" text-anchor="middle" fill="#3a7bd5">11</text>
<text x="125.3" y="206.8" text-anchor="middle" fill="#d0453a">-5</text>
<circle cx="72.0" cy="175.0" r="4" fill="#1d2a25"/>
<text x="45.0" y="180.0" text-anchor="middle" fill="#1d2a25">1100</text>
<text x="94.0" y="180.0" text-anchor="middle" fill="#3a7bd5">12</text>
<text x="120.0" y="180.0" text-anchor="middle" fill="#d0453a">-4</text>
<circle cx="81.0" cy="129.8" r="4" fill="#1d2a25"/>
<text x="56.0" y="124.5" text-anchor="middle" fill="#1d2a25">1101</text>
<text x="101.3" y="143.3" text-anchor="middle" fill="#3a7bd5">13</text>
<text x="125.3" y="153.2" text-anchor="middle" fill="#d0453a">-3</text>
<circle cx="106.6" cy="91.6" r="4" fill="#1d2a25"/>
<text x="87.5" y="77.5" text-anchor="middle" fill="#1d2a25">1110</text>
<text x="122.1" y="112.1" text-anchor="middle" fill="#3a7bd5">14</text>
<text x="140.5" y="130.5" text-anchor="middle" fill="#d0453a">-2</text>
<circle cx="144.8" cy="66.0" r="4" fill="#1d2a25"/>
<text x="134.5" y="46.0" text-anchor="middle" fill="#1d2a25">1111</text>
<text x="153.3" y="91.3" text-anchor="middle" fill="#3a7bd5">15</text>
<text x="163.2" y="115.3" text-anchor="middle" fill="#d0453a">-1</text>
<line x1="169.7" y1="73.0" x2="164.2" y2="45.5" stroke="#d08a1d" stroke-width="4"/>
<line x1="210.3" y1="277.0" x2="215.8" y2="304.5" stroke="#d08a1d" stroke-width="4"/>
<text x="380" y="40" fill="#1d2a25">外圈：4 位二进制</text>
<text x="380" y="64" fill="#3a7bd5">蓝：按无符号数读（0 到 15）</text>
<text x="380" y="88" fill="#d0453a">红：按补码读（-8 到 7）</text>
<text x="380" y="124" fill="#1d2a25">顺时针走一格 = 加 1</text>
<text x="380" y="148" fill="#1d2a25">逆时针走一格 = 减 1</text>
<text x="380" y="190" fill="#d08a1d">橙色短线处会“跳变”：</text>
<text x="380" y="214" fill="#1d2a25">顶部 1111 → 0000：</text>
<text x="396" y="236" fill="#3a7bd5">无符号 15 + 1 变成 0</text>
<text x="380" y="266" fill="#1d2a25">底部 0111 → 1000：</text>
<text x="396" y="288" fill="#d0453a">有符号 7 + 1 变成 -8</text>
</svg>

## 减法变成加法

补码最大的好处：**减去一个数，等于加上它的补码**，处理器只需要一个加法器。

算 `7 - 5`，就算 `7 + (-5)`：

```
  00000111   (7)
+ 11111011   (-5)
= 1 00000010
```

第 9 位的 1 超出 8 位，直接丢掉，剩下 00000010 = 2，正确。再算 `3 - 5`：00000011 + 11111011 = 11111110，按补码读是 `-128 + 126 = -2`，也对。

还有一个妙处：同一个加法器，算无符号数和有符号数时**位完全一样**，只是人怎么解读结果不同。11111110 当无符号数读是 254，当有符号数读是 -2。

## 溢出

结果超出了位数能表示的范围，就叫**溢出**。看上图的 4 位圆盘：

- 有符号数 `7 + 1`，从 0111 顺时针走一格到 1000，变成了 -8。**两个正数相加得负数，或两个负数相加得正数**，就说明有符号溢出了。
- 无符号数 `15 + 1`，从 1111 走到 0000，变成了 0。最高位产生了进位，就是无符号溢出。8 位的 `200 + 100` 会得到 `300 - 256 = 44`。

溢出不会报错，结果悄悄地错了，这是很多软件故障的来源。用 32 位有符号数记录“从 1970 年起的秒数”的老系统，会在 2038 年 1 月 19 日溢出，这就是“2038 年问题”。

## 常见错误

- 取反后忘了加 1。
- 补码离不开位数：-5 在 4 位里是 1011，在 8 位里是 11111011。把短的数变长时，要在左边重复符号位，而不是补 0。
- 看到最高位是 1 就说它是负数：要先知道它是按有符号还是无符号来读。
- 以为程序里的整数都会溢出：C、Java 的 int 会，Python 的整数会自动变长，不会溢出。

### 自测

1. 8 位补码 11110000 表示多少？
2. 4 位补码能表示的范围是多少？
3. 8 位无符号数 `250 + 10` 的结果是多少？

答案：1. 按无符号读是 240，`240 - 256 = -16`。2. -8 到 7。3. 260 超过 255，丢掉 256 后得 4，发生了无符号溢出。""",
        "小数与浮点数": """## 从科学记数法说起

光速约 `3.0 × 10^8` m/s，电子的质量约 `9.11 × 10^-31` kg。科学记数法把一个数写成“有效数字 × 10 的若干次幂”，小数点的位置由指数决定，可以“浮动”，所以极大和极小的数都能用几位数字写下。

计算机存小数用的是同一个办法，只是把 10 换成了 2，叫**浮点数**。

## 二进制小数

上一课的位权往小数点右边延续：小数点后第一位是 `1/2`，第二位是 `1/4`，第三位是 `1/8`……

所以二进制 101.11 = `4 + 1 + 1/2 + 1/4` = 5.75。

把它写成二进制的科学记数法：`101.11 = 1.0111 × 2^2`，小数点左移两位，指数就是 2。规定小数点前**只留一个 1**，这叫规格化。既然这一位永远是 1，干脆不存，省下一位。

## 浮点数的三个部分

一个浮点数的值是 `(-1)^s × 1.f × 2^e`，存的时候分成三段：

- **符号 s**：1 位，0 为正，1 为负。
- **指数 e**：决定小数点浮到哪里。为了不用补码，存的是 `e + 偏移量`：单精度偏移 127，双精度偏移 1023。
- **尾数 f**：小数点后面的那些位。

国际标准 IEEE 754 规定了两种常用格式：

- **单精度**（C 的 float）：共 32 位 = 1 位符号 + 8 位指数 + 23 位尾数。
- **双精度**（C 的 double，也是 Python 的 float）：共 64 位 = 1 + 11 + 52。

把 5.75 存成单精度：s = 0；e = 2，存 `2 + 127 = 129`，即 10000001；尾数是 0111 后面补 19 个 0。拼起来就是下图的 32 位，写成十六进制是 `0x40B80000`。

<svg viewBox="0 0 640 200" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<rect x="32" y="70" width="18" height="30" fill="#fbe9e6" stroke="#1d2a25" stroke-width="1"/>
<text x="41" y="91" text-anchor="middle" fill="#1d2a25" font-size="13">0</text>
<rect x="50" y="70" width="18" height="30" fill="#e3edf9" stroke="#1d2a25" stroke-width="1"/>
<text x="59" y="91" text-anchor="middle" fill="#1d2a25" font-size="13">1</text>
<rect x="68" y="70" width="18" height="30" fill="#e3edf9" stroke="#1d2a25" stroke-width="1"/>
<text x="77" y="91" text-anchor="middle" fill="#1d2a25" font-size="13">0</text>
<rect x="86" y="70" width="18" height="30" fill="#e3edf9" stroke="#1d2a25" stroke-width="1"/>
<text x="95" y="91" text-anchor="middle" fill="#1d2a25" font-size="13">0</text>
<rect x="104" y="70" width="18" height="30" fill="#e3edf9" stroke="#1d2a25" stroke-width="1"/>
<text x="113" y="91" text-anchor="middle" fill="#1d2a25" font-size="13">0</text>
<rect x="122" y="70" width="18" height="30" fill="#e3edf9" stroke="#1d2a25" stroke-width="1"/>
<text x="131" y="91" text-anchor="middle" fill="#1d2a25" font-size="13">0</text>
<rect x="140" y="70" width="18" height="30" fill="#e3edf9" stroke="#1d2a25" stroke-width="1"/>
<text x="149" y="91" text-anchor="middle" fill="#1d2a25" font-size="13">0</text>
<rect x="158" y="70" width="18" height="30" fill="#e3edf9" stroke="#1d2a25" stroke-width="1"/>
<text x="167" y="91" text-anchor="middle" fill="#1d2a25" font-size="13">0</text>
<rect x="176" y="70" width="18" height="30" fill="#e3edf9" stroke="#1d2a25" stroke-width="1"/>
<text x="185" y="91" text-anchor="middle" fill="#1d2a25" font-size="13">1</text>
<rect x="194" y="70" width="18" height="30" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1"/>
<text x="203" y="91" text-anchor="middle" fill="#1d2a25" font-size="13">0</text>
<rect x="212" y="70" width="18" height="30" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1"/>
<text x="221" y="91" text-anchor="middle" fill="#1d2a25" font-size="13">1</text>
<rect x="230" y="70" width="18" height="30" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1"/>
<text x="239" y="91" text-anchor="middle" fill="#1d2a25" font-size="13">1</text>
<rect x="248" y="70" width="18" height="30" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1"/>
<text x="257" y="91" text-anchor="middle" fill="#1d2a25" font-size="13">1</text>
<rect x="266" y="70" width="18" height="30" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1"/>
<text x="275" y="91" text-anchor="middle" fill="#1d2a25" font-size="13">0</text>
<rect x="284" y="70" width="18" height="30" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1"/>
<text x="293" y="91" text-anchor="middle" fill="#1d2a25" font-size="13">0</text>
<rect x="302" y="70" width="18" height="30" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1"/>
<text x="311" y="91" text-anchor="middle" fill="#1d2a25" font-size="13">0</text>
<rect x="320" y="70" width="18" height="30" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1"/>
<text x="329" y="91" text-anchor="middle" fill="#1d2a25" font-size="13">0</text>
<rect x="338" y="70" width="18" height="30" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1"/>
<text x="347" y="91" text-anchor="middle" fill="#1d2a25" font-size="13">0</text>
<rect x="356" y="70" width="18" height="30" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1"/>
<text x="365" y="91" text-anchor="middle" fill="#1d2a25" font-size="13">0</text>
<rect x="374" y="70" width="18" height="30" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1"/>
<text x="383" y="91" text-anchor="middle" fill="#1d2a25" font-size="13">0</text>
<rect x="392" y="70" width="18" height="30" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1"/>
<text x="401" y="91" text-anchor="middle" fill="#1d2a25" font-size="13">0</text>
<rect x="410" y="70" width="18" height="30" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1"/>
<text x="419" y="91" text-anchor="middle" fill="#1d2a25" font-size="13">0</text>
<rect x="428" y="70" width="18" height="30" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1"/>
<text x="437" y="91" text-anchor="middle" fill="#1d2a25" font-size="13">0</text>
<rect x="446" y="70" width="18" height="30" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1"/>
<text x="455" y="91" text-anchor="middle" fill="#1d2a25" font-size="13">0</text>
<rect x="464" y="70" width="18" height="30" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1"/>
<text x="473" y="91" text-anchor="middle" fill="#1d2a25" font-size="13">0</text>
<rect x="482" y="70" width="18" height="30" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1"/>
<text x="491" y="91" text-anchor="middle" fill="#1d2a25" font-size="13">0</text>
<rect x="500" y="70" width="18" height="30" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1"/>
<text x="509" y="91" text-anchor="middle" fill="#1d2a25" font-size="13">0</text>
<rect x="518" y="70" width="18" height="30" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1"/>
<text x="527" y="91" text-anchor="middle" fill="#1d2a25" font-size="13">0</text>
<rect x="536" y="70" width="18" height="30" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1"/>
<text x="545" y="91" text-anchor="middle" fill="#1d2a25" font-size="13">0</text>
<rect x="554" y="70" width="18" height="30" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1"/>
<text x="563" y="91" text-anchor="middle" fill="#1d2a25" font-size="13">0</text>
<rect x="572" y="70" width="18" height="30" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1"/>
<text x="581" y="91" text-anchor="middle" fill="#1d2a25" font-size="13">0</text>
<rect x="590" y="70" width="18" height="30" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1"/>
<text x="599" y="91" text-anchor="middle" fill="#1d2a25" font-size="13">0</text>
<text x="41" y="58" text-anchor="middle" fill="#d0453a">s</text>
<path d="M51,52 L51,60 L193,60 L193,52" fill="none" stroke="#3a7bd5" stroke-width="2"/>
<text x="122" y="44" text-anchor="middle" fill="#3a7bd5">指数 8 位：129 = 2 + 127</text>
<path d="M196,52 L196,60 L607,60 L607,52" fill="none" stroke="#2f8f5b" stroke-width="2"/>
<text x="400" y="44" text-anchor="middle" fill="#2f8f5b">尾数 23 位：0111 后面全是 0</text>
<text x="32" y="122" fill="#1d2a25" font-size="13">第 31 位</text>
<text x="608" y="122" text-anchor="end" fill="#1d2a25" font-size="13">第 0 位</text>
<text x="320" y="156" text-anchor="middle" fill="#1d2a25">值 = (-1)^0 × 1.0111(二进制) × 2^2 = 101.11(二进制) = 5.75</text>
<text x="320" y="184" text-anchor="middle" fill="#1d2a25">十六进制：0100 0000 1011 1000 0000 … = 0x40B80000</text>
</svg>

## 为什么 0.1 + 0.2 不等于 0.3

在十进制里，`1/3 = 0.3333…` 永远写不完。二进制里也有写不完的数，而且更多：只有分母是 2 的幂的分数（如 1/2、3/4、5/8）才能写成有限位的二进制小数。

0.1 = 1/10，分母里有因子 5，写成二进制是 `0.000110011001100…`，0011 无限循环。双精度只有 52 位尾数，只能存一个**最接近**的值：

- 存下的 0.1 实际是 0.1000000000000000055511…
- 存下的 0.2 实际是 0.2000000000000000111022…
- 存下的 0.3 实际是 0.2999999999999999888977…

前两个相加后再舍入，落到了 0.3000000000000000444…，和存下的 0.3 差了一格，不是同一个数。所以 `0.1 + 0.2 == 0.3` 为假。这不是电脑算错了，而是**进制换算带来的舍入误差**。下面的例题会教你该怎样比较浮点数。

## 精度和范围

**尾数的位数决定精度。**双精度有 52 + 1（省掉的那个 1）= 53 位有效二进制数字，约合 15 到 17 位十进制有效数字；单精度有 24 位，只有约 7 位。

**指数的位数决定范围。**双精度最大约 `1.8 × 10^308`，最小的规格化正数约 `2.2 × 10^-308`；单精度最大约 `3.4 × 10^38`。超出最大值会变成 inf（无穷大），没有意义的结果（比如无穷减无穷）是 NaN（“不是一个数”）。

**数越大，相邻两个能表示的数离得越远。**有效数字的位数固定，指数每大 1，间隔就翻一倍：

<svg viewBox="0 0 640 170" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<line x1="30" y1="80" x2="620" y2="80" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="75.0" y1="68" x2="75.0" y2="80" stroke="#3a7bd5" stroke-width="2"/>
<line x1="79.4" y1="68" x2="79.4" y2="80" stroke="#3a7bd5" stroke-width="2"/>
<line x1="83.8" y1="68" x2="83.8" y2="80" stroke="#3a7bd5" stroke-width="2"/>
<line x1="88.1" y1="68" x2="88.1" y2="80" stroke="#3a7bd5" stroke-width="2"/>
<line x1="92.5" y1="68" x2="92.5" y2="80" stroke="#3a7bd5" stroke-width="2"/>
<line x1="96.9" y1="68" x2="96.9" y2="80" stroke="#3a7bd5" stroke-width="2"/>
<line x1="101.2" y1="68" x2="101.2" y2="80" stroke="#3a7bd5" stroke-width="2"/>
<line x1="105.6" y1="68" x2="105.6" y2="80" stroke="#3a7bd5" stroke-width="2"/>
<line x1="110.0" y1="68" x2="110.0" y2="80" stroke="#3a7bd5" stroke-width="2"/>
<line x1="118.8" y1="68" x2="118.8" y2="80" stroke="#3a7bd5" stroke-width="2"/>
<line x1="127.5" y1="68" x2="127.5" y2="80" stroke="#3a7bd5" stroke-width="2"/>
<line x1="136.2" y1="68" x2="136.2" y2="80" stroke="#3a7bd5" stroke-width="2"/>
<line x1="145.0" y1="68" x2="145.0" y2="80" stroke="#3a7bd5" stroke-width="2"/>
<line x1="153.8" y1="68" x2="153.8" y2="80" stroke="#3a7bd5" stroke-width="2"/>
<line x1="162.5" y1="68" x2="162.5" y2="80" stroke="#3a7bd5" stroke-width="2"/>
<line x1="171.2" y1="68" x2="171.2" y2="80" stroke="#3a7bd5" stroke-width="2"/>
<line x1="180.0" y1="68" x2="180.0" y2="80" stroke="#3a7bd5" stroke-width="2"/>
<line x1="197.5" y1="68" x2="197.5" y2="80" stroke="#3a7bd5" stroke-width="2"/>
<line x1="215.0" y1="68" x2="215.0" y2="80" stroke="#3a7bd5" stroke-width="2"/>
<line x1="232.5" y1="68" x2="232.5" y2="80" stroke="#3a7bd5" stroke-width="2"/>
<line x1="250.0" y1="68" x2="250.0" y2="80" stroke="#3a7bd5" stroke-width="2"/>
<line x1="267.5" y1="68" x2="267.5" y2="80" stroke="#3a7bd5" stroke-width="2"/>
<line x1="285.0" y1="68" x2="285.0" y2="80" stroke="#3a7bd5" stroke-width="2"/>
<line x1="302.5" y1="68" x2="302.5" y2="80" stroke="#3a7bd5" stroke-width="2"/>
<line x1="320.0" y1="68" x2="320.0" y2="80" stroke="#3a7bd5" stroke-width="2"/>
<line x1="355.0" y1="68" x2="355.0" y2="80" stroke="#3a7bd5" stroke-width="2"/>
<line x1="390.0" y1="68" x2="390.0" y2="80" stroke="#3a7bd5" stroke-width="2"/>
<line x1="425.0" y1="68" x2="425.0" y2="80" stroke="#3a7bd5" stroke-width="2"/>
<line x1="460.0" y1="68" x2="460.0" y2="80" stroke="#3a7bd5" stroke-width="2"/>
<line x1="495.0" y1="68" x2="495.0" y2="80" stroke="#3a7bd5" stroke-width="2"/>
<line x1="530.0" y1="68" x2="530.0" y2="80" stroke="#3a7bd5" stroke-width="2"/>
<line x1="565.0" y1="68" x2="565.0" y2="80" stroke="#3a7bd5" stroke-width="2"/>
<line x1="600.0" y1="68" x2="600.0" y2="80" stroke="#3a7bd5" stroke-width="2"/>
<line x1="40" y1="70" x2="40" y2="90" stroke="#1d2a25" stroke-width="1.5"/>
<text x="40" y="104" text-anchor="middle" fill="#1d2a25">0</text>
<text x="110" y="104" text-anchor="middle" fill="#1d2a25">1</text>
<text x="180" y="104" text-anchor="middle" fill="#1d2a25">2</text>
<text x="320" y="104" text-anchor="middle" fill="#1d2a25">4</text>
<text x="600" y="104" text-anchor="middle" fill="#1d2a25">8</text>
<text x="145.0" y="56" text-anchor="middle" fill="#3a7bd5">间隔 1/8</text>
<text x="250" y="56" text-anchor="middle" fill="#3a7bd5">间隔 1/4</text>
<text x="460" y="56" text-anchor="middle" fill="#3a7bd5">间隔 1/2</text>
<text x="320" y="26" text-anchor="middle" fill="#1d2a25">玩具格式（只有 3 位尾数）能表示的数</text>
<text x="320" y="140" text-anchor="middle" fill="#1d2a25">每过一个 2 的幂，间隔翻倍：越大越稀疏，相对误差却差不多</text>
</svg>

后果是：

- 双精度在 `2^53`（约 9 × 10^15）以上，连整数都无法全部表示：9007199254740993 会变成 9007199254740992。
- 大数加小数，小数可能被“吃掉”：`1e16 + 1` 的结果仍是 1e16。

## 常见错误

- 用 float 记钱。应该用整数记“分”，或用十进制小数库。
- 把 0.1 加十次，结果是 0.9999999999999999，不是 1。误差会累积。
- 以为浮点误差是随机的。舍入有严格的规则，同样的计算每次结果都一样。
- 把超过 2^53 的大整数（如某些订单号）存成浮点数，末几位会变。

### 自测

1. 二进制 10.011 是十进制多少？
2. 0.5、0.1、0.75、0.3 中，哪些能被二进制浮点数精确表示？
3. 单精度大约有几位十进制有效数字？为什么？

答案：1. `2 + 1/4 + 1/8 = 2.375`。2. 0.5 和 0.75，它们的分母是 2 的幂。3. 约 7 位，因为 24 位二进制有效数字 `2^24 ≈ 1.7 × 10^7`。""",
    },
}
