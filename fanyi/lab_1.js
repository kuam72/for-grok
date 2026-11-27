/* Virtual lab, part 2 of 6: mechanics, fluids and materials, heat, astronomy. */
function memo(p, key, fn) { if (!p._m || p._m.key !== key) p._m = { key, val: fn() }; return p._m.val; }
function tri(u) { return Math.abs(((u % 2) + 2) % 2 - 1); }

LABS.push({ id: "projectile", name: "抛体运动", field: "力学", animated: true,
  about: "把一个物体斜着抛出去。先在没有空气的理想情况下找规律，再打开空气阻力，看现实和课本差在哪里。蓝色箭头是出手速度，可以直接拖。",
  laws: ["抛体运动的射程与最大高度", "匀变速直线运动公式", "空气阻力公式"],
  params: [["v0", "出手速度", 5, 100, 1, 20, "m/s"], ["deg", "仰角", 5, 85, 1, 45, "度"], ["g", "标准重力加速度与标准大气压", 1.6, 25, 0.1, 9.8, "m/s²"], ["k", "空气阻力系数", 0, 0.25, 0.001, 0, "/m"], ["h0", "出手高度", 0, 50, 1, 0, "m"]],
  scenes: [["地球，无空气", { g: 9.8, k: 0, h0: 0 }], ["月球", { g: 1.6, k: 0 }], ["火星", { g: 3.7, k: 0 }], ["踢足球", { v0: 30, deg: 45, g: 9.8, k: 0.013, h0: 0 }], ["打羽毛球", { v0: 60, deg: 40, g: 9.8, k: 0.21, h0: 2 }], ["从 30 米楼顶平抛", { v0: 15, deg: 5, g: 9.8, k: 0, h0: 30 }]],
  tasks: [["不开空气阻力、从地面抛出，找到射程最远的仰角", p => p.k === 0 && p.h0 === 0 && p.deg === 45],
    ["把空气阻力调到 0.01 以上，再找此时射程最远的仰角（它不再是 45 度）", p => p.k >= 0.01 && p.deg < 45 && [-3, 3].every(d => LABMATH.flight(p.v0, p.deg, p.g, p.k, p.h0).R >= LABMATH.flight(p.v0, p.deg + d, p.g, p.k, p.h0).R)],
    ["从 20 米以上的高处抛出，让落点超过 100 米", p => p.h0 >= 20 && LABMATH.flight(p.v0, p.deg, p.g, p.k, p.h0).R > 100]],
  drag(x, y, W, H, p) { const [ox, oy] = p._o || [40, H - 30], dx = Math.max(1, x - ox), dy = Math.max(0, oy - y); p.deg = Math.round(clampv(LABMATH.deg(Math.atan2(dy, dx)), 5, 85)); p.v0 = Math.round(clampv((Math.hypot(dx, dy) - 14) / (Math.min(W, H) * 0.007), 5, 100)); },
  draw(c, W, H, p, t, K) {
    const [r, vac] = memo(p, [p.v0, p.deg, p.g, p.k, p.h0].join(), () => [LABMATH.flight(p.v0, p.deg, p.g, p.k, p.h0), LABMATH.flight(p.v0, p.deg, p.g, 0, p.h0)]);
    const gx = 40, gy = H - 30, s = Math.min((W - gx - 24) / Math.max(vac.R, 1), (gy - 24) / Math.max(vac.H, 1)), X = x => gx + x * s, Y = y => gy - y * s;
    seg(c, 8, gy, W - 8, gy, K.muted, 1.5); if (p.h0 > 0) box(c, gx - 26, Y(p.h0), 26, p.h0 * s, 3, K.soft, K.line);
    const path = (pts, col, dash) => { c.save(); c.strokeStyle = col; c.lineWidth = 2.5; if (dash) c.setLineDash(dash); c.beginPath(); pts.forEach(([x, y], i) => i ? c.lineTo(X(x), Y(y)) : c.moveTo(X(x), Y(y))); c.stroke(); c.restore(); };
    if (p.k > 0) { path(vac.pts, K.muted, [6, 5]); txt(c, "没有空气时 " + num(vac.R) + " m", X(vac.R), gy + 18, K.muted, "right", 12); }
    path(r.pts, K.accent); txt(c, num(r.R) + " m", X(r.R), gy - 8, K.accent, X(r.R) > W - 70 ? "right" : "center", 13);
    const dur = Math.min(r.T, 4), tt = Math.min(r.T, (t % (dur + 0.8)) / dur * r.T), q = r.pts.find(u => u[2] >= tt) || r.pts[r.pts.length - 1]; dot(c, X(q[0]), Y(q[1]), 7, K.hot);
    const a = LABMATH.rad(p.deg), al = p.v0 * Math.min(W, H) * 0.007 + 14; p._o = [X(0), Y(p.h0)]; arrow(c, K.blue, X(0), Y(p.h0), X(0) + al * Math.cos(a), Y(p.h0) - al * Math.sin(a), 3); dot(c, X(0) + al * Math.cos(a), Y(p.h0) - al * Math.sin(a), 5, K.blue);
    const rows = [["射程", num(r.R) + " m"], ["最大高度", num(r.H) + " m"], ["飞行时间", r.T.toFixed(2) + " s"], ["落地速度", num(r.vEnd) + " m/s"]];
    if (p.k > 0) return out(rows, "warn", "有空气阻力：射程只有理想情况的 " + (r.R / vac.R * 100).toFixed(0) + "%，轨迹不再对称（下落段更陡），落地速度小于出手速度。课本公式只在阻力可以忽略时才准。");
    return out(rows, "ok", p.h0 > 0 ? "从高处抛出时，射程最远的仰角小于 45 度。" : "理想情况：轨迹是对称的抛物线，仰角 45 度最远，互余的两个仰角（如 30 度和 60 度）射程相同。"); } });

