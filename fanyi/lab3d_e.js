/* 3D models (made to look real) for: projectile, pendulum, orbit, collide, lever, resonance, gas, lorentz, lens, snell.
   Built from the experiment's own values with the same LABMATH formulas as the flat drawing; parts from lab3d_parts.js. */
LAB3D.projectile = { cam: { d: 14, yaw: 0.32, pitch: 0.22 }, build(p, t, S, M) {
  const f = M.flight(p.v0, p.deg, p.g, p.k, p.h0), ideal = p.k > 0 ? M.flight(p.v0, p.deg, p.g, 0, p.h0) : null, span = Math.max(f.R, (f.H) * 1.6, 1e-6), s = 8 / span, x0 = -4;
  const P = q => [x0 + q[0] * s, q[1] * s, 0];
  S.grid(5, 1, 0); if (p.h0 > 0) S.box([x0, p.h0 * s / 2, 0], [0.35, p.h0 * s / 2, 0.35], "steel", { a: 0.9 });
  if (ideal) S.path(ideal.pts.map(P), 0.025, "dim", { a: 0.5 });
  S.path(f.pts.map(P), 0.045, "mint", { glow: 0.3 });
  const T = f.T, sp = Math.max(0.3, T / 3), u = Math.min((t * sp) % (T + 1.2 * sp), T); let q = f.pts[f.pts.length - 1]; for (const r of f.pts) if (r[2] >= u) { q = r; break; }
  const b = P(q); S.ball(b, 0.22, "hot", { glow: 0.4 }); S.ring([b[0], 0.01, 0], 0.22, 0.02, "dim", { a: 0.5, n: 24 });
  S.rod([b[0], 0, 0], b, 0.01, "dim", { a: 0.35 });
  const top = f.pts.reduce((m, r) => r[1] > m[1] ? r : m, f.pts[0]); S.label(P(top), "最高 " + L3fmt(f.H) + " m", "gold"); S.label(P([f.R, 0]), "落地 " + L3fmt(f.R) + " m", "mint");
  const a = M.rad(p.deg), v = [Math.cos(a), Math.sin(a), 0]; S.arrow(P([0, p.h0]), [P([0, p.h0])[0] + v[0] * 1.4, P([0, p.h0])[1] + v[1] * 1.4, 0], 0.04, "blue");
  return { at: [0, Math.min(4, f.H * s / 2 + 0.6), 0] }; } };

LAB3D.pendulum = { cam: { d: 7, yaw: 0.5, pitch: 0.12 }, build(p, t, S, M) {
  const r = M.pendulum(p.L, p.g, p.deg), span = p.b > 0 ? Math.max(20, r.exact * 3) : r.exact * 3, tt = t % span, dt = Math.max(0.002, span / 8000), n = Math.floor(tt / dt); let th = M.rad(p.deg), w = 0;
  for (let i = 0; i < n; i++) { w += (-p.g / p.L * Math.sin(th) - p.b * w) * dt; th += w * dt; }
  const len = 1.2 + Math.min(3, p.L) / 3 * 2.3, top = [0, 4.2, 0], bob = [len * Math.sin(th), top[1] - len * Math.cos(th), 0];
  S.box([0, 4.3, 0], [1.4, 0.08, 0.5], "steel"); S.rod([-1.2, 0, -0.4], [-1.2, 4.3, -0.4], 0.05, "steel", { a: 0.6 }); S.rod([-1.2, 0, 0.4], [-1.2, 4.3, 0.4], 0.05, "steel", { a: 0.6 });
  S.rod(top, bob, 0.02, "ink"); S.ball(bob, 0.26, "mint", { glow: 0.35 }); S.ball(top, 0.06, "ink");
  const a0 = M.rad(p.deg), arc = []; for (let k = 0; k <= 40; k++) { const a = -a0 + 2 * a0 * k / 40; arc.push([len * Math.sin(a), top[1] - len * Math.cos(a), 0]); } S.path(arc, 0.015, "dim", { a: 0.5 });
  S.rod([0, top[1], 0], [0, top[1] - len - 0.3, 0], 0.008, "dim", { a: 0.35 }); S.grid(3, 0.5, 0);
  S.label([0, top[1] + 0.45, 0], "周期 " + L3fmt(r.exact) + " s", "gold"); return { at: [0, 2.5, 0] }; } };

