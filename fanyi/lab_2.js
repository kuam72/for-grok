/* Virtual lab, part 3 of 6: electricity, electronics, light and waves, modern physics. */
function zig(c, x1, y, x2, col) { const n = 6, w = (x2 - x1) / n; c.save(); c.strokeStyle = col; c.lineWidth = 2; c.beginPath(); c.moveTo(x1, y); for (let i = 0; i < n; i++) { c.lineTo(x1 + w * (i + 0.25), y - 7); c.lineTo(x1 + w * (i + 0.75), y + 7); } c.lineTo(x2, y); c.stroke(); c.restore(); }
function bulb(c, K, x, y, watts, label) { const glow = clampv(watts / 6, 0, 2.5); if (glow > 0.02) { c.save(); c.globalAlpha = clampv(glow * 0.5, 0.08, 0.8); dot(c, x, y, 16 + glow * 14, "#f6c343"); c.restore(); } dot(c, x, y, 14, glow > 0.02 ? "#f6c343" : K.soft); c.strokeStyle = K.ink; c.lineWidth = 1.5; c.beginPath(); c.arc(x, y, 14, 0, 7); c.stroke(); txt(c, label, x, y - 24, K.ink, "center", 12); }

LABS.push({ id: "circuit", name: "电路：串联与并联", field: "电磁学",
  about: "一个电源带两只灯泡。切换串联和并联，改变电阻，看电流和亮度怎样变；把电阻调得很小就是短路，保险丝会断。真实的电源都有内阻，电流一大，电压就被拉低。",
  laws: ["基尔霍夫电压定律", "欧姆定律", "电阻的串联与并联", "焦耳定律与电功率", "基尔霍夫电流定律"],
  params: [["U", "电源电压", 1, 24, 0.5, 6, "V"], ["R1", "灯泡 1 的电阻", 0.1, 100, 0.1, 12, "Ω"], ["R2", "灯泡 2 的电阻", 0.1, 100, 0.1, 12, "Ω"], ["mode", "接法", ["串联", "并联"], 0], ["r", "电源内阻", 0, 5, 0.05, 0.2, "Ω"]],
  scenes: [["两灯串联", { U: 6, R1: 12, R2: 12, mode: 0, r: 0.2 }], ["两灯并联", { U: 6, R1: 12, R2: 12, mode: 1, r: 0.2 }], ["短路", { U: 6, R1: 0.1, R2: 0.1, mode: 1, r: 0.2 }], ["快没电的旧电池", { U: 6, R1: 12, R2: 12, mode: 1, r: 5 }], ["一大一小串联", { U: 12, R1: 40, R2: 8, mode: 0, r: 0.2 }]],
  tasks: [["让两只灯泡都达到约 3 瓦（2.7 到 3.3 瓦）", p => { const r = LABMATH.circuit(p.U, p.R1, p.R2, p.mode, p.r); return [r.P1, r.P2].every(w => w > 2.7 && w < 3.3); }], ["烧断保险丝（电流超过 5 安）", p => LABMATH.circuit(p.U, p.R1, p.R2, p.mode, p.r).I > 5], ["串联时让灯泡 1 比灯泡 2 亮 4 倍以上", p => { const r = LABMATH.circuit(p.U, p.R1, p.R2, p.mode, p.r); return p.mode === 0 && r.P1 > 4 * r.P2; }]],
  draw(c, W, H, p, t, K) { const r = LABMATH.circuit(p.U, p.R1, p.R2, p.mode, p.r), blown = r.I > 5, x1 = Math.max(40, W * 0.12), x2 = W - Math.max(40, W * 0.12), y1 = 46, y2 = H - 40, col = blown ? K.bad : K.ink, P1 = blown ? 0 : r.P1, P2 = blown ? 0 : r.P2;
    c.strokeStyle = col; c.lineWidth = 2; c.beginPath(); c.moveTo(x1, y1); c.lineTo(x2, y1); c.lineTo(x2, y2); c.lineTo(x1, y2); c.closePath(); c.stroke();
    const my = (y1 + y2) / 2; box(c, x1 - 12, my - 28, 24, 56, 4, K.panel, K.ink); txt(c, "+", x1, my - 34, K.hot, "center", 14); txt(c, "−", x1, my + 46, K.ink, "center", 14); txt(c, p.U + " V", x1 + 18, my + 5, K.ink, "left", 12);
    const fx = (x1 + x2) / 2; box(c, fx - 22, y2 - 8, 44, 16, 8, K.panel, blown ? K.bad : K.ink); txt(c, blown ? "已熔断" : "保险丝 5A", fx, y2 + 24, blown ? K.bad : K.muted, "center", 12);
    if (p.mode === 0) { const a = x1 + (x2 - x1) * 0.35, b = x1 + (x2 - x1) * 0.7; box(c, a - 20, y1 - 20, 40, 40, 20, K.panel); box(c, b - 20, y1 - 20, 40, 40, 20, K.panel); bulb(c, K, a, y1, P1, "灯 1"); bulb(c, K, b, y1, P2, "灯 2"); }
    else { const bx = x1 + (x2 - x1) * 0.55, bx2 = x1 + (x2 - x1) * 0.8; seg(c, bx, y1, bx, y2, col, 2); seg(c, bx2, y1, bx2, y2, col, 2); box(c, bx - 20, my - 20, 40, 40, 20, K.panel); box(c, bx2 - 20, my - 20, 40, 40, 20, K.panel); bulb(c, K, bx, my, P1, "灯 1"); bulb(c, K, bx2, my, P2, "灯 2"); }
    const rows = [["总电流", num(r.I) + " A"], ["灯 1 / 灯 2 的功率", num(r.P1) + " / " + num(r.P2) + " W"], ["灯两端实际得到的电压", num(r.Ut) + " V"], ["消耗在电源内部", num(r.Pr) + " W"]];
    if (blown) return out(rows, "bad", "电流 " + num(r.I) + " 安，超过 5 安，保险丝熔断，电路断开。" + (r.Rl < 1 ? "这是短路：电阻几乎为零，电流只被电源内阻限制，导线和电池会急剧发热，家里起火常常由它引起。" : "负载太重了。") + "保险丝就是故意做成最先断的那一环。");
    if (r.Ut < 0.8 * p.U) return out(rows, "warn", "电压被拉低：电源内阻上分掉了 " + (100 - r.Ut / p.U * 100).toFixed(0) + "% 的电压。旧电池测着有电、一带负载就不行，就是内阻变大了。");
    return out(rows, "ok", p.mode ? "并联：每只灯都直接得到电源电压，互不影响；多并一只，总电流就多一份。家里的电器都是并联的。" : "串联：同一股电流依次流过两只灯，电压按电阻分配，电阻大的那只更亮；任何一只断了，全都不亮。"); } });

