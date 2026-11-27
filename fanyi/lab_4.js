/* Virtual lab, part 5 of 6: control, machines, products, the body, money, and two open sandboxes. */
LABS.push({ id: "pid", name: "PID 控制", field: "控制与工程",
  about: "让一个有摩擦、还受着恒定阻力的物体移动到目标位置并停住。空调恒温、无人机悬停、机器人关节、汽车定速巡航，用的都是它。三个旋钮各管一件事：比例管“使多大劲”，积分管“消除残余误差”，微分管“提前刹车”。",
  laws: ["积分饱和", "PID 控制", "二阶系统的阻尼比", "稳定性条件", "奈奎斯特稳定判据"],
  params: [["kp", "比例 Kp", 0, 60, 0.5, 4, ""], ["ki", "积分 Ki", 0, 60, 0.1, 0, ""], ["kd", "微分 Kd", 0, 15, 0.1, 0, ""], ["d", "恒定的阻力（比如重力）", 0, 5, 0.1, 0.5, ""], ["um", "执行器最大出力", 1, 100, 1, 100, ""]],
  scenes: [["只用比例：到不了目标", { kp: 4, ki: 0, kd: 0, d: 0.5, um: 100 }], ["比例加大：振荡", { kp: 40, ki: 0, kd: 0, d: 0.5, um: 100 }], ["加微分：压住振荡", { kp: 40, ki: 0, kd: 8, d: 0.5, um: 100 }], ["再加积分：消除残差", { kp: 40, ki: 20, kd: 8, d: 0.5, um: 100 }], ["积分太大：失控", { kp: 4, ki: 30, kd: 0, d: 0.5, um: 100 }], ["电机力气不够", { kp: 40, ki: 20, kd: 8, d: 0.5, um: 2 }]],
  tasks: [["调出又快又稳的一组参数：超调小于 5%，2 秒内稳定，最后误差小于 1%", p => { const r = LABMATH.pid(p.kp, p.ki, p.kd, 10, 0.002, p.um, p.d); return p.d >= 0.5 && r.overshoot < 5 && r.settle < 2 && r.error < 0.01; }], ["不用积分项，看残余误差永远消不掉（阻力不小于 0.5，误差大于 2%）", p => p.ki === 0 && p.d >= 0.5 && LABMATH.pid(p.kp, 0, p.kd, 10, 0.002, p.um, p.d).error > 0.02], ["把系统调到失控", p => LABMATH.pid(p.kp, p.ki, p.kd, 10, 0.002, p.um, p.d).unstable]],
  draw(c, W, H, p, t, K) { const r = memo(p, [p.kp, p.ki, p.kd, p.d, p.um].join(), () => LABMATH.pid(p.kp, p.ki, p.kd, 10, 0.002, p.um, p.d)), g = plot(c, K, W, H, { x: [0, 10], y: [-0.2, 2], xl: "时间 (s)", yl: "位置" });
    g.hline(1, K.muted, "目标"); g.path(r.ys.map((y, i) => [i * 0.02, clampv(y, -0.5, 2.5)]), r.unstable ? K.bad : K.accent);
    const rows = [["超调", isFinite(r.overshoot) ? r.overshoot.toFixed(1) + " %" : "发散"], ["稳定到 2% 以内用时", r.settle >= 10 ? "10 秒内没有稳定" : r.settle.toFixed(2) + " s"], ["最后的误差", isFinite(r.error) ? (r.error * 100).toFixed(2) + " %" : "发散"]];
    if (r.unstable) return out(rows, "bad", "失控：振荡越来越大，不会停下。这里是积分项太强造成的：它不断累加误差，反应总是慢半拍，结果越纠正越过头。真实系统里这意味着电机来回猛冲、无人机翻倒。稳定的条件大致是 Ki 小于 (1 + Kd) × Kp。");
    if (r.sat && r.error > 0.02) return out(rows, "bad", "执行器已经用尽全力还是不够：控制器再聪明，也变不出电机没有的力气。更糟的是积分项这时还在不停累加（积分饱和），等负载减轻时会猛冲过头。工程上要选够大的电机，并给积分项加上限。");
    if (r.error > 0.02 && r.settle >= 10 && p.ki === 0) return out(rows, "warn", "停在了离目标还差 " + (r.error * 100).toFixed(0) + "% 的地方：只靠比例项，必须留着一点误差才能产生抵消阻力的力，所以永远差一点。加大 Kp 能缩小它但消不掉，积分项才能把它消除。");
    if (r.overshoot > 20) return out(rows, "warn", "冲过头太多，来回晃了几下才停。加一点微分项：它看的是误差变化的快慢，快到目标时会提前“踩刹车”。");
    return out(rows, r.settle < 2 && r.overshoot < 5 && r.error < 0.01 ? "ok" : "ok", r.settle < 2 && r.overshoot < 5 && r.error < 0.01 ? "又快又稳又准，这是一组好参数。" : r.sat ? "能到达，但中途执行器出力已经顶到上限，所以比理想情况慢。" : "基本可用。还可以再调：想更快就加大比例，出现过冲就加微分，有残余误差就加积分。"); } });

LABS.push({ id: "gears", name: "齿轮传动", field: "控制与工程", animated: true,
  about: "小齿轮带大齿轮：转速降下来，扭矩升上去，功率（几乎）不变。电机转得快但没劲，所以电钻、汽车、机器人关节里都要用齿轮“拿转速换力气”。",
  laws: ["齿轮传动比", "功率、扭矩与转速", "杠杆原理"],
  params: [["z1", "主动轮齿数", 8, 80, 1, 17, "齿"], ["z2", "从动轮齿数", 8, 160, 1, 51, "齿"], ["rpm", "电机转速", 10, 12000, 10, 3000, "转/分"], ["tq", "电机扭矩", 0.05, 50, 0.05, 1, "N·m"]],
  scenes: [["减速增扭（电钻）", { z1: 17, z2: 68, rpm: 12000, tq: 0.5 }], ["一比一", { z1: 30, z2: 30, rpm: 1000, tq: 2 }], ["增速（自行车高速挡）", { z1: 48, z2: 16, rpm: 80, tq: 30 }], ["齿数太少", { z1: 8, z2: 40, rpm: 3000, tq: 1 }], ["想一步到位：1 比 16", { z1: 10, z2: 160, rpm: 6000, tq: 0.5 }]],
  tasks: [["用不超过 1 N·m 的电机得到 8 N·m 以上的输出", p => p.tq <= 1 && p.tq * p.z2 / p.z1 * 0.97 >= 8], ["让输出转速是电机的 3 倍以上", p => p.z1 / p.z2 >= 3], ["做一组不会根切（主动轮不少于 17 齿）且减速比不小于 5 的齿轮", p => p.z1 >= 17 && p.z2 / p.z1 >= 5]],
  draw(c, W, H, p, t, K) { const i = p.z2 / p.z1, m = Math.min((W - 60) / (p.z1 + p.z2), (H - 40) / Math.max(p.z1, p.z2)), r1 = p.z1 * m / 2, r2 = p.z2 * m / 2, cx1 = W / 2 - (r1 + r2) / 2 - r1 / 2 + r1 / 2, x1 = W / 2 - r2, x2 = x1 + r1 + r2, cy = H / 2, sp = clampv(p.rpm / 3000, 0.05, 3), a1 = t * sp * 2;
    const gear = (x, r, z, ang, col) => { c.save(); c.translate(x, cy); c.rotate(ang); c.fillStyle = col; c.beginPath(); for (let k = 0; k < z; k++) { const a = k * 2 * Math.PI / z, w = Math.PI / z * 0.55, ro = r + m * 0.9, ri = r - m * 0.9; c.lineTo(ri * Math.cos(a - w * 1.5), ri * Math.sin(a - w * 1.5)); c.lineTo(ro * Math.cos(a - w * 0.6), ro * Math.sin(a - w * 0.6)); c.lineTo(ro * Math.cos(a + w * 0.6), ro * Math.sin(a + w * 0.6)); c.lineTo(ri * Math.cos(a + w * 1.5), ri * Math.sin(a + w * 1.5)); } c.closePath(); c.fill(); dot(c, 0, 0, Math.max(3, r * 0.18), K.panel); seg(c, 0, 0, r * 0.7, 0, K.panel, 2); c.restore(); };
    gear(x1, r1, p.z1, a1, K.hot); gear(x2, r2, p.z2, -a1 / i + Math.PI / p.z2 + Math.PI, K.accent); txt(c, "电机", x1, cy + r1 + 20, K.hot, "center", 12); txt(c, "输出", x2, cy + r2 + 20 > H - 4 ? H - 6 : cy + r2 + 20, K.accent, "center", 12);
    const eff = 0.97, rows = [["传动比", i >= 1 ? i.toFixed(2) + " : 1（减速）" : "1 : " + (1 / i).toFixed(2) + "（增速）"], ["输出转速", num(p.rpm / i) + " 转/分"], ["输出扭矩", num(p.tq * i * eff) + " N·m"], ["功率", num(p.tq * p.rpm * 2 * Math.PI / 60) + " W（损耗约 3%）"]];
    if (Math.min(p.z1, p.z2) < 12) return out(rows, "bad", "齿数太少：标准齿形的齿轮少于 17 齿就会“根切”，加工时齿根被削薄，少于 12 齿基本不能用，一受力就断齿。需要更大的减速比，应该加大从动轮或分成两级。");
    if (i > 8 || i < 1 / 8) return out(rows, "warn", "一级齿轮的传动比一般不超过 6 到 8：再大，大齿轮会非常笨重，小齿轮磨损很快。机器人关节常要 50 到 100 倍的减速，用的是多级齿轮、行星减速器或谐波减速器。");
    return out(rows, Math.min(p.z1, p.z2) < 17 ? "warn" : "ok", Math.min(p.z1, p.z2) < 17 ? "能转，但小齿轮少于 17 齿，会有轻微根切，强度打折。" : "转速降几倍，扭矩就升几倍，两者相乘的功率不变（扣掉约 3% 的摩擦损耗）。相邻两个齿轮的转向相反。"); } });

