/* Virtual lab in three dimensions: a small WebGL renderer and 3D scenes for the experiments where depth helps.
   The same scene is shown on the lab page ("立体" view, turned with a finger) and in AR glasses, where in the
   glasses' left-right 3D mode each eye gets its own camera, so the ball, the orbit or the spiral stands in the air.
   A scene is built from the experiment's own values with the same LABMATH formulas as the flat drawing.
   Loaded in name order after lab.js (LABMATH); nothing here touches the page until it is called. */
const LAB3D = {};
const LAB3D_COL = { ink: [0.93, 0.95, 0.92], dim: [0.55, 0.62, 0.6], mint: [0.45, 0.9, 0.74], hot: [1, 0.55, 0.3], blue: [0.4, 0.62, 1], bad: [1, 0.38, 0.36],
  gold: [1, 0.82, 0.38], violet: [0.72, 0.56, 1], glass: [0.6, 0.85, 1], steel: [0.72, 0.76, 0.8], wood: [0.86, 0.66, 0.42], earth: [0.3, 0.55, 0.95], green: [0.45, 0.85, 0.45] };

/* ---- building a scene ---- */
function lab3dBuilder() {
  const items = [], labels = [], col = c => typeof c === "string" ? (LAB3D_COL[c] || LAB3D_COL.ink) : c;
  const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], len = a => Math.hypot(a[0], a[1], a[2]), cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
  const norm = a => { const l = len(a) || 1; return [a[0] / l, a[1] / l, a[2] / l]; }, sc = (a, s) => [a[0] * s, a[1] * s, a[2] * s];
  const ok = (...v) => v.every(a => Array.isArray(a) ? a.every(Number.isFinite) : Number.isFinite(a));
  /* an orthonormal frame whose y axis points along d */
  function frame(d) { const y = norm(d), ref = Math.abs(y[1]) < 0.9 ? [0, 1, 0] : [1, 0, 0], x = norm(cross(ref, y)), z = cross(x, y); return [x, y, z]; }
  /* columns of a model matrix (x, y, z scaled, then position) */
  const mat = (x, y, z, p) => [x[0], x[1], x[2], 0, y[0], y[1], y[2], 0, z[0], z[1], z[2], 0, p[0], p[1], p[2], 1];
  const S = {
    items, labels,
    ball(p, r, c, o = {}) { if (ok(p, r) && r > 0) items.push({ mesh: "sphere", m: mat([r, 0, 0], [0, r, 0], [0, 0, r], p), c: col(c), a: o.a ?? 1, glow: o.glow || 0 }); },
    blob(p, rs, c, o = {}) { if (ok(p, rs)) items.push({ mesh: "sphere", m: mat([rs[0], 0, 0], [0, rs[1], 0], [0, 0, rs[2]], p), c: col(c), a: o.a ?? 1, glow: o.glow || 0 }); },
    rod(a, b, r, c, o = {}) { if (!ok(a, b, r)) return; const d = sub(b, a), L = len(d); if (L < 1e-9 || r <= 0) return; const [x, , z] = frame(d); items.push({ mesh: "cyl", m: mat(sc(x, r), d, sc(z, r), a), c: col(c), a: o.a ?? 1, glow: o.glow || 0 }); },
    cone(a, b, r, c, o = {}) { if (!ok(a, b, r)) return; const d = sub(b, a), L = len(d); if (L < 1e-9) return; const [x, , z] = frame(d); items.push({ mesh: "cone", m: mat(sc(x, r), d, sc(z, r), a), c: col(c), a: o.a ?? 1, glow: o.glow || 0 }); },
    arrow(a, b, r, c, o) { if (!ok(a, b, r)) return; const d = sub(b, a), L = len(d); if (L < 1e-6) return; const head = Math.min(L * 0.4, r * 4.5), m = [b[0] - d[0] / L * head, b[1] - d[1] / L * head, b[2] - d[2] / L * head]; S.rod(a, m, r, c, o); S.cone(m, b, r * 2.4, c, o); },
    /* a box: centre, half sizes, turned by `ry` around the vertical and `rz` around the depth axis (radians) */
    box(p, h, c, o = {}) { if (!ok(p, h)) return; const ry = o.ry || 0, rz = o.rz || 0, rx = o.rx || 0, cy = Math.cos(ry), sy = Math.sin(ry), cz = Math.cos(rz), sz = Math.sin(rz), cx = Math.cos(rx), sx = Math.sin(rx);
      /* R = Ry * Rz * Rx */
      const rot = v => { let [x, y, z] = v; [y, z] = [y * cx - z * sx, y * sx + z * cx]; [x, y] = [x * cz - y * sz, x * sz + y * cz]; [x, z] = [x * cy + z * sy, -x * sy + z * cy]; return [x, y, z]; };
      items.push({ mesh: "cube", m: mat(sc(rot([1, 0, 0]), h[0]), sc(rot([0, 1, 0]), h[1]), sc(rot([0, 0, 1]), h[2]), p), c: col(c), a: o.a ?? 1, glow: o.glow || 0 }); },
    /* a tube along points; with `fade` the start is dimmer than the end (a trail) */
    path(pts, r, c, o = {}) { const p = pts.filter(q => ok(q)); if (p.length >= 2 && r > 0) items.push({ mesh: "tube", pts: p, r, c: col(c), a: o.a ?? 1, glow: o.glow || 0, fade: o.fade || 0, closed: !!o.closed }); },
    ring(p, R, r, c, o = {}) { const n = o.n || 64, ax = o.axis || "y", pts = []; for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2, u = R * Math.cos(a), v = R * Math.sin(a); pts.push(ax === "y" ? [p[0] + u, p[1], p[2] + v] : ax === "z" ? [p[0] + u, p[1] + v, p[2]] : [p[0], p[1] + u, p[2] + v]); } S.path(pts, r, c, { ...o, closed: true }); },
    /* a floor of thin lines */
    grid(half, step, y = 0, c = "dim", o = {}) { const v = []; for (let x = -half; x <= half + 1e-9; x += step) { v.push([x, y, -half], [x, y, half], [-half, y, x], [half, y, x]); } items.push({ mesh: "lines", v, c: col(c), a: o.a ?? 0.35 }); },
    lines(v, c, o = {}) { if (v.length >= 2) items.push({ mesh: "lines", v: v.filter(q => ok(q)), c: col(c), a: o.a ?? 0.6 }); },
    /* a surface over x-z: fn(x, z) -> [height, colour] */
    surface(x0, x1, z0, z1, nx, nz, fn, o = {}) { const v = [], cs = []; for (let j = 0; j <= nz; j++) for (let i = 0; i <= nx; i++) { const x = x0 + (x1 - x0) * i / nx, z = z0 + (z1 - z0) * j / nz, [y, cc] = fn(x, z); v.push([x, ok(y) ? y : 0, z]); cs.push(col(cc)); }
      items.push({ mesh: "surf", v, cs, nx, nz, a: o.a ?? 1, glow: o.glow || 0 }); },
    edges(p, h, c = "glass", o = {}) { const v = [], X = [-1, 1]; for (const a of X) for (const b of X) { v.push([p[0] - h[0], p[1] + a * h[1], p[2] + b * h[2]], [p[0] + h[0], p[1] + a * h[1], p[2] + b * h[2]], [p[0] + a * h[0], p[1] - h[1], p[2] + b * h[2]], [p[0] + a * h[0], p[1] + h[1], p[2] + b * h[2]], [p[0] + a * h[0], p[1] + b * h[1], p[2] - h[2]], [p[0] + a * h[0], p[1] + b * h[1], p[2] + h[2]]); } S.lines(v, c, { a: o.a ?? 0.7 }); },
    label(p, text, c = "ink", o = {}) { if (ok(p)) labels.push({ p, text: String(text), c: col(c), big: !!o.big }); },
  };
  return S;
}

