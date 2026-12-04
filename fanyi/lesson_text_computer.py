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
<text x="130" y="44" text-anchor="middle" fill="#3a7bd5">指数 8 位：129 = 2 + 127</text>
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
        "文字的编码": """## 文字也要先变成数字

以前发中文电报，要先查一本“电码本”，把每个汉字换成四位数字再发出去，对方收到数字再查回汉字。计算机存文字是同一个思路，分两步：

1. **编号**：给每个字符一个号码；
2. **编码**：规定这个号码怎样存成字节。

只要写的人和读的人用同一张表、同一种存法，文字就能完整地传过去。

## ASCII：128 个字符

1960 年代美国制定的 **ASCII** 码只用 7 位，编了 128 个号码（0 到 127）：英文字母、数字、标点和一些控制符号。

- `A` = 65 = `0x41`，`a` = 97 = `0x61`，大小写正好差 32；
- 数字 `0` = 48 = `0x30`，空格 = 32，换行 = 10。

一个 ASCII 字符占 1 个字节，最高位是 0。英文够用了，但装不下汉字。于是各国各自扩展：中国大陆制定了 GB2312，后来扩充为 **GBK**，一个汉字用 2 个字节，每个字节都大于等于 `0x80`，以便和 ASCII 区分。例如“汉”在 GBK 里是 `BA BA`。台湾用 Big5，日本用 Shift_JIS……同样的两个字节，在不同的表里是不同的字。

## Unicode：全世界统一编号

**Unicode** 给世界上所有文字的每个字符一个唯一的号码，叫**码点**，写成 `U+` 加十六进制：

- `A` 是 U+0041，欧元符号 `€` 是 U+20AC；
- “汉”是 U+6C49，常用汉字大多在 U+4E00 到 U+9FFF 之间；
- 笑脸表情 😀 是 U+1F600。

码点最大到 U+10FFFF，可容纳一百多万个字符，目前已收录约 15 万个。注意：Unicode 只管**编号**，至于号码怎样变成字节，还有几种不同的存法，最常用的就是 UTF-8。

## UTF-8：变长的存法

UTF-8 按码点大小用 1 到 4 个字节：

- U+0000 到 U+007F：1 字节，`0xxxxxxx`，和 ASCII 完全一样；
- U+0080 到 U+07FF：2 字节，`110xxxxx 10xxxxxx`；
- U+0800 到 U+FFFF：3 字节，`1110xxxx 10xxxxxx 10xxxxxx`；
- U+10000 到 U+10FFFF：4 字节，`11110xxx` 后跟三个 `10xxxxxx`。

把码点的二进制位从右往左依次填进 x 的位置即可。下图把“汉”编成 UTF-8：

<svg viewBox="0 0 640 270" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c04m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<text x="320" y="22" text-anchor="middle" fill="#1d2a25">把码点的 16 位拆成 4 + 6 + 6，填进三字节模板</text>
<text x="20" y="69" fill="#1d2a25">汉 = U+6C49</text>
<rect x="180" y="50" width="22" height="28" fill="#e3edf9" stroke="#1d2a25" stroke-width="1"/>
<text x="191.0" y="69" text-anchor="middle" fill="#3a7bd5">0</text>
<rect x="202" y="50" width="22" height="28" fill="#e3edf9" stroke="#1d2a25" stroke-width="1"/>
<text x="213.0" y="69" text-anchor="middle" fill="#3a7bd5">1</text>
<rect x="224" y="50" width="22" height="28" fill="#e3edf9" stroke="#1d2a25" stroke-width="1"/>
<text x="235.0" y="69" text-anchor="middle" fill="#3a7bd5">1</text>
<rect x="246" y="50" width="22" height="28" fill="#e3edf9" stroke="#1d2a25" stroke-width="1"/>
<text x="257.0" y="69" text-anchor="middle" fill="#3a7bd5">0</text>
<rect x="290" y="50" width="22" height="28" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1"/>
<text x="301.0" y="69" text-anchor="middle" fill="#d08a1d">1</text>
<rect x="312" y="50" width="22" height="28" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1"/>
<text x="323.0" y="69" text-anchor="middle" fill="#d08a1d">1</text>
<rect x="334" y="50" width="22" height="28" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1"/>
<text x="345.0" y="69" text-anchor="middle" fill="#d08a1d">0</text>
<rect x="356" y="50" width="22" height="28" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1"/>
<text x="367.0" y="69" text-anchor="middle" fill="#d08a1d">0</text>
<rect x="378" y="50" width="22" height="28" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1"/>
<text x="389.0" y="69" text-anchor="middle" fill="#d08a1d">0</text>
<rect x="400" y="50" width="22" height="28" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1"/>
<text x="411.0" y="69" text-anchor="middle" fill="#d08a1d">1</text>
<rect x="444" y="50" width="22" height="28" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1"/>
<text x="455.0" y="69" text-anchor="middle" fill="#2f8f5b">0</text>
<rect x="466" y="50" width="22" height="28" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1"/>
<text x="477.0" y="69" text-anchor="middle" fill="#2f8f5b">0</text>
<rect x="488" y="50" width="22" height="28" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1"/>
<text x="499.0" y="69" text-anchor="middle" fill="#2f8f5b">1</text>
<rect x="510" y="50" width="22" height="28" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1"/>
<text x="521.0" y="69" text-anchor="middle" fill="#2f8f5b">0</text>
<rect x="532" y="50" width="22" height="28" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1"/>
<text x="543.0" y="69" text-anchor="middle" fill="#2f8f5b">0</text>
<rect x="554" y="50" width="22" height="28" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1"/>
<text x="565.0" y="69" text-anchor="middle" fill="#2f8f5b">1</text>
<rect x="40" y="150" width="22" height="28" fill="#eeeeee" stroke="#1d2a25" stroke-width="1"/>
<text x="51.0" y="169" text-anchor="middle" fill="#1d2a25">1</text>
<rect x="62" y="150" width="22" height="28" fill="#eeeeee" stroke="#1d2a25" stroke-width="1"/>
<text x="73.0" y="169" text-anchor="middle" fill="#1d2a25">1</text>
<rect x="84" y="150" width="22" height="28" fill="#eeeeee" stroke="#1d2a25" stroke-width="1"/>
<text x="95.0" y="169" text-anchor="middle" fill="#1d2a25">1</text>
<rect x="106" y="150" width="22" height="28" fill="#eeeeee" stroke="#1d2a25" stroke-width="1"/>
<text x="117.0" y="169" text-anchor="middle" fill="#1d2a25">0</text>
<rect x="128" y="150" width="22" height="28" fill="#e3edf9" stroke="#1d2a25" stroke-width="1"/>
<text x="139.0" y="169" text-anchor="middle" fill="#3a7bd5">0</text>
<rect x="150" y="150" width="22" height="28" fill="#e3edf9" stroke="#1d2a25" stroke-width="1"/>
<text x="161.0" y="169" text-anchor="middle" fill="#3a7bd5">1</text>
<rect x="172" y="150" width="22" height="28" fill="#e3edf9" stroke="#1d2a25" stroke-width="1"/>
<text x="183.0" y="169" text-anchor="middle" fill="#3a7bd5">1</text>
<rect x="194" y="150" width="22" height="28" fill="#e3edf9" stroke="#1d2a25" stroke-width="1"/>
<text x="205.0" y="169" text-anchor="middle" fill="#3a7bd5">0</text>
<rect x="236" y="150" width="22" height="28" fill="#eeeeee" stroke="#1d2a25" stroke-width="1"/>
<text x="247.0" y="169" text-anchor="middle" fill="#1d2a25">1</text>
<rect x="258" y="150" width="22" height="28" fill="#eeeeee" stroke="#1d2a25" stroke-width="1"/>
<text x="269.0" y="169" text-anchor="middle" fill="#1d2a25">0</text>
<rect x="280" y="150" width="22" height="28" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1"/>
<text x="291.0" y="169" text-anchor="middle" fill="#d08a1d">1</text>
<rect x="302" y="150" width="22" height="28" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1"/>
<text x="313.0" y="169" text-anchor="middle" fill="#d08a1d">1</text>
<rect x="324" y="150" width="22" height="28" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1"/>
<text x="335.0" y="169" text-anchor="middle" fill="#d08a1d">0</text>
<rect x="346" y="150" width="22" height="28" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1"/>
<text x="357.0" y="169" text-anchor="middle" fill="#d08a1d">0</text>
<rect x="368" y="150" width="22" height="28" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1"/>
<text x="379.0" y="169" text-anchor="middle" fill="#d08a1d">0</text>
<rect x="390" y="150" width="22" height="28" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1"/>
<text x="401.0" y="169" text-anchor="middle" fill="#d08a1d">1</text>
<rect x="432" y="150" width="22" height="28" fill="#eeeeee" stroke="#1d2a25" stroke-width="1"/>
<text x="443.0" y="169" text-anchor="middle" fill="#1d2a25">1</text>
<rect x="454" y="150" width="22" height="28" fill="#eeeeee" stroke="#1d2a25" stroke-width="1"/>
<text x="465.0" y="169" text-anchor="middle" fill="#1d2a25">0</text>
<rect x="476" y="150" width="22" height="28" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1"/>
<text x="487.0" y="169" text-anchor="middle" fill="#2f8f5b">0</text>
<rect x="498" y="150" width="22" height="28" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1"/>
<text x="509.0" y="169" text-anchor="middle" fill="#2f8f5b">0</text>
<rect x="520" y="150" width="22" height="28" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1"/>
<text x="531.0" y="169" text-anchor="middle" fill="#2f8f5b">1</text>
<rect x="542" y="150" width="22" height="28" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1"/>
<text x="553.0" y="169" text-anchor="middle" fill="#2f8f5b">0</text>
<rect x="564" y="150" width="22" height="28" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1"/>
<text x="575.0" y="169" text-anchor="middle" fill="#2f8f5b">0</text>
<rect x="586" y="150" width="22" height="28" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1"/>
<text x="597.0" y="169" text-anchor="middle" fill="#2f8f5b">1</text>
<line x1="224" y1="82" x2="172" y2="144" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#c04m)"/>
<line x1="356" y1="82" x2="346" y2="144" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#c04m)"/>
<line x1="510" y1="82" x2="542" y2="144" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#c04m)"/>
<text x="128" y="202" text-anchor="middle" fill="#1d2a25">第 1 字节 = E6</text>
<text x="324" y="202" text-anchor="middle" fill="#1d2a25">第 2 字节 = B1</text>
<text x="520" y="202" text-anchor="middle" fill="#1d2a25">第 3 字节 = 89</text>
<text x="320" y="238" text-anchor="middle" fill="#1d2a25">灰色是固定的前缀：1110 表示“共 3 字节”，10 表示“后续字节”</text>
<text x="320" y="262" text-anchor="middle" fill="#2f8f5b">“汉”的 UTF-8 编码：E6 B1 89</text>
</svg>

这种设计很聪明：英文文本和 ASCII 一模一样；看第一个字节开头有几个 1 就知道这个字符占几个字节；后续字节都以 10 开头，从中间截断也能找到下一个字符的起点。今天绝大多数网页都用 UTF-8。

## 一个汉字占几个字节

答案取决于编码：

- **UTF-8**：常用汉字 3 个字节，生僻字（码点在 U+20000 以上的扩展区）4 个字节；
- **GBK**：2 个字节；
- **UTF-16**（Windows 和 Java 内部常用）：常用汉字 2 个字节，生僻字 4 个字节。

所以“你好abc”在 UTF-8 中是 `3+3+1+1+1 = 9` 字节，在 GBK 中是 `2+2+3 = 7` 字节。Python 里 `len("你好")` 是 2（字符数），`len("你好".encode("utf-8"))` 是 6（字节数）。

## 乱码是怎么来的

**写入和读取用了不同的编码**，就会出现乱码。“你好”的 UTF-8 字节是 `E4 BD A0 E5 A5 BD`，如果当成 GBK 每两个字节读一个字，就读出了“浣犲ソ”。

<svg viewBox="0 0 640 210" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<rect x="40" y="86" width="46" height="34" fill="#ffffff" stroke="#1d2a25" stroke-width="1.5"/>
<text x="63" y="108" text-anchor="middle" fill="#1d2a25">E4</text>
<rect x="90" y="86" width="46" height="34" fill="#ffffff" stroke="#1d2a25" stroke-width="1.5"/>
<text x="113" y="108" text-anchor="middle" fill="#1d2a25">BD</text>
<rect x="140" y="86" width="46" height="34" fill="#ffffff" stroke="#1d2a25" stroke-width="1.5"/>
<text x="163" y="108" text-anchor="middle" fill="#1d2a25">A0</text>
<rect x="190" y="86" width="46" height="34" fill="#ffffff" stroke="#1d2a25" stroke-width="1.5"/>
<text x="213" y="108" text-anchor="middle" fill="#1d2a25">E5</text>
<rect x="240" y="86" width="46" height="34" fill="#ffffff" stroke="#1d2a25" stroke-width="1.5"/>
<text x="263" y="108" text-anchor="middle" fill="#1d2a25">A5</text>
<rect x="290" y="86" width="46" height="34" fill="#ffffff" stroke="#1d2a25" stroke-width="1.5"/>
<text x="313" y="108" text-anchor="middle" fill="#1d2a25">BD</text>
<path d="M40,76 L40,68 L186,68 L186,76" fill="none" stroke="#2f8f5b" stroke-width="2"/>
<text x="113.0" y="58" text-anchor="middle" fill="#2f8f5b" font-size="16">你</text>
<path d="M190,76 L190,68 L336,68 L336,76" fill="none" stroke="#2f8f5b" stroke-width="2"/>
<text x="263.0" y="58" text-anchor="middle" fill="#2f8f5b" font-size="16">好</text>
<path d="M40,130 L40,138 L136,138 L136,130" fill="none" stroke="#d0453a" stroke-width="2"/>
<text x="88.0" y="160" text-anchor="middle" fill="#d0453a" font-size="16">浣</text>
<path d="M140,130 L140,138 L236,138 L236,130" fill="none" stroke="#d0453a" stroke-width="2"/>
<text x="188.0" y="160" text-anchor="middle" fill="#d0453a" font-size="16">犲</text>
<path d="M240,130 L240,138 L336,138 L336,130" fill="none" stroke="#d0453a" stroke-width="2"/>
<text x="288.0" y="160" text-anchor="middle" fill="#d0453a" font-size="16">ソ</text>
<text x="40" y="26" fill="#1d2a25">同样 6 个字节，两种读法：</text>
<text x="364" y="62" fill="#2f8f5b">按 UTF-8 读，每 3 字节一个字：你好</text>
<text x="364" y="158" fill="#d0453a">按 GBK 读，每 2 字节一个字：浣犲ソ</text>
<text x="320" y="196" text-anchor="middle" fill="#1d2a25">字节没变，变的只是“查哪张表”</text>
</svg>

字节本身并没有坏，换成正确的编码重新打开就能恢复。但如果某个程序遇到读不懂的字节，把它替换成了“�”（U+FFFD，UTF-8 字节是 `EF BF BD`）并保存，原来的信息就真的丢了。两个“�”的字节再被当成 GBK 读，就是著名的“锟斤拷”。

预防的办法：从头到尾统一用 UTF-8，网页写明 `<meta charset="utf-8">`，Python 打开文件时写 `encoding="utf-8"`。

## 常见错误

- 把字符数当成字节数。按字节截断字符串，可能把一个汉字切成两半。
- 把 Unicode 和 UTF-8 当成一回事：前者是编号，后者是存法。
- 以为乱码都能救回来：变成“�”或“锟斤拷”之后就救不回来了。

### 自测

1. 字母 `C` 和 `c` 的 ASCII 码各是多少？
2. “Hi你好”在 UTF-8 和 GBK 中各占几个字节？
3. 一个 UTF-8 字节以 1110 开头，说明什么？

答案：1. 67 和 99。2. UTF-8 是 `2 + 6 = 8` 字节，GBK 是 `2 + 4 = 6` 字节。3. 它是一个三字节字符的第一个字节，后面还跟着两个以 10 开头的字节。""",
        "图像和声音的数字化": """## 把照片拆成小方格

把手机里的照片放大再放大，最后会看到一个个颜色均匀的小方格，这就是**像素**。一张照片就是一张由像素排成的表格：宽多少格、高多少格，叫**分辨率**；每一格存一个代表颜色的数。

每个像素用多少位来表示颜色，叫**颜色深度**：

- 1 位：只有黑和白两种；
- 8 位灰度：`2^8 = 256` 级灰，从 0（黑）到 255（白）；
- 24 位真彩色：红、绿、蓝（RGB）三种光各用 8 位，即各 0 到 255，共 `2^24 = 16777216` 种颜色。屏幕上每个像素其实是红、绿、蓝三个小灯，按比例混合出各种颜色。

第一课见过的网页颜色 `#FF8800` 就是 R = 255、G = 136、B = 0，一种橙色。高端屏幕的 HDR 每种颜色用 10 位，共 `2^30`，约 10.7 亿种颜色。

<svg viewBox="0 0 620 280" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<rect x="40" y="30" width="26" height="26" fill="#ffffff" stroke="#9aa5a0" stroke-width="1"/>
<rect x="66" y="30" width="26" height="26" fill="#d0453a" stroke="#9aa5a0" stroke-width="1"/>
<rect x="92" y="30" width="26" height="26" fill="#d0453a" stroke="#9aa5a0" stroke-width="1"/>
<rect x="118" y="30" width="26" height="26" fill="#ffffff" stroke="#9aa5a0" stroke-width="1"/>
<rect x="144" y="30" width="26" height="26" fill="#ffffff" stroke="#9aa5a0" stroke-width="1"/>
<rect x="170" y="30" width="26" height="26" fill="#d0453a" stroke="#9aa5a0" stroke-width="1"/>
<rect x="196" y="30" width="26" height="26" fill="#d0453a" stroke="#9aa5a0" stroke-width="1"/>
<rect x="222" y="30" width="26" height="26" fill="#ffffff" stroke="#9aa5a0" stroke-width="1"/>
<rect x="40" y="56" width="26" height="26" fill="#d0453a" stroke="#9aa5a0" stroke-width="1"/>
<rect x="66" y="56" width="26" height="26" fill="#d0453a" stroke="#9aa5a0" stroke-width="1"/>
<rect x="92" y="56" width="26" height="26" fill="#d0453a" stroke="#9aa5a0" stroke-width="1"/>
<rect x="118" y="56" width="26" height="26" fill="#d0453a" stroke="#9aa5a0" stroke-width="1"/>
<rect x="144" y="56" width="26" height="26" fill="#d0453a" stroke="#9aa5a0" stroke-width="1"/>
<rect x="170" y="56" width="26" height="26" fill="#d0453a" stroke="#9aa5a0" stroke-width="1"/>
<rect x="196" y="56" width="26" height="26" fill="#d0453a" stroke="#9aa5a0" stroke-width="1"/>
<rect x="222" y="56" width="26" height="26" fill="#d0453a" stroke="#9aa5a0" stroke-width="1"/>
<rect x="40" y="82" width="26" height="26" fill="#d0453a" stroke="#9aa5a0" stroke-width="1"/>
<rect x="66" y="82" width="26" height="26" fill="#d0453a" stroke="#9aa5a0" stroke-width="1"/>
<rect x="92" y="82" width="26" height="26" fill="#d0453a" stroke="#9aa5a0" stroke-width="1"/>
<rect x="118" y="82" width="26" height="26" fill="#d0453a" stroke="#9aa5a0" stroke-width="1"/>
<rect x="144" y="82" width="26" height="26" fill="#d0453a" stroke="#9aa5a0" stroke-width="1"/>
<rect x="170" y="82" width="26" height="26" fill="#d0453a" stroke="#9aa5a0" stroke-width="1"/>
<rect x="196" y="82" width="26" height="26" fill="#d0453a" stroke="#9aa5a0" stroke-width="1"/>
<rect x="222" y="82" width="26" height="26" fill="#d0453a" stroke="#9aa5a0" stroke-width="1"/>
<rect x="40" y="108" width="26" height="26" fill="#d0453a" stroke="#9aa5a0" stroke-width="1"/>
<rect x="66" y="108" width="26" height="26" fill="#d0453a" stroke="#9aa5a0" stroke-width="1"/>
<rect x="92" y="108" width="26" height="26" fill="#d0453a" stroke="#9aa5a0" stroke-width="1"/>
<rect x="118" y="108" width="26" height="26" fill="#d0453a" stroke="#9aa5a0" stroke-width="1"/>
<rect x="144" y="108" width="26" height="26" fill="#d0453a" stroke="#9aa5a0" stroke-width="1"/>
<rect x="170" y="108" width="26" height="26" fill="#d0453a" stroke="#9aa5a0" stroke-width="1"/>
<rect x="196" y="108" width="26" height="26" fill="#d0453a" stroke="#9aa5a0" stroke-width="1"/>
<rect x="222" y="108" width="26" height="26" fill="#d0453a" stroke="#9aa5a0" stroke-width="1"/>
<rect x="40" y="134" width="26" height="26" fill="#ffffff" stroke="#9aa5a0" stroke-width="1"/>
<rect x="66" y="134" width="26" height="26" fill="#d0453a" stroke="#9aa5a0" stroke-width="1"/>
<rect x="92" y="134" width="26" height="26" fill="#d0453a" stroke="#9aa5a0" stroke-width="1"/>
<rect x="118" y="134" width="26" height="26" fill="#d0453a" stroke="#9aa5a0" stroke-width="1"/>
<rect x="144" y="134" width="26" height="26" fill="#d0453a" stroke="#9aa5a0" stroke-width="1"/>
<rect x="170" y="134" width="26" height="26" fill="#d0453a" stroke="#9aa5a0" stroke-width="1"/>
<rect x="196" y="134" width="26" height="26" fill="#d0453a" stroke="#9aa5a0" stroke-width="1"/>
<rect x="222" y="134" width="26" height="26" fill="#ffffff" stroke="#9aa5a0" stroke-width="1"/>
<rect x="40" y="160" width="26" height="26" fill="#ffffff" stroke="#9aa5a0" stroke-width="1"/>
<rect x="66" y="160" width="26" height="26" fill="#ffffff" stroke="#9aa5a0" stroke-width="1"/>
<rect x="92" y="160" width="26" height="26" fill="#d0453a" stroke="#9aa5a0" stroke-width="1"/>
<rect x="118" y="160" width="26" height="26" fill="#d0453a" stroke="#9aa5a0" stroke-width="1"/>
<rect x="144" y="160" width="26" height="26" fill="#d0453a" stroke="#9aa5a0" stroke-width="1"/>
<rect x="170" y="160" width="26" height="26" fill="#d0453a" stroke="#9aa5a0" stroke-width="1"/>
<rect x="196" y="160" width="26" height="26" fill="#ffffff" stroke="#9aa5a0" stroke-width="1"/>
<rect x="222" y="160" width="26" height="26" fill="#ffffff" stroke="#9aa5a0" stroke-width="1"/>
<rect x="40" y="186" width="26" height="26" fill="#ffffff" stroke="#9aa5a0" stroke-width="1"/>
<rect x="66" y="186" width="26" height="26" fill="#ffffff" stroke="#9aa5a0" stroke-width="1"/>
<rect x="92" y="186" width="26" height="26" fill="#ffffff" stroke="#9aa5a0" stroke-width="1"/>
<rect x="118" y="186" width="26" height="26" fill="#d0453a" stroke="#9aa5a0" stroke-width="1"/>
<rect x="144" y="186" width="26" height="26" fill="#d0453a" stroke="#9aa5a0" stroke-width="1"/>
<rect x="170" y="186" width="26" height="26" fill="#ffffff" stroke="#9aa5a0" stroke-width="1"/>
<rect x="196" y="186" width="26" height="26" fill="#ffffff" stroke="#9aa5a0" stroke-width="1"/>
<rect x="222" y="186" width="26" height="26" fill="#ffffff" stroke="#9aa5a0" stroke-width="1"/>
<rect x="40" y="212" width="26" height="26" fill="#ffffff" stroke="#9aa5a0" stroke-width="1"/>
<rect x="66" y="212" width="26" height="26" fill="#ffffff" stroke="#9aa5a0" stroke-width="1"/>
<rect x="92" y="212" width="26" height="26" fill="#ffffff" stroke="#9aa5a0" stroke-width="1"/>
<rect x="118" y="212" width="26" height="26" fill="#ffffff" stroke="#9aa5a0" stroke-width="1"/>
<rect x="144" y="212" width="26" height="26" fill="#ffffff" stroke="#9aa5a0" stroke-width="1"/>
<rect x="170" y="212" width="26" height="26" fill="#ffffff" stroke="#9aa5a0" stroke-width="1"/>
<rect x="196" y="212" width="26" height="26" fill="#ffffff" stroke="#9aa5a0" stroke-width="1"/>
<rect x="222" y="212" width="26" height="26" fill="#ffffff" stroke="#9aa5a0" stroke-width="1"/>
<rect x="196" y="56" width="26" height="26" fill="none" stroke="#1d2a25" stroke-width="3"/>
<text x="144" y="258" text-anchor="middle" fill="#1d2a25">8 × 8 = 64 个像素</text>
<line x1="222" y1="56" x2="300" y2="50" stroke="#1d2a25" stroke-dasharray="4,3"/>
<line x1="222" y1="82" x2="300" y2="170" stroke="#1d2a25" stroke-dasharray="4,3"/>
<rect x="196" y="56" width="26" height="26" fill="#ff8800" stroke="#1d2a25" stroke-width="3"/>
<rect x="300" y="50" width="120" height="120" fill="#1d2a25"/>
<rect x="300" y="50" width="40" height="120" fill="#ff2a1a"/>
<rect x="340" y="50" width="40" height="120" fill="#2fd04f" fill-opacity="0.53"/>
<text x="400" y="114" text-anchor="middle" fill="#ffffff" font-size="13">灭</text>
<rect x="300" y="50" width="120" height="120" fill="none" stroke="#1d2a25" stroke-width="2"/>
<text x="360" y="194" text-anchor="middle" fill="#1d2a25">放大一个像素：</text>
<text x="360" y="214" text-anchor="middle" fill="#1d2a25">红、绿、蓝三个小灯</text>
<text x="440" y="70" fill="#d0453a">R = 255</text>
<text x="440" y="96" fill="#2f8f5b">G = 136</text>
<text x="440" y="122" fill="#3a7bd5">B = 0</text>
<text x="440" y="152" fill="#1d2a25">混合得到</text>
<rect x="510" y="136" width="60" height="26" fill="#ff8800" stroke="#1d2a25"/>
<text x="540" y="186" text-anchor="middle" fill="#1d2a25">#FF8800</text>
<text x="420" y="268" text-anchor="middle" fill="#1d2a25">每种颜色 8 位，每个像素共 24 位 = 3 字节</text>
</svg>

不压缩的图像大小 = `宽 × 高 × 每像素位数 ÷ 8` 字节。一帧 4K 画面（3840 × 2160，24 位）就是 `3840 × 2160 × 3 = 24883200` 字节，约 23.7 MiB；每秒 60 帧，每秒就要约 1.4 GiB。不压缩是存不下、也传不动的。

## 把声音切成一个个数

声音是空气压力的振动，麦克风把它变成一条连续起伏的电压曲线。数字化分两步：

1. **采样**：每隔固定的时间量一次电压。每秒量多少次叫**采样率**，单位赫兹（Hz）。
2. **量化**：把量到的值四舍五入到有限的等级，再用二进制存下来。用多少位叫**位深**，16 位就有 `2^16 = 65536` 个等级。

<svg viewBox="0 0 640 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<line x1="80" y1="250.0" x2="600" y2="250.0" stroke="#d8dcd9" stroke-width="1"/>
<text x="72" y="255.0" text-anchor="end" fill="#1d2a25" font-size="13">000</text>
<line x1="80" y1="221.4" x2="600" y2="221.4" stroke="#d8dcd9" stroke-width="1"/>
<text x="72" y="226.4" text-anchor="end" fill="#1d2a25" font-size="13">001</text>
<line x1="80" y1="192.9" x2="600" y2="192.9" stroke="#d8dcd9" stroke-width="1"/>
<text x="72" y="197.9" text-anchor="end" fill="#1d2a25" font-size="13">010</text>
<line x1="80" y1="164.3" x2="600" y2="164.3" stroke="#d8dcd9" stroke-width="1"/>
<text x="72" y="169.3" text-anchor="end" fill="#1d2a25" font-size="13">011</text>
<line x1="80" y1="135.7" x2="600" y2="135.7" stroke="#d8dcd9" stroke-width="1"/>
<text x="72" y="140.7" text-anchor="end" fill="#1d2a25" font-size="13">100</text>
<line x1="80" y1="107.1" x2="600" y2="107.1" stroke="#d8dcd9" stroke-width="1"/>
<text x="72" y="112.1" text-anchor="end" fill="#1d2a25" font-size="13">101</text>
<line x1="80" y1="78.6" x2="600" y2="78.6" stroke="#d8dcd9" stroke-width="1"/>
<text x="72" y="83.6" text-anchor="end" fill="#1d2a25" font-size="13">110</text>
<line x1="80" y1="50.0" x2="600" y2="50.0" stroke="#d8dcd9" stroke-width="1"/>
<text x="72" y="55.0" text-anchor="end" fill="#1d2a25" font-size="13">111</text>
<line x1="80" y1="40" x2="80" y2="262" stroke="#1d2a25" stroke-width="1.5"/>
<polyline points="80,150.0 84,142.8 88,135.6 92,128.4 96,121.4 100,114.5 104,107.9 108,101.4 112,95.2 116,89.3 120,83.7 124,78.4 128,73.6 132,69.1 136,65.1 140,61.5 144,58.3 148,55.7 152,53.5 156,51.9 160,50.7 164,50.1 168,50.0 172,50.5 176,51.4 180,52.9 184,54.9 188,57.4 192,60.4 196,63.8 200,67.7 204,72.0 208,76.8 212,81.9 216,87.4 220,93.2 224,99.3 228,105.7 232,112.3 236,119.1 240,126.1 244,133.2 248,140.3 252,147.6 256,154.8 260,162.1 264,169.2 268,176.3 272,183.2 276,189.9 280,196.5 284,202.8 288,208.8 292,214.5 296,219.9 300,224.9 304,229.5 308,233.6 312,237.4 316,240.7 320,243.5 324,245.8 328,247.6 332,249.0 336,249.7 340,250.0 344,249.7 348,249.0 352,247.6 356,245.8 360,243.5 364,240.7 368,237.4 372,233.6 376,229.5 380,224.9 384,219.9 388,214.5 392,208.8 396,202.8 400,196.5 404,189.9 408,183.2 412,176.3 416,169.2 420,162.1 424,154.8 428,147.6 432,140.3 436,133.2 440,126.1 444,119.1 448,112.3 452,105.7 456,99.3 460,93.2 464,87.4 468,81.9 472,76.8 476,72.0 480,67.7 484,63.8 488,60.4 492,57.4 496,54.9 500,52.9 504,51.4 508,50.5 512,50.0 516,50.1 520,50.7 524,51.9 528,53.5 532,55.7 536,58.3 540,61.5 544,65.1 548,69.1 552,73.6 556,78.4 560,83.7 564,89.3 568,95.2 572,101.4 576,107.9 580,114.5 584,121.4 588,128.4 592,135.6 596,142.8 600,150.0" fill="none" stroke="#3a7bd5" stroke-width="2"/>
<polyline points="80,135.7 110,135.7 110,107.1 140,107.1 140,50.0 170,50.0 170,50.0 200,50.0 200,78.6 230,78.6 230,107.1 260,107.1 260,164.3 290,164.3 290,221.4 320,221.4 320,250.0 350,250.0 350,250.0 380,250.0 380,221.4 410,221.4 410,192.9 440,192.9 440,135.7 470,135.7 470,78.6 500,78.6 500,50.0 530,50.0 530,50.0 560,50.0 560,78.6 590,78.6 590,135.7" fill="none" stroke="#d08a1d" stroke-width="2.5"/>
<circle cx="80" cy="150.0" r="3.5" fill="#1d2a25"/>
<circle cx="110" cy="98.3" r="3.5" fill="#1d2a25"/>
<circle cx="140" cy="61.5" r="3.5" fill="#1d2a25"/>
<circle cx="170" cy="50.2" r="3.5" fill="#1d2a25"/>
<circle cx="200" cy="67.7" r="3.5" fill="#1d2a25"/>
<circle cx="230" cy="109.0" r="3.5" fill="#1d2a25"/>
<circle cx="260" cy="162.1" r="3.5" fill="#1d2a25"/>
<circle cx="290" cy="211.7" r="3.5" fill="#1d2a25"/>
<circle cx="320" cy="243.5" r="3.5" fill="#1d2a25"/>
<circle cx="350" cy="248.4" r="3.5" fill="#1d2a25"/>
<circle cx="380" cy="224.9" r="3.5" fill="#1d2a25"/>
<circle cx="410" cy="179.8" r="3.5" fill="#1d2a25"/>
<circle cx="440" cy="126.1" r="3.5" fill="#1d2a25"/>
<circle cx="470" cy="79.3" r="3.5" fill="#1d2a25"/>
<circle cx="500" cy="52.9" r="3.5" fill="#1d2a25"/>
<circle cx="530" cy="54.5" r="3.5" fill="#1d2a25"/>
<circle cx="560" cy="83.7" r="3.5" fill="#1d2a25"/>
<circle cx="590" cy="132.0" r="3.5" fill="#1d2a25"/>
<path d="M110,272 L110,280 L140,280 L140,272" fill="none" stroke="#1d2a25"/>
<text x="148" y="285" fill="#1d2a25">采样间隔 = 1 ÷ 采样率</text>
<text x="80" y="24" fill="#3a7bd5">蓝：原来连续的声音</text>
<text x="250" y="24" fill="#1d2a25">黑点：采样</text>
<text x="360" y="24" fill="#d08a1d">橙：量化后（3 位，只有 8 级）</text>
</svg>

**采样率要多高？**有一条定理：采样率必须**大于**声音最高频率的 2 倍，才能把原来的波形完整还原。人耳能听到约 20 Hz 到 20000 Hz，所以 CD 选了 44100 Hz，略高于 `2 × 20000`。电话只需要听清说话，用 8000 Hz 就够了，能还原 4000 Hz 以下的声音，所以电话里的声音发闷。

**位深要多少？**位数越多，四舍五入造成的误差（听起来像沙沙的底噪）越小。每多 1 位，等级翻倍，噪声大约降低 6 分贝；16 位约有 96 分贝的动态范围，足够听音乐了。

**码率** = 采样率 × 位深 × 声道数，单位是“位每秒”（bps）。CD 是 `44100 × 16 × 2 = 1411200` bps，约 1411 kbps。

## 压缩：去掉多余的，或去掉听不出、看不出的

**无损压缩**：利用重复和规律，解压后一位不差。

- 行程编码：一行像素“白白白白白黑黑白”记作“5 白 2 黑 1 白”；
- 常见的字符给短编码、少见的给长编码，就像莫尔斯电码里最常用的 E 只是一个点。

ZIP、PNG、FLAC 都是无损的，一般能压到原来的一半左右，具体看内容有多少规律。

**有损压缩**：利用人的感官弱点，丢掉察觉不到的信息，解压后和原来不完全一样，但压得多得多。

- JPEG：人眼对亮度敏感、对颜色细节不敏感，就把颜色存得粗一些，再舍弃细微的纹理，常能压到十分之一；
- MP3、AAC：响声旁边的弱声音会被“盖住”，就不存它；128 kbps 的 MP3 约是 CD 的十一分之一；
- 视频：相邻两帧大部分相同，只存“哪里变了、往哪里移动了”。

## 常见错误

- 把小图放大并不会多出细节，只是把像素复制得更大或猜着补出来。
- JPEG 每编辑保存一次就有损一次，反复保存会越来越糊；需要反复修改的图应存 PNG 之类的无损格式。
- 码率单位是位每秒，算文件大小时别忘了除以 8。
- 采样率并非越高越好：超过最高频率 2 倍以上后，再提高对人耳几乎没有帮助。

### 自测

1. 一张 800 × 600 的 8 位灰度图，不压缩占多少字节？
2. 电话语音（8000 Hz、8 位、单声道）每秒多少字节？
3. 要录下最高 10000 Hz 的声音，采样率至少要多高？

答案：1. `800 × 600 × 1 = 480000` 字节，约 469 KiB。2. 8000 字节，即 64 kbps。3. 要大于 20000 Hz。""",
        "晶体管当开关": """## 用电来按开关

墙上的电灯开关，是你的手在控制电路的通断。如果有一种开关，不用手按，而是用**另一根导线上的电压**来控制，那么一个开关的输出就能去控制下一个开关，一级接一级，电路自己就能“做决定”。

**晶体管**就是这样的开关。它没有会动的零件，每秒能开关几十亿次，而且可以做得极小：一块手机芯片上有上百亿个。前几课说的 0 和 1，在电路里就是靠晶体管的通和断来产生、传递的。

## MOS 晶体管：电压控制的开关

今天芯片里用的是 **MOS 晶体管**，它有三个端子：

- **栅极**：控制端，相当于开关的按钮；
- **源极**和**漏极**：开关的两头，导通时电流从一头流到另一头。

栅极和下面的通道之间隔着一层极薄的绝缘层，几乎没有电流流进栅极。所以一个晶体管的输出可以同时去控制很多个晶体管的栅极。

晶体管分两种，脾气正好相反：

- **N 型**：栅极接高电压（1）时导通，接低电压（0）时断开。像一个“按下才通”的按钮。
- **P 型**：栅极接 0 时导通，接 1 时断开。像一个“按下反而断”的按钮。画图时在它的栅极上加一个小圆圈表示“相反”。

## 两个晶体管：反相器

把一个 P 型管放在上面，一头接**电源**（代表 1）；一个 N 型管放在下面，一头接**地**（代表 0）；两管的另一头接在一起作为输出 Y，两个栅极也接在一起作为输入 A。

- A = 0：P 管导通、N 管断开，Y 被接到电源上，Y = 1。
- A = 1：P 管断开、N 管导通，Y 被接到地上，Y = 0。

输出总是输入的反面，所以叫**反相器**，也叫**非门**。

<svg viewBox="0 0 640 370" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<line x1="40" y1="50" x2="250" y2="50" stroke="#d0453a" stroke-width="3"/>
<line x1="40" y1="290" x2="250" y2="290" stroke="#1d2a25" stroke-width="3"/>
<line x1="330" y1="50" x2="610" y2="50" stroke="#d0453a" stroke-width="3"/>
<line x1="330" y1="290" x2="610" y2="290" stroke="#1d2a25" stroke-width="3"/>
<text x="40" y="40" fill="#d0453a">电源（1）</text>
<text x="40" y="310" fill="#1d2a25">地（0）</text>
<text x="330" y="40" fill="#d0453a">电源（1）</text>
<text x="330" y="310" fill="#1d2a25">地（0）</text>
<line x1="150" y1="98" x2="136" y2="98" stroke="#1d2a25" stroke-width="2"/>
<line x1="150" y1="122" x2="136" y2="122" stroke="#1d2a25" stroke-width="2"/>
<line x1="136" y1="94" x2="136" y2="126" stroke="#1d2a25" stroke-width="3"/>
<line x1="130" y1="96" x2="130" y2="124" stroke="#3a7bd5" stroke-width="3"/>
<circle cx="125" cy="110" r="4.5" fill="#ffffff" stroke="#3a7bd5" stroke-width="2"/>
<line x1="120" y1="110" x2="102" y2="110" stroke="#1d2a25" stroke-width="2"/>
<text x="158" y="115" fill="#3a7bd5" font-weight="bold">P</text>
<line x1="150" y1="218" x2="136" y2="218" stroke="#1d2a25" stroke-width="2"/>
<line x1="150" y1="242" x2="136" y2="242" stroke="#1d2a25" stroke-width="2"/>
<line x1="136" y1="214" x2="136" y2="246" stroke="#1d2a25" stroke-width="3"/>
<line x1="130" y1="216" x2="130" y2="244" stroke="#d0453a" stroke-width="3"/>
<line x1="130" y1="230" x2="102" y2="230" stroke="#1d2a25" stroke-width="2"/>
<text x="158" y="235" fill="#d0453a" font-weight="bold">N</text>
<polyline points="150,50 150,98" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="150,122 150,218" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="150,242 150,290" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="102,110 80,110 80,230 102,230" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="50,170 80,170" fill="none" stroke="#1d2a25" stroke-width="2"/>
<circle cx="80" cy="170" r="4" fill="#1d2a25"/>
<text x="44" y="175" text-anchor="end" fill="#1d2a25" font-weight="bold">A</text>
<polyline points="150,170 220,170" fill="none" stroke="#1d2a25" stroke-width="2"/>
<circle cx="150" cy="170" r="4" fill="#1d2a25"/>
<text x="228" y="175" fill="#1d2a25" font-weight="bold">Y</text>
<text x="145" y="22" text-anchor="middle" fill="#1d2a25">反相器（2 个管）</text>
<line x1="420" y1="98" x2="406" y2="98" stroke="#1d2a25" stroke-width="2"/>
<line x1="420" y1="122" x2="406" y2="122" stroke="#1d2a25" stroke-width="2"/>
<line x1="406" y1="94" x2="406" y2="126" stroke="#1d2a25" stroke-width="3"/>
<line x1="400" y1="96" x2="400" y2="124" stroke="#3a7bd5" stroke-width="3"/>
<circle cx="395" cy="110" r="4.5" fill="#ffffff" stroke="#3a7bd5" stroke-width="2"/>
<line x1="390" y1="110" x2="372" y2="110" stroke="#1d2a25" stroke-width="2"/>
<text x="428" y="115" fill="#3a7bd5" font-weight="bold">P</text>
<text x="366" y="115" text-anchor="end" fill="#1d2a25">A</text>
<line x1="540" y1="98" x2="526" y2="98" stroke="#1d2a25" stroke-width="2"/>
<line x1="540" y1="122" x2="526" y2="122" stroke="#1d2a25" stroke-width="2"/>
<line x1="526" y1="94" x2="526" y2="126" stroke="#1d2a25" stroke-width="3"/>
<line x1="520" y1="96" x2="520" y2="124" stroke="#3a7bd5" stroke-width="3"/>
<circle cx="515" cy="110" r="4.5" fill="#ffffff" stroke="#3a7bd5" stroke-width="2"/>
<line x1="510" y1="110" x2="492" y2="110" stroke="#1d2a25" stroke-width="2"/>
<text x="548" y="115" fill="#3a7bd5" font-weight="bold">P</text>
<text x="486" y="115" text-anchor="end" fill="#1d2a25">B</text>
<line x1="480" y1="188" x2="466" y2="188" stroke="#1d2a25" stroke-width="2"/>
<line x1="480" y1="212" x2="466" y2="212" stroke="#1d2a25" stroke-width="2"/>
<line x1="466" y1="184" x2="466" y2="216" stroke="#1d2a25" stroke-width="3"/>
<line x1="460" y1="186" x2="460" y2="214" stroke="#d0453a" stroke-width="3"/>
<line x1="460" y1="200" x2="432" y2="200" stroke="#1d2a25" stroke-width="2"/>
<text x="488" y="205" fill="#d0453a" font-weight="bold">N</text>
<text x="426" y="205" text-anchor="end" fill="#1d2a25">A</text>
<line x1="480" y1="238" x2="466" y2="238" stroke="#1d2a25" stroke-width="2"/>
<line x1="480" y1="262" x2="466" y2="262" stroke="#1d2a25" stroke-width="2"/>
<line x1="466" y1="234" x2="466" y2="266" stroke="#1d2a25" stroke-width="3"/>
<line x1="460" y1="236" x2="460" y2="264" stroke="#d0453a" stroke-width="3"/>
<line x1="460" y1="250" x2="432" y2="250" stroke="#1d2a25" stroke-width="2"/>
<text x="488" y="255" fill="#d0453a" font-weight="bold">N</text>
<text x="426" y="255" text-anchor="end" fill="#1d2a25">B</text>
<polyline points="420,50 420,98" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="540,50 540,98" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="420,122 420,155 540,155 540,122" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="480,155 480,188" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="480,212 480,238" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="480,262 480,290" fill="none" stroke="#1d2a25" stroke-width="2"/>
<circle cx="480" cy="155" r="4" fill="#1d2a25"/>
<polyline points="540,155 600,155" fill="none" stroke="#1d2a25" stroke-width="2"/>
<circle cx="540" cy="155" r="4" fill="#1d2a25"/>
<text x="606" y="160" fill="#1d2a25" font-weight="bold">Y</text>
<text x="470" y="22" text-anchor="middle" fill="#1d2a25">与非门（4 个管）</text>
<text x="20" y="340" fill="#1d2a25">A = 0：P 通，Y = 1</text>
<text x="20" y="362" fill="#1d2a25">A = 1：N 通，Y = 0</text>
<text x="300" y="340" fill="#3a7bd5">上：两个 P 并联，有一个输入为 0 就 Y = 1</text>
<text x="300" y="362" fill="#d0453a">下：两个 N 串联，A、B 都为 1 才 Y = 0</text>
</svg>

注意：任何时候，上下两个管子**恰好一个通、一个断**，电源和地之间从不直接接通。这种 P、N 互相配合的做法叫 **CMOS**（互补 MOS），它在不翻转时几乎不耗电，这正是今天的芯片能装下上百亿个晶体管而不被烧掉的原因。

## 四个晶体管：与非门

再加一个输入 B，就有了上图右边的电路：

- 上面两个 **P 型管并联**：只要 A、B 中**有一个是 0**，对应的 P 管就导通，把 Y 拉到 1。
- 下面两个 **N 型管串联**：必须 A、B **都是 1**，两个 N 管都导通，Y 才被接到地，变成 0。

两组正好互补：输入都为 1 时 Y = 0，其余情况 Y = 1。这是“与”的反面，叫**与非门**（NAND）。把上下的串、并联方式对调，就得到**或非门**。下面的例题会逐个输入组合检查哪些管子导通。

为什么偏偏是与非门，而不是更直观的“与门”？因为 CMOS 电路天然会把信号反一下：最省事的门是非门和与非门。要做与门，得在与非门后面再接一个反相器，共 6 个晶体管。

## 速度和发热

晶体管翻转一次，要给后面那些栅极充电或放电，这需要时间，今天大约是几个皮秒（1 皮秒 = 10^-12 秒）。每次充放电都会把电能变成热，芯片翻转时的功耗大约正比于 `C × V^2 × f`：C 是要充放电的电容，V 是电源电压，f 是翻转的频率。所以降低电压最有效，这也是芯片的工作电压从早年的 5 伏降到今天 1 伏左右的原因；而手机跑大型游戏时，频率高、翻转多，就会发烫。

## 常见错误

- 把 P 型和 N 型的规则记反。记法：N 型“高通”，P 型“低通”，P 型的栅极画了小圆圈。
- 以为输出的 1 是晶体管“产生”的。其实是导通的 P 管把输出接到了电源上，晶体管只负责接通或断开。
- 只画下半部分的 N 管。没有上拉的 P 管，输出在 N 管断开时就悬空了，既不是 0 也不是 1。

### 自测

1. N 型晶体管的栅极接 0 时，它导通还是断开？
2. 反相器输入为 1 时，哪个管子导通？输出是多少？
3. 与非门下面的两个 N 型管为什么要串联？

答案：1. 断开。2. N 型管导通，输出被接到地，为 0。3. 串联时两个都导通才能接通，所以只有 A、B 都为 1 时输出才是 0。""",
        "逻辑门与布尔代数": """## 生活里的“且”“或”“非”

楼道里的声控灯：**天黑**而且**有声音**，灯才亮。汽车仪表盘：**任何一扇**车门没关好，警示灯就亮。冰箱里的灯：门**不是**关着的，灯就亮。楼梯上下各有一个开关控制同一盏灯，**两个开关状态不同**时灯亮，任意拨一个都能改变灯的状态。

这四种情况分别就是与、或、非、异或。上一课用晶体管搭出了非门和与非门，这一课把它们抽象成**逻辑门**，不再关心里面的晶体管，只看输入和输出的关系。

## 四种基本的门

用 1 表示“真”，0 表示“假”。本课的写法：`A·B` 表示与，`A+B` 表示或，`¬A` 表示非，`A⊕B` 表示异或。

- **与**（AND）：全部输入为 1，输出才为 1。
- **或**（OR）：至少一个输入为 1，输出就为 1。
- **非**（NOT）：输出与输入相反。
- **异或**（XOR）：两个输入**不同**时输出 1，相同时输出 0。

把所有输入组合和对应的输出列成表，叫**真值表**。两个输入共有 `2^2 = 4` 种组合：

| A | B | A·B | A+B | A⊕B | ¬A |
|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 | 1 | 1 |
| 1 | 0 | 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 1 | 0 | 0 |

n 个输入的真值表有 `2^n` 行。画电路图时，每种门有固定的形状：

<svg viewBox="0 0 640 170" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<path d="M60,50 L85.0,50 A20.0,20.0 0 0 1 85.0,90 L60,90 Z" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<polyline points="40,60 60,60" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="40,80 60,80" fill="none" stroke="#1d2a25" stroke-width="2"/>
<text x="36" y="65" text-anchor="end" fill="#1d2a25">A</text>
<text x="36" y="85" text-anchor="end" fill="#1d2a25">B</text>
<polyline points="105,70 160,70" fill="none" stroke="#1d2a25" stroke-width="2"/>
<text x="100" y="130" text-anchor="middle" font-weight="bold" fill="#1d2a25">与 AND</text>
<text x="100" y="152" text-anchor="middle" fill="#3a7bd5">A·B</text>
<path d="M215,50 Q230.2,70.0 215,90 Q249.72,90 271.0,70.0 Q249.72,50 215,50 Z" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<polyline points="195,60 219,60" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="195,80 219,80" fill="none" stroke="#1d2a25" stroke-width="2"/>
<text x="191" y="65" text-anchor="end" fill="#1d2a25">A</text>
<text x="191" y="85" text-anchor="end" fill="#1d2a25">B</text>
<polyline points="271,70 315,70" fill="none" stroke="#1d2a25" stroke-width="2"/>
<text x="255" y="130" text-anchor="middle" font-weight="bold" fill="#1d2a25">或 OR</text>
<text x="255" y="152" text-anchor="middle" fill="#3a7bd5">A+B</text>
<path d="M372,55 L402,70.0 L372,85 Z" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<circle cx="407" cy="70.0" r="5" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<polyline points="350,70 372,70" fill="none" stroke="#1d2a25" stroke-width="2"/>
<text x="346" y="75" text-anchor="end" fill="#1d2a25">A</text>
<polyline points="412,70 470,70" fill="none" stroke="#1d2a25" stroke-width="2"/>
<text x="410" y="130" text-anchor="middle" font-weight="bold" fill="#1d2a25">非 NOT</text>
<text x="410" y="152" text-anchor="middle" fill="#3a7bd5">¬A</text>
<path d="M529,50 Q544.2,70.0 529,90 Q563.72,90 585.0,70.0 Q563.72,50 529,50 Z" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<path d="M521,50 Q536.2,70.0 521,90" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="505,60 525,60" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="505,80 525,80" fill="none" stroke="#1d2a25" stroke-width="2"/>
<text x="501" y="65" text-anchor="end" fill="#1d2a25">A</text>
<text x="501" y="85" text-anchor="end" fill="#1d2a25">B</text>
<polyline points="585,70 625,70" fill="none" stroke="#1d2a25" stroke-width="2"/>
<text x="565" y="130" text-anchor="middle" font-weight="bold" fill="#1d2a25">异或 XOR</text>
<text x="565" y="152" text-anchor="middle" fill="#3a7bd5">A⊕B</text>
<text x="320" y="26" text-anchor="middle" fill="#1d2a25">四种基本逻辑门的符号（左边是输入，右边是输出）</text>
</svg>

## 布尔代数：给 0 和 1 列算式

19 世纪数学家布尔把“真假推理”写成了代数，今天叫**布尔代数**。几条常用规则：

- `A·1 = A`，`A·0 = 0`，`A+0 = A`，`A+1 = 1`
- `A·A = A`，`A+A = A`
- `A·¬A = 0`，`A+¬A = 1`，`¬¬A = A`
- 分配律：`A·(B+C) = A·B + A·C`

注意 `1 + 1 = 1`：这里的 + 是“或”，不是算术加法。运算顺序是先非、再与、后或。

## 德摩根定律

两条最有用的化简规则：

- `¬(A·B) = ¬A + ¬B`
- `¬(A+B) = ¬A · ¬B`

口诀：**整体取反，等于各自取反，再把与、或对调**。用话说：“不是（又下雨又刮风）”就等于“不下雨，或者不刮风”。你可以把四种输入代进去，用真值表验证。

用它来化简 `F = ¬(¬A·¬B) · ¬(A·B)`：

1. 第一项：`¬(¬A·¬B) = ¬¬A + ¬¬B = A + B`。
2. 第二项：`¬(A·B) = ¬A + ¬B`。
3. 相乘展开：`(A+B)·(¬A+¬B) = A·¬A + A·¬B + B·¬A + B·¬B`，其中 `A·¬A` 和 `B·¬B` 都是 0。
4. 结果：`F = A·¬B + ¬A·B`。

这正是异或：恰好一个输入为 1 时输出 1。化简后，电路用的门更少、更快。

## 只用与非门就能搭出一切

与非门（NAND）是“与”再取反：只有两个输入都为 1 时输出 0。用它可以做出：

- **非门**：两个输入接在一起，`¬(A·A) = ¬A`。
- **与门**：与非门后面再接一个当非门用的与非门。
- **或门**：先把 A、B 各自取反，再送进与非门：`¬(¬A·¬B) = A + B`，这一步用的正是德摩根定律。

<svg viewBox="0 0 620 220" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<path d="M200,30 L225.0,30 A20.0,20.0 0 0 1 225.0,70 L200,70 Z" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<circle cx="250" cy="50.0" r="5" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<path d="M200,130 L225.0,130 A20.0,20.0 0 0 1 225.0,170 L200,170 Z" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<circle cx="250" cy="150.0" r="5" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<path d="M380,80 L405.0,80 A20.0,20.0 0 0 1 405.0,120 L380,120 Z" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<circle cx="430" cy="100.0" r="5" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<polyline points="60,50 150,50" fill="none" stroke="#1d2a25" stroke-width="2"/>
<circle cx="150" cy="50" r="3.5" fill="#1d2a25"/>
<polyline points="150,50 150,40 200,40" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="150,50 150,60 200,60" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="60,170 150,170" fill="none" stroke="#1d2a25" stroke-width="2"/>
<circle cx="150" cy="170" r="3.5" fill="#1d2a25"/>
<polyline points="150,170 150,140 200,140" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="150,170 150,160 200,160" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="255,50 330,50 330,90 380,90" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="255,150 330,150 330,110 380,110" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="435,100 520,100" fill="none" stroke="#1d2a25" stroke-width="2"/>
<text x="52" y="55" text-anchor="end" font-weight="bold" fill="#1d2a25">A</text>
<text x="52" y="175" text-anchor="end" font-weight="bold" fill="#1d2a25">B</text>
<text x="300" y="40" fill="#3a7bd5">¬A</text>
<text x="300" y="168" fill="#3a7bd5">¬B</text>
<text x="528" y="105" font-weight="bold" fill="#2f8f5b">A+B</text>
<text x="310" y="210" text-anchor="middle" fill="#1d2a25">Y = ¬(¬A · ¬B) = A + B（德摩根定律）</text>
</svg>

而**任何**真值表都能只用与、或、非写出来：把输出为 1 的每一行写成一个“与”项，再把它们“或”起来。比如异或只在 01 和 10 两行输出 1，就写成 `¬A·B + A·¬B`。既然与、或、非都能用与非门搭，那么**一切逻辑电路都可以只用与非门搭出来**。或非门也有同样的本事。工厂只要把一种门做得又小又好，就能拼出任何电路。

## 常见错误

- 把 `¬(A·B)` 写成 `¬A·¬B`：取反时忘了把与换成或。
- 把或和异或混为一谈：两个输入都为 1 时，或输出 1，异或输出 0。
- 把布尔代数的 + 当算术加法，写出 `1 + 1 = 2`。

### 自测

1. A = 1，B = 0 时，`A·B`、`A+B`、`A⊕B` 各是多少？
2. 用德摩根定律化简 `¬(¬A + B)`。
3. 只用与非门搭一个或门，需要几个？

答案：1. 0、1、1。2. `¬¬A · ¬B = A·¬B`。3. 3 个：两个当非门用，一个做最后的与非。""",
        "加法器": """## 从列竖式说起

小学列竖式做加法：从最右边一列开始，每列把两个数字和右边送来的进位加起来，写下一位，再把进位送到左边一列。每一列做的事情都一样。

二进制加法也是这样，只是规则更少：

- `0 + 0 = 0`，`0 + 1 = 1`
- `1 + 1 = 10`：写 0，进 1
- `1 + 1 + 1 = 11`：写 1，进 1

只要造出“一列”的电路，再复制若干份连起来，就能做任意位数的加法。

## 半加器

先不管右边来的进位，只把两个一位数 A、B 相加，输出**和** S 与**进位** C：

| A | B | C | S |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 0 |

对照上一课的真值表一眼就能认出：S 一列正是异或，C 一列正是与。所以：

- `S = A ⊕ B`
- `C = A · B`

一个异或门加一个与门，就是**半加器**。“半”是因为它没有接收进位的输入，只能用在最低位。

## 全加器

中间的每一列都有三个输入：A、B 和右边来的进位 Cin。输出和 S 与送往左边的进位 Cout。规律是：

- **S**：三个输入中 1 的个数是奇数时为 1，即 `S = A ⊕ B ⊕ Cin`；
- **Cout**：三个输入中至少有两个 1 时为 1，即 `Cout = A·B + Cin·(A ⊕ B)`。

搭法很直观：先用一个半加器算 A + B，再用第二个半加器把结果和 Cin 相加，两个半加器只要有一个产生了进位，Cout 就是 1，所以用一个或门把两个进位合起来。

<svg viewBox="0 0 640 280" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<rect x="96" y="32" width="128" height="118" fill="none" stroke="#3a7bd5" stroke-dasharray="5,4"/>
<rect x="290" y="32" width="134" height="118" fill="none" stroke="#3a7bd5" stroke-dasharray="5,4"/>
<path d="M150,45 Q163.68,63.0 150,81 Q181.248,81 200.4,63.0 Q181.248,45 150,45 Z" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<path d="M142,45 Q155.68,63.0 142,81" fill="none" stroke="#1d2a25" stroke-width="2"/>
<path d="M150,100 L173.0,100 A18.0,18.0 0 0 1 173.0,136 L150,136 Z" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<path d="M350,45 Q363.68,63.0 350,81 Q381.248,81 400.4,63.0 Q381.248,45 350,45 Z" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<path d="M342,45 Q355.68,63.0 342,81" fill="none" stroke="#1d2a25" stroke-width="2"/>
<path d="M350,100 L373.0,100 A18.0,18.0 0 0 1 373.0,136 L350,136 Z" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<path d="M470,140 Q485.2,160.0 470,180 Q504.72,180 526.0,160.0 Q504.72,140 470,140 Z" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<polyline points="40,54 145.6,54" fill="none" stroke="#1d2a25" stroke-width="2"/>
<circle cx="115" cy="54" r="3.5" fill="#1d2a25"/>
<polyline points="115,54 115,109 150,109" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="40,72 145.6,72" fill="none" stroke="#1d2a25" stroke-width="2"/>
<circle cx="128" cy="72" r="3.5" fill="#1d2a25"/>
<polyline points="128,72 128,127 150,127" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="200.4,63 300,63 300,54 345.6,54" fill="none" stroke="#1d2a25" stroke-width="2"/>
<circle cx="300" cy="54" r="3.5" fill="#1d2a25"/>
<polyline points="300,54 300,109 350,109" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="322,18 322,127 350,127" fill="none" stroke="#1d2a25" stroke-width="2"/>
<circle cx="322" cy="72" r="3.5" fill="#1d2a25"/>
<polyline points="322,72 345.6,72" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="400.4,63 600,63" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="391,118 440,118 440,150 474,150" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="191,118 250,118 250,240 455,240 455,170 474,170" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="526,160 600,160" fill="none" stroke="#1d2a25" stroke-width="2"/>
<text x="32" y="59" text-anchor="end" font-weight="bold" fill="#1d2a25">A</text>
<text x="32" y="77" text-anchor="end" font-weight="bold" fill="#1d2a25">B</text>
<text x="330" y="22" font-weight="bold" fill="#1d2a25">Cin</text>
<text x="252" y="57" fill="#3a7bd5">A⊕B</text>
<text x="606" y="68" font-weight="bold" fill="#1d2a25">S</text>
<text x="606" y="165" font-weight="bold" fill="#1d2a25">Cout</text>
<text x="258" y="232" fill="#d08a1d">进位 1</text>
<text x="446" y="110" fill="#d08a1d">进位 2</text>
<text x="160" y="170" text-anchor="middle" fill="#3a7bd5">半加器 1</text>
<text x="357" y="170" text-anchor="middle" fill="#3a7bd5">半加器 2</text>
<text x="320" y="268" text-anchor="middle" fill="#1d2a25">S = A⊕B⊕Cin　　Cout = A·B + Cin·(A⊕B)</text>
</svg>

## 串起来做多位加法

把 4 个全加器排成一排，每一位的 Cout 接到左边一位的 Cin，最低位的 Cin 接 0，就是一个 4 位加法器。进位像波浪一样从右往左传，所以叫**行波进位加法器**。

算 `0111 + 0101`（7 + 5）：

1. 第 0 位：1 + 1 + 0 = 10，写 0，进 1；
2. 第 1 位：1 + 0 + 1 = 10，写 0，进 1；
3. 第 2 位：1 + 1 + 1 = 11，写 1，进 1；
4. 第 3 位：0 + 0 + 1 = 1，写 1，进 0。

结果 1100 = 12，正确。最左边的 Cout 如果是 1，说明结果超出了 4 位，就是第二课讲过的无符号溢出。

<svg viewBox="0 0 640 250" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c08m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d08a1d"/></marker><marker id="c08k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="70" y="90" width="90" height="56" rx="6" fill="#e3edf9" stroke="#1d2a25" stroke-width="2"/>
<text x="115" y="124" text-anchor="middle" fill="#1d2a25">全加器</text>
<line x1="95" y1="58" x2="95" y2="88" stroke="#1d2a25" stroke-width="2" marker-end="url(#c08k)"/>
<line x1="135" y1="58" x2="135" y2="88" stroke="#1d2a25" stroke-width="2" marker-end="url(#c08k)"/>
<text x="95" y="50" text-anchor="middle" fill="#1d2a25">A3=0</text>
<text x="135" y="32" text-anchor="middle" fill="#1d2a25">B3=0</text>
<line x1="115" y1="146" x2="115" y2="176" stroke="#1d2a25" stroke-width="2" marker-end="url(#c08k)"/>
<text x="115" y="196" text-anchor="middle" font-weight="bold" fill="#2f8f5b">S3=1</text>
<line x1="200" y1="118" x2="162" y2="118" stroke="#d08a1d" stroke-width="2.5" marker-end="url(#c08m)"/>
<text x="181" y="110" text-anchor="middle" font-weight="bold" fill="#d08a1d">1</text>
<rect x="200" y="90" width="90" height="56" rx="6" fill="#e3edf9" stroke="#1d2a25" stroke-width="2"/>
<text x="245" y="124" text-anchor="middle" fill="#1d2a25">全加器</text>
<line x1="225" y1="58" x2="225" y2="88" stroke="#1d2a25" stroke-width="2" marker-end="url(#c08k)"/>
<line x1="265" y1="58" x2="265" y2="88" stroke="#1d2a25" stroke-width="2" marker-end="url(#c08k)"/>
<text x="225" y="50" text-anchor="middle" fill="#1d2a25">A2=1</text>
<text x="265" y="32" text-anchor="middle" fill="#1d2a25">B2=1</text>
<line x1="245" y1="146" x2="245" y2="176" stroke="#1d2a25" stroke-width="2" marker-end="url(#c08k)"/>
<text x="245" y="196" text-anchor="middle" font-weight="bold" fill="#2f8f5b">S2=1</text>
<line x1="330" y1="118" x2="292" y2="118" stroke="#d08a1d" stroke-width="2.5" marker-end="url(#c08m)"/>
<text x="311" y="110" text-anchor="middle" font-weight="bold" fill="#d08a1d">1</text>
<rect x="330" y="90" width="90" height="56" rx="6" fill="#e3edf9" stroke="#1d2a25" stroke-width="2"/>
<text x="375" y="124" text-anchor="middle" fill="#1d2a25">全加器</text>
<line x1="355" y1="58" x2="355" y2="88" stroke="#1d2a25" stroke-width="2" marker-end="url(#c08k)"/>
<line x1="395" y1="58" x2="395" y2="88" stroke="#1d2a25" stroke-width="2" marker-end="url(#c08k)"/>
<text x="355" y="50" text-anchor="middle" fill="#1d2a25">A1=1</text>
<text x="395" y="32" text-anchor="middle" fill="#1d2a25">B1=0</text>
<line x1="375" y1="146" x2="375" y2="176" stroke="#1d2a25" stroke-width="2" marker-end="url(#c08k)"/>
<text x="375" y="196" text-anchor="middle" font-weight="bold" fill="#2f8f5b">S1=0</text>
<line x1="460" y1="118" x2="422" y2="118" stroke="#d08a1d" stroke-width="2.5" marker-end="url(#c08m)"/>
<text x="441" y="110" text-anchor="middle" font-weight="bold" fill="#d08a1d">1</text>
<rect x="460" y="90" width="90" height="56" rx="6" fill="#e3edf9" stroke="#1d2a25" stroke-width="2"/>
<text x="505" y="124" text-anchor="middle" fill="#1d2a25">全加器</text>
<line x1="485" y1="58" x2="485" y2="88" stroke="#1d2a25" stroke-width="2" marker-end="url(#c08k)"/>
<line x1="525" y1="58" x2="525" y2="88" stroke="#1d2a25" stroke-width="2" marker-end="url(#c08k)"/>
<text x="485" y="50" text-anchor="middle" fill="#1d2a25">A0=1</text>
<text x="525" y="32" text-anchor="middle" fill="#1d2a25">B0=1</text>
<line x1="505" y1="146" x2="505" y2="176" stroke="#1d2a25" stroke-width="2" marker-end="url(#c08k)"/>
<text x="505" y="196" text-anchor="middle" font-weight="bold" fill="#2f8f5b">S0=0</text>
<line x1="590" y1="118" x2="552" y2="118" stroke="#d08a1d" stroke-width="2.5" marker-end="url(#c08m)"/>
<text x="571" y="110" text-anchor="middle" font-weight="bold" fill="#d08a1d">0</text>
<line x1="70" y1="118" x2="22" y2="118" stroke="#d08a1d" stroke-width="2.5" marker-end="url(#c08m)"/>
<text x="44" y="110" text-anchor="middle" font-weight="bold" fill="#d08a1d">0</text>
<text x="20" y="140" font-size="13" fill="#d08a1d">最高位进位</text>
<text x="320" y="236" text-anchor="middle" fill="#1d2a25">0111 + 0101 = 1100（7 + 5 = 12），橙色是一位位往左传的进位</text>
</svg>

## 进位为什么拖慢速度

每个门从输入变化到输出稳定，都要一点时间，叫**门延迟**。第 3 位要算出正确的和，必须等第 2 位的进位；第 2 位又要等第 1 位……最坏的情况，比如 `0111 + 0001`，进位要从最低位一路传到最高位。位数翻倍，等待时间也翻倍，64 位加法器比 32 位的慢一倍。处理器的时钟必须等最慢的这条路走完，所以进位链直接限制了主频。

解决办法是**超前进位**：不等进位一位位传过来，而是直接从输入算出每一位的进位。对每一位定义两个信号：

- **产生** `g = A·B`：这一位自己就会产生进位；
- **传递** `p = A ⊕ B`：这一位会把右边来的进位传下去。

于是 `C1 = g0 + p0·C0`，`C2 = g1 + p1·g0 + p1·p0·C0`……每个进位都只依赖原始输入，可以同时算出来，只需几级门。代价是门多了很多，所以实际的处理器把位分组，组内超前、组间再超前，在速度和电路面积之间取平衡。

## 常见错误

- 每一位都用半加器：除最低位外，都必须用能接收进位的全加器。
- 把和写成 `A + B`（或）：两个 1 相加时和位是 0，必须用异或。
- 丢掉最高位的进位却不检查：结果可能已经溢出。

### 自测

1. 半加器输入 A = 1、B = 1 时，S 和 C 各是多少？
2. 全加器输入 A = 1、B = 0、Cin = 1 时，S 和 Cout 各是多少？
3. 用 4 位加法器算 `1001 + 1000`，得到什么？

答案：1. S = 0，C = 1。2. 有两个 1，所以 S = 0、Cout = 1。3. 9 + 8 = 17，4 位只剩 0001，最高位的进位输出为 1，发生了溢出。""",
        "选择器、译码器与运算器": """## 道岔和楼层按钮

火车站的道岔：几条轨道汇到一处，扳动道岔，决定**哪一条**轨道上的车能开过去。电梯里按下“3”，只有 3 楼那一盏指示灯亮，其他都灭。

这两件事在处理器里天天发生：从几个数据里**挑一个**，叫选择器；把一个编号变成**某一根线亮起来**，叫译码器。有了它们，就能把加法器和各种门组合成会做多种运算的运算器。

## 多路选择器

**2 选 1 选择器**有两个数据输入 D0、D1，一个选择输入 S，一个输出 Y：S = 0 时 Y = D0，S = 1 时 Y = D1。写成布尔式：

`Y = ¬S·D0 + S·D1`

S = 0 时第二项为 0，第一项等于 D0；S = 1 时反过来。只需一个非门、两个与门、一个或门。

**4 选 1** 有 D0 到 D3 四个数据输入，用两根选择线 S1S0 组成的二进制数指明选哪一个：S1S0 = 10 时选 D2。一般地，**k 根选择线能从 `2^k` 个输入里选一个**。

要在两个 8 位数之间选，就把 8 个 2 选 1 选择器并排放，共用同一根 S。

## 译码器

**译码器**把 n 位的编号变成 `2^n` 根输出线，**恰好有一根是 1**，就是编号对应的那一根。2 线-4 线译码器：

- `Y0 = ¬A1·¬A0`
- `Y1 = ¬A1·A0`
- `Y2 = A1·¬A0`
- `Y3 = A1·A0`

输入 A1A0 = 10 时只有 Y2 = 1。内存用它从地址找到要读写的那一行；处理器用它从指令的编号找到要做的那种操作。选择器内部其实就是一个译码器：译码器选出一根线，用与门只放行对应的数据，再用或门汇到一起。

<svg viewBox="0 0 620 280" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<text x="115" y="24" text-anchor="middle" font-weight="bold" fill="#1d2a25">4 选 1 选择器</text>
<text x="420" y="24" text-anchor="middle" font-weight="bold" fill="#1d2a25">2 线-4 线译码器</text>
<polygon points="80,40 150,70 150,190 80,220" fill="#e3edf9" stroke="#1d2a25" stroke-width="2"/>
<polyline points="40,70 80,70" fill="none" stroke="#1d2a25" stroke-width="2"/>
<text x="34" y="75" text-anchor="end" fill="#1d2a25">D0</text>
<polyline points="40,110 80,110" fill="none" stroke="#1d2a25" stroke-width="2"/>
<text x="34" y="115" text-anchor="end" fill="#1d2a25">D1</text>
<polyline points="40,150 80,150" fill="none" stroke="#2f8f5b" stroke-width="2.5"/>
<text x="34" y="155" text-anchor="end" font-weight="bold" fill="#2f8f5b">D2</text>
<polyline points="40,190 80,190" fill="none" stroke="#1d2a25" stroke-width="2"/>
<text x="34" y="195" text-anchor="end" fill="#1d2a25">D3</text>
<polyline points="80,150 115,150 115,130 150,130" fill="none" stroke="#2f8f5b" stroke-width="2"/>
<line x1="80" y1="150" x2="150" y2="130" stroke="none"/>
<polyline points="150,130 200,130" fill="none" stroke="#2f8f5b" stroke-width="2.5"/>
<text x="206" y="135" font-weight="bold" fill="#2f8f5b">Y = D2</text>
<polyline points="100,211.4 100,245" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="130,198.6 130,245" fill="none" stroke="#1d2a25" stroke-width="2"/>
<text x="100" y="262" text-anchor="middle" fill="#1d2a25">S1=1</text>
<text x="140" y="262" fill="#1d2a25">S0=0</text>
<rect x="370" y="50" width="100" height="170" rx="4" fill="#e3edf9" stroke="#1d2a25" stroke-width="2"/>
<text x="420" y="140" text-anchor="middle" fill="#1d2a25">译码</text>
<polyline points="320,100 370,100" fill="none" stroke="#1d2a25" stroke-width="2"/>
<text x="312" y="105" text-anchor="end" fill="#1d2a25">A1=1</text>
<polyline points="320,170 370,170" fill="none" stroke="#1d2a25" stroke-width="2"/>
<text x="312" y="175" text-anchor="end" fill="#1d2a25">A0=0</text>
<polyline points="470,70 530,70" fill="none" stroke="#1d2a25" stroke-width="2"/>
<text x="538" y="75" fill="#1d2a25">Y0 = 0</text>
<polyline points="470,110 530,110" fill="none" stroke="#1d2a25" stroke-width="2"/>
<text x="538" y="115" fill="#1d2a25">Y1 = 0</text>
<polyline points="470,150 530,150" fill="none" stroke="#2f8f5b" stroke-width="2.5"/>
<text x="538" y="155" font-weight="bold" fill="#2f8f5b">Y2 = 1</text>
<polyline points="470,190 530,190" fill="none" stroke="#1d2a25" stroke-width="2"/>
<text x="538" y="195" fill="#1d2a25">Y3 = 0</text>
<text x="420" y="256" text-anchor="middle" fill="#1d2a25">输入 10（即 2），只有 Y2 为 1</text>
</svg>

## 算术逻辑单元

处理器里做计算的部件叫**算术逻辑单元**（ALU，也叫运算器）。它的思路出奇地简单：**几种运算同时都算出来，再用选择器挑一个结果**。

以支持加、减、与、或的 4 位运算器为例：

- **与、或**：4 个与门、4 个或门，每一位各自算。
- **加**：上一课的 4 位加法器。
- **减**：第二课说过，`A - B = A + (¬B) + 1`。不必另造减法器：B 的每一位先经过一个异或门，异或门的另一个输入接控制信号“减”。`B ⊕ 0 = B`，`B ⊕ 1 = ¬B`；同时把“减”也接到加法器最低位的进位输入 Cin，正好补上那个 +1。一个加法器，加减两用。
- **选择器**：两位操作码选结果，比如 00 加、01 减、10 与、11 或。

<svg viewBox="0 0 640 360" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c09k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="110" y="155" width="100" height="40" rx="6" fill="#fbf0dd" stroke="#1d2a25" stroke-width="2"/>
<text x="160" y="180" text-anchor="middle" fill="#1d2a25">B ⊕ 减</text>
<rect x="250" y="100" width="110" height="85" rx="6" fill="#e3edf9" stroke="#1d2a25" stroke-width="2"/>
<text x="305" y="147.5" text-anchor="middle" fill="#1d2a25">加法器</text>
<rect x="250" y="230" width="110" height="34" rx="6" fill="#e3edf9" stroke="#1d2a25" stroke-width="2"/>
<text x="305" y="252" text-anchor="middle" fill="#1d2a25">A 与 B（逐位）</text>
<rect x="250" y="280" width="110" height="34" rx="6" fill="#e3edf9" stroke="#1d2a25" stroke-width="2"/>
<text x="305" y="302" text-anchor="middle" fill="#1d2a25">A 或 B（逐位）</text>
<polyline points="40,125 246,125" fill="none" stroke="#1d2a25" stroke-width="2"/>
<line x1="200" y1="125" x2="248" y2="125" stroke="#1d2a25" stroke-width="2" marker-end="url(#c09k)"/>
<text x="32" y="130" text-anchor="end" font-weight="bold" fill="#1d2a25">A</text>
<polyline points="40,175 108,175" fill="none" stroke="#1d2a25" stroke-width="2"/>
<text x="32" y="180" text-anchor="end" font-weight="bold" fill="#1d2a25">B</text>
<line x1="210" y1="175" x2="248" y2="165" stroke="#1d2a25" stroke-width="2" marker-end="url(#c09k)"/>
<polyline points="40,212 305,212" fill="none" stroke="#d0453a" stroke-width="2"/>
<polyline points="305,212 305,187" fill="none" stroke="#d0453a" stroke-width="2"/>
<polyline points="160,212 160,197" fill="none" stroke="#d0453a" stroke-width="2"/>
<circle cx="160" cy="212" r="3.5" fill="#d0453a"/>
<text x="32" y="217" text-anchor="end" font-weight="bold" fill="#d0453a">减</text>
<text x="312" y="205" fill="#d0453a">Cin</text>
<polygon points="450,90 500,115 500,295 450,320" fill="#e3f1e8" stroke="#1d2a25" stroke-width="2"/>
<polyline points="360,142 450,142" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="360,247 450,247" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="360,297 450,297" fill="none" stroke="#1d2a25" stroke-width="2"/>
<text x="405" y="135" text-anchor="middle" font-size="13" fill="#1d2a25">00、01</text>
<text x="405" y="240" text-anchor="middle" font-size="13" fill="#1d2a25">10</text>
<text x="405" y="290" text-anchor="middle" font-size="13" fill="#1d2a25">11</text>
<polyline points="475,307.5 475,330" fill="none" stroke="#1d2a25" stroke-width="2"/>
<text x="475" y="350" text-anchor="middle" fill="#1d2a25">操作码（2 位）选结果</text>
<line x1="500" y1="205" x2="580" y2="205" stroke="#1d2a25" stroke-width="2.5" marker-end="url(#c09k)"/>
<text x="586" y="210" font-weight="bold" fill="#1d2a25">Y</text>
<text x="510" y="245" font-size="13" fill="#1d2a25">标志位：零、负、</text>
<text x="510" y="265" font-size="13" fill="#1d2a25">进位、溢出</text>
<text x="40" y="262" font-size="13" fill="#d0453a">减 = 1 时：</text>
<text x="40" y="282" font-size="13" fill="#d0453a">B 取反且 Cin = 1，</text>
<text x="40" y="302" font-size="13" fill="#d0453a">算的就是 A - B</text>
<text x="320" y="62" text-anchor="middle" font-weight="bold" fill="#1d2a25">运算器：几种运算同时算，选择器挑一个</text>
</svg>

举例：A = 0101（5），B = 0010（2）。

- 加：0101 + 0010 = 0111（7）。
- 减：B 取反得 1101，`0101 + 1101 + 1 = 1 0011`，丢掉进位得 0011（3）。
- 与：0000。或：0111。

运算器旁边通常还输出几个**标志位**：结果是否为零、是否为负（最高位）、有没有进位、有没有溢出。比较 A 和 B 是否相等，就是做一次 `A - B`，看“零”标志是不是 1。上面的“与”运算结果是 0000，零标志就会是 1。

## 常见错误

- 以为 8 选 1 需要 8 根选择线：只要 3 根，因为 `2^3 = 8`。
- 把译码器和选择器混淆：译码器是“编号变成一根线”，选择器是“编号决定放哪个数据过去”。
- 做减法只把 B 取反，忘了让 Cin = 1，结果会少 1。
- 以为运算器只算被选中的那种运算：所有运算电路一直都在算，选择器只决定让谁的结果出去。

### 自测

1. 8 选 1 选择器需要几根选择线？
2. 2 线-4 线译码器输入 A1A0 = 11 时，哪根输出为 1？
3. 4 位运算器做 `0111 - 0010`，加法器的两个数和 Cin 各是什么？结果是多少？

答案：1. 3 根。2. Y3。3. 0111、1101、Cin = 1，`0111 + 1101 + 1 = 1 0101`，结果 0101（5）。""",
        "锁存器与触发器": """## 门铃和电灯开关

门铃按钮，按住才响，一松手就停；电灯开关，拨一下，灯就一直亮着，直到你再拨回去。前面几课搭的电路都像门铃：输出只由**此刻**的输入决定，输入一变，输出跟着变，这叫**组合电路**。

可是计算机要记住数据、记住算到哪一步了，就需要像电灯开关那样“拨了就保持”的电路。秘诀只有一条：**把输出接回输入**。

## 两个非门首尾相接

把两个非门接成一个圈：第一个的输出接第二个的输入，第二个的输出再接回第一个的输入。

- 如果第一个输出 Q = 1，第二个输出就是 0，0 送回第一个，第一个输出 1，正好保持 Q = 1。
- 如果 Q = 0，同样的道理，它会一直保持 0。

这个圈有两个稳定状态，停在哪一个就一直待在那里，这就是 **1 位的记忆**。只是它没有办法从外面改写。

## SR 锁存器：能写进去的记忆

把两个非门换成两个**或非门**，各多出一个输入，分别叫 S（置位）和 R（复位）：

- S = 1、R = 0：Q 变成 1；
- S = 0、R = 1：Q 变成 0；
- S = 0、R = 0：**保持原来的值**，这就是记忆；
- S = 1、R = 1：两个输出都被压成 0，松开后结果说不准，规定不许这样用。

验证第一行：S = 1 使下面的或非门输出 `¬Q = 0`；上面的或非门输入是 R = 0 和 0，输出 Q = 1。之后即使 S 回到 0，Q = 1 也会通过交叉的反馈线自己维持住。

<svg viewBox="0 0 640 240" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<path d="M250,50 Q265.2,70.0 250,90 Q284.72,90 306.0,70.0 Q284.72,50 250,50 Z" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<circle cx="311.0" cy="70.0" r="5" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<path d="M250,150 Q265.2,170.0 250,190 Q284.72,190 306.0,170.0 Q284.72,150 250,150 Z" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<circle cx="311.0" cy="170.0" r="5" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<polyline points="90,60 254,60" fill="none" stroke="#1d2a25" stroke-width="2"/>
<text x="84" y="65" text-anchor="end" fill="#1d2a25">R（复位）</text>
<polyline points="90,180 254,180" fill="none" stroke="#1d2a25" stroke-width="2"/>
<text x="84" y="185" text-anchor="end" fill="#1d2a25">S（置位）</text>
<polyline points="316,70 400,70" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="316,170 400,170" fill="none" stroke="#1d2a25" stroke-width="2"/>
<text x="406" y="75" font-weight="bold" fill="#1d2a25">Q</text>
<text x="406" y="175" font-weight="bold" fill="#1d2a25">¬Q</text>
<circle cx="360" cy="70" r="3.5" fill="#d08a1d"/>
<circle cx="360" cy="170" r="3.5" fill="#d08a1d"/>
<polyline points="360,70 360,105 230,135 230,160 254,160" fill="none" stroke="#d08a1d" stroke-width="2.5"/>
<polyline points="360,170 360,135 230,105 230,80 254,80" fill="none" stroke="#d08a1d" stroke-width="2.5"/>
<text x="380" y="124" font-size="13" fill="#d08a1d">输出接回输入</text>
<text x="490" y="60" text-anchor="middle" font-weight="bold" fill="#1d2a25">S</text>
<text x="530" y="60" text-anchor="middle" font-weight="bold" fill="#1d2a25">R</text>
<text x="580" y="60" text-anchor="middle" font-weight="bold" fill="#1d2a25">Q</text>
<text x="490" y="90" text-anchor="middle" fill="#1d2a25">1</text>
<text x="530" y="90" text-anchor="middle" fill="#1d2a25">0</text>
<text x="580" y="90" text-anchor="middle" fill="#1d2a25">1</text>
<text x="490" y="120" text-anchor="middle" fill="#1d2a25">0</text>
<text x="530" y="120" text-anchor="middle" fill="#1d2a25">1</text>
<text x="580" y="120" text-anchor="middle" fill="#1d2a25">0</text>
<text x="490" y="150" text-anchor="middle" fill="#1d2a25">0</text>
<text x="530" y="150" text-anchor="middle" fill="#1d2a25">0</text>
<text x="580" y="150" text-anchor="middle" fill="#2f8f5b">保持</text>
<text x="490" y="180" text-anchor="middle" fill="#1d2a25">1</text>
<text x="530" y="180" text-anchor="middle" fill="#1d2a25">1</text>
<text x="580" y="180" text-anchor="middle" fill="#d0453a">禁止</text>
<line x1="470" y1="68" x2="615" y2="68" stroke="#1d2a25"/>
<text x="170" y="228" text-anchor="middle" font-weight="bold" fill="#1d2a25">两个或非门交叉相接</text>
</svg>

## D 锁存器

为了避免“禁止”的情况，只留一个数据输入 D，再加一个使能输入 E，令 `S = D·E`，`R = ¬D·E`：

- E = 1：Q 跟着 D 变，像一扇打开的门，叫“透明”；
- E = 0：S、R 都是 0，Q 保持不变。

它的问题也出在“透明”上。设想 Q 经过一个加 1 电路再送回 D：E = 1 期间，加了 1 的结果马上又流回来再加 1，绕着圈一直加，最后停在几就看 E 打开了多久，完全不可控。

## 时钟和边沿触发器

解决办法是引入**时钟**：一个按固定频率在 0 和 1 之间来回跳的方波信号。3 GHz 的时钟每秒跳 30 亿次，一个周期是 `1 ÷ (3 × 10^9) ≈ 0.33` 纳秒。

**D 触发器**只在时钟从 0 变到 1 的那一瞬间（**上升沿**）把 D 的值抄进 Q，其余时间无论 D 怎么变，Q 都不动。它用两个 D 锁存器前后相接做成：时钟为 0 时前一个打开、后一个关着；时钟变成 1 的瞬间，前一个关门锁住 D，后一个开门把它送到 Q。前后两扇门从不同时打开，所以数据每个周期只前进一步。

<svg viewBox="0 0 640 270" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<line x1="180" y1="20" x2="180" y2="240" stroke="#9aa5a0" stroke-dasharray="3,4"/>
<line x1="260" y1="20" x2="260" y2="240" stroke="#9aa5a0" stroke-dasharray="3,4"/>
<line x1="340" y1="20" x2="340" y2="240" stroke="#9aa5a0" stroke-dasharray="3,4"/>
<line x1="420" y1="20" x2="420" y2="240" stroke="#9aa5a0" stroke-dasharray="3,4"/>
<line x1="500" y1="20" x2="500" y2="240" stroke="#9aa5a0" stroke-dasharray="3,4"/>
<line x1="580" y1="20" x2="580" y2="240" stroke="#9aa5a0" stroke-dasharray="3,4"/>
<text x="12" y="62" fill="#1d2a25">时钟</text>
<polyline points="140,70 180,70 180,44 220,44 220,70 260,70 260,44 300,44 300,70 340,70 340,44 380,44 380,70 420,70 420,44 460,44 460,70 500,70 500,44 540,44 540,70 580,70 580,44 620,44 620,70" fill="none" stroke="#1d2a25" stroke-width="2.5"/>
<text x="12" y="117" fill="#3a7bd5">输入 D</text>
<polyline points="140,125 205,125 205,99 245,99 245,125 290,125 290,99 370,99 370,125 400,125 400,99 455,99 455,125 560,125 560,99 620,99" fill="none" stroke="#3a7bd5" stroke-width="2.5"/>
<text x="12" y="172" fill="#d08a1d">D 锁存器的 Q</text>
<polyline points="140,180 205,180 205,154 260,154 260,180 290,180 290,154 370,154 370,180 420,180 420,154 455,154 455,180 580,180 580,154 620,154" fill="none" stroke="#d08a1d" stroke-width="2.5"/>
<text x="12" y="227" fill="#2f8f5b">D 触发器的 Q</text>
<polyline points="140,235 340,235 340,209 500,209 500,235 580,235 580,209 620,209" fill="none" stroke="#2f8f5b" stroke-width="2.5"/>
<text x="380" y="262" text-anchor="middle" font-size="13" fill="#1d2a25">虚线：上升沿。触发器只在虚线处更新</text>
</svg>

图中锁存器在时钟为 1 的整段时间里都跟着 D 变，触发器只在每个上升沿“拍一张照”。

这就是时钟边沿的作用：**全电路的触发器在同一瞬间更新**，像队伍听着“一、二、一”的口令一起迈步。两个上升沿之间，组合电路慢慢算出下一步的值，只要在下一个上升沿到来前算完、信号稳定下来就行。所以时钟周期必须长于最慢那条组合电路的延迟，比如前面说的进位链。超频超过了头，电路来不及算完，就会出错死机。

## 常见错误

- 把锁存器和触发器混为一谈：锁存器看电平（E 为 1 的整段时间都透明），触发器看边沿（只在一瞬间采样）。
- 以为 D 一变，触发器的 Q 马上变：要等到下一个上升沿。
- 让 SR 锁存器的 S 和 R 同时为 1。

### 自测

1. 或非门 SR 锁存器中，S = 0、R = 0 时 Q 是多少？
2. 时钟频率 2 GHz，一个周期多长？
3. 一个上升沿触发的 D 触发器，在两个上升沿之间 D 变了三次，Q 变几次？

答案：1. 保持原来的值。2. `1 ÷ (2 × 10^9) = 0.5` 纳秒。3. 一次也不变，要等下一个上升沿才把那时的 D 抄进来。""",
        "寄存器与计数器": """## 一排小格子

上一课的 D 触发器能记住 1 位。要记住一个 8 位的数，就把 8 个触发器排成一排，**共用同一个时钟**：每到上升沿，8 位同时抄进新值，其余时间一起保持。这样一排触发器就叫**寄存器**，它是处理器里最快的存储，处理器手边的那几十个数就放在寄存器里。

## 写使能：想写才写

大多数时候，寄存器应该保持原值，只有被要求时才写入。做法是在每个触发器的 D 前面放一个上一课学过的 2 选 1 选择器：

- **写使能** = 1：选择器选新数据，下一个上升沿写入；
- **写使能** = 0：选择器选触发器自己的输出 Q，上升沿时抄进去的还是原值，相当于不变。

这样，时钟可以一直跳，而寄存器只在需要时才更新。

## 计数器

把寄存器的输出接到一个“加 1”电路（就是加法器，另一个加数固定为 1），再把结果接回寄存器的输入，就成了**计数器**：每来一个上升沿，数值加 1。

这里不会出现上一课说的“绕着圈一直加”，因为触发器只在边沿那一瞬间采样，加 1 的结果要等到下一个边沿才写进去。

<svg viewBox="0 0 640 290" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c11k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker><marker id="c11o" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d08a1d"/></marker></defs>
<rect x="80" y="40" width="240" height="44" rx="6" fill="#fbf0dd" stroke="#1d2a25" stroke-width="2"/>
<text x="200" y="67" text-anchor="middle" fill="#1d2a25">加 1 电路</text>
<rect x="80" y="160" width="60" height="50" fill="#e3edf9" stroke="#1d2a25" stroke-width="2"/>
<text x="110" y="192" text-anchor="middle" font-size="18" fill="#1d2a25">0</text>
<text x="110" y="154" text-anchor="middle" font-size="13" fill="#1d2a25">Q3</text>
<line x1="110" y1="84" x2="110" y2="134" stroke="#d08a1d" stroke-width="2" marker-end="url(#c11o)"/>
<line x1="110" y1="246" x2="110" y2="210" stroke="#1d2a25" stroke-width="1.5"/>
<polygon points="104,210 116,210 110,200" fill="none" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="140" y="160" width="60" height="50" fill="#e3edf9" stroke="#1d2a25" stroke-width="2"/>
<text x="170" y="192" text-anchor="middle" font-size="18" fill="#1d2a25">1</text>
<text x="170" y="154" text-anchor="middle" font-size="13" fill="#1d2a25">Q2</text>
<line x1="170" y1="84" x2="170" y2="134" stroke="#d08a1d" stroke-width="2" marker-end="url(#c11o)"/>
<line x1="170" y1="246" x2="170" y2="210" stroke="#1d2a25" stroke-width="1.5"/>
<polygon points="164,210 176,210 170,200" fill="none" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="200" y="160" width="60" height="50" fill="#e3edf9" stroke="#1d2a25" stroke-width="2"/>
<text x="230" y="192" text-anchor="middle" font-size="18" fill="#1d2a25">1</text>
<text x="230" y="154" text-anchor="middle" font-size="13" fill="#1d2a25">Q1</text>
<line x1="230" y1="84" x2="230" y2="134" stroke="#d08a1d" stroke-width="2" marker-end="url(#c11o)"/>
<line x1="230" y1="246" x2="230" y2="210" stroke="#1d2a25" stroke-width="1.5"/>
<polygon points="224,210 236,210 230,200" fill="none" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="260" y="160" width="60" height="50" fill="#e3edf9" stroke="#1d2a25" stroke-width="2"/>
<text x="290" y="192" text-anchor="middle" font-size="18" fill="#1d2a25">0</text>
<text x="290" y="154" text-anchor="middle" font-size="13" fill="#1d2a25">Q0</text>
<line x1="290" y1="84" x2="290" y2="134" stroke="#d08a1d" stroke-width="2" marker-end="url(#c11o)"/>
<line x1="290" y1="246" x2="290" y2="210" stroke="#1d2a25" stroke-width="1.5"/>
<polygon points="284,210 296,210 290,200" fill="none" stroke="#1d2a25" stroke-width="1.5"/>
<polyline points="50,246 290,246" fill="none" stroke="#1d2a25" stroke-width="2"/>
<text x="44" y="251" text-anchor="end" font-size="13" fill="#1d2a25">时钟</text>
<polyline points="320,185 360,185 360,62 326,62" fill="none" stroke="#3a7bd5" stroke-width="3"/>
<line x1="340" y1="62" x2="324" y2="62" stroke="#3a7bd5" stroke-width="3" marker-end="url(#c11k)"/>
<text x="368" y="128" fill="#3a7bd5">Q</text>
<text x="72" y="108" text-anchor="end" font-size="13" fill="#d08a1d">D = Q + 1</text>
<text x="72" y="128" text-anchor="end" font-size="13" fill="#d08a1d">= 0111</text>
<text x="200" y="280" text-anchor="middle" fill="#1d2a25">寄存器（4 个 D 触发器）</text>
<text x="430" y="30" text-anchor="middle" font-weight="bold" fill="#1d2a25">沿</text>
<text x="530" y="30" text-anchor="middle" font-weight="bold" fill="#1d2a25">Q3 Q2 Q1 Q0</text>
<line x1="410" y1="38" x2="610" y2="38" stroke="#1d2a25"/>
<text x="430" y="58" text-anchor="middle" font-size="13" fill="#1d2a25">0</text>
<text x="490" y="58" text-anchor="middle" font-size="13" fill="#1d2a25">0</text>
<text x="517" y="58" text-anchor="middle" font-size="13" fill="#1d2a25">0</text>
<text x="544" y="58" text-anchor="middle" font-size="13" fill="#1d2a25">0</text>
<text x="571" y="58" text-anchor="middle" font-size="13" fill="#2f8f5b">0</text>
<text x="430" y="81" text-anchor="middle" font-size="13" fill="#1d2a25">1</text>
<text x="490" y="81" text-anchor="middle" font-size="13" fill="#1d2a25">0</text>
<text x="517" y="81" text-anchor="middle" font-size="13" fill="#1d2a25">0</text>
<text x="544" y="81" text-anchor="middle" font-size="13" fill="#1d2a25">0</text>
<text x="571" y="81" text-anchor="middle" font-size="13" fill="#2f8f5b">1</text>
<text x="430" y="104" text-anchor="middle" font-size="13" fill="#1d2a25">2</text>
<text x="490" y="104" text-anchor="middle" font-size="13" fill="#1d2a25">0</text>
<text x="517" y="104" text-anchor="middle" font-size="13" fill="#1d2a25">0</text>
<text x="544" y="104" text-anchor="middle" font-size="13" fill="#1d2a25">1</text>
<text x="571" y="104" text-anchor="middle" font-size="13" fill="#2f8f5b">0</text>
<text x="430" y="127" text-anchor="middle" font-size="13" fill="#1d2a25">3</text>
<text x="490" y="127" text-anchor="middle" font-size="13" fill="#1d2a25">0</text>
<text x="517" y="127" text-anchor="middle" font-size="13" fill="#1d2a25">0</text>
<text x="544" y="127" text-anchor="middle" font-size="13" fill="#1d2a25">1</text>
<text x="571" y="127" text-anchor="middle" font-size="13" fill="#2f8f5b">1</text>
<text x="430" y="150" text-anchor="middle" font-size="13" fill="#1d2a25">4</text>
<text x="490" y="150" text-anchor="middle" font-size="13" fill="#1d2a25">0</text>
<text x="517" y="150" text-anchor="middle" font-size="13" fill="#1d2a25">1</text>
<text x="544" y="150" text-anchor="middle" font-size="13" fill="#1d2a25">0</text>
<text x="571" y="150" text-anchor="middle" font-size="13" fill="#2f8f5b">0</text>
<text x="430" y="173" text-anchor="middle" font-size="13" fill="#1d2a25">5</text>
<text x="490" y="173" text-anchor="middle" font-size="13" fill="#1d2a25">0</text>
<text x="517" y="173" text-anchor="middle" font-size="13" fill="#1d2a25">1</text>
<text x="544" y="173" text-anchor="middle" font-size="13" fill="#1d2a25">0</text>
<text x="571" y="173" text-anchor="middle" font-size="13" fill="#2f8f5b">1</text>
<text x="430" y="196" text-anchor="middle" font-size="13" fill="#1d2a25">6</text>
<text x="490" y="196" text-anchor="middle" font-size="13" fill="#1d2a25">0</text>
<text x="517" y="196" text-anchor="middle" font-size="13" fill="#1d2a25">1</text>
<text x="544" y="196" text-anchor="middle" font-size="13" fill="#1d2a25">1</text>
<text x="571" y="196" text-anchor="middle" font-size="13" fill="#2f8f5b">0</text>
<text x="430" y="219" text-anchor="middle" font-size="13" fill="#1d2a25">7</text>
<text x="490" y="219" text-anchor="middle" font-size="13" fill="#1d2a25">0</text>
<text x="517" y="219" text-anchor="middle" font-size="13" fill="#1d2a25">1</text>
<text x="544" y="219" text-anchor="middle" font-size="13" fill="#1d2a25">1</text>
<text x="571" y="219" text-anchor="middle" font-size="13" fill="#2f8f5b">1</text>
<text x="430" y="242" text-anchor="middle" font-size="13" fill="#1d2a25">8</text>
<text x="490" y="242" text-anchor="middle" font-size="13" fill="#1d2a25">1</text>
<text x="517" y="242" text-anchor="middle" font-size="13" fill="#1d2a25">0</text>
<text x="544" y="242" text-anchor="middle" font-size="13" fill="#1d2a25">0</text>
<text x="571" y="242" text-anchor="middle" font-size="13" fill="#2f8f5b">0</text>
<text x="430" y="265" text-anchor="middle" fill="#1d2a25">…</text>
<text x="530" y="265" text-anchor="middle" fill="#1d2a25">…</text>
</svg>

一个 4 位计数器从 0000 数到 1111（15），再来一个沿就回到 0000，这正是第二课讲的溢出“绕一圈”。看右边的表会发现：

- 最低位 Q0 每个沿翻转一次，频率是时钟的 1/2；
- Q1 每两个沿翻转一次，频率是时钟的 1/4；
- 一般地，第 k 位的频率是时钟的 `1/2^(k+1)`。

所以计数器也是**分频器**。电子表里的石英晶体每秒振动 32768 次，32768 = 2^15，经过 15 级二分频，正好得到每秒一次的“嘀嗒”。

想让计数器只数 0 到 9（比如显示一位十进制数），就用一个门检测“现在是 1001”，一旦检测到，下一个沿就让寄存器装入 0 而不是加 1。处理器里记录“下一条指令在哪里”的程序计数器，也是一个计数器。

## 移位寄存器

把每个触发器的输出接到旁边一个触发器的输入，每个上升沿，所有位就整体挪一格，这就是**移位寄存器**。

<svg viewBox="0 0 640 312" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c11b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="170" y="40" width="60" height="44" fill="#e3edf9" stroke="#1d2a25" stroke-width="2"/>
<text x="200" y="67" text-anchor="middle" font-size="13" fill="#1d2a25">D 触发器</text>
<line x1="230" y1="62" x2="248" y2="62" stroke="#1d2a25" stroke-width="2" marker-end="url(#c11b)"/>
<rect x="250" y="40" width="60" height="44" fill="#e3edf9" stroke="#1d2a25" stroke-width="2"/>
<text x="280" y="67" text-anchor="middle" font-size="13" fill="#1d2a25">D 触发器</text>
<line x1="310" y1="62" x2="328" y2="62" stroke="#1d2a25" stroke-width="2" marker-end="url(#c11b)"/>
<rect x="330" y="40" width="60" height="44" fill="#e3edf9" stroke="#1d2a25" stroke-width="2"/>
<text x="360" y="67" text-anchor="middle" font-size="13" fill="#1d2a25">D 触发器</text>
<line x1="390" y1="62" x2="408" y2="62" stroke="#1d2a25" stroke-width="2" marker-end="url(#c11b)"/>
<rect x="410" y="40" width="60" height="44" fill="#e3edf9" stroke="#1d2a25" stroke-width="2"/>
<text x="440" y="67" text-anchor="middle" font-size="13" fill="#1d2a25">D 触发器</text>
<line x1="470" y1="62" x2="488" y2="62" stroke="#1d2a25" stroke-width="2" marker-end="url(#c11b)"/>
<line x1="110" y1="62" x2="168" y2="62" stroke="#1d2a25" stroke-width="2" marker-end="url(#c11b)"/>
<text x="104" y="58" text-anchor="end" font-size="13" fill="#1d2a25">串行</text>
<text x="104" y="76" text-anchor="end" font-size="13" fill="#1d2a25">输入</text>
<text x="496" y="58" font-size="13" fill="#1d2a25">串行</text>
<text x="496" y="76" font-size="13" fill="#1d2a25">输出</text>
<text x="320" y="110" text-anchor="middle" fill="#3a7bd5">每个上升沿，所有位向右挪一格</text>
<text x="150" y="146" text-anchor="middle" font-weight="bold" fill="#1d2a25">时钟</text>
<text x="240" y="146" text-anchor="middle" font-weight="bold" fill="#1d2a25">送入</text>
<text x="405" y="146" text-anchor="middle" font-weight="bold" fill="#1d2a25">寄存器内容</text>
<line x1="110" y1="154" x2="510" y2="154" stroke="#1d2a25"/>
<text x="150" y="176" text-anchor="middle" font-size="13" fill="#1d2a25">开始</text>
<text x="240" y="176" text-anchor="middle" font-size="13" font-weight="bold" fill="#d08a1d"></text>
<text x="330" y="176" text-anchor="middle" font-size="14" fill="#1d2a25">0</text>
<text x="380" y="176" text-anchor="middle" font-size="14" fill="#1d2a25">0</text>
<text x="430" y="176" text-anchor="middle" font-size="14" fill="#1d2a25">0</text>
<text x="480" y="176" text-anchor="middle" font-size="14" fill="#1d2a25">0</text>
<text x="150" y="200" text-anchor="middle" font-size="13" fill="#1d2a25">沿 1</text>
<text x="240" y="200" text-anchor="middle" font-size="13" font-weight="bold" fill="#d08a1d">1</text>
<text x="330" y="200" text-anchor="middle" font-size="14" fill="#d08a1d">1</text>
<text x="380" y="200" text-anchor="middle" font-size="14" fill="#1d2a25">0</text>
<text x="430" y="200" text-anchor="middle" font-size="14" fill="#1d2a25">0</text>
<text x="480" y="200" text-anchor="middle" font-size="14" fill="#1d2a25">0</text>
<text x="150" y="224" text-anchor="middle" font-size="13" fill="#1d2a25">沿 2</text>
<text x="240" y="224" text-anchor="middle" font-size="13" font-weight="bold" fill="#d08a1d">1</text>
<text x="330" y="224" text-anchor="middle" font-size="14" fill="#d08a1d">1</text>
<text x="380" y="224" text-anchor="middle" font-size="14" fill="#1d2a25">1</text>
<text x="430" y="224" text-anchor="middle" font-size="14" fill="#1d2a25">0</text>
<text x="480" y="224" text-anchor="middle" font-size="14" fill="#1d2a25">0</text>
<text x="150" y="248" text-anchor="middle" font-size="13" fill="#1d2a25">沿 3</text>
<text x="240" y="248" text-anchor="middle" font-size="13" font-weight="bold" fill="#d08a1d">0</text>
<text x="330" y="248" text-anchor="middle" font-size="14" fill="#d08a1d">0</text>
<text x="380" y="248" text-anchor="middle" font-size="14" fill="#1d2a25">1</text>
<text x="430" y="248" text-anchor="middle" font-size="14" fill="#1d2a25">1</text>
<text x="480" y="248" text-anchor="middle" font-size="14" fill="#1d2a25">0</text>
<text x="150" y="272" text-anchor="middle" font-size="13" fill="#1d2a25">沿 4</text>
<text x="240" y="272" text-anchor="middle" font-size="13" font-weight="bold" fill="#d08a1d">1</text>
<text x="330" y="272" text-anchor="middle" font-size="14" fill="#d08a1d">1</text>
<text x="380" y="272" text-anchor="middle" font-size="14" fill="#1d2a25">0</text>
<text x="430" y="272" text-anchor="middle" font-size="14" fill="#1d2a25">1</text>
<text x="480" y="272" text-anchor="middle" font-size="14" fill="#1d2a25">1</text>
<text x="320" y="304" text-anchor="middle" fill="#2f8f5b">4 个时钟后，一次并行读出 1011：串行变成了并行</text>
</svg>

它有两大用处：

- **串行和并行互换**。USB、网线这类接口，数据是一位一位顺着一根线送的。接收方用移位寄存器每个时钟收一位，收满 8 位，再一次读出一个字节。发送方反过来，把一个字节装进去，一位位移出去。
- **乘以或除以 2**。二进制数整体左移一位，每一位的位权都翻倍，相当于乘 2：00000101（5）左移得 00001010（10）。右移一位相当于除以 2 并舍去余数：00001101（13）右移得 00000110（6）。

对补码表示的负数右移时，左边要补上**符号位**而不是 0，才能保持是负数：11111000（-8）右移得 11111100（-4）。这叫算术右移，补 0 的叫逻辑右移。

## 常见错误

- 以为输入一变，寄存器马上跟着变：要等到下一个上升沿，并且写使能为 1。
- 忘了计数器会溢出回到 0。
- 左移时最高位被挤出去就丢了，可能溢出；右移时最低位丢了，所以只能得到商的整数部分。
- 对负数用逻辑右移，结果会变成一个很大的正数。

### 自测

1. 一个 8 位计数器从 0 开始，经过 300 个上升沿后显示多少？
2. 8 位寄存器里是 00010110，逻辑右移一位后是多少？
3. 时钟是 1 MHz，4 位计数器最高位 Q3 的频率是多少？

答案：1. `300 - 256 = 44`，即 00101100。2. 00001011，22 变成了 11。3. `1000000 ÷ 2^4 = 62500` Hz。""",
        "状态机": """## 洗衣机是怎样一步步干活的

洗衣机的程序：进水，水满了就开始洗涤；洗够 15 分钟就排水；水排完就脱水；脱水时间到就停机。任何时刻它都处在某一个“步骤”里，并且只在某个条件满足时，才进入下一个步骤。

自动售货机、电梯、红绿灯都是这样工作的。描述这类“按步骤工作”的电路，最好的工具叫**有限状态机**，简称状态机。

## 状态机的三要素

- **状态**：电路可能处在的有限几种情况。当前状态存在寄存器里，n 个触发器最多能区分 `2^n` 个状态。
- **转移**：规则“在状态 X 下，如果条件 Y 成立，下一步就到状态 Z”。条件不成立时就留在原状态，这也是一种转移。转移只在时钟的上升沿发生。
- **输出**：每个状态下电路要做什么，比如该亮哪盏灯。

电路结构总是同一个样子：状态寄存器存着当前状态；一块组合电路根据**当前状态和输入**算出下一个状态，上升沿时写回寄存器；另一块组合电路根据当前状态算出输出。上一课的计数器就是最简单的状态机：没有输入，每个沿都转到“加 1”的状态。

<svg viewBox="0 0 640 190" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c12m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="70" y="50" width="140" height="56" rx="6" fill="#fbf0dd" stroke="#1d2a25" stroke-width="2"/>
<text x="140" y="83" text-anchor="middle" fill="#1d2a25">下一状态逻辑</text>
<rect x="260" y="50" width="140" height="56" rx="6" fill="#e3edf9" stroke="#1d2a25" stroke-width="2"/>
<text x="330" y="83" text-anchor="middle" fill="#1d2a25">状态寄存器</text>
<rect x="450" y="50" width="120" height="56" rx="6" fill="#e3f1e8" stroke="#1d2a25" stroke-width="2"/>
<text x="510" y="83" text-anchor="middle" fill="#1d2a25">输出逻辑</text>
<line x1="20" y1="78" x2="68" y2="78" stroke="#1d2a25" stroke-width="2" marker-end="url(#c12m)"/>
<text x="22" y="70" font-size="13" fill="#1d2a25">输入</text>
<line x1="210" y1="78" x2="258" y2="78" stroke="#1d2a25" stroke-width="2" marker-end="url(#c12m)"/>
<line x1="400" y1="78" x2="448" y2="78" stroke="#1d2a25" stroke-width="2" marker-end="url(#c12m)"/>
<line x1="570" y1="78" x2="618" y2="78" stroke="#1d2a25" stroke-width="2" marker-end="url(#c12m)"/>
<text x="586" y="70" font-size="13" fill="#1d2a25">输出</text>
<polyline points="425,78 425,140 140,140" fill="none" stroke="#1d2a25" stroke-width="2"/>
<line x1="140" y1="140" x2="140" y2="108" stroke="#1d2a25" stroke-width="2" marker-end="url(#c12m)"/>
<circle cx="425" cy="78" r="3.5" fill="#1d2a25"/>
<text x="282" y="160" text-anchor="middle" font-size="13" fill="#3a7bd5">当前状态（反馈回去）</text>
<line x1="330" y1="18" x2="330" y2="48" stroke="#1d2a25" stroke-width="2" marker-end="url(#c12m)"/>
<text x="338" y="26" font-size="13" fill="#1d2a25">时钟</text>
</svg>

画图时用**圆圈表示状态，箭头表示转移**，箭头上写转移的条件，这叫状态图。

## 设计一个十字路口的红绿灯

**第一步：列出状态。**南北向和东西向轮流通行，黄灯用来提醒“快要变红了”：

| 状态 | 南北 | 东西 | 持续 |
|---|---|---|---|
| A | 绿 | 红 | 25 秒 |
| B | 黄 | 红 | 5 秒 |
| C | 红 | 绿 | 25 秒 |
| D | 红 | 黄 | 5 秒 |

**第二步：确定输入。**用一个按秒计数的计数器计时，到了当前状态该持续的时间，就给出信号 T = 1（“时间到”），状态一变，计数器清零重新计。

**第三步：给状态编码。**4 个状态要 2 个触发器，记作 S1S0：A = 00，B = 01，C = 10，D = 11。

**第四步：写转移。**T = 0 时留在原状态；T = 1 时 A→B→C→D→A。按上面的编码，这恰好是“加 1”，所以下一状态 = 当前状态 + T，用一个 2 位加法器就能实现，11 加 1 溢出后正好回到 00。

<svg viewBox="0 0 640 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c12k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<circle cx="170" cy="90" r="52" fill="#f4f7f5" stroke="#1d2a25" stroke-width="2"/>
<text x="170" y="72" text-anchor="middle" font-weight="bold" fill="#1d2a25">A：00</text>
<text x="170" y="94" text-anchor="middle" fill="#2f8f5b">南北 绿</text>
<text x="170" y="114" text-anchor="middle" fill="#d0453a">东西 红</text>
<path d="M121.1,72.2 C58.0,42.0 58.0,138.0 121.1,107.8" fill="none" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#c12k)"/>
<text x="68" y="95" text-anchor="end" font-size="13" fill="#1d2a25">T=0</text>
<circle cx="470" cy="90" r="52" fill="#f4f7f5" stroke="#1d2a25" stroke-width="2"/>
<text x="470" y="72" text-anchor="middle" font-weight="bold" fill="#1d2a25">B：01</text>
<text x="470" y="94" text-anchor="middle" fill="#d08a1d">南北 黄</text>
<text x="470" y="114" text-anchor="middle" fill="#d0453a">东西 红</text>
<path d="M518.9,72.2 C582.0,42.0 582.0,138.0 518.9,107.8" fill="none" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#c12k)"/>
<text x="572" y="95" font-size="13" fill="#1d2a25">T=0</text>
<circle cx="470" cy="250" r="52" fill="#f4f7f5" stroke="#1d2a25" stroke-width="2"/>
<text x="470" y="232" text-anchor="middle" font-weight="bold" fill="#1d2a25">C：10</text>
<text x="470" y="254" text-anchor="middle" fill="#d0453a">南北 红</text>
<text x="470" y="274" text-anchor="middle" fill="#2f8f5b">东西 绿</text>
<path d="M518.9,232.2 C582.0,202.0 582.0,298.0 518.9,267.8" fill="none" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#c12k)"/>
<text x="572" y="255" font-size="13" fill="#1d2a25">T=0</text>
<circle cx="170" cy="250" r="52" fill="#f4f7f5" stroke="#1d2a25" stroke-width="2"/>
<text x="170" y="232" text-anchor="middle" font-weight="bold" fill="#1d2a25">D：11</text>
<text x="170" y="254" text-anchor="middle" fill="#d0453a">南北 红</text>
<text x="170" y="274" text-anchor="middle" fill="#d08a1d">东西 黄</text>
<path d="M121.1,232.2 C58.0,202.0 58.0,298.0 121.1,267.8" fill="none" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#c12k)"/>
<text x="68" y="255" text-anchor="end" font-size="13" fill="#1d2a25">T=0</text>
<line x1="224" y1="90" x2="414" y2="90" stroke="#1d2a25" stroke-width="2" marker-end="url(#c12k)"/>
<text x="320" y="80" text-anchor="middle" fill="#3a7bd5">T=1（25 秒到）</text>
<line x1="470" y1="144" x2="470" y2="194" stroke="#1d2a25" stroke-width="2" marker-end="url(#c12k)"/>
<text x="480" y="175" fill="#3a7bd5">T=1（5 秒到）</text>
<line x1="416" y1="250" x2="226" y2="250" stroke="#1d2a25" stroke-width="2" marker-end="url(#c12k)"/>
<text x="320" y="272" text-anchor="middle" fill="#3a7bd5">T=1（25 秒到）</text>
<line x1="170" y1="196" x2="170" y2="146" stroke="#1d2a25" stroke-width="2" marker-end="url(#c12k)"/>
<text x="160" y="175" text-anchor="end" fill="#3a7bd5">T=1（5 秒到）</text>
<text x="320" y="322" text-anchor="middle" fill="#1d2a25">圆圈是状态，箭头是转移；T 是计时器给出的“时间到”</text>
</svg>

**第五步：写输出。**对照状态表和编码：

- 南北绿 = `¬S1·¬S0`，南北黄 = `¬S1·S0`，南北红 = `S1`
- 东西绿 = `S1·¬S0`，东西黄 = `S1·S0`，东西红 = `¬S1`

**第六步：检查安全。**南北绿灯要求 S1 = 0，东西绿灯要求 S1 = 1，一个触发器不可能同时是 0 和 1，所以两边**绝不会同时亮绿灯**。好的编码能让安全性一眼可见。整个周期是 `25 + 5 + 25 + 5 = 60` 秒。

想加一个行人过街按钮？只要增加一个输入和几条转移规则，比如“在状态 A 下按钮被按下，就提前转到 B”。

## 状态机无处不在

处理器里指挥各部件按顺序工作的控制器、网络通信的握手过程、电梯调度、游戏里怪物的行为，都可以画成状态图。写程序时，一个记录“当前状态”的变量加上一组“如果……就转到……”的判断，也就是一个软件状态机。

## 常见错误

- 只画“条件成立”的箭头，忘了条件不成立时要留在原地。
- 不管没用到的编码：3 个触发器有 8 种组合，如果只用了 5 种，上电时可能随机落在没定义的那 3 种里。要规定它们都转到一个安全状态，比如全红。
- 把输出当成状态：A 和 B 时东西都是红灯，但它们是两个不同的状态。

### 自测

1. 一个状态机有 6 个状态，至少需要几个触发器？
2. 按本课的编码，状态为 10 时两个方向各亮什么灯？
3. 状态为 01 且 T = 0 时，下一个状态是什么？

答案：1. 3 个，因为 `2^2 = 4 < 6 ≤ 8 = 2^3`。2. 南北红、东西绿。3. 仍然是 01，时间没到就保持。""",
        "存储器": """## 一栋有门牌号的大楼

想象一栋很高的公寓楼，每个房间有一个门牌号，房间里放着一个字节。要取东西，就报上门牌号，管理员把那个房间里的东西拿给你；要存东西，就报上门牌号，把东西放进去。

计算机的**内存**就是这样：门牌号叫**地址**，房间里放的叫**数据**。地址和数据都是二进制数，但意思完全不同，一个说“在哪里”，一个说“是什么”。

## 地址线和数据线

一块存储芯片对外有三组线：

- **地址线**：n 根地址线能给出 `2^n` 个不同的地址；
- **数据线**：每次读写的位数，比如 8 根就是每次一个字节；
- **控制线**：告诉芯片这次是读还是写。

容量 = `2^n × 数据线根数` 位。20 根地址线、8 根数据线：`2^20 × 8` 位 = 1 MiB。

芯片内部，存储单元排成一个大方阵。地址的一部分送进**译码器**，点亮其中一行；另一部分送进**选择器**，从这一行里挑出要的那几列。这两样都是第九课的老朋友。

<svg viewBox="0 0 620 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c13k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<text x="330" y="24" text-anchor="middle" font-weight="bold" fill="#1d2a25">地址</text>
<text x="430" y="24" text-anchor="middle" font-weight="bold" fill="#1d2a25">数据（1 字节）</text>
<rect x="380" y="36" width="100" height="30" fill="#ffffff" stroke="#1d2a25" stroke-width="1.5"/>
<text x="430" y="56" text-anchor="middle" fill="#1d2a25">0x3A</text>
<text x="330" y="56" text-anchor="middle" fill="#1d2a25">000</text>
<rect x="380" y="66" width="100" height="30" fill="#ffffff" stroke="#1d2a25" stroke-width="1.5"/>
<text x="430" y="86" text-anchor="middle" fill="#1d2a25">0x07</text>
<text x="330" y="86" text-anchor="middle" fill="#1d2a25">001</text>
<rect x="380" y="96" width="100" height="30" fill="#ffffff" stroke="#1d2a25" stroke-width="1.5"/>
<text x="430" y="116" text-anchor="middle" fill="#1d2a25">0xC2</text>
<text x="330" y="116" text-anchor="middle" fill="#1d2a25">010</text>
<rect x="380" y="126" width="100" height="30" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1.5"/>
<text x="430" y="146" text-anchor="middle" font-weight="bold" fill="#2f8f5b">0x4F</text>
<text x="330" y="146" text-anchor="middle" font-weight="bold" fill="#2f8f5b">011</text>
<rect x="380" y="156" width="100" height="30" fill="#ffffff" stroke="#1d2a25" stroke-width="1.5"/>
<text x="430" y="176" text-anchor="middle" fill="#1d2a25">0x00</text>
<text x="330" y="176" text-anchor="middle" fill="#1d2a25">100</text>
<rect x="380" y="186" width="100" height="30" fill="#ffffff" stroke="#1d2a25" stroke-width="1.5"/>
<text x="430" y="206" text-anchor="middle" fill="#1d2a25">0x91</text>
<text x="330" y="206" text-anchor="middle" fill="#1d2a25">101</text>
<rect x="380" y="216" width="100" height="30" fill="#ffffff" stroke="#1d2a25" stroke-width="1.5"/>
<text x="430" y="236" text-anchor="middle" fill="#1d2a25">0x5E</text>
<text x="330" y="236" text-anchor="middle" fill="#1d2a25">110</text>
<rect x="380" y="246" width="100" height="30" fill="#ffffff" stroke="#1d2a25" stroke-width="1.5"/>
<text x="430" y="266" text-anchor="middle" fill="#1d2a25">0x18</text>
<text x="330" y="266" text-anchor="middle" fill="#1d2a25">111</text>
<rect x="170" y="36" width="90" height="240" rx="6" fill="#e3edf9" stroke="#1d2a25" stroke-width="2"/>
<text x="215" y="160" text-anchor="middle" fill="#1d2a25">译码器</text>
<line x1="260" y1="141" x2="300" y2="141" stroke="#2f8f5b" stroke-width="2.5"/>
<line x1="60" y1="156" x2="168" y2="156" stroke="#1d2a25" stroke-width="3" marker-end="url(#c13k)"/>
<text x="60" y="140" font-weight="bold" fill="#1d2a25">地址 011</text>
<line x1="480" y1="141" x2="560" y2="141" stroke="#2f8f5b" stroke-width="3" marker-end="url(#c13k)"/>
<text x="500" y="128" fill="#2f8f5b">读出</text>
<text x="500" y="166" font-weight="bold" fill="#2f8f5b">0x4F</text>
<text x="60" y="190" font-size="13" fill="#1d2a25">3 根地址线</text>
<text x="60" y="210" font-size="13" fill="#1d2a25">→ 2^3 = 8 个地址</text>
<text x="310" y="294" text-anchor="middle" fill="#1d2a25">报上地址，译码器选中那一行，数据从数据线送出</text>
</svg>

地址的位数也限制了能用多大的内存：32 位地址最多 `2^32` 字节，即 4 GiB，这就是老式 32 位电脑装了 8 GB 内存也只能用 4 GB 左右的原因。

## 三种存储单元

**静态内存（SRAM）**：每一位用 6 个晶体管，核心就是第十课那两个首尾相接的非门。只要有电，数据就一直保持，读写只要约 1 纳秒。缺点是一位要 6 个管子，占地方，所以只在处理器内部用作小而快的缓存。

**动态内存（DRAM）**：每一位只用 **1 个晶体管加 1 个电容**。电容充了电是 1，没电是 0，晶体管是控制读写的门。结构简单、密度高，所以内存条用的都是它。代价有三：

- 电容会慢慢漏电，几十毫秒内就会忘掉，必须定期读出再写回，叫**刷新**，“动态”二字由此而来；
- 电容里的电荷极少，读的时候会被读掉，读完要再写回去；
- 一断电，全部丢失。一次访问约需几十纳秒。

**闪存（Flash）**：在晶体管的栅极下面再埋一个四周被绝缘层包住的“浮栅”。写入时用较高的电压把电子推进浮栅，绝缘层把它们关在里面，**断电十年也跑不掉**。浮栅里电子的多少会改变晶体管导通所需的电压，读的时候据此判断存的是什么。

<svg viewBox="0 0 640 260" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<text x="150" y="24" text-anchor="middle" font-weight="bold" fill="#1d2a25">DRAM：1 个晶体管 + 1 个电容</text>
<polyline points="60,60 240,60" fill="none" stroke="#3a7bd5" stroke-width="2.5"/>
<text x="60" y="50" font-size="13" fill="#3a7bd5">字线（选中这一行）</text>
<polyline points="90,60 90,200" fill="none" stroke="#d08a1d" stroke-width="2.5"/>
<text x="96" y="214" font-size="13" fill="#d08a1d">位线（读写数据）</text>
<polyline points="90,110 130,110" fill="none" stroke="#1d2a25" stroke-width="2"/>
<line x1="130" y1="96" x2="130" y2="124" stroke="#1d2a25" stroke-width="3"/>
<line x1="138" y1="96" x2="138" y2="124" stroke="#1d2a25" stroke-width="3"/>
<polyline points="138,100 175,100" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="138,120 175,120" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="175,100 175,60" fill="none" stroke="#3a7bd5" stroke-width="2"/>
<polyline points="175,120 175,150" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="155,150 195,150" fill="none" stroke="#1d2a25" stroke-width="3"/>
<polyline points="155,160 195,160" fill="none" stroke="#1d2a25" stroke-width="3"/>
<polyline points="175,160 175,185" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="160,185 190,185" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="165,191 185,191" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="170,197 180,197" fill="none" stroke="#1d2a25" stroke-width="2"/>
<text x="204" y="160" font-size="13" fill="#1d2a25">电容：</text>
<text x="204" y="180" font-size="13" fill="#1d2a25">有电 = 1</text>
<text x="204" y="198" font-size="13" fill="#1d2a25">没电 = 0</text>
<text x="490" y="24" text-anchor="middle" font-weight="bold" fill="#1d2a25">闪存：浮栅晶体管</text>
<rect x="360" y="160" width="260" height="60" fill="#eeeeee" stroke="#1d2a25" stroke-width="1.5"/>
<text x="490" y="212" text-anchor="middle" font-size="13" fill="#1d2a25">硅</text>
<rect x="360" y="160" width="50" height="24" fill="#d8dcd9" stroke="#1d2a25"/>
<rect x="570" y="160" width="50" height="24" fill="#d8dcd9" stroke="#1d2a25"/>
<text x="385" y="177" text-anchor="middle" font-size="13" fill="#1d2a25">源</text>
<text x="595" y="177" text-anchor="middle" font-size="13" fill="#1d2a25">漏</text>
<rect x="420" y="66" width="140" height="94" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="430" y="44" width="120" height="22" fill="#d8dcd9" stroke="#1d2a25" stroke-width="1.5"/>
<text x="490" y="60" text-anchor="middle" font-size="13" fill="#1d2a25">控制栅</text>
<rect x="430" y="96" width="120" height="30" fill="#e3edf9" stroke="#3a7bd5" stroke-width="2"/>
<text x="490" y="146" text-anchor="middle" font-size="13" fill="#1d2a25">绝缘层</text>
<circle cx="444" cy="111" r="5" fill="#3a7bd5"/>
<circle cx="463" cy="111" r="5" fill="#3a7bd5"/>
<circle cx="482" cy="111" r="5" fill="#3a7bd5"/>
<circle cx="501" cy="111" r="5" fill="#3a7bd5"/>
<circle cx="520" cy="111" r="5" fill="#3a7bd5"/>
<circle cx="539" cy="111" r="5" fill="#3a7bd5"/>
<text x="566" y="106" font-size="13" fill="#3a7bd5">浮栅：</text>
<text x="566" y="124" font-size="13" fill="#3a7bd5">电子被关住</text>
<text x="320" y="250" text-anchor="middle" font-size="13" fill="#1d2a25">DRAM 的电容会漏电，要不停刷新；闪存的电子被绝缘层关住，断电也不丢</text>
</svg>

现在的闪存把电子的多少分成多档，一个单元存好几位：分 8 档存 3 位（TLC），分 16 档存 4 位（QLC），还把存储单元一层层叠起来，叠到两百多层。闪存的缺点是：读一次要几十微秒，比内存慢上千倍；改写前要先整块擦除；每个单元只能擦写几千次，所以固态硬盘里的控制器会把写入平均分散到各处。固态硬盘、手机存储、U 盘都是闪存。

## 为什么越快越贵

| 存储 | 一次访问大约要 | 断电后 |
|---|---|---|
| SRAM（处理器内的缓存） | 1 纳秒 | 丢失 |
| DRAM（内存条） | 几十纳秒 | 丢失 |
| 闪存（固态硬盘） | 几十微秒 | 保留 |
| 机械硬盘 | 约 10 毫秒 | 保留 |

越快的存储，每一位要的晶体管越多、占的芯片面积越大，还必须紧挨着处理器，容量做不大，每 GB 自然越贵：按每 GB 算，内存通常是固态硬盘的几十倍，处理器里的 SRAM 则贵得根本不单独卖。所以计算机把它们搭配起来用：手边放少量又快又贵的，远处放大量又慢又便宜的。

<svg viewBox="0 0 620 260" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<polygon points="170.0,30 210.0,30 245.0,76 135.0,76" fill="#d0453a" fill-opacity="0.18" stroke="#d0453a" stroke-width="2"/>
<text x="190" y="59" text-anchor="middle" font-weight="bold" fill="#1d2a25">寄存器</text>
<text x="400" y="52" fill="#d0453a">零点几纳秒</text>
<text x="520" y="52" fill="#d0453a">几百字节</text>
<polygon points="135.0,80 245.0,80 280.0,126 100.0,126" fill="#d08a1d" fill-opacity="0.18" stroke="#d08a1d" stroke-width="2"/>
<text x="190" y="109" text-anchor="middle" font-weight="bold" fill="#1d2a25">SRAM 缓存</text>
<text x="400" y="102" fill="#d08a1d">1 到 10 纳秒</text>
<text x="520" y="102" fill="#d08a1d">几十 MB</text>
<polygon points="100.0,130 280.0,130 315.0,176 65.0,176" fill="#2f8f5b" fill-opacity="0.18" stroke="#2f8f5b" stroke-width="2"/>
<text x="190" y="159" text-anchor="middle" font-weight="bold" fill="#1d2a25">DRAM 内存</text>
<text x="400" y="152" fill="#2f8f5b">几十纳秒</text>
<text x="520" y="152" fill="#2f8f5b">几十 GB</text>
<polygon points="65.0,180 315.0,180 350.0,226 30.0,226" fill="#3a7bd5" fill-opacity="0.18" stroke="#3a7bd5" stroke-width="2"/>
<text x="190" y="209" text-anchor="middle" font-weight="bold" fill="#1d2a25">闪存 固态硬盘</text>
<text x="400" y="202" fill="#3a7bd5">几十微秒</text>
<text x="520" y="202" fill="#3a7bd5">几 TB</text>
<text x="400" y="18" font-size="13" font-weight="bold" fill="#1d2a25">访问时间</text>
<text x="520" y="18" font-size="13" font-weight="bold" fill="#1d2a25">典型容量</text>
<text x="310" y="246" text-anchor="middle" fill="#1d2a25">越往上越快、越小、每 GB 越贵</text>
</svg>

## 常见错误

- 把地址当成数据：地址 5 里存的数不一定是 5。
- 把“内存”和“存储”混为一谈：手机上的“12 GB + 256 GB”，前者是运行内存（DRAM），后者是存文件的闪存。
- 以为保存在内存里的东西断电后还在：没写进闪存或硬盘的内容会丢失。

### 自测

1. 一块芯片有 20 根地址线、16 根数据线，容量是多少字节？
2. DRAM 为什么需要刷新？
3. 闪存为什么断电后还能保存数据？

答案：1. `2^20 × 2` 字节 = 2 MiB。2. 存数据的电容会漏电，必须定期读出再写回。3. 电子被关在四周绝缘的浮栅里，没有电也跑不出来。""",
    },
}
