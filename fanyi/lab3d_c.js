/* Virtual lab in three dimensions, part c: 3D models for machine learning (gradient descent as a ball hopping down a
   valley, a neuron's sigmoid surface over its points, next-word bars with sampled tokens piling up), control and
   vehicles (a PID cart running to its flag, an electric car on a slope with its drag forces, a battery pack of cells
   and busbars driving a motor), the body (an arm with biceps, dumbbell and exoskeleton, a beating heart over its
   intensity zones, a drug level in a body tank), a fish pond, coin stacks of compound interest, and the two sandboxes
   (balls in a glass box, planets with trails above a gravity well). Each model uses the same formulas as the flat
   drawing in lab_3.js / lab_4.js and only reads the experiment's values. Loaded after lab3d.js (LAB3D, L3fmt). */

const L3c_mix = (a, b, k) => { const A = typeof a === "string" ? LAB3D_COL[a] : a, B = typeof b === "string" ? LAB3D_COL[b] : b; return [A[0] + (B[0] - A[0]) * k, A[1] + (B[1] - A[1]) * k, A[2] + (B[2] - A[2]) * k]; };
const L3c_cl = (x, a, b) => Math.max(a, Math.min(b, x));

/* gradient descent: the loss curve as a valley, the steps as a hot zig-zag, a ball hopping from step to step */
LAB3D.gd = { cam: { d: 12.5, yaw: 0.28, pitch: 0.38 }, build(p, t, S, M) {
  const r = M.gd(p.x0, p.lr, p.n), xs = r.xs, F = x => Math.min(3.4, M.gdF(x)), sx = 2, Y = y => (y + 0.6) * 0.8, P = (x, lift = 0.12) => [x * sx, Y(F(x)) + lift, 0];
  S.grid(4.5, 0.5, 0); S.surface(-4, 4, -1.2, 1.2, 80, 8, (x, z) => { const y = Y(F(x / sx)) + 0.18 * z * z, k = L3c_cl(y / 3.2, 0, 1); return [y, [0.16 + 0.3 * k, 0.32 + 0.22 * (1 - k), 0.55 - 0.2 * k]]; }, { a: 0.6 });
  /* the steps: one tube per run that stays on the drawn part of the curve */
  let run = []; const flush = () => { if (run.length >= 2) S.path(run, 0.028, "hot", { a: 0.85 }); run = []; };
  xs.forEach(x => { if (Math.abs(x) > 2) flush(); else run.push(P(x)); }); flush();
  const stride = Math.max(1, Math.ceil(xs.length / 60)); xs.forEach((x, i) => { if (i % stride === 0 && i && Math.abs(x) <= 2) S.ball(P(x), 0.06, "hot"); });
  S.ball(P(p.x0, 0.16), 0.14, "blue", { glow: 0.3 });
  const xf = xs[xs.length - 1], endOk = !r.diverged && Math.abs(xf) <= 2; if (endOk) S.ball(P(xf, 0.16), 0.13, "mint", { glow: 0.4 });
  /* the ball walks through the steps, about five seconds for the whole walk, then waits */
  const rate = Math.max(2.5, xs.length / 5), per = xs.length + Math.ceil(rate * 1.5), u = t * rate, k = Math.floor(u) % per, i = Math.min(k, xs.length - 1), j = Math.min(i + 1, xs.length - 1), fr = k < xs.length - 1 ? u % 1 : 0, xa = xs[i], xb = xs[j];
  if (Math.abs(xa) > 2 || Math.abs(xb) > 2) { const sg = (Math.abs(xb) > 2 ? xb : xa) > 0 ? 1 : -1; S.ball([sg * 4.4, 3.7, 0], 0.22, "bad", { glow: 0.6 }); }
  else { const x = xa + (xb - xa) * fr, q = P(x, 0.24); q[1] += 0.5 * Math.sin(Math.PI * fr) * Math.min(1, Math.abs(xb - xa) * 2); S.ball(q, 0.22, "gold", { glow: 0.45 }); }
  S.label(P(p.x0, 0.6), "起点", "blue");
  const slope = endOk ? M.gdDf(xf) : NaN, moved = xs.length > 1 ? Math.abs(xf - xs[xs.length - 2]) : 1;
  if (endOk) S.label(P(xf, -0.55), "终点 " + L3fmt(xf, 3), "mint");
  const st = r.diverged ? ["飞出去了", "bad"] : moved > 0.01 && Math.abs(slope) > 0.05 ? (Math.abs(slope) > 0.5 && p.lr < 0.02 ? ["还没走到底", "gold"] : ["来回震荡", "gold"]) : xf > 0 ? ["停在较浅的谷", "gold"] : ["最深的谷底", "mint"];
  S.label([0, 4.3, 0], st[0], st[1]); return { at: [0, 1.7, 0] }; } };