/* the scene for an experiment now: null when this one has none */
function lab3dScene(id, v, t) { const def = LAB3D[id]; if (!def || !v) return null; const S = lab3dBuilder(); let cam;
  try { cam = def.build(v, t || 0, S, LABMATH) || {}; } catch (e) { return null; }
  return { items: S.items, labels: S.labels, cam: { d: 9, yaw: 0.5, pitch: 0.32, at: [0, 1, 0], spin: 0.06, ...def.cam, ...cam } }; }

/* ---- the experiments ---- */
const L3fmt = (x, d = 2) => { if (!isFinite(x)) return "—"; const a = Math.abs(x); return a >= 1000 ? Math.round(x).toLocaleString("en") : a >= 100 ? x.toFixed(0) : a >= 10 ? x.toFixed(1) : +x.toFixed(d) + ""; };
const L3tri = x => { x = ((x % 2) + 2) % 2; return x < 1 ? x : 2 - x; };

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

LAB3D.fringe = { cam: { d: 11, yaw: 0.5, pitch: 0.6 }, build(p, t, S, M) {
  const wl = 0.35 + (p.nm - 380) / 370 * 0.35, d = Math.min(2.2, 0.25 + p.d * 2.2), cc = M.wavelengthColor(p.nm).map(x => x / 255), lift = Math.max(0.35, ...cc), col = cc.map(x => Math.min(1, x / lift * 0.9 + 0.08));
  const k = 2 * Math.PI / wl, ph = t * 3, s1 = [-3, 0, -d / 2], s2 = [-3, 0, d / 2];
  S.box([-3, 0.2, 0], [0.06, 0.45, 2.8], "steel", { a: 0.85 });
  S.surface(-2.9, 3, -2.6, 2.6, 70, 52, (x, z) => { const r1 = Math.hypot(x - s1[0], z - s1[2]), r2 = Math.hypot(x - s2[0], z - s2[2]), y = 0.18 * (Math.cos(k * r1 - ph) / Math.sqrt(r1 + 0.3) + Math.cos(k * r2 - ph) / Math.sqrt(r2 + 0.3)), b = 0.1 + 0.75 * Math.min(1, Math.abs(y) * 3.2);
    return [y, [col[0] * b, col[1] * b, col[2] * b]]; }, { a: 0.95 });
  const sp = M.fringe(p.nm, p.d, p.L); for (let i = 0; i < 60; i++) { const z = -2.6 + 5.2 * i / 59, r1 = Math.hypot(6, z + d / 2), r2 = Math.hypot(6, z - d / 2), I = Math.cos(k * (r1 - r2) / 2) ** 2; S.box([3.15, 0.15 + I * 0.5, z], [0.03, 0.15 + I * 0.5, 0.045], col, { a: 0.3 + 0.7 * I, glow: I * 0.5 }); }
  S.label([2.6, 1.7, 0], "条纹间距 " + L3fmt(sp) + " mm", "gold"); return { at: [0, 0, 0] }; } };