LAB3D.orbit = { cam: { d: 9, yaw: 0.3, pitch: 0.55 }, build(p, t, S, M) {
  const o = M.orbit(p.k), sc = 2.4 / Math.max(1, Math.min(o.rmax, 3)), P = q => [q[0] * sc, 0, -q[1] * sc];
  S.ball([0, 0, 0], 0.55, "earth", { glow: 0.15 }); S.ring([0, 0, 0], 0.62, 0.012, "glass", { a: 0.3, n: 48 });
  const pts = o.pts.filter(q => Math.hypot(q[0], q[1]) * sc < 7); S.path(pts.map(P), 0.03, "mint", { a: 0.9, closed: o.bound && pts.length === o.pts.length });
  const per = o.bound ? o.period : 30, i = Math.floor(((t * 1.2) % per) / per * (pts.length - 1)), sat = P(pts[Math.max(0, Math.min(pts.length - 1, i))] || [1, 0]);
  S.ball(sat, 0.14, "hot", { glow: 0.5 }); S.rod([0, 0, 0], sat, 0.006, "dim", { a: 0.4 });
  const trail = pts.slice(Math.max(0, i - 40), i + 1).map(P); if (trail.length > 2) S.path(trail, 0.05, "gold", { fade: 1, a: 0.8 });
  S.label([0, 0.85, 0], !o.bound ? "飞走了，不再回来" : o.rmax / o.rmin < 1.02 ? "圆轨道" : o.rmin < 0.12 ? "椭圆，快撞上了" : "椭圆轨道", !o.bound || o.rmin < 0.12 ? "bad" : "mint"); return { at: [0, 0, 0] }; } };

LAB3D.collide = { cam: { d: 11.5, yaw: 0.3, pitch: 0.3 }, build(p, t, S, M) {
  const c = M.collide(p.m1, p.v1, p.m2, p.v2, p.e), r1 = 0.25 + 0.12 * Math.cbrt(p.m1), r2 = 0.25 + 0.12 * Math.cbrt(p.m2), x1 = -2.5, x2 = 1.5, gap = x2 - x1 - r1 - r2, rel = p.v1 - p.v2;
  /* played so that the hit comes about two seconds in, and the whole run repeats every six seconds */
  const tHit = rel > 1e-9 ? gap / rel : Infinity, sp = isFinite(tHit) ? Math.max(0.05, Math.min(3, tHit / 2)) : 0.4, tau = (t % 6) * sp, after = tau >= tHit;
  let a = after ? x1 + p.v1 * tHit + c.u1 * (tau - tHit) : x1 + p.v1 * tau, b = after ? x2 + p.v2 * tHit + c.u2 * (tau - tHit) : x2 + p.v2 * tau;
  if (after && p.e === 0) b = a + r1 + r2; a = Math.max(-5.2, Math.min(5.2, a)); b = Math.max(-5.2, Math.min(5.2, b));
  S.box([0, -0.06, 0], [5.4, 0.06, 0.6], "steel", { a: 0.7 }); S.grid(5, 1, -0.13);
  S.ball([a, r1, 0], r1, "mint", { glow: 0.2 }); S.ball([b, r2, 0], r2, "hot", { glow: 0.2 });
  S.label([a, 2 * r1 + 0.35, 0], p.m1 + " kg", "mint"); S.label([b, 2 * r2 + 0.35, 0], p.m2 + " kg", "hot");
  const va = after ? c.u1 : p.v1, vb = after ? c.u2 : p.v2;
  if (Math.abs(va) > 0.05) S.arrow([a, 2 * r1 + 0.1, 0], [a + va * 0.25, 2 * r1 + 0.1, 0], 0.03, "blue");
  if (Math.abs(vb) > 0.05) S.arrow([b, 2 * r2 + 0.1, 0], [b + vb * 0.25, 2 * r2 + 0.1, 0], 0.03, "blue");
  S.label([0, 2.1, 0], after ? "碰撞后" : "碰撞前", after ? "gold" : "dim"); return { at: [0, 0.6, 0] }; } };