LABS.push({ id: "solar", name: "太阳能板", field: "控制与工程",
  about: "一块太阳能板能发多少电，取决于面积、转换效率、天气，以及阳光是不是正对着它。拖动太阳改变高度，转动面板的倾角，让阳光尽量垂直照上去。",
  laws: ["光伏发电量估算", "太阳能电池的效率上限", "太阳常数"],
  params: [["A", "面板面积", 0.5, 200, 0.5, 20, "m²"], ["eff", "转换效率", 5, 30, 0.5, 21, "%"], ["sun", "太阳高度角", 0, 90, 1, 60, "度"], ["tilt", "面板倾角", 0, 90, 1, 30, "度"], ["sky", "天气", ["晴天", "薄云", "阴天"], 0], ["psh", "当地每天的峰值日照", 1, 8, 0.1, 4, "小时", [0, 12]]],
  scenes: [["夏天正午", { sun: 75, tilt: 15, sky: 0 }], ["冬天正午：太阳很低", { sun: 28, tilt: 15, sky: 0 }], ["冬天把板竖起来", { sun: 28, tilt: 62, sky: 0 }], ["清晨", { sun: 8, tilt: 30, sky: 0 }], ["阴天", { sun: 60, tilt: 30, sky: 2 }], ["平铺在地上", { sun: 40, tilt: 0, sky: 0 }]],
  tasks: [["让阳光垂直照在面板上（偏差 2 度以内）", p => Math.abs(p.sun + p.tilt - 90) <= 2 && p.sun > 0], ["用不超过 30 平方米，在每天 4 小时峰值日照的地方日发电 20 度以上", p => p.A <= 30 && p.psh <= 4 && p.A * p.eff / 100 * p.psh * 0.8 >= 20], ["看看阴天时功率还剩多少", p => p.sky === 2]],
  drag(x, y, W, H, p) { const gy = H - 40, px = W * 0.5; p.sun = Math.round(clampv(LABMATH.deg(Math.atan2(gy - y, Math.abs(x - px))), 0, 90)); },
  draw(c, W, H, p, t, K) { const irr = [1000, 500, 150][p.sky], P = LABMATH.solar(p.A, p.eff / 100, p.sun, p.tilt) * irr / 1000, inc = Math.abs(90 - p.sun - p.tilt), gy = H - 40, px = W * 0.5, R = Math.min(W * 0.42, H - 80), sa = LABMATH.rad(p.sun), sx = px - R * Math.cos(sa), sy = gy - R * Math.sin(sa), L = Math.min(110, W * 0.22), ta = LABMATH.rad(p.tilt);
    seg(c, 8, gy, W - 8, gy, K.muted, 1.5); c.strokeStyle = K.line; c.setLineDash([4, 5]); c.beginPath(); c.arc(px, gy, R, Math.PI, 2 * Math.PI); c.stroke(); c.setLineDash([]);
    if (p.sun > 0) { c.save(); c.globalAlpha = [0.9, 0.5, 0.2][p.sky]; for (let k = -1; k <= 1; k++) arrow(c, "#f0a020", sx + k * 16 * Math.sin(sa), sy - k * 16 * Math.cos(sa) * -1, px + k * 22 * Math.sin(sa) - 18 * Math.cos(sa), gy - 14 - k * 22 * Math.cos(sa) * -1 - 18 * Math.sin(sa), 2); c.restore(); }
    dot(c, sx, sy, 16, p.sky === 2 ? K.muted : "#f6b93b"); const ax = px + L / 2 * Math.cos(ta), ay = gy - 6 - L * Math.sin(ta), bx = px - L / 2 * Math.cos(ta) * 1, by = gy - 6; seg(c, px - L / 2, by, px - L / 2 + L * Math.cos(ta), by - L * Math.sin(ta), K.blue, 8); seg(c, px - L / 2 + L * Math.cos(ta), by - L * Math.sin(ta), px - L / 2 + L * Math.cos(ta), by, K.muted, 2);
    const day = p.A * p.eff / 100 * p.psh * 0.8, rows = [["此刻的输出", num(P) + " W"], ["阳光偏离垂直方向", inc.toFixed(0) + " 度（损失 " + ((1 - Math.max(0, Math.cos(LABMATH.rad(inc)))) * 100).toFixed(0) + "%）"], ["装机功率", num(p.A * p.eff * 10) + " W"], ["估计每天发电", day.toFixed(1) + " 度"]];
    if (p.sun <= 0) return out(rows, "bad", "太阳在地平线以下，没有输出。太阳能必须配储能电池或并入电网，否则晚上就没电。");
    if (p.sky === 2) return out(rows, "warn", "阴天：直射光几乎没有，只剩下云层散射的光，输出只有晴天的一成多。这时面板朝哪个方向差别不大。");
    if (inc > 45) return out(rows, "warn", "阳光是斜着擦过面板的：同样一束光摊在了更大的面积上，有效功率打了 " + ((1 - Math.cos(LABMATH.rad(inc))) * 100).toFixed(0) + "% 的折扣。固定安装时，倾角大致取当地纬度，全年平均最划算。");
    return out(rows, "ok", "晴天正对太阳时，每平方米地面大约接收 1000 瓦，面板把其中约两成变成电。单结硅电池的理论效率上限约 33%，因为能量低于带隙的光子用不上，高于带隙的多余部分变成了热。"); } });