LABS.push({ id: "rc", name: "电容充放电", field: "电子电路",
  about: "电阻给电容充电或放电。快慢只由时间常数 τ = R×C 决定：一个 τ 充到 63.2%，五个 τ 基本充满。延时电路、滤波、触摸屏都靠它。",
  laws: ["RC 时间常数", "电容的基本关系", "电容与电感的串并联"],
  params: [["U", "电源电压", 1, 24, 0.5, 5, "V"], ["R", "电阻", 0.1, 1000, 0.1, 10, "kΩ"], ["C", "电容", 0.1, 4700, 0.1, 100, "μF"], ["dir", "过程", ["充电", "放电"], 0]],
  scenes: [["延时 1 秒", { U: 5, R: 10, C: 100, dir: 0 }], ["放电", { U: 5, R: 10, C: 100, dir: 1 }], ["按键消抖（约 10 毫秒）", { U: 3.3, R: 10, C: 1, dir: 0 }], ["大电容慢充", { U: 12, R: 100, C: 4700, dir: 0 }], ["电压超过耐压", { U: 24, R: 10, C: 100, dir: 0 }]],
  tasks: [["做出时间常数约 0.5 秒的电路（0.45 到 0.55 秒）", p => { const tau = p.R * p.C / 1000; return tau > 0.45 && tau < 0.55; }], ["让充到 99% 的时间短于 5 毫秒", p => 4.6 * p.R * p.C / 1000 < 0.005]],
  draw(c, W, H, p, t, K) { const tau = p.R * 1e3 * p.C * 1e-6, over = p.U > 16, g = plot(c, K, W, H, { x: [0, 5], y: [0, p.U], xl: "时间（以 τ 为单位）", yl: "电容上的电压 (V)" });
    g.curve(x => p.dir ? p.U * Math.exp(-x) : p.U * (1 - Math.exp(-x)), over ? K.bad : K.accent); g.vline(1, K.hot, "1 个 τ"); g.dot(1, p.dir ? p.U * 0.368 : p.U * 0.632, K.hot, 6);
    const rows = [["时间常数 τ", fmtT(tau)], ["1 个 τ 时的电压", (p.dir ? p.U * 0.368 : p.U * 0.632).toFixed(2) + " V"], [p.dir ? "放到只剩 1% 约需" : "充到 99% 约需", fmtT(4.6 * tau)], ["刚接通时的电流", num(p.U / p.R) + " mA"]];
    if (over) return out(rows, "bad", "电压超过了这只电容 16 V 的耐压：电解电容会发热、鼓包，甚至炸开。选电容时耐压要比工作电压高出至少两到五成；极性接反同样会炸。");
    return out(rows, "ok", p.dir ? "放电：电压按同一个时间常数衰减，每过一个 τ 剩下 36.8%。断电后大电容里还存着电，维修电源前必须先放电。" : "充电：开始时电流最大、充得最快，越接近充满越慢，理论上永远差一点。"); } });

LABS.push({ id: "led", name: "点亮一只 LED", field: "电子电路",
  about: "LED 不能直接接电源，必须串一个电阻限流。自己选电阻：太大了很暗，太小了烧掉。再试试接反和电压不够的情况。",
  laws: ["发光二极管的限流电阻", "常见二极管的正向压降", "欧姆定律", "二极管方程（肖克利方程）"],
  params: [["U", "电源电压", 1.5, 24, 0.1, 5, "V"], ["col", "LED 颜色", ["红", "黄", "绿", "蓝", "白"], 0], ["R", "限流电阻", 1, 2000, 1, 220, "Ω"], ["way", "接法", ["正着接", "接反了"], 0]],
  scenes: [["5 V 点红灯", { U: 5, col: 0, R: 220, way: 0 }], ["两节电池点蓝灯（电压不够）", { U: 3, col: 3, R: 100, way: 0 }], ["忘了加电阻", { U: 5, col: 0, R: 1, way: 0 }], ["12 V 点白灯", { U: 12, col: 4, R: 470, way: 0 }], ["接反了", { U: 12, col: 0, R: 220, way: 1 }]],
  tasks: [["用 12 V 电源让蓝色 LED 的电流落在 10 到 20 毫安", p => p.U >= 12 && p.col === 3 && p.way === 0 && (() => { const i = LABMATH.ledI(p.U, 3.1, p.R) * 1000; return i >= 10 && i <= 20; })()], ["烧掉一只 LED", p => p.way === 0 ? LABMATH.ledI(p.U, [2, 2.1, 3, 3.1, 3.1][p.col], p.R) > 0.03 : p.U > 5], ["找一种“灯不亮但也没坏”的情况", p => (p.way === 1 && p.U <= 5) || (p.way === 0 && p.U <= [2, 2.1, 3, 3.1, 3.1][p.col])]],
  draw(c, W, H, p, t, K) { const Uf = [2, 2.1, 3, 3.1, 3.1][p.col], tint = ["#e5484d", "#f5c518", "#2fbf71", "#3b82f6", "#f4f4f0"][p.col], rev = p.way === 1, I = rev ? 0 : LABMATH.ledI(p.U, Uf, p.R), mA = I * 1000, burnt = rev ? p.U > 5 : mA > 30, Pr = I * I * p.R, y = H / 2, x1 = W * 0.12, x2 = W * 0.88, rx = W * 0.4, lx = W * 0.68;
    seg(c, x1, y, rx - 34, y, K.ink, 2); zig(c, rx - 34, y, rx + 34, Pr > 0.25 ? K.bad : K.ink); seg(c, rx + 34, y, lx - 20, y, K.ink, 2); seg(c, lx + 20, y, x2, y, K.ink, 2); txt(c, p.R + " Ω", rx, y - 16, K.ink, "center", 12); txt(c, "+" + p.U + " V", x1, y - 12, K.hot, "left", 13); txt(c, "0 V", x2, y - 12, K.ink, "right", 13);
    if (!burnt && mA > 0.05) { c.save(); c.globalAlpha = clampv(mA / 25, 0.08, 0.85); dot(c, lx, y, 22 + clampv(mA, 0, 30) * 1.6, tint); c.restore(); }
    c.fillStyle = burnt ? K.muted : tint; c.strokeStyle = K.ink; c.lineWidth = 1.5; c.beginPath(); const d = rev ? -1 : 1; c.moveTo(lx - 14 * d, y - 15); c.lineTo(lx - 14 * d, y + 15); c.lineTo(lx + 14 * d, y); c.closePath(); c.fill(); c.stroke(); seg(c, lx + 14 * d, y - 15, lx + 14 * d, y + 15, K.ink, 2.5);
    if (burnt) { seg(c, lx - 20, y - 20, lx + 20, y + 20, K.bad, 3); seg(c, lx + 20, y - 20, lx - 20, y + 20, K.bad, 3); }
    const rows = [["电流", mA.toFixed(1) + " mA"], ["LED 的导通电压", Uf.toFixed(1) + " V"], ["要得到 15 mA 应选", p.U > Uf ? ((p.U - Uf) / 0.015).toFixed(0) + " Ω" : "电压不够"], ["电阻上的发热", (Pr * 1000).toFixed(0) + " mW"]];
    if (rev) return out(rows, burnt ? "bad" : "warn", burnt ? "接反并且电压超过约 5 V：LED 被反向击穿，已经坏了。LED 的反向耐压很低，和普通整流二极管不同。" : "接反了：二极管只允许电流朝一个方向流，所以不亮，但没有损坏。把它调个头就行（长脚接正极）。");
    if (p.U <= Uf) return out(rows, "warn", "不亮：电源电压还没达到这种颜色的导通电压（约 " + Uf + " V）。蓝、绿、白光 LED 需要 3 V 左右，两节干电池带不动。");
    if (burnt) return out(rows, "bad", "烧了：电流 " + mA.toFixed(0) + " 毫安，远超额定的 20 毫安。LED 一旦导通，电压几乎不再升高，电流全靠外面的电阻来限制，所以绝不能不加电阻。");
    if (Pr > 0.25) return out(rows, "warn", "LED 没事，但电阻在发热 " + (Pr * 1000).toFixed(0) + " 毫瓦，超过了常见的四分之一瓦电阻，它会烫手甚至烧焦。要换功率更大的电阻。");
    if (mA > 20) return out(rows, "warn", "能亮，但超过了额定的 20 毫安，寿命会明显缩短。");
    return out(rows, mA < 1 ? "warn" : "ok", mA < 1 ? "电流不到 1 毫安，只是微微发光。" : "正常发光。电阻 = (电源电压 − LED 导通电压) ÷ 想要的电流。"); } });

