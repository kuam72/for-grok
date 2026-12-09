/* Virtual lab in three dimensions, part a: 3D models for the rocket, the heat engine, the planets, the circuits
   (series/parallel, RC, LED, MOSFET), sampling, beats, radioactive decay, the photoelectric effect, relativity and
   the user's own formula. Each model is built from the experiment's own values with the same formulas as its flat
   drawing in lab_1.js, lab_2.js and lab_3.js, and only reads those values. Loaded after lab3d.js (LAB3D, L3fmt). */
const L3a_cl = (v, lo, hi) => Math.max(lo, Math.min(hi, v));
/* L3fmt, but very large or very small numbers as powers of ten so a label stays short */
const L3a_num = v => !isFinite(v) || Math.abs(v) < 1e-9 ? L3fmt(isFinite(v) ? 0 : v) : Math.abs(v) >= 1e7 || Math.abs(v) < 1e-3 ? v.toExponential(2) : L3fmt(v);
/* length of a polyline, and the point at arc length s along it */
function L3a_len(pts) { let L = 0; for (let i = 1; i < pts.length; i++) L += Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1], pts[i][2] - pts[i - 1][2]); return L; }
function L3a_at(pts, s) { for (let i = 1; i < pts.length; i++) { const a = pts[i - 1], b = pts[i], l = Math.hypot(b[0] - a[0], b[1] - a[1], b[2] - a[2]); if (s <= l || i === pts.length - 1) { const f = l > 0 ? L3a_cl(s / l, 0, 1) : 0; return [a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f, a[2] + (b[2] - a[2]) * f]; } s -= l; } return pts[0]; }
/* charges flowing along a wire: balls `gap` apart, moved along by `shift` */
function L3a_flow(S, pts, gap, shift, r, c, o) { const L = L3a_len(pts); if (!(L > 0) || !isFinite(shift)) return; for (let s = ((shift % gap) + gap) % gap; s < L; s += gap) S.ball(L3a_at(pts, s), r, c, o); }
/* a small light bulb standing at q; watts as in the flat drawing's bulb() */
function L3a_bulb(S, q, watts) { const glow = L3a_cl(watts / 6, 0, 2.5), on = glow > 0.02;
  S.rod([q[0], q[1], q[2]], [q[0], q[1] + 0.25, q[2]], 0.12, "steel"); S.ball([q[0], q[1] + 0.5, q[2]], 0.26, on ? [1, 0.86, 0.45] : "glass", { a: on ? 0.55 : 0.25, glow: on ? 0.6 : 0 });
  S.ball([q[0], q[1] + 0.5, q[2]], 0.05 + 0.03 * Math.min(1, glow), on ? "gold" : "dim", { glow: on ? 1 : 0 });
  if (on) S.ball([q[0], q[1] + 0.5, q[2]], 0.3 + 0.16 * glow, "gold", { a: L3a_cl(glow * 0.18, 0.05, 0.4), glow: 1 }); }
/* resistor colour bands for a value in ohms (two digits and a multiplier, then gold) */
const L3a_BANDS = [[0.08, 0.08, 0.08], [0.5, 0.3, 0.15], [0.9, 0.2, 0.2], [1, 0.55, 0.15], [1, 0.9, 0.2], [0.3, 0.75, 0.3], [0.3, 0.45, 1], [0.65, 0.4, 0.9], [0.6, 0.6, 0.6], [0.95, 0.95, 0.95]];
function L3a_bands(R) { let e = Math.floor(Math.log10(Math.max(1, R))) - 1, d = Math.round(R / Math.pow(10, e)); if (d >= 100) { d = 10; e++; }
  return [L3a_BANDS[Math.floor(d / 10) % 10], L3a_BANDS[d % 10], e < 0 ? LAB3D_COL.gold : L3a_BANDS[Math.min(9, e)], LAB3D_COL.gold]; }
/* a resistor lying along x from a to b (same y and z) */
function L3a_resistor(S, a, b, R, hot) { S.rod(a, b, 0.1, hot ? "hot" : "wood", { glow: hot ? 0.5 : 0 }); const bs = L3a_bands(R);
  bs.forEach((c, i) => { const f = [0.2, 0.33, 0.46, 0.8][i], x = a[0] + (b[0] - a[0]) * f; S.rod([x - 0.03, a[1], a[2]], [x + 0.03, a[1], a[2]], 0.106, c); }); }

/* the reader for a typed formula, copied from LABMATH.expr in lab_3.js (the glasses page loads only lab.js and lab3d*.js);
   gives { vars, fn(env) } and throws an Error with a message for the user */
function L3a_expr(src) {
  const FN = { sin: Math.sin, cos: Math.cos, tan: Math.tan, asin: Math.asin, acos: Math.acos, atan: Math.atan, sqrt: Math.sqrt, abs: Math.abs, exp: Math.exp, ln: Math.log, log: Math.log10, floor: Math.floor }, CONST = { pi: Math.PI, e: Math.E };
  const s = String(src).replace(/（/g, "(").replace(/）/g, ")").replace(/[＋]/g, "+").replace(/[－—–−]/g, "-").replace(/[×＊·]/g, "*").replace(/[÷／]/g, "/").replace(/π/g, "pi").replace(/²/g, "^2").replace(/³/g, "^3").replace(/√/g, "sqrt").replace(/，/g, ",");
  if (!s.trim()) throw new Error("还没有输入公式。"); const names = Object.keys(FN).concat(Object.keys(CONST)).sort((a, b) => b.length - a.length), toks = [], vars = new Set(); let i = 0;
  while (i < s.length) { const ch = s[i]; if (/\s/.test(ch)) { i++; continue; } const rest = s.slice(i), m = /^(\d+\.?\d*|\.\d+)(?:[eE][+-]?\d+)?/.exec(rest);
    if (m) { toks.push(["n", parseFloat(m[0])]); i += m[0].length; continue; }
    if (/[A-Za-z]/.test(ch)) { const low = rest.toLowerCase(), nm = names.find(n => low.startsWith(n) && (n.length > 1 || !/^[a-z]/i.test(rest[1] || "") || n !== "e" || true) && (n !== "e" || !/^e[a-z(]/i.test(rest) || /^e[\^*+\-/) ]/i.test(rest)));
      if (nm && nm in FN) { toks.push(["f", nm]); i += nm.length; continue; } if (nm) { toks.push(["n", CONST[nm]]); i += nm.length; continue; } toks.push(["v", ch]); vars.add(ch); i++; continue; }
    if ("+-*/^(),".includes(ch)) { toks.push([ch]); i++; continue; } throw new Error("不认识的符号“" + ch + "”。可以用数字、字母、+ - * / ^ 和括号，以及 sin、cos、sqrt、ln、exp 等函数。"); }
  let k = 0; const peek = () => toks[k] || [], starts = t => t[0] === "n" || t[0] === "v" || t[0] === "f" || t[0] === "(";
  const atom = () => { const t = toks[k++]; if (!t) throw new Error("公式没有写完。");
    if (t[0] === "n") { const v = t[1]; return () => v; } if (t[0] === "v") { const n = t[1]; return e => e[n]; }
    if (t[0] === "f") { if (peek()[0] !== "(") throw new Error(t[1] + " 后面要跟括号，例如 " + t[1] + "(x)。"); k++; const a = sum(); if ((toks[k++] || [])[0] !== ")") throw new Error("括号没有配对。"); const f = FN[t[1]]; return e => f(a(e)); }
    if (t[0] === "(") { const a = sum(); if ((toks[k++] || [])[0] !== ")") throw new Error("括号没有配对。"); return a; }
    throw new Error("这里的“" + t[0] + "”位置不对。"); };
  const unary = () => { if (peek()[0] === "-") { k++; const a = unary(); return e => -a(e); } if (peek()[0] === "+") { k++; return unary(); } return power(); };
  const power = () => { const a = atom(); if (peek()[0] === "^") { k++; const b = unary(); return e => Math.pow(a(e), b(e)); } return a; };
  const term = () => { let a = unary(); for (;;) { const t = peek(); if (t[0] === "*") { k++; const b = unary(), l = a; a = e => l(e) * b(e); } else if (t[0] === "/") { k++; const b = unary(), l = a; a = e => l(e) / b(e); } else if (starts(t)) { const b = power(), l = a; a = e => l(e) * b(e); } else return a; } };
  const sum = () => { let a = term(); for (;;) { const t = peek(); if (t[0] === "+") { k++; const b = term(), l = a; a = e => l(e) + b(e); } else if (t[0] === "-") { k++; const b = term(), l = a; a = e => l(e) - b(e); } else return a; } };
  const fn = sum(); if (k < toks.length) throw new Error(toks[k][0] === ")" ? "多了一个右括号。" : "公式在“" + (toks[k][1] !== undefined ? toks[k][1] : toks[k][0]) + "”附近看不懂。");
  return { vars: [...vars].sort(), fn }; }
