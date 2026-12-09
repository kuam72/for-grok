/* 3D models (made to look real) for: projectile, pendulum, orbit, collide, lever, resonance, gas, lorentz, lens, snell.
   Each is the real demonstration on a lab bench: a spring launcher clamped at the end of a table, a steel bob on a
   wire from a retort stand, a satellite over the Earth, gliders on an air track, a lever with hooked weights, a spring
   driven by a motor and crank, a glass gas cylinder with a piston, a fine-beam tube between copper coils, an optical
   bench with a candle, a lens and a screen, a laser and glass blocks on an optical disc. Built from the experiment's
   own values with the same LABMATH formulas as the flat drawing; parts from lab3d_parts.js (used only inside build,
   because that file is loaded after this one). */

/* a slow formula's answer, kept for the last few inputs so a frame does not work it out again (the answer is only read) */
const L3e_keep = (() => { const m = new Map(); return (key, fn) => { if (m.has(key)) return m.get(key); const v = fn(); m.set(key, v); if (m.size > 16) m.delete(m.keys().next().value); return v; }; })();
/* a round step (1, 2 or 5 times a power of ten) at least x: the spacing of the marks on a tape or a rail */
const L3e_step = x => { const e = Math.pow(10, Math.floor(Math.log10(Math.max(1e-9, x)))), f = x / e; return (f <= 1 ? 1 : f <= 2 ? 2 : f <= 5 ? 5 : 10) * e; };
/* every k-th point of a long list (and the last), so a path stays light to draw */
const L3e_thin = (pts, most) => { const k = Math.max(1, Math.ceil(pts.length / most)); return pts.filter((q, i) => i % k === 0 || i === pts.length - 1); };
/* a flat ring with sharp edges (a coil, a lens holder, a flange, a slotted weight): radii r0…r1, width w along `axis` from p */
const L3e_ring = (S, p, axis, r0, r1, w, c, o = {}) => S.lathe(p, [[r0, 0], [r1, 0], [r1, 0], [r1, w], [r1, w], [r0, w], [r0, w], [r0, 0]], c, { seg: 64, ...o, axis });
const L3e_DARK = [0.1, 0.1, 0.11];   /* printed scale lines */

/* ---- projectile: a spring launcher at the end of a lab table ---- */
LAB3D.projectile = { cam: { d: 12.5, yaw: 0.3, pitch: 0.2 }, build(p, t, S, M) {
  const f = L3e_keep("fl" + [p.v0, p.deg, p.g, p.k, p.h0], () => M.flight(p.v0, p.deg, p.g, p.k, p.h0)), ideal = p.k > 0 ? L3e_keep("fl" + [p.v0, p.deg, p.g, 0, p.h0], () => M.flight(p.v0, p.deg, p.g, 0, p.h0)) : null;
  const span = Math.max(f.R, f.H * 1.6, 1e-6), s = 8 / span, x0 = -4, P = q => [x0 + q[0] * s, q[1] * s, 0], yL = p.h0 * s, a = M.rad(p.deg), u = [Math.cos(a), Math.sin(a), 0];
  const L0 = [x0, yL, 0], along = (k, z = 0) => [x0 + u[0] * k, yL + u[1] * k, z], fy = -1.3, xa = x0 + 0.13, xe = 4.9;
  /* the room floor, and a long beech table whose top is the ground the ball lands on */
  S.floor(8.5, fy, "bench", { at: [0.4, fy, 0] });
  S.box([(xa + xe) / 2, -0.06, 0], [(xe - xa) / 2, 0.06, 0.9], "wood", { color: [0.78, 0.6, 0.4], bev: 0.02 });
  S.box([(xa + xe) / 2, -0.17, -0.8], [(xe - xa) / 2 - 0.3, 0.05, 0.02], "steel", { bev: 0.01 });
  for (const x of [xa + 0.3, xe - 0.3]) for (const z of [-0.74, 0.74]) S.box([x, (fy - 0.12) / 2, z], [0.045, (-0.12 - fy) / 2, 0.045], "steel", { bev: 0.012 });
  /* the launcher's own stand on the floor: a cast-iron foot and a square aluminium column, a clamp at the launch height
     (the launcher is drawn 1.5 times its real size against the table, so it can be seen) */
  const k = 1.5, xc = x0 - 0.66 * k, zc = -0.13 * k, ctop = Math.max(yL + 0.32 * k, 0.3);
  S.box([xc, fy + 0.04, zc], [0.4, 0.04, 0.4], "iron", { bev: 0.015 }); S.box([xc, (fy + 0.08 + ctop) / 2, zc], [0.06, (ctop - fy - 0.08) / 2, 0.06], "alu", { bev: 0.012 });
  S.box([xc, yL, zc], [0.1 * k, 0.09 * k, 0.1 * k], "alu", { bev: 0.025 }); S.rod([xc - 0.1 * k, yL, zc], [xc - 0.2 * k, yL, zc], 0.025 * k, "steel"); S.rod([xc - 0.2 * k, yL - 0.07 * k, zc], [xc - 0.2 * k, yL + 0.07 * k, zc], 0.018 * k, "steel");
  /* the mounting plate: a quarter disc behind the barrel with a printed angle scale; the barrel's tail points at the angle */
  const pz = -0.12 * k, plate = [[0.07 * k, 0.07 * k], [-0.56 * k, 0.07 * k]], card = [[0, 0]];
  for (let j = 0; j <= 9; j++) { const q = Math.PI * (1 + j / 18); plate.push([0.56 * k * Math.cos(q), 0.56 * k * Math.sin(q)]); card.push([0.5 * k * Math.cos(q), 0.5 * k * Math.sin(q)]); } plate.push([0.07 * k, -0.56 * k]);
  S.extrude([x0, yL, pz], plate, 0.024 * k, "alu", { bev: 0.008 }); S.extrude([x0, yL, pz + 0.0125 * k + 0.001], card, 0.002, "paper", { bev: 0 });
  for (let j = 0; j <= 9; j++) { const q = Math.PI * (1 + j / 18), l = (j % 3 === 0 ? 0.08 : 0.045) * k; S.box([x0 + (0.5 * k - l / 2) * Math.cos(q), yL + (0.5 * k - l / 2) * Math.sin(q), pz + 0.0125 * k + 0.003], [l / 2, 0.006, 0.001], L3e_DARK, { rz: q, bev: 0 }); }
  S.box([(xc + x0 - 0.52 * k) / 2, yL + 0.035 * k, pz], [(x0 - 0.52 * k - xc) / 2, 0.03 * k, 0.014 * k], "alu");
  S.rod([x0, yL, pz - 0.03 * k], [x0, yL, 0.1 * k], 0.022 * k, "chrome"); S.rod([x0, yL, 0.1 * k], [x0, yL, 0.15 * k], 0.055 * k, "alu", { tex: 1 });
  /* the barrel: blue anodised tube, black muzzle ring and bore, a slot along its side, the spring plunger and its pull cord */
  const blue = [0.17, 0.32, 0.62]; S.rod(along(-0.82 * k), along(0.0), 0.075 * k, blue, { rough: 0.3 }); S.rod(along(-0.005), along(0.07 * k), 0.083 * k, [0.12, 0.12, 0.13], { rough: 0.35 });
  S.rod(along(0.066 * k), along(0.072 * k), 0.05 * k, [0.02, 0.02, 0.02], { bev: 0 }); S.box(along(-0.42 * k, 0.072 * k), [0.24 * k, 0.014 * k, 0.006 * k], [0.04, 0.04, 0.05], { rz: a, bev: 0.004 });
  S.rod(along(-0.87 * k), along(-0.8 * k), 0.082 * k, "alu"); S.rod(along(-1.02 * k), along(-0.87 * k), 0.018 * k, "chrome"); S.ball(along(-1.03 * k), 0.03 * k, "chrome");
  const cord = along(-1.03 * k); S.path([cord, [cord[0] - 0.03 * k, cord[1] - 0.14 * k, 0.02 * k], [cord[0] - 0.01 * k, cord[1] - 0.3 * k, 0.05 * k]], 0.008 * k, [0.88, 0.72, 0.2], { ov: false, rough: 0.7 });
  /* the measuring tape along the front of the table, zero at the launch point, with a mark every round number of metres */
  const zt = 0.66, xT = xe - 0.4, stepM = L3e_step((xT - x0) / s / 10);
  S.box([(xa + xT) / 2, 0.004, zt], [(xT - xa) / 2, 0.003, 0.055], [0.9, 0.72, 0.14], { rough: 0.45, bev: 0.002 }); S.box([xa - 0.01, -0.03, zt], [0.008, 0.04, 0.05], "brass", { bev: 0.003 });
  for (let k = 1; x0 + k * stepM * s < xT - 0.05 && k < 40; k++) S.box([x0 + k * stepM * s, 0.0075, zt - 0.015], [0.006, 0.0015, 0.035], L3e_DARK, { bev: 0 });
  S.box([xT + 0.16, 0.13, zt], [0.17, 0.13, 0.075], [0.86, 0.66, 0.1], { rough: 0.4, bev: 0.06 }); S.box([xT + 0.16, 0.13, zt], [0.172, 0.06, 0.077], [0.16, 0.16, 0.17], { rough: 0.7, bev: 0.02 });
  /* the trajectory (a mark), the airless one for comparison, and where the ball lands: a sheet of paper with its mark */
  S.path(L3e_thin(f.pts, 160).map(P), 0.028, "mint");
  let iend = null; if (ideal) { const vis = []; for (const q of ideal.pts) { const w = P(q); if (w[0] > xe + 0.3 || w[1] > 6.5) break; vis.push(w); } if (vis.length > 1) { S.path(L3e_thin(vis, 120), 0.018, "dim", { a: 0.6 }); iend = vis[vis.length - 1]; } }
  const T = f.T, sp = Math.max(0.3, T / 3), tt = Math.min((t * sp) % (T + 1.2 * sp), T); let q = f.pts[f.pts.length - 1]; for (const r of f.pts) if (r[2] >= tt) { q = r; break; }
  const xL = x0 + f.R * s; S.box([xL, 0.003, 0], [0.34, 0.003, 0.26], "paper", { bev: 0.002 }); if (tt >= T) S.rod([xL, 0.004, 0], [xL, 0.0075, 0], 0.045, [0.08, 0.08, 0.09], { bev: 0 });
  S.ball(P(q), 0.1, "chrome"); S.arrow(along(0.12 * k), along(1.4), 0.03, "blue");
  const top = f.pts.reduce((m, r) => r[1] > m[1] ? r : m, f.pts[0]);
  S.label(P(top), "最高 " + L3fmt(f.H) + " m", "gold"); S.label([xL, 0.01, 0.1], "落地 " + L3fmt(f.R) + " m", "mint");
  if (iend) S.label(iend, "没有空气时 " + L3fmt(ideal.R) + " m", "dim");
  return { at: [0.2, Math.max(0.5, Math.min(2.6, (f.H * s + fy) / 2 + 0.5)), 0] }; } };