/* one neuron: its points on a floor, its prediction as a sigmoid surface, the 0.5 line glowing where it cuts */
LAB3D.neuron = { cam: { d: 11.5, yaw: 0.5, pitch: 0.5 }, build(p, t, S, M) {
  const pts = Array.isArray(p.pts) ? p.pts : [], w = Array.isArray(p.w) && p.w.length === 3 ? p.w : [0.3, 1, 0.2], fin = w.every(Number.isFinite), k = 0.7, H = 1.9, lo = 0.14;
  const sig = (x, y) => { const v = 1 / (1 + Math.exp(-(w[0] * x + w[1] * y + w[2]))); return Number.isFinite(v) ? v : 0.5; }, W = (x, y, h) => [x * k, h, -y * k];
  S.box([0, -0.04, 0], [3.6, 0.04, 3.6], "steel", { a: 0.22 }); S.grid(3.5, 0.7, 0.01); S.edges([0, H / 2 + 0.1, 0], [3.5, H / 2 + 0.1, 3.5], "dim", { a: 0.25 });
  if (fin) { S.surface(-3.5, 3.5, -3.5, 3.5, 40, 40, (X, Z) => { const pr = sig(X / k, -Z / k), c = L3c_mix("hot", "blue", pr); return [lo + pr * H, c]; }, { a: 0.5, glow: 0.15 });
    const n2 = w[0] * w[0] + w[1] * w[1]; if (n2 > 1e-18) { const n = Math.sqrt(n2), p0 = [-w[2] * w[0] / n2, -w[2] * w[1] / n2], d = [-w[1] / n, w[0] / n], line = [];
      for (let i = 0; i <= 80; i++) { const s = -8 + 16 * i / 80, x = p0[0] + d[0] * s, y = p0[1] + d[1] * s; if (Math.abs(x) <= 5 && Math.abs(y) <= 5) line.push(W(x, y, lo + H / 2)); }
      S.path(line, 0.04, "mint", { glow: 0.5 }); } }
  let good = 0, ring = 0; for (const q of pts.slice(0, 200)) { const [x, y, cl] = q; if (![x, y].every(Number.isFinite)) continue; const pr = sig(x, y), okk = (pr >= 0.5) === (cl === 1), c = W(x, y, cl === 1 ? lo + H : lo);
    if (okk) good++; S.ball(c, 0.13, cl === 1 ? "blue" : "hot", { glow: 0.25 }); if (!okk && ring++ < 100) S.ring(c, 0.24, 0.025, "bad", { n: 18, glow: 0.4 }); }
  const steps = Number.isFinite(p.steps) ? p.steps : 0;
  if (!fin) S.label([0, 2.9, 0], "数值爆掉了", "bad");
  else if (pts.length) S.label([0, 2.9, 0], "分对 " + good + " / " + pts.length, good === pts.length ? "mint" : "gold");
  else S.label([0, 2.9, 0], "还没有点", "dim");
  S.label([0, -0.5, 3.6], "已训练 " + steps + " 步", "ink"); return { at: [0, 0.9, 0] }; } };

/* next word: four probability columns, and the drawn words piling up as chips in front of them */
LAB3D.softmax = { cam: { d: 9.5, yaw: 0.42, pitch: 0.3 }, build(p, t, S, M) {
  const words = ["晴", "雨", "雪", "鱼"], pr = M.softmax([p.z0, p.z1, p.z2, p.z3], p.T), order = pr.map((v, i) => i).sort((a, b) => pr[b] - pr[a]), best = order[0], X = i => -2.4 + i * 1.6, Hm = 3.4;
  S.box([0, -0.06, 0.3], [3.4, 0.06, 1.5], "steel", { a: 0.35 }); S.grid(4, 0.5, -0.13);
  pr.forEach((v, i) => { const h = Math.max(0.01, v * Hm); S.box([X(i), h / 2, 0], [0.5, h / 2, 0.5], i === best ? "mint" : "blue", { a: 0.88, glow: i === best ? 0.25 : 0.05 }); S.edges([X(i), Hm / 2, 0], [0.5, Hm / 2, 0.5], "dim", { a: 0.22 }); });
  /* 20 draws with the same random numbers as the flat page, one every 0.55 s, then a pause */
  const rnd = M.rng(77 + (p.seed || 0)), pick = []; for (let i = 0; i < 20; i++) { let u = rnd(), k = 0; while (k < 3 && u > pr[k]) { u -= pr[k]; k++; } pick.push(k); }
  const step = t / 0.55, j = Math.floor(step) % 24, done = Math.min(j, 20), cnt = [0, 0, 0, 0], chip = (i, n) => [X(i), 0.06 + n * 0.12, 1.15];
  for (let i = 0; i < done; i++) { const k = pick[i]; S.box(chip(k, cnt[k]), [0.32, 0.05, 0.32], "gold", { a: 0.95, glow: 0.15 }); cnt[k]++; }
  if (j < 20) { const k = pick[j], f = step % 1, end = chip(k, cnt[k]); S.box([end[0], end[1] + (1 - f) * 3.6, end[2]], [0.32, 0.05, 0.32], "gold", { glow: 0.6 }); }
  const pct = v => (v * 100).toFixed(v < 0.001 ? 3 : 1) + "%", sec = order[1], ent = -pr.reduce((s, v) => s + (v > 0 ? v * Math.log2(v) : 0), 0);
  S.label([X(best), pr[best] * Hm + 0.4, 0], "“" + words[best] + "” " + pct(pr[best]), "mint"); S.label([X(sec), pr[sec] * Hm + 0.4 + (Math.abs(best - sec) === 1 && Math.abs(pr[best] - pr[sec]) * Hm < 0.6 ? 0.6 : 0), 0], "“" + words[sec] + "” " + pct(pr[sec]), "blue");
  S.label([0, -0.55, 1.6], "熵 " + ent.toFixed(2) + " 比特", "gold"); return { at: [0, 1.3, 0.3] }; } };