/* the planets experiment's table (lab_1.js): mass in kg and radius in m, and the names */
const L3a_BODIES = [[7.342e22, 1.7374e6], [3.301e23, 2.4397e6], [4.867e24, 6.0518e6], [5.972e24, 6.371e6], [6.417e23, 3.3895e6], [1.898e27, 6.9911e7], [5.683e26, 5.8232e7], [8.681e25, 2.5362e7], [1.024e26, 2.4622e7], [1.303e22, 1.1883e6]];
const L3a_BODY_NAMES = ["月球", "水星", "金星", "地球", "火星", "木星", "土星", "天王星", "海王星", "冥王星"];

/* ---- 多级火箭: the stages stacked by their share of the lift-off mass; each burns its fuel in turn and the speed bar grows ---- */
LAB3D.rocket = { cam: { d: 11, yaw: 0.5, pitch: 0.16 }, build(p, t, S, M) {
  const r = M.stages(p.isp, p.n, p.s / 100, p.frac / 100), dv = r.dv / 1000, ok = dv >= 9.4, n = L3a_cl(Math.round(p.n), 1, 6), x = -1.4, R = 0.4;
  const per = 1.8, cyc = 0.8 + n * per + 2, u = t % cyc, k = u < 0.8 ? -1 : Math.min(n, Math.floor((u - 0.8) / per)), q = k >= 0 && k < n ? (u - 0.8 - k * per) / per : 0;
  S.grid(4, 0.5, 0); S.rod([x - 0.85, 0, -0.3], [x - 0.85, 4.6, -0.3], 0.05, "steel", { a: 0.45 });
  let y = 0.95, m = 1;
  for (let i = 0; i < n; i++) { const st = m * (1 - r.lam), h = Math.max(0.14, 3.8 * st), dry = Math.max(0.04, h * p.s / 100), spent = i < k, burning = i === k, col = i % 2 ? "blue" : "mint";
    if (spent) { /* the empty shell is thrown away: it drops and drifts aside, fading */
      const ts = u - (0.8 + (i + 1) * per), dy = Math.min(y + h, 0.6 * ts * ts + 0.3 * ts), dx = -0.5 * ts, a = Math.max(0, 0.75 - ts * 0.35), y0 = y - dy;
      if (a > 0.04) { S.rod([x + dx, y0, 0.3 * ts], [x + dx, y0 + h, 0.3 * ts], R, "steel", { a: a * 0.5 }); S.ring([x + dx, y0 + h, 0.3 * ts], R + 0.01, 0.02, "steel", { a, n: 32 }); S.cone([x + dx, y0 - 0.32, 0.3 * ts], [x + dx, y0 + 0.02, 0.3 * ts], R * 0.55, "steel", { a }); }
      y += h; m *= r.lam; continue; }
    S.cone([x, y - 0.32, 0], [x, y + 0.02, 0], R * 0.55, "steel", { a: 0.9 });
    S.rod([x, y, 0], [x, y + dry, 0], R, "steel", { a: 0.95 });
    const fuel = (h - dry) * (burning ? 1 - q : 1); if (fuel > 0.005) S.rod([x, y + dry, 0], [x, y + dry + fuel, 0], R * 0.93, col, { a: 0.8, glow: burning ? 0.3 : 0.1 });
    S.rod([x, y + dry, 0], [x, y + h, 0], R, "glass", { a: 0.3 }); S.ring([x, y + h, 0], R + 0.01, 0.022, "steel", { a: 0.9, n: 32 }); S.ring([x, y + dry, 0], R + 0.01, 0.018, "steel", { a: 0.7, n: 32 });
    if (burning) { const fl = 0.55 + 0.12 * Math.sin(t * 37) + 0.06 * Math.sin(t * 23); S.cone([x, y - 0.32, 0], [x, y - 0.32 - fl, 0], R * 0.5, "hot", { a: 0.85, glow: 1 }); S.cone([x, y - 0.32, 0], [x, y - 0.32 - fl * 0.6, 0], R * 0.3, "gold", { glow: 1 }); }
    y += h; m *= r.lam; }
  S.cone([x, y, 0], [x, y + 0.7, 0], R, "hot", { glow: 0.15 }); S.label([x, y + 1.05, 0], "载荷 " + L3fmt(p.frac) + "%", "hot");
  /* the speed bar: every stage adds the same share of the speed */
  const xb = 1.5, sc = 4.3 / Math.max(14, dv * 1.08), seg = dv / n * sc;
  S.rod([xb, 0, 0], [xb, dv * sc, 0], 0.34, "glass", { a: 0.1 }); S.edges([xb, dv * sc / 2, 0], [0.34, dv * sc / 2, 0.34], "glass", { a: 0.35 });
  for (let i = 0; i < n; i++) { const fill = k >= n || i < k ? 1 : i === k ? q : 0; if (fill > 0.001) S.rod([xb, i * seg, 0], [xb, (i + fill) * seg, 0], 0.3, i % 2 ? "blue" : "mint", { glow: 0.25 }); }
  S.ring([xb, 9.4 * sc, 0], 0.5, 0.025, "gold", { n: 40 });
  S.label([xb + 0.3, dv * sc + 0.4, 0], "速度增量 " + L3fmt(dv) + " km/s", ok ? "mint" : "bad");
  S.label([xb + 1.3, 9.4 * sc, 0], ok ? "入轨需要 9.4" : "还差 " + L3fmt(9.4 - dv) + " km/s", ok ? "gold" : "bad");
  return { at: [0.1, 2.5, 0] }; } };

/* ---- 热机的效率上限: heat pours down from the hot block through the engine; work turns the flywheel, the rest goes to the cold block ---- */
LAB3D.engine = { cam: { d: 9.5, yaw: 0.55, pitch: 0.2 }, build(p, t, S, M) {
  const Th = p.th + 273.15, Tc = p.tc + 273.15, eta = 1 - Tc / Th, okk = Th > Tc, e = okk ? L3a_cl(eta, 0, 1) : 0, ht = L3a_cl(Th / 2800, 0, 1);
  S.box([0, 4.3, 0], [1.5, 0.28, 0.9], [0.45 + 0.55 * ht, 0.22 + 0.33 * ht, 0.18 + 0.12 * ht], { a: 0.9, glow: 0.2 + 0.4 * ht }); S.edges([0, 4.3, 0], [1.5, 0.28, 0.9], "hot", { a: 0.5 });
  S.box([0, 0.3, 0], [1.5, 0.28, 0.9], "blue", { a: 0.8, glow: 0.15 }); S.edges([0, 0.3, 0], [1.5, 0.28, 0.9], "blue", { a: 0.5 });
  const ang = okk ? t * (0.8 + 6 * e) : 0, yp = 2.3 + 0.25 * Math.cos(ang);
  S.rod([0, 1.75, 0], [0, 2.85, 0], 0.5, "glass", { a: 0.22 }); S.ring([0, 2.85, 0], 0.5, 0.03, "steel", { n: 40 }); S.ring([0, 1.75, 0], 0.5, 0.03, "steel", { n: 40 });
  S.rod([0, yp - 0.08, 0], [0, yp + 0.08, 0], 0.46, "steel");
  /* the three flows: thickness by their share of the heat */
  S.rod([0, 2.85, 0], [0, 4.02, 0], 0.18, "hot", { a: 0.35 });
  if (okk) { S.rod([0, 0.58, 0], [0, 1.75, 0], Math.max(0.03, 0.18 * Math.sqrt(1 - e)), "blue", { a: 0.4 });
    if (e > 0.003) S.rod([0.5, 2.3, 0], [2.3, 2.3, 0], Math.max(0.03, 0.18 * Math.sqrt(e)), "gold", { a: 0.6, glow: 0.3 });
    for (let i = 0; i < 8; i++) S.ball([0, 4.0 - ((t * 0.9 + i / 8) % 1) * 1.15, 0], 0.07, "hot", { glow: 0.7 });
    const nw = Math.round(8 * (1 - e)), nk = Math.round(8 * e);
    for (let i = 0; i < nw; i++) S.ball([0, 1.72 - ((t * 0.9 + i / nw) % 1) * 1.1, 0], 0.06, "blue", { glow: 0.6 });
    for (let i = 0; i < nk; i++) S.ball([0.55 + ((t * 0.9 + i / nk) % 1) * 1.7, 2.3, 0], 0.06, "gold", { glow: 0.7 }); }
  const wx = 2.35, R = 0.75; S.ring([wx, 2.3, 0], R, 0.06, "steel", { axis: "x", n: 48 }); S.ball([wx, 2.3, 0], 0.1, "steel");
  for (let i = 0; i < 4; i++) { const b = ang + i * Math.PI / 2; S.rod([wx, 2.3, 0], [wx, 2.3 + R * Math.sin(b), R * Math.cos(b)], 0.03, "steel"); }
  S.label([-1.0, 4.85, 0], "高温 " + L3fmt(p.th) + " °C", "hot"); S.label([-1.0, -0.2, 0], "低温 " + L3fmt(p.tc) + " °C", "blue");
  S.label([wx, 3.4, 0], okk ? "效率上限 " + L3fmt(eta * 100, 1) + "%" : "没有温差，不能做功", okk ? (eta < 0.15 ? "gold" : "mint") : "bad");
  return { at: [0.5, 2.3, 0] }; } };