/* ---- pendulum: a steel bob on a thin wire from a clamp on a retort stand, a clear protractor behind the pivot ---- */
LAB3D.pendulum = { cam: { d: 7.6, yaw: 0.62, pitch: 0.12 }, build(p, t, S, M) {
  const r = M.pendulum(p.L, p.g, p.deg), span = p.b > 0 ? Math.max(20, r.exact * 3) : r.exact * 3, tt = t % span, dt = Math.max(0.002, span / 8000), n = Math.floor(tt / dt); let th = M.rad(p.deg), w = 0;
  for (let i = 0; i < n; i++) { w += (-p.g / p.L * Math.sin(th) - p.b * w) * dt; th += w * dt; }
  const len = 1.2 + Math.min(3, p.L) / 3 * 2.3, top = [0, 4.35, 0], d = [Math.sin(th), -Math.cos(th), 0], bob = [len * d[0], top[1] + len * d[1], 0], br = 0.19;
  S.floor(4.5, 0); L3P.stand(S, 0, -1.3, 4.8); L3P.clamp(S, [0, top[1], -1.3], [0, top[1], -0.05], 0.045);
  /* the pivot: a small block on the arm, a pin, the wire clamped on it */
  S.box([0, top[1], -0.03], [0.065, 0.06, 0.045], "alu", { bev: 0.015 }); S.rod([0, top[1], -0.03], [0, top[1], 0.04], 0.016, "chrome"); S.ball([0, top[1], 0.04], 0.022, "brass");
  /* a clear acrylic protractor hanging behind the pivot: a scale line every 10 degrees, longer every 30 */
  const R = 0.62, sh = [[R, 0.08], [-R, 0.08]]; for (let k = 0; k <= 24; k++) { const q = Math.PI + Math.PI * k / 24; sh.push([R * Math.cos(q), R * Math.sin(q)]); }
  S.extrude([0, top[1], -0.09], sh, 0.012, "glass", { op: 0.16, color: [0.9, 0.95, 1], bev: 0.004 }); S.path(sh.slice(2), 0.006, "glassedge", { ov: false });
  for (let k = 0; k <= 18; k++) { const q = Math.PI + Math.PI * k / 18, l = k % 3 === 0 ? 0.1 : 0.055; S.box([(R - 0.015 - l / 2) * Math.cos(q), top[1] + (R - 0.015 - l / 2) * Math.sin(q), -0.082], [l / 2, 0.005, 0.0012], L3e_DARK, { rz: q, bev: 0 }); }
  /* the steel wire and the chrome bob with its brass neck */
  const neck = [bob[0] - d[0] * (br + 0.05), bob[1] - d[1] * (br + 0.05), 0];
  S.path([[0, top[1], 0.02], neck], 0.0075, "steel"); S.rod([bob[0] - d[0] * br * 0.8, bob[1] - d[1] * br * 0.8, 0], neck, 0.03, "brass"); S.ball(bob, br, "chrome");
  /* marks: the arc it swings through and the line it hangs along at rest */
  const a0 = M.rad(p.deg), arc = []; for (let k = 0; k <= 48; k++) { const q = -a0 + 2 * a0 * k / 48; arc.push([len * Math.sin(q), top[1] - len * Math.cos(q), 0]); } S.path(arc, 0.012, "dim", { a: 0.55 });
  S.rod([0, top[1] - 0.05, 0.005], [0, top[1] - len - 0.3, 0.005], 0.006, "dim", { a: 0.4 });
  S.label([0, top[1] + 0.07, 0], "周期 " + r.exact.toFixed(3) + " s", "gold"); S.label([0, top[1] - len * 0.55, 0], "摆长 " + L3fmt(p.L) + " m", "ink");
  S.label([R * 0.7, top[1] - R * 0.7, -0.08], "与公式相差 " + ((r.exact / r.small - 1) * 100).toFixed(2) + " %", p.deg > 20 || p.b > 0 ? "hot" : "mint");
  const yTop = Math.max(top[1] + 0.45, top[1] - len * Math.cos(a0) + 0.4), yLow = Math.min(0, top[1] - len - 0.3);
  return { at: [0, (yTop + yLow) / 2, -0.3], d: Math.max(7.2, (yTop - yLow) * 1.3) }; } };

/* ---- orbit: a satellite round the Earth; the orbit's size is to scale (400 km up), seen from a little above ---- */
/* a satellite flying in the flat (x-z) plane: a body wrapped in gold foil, two solar wings along its track tipped
   outward so they face you on the near side, and a dish toward the Earth; th is the direction it flies, down the way to
   the Earth; it is drawn much bigger than a real one would be at this scale, or it could not be seen */