/* PID: a cart on a rail running to the flag (position 1), with the response curve drawn on a wall behind it */
LAB3D.pid = { cam: { d: 12.5, yaw: 0.3, pitch: 0.3 }, build(p, t, S, M) {
  const r = M.pid(p.kp, p.ki, p.kd, 10, 0.002, p.um, p.d), ys = r.ys.length ? r.ys : [0], tt = t % 12, i = Math.min(ys.length - 1, Math.floor(tt / 0.02)), y = L3c_cl(ys[i], -0.5, 2.5), X = q => -3 + q * 3, cx = X(y), bad = r.unstable || (r.sat && r.error > 0.02);
  S.grid(4.5, 0.5, 0); for (const z of [-0.45, 0.45]) S.rod([-4.9, 0.05, z], [4.9, 0.05, z], 0.04, "steel");
  S.rod([0, 0, -0.75], [0, 1.7, -0.75], 0.03, "gold"); S.box([0.3, 1.5, -0.75], [0.3, 0.18, 0.02], "gold", { glow: 0.3 }); S.ring([0, 0.02, 0], 0.5, 0.025, "gold", { a: 0.7 });
  S.box([cx, 0.5, 0], [0.5, 0.2, 0.38], r.unstable ? "bad" : "mint", { glow: 0.15 }); S.box([cx, 0.78, 0], [0.22, 0.08, 0.2], "steel");
  for (const sx of [-0.32, 0.32]) for (const z of [-0.45, 0.45]) { const c = [cx + sx, 0.2, z]; S.rod([c[0], c[1], z - 0.06], [c[0], c[1], z + 0.06], 0.17, [0.2, 0.2, 0.22]); S.box([c[0], c[1], z + (z > 0 ? 0.07 : -0.07)], [0.14, 0.025, 0.01], "steel", { rz: -cx / 0.17 }); }
  const v = ys.length > 2 ? (ys[Math.min(ys.length - 1, i + 1)] - ys[Math.max(0, i - 1)]) / 0.04 * 3 : 0, vl = L3c_cl(v * 0.25, -1.5, 1.5);
  if (Math.abs(vl) > 0.06) S.arrow([cx, 1.05, 0], [cx + vl, 1.05, 0], 0.035, "blue");
  if (p.d > 0) S.arrow([cx - 0.55, 0.5, 0], [cx - 0.55 - Math.min(1.4, 0.2 + p.d * 0.25), 0.5, 0], 0.03, "hot");
  /* the response on a wall: time 0..10 s across, position upwards; the part already run is bright */
  const zW = -1.7, Wx = s => -4.5 + s * 0.9, Wy = q => 0.3 + (L3c_cl(q, -0.2, 2) + 0.2) * 1.4; S.box([0, 1.85, zW - 0.05], [4.7, 1.75, 0.02], "glass", { a: 0.07 }); S.rod([Wx(0), Wy(1), zW], [Wx(10), Wy(1), zW], 0.015, "gold", { a: 0.6 }); S.rod([Wx(0), Wy(0), zW], [Wx(10), Wy(0), zW], 0.012, "dim", { a: 0.5 });
  const all = [], now = []; for (let k = 0; k < ys.length; k += 2) { const q = [Wx(k * 0.02), Wy(ys[k]), zW]; all.push(q); if (k <= i) now.push(q); } now.push([Wx(i * 0.02), Wy(ys[i]), zW]);
  S.path(all, 0.02, "dim", { a: 0.35 }); S.path(now, 0.035, r.unstable ? "bad" : "mint", { glow: 0.3 }); S.ball([Wx(i * 0.02), Wy(ys[i]), zW], 0.08, "gold", { glow: 0.5 });
  S.label([0, 4.1, zW], r.unstable ? "失控" : "超调 " + L3fmt(r.overshoot) + " %", r.unstable ? "bad" : r.overshoot > 20 ? "gold" : "mint");
  S.label([Math.min(2.2, Math.max(-2.2, cx)), 1.55, 0], r.unstable ? "越纠正越过头" : bad ? "力气不够" : "误差 " + L3fmt(r.error * 100) + " %", bad ? "bad" : r.error > 0.02 ? "gold" : "ink");
  return { at: [0, 1.4, -0.6] }; } };

/* an electric car on a slope: tyre, air and climbing forces as arrows, the road sliding by at its speed */
LAB3D.vehicle = { cam: { d: 11.5, yaw: 0.5, pitch: 0.2 }, build(p, t, S, M) {
  const r = M.drive(p.m, p.v / 3.6, p.cda, 0.01, p.slope), kW = r.P / 0.9 / 1000, range = kW > 0 ? p.bat * 0.9 / kW * p.v : Infinity, over = kW > p.motor, th = Math.atan(p.slope / 100), c = Math.cos(th), s = Math.sin(th);
  const R = (u, h, z = 0) => [u * c - h * s, 1.1 + u * s + h * c, z], o = { rz: th };
  S.box(R(0, -0.08), [5, 0.08, 1.4], [0.24, 0.26, 0.3], { ...o, a: 0.9 }); S.box(R(0, -0.3), [5, 0.14, 1.45], "dim", { ...o, a: 0.25 });
  const sp = 1.2, off = (t * p.v / 3.6 * 0.12) % sp; for (let u = -4.8 + sp - off; u < 4.8; u += sp) S.box(R(u, 0.005), [0.25, 0.012, 0.05], "ink", { ...o, a: 0.6 });
  S.box(R(0, 0.45), [1.15, 0.22, 0.55], over ? "bad" : "blue", { ...o, glow: 0.1 }); S.box(R(-0.12, 0.86), [0.68, 0.2, 0.48], "glass", { ...o, a: 0.35 });
  for (const z of [-0.32, 0.32]) S.ball(R(1.16, 0.5, z), 0.07, "gold", { glow: 0.8 });
  const spin = -t * p.v / 3.6 / 0.3 * 0.15; for (const u of [-0.72, 0.72]) for (const z of [-0.58, 0.58]) { const w = R(u, 0.22, z); S.rod([w[0], w[1], z - 0.1], [w[0], w[1], z + 0.1], 0.22, [0.16, 0.16, 0.18]); S.box([w[0], w[1], z + (z > 0 ? 0.11 : -0.11)], [0.19, 0.03, 0.01], "steel", { rz: th + spin }); }
  /* air streaming back over the roof, more visible the faster it goes */
  const fl = Math.min(0.75, 0.15 + p.v / 160); for (let k = 0; k < 6; k++) { const ph = (t * (0.2 + p.v / 200) + k / 6) % 1, u = 4.2 - ph * 8.4, h = 1.3 + 0.12 * (k % 3), z = -0.35 + 0.35 * (k % 3); S.rod(R(u, h, z), R(u + 0.7, h, z), 0.018, "glass", { a: fl }); }
  const tot = Math.abs(r.roll) + Math.abs(r.air) + Math.abs(r.climb) || 1, len = f => 2.6 * Math.abs(f) / tot;
  if (len(r.air) > 0.05) S.arrow(R(-1.2, 0.55), R(-1.2 - len(r.air), 0.55), 0.045, "blue");
  if (len(r.roll) > 0.05) S.arrow(R(-0.72, 0.22, 0.95), R(-0.72 - len(r.roll), 0.22, 0.95), 0.04, "steel");
  if (len(r.climb) > 0.05) { const sg = r.climb > 0 ? -1 : 1; S.arrow(R(0, 0.45, -1.0), R(sg * len(r.climb), 0.45, -1.0), 0.045, "hot"); }
  S.label([0, 3.4, 0], kW < 0 ? "回充 " + L3fmt(-kW) + " kW" : (over ? "带不动 需 " : "需要 ") + L3fmt(kW) + " kW", over ? "bad" : kW < 0 ? "mint" : "gold");
  S.label([0, 2.75, 0], isFinite(range) ? "续航 " + L3fmt(range) + " km" : "一直在回充", "mint"); return { at: [0, 1.4, 0] }; } };