/* ---- 在别的星球上: the chosen world with a person jumping on it (real air time, slowed down past 5 s); behind, a tower for each world's gravity ---- */
LAB3D.planets = { cam: { d: 10.5, yaw: 0.4, pitch: 0.2 }, build(p, t, S, M) {
  const names = L3a_BODY_NAMES, all = L3a_BODIES.map(d => M.body(d[0], d[1])), i0 = L3a_cl(Math.round(p.body), 0, all.length - 1) || 0, r = all[i0], ge = all[3].g, jump = p.jump * ge / r.g;
  const cols = [[0.7, 0.7, 0.68], [0.62, 0.55, 0.5], [0.9, 0.78, 0.5], [0.3, 0.55, 0.95], [0.9, 0.45, 0.3], [0.85, 0.68, 0.5], [0.9, 0.8, 0.55], [0.55, 0.85, 0.9], [0.35, 0.5, 0.95], [0.8, 0.7, 0.6]], gas = i0 >= 5 && i0 <= 8;
  const Rg = 1.1, gx = -1.7; S.ball([gx, 0, 0], Rg, cols[i0], { glow: 0.1 });
  if (gas) for (const yy of [-0.65, -0.25, 0.2, 0.6]) S.ring([gx, yy, 0], Math.sqrt(Rg * Rg - yy * yy) + 0.006, 0.035, cols[i0].map(v => v * 0.7), { n: 48 });
  if (i0 === 6) { S.ring([gx, 0, 0], 1.7, 0.08, [0.85, 0.75, 0.5], { a: 0.5, n: 64 }); S.ring([gx, 0, 0], 1.95, 0.05, [0.85, 0.75, 0.5], { a: 0.3, n: 64 }); }
  /* the jump: air time 2*sqrt(2h/g), height drawn at 1.7 m to a person */
  const T = 2 * Math.sqrt(2 * jump / r.g), Td = L3a_cl(T, 0.5, 5), u = t % (Td + 0.9), s = Math.min(1, u / Td), jv = Math.min(jump * 0.45, 1.7), hy = Rg + jv * 4 * s * (1 - s), arm = 0.42 + 0.15 * s * (1 - s) * 4;
  S.rod([gx - 0.09, hy, 0], [gx, hy + 0.32, 0], 0.035, "ink"); S.rod([gx + 0.09, hy, 0], [gx, hy + 0.32, 0], 0.035, "ink"); S.rod([gx, hy + 0.3, 0], [gx, hy + 0.6, 0], 0.08, "mint");
  S.rod([gx - 0.22, hy + arm, 0], [gx + 0.22, hy + arm, 0], 0.03, "ink"); S.ball([gx, hy + 0.71, 0], 0.1, "ink");
  S.rod([gx + 0.55, Rg - 0.05, 0], [gx + 0.55, Rg + jv + 0.05, 0], 0.012, "dim", { a: 0.6 }); S.ring([gx + 0.55, Rg + jv, 0], 0.14, 0.018, "gold", { n: 24 });
  S.label([gx, Rg + jv + 1.0, 0], "能跳 " + L3fmt(jump) + " m", "gold");
  /* gravity towers on an arc behind */
  const base = -1.2, arc = [], TX = j => -0.2 + j * 0.43;
  S.box([1.75, base - 0.04, -0.3], [2.25, 0.04, 0.45], "steel", { a: 0.25 });
  all.forEach((b, j) => { const px = TX(j), pz = -0.3, h = b.g / 26 * 3.2, me = j === i0;
    S.box([px, base + h / 2, pz], [0.14, h / 2, 0.14], me ? "mint" : "steel", { a: me ? 1 : 0.45, glow: me ? 0.3 : 0 });
    S.ball([px, base + h + 0.18, pz], 0.1 + 0.05 * Math.log10(L3a_BODIES[j][1] / 1e6), cols[j], { glow: me ? 0.3 : 0.05 });
    if (me) S.label([Math.min(px, 2.4), Math.max(base + h + 0.6, 1.0), pz], names[j] + " " + L3fmt(b.g) + " m/s²", "mint"); });
  S.path([[TX(0) - 0.2, base + ge / 26 * 3.2, -0.3], [TX(9) + 0.2, base + ge / 26 * 3.2, -0.3]], 0.012, "gold", { a: 0.6 });
  S.label([gx, -Rg - 0.45, 0], gas ? "云顶，没有地面" : "感觉像 " + L3fmt(p.m * r.g / ge, 1) + " kg", gas ? "gold" : "ink");
  return { at: [0.2, 0.6, 0] }; } };

/* ---- 电路：串联与并联: a board with a battery, two bulbs and a fuse; charges flow through each wire at a speed set by its current ---- */
LAB3D.circuit = { cam: { d: 8, yaw: 0.35, pitch: 0.62 }, build(p, t, S, M) {
  const r = M.circuit(p.U, p.R1, p.R2, p.mode, p.r), blown = r.I > 5, par = p.mode === 1, y = 0.1, wc = blown ? "bad" : [0.85, 0.55, 0.3], P1 = blown ? 0 : r.P1, P2 = blown ? 0 : r.P2;
  S.box([0, -0.05, 0], [2.6, 0.05, 1.7], [0.1, 0.32, 0.24], { a: 0.85 }); S.edges([0, -0.05, 0], [2.6, 0.05, 1.7], "mint", { a: 0.3 });
  const Bp = [-2, y, -0.6], B = [-2, y, -1.2], C = [2, y, -1.2], D = [2, y, 1.2], A = [-2, y, 1.2], Bm = [-2, y, 0.6], J1 = [0.4, y, -1.2], J2 = [0.4, y, 1.2];
  const wires = par ? [[[Bp, B, J1], r.I], [[J1, C, D, J2], r.I2], [[J1, J2], r.I1], [[J2, A, Bm], r.I]] : [[[Bp, B, C, D, A, Bm], r.I]];
  for (const [pts] of wires) S.path(pts, 0.035, wc);
  /* battery: + end toward the far side */
  S.rod([-2, 0.3, 0.6], [-2, 0.3, -0.45], 0.26, [0.22, 0.24, 0.3]); S.rod([-2, 0.3, -0.45], [-2, 0.3, -0.6], 0.26, "hot"); S.rod([-2, 0.3, -0.6], [-2, 0.3, -0.68], 0.09, "steel");
  S.label([-2, 0.95, 0], L3fmt(p.U) + " V　电流 " + L3fmt(r.I) + " A", blown ? "bad" : "ink");
  /* fuse on the near wire */
  S.rod([-1.1, y + 0.06, 1.2], [-0.5, y + 0.06, 1.2], 0.1, "glass", { a: 0.3 });
  if (blown) { S.rod([-1.1, y + 0.06, 1.2], [-0.86, y + 0.06, 1.2], 0.015, "bad"); S.rod([-0.74, y + 0.06, 1.2], [-0.5, y + 0.06, 1.2], 0.015, "bad"); S.label([-0.8, 0.75, 1.3], "保险丝熔断", "bad"); }
  else S.rod([-1.1, y + 0.06, 1.2], [-0.5, y + 0.06, 1.2], 0.015, "gold", { glow: 0.4 });
  const q1 = par ? [0.4, y, 0] : [-0.5, y, -1.2], q2 = par ? [2, y, 0] : [0.9, y, -1.2];
  L3a_bulb(S, q1, P1); L3a_bulb(S, q2, P2);
  if (!blown) S.label([(q1[0] + q2[0]) / 2, 1.35, (q1[2] + q2[2]) / 2], "灯1 " + L3fmt(r.P1) + " W　灯2 " + L3fmt(r.P2) + " W", "gold");
  if (!blown) for (const [pts, I] of wires) if (I > 1e-6) L3a_flow(S, pts, 0.32, t * L3a_cl(I * 0.8, 0.12, 2.5), 0.055, "mint", { glow: 0.7 });
  return { at: [0, 0.3, 0] }; } };