const L3e_sat = (S, c, th, s, down) => {
  const hd = [Math.cos(th), 0, -Math.sin(th)], at = k => [c[0] + hd[0] * k * s, c[1], c[2] + hd[2] * k * s];
  S.box(c, [0.075 * s, 0.065 * s, 0.065 * s], "gold", { ry: th, rough: 0.42, tex: 3, bev: 0.012 * s }); S.box(c, [0.078 * s, 0.03 * s, 0.067 * s], [0.85, 0.86, 0.88], { ry: th, rough: 0.3, bev: 0.004 * s });
  for (const sg of [-1, 1]) { S.rod(at(sg * 0.075), at(sg * 0.16), 0.008 * s, "alu"); S.box(at(sg * 0.4), [0.23 * s, 0.005 * s, 0.1 * s], "solar", { rx: 1.1, ry: th, ts: 9 / s, bev: 0.003 * s }); }
  S.lathe([c[0] + down[0] * 0.065 * s, c[1] + down[1] * 0.065 * s, c[2]], [[0, 0], [0.035 * s, 0.004 * s], [0.06 * s, 0.016 * s], [0.058 * s, 0.019 * s], [0.032 * s, 0.008 * s], [0, 0.004 * s]], "ceramic", { axis: down, seg: 24 }); };
LAB3D.orbit = { cam: { d: 10.5, yaw: 0, pitch: 0.5, spin: 0 }, build(p, t, S, M) {
  const o = L3e_keep("orb" + p.k, () => M.orbit(p.k)), Re = 0.941, sc = 2.4 / Math.max(1, Math.min(o.rmax, 3)), P = q => [q[1] * sc, 0, q[0] * sc], crash = o.bound && o.rmin < Re;
  let pts = o.pts; if (crash) { const i = pts.findIndex(q => Math.hypot(q[0], q[1]) < Re); if (i > 0) pts = pts.slice(0, i + 1); }
  { const i = pts.findIndex(q => Math.hypot(q[0], q[1]) * sc > 7); if (i > 1) pts = pts.slice(0, i); }
  /* the flight starts on the side facing you (in front of the Earth); a closed orbit starts a little before that point and
     goes round slowly (about 22 s for the 92-minute circle), so for the first ten seconds it crosses in front of the Earth */
  const N = pts.length, i = crash ? Math.min(N - 1, Math.floor(t * 32) % (N + 30)) : !o.bound ? Math.floor(t * 60) % N : ((Math.floor(t * 14 * Math.sqrt(N / 315)) - 60) % N + N) % N, pos = P(pts[i]), nx = P(pts[Math.min(N - 1, i + 1)]), pv = P(pts[Math.max(0, i - 1)]);
  let hd = [nx[0] - pv[0], 0, nx[2] - pv[2]]; const hl = Math.hypot(hd[0], hd[2]); hd = hl > 1e-9 ? [hd[0] / hl, 0, hd[2] / hl] : [1, 0, 0];
  const rl = Math.hypot(pos[0], pos[2]) || 1, down = [-pos[0] / rl, 0, -pos[2] / rl];
  /* the Earth turning slowly, with its thin glowing air */
  L3P.planet(S, [0, 0, 0], Re * sc, "earth", 0.6 + t * 0.05);
  S.path(L3e_thin(pts, 300).map(P), 0.022, crash ? "bad" : "mint", { a: 0.85, closed: o.bound && !crash && N === o.pts.length && o.period <= 60 });
  const tr = []; if (o.bound && !crash && i < 50) for (let k = N - 50 + i; k < N; k++) tr.push(pts[k]); for (let k = Math.max(0, i - 50); k <= i; k++) tr.push(pts[k]);
  const trail = L3e_thin(tr, 26).map(P); if (trail.length > 2) S.path(trail, 0.04, "gold", { fade: 1, a: 0.8 });
  L3e_sat(S, pos, Math.atan2(-hd[2], hd[0]), 1.25, down); S.arrow([pos[0] + hd[0] * 0.15, pos[1] + 0.12, pos[2] + hd[2] * 0.15], [pos[0] + hd[0] * 1.1, pos[1] + 0.12, pos[2] + hd[2] * 1.1], 0.022, "blue");
  /* coming down: the air in front of it glows as it burns in */
  if (crash && rl < Re * sc * 1.05) L3P.flame(S, [pos[0] + hd[0] * 0.09, pos[1], pos[2] + hd[2] * 0.09], [-hd[0], 0.05, -hd[2]], 0.45, 0.09, t, [1, 0.5, 0.2]);
  S.label(pos, "速度 " + (p.k * 7.67).toFixed(2) + " km/s", "mint");
  const head = [0, Re * sc + 0.75, 0];
  if (crash) S.label(head, "坠落 最低点离地 " + (o.rmin * 6771 - 6371).toFixed(0) + " 公里", "bad", { free: true });
  else if (!o.bound) S.label(head, "逃逸：飞走了，不再回来", "gold", { free: true });
  else { S.label(head, Math.abs(p.k - 1) < 0.004 ? "圆轨道" : "椭圆轨道 最远 " + (o.rmax * 6771).toFixed(0) + " km", "mint", { free: true });
    S.label(P(pts[Math.floor(N * 0.75)]), "绕一圈 " + (o.period / (2 * Math.PI) * 92.4).toFixed(0) + " 分钟", "gold"); }
  /* a long thin ellipse is narrower than the circle: come closer so it still fills the view */
  const wide = pts.reduce((m, q) => Math.max(m, Math.abs(q[1]) * sc), Re * sc), closed = o.bound && !crash;
  return { at: [0, 0.1, closed ? (1 - Math.min(o.rmax, 3)) * sc / 2 : 0], d: 10.5 * (closed ? Math.max(0.72, Math.min(1, wide / 2.55)) : 1) }; } };

/* ---- collide: two gliders on an aluminium air track ---- */
/* the track's cross-section (a triangle with a flat top) and a glider's, an upside-down V riding on the two faces */
const L3e_TRACK = [[-0.27, 0], [0.27, 0], [0.27, 0.06], [0.04, 0.31], [-0.04, 0.31], [-0.27, 0.06]].map(q => [q[0] * 1.5, q[1] * 1.5]);
const L3e_GLIDE = [[0.21, 0.143], [0.238, 0.169], [0.077, 0.344], [0.077, 0.37], [-0.077, 0.37], [-0.077, 0.344], [-0.238, 0.169], [-0.21, 0.143], [-0.049, 0.318], [0.049, 0.318]].map(q => [q[0] * 1.5, q[1] * 1.5]);
/* a glider at x with half length hl, anodised colour col, n slotted brass weights on its peg, and a bumper on one end
   (side +1 or -1): a spring-steel loop when the hit is springy, a rubber pad when partly, a lump of putty when they stick */
const L3e_glider = (S, x, y0, hl, col, n, side, e) => {
  S.extrude([x, y0, 0], L3e_GLIDE, 2 * (hl - 0.07), col, { ry: Math.PI / 2, metal: 1, rough: 0.45, bev: 0.01 });
  S.box([x, y0 + 0.585, 0], [hl - 0.1, 0.03, 0.15], col, { metal: 1, rough: 0.45, bev: 0.012 });
  S.rod([x, y0 + 0.61, 0], [x, y0 + 0.7 + n * 0.055, 0], 0.024, "chrome");
  for (let k = 0; k < n; k++) L3e_ring(S, [x, y0 + 0.615 + k * 0.055, 0], [0, 1, 0], 0.027, 0.16, 0.051, "brass", { seg: 32 });
  const xe = x + side * (hl - 0.07), yb = y0 + 0.45;
  if (e > 0.6) S.path([[xe, yb, -0.1], [xe + side * 0.05, yb, -0.075], [xe + side * 0.07, yb, 0], [xe + side * 0.05, yb, 0.075], [xe, yb, 0.1]], 0.011, "steel", { cap: true });
  else if (e > 0.15) S.box([xe + side * 0.035, yb, 0], [0.035, 0.07, 0.1], [0.22, 0.22, 0.24], { rough: 0.85, bev: 0.015 });
  else S.blob([xe + side * 0.035, yb, 0], [0.04, 0.065, 0.08], [0.62, 0.55, 0.45], { rough: 0.9 }); };