/* a battery pack: cells in series (left to right) and parallel (front to back), busbars, current flowing to a motor */
LAB3D.pack = { cam: { d: 12, yaw: 0.4, pitch: 0.55 }, build(p, t, S, M) {
  const cells = [[3.6, 5, 70, 20, 3], [3.6, 3, 47, 30, 5], [3.2, 100, 2000, 0.6, 1]], ce = cells[p.cell] || cells[0], r = M.pack(p.S, p.P, ce[0], ce[1], ce[2], ce[3]), I = p.load * 1000 / r.U, C = I / r.Ah, over = C > ce[4], heat = I * I * r.r;
  const cols = Math.max(1, Math.min(p.S, 16)), rows = Math.max(1, Math.min(p.P, 10)), sp = Math.min(0.5, 6.2 / cols, 3.8 / rows), prism = p.cell === 2, rc = sp * 0.42, hc = prism ? Math.min(1.5, sp * 2.4) : Math.min(1.4, rc * 2 * 3.3), ox = -0.5, Wd = cols * sp, Dz = rows * sp;
  const load = C / ce[4], col = over ? "bad" : load > 0.7 ? "gold" : "mint", gl = Math.min(0.6, load * 0.35 + (over ? 0.2 : 0)), X = i => ox + (i - (cols - 1) / 2) * sp, Z = j => (j - (rows - 1) / 2) * sp;
  S.box([ox, -0.05, 0], [Wd / 2 + 0.15, 0.05, Dz / 2 + 0.15], "steel", { a: 0.5 }); S.edges([ox, hc / 2, 0], [Wd / 2 + 0.15, hc / 2 + 0.05, Dz / 2 + 0.15], "dim", { a: 0.35 });
  for (let i = 0; i < cols; i++) for (let j = 0; j < rows; j++) { if (prism) S.box([X(i), hc / 2, Z(j)], [rc, hc / 2, rc * 0.95], col, { a: 0.9, glow: gl }); else S.rod([X(i), 0, Z(j)], [X(i), hc, Z(j)], rc, col, { a: 0.9, glow: gl });
    if (cols * rows <= 120) S.ball([X(i), hc, Z(j)], rc * 0.32, "steel"); }
  for (let i = 0; i < cols; i++) { S.box([X(i), hc + 0.03, 0], [rc * 0.6, 0.02, Dz / 2 - sp * 0.1], "steel", { a: 0.9 }); if (i < cols - 1) { const zEnd = (i % 2 ? -1 : 1) * (Dz / 2 - sp * 0.2); S.box([X(i) + sp / 2, hc + 0.03, zEnd], [sp / 2, 0.02, rc * 0.4], "steel"); } }
  /* current: glowing dots running along the series chain, faster at higher discharge rate */
  const speed = 0.08 + Math.min(1.5, C) * 0.3; for (let k = 0; k < 10; k++) { const ph = (t * speed + k / 10) % 1; S.ball([X(0) + ph * (X(cols - 1) - X(0)), hc + 0.12, 0], 0.05, over ? "bad" : "gold", { glow: 0.8 }); }
  const xL = ox + Wd / 2 + 1.0, zf = Dz / 2 + 0.3;
  S.path([[X(0), hc + 0.05, Z(rows - 1)], [X(0) - 0.3, hc + 0.05, zf], [X(0) - 0.3, 0.06, zf], [xL, 0.06, zf], [xL, 0.06, 0.32]], 0.035, "bad");
  S.path([[X(cols - 1), hc + 0.05, Z(0)], [X(cols - 1) + 0.25, hc + 0.05, -0.2], [xL - 0.3, 0.6, -0.2]], 0.035, [0.3, 0.3, 0.34]);
  S.rod([xL, 0, 0], [xL, 0.9, 0], 0.32, "steel"); const fs = t * Math.min(12, 1 + Math.log10(1 + p.load * 1000) * 2.5); for (let b = 0; b < 3; b++) { const a = fs + b * 2.094; S.box([xL + Math.cos(a) * 0.3, 1.0, Math.sin(a) * 0.3], [0.3, 0.015, 0.07], "mint", { ry: -a, a: 0.9 }); }
  S.label([ox, hc + 0.9, 0], L3fmt(r.U) + " V · " + L3fmt(r.kWh) + " 度", "gold");
  S.label([xL, 1.55, 0], (over ? "过流 " : "放电 ") + L3fmt(C) + " C", over ? "bad" : heat > 0.05 * p.load * 1000 ? "gold" : "mint");
  S.label([ox, -0.45, Dz / 2 + 0.5], p.S + " 串 × " + p.P + " 并", "dim"); return { at: [0.3, 0.6, 0] }; } };