/* ---- 电容充放电: a resistor charges a parallel-plate capacitor; charges pile up on the plates while the curve behind is traced ---- */
LAB3D.rc = { cam: { d: 10.5, yaw: 0.3, pitch: 0.3 }, build(p, t, S, M) {
  const tau = p.R * 1e3 * p.C * 1e-6, over = p.U > 16, dis = p.dir === 1, x = Math.min(5, t % 7), V = dis ? p.U * Math.exp(-x) : p.U * (1 - Math.exp(-x)), fr = V / p.U, y = 0.1;
  S.grid(4, 0.5, 0); S.box([-2.1, 0.03, 0.6], [1.5, 0.03, 0.9], [0.1, 0.32, 0.24], { a: 0.8 });
  const w1 = [[-3.3, y, 0.35], [-3.3, y, 0], [-0.9, y, 0], [-0.9, y, 0.47]], w2 = [[-0.9, y, 0.73], [-0.9, y, 1.2], [-3.3, y, 1.2], [-3.3, y, 0.85]];
  S.path(w1, 0.03, [0.85, 0.55, 0.3]); S.path(w2, 0.03, [0.85, 0.55, 0.3]);
  if (dis) { S.path([[-3.3, y, 0.35], [-3.3, y, 0.85]], 0.03, [0.85, 0.55, 0.3]); S.rod([-3.85, 0.3, 0.85], [-3.85, 0.3, 0.35], 0.22, "steel", { a: 0.2 }); }
  else { S.rod([-3.3, 0.3, 0.85], [-3.3, 0.3, 0.42], 0.22, [0.22, 0.24, 0.3]); S.rod([-3.3, 0.3, 0.42], [-3.3, 0.3, 0.35], 0.22, "hot"); }
  L3a_resistor(S, [-2.5, 0.2, 0], [-1.7, 0.2, 0], p.R * 1000, false);
  /* the plates and their charges */
  const pc = over ? "bad" : "steel"; S.box([-0.9, 0.48, 0.5], [0.36, 0.36, 0.025], pc, { glow: over ? 0.3 : 0 }); S.box([-0.9, 0.48, 0.7], [0.36, 0.36, 0.025], pc, { glow: over ? 0.3 : 0 });
  const nq = Math.round(9 * L3a_cl(fr, 0, 1)); for (let i = 0; i < nq; i++) { const ix = i % 3 - 1, iy = Math.floor(i / 3) - 1; S.ball([-0.9 + ix * 0.2, 0.48 + iy * 0.2, 0.55], 0.045, "hot", { glow: 0.6 }); S.ball([-0.9 + ix * 0.2, 0.48 + iy * 0.2, 0.65], 0.045, "blue", { glow: 0.6 }); }
  /* charge moved so far is proportional to the change of voltage, so the dots slow down as it fills */
  const moved = (1 - Math.exp(-x)) * 1.6 * (dis ? -1 : 1); L3a_flow(S, w1, 0.25, moved, 0.045, "mint", { glow: 0.6 }); L3a_flow(S, w2, 0.25, moved, 0.045, "mint", { glow: 0.6 });
  if (over) S.label([-0.9, 1.25, 0.6], "超过耐压 16 V", "bad");
  /* the curve on a wall behind: 0..5 tau across, 0..U up */
  const z = -0.7, X = v => -0.3 + v / 5 * 3.3, Y = v => 0.15 + v / p.U * 2.2, fn = v => dis ? p.U * Math.exp(-v) : p.U * (1 - Math.exp(-v)), all = [], done = [];
  for (let i = 0; i <= 100; i++) { const v = 5 * i / 100; all.push([X(v), Y(fn(v)), z]); if (v <= x) done.push([X(v), Y(fn(v)), z]); } done.push([X(x), Y(V), z]);
  S.rod([X(0), 0.15, z], [X(5), 0.15, z], 0.012, "dim", { a: 0.6 }); S.rod([X(0), 0.15, z], [X(0), 2.5, z], 0.012, "dim", { a: 0.6 }); S.rod([X(0), Y(p.U), z], [X(5), Y(p.U), z], 0.008, "dim", { a: 0.4 });
  S.path(all, 0.018, "dim", { a: 0.45 }); if (done.length > 1) S.path(done, 0.035, over ? "bad" : "mint", { glow: 0.3 });
  S.rod([X(1), 0.15, z], [X(1), 2.45, z], 0.01, "gold", { a: 0.4 }); S.ball([X(1), Y(fn(1)), z], 0.06, "hot");
  const b = [X(x), Y(V), z]; S.ball(b, 0.11, "gold", { glow: 0.5 }); S.rod([b[0], 0, z], b, 0.008, "dim", { a: 0.4 });
  S.label([X(1), -0.25, z], "τ = " + fmtT(tau), "gold"); S.label([b[0] + 0.2, b[1] + 0.35, z], "电压 " + L3fmt(V) + " V", over ? "bad" : "mint");
  return { at: [-0.3, 1.15, 0.2] }; } };