LABS.push({ id: "pendulum", name: "单摆", field: "力学", animated: true,
  about: "改变摆长、摆角和重力。公式 T = 2π√(L/g) 只在小角度、没有阻力时准确；把摆角调大、把阻力打开，看它怎样失效。",
  laws: ["简谐振动周期", "机械能守恒定律", "受迫振动与共振"],
  params: [["L", "摆长", 0.05, 3, 0.01, 1, "m"], ["deg", "初始摆角", 5, 170, 1, 20, "度"], ["g", "标准重力加速度与标准大气压", 1.6, 25, 0.1, 9.8, "m/s²"], ["b", "空气阻力", 0, 1, 0.01, 0, "/s"]],
  scenes: [["地球", { g: 9.8, b: 0, deg: 10 }], ["月球", { g: 1.6, b: 0 }], ["木星", { g: 24.8, b: 0 }], ["大摆角 150 度", { deg: 150, b: 0 }], ["有空气阻力", { b: 0.3, deg: 40 }], ["秒摆（周期 2 秒）", { L: 0.99, g: 9.8, deg: 5, b: 0 }]],
  tasks: [["在月球上（重力 1.6）做出周期约 2 秒的摆", p => p.g <= 1.7 && Math.abs(LABMATH.pendulum(p.L, p.g, p.deg).exact - 2) < 0.06],
    ["把摆角调大，让实际周期比公式多出 10% 以上", p => { const r = LABMATH.pendulum(p.L, p.g, p.deg); return r.exact / r.small > 1.1; }],
    ["验证：周期与摆角几乎无关的前提是小角度。把摆角调到 10 度以内，让误差小于 0.2%", p => { const r = LABMATH.pendulum(p.L, p.g, p.deg); return p.deg <= 10 && r.exact / r.small < 1.002; }]],
  draw(c, W, H, p, t, K) { const r = LABMATH.pendulum(p.L, p.g, p.deg), span = p.b > 0 ? Math.max(20, r.exact * 3) : r.exact * 3, tt = t % span, dt = Math.max(0.002, span / 8000), n = Math.floor(tt / dt); let th = LABMATH.rad(p.deg), w = 0; const trace = [];
    for (let i = 0; i < n; i++) { w += (-p.g / p.L * Math.sin(th) - p.b * w) * dt; th += w * dt; if (i % 20 === 0) trace.push([i * dt, LABMATH.deg(th)]); }
    const wide = W > 560, pw = wide ? W * 0.42 : W, px = pw / 2, py = 26, len = Math.min(H - 70, (H - 70) * (0.45 + p.L / 3 * 0.55)), bx = px + len * Math.sin(th), by = py + len * Math.cos(th);
    seg(c, px - 44, py, px + 44, py, K.muted, 3); seg(c, px, py, px, py + len, K.line, 1, [4, 4]); seg(c, px, py, bx, by, K.ink, 2); dot(c, bx, by, 14, K.accent); dot(c, px, py, 4, K.ink);
    if (wide) { c.save(); c.translate(pw, 0); const g = plot(c, K, W - pw, H, { x: [0, span], y: [-p.deg, p.deg], xl: "时间 (s)", yl: "摆角 (度)" }); g.path(trace, K.accent, 2); c.restore(); }
    const rows = [["公式给出的周期", r.small.toFixed(3) + " s"], ["这个摆角下的实际周期", r.exact.toFixed(3) + " s"], ["两者相差", ((r.exact / r.small - 1) * 100).toFixed(2) + " %"]];
    if (p.b > 0) return out(rows, "warn", "有阻力：每摆一次幅度都变小，机械能逐渐变成热，最后停下。真实的摆钟靠发条或电池不断补充这部分能量。");
    if (p.deg > 20) return out(rows, "warn", "摆角较大：小角度公式已经不准（偏小 " + ((r.exact / r.small - 1) * 100).toFixed(1) + "%）。摆角越接近 180 度，周期越长，趋向无穷。");
    return out(rows, "ok", "小角度、无阻力：周期只由摆长和重力决定，和摆球多重、摆幅多大都无关。"); } });

LABS.push({ id: "orbit", name: "卫星轨道", field: "地球与天文", animated: true,
  about: "飞船在离地 400 公里处（空间站的高度）沿水平方向以不同的速度飞行。速度刚好时是圆轨道；慢了会掉回大气层；快了变成椭圆；快到约 1.414 倍就永远飞走。",
  laws: ["宇宙速度", "活力公式", "开普勒第三定律", "万有引力定律"],
  params: [["k", "速度（圆轨道速度的倍数）", 0.5, 1.6, 0.005, 1, "倍"]],
  scenes: [["空间站：圆轨道", { k: 1 }], ["加速：椭圆轨道", { k: 1.2 }], ["减速返回地球", { k: 0.97 }], ["逃逸", { k: 1.42 }], ["差一点逃逸", { k: 1.4 }]],
  tasks: [["飞出一条正圆轨道", p => Math.abs(p.k - 1) < 0.004], ["进入最远点超过 3 倍距离、但还会回来的椭圆轨道", p => { const r = LABMATH.orbit(p.k); return r.bound && r.rmax > 3; }], ["减速，让飞船再入大气层返回地面，但速度不低于 0.9 倍", p => p.k >= 0.9 && p.k * p.k / (2 - p.k * p.k) < 0.941]],
  draw(c, W, H, p, t, K) { const r = memo(p, p.k, () => LABMATH.orbit(p.k)), Re = 0.941, ext = clampv(r.rmax, 1.25, 7), s = Math.min(W, H) / 2 / (ext * 1.12), cx = W / 2 + (r.rmax > 1.5 ? (ext - 1) * s * 0.5 : 0), cy = H / 2, crash = r.bound && r.rmin < Re;
    dot(c, cx, cy, Re * s, K.blue); txt(c, "地球", cx, cy + 4, "#fff", "center", 12);
    let pts = r.pts; if (crash) { const i = pts.findIndex(q => Math.hypot(q[0], q[1]) < Re); if (i > 0) pts = pts.slice(0, i + 1); }
    c.strokeStyle = crash ? K.bad : K.accent; c.lineWidth = 2; c.beginPath(); pts.forEach(([x, y], i) => i ? c.lineTo(cx + x * s, cy - y * s) : c.moveTo(cx + x * s, cy - y * s)); c.stroke();
    const i = crash ? Math.min(pts.length - 1, Math.floor(t * 40) % (pts.length + 30)) : Math.floor(t * 60) % pts.length, q = pts[i]; dot(c, cx + q[0] * s, cy - q[1] * s, 5, K.hot);
    const v = p.k * 7.67, rows = [["速度", v.toFixed(2) + " km/s"], ["最近 / 最远（离地心）", r.bound ? (r.rmin * 6771).toFixed(0) + " / " + (r.rmax * 6771).toFixed(0) + " km" : "一去不回"], ["绕一圈", r.bound && !crash ? (r.period / (2 * Math.PI) * 92.4).toFixed(0) + " 分钟" : "—"], ["计算的能量误差", (r.drift * 100).toFixed(4) + " %"]];
    if (crash) return out(rows, "bad", "坠落：轨道最低点低于地面（" + (r.rmin * 6771 - 6371).toFixed(0) + " 公里），飞船会进入大气层。返回舱就是靠这样减速回来的，只需要减掉 1% 到 2% 的速度。");
    if (!r.bound) return out(rows, "warn", "逃逸：速度达到圆轨道速度的 √2 倍（约 " + (7.67 * Math.SQRT2).toFixed(2) + " km/s），动能超过了引力势能，飞船不再回来。");
    return out(rows, "ok", Math.abs(p.k - 1) < 0.004 ? "圆轨道：引力刚好提供转弯所需的向心力。飞船一直在“下落”，只是地面也同样弯下去。" : "椭圆轨道：出发点是最" + (p.k > 1 ? "近" : "远") + "点。离地球远时飞得慢，近时飞得快。"); } });