LAB3D.circle = { cam: { d: 9, yaw: 1.0, pitch: 0.22 }, build(p, t, S, M) {
  const a = M.rad(p.deg), R = 1.6, c = [Math.cos(a) * R, Math.sin(a) * R, 0];
  S.ring([0, 0, 0], R, 0.02, "dim", { axis: "z" }); S.rod([-2.2, 0, 0], [2.2, 0, 0], 0.01, "dim", { a: 0.6 }); S.rod([0, -2.2, 0], [0, 2.2, 0], 0.01, "dim", { a: 0.6 });
  S.rod([0, 0, 0], c, 0.03, "ink"); S.ball(c, 0.1, "hot", { glow: 0.5 }); S.rod([c[0], 0, 0], c, 0.03, "mint"); S.rod([0, 0, 0], [c[0], 0, 0], 0.03, "blue");
  /* the angle drawn out along the depth: the point's height traces the sine curve, its side the cosine */
  const hel = [], k = 0.7; for (let i = 0; i <= 200; i++) { const b = Math.min(a, Math.max(-a, 0)) + (a >= 0 ? 1 : -1) * Math.abs(a) * i / 200; hel.push([Math.cos(b) * R, Math.sin(b) * R, -b * k]); }
  if (Math.abs(a) > 0.01) S.path(hel, 0.02, "gold", { a: 0.85 }); const sw = []; for (let i = 0; i <= 200; i++) { const b = a * i / 200; sw.push([2.6, Math.sin(b) * R, -b * k]); } if (Math.abs(a) > 0.01) S.path(sw, 0.025, "mint");
  S.label([c[0], c[1] + 0.4, 0], "sin " + L3fmt(Math.sin(a), 3) + "　cos " + L3fmt(Math.cos(a), 3), "ink"); return { at: [0.4, 0, -Math.abs(a) * k / 2] }; } };

LAB3D.gears = { cam: { d: 8, yaw: 0.3, pitch: 0.5 }, build(p, t, S) {
  const m = 0.07, r1 = p.z1 * m / 2, r2 = p.z2 * m / 2, kfit = 3.6 / Math.max(3.6, r1 + r2) , R1 = r1 * kfit, R2 = r2 * kfit, w = Math.min(p.rpm, 120) / 60 * 2 * Math.PI * 0.25, a1 = w * t, a2 = -a1 * p.z1 / p.z2 + Math.PI / p.z2;
  const gear = (x, R, z, a, c) => { S.rod([x, -0.15, 0], [x, 0.15, 0], R * 0.94, c, { a: 0.95 }); S.rod([x, -0.4, 0], [x, 0.4, 0], Math.max(0.06, R * 0.12), "steel");
    const tw = Math.min(0.35, Math.PI * R / z * 0.55), th = Math.min(0.25, R * 0.12); for (let i = 0; i < Math.min(z, 160); i++) { const b = a + i * 2 * Math.PI / z; S.box([x + Math.cos(b) * (R * 0.94 + th / 2), 0, Math.sin(b) * (R * 0.94 + th / 2)], [th / 2 + 0.01, 0.15, tw / 2], c, { ry: -b }); }
    S.rod([x, 0.16, 0], [x + Math.cos(a) * R * 0.8, 0.16, Math.sin(a) * R * 0.8], 0.03, "gold"); };
  const x1 = -(R1 + R2) / 2 + 0, x2 = x1 + R1 + R2 + 0.06; gear(x1, R1, p.z1, a1, "mint"); gear(x2, R2, p.z2, a2, "hot");
  S.label([x1, 0.8, 0], p.z1 + " 齿", "mint"); S.label([x2, 0.8, 0], p.z2 + " 齿　慢 " + L3fmt(p.z2 / p.z1) + " 倍", "hot"); return { at: [0, 0, 0] }; } };

LAB3D.arm = { cam: { d: 8, yaw: 0.6, pitch: 0.25 }, build(p, t, S, M) {
  const l1 = 1.2 * 1.4, l2 = 0.9 * 1.4, r = M.fk(l1, l2, p.t1, p.t2), base = [0, 0.5, 0], e = [r.ex, 0.5 + r.ey, 0], h = [r.x, 0.5 + r.y, 0];
  S.rod([0, 0, 0], [0, 0.4, 0], 0.55, "steel"); S.ball(base, 0.22, "ink"); S.rod(base, e, 0.13, "mint"); S.ball(e, 0.17, "ink"); S.rod(e, h, 0.1, "mint");
  S.ball(h, 0.12, "gold"); if (p.load > 0) { const s = 0.12 + 0.08 * Math.cbrt(p.load); S.box([h[0], h[1] - 0.12 - s, 0], [s, s, s], "hot"); S.label([h[0], h[1] - 2 * s - 0.5, 0], p.load + " kg", "hot"); }
  S.grid(4, 0.5, 0); return { at: [0.6, 1.2, 0] }; } };

LAB3D.solar = { cam: { d: 12, yaw: 0.8, pitch: 0.2 }, build(p, t, S, M) {
  const irr = [1000, 500, 150][p.sky], P = M.solar(p.A, p.eff / 100, p.sun, p.tilt) * irr / 1000, sa = M.rad(p.sun), ta = M.rad(p.tilt), sun = [-5 * Math.cos(sa), 5 * Math.sin(sa) + 0.2, -1];
  S.grid(4, 0.5, 0); S.ball(sun, 0.45, "gold", { glow: 1 }); const c = [0.6, 0.8, 0];
  S.box(c, [1.1, 0.04, 1.3], "blue", { rz: ta, glow: 0.15 }); S.rod([0.6, 0, 0], [0.6, 0.78, 0], 0.05, "steel");
  const n = [-Math.sin(ta), Math.cos(ta), 0]; S.arrow(c, [c[0] + n[0] * 1.4, c[1] + n[1] * 1.4, 0], 0.03, "mint");
  if (p.sun > 0) for (const z of [-0.8, 0, 0.8]) { const d = [c[0] - sun[0], c[1] - sun[1], z - sun[2]], L = Math.hypot(...d); S.path([[sun[0] + d[0] / L * 0.6, sun[1] + d[1] / L * 0.6, sun[2] + d[2] / L * 0.6], [c[0], c[1], z]], 0.015, "gold", { a: [0.9, 0.55, 0.25][p.sky] }); }
  S.label([c[0], 2.2, 0], "发电 " + L3fmt(P) + " W", "gold"); return { at: [-1, 2.2, 0] }; } };