/* the elbow: upper arm, forearm at the set angle, a biceps that swells with its force, a dumbbell, an exoskeleton */
LAB3D.elbow = { cam: { d: 8.5, yaw: 0.6, pitch: 0.12 }, build(p, t, S, M) {
  const r = M.elbow(p.load, p.deg, p.assist / 100), a = M.rad(p.deg), L = 1.9, sh = [-0.6, 4.1, 0], el = [-0.4, 2.2, 0], dir = [Math.cos(a), Math.sin(a), 0], at = f => [el[0] + dir[0] * L * f, el[1] + dir[1] * L * f, 0], hd = at(1);
  const humanBad = Math.abs(r.human) > 70, motorBad = Math.abs(r.motor) > 60, skin = [0.78, 0.66, 0.58];
  S.blob([-1.25, 3.4, 0], [0.45, 1.2, 0.75], "glass", { a: 0.12 }); S.ball(sh, 0.3, skin);
  S.rod(sh, el, 0.21, skin, { a: 0.92 }); S.ball(el, 0.22, "ink"); S.rod(el, hd, 0.17, skin, { a: 0.92 }); S.ball(hd, 0.18, skin);
  /* the biceps: a spindle of balls from the shoulder to its insertion 13% down the forearm */
  const m0 = [sh[0] + 0.22, sh[1] - 0.25, 0.05], m1 = at(0.13), th = L3c_cl(0.1 + r.muscle / 4500, 0.1, 0.4), mc = humanBad ? "bad" : "hot";
  for (let k = 0; k < 7; k++) { const f = (k + 0.5) / 7, c = [m0[0] + (m1[0] - m0[0]) * f + 0.18 * Math.sin(Math.PI * f), m0[1] + (m1[1] - m0[1]) * f, 0.06]; S.ball(c, th * (0.35 + 0.65 * Math.sin(Math.PI * f)), mc, { glow: Math.min(0.6, r.muscle / 3000) }); }
  S.rod(m0, sh, 0.03, "ink", { a: 0.6 });
  if (p.load > 0) { const ws = 0.12 + Math.sqrt(p.load) * 0.05, tk = 0.05 + p.load * 0.002; S.rod([hd[0], hd[1], -0.42], [hd[0], hd[1], 0.42], 0.045, "steel");
    for (const z of [-0.36, 0.36]) S.rod([hd[0], hd[1], z - tk], [hd[0], hd[1], z + tk], ws, "blue");
    const gl = Math.min(1.6, 0.35 + p.load * 0.02); S.arrow([hd[0], hd[1] - ws - 0.05, 0.75], [hd[0], hd[1] - ws - 0.05 - gl, 0.75], 0.035, "violet"); }
  if (p.assist > 0) { const ec = motorBad ? "bad" : "mint", z = -0.42; S.rod([el[0], el[1], -0.3], [el[0], el[1], -0.62], 0.27, ec, { glow: 0.2 });
    S.rod([sh[0] + 0.05, sh[1] - 0.35, z], [el[0], el[1], z], 0.05, ec); const fe = at(0.8); S.rod([el[0], el[1], z], [fe[0], fe[1], z], 0.05, ec);
    const um = [(sh[0] + el[0]) / 2, (sh[1] + el[1]) / 2, 0], fm = at(0.55); S.box(um, [0.25, 0.07, 0.25], ec, { a: 0.7 }); S.box(fm, [0.07, 0.22, 0.22], ec, { rz: a, a: 0.7 }); }
  S.label([m0[0] + 1.1, (m0[1] + m1[1]) / 2 + 0.4, 0], "肌肉 " + L3fmt(r.muscle) + " N", humanBad ? "bad" : r.muscle > 1500 ? "gold" : "hot");
  S.label([el[0] - 0.4, el[1] - 0.6, 0], "力矩 " + L3fmt(r.tq) + " N·m", "ink");
  if (p.assist > 0) S.label([el[0], el[1] - 1.15, -0.5], "电机 " + L3fmt(r.motor) + " N·m", motorBad ? "bad" : "mint"); else if (p.load > 0) S.label([hd[0], hd[1] + 0.6, 0], p.load + " kg", "blue");
  return { at: [0.2, 2.3, 0] }; } };

/* heart rate: a heart beating at the computed rate above four intensity steps, an ECG trace scrolling behind */
LAB3D.heart = { cam: { d: 12.5, yaw: 0.25, pitch: 0.18 }, build(p, t, S, M) {
  const max = 220 - p.age, hr = M.heart(p.age, p.rest, p.x / 100), f = Math.max(0.2, hr / 60), ph = (t * f) % 1, beat = 1 + 0.16 * Math.exp(-(((ph - 0.08) / 0.07) ** 2)) + 0.07 * Math.exp(-(((ph - 0.3) / 0.08) ** 2));
  const X = v => -3.4 + (v - 30) / 70 * 6.8, zones = [[30, 40, "很轻", "dim", 0.25], [40, 60, "中等：健康减脂", "green", 0.45], [60, 85, "较大：提高心肺", "gold", 0.7], [85, 100, "极限", "bad", 1.0]], zi = p.x < 40 ? 0 : p.x < 60 ? 1 : p.x < 85 ? 2 : 3;
  zones.forEach(([a, b, , c, h], i) => S.box([(X(a) + X(b)) / 2, h / 2, 0], [(X(b) - X(a)) / 2 - 0.03, h / 2, 0.5], c, { a: i === zi ? 0.9 : 0.45, glow: i === zi ? 0.3 : 0 }));
  const hx = X(L3c_cl(p.x, 30, 100)), top = zones[zi][4]; S.rod([hx, top, 0], [hx, 1.75, 0], 0.025, "ink", { a: 0.7 }); S.cone([hx, top + 0.35, 0], [hx, top + 0.02, 0], 0.12, "ink");
  const sc = 0.62 * beat, c = [hx, 2.75, 0], hc = [0.95, 0.3, 0.36], g = 0.2 + 0.5 * (beat - 1) / 0.16;
  for (const s of [-1, 1]) S.ball([c[0] + s * 0.42 * sc, c[1] + 0.3 * sc, 0], 0.55 * sc, hc, { glow: g }); S.cone([c[0], c[1] + 0.2 * sc, 0], [c[0], c[1] - 1.25 * sc, 0], 0.93 * sc, hc, { glow: g });
  S.rod([c[0] + 0.15 * sc, c[1] + 0.6 * sc, 0], [c[0] + 0.25 * sc, c[1] + 1.05 * sc, -0.1], 0.13 * sc, [0.85, 0.35, 0.4]);
  /* ECG: one spike per beat, scrolling to the left at 3 units a second */
  const ecg = []; for (let i = 0; i <= 300; i++) { const x = -3.6 + 7.2 * i / 300, tx = t - (3.6 - x) / 3, q = (((tx * f) % 1) + 1) % 1;
    const y = 1.1 * Math.exp(-(((q - 0.1) / 0.03) ** 2)) - 0.25 * Math.exp(-(((q - 0.14) / 0.025) ** 2)) + 0.22 * Math.exp(-(((q - 0.4) / 0.06) ** 2)) + 0.1 * Math.exp(-(((q - 0.02) / 0.03) ** 2)); ecg.push([x, 4.4 + y * 0.7, -1.2]); }
  S.path(ecg, 0.025, "mint", { glow: 0.3, a: 0.85 });
  S.label([hx, 3.85, 0], "♥ " + Math.round(hr) + " 次/分", "hot"); S.label([(X(zones[zi][0]) + X(zones[zi][1])) / 2, -0.4, 0.6], zones[zi][2], zones[zi][3] === "dim" ? "ink" : zones[zi][3]);
  S.label([X(92), 1.45, 0], "最大 " + max + " 次/分", "dim"); return { at: [hx * 0.25, 2.2, 0] }; } };