LABS.push({ id: "collide", name: "碰撞", field: "力学", animated: true,
  about: "两个滑块迎面或追尾相撞。改变质量、速度和弹性，看碰后各自的速度。无论怎么撞，总动量都不变；动能只有在完全弹性时才不损失。",
  laws: ["动量守恒定律", "一维弹性碰撞", "动量定理（冲量定理）"],
  params: [["m1", "滑块 1 质量", 0.5, 10, 0.5, 2, "kg"], ["v1", "滑块 1 速度", 0, 10, 0.5, 4, "m/s"], ["m2", "滑块 2 质量", 0.5, 10, 0.5, 2, "kg"], ["v2", "滑块 2 速度（负数是迎面而来）", -10, 10, 0.5, 0, "m/s"], ["e", "弹性（1 完全弹性，0 粘在一起）", 0, 1, 0.05, 1, ""]],
  scenes: [["等质量弹性碰撞", { m1: 2, v1: 4, m2: 2, v2: 0, e: 1 }], ["大撞小", { m1: 10, v1: 3, m2: 0.5, v2: 0, e: 1 }], ["小撞大（被弹回）", { m1: 0.5, v1: 6, m2: 10, v2: 0, e: 1 }], ["迎面相撞粘在一起", { m1: 3, v1: 4, m2: 3, v2: -4, e: 0 }], ["追尾", { m1: 5, v1: 8, m2: 2, v2: 3, e: 0.3 }], ["追不上", { m1: 2, v1: 2, m2: 2, v2: 5, e: 1 }]],
  tasks: [["让两个滑块碰后正好交换速度", p => p.e === 1 && p.m1 === p.m2 && p.v1 > p.v2], ["让滑块 1 碰后被弹回去", p => p.v1 > p.v2 && LABMATH.collide(p.m1, p.v1, p.m2, p.v2, p.e).u1 < -0.01], ["让超过一半的动能在碰撞中损失掉", p => { const r = LABMATH.collide(p.m1, p.v1, p.m2, p.v2, p.e); return p.v1 > p.v2 && r.k1 < r.k0 / 2; }]],
  draw(c, W, H, p, t, K) { const r = LABMATH.collide(p.m1, p.v1, p.m2, p.v2, p.e), meet = p.v1 > p.v2, gap = 5, tc = meet ? gap / (p.v1 - p.v2) : Infinity, cyc = Math.min(isFinite(tc) ? tc + 1.6 : 3, 8), tt = t % cyc;
    const s1 = Math.cbrt(p.m1) * 26, s2 = Math.cbrt(p.m2) * 26, gy = H * 0.62, sc = (W - 40) / 16; let x1 = -4 + p.v1 * Math.min(tt, tc), x2 = 1 + p.v2 * Math.min(tt, tc); if (tt > tc) { x1 += r.u1 * (tt - tc); x2 += r.u2 * (tt - tc); }
    const cx = W / 2 - (meet ? (-4 + p.v1 * tc + 0) * sc : 0) * 0 , X = x => W / 2 + (x + 1.5 - (meet ? p.v1 * tc - 4 + 1.5 : 0)) * sc;
    seg(c, 8, gy, W - 8, gy, K.muted, 1.5); box(c, X(x1) - s1, gy - s1, s1, s1, 6, K.accent); box(c, X(x2), gy - s2, s2, s2, 6, K.blue); txt(c, "1", X(x1) - s1 / 2, gy - s1 / 2 + 5, "#fff", "center"); txt(c, "2", X(x2) + s2 / 2, gy - s2 / 2 + 5, "#fff", "center");
    const va = tt > tc ? r.u1 : p.v1, vb = tt > tc ? r.u2 : p.v2; if (Math.abs(va) > 0.05) arrow(c, K.hot, X(x1) - s1 / 2, gy - s1 - 12, X(x1) - s1 / 2 + va * 6, gy - s1 - 12, 2.5); if (Math.abs(vb) > 0.05) arrow(c, K.hot, X(x2) + s2 / 2, gy - s2 - 12, X(x2) + s2 / 2 + vb * 6, gy - s2 - 12, 2.5);
    txt(c, tt > tc ? "碰撞之后" : "碰撞之前", 14, 22, K.muted);
    if (!meet) return out([["碰后滑块 1", "—"], ["碰后滑块 2", "—"], ["总动量", num(r.p0) + " kg·m/s"]], "warn", "不会相撞：后面的滑块没有前面的快，永远追不上。");
    const lost = (1 - r.k1 / r.k0) * 100, rows = [["碰后滑块 1", r.u1.toFixed(2) + " m/s"], ["碰后滑块 2", r.u2.toFixed(2) + " m/s"], ["总动量（前 → 后）", num(r.p0) + " → " + num(r.p1) + " kg·m/s"], ["损失的动能", lost.toFixed(1) + " %"]];
    return out(rows, lost > 1 ? "warn" : "ok", lost > 1 ? "非弹性碰撞：动量仍然守恒，但有 " + lost.toFixed(0) + "% 的动能变成了热、声音和形变。汽车的溃缩区就是故意用形变吃掉动能来保护人。" : "完全弹性碰撞：动量和动能都守恒。" + (p.m1 === p.m2 ? "质量相等时两者交换速度，牛顿摆就是这个原理。" : "")); } });