LAB3D.beam = { cam: { d: 8, yaw: 0.5, pitch: 0.25 }, build(p, t, S, M) {
  const E = [200e9, 69e9, 11e9, 70e9][p.mat], r = M.beam(p.F, p.L, p.b / 1000, p.h / 1000, E), span = 5, hh = Math.max(0.05, p.h / 300 * 0.35), bw = Math.max(0.08, p.b / 300 * 0.6), sag = Math.min(1.2, r.defl / p.L * 60 + (r.defl > 0 ? 0.02 : 0)), n = 30;
  const col = ["steel", "steel", "wood", [0.35, 0.35, 0.4]][p.mat];
  for (let i = 0; i < n; i++) { const x0 = -span / 2 + span * i / n, x1 = -span / 2 + span * (i + 1) / n, y = x => 1.2 - sag * (1 - (2 * x / span) ** 2), ym = (y(x0) + y(x1)) / 2;
    S.box([(x0 + x1) / 2, ym, 0], [(x1 - x0) / 2 + 0.005, hh, bw], col, { rz: Math.atan2(y(x1) - y(x0), x1 - x0) }); }
  for (const s of [-1, 1]) S.cone([s * span / 2, 0, 0], [s * span / 2, 1.2 - hh, 0], 0.3, "dim");
  S.arrow([0, 3, 0], [0, 1.25 + hh - sag, 0], 0.05, "hot"); S.label([0, 3.3, 0], "下弯 " + L3fmt(r.defl * 1000) + " mm", "gold"); return { at: [0, 1.2, 0] }; } };

LAB3D.lift = { cam: { d: 9, yaw: 0.9, pitch: 0.3 }, build(p, t, S, M) {
  const rho = 1.225 * Math.exp(-p.h / 8.5), L = M.lift(rho, p.v, p.S, M.cl(p.aoa)), W = p.m * 1000 * 9.81, a = M.rad(p.aoa), span = 3 + Math.min(5, Math.sqrt(p.S) * 0.6);
  S.box([0, 1.5, 0], [0.7, 0.06, span / 2], "steel", { rz: a, glow: 0.1 }); S.blob([-0.2, 1.5, 0], [1.6, 0.22, 0.22], "steel", { a: 0.6 });
  const flow = Math.min(1, p.v / 150); for (let i = 0; i < 7; i++) { const z = -span / 2 + span * i / 6, pts = []; for (let k = 0; k <= 30; k++) { const x = -3 + 6 * k / 30, bend = Math.exp(-x * x) * 0.3 * Math.sin(a) * 4; pts.push([x, 1.5 + 0.35 + bend * (x > 0 ? -1 : 0.5), z]); } S.path(pts, 0.012, "glass", { a: 0.25 + 0.5 * flow }); }
  const sc = 2 / Math.max(L, W); S.arrow([0, 1.6, 0], [0, 1.6 + L * sc, 0], 0.05, L >= W ? "mint" : "gold"); S.arrow([0.25, 1.4, 0], [0.25, 1.4 - W * sc, 0], 0.05, "hot");
  S.label([0, 1.9 + L * sc, 0], "升力 " + L3fmt(L / 1000) + " kN", "mint"); S.label([0.25, 1.1 - W * sc, 0], "重力 " + L3fmt(W / 1000) + " kN", "hot"); return { at: [0, 1.5, 0] }; } };

LAB3D.satellite = { cam: { d: 9, yaw: 0.4, pitch: 0.35 }, build(p, t, S, M) {
  const Re = 6371, R = 1.6, rr = R * (Re + p.h) / Re, sc = Math.min(1, 4.2 / rr), Rs = R * sc, Ro = rr * sc, per = 2 * Math.PI * Math.sqrt(((Re + p.h) * 1e3) ** 3 / 3.986e14), a = t * 2 * Math.PI / Math.max(6, Math.min(30, per / 600));
  S.ball([0, 0, 0], Rs, "earth", { glow: 0.12 }); S.ring([0, 0, 0], Rs * 1.02, 0.01, "glass", { a: 0.3 });
  const tilt = 0.35, P = b => [Ro * Math.cos(b), Ro * Math.sin(b) * Math.sin(tilt), Ro * Math.sin(b) * Math.cos(tilt)], ring = []; for (let i = 0; i <= 96; i++) ring.push(P(i / 96 * Math.PI * 2)); S.path(ring, 0.012, "mint", { a: 0.7, closed: true });
  const s = P(a), pw = 0.12 + Math.min(0.5, Math.sqrt(p.panel) * 0.12); S.box(s, [0.1, 0.1, 0.1], "gold", { glow: 0.3 }); S.box([s[0], s[1] + pw + 0.1, s[2]], [0.02, pw, 0.1], "blue"); S.box([s[0], s[1] - pw - 0.1, s[2]], [0.02, pw, 0.1], "blue");
  S.label([s[0], s[1] + 2 * pw + 0.4, s[2]], "绕一圈 " + L3fmt(per / 60) + " 分钟", "gold"); return { at: [0, 0, 0] }; } };