LAB3D.lever = { cam: { d: 8, yaw: 0.45, pitch: 0.25 }, build(p, t, S) {
  const t1 = p.m1 * p.d1, t2 = p.m2 * p.d2, bal = Math.abs(t1 - t2) / Math.max(t1, t2) < 0.03, tilt = bal ? 0 : (t2 > t1 ? -1 : 1) * 0.2, sx = 1.6;
  S.cone([0, 0, 0], [0, 1, 0], 0.4, "steel", { a: 0.9 }); S.grid(4, 0.5, 0);
  const at = d => [d * Math.cos(tilt), 1.08 + d * Math.sin(tilt), 0]; S.box(at(0), [4.4 / 2 * 1.05, 0.05, 0.25], "wood", { rz: tilt });
  const box = (d, m, c) => { const h = 0.2 + 0.25 * Math.cbrt(m / 10), q = at(d); S.box([q[0], q[1] + 0.05 + h * Math.cos(tilt), q[2]], [h, h, h], c, { rz: tilt }); S.label([q[0], q[1] + 2 * h + 0.45, 0], m + " kg", c); };
  box(-p.d1 * sx, p.m1, "mint"); box(p.d2 * sx, p.m2, "hot");
  S.label([0, -0.35, 0], bal ? "平衡" : t1 > t2 ? "左边沉下去" : "右边沉下去", bal ? "mint" : "gold"); return { at: [0, 1, 0] }; } };

LAB3D.resonance = { cam: { d: 7, yaw: 0.5, pitch: 0.18 }, build(p, t, S, M) {
  const r = p.f / p.f0, A = M.resonance(r, p.z), amp = Math.min(1.6, 0.18 * A), ph = Math.atan2(2 * p.z * r, 1 - r * r), w = 2 * Math.PI * Math.min(p.f, 2.5) * 0.6;
  const drive = 0.18 * Math.sin(w * t), y = 1.9 + amp * Math.sin(w * t - ph), top = 4.2 + drive;
  S.box([0, top + 0.08, 0], [0.9, 0.08, 0.5], "steel"); const coil = []; const turns = 12; for (let k = 0; k <= 240; k++) { const f = k / 240, a = f * turns * Math.PI * 2; coil.push([0.3 * Math.cos(a), top - (top - y - 0.3) * f, 0.3 * Math.sin(a)]); }
  S.path(coil, 0.025, "ink"); S.box([0, y, 0], [0.45, 0.3, 0.45], "mint", { glow: 0.2 }); S.grid(3, 0.5, 0);
  S.label([1.3, y, 0], "放大 " + L3fmt(A) + " 倍", A > 3 ? "bad" : "gold"); return { at: [0, 2.4, 0] }; } };