LABS.push({ id: "lever", name: "杠杆", field: "力学",
  about: "支点在中间，两边各放一个重物。平衡的条件不是两边一样重，而是“重量 × 到支点的距离”相等。可以直接拖动右边的重物。",
  laws: ["杠杆原理", "关节力矩与肌肉力"],
  params: [["m1", "左边重物", 1, 100, 1, 20, "kg"], ["d1", "左边到支点", 0.1, 2, 0.05, 1, "m", [0.1, 2]], ["m2", "右边重物", 1, 100, 1, 20, "kg"], ["d2", "右边到支点", 0.1, 2, 0.05, 1, "m", [0.1, 2]]],
  scenes: [["跷跷板", { m1: 20, d1: 1, m2: 20, d2: 1 }], ["大人和小孩", { m1: 70, d1: 0.6, m2: 20, d2: 2 }], ["撬棍撬石头", { m1: 100, d1: 0.1, m2: 5, d2: 2 }], ["镊子（费力杠杆）", { m1: 1, d1: 2, m2: 10, d2: 0.2 }]],
  tasks: [["让 70 公斤的大人和 20 公斤的小孩平衡", p => p.m1 === 70 && p.m2 === 20 && Math.abs(p.m1 * p.d1 - p.m2 * p.d2) / (p.m1 * p.d1) < 0.03], ["用不超过 5 公斤撬起 100 公斤", p => p.m1 >= 100 && p.m2 <= 5 && p.m2 * p.d2 >= p.m1 * p.d1]],
  drag(x, y, W, H, p) { const s = (W / 2 - 30) / 2; p.d2 = Math.round(clampv((x - W / 2) / s, 0.1, 2) * 20) / 20; },
  draw(c, W, H, p, t, K) { const t1 = p.m1 * p.d1 * 9.81, t2 = p.m2 * p.d2 * 9.81, bal = Math.abs(t1 - t2) / Math.max(t1, t2) < 0.03, tilt = bal ? 0 : (t2 > t1 ? 1 : -1) * 0.2, s = (W / 2 - 30) / 2, cx = W / 2, cy = H * 0.6;
    c.fillStyle = K.muted; c.beginPath(); c.moveTo(cx, cy); c.lineTo(cx - 22, cy + 40); c.lineTo(cx + 22, cy + 40); c.fill(); seg(c, 8, cy + 40, W - 8, cy + 40, K.muted, 1.5);
    const P = d => [cx + d * s * Math.cos(tilt), cy + d * s * Math.sin(tilt)], a = P(-2), b = P(2); seg(c, a[0], a[1], b[0], b[1], K.ink, 6);
    for (const [d, m, col] of [[-p.d1, p.m1, K.accent], [p.d2, p.m2, K.blue]]) { const q = P(d), w = 16 + Math.sqrt(m) * 5; box(c, q[0] - w / 2, q[1] - w - 3, w, w, 5, col); txt(c, m + " kg", q[0], q[1] - w - 10, K.ink, "center", 12); }
    const rows = [["左边的力矩", num(t1) + " N·m"], ["右边的力矩", num(t2) + " N·m"], ["右边的力被放大", (p.d2 / p.d1).toFixed(2) + " 倍"]];
    return out(rows, bal ? "ok" : "warn", bal ? "平衡：两边“重量 × 距离”相等。" + (p.d2 > p.d1 * 1.5 ? "右边用小力撑住了大重量，代价是要移动更长的距离，功并没有省。" : "") : (t2 > t1 ? "右" : "左") + "边的力矩大，这一边下沉。想平衡，可以把轻的一边移远，或把重的一边移近。"); } });

LABS.push({ id: "resonance", name: "共振", field: "力学",
  about: "有节奏地推一个弹簧振子。推的频率离它自己的固有频率越近，振幅越大；阻尼越小，共振峰越尖、越危险。",
  laws: ["受迫振动与共振", "简谐振动周期", "二阶系统的阻尼比"],
  params: [["f0", "固有频率", 0.5, 5, 0.1, 2, "Hz"], ["f", "驱动频率", 0.1, 10, 0.05, 1, "Hz"], ["z", "阻尼比", 0.01, 1, 0.01, 0.1, ""]],
  scenes: [["推秋千（踩准节奏）", { f0: 0.4 + 0.1, f: 0.5, z: 0.03 }], ["汽车减震器", { f0: 1.3, f: 1.3, z: 0.35 }], ["洗衣机脱水晃动", { f0: 3, f: 3, z: 0.05 }], ["隔振：远高于固有频率", { f0: 1, f: 4, z: 0.1 }]],
  tasks: [["制造一次强烈的共振：让振幅放大 20 倍以上", p => LABMATH.resonance(p.f / p.f0, p.z) > 20], ["隔振：保持阻尼比不超过 0.2，让振幅降到 0.2 倍以下", p => p.z <= 0.2 && LABMATH.resonance(p.f / p.f0, p.z) < 0.2], ["把共振峰压平：驱动频率等于固有频率时，放大不超过 1.5 倍", p => Math.abs(p.f - p.f0) < 0.06 && LABMATH.resonance(p.f / p.f0, p.z) <= 1.5]],
  draw(c, W, H, p, t, K) { const r = p.f / p.f0, A = LABMATH.resonance(r, p.z), top = Math.min(30, Math.max(3, 1 / (2 * p.z) * 1.15)), g = plot(c, K, W, H, { x: [0, 3], y: [0, top], xl: "驱动频率 ÷ 固有频率", yl: "振幅放大倍数" });
    g.curve(x => LABMATH.resonance(x, p.z), K.accent); g.hline(1, K.muted, "慢慢推时的幅度"); if (r <= 3) { g.vline(r, K.hot); g.dot(r, Math.min(A, top), K.hot, 6); }
    const rows = [["频率比", r.toFixed(2)], ["振幅放大", A.toFixed(2) + " 倍"], ["共振峰的高度", (1 / (2 * p.z)).toFixed(1) + " 倍"]];
    if (A > 10) return out(rows, "bad", "共振：振幅被放大 " + A.toFixed(0) + " 倍。真实结构在这样的振动下会疲劳甚至损坏，所以队伍过桥要便步走，机器的转速要避开固有频率。");
    if (A > 2) return out(rows, "warn", "接近共振：振幅明显放大。加大阻尼或错开频率都能降下来。");
    return out(rows, "ok", r > 1.5 ? "驱动频率远高于固有频率：振子来不及响应，振幅反而很小。这就是隔振垫、减震弹簧的原理。" : "远离共振：振幅和慢慢推时差不多。"); } });