/* ---- 点亮一只 LED: battery, colour-banded resistor and a 5 mm LED on a board; the LED glows by its current, burns, or stays dark ---- */
LAB3D.led = { cam: { d: 7.5, yaw: 0.3, pitch: 0.42 }, build(p, t, S, M) {
  const Uf = [2, 2.1, 3, 3.1, 3.1][p.col] || 2, tint = [[0.9, 0.28, 0.3], [0.96, 0.77, 0.1], [0.18, 0.75, 0.44], [0.23, 0.51, 0.96], [0.96, 0.96, 0.94]][p.col] || [0.9, 0.28, 0.3], rev = p.way === 1;
  const I = rev ? 0 : M.ledI(p.U, Uf, p.R), mA = I * 1000, burnt = rev ? p.U > 5 : mA > 30, Pr = I * I * p.R, y = 0.1, lx = 1.2, lz = -0.6;
  S.box([0, -0.05, 0], [2.6, 0.05, 1.05], [0.1, 0.32, 0.24], { a: 0.85 });
  const wc = [0.85, 0.55, 0.3], loop = [[-1.8, y, -0.6], [-0.95, y, -0.6], [-0.05, y, -0.6], [lx - 0.08, y, lz], [lx - 0.08, 0.55, lz], [lx + 0.08, 0.55, lz], [lx + 0.08, y, lz], [1.9, y, -0.6], [1.9, y, 0.6], [-1.8, y, 0.6]];
  S.path([[-1.8, y, -0.6], [-0.95, y, -0.6]], 0.03, wc); S.path([[-0.05, y, -0.6], [lx - 0.08, y, lz]], 0.03, wc); S.path([[lx + 0.08, y, lz], [1.9, y, -0.6], [1.9, y, 0.6], [-1.8, y, 0.6]], 0.03, wc);
  S.box([-2.1, 0.28, 0], [0.3, 0.28, 0.75], [0.22, 0.24, 0.3]); S.box([-2.1, 0.57, -0.55], [0.12, 0.02, 0.12], "hot"); S.label([-2.1, 1.0, -0.4], "+" + L3fmt(p.U) + " V", "hot");
  S.rod([-0.95, y, -0.6], [-0.85, 0.2, -0.6], 0.02, "steel"); S.rod([-0.05, y, -0.6], [-0.15, 0.2, -0.6], 0.02, "steel"); L3a_resistor(S, [-0.85, 0.2, -0.6], [-0.15, 0.2, -0.6], p.R, Pr > 0.25);
  /* the LED: anode (long leg) on the side the current comes from, unless turned round */
  const an = rev ? lx + 0.08 : lx - 0.08, ca = rev ? lx - 0.08 : lx + 0.08; S.rod([an, y, lz], [an, 0.58, lz], 0.022, "steel"); S.rod([ca, y, lz], [ca, 0.5, lz], 0.022, "steel");
  const lit = !burnt && mA > 0.05, g = L3a_cl(mA / 20, 0, 1), body = burnt ? [0.28, 0.25, 0.22] : tint;
  S.rod([lx, 0.55, lz], [lx, 0.85, lz], 0.17, body, { a: burnt ? 1 : 0.75, glow: lit ? 0.3 + 0.7 * g : 0 }); S.ring([lx, 0.57, lz], 0.19, 0.025, body, { n: 32 }); S.ball([lx, 0.85, lz], 0.17, body, { a: burnt ? 1 : 0.75, glow: lit ? 0.3 + 0.7 * g : 0 });
  if (lit) S.ball([lx, 0.8, lz], 0.3 + L3a_cl(mA, 0, 30) * 0.025, tint, { a: L3a_cl(mA / 25, 0.08, 0.85) * 0.4, glow: 1 });
  if (burnt) for (let k = 0; k < 3; k++) { const f = (t * 0.5 + k / 3) % 1; S.ball([lx + 0.1 * Math.sin(k * 2 + t), 1.05 + f * 1.2, lz], 0.08 + f * 0.18, "dim", { a: 0.35 * (1 - f) }); }
  if (I > 0 && !burnt) L3a_flow(S, loop, 0.3, t * L3a_cl(mA * 0.05, 0.08, 2.5), 0.05, "mint", { glow: 0.7 });
  S.label([lx, 1.55, lz], "电流 " + L3fmt(mA, 1) + " mA", burnt ? "bad" : lit ? "gold" : "dim");
  const st = rev ? (burnt ? ["接反，反向击穿", "bad"] : ["接反了，不亮", "gold"]) : p.U <= Uf ? ["电压不够，不亮", "gold"] : burnt ? ["烧了", "bad"] : Pr > 0.25 ? ["电阻发烫", "gold"] : mA > 20 ? ["超过 20 mA", "gold"] : null;
  if (st) S.label([0, 0.9, 0.7], st[0], st[1]);
  return { at: [0, 0.4, 0] }; } };

/* ---- 晶体管（MOSFET）: a cut-open transistor (source, gate, drain) whose channel opens and pinches off, beside its current surface ---- */
LAB3D.mosfet = { cam: { d: 10.5, yaw: 0.25, pitch: 0.42 }, build(p, t, S, M) {
  const I = M.mosId(p.vgs, p.vds, p.vth, p.k), ov = p.vgs - p.vth, P = I * p.vds, hot = P > 100, sat = ov > 0 && p.vds >= ov, Imax = Math.max(1e-9, M.mosId(5, 5, p.vth, p.k)), cx = -1.7;
  S.grid(4, 0.5, 0);
  S.box([cx, 0.4, 0], [1.3, 0.4, 0.8], hot ? "bad" : "violet", { a: 0.3 }); S.edges([cx, 0.4, 0], [1.3, 0.4, 0.8], hot ? "bad" : "violet", { a: 0.5 });
  S.box([cx - 0.85, 0.62, 0], [0.4, 0.17, 0.7], "blue", { a: 0.75 }); S.box([cx + 0.85, 0.62, 0], [0.4, 0.17, 0.7], "blue", { a: 0.75 });
  S.box([cx, 0.83, 0], [0.5, 0.03, 0.7], "glass", { a: 0.4 }); S.box([cx, 0.95, 0], [0.45, 0.09, 0.65], "gold", { glow: L3a_cl(p.vgs / 5, 0, 1) * 0.5 });
  for (const [xx, c] of [[cx - 0.85, "blue"], [cx, "gold"], [cx + 0.85, "blue"]]) { const y0 = xx === cx ? 1.04 : 0.8; S.rod([xx, y0, 0], [xx, 1.75, 0], 0.03, "steel"); S.ball([xx, 1.78, 0], 0.07, c); }
  /* the channel: thickness ~ local overdrive; pinched near the drain in saturation */
  if (ov > 0) { const ve = Math.min(p.vds, ov), th = 0.02 + 0.07 * Math.min(1, ov / 3);
    for (let i = 0; i < 12; i++) { const s = (i + 0.5) / 12, loc = Math.sqrt(Math.max(0, ov * ov - s * (2 * ov * ve - ve * ve))) / ov, h = Math.max(0.006, th * loc);
      S.box([cx - 0.45 + 0.9 * s, 0.8 - h, 0], [0.9 / 24 + 0.002, h, 0.6], "mint", { a: 0.75, glow: 0.6 }); }
    if (I > 0) { const rnd = M.rng(3), v = 0.3 + 1.5 * Math.min(1, I / Imax); for (let i = 0; i < 12; i++) { const ph = rnd(), zz = (rnd() - 0.5) * 1.1, f = (t * v * 0.5 + ph) % 1; S.ball([cx - 0.95 + 1.9 * f, 0.76, zz], 0.045, "ink", { glow: 0.6 }); } } }
  S.label([cx, 2.15, 0], ov <= 0 ? "截止（断开）" : sat ? "饱和区" : "线性区", ov <= 0 ? "dim" : "mint");
  /* the current surface: drain voltage across, gate voltage in depth */
  const X = v => 0.2 + v / 5 * 2.8, Z = v => 1.3 - v / 5 * 2.6, Hh = i => i / Imax * 2.2;
  S.surface(X(0), X(5), Z(0), Z(5), 30, 25, (xx, zz) => { const vd = (xx - X(0)) / 2.8 * 5, vg = (Z(0) - zz) / 2.6 * 5, i = M.mosId(vg, vd, p.vth, p.k), o = vg - p.vth, f = 0.35 + 0.65 * i / Imax;
    return [Hh(i), o <= 0 ? [0.3, 0.32, 0.34] : vd < o ? [0.4 * f, 0.62 * f, 1 * f] : [0.45 * f, 0.9 * f, 0.74 * f]]; }, { a: 0.85 });
  const cur = []; for (let i = 0; i <= 40; i++) { const vd = 5 * i / 40; cur.push([X(vd), Hh(M.mosId(p.vgs, vd, p.vth, p.k)) + 0.02, Z(p.vgs)]); } S.path(cur, 0.025, "gold", { glow: 0.3 });
  const pt = [X(p.vds), Hh(I) + 0.03, Z(p.vgs)]; S.ball(pt, 0.1, "hot", { glow: 0.5 }); S.rod([pt[0], 0, pt[2]], pt, 0.008, "dim", { a: 0.5 });
  S.arrow([X(0), 0.01, Z(0) + 0.15], [X(5) + 0.3, 0.01, Z(0) + 0.15], 0.015, "dim"); S.arrow([X(5) + 0.15, 0.01, Z(0)], [X(5) + 0.15, 0.01, Z(5) - 0.3], 0.015, "dim");
  S.label([Math.min(pt[0], X(2.6)), pt[1] + 0.4, pt[2]], hot ? "过热 " + L3fmt(P) + " mW" : "电流 " + L3fmt(I) + " mA", hot ? "bad" : "gold");
  return { at: [0.15, 0.9, 0] }; } };

/* ---- 采样与混叠: the signal as the rim of a turning wheel, drawn out in time as a helix (its shadow is the sine);
   samples sit on it, and the slower helix through the same samples is the alias. The wheel is shown as the camera sees it. ---- */