LABS.push({ id: "vehicle", name: "电动车的功率与续航", field: "机器人与车辆",
  about: "车匀速行驶时，电机要克服轮胎的滚动阻力、空气阻力和爬坡的重力。空气阻力随速度的平方增长，所以高速跑起来续航掉得特别快。给车选电机和电池，就是做这个计算。",
  laws: ["行驶所需功率", "空气阻力公式", "滚动阻力", "电池容量与续航"],
  params: [["m", "整车质量", 300, 3000, 10, 1800, "kg"], ["v", "车速", 5, 250, 1, 100, "km/h"], ["cda", "风阻系数 × 迎风面积", 0.2, 2, 0.01, 0.58, "m²"], ["slope", "坡度", -10, 20, 0.5, 0, "%"], ["bat", "电池容量", 5, 150, 1, 75, "kWh"], ["motor", "电机最大功率", 5, 500, 5, 200, "kW"]],
  scenes: [["城市道路 50", { v: 50, slope: 0 }], ["高速 120", { v: 120, slope: 0 }], ["飙到 200", { v: 200, slope: 0 }], ["爬 10% 的长坡", { v: 80, slope: 10 }], ["下长坡", { v: 60, slope: -6 }], ["小电机上高速", { v: 130, slope: 3, motor: 30 }]],
  tasks: [["在 120 km/h 下让续航达到 500 公里", p => p.v >= 120 && p.slope === 0 && (() => { const r = LABMATH.drive(p.m, p.v / 3.6, p.cda, 0.01, 0); return p.bat * 0.9 / (r.P / 0.9 / 1000) * p.v >= 500; })()], ["把 100 km/h 时的每百公里耗电压到 13 度以下（电池不超过 80 度）", p => p.v >= 100 && p.slope === 0 && p.bat <= 80 && LABMATH.drive(p.m, p.v / 3.6, p.cda, 0.01, 0).P / 0.9 / 1000 / p.v * 100 < 13], ["找一个电机带不动的情况", p => LABMATH.drive(p.m, p.v / 3.6, p.cda, 0.01, p.slope).P / 0.9 / 1000 > p.motor]],
  draw(c, W, H, p, t, K) { const r = LABMATH.drive(p.m, p.v / 3.6, p.cda, 0.01, p.slope), kW = r.P / 0.9 / 1000, top = Math.max(50, Math.min(p.motor * 1.3, 600)), g = plot(c, K, W, H, { x: [0, 250], y: [Math.min(0, -top * 0.15), top], xl: "车速 (km/h)", yl: "电机功率 (kW)" });
    g.curve(x => LABMATH.drive(p.m, x / 3.6, p.cda, 0.01, p.slope).P / 0.9 / 1000, K.accent); g.curve(x => { const q = LABMATH.drive(p.m, x / 3.6, p.cda, 0.01, 0); return q.air * x / 3.6 / 900; }, K.blue, 1.5); g.hline(p.motor, K.hot, "电机上限"); g.hline(0, K.muted); g.dot(p.v, clampv(kW, -top, top), K.hot, 6);
    const tot = Math.abs(r.roll) + Math.abs(r.air) + Math.abs(r.climb), per100 = kW / p.v * 100, range = kW > 0 ? p.bat * 0.9 / kW * p.v : Infinity, rows = [["需要的功率", kW.toFixed(1) + " kW"], ["每百公里耗电", per100.toFixed(1) + " 度"], ["续航（用掉 90% 电量）", isFinite(range) ? range.toFixed(0) + " km" : "一直在回充"], ["阻力：轮胎 / 空气 / 爬坡", (r.roll / tot * 100).toFixed(0) + "% / " + (r.air / tot * 100).toFixed(0) + "% / " + (r.climb / tot * 100).toFixed(0) + "%"]];
    if (kW > p.motor) return out(rows, "bad", "电机带不动：保持这个速度需要 " + kW.toFixed(0) + " 千瓦，超过了电机的 " + p.motor + " 千瓦。实际上车会慢下来，直到功率够用的那个速度。");
    if (kW < 0) return out(rows, "ok", "下坡：重力给的力比阻力还大，电机反过来当发电机，把多余的能量充回电池（动能回收）。燃油车这时只能靠刹车把能量变成热。");
    if (r.air > 2 * r.roll) return out(rows, "warn", "空气阻力已是滚动阻力的 " + (r.air / r.roll).toFixed(1) + " 倍，是耗电的主要去向（蓝线）。阻力与速度的平方成正比，功率与速度的三次方成正比：速度提高两成，耗电多四成以上。所以电动车高速续航明显短于标称值。");
    return out(rows, "ok", "低速时主要是轮胎的滚动阻力，它几乎不随速度变化，所以市区续航反而长。减重对市区有用，降低风阻对高速有用。"); } });

LABS.push({ id: "pack", name: "搭一个电池包", field: "电子电路",
  about: "手机、电动自行车、电动汽车的电池包，都是把一颗颗小电芯串联（升电压）和并联（加容量）搭出来的。自己选电芯、定串并数，再接上负载，看它带不带得动、会不会过热。",
  laws: ["电池的基本计算", "电池的电压", "锂离子电池的能量密度", "电池的热失控", "电池容量与续航"],
  params: [["cell", "电芯", ["21700 三元锂（3.6 V，5 Ah）", "18650 三元锂（3.6 V，3 Ah）", "磷酸铁锂方壳（3.2 V，100 Ah）"], 0], ["S", "串联数", 1, 200, 1, 13, "串"], ["P", "并联数", 1, 100, 1, 4, "并"], ["load", "负载功率", 0.001, 400, 0.001, 0.5, "kW"]],
  scenes: [["手机", { cell: 0, S: 1, P: 1, load: 0.003 }], ["电动自行车 48 V", { cell: 0, S: 13, P: 4, load: 0.5 }], ["无人机：小电池大功率", { cell: 1, S: 6, P: 1, load: 0.9 }], ["电动汽车", { cell: 0, S: 96, P: 46, load: 150 }], ["家用储能", { cell: 2, S: 16, P: 1, load: 5 }], ["只串不并：带不动", { cell: 0, S: 96, P: 1, load: 50 }]],
  tasks: [["搭一个 48 V 左右（44 到 52 V）、至少 1 度电的电池包", p => { const c = LABS.find(l => l.id === "pack").cells[p.cell], r = LABMATH.pack(p.S, p.P, c[0], c[1], c[2], c[3]); return r.U >= 44 && r.U <= 52 && r.kWh >= 1; }], ["搭一个 70 度电以上、能输出 150 千瓦而不过流的车用电池包", p => { const c = LABS.find(l => l.id === "pack").cells[p.cell], r = LABMATH.pack(p.S, p.P, c[0], c[1], c[2], c[3]); return r.kWh >= 70 && p.load >= 150 && p.load * 1000 / r.U / r.Ah <= c[4]; }], ["制造一次过流", p => { const c = LABS.find(l => l.id === "pack").cells[p.cell], r = LABMATH.pack(p.S, p.P, c[0], c[1], c[2], c[3]); return p.load * 1000 / r.U / r.Ah > c[4]; }]],
  cells: [[3.6, 5, 70, 20, 3], [3.6, 3, 47, 30, 5], [3.2, 100, 2000, 0.6, 1]],
  draw(c, W, H, p, t, K) { const ce = this.cells[p.cell], r = LABMATH.pack(p.S, p.P, ce[0], ce[1], ce[2], ce[3]), I = p.load * 1000 / r.U, C = I / r.Ah, heat = I * I * r.r, over = C > ce[4], cols = Math.min(p.S, 40), rowsN = Math.min(p.P, 14), cw = Math.min(26, (W - 40) / cols), chh = Math.min(22, (H - 60) / rowsN), x0 = (W - cols * cw) / 2, y0 = 20;
    for (let i = 0; i < cols; i++) for (let j = 0; j < rowsN; j++) box(c, x0 + i * cw + 1, y0 + j * chh + 1, cw - 2, chh - 2, 3, over ? K.bad : K.accent);
    txt(c, "→ 串联 " + p.S + "：电压相加" + (p.S > cols ? "（只画出 " + cols + " 列）" : ""), x0, y0 + rowsN * chh + 18, K.muted, "left", 12); txt(c, "↓ 并联 " + p.P + "：容量相加" + (p.P > rowsN ? "（只画出 " + rowsN + " 行）" : ""), x0, y0 + rowsN * chh + 36, K.muted, "left", 12);
    const rows = [["电压 / 容量", num(r.U) + " V / " + num(r.Ah) + " Ah"], ["能量 / 质量（只算电芯）", num(r.kWh) + " 度 / " + num(r.kg) + " kg"], ["电流 / 放电倍率", num(I) + " A / " + C.toFixed(2) + " C"], ["能用多久 / 内阻发热", (r.kWh / p.load >= 1 ? num(r.kWh / p.load) + " 小时" : num(r.kWh / p.load * 60) + " 分钟") + " / " + num(heat) + " W"]];
    if (over) return out(rows, "bad", "过流：负载要每颗电芯以 " + C.toFixed(1) + " C 放电，超过了它允许的 " + ce[4] + " C。电芯会迅速发热，超过约 130 度隔膜熔化、内部短路，进入热失控：起火、喷射、蔓延到相邻电芯。解决办法是增加并联数分摊电流，或换功率型电芯。电池管理系统的首要任务就是防止这种事。");
    if (r.U > 60) return out(rows, r.U > 1000 ? "bad" : "warn", r.U > 1000 ? "电压超过 1000 伏：绝缘、接插件和半导体器件都很难承受，目前量产车最高约 800 到 900 伏。" : "电压超过 60 伏，属于能致命的危险电压：必须有绝缘防护、高压互锁和维修断电开关。电动汽车用 400 伏或 800 伏高压，是因为同样的功率下电压越高电流越小，线可以更细、发热更少、充电更快。");
    return out(rows, heat > 0.05 * p.load * 1000 ? "warn" : "ok", heat > 0.05 * p.load * 1000 ? "能带动，但有 " + (heat / (p.load * 1000) * 100).toFixed(0) + "% 的功率消耗在电池内阻上变成了热，需要散热设计。" : "串联数决定电压，并联数决定容量和能输出的电流，总能量 = 电压 × 容量。这里只算了电芯，真实的电池包还要加上壳体、冷却和电路，重量再多三到四成。"); } });