LABS.push({ id: "rocket", name: "多级火箭", field: "力学",
  about: "设计一枚火箭，看它能不能把载荷送进近地轨道（算上重力和空气造成的损失，大约需要 9.4 km/s 的速度增量）。试试单级为什么几乎做不到。",
  laws: ["火箭方程（齐奥尔科夫斯基公式）", "多级火箭的总速度增量", "火箭的推力与比冲"],
  params: [["isp", "比冲", 200, 470, 1, 311, "秒"], ["n", "级数", 1, 4, 1, 2, "级"], ["s", "每级空壳占该级的比例", 4, 20, 0.5, 6, "%"], ["frac", "有效载荷占起飞质量", 0.5, 10, 0.1, 2, "%"]],
  scenes: [["煤油液氧，单级", { isp: 311, n: 1, s: 6, frac: 2 }], ["煤油液氧，两级", { isp: 311, n: 2, s: 6, frac: 2 }], ["氢氧，两级", { isp: 450, n: 2, s: 11, frac: 4 }], ["固体燃料，三级", { isp: 270, n: 3, s: 10, frac: 1 }], ["结构太重", { isp: 311, n: 2, s: 20, frac: 3 }]],
  tasks: [["用单级火箭入轨（提示：比冲要高、结构要轻、载荷要少）", p => p.n === 1 && LABMATH.stages(p.isp, 1, p.s / 100, p.frac / 100).dv >= 9400], ["让有效载荷占到 4% 以上还能入轨", p => p.frac >= 4 && LABMATH.stages(p.isp, p.n, p.s / 100, p.frac / 100).dv >= 9400], ["只用比冲 280 秒以下的发动机入轨", p => p.isp <= 280 && LABMATH.stages(p.isp, p.n, p.s / 100, p.frac / 100).dv >= 9400]],
  draw(c, W, H, p, t, K) { const r = LABMATH.stages(p.isp, p.n, p.s / 100, p.frac / 100), dv = r.dv / 1000, ok = dv >= 9.4, bw = Math.min(70, W * 0.16), x = W * 0.2 - bw / 2, hTot = H - 60; let y = H - 24, m = 1;
    for (let i = 0; i < p.n; i++) { const st = m * (1 - r.lam), h = Math.max(6, hTot * 0.9 * st), dry = h * p.s / 100; box(c, x, y - h, bw, h, 4, K.soft, K.accent); box(c, x, y - dry, bw, dry, 2, K.muted); txt(c, "第 " + (i + 1) + " 级 " + (st * 100).toFixed(1) + "%", x + bw + 8, y - h / 2 + 4, K.ink, "left", 12); y -= h; m *= r.lam; }
    c.fillStyle = K.hot; c.beginPath(); c.moveTo(x + bw / 2, y - 26); c.lineTo(x + bw * 0.2, y); c.lineTo(x + bw * 0.8, y); c.fill(); txt(c, "载荷 " + p.frac + "%", x + bw + 8, y - 8, K.hot, "left", 12);
    const bx = W * 0.62, bwid = Math.min(60, W * 0.14), top = 14, scale = (H - 50) / 14; box(c, bx, H - 24 - dv * scale, bwid, dv * scale, 4, ok ? K.good : K.bad); seg(c, bx - 20, H - 24 - 9.4 * scale, bx + bwid + 20, H - 24 - 9.4 * scale, K.ink, 1.5, [5, 4]); txt(c, "入轨需要 9.4", bx + bwid + 24, H - 24 - 9.4 * scale + 4, K.ink, "left", 12); txt(c, dv.toFixed(2) + " km/s", bx + bwid / 2, H - 30 - dv * scale, K.ink, "center", 13);
    const rows = [["总速度增量", dv.toFixed(2) + " km/s"], ["每一级点火时 ÷ 烧完时的质量", r.ratio.toFixed(2)], ["燃料占起飞质量", ((1 - p.frac / 100) * (1 - p.s / 100) * 100).toFixed(1) + " %"]];
    return ok ? out(rows, "ok", "能入轨，还富余 " + (dv - 9.4).toFixed(2) + " km/s。" + (p.n > 1 ? "每烧完一级就扔掉空壳，后面的级不用再推这些死重，这就是分级的意义。" : "")) :
      out(rows, "bad", "到不了轨道：还差 " + (9.4 - dv).toFixed(2) + " km/s，载荷会落回地面。" + (p.n === 1 ? "单级火箭必须带着整个空壳一直加速，所以几乎做不到；加一级试试。" : "可以加级数、减轻结构、减少载荷，或换比冲更高的燃料。")); } });