LAB3D.drone = { cam: { d: 5.5, yaw: 0.6, pitch: 0.38 }, build(p, t, S) {
  const total = p.frame + p.payload + p.S * p.mah * 0.0075, lift = 4 * p.tmax, ratio = lift / total, R = 0.25 + Math.min(1, p.inch / 30) * 0.7, arm = R * 1.25 + 0.2, hover = ratio > 1, y = 1.4 + (hover ? 0.12 * Math.sin(t * 2) : -0.6);
  S.box([0, y, 0], [0.35, 0.12, 0.35], "steel"); S.grid(3, 0.5, 0);
  for (let i = 0; i < 4; i++) { const b = Math.PI / 4 + i * Math.PI / 2, m = [Math.cos(b) * arm, y + 0.05, Math.sin(b) * arm]; S.rod([0, y, 0], m, 0.05, "steel"); S.rod([m[0], y - 0.05, m[2]], [m[0], y + 0.15, m[2]], 0.08, "ink");
    const spin = (i % 2 ? 1 : -1) * t * (hover ? 18 : 2); for (const k of [0, Math.PI]) { const q = spin + k; S.box([m[0] + Math.cos(q) * R / 2, y + 0.17, m[2] + Math.sin(q) * R / 2], [R / 2, 0.01, 0.04], "mint", { ry: -q, a: 0.85 }); }
    S.ring([m[0], y + 0.17, m[2]], R, 0.008, "mint", { a: 0.35, n: 32 }); }
  if (p.payload > 0) { const s = 0.12 + Math.cbrt(p.payload / 1000) * 0.12; S.rod([0, y - 0.12, 0], [0, y - 0.4, 0], 0.01, "dim"); S.box([0, y - 0.4 - s, 0], [s, s, s], "hot"); }
  S.label([0, y + 0.8, 0], "推重比 " + L3fmt(ratio) + (hover ? "" : "　飞不起来"), hover ? "gold" : "bad"); return { at: [0, 1.3, 0] }; } };