LAB3D.sampling = { cam: { d: 11, yaw: 0.55, pitch: 0.25 }, build(p, t, S, M) {
  const f = p.f, fs = p.fs, fa = f - fs * Math.round(f / fs), bad = fs < 2 * f, edge = Math.abs(fs - 2 * f) < 1e-9, T = Math.min(1, 12 / f), L = 5.6, x0 = -2.0, R = 1, cy = 1.6, tw = 2 * Math.PI;
  const P = (tt, fr) => [x0 + tt / T * L, cy + R * Math.sin(tw * fr * tt), R * Math.cos(tw * fr * tt)];
  S.grid(4, 0.5, 0); S.rod([x0 - 1, cy, 0], [x0 + L + 0.2, cy, 0], 0.012, "dim", { a: 0.6 });
  const N = L3a_cl(Math.ceil(f * T * 28), 80, 600), hel = [], shadow = []; for (let i = 0; i <= N; i++) { const q = P(T * i / N, f); hel.push(q); shadow.push([q[0], q[1], -1.7]); }
  S.path(hel, 0.02, "ink", { a: 0.5 }); S.path(shadow, 0.012, "dim", { a: 0.4 });
  if (bad || edge) { const n2 = L3a_cl(Math.ceil(Math.abs(fa) * T * 28), 40, 300), al = []; for (let i = 0; i <= n2; i++) al.push(P(T * i / n2, fa)); S.path(al, 0.035, "bad", { glow: 0.3 }); }
  for (let n = 0; n <= fs * T + 1e-9; n++) { const q = P(n / fs, f); S.ball(q, 0.075, bad ? "bad" : "mint", { glow: 0.5 }); S.rod([q[0], cy, 0], q, 0.008, "dim", { a: 0.5 }); }
  /* the wheel at the start, turned to where each photo catches it (three photos a second) */
  const xw = x0 - 0.9, m = Math.floor(t * 3), th = tw * ((f * m / fs) % 1); S.ring([xw, cy, 0], R, 0.04, "steel", { axis: "x", n: 48 }); S.ball([xw, cy, 0], 0.08, "steel");
  for (let k = 0; k < 4; k++) { const b = th + k * Math.PI / 2; S.rod([xw, cy, 0], [xw, cy + R * Math.sin(b), R * Math.cos(b)], 0.025, "steel"); }
  S.ball([xw, cy + R * Math.sin(th), R * Math.cos(th)], 0.11, "hot", { glow: 0.6 });
  S.label([xw, cy + R + 0.45, 0], Math.abs(fa) < 0.005 ? "看起来静止" : "看起来 " + L3fmt(Math.abs(fa)) + " Hz" + (fa < 0 ? " 倒转" : ""), bad || edge ? "bad" : "mint");
  S.label([x0 + L * 0.7, cy + R + 0.95, 0], edge ? "临界：每周期 2 个点" : "每周期 " + L3fmt(fs / f) + " 个点", edge ? "gold" : bad ? "bad" : "ink");
  return { at: [0.3, 1.5, 0] }; } };

/* ---- 声音的叠加与拍: two speakers, their two waves side by side, and between them the sum inside a loudness tube that swells and fades ---- */
LAB3D.beats = { cam: { d: 10.5, yaw: 0.45, pitch: 0.3 }, build(p, t, S, M) {
  const fb = Math.abs(p.f1 - p.f2), span = fb > 0 && fb <= 40 ? Math.min(2, 3 / fb) : 0.03, fm = (p.f1 + p.f2) / 2, C = Math.min(fm * span, 36), fc = C / span, f1 = fc + (p.f1 - fm), f2 = fc + (p.f2 - fm);
  /* when the true tone has too many waves to draw, the drawn tone is slowed; the difference (the beat) is kept exact */
  const xa = -2.3, xb = 2.9, cy = 1.6, A = 0.42, tau = x => (x - xa) / (xb - xa) * span + t * span / 6, tw = 2 * Math.PI;
  S.grid(4, 0.5, 0);
  for (const [z, fr, c, lab] of [[1, f1, "mint", p.f1], [-1, f2, "blue", p.f2]]) { const w = []; for (let i = 0; i <= 360; i++) { const x = xa + (xb - xa) * i / 360; w.push([x, cy + 0.5 * A * Math.sin(tw * fr * tau(x)), z]); }
    S.path(w, 0.02, c, { a: 0.8 }); S.cone([xa - 0.75, cy, z], [xa - 0.2, cy, z], 0.32, "steel", { a: 0.9 }); S.box([xa - 0.85, cy, z], [0.12, 0.3, 0.3], [0.22, 0.24, 0.3]); S.label([xa - 0.55, cy + (z > 0 ? -0.75 : 0.75), z], L3fmt(lab) + " Hz", c); }
  const sum = []; for (let i = 0; i <= 600; i++) { const x = xa + (xb - xa) * i / 600, u = tau(x); sum.push([x, cy + A * (Math.sin(tw * f1 * u) + Math.sin(tw * f2 * u)), 0]); } S.path(sum, 0.028, "gold", { glow: 0.3 });
  if (fb <= 40) for (let i = 0; i <= 40; i++) { const x = xa + (xb - xa) * i / 40, rr = A * 2 * Math.abs(Math.cos(Math.PI * fb * tau(x))); if (rr > 0.03) S.ring([x, cy, 0], rr, 0.012, "hot", { axis: "x", a: 0.35, n: 20 }); }
  S.label([0.5, cy + 1.65, 0], fb === 0 ? "完全一致，没有拍" : fb > 20 ? "听成两个音" : "每秒强弱 " + L3fmt(fb) + " 次", fb > 20 ? "gold" : "hot");
  return { at: [-0.1, 1.4, 0] }; } };

/* ---- 放射性衰变: the same 400 atoms as the flat drawing, as a block; the ones that decayed are crossed out, the newest send out a particle ---- */
LAB3D.decay = { cam: { d: 10.5, yaw: 0.4, pitch: 0.3 }, build(p, t, S, M) {
  const T = [5730, 8.02, 30.2, 5.27, 4.47e9][p.iso] || 5730, unit = p.iso === 1 ? "天" : "年", rnd = M.rng(1000 + (p.seed || 1)), rp = M.rng(77), cx = -1.2, gap = 0.28, dead = [];
  let left = 0, emit = 0; S.grid(4, 0.5, 0);
  for (let i = 0; i < 400; i++) { const life = -Math.log2(1 - rnd()), alive = life > p.h, q = [cx + (i % 10 - 4.5) * gap, 0.3 + Math.floor(i / 80) * gap, (Math.floor(i / 10) % 8 - 3.5) * gap];
    if (alive) { left++; S.ball(q, 0.1, "mint", { glow: 0.15 }); continue; }
    const d = 0.06; dead.push([q[0] - d, q[1] - d, q[2]], [q[0] + d, q[1] + d, q[2]], [q[0] - d, q[1] + d, q[2]], [q[0] + d, q[1] - d, q[2]]);
    if (life > p.h - 0.25 && emit < 12) { emit++; const a = rp() * 6.283, b = rp() * 2 - 1, s = Math.sqrt(1 - b * b), f = (t * 0.8 + rp()) % 1, dd = 0.2 + f * 1.6;
      S.ball([q[0] + Math.cos(a) * s * dd, q[1] + Math.abs(b) * dd, q[2] + Math.sin(a) * s * dd], 0.045, "gold", { glow: 1, a: 1 - f * 0.8 }); } }
  if (dead.length) S.lines(dead, "dim", { a: 0.5 });
  /* the decay curve on the floor to the right: 0..10 half-lives, 100 % high */
  const X = h => 0.7 + h / 10 * 2.7, Y = v => 0.05 + v / 100 * 2.4, curve = []; for (let i = 0; i <= 80; i++) { const h = 10 * i / 80; curve.push([X(h), Y(100 * Math.pow(2, -h)), 0]); }
  S.rod([X(0), 0.05, 0], [X(10), 0.05, 0], 0.012, "dim", { a: 0.6 }); S.rod([X(0), 0.05, 0], [X(0), Y(100), 0], 0.012, "dim", { a: 0.6 }); S.path(curve, 0.025, "dim", { a: 0.7 });
  const hh = L3a_cl(p.h, 0, 10), bq = [X(hh), Y(left / 4), 0]; S.rod([bq[0], 0.05, 0], bq, 0.01, "hot", { a: 0.6 }); S.ball(bq, 0.1, "hot", { glow: 0.5 });
  const th = 400 * Math.pow(2, -p.h), yrs = p.h * T, ys = yrs >= 1e8 ? L3fmt(yrs / 1e8) + " 亿" : L3fmt(yrs) + " ";
  S.label([cx + 0.5, 2.05, 0], "剩 " + left + " 个（理论 " + L3fmt(th, 1) + "）", th < 8 ? "gold" : "mint"); S.label([X(6.5), Y(100) + 0.6, 0], "过了 " + ys + unit, "hot");
  return { at: [0.4, 1.0, 0] }; } };