LABS.push({ id: "lift", name: "机翼与升力", field: "流体与材料",
  about: "飞机能飞，是因为机翼把空气向下压，空气把机翼向上托。改变速度、翼面积、迎角和高度，让升力撑住重量；迎角太大就会失速。可以上下拖动来改变迎角。",
  laws: ["失速", "升力公式", "伯努利方程", "空气阻力公式"],
  params: [["v", "飞行速度", 10, 300, 1, 62, "m/s"], ["S", "机翼面积", 5, 500, 0.5, 16, "m²"], ["aoa", "迎角", -2, 25, 0.5, 4, "度"], ["m", "飞机质量", 0.5, 400, 0.5, 1, "吨"], ["h", "飞行高度", 0, 12, 0.5, 0, "km"]],
  scenes: [["小型飞机巡航", { v: 62, S: 16, aoa: 2, m: 1, h: 2 }], ["客机起飞", { v: 85, S: 122.5, aoa: 10, m: 70, h: 0 }], ["客机高空巡航", { v: 230, S: 122.5, aoa: 4, m: 70, h: 11 }], ["速度不够", { v: 45, S: 122.5, aoa: 10, m: 70, h: 0 }], ["拉杆过猛：失速", { v: 60, S: 122.5, aoa: 19, m: 70, h: 0 }]],
  tasks: [["让 60 吨以上的客机在 11 公里高空平飞（不失速）", p => p.m >= 60 && p.h >= 11 && p.aoa <= 15 && LABMATH.lift(1.225 * Math.exp(-p.h / 8.5), p.v, p.S, LABMATH.cl(p.aoa)) >= p.m * 9810], ["亲手制造一次失速", p => p.aoa > 15], ["用不超过 30 m/s 的速度让 1 吨的飞机飞起来", p => p.v <= 30 && p.m >= 1 && p.aoa <= 15 && LABMATH.lift(1.225 * Math.exp(-p.h / 8.5), p.v, p.S, LABMATH.cl(p.aoa)) >= p.m * 9810]],
  drag(x, y, W, H, p) { p.aoa = Math.round(clampv((H / 2 - y) / (H / 2) * 30, -2, 25) * 2) / 2; },
  draw(c, W, H, p, t, K) { const rho = 1.225 * Math.exp(-p.h / 8.5), cl = LABMATH.cl(p.aoa), L = LABMATH.lift(rho, p.v, p.S, cl), Wt = p.m * 9810, stall = p.aoa > 15, cx = W / 2, cy = H / 2, a = -LABMATH.rad(p.aoa), len = Math.min(W * 0.36, 190);
    for (let i = -3; i <= 3; i++) { const y0 = cy + i * 24; c.strokeStyle = K.line; c.lineWidth = 1.5; c.beginPath(); c.moveTo(10, y0); for (let x = 10; x <= W - 10; x += 8) { const d = (x - cx) / len, near = Math.exp(-d * d * 2) * Math.exp(-Math.abs(i) / 2.5); c.lineTo(x, y0 - (i <= 0 ? 1 : 0.4) * near * 14 + (x > cx ? (x - cx) / len * Math.sin(-a) * 22 * Math.exp(-Math.abs(i) / 3) : 0) + (stall && i < 0 && x > cx ? Math.sin(x / 9 + i) * 7 * Math.min(1, (x - cx) / 60) : 0)); } c.stroke(); }
    c.save(); c.translate(cx, cy); c.rotate(a); c.fillStyle = stall ? K.bad : K.accent; c.beginPath(); c.moveTo(-len / 2, 0); c.bezierCurveTo(-len / 2, -len * 0.16, len * 0.1, -len * 0.12, len / 2, 0); c.bezierCurveTo(len * 0.1, len * 0.03, -len / 2, len * 0.05, -len / 2, 0); c.fill(); c.restore();
    const sc = (H / 2 - 30) / Math.max(L, Wt, 1); arrow(c, K.blue, cx, cy - 8, cx, cy - 8 - L * sc, 4); txt(c, "升力", cx + 8, cy - 8 - L * sc + 12, K.blue); arrow(c, K.hot, cx, cy + 8, cx, cy + 8 + Wt * sc, 4); txt(c, "重力", cx + 8, cy + 8 + Wt * sc - 4, K.hot);
    const rows = [["升力", num(L / 1000) + " kN"], ["重力", num(Wt / 1000) + " kN"], ["升力系数", cl.toFixed(2)], ["空气密度", rho.toFixed(3) + " kg/m³"]];
    if (stall) return out(rows, "bad", "失速：迎角超过约 15 度，气流不再贴着机翼上表面流动，升力骤降、阻力猛增。改出的办法是推杆减小迎角、加速，而不是继续拉杆。");
    if (p.v > 250) return out(rows, "warn", "速度已接近或超过声速（约 300 m/s）：空气被压缩，机翼前方出现激波，这里用的低速升力公式不再成立，真实的升力和阻力要用另一套理论计算。超音速飞机的机翼因此又薄又尖。");
    if (L < Wt) return out(rows, "warn", "升力不够（只有重力的 " + (L / Wt * 100).toFixed(0) + "%），飞机会下沉或离不开跑道。可以加速、增大迎角、换更大的机翼；高空空气稀薄，同样的速度升力更小。");
    return out(rows, "ok", "升力够用。平飞时升力正好等于重力，多出来的部分会让飞机爬升。升力与速度的平方成正比，所以速度最管用。"); } });

LABS.push({ id: "beam", name: "梁的弯曲与断裂", field: "流体与材料",
  about: "一根两端架起的梁，中间压一个重物。改变跨度、截面和材料，看它弯多少、会不会断。重点体会：把同一块板立起来放，会硬很多。",
  laws: ["梁的挠度", "梁的弯曲应力", "应力应变关系（材料的胡克定律）", "应力集中"],
  params: [["F", "中间的压力", 100, 30000, 100, 800, "N"], ["L", "跨度", 0.5, 6, 0.1, 3, "m"], ["b", "截面宽", 10, 300, 5, 200, "mm"], ["h", "截面高", 10, 300, 5, 40, "mm"], ["mat", "材料", ["钢", "铝合金", "松木", "碳纤维复合材料"], 2]],
  scenes: [["人站在木板上", { F: 800, L: 3, b: 200, h: 40, mat: 2 }], ["同一块板立起来", { F: 800, L: 3, b: 40, h: 200, mat: 2 }], ["钢梁吊重物", { F: 20000, L: 4, b: 80, h: 160, mat: 0 }], ["太细的铝杆", { F: 2000, L: 2, b: 20, h: 20, mat: 1 }]],
  tasks: [["把梁压断", p => { const M = LABS.find(l => l.id === "beam").mats[p.mat]; return LABMATH.beam(p.F, p.L, p.b / 1000, p.h / 1000, M[0]).stress > M[1]; }],
    ["用松木、跨度 3 米以上，承受 5000 N 而不断", p => p.mat === 2 && p.L >= 3 && p.F >= 5000 && LABMATH.beam(p.F, p.L, p.b / 1000, p.h / 1000, 10e9).stress < 40e6],
    ["截面积不超过 8000 平方毫米，让 3 米跨度、800 N 下的下弯小于 5 毫米", p => p.b * p.h <= 8000 && p.L >= 3 && p.F >= 800 && LABMATH.beam(p.F, p.L, p.b / 1000, p.h / 1000, LABS.find(l => l.id === "beam").mats[p.mat][0]).defl < 0.005]],
  mats: [[200e9, 250e6], [69e9, 270e6], [10e9, 40e6], [100e9, 600e6]],
  draw(c, W, H, p, t, K) { const [E, strength] = this.mats[p.mat], r = LABMATH.beam(p.F, p.L, p.b / 1000, p.h / 1000, E), broken = r.stress > strength, soft = r.defl > p.L / 250, x1 = 50, x2 = W - 130, y0 = H * 0.42, sag = broken ? 60 : clampv(r.defl / p.L * 900, 1, 46), th = clampv(p.h / 10, 4, 26);
    for (const x of [x1, x2]) { c.fillStyle = K.muted; c.beginPath(); c.moveTo(x, y0 + th / 2); c.lineTo(x - 14, y0 + th / 2 + 26); c.lineTo(x + 14, y0 + th / 2 + 26); c.fill(); }
    c.strokeStyle = broken ? K.bad : K.accent; c.lineWidth = th; c.lineCap = "butt"; c.beginPath(); const mx = (x1 + x2) / 2;
    if (broken) { c.moveTo(x1 - 10, y0); c.lineTo(mx - 6, y0 + sag); c.moveTo(mx + 6, y0 + sag + 8); c.lineTo(x2 + 10, y0); } else { c.moveTo(x1 - 10, y0); c.quadraticCurveTo(mx, y0 + sag * 2, x2 + 10, y0); } c.stroke(); c.lineWidth = 1;
    arrow(c, K.hot, mx, y0 - 60, mx, y0 - th / 2 - 2 + (broken ? 0 : sag), 4); txt(c, num(p.F) + " N", mx + 10, y0 - 46, K.hot);
    const sx = W - 62, sc = 80 / 300; txt(c, "截面", sx, 22, K.muted, "center", 12); const zs = Math.min(1, 300 / Math.max(p.b, p.h)), zb = p.b * sc * zs, zh = p.h * sc * zs; box(c, sx - zb / 2, 30 + (80 - zh) / 2 + 10, zb, zh, 2, K.soft, K.ink);
    const rows = [["中点下弯", (r.defl * 1000).toFixed(r.defl < 0.01 ? 2 : 1) + " mm"], ["最大应力", (r.stress / 1e6).toFixed(1) + " MPa"], ["材料能承受", (strength / 1e6).toFixed(0) + " MPa"], ["安全系数", (strength / r.stress).toFixed(2)]];
    if (broken) return out(rows, "bad", "断了：梁中间下缘受到的拉应力超过了材料的强度。" + (p.mat === 2 ? "木材会直接折断" : "金属会先发生永久弯曲") + "。把截面加高最有效，因为强度与高度的平方成正比。");
    if (soft) return out(rows, "warn", "没断，但太软：下弯超过了跨度的 1/250，走上去会明显晃动，建筑规范一般不允许。刚度与截面高度的三次方成正比：高度加倍，下弯只剩八分之一。");
    return out(rows, strength / r.stress < 1.5 ? "warn" : "ok", strength / r.stress < 1.5 ? "能撑住，但安全系数不到 1.5。实际设计要留余量，因为材料有缺陷、载荷会有冲击。" : "安全。工程上通常要求安全系数在 1.5 到 3 以上。"); } });