LABS.push({ id: "arm", name: "两连杆机械臂", field: "机器人与车辆",
  about: "拖动机械臂的末端，程序会反过来算出两个关节各该转多少度（逆运动学）；转动关节滑块则是正运动学。再给它手上加重物：伸得越直，根部关节的电机越吃力，超过电机的扭矩就举不动。",
  laws: ["两连杆机械臂的正运动学", "两连杆机械臂的逆运动学", "奇异位形", "雅可比矩阵"],
  params: [["t1", "关节 1", -180, 180, 1, 30, "度"], ["t2", "关节 2", 0, 170, 1, 60, "度"], ["load", "手上的重物", 0, 20, 0.5, 2, "kg"], ["tmax", "关节 1 电机的最大扭矩", 5, 300, 5, 60, "N·m"]],
  scenes: [["收着手臂拿东西", { t1: 60, t2: 120, load: 2 }], ["水平伸直：最吃力", { t1: 0, t2: 0, load: 2 }], ["水平伸直拿 5 公斤：举不动", { t1: 0, t2: 0, load: 5 }], ["竖直向上：几乎不费力", { t1: 90, t2: 0, load: 5 }], ["去够够不着的地方", { t1: 20, t2: 0, load: 0 }]],
  tasks: [["把末端移到 (1.0, 1.0) 附近（误差 5 厘米内）", p => { const r = LABMATH.fk(1.2, 0.9, p.t1, p.t2); return Math.hypot(r.x - 1, r.y - 1) < 0.05; }], ["拿着 5 公斤以上的重物，摆一个电机不过载的姿势", p => p.load >= 5 && Math.abs(LABS.find(l => l.id === "arm").torque(p)[0]) <= p.tmax && p.tmax <= 60], ["把手臂完全伸直，进入奇异位形", p => p.t2 === 0]],
  torque(p) { const l1 = 1.2, l2 = 0.9, m1 = 3, m2 = 2, r = LABMATH.fk(l1, l2, p.t1, p.t2), g = 9.81, c2x = (r.ex + r.x) / 2; return [g * (m1 * r.ex / 2 + m2 * c2x + p.load * r.x), g * (m2 * (c2x - r.ex) + p.load * (r.x - r.ex))]; },
  drag(x, y, W, H, p) { const l1 = 1.2, l2 = 0.9, s = Math.min(W, H) / 2 / 2.3; let tx = (x - W / 2) / s, ty = (H / 2 - y) / s; const d = Math.hypot(tx, ty) || 1e-6, lim = clampv(d, 0.32, l1 + l2); tx *= lim / d; ty *= lim / d; p._want = d > l1 + l2 + 0.02 ? [x, y] : null;
    const q = LABMATH.ik(l1, l2, tx, ty) || LABMATH.ik(l1, l2, tx * 0.9999, ty * 0.9999); if (q) { p.t1 = Math.round(((q.t1 + 540) % 360) - 180); p.t2 = Math.round(Math.min(170, q.t2)); } },
  draw(c, W, H, p, t, K) { const l1 = 1.2, l2 = 0.9, r = LABMATH.fk(l1, l2, p.t1, p.t2), s = Math.min(W, H) / 2 / 2.3, cx = W / 2, cy = H / 2, q = LABMATH.ik(l1, l2, r.x, r.y), tq = this.torque(p), overload = Math.abs(tq[0]) > p.tmax;
    c.strokeStyle = K.line; c.setLineDash([4, 5]); c.lineWidth = 1; c.beginPath(); c.arc(cx, cy, (l1 + l2) * s, 0, 7); c.stroke(); c.beginPath(); c.arc(cx, cy, 0.32 * s, 0, 7); c.stroke(); c.setLineDash([]); seg(c, 8, cy, W - 8, cy, K.line, 1);
    c.lineCap = "round"; seg(c, cx, cy, cx + r.ex * s, cy - r.ey * s, overload ? K.bad : K.accent, 9); seg(c, cx + r.ex * s, cy - r.ey * s, cx + r.x * s, cy - r.y * s, K.blue, 9); c.lineCap = "butt";
    dot(c, cx, cy, 6, K.ink); dot(c, cx + r.ex * s, cy - r.ey * s, 6, K.ink); if (p.load > 0) { const w = 8 + Math.sqrt(p.load) * 5; box(c, cx + r.x * s - w / 2, cy - r.y * s, w, w, 3, K.muted); } dot(c, cx + r.x * s, cy - r.y * s, 8, K.hot);
    if (p._want) { seg(c, cx + r.x * s, cy - r.y * s, p._want[0], p._want[1], K.bad, 1.5, [4, 4]); dot(c, p._want[0], p._want[1], 5, K.bad); }
    const rows = [["末端位置", "(" + r.x.toFixed(2) + ", " + r.y.toFixed(2) + ") m"], ["关节 1 / 关节 2 承受的力矩", tq[0].toFixed(1) + " / " + tq[1].toFixed(1) + " N·m"], ["由位置反算出的关节角", q ? q.t1.toFixed(1) + " 度，" + q.t2.toFixed(1) + " 度" : "够不着"], ["离基座", Math.hypot(r.x, r.y).toFixed(2) + " m（最远 2.1）"]];
    if (overload) return out(rows, "bad", "举不动：关节 1 需要 " + Math.abs(tq[0]).toFixed(0) + " N·m，超过了电机的 " + p.tmax + " N·m，手臂会掉下去。重物离基座的水平距离就是力臂，伸得越远越费力。可以把手臂收回来、竖起来，换更大的电机，或加减速器。");
    if (p._want) return out(rows, "warn", "够不着：目标在虚线圆（两节手臂伸直的长度）之外，逆运动学无解，手臂只能指向它伸到最直。给机器人规划动作时，第一步就是检查目标在不在工作空间里。");
    if (p.t2 === 0) return out(rows, "warn", "奇异位形：手臂完全伸直。这时末端沿手臂方向一点也动不了，无论关节怎么转；想让末端朝那个方向走一小步，计算出的关节速度会趋向无穷大。机器人的控制程序都要刻意避开这种姿势。");
    return out(rows, "ok", "同一个位置通常有“肘朝上”和“肘朝下”两组解，这里取了其中一组。外圈虚线是能够到的最远处，内圈是最近处。"); } });