LAB3D.collide = { cam: { d: 8.6, yaw: 0.3, pitch: 0.3 }, build(p, t, S, M) {
  const c = M.collide(p.m1, p.v1, p.m2, p.v2, p.e), r1 = 0.45 + 0.12 * Math.cbrt(p.m1), r2 = 0.45 + 0.12 * Math.cbrt(p.m2), x1 = -1.75, x2 = 0.95, Lh = 3.1, gap = x2 - x1 - r1 - r2, rel = p.v1 - p.v2, y0 = 0.52;
  /* played so that the hit comes about two seconds in, and the whole run repeats every six seconds */
  const tHit = rel > 1e-9 ? gap / rel : Infinity, sp = isFinite(tHit) ? Math.max(0.05, Math.min(3, tHit / 2)) : 0.4, tau = (t % 6) * sp, after = tau >= tHit;
  let a = after ? x1 + p.v1 * tHit + c.u1 * (tau - tHit) : x1 + p.v1 * tau, b = after ? x2 + p.v2 * tHit + c.u2 * (tau - tHit) : x2 + p.v2 * tau;
  if (after && p.e === 0) b = a + r1 + r2; a = Math.max(-Lh + 0.08 + r1, Math.min(Lh - 0.08 - r1, a)); b = Math.max(-Lh + 0.08 + r2, Math.min(Lh - 0.08 - r2, b));
  S.floor(5, 0);
  /* the track: the triangular aluminium extrusion on a box beam, levelling feet, end blocks with rubber bands, the air hose */
  S.extrude([0, y0, 0], L3e_TRACK, 2 * Lh, "alu", { ry: Math.PI / 2, bev: 0.015, color: [0.64, 0.65, 0.67], rough: 0.55 }); S.box([0, y0 - 0.08, 0], [Lh, 0.08, 0.2], "alu", { color: [0.7, 0.71, 0.73], bev: 0.012 });
  for (const x of [-(Lh - 0.7), Lh - 0.7]) { S.box([x, 0.31, 0], [0.06, 0.06, 0.06], "iron"); S.box([x, 0.2, 0], [0.08, 0.05, 0.46], "iron", { bev: 0.015 });
    for (const z of [-0.38, 0.38]) { S.rod([x, 0.02, z], [x, 0.16, z], 0.018, "chrome"); S.rod([x, 0, z], [x, 0.03, z], 0.06, "rubber"); } }
  for (const sg of [-1, 1]) { const xe = sg * (Lh + 0.02); S.box([xe, y0 + 0.2, 0], [0.025, 0.3, 0.42], "alu", { bev: 0.01 });
    for (const z of [-0.28, 0.28]) S.rod([xe - sg * 0.02, y0 + 0.5, z], [xe - sg * 0.02, y0 + 0.62, z], 0.018, "chrome");
    S.path([[xe - sg * 0.02, y0 + 0.58, -0.28], [xe - sg * 0.09, y0 + 0.58, 0], [xe - sg * 0.02, y0 + 0.58, 0.28]], 0.013, [0.7, 0.28, 0.16], { ov: false, rough: 0.7 }); }
  S.tube([[Lh + 0.04, y0 + 0.08, 0], [Lh + 0.3, y0 + 0.06, 0], [Lh + 0.55, y0 - 0.1, 0.15], [Lh + 0.68, 0.07, 0.5], [Lh + 0.75, 0.07, 1.1]], 0.065, [0.34, 0.35, 0.37], { rough: 0.6 });
  /* the two gliders, with as many brass weights as kilograms (up to ten) */
  const n1 = Math.max(1, Math.min(10, Math.round(p.m1))), n2 = Math.max(1, Math.min(10, Math.round(p.m2)));
  L3e_glider(S, a, y0, r1, [0.24, 0.4, 0.5], n1, 1, p.e); L3e_glider(S, b, y0, r2, [0.6, 0.3, 0.18], n2, -1, p.e);
  const va = after ? c.u1 : p.v1, vb = after ? c.u2 : p.v2, ya = y0 + 0.9 + Math.max(n1, n2) * 0.055;
  if (Math.abs(va) > 0.05) S.arrow([a, ya, 0], [a + va * 0.18, ya, 0], 0.028, "blue"); if (Math.abs(vb) > 0.05) S.arrow([b, ya, 0], [b + vb * 0.18, ya, 0], 0.028, "blue");
  S.label([a, y0 + 0.62, 0.15], p.m1 + " kg  " + L3fmt(va) + " m/s", "mint"); S.label([b, y0 + 0.3, 0.2], p.m2 + " kg  " + L3fmt(vb) + " m/s", "hot");
  const head = [0, ya + 1.3, 0];
  if (rel <= 1e-9) S.label(head, "追不上，不会相撞", "gold", { free: true });
  else if (after) S.label(head, "碰撞后 动能损失 " + ((1 - c.k1 / c.k0) * 100).toFixed(1) + " %", "gold", { free: true }); else S.label(head, "碰撞前", "dim", { free: true });
  return { at: [0, 0.85, 0] }; } };

/* ---- lever: an aluminium lever on a pivot pin, hooked weights hanging from it ---- */
LAB3D.lever = { cam: { d: 8.6, yaw: 0.38, pitch: 0.16 }, build(p, t, S) {
  const t1 = p.m1 * p.d1, t2 = p.m2 * p.d2, bal = Math.abs(t1 - t2) / Math.max(t1, t2) < 0.03, tilt = bal ? 0 : (t2 > t1 ? -1 : 1) * 0.2, sx = 1.6, Hp = 2.45, half = 2 * sx + 0.25;
  const cs = Math.cos(tilt), sn = Math.sin(tilt), B = (d, yl = 0, z = 0) => [d * cs - yl * sn, Hp + d * sn + yl * cs, z];
  S.floor(5.5, 0);
  /* the stand behind the lever: an iron foot, a chrome column, a boss and the pin the lever turns on */
  S.box([0, 0.045, -0.36], [0.62, 0.045, 0.34], "iron", { bev: 0.02 }); S.rod([0, 0.09, -0.36], [0, Hp + 0.2, -0.36], 0.045, "chrome"); S.ball([0, Hp + 0.2, -0.36], 0.05, "chrome");
  S.box([0, Hp, -0.36], [0.09, 0.09, 0.09], "alu", { bev: 0.02 }); S.rod([0, Hp, -0.36], [0, Hp, 0.09], 0.022, "chrome"); L3e_ring(S, [0, Hp, 0.045], [0, 0, 1], 0.022, 0.06, 0.05, "brass", { seg: 6 });
  /* the lever: a brushed aluminium bar with a scale every 0.25 m, and the knurled balance nuts on its ends */
  S.box(B(0), [half, 0.075, 0.035], "alu", { rz: tilt, bev: 0.012 });
  for (let k = -8; k <= 8; k++) { const l = k % 4 === 0 ? 0.05 : 0.028; S.box(B(k * 0.25 * sx, 0.075 - l, 0.0365), [0.006, l, 0.001], L3e_DARK, { rz: tilt, bev: 0 }); }
  for (const sg of [-1, 1]) { S.rod(B(sg * half), B(sg * (half + 0.22)), 0.014, "steel"); S.rod(B(sg * (half + 0.1)), B(sg * (half + 0.17)), 0.045, "brass"); }
  /* a weight hangs from a wire loop round the bar; its size grows with the cube root of the mass */
  const hang = (d, m, mat, col) => { const h = 0.34 + 0.36 * Math.cbrt(m / 10), loop = []; for (let k = 0; k < 12; k++) { const q = k / 12 * Math.PI * 2; loop.push(B(d, 0.088 * Math.cos(q), 0.05 * Math.sin(q))); }
    S.path(loop, 0.008, "steel", { closed: true }); const hp = B(d, -0.088), eye = hp[1] - 0.12, base = eye - h * 1.2104;
    S.path([hp, [hp[0], hp[1] - 0.03, 0], [hp[0], eye + 0.01, 0]], 0.007, "steel"); L3P.weight(S, [hp[0], base, 0], h, mat);
    S.label([hp[0] + h * 0.36, base + h * 0.45, 0], m + " kg", col); };
  hang(-p.d1 * sx, p.m1, "brass", "mint"); hang(p.d2 * sx, p.m2, "steel", "hot");
  const tq = v => L3fmt(v * 9.81);
  S.label([0, Hp + 0.12, 0.04], (bal ? "平衡 力矩 " + tq(t1) + " = " + tq(t2) : (t1 > t2 ? "左边沉下去 力矩 " + tq(t1) + " > " + tq(t2) : "右边沉下去 力矩 " + tq(t1) + " < " + tq(t2))) + " N·m", bal ? "mint" : "gold");
  return { at: [0, 1.5, 0] }; } };