LABS.push({ id: "gas", name: "气体与活塞", field: "热学", animated: true,
  about: "一个带活塞的气缸。左右拖动活塞压缩或放开气体，再改变温度，看压强怎样变。压强来自无数分子对器壁的撞击。",
  laws: ["理想气体状态方程", "道尔顿分压定律", "比热容公式"],
  params: [["n", "气体的量", 0.2, 5, 0.1, 1, "mol"], ["T", "温度", 100, 1000, 5, 300, "K"], ["V", "体积", 2, 50, 0.5, 24.5, "L", [2, 50]]],
  scenes: [["室温下的 1 摩尔气体", { n: 1, T: 298, V: 24.5 }], ["压缩到五分之一", { n: 1, T: 298, V: 5 }], ["加热到 600 K", { n: 1, T: 600, V: 24.5 }], ["打气筒打满的轮胎", { n: 3, T: 300, V: 10 }], ["液氮温度 100 K", { n: 1, T: 100, V: 24.5 }]],
  tasks: [["温度保持在 500 K 以上，让压强回到大约 1 个大气压（95 到 107 kPa）", p => { const P = LABMATH.gasP(p.n, p.T, p.V / 1000) / 1000; return p.T >= 500 && P >= 95 && P <= 107; }], ["把容器压爆（超过 1000 kPa）", p => LABMATH.gasP(p.n, p.T, p.V / 1000) > 1e6], ["只靠降温，把压强降到 50 kPa 以下（体积不小于 20 升）", p => p.V >= 20 && p.n >= 1 && LABMATH.gasP(p.n, p.T, p.V / 1000) < 5e4]],
  drag(x, y, W, H, p) { p.V = Math.round(clampv((x - 30) / (W - 80) * 50, 2, 50) * 2) / 2; },
  draw(c, W, H, p, t, K) { const P = LABMATH.gasP(p.n, p.T, p.V / 1000), kPa = P / 1000, boom = kPa > 1000, x0 = 30, y0 = 40, ch = H - 90, full = W - 80, w = full * p.V / 50, vr = Math.sqrt(3 * 8.314 * p.T / 0.028);
    box(c, x0, y0, full, ch, 6, null, K.line); box(c, x0, y0, w, ch, 6, boom ? "rgba(214,69,65,.15)" : K.soft, boom ? K.bad : K.accent);
    const N = Math.round(clampv(p.n * 24, 6, 120)), rnd = LABMATH.rng(7), sp = Math.sqrt(p.T / 300) * 0.5; for (let i = 0; i < N; i++) { const a = rnd() * 2, b = rnd() * 2, va = 0.4 + rnd(), vb = 0.4 + rnd(); dot(c, x0 + 5 + (w - 10) * tri(a + t * sp * va * 40 / Math.max(w, 30)), y0 + 5 + (ch - 10) * tri(b + t * sp * vb * 0.4), 3, K.hot); }
    box(c, x0 + w, y0 - 6, 12, ch + 12, 3, K.ink); seg(c, x0 + w + 12, y0 + ch / 2, x0 + w + 44, y0 + ch / 2, K.ink, 5); txt(c, "← 拖动活塞 →", x0 + full / 2, y0 + ch + 30, K.muted, "center", 12);
    txt(c, num(kPa) + " kPa", x0 + 8, y0 - 12, boom ? K.bad : K.ink, "left", 15);
    const rows = [["压强", num(kPa) + " kPa（" + (kPa / 101.325).toFixed(2) + " 个大气压）"], ["压强 × 体积", num(P * p.V / 1000) + " J"], ["分子的平均速度（氮气）", vr.toFixed(0) + " m/s"]];
    if (boom) return out(rows, "bad", "超压：超过了这个容器能承受的 1000 kPa，现实中它会爆裂。高压气瓶不能暴晒、不能靠近火源，就是因为温度升高压强跟着升高。");
    if (p.T > 3000) return out(rows, "warn", "温度超过 3000 K：分子开始分解成原子、进而电离成等离子体，粒子数变了，理想气体公式不再适用。");
    if (p.T < 130) return out(rows, "warn", "温度很低：真实的空气在约 80 K 就会变成液体，理想气体公式在接近液化时不再准确。");
    return out(rows, "ok", "压强 = 气体的量 × 常数 × 温度 ÷ 体积。体积减半，分子撞壁的次数加倍，压强加倍；升温让分子更快，撞得更猛。"); } });