/* ---- drawing it ---- */
const G3D = (() => {
  const mul = (a, b) => { const o = new Array(16); for (let c = 0; c < 4; c++) for (let r = 0; r < 4; r++) { let s = 0; for (let k = 0; k < 4; k++) s += a[k * 4 + r] * b[c * 4 + k]; o[c * 4 + r] = s; } return o; };
  const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
  const nrm = a => { const l = Math.hypot(a[0], a[1], a[2]) || 1; return [a[0] / l, a[1] / l, a[2] / l]; };
  function look(eye, at, up) { const z = nrm(sub(eye, at)), x = nrm(cross(up, z)), y = cross(z, x); return [x[0], y[0], z[0], 0, x[1], y[1], z[1], 0, x[2], y[2], z[2], 0, -dot(x, eye), -dot(y, eye), -dot(z, eye), 1]; }
  /* an off-axis frustum: each eye looks straight ahead, and the two pictures agree at the distance `focus` */
  function frustum(fovy, aspect, n, f, shift) { const top = n * Math.tan(fovy / 2), bot = -top, right = top * aspect + shift, left = -top * aspect + shift;
    return [2 * n / (right - left), 0, 0, 0, 0, 2 * n / (top - bot), 0, 0, (right + left) / (right - left), (top + bot) / (top - bot), -(f + n) / (f - n), -1, 0, 0, -2 * f * n / (f - n), 0]; }
  /* the camera for one eye: -1 left, 0 middle, 1 right; `sep` is the distance between the eyes in scene units */
  function camera(cam, aspect, eye, sep) { const cp = Math.cos(cam.pitch), dir = [cp * Math.sin(cam.yaw), Math.sin(cam.pitch), cp * Math.cos(cam.yaw)], at = cam.at, pos = [at[0] + dir[0] * cam.d, at[1] + dir[1] * cam.d, at[2] + dir[2] * cam.d];
    const right = nrm(cross([0, 1, 0], dir)), o = eye * sep / 2, e = [pos[0] + right[0] * o, pos[1] + right[1] * o, pos[2] + right[2] * o], t = [at[0] + right[0] * o, at[1] + right[1] * o, at[2] + right[2] * o];
    const n = 0.1, P = frustum(cam.fov || 0.7, aspect, n, 200, -o * n / cam.d); return { V: look(e, t, [0, 1, 0]), P, eye: e }; }

  /* unit meshes: [positions, normals, indices] */
  function sphere(nu = 20, nv = 14) { const p = [], n = [], i = []; for (let v = 0; v <= nv; v++) for (let u = 0; u <= nu; u++) { const th = v / nv * Math.PI, ph = u / nu * Math.PI * 2, x = Math.sin(th) * Math.cos(ph), y = Math.cos(th), z = Math.sin(th) * Math.sin(ph); p.push(x, y, z); n.push(x, y, z); }
    for (let v = 0; v < nv; v++) for (let u = 0; u < nu; u++) { const a = v * (nu + 1) + u, b = a + nu + 1; i.push(a, b, a + 1, a + 1, b, b + 1); } return [p, n, i]; }
  function cyl(cone, k = 18) { const p = [], n = [], i = []; for (let s = 0; s <= k; s++) { const a = s / k * Math.PI * 2, c = Math.cos(a), si = Math.sin(a), ny = cone ? 0.7 : 0; p.push(c, 0, si, cone ? 0 : c, 1, cone ? 0 : si); n.push(c, ny, si, c, ny, si); }
    for (let s = 0; s < k; s++) { const a = s * 2; i.push(a, a + 1, a + 2, a + 2, a + 1, a + 3); }
    const cap = (y, up) => { const base = p.length / 3; p.push(0, y, 0); n.push(0, up, 0); for (let s = 0; s <= k; s++) { const a = s / k * Math.PI * 2; p.push(Math.cos(a), y, Math.sin(a)); n.push(0, up, 0); } for (let s = 0; s < k; s++) i.push(base, base + 1 + s, base + 2 + s); };
    cap(0, -1); if (!cone) cap(1, 1); return [p, n, i]; }
  function cube() { const p = [], n = [], i = []; const F = [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]];
    for (const f of F) { const a = f[0] ? [0, 1, 0] : [1, 0, 0], b = cross(f, a), base = p.length / 3; for (const [s, t] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) { p.push(f[0] + a[0] * s + b[0] * t, f[1] + a[1] * s + b[1] * t, f[2] + a[2] * s + b[2] * t); n.push(...f); } i.push(base, base + 1, base + 2, base, base + 2, base + 3); }
    return [p, n, i]; }
  function tube(pts, r, closed, fade) { const k = 10, p = [], n = [], c = [], i = [], N = pts.length; let ref = null;
    for (let j = 0; j < N; j++) { const a = pts[Math.max(0, j - 1)], b = pts[Math.min(N - 1, j + 1)], d = nrm(sub(closed && (j === 0 || j === N - 1) ? (j === 0 ? pts[1] : pts[0]) : b, closed && j === 0 ? pts[N - 1] : a));
      if (!ref) ref = Math.abs(d[1]) < 0.9 ? [0, 1, 0] : [1, 0, 0]; let x = nrm(cross(ref, d)); if (!isFinite(x[0])) x = [1, 0, 0]; const y = cross(d, x); ref = y;
      const f = fade ? 0.15 + 0.85 * j / (N - 1) : 1;
      for (let s = 0; s <= k; s++) { const ang = s / k * Math.PI * 2, cs = Math.cos(ang), sn = Math.sin(ang), q = [x[0] * cs + y[0] * sn, x[1] * cs + y[1] * sn, x[2] * cs + y[2] * sn]; p.push(pts[j][0] + q[0] * r, pts[j][1] + q[1] * r, pts[j][2] + q[2] * r); n.push(...q); c.push(f, f, f); } }
    const M = closed ? N : N - 1; for (let j = 0; j < M; j++) { const j2 = (j + 1) % N; for (let s = 0; s < k; s++) { const a = j * (k + 1) + s, b = j2 * (k + 1) + s; i.push(a, b, a + 1, a + 1, b, b + 1); } }
    return [p, n, i, c]; }
  function surf(o) { const p = [], n = [], c = [], i = [], W = o.nx + 1; for (const q of o.v) p.push(...q); for (const q of o.cs) c.push(...q);
    for (let j = 0; j <= o.nz; j++) for (let x = 0; x <= o.nx; x++) { const at = (a, b) => o.v[Math.max(0, Math.min(o.nz, b)) * W + Math.max(0, Math.min(o.nx, a))], dx = sub(at(x + 1, j), at(x - 1, j)), dz = sub(at(x, j + 1), at(x, j - 1)); n.push(...nrm(cross(dz, dx))); }
    for (let j = 0; j < o.nz; j++) for (let x = 0; x < o.nx; x++) { const a = j * W + x, b = a + W; i.push(a, b, a + 1, a + 1, b, b + 1); } return [p, n, i, c]; }

  const VS = "attribute vec3 p;attribute vec3 n;attribute vec3 c;uniform mat4 M,VP;uniform vec3 eye;varying vec3 vn,vc,vw;void main(){vec4 w=M*vec4(p,1.);vw=w.xyz;" +
    "vec3 a=M[0].xyz,b=M[1].xyz,d=M[2].xyz;vn=n.x*a/max(dot(a,a),1e-12)+n.y*b/max(dot(b,b),1e-12)+n.z*d/max(dot(d,d),1e-12);vc=c;gl_Position=VP*w;}";
  const FS = "precision mediump float;uniform vec3 col,eye;uniform float alpha,glow,unlit;varying vec3 vn,vc,vw;void main(){vec3 base=col*vc;if(unlit>.5){gl_FragColor=vec4(base,alpha);return;}" +
    "vec3 N=normalize(vn),V=normalize(eye-vw);if(dot(N,V)<0.)N=-N;vec3 L1=normalize(vec3(.5,.9,.6)),L2=normalize(vec3(-.7,.2,-.4));float d=max(dot(N,L1),0.)*.75+max(dot(N,L2),0.)*.25;" +
    "float h=pow(max(dot(N,normalize(L1+V)),0.),40.);float rim=pow(1.-max(dot(N,V),0.),2.5);vec3 o=base*(.28+.72*d)+vec3(h*.35)+base*rim*.45;o=mix(o,base*1.1,glow);gl_FragColor=vec4(o,alpha);}";

  function create(canvas) {
    let gl = null; try { gl = canvas.getContext("webgl", { antialias: true, alpha: true, premultipliedAlpha: false, preserveDrawingBuffer: true }) || canvas.getContext("experimental-webgl"); } catch (e) { gl = null; }
    if (!gl) return null;
    const sh = (type, src) => { const s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s); return s; }, prog = gl.createProgram();
    gl.attachShader(prog, sh(gl.VERTEX_SHADER, VS)); gl.attachShader(prog, sh(gl.FRAGMENT_SHADER, FS)); gl.linkProgram(prog); if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) return null; gl.useProgram(prog);
    const A = { p: gl.getAttribLocation(prog, "p"), n: gl.getAttribLocation(prog, "n"), c: gl.getAttribLocation(prog, "c") }, U = {}; for (const k of ["M", "VP", "eye", "col", "alpha", "glow", "unlit"]) U[k] = gl.getUniformLocation(prog, k);
    const ext = gl.getExtension("OES_element_index_uint");
    const upload = (m, buf) => { buf = buf || { p: gl.createBuffer(), n: gl.createBuffer(), c: gl.createBuffer(), i: gl.createBuffer() }; gl.bindBuffer(gl.ARRAY_BUFFER, buf.p); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(m[0]), gl.DYNAMIC_DRAW);
      gl.bindBuffer(gl.ARRAY_BUFFER, buf.n); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(m[1]), gl.DYNAMIC_DRAW); if (m[3]) { gl.bindBuffer(gl.ARRAY_BUFFER, buf.c); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(m[3]), gl.DYNAMIC_DRAW); }
      const big = m[0].length / 3 > 65535 && ext; gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, buf.i); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, big ? new Uint32Array(m[2]) : new Uint16Array(m[2]), gl.DYNAMIC_DRAW); buf.count = m[2].length; buf.type = big ? gl.UNSIGNED_INT : gl.UNSIGNED_SHORT; buf.vc = !!m[3]; return buf; };
    const units = { sphere: upload(sphere()), cyl: upload(cyl(false)), cone: upload(cyl(true)), cube: upload(cube()) }, pool = []; let used = 0;
    const lineBuf = gl.createBuffer(), I4 = [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1];
    function bind(buf) { gl.bindBuffer(gl.ARRAY_BUFFER, buf.p); gl.enableVertexAttribArray(A.p); gl.vertexAttribPointer(A.p, 3, gl.FLOAT, false, 0, 0); gl.bindBuffer(gl.ARRAY_BUFFER, buf.n); gl.enableVertexAttribArray(A.n); gl.vertexAttribPointer(A.n, 3, gl.FLOAT, false, 0, 0);
      if (buf.vc) { gl.bindBuffer(gl.ARRAY_BUFFER, buf.c); gl.enableVertexAttribArray(A.c); gl.vertexAttribPointer(A.c, 3, gl.FLOAT, false, 0, 0); } else { gl.disableVertexAttribArray(A.c); gl.vertexAttrib3f(A.c, 1, 1, 1); }
      gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, buf.i); }
    /* draw a scene into the part (x, y, w, h) of the canvas for one eye; returns where each label lands */
    function draw(scene, view, eye, sep, bg) { const { x, y, w, h } = view; gl.viewport(x, y, w, h); gl.enable(gl.SCISSOR_TEST); gl.scissor(x, y, w, h);
      gl.clearColor(bg[0], bg[1], bg[2], bg[3]); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT); gl.enable(gl.DEPTH_TEST); gl.enable(gl.BLEND); gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA);
      const C = camera(scene.cam, w / h, eye, sep), VP = mul(C.P, C.V); gl.uniformMatrix4fv(U.VP, false, VP); gl.uniform3fv(U.eye, C.eye); used = 0;
      const one = it => { gl.uniform3fv(U.col, it.c || [1, 1, 1]); gl.uniform1f(U.alpha, it.a); gl.uniform1f(U.glow, it.glow || 0); gl.uniform1f(U.unlit, it.mesh === "lines" ? 1 : 0);
        if (it.mesh === "lines") { gl.uniformMatrix4fv(U.M, false, I4); gl.bindBuffer(gl.ARRAY_BUFFER, lineBuf); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(it.v.flat()), gl.DYNAMIC_DRAW); gl.enableVertexAttribArray(A.p); gl.vertexAttribPointer(A.p, 3, gl.FLOAT, false, 0, 0);
          gl.disableVertexAttribArray(A.n); gl.vertexAttrib3f(A.n, 0, 1, 0); gl.disableVertexAttribArray(A.c); gl.vertexAttrib3f(A.c, 1, 1, 1); gl.drawArrays(gl.LINES, 0, it.v.length); return; }
        let buf; if (it.mesh === "tube" || it.mesh === "surf") { if (!it._m) it._m = it.mesh === "tube" ? tube(it.pts, it.r, it.closed, it.fade) : surf(it); buf = upload(it._m, pool[used]); pool[used++] = buf; gl.uniformMatrix4fv(U.M, false, I4); if (it.mesh === "surf") gl.uniform3fv(U.col, [1, 1, 1]); }
        else { buf = units[it.mesh]; gl.uniformMatrix4fv(U.M, false, it.m); }
        bind(buf); gl.drawElements(gl.TRIANGLES, buf.count, buf.type, 0); };
      const solid = scene.items.filter(i => i.a >= 0.999), clear = scene.items.filter(i => i.a < 0.999);
      gl.depthMask(true); solid.forEach(one); gl.depthMask(false); clear.forEach(one); gl.depthMask(true); gl.disable(gl.SCISSOR_TEST);
      return scene.labels.map(l => { const p = l.p, cx = VP[0] * p[0] + VP[4] * p[1] + VP[8] * p[2] + VP[12], cy = VP[1] * p[0] + VP[5] * p[1] + VP[9] * p[2] + VP[13], cw = VP[3] * p[0] + VP[7] * p[1] + VP[11] * p[2] + VP[15];
        return cw > 0 ? { ...l, x: (cx / cw * 0.5 + 0.5) * w, y: (1 - (cy / cw * 0.5 + 0.5)) * h } : null; }).filter(Boolean); }
    return { gl, draw, lost: () => gl.isContextLost() };
  }
  return { create, camera };
})();