/* ---- resonance: a spring and a hooked weight shaken from above by a motor, a disc and a slotted yoke ---- */
LAB3D.resonance = { cam: { d: 8.6, yaw: 0.72, pitch: 0.12 }, build(p, t, S, M) {
  const r = p.f / p.f0, A = M.resonance(r, p.z), amp = Math.min(1.6, 0.18 * A), ph = Math.atan2(2 * p.z * r, 1 - r * r), w = 2 * Math.PI * Math.min(p.f, 2.5) * 0.6;
  const wt = w * t, drive = 0.18 * Math.sin(wt), y0 = 2.1, y = y0 + amp * Math.sin(wt - ph), cy = 5.15, top = 4.4 + drive;
  S.floor(4.5, 0); L3P.stand(S, -1.05, -0.22, 5.8); L3P.clamp(S, [-1.05, cy, -0.22], [-0.44, cy, -0.22], 0.05);
  /* the drive: the motor behind an aluminium plate turns a disc; the disc's pin slides in a slotted yoke (a Scotch yoke),
     so the rod below moves up and down as a pure sine of the motor's turning */
  S.box([0, cy - 0.1, -0.22], [0.45, 0.55, 0.02], "alu", { bev: 0.01 }); L3P.motor(S, [0, cy, -0.74], [0, 0, 1], 0.17, 0.5);
  S.rod([0, cy, -0.15], [0, cy, -0.11], 0.26, "alu", { tex: 1 }); S.rod([0, cy, -0.115], [0, cy, -0.1], 0.05, "brass");
  S.box([0.12 * Math.cos(wt), cy + 0.12 * Math.sin(wt), -0.108], [0.09, 0.012, 0.002], [0.7, 0.12, 0.08], { rz: wt, bev: 0 });
  const px = 0.18 * Math.cos(wt), py = cy + drive; S.rod([px, py, -0.11], [px, py, 0.05], 0.028, "chrome");
  for (const sg of [-1, 1]) { S.box([0, py + sg * 0.05, 0], [0.34, 0.02, 0.035], "steel", { bev: 0.006 }); S.box([sg * 0.36, py, 0], [0.02, 0.07, 0.035], "steel", { bev: 0.006 }); }
  S.rod([0, py - 0.07, 0], [0, top, 0], 0.024, "chrome"); S.box([0, 4.62, 0], [0.07, 0.05, 0.07], "brass", { bev: 0.012 }); S.box([0, 4.62, -0.11], [0.035, 0.025, 0.09], "alu");
  S.ring([0, top - 0.04, 0], 0.035, 0.008, "steel", { axis: "z", n: 16 });
  /* the spring and the weight; a scale behind it, and marks where the swing reaches */
  const eye = L3P.weight(S, [0, y - 0.35, 0], 0.6, "brass"); S.spring([0, top - 0.075, 0], [0, eye[1] - 0.01, 0], 0.16, 0.016, 12, "steel");
  S.box([0.62, 2.15, -0.12], [0.06, 1.95, 0.008], "paper", { bev: 0.004 }); S.box([0.62, 0.05, -0.12], [0.16, 0.05, 0.13], "iron", { bev: 0.015 });
  for (let k = 0; k <= 15; k++) { const l = k % 4 === 0 ? 0.045 : 0.025; S.box([0.56 + l, 0.4 + k * 0.25, -0.111], [l, 0.005, 0.001], L3e_DARK, { bev: 0 }); }
  for (const sg of [-1, 1]) S.path([[-0.45, y0 + sg * amp, 0], [0.55, y0 + sg * amp, 0]], 0.008, "gold", { a: 0.55 });
  S.label([0.22, y, 0.1], "放大 " + A.toFixed(2) + " 倍", A > 10 ? "bad" : A > 2 ? "hot" : "gold");
  S.label([0.2, cy + 0.2, -0.1], "驱动频率 " + L3fmt(p.f) + " Hz", "ink"); S.label([0.16, (top + eye[1]) / 2, 0], "固有频率 " + L3fmt(p.f0) + " Hz", "mint");
  return { at: [0, 3.0, -0.2] }; } };