/* a drug in the body: the dose curve as a tube with the effective and toxic lines, a body tank filling and draining */
LAB3D.drug = { cam: { d: 13.5, yaw: 0.3, pitch: 0.22 }, build(p, t, S, M) {
  const f = Math.pow(2, -p.tau / p.T), peak = p.dose / (1 - f), trough = peak * f, span = Math.max(48, Math.min(240, Math.ceil(p.T * 6 / 24) * 24)), top = Math.max(peak * 1.2, p.hi * 1.15);
  const x0 = -4.6, x1 = 1.4, X = h => x0 + (x1 - x0) * h / span, Y = v => 0.1 + 3.4 * v / top, tk = 3.3;
  /* the curve, built dose by dose: right after each dose the amount jumps, then halves every half-life */
  const n = Math.ceil(span / p.tau), per = Math.max(1, Math.min(16, Math.floor(360 / n))), pts = []; let A = 0;
  for (let k = 0; k < n; k++) { const s = k * p.tau; A += p.dose; for (let j = 0; j <= per; j++) { const h = Math.min(span, s + p.tau * j / per); pts.push([X(h), Y(A * Math.pow(2, -(h - s) / p.T)), 0]); if (h >= span) break; } A *= f; }
  const hNow = (t * span / 12) % span, now = M.drug(p.dose, p.T, p.tau, hNow), cur = [X(hNow), Y(now), 0];
  S.grid(5, 0.5, 0); S.rod([x0, 0.1, 0], [x1, 0.1, 0], 0.015, "dim"); S.rod([x0, 0.1, 0], [x0, 3.7, 0], 0.015, "dim");
  S.path(pts, 0.022, "mint", { a: 0.3 }); S.path(pts.filter(q => q[0] <= cur[0]).concat([cur]), 0.04, "mint", { glow: 0.3 }); S.ball(cur, 0.1, "gold", { glow: 0.6 });
  S.rod([x0, Y(p.hi), 0], [tk, Y(p.hi), 0], 0.02, "bad", { a: 0.75 }); if (p.lo > 0) S.rod([x0, Y(p.lo), 0], [tk, Y(p.lo), 0], 0.02, "green", { a: 0.75 });
  /* the body as a glass tank */
  const lc = now > p.hi ? "bad" : now < p.lo ? "gold" : "mint"; S.rod([tk, 0, 0], [tk, 3.7, 0], 0.85, "glass", { a: 0.15 }); S.ring([tk, 3.7, 0], 0.85, 0.02, "glass", { a: 0.5 });
  S.rod([tk, 0.02, 0], [tk, Math.max(0.05, Y(now)), 0], 0.8, lc, { a: 0.55, glow: 0.15 }); S.ring([tk, Y(p.hi), 0], 0.87, 0.025, "bad"); if (p.lo > 0) S.ring([tk, Y(p.lo), 0], 0.87, 0.025, "green");
  const since = (hNow % p.tau) / (span / 12); if (since < 0.6) { const y = 4.3 - (4.3 - Y(now)) * since / 0.6; S.blob([tk, y, 0], [0.12, 0.22, 0.12], "ink", { glow: 0.3 }); }
  S.label([x1 - 0.6, Y(peak) + 0.4, 0], (peak > p.hi ? "峰值超中毒线 " : "峰值 ") + L3fmt(peak) + " mg", peak > p.hi ? "bad" : "gold");
  S.label([x0 + 1.2, -0.45, 0.4], "谷值 " + L3fmt(trough) + " mg", trough < p.lo ? "hot" : "dim");
  S.label([tk - 0.7, 4.25, 0], "体内 " + L3fmt(now) + " mg", lc); return { at: [0, 1.9, 0] }; } };