/* ---- 光电效应: a lamp shines photons on a metal plate in a vacuum tube; electrons fly to the collector only if one photon has enough energy.
   Beside it, the photon's energy is stacked against the metal's work function. ---- */
LAB3D.photo = { cam: { d: 10.5, yaw: 0.35, pitch: 0.25 }, build(p, t, S, M) {
  const Wk = [2.14, 2.36, 4.33, 4.65, 5.65][p.metal] || 2.36, E = M.photon(p.nm), ke = E - Wk, cc = M.wavelengthColor(p.nm).map(v => v / 255), lift = Math.max(0.35, ...cc), col = cc.map(v => Math.min(1, v / lift * 0.9 + 0.08));
  const cy = 1.5, xm = -1.2, xc = 1.1; S.grid(4, 0.5, 0);
  S.rod([-1.7, cy, 0], [1.6, cy, 0], 1.15, "glass", { a: 0.1 }); S.ring([-1.7, cy, 0], 1.15, 0.025, "glass", { axis: "x", a: 0.5 }); S.ring([1.6, cy, 0], 1.15, 0.025, "glass", { axis: "x", a: 0.5 });
  S.box([xm, cy, 0], [0.06, 0.75, 0.75], "steel"); S.box([xc, cy, 0], [0.04, 0.7, 0.7], "steel", { a: 0.35 }); S.edges([xc, cy, 0], [0.04, 0.7, 0.7], "steel", { a: 0.6 });
  S.rod([xm, cy - 0.75, 0], [xm, 0.02, 0], 0.03, "steel", { a: 0.7 }); S.rod([xc, cy - 0.7, 0], [xc, 0.02, 0], 0.03, "steel", { a: 0.7 });
  /* the lamp and photons as little wave packets travelling to the plate */
  const lamp = [1.9, 3.5, -0.7]; S.ball(lamp, 0.3, col, { glow: 1 }); S.cone([lamp[0] + 0.45, lamp[1] + 0.25, lamp[2]], [lamp[0] - 0.05, lamp[1] - 0.03, lamp[2]], 0.42, "steel", { a: 0.5 });
  const rnd = M.rng(11), nP = Math.round(p.I * 2), wl = L3a_cl(p.nm / 800, 0.15, 1) * 0.3;
  for (let i = 0; i < nP; i++) { const tgt = [xm + 0.07, cy + (rnd() - 0.5) * 1.2, (rnd() - 0.5) * 1.2], f = (t * 0.6 + rnd()) % 1, d = [tgt[0] - lamp[0], tgt[1] - lamp[1], tgt[2] - lamp[2]], Ld = Math.hypot(...d), u = d.map(v => v / Ld), side = [-u[1], u[0], 0], pk = [];
    for (let j = 0; j <= 14; j++) { const s = Math.min(Ld, f * Ld + (j / 14 - 1) * 0.7); if (s < 0) continue; const w = 0.07 * Math.sin(s / wl * 6.283); pk.push([lamp[0] + u[0] * s + side[0] * w, lamp[1] + u[1] * s + side[1] * w, lamp[2] + u[2] * s]); }
    if (pk.length > 1) S.path(pk, 0.022, col, { glow: 0.8 }); }
  if (ke > 0) { const sp = (40 + Math.sqrt(ke) * 90) / 200, re = M.rng(5); for (let i = 0; i < p.I * 3; i++) { const ph = re(), ang = (re() - 0.5) * 1.2, a2 = (re() - 0.5) * 1.2, y0 = cy + (re() - 0.5) * 1.1, z0 = (re() - 0.5) * 1.1, d = ((t * sp + ph) % 1) * (xc - xm - 0.1);
      S.ball([xm + 0.1 + d, L3a_cl(y0 + d * Math.sin(ang) * 0.3, cy - 1.05, cy + 1.05), L3a_cl(z0 + d * Math.sin(a2) * 0.3, -1.05, 1.05)], 0.06, "blue", { glow: 0.8 }); } }
  /* energy towers: the metal's work function, and one photon's energy beside it */
  const ex = 2.6, ez = 1.2, sc = 0.32, Eh = Math.min(E, 9) * sc;
  S.box([ex - 0.25, Wk * sc / 2, ez], [0.18, Wk * sc / 2, 0.18], "steel", { a: 0.85 }); S.box([ex + 0.25, Eh / 2, ez], [0.18, Eh / 2, 0.18], col, { a: 0.8, glow: 0.3 });
  S.rod([ex - 0.5, Wk * sc, ez], [ex + 0.5, Wk * sc, ez], 0.015, "ink", { a: 0.7 });
  if (ke > 0) S.box([ex + 0.25, Wk * sc + (Eh - Wk * sc) / 2, ez], [0.21, Math.max(0.005, (Eh - Wk * sc) / 2), 0.21], "blue", { a: 0.45, glow: 0.4 });
  S.label([ex - 0.5, Math.max(Eh, Wk * sc) + 0.35, ez], "光子 " + L3fmt(E) + (ke > 0 ? " ＞ " : " ≤ ") + "逸出功 " + L3fmt(Wk) + " eV", "ink");
  S.label([0, cy + 1.55, 0], ke > 0 ? "电子动能 " + L3fmt(ke) + " eV" : "打不出电子", ke > 0 ? "blue" : "bad");
  return { at: [0.5, 1.5, 0] }; } };

/* ---- 接近光速: a ship that shrinks along its motion by 1/γ, stars streaking past, an Earth clock and a ship clock that runs slow, and the γ curve behind ---- */
LAB3D.relativity = { cam: { d: 10.5, yaw: 0.35, pitch: 0.22 }, build(p, t, S, M) {
  const G = M.gamma(Math.min(p.beta, 0.999999999999)), b = p.beta, sy = 2.0, L0 = 3, k = 1 / G, X = dx => dx * k, w = 1.6;
  const rnd = M.rng(21), sp = b * 9; for (let i = 0; i < 30; i++) { const x0 = rnd() * 10 - 5, y = rnd() * 4.4 + 0.2, z = rnd() * 3 - 2.2, x = ((x0 - t * sp + 5) % 10 + 10) % 10 - 5, len = 0.03 + b * 0.9;
    if (len > 0.05) S.rod([x, y, z], [x + len, y, z], 0.018, "ink", { a: 0.6 }); else S.ball([x, y, z], 0.03, "ink", { a: 0.8 }); }
  /* the ship, every length along x multiplied by 1/γ */
  S.blob([0, sy, 0], [Math.max(0.03, X(L0 / 2)), 0.32, 0.32], "steel", { glow: 0.1 }); S.cone([X(L0 / 2 - 0.2), sy, 0], [X(L0 / 2 + 0.5), sy, 0], 0.2, "steel");
  for (const s of [-1, 1]) S.box([X(-L0 / 2 + 0.35), sy + s * 0.42, 0], [Math.max(0.01, X(0.3)), 0.16, 0.03], "steel"); S.box([X(-L0 / 2 + 0.35), sy, 0.42], [Math.max(0.01, X(0.3)), 0.03, 0.16], "steel");
  S.ball([X(L0 / 4), sy + 0.18, 0.2], 0.09, "glass", { glow: 0.4 });
  if (b > 0.0005) S.cone([X(-L0 / 2), sy, 0], [X(-L0 / 2) - 0.3 - 1.2 * b, sy, 0], 0.18, "hot", { a: 0.8, glow: 1 });
  /* clocks: the Earth hand turns at w, the ship hand at w/γ */
  const clock = (c, a, col) => { S.ring(c, 0.45, 0.03, col, { axis: "z", n: 40 }); S.rod(c, [c[0] + 0.38 * Math.sin(a), c[1] + 0.38 * Math.cos(a), c[2]], 0.03, col, { glow: 0.4 }); S.ball(c, 0.05, col); };
  clock([0, sy + 1.05, 0], t * w * k, "mint"); const ys = p.years * k; S.label([0, sy + 1.75, 0], "飞船上过 " + (ys < 1 ? L3fmt(ys * 365.25) + " 天" : L3fmt(ys) + " 年"), "mint");
  S.ball([-2.6, 0.5, 1.0], 0.45, "earth", { glow: 0.1 }); clock([-2.6, 1.55, 1.0], t * w, "blue"); S.label([-2.6, 2.25, 1.0], "地球上 " + L3fmt(p.years) + " 年", "blue");
  /* the γ curve on a wall behind, up to 12 like the flat drawing */
  const z = -2.4, PX = v => -3 + v * 6, PY = g => 0.2 + (Math.min(g, 12) - 1) / 11 * 3.2, cv = []; for (let i = 0; i <= 120; i++) { const v = Math.min(0.9999, 1 - Math.pow(1 - i / 120, 2)); cv.push([PX(v), PY(M.gamma(v)), z]); }
  S.rod([PX(0), 0.2, z], [PX(1), 0.2, z], 0.012, "dim", { a: 0.5 }); S.rod([PX(1), 0.2, z], [PX(1), 3.5, z], 0.008, "dim", { a: 0.35 }); S.path(cv, 0.025, "dim", { a: 0.7 });
  const gp = [PX(b), PY(G), z]; S.ball(gp, 0.1, "gold", { glow: 0.5 }); S.label([gp[0] - 0.5, gp[1] - 0.45, z], "γ = " + L3fmt(G, 3), G > 5 ? "bad" : "gold");
  return { at: [0, 1.8, 0] }; } };