/* ---- gas: a glass cylinder with a steel piston; porcelain beads inside stand for the molecules (the kinetic-theory model) ---- */
const L3e_CRADLE = (() => { const sh = [[-0.85, 0], [0.85, 0], [0.85, 0.08], [0.764, 0.736]]; for (let k = 0; k <= 12; k++) { const q = -Math.PI / 4 - Math.PI / 2 * k / 12; sh.push([1.08 * Math.cos(q), 1.5 + 1.08 * Math.sin(q)]); } sh.push([-0.764, 0.736], [-0.85, 0.08]); return sh; })();
LAB3D.gas = { cam: { d: 10.2, yaw: 0.5, pitch: 0.2 }, build(p, t, S, M) {
  const P = M.gasP(p.n, p.T, p.V / 1000), kPa = P / 1000, boom = kPa > 1000, h = 0.6 + Math.min(50, p.V) / 50 * 3.2, yc = 1.5, R = 1.0, x0 = -3.3, Lc = 4.35, xP = x0 + h, ax = [1, 0, 0];
  S.floor(6.5, 0, "bench", { at: [-0.4, 0, 0] });
  /* the barrel: thick glass between two aluminium flanges held by four tie rods, on two cast-iron cradles */
  L3e_ring(S, [x0, yc, 0], ax, R, R + 0.05, Lc, "glass", { op: 0.14 });
  L3e_ring(S, [x0 - 0.12, yc, 0], ax, 0, 1.32, 0.12, "alu"); L3e_ring(S, [x0 + Lc, yc, 0], ax, 0.07, 1.32, 0.12, "alu"); L3e_ring(S, [x0 + Lc + 0.12, yc, 0], ax, 0.05, 0.14, 0.12, "brass", { seg: 6 });
  for (let k = 0; k < 4; k++) { const q = Math.PI / 4 + k * Math.PI / 2, yy = yc + 1.22 * Math.sin(q), zz = 1.22 * Math.cos(q);
    S.rod([x0 - 0.2, yy, zz], [x0 + Lc + 0.2, yy, zz], 0.028, "chrome"); for (const x of [x0 - 0.17, x0 + Lc + 0.17]) S.rod([x - 0.035, yy, zz], [x + 0.035, yy, zz], 0.055, "steel", { bev: 0.01 }); }
  for (const x of [x0 + 0.5, x0 + Lc - 0.5]) S.extrude([x, 0, 0], L3e_CRADLE, 0.16, "iron", { ry: Math.PI / 2, bev: 0.02 });
  /* the piston: steel, two black O-rings, a chrome rod out through the gland to a knurled knob */
  S.rod([xP, yc, 0], [xP + 0.2, yc, 0], R - 0.006, "steel", { bev: 0.02 }); for (const x of [xP + 0.05, xP + 0.15]) S.ring([x, yc, 0], R - 0.012, 0.02, "rubber", { axis: "x", n: 48 });
  const xr = xP + 0.2 + 3.95; S.rod([xP + 0.2, yc, 0], [xr, yc, 0], 0.045, "chrome"); S.rod([xr - 0.02, yc, 0], [xr + 0.18, yc, 0], 0.13, "alu", { tex: 1 }); S.ball([xr + 0.18, yc, 0], 0.08, "alu");
  /* the molecules: small porcelain beads flying between the walls, faster when hotter (the same rule as the flat drawing) */
  const N = Math.round(10 + Math.min(5, p.n) * 16), sp = Math.sqrt(p.T / 300) * 0.55, rnd = M.rng(7), rr = R - 0.08;
  for (let i = 0; i < N; i++) { const a = [rnd(), rnd(), rnd()], v = [rnd() - 0.5, rnd() - 0.5, rnd() - 0.5], fx = L3tri(a[0] * 2 + v[0] * t * sp * 3 / Math.max(h, 0.7)), u = 2 * L3tri(a[1] * 2 + v[1] * t * sp * 1.2) - 1, w = 2 * L3tri(a[2] * 2 + v[2] * t * sp) - 1;
    S.ball([x0 + 0.08 + (h - 0.16) * fx, yc + rr * u * Math.sqrt(1 - w * w / 2), rr * w * Math.sqrt(1 - u * u / 2)], 0.068, "ceramic", { rough: 0.25 }); }
  /* the pressure gauge on a brass pipe from the closed end (0 … 1200 kPa, red past 1000), and a thermometer through a port */
  const g = [x0 - 0.62, yc + 2.0, 0]; S.path([[x0 - 0.12, yc + 0.6, 0], [x0 - 0.54, yc + 0.6, 0], [x0 - 0.62, yc + 0.7, 0], [x0 - 0.62, g[1] - 0.5, 0]], 0.04, "brass", { ov: false });
  S.rod([g[0], g[1] - 0.6, 0], [g[0], g[1] - 0.48, 0], 0.07, "brass"); L3P.gauge(S, g, 0.5, kPa / 1200, 1000 / 1200);
  const xt = x0 + 0.35; L3e_ring(S, [xt, yc + R - 0.02, 0], [0, 1, 0], 0.05, 0.11, 0.12, "brass", { seg: 24 }); L3P.thermometer(S, [xt, yc - 0.1, 0], 2.3, p.T / 1100, 1);
  /* heat: a Bunsen burner's flame grows when it is hot; frost forms on the glass when it is very cold */
  const bx = x0 + 2.0; S.lathe([bx, 0, 0], [[0, 0], [0.26, 0], [0.27, 0.03], [0.2, 0.06], [0.07, 0.07], [0, 0.07]], "iron"); S.rod([bx, 0.06, 0], [bx, 0.3, 0], 0.055, "brass"); S.rod([bx, 0.1, 0], [bx, 0.15, 0], 0.065, "brass");
  if (p.T > 305) L3P.flame(S, [bx, 0.31, 0], [0, 1, 0], 0.12 + 0.28 * Math.min(1, (p.T - 300) / 700), 0.07, t, [0.45, 0.55, 1]);
  if (p.T < 250) L3e_ring(S, [x0 + 0.05, yc, 0], ax, R + 0.05, R + 0.075, Lc - 0.1, "ice", { op: Math.min(0.5, (250 - p.T) / 300) });
  if (boom) for (const [q0, s0] of [[0.3, 1], [1.9, -1]]) { const c = []; for (let k = 0; k <= 6; k++) { const q = q0 + k * 0.09 * s0, x = x0 + 1.2 + k * 0.22 + (k % 2) * 0.08; c.push([x, yc + (R + 0.06) * Math.sin(q), (R + 0.06) * Math.cos(q)]); } S.path(c, 0.012, "bad"); }
  S.label([g[0] - 0.3, g[1] - 0.4, 0.05], "压强 " + L3fmt(kPa) + " kPa", boom ? "bad" : "gold"); S.label([xt, yc + 2.15, 0], "温度 " + L3fmt(p.T) + " K", p.T < 130 ? "hot" : "ink");
  S.label([x0 + h / 2, yc - 0.3, R], "体积 " + L3fmt(p.V) + " L", "mint"); if (boom) S.label([x0 + Lc + 0.2, yc + R + 0.8, 0], "超压：超过 1000 kPa，会爆裂", "bad", { free: true });
  return { at: [-0.4 + Math.max(0, h - 2) * 0.3, 2.25, 0] }; } };

/* ---- lorentz: a fine-beam tube between Helmholtz coils; the beam glows where it passes through the gas ---- */
LAB3D.lorentz = { cam: { d: 8.8, yaw: 0.4, pitch: 0.16 }, build(p, t, S, M) {
  const m = [9.109e-31, 1.673e-27, 6.645e-27][p.kind], q = [1.602e-19, 1.602e-19, 3.204e-19][p.kind], g = M.gyro(m, q, p.v * 1e6, p.B / 1000), neg = p.kind === 0, cw = (neg ? 1 : -1) * (p.dir ? -1 : 1);
  const yc = 2.3, Rc = 1.75, Rt = 1.05, Rb = 0.66, gun = [0, yc - 0.78, 0], cen = [0, gun[1] + Rb, 0], beam = [0.42, 0.95, 0.82];
  S.floor(5, 0); S.box([0, 0.12, 0.1], [2.3, 0.12, 1.25], "wood", { bev: 0.03 });
  /* two copper coils, one coil radius apart, wound on grey formers, standing on blocks on the base */
  for (const z of [-Rc / 2, Rc / 2]) { L3e_ring(S, [0, yc, z - 0.11], [0, 0, 1], Rc - 0.1, Rc + 0.1, 0.22, "copper", { tex: 1, rough: 0.35, seg: 80 });
    L3e_ring(S, [0, yc, z - 0.13], [0, 0, 1], Rc - 0.13, Rc - 0.08, 0.26, [0.28, 0.28, 0.3], { rough: 0.45, seg: 80 });
    S.box([0, 0.33, z], [0.4, 0.09, 0.16], [0.2, 0.2, 0.22], { rough: 0.45, bev: 0.02 }); }
  /* the power terminals on the base, wired to the coils */
  for (const [x, col] of [[-1.5, [0.72, 0.12, 0.1]], [-1.15, [0.18, 0.18, 0.2]]]) { S.rod([x, 0.24, 1.05], [x, 0.36, 1.05], 0.06, col, { rough: 0.35 }); S.rod([x, 0.36, 1.05], [x, 0.42, 1.05], 0.025, "brass");
    L3P.wire(S, [[x, 0.42, 1.05], [x * 0.8, 0.6, 1.1], [x * 0.5, 0.44, Rc / 2 + 0.1]], col, 0.022); }
  /* the tube: a glass sphere on a neck in a bakelite socket; inside, the electron gun on its glass stem, its cathode glowing */
  S.lathe([0, 0.24, 0], [[0, 0], [0.33, 0], [0.33, 0.48], [0.27, 0.56], [0, 0.56]], [0.3, 0.2, 0.13], { rough: 0.35 });
  L3e_ring(S, [0, 0.8, 0], [0, 1, 0], 0.17, 0.2, yc - Rt - 0.75, "glass", { op: 0.2 }); S.ball([0, yc, 0], Rt, "glass", { op: 0.1 });
  const dx = -cw, gp = x => [gun[0] + dx * x, gun[1], 0];
  S.rod(gp(-0.3), gp(-0.04), 0.05, "steel"); S.rod(gp(-0.04), gp(-0.02), 0.08, "steel", { bev: 0 }); S.rod([0, 0.85, 0], [gun[0] - dx * 0.16, gun[1] - 0.04, 0], 0.03, "glass", { op: 0.35 });
  for (const zz of [-0.03, 0.03]) S.path([[0, 0.9, zz], [gun[0] - dx * 0.25, gun[1] - 0.05, zz]], 0.006, "steel"); S.light(gp(-0.32), 0.025, [1, 0.55, 0.2], 0.8);
  /* the beam: the whole circle glows faintly, brighter where the electrons are now; the force on them points to the centre */
  const ang = -Math.PI / 2 - cw * 2.2 * t, at = q2 => [cen[0] + Rb * Math.cos(q2), cen[1] + Rb * Math.sin(q2), 0], ring = [], arc = [];
  for (let k = 0; k < 64; k++) ring.push(at(k / 64 * Math.PI * 2)); S.path(ring, 0.026, beam, { closed: true, a: 0.5 });
  for (let k = 0; k <= 24; k++) arc.push(at(ang + cw * 1.6 * (1 - k / 24))); S.path(arc, 0.04, beam, { fade: 1, glow: 0.6 });
  const head = at(ang); S.light(head, 0.035, beam, 1.2); S.arrow(head, [head[0] + (cen[0] - head[0]) * 0.45, head[1] + (cen[1] - head[1]) * 0.45, 0], 0.022, "blue");
  /* the field: straight through the coils, into the page (away from you) or out of it */
  const sg = p.dir ? 1 : -1; for (const [x, yy] of [[0, 0], [0.45, 0], [-0.45, 0], [0, 0.45], [0, -0.45]]) S.arrow([cen[0] + x, cen[1] + yy, -sg * 1.45], [cen[0] + x, cen[1] + yy, sg * 1.45], 0.01, [0.45, 0.55, 0.9], { a: 0.45 });
  const lenTxt = v => v >= 1000 ? L3fmt(v / 1000) + " km" : v >= 1 ? L3fmt(v) + " m" : v >= 0.01 ? L3fmt(v * 100) + " cm" : v >= 1e-3 ? L3fmt(v * 1000) + " mm" : L3fmt(v * 1e6) + " μm";
  const tTxt = g.T >= 1e-3 ? L3fmt(g.T * 1000) + " ms" : g.T >= 1e-6 ? L3fmt(g.T * 1e6) + " μs" : L3fmt(g.T * 1e9) + " ns";
  S.label([cen[0] + Rb, cen[1], 0], "半径 " + lenTxt(g.r), "gold"); S.label([Rc * 0.72, yc - Rc * 0.72, Rc / 2 + 0.11], "磁场 " + L3fmt(p.B) + " mT", "blue"); S.label([-0.5, yc + 0.85, 0.3], "转一圈 " + tTxt, "ink");
  if (p.v > 90) S.label([0, yc + Rc + 0.9, 0], "超过光速的 30%：这里的公式开始不准", "hot", { free: true });
  return { at: [0, 1.95, 0] }; } };

