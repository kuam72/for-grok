/* Real parts the 3D experiments are built from, so a model looks like the thing on a lab bench and not a toy:
   glassware and an iron stand, hooked weights, gears, wheels and a car, cells, resistors, LEDs, capacitors, bulbs,
   chips, boards and wires, motors and propellers, planets, a person, an arm with its bones and muscle, a heart,
   coins, dice, screens, dials, flames and a thermometer. Every part takes the scene builder S first; sizes are in
   scene units. Parts only add things to the scene; they never read or change an experiment's values. */
const L3P = (() => {
  const add = (a, b) => [a[0] + b[0], a[1] + b[1], a[2] + b[2]], mul = (a, s) => [a[0] * s, a[1] * s, a[2] * s], sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
  const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], norm = a => { const l = Math.hypot(a[0], a[1], a[2]) || 1; return [a[0] / l, a[1] / l, a[2] / l]; };
  /* a frame whose y axis is d, and a point given in that frame */
  const frame = d => { const y = norm(d), ref = Math.abs(y[1]) < 0.9 ? [0, 1, 0] : [1, 0, 0], x = norm(cross(ref, y)), z = cross(x, y); return [x, y, z]; };
  const at = (p, F, v) => [p[0] + F[0][0] * v[0] + F[1][0] * v[1] + F[2][0] * v[2], p[1] + F[0][1] * v[0] + F[1][1] * v[1] + F[2][1] * v[2], p[2] + F[0][2] * v[0] + F[1][2] * v[1] + F[2][2] * v[2]];
  const ok = (...v) => v.every(a => Array.isArray(a) ? a.every(Number.isFinite) : Number.isFinite(a));
  const P = {};

  /* ---- the lab bench ---- */
  /* a retort stand: a heavy cast-iron foot and a chrome rod; returns the rod's foot and top */
  P.stand = (S, x, z, h, y = 0) => { const s = Math.max(0.4, h / 4); S.box([x + 0.12 * s, y + 0.035 * s, z + 0.32 * s], [0.42 * s, 0.035 * s, 0.6 * s], "iron", { bev: 0.02 * s });
    S.rod([x, y + 0.06 * s, z], [x, y + h, z], 0.032 * s, "chrome"); S.ball([x, y + h, z], 0.036 * s, "chrome"); return { foot: [x, y, z], top: [x, y + h, z], s }; };
  /* a boss head on the rod and an arm reaching to `to` */
  P.clamp = (S, rod, to, r = 0.03) => { S.box(rod, [r * 1.8, r * 1.8, r * 1.8], "alu", { bev: r * 0.4 }); S.rod(rod, to, r * 0.7, "chrome"); S.ball([rod[0], rod[1], rod[2] + r * 2], r * 0.9, "black"); };
  /* glass: a thin wall turned on a lathe from an outer profile; the inside follows it at the wall's thickness */
  const vessel = (S, p, outer, wall, axis) => { const inner = outer.slice(1).reverse().map(q => [Math.max(0, q[0] - wall), Math.max(wall, q[1])]); inner.push([0, wall]);
    const top = outer[outer.length - 1]; S.lathe(p, outer.concat([[top[0] - wall * 0.5, top[1] + wall * 0.3]], inner), "glass", { axis, seg: 56 }); };
  const liquid = (S, p, prof, col, axis) => { if (prof.length > 1 && prof[prof.length - 1][1] > prof[0][1] + 1e-4) S.lathe(p, prof, "water", { axis, seg: 56, color: col || LAB3D_MAT.water.c, op: col ? 0.62 : 0.3 }); };
  /* white printed scale lines on the front of a glass */
  const marks = (S, p, r, y0, y1, n) => { for (let k = 1; k <= n; k++) { const y = y0 + (y1 - y0) * k / (n + 1), big = k % 2 === 0; S.box([p[0] - r * 0.25, p[1] + y, p[2] + r + 0.003], [r * (big ? 0.2 : 0.12), Math.max(0.003, r * 0.012), 0.002], "ceramic", { bev: 0 }); } };
  /* a beaker: radius r, height h, filled to `fill` (0…1) with a liquid of colour `col` (water when none) */
  P.beaker = (S, p, r, h, fill = 0, col = null) => { const w = Math.max(0.006, r * 0.035); vessel(S, p, [[0, 0], [r * 0.94, 0], [r, r * 0.06], [r, h], [r * 1.06, h + r * 0.02]], w, null);
    const lv = w + (h * 0.95 - w) * Math.max(0, Math.min(1, fill)); liquid(S, p, [[0, w * 1.1], [r - w * 1.4, w * 1.1], [r - w * 1.2, lv], [0, lv]], col); marks(S, p, r, h * 0.15, h * 0.85, 6); return [p[0], p[1] + lv, p[2]]; };
  /* a conical (Erlenmeyer) flask: base radius r, height h */
  P.flask = (S, p, r, h, fill = 0, col = null) => { const nr = r * 0.3, cy = h * 0.68, w = Math.max(0.006, r * 0.035), rad = y => y <= r * 0.08 ? r : y >= cy ? nr : r + (nr - r) * (y - r * 0.08) / (cy - r * 0.08);
    vessel(S, p, [[0, 0], [r * 0.92, 0], [r, r * 0.08], [nr, cy], [nr, h * 0.97], [nr * 1.18, h]], w, null); const lv = w + (cy - w) * Math.max(0, Math.min(1, fill));
    const prof = [[0, w * 1.1]]; for (let k = 0; k <= 8; k++) { const y = w * 1.1 + (lv - w * 1.1) * k / 8; prof.push([Math.max(0.001, rad(y) - w * 1.4), y]); } prof.push([0, lv]); liquid(S, p, prof, col); return [p[0], p[1] + lv, p[2]]; };
  /* a graduated cylinder on its foot */
  P.cylinder = (S, p, r, h, fill = 0, col = null) => { S.lathe(p, [[0, 0], [r * 2.2, 0], [r * 2.2, r * 0.3], [r * 1.1, r * 0.42], [0, r * 0.42]], "glass", { seg: 6, op: 0.25 }); const b = [p[0], p[1] + r * 0.42, p[2]], w = Math.max(0.005, r * 0.06);
    vessel(S, b, [[0, 0], [r, 0], [r, h], [r * 1.25, h + r * 0.15]], w, null); const lv = w + (h * 0.96 - w) * Math.max(0, Math.min(1, fill)); liquid(S, b, [[0, w * 1.1], [r - w * 1.3, w * 1.1], [r - w * 1.3, lv], [0, lv]], col); marks(S, b, r, h * 0.08, h * 0.92, 9); return [p[0], b[1] + lv, p[2]]; };
  /* a test tube along `axis` (up by default) from its rounded bottom */
  P.tube = (S, p, r, h, fill = 0, col = null, axis = [0, 1, 0]) => { const prof = [[0, 0]]; for (let k = 1; k <= 6; k++) { const a = k / 6 * Math.PI / 2; prof.push([r * Math.sin(a), r - r * Math.cos(a)]); } prof.push([r, h], [r * 1.12, h + r * 0.1]);
    vessel(S, p, prof, Math.max(0.004, r * 0.08), axis); const lv = Math.max(0, Math.min(1, fill)) * h * 0.92, lp = [[0, r * 0.1]]; for (let k = 1; k <= 6; k++) { const a = k / 6 * Math.PI / 2, y = r - r * Math.cos(a) * 0.9; if (y < lv) lp.push([r * 0.88 * Math.sin(a), y]); } lp.push([r * 0.88, lv], [0, lv]); if (lv > r * 0.2) liquid(S, p, lp, col, axis); };
  /* a burette: a long glass tube with a stopcock near the bottom; level 0…1 */
  P.burette = (S, p, r, h, level = 1, col = null, open = false) => { vessel(S, [p[0], p[1] + h * 0.12, p[2]], [[r * 0.4, 0], [r, h * 0.02], [r, h * 0.88], [r * 1.15, h * 0.88 + r * 0.2]], r * 0.12, null);
    S.lathe(p, [[0, 0], [r * 0.18, 0], [r * 0.3, h * 0.12], [0, h * 0.12]], "glass"); S.rod([p[0] - r * 2.2, p[1] + h * 0.1, p[2]], [p[0] + r * 2.2, p[1] + h * 0.1, p[2]], r * 0.35, "plastic", { color: [0.14, 0.32, 0.62] });
    S.box([p[0] + r * 2.3, p[1] + h * 0.1, p[2]], [r * 0.15, r * 0.9, r * 0.5], "plastic", { color: [0.14, 0.32, 0.62], rx: open ? Math.PI / 2 : 0 });
    const lv = h * 0.12 + h * 0.86 * Math.max(0, Math.min(1, level)); liquid(S, [p[0], p[1] + h * 0.12, p[2]], [[0, h * 0.02], [r * 0.85, h * 0.02], [r * 0.85, lv - h * 0.12], [0, lv - h * 0.12]], col); for (let k = 1; k <= 10; k++) S.box([p[0], p[1] + h * 0.12 + h * 0.86 * k / 11, p[2] + r + 0.002], [r * (k % 5 ? 0.35 : 0.6), 0.003, 0.002], "ceramic", { bev: 0 }); };

  /* ---- weights, springs, pulleys, gears ---- */
  /* a hooked lab weight standing on p, height h; returns the eye of its hook */
  P.weight = (S, p, h, c = "brass") => { const r = h * 0.36; S.lathe(p, [[0, 0], [r * 0.94, 0], [r, r * 0.06], [r, h * 0.7], [r * 0.94, h * 0.76], [r * 0.4, h * 0.8], [r * 0.24, h * 0.84], [r * 0.24, h * 0.9], [r * 0.34, h * 0.93], [r * 0.3, h * 0.98], [0, h * 0.98]], c);
    const top = [p[0], p[1] + h * 0.98, p[2]], hr = r * 0.32; S.ring([top[0], top[1] + hr, top[2]], hr, hr * 0.16, "steel", { axis: "z", ov: false, n: 28 }); return [top[0], top[1] + hr * 2, top[2]]; };
  /* a cast-iron block weight with a handle (the kind on a lever or a scale): centre of its foot p, size s */
  P.block = (S, p, s, c = "iron") => { S.box([p[0], p[1] + s * 0.4, p[2]], [s * 0.7, s * 0.4, s * 0.45], c, { bev: s * 0.08 }); S.box([p[0], p[1] + s * 0.86, p[2]], [s * 0.42, s * 0.07, s * 0.3], c, { bev: s * 0.05 });
    S.path([[p[0] - s * 0.32, p[1] + s * 0.9, p[2]], [p[0] - s * 0.3, p[1] + s * 1.15, p[2]], [p[0] + s * 0.3, p[1] + s * 1.15, p[2]], [p[0] + s * 0.32, p[1] + s * 0.9, p[2]]], s * 0.07, c, { ov: false, cap: true }); return [p[0], p[1] + s * 1.15, p[2]]; };
  /* a pulley wheel with a groove, axle along z */
  P.pulley = (S, c, R, w, ang = 0) => { S.lathe([c[0], c[1], c[2] - w / 2], [[R * 0.18, 0], [R, 0], [R, w * 0.2], [R * 0.84, w * 0.5], [R, w * 0.8], [R, w], [R * 0.18, w]], "alu", { axis: [0, 0, 1] });
    for (let k = 0; k < 4; k++) { const a = ang + k * Math.PI / 2; S.box([c[0] + Math.cos(a) * R * 0.5, c[1] + Math.sin(a) * R * 0.5, c[2]], [R * 0.22, R * 0.08, w * 0.3], "alu", { rz: a }); } S.rod([c[0], c[1], c[2] - w * 0.9], [c[0], c[1], c[2] + w * 0.9], R * 0.16, "steel"); };
  /* a spur gear: pitch radius R, z teeth, width w, turned by `ang`; axis "z" (default), "y" or "x" */
  P.gear = (S, c, R, z, w, ang = 0, mat = "steel", axis = "z") => { z = Math.max(6, Math.round(z)); const m = 2 * R / z, ra = R + m, rr = Math.max(R * 0.3, R - 1.25 * m), pt = 2 * Math.PI / z, sh = [];
    for (let k = 0; k < z; k++) { const a = k * pt; sh.push([rr * Math.cos(a - 0.5 * pt), rr * Math.sin(a - 0.5 * pt)], [rr * Math.cos(a - 0.27 * pt), rr * Math.sin(a - 0.27 * pt)], [ra * Math.cos(a - 0.12 * pt), ra * Math.sin(a - 0.12 * pt)], [ra * Math.cos(a + 0.12 * pt), ra * Math.sin(a + 0.12 * pt)], [rr * Math.cos(a + 0.27 * pt), rr * Math.sin(a + 0.27 * pt)]); }
    const o = axis === "y" ? { rx: Math.PI / 2, ry: ang } : axis === "x" ? { rz: ang, ry: Math.PI / 2 } : { rz: ang }; S.extrude(c, sh, w, mat, { ...o, bev: Math.min(m * 0.15, w * 0.1) });
    const ad = axis === "y" ? [0, 1, 0] : axis === "x" ? [1, 0, 0] : [0, 0, 1], hub = Math.max(R * 0.22, m * 1.6); S.rod(sub(c, mul(ad, w * 0.7)), add(c, mul(ad, w * 0.7)), hub, mat); S.rod(sub(c, mul(ad, w * 1.4)), add(c, mul(ad, w * 1.4)), hub * 0.45, "chrome");
    if (R > m * 5) for (let k = 0; k < 4; k++) { const a = ang + k * Math.PI / 2 + Math.PI / 4, u = [Math.cos(a) * R * 0.55, Math.sin(a) * R * 0.55], q = axis === "y" ? [c[0] + u[0], c[1], c[2] - u[1]] : axis === "x" ? [c[0], c[1] + u[1], c[2] - u[0]] : [c[0] + u[0], c[1] + u[1], c[2]];
      S.rod(sub(q, mul(ad, w * 0.52)), add(q, mul(ad, w * 0.52)), R * 0.13, "black", { bev: 0 }); } };

  /* ---- wheels and a car ---- */
  /* a wheel: tyre, alloy rim and spokes; axle along z (default) or x; `spin` turns the spokes */
  P.wheel = (S, c, R, w, spin = 0, axle = "z", rim = "alu") => { const ax = axle === "x" ? [1, 0, 0] : [0, 0, 1], base = sub(c, mul(ax, w / 2)), ri = R * 0.64;
    S.lathe(base, [[ri, w * 0.06], [R * 0.9, 0], [R * 0.98, w * 0.08], [R, w * 0.3], [R, w * 0.7], [R * 0.98, w * 0.92], [R * 0.9, w], [ri, w * 0.94]], "tire", { axis: ax, seg: 48 });
    S.lathe(base, [[0, w * 0.55], [R * 0.18, w * 0.6], [R * 0.2, w * 0.7], [ri, w * 0.62], [ri, w * 0.1], [ri * 0.96, w * 0.05]], rim, { axis: ax, seg: 48 });
    for (let k = 0; k < 5; k++) { const a = spin + k * 2 * Math.PI / 5, u = [Math.cos(a), Math.sin(a)], mid = R * 0.4;
      const q = axle === "x" ? [c[0] + w * 0.12, c[1] + u[1] * mid, c[2] + u[0] * mid] : [c[0] + u[0] * mid, c[1] + u[1] * mid, c[2] + w * 0.12]; S.box(q, [R * 0.25, R * 0.055, w * 0.1], rim, axle === "x" ? { rz: a, ry: -Math.PI / 2 } : { rz: a }); }
    S.ball(axle === "x" ? [c[0] + w * 0.15, c[1], c[2]] : [c[0], c[1], c[2] + w * 0.15], R * 0.1, "chrome"); };
  const CAR = { body: [[-0.5, 0.075], [-0.5, 0.165], [-0.485, 0.2], [-0.37, 0.215], [-0.29, 0.22], [0.22, 0.215], [0.32, 0.2], [0.44, 0.175], [0.5, 0.14], [0.505, 0.085], [0.48, 0.065], [0.42, 0.06]],
    glass: [[-0.3, 0.212], [-0.255, 0.27], [-0.2, 0.298], [0.04, 0.302], [0.1, 0.29], [0.215, 0.212]], roof: [[-0.205, 0.292], [-0.195, 0.306], [0.045, 0.31], [0.07, 0.302], [0.04, 0.298], [-0.2, 0.294]] };
  /* a saloon car along x: length L, centre of its floor at p, paint colour, wheels turned by `spin` */
  P.car = (S, p, L, paint = [0.12, 0.2, 0.38], spin = 0) => { const W = L * 0.41, sh = [], arch = (cx, from, to) => { for (let k = 0; k <= 10; k++) { const a = from + (to - from) * k / 10; sh.push([cx + Math.cos(a) * 0.088, 0.072 + Math.sin(a) * 0.088]); } };
    sh.push(...CAR.body); arch(0.32, 0, Math.PI); sh.push([0.21, 0.06], [-0.21, 0.06]); arch(-0.32, 0, Math.PI); sh.push([-0.42, 0.06], [-0.48, 0.065]);
    const sc = q => [q[0] * L, q[1] * L], body = sh.map(sc); S.extrude(p, body, W, paint, { bev: L * 0.035, rough: 0.16 });
    S.extrude(p, CAR.glass.map(sc), W * 0.84, "black", { bev: L * 0.02, rough: 0.05 }); S.extrude(p, CAR.roof.map(sc), W * 0.8, paint, { bev: L * 0.006, rough: 0.16 });
    for (const z of [-1, 1]) { S.box([p[0] + L * 0.49, p[1] + L * 0.16, p[2] + z * W * 0.33], [L * 0.012, L * 0.014, W * 0.1], [1, 1, 1], { e: 1.6 }); S.box([p[0] - L * 0.497, p[1] + L * 0.17, p[2] + z * W * 0.34], [L * 0.006, L * 0.012, W * 0.1], [0.8, 0.05, 0.04], { e: 1.2 }); }
    for (const x of [-0.32, 0.32]) for (const z of [-1, 1]) P.wheel(S, [p[0] + x * L, p[1] + 0.072 * L, p[2] + z * (W / 2 - L * 0.045)], L * 0.074, L * 0.06, spin * (z > 0 ? 1 : -1), "z"); };

  /* ---- electronics ---- */
  /* a cylindrical cell (an 18650 by default) standing on p along `axis`; wrap is the colour of its sleeve */
  P.cell = (S, p, h, r, wrap = [0.12, 0.42, 0.3], axis = [0, 1, 0]) => { S.lathe(p, [[0, 0], [r * 0.9, 0], [r, r * 0.1], [r, h * 0.97], [r * 0.9, h], [r * 0.7, h], [r * 0.7, h * 0.985], [0, h * 0.985]], wrap, { axis, rough: 0.3 });
    const F = frame(axis); S.lathe(at(p, F, [0, h * 0.985, 0]), [[0, 0], [r * 0.68, 0], [r * 0.68, r * 0.04], [r * 0.3, r * 0.06], [r * 0.3, r * 0.14], [0, r * 0.14]], "steel", { axis }); S.lathe(at(p, F, [0, -0.002, 0]), [[0, 0], [r * 0.85, 0], [r * 0.85, 0.004], [0, 0.004]], "steel", { axis }); };
  const BANDS = [[0.05, 0.05, 0.05], [0.4, 0.22, 0.1], [0.78, 0.08, 0.06], [0.95, 0.45, 0.06], [0.95, 0.82, 0.1], [0.1, 0.55, 0.2], [0.12, 0.3, 0.78], [0.5, 0.22, 0.62], [0.5, 0.5, 0.5], [0.95, 0.95, 0.93]];
  /* a through-hole resistor from a to b with its colour bands read from `ohms` */
  P.resistor = (S, a, b, ohms, hot = 0) => { const d = sub(b, a), L = Math.hypot(...d), u = norm(d), m = mul(add(a, b), 0.5), bl = Math.min(L * 0.5, 0.36), r = bl * 0.19, s = add(m, mul(u, -bl / 2));
    S.path([a, b], r * 0.18, "tin", { ov: false }); const body = hot > 0 ? [0.82 + 0.15 * hot, 0.62 - 0.3 * hot, 0.45 - 0.3 * hot] : [0.82, 0.7, 0.52];
    S.lathe(s, [[r * 0.2, 0], [r * 0.9, bl * 0.02], [r, bl * 0.1], [r, bl * 0.26], [r * 0.82, bl * 0.34], [r * 0.82, bl * 0.66], [r, bl * 0.74], [r, bl * 0.9], [r * 0.9, bl * 0.98], [r * 0.2, bl]], body, { axis: u, rough: 0.5, e: hot * 0.6 });
    const v = Math.max(1, Math.round(ohms)), e = Math.max(0, Math.floor(Math.log10(v)) - 1), dg = Math.round(v / Math.pow(10, e)), bands = [Math.floor(dg / 10) % 10, dg % 10, Math.min(9, e)];
    bands.forEach((k, j) => S.lathe(add(s, mul(u, bl * (0.14 + 0.13 * j + (j ? 0.12 : 0)))), [[r * 0.6, 0], [r * 1.02, 0], [r * 1.02, bl * 0.06], [r * 0.6, bl * 0.06]], BANDS[k], { axis: u, rough: 0.45 }));
    S.lathe(add(s, mul(u, bl * 0.8)), [[r * 0.6, 0], [r * 1.02, 0], [r * 1.02, bl * 0.06], [r * 0.6, bl * 0.06]], "gold", { axis: u }); };
  /* a 5 mm LED on its legs at p (bottom of the legs), facing up; col its colour; k how bright it is now */
  P.led = (S, p, col = [1, 0.15, 0.1], k = 0, s = 1, burnt = false) => { const r = 0.12 * s, leg = 0.5 * s, b = [p[0], p[1] + leg, p[2]];
    S.path([[p[0] - r * 0.45, p[1], p[2]], [p[0] - r * 0.45, b[1], p[2]]], r * 0.07, "tin", { ov: false }); S.path([[p[0] + r * 0.45, p[1] + leg * 0.15, p[2]], [p[0] + r * 0.45, b[1], p[2]]], r * 0.07, "tin", { ov: false });
    const prof = [[0, 0], [r * 1.18, 0], [r * 1.18, r * 0.2], [r, r * 0.22], [r, r * 1.3]]; for (let j = 1; j <= 6; j++) { const a = j / 6 * Math.PI / 2; prof.push([r * Math.cos(a), r * 1.3 + r * Math.sin(a)]); }
    S.lathe(b, prof, burnt ? [0.2, 0.17, 0.15] : col.map(v => 0.12 + 0.88 * v), { op: burnt ? 0.95 : 0.62, rough: 0.06, e: k * 1.2 }); S.box([b[0], b[1] + r * 0.6, b[2]], [r * 0.32, r * 0.22, r * 0.12], "steel", { bev: 0 });
    if (k > 0.02 && !burnt) S.light([b[0], b[1] + r * 1.4, b[2]], r * 0.35, col, Math.min(2.5, k)); };
  /* an electrolytic capacitor standing on p */
  P.capacitor = (S, p, h, r, sleeve = [0.1, 0.16, 0.36]) => { S.path([[p[0] - r * 0.4, p[1] - h * 0.25, p[2]], [p[0] - r * 0.4, p[1] + 0.01, p[2]]], r * 0.08, "tin", { ov: false }); S.path([[p[0] + r * 0.4, p[1] - h * 0.25, p[2]], [p[0] + r * 0.4, p[1] + 0.01, p[2]]], r * 0.08, "tin", { ov: false });
    S.lathe(p, [[0, 0], [r * 0.92, 0], [r, r * 0.08], [r, h * 0.8], [r * 0.93, h * 0.84], [r, h * 0.88], [r, h * 0.98], [r * 0.95, h]], sleeve, { rough: 0.3 }); S.lathe([p[0], p[1] + h * 0.995, p[2]], [[0, 0], [r * 0.95, 0], [r * 0.95, 0.002], [0, 0.002]], "alu");
    S.box([p[0], p[1] + h + 0.003, p[2]], [r * 0.6, 0.002, r * 0.04], "steel", { bev: 0 }); S.box([p[0], p[1] + h + 0.003, p[2]], [r * 0.04, 0.002, r * 0.6], "steel", { bev: 0 }); S.box([p[0], p[1] + h * 0.45, p[2] + r * 0.98], [r * 0.22, h * 0.4, 0.004], [0.75, 0.78, 0.82], { bev: 0 }); };
  /* a light bulb on its screw base at p; k how bright the filament glows */
  P.bulb = (S, p, s = 1, k = 0, broken = false) => { const r = 0.3 * s, prof = [[r * 0.36, 0], [r * 0.4, r * 0.3], [r * 0.62, r * 0.62], [r * 0.88, r * 0.95], [r, r * 1.3], [r * 0.97, r * 1.6], [r * 0.82, r * 1.88], [r * 0.55, r * 2.08], [r * 0.25, r * 2.18], [0, r * 2.2]];
    const base = []; for (let j = 0; j <= 8; j++) base.push([r * (j % 2 ? 0.4 : 0.37), r * 0.6 * j / 8]); base.unshift([0, 0]); S.lathe(p, base, "brass", { seg: 40 }); S.lathe(p, [[0, -0.001], [r * 0.2, -0.001], [r * 0.2, r * 0.04], [0, r * 0.04]], "tin");
    S.lathe([p[0], p[1] + r * 0.05, p[2]], prof, "glass", { op: broken ? 0.06 : 0.12 }); const f0 = [p[0] - r * 0.25, p[1] + r * 1.25, p[2]], f1 = [p[0] + r * 0.25, p[1] + r * 1.25, p[2]];
    S.path([[f0[0], p[1] + r * 0.6, p[2]], f0], r * 0.02, "steel", { ov: false }); S.path([[f1[0], p[1] + r * 0.6, p[2]], f1], r * 0.02, "steel", { ov: false });
    const coil = []; for (let j = 0; j <= 40; j++) { const f = j / 40, a = f * Math.PI * 14; coil.push([f0[0] + (f1[0] - f0[0]) * f, f0[1] + Math.sin(f * Math.PI) * r * 0.12 + Math.cos(a) * r * 0.03, p[2] + Math.sin(a) * r * 0.03]); }
    if (!broken) S.path(coil, r * 0.012, k > 0.03 ? [1, 0.75, 0.4] : "tin", { ov: false, e: k * 4 }); if (k > 0.03 && !broken) S.light([p[0], p[1] + r * 1.3, p[2]], r * 0.2, [1, 0.8, 0.5], Math.min(3, k * 1.6)); };
  /* a chip in a plastic package with gull-wing pins, lying on p (the board) */
  P.chip = (S, p, w, d, pins = 12, mat = "black") => { const t = Math.min(w, d) * 0.12; S.box([p[0], p[1] + t, p[2]], [w / 2, t, d / 2], mat, { bev: t * 0.25, rough: 0.5 });
    const n = Math.max(2, Math.round(pins / 4)); for (let k = 0; k < n; k++) { const f = (k + 0.5) / n - 0.5; for (const sgn of [-1, 1]) { S.box([p[0] + f * w * 0.9, p[1] + t * 0.6, p[2] + sgn * (d / 2 + t * 0.5)], [w * 0.25 / n, t * 0.12, t * 0.55], "tin", { bev: 0 }); S.box([p[0] + sgn * (w / 2 + t * 0.5), p[1] + t * 0.6, p[2] + f * d * 0.9], [t * 0.55, t * 0.12, d * 0.25 / n], "tin", { bev: 0 }); } }
    S.rod([p[0] - w * 0.36, p[1] + t * 2, p[2] + d * 0.36], [p[0] - w * 0.36, p[1] + t * 2.02, p[2] + d * 0.36], Math.min(w, d) * 0.05, [0.03, 0.03, 0.03], { bev: 0 }); };
  /* a green board, its top surface at p; copper tracks between the given points [[x, z], …] */
  P.board = (S, p, w, d, tracks = []) => { const t = 0.016 + Math.min(w, d) * 0.006; S.box([p[0], p[1] - t, p[2]], [w / 2, t, d / 2], "pcb", { bev: t * 0.3, ts: 4 / Math.max(w, d) });
    for (const tr of tracks) for (let k = 0; k + 1 < tr.length; k++) { const a = tr[k], b = tr[k + 1], L = Math.hypot(b[0] - a[0], b[1] - a[1]); if (L < 1e-6) continue; S.box([p[0] + (a[0] + b[0]) / 2, p[1] + 0.002, p[2] + (a[1] + b[1]) / 2], [L / 2 + 0.01, 0.002, 0.012], [0.85, 0.6, 0.3], { metal: 1, rough: 0.35, bev: 0, ry: -Math.atan2(b[1] - a[1], b[0] - a[0]) }); } };
  /* an insulated wire through points; colour of its sleeve */
  P.wire = (S, pts, col = [0.75, 0.12, 0.1], r = 0.03) => { S.path(pts, r, col, { ov: false, cap: true, rough: 0.45 }); };
  /* a small motor: can, end cap, shaft; along `axis` from p */
  P.motor = (S, p, axis, r, len) => { const u = norm(axis); S.rod(p, add(p, mul(u, len)), r, "steel"); S.rod(add(p, mul(u, -r * 0.2)), add(p, mul(u, r * 0.25)), r * 0.98, "black"); S.rod(add(p, mul(u, len * 0.35)), add(p, mul(u, len * 0.65)), r * 1.01, [0.6, 0.12, 0.1], { bev: 0 });
    S.rod(add(p, mul(u, len)), add(p, mul(u, len + r * 0.8)), r * 0.12, "chrome"); };
  /* a propeller in the plane across `axis` (up by default), n blades of radius R, turned by ang */
  P.prop = (S, c, R, ang = 0, n = 2, mat = "carbon", axis = [0, 1, 0]) => { const st = 2 * Math.PI / 96, u = norm(axis);
    for (let k = 0; k < n; k++) { const q = ((Math.round((ang + k * 2 * Math.PI / n) / st) % 96) + 96) % 96, cq = Math.cos(q * st), sq = Math.sin(q * st);
      const blade = (s2, v) => { const x = R * (0.08 + 0.92 * s2), ch = R * (0.13 - 0.07 * s2) * (1 - Math.pow(s2, 6)), tw = 0.55 - 0.4 * s2, z = (v - 0.5) * ch * Math.cos(tw); return [x * cq + z * sq, (v - 0.5) * ch * Math.sin(tw), -x * sq + z * cq]; };
      S.param(c, blade, 12, 4, mat, { key: "blade" + R.toFixed(4) + ":" + q, axis: u }); }
    S.rod(add(c, mul(u, -R * 0.05)), add(c, mul(u, R * 0.08)), R * 0.09, "black"); S.cone(add(c, mul(u, R * 0.08)), add(c, mul(u, R * 0.16)), R * 0.09, "alu"); };

  /* ---- space ---- */
  const BODY = { earth: ["earth"], moon: ["moon"], mars: ["mars"], mercury: ["moon", [0.55, 0.52, 0.5]], venus: ["gasgiant", [0.92, 0.82, 0.6]], jupiter: ["gasgiant", [0.86, 0.72, 0.56]], saturn: ["gasgiant", [0.9, 0.82, 0.6]],
    uranus: ["gasgiant", [0.62, 0.85, 0.88]], neptune: ["gasgiant", [0.3, 0.45, 0.9]], pluto: ["moon", [0.78, 0.7, 0.6]], sun: ["sun"] };
  /* a planet, moon or the Sun at p, radius r; spin turns it */
  P.planet = (S, p, r, kind = "earth", spin = 0) => { const b = BODY[kind] || BODY.moon; if (kind === "sun") { S.ball(p, r, "sun"); S.ball(p, r * 1.5, "halo", { color: [1, 0.6, 0.25], e: 0.9 }); return; }
    S.blob(p, [r, r, r], b[0], { color: b[1], ry: spin }); if (kind === "earth" || kind === "venus" || kind === "neptune" || kind === "uranus") S.ball(p, r * 1.035, "air", { color: kind === "venus" ? [1, 0.85, 0.6] : [0.4, 0.65, 1], e: 1 });
    if (kind === "saturn") S.lathe(p, [[r * 1.25, 0], [r * 2.2, 0], [r * 2.2, 0.002], [r * 1.25, 0.002]], "gasgiant", { color: [0.85, 0.78, 0.62], op: 0.75, axis: [0.15, 1, 0.1], seg: 72 }); };

  /* ---- people ---- */
  /* a person (an artist's mannequin) standing with feet at p, height h, facing +x then turned by `face`; pose angles in
     radians, forward positive: hip, knee (bend), shoulder, elbow (bend), for the left (l) and right (r) side, and lean */
  P.person = (S, p, h, pose = {}, mat = "plastic", face = 0) => { const q = { hipL: 0, hipR: 0, kneeL: 0, kneeR: 0, shL: 0, shR: 0, elL: 0.15, elR: 0.15, lean: 0, ...pose }, cf = Math.cos(face), sf = Math.sin(face);
    const W = v => [p[0] + v[0] * cf + v[2] * sf, p[1] + v[1], p[2] - v[0] * sf + v[2] * cf], dir = a => [Math.sin(a), -Math.cos(a)], c = typeof mat === "string" && LAB3D_MAT[mat] ? mat : mat;
    const o = { rough: 0.55 }, hipY = 0.53 * h, lean = q.lean, up = [Math.sin(lean), Math.cos(lean)], pel = [0, hipY, 0], chest = [up[0] * 0.24 * h, hipY + up[1] * 0.24 * h, 0], neck = [up[0] * 0.34 * h, hipY + up[1] * 0.34 * h, 0];
    const limb = (a, b, r0, r1) => { const n = 6, pts = [], rs = []; for (let k = 0; k <= n; k++) { const f = k / n; pts.push(W([a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f, a[2] + (b[2] - a[2]) * f])); rs.push((r0 + (r1 - r0) * f) * (1 + 0.12 * Math.sin(f * Math.PI))); } S.tube(pts, rs, c, o); };
    S.blob(W(pel), [0.095 * h, 0.075 * h, 0.12 * h], c, { ...o, ry: face }); S.blob(W([chest[0] * 0.95, chest[1], 0]), [0.1 * h, 0.15 * h, 0.15 * h], c, { ...o, ry: face, rz: -lean }); limb([pel[0], pel[1] + 0.04 * h, 0], [chest[0] * 0.8, chest[1] - 0.04 * h, 0], 0.085 * h, 0.1 * h);
    limb(neck, [neck[0] + up[0] * 0.05 * h, neck[1] + up[1] * 0.05 * h, 0], 0.035 * h, 0.032 * h); S.blob(W([neck[0] + up[0] * 0.115 * h, neck[1] + up[1] * 0.115 * h, 0]), [0.06 * h, 0.075 * h, 0.058 * h], c, { ...o, ry: face, rz: -lean });
    for (const [sd, z] of [["L", 1], ["R", -1]]) { const hip = [0, hipY - 0.02 * h, z * 0.055 * h], d1 = dir(q["hip" + sd]), knee = [hip[0] + d1[0] * 0.245 * h, hip[1] + d1[1] * 0.245 * h, hip[2]], d2 = dir(q["hip" + sd] - q["knee" + sd]), ank = [knee[0] + d2[0] * 0.245 * h, knee[1] + d2[1] * 0.245 * h, knee[2]];
      limb(hip, knee, 0.06 * h, 0.042 * h); limb(knee, ank, 0.04 * h, 0.026 * h); S.box(W([ank[0] + 0.035 * h, ank[1] - 0.015 * h, ank[2]]), [0.06 * h, 0.022 * h, 0.03 * h], c, { ...o, ry: face, bev: 0.018 * h });
      const sh = [chest[0] + up[0] * 0.07 * h, chest[1] + up[1] * 0.07 * h, z * 0.115 * h], d3 = dir(q["sh" + sd]), el = [sh[0] + d3[0] * 0.17 * h, sh[1] + d3[1] * 0.17 * h, sh[2]], d4 = dir(q["sh" + sd] + q["el" + sd]), wr = [el[0] + d4[0] * 0.16 * h, el[1] + d4[1] * 0.16 * h, el[2]];
      S.ball(W(sh), 0.042 * h, c, o); limb(sh, el, 0.036 * h, 0.03 * h); limb(el, wr, 0.028 * h, 0.022 * h); S.blob(W([wr[0] + d4[0] * 0.045 * h, wr[1] + d4[1] * 0.045 * h, wr[2]]), [0.022 * h, 0.045 * h, 0.012 * h], c, { ...o, ry: face, rz: q["sh" + sd] + q["el" + sd] }); }
    return { head: W([neck[0] + up[0] * 0.2 * h, neck[1] + up[1] * 0.2 * h, 0]) }; };
  /* an arm in the x-y plane as in an anatomy atlas: shoulder at sh, upper arm hanging down, forearm bent forward by
     `bend` (radians from straight); bones, the biceps that bulges with `effort` (0…1), and a see-through skin */
  P.arm = (S, sh, bend, effort = 0.3, s = 1) => { const L1 = 1.1 * s, L2 = 1.0 * s, el = [sh[0], sh[1] - L1, sh[2]], fa = [Math.sin(bend), -Math.cos(bend)], wr = [el[0] + fa[0] * L2, el[1] + fa[1] * L2, el[2]];
    const seg = (a, b, n, f) => { const pts = [], rs = []; for (let k = 0; k <= n; k++) { const t = k / n; pts.push([a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t]); rs.push(f(t)); } return [pts, rs]; };
    const bone = (a, b, r) => { const [pts, rs] = seg(a, b, 10, t => r * (1 + 0.9 * Math.pow(Math.abs(2 * t - 1), 6))); S.tube(pts, rs, "bone", {}); };
    bone([sh[0], sh[1] - 0.05 * s, sh[2]], [el[0], el[1] + 0.04 * s, el[2]], 0.06 * s); S.ball(sh, 0.12 * s, "bone"); const side = [0, 0, 0.05 * s];
    bone(add(add(el, mul([fa[0], fa[1], 0], 0.05 * s)), side), add(add(wr, side), [0, 0, 0]), 0.04 * s); bone(sub(add(el, mul([fa[0], fa[1], 0], 0.02 * s)), side), sub(wr, side), 0.035 * s);
    const ins = add(el, mul([fa[0], fa[1], 0], 0.2 * s)), ori = [sh[0] + 0.1 * s, sh[1] - 0.12 * s, sh[2]], bul = 0.14 * s * (1 + 0.35 * effort), mid = [(ori[0] + ins[0]) / 2 + 0.12 * s * (1 + effort * 0.4), (ori[1] + ins[1]) / 2, ori[2]];
    const pts = [], rs = []; for (let k = 0; k <= 16; k++) { const t = k / 16, a = 1 - t, b2 = [a * a * ori[0] + 2 * a * t * mid[0] + t * t * ins[0], a * a * ori[1] + 2 * a * t * mid[1] + t * t * ins[1], ori[2]]; pts.push(b2); rs.push(Math.max(0.018 * s, bul * Math.pow(Math.sin(Math.PI * Math.min(1, Math.max(0, (t - 0.08) / 0.8))), 0.8))); }
    S.tube(pts, rs, "muscle", {}); S.path([pts[pts.length - 1], ins], 0.02 * s, "tendon", { ov: false }); S.path([ori, pts[0]], 0.025 * s, "tendon", { ov: false });
    const tri = []; for (let k = 0; k <= 8; k++) { const t = k / 8; tri.push([sh[0] - 0.13 * s, sh[1] - 0.15 * s - (L1 - 0.25 * s) * t, sh[2]]); } S.tube(tri, tri.map((q, k) => 0.11 * s * Math.sin(Math.PI * (0.1 + 0.8 * k / 8))), "muscle", { color: [0.55, 0.14, 0.12] });
    const sk = (a, b, r0, r1) => { const [p2, r2] = seg(a, b, 8, t => r0 + (r1 - r0) * t + 0.02 * s * Math.sin(Math.PI * t)); S.tube(p2, r2, "skin", { op: 0.14, rough: 0.35 }); }; sk(sh, el, 0.25 * s, 0.17 * s); sk(el, wr, 0.17 * s, 0.11 * s);
    S.blob(add(wr, mul([fa[0], fa[1], 0], 0.18 * s)), [0.09 * s, 0.17 * s, 0.05 * s], "skin", { rz: bend - Math.PI, op: 0.2 }); return { elbow: el, wrist: wr, hand: add(wr, mul([fa[0], fa[1], 0], 0.22 * s)) }; };
  /* a human heart at p, about 2s across; beat 0 (relaxed) … 1 (squeezed) */
  P.heart = (S, p, s = 1, beat = 0) => { const k = 1 - 0.07 * beat, shape = (u, v) => { const th = v * Math.PI, ph = u * Math.PI * 2, apex = Math.pow(th / Math.PI, 1.6), rr = s * k * Math.sin(th) * (1 - 0.42 * apex) * (1 + 0.07 * Math.cos(2 * ph + 0.6)) * (1 + 0.05 * Math.sin(ph));
      return [rr * Math.cos(ph), s * k * (1.05 * Math.cos(th) - 0.2 * apex), rr * Math.sin(ph) * 0.82]; };
    S.param(p, shape, 36, 26, "heart", { key: "heart" + s.toFixed(3) + "_" + k.toFixed(3), wrapU: true, rz: 0.55, rx: 0.15 });
    const A = (q, c) => [p[0] + q[0] * s, p[1] + q[1] * s, p[2] + q[2] * s]; S.tube([A([0.1, 0.55, 0.1]), A([0.15, 1.15, 0.05]), A([-0.1, 1.45, -0.1]), A([-0.45, 1.3, -0.25]), A([-0.55, 0.9, -0.35])], [0.24 * s, 0.24 * s, 0.22 * s, 0.2 * s, 0.19 * s], "artery", {});
    for (const q of [[-0.05, 1.42, -0.05], [-0.22, 1.45, -0.13], [-0.36, 1.4, -0.2]]) S.tube([A(q), A([q[0] * 1.1, q[1] + 0.35, q[2]])], 0.07 * s, "artery", {});
    S.tube([A([-0.15, 0.6, 0.35]), A([-0.25, 1.05, 0.3]), A([-0.15, 1.25, -0.05]), A([0.1, 1.2, -0.35])], [0.2 * s, 0.19 * s, 0.17 * s, 0.15 * s], "vein", {}); S.tube([A([0.45, 0.4, -0.05]), A([0.5, 1.0, -0.1]), A([0.5, 1.5, -0.1])], 0.15 * s, "vein", {});
    const cor = []; for (let j = 0; j <= 14; j++) { const t = j / 14; cor.push(A([0.05 - 0.45 * t, 0.45 - 1.25 * t, 0.62 - 0.2 * t])); } S.tube(cor, 0.035 * s, "artery", {}); S.blob(A([0.25, 0.35, 0.45]), [0.18 * s, 0.12 * s, 0.1 * s], "fat", { rz: -0.4 }); };

  /* ---- things to count and compare ---- */
  /* a coin lying on p: radius r; mat gold, copper or steel; returns the top of it */
  P.coin = (S, p, r, mat = "gold") => { const t = r * 0.14; S.lathe(p, [[0, 0], [r * 0.97, 0], [r, t * 0.15], [r, t * 0.85], [r * 0.97, t], [r * 0.86, t], [r * 0.84, t * 0.88], [0, t * 0.88]], mat, { seg: 40 }); return [p[0], p[1] + t, p[2]]; };
  /* a stack of n coins; tilt adds a slight wobble so it looks hand stacked */
  P.coins = (S, p, r, n, mat = "gold") => { let y = p[1]; const t = r * 0.14, rnd = k => Math.sin(k * 12.9898 + 4.1) * 43758.5453 % 1; for (let k = 0; k < n; k++) { P.coin(S, [p[0] + rnd(k) * r * 0.06, y, p[2] + rnd(k + 50) * r * 0.06], r, mat); y += t; } return [p[0], y, p[2]]; };
  const PIPS = { 1: [[0, 0]], 2: [[-1, -1], [1, 1]], 3: [[-1, -1], [0, 0], [1, 1]], 4: [[-1, -1], [1, -1], [-1, 1], [1, 1]], 5: [[-1, -1], [1, -1], [0, 0], [-1, 1], [1, 1]], 6: [[-1, -1], [1, -1], [-1, 0], [1, 0], [-1, 1], [1, 1]] };
  /* a die resting on p showing `top`, turned by ry; size s (edge) */
  P.die = (S, p, s, top = 1, ry = 0, col = [0.94, 0.93, 0.9]) => { const h = s / 2, c = [p[0], p[1] + h, p[2]]; S.box(c, [h, h, h], col, { ry, bev: s * 0.17, rough: 0.25 });
    const others = [1, 2, 3, 4, 5, 6].filter(v => v !== top && v !== 7 - top), f = others[0], r = others[1], cy = Math.cos(ry), sy = Math.sin(ry);
    const dirs = [[top, [0, 1, 0]], [f, [0, 0, 1]], [7 - f, [0, 0, -1]], [r, [1, 0, 0]], [7 - r, [-1, 0, 0]]];
    for (const [v, n] of dirs) { if (n[1] < 0) continue; const ax = n[1] ? [[1, 0, 0], [0, 0, 1]] : n[2] ? [[1, 0, 0], [0, 1, 0]] : [[0, 0, 1], [0, 1, 0]];
      for (const [a, b] of PIPS[v]) { const l = [n[0] * h * 0.99 + (ax[0][0] * a + ax[1][0] * b) * s * 0.26, n[1] * h * 0.99 + (ax[0][1] * a + ax[1][1] * b) * s * 0.26, n[2] * h * 0.99 + (ax[0][2] * a + ax[1][2] * b) * s * 0.26];
        S.ball([c[0] + l[0] * cy + l[2] * sy, c[1] + l[1], c[2] - l[0] * sy + l[2] * cy], s * 0.075, v === 1 ? [0.7, 0.06, 0.05] : [0.05, 0.05, 0.06], { rough: 0.3 }); } } };
  /* a sheet of a material (a slab of glass, water, a metal plate): centre, half sizes */
  P.slab = (S, c, h, mat = "glass") => { S.box(c, h, mat, { bev: Math.min(0.02, Math.min(...h) * 0.2) }); };

  /* ---- screens, dials, heat ---- */
  /* a display facing +z at c: w × h; col the colour it shows, k how bright */
  P.screen = (S, c, w, h, col = [0.2, 0.5, 0.9], k = 1, ry = 0) => { S.box(c, [w / 2 + 0.03, h / 2 + 0.03, 0.03], "black", { ry, rough: 0.2 }); const cy = Math.cos(ry), sy = Math.sin(ry); S.box([c[0] + 0.031 * sy, c[1], c[2] + 0.031 * cy], [w / 2, h / 2, 0.002], col, { ry, e: 1.2 * k, rough: 0.05, bev: 0 }); };
  /* a round dial facing +z at c: radius R, needle at f (0…1 over 270°), red past `red` */
  P.gauge = (S, c, R, f, red = 0.8) => { S.lathe([c[0], c[1], c[2] - R * 0.2], [[0, 0], [R * 1.1, 0], [R * 1.12, R * 0.18], [R * 1.02, R * 0.22], [R * 0.98, R * 0.16], [0, R * 0.16]], "chrome", { axis: [0, 0, 1] });
    S.rod([c[0], c[1], c[2] - R * 0.06], [c[0], c[1], c[2] - R * 0.04], R * 0.98, "ceramic", { bev: 0 }); for (let k = 0; k <= 20; k++) { const a = Math.PI * 1.25 - k / 20 * Math.PI * 1.5, big = k % 5 === 0, rr = R * (big ? 0.78 : 0.84);
      S.box([c[0] + Math.cos(a) * rr, c[1] + Math.sin(a) * rr, c[2] - R * 0.035], [R * (big ? 0.1 : 0.05), R * 0.012, 0.002], k / 20 > red ? [0.75, 0.1, 0.08] : [0.08, 0.08, 0.09], { rz: a, bev: 0 }); }
    const a = Math.PI * 1.25 - Math.max(0, Math.min(1.04, f)) * Math.PI * 1.5; S.box([c[0] + Math.cos(a) * R * 0.38, c[1] + Math.sin(a) * R * 0.38, c[2] - R * 0.02], [R * 0.48, R * 0.022, 0.004], [0.85, 0.1, 0.06], { rz: a, bev: 0 }); S.ball([c[0], c[1], c[2] - R * 0.02], R * 0.07, "black");
    S.rod([c[0], c[1], c[2] - R * 0.03], [c[0], c[1], c[2] + R * 0.02], R * 1.0, "glass", { bev: 0 }); };
  /* a flame from base along dir: length len, radius r; t (seconds) makes it flicker */
  P.flame = (S, base, dir, len, r, t = 0, hot = [1, 0.5, 0.15]) => { if (!ok(base, dir, len, r) || len <= 0) return; const u = norm(dir), fl = 1 + 0.08 * Math.sin(t * 23) + 0.05 * Math.sin(t * 37 + 1);
    S.blob(add(base, mul(u, len * 0.5 * fl)), [r, len * 0.55 * fl, r], "flame", { axis: u, color: hot, e: 2.2 }); S.blob(add(base, mul(u, len * 0.3)), [r * 0.55, len * 0.32, r * 0.55], "flame", { axis: u, color: [1, 0.85, 0.6], e: 3 });
    S.blob(add(base, mul(u, len * 0.12)), [r * 0.4, len * 0.14, r * 0.4], "flame", { axis: u, color: [0.45, 0.6, 1], e: 2.5 }); };
  /* a glass thermometer standing on p, height h, filled to f (0…1) with red liquid */
  P.thermometer = (S, p, h, f, s = 1) => { const r = 0.05 * s; S.ball([p[0], p[1] + r * 1.4, p[2]], r * 1.4, [0.75, 0.06, 0.05], { rough: 0.15 }); vessel(S, [p[0], p[1] + r * 2, p[2]], [[r * 0.6, 0], [r, r * 0.5], [r, h], [r * 0.9, h + r * 0.4], [0, h + r * 0.5]], r * 0.3, null);
    S.rod([p[0], p[1] + r * 2, p[2]], [p[0], p[1] + r * 2 + (h - r) * Math.max(0.02, Math.min(1, f)), p[2]], r * 0.3, [0.75, 0.06, 0.05], { rough: 0.15 }); for (let k = 1; k < 10; k++) S.box([p[0], p[1] + r * 2 + (h - r) * k / 10, p[2] + r + 0.002], [r * (k % 5 ? 0.4 : 0.7), 0.003, 0.002], "black", { bev: 0 }); };
  return P;
})();
