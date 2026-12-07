"""Drawings for common laws: 数学, 电子电路, 化学, 近代物理, 地球与天文, 生物力学与人体."""

PICS = {
    "勾股定理": """<svg viewBox="0 0 540 400" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<polygon points="80,160 170,160 170,250 80,250" fill="#3a7bd5" fill-opacity="0.12" stroke="#3a7bd5" stroke-width="2"/>
<polygon points="170,250 290,250 290,370 170,370" fill="#2f8f5b" fill-opacity="0.12" stroke="#2f8f5b" stroke-width="2"/>
<polygon points="170,160 290,250 380,130 260,40" fill="#d08a1d" fill-opacity="0.12" stroke="#d08a1d" stroke-width="2"/>
<polygon points="170,160 170,250 290,250" fill="none" stroke="#1d2a25" stroke-width="3"/>
<polyline points="170,236 184,236 184,250" fill="none" stroke="#1d2a25" stroke-width="1.5"/>
<text x="178" y="212" font-size="16" font-weight="bold">a</text>
<text x="228" y="244" text-anchor="middle" font-size="16" font-weight="bold">b</text>
<text x="240" y="198" text-anchor="middle" font-size="16" font-weight="bold">c</text>
<text x="125" y="210" text-anchor="middle" fill="#3a7bd5" font-size="16">a²</text>
<text x="230" y="315" text-anchor="middle" fill="#2f8f5b" font-size="16">b²</text>
<text x="275" y="150" text-anchor="middle" fill="#d08a1d" font-size="16">c²</text>
<text x="125" y="150" text-anchor="middle" fill="#3a7bd5">直角边 a</text>
<text x="230" y="392" text-anchor="middle" fill="#2f8f5b">直角边 b</text>
<text x="330" y="70" fill="#d08a1d">斜边 c</text>
<text x="430" y="270" text-anchor="middle" font-size="16" font-weight="bold">a² + b² = c²</text>
<text x="430" y="296" text-anchor="middle" font-size="13">两块小正方形面积之和</text>
<text x="430" y="314" text-anchor="middle" font-size="13">= 大正方形面积</text>
</svg>""",
    "一元二次方程求根公式": """<svg viewBox="0 0 600 340" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#1d2a25"/></marker><marker id="gen-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#d0453a"/></marker></defs>
<line x1="50" y1="181.8" x2="404" y2="181.8" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<line x1="171.4" y1="300" x2="171.4" y2="26" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<text x="404" y="203.8" text-anchor="end">x</text>
<text x="179.4" y="30">y</text>
<line x1="220" y1="44.7" x2="220" y2="300" stroke="#d08a1d" stroke-width="1.5" stroke-dasharray="6 5"/>
<polyline points="79.1,77.6 83.8,90.6 88.5,103.2 93.2,115.4 97.9,127.1 102.6,138.3 107.3,149.1 112,159.5 116.7,169.5 121.4,179 126.1,188 130.8,196.6 135.5,204.8 140.2,212.5 144.9,219.8 149.6,226.7 154.3,233.1 159,239 163.7,244.6 168.4,249.6 173,254.3 177.7,258.5 182.4,262.2 187.1,265.5 191.8,268.4 196.5,270.8 201.2,272.8 205.9,274.4 210.6,275.5 215.3,276.1 220,276.4 224.7,276.1 229.4,275.5 234.1,274.4 238.8,272.8 243.5,270.8 248.2,268.4 252.9,265.5 257.6,262.2 262.3,258.5 267,254.3 271.6,249.6 276.3,244.6 281,239 285.7,233.1 290.4,226.7 295.1,219.8 299.8,212.5 304.5,204.8 309.2,196.6 313.9,188 318.6,179 323.3,169.5 328,159.5 332.7,149.1 337.4,138.3 342.1,127.1 346.8,115.4 351.5,103.2 356.2,90.6 360.9,77.6" fill="none" stroke="#3a7bd5" stroke-width="2.5"/>
<circle cx="122.9" cy="181.8" r="5" fill="#d0453a" stroke="none"/>
<circle cx="317.1" cy="181.8" r="5" fill="#d0453a" stroke="none"/>
<text x="116.9" y="201.8" text-anchor="end" fill="#d0453a" font-weight="bold">x1</text>
<text x="323.1" y="201.8" fill="#d0453a" font-weight="bold">x2</text>
<line x1="122.9" y1="160.5" x2="317.1" y2="160.5" stroke="#d0453a" stroke-width="1.5" marker-end="url(#gen-ar)" marker-start="url(#gen-ar)"/>
<text x="228" y="152.5" fill="#d0453a" font-size="13">相距 √Δ / a</text>
<text x="226" y="49.5" fill="#d08a1d" font-size="13">对称轴 x = -b/(2a)</text>
<circle cx="220" cy="276.4" r="3.5" fill="#1d2a25" stroke="none"/>
<text x="228" y="281.4" font-size="13">顶点</text>
<text x="410" y="60" font-size="15" font-weight="bold">y = ax² + bx + c</text>
<text x="410" y="86" font-size="14">与 x 轴的交点就是根</text>
<text x="410" y="122" fill="#d0453a" font-size="15" font-weight="bold">x = (-b ± √Δ) / (2a)</text>
<text x="410" y="148" font-size="15">Δ = b² - 4ac</text>
<text x="410" y="190" font-size="13">Δ &gt; 0：两个交点</text>
<text x="410" y="212" font-size="13">Δ = 0：顶点碰到 x 轴</text>
<text x="410" y="234" font-size="13">Δ &lt; 0：不碰 x 轴，无实根</text>
<text x="410" y="270" font-size="13">图中 a = 1, b = -2, c = -3</text>
<text x="410" y="292" font-size="13">两根 -1 和 3</text>
</svg>""",
    "正弦定理与余弦定理": """<svg viewBox="0 0 600 360" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<circle cx="190" cy="190" r="140" fill="none" stroke="#3a7bd5" stroke-width="1.5" stroke-dasharray="5 4"/>
<polygon points="130.8,63.1 68.8,260 311.2,260" fill="none" stroke="#1d2a25" stroke-width="2.5"/>
<line x1="190" y1="190" x2="311.2" y2="260" stroke="#3a7bd5" stroke-width="1.5"/>
<circle cx="190" cy="190" r="3.5" fill="#3a7bd5" stroke="none"/>
<text x="250" y="200" text-anchor="middle" fill="#3a7bd5" font-size="15" font-weight="bold">R</text>
<text x="130.8" y="53.1" text-anchor="middle" font-size="16" font-weight="bold">A</text>
<text x="58.8" y="274" text-anchor="middle" font-size="16" font-weight="bold">B</text>
<text x="321.2" y="274" text-anchor="middle" font-size="16" font-weight="bold">C</text>
<path d="M94.8,260 A26,26 0 0 0 76.6,235.2" fill="none" stroke="#2f8f5b" stroke-width="2"/>
<path d="M293.7,240.8 A26,26 0 0 0 285.2,260" fill="none" stroke="#2f8f5b" stroke-width="2"/>
<text x="190" y="280" text-anchor="middle" fill="#d0453a" font-size="16" font-weight="bold">a</text>
<text x="238" y="142" text-anchor="middle" fill="#d0453a" font-size="16" font-weight="bold">b</text>
<text x="96" y="152" text-anchor="middle" fill="#d0453a" font-size="16" font-weight="bold">c</text>
<text x="360" y="60" font-size="13">A、B、C 三个角的对边</text>
<text x="360" y="80" font-size="13">分别是 a、b、c</text>
<text x="360" y="106" font-size="14" font-weight="bold">正弦定理：</text>
<text x="360" y="132" font-size="15">a / sinA = b / sinB</text>
<text x="360" y="156" font-size="15">= c / sinC = 2R</text>
<text x="360" y="180" fill="#3a7bd5" font-size="13">R：外接圆（虚线）的半径</text>
<text x="360" y="230" font-size="14" font-weight="bold">余弦定理：</text>
<text x="360" y="256" font-size="15">c² = a² + b² - 2ab·cosC</text>
<text x="360" y="282" font-size="13">C = 90° 时 cosC = 0，</text>
<text x="360" y="302" font-size="13">就变回勾股定理</text>
</svg>""",
    "导数的定义": """<svg viewBox="0 0 620 340" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#1d2a25"/></marker></defs>
<line x1="60" y1="300" x2="454" y2="300" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<line x1="60" y1="300" x2="60" y2="36" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<text x="454" y="322" text-anchor="end">x</text>
<text x="68" y="40">y</text>
<polyline points="72.7,265.9 79.9,264.6 87.1,263.2 94.3,261.7 101.5,260 108.8,258.2 116,256.3 123.2,254.3 130.4,252.2 137.6,249.9 144.9,247.6 152.1,245.1 159.3,242.4 166.5,239.7 173.7,236.8 181,233.9 188.2,230.8 195.4,227.5 202.6,224.2 209.8,220.7 217.1,217.2 224.3,213.5 231.5,209.6 238.7,205.7 245.9,201.6 253.2,197.4 260.4,193.1 267.6,188.7 274.8,184.2 282,179.5 289.3,174.7 296.5,169.8 303.7,164.8 310.9,159.6 318.1,154.3 325.4,148.9 332.6,143.4 339.8,137.8 347,132 354.2,126.2 361.5,120.2 368.7,114 375.9,107.8 383.1,101.4 390.3,95 397.6,88.4 404.8,81.6 412,74.8 419.2,67.8 426.4,60.8 433.7,53.6" fill="none" stroke="#3a7bd5" stroke-width="2.5"/>
<polyline points="98,286.8 414.7,89" fill="none" stroke="#d08a1d" stroke-width="2"/>
<polyline points="85.3,275.4 427.3,126.9" fill="none" stroke="#d0453a" stroke-width="2" stroke-dasharray="7 5"/>
<line x1="186.7" y1="231.4" x2="351.3" y2="231.4" stroke="#1d2a25" stroke-width="1.5" stroke-dasharray="4 4"/>
<line x1="351.3" y1="231.4" x2="351.3" y2="128.5" stroke="#1d2a25" stroke-width="1.5" stroke-dasharray="4 4"/>
<line x1="186.7" y1="231.4" x2="186.7" y2="300" stroke="#1d2a25" stroke-width="1" stroke-dasharray="3 4"/>
<line x1="351.3" y1="231.4" x2="351.3" y2="300" stroke="#1d2a25" stroke-width="1" stroke-dasharray="3 4"/>
<circle cx="186.7" cy="231.4" r="5" fill="#1d2a25" stroke="none"/>
<circle cx="351.3" cy="128.5" r="5" fill="#1d2a25" stroke="none"/>
<text x="186.7" y="320" text-anchor="middle">x</text>
<text x="351.3" y="320" text-anchor="middle">x + h</text>
<text x="269" y="249.4" text-anchor="middle">h</text>
<text x="359.3" y="185" font-size="13">f(x+h) - f(x)</text>
<text x="420.7" y="94" fill="#d08a1d" font-size="13">割线</text>
<text x="433.3" y="131.9" fill="#d0453a" font-size="13">切线</text>
<text x="176.7" y="223.4" text-anchor="end" font-size="13">f(x)</text>
<text x="470" y="70" fill="#d08a1d" font-weight="bold">割线斜率</text>
<text x="470" y="94" fill="#d08a1d" font-size="13">= [f(x+h) - f(x)] / h</text>
<text x="470" y="140">让 h → 0：</text>
<text x="470" y="164" font-size="13">右边的点滑向左边，</text>
<text x="470" y="184" font-size="13">割线转成切线</text>
<text x="470" y="224" fill="#d0453a" font-weight="bold">切线斜率 = f'(x)</text>
</svg>""",
    "微积分基本定理": """<svg viewBox="0 0 620 340" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#1d2a25"/></marker></defs>
<polygon points="125.1,300 125.1,158.6 130.1,154.2 135.1,150 140.1,146 145.1,142.3 150.1,138.8 155.1,135.7 160.1,132.8 165.1,130.3 170.1,128.1 175.1,126.3 180.1,124.8 185.1,123.7 190.1,123 195.1,122.7 200.1,122.7 205.1,123.1 210,123.9 215,125.1 220,126.5 225,128.4 230,130.5 235,132.9 240,135.6 245,138.6 250,141.8 255,145.2 260,148.9 265,152.6 270,156.5 275,160.5 280,164.5 285,168.6 290,172.7 294.9,176.8 299.9,180.8 304.9,184.7 309.9,188.5 314.9,192.2 319.9,195.6 324.9,198.9 329.9,201.9 334.9,204.7 339.9,207.3 344.9,209.5 349.9,211.4 354.9,213 359.9,214.2 364.9,215.1 369.9,215.6 374.9,215.8 374.9,300" fill="#3a7bd5" fill-opacity="0.18" stroke="none"/>
<rect x="255.4" y="145.6" width="11.9" height="154.4" fill="#d08a1d" fill-opacity="0.5" stroke="#d08a1d" stroke-width="1.5"/>
<line x1="60" y1="300" x2="454" y2="300" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<line x1="60" y1="300" x2="60" y2="36" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<text x="454" y="322" text-anchor="end">x</text>
<text x="68" y="40">y</text>
<polyline points="70.9,211.4 76.8,205.8 82.8,200 88.8,194.1 94.7,188.1 100.7,182.1 106.7,176.2 112.7,170.3 118.6,164.6 124.6,159.1 130.6,153.8 136.5,148.8 142.5,144.2 148.5,139.9 154.5,136.1 160.4,132.6 166.4,129.7 172.4,127.2 178.3,125.3 184.3,123.9 190.3,123 196.3,122.7 202.2,122.9 208.2,123.6 214.2,124.8 220.1,126.6 226.1,128.8 232.1,131.5 238.1,134.5 244,138 250,141.8 256,145.9 261.9,150.3 267.9,154.9 273.9,159.6 279.9,164.4 285.8,169.3 291.8,174.2 297.8,179 303.7,183.8 309.7,188.3 315.7,192.7 321.7,196.8 327.6,200.6 333.6,204 339.6,207.1 345.5,209.8 351.5,212 357.5,213.7 363.5,214.9 369.4,215.6 375.4,215.8 381.4,215.4 387.3,214.5 393.3,213 399.3,211.1 405.3,208.6 411.2,205.6 417.2,202.2 423.2,198.3 429.1,194" fill="none" stroke="#3a7bd5" stroke-width="2.5"/>
<line x1="125.1" y1="300" x2="125.1" y2="158.6" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="374.9" y1="300" x2="374.9" y2="215.8" stroke="#1d2a25" stroke-width="1.5"/>
<text x="125.1" y="320" text-anchor="middle" font-weight="bold">a</text>
<text x="374.9" y="320" text-anchor="middle" font-weight="bold">b</text>
<text x="402" y="198" text-anchor="middle" fill="#3a7bd5" font-size="13">y = f(x)</text>
<line x1="261.4" y1="141.6" x2="293.4" y2="132" stroke="#d08a1d" stroke-width="1.2"/>
<text x="297.4" y="112" fill="#d08a1d" font-size="13">细条面积</text>
<text x="297.4" y="130" fill="#d08a1d" font-size="13">f(x)·dx</text>
<text x="179.4" y="255" text-anchor="middle" fill="#3a7bd5" font-size="15" font-weight="bold">面积</text>
<text x="470" y="50" font-size="13">阴影面积 =</text>
<text x="470" y="70" font-size="13">无数细条之和</text>
<text x="470" y="100" fill="#3a7bd5" font-size="15" font-weight="bold">∫(a到b) f(x)dx</text>
<text x="470" y="128" font-size="15" font-weight="bold">= F(b) - F(a)</text>
<text x="470" y="170" font-size="13">F 是“原函数”：</text>
<text x="470" y="190" font-size="13">F 的导数就是 f</text>
<text x="470" y="230" font-size="13">只需原函数在两端</text>
<text x="470" y="250" font-size="13">的差，不用真去</text>
<text x="470" y="270" font-size="13">一条一条加</text>
</svg>""",
    "欧拉公式": """<svg viewBox="0 0 600 380" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#1d2a25"/></marker></defs>
<line x1="50" y1="190" x2="360" y2="190" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<line x1="200" y1="350" x2="200" y2="30" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<text x="362" y="182" text-anchor="end">实轴</text>
<text x="208" y="40">虚轴</text>
<circle cx="200" cy="190" r="130" fill="none" stroke="#1d2a25" stroke-width="1.5" stroke-dasharray="5 4"/>
<line x1="200" y1="190" x2="283.6" y2="90.4" stroke="#d0453a" stroke-width="2.5"/>
<line x1="283.6" y1="90.4" x2="283.6" y2="190" stroke="#2f8f5b" stroke-width="2.5" stroke-dasharray="6 4"/>
<line x1="200" y1="190" x2="283.6" y2="190" stroke="#3a7bd5" stroke-width="3"/>
<path d="M234,190 A34,34 0 0 0 221.9,164" fill="none" stroke="#d08a1d" stroke-width="2"/>
<text x="242" y="176" fill="#d08a1d" font-size="16" font-weight="bold">θ</text>
<circle cx="283.6" cy="90.4" r="5" fill="#d0453a" stroke="none"/>
<text x="231.8" y="136.2" text-anchor="end" fill="#d0453a" font-size="15" font-weight="bold">1</text>
<text x="241.8" y="210" text-anchor="middle" fill="#3a7bd5" font-size="15" font-weight="bold">cosθ</text>
<text x="291.6" y="178" fill="#2f8f5b" font-size="15" font-weight="bold">sinθ</text>
<text x="293.6" y="80.4" fill="#d0453a" font-size="16" font-weight="bold">e^(iθ)</text>
<text x="324" y="208" text-anchor="end" font-size="13">1</text>
<text x="64" y="184" text-anchor="end" font-size="13">-1</text>
<text x="192" y="54" text-anchor="end" font-size="13">i</text>
<text x="192" y="336" text-anchor="end" font-size="13">-i</text>
<text x="390" y="80" font-size="15" font-weight="bold">e^(iθ) = cosθ + i·sinθ</text>
<text x="390" y="120" font-size="13">e^(iθ) 是单位圆上的点：</text>
<text x="390" y="142" font-size="13">离原点 1，转过角 θ</text>
<text x="390" y="176" fill="#3a7bd5" font-size="13">横坐标 cosθ（实部）</text>
<text x="390" y="198" fill="#2f8f5b" font-size="13">纵坐标 sinθ（虚部）</text>
<text x="390" y="240" font-size="13">θ = π 时：e^(iπ) = -1</text>
</svg>""",
    "均值不等式": """<svg viewBox="0 0 600 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-ag" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#2f8f5b"/></marker><marker id="gen-ab" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#3a7bd5"/></marker></defs>
<path d="M70,260 A150,150 0 0 1 370,260" fill="none" stroke="#1d2a25" stroke-width="2"/>
<line x1="70" y1="260" x2="370" y2="260" stroke="#1d2a25" stroke-width="2"/>
<line x1="70" y1="282" x2="290" y2="282" stroke="#3a7bd5" stroke-width="1.5" marker-end="url(#gen-ab)" marker-start="url(#gen-ab)"/>
<line x1="290" y1="282" x2="370" y2="282" stroke="#2f8f5b" stroke-width="1.5" marker-end="url(#gen-ag)" marker-start="url(#gen-ag)"/>
<text x="180" y="304" text-anchor="middle" fill="#3a7bd5" font-size="16" font-weight="bold">a</text>
<text x="330" y="304" text-anchor="middle" fill="#2f8f5b" font-size="16" font-weight="bold">b</text>
<line x1="290" y1="260" x2="290" y2="127.3" stroke="#d0453a" stroke-width="3"/>
<text x="298" y="193.7" fill="#d0453a" font-size="15" font-weight="bold">√(ab)</text>
<line x1="220" y1="260" x2="220" y2="110" stroke="#d08a1d" stroke-width="3" stroke-dasharray="7 5"/>
<text x="212" y="175" text-anchor="end" fill="#d08a1d" font-size="15" font-weight="bold">(a+b)/2</text>
<text x="212" y="195" text-anchor="end" fill="#d08a1d" font-size="13">半径</text>
<circle cx="220" cy="260" r="3.5" fill="#1d2a25" stroke="none"/>
<polyline points="290,248 302,248 302,260" fill="none" stroke="#1d2a25" stroke-width="1.2"/>
<text x="400" y="70" font-size="13">直径 = a + b 的半圆</text>
<text x="400" y="92" fill="#d0453a" font-size="13">竖线高 = √(ab)</text>
<text x="400" y="114" fill="#d08a1d" font-size="13">半径 = (a + b)/2</text>
<text x="400" y="154" font-size="13">竖线不会比半径长：</text>
<text x="400" y="184" font-size="16" font-weight="bold">(a + b)/2 ≥ √(ab)</text>
<text x="400" y="222" font-size="13">竖线正好落在圆心</text>
<text x="400" y="242" font-size="13">（a = b）时取等号</text>
</svg>""",
    "圆与球的公式": """<svg viewBox="0 0 600 320" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<circle cx="150" cy="160" r="100" fill="#3a7bd5" fill-opacity="0.1" stroke="#3a7bd5" stroke-width="2.5"/>
<circle cx="150" cy="160" r="3.5" fill="#1d2a25" stroke="none"/>
<line x1="150" y1="160" x2="250" y2="160" stroke="#d0453a" stroke-width="2.5"/>
<text x="200" y="152" text-anchor="middle" fill="#d0453a" font-size="16" font-weight="bold">r</text>
<text x="150" y="290" text-anchor="middle" font-size="15" font-weight="bold">圆</text>
<text x="150" y="110" text-anchor="middle" fill="#3a7bd5" font-size="14">面积 πr²</text>
<text x="150" y="50" text-anchor="middle" fill="#3a7bd5" font-size="14">周长 2πr</text>
<circle cx="430" cy="160" r="100" fill="#2f8f5b" fill-opacity="0.1" stroke="#2f8f5b" stroke-width="2.5"/>
<path d="M330,160 A100,28 0 0 0 530,160" fill="none" stroke="#2f8f5b" stroke-width="1.5"/>
<path d="M330,160 A100,28 0 0 1 530,160" fill="none" stroke="#2f8f5b" stroke-width="1.5" stroke-dasharray="5 4"/>
<circle cx="430" cy="160" r="3.5" fill="#1d2a25" stroke="none"/>
<line x1="430" y1="160" x2="500" y2="89" stroke="#d0453a" stroke-width="2.5"/>
<text x="458" y="116" text-anchor="end" fill="#d0453a" font-size="16" font-weight="bold">r</text>
<text x="430" y="290" text-anchor="middle" font-size="15" font-weight="bold">球</text>
<text x="430" y="215" text-anchor="middle" fill="#2f8f5b" font-size="14">表面积 4πr²</text>
<text x="430" y="238" text-anchor="middle" fill="#2f8f5b" font-size="14">体积 4πr³/3</text>
</svg>""",
    "三角形的基本性质": """<svg viewBox="0 0 600 340" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-ab" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#3a7bd5"/></marker></defs>
<polygon points="230,70 90,270 420,270" fill="#3a7bd5" fill-opacity="0.08" stroke="#1d2a25" stroke-width="2.5"/>
<line x1="60" y1="70" x2="420" y2="70" stroke="#d08a1d" stroke-width="1.5" stroke-dasharray="7 5"/>
<text x="60" y="54" fill="#d08a1d" font-size="13">过顶点画底边的平行线（虚线）</text>
<line x1="230" y1="70" x2="230" y2="270" stroke="#d0453a" stroke-width="2" stroke-dasharray="6 4"/>
<polyline points="230,258 242,258 242,270" fill="none" stroke="#d0453a" stroke-width="1.2"/>
<text x="222" y="200" text-anchor="end" fill="#d0453a" font-size="15" font-weight="bold">高 h</text>
<line x1="90" y1="296" x2="420" y2="296" stroke="#3a7bd5" stroke-width="1.5" marker-end="url(#gen-ab)" marker-start="url(#gen-ab)"/>
<text x="255" y="316" text-anchor="middle" fill="#3a7bd5" font-size="15" font-weight="bold">底 a</text>
<path d="M120,270 A30,30 0 0 0 107.2,245.4" fill="none" stroke="#2f8f5b" stroke-width="2"/>
<text x="132" y="258" text-anchor="middle" fill="#2f8f5b" font-size="16" font-weight="bold">α</text>
<path d="M399.9,247.7 A30,30 0 0 0 390,270" fill="none" stroke="#d08a1d" stroke-width="2"/>
<text x="380" y="258" text-anchor="middle" fill="#d08a1d" font-size="16" font-weight="bold">β</text>
<path d="M215.1,91.3 A26,26 0 0 0 247.4,89.3" fill="none" stroke="#1d2a25" stroke-width="2"/>
<text x="249" y="118" text-anchor="middle" font-size="16" font-weight="bold">γ</text>
<path d="M200,70 A30,30 0 0 0 212.8,94.6" fill="none" stroke="#2f8f5b" stroke-width="2"/>
<text x="188" y="88" text-anchor="middle" fill="#2f8f5b" font-size="16" font-weight="bold">α</text>
<path d="M250.1,92.3 A30,30 0 0 0 260,70" fill="none" stroke="#d08a1d" stroke-width="2"/>
<text x="274" y="88" text-anchor="middle" fill="#d08a1d" font-size="16" font-weight="bold">β</text>
<text x="440" y="150" font-size="15" font-weight="bold">α + β + γ = 180°</text>
<text x="440" y="172" font-size="13">（三个角拼成一条直线）</text>
<text x="440" y="220" font-size="15" font-weight="bold">面积 = a·h / 2</text>
<text x="440" y="242" font-size="13">（底 × 高 ÷ 2）</text>
</svg>""",
    "相似三角形": """<svg viewBox="0 0 600 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<polygon points="50,250 170,250 90,170" fill="#3a7bd5" fill-opacity="0.12" stroke="#3a7bd5" stroke-width="2.5"/>
<polygon points="240,250 456,250 312,106" fill="#2f8f5b" fill-opacity="0.12" stroke="#2f8f5b" stroke-width="2.5"/>
<text x="110" y="272" text-anchor="middle" fill="#3a7bd5" font-size="15" font-weight="bold">a</text>
<text x="140" y="203" fill="#3a7bd5" font-size="15" font-weight="bold">b</text>
<text x="57" y="207" text-anchor="end" fill="#3a7bd5" font-size="15" font-weight="bold">c</text>
<text x="348" y="272" text-anchor="middle" fill="#2f8f5b" font-size="15" font-weight="bold">k·a</text>
<text x="394" y="172" fill="#2f8f5b" font-size="15" font-weight="bold">k·b</text>
<text x="263" y="176" text-anchor="end" fill="#2f8f5b" font-size="15" font-weight="bold">k·c</text>
<path d="M72,250 A22,22 0 0 0 60,230.4" fill="none" stroke="#d0453a" stroke-width="2"/>
<path d="M262,250 A22,22 0 0 0 250,230.4" fill="none" stroke="#d0453a" stroke-width="2"/>
<path d="M151.8,237.7 A22,22 0 0 0 148,250" fill="none" stroke="#d08a1d" stroke-width="2"/>
<path d="M437.8,237.7 A22,22 0 0 0 434,250" fill="none" stroke="#d08a1d" stroke-width="2"/>
<text x="110" y="300" text-anchor="middle" fill="#3a7bd5" font-size="13">小三角形</text>
<text x="348" y="300" text-anchor="middle" fill="#2f8f5b" font-size="13">大三角形（放大 k 倍）</text>
<text x="470" y="60" fill="#d0453a" font-size="14">对应角相等</text>
<text x="470" y="84" fill="#d0453a" font-size="13">（同色的角）</text>
<text x="470" y="124" font-size="14">对应边成比例：</text>
<text x="470" y="148" font-size="15" font-weight="bold">边长比 = k</text>
<text x="470" y="188" font-size="15" font-weight="bold">面积比 = k²</text>
<text x="470" y="212" font-size="13">边长放大 2 倍，</text>
<text x="470" y="232" font-size="13">面积放大 4 倍</text>
</svg>""",
    "向量的点积与叉积": """<svg viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-ab" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#3a7bd5"/></marker><marker id="gen-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#d0453a"/></marker><marker id="gen-ao" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#d08a1d"/></marker></defs>
<polygon points="90,270 340,270 470,120 220,120" fill="#2f8f5b" fill-opacity="0.13" stroke="none"/>
<polyline points="340,270 470,120 220,120" fill="none" stroke="#2f8f5b" stroke-width="1.2" stroke-dasharray="5 4"/>
<line x1="90" y1="270" x2="340" y2="270" stroke="#3a7bd5" stroke-width="3" marker-end="url(#gen-ab)"/>
<line x1="90" y1="270" x2="220" y2="120" stroke="#d0453a" stroke-width="3" marker-end="url(#gen-ar)"/>
<text x="344" y="290" text-anchor="middle" fill="#3a7bd5" font-size="16" font-weight="bold">b</text>
<text x="212" y="116" text-anchor="end" fill="#d0453a" font-size="16" font-weight="bold">a</text>
<path d="M130,270 A40,40 0 0 0 116.2,239.8" fill="none" stroke="#d08a1d" stroke-width="2"/>
<text x="138" y="256" fill="#d08a1d" font-size="16" font-weight="bold">θ</text>
<line x1="220" y1="120" x2="220" y2="270" stroke="#1d2a25" stroke-width="1.5" stroke-dasharray="4 4"/>
<line x1="90" y1="296" x2="220" y2="296" stroke="#d08a1d" stroke-width="2" marker-end="url(#gen-ao)" marker-start="url(#gen-ao)"/>
<text x="155" y="316" fill="#d08a1d" font-size="13">|a|cosθ（a 在 b 上的投影）</text>
<text x="226" y="225" font-size="13">高 |a|sinθ</text>
<text x="300" y="180" text-anchor="middle" fill="#2f8f5b" font-size="13">平行四边形</text>
<text x="300" y="200" text-anchor="middle" fill="#2f8f5b" font-size="13">面积 = |a × b|</text>
<text x="485" y="60" font-weight="bold">点积：</text>
<text x="485" y="84" font-size="14">a·b = |a||b|cosθ</text>
<text x="485" y="106" font-size="13">= 投影 × |b|</text>
<text x="485" y="150" fill="#2f8f5b" font-weight="bold">叉积大小：</text>
<text x="485" y="174" fill="#2f8f5b" font-size="14">|a×b| = |a||b|sinθ</text>
<text x="485" y="196" fill="#2f8f5b" font-size="13">= 底 × 高</text>
</svg>""",
    "等差数列": """<svg viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#1d2a25"/></marker><marker id="gen-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#d0453a"/></marker></defs>
<rect x="60" y="270" width="40" height="30" fill="#3a7bd5" fill-opacity="0.35" stroke="#3a7bd5" stroke-width="1.5"/>
<rect x="60" y="130" width="40" height="140" fill="#d08a1d" fill-opacity="0.15" stroke="#d08a1d" stroke-width="1.5" stroke-dasharray="4 3"/>
<text x="80" y="320" text-anchor="middle" fill="#3a7bd5" font-size="13">a1</text>
<rect x="114" y="248" width="40" height="52" fill="#3a7bd5" fill-opacity="0.35" stroke="#3a7bd5" stroke-width="1.5"/>
<rect x="114" y="130" width="40" height="118" fill="#d08a1d" fill-opacity="0.15" stroke="#d08a1d" stroke-width="1.5" stroke-dasharray="4 3"/>
<text x="134" y="320" text-anchor="middle" fill="#3a7bd5" font-size="13">a2</text>
<rect x="168" y="226" width="40" height="74" fill="#3a7bd5" fill-opacity="0.35" stroke="#3a7bd5" stroke-width="1.5"/>
<rect x="168" y="130" width="40" height="96" fill="#d08a1d" fill-opacity="0.15" stroke="#d08a1d" stroke-width="1.5" stroke-dasharray="4 3"/>
<text x="188" y="320" text-anchor="middle" fill="#3a7bd5" font-size="13">a3</text>
<rect x="222" y="204" width="40" height="96" fill="#3a7bd5" fill-opacity="0.35" stroke="#3a7bd5" stroke-width="1.5"/>
<rect x="222" y="130" width="40" height="74" fill="#d08a1d" fill-opacity="0.15" stroke="#d08a1d" stroke-width="1.5" stroke-dasharray="4 3"/>
<text x="242" y="320" text-anchor="middle" fill="#3a7bd5" font-size="13">a4</text>
<rect x="276" y="182" width="40" height="118" fill="#3a7bd5" fill-opacity="0.35" stroke="#3a7bd5" stroke-width="1.5"/>
<rect x="276" y="130" width="40" height="52" fill="#d08a1d" fill-opacity="0.15" stroke="#d08a1d" stroke-width="1.5" stroke-dasharray="4 3"/>
<text x="296" y="320" text-anchor="middle" fill="#3a7bd5" font-size="13">a5</text>
<rect x="330" y="160" width="40" height="140" fill="#3a7bd5" fill-opacity="0.35" stroke="#3a7bd5" stroke-width="1.5"/>
<rect x="330" y="130" width="40" height="30" fill="#d08a1d" fill-opacity="0.15" stroke="#d08a1d" stroke-width="1.5" stroke-dasharray="4 3"/>
<text x="350" y="320" text-anchor="middle" fill="#3a7bd5" font-size="13">a6</text>
<line x1="106" y1="248" x2="108" y2="248" stroke="#1d2a25" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="111" y1="270" x2="111" y2="248" stroke="#d0453a" stroke-width="1.5" marker-end="url(#gen-ar)" marker-start="url(#gen-ar)"/>
<text x="106" y="266" text-anchor="end" fill="#d0453a" font-size="15" font-weight="bold">d</text>
<line x1="384" y1="300" x2="384" y2="130" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#gen-a)" marker-start="url(#gen-a)"/>
<text x="384" y="120" text-anchor="middle" font-size="13">a1 + an</text>
<text x="430" y="60" fill="#3a7bd5" font-size="13">蓝柱：每一项比前一项多 d</text>
<text x="430" y="82" fill="#3a7bd5" font-size="15" font-weight="bold">an = a1 + (n - 1)d</text>
<text x="430" y="130" fill="#d08a1d" font-size="13">橙柱：同一数列倒过来</text>
<text x="430" y="152" font-size="13">叠上去，每列都是 a1 + an</text>
<text x="430" y="174" font-size="13">拼成长方形，取一半：</text>
<text x="430" y="204" font-size="15" font-weight="bold">Sn = n(a1 + an) / 2</text>
</svg>""",
    "等比数列": """<svg viewBox="0 0 600 340" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<rect x="60" y="40" width="130" height="260" fill="#3a7bd5" fill-opacity="0.28" stroke="#1d2a25" stroke-width="1.5"/>
<text x="125" y="175" text-anchor="middle" font-size="15" font-weight="bold">1/2</text>
<rect x="190" y="40" width="130" height="130" fill="#2f8f5b" fill-opacity="0.28" stroke="#1d2a25" stroke-width="1.5"/>
<text x="255" y="110" text-anchor="middle" font-size="15" font-weight="bold">1/4</text>
<rect x="190" y="170" width="65" height="130" fill="#d08a1d" fill-opacity="0.28" stroke="#1d2a25" stroke-width="1.5"/>
<text x="222.5" y="240" text-anchor="middle" font-size="15" font-weight="bold">1/8</text>
<rect x="255" y="170" width="65" height="65" fill="#d0453a" fill-opacity="0.28" stroke="#1d2a25" stroke-width="1.5"/>
<text x="287.5" y="207.5" text-anchor="middle" font-size="13" font-weight="bold">1/16</text>
<rect x="255" y="235" width="32.5" height="65" fill="#3a7bd5" fill-opacity="0.28" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="60" y="40" width="260" height="260" fill="none" stroke="#1d2a25" stroke-width="2.5"/>
<text x="190" y="324" text-anchor="middle" font-size="13">整块正方形面积 = 1</text>
<text x="350" y="60" font-size="13">每一块是前一块的一半：</text>
<text x="350" y="84" font-size="14">a1 = 1/2，公比 q = 1/2</text>
<text x="350" y="122" font-size="15" font-weight="bold">an = a1·q^(n-1)</text>
<text x="350" y="160" font-size="13">越加越接近整块正方形：</text>
<text x="350" y="184" font-size="14">1/2 + 1/4 + 1/8 + … = 1</text>
<text x="350" y="222" font-size="15" font-weight="bold">无穷项和 = a1 / (1 - q)</text>
<text x="350" y="246" font-size="14">= (1/2) / (1/2) = 1</text>
<text x="350" y="282" font-size="13">（只在 |q| &lt; 1 时成立）</text>
</svg>""",
    "指数增长与衰减": """<svg viewBox="0 0 620 340" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#1d2a25"/></marker></defs>
<line x1="60" y1="300" x2="474" y2="300" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<line x1="60" y1="300" x2="60" y2="36" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<text x="474" y="322" text-anchor="end">时间 t</text>
<text x="68" y="40">y</text>
<polyline points="60,225 66.7,223.5 73.3,221.9 80,220.4 86.7,218.8 93.3,217.1 100,215.4 106.7,213.7 113.3,212 120,210.2 126.7,208.4 133.3,206.5 140,204.7 146.7,202.7 153.3,200.8 160,198.8 166.7,196.7 173.3,194.6 180,192.5 186.7,190.3 193.3,188.1 200,185.9 206.7,183.5 213.3,181.2 220,178.8 226.7,176.3 233.3,173.8 240,171.3 246.7,168.7 253.3,166 260,163.3 266.7,160.6 273.3,157.8 280,154.9 286.7,152 293.3,149 300,145.9 306.7,142.8 313.3,139.6 320,136.4 326.7,133.1 333.3,129.7 340,126.3 346.7,122.8 353.3,119.2 360,115.5 366.7,111.8 373.3,108 380,104.1 386.7,100.2 393.3,96.1 400,92 406.7,87.8 413.3,83.5 420,79.1 426.7,74.7 433.3,70.1 440,65.5 446.7,60.8 453.3,55.9 460,51" fill="none" stroke="#d0453a" stroke-width="2.5"/>
<polyline points="60,225 66.7,229.2 73.3,233.3 80,237 86.7,240.6 93.3,244 100,247.1 106.7,250.1 113.3,253 120,255.6 126.7,258.1 133.3,260.5 140,262.8 146.7,264.9 153.3,266.9 160,268.7 166.7,270.5 173.3,272.2 180,273.8 186.7,275.2 193.3,276.6 200,278 206.7,279.2 213.3,280.4 220,281.5 226.7,282.6 233.3,283.5 240,284.5 246.7,285.4 253.3,286.2 260,287 266.7,287.7 273.3,288.4 280,289.1 286.7,289.7 293.3,290.3 300,290.8 306.7,291.3 313.3,291.8 320,292.3 326.7,292.7 333.3,293.1 340,293.5 346.7,293.9 353.3,294.2 360,294.6 366.7,294.9 373.3,295.2 380,295.4 386.7,295.7 393.3,295.9 400,296.2 406.7,296.4 413.3,296.6 420,296.8 426.7,297 433.3,297.1 440,297.3 446.7,297.5 453.3,297.6 460,297.7" fill="none" stroke="#3a7bd5" stroke-width="2.5"/>
<circle cx="60" cy="225" r="5" fill="#1d2a25" stroke="none"/>
<text x="52" y="230" text-anchor="end" font-weight="bold">y0</text>
<text x="300" y="175" fill="#d0453a" font-size="14" font-weight="bold">k &gt; 0：增长</text>
<text x="300" y="235" text-anchor="middle" fill="#3a7bd5" font-size="14" font-weight="bold">k &lt; 0：衰减</text>
<text x="300" y="255" text-anchor="middle" fill="#3a7bd5" font-size="13">越来越贴近 t 轴，但碰不到</text>
<text x="480" y="70" font-size="15" font-weight="bold">dy/dt = k·y</text>
<text x="480" y="94" font-size="13">变化快慢与</text>
<text x="480" y="114" font-size="13">现有的量成正比</text>
<text x="480" y="156" font-size="15" font-weight="bold">y = y0·e^(kt)</text>
<text x="480" y="180" font-size="13">y0：开始时的量</text>
</svg>""",
    "正态分布": """<svg viewBox="0 0 640 380" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-ag" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#2f8f5b"/></marker><marker id="gen-ab" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#3a7bd5"/></marker><marker id="gen-ao" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#d08a1d"/></marker></defs>
<polygon points="83.3,280 83.3,277.8 90.6,277.1 97.8,276.1 105,274.9 112.2,273.4 119.4,271.4 126.7,269.1 133.9,266.2 141.1,262.7 148.3,258.5 155.6,253.6 162.8,247.9 170,241.4 177.2,234 184.4,225.8 191.7,216.7 198.9,206.8 206.1,196.2 213.3,185.1 220.6,173.5 227.8,161.7 235,149.9 242.2,138.4 249.4,127.3 256.7,117.1 263.9,107.9 271.1,100 278.3,93.5 285.6,88.8 292.8,85.9 300,85 307.2,85.9 314.4,88.8 321.7,93.5 328.9,100 336.1,107.9 343.3,117.1 350.6,127.3 357.8,138.4 365,149.9 372.2,161.7 379.4,173.5 386.7,185.1 393.9,196.2 401.1,206.8 408.3,216.7 415.6,225.8 422.8,234 430,241.4 437.2,247.9 444.4,253.6 451.7,258.5 458.9,262.7 466.1,266.2 473.3,269.1 480.6,271.4 487.8,273.4 495,274.9 502.2,276.1 509.4,277.1 516.7,277.8 516.7,280" fill="#d08a1d" fill-opacity="0.18" stroke="none"/>
<polygon points="155.6,280 155.6,253.6 160.4,249.9 165.2,245.8 170,241.4 174.8,236.6 179.6,231.4 184.4,225.8 189.3,219.8 194.1,213.5 198.9,206.8 203.7,199.8 208.5,192.6 213.3,185.1 218.1,177.4 223,169.6 227.8,161.7 232.6,153.8 237.4,146 242.2,138.4 247,130.9 251.9,123.8 256.7,117.1 261.5,110.8 266.3,105.1 271.1,100 275.9,95.5 280.7,91.8 285.6,88.8 290.4,86.7 295.2,85.4 300,85 304.8,85.4 309.6,86.7 314.4,88.8 319.3,91.8 324.1,95.5 328.9,100 333.7,105.1 338.5,110.8 343.3,117.1 348.1,123.8 353,130.9 357.8,138.4 362.6,146 367.4,153.8 372.2,161.7 377,169.6 381.9,177.4 386.7,185.1 391.5,192.6 396.3,199.8 401.1,206.8 405.9,213.5 410.7,219.8 415.6,225.8 420.4,231.4 425.2,236.6 430,241.4 434.8,245.8 439.6,249.9 444.4,253.6 444.4,280" fill="#2f8f5b" fill-opacity="0.22" stroke="none"/>
<polygon points="227.8,280 227.8,161.7 230.2,157.8 232.6,153.8 235,149.9 237.4,146 239.8,142.2 242.2,138.4 244.6,134.6 247,130.9 249.4,127.3 251.9,123.8 254.3,120.4 256.7,117.1 259.1,113.9 261.5,110.8 263.9,107.9 266.3,105.1 268.7,102.4 271.1,100 273.5,97.6 275.9,95.5 278.3,93.5 280.7,91.8 283.1,90.2 285.6,88.8 288,87.7 290.4,86.7 292.8,85.9 295.2,85.4 297.6,85.1 300,85 302.4,85.1 304.8,85.4 307.2,85.9 309.6,86.7 312,87.7 314.4,88.8 316.9,90.2 319.3,91.8 321.7,93.5 324.1,95.5 326.5,97.6 328.9,100 331.3,102.4 333.7,105.1 336.1,107.9 338.5,110.8 340.9,113.9 343.3,117.1 345.7,120.4 348.1,123.8 350.6,127.3 353,130.9 355.4,134.6 357.8,138.4 360.2,142.2 362.6,146 365,149.9 367.4,153.8 369.8,157.8 372.2,161.7 372.2,280" fill="#3a7bd5" fill-opacity="0.3" stroke="none"/>
<line x1="40" y1="280" x2="572" y2="280" stroke="#1d2a25" stroke-width="2"/>
<polyline points="40,279.7 46.5,279.6 53,279.4 59.5,279.2 66,279 72.5,278.6 79,278.2 85.5,277.6 92,276.9 98.5,276 105,274.9 111.5,273.5 118,271.9 124.5,269.8 131,267.4 137.5,264.5 144,261.1 150.5,257.1 157,252.5 163.5,247.3 170,241.4 176.5,234.8 183,227.5 189.5,219.5 196,210.8 202.5,201.6 209,191.8 215.5,181.6 222,171.1 228.5,160.5 235,149.9 241.5,139.5 248,129.5 254.5,120.1 261,111.4 267.5,103.7 274,97.2 280.5,91.9 287,88.1 293.5,85.7 300,85 306.5,85.7 313,88.1 319.5,91.9 326,97.2 332.5,103.7 339,111.4 345.5,120.1 352,129.5 358.5,139.5 365,149.9 371.5,160.5 378,171.1 384.5,181.6 391,191.8 397.5,201.6 404,210.8 410.5,219.5 417,227.5 423.5,234.8 430,241.4 436.5,247.3 443,252.5 449.5,257.1 456,261.1 462.5,264.5 469,267.4 475.5,269.8 482,271.9 488.5,273.5 495,274.9 501.5,276 508,276.9 514.5,277.6 521,278.2 527.5,278.6 534,279 540.5,279.2 547,279.4 553.5,279.6 560,279.7" fill="none" stroke="#1d2a25" stroke-width="2.5"/>
<line x1="83.3" y1="280" x2="83.3" y2="286" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="155.6" y1="280" x2="155.6" y2="286" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="227.8" y1="280" x2="227.8" y2="286" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="300" y1="280" x2="300" y2="286" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="372.2" y1="280" x2="372.2" y2="286" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="444.4" y1="280" x2="444.4" y2="286" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="516.7" y1="280" x2="516.7" y2="286" stroke="#1d2a25" stroke-width="1.5"/>
<text x="83.3" y="302" text-anchor="middle" font-size="13">μ-3σ</text>
<text x="155.6" y="302" text-anchor="middle" font-size="13">μ-2σ</text>
<text x="227.8" y="302" text-anchor="middle" font-size="13">μ-σ</text>
<text x="300" y="302" text-anchor="middle" font-size="13">μ</text>
<text x="372.2" y="302" text-anchor="middle" font-size="13">μ+σ</text>
<text x="444.4" y="302" text-anchor="middle" font-size="13">μ+2σ</text>
<text x="516.7" y="302" text-anchor="middle" font-size="13">μ+3σ</text>
<line x1="300" y1="280" x2="300" y2="85" stroke="#1d2a25" stroke-width="1.2" stroke-dasharray="4 4"/>
<text x="263.9" y="182.2" text-anchor="middle" fill="#3a7bd5" font-size="16" font-weight="bold">68%</text>
<line x1="227.8" y1="318" x2="372.2" y2="318" stroke="#3a7bd5" stroke-width="1.5" marker-end="url(#gen-ab)" marker-start="url(#gen-ab)"/>
<text x="380.2" y="323" fill="#3a7bd5" font-size="13">±1σ：约 68%</text>
<line x1="155.6" y1="340" x2="444.4" y2="340" stroke="#2f8f5b" stroke-width="1.5" marker-end="url(#gen-ag)" marker-start="url(#gen-ag)"/>
<text x="452.4" y="345" fill="#2f8f5b" font-size="13">±2σ：约 95%</text>
<line x1="83.3" y1="362" x2="516.7" y2="362" stroke="#d08a1d" stroke-width="1.5" marker-end="url(#gen-ao)" marker-start="url(#gen-ao)"/>
<text x="524.7" y="367" fill="#d08a1d" font-size="13">±3σ：约 99.7%</text>
<text x="40" y="40" font-size="13">μ：平均值（钟形的中线）</text>
<text x="40" y="60" font-size="13">σ：标准差（越大钟越矮越宽）</text>
</svg>""",
    "弧度、弧长与扇形面积": """<svg viewBox="0 0 600 320" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<path d="M170,270 L370,270 A200,200 0 0 0 270,96.8 Z" fill="#3a7bd5" fill-opacity="0.15" stroke="none"/>
<line x1="170" y1="270" x2="370" y2="270" stroke="#1d2a25" stroke-width="2.5"/>
<line x1="170" y1="270" x2="270" y2="96.8" stroke="#1d2a25" stroke-width="2.5"/>
<path d="M370,270 A200,200 0 0 0 270,96.8" fill="none" stroke="#d0453a" stroke-width="4"/>
<path d="M210,270 A40,40 0 0 0 190,235.4" fill="none" stroke="#d08a1d" stroke-width="2"/>
<text x="218" y="254" fill="#d08a1d" font-size="16" font-weight="bold">θ</text>
<text x="270" y="292" text-anchor="middle" font-size="14" font-weight="bold">半径 r</text>
<text x="198" y="158" text-anchor="middle" font-size="15" font-weight="bold">r</text>
<text x="354.9" y="154.5" fill="#d0453a" font-size="15" font-weight="bold">弧长 s</text>
<text x="260" y="210" text-anchor="middle" fill="#3a7bd5" font-size="14">扇形</text>
<text x="420" y="60" font-weight="bold">θ 用弧度：</text>
<text x="420" y="84" font-size="15">θ = s / r</text>
<text x="420" y="120" fill="#d0453a" font-size="15" font-weight="bold">弧长 s = r·θ</text>
<text x="420" y="156" fill="#3a7bd5" font-size="15" font-weight="bold">扇形面积 = r²·θ / 2</text>
<text x="420" y="200" font-size="15">180° = π 弧度</text>
<text x="420" y="222" font-size="13">图中 θ = 60° = π/3</text>
</svg>""",
    "椭圆": """<svg viewBox="0 0 620 360" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<ellipse cx="230" cy="180" rx="180" ry="110" fill="none" stroke="#3a7bd5" stroke-width="2.5"/>
<line x1="30" y1="180" x2="430" y2="180" stroke="#1d2a25" stroke-width="1" stroke-dasharray="3 4"/>
<line x1="230" y1="50" x2="230" y2="310" stroke="#1d2a25" stroke-width="1" stroke-dasharray="3 4"/>
<line x1="230" y1="184" x2="410" y2="184" stroke="#d08a1d" stroke-width="2.5"/>
<text x="360" y="204" text-anchor="middle" fill="#d08a1d" font-size="16" font-weight="bold">a</text>
<line x1="226" y1="180" x2="226" y2="290" stroke="#2f8f5b" stroke-width="2.5"/>
<text x="218" y="249" text-anchor="end" fill="#2f8f5b" font-size="16" font-weight="bold">b</text>
<line x1="230" y1="176" x2="372.5" y2="176" stroke="#d0453a" stroke-width="2.5"/>
<text x="301.2" y="168" text-anchor="middle" fill="#d0453a" font-size="16" font-weight="bold">c</text>
<circle cx="87.5" cy="180" r="5" fill="#d0453a" stroke="none"/>
<circle cx="372.5" cy="180" r="5" fill="#d0453a" stroke="none"/>
<text x="79.5" y="170" text-anchor="end" fill="#d0453a" font-size="14" font-weight="bold">F1</text>
<text x="380.5" y="170" fill="#d0453a" font-size="14" font-weight="bold">F2</text>
<line x1="153.9" y1="80.3" x2="87.5" y2="180" stroke="#1d2a25" stroke-width="1.5" stroke-dasharray="6 4"/>
<line x1="153.9" y1="80.3" x2="372.5" y2="180" stroke="#1d2a25" stroke-width="1.5" stroke-dasharray="6 4"/>
<circle cx="153.9" cy="80.3" r="5" fill="#1d2a25" stroke="none"/>
<text x="147.9" y="70.3" text-anchor="end" font-weight="bold">P</text>
<text x="430" y="50" font-size="15" font-weight="bold">x²/a² + y²/b² = 1</text>
<text x="430" y="92" fill="#d08a1d" font-size="13">a：长半轴</text>
<text x="430" y="112" fill="#2f8f5b" font-size="13">b：短半轴</text>
<text x="430" y="132" fill="#d0453a" font-size="13">c：中心到焦点</text>
<text x="430" y="152" fill="#d0453a" font-size="13">F1、F2：两个焦点</text>
<text x="430" y="184" font-size="15">c = √(a² - b²)</text>
<text x="430" y="210" font-size="15">离心率 e = c / a</text>
<text x="430" y="232" font-size="13">e 越接近 0 越圆</text>
<text x="430" y="260" font-size="13">任一点 P 到两焦点</text>
<text x="430" y="280" font-size="13">距离之和 = 2a</text>
</svg>""",
    "点到直线的距离": """<svg viewBox="0 0 620 340" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#1d2a25"/></marker></defs>
<line x1="60" y1="310" x2="414" y2="310" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<line x1="60" y1="310" x2="60" y2="26" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<text x="414" y="332" text-anchor="end">x</text>
<text x="68" y="30">y</text>
<polyline points="60,139.9 400,310" fill="none" stroke="#3a7bd5" stroke-width="2.5"/>
<text x="77" y="114.4" fill="#3a7bd5" font-size="13">直线 ax + by + c = 0</text>
<line x1="315" y1="118.7" x2="255.5" y2="237.7" stroke="#d0453a" stroke-width="2.5"/>
<circle cx="315" cy="118.7" r="5" fill="#d0453a" stroke="none"/>
<text x="323" y="110.7" fill="#d0453a" font-size="14" font-weight="bold">P(x0, y0)</text>
<circle cx="255.5" cy="237.7" r="3.5" fill="#1d2a25" stroke="none"/>
<text x="249.5" y="257.7" text-anchor="end" font-size="13">垂足</text>
<text x="295.2" y="190.2" fill="#d0453a" font-size="16" font-weight="bold">d</text>
<text x="430" y="70" font-size="13">d = 点到直线的</text>
<text x="430" y="90" font-size="13">最短（垂直）距离</text>
<text x="430" y="130" fill="#d0453a" font-size="14" font-weight="bold">d = |a·x0 + b·y0 + c|</text>
<line x1="430" y1="140" x2="590" y2="140" stroke="#d0453a" stroke-width="1.5"/>
<text x="510" y="160" text-anchor="middle" fill="#d0453a" font-size="14" font-weight="bold">√(a² + b²)</text>
<text x="430" y="204" font-size="13">图中直线 x + 2y - 8 = 0，</text>
<text x="430" y="224" font-size="13">点 P(6, 4.5)：</text>
<text x="430" y="244" font-size="13">d = 7/√5 ≈ 3.13</text>
</svg>""",
    "梯度与梯度下降": """<svg viewBox="0 0 620 340" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#d0453a"/></marker><marker id="gen-ao" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#d08a1d"/></marker></defs>
<ellipse cx="210" cy="180" rx="40" ry="24" fill="none" stroke="#3a7bd5" stroke-width="1.3"/>
<ellipse cx="210" cy="180" rx="80" ry="48" fill="none" stroke="#3a7bd5" stroke-width="1.3"/>
<ellipse cx="210" cy="180" rx="120" ry="72" fill="none" stroke="#3a7bd5" stroke-width="1.3"/>
<ellipse cx="210" cy="180" rx="160" ry="96" fill="none" stroke="#3a7bd5" stroke-width="1.3"/>
<circle cx="210" cy="180" r="6" fill="#2f8f5b" stroke="none"/>
<text x="210" y="220" text-anchor="middle" fill="#2f8f5b" font-size="13">最低点</text>
<line x1="370" y1="120" x2="300" y2="205" stroke="#d0453a" stroke-width="2" marker-end="url(#gen-ar)"/>
<line x1="300" y1="205" x2="250" y2="150" stroke="#d0453a" stroke-width="2" marker-end="url(#gen-ar)"/>
<line x1="250" y1="150" x2="222" y2="186" stroke="#d0453a" stroke-width="2" marker-end="url(#gen-ar)"/>
<circle cx="370" cy="120" r="3.5" fill="#d0453a" stroke="none"/>
<circle cx="300" cy="205" r="3.5" fill="#d0453a" stroke="none"/>
<circle cx="250" cy="150" r="3.5" fill="#d0453a" stroke="none"/>
<circle cx="222" cy="186" r="3.5" fill="#d0453a" stroke="none"/>
<line x1="370" y1="120" x2="414" y2="68" stroke="#d08a1d" stroke-width="2.5" marker-end="url(#gen-ao)"/>
<text x="418" y="62" fill="#d08a1d" font-size="13">∇f（最陡的上坡方向）</text>
<text x="378" y="138" fill="#d0453a" font-size="13">x 起点</text>
<text x="310" y="236" text-anchor="middle" fill="#d0453a" font-size="14" font-weight="bold">-η·∇f</text>
<text x="40" y="320" fill="#3a7bd5" font-size="13">椭圆圈 = 等高线（f 相同的点）</text>
<text x="430" y="150" font-size="13">∇f = (∂f/∂x1, …, ∂f/∂xn)</text>
<text x="430" y="186" font-size="13">每一步：</text>
<text x="430" y="210" fill="#d0453a" font-size="15" font-weight="bold">x ← x - η·∇f</text>
<text x="430" y="236" font-size="13">往梯度的反方向走一小步</text>
<text x="430" y="258" font-size="13">η：步长（学习率）</text>
</svg>""",
    "简谐振动方程": """<svg viewBox="0 0 620 340" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#1d2a25"/></marker><marker id="gen-ag" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#2f8f5b"/></marker><marker id="gen-ao" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#d08a1d"/></marker></defs>
<line x1="60" y1="150" x2="560" y2="150" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<line x1="60" y1="262" x2="60" y2="30" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<text x="558" y="172" text-anchor="end">时间 t</text>
<text x="68" y="36">位移 x</text>
<line x1="60" y1="66.7" x2="520" y2="66.7" stroke="#1d2a25" stroke-width="1" stroke-dasharray="3 4"/>
<line x1="60" y1="233.3" x2="480" y2="233.3" stroke="#1d2a25" stroke-width="1" stroke-dasharray="3 4"/>
<polyline points="60,108.3 63.5,100.4 66.9,93.2 70.4,86.6 73.8,80.9 77.3,76.1 80.7,72.2 84.2,69.3 87.6,67.5 91.1,66.7 94.5,67 98,68.3 101.4,70.7 104.9,74.2 108.4,78.6 111.8,83.9 115.3,90.1 118.7,97 122.2,104.6 125.6,112.8 129.1,121.5 132.5,130.5 136,139.8 139.4,149.3 142.9,158.7 146.4,168 149.8,177.1 153.3,185.9 156.7,194.2 160.2,201.9 163.6,208.9 167.1,215.2 170.5,220.7 174,225.2 177.4,228.8 180.9,231.4 184.3,232.9 187.8,233.3 191.3,232.7 194.7,231 198.2,228.3 201.6,224.6 205.1,219.9 208.5,214.3 212,207.9 215.4,200.7 218.9,192.9 222.3,184.6 225.8,175.8 229.3,166.6 232.7,157.3 236.2,147.8 239.6,138.4 243.1,129.1 246.5,120.1 250,111.5 253.4,103.4 256.9,95.9 260.3,89.1 263.8,83 267.2,77.8 270.7,73.6 274.2,70.3 277.6,68.1 281.1,66.9 284.5,66.7 288,67.7 291.4,69.7 294.9,72.7 298.3,76.8 301.8,81.7 305.2,87.6 308.7,94.2 312.1,101.6 315.6,109.6 319.1,118.1 322.5,127 326,136.2 329.4,145.6 332.9,155.1 336.3,164.5 339.8,173.7 343.2,182.6 346.7,191 350.1,199 353.6,206.3 357.1,212.9 360.5,218.7 364,223.6 367.4,227.5 370.9,230.5 374.3,232.4 377.8,233.3 381.2,233.1 384.7,231.8 388.1,229.5 391.6,226.1 395,221.8 398.5,216.6 402,210.4 405.4,203.6 408.9,196 412.3,187.8 415.8,179.2 419.2,170.2 422.7,160.9 426.1,151.5 429.6,142 433,132.7 436.5,123.6 440,114.8 443.4,106.5 446.9,98.7 450.3,91.6 453.8,85.2 457.2,79.7 460.7,75.1 464.1,71.4 467.6,68.8 471,67.2 474.5,66.7" fill="none" stroke="#3a7bd5" stroke-width="2.5"/>
<line x1="498.5" y1="150" x2="498.5" y2="66.7" stroke="#d08a1d" stroke-width="2" marker-end="url(#gen-ao)" marker-start="url(#gen-ao)"/>
<text x="506.5" y="108.3" fill="#d08a1d" font-size="14" font-weight="bold">振幅 A</text>
<line x1="91.9" y1="56.7" x2="283.2" y2="56.7" stroke="#2f8f5b" stroke-width="2" marker-end="url(#gen-ag)" marker-start="url(#gen-ag)"/>
<text x="187.5" y="48.7" text-anchor="middle" fill="#2f8f5b" font-size="14" font-weight="bold">周期 T = 2π/ω</text>
<circle cx="60" cy="108.3" r="5" fill="#d0453a" stroke="none"/>
<text x="50" y="71.7" text-anchor="end" font-size="13">A</text>
<text x="50" y="238.3" text-anchor="end" font-size="13">-A</text>
<text x="60" y="288" font-size="13">x'' + ω²x = 0：回复的加速度与位移成正比、方向相反</text>
<text x="60" y="308" font-size="13">解：x = A·cos(ωt + φ)    ω：角频率    φ：初相位</text>
<text x="60" y="328" fill="#d0453a" font-size="13">红点：t = 0 时 x = A·cosφ（由 φ 决定从哪里开始）</text>
</svg>""",
    "牛顿迭代法": """<svg viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#1d2a25"/></marker></defs>
<line x1="60" y1="240" x2="494" y2="240" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<line x1="60" y1="290" x2="60" y2="26" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<text x="494" y="262" text-anchor="end">x</text>
<text x="68" y="30">y</text>
<polyline points="60,280 66.6,279.9 73.2,279.7 79.7,279.4 86.3,278.9 92.9,278.2 99.5,277.4 106.1,276.5 112.6,275.4 119.2,274.2 125.8,272.8 132.4,271.3 139,269.7 145.5,267.9 152.1,266 158.7,263.9 165.3,261.7 171.9,259.3 178.4,256.8 185,254.2 191.6,251.4 198.2,248.4 204.8,245.4 211.3,242.1 217.9,238.8 224.5,235.3 231.1,231.6 237.7,227.8 244.2,223.9 250.8,219.8 257.4,215.6 264,211.2 270.6,206.7 277.1,202 283.7,197.2 290.3,192.3 296.9,187.2 303.5,182 310,176.6 316.6,171.1 323.2,165.5 329.8,159.7 336.4,153.7 342.9,147.6 349.5,141.4 356.1,135 362.7,128.5 369.3,121.9 375.8,115.1 382.4,108.1 389,101 395.6,93.8 402.2,86.4 408.7,78.9 415.3,71.2 421.9,63.4 428.5,55.5 435.1,47.4 441.6,39.2 448.2,30.8 454.8,22.3" fill="none" stroke="#3a7bd5" stroke-width="2.5"/>
<line x1="429.6" y1="54.1" x2="277.5" y2="240" stroke="#d0453a" stroke-width="2"/>
<line x1="277.5" y1="201.8" x2="224.4" y2="240" stroke="#d08a1d" stroke-width="2"/>
<line x1="429.6" y1="240" x2="429.6" y2="54.1" stroke="#1d2a25" stroke-width="1.2" stroke-dasharray="4 4"/>
<line x1="277.5" y1="240" x2="277.5" y2="201.8" stroke="#1d2a25" stroke-width="1.2" stroke-dasharray="4 4"/>
<circle cx="429.6" cy="54.1" r="4.5" fill="#d0453a" stroke="none"/>
<circle cx="277.5" cy="201.8" r="4.5" fill="#d08a1d" stroke="none"/>
<circle cx="215.5" cy="240" r="5.5" fill="#2f8f5b" stroke="none"/>
<text x="429.6" y="260" text-anchor="middle" fill="#d0453a" font-weight="bold">x0</text>
<text x="281.5" y="260" fill="#d08a1d" font-weight="bold">x1</text>
<text x="220.4" y="230" text-anchor="end" font-weight="bold">x2</text>
<text x="211.5" y="260" text-anchor="end" fill="#2f8f5b" font-weight="bold">根</text>
<text x="437.6" y="58.1" font-size="13">f(x0)</text>
<text x="302" y="156.7" text-anchor="end" fill="#3a7bd5" font-size="13">y = f(x)</text>
<text x="500" y="70" font-size="13">在 x0 处画切线，</text>
<text x="500" y="90" font-size="13">切线碰到 x 轴</text>
<text x="500" y="110" font-size="13">的地方就是 x1</text>
<text x="500" y="150" fill="#d0453a" font-size="13" font-weight="bold">x1 = x0 - f(x0)/f'(x0)</text>
<text x="500" y="190" font-size="13">再从 x1 重复，</text>
<text x="500" y="210" font-size="13">很快逼近真正的根</text>
<text x="500" y="250" font-size="13">f'(x0)：切线斜率</text>
</svg>""",
    "概率的加法与乘法公式": """<svg viewBox="0 0 600 340" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<rect x="30" y="40" width="360" height="250" fill="none" stroke="#1d2a25" stroke-width="1.5"/>
<text x="40" y="62" font-size="13">全部可能 Ω</text>
<circle cx="160" cy="165" r="95" fill="#3a7bd5" fill-opacity="0.2" stroke="#3a7bd5" stroke-width="2.5"/>
<circle cx="265" cy="165" r="95" fill="#d0453a" fill-opacity="0.2" stroke="#d0453a" stroke-width="2.5"/>
<text x="110" y="170" text-anchor="middle" fill="#3a7bd5" font-size="18" font-weight="bold">A</text>
<text x="315" y="170" text-anchor="middle" fill="#d0453a" font-size="18" font-weight="bold">B</text>
<text x="212" y="160" text-anchor="middle" font-size="14" font-weight="bold">A∩B</text>
<text x="212" y="180" text-anchor="middle" font-size="13">（重叠）</text>
<text x="410" y="70" font-size="15" font-weight="bold">P(A∪B)</text>
<text x="410" y="94" font-size="14">= P(A) + P(B) - P(A∩B)</text>
<text x="410" y="124" font-size="13">重叠部分被算了两次，</text>
<text x="410" y="144" font-size="13">所以要减去一次</text>
<text x="410" y="190" font-size="15" font-weight="bold">独立时：</text>
<text x="410" y="214" font-size="14">P(A∩B) = P(A)·P(B)</text>
<text x="410" y="240" font-size="13">（一件事发生与否</text>
<text x="410" y="260" font-size="13">不影响另一件）</text>
<text x="210" y="316" text-anchor="middle" font-size="13">面积代表概率，整个方框 = 1</text>
</svg>""",
    "极坐标": """<svg viewBox="0 0 600 340" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#1d2a25"/></marker></defs>
<line x1="60" y1="290" x2="400" y2="290" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<line x1="90" y1="320" x2="90" y2="40" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<text x="398" y="312" text-anchor="end">x 轴</text>
<text x="98" y="50">y 轴</text>
<line x1="90" y1="290" x2="279.1" y2="142.2" stroke="#d0453a" stroke-width="3"/>
<circle cx="279.1" cy="142.2" r="5.5" fill="#d0453a" stroke="none"/>
<text x="287.1" y="134.2" fill="#d0453a" font-size="16" font-weight="bold">P</text>
<line x1="279.1" y1="142.2" x2="279.1" y2="290" stroke="#2f8f5b" stroke-width="2" stroke-dasharray="6 4"/>
<line x1="90" y1="292" x2="279.1" y2="292" stroke="#3a7bd5" stroke-width="3"/>
<path d="M140,290 A50,50 0 0 0 129.4,259.2" fill="none" stroke="#d08a1d" stroke-width="2"/>
<text x="148" y="276" fill="#d08a1d" font-size="16" font-weight="bold">θ</text>
<text x="176.6" y="208.1" text-anchor="end" fill="#d0453a" font-size="16" font-weight="bold">r</text>
<text x="184.6" y="312" text-anchor="middle" fill="#3a7bd5" font-size="14" font-weight="bold">x = r·cosθ</text>
<text x="287.1" y="246.1" fill="#2f8f5b" font-size="14" font-weight="bold">y = r·sinθ</text>
<text x="82" y="308" text-anchor="end" font-weight="bold">O</text>
<text x="420" y="80" font-size="14" font-weight="bold">极坐标 (r, θ)：</text>
<text x="420" y="104" fill="#d0453a" font-size="13">r：离原点 O 多远</text>
<text x="420" y="124" fill="#d08a1d" font-size="13">θ：从 x 轴转过多少角</text>
<text x="420" y="170" font-size="14" font-weight="bold">换成直角坐标：</text>
<text x="420" y="194" fill="#3a7bd5" font-size="14">x = r·cosθ</text>
<text x="420" y="216" fill="#2f8f5b" font-size="14">y = r·sinθ</text>
</svg>""",
    "分压公式": """<svg viewBox="0 0 620 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-ag" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#2f8f5b"/></marker><marker id="gen-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#d0453a"/></marker></defs>
<line x1="80" y1="70" x2="80" y2="152" stroke="#1d2a25" stroke-width="2"/>
<line x1="80" y1="188" x2="80" y2="270" stroke="#1d2a25" stroke-width="2"/>
<circle cx="80" cy="170" r="18" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<text x="80" y="167" text-anchor="middle" font-size="14">+</text>
<text x="80" y="183" text-anchor="middle" font-size="14">−</text>
<polyline points="80,70 250,70" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="80,270 340,270" fill="none" stroke="#1d2a25" stroke-width="2"/>
<line x1="250" y1="70" x2="250" y2="97" stroke="#1d2a25" stroke-width="2"/>
<rect x="242" y="97" width="16" height="46" fill="#ffffff" stroke="#3a7bd5" stroke-width="2"/>
<line x1="250" y1="143" x2="250" y2="170" stroke="#1d2a25" stroke-width="2"/>
<line x1="250" y1="170" x2="250" y2="197" stroke="#1d2a25" stroke-width="2"/>
<rect x="242" y="197" width="16" height="46" fill="#ffffff" stroke="#2f8f5b" stroke-width="2"/>
<line x1="250" y1="243" x2="250" y2="270" stroke="#1d2a25" stroke-width="2"/>
<polyline points="250,170 340,170" fill="none" stroke="#1d2a25" stroke-width="2"/>
<circle cx="250" cy="170" r="3.5" fill="#1d2a25" stroke="none"/>
<circle cx="250" cy="270" r="3.5" fill="#1d2a25" stroke="none"/>
<circle cx="340" cy="170" r="5" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<circle cx="340" cy="270" r="5" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<line x1="140" y1="56" x2="200" y2="56" stroke="#d0453a" stroke-width="2" marker-end="url(#gen-ar)"/>
<text x="170" y="46" text-anchor="middle" fill="#d0453a" font-size="13">电流 I</text>
<text x="40" y="175" text-anchor="end" font-size="15" font-weight="bold">Uin</text>
<text x="268" y="125" fill="#3a7bd5" font-size="15" font-weight="bold">R1</text>
<text x="268" y="225" fill="#2f8f5b" font-size="15" font-weight="bold">R2</text>
<text x="350" y="166">+</text>
<text x="350" y="280">−</text>
<line x1="372" y1="180" x2="372" y2="260" stroke="#2f8f5b" stroke-width="1.5" marker-end="url(#gen-ag)" marker-start="url(#gen-ag)"/>
<text x="380" y="225" fill="#2f8f5b" font-size="15" font-weight="bold">Uout</text>
<text x="440" y="70" font-size="13">同一个电流 I</text>
<text x="440" y="90" font-size="13">依次流过 R1 和 R2</text>
<text x="440" y="130" font-size="13">电压按电阻大小分：</text>
<text x="440" y="164" font-size="15" font-weight="bold">Uout = Uin·R2</text>
<line x1="440" y1="174" x2="590" y2="174" stroke="#1d2a25" stroke-width="1.5"/>
<text x="515" y="194" text-anchor="middle" font-size="15" font-weight="bold">R1 + R2</text>
<text x="440" y="236" font-size="13">R1 = R2 时，</text>
<text x="440" y="256" font-size="13">Uout 正好是 Uin 的一半</text>
</svg>""",
    "电容的基本关系": """<svg viewBox="0 0 620 340" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#d0453a"/></marker><marker id="gen-ao" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#d08a1d"/></marker></defs>
<rect x="194" y="80" width="8" height="150" fill="#d0453a" fill-opacity="0.6" stroke="#1d2a25" stroke-width="1"/>
<rect x="258" y="80" width="8" height="150" fill="#3a7bd5" fill-opacity="0.6" stroke="#1d2a25" stroke-width="1"/>
<text x="183" y="105" text-anchor="middle" fill="#d0453a" font-size="16" font-weight="bold">+</text>
<text x="277" y="105" text-anchor="middle" fill="#3a7bd5" font-size="16" font-weight="bold">−</text>
<line x1="206" y1="100" x2="254" y2="100" stroke="#d08a1d" stroke-width="1.2" marker-end="url(#gen-ao)"/>
<text x="183" y="140" text-anchor="middle" fill="#d0453a" font-size="16" font-weight="bold">+</text>
<text x="277" y="140" text-anchor="middle" fill="#3a7bd5" font-size="16" font-weight="bold">−</text>
<line x1="206" y1="135" x2="254" y2="135" stroke="#d08a1d" stroke-width="1.2" marker-end="url(#gen-ao)"/>
<text x="183" y="175" text-anchor="middle" fill="#d0453a" font-size="16" font-weight="bold">+</text>
<text x="277" y="175" text-anchor="middle" fill="#3a7bd5" font-size="16" font-weight="bold">−</text>
<line x1="206" y1="170" x2="254" y2="170" stroke="#d08a1d" stroke-width="1.2" marker-end="url(#gen-ao)"/>
<text x="183" y="210" text-anchor="middle" fill="#d0453a" font-size="16" font-weight="bold">+</text>
<text x="277" y="210" text-anchor="middle" fill="#3a7bd5" font-size="16" font-weight="bold">−</text>
<line x1="206" y1="205" x2="254" y2="205" stroke="#d08a1d" stroke-width="1.2" marker-end="url(#gen-ao)"/>
<text x="160" y="76" text-anchor="end" fill="#d0453a" font-size="15" font-weight="bold">+Q</text>
<text x="300" y="76" fill="#3a7bd5" font-size="15" font-weight="bold">−Q</text>
<text x="230" y="252" text-anchor="middle" fill="#d08a1d" font-size="13">电场</text>
<polyline points="198,230 198,250" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="262,230 262,250" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="198,250 198,290 220,290" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="262,250 262,290 240,290" fill="none" stroke="#1d2a25" stroke-width="2"/>
<line x1="220" y1="274" x2="220" y2="306" stroke="#1d2a25" stroke-width="3"/>
<line x1="240" y1="280" x2="240" y2="300" stroke="#1d2a25" stroke-width="4"/>
<text x="214" y="274" text-anchor="end" font-size="14">+</text>
<text x="230" y="326" text-anchor="middle" font-size="13">电源电压 U</text>
<line x1="184" y1="288" x2="184" y2="244" stroke="#d0453a" stroke-width="2" marker-end="url(#gen-ar)"/>
<text x="176" y="270" text-anchor="end" fill="#d0453a" font-size="13">充电电流 i</text>
<text x="230" y="46" text-anchor="middle" font-size="13">电容 C（两块靠近的金属板）</text>
<text x="380" y="80" font-size="15" font-weight="bold">Q = C·U</text>
<text x="380" y="102" font-size="13">板上电荷与电压成正比</text>
<text x="380" y="148" font-size="15" font-weight="bold">i = C·dU/dt</text>
<text x="380" y="170" font-size="13">电压变得越快，电流越大</text>
<text x="380" y="190" font-size="13">（电压不变时没有电流）</text>
<text x="380" y="236" font-size="15" font-weight="bold">E = C·U² / 2</text>
<text x="380" y="258" font-size="13">储存在电场里的能量</text>
</svg>""",
    "RC 时间常数": """<svg viewBox="0 0 640 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#1d2a25"/></marker></defs>
<line x1="70" y1="290" x2="484" y2="290" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<line x1="70" y1="290" x2="70" y2="56" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<text x="484" y="312" text-anchor="end">时间 t</text>
<text x="78" y="60">电容电压 U</text>
<line x1="70" y1="98.7" x2="470" y2="98.7" stroke="#1d2a25" stroke-width="1.2" stroke-dasharray="5 4"/>
<text x="62" y="103.7" text-anchor="end" font-weight="bold">U0</text>
<polyline points="70,290 136.7,98.7" fill="none" stroke="#d08a1d" stroke-width="1.5" stroke-dasharray="6 4"/>
<polyline points="70,290 76.7,271.8 83.3,255.3 90,240.4 96.7,226.9 103.3,214.7 110,203.7 116.7,193.7 123.3,184.7 130,176.5 136.7,169.1 143.3,162.4 150,156.3 156.7,150.8 163.3,145.9 170,141.4 176.7,137.3 183.3,133.6 190,130.3 196.7,127.3 203.3,124.6 210,122.1 216.7,119.9 223.3,117.9 230,116.1 236.7,114.4 243.3,112.9 250,111.6 256.7,110.3 263.3,109.2 270,108.2 276.7,107.3 283.3,106.5 290,105.8 296.7,105.1 303.3,104.5 310,103.9 316.7,103.4 323.3,103 330,102.6 336.7,102.2 343.3,101.9 350,101.6 356.7,101.3 363.3,101 370,100.8 376.7,100.6 383.3,100.4 390,100.3 396.7,100.1 403.3,100 410,99.9 416.7,99.8 423.3,99.7 430,99.6 436.7,99.5 443.3,99.4 450,99.3 456.7,99.3 463.3,99.2 470,99.2" fill="none" stroke="#3a7bd5" stroke-width="2.5"/>
<line x1="136.7" y1="290" x2="136.7" y2="169.1" stroke="#d0453a" stroke-width="1.5" stroke-dasharray="4 4"/>
<line x1="70" y1="169.1" x2="136.7" y2="169.1" stroke="#d0453a" stroke-width="1.5" stroke-dasharray="4 4"/>
<circle cx="136.7" cy="169.1" r="5" fill="#d0453a" stroke="none"/>
<text x="62" y="174.1" text-anchor="end" fill="#d0453a" font-size="13">63%</text>
<text x="136.7" y="310" text-anchor="middle" fill="#d0453a" font-size="15" font-weight="bold">τ</text>
<text x="203.3" y="310" text-anchor="middle" font-size="13">2τ</text>
<text x="270" y="310" text-anchor="middle" font-size="13">3τ</text>
<text x="403.3" y="310" text-anchor="middle" font-size="13">5τ</text>
<line x1="403.3" y1="290" x2="403.3" y2="100" stroke="#1d2a25" stroke-width="1" stroke-dasharray="3 4"/>
<text x="403.3" y="80" text-anchor="middle" font-size="13">约 99%</text>
<text x="140" y="88.7" fill="#d08a1d" font-size="13">起点切线在 τ 处到达 U0</text>
<text x="490" y="80" font-size="16" font-weight="bold">τ = R·C</text>
<text x="490" y="104" font-size="13">R 单位欧，C 单位法，</text>
<text x="490" y="124" font-size="13">τ 单位秒</text>
<text x="490" y="168" font-size="13">充电：</text>
<text x="490" y="190" fill="#3a7bd5" font-size="13" font-weight="bold">U = U0·(1 - e^(-t/τ))</text>
<text x="490" y="232" font-size="13">1 个 τ 充到 63%，</text>
<text x="490" y="252" font-size="13">约 5 个 τ 基本充满</text>
</svg>""",
    "容抗与感抗": """<svg viewBox="0 0 640 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#1d2a25"/></marker></defs>
<line x1="70" y1="290" x2="484" y2="290" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<line x1="70" y1="290" x2="70" y2="46" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<text x="484" y="312" text-anchor="end">频率 f</text>
<text x="78" y="50">电抗 X（欧）</text>
<polyline points="70,290 76.7,286.6 83.3,283.1 90,279.6 96.7,276.2 103.3,272.8 110,269.3 116.7,265.9 123.3,262.4 130,258.9 136.7,255.5 143.3,252.1 150,248.6 156.7,245.2 163.3,241.7 170,238.2 176.7,234.8 183.3,231.3 190,227.9 196.7,224.4 203.3,221 210,217.6 216.7,214.1 223.3,210.6 230,207.2 236.7,203.8 243.3,200.3 250,196.9 256.7,193.4 263.3,190 270,186.5 276.7,183.1 283.3,179.6 290,176.2 296.7,172.7 303.3,169.2 310,165.8 316.7,162.3 323.3,158.9 330,155.4 336.7,152 343.3,148.6 350,145.1 356.7,141.7 363.3,138.2 370,134.8 376.7,131.3 383.3,127.9 390,124.4 396.7,121 403.3,117.5 410,114 416.7,110.6 423.3,107.1 430,103.7 436.7,100.2 443.3,96.8 450,93.3 456.7,89.9 463.3,86.4 470,83" fill="none" stroke="#d0453a" stroke-width="2.5"/>
<polyline points="152,65.6 157.3,79.2 162.6,91.3 167.9,102.1 173.2,111.7 178.5,120.4 183.8,128.3 189.1,135.5 194.4,142.1 199.7,148.1 205,153.7 210.3,158.9 215.6,163.6 220.9,168.1 226.2,172.2 231.5,176.1 236.8,179.7 242.1,183.1 247.4,186.3 252.7,189.3 258,192.1 263.3,194.8 268.6,197.4 273.9,199.8 279.2,202 284.5,204.2 289.8,206.3 295.1,208.3 300.4,210.1 305.7,211.9 311,213.7 316.3,215.3 321.6,216.9 326.9,218.4 332.2,219.8 337.5,221.2 342.8,222.6 348.1,223.8 353.4,225.1 358.7,226.3 364,227.4 369.3,228.5 374.6,229.6 379.9,230.6 385.2,231.6 390.5,232.6 395.8,233.5 401.1,234.4 406.4,235.3 411.7,236.2 417,237 422.3,237.8 427.6,238.5 432.9,239.3 438.2,240 443.5,240.7 448.8,241.4 454.1,242.1 459.4,242.7 464.7,243.4 470,244" fill="none" stroke="#3a7bd5" stroke-width="2.5"/>
<line x1="258.6" y1="290" x2="258.6" y2="192.4" stroke="#1d2a25" stroke-width="1.2" stroke-dasharray="4 4"/>
<circle cx="258.6" cy="192.4" r="5" fill="#1d2a25" stroke="none"/>
<text x="258.6" y="310" text-anchor="middle" font-weight="bold">f0</text>
<text x="454" y="77.3" text-anchor="end" fill="#d0453a" font-size="14" font-weight="bold">感抗 XL</text>
<text x="454" y="230.2" text-anchor="end" fill="#3a7bd5" font-size="14" font-weight="bold">容抗 Xc</text>
<text x="266.6" y="269.3" font-size="13">两者相等：谐振</text>
<text x="490" y="70" fill="#d0453a" font-size="15" font-weight="bold">XL = 2π·f·L</text>
<text x="490" y="92" fill="#d0453a" font-size="13">频率越高，电感越“堵”</text>
<text x="490" y="140" fill="#3a7bd5" font-size="15" font-weight="bold">Xc = 1/(2π·f·C)</text>
<text x="490" y="162" fill="#3a7bd5" font-size="13">频率越高，电容越“通”</text>
<text x="490" y="204" font-size="13">直流（f = 0）：</text>
<text x="490" y="224" font-size="13">电感相当于导线，</text>
<text x="490" y="244" font-size="13">电容相当于断路</text>
</svg>""",
    "LC 谐振频率": """<svg viewBox="0 0 620 320" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-ao" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#d08a1d"/></marker></defs>
<polyline points="120,70 300,70" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="120,250 300,250" fill="none" stroke="#1d2a25" stroke-width="2"/>
<line x1="120" y1="70" x2="120" y2="155" stroke="#1d2a25" stroke-width="2"/>
<line x1="120" y1="165" x2="120" y2="250" stroke="#1d2a25" stroke-width="2"/>
<line x1="105" y1="155" x2="135" y2="155" stroke="#3a7bd5" stroke-width="3"/>
<line x1="105" y1="165" x2="135" y2="165" stroke="#3a7bd5" stroke-width="3"/>
<line x1="300" y1="70" x2="300" y2="120" stroke="#1d2a25" stroke-width="2"/>
<path d="M300,120 a10,10 0 0 1 0,20 a10,10 0 0 1 0,20 a10,10 0 0 1 0,20 a10,10 0 0 1 0,20" fill="none" stroke="#d0453a" stroke-width="2"/>
<line x1="300" y1="200" x2="300" y2="250" stroke="#1d2a25" stroke-width="2"/>
<text x="98" y="165" text-anchor="end" fill="#3a7bd5" font-size="16" font-weight="bold">C</text>
<text x="330" y="165" fill="#d0453a" font-size="16" font-weight="bold">L</text>
<path d="M162.4,187.5 A55,55 0 0 0 257.6,187.5" fill="none" stroke="#d08a1d" stroke-width="2" marker-end="url(#gen-ao)"/>
<path d="M257.6,132.5 A55,55 0 0 0 162.4,132.5" fill="none" stroke="#d08a1d" stroke-width="2" marker-end="url(#gen-ao)"/>
<text x="210" y="165" text-anchor="middle" fill="#d08a1d" font-size="13">电流来回</text>
<text x="210" y="284" text-anchor="middle" font-size="13">电容的电场能 ⇄ 电感的磁场能</text>
<text x="210" y="304" text-anchor="middle" font-size="13">像秋千一样来回交换</text>
<text x="400" y="80" font-size="15" font-weight="bold">f0 = 1 / (2π·√(L·C))</text>
<text x="400" y="120" font-size="13">L 单位亨，C 单位法</text>
<text x="400" y="160" font-size="13">L、C 越大，摆得越慢，</text>
<text x="400" y="180" font-size="13">f0 越低</text>
<text x="400" y="220" font-size="13">收音机调台：改变 C，</text>
<text x="400" y="240" font-size="13">让 f0 对准电台频率</text>
</svg>""",
    "戴维南定理": """<svg viewBox="0 0 640 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<rect x="40" y="70" width="170" height="150" fill="#3a7bd5" fill-opacity="0.1" rx="10" stroke="#1d2a25" stroke-width="2"/>
<text x="125" y="135" text-anchor="middle" font-size="14" font-weight="bold">任意线性网络</text>
<text x="125" y="158" text-anchor="middle" font-size="13">（电源 + 电阻）</text>
<polyline points="210,110 250,110" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="210,180 250,180" fill="none" stroke="#1d2a25" stroke-width="2"/>
<circle cx="255" cy="110" r="5" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<circle cx="255" cy="180" r="5" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<text x="262" y="106" font-weight="bold">a</text>
<text x="262" y="196" font-weight="bold">b</text>
<text x="320" y="152" text-anchor="middle" font-size="30" font-weight="bold">=</text>
<line x1="400" y1="110" x2="400" y2="127" stroke="#1d2a25" stroke-width="2"/>
<line x1="400" y1="163" x2="400" y2="180" stroke="#1d2a25" stroke-width="2"/>
<circle cx="400" cy="145" r="18" fill="#ffffff" stroke="#d08a1d" stroke-width="2"/>
<text x="400" y="142" text-anchor="middle" fill="#d08a1d" font-size="14">+</text>
<text x="400" y="158" text-anchor="middle" fill="#d08a1d" font-size="14">−</text>
<polyline points="400,110 430,110" fill="none" stroke="#1d2a25" stroke-width="2"/>
<line x1="430" y1="110" x2="462" y2="110" stroke="#1d2a25" stroke-width="2"/>
<rect x="462" y="102" width="46" height="16" fill="#ffffff" stroke="#2f8f5b" stroke-width="2"/>
<line x1="508" y1="110" x2="540" y2="110" stroke="#1d2a25" stroke-width="2"/>
<polyline points="400,180 560,180" fill="none" stroke="#1d2a25" stroke-width="2"/>
<circle cx="565" cy="110" r="5" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<circle cx="565" cy="180" r="5" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<text x="572" y="106" font-weight="bold">a</text>
<text x="572" y="196" font-weight="bold">b</text>
<text x="376" y="150" text-anchor="end" fill="#d08a1d" font-size="15" font-weight="bold">Uth</text>
<text x="485" y="92" text-anchor="middle" fill="#2f8f5b" font-size="15" font-weight="bold">Rth</text>
<text x="320" y="250" text-anchor="middle" fill="#d08a1d" font-size="13">Uth：a、b 断开时量到的电压（开路电压）</text>
<text x="320" y="272" text-anchor="middle" fill="#2f8f5b" font-size="13">Rth：把网络里的电源都置零后，从 a、b 看进去的电阻</text>
<text x="320" y="40" text-anchor="middle" font-size="13">对外面接在 a、b 上的东西来说，两边一模一样</text>
</svg>""",
    "理想变压器": """<svg viewBox="0 0 640 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-ab" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#3a7bd5"/></marker><marker id="gen-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#d0453a"/></marker><marker id="gen-ao" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#d08a1d"/></marker></defs>
<polygon points="185,70 415,70 415,250 185,250" fill="#9aa5a0" fill-opacity="0.35" stroke="#1d2a25" stroke-width="1"/>
<rect x="235" y="95" width="130" height="130" fill="#ffffff" stroke="#1d2a25" stroke-width="1"/>
<ellipse cx="210" cy="104" rx="26" ry="6" fill="none" stroke="#d0453a" stroke-width="2"/>
<ellipse cx="210" cy="120" rx="26" ry="6" fill="none" stroke="#d0453a" stroke-width="2"/>
<ellipse cx="210" cy="136" rx="26" ry="6" fill="none" stroke="#d0453a" stroke-width="2"/>
<ellipse cx="210" cy="152" rx="26" ry="6" fill="none" stroke="#d0453a" stroke-width="2"/>
<ellipse cx="210" cy="168" rx="26" ry="6" fill="none" stroke="#d0453a" stroke-width="2"/>
<ellipse cx="210" cy="184" rx="26" ry="6" fill="none" stroke="#d0453a" stroke-width="2"/>
<ellipse cx="210" cy="200" rx="26" ry="6" fill="none" stroke="#d0453a" stroke-width="2"/>
<ellipse cx="210" cy="216" rx="26" ry="6" fill="none" stroke="#d0453a" stroke-width="2"/>
<ellipse cx="390" cy="136" rx="26" ry="6" fill="none" stroke="#3a7bd5" stroke-width="2"/>
<ellipse cx="390" cy="152" rx="26" ry="6" fill="none" stroke="#3a7bd5" stroke-width="2"/>
<ellipse cx="390" cy="168" rx="26" ry="6" fill="none" stroke="#3a7bd5" stroke-width="2"/>
<ellipse cx="390" cy="184" rx="26" ry="6" fill="none" stroke="#3a7bd5" stroke-width="2"/>
<polyline points="184,104 90,104" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="184,216 90,216" fill="none" stroke="#1d2a25" stroke-width="2"/>
<circle cx="85" cy="104" r="5" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<circle cx="85" cy="216" r="5" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<polyline points="416,136 510,136" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="416,184 510,184" fill="none" stroke="#1d2a25" stroke-width="2"/>
<circle cx="515" cy="136" r="5" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<circle cx="515" cy="184" r="5" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<line x1="110" y1="90" x2="160" y2="90" stroke="#d0453a" stroke-width="2" marker-end="url(#gen-ar)"/>
<text x="135" y="82" text-anchor="middle" fill="#d0453a" font-size="14" font-weight="bold">I1</text>
<line x1="480" y1="122" x2="440" y2="122" stroke="#3a7bd5" stroke-width="2" marker-end="url(#gen-ab)"/>
<text x="460" y="114" text-anchor="middle" fill="#3a7bd5" font-size="14" font-weight="bold">I2</text>
<line x1="70" y1="114" x2="70" y2="206" stroke="#d0453a" stroke-width="1.5" marker-end="url(#gen-ar)" marker-start="url(#gen-ar)"/>
<text x="62" y="165" text-anchor="end" fill="#d0453a" font-size="15" font-weight="bold">U1</text>
<line x1="530" y1="146" x2="530" y2="174" stroke="#3a7bd5" stroke-width="1.5" marker-end="url(#gen-ab)" marker-start="url(#gen-ab)"/>
<text x="540" y="165" fill="#3a7bd5" font-size="15" font-weight="bold">U2</text>
<text x="210" y="270" text-anchor="middle" fill="#d0453a" font-size="13">原线圈 N1 匝</text>
<text x="390" y="270" text-anchor="middle" fill="#3a7bd5" font-size="13">副线圈 N2 匝</text>
<line x1="250" y1="82" x2="350" y2="82" stroke="#d08a1d" stroke-width="2" marker-end="url(#gen-ao)"/>
<line x1="350" y1="238" x2="250" y2="238" stroke="#d08a1d" stroke-width="2" marker-end="url(#gen-ao)"/>
<text x="300" y="62" text-anchor="middle" fill="#d08a1d" font-size="13">铁芯里的磁通 Φ</text>
<text x="300" y="165" text-anchor="middle" font-size="13">铁芯</text>
<text x="320" y="298" text-anchor="middle" font-size="15" font-weight="bold">U1 / U2 = N1 / N2</text>
<text x="320" y="320" text-anchor="middle" font-size="13">I1 / I2 = N2 / N1（输入功率 = 输出功率）</text>
</svg>""",
    "二极管方程（肖克利方程）": """<svg viewBox="0 0 640 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#1d2a25"/></marker><marker id="gen-ab" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#3a7bd5"/></marker></defs>
<line x1="60" y1="205.6" x2="474" y2="205.6" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<line x1="260" y1="250" x2="260" y2="36" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<text x="268" y="40">电流 I</text>
<text x="474" y="195.6" text-anchor="end">电压 U</text>
<polyline points="60,214.4 63.3,214.4 66.7,214.4 70,214.4 73.3,214.4 76.7,214.4 80,214.4 83.3,214.4 86.7,214.4 90,214.4 93.3,214.4 96.7,214.4 100,214.4 103.3,214.4 106.7,214.4 110,214.4 113.3,214.4 116.7,214.4 120,214.4 123.3,214.4 126.7,214.4 130,214.4 133.3,214.4 136.7,214.4 140,214.4 143.4,214.4 146.7,214.4 150,214.4 153.4,214.4 156.7,214.4 160,214.4 163.4,214.4 166.7,214.4 170,214.4 173.4,214.4 176.7,214.4 180,214.4 183.4,214.4 186.7,214.4 190,214.4 193.4,214.4 196.7,214.4 200,214.4 203.4,214.4 206.7,214.4 210,214.4 213.4,214.4 216.7,214.3 220,214.3 223.4,214.2 226.7,214.1 230,214 233.4,213.8 236.7,213.6 240,213.2 243.4,212.8 246.7,212.1 250,211.2 253.4,209.9 256.7,208.1 260,205.6 263.4,205.5 266.7,205.5 270,205.5 273.4,205.5 276.7,205.5 280,205.4 283.4,205.4 286.7,205.3 290,205.3 293.4,205.2 296.7,205.1 300,205 303.4,204.9 306.7,204.7 310.1,204.5 313.4,204.2 316.7,203.9 320.1,203.6 323.4,203.1 326.7,202.6 330.1,202 333.4,201.2 336.7,200.2 340.1,199 343.4,197.6 346.7,195.9 350.1,193.8 353.4,191.2 356.7,188.1 360.1,184.3 363.4,179.7 366.7,174 370.1,167.2 373.4,158.9 376.7,148.8 380.1,136.4 383.4,121.4 386.7,103.2 390.1,81 393.4,54.4" fill="none" stroke="#3a7bd5" stroke-width="2.5"/>
<line x1="380" y1="205.6" x2="380" y2="211.6" stroke="#1d2a25" stroke-width="1.5"/>
<text x="380" y="227.6" text-anchor="middle" font-size="13">约 0.6 V</text>
<text x="240" y="118" text-anchor="end" fill="#3a7bd5" font-size="13">正向：过了约 0.6 V，</text>
<text x="240" y="138" text-anchor="end" fill="#3a7bd5" font-size="13">电流按指数猛增</text>
<line x1="246" y1="128" x2="376" y2="131.5" stroke="#3a7bd5" stroke-width="1.2" marker-end="url(#gen-ab)"/>
<text x="160" y="239.6" text-anchor="middle" fill="#3a7bd5" font-size="13">反向：只有极小的 -Is</text>
<text x="160" y="259.6" text-anchor="middle" fill="#3a7bd5" font-size="13">（图中放大了）</text>
<line x1="70" y1="52" x2="94" y2="52" stroke="#1d2a25" stroke-width="2"/>
<polygon points="94,40 94,64 118,52" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<line x1="118" y1="40" x2="118" y2="64" stroke="#1d2a25" stroke-width="2.5"/>
<line x1="118" y1="52" x2="142" y2="52" stroke="#1d2a25" stroke-width="2"/>
<text x="106" y="86" text-anchor="middle" font-size="13">电流只顺着三角形方向走</text>
<text x="490" y="70" font-size="13" font-weight="bold">I = Is·(e^(U/(n·VT)) - 1)</text>
<text x="490" y="110" font-size="13">Is：反向饱和电流</text>
<text x="490" y="130" font-size="13">（纳安级甚至更小）</text>
<text x="490" y="162" font-size="13">n：约 1 到 2</text>
<text x="490" y="194" font-size="13">VT：热电压，</text>
<text x="490" y="214" font-size="13">室温约 26 mV</text>
<text x="490" y="254" font-size="13">曲线按硅二极管画</text>
</svg>""",
    "三极管电流关系": """<svg viewBox="0 0 620 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#1d2a25"/></marker><marker id="gen-ag" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#2f8f5b"/></marker><marker id="gen-ab" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#3a7bd5"/></marker><marker id="gen-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#d0453a"/></marker></defs>
<circle cx="230" cy="170" r="52" fill="none" stroke="#1d2a25" stroke-width="2"/>
<line x1="216" y1="140" x2="216" y2="200" stroke="#1d2a25" stroke-width="4"/>
<line x1="130" y1="170" x2="216" y2="170" stroke="#1d2a25" stroke-width="2"/>
<line x1="216" y1="158" x2="252" y2="130" stroke="#1d2a25" stroke-width="2"/>
<line x1="252" y1="130" x2="252" y2="50" stroke="#1d2a25" stroke-width="2"/>
<line x1="216" y1="182" x2="252" y2="210" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<line x1="252" y1="210" x2="252" y2="290" stroke="#1d2a25" stroke-width="2"/>
<text x="126" y="175" text-anchor="end" font-size="13">B 基极</text>
<text x="242" y="66" text-anchor="end" font-size="13">C 集电极</text>
<text x="242" y="286" text-anchor="end" font-size="13">E 发射极</text>
<line x1="140" y1="156" x2="190" y2="156" stroke="#3a7bd5" stroke-width="2.5" marker-end="url(#gen-ab)"/>
<text x="165" y="148" text-anchor="middle" fill="#3a7bd5" font-size="15" font-weight="bold">Ib</text>
<line x1="270" y1="60" x2="270" y2="110" stroke="#d0453a" stroke-width="2.5" marker-end="url(#gen-ar)"/>
<text x="278" y="90" fill="#d0453a" font-size="15" font-weight="bold">Ic</text>
<line x1="270" y1="230" x2="270" y2="280" stroke="#2f8f5b" stroke-width="2.5" marker-end="url(#gen-ag)"/>
<text x="278" y="258" fill="#2f8f5b" font-size="15" font-weight="bold">Ie</text>
<text x="230" y="320" text-anchor="middle" font-size="13">NPN 三极管（箭头 = 电流流出发射极）</text>
<text x="390" y="80" fill="#d0453a" font-size="16" font-weight="bold">Ic = β·Ib</text>
<text x="390" y="104" font-size="13">小小的基极电流，</text>
<text x="390" y="124" font-size="13">控制大得多的集电极电流</text>
<text x="390" y="166" fill="#2f8f5b" font-size="16" font-weight="bold">Ie = Ib + Ic</text>
<text x="390" y="190" font-size="13">流进的电流 = 流出的电流</text>
<text x="390" y="232" font-size="13">例：β = 100，Ib = 0.1 mA</text>
<text x="390" y="254" font-size="13">→ Ic = 10 mA，Ie = 10.1 mA</text>
</svg>""",
    "理想运算放大器的两条规则": """<svg viewBox="0 0 620 320" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-ab" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#3a7bd5"/></marker></defs>
<polygon points="230,95 230,225 334,160" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<text x="242" y="132.5" text-anchor="middle" font-size="16">−</text>
<text x="242" y="197.5" text-anchor="middle" font-size="16">+</text>
<polyline points="90,127.5 230,127.5" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="90,192.5 230,192.5" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="334,160 400,160" fill="none" stroke="#1d2a25" stroke-width="2"/>
<circle cx="85" cy="127.5" r="5" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<circle cx="85" cy="192.5" r="5" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<circle cx="405" cy="160" r="5" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<text x="70" y="132.5" text-anchor="end" font-size="15" font-weight="bold">U−</text>
<text x="70" y="197.5" text-anchor="end" font-size="15" font-weight="bold">U+</text>
<text x="415" y="165" font-size="13">输出</text>
<text x="150" y="115.5" text-anchor="middle" fill="#d0453a" font-size="14" font-weight="bold">i− = 0</text>
<text x="150" y="216.5" text-anchor="middle" fill="#d0453a" font-size="14" font-weight="bold">i+ = 0</text>
<line x1="196" y1="133.5" x2="196" y2="186.5" stroke="#3a7bd5" stroke-width="1.5" stroke-dasharray="4 3" marker-end="url(#gen-ab)" marker-start="url(#gen-ab)"/>
<text x="204" y="165" fill="#3a7bd5" font-size="16" font-weight="bold">≈</text>
<text x="60" y="270" fill="#3a7bd5" font-size="15" font-weight="bold">虚短：U+ = U−</text>
<text x="60" y="292" fill="#3a7bd5" font-size="13">接了负反馈时，两个输入端的电压几乎相等</text>
<text x="400" y="60" fill="#d0453a" font-size="15" font-weight="bold">虚断：</text>
<text x="400" y="84" fill="#d0453a" font-size="14">输入端电流 = 0</text>
<text x="400" y="106" fill="#d0453a" font-size="13">（输入电阻极大，</text>
<text x="400" y="126" fill="#d0453a" font-size="13">几乎不吸电流）</text>
</svg>""",
    "运放基本放大电路的增益": """<svg viewBox="0 0 640 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-ao" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#d08a1d"/></marker></defs>
<polygon points="300,120 300,220 380,170" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<text x="312" y="150" text-anchor="middle" font-size="16">−</text>
<text x="312" y="200" text-anchor="middle" font-size="16">+</text>
<circle cx="55" cy="145" r="5" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<line x1="60" y1="145" x2="117" y2="145" stroke="#1d2a25" stroke-width="2"/>
<rect x="117" y="137" width="46" height="16" fill="#ffffff" stroke="#3a7bd5" stroke-width="2"/>
<line x1="163" y1="145" x2="220" y2="145" stroke="#1d2a25" stroke-width="2"/>
<polyline points="220,145 300,145" fill="none" stroke="#1d2a25" stroke-width="2"/>
<circle cx="250" cy="145" r="3.5" fill="#1d2a25" stroke="none"/>
<polyline points="250,145 250,70" fill="none" stroke="#1d2a25" stroke-width="2"/>
<line x1="250" y1="70" x2="312" y2="70" stroke="#1d2a25" stroke-width="2"/>
<rect x="312" y="62" width="46" height="16" fill="#ffffff" stroke="#d0453a" stroke-width="2"/>
<line x1="358" y1="70" x2="420" y2="70" stroke="#1d2a25" stroke-width="2"/>
<polyline points="420,70 420,170" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="380,170 470,170" fill="none" stroke="#1d2a25" stroke-width="2"/>
<circle cx="420" cy="170" r="3.5" fill="#1d2a25" stroke="none"/>
<circle cx="475" cy="170" r="5" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<polyline points="300,195 270,195 270,230" fill="none" stroke="#1d2a25" stroke-width="2"/>
<line x1="270" y1="230" x2="270" y2="238" stroke="#1d2a25" stroke-width="2"/>
<line x1="258" y1="238" x2="282" y2="238" stroke="#1d2a25" stroke-width="2"/>
<line x1="263" y1="243" x2="277" y2="243" stroke="#1d2a25" stroke-width="2"/>
<line x1="267" y1="248" x2="273" y2="248" stroke="#1d2a25" stroke-width="2"/>
<text x="140" y="129" text-anchor="middle" fill="#3a7bd5" font-size="15" font-weight="bold">Rin</text>
<text x="335" y="54" text-anchor="middle" fill="#d0453a" font-size="15" font-weight="bold">Rf</text>
<text x="48" y="150" text-anchor="end" font-size="15" font-weight="bold">Uin</text>
<text x="485" y="175" font-size="15" font-weight="bold">Uout</text>
<line x1="100" y1="163" x2="180" y2="163" stroke="#d08a1d" stroke-width="2" marker-end="url(#gen-ao)"/>
<text x="140" y="181" text-anchor="middle" fill="#d08a1d" font-size="13">电流 I</text>
<line x1="300" y1="92" x2="370" y2="92" stroke="#d08a1d" stroke-width="2" marker-end="url(#gen-ao)"/>
<text x="335" y="110" text-anchor="middle" fill="#d08a1d" font-size="13">同一个 I</text>
<text x="244" y="165" text-anchor="end" font-size="13">≈ 0 V</text>
<text x="60" y="280" font-size="15" font-weight="bold">反相放大：增益 = Uout / Uin = −Rf / Rin</text>
<text x="60" y="304" font-size="13">（同相接法：增益 = 1 + Rf / R1）</text>
<text x="520" y="70" font-size="13">例：Rin = 1 kΩ，</text>
<text x="520" y="90" font-size="13">Rf = 10 kΩ</text>
<text x="520" y="110" font-size="13">→ 放大 10 倍，</text>
<text x="520" y="130" font-size="13">且反相</text>
</svg>""",
    "奈奎斯特采样定理": """<svg viewBox="0 0 640 320" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#1d2a25"/></marker></defs>
<line x1="60" y1="105" x2="530" y2="105" stroke="#1d2a25" stroke-width="1.2"/>
<line x1="60" y1="245" x2="530" y2="245" stroke="#1d2a25" stroke-width="1.2"/>
<polyline points="60,105 64.8,96 69.6,87.7 74.4,80.5 79.2,75 84,71.6 88.8,70.4 93.5,71.6 98.3,75 103.1,80.5 107.9,87.7 112.7,96 117.5,105 122.3,114 127.1,122.3 131.9,129.5 136.7,135 141.5,138.4 146.2,139.6 151,138.4 155.8,135 160.6,129.5 165.4,122.3 170.2,114 175,105 179.8,96 184.6,87.7 189.4,80.5 194.2,75 199,71.6 203.8,70.4 208.5,71.6 213.3,75 218.1,80.5 222.9,87.7 227.7,96 232.5,105 237.3,114 242.1,122.3 246.9,129.5 251.7,135 256.5,138.4 261.2,139.6 266,138.4 270.8,135 275.6,129.5 280.4,122.3 285.2,114 290,105 294.8,96 299.6,87.7 304.4,80.5 309.2,75 314,71.6 318.8,70.4 323.5,71.6 328.3,75 333.1,80.5 337.9,87.7 342.7,96 347.5,105 352.3,114 357.1,122.3 361.9,129.5 366.7,135 371.5,138.4 376.2,139.6 381,138.4 385.8,135 390.6,129.5 395.4,122.3 400.2,114 405,105 409.8,96 414.6,87.7 419.4,80.5 424.2,75 429,71.6 433.8,70.4 438.5,71.6 443.3,75 448.1,80.5 452.9,87.7 457.7,96 462.5,105 467.3,114 472.1,122.3 476.9,129.5 481.7,135 486.5,138.4 491.2,139.6 496,138.4 500.8,135 505.6,129.5 510.4,122.3 515.2,114 520,105" fill="none" stroke="#3a7bd5" stroke-width="2"/>
<circle cx="60" cy="105" r="4" fill="#2f8f5b" stroke="none"/>
<circle cx="79.2" cy="75" r="4" fill="#2f8f5b" stroke="none"/>
<circle cx="98.3" cy="75" r="4" fill="#2f8f5b" stroke="none"/>
<circle cx="117.5" cy="105" r="4" fill="#2f8f5b" stroke="none"/>
<circle cx="136.7" cy="135" r="4" fill="#2f8f5b" stroke="none"/>
<circle cx="155.8" cy="135" r="4" fill="#2f8f5b" stroke="none"/>
<circle cx="175" cy="105" r="4" fill="#2f8f5b" stroke="none"/>
<circle cx="194.2" cy="75" r="4" fill="#2f8f5b" stroke="none"/>
<circle cx="213.3" cy="75" r="4" fill="#2f8f5b" stroke="none"/>
<circle cx="232.5" cy="105" r="4" fill="#2f8f5b" stroke="none"/>
<circle cx="251.7" cy="135" r="4" fill="#2f8f5b" stroke="none"/>
<circle cx="270.8" cy="135" r="4" fill="#2f8f5b" stroke="none"/>
<circle cx="290" cy="105" r="4" fill="#2f8f5b" stroke="none"/>
<circle cx="309.2" cy="75" r="4" fill="#2f8f5b" stroke="none"/>
<circle cx="328.3" cy="75" r="4" fill="#2f8f5b" stroke="none"/>
<circle cx="347.5" cy="105" r="4" fill="#2f8f5b" stroke="none"/>
<circle cx="366.7" cy="135" r="4" fill="#2f8f5b" stroke="none"/>
<circle cx="385.8" cy="135" r="4" fill="#2f8f5b" stroke="none"/>
<circle cx="405" cy="105" r="4" fill="#2f8f5b" stroke="none"/>
<circle cx="424.2" cy="75" r="4" fill="#2f8f5b" stroke="none"/>
<circle cx="443.3" cy="75" r="4" fill="#2f8f5b" stroke="none"/>
<circle cx="462.5" cy="105" r="4" fill="#2f8f5b" stroke="none"/>
<circle cx="481.7" cy="135" r="4" fill="#2f8f5b" stroke="none"/>
<circle cx="500.8" cy="135" r="4" fill="#2f8f5b" stroke="none"/>
<circle cx="520" cy="105" r="4" fill="#2f8f5b" stroke="none"/>
<polyline points="60,245 64.8,236 69.6,227.7 74.4,220.5 79.2,215 84,211.6 88.8,210.4 93.5,211.6 98.3,215 103.1,220.5 107.9,227.7 112.7,236 117.5,245 122.3,254 127.1,262.3 131.9,269.5 136.7,275 141.5,278.4 146.2,279.6 151,278.4 155.8,275 160.6,269.5 165.4,262.3 170.2,254 175,245 179.8,236 184.6,227.7 189.4,220.5 194.2,215 199,211.6 203.8,210.4 208.5,211.6 213.3,215 218.1,220.5 222.9,227.7 227.7,236 232.5,245 237.3,254 242.1,262.3 246.9,269.5 251.7,275 256.5,278.4 261.2,279.6 266,278.4 270.8,275 275.6,269.5 280.4,262.3 285.2,254 290,245 294.8,236 299.6,227.7 304.4,220.5 309.2,215 314,211.6 318.8,210.4 323.5,211.6 328.3,215 333.1,220.5 337.9,227.7 342.7,236 347.5,245 352.3,254 357.1,262.3 361.9,269.5 366.7,275 371.5,278.4 376.2,279.6 381,278.4 385.8,275 390.6,269.5 395.4,262.3 400.2,254 405,245 409.8,236 414.6,227.7 419.4,220.5 424.2,215 429,211.6 433.8,210.4 438.5,211.6 443.3,215 448.1,220.5 452.9,227.7 457.7,236 462.5,245 467.3,254 472.1,262.3 476.9,269.5 481.7,275 486.5,278.4 491.2,279.6 496,278.4 500.8,275 505.6,269.5 510.4,262.3 515.2,254 520,245" fill="none" stroke="#3a7bd5" stroke-width="1.5" stroke-dasharray="3 3"/>
<polyline points="60,245 69.6,249.5 79.2,254 88.8,258.2 98.3,262.3 107.9,266.1 117.5,269.5 127.1,272.5 136.7,275 146.2,277 155.8,278.4 165.4,279.3 175,279.6 184.6,279.3 194.2,278.4 203.8,277 213.3,275 222.9,272.5 232.5,269.5 242.1,266.1 251.7,262.3 261.2,258.2 270.8,254 280.4,249.5 290,245 299.6,240.5 309.2,236 318.8,231.8 328.3,227.7 337.9,223.9 347.5,220.5 357.1,217.5 366.7,215 376.2,213 385.8,211.6 395.4,210.7 405,210.4 414.6,210.7 424.2,211.6 433.8,213 443.3,215 452.9,217.5 462.5,220.5 472.1,223.9 481.7,227.7 491.2,231.8 500.8,236 510.4,240.5 520,245" fill="none" stroke="#d0453a" stroke-width="2.5"/>
<circle cx="60" cy="245" r="5" fill="#d0453a" stroke="none"/>
<circle cx="152" cy="277.9" r="5" fill="#d0453a" stroke="none"/>
<circle cx="244" cy="265.3" r="5" fill="#d0453a" stroke="none"/>
<circle cx="336" cy="224.7" r="5" fill="#d0453a" stroke="none"/>
<circle cx="428" cy="212.1" r="5" fill="#d0453a" stroke="none"/>
<circle cx="520" cy="245" r="5" fill="#d0453a" stroke="none"/>
<line x1="69.6" y1="56" x2="88.8" y2="56" stroke="#1d2a25" stroke-width="1.2" marker-end="url(#gen-a)" marker-start="url(#gen-a)"/>
<text x="94.8" y="60" font-size="13">Ts</text>
<text x="30" y="26" font-size="13">蓝线：信号（最高频率 fmax）    点：采样，fs = 1/Ts</text>
<text x="540" y="100" fill="#2f8f5b" font-size="15" font-weight="bold">fs &gt; 2·fmax</text>
<text x="540" y="122" fill="#2f8f5b" font-size="13">每个周期 6 个点</text>
<text x="540" y="142" fill="#2f8f5b" font-size="13">能还原原信号</text>
<text x="540" y="230" fill="#d0453a" font-size="15" font-weight="bold">fs 太低</text>
<text x="540" y="252" fill="#d0453a" font-size="13">点连起来成了</text>
<text x="540" y="272" fill="#d0453a" font-size="13">假的慢波（混叠）</text>
</svg>""",
    "交流阻抗": """<svg viewBox="0 0 640 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#1d2a25"/></marker><marker id="gen-ag" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#2f8f5b"/></marker><marker id="gen-ab" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#3a7bd5"/></marker><marker id="gen-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#d0453a"/></marker></defs>
<line x1="90" y1="250" x2="330" y2="250" stroke="#2f8f5b" stroke-width="3" marker-end="url(#gen-ag)"/>
<text x="210" y="274" text-anchor="middle" fill="#2f8f5b" font-size="15" font-weight="bold">电阻 R</text>
<line x1="330" y1="250" x2="330" y2="50" stroke="#d0453a" stroke-width="2.5" marker-end="url(#gen-ar)"/>
<text x="322" y="70" text-anchor="end" fill="#d0453a" font-size="15" font-weight="bold">XL</text>
<line x1="352" y1="50" x2="352" y2="130" stroke="#3a7bd5" stroke-width="2.5" marker-end="url(#gen-ab)"/>
<text x="362" y="110" fill="#3a7bd5" font-size="15" font-weight="bold">−Xc</text>
<line x1="330" y1="250" x2="330" y2="130" stroke="#d08a1d" stroke-width="4"/>
<text x="340" y="196" fill="#d08a1d" font-size="14" font-weight="bold">X = XL − Xc</text>
<line x1="90" y1="250" x2="330" y2="130" stroke="#1d2a25" stroke-width="3" marker-end="url(#gen-a)"/>
<text x="190" y="172" text-anchor="middle" font-size="16" font-weight="bold">|Z|</text>
<path d="M150,250 A60,60 0 0 0 143.7,223.2" fill="none" stroke="#1d2a25" stroke-width="1.5"/>
<text x="158" y="240" font-size="15" font-weight="bold">φ</text>
<text x="450" y="70" font-size="15" font-weight="bold">Z = R + j·X</text>
<text x="450" y="106" font-size="14" font-weight="bold">|Z| = √(R² + (XL − Xc)²)</text>
<text x="450" y="146" font-size="13">电感把电压往前推（向上），</text>
<text x="450" y="166" font-size="13">电容往后拉（向下），</text>
<text x="450" y="186" font-size="13">两者互相抵消一部分</text>
<text x="450" y="226" font-size="13">φ：电压比电流</text>
<text x="450" y="246" font-size="13">超前的角度</text>
<text x="450" y="286" font-size="14">tanφ = X / R</text>
</svg>""",
    "RC 滤波器的截止频率": """<svg viewBox="0 0 640 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#1d2a25"/></marker></defs>
<circle cx="35" cy="110" r="5" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<line x1="40" y1="110" x2="82" y2="110" stroke="#1d2a25" stroke-width="2"/>
<rect x="82" y="102" width="46" height="16" fill="#ffffff" stroke="#3a7bd5" stroke-width="2"/>
<line x1="128" y1="110" x2="170" y2="110" stroke="#1d2a25" stroke-width="2"/>
<polyline points="170,110 230,110" fill="none" stroke="#1d2a25" stroke-width="2"/>
<circle cx="200" cy="110" r="3.5" fill="#1d2a25" stroke="none"/>
<circle cx="235" cy="110" r="5" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<line x1="200" y1="110" x2="200" y2="160" stroke="#1d2a25" stroke-width="2"/>
<line x1="200" y1="170" x2="200" y2="220" stroke="#1d2a25" stroke-width="2"/>
<line x1="185" y1="160" x2="215" y2="160" stroke="#2f8f5b" stroke-width="3"/>
<line x1="185" y1="170" x2="215" y2="170" stroke="#2f8f5b" stroke-width="3"/>
<polyline points="35,220 235,220" fill="none" stroke="#1d2a25" stroke-width="2"/>
<circle cx="35" cy="220" r="5" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<circle cx="235" cy="220" r="5" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<text x="105" y="92" text-anchor="middle" fill="#3a7bd5" font-size="15" font-weight="bold">R</text>
<text x="222" y="170" fill="#2f8f5b" font-size="15" font-weight="bold">C</text>
<text x="30" y="170" font-size="13">输入</text>
<text x="240" y="170" font-size="13">输出</text>
<text x="135" y="260" text-anchor="middle" font-size="13">低通：低频通过，</text>
<text x="135" y="280" text-anchor="middle" font-size="13">高频被电容旁路掉</text>
<line x1="330" y1="270" x2="604" y2="270" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<line x1="330" y1="270" x2="330" y2="76" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<text x="604" y="292" text-anchor="end">频率 f（对数刻度）</text>
<text x="338" y="80">输出/输入</text>
<polyline points="330,113.5 333.2,113.5 336.5,113.5 339.8,113.5 343,113.5 346.2,113.5 349.5,113.5 352.8,113.5 356,113.5 359.2,113.5 362.5,113.6 365.8,113.6 369,113.6 372.2,113.6 375.5,113.7 378.8,113.7 382,113.8 385.2,113.9 388.5,114 391.8,114.1 395,114.3 398.2,114.5 401.5,114.7 404.8,115 408,115.4 411.2,115.9 414.5,116.5 417.8,117.3 421,118.2 424.2,119.3 427.5,120.8 430.8,122.5 434,124.6 437.2,127.1 440.5,130.1 443.8,133.6 447,137.6 450.2,142.3 453.5,147.4 456.8,153.2 460,159.3 463.2,165.9 466.5,172.6 469.8,179.6 473,186.5 476.2,193.3 479.5,199.9 482.8,206.2 486,212.1 489.2,217.7 492.5,222.8 495.8,227.5 499,231.9 502.2,235.8 505.5,239.4 508.8,242.6 512,245.5 515.2,248.1 518.5,250.4 521.8,252.5 525,254.4 528.2,256.1 531.5,257.6 534.8,258.9 538,260.1 541.2,261.2 544.5,262.2 547.8,263 551,263.8 554.2,264.4 557.5,265.1 560.8,265.6 564,266.1 567.2,266.5 570.5,266.9 573.8,267.2 577,267.5 580.2,267.8 583.5,268 586.8,268.2 590,268.4" fill="none" stroke="#3a7bd5" stroke-width="2.5"/>
<line x1="330" y1="159.3" x2="460" y2="159.3" stroke="#d0453a" stroke-width="1.2" stroke-dasharray="4 4"/>
<line x1="460" y1="270" x2="460" y2="159.3" stroke="#d0453a" stroke-width="1.2" stroke-dasharray="4 4"/>
<circle cx="460" cy="159.3" r="5" fill="#d0453a" stroke="none"/>
<text x="324" y="164.3" text-anchor="end" fill="#d0453a" font-size="13">0.707</text>
<text x="324" y="118.5" text-anchor="end" font-size="13">1</text>
<text x="460" y="290" text-anchor="middle" fill="#d0453a" font-size="15" font-weight="bold">fc</text>
<text x="470" y="149.3" fill="#d0453a" font-size="13">降到约 70.7%（-3 dB）</text>
<text x="330" y="40" font-size="15" font-weight="bold">fc = 1 / (2π·R·C)</text>
</svg>""",
    "惠斯通电桥": """<svg viewBox="0 0 620 340" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<line x1="70" y1="60" x2="70" y2="165" stroke="#1d2a25" stroke-width="2"/>
<line x1="70" y1="175" x2="70" y2="280" stroke="#1d2a25" stroke-width="2"/>
<line x1="52" y1="165" x2="88" y2="165" stroke="#1d2a25" stroke-width="3"/>
<line x1="61" y1="175" x2="79" y2="175" stroke="#1d2a25" stroke-width="4"/>
<text x="94" y="162" text-anchor="middle" font-size="15">+</text>
<polyline points="70,60 330,60" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="70,280 330,280" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="190,60 190,60" fill="none" stroke="#1d2a25" stroke-width="2"/>
<line x1="190" y1="60" x2="190" y2="92" stroke="#1d2a25" stroke-width="2"/>
<rect x="182" y="92" width="16" height="46" fill="#ffffff" stroke="#3a7bd5" stroke-width="2"/>
<line x1="190" y1="138" x2="190" y2="170" stroke="#1d2a25" stroke-width="2"/>
<line x1="190" y1="170" x2="190" y2="202" stroke="#1d2a25" stroke-width="2"/>
<rect x="182" y="202" width="16" height="46" fill="#ffffff" stroke="#3a7bd5" stroke-width="2"/>
<line x1="190" y1="248" x2="190" y2="280" stroke="#1d2a25" stroke-width="2"/>
<line x1="330" y1="60" x2="330" y2="92" stroke="#1d2a25" stroke-width="2"/>
<rect x="322" y="92" width="16" height="46" fill="#ffffff" stroke="#2f8f5b" stroke-width="2"/>
<line x1="330" y1="138" x2="330" y2="170" stroke="#1d2a25" stroke-width="2"/>
<line x1="330" y1="170" x2="330" y2="202" stroke="#1d2a25" stroke-width="2"/>
<rect x="322" y="202" width="16" height="46" fill="#ffffff" stroke="#2f8f5b" stroke-width="2"/>
<line x1="330" y1="248" x2="330" y2="280" stroke="#1d2a25" stroke-width="2"/>
<circle cx="190" cy="60" r="3.5" fill="#1d2a25" stroke="none"/>
<circle cx="190" cy="170" r="3.5" fill="#1d2a25" stroke="none"/>
<circle cx="330" cy="170" r="3.5" fill="#1d2a25" stroke="none"/>
<circle cx="190" cy="280" r="3.5" fill="#1d2a25" stroke="none"/>
<polyline points="190,170 240,170" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="280,170 330,170" fill="none" stroke="#1d2a25" stroke-width="2"/>
<circle cx="260" cy="170" r="20" fill="#ffffff" stroke="#d08a1d" stroke-width="2"/>
<text x="260" y="175" text-anchor="middle" fill="#d08a1d" font-weight="bold">G</text>
<text x="174" y="120" text-anchor="end" fill="#3a7bd5" font-size="15" font-weight="bold">R1</text>
<text x="174" y="230" text-anchor="end" fill="#3a7bd5" font-size="15" font-weight="bold">R2</text>
<text x="346" y="120" fill="#2f8f5b" font-size="15" font-weight="bold">R3</text>
<text x="346" y="230" fill="#2f8f5b" font-size="15" font-weight="bold">R4</text>
<text x="260" y="210" text-anchor="middle" fill="#d08a1d" font-size="13">检流计</text>
<text x="260" y="228" text-anchor="middle" fill="#d08a1d" font-size="13">读数为 0</text>
<text x="400" y="80" font-size="14" font-weight="bold">平衡条件：</text>
<text x="400" y="108" font-size="16" font-weight="bold">R1 / R2 = R3 / R4</text>
<text x="400" y="150" font-size="13">这时中间两点电压相等，</text>
<text x="400" y="170" font-size="13">检流计里没有电流</text>
<text x="400" y="212" font-size="13">已知三个电阻，</text>
<text x="400" y="232" font-size="13">就能精确测出第四个</text>
<text x="400" y="272" font-size="13">（电子秤、测温里常用）</text>
</svg>""",
    "发光二极管的限流电阻": """<svg viewBox="0 0 640 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-ao" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#d08a1d"/></marker></defs>
<line x1="90" y1="80" x2="90" y2="165" stroke="#1d2a25" stroke-width="2"/>
<line x1="90" y1="175" x2="90" y2="260" stroke="#1d2a25" stroke-width="2"/>
<line x1="72" y1="165" x2="108" y2="165" stroke="#1d2a25" stroke-width="3"/>
<line x1="81" y1="175" x2="99" y2="175" stroke="#1d2a25" stroke-width="4"/>
<text x="114" y="162" text-anchor="middle" font-size="15">+</text>
<polyline points="90,80 150,80" fill="none" stroke="#1d2a25" stroke-width="2"/>
<line x1="150" y1="80" x2="202" y2="80" stroke="#1d2a25" stroke-width="2"/>
<rect x="202" y="72" width="46" height="16" fill="#ffffff" stroke="#3a7bd5" stroke-width="2"/>
<line x1="248" y1="80" x2="300" y2="80" stroke="#1d2a25" stroke-width="2"/>
<polyline points="300,80 330,80" fill="none" stroke="#1d2a25" stroke-width="2"/>
<line x1="330" y1="80" x2="330" y2="158" stroke="#1d2a25" stroke-width="2"/>
<line x1="330" y1="182" x2="330" y2="260" stroke="#1d2a25" stroke-width="2"/>
<polygon points="316,158 344,158 330,182" fill="#d0453a" fill-opacity="0.25" stroke="#d0453a" stroke-width="2"/>
<line x1="316" y1="182" x2="344" y2="182" stroke="#d0453a" stroke-width="2.5"/>
<line x1="348" y1="164" x2="364" y2="152" stroke="#d08a1d" stroke-width="1.5" marker-end="url(#gen-ao)"/>
<line x1="348" y1="174" x2="364" y2="162" stroke="#d08a1d" stroke-width="1.5" marker-end="url(#gen-ao)"/>
<polyline points="330,260 90,260" fill="none" stroke="#1d2a25" stroke-width="2"/>
<text x="225" y="64" text-anchor="middle" fill="#3a7bd5" font-size="14" font-weight="bold">限流电阻 R</text>
<text x="70" y="175" text-anchor="end" font-size="14" font-weight="bold">U电源</text>
<text x="70" y="195" text-anchor="end" font-size="13">例 5 V</text>
<text x="380" y="162" fill="#d0453a" font-size="14" font-weight="bold">LED</text>
<text x="380" y="182" fill="#d0453a" font-size="14" font-weight="bold">U管压降</text>
<text x="380" y="202" fill="#d0453a" font-size="13">例 2 V</text>
<line x1="190" y1="244" x2="130" y2="244" stroke="#d08a1d" stroke-width="2" marker-end="url(#gen-ao)"/>
<text x="160" y="236" text-anchor="middle" fill="#d08a1d" font-size="13">电流 I</text>
<text x="225" y="116" text-anchor="middle" fill="#3a7bd5" font-size="13">R 上分到 U电源 − U管压降</text>
<text x="460" y="70" font-size="13" font-weight="bold">R = (U电源 − U管压降) / I</text>
<text x="460" y="110" font-size="13">例：I = 10 mA</text>
<text x="460" y="130" font-size="13">R = (5 − 2) / 0.01</text>
<text x="460" y="150" font-size="13">= 300 Ω</text>
<text x="460" y="190" font-size="13">不串电阻，电流会</text>
<text x="460" y="210" font-size="13">猛增，把 LED 烧坏</text>
</svg>""",
    "质量守恒定律": """<svg viewBox="0 0 620 320" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#1d2a25"/></marker></defs>
<circle cx="60" cy="110" r="11" fill="#3a7bd5" fill-opacity="0.35" stroke="#3a7bd5" stroke-width="1.5"/>
<text x="60" y="115" text-anchor="middle" font-size="13" font-weight="bold">H</text>
<circle cx="80" cy="110" r="11" fill="#3a7bd5" fill-opacity="0.35" stroke="#3a7bd5" stroke-width="1.5"/>
<text x="80" y="115" text-anchor="middle" font-size="13" font-weight="bold">H</text>
<circle cx="60" cy="170" r="11" fill="#3a7bd5" fill-opacity="0.35" stroke="#3a7bd5" stroke-width="1.5"/>
<text x="60" y="175" text-anchor="middle" font-size="13" font-weight="bold">H</text>
<circle cx="80" cy="170" r="11" fill="#3a7bd5" fill-opacity="0.35" stroke="#3a7bd5" stroke-width="1.5"/>
<text x="80" y="175" text-anchor="middle" font-size="13" font-weight="bold">H</text>
<circle cx="150" cy="130" r="17" fill="#d0453a" fill-opacity="0.35" stroke="#d0453a" stroke-width="1.5"/>
<text x="150" y="135" text-anchor="middle" font-size="14" font-weight="bold">O</text>
<circle cx="180" cy="130" r="17" fill="#d0453a" fill-opacity="0.35" stroke="#d0453a" stroke-width="1.5"/>
<text x="180" y="135" text-anchor="middle" font-size="14" font-weight="bold">O</text>
<text x="130" y="220" text-anchor="middle" font-size="15" font-weight="bold">2H₂ + O₂</text>
<line x1="225" y1="140" x2="300" y2="140" stroke="#1d2a25" stroke-width="3" marker-end="url(#gen-a)"/>
<text x="262" y="128" text-anchor="middle" font-size="13">反应</text>
<circle cx="380" cy="100" r="17" fill="#d0453a" fill-opacity="0.35" stroke="#d0453a" stroke-width="1.5"/>
<text x="380" y="105" text-anchor="middle" font-size="14" font-weight="bold">O</text>
<circle cx="358" cy="118" r="11" fill="#3a7bd5" fill-opacity="0.35" stroke="#3a7bd5" stroke-width="1.5"/>
<text x="358" y="123" text-anchor="middle" font-size="13" font-weight="bold">H</text>
<circle cx="402" cy="118" r="11" fill="#3a7bd5" fill-opacity="0.35" stroke="#3a7bd5" stroke-width="1.5"/>
<text x="402" y="123" text-anchor="middle" font-size="13" font-weight="bold">H</text>
<circle cx="470" cy="160" r="17" fill="#d0453a" fill-opacity="0.35" stroke="#d0453a" stroke-width="1.5"/>
<text x="470" y="165" text-anchor="middle" font-size="14" font-weight="bold">O</text>
<circle cx="448" cy="178" r="11" fill="#3a7bd5" fill-opacity="0.35" stroke="#3a7bd5" stroke-width="1.5"/>
<text x="448" y="183" text-anchor="middle" font-size="13" font-weight="bold">H</text>
<circle cx="492" cy="178" r="11" fill="#3a7bd5" fill-opacity="0.35" stroke="#3a7bd5" stroke-width="1.5"/>
<text x="492" y="183" text-anchor="middle" font-size="13" font-weight="bold">H</text>
<text x="425" y="220" text-anchor="middle" font-size="15" font-weight="bold">2H₂O</text>
<text x="130" y="250" text-anchor="middle" font-size="13">H 原子 4 个，O 原子 2 个</text>
<text x="425" y="250" text-anchor="middle" font-size="13">H 原子 4 个，O 原子 2 个</text>
<text x="130" y="274" text-anchor="middle" fill="#2f8f5b" font-size="14" font-weight="bold">4 g + 32 g = 36 g</text>
<text x="425" y="274" text-anchor="middle" fill="#2f8f5b" font-size="14" font-weight="bold">36 g</text>
<text x="310" y="40" text-anchor="middle" font-size="15" font-weight="bold">反应前总质量 = 反应后总质量</text>
<text x="310" y="306" text-anchor="middle" font-size="13">原子只是拆开重新组合，种类和个数都不变，所以质量不变</text>
</svg>""",
    "物质的量的关系": """<svg viewBox="0 0 620 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-ag" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#2f8f5b"/></marker><marker id="gen-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#d0453a"/></marker><marker id="gen-ao" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#d08a1d"/></marker></defs>
<rect x="30" y="90" width="140" height="60" fill="#ffffff" rx="8" stroke="#1d2a25" stroke-width="2"/>
<text x="100" y="116" text-anchor="middle" font-size="15" font-weight="bold">质量 m</text>
<text x="100" y="138" text-anchor="middle" font-size="13">单位 g</text>
<rect x="240" y="90" width="140" height="60" fill="#3a7bd5" fill-opacity="0.12" rx="8" stroke="#3a7bd5" stroke-width="2"/>
<text x="310" y="116" text-anchor="middle" font-size="15" font-weight="bold">物质的量 n</text>
<text x="310" y="138" text-anchor="middle" font-size="13">单位 mol</text>
<rect x="450" y="90" width="140" height="60" fill="#ffffff" rx="8" stroke="#1d2a25" stroke-width="2"/>
<text x="520" y="116" text-anchor="middle" font-size="15" font-weight="bold">粒子数 N</text>
<text x="520" y="138" text-anchor="middle" font-size="13">单位 个</text>
<line x1="172" y1="108" x2="236" y2="108" stroke="#d0453a" stroke-width="2" marker-end="url(#gen-ar)"/>
<text x="204" y="100" text-anchor="middle" fill="#d0453a" font-size="14" font-weight="bold">÷ M</text>
<line x1="236" y1="134" x2="172" y2="134" stroke="#d0453a" stroke-width="2" marker-end="url(#gen-ar)"/>
<text x="204" y="152" text-anchor="middle" fill="#d0453a" font-size="14" font-weight="bold">× M</text>
<line x1="382" y1="108" x2="446" y2="108" stroke="#2f8f5b" stroke-width="2" marker-end="url(#gen-ag)"/>
<text x="414" y="100" text-anchor="middle" fill="#2f8f5b" font-size="14" font-weight="bold">× NA</text>
<line x1="446" y1="134" x2="382" y2="134" stroke="#2f8f5b" stroke-width="2" marker-end="url(#gen-ag)"/>
<text x="414" y="152" text-anchor="middle" fill="#2f8f5b" font-size="14" font-weight="bold">÷ NA</text>
<rect x="240" y="210" width="140" height="60" fill="none" rx="8" stroke="#1d2a25" stroke-width="2"/>
<text x="310" y="236" text-anchor="middle" font-size="15" font-weight="bold">浓度 c</text>
<text x="310" y="258" text-anchor="middle" font-size="13">单位 mol/L</text>
<line x1="290" y1="152" x2="290" y2="206" stroke="#d08a1d" stroke-width="2" marker-end="url(#gen-ao)"/>
<text x="282" y="184" text-anchor="end" fill="#d08a1d" font-size="14" font-weight="bold">÷ V</text>
<line x1="330" y1="206" x2="330" y2="152" stroke="#d08a1d" stroke-width="2" marker-end="url(#gen-ao)"/>
<text x="338" y="184" fill="#d08a1d" font-size="14" font-weight="bold">× V</text>
<text x="100" y="196" text-anchor="middle" fill="#d0453a" font-size="13">M：摩尔质量（g/mol）</text>
<text x="520" y="196" text-anchor="middle" fill="#2f8f5b" font-size="13">NA ≈ 6.022×10²³ /mol</text>
<text x="310" y="40" text-anchor="middle" font-size="15" font-weight="bold">n = m / M = N / NA；c = n / V</text>
<text x="310" y="310" text-anchor="middle" font-size="13">例：18 g 水 = 1 mol ≈ 6.022×10²³ 个水分子</text>
</svg>""",
    "道尔顿分压定律": """<svg viewBox="0 0 620 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<rect x="40" y="80" width="150" height="140" fill="none" rx="6" stroke="#1d2a25" stroke-width="2.5"/>
<circle cx="170.6" cy="133.5" r="6" fill="#3a7bd5" stroke="none"/>
<circle cx="89.6" cy="171.6" r="6" fill="#3a7bd5" stroke="none"/>
<circle cx="59.6" cy="168.4" r="6" fill="#3a7bd5" stroke="none"/>
<circle cx="131.5" cy="104.4" r="6" fill="#3a7bd5" stroke="none"/>
<circle cx="90.5" cy="125.9" r="6" fill="#3a7bd5" stroke="none"/>
<circle cx="142.9" cy="200.4" r="6" fill="#3a7bd5" stroke="none"/>
<rect x="230" y="80" width="150" height="140" fill="none" rx="6" stroke="#1d2a25" stroke-width="2.5"/>
<circle cx="350.8" cy="207.8" r="6" fill="#d0453a" stroke="none"/>
<circle cx="278.9" cy="106.2" r="6" fill="#d0453a" stroke="none"/>
<circle cx="238.9" cy="102.8" r="6" fill="#d0453a" stroke="none"/>
<circle cx="330.7" cy="128.1" r="6" fill="#d0453a" stroke="none"/>
<rect x="420" y="80" width="150" height="140" fill="none" rx="6" stroke="#1d2a25" stroke-width="2.5"/>
<circle cx="550.6" cy="133.5" r="6" fill="#3a7bd5" stroke="none"/>
<circle cx="469.6" cy="171.6" r="6" fill="#3a7bd5" stroke="none"/>
<circle cx="439.6" cy="168.4" r="6" fill="#3a7bd5" stroke="none"/>
<circle cx="511.5" cy="104.4" r="6" fill="#3a7bd5" stroke="none"/>
<circle cx="470.5" cy="125.9" r="6" fill="#3a7bd5" stroke="none"/>
<circle cx="522.9" cy="200.4" r="6" fill="#3a7bd5" stroke="none"/>
<circle cx="540.8" cy="207.8" r="6" fill="#d0453a" stroke="none"/>
<circle cx="468.9" cy="106.2" r="6" fill="#d0453a" stroke="none"/>
<circle cx="428.9" cy="102.8" r="6" fill="#d0453a" stroke="none"/>
<circle cx="520.7" cy="128.1" r="6" fill="#d0453a" stroke="none"/>
<text x="115" y="66" text-anchor="middle" fill="#3a7bd5" font-size="13">只放气体 1</text>
<text x="305" y="66" text-anchor="middle" fill="#d0453a" font-size="13">只放气体 2</text>
<text x="495" y="66" text-anchor="middle" font-size="13">两种混在一起</text>
<text x="115" y="248" text-anchor="middle" fill="#3a7bd5" font-size="15" font-weight="bold">压强 p1</text>
<text x="305" y="248" text-anchor="middle" fill="#d0453a" font-size="15" font-weight="bold">压强 p2</text>
<text x="495" y="248" text-anchor="middle" font-size="15" font-weight="bold">p总 = p1 + p2</text>
<text x="210" y="160" text-anchor="middle" font-size="26" font-weight="bold">+</text>
<text x="400" y="160" text-anchor="middle" font-size="26" font-weight="bold">=</text>
<text x="310" y="30" text-anchor="middle" font-size="13">同一个容器、同一个温度</text>
<text x="310" y="290" text-anchor="middle" font-size="13">每种气体各自撞容器壁，互不影响；</text>
<text x="310" y="310" text-anchor="middle" font-size="13">总压强就是各自压强（分压）之和</text>
</svg>""",
    "盖斯定律": """<svg viewBox="0 0 620 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#1d2a25"/></marker><marker id="gen-ag" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#2f8f5b"/></marker><marker id="gen-ab" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#3a7bd5"/></marker><marker id="gen-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#d0453a"/></marker></defs>
<line x1="40" y1="300" x2="40" y2="40" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<text x="48" y="46" font-size="13">能量 H</text>
<line x1="80" y1="70" x2="380" y2="70" stroke="#1d2a25" stroke-width="3"/>
<line x1="220" y1="150" x2="380" y2="150" stroke="#1d2a25" stroke-width="3"/>
<line x1="80" y1="280" x2="380" y2="280" stroke="#1d2a25" stroke-width="3"/>
<text x="90" y="60" font-size="13">始态：C + O₂</text>
<text x="212" y="155" text-anchor="end" font-size="13">中间：CO + ½O₂</text>
<text x="90" y="302" font-size="13">终态：CO₂</text>
<line x1="100" y1="70" x2="100" y2="280" stroke="#d0453a" stroke-width="3" marker-end="url(#gen-ar)"/>
<text x="110" y="210" fill="#d0453a" font-size="16" font-weight="bold">ΔH</text>
<text x="110" y="230" fill="#d0453a" font-size="13">（一步）</text>
<line x1="330" y1="70" x2="330" y2="150" stroke="#3a7bd5" stroke-width="3" marker-end="url(#gen-ab)"/>
<text x="340" y="116" fill="#3a7bd5" font-size="15" font-weight="bold">ΔH1</text>
<line x1="330" y1="150" x2="330" y2="280" stroke="#2f8f5b" stroke-width="3" marker-end="url(#gen-ag)"/>
<text x="340" y="220" fill="#2f8f5b" font-size="15" font-weight="bold">ΔH2</text>
<text x="420" y="80" font-size="16" font-weight="bold">ΔH = ΔH1 + ΔH2</text>
<text x="420" y="112" font-size="13">走哪条路都一样：</text>
<text x="420" y="132" font-size="13">只看起点和终点</text>
<text x="420" y="176" font-size="13">例（kJ/mol）：</text>
<text x="420" y="198" fill="#3a7bd5" font-size="13">ΔH1 ≈ -110.5</text>
<text x="420" y="218" fill="#2f8f5b" font-size="13">ΔH2 ≈ -283.0</text>
<text x="420" y="238" fill="#d0453a" font-size="13">ΔH ≈ -393.5</text>
<text x="420" y="280" font-size="13">向下 = 放热</text>
</svg>""",
    "吉布斯自由能判据": """<svg viewBox="0 0 640 320" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#1d2a25"/></marker></defs>
<polygon points="270,194 470,194 470,290 270,290" fill="#2f8f5b" fill-opacity="0.12" stroke="none"/>
<polygon points="70,194 270,194 70,50" fill="#d0453a" fill-opacity="0.08" stroke="none"/>
<line x1="70" y1="194" x2="484" y2="194" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<line x1="70" y1="290" x2="70" y2="36" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<text x="78" y="40">ΔG</text>
<text x="484" y="184" text-anchor="end">温度 T</text>
<polyline points="70,74 450,302" fill="none" stroke="#3a7bd5" stroke-width="3"/>
<circle cx="70" cy="74" r="5" fill="#3a7bd5" stroke="none"/>
<text x="62" y="79" text-anchor="end" fill="#3a7bd5" font-weight="bold">ΔH</text>
<circle cx="270" cy="194" r="5" fill="#d08a1d" stroke="none"/>
<text x="278" y="184" fill="#d08a1d" font-size="13" font-weight="bold">T = ΔH / ΔS</text>
<text x="162" y="165.2" text-anchor="middle" fill="#d0453a" font-size="14" font-weight="bold">ΔG &gt; 0</text>
<text x="162" y="183.2" text-anchor="middle" fill="#d0453a" font-size="13">不自发</text>
<text x="398" y="222.8" text-anchor="middle" fill="#2f8f5b" font-size="14" font-weight="bold">ΔG &lt; 0</text>
<text x="398" y="240.8" text-anchor="middle" fill="#2f8f5b" font-size="13">自发</text>
<text x="238" y="112.4" fill="#3a7bd5" font-size="13">斜率 = −ΔS</text>
<text x="490" y="70" font-size="15" font-weight="bold">ΔG = ΔH − T·ΔS</text>
<text x="490" y="110" font-size="13">图中：ΔH &gt; 0（吸热），</text>
<text x="490" y="130" font-size="13">ΔS &gt; 0（更混乱）</text>
<text x="490" y="166" font-size="13">温度低时不自发，</text>
<text x="490" y="186" font-size="13">升温过了 ΔH/ΔS</text>
<text x="490" y="206" font-size="13">就自发进行</text>
<text x="490" y="244" font-size="13">例：冰在 0℃ 以上</text>
<text x="490" y="264" font-size="13">自己融化</text>
</svg>""",
    "勒夏特列原理": """<svg viewBox="0 0 640 320" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#1d2a25"/></marker></defs>
<line x1="70" y1="290" x2="484" y2="290" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<line x1="70" y1="290" x2="70" y2="46" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<text x="484" y="312" text-anchor="end">时间 t</text>
<text x="78" y="50">浓度</text>
<polyline points="70,198 110,198 150,198 190,198 230,198 230,106 230,106.1 234.8,114 239.6,121 244.4,127.1 249.2,132.5 254,137.1 258.8,141.3 263.6,144.9 268.4,148 273.2,150.8 278,153.2 282.8,155.3 287.6,157.2 292.4,158.8 297.2,160.3 302,161.5 306.8,162.6 311.6,163.6 316.4,164.4 321.2,165.2 326,165.8 330.8,166.4 335.6,166.9 340.4,167.3 345.2,167.7 350,168 354.8,168.3 359.6,168.6 364.4,168.8 369.2,169 374,169.2 378.8,169.3 383.6,169.5 388.4,169.6 393.2,169.7 398,169.8 402.8,169.8 407.6,169.9 412.4,170 417.2,170 422,170.1 426.8,170.1 431.6,170.1 436.4,170.2 441.2,170.2 446,170.2 450.8,170.3 455.6,170.3 460.4,170.3 465.2,170.3 470,170.3" fill="none" stroke="#d0453a" stroke-width="2.5"/>
<polyline points="70,216.4 76.7,216.4 83.3,216.4 90,216.4 96.7,216.4 103.3,216.4 110,216.4 116.7,216.4 123.3,216.4 130,216.4 136.7,216.4 143.3,216.4 150,216.4 156.7,216.4 163.3,216.4 170,216.4 176.7,216.4 183.3,216.4 190,216.4 196.7,216.4 203.3,216.4 210,216.4 216.7,216.4 223.3,216.4 230,216.4 236.7,212.5 243.3,209.3 250,206.7 256.7,204.4 263.3,202.6 270,201.1 276.7,199.8 283.3,198.7 290,197.8 296.7,197.1 303.3,196.5 310,195.9 316.7,195.5 323.3,195.2 330,194.9 336.7,194.6 343.3,194.4 350,194.2 356.7,194.1 363.3,194 370,193.9 376.7,193.8 383.3,193.7 390,193.7 396.7,193.6 403.3,193.6 410,193.6 416.7,193.5 423.3,193.5 430,193.5 436.7,193.5 443.3,193.5 450,193.5 456.7,193.4 463.3,193.4 470,193.4" fill="none" stroke="#3a7bd5" stroke-width="2.5"/>
<line x1="230" y1="290" x2="230" y2="78.4" stroke="#1d2a25" stroke-width="1.2" stroke-dasharray="4 4"/>
<text x="230" y="70.4" text-anchor="middle" font-size="13" font-weight="bold">加入 A</text>
<text x="142" y="188" text-anchor="middle" fill="#d0453a" font-size="14" font-weight="bold">[A]</text>
<text x="142" y="238.4" text-anchor="middle" fill="#3a7bd5" font-size="14" font-weight="bold">[C]</text>
<text x="318" y="124.4" fill="#d0453a" font-size="13">A 被消耗一部分</text>
<text x="318" y="218.7" fill="#3a7bd5" font-size="13">生成更多 C</text>
<text x="150" y="87.6" text-anchor="middle" font-size="13">旧平衡</text>
<text x="406" y="87.6" text-anchor="middle" font-size="13">新平衡</text>
<text x="490" y="70" font-size="16" font-weight="bold">A ⇌ C</text>
<text x="490" y="108" font-size="13">加 A 后，平衡向右移，</text>
<text x="490" y="128" font-size="13">抵消一部分改变</text>
<text x="490" y="168" font-size="13">但 [A] 回不到原来：</text>
<text x="490" y="188" font-size="13">只是“减弱”，不是抵消</text>
<text x="490" y="228" font-size="13">升温、加压同理：</text>
<text x="490" y="248" font-size="13">往能减弱它的方向移</text>
</svg>""",
    "阿伦尼乌斯方程": """<svg viewBox="0 0 640 320" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#1d2a25"/></marker><marker id="gen-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#d0453a"/></marker></defs>
<line x1="60" y1="290" x2="474" y2="290" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<line x1="60" y1="290" x2="60" y2="36" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<text x="474" y="312" text-anchor="end">反应进程</text>
<text x="68" y="40">能量</text>
<polyline points="72,206 76.7,206 81.4,206 86.1,206 90.8,206 95.5,206 100.2,206 104.9,205.9 109.6,205.9 114.3,205.8 119,205.7 123.7,205.5 128.4,205.2 133.1,204.9 137.8,204.4 142.5,203.7 147.2,202.8 151.9,201.7 156.6,200.2 161.3,198.4 166,196.1 170.7,193.3 175.4,189.9 180.1,185.9 184.8,181.2 189.5,175.9 194.2,169.8 198.9,163.2 203.6,155.9 208.3,148.3 213,140.3 217.7,132.2 222.4,124.2 227.1,116.6 231.8,109.5 236.5,103.3 241.2,98.1 245.9,94.3 250.6,91.9 255.3,91.1 260,92 264.7,94.5 269.4,98.6 274.1,104.2 278.8,111.1 283.5,119.1 288.2,127.9 292.9,137.3 297.6,147.1 302.3,157 307,166.8 311.7,176.2 316.4,185.1 321.1,193.4 325.8,201 330.5,207.8 335.2,213.8 339.9,219.1 344.6,223.5 349.3,227.3 354,230.5 358.7,233 363.4,235.1 368.1,236.8 372.8,238.1 377.5,239.1 382.2,239.8 386.9,240.4 391.6,240.9 396.3,241.2 401,241.4 405.7,241.6 410.4,241.7 415.1,241.8 419.8,241.8 424.5,241.9 429.2,241.9 433.9,241.9 438.6,242 443.3,242 448,242" fill="none" stroke="#3a7bd5" stroke-width="2.5"/>
<polyline points="72,206 76.7,206 81.4,206 86.1,206 90.8,206 95.5,206 100.2,206 104.9,206 109.6,206 114.3,205.9 119,205.9 123.7,205.8 128.4,205.7 133.1,205.5 137.8,205.2 142.5,204.9 147.2,204.5 151.9,203.9 156.6,203.1 161.3,202.2 166,201 170.7,199.5 175.4,197.8 180.1,195.7 184.8,193.3 189.5,190.5 194.2,187.4 198.9,183.9 203.6,180.2 208.3,176.3 213,172.3 217.7,168.3 222.4,164.4 227.1,160.7 231.8,157.4 236.5,154.6 241.2,152.4 245.9,151 250.6,150.4 255.3,150.8 260,152 264.7,154.1 269.4,157.1 274.1,160.9 278.8,165.3 283.5,170.3 288.2,175.8 292.9,181.4 297.6,187.3 302.3,193.1 307,198.8 311.7,204.3 316.4,209.4 321.1,214.2 325.8,218.5 330.5,222.4 335.2,225.9 339.9,228.8 344.6,231.4 349.3,233.5 354,235.3 358.7,236.8 363.4,238 368.1,238.9 372.8,239.7 377.5,240.3 382.2,240.7 386.9,241 391.6,241.3 396.3,241.5 401,241.6 405.7,241.7 410.4,241.8 415.1,241.8 419.8,241.9 424.5,241.9 429.2,241.9 433.9,242 438.6,242 443.3,242 448,242" fill="none" stroke="#2f8f5b" stroke-width="2" stroke-dasharray="6 4"/>
<line x1="72" y1="206" x2="260" y2="206" stroke="#1d2a25" stroke-width="1" stroke-dasharray="3 4"/>
<line x1="188" y1="206" x2="188" y2="92" stroke="#d0453a" stroke-width="2" marker-end="url(#gen-ar)" marker-start="url(#gen-ar)"/>
<line x1="188" y1="92" x2="260" y2="92" stroke="#1d2a25" stroke-width="1" stroke-dasharray="3 4"/>
<text x="180" y="141.2" text-anchor="end" fill="#d0453a" font-size="16" font-weight="bold">Ea</text>
<text x="180" y="159.2" text-anchor="end" fill="#d0453a" font-size="13">活化能</text>
<text x="100" y="226" text-anchor="middle" font-size="13">反应物</text>
<text x="420" y="262" text-anchor="middle" font-size="13">生成物</text>
<text x="272" y="88" fill="#3a7bd5" font-size="13">要翻过的“山”</text>
<text x="260" y="176" text-anchor="middle" fill="#2f8f5b" font-size="13">催化剂</text>
<text x="260" y="194" text-anchor="middle" fill="#2f8f5b" font-size="13">山变矮</text>
<text x="480" y="70" font-size="15" font-weight="bold">k = A·e^(−Ea/(R·T))</text>
<text x="480" y="108" font-size="13">k：反应速率常数</text>
<text x="480" y="128" font-size="13">R：气体常数</text>
<text x="480" y="148" font-size="13">T：温度（K）</text>
<text x="480" y="184" font-size="13">e^(−Ea/RT) 约等于</text>
<text x="480" y="204" font-size="13">能翻过山的分子比例</text>
<text x="480" y="240" font-size="13">温度升高或 Ea 降低，</text>
<text x="480" y="260" font-size="13">反应都变快</text>
</svg>""",
    "pH 的定义": """<svg viewBox="0 0 620 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<rect x="40" y="120" width="38" height="40" fill="#d0453a" stroke="none"/>
<rect x="78" y="120" width="38" height="40" fill="#d65a35" stroke="none"/>
<rect x="116" y="120" width="38" height="40" fill="#dc7030" stroke="none"/>
<rect x="154" y="120" width="38" height="40" fill="#d08a1d" stroke="none"/>
<rect x="192" y="120" width="38" height="40" fill="#c9a21f" stroke="none"/>
<rect x="230" y="120" width="38" height="40" fill="#b5b52a" stroke="none"/>
<rect x="268" y="120" width="38" height="40" fill="#8fb13a" stroke="none"/>
<rect x="306" y="120" width="38" height="40" fill="#2f8f5b" stroke="none"/>
<rect x="344" y="120" width="38" height="40" fill="#2f8f7a" stroke="none"/>
<rect x="382" y="120" width="38" height="40" fill="#30899a" stroke="none"/>
<rect x="420" y="120" width="38" height="40" fill="#3a7bd5" stroke="none"/>
<rect x="458" y="120" width="38" height="40" fill="#4f6fd0" stroke="none"/>
<rect x="496" y="120" width="38" height="40" fill="#5f62c4" stroke="none"/>
<rect x="534" y="120" width="38" height="40" fill="#6a55b5" stroke="none"/>
<text x="40" y="180" text-anchor="middle" font-size="13">0</text>
<text x="78" y="180" text-anchor="middle" font-size="13">1</text>
<text x="116" y="180" text-anchor="middle" font-size="13">2</text>
<text x="154" y="180" text-anchor="middle" font-size="13">3</text>
<text x="192" y="180" text-anchor="middle" font-size="13">4</text>
<text x="230" y="180" text-anchor="middle" font-size="13">5</text>
<text x="268" y="180" text-anchor="middle" font-size="13">6</text>
<text x="306" y="180" text-anchor="middle" font-size="13">7</text>
<text x="344" y="180" text-anchor="middle" font-size="13">8</text>
<text x="382" y="180" text-anchor="middle" font-size="13">9</text>
<text x="420" y="180" text-anchor="middle" font-size="13">10</text>
<text x="458" y="180" text-anchor="middle" font-size="13">11</text>
<text x="496" y="180" text-anchor="middle" font-size="13">12</text>
<text x="534" y="180" text-anchor="middle" font-size="13">13</text>
<text x="572" y="180" text-anchor="middle" font-size="13">14</text>
<line x1="40" y1="160" x2="40" y2="166" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="78" y1="160" x2="78" y2="166" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="116" y1="160" x2="116" y2="166" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="154" y1="160" x2="154" y2="166" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="192" y1="160" x2="192" y2="166" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="230" y1="160" x2="230" y2="166" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="268" y1="160" x2="268" y2="166" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="306" y1="160" x2="306" y2="166" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="344" y1="160" x2="344" y2="166" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="382" y1="160" x2="382" y2="166" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="420" y1="160" x2="420" y2="166" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="458" y1="160" x2="458" y2="166" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="496" y1="160" x2="496" y2="166" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="534" y1="160" x2="534" y2="166" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="572" y1="160" x2="572" y2="166" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="97" y1="100" x2="97" y2="118" stroke="#1d2a25" stroke-width="1.2"/>
<text x="97" y="96" text-anchor="middle" font-size="13">胃酸 约 1~2</text>
<line x1="306" y1="74" x2="306" y2="118" stroke="#1d2a25" stroke-width="1.2"/>
<text x="306" y="70" text-anchor="middle" font-size="13">纯水 7</text>
<line x1="355.4" y1="100" x2="355.4" y2="118" stroke="#1d2a25" stroke-width="1.2"/>
<text x="355.4" y="96" text-anchor="middle" font-size="13">小苏打水 约 8.3</text>
<line x1="515" y1="74" x2="515" y2="118" stroke="#1d2a25" stroke-width="1.2"/>
<text x="515" y="70" text-anchor="middle" font-size="13">漂白水 约 12~13</text>
<rect x="40" y="120" width="532" height="40" fill="none" stroke="#1d2a25" stroke-width="1.5"/>
<text x="40" y="210" fill="#d0453a" font-size="14" font-weight="bold">酸性（pH &lt; 7）</text>
<text x="306" y="210" text-anchor="middle" fill="#2f8f5b" font-size="14" font-weight="bold">中性</text>
<text x="572" y="210" text-anchor="end" fill="#3a7bd5" font-size="14" font-weight="bold">碱性（pH &gt; 7）</text>
<text x="116" y="236" text-anchor="middle" font-size="13">[H⁺] = 10⁻² mol/L</text>
<text x="306" y="236" text-anchor="middle" font-size="13">10⁻⁷</text>
<text x="496" y="236" text-anchor="middle" font-size="13">10⁻¹²</text>
<text x="310" y="30" text-anchor="middle" font-size="15" font-weight="bold">pH = −lg[H⁺]（[H⁺]：氢离子浓度，mol/L）</text>
<text x="310" y="278" text-anchor="middle" font-size="13">pH 每小 1，[H⁺] 大 10 倍：pH 3 比 pH 5 酸 100 倍</text>
<text x="310" y="304" text-anchor="middle" font-size="13">25℃ 时 [H⁺]·[OH⁻] = 10⁻¹⁴，所以 pH + pOH = 14</text>
</svg>""",
    "朗伯-比尔定律": """<svg viewBox="0 0 620 320" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#1d2a25"/></marker></defs>
<polygon points="40,122 180,122 180,110 212,130 180,150 180,138 40,138" fill="#d08a1d" stroke="none"/>
<text x="110" y="100" text-anchor="middle" fill="#d08a1d" font-size="14" font-weight="bold">入射光 I0</text>
<rect x="220" y="70" width="120" height="120" fill="#3a7bd5" fill-opacity="0.15" stroke="#1d2a25" stroke-width="2.5"/>
<circle cx="327.3" cy="156.4" r="4" fill="#3a7bd5" stroke="none"/>
<circle cx="327.1" cy="143" r="4" fill="#3a7bd5" stroke="none"/>
<circle cx="333.9" cy="116.5" r="4" fill="#3a7bd5" stroke="none"/>
<circle cx="271.5" cy="102.3" r="4" fill="#3a7bd5" stroke="none"/>
<circle cx="333.1" cy="103.4" r="4" fill="#3a7bd5" stroke="none"/>
<circle cx="287.6" cy="157.8" r="4" fill="#3a7bd5" stroke="none"/>
<circle cx="292.3" cy="143.1" r="4" fill="#3a7bd5" stroke="none"/>
<circle cx="232.2" cy="83.3" r="4" fill="#3a7bd5" stroke="none"/>
<circle cx="309.2" cy="98.7" r="4" fill="#3a7bd5" stroke="none"/>
<circle cx="306.3" cy="121.7" r="4" fill="#3a7bd5" stroke="none"/>
<circle cx="266" cy="119.3" r="4" fill="#3a7bd5" stroke="none"/>
<circle cx="253.2" cy="142.8" r="4" fill="#3a7bd5" stroke="none"/>
<circle cx="267.1" cy="77.9" r="4" fill="#3a7bd5" stroke="none"/>
<circle cx="231.9" cy="182.8" r="4" fill="#3a7bd5" stroke="none"/>
<circle cx="293.7" cy="176" r="4" fill="#3a7bd5" stroke="none"/>
<circle cx="232.1" cy="157.6" r="4" fill="#3a7bd5" stroke="none"/>
<circle cx="252.8" cy="78.6" r="4" fill="#3a7bd5" stroke="none"/>
<circle cx="233.1" cy="117.1" r="4" fill="#3a7bd5" stroke="none"/>
<circle cx="333.3" cy="80" r="4" fill="#3a7bd5" stroke="none"/>
<circle cx="250.6" cy="160.3" r="4" fill="#3a7bd5" stroke="none"/>
<circle cx="247.6" cy="116.6" r="4" fill="#3a7bd5" stroke="none"/>
<circle cx="307.5" cy="182.1" r="4" fill="#3a7bd5" stroke="none"/>
<polygon points="350,127 480,127 480,120 500,130 480,140 480,133 350,133" fill="#d08a1d" stroke="none"/>
<text x="425" y="112" text-anchor="middle" fill="#d08a1d" font-size="14" font-weight="bold">透过光 I（变弱）</text>
<rect x="505" y="105" width="50" height="50" fill="none" rx="4" stroke="#1d2a25" stroke-width="2"/>
<text x="530" y="172" text-anchor="middle" font-size="13">检测器</text>
<line x1="220" y1="208" x2="340" y2="208" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#gen-a)" marker-start="url(#gen-a)"/>
<text x="280" y="228" text-anchor="middle" font-size="13">光程 l（比色皿宽）</text>
<text x="280" y="58" text-anchor="middle" fill="#3a7bd5" font-size="13">浓度 c 的溶液</text>
<text x="310" y="266" text-anchor="middle" font-size="15" font-weight="bold">吸光度 A = lg(I0 / I) = ε·l·c</text>
<text x="310" y="290" text-anchor="middle" font-size="13">ε：摩尔吸光系数（由物质和光的波长决定）</text>
<text x="310" y="310" text-anchor="middle" font-size="13">溶液越浓、越厚，吸收越多</text>
</svg>""",
    "化学平衡常数": """<svg viewBox="0 0 640 320" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#1d2a25"/></marker></defs>
<polygon points="270,290 470,290 470,78.4 270,78.4" fill="#2f8f5b" fill-opacity="0.1" stroke="none"/>
<line x1="70" y1="290" x2="484" y2="290" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<line x1="70" y1="290" x2="70" y2="46" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<text x="484" y="312" text-anchor="end">时间 t</text>
<text x="78" y="50">浓度</text>
<polyline points="70,96.8 76.7,111 83.3,123.6 90,134.8 96.7,144.8 103.3,153.7 110,161.6 116.7,168.7 123.3,175 130,180.5 136.7,185.5 143.3,189.9 150,193.8 156.7,197.3 163.3,200.4 170,203.2 176.7,205.7 183.3,207.9 190,209.8 196.7,211.6 203.3,213.1 210,214.5 216.7,215.7 223.3,216.8 230,217.8 236.7,218.6 243.3,219.4 250,220.1 256.7,220.7 263.3,221.2 270,221.7 276.7,222.1 283.3,222.5 290,222.9 296.7,223.2 303.3,223.4 310,223.7 316.7,223.9 323.3,224.1 330,224.2 336.7,224.4 343.3,224.5 350,224.6 356.7,224.7 363.3,224.8 370,224.9 376.7,225 383.3,225.1 390,225.1 396.7,225.2 403.3,225.2 410,225.3 416.7,225.3 423.3,225.3 430,225.4 436.7,225.4 443.3,225.4 450,225.4 456.7,225.5 463.3,225.5 470,225.5" fill="none" stroke="#d0453a" stroke-width="2.5"/>
<polyline points="70,290 76.7,275.8 83.3,263.2 90,252 96.7,242 103.3,233.1 110,225.2 116.7,218.1 123.3,211.8 130,206.3 136.7,201.3 143.3,196.9 150,193 156.7,189.5 163.3,186.4 170,183.6 176.7,181.1 183.3,178.9 190,177 196.7,175.2 203.3,173.7 210,172.3 216.7,171.1 223.3,170 230,169 236.7,168.2 243.3,167.4 250,166.7 256.7,166.1 263.3,165.6 270,165.1 276.7,164.7 283.3,164.3 290,163.9 296.7,163.6 303.3,163.4 310,163.1 316.7,162.9 323.3,162.7 330,162.6 336.7,162.4 343.3,162.3 350,162.2 356.7,162.1 363.3,162 370,161.9 376.7,161.8 383.3,161.7 390,161.7 396.7,161.6 403.3,161.6 410,161.5 416.7,161.5 423.3,161.5 430,161.4 436.7,161.4 443.3,161.4 450,161.4 456.7,161.3 463.3,161.3 470,161.3" fill="none" stroke="#3a7bd5" stroke-width="2.5"/>
<text x="110" y="151.6" fill="#d0453a" font-size="13" font-weight="bold">[A]（反应物）</text>
<text x="118" y="238.8" fill="#3a7bd5" font-size="13" font-weight="bold">[C]（生成物）</text>
<text x="370" y="94.5" text-anchor="middle" fill="#2f8f5b" font-size="14" font-weight="bold">达到平衡</text>
<text x="370" y="131.3" text-anchor="middle" fill="#2f8f5b" font-size="13">浓度不再变化</text>
<text x="466" y="153.2" text-anchor="end" fill="#3a7bd5" font-size="13">[C]</text>
<text x="466" y="243.6" text-anchor="end" fill="#d0453a" font-size="13">[A]</text>
<text x="490" y="70" font-size="14" font-weight="bold">aA + bB ⇌ cC + dD</text>
<text x="490" y="108" font-size="15" font-weight="bold">K = [C]^c·[D]^d</text>
<line x1="490" y1="118" x2="620" y2="118" stroke="#1d2a25" stroke-width="1.5"/>
<text x="555" y="138" text-anchor="middle" font-size="15" font-weight="bold">[A]^a·[B]^b</text>
<text x="490" y="180" font-size="13">平衡时正反应和逆反应</text>
<text x="490" y="200" font-size="13">一样快，比值是定数</text>
<text x="490" y="240" font-size="13">图中 A ⇌ C：K = 2</text>
<text x="490" y="260" font-size="13">K 只随温度变</text>
</svg>""",
    "稀释公式": """<svg viewBox="0 0 620 320" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#1d2a25"/></marker></defs>
<polyline points="60,120 60,260 170,260 170,120" fill="none" stroke="#1d2a25" stroke-width="2.5"/>
<rect x="61.5" y="180" width="107" height="78.5" fill="#3a7bd5" fill-opacity="0.18" stroke="none"/>
<circle cx="104.1" cy="220.1" r="4" fill="#d0453a" stroke="none"/>
<circle cx="126" cy="250.8" r="4" fill="#d0453a" stroke="none"/>
<circle cx="159.7" cy="219.7" r="4" fill="#d0453a" stroke="none"/>
<circle cx="70.6" cy="251.2" r="4" fill="#d0453a" stroke="none"/>
<circle cx="160" cy="250.8" r="4" fill="#d0453a" stroke="none"/>
<circle cx="90.4" cy="249" r="4" fill="#d0453a" stroke="none"/>
<circle cx="138.9" cy="221.2" r="4" fill="#d0453a" stroke="none"/>
<circle cx="71.4" cy="236.1" r="4" fill="#d0453a" stroke="none"/>
<circle cx="69.8" cy="205.1" r="4" fill="#d0453a" stroke="none"/>
<circle cx="157.4" cy="188.7" r="4" fill="#d0453a" stroke="none"/>
<circle cx="158" cy="233.6" r="4" fill="#d0453a" stroke="none"/>
<circle cx="121.5" cy="220.5" r="4" fill="#d0453a" stroke="none"/>
<circle cx="105.6" cy="235.4" r="4" fill="#d0453a" stroke="none"/>
<circle cx="126.3" cy="188.3" r="4" fill="#d0453a" stroke="none"/>
<circle cx="104.8" cy="251.2" r="4" fill="#d0453a" stroke="none"/>
<circle cx="141.6" cy="188.1" r="4" fill="#d0453a" stroke="none"/>
<polyline points="330,60 330,260 530,260 530,60" fill="none" stroke="#1d2a25" stroke-width="2.5"/>
<rect x="331.5" y="80" width="197" height="178.5" fill="#3a7bd5" fill-opacity="0.18" stroke="none"/>
<circle cx="466.4" cy="177.3" r="4" fill="#d0453a" stroke="none"/>
<circle cx="511.9" cy="218.8" r="4" fill="#d0453a" stroke="none"/>
<circle cx="462.9" cy="89.5" r="4" fill="#d0453a" stroke="none"/>
<circle cx="425.4" cy="163.4" r="4" fill="#d0453a" stroke="none"/>
<circle cx="437" cy="236.7" r="4" fill="#d0453a" stroke="none"/>
<circle cx="501.5" cy="119.1" r="4" fill="#d0453a" stroke="none"/>
<circle cx="378.8" cy="248.5" r="4" fill="#d0453a" stroke="none"/>
<circle cx="421.2" cy="97.7" r="4" fill="#d0453a" stroke="none"/>
<circle cx="350.2" cy="91.3" r="4" fill="#d0453a" stroke="none"/>
<circle cx="397.1" cy="207.6" r="4" fill="#d0453a" stroke="none"/>
<circle cx="394.7" cy="119.4" r="4" fill="#d0453a" stroke="none"/>
<circle cx="506.2" cy="179.7" r="4" fill="#d0453a" stroke="none"/>
<circle cx="384.5" cy="104.8" r="4" fill="#d0453a" stroke="none"/>
<circle cx="359.9" cy="181.3" r="4" fill="#d0453a" stroke="none"/>
<circle cx="479.7" cy="209" r="4" fill="#d0453a" stroke="none"/>
<circle cx="387.9" cy="161.5" r="4" fill="#d0453a" stroke="none"/>
<line x1="195" y1="190" x2="300" y2="190" stroke="#1d2a25" stroke-width="3" marker-end="url(#gen-a)"/>
<text x="248" y="178" text-anchor="middle" font-size="14" font-weight="bold">加水</text>
<text x="115" y="286" text-anchor="middle" font-size="14" font-weight="bold">浓度 c1，体积 V1</text>
<text x="430" y="286" text-anchor="middle" font-size="14" font-weight="bold">浓度 c2，体积 V2</text>
<text x="115" y="100" text-anchor="middle" fill="#d0453a" font-size="13">16 个溶质粒子</text>
<text x="430" y="46" text-anchor="middle" fill="#d0453a" font-size="13">还是 16 个，只是更分散</text>
<text x="310" y="312" text-anchor="middle" font-size="15" font-weight="bold">加水不改变溶质的量：c1·V1 = c2·V2</text>
</svg>""",
    "价层电子对互斥理论": """<svg viewBox="0 0 640 320" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<line x1="100" y1="150" x2="158" y2="150" stroke="#1d2a25" stroke-width="3"/>
<circle cx="158" cy="150" r="12" fill="#ffffff" stroke="#d0453a" stroke-width="1.5"/>
<circle cx="158" cy="150" r="12" fill="#d0453a" fill-opacity="0.3" stroke="none"/>
<text x="158" y="155" text-anchor="middle" font-size="13" font-weight="bold">O</text>
<line x1="100" y1="150" x2="42" y2="150" stroke="#1d2a25" stroke-width="3"/>
<circle cx="42" cy="150" r="12" fill="#ffffff" stroke="#d0453a" stroke-width="1.5"/>
<circle cx="42" cy="150" r="12" fill="#d0453a" fill-opacity="0.3" stroke="none"/>
<text x="42" y="155" text-anchor="middle" font-size="13" font-weight="bold">O</text>
<circle cx="100" cy="150" r="15" fill="#c4cac7" stroke="#1d2a25" stroke-width="1.5"/>
<text x="100" y="155" text-anchor="middle" font-size="13" font-weight="bold">C</text>
<text x="100" y="52" text-anchor="middle" font-size="14" font-weight="bold">2 对：直线形</text>
<text x="100" y="232" text-anchor="middle" fill="#d0453a" font-size="15" font-weight="bold">180°</text>
<text x="100" y="256" text-anchor="middle" font-size="13">例 CO₂</text>
<path d="M130,150 A30,30 0 0 0 70,150" fill="none" stroke="#d0453a" stroke-width="1.5" stroke-dasharray="3 3"/>
<line x1="300" y1="150" x2="300" y2="92" stroke="#1d2a25" stroke-width="3"/>
<circle cx="300" cy="92" r="12" fill="#ffffff" stroke="#3a7bd5" stroke-width="1.5"/>
<circle cx="300" cy="92" r="12" fill="#3a7bd5" fill-opacity="0.3" stroke="none"/>
<text x="300" y="97" text-anchor="middle" font-size="13" font-weight="bold">F</text>
<line x1="300" y1="150" x2="249.8" y2="179" stroke="#1d2a25" stroke-width="3"/>
<circle cx="249.8" cy="179" r="12" fill="#ffffff" stroke="#3a7bd5" stroke-width="1.5"/>
<circle cx="249.8" cy="179" r="12" fill="#3a7bd5" fill-opacity="0.3" stroke="none"/>
<text x="249.8" y="184" text-anchor="middle" font-size="13" font-weight="bold">F</text>
<line x1="300" y1="150" x2="350.2" y2="179" stroke="#1d2a25" stroke-width="3"/>
<circle cx="350.2" cy="179" r="12" fill="#ffffff" stroke="#3a7bd5" stroke-width="1.5"/>
<circle cx="350.2" cy="179" r="12" fill="#3a7bd5" fill-opacity="0.3" stroke="none"/>
<text x="350.2" y="184" text-anchor="middle" font-size="13" font-weight="bold">F</text>
<circle cx="300" cy="150" r="15" fill="#c4cac7" stroke="#1d2a25" stroke-width="1.5"/>
<text x="300" y="155" text-anchor="middle" font-size="13" font-weight="bold">B</text>
<text x="300" y="52" text-anchor="middle" font-size="14" font-weight="bold">3 对：平面三角形</text>
<text x="300" y="232" text-anchor="middle" fill="#3a7bd5" font-size="15" font-weight="bold">120°</text>
<text x="300" y="256" text-anchor="middle" font-size="13">例 BF₃</text>
<path d="M275.8,164 A28,28 0 0 0 324.2,164" fill="none" stroke="#3a7bd5" stroke-width="1.5" stroke-dasharray="3 3"/>
<line x1="510" y1="150" x2="510" y2="92" stroke="#1d2a25" stroke-width="3"/>
<circle cx="510" cy="92" r="12" fill="#ffffff" stroke="#2f8f5b" stroke-width="1.5"/>
<circle cx="510" cy="92" r="12" fill="#2f8f5b" fill-opacity="0.3" stroke="none"/>
<text x="510" y="97" text-anchor="middle" font-size="13" font-weight="bold">H</text>
<line x1="510" y1="150" x2="459.8" y2="179" stroke="#1d2a25" stroke-width="3"/>
<circle cx="459.8" cy="179" r="12" fill="#ffffff" stroke="#2f8f5b" stroke-width="1.5"/>
<circle cx="459.8" cy="179" r="12" fill="#2f8f5b" fill-opacity="0.3" stroke="none"/>
<text x="459.8" y="184" text-anchor="middle" font-size="13" font-weight="bold">H</text>
<line x1="510" y1="150" x2="560.2" y2="179" stroke="#1d2a25" stroke-width="3"/>
<circle cx="560.2" cy="179" r="12" fill="#ffffff" stroke="#2f8f5b" stroke-width="1.5"/>
<circle cx="560.2" cy="179" r="12" fill="#2f8f5b" fill-opacity="0.3" stroke="none"/>
<text x="560.2" y="184" text-anchor="middle" font-size="13" font-weight="bold">H</text>
<polygon points="510,150 511.3,191.4 523.3,191.4" fill="#1d2a25" stroke="#1d2a25" stroke-width="1"/>
<circle cx="517.3" cy="199.4" r="12" fill="#ffffff" stroke="#2f8f5b" stroke-width="1.5"/>
<circle cx="517.3" cy="199.4" r="12" fill="#2f8f5b" fill-opacity="0.3" stroke="none"/>
<text x="517.3" y="204.4" text-anchor="middle" font-size="13" font-weight="bold">H</text>
<circle cx="510" cy="150" r="15" fill="#c4cac7" stroke="#1d2a25" stroke-width="1.5"/>
<text x="510" y="155" text-anchor="middle" font-size="13" font-weight="bold">C</text>
<text x="510" y="52" text-anchor="middle" font-size="14" font-weight="bold">4 对：四面体</text>
<text x="510" y="232" text-anchor="middle" fill="#2f8f5b" font-size="15" font-weight="bold">109.5°</text>
<text x="510" y="256" text-anchor="middle" font-size="13">例 CH₄（楔形键朝向你）</text>
<text x="320" y="292" text-anchor="middle" font-size="14" font-weight="bold">中心原子周围的电子对互相排斥，尽量离得最远</text>
<text x="320" y="314" text-anchor="middle" font-size="13">孤对电子也占位置，而且挤得更厉害：H₂O 键角约 104.5°</text>
</svg>""",
    "法拉第电解定律": """<svg viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#d0453a"/></marker><marker id="gen-ao" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#d08a1d"/></marker></defs>
<polyline points="80,120 80,290 360,290 360,120" fill="none" stroke="#1d2a25" stroke-width="2.5"/>
<rect x="82" y="160" width="276" height="128" fill="#3a7bd5" fill-opacity="0.15" stroke="none"/>
<rect x="120" y="100" width="24" height="170" fill="#b87333" fill-opacity="0.5" stroke="#1d2a25" stroke-width="2"/>
<rect x="296" y="100" width="24" height="170" fill="#9aa5a0" fill-opacity="0.6" stroke="#1d2a25" stroke-width="2"/>
<rect x="144" y="160" width="6" height="108" fill="#b87333" stroke="none"/>
<polyline points="132,100 132,50 200,50" fill="none" stroke="#1d2a25" stroke-width="2"/>
<polyline points="308,100 308,50 240,50" fill="none" stroke="#1d2a25" stroke-width="2"/>
<line x1="200" y1="40" x2="200" y2="60" stroke="#1d2a25" stroke-width="4"/>
<line x1="212" y1="34" x2="212" y2="66" stroke="#1d2a25" stroke-width="3"/>
<text x="218" y="36" font-size="14">+</text>
<polyline points="212,50 240,50" fill="none" stroke="#1d2a25" stroke-width="2"/>
<line x1="248" y1="32" x2="298" y2="32" stroke="#d08a1d" stroke-width="2" marker-end="url(#gen-ao)"/>
<text x="273" y="24" text-anchor="middle" fill="#d08a1d" font-size="13">电流 I</text>
<text x="132" y="316" text-anchor="middle" font-size="13">阴极（−）</text>
<text x="308" y="316" text-anchor="middle" font-size="13">阳极（+）</text>
<circle cx="200" cy="200" r="9" fill="#d0453a" fill-opacity="0.3" stroke="#d0453a" stroke-width="1.5"/>
<circle cx="236" cy="226" r="9" fill="#d0453a" fill-opacity="0.3" stroke="#d0453a" stroke-width="1.5"/>
<circle cx="272" cy="200" r="9" fill="#d0453a" fill-opacity="0.3" stroke="#d0453a" stroke-width="1.5"/>
<line x1="190" y1="214" x2="160" y2="214" stroke="#d0453a" stroke-width="2" marker-end="url(#gen-ar)"/>
<text x="236" y="256" text-anchor="middle" fill="#d0453a" font-size="13">Cu²⁺ 游向阴极</text>
<text x="160" y="146" font-size="13">析出的铜</text>
<line x1="168" y1="151" x2="150" y2="176" stroke="#1d2a25" stroke-width="1.2"/>
<text x="390" y="70" font-size="13">通电时间 t：</text>
<text x="390" y="92" font-size="15" font-weight="bold">电量 Q = I·t</text>
<text x="390" y="134" font-size="15" font-weight="bold">m = (Q / F)·(M / z)</text>
<text x="390" y="160" font-size="13">F ≈ 96485 C/mol</text>
<text x="390" y="180" font-size="13">（1 mol 电子的电量）</text>
<text x="390" y="204" font-size="13">M：摩尔质量，z：离子电荷</text>
<text x="390" y="244" font-size="13">例：Cu²⁺，z = 2，M = 64：</text>
<text x="390" y="264" font-size="13">1 A 通 1 小时，析出约 1.19 g</text>
</svg>""",
    "光电效应方程": """<svg viewBox="0 0 640 320" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-ab" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#3a7bd5"/></marker><marker id="gen-ao" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#d08a1d"/></marker></defs>
<rect x="40" y="200" width="330" height="60" fill="#9aa5a0" fill-opacity="0.5" stroke="#1d2a25" stroke-width="2"/>
<text x="205" y="236" text-anchor="middle" font-size="14" font-weight="bold">金属</text>
<polyline points="130,50 126.2,56.5 129.1,59.6 137.4,59.7 143.6,61 142.6,66 137.8,73.1 137,78.1 143.5,79.2 151.7,79.4 154.3,82.6 150.3,89.2 146.7,95.6 149.9,98.5 158.3,98.6 164.3,100 163,105.2 158.2,112.3 157.7,117.1 164.4,118.1 172.5,118.4 174.8,121.7 170.7,128.4 167.3,134.7 170.8,137.4 179.2,137.5 184.9,139 183.4,144.4 178.6,151.5 178.4,156.1 185.3,157 193.3,157.3 195.2,160.8 191,167.6 187.8,173.8 191.6,176.4 200.1,176.4 205.6,178.1 201.2,184.9 203.1,188.4 205,192" fill="none" stroke="#d08a1d" stroke-width="2.5"/>
<polygon points="194.1,184.2 205,192 204.7,178.6" fill="#d08a1d" stroke="none"/>
<text x="118" y="110" text-anchor="end" fill="#d08a1d" font-size="14" font-weight="bold">光子</text>
<text x="118" y="130" text-anchor="end" fill="#d08a1d" font-size="14" font-weight="bold">能量 h·f</text>
<circle cx="220" cy="192" r="7" fill="#3a7bd5" stroke="none"/>
<line x1="226" y1="186" x2="320" y2="92" stroke="#3a7bd5" stroke-width="2.5" marker-end="url(#gen-ab)"/>
<text x="328" y="86" fill="#3a7bd5" font-size="14" font-weight="bold">电子飞出</text>
<text x="328" y="106" fill="#3a7bd5" font-size="14" font-weight="bold">最大动能 Ek</text>
<text x="205" y="286" text-anchor="middle" font-size="13">电子挣脱金属要花掉“逸出功” W</text>
<rect x="470" y="60" width="60" height="80" fill="#3a7bd5" fill-opacity="0.35" stroke="none"/>
<rect x="470" y="140" width="60" height="120" fill="#d0453a" fill-opacity="0.3" stroke="none"/>
<rect x="470" y="60" width="60" height="200" fill="none" stroke="#1d2a25" stroke-width="2"/>
<text x="500" y="106" text-anchor="middle" fill="#3a7bd5" font-size="15" font-weight="bold">Ek</text>
<text x="500" y="206" text-anchor="middle" fill="#d0453a" font-size="15" font-weight="bold">W</text>
<line x1="550" y1="60" x2="550" y2="260" stroke="#d08a1d" stroke-width="1.5" marker-end="url(#gen-ao)" marker-start="url(#gen-ao)"/>
<text x="558" y="165" fill="#d08a1d" font-size="15" font-weight="bold">h·f</text>
<text x="500" y="40" text-anchor="middle" font-size="13" font-weight="bold">能量账</text>
<text x="500" y="286" text-anchor="middle" font-size="15" font-weight="bold">Ek = h·f − W</text>
<text x="500" y="308" text-anchor="middle" font-size="13">h·f &lt; W 时一个电子也打不出</text>
</svg>""",
    "放射性衰变规律": """<svg viewBox="0 0 640 320" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#1d2a25"/></marker></defs>
<line x1="70" y1="280" x2="504" y2="280" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<line x1="70" y1="280" x2="70" y2="36" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<text x="504" y="302" text-anchor="end">时间 t</text>
<text x="78" y="40">剩余原子核数 N</text>
<polyline points="70,70.9 75.2,78.7 80.5,86.3 85.8,93.5 91,100.5 96.2,107.2 101.5,113.7 106.8,119.9 112,125.9 117.2,131.6 122.5,137.2 127.8,142.5 133,147.7 138.2,152.6 143.5,157.4 148.8,162 154,166.4 159.2,170.6 164.5,174.7 169.8,178.7 175,182.5 180.2,186.1 185.5,189.6 190.8,193 196,196.3 201.2,199.4 206.5,202.4 211.8,205.3 217,208.1 222.2,210.8 227.5,213.4 232.8,215.9 238,218.3 243.2,220.6 248.5,222.8 253.8,224.9 259,227 264.2,229 269.5,230.9 274.8,232.7 280,234.5 285.2,236.2 290.5,237.8 295.8,239.4 301,240.9 306.3,242.4 311.5,243.8 316.8,245.2 322,246.5 327.2,247.7 332.5,248.9 337.8,250.1 343,251.2 348.2,252.3 353.5,253.3 358.8,254.3 364,255.3 369.2,256.2 374.5,257.1 379.8,257.9 385,258.8 390.2,259.6 395.5,260.3 400.8,261.1 406,261.8 411.2,262.5 416.5,263.1 421.7,263.7 427,264.4 432.2,264.9 437.5,265.5 442.8,266 448,266.6 453.3,267.1 458.5,267.6 463.7,268 469,268.5 474.2,268.9 479.5,269.3 484.8,269.7 490,270.1" fill="none" stroke="#3a7bd5" stroke-width="2.5"/>
<line x1="165.5" y1="280" x2="165.5" y2="175.5" stroke="#d08a1d" stroke-width="1.2" stroke-dasharray="4 4"/>
<line x1="260.9" y1="280" x2="260.9" y2="227.7" stroke="#d08a1d" stroke-width="1.2" stroke-dasharray="4 4"/>
<line x1="356.4" y1="280" x2="356.4" y2="253.9" stroke="#d08a1d" stroke-width="1.2" stroke-dasharray="4 4"/>
<line x1="70" y1="175.5" x2="165.5" y2="175.5" stroke="#d08a1d" stroke-width="1.2" stroke-dasharray="4 4"/>
<line x1="70" y1="227.7" x2="260.9" y2="227.7" stroke="#d08a1d" stroke-width="1.2" stroke-dasharray="4 4"/>
<line x1="70" y1="253.9" x2="356.4" y2="253.9" stroke="#d08a1d" stroke-width="1.2" stroke-dasharray="4 4"/>
<circle cx="70" cy="70.9" r="4.5" fill="#d0453a" stroke="none"/>
<circle cx="165.5" cy="175.5" r="4.5" fill="#d0453a" stroke="none"/>
<circle cx="260.9" cy="227.7" r="4.5" fill="#d0453a" stroke="none"/>
<circle cx="356.4" cy="253.9" r="4.5" fill="#d0453a" stroke="none"/>
<text x="62" y="75.9" text-anchor="end" font-size="13">N0</text>
<text x="62" y="180.5" text-anchor="end" font-size="13">N0/2</text>
<text x="62" y="232.7" text-anchor="end" font-size="13">N0/4</text>
<text x="62" y="258.9" text-anchor="end" font-size="13">N0/8</text>
<text x="165.5" y="300" text-anchor="middle" fill="#d08a1d" font-size="14" font-weight="bold">T</text>
<text x="260.9" y="300" text-anchor="middle" fill="#d08a1d" font-size="14" font-weight="bold">2T</text>
<text x="356.4" y="300" text-anchor="middle" fill="#d08a1d" font-size="14" font-weight="bold">3T</text>
<text x="194.1" y="116.9" fill="#d0453a" font-size="13">每过一个半衰期 T，剩下一半</text>
<text x="510" y="70" font-size="15" font-weight="bold">N = N0·e^(−λt)</text>
<text x="510" y="96" font-size="13">λ：衰变常数</text>
<text x="510" y="140" font-size="13">半衰期</text>
<text x="510" y="162" font-size="15" font-weight="bold">T = ln2 / λ</text>
<text x="510" y="204" font-size="13">曲线越来越贴近</text>
<text x="510" y="224" font-size="13">t 轴，但碰不到</text>
</svg>""",
    "氢原子能级（玻尔模型）": """<svg viewBox="0 0 640 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-ag" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#2f8f5b"/></marker><marker id="gen-ab" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#3a7bd5"/></marker><marker id="gen-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#d0453a"/></marker></defs>
<line x1="120" y1="60" x2="420" y2="60" stroke="#1d2a25" stroke-width="1.5" stroke-dasharray="5 4"/>
<text x="110" y="65" text-anchor="end" font-size="13">n = ∞</text>
<text x="430" y="65" font-size="13">0 eV</text>
<line x1="120" y1="298" x2="420" y2="298" stroke="#1d2a25" stroke-width="2.5"/>
<text x="110" y="303" text-anchor="end" font-size="13">n = 1</text>
<text x="430" y="303" font-size="13">-13.6 eV</text>
<line x1="120" y1="119.5" x2="420" y2="119.5" stroke="#1d2a25" stroke-width="2.5"/>
<text x="110" y="124.5" text-anchor="end" font-size="13">n = 2</text>
<text x="430" y="124.5" font-size="13">-3.4 eV</text>
<line x1="120" y1="86.4" x2="420" y2="86.4" stroke="#1d2a25" stroke-width="2.5"/>
<text x="110" y="91.4" text-anchor="end" font-size="13">n = 3</text>
<text x="430" y="91.4" font-size="13">-1.51 eV</text>
<line x1="120" y1="74.9" x2="420" y2="74.9" stroke="#1d2a25" stroke-width="1.2"/>
<line x1="120" y1="69.5" x2="420" y2="69.5" stroke="#1d2a25" stroke-width="1.2"/>
<line x1="170" y1="119.5" x2="170" y2="298" stroke="#3a7bd5" stroke-width="2.5" marker-end="url(#gen-ab)"/>
<line x1="210" y1="86.4" x2="210" y2="298" stroke="#3a7bd5" stroke-width="2.5" marker-end="url(#gen-ab)"/>
<text x="220" y="200" fill="#3a7bd5" font-size="13">跳回 n=1：紫外光</text>
<line x1="300" y1="86.4" x2="300" y2="119.5" stroke="#d0453a" stroke-width="2.5" marker-end="url(#gen-ar)"/>
<line x1="350" y1="74.9" x2="350" y2="119.5" stroke="#2f8f5b" stroke-width="2.5" marker-end="url(#gen-ag)"/>
<text x="325" y="140" text-anchor="middle" fill="#d0453a" font-size="13">跳回 n=2：可见光</text>
<text x="500" y="70" font-size="15" font-weight="bold">En = −13.6 eV / n²</text>
<text x="500" y="110" font-size="13">电子只能待在这些</text>
<text x="500" y="130" font-size="13">固定的能级上</text>
<text x="500" y="170" font-size="13">从高能级跳到低能级，</text>
<text x="500" y="190" font-size="13">放出一个光子：</text>
<text x="500" y="214" font-size="15" font-weight="bold">h·f = E高 − E低</text>
<text x="500" y="254" fill="#d0453a" font-size="13">例：3 → 2 放出</text>
<text x="500" y="274" fill="#d0453a" font-size="13">1.89 eV 的红光</text>
</svg>""",
    "时间膨胀": """<svg viewBox="0 0 640 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#1d2a25"/></marker><marker id="gen-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#d0453a"/></marker><marker id="gen-ao" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#d08a1d"/></marker></defs>
<line x1="80" y1="70" x2="140" y2="70" stroke="#1d2a25" stroke-width="4"/>
<line x1="80" y1="250" x2="140" y2="250" stroke="#1d2a25" stroke-width="4"/>
<line x1="100" y1="244" x2="100" y2="78" stroke="#d08a1d" stroke-width="2" marker-end="url(#gen-ao)"/>
<line x1="120" y1="78" x2="120" y2="244" stroke="#d08a1d" stroke-width="2" marker-end="url(#gen-ao)"/>
<line x1="60" y1="70" x2="60" y2="250" stroke="#1d2a25" stroke-width="1.2" marker-end="url(#gen-a)" marker-start="url(#gen-a)"/>
<text x="52" y="165" text-anchor="end" font-size="15" font-weight="bold">L</text>
<text x="110" y="280" text-anchor="middle" font-size="14" font-weight="bold">静止的光钟</text>
<text x="110" y="302" text-anchor="middle" font-size="13">走一趟 Δt0 = 2L/c</text>
<line x1="230" y1="70" x2="290" y2="70" stroke="#1d2a25" stroke-width="4"/>
<line x1="230" y1="250" x2="290" y2="250" stroke="#1d2a25" stroke-width="4"/>
<line x1="340" y1="70" x2="400" y2="70" stroke="#1d2a25" stroke-width="4"/>
<line x1="340" y1="250" x2="400" y2="250" stroke="#1d2a25" stroke-width="4"/>
<line x1="450" y1="70" x2="510" y2="70" stroke="#1d2a25" stroke-width="4"/>
<line x1="450" y1="250" x2="510" y2="250" stroke="#1d2a25" stroke-width="4"/>
<line x1="260" y1="248" x2="368" y2="74" stroke="#d08a1d" stroke-width="2" marker-end="url(#gen-ao)"/>
<line x1="372" y1="74" x2="478" y2="246" stroke="#d08a1d" stroke-width="2" marker-end="url(#gen-ao)"/>
<line x1="260" y1="252" x2="260" y2="268" stroke="#1d2a25" stroke-width="1" stroke-dasharray="2 3"/>
<line x1="370" y1="252" x2="370" y2="268" stroke="#1d2a25" stroke-width="1" stroke-dasharray="2 3"/>
<line x1="480" y1="252" x2="480" y2="268" stroke="#1d2a25" stroke-width="1" stroke-dasharray="2 3"/>
<line x1="280" y1="40" x2="460" y2="40" stroke="#d0453a" stroke-width="2.5" marker-end="url(#gen-ar)"/>
<text x="370" y="32" text-anchor="middle" fill="#d0453a" font-size="13">整个钟以速度 v 运动</text>
<text x="370" y="280" text-anchor="middle" font-size="14" font-weight="bold">地面上的人看：光走斜线，路程更长</text>
<text x="370" y="302" text-anchor="middle" font-size="13">光速不变，所以一趟用时更长：Δt &gt; Δt0</text>
<text x="560" y="100" font-size="15" font-weight="bold">Δt = γ·Δt0</text>
<text x="560" y="140" font-size="14">γ =</text>
<text x="560" y="162" font-size="13">1/√(1−v²/c²)</text>
<text x="560" y="202" font-size="13">v 越接近</text>
<text x="560" y="222" font-size="13">光速，γ 越大</text>
</svg>""",
    "德布罗意关系": """<svg viewBox="0 0 620 320" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#d0453a"/></marker><marker id="gen-ao" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#d08a1d"/></marker></defs>
<circle cx="80" cy="170" r="22" fill="#3a7bd5" fill-opacity="0.3" stroke="#3a7bd5" stroke-width="2"/>
<text x="80" y="175" text-anchor="middle" font-size="15" font-weight="bold">e⁻</text>
<text x="80" y="216" text-anchor="middle" font-size="13">电子（质量 m）</text>
<line x1="104" y1="170" x2="150" y2="170" stroke="#d0453a" stroke-width="3" marker-end="url(#gen-ar)"/>
<text x="126" y="158" text-anchor="middle" fill="#d0453a" font-size="15" font-weight="bold">p</text>
<polyline points="150,120 153.2,118.3 156.3,116.5 159.5,114.7 162.7,112.9 165.8,111.3 169,110 172.2,109 175.3,108.5 178.5,108.5 181.7,109 184.8,110.2 188,111.9 191.2,114.1 194.3,116.9 197.5,120 200.7,123.4 203.8,126.9 207,130.3 210.2,133.5 213.3,136.4 216.5,138.6 219.7,140.1 222.8,140.8 226,140.6 229.2,139.3 232.3,137.1 235.5,133.9 238.7,129.9 241.8,125.2 245,120 248.2,114.5 251.3,109 254.5,103.6 257.7,98.8 260.8,94.8 264,91.7 267.2,89.8 270.3,89.2 273.5,89.9 276.7,92.1 279.8,95.7 283,100.4 286.2,106.2 289.3,112.9 292.5,120 295.7,127.3 298.8,134.5 302,141.2 305.2,147.1 308.3,151.9 311.5,155.3 314.7,157.2 317.8,157.4 321,156 324.2,152.9 327.3,148.4 330.5,142.5 333.7,135.6 336.8,128 340,120 343.2,112 346.3,104.4 349.5,97.5 352.7,91.6 355.8,87.1 359,84 362.2,82.6 365.3,82.8 368.5,84.7 371.7,88.1 374.8,92.9 378,98.8 381.2,105.5 384.3,112.7 387.5,120 390.7,127.1 393.8,133.8 397,139.6 400.2,144.3 403.3,147.9 406.5,150.1 409.7,150.8 412.8,150.2 416,148.3 419.2,145.2 422.3,141.2 425.5,136.4 428.7,131 431.8,125.5 435,120 438.2,114.8 441.3,110.1 444.5,106.1 447.7,102.9 450.8,100.7 454,99.4 457.2,99.2 460.3,99.9 463.5,101.4 466.7,103.6 469.8,106.5 473,109.7 476.2,113.1 479.3,116.6 482.5,120 485.7,123.1 488.8,125.9 492,128.1 495.2,129.8 498.3,131 501.5,131.5 504.7,131.5 507.8,131 511,130 514.2,128.7 517.3,127.1 520.5,125.3 523.7,123.5 526.8,121.7 530,120" fill="none" stroke="#3a7bd5" stroke-width="2.5"/>
<line x1="268.8" y1="71.9" x2="363.8" y2="71.9" stroke="#d08a1d" stroke-width="1.5" marker-end="url(#gen-ao)" marker-start="url(#gen-ao)"/>
<text x="316.2" y="63.9" text-anchor="middle" fill="#d08a1d" font-size="14" font-weight="bold">波长 λ</text>
<line x1="268.8" y1="74.6" x2="268.8" y2="85.4" stroke="#d08a1d" stroke-width="1" stroke-dasharray="2 2"/>
<line x1="363.8" y1="74.6" x2="363.8" y2="85.4" stroke="#d08a1d" stroke-width="1" stroke-dasharray="2 2"/>
<text x="310" y="260" text-anchor="middle" font-size="16" font-weight="bold">λ = h / p</text>
<text x="310" y="284" text-anchor="middle" font-size="13">p = m·v：动量；h ≈ 6.626×10⁻³⁴ J·s</text>
<text x="310" y="306" text-anchor="middle" font-size="13">跑得越快、越重，波长越短；宏观物体的波长小到测不出</text>
</svg>""",
    "康普顿散射": """<svg viewBox="0 0 640 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-ag" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#2f8f5b"/></marker></defs>
<polyline points="40,170 44,176.9 48,172.4 52,163.9 56,165.5 60,174.5 64,176.1 68,167.6 72,163.1 76,170 80,176.9 84,172.4 88,163.9 92,165.5 96,174.5 100,176.1 104,167.6 108,163.1 112,170 116,176.9 120,172.4 124,163.9 128,165.5 132,174.5 136,176.1 140,167.6 144,163.1 148,170 152,176.9 156,172.4 160,163.9 164,165.5 168,174.5 172,176.1 176,167.6 180,163.1 184,170 188,176.9 192,172.4 196,163.9 200,165.5 204,174.5 208,176.1 212,167.6 216,163.1 220,170 224,176.9 228,172.4 232,163.9 236,165.5 240,174.5 244,176.1 248,167.6 252,163.1 256,170 260,176.9 264,172.4 268,163.9 272,165.5 276,170 280,170 284,170" fill="none" stroke="#3a7bd5" stroke-width="2.5"/>
<polygon points="272,176 284,170 272,164" fill="#3a7bd5" stroke="none"/>
<text x="140" y="204" text-anchor="middle" fill="#3a7bd5" font-size="14" font-weight="bold">入射光子，波长 λ</text>
<circle cx="300" cy="170" r="12" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<text x="300" y="175" text-anchor="middle" font-size="13" font-weight="bold">e</text>
<text x="278" y="148" text-anchor="end" font-size="13">静止的电子</text>
<line x1="314" y1="170" x2="540" y2="170" stroke="#1d2a25" stroke-width="1.2" stroke-dasharray="5 4"/>
<polyline points="309,154.4 315.5,153.5 319,151 318.6,146.1 315.7,139.8 313.8,134.1 315.2,130.3 320.5,128.7 327.5,128.1 332.8,126.6 334.2,122.8 332.3,117 329.4,110.8 329,105.9 332.5,103.3 339,102.5 345.5,101.6 349,99 348.6,94.1 345.7,87.9 343.8,82.1 345.2,78.3 350.5,76.8 357.5,76.2 362.8,74.6 364.2,70.8 362.3,65.1 359.4,58.8 359,53.9 362.5,51.4 369,50.5 371,47 373,43.6 375,40.1" fill="none" stroke="#d0453a" stroke-width="2.5"/>
<polygon points="374.2,53.5 375,40.1 363.8,47.5" fill="#d0453a" stroke="none"/>
<text x="387" y="44.1" fill="#d0453a" font-size="14" font-weight="bold">散射光子，波长 λ′（更长）</text>
<line x1="313.6" y1="178.5" x2="435.7" y2="254.8" stroke="#2f8f5b" stroke-width="2.5" marker-end="url(#gen-ag)"/>
<text x="443.7" y="260.8" fill="#2f8f5b" font-size="14" font-weight="bold">反冲电子</text>
<path d="M360,170 A60,60 0 0 0 330,118" fill="none" stroke="#d08a1d" stroke-width="2"/>
<text x="370" y="148" fill="#d08a1d" font-size="16" font-weight="bold">θ</text>
<text x="320" y="290" text-anchor="middle" font-size="15" font-weight="bold">Δλ = λ′ − λ = (h / (me·c))·(1 − cosθ)</text>
<text x="320" y="314" text-anchor="middle" font-size="13">光子把一部分能量交给电子，能量变小，波长变长；θ 越大变得越多</text>
</svg>""",
    "哈勃定律": """<svg viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#1d2a25"/></marker></defs>
<line x1="80" y1="280" x2="494" y2="280" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<line x1="80" y1="280" x2="80" y2="36" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<text x="88" y="40">退行速度 v（km/s）</text>
<text x="280" y="322" text-anchor="middle">距离 d（百万秒差距，Mpc）</text>
<polyline points="80,280 275.6,169.3 471.1,58.6" fill="none" stroke="#d0453a" stroke-width="2.5"/>
<circle cx="115.6" cy="254.8" r="5" fill="#3a7bd5" fill-opacity="0.4" stroke="#3a7bd5" stroke-width="1.5"/>
<circle cx="155.6" cy="242.6" r="5" fill="#3a7bd5" fill-opacity="0.4" stroke="#3a7bd5" stroke-width="1.5"/>
<circle cx="186.7" cy="213.9" r="5" fill="#3a7bd5" fill-opacity="0.4" stroke="#3a7bd5" stroke-width="1.5"/>
<circle cx="222.2" cy="203.8" r="5" fill="#3a7bd5" fill-opacity="0.4" stroke="#3a7bd5" stroke-width="1.5"/>
<circle cx="266.7" cy="166.4" r="5" fill="#3a7bd5" fill-opacity="0.4" stroke="#3a7bd5" stroke-width="1.5"/>
<circle cx="302.2" cy="161.4" r="5" fill="#3a7bd5" fill-opacity="0.4" stroke="#3a7bd5" stroke-width="1.5"/>
<circle cx="346.7" cy="123.3" r="5" fill="#3a7bd5" fill-opacity="0.4" stroke="#3a7bd5" stroke-width="1.5"/>
<circle cx="382.2" cy="114.7" r="5" fill="#3a7bd5" fill-opacity="0.4" stroke="#3a7bd5" stroke-width="1.5"/>
<circle cx="426.7" cy="78.8" r="5" fill="#3a7bd5" fill-opacity="0.4" stroke="#3a7bd5" stroke-width="1.5"/>
<line x1="168.9" y1="280" x2="168.9" y2="285" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="257.8" y1="280" x2="257.8" y2="285" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="346.7" y1="280" x2="346.7" y2="285" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="435.6" y1="280" x2="435.6" y2="285" stroke="#1d2a25" stroke-width="1.5"/>
<text x="168.9" y="300" text-anchor="middle" font-size="13">100</text>
<text x="257.8" y="300" text-anchor="middle" font-size="13">200</text>
<text x="346.7" y="300" text-anchor="middle" font-size="13">300</text>
<text x="435.6" y="300" text-anchor="middle" font-size="13">400</text>
<text x="332.7" y="119.1" text-anchor="end" fill="#d0453a" font-size="14" font-weight="bold">斜率 = H0</text>
<text x="97.8" y="93.1" fill="#3a7bd5" font-size="13">每个点 = 一个星系</text>
<text x="500" y="70" font-size="16" font-weight="bold">v = H0·d</text>
<text x="500" y="106" font-size="13">H0 ≈ 70 km/s/Mpc</text>
<text x="500" y="146" font-size="13">星系离得越远，</text>
<text x="500" y="166" font-size="13">离开我们越快</text>
<text x="500" y="206" font-size="13">说明宇宙在膨胀</text>
<text x="500" y="246" font-size="13">图中的点是示意</text>
</svg>""",
    "不确定性原理": """<svg viewBox="0 0 640 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-ab" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#3a7bd5"/></marker><marker id="gen-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#d0453a"/></marker></defs>
<line x1="40" y1="90" x2="340" y2="90" stroke="#1d2a25" stroke-width="1"/>
<line x1="40" y1="230" x2="340" y2="230" stroke="#1d2a25" stroke-width="1"/>
<line x1="400" y1="130" x2="600" y2="130" stroke="#1d2a25" stroke-width="1"/>
<line x1="400" y1="270" x2="600" y2="270" stroke="#1d2a25" stroke-width="1"/>
<polyline points="40,90 42.1,90 44.3,90 46.4,90 48.6,90 50.7,90 52.9,90 55,90 57.1,90 59.3,90 61.4,90 63.6,90 65.7,90 67.9,90 70,90 72.1,90 74.3,90 76.4,90 78.6,90 80.7,90 82.9,90 85,90 87.1,90 89.3,90 91.4,90 93.6,90 95.7,90 97.9,90 100,90 102.1,90 104.3,90 106.4,90 108.6,90 110.7,90 112.9,90 115,90 117.1,90 119.3,90 121.4,90 123.6,90 125.7,90 127.9,90 130,90 132.1,90 134.3,89.8 136.4,89.7 138.6,89.5 140.7,89.5 142.9,89.7 145,90.3 147.1,91.2 149.3,92.3 151.4,93.2 153.6,93.2 155.7,92 157.9,89.1 160,84.9 162.1,80.6 164.3,77.7 166.4,78.1 168.6,82.8 170.7,91.7 172.9,102.7 175,112.6 177.1,117.7 179.3,115.4 181.4,105.1 183.6,89.1 185.7,71.8 187.9,58.6 190,53.6 192.1,58.6 194.3,71.8 196.4,89.1 198.6,105.1 200.7,115.4 202.9,117.7 205,112.6 207.1,102.7 209.3,91.7 211.4,82.8 213.6,78.1 215.7,77.7 217.9,80.6 220,84.9 222.1,89.1 224.3,92 226.4,93.2 228.6,93.2 230.7,92.3 232.9,91.2 235,90.3 237.1,89.7 239.3,89.5 241.4,89.5 243.6,89.7 245.7,89.8 247.9,90 250,90 252.1,90 254.3,90 256.4,90 258.6,90 260.7,90 262.9,90 265,90 267.1,90 269.3,90 271.4,90 273.6,90 275.7,90 277.9,90 280,90 282.1,90 284.3,90 286.4,90 288.6,90 290.7,90 292.9,90 295,90 297.1,90 299.3,90 301.4,90 303.6,90 305.7,90 307.9,90 310,90 312.1,90 314.3,90 316.4,90 318.6,90 320.7,90 322.9,90 325,90 327.1,90 329.3,90 331.4,90 333.6,90 335.7,90 337.9,90 340,90" fill="none" stroke="#3a7bd5" stroke-width="2"/>
<polyline points="40,230.6 42.1,233.1 44.3,235 46.4,235.8 48.6,235 50.7,232.8 52.9,229.5 55,226 57.1,223.2 59.3,222 61.4,222.9 63.6,225.8 65.7,230.2 67.9,234.9 70,238.7 72.1,240.6 74.3,239.7 76.4,236.1 78.6,230.5 80.7,224.2 82.9,219 85,216.4 87.1,217.2 89.3,221.6 91.4,228.5 93.6,236.5 95.7,243.3 97.9,247 100,246.4 102.1,241.3 104.3,232.8 106.4,223.1 108.6,214.5 110.7,209.5 112.9,209.8 115,215.4 117.1,225.3 119.3,237.1 121.4,247.5 123.6,253.9 125.7,254.2 127.9,248.1 130,236.9 132.1,223.3 134.3,210.9 136.4,203 138.6,202 140.7,208.3 142.9,220.6 145,235.9 147.1,250.1 149.3,259.5 151.4,261.4 153.6,255.1 155.7,242 157.9,225.4 160,209.6 162.1,198.8 164.3,195.9 166.4,202 168.6,215.4 170.7,232.9 172.9,249.9 175,262 177.1,265.8 179.3,260.3 181.4,246.9 183.6,229 185.7,211.3 187.9,198.4 190,193.6 192.1,198.4 194.3,211.3 196.4,229 198.6,246.9 200.7,260.3 202.9,265.8 205,262 207.1,249.9 209.3,232.9 211.4,215.4 213.6,202 215.7,195.9 217.9,198.8 220,209.6 222.1,225.4 224.3,242 226.4,255.1 228.6,261.4 230.7,259.5 232.9,250.1 235,235.9 237.1,220.6 239.3,208.3 241.4,202 243.6,203 245.7,210.9 247.9,223.3 250,236.9 252.1,248.1 254.3,254.2 256.4,253.9 258.6,247.5 260.7,237.1 262.9,225.3 265,215.4 267.1,209.8 269.3,209.5 271.4,214.5 273.6,223.1 275.7,232.8 277.9,241.3 280,246.4 282.1,247 284.3,243.3 286.4,236.5 288.6,228.5 290.7,221.6 292.9,217.2 295,216.4 297.1,219 299.3,224.2 301.4,230.5 303.6,236.1 305.7,239.7 307.9,240.6 310,238.7 312.1,234.9 314.3,230.2 316.4,225.8 318.6,222.9 320.7,222 322.9,223.2 325,226 327.1,229.5 329.3,232.8 331.4,235 333.6,235.8 335.7,235 337.9,233.1 340,230.6" fill="none" stroke="#3a7bd5" stroke-width="2"/>
<polyline points="400,130 400,128.2 403.3,127.7 406.7,127.2 410,126.4 413.3,125.5 416.7,124.5 420,123.3 423.3,121.8 426.7,120.2 430,118.2 433.3,116.1 436.7,113.6 440,110.9 443.3,108 446.7,104.7 450,101.3 453.3,97.6 456.7,93.8 460,89.9 463.3,85.9 466.7,81.9 470,78 473.3,74.2 476.7,70.6 480,67.3 483.3,64.4 486.7,61.9 490,59.9 493.3,58.5 496.7,57.6 500,57.3 503.3,57.6 506.7,58.5 510,59.9 513.3,61.9 516.7,64.4 520,67.3 523.3,70.6 526.7,74.2 530,78 533.3,81.9 536.7,85.9 540,89.9 543.3,93.8 546.7,97.6 550,101.3 553.3,104.7 556.7,108 560,110.9 563.3,113.6 566.7,116.1 570,118.2 573.3,120.2 576.7,121.8 580,123.3 583.3,124.5 586.7,125.5 590,126.4 593.3,127.2 596.7,127.7 600,128.2 600,130" fill="#d0453a" fill-opacity="0.2" stroke="#d0453a" stroke-width="2"/>
<polyline points="400,270 400,270 403.3,270 406.7,270 410,270 413.3,270 416.7,270 420,270 423.3,270 426.7,270 430,270 433.3,270 436.7,270 440,270 443.3,270 446.7,270 450,270 453.3,270 456.7,270 460,270 463.3,270 466.7,270 470,269.9 473.3,269.6 476.7,268.6 480,265.9 483.3,260.2 486.7,249.8 490,234.6 493.3,217.2 496.7,202.9 500,197.3 503.3,202.9 506.7,217.2 510,234.6 513.3,249.8 516.7,260.2 520,265.9 523.3,268.6 526.7,269.6 530,269.9 533.3,270 536.7,270 540,270 543.3,270 546.7,270 550,270 553.3,270 556.7,270 560,270 563.3,270 566.7,270 570,270 573.3,270 576.7,270 580,270 583.3,270 586.7,270 590,270 593.3,270 596.7,270 600,270 600,270" fill="#d0453a" fill-opacity="0.2" stroke="#d0453a" stroke-width="2"/>
<line x1="165" y1="128.2" x2="215" y2="128.2" stroke="#3a7bd5" stroke-width="1.5" marker-end="url(#gen-ab)" marker-start="url(#gen-ab)"/>
<text x="221" y="133.2" fill="#3a7bd5" font-size="13" font-weight="bold">Δx 小</text>
<line x1="77.5" y1="268.2" x2="302.5" y2="268.2" stroke="#3a7bd5" stroke-width="1.5" marker-end="url(#gen-ab)" marker-start="url(#gen-ab)"/>
<text x="308.5" y="273.2" fill="#3a7bd5" font-size="13" font-weight="bold">Δx 大</text>
<line x1="463.3" y1="84.9" x2="536.7" y2="84.9" stroke="#d0453a" stroke-width="1.5" marker-end="url(#gen-ar)" marker-start="url(#gen-ar)"/>
<text x="566.7" y="60.9" fill="#d0453a" font-size="13" font-weight="bold">Δp 大</text>
<line x1="491.7" y1="224.9" x2="508.3" y2="224.9" stroke="#d0453a" stroke-width="1.5" marker-end="url(#gen-ar)" marker-start="url(#gen-ar)"/>
<text x="526.7" y="200.9" fill="#d0453a" font-size="13" font-weight="bold">Δp 小</text>
<text x="190" y="32" text-anchor="middle" fill="#3a7bd5" font-size="14" font-weight="bold">位置（粒子的波）</text>
<text x="500" y="32" text-anchor="middle" fill="#d0453a" font-size="14" font-weight="bold">动量的分布</text>
<text x="320" y="308" text-anchor="middle" font-size="14" font-weight="bold">Δx·Δp ≥ ħ/2：位置越确定，动量就越不确定，反过来也一样</text>
<text x="320" y="326" text-anchor="middle" font-size="13">ħ = h/(2π)</text>
</svg>""",
    "板块构造学说": """<svg viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#1d2a25"/></marker><marker id="gen-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#d0453a"/></marker></defs>
<rect x="20" y="150" width="600" height="150" fill="#d08a1d" fill-opacity="0.15" stroke="none"/>
<text x="320" y="290" text-anchor="middle" fill="#d08a1d" font-size="13">地幔（缓慢对流）</text>
<polygon points="20,110 240,110 300,96 360,110 470,110 470,150 360,150 300,138 240,150 20,150" fill="#3a7bd5" fill-opacity="0.25" stroke="#1d2a25" stroke-width="2"/>
<polygon points="470,110 620,60 620,150 520,160 470,150" fill="#2f8f5b" fill-opacity="0.25" stroke="#1d2a25" stroke-width="2"/>
<polygon points="470,150 520,160 560,230 535,236 480,170" fill="#3a7bd5" fill-opacity="0.25" stroke="#1d2a25" stroke-width="1.5"/>
<polygon points="540,84 562,52 584,77" fill="#d0453a" fill-opacity="0.5" stroke="#d0453a" stroke-width="2"/>
<path d="M300,138 L300,230" fill="none" stroke="#d0453a" stroke-width="3" stroke-dasharray="6 4"/>
<line x1="300" y1="210" x2="300" y2="145" stroke="#d0453a" stroke-width="2.5" marker-end="url(#gen-ar)"/>
<line x1="240" y1="126" x2="120" y2="126" stroke="#1d2a25" stroke-width="2.5" marker-end="url(#gen-a)"/>
<line x1="360" y1="126" x2="440" y2="126" stroke="#1d2a25" stroke-width="2.5" marker-end="url(#gen-a)"/>
<line x1="478" y1="172" x2="520" y2="212" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<text x="300" y="86" text-anchor="middle" fill="#d0453a" font-size="13" font-weight="bold">洋中脊</text>
<text x="300" y="252" text-anchor="middle" fill="#d0453a" font-size="13">岩浆上涌</text>
<text x="130" y="100" text-anchor="middle" fill="#3a7bd5" font-size="13">大洋板块</text>
<text x="400" y="100" text-anchor="middle" fill="#3a7bd5" font-size="13">大洋板块</text>
<text x="560" y="112" text-anchor="middle" fill="#2f8f5b" font-size="13">大陆板块</text>
<text x="470" y="98" text-anchor="end" font-size="13">海沟</text>
<text x="562" y="44" text-anchor="middle" fill="#d0453a" font-size="13">火山</text>
<text x="550" y="254" text-anchor="middle" font-size="13">俯冲</text>
<text x="320" y="326" text-anchor="middle" font-size="13">板块分开处形成洋中脊；相撞处一块俯冲到另一块下面，形成海沟和火山</text>
<text x="20" y="32" font-size="14" font-weight="bold">地球表层像碎成几大块的蛋壳，浮在地幔上，每年移动几厘米</text>
</svg>""",
    "潮汐的成因": """<svg viewBox="0 0 640 320" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#d0453a"/></marker></defs>
<ellipse cx="220" cy="170" rx="118" ry="92" fill="#3a7bd5" fill-opacity="0.15" stroke="#3a7bd5" stroke-width="2" stroke-dasharray="6 4"/>
<circle cx="220" cy="170" r="85" fill="#2f8f5b" fill-opacity="0.15" stroke="#2f8f5b" stroke-width="2.5"/>
<text x="220" y="140" text-anchor="middle" fill="#2f8f5b" font-size="14" font-weight="bold">地球</text>
<circle cx="560" cy="170" r="26" fill="#c4cac7" stroke="#1d2a25" stroke-width="2"/>
<text x="560" y="218" text-anchor="middle" font-size="14" font-weight="bold">月球</text>
<line x1="305" y1="170" x2="385" y2="170" stroke="#d0453a" stroke-width="3" marker-end="url(#gen-ar)"/>
<line x1="212" y1="176" x2="268" y2="176" stroke="#d0453a" stroke-width="3" marker-end="url(#gen-ar)"/>
<line x1="135" y1="170" x2="175" y2="170" stroke="#d0453a" stroke-width="3" marker-end="url(#gen-ar)"/>
<text x="345" y="158" text-anchor="middle" fill="#d0453a" font-size="13" font-weight="bold">强</text>
<text x="240" y="196" text-anchor="middle" fill="#d0453a" font-size="13" font-weight="bold">中</text>
<text x="155" y="158" text-anchor="middle" fill="#d0453a" font-size="13" font-weight="bold">弱</text>
<text x="342" y="210" fill="#3a7bd5" font-size="13">涨潮</text>
<text x="98" y="210" text-anchor="end" fill="#3a7bd5" font-size="13">涨潮</text>
<text x="220" y="72" text-anchor="middle" fill="#3a7bd5" font-size="13">落潮</text>
<text x="220" y="282" text-anchor="middle" fill="#3a7bd5" font-size="13">落潮</text>
<text x="20" y="300" fill="#d0453a" font-size="13">红箭头：月球的引力，离月球越近越强</text>
<text x="420" y="60" font-size="13">近月一侧的水被拉得</text>
<text x="420" y="80" font-size="13">比地心多，鼓起来；</text>
<text x="420" y="110" font-size="13">远月一侧的水被拉得</text>
<text x="420" y="130" font-size="13">比地心少，“落在后面”</text>
<text x="420" y="150" font-size="13">也鼓起来</text>
<text x="420" y="250" font-size="13">所以一天约两次涨潮</text>
<text x="420" y="270" font-size="13">（太阳也有类似作用）</text>
</svg>""",
    "大气压随高度的变化": """<svg viewBox="0 0 640 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#1d2a25"/></marker></defs>
<line x1="80" y1="280" x2="474" y2="280" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<line x1="80" y1="280" x2="80" y2="36" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<text x="88" y="40">气压 p / p0</text>
<text x="270" y="320" text-anchor="middle">海拔 h（km）</text>
<polyline points="80,70.9 86.3,79 92.7,86.9 99,94.4 105.3,101.6 111.7,108.5 118,115.2 124.3,121.6 130.7,127.8 137,133.7 143.3,139.4 149.7,144.9 156,150.1 162.3,155.2 168.7,160 175,164.7 181.3,169.2 187.7,173.5 194,177.6 200.3,181.6 206.7,185.5 213,189.1 219.3,192.7 225.7,196.1 232,199.3 238.3,202.5 244.7,205.5 251,208.4 257.3,211.2 263.7,213.8 270,216.4 276.3,218.9 282.7,221.3 289,223.6 295.3,225.8 301.7,227.9 308,229.9 314.3,231.8 320.7,233.7 327,235.5 333.3,237.2 339.7,238.9 346,240.5 352.3,242 358.7,243.5 365,244.9 371.3,246.3 377.7,247.6 384,248.9 390.3,250.1 396.7,251.2 403,252.4 409.3,253.4 415.7,254.5 422,255.5 428.3,256.4 434.7,257.3 441,258.2 447.3,259.1 453.7,259.9 460,260.7" fill="none" stroke="#3a7bd5" stroke-width="2.5"/>
<line x1="175" y1="280" x2="175" y2="285" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="270" y1="280" x2="270" y2="285" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="365" y1="280" x2="365" y2="285" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="460" y1="280" x2="460" y2="285" stroke="#1d2a25" stroke-width="1.5"/>
<text x="175" y="300" text-anchor="middle" font-size="13">5</text>
<text x="270" y="300" text-anchor="middle" font-size="13">10</text>
<text x="365" y="300" text-anchor="middle" font-size="13">15</text>
<text x="460" y="300" text-anchor="middle" font-size="13">20</text>
<text x="72" y="75.9" text-anchor="end" font-size="13">1</text>
<line x1="239.6" y1="280" x2="239.6" y2="203.1" stroke="#d0453a" stroke-width="1.2" stroke-dasharray="4 4"/>
<line x1="80" y1="203.1" x2="239.6" y2="203.1" stroke="#d0453a" stroke-width="1.2" stroke-dasharray="4 4"/>
<circle cx="239.6" cy="203.1" r="5" fill="#d0453a" stroke="none"/>
<text x="72" y="208.1" text-anchor="end" fill="#d0453a" font-size="13">37%</text>
<text x="247.6" y="193.1" fill="#d0453a" font-size="13" font-weight="bold">h = H ≈ 8.4 km</text>
<circle cx="248.2" cy="207.1" r="5" fill="#d08a1d" stroke="none"/>
<text x="289" y="150.4" fill="#d08a1d" font-size="13">珠峰顶约 8.85 km：</text>
<text x="289" y="168.4" fill="#d08a1d" font-size="13">约 1/3 个大气压</text>
<text x="490" y="70" font-size="15" font-weight="bold">p = p0·e^(−h/H)</text>
<text x="490" y="106" font-size="13">p0：海平面气压</text>
<text x="490" y="126" font-size="13">H：标高，约 8.4 km</text>
<text x="490" y="166" font-size="13">每升高 H，气压</text>
<text x="490" y="186" font-size="13">降到原来的 1/e</text>
<text x="490" y="226" font-size="13">约 5.5 km 高处</text>
<text x="490" y="246" font-size="13">气压只剩一半左右</text>
</svg>""",
    "温室效应": """<svg viewBox="0 0 640 320" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-ao" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#d08a1d"/></marker></defs>
<circle cx="60" cy="50" r="30" fill="#d08a1d" fill-opacity="0.5" stroke="#d08a1d" stroke-width="2"/>
<text x="60" y="98" text-anchor="middle" fill="#d08a1d" font-size="13" font-weight="bold">太阳</text>
<rect x="20" y="120" width="600" height="60" fill="#3a7bd5" fill-opacity="0.12" stroke="none"/>
<text x="612" y="138" text-anchor="end" fill="#3a7bd5" font-size="13">大气（含 CO₂、水汽）</text>
<rect x="20" y="270" width="600" height="30" fill="#2f8f5b" fill-opacity="0.35" stroke="none"/>
<text x="320" y="291" text-anchor="middle" fill="#2f8f5b" font-size="13" font-weight="bold">地面</text>
<line x1="80" y1="75" x2="170" y2="266" stroke="#d08a1d" stroke-width="3" marker-end="url(#gen-ao)"/>
<line x1="120" y1="70" x2="240" y2="266" stroke="#d08a1d" stroke-width="3" marker-end="url(#gen-ao)"/>
<text x="132" y="210" text-anchor="end" fill="#d08a1d" font-size="14" font-weight="bold">可见光</text>
<text x="140" y="230" text-anchor="end" fill="#d08a1d" font-size="13">穿过大气</text>
<polyline points="330,266 336,262 329.8,257.9 324,253.9 330.4,249.8 336,245.8 329.4,241.8 324,237.7 330.7,233.7 335.9,229.6 329.1,225.6 324.1,221.6 331.1,217.5 335.9,213.5 328.7,209.5 324.2,205.4 331.5,201.4 335.8,197.3 328.4,193.3 324.3,189.3 331.8,185.2 335.7,181.2 328,177.1 324.4,173.1 332.2,169.1 335.6,165 327.7,161 324.5,156.9 332.5,152.9 335.4,148.9 327.3,144.8 324.7,140.8 332.8,136.7 335.2,132.7 327,128.7 324.9,124.6 333.2,120.6 335.1,116.5 326.7,112.5 325.1,108.5 333.5,104.4 334.8,100.4 326.4,96.4 325.3,92.3 333.8,88.3 334.6,84.2 326.1,80.2 325.5,76.2 334,72.1 330,68.1 330,64 330,60" fill="none" stroke="#d0453a" stroke-width="2"/>
<polygon points="336,72 330,60 324,72" fill="#d0453a" stroke="none"/>
<text x="342" y="70" fill="#d0453a" font-size="13">少部分散到太空</text>
<polyline points="390,266 396,262 390,258 384,254 390,250 396,246 390,242 384,238 390,234 396,230 390,226 384,222 390,218 396,214 390,210 384,206 390,202 396,198 390,194 384,190 390,186 396,182 390,178 384,174 390,170 396,166 390,162 390,158 390,154 390,150" fill="none" stroke="#d0453a" stroke-width="2"/>
<polygon points="396,162 390,150 384,162" fill="#d0453a" stroke="none"/>
<polyline points="460,266 466,262 460,258 454,254 460,250 466,246 460,242 454,238 460,234 466,230 460,226 454,222 460,218 466,214 460,210 454,206 460,202 466,198 460,194 454,190 460,186 466,182 460,178 454,174 460,170 466,166 460,162 460,158 460,154 460,150" fill="none" stroke="#d0453a" stroke-width="2"/>
<polygon points="466,162 460,150 454,162" fill="#d0453a" stroke="none"/>
<polyline points="425,150 419,154.1 425.3,158.1 431,162.2 424.3,166.3 419.1,170.4 426,174.4 430.9,178.5 423.7,182.6 419.2,186.6 426.7,190.7 430.7,194.8 423,198.9 419.4,202.9 427.3,207 430.5,211.1 422.4,215.1 419.7,219.2 427.9,223.3 430.2,227.4 421.8,231.4 420,235.5 428.5,239.6 429.8,243.6 421.3,247.7 420.4,251.8 425,255.9 425,259.9 425,264" fill="none" stroke="#d0453a" stroke-width="2"/>
<polygon points="419,252 425,264 431,252" fill="#d0453a" stroke="none"/>
<polyline points="495,150 489,154.1 495.3,158.1 501,162.2 494.3,166.3 489.1,170.4 496,174.4 500.9,178.5 493.7,182.6 489.2,186.6 496.7,190.7 500.7,194.8 493,198.9 489.4,202.9 497.3,207 500.5,211.1 492.4,215.1 489.7,219.2 497.9,223.3 500.2,227.4 491.8,231.4 490,235.5 498.5,239.6 499.8,243.6 491.3,247.7 490.4,251.8 495,255.9 495,259.9 495,264" fill="none" stroke="#d0453a" stroke-width="2"/>
<polygon points="489,252 495,264 501,252" fill="#d0453a" stroke="none"/>
<circle cx="390" cy="150" r="5" fill="#d0453a" stroke="none"/>
<circle cx="460" cy="150" r="5" fill="#d0453a" stroke="none"/>
<text x="318" y="216" text-anchor="end" fill="#d0453a" font-size="14" font-weight="bold">地面发出红外线</text>
<text x="380" y="110" fill="#d0453a" font-size="13">被大气吸收，再向下发射</text>
<text x="110" y="26" font-size="14" font-weight="bold">进来容易，出去难：</text>
<text x="110" y="48" font-size="13">地面保住了热量，平均气温约 15℃</text>
<text x="110" y="68" font-size="13">（没有大气时约 −18℃）</text>
</svg>""",
    "科里奥利力": """<svg viewBox="0 0 640 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#d0453a"/></marker><marker id="gen-ao" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#d08a1d"/></marker></defs>
<circle cx="200" cy="175" r="135" fill="#3a7bd5" fill-opacity="0.08" stroke="#3a7bd5" stroke-width="2.5"/>
<line x1="65" y1="175" x2="335" y2="175" stroke="#1d2a25" stroke-width="1.5" stroke-dasharray="6 4"/>
<text x="341" y="180" font-size="13">赤道</text>
<ellipse cx="200" cy="175" rx="30" ry="135" fill="none" stroke="#1d2a25" stroke-width="1" stroke-dasharray="3 4"/>
<path d="M140,22 A60,14 0 0 0 260,22" fill="none" stroke="#d08a1d" stroke-width="2" marker-end="url(#gen-ao)"/>
<text x="266" y="26" fill="#d08a1d" font-size="13">自转方向（自西向东）</text>
<line x1="160" y1="145" x2="160" y2="65" stroke="#1d2a25" stroke-width="1.5" stroke-dasharray="5 4"/>
<path d="M160,145 Q162,85 210,65" fill="none" stroke="#d0453a" stroke-width="2.5" marker-end="url(#gen-ar)"/>
<line x1="160" y1="205" x2="160" y2="285" stroke="#1d2a25" stroke-width="1.5" stroke-dasharray="5 4"/>
<path d="M160,205 Q162,265 210,285" fill="none" stroke="#d0453a" stroke-width="2.5" marker-end="url(#gen-ar)"/>
<text x="150" y="115" text-anchor="end" font-size="13">北半球</text>
<text x="150" y="135" text-anchor="end" fill="#d0453a" font-size="13" font-weight="bold">偏向右</text>
<text x="150" y="235" text-anchor="end" font-size="13">南半球</text>
<text x="150" y="255" text-anchor="end" fill="#d0453a" font-size="13" font-weight="bold">偏向左</text>
<text x="222" y="83" fill="#d0453a" font-size="13">实际路径</text>
<text x="400" y="80" font-size="15" font-weight="bold">F = 2·m·v·ω·sin(纬度)</text>
<text x="400" y="104" font-size="13">ω：地球自转角速度</text>
<text x="400" y="144" font-size="13">虚线：想走的直线</text>
<text x="400" y="164" fill="#d0453a" font-size="13">红线：地面上看到的弯路</text>
<text x="400" y="204" font-size="13">纬度越高越明显，</text>
<text x="400" y="224" font-size="13">赤道上为 0</text>
<text x="400" y="264" font-size="13">台风在北半球逆时针转，</text>
<text x="400" y="284" font-size="13">南半球顺时针转</text>
</svg>""",
    "关节力矩与肌肉力": """<svg viewBox="0 0 640 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-ab" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#3a7bd5"/></marker><marker id="gen-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#d0453a"/></marker></defs>
<rect x="102" y="50" width="30" height="145" fill="#e8d6c4" rx="12" stroke="#1d2a25" stroke-width="2"/>
<rect x="112" y="186" width="330" height="28" fill="#e8d6c4" rx="12" stroke="#1d2a25" stroke-width="2"/>
<circle cx="120" cy="200" r="9" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<text x="94" y="205" text-anchor="end" font-size="13">肘关节</text>
<text x="94" y="223" text-anchor="end" font-size="13">（支点）</text>
<text x="90" y="110" text-anchor="end" font-size="13">上臂</text>
<text x="300" y="205" text-anchor="middle" font-size="13">前臂</text>
<path d="M128,70 Q165,120 160,186" fill="none" stroke="#d0453a" stroke-width="6"/>
<line x1="160" y1="180" x2="160" y2="90" stroke="#d0453a" stroke-width="3" marker-end="url(#gen-ar)"/>
<text x="168" y="105" fill="#d0453a" font-size="14" font-weight="bold">肌肉力 Fm</text>
<circle cx="420" cy="230" r="16" fill="#9aa5a0" stroke="#1d2a25" stroke-width="2"/>
<line x1="420" y1="248" x2="420" y2="310" stroke="#3a7bd5" stroke-width="3" marker-end="url(#gen-ab)"/>
<text x="430" y="300" fill="#3a7bd5" font-size="14" font-weight="bold">重物 F</text>
<line x1="120" y1="240" x2="160" y2="240" stroke="#d0453a" stroke-width="1.5" marker-end="url(#gen-ar)" marker-start="url(#gen-ar)"/>
<text x="140" y="258" text-anchor="middle" fill="#d0453a" font-size="13">4 cm</text>
<line x1="120" y1="278" x2="420" y2="278" stroke="#3a7bd5" stroke-width="1.5" marker-end="url(#gen-ab)" marker-start="url(#gen-ab)"/>
<text x="270" y="272" text-anchor="middle" fill="#3a7bd5" font-size="13">外力臂约 30 cm</text>
<text x="470" y="60" font-size="14" font-weight="bold">Fm × 肌肉力臂</text>
<text x="470" y="82" font-size="14" font-weight="bold">= F × 外力臂</text>
<text x="470" y="122" font-size="13">例：手拿 5 kg（约 50 N）</text>
<text x="470" y="142" font-size="13">Fm = 50 × 30 / 4</text>
<text x="470" y="162" font-size="13">≈ 375 N</text>
<text x="470" y="202" font-size="13">肌肉离支点很近，</text>
<text x="470" y="222" font-size="13">要用好几倍的力，</text>
<text x="470" y="242" font-size="13">换来手的大幅快速动作</text>
</svg>""",
    "步态周期": """<svg viewBox="0 0 640 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<rect x="60" y="90" width="276" height="34" fill="#2f8f5b" fill-opacity="0.5" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="336" y="90" width="184" height="34" fill="#3a7bd5" fill-opacity="0.35" stroke="#1d2a25" stroke-width="1.5"/>
<text x="198" y="112" text-anchor="middle" font-size="13" font-weight="bold">支撑相 约 60%（脚踩在地上）</text>
<text x="428" y="112" text-anchor="middle" font-size="13" font-weight="bold">摆动相 约 40%</text>
<text x="52" y="112" text-anchor="end" font-size="13">右脚</text>
<rect x="60" y="150" width="46" height="34" fill="#2f8f5b" fill-opacity="0.5" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="106" y="150" width="184" height="34" fill="#3a7bd5" fill-opacity="0.35" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="290" y="150" width="230" height="34" fill="#2f8f5b" fill-opacity="0.5" stroke="#1d2a25" stroke-width="1.5"/>
<text x="52" y="172" text-anchor="end" font-size="13">左脚</text>
<text x="198" y="172" text-anchor="middle" font-size="13">摆动</text>
<text x="405" y="172" text-anchor="middle" font-size="13">支撑</text>
<rect x="60" y="196" width="46" height="10" fill="#d08a1d" stroke="none"/>
<rect x="290" y="196" width="46" height="10" fill="#d08a1d" stroke="none"/>
<text x="198" y="222" text-anchor="middle" fill="#d08a1d" font-size="13">橙色：双脚同时着地（各约 10%）</text>
<line x1="60" y1="80" x2="60" y2="210" stroke="#1d2a25" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="336" y1="80" x2="336" y2="210" stroke="#1d2a25" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="520" y1="80" x2="520" y2="210" stroke="#1d2a25" stroke-width="1" stroke-dasharray="3 3"/>
<text x="60" y="250" text-anchor="middle" font-size="13">0%</text>
<text x="106" y="250" text-anchor="middle" font-size="13">10%</text>
<text x="290" y="250" text-anchor="middle" font-size="13">50%</text>
<text x="336" y="250" text-anchor="middle" font-size="13">60%</text>
<text x="520" y="250" text-anchor="middle" font-size="13">100%</text>
<line x1="60" y1="236" x2="60" y2="240" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="106" y1="236" x2="106" y2="240" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="290" y1="236" x2="290" y2="240" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="336" y1="236" x2="336" y2="240" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="520" y1="236" x2="520" y2="240" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="60" y1="236" x2="520" y2="236" stroke="#1d2a25" stroke-width="1.5"/>
<text x="60" y="72" font-size="13">右脚跟着地</text>
<text x="336" y="72" text-anchor="middle" font-size="13">右脚尖离地</text>
<text x="520" y="72" text-anchor="end" font-size="13">右脚跟再次着地</text>
<text x="320" y="32" text-anchor="middle" font-size="15" font-weight="bold">一个步态周期：同一只脚两次着地之间</text>
<text x="320" y="284" text-anchor="middle" font-size="13">走得越快，支撑相占比越小；跑步时会出现双脚都离地的腾空期</text>
</svg>""",
    "行走的倒立摆模型与弗劳德数": """<svg viewBox="0 0 640 320" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-ag" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#2f8f5b"/></marker><marker id="gen-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#d0453a"/></marker></defs>
<line x1="30" y1="280" x2="420" y2="280" stroke="#1d2a25" stroke-width="2"/>
<path d="M110.7,149.8 A170,170 0 0 1 329.3,149.8" fill="none" stroke="#3a7bd5" stroke-width="2" stroke-dasharray="6 4"/>
<line x1="220" y1="280" x2="135" y2="132.8" stroke="#1d2a25" stroke-width="1.5" stroke-dasharray="4 4"/>
<line x1="220" y1="280" x2="305" y2="132.8" stroke="#1d2a25" stroke-width="1.5" stroke-dasharray="4 4"/>
<line x1="220" y1="280" x2="190.5" y2="112.6" stroke="#1d2a25" stroke-width="4"/>
<circle cx="190.5" cy="112.6" r="18" fill="#d08a1d" fill-opacity="0.6" stroke="#1d2a25" stroke-width="2"/>
<text x="166.5" y="100.6" text-anchor="end" fill="#d08a1d" font-size="13" font-weight="bold">身体重心 m</text>
<line x1="186" y1="87" x2="260.8" y2="88.3" stroke="#d0453a" stroke-width="2.5" marker-end="url(#gen-ar)"/>
<text x="231.2" y="74.1" fill="#d0453a" font-size="14" font-weight="bold">速度 v</text>
<line x1="220.5" y1="116.6" x2="220.5" y2="182.6" stroke="#2f8f5b" stroke-width="2" marker-end="url(#gen-ag)"/>
<text x="228.5" y="162.6" fill="#2f8f5b" font-size="14" font-weight="bold">重力 g</text>
<circle cx="220" cy="280" r="5" fill="#1d2a25" stroke="none"/>
<text x="220" y="302" text-anchor="middle" font-size="13">脚（支点）</text>
<text x="170" y="225" text-anchor="end" font-size="14" font-weight="bold">腿长 L</text>
<text x="220" y="40" text-anchor="middle" fill="#3a7bd5" font-size="13">重心沿圆弧（蓝虚线）翻过支撑脚</text>
<text x="460" y="70" font-size="15" font-weight="bold">Fr = v² / (g·L)</text>
<text x="460" y="110" font-size="13">像倒着的单摆：</text>
<text x="460" y="130" font-size="13">重力把重心拉在弧上</text>
<text x="460" y="170" font-size="13">Fr 达到约 0.5 时，</text>
<text x="460" y="190" font-size="13">人通常改走为跑</text>
<text x="460" y="230" font-size="13">Fr 相同时，高矮不同的</text>
<text x="460" y="250" font-size="13">人（动物）步态相似</text>
</svg>""",
    "体重指数": """<svg viewBox="0 0 640 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#1d2a25"/></marker></defs>
<polygon points="80,280 99,280 118,280 137,280 156,280 175,280 194,280 213,280 232,280 251,280 270,280 289,280 308,280 327,280 346,280 365,280 384,280 403,280 422,280 441,280 460,280 460,192 441,196.6 422,201.1 403,205.6 384,210.1 365,214.5 346,218.8 327,223.1 308,227.4 289,231.6 270,235.8 251,239.9 232,243.9 213,247.9 194,251.9 175,255.8 156,259.7 137,263.5 118,267.3 99,271 80,274.7" fill="#3a7bd5" fill-opacity="0.13" stroke="none"/>
<polygon points="80,274.7 99,271 118,267.3 137,263.5 156,259.7 175,255.8 194,251.9 213,247.9 232,243.9 251,239.9 270,235.8 289,231.6 308,227.4 327,223.1 346,218.8 365,214.5 384,210.1 403,205.6 422,201.1 441,196.6 460,192 460,126.8 441,132.7 422,138.6 403,144.4 384,150.2 365,155.9 346,161.6 327,167.2 308,172.7 289,178.1 270,183.5 251,188.9 232,194.1 213,199.3 194,204.5 175,209.6 156,214.6 137,219.5 118,224.4 99,229.2 80,234" fill="#2f8f5b" fill-opacity="0.13" stroke="none"/>
<polygon points="80,234 99,229.2 118,224.4 137,219.5 156,214.6 175,209.6 194,204.5 213,199.3 232,194.1 251,188.9 270,183.5 289,178.1 308,172.7 327,167.2 346,161.6 365,155.9 384,150.2 403,144.4 422,138.6 441,132.7 460,126.8 460,79.3 441,86.3 422,93.1 403,100 384,106.7 365,113.3 346,119.9 327,126.4 308,132.9 289,139.3 270,145.5 251,151.8 232,157.9 213,164 194,170 175,175.9 156,181.8 137,187.5 118,193.2 99,198.9 80,204.4" fill="#d08a1d" fill-opacity="0.13" stroke="none"/>
<polygon points="80,204.4 99,198.9 118,193.2 137,187.5 156,181.8 175,175.9 194,170 213,164 232,157.9 251,151.8 270,145.5 289,139.3 308,132.9 327,126.4 346,119.9 365,113.3 384,106.7 403,100 422,93.1 441,86.3 460,79.3 460,50 441,50 422,50 403,50 384,50 365,50 346,50 327,50 308,50 289,50 270,50 251,50 232,50 213,50 194,50 175,50 156,50 137,50 118,50 99,50 80,50" fill="#d0453a" fill-opacity="0.13" stroke="none"/>
<line x1="80" y1="280" x2="474" y2="280" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<line x1="80" y1="280" x2="80" y2="36" stroke="#1d2a25" stroke-width="2" marker-end="url(#gen-a)"/>
<text x="88" y="40">体重（kg）</text>
<text x="270" y="322" text-anchor="middle">身高（m）</text>
<polyline points="80,274.7 99,271 118,267.3 137,263.5 156,259.7 175,255.8 194,251.9 213,247.9 232,243.9 251,239.9 270,235.8 289,231.6 308,227.4 327,223.1 346,218.8 365,214.5 384,210.1 403,205.6 422,201.1 441,196.6 460,192" fill="none" stroke="#3a7bd5" stroke-width="2"/>
<polyline points="80,234 99,229.2 118,224.4 137,219.5 156,214.6 175,209.6 194,204.5 213,199.3 232,194.1 251,188.9 270,183.5 289,178.1 308,172.7 327,167.2 346,161.6 365,155.9 384,150.2 403,144.4 422,138.6 441,132.7 460,126.8" fill="none" stroke="#2f8f5b" stroke-width="2"/>
<polyline points="80,204.4 99,198.9 118,193.2 137,187.5 156,181.8 175,175.9 194,170 213,164 232,157.9 251,151.8 270,145.5 289,139.3 308,132.9 327,126.4 346,119.9 365,113.3 384,106.7 403,100 422,93.1 441,86.3 460,79.3" fill="none" stroke="#d08a1d" stroke-width="2"/>
<text x="464" y="197" fill="#3a7bd5" font-size="13" font-weight="bold">18.5</text>
<text x="464" y="131.8" fill="#2f8f5b" font-size="13" font-weight="bold">24</text>
<text x="464" y="84.3" fill="#d08a1d" font-size="13" font-weight="bold">28</text>
<text x="80" y="300" text-anchor="middle" font-size="13">1.5</text>
<text x="175" y="300" text-anchor="middle" font-size="13">1.6</text>
<text x="270" y="300" text-anchor="middle" font-size="13">1.7</text>
<text x="365" y="300" text-anchor="middle" font-size="13">1.8</text>
<text x="460" y="300" text-anchor="middle" font-size="13">1.9</text>
<text x="72" y="252.1" text-anchor="end" font-size="13">50</text>
<text x="72" y="186.4" text-anchor="end" font-size="13">70</text>
<text x="72" y="120.7" text-anchor="end" font-size="13">90</text>
<text x="384" y="240.6" text-anchor="middle" fill="#3a7bd5" font-size="14" font-weight="bold">偏瘦</text>
<text x="365" y="181.4" text-anchor="middle" fill="#2f8f5b" font-size="14" font-weight="bold">正常</text>
<text x="194" y="188" text-anchor="middle" fill="#d08a1d" font-size="14" font-weight="bold">超重</text>
<text x="156" y="115.7" text-anchor="middle" fill="#d0453a" font-size="14" font-weight="bold">肥胖</text>
<circle cx="317.5" cy="197.9" r="5" fill="#1d2a25" stroke="none"/>
<text x="325.5" y="202.9" font-size="13" font-weight="bold">例</text>
<text x="500" y="70" font-size="15" font-weight="bold">BMI = 体重(kg)</text>
<text x="500" y="92" font-size="15" font-weight="bold">÷ 身高(m)²</text>
<text x="500" y="130" font-size="13">例：1.75 m、65 kg</text>
<text x="500" y="150" font-size="13">65 ÷ 1.75² ≈ 21.2，正常</text>
<text x="500" y="190" font-size="13">线上的数字是 BMI</text>
<text x="500" y="210" font-size="13">（按中国成人标准：</text>
<text x="500" y="230" font-size="13">24 起超重，28 起肥胖）</text>
<text x="500" y="270" font-size="13">肌肉多的人会偏高</text>
</svg>""",
    "运动的目标心率": """<svg viewBox="0 0 620 320" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14" fill="#1d2a25">
<defs><marker id="gen-ao" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#d08a1d"/></marker></defs>
<rect x="160" y="56" width="60" height="234" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<rect x="160" y="212" width="60" height="78" fill="#9aa5a0" fill-opacity="0.4" stroke="none"/>
<rect x="160" y="87.2" width="60" height="31.2" fill="#2f8f5b" fill-opacity="0.5" stroke="none"/>
<line x1="150" y1="56" x2="230" y2="56" stroke="#d0453a" stroke-width="2.5"/>
<text x="140" y="61" text-anchor="end" fill="#d0453a" font-size="13" font-weight="bold">最大心率 180</text>
<line x1="150" y1="87.2" x2="230" y2="87.2" stroke="#2f8f5b" stroke-width="1.5"/>
<text x="140" y="92.2" text-anchor="end" fill="#2f8f5b" font-size="13">80% 强度 156</text>
<line x1="150" y1="118.4" x2="230" y2="118.4" stroke="#2f8f5b" stroke-width="1.5"/>
<text x="140" y="123.4" text-anchor="end" fill="#2f8f5b" font-size="13">60% 强度 132</text>
<line x1="150" y1="212" x2="230" y2="212" stroke="#1d2a25" stroke-width="2.5"/>
<text x="140" y="217" text-anchor="end" font-size="13" font-weight="bold">静息心率 60</text>
<text x="190" y="256" text-anchor="middle" font-size="13">静息</text>
<line x1="250" y1="212" x2="250" y2="56" stroke="#d08a1d" stroke-width="1.5" marker-end="url(#gen-ao)" marker-start="url(#gen-ao)"/>
<text x="258" y="139" fill="#d08a1d" font-size="13" font-weight="bold">储备心率 120</text>
<text x="190" y="107.8" text-anchor="middle" font-size="13" font-weight="bold">目标区</text>
<text x="190" y="310" text-anchor="middle" font-size="13">次/分钟</text>
<text x="390" y="60" font-size="13">例：40 岁，静息 60</text>
<text x="390" y="96" font-size="14" font-weight="bold">最大心率 ≈ 220 − 年龄</text>
<text x="390" y="118" font-size="13">= 180</text>
<text x="390" y="156" font-size="14" font-weight="bold">目标心率 =</text>
<text x="390" y="178" font-size="13">(最大 − 静息) × 强度</text>
<text x="390" y="198" font-size="13">+ 静息</text>
<text x="390" y="236" font-size="13">60%：120 × 0.6 + 60 = 132</text>
<text x="390" y="256" font-size="13">80%：120 × 0.8 + 60 = 156</text>
<text x="390" y="296" font-size="13">220 − 年龄只是粗略估计</text>
</svg>""",
}