/* ---- lens: an optical bench with a candle, a glass lens in its holder and a white screen ---- */
/* a rider on the rail at x with its chrome post up to y */
const L3e_rider = (S, x, y) => { S.box([x, 0.555, 0], [0.17, 0.065, 0.22], [0.34, 0.36, 0.39], { metal: 1, rough: 0.4, bev: 0.015 }); S.rod([x, 0.555, 0.22], [x, 0.555, 0.29], 0.035, [0.2, 0.2, 0.22]); S.ball([x, 0.555, 0.31], 0.045, [0.2, 0.2, 0.22]);
  if (y > 0.63) S.rod([x, 0.62, 0], [x, y, 0], 0.035, "chrome"); };
/* a candle standing at the axis height y at x: wax, wick and flame, scaled by k (negative k: upside down); o for a ghost */
const L3e_candle = (S, x, y, k, t, o = {}) => { const a = Math.abs(k), sg = k < 0 ? -1 : 1, wax = o.wax || [0.95, 0.93, 0.86];
  S.rod([x, y, 0], [x, y + sg * 0.74 * a, 0], Math.max(0.01, 0.11 * Math.min(a, 4)), wax, { rough: 0.55, bev: 0.03 * Math.min(a, 2), op: o.op, a: o.op ? 1 : undefined });
  if (!o.op) S.rod([x, y + 0.74 * a, 0], [x, y + 0.8 * a, 0], 0.008, [0.12, 0.09, 0.07]);
  if (o.op) S.blob([x, y + sg * 0.95 * a, 0], [0.06 * Math.min(a, 4), 0.16 * a, 0.06 * Math.min(a, 4)], "flame", { color: o.flame, e: 0.5, op: 0.3 });
  else L3P.flame(S, [x, y + sg * 0.79 * a, 0], [0, sg, 0], 0.3 * a, 0.065 * Math.min(a, 4), t); };
LAB3D.lens = { cam: { d: 14.2, yaw: -0.38, pitch: 0.16 }, build(p, t, S, M) {
  const f = p.kind ? -p.f : p.f, r = M.lens(f, p.u), s = 5.5 / Math.max(p.u, Math.min(Math.abs(r.v), 80) || 1, Math.abs(f) * 1.2, 1), ho = 1.1, X = x => x * s, xo = -X(p.u), Ya = 2.05;
  const far = !isFinite(r.v) || Math.abs(r.v) > 1e4, xi = X(r.v), real = r.v > 0, hi = Math.max(-3.6, Math.min(3.6, ho * r.m)), img = [xi, Ya + hi, 0], tip = [xo, Ya + ho, 0];
  S.floor(8, 0);
  /* the rail: aluminium with a dark slot and a printed centimetre scale from the lens, on two cast-iron feet */
  S.box([0, 0.42, 0], [6.5, 0.07, 0.17], "alu", { bev: 0.015 }); S.box([0, 0.49, 0], [6.45, 0.006, 0.045], [0.16, 0.16, 0.18], { bev: 0 }); S.box([0, 0.42, 0.171], [6.4, 0.04, 0.002], "paper", { bev: 0 });
  const st = L3e_step(12.8 / s / 18); for (let k = -40; k <= 40; k++) { const x = X(k * st); if (Math.abs(x) > 6.35) continue; const big = k % 5 === 0; S.box([x, 0.44 - (big ? 0 : 0.012), 0.174], [0.006, big ? 0.03 : 0.018, 0.001], L3e_DARK, { bev: 0 }); }
  for (const x of [-5.7, 5.7]) { S.box([x, 0.18, 0], [0.12, 0.17, 0.42], "iron", { bev: 0.03 }); for (const z of [-0.36, 0.36]) S.rod([x, 0, z], [x, 0.025, z], 0.06, "rubber"); }
  /* the candle (the object), the lens in its ring, and the optical axis and focal points as marks */
  L3e_rider(S, xo, Ya - 0.06); S.lathe([xo, Ya - 0.07, 0], [[0, 0], [0.18, 0], [0.2, 0.06], [0.18, 0.07], [0.13, 0.02], [0, 0.02]], "brass"); L3e_candle(S, xo, Ya, 1, t);
  const Rl = 1.25, prof = [], hh = q => p.kind ? 0.03 + 0.14 * q * q : 0.025 + 0.11 * (1 - q * q);
  for (let k = 0; k <= 8; k++) prof.push([Rl * k / 8, -hh(k / 8)]); prof.push([Rl, -hh(1)], [Rl, hh(1)], [Rl, hh(1)]); for (let k = 8; k >= 0; k--) prof.push([Rl * k / 8, hh(k / 8)]);
  S.lathe([0, Ya, 0], prof, "glass", { axis: [1, 0, 0], seg: 64, op: 0.22, color: [0.86, 0.95, 1] });
  const rw = Math.max(0.14, hh(1) * 2 + 0.04); L3e_ring(S, [-rw / 2, Ya, 0], [1, 0, 0], Rl, Rl + 0.1, rw, [0.3, 0.32, 0.35], { metal: 1, rough: 0.4 }); L3e_rider(S, 0, Ya - Rl - 0.08);
  S.rod([-6.5, Ya, 0], [6.5, Ya, 0], 0.008, "dim", { a: 0.55 }); for (const sg of [-1, 1]) S.ball([X(f) * sg, Ya, 0], 0.05, "gold", { ov: true });
  /* where the image is: caught on the screen when it is real, a faint upright ghost behind the lens when it is virtual */
  const show = !far && Math.abs(xi) < 9;
  if (show && real && xi < 6.2) { const Hs = Math.min(1.9, Math.max(0.75, Math.abs(hi) + 0.25)), cl = v => Math.max(Ya - Hs + 0.02, Math.min(Ya + Hs - 0.02, v)), xs = xi - 0.036;
    L3e_rider(S, xi, Ya - Hs - 0.02); S.box([xi, Ya, 0], [0.03, Hs, 0.95], "ceramic", { rough: 0.65, bev: 0.01 }); S.box([xi + 0.045, Ya, 0], [0.015, Hs + 0.04, 0.99], [0.3, 0.32, 0.35], { metal: 1, rough: 0.4, bev: 0.01 });
    const b0 = Ya, b1 = cl(Ya + hi * 0.67); if (Math.abs(b1 - b0) > 0.01) S.box([xs, (b0 + b1) / 2, 0], [0.002, Math.abs(b1 - b0) / 2, Math.max(0.01, 0.11 * Math.abs(r.m))], [0.95, 0.85, 0.66], { e: 0.3, rough: 0.9, bev: 0 });
    const fc = Ya + hi * 0.86; if (fc > Ya - Hs && fc < Ya + Hs) S.blob([xs, fc, 0], [0.004, Math.min(Hs, Math.abs(hi) * 0.15), Math.max(0.015, 0.065 * Math.abs(r.m))], "flame", { color: [1, 0.6, 0.25], e: 1.6 }); }
  else if (show && real) S.arrow([xi, Ya, 0], img, 0.04, "hot");
  if (show && !real) { S.arrow([xi, Ya, 0.02], [xi, Ya + hi, 0.02], 0.03, "violet", { a: 0.8 }); L3e_candle(S, xi, Ya, hi / ho, t, { op: 0.16, wax: [0.8, 0.75, 1], flame: [0.75, 0.55, 1] }); }
  /* the light from the flame's tip spreads over the whole lens, and the lens bends every ray to the same image point */
  for (let k = 0; k < 8; k++) { const a = (k + 0.5) / 8 * Math.PI * 2, L = [0, Ya + Rl * 0.9 * Math.cos(a), Rl * 0.9 * Math.sin(a)]; S.path([tip, L], 0.011, "gold", { a: 0.75 });
    const d = far ? [-xo, -ho, 0] : real ? [img[0] - L[0], img[1] - L[1], img[2] - L[2]] : [L[0] - img[0], L[1] - img[1], L[2] - img[2]], n = Math.hypot(...d) || 1, go = real && !far ? Math.min(n * 1.25, 9) : 6;
    S.path([L, [L[0] + d[0] / n * go, L[1] + d[1] / n * go, L[2] + d[2] / n * go]], 0.011, "gold", { a: 0.75 }); if (!real && show && k % 2 === 0) S.path([img, L], 0.006, "violet", { a: 0.35 }); }
  S.label([xo, Ya + 0.4, 0.1], "物距 " + L3fmt(p.u) + " cm", "mint"); S.label([X(Math.abs(f)), Ya, 0], "焦距 " + L3fmt(p.f) + " cm", "gold");
  if (far) S.label([3.5, Ya + 2.2, 0], "物体在焦点上：不成像", "gold", { free: true });
  else S.label([Math.max(-6.3, Math.min(6.3, xi)), Ya + Math.max(-1.9, Math.min(1.9, hi)) * 0.5, 0], (real ? "倒立的实像 像距 " : "正立的虚像 像距 ") + Math.abs(r.v).toFixed(1) + " cm · 放大 " + Math.abs(r.m).toFixed(2) + " 倍", real ? "hot" : "violet");
  return { at: [-0.6, 1.75, 0] }; } };