LABS.push({ id: "mosfet", name: "晶体管（MOSFET）", field: "电子电路",
  about: "芯片里几十亿个开关都是它。栅极电压低于阈值时它是断开的；超过阈值后导通，电流随栅压的平方增长。当开关用时让它在“截止”和“充分导通”之间切换，当放大器用时让它工作在饱和区。",
  laws: ["场效应管（MOSFET）饱和区电流", "CMOS 的动态功耗", "MOSFET 的导通损耗", "CMOS 逻辑门的晶体管数"],
  params: [["vgs", "栅极电压", 0, 5, 0.05, 2, "V", [0, 5]], ["vds", "漏极电压", 0, 5, 0.05, 3, "V", [0, 5]], ["vth", "阈值电压", 0.2, 2, 0.05, 0.7, "V", [0.2, 2]], ["k", "跨导参数", 0.5, 50, 0.5, 4, "mA/V²"]],
  scenes: [["关断", { vgs: 0.3, vds: 3 }], ["刚好开始导通", { vgs: 0.8, vds: 3 }], ["放大器（饱和区）", { vgs: 1.5, vds: 3 }], ["开关（充分导通）", { vgs: 5, vds: 0.2 }], ["过热", { vgs: 5, vds: 5, k: 10 }]],
  tasks: [["让它截止（电流为零）", p => p.vgs <= p.vth], ["工作在饱和区，电流在 4 到 6 毫安之间", p => { const i = LABMATH.mosId(p.vgs, p.vds, p.vth, p.k); return p.vds >= p.vgs - p.vth && i >= 4 && i <= 6; }], ["当开关用：电流超过 5 毫安而管子上的压降不到 0.3 V", p => p.vds < 0.3 && LABMATH.mosId(p.vgs, p.vds, p.vth, p.k) > 5]],
  draw(c, W, H, p, t, K) { const I = LABMATH.mosId(p.vgs, p.vds, p.vth, p.k), ov = p.vgs - p.vth, top = Math.max(1, LABMATH.mosId(Math.max(p.vgs, 2.5), 5, p.vth, p.k) * 1.15), g = plot(c, K, W, H, { x: [0, 5], y: [0, top], xl: "漏极电压 (V)", yl: "漏极电流 (mA)" }), P = I * p.vds;
    for (let v = Math.ceil(p.vth * 2) / 2 + 0.5; v <= 5; v += 0.5) g.curve(x => LABMATH.mosId(v, x, p.vth, p.k), K.line, 1.5); g.curve(x => p.k / 2 * x * x, K.muted, 1, 120);
    g.curve(x => LABMATH.mosId(p.vgs, x, p.vth, p.k), K.accent, 3); g.dot(p.vds, I, K.hot, 7);
    const region = ov <= 0 ? "截止" : p.vds < ov ? "线性区（像一个可变电阻）" : "饱和区（电流不随漏压变）", rows = [["电流", I.toFixed(2) + " mA"], ["工作区域", region], ["导通电阻", I > 0.001 ? num(p.vds / I * 1000) + " Ω" : "断开"], ["管子上的发热", P.toFixed(1) + " mW"]];
    if (P > 100) return out(rows, "bad", "过热：管子上同时有较高的电压和较大的电流，发热 " + P.toFixed(0) + " 毫瓦，小信号管会烧毁。当开关用时要么全关（没电流）、要么全开（没压降），发热才小。");
    if (ov <= 0) return out(rows, "ok", "截止：栅压低于阈值，沟道没有形成，相当于开关断开。数字电路里这就是“0”或“1”的一种状态。");
    return out(rows, "ok", p.vds < ov ? "线性区：管子像一个阻值由栅压控制的电阻。栅压越高，导通电阻越小，当开关用时就要工作在这里。" : "饱和区：电流只由栅压决定，约等于 k/2 × (栅压 − 阈值)²。微小的栅压变化引起明显的电流变化，这就是放大。"); } });