LABS.push({ id: "elbow", name: "手臂、肌肉与外骨骼", field: "生物力学与人体",
  about: "手里拿着重物、前臂抬起时，肘关节要承受一个力矩。肌肉的附着点离关节只有约 4 厘米，所以它要出的力是重物的好多倍。外骨骼的电机替你分担一部分力矩。拖动前臂改变角度。",
  laws: ["关节力矩与肌肉力", "杠杆原理", "串联弹性驱动器", "人体的功率"],
  params: [["load", "手上的重物", 0, 60, 0.5, 10, "kg"], ["deg", "前臂与水平面的夹角", -90, 90, 1, 0, "度"], ["assist", "外骨骼分担", 0, 100, 1, 0, "%"]],
  scenes: [["徒手拎 10 公斤", { load: 10, deg: 0, assist: 0 }], ["手臂下垂", { load: 10, deg: -90, assist: 0 }], ["徒手拎 25 公斤：到极限", { load: 25, deg: 0, assist: 0 }], ["外骨骼分担七成", { load: 25, deg: 0, assist: 70 }], ["举起 50 公斤", { load: 50, deg: 0, assist: 90 }]],
  tasks: [["拿着 30 公斤以上，让肌肉的出力不超过 800 牛", p => p.load >= 30 && Math.abs(p.deg) < 60 && LABMATH.elbow(p.load, p.deg, p.assist / 100).muscle <= 800], ["不用外骨骼，找一个拿 10 公斤几乎不费力的姿势", p => p.assist === 0 && p.load >= 10 && LABMATH.elbow(p.load, p.deg, 0).muscle < 100], ["让人和电机都过载", p => { const r = LABMATH.elbow(p.load, p.deg, p.assist / 100); return Math.abs(r.human) > 70 && Math.abs(r.motor) > 60; }]],
  drag(x, y, W, H, p) { const ex = W * 0.42, ey = H * 0.56; p.deg = Math.round(clampv(LABMATH.deg(Math.atan2(ey - y, Math.max(1, x - ex))), -90, 90)); },
  draw(c, W, H, p, t, K) { const r = LABMATH.elbow(p.load, p.deg, p.assist / 100), ex = W * 0.42, ey = H * 0.56, L = Math.min(W * 0.34, H * 0.5), a = LABMATH.rad(p.deg), hx = ex + L * Math.cos(a), hy = ey - L * Math.sin(a), sx = ex, sy = ey - L * 0.95;
    c.lineCap = "round"; seg(c, sx, sy, ex, ey, K.muted, 16); seg(c, ex, ey, hx, hy, K.muted, 13); c.lineCap = "butt"; dot(c, sx, sy, 11, K.ink); dot(c, ex, ey, 9, K.ink);
    const mx = ex + L * 0.13 * Math.cos(a), my = ey - L * 0.13 * Math.sin(a); seg(c, sx + 4, sy + 12, mx, my, K.hot, clampv(3 + r.muscle / 300, 3, 12)); txt(c, "肱二头肌", sx - 12, (sy + ey) / 2, K.hot, "right", 12);
    if (p.load > 0) { const w = 12 + Math.sqrt(p.load) * 5; box(c, hx - w / 2, hy + 4, w, w, 4, K.blue); txt(c, p.load + " kg", hx, hy + w + 20, K.blue, "center", 12); }
    if (p.assist > 0) { c.strokeStyle = K.accent; c.lineWidth = 4; c.beginPath(); c.arc(ex, ey, 20, 0, 7); c.stroke(); seg(c, ex + 14, ey + 14, hx + 10 * Math.sin(a), hy + 10 * Math.cos(a) + 6, K.accent, 4); txt(c, "外骨骼", ex + 26, ey + 34, K.accent, "left", 12); }
    const rows = [["肘关节承受的力矩", r.tq.toFixed(1) + " N·m"], ["肌肉要出的力", r.muscle.toFixed(0) + " N（相当于提 " + (r.muscle / 9.81).toFixed(0) + " kg）"], ["人出的力矩 / 电机出的力矩", r.human.toFixed(1) + " / " + r.motor.toFixed(1) + " N·m"], ["肌肉的力是重物的", p.load > 0 ? (r.muscle / (p.load * 9.81)).toFixed(1) + " 倍" : "—"]];
    if (Math.abs(r.human) > 70) return out(rows, "bad", "超过了人的极限：成年人屈肘大约能出 70 N·m，这里要 " + Math.abs(r.human).toFixed(0) + " N·m。硬撑的结果是肌肉或肌腱拉伤。" + (Math.abs(r.motor) > 60 ? "同时电机也超过了它的 60 N·m。" : "加大外骨骼的分担比例，或把重物靠近身体。"));
    if (Math.abs(r.motor) > 60) return out(rows, "bad", "外骨骼的电机过载：要它出 " + Math.abs(r.motor).toFixed(0) + " N·m，超过了这台 60 N·m 的关节电机。要么换更大的电机和减速器（更重、更耗电），要么降低分担比例。外骨骼的设计难点就在这里：力气、重量、续航三者互相牵制。");
    if (Math.abs(p.deg) > 80) return out(rows, "ok", "前臂接近竖直：重物几乎就在肘关节的正上方或正下方，力臂接近零，所以不需要力矩。拎重物时手臂自然下垂最省力，就是这个道理。");
    return out(rows, r.muscle > 1500 ? "warn" : "ok", r.muscle > 1500 ? "肌肉出力已经很大，坚持不了多久。长期这样搬运容易劳损，这正是工业外骨骼要解决的问题。" : "肌肉离关节近，换来的是速度和活动范围，代价是费力：这是一根“费力杠杆”。前臂水平时力臂最长、最吃力。"); } });

LABS.push({ id: "heart", name: "运动心率区间", field: "生物力学与人体",
  about: "运动强度可以用心率来衡量。输入年龄和安静时的心率，得到各个强度对应的心率范围：减脂、提高耐力、冲刺，各在不同的区间。",
  laws: ["运动的目标心率", "基础代谢率（Mifflin-St Jeor 公式）", "人体的功率"],
  params: [["age", "年龄", 10, 90, 1, 30, "岁"], ["rest", "安静时的心率", 35, 110, 1, 65, "次/分"], ["x", "运动强度", 30, 100, 1, 65, "%"]],
  scenes: [["快走、慢骑：轻松", { x: 50 }], ["慢跑：能说话但不能唱歌", { x: 65 }], ["节奏跑：说话吃力", { x: 80 }], ["冲刺", { x: 95 }], ["60 岁的人慢跑", { age: 60, rest: 70, x: 60 }], ["长期训练的人：安静心率很低", { age: 30, rest: 45, x: 65 }]],
  tasks: [["把强度调到中等强度的范围（40% 到 60%）", p => p.x >= 40 && p.x < 60], ["看看同样 65% 的强度，20 岁和 60 岁的人心率差多少：先调到 60 岁", p => p.age === 60 && p.x === 65]],
  draw(c, W, H, p, t, K) { const max = 220 - p.age, hr = LABMATH.heart(p.age, p.rest, p.x / 100), zones = [[30, 40, "很轻", K.soft], [40, 60, "中等：健康、减脂", "#8fd3b6"], [60, 85, "较大：提高心肺", "#f6c343"], [85, 100, "极限", "#e5484d"]], x0 = 30, bw = W - 60, y0 = H * 0.3, bh = Math.min(46, H * 0.18), X = v => x0 + (v - 30) / 70 * bw;
    zones.forEach(([a, b, name, col]) => { box(c, X(a), y0, X(b) - X(a), bh, 4, col); txt(c, name, (X(a) + X(b)) / 2, y0 + bh + 18, K.ink, "center", W < 480 ? 10 : 12); txt(c, LABMATH.heart(p.age, p.rest, a / 100).toFixed(0), X(a), y0 - 6, K.muted, "center", 11); }); txt(c, String(max), X(100), y0 - 6, K.muted, "center", 11);
    seg(c, X(p.x), y0 - 22, X(p.x), y0 + bh + 4, K.ink, 3); const beat = 1 + 0.12 * Math.max(0, Math.sin(t * hr / 60 * 2 * Math.PI)); txt(c, "♥ " + hr.toFixed(0) + " 次/分", W / 2, H * 0.82, K.hot, "center", 22);
    const rows = [["这个强度对应的心率", hr.toFixed(0) + " 次/分"], ["估计的最大心率", max + " 次/分"], ["中等强度的范围", LABMATH.heart(p.age, p.rest, 0.4).toFixed(0) + " 到 " + LABMATH.heart(p.age, p.rest, 0.6).toFixed(0) + " 次/分"], ["较大强度的范围", LABMATH.heart(p.age, p.rest, 0.6).toFixed(0) + " 到 " + LABMATH.heart(p.age, p.rest, 0.85).toFixed(0) + " 次/分"]];
    if (p.rest > 100) return out(rows, "warn", "安静时心率超过 100 次/分属于偏快。如果不是刚运动完、紧张或喝了咖啡，而是经常如此，应该去看医生，先不要自己安排大强度运动。");
    if (p.x >= 85) return out(rows, "warn", "极限强度：只能维持几十秒到几分钟。没有运动基础、有心血管疾病或年龄较大的人不要贸然尝试；运动中出现胸痛、头晕、心慌要立即停下。");
    return out(rows, "ok", "“最大心率 = 220 − 年龄”只是人群的平均估计，个人可以相差十几次。世界卫生组织建议成年人每周至少 150 分钟中等强度，或 75 分钟较大强度的有氧运动。"); } });