/* ---- snell: a laser and half-round glass blocks on a mid-grey optical disc with a degree scale ---- */
LAB3D.snell = { cam: { d: 9.6, yaw: 0.22, pitch: 0.78 }, build(p, t, S, M) {
  const r = M.snell(p.n1, p.n2, p.deg), a = M.rad(p.deg), hb = 0.16, Rd = 2.5, Rb = 1.65, beam = [0.35, 1, 0.45], O = [0, hb, 0];
  const R = r === null ? 1 : Math.pow((p.n1 * Math.cos(a) - p.n2 * Math.cos(M.rad(r))) / (p.n1 * Math.cos(a) + p.n2 * Math.cos(M.rad(r))), 2);
  S.floor(5.5, 0);
  /* the disc: mid grey, the interface and the normal printed across it, a scale line every 10 degrees */
  S.rod([0, 0, 0], [0, 0.03, 0], Rd, [0.42, 0.43, 0.45], { bev: 0.012, rough: 0.8 }); S.box([0, 0.031, 0], [0.005, 0.0015, Rd - 0.06], L3e_DARK, { bev: 0 }); S.box([0, 0.031, 0], [Rd - 0.06, 0.0015, 0.005], L3e_DARK, { bev: 0 });
  for (let k = 0; k < 36; k++) { const q = k * Math.PI / 18, l = k % 9 === 0 ? 0.24 : k % 3 === 0 ? 0.15 : 0.08, rr = Rd - 0.04 - l / 2; S.box([rr * Math.sin(q), 0.031, rr * Math.cos(q)], [0.007, 0.0015, l / 2], L3e_DARK, { ry: q, bev: 0 }); }
  /* a half-round block for each side that is not air: the far half is the upper material, the near half the lower one */
  const block = (n, side) => { if (n <= 1.001) return; const sh = []; for (let k = 0; k <= 36; k++) { const q = Math.PI * k / 36; sh.push([Rb * Math.cos(q), side * Rb * Math.sin(q)]); }
    S.extrude([0, 0.03 + 0.13, 0], sh, 0.26, "glass", { rx: -Math.PI / 2, op: Math.min(0.4, 0.2 + (n - 1) * 0.1), color: [0.48, 0.74, 0.72], rough: 0.06, bev: 0.02 });
    for (const y of [0.045, 0.285]) S.path(sh.map(q => [q[0], y, -q[1]]), 0.018, "glassedge", { ov: false, closed: true }); };
  block(p.n1, 1); block(p.n2, -1);
  /* the laser pointer lying on two little blocks, aimed at the centre from the upper side */
  const dl = [-Math.sin(a), 0, -Math.cos(a)], ap = [dl[0] * (Rd + 0.3), hb, dl[2] * (Rd + 0.3)], L = k => [ap[0] + dl[0] * k, hb, ap[2] + dl[2] * k], ry = Math.atan2(dl[0], dl[2]);
  S.rod(L(0.12), L(1.65), 0.11, "alu", { tex: 1 }); S.rod(L(0), L(0.135), 0.122, "chrome"); S.rod(L(1.62), L(1.83), 0.116, [0.18, 0.18, 0.2]); S.box([L(0.68)[0], hb + 0.11, L(0.68)[2]], [0.037, 0.016, 0.05], [0.7, 0.12, 0.1], { ry, bev: 0.01 });
  for (const k of [0.45, 1.35]) S.box([L(k)[0], 0.035, L(k)[2]], [0.13, 0.035, 0.07], "alu", { ry, bev: 0.012 }); S.light(L(-0.01), 0.04, beam, 1.2);
  /* the beam (a mark): in, reflected (brighter the more is reflected), and bent on the other side; the normal as a faint line */
  S.path([L(-0.01), O], 0.022, beam, { glow: 0.6 }); S.light(O, 0.04, beam, 0.7);
  S.path([O, [Math.sin(a) * Rd, hb, -Math.cos(a) * Rd]], 0.008 + 0.016 * R, beam, { a: 0.3 + 0.7 * R, glow: 0.3 });
  if (r !== null) { const b = M.rad(r); S.path([O, [Math.sin(b) * Rd, hb, Math.cos(b) * Rd]], 0.022, beam, { glow: 0.4 }); S.label([Math.sin(b) * Rd * 0.75, hb, Math.cos(b) * Rd * 0.75], "折射角 " + r.toFixed(1) + "°", "mint"); }
  else { const c = M.critical(p.n1, p.n2); S.label(O, "全反射 临界角 " + (c === null ? "—" : c.toFixed(1)) + "°", "bad"); }
  S.path([[0, hb, -Rd * 0.96], [0, hb, Rd * 0.96]], 0.006, "dim", { a: 0.55 });
  S.label(L(-0.9 - 0.4 * (1 - Math.cos(a))), "入射角 " + L3fmt(p.deg) + "°", "ink");
  S.label([Rb * 0.55, 0.29, -Rb * 0.55], "折射率 " + p.n1, "dim"); S.label([-Rb * 0.55, 0.29, Rb * 0.55], "折射率 " + p.n2, "dim");
  return { at: [-0.3, 0.1, -0.45] }; } };