LABS.push({ id: "sampling", name: "采样与混叠", field: "电子电路",
  about: "把连续的信号变成数字，就是每隔一小段时间量一次。量得不够密时，高频信号会“冒充”成一个根本不存在的低频信号，这叫混叠。电影里车轮倒转就是它。",
  laws: ["混叠频率", "奈奎斯特采样定理", "离散傅里叶变换", "香农-哈特利定理的工程含义"],
  params: [["f", "信号频率", 1, 50, 0.5, 3, "Hz", [1, 50]], ["fs", "每秒采样次数", 2, 100, 0.5, 20, "次", [2, 100]]],
  scenes: [["采得足够密", { f: 3, fs: 30 }], ["刚好两倍（临界）", { f: 5, fs: 10 }], ["混叠", { f: 9, fs: 10 }], ["车轮倒转：24 转/秒，每秒拍 25 张", { f: 24, fs: 25 }], ["看起来静止", { f: 25, fs: 25 }]],
  tasks: [["让 20 Hz 以上的信号看起来像 1 Hz", p => p.f >= 20 && Math.abs(LABMATH.alias(p.f, p.fs) - 1) < 0.01 && p.fs < 2 * p.f], ["让一个信号看起来完全静止（采到的全是同一个值）", p => LABMATH.alias(p.f, p.fs) < 0.01], ["用尽量少的采样次数正确采到 12 Hz 的信号（不超过 30 次）", p => p.f === 12 && p.fs > 24 && p.fs <= 30]],
  draw(c, W, H, p, t, K) { const fa = p.f - p.fs * Math.round(p.f / p.fs), bad = p.fs < 2 * p.f, edge = Math.abs(p.fs - 2 * p.f) < 1e-9, g = plot(c, K, W, H, { x: [0, 1], y: [-1.3, 1.3], xl: "时间 (s)", yl: "信号" });
    g.curve(x => Math.sin(2 * Math.PI * p.f * x), K.line, 2, 800); if (bad || edge) g.curve(x => Math.sin(2 * Math.PI * fa * x), K.bad, 2.5, 400);
    for (let n = 0; n <= p.fs; n++) { const x = n / p.fs; if (x > 1) break; g.dot(x, Math.sin(2 * Math.PI * p.f * x), bad ? K.bad : K.accent, 4.5); }
    const rows = [["每个周期采到", (p.fs / p.f).toFixed(2) + " 个点"], ["至少需要", "每秒多于 " + num(2 * p.f) + " 次"], ["采样后看起来的频率", Math.abs(fa) < 0.005 ? "0（静止）" : num(Math.abs(fa)) + " Hz" + (fa < 0 ? "（方向相反）" : "")]];
    if (edge) return out(rows, "warn", "临界：每个周期正好采两个点。这里恰好全采在过零点上，结果一片空白。所以定理要求“高于”两倍，实际工程上还要再留余量。");
    if (bad) return out(rows, "bad", "混叠：采样点连起来成了红色的那条 " + num(Math.abs(fa)) + " Hz 的假信号，而且采完之后再也分不出真假。所以在采样之前必须先用滤波器把高于采样率一半的成分滤掉。");
    return out(rows, "ok", "采样率高于信号频率的两倍，原信号可以被完整还原。音乐光盘用每秒 44100 次，就是为了覆盖人耳能听到的 20000 Hz。"); } });

LABS.push({ id: "lorentz", name: "磁场中的带电粒子", field: "电磁学", animated: true,
  about: "带电粒子垂直飞进磁场，会被一个始终垂直于速度的力拉着转圈。粒子越快、越重，圈越大；磁场越强，圈越小。显像管、质谱仪、回旋加速器、核磁共振都用到它。",
  laws: ["洛伦兹力", "向心加速度", "拉莫尔进动与磁共振"],
  params: [["kind", "粒子", ["电子", "质子", "α 粒子"], 0], ["v", "速度", 0.1, 100, 0.1, 10, "×10⁶ m/s"], ["B", "磁场", 0.01, 2000, 0.01, 1, "mT"], ["dir", "磁场方向", ["垂直纸面向里", "垂直纸面向外"], 0]],
  scenes: [["显像管里的电子", { kind: 0, v: 30, B: 1 }], ["地磁场里的电子", { kind: 0, v: 1, B: 0.05 }], ["回旋加速器里的质子", { kind: 1, v: 20, B: 1500 }], ["同样条件换成质子", { kind: 1, v: 10, B: 1 }], ["接近光速", { kind: 0, v: 100, B: 1 }]],
  tasks: [["让电子在半径 1 厘米以内转圈", p => p.kind === 0 && LABMATH.gyro(9.109e-31, 1.602e-19, p.v * 1e6, p.B / 1000).r < 0.01], ["让质子的轨道半径超过 100 米", p => p.kind === 1 && LABMATH.gyro(1.673e-27, 1.602e-19, p.v * 1e6, p.B / 1000).r > 100], ["验证：改变速度，转一圈的时间不变（把速度调到 50 以上）", p => p.v >= 50]],
  draw(c, W, H, p, t, K) { const m = [9.109e-31, 1.673e-27, 6.645e-27][p.kind], q = [1.602e-19, 1.602e-19, 3.204e-19][p.kind], r = LABMATH.gyro(m, q, p.v * 1e6, p.B / 1000), neg = p.kind === 0, cw = (neg ? 1 : -1) * (p.dir ? -1 : 1), R = Math.min(W, H) * 0.34, cx = W / 2, cy = H / 2;
    for (let x = 30; x < W; x += 46) for (let y = 26; y < H; y += 46) { if (p.dir) { dot(c, x, y, 2.5, K.line); } else { seg(c, x - 4, y - 4, x + 4, y + 4, K.line, 1.5); seg(c, x + 4, y - 4, x - 4, y + 4, K.line, 1.5); } }
    c.strokeStyle = K.accent; c.lineWidth = 2; c.beginPath(); c.arc(cx, cy, R, 0, 7); c.stroke(); const a = t * 2.2 * cw; dot(c, cx + R * Math.cos(a), cy + R * Math.sin(a), 7, K.hot);
    arrow(c, K.blue, cx + R * Math.cos(a), cy + R * Math.sin(a), cx + R * Math.cos(a) - 34 * Math.cos(a), cy + R * Math.sin(a) - 34 * Math.sin(a), 2.5); seg(c, cx, cy, cx + R, cy, K.muted, 1, [4, 4]);
    const len = v => v >= 1000 ? num(v / 1000) + " km" : v >= 1 ? num(v) + " m" : v >= 0.01 ? num(v * 100) + " cm" : v >= 1e-3 ? num(v * 1000) + " mm" : num(v * 1e6) + " μm"; txt(c, "半径 " + len(r.r), cx + R / 2, cy - 8, K.ink, "center", 13);
    const rows = [["轨道半径", len(r.r)], ["转一圈", r.T >= 1e-3 ? num(r.T * 1000) + " ms" : r.T >= 1e-6 ? num(r.T * 1e6) + " μs" : num(r.T * 1e9) + " ns"], ["每秒转", num(1 / r.T / 1e6) + " 百万圈"], ["受到的力", num(q * p.v * 1e6 * p.B / 1000) + " N"]];
    if (p.v > 90) return out(rows, "warn", "速度已超过光速的 30%，这里的公式开始不准：粒子的惯性会随速度增大，真实的半径和周期都比这里算的大。回旋加速器正是因此有能量上限。");
    return out(rows, "ok", "磁场力始终垂直于速度，只改变方向、不改变快慢，所以粒子做匀速圆周运动。注意：转一圈的时间与速度无关，只由粒子的质量、电荷和磁场决定。蓝色箭头是受力方向。"); } });

