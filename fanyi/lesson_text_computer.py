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

<svg viewBox="0 0 620 312" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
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
<text x="310" y="304" text-anchor="middle" fill="#1d2a25">报上地址，译码器选中那一行，数据从数据线送出</text>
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
<polyline points="50,60 260,60" fill="none" stroke="#3a7bd5" stroke-width="2.5"/>
<text x="50" y="50" font-size="13" fill="#3a7bd5">字线（选中这一行）</text>
<polyline points="230,40 230,206" fill="none" stroke="#d08a1d" stroke-width="2.5"/>
<text x="230" y="224" text-anchor="middle" font-size="13" fill="#d08a1d">位线（读写数据）</text>
<polyline points="120,60 120,110 142,110" fill="none" stroke="#3a7bd5" stroke-width="2"/>
<circle cx="120" cy="60" r="3.5" fill="#3a7bd5"/>
<line x1="142" y1="96" x2="142" y2="124" stroke="#1d2a25" stroke-width="3"/>
<line x1="150" y1="94" x2="150" y2="126" stroke="#1d2a25" stroke-width="3"/>
<polyline points="150,100 230,100" fill="none" stroke="#1d2a25" stroke-width="2"/>
<circle cx="230" cy="100" r="3.5" fill="#d08a1d"/>
<polyline points="150,120 175,120 175,150" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="155,150 195,150" fill="none" stroke="#1d2a25" stroke-width="3"/>
<polyline points="155,160 195,160" fill="none" stroke="#1d2a25" stroke-width="3"/>
<polyline points="175,160 175,185" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="160,185 190,185" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="165,191 185,191" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="170,197 180,197" fill="none" stroke="#1d2a25" stroke-width="2"/>
<text x="60" y="160" font-size="13" fill="#1d2a25">电容：</text>
<text x="60" y="180" font-size="13" fill="#1d2a25">有电 = 1</text>
<text x="60" y="198" font-size="13" fill="#1d2a25">没电 = 0</text>
<text x="100" y="132" font-size="13" fill="#3a7bd5">门</text>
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
        "指令集": """## 处理器听得懂的词汇

一位厨师只会几个固定的动作：切、炒、煮、加调料。再复杂的菜，菜谱也都是由这几个动作一步步组成的。处理器也一样，它只会几十种简单的操作，叫**指令**。所有指令的清单，加上寄存器有几个、指令怎样编码成二进制，合起来叫**指令集**。

指令集是软件和硬件之间的约定：只要两块芯片实现了同一个指令集，同一个程序就能在两块芯片上运行，不管芯片内部是怎么造的。电脑上最常见的是 x86，手机上是 ARM。本课以 **RISC-V** 为例：它是开放、免费的指令集，结构清楚，很适合学习，也已用在许多真实的芯片里。

## 寄存器

RISC-V 有 **32 个通用寄存器**，叫 x0 到 x31，在 32 位版本（RV32）里每个 32 位。其中：

- **x0 永远是 0**，往里写什么都会被丢掉。这看似浪费，其实很好用：比如 `add x5, x6, x0` 就是把 x6 抄到 x5。
- 其余寄存器按约定有别名：x1 叫 ra（存返回地址），x2 叫 sp（栈指针），a0 到 a7 传参数，t0 到 t6 放临时值，s0 到 s11 放要长期保留的值。

另外还有一个**程序计数器 PC**，存着当前指令的地址。

RISC-V 规定：**运算只在寄存器之间进行**，内存里的数要先用专门的指令搬进寄存器，算完再搬回去。这种设计叫“载入-存储”结构。

<svg viewBox="0 0 640 260" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c14k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker><marker id="c14b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#3a7bd5"/></marker><marker id="c14o" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d08a1d"/></marker></defs>
<rect x="230" y="30" width="150" height="190" rx="6" fill="#e3edf9" stroke="#1d2a25" stroke-width="2"/>
<text x="305" y="54" text-anchor="middle" font-weight="bold" fill="#1d2a25">32 个寄存器</text>
<rect x="245" y="70" width="120" height="24" fill="#ffffff" stroke="#1d2a25"/>
<text x="255" y="87" font-size="13" fill="#1d2a25">x0</text>
<text x="355" y="87" text-anchor="end" font-size="13" fill="#1d2a25">0</text>
<rect x="245" y="98" width="120" height="24" fill="#ffffff" stroke="#1d2a25"/>
<text x="255" y="115" font-size="13" fill="#1d2a25">x1</text>
<text x="355" y="115" text-anchor="end" font-size="13" fill="#1d2a25">…</text>
<rect x="245" y="126" width="120" height="24" fill="#ffffff" stroke="#1d2a25"/>
<text x="255" y="143" font-size="13" fill="#1d2a25">x2</text>
<text x="355" y="143" text-anchor="end" font-size="13" fill="#1d2a25">…</text>
<rect x="245" y="154" width="120" height="24" fill="#ffffff" stroke="#1d2a25"/>
<text x="255" y="171" font-size="13" fill="#1d2a25">…</text>
<text x="355" y="171" text-anchor="end" font-size="13" fill="#1d2a25"></text>
<rect x="245" y="182" width="120" height="24" fill="#ffffff" stroke="#1d2a25"/>
<text x="255" y="199" font-size="13" fill="#1d2a25">x31</text>
<text x="355" y="199" text-anchor="end" font-size="13" fill="#1d2a25">…</text>
<rect x="40" y="80" width="120" height="90" rx="6" fill="#fbf0dd" stroke="#1d2a25" stroke-width="2"/>
<text x="100" y="120" text-anchor="middle" font-weight="bold" fill="#1d2a25">运算器</text>
<text x="100" y="142" text-anchor="middle" font-size="13" fill="#1d2a25">add、sub…</text>
<line x1="228" y1="105" x2="162" y2="105" stroke="#1d2a25" stroke-width="2" marker-end="url(#c14k)"/>
<line x1="162" y1="145" x2="228" y2="145" stroke="#1d2a25" stroke-width="2" marker-end="url(#c14k)"/>
<text x="195" y="98" text-anchor="middle" font-size="13" fill="#1d2a25">取数</text>
<text x="195" y="166" text-anchor="middle" font-size="13" fill="#1d2a25">写回</text>
<rect x="470" y="30" width="140" height="190" rx="6" fill="#e3f1e8" stroke="#1d2a25" stroke-width="2"/>
<text x="540" y="54" text-anchor="middle" font-weight="bold" fill="#1d2a25">内存</text>
<text x="540" y="120" text-anchor="middle" font-size="13" fill="#1d2a25">许多字节</text>
<text x="540" y="142" text-anchor="middle" font-size="13" fill="#1d2a25">按地址存放</text>
<line x1="468" y1="95" x2="382" y2="95" stroke="#3a7bd5" stroke-width="2.5" marker-end="url(#c14b)"/>
<text x="425" y="86" text-anchor="middle" font-size="13" fill="#3a7bd5">lw 读入</text>
<line x1="382" y1="160" x2="468" y2="160" stroke="#d08a1d" stroke-width="2.5" marker-end="url(#c14o)"/>
<text x="425" y="182" text-anchor="middle" font-size="13" fill="#d08a1d">sw 存出</text>
<text x="320" y="250" text-anchor="middle" fill="#1d2a25">运算只在寄存器之间做；内存只能用 lw、sw 搬进搬出</text>
</svg>

## 四类指令

**1. 算术和逻辑**

- `add rd, rs1, rs2`：rd = rs1 + rs2；同类的还有 sub（减）、and、or、xor、sll（左移）。
- `addi rd, rs1, 立即数`：rd = rs1 + 一个直接写在指令里的常数。例如 `addi x5, x5, -1` 让 x5 减 1。没有 subi，加一个负数就行。

目的寄存器 rd 写在**最前面**：`add x3, x1, x2` 的意思是 x3 = x1 + x2。

**2. 访存**

- `lw rd, 偏移(rs1)`：从地址 rs1 + 偏移处读 4 个字节（一个“字”）到 rd。
- `sw rs2, 偏移(rs1)`：把 rs2 的值写到地址 rs1 + 偏移处。

例如 x10 存着一个整数数组的起始地址，每个整数 4 字节，那么 `lw x6, 8(x10)` 读的就是第 2 号元素（从 0 数起）。

**3. 条件分支**

- `beq rs1, rs2, 标签`：两数相等就跳到标签处，否则接着往下走；还有 bne（不等）、blt（小于）、bge（大于等于）。

**4. 无条件跳转**

- `jal rd, 标签`：把下一条指令的地址 PC + 4 存进 rd，然后跳到标签。调用函数靠它。
- `jalr rd, 偏移(rs1)`：跳到寄存器里存的地址，函数返回靠它。

## 一条指令怎样编码成 32 位

RISC-V 的基本指令**一律 32 位**，正好 4 个字节，所以每执行完一条，PC 就加 4。32 位被切成几个固定的字段：

- **操作码**（最低 7 位）：说明这是哪一类指令、用哪种格式；
- **rd、rs1、rs2**：各 5 位，因为 `2^5 = 32`，正好能指明 32 个寄存器之一；
- **funct3、funct7**：在同一类里进一步区分，比如加和减。

寄存器之间运算的指令用“R 型”格式。把 `add x3, x1, x2` 编码：

<svg viewBox="0 0 640 230" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<rect x="32" y="70" width="126" height="40" fill="#eeeeee" stroke="#1d2a25" stroke-width="2"/>
<text x="95" y="96" text-anchor="middle" font-size="14" fill="#1d2a25">0000000</text>
<text x="95" y="60" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">funct7</text>
<text x="95" y="132" text-anchor="middle" font-size="13" fill="#3a7bd5">加法</text>
<text x="34" y="42" font-size="13" fill="#5a6660">31</text>
<rect x="158" y="70" width="90" height="40" fill="#e3edf9" stroke="#1d2a25" stroke-width="2"/>
<text x="203" y="96" text-anchor="middle" font-size="14" fill="#1d2a25">00010</text>
<text x="203" y="60" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">rs2</text>
<text x="203" y="132" text-anchor="middle" font-size="13" fill="#3a7bd5">x2</text>
<text x="160" y="42" font-size="13" fill="#5a6660">24</text>
<rect x="248" y="70" width="90" height="40" fill="#e3edf9" stroke="#1d2a25" stroke-width="2"/>
<text x="293" y="96" text-anchor="middle" font-size="14" fill="#1d2a25">00001</text>
<text x="293" y="60" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">rs1</text>
<text x="293" y="132" text-anchor="middle" font-size="13" fill="#3a7bd5">x1</text>
<text x="250" y="42" font-size="13" fill="#5a6660">19</text>
<rect x="338" y="70" width="54" height="40" fill="#eeeeee" stroke="#1d2a25" stroke-width="2"/>
<text x="365" y="96" text-anchor="middle" font-size="14" fill="#1d2a25">000</text>
<text x="365" y="60" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">funct3</text>
<text x="365" y="132" text-anchor="middle" font-size="13" fill="#3a7bd5">加法</text>
<text x="340" y="42" font-size="13" fill="#5a6660">14</text>
<rect x="392" y="70" width="90" height="40" fill="#e3f1e8" stroke="#1d2a25" stroke-width="2"/>
<text x="437" y="96" text-anchor="middle" font-size="14" fill="#1d2a25">00011</text>
<text x="437" y="60" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">rd</text>
<text x="437" y="132" text-anchor="middle" font-size="13" fill="#3a7bd5">x3</text>
<text x="394" y="42" font-size="13" fill="#5a6660">11</text>
<rect x="482" y="70" width="126" height="40" fill="#fbf0dd" stroke="#1d2a25" stroke-width="2"/>
<text x="545" y="96" text-anchor="middle" font-size="14" fill="#1d2a25">0110011</text>
<text x="545" y="60" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">操作码</text>
<text x="545" y="132" text-anchor="middle" font-size="13" fill="#3a7bd5">R 型运算</text>
<text x="484" y="42" font-size="13" fill="#5a6660">6</text>
<text x="608" y="42" text-anchor="end" font-size="13" fill="#5a6660">0</text>
<text x="320" y="18" text-anchor="middle" fill="#1d2a25">add x3, x1, x2（位号从右往左数，第 31 位到第 0 位）</text>
<text x="320" y="176" text-anchor="middle" font-size="15" fill="#1d2a25">0000 0000 0010 0000 1000 0001 1011 0011</text>
<text x="320" y="206" text-anchor="middle" font-size="16" font-weight="bold" fill="#2f8f5b">机器码 = 0x002081B3</text>
</svg>

把 funct7 换成 0100000，就成了 `sub x3, x1, x2`，机器码 `0x402081B3`。带立即数的指令（I 型）把 rs2 和 funct7 的位置让给一个 12 位的立即数，所以立即数只能在 -2048 到 2047 之间，更大的常数要用两条指令拼出来。下面的例题会编码一条 I 型指令。

各种格式里，rs1、rs2、rd 总在**同样的位置**。硬件还没弄清是哪条指令，就能先按位置把寄存器读出来，译码又快又简单。这是 RISC-V 刻意的设计。

## 常见错误

- 搞反操作数的顺序：多数指令目的寄存器在前，但 sw 的第一个寄存器是要**存出去**的值。
- 偏移以字节为单位：第 i 个 4 字节整数在 `起始地址 + 4 × i` 处，不是 `起始地址 + i`。
- 以为往 x0 写入能保存结果。

### 自测

1. `addi x7, x0, 100` 做了什么？
2. x10 存着整数数组的起始地址，读第 3 号元素到 x5 该写哪条指令？
3. 寄存器编号字段为什么是 5 位？

答案：1. 把 `0 + 100` 写进 x7，即 x7 = 100。2. `lw x5, 12(x10)`。3. 有 32 个寄存器，`2^5 = 32`。""",
        "汇编语言": """## 没有 if 的处理器

上一课的指令里，没有 if，没有 for，也没有“函数”。高级语言里这些结构，到了处理器那里都只剩下两样东西：**条件分支**和**跳转**。**汇编语言**就是把机器码一条条写成人能读的文字，一行一条指令，再加上**标签**给地址起名字。汇编器会把标签换算成跳转的距离。

本课用 RISC-V 汇编，`#` 后面是注释。还会用到几条“伪指令”，它们是常用写法的简称，汇编器会替换成真正的指令：

- `li rd, 常数`：把常数放进 rd；
- `mv rd, rs`：复制，等于 `addi rd, rs, 0`；
- `j 标签`：无条件跳转，等于 `jal x0, 标签`；
- `call 函数` 和 `ret`：调用和返回，后面细说。

## 判断：if-else 变成分支

C 语言里求两数中较大的一个：`if (a > b) m = a; else m = b;`。设 a 在 a0，b 在 a1，结果放 a2：

```
    blt  a0, a1, else_   # 如果 a < b，跳到 else_
    mv   a2, a0          # m = a
    j    done            # 跳过 else 部分
else_:
    mv   a2, a1          # m = b
done:
```

注意两点：分支指令判断的是**相反**的条件，满足它就跳过 if 的部分；if 部分执行完要用 `j` 跳过 else 部分，否则会接着把 else 也执行一遍。

## 循环：往回跳

对一个整数数组求和：`for (i = 0; i < n; i++) s += a[i];`。设数组起始地址在 a0，元素个数 n 在 a1：

```
    li   t0, 0           # s = 0
    li   t1, 0           # i = 0
loop:
    bge  t1, a1, end     # i >= n 就结束
    slli t2, t1, 2       # t2 = i * 4（左移 2 位就是乘 4）
    add  t2, a0, t2      # t2 = a[i] 的地址
    lw   t3, 0(t2)       # t3 = a[i]
    add  t0, t0, t3      # s += a[i]
    addi t1, t1, 1       # i++
    j    loop            # 回到开头再判断
end:
```

循环就是“开头判断，末尾往回跳”。每转一圈执行 7 条指令，n = 100 时共执行 `2 + 7 × 100 + 1 = 703` 条（最后一次 bge 判断成立后跳出）。

<svg viewBox="0 0 640 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c15k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker><marker id="c15o" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d08a1d"/></marker></defs>
<rect x="130" y="20" width="160" height="36" rx="6" fill="#e3edf9" stroke="#1d2a25" stroke-width="2"/>
<text x="210" y="43" text-anchor="middle" fill="#1d2a25">s = 0，i = 0</text>
<line x1="210" y1="56" x2="210" y2="86" stroke="#1d2a25" stroke-width="2" marker-end="url(#c15k)"/>
<polygon points="210,90 290,125 210,160 130,125" fill="#fbf0dd" stroke="#1d2a25" stroke-width="2"/>
<text x="210" y="130" text-anchor="middle" fill="#1d2a25">i &gt;= n ？</text>
<line x1="290" y1="125" x2="380" y2="125" stroke="#1d2a25" stroke-width="2" marker-end="url(#c15k)"/>
<text x="330" y="116" text-anchor="middle" fill="#d0453a">是</text>
<rect x="384" y="107" width="100" height="36" rx="6" fill="#e3f1e8" stroke="#1d2a25" stroke-width="2"/>
<text x="434" y="130" text-anchor="middle" fill="#1d2a25">end：结束</text>
<line x1="210" y1="160" x2="210" y2="190" stroke="#1d2a25" stroke-width="2" marker-end="url(#c15k)"/>
<text x="220" y="180" fill="#2f8f5b">否</text>
<rect x="110" y="194" width="200" height="36" rx="6" fill="#e3edf9" stroke="#1d2a25" stroke-width="2"/>
<text x="210" y="217" text-anchor="middle" fill="#1d2a25">s += a[i]</text>
<line x1="210" y1="230" x2="210" y2="250" stroke="#1d2a25" stroke-width="2" marker-end="url(#c15k)"/>
<rect x="110" y="254" width="200" height="36" rx="6" fill="#e3edf9" stroke="#1d2a25" stroke-width="2"/>
<text x="210" y="277" text-anchor="middle" fill="#1d2a25">i++</text>
<polyline points="110,272 60,272 60,125" fill="none" stroke="#d08a1d" stroke-width="2.5"/>
<line x1="60" y1="125" x2="128" y2="125" stroke="#d08a1d" stroke-width="2" marker-end="url(#c15o)"/>
<text x="52" y="200" text-anchor="end" font-size="13" fill="#d08a1d">j loop</text>
<text x="400" y="30" font-weight="bold" fill="#1d2a25">对应的指令</text>
<text x="400" y="54" font-size="13" fill="#1d2a25">li t0, 0 / li t1, 0</text>
<text x="400" y="82" font-size="13" fill="#3a7bd5">loop:</text>
<text x="400" y="170" font-size="13" fill="#1d2a25">bge t1, a1, end</text>
<text x="400" y="212" font-size="13" fill="#1d2a25">slli、add、lw、add</text>
<text x="400" y="272" font-size="13" fill="#1d2a25">addi t1, t1, 1</text>
<text x="400" y="296" font-size="13" fill="#d08a1d">j loop（往回跳）</text>
<text x="320" y="322" text-anchor="middle" fill="#1d2a25">循环 = 开头判断 + 末尾往回跳</text>
</svg>

## 函数调用：寄存器和栈的配合

调用函数要解决三个问题：参数怎么传、做完怎么回来、被调用的函数会不会弄乱调用者正在用的寄存器。RISC-V 有一套大家都遵守的**调用约定**：

- **传参数和返回值**：参数依次放在 a0 到 a7，返回值放在 a0。
- **调用**：`call f` 实际是 `jal ra, f`，把返回地址（下一条指令的地址）存进 ra，再跳到 f。
- **返回**：`ret` 实际是 `jalr x0, 0(ra)`，跳回 ra 里的地址。
- **谁来保存寄存器**：t0 到 t6、a0 到 a7 被调用的函数可以随便改，调用者如果调用后还要用，自己负责先存好；s0 到 s11 和 ra 如果被调用的函数要用，它必须先存起来、返回前恢复原样。

存到哪里？存到**栈**上。栈是内存里的一块区域，寄存器 sp 指向栈顶，栈**向低地址**增长：`addi sp, sp, -16` 占用 16 个字节，`addi sp, sp, 16` 归还。RISC-V 要求 sp 始终是 16 的倍数。

下面的 sumsq 计算 `a*a + b*b`，它两次调用 square：

```
sumsq:                   # a0 = a，a1 = b
    addi sp, sp, -16     # 在栈上占 16 字节
    sw   ra, 12(sp)      # 保存返回地址，call 会改掉 ra
    sw   s0, 8(sp)       # 下面要用 s0、s1，先保存旧值
    sw   s1, 4(sp)
    mv   s0, a1          # 把 b 放进 s0，免得被 square 改掉
    call square          # a0 = a*a
    mv   s1, a0          # 记住 a*a
    mv   a0, s0
    call square          # a0 = b*b
    add  a0, a0, s1      # 返回值 = b*b + a*a
    lw   s1, 4(sp)       # 恢复，顺序和保存时相反
    lw   s0, 8(sp)
    lw   ra, 12(sp)
    addi sp, sp, 16      # 归还栈空间
    ret
square:
    mul  a0, a0, a0      # mul 是乘法指令
    ret
```

<svg viewBox="0 0 640 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c15s" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#3a7bd5"/></marker></defs>
<text x="110" y="24" text-anchor="middle" font-weight="bold" fill="#1d2a25">进入 sumsq 时</text>
<rect x="40" y="40" width="140" height="34" fill="#eeeeee" stroke="#1d2a25" stroke-width="1.5"/>
<text x="110" y="62" text-anchor="middle" font-size="13" fill="#1d2a25">调用者的数据</text>
<rect x="40" y="74" width="140" height="34" fill="#ffffff" stroke="#1d2a25" stroke-width="1.5"/>
<text x="110" y="96" text-anchor="middle" font-size="13" fill="#1d2a25">（空闲）</text>
<rect x="40" y="108" width="140" height="34" fill="#ffffff" stroke="#1d2a25" stroke-width="1.5"/>
<text x="110" y="130" text-anchor="middle" font-size="13" fill="#1d2a25">（空闲）</text>
<rect x="40" y="142" width="140" height="34" fill="#ffffff" stroke="#1d2a25" stroke-width="1.5"/>
<text x="110" y="164" text-anchor="middle" font-size="13" fill="#1d2a25">（空闲）</text>
<rect x="40" y="176" width="140" height="34" fill="#ffffff" stroke="#1d2a25" stroke-width="1.5"/>
<text x="110" y="198" text-anchor="middle" font-size="13" fill="#1d2a25">（空闲）</text>
<line x1="230" y1="57" x2="184" y2="57" stroke="#3a7bd5" stroke-width="2.5" marker-end="url(#c15s)"/>
<text x="236" y="62" font-weight="bold" fill="#3a7bd5">sp</text>
<text x="430" y="24" text-anchor="middle" font-weight="bold" fill="#1d2a25">sumsq 保存完以后</text>
<rect x="360" y="40" width="140" height="34" fill="#eeeeee" stroke="#1d2a25" stroke-width="1.5"/>
<text x="430" y="62" text-anchor="middle" font-size="13" fill="#1d2a25">调用者的数据</text>
<rect x="360" y="74" width="140" height="34" fill="#fbe9e6" stroke="#1d2a25" stroke-width="1.5"/>
<text x="430" y="96" text-anchor="middle" font-size="13" fill="#1d2a25">ra（返回地址）</text>
<rect x="360" y="108" width="140" height="34" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1.5"/>
<text x="430" y="130" text-anchor="middle" font-size="13" fill="#1d2a25">旧的 s0</text>
<rect x="360" y="142" width="140" height="34" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1.5"/>
<text x="430" y="164" text-anchor="middle" font-size="13" fill="#1d2a25">旧的 s1</text>
<rect x="360" y="176" width="140" height="34" fill="#ffffff" stroke="#1d2a25" stroke-width="1.5"/>
<text x="430" y="198" text-anchor="middle" font-size="13" fill="#1d2a25">（对齐留空）</text>
<line x1="550" y1="193" x2="504" y2="193" stroke="#3a7bd5" stroke-width="2.5" marker-end="url(#c15s)"/>
<text x="556" y="198" font-weight="bold" fill="#3a7bd5">sp</text>
<text x="290" y="72" font-size="13" fill="#5a6660">高地址</text>
<text x="290" y="206" font-size="13" fill="#5a6660">低地址</text>
<line x1="310" y1="84" x2="310" y2="188" stroke="#5a6660" stroke-width="1.5" marker-end="url(#c15s)"/>
<text x="320" y="250" text-anchor="middle" font-size="13" fill="#1d2a25">addi sp, sp, -16：栈向低地址长出 16 字节，ra 存在 12(sp)，s0 在 8(sp)，s1 在 4(sp)</text>
<text x="320" y="276" text-anchor="middle" font-size="13" fill="#1d2a25">返回前按相反顺序恢复，再 addi sp, sp, 16 归还</text>
</svg>

square 不再调用别的函数，ra 不会被改，也没用 s 寄存器，所以一点栈都不用。sumsq 要调用别人，必须先把自己的 ra 存起来，否则第一次 call 就把“回到 sumsq 的调用者”的地址覆盖了，sumsq 最后的 ret 会跳到错误的地方。

## 常见错误

- 调用别的函数前没保存 ra，返回时跳回了自己里面，程序陷入死循环。
- 把调用后还要用的值放在 t 寄存器里，被调用的函数一改就丢了。
- 函数开头减了 sp，返回前忘了加回去，栈就乱了。
- 访问数组忘了把下标乘以元素大小。

### 自测

1. 把 `if (x == 0) y = 1;` 写成汇编，x 在 a0，y 在 a1。
2. 为什么 square 不用保存 ra？
3. 上面的求和循环在 n = 10 时共执行多少条指令？

答案：1. `bne a0, zero, skip`，`li a1, 1`，`skip:`；不等于 0 就跳过赋值。2. 它不调用别的函数，ra 不会被改动。3. `2 + 7 × 10 + 1 = 73` 条。""",
        "数据通路与控制器": """## 厨师做一道菜的五个动作

一位厨师照着菜谱做菜：先看下一步写的是什么（取指），弄明白要做什么、要用哪些料（译码），动手切、炒（执行），需要时去冰箱拿东西或放东西（访存），最后把做好的放到盘子里（写回）。然后翻到下一步，周而复始。

处理器执行每条指令也是这五步。这一课把前面做好的零件拼起来：数据在**数据通路**里流动，**控制器**决定每个开关怎么拨。

## 数据通路的零件

- **PC**：存着当前指令地址的寄存器；
- **指令存储器**：按 PC 取出指令；
- **寄存器堆**：32 个寄存器，能同时读出两个（rs1、rs2），写入一个（rd）；
- **立即数生成**：从指令里把立即数拼出来，并扩展成 32 位；
- **运算器**：第九课的 ALU；
- **数据存储器**：lw、sw 读写的内存；
- 几个**选择器**和两个计算下一条指令地址的加法器。

<svg viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c16k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<text x="80" y="22" text-anchor="middle" font-weight="bold" fill="#3a7bd5">① 取指</text>
<text x="240" y="22" text-anchor="middle" font-weight="bold" fill="#3a7bd5">② 译码</text>
<text x="375" y="22" text-anchor="middle" font-weight="bold" fill="#3a7bd5">③ 执行</text>
<text x="485" y="22" text-anchor="middle" font-weight="bold" fill="#3a7bd5">④ 访存</text>
<text x="590" y="22" text-anchor="middle" font-weight="bold" fill="#3a7bd5">⑤ 写回</text>
<rect x="20" y="150" width="40" height="50" rx="5" fill="#e3edf9" stroke="#1d2a25" stroke-width="2"/>
<text x="40" y="180" text-anchor="middle" font-size="13" fill="#1d2a25">PC</text>
<rect x="80" y="120" width="90" height="110" rx="5" fill="#e3edf9" stroke="#1d2a25" stroke-width="2"/>
<text x="125" y="171" text-anchor="middle" font-size="13" fill="#1d2a25">指令</text>
<text x="125" y="189" text-anchor="middle" font-size="13" fill="#1d2a25">存储器</text>
<rect x="200" y="120" width="100" height="110" rx="5" fill="#e3edf9" stroke="#1d2a25" stroke-width="2"/>
<text x="250" y="180" text-anchor="middle" font-size="13" fill="#1d2a25">寄存器堆</text>
<rect x="215" y="250" width="70" height="30" rx="5" fill="#e3edf9" stroke="#1d2a25" stroke-width="2"/>
<text x="250" y="270" text-anchor="middle" font-size="13" fill="#1d2a25">立即数</text>
<rect x="440" y="120" width="90" height="110" rx="5" fill="#e3edf9" stroke="#1d2a25" stroke-width="2"/>
<text x="485" y="171" text-anchor="middle" font-size="13" fill="#1d2a25">数据</text>
<text x="485" y="189" text-anchor="middle" font-size="13" fill="#1d2a25">存储器</text>
<rect x="20" y="240" width="40" height="26" rx="5" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<text x="40" y="258" text-anchor="middle" font-size="13" fill="#1d2a25">+4</text>
<rect x="170" y="40" width="120" height="36" rx="5" fill="#fbf0dd" stroke="#1d2a25" stroke-width="2"/>
<text x="230" y="63" text-anchor="middle" font-size="13" fill="#1d2a25">控制器</text>
<polygon points="325,170 340,177 340,208 325,215" fill="#e3f1e8" stroke="#1d2a25" stroke-width="2"/>
<polygon points="350,130 410,160 410,200 350,230 350,195 362,180 350,165" fill="#e3f1e8" stroke="#1d2a25" stroke-width="2"/>
<text x="390" y="185" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">ALU</text>
<polygon points="560,150 578,160 578,210 560,220" fill="#e3f1e8" stroke="#1d2a25" stroke-width="2"/>
<polyline points="60,175 78,175" fill="none" stroke="#1d2a25" stroke-width="2" marker-end="url(#c16k)"/>
<polyline points="170,150 198,150" fill="none" stroke="#1d2a25" stroke-width="2" marker-end="url(#c16k)"/>
<polyline points="125,230 125,265 213,265" fill="none" stroke="#1d2a25" stroke-width="2" marker-end="url(#c16k)"/>
<polyline points="300,147 348,147" fill="none" stroke="#1d2a25" stroke-width="2" marker-end="url(#c16k)"/>
<polyline points="300,190 323,190" fill="none" stroke="#1d2a25" stroke-width="2" marker-end="url(#c16k)"/>
<polyline points="285,265 315,265 315,205 323,205" fill="none" stroke="#1d2a25" stroke-width="2" marker-end="url(#c16k)"/>
<polyline points="340,192 348,192" fill="none" stroke="#1d2a25" stroke-width="2" marker-end="url(#c16k)"/>
<polyline points="410,180 438,180" fill="none" stroke="#1d2a25" stroke-width="2" marker-end="url(#c16k)"/>
<polyline points="425,180 425,290 545,290 545,205 558,205" fill="none" stroke="#1d2a25" stroke-width="2" marker-end="url(#c16k)"/>
<circle cx="425" cy="180" r="3.5" fill="#1d2a25"/>
<polyline points="530,165 558,165" fill="none" stroke="#1d2a25" stroke-width="2" marker-end="url(#c16k)"/>
<polyline points="578,185 615,185 615,315 190,315 190,215 198,215" fill="none" stroke="#2f8f5b" stroke-width="2" marker-end="url(#c16k)"/>
<polyline points="40,200 40,238" fill="none" stroke="#1d2a25" stroke-width="2" marker-end="url(#c16k)"/>
<polyline points="20,253 10,253 10,175 18,175" fill="none" stroke="#1d2a25" stroke-width="2" marker-end="url(#c16k)"/>
<polyline points="125,120 125,58 168,58" fill="none" stroke="#1d2a25" stroke-width="2" marker-end="url(#c16k)"/>
<text x="304" y="140" font-size="13" fill="#1d2a25">rs1</text>
<text x="304" y="184" font-size="13" fill="#1d2a25">rs2</text>
<text x="130" y="100" font-size="13" fill="#1d2a25">操作码</text>
<line x1="250" y1="76" x2="250" y2="120" stroke="#d08a1d" stroke-width="1.5" stroke-dasharray="4,3"/>
<text x="254" y="102" font-size="13" fill="#d08a1d">写寄存器</text>
<line x1="333" y1="58" x2="333" y2="172" stroke="#d08a1d" stroke-width="1.5" stroke-dasharray="4,3"/>
<text x="337" y="102" font-size="13" fill="#d08a1d">选数</text>
<line x1="380" y1="58" x2="380" y2="140" stroke="#d08a1d" stroke-width="1.5" stroke-dasharray="4,3"/>
<text x="384" y="102" font-size="13" fill="#d08a1d">运算</text>
<line x1="485" y1="58" x2="485" y2="120" stroke="#d08a1d" stroke-width="1.5" stroke-dasharray="4,3"/>
<text x="489" y="102" font-size="13" fill="#d08a1d">读写内存</text>
<line x1="569" y1="58" x2="569" y2="150" stroke="#d08a1d" stroke-width="1.5" stroke-dasharray="4,3"/>
<text x="573" y="102" font-size="13" fill="#d08a1d">写回选择</text>
<line x1="290" y1="58" x2="569" y2="58" stroke="#d08a1d" stroke-width="1.5" stroke-dasharray="4,3"/>
<text x="400" y="308" text-anchor="middle" font-size="13" fill="#2f8f5b">写回寄存器 rd</text>
<text x="320" y="334" text-anchor="middle" font-size="13" fill="#1d2a25">实线：数据　　橙色虚线：控制器发出的控制信号</text>
</svg>

## 五个步骤

1. **取指**：用 PC 作地址，从指令存储器读出 32 位指令；同时算出 PC + 4。
2. **译码**：按固定位置拆出各字段，从寄存器堆读出 rs1、rs2 的值，生成立即数；控制器根据操作码算出这条指令的全部控制信号。
3. **执行**：运算器干活：算术指令算结果，访存指令算地址（rs1 + 立即数），分支指令比较两个数并算出跳转目标。
4. **访存**：只有 lw 和 sw 真正用到数据存储器，其他指令这一步什么也不做。
5. **写回**：把结果写进 rd，结果可能来自运算器，也可能来自内存；同时 PC 更新为 PC + 4 或分支目标。

看三条不同的指令怎样走过这五步：

- `add x3, x1, x2`（x1 = 5，x2 = 7）：读出 5 和 7，运算器做加法得 12，访存空闲，把 12 写进 x3。
- `sw x3, 4(x10)`：读出 x10 和 x3，运算器算出地址 x10 + 4，访存时把 x3 的值写到那里；没有写回。
- `beq x1, x2, L`：读出两个数，运算器做减法，看结果是否为零；相等就让 PC 等于跳转目标。不访存，也不写回。

## 控制信号从哪里来

同一套数据通路能执行不同的指令，是因为每条指令让各个开关拨到了不同的位置。主要的控制信号有：

- **写寄存器**：这条指令要不要写 rd；
- **运算器第二个数**：选寄存器 rs2，还是选立即数；
- **运算类型**：加、减、与、或……
- **读内存**、**写内存**；
- **写回来源**：写回运算器的结果，还是内存读出的数；
- **分支**：是否可能改写 PC。

这些信号全部来自**控制器**，而控制器就是一块组合电路：输入是指令的操作码（以及 funct3、funct7），输出是这些信号，本质上是第九课的译码器加几个门。几条典型指令的信号：

| 指令 | 写寄存器 | 第二个数 | 读内存 | 写内存 | 写回来源 | 分支 |
|---|---|---|---|---|---|---|
| add | 1 | 寄存器 | 0 | 0 | 运算器 | 0 |
| addi | 1 | 立即数 | 0 | 0 | 运算器 | 0 |
| lw | 1 | 立即数 | 1 | 0 | 内存 | 0 |
| sw | 0 | 立即数 | 0 | 1 | 无 | 0 |
| beq | 0 | 寄存器 | 0 | 0 | 无 | 1 |

最简单的设计让一条指令在**一个时钟周期**内走完五步，叫单周期处理器。它的时钟周期必须照顾最慢的指令，通常是 lw，它五步都要走。另一种做法是每个周期只走一步，这时控制器就成了第十二课的状态机，从“取指”状态一步步转到“写回”状态，再回到“取指”。

## 常见错误

- 以为控制器自己在“算”：它只负责拨开关，数据是在数据通路里流动和计算的。
- 以为每条指令都要真正用上五步：add 不访存，sw 和 beq 不写回。
- sw 的写寄存器信号必须是 0：它的指令里 rd 的位置放的是立即数的一部分，要是写了，就会把某个寄存器改坏。

### 自测

1. 执行 `addi x5, x5, 1` 时，运算器的两个输入各是什么？
2. 哪些指令会用到数据存储器？
3. 单周期处理器的时钟周期由什么决定？

答案：1. x5 的值和立即数 1。2. 访存指令，如 lw 和 sw。3. 由最慢的指令走完五步所需的时间决定，通常是 lw。""",
        "流水线": """## 洗衣房里的窍门

洗一筐衣服分三步：洗 30 分钟，烘干 30 分钟，叠好 30 分钟。有 4 筐衣服，一筐做完再做下一筐，要 `4 × 90 = 360` 分钟。聪明的做法是：第一筐进烘干机时，第二筐就进洗衣机；第一筐拿去叠时，第二筐进烘干机，第三筐进洗衣机……总共只要 `90 + 3 × 30 = 180` 分钟。

每一筐从头到尾仍要 90 分钟，但**每 30 分钟就有一筐完成**。这就是**流水线**：不让任何一台机器闲着。

## 五级流水线

上一课的五步由不同的部件完成：取指用指令存储器，译码用寄存器堆，执行用运算器……单周期处理器里，一条指令在执行时，取指的部件早就闲着了。流水线让五步**同时处理五条指令**：第 1 条在写回时，第 2 条在访存，第 3 条在执行，第 4 条在译码，第 5 条正在被取出来。

做法是在相邻两步之间加一排寄存器（**流水线寄存器**），保存这条指令走到这一步时的所有中间结果和控制信号。每个时钟上升沿，所有指令一起往前走一步。

<svg viewBox="0 0 640 260" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<text x="176" y="40" text-anchor="middle" font-size="13" fill="#1d2a25">1</text>
<text x="228" y="40" text-anchor="middle" font-size="13" fill="#1d2a25">2</text>
<text x="280" y="40" text-anchor="middle" font-size="13" fill="#1d2a25">3</text>
<text x="332" y="40" text-anchor="middle" font-size="13" fill="#1d2a25">4</text>
<text x="384" y="40" text-anchor="middle" font-size="13" fill="#1d2a25">5</text>
<text x="436" y="40" text-anchor="middle" font-size="13" fill="#1d2a25">6</text>
<text x="488" y="40" text-anchor="middle" font-size="13" fill="#1d2a25">7</text>
<text x="540" y="40" text-anchor="middle" font-size="13" fill="#1d2a25">8</text>
<text x="592" y="40" text-anchor="middle" font-size="13" fill="#1d2a25">9</text>
<text x="140" y="40" text-anchor="end" font-size="13" font-weight="bold" fill="#1d2a25">周期</text>
<text x="12" y="71" font-size="13" fill="#1d2a25">add x1, x2, x3</text>
<rect x="150" y="50" width="52" height="30" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.2"/>
<text x="176" y="70" text-anchor="middle" font-size="13" fill="#1d2a25">取指</text>
<rect x="202" y="50" width="52" height="30" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1.2"/>
<text x="228" y="70" text-anchor="middle" font-size="13" fill="#1d2a25">译码</text>
<rect x="254" y="50" width="52" height="30" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1.2"/>
<text x="280" y="70" text-anchor="middle" font-size="13" fill="#1d2a25">执行</text>
<rect x="306" y="50" width="52" height="30" fill="#f3e3f3" stroke="#1d2a25" stroke-width="1.2"/>
<text x="332" y="70" text-anchor="middle" font-size="13" fill="#1d2a25">访存</text>
<rect x="358" y="50" width="52" height="30" fill="#fbe9e6" stroke="#1d2a25" stroke-width="1.2"/>
<text x="384" y="70" text-anchor="middle" font-size="13" fill="#1d2a25">写回</text>
<text x="12" y="105" font-size="13" fill="#1d2a25">lw x4, 0(x5)</text>
<rect x="202" y="84" width="52" height="30" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.2"/>
<text x="228" y="104" text-anchor="middle" font-size="13" fill="#1d2a25">取指</text>
<rect x="254" y="84" width="52" height="30" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1.2"/>
<text x="280" y="104" text-anchor="middle" font-size="13" fill="#1d2a25">译码</text>
<rect x="306" y="84" width="52" height="30" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1.2"/>
<text x="332" y="104" text-anchor="middle" font-size="13" fill="#1d2a25">执行</text>
<rect x="358" y="84" width="52" height="30" fill="#f3e3f3" stroke="#1d2a25" stroke-width="1.2"/>
<text x="384" y="104" text-anchor="middle" font-size="13" fill="#1d2a25">访存</text>
<rect x="410" y="84" width="52" height="30" fill="#fbe9e6" stroke="#1d2a25" stroke-width="1.2"/>
<text x="436" y="104" text-anchor="middle" font-size="13" fill="#1d2a25">写回</text>
<text x="12" y="139" font-size="13" fill="#1d2a25">sub x6, x7, x8</text>
<rect x="254" y="118" width="52" height="30" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.2"/>
<text x="280" y="138" text-anchor="middle" font-size="13" fill="#1d2a25">取指</text>
<rect x="306" y="118" width="52" height="30" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1.2"/>
<text x="332" y="138" text-anchor="middle" font-size="13" fill="#1d2a25">译码</text>
<rect x="358" y="118" width="52" height="30" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1.2"/>
<text x="384" y="138" text-anchor="middle" font-size="13" fill="#1d2a25">执行</text>
<rect x="410" y="118" width="52" height="30" fill="#f3e3f3" stroke="#1d2a25" stroke-width="1.2"/>
<text x="436" y="138" text-anchor="middle" font-size="13" fill="#1d2a25">访存</text>
<rect x="462" y="118" width="52" height="30" fill="#fbe9e6" stroke="#1d2a25" stroke-width="1.2"/>
<text x="488" y="138" text-anchor="middle" font-size="13" fill="#1d2a25">写回</text>
<text x="12" y="173" font-size="13" fill="#1d2a25">or x9, x2, x3</text>
<rect x="306" y="152" width="52" height="30" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.2"/>
<text x="332" y="172" text-anchor="middle" font-size="13" fill="#1d2a25">取指</text>
<rect x="358" y="152" width="52" height="30" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1.2"/>
<text x="384" y="172" text-anchor="middle" font-size="13" fill="#1d2a25">译码</text>
<rect x="410" y="152" width="52" height="30" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1.2"/>
<text x="436" y="172" text-anchor="middle" font-size="13" fill="#1d2a25">执行</text>
<rect x="462" y="152" width="52" height="30" fill="#f3e3f3" stroke="#1d2a25" stroke-width="1.2"/>
<text x="488" y="172" text-anchor="middle" font-size="13" fill="#1d2a25">访存</text>
<rect x="514" y="152" width="52" height="30" fill="#fbe9e6" stroke="#1d2a25" stroke-width="1.2"/>
<text x="540" y="172" text-anchor="middle" font-size="13" fill="#1d2a25">写回</text>
<text x="12" y="207" font-size="13" fill="#1d2a25">sw x6, 8(x5)</text>
<rect x="358" y="186" width="52" height="30" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.2"/>
<text x="384" y="206" text-anchor="middle" font-size="13" fill="#1d2a25">取指</text>
<rect x="410" y="186" width="52" height="30" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1.2"/>
<text x="436" y="206" text-anchor="middle" font-size="13" fill="#1d2a25">译码</text>
<rect x="462" y="186" width="52" height="30" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1.2"/>
<text x="488" y="206" text-anchor="middle" font-size="13" fill="#1d2a25">执行</text>
<rect x="514" y="186" width="52" height="30" fill="#f3e3f3" stroke="#1d2a25" stroke-width="1.2"/>
<text x="540" y="206" text-anchor="middle" font-size="13" fill="#1d2a25">访存</text>
<rect x="566" y="186" width="52" height="30" fill="#fbe9e6" stroke="#1d2a25" stroke-width="1.2"/>
<text x="592" y="206" text-anchor="middle" font-size="13" fill="#1d2a25">写回</text>
<rect x="358" y="46" width="52" height="174" fill="none" stroke="#d0453a" stroke-width="2.5"/>
<text x="384" y="246" text-anchor="middle" font-size="13" fill="#d0453a">第 5 个周期：五条指令各在一步</text>
</svg>

- 时钟周期只需要照顾**最慢的那一步**，而不是五步之和；
- 流水线装满以后，**每个周期完成一条指令**；
- k 级流水线执行 n 条指令，不出意外时需要 `k + n - 1` 个周期。

举例：单周期处理器每条指令要 1000 皮秒，五步分别用 250、150、200、250、150 皮秒。改成流水线后，时钟周期取最慢的 250 皮秒，每 250 皮秒完成一条，比原来快 4 倍，而不是 5 倍。各步越均衡，流水线的收益越大。

## 冒险：流水线的麻烦

指令之间有依赖时，流水线就不能一个周期接一个周期地顺畅前进了，这叫**冒险**。

**数据冒险**：

```
add x1, x2, x3
sub x4, x1, x5    # 要用上一条刚算出的 x1
```

sub 在译码时就要读 x1，可是 add 要再过三个周期才把 x1 写回。最笨的办法是让 sub 等着，中间塞进几个什么都不做的“气泡”，这叫**停顿**。更好的办法是**旁路**（也叫转发）：add 在执行阶段一算出结果，就直接从运算器的输出送到 sub 的运算器输入，不必绕道寄存器堆。

旁路也有救不了的时候：

```
lw  x1, 0(x2)
add x3, x1, x4    # 紧接着用刚读的数
```

lw 要到访存阶段结束才拿到数据，而 add 在下一个周期的执行阶段就要用，即使有旁路也必须**停顿 1 个周期**。编译器会尽量在两条之间插入一条无关的指令，把这个空当填上。

<svg viewBox="0 0 640 222" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c17g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#2f8f5b"/></marker></defs>
<text x="176" y="30" text-anchor="middle" font-size="13" fill="#1d2a25">1</text>
<text x="228" y="30" text-anchor="middle" font-size="13" fill="#1d2a25">2</text>
<text x="280" y="30" text-anchor="middle" font-size="13" fill="#1d2a25">3</text>
<text x="332" y="30" text-anchor="middle" font-size="13" fill="#1d2a25">4</text>
<text x="384" y="30" text-anchor="middle" font-size="13" fill="#1d2a25">5</text>
<text x="436" y="30" text-anchor="middle" font-size="13" fill="#1d2a25">6</text>
<text x="488" y="30" text-anchor="middle" font-size="13" fill="#1d2a25">7</text>
<text x="140" y="30" text-anchor="end" font-size="13" font-weight="bold" fill="#1d2a25">周期</text>
<text x="12" y="65" font-size="13" fill="#1d2a25">lw  x1, 0(x2)</text>
<rect x="150" y="44" width="52" height="30" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.2"/>
<text x="176" y="64" text-anchor="middle" font-size="13" fill="#1d2a25">取指</text>
<rect x="202" y="44" width="52" height="30" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1.2"/>
<text x="228" y="64" text-anchor="middle" font-size="13" fill="#1d2a25">译码</text>
<rect x="254" y="44" width="52" height="30" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1.2"/>
<text x="280" y="64" text-anchor="middle" font-size="13" fill="#1d2a25">执行</text>
<rect x="306" y="44" width="52" height="30" fill="#f3e3f3" stroke="#1d2a25" stroke-width="1.2"/>
<text x="332" y="64" text-anchor="middle" font-size="13" fill="#1d2a25">访存</text>
<rect x="358" y="44" width="52" height="30" fill="#fbe9e6" stroke="#1d2a25" stroke-width="1.2"/>
<text x="384" y="64" text-anchor="middle" font-size="13" fill="#1d2a25">写回</text>
<text x="12" y="115" font-size="13" fill="#1d2a25">add x3, x1, x4</text>
<rect x="202" y="94" width="52" height="30" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.2"/>
<text x="228" y="114" text-anchor="middle" font-size="13" fill="#1d2a25">取指</text>
<rect x="254" y="94" width="52" height="30" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1.2"/>
<text x="280" y="114" text-anchor="middle" font-size="13" fill="#1d2a25">译码</text>
<rect x="306" y="94" width="52" height="30" fill="#ffffff" stroke="#1d2a25" stroke-width="1.2" stroke-dasharray="4,3"/>
<text x="332" y="114" text-anchor="middle" font-size="13" fill="#8a948f">气泡</text>
<rect x="358" y="94" width="52" height="30" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1.2"/>
<text x="384" y="114" text-anchor="middle" font-size="13" fill="#1d2a25">执行</text>
<rect x="410" y="94" width="52" height="30" fill="#f3e3f3" stroke="#1d2a25" stroke-width="1.2"/>
<text x="436" y="114" text-anchor="middle" font-size="13" fill="#1d2a25">访存</text>
<rect x="462" y="94" width="52" height="30" fill="#fbe9e6" stroke="#1d2a25" stroke-width="1.2"/>
<text x="488" y="114" text-anchor="middle" font-size="13" fill="#1d2a25">写回</text>
<path d="M354,74 C368,100 372,100 384,92" fill="none" stroke="#2f8f5b" stroke-width="2.5" marker-end="url(#c17g)"/>
<text x="320" y="150" text-anchor="middle" font-size="13" fill="#2f8f5b">绿色箭头：x1 的值在访存结束时直接送给执行（旁路）</text>
<text x="332" y="172" text-anchor="middle" font-size="13" fill="#d0453a">虚线格：停顿 1 个周期</text>
<text x="320" y="208" text-anchor="middle" fill="#1d2a25">lw 的数据要等访存结束才有，紧跟着的 add 只能等一个周期</text>
</svg>

**控制冒险**：beq 要到执行阶段才知道跳不跳，这时后面两条指令已经被取进来了。如果要跳，它们就是不该执行的，只能作废（清空），白白浪费 2 个周期。

**结构冒险**：两条指令在同一个周期要用同一个部件，比如只有一个存储器，一条在取指、一条在访存。办法是把指令和数据分开存放。

## 分支预测

程序里大约每五六条指令就有一条分支，每次都干等着就太亏了。处理器的办法是**猜**：取指时就预测这条分支跳不跳，按猜的方向接着取指令。猜对了，一点不耽误；猜错了，才把取错的指令清空。

最常见的预测器给每条分支配一个 2 位的计数器，记住它最近的表现：跳一次加 1、不跳减 1，到 3 封顶、到 0 为止，计数为 2 或 3 就预测“跳”。一个执行 100 次的循环，末尾的分支前 99 次都跳，最后一次不跳，2 位计数器只会在最后一次猜错，再进入这个循环时仍猜“跳”。今天处理器的预测器更复杂，准确率普遍在 95% 以上。

这很重要，因为现代处理器的流水线有十几级，猜错一次要损失十几个周期。

## 常见错误

- 以为流水线让每条指令跑得更快：单条指令的时间不变甚至略长，变的是每个周期完成的指令数。
- 以为 k 级流水线一定快 k 倍：各步不均衡、冒险造成的停顿、流水线寄存器本身的延迟，都会打折扣。
- 以为有了旁路就不用停顿：lw 之后马上用结果仍要停 1 个周期。

### 自测

1. 五级流水线执行 10 条没有冒险的指令，需要几个周期？
2. 若 25% 的指令是 lw，其中 40% 紧接着就被使用，每次停顿 1 个周期，平均每条指令几个周期？
3. 为什么流水线越深，猜错分支的代价越大？

答案：1. `5 + 10 - 1 = 14` 个。2. `1 + 0.25 × 0.4 × 1 = 1.1` 个。3. 分支在越靠后的级才确定，期间取进来的错误指令越多，都要清空。""",
        "缓存": """## 书桌和图书馆

写一篇论文，要查很多书。全放在图书馆里，每查一次都要跑一趟，太慢；聪明的做法是把最近常用的几本搬到书桌上。而且你去书架拿第 3 卷时，往往会顺手把第 4、5 卷也拿上，因为很可能马上就要用。

处理器面对的正是这个问题。今天的处理器一个时钟周期约 0.3 纳秒，而从内存条读一次数据要七八十纳秒，相当于干等两三百个周期。**缓存**就是处理器的“书桌”：芯片内部一小块又快又贵的 SRAM，存放最近用过的内存内容的副本。

## 局部性原理

缓存之所以有效，是因为程序访问内存有规律，叫**局部性**：

- **时间局部性**：刚用过的数据，很可能很快再用。循环里的计数变量、循环本身的指令，每一圈都要用。
- **空间局部性**：刚用过的数据，它旁边的数据很可能很快会用。数组元素一个挨一个地访问，指令也是一条接一条地执行。

## 缓存行、命中与失效

缓存不是一个字节一个字节地存，而是一块一块地存，每块叫一个**缓存行**，通常 64 字节。要读某个地址时：

- 数据已经在缓存里，叫**命中**，几个周期就拿到；
- 不在，叫**失效**（也叫缺失），就要去下一级甚至内存把**整个缓存行**搬进来，同时把这次要的数据交给处理器。搬整行正是为了利用空间局部性。

怎样快速判断在不在？把地址切成三段：

- **偏移**：在缓存行里的第几个字节，64 字节的行要 6 位；
- **索引**：该放在缓存的第几行；
- **标签**：剩下的高位，存在缓存行旁边，用来核对“这一行里放的到底是不是我要的那块”。

<svg viewBox="0 0 640 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c18k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<text x="40" y="26" font-weight="bold" fill="#1d2a25">要读的地址：</text>
<rect x="40" y="38" width="250" height="34" fill="#fbf0dd" stroke="#1d2a25" stroke-width="2"/>
<text x="165" y="60" text-anchor="middle" fill="#1d2a25">标签</text>
<rect x="290" y="38" width="150" height="34" fill="#e3edf9" stroke="#1d2a25" stroke-width="2"/>
<text x="365" y="60" text-anchor="middle" fill="#1d2a25">索引</text>
<rect x="440" y="38" width="110" height="34" fill="#e3f1e8" stroke="#1d2a25" stroke-width="2"/>
<text x="495" y="60" text-anchor="middle" fill="#1d2a25">偏移（6 位）</text>
<text x="60" y="120" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">有效</text>
<text x="165" y="120" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">标签</text>
<text x="400" y="120" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">数据（64 字节）</text>
<rect x="40" y="128" width="40" height="28" fill="#ffffff" stroke="#1d2a25"/>
<rect x="80" y="128" width="170" height="28" fill="#ffffff" stroke="#1d2a25"/>
<rect x="250" y="128" width="300" height="28" fill="#ffffff" stroke="#1d2a25"/>
<text x="60" y="147" text-anchor="middle" font-size="13" fill="#1d2a25">1</text>
<rect x="40" y="156" width="40" height="28" fill="#ffffff" stroke="#1d2a25"/>
<rect x="80" y="156" width="170" height="28" fill="#ffffff" stroke="#1d2a25"/>
<rect x="250" y="156" width="300" height="28" fill="#ffffff" stroke="#1d2a25"/>
<text x="60" y="175" text-anchor="middle" font-size="13" fill="#1d2a25">0</text>
<rect x="40" y="184" width="40" height="28" fill="#ffffff" stroke="#1d2a25"/>
<rect x="80" y="184" width="170" height="28" fill="#ffffff" stroke="#1d2a25"/>
<rect x="250" y="184" width="300" height="28" fill="#ffffff" stroke="#1d2a25"/>
<text x="60" y="203" text-anchor="middle" font-size="13" fill="#1d2a25">1</text>
<rect x="40" y="212" width="40" height="28" fill="#ffffff" stroke="#1d2a25"/>
<rect x="80" y="212" width="170" height="28" fill="#ffffff" stroke="#1d2a25"/>
<rect x="250" y="212" width="300" height="28" fill="#ffffff" stroke="#1d2a25"/>
<text x="60" y="231" text-anchor="middle" font-size="13" fill="#1d2a25">1</text>
<rect x="40" y="240" width="40" height="28" fill="#fff6d8" stroke="#1d2a25"/>
<rect x="80" y="240" width="170" height="28" fill="#fff6d8" stroke="#1d2a25"/>
<rect x="250" y="240" width="300" height="28" fill="#fff6d8" stroke="#1d2a25"/>
<text x="60" y="259" text-anchor="middle" font-size="13" fill="#1d2a25">1</text>
<polyline points="365,72 365,96 590,96 590,254 556,254" fill="none" stroke="#3a7bd5" stroke-width="2" marker-end="url(#c18k)"/>
<text x="598" y="190" font-size="13" fill="#3a7bd5">索引</text>
<text x="598" y="208" font-size="13" fill="#3a7bd5">选中</text>
<text x="598" y="226" font-size="13" fill="#3a7bd5">一行</text>
<circle cx="165" cy="302" r="16" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<text x="165" y="308" text-anchor="middle" font-size="16" font-weight="bold" fill="#1d2a25">=</text>
<polyline points="165,268 165,284" fill="none" stroke="#1d2a25" stroke-width="2" marker-end="url(#c18k)"/>
<polyline points="20,55 20,302 147,302" fill="none" stroke="#d08a1d" stroke-width="2" marker-end="url(#c18k)"/>
<line x1="40" y1="55" x2="20" y2="55" stroke="#d08a1d" stroke-width="2"/>
<text x="190" y="298" font-size="13" fill="#2f8f5b">标签相同且有效 → 命中，按偏移取出字节</text>
<text x="190" y="318" font-size="13" fill="#d0453a">否则 → 失效，从内存搬来整行</text>
</svg>

例如地址 `0x1234`：低 6 位是 `0x34`，即行内第 52 个字节，这一行从 `0x1200` 开始。

缓存满了，新来的行要挤掉一个旧行，一般挤掉**最久没用**的那个。写数据时通常先只改缓存，给这一行做个“改过”的记号，等它被挤出去时再写回内存。

衡量缓存好坏看**平均访问时间**：

`平均访问时间 = 命中时间 + 失效率 × 失效代价`

命中要 1 纳秒、失效要多花 80 纳秒时，失效率从 2% 降到 1%，平均时间就从 2.6 纳秒降到 1.8 纳秒。失效率的一点点变化，影响非常大。

所以处理器有好几级缓存：每个核心有自己的一级缓存（几十 KiB，约 1 纳秒）和二级缓存（约 1 MiB，几纳秒），所有核心共享三级缓存（几十 MiB，十几纳秒）。越靠近核心越小越快。

## 为什么顺着数组访问快得多

C 语言把二维数组 `int a[1024][1024]` **一行接一行**地存放在内存里：`a[0][0]`、`a[0][1]`……`a[0][1023]`，然后才是 `a[1][0]`。

- **按行遍历**（外层循环是行，内层是列）：相邻两次访问的地址只差 4 字节。一个 64 字节的缓存行装 16 个整数，失效一次换来后面 15 次命中。处理器还会发现“地址在稳定地递增”，提前把后面的行搬进来，这叫**预取**，于是几乎次次命中。
- **按列遍历**（外层是列，内层是行）：相邻两次访问相差一整行，`1024 × 4 = 4096` 字节，每次都落在不同的缓存行上。一列要碰 1024 个缓存行，共 64 KiB，比一级缓存还大，等到访问下一列时，这些行早被挤掉了，于是几乎次次失效。

<svg viewBox="0 0 640 250" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c18r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d0453a"/></marker></defs>
<text x="165" y="24" text-anchor="middle" font-weight="bold" fill="#2f8f5b">按行遍历：快</text>
<rect x="30" y="40" width="34" height="34" fill="#e3edf9" stroke="#9aa5a0"/>
<rect x="64" y="40" width="34" height="34" fill="#e3edf9" stroke="#9aa5a0"/>
<rect x="98" y="40" width="34" height="34" fill="#e3edf9" stroke="#9aa5a0"/>
<rect x="132" y="40" width="34" height="34" fill="#e3edf9" stroke="#9aa5a0"/>
<rect x="166" y="40" width="34" height="34" fill="#fbf0dd" stroke="#9aa5a0"/>
<rect x="200" y="40" width="34" height="34" fill="#fbf0dd" stroke="#9aa5a0"/>
<rect x="234" y="40" width="34" height="34" fill="#fbf0dd" stroke="#9aa5a0"/>
<rect x="268" y="40" width="34" height="34" fill="#fbf0dd" stroke="#9aa5a0"/>
<rect x="30" y="40" width="136" height="34" fill="none" stroke="#1d2a25" stroke-width="2"/>
<rect x="166" y="40" width="136" height="34" fill="none" stroke="#1d2a25" stroke-width="2"/>
<rect x="30" y="74" width="34" height="34" fill="#e3edf9" stroke="#9aa5a0"/>
<rect x="64" y="74" width="34" height="34" fill="#e3edf9" stroke="#9aa5a0"/>
<rect x="98" y="74" width="34" height="34" fill="#e3edf9" stroke="#9aa5a0"/>
<rect x="132" y="74" width="34" height="34" fill="#e3edf9" stroke="#9aa5a0"/>
<rect x="166" y="74" width="34" height="34" fill="#fbf0dd" stroke="#9aa5a0"/>
<rect x="200" y="74" width="34" height="34" fill="#fbf0dd" stroke="#9aa5a0"/>
<rect x="234" y="74" width="34" height="34" fill="#fbf0dd" stroke="#9aa5a0"/>
<rect x="268" y="74" width="34" height="34" fill="#fbf0dd" stroke="#9aa5a0"/>
<rect x="30" y="74" width="136" height="34" fill="none" stroke="#1d2a25" stroke-width="2"/>
<rect x="166" y="74" width="136" height="34" fill="none" stroke="#1d2a25" stroke-width="2"/>
<rect x="30" y="108" width="34" height="34" fill="#e3edf9" stroke="#9aa5a0"/>
<rect x="64" y="108" width="34" height="34" fill="#e3edf9" stroke="#9aa5a0"/>
<rect x="98" y="108" width="34" height="34" fill="#e3edf9" stroke="#9aa5a0"/>
<rect x="132" y="108" width="34" height="34" fill="#e3edf9" stroke="#9aa5a0"/>
<rect x="166" y="108" width="34" height="34" fill="#fbf0dd" stroke="#9aa5a0"/>
<rect x="200" y="108" width="34" height="34" fill="#fbf0dd" stroke="#9aa5a0"/>
<rect x="234" y="108" width="34" height="34" fill="#fbf0dd" stroke="#9aa5a0"/>
<rect x="268" y="108" width="34" height="34" fill="#fbf0dd" stroke="#9aa5a0"/>
<rect x="30" y="108" width="136" height="34" fill="none" stroke="#1d2a25" stroke-width="2"/>
<rect x="166" y="108" width="136" height="34" fill="none" stroke="#1d2a25" stroke-width="2"/>
<rect x="30" y="142" width="34" height="34" fill="#e3edf9" stroke="#9aa5a0"/>
<rect x="64" y="142" width="34" height="34" fill="#e3edf9" stroke="#9aa5a0"/>
<rect x="98" y="142" width="34" height="34" fill="#e3edf9" stroke="#9aa5a0"/>
<rect x="132" y="142" width="34" height="34" fill="#e3edf9" stroke="#9aa5a0"/>
<rect x="166" y="142" width="34" height="34" fill="#fbf0dd" stroke="#9aa5a0"/>
<rect x="200" y="142" width="34" height="34" fill="#fbf0dd" stroke="#9aa5a0"/>
<rect x="234" y="142" width="34" height="34" fill="#fbf0dd" stroke="#9aa5a0"/>
<rect x="268" y="142" width="34" height="34" fill="#fbf0dd" stroke="#9aa5a0"/>
<rect x="30" y="142" width="136" height="34" fill="none" stroke="#1d2a25" stroke-width="2"/>
<rect x="166" y="142" width="136" height="34" fill="none" stroke="#1d2a25" stroke-width="2"/>
<line x1="38" y1="57" x2="296" y2="57" stroke="#2f8f5b" stroke-width="2.5" marker-end="url(#c18r)"/>
<line x1="38" y1="91" x2="296" y2="91" stroke="#2f8f5b" stroke-width="2.5" marker-end="url(#c18r)"/>
<line x1="38" y1="125" x2="296" y2="125" stroke="#2f8f5b" stroke-width="2.5" marker-end="url(#c18r)"/>
<line x1="38" y1="159" x2="296" y2="159" stroke="#2f8f5b" stroke-width="2.5" marker-end="url(#c18r)"/>
<text x="166" y="200" text-anchor="middle" font-size="13" fill="#1d2a25">每 4 次访问才失效 1 次</text>
<text x="475" y="24" text-anchor="middle" font-weight="bold" fill="#d0453a">按列遍历：慢</text>
<rect x="340" y="40" width="34" height="34" fill="#e3edf9" stroke="#9aa5a0"/>
<rect x="374" y="40" width="34" height="34" fill="#e3edf9" stroke="#9aa5a0"/>
<rect x="408" y="40" width="34" height="34" fill="#e3edf9" stroke="#9aa5a0"/>
<rect x="442" y="40" width="34" height="34" fill="#e3edf9" stroke="#9aa5a0"/>
<rect x="476" y="40" width="34" height="34" fill="#fbf0dd" stroke="#9aa5a0"/>
<rect x="510" y="40" width="34" height="34" fill="#fbf0dd" stroke="#9aa5a0"/>
<rect x="544" y="40" width="34" height="34" fill="#fbf0dd" stroke="#9aa5a0"/>
<rect x="578" y="40" width="34" height="34" fill="#fbf0dd" stroke="#9aa5a0"/>
<rect x="340" y="40" width="136" height="34" fill="none" stroke="#1d2a25" stroke-width="2"/>
<rect x="476" y="40" width="136" height="34" fill="none" stroke="#1d2a25" stroke-width="2"/>
<rect x="340" y="74" width="34" height="34" fill="#e3edf9" stroke="#9aa5a0"/>
<rect x="374" y="74" width="34" height="34" fill="#e3edf9" stroke="#9aa5a0"/>
<rect x="408" y="74" width="34" height="34" fill="#e3edf9" stroke="#9aa5a0"/>
<rect x="442" y="74" width="34" height="34" fill="#e3edf9" stroke="#9aa5a0"/>
<rect x="476" y="74" width="34" height="34" fill="#fbf0dd" stroke="#9aa5a0"/>
<rect x="510" y="74" width="34" height="34" fill="#fbf0dd" stroke="#9aa5a0"/>
<rect x="544" y="74" width="34" height="34" fill="#fbf0dd" stroke="#9aa5a0"/>
<rect x="578" y="74" width="34" height="34" fill="#fbf0dd" stroke="#9aa5a0"/>
<rect x="340" y="74" width="136" height="34" fill="none" stroke="#1d2a25" stroke-width="2"/>
<rect x="476" y="74" width="136" height="34" fill="none" stroke="#1d2a25" stroke-width="2"/>
<rect x="340" y="108" width="34" height="34" fill="#e3edf9" stroke="#9aa5a0"/>
<rect x="374" y="108" width="34" height="34" fill="#e3edf9" stroke="#9aa5a0"/>
<rect x="408" y="108" width="34" height="34" fill="#e3edf9" stroke="#9aa5a0"/>
<rect x="442" y="108" width="34" height="34" fill="#e3edf9" stroke="#9aa5a0"/>
<rect x="476" y="108" width="34" height="34" fill="#fbf0dd" stroke="#9aa5a0"/>
<rect x="510" y="108" width="34" height="34" fill="#fbf0dd" stroke="#9aa5a0"/>
<rect x="544" y="108" width="34" height="34" fill="#fbf0dd" stroke="#9aa5a0"/>
<rect x="578" y="108" width="34" height="34" fill="#fbf0dd" stroke="#9aa5a0"/>
<rect x="340" y="108" width="136" height="34" fill="none" stroke="#1d2a25" stroke-width="2"/>
<rect x="476" y="108" width="136" height="34" fill="none" stroke="#1d2a25" stroke-width="2"/>
<rect x="340" y="142" width="34" height="34" fill="#e3edf9" stroke="#9aa5a0"/>
<rect x="374" y="142" width="34" height="34" fill="#e3edf9" stroke="#9aa5a0"/>
<rect x="408" y="142" width="34" height="34" fill="#e3edf9" stroke="#9aa5a0"/>
<rect x="442" y="142" width="34" height="34" fill="#e3edf9" stroke="#9aa5a0"/>
<rect x="476" y="142" width="34" height="34" fill="#fbf0dd" stroke="#9aa5a0"/>
<rect x="510" y="142" width="34" height="34" fill="#fbf0dd" stroke="#9aa5a0"/>
<rect x="544" y="142" width="34" height="34" fill="#fbf0dd" stroke="#9aa5a0"/>
<rect x="578" y="142" width="34" height="34" fill="#fbf0dd" stroke="#9aa5a0"/>
<rect x="340" y="142" width="136" height="34" fill="none" stroke="#1d2a25" stroke-width="2"/>
<rect x="476" y="142" width="136" height="34" fill="none" stroke="#1d2a25" stroke-width="2"/>
<line x1="357" y1="46" x2="357" y2="172" stroke="#d0453a" stroke-width="2.5" marker-end="url(#c18r)"/>
<line x1="391" y1="46" x2="391" y2="172" stroke="#d0453a" stroke-width="2.5" marker-end="url(#c18r)"/>
<line x1="425" y1="46" x2="425" y2="172" stroke="#d0453a" stroke-width="2.5" marker-end="url(#c18r)"/>
<text x="540" y="112" text-anchor="middle" font-size="16" fill="#1d2a25">…</text>
<text x="476" y="200" text-anchor="middle" font-size="13" fill="#1d2a25">每次访问都换一个缓存行</text>
<text x="320" y="236" text-anchor="middle" font-size="13" fill="#1d2a25">示意：一行 8 个元素，粗框是一个缓存行（这里画成 4 个元素，实际常是 16 个）</text>
</svg>

两种写法做的加法次数完全一样，实际运行时间却可能相差好几倍。同样的道理，数组比链表快：链表的节点散落在内存各处，每跳一个节点都可能失效一次。

## 常见错误

- 以为缓存越大越好：缓存越大，查找越慢，所以才分成好几级。
- 以为只要运算次数一样，速度就一样：访问内存的顺序往往比运算次数更重要。
- 以为缓存需要程序员手动管理：缓存由硬件自动管理，程序员要做的是让数据的访问顺序“对缓存友好”。

### 自测

1. 循环里每圈都用到的计数变量体现了哪种局部性？
2. 缓存行 64 字节，地址 `0x2A47` 在缓存行内的偏移是多少？这一行从哪里开始？
3. 为什么按列遍历一个很大的二维数组慢？

答案：1. 时间局部性。2. 低 6 位是 `0x07`，偏移 7；这一行从 `0x2A40` 开始。3. 每次访问都跳过一整行的距离，落在新的缓存行上，几乎次次失效。""",
        "现代处理器的加速手段": """## 一位厨师和一个后厨

一位厨师做一桌菜，再麻利也有极限。想更快，有几条路：让他同时用两只手、两个灶（一次干几件事）；等汤炖着的时候先去切菜（不按菜谱顺序，谁准备好了先做谁）；一刀切下去切出八片（一个动作处理一批材料）；再请三位厨师一起做（多人分工）。

今天的处理器把这几招全用上了。先看用什么来衡量“快”。

## 性能方程

程序运行的时间由三个因素相乘：

`时间 = 指令数 × CPI ÷ 主频`

- **指令数**：程序一共要执行多少条指令，取决于算法、编译器和指令集；
- **CPI**：平均每条指令要几个时钟周期。它的倒数叫 **IPC**，即每个周期完成几条指令；
- **主频**：每秒多少个时钟周期，单位赫兹。

例如一个程序要执行 2 × 10^9 条指令，CPI 为 0.8，主频 4 GHz，用时 `2 × 10^9 × 0.8 ÷ (4 × 10^9) = 0.4` 秒。

三个因素要一起看，只比主频没有意义。2005 年前后，主频就停在了 3 到 5 GHz 附近：第六课说过，功耗大约正比于 `C × V^2 × f`，再提高频率芯片就热得受不了。此后性能的提升，主要靠降低 CPI 和并行。

## 多发射：一个周期干几件事

流水线让每个周期完成一条指令，CPI 最好也只能是 1。**多发射**（超标量）处理器有好几套译码器和运算器，每个周期同时取出、执行好几条**互不依赖**的指令。今天的高性能核心一个周期能发射 6 到 8 条以上，CPI 可以小于 1，也就是 IPC 大于 1。

## 乱序执行：谁准备好了谁先做

上一课的流水线按程序顺序执行，一条指令卡住，后面全得等：

```
lw   t0, 0(a0)     # 缓存失效，要等上百个周期
add  t1, t0, t2    # 需要 t0，只能等
addi a1, a1, 1     # 和上面两条无关
mul  t3, a2, a3    # 也无关
```

**乱序执行**的处理器把取来的指令放进一个等待区，**哪条的操作数准备好了就先执行哪条**：等 lw 的时候，addi 和 mul 早已算完。为了不出错，结果先暂存起来，最后仍**按原来的顺序提交**，所以程序看到的效果和顺序执行完全一样。它还会把指令里的寄存器名换成内部更多的“物理寄存器”，叫**寄存器重命名**，消除只是因为重复使用同一个寄存器名而产生的假依赖。

配合上一课的分支预测，处理器能沿着猜测的方向提前执行几百条指令，猜错了再全部作废。

## 向量指令：一条指令算一批数

**向量指令**（又叫 SIMD，单指令多数据）用很宽的寄存器一次装好几个数：一个 256 位的寄存器能装 8 个 32 位的浮点数，一条向量加法就同时做 8 次加法。x86 的 AVX、ARM 的 NEON、RISC-V 的 V 扩展都是这类指令。图像处理、音视频编解码、矩阵运算，都是“对一大批数据做同样的事”，特别适合它。

<svg viewBox="0 0 640 342" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c19k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<text x="160" y="24" text-anchor="middle" font-weight="bold" fill="#1d2a25">普通加法：一次一对</text>
<text x="480" y="24" text-anchor="middle" font-weight="bold" fill="#1d2a25">向量加法：一条指令做 8 对</text>
<rect x="120" y="44" width="34" height="30" fill="#e3edf9" stroke="#1d2a25"/>
<text x="137" y="64" text-anchor="middle" fill="#1d2a25">a</text>
<text x="170" y="64" text-anchor="middle" fill="#1d2a25">+</text>
<rect x="186" y="44" width="34" height="30" fill="#fbf0dd" stroke="#1d2a25"/>
<text x="203" y="64" text-anchor="middle" fill="#1d2a25">b</text>
<line x1="170" y1="78" x2="170" y2="104" stroke="#1d2a25" stroke-width="2" marker-end="url(#c19k)"/>
<rect x="153" y="108" width="34" height="30" fill="#e3f1e8" stroke="#1d2a25"/>
<text x="170" y="128" text-anchor="middle" fill="#1d2a25">c</text>
<rect x="336" y="44" width="34" height="30" fill="#e3edf9" stroke="#1d2a25"/>
<rect x="370" y="44" width="34" height="30" fill="#e3edf9" stroke="#1d2a25"/>
<rect x="404" y="44" width="34" height="30" fill="#e3edf9" stroke="#1d2a25"/>
<rect x="438" y="44" width="34" height="30" fill="#e3edf9" stroke="#1d2a25"/>
<rect x="472" y="44" width="34" height="30" fill="#e3edf9" stroke="#1d2a25"/>
<rect x="506" y="44" width="34" height="30" fill="#e3edf9" stroke="#1d2a25"/>
<rect x="540" y="44" width="34" height="30" fill="#e3edf9" stroke="#1d2a25"/>
<rect x="574" y="44" width="34" height="30" fill="#e3edf9" stroke="#1d2a25"/>
<text x="326" y="64" text-anchor="end" font-weight="bold" fill="#1d2a25">A</text>
<rect x="336" y="88" width="34" height="30" fill="#fbf0dd" stroke="#1d2a25"/>
<rect x="370" y="88" width="34" height="30" fill="#fbf0dd" stroke="#1d2a25"/>
<rect x="404" y="88" width="34" height="30" fill="#fbf0dd" stroke="#1d2a25"/>
<rect x="438" y="88" width="34" height="30" fill="#fbf0dd" stroke="#1d2a25"/>
<rect x="472" y="88" width="34" height="30" fill="#fbf0dd" stroke="#1d2a25"/>
<rect x="506" y="88" width="34" height="30" fill="#fbf0dd" stroke="#1d2a25"/>
<rect x="540" y="88" width="34" height="30" fill="#fbf0dd" stroke="#1d2a25"/>
<rect x="574" y="88" width="34" height="30" fill="#fbf0dd" stroke="#1d2a25"/>
<text x="326" y="108" text-anchor="end" font-weight="bold" fill="#1d2a25">B</text>
<rect x="336" y="138" width="34" height="30" fill="#e3f1e8" stroke="#1d2a25"/>
<rect x="370" y="138" width="34" height="30" fill="#e3f1e8" stroke="#1d2a25"/>
<rect x="404" y="138" width="34" height="30" fill="#e3f1e8" stroke="#1d2a25"/>
<rect x="438" y="138" width="34" height="30" fill="#e3f1e8" stroke="#1d2a25"/>
<rect x="472" y="138" width="34" height="30" fill="#e3f1e8" stroke="#1d2a25"/>
<rect x="506" y="138" width="34" height="30" fill="#e3f1e8" stroke="#1d2a25"/>
<rect x="540" y="138" width="34" height="30" fill="#e3f1e8" stroke="#1d2a25"/>
<rect x="574" y="138" width="34" height="30" fill="#e3f1e8" stroke="#1d2a25"/>
<text x="326" y="158" text-anchor="end" font-weight="bold" fill="#1d2a25">C</text>
<text x="300" y="88" text-anchor="middle" font-size="18" fill="#1d2a25">+</text>
<line x1="472" y1="120" x2="472" y2="136" stroke="#1d2a25" stroke-width="2" marker-end="url(#c19k)"/>
<text x="472" y="186" text-anchor="middle" font-size="13" fill="#1d2a25">256 位寄存器 = 8 个 32 位数</text>
<rect x="40" y="206" width="560" height="124" rx="8" fill="#f4f7f5" stroke="#1d2a25" stroke-width="2"/>
<text x="52" y="226" font-size="13" font-weight="bold" fill="#1d2a25">一块多核芯片</text>
<rect x="60" y="234" width="112" height="48" rx="5" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.5"/>
<text x="116" y="254" text-anchor="middle" font-size="13" fill="#1d2a25">核心 1</text>
<text x="116" y="274" text-anchor="middle" font-size="13" fill="#1d2a25">一、二级缓存</text>
<rect x="192" y="234" width="112" height="48" rx="5" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.5"/>
<text x="248" y="254" text-anchor="middle" font-size="13" fill="#1d2a25">核心 2</text>
<text x="248" y="274" text-anchor="middle" font-size="13" fill="#1d2a25">一、二级缓存</text>
<rect x="324" y="234" width="112" height="48" rx="5" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.5"/>
<text x="380" y="254" text-anchor="middle" font-size="13" fill="#1d2a25">核心 3</text>
<text x="380" y="274" text-anchor="middle" font-size="13" fill="#1d2a25">一、二级缓存</text>
<rect x="456" y="234" width="112" height="48" rx="5" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.5"/>
<text x="512" y="254" text-anchor="middle" font-size="13" fill="#1d2a25">核心 4</text>
<text x="512" y="274" text-anchor="middle" font-size="13" fill="#1d2a25">一、二级缓存</text>
<rect x="60" y="292" width="508" height="28" rx="5" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1.5"/>
<text x="314" y="311" text-anchor="middle" font-size="13" fill="#1d2a25">共享的三级缓存 → 内存</text>
</svg>

## 多核：请更多厨师

一块芯片上放好几个完整的处理器核心，各自执行一段程序，共享三级缓存和内存。手机芯片常有 8 个核，服务器芯片有上百个。

但程序必须能拆成可以同时做的几份。**阿姆达尔定律**说：如果程序中比例为 p 的部分能被 n 个核平分，其余部分只能一个核做，那么

`加速比 = 1 ÷ ((1 - p) + p ÷ n)`

p = 0.9、n = 16 时，加速比 `= 1 ÷ (0.1 + 0.05625) ≈ 6.4`，远不到 16 倍。核再多，也不会超过 `1 ÷ (1 - p) = 10` 倍：**不能并行的那一部分决定了上限**。

<svg viewBox="0 0 640 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<line x1="70" y1="250" x2="560" y2="250" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="70" y1="250" x2="70" y2="24" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="70.0" y1="250" x2="70.0" y2="256" stroke="#1d2a25"/>
<text x="70" y="272" text-anchor="middle" font-size="13" fill="#1d2a25">1</text>
<line x1="166.0" y1="250" x2="166.0" y2="256" stroke="#1d2a25"/>
<text x="166" y="272" text-anchor="middle" font-size="13" fill="#1d2a25">4</text>
<line x1="262.0" y1="250" x2="262.0" y2="256" stroke="#1d2a25"/>
<text x="262" y="272" text-anchor="middle" font-size="13" fill="#1d2a25">16</text>
<line x1="358.0" y1="250" x2="358.0" y2="256" stroke="#1d2a25"/>
<text x="358" y="272" text-anchor="middle" font-size="13" fill="#1d2a25">64</text>
<line x1="454.0" y1="250" x2="454.0" y2="256" stroke="#1d2a25"/>
<text x="454" y="272" text-anchor="middle" font-size="13" fill="#1d2a25">256</text>
<line x1="550.0" y1="250" x2="550.0" y2="256" stroke="#1d2a25"/>
<text x="550" y="272" text-anchor="middle" font-size="13" fill="#1d2a25">1024</text>
<line x1="64" y1="250.0" x2="70" y2="250.0" stroke="#1d2a25"/>
<text x="58" y="255" text-anchor="end" font-size="13" fill="#1d2a25">0</text>
<line x1="64" y1="195.0" x2="70" y2="195.0" stroke="#1d2a25"/>
<text x="58" y="200" text-anchor="end" font-size="13" fill="#1d2a25">5</text>
<line x1="64" y1="140.0" x2="70" y2="140.0" stroke="#1d2a25"/>
<text x="58" y="145" text-anchor="end" font-size="13" fill="#1d2a25">10</text>
<line x1="64" y1="85.0" x2="70" y2="85.0" stroke="#1d2a25"/>
<text x="58" y="90" text-anchor="end" font-size="13" fill="#1d2a25">15</text>
<line x1="64" y1="30.0" x2="70" y2="30.0" stroke="#1d2a25"/>
<text x="58" y="35" text-anchor="end" font-size="13" fill="#1d2a25">20</text>
<polyline points="70.0,239.0 74.8,238.6 79.6,238.2 84.4,237.9 89.2,237.5 94.0,237.1 98.8,236.7 103.6,236.4 108.4,236.0 113.2,235.7 118.0,235.3 122.8,235.0 127.6,234.7 132.4,234.4 137.2,234.0 142.0,233.7 146.8,233.5 151.6,233.2 156.4,232.9 161.2,232.6 166.0,232.4 170.8,232.2 175.6,231.9 180.4,231.7 185.2,231.5 190.0,231.3 194.8,231.1 199.6,230.9 204.4,230.8 209.2,230.6 214.0,230.4 218.8,230.3 223.6,230.2 228.4,230.0 233.2,229.9 238.0,229.8 242.8,229.7 247.6,229.6 252.4,229.5 257.2,229.4 262.0,229.3 266.8,229.2 271.6,229.1 276.4,229.1 281.2,229.0 286.0,228.9 290.8,228.9 295.6,228.8 300.4,228.8 305.2,228.7 310.0,228.7 314.8,228.6 319.6,228.6 324.4,228.5 329.2,228.5 334.0,228.5 338.8,228.4 343.6,228.4 348.4,228.4 353.2,228.4 358.0,228.3 362.8,228.3 367.6,228.3 372.4,228.3 377.2,228.3 382.0,228.2 386.8,228.2 391.6,228.2 396.4,228.2 401.2,228.2 406.0,228.2 410.8,228.2 415.6,228.1 420.4,228.1 425.2,228.1 430.0,228.1 434.8,228.1 439.6,228.1 444.4,228.1 449.2,228.1 454.0,228.1 458.8,228.1 463.6,228.1 468.4,228.1 473.2,228.1 478.0,228.1 482.8,228.1 487.6,228.1 492.4,228.0 497.2,228.0 502.0,228.0 506.8,228.0 511.6,228.0 516.4,228.0 521.2,228.0 526.0,228.0 530.8,228.0 535.6,228.0 540.4,228.0 545.2,228.0 550.0,228.0" fill="none" stroke="#d0453a" stroke-width="2.5"/>
<line x1="70" y1="228.0" x2="560" y2="228.0" stroke="#d0453a" stroke-dasharray="4,4"/>
<text x="564" y="233.021" font-size="13" fill="#d0453a">p = 0.5</text>
<polyline points="70.0,239.0 74.8,238.3 79.6,237.5 84.4,236.8 89.2,235.9 94.0,235.1 98.8,234.1 103.6,233.2 108.4,232.2 113.2,231.1 118.0,230.0 122.8,228.8 127.6,227.6 132.4,226.4 137.2,225.1 142.0,223.7 146.8,222.3 151.6,220.8 156.4,219.3 161.2,217.8 166.0,216.2 170.8,214.5 175.6,212.8 180.4,211.1 185.2,209.3 190.0,207.5 194.8,205.7 199.6,203.9 204.4,202.0 209.2,200.1 214.0,198.2 218.8,196.3 223.6,194.4 228.4,192.5 233.2,190.6 238.0,188.7 242.8,186.9 247.6,185.0 252.4,183.2 257.2,181.4 262.0,179.6 266.8,177.9 271.6,176.2 276.4,174.5 281.2,172.9 286.0,171.3 290.8,169.8 295.6,168.3 300.4,166.9 305.2,165.5 310.0,164.1 314.8,162.9 319.6,161.6 324.4,160.5 329.2,159.3 334.0,158.2 338.8,157.2 343.6,156.2 348.4,155.3 353.2,154.4 358.0,153.6 362.8,152.8 367.6,152.0 372.4,151.3 377.2,150.6 382.0,149.9 386.8,149.3 391.6,148.8 396.4,148.2 401.2,147.7 406.0,147.2 410.8,146.8 415.6,146.3 420.4,145.9 425.2,145.6 430.0,145.2 434.8,144.9 439.6,144.6 444.4,144.3 449.2,144.0 454.0,143.7 458.8,143.5 463.6,143.3 468.4,143.1 473.2,142.9 478.0,142.7 482.8,142.5 487.6,142.3 492.4,142.2 497.2,142.0 502.0,141.9 506.8,141.8 511.6,141.7 516.4,141.5 521.2,141.4 526.0,141.4 530.8,141.3 535.6,141.2 540.4,141.1 545.2,141.0 550.0,141.0" fill="none" stroke="#d08a1d" stroke-width="2.5"/>
<line x1="70" y1="140.0" x2="560" y2="140.0" stroke="#d08a1d" stroke-dasharray="4,4"/>
<text x="564" y="145.958" font-size="13" fill="#d08a1d">p = 0.9</text>
<polyline points="70.0,239.0 74.8,238.3 79.6,237.5 84.4,236.6 89.2,235.7 94.0,234.8 98.8,233.7 103.6,232.7 108.4,231.5 113.2,230.3 118.0,229.0 122.8,227.7 127.6,226.3 132.4,224.8 137.2,223.2 142.0,221.5 146.8,219.7 151.6,217.9 156.4,215.9 161.2,213.9 166.0,211.7 170.8,209.5 175.6,207.2 180.4,204.7 185.2,202.2 190.0,199.5 194.8,196.8 199.6,193.9 204.4,191.0 209.2,187.9 214.0,184.8 218.8,181.6 223.6,178.3 228.4,174.9 233.2,171.4 238.0,167.9 242.8,164.3 247.6,160.6 252.4,156.9 257.2,153.2 262.0,149.4 266.8,145.6 271.6,141.8 276.4,138.0 281.2,134.2 286.0,130.4 290.8,126.6 295.6,122.9 300.4,119.2 305.2,115.6 310.0,112.0 314.8,108.4 319.6,105.0 324.4,101.6 329.2,98.3 334.0,95.1 338.8,91.9 343.6,88.9 348.4,85.9 353.2,83.1 358.0,80.4 362.8,77.7 367.6,75.2 372.4,72.7 377.2,70.4 382.0,68.2 386.8,66.0 391.6,64.0 396.4,62.0 401.2,60.2 406.0,58.4 410.8,56.8 415.6,55.2 420.4,53.7 425.2,52.2 430.0,50.9 434.8,49.6 439.6,48.4 444.4,47.3 449.2,46.2 454.0,45.2 458.8,44.2 463.6,43.4 468.4,42.5 473.2,41.7 478.0,41.0 482.8,40.3 487.6,39.6 492.4,39.0 497.2,38.4 502.0,37.9 506.8,37.4 511.6,36.9 516.4,36.4 521.2,36.0 526.0,35.6 530.8,35.3 535.6,34.9 540.4,34.6 545.2,34.3 550.0,34.0" fill="none" stroke="#3a7bd5" stroke-width="2.5"/>
<line x1="70" y1="30.0" x2="560" y2="30.0" stroke="#3a7bd5" stroke-dasharray="4,4"/>
<text x="564" y="39.0077" font-size="13" fill="#3a7bd5">p = 0.95</text>
<text x="315" y="294" text-anchor="middle" font-size="13" fill="#1d2a25">核数（每格乘 4）</text>
<text x="78" y="20" font-size="13" fill="#1d2a25">加速比</text>
<text x="330" y="64" text-anchor="middle" font-size="13" fill="#1d2a25">虚线：核再多也碰不到的上限 1 ÷ (1 - p)</text>
</svg>

## 常见错误

- 只看主频比较处理器：IPC 不同，同样主频的两颗芯片速度可以差几倍。
- 以为乱序执行会打乱程序的结果：它只改变内部执行的顺序，提交的顺序和结果都不变。
- 以为核越多，任何程序都越快：只能顺序执行的程序，100 个核也只用得上 1 个。
- 以为向量指令对什么代码都有用：分支多、每个数据处理方式都不同的代码很难用上。

### 自测

1. 一个程序执行 3 × 10^9 条指令，IPC 为 2，主频 3 GHz，要多久？
2. 程序只有 50% 能并行，用无限多个核最多快几倍？
3. 一条 512 位的向量加法，一次能做多少个 32 位整数的加法？

答案：1. CPI 为 0.5，时间 `3 × 10^9 × 0.5 ÷ (3 × 10^9) = 0.5` 秒。2. `1 ÷ 0.5 = 2` 倍。3. `512 ÷ 32 = 16` 个。""",
        "C 语言与内存": """## 一排带编号的储物柜

车站的储物柜一格挨一格，每格有编号。你存东西时记住的是“我的包在 1024 号”，取的时候也只报编号。第十三课说过，内存就是这样一排按字节编号的格子。这一课看 C 语言怎样直接使用这些格子：C 被称作“离机器最近的高级语言”，学会它，就能看清程序里的数据在内存中的真实样子。

## 变量就是内存里的一段

写下 `int x = 42;`，编译器就在内存里留出 4 个字节，把 42 的二进制放进去。“x”这个名字只是给人看的，到了机器指令里，只剩下这段内存的**地址**。

**类型**决定了占几个字节、怎样解读这些位。在常见的 64 位系统上：

- `char` 1 字节，`short` 2 字节，`int` 4 字节，`long long` 8 字节；
- `float` 4 字节，`double` 8 字节（第三课的单精度和双精度）。

用 `sizeof(int)` 可以查到大小。多字节的数在内存里怎样排？x86、ARM、RISC-V 都是**小端序**：低位字节放在低地址。`int x = 0x12345678;` 若从地址 0x1000 开始，4 个字节依次是 `78 56 34 12`。

## 指针是地址

**指针**是一种专门存放地址的变量：

```
int x = 42;
int *p = &x;    // &x 取 x 的地址，p 里存的就是它
*p = 7;         // *p 表示“p 指向的那个 int”，这一句把 x 改成了 7
```

- `&` 取地址，`*` 按地址去访问，两者互为反操作；
- 指针本身也是变量，在 64 位系统上占 8 个字节；
- **指针加 1，地址前进一个元素的大小**：`int *` 加 1，地址加 4；`double *` 加 1，地址加 8。

<svg viewBox="0 0 640 260" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c20k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#3a7bd5"/></marker></defs>
<text x="30" y="24" font-size="13" font-weight="bold" fill="#1d2a25">地址</text>
<text x="30" y="56" font-size="13" fill="#5a6660">0x1000</text>
<rect x="90" y="36" width="80" height="30" fill="#e3f1e8" stroke="#1d2a25"/>
<text x="130" y="56" text-anchor="middle" fill="#1d2a25">78</text>
<text x="30" y="86" font-size="13" fill="#5a6660">0x1001</text>
<rect x="90" y="66" width="80" height="30" fill="#e3f1e8" stroke="#1d2a25"/>
<text x="130" y="86" text-anchor="middle" fill="#1d2a25">56</text>
<text x="30" y="116" font-size="13" fill="#5a6660">0x1002</text>
<rect x="90" y="96" width="80" height="30" fill="#e3f1e8" stroke="#1d2a25"/>
<text x="130" y="116" text-anchor="middle" fill="#1d2a25">34</text>
<text x="30" y="146" font-size="13" fill="#5a6660">0x1003</text>
<rect x="90" y="126" width="80" height="30" fill="#e3f1e8" stroke="#1d2a25"/>
<text x="130" y="146" text-anchor="middle" fill="#1d2a25">12</text>
<text x="30" y="176" font-size="13" fill="#5a6660">0x1004</text>
<rect x="90" y="156" width="80" height="30" fill="#ffffff" stroke="#1d2a25"/>
<text x="130" y="176" text-anchor="middle" fill="#1d2a25">…</text>
<path d="M176,36 L186,36 L186,156 L176,156" fill="none" stroke="#2f8f5b" stroke-width="2"/>
<text x="194" y="132" font-weight="bold" fill="#2f8f5b">int x</text>
<text x="194" y="152" font-size="13" fill="#2f8f5b">= 0x12345678</text>
<text x="330" y="24" font-size="13" font-weight="bold" fill="#1d2a25">地址</text>
<text x="330" y="56" font-size="13" fill="#5a6660">0x2000</text>
<rect x="390" y="36" width="130" height="30" fill="#e3edf9" stroke="#1d2a25"/>
<text x="455" y="56" text-anchor="middle" font-size="13" fill="#1d2a25">00 10 00 00</text>
<text x="330" y="86" font-size="13" fill="#5a6660">0x2004</text>
<rect x="390" y="66" width="130" height="30" fill="#e3edf9" stroke="#1d2a25"/>
<text x="455" y="86" text-anchor="middle" font-size="13" fill="#1d2a25">00 00 00 00</text>
<path d="M526,36 L536,36 L536,96 L526,96" fill="none" stroke="#3a7bd5" stroke-width="2"/>
<text x="544" y="64" font-weight="bold" fill="#3a7bd5">int *p</text>
<text x="544" y="84" font-size="13" fill="#3a7bd5">8 字节</text>
<path d="M420,96 C400,140 250,120 192,48" fill="none" stroke="#3a7bd5" stroke-width="2" marker-end="url(#c20k)"/>
<text x="470" y="124" text-anchor="middle" font-size="13" fill="#3a7bd5">p 里存的是 0x1000</text>
<text x="320" y="210" text-anchor="middle" fill="#1d2a25">p = &amp;x：p 存着 x 的地址　　*p：顺着地址找到 x</text>
<text x="320" y="240" text-anchor="middle" font-size="13" fill="#1d2a25">p + 1 的值是 0x1004：前进一个 int 的大小，不是 1 个字节</text>
</svg>

指针最常见的用处，是让函数能修改调用者的变量：

```
void swap(int *a, int *b) { int t = *a; *a = *b; *b = t; }
swap(&x, &y);   // 传进去的是 x、y 的地址
```

如果参数直接写成 `int a, int b`，函数拿到的只是两个副本，换了也白换。

## 数组和字符串

**数组**是连续存放的一串同类型元素。`a[i]` 就是 `*(a + i)`，第 i 个元素的地址是 `起始地址 + i × 元素大小`。在表达式里，数组名会自动变成指向第 0 个元素的指针。

C **不检查下标是否越界**。对只有 10 个元素的数组写 `a[10] = 1`，程序会默默改掉紧挨着的那块内存，可能是别的变量，甚至是函数的返回地址。许多严重的安全漏洞就是这样来的。

**字符串**是一个 `char` 数组，最后用一个值为 0 的字节标记结尾。`char s[] = "Hi";` 占 3 个字节：`H`、`i`、0。求长度的 `strlen` 就是从头数到这个 0 为止。按第四课的 UTF-8，`"你好"` 要占 `6 + 1 = 7` 个字节。

## 栈和堆

一个运行中的程序，内存大致分为几块：程序代码、全局变量、**堆**和**栈**。

<svg viewBox="0 0 620 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c20b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="150" y="20" width="250" height="60" fill="#fbe9e6" stroke="#1d2a25" stroke-width="1.5"/>
<text x="275" y="55" text-anchor="middle" font-size="13" fill="#1d2a25">栈：局部变量、返回地址</text>
<rect x="150" y="80" width="250" height="90" fill="#ffffff" stroke="#1d2a25" stroke-width="1.5"/>
<text x="275" y="130" text-anchor="middle" font-size="13" fill="#1d2a25">（空闲，栈和堆往中间长）</text>
<rect x="150" y="170" width="250" height="60" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1.5"/>
<text x="275" y="205" text-anchor="middle" font-size="13" fill="#1d2a25">堆：malloc 借来的内存</text>
<rect x="150" y="230" width="250" height="36" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1.5"/>
<text x="275" y="253" text-anchor="middle" font-size="13" fill="#1d2a25">全局变量</text>
<rect x="150" y="266" width="250" height="36" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.5"/>
<text x="275" y="289" text-anchor="middle" font-size="13" fill="#1d2a25">程序代码（机器指令）</text>
<line x1="275" y1="80" x2="275" y2="108" stroke="#1d2a25" stroke-width="2" marker-end="url(#c20b)"/>
<line x1="275" y1="170" x2="275" y2="142" stroke="#1d2a25" stroke-width="2" marker-end="url(#c20b)"/>
<text x="140" y="30" text-anchor="end" font-size="13" fill="#5a6660">高地址</text>
<text x="140" y="296" text-anchor="end" font-size="13" fill="#5a6660">低地址</text>
<text x="410" y="44" font-size="13" fill="#1d2a25">函数调用时自动分配</text>
<text x="410" y="64" font-size="13" fill="#1d2a25">返回时自动收回</text>
<text x="410" y="194" font-size="13" fill="#1d2a25">运行时 malloc 申请</text>
<text x="410" y="214" font-size="13" fill="#1d2a25">用完要 free 归还</text>
<text x="310" y="320" text-anchor="middle" fill="#1d2a25">一个程序看到的内存布局（示意）</text>
</svg>

**栈**：函数里定义的普通局部变量放在栈上。函数被调用时，第十五课那样把 sp 减一下就分到了空间，返回时加回去就收回了，又快又自动。代价是：栈不大，Linux 默认 8 MiB；函数返回后，它的局部变量就不存在了。

**堆**：程序运行时用 `malloc` 向系统“借”一块内存，用完自己 `free` 归还：

```
int *squares(int n) {
    int *a = malloc(n * sizeof(int));   // 在堆上要 n 个 int
    for (int i = 0; i < n; i++) a[i] = i * i;
    return a;                           // 函数返回后这块内存仍然有效
}
```

需要的大小运行时才知道，或者数据要在函数返回后继续使用，就该放在堆上。调用者用完后必须 `free(a)`。Python、Java 这些语言会自动回收不再使用的内存，C 要程序员自己管。

## 常见错误

- 返回局部变量的地址：函数返回后那块栈空间会被别的调用覆盖。
- 数组越界：C 不报错，只会悄悄地改坏别的数据。
- 忘了字符串末尾的 0：`strlen` 和 `printf` 会一直读下去，读出一堆乱码。
- `malloc` 了不 `free`，内存越占越多，叫内存泄漏；`free` 之后还接着用，后果更难预料。
- 指针没初始化就用 `*p`：它指向一个随机地址，程序可能直接崩溃。

### 自测

1. `double d[5];` 的起始地址是 0x2000，`d[3]` 的地址是多少？
2. `char s[] = "abc";` 占几个字节？
3. 函数里写 `int a[100];`，它在栈上还是堆上？函数返回后还能用吗？

答案：1. `0x2000 + 3 × 8 = 0x2018`。2. 4 个，末尾有一个 0。3. 在栈上；函数返回后就失效了，不能再用。""",
        "编译的过程": """## 从菜谱到动作

你用 C 写下的 `s += a[i]`，处理器并不认识；它只认识第十四课那种 32 位的机器码。把一种语言写的程序整个翻译成机器码的工具，叫**编译器**。我们平常说“用 gcc 编译一下”，其实背后依次做了四件事。

<svg viewBox="0 0 640 256" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c21k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<path d="M20,40 L120,40 L140,58 L140,110 L20,110 Z" fill="#ffffff" stroke="#1d2a25" stroke-width="1.8"/>
<text x="80" y="72" text-anchor="middle" font-weight="bold" fill="#1d2a25">sum.c</text>
<text x="80" y="96" text-anchor="middle" font-size="13" fill="#1d2a25">C 源代码</text>
<line x1="142" y1="75" x2="178" y2="75" stroke="#1d2a25" stroke-width="2" marker-end="url(#c21k)"/>
<text x="160" y="30" text-anchor="middle" font-weight="bold" fill="#3a7bd5">预处理</text>
<path d="M180,40 L280,40 L300,58 L300,110 L180,110 Z" fill="#ffffff" stroke="#1d2a25" stroke-width="1.8"/>
<text x="240" y="72" text-anchor="middle" font-weight="bold" fill="#1d2a25">sum.i</text>
<text x="240" y="96" text-anchor="middle" font-size="13" fill="#1d2a25">展开后的 C</text>
<line x1="302" y1="75" x2="338" y2="75" stroke="#1d2a25" stroke-width="2" marker-end="url(#c21k)"/>
<text x="320" y="30" text-anchor="middle" font-weight="bold" fill="#3a7bd5">编译</text>
<path d="M340,40 L440,40 L460,58 L460,110 L340,110 Z" fill="#ffffff" stroke="#1d2a25" stroke-width="1.8"/>
<text x="400" y="72" text-anchor="middle" font-weight="bold" fill="#1d2a25">sum.s</text>
<text x="400" y="96" text-anchor="middle" font-size="13" fill="#1d2a25">汇编代码</text>
<line x1="462" y1="75" x2="498" y2="75" stroke="#1d2a25" stroke-width="2" marker-end="url(#c21k)"/>
<text x="480" y="30" text-anchor="middle" font-weight="bold" fill="#3a7bd5">汇编</text>
<path d="M500,40 L600,40 L620,58 L620,110 L500,110 Z" fill="#ffffff" stroke="#1d2a25" stroke-width="1.8"/>
<text x="560" y="72" text-anchor="middle" font-weight="bold" fill="#1d2a25">sum.o</text>
<text x="560" y="96" text-anchor="middle" font-size="13" fill="#1d2a25">目标文件</text>
<rect x="250" y="160" width="140" height="50" rx="6" fill="#fbf0dd" stroke="#1d2a25" stroke-width="2"/>
<text x="320" y="190" text-anchor="middle" font-weight="bold" fill="#1d2a25">链接</text>
<polyline points="560,110 560,135 360,135 360,158" fill="none" stroke="#1d2a25" stroke-width="2" marker-end="url(#c21k)"/>
<path d="M470,165 L570,165 L590,181 L590,215 L470,215 Z" fill="#ffffff" stroke="#1d2a25" stroke-width="1.8" stroke-dasharray="4,3"/>
<text x="530" y="196" text-anchor="middle" font-size="13" fill="#1d2a25">main.o</text>
<line x1="468" y1="190" x2="394" y2="190" stroke="#1d2a25" stroke-width="2" marker-end="url(#c21k)"/>
<rect x="60" y="150" width="120" height="30" rx="4" fill="#e3edf9" stroke="#1d2a25"/>
<text x="120" y="170" text-anchor="middle" font-size="13" fill="#1d2a25">C 标准库</text>
<line x1="180" y1="168" x2="248" y2="178" stroke="#1d2a25" stroke-width="2" marker-end="url(#c21k)"/>
<line x1="320" y1="210" x2="320" y2="226" stroke="#1d2a25" stroke-width="2" marker-end="url(#c21k)"/>
<rect x="200" y="220" width="0" height="0"/>
<text x="320" y="248" text-anchor="middle" font-weight="bold" fill="#2f8f5b">可执行文件 prog</text>
</svg>

## 第一步：预处理

处理所有以 `#` 开头的行，输出仍是 C 代码（`.i` 文件）：

- `#include <stdio.h>`：把整个头文件的内容原样复制进来。头文件里主要是函数的**声明**，比如“有个函数叫 printf，参数是什么”，并没有它的实现；
- `#define N 100`：把后文所有的 N 替换成 100；
- `#if`、`#ifdef`：按条件保留或删掉一段代码；
- 顺便删掉注释。

## 第二步：编译

这是最复杂的一步，把 C 代码变成汇编代码（`.s` 文件）：

1. 把字符拆成一个个“词”：关键字、变量名、数字、符号；
2. 按语法把词组织成一棵**语法树**，`s += a[i]` 就成了“把 s 和 a[i] 相加，再存回 s”这样的结构。少写一个分号这类**语法错误**，就在这里报出来；
3. 检查类型，比如不能把指针和浮点数相乘；
4. 转成一种中间形式，进行**优化**：删掉算了也没用的代码、把循环里不变的计算挪到循环外、用移位代替乘 2……
5. 选出对应的指令，把变量尽量分配到寄存器里，放不下的才放到栈上。

## 第三步：汇编

汇编器把 `.s` 里的每一行翻译成机器码，得到**目标文件**（`.o`）。这时程序里调用的外部函数（比如 printf）在哪里还不知道，汇编器先填个 0 占位，再在一张表里记下“这里要填 printf 的地址”。目标文件里还有一张**符号表**，列出本文件定义了哪些函数和全局变量。

## 第四步：链接

**链接器**把几个目标文件和要用到的库拼成一个可执行文件：给每个函数、每个全局变量定下最终的地址，再把所有占位的地方填上真实地址。printf 的实现就在 C 标准库里，是这一步接上的。

如果某个函数只有声明、哪里都找不到定义，链接器就报 `undefined reference`。很多库并不复制进可执行文件，而是在程序启动时才装入，叫**动态链接**（Linux 上的 `.so`，Windows 上的 `.dll`），这样许多程序可以共用一份。

四步可以分开做，看看每一步的产物：

```
gcc -E sum.c -o sum.i      # 只预处理
gcc -S -O2 sum.i           # 编译成汇编 sum.s
gcc -c sum.s               # 汇编成目标文件 sum.o
gcc sum.o main.o -o prog   # 链接成可执行文件
```

## 看一段 C 代码对应的汇编

第十五课我们手写过数组求和。现在看编译器怎么写。C 代码：

```
int sum(int *a, int n) {
    int s = 0;
    for (int i = 0; i < n; i++) s += a[i];
    return s;
}
```

用 RISC-V 的 gcc 开优化（`-O2`）编译，得到的汇编大致如下：

```
sum:
    ble  a1, zero, .L4    # n <= 0：直接返回 0
    slli a1, a1, 2
    add  a5, a0, a1       # a5 = 数组末尾的地址
    li   a4, 0            # s = 0
.L3:
    lw   a3, 0(a0)        # 取 a[i]
    addi a0, a0, 4        # 指针前进一个 int
    add  a4, a4, a3       # s += a[i]
    bne  a0, a5, .L3      # 没到末尾就继续
    mv   a0, a4           # 返回值放 a0
    ret
.L4:
    li   a0, 0
    ret
```

<svg viewBox="0 0 640 285" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<text x="110" y="24" text-anchor="middle" font-weight="bold" fill="#1d2a25">C 代码</text>
<text x="470" y="24" text-anchor="middle" font-weight="bold" fill="#1d2a25">汇编（循环部分）</text>
<rect x="20" y="50" width="190" height="34" rx="4" fill="#ffffff" stroke="#d08a1d" stroke-width="2"/>
<text x="30" y="72" font-size="13" fill="#d08a1d">int s = 0;</text>
<rect x="20" y="100" width="190" height="34" rx="4" fill="#ffffff" stroke="#3a7bd5" stroke-width="2"/>
<text x="30" y="122" font-size="13" fill="#3a7bd5">for (… i &lt; n; i++)</text>
<rect x="20" y="150" width="190" height="34" rx="4" fill="#ffffff" stroke="#2f8f5b" stroke-width="2"/>
<text x="30" y="172" font-size="13" fill="#2f8f5b">s += a[i];</text>
<rect x="20" y="200" width="190" height="34" rx="4" fill="#ffffff" stroke="#d0453a" stroke-width="2"/>
<text x="30" y="222" font-size="13" fill="#d0453a">return s;</text>
<rect x="350" y="40" width="240" height="26" rx="4" fill="#ffffff" stroke="#d08a1d" stroke-width="2"/>
<text x="360" y="58" font-size="13" fill="#d08a1d">li   a4, 0</text>
<line x1="212" y1="67" x2="348" y2="53" stroke="#d08a1d" stroke-width="1.2" stroke-opacity="0.7"/>
<rect x="350" y="70" width="240" height="26" rx="4" fill="#ffffff" stroke="#3a7bd5" stroke-width="2"/>
<text x="360" y="88" font-size="13" fill="#3a7bd5">slli、add 算末尾地址</text>
<line x1="212" y1="117" x2="348" y2="83" stroke="#3a7bd5" stroke-width="1.2" stroke-opacity="0.7"/>
<rect x="350" y="100" width="240" height="26" rx="4" fill="#ffffff" stroke="#2f8f5b" stroke-width="2"/>
<text x="360" y="118" font-size="13" fill="#2f8f5b">lw   a3, 0(a0)</text>
<line x1="212" y1="167" x2="348" y2="113" stroke="#2f8f5b" stroke-width="1.2" stroke-opacity="0.7"/>
<rect x="350" y="130" width="240" height="26" rx="4" fill="#ffffff" stroke="#3a7bd5" stroke-width="2"/>
<text x="360" y="148" font-size="13" fill="#3a7bd5">addi a0, a0, 4</text>
<line x1="212" y1="117" x2="348" y2="143" stroke="#3a7bd5" stroke-width="1.2" stroke-opacity="0.7"/>
<rect x="350" y="160" width="240" height="26" rx="4" fill="#ffffff" stroke="#2f8f5b" stroke-width="2"/>
<text x="360" y="178" font-size="13" fill="#2f8f5b">add  a4, a4, a3</text>
<line x1="212" y1="167" x2="348" y2="173" stroke="#2f8f5b" stroke-width="1.2" stroke-opacity="0.7"/>
<rect x="350" y="190" width="240" height="26" rx="4" fill="#ffffff" stroke="#3a7bd5" stroke-width="2"/>
<text x="360" y="208" font-size="13" fill="#3a7bd5">bne  a0, a5, .L3</text>
<line x1="212" y1="117" x2="348" y2="203" stroke="#3a7bd5" stroke-width="1.2" stroke-opacity="0.7"/>
<rect x="350" y="220" width="240" height="26" rx="4" fill="#ffffff" stroke="#d0453a" stroke-width="2"/>
<text x="360" y="238" font-size="13" fill="#d0453a">mv   a0, a4 / ret</text>
<line x1="212" y1="217" x2="348" y2="233" stroke="#d0453a" stroke-width="1.2" stroke-opacity="0.7"/>
<text x="320" y="276" text-anchor="middle" font-size="13" fill="#1d2a25">一行 C 可能变成好几条指令，顺序也会被编译器重新安排</text>
</svg>

对比我们手写的版本，编译器做了几件聪明事：不再维护下标 i，也不再每次计算 `i × 4`，而是让指针本身每次前进 4 字节，和事先算好的末尾地址比较。循环体从 7 条指令减少到 4 条，判断也从开头挪到了末尾。如果不开优化（`-O0`），编译器会把 s 和 i 都放在栈上，每次用都 lw、改完都 sw，慢好几倍，但每一行 C 都能找到对应的指令，便于调试。

想自己试试，可以在网上搜“Compiler Explorer”，左边写 C，右边立刻显示各种处理器的汇编。

## 常见错误

- 以为 `#include` 了头文件就有了函数的实现：头文件只给声明，实现要在链接时由库提供。在 Linux 上用数学函数，还要加 `-lm` 告诉链接器去哪个库找。
- 分不清编译错误和链接错误：语法、类型错误在编译阶段；“找不到函数定义”在链接阶段。
- 以为编译好的程序到哪都能跑：为 x86 编译的机器码不能直接在 ARM 处理器上运行。

### 自测

1. 哪一步处理 `#include` 和 `#define`？
2. 报错“undefined reference to foo”出在哪一步？说明什么？
3. 上面优化过的循环为什么只有 4 条指令？

答案：1. 预处理。2. 链接；foo 只声明了，没有任何一个目标文件或库给出它的定义。3. 编译器去掉了下标 i 和乘法，改为指针每次加 4，并和末尾地址比较。""",
        "函数调用与栈帧": """## 夹书签的读书人

你在看书，电话响了，你夹上书签去接电话；电话里朋友让你查个日历，你在通话中又翻开日历；这时门铃响了……每被打断一次，你都记下“刚才做到哪儿了”，然后按**相反的顺序**一件件回去：先关门，再看完日历，挂了电话，最后翻回书签那一页。

函数调用就是这样一层套一层。处理器靠**栈**记住每一层“做到哪儿了”，每一层占用的那一段栈叫**栈帧**。第十五课我们已经手写过保存 ra 的代码，这一课看清栈帧的全貌，以及它怎样让递归成为可能。

## 栈帧里放什么

函数被调用时，在栈上划出自己的一块，常见的内容有：

- **返回地址**：这个函数还要调用别人时，必须把 ra 存起来，否则会被下一次 call 覆盖；
- **保存的寄存器**：要用的 s 寄存器的旧值，返回前恢复；
- **局部变量**：寄存器放不下的、数组、或者被取了地址（`&x`）的变量，必须有一个内存地址；
- **多出来的参数**：前 8 个参数用 a0 到 a7 传，再多的放在栈上；
- 补齐的空位，让 sp 保持 16 的倍数。

函数开头的几条指令（**序言**）把 sp 减去帧的大小并保存寄存器；结尾的几条（**尾声**）恢复寄存器、把 sp 加回去、ret。帧“释放”后，里面的数据并没有被擦掉，只是这块地方随时会被下一次调用覆盖，这就是第二十课说的“不能返回局部变量的地址”的原因。

## 递归：每一层都有自己的变量

求阶乘：

```
int fact(int n) {
    if (n <= 1) return 1;
    return n * fact(n - 1);
}
```

对应的 RISC-V 汇编：

```
fact:
    li   t0, 1
    ble  a0, t0, base     # n <= 1 就直接返回 1
    addi sp, sp, -16      # 序言：开一个 16 字节的栈帧
    sw   ra, 12(sp)       # 保存返回地址
    sw   a0, 8(sp)        # 保存 n，调用回来还要用
    addi a0, a0, -1
    call fact             # a0 = fact(n - 1)
    lw   t1, 8(sp)        # 取回这一层自己的 n
    mul  a0, a0, t1       # a0 = n * fact(n - 1)
    lw   ra, 12(sp)       # 尾声：恢复 ra，归还栈帧
    addi sp, sp, 16
    ret
base:
    li   a0, 1
    ret
```

调用 `fact(4)` 时，fact(4)、fact(3)、fact(2) 各开一个栈帧，**各存各的 n 和返回地址**；fact(1) 直接返回 1，不开栈帧。然后一层层往回算：`2 × 1 = 2`，`3 × 2 = 6`，`4 × 6 = 24`。正因为每一层的 n 存在自己的栈帧里，内层调用才不会把外层的 n 冲掉。

<svg viewBox="0 0 640 345" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c22k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#3a7bd5"/></marker><marker id="c22g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#2f8f5b"/></marker></defs>
<text x="170" y="24" text-anchor="middle" font-weight="bold" fill="#1d2a25">调用 fact(4) 最深时的栈</text>
<rect x="60" y="36" width="220" height="34" fill="#eeeeee" stroke="#1d2a25" stroke-width="1.5"/>
<text x="170" y="58" text-anchor="middle" font-size="13" fill="#1d2a25">main 的栈帧</text>
<rect x="60" y="70" width="220" height="72" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="60" y1="106" x2="280" y2="106" stroke="#1d2a25" stroke-dasharray="3,3"/>
<text x="70" y="93" font-size="13" fill="#1d2a25">ra：返回到 main</text>
<text x="70" y="129" font-size="13" fill="#1d2a25">保存的 n = 4</text>
<text x="290" y="112" font-size="13" font-weight="bold" fill="#1d2a25">fact(4) 的栈帧</text>
<text x="290" y="130" font-size="13" fill="#5a6660">16 字节</text>
<rect x="60" y="142" width="220" height="72" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="60" y1="178" x2="280" y2="178" stroke="#1d2a25" stroke-dasharray="3,3"/>
<text x="70" y="165" font-size="13" fill="#1d2a25">ra：返回到 fact(4)</text>
<text x="70" y="201" font-size="13" fill="#1d2a25">保存的 n = 3</text>
<text x="290" y="184" font-size="13" font-weight="bold" fill="#1d2a25">fact(3) 的栈帧</text>
<text x="290" y="202" font-size="13" fill="#5a6660">16 字节</text>
<rect x="60" y="214" width="220" height="72" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="60" y1="250" x2="280" y2="250" stroke="#1d2a25" stroke-dasharray="3,3"/>
<text x="70" y="237" font-size="13" fill="#1d2a25">ra：返回到 fact(3)</text>
<text x="70" y="273" font-size="13" fill="#1d2a25">保存的 n = 2</text>
<text x="290" y="256" font-size="13" font-weight="bold" fill="#1d2a25">fact(2) 的栈帧</text>
<text x="290" y="274" font-size="13" fill="#5a6660">16 字节</text>
<line x1="20" y1="286" x2="58" y2="286" stroke="#3a7bd5" stroke-width="2.5" marker-end="url(#c22k)"/>
<text x="18" y="280" font-weight="bold" fill="#3a7bd5">sp</text>
<text x="70" y="312" font-size="13" fill="#5a6660">fact(1) 直接返回 1，不开栈帧</text>
<text x="70" y="334" font-size="13" fill="#5a6660">栈向低地址（图的下方）增长</text>
<text x="510" y="24" text-anchor="middle" font-weight="bold" fill="#1d2a25">返回时一层层算出结果</text>
<rect x="430" y="258" width="170" height="40" rx="6" fill="#ffffff" stroke="#2f8f5b" stroke-width="2"/>
<text x="515" y="276" text-anchor="middle" font-size="13" fill="#1d2a25">fact(1) 返回</text>
<text x="515" y="293" text-anchor="middle" font-size="13" font-weight="bold" fill="#2f8f5b">1</text>
<line x1="515" y1="256" x2="515" y2="238" stroke="#2f8f5b" stroke-width="2" marker-end="url(#c22g)"/>
<rect x="430" y="192" width="170" height="40" rx="6" fill="#ffffff" stroke="#2f8f5b" stroke-width="2"/>
<text x="515" y="210" text-anchor="middle" font-size="13" fill="#1d2a25">fact(2) 返回</text>
<text x="515" y="227" text-anchor="middle" font-size="13" font-weight="bold" fill="#2f8f5b">2 × 1 = 2</text>
<line x1="515" y1="190" x2="515" y2="172" stroke="#2f8f5b" stroke-width="2" marker-end="url(#c22g)"/>
<rect x="430" y="126" width="170" height="40" rx="6" fill="#ffffff" stroke="#2f8f5b" stroke-width="2"/>
<text x="515" y="144" text-anchor="middle" font-size="13" fill="#1d2a25">fact(3) 返回</text>
<text x="515" y="161" text-anchor="middle" font-size="13" font-weight="bold" fill="#2f8f5b">3 × 2 = 6</text>
<line x1="515" y1="124" x2="515" y2="106" stroke="#2f8f5b" stroke-width="2" marker-end="url(#c22g)"/>
<rect x="430" y="60" width="170" height="40" rx="6" fill="#ffffff" stroke="#2f8f5b" stroke-width="2"/>
<text x="515" y="78" text-anchor="middle" font-size="13" fill="#1d2a25">fact(4) 返回</text>
<text x="515" y="95" text-anchor="middle" font-size="13" font-weight="bold" fill="#2f8f5b">4 × 6 = 24</text>
</svg>

## 递归为什么会栈溢出

栈的大小是有限的：Linux 上主线程默认 8 MiB，Windows 默认只有 1 MiB，其他线程常常更小。每递归一层就多占一个栈帧，**层数 × 每帧大小**一旦超过栈的大小，sp 就越过了栈的边界。操作系统在栈底下面专门留了一块不许访问的区域，一碰到就终止程序，Linux 上显示“Segmentation fault”（段错误）。

例如每层栈帧 32 字节，在 1 MiB 的栈上，大约递归 `1048576 ÷ 32 = 32768` 层就会溢出。

常见的原因：

- **忘了写终止条件**，或者条件永远达不到，递归无穷无尽；
- **递归太深**：比如用递归遍历一个有一千万个节点的链表；
- **栈上开了大数组**：函数里写 `int buf[3000000];` 就要约 12 MB，一层就超过 8 MiB。

解决办法：改成循环；把大数组放到堆上（`malloc`）；需要时调大栈的上限。Python 为了保护自己，默认只允许递归约 1000 层，超过就报 RecursionError。

<svg viewBox="0 0 620 210" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c22r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d0453a"/></marker></defs>
<rect x="200" y="20" width="200" height="130" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<rect x="200" y="20" width="200" height="26" fill="#fbe9e6" stroke="#1d2a25" stroke-width="1"/>
<text x="300" y="38" text-anchor="middle" font-size="13" fill="#1d2a25">第 1 层的栈帧</text>
<rect x="200" y="46" width="200" height="26" fill="#fbe9e6" stroke="#1d2a25" stroke-width="1"/>
<text x="300" y="64" text-anchor="middle" font-size="13" fill="#1d2a25">第 2 层的栈帧</text>
<rect x="200" y="72" width="200" height="26" fill="#fbe9e6" stroke="#1d2a25" stroke-width="1"/>
<text x="300" y="90" text-anchor="middle" font-size="13" fill="#1d2a25">第 3 层的栈帧</text>
<rect x="200" y="98" width="200" height="26" fill="#fbe9e6" stroke="#1d2a25" stroke-width="1"/>
<text x="300" y="116" text-anchor="middle" font-size="13" fill="#1d2a25">第 4 层的栈帧</text>
<rect x="200" y="124" width="200" height="26" fill="#fbe9e6" stroke="#1d2a25" stroke-width="1"/>
<text x="300" y="142" text-anchor="middle" font-size="13" fill="#1d2a25">……</text>
<rect x="200" y="150" width="200" height="34" fill="#d0453a" fill-opacity="0.25" stroke="#d0453a" stroke-width="2" stroke-dasharray="5,3"/>
<text x="300" y="172" text-anchor="middle" font-size="13" fill="#d0453a">禁止访问的保护区</text>
<line x1="150" y1="40" x2="150" y2="166" stroke="#d0453a" stroke-width="2.5" marker-end="url(#c22r)"/>
<text x="140" y="100" text-anchor="end" font-size="13" fill="#d0453a">越递归越深</text>
<text x="410" y="46" font-size="13" fill="#1d2a25">栈的上限：</text>
<text x="410" y="66" font-size="13" fill="#1d2a25">Linux 8 MiB</text>
<text x="410" y="86" font-size="13" fill="#1d2a25">Windows 1 MiB</text>
<text x="410" y="172" font-size="13" fill="#d0453a">sp 一碰到这里 →</text>
<text x="410" y="192" font-size="13" fill="#d0453a">程序被终止</text>
</svg>

有些编译器会做**尾调用优化**：如果递归调用是函数的最后一步，就直接复用当前的栈帧，不再开新的，递归就和循环一样省栈。但 C 标准不保证这一点，不能依赖它。

## 常见错误

- 返回局部变量的地址，帧释放后数据随时被覆盖。
- 以为递归的各层共用同一个变量：每一层的局部变量都在自己的栈帧里。
- 以为只有无穷递归才会栈溢出：有限但很深的递归、栈上的大数组也会。

### 自测

1. 按上面的汇编调用 fact(5)，最深时栈上有几个 fact 的栈帧？共多少字节？
2. 每层栈帧 64 字节，栈 1 MiB，大约能递归多少层？
3. 在函数里定义 `double big[2000000];`，在 Linux 默认设置下会怎样？

答案：1. fact(5)、fact(4)、fact(3)、fact(2) 各一个，共 4 个，64 字节。2. `1048576 ÷ 64 = 16384` 层。3. 需要 `2000000 × 8 = 16000000` 字节，约 15.3 MiB，超过 8 MiB，栈溢出，程序崩溃。""",
        "解释器与虚拟机": """## 翻译整本书，还是同声传译

把一本外文书交给译者，他把整本书翻译好印出来，读者以后直接读译本，这就是上一课的**编译**：C 程序事先变成机器码，运行时不再需要编译器。

另一种办法是**同声传译**：讲话人说一句，译员当场翻一句。每次开会都得请译员，而且比直接听母语慢，但讲话人随时可以改稿，换个国家开会也只需换个译员。Python 走的就是这条路，执行它的程序叫**解释器**。

## Python 怎样运行

我们平常用的 Python 解释器本身是一个用 C 写成、编译好的程序。运行 `python3 hello.py` 时：

1. **先编译成字节码**。Python 并非逐行读源代码，而是先把整个文件编译成**字节码**：一种为虚拟机设计的、很紧凑的指令。编译结果会缓存在 `__pycache__` 目录下的 `.pyc` 文件里。
2. **虚拟机一条条执行字节码**。解释器的核心是一个大循环：取出下一条字节码，看它是什么操作，跳到对应的一段 C 代码去执行，然后取下一条。这和第十六课处理器的“取指、译码、执行”一模一样，只是用软件来做。

用标准库的 `dis` 模块能看到字节码。函数 `def f(a, b): return a * b + 1` 的字节码大致是：

```
LOAD_FAST   a        # 把 a 压进栈
LOAD_FAST   b        # 把 b 压进栈
BINARY_OP   *        # 弹出两个，相乘，结果压回
LOAD_CONST  1
BINARY_OP   +
RETURN_VALUE         # 弹出栈顶作为返回值
```

不同版本的 Python，指令名字和数目略有不同。这种虚拟机不用寄存器，所有运算都在一个**操作数栈**上进行，叫**栈式虚拟机**。

<svg viewBox="0 0 640 230" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<text x="66" y="30" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">LOAD_FAST a</text>
<path d="M38,50 L38,170 L94,170 L94,50" fill="none" stroke="#1d2a25" stroke-width="2"/>
<rect x="42" y="140" width="48" height="28" rx="3" fill="#e3edf9" stroke="#3a7bd5"/>
<text x="66" y="159" text-anchor="middle" font-size="13" fill="#1d2a25">6</text>
<text x="168" y="30" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">LOAD_FAST b</text>
<path d="M140,50 L140,170 L196,170 L196,50" fill="none" stroke="#1d2a25" stroke-width="2"/>
<rect x="144" y="140" width="48" height="28" rx="3" fill="#e3edf9" stroke="#3a7bd5"/>
<text x="168" y="159" text-anchor="middle" font-size="13" fill="#1d2a25">6</text>
<rect x="144" y="108" width="48" height="28" rx="3" fill="#e3edf9" stroke="#3a7bd5"/>
<text x="168" y="127" text-anchor="middle" font-size="13" fill="#1d2a25">7</text>
<text x="270" y="30" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">BINARY_OP *</text>
<path d="M242,50 L242,170 L298,170 L298,50" fill="none" stroke="#1d2a25" stroke-width="2"/>
<rect x="246" y="140" width="48" height="28" rx="3" fill="#e3edf9" stroke="#3a7bd5"/>
<text x="270" y="159" text-anchor="middle" font-size="13" fill="#1d2a25">42</text>
<text x="372" y="30" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">LOAD_CONST 1</text>
<path d="M344,50 L344,170 L400,170 L400,50" fill="none" stroke="#1d2a25" stroke-width="2"/>
<rect x="348" y="140" width="48" height="28" rx="3" fill="#e3edf9" stroke="#3a7bd5"/>
<text x="372" y="159" text-anchor="middle" font-size="13" fill="#1d2a25">42</text>
<rect x="348" y="108" width="48" height="28" rx="3" fill="#e3edf9" stroke="#3a7bd5"/>
<text x="372" y="127" text-anchor="middle" font-size="13" fill="#1d2a25">1</text>
<text x="474" y="30" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">BINARY_OP +</text>
<path d="M446,50 L446,170 L502,170 L502,50" fill="none" stroke="#1d2a25" stroke-width="2"/>
<rect x="450" y="140" width="48" height="28" rx="3" fill="#e3edf9" stroke="#3a7bd5"/>
<text x="474" y="159" text-anchor="middle" font-size="13" fill="#1d2a25">43</text>
<text x="576" y="30" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">RETURN_VALUE</text>
<path d="M548,50 L548,170 L604,170 L604,50" fill="none" stroke="#1d2a25" stroke-width="2"/>
<text x="576" y="120" text-anchor="middle" font-size="13" font-weight="bold" fill="#2f8f5b">返回 43</text>
<text x="320" y="200" text-anchor="middle" font-size="13" fill="#1d2a25">a = 6，b = 7 时操作数栈的变化：运算从栈顶取数，结果压回栈顶</text>
<text x="320" y="222" text-anchor="middle" font-size="13" fill="#5a6660">每执行一条字节码，解释器都要跑几十条以上的机器指令</text>
</svg>

**为什么慢？**C 里的 `a * b` 是一条 mul 指令。Python 里的一条 BINARY_OP，要先判断 a、b 是什么类型（整数、浮点数、字符串还是列表都能用 `*`），整数还是放在堆上的对象，算完要新建一个对象存结果，再更新引用计数……加起来要执行几十上百条机器指令。所以纯 Python 写的循环，往往比 C 慢几十倍。实际中的对策，是把繁重的计算交给用 C 写好的库，比如 NumPy。

## Java：字节码加虚拟机

Java 也先编译：`javac` 把 `.java` 编译成 `.class` 文件，里面是 **Java 字节码**，而不是哪种处理器的机器码。运行时由 **Java 虚拟机**（JVM）执行。

好处是**可移植**：Windows、Linux、手机上各有各的 JVM，同一个 `.class` 文件哪里都能运行，这就是“一次编写，到处运行”。Android 应用、C# 程序走的也是类似的路。

<svg viewBox="0 0 640 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c23k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<text x="20" y="65" font-weight="bold" fill="#1d2a25">C</text>
<rect x="90" y="40" width="150" height="40" rx="6" fill="#ffffff" stroke="#1d2a25" stroke-width="1.8"/>
<text x="165" y="65" text-anchor="middle" font-size="13" fill="#1d2a25">C 源代码</text>
<rect x="260" y="40" width="150" height="40" rx="6" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1.8"/>
<text x="335" y="65" text-anchor="middle" font-size="13" fill="#1d2a25">机器码</text>
<line x1="240" y1="60" x2="258" y2="60" stroke="#1d2a25" stroke-width="2" marker-end="url(#c23k)"/>
<text x="20" y="155" font-weight="bold" fill="#1d2a25">Python</text>
<rect x="90" y="130" width="150" height="40" rx="6" fill="#ffffff" stroke="#1d2a25" stroke-width="1.8"/>
<text x="165" y="155" text-anchor="middle" font-size="13" fill="#1d2a25">源代码</text>
<rect x="260" y="130" width="150" height="40" rx="6" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1.8"/>
<text x="335" y="155" text-anchor="middle" font-size="13" fill="#1d2a25">字节码 .pyc</text>
<line x1="240" y1="150" x2="258" y2="150" stroke="#1d2a25" stroke-width="2" marker-end="url(#c23k)"/>
<rect x="450" y="130" width="170" height="40" rx="6" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.8"/>
<text x="535" y="155" text-anchor="middle" font-size="13" fill="#1d2a25">解释器一条条执行</text>
<line x1="410" y1="150" x2="448" y2="150" stroke="#1d2a25" stroke-width="2" marker-end="url(#c23k)"/>
<text x="20" y="245" font-weight="bold" fill="#1d2a25">Java</text>
<rect x="90" y="220" width="150" height="40" rx="6" fill="#ffffff" stroke="#1d2a25" stroke-width="1.8"/>
<text x="165" y="245" text-anchor="middle" font-size="13" fill="#1d2a25">源代码</text>
<rect x="260" y="220" width="150" height="40" rx="6" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1.8"/>
<text x="335" y="245" text-anchor="middle" font-size="13" fill="#1d2a25">字节码 .class</text>
<line x1="240" y1="240" x2="258" y2="240" stroke="#1d2a25" stroke-width="2" marker-end="url(#c23k)"/>
<rect x="450" y="220" width="170" height="40" rx="6" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.8"/>
<text x="535" y="245" text-anchor="middle" font-size="13" fill="#1d2a25">JVM：解释 + JIT</text>
<line x1="410" y1="240" x2="448" y2="240" stroke="#1d2a25" stroke-width="2" marker-end="url(#c23k)"/>
<text x="250" y="34" text-anchor="middle" font-size="13" fill="#3a7bd5">编译器（事先）</text>
<text x="250" y="124" text-anchor="middle" font-size="13" fill="#3a7bd5">编译</text>
<text x="250" y="214" text-anchor="middle" font-size="13" fill="#3a7bd5">javac</text>
<path d="M500,262 C500,282 580,282 580,262" fill="none" stroke="#2f8f5b" stroke-width="2"/>
<text x="535" y="296" text-anchor="middle" font-size="13" fill="#2f8f5b">热点代码 → 机器码</text>
</svg>

## 即时编译

既然解释慢，能不能在运行时把字节码编译成真正的机器码？这就是**即时编译**（JIT）：

1. 程序先在解释器里跑，虚拟机同时**数**每个函数、每个循环执行了多少次；
2. 执行次数很多的“热点”代码，被交给 JIT 编译器翻译成本机的机器码，以后直接运行机器码；
3. 只跑一两次的代码不值得编译，继续解释执行。

JIT 还有一个提前编译做不到的优势：它**看得到程序实际运行的情况**。比如发现某个函数一万次调用里参数都是整数，就生成只处理整数的快速代码，并加一道检查；哪天来了个字符串，检查失败，就退回解释器，以后再重新编译。

Java 的 HotSpot 虚拟机、浏览器里执行 JavaScript 的 V8 都靠 JIT，热点代码的速度能接近 C。Python 也有用 JIT 的实现（如 PyPy），新版本的 CPython 也在试验 JIT。代价是：程序刚启动时还没编译，要“预热”一会儿才快；编译器本身也占内存和时间。

| 方式 | 代表 | 启动 | 运行速度 | 换平台 |
|---|---|---|---|---|
| 提前编译 | C、Rust、Go | 快 | 最快 | 每种平台重新编译 |
| 解释字节码 | CPython | 快 | 慢 | 不用改 |
| 字节码加 JIT | Java、JavaScript | 要预热 | 热点接近编译 | 不用改 |

## 常见错误

- 说“Python 不编译”：它会先编译成字节码，只是不编译成机器码。
- 说“Java 是解释执行，所以很慢”：热点代码早已被 JIT 编译成机器码。
- 以为字节码能直接在处理器上运行：它是给虚拟机看的，处理器不认识。

### 自测

1. `__pycache__` 里的 `.pyc` 文件装的是什么？
2. 同一个 `.class` 文件为什么能在 Windows 和 Linux 上运行？
3. 一个只调用一次的函数，JIT 通常会编译它吗？为什么？

答案：1. Python 编译好的字节码。2. 两个系统上各有自己的 JVM，由它来执行这份与平台无关的字节码。3. 通常不会，编译的花费比省下的时间还多，JIT 只编译反复执行的热点。""",
        "进程与线程": """## 菜谱和做菜

一本菜谱放在书架上，它只是一些字；照着它在厨房里真的做起来，才有了灶上的锅、案板上的菜和“已经做到第几步”。**程序**就像菜谱，是存在硬盘上的一个文件；把它运行起来，才成为一个**进程**。

同一个程序可以同时运行好几次：开两个终端各运行一次 `python3`，就是两个进程，它们互不干扰。在 Windows 的任务管理器里，或者 Linux 上用 `ps` 命令，就能看到此刻机器上的几百个进程，每个都有一个编号，叫**进程号**（PID）。

## 一个进程有什么

- **自己的一份内存**：第二十课画过的代码、全局变量、堆和栈；
- **处理器的状态**：程序计数器 PC 和全部寄存器的值，也就是“做到哪一步了”；
- **操作系统的记录**：进程号、属于哪个用户、打开了哪些文件、现在处于什么状态。操作系统为每个进程维护一张这样的表，叫**进程控制块**。

进程之间是**隔离**的：一个进程不能直接读写另一个进程的内存。一个程序崩溃了，其他程序照常运行。后面讲虚拟内存时会看到这是怎样做到的。

进程在一生中会在几种状态之间转换，这又是一个状态机：

- **运行**：正在某个核心上执行；
- **就绪**：随时可以运行，在排队等核心；
- **阻塞**：在等某件事，比如等硬盘读完、等网络数据、等用户按键，这时给它核心也没用。

## 上下文切换

一个核心一次只能执行一条指令流。机器上有几百个进程，却只有几个核心，操作系统就让它们**轮流**使用核心：

1. 硬件定时器每隔几毫秒发出一次**中断**，处理器暂停当前进程，跳进操作系统的代码；
2. 操作系统把当前进程的 PC、全部寄存器保存到它的进程控制块里；
3. 选出下一个要运行的进程；
4. 从那个进程的控制块里恢复它的寄存器和 PC，跳回去继续执行。

这个过程叫**上下文切换**。进程因为等硬盘、等网络而阻塞时，操作系统也会立刻切换到别的进程，不让核心闲着。

<svg viewBox="0 0 640 200" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c24k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="80" y="70" width="150" height="40" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.5"/>
<text x="155" y="95" text-anchor="middle" font-size="13" fill="#1d2a25">进程 A 运行</text>
<rect x="230" y="70" width="60" height="40" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1.5"/>
<text x="260" y="95" text-anchor="middle" font-size="13" fill="#1d2a25">系统</text>
<rect x="290" y="70" width="160" height="40" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1.5"/>
<text x="370" y="95" text-anchor="middle" font-size="13" fill="#1d2a25">进程 B 运行</text>
<rect x="450" y="70" width="60" height="40" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1.5"/>
<text x="480" y="95" text-anchor="middle" font-size="13" fill="#1d2a25">系统</text>
<rect x="510" y="70" width="110" height="40" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.5"/>
<text x="565" y="95" text-anchor="middle" font-size="13" fill="#1d2a25">A 继续</text>
<text x="70" y="95" text-anchor="end" font-weight="bold" fill="#1d2a25">核心</text>
<line x1="80" y1="130" x2="625" y2="130" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#c24k)"/>
<text x="625" y="150" text-anchor="end" font-size="13" fill="#1d2a25">时间</text>
<line x1="230" y1="40" x2="230" y2="68" stroke="#d0453a" stroke-width="2" marker-end="url(#c24k)"/>
<text x="230" y="32" text-anchor="middle" font-size="13" fill="#d0453a">定时器中断</text>
<line x1="450" y1="40" x2="450" y2="68" stroke="#d0453a" stroke-width="2" marker-end="url(#c24k)"/>
<text x="450" y="32" text-anchor="middle" font-size="13" fill="#d0453a">定时器中断</text>
<text x="260" y="170" text-anchor="middle" font-size="13" fill="#d08a1d">保存 A 的寄存器和 PC</text>
<text x="260" y="190" text-anchor="middle" font-size="13" fill="#d08a1d">恢复 B 的</text>
<text x="480" y="170" text-anchor="middle" font-size="13" fill="#d08a1d">保存 B 的</text>
<text x="480" y="190" text-anchor="middle" font-size="13" fill="#d08a1d">恢复 A 的</text>
</svg>

切换本身要花几微秒，还有一笔看不见的开销：新进程用的数据不在缓存里，要重新从内存搬进来。所以切换不能太频繁。

## 线程：同一个进程里的多条执行路线

**线程**是进程里的一条执行路线。一个进程可以有好几个线程，比如文字处理软件：一个线程响应你的打字，一个在后台检查拼写，一个定时自动保存。

- 每个线程**各有一份**：PC、寄存器、自己的栈（所以局部变量是各自的）；
- 同一进程的线程**共享**：代码、全局变量、堆、打开的文件。

<svg viewBox="0 0 640 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<rect x="20" y="20" width="290" height="250" rx="8" fill="#f4f7f5" stroke="#1d2a25" stroke-width="2"/>
<text x="165" y="42" text-anchor="middle" font-weight="bold" fill="#1d2a25">进程 A</text>
<rect x="34" y="54" width="262" height="60" rx="5" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1.5"/>
<text x="165" y="78" text-anchor="middle" font-size="13" fill="#1d2a25">共享：代码、全局变量、堆</text>
<text x="165" y="100" text-anchor="middle" font-size="13" fill="#1d2a25">打开的文件</text>
<rect x="34.0" y="128" width="126.0" height="128" rx="5" fill="#e3edf9" stroke="#3a7bd5" stroke-width="1.5"/>
<text x="97" y="150" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">线程 1</text>
<text x="97" y="178" text-anchor="middle" font-size="13" fill="#1d2a25">自己的栈</text>
<text x="97" y="200" text-anchor="middle" font-size="13" fill="#1d2a25">自己的</text>
<text x="97" y="218" text-anchor="middle" font-size="13" fill="#1d2a25">PC 和寄存器</text>
<rect x="170.0" y="128" width="126.0" height="128" rx="5" fill="#e3edf9" stroke="#3a7bd5" stroke-width="1.5"/>
<text x="233" y="150" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">线程 2</text>
<text x="233" y="178" text-anchor="middle" font-size="13" fill="#1d2a25">自己的栈</text>
<text x="233" y="200" text-anchor="middle" font-size="13" fill="#1d2a25">自己的</text>
<text x="233" y="218" text-anchor="middle" font-size="13" fill="#1d2a25">PC 和寄存器</text>
<rect x="330" y="20" width="290" height="250" rx="8" fill="#f4f7f5" stroke="#1d2a25" stroke-width="2"/>
<text x="475" y="42" text-anchor="middle" font-weight="bold" fill="#1d2a25">进程 B</text>
<rect x="344" y="54" width="262" height="60" rx="5" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1.5"/>
<text x="475" y="78" text-anchor="middle" font-size="13" fill="#1d2a25">共享：代码、全局变量、堆</text>
<text x="475" y="100" text-anchor="middle" font-size="13" fill="#1d2a25">打开的文件</text>
<rect x="344.0" y="128" width="80.7" height="128" rx="5" fill="#e3edf9" stroke="#3a7bd5" stroke-width="1.5"/>
<text x="384.333" y="150" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">线程 1</text>
<text x="384.333" y="178" text-anchor="middle" font-size="13" fill="#1d2a25">自己的栈</text>
<text x="384.333" y="200" text-anchor="middle" font-size="13" fill="#1d2a25">自己的</text>
<text x="384.333" y="218" text-anchor="middle" font-size="13" fill="#1d2a25">PC 和寄存器</text>
<rect x="434.7" y="128" width="80.7" height="128" rx="5" fill="#e3edf9" stroke="#3a7bd5" stroke-width="1.5"/>
<text x="475" y="150" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">线程 2</text>
<text x="475" y="178" text-anchor="middle" font-size="13" fill="#1d2a25">自己的栈</text>
<text x="475" y="200" text-anchor="middle" font-size="13" fill="#1d2a25">自己的</text>
<text x="475" y="218" text-anchor="middle" font-size="13" fill="#1d2a25">PC 和寄存器</text>
<rect x="525.3" y="128" width="80.7" height="128" rx="5" fill="#e3edf9" stroke="#3a7bd5" stroke-width="1.5"/>
<text x="565.667" y="150" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">线程 3</text>
<text x="565.667" y="178" text-anchor="middle" font-size="13" fill="#1d2a25">自己的栈</text>
<text x="565.667" y="200" text-anchor="middle" font-size="13" fill="#1d2a25">自己的</text>
<text x="565.667" y="218" text-anchor="middle" font-size="13" fill="#1d2a25">PC 和寄存器</text>
<text x="320" y="292" text-anchor="middle" font-size="13" fill="#1d2a25">进程之间互相隔离；同一进程里的线程共享内存，但各有自己的栈</text>
</svg>

共享内存带来了好处：线程之间传数据，只要传一个指针；创建和切换线程比进程便宜得多，因为不用换一整套内存；多个线程还能同时跑在不同的核心上。

代价也来自共享：一个线程写坏了内存，整个进程一起崩溃；几个线程同时修改同一个数据，还可能出错，后面会专门讲。

在 Python 里开一个线程：

```
import threading
def work(name):
    print(name, "开始干活")
t = threading.Thread(target=work, args=("线程1",))
t.start()    # 新线程开始运行 work
t.join()     # 等它结束
```

常用的 CPython 有一把“全局解释器锁”，同一时刻只让一个线程执行 Python 字节码，所以纯 Python 计算开多个线程并不会更快；要用满多个核心，常改用多个进程。

| | 进程 | 线程 |
|---|---|---|
| 内存 | 各自一份，互相隔离 | 共享所在进程的内存 |
| 创建和切换 | 较慢 | 较快 |
| 一个出错 | 不影响别的进程 | 整个进程一起崩溃 |
| 交换数据 | 要经过操作系统 | 直接读写共享变量 |

浏览器给每个标签页开一个进程，就是看中了隔离：一个网页崩溃，不会带垮整个浏览器。

## 常见错误

- 把程序和进程混为一谈：程序是文件，进程是正在运行的实例。
- 以为同一进程的线程连局部变量也共享：局部变量在各自的栈上，共享的是全局变量和堆。
- 以为线程开得越多越快：超过核心数以后，多出来的线程只能轮流跑，还增加切换开销。

### 自测

1. 同一个程序运行了三次，有几个进程？它们共享内存吗？
2. 同一进程的两个线程，哪些东西是各自一份？
3. 上下文切换时，操作系统必须保存当前进程的什么？

答案：1. 三个进程，各有自己的内存，互不共享。2. PC、寄存器和栈。3. PC 和全部寄存器的值（包括栈指针），以便以后从断点继续执行。""",
        "调度": """## 一位老师，一群学生

自习课上只有一位老师，却有二十个学生要问问题。老师可以按举手先后，一个一个从头讲到尾；也可以每人先讲两分钟，没讲完的回去排队；碰到明天就要考试的学生，还可以让他先问。

操作系统面对的是同样的问题：就绪的进程（和线程）很多，核心只有几个。决定“下一个让谁运行、运行多久”的那部分操作系统叫**调度器**，它用的规则叫**调度算法**。好的调度要兼顾几个目标：总的活干得多、你点一下鼠标马上有反应、每个进程都能分到时间、有截止时间的任务（如播放声音）不误时。

衡量一个任务等了多久，常用**周转时间**：从任务到达到它完成，一共经过的时间。

## 先来先服务

最简单的规则：谁先来谁先运行，一直运行到结束。问题是**短任务被长任务堵住**。三个任务同时到达，A 需要 24 毫秒，B、C 各需要 3 毫秒：

- 按 A、B、C 的顺序：完成时刻是 24、27、30，平均周转时间 `(24 + 27 + 30) ÷ 3 = 27` 毫秒；
- 若让短的先做，按 B、C、A：完成时刻 3、6、30，平均只有 13 毫秒。

可见“短的先做”平均等待最短，但调度器事先往往不知道一个任务要运行多久。

## 时间片轮转

**时间片轮转**规定一个时间片 q，比如 4 毫秒：

1. 就绪的进程排成一队，队头的进程最多运行 q；
2. 时间片用完还没做完，就回到队尾重新排；做完了或阻塞了，就离开队伍；
3. 轮到下一个。

同样三个任务，q = 4 毫秒：A 先运行 4 毫秒回去排队；B 运行 3 毫秒完成（第 7 毫秒）；C 运行 3 毫秒完成（第 10 毫秒）；最后 A 独自运行到第 30 毫秒。平均周转时间 `(30 + 7 + 10) ÷ 3 ≈ 15.7` 毫秒，短任务不再被长任务堵住。

<svg viewBox="0 0 640 260" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<text x="100" y="54" text-anchor="end" font-size="13" font-weight="bold" fill="#1d2a25">先来先服务</text>
<rect x="110" y="30" width="384" height="36" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.5"/>
<text x="302" y="54" text-anchor="middle" font-weight="bold" fill="#1d2a25">A</text>
<rect x="494" y="30" width="48" height="36" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1.5"/>
<text x="518" y="54" text-anchor="middle" font-weight="bold" fill="#1d2a25">B</text>
<rect x="542" y="30" width="48" height="36" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1.5"/>
<text x="566" y="54" text-anchor="middle" font-weight="bold" fill="#1d2a25">C</text>
<text x="100" y="144" text-anchor="end" font-size="13" font-weight="bold" fill="#1d2a25">轮转 q=4</text>
<rect x="110" y="120" width="64" height="36" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.5"/>
<text x="142" y="144" text-anchor="middle" font-weight="bold" fill="#1d2a25">A</text>
<rect x="174" y="120" width="48" height="36" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1.5"/>
<text x="198" y="144" text-anchor="middle" font-weight="bold" fill="#1d2a25">B</text>
<rect x="222" y="120" width="48" height="36" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1.5"/>
<text x="246" y="144" text-anchor="middle" font-weight="bold" fill="#1d2a25">C</text>
<rect x="270" y="120" width="320" height="36" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.5"/>
<text x="430" y="144" text-anchor="middle" font-weight="bold" fill="#1d2a25">A</text>
<line x1="110" y1="66" x2="110" y2="72" stroke="#1d2a25"/>
<text x="110" y="86" text-anchor="middle" font-size="13" fill="#1d2a25">0</text>
<line x1="110" y1="156" x2="110" y2="162" stroke="#1d2a25"/>
<text x="110" y="176" text-anchor="middle" font-size="13" fill="#1d2a25">0</text>
<line x1="174" y1="156" x2="174" y2="162" stroke="#1d2a25"/>
<text x="174" y="176" text-anchor="middle" font-size="13" fill="#1d2a25">4</text>
<line x1="222" y1="156" x2="222" y2="162" stroke="#1d2a25"/>
<text x="222" y="176" text-anchor="middle" font-size="13" fill="#1d2a25">7</text>
<line x1="270" y1="156" x2="270" y2="162" stroke="#1d2a25"/>
<text x="270" y="176" text-anchor="middle" font-size="13" fill="#1d2a25">10</text>
<line x1="494" y1="66" x2="494" y2="72" stroke="#1d2a25"/>
<text x="494" y="86" text-anchor="middle" font-size="13" fill="#1d2a25">24</text>
<line x1="542" y1="66" x2="542" y2="72" stroke="#1d2a25"/>
<text x="542" y="86" text-anchor="middle" font-size="13" fill="#1d2a25">27</text>
<line x1="590" y1="66" x2="590" y2="72" stroke="#1d2a25"/>
<text x="590" y="86" text-anchor="middle" font-size="13" fill="#1d2a25">30</text>
<line x1="590" y1="156" x2="590" y2="162" stroke="#1d2a25"/>
<text x="590" y="176" text-anchor="middle" font-size="13" fill="#1d2a25">30</text>
<text x="590" y="102" text-anchor="end" font-size="13" fill="#d0453a">平均周转 27 毫秒</text>
<text x="590" y="192" text-anchor="end" font-size="13" fill="#2f8f5b">平均周转约 15.7 毫秒</text>
<text x="320" y="228" text-anchor="middle" font-size="13" fill="#1d2a25">单位：毫秒。轮转让短任务 B、C 不必等 A 做完</text>
<text x="320" y="250" text-anchor="middle" font-size="13" fill="#5a6660">A 后面那段其实也是一片片时间片，只是没有别人可轮</text>
</svg>

轮转最大的好处是**响应快**：有 n 个进程时，每个进程最多等 `(n - 1) × q` 就能轮到。

时间片该多长？

- **太长**：退化成先来先服务，按键后要等很久才有反应；
- **太短**：上下文切换的开销占比变大。若切换一次要 10 微秒，时间片 0.1 毫秒时，约 `10 ÷ 110 ≈ 9%` 的时间浪费在切换上；时间片 10 毫秒时只有约 0.1%。

实际系统的时间片一般在 1 到 10 毫秒之间，并且会动态调整。

## 优先级

进程的轻重缓急不同：播放音乐的进程晚几毫秒就会卡顿，界面要立刻响应点击，而后台备份晚一点没关系。于是给每个进程一个**优先级**：调度器总是先运行优先级最高的就绪进程，同一级里再轮转。

<svg viewBox="0 0 640 230" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c25k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker><marker id="c25g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#2f8f5b"/></marker></defs>
<text x="42" y="56" font-size="13" font-weight="bold" fill="#1d2a25">高优先级</text>
<rect x="110" y="30" width="330" height="40" rx="5" fill="#ffffff" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="120" y="36" width="95" height="28" rx="4" fill="#fbe9e6" stroke="#1d2a25"/>
<text x="167" y="55" text-anchor="middle" font-size="13" fill="#1d2a25">播放音乐</text>
<rect x="225" y="36" width="95" height="28" rx="4" fill="#fbe9e6" stroke="#1d2a25"/>
<text x="272" y="55" text-anchor="middle" font-size="13" fill="#1d2a25">界面响应</text>
<line x1="440" y1="50" x2="500" y2="50" stroke="#1d2a25" stroke-width="2.5" stroke-dasharray="0" marker-end="url(#c25k)"/>
<text x="42" y="114" font-size="13" font-weight="bold" fill="#1d2a25">中优先级</text>
<rect x="110" y="88" width="330" height="40" rx="5" fill="#ffffff" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="120" y="94" width="95" height="28" rx="4" fill="#fbf0dd" stroke="#1d2a25"/>
<text x="167" y="113" text-anchor="middle" font-size="13" fill="#1d2a25">浏览器</text>
<rect x="225" y="94" width="95" height="28" rx="4" fill="#fbf0dd" stroke="#1d2a25"/>
<text x="272" y="113" text-anchor="middle" font-size="13" fill="#1d2a25">编辑器</text>
<line x1="440" y1="108" x2="500" y2="64" stroke="#1d2a25" stroke-width="1" stroke-dasharray="4,3" marker-end="url(#c25k)"/>
<text x="42" y="172" font-size="13" font-weight="bold" fill="#1d2a25">低优先级</text>
<rect x="110" y="146" width="330" height="40" rx="5" fill="#ffffff" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="120" y="152" width="95" height="28" rx="4" fill="#e3edf9" stroke="#1d2a25"/>
<text x="167" y="171" text-anchor="middle" font-size="13" fill="#1d2a25">后台备份</text>
<line x1="440" y1="166" x2="500" y2="64" stroke="#1d2a25" stroke-width="1" stroke-dasharray="4,3" marker-end="url(#c25k)"/>
<rect x="502" y="40" width="100" height="48" rx="6" fill="#e3f1e8" stroke="#1d2a25" stroke-width="2"/>
<text x="552" y="69" text-anchor="middle" font-weight="bold" fill="#1d2a25">核心</text>
<text x="552" y="112" text-anchor="middle" font-size="13" fill="#1d2a25">先从最高的</text>
<text x="552" y="128" text-anchor="middle" font-size="13" fill="#1d2a25">非空队列里取</text>
<path d="M38,182 C8,182 8,48 38,48" fill="none" stroke="#2f8f5b" stroke-width="2" marker-end="url(#c25g)"/>
<text x="30" y="212" font-size="13" fill="#2f8f5b">老化：等太久的进程往上升，避免“饿死”</text>
</svg>

只按优先级会出现**饿死**：高优先级的进程源源不断，低优先级的永远轮不上。办法是“等得越久，优先级越高”，叫**老化**。

很多系统的优先级是动态的：经常因为等键盘、等网络而主动让出核心的进程，多半是交互程序，就提高它的优先级；总是用满时间片的计算型进程，就适当降低。Linux 的调度器记录每个进程已经用了多少处理器时间，总是挑“用得最少”的那个运行，优先级高的进程，记账时按较慢的速度累加。用 `nice` 命令可以调整一个进程的优先级。

## 为什么看起来所有程序在同时运行

人的感觉很迟钝：屏幕每秒刷新 60 次，一帧约 16.7 毫秒，几十毫秒以内的停顿根本察觉不到。如果十个程序每个分到 2 毫秒，每个程序每 20 毫秒就能运行一次，在你看来它们都在一刻不停地运行。

再说，大多数进程大多数时间都处于阻塞状态，在等你按键、等网络数据，真正抢着用处理器的并不多。加上多核心，确实有几个程序是真正同时在跑的。轮流着跑叫**并发**，真正同时跑叫**并行**，一台多核电脑两者都有。

## 常见错误

- 以为轮转能让所有任务更快完成：它让响应更快、更公平，但总时间因为切换反而略长。
- 以为时间片越短越好：切换开销会吃掉越来越多的时间。
- 以为高优先级的进程会一直独占处理器：它一阻塞，或时间片用完，别的进程就有机会。

### 自测

1. 三个任务同时到达：A 8 毫秒、B 2 毫秒、C 4 毫秒，按 A、B、C 先来先服务，平均周转时间是多少？
2. 同样的任务用时间片 2 毫秒轮转（顺序 A、B、C），各在何时完成？
3. 切换一次要 5 微秒，时间片 1 毫秒，切换开销约占多少？

答案：1. 完成于 8、10、14 毫秒，平均 `32 ÷ 3 ≈ 10.7` 毫秒。2. B 在 4 毫秒、C 在 10 毫秒、A 在 14 毫秒完成，平均约 9.3 毫秒。3. `5 ÷ (1000 + 5) ≈ 0.5%`。""",
        "虚拟内存": """## 每位客人都以为自己住在 1 号房

一家酒店给每位客人的房卡上都印着“1 号房”。客人刷卡时，前台的系统悄悄把“这位客人的 1 号”换成真实的房间，张三的 1 号是 305，李四的 1 号是 712。客人们互不知道对方住哪，也进不了别人的房间。

进程使用内存也是这样。在一台 64 位电脑上打开两个程序，打印它们各自某个变量的地址，可能都是 `0x55d0c4a2b010`，存的却是不同的数据：**每个进程都以为自己独占了一整片从 0 开始的内存**。

## 虚拟地址和物理地址

程序里用的地址都是**虚拟地址**。处理器每次访问内存，都由内部的**内存管理单元**（MMU）把虚拟地址翻译成内存条上真实的**物理地址**，翻译用的表由操作系统为每个进程分别准备。

这样做的好处：

- **隔离**：一个进程的表里根本没有别人的内存，想访问也没有地址可用；
- **简单**：每个程序都可以假定自己从同样的地址开始，编译、链接时不必管别的程序；
- **灵活**：程序看到的是连续的一大片，实际上可以零散地放在物理内存各处，甚至暂时放在硬盘上。

## 分页和页表

逐个字节地记录对应关系，表会比内存还大。办法是把内存切成固定大小的块，叫**页**，通常 4 KiB（`2^12` 字节）。虚拟地址分成两段：

- **页号**：高位，指出在哪一页；
- **页内偏移**：低 12 位，指出在页里的第几个字节，翻译时**原样保留**。

每个进程有一张**页表**，第 i 项记录“虚拟页 i 放在物理内存的哪个**页框**”，外加几个标志位：这一页在不在内存里、能否写、能否当指令执行、用户程序能不能碰、最近是否被访问过、是否被改过。

例：页大小 4 KiB，虚拟地址 `0x12345` 的页号是 `0x12`，偏移是 `0x345`。页表说虚拟页 `0x12` 在页框 `0x7A`，物理地址就是 `0x7A345`。

<svg viewBox="0 0 640 268" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c26k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<text x="40" y="30" font-weight="bold" fill="#1d2a25">虚拟地址 0x12345</text>
<rect x="40" y="42" width="150" height="40" fill="#fbf0dd" stroke="#1d2a25" stroke-width="2"/>
<text x="115" y="67" text-anchor="middle" fill="#1d2a25">页号 0x12</text>
<rect x="190" y="42" width="150" height="40" fill="#e3f1e8" stroke="#1d2a25" stroke-width="2"/>
<text x="265" y="67" text-anchor="middle" fill="#1d2a25">偏移 0x345</text>
<text x="420" y="30" font-size="13" font-weight="bold" fill="#1d2a25">页表（每个进程一张）</text>
<rect x="420" y="42" width="80" height="28" fill="#ffffff" stroke="#1d2a25"/>
<text x="460" y="61" text-anchor="middle" font-size="13" fill="#1d2a25">…</text>
<rect x="500" y="42" width="110" height="28" fill="#ffffff" stroke="#1d2a25"/>
<text x="555" y="61" text-anchor="middle" font-size="13" fill="#1d2a25">…</text>
<rect x="420" y="70" width="80" height="28" fill="#ffffff" stroke="#1d2a25"/>
<text x="460" y="89" text-anchor="middle" font-size="13" fill="#1d2a25">0x11</text>
<rect x="500" y="70" width="110" height="28" fill="#ffffff" stroke="#1d2a25"/>
<text x="555" y="89" text-anchor="middle" font-size="13" fill="#1d2a25">0x3C</text>
<rect x="420" y="98" width="80" height="28" fill="#fff6d8" stroke="#1d2a25"/>
<text x="460" y="117" text-anchor="middle" font-size="13" fill="#1d2a25">0x12</text>
<rect x="500" y="98" width="110" height="28" fill="#fff6d8" stroke="#1d2a25"/>
<text x="555" y="117" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">0x7A</text>
<rect x="420" y="126" width="80" height="28" fill="#ffffff" stroke="#1d2a25"/>
<text x="460" y="145" text-anchor="middle" font-size="13" fill="#1d2a25">0x13</text>
<rect x="500" y="126" width="110" height="28" fill="#ffffff" stroke="#1d2a25"/>
<text x="555" y="145" text-anchor="middle" font-size="13" fill="#1d2a25">不在内存</text>
<rect x="420" y="154" width="80" height="28" fill="#ffffff" stroke="#1d2a25"/>
<text x="460" y="173" text-anchor="middle" font-size="13" fill="#1d2a25">…</text>
<rect x="500" y="154" width="110" height="28" fill="#ffffff" stroke="#1d2a25"/>
<text x="555" y="173" text-anchor="middle" font-size="13" fill="#1d2a25">…</text>
<polyline points="115,82 115,110 418,110" fill="none" stroke="#1d2a25" stroke-width="2" marker-end="url(#c26k)"/>
<text x="250" y="104" text-anchor="middle" font-size="13" fill="#1d2a25">查表</text>
<polyline points="610,112 628,112 628,232 115,232 115,218" fill="none" stroke="#1d2a25" stroke-width="2" marker-end="url(#c26k)"/>
<line x1="265" y1="82" x2="265" y2="174" stroke="#2f8f5b" stroke-width="2" stroke-dasharray="5,4" marker-end="url(#c26k)"/>
<text x="275" y="140" font-size="13" fill="#2f8f5b">偏移原样照抄</text>
<text x="40" y="166" font-weight="bold" fill="#1d2a25">物理地址 0x7A345</text>
<rect x="40" y="176" width="150" height="40" fill="#fbf0dd" stroke="#1d2a25" stroke-width="2"/>
<text x="115" y="201" text-anchor="middle" fill="#1d2a25">页框 0x7A</text>
<rect x="190" y="176" width="150" height="40" fill="#e3f1e8" stroke="#1d2a25" stroke-width="2"/>
<text x="265" y="201" text-anchor="middle" fill="#1d2a25">偏移 0x345</text>
<text x="320" y="258" text-anchor="middle" font-size="13" fill="#1d2a25">页大小 4 KiB：低 12 位（3 个十六进制位）是偏移</text>
</svg>

64 位的地址空间极大，一张平铺的页表放不下，所以页表做成好几层的树，只为真正用到的区域建表。每次访问内存都要先查页表，太慢，处理器里还有一个专门缓存最近翻译结果的小表，叫 **TLB**，绝大多数翻译在这里一步完成。

上下文切换时，操作系统只要把处理器里“当前页表在哪”的寄存器换成新进程的，整个内存视图就跟着换了。

<svg viewBox="0 0 640 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c26a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#3a7bd5"/></marker><marker id="c26o" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d08a1d"/></marker><marker id="c26r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d0453a"/></marker></defs>
<text x="75" y="24" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">进程 A 的虚拟内存</text>
<rect x="20" y="36" width="110" height="30" fill="#eeeeee" stroke="#1d2a25"/>
<text x="75" y="56" text-anchor="middle" font-size="13" fill="#1d2a25">页 0（不映射）</text>
<rect x="20" y="66" width="110" height="30" fill="#e3edf9" stroke="#1d2a25"/>
<text x="75" y="86" text-anchor="middle" font-size="13" fill="#1d2a25">页 1 代码</text>
<rect x="20" y="96" width="110" height="30" fill="#e3edf9" stroke="#1d2a25"/>
<text x="75" y="116" text-anchor="middle" font-size="13" fill="#1d2a25">页 2 数据</text>
<rect x="20" y="126" width="110" height="30" fill="#e3edf9" stroke="#1d2a25"/>
<text x="75" y="146" text-anchor="middle" font-size="13" fill="#1d2a25">页 3 堆</text>
<rect x="20" y="156" width="110" height="30" fill="#e3edf9" stroke="#1d2a25"/>
<text x="75" y="176" text-anchor="middle" font-size="13" fill="#1d2a25">页 4 栈</text>
<text x="560" y="24" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">进程 B 的虚拟内存</text>
<rect x="500" y="36" width="120" height="30" fill="#eeeeee" stroke="#1d2a25"/>
<text x="560" y="56" text-anchor="middle" font-size="13" fill="#1d2a25">页 0（不映射）</text>
<rect x="500" y="66" width="120" height="30" fill="#fbf0dd" stroke="#1d2a25"/>
<text x="560" y="86" text-anchor="middle" font-size="13" fill="#1d2a25">页 1 代码</text>
<rect x="500" y="96" width="120" height="30" fill="#fbf0dd" stroke="#1d2a25"/>
<text x="560" y="116" text-anchor="middle" font-size="13" fill="#1d2a25">页 2 数据</text>
<rect x="500" y="126" width="120" height="30" fill="#fbf0dd" stroke="#1d2a25"/>
<text x="560" y="146" text-anchor="middle" font-size="13" fill="#1d2a25">页 3 堆</text>
<rect x="500" y="156" width="120" height="30" fill="#fbf0dd" stroke="#1d2a25"/>
<text x="560" y="176" text-anchor="middle" font-size="13" fill="#1d2a25">页 4 栈</text>
<text x="330" y="24" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">物理内存（页框）</text>
<rect x="260" y="36" width="140" height="30" fill="#e3edf9" stroke="#1d2a25"/>
<text x="330" y="56" text-anchor="middle" font-size="13" fill="#1d2a25">框 0：A 页 2</text>
<rect x="260" y="66" width="140" height="30" fill="#fbf0dd" stroke="#1d2a25"/>
<text x="330" y="86" text-anchor="middle" font-size="13" fill="#1d2a25">框 1：B 页 1</text>
<rect x="260" y="96" width="140" height="30" fill="#ffffff" stroke="#1d2a25"/>
<text x="330" y="116" text-anchor="middle" font-size="13" fill="#1d2a25">框 2：空闲</text>
<rect x="260" y="126" width="140" height="30" fill="#e3edf9" stroke="#1d2a25"/>
<text x="330" y="146" text-anchor="middle" font-size="13" fill="#1d2a25">框 3：A 页 1</text>
<rect x="260" y="156" width="140" height="30" fill="#fbf0dd" stroke="#1d2a25"/>
<text x="330" y="176" text-anchor="middle" font-size="13" fill="#1d2a25">框 4：B 页 4</text>
<rect x="260" y="186" width="140" height="30" fill="#e3edf9" stroke="#1d2a25"/>
<text x="330" y="206" text-anchor="middle" font-size="13" fill="#1d2a25">框 5：A 页 4</text>
<rect x="260" y="216" width="140" height="30" fill="#fbf0dd" stroke="#1d2a25"/>
<text x="330" y="236" text-anchor="middle" font-size="13" fill="#1d2a25">框 6：B 页 2</text>
<rect x="260" y="246" width="140" height="30" fill="#e3edf9" stroke="#1d2a25"/>
<text x="330" y="266" text-anchor="middle" font-size="13" fill="#1d2a25">框 7：A 页 3</text>
<line x1="130" y1="81" x2="258" y2="141" stroke="#3a7bd5" stroke-width="1.5" marker-end="url(#c26a)"/>
<line x1="130" y1="111" x2="258" y2="51" stroke="#3a7bd5" stroke-width="1.5" marker-end="url(#c26a)"/>
<line x1="130" y1="141" x2="258" y2="261" stroke="#3a7bd5" stroke-width="1.5" marker-end="url(#c26a)"/>
<line x1="130" y1="171" x2="258" y2="201" stroke="#3a7bd5" stroke-width="1.5" marker-end="url(#c26a)"/>
<line x1="500" y1="81" x2="402" y2="81" stroke="#d08a1d" stroke-width="1.5" marker-end="url(#c26o)"/>
<line x1="500" y1="111" x2="402" y2="231" stroke="#d08a1d" stroke-width="1.5" marker-end="url(#c26o)"/>
<line x1="500" y1="171" x2="402" y2="171" stroke="#d08a1d" stroke-width="1.5" marker-end="url(#c26o)"/>
<rect x="430" y="230" width="160" height="44" rx="6" fill="#eeeeee" stroke="#1d2a25" stroke-width="1.5"/>
<text x="510" y="257" text-anchor="middle" font-size="13" fill="#1d2a25">硬盘交换区：B 页 3</text>
<polyline points="620,141 632,141 632,252 592,252" fill="none" stroke="#d0453a" stroke-width="1.5" stroke-dasharray="4,3" marker-end="url(#c26r)"/>
<text x="20" y="300" font-size="13" fill="#1d2a25">两个进程都有“页 1”“页 2”，却映射到不同的页框；B 的页 3 暂时被换到了硬盘上</text>
<text x="20" y="322" font-size="13" fill="#5a6660">页 0 谁都不映射：访问空指针立刻缺页，被当作非法访问</text>
</svg>

## 缺页

如果页表项标着“这一页不在内存里”，处理器就产生一个**缺页异常**，跳进操作系统处理。缺页不一定是错误，分几种情况：

- **还没装进来**：程序启动时，操作系统并不把整个程序读进内存，而是等某一页第一次被用到时才去硬盘读；`malloc` 了一大块内存，也是第一次写入某页时才真正分配页框。操作系统找一个空闲页框，填好内容，更新页表，再让那条指令重新执行，程序完全感觉不到。
- **被换出到硬盘了**：从硬盘读回来，同样处理（见下）。
- **非法访问**：地址不属于这个进程的任何区域（比如访问空指针，第 0 页从不映射），或者往只读的页里写。操作系统就终止这个进程，也就是常见的“段错误”。

## 内存不够时发生什么

所有进程要的内存加起来超过了物理内存：

1. 操作系统挑一些**最近很少用**的页，如果它们被改过，先写到硬盘上的**交换区**，然后把页表项标成“不在内存”，腾出页框给急需的进程；
2. 以后谁再访问这些页，就会缺页，再从硬盘读回来，同时可能把别的页换出去。

硬盘比内存慢上千倍，偶尔换一下还好；如果几个进程经常要用的页加起来远超内存，就会不停地换进换出，硬盘灯狂闪，机器几乎卡死，这叫**抖动**。再不够，Linux 会挑一个占内存最多的进程直接杀掉；手机系统会关掉后台应用，这就是切回某个应用时它要重新加载的原因。

## 常见错误

- 以为虚拟内存就是“把硬盘当内存用”：交换只是它的一个用途，地址翻译和隔离才是核心。
- 以为两个进程里相同的地址指向同一块内存：它们是各自的虚拟地址，通常对应不同的物理页框。
- 以为缺页就是出错：大多数缺页是正常的按需装入。

### 自测

1. 页大小 4 KiB，虚拟地址 `0x5ABC` 的页号和偏移各是多少？
2. 若虚拟页 5 映射到页框 `0x21`，物理地址是多少？
3. 访问空指针为什么会导致程序被终止？

答案：1. 页号 `0x5`，偏移 `0xABC`。2. `0x21ABC`。3. 第 0 页从不映射，访问它触发缺页，操作系统发现这是非法地址，就终止进程。""",
        "文件系统": """## 仓库、货架和登记簿

设想一座巨大的仓库，货架格子大小一样，每格有编号。一本厚书要拆成一页页放进空格子里，未必挨在一起；另有一本登记簿，写着“《某某》放在第 17、18、902 格”。找书时先查登记簿，再去对应的格子取。

硬盘和固态硬盘就是这座仓库：它们只会“读第 N 块”“写第 N 块”，块的大小固定，根本不知道什么叫“文件”“文件名”。**文件系统**是操作系统里的一套规矩，负责在一块块的存储上搭出文件和文件夹。Windows 常用 NTFS，Linux 常用 ext4，苹果用 APFS，U 盘常用 FAT32 或 exFAT。

## 文件怎样变成块

文件系统把磁盘分成大小相同的**块**，通常 4 KiB。一个文件的内容放在若干块里，最后一块往往用不满，空着的部分也不能给别人用。所以一个只有 1 个字节的文件，在磁盘上也要占 4 KiB，这就是文件属性里“大小”和“占用空间”不同的原因。

每个文件还有一份**元数据**，在 Linux 的文件系统里叫 **inode**（索引节点），记录：

- 文件有多大、属于谁、谁能读写、什么时候修改过；
- 内容放在哪些块里。为了省地方，常记成一段段的“从第 5000 块开始，连续 300 块”。

注意：**文件名不在 inode 里**，它在目录里（见下文）。

文件系统还要知道哪些块是空的，常用一张**位图**：每一块对应 1 位，1 表示已用，0 表示空闲。一块 1 TB 的硬盘按 4 KiB 分块，约有 2.44 亿块，位图约 30 MB。

一个文件的块散落在磁盘各处，叫**碎片**。对机械硬盘，磁头要来回移动，读起来很慢，所以文件系统会尽量给文件分配连续的块；固态硬盘没有磁头，碎片的影响小得多。

## 目录

**目录**（文件夹）本身也是一个文件，只是内容很特别：一张“名字 → inode 编号”的表。

打开 `/home/li/notes.txt` 的过程：

1. 根目录 `/` 的 inode 编号是固定的，读出根目录的内容，查到名字 `home` 对应的 inode；
2. 读 home 目录，查到 `li`；
3. 读 li 目录，查到 `notes.txt` 对应的 inode；
4. 从这个 inode 里得知内容在哪些块，读出来。

<svg viewBox="0 0 640 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c27k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker><marker id="c27b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#3a7bd5"/></marker></defs>
<text x="85" y="32" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">目录 /</text>
<rect x="20" y="40" width="130" height="78" fill="#ffffff" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="20" y="40" width="130" height="26" fill="#ffffff" stroke="#1d2a25"/>
<text x="28" y="58" font-size="13" fill="#1d2a25">bin</text>
<text x="142" y="58" text-anchor="end" font-size="13" fill="#1d2a25">12</text>
<rect x="20" y="66" width="130" height="26" fill="#fff6d8" stroke="#1d2a25"/>
<text x="28" y="84" font-size="13" font-weight="bold" fill="#1d2a25">home</text>
<text x="142" y="84" text-anchor="end" font-size="13" fill="#1d2a25">40</text>
<rect x="20" y="92" width="130" height="26" fill="#ffffff" stroke="#1d2a25"/>
<text x="28" y="110" font-size="13" fill="#1d2a25">etc</text>
<text x="142" y="110" text-anchor="end" font-size="13" fill="#1d2a25">7</text>
<text x="240" y="32" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">目录 home（40）</text>
<rect x="175" y="40" width="130" height="52" fill="#ffffff" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="175" y="40" width="130" height="26" fill="#fff6d8" stroke="#1d2a25"/>
<text x="183" y="58" font-size="13" font-weight="bold" fill="#1d2a25">li</text>
<text x="297" y="58" text-anchor="end" font-size="13" fill="#1d2a25">88</text>
<rect x="175" y="66" width="130" height="26" fill="#ffffff" stroke="#1d2a25"/>
<text x="183" y="84" font-size="13" fill="#1d2a25">wang</text>
<text x="297" y="84" text-anchor="end" font-size="13" fill="#1d2a25">91</text>
<text x="395" y="32" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">目录 li（88）</text>
<rect x="330" y="40" width="130" height="52" fill="#ffffff" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="330" y="40" width="130" height="26" fill="#ffffff" stroke="#1d2a25"/>
<text x="338" y="58" font-size="13" fill="#1d2a25">photo.jpg</text>
<text x="452" y="58" text-anchor="end" font-size="13" fill="#1d2a25">130</text>
<rect x="330" y="66" width="130" height="26" fill="#fff6d8" stroke="#1d2a25"/>
<text x="338" y="84" font-size="13" font-weight="bold" fill="#1d2a25">notes.txt</text>
<text x="452" y="84" text-anchor="end" font-size="13" fill="#1d2a25">205</text>
<line x1="150" y1="79" x2="173" y2="53" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#c27k)"/>
<line x1="305" y1="53" x2="328" y2="53" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#c27k)"/>
<rect x="490" y="30" width="130" height="100" rx="6" fill="#e3edf9" stroke="#1d2a25" stroke-width="2"/>
<text x="555" y="50" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">inode 205</text>
<text x="500" y="72" font-size="13" fill="#1d2a25">大小 10 KB</text>
<text x="500" y="92" font-size="13" fill="#1d2a25">所有者 li</text>
<text x="500" y="112" font-size="13" font-weight="bold" fill="#3a7bd5">块：3、4、9</text>
<line x1="460" y1="79" x2="488" y2="79" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#c27k)"/>
<text x="20" y="172" font-size="13" font-weight="bold" fill="#1d2a25">磁盘上的块：</text>
<rect x="20" y="184" width="35" height="35" fill="#eeeeee" stroke="#1d2a25" stroke-width="1"/>
<text x="37.5" y="206" text-anchor="middle" font-size="13" fill="#1d2a25">0</text>
<rect x="57" y="184" width="35" height="35" fill="#eeeeee" stroke="#1d2a25" stroke-width="1"/>
<text x="74.5" y="206" text-anchor="middle" font-size="13" fill="#1d2a25">1</text>
<rect x="94" y="184" width="35" height="35" fill="#ffffff" stroke="#1d2a25" stroke-width="1"/>
<text x="111.5" y="206" text-anchor="middle" font-size="13" fill="#1d2a25">2</text>
<rect x="131" y="184" width="35" height="35" fill="#e3edf9" stroke="#1d2a25" stroke-width="2"/>
<text x="148.5" y="206" text-anchor="middle" font-size="13" fill="#1d2a25">3</text>
<rect x="168" y="184" width="35" height="35" fill="#e3edf9" stroke="#1d2a25" stroke-width="2"/>
<text x="185.5" y="206" text-anchor="middle" font-size="13" fill="#1d2a25">4</text>
<rect x="205" y="184" width="35" height="35" fill="#ffffff" stroke="#1d2a25" stroke-width="1"/>
<text x="222.5" y="206" text-anchor="middle" font-size="13" fill="#1d2a25">5</text>
<rect x="242" y="184" width="35" height="35" fill="#eeeeee" stroke="#1d2a25" stroke-width="1"/>
<text x="259.5" y="206" text-anchor="middle" font-size="13" fill="#1d2a25">6</text>
<rect x="279" y="184" width="35" height="35" fill="#ffffff" stroke="#1d2a25" stroke-width="1"/>
<text x="296.5" y="206" text-anchor="middle" font-size="13" fill="#1d2a25">7</text>
<rect x="316" y="184" width="35" height="35" fill="#ffffff" stroke="#1d2a25" stroke-width="1"/>
<text x="333.5" y="206" text-anchor="middle" font-size="13" fill="#1d2a25">8</text>
<rect x="353" y="184" width="35" height="35" fill="#e3edf9" stroke="#1d2a25" stroke-width="2"/>
<text x="370.5" y="206" text-anchor="middle" font-size="13" fill="#1d2a25">9</text>
<rect x="390" y="184" width="35" height="35" fill="#ffffff" stroke="#1d2a25" stroke-width="1"/>
<text x="407.5" y="206" text-anchor="middle" font-size="13" fill="#1d2a25">10</text>
<rect x="427" y="184" width="35" height="35" fill="#ffffff" stroke="#1d2a25" stroke-width="1"/>
<text x="444.5" y="206" text-anchor="middle" font-size="13" fill="#1d2a25">11</text>
<rect x="464" y="184" width="35" height="35" fill="#eeeeee" stroke="#1d2a25" stroke-width="1"/>
<text x="481.5" y="206" text-anchor="middle" font-size="13" fill="#1d2a25">12</text>
<rect x="501" y="184" width="35" height="35" fill="#eeeeee" stroke="#1d2a25" stroke-width="1"/>
<text x="518.5" y="206" text-anchor="middle" font-size="13" fill="#1d2a25">13</text>
<rect x="538" y="184" width="35" height="35" fill="#ffffff" stroke="#1d2a25" stroke-width="1"/>
<text x="555.5" y="206" text-anchor="middle" font-size="13" fill="#1d2a25">14</text>
<rect x="575" y="184" width="35" height="35" fill="#ffffff" stroke="#1d2a25" stroke-width="1"/>
<text x="592.5" y="206" text-anchor="middle" font-size="13" fill="#1d2a25">15</text>
<line x1="555" y1="132" x2="148.5" y2="182" stroke="#3a7bd5" stroke-width="1.2" marker-end="url(#c27b)"/>
<line x1="555" y1="132" x2="185.5" y2="182" stroke="#3a7bd5" stroke-width="1.2" marker-end="url(#c27b)"/>
<line x1="555" y1="132" x2="370.5" y2="182" stroke="#3a7bd5" stroke-width="1.2" marker-end="url(#c27b)"/>
<rect x="20" y="240" width="16" height="16" fill="#e3edf9" stroke="#1d2a25"/>
<text x="42" y="253" font-size="13" fill="#1d2a25">notes.txt 的块</text>
<rect x="160" y="240" width="16" height="16" fill="#eeeeee" stroke="#1d2a25"/>
<text x="182" y="253" font-size="13" fill="#1d2a25">别的文件的块</text>
<rect x="300" y="240" width="16" height="16" fill="#ffffff" stroke="#1d2a25"/>
<text x="322" y="253" font-size="13" fill="#1d2a25">空闲</text>
<text x="320" y="288" text-anchor="middle" font-size="13" fill="#1d2a25">目录把名字对到 inode 编号，inode 再指出内容在哪些块</text>
</svg>

明白了这一点，很多现象就好解释了：

- 在同一块磁盘上**移动**一个 10 GB 的文件一眨眼就完成，因为只是在两个目录里删掉、添上一行，数据块一动不动；而**复制**要把 10 GB 数据真的写一遍。
- **删除**文件也只是删掉目录里的一行，并把它的块在位图里标成空闲，数据本身还在磁盘上，直到被新文件覆盖。所以误删的文件常能恢复，而卖旧硬盘前要专门擦除。

## 为什么突然断电会丢数据

**原因一：数据还在内存里。**为了快，程序“写文件”时，操作系统通常只是把数据放进内存里的缓存，就告诉程序“写好了”，过一会儿（Linux 一般在 30 秒以内）才集中写到磁盘上。磁盘自己也有缓存。这时断电，缓存里的数据就没了。程序可以调用 `fsync`，要求操作系统立刻把某个文件真正写到磁盘上，等写完才返回；拔 U 盘前点“安全弹出”，也是为了把缓存写完。

**原因二：一件事要写好几处。**往文件末尾追加一块数据，至少要写三处：数据块本身、位图里把这块标成已用、inode 里加上这一块并改文件大小。三处不可能在同一瞬间写完。如果写完 inode 却还没改位图时断电，这块就被两个地方同时认作“已用”和“空闲”，以后可能分给另一个文件，两个文件就互相覆盖了。

**对策：日志。**现代文件系统大多是**日志文件系统**：

1. 先把这次要做的全部修改，按顺序写进磁盘上一块专门的**日志区**；
2. 写一条“提交”记录；
3. 再把修改真正写到各自的位置；
4. 完成后，把日志里这一条标为作废。

<svg viewBox="0 0 640 230" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c27k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="20" y="40" width="135" height="56" rx="6" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.8"/>
<text x="87" y="64" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">① 写日志</text>
<text x="87" y="84" text-anchor="middle" font-size="13" fill="#1d2a25">要改哪些地方</text>
<line x1="156" y1="68" x2="173" y2="68" stroke="#1d2a25" stroke-width="2" marker-end="url(#c27k)"/>
<rect x="175" y="40" width="135" height="56" rx="6" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1.8"/>
<text x="242" y="73" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">② 写提交记录</text>
<line x1="311" y1="68" x2="328" y2="68" stroke="#1d2a25" stroke-width="2" marker-end="url(#c27k)"/>
<rect x="330" y="40" width="135" height="56" rx="6" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.8"/>
<text x="397" y="64" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">③ 写到原位置</text>
<text x="397" y="84" text-anchor="middle" font-size="13" fill="#1d2a25">数据、位图、inode</text>
<line x1="466" y1="68" x2="483" y2="68" stroke="#1d2a25" stroke-width="2" marker-end="url(#c27k)"/>
<rect x="485" y="40" width="135" height="56" rx="6" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.8"/>
<text x="552" y="73" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">④ 作废这条日志</text>
<line x1="20" y1="120" x2="173" y2="120" stroke="#d0453a" stroke-width="4"/>
<text x="96" y="144" text-anchor="middle" font-size="13" fill="#d0453a">在这里断电：</text>
<text x="96" y="162" text-anchor="middle" font-size="13" fill="#d0453a">没有提交，丢弃</text>
<text x="96" y="180" text-anchor="middle" font-size="13" fill="#d0453a">= 什么也没发生</text>
<line x1="190" y1="120" x2="600" y2="120" stroke="#2f8f5b" stroke-width="4"/>
<text x="395" y="144" text-anchor="middle" font-size="13" fill="#2f8f5b">在这里断电：已经提交，重启时照日志重做一遍</text>
<text x="395" y="162" text-anchor="middle" font-size="13" fill="#2f8f5b">= 整件事都做完了</text>
<text x="320" y="214" text-anchor="middle" font-weight="bold" fill="#1d2a25">无论何时断电，一个操作要么全做了，要么全没做</text>
</svg>

断电重启后，文件系统只需检查日志：有“提交”记录的，照着日志再做一遍（重做一遍结果也一样）；没有提交的，当它没发生过。于是每个操作**要么全做了，要么全没做**，文件系统不会处在半截的、自相矛盾的状态。

日志一般只保证文件系统的结构不乱，最近几秒写进缓存的内容仍可能丢失。所以重要的程序会先把新内容写进一个临时文件，`fsync` 后再改名替换旧文件，改名这一步是一次完成的，任何时候断电，都能留下完整的旧版或新版。

## 常见错误

- 把“大小”当成“占用空间”：许多小文件会浪费不少空间。
- 以为删除就是抹掉了数据。
- 以为点了“保存”、程序说写好了，数据就一定在磁盘上了。
- 以为日志文件系统保证数据一点不丢：它保证的是结构一致。

### 自测

1. 块大小 4 KiB，一个 20000 字节的文件占几块？最后一块用了多少字节？
2. 为什么在同一块磁盘上移动大文件很快，复制却很慢？
3. 断电重启后，日志文件系统怎样处理日志里没有“提交”记录的那次操作？

答案：1. `20000 ÷ 4096 ≈ 4.9`，占 5 块；前 4 块共 16384 字节，最后一块用了 `20000 - 16384 = 3616` 字节。2. 移动只改目录里的一行，复制要把全部数据块重写一遍。3. 当它没有发生，直接丢弃，文件系统仍保持操作前的样子。""",
        "系统调用与驱动": """## 银行柜台

去银行取钱，你不能自己走进金库，而是在柜台填一张单子，柜员核对身份和余额后，替你去金库取。这样每个顾客都只能动自己的钱。

程序和硬件之间也隔着这样一道柜台。前几课说过，进程之间要互相隔离，页表只能由操作系统来管。如果任何程序都能直接改页表、直接读写硬盘，隔离就形同虚设。所以程序想读文件、上网、开新进程，都要**请操作系统代办**，这个“填单子”的动作叫**系统调用**。

## 用户态和内核态

处理器有不同的**特权级别**：

- **用户态**：普通程序在这里运行。一些敏感的指令不许执行，比如修改页表、关闭中断、直接访问设备；一旦执行，处理器就产生异常，交给操作系统处理（通常是终止这个程序）。
- **内核态**：操作系统的核心部分（**内核**）在这里运行，可以做任何事。

RISC-V 把这两级叫 U 模式和 S 模式（下面还有一个固件用的 M 模式）。正是这道硬件把守的门，让操作系统能管住所有程序。

## 一次系统调用的过程

Python 里的 `print("hi")`，一层层往下，最后会请求操作系统往“标准输出”写 3 个字节（`h`、`i` 和换行符）。在 RISC-V 的 Linux 上，最底层的指令是：

```
    li   a7, 64          # 系统调用号 64：write
    li   a0, 1           # 参数 1：文件描述符 1，即标准输出
    la   a1, msg         # 参数 2：数据所在的地址
    li   a2, 3           # 参数 3：写 3 个字节
    ecall                # 进入内核
```

1. 程序按约定把**系统调用号**放进 a7，参数放进 a0 到 a5；
2. 执行 `ecall`：处理器切换到内核态，跳到内核事先设定好的**固定入口**。程序不能自己选择跳到内核的哪里，这一点很关键；
3. 内核保存程序的寄存器，按调用号找到对应的处理函数，并且**检查参数**：这个地址真是该进程自己的内存吗？文件描述符 1 是打开的吗？
4. 把活干完，可能要交给驱动程序去操作硬件；
5. 把结果放进 a0（写了多少字节，出错时是负数的错误码），用 `sret` 指令回到用户态，程序从 ecall 的下一条接着执行。

Linux 有三百多个系统调用：打开、读、写、关闭文件，创建进程、运行新程序、退出，申请内存，收发网络数据，读时钟……在 Linux 上用 `strace` 命令运行一个程序，就能看到它发出的每一个系统调用。

一次系统调用要切换特权级、保存恢复寄存器、检查参数，比普通函数调用贵得多，所以读写文件要成块地进行，下面的例题会算一算差多少。

<svg viewBox="0 0 640 380" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c28k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker><marker id="c28r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d0453a"/></marker></defs>
<rect x="10" y="10" width="620" height="120" rx="8" fill="#e3f1e8" fill-opacity="0.5" stroke="none"/>
<text x="20" y="30" font-weight="bold" fill="#2f8f5b">用户态</text>
<rect x="10" y="146" width="620" height="166" rx="8" fill="#fbe9e6" fill-opacity="0.6" stroke="none"/>
<text x="20" y="166" font-weight="bold" fill="#d0453a">内核态</text>
<rect x="200" y="22" width="240" height="36" rx="6" fill="#ffffff" stroke="#1d2a25" stroke-width="1.8"/>
<text x="320" y="45" text-anchor="middle" font-size="13" fill="#1d2a25">应用程序：print("hi")</text>
<rect x="200" y="82" width="240" height="36" rx="6" fill="#ffffff" stroke="#1d2a25" stroke-width="1.8"/>
<text x="320" y="105" text-anchor="middle" font-size="13" fill="#1d2a25">C 库：write(1, "hi", 3)</text>
<line x1="320" y1="58" x2="320" y2="80" stroke="#1d2a25" stroke-width="2" marker-end="url(#c28k)"/>
<line x1="320" y1="118" x2="320" y2="156" stroke="#1d2a25" stroke-width="2" marker-end="url(#c28k)"/>
<line x1="10" y1="138" x2="630" y2="138" stroke="#1d2a25" stroke-width="2" stroke-dasharray="7,5"/>
<text x="312" y="133" text-anchor="end" font-size="13" fill="#1d2a25">ecall：进入内核态的固定入口</text>
<rect x="200" y="158" width="240" height="34" rx="6" fill="#ffffff" stroke="#1d2a25" stroke-width="1.8"/>
<text x="320" y="180" text-anchor="middle" font-size="13" fill="#1d2a25">系统调用入口：查号、检查参数</text>
<rect x="110" y="212" width="180" height="34" rx="6" fill="#ffffff" stroke="#1d2a25" stroke-width="1.8"/>
<text x="200" y="234" text-anchor="middle" font-size="13" fill="#1d2a25">文件系统</text>
<rect x="350" y="212" width="180" height="34" rx="6" fill="#ffffff" stroke="#1d2a25" stroke-width="1.8"/>
<text x="440" y="234" text-anchor="middle" font-size="13" fill="#1d2a25">网络协议</text>
<rect x="110" y="266" width="180" height="34" rx="6" fill="#ffffff" stroke="#1d2a25" stroke-width="1.8"/>
<text x="200" y="288" text-anchor="middle" font-size="13" fill="#1d2a25">磁盘驱动</text>
<rect x="350" y="266" width="180" height="34" rx="6" fill="#ffffff" stroke="#1d2a25" stroke-width="1.8"/>
<text x="440" y="288" text-anchor="middle" font-size="13" fill="#1d2a25">网卡驱动</text>
<line x1="280" y1="192" x2="220" y2="210" stroke="#1d2a25" stroke-width="2" marker-end="url(#c28k)"/>
<line x1="360" y1="192" x2="420" y2="210" stroke="#1d2a25" stroke-width="2" marker-end="url(#c28k)"/>
<line x1="200" y1="246" x2="200" y2="264" stroke="#1d2a25" stroke-width="2" marker-end="url(#c28k)"/>
<line x1="440" y1="246" x2="440" y2="264" stroke="#1d2a25" stroke-width="2" marker-end="url(#c28k)"/>
<rect x="110" y="330" width="180" height="36" rx="6" fill="#eeeeee" stroke="#1d2a25" stroke-width="1.8"/>
<text x="200" y="353" text-anchor="middle" font-size="13" fill="#1d2a25">硬盘</text>
<rect x="350" y="330" width="180" height="36" rx="6" fill="#eeeeee" stroke="#1d2a25" stroke-width="1.8"/>
<text x="440" y="353" text-anchor="middle" font-size="13" fill="#1d2a25">网卡</text>
<line x1="180" y1="300" x2="180" y2="328" stroke="#1d2a25" stroke-width="2" marker-end="url(#c28k)"/>
<line x1="420" y1="300" x2="420" y2="328" stroke="#1d2a25" stroke-width="2" marker-end="url(#c28k)"/>
<text x="176" y="318" text-anchor="end" font-size="13" fill="#1d2a25">读写寄存器、DMA</text>
<line x1="250" y1="328" x2="250" y2="302" stroke="#d0453a" stroke-width="2" marker-end="url(#c28r)"/>
<line x1="490" y1="328" x2="490" y2="302" stroke="#d0453a" stroke-width="2" marker-end="url(#c28r)"/>
<text x="540" y="320" font-size="13" fill="#d0453a">中断</text>
<text x="256" y="320" font-size="13" fill="#d0453a">中断</text>
<text x="470" y="104" font-size="13" fill="#1d2a25">sret：带着结果</text>
<text x="470" y="120" font-size="13" fill="#1d2a25">回到用户态</text>
<polyline points="440,175 460,175 460,74 442,74" fill="none" stroke="#2f8f5b" stroke-width="2" marker-end="url(#c28k)"/>
</svg>

## 中断：硬件来找操作系统

系统调用是程序找操作系统；反过来，硬件也要找操作系统：你按了一个键、网卡收到一个数据包、硬盘读完了一块。这时设备发出**中断**，处理器放下手头的事，跳进内核的中断处理程序，处理完再回去。

不用中断的话，操作系统只能隔一会儿就去问一遍“好了没有”，叫**轮询**，白白浪费时间。大块数据的搬运还常用 **DMA**：设备自己把数据直接搬进内存，全部搬完才发一次中断，处理器不必一个字节一个字节地经手。

## 驱动程序：会说各种硬件“方言”的翻译

同样是网卡，不同厂家、不同型号的控制方法各不相同。**驱动程序**是内核里专门负责某一种设备的代码：往上，它向内核提供统一的接口，比如“发送这个数据包”“读第 N 块”；往下，它懂得这个设备的具体操作方法。

驱动怎样操作硬件？最常见的是**内存映射输入输出**：设备的控制寄存器被安排在某些物理地址上，读写这些地址，其实是在读写设备。比如在常用的 RISC-V 模拟器 QEMU 里，串口的寄存器从物理地址 `0x10000000` 开始：往这个地址写一个字节，这个字符就从串口发了出去；读 `0x10000005` 处的状态寄存器，看其中一位，就知道串口能不能接收下一个字节。

程序调用 write 写文件，一路要经过：系统调用入口 → 文件系统算出要写哪些块 → 磁盘驱动把命令写进控制器的寄存器，设好 DMA → 硬盘写完发中断 → 驱动通知内核 → 内核唤醒等待的进程。

驱动运行在内核态，一个有错误的驱动能让整个系统崩溃。电脑蓝屏死机，很多就是驱动的问题；安装驱动要管理员权限，也是这个原因。

## 常见错误

- 以为调用任何库函数都是系统调用：`printf` 先把内容格式化好放进缓冲区，攒够了才调用一次 write。
- 以为程序能直接操作硬件：现代操作系统里，普通程序碰不到设备寄存器，只能请内核代劳。
- 以为驱动只是个“安装文件”：它是运行在内核里、权限最高的代码。

### 自测

1. 普通程序为什么不能自己修改页表？
2. 在 RISC-V 的 Linux 上发起系统调用，用哪条指令？调用号和参数放在哪里？
3. 你按下键盘时，操作系统是怎样知道的？

答案：1. 修改页表是特权操作，用户态执行会产生异常，否则进程之间的隔离就失效了。2. `ecall`；调用号放 a7，参数放 a0 到 a5。3. 键盘控制器发出中断，处理器跳到内核的中断处理程序，再由键盘驱动读出按的是哪个键。""",
        "并发": """## 两个人同时改一本账

小卖部的记账本上写着“今日卖出 5 瓶”。两位店员几乎同时各卖出一瓶：甲看了一眼本子，记住 5；乙也看了一眼，也记住 5；甲写上 6；乙也写上 6。明明卖了 7 瓶，本子上却是 6，有一瓶“丢了”。

前面说过，同一进程的线程共享内存。几个线程同时读写同一个数据，就会出现这种错误。它最麻烦的地方是**时有时无**：结果取决于线程恰好怎样交错执行，测试一百次都对，第一百零一次才出错。

## 为什么 count++ 会出错

```
int count = 0;                       // 两个线程共享
void *work(void *arg) {
    for (int i = 0; i < 1000000; i++) count++;
    return NULL;
}
```

开两个线程同时运行 work，按理 count 最后是 2000000，实际运行往往只有一百多万，而且每次都不一样。原因是 `count++` 在机器里是**三条**指令：

```
lw   t0, 0(a0)     # 从内存读出 count
addi t0, t0, 1     # 在寄存器里加 1
sw   t0, 0(a0)     # 写回内存
```

两个线程在不同的核心上同时执行，或者一个线程在中间被切换走，就可能都读到同一个旧值，各加 1 再写回，一次加法被另一次覆盖了，叫**丢失更新**。

<svg viewBox="0 0 640 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c29k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<text x="150" y="26" text-anchor="middle" font-weight="bold" fill="#3a7bd5">线程 1</text>
<text x="490" y="26" text-anchor="middle" font-weight="bold" fill="#d08a1d">线程 2</text>
<text x="320" y="26" text-anchor="middle" font-weight="bold" fill="#1d2a25">内存里的 count</text>
<rect x="60" y="44" width="180" height="28" rx="5" fill="#e3edf9" stroke="#1d2a25"/>
<text x="150" y="63" text-anchor="middle" font-size="13" fill="#1d2a25">lw：读到 5</text>
<text x="320" y="63" text-anchor="middle" font-size="14" fill="#1d2a25">5</text>
<rect x="400" y="80" width="180" height="28" rx="5" fill="#fbf0dd" stroke="#1d2a25"/>
<text x="490" y="99" text-anchor="middle" font-size="13" fill="#1d2a25">lw：读到 5</text>
<text x="320" y="99" text-anchor="middle" font-size="14" fill="#1d2a25">5</text>
<rect x="60" y="116" width="180" height="28" rx="5" fill="#e3edf9" stroke="#1d2a25"/>
<text x="150" y="135" text-anchor="middle" font-size="13" fill="#1d2a25">addi：得 6</text>
<text x="320" y="135" text-anchor="middle" font-size="14" fill="#1d2a25">5</text>
<rect x="400" y="152" width="180" height="28" rx="5" fill="#fbf0dd" stroke="#1d2a25"/>
<text x="490" y="171" text-anchor="middle" font-size="13" fill="#1d2a25">addi：得 6</text>
<text x="320" y="171" text-anchor="middle" font-size="14" fill="#1d2a25">5</text>
<rect x="60" y="188" width="180" height="28" rx="5" fill="#e3edf9" stroke="#1d2a25"/>
<text x="150" y="207" text-anchor="middle" font-size="13" fill="#1d2a25">sw：写回 6</text>
<text x="320" y="207" text-anchor="middle" font-size="14" font-weight="bold" fill="#1d2a25">6</text>
<rect x="400" y="224" width="180" height="28" rx="5" fill="#fbf0dd" stroke="#1d2a25"/>
<text x="490" y="243" text-anchor="middle" font-size="13" fill="#1d2a25">sw：写回 6</text>
<text x="320" y="243" text-anchor="middle" font-size="14" font-weight="bold" fill="#d0453a">6</text>
<line x1="44" y1="44" x2="44" y2="258" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#c29k)"/>
<text x="36" y="150" text-anchor="end" font-size="13" fill="#1d2a25">时间</text>
<line x1="270" y1="36" x2="270" y2="260" stroke="#c9cfcc"/>
<line x1="370" y1="36" x2="370" y2="260" stroke="#c9cfcc"/>
<text x="320" y="290" text-anchor="middle" font-size="13" fill="#d0453a">两次加 1，count 只从 5 变成 6：线程 2 的写回覆盖了线程 1 的结果</text>
</svg>

多个线程的结果取决于执行先后，叫**竞争条件**。访问共享数据的那一小段代码叫**临界区**，解决办法是保证同一时刻只有一个线程在临界区里。

## 锁

**锁**（互斥锁）就像厕所门上的插销：进去先插上，别人只能在门外等；出来再拔开。

```
lock(&m);      // 拿到锁才能往下走，否则在这里等
count++;
unlock(&m);    // 放开锁，让等着的线程进来
```

Python 里写成 `with lock:` 加一段缩进的代码，离开这段代码时会自动放锁，即使中间出了异常也不会忘。

加了锁，结果一定正确，但临界区里的代码同一时刻只能有一个线程执行，又变回“排队”了。所以临界区要尽量短，只把真正碰共享数据的几行包进去。

## 原子操作：锁是怎样做出来的

“看看锁开着没有，开着就锁上”本身也是先读后写，也会被打断。所以锁必须依靠硬件提供的**原子操作**：一条指令完成“读、改、写”，执行期间其他核心不能插手这个地址。RISC-V 的 `amoswap.w` 原子地把一个新值换进内存，同时取出旧值。用它做一把最简单的锁：

```
    li        t0, 1
retry:
    amoswap.w t1, t0, (a0)   # 原子地：t1 = 锁的旧值，锁 = 1
    bnez      t1, retry      # 旧值是 1：别人拿着锁，再试一次
    # 走到这里，说明我们把锁从 0 改成了 1，拿到了锁
```

放锁时把它写回 0 即可。这种拿不到就原地反复尝试的锁叫**自旋锁**；操作系统提供的锁在等得久时会让线程睡眠，把核心让给别人。

像计数这样简单的操作，可以直接用原子指令，不用锁：RISC-V 的 `amoadd.w` 能原子地给内存里的数加上一个值，C 语言里对应 `atomic_fetch_add`。

## 死锁

一个线程常常要同时拿到两把锁。设想线程 1 先锁住 A，再去拿 B；线程 2 先锁住 B，再去拿 A。如果它们各拿到了第一把，就会**互相等待对方放手，谁也等不到**，程序永远卡在那里，这叫**死锁**。

<svg viewBox="0 0 640 250" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c29g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#2f8f5b"/></marker><marker id="c29r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d0453a"/></marker></defs>
<circle cx="90" cy="125" r="46" fill="#e3edf9" stroke="#1d2a25" stroke-width="2"/>
<text x="90" y="130" text-anchor="middle" font-weight="bold" fill="#1d2a25">线程 1</text>
<circle cx="450" cy="125" r="46" fill="#fbf0dd" stroke="#1d2a25" stroke-width="2"/>
<text x="450" y="130" text-anchor="middle" font-weight="bold" fill="#1d2a25">线程 2</text>
<rect x="240" y="40" width="80" height="40" rx="6" fill="#eeeeee" stroke="#1d2a25" stroke-width="2"/>
<text x="280" y="66" text-anchor="middle" font-weight="bold" fill="#1d2a25">锁 A</text>
<rect x="240" y="190" width="80" height="40" rx="6" fill="#eeeeee" stroke="#1d2a25" stroke-width="2"/>
<text x="280" y="216" text-anchor="middle" font-weight="bold" fill="#1d2a25">锁 B</text>
<line x1="238" y1="64" x2="132" y2="104" stroke="#2f8f5b" stroke-width="2.5" marker-end="url(#c29g)"/>
<text x="160" y="66" font-size="13" fill="#2f8f5b">拿着</text>
<line x1="134" y1="150" x2="238" y2="204" stroke="#d0453a" stroke-width="2.5" stroke-dasharray="6,4" marker-end="url(#c29r)"/>
<text x="150" y="200" font-size="13" fill="#d0453a">等待</text>
<line x1="322" y1="208" x2="408" y2="148" stroke="#2f8f5b" stroke-width="2.5" marker-end="url(#c29g)"/>
<text x="380" y="200" font-size="13" fill="#2f8f5b">拿着</text>
<line x1="408" y1="102" x2="322" y2="58" stroke="#d0453a" stroke-width="2.5" stroke-dasharray="6,4" marker-end="url(#c29r)"/>
<text x="380" y="66" font-size="13" fill="#d0453a">等待</text>
<text x="630" y="110" text-anchor="end" font-size="13" fill="#1d2a25">等待关系</text>
<text x="630" y="130" text-anchor="end" font-size="13" fill="#1d2a25">绕成了一个圈：</text>
<text x="630" y="150" text-anchor="end" font-size="13" fill="#d0453a">谁也走不动</text>
<text x="280" y="244" text-anchor="middle" font-size="13" fill="#2f8f5b">办法：规定都先拿 A 再拿 B，圈就绕不起来</text>
</svg>

死锁要同时满足四个条件：锁一次只能被一个线程拿着；拿着一把再去等另一把；不能把别人手里的锁抢过来；等待关系绕成了一个圈。破坏任何一个就不会死锁，最实用的办法是破坏“绕成圈”：**所有线程都按同一个固定顺序拿锁**，比如一律先 A 后 B。等待关系就只能单向排队，不可能绕成圈。另一个办法是“拿不到就先放下手里的锁，过一会儿重来”。

## 常见错误

- 测试几次没出错，就以为没有竞争条件：它是随机出现的。
- 只在写的地方加锁，读的地方不加：可能读到改了一半的数据。
- 先判断再行动却不加锁：“如果余额够就扣款”，判断完、扣款前，别的线程可能已经扣过了。
- 一把大锁锁住所有东西：不会出错，但多核心也只能一个一个排队。

### 自测

1. `count++` 为什么不是原子的？
2. 三个线程都要用锁 A、B、C 中的某两把，怎样避免死锁？
3. count 原来是 5，两个线程不加锁各执行一次 `count++`，结果可能是多少？

答案：1. 它是读、加、写三条指令，中间可能被别的线程插进来。2. 规定一个全局顺序，比如 A、B、C，每个线程都按这个顺序拿锁。3. 可能是 7（正确），也可能是 6（丢失了一次更新）。""",
        "分层与封装": """## 寄一个快递

你给外地的朋友寄一封信：写好信纸，装进信封写上“某某收”；快递员把它装进包裹，贴上写着城市、街道、门牌的面单；包裹在一个个转运中心之间，被装上不同的卡车。卡车司机只看车上的装货单，不管包裹里是什么；快递员只看面单，不拆信封；只有你的朋友才读信的内容。

每个环节只管自己那一层，看自己那一层的“标签”，这就是网络通信的基本思路：**分层**。

## 为什么要分层

让两台电脑通信，要解决的问题一大堆：数据是什么意思；丢了怎么办；怎样跨越全世界成千上万个网络找到对方；电信号怎样在网线、光纤、无线电波里传。如果一个程序全包，没人写得出来。

分层之后，每一层只解决一类问题，**用下面一层提供的服务，向上面一层提供服务**。好处是可以单独替换某一层：你从网线换成 Wi-Fi，浏览器一行代码都不用改。

## 四层各管什么

常用的互联网模型分四层，从上到下：

1. **应用层**：数据本身是什么意思。浏览网页用 HTTP，查域名用 DNS，发邮件用 SMTP。
2. **传输层**：在两台电脑的**两个程序**之间传数据。用**端口号**区分一台电脑上的不同程序，比如网页服务常用 443 端口。TCP 保证可靠、按顺序送达；UDP 简单快速，不作保证。
3. **网络层**：把数据包从一台电脑送到**世界上任何一台**电脑。核心是 IP 协议：每台电脑有一个 IP 地址，路由器按地址一站站转发。它只是“尽力而为”，包可能丢失、重复、乱序。
4. **链路层**：在**同一个局域网**内，把数据送到相邻的下一台设备，比如以太网、Wi-Fi。每块网卡有一个 48 位的 **MAC 地址**。最下面还有把 0 和 1 变成电压、光脉冲、无线电波的物理层。

教科书里还有一种分得更细的七层模型，思路相同。

## 封装：一层层加头

发送时，数据从上往下走，**每经过一层，就在前面加上这一层的“头”**，就像一层层套信封：

- 应用层交出数据，比如一段 HTTP 请求；
- 传输层加上 TCP 头（源端口、目的端口、序号等），成为**报文段**；
- 网络层加上 IP 头（源 IP 地址、目的 IP 地址、还能经过几个路由器等），成为**数据包**；
- 链路层加上以太网头（源、目的 MAC 地址，里面装的是什么协议），末尾再加一个校验码，成为**帧**，变成信号发出去。

<svg viewBox="0 0 640 280" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<text x="14" y="52" font-size="13" font-weight="bold" fill="#1d2a25">应用层</text>
<rect x="290" y="30" width="230" height="34" fill="#ffffff" stroke="#1d2a25" stroke-width="1.5"/>
<text x="405" y="52" text-anchor="middle" font-size="13" fill="#1d2a25">HTTP 请求（数据）</text>
<text x="528" y="52" font-size="13" fill="#3a7bd5">数据</text>
<text x="14" y="104" font-size="13" font-weight="bold" fill="#1d2a25">传输层</text>
<rect x="226" y="82" width="64" height="34" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1.5"/>
<text x="258" y="104" text-anchor="middle" font-size="13" fill="#1d2a25">TCP 头</text>
<rect x="290" y="82" width="230" height="34" fill="#ffffff" stroke="#1d2a25" stroke-width="1.5"/>
<text x="405" y="104" text-anchor="middle" font-size="13" fill="#1d2a25">HTTP 请求（数据）</text>
<text x="528" y="104" font-size="13" fill="#3a7bd5">报文段</text>
<text x="14" y="156" font-size="13" font-weight="bold" fill="#1d2a25">网络层</text>
<rect x="170" y="134" width="56" height="34" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.5"/>
<text x="198" y="156" text-anchor="middle" font-size="13" fill="#1d2a25">IP 头</text>
<rect x="226" y="134" width="64" height="34" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1.5"/>
<text x="258" y="156" text-anchor="middle" font-size="13" fill="#1d2a25">TCP 头</text>
<rect x="290" y="134" width="230" height="34" fill="#ffffff" stroke="#1d2a25" stroke-width="1.5"/>
<text x="405" y="156" text-anchor="middle" font-size="13" fill="#1d2a25">HTTP 请求（数据）</text>
<text x="528" y="156" font-size="13" fill="#3a7bd5">数据包</text>
<text x="14" y="208" font-size="13" font-weight="bold" fill="#1d2a25">链路层</text>
<rect x="96" y="186" width="74" height="34" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1.5"/>
<text x="133" y="208" text-anchor="middle" font-size="13" fill="#1d2a25">以太网头</text>
<rect x="170" y="186" width="56" height="34" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.5"/>
<text x="198" y="208" text-anchor="middle" font-size="13" fill="#1d2a25">IP 头</text>
<rect x="226" y="186" width="64" height="34" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1.5"/>
<text x="258" y="208" text-anchor="middle" font-size="13" fill="#1d2a25">TCP 头</text>
<rect x="290" y="186" width="230" height="34" fill="#ffffff" stroke="#1d2a25" stroke-width="1.5"/>
<text x="405" y="208" text-anchor="middle" font-size="13" fill="#1d2a25">HTTP 请求（数据）</text>
<rect x="520" y="186" width="46" height="34" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1.5"/>
<text x="543" y="208" text-anchor="middle" font-size="13" fill="#1d2a25">校验</text>
<text x="574" y="208" font-size="13" fill="#3a7bd5">帧</text>
<text x="320" y="262" text-anchor="middle" font-size="13" fill="#1d2a25">发送时从上往下，每一层在前面加自己的头；接收时从下往上一层层拆掉</text>
</svg>

接收时反过来，叫**解封装**：每一层检查并拆掉自己的头，再根据头里的字段把剩下的部分交给上一层。以太网头说“里面是 IP”，就交给 IP；IP 头说“里面是 TCP”，就交给 TCP；TCP 头说目的端口是 443，就交给网页服务程序。

每层的头有多大？以太网头 14 字节加末尾校验 4 字节，IPv4 头至少 20 字节，TCP 头至少 20 字节，UDP 头只有 8 字节。以太网一帧最多装 1500 字节的数据（叫 **MTU**），减去 IP 头和 TCP 头，每个包最多装 `1500 - 20 - 20 = 1460` 字节的应用数据。一个大文件会被切成许多这样的包分别发送。

满载时，一帧 `1460 + 20 + 20 + 18 = 1518` 字节，有效数据约占 96%；但如果只发 1 个字节（比如远程登录时敲一个键），也要背上几十字节的头，效率就很低了。

## 中途的设备只看到某一层

数据在路上会经过交换机和路由器，它们只拆到自己需要的那一层：

- **交换机**只看链路层的 MAC 地址，决定从哪个口转发出去；
- **路由器**拆掉链路层的头，读 IP 头决定下一站，再换上一个新的链路层头（新的源、目的 MAC 地址）发出去。

<svg viewBox="0 0 640 260" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c30k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#3a7bd5"/></marker></defs>
<text x="70" y="22" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">你的电脑</text>
<rect x="20" y="32" width="100" height="36" rx="4" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.5"/>
<text x="70" y="55" text-anchor="middle" font-size="13" fill="#1d2a25">应用层</text>
<rect x="20" y="72" width="100" height="36" rx="4" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.5"/>
<text x="70" y="95" text-anchor="middle" font-size="13" fill="#1d2a25">传输层</text>
<rect x="20" y="112" width="100" height="36" rx="4" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.5"/>
<text x="70" y="135" text-anchor="middle" font-size="13" fill="#1d2a25">网络层</text>
<rect x="20" y="152" width="100" height="36" rx="4" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.5"/>
<text x="70" y="175" text-anchor="middle" font-size="13" fill="#1d2a25">链路层</text>
<text x="320" y="22" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">路由器</text>
<rect x="270" y="112" width="100" height="36" rx="4" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.5"/>
<text x="320" y="135" text-anchor="middle" font-size="13" fill="#1d2a25">网络层</text>
<rect x="270" y="152" width="100" height="36" rx="4" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.5"/>
<text x="320" y="175" text-anchor="middle" font-size="13" fill="#1d2a25">链路层</text>
<text x="570" y="22" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">服务器</text>
<rect x="520" y="32" width="100" height="36" rx="4" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.5"/>
<text x="570" y="55" text-anchor="middle" font-size="13" fill="#1d2a25">应用层</text>
<rect x="520" y="72" width="100" height="36" rx="4" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.5"/>
<text x="570" y="95" text-anchor="middle" font-size="13" fill="#1d2a25">传输层</text>
<rect x="520" y="112" width="100" height="36" rx="4" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.5"/>
<text x="570" y="135" text-anchor="middle" font-size="13" fill="#1d2a25">网络层</text>
<rect x="520" y="152" width="100" height="36" rx="4" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.5"/>
<text x="570" y="175" text-anchor="middle" font-size="13" fill="#1d2a25">链路层</text>
<polyline points="106,60 106,202 282,202 282,120" fill="none" stroke="#3a7bd5" stroke-width="2.5" marker-end="url(#c30k)"/>
<polyline points="358,120 358,202 534,202 534,62" fill="none" stroke="#3a7bd5" stroke-width="2.5" marker-end="url(#c30k)"/>
<text x="195" y="222" text-anchor="middle" font-size="13" fill="#1d2a25">以太网：MAC 甲 → MAC 乙</text>
<text x="445" y="222" text-anchor="middle" font-size="13" fill="#1d2a25">换成：MAC 丙 → MAC 丁</text>
<text x="320" y="250" text-anchor="middle" font-size="13" fill="#1d2a25">IP 地址一路不变；链路层的头每过一个路由器换一次</text>
</svg>

所以，IP 地址从头到尾不变，标明起点和终点；MAC 地址每一跳都会换，只标明“这一段路”的两头。

## 常见错误

- 把 IP 地址和 MAC 地址混为一谈：IP 是全网的“门牌号”，MAC 是网卡在本地网络里的身份，每经过一个路由器就换一次。
- 以为端口号标识的是一台电脑：它标识的是电脑上的某个程序。
- 以为 Wi-Fi 就是互联网：Wi-Fi 只是链路层的一种，它把你连到路由器，后面还有很长的路。

### 自测

1. 端口号属于哪一层？它的作用是什么？
2. 数据包经过一个路由器时，哪一层的头会被换掉？
3. 用 UDP（头 8 字节）通过以太网发送，一帧最多能装多少字节的应用数据？

答案：1. 传输层；区分同一台电脑上的不同程序。2. 链路层的头（包括 MAC 地址）被换成新的，IP 头里的地址不变。3. `1500 - 20 - 8 = 1472` 字节。""",
        "IP 与路由": """## 一封信怎样找到你家

信封上写着“某省某市某街道某号”。寄信时，本地邮局并不需要知道全国每户人家在哪，它只要知道“寄往某省的信交给哪辆车”；到了那个省，再看是哪个市……地址是**分层**的，每一站只做一个小决定，信就一步步接近目的地。

互联网上的数据包也是这样送达的：IP 地址是分层的，路沿途的每个路由器只决定“下一站交给谁”。

## IP 地址

**IPv4 地址**是 32 位的二进制数，为了好读，把 4 个字节分别写成十进制，用点隔开，例如 `192.168.1.20`，每一段是 0 到 255。

32 位只有约 43 亿个地址，早就不够全世界用了，两个办法：

- **私有地址加地址转换**：`10.x.x.x`、`172.16.x.x` 到 `172.31.x.x`、`192.168.x.x` 这几段留给内部网络，各家各户可以重复使用。家里的路由器只有一个公网地址，替家里所有设备收发数据，并记住哪个回复该交给谁，叫 NAT；
- **IPv6**：地址长 128 位，用十六进制分组书写，如 `2001:db8::1`，数量多到可以给地球上每一粒沙子分配许多个。

## 子网：地址分两段

一个 IP 地址分成两部分：前面是**网络号**，指出在哪个网络；后面是**主机号**，指出是网络里的哪台机器。写法 `172.16.5.130/25` 里的 25 表示前 25 位是网络号，剩下 7 位是主机号。也可以用**子网掩码**表示：前 25 位全是 1、后 7 位全是 0，写作 `255.255.255.128`。

<svg viewBox="0 0 640 230" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<text x="142" y="56" text-anchor="end" font-size="13" fill="#1d2a25">地址 172.16.5.130</text>
<g fill="#e3edf9" stroke="#9aa5a0" stroke-width="0.8"><rect x="150" y="40" width="14" height="24"/><rect x="164" y="40" width="14" height="24"/><rect x="178" y="40" width="14" height="24"/><rect x="192" y="40" width="14" height="24"/><rect x="206" y="40" width="14" height="24"/><rect x="220" y="40" width="14" height="24"/><rect x="234" y="40" width="14" height="24"/><rect x="248" y="40" width="14" height="24"/><rect x="268" y="40" width="14" height="24"/><rect x="282" y="40" width="14" height="24"/><rect x="296" y="40" width="14" height="24"/><rect x="310" y="40" width="14" height="24"/><rect x="324" y="40" width="14" height="24"/><rect x="338" y="40" width="14" height="24"/><rect x="352" y="40" width="14" height="24"/><rect x="366" y="40" width="14" height="24"/><rect x="386" y="40" width="14" height="24"/><rect x="400" y="40" width="14" height="24"/><rect x="414" y="40" width="14" height="24"/><rect x="428" y="40" width="14" height="24"/><rect x="442" y="40" width="14" height="24"/><rect x="456" y="40" width="14" height="24"/><rect x="470" y="40" width="14" height="24"/><rect x="484" y="40" width="14" height="24"/><rect x="504" y="40" width="14" height="24"/></g>
<g fill="#fbf0dd" stroke="#9aa5a0" stroke-width="0.8"><rect x="518" y="40" width="14" height="24"/><rect x="532" y="40" width="14" height="24"/><rect x="546" y="40" width="14" height="24"/><rect x="560" y="40" width="14" height="24"/><rect x="574" y="40" width="14" height="24"/><rect x="588" y="40" width="14" height="24"/><rect x="602" y="40" width="14" height="24"/></g>
<g text-anchor="middle" font-size="13" fill="#1d2a25"><text x="157" y="57">1</text><text x="171" y="57">0</text><text x="185" y="57">1</text><text x="199" y="57">0</text><text x="213" y="57">1</text><text x="227" y="57">1</text><text x="241" y="57">0</text><text x="255" y="57">0</text><text x="275" y="57">0</text><text x="289" y="57">0</text><text x="303" y="57">0</text><text x="317" y="57">1</text><text x="331" y="57">0</text><text x="345" y="57">0</text><text x="359" y="57">0</text><text x="373" y="57">0</text><text x="393" y="57">0</text><text x="407" y="57">0</text><text x="421" y="57">0</text><text x="435" y="57">0</text><text x="449" y="57">0</text><text x="463" y="57">1</text><text x="477" y="57">0</text><text x="491" y="57">1</text><text x="511" y="57">1</text><text x="525" y="57">0</text><text x="539" y="57">0</text><text x="553" y="57">0</text><text x="567" y="57">0</text><text x="581" y="57">0</text><text x="595" y="57">1</text><text x="609" y="57">0</text></g>
<text x="142" y="96" text-anchor="end" font-size="13" fill="#1d2a25">掩码 255.255.255.128</text>
<g fill="#e3edf9" stroke="#9aa5a0" stroke-width="0.8"><rect x="150" y="80" width="14" height="24"/><rect x="164" y="80" width="14" height="24"/><rect x="178" y="80" width="14" height="24"/><rect x="192" y="80" width="14" height="24"/><rect x="206" y="80" width="14" height="24"/><rect x="220" y="80" width="14" height="24"/><rect x="234" y="80" width="14" height="24"/><rect x="248" y="80" width="14" height="24"/><rect x="268" y="80" width="14" height="24"/><rect x="282" y="80" width="14" height="24"/><rect x="296" y="80" width="14" height="24"/><rect x="310" y="80" width="14" height="24"/><rect x="324" y="80" width="14" height="24"/><rect x="338" y="80" width="14" height="24"/><rect x="352" y="80" width="14" height="24"/><rect x="366" y="80" width="14" height="24"/><rect x="386" y="80" width="14" height="24"/><rect x="400" y="80" width="14" height="24"/><rect x="414" y="80" width="14" height="24"/><rect x="428" y="80" width="14" height="24"/><rect x="442" y="80" width="14" height="24"/><rect x="456" y="80" width="14" height="24"/><rect x="470" y="80" width="14" height="24"/><rect x="484" y="80" width="14" height="24"/><rect x="504" y="80" width="14" height="24"/></g>
<g fill="#fbf0dd" stroke="#9aa5a0" stroke-width="0.8"><rect x="518" y="80" width="14" height="24"/><rect x="532" y="80" width="14" height="24"/><rect x="546" y="80" width="14" height="24"/><rect x="560" y="80" width="14" height="24"/><rect x="574" y="80" width="14" height="24"/><rect x="588" y="80" width="14" height="24"/><rect x="602" y="80" width="14" height="24"/></g>
<g text-anchor="middle" font-size="13" fill="#1d2a25"><text x="157" y="97">1</text><text x="171" y="97">1</text><text x="185" y="97">1</text><text x="199" y="97">1</text><text x="213" y="97">1</text><text x="227" y="97">1</text><text x="241" y="97">1</text><text x="255" y="97">1</text><text x="275" y="97">1</text><text x="289" y="97">1</text><text x="303" y="97">1</text><text x="317" y="97">1</text><text x="331" y="97">1</text><text x="345" y="97">1</text><text x="359" y="97">1</text><text x="373" y="97">1</text><text x="393" y="97">1</text><text x="407" y="97">1</text><text x="421" y="97">1</text><text x="435" y="97">1</text><text x="449" y="97">1</text><text x="463" y="97">1</text><text x="477" y="97">1</text><text x="491" y="97">1</text><text x="511" y="97">1</text><text x="525" y="97">0</text><text x="539" y="97">0</text><text x="553" y="97">0</text><text x="567" y="97">0</text><text x="581" y="97">0</text><text x="595" y="97">0</text><text x="609" y="97">0</text></g>
<line x1="517" y1="30" x2="517" y2="114" stroke="#d0453a" stroke-width="2.5"/>
<text x="334" y="134" text-anchor="middle" font-size="13" font-weight="bold" fill="#3a7bd5">前 25 位：网络号</text>
<text x="568" y="134" text-anchor="middle" font-size="13" font-weight="bold" fill="#d08a1d">后 7 位：主机号</text>
<text x="30" y="170" font-size="13" fill="#1d2a25">网络地址（主机号全 0）：172.16.5.128</text>
<text x="30" y="192" font-size="13" fill="#1d2a25">广播地址（主机号全 1）：172.16.5.255</text>
<text x="30" y="214" font-size="13" fill="#2f8f5b">可用主机：.129 到 .254，共 2^7 - 2 = 126 个</text>
</svg>

对 `172.16.5.130/25`：

- 网络地址：主机号全为 0，得 `172.16.5.128`；
- 广播地址：主机号全为 1，得 `172.16.5.255`，发给它等于发给网内所有机器；
- 可用的主机地址：`.129` 到 `.254`，共 `2^7 - 2 = 126` 个（去掉上面那两个）。

**发一个包之前，电脑先判断对方和自己是否在同一个子网**：把两个地址分别和掩码做逐位“与”，比较网络号。

- 发往 `172.16.5.200`：网络号也是 `172.16.5.128`，在同一子网，直接用链路层送过去。要先知道对方的 MAC 地址，就在网内广播一句“谁是 172.16.5.200？”，对方回答，这叫 ARP；
- 发往 `172.16.5.20`：网络号是 `172.16.5.0`，不同，于是交给**默认网关**，也就是本网络的路由器。

## 路由器怎样一跳一跳地转发

路由器连着好几个网络，里面有一张**路由表**，每一行说“去往某个网络的包，交给哪个下一跳”。例如：

| 目的网络 | 下一跳 |
|---|---|
| 10.0.0.0/8 | 路由器 B |
| 10.20.0.0/16 | 路由器 C |
| 0.0.0.0/0 | 运营商（默认路由） |

每收到一个包，路由器读出目的 IP 地址，在表里找能匹配的行；如果有好几行都匹配，选**前缀最长**的那一行，因为它最具体：

- 发往 `10.20.3.4`：/8 和 /16 两行都匹配，选 /16，交给 C；
- 发往 `10.5.6.7`：只匹配 /8，交给 B；
- 发往 `8.8.8.8`：只有 /0 匹配（它匹配一切），交给运营商。

<svg viewBox="0 0 640 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c31k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#2f8f5b"/></marker></defs>
<line x1="90" y1="70" x2="230" y2="70" stroke="#9aa5a0" stroke-width="2.5"/>
<line x1="230" y1="70" x2="380" y2="70" stroke="#9aa5a0" stroke-width="2.5"/>
<line x1="230" y1="70" x2="230" y2="200" stroke="#9aa5a0" stroke-width="2.5"/>
<line x1="380" y1="70" x2="530" y2="70" stroke="#9aa5a0" stroke-width="2.5"/>
<line x1="380" y1="70" x2="380" y2="200" stroke="#9aa5a0" stroke-width="2.5"/>
<line x1="230" y1="200" x2="380" y2="200" stroke="#9aa5a0" stroke-width="2.5"/>
<line x1="530" y1="70" x2="530" y2="200" stroke="#9aa5a0" stroke-width="2.5"/>
<line x1="138" y1="70" x2="180" y2="70" stroke="#2f8f5b" stroke-width="4" marker-end="url(#c31k)"/>
<line x1="278" y1="70" x2="330" y2="70" stroke="#2f8f5b" stroke-width="4" marker-end="url(#c31k)"/>
<line x1="380" y1="88" x2="380" y2="180" stroke="#2f8f5b" stroke-width="4" marker-end="url(#c31k)"/>
<rect x="42.0" y="52" width="96" height="36" rx="18" fill="#ffffff" stroke="#1d2a25" stroke-width="1.8"/>
<text x="90" y="75" text-anchor="middle" font-size="13" fill="#1d2a25">你的电脑</text>
<rect x="182.0" y="52" width="96" height="36" rx="18" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.8"/>
<text x="230" y="75" text-anchor="middle" font-size="13" fill="#1d2a25">路由器 A</text>
<rect x="332.0" y="52" width="96" height="36" rx="18" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.8"/>
<text x="380" y="75" text-anchor="middle" font-size="13" fill="#1d2a25">路由器 B</text>
<rect x="482.0" y="52" width="96" height="36" rx="18" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.8"/>
<text x="530" y="75" text-anchor="middle" font-size="13" fill="#1d2a25">路由器 D</text>
<rect x="182.0" y="182" width="96" height="36" rx="18" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.8"/>
<text x="230" y="205" text-anchor="middle" font-size="13" fill="#1d2a25">路由器 E</text>
<rect x="332.0" y="182" width="96" height="36" rx="18" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.8"/>
<text x="380" y="205" text-anchor="middle" font-size="13" fill="#1d2a25">路由器 C</text>
<rect x="465.0" y="182" width="130" height="36" rx="18" fill="#eeeeee" stroke="#1d2a25" stroke-width="1.8"/>
<text x="530" y="205" text-anchor="middle" font-size="13" fill="#1d2a25">互联网其他部分</text>
<rect x="300" y="236" width="160" height="34" rx="6" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1.5"/>
<text x="380" y="258" text-anchor="middle" font-size="13" fill="#1d2a25">10.20.0.0/16 网络</text>
<line x1="380" y1="218" x2="380" y2="236" stroke="#9aa5a0" stroke-width="2.5"/>
<text x="160" y="40" text-anchor="middle" font-size="13" fill="#2f8f5b">① 交给网关</text>
<text x="305" y="40" text-anchor="middle" font-size="13" fill="#2f8f5b">② A 查表：去 B</text>
<text x="392" y="130" font-size="13" fill="#2f8f5b">③ B 查表：</text>
<text x="392" y="148" font-size="13" fill="#2f8f5b">10.20.0.0/16 → C</text>
<text x="20" y="290" font-size="13" fill="#1d2a25">发往 10.20.3.4 的包：每个路由器只决定下一跳，绿色箭头就是它走过的路</text>
</svg>

转发时，路由器还把 IP 头里的“生存时间”（TTL）减 1，减到 0 就丢掉这个包，并告诉发送方。这样即使路由表配错形成了环，包也不会永远绕圈。Windows 的 `tracert`、Linux 的 `traceroute` 命令正是利用这一点，列出到达目的地沿途经过的每一个路由器，通常是十几跳。

路由表是怎么来的？小网络里可以手工配置；大网络里，路由器之间用**路由协议**互相告知“我能到达哪些网络、有多远”，自动算出表来。整个互联网由几万个独立管理的网络组成，它们之间用 BGP 协议交换路由信息。没有哪台路由器知道完整的路径，**每一站只管下一跳**，包就这样一跳一跳地到达了目的地。

## 常见错误

- 以为一台设备的 IP 地址固定不变：大多数设备每次联网时由路由器临时分配（DHCP），换个网络地址就变了。
- 以为路由器知道整条路径：它只知道下一跳。
- 数主机个数时忘了去掉网络地址和广播地址。

### 自测

1. `10.0.8.0/22` 这个子网有多少个可用的主机地址？
2. 地址为 `172.16.5.130/25` 的电脑要发包给 `172.16.5.100`，是直接发，还是交给网关？
3. 按上面的路由表，发往 `10.20.200.1` 的包交给谁？

答案：1. 主机号 10 位，`2^10 - 2 = 1022` 个。2. `172.16.5.100` 的网络号是 `172.16.5.0`，和自己的 `172.16.5.128` 不同，要交给网关。3. 它同时匹配 /8 和 /16，选更长的 /16，交给路由器 C。""",
        "TCP 与 UDP": """## 用明信片寄一部小说

你要把一部小说寄给朋友，但只能用明信片，一张写一千字。邮局并不可靠：有的明信片会丢，有的晚到，后寄的可能先到。怎样保证朋友读到的是完整、顺序正确的小说？

- 给每张明信片**编号**；
- 朋友每收到一些，就回一张“第某某字之前的我都收到了”；
- 你寄出后等一阵子，没等到回音的，就**再寄一遍**。

上一课的 IP 正是这样一个不可靠的邮局：包可能丢失、重复、乱序、出错。传输层的 TCP 就用上面这几招，在它上面做出了可靠的传输。

## UDP：只加一个薄薄的头

先看简单的那个。**UDP** 只在数据前面加 8 字节的头：源端口、目的端口、长度、校验和。它不建立连接，不编号，不确认，不重传，丢了就丢了。

这不是缺点而是取舍：查域名（DNS）只是一问一答，丢了重问一次就好；视频通话、网络游戏里，晚到的数据已经没用了，与其等重传，不如直接用下一帧。新一代的网页协议 HTTP/3 也建在 UDP 上，由程序自己实现需要的可靠性。

## TCP：连接、序号和确认

**建立连接。**TCP 通信前先“握手”三次：客户端发 SYN（我想连接，我的起始序号是多少），服务器回 SYN 和 ACK（同意，我的起始序号是多少），客户端再回 ACK。这要花一个来回的时间，然后才开始发数据。

**序号。**TCP 给发送的**每一个字节**编号。每个报文段带着它第一个字节的序号。

**确认。**接收方回复的**确认号**，是它“下一个期望收到的字节”的序号，意思是“这之前的全收到了”。例如收到序号 1、长 1000 字节的报文段，就回确认号 1001。

接收方用序号把乱序到达的数据重新排好，丢掉重复的，用校验和发现出错的报文段并丢弃（就当它丢了）。

## 重传

**超时重传。**发送方每发出一段就计时，超过一定时间还没被确认，就重发。这个时间根据实测的往返时间算出来，略长于平时的往返时间。

**快速重传。**看下图：第二段丢了，第三段到了，接收方只能继续回“我要 1001”。发送方连续收到三个重复的确认，就知道 1001 那段多半丢了，不等超时立刻重发。

<svg viewBox="0 0 640 392" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c32b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#3a7bd5"/></marker><marker id="c32o" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d08a1d"/></marker><marker id="c32r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d0453a"/></marker></defs>
<text x="140" y="24" text-anchor="middle" font-weight="bold" fill="#1d2a25">发送方</text>
<text x="500" y="24" text-anchor="middle" font-weight="bold" fill="#1d2a25">接收方</text>
<line x1="140" y1="34" x2="140" y2="356" stroke="#1d2a25" stroke-width="2"/>
<line x1="500" y1="34" x2="500" y2="356" stroke="#1d2a25" stroke-width="2"/>
<line x1="140" y1="50" x2="498" y2="90" stroke="#3a7bd5" stroke-width="2" marker-end="url(#c32b)"/>
<text x="132" y="55" text-anchor="end" font-size="13" fill="#3a7bd5">序号 1</text>
<line x1="140" y1="70" x2="338" y2="92" stroke="#3a7bd5" stroke-width="2"/>
<text x="342" y="97" font-size="13" font-weight="bold" fill="#d0453a">✕ 丢失</text>
<text x="132" y="75" text-anchor="end" font-size="13" fill="#3a7bd5">序号 1001</text>
<line x1="140" y1="90" x2="498" y2="130" stroke="#3a7bd5" stroke-width="2" marker-end="url(#c32b)"/>
<text x="132" y="95" text-anchor="end" font-size="13" fill="#3a7bd5">序号 2001</text>
<line x1="140" y1="110" x2="498" y2="150" stroke="#3a7bd5" stroke-width="2" marker-end="url(#c32b)"/>
<text x="132" y="115" text-anchor="end" font-size="13" fill="#3a7bd5">序号 3001</text>
<line x1="140" y1="130" x2="498" y2="170" stroke="#3a7bd5" stroke-width="2" marker-end="url(#c32b)"/>
<text x="132" y="135" text-anchor="end" font-size="13" fill="#3a7bd5">序号 4001</text>
<line x1="500" y1="90" x2="142" y2="130" stroke="#d08a1d" stroke-width="1.8" stroke-dasharray="6,3" marker-end="url(#c32o)"/>
<text x="508" y="95" font-size="13" fill="#d08a1d">确认 1001</text>
<line x1="500" y1="130" x2="142" y2="170" stroke="#d08a1d" stroke-width="1.8" stroke-dasharray="6,3" marker-end="url(#c32o)"/>
<text x="508" y="135" font-size="13" fill="#d08a1d">确认 1001（重复）</text>
<line x1="500" y1="150" x2="142" y2="190" stroke="#d08a1d" stroke-width="1.8" stroke-dasharray="6,3" marker-end="url(#c32o)"/>
<text x="508" y="155" font-size="13" fill="#d08a1d">确认 1001（重复）</text>
<line x1="500" y1="170" x2="142" y2="210" stroke="#d08a1d" stroke-width="1.8" stroke-dasharray="6,3" marker-end="url(#c32o)"/>
<text x="508" y="175" font-size="13" fill="#d08a1d">确认 1001（重复）</text>
<text x="132" y="230" text-anchor="end" font-size="13" fill="#d0453a">三个重复确认</text>
<text x="132" y="248" text-anchor="end" font-size="13" fill="#d0453a">→ 立刻重发</text>
<line x1="140" y1="270" x2="498" y2="310" stroke="#3a7bd5" stroke-width="2" marker-end="url(#c32b)"/>
<text x="132" y="275" text-anchor="end" font-size="13" fill="#3a7bd5">重发 1001</text>
<line x1="500" y1="310" x2="142" y2="350" stroke="#2f8f5b" stroke-width="2" stroke-dasharray="6,3" marker-end="url(#c32o)"/>
<text x="508" y="315" font-size="13" font-weight="bold" fill="#2f8f5b">确认 5001</text>
<text x="508" y="333" font-size="13" fill="#2f8f5b">（2001 到 4001 早已</text>
<text x="508" y="351" font-size="13" fill="#2f8f5b">收好，一次全确认）</text>
<text x="320" y="384" text-anchor="middle" font-size="13" fill="#1d2a25">每段 1000 字节；确认号 = 下一个期望收到的字节</text>
</svg>

**滑动窗口。**如果每发一段都要等确认，大部分时间都在等。TCP 允许同时有一批**已发出、未确认**的数据在路上，这批数据的最大量叫**窗口**。最大吞吐量约等于 `窗口 ÷ 往返时间`：窗口 64 KiB、往返 50 毫秒，每秒最多约 `65536 ÷ 0.05 ≈ 1.3` MB。接收方还会在确认里告诉对方“我还能收多少”，免得自己的缓冲区被撑爆，这叫**流量控制**。

## 拥塞控制

如果每个发送方都拼命发，路由器的队列就会塞满，开始大量丢包；丢了就重传，重传又加重拥堵，最后网络几乎什么都传不动。1986 年互联网就真的出现过这样的“拥塞崩溃”。

于是 TCP 还有一个**拥塞窗口**，根据网络的反应自我约束：

1. **慢启动**：开始时只发少量几段，每收到一轮确认，窗口就翻一倍，很快试探出网络的能力；
2. **拥塞避免**：窗口超过一个门限后，每个往返只加 1 段，小心地增长；
3. **发现丢包**：认为网络拥堵了，把窗口**减半**，再慢慢增长。

“慢慢加、猛地减”，让共用一条线路的许多连接自动地大致平分带宽。实际能发的量取接收方允许的量和拥塞窗口中**较小**的那个。Linux 默认的算法叫 CUBIC，谷歌提出的 BBR 则主要根据测得的带宽和延迟来调节。

<svg viewBox="0 0 640 280" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<line x1="70" y1="240" x2="620" y2="240" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="70" y1="240" x2="70" y2="20" stroke="#1d2a25" stroke-width="1.5"/>
<text x="78" y="24" font-size="13" fill="#1d2a25">拥塞窗口（段）</text>
<text x="610" y="262" text-anchor="end" font-size="13" fill="#1d2a25">时间（往返次数）</text>
<line x1="64" y1="240.0" x2="70" y2="240.0" stroke="#1d2a25"/>
<text x="58" y="245" text-anchor="end" font-size="13" fill="#1d2a25">0</text>
<line x1="64" y1="185.0" x2="70" y2="185.0" stroke="#1d2a25"/>
<text x="58" y="190" text-anchor="end" font-size="13" fill="#1d2a25">10</text>
<line x1="64" y1="130.0" x2="70" y2="130.0" stroke="#1d2a25"/>
<text x="58" y="135" text-anchor="end" font-size="13" fill="#1d2a25">20</text>
<line x1="64" y1="75.0" x2="70" y2="75.0" stroke="#1d2a25"/>
<text x="58" y="80" text-anchor="end" font-size="13" fill="#1d2a25">30</text>
<line x1="64" y1="20.0" x2="70" y2="20.0" stroke="#1d2a25"/>
<text x="58" y="25" text-anchor="end" font-size="13" fill="#1d2a25">40</text>
<polyline points="70.0,234.5 89.5,229.0 109.0,218.0 128.5,196.0 148.0,152.0 167.5,64.0 187.0,58.5 206.5,53.0 226.0,47.5 245.5,42.0 265.0,36.5 284.5,31.0 304.0,25.5 323.5,132.8 343.0,127.2 362.5,121.8 382.0,116.2 401.5,110.8 421.0,105.2 440.5,99.8 460.0,94.2 479.5,88.8 499.0,164.4 518.5,158.9 538.0,153.4 557.5,147.9 577.0,142.4 596.5,136.9" fill="none" stroke="#3a7bd5" stroke-width="2.5"/>
<circle cx="304.0" cy="25.5" r="5" fill="#d0453a"/>
<circle cx="479.5" cy="88.8" r="5" fill="#d0453a"/>
<text x="304" y="13.5" text-anchor="middle" font-size="13" fill="#d0453a">丢包：减半</text>
<text x="479.5" y="76.75" text-anchor="middle" font-size="13" fill="#d0453a">丢包：减半</text>
<text x="181.5" y="113.5" font-size="13" fill="#3a7bd5">慢启动：</text>
<text x="181.5" y="131.5" font-size="13" fill="#3a7bd5">每轮翻倍</text>
<text x="332.5" y="185" font-size="13" fill="#3a7bd5">拥塞避免：每轮 +1</text>
</svg>

| | TCP | UDP |
|---|---|---|
| 连接 | 先握手 | 不需要 |
| 可靠、按序 | 是 | 否 |
| 拥塞控制 | 有 | 没有，由程序自己负责 |
| 头部 | 至少 20 字节 | 8 字节 |
| 常见用途 | 网页、文件、邮件 | 查域名、视频通话、游戏 |

## 常见错误

- 以为 TCP 保证数据一定送到：它保证的是“要么按顺序完整送到，要么报告连接出错”，网线断了它也没办法。
- 以为确认号是“最后收到的字节”：它是下一个期望收到的字节。
- 以为 TCP 会保留消息的分界：它传的是一串连续的字节，发两次 100 字节，对方可能一次收到 200 字节，程序要自己约定怎样分开消息。

### 自测

1. 之前的数据都已收到，现在收到序号 5001、长 1200 字节的报文段，确认号是多少？
2. 窗口 128 KiB，往返时间 100 毫秒，最大吞吐量约多少？
3. 视频通话为什么常用 UDP 而不是 TCP？

答案：1. 6201。2. `131072 ÷ 0.1 ≈ 1.3` MB 每秒，约 10.5 Mbps。3. 晚到的画面和声音已经没用，TCP 的等待和重传反而造成卡顿。""",
        "域名与网页": """## 按下回车之后

在浏览器地址栏输入 `https://www.example.com/news/index.html`，按下回车，不到一秒，网页就出现了。这一瞬间里，前面几课学过的东西几乎全都用上了。我们一步步走一遍。

<svg viewBox="0 0 640 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c33k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker><marker id="c33b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#3a7bd5"/></marker><marker id="c33o" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d08a1d"/></marker><marker id="c33g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#2f8f5b"/></marker></defs>
<rect x="20" y="14" width="140" height="32" rx="6" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.8"/>
<text x="90" y="35" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">浏览器</text>
<line x1="90" y1="46" x2="90" y2="262" stroke="#1d2a25" stroke-width="1.5" stroke-dasharray="3,3"/>
<rect x="250" y="14" width="140" height="32" rx="6" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.8"/>
<text x="320" y="35" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">DNS 解析服务器</text>
<line x1="320" y1="46" x2="320" y2="262" stroke="#1d2a25" stroke-width="1.5" stroke-dasharray="3,3"/>
<rect x="470" y="14" width="140" height="32" rx="6" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.8"/>
<text x="540" y="35" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">网站服务器</text>
<line x1="540" y1="46" x2="540" y2="262" stroke="#1d2a25" stroke-width="1.5" stroke-dasharray="3,3"/>
<line x1="90" y1="70" x2="318" y2="84" stroke="#3a7bd5" stroke-width="2" marker-end="url(#c33b)"/>
<text x="100" y="64" font-size="13" fill="#3a7bd5">① www.example.com 的 IP？</text>
<line x1="320" y1="100" x2="92" y2="114" stroke="#3a7bd5" stroke-width="2" marker-end="url(#c33b)"/>
<text x="100" y="94" font-size="13" fill="#3a7bd5">203.0.113.10</text>
<line x1="90" y1="140" x2="538" y2="154" stroke="#d08a1d" stroke-width="2" marker-end="url(#c33o)"/>
<text x="100" y="134" font-size="13" fill="#d08a1d">② TCP 握手、TLS 握手</text>
<line x1="540" y1="168" x2="92" y2="182" stroke="#d08a1d" stroke-width="2" marker-end="url(#c33o)"/>
<text x="100" y="162" font-size="13" fill="#d08a1d"></text>
<line x1="90" y1="210" x2="538" y2="224" stroke="#2f8f5b" stroke-width="2" marker-end="url(#c33g)"/>
<text x="100" y="204" font-size="13" fill="#2f8f5b">③ GET /news/index.html</text>
<line x1="540" y1="238" x2="92" y2="252" stroke="#2f8f5b" stroke-width="2" marker-end="url(#c33g)"/>
<text x="100" y="232" font-size="13" fill="#2f8f5b">200 OK + HTML</text>
<rect x="20" y="272" width="140" height="40" rx="6" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1.5"/>
<text x="90" y="290" text-anchor="middle" font-size="13" fill="#1d2a25">④ 解析、布局、</text>
<text x="90" y="306" text-anchor="middle" font-size="13" fill="#1d2a25">绘制，再取图片等</text>
<text x="400" y="296" text-anchor="middle" font-size="13" fill="#5a6660">每一条斜线都要跨越网络，花一段往返时间</text>
</svg>

## 第一步：读懂网址

浏览器先把网址拆开：

- `https`：用加密的 HTTP 协议，默认端口 443（不加密的 http 默认端口 80）；
- `www.example.com`：**域名**，也就是要找的服务器的名字；
- `/news/index.html`：要服务器上的哪个资源。

如果输入的不像网址，浏览器就把它当成搜索词交给搜索引擎。

## 第二步：域名解析

路由器只认 IP 地址，人却记不住一串数字，于是有了**域名系统**（DNS），把名字翻译成 IP 地址。

域名是分层的，从右往左读：最右边的“根”之下有 `com`、`cn`、`org` 等顶级域，`com` 下有 `example.com`，它下面又有 `www.example.com`。每一层由各自的服务器负责，就像一级级的电话总机。

查询过程：

1. 浏览器、操作系统先看自己的**缓存**，最近查过就直接用；
2. 没有，就去问**递归解析服务器**，一般是运营商提供的，或者 `8.8.8.8` 这类公共服务；
3. 它如果也没缓存，就替你一层层去问：先问**根服务器**，根说“com 的事去问某某服务器”；再问 com 的服务器，它说“example.com 去问某某”；最后问 example.com 自己的**权威服务器**，拿到 `www.example.com` 的 IP 地址；
4. 递归服务器把结果告诉你，同时缓存起来，在规定的有效期内，别人再问就直接回答。

<svg viewBox="0 0 640 290" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c33k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="20" y="120" width="110" height="36" rx="6" fill="#ffffff" stroke="#1d2a25" stroke-width="1.8"/>
<text x="75" y="143" text-anchor="middle" font-size="13" fill="#1d2a25">你的电脑</text>
<rect x="200" y="120" width="150" height="36" rx="6" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.8"/>
<text x="275" y="143" text-anchor="middle" font-size="13" fill="#1d2a25">递归解析服务器</text>
<rect x="450" y="20" width="170" height="36" rx="6" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1.8"/>
<text x="535" y="43" text-anchor="middle" font-size="13" fill="#1d2a25">根服务器</text>
<rect x="450" y="120" width="170" height="36" rx="6" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1.8"/>
<text x="535" y="143" text-anchor="middle" font-size="13" fill="#1d2a25">com 服务器</text>
<rect x="450" y="220" width="170" height="36" rx="6" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1.8"/>
<text x="535" y="243" text-anchor="middle" font-size="13" fill="#1d2a25">example.com 权威服务器</text>
<line x1="130" y1="132" x2="198" y2="132" stroke="#1d2a25" stroke-width="1.8" marker-end="url(#c33k)"/>
<line x1="198" y1="146" x2="132" y2="146" stroke="#1d2a25" stroke-width="1.8" marker-end="url(#c33k)"/>
<text x="164" y="110" text-anchor="middle" font-size="13" fill="#1d2a25">①</text>
<text x="164" y="174" text-anchor="middle" font-size="13" fill="#1d2a25">⑧ IP 地址</text>
<line x1="330" y1="120" x2="448" y2="44" stroke="#1d2a25" stroke-width="1.8" marker-end="url(#c33k)"/>
<line x1="448" y1="54" x2="340" y2="120" stroke="#1d2a25" stroke-width="1.8" marker-end="url(#c33k)"/>
<text x="372" y="60" font-size="13" fill="#1d2a25">② 问</text>
<text x="410" y="96" font-size="13" fill="#1d2a25">③ 去问 com</text>
<line x1="350" y1="132" x2="448" y2="132" stroke="#1d2a25" stroke-width="1.8" marker-end="url(#c33k)"/>
<line x1="448" y1="146" x2="350" y2="146" stroke="#1d2a25" stroke-width="1.8" marker-end="url(#c33k)"/>
<text x="399" y="126" text-anchor="middle" font-size="13" fill="#1d2a25">④</text>
<text x="535" y="202" text-anchor="middle" font-size="13" fill="#1d2a25">⑤ 去问 example.com</text>
<line x1="330" y1="156" x2="448" y2="228" stroke="#1d2a25" stroke-width="1.8" marker-end="url(#c33k)"/>
<line x1="448" y1="248" x2="320" y2="160" stroke="#1d2a25" stroke-width="1.8" marker-end="url(#c33k)"/>
<text x="338" y="214" font-size="13" fill="#1d2a25">⑥</text>
<text x="380" y="270" text-anchor="middle" font-size="13" fill="#1d2a25">⑦ 是 203.0.113.10</text>
<text x="20" y="220" font-size="13" fill="#2f8f5b">解析服务器会把答案</text>
<text x="20" y="238" font-size="13" fill="#2f8f5b">缓存起来，下次直接答</text>
</svg>

DNS 查询通常用 UDP，发往 53 端口，一问一答。由于层层缓存，绝大多数查询几毫秒就有结果，根本不用惊动根服务器。

## 第三步：建立连接

拿到 IP 地址后，浏览器和服务器的 443 端口进行上一课的 **TCP 三次握手**，花一个往返；因为是 https，接着还要做一次 **TLS 握手**，双方商定加密方法和密钥，并验证对方确实是 `www.example.com`（下一课细讲），现在的 TLS 1.3 再花一个往返。如果最近刚连过这个网站，连接还开着，就直接复用，省掉这两步。

## 第四步：发送请求，收到响应

连接建好后，浏览器发出一个 **HTTP 请求**。它其实是几行文字：

```
GET /news/index.html HTTP/1.1
Host: www.example.com
Accept-Language: zh-CN
Cookie: session=...
```

第一行说“我要拿（GET）这个路径的资源”，后面几行是附加信息：要哪个网站（一台服务器可能放着很多网站）、想要什么语言、上次登录留下的凭证（Cookie）等。

服务器处理后回一个**响应**：

```
HTTP/1.1 200 OK
Content-Type: text/html; charset=utf-8
Content-Length: 5120

（空一行之后，是网页的 HTML 内容）
```

第一行的三位数叫**状态码**：200 表示成功；301、302 表示“搬家了，去另一个地址”；404 表示服务器上没有这个资源；500 表示服务器内部出错。`charset=utf-8` 告诉浏览器用第四课的 UTF-8 来解读文字。

## 第五步：渲染

浏览器拿到的只是一段 HTML 文本，要变成你看到的画面，还要几步：

1. **解析 HTML**，建成一棵树，每个标题、段落、图片都是树上的一个节点；
2. 一边解析，一边发现还需要**更多资源**：样式表（CSS）、脚本（JavaScript）、图片、字体，于是再发出许多请求。打开一个普通网页，常常要几十到上百次请求；
3. 把 CSS 规则对应到每个节点，算出每个元素的颜色、字号、大小和**位置**，这一步叫**布局**；
4. 把这些方框和文字画成像素，交给显卡合成到屏幕上；
5. JavaScript 可以随时修改这棵树，比如点击按钮弹出菜单，浏览器就重新布局、重新绘制受影响的部分。

浏览器不会等全部下载完才显示，而是边下载边渲染，所以你常看到文字先出来，图片后出来。

网页快不快，主要取决于来回的次数和距离：DNS 一次、TCP 一次、TLS 一次、请求一次，每次都要跨越网络。所以大网站会把内容复制到离用户近的服务器上（**内容分发网络**），并尽量复用连接、缓存资源。

## 常见错误

- 以为网页就是一个文件：它是 HTML 加上几十个样式、脚本、图片文件拼起来的。
- 分不清两种失败：“找不到服务器”是域名解析或连接失败，根本没联系上；404 是联系上了服务器，但它说没有这个页面。
- 以为域名就是服务器本身：域名只是一个名字，改一下 DNS 记录，同一个域名就可以指向另一台服务器。

### 自测

1. 为什么大多数 DNS 查询不需要去问根服务器？
2. 状态码 404 和“无法访问此网站”有什么区别？
3. HTML 里引用了 10 张图片，浏览器怎么处理？

答案：1. 解析服务器和你自己的电脑都会缓存查询结果，在有效期内直接使用。2. 404 说明已经连上服务器，只是资源不存在；后者是域名解析或建立连接就失败了。3. 解析到它们时再分别发出请求下载，下载到一张就画出一张。""",
        "加密与安全": """## 在别人眼皮底下说悄悄话

你在咖啡馆连着公共 Wi-Fi 登录银行。你发出的每个数据包，都要经过咖啡馆的路由器、运营商的设备和一路上十几个路由器，**任何一处都可能有人在偷看，甚至篡改，或者假装成银行**。加密要解决的就是三件事：别人看不懂（保密）、改了能发现（完整）、确认对方是真的（身份）。

## 对称加密：一把钥匙

最古老的办法：双方事先约好一把**密钥**，用它加密，也用它解密。比如把每个字母往后挪 3 位，`HELLO` 变成 `KHOOR`。这种挪字母的密码只有 25 种挪法，一个个试很快就破了。

今天用的对称加密算法叫 **AES**，密钥长 128 位或 256 位。128 位的密钥有 `2^128 ≈ 3.4 × 10^38` 种可能，就算动用全世界的计算机一个个试，宇宙寿命也试不完。AES 很快，处理器有专门的指令，每秒能加密好几 GB。

难题在于：**怎样把这把钥匙安全地交给对方？**你和银行从没见过面，网上说的每句话都可能被偷听。

## 公钥加密：两把钥匙

**公钥加密**给每人一对钥匙：

- **公钥**：公开给所有人；
- **私钥**：只有自己知道。

用公钥加密的东西，只有对应的私钥能解开。就像把很多把**打开的挂锁**发给大家：谁都能用它锁上箱子，但只有你有钥匙能打开。常用的 RSA 算法，安全性建立在“把一个几百位长的大数分解成两个质数极其困难”上。

公钥算法比 AES 慢上千倍，所以只用来做两件小事：

**交换密钥。**例如**迪菲-赫尔曼交换**，双方在公开场合各说一句话，就能得到一个只有两人知道的共同密钥。用小数字演示：公开约定 p = 23、g = 5。

1. 甲心里选 6，公开说出 `5^6 除以 23 的余数 = 8`；
2. 乙心里选 15，公开说出 `5^15 除以 23 的余数 = 19`；
3. 甲算 `19^6 除以 23 的余数 = 2`，乙算 `8^15 除以 23 的余数 = 2`，两人得到了同一个数 2。

偷听者只知道 23、5、8、19，要算出 2，就得从 8 反推出 6。数字小时一试就出来，换成几百位的大数，就实际上做不到了。

<svg viewBox="0 0 640 290" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c34k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<text x="110" y="24" text-anchor="middle" font-size="15" font-weight="bold" fill="#1d2a25">甲</text>
<text x="530" y="24" text-anchor="middle" font-size="15" font-weight="bold" fill="#1d2a25">乙</text>
<text x="320" y="24" text-anchor="middle" font-weight="bold" fill="#d0453a">公开（谁都能听到）</text>
<rect x="230" y="34" width="180" height="210" rx="8" fill="#fbe9e6" fill-opacity="0.6" stroke="#d0453a" stroke-dasharray="5,4"/>
<text x="320" y="60" text-anchor="middle" font-size="13" fill="#1d2a25">p = 23，g = 5</text>
<rect x="35.0" y="44" width="150" height="32" rx="6" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.5"/>
<text x="110" y="65" text-anchor="middle" font-size="13" fill="#1d2a25">秘密：6</text>
<rect x="455.0" y="44" width="150" height="32" rx="6" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.5"/>
<text x="530" y="65" text-anchor="middle" font-size="13" fill="#1d2a25">秘密：15</text>
<rect x="25.0" y="100" width="170" height="32" rx="6" fill="#ffffff" stroke="#1d2a25" stroke-width="1.5"/>
<text x="110" y="121" text-anchor="middle" font-size="13" fill="#1d2a25">5^6 mod 23 = 8</text>
<rect x="445.0" y="100" width="170" height="32" rx="6" fill="#ffffff" stroke="#1d2a25" stroke-width="1.5"/>
<text x="530" y="121" text-anchor="middle" font-size="13" fill="#1d2a25">5^15 mod 23 = 19</text>
<line x1="196" y1="116" x2="282" y2="140" stroke="#1d2a25" stroke-width="1.8" marker-end="url(#c34k)"/>
<line x1="444" y1="116" x2="358" y2="140" stroke="#1d2a25" stroke-width="1.8" marker-end="url(#c34k)"/>
<text x="290" y="160" text-anchor="middle" font-size="16" font-weight="bold" fill="#1d2a25">8</text>
<text x="350" y="160" text-anchor="middle" font-size="16" font-weight="bold" fill="#1d2a25">19</text>
<line x1="290" y1="168" x2="194" y2="196" stroke="#1d2a25" stroke-width="1.8" marker-end="url(#c34k)"/>
<line x1="350" y1="168" x2="446" y2="196" stroke="#1d2a25" stroke-width="1.8" marker-end="url(#c34k)"/>
<rect x="25.0" y="198" width="170" height="32" rx="6" fill="#ffffff" stroke="#1d2a25" stroke-width="1.5"/>
<text x="110" y="219" text-anchor="middle" font-size="13" fill="#1d2a25">19^6 mod 23 = 2</text>
<rect x="445.0" y="198" width="170" height="32" rx="6" fill="#ffffff" stroke="#1d2a25" stroke-width="1.5"/>
<text x="530" y="219" text-anchor="middle" font-size="13" fill="#1d2a25">8^15 mod 23 = 2</text>
<text x="110" y="254" text-anchor="middle" font-weight="bold" fill="#2f8f5b">共同密钥 2</text>
<text x="530" y="254" text-anchor="middle" font-weight="bold" fill="#2f8f5b">共同密钥 2</text>
<text x="320" y="280" text-anchor="middle" font-size="13" fill="#1d2a25">mod 23 表示“除以 23 取余数”；偷听者只看到 23、5、8、19</text>
</svg>

**数字签名。**反过来用：用**私钥**对一段内容的“指纹”（用哈希函数算出的一个固定长度的数）签名，任何人都能用**公钥**验证。签名对得上，就证明这段内容确实来自私钥的主人，而且一个字都没被改过。

## HTTPS 怎样防止偷看和冒充

HTTPS 就是 HTTP 外面套一层 **TLS**。上一课说过，建立连接后先做一次 TLS 握手：

1. 浏览器发出“你好”，附上自己的密钥交换数据；
2. 服务器回复它的密钥交换数据，再附上**证书**，并用私钥对握手内容签名；
3. 浏览器检查证书：证书里写着域名 `bank.com` 和这台服务器的公钥，并由一家**证书机构**签了名。浏览器和操作系统里预装了可信证书机构的公钥，可以验证这个签名；再检查域名是否一致、证书是否过期；最后用证书里的公钥验证服务器的签名，证明对方确实握着私钥；
4. 双方用交换得来的共同密钥，此后的全部数据都用 AES 加密，每个包还带有校验标签，被改动就会被发现。

<svg viewBox="0 0 640 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c34m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker><marker id="c34g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#2f8f5b"/></marker></defs>
<rect x="20" y="110" width="140" height="60" rx="6" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.8"/>
<text x="90" y="132" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">浏览器</text>
<text x="90" y="150" text-anchor="middle" font-size="13" fill="#1d2a25">预装了可信机构的公钥</text>
<rect x="470" y="110" width="150" height="60" rx="6" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.8"/>
<text x="545" y="132" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">bank.com 服务器</text>
<text x="545" y="150" text-anchor="middle" font-size="13" fill="#1d2a25">握着私钥</text>
<rect x="250" y="14" width="140" height="50" rx="6" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1.8"/>
<text x="320" y="36" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">证书机构</text>
<text x="320" y="54" text-anchor="middle" font-size="13" fill="#1d2a25">给证书签名</text>
<rect x="240" y="200" width="170" height="86" rx="6" fill="#ffffff" stroke="#1d2a25" stroke-width="1.8"/>
<text x="325" y="222" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">证书</text>
<text x="325" y="240" text-anchor="middle" font-size="13" fill="#1d2a25">域名：bank.com</text>
<text x="325" y="258" text-anchor="middle" font-size="13" fill="#1d2a25">公钥：……</text>
<text x="325" y="276" text-anchor="middle" font-size="13" fill="#1d2a25">证书机构的签名</text>
<line x1="390" y1="48" x2="500" y2="108" stroke="#1d2a25" stroke-width="1.5" stroke-dasharray="4,3" marker-end="url(#c34m)"/>
<text x="470" y="70" font-size="13" fill="#1d2a25">事先签发</text>
<line x1="470" y1="160" x2="412" y2="210" stroke="#1d2a25" stroke-width="1.8" marker-end="url(#c34m)"/>
<text x="456" y="200" font-size="13" fill="#1d2a25">握手时出示</text>
<line x1="238" y1="232" x2="110" y2="172" stroke="#1d2a25" stroke-width="1.8" marker-end="url(#c34m)"/>
<text x="60" y="214" font-size="13" fill="#1d2a25">验证签名、域名、</text>
<text x="60" y="232" font-size="13" fill="#1d2a25">有效期</text>
<line x1="162" y1="128" x2="468" y2="128" stroke="#2f8f5b" stroke-width="3" marker-end="url(#c34g)"/>
<line x1="468" y1="150" x2="162" y2="150" stroke="#2f8f5b" stroke-width="3" marker-end="url(#c34g)"/>
<text x="315" y="120" text-anchor="middle" font-size="13" fill="#2f8f5b">验证通过后：用共同密钥 AES 加密</text>
</svg>

**防偷看**靠对称加密：偷听者只看到乱码。**防冒充**靠证书：假冒者可以拦截你的连接，但拿不出由证书机构签名、写着 `bank.com` 的证书，浏览器就会弹出醒目的警告。看到这种警告，千万不要点“继续访问”。

## 常见的攻击方式

- **钓鱼**：伪造的短信、邮件或网站，骗你输入密码。域名可能只差一个字母，网站同样有 HTTPS 的小锁。对策：自己输入网址，开启两步验证。
- **弱密码和撞库**：别人从一个泄露的网站拿到你的密码，去别的网站挨个试。对策：每个网站用不同的长密码，用密码管理器记。网站则不应保存密码原文，只存加了随机数的慢速哈希值。
- **注入**：网站把用户输入直接拼进数据库查询语句，攻击者在输入框里填上 `' OR '1'='1`，就可能绕过登录。对策：用参数化查询，输入永远只当数据。
- **缓冲区溢出**：第二十课说过 C 不检查越界。攻击者故意送来超长的数据，覆盖栈上的返回地址，让程序跳去执行他准备的代码。对策：检查长度、使用更安全的语言，系统也会加上各种防护。
- **拒绝服务**：控制成千上万台被入侵的设备，同时向一个网站发请求，把它压垮。

最简单也最有效的一条：**及时更新系统和软件**，大多数入侵利用的是早已修补过的漏洞。

## 常见错误

- 以为有小锁的网站就可信：小锁只说明连接是加密的、对方确实是这个域名，不说明这个域名的主人是好人。
- 把编码当加密：Base64 之类的编码谁都能还原，不是加密。
- 自己发明加密算法：几乎一定有漏洞，要用经过检验的标准算法和库。

### 自测

1. 既然有了公钥加密，为什么还要用 AES 加密网页内容？
2. 证书解决了什么问题？
3. 在上面的演示里，偷听者知道 p = 23、g = 5，以及 8 和 19，他为什么不容易算出共同密钥？

答案：1. 公钥算法慢得多，只用来交换密钥和签名，大量数据用快速的 AES。2. 证明“这个公钥确实属于这个域名”，防止有人冒充网站。3. 他要从 8 反推出甲心里的 6，这在数很大时极其困难；演示里的数太小，才容易试出来。""",
        "分布式系统": """## 一个人干不完的活

一家小店，老板一个人收银、记账就够了。开成全国连锁，就得有成千上万名店员、几百个仓库，彼此靠电话和网络协调：某样货还剩多少？这笔订单谁来发？

大型网站也是这样。一台服务器再强，也撑不住上亿用户；而且它一坏，整个服务就停了。于是把工作分给许多台机器，通过网络合作，这就叫**分布式系统**。它带来了容量和可靠性，也带来了单台电脑上不存在的三大难处。

## 难处一：部分失效

一台电脑要么在正常工作，要么整个死机。而一千台机器组成的系统里，**总有一部分是坏的**，其余还在工作。如果每台服务器平均三年（约 1095 天）坏一次，一个有一万台服务器的数据中心，平均每天就要坏 9 台左右。坏机器是常态，不是意外。

更麻烦的是**分不清是什么坏了**。你给另一台机器发了一个请求，迟迟没有回音，可能是：

- 请求在路上丢了；
- 对方收到后、处理前就崩溃了；
- 对方已经处理完，但回复在路上丢了；
- 对方只是太忙，或者网络很慢，回复还在路上。

<svg viewBox="0 0 640 260" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c35k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker><marker id="c35r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d0453a"/></marker></defs>
<rect x="20" y="20" width="110" height="40" rx="6" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.8"/>
<text x="75" y="45" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">你的机器</text>
<rect x="510" y="20" width="110" height="40" rx="6" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.8"/>
<text x="565" y="45" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">另一台机器</text>
<line x1="75" y1="60" x2="75" y2="236" stroke="#1d2a25" stroke-dasharray="3,3"/>
<line x1="565" y1="60" x2="565" y2="236" stroke="#1d2a25" stroke-dasharray="3,3"/>
<line x1="75" y1="85" x2="296" y2="85" stroke="#1d2a25" stroke-width="2"/>
<text x="301.5" y="90" font-size="14" font-weight="bold" fill="#d0453a">✕</text>
<text x="150" y="79" font-size="13" fill="#3a7bd5">① 请求丢了</text>
<line x1="75" y1="130" x2="563" y2="130" stroke="#1d2a25" stroke-width="2" marker-end="url(#c35k)"/>
<text x="575" y="135" font-size="13" font-weight="bold" fill="#d0453a">✕ 崩溃</text>
<text x="150" y="124" font-size="13" fill="#3a7bd5">② 对方处理前崩溃</text>
<line x1="75" y1="175" x2="563" y2="175" stroke="#1d2a25" stroke-width="2" marker-end="url(#c35k)"/>
<line x1="565" y1="189" x2="330" y2="189" stroke="#d08a1d" stroke-width="2" stroke-dasharray="5,3"/>
<text x="318" y="194" font-size="14" font-weight="bold" fill="#d0453a">✕</text>
<text x="575" y="180" font-size="13" fill="#2f8f5b">已处理</text>
<text x="150" y="169" font-size="13" fill="#3a7bd5">③ 回复丢了</text>
<line x1="75" y1="220" x2="563" y2="220" stroke="#1d2a25" stroke-width="2" marker-end="url(#c35k)"/>
<line x1="565" y1="234" x2="420" y2="234" stroke="#d08a1d" stroke-width="2" stroke-dasharray="5,3"/>
<text x="575" y="225" font-size="13" fill="#d08a1d">还在算</text>
<text x="150" y="214" font-size="13" fill="#3a7bd5">④ 只是很慢</text>
<text x="320" y="254" text-anchor="middle" font-size="13" fill="#d0453a">四种情况，在你这边看来都是同一件事：一直没有回音</text>
</svg>

从你这边看，这几种情况一模一样。只能设一个**超时**，过了时间就当它失败，但这只是猜测。如果请求是“扣款 100 元”，盲目重试可能扣两次。常见的对策是给每个请求一个唯一编号，对方记住处理过的编号，重复的就不再执行，叫**幂等**。

## 难处二：时钟不一致

每台机器的时钟靠一块石英晶体计时，各有快慢。快了百万分之二十，一天就差 `0.00002 × 86400 ≈ 1.7` 秒。机器们会定期通过网络对时（NTP 协议），但也只能对准到几毫秒。

所以**不能靠时间戳判断不同机器上事件的先后**。两台机器在“同一毫秒”分别修改了同一条数据，按时间戳“后写的算数”，可能保留了实际上先发生的那个，另一个修改就悄悄丢了。

一种解决办法是**逻辑时钟**：不管真实时间，只管因果顺序。每台机器维护一个计数器：

1. 每发生一件事，计数器加 1；
2. 发消息时，把计数器的值带上；
3. 收到消息时，把自己的计数器设为“自己的值和消息里的值中较大的那个，再加 1”。

这样，如果事件甲导致了事件乙（比如乙是收到甲发出的消息之后发生的），乙的计数一定比甲大。谷歌的 Spanner 数据库则走另一条路：用卫星定位信号和原子钟把误差压到几毫秒，并且明确知道误差有多大，在提交前专门等过这段不确定的时间。

## 难处三：达成共识

重要的数据要在几台机器上各存一份**副本**，坏了一台还有别的。但多份副本必须**一致**：两个用户同时修改同一个数据，所有副本都得按同样的顺序执行这两个修改。在有机器会坏、消息会丢的情况下让大家对一件事达成一致，叫**共识**问题。

常用的办法基于**多数派**：n 台机器里，超过半数同意的决定才算数。任何两个“多数”至少有一台机器是重叠的，所以不可能同时通过两个互相矛盾的决定。

<svg viewBox="0 0 640 260" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<rect x="64" y="86" width="292" height="88" rx="30" fill="#3a7bd5" fill-opacity="0.10" stroke="#3a7bd5" stroke-width="2" stroke-dasharray="6,4"/>
<rect x="284" y="94" width="292" height="88" rx="30" fill="#d08a1d" fill-opacity="0.10" stroke="#d08a1d" stroke-width="2" stroke-dasharray="6,4"/>
<circle cx="100" cy="130" r="24" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<text x="100" y="135" text-anchor="middle" font-weight="bold" fill="#1d2a25">A</text>
<circle cx="210" cy="130" r="24" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<text x="210" y="135" text-anchor="middle" font-weight="bold" fill="#1d2a25">B</text>
<circle cx="320" cy="130" r="24" fill="#fff6d8" stroke="#1d2a25" stroke-width="2"/>
<text x="320" y="135" text-anchor="middle" font-weight="bold" fill="#1d2a25">C</text>
<circle cx="430" cy="130" r="24" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<text x="430" y="135" text-anchor="middle" font-weight="bold" fill="#1d2a25">D</text>
<circle cx="540" cy="130" r="24" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<text x="540" y="135" text-anchor="middle" font-weight="bold" fill="#1d2a25">E</text>
<text x="64" y="50" font-size="13" font-weight="bold" fill="#3a7bd5">多数派甲：A、B、C</text>
<text x="64" y="70" font-size="13" fill="#3a7bd5">同意写入 x = 1</text>
<text x="576" y="204" text-anchor="end" font-size="13" font-weight="bold" fill="#d08a1d">多数派乙：C、D、E</text>
<text x="576" y="224" text-anchor="end" font-size="13" fill="#d08a1d">想写入 x = 2</text>
<text x="320" y="30" text-anchor="middle" font-size="13" fill="#1d2a25">5 台里 3 台就是多数</text>
<text x="20" y="214" font-size="13" fill="#1d2a25">两个多数至少共用一台（C）：</text>
<text x="20" y="234" font-size="13" fill="#2f8f5b">C 知道 x = 1 已经通过，</text>
<text x="20" y="254" font-size="13" fill="#2f8f5b">不会再同意矛盾的决定</text>
</svg>

- 3 台机器：2 台同意即可，能容忍 1 台故障；
- 7 台机器：需要 4 台同意，能容忍 3 台故障；
- 4 台机器：需要 3 台同意，仍然只能容忍 1 台故障，和 3 台一样，所以通常用奇数台。

Raft、Paxos 这类**共识算法**的大致做法是：选出一位**领导者**，所有修改先交给它排好顺序，它再发给其他副本；多数副本确认存好了，这条修改才算提交。领导者一旦失联，剩下的机器重新投票选一个新的。网络断成两半时，只有多数派那一边能继续写入，少数派那边必须拒绝，宁可暂时不能用，也不能写出不一致的数据。

## 云计算

搭建和维护成千上万台服务器又贵又难，于是出现了**云计算**：大公司建好巨大的数据中心，把计算和存储按用量租给别人，像用水用电一样按量付费。

- 租**虚拟机**：一台物理服务器借助虚拟化技术，同时运行许多台互相隔离的“虚拟电脑”，思路和虚拟内存一样：每个人都以为自己独占了一台机器；
- 租现成的**服务**：数据库、文件存储、消息队列，副本、备份、故障切换都由云服务商在背后做好；
- 直接用**软件**：网盘、在线文档、企业邮箱。

云最大的好处是**弹性**：购物节流量暴涨十倍，几分钟内多租几百台机器，过后再退掉。云服务商把数据中心分成多个“可用区”，各自独立供电和联网，一个区出了事故，服务可以切换到另一个区。

## 常见错误

- 以为超时就说明对方死机了：它可能只是慢，或者回复丢了。
- 相信不同机器上的时间戳能精确排出先后。
- 以为副本越多越好：副本越多，每次写入要等的确认越多，越慢。
- 以为上了云就不会出故障：云也会出事故，重要服务要跨可用区部署。

### 自测

1. 7 台机器用多数派共识，至少几台同意才能写入？最多能容忍几台故障？
2. 为什么 4 台机器并不比 3 台更能容忍故障？
3. 一台机器的时钟每天快 2 秒，10 天不对时，比准确时间快多少？

答案：1. 至少 4 台；最多容忍 3 台。2. 4 台要 3 台同意，坏 2 台就凑不够多数，和 3 台一样只能容忍 1 台故障。3. 快 20 秒。""",
        "图形处理器与 AI 加速器": """## 一位教授和一千个小学生

出一道很难的题，一位数学教授比一千个小学生强得多。可如果任务是“算一百万道两位数乘法”，一千个小学生一人一份同时算，会远远快过教授一个人。

处理器（CPU）像教授：核心不多，但每个都聪明，能应付复杂多变的程序。显卡上的**图形处理器**（GPU）像那一千个小学生：每个核心很简单，但数量成千上万，最擅长**大量、互不相关、步骤相同**的计算。训练神经网络，恰好就是这种活。

## 显卡原本是干什么的

显卡的本职是画画面。一个 1920 × 1080 的屏幕有 2073600 个像素，每秒画 60 帧，就要算一亿多个像素，每个像素的颜色都由同一段小程序算出，彼此独立。为此，GPU 从一开始就被设计成“同时算很多份同样的东西”。

## CPU 和 GPU 的不同取舍

芯片面积有限，两者把它花在了不同的地方：

- **CPU**：几个到几十个大核心，大量面积用在缓存、分支预测、乱序执行上（第十七到十九课），目标是让**一条**指令流尽快跑完；
- **GPU**：成千上万个简单的运算单元。线程以 32 个为一组，同一时刻执行**同一条指令**，各算各的数据，相当于第十九课向量指令的超大规模版本。

GPU 每个线程分到的缓存很少，访问显存同样要等几百个周期，它的办法是同时挂着成千上万个线程：一组线程在等数据，就立刻换另一组来算，用“人多”掩盖等待。显卡还配有带宽极高的显存，每秒能读写几 TB，而 CPU 的内存一般每秒一两百 GB。

<svg viewBox="0 0 640 270" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<text x="150" y="24" text-anchor="middle" font-weight="bold" fill="#1d2a25">CPU：少量大核心</text>
<text x="470" y="24" text-anchor="middle" font-weight="bold" fill="#1d2a25">GPU：大量小核心</text>
<rect x="20" y="36" width="260" height="200" rx="6" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<rect x="340" y="36" width="280" height="200" rx="6" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<rect x="30" y="46" width="115" height="60" rx="4" fill="#e3edf9" stroke="#1d2a25"/>
<rect x="36" y="52" width="50" height="22" fill="#fbf0dd" stroke="#1d2a25" stroke-width="0.8"/>
<text x="61" y="68" text-anchor="middle" font-size="13" fill="#1d2a25">控制</text>
<rect x="92" y="52" width="46" height="48" fill="#e3f1e8" stroke="#1d2a25" stroke-width="0.8"/>
<text x="115" y="80" text-anchor="middle" font-size="13" fill="#1d2a25">运算</text>
<text x="61" y="94" text-anchor="middle" font-size="13" fill="#1d2a25">预测等</text>
<rect x="155" y="46" width="115" height="60" rx="4" fill="#e3edf9" stroke="#1d2a25"/>
<rect x="161" y="52" width="50" height="22" fill="#fbf0dd" stroke="#1d2a25" stroke-width="0.8"/>
<text x="186" y="68" text-anchor="middle" font-size="13" fill="#1d2a25">控制</text>
<rect x="217" y="52" width="46" height="48" fill="#e3f1e8" stroke="#1d2a25" stroke-width="0.8"/>
<text x="240" y="80" text-anchor="middle" font-size="13" fill="#1d2a25">运算</text>
<text x="186" y="94" text-anchor="middle" font-size="13" fill="#1d2a25">预测等</text>
<rect x="30" y="114" width="115" height="60" rx="4" fill="#e3edf9" stroke="#1d2a25"/>
<rect x="36" y="120" width="50" height="22" fill="#fbf0dd" stroke="#1d2a25" stroke-width="0.8"/>
<text x="61" y="136" text-anchor="middle" font-size="13" fill="#1d2a25">控制</text>
<rect x="92" y="120" width="46" height="48" fill="#e3f1e8" stroke="#1d2a25" stroke-width="0.8"/>
<text x="115" y="148" text-anchor="middle" font-size="13" fill="#1d2a25">运算</text>
<text x="61" y="162" text-anchor="middle" font-size="13" fill="#1d2a25">预测等</text>
<rect x="155" y="114" width="115" height="60" rx="4" fill="#e3edf9" stroke="#1d2a25"/>
<rect x="161" y="120" width="50" height="22" fill="#fbf0dd" stroke="#1d2a25" stroke-width="0.8"/>
<text x="186" y="136" text-anchor="middle" font-size="13" fill="#1d2a25">控制</text>
<rect x="217" y="120" width="46" height="48" fill="#e3f1e8" stroke="#1d2a25" stroke-width="0.8"/>
<text x="240" y="148" text-anchor="middle" font-size="13" fill="#1d2a25">运算</text>
<text x="186" y="162" text-anchor="middle" font-size="13" fill="#1d2a25">预测等</text>
<rect x="30" y="184" width="240" height="42" rx="4" fill="#f3e3f3" stroke="#1d2a25"/>
<text x="150" y="210" text-anchor="middle" font-size="13" fill="#1d2a25">大缓存</text>
<g fill="#fbf0dd" stroke="#1d2a25" stroke-width="0.6"><rect x="350" y="46" width="22" height="18"/><rect x="350" y="68" width="22" height="18"/><rect x="350" y="90" width="22" height="18"/><rect x="350" y="112" width="22" height="18"/><rect x="350" y="134" width="22" height="18"/><rect x="350" y="156" width="22" height="18"/><rect x="350" y="178" width="22" height="18"/></g>
<g fill="#e3f1e8" stroke="#1d2a25" stroke-width="0.6"><rect x="378" y="46" width="19" height="18"/><rect x="401" y="46" width="19" height="18"/><rect x="424" y="46" width="19" height="18"/><rect x="447" y="46" width="19" height="18"/><rect x="470" y="46" width="19" height="18"/><rect x="493" y="46" width="19" height="18"/><rect x="516" y="46" width="19" height="18"/><rect x="539" y="46" width="19" height="18"/><rect x="562" y="46" width="19" height="18"/><rect x="585" y="46" width="19" height="18"/><rect x="378" y="68" width="19" height="18"/><rect x="401" y="68" width="19" height="18"/><rect x="424" y="68" width="19" height="18"/><rect x="447" y="68" width="19" height="18"/><rect x="470" y="68" width="19" height="18"/><rect x="493" y="68" width="19" height="18"/><rect x="516" y="68" width="19" height="18"/><rect x="539" y="68" width="19" height="18"/><rect x="562" y="68" width="19" height="18"/><rect x="585" y="68" width="19" height="18"/><rect x="378" y="90" width="19" height="18"/><rect x="401" y="90" width="19" height="18"/><rect x="424" y="90" width="19" height="18"/><rect x="447" y="90" width="19" height="18"/><rect x="470" y="90" width="19" height="18"/><rect x="493" y="90" width="19" height="18"/><rect x="516" y="90" width="19" height="18"/><rect x="539" y="90" width="19" height="18"/><rect x="562" y="90" width="19" height="18"/><rect x="585" y="90" width="19" height="18"/><rect x="378" y="112" width="19" height="18"/><rect x="401" y="112" width="19" height="18"/><rect x="424" y="112" width="19" height="18"/><rect x="447" y="112" width="19" height="18"/><rect x="470" y="112" width="19" height="18"/><rect x="493" y="112" width="19" height="18"/><rect x="516" y="112" width="19" height="18"/><rect x="539" y="112" width="19" height="18"/><rect x="562" y="112" width="19" height="18"/><rect x="585" y="112" width="19" height="18"/><rect x="378" y="134" width="19" height="18"/><rect x="401" y="134" width="19" height="18"/><rect x="424" y="134" width="19" height="18"/><rect x="447" y="134" width="19" height="18"/><rect x="470" y="134" width="19" height="18"/><rect x="493" y="134" width="19" height="18"/><rect x="516" y="134" width="19" height="18"/><rect x="539" y="134" width="19" height="18"/><rect x="562" y="134" width="19" height="18"/><rect x="585" y="134" width="19" height="18"/><rect x="378" y="156" width="19" height="18"/><rect x="401" y="156" width="19" height="18"/><rect x="424" y="156" width="19" height="18"/><rect x="447" y="156" width="19" height="18"/><rect x="470" y="156" width="19" height="18"/><rect x="493" y="156" width="19" height="18"/><rect x="516" y="156" width="19" height="18"/><rect x="539" y="156" width="19" height="18"/><rect x="562" y="156" width="19" height="18"/><rect x="585" y="156" width="19" height="18"/><rect x="378" y="178" width="19" height="18"/><rect x="401" y="178" width="19" height="18"/><rect x="424" y="178" width="19" height="18"/><rect x="447" y="178" width="19" height="18"/><rect x="470" y="178" width="19" height="18"/><rect x="493" y="178" width="19" height="18"/><rect x="516" y="178" width="19" height="18"/><rect x="539" y="178" width="19" height="18"/><rect x="562" y="178" width="19" height="18"/><rect x="585" y="178" width="19" height="18"/></g>
<rect x="350" y="224" width="0" height="0"/>
<text x="480" y="230" text-anchor="middle" font-size="13" fill="#1d2a25">小缓存　每行：一套控制带 10 个运算单元</text>
<text x="320" y="262" text-anchor="middle" font-size="13" fill="#1d2a25">CPU 把面积花在“让一条指令流跑快”，GPU 花在“同时算很多份”</text>
</svg>

## 神经网络就是大量的矩阵乘法

神经网络的一层，主要的计算是 `y = W × x`：x 是输入的一串数，W 是一个权重矩阵，y 是输出。若输入 4096 个数、输出 4096 个数，W 就有 `4096 × 4096 ≈ 1678` 万个权重，每个输出都是 4096 对数相乘再相加。

关键在于：**每个输出的计算互不依赖**，每一对乘法也互不依赖。一次处理一批输入，就成了矩阵乘矩阵，可以拆成数以百万计的小任务同时做。

<svg viewBox="0 0 640 260" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<text x="20" y="26" font-size="13" fill="#1d2a25">y = W × x：每个输出 yi 是 W 的第 i 行和 x 逐个相乘再相加</text>
<rect x="40" y="50" width="34" height="34" fill="#e3edf9" stroke="#1d2a25" stroke-width="1"/>
<rect x="74" y="50" width="34" height="34" fill="#e3edf9" stroke="#1d2a25" stroke-width="1"/>
<rect x="108" y="50" width="34" height="34" fill="#e3edf9" stroke="#1d2a25" stroke-width="1"/>
<rect x="142" y="50" width="34" height="34" fill="#e3edf9" stroke="#1d2a25" stroke-width="1"/>
<rect x="176" y="50" width="34" height="34" fill="#e3edf9" stroke="#1d2a25" stroke-width="1"/>
<rect x="210" y="50" width="34" height="34" fill="#e3edf9" stroke="#1d2a25" stroke-width="1"/>
<text x="250" y="72" font-size="13" fill="#1d2a25"></text>
<rect x="40" y="84" width="34" height="34" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1"/>
<rect x="74" y="84" width="34" height="34" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1"/>
<rect x="108" y="84" width="34" height="34" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1"/>
<rect x="142" y="84" width="34" height="34" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1"/>
<rect x="176" y="84" width="34" height="34" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1"/>
<rect x="210" y="84" width="34" height="34" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1"/>
<text x="250" y="106" font-size="13" fill="#1d2a25"></text>
<rect x="40" y="118" width="34" height="34" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1"/>
<rect x="74" y="118" width="34" height="34" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1"/>
<rect x="108" y="118" width="34" height="34" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1"/>
<rect x="142" y="118" width="34" height="34" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1"/>
<rect x="176" y="118" width="34" height="34" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1"/>
<rect x="210" y="118" width="34" height="34" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1"/>
<text x="250" y="140" font-size="13" fill="#1d2a25"></text>
<rect x="40" y="152" width="34" height="34" fill="#f3e3f3" stroke="#1d2a25" stroke-width="1"/>
<rect x="74" y="152" width="34" height="34" fill="#f3e3f3" stroke="#1d2a25" stroke-width="1"/>
<rect x="108" y="152" width="34" height="34" fill="#f3e3f3" stroke="#1d2a25" stroke-width="1"/>
<rect x="142" y="152" width="34" height="34" fill="#f3e3f3" stroke="#1d2a25" stroke-width="1"/>
<rect x="176" y="152" width="34" height="34" fill="#f3e3f3" stroke="#1d2a25" stroke-width="1"/>
<rect x="210" y="152" width="34" height="34" fill="#f3e3f3" stroke="#1d2a25" stroke-width="1"/>
<text x="250" y="174" font-size="13" fill="#1d2a25"></text>
<text x="142" y="202" text-anchor="middle" font-size="13" fill="#1d2a25">W（4 行 × 6 列）</text>
<text x="270" y="120" text-anchor="middle" font-size="20" fill="#1d2a25">×</text>
<rect x="290" y="38" width="34" height="26" fill="#ffffff" stroke="#1d2a25"/>
<rect x="290" y="64" width="34" height="26" fill="#ffffff" stroke="#1d2a25"/>
<rect x="290" y="90" width="34" height="26" fill="#ffffff" stroke="#1d2a25"/>
<rect x="290" y="116" width="34" height="26" fill="#ffffff" stroke="#1d2a25"/>
<rect x="290" y="142" width="34" height="26" fill="#ffffff" stroke="#1d2a25"/>
<rect x="290" y="168" width="34" height="26" fill="#ffffff" stroke="#1d2a25"/>
<text x="307" y="214" text-anchor="middle" font-size="13" fill="#1d2a25">x</text>
<text x="350" y="120" text-anchor="middle" font-size="20" fill="#1d2a25">=</text>
<rect x="374" y="50" width="40" height="34" fill="#e3edf9" stroke="#1d2a25"/>
<text x="394" y="72" text-anchor="middle" font-size="13" fill="#1d2a25">y1</text>
<line x1="416" y1="67" x2="450" y2="67" stroke="#1d2a25" stroke-dasharray="3,3"/>
<rect x="452" y="54" width="150" height="26" rx="4" fill="#e3edf9" stroke="#1d2a25"/>
<text x="527" y="72" text-anchor="middle" font-size="13" fill="#1d2a25">核心 1 算这一行</text>
<rect x="374" y="84" width="40" height="34" fill="#fbf0dd" stroke="#1d2a25"/>
<text x="394" y="106" text-anchor="middle" font-size="13" fill="#1d2a25">y2</text>
<line x1="416" y1="101" x2="450" y2="101" stroke="#1d2a25" stroke-dasharray="3,3"/>
<rect x="452" y="88" width="150" height="26" rx="4" fill="#fbf0dd" stroke="#1d2a25"/>
<text x="527" y="106" text-anchor="middle" font-size="13" fill="#1d2a25">核心 2 算这一行</text>
<rect x="374" y="118" width="40" height="34" fill="#e3f1e8" stroke="#1d2a25"/>
<text x="394" y="140" text-anchor="middle" font-size="13" fill="#1d2a25">y3</text>
<line x1="416" y1="135" x2="450" y2="135" stroke="#1d2a25" stroke-dasharray="3,3"/>
<rect x="452" y="122" width="150" height="26" rx="4" fill="#e3f1e8" stroke="#1d2a25"/>
<text x="527" y="140" text-anchor="middle" font-size="13" fill="#1d2a25">核心 3 算这一行</text>
<rect x="374" y="152" width="40" height="34" fill="#f3e3f3" stroke="#1d2a25"/>
<text x="394" y="174" text-anchor="middle" font-size="13" fill="#1d2a25">y4</text>
<line x1="416" y1="169" x2="450" y2="169" stroke="#1d2a25" stroke-dasharray="3,3"/>
<rect x="452" y="156" width="150" height="26" rx="4" fill="#f3e3f3" stroke="#1d2a25"/>
<text x="527" y="174" text-anchor="middle" font-size="13" fill="#1d2a25">核心 4 算这一行</text>
<text x="320" y="236" text-anchor="middle" font-size="13" fill="#1d2a25">4 个输出互不依赖，可以同时算；真实网络里是几千行，同时动用几千个核心</text>
</svg>

训练一个大模型的计算量大得惊人。粗略地说，总运算次数约为 `6 × 参数个数 × 训练用的文字量（词元数）`。一个 70 亿参数的模型、训练 2 万亿个词元，约 `6 × 7 × 10^9 × 2 × 10^12 ≈ 8.4 × 10^22` 次运算。一千块显卡、每块实际每秒做 4 × 10^14 次，约需 `8.4 × 10^22 ÷ (4 × 10^17) = 2.1 × 10^5` 秒，两天多；换成一颗每秒 10^12 次的 CPU，要两千多年。

## 张量核心和低精度

新的 GPU 里还有专做矩阵乘法的**张量核心**：一条指令就完成一小块矩阵（比如 4 × 4）的乘加，比一个个数地算省掉大量取指和调度的开销。

神经网络对舍入误差很宽容，于是改用更短的浮点数。第三课的单精度是 32 位；AI 常用的 **BF16** 只有 16 位：1 位符号、8 位指数（范围和单精度一样）、7 位尾数（精度低得多）。还有 8 位甚至 4 位的格式。位数减半，同样的芯片面积能多放一倍乘法器，要搬运的数据也少一半，而搬运数据往往比计算更耗时、更耗电。

## 专用 AI 芯片

既然主要就是矩阵乘法，干脆造只为它服务的芯片。谷歌的 **TPU** 核心是一个**脉动阵列**：比如 128 × 128 个乘加单元排成方阵，数据像心跳一样一拍一拍地从一个单元流到相邻的单元，每个权重读进来一次，就被许多个输入反复使用，很少需要回内存去取。

手机里的 **NPU**（神经网络处理器）则追求省电，用来做人脸解锁、拍照美化、语音识别。专用芯片更快、更省电，代价是不够灵活，算法一变可能就不合用了。今天限制 AI 芯片的，往往不是乘法器的数量，而是显存带宽和芯片之间的连接速度。

## 常见错误

- 以为 GPU 的“核心”和 CPU 的核心是一回事：GPU 的一个核心只是一个简单的运算单元，几千个核心不等于几千台 CPU。
- 以为 GPU 什么都比 CPU 快：分支多、一步依赖一步的程序，在 GPU 上反而很慢。
- 以为算力只看每秒多少次运算：数据喂不上，乘法器只能空等。

### 自测

1. 一层网络输入 1000 个数、输出 500 个数，处理一个输入要做多少次乘加？
2. GPU 为什么不需要像 CPU 那样大的缓存和乱序执行？
3. 一个 BF16 数占几个字节？10 亿个参数用 BF16 存要多少字节？

答案：1. `1000 × 500 = 500000` 次。2. 它同时挂着大量线程，一组在等数据时就切换到另一组，用并行掩盖等待。3. 2 个字节；约 `2 × 10^9` 字节，即 2 GB。""",
        "数据中心": """## 一座“计算工厂”

你在手机上问 AI 一个问题、刷一段视频、付一笔款，请求最后都落到某个**数据中心**里。它往往是几座比足球场还大的厂房，里面一排排两米高的**机柜**，每个机柜叠着几十台服务器，整座数据中心有几万到几十万台。前面讲的处理器、内存、操作系统、网络、分布式系统，在这里汇聚成一座“计算工厂”。让它日夜运转，要解决三件事：供电、散热、联网。

## 供电

电从电网进来，要经过好几道关：

1. **高压进线**：从变电站接入几万伏到十几万伏的高压电，降压后送进机房；
2. **不间断电源（UPS）**：一大排电池，电网一闪断，它立刻顶上，撑几分钟；
3. **柴油发电机**：停电超过十几秒就自动启动，接替电池长时间供电；
4. **配电单元**：把电分到每个机柜，再进每台服务器的电源。

重要的环节都有两套，任何一路坏了，另一路照样供电。

功率有多大？普通机柜每个几千瓦到十千瓦；装满 AI 显卡的机柜每个要几十千瓦，最新的超过 100 千瓦，相当于几十户人家同时用电。一座大型 AI 数据中心要几百兆瓦，最大的规划超过 1000 兆瓦，接近一座中等城市的用电。所以数据中心常建在电力充足、电价便宜、气候凉爽的地方，我国的“东数西算”工程，就是把算力布局到能源丰富的西部。

<svg viewBox="0 0 640 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c37r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d0453a"/></marker><marker id="c37b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#3a7bd5"/></marker><marker id="c37o" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d08a1d"/></marker></defs>
<rect x="10" y="40" width="90" height="50" rx="6" fill="#ffffff" stroke="#1d2a25" stroke-width="1.8"/>
<text x="55" y="61" text-anchor="middle" font-size="13" fill="#1d2a25">电网</text>
<text x="55" y="79" text-anchor="middle" font-size="13" fill="#1d2a25">高压进线</text>
<rect x="130" y="40" width="90" height="50" rx="6" fill="#ffffff" stroke="#1d2a25" stroke-width="1.8"/>
<text x="175" y="70" text-anchor="middle" font-size="13" fill="#1d2a25">变压器</text>
<rect x="250" y="40" width="100" height="50" rx="6" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1.8"/>
<text x="300" y="70" text-anchor="middle" font-size="13" fill="#1d2a25">UPS 电池</text>
<rect x="250" y="120" width="100" height="50" rx="6" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1.8"/>
<text x="300" y="150" text-anchor="middle" font-size="13" fill="#1d2a25">柴油发电机</text>
<rect x="380" y="40" width="90" height="50" rx="6" fill="#ffffff" stroke="#1d2a25" stroke-width="1.8"/>
<text x="425" y="70" text-anchor="middle" font-size="13" fill="#1d2a25">配电单元</text>
<line x1="100" y1="65" x2="128" y2="65" stroke="#d0453a" stroke-width="2.5" marker-end="url(#c37r)"/>
<line x1="220" y1="65" x2="248" y2="65" stroke="#d0453a" stroke-width="2.5" marker-end="url(#c37r)"/>
<line x1="350" y1="65" x2="378" y2="65" stroke="#d0453a" stroke-width="2.5" marker-end="url(#c37r)"/>
<line x1="300" y1="120" x2="300" y2="92" stroke="#d0453a" stroke-width="2.5" marker-end="url(#c37r)"/>
<text x="310" y="112" font-size="13" fill="#d0453a">停电时</text>
<rect x="500" y="20" width="34" height="150" rx="3" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="504" y1="30" x2="530" y2="30" stroke="#1d2a25" stroke-width="1"/>
<line x1="504" y1="47" x2="530" y2="47" stroke="#1d2a25" stroke-width="1"/>
<line x1="504" y1="64" x2="530" y2="64" stroke="#1d2a25" stroke-width="1"/>
<line x1="504" y1="81" x2="530" y2="81" stroke="#1d2a25" stroke-width="1"/>
<line x1="504" y1="98" x2="530" y2="98" stroke="#1d2a25" stroke-width="1"/>
<line x1="504" y1="115" x2="530" y2="115" stroke="#1d2a25" stroke-width="1"/>
<line x1="504" y1="132" x2="530" y2="132" stroke="#1d2a25" stroke-width="1"/>
<line x1="504" y1="149" x2="530" y2="149" stroke="#1d2a25" stroke-width="1"/>
<rect x="542" y="20" width="34" height="150" rx="3" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="546" y1="30" x2="572" y2="30" stroke="#1d2a25" stroke-width="1"/>
<line x1="546" y1="47" x2="572" y2="47" stroke="#1d2a25" stroke-width="1"/>
<line x1="546" y1="64" x2="572" y2="64" stroke="#1d2a25" stroke-width="1"/>
<line x1="546" y1="81" x2="572" y2="81" stroke="#1d2a25" stroke-width="1"/>
<line x1="546" y1="98" x2="572" y2="98" stroke="#1d2a25" stroke-width="1"/>
<line x1="546" y1="115" x2="572" y2="115" stroke="#1d2a25" stroke-width="1"/>
<line x1="546" y1="132" x2="572" y2="132" stroke="#1d2a25" stroke-width="1"/>
<line x1="546" y1="149" x2="572" y2="149" stroke="#1d2a25" stroke-width="1"/>
<rect x="584" y="20" width="34" height="150" rx="3" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="588" y1="30" x2="614" y2="30" stroke="#1d2a25" stroke-width="1"/>
<line x1="588" y1="47" x2="614" y2="47" stroke="#1d2a25" stroke-width="1"/>
<line x1="588" y1="64" x2="614" y2="64" stroke="#1d2a25" stroke-width="1"/>
<line x1="588" y1="81" x2="614" y2="81" stroke="#1d2a25" stroke-width="1"/>
<line x1="588" y1="98" x2="614" y2="98" stroke="#1d2a25" stroke-width="1"/>
<line x1="588" y1="115" x2="614" y2="115" stroke="#1d2a25" stroke-width="1"/>
<line x1="588" y1="132" x2="614" y2="132" stroke="#1d2a25" stroke-width="1"/>
<line x1="588" y1="149" x2="614" y2="149" stroke="#1d2a25" stroke-width="1"/>
<line x1="470" y1="65" x2="498" y2="65" stroke="#d0453a" stroke-width="2.5" marker-end="url(#c37r)"/>
<text x="563" y="12" text-anchor="middle" font-size="13" fill="#1d2a25"></text>
<text x="492" y="120" text-anchor="end" font-size="13" fill="#1d2a25">机柜</text>
<rect x="380" y="222" width="140" height="50" rx="6" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1.8"/>
<text x="450" y="243" text-anchor="middle" font-size="13" fill="#1d2a25">冷却：空调、</text>
<text x="450" y="261" text-anchor="middle" font-size="13" fill="#1d2a25">冷水或液冷</text>
<polyline points="604,174 604,247 524,247" fill="none" stroke="#d08a1d" stroke-width="2.5" marker-end="url(#c37o)"/>
<text x="596" y="228" text-anchor="end" font-size="13" font-weight="bold" fill="#d08a1d">热</text>
<polyline points="450,220 450,196 515,196 515,176" fill="none" stroke="#3a7bd5" stroke-width="2.5" marker-end="url(#c37b)"/>
<text x="442" y="200" text-anchor="end" font-size="13" fill="#3a7bd5">冷风或冷却液</text>
<text x="20" y="24" font-size="13" fill="#1d2a25">红：电　橙：热　蓝：冷</text>
<text x="320" y="294" text-anchor="middle" font-size="13" fill="#1d2a25">PUE = 总用电 ÷ IT 设备用电，散热和配电用得越少越接近 1</text>
</svg>

## 散热

服务器用掉的电，几乎全部变成热。散热的办法：

- **风冷**：服务器从“冷通道”吸入冷风，向“热通道”吹出热风，两种通道隔开，热风被空调抽走冷却后再送回来。在气候寒冷的地方，可以直接用室外的冷空气或冷水，省掉大量空调用电；
- **液冷**：AI 芯片一颗就要上千瓦，风吹不过来了。于是在芯片上贴一块通着冷却液的**冷板**，把热直接带走。同样的体积，水能带走的热量约是空气的三千多倍。还有把整台服务器泡进不导电液体里的**浸没式**冷却。

衡量一座数据中心的能耗效率，用 **PUE**：

`PUE = 数据中心总用电 ÷ IT 设备用电`

IT 设备指服务器、存储和网络设备。PUE 越接近 1 越好，多出来的部分就是散热、配电损耗和照明。老机房的 PUE 常在 2 左右；新建的大型数据中心能做到 1.1 到 1.2。

例：IT 设备满载 50 兆瓦，PUE 为 1.25，总用电 `50 × 1.25 = 62.5` 兆瓦，其中 12.5 兆瓦花在散热和配电上。一年满载用电 `62.5 兆瓦 × 8760 小时 = 547500` 兆瓦时，约 5.5 亿度。

## 联网

每个机柜顶上有一台交换机，连着柜里所有服务器；所有机柜交换机再连到上一层的骨干交换机。常用的结构是**叶脊网络**：每台“叶”交换机都连到每一台“脊”交换机，任意两台服务器之间只隔几跳，而且有许多条并行的路，一条断了还有别的，流量也能均匀分摊。机柜之间用光纤，每条链路每秒 100 到 800 吉比特。

<svg viewBox="0 0 640 260" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<line x1="160" y1="62" x2="70" y2="130" stroke="#9aa5a0" stroke-width="1.3"/>
<line x1="160" y1="62" x2="190" y2="130" stroke="#9aa5a0" stroke-width="1.3"/>
<line x1="160" y1="62" x2="310" y2="130" stroke="#9aa5a0" stroke-width="1.3"/>
<line x1="160" y1="62" x2="430" y2="130" stroke="#9aa5a0" stroke-width="1.3"/>
<line x1="160" y1="62" x2="550" y2="130" stroke="#9aa5a0" stroke-width="1.3"/>
<line x1="280" y1="62" x2="70" y2="130" stroke="#9aa5a0" stroke-width="1.3"/>
<line x1="280" y1="62" x2="190" y2="130" stroke="#9aa5a0" stroke-width="1.3"/>
<line x1="280" y1="62" x2="310" y2="130" stroke="#9aa5a0" stroke-width="1.3"/>
<line x1="280" y1="62" x2="430" y2="130" stroke="#9aa5a0" stroke-width="1.3"/>
<line x1="280" y1="62" x2="550" y2="130" stroke="#9aa5a0" stroke-width="1.3"/>
<line x1="400" y1="62" x2="70" y2="130" stroke="#9aa5a0" stroke-width="1.3"/>
<line x1="400" y1="62" x2="190" y2="130" stroke="#9aa5a0" stroke-width="1.3"/>
<line x1="400" y1="62" x2="310" y2="130" stroke="#9aa5a0" stroke-width="1.3"/>
<line x1="400" y1="62" x2="430" y2="130" stroke="#9aa5a0" stroke-width="1.3"/>
<line x1="400" y1="62" x2="550" y2="130" stroke="#9aa5a0" stroke-width="1.3"/>
<line x1="520" y1="62" x2="70" y2="130" stroke="#9aa5a0" stroke-width="1.3"/>
<line x1="520" y1="62" x2="190" y2="130" stroke="#9aa5a0" stroke-width="1.3"/>
<line x1="520" y1="62" x2="310" y2="130" stroke="#9aa5a0" stroke-width="1.3"/>
<line x1="520" y1="62" x2="430" y2="130" stroke="#9aa5a0" stroke-width="1.3"/>
<line x1="520" y1="62" x2="550" y2="130" stroke="#9aa5a0" stroke-width="1.3"/>
<rect x="115" y="32" width="90" height="30" rx="5" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1.5"/>
<text x="160" y="52" text-anchor="middle" font-size="13" fill="#1d2a25">脊交换机</text>
<rect x="235" y="32" width="90" height="30" rx="5" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1.5"/>
<text x="280" y="52" text-anchor="middle" font-size="13" fill="#1d2a25">脊交换机</text>
<rect x="355" y="32" width="90" height="30" rx="5" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1.5"/>
<text x="400" y="52" text-anchor="middle" font-size="13" fill="#1d2a25">脊交换机</text>
<rect x="475" y="32" width="90" height="30" rx="5" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1.5"/>
<text x="520" y="52" text-anchor="middle" font-size="13" fill="#1d2a25">脊交换机</text>
<rect x="25" y="130" width="90" height="30" rx="5" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.5"/>
<text x="70" y="150" text-anchor="middle" font-size="13" fill="#1d2a25">叶交换机</text>
<line x1="70" y1="160" x2="40" y2="186" stroke="#9aa5a0"/>
<rect x="30" y="186" width="20" height="26" fill="#ffffff" stroke="#1d2a25"/>
<line x1="70" y1="160" x2="70" y2="186" stroke="#9aa5a0"/>
<rect x="60" y="186" width="20" height="26" fill="#ffffff" stroke="#1d2a25"/>
<line x1="70" y1="160" x2="100" y2="186" stroke="#9aa5a0"/>
<rect x="90" y="186" width="20" height="26" fill="#ffffff" stroke="#1d2a25"/>
<rect x="145" y="130" width="90" height="30" rx="5" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.5"/>
<text x="190" y="150" text-anchor="middle" font-size="13" fill="#1d2a25">叶交换机</text>
<line x1="190" y1="160" x2="160" y2="186" stroke="#9aa5a0"/>
<rect x="150" y="186" width="20" height="26" fill="#ffffff" stroke="#1d2a25"/>
<line x1="190" y1="160" x2="190" y2="186" stroke="#9aa5a0"/>
<rect x="180" y="186" width="20" height="26" fill="#ffffff" stroke="#1d2a25"/>
<line x1="190" y1="160" x2="220" y2="186" stroke="#9aa5a0"/>
<rect x="210" y="186" width="20" height="26" fill="#ffffff" stroke="#1d2a25"/>
<rect x="265" y="130" width="90" height="30" rx="5" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.5"/>
<text x="310" y="150" text-anchor="middle" font-size="13" fill="#1d2a25">叶交换机</text>
<line x1="310" y1="160" x2="280" y2="186" stroke="#9aa5a0"/>
<rect x="270" y="186" width="20" height="26" fill="#ffffff" stroke="#1d2a25"/>
<line x1="310" y1="160" x2="310" y2="186" stroke="#9aa5a0"/>
<rect x="300" y="186" width="20" height="26" fill="#ffffff" stroke="#1d2a25"/>
<line x1="310" y1="160" x2="340" y2="186" stroke="#9aa5a0"/>
<rect x="330" y="186" width="20" height="26" fill="#ffffff" stroke="#1d2a25"/>
<rect x="385" y="130" width="90" height="30" rx="5" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.5"/>
<text x="430" y="150" text-anchor="middle" font-size="13" fill="#1d2a25">叶交换机</text>
<line x1="430" y1="160" x2="400" y2="186" stroke="#9aa5a0"/>
<rect x="390" y="186" width="20" height="26" fill="#ffffff" stroke="#1d2a25"/>
<line x1="430" y1="160" x2="430" y2="186" stroke="#9aa5a0"/>
<rect x="420" y="186" width="20" height="26" fill="#ffffff" stroke="#1d2a25"/>
<line x1="430" y1="160" x2="460" y2="186" stroke="#9aa5a0"/>
<rect x="450" y="186" width="20" height="26" fill="#ffffff" stroke="#1d2a25"/>
<rect x="505" y="130" width="90" height="30" rx="5" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.5"/>
<text x="550" y="150" text-anchor="middle" font-size="13" fill="#1d2a25">叶交换机</text>
<line x1="550" y1="160" x2="520" y2="186" stroke="#9aa5a0"/>
<rect x="510" y="186" width="20" height="26" fill="#ffffff" stroke="#1d2a25"/>
<line x1="550" y1="160" x2="550" y2="186" stroke="#9aa5a0"/>
<rect x="540" y="186" width="20" height="26" fill="#ffffff" stroke="#1d2a25"/>
<line x1="550" y1="160" x2="580" y2="186" stroke="#9aa5a0"/>
<rect x="570" y="186" width="20" height="26" fill="#ffffff" stroke="#1d2a25"/>
<polyline points="70,160 70,130 160,62 520,62 550,130" fill="none" stroke="none"/>
<line x1="70" y1="130" x2="280" y2="62" stroke="#2f8f5b" stroke-width="3"/>
<line x1="280" y1="62" x2="550" y2="130" stroke="#2f8f5b" stroke-width="3"/>
<text x="320" y="236" text-anchor="middle" font-size="13" fill="#1d2a25">每台叶交换机连到每台脊交换机：任意两台服务器之间只隔 3 跳，</text>
<text x="320" y="254" text-anchor="middle" font-size="13" fill="#1d2a25">而且有 4 条路可选（绿色是其中一条）</text>
<text x="20" y="22" font-size="13" fill="#1d2a25">小方块：服务器</text>
</svg>

AI 集群的网络要求更高。同一台机器、同一个机柜里的显卡之间，有专用的高速互连，每块显卡每秒能交换上 TB 的数据；跨机柜再走一套专门的高速网络，每块显卡配一张每秒几百吉比特的网卡。

## 为什么大模型需要数据中心

**装得下。**一个 1 万亿参数的模型，每个参数用 BF16 存 2 字节，光权重就要 2 TB；训练时还要存梯度和优化器的状态，总共要好几倍。一块显卡的显存只有几十到两百 GB 左右，光是“放得下”就要上百块显卡。

**算得完。**上一课估算过，训练一个大模型要 10^23 次以上的运算，最大的模型还要再多一两个数量级。2024 年发布的一个 4050 亿参数的开源模型，用了约 1.6 万块显卡，训练了约两个月。

**连得紧。**训练时每一步都要在所有显卡之间汇总一次计算结果，然后才能走下一步。网络慢一点，几万块显卡就一起干等。第三十五课的“部分失效”在这里天天发生：几万块显卡，每隔几个小时就可能坏一块，所以训练程序要定期把进度存盘，出了故障就从最近的存档接着训练。

模型训练好以后，要同时回答成百上千万人的提问，同样需要成千上万块显卡日夜运行。

## 常见错误

- 以为 PUE 衡量的是计算效率：它只说明电有多少用在了 IT 设备上，不管这些设备算得快不快。
- 以为显卡数量翻倍，训练速度就翻倍：通信和等待会吃掉一部分，第十九课的阿姆达尔定律在这里同样适用。
- 以为“云”是虚的：它是实实在在的厂房、电线、水管和成千上万台机器。

### 自测

1. IT 设备用电 80 兆瓦，PUE 为 1.15，总用电是多少？额外的用电是多少？
2. 一个 120 千瓦的 AI 机柜满载运行一天，用电多少度？
3. 一个 5000 亿参数的模型，权重用 BF16 存要多少字节？用显存 80 GB 的显卡，至少要几块才放得下？

答案：1. `80 × 1.15 = 92` 兆瓦，额外 12 兆瓦。2. `120 × 24 = 2880` 度（千瓦时）。3. `5 × 10^11 × 2 = 10^12` 字节，即 1 TB；`1000 ÷ 80 = 12.5`，至少 13 块。""",
        "芯片制造的极限": """## 在指甲盖上建一座城市

一块指甲盖大小的处理器芯片上，有几百亿个晶体管，连接它们的铜线一层叠一层，有十几层。最细的结构只有十几到几十个原子那么宽。人类怎样造出这样的东西？又快要碰到哪些极限？

## 芯片是怎样造出来的

1. **晶圆**：把沙子里的硅提纯到 99.999999999%（11 个 9），拉成一整块单晶硅棒，切成直径 300 毫米、比纸还薄的圆片，叫晶圆。
2. **一层层地做**：在晶圆上反复进行同一套动作，见下面的列表。最底层做出晶体管，上面再做十几层铜导线。前后上千道工序，在比手术室还干净的无尘车间里要做两三个月。
3. **切割、测试、封装**：一片晶圆上有几十到几百颗芯片，切开后逐个测试，好的装进外壳，接上引脚。

第 2 步里反复进行的那套动作：

- 铺一层薄膜（绝缘层、金属层等）；
- 涂上一层对光敏感的**光刻胶**；
- 用光把电路图案“印”到光刻胶上，这一步叫**光刻**；
- 洗掉被光照过的部分（显影），露出下面的薄膜；
- 用化学气体把露出来的薄膜**刻蚀**掉，图案就转移到了薄膜上；
- 去掉剩下的光刻胶，再做下一层。

<svg viewBox="0 0 640 250" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<text x="85" y="24" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">① 涂光刻胶</text>
<rect x="15" y="170" width="140" height="34" fill="#d8dcd9" stroke="#1d2a25"/>
<rect x="15" y="152" width="140" height="18" fill="#e3edf9" stroke="#1d2a25"/>
<rect x="15" y="134" width="140" height="18" fill="#fbf0dd" stroke="#1d2a25"/>
<text x="242" y="24" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">② 透过掩模曝光</text>
<rect x="172" y="170" width="140" height="34" fill="#d8dcd9" stroke="#1d2a25"/>
<rect x="172" y="152" width="140" height="18" fill="#e3edf9" stroke="#1d2a25"/>
<rect x="172" y="134" width="140" height="18" fill="#fbf0dd" stroke="#1d2a25"/>
<rect x="172" y="70" width="140" height="10" fill="#1d2a25"/>
<rect x="222" y="70" width="40" height="10" fill="#ffffff" stroke="#1d2a25"/>
<line x1="227.0" y1="40" x2="227.0" y2="132" stroke="#d0453a" stroke-width="1.5" stroke-dasharray="4,3"/>
<line x1="234.5" y1="40" x2="234.5" y2="132" stroke="#d0453a" stroke-width="1.5" stroke-dasharray="4,3"/>
<line x1="242.0" y1="40" x2="242.0" y2="132" stroke="#d0453a" stroke-width="1.5" stroke-dasharray="4,3"/>
<line x1="249.5" y1="40" x2="249.5" y2="132" stroke="#d0453a" stroke-width="1.5" stroke-dasharray="4,3"/>
<line x1="257.0" y1="40" x2="257.0" y2="132" stroke="#d0453a" stroke-width="1.5" stroke-dasharray="4,3"/>
<rect x="222" y="134" width="40" height="18" fill="#f3c8c2" stroke="#1d2a25"/>
<text x="312" y="64" text-anchor="end" font-size="13" fill="#1d2a25">掩模</text>
<text x="399" y="24" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">③ 显影</text>
<rect x="329" y="170" width="140" height="34" fill="#d8dcd9" stroke="#1d2a25"/>
<rect x="329" y="152" width="140" height="18" fill="#e3edf9" stroke="#1d2a25"/>
<rect x="329" y="134" width="50" height="18" fill="#fbf0dd" stroke="#1d2a25"/>
<rect x="419" y="134" width="50" height="18" fill="#fbf0dd" stroke="#1d2a25"/>
<text x="556" y="24" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">④ 刻蚀、去胶</text>
<rect x="486" y="170" width="140" height="34" fill="#d8dcd9" stroke="#1d2a25"/>
<rect x="486" y="152" width="50" height="18" fill="#e3edf9" stroke="#1d2a25"/>
<rect x="576" y="152" width="50" height="18" fill="#e3edf9" stroke="#1d2a25"/>
<text x="15" y="224" font-size="13" fill="#1d2a25">橙：光刻胶　蓝：要加工的薄膜　灰：晶圆</text>
<text x="15" y="244" font-size="13" fill="#5a6660">一层图案做完，再铺下一层薄膜，重复几十次</text>
</svg>

## 光刻：最难的一步

光刻像用幻灯机投影：光穿过（或反射自）刻着电路图案的**掩模**，经过透镜缩小 4 倍，照到晶圆上。能印出多细的线，大致由下式决定：

`最小半间距 ≈ k1 × λ ÷ NA`

- λ：光的波长，越短越好；
- NA：数值孔径，镜头收光的角度大小，越大越好；
- k1：与工艺水平有关的系数，物理上不能小于 0.25。

多年来主力是波长 193 纳米的深紫外光，在镜头和晶圆之间灌上一层水，NA 可以做到 1.35。取 k1 = 0.3，最细约 `0.3 × 193 ÷ 1.35 ≈ 43` 纳米。要印更细的图案，只能把一层图案拆成两到四次曝光，成本和出错的机会都成倍增加。

于是有了**极紫外光刻**（EUV），波长只有 13.5 纳米。造它极其困难：

- 极紫外光会被空气和所有玻璃吸收，所以整台机器内部是**真空**，而且不能用透镜，只能用镜子；每面镜子由几十层钼和硅交替镀成，也只能反射约七成的光，经过十来面镜子，到达晶圆的光只剩几个百分点；
- 光源是每秒几万滴的锡液滴，每一滴被高功率激光击中，变成几十万度的等离子体，发出极紫外光。

一台 EUV 光刻机有公共汽车那么大，售价一亿多欧元，全世界只有荷兰的一家公司能造。下面的例题会算一算 EUV 光刻机能印出多细的线。

## “3 纳米”到底是什么

今天说的 7 纳米、5 纳米、3 纳米，**已经不是芯片上任何一个真实的尺寸**，而是一代代工艺的名称。所谓 3 纳米工艺，晶体管栅极之间的间距约 50 纳米，最密的金属线间距约 20 多纳米。真正有意义的是**密度**：最先进的工艺每平方毫米能放上亿到两亿多个晶体管。

晶体管的形状也在变：早年是平躺的**平面晶体管**；2011 年前后变成竖起来的“鳍”（FinFET），让栅极从三面包住沟道，更好地控制电流；最新的是**环绕栅极**，沟道变成几片叠起来的纳米薄片，栅极从四面包住。

## 摩尔定律放缓

1965 年，戈登·摩尔观察到芯片上的晶体管数量大约每年翻一番，后来修正为约每两年翻一番，这就是**摩尔定律**。它是一个经验规律，也是整个行业为自己定下的目标，几十年里大致应验。

但现在每一代工艺都来得更慢、更贵：一座先进工厂要投资两百亿美元以上；尺寸接近原子级，电子会直接“隧穿”过本该绝缘的薄层，造成漏电；导线越细电阻越大，信号反而变慢；第十九课说过，主频早就不再提高了。

## 摩尔定律之后，性能从哪里来

- **新结构**：环绕栅极之后，还有把 N 型和 P 型晶体管上下叠起来的方案；把供电线挪到晶圆**背面**，正面只走信号线。
- **三维堆叠**：把缓存芯片直接叠在处理器上；把多层内存芯片叠起来、用穿透硅片的通孔相连，做成高带宽显存（HBM），紧贴在显卡芯片旁边。
- **芯粒**：不再造一整块巨大的芯片，而是造几块小芯片，在封装里拼起来。小芯片的**良率**高得多：制造中总有随机缺陷，落在哪块芯片上，哪块就报废。按一个简化的模型，良率约为 `e^(-面积 × 缺陷密度)`，缺陷密度 0.1 个每平方厘米时，8 平方厘米的大芯片良率约 45%，2 平方厘米的小芯片约 82%。各块芯粒还能用各自最合适的工艺。
- **专用加速器**：像第三十六课的 AI 芯片，为一类任务定制，每瓦的性能高出很多。

<svg viewBox="0 0 640 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<text x="160" y="24" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">大芯片：每片 9 块</text>
<circle cx="160" cy="160" r="120" fill="#eeeeee" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="71.0" y="71.0" width="58.0" height="58.0" fill="#f3c8c2" stroke="#1d2a25" stroke-width="0.8"/>
<rect x="71.0" y="131.0" width="58.0" height="58.0" fill="#f3c8c2" stroke="#1d2a25" stroke-width="0.8"/>
<rect x="71.0" y="191.0" width="58.0" height="58.0" fill="#e3f1e8" stroke="#1d2a25" stroke-width="0.8"/>
<rect x="131.0" y="71.0" width="58.0" height="58.0" fill="#e3f1e8" stroke="#1d2a25" stroke-width="0.8"/>
<rect x="131.0" y="131.0" width="58.0" height="58.0" fill="#f3c8c2" stroke="#1d2a25" stroke-width="0.8"/>
<rect x="131.0" y="191.0" width="58.0" height="58.0" fill="#f3c8c2" stroke="#1d2a25" stroke-width="0.8"/>
<rect x="191.0" y="71.0" width="58.0" height="58.0" fill="#f3c8c2" stroke="#1d2a25" stroke-width="0.8"/>
<rect x="191.0" y="131.0" width="58.0" height="58.0" fill="#f3c8c2" stroke="#1d2a25" stroke-width="0.8"/>
<rect x="191.0" y="191.0" width="58.0" height="58.0" fill="#f3c8c2" stroke="#1d2a25" stroke-width="0.8"/>
<circle cx="100" cy="110" r="4" fill="#d0453a"/>
<circle cx="200" cy="90" r="4" fill="#d0453a"/>
<circle cx="235" cy="180" r="4" fill="#d0453a"/>
<circle cx="130" cy="220" r="4" fill="#d0453a"/>
<circle cx="170" cy="170" r="4" fill="#d0453a"/>
<circle cx="75" cy="175" r="4" fill="#d0453a"/>
<circle cx="215" cy="235" r="4" fill="#d0453a"/>
<circle cx="105" cy="65" r="4" fill="#d0453a"/>
<text x="160" y="296" text-anchor="middle" font-size="13" fill="#d0453a">好的 2 块，坏的 7 块</text>
<text x="480" y="24" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">小芯粒：每片 36 块</text>
<circle cx="480" cy="160" r="120" fill="#eeeeee" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="391.0" y="71.0" width="28.0" height="28.0" fill="#e3f1e8" stroke="#1d2a25" stroke-width="0.8"/>
<rect x="391.0" y="101.0" width="28.0" height="28.0" fill="#e3f1e8" stroke="#1d2a25" stroke-width="0.8"/>
<rect x="391.0" y="131.0" width="28.0" height="28.0" fill="#e3f1e8" stroke="#1d2a25" stroke-width="0.8"/>
<rect x="391.0" y="161.0" width="28.0" height="28.0" fill="#f3c8c2" stroke="#1d2a25" stroke-width="0.8"/>
<rect x="391.0" y="191.0" width="28.0" height="28.0" fill="#e3f1e8" stroke="#1d2a25" stroke-width="0.8"/>
<rect x="391.0" y="221.0" width="28.0" height="28.0" fill="#e3f1e8" stroke="#1d2a25" stroke-width="0.8"/>
<rect x="421.0" y="71.0" width="28.0" height="28.0" fill="#e3f1e8" stroke="#1d2a25" stroke-width="0.8"/>
<rect x="421.0" y="101.0" width="28.0" height="28.0" fill="#f3c8c2" stroke="#1d2a25" stroke-width="0.8"/>
<rect x="421.0" y="131.0" width="28.0" height="28.0" fill="#e3f1e8" stroke="#1d2a25" stroke-width="0.8"/>
<rect x="421.0" y="161.0" width="28.0" height="28.0" fill="#e3f1e8" stroke="#1d2a25" stroke-width="0.8"/>
<rect x="421.0" y="191.0" width="28.0" height="28.0" fill="#e3f1e8" stroke="#1d2a25" stroke-width="0.8"/>
<rect x="421.0" y="221.0" width="28.0" height="28.0" fill="#e3f1e8" stroke="#1d2a25" stroke-width="0.8"/>
<rect x="451.0" y="71.0" width="28.0" height="28.0" fill="#e3f1e8" stroke="#1d2a25" stroke-width="0.8"/>
<rect x="451.0" y="101.0" width="28.0" height="28.0" fill="#e3f1e8" stroke="#1d2a25" stroke-width="0.8"/>
<rect x="451.0" y="131.0" width="28.0" height="28.0" fill="#e3f1e8" stroke="#1d2a25" stroke-width="0.8"/>
<rect x="451.0" y="161.0" width="28.0" height="28.0" fill="#e3f1e8" stroke="#1d2a25" stroke-width="0.8"/>
<rect x="451.0" y="191.0" width="28.0" height="28.0" fill="#e3f1e8" stroke="#1d2a25" stroke-width="0.8"/>
<rect x="451.0" y="221.0" width="28.0" height="28.0" fill="#f3c8c2" stroke="#1d2a25" stroke-width="0.8"/>
<rect x="481.0" y="71.0" width="28.0" height="28.0" fill="#e3f1e8" stroke="#1d2a25" stroke-width="0.8"/>
<rect x="481.0" y="101.0" width="28.0" height="28.0" fill="#e3f1e8" stroke="#1d2a25" stroke-width="0.8"/>
<rect x="481.0" y="131.0" width="28.0" height="28.0" fill="#e3f1e8" stroke="#1d2a25" stroke-width="0.8"/>
<rect x="481.0" y="161.0" width="28.0" height="28.0" fill="#f3c8c2" stroke="#1d2a25" stroke-width="0.8"/>
<rect x="481.0" y="191.0" width="28.0" height="28.0" fill="#e3f1e8" stroke="#1d2a25" stroke-width="0.8"/>
<rect x="481.0" y="221.0" width="28.0" height="28.0" fill="#e3f1e8" stroke="#1d2a25" stroke-width="0.8"/>
<rect x="511.0" y="71.0" width="28.0" height="28.0" fill="#f3c8c2" stroke="#1d2a25" stroke-width="0.8"/>
<rect x="511.0" y="101.0" width="28.0" height="28.0" fill="#e3f1e8" stroke="#1d2a25" stroke-width="0.8"/>
<rect x="511.0" y="131.0" width="28.0" height="28.0" fill="#e3f1e8" stroke="#1d2a25" stroke-width="0.8"/>
<rect x="511.0" y="161.0" width="28.0" height="28.0" fill="#e3f1e8" stroke="#1d2a25" stroke-width="0.8"/>
<rect x="511.0" y="191.0" width="28.0" height="28.0" fill="#e3f1e8" stroke="#1d2a25" stroke-width="0.8"/>
<rect x="511.0" y="221.0" width="28.0" height="28.0" fill="#f3c8c2" stroke="#1d2a25" stroke-width="0.8"/>
<rect x="541.0" y="71.0" width="28.0" height="28.0" fill="#e3f1e8" stroke="#1d2a25" stroke-width="0.8"/>
<rect x="541.0" y="101.0" width="28.0" height="28.0" fill="#e3f1e8" stroke="#1d2a25" stroke-width="0.8"/>
<rect x="541.0" y="131.0" width="28.0" height="28.0" fill="#e3f1e8" stroke="#1d2a25" stroke-width="0.8"/>
<rect x="541.0" y="161.0" width="28.0" height="28.0" fill="#f3c8c2" stroke="#1d2a25" stroke-width="0.8"/>
<rect x="541.0" y="191.0" width="28.0" height="28.0" fill="#e3f1e8" stroke="#1d2a25" stroke-width="0.8"/>
<rect x="541.0" y="221.0" width="28.0" height="28.0" fill="#e3f1e8" stroke="#1d2a25" stroke-width="0.8"/>
<circle cx="420" cy="110" r="4" fill="#d0453a"/>
<circle cx="520" cy="90" r="4" fill="#d0453a"/>
<circle cx="555" cy="180" r="4" fill="#d0453a"/>
<circle cx="450" cy="220" r="4" fill="#d0453a"/>
<circle cx="490" cy="170" r="4" fill="#d0453a"/>
<circle cx="395" cy="175" r="4" fill="#d0453a"/>
<circle cx="535" cy="235" r="4" fill="#d0453a"/>
<circle cx="425" cy="65" r="4" fill="#d0453a"/>
<text x="480" y="296" text-anchor="middle" font-size="13" fill="#2f8f5b">好的 29 块，坏的 7 块</text>
</svg>

## 常见错误

- 以为“3 纳米”就是晶体管只有 3 纳米大：它只是工艺代的名字。
- 以为摩尔定律是物理定律：它是经验规律，现在已经明显放缓。
- 以为尺寸越小一定越快：导线变细后电阻变大，连线反而成了瓶颈。

### 自测

1. 波长 193 纳米、NA = 1.35，取理论极限 k1 = 0.25，最细能印多细？
2. 缺陷密度 0.2 个每平方厘米，一块 5 平方厘米的芯片良率约多少？
3. 为什么要把一块大芯片拆成几块小芯粒？

答案：1. `0.25 × 193 ÷ 1.35 ≈ 36` 纳米。2. `e^(-1) ≈ 37%`。3. 小芯片良率高，坏一块只扔一小块；而且不同部分可以用不同的工艺制造。""",
        "量子计算": """## 一枚旋转的硬币

普通计算机的一位，像一枚放在桌上的硬币：不是正面（0）就是反面（1）。**量子比特**有点像一枚还在旋转的硬币：在你看它之前，它不是确定的 0 或 1，而是两者按一定比例的“叠加”；一旦去看（**测量**），它就随机地落成 0 或 1。

这个比喻只能帮你起步。准确地说，一个量子比特的状态由两个数描述，记作 `α|0> + β|1>`，α 和 β 叫**振幅**，可以是负数甚至复数，并且 `|α|^2 + |β|^2 = 1`。测量时，得到 0 的概率是 `|α|^2`，得到 1 的概率是 `|β|^2`；测量之后，叠加就消失了，它变成了刚测出的那个值。

<svg viewBox="0 0 640 250" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c39k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<text x="130" y="24" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">普通的位：确定的 0 或 1</text>
<text x="450" y="24" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">量子比特：两个振幅</text>
<circle cx="80" cy="100" r="34" fill="#e3edf9" stroke="#1d2a25" stroke-width="2"/>
<text x="80" y="108" text-anchor="middle" font-size="22" font-weight="bold" fill="#1d2a25">0</text>
<text x="130" y="108" text-anchor="middle" font-size="14" fill="#1d2a25">或</text>
<circle cx="180" cy="100" r="34" fill="#fbf0dd" stroke="#1d2a25" stroke-width="2"/>
<text x="180" y="108" text-anchor="middle" font-size="22" font-weight="bold" fill="#1d2a25">1</text>
<text x="130" y="170" text-anchor="middle" font-size="13" fill="#1d2a25">读多少次，都是同一个值</text>
<line x1="330" y1="150" x2="560" y2="150" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="360" y="90.0" width="50" height="60.0" fill="#3a7bd5" fill-opacity="0.6"/>
<text x="385" y="170" text-anchor="middle" font-size="13" fill="#1d2a25">α（对应 0）</text>
<rect x="460" y="70.0" width="50" height="80.0" fill="#d08a1d" fill-opacity="0.6"/>
<text x="485" y="170" text-anchor="middle" font-size="13" fill="#1d2a25">β（对应 1）</text>
<text x="385" y="84" text-anchor="middle" font-size="13" fill="#1d2a25">0.6</text>
<text x="485" y="64" text-anchor="middle" font-size="13" fill="#1d2a25">0.8</text>
<text x="450" y="200" text-anchor="middle" font-size="13" fill="#d0453a">测量：0.6^2 = 36% 得 0，0.8^2 = 64% 得 1</text>
<text x="450" y="222" text-anchor="middle" font-size="13" fill="#5a6660">测完后它就变成了测出的那个值</text>
</svg>

## 叠加：2 的 n 次方个振幅

n 个量子比特的状态，要用 `2^n` 个振幅来描述，每一种 0、1 组合各有一个振幅。3 个量子比特有 8 个振幅；300 个量子比特有 `2^300` 个，约 `2 × 10^90`，比可观测宇宙里的原子还多。这就是普通计算机难以模拟量子计算机的原因。

但这些振幅**读不出来**。测量 n 个量子比特，只能得到 n 位普通的 0 和 1，其余的信息全没了。所以“量子计算机同时尝试所有答案”的说法是误导：如果只是把所有答案叠加起来再测量，你只会随机得到其中一个，和瞎猜一样。

## 干涉：量子算法真正的诀窍

量子算法的关键是**干涉**。振幅可正可负，像水波一样：通向同一个结果的几条路，振幅同号就相加变强，异号就相互抵消。好的量子算法精心安排每一步，让通向错误答案的振幅互相抵消，让正确答案的振幅叠加放大，最后测量时就大概率得到正确答案。

最简单的例子是**阿达马门**（H 门），它对量子比特的作用是：

- `|0>` 变成 `(|0> + |1>) ÷ sqrt(2)`；
- `|1>` 变成 `(|0> - |1>) ÷ sqrt(2)`。

对 `|0>` 做一次 H，测量得到 0 和 1 的概率各 50%，看起来完全随机。可是如果连做**两次** H 再测量，结果**一定是 0**：通向 1 的两条路，振幅一正一负，正好抵消了。

<svg viewBox="0 0 640 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c39g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#2f8f5b"/></marker><marker id="c39r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d0453a"/></marker></defs>
<rect x="30" y="132" width="80" height="36" rx="18" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.8"/>
<text x="70" y="156" text-anchor="middle" font-size="14" font-weight="bold" fill="#1d2a25">|0&gt;</text>
<rect x="230" y="62" width="80" height="36" rx="18" fill="#ffffff" stroke="#1d2a25" stroke-width="1.8"/>
<text x="270" y="86" text-anchor="middle" font-size="14" font-weight="bold" fill="#1d2a25">|0&gt;</text>
<rect x="230" y="202" width="80" height="36" rx="18" fill="#ffffff" stroke="#1d2a25" stroke-width="1.8"/>
<text x="270" y="226" text-anchor="middle" font-size="14" font-weight="bold" fill="#1d2a25">|1&gt;</text>
<rect x="480" y="42" width="80" height="36" rx="18" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1.8"/>
<text x="520" y="66" text-anchor="middle" font-size="14" font-weight="bold" fill="#1d2a25">|0&gt;</text>
<rect x="480" y="222" width="80" height="36" rx="18" fill="#fbe9e6" stroke="#1d2a25" stroke-width="1.8"/>
<text x="520" y="246" text-anchor="middle" font-size="14" font-weight="bold" fill="#1d2a25">|1&gt;</text>
<line x1="110" y1="140" x2="228" y2="88" stroke="#2f8f5b" stroke-width="2.2" marker-end="url(#c39g)"/>
<line x1="110" y1="160" x2="228" y2="212" stroke="#2f8f5b" stroke-width="2.2" marker-end="url(#c39g)"/>
<text x="150" y="100" font-size="16" font-weight="bold" fill="#2f8f5b">+</text>
<text x="150" y="208" font-size="16" font-weight="bold" fill="#2f8f5b">+</text>
<line x1="312" y1="74" x2="478" y2="60" stroke="#2f8f5b" stroke-width="2.2" marker-end="url(#c39g)"/>
<line x1="312" y1="90" x2="478" y2="230" stroke="#2f8f5b" stroke-width="2.2" marker-end="url(#c39g)"/>
<line x1="312" y1="210" x2="478" y2="72" stroke="#2f8f5b" stroke-width="2.2" marker-end="url(#c39g)"/>
<line x1="312" y1="228" x2="478" y2="246" stroke="#d0453a" stroke-width="2.2" stroke-dasharray="6,4" marker-end="url(#c39r)"/>
<text x="390" y="58" font-size="16" font-weight="bold" fill="#2f8f5b">+</text>
<text x="350" y="112" font-size="16" font-weight="bold" fill="#2f8f5b">+</text>
<text x="350" y="196" font-size="16" font-weight="bold" fill="#2f8f5b">+</text>
<text x="390" y="256" font-size="18" font-weight="bold" fill="#d0453a">−</text>
<text x="70" y="200" text-anchor="middle" font-size="13" fill="#1d2a25">开始</text>
<text x="270" y="130" text-anchor="middle" font-size="13" fill="#1d2a25">第一次 H 后</text>
<text x="270" y="160" text-anchor="middle" font-size="13" fill="#1d2a25">各 50%</text>
<text x="632" y="34" text-anchor="end" font-size="13" fill="#2f8f5b">两路同号：加强</text>
<text x="568" y="283" text-anchor="end" font-size="13" fill="#d0453a">一正一负：抵消，概率 0</text>
<text x="520" y="106" text-anchor="middle" font-size="13" font-weight="bold" fill="#2f8f5b">概率 100%</text>
<text x="170" y="24" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">第一次 H</text>
<text x="390" y="24" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">第二次 H</text>
</svg>

量子比特之间还能**纠缠**：两个量子比特的状态是 `(|00> + |11>) ÷ sqrt(2)` 时，单独看每一个都是随机的，但测出一个是 0，另一个必定也是 0。纠缠是量子算法的重要资源，但不能用来超光速传递信息。

## 它能加速哪类问题

- **分解大数**：肖尔算法能比已知的经典方法快出指数级。第三十四课的 RSA 等公钥算法，安全性正是建立在这类难题上。为此，各国已经制定了**抗量子密码**标准，浏览器和操作系统正在逐步换用。
- **模拟分子和材料**：自然界本身是量子的，用量子计算机来模拟化学反应、新材料、药物分子，是最早、也最被看好的用途。
- **无结构搜索**：格罗弗算法只能把 N 次尝试减少到约 `sqrt(N)` 次，是平方级的加速，没有那么惊人。
- **优化、机器学习**等：是否有实用的加速，目前仍有争议。

## 它不能做什么

- 它不是一台“更快的通用电脑”。写文档、上网、看视频、绝大多数日常计算，它都帮不上忙，单步操作反而比普通计算机慢得多。
- 一般认为，它也不能高效解决所有难题，比如各种排班、路线规划之类的组合优化问题，大多仍然很难。
- 它会作为一种**加速器**，挂在普通计算机旁边，由普通计算机来控制和处理结果，而不是取代普通计算机。

## 目前的实际水平

- **硬件路线**：超导电路（谷歌、IBM、中国的“祖冲之号”）、离子阱、中性原子、光子（中国的“九章”）等。超导量子芯片要冷却到约 0.01 开尔文，比宇宙空间还冷。
- **规模**：单台机器有几十到上千个物理量子比特。
- **噪声**：量子态极其脆弱，一点热、一点电磁干扰就会破坏它。两个量子比特之间的操作，出错率通常在千分之一到百分之一之间，所以一个程序只能执行有限的步数，否则错误就淹没了结果。
- **纠错**：用许多个物理量子比特合起来编码一个更可靠的“逻辑量子比特”，往往要几百到上千个物理比特才能换一个逻辑比特。近几年的实验首次表明，编码规模越大，逻辑错误率越低，这是重要的一步，但离大规模实用还很远。
- **“量子优越性”**的演示已经出现：在专门设计的任务上，量子计算机几分钟算完的东西，普通超级计算机要算很久。但这些任务本身没有实际用处。

按目前的估计，破解今天常用的 2048 位 RSA，需要约一百万个高质量的物理量子比特连续运行约一周，远超现有机器。大多数专家认为，能解决实际问题的容错量子计算机，还要好几年甚至更久。

## 常见错误

- “量子计算机同时尝试所有答案”：测量只给出一个结果，加速靠的是干涉。
- “量子计算机将取代电脑和手机”：它只对少数特定问题有优势。
- “只看量子比特的个数”：比特的质量、出错率和能连续操作的步数同样重要。

### 自测

1. 4 个量子比特的状态要用多少个振幅描述？测量一次能得到多少位信息？
2. 对 `|0>` 连续做两次 H 门再测量，会得到什么？
3. 量子计算机对哪两类问题被认为有巨大的加速？

答案：1. `2^4 = 16` 个振幅；只能得到 4 位。2. 一定得到 0，通向 1 的两条路振幅相反，互相抵消。3. 分解大数（会威胁 RSA 等公钥密码）和模拟分子、材料等量子系统。""",
        "动手：从与非门搭出一台计算机": """## 从一个与非门出发

这门课从“0 和 1”讲起，一路走过晶体管、逻辑门、加法器、存储器、处理器、编译器、操作系统和网络。最后一课，我们亲手把前半程走一遍：**在仿真软件里，只用与非门，搭出一台能运行自己程序的计算机**。

这条路有一门著名的公开课专门走过，叫《计算机系统要素》，人们常称它“从与非门到俄罗斯方块”。下面按它的思路，给出一份路线图。每一站只用上一站做好的零件，一旦做好、测试通过，就把它当成一个“黑盒子”，不必再想里面的门。

<svg viewBox="0 0 640 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c40k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="20" y="280" width="220" height="30" rx="5" fill="#d8dcd9" stroke="#1d2a25" stroke-width="1.5"/>
<text x="130" y="300" text-anchor="middle" font-size="13" fill="#1d2a25">与非门</text>
<text x="248" y="300" font-size="13" fill="#5a6660">第六课</text>
<rect x="64" y="244" width="220" height="30" rx="5" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.5"/>
<text x="174" y="264" text-anchor="middle" font-size="13" fill="#1d2a25">非、与、或、异或、选择器</text>
<text x="292" y="264" font-size="13" fill="#5a6660">第七、九课</text>
<rect x="108" y="208" width="220" height="30" rx="5" fill="#e3edf9" stroke="#1d2a25" stroke-width="1.5"/>
<text x="218" y="228" text-anchor="middle" font-size="13" fill="#1d2a25">加法器、运算器</text>
<text x="336" y="228" font-size="13" fill="#5a6660">第八、九课</text>
<rect x="152" y="172" width="220" height="30" rx="5" fill="#fbf0dd" stroke="#1d2a25" stroke-width="1.5"/>
<text x="262" y="192" text-anchor="middle" font-size="13" fill="#1d2a25">寄存器、内存、程序计数器</text>
<text x="380" y="192" font-size="13" fill="#5a6660">第十到十三课</text>
<rect x="196" y="136" width="220" height="30" rx="5" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1.5"/>
<text x="306" y="156" text-anchor="middle" font-size="13" fill="#1d2a25">处理器</text>
<text x="424" y="156" font-size="13" fill="#5a6660">第十四到十六课</text>
<rect x="240" y="100" width="220" height="30" rx="5" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1.5"/>
<text x="350" y="120" text-anchor="middle" font-size="13" fill="#1d2a25">整台计算机</text>
<rect x="284" y="64" width="220" height="30" rx="5" fill="#f3e3f3" stroke="#1d2a25" stroke-width="1.5"/>
<text x="394" y="84" text-anchor="middle" font-size="13" fill="#1d2a25">汇编器（Python）</text>
<text x="512" y="84" font-size="13" fill="#5a6660">第十五、二十一课</text>
<rect x="328" y="28" width="220" height="30" rx="5" fill="#fbe9e6" stroke="#1d2a25" stroke-width="1.5"/>
<text x="438" y="48" text-anchor="middle" font-size="13" fill="#1d2a25">你自己的程序</text>
<text x="20" y="30" font-size="13" font-weight="bold" fill="#1d2a25">每一层只用下面一层做好的零件</text>
</svg>

## 准备工具

- **图形化的电路仿真器**：如开源的 Logisim Evolution、Digital，用鼠标拖放门和连线，能单步运行、看每根线的值；
- **硬件描述语言加仿真器**：那门课提供的工具用简单的文本描述每个芯片由哪些零件组成，并附有测试文件，一键比对你的电路和正确答案；
- 网上也有闯关式的网页游戏，从与非门一关关搭到处理器。

规则只有一条：**最基本的零件只有与非门**，外加一个现成的 D 触发器（也可以按第十课的方法自己用与非门搭）。

## 第一站：逻辑门和运算器

1. 用与非门搭出非、与、或、异或，再搭 2 选 1 选择器和它的反面“分配器”（第七、九课）；
2. 把它们并排 16 份，做出 16 位版本，一次处理一个 16 位的数；
3. 半加器、全加器，串成 16 位加法器（第八课）；再做一个“加 1 器”；
4. 运算器：用几个控制位决定“把 x 清零吗、取反吗”“做加法还是与运算”“结果取反吗”，组合出加、减、与、或、取反等十几种运算，并输出“结果为零”“结果为负”两个标志（第九课）。

每做完一个，都用仿真器把真值表从头到尾测一遍，再往上走。下面的例题会数一数一个 16 位加法器要用多少个与非门。

## 第二站：存储器

1. **1 位寄存器**：D 触发器前面加一个 2 选 1 选择器，由“写入”信号决定存新值还是保持（第十一课）；
2. **16 位寄存器**：16 个并排，共用时钟和写入信号；
3. **内存**：8 个寄存器加一个 3 线-8 线译码器（决定写哪个）和一个 8 选 1 选择器（决定读哪个），就是 8 个字的内存；8 块这样的内存再组成 64 个字……一层层叠到 16K 个字（第十三课）；
4. **程序计数器**：能加 1、能被直接设成某个地址、能清零的寄存器。

## 第三站：处理器和整台计算机

那门课用的是一台 16 位的 **Hack 计算机**，指令集小到只有两种指令：

- **A 指令** `@数`：把一个数放进 A 寄存器，常用作地址。编码为最高位 0，后面 15 位是这个数；
- **C 指令** `目的=计算;跳转`：用运算器对 D 寄存器、A 寄存器或内存 `M`（地址为 A 的那个字）做一次计算，结果存进目的地，并按条件跳转。编码为 `111` 开头，后面依次是 7 位计算码、3 位目的地、3 位跳转条件。

处理器内部就是第十六课的数据通路：A、D 两个寄存器，一个运算器，一个程序计数器，再加几个选择器。控制信号**直接取自指令的各个位**，例如目的地的 3 位分别控制“写 A”“写 D”“写内存”。把处理器、存放程序的只读存储器、数据内存连起来，就是一台完整的计算机。屏幕和键盘也映射到内存的固定地址上（第二十八课的内存映射）。

<svg viewBox="0 0 640 280" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c40k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="20" y="70" width="150" height="110" rx="6" fill="#f3e3f3" stroke="#1d2a25" stroke-width="2"/>
<text x="95" y="110" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">只读存储器</text>
<text x="95" y="130" text-anchor="middle" font-size="13" fill="#1d2a25">存放程序</text>
<text x="95" y="150" text-anchor="middle" font-size="13" fill="#1d2a25">（汇编器的输出）</text>
<rect x="240" y="50" width="170" height="150" rx="6" fill="#e3f1e8" stroke="#1d2a25" stroke-width="2"/>
<text x="325" y="100" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">处理器</text>
<text x="325" y="120" text-anchor="middle" font-size="13" fill="#1d2a25">A、D 寄存器</text>
<text x="325" y="140" text-anchor="middle" font-size="13" fill="#1d2a25">运算器</text>
<text x="325" y="160" text-anchor="middle" font-size="13" fill="#1d2a25">程序计数器 PC</text>
<rect x="480" y="50" width="140" height="150" rx="6" fill="#fbf0dd" stroke="#1d2a25" stroke-width="2"/>
<text x="550" y="100" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d2a25">数据内存</text>
<text x="550" y="120" text-anchor="middle" font-size="13" fill="#1d2a25">地址 0 起：R0…</text>
<text x="550" y="140" text-anchor="middle" font-size="13" fill="#1d2a25">16384 起：屏幕</text>
<text x="550" y="160" text-anchor="middle" font-size="13" fill="#1d2a25">24576：键盘</text>
<line x1="170" y1="110" x2="238" y2="110" stroke="#1d2a25" stroke-width="2" marker-end="url(#c40k)"/>
<text x="204" y="100" text-anchor="middle" font-size="13" fill="#1d2a25">指令</text>
<line x1="238" y1="150" x2="172" y2="150" stroke="#1d2a25" stroke-width="2" marker-end="url(#c40k)"/>
<text x="204" y="170" text-anchor="middle" font-size="13" fill="#1d2a25">PC</text>
<line x1="410" y1="80" x2="478" y2="80" stroke="#1d2a25" stroke-width="2" marker-end="url(#c40k)"/>
<text x="444" y="70" text-anchor="middle" font-size="13" fill="#1d2a25">地址 A</text>
<line x1="410" y1="125" x2="478" y2="125" stroke="#1d2a25" stroke-width="2" marker-end="url(#c40k)"/>
<text x="444" y="116" text-anchor="middle" font-size="13" fill="#1d2a25">写入值</text>
<line x1="478" y1="170" x2="412" y2="170" stroke="#1d2a25" stroke-width="2" marker-end="url(#c40k)"/>
<text x="444" y="190" text-anchor="middle" font-size="13" fill="#1d2a25">读出 M</text>
<text x="320" y="236" text-anchor="middle" font-size="13" fill="#1d2a25">C 指令：111 + 7 位计算码 + 3 位目的地 + 3 位跳转条件</text>
<text x="320" y="260" text-anchor="middle" font-size="13" fill="#1d2a25">A 指令：0 + 15 位的数</text>
<text x="20" y="30" font-weight="bold" fill="#1d2a25">Hack 计算机的结构</text>
</svg>

## 第四站：写一个汇编器

一行行手写 16 位的 0 和 1 太痛苦，于是用 Python 写一个**汇编器**，把汇编翻译成机器码。它要扫描两遍：第一遍记下每个标签 `(名字)` 所在的指令地址，因为跳转可能用到后面才出现的标签；第二遍逐行翻译。下面是一个精简版，计算码表只列了常用的几项，完整的有 28 项：

```
COMP = {"0": "0101010", "1": "0111111", "D": "0001100", "A": "0110000",
        "D+1": "0011111", "D-1": "0001110", "D+A": "0000010", "D-A": "0010011",
        "M": "1110000", "M-1": "1110010", "D+M": "1000010", "D-M": "1010011"}
DEST = {"": "000", "M": "001", "D": "010", "MD": "011",
        "A": "100", "AM": "101", "AD": "110", "AMD": "111"}
JUMP = {"": "000", "JGT": "001", "JEQ": "010", "JGE": "011",
        "JLT": "100", "JNE": "101", "JLE": "110", "JMP": "111"}

def assemble(lines):
    lines = [l.split("//")[0].strip() for l in lines]
    lines = [l for l in lines if l]
    labels = {f"R{i}": i for i in range(16)}
    pc = 0
    for l in lines:                    # 第一遍：记下每个标签的地址
        if l.startswith("("):
            labels[l[1:-1]] = pc
        else:
            pc += 1
    out, var = [], 16
    for l in lines:                    # 第二遍：逐行翻译
        if l.startswith("("):
            continue
        if l.startswith("@"):          # A 指令：0 加上 15 位的数
            s = l[1:]
            if not s.isdigit():
                if s not in labels:    # 没见过的名字当变量，从地址 16 起分配
                    labels[s] = var
                    var += 1
                s = labels[s]
            out.append(format(int(s), "016b"))
        else:                          # C 指令：dest=comp;jump
            dest, _, rest = l.rpartition("=") if "=" in l else ("", "", l)
            comp, _, jump = rest.partition(";")
            out.append("111" + COMP[comp] + DEST[dest] + JUMP[jump])
    return out
```

## 第五站：运行自己的程序

Hack 没有乘法指令，那就用加法来乘：计算 `R2 = R0 × R1`，即把 R0 加 R1 次。

```
    @R2
    M=0          // R2 = 0
(LOOP)
    @R1
    D=M
    @END
    D;JEQ        // R1 为 0 就结束
    @R0
    D=M
    @R2
    M=D+M        // R2 = R2 + R0
    @R1
    M=M-1        // R1 = R1 - 1
    @LOOP
    0;JMP
(END)
    @END
    0;JMP        // 停在这里
```

用汇编器把它翻译成 16 条机器码，装进只读存储器。在内存的 R0、R1（地址 0 和 1）里放入 6 和 7，启动时钟，单步观察 PC、A、D 和内存的变化，最后 R2 里出现 42。结尾那条“跳到自己”的死循环很重要：没有它，处理器会接着执行后面不知道是什么的内容。

走到这里，你就亲手完成了“与非门 → 计算机 → 运行程序”的全过程。还想继续，那门课的后半部分会带你写虚拟机、编译器和一个小操作系统，最后在自己的计算机上跑起俄罗斯方块。

## 常见错误和建议

- 每个零件做完立刻测试，不要等整台计算机搭好再一起调，那时错误很难定位。
- 注意数据线的宽度和位的顺序：第 0 位是最低位。
- 在汇编器里，标签只占名字、不占指令地址；数错一个，所有跳转都会错位。
- 程序结尾要有死循环，让处理器停在原地。

### 自测

1. 汇编器为什么要扫描两遍？
2. `@5` 翻译成什么机器码？
3. 按上面的表，`D=D+A` 翻译成什么？

答案：1. 跳转指令可能用到写在后面的标签，第一遍先把所有标签的地址记下来，第二遍才能翻译。2. `0000000000000101`。3. `111` + `0000010` + `010` + `000`，即 `1110000010010000`。""",
    },
}