LABS.push({ id: "drug", name: "药物在体内的浓度", field: "生物",
  about: "每隔一段时间吃一次药，药在体内一边被吸收、一边被代谢掉。间隔太长，浓度会掉到起效线以下；间隔太短或剂量太大，会越积越多，直到中毒。这是一个数学模型，用来理解“为什么要按时按量”，不是用药建议。",
  laws: ["药物的半衰期", "放射性衰变规律", "一级反应的半衰期"],
  params: [["dose", "每次的剂量", 10, 2000, 10, 500, "mg"], ["T", "半衰期", 0.5, 72, 0.5, 6, "小时"], ["tau", "服药间隔", 1, 72, 1, 8, "小时"], ["lo", "起效需要的体内药量", 0, 3000, 10, 300, "mg"], ["hi", "开始中毒的体内药量", 100, 10000, 10, 1500, "mg"]],
  scenes: [["按时按量", { dose: 500, T: 6, tau: 8, lo: 300, hi: 1500 }], ["间隔太长：中间失效", { dose: 500, T: 6, tau: 24, lo: 300, hi: 1500 }], ["想好得快，加倍吃：蓄积中毒", { dose: 1000, T: 6, tau: 4, lo: 300, hi: 1500 }], ["半衰期很长的药", { dose: 200, T: 48, tau: 24, lo: 300, hi: 1500 }], ["肝肾功能差：代谢变慢", { dose: 500, T: 18, tau: 8, lo: 300, hi: 1500 }]],
  tasks: [["让稳定之后的药量始终保持在起效线和中毒线之间", p => { const L = LABS.find(l => l.id === "drug").steady(p); return L.trough >= p.lo && L.peak <= p.hi && p.lo >= 200; }], ["制造一次蓄积中毒：单次剂量低于中毒线，稳定后的峰值却超过它", p => p.dose < p.hi && LABS.find(l => l.id === "drug").steady(p).peak > p.hi]],
  steady(p) { const f = Math.pow(2, -p.tau / p.T), peak = p.dose / (1 - f); return { peak, trough: peak * f }; },
  draw(c, W, H, p, t, K) { const s = this.steady(p), span = Math.max(48, Math.min(240, Math.ceil(p.T * 6 / 24) * 24)), top = Math.max(s.peak * 1.2, p.hi * 1.15), g = plot(c, K, W, H, { x: [0, span], y: [0, top], xl: "时间 (小时)", yl: "体内药量 (mg)" });
    g.hline(p.hi, K.bad, "中毒线"); if (p.lo > 0) g.hline(p.lo, K.good, "起效线"); g.curve(x => LABMATH.drug(p.dose, p.T, p.tau, x), K.accent, 2.5, 900);
    const rows = [["稳定后的峰值", num(s.peak) + " mg"], ["稳定后的谷值", num(s.trough) + " mg"], ["峰值是单次剂量的", (s.peak / p.dose).toFixed(2) + " 倍"], ["达到稳定大约要", num(p.T * 5) + " 小时（5 个半衰期）"]];
    if (s.peak > p.hi) return out(rows, "bad", "蓄积中毒：上一次的药还没代谢完，下一次又来了，体内药量一层层叠上去，稳定后的峰值 " + num(s.peak) + " 毫克超过了中毒线。“加倍吃好得快”“多吃一次保险”就是这样出事的；肝肾功能不好的人半衰期变长，同样的吃法也会蓄积，所以要减量。");
    if (s.trough < p.lo) return out(rows, "warn", "间隔太长：每次吃药前，体内药量已经掉到起效线以下，有一段时间药不起作用。对抗生素来说，这段空档会让细菌缓过来，还容易产生耐药。");
    return out(rows, "ok", "稳定后药量在起效线和中毒线之间上下波动，这就是说明书上写“每 " + p.tau + " 小时一次”的由来。注意它不是第一次就到位，而要经过大约 5 个半衰期才稳定；停药后也要 5 个半衰期才基本清除。"); } });

LABS.push({ id: "population", name: "种群增长与捕捞", field: "生物",
  about: "一个池塘里的鱼：数量少时越生越多，接近环境能养活的上限时慢下来。再加上每年固定的捕捞量：捞得不多，鱼群稳得住；超过一个临界值，鱼群会突然崩溃，再也恢复不了。",
  laws: ["逻辑斯蒂增长", "指数增长与衰减", "最大可持续产量"],
  params: [["r", "增长率", 0.05, 2, 0.01, 0.5, "/年"], ["K", "环境能养活的上限", 100, 10000, 100, 1000, "条"], ["N0", "一开始的数量", 1, 10000, 1, 50, "条"], ["h", "每年捕捞", 0, 2000, 5, 0, "条"]],
  scenes: [["不捕捞", { r: 0.5, K: 1000, N0: 50, h: 0 }], ["可持续的捕捞", { r: 0.5, K: 1000, N0: 800, h: 100 }], ["正好是极限", { r: 0.5, K: 1000, N0: 800, h: 125 }], ["过度捕捞：崩溃", { r: 0.5, K: 1000, N0: 800, h: 150 }], ["鱼太少时开始捕捞", { r: 0.5, K: 1000, N0: 150, h: 100 }]],
  tasks: [["找到这个池塘每年最多能捞多少条而不崩溃（增长率 0.5、上限 1000）", p => p.r === 0.5 && p.K === 1000 && p.h >= 120 && p.h <= 125 && p.N0 >= 500], ["用同样的捕捞量 100，试出“起始数量太少就会崩溃”的情况", p => p.h === 100 && p.r === 0.5 && p.K === 1000 && LABS.find(l => l.id === "population").run(p).dead]],
  run(p) { const pts = [[0, p.N0]], dt = 0.01, span = 40; let N = p.N0, dead = false; for (let i = 1; i <= span / dt; i++) { N += (p.r * N * (1 - N / p.K) - p.h) * dt; if (N <= 0) { N = 0; dead = true; } if (i % 10 === 0) pts.push([i * dt, N]); } return { pts, end: N, dead }; },
  draw(c, W, H, p, t, K) { const r = memo(p, [p.r, p.K, p.N0, p.h].join(), () => this.run(p)), g = plot(c, K, W, H, { x: [0, 40], y: [0, Math.max(p.K, p.N0) * 1.15], xl: "时间 (年)", yl: "数量" }), msy = p.r * p.K / 4;
    g.hline(p.K, K.muted, "上限"); g.path(r.pts, r.dead ? K.bad : K.accent); if (p.h > 0 && p.h <= msy) { const d = Math.sqrt(1 - 4 * p.h / (p.r * p.K)); g.hline(p.K * (1 - d) / 2, K.hot, "低于这条线就崩溃"); }
    const rows = [["40 年后的数量", num(r.end) + " 条"], ["每年最多能捞", num(msy) + " 条"], ["数量很少时翻一倍要", (Math.log(2) / p.r).toFixed(1) + " 年"]];
    if (r.dead) return out(rows, "bad", p.h > msy ? "崩溃：每年捞 " + p.h + " 条，超过了鱼群最多能补充的 " + num(msy) + " 条，数量一路下滑到零。危险在于前几年看起来并没有什么异常，等发现时已经来不及。许多渔场就是这样被捞空的。" : "崩溃：捕捞量本身不算多，但开始时鱼太少，每年新增的数量比捞走的还少，鱼群缓不过来。同样的捕捞量，在鱼群充足时是可持续的。");
    if (p.h > 0 && p.h > 0.9 * msy) return out(rows, "warn", "已经贴着极限在捞：只要哪一年气候不好、多捞了一点，鱼群就会掉到崩溃线以下。实际管理时要留出足够的余量。");
    return out(rows, "ok", p.h > 0 ? "可持续：鱼群稳定在一个比上限低的水平，每年新增的数量正好等于捞走的。" : "开始时像指数增长，越长越快；接近上限时食物和空间不够了，增长变慢，最后稳定在上限。任何“指数增长”在现实中都会撞上某个上限。"); } });