LABS.push({ id: "lens", name: "透镜成像", field: "光与波",
  about: "左右拖动物体，看像的位置、大小和正倒怎样变。照相机、投影仪、放大镜、近视眼镜用的是同一个公式，只是物体放的位置或透镜的种类不同。",
  laws: ["薄透镜成像公式", "透镜的放大率与焦度", "折射定律（斯涅尔定律）"],
  params: [["kind", "透镜", ["凸透镜", "凹透镜"], 0], ["f", "焦距", 5, 30, 0.5, 10, "cm", [5, 30]], ["u", "物距", 1, 80, 0.5, 30, "cm", [1, 80]]],
  scenes: [["照相机（物体很远）", { kind: 0, f: 10, u: 70 }], ["投影仪（焦距与两倍焦距之间）", { kind: 0, f: 10, u: 13 }], ["放大镜（焦点以内）", { kind: 0, f: 10, u: 6 }], ["物体正好在焦点上", { kind: 0, f: 10, u: 10 }], ["近视眼镜（凹透镜）", { kind: 1, f: 10, u: 30 }]],
  tasks: [["得到一个和物体一样大的倒立实像", p => p.kind === 0 && Math.abs(p.u - 2 * p.f) < 0.3], ["把物体放大 3 倍以上并且是正立的", p => p.kind === 0 && p.u < p.f && LABMATH.lens(p.f, p.u).m > 3], ["用凹透镜试试能不能得到实像（把物距从最近拖到最远都看一遍）", p => p.kind === 1 && p.u >= 60]],
  drag(x, y, W, H, p) { p.u = Math.round(clampv((W / 2 - x) / ((W / 2 - 20) / 80), 1, 80) * 2) / 2; },
  draw(c, W, H, p, t, K) { const f = p.kind ? -p.f : p.f, at = Math.abs(p.u - f) < 1e-9, r = at ? { v: Infinity, m: Infinity } : LABMATH.lens(f, p.u), cy = H / 2, cx = W / 2, s = (W / 2 - 20) / 80, h = Math.min(46, H / 5.5);
    seg(c, 8, cy, W - 8, cy, K.line, 1); c.strokeStyle = K.accent; c.lineWidth = 3; c.beginPath(); c.moveTo(cx, cy - H * 0.4); c.lineTo(cx, cy + H * 0.4); c.stroke(); const e = p.kind ? -1 : 1; for (const d of [-1, 1]) { c.beginPath(); c.moveTo(cx - 7, cy + d * (H * 0.4 - e * 9)); c.lineTo(cx, cy + d * H * 0.4); c.lineTo(cx + 7, cy + d * (H * 0.4 - e * 9)); c.stroke(); }
    for (const x of [-p.f, p.f, -2 * p.f, 2 * p.f]) if (Math.abs(x) <= 80) { dot(c, cx + x * s, cy, 3, K.muted); txt(c, Math.abs(x) === p.f ? "F" : "2F", cx + x * s, cy + 17, K.muted, "center", 12); }
    const ox = cx - p.u * s; arrow(c, K.ink, ox, cy, ox, cy - h, 3); txt(c, "物", ox, cy - h - 6, K.ink, "center", 12);
    if (at) { c.strokeStyle = K.blue; c.lineWidth = 1.2; c.beginPath(); c.moveTo(ox, cy - h); c.lineTo(cx, cy - h); c.lineTo(W - 8, cy - h + (W - 8 - cx) * (h / (p.f * s))); c.moveTo(ox, cy - h); c.lineTo(cx, cy); c.lineTo(W - 8, cy + (W - 8 - cx) * (h / (p.u * s))); c.stroke();
      return out([["像距", "无穷远"], ["放大率", "—"], ["像的性质", "不成像"]], "warn", "物体正好在焦点上：从透镜出来的光线互相平行，永远不相交，成不了像。反过来用就是探照灯和手电筒：把灯丝放在焦点上，得到平行光。"); }
    const iy = cy - h * r.m, ix = cx + r.v * s, real = r.v > 0, inView = ix > -W && ix < 2 * W; if (inView) { arrow(c, real ? K.hot : K.muted, ix, cy, ix, clampv(iy, -H, 2 * H), 3); txt(c, real ? "实像" : "虚像", ix, cy + (r.m < 0 ? -8 : 30), real ? K.hot : K.muted, "center", 12);
      c.save(); c.strokeStyle = K.blue; c.lineWidth = 1.2; if (!real) c.setLineDash([5, 4]); c.beginPath(); c.moveTo(ox, cy - h); c.lineTo(cx, cy - h); c.lineTo(ix, iy); c.moveTo(ox, cy - h); c.lineTo(cx, cy); c.lineTo(ix, iy); c.stroke(); c.restore(); }
    const rows = [["像距", Math.abs(r.v).toFixed(1) + " cm（透镜" + (real ? "另一侧" : "同一侧") + "）"], ["放大率", Math.abs(r.m).toFixed(2) + " 倍"], ["像的性质", (real ? "倒立的实像" : "正立的虚像") + "，" + (Math.abs(r.m) > 1.02 ? "放大" : Math.abs(r.m) < 0.98 ? "缩小" : "等大")]];
    if (p.kind) return out(rows, "ok", "凹透镜把光线发散开，无论物体放在哪里，都只能得到正立、缩小的虚像，不能投到屏幕上。近视眼镜用它把远处物体的像“拉近”到眼睛能看清的位置。");
    return out(rows, "ok", p.u < p.f ? "物体在焦点以内：得不到实像，透过透镜看到的是正立放大的虚像。这就是放大镜。" : p.u < 2 * p.f ? "物体在焦距和两倍焦距之间：得到倒立放大的实像。投影仪、幻灯机就是这样，所以片子要倒着放。" : "物体在两倍焦距以外：得到倒立缩小的实像。照相机和人眼都是这样，像落在感光元件或视网膜上。"); } });

