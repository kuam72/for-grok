/* 3D models (made to look real) for: fringe, circle, gears, arm, solar, beam, lift, satellite, drone.
   Built from the experiment's own values with the same LABMATH formulas as the flat drawing; parts from lab3d_parts.js. */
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