/* ---- 自己写公式: the user's f as a tube in front with its area under it, the second curve g behind; gold bridges where they cross ---- */
LAB3D.formula = { cam: { d: 10.5, yaw: 0.35, pitch: 0.3 }, build(p, t, S, M) {
  S.grid(4, 0.5, 0); const at = { at: [0, 1.6, 0] };
  let F, Gx; try { F = L3a_expr(p.f); Gx = p.g && String(p.g).trim() ? L3a_expr(p.g) : null; } catch (e) { S.box([0, 1.2, 0], [0.5, 0.5, 0.5], "bad", { a: 0.3 }); S.edges([0, 1.2, 0], [0.5, 0.5, 0.5], "bad"); S.label([0, 2.2, 0], "公式有问题", "bad"); return at; }
  const x0 = p.x0, x1 = p.x1; if (!(x1 > x0) || !isFinite(x1 - x0)) { S.label([0, 1.5, 0], "横轴范围不对", "bad"); return at; }
  const env = {}; for (const k in p) if (k.startsWith("v_")) env[k.slice(2)] = p[k];
  const f = x => { env.x = x; return F.fn(env); }, g = Gx ? x => { env.x = x; return Gx.fn(env); } : null, ys = [];
  for (let i = 0; i <= 400; i++) { const x = x0 + (x1 - x0) * i / 400; for (const h of g ? [f, g] : [f]) { const y = h(x); if (isFinite(y)) ys.push(y); } }
  if (!ys.length) { S.label([0, 1.5, 0], "没有可画的点", "bad"); return at; }
  ys.sort((a, b) => a - b); let lo = ys[Math.floor(ys.length * 0.02)], hi = ys[Math.ceil(ys.length * 0.98) - 1]; if (hi - lo < 1e-9) { lo -= 1; hi += 1; } const pad = (hi - lo) * 0.12, ylo = lo - pad, yhi = hi + pad;
  const X = x => -3.5 + (x - x0) / (x1 - x0) * 7, Y = y => 0.3 + (y - ylo) / (yhi - ylo) * 3, inR = y => isFinite(y) && y >= ylo && y <= yhi, zf = 0.55, zg = -0.55;
  /* a curve as tubes, broken where it is undefined or leaves the range */
  const curve = (h, z, c, r) => { let seg = [], n = 0; const flush = () => { if (seg.length > 1 && n < 40) { S.path(seg, r, c, { glow: 0.25 }); n++; } seg = []; }; let py = NaN;
    for (let i = 0; i <= 300; i++) { const x = x0 + (x1 - x0) * i / 300, y = h(x);
      if (inR(y)) { if (!seg.length && isFinite(py) && i) seg.push([X(x), Y(L3a_cl(py, ylo, yhi)), z]); seg.push([X(x), Y(y), z]); }
      else { if (seg.length && isFinite(y)) seg.push([X(x), Y(L3a_cl(y, ylo, yhi)), z]); flush(); } py = y; } flush(); };
  if (ylo < 0 && yhi > 0) S.box([0, Y(0), 0], [3.5, 0.004, 0.9], "glass", { a: 0.14 }); if (x0 < 0 && x1 > 0) S.rod([X(0), 0, 0], [X(0), 3.4, 0], 0.012, "dim", { a: 0.6 });
  S.rod([-3.5, 0.3, 0.9], [3.5, 0.3, 0.9], 0.01, "dim", { a: 0.5 });
  /* area under f: slats from the zero line, and the same sum as the flat drawing */
  const y0 = Y(L3a_cl(0, ylo, yhi)); for (let i = 0; i < 48; i++) { const x = x0 + (x1 - x0) * (i + 0.5) / 48, y = f(x); if (!isFinite(y)) continue; const yy = Y(L3a_cl(y, ylo, yhi)), hgt = Math.abs(yy - y0) / 2;
    if (hgt > 0.002) S.box([X(x), (yy + y0) / 2, zf], [7 / 48 / 2 * 0.8, hgt, 0.12], y >= 0 ? "mint" : "violet", { a: 0.22 }); }
  let area = 0; const nA = 2000, dx = (x1 - x0) / nA; for (let i = 0; i < nA; i++) { const y = f(x0 + (i + 0.5) * dx); if (isFinite(y)) area += y * dx; }
  if (g) curve(g, zg, "blue", 0.035); curve(f, zf, "mint", 0.045);
  /* crossings of f and g */
  let nc = 0; if (g) { let pd = NaN, px = x0; for (let i = 0; i <= 400; i++) { const x = x0 + (x1 - x0) * i / 400, fv = f(x), d = fv - g(x);
    if (i && isFinite(d) && isFinite(pd) && (d * pd < 0 || (d === 0 && pd !== 0))) { const xs = pd === d ? x : px + (x - px) * pd / (pd - d), ys2 = f(xs);
      if (inR(ys2) && nc < 12) { nc++; S.rod([X(xs), Y(ys2), zf], [X(xs), Y(ys2), zg], 0.03, "gold", { glow: 0.4 }); S.ball([X(xs), Y(ys2), zf], 0.08, "gold", { glow: 0.5 }); S.ball([X(xs), Y(ys2), zg], 0.08, "gold", { glow: 0.5 }); } }
    pd = d; px = x; } }
  /* the reading point and its slope */
  const xc = L3a_cl(p.xc, x0, x1), yc = f(xc), hh = (x1 - x0) * 1e-5, slope = (f(xc + hh) - f(xc - hh)) / (2 * hh);
  if (inR(yc)) { const q = [X(xc), Y(yc), zf]; S.ball(q, 0.12, "hot", { glow: 0.5 }); S.rod([q[0], 0, zf], q, 0.01, "hot", { a: 0.5 });
    if (isFinite(slope)) { const sy = slope * (x1 - x0) / 7 * 3 / (yhi - ylo), l = Math.hypot(1, sy), d = [0.7 / l, 0.7 * sy / l]; S.rod([q[0] - d[0], q[1] - d[1], zf], [q[0] + d[0], q[1] + d[1], zf], 0.02, "gold", { a: 0.85 }); }
    S.label([q[0], q[1] + 0.45, zf], "x=" + L3a_num(xc) + " 时 " + L3a_num(yc), "hot"); }
  else S.label([X(xc), 3.6, zf], "x=" + L3a_num(xc) + (isFinite(yc) ? " 时 " + L3a_num(yc) : " 处没有定义"), isFinite(yc) ? "hot" : "bad");
  S.label([2.4, -0.25, 0.9], "面积 " + L3a_num(area), "mint"); if (g) S.label([-2.4, 3.7, zg], nc ? "交点 " + nc + " 个" : "没有交点", nc ? "gold" : "dim");
  return at; } };