LABS.push({ id: "fringe", name: "双缝干涉", field: "光与波",
  about: "光通过两条靠得很近的狭缝后，在屏上出现的不是两条亮线，而是一排明暗相间的条纹。这证明光是波。改变颜色、缝距和屏距，看条纹怎样变。",
  laws: ["双缝干涉条纹间距", "波速公式", "光子的动量"],
  params: [["nm", "波长", 380, 750, 5, 550, "nm"], ["d", "两缝间距", 0.02, 1, 0.01, 0.2, "mm"], ["L", "到屏的距离", 0.2, 5, 0.1, 1, "m"]],
  scenes: [["绿光", { nm: 550, d: 0.2, L: 1 }], ["红光（条纹变宽）", { nm: 700, d: 0.2, L: 1 }], ["蓝紫光（条纹变窄）", { nm: 420, d: 0.2, L: 1 }], ["缝靠得更近", { nm: 550, d: 0.05, L: 1 }], ["缝太宽，条纹挤在一起", { nm: 550, d: 1, L: 0.3 }]],
  tasks: [["让相邻亮纹的间距超过 10 毫米", p => LABMATH.fringe(p.nm, p.d, p.L) > 10], ["不改变缝距和屏距，只换颜色，让条纹间距变成 550 nm 时的 1.2 倍以上", p => p.nm >= 660 && p.d === 0.2 && p.L === 1]],
  draw(c, W, H, p, t, K) { const sp = LABMATH.fringe(p.nm, p.d, p.L), [r, g, b] = LABMATH.wavelengthColor(p.nm), half = 15, y0 = 14, y1 = H * 0.52;
    for (let x = 0; x < W; x += 1) { const mm = (x / W - 0.5) * 2 * half, I = Math.cos(Math.PI * mm / sp) ** 2; c.fillStyle = "rgb(" + Math.round(r * I) + "," + Math.round(g * I) + "," + Math.round(b * I) + ")"; c.fillRect(x, y0, 1.2, y1 - y0); }
    const base = H - 30, top = y1 + 16; c.strokeStyle = K.accent; c.lineWidth = 2; c.beginPath(); for (let x = 0; x <= W; x += 2) { const mm = (x / W - 0.5) * 2 * half, I = Math.cos(Math.PI * mm / sp) ** 2, y = base - I * (base - top); x ? c.lineTo(x, y) : c.moveTo(x, y); } c.stroke(); txt(c, "屏上的亮度（画面宽 30 mm）", 10, H - 10, K.muted, "left", 12);
    const rows = [["相邻亮纹的间距", sp.toFixed(2) + " mm"], ["30 mm 宽度内的亮纹", (Math.floor(30 / sp) + 1) + " 条"]];
    if (sp < 0.3) return out(rows, "warn", "条纹太密：间距不到 0.3 毫米，肉眼已经分辨不出明暗，看上去是均匀的一片亮。想看清条纹，要把两条缝做得更近，或把屏放得更远。");
    return out(rows, "ok", "条纹间距 = 波长 × 屏距 ÷ 缝距。亮纹是两束光“峰对峰”相加的地方，暗纹是“峰对谷”相互抵消的地方。波长越长（越红），条纹越宽。"); } });

LABS.push({ id: "snell", name: "折射与全反射", field: "光与波",
  about: "光从一种透明物质斜射进另一种时会拐弯。拖动光线改变入射角。当光从“密”的一边射向“疏”的一边、角度又足够大时，光一点也出不去，这就是全反射，光纤靠它传信号。",
  laws: ["折射定律（斯涅尔定律）", "全反射的临界角", "折射率"],
  params: [["n1", "上方物质的折射率", 1, 2.5, 0.01, 1, ""], ["n2", "下方物质的折射率", 1, 2.5, 0.01, 1.33, ""], ["deg", "入射角", 0, 89, 0.5, 45, "度"]],
  scenes: [["空气射入水", { n1: 1, n2: 1.33, deg: 45 }], ["水射向空气", { n1: 1.33, n2: 1, deg: 30 }], ["全反射", { n1: 1.33, n2: 1, deg: 60 }], ["光纤内部", { n1: 1.48, n2: 1.46, deg: 85 }], ["钻石", { n1: 2.42, n2: 1, deg: 30 }]],
  tasks: [["制造一次全反射", p => LABMATH.snell(p.n1, p.n2, p.deg) === null], ["让光线进入第二种物质后正好不拐弯（两种情况都算）", p => p.deg === 0 || p.n1 === p.n2], ["找到水射向空气时的临界角（误差 1 度以内）", p => Math.abs(p.n1 - 1.33) < 0.005 && p.n2 === 1 && Math.abs(p.deg - 48.75) <= 1]],
  drag(x, y, W, H, p) { if (y < H / 2 - 4) p.deg = Math.round(clampv(LABMATH.deg(Math.atan2(Math.abs(W / 2 - x), H / 2 - y)), 0, 89) * 2) / 2; },
  draw(c, W, H, p, t, K) { const th2 = LABMATH.snell(p.n1, p.n2, p.deg), crit = LABMATH.critical(p.n1, p.n2), cx = W / 2, cy = H / 2, R = Math.min(W, H) * 0.44, a1 = LABMATH.rad(p.deg);
    c.fillStyle = "rgba(59,111,212," + clampv((p.n1 - 1) * 0.22, 0, 0.4) + ")"; c.fillRect(0, 0, W, cy); c.fillStyle = "rgba(59,111,212," + clampv((p.n2 - 1) * 0.22, 0, 0.4) + ")"; c.fillRect(0, cy, W, H - cy); seg(c, 0, cy, W, cy, K.ink, 1.5); seg(c, cx, 10, cx, H - 10, K.muted, 1, [4, 4]);
    txt(c, "折射率 " + p.n1, 12, 22, K.ink, "left", 12); txt(c, "折射率 " + p.n2, 12, H - 12, K.ink, "left", 12);
    const ix = cx - R * Math.sin(a1), iy = cy - R * Math.cos(a1); arrow(c, K.hot, ix, iy, cx, cy, 3); dot(c, ix, iy, 6, K.hot);
    c.save(); c.globalAlpha = th2 === null ? 1 : 0.3; arrow(c, K.hot, cx, cy, cx + R * Math.sin(a1), cy - R * Math.cos(a1), th2 === null ? 3 : 2); c.restore();
    if (th2 !== null) { const a2 = LABMATH.rad(th2); arrow(c, K.accent, cx, cy, cx + R * Math.sin(a2), cy + R * Math.cos(a2), 3); }
    const rows = [["折射角", th2 === null ? "没有折射光" : th2.toFixed(1) + " 度"], ["临界角", crit === null ? "不存在（由疏到密不会全反射）" : crit.toFixed(1) + " 度"], ["光在下方物质里的速度", (299792 / p.n2).toFixed(0) + " km/s"]];
    if (th2 === null) return out(rows, "warn", "全反射：入射角超过了临界角 " + crit.toFixed(1) + " 度，没有任何光透过去，界面成了一面完美的镜子。光纤把光“关”在里面跑几十公里，潜水时抬头看到水面像镜子，都是这个现象。");
    return out(rows, "ok", p.n2 > p.n1 ? "由疏到密：光线向法线（虚线）靠拢，折射角小于入射角。筷子插进水里看起来折断、水池看起来比实际浅，都是它。" : p.n2 < p.n1 ? "由密到疏：光线偏离法线。继续加大入射角，折射光会贴着界面，再大就发生全反射。" : "两边折射率相同，光线不拐弯。"); } });