/* a fish pond: fish swimming (as many as the population), a boat when fishing, the 40-year curve beside it */
LAB3D.population = { cam: { d: 13.5, yaw: 0.35, pitch: 0.35 }, build(p, t, S, M) {
  const pts = [[0, p.N0]], dt = 0.01; let N = p.N0, dead = false; for (let i = 1; i <= 4000; i++) { N += (p.r * N * (1 - N / p.K) - p.h) * dt; if (N <= 0) { N = 0; dead = true; } if (i % 10 === 0) pts.push([i * dt, N]); }
  const msy = p.r * p.K / 4, top = Math.max(p.K, p.N0) * 1.15, yr = Math.min(40, (t * 3) % 46), idx = Math.min(pts.length - 1, Math.floor(yr * 10)), Nn = pts[idx][1], cx = -2.6;
  const X = y => 0.3 + y / 40 * 4.4, Y = v => 3.2 * L3c_cl(v / top, 0, 1.2), P = q => [X(q[0]), Y(q[1]), 0];
  S.grid(5, 0.5, 0); S.rod([X(0), 0, 0], [X(40), 0, 0], 0.015, "dim"); S.rod([X(0), 0, 0], [X(0), 3.5, 0], 0.015, "dim"); S.rod([X(0), Y(p.K), 0], [X(40), Y(p.K), 0], 0.015, "dim", { a: 0.6 });
  if (p.h > 0 && p.h <= msy) { const d = Math.sqrt(1 - 4 * p.h / (p.r * p.K)); S.rod([X(0), Y(p.K * (1 - d) / 2), 0], [X(40), Y(p.K * (1 - d) / 2), 0], 0.018, "hot", { a: 0.7 }); }
  S.path(pts.map(P), 0.022, dead ? "bad" : "mint", { a: 0.3 }); S.path(pts.slice(0, idx + 1).map(P).concat([P(pts[idx])]), 0.04, dead ? "bad" : "mint", { glow: 0.3 }); S.ball(P(pts[idx]), 0.1, "gold", { glow: 0.5 });
  /* the pond */
  S.rod([cx, 0, 0], [cx, 0.25, 0], 2.0, dead && Nn <= 0 ? "dim" : "glass", { a: 0.22 }); S.ring([cx, 0.25, 0], 2.0, 0.03, "glass", { a: 0.6 });
  const nf = Nn > 0 ? Math.max(1, Math.min(48, Math.round(Math.min(1.2, Nn / p.K) * 40))) : 0, rnd = M.rng(5);
  for (let i = 0; i < 48; i++) { const rad = 0.35 + 1.4 * rnd(), a0 = rnd() * 6.283, w = (0.4 + rnd() * 0.6) * (i % 2 ? 1 : -1), dep = 0.08 + 0.12 * rnd(); if (i >= nf) continue;
    const a = a0 + t * w / rad, pos = [cx + rad * Math.cos(a), dep, rad * Math.sin(a)], d = [-Math.sin(a) * Math.sign(w), 0, Math.cos(a) * Math.sign(w)];
    S.cone([pos[0] + d[0] * 0.08, pos[1], pos[2] + d[2] * 0.08], [pos[0] - d[0] * 0.18, pos[1], pos[2] - d[2] * 0.18], 0.06, "hot", { glow: 0.2 }); }
  if (p.h > 0) { const b = [cx + 1.1, 0.42, -1.1]; S.box(b, [0.42, 0.12, 0.2], "wood", { ry: 0.6 }); S.rod(b, [b[0], b[1] + 0.7, b[2]], 0.025, "wood"); S.path([[b[0], b[1] + 0.7, b[2]], [b[0] - 0.5, 0.3, b[2] + 0.5]], 0.012, "ink", { a: 0.6 }); }
  S.label([cx, 1.2, 0], "第 " + Math.floor(yr) + " 年 " + L3fmt(Nn) + " 条", dead && Nn <= 0 ? "bad" : "mint");
  S.label([X(20), 4.0, 0], dead ? "崩溃：鱼捞光了" : "每年最多能捞 " + L3fmt(msy) + " 条", dead ? "bad" : p.h > 0.9 * msy && p.h > 0 ? "gold" : "ink"); return { at: [0, 1.4, 0] }; } };

/* compound interest: one coin stack per period, own money below (steel), interest on top (gold), a blue ring for buying power */
LAB3D.money = { cam: { d: 12.5, yaw: 0.35, pitch: 0.28 }, build(p, t, S, M) {
  const fvAt = x => M.fv(p.P, p.m, p.rate / 100, x), end = fvAt(p.y), paid = p.P + p.m * 12 * p.y, real = end / Math.pow(1 + p.inf / 100, p.y), top = Math.max(end, paid, 1), Hm = 3.6, n = Math.max(1, Math.min(p.y, 20)), sp = 8.4 / n, rr = Math.min(0.24, sp * 0.38), Xk = k => -4.2 + (k - 0.5) * sp;
  const debt = p.rate >= 15, prog = Math.min(1, 0.15 + (t % 12) / 3), H = v => Hm * L3c_cl(v / top, 0, 1);
  S.box([0, -0.05, 0], [4.5, 0.05, 0.8], "steel", { a: 0.3 }); S.grid(4.5, 0.5, -0.1);
  for (let k = 1; k <= n; k++) { const yr = p.y * k / n, g = L3c_cl(prog * n - (k - 1), 0, 1); if (g <= 0) break; const x = Xk(k), own = H(p.P + p.m * 12 * yr), tot = H(fvAt(yr)), lo = Math.min(own, tot) * g;
    if (lo > 0.002) S.rod([x, 0, 0], [x, lo, 0], rr, "steel", { a: 0.9 }); if (tot * g > lo + 0.002) S.rod([x, lo, 0], [x, tot * g, 0], rr, debt ? "bad" : "gold", { glow: 0.2 });
    if (p.inf > 0 && g >= 1) S.ring([x, H(fvAt(yr) / Math.pow(1 + p.inf / 100, yr)), 0], rr + 0.05, 0.02, "blue", { n: 20, glow: 0.4 }); }
  const xe = Xk(n), shown = prog >= 1;
  if (shown) { S.label([xe - 1.1, H(end) + 0.45, 0], (debt ? "要还 " : "到期 ") + L3c_wan(end), debt ? "bad" : "gold"); if (p.inf > 0) S.label([xe - 1.9, H(real), 0], "购买力 " + L3c_wan(real), "blue"); }
  S.label([0, -0.5, 1.0], "其中本金 " + L3c_wan(paid), "dim"); return { at: [0.4, 1.6, 0] }; } };
const L3c_wan = v => v >= 1e8 ? L3fmt(v / 1e8) + " 亿元" : L3fmt(v / 10000) + " 万元";