LABS.push({ id: "engine", name: "热机的效率上限", field: "热学",
  about: "任何把热变成功的机器（汽油机、蒸汽轮机、电厂）效率都有一个越不过去的上限，只由高温和低温两端的温度决定。",
  laws: ["卡诺效率", "热力学第二定律", "热力学第一定律"],
  params: [["th", "高温端", 30, 2500, 5, 565, "°C", [-273, 30000]], ["tc", "低温端", -50, 300, 5, 30, "°C", [-273, 3000]]],
  scenes: [["蒸汽电厂", { th: 565, tc: 30 }], ["汽油发动机", { th: 2200, tc: 30 }], ["地热发电", { th: 150, tc: 30 }], ["海洋温差发电", { th: 25, tc: 5 }], ["没有温差", { th: 30, tc: 30 }]],
  tasks: [["让效率上限超过 85%", p => p.th > p.tc && 1 - (p.tc + 273.15) / (p.th + 273.15) > 0.85], ["看看海洋温差发电（热端 25 度、冷端 5 度）的上限有多低", p => p.th === 25 && p.tc === 5]],
  draw(c, W, H, p, t, K) { const Th = p.th + 273.15, Tc = p.tc + 273.15, eta = 1 - Tc / Th, okk = Th > Tc, cx = W / 2, bw = Math.min(260, W * 0.5), e = clampv(eta, 0, 1);
    box(c, cx - bw / 2, 16, bw, 44, 8, K.hot); txt(c, "高温热源 " + p.th + " °C", cx, 44, "#fff", "center"); box(c, cx - bw / 2, H - 60, bw, 44, 8, K.blue); txt(c, "低温热源 " + p.tc + " °C", cx, H - 32, "#fff", "center");
    const my = H / 2; dot(c, cx, my, 30, K.soft); txt(c, "热机", cx, my + 5, K.ink, "center"); seg(c, cx, 60, cx, my - 30, K.hot, 22); if (okk) { seg(c, cx, my + 30, cx, H - 60, K.blue, Math.max(2, 22 * (1 - e))); seg(c, cx + 30, my, cx + bw / 2 + 30, my, K.good, Math.max(2, 22 * e)); txt(c, "功 " + (e * 100).toFixed(0), cx + bw / 2 + 36, my + 5, K.good); }
    txt(c, "吸热 100", cx + 18, (60 + my - 30) / 2 + 4, K.ink, "left", 12); if (okk) txt(c, "排热 " + ((1 - e) * 100).toFixed(0), cx + 18, (my + 30 + H - 60) / 2 + 4, K.ink, "left", 12);
    const rows = [["效率上限", okk ? (eta * 100).toFixed(1) + " %" : "0"], ["每吸收 100 焦的热，最多做功", okk ? (eta * 100).toFixed(1) + " J" : "0"], ["必须排掉的废热至少", okk ? ((1 - eta) * 100).toFixed(1) + " J" : "—"]];
    if (!okk) return out(rows, "bad", "没有温差就不能做功：热只会自己从高温流向低温，热机正是在这个流动的半路上截取一部分变成功。海水里有巨大的热量，却不能直接拿来开船，就是这个原因。");
    return out(rows, eta < 0.15 ? "warn" : "ok", "这是理论上限，真实机器还要打折：汽油机实际约 30% 到 40%，大型电厂约 40% 到 60%。想提高效率，只有提高高温端或降低低温端。" + (eta < 0.15 ? "温差太小，上限本身就很低。" : "")); } });

LABS.push({ id: "planets", name: "在别的星球上", field: "地球与天文",
  about: "同一个人站到不同的天体上：体重变成多少、能跳多高、要多快才能飞离这个天体。数值都由天体的质量和半径算出来。",
  laws: ["万有引力定律", "宇宙速度", "标准重力加速度与标准大气压"],
  params: [["body", "天体", ["月球", "水星", "金星", "地球", "火星", "木星", "土星", "天王星", "海王星", "冥王星"], 3], ["m", "人的质量", 30, 120, 1, 60, "kg"], ["jump", "在地球上能跳的高度", 0.2, 1.2, 0.05, 0.5, "m"]],
  tasks: [["找出表面重力和地球最接近的另一个天体", p => p.body === 6], ["找一个能让你跳过 2 米高的地方", p => p.jump * 9.82 / LABMATH.body(...LABS.find(l => l.id === "planets").data[p.body]).g > 2 && p.jump <= 0.6], ["找出逃逸速度最大的天体", p => p.body === 5]],
  data: [[7.342e22, 1.7374e6], [3.301e23, 2.4397e6], [4.867e24, 6.0518e6], [5.972e24, 6.371e6], [6.417e23, 3.3895e6], [1.898e27, 6.9911e7], [5.683e26, 5.8232e7], [8.681e25, 2.5362e7], [1.024e26, 2.4622e7], [1.303e22, 1.1883e6]],
  draw(c, W, H, p, t, K) { const names = this.params[0][2], all = this.data.map(d => LABMATH.body(d[0], d[1])), r = all[p.body], ge = all[3].g, n = all.length, bw = (W - 60) / n, top = 26, base = H - 40, sc = (base - top) / 26;
    all.forEach((b, i) => { const x = 40 + i * bw, h = b.g * sc; box(c, x + bw * 0.15, base - h, bw * 0.7, h, 4, i === p.body ? K.accent : K.soft, i === p.body ? null : K.line); txt(c, names[i], x + bw / 2, base + 16, i === p.body ? K.accent : K.muted, "center", W < 500 ? 10 : 12); txt(c, b.g.toFixed(1), x + bw / 2, base - h - 5, K.ink, "center", 11); });
    txt(c, "表面重力加速度 (m/s²)", 40, 14, K.muted, "left", 12); seg(c, 40, base - ge * sc, W - 20, base - ge * sc, K.hot, 1, [4, 4]);
    const rows = [["表面重力", r.g.toFixed(2) + " m/s²（地球的 " + (r.g / ge).toFixed(2) + " 倍）"], ["体重", (p.m * r.g).toFixed(0) + " N，相当于地球上 " + (p.m * r.g / ge).toFixed(1) + " kg 的感觉"], ["能跳", (p.jump * ge / r.g).toFixed(2) + " m"], ["环绕 / 逃逸速度", (r.v1 / 1000).toFixed(2) + " / " + (r.v2 / 1000).toFixed(2) + " km/s"]];
    if (p.body >= 5 && p.body <= 8) return out(rows, "warn", names[p.body] + "是气态或冰态巨行星，没有可以站立的固体表面，这里的数值是在它云层顶部的高度算的。");
    return out(rows, "ok", "重力 = 引力常数 × 天体质量 ÷ 半径的平方。质量大不一定重力大：土星的质量是地球的 95 倍，但半径也大得多，云顶重力和地球差不多。"); } });