LABS.push({ id: "beats", name: "声音的叠加与拍", field: "光与波",
  about: "两个频率很接近的声音同时响，会听到一强一弱的“嗡——嗡——”，每秒强弱变化的次数正好是两个频率之差。调琴的人就是靠消除这个声音把弦调准的。可以按“听一听”真的听到它。",
  laws: ["拍频", "波的叠加原理", "弦上的波速与驻波"],
  params: [["f1", "第一个音", 100, 1000, 1, 440, "Hz"], ["f2", "第二个音", 100, 1000, 1, 444, "Hz"]],
  scenes: [["调琴：差 4 Hz", { f1: 440, f2: 444 }], ["快调准了：差 1 Hz", { f1: 440, f2: 441 }], ["完全调准", { f1: 440, f2: 440 }], ["差得太多：听到两个音", { f1: 440, f2: 554 }], ["八度：频率正好两倍", { f1: 220, f2: 440 }]],
  tasks: [["让拍的快慢正好是每秒 2 次", p => Math.abs(Math.abs(p.f1 - p.f2) - 2) < 0.01], ["把两个音调到完全一致，让拍消失", p => p.f1 === p.f2], ["做出一个纯五度（频率比 3:2，误差 1 Hz 内）", p => Math.abs(Math.max(p.f1, p.f2) - 1.5 * Math.min(p.f1, p.f2)) <= 1]],
  actions: [["听一听（2 秒）", p => { try { const A = window.AudioContext || window.webkitAudioContext, ac = new A(), g = ac.createGain(); g.gain.value = 0.12; g.connect(ac.destination); for (const f of [p.f1, p.f2]) { const o = ac.createOscillator(); o.frequency.value = f; o.connect(g); o.start(); o.stop(ac.currentTime + 2); } setTimeout(() => ac.close(), 2300); } catch (e) { p._say = "这个设备上没能播放声音。"; } }]],
  draw(c, W, H, p, t, K) { const fb = Math.abs(p.f1 - p.f2), span = fb > 0 && fb <= 40 ? Math.min(2, 3 / fb) : 0.03, g = plot(c, K, W, H, { x: [0, span], y: [-2.2, 2.2], xl: "时间 (s)", yl: "叠加后的声波" });
    g.curve(x => Math.sin(2 * Math.PI * p.f1 * x) + Math.sin(2 * Math.PI * p.f2 * x), K.accent, 1.5, Math.min(4000, Math.max(600, Math.round(span * Math.max(p.f1, p.f2) * 16))));
    if (fb > 0 && fb <= 40) { g.curve(x => 2 * Math.abs(Math.cos(Math.PI * fb * x)), K.hot, 2); g.curve(x => -2 * Math.abs(Math.cos(Math.PI * fb * x)), K.hot, 2); }
    const rows = [["每秒强弱变化", num(fb) + " 次"], ["听到的音高", num((p.f1 + p.f2) / 2) + " Hz"], ["两个频率之比", (Math.max(p.f1, p.f2) / Math.min(p.f1, p.f2)).toFixed(3)]];
    if (p._say) { const s = p._say; p._say = ""; return out(rows, "warn", s); }
    if (fb === 0) return out(rows, "ok", "两个音完全一样：没有拍，只是声音更响。调琴调到拍消失，就是调准了。");
    if (fb > 20) return out(rows, "warn", "相差超过约 20 Hz：强弱变化太快，耳朵不再觉得是“一个音在抖”，而是听到两个不同的音。频率成简单整数比（如 2:1、3:2）时听起来和谐。");
    return out(rows, "ok", "橙色的包络线就是你听到的强弱起伏。两个波一会儿同步、互相加强，一会儿错开、互相抵消。"); } });

LABS.push({ id: "decay", name: "放射性衰变", field: "近代物理",
  about: "400 个不稳定的原子。每一个什么时候衰变完全是随机的、无法预测，但每过一个半衰期，总数大约剩下一半。这就是碳-14 能测年代的原因。",
  laws: ["放射性衰变规律", "药物的半衰期", "质能方程"],
  params: [["iso", "同位素", ["碳-14（半衰期 5730 年）", "碘-131（8.02 天）", "铯-137（30.2 年）", "钴-60（5.27 年）", "铀-238（44.7 亿年）"], 0], ["h", "经过了几个半衰期", 0, 10, 0.02, 1, "个"]],
  scenes: [["一个半衰期", { h: 1 }], ["碳-14 测年：只剩 25%", { iso: 0, h: 2 }], ["核事故后的碘-131：过了 80 天", { iso: 1, h: 9.98 }], ["铯-137：过了 30 年", { iso: 2, h: 0.99 }]],
  tasks: [["一块古木的碳-14 只剩原来的 25%，把时间调到它的年龄", p => p.iso === 0 && Math.abs(p.h - 2) <= 0.02], ["让剩余量降到 1% 以下", p => Math.pow(2, -p.h) < 0.01], ["换几批原子，体会“每一批的实际数目都不完全一样”（至少换 3 次）", p => (p.seed || 1) >= 4]],
  actions: [["换一批原子", p => { p.seed = (p.seed || 1) + 1; }]],
  draw(c, W, H, p, t, K) { const T = [5730, 8.02, 30.2, 5.27, 4.47e9][p.iso], unit = p.iso === 1 ? "天" : "年", rnd = LABMATH.rng(1000 + (p.seed || 1)), cols = W > 520 ? 25 : 20, rowsN = 400 / cols, wide = W > 520, gw = wide ? W * 0.5 : W, cell = Math.min((gw - 30) / cols, (H - 30) / rowsN); let left = 0;
    for (let i = 0; i < 400; i++) { const life = -Math.log2(1 - rnd()), alive = life > p.h; if (alive) left++; dot(c, 20 + (i % cols + 0.5) * cell, 16 + (Math.floor(i / cols) + 0.5) * cell, Math.max(2, cell * 0.36), alive ? K.accent : K.line); }
    if (wide) { c.save(); c.translate(gw, 0); const g = plot(c, K, W - gw, H, { x: [0, 10], y: [0, 100], xl: "半衰期数", yl: "剩余 (%)" }); g.curve(x => 100 * Math.pow(2, -x), K.muted, 2); g.dot(p.h, left / 4, K.hot, 6); c.restore(); }
    const th = 400 * Math.pow(2, -p.h), rows = [["理论上剩余", (th / 4).toFixed(2) + " %"], ["这一批实际剩", left + " 个（理论 " + th.toFixed(1) + " 个）"], ["经过的时间", num(p.h * T) + " " + unit]];
    if (th < 8) return out(rows, "warn", "原子已经很少：统计规律只对大量原子才准，剩下几个时，实际数目和理论值可以差出好几成。测年代的方法有上限也是这个原因：碳-14 过了约 5 万年（9 个半衰期）就剩得太少，测不准了。");
    return out(rows, "ok", "深色的是还没衰变的原子。哪一个先变无法预测，但整体比例非常确定：每过一个半衰期减半。半衰期不受温度、压强、化学状态影响。"); } });