LABS.push({ id: "money", name: "复利：存钱与欠债", field: "经济与决策",
  about: "利息再生利息，时间越长威力越大。它对存钱的人是朋友，对欠债的人是敌人。输入本金、每月存入、年利率和年数，再打开通货膨胀，看“实际能买到的东西”是多少。",
  laws: ["复利与现值", "72 法则", "期望值决策", "实际利率"],
  params: [["P", "一开始有", 0, 1000000, 1000, 10000, "元"], ["m", "每月存入", 0, 20000, 100, 1000, "元"], ["rate", "年利率", 0, 36, 0.1, 4, "%"], ["y", "年数", 1, 50, 1, 30, "年"], ["inf", "通货膨胀", 0, 10, 0.1, 2, "%"]],
  scenes: [["定期存款 2%", { rate: 2, inf: 2 }], ["长期指数基金约 7%", { rate: 7, inf: 2 }], ["钱放着不动", { rate: 0, inf: 2 }], ["信用卡欠款 18%（把它看成债在涨）", { P: 20000, m: 0, rate: 18, y: 10, inf: 0 }], ["“保本高息 24%”", { rate: 24, inf: 2 }]],
  tasks: [["每月存不超过 1000 元，30 年后名义上超过 100 万", p => p.m <= 1000 && p.P <= 10000 && p.y <= 30 && LABMATH.fv(p.P, p.m, p.rate / 100, p.y) >= 1e6 && p.rate <= 12], ["找到“利率跑不赢通胀”的情况", p => p.rate < p.inf], ["用 72 法则验证：年利率 6% 时，一笔钱 12 年翻一倍（不追加）", p => p.m === 0 && p.rate === 6 && p.y === 12]],
  draw(c, W, H, p, t, K) { const fvAt = x => LABMATH.fv(p.P, p.m, p.rate / 100, x), end = fvAt(p.y), paid = p.P + p.m * 12 * p.y, real = end / Math.pow(1 + p.inf / 100, p.y), g = plot(c, K, W, H, { x: [0, p.y], y: [0, Math.max(end, paid) * 1.1 / 10000], xl: "年", yl: "万元" });
    g.curve(x => (p.P + p.m * 12 * x) / 10000, K.muted, 2); g.curve(x => fvAt(x) / 10000, K.accent); if (p.inf > 0) g.curve(x => fvAt(x) / Math.pow(1 + p.inf / 100, x) / 10000, K.blue, 2);
    const wan = v => v >= 1e8 ? num(v / 1e8) + " 亿元" : num(v / 10000) + " 万元", rows = [["到期一共有", wan(end)], ["其中自己存入的本金", wan(paid)], ["利息", wan(end - paid)], ["按现在的购买力算", wan(real)]];
    if (p.rate >= 15) return out(rows, "bad", "年化 " + p.rate + "% 且“保本”的投资几乎不存在：全世界最成功的投资人长期也只有约 20%。承诺这样回报的，要么是高利贷的另一面（你是借钱的那一方时，债就是这样涨的），要么是骗局。同样的曲线如果是欠款，" + p.y + " 年后要还的就是这个数。");
    if (p.rate < p.inf) return out(rows, "warn", "利率低于通货膨胀：账面上的钱在变多，但能买到的东西在变少（蓝线低于灰线）。钱放着不动，实际上每年都在缩水。");
    return out(rows, "ok", "灰线是你自己存进去的，绿线是连本带利，" + (p.inf > 0 ? "蓝线是扣掉通胀后的实际购买力。" : "") + "两条线的差距在后期才迅速拉开：复利最重要的变量是时间。翻一倍所需的年数大约是 72 ÷ 年利率。"); } });

LABS.push({ id: "sandbox", name: "力学沙盒", field: "自由创造", animated: true,
  about: "一个空盒子，随你摆。在里面点一下就放一个球，可以改重力、弹性和空气阻力，让它们互相碰撞。没有标准答案，自己设计实验：比如关掉重力看动量守恒，或者把弹性调到 1 以上看“永动机”为什么不存在。",
  laws: ["动量守恒定律", "机械能守恒定律", "一维弹性碰撞", "热力学第一定律"],
  params: [["g", "重力", -20, 30, 0.5, 9.8, "m/s²", [-50, 100]], ["e", "弹性", 0, 1.2, 0.01, 0.9, ""], ["drag", "空气阻力", 0, 2, 0.01, 0, "/s", [0, 5]], ["size", "新球的大小", 0.1, 1, 0.05, 0.3, "m", [0.1, 1]], ["kick", "新球的初速度（向右）", -20, 20, 0.5, 4, "m/s", [-20, 20]]],
  scenes: [["地面上的弹跳", { g: 9.8, e: 0.8, drag: 0 }], ["失重的气体分子", { g: 0, e: 1, drag: 0 }], ["月球上", { g: 1.6, e: 0.8, drag: 0 }], ["粘稠的蜂蜜里", { g: 9.8, e: 0.3, drag: 2 }], ["不存在的超级弹力球", { g: 9.8, e: 1.1, drag: 0 }], ["重力朝上", { g: -9.8, e: 0.8, drag: 0 }]],
  tasks: [["放 5 个以上的球，在弹性为 1、没有重力和阻力时观察 10 秒：总动能不变", p => p.balls.length >= 5 && p.e === 1 && p.g === 0 && p.drag === 0 && p.age > 10], ["让所有球最后都停下来（至少 3 个球）", p => p.balls.length >= 3 && p.age > 3 && p.balls.every(b => Math.hypot(b.vx, b.vy) < 0.05)], ["造一台“永动机”，看能量怎样越来越多", p => p.e > 1 && p.balls.length >= 1 && p.age > 5]],
  init(p) { p.balls = []; p.age = 0; const r = LABMATH.rng(11); for (let i = 0; i < 4; i++) p.balls.push({ x: 1 + r() * 8, y: 2 + r() * 3, vx: (r() - 0.5) * 8, vy: 0, r: 0.25 + r() * 0.2, c: i }); },
  actions: [["清空", p => { p.balls = []; p.age = 0; }], ["撒 10 个球", p => { const r = LABMATH.rng(p.balls.length + 5); for (let i = 0; i < 10 && p.balls.length < 60; i++) p.balls.push({ x: 0.6 + r() * 8.8, y: 1 + r() * 4, vx: (r() - 0.5) * 10, vy: (r() - 0.5) * 6, r: p.size * (0.7 + r() * 0.6), c: p.balls.length }); p.age = 0; }], ["全部推一把", p => { p.balls.forEach((b, i) => { b.vx += 6; b.vy += i % 2 ? 2 : -2; }); }]],
  click(x, y, W, H, p) { const s = W / 10; if (p.balls.length < 60) { p.balls.push({ x: clampv(x / s, p.size, 10 - p.size), y: clampv((H - y) / s, p.size, H / s - p.size), vx: p.kick, vy: 0, r: p.size, c: p.balls.length }); p.age = 0; } },
  step(p, dt, hgt) { const B = p.balls; for (const b of B) { b.vy -= p.g * dt; const f = Math.exp(-p.drag * dt); b.vx *= f; b.vy *= f; b.x += b.vx * dt; b.y += b.vy * dt;
      if (b.x < b.r) { b.x = b.r; b.vx = Math.abs(b.vx) * p.e; } if (b.x > 10 - b.r) { b.x = 10 - b.r; b.vx = -Math.abs(b.vx) * p.e; } if (b.y < b.r) { b.y = b.r; b.vy = Math.abs(b.vy) * p.e; if (Math.abs(b.vy) < Math.abs(p.g) * dt * 2) { b.vy = 0; if (p.g > 0 && p.e < 1) b.vx *= Math.exp(-1.2 * dt); } } if (b.y > hgt - b.r) { b.y = hgt - b.r; b.vy = -Math.abs(b.vy) * p.e; if (Math.abs(b.vy) < Math.abs(p.g) * dt * 2) b.vy = 0; } }
    for (let i = 0; i < B.length; i++) for (let j = i + 1; j < B.length; j++) { const a = B[i], b = B[j], dx = b.x - a.x, dy = b.y - a.y, d = Math.hypot(dx, dy), min = a.r + b.r; if (d >= min || d === 0) continue; const nx = dx / d, ny = dy / d, ma = a.r * a.r, mb = b.r * b.r, rel = (a.vx - b.vx) * nx + (a.vy - b.vy) * ny, push = (min - d) / (ma + mb); a.x -= nx * push * mb; a.y -= ny * push * mb; b.x += nx * push * ma; b.y += ny * push * ma;
        if (rel > 0) { const imp = (1 + Math.min(p.e, 1.2)) * rel / (1 / ma + 1 / mb); a.vx -= imp / ma * nx; a.vy -= imp / ma * ny; b.vx += imp / mb * nx; b.vy += imp / mb * ny; } }
    for (const b of B) { const v = Math.hypot(b.vx, b.vy); if (v > 200) { b.vx *= 200 / v; b.vy *= 200 / v; } } },
  draw(c, W, H, p, t, K) { const s = W / 10, hgt = H / s, dtAll = clampv(t - (p._t === undefined ? t : p._t), 0, 0.05); p._t = t; p.age += dtAll; for (let i = 0; i < 4; i++) this.step(p, dtAll / 4, hgt);
    const cols = [K.accent, K.hot, K.blue, "#a678c8", "#f6c343"]; let ke = 0, px = 0, pe = 0; for (const b of p.balls) { const m = b.r * b.r; ke += m * (b.vx * b.vx + b.vy * b.vy) / 2; px += m * b.vx; pe += m * p.g * b.y; dot(c, b.x * s, H - b.y * s, b.r * s, cols[b.c % cols.length]); }
    if (!p.balls.length) txt(c, "在这里点一下，放一个球", W / 2, H / 2, K.muted, "center", 14);
    const rows = [["球的个数", p.balls.length + " 个"], ["总动能", num(ke)], ["动能 + 重力势能", num(ke + pe)], ["水平方向的总动量", num(px)]];
    if (p.e > 1) return out(rows, "bad", "弹性大于 1：每次碰撞后弹得比原来还快，能量凭空越来越多。这在现实中不可能，因为它违反了能量守恒；任何声称“输出比输入多”的永动机都是这个毛病。真实的球弹性最好也就 0.9 左右。");
    if (p.e === 1 && p.drag === 0) return out(rows, "ok", "完全弹性、没有阻力：机械能守恒，球永远不会停" + (p.g === 0 ? "，像气体分子一样永远乱撞。球与球相碰时总动量不变（碰到墙时，墙和地球拿走了动量）。" : "。"));
    return out(rows, "ok", "每次碰撞都损失一点动能" + (p.drag > 0 ? "，空气阻力也在不断消耗动能" : "") + "，这些能量变成了热，所以球越弹越低，最后停下。能量没有消失，只是变成了没法再用来做功的形式。"); } });