/* Puts a live 3D view of an experiment in `box`: one picture, or one for each eye (`opts.sbs`), with the labels
   drawn as text on top. `get()` returns {id, vals} each frame; a drag turns the camera; it turns slowly by itself. */
function lab3dView(box, get, opts = {}) {
  if (typeof document === "undefined") return null;
  const cv = document.createElement("canvas"), ov = document.createElement("canvas"); cv.className = "l3d-gl"; ov.className = "l3d-text";
  for (const c of [cv, ov]) Object.assign(c.style, { position: "absolute", inset: "0", width: "100%", height: "100%", display: "block" }); ov.style.pointerEvents = "none";
  box.append(cv, ov); const R = G3D.create(cv); if (!R) { cv.remove(); ov.remove(); return null; }
  let raf = 0, alive = true, yaw = 0, pitch = 0, zoom = 1, drag = null, t0 = performance.now(), lastIn = 0, key = "";
  const st = { get sbs() { return !!(typeof opts.sbs === "function" ? opts.sbs() : opts.sbs); } };
  if (opts.turn !== false) { cv.style.touchAction = "none"; cv.style.cursor = "grab";
    cv.addEventListener("pointerdown", e => { drag = [e.clientX, e.clientY, yaw, pitch]; lastIn = performance.now(); try { cv.setPointerCapture(e.pointerId); } catch (err) { /* old browsers */ } });
    cv.addEventListener("pointermove", e => { if (!drag) return; yaw = drag[2] - (e.clientX - drag[0]) / 160; pitch = Math.max(-0.5, Math.min(0.9, drag[3] + (e.clientY - drag[1]) / 200)); lastIn = performance.now(); });
    for (const ev of ["pointerup", "pointercancel"]) cv.addEventListener(ev, () => { drag = null; });
    cv.addEventListener("wheel", e => { e.preventDefault(); zoom = Math.max(0.5, Math.min(2.2, zoom * (e.deltaY > 0 ? 1.08 : 0.93))); lastIn = performance.now(); }, { passive: false }); }
  /* turned from elsewhere (the phone turning the model in the glasses): eased toward, and the slow turn pauses for a while */
  const far = { yaw: 0, pitch: 0, zoom: 1, n: -1 }; let last = 0;
  function frame(now) { if (!alive) return; raf = requestAnimationFrame(frame); const dt = Math.min(0.1, last ? (now - last) / 1000 : 0.016); last = now; if (document.hidden || !box.isConnected) return;
    const dpr = Math.min(2, window.devicePixelRatio || 1), W = Math.round(box.clientWidth * dpr), H = Math.round(box.clientHeight * dpr); if (!W || !H) return;   /* hidden: nothing to draw */
    const g = get(); if (!g || !g.id) return; const k = g.id; if (k !== key) { key = k; yaw = 0; pitch = 0; zoom = 1; t0 = now; }
    const sc = lab3dScene(g.id, g.vals, (now - t0) / 1000); if (!sc) return;
    if (cv.width !== W || cv.height !== H) { cv.width = ov.width = W; cv.height = ov.height = H; }
    const rv = opts.view ? opts.view() : null; if (rv && rv.n !== far.n) { if (far.n !== -1) lastIn = now; far.n = rv.n; } const ease = 1 - Math.exp(-dt * 10);
    if (rv) { far.yaw += ((rv.yaw || 0) - far.yaw) * ease; far.pitch += ((rv.pitch || 0) - far.pitch) * ease; far.zoom += ((rv.zoom || 1) - far.zoom) * ease; }
    const idle = now - lastIn > 4000 && !(rv && rv.auto === false), spin = opts.spin === false ? 0 : sc.cam.spin; if (idle && spin && !matchMedia("(prefers-reduced-motion: reduce)").matches) yaw += spin * dt * (opts.spinBoost || 1);
    sc.cam = { ...sc.cam, fov: opts.fov || sc.cam.fov, yaw: sc.cam.yaw + yaw + far.yaw + Math.sin(now / 9000) * 0.12 * (idle ? 1 : 0), pitch: Math.max(-0.3, Math.min(1.2, sc.cam.pitch + pitch + far.pitch + (opts.tilt || 0))), d: sc.cam.d * zoom * far.zoom * (opts.zoom || 1) };
    const bg = opts.bg ? opts.bg() : [0, 0, 0, 0], sbs = st.sbs, depth = opts.depth ? opts.depth() : 1, sep = sc.cam.d * 0.035 * depth, x = ov.getContext("2d");
    x.setTransform(1, 0, 0, 1, 0, 0); x.clearRect(0, 0, W, H);
    const eyes = opts.eye ? [[opts.eye, 0, W]] : sbs ? [[-1, 0, W / 2], [1, W / 2, W / 2]] : [[0, 0, W]];
    for (const [e, ox, w] of eyes) { const labels = R.draw(sc, { x: Math.round(ox), y: 0, w: Math.round(w), h: H }, e, sep, bg);
      const fs = Math.max(12 * dpr, Math.min(H, w) * (opts.text || 0.045)); x.font = "600 " + fs + "px " + (opts.font || "system-ui,'PingFang SC','Microsoft YaHei',sans-serif"); x.textAlign = "center"; x.textBaseline = "middle";
      for (const l of labels) { const tx = ox + l.x, ty = l.y; if (l.x < -50 || l.x > w + 50) continue; const c = l.c.map(v => Math.round(v * 255)), m = x.measureText(l.text).width;
        x.fillStyle = opts.plate || "rgba(0,0,0,.55)"; x.beginPath(); if (x.roundRect) x.roundRect(tx - m / 2 - fs * 0.4, ty - fs * 0.72, m + fs * 0.8, fs * 1.44, fs * 0.5); else x.rect(tx - m / 2 - fs * 0.4, ty - fs * 0.72, m + fs * 0.8, fs * 1.44); x.fill();
        x.fillStyle = "rgb(" + c.join(",") + ")"; x.fillText(l.text, tx, ty); } }
    if (opts.onFrame) opts.onFrame(); }
  raf = requestAnimationFrame(frame);
  return { stop() { alive = false; cancelAnimationFrame(raf); try { const x = R.gl.getExtension("WEBGL_lose_context"); if (x) x.loseContext(); } catch (e) { /* already gone */ } cv.remove(); ov.remove(); }, canvas: cv, get gl() { return R.gl; } };
}