LABS.push({ id: "photo", name: "光电效应", field: "近代物理", animated: true,
  about: "光照在金属上能打出电子。关键的意外是：能不能打出电子只看光的颜色（频率），不看光有多强。红光再亮也打不出，紫外光再弱也能。这说明光的能量是一份一份的（光子）。",
  laws: ["光电效应方程", "普朗克关系", "光子的动量"],
  params: [["nm", "光的波长", 150, 800, 5, 400, "nm"], ["metal", "金属", ["铯（逸出功 2.14 eV）", "钠（2.36 eV）", "锌（4.33 eV）", "铜（4.65 eV）", "铂（5.65 eV）"], 1], ["I", "光的强度", 1, 10, 1, 4, ""]],
  scenes: [["紫光照钠", { nm: 400, metal: 1, I: 4 }], ["很强的红光照钠", { nm: 700, metal: 1, I: 10 }], ["很弱的紫外光照锌", { nm: 250, metal: 2, I: 1 }], ["可见光照铜", { nm: 450, metal: 3, I: 10 }]],
  tasks: [["把光调到最强，却一个电子也打不出", p => p.I === 10 && LABMATH.photon(p.nm) <= [2.14, 2.36, 4.33, 4.65, 5.65][p.metal]], ["只用可见光（400 到 700 nm）打出电子", p => p.nm >= 400 && p.nm <= 700 && LABMATH.photon(p.nm) > [2.14, 2.36, 4.33, 4.65, 5.65][p.metal]], ["让电子的最大动能超过 3 eV", p => LABMATH.photon(p.nm) - [2.14, 2.36, 4.33, 4.65, 5.65][p.metal] > 3]],
  draw(c, W, H, p, t, K) { const Wk = [2.14, 2.36, 4.33, 4.65, 5.65][p.metal], E = LABMATH.photon(p.nm), ke = E - Wk, [r, g, b] = LABMATH.wavelengthColor(p.nm), px = W * 0.3, py = H * 0.5, col = "rgb(" + r + "," + g + "," + b + ")";
    box(c, px - 14, py - H * 0.3, 14, H * 0.6, 3, K.muted); txt(c, "金属", px - 7, py + H * 0.3 + 18, K.muted, "center", 12);
    c.save(); c.globalAlpha = 0.15 + p.I * 0.06; for (let i = 0; i < 5; i++) { const y = py - H * 0.2 + i * H * 0.1; c.strokeStyle = col; c.lineWidth = 3; c.beginPath(); for (let x = W - 10; x > px; x -= 3) { const yy = y - (x - px) * 0.25 + Math.sin((x + t * 160) / (p.nm / 55)) * 5; x === W - 10 ? c.moveTo(x, yy) : c.lineTo(x, yy); } c.stroke(); } c.restore();
    if (ke > 0) { const rnd = LABMATH.rng(5), sp = 40 + Math.sqrt(ke) * 90; for (let i = 0; i < p.I * 3; i++) { const ph = rnd(), ang = (rnd() - 0.5) * 1.6, y0 = py + (rnd() - 0.5) * H * 0.4, d = ((t * sp / 200 + ph) % 1) * (W * 0.6); dot(c, px + 4 + d * Math.cos(ang), y0 + d * Math.sin(ang) + 10, 3.5, K.blue); } }
    const rows = [["每个光子的能量", E.toFixed(2) + " eV"], ["这种金属的逸出功", Wk.toFixed(2) + " eV"], ["电子的最大动能", ke > 0 ? ke.toFixed(2) + " eV" : "打不出电子"], ["能打出电子的最长波长", (1239.84 / Wk).toFixed(0) + " nm"]];
    if (ke <= 0) return out(rows, "warn", "一个电子也打不出来，不管光有多强。每个光子只带 " + E.toFixed(2) + " eV，不够把电子从金属里拉出来（需要 " + Wk.toFixed(2) + " eV）；光更强只是光子更多，但每个都不够，电子也不能“攒”几个光子的能量。经典的波动理论解释不了这一点。");
    return out(rows, "ok", "能打出电子。调光的强度，电子变多但每个的速度不变；调波长，电子的速度才变。光强决定光子的数目，颜色决定每个光子的能量。太阳能电池、相机的感光元件都基于这个现象。"); } });

LABS.push({ id: "relativity", name: "接近光速", field: "近代物理",
  about: "一艘飞船以接近光速飞行。在地球上的人看来，飞船上的钟变慢、飞船变短、加速越来越难。日常速度下这些效应小到察觉不到，但卫星导航必须修正它。",
  laws: ["时间膨胀", "洛伦兹变换", "相对论的能量与动量", "质能方程"],
  params: [["beta", "速度（光速的倍数）", 0, 0.999, 0.001, 0.8, "c", [0, 0.999999999]], ["years", "地球上过去的时间", 1, 100, 1, 10, "年"]],
  scenes: [["光速的一半", { beta: 0.5 }], ["0.8 倍光速", { beta: 0.8 }], ["0.99 倍光速", { beta: 0.99 }], ["0.999 倍光速", { beta: 0.999 }], ["客机的速度（几乎没有效应）", { beta: 0.001 }]],
  tasks: [["让飞船上的时间只过去地球上的一半", p => Math.abs(1 / LABMATH.gamma(p.beta) - 0.5) < 0.01], ["让地球上过 50 年以上、飞船上不到 5 年", p => p.years >= 50 && p.years / LABMATH.gamma(p.beta) < 5]],
  draw(c, W, H, p, t, K) { const G = LABMATH.gamma(p.beta), g = plot(c, K, W, H, { x: [0, 1], y: [1, 12], xl: "速度 ÷ 光速", yl: "时间变慢的倍数 γ" });
    g.curve(x => x < 0.9999 ? LABMATH.gamma(x) : NaN, K.accent, 2.5, 500); g.vline(p.beta, K.hot); g.dot(p.beta, Math.min(G, 12), K.hot, 6);
    const kin = (G - 1) * 8.988e16, cls = 0.5 * (p.beta * 2.998e8) ** 2, rows = [["γ", G.toFixed(G < 1.001 ? 7 : 3)], ["飞船上过去的时间", num(p.years / G) + " 年"], ["100 米长的飞船看起来", (100 / G).toFixed(2) + " m"], ["每公斤的动能 ÷ 牛顿公式算的", cls > 0 ? (kin / cls).toFixed(3) : "1"]];
    if (p.beta < 0.1) return out(rows, "ok", "低速：γ 和 1 的差别极小，牛顿力学足够准确。但导航卫星每秒飞 3.9 公里，钟每天因此慢 7 微秒（再加上引力效应每天快 45 微秒），不修正的话每天定位会偏出十公里。");
    return out(rows, G > 5 ? "warn" : "ok", G > 5 ? "非常接近光速：继续加速，速度几乎不再增加，能量却急剧上升，趋向无穷。所以有质量的物体永远到不了光速。" : "飞船上的人自己感觉一切正常；是在地球上的人看来飞船的钟变慢了。这不是错觉，高速飞行的不稳定粒子确实“活”得更久。"); } });