LABS.push({ id: "gravity", name: "引力沙盒", field: "自由创造", animated: true,
  about: "中间是一颗恒星。在任何地方点一下就放一颗行星，它会以你设定的速度沿切线方向出发。自己搭一个行星系统：圆轨道、椭圆、彗星式的长椭圆，或者让行星互相吸引，看系统会不会被搅乱。",
  laws: ["万有引力定律", "开普勒第三定律", "宇宙速度", "角动量守恒定律"],
  params: [["k", "新行星的速度（圆轨道速度的倍数）", 0, 1.6, 0.01, 1, "倍"], ["dir", "绕行方向", ["逆时针", "顺时针"], 0], ["mass", "新行星的质量（恒星的千分之几）", 0, 50, 0.5, 0, "‰"], ["speed", "时间流逝的快慢", 0.1, 5, 0.1, 1, "倍"]],
  scenes: [["整齐的圆轨道", { k: 1, mass: 0 }], ["彗星", { k: 0.45, mass: 0 }], ["差一点逃走", { k: 1.38, mass: 0 }], ["有质量的大行星：会互相干扰", { k: 1, mass: 30 }], ["零速度：直接掉进去", { k: 0, mass: 0 }]],
  tasks: [["同时保持 4 颗以上的行星稳定运行 20 秒", p => p.bodies.length >= 4 && p.age > 20], ["验证开普勒第三定律：放两颗圆轨道行星，一颗的距离是另一颗的约 4 倍（它的周期会是 8 倍）", p => { const d = p.bodies.filter(b => Math.abs(b.k0 - 1) < 0.02).map(b => b.r0).sort((a, b) => a - b); return d.length >= 2 && d[d.length - 1] / d[0] > 3.6 && d[d.length - 1] / d[0] < 4.4; }], ["让一颗行星坠入恒星", p => p.crashed > 0], ["让一颗行星逃出这个系统", p => p.escaped > 0]],
  init(p) { p.bodies = []; p.age = 0; p.crashed = 0; p.escaped = 0; this.add(p, 1.2, 0, 1, 0, 0); this.add(p, -2.2, 0, 1, 0, 0); },
  add(p, x, y, k, dir, mass) { const r = Math.hypot(x, y); if (r < 0.25 || p.bodies.length >= 24) return; const v = k / Math.sqrt(r), sgn = dir ? -1 : 1; p.bodies.push({ x, y, vx: -y / r * v * sgn, vy: x / r * v * sgn, m: mass / 1000, trail: [], r0: r, k0: k, c: p.bodies.length }); },
  actions: [["清空", p => { p.bodies = []; p.age = 0; }], ["撒一圈小行星", function (p) { const L = LABS.find(l => l.id === "gravity"), r = LABMATH.rng(p.bodies.length + 2); for (let i = 0; i < 8; i++) { const a = r() * 6.283, d = 1 + r() * 2.5; L.add(p, d * Math.cos(a), d * Math.sin(a), 0.9 + r() * 0.2, p.dir, 0); } }]],
  click(x, y, W, H, p) { const s = Math.min(W, H) / 9; this.add(p, (x - W / 2) / s, (H / 2 - y) / s, p.k, p.dir, p.mass); p.age = 0; },
  step(p, dt) { const B = p.bodies, acc = b => { const r3 = Math.pow(b.x * b.x + b.y * b.y + 1e-4, 1.5); let ax = -b.x / r3, ay = -b.y / r3; for (const o of B) { if (o === b || !o.m) continue; const dx = o.x - b.x, dy = o.y - b.y, d3 = Math.pow(dx * dx + dy * dy + 0.004, 1.5); ax += o.m * dx / d3; ay += o.m * dy / d3; } return [ax, ay]; };
    const a0 = B.map(acc); B.forEach((b, i) => { b.vx += a0[i][0] * dt / 2; b.vy += a0[i][1] * dt / 2; b.x += b.vx * dt; b.y += b.vy * dt; }); const a1 = B.map(acc); B.forEach((b, i) => { b.vx += a1[i][0] * dt / 2; b.vy += a1[i][1] * dt / 2; });
    for (let i = B.length - 1; i >= 0; i--) { const d = Math.hypot(B[i].x, B[i].y); if (d < 0.18) { B.splice(i, 1); p.crashed++; p._msg = "crash"; } else if (d > 14 && (B[i].vx * B[i].vx + B[i].vy * B[i].vy) / 2 - 1 / d > 0) { B.splice(i, 1); p.escaped++; p._msg = "escape"; } } },
  draw(c, W, H, p, t, K) { const s = Math.min(W, H) / 9, cx = W / 2, cy = H / 2, dtAll = clampv(t - (p._t === undefined ? t : p._t), 0, 0.05) * p.speed; p._t = t; p.age += dtAll / p.speed; const n = Math.max(4, Math.ceil(dtAll / 0.002)); for (let i = 0; i < n; i++) this.step(p, dtAll / n);
    c.save(); c.globalAlpha = 0.25; dot(c, cx, cy, 0.18 * s + 10, "#f6b93b"); c.restore(); dot(c, cx, cy, Math.max(7, 0.18 * s), "#f6b93b");
    const cols = [K.accent, K.blue, K.hot, "#a678c8", "#2fbf71"]; for (const b of p.bodies) { b.trail.push([b.x, b.y]); if (b.trail.length > 260) b.trail.shift(); c.strokeStyle = cols[b.c % cols.length]; c.globalAlpha = 0.45; c.lineWidth = 1.5; c.beginPath(); b.trail.forEach(([x, y], i) => i ? c.lineTo(cx + x * s, cy - y * s) : c.moveTo(cx + x * s, cy - y * s)); c.stroke(); c.globalAlpha = 1; dot(c, cx + b.x * s, cy - b.y * s, 4 + Math.sqrt(b.m * 1000) * 0.9, cols[b.c % cols.length]); }
    if (!p.bodies.length) txt(c, "在恒星周围点一下，放一颗行星", cx, cy + 0.18 * s + 34, K.muted, "center", 14);
    const rows = [["行星", p.bodies.length + " 颗"], ["坠入恒星 / 逃走的", p.crashed + " / " + p.escaped + " 颗"], ["离恒星 1 格处绕一圈", (2 * Math.PI / p.speed).toFixed(1) + " 秒"], ["离恒星 4 格处绕一圈", (2 * Math.PI * 8 / p.speed).toFixed(1) + " 秒"]];
    const msg = p._msg; if (msg && !p._hold) { p._hold = t; } if (p._hold && t - p._hold > 5) { p._msg = ""; p._hold = 0; }
    if (msg === "crash") return out(rows, "bad", "有一颗行星坠入了恒星：它的切向速度太小，轨道的最近点落在了恒星内部。速度为零时就是笔直掉下去。");
    if (msg === "escape") return out(rows, "warn", "有一颗行星逃出了这个系统：它的速度超过了圆轨道速度的 1.414 倍，或者被别的大行星“弹弓”甩了出去。太阳系早期就有不少天体是这样被木星甩走的。");
    return out(rows, p.bodies.some(b => b.m > 0.01) ? "warn" : "ok", p.bodies.some(b => b.m > 0.01) ? "有大质量的行星：它们之间的引力会一点点改变彼此的轨道，系统长期下去可能变得混乱。三个以上天体的运动没有通用的公式解，只能像这里一样一小步一小步地数值计算。" : "离恒星越远转得越慢：轨道半径变成 4 倍，周期变成 8 倍（开普勒第三定律）。这些小行星没有质量，互不影响，所以轨道永远稳定。"); } });