LAB3D.gas = { cam: { d: 8, yaw: 0.6, pitch: 0.3 }, build(p, t, S, M) {
  const h = 0.6 + Math.min(50, p.V) / 50 * 3.2, n = Math.round(10 + Math.min(5, p.n) * 16), sp = Math.sqrt(p.T / 300) * 0.55, rnd = M.rng(7), P = M.gasP(p.n, p.T, p.V / 1000);
  S.box([0, h / 2, 0], [1.5, h / 2, 1.5], "glass", { a: 0.1 }); S.edges([0, h / 2, 0], [1.5, h / 2, 1.5]); S.box([0, h + 0.1, 0], [1.5, 0.1, 1.5], "steel", { a: 0.9 }); S.rod([0, h + 0.2, 0], [0, 4.8, 0], 0.08, "steel");
  const hot = Math.min(1, (p.T - 100) / 900), c = [0.45 + 0.55 * hot, 0.9 - 0.4 * hot, 0.74 - 0.5 * hot];
  for (let i = 0; i < n; i++) { const a = [rnd(), rnd(), rnd()], v = [rnd() - 0.5, rnd() - 0.5, rnd() - 0.5]; S.ball([-1.4 + 2.8 * L3tri(a[0] * 2 + v[0] * t * sp), 0.1 + (h - 0.2) * L3tri(a[1] * 2 + v[1] * t * sp * 1.2), -1.4 + 2.8 * L3tri(a[2] * 2 + v[2] * t * sp)], 0.07, c, { glow: 0.4 }); }
  S.grid(3, 0.5, 0); S.label([0, 5.1, 0], "压强 " + L3fmt(P / 1000) + " kPa", "gold"); return { at: [0, 2, 0] }; } };

LAB3D.lorentz = { cam: { d: 8, yaw: 0.7, pitch: 0.35 }, build(p, t, S, M) {
  const m = [9.109e-31, 1.673e-27, 6.645e-27][p.kind], q = [1.602e-19, 1.602e-19, 3.204e-19][p.kind], g = M.gyro(m, q, p.v * 1e6, p.B / 1000), neg = p.kind === 0, cw = (neg ? 1 : -1) * (p.dir ? -1 : 1);
  const R = 1.6, up = p.dir ? 1 : -1; for (let x = -3; x <= 3; x += 1.5) for (let z = -3; z <= 3; z += 1.5) S.arrow([x, up > 0 ? -0.2 : 3.2, z], [x, up > 0 ? 3.2 : -0.2, z], 0.012, "blue", { a: 0.35 });
  /* a little drift along the field lines turns the circle into a spiral, so the depth shows */
  const a = t * 2.2 * cw, drift = 0.25, hgt = 1.5 + ((t * drift) % 1.6) - 0.8, pts = [];
  for (let k = 0; k <= 120; k++) { const b = a - cw * k * 0.06; pts.push([R * Math.cos(b), hgt - k * 0.06 * drift / 2.2, R * Math.sin(b)]); }
  S.path(pts, 0.035, "gold", { fade: 1, glow: 0.3 }); const pos = [R * Math.cos(a), hgt, R * Math.sin(a)]; S.ball(pos, 0.15, "hot", { glow: 0.6 });
  S.arrow(pos, [pos[0] * 0.55, hgt, pos[2] * 0.55], 0.03, "mint"); S.ring([0, hgt, 0], R, 0.008, "dim", { a: 0.35 });
  const lenTxt = v => v >= 1000 ? L3fmt(v / 1000) + " km" : v >= 1 ? L3fmt(v) + " m" : v >= 0.01 ? L3fmt(v * 100) + " cm" : v >= 1e-3 ? L3fmt(v * 1000) + " mm" : L3fmt(v * 1e6) + " μm";
  S.label([0, hgt + 0.4, 0], "半径 " + lenTxt(g.r), "gold"); S.label([2.6, 3.4, 2.6], "磁场 B", "blue"); return { at: [0, 1.5, 0] }; } };