/* the mechanics sandbox: the balls where the flat page has moved them, in a glass box, with velocity arrows and shadows */
LAB3D.sandbox = { cam: { d: 11, yaw: 0.35, pitch: 0.22 }, build(p, t, S, M) {
  const B = (Array.isArray(p.balls) ? p.balls : []).filter(b => b && [b.x, b.y, b.r].every(Number.isFinite)).slice(0, 60), k = 0.8, cols = ["mint", "hot", "blue", "violet", "gold"];
  const hgt = Math.min(9, Math.max(5.6, ...B.map(b => b.y + b.r))), Wh = 5 * k, Ht = hgt * k;
  S.box([0, -0.06, 0], [Wh + 0.1, 0.06, 0.75], "steel", { a: 0.6 }); S.box([0, Ht / 2, 0], [Wh, Ht / 2, 0.7], "glass", { a: 0.06 }); S.edges([0, Ht / 2, 0], [Wh, Ht / 2, 0.7], "glass", { a: 0.45 });
  let ke = 0, pe = 0; for (const b of B) { const c = [(b.x - 5) * k, b.y * k, 0], rr = Math.max(0.03, b.r * k), vx = Number.isFinite(b.vx) ? b.vx : 0, vy = Number.isFinite(b.vy) ? b.vy : 0, cc = cols[(b.c | 0) % 5] || "mint", m = b.r * b.r;
    ke += m * (vx * vx + vy * vy) / 2; pe += m * p.g * b.y; S.ball(c, rr, cc, { glow: 0.2 }); S.blob([c[0], 0.012, 0], [rr, 0.01, rr * 0.8], "dim", { a: 0.35 });
    const sp = Math.hypot(vx, vy); if (sp > 0.5) { const l = Math.min(1.3, sp * 0.08) / sp; S.arrow(c, [c[0] + vx * l + vx / sp * rr, c[1] + vy * l + vy / sp * rr, 0], 0.025, "ink", { a: 0.7 }); } }
  if (p.g) { const gl = Math.min(2, 0.3 + Math.abs(p.g) * 0.08), y0 = Ht / 2 + (p.g > 0 ? gl / 2 : -gl / 2); S.arrow([Wh + 0.6, y0, 0], [Wh + 0.6, y0 - Math.sign(p.g) * gl, 0], 0.05, "violet"); }
  const gap = 0.075 * (8.5 + Ht * 1.1); S.label([0, Ht + 0.45, 0], B.length ? "球 " + B.length + " 个 · 总动能 " + L3fmt(ke) : "点一下放球", B.length ? "ink" : "dim");
  if (p.e > 1) S.label([0, Ht + 0.45 + gap, 0], "能量凭空变多", "bad"); else if (B.length) S.label([0, Ht + 0.45 + gap, 0], "动能+势能 " + L3fmt(ke + pe), "gold");
  return { at: [0, Ht / 2 + 0.3, 0], d: 8.5 + Ht * 1.1 }; } };

/* the gravity sandbox: the star, the planets and their trails where the flat page has moved them, above a gravity well */
LAB3D.gravity = { cam: { d: 10, yaw: 0.4, pitch: 0.62 }, build(p, t, S, M) {
  const B = (Array.isArray(p.bodies) ? p.bodies : []).filter(b => b && [b.x, b.y].every(Number.isFinite)).slice(0, 24), s = 0.9, P = (x, y) => [x * s, 0, -y * s], cols = ["mint", "blue", "hot", "violet", "green"];
  S.ball([0, 0, 0], 0.18 * s + 0.08, "gold", { glow: 1 }); S.ball([0, 0, 0], 0.42, "gold", { a: 0.18, glow: 1 });
  /* the well: rings at the height of the potential -1/r, spokes between them */
  const wy = rl => -0.35 - 0.45 * Math.min(3.5, 1 / rl), rs = [0.35, 0.5, 0.75, 1.1, 1.6, 2.3, 3.2, 4.3], spokes = [];
  for (const rl of rs) S.ring([0, wy(rl), 0], rl * s, 0.012, "violet", { a: 0.35, n: 48 });
  for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; for (let j = 0; j < rs.length - 1; j++) spokes.push([rs[j] * s * Math.cos(a), wy(rs[j]), rs[j] * s * Math.sin(a)], [rs[j + 1] * s * Math.cos(a), wy(rs[j + 1]), rs[j + 1] * s * Math.sin(a)]); }
  S.lines(spokes, "violet", { a: 0.3 });
  for (const b of B) { const c = cols[(b.c | 0) % 5] || "mint", tr = (Array.isArray(b.trail) ? b.trail : []).filter(q => Array.isArray(q) && Number.isFinite(q[0]) && Number.isFinite(q[1]) && Math.hypot(q[0], q[1]) < 6).map(q => P(q[0], q[1]));
    if (tr.length > 2) S.path(tr, 0.025, c, { fade: 1, a: 0.75 }); const m = Number.isFinite(b.m) ? b.m : 0, q = P(b.x, b.y);
    if (Math.hypot(b.x, b.y) < 7) { S.ball(q, 0.14 + Math.sqrt(Math.max(0, m) * 1000) * 0.025, c, { glow: 0.35 }); S.rod(q, [q[0], wy(Math.max(0.35, Math.hypot(b.x, b.y))), q[2]], 0.008, c, { a: 0.3 }); } }
  const cr = p.crashed | 0, es = p.escaped | 0, big = B.some(b => b.m > 0.01);
  S.label([0, 1.0, 0], B.length ? "行星 " + B.length + " 颗" : "点一下放行星", B.length ? "ink" : "dim");
  if (cr || es) S.label([0, 1.8, 0], "坠入 " + cr + " / 逃走 " + es, cr ? "bad" : "gold"); else if (big) S.label([0, 1.8, 0], "大行星互相干扰", "gold");
  return { at: [0, -0.3, 0] }; } };