LAB3D.lens = { cam: { d: 14, yaw: 0.42, pitch: 0.2 }, build(p, t, S, M) {
  const f = p.kind ? -p.f : p.f, r = M.lens(f, p.u), s = 5.5 / Math.max(p.u, Math.min(Math.abs(r.v), 80) || 1, Math.abs(f) * 1.2, 1), ho = 1.1, X = x => x * s, xo = -X(p.u);
  S.rod([-6.5, 0, 0], [6.5, 0, 0], 0.01, "dim", { a: 0.6 }); S.blob([0, 0, 0], [p.kind ? 0.2 : 0.14, 1.8, 1.8], "glass", { a: 0.25 }); S.ring([0, 0, 0], 1.8, 0.02, "glass", { axis: "x", a: 0.6 });
  for (const sg of [-1, 1]) { S.ball([X(f) * sg, 0, 0], 0.07, "gold"); }
  S.label([X(Math.abs(f)), -0.4, 0], "焦点", "gold");
  S.arrow([xo, 0, 0], [xo, ho, 0], 0.05, "mint"); const tip = [xo, ho, 0], far = !isFinite(r.v) || Math.abs(r.v) > 1e4, xi = X(r.v), hi = ho * r.m, real = r.v > 0, img = [xi, hi, 0];
  if (!far && Math.abs(xi) < 9) S.arrow([xi, 0, 0], [xi, hi, 0], 0.05, real ? "hot" : "violet", { a: real ? 1 : 0.6 });
  /* the light leaving the tip spreads to the whole lens, and the lens bends every ray to the same image point */
  const nR = 10; for (let k = 0; k < nR; k++) { const a = k / nR * Math.PI * 2, L = [0, 1.25 * Math.cos(a) * 0.9, 1.25 * Math.sin(a)];
    S.path([tip, L], 0.012, "gold", { a: 0.75 });
    let d = far ? [-xo, -ho, 0] : real ? [img[0] - L[0], img[1] - L[1], img[2] - L[2]] : [L[0] - img[0], L[1] - img[1], L[2] - img[2]]; const n = Math.hypot(...d) || 1, go = real && !far ? Math.min(n * 1.25, 9) : 6;
    S.path([L, [L[0] + d[0] / n * go, L[1] + d[1] / n * go, L[2] + d[2] / n * go]], 0.012, "gold", { a: 0.75 });
    if (!real && !far && Math.abs(xi) < 9 && k % 2 === 0) S.path([img, L], 0.006, "violet", { a: 0.35 }); }
  S.label([xo, ho + 0.45, 0], "物体", "mint"); if (!far && Math.abs(xi) < 9) S.label([xi, hi + (hi >= 0 ? 0.45 : -0.45), 0], real ? "实像（倒立）" : "虚像（正立）", real ? "hot" : "violet");
  return { at: [0, 0.2, 0] }; } };

LAB3D.snell = { cam: { d: 8, yaw: 0.6, pitch: 0.28 }, build(p, t, S, M) {
  const r = M.snell(p.n1, p.n2, p.deg), a = M.rad(p.deg), L = 3;
  S.box([0, -1.25, 0], [2.6, 1.25, 1.6], "glass", { a: 0.1 + Math.min(0.25, (p.n2 - 1) * 0.15) }); S.edges([0, -1.25, 0], [2.6, 1.25, 1.6]);
  S.rod([0, -2.5, 0], [0, 2.5, 0], 0.008, "dim", { a: 0.5 });
  S.path([[-L * Math.sin(a), L * Math.cos(a), 0], [0, 0, 0]], 0.04, "gold", { glow: 0.5 });
  const R = r === null ? 1 : Math.pow((p.n1 * Math.cos(a) - p.n2 * Math.cos(M.rad(r))) / (p.n1 * Math.cos(a) + p.n2 * Math.cos(M.rad(r))), 2);
  S.path([[0, 0, 0], [L * Math.sin(a), L * Math.cos(a), 0]], 0.012 + 0.03 * R, "gold", { a: 0.4 + 0.6 * R });
  if (r !== null) { const b = M.rad(r); S.path([[0, 0, 0], [2.4 * Math.sin(b), -2.4 * Math.cos(b), 0]], 0.035, "gold", { glow: 0.4, a: 0.95 }); S.label([2.2 * Math.sin(b), -2.4 * Math.cos(b) - 0.3, 0], "折射角 " + L3fmt(r) + "°", "gold"); }
  else S.label([0, -0.6, 0], "全反射", "bad");
  S.label([-L * Math.sin(a), L * Math.cos(a) + 0.35, 0], "入射角 " + L3fmt(p.deg) + "°", "ink"); return { at: [0, 0, 0] }; } };
