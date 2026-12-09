/* 3D models (made to look real) for: fringe, circle, gears, arm, solar, beam, lift, satellite, drone.
   Each one is a real thing on a bench or in space: a laser, a double slit and a screen on an optical rail; a crank wheel
   whose pin draws its sine and cosine on two boards; a gearbox driven by a motor; a robot arm on its column; a solar
   panel on a tilting stand under the Sun; a beam in a bending rig with a dial gauge; a wing in a wind tunnel; a
   satellite over the Earth; a quadcopter. Built from the experiment's own values with the same LABMATH formulas as the
   flat drawing; parts from lab3d_parts.js. Light rays, waves, streamlines, forces and projections are thin marks. */

/* small vector helpers */
const L3f_add = (a, b) => [a[0] + b[0], a[1] + b[1], a[2] + b[2]], L3f_sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], L3f_mul = (a, s) => [a[0] * s, a[1] * s, a[2] * s];
const L3f_cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], L3f_norm = a => { const l = Math.hypot(a[0], a[1], a[2]) || 1; return [a[0] / l, a[1] / l, a[2] / l]; };
/* a point given in a part's own frame: origin o, axes F = [x, y, z] */
const L3f_at = (o, F, v) => [o[0] + F[0][0] * v[0] + F[1][0] * v[1] + F[2][0] * v[2], o[1] + F[0][1] * v[0] + F[1][1] * v[1] + F[2][1] * v[2], o[2] + F[0][2] * v[0] + F[1][2] * v[1] + F[2][2] * v[2]];
/* the turn (rx, then rz, then ry, the way the scene builder turns a box) that lays a part's own x, y, z along X, Y, Z */
const L3f_eul = (X, Y, Z) => { const h = Math.hypot(X[0], X[2]); if (h < 1e-6) return { ry: 0, rz: X[1] > 0 ? Math.PI / 2 : -Math.PI / 2, rx: X[1] > 0 ? Math.atan2(Y[2], -Y[0]) : Math.atan2(Y[2], Y[0]) };
  return { rz: Math.atan2(X[1], h), ry: Math.atan2(-X[2], X[0]), rx: Math.atan2(-Z[1], Y[1]) }; };
const L3f_clamp = (x, a, b) => Math.max(a, Math.min(b, x));
/* a lathe profile with every corner made sharp (each inner point doubled), so flat faces of turned parts shade flat */
const L3f_hard = prof => prof.flatMap((q, j) => (j > 0 && j < prof.length - 1 ? [q, q] : [q]));

/* copies of two whole-machine formulas from lab_5.js (LABMATH.drone and LABMATH.satellite), for the glasses page, which
   loads only lab.js and the lab3d files; when lab_5.js is loaded its own versions are used, so the numbers are the same */
const L3f_M = {
  /* quadcopter: masses in grams, battery cells in series and mAh, propeller diameter in inches, maximum thrust per motor in grams */
  drone(frame, S, mah, inch, tmax, payload) { const wh = S * 3.7 * mah / 1000, mBat = wh / 180 * 1000, m = frame + mBat + payload, T = m / 1000 * 9.81 / 4, A = Math.PI * (inch * 0.0254 / 2) ** 2;
    const hoverW = 4 * Math.pow(T, 1.5) / Math.sqrt(2 * 1.225 * A) / 0.38 + 5, twr = 4 * tmax / m, iHover = hoverW / (S * 3.7), iMax = iHover * Math.pow(Math.max(twr, 1), 1.5);
    return { m, mBat, wh, twr, hoverW, minutes: wh * 0.8 / hoverW * 60, throttle: 1 / twr, iHover, iMax, cRate: iMax / (mah / 1000), disk: m / 1000 * 9.81 / (4 * A) }; },
  /* a satellite on a circular orbit: altitude km, load W, panel m2, battery Wh, mass kg */
  satellite(h, power, panel, bat, mass) { const R = 6371, mu = 398600.4, r = R + h, T = 2 * Math.PI * Math.sqrt(r ** 3 / mu), ecl = Math.asin(R / r) / Math.PI, sun = panel * 1361 * 0.3 * 0.85, avg = sun * (1 - ecl), eEcl = power * ecl * T / 3600;
    const tab = [[160, 0], [200, 0.6], [300, 1.6], [400, 2.5], [500, 3.4], [600, 4], [800, 4.9], [1000, 5.6], [2000, 7.5]]; let lg = 7.5; for (let i = 1; i < tab.length; i++) if (h <= tab[i][0]) { const [h0, a0] = tab[i - 1], [h1, a1] = tab[i]; lg = a0 + (a1 - a0) * Math.max(0, h - h0) / (h1 - h0); break; }
    const lam = Math.acos(R / r); return { T, v: Math.sqrt(mu / r), ecl, sun, avg, need: power / 0.9, eEcl, dod: bat > 0 ? eEcl / bat : Infinity, days: Math.pow(10, lg) * (mass / (2.2 * (0.5 + panel * 0.3))) / 100, delay: h / 299.792, cover: R * lam, geo: Math.abs(T - 86164) < 600 }; } };
const L3f_lm = M => (M && typeof M.drone === "function" && typeof M.satellite === "function" ? M : L3f_M);
/* the beam experiment's materials (lab_1.js): stiffness E (Pa) and strength (Pa) of steel, aluminium, pine, carbon fibre */
const L3f_BEAM = [[200e9, 250e6], [69e9, 270e6], [10e9, 40e6], [100e9, 600e6]];
/* the arm experiment's joint torques (lab_4.js): links 1.2 m and 0.9 m weighing 3 kg and 2 kg, the load in the hand */
const L3f_armTorque = (M, p) => { const l1 = 1.2, l2 = 0.9, m1 = 3, m2 = 2, r = M.fk(l1, l2, p.t1, p.t2), g = 9.81, c2x = (r.ex + r.x) / 2; return [g * (m1 * r.ex / 2 + m2 * c2x + p.load * r.x), g * (m2 * (c2x - r.ex) + p.load * (r.x - r.ex))]; };

/* ---------------- double slit ---------------- */
/* an optical-bench carrier on the rail at x, with a post holder and a chrome post up to `top` */
const L3f_post = (S, x, top) => { S.box([x, 0.205, 0], [0.12, 0.035, 0.15], "alu", { bev: 0.012 }); S.rod([x, 0.205, 0.15], [x, 0.205, 0.22], 0.022, "black"); S.rod([x, 0.205, 0.22], [x, 0.205, 0.25], 0.035, "black", { bev: 0.01 });
  S.rod([x, 0.24, 0], [x, 0.56, 0], 0.042, "black", { bev: 0.01 }); S.rod([x + 0.042, 0.5, 0], [x + 0.1, 0.5, 0], 0.014, "steel"); S.rod([x, 0.54, 0], [x, top, 0], 0.024, "chrome"); };
/* the light on the screen: a sheet of small squares coloured by the brightness of the fringes there (averaged over each
   square, so fringes finer than a square blur into an even light, as the eye sees them); kept while the values stay */
const L3f_fringeSheet = (sp, col, W, H) => L3keep("L3f_fr" + sp.toPrecision(6) + ":" + col.map(v => v.toFixed(3)).join(",") + ":" + W + "x" + H, () => {
  const nz = 200, ny = 8, half = 15, cell = 2 * half / nz, card = 0.3, p = [], n = [], c = [], i = [];
  for (let j = 0; j <= ny; j++) { const v = j / ny * 2 - 1, g = Math.exp(-v * v * 2.4);
    for (let k = 0; k <= nz; k++) { const mm = -half + k * cell, a = 2 * Math.PI * (mm - cell / 2) / sp, b = 2 * Math.PI * (mm + cell / 2) / sp, I = L3f_clamp(0.5 + (Math.sin(b) - Math.sin(a)) / (2 * (b - a)), 0, 1);
      p.push(0, v * H / 2, mm / half * W / 2); n.push(-1, 0, 0); for (let q = 0; q < 3; q++) c.push(Math.min(1, card + g * col[q] * I * 1.1)); } }
  for (let j = 0; j < ny; j++) for (let k = 0; k < nz; k++) { const a = j * (nz + 1) + k, b = a + nz + 1; i.push(a, b, a + 1, a + 1, b, b + 1); }
  return { p, n, c, i }; });
LAB3D.fringe = { cam: { d: 8, yaw: -0.62, pitch: 0.34 }, build(p, t, S, M) {
  const sp = M.fringe(p.nm, p.d, p.L), cc = M.wavelengthColor(p.nm).map(x => x / 255), top = Math.max(...cc) || 1, col = cc.map(x => x / top);
  const Y = 0.95, xl = -2.42, xs = -1.5, xsc = xs + 0.7 + 0.62 * Math.min(p.L, 6), W = 1.9, Hs = 1.0, dz = Math.min(0.36, 0.04 + 0.26 * Math.sqrt(p.d)), zOf = mm => mm / 15 * W / 2;
  S.floor(7.5, 0);
  /* the optical rail on its two feet, with a white scale in half metres from the slit */
  S.step("光学导轨", "先把光学导轨平放在桌子中间，两只脚都垫稳，按一按不晃。导轨侧面贴着刻度尺，等会儿靠它量双缝到屏的距离。");
  const ra = -3.45, rb = Math.max(0.55, xsc + 0.45), rc = (ra + rb) / 2, rh = (rb - ra) / 2;
  S.box([rc, 0.11, 0], [rh, 0.06, 0.11], "alu", { bev: 0.015 }); S.box([rc, 0.171, 0], [rh - 0.05, 0.003, 0.025], "black", { bev: 0 });
  for (const x of [ra + 0.3, rb - 0.3]) S.box([x, 0.025, 0], [0.09, 0.025, 0.24], "black", { bev: 0.01 });
  S.box([rc, 0.11, 0.111], [rh - 0.08, 0.024, 0.002], "ceramic", { bev: 0 }); for (let k = 0; k <= 10; k++) { const x = xs + 0.31 * k; if (x > rb - 0.1) break; S.box([x, 0.12, 0.114], [0.004, k % 2 ? 0.01 : 0.017, 0.002], "black", { bev: 0 }); }
  /* the laser: a brushed tube in two black rings on a post, a yellow warning sticker, its cable */
  S.step("激光器", "再把激光器装在导轨一头的支杆上，出光口朝着导轨的另一头，拧紧支杆的螺丝。先别打开，电线顺到桌子后面。");
  L3f_post(S, -2.78, Y - 0.12); S.box([-2.78, Y - 0.105, 0], [0.11, 0.02, 0.07], "black", { bev: 0.01 });
  S.lathe([-3.15, Y, 0], L3f_hard([[0, 0], [0.06, 0], [0.075, 0.012], [0.075, 0.05], [0.082, 0.06], [0.082, 0.6], [0.075, 0.62], [0.06, 0.66], [0.06, 0.73], [0.02, 0.735], [0, 0.735]]), "alu", { axis: [1, 0, 0], seg: 40 });
  S.lathe([-2.48, Y, 0], L3f_hard([[0.062, 0], [0.066, 0], [0.066, 0.06], [0.03, 0.065], [0.03, 0.068], [0, 0.068]]), "black", { axis: [1, 0, 0], seg: 40 }); S.lathe([-3.16, Y, 0], L3f_hard([[0, 0], [0.078, 0], [0.078, 0.05], [0, 0.05]]), "black", { axis: [1, 0, 0], seg: 40 });
  for (const x of [-2.95, -2.62]) S.lathe([x, Y, 0], L3f_hard([[0.083, 0], [0.098, 0], [0.098, 0.04], [0.083, 0.04]]), "black", { axis: [1, 0, 0], seg: 40 });
  S.box([-2.8, Y + 0.02, 0.082], [0.09, 0.03, 0.002], [0.95, 0.76, 0.08], { rough: 0.5, bev: 0, rx: -0.25 }); L3P.wire(S, [[-3.16, Y, 0], [-3.3, Y - 0.1, 0], [-3.35, 0.4, 0.15], [-3.3, 0.03, 0.35]], [0.08, 0.08, 0.09], 0.018);
  /* the slide with the double slit, in its holder on a post */
  S.step("双缝片", "接着把双缝片装在中间的支杆上，两条缝要竖直，缝的高度和激光出光口一样高。从侧面看，激光器、双缝要在一条直线上。");
  L3f_post(S, xs, Y - 0.33); S.box([xs, Y, 0], [0.014, 0.33, 0.33], "alu", { bev: 0.012 }); S.box([xs, Y, 0], [0.019, 0.2, 0.2], "black", { bev: 0.004 });
  /* the screen: a card in a holder on its post and a white millimetre scale */
  S.step("光屏", "然后把光屏装在导轨的另一头，屏面正对着双缝，和导轨垂直。屏下边有毫米刻度，等会儿用它量条纹的间距。");
  L3f_post(S, xsc, Y - Hs / 2 - 0.04); S.box([xsc, Y - Hs / 2 - 0.035, 0], [0.04, 0.025, W / 2 + 0.06], "alu", { bev: 0.01 }); for (const s of [-1, 1]) S.box([xsc, Y - 0.1, s * (W / 2 + 0.035)], [0.03, Hs / 2 - 0.05, 0.022], "alu", { bev: 0.008 });
  S.box([xsc + 0.004, Y, 0], [0.012, Hs / 2, W / 2], "paper", { color: [0.3, 0.3, 0.29] });
  for (let mm = -15; mm <= 15; mm += 5) S.box([xsc - 0.014, Y - Hs / 2 + 0.07, zOf(mm)], [0.002, mm ? 0.02 : 0.035, 0.003], "ceramic", { bev: 0 }); S.box([xsc - 0.014, Y - Hs / 2 + 0.05, 0], [0.002, 0.002, W / 2 - 0.02], "ceramic", { bev: 0 });
  /* switching the laser on: the beam to the slits, the bright spot on the slide, the two slits lit from behind */
  S.step("打开激光", "最后关掉屋里的灯，打开激光。千万不要直视激光，也别让它照进别人的眼睛。光穿过两条缝，在屏上排出一排明暗相间的条纹，量一量相邻两条亮纹隔多远。");
  S.rod([xl, Y, 0], [xs - 0.02, Y, 0], 0.011, "beam", { color: col, e: 2.2 }); S.light([xl + 0.005, Y, 0], 0.012, col, 0.8);
  S.light([xs - 0.025, Y, 0], 0.018, col, 0.7); for (const s of [-1, 1]) S.box([xs + 0.0195, Y, s * dz / 2], [0.002, 0.11, 0.0045], col, { e: 2.6, bev: 0 });
  /* the waves leaving the two slits (rings that move outward) and the directions where they arrive in step */
  const lw = L3f_clamp(0.085 + (p.nm - 380) / 370 * 0.085, 0.06, 0.25), rmax = Math.min(1.0, xsc - xs - 0.12), ph = (t * 0.45) % 1;
  for (const s of [-1, 1]) for (let k = 0; (k + ph) * lw < rmax; k++) { const rr = (k + ph) * lw, pts = []; for (let j = 0; j <= 12; j++) { const q = -1.1 + 2.2 * j / 12; pts.push([xs + 0.03 + rr * Math.cos(q), Y, s * dz / 2 + rr * Math.sin(q)]); } S.path(pts, 0.005, col, { a: 0.6 * (1 - rr / rmax) }); }
  const nb = Math.floor(15 / sp); if (2 * nb + 1 <= 15) for (let m = -nb; m <= nb; m++) S.path([[xs + 0.03, Y, 0], [xsc - 0.03, Y, zOf(m * sp)]], 0.004, col, { a: 0.22 });
  /* the fringes on the screen */
  S.mesh([xsc - 0.012, Y, 0], L3f_fringeSheet(sp, col, W, Hs), [1, 1, 1], { rough: 0.85, e: 1.1 });
  S.label([xsc - 0.02, Y + 0.2, zOf(Math.min(sp / 2, 12))], "条纹间距 " + sp.toFixed(2) + " mm", "gold"); S.label([-2.85, Y + 0.08, 0], "波长 " + p.nm + " nm", col); S.label([xs, Y + 0.33, 0], "缝距 " + num(p.d) + " mm", "ink");
  if (sp < 0.3) S.label([xsc, Y + Hs / 2 + 0.35, 0], "条纹太密：看上去是均匀的一片亮", "hot", { free: true }); else S.label([(xs + xsc) / 2, 0.17, 0.11], "屏距 " + num(p.L) + " m", "ink");
  return { at: [(ra + rb) / 2 + 0.1, 0.72, 0.1], d: 2.2 + (rb - ra) * 0.82 + Math.max(0, rb - ra - 4) * 0.4 }; } };

/* ---------------- unit circle ---------------- */
LAB3D.circle = { cam: { d: 9.2, yaw: 0.42, pitch: 0.34 }, build(p, t, S, M) {
  const a = M.rad(p.deg), s = Math.sin(a), co = Math.cos(a), C = [0, 1.75, 0], R = 1.15, Rd = 1.4, zf = 0.06, Pn = [C[0] + R * co, C[1] + R * s];
  const lo = Math.min(0, p.deg), hi = Math.max(360, p.deg), Lw = 3.2, u = b => (b - lo) / (hi - lo) * Lw, x0 = 1.95, zb = 0.22, zc0 = 0.5, yb = 0.15;
  /* the wheel and the sine board lean back a little (ph) so their faces catch the light from above. T takes a point drawn
     upright (the disc in the x-y plane) to its leaning place; F(q) is the turn of a part rotated by q on the disc face.
     Leaning keeps x, so the pin's shadow straight down still lands at R·cos on the board lying on the base. */
  const ph = 0.3, cph = Math.cos(ph), sph = Math.sin(ph), Z = [0, sph, cph];
  const T = v => [v[0], C[1] + (v[1] - C[1]) * cph + v[2] * sph, -(v[1] - C[1]) * sph + v[2] * cph];
  const F = q => L3f_eul([Math.cos(q), Math.sin(q) * cph, -Math.sin(q) * sph], [-Math.sin(q), Math.cos(q) * cph, -Math.cos(q) * sph], Z);
  const Pp = T([Pn[0], Pn[1], 0.3]), ink = [0.1, 0.1, 0.11];
  S.floor(8.5, 0, "bench", { at: [1.8, 0, 1.4] }); S.box([1.8, 0.05, 1.6], [3.55, 0.05, 2.35], "wood", { bev: 0.02 });
  /* the crank wheel: a turned aluminium disc on a bearing post, with a ceramic face engraved every 10 degrees, its axes and the unit circle */
  S.step("轴承座", "先把轴承座立在木板上：铸铁底座压住木板，竖杆顶上是装着轴承的方块，前面伸出一根钢轴。用手转一转钢轴，要转得顺、不晃动。");
  const Bk = T([0, C[1], -0.38]); S.lathe([0, 0.1, Bk[2]], L3f_hard([[0, 0], [0.2, 0], [0.2, 0.04], [0.08, 0.06], [0, 0.06]]), "iron"); S.rod([0, 0.14, Bk[2]], [0, Bk[1] - 0.1, Bk[2]], 0.07, "alu");
  S.box(Bk, [0.15, 0.15, 0.09], "iron", { ...F(0), bev: 0.03 }); S.rod(T([0, C[1], -0.3]), T([0, C[1], -0.07]), 0.045, "steel");
  S.step("刻度圆盘", "再把铝圆盘套在钢轴上，白色的刻度面朝外，每一小格是十度。盘面上画着横竖两条轴和一个圆，这个圆的半径就算作一，叫单位圆。");
  S.lathe(T([C[0], C[1], -0.08]), L3f_hard([[0, 0], [Rd - 0.02, 0], [Rd, 0.02], [Rd, 0.12], [Rd - 0.02, 0.14], [0.26, 0.14], [0.24, 0.17], [0.13, 0.19], [0, 0.19]]), "alu", { axis: Z, seg: 72 });
  S.lathe(T([C[0], C[1], zf]), L3f_hard([[0, 0], [1.345, 0], [1.345, 0.004], [0, 0.004]]), "ceramic", { axis: Z, seg: 72 });
  for (let k = 0; k < 36; k++) { const q = k * Math.PI / 18, big = k % 9 === 0 ? 2 : k % 3 === 0 ? 1 : 0, r0 = [1.27, 1.22, 1.17][big]; S.box(T([C[0] + Math.cos(q) * (r0 + 1.34) / 2, C[1] + Math.sin(q) * (r0 + 1.34) / 2, zf + 0.006]), [(1.34 - r0) / 2, [0.005, 0.007, 0.009][big], 0.002], ink, { ...F(q), bev: 0 }); }
  S.lathe(T([C[0], C[1], zf + 0.004]), L3f_hard([[R - 0.006, 0], [R + 0.006, 0], [R + 0.006, 0.003], [R - 0.006, 0.003]]), ink, { axis: Z, seg: 96 });
  S.box(T([C[0], C[1], zf + 0.006]), [R + 0.1, 0.004, 0.002], ink, { ...F(0), bev: 0 }); S.box(T([C[0], C[1], zf + 0.006]), [0.004, R + 0.1, 0.002], ink, { ...F(0), bev: 0 });
  /* the crank (a steel bar from the hub to the pin), a hex nut, the brass pin and its wooden handle */
  S.step("曲柄和手柄", "接着装曲柄：钢条的一头用六角螺母拧在圆盘中心，另一头的铜销正好落在单位圆上。铜销上套着木手柄，握住它就能带着圆盘转。");
  S.box(T([C[0] + R / 2 * co, C[1] + R / 2 * s, 0.13]), [R / 2 + 0.07, 0.04, 0.018], "steel", { ...F(a), bev: 0.015 }); S.lathe(T([C[0], C[1], 0.148]), L3f_hard([[0, 0], [0.075, 0], [0.075, 0.05], [0, 0.05]]), "steel", { axis: Z, seg: 6 });
  S.rod(T([Pn[0], Pn[1], 0.06]), T([Pn[0], Pn[1], 0.33]), 0.032, "brass"); S.lathe(T([Pn[0], Pn[1], 0.33]), [[0, 0], [0.045, 0], [0.06, 0.03], [0.066, 0.1], [0.055, 0.15], [0, 0.165]], "wood", { axis: Z, seg: 32 });
  /* graph paper on a leaning board held by two posts (the sine) and lying on the base (the cosine): grid lines every
     90 degrees, a bent steel wire, a bead where the pin's projection falls, and the part already drawn as a bright mark */
  S.step("坐标纸板", "然后在圆盘旁边立一块贴着坐标纸的板，后面用两根支杆撑住；再在圆盘前面的木板上平铺一张坐标纸。纸上每隔九十度有一条竖线。", { at: T([x0 + Lw / 2, C[1] + R * 0.5, zb]) });
  const grid = [], deg90 = []; for (let b = Math.ceil(lo / 90) * 90; b <= hi + 1e-9; b += 90) deg90.push(b);
  S.box(T([x0 + Lw / 2, C[1], zb - 0.02]), [Lw / 2 + 0.15, R + 0.27, 0.018], "paper", { ...F(0), bev: 0.006 });
  for (const x of [x0 + 0.1, x0 + Lw - 0.1]) { const tp = T([x, C[1] + 0.3, zb - 0.07]); S.rod([x, 0.1, tp[2]], tp, 0.03, "alu"); S.lathe([x, 0.1, tp[2]], L3f_hard([[0, 0], [0.08, 0], [0.08, 0.025], [0, 0.025]]), "iron"); }
  S.box([0, yb - 0.025, zc0 + Lw / 2], [R + 0.15, 0.012, Lw / 2 + 0.15], "paper", { bev: 0.006 });
  for (const v of [-1, -0.5, 0, 0.5, 1]) { grid.push([T([x0 + Lw / 2, C[1] + v * R, zb]), [Lw / 2, v ? 0.003 : 0.006, 0.001], 1]); grid.push([[v * R, yb - 0.012, zc0 + Lw / 2], [v ? 0.003 : 0.006, 0.001, Lw / 2], 0]); }
  for (const b of deg90) { grid.push([T([x0 + u(b), C[1], zb]), [b ? 0.003 : 0.006, R + 0.08, 0.001], 1]); grid.push([[0, yb - 0.012, zc0 + u(b)], [R + 0.08, 0.001, b ? 0.003 : 0.006], 0]); }
  for (const [c, h, up] of grid) S.box(c, h, h.includes(0.006) ? [0.25, 0.3, 0.42] : [0.55, 0.68, 0.84], { ...(up ? F(0) : {}), bev: 0, rough: 0.7 });
  const N = 72, ws = [], wc = [], ts = [], tc = []; for (let k = 0; k <= N; k++) { const b = lo + (hi - lo) * k / N, q = M.rad(b); ws.push(T([x0 + u(b), C[1] + R * Math.sin(q), zb + 0.03])); wc.push([R * Math.cos(q), yb + 0.02, zc0 + u(b)]); }
  const nt = Math.min(72, Math.max(2, Math.ceil(Math.abs(p.deg) / 5))); for (let k = 0; k <= nt; k++) { const b = p.deg * k / nt, q = M.rad(b); ts.push(T([x0 + u(b), C[1] + R * Math.sin(q), zb + 0.03])); tc.push([R * Math.cos(q), yb + 0.02, zc0 + u(b)]); }
  S.step("钢丝和小珠", "再把两根弯好的钢丝贴在两张坐标纸上：立着的那根弯成正弦曲线，平放的那根弯成余弦曲线。每根钢丝上穿一颗小珠，红珠管正弦，蓝珠管余弦。", { at: T([x0 + Lw / 2, C[1], zb + 0.03]) });
  S.path(ws, 0.011, "steel", { ov: false, cap: true }); S.path(wc, 0.011, "steel", { ov: false, cap: true });
  const bs = T([x0 + u(p.deg), C[1] + R * s, zb + 0.03]), bc = [R * co, yb + 0.02, zc0 + u(p.deg)]; S.ball(bs, 0.055, [0.82, 0.3, 0.12], { rough: 0.3 }); S.ball(bc, 0.055, [0.18, 0.38, 0.75], { rough: 0.3 });
  /* turning the crank: on the disc, as marks, the angle turned so far (a spiral when it is more than a turn), cos along x
     and sin up; on the boards the part already drawn and the lines from the pin to the two beads */
  S.step("转动曲柄", "最后握住手柄慢慢转。转到哪个角度，红珠就停在铜销的高度上，这就是正弦值；蓝珠就对齐铜销的左右位置，这就是余弦值。转满一圈，小珠正好走完一段波浪。", { at: T([Pn[0], Pn[1], 0.42]) });
  if (Math.abs(a) > 0.01) { const N = Math.min(200, Math.max(8, Math.ceil(Math.abs(a) / (Math.PI / 30)))), arc = []; for (let k = 0; k <= N; k++) { const b = a * k / N, rr = 0.36 + 0.07 * Math.abs(b) / (2 * Math.PI); arc.push(T([C[0] + Math.cos(b) * rr, C[1] + Math.sin(b) * rr, zf + 0.012])); } S.path(arc, 0.012, "gold"); }
  S.path([T([C[0], C[1], 0.085]), T([Pn[0], C[1], 0.085])], 0.014, "blue"); S.path([T([Pn[0], C[1], 0.085]), T([Pn[0], Pn[1], 0.085])], 0.014, "hot");
  if (Math.abs(p.deg) > 0.5) { S.path(ts, 0.022, "hot", { a: 0.85 }); S.path(tc, 0.022, "blue", { a: 0.85 }); }
  S.path([Pp, bs], 0.008, "hot", { a: 0.6 }); S.path([Pp, [Pp[0], yb + 0.02, Pp[2]], bc], 0.008, "blue", { a: 0.6 });
  /* labels: sin and cos at their beads; the angle (and tan = sin / cos when it exists) at the hub */
  const und = Math.abs(co) < 1e-9; S.label(bs, "sin " + s.toFixed(4), "hot"); S.label(bc, "cos " + co.toFixed(4), "blue");
  S.label(T([C[0] - Rd * 0.72, C[1] - Rd * 0.5, 0.1]), "角度 " + p.deg + "° = " + (a / Math.PI).toFixed(3) + " π" + (und ? "" : " · tan " + (s / co).toFixed(4)), "gold");
  if (und) S.label(T([C[0] + Rd * 0.7, C[1] - Rd * 0.7, 0.1]), "tan 不存在", "bad");
  return { at: [1.75, 1.2, 1.3] }; } };

/* ---------------- gears ---------------- */
/* a curved arrow (a mark) around c in the x-y plane at radius r, from angle a0 turning by da */
const L3f_turnArrow = (S, c, r, a0, da, col) => { const pts = []; for (let k = 0; k <= 16; k++) { const q = a0 + da * k / 16; pts.push([c[0] + Math.cos(q) * r, c[1] + Math.sin(q) * r, c[2]]); } S.path(pts, 0.018, col, { a: 0.9 });
  const q = a0 + da, tip = [c[0] + Math.cos(q + Math.sign(da) * 0.12) * r, c[1] + Math.sin(q + Math.sign(da) * 0.12) * r, c[2]]; S.cone(pts[16], tip, 0.05, col, { ov: true }); };
LAB3D.gears = { cam: { d: 9.4, yaw: 0.42, pitch: 0.28 }, build(p, t, S) {
  const i = p.z2 / p.z1, eff = 0.97, m = Math.min(0.09, 5.4 / (p.z1 + p.z2 + 4), 3.8 / (Math.max(p.z1, p.z2) + 2)), R1 = p.z1 * m / 2, R2 = p.z2 * m / 2, Rm = Math.max(R1, R2), yc = Rm + m + 0.55;
  const x1 = -(R1 + R2) / 2, x2 = x1 + R1 + R2, w = 0.24, sp = L3f_clamp(p.rpm / 3000, 0.05, 3), a1 = t * sp * 2, a2 = Math.PI + Math.PI / p.z2 - a1 / i;
  const xl = Math.min(x1 - R1, x2 - R2) - 0.4, xr = Math.max(x1 + R1, x2 + R2) + 0.4, top = yc + Rm + 0.3, few = Math.min(p.z1, p.z2);
  S.floor(Math.max(6, (xr - xl) * 0.9), 0);
  /* the frame: a base plate on rubber feet, an upright plate with two gussets, bearing flanges for the two shafts */
  S.step("底板", "先把铝底板放在桌上，四个角下面垫着橡胶脚，压一压四角都不翘。它是整台齿轮箱的地基。");
  S.box([(xl + xr) / 2, 0.05, -0.12], [(xr - xl) / 2, 0.04, 0.72], "alu", { bev: 0.015 }); for (const x of [xl + 0.12, xr - 0.12]) for (const z of [-0.74, 0.5]) S.rod([x, 0, z], [x, 0.012, z], 0.07, "rubber");
  S.step("立板", "再把立板竖在底板后边，两侧用三角形的加强筋撑住，拧紧四颗螺栓。立板要和底板垂直，推一推不晃。");
  S.box([(xl + xr) / 2, (top + 0.09) / 2, -0.43], [(xr - xl) / 2, (top - 0.09) / 2, 0.035], "alu", { bev: 0.015 }); for (const x of [xl + 0.06, xr - 0.06]) S.extrude([x, 0.09, -0.47], [[0, 0], [0.55, 0], [0, Math.min(1.4, top * 0.55)]], 0.03, "alu", { ry: Math.PI / 2, bev: 0.006 });
  for (const x of [xl + 0.16, xr - 0.16]) for (const y of [0.3, top - 0.14]) S.lathe([x, y, -0.395], L3f_hard([[0, 0], [0.04, 0], [0.04, 0.022], [0.03, 0.03], [0, 0.03]]), "steel", { axis: [0, 0, 1], seg: 6 });
  /* the motor behind the plate on four standoffs */
  S.step("电机", "接着把电机装到立板背后，用四根钢支撑柱托住，电机轴从立板的孔里穿到前面。四颗螺丝按对角的顺序拧紧，电机才不会歪。");
  L3P.motor(S, [x1, yc, -1.28], [0, 0, 1], 0.24, 0.7); for (const [dx, dy] of [[1, 1], [1, -1], [-1, 1], [-1, -1]]) S.rod([x1 + dx * 0.15, yc + dy * 0.15, -0.58], [x1 + dx * 0.15, yc + dy * 0.15, -0.46], 0.018, "steel");
  S.step("轴承和轴", "然后在立板前面装两个轴承座，插上两根钢轴：一根接着电机，另一根是输出轴。用手转一转，两根轴都要转得顺滑、不卡。");
  for (const x of [x1, x2]) { S.lathe([x, yc, -0.4], L3f_hard([[0.05, 0], [0.16, 0], [0.16, 0.03], [0.1, 0.05], [0.1, 0.11], [0.05, 0.11]]), "steel", { axis: [0, 0, 1], seg: 40 }); S.rod([x, yc, -0.42], [x, yc, 0], 0.035, "steel"); }
  /* the two meshed spur gears: steel pinion on the motor, brass wheel on the output */
  S.step("齿轮", "现在把钢齿轮套在电机轴上，铜齿轮套在输出轴上，让两个齿轮的齿互相咬住。咬合要不松不紧，用手拨一圈没有卡顿，再拧紧顶丝。");
  L3P.gear(S, [x1, yc, 0], R1, p.z1, w, a1, "steel"); L3P.gear(S, [x2, yc, 0], R2, p.z2, w, a2, "brass");
  /* the output shaft with a coupling in front */
  S.step("联轴器", "再在输出轴前端装上伸出来的轴头和联轴器，拧紧联轴器上的顶丝。以后要带动的机器就从这里接上去。");
  S.rod([x2, yc, 0.1], [x2, yc, 0.62], 0.035, "chrome"); S.lathe([x2, yc, 0.36], L3f_hard([[0, 0], [0.09, 0], [0.09, 0.16], [0, 0.16]]), "alu", { axis: [0, 0, 1] }); S.rod([x2, yc + 0.085, 0.44], [x2, yc + 0.11, 0.44], 0.014, "black", { bev: 0 });
  /* the motor's leads */
  S.step("电机导线", "最后接电机的两根线：红线接电源正极，黑线接负极。接线的时候电源要关着。");
  L3P.wire(S, [[x1 - 0.1, yc - 0.2, -1.25], [x1 - 0.2, yc - 0.5, -1.3], [x1 - 0.25, 0.12, -1.1], [x1 - 0.5, 0.11, -0.8]], [0.7, 0.1, 0.08], 0.02); L3P.wire(S, [[x1 + 0.1, yc - 0.2, -1.25], [x1, yc - 0.55, -1.32], [x1 - 0.1, 0.12, -1.12], [x1 - 0.42, 0.11, -0.85]], [0.08, 0.08, 0.09], 0.02);
  /* switching on: which way each gear turns; a tooth broken off when there are too few */
  S.step("通电", "一切装好，打开电源。电机带着钢齿轮转起来，铜齿轮跟着往反方向转。手指和头发离齿轮远一点，别被卷进去。数一数两个齿轮每分钟各转几圈，比一比就是传动比。");
  if (few < 12) { const tm = Math.max(m, 0.05); S.extrude([few === p.z1 ? x1 + 0.2 : x2 - 0.2, 0.1 + 0.02, 0.35], [[-tm, 0], [tm, 0], [tm * 0.45, tm * 1.6], [-tm * 0.45, tm * 1.6]], 0.2, few === p.z1 ? "steel" : "brass", { rx: Math.PI / 2, rz: 0.4, bev: 0.008 }); }
  L3f_turnArrow(S, [x1, yc, 0.2], R1 + m + 0.16, Math.PI * 0.55, 1.0, "mint"); L3f_turnArrow(S, [x2, yc, 0.2], R2 + m + 0.16, Math.PI * 0.45, -0.8, "gold");
  S.label([x1, yc + R1 + m, 0.12], "电机 " + p.z1 + " 齿 · " + num(p.rpm) + " 转/分", "mint"); S.label([x2 + R2 * 0.55, yc + R2 * 0.75, 0.12], "输出 " + p.z2 + " 齿 · " + num(p.rpm / i) + " 转/分", "gold");
  S.label([x2, yc - 0.09, 0.5], "输出扭矩 " + num(p.tq * i * eff) + " N·m", "gold");
  const ratio = i >= 1 ? i.toFixed(2) + " : 1（减速）" : "1 : " + (1 / i).toFixed(2) + "（增速）";
  if (few < 12) S.label([(xl + xr) / 2, -0.12, 0.7], "齿数太少：一受力就断齿", "bad", { free: true });
  else if (i > 8 || i < 1 / 8) S.label([(xl + xr) / 2, -0.12, 0.7], "传动比 " + ratio + "：一级太大", "hot", { free: true });
  else if (few < 17) S.label([(xl + xr) / 2, -0.12, 0.7], "传动比 " + ratio + "：少于 17 齿有根切", "hot", { free: true });
  else S.label([(xl + xr) / 2, -0.12, 0.7], "传动比 " + ratio, "ink", { free: true });
  return { at: [(xl + xr) / 2, top * 0.48, -0.1], d: 3.5 + Math.max(xr - xl, top * 1.3) * 1.05 }; } };

/* ---------------- two-link robot arm ---------------- */
/* the outline of a link: rounded ends of radii ra (at 0) and rb (at L), straight tapered sides */
const L3f_link = (L, ra, rb) => { const sh = []; for (let k = 0; k <= 12; k++) { const q = Math.PI / 2 + k / 12 * Math.PI; sh.push([ra * Math.cos(q), ra * Math.sin(q)]); } for (let k = 0; k <= 12; k++) { const q = -Math.PI / 2 + k / 12 * Math.PI; sh.push([L + rb * Math.cos(q), rb * Math.sin(q)]); } return sh; };
/* a joint housing along z from z0 to z1 at (x, y): painted body, aluminium cap and a status light ring */
const L3f_joint = (S, x, y, z0, z1, r, led, k) => { S.lathe([x, y, z0], L3f_hard([[0, 0], [r * 0.92, 0], [r, r * 0.08], [r, z1 - z0 - r * 0.08], [r * 0.92, z1 - z0], [0, z1 - z0]]), [0.86, 0.87, 0.86], { axis: [0, 0, 1], rough: 0.35, seg: 48 });
  S.lathe([x, y, z1], L3f_hard([[0, 0], [r * 0.78, 0], [r * 0.8, 0.02], [r * 0.3, 0.035], [0, 0.035]]), "alu", { axis: [0, 0, 1], seg: 48 }); S.lathe([x, y, z1 - 0.002], L3f_hard([[r * 0.82, 0], [r * 0.95, 0], [r * 0.95, 0.008], [r * 0.82, 0.008]]), led, { axis: [0, 0, 1], seg: 48, e: k }); };
LAB3D.arm = { cam: { d: 7.8, yaw: 0.42, pitch: 0.2 }, build(p, t, S, M) {
  const r = M.fk(1.2, 0.9, p.t1, p.t2), tq = L3f_armTorque(M, p), over = Math.abs(tq[0]) > p.tmax, B = [0, 2.65], a1 = M.rad(p.t1), a12 = M.rad(p.t1 + p.t2), z1 = 0.3, z2 = 0.62, grey = [0.86, 0.87, 0.86];
  const E = [B[0] + r.ex, B[1] + r.ey], H = [B[0] + r.x, B[1] + r.y], d1 = [Math.cos(a1), Math.sin(a1)], d2 = [Math.cos(a12), Math.sin(a12)], n2 = [-d2[1], d2[0]], led = S.building ? [0.22, 0.24, 0.27] : over ? [1, 0.12, 0.08] : [0.3, 0.7, 1], ledK = S.building ? 0 : over ? 1.6 + 0.6 * Math.sin(t * 8) : 1.2;
  S.floor(6.5, 0);
  /* the column on its bolted cast foot */
  S.step("底座和立柱", "先把铸铁底座放在地上，六颗螺栓全部拧紧，再把立柱竖直装在底座正中。手臂一动就会用力晃，底座必须固定得纹丝不动。");
  S.lathe([0, 0, 0], L3f_hard([[0, 0], [0.45, 0], [0.45, 0.06], [0.32, 0.1], [0.2, 0.12], [0, 0.12]]), "iron"); for (let k = 0; k < 6; k++) { const q = k * Math.PI / 3 + 0.3; S.lathe([Math.cos(q) * 0.37, 0.06, Math.sin(q) * 0.37], L3f_hard([[0, 0], [0.035, 0], [0.035, 0.03], [0, 0.03]]), "steel", { seg: 6 }); }
  S.rod([0, 0.1, 0], [0, B[1] - 0.18, 0], 0.15, [0.86, 0.87, 0.86], { rough: 0.35 }); S.lathe([0, B[1] - 0.32, 0], L3f_hard([[0, 0], [0.2, 0], [0.2, 0.05], [0, 0.05]]), "alu");
  /* the shoulder joint, the upper arm (a painted tube with aluminium collars), the elbow joint and the forearm tube;
     each tube meets the side of the joint housings, the forearm sits further out so the two links pass each other */
  const link = (P, Q, d, z, r, rp, rq) => { S.rod([P[0], P[1], z], [Q[0], Q[1], z], r, grey, { rough: 0.35 });
    for (const [c, k] of [[P, rp], [Q, -rq]]) { const o = [c[0] + d[0] * k, c[1] + d[1] * k, z], o2 = [o[0] + d[0] * Math.sign(k) * 0.07, o[1] + d[1] * Math.sign(k) * 0.07, z]; S.rod(o, o2, r * 1.12, "alu", { bev: 0.01 }); } };
  S.step("肩关节", "再把肩关节装到立柱顶上，对准螺孔拧紧。关节里面是电机和减速器，整条手臂的上下转动都靠它，外圈那一圈是指示灯。");
  L3f_joint(S, B[0], B[1], -0.24, 0.44, 0.25, led, ledK);
  S.step("大臂", "接着把大臂的一头插进肩关节侧面的接口，拧紧铝箍，用手扳一扳，大臂和关节之间不能有松动。");
  link(B, E, d1, z1, 0.1, 0.22, 0.14);
  S.step("肘关节", "然后在大臂的另一头装上肘关节，同样对准拧紧。它管小臂的转动，就像人的胳膊肘。");
  L3f_joint(S, E[0], E[1], 0.16, 0.78, 0.165, led, S.building ? 0 : 1.2);
  S.step("小臂", "再把小臂装在肘关节的外侧，比大臂往外错开一点，这样两节手臂转起来不会互相碰到。");
  link(E, H, d2, z2, 0.08, 0.14, 0.07);
  /* the wrist and a two-finger gripper holding the load's wire; the hooked weight hangs straight down */
  S.step("手腕和夹爪", "接着在小臂末端装上手腕和两指夹爪，手指内侧贴着防滑橡胶。要举重物的话，把重物的挂绳夹在两指中间，重物自然垂下。");
  S.lathe([H[0], H[1], z2 - 0.13], L3f_hard([[0, 0], [0.1, 0], [0.105, 0.02], [0.105, 0.24], [0.09, 0.26], [0, 0.26]]), grey, { axis: [0, 0, 1], rough: 0.35, seg: 40 });
  S.box([H[0] + d2[0] * 0.15, H[1] + d2[1] * 0.15, z2], [0.085, 0.075, 0.06], "alu", { rz: a12, bev: 0.02 });
  for (const s of [-1, 1]) { S.box([H[0] + d2[0] * 0.3 + n2[0] * s * 0.045, H[1] + d2[1] * 0.3 + n2[1] * s * 0.045, z2], [0.075, 0.016, 0.045], "steel", { rz: a12, bev: 0.008 }); S.box([H[0] + d2[0] * 0.33 + n2[0] * s * 0.027, H[1] + d2[1] * 0.33 + n2[1] * s * 0.027, z2], [0.04, 0.005, 0.04], "rubber", { rz: a12, bev: 0.003 }); }
  const G = [H[0] + d2[0] * 0.33, H[1] + d2[1] * 0.33, z2]; let wc = null;
  if (p.load > 0) { const hw = 0.17 + 0.09 * Math.cbrt(p.load), eyeY = G[1] - 0.12, base = [G[0], eyeY - hw * 1.2104, z2]; S.path([G, [G[0], eyeY + 0.01, z2]], 0.008, "steel", { ov: false }); L3P.weight(S, base, hw, "brass"); wc = [G[0] + hw * 0.36, base[1] + hw * 0.4, z2]; }
  /* the controller with a torque dial, an emergency stop and its cable */
  S.step("控制箱", "然后把控制箱放在旁边，用电缆接到立柱底部。箱上有一块扭矩表和一个红色的急停按钮，出了意外一拍就停。");
  const cx = -1.45, f = Math.abs(tq[0]) / p.tmax * 0.75; S.box([cx, 0.42, 0.55], [0.36, 0.42, 0.25], [0.6, 0.62, 0.64], { rough: 0.45, bev: 0.03 }); L3P.gauge(S, [cx - 0.08, 0.5, 0.84], 0.2, f, 0.75);
  S.lathe([cx + 0.22, 0.84, 0.55], L3f_hard([[0, 0], [0.075, 0], [0.075, 0.02], [0, 0.02]]), [0.92, 0.75, 0.1], { rough: 0.4 }); S.lathe([cx + 0.22, 0.86, 0.55], [[0.03, 0], [0.06, 0.02], [0.065, 0.05], [0.04, 0.065], [0, 0.068]], [0.75, 0.08, 0.06], { rough: 0.3 });
  L3P.wire(S, [[cx + 0.3, 0.12, 0.35], [cx + 0.6, 0.025, 0.3], [-0.5, 0.025, 0.15], [-0.18, 0.06, 0.08]], [0.08, 0.08, 0.09], 0.028);
  /* switching on: the controller's light, and the circle the hand can reach */
  S.step("通电", "最后人站到手臂够不着的地方，再打开电源。电机发力撑住手臂，看控制箱上的扭矩表：指针进了红区，就说明肩关节的电机举不动了。");
  S.light([cx + 0.22, 0.32, 0.805], 0.018, over ? [1, 0.15, 0.1] : [0.3, 1, 0.45], 0.9);
  S.ring([B[0], B[1], z1], 2.1, 0.005, "dim", { axis: "z", a: 0.35, n: 120 });
  S.label([B[0], B[1] + 0.27, 0.2], "肩 / 肘力矩 " + tq[0].toFixed(1) + " / " + tq[1].toFixed(1) + " N·m", over ? "bad" : "ink"); S.label(G, "末端坐标 " + r.x.toFixed(2) + ", " + r.y.toFixed(2) + " m", "gold");
  if (wc) S.label(wc, "重物 " + p.load + " kg", "hot");
  if (over) S.label([cx, 0.9, 0.55], "举不动：电机只有 " + p.tmax + " N·m", "bad"); else if (p.t2 === 0) S.label([E[0], E[1] + 0.2, z2 + 0.1], "完全伸直：奇异位形", "hot");
  return { at: [0.2, 2.45, 0.3] }; } };

/* ---------------- solar panel ---------------- */
LAB3D.solar = { cam: { d: 9, yaw: -0.5, pitch: 0.22 }, build(p, t, S, M) {
  const irr = [1000, 500, 150][p.sky], P = M.solar(p.A, p.eff / 100, p.sun, p.tilt) * irr / 1000, inc = Math.abs(90 - p.sun - p.tilt), sa = M.rad(p.sun), ta = M.rad(p.tilt), day = p.A * p.eff / 100 * p.psh * 0.8, rated = p.A * p.eff * 10;
  const n = L3f_clamp(Math.round(p.A / 5), 1, 4), Lm = 1.7, Wm = 1.0, gap = 0.05, Wt = n * Wm + (n - 1) * gap, hinge = [-0.85, 0.45, 0], uu = [Math.cos(ta), Math.sin(ta), 0], nn = [-Math.sin(ta), Math.cos(ta), 0];
  const at = (f, z = 0, o = 0) => [hinge[0] + uu[0] * Lm * f + nn[0] * o, hinge[1] + uu[1] * Lm * f + nn[1] * o, z], ctr = at(0.5, 0, 0.04), sd = [-Math.cos(sa), Math.sin(sa), 0], sun = L3f_add(ctr, L3f_mul(sd, 3.9));
  S.floor(8, 0); S.box([0, 0.04, 0], [1.55, 0.04, Wt / 2 + 0.35], "concrete", { bev: 0.02 });
  /* the stand: two rails under the modules, a hinge bar along the lower edge, short front legs and the back struts */
  S.step("支架", "先把铝支架用膨胀螺栓固定在水泥台上：前面是短腿，后面是斜撑，上面两根导轨托着光伏板。调好倾斜的角度，再把所有螺栓拧紧。");
  const rz = [-(Wt / 2 - Math.min(0.3, Wt / 4)), Wt / 2 - Math.min(0.3, Wt / 4)];
  for (const z of rz) { S.box(at(0.5, z, -0.045), [Lm / 2 + 0.05, 0.025, 0.03], "alu", { rz: ta, bev: 0.006 }); const h = at(0, z, -0.045), q = at(0.72, z, -0.07);
    S.rod([h[0], 0.08, z], [h[0], h[1] - 0.02, z], 0.035, "alu"); S.rod([q[0], 0.08, z], q, 0.03, "alu"); S.box([h[0], 0.09, z], [0.07, 0.012, 0.07], "steel", { bev: 0.004 }); S.box([q[0], 0.09, z], [0.07, 0.012, 0.07], "steel", { bev: 0.004 }); }
  S.rod(at(0, -Wt / 2, -0.045), at(0, Wt / 2, -0.045), 0.03, "chrome");
  /* the modules: cells under glass in an aluminium frame, a junction box behind each */
  S.step("光伏板", "再把光伏板一块块放到导轨上，玻璃面朝上，用压块把边框夹紧在导轨上。板背后的黑盒子是接线盒。搬的时候别压玻璃，也别踩上去。");
  for (let k = 0; k < n; k++) { const z = -Wt / 2 + Wm / 2 + k * (Wm + gap);
    S.box(at(0.5, z, 0.018), [Lm / 2 - 0.035, 0.012, Wm / 2 - 0.035], "solar", { rz: ta, ts: 1.25, bev: 0.002 }); S.box(at(0.5, z, 0.034), [Lm / 2 - 0.03, 0.004, Wm / 2 - 0.03], "glass", { rz: ta, bev: 0.002 });
    for (const s of [-1, 1]) { S.box(at(0.5, z + s * (Wm / 2 - 0.02), 0.02), [Lm / 2, 0.024, 0.02], "alu", { rz: ta, bev: 0.004 }); S.box(at(0.5 + s * (0.5 - 0.012), z, 0.02), [0.02, 0.024, Wm / 2 - 0.035], "alu", { rz: ta, bev: 0.004 }); }
    S.box(at(0.82, z, -0.03), [0.07, 0.02, 0.05], "black", { rz: ta, bev: 0.006 }); }
  /* the inverter with its watt meter, and the cable from the panel */
  S.step("逆变器", "接着在旁边立起逆变器。光伏板发出的是直流电，逆变器把它变成家里能用的交流电，表盘上显示正在发多少瓦。");
  const ix = 1.35, iz = Wt / 2 + 0.1; S.box([ix, 0.48, iz], [0.3, 0.4, 0.12], [0.86, 0.87, 0.86], { rough: 0.4, bev: 0.025 }); L3P.gauge(S, [ix, 0.56, iz + 0.165], 0.19, rated > 0 ? P / rated : 0, 1.2);
  S.step("电缆", "然后用电缆把接线盒连到逆变器。光伏板一见光就带电，接线前先用不透光的布把板盖住，手别碰插头里的金属片。", { at: [ix - 0.35, 0.21, iz - 0.2] });
  L3P.wire(S, [at(0.82, -Wt / 2 + Wm / 2, -0.05), at(0.7, -Wt / 2 + Wm / 2 + 0.3, -0.3), [ix - 0.5, 0.12, iz - 0.3], [ix - 0.2, 0.3, iz - 0.1]], [0.08, 0.08, 0.09], 0.02);
  /* switching on in the sunlight: the inverter's status light; the Sun (behind clouds when the sky is not clear), its
     parallel rays, the panel's normal and the angle between them */
  S.step("开始发电", "最后拿掉盖布，合上逆变器的开关。阳光越接近垂直地照在板面上，发的电越多；太阳偏斜了，或者被云挡住了，表上的功率就降下来。", { at: ctr });
  S.light([ix + 0.2, 0.2, iz + 0.125], 0.016, P > 0 ? [0.3, 1, 0.45] : [1, 0.5, 0.1], 0.8);
  L3P.planet(S, sun, 0.5, "sun");
  /* clouds: puffs of overlapping balls, drifting slowly; small and white for a hazy sky, big and grey when overcast */
  if (p.sky) { const dr = Math.sin(t * 0.15) * 0.25, cpos = L3f_add(ctr, L3f_mul(sd, 3.2)), col = p.sky === 1 ? [0.95, 0.96, 0.97] : [0.7, 0.72, 0.76];
    const clouds = p.sky === 1 ? [[-0.55, 0.25, 0.75, 0.8], [0.5, -0.3, 0.55, 0.6]] : [[-0.6, 0.15, 0.6, 1.1], [0.45, -0.1, 0.75, 1], [0.05, 0.45, 0.4, 0.9]];
    for (const [cx, cy, cz, sc] of clouds) for (const [dx, dy, rr] of [[-0.42, 0, 0.24], [-0.18, 0.1, 0.32], [0.12, 0.16, 0.38], [0.42, 0.06, 0.28], [0.66, -0.02, 0.2], [0.1, -0.05, 0.3]])
      S.blob([cpos[0] + cx + (dx + dr) * sc, cpos[1] + cy + dy * sc, cpos[2] + cz], [rr * sc, rr * sc * 0.85, rr * sc], col, { rough: 1, metal: 0 }); }
  if (p.sun > 0) for (const [f, z] of [[0.25, -Wt / 4], [0.5, 0], [0.75, Wt / 4]]) { const q = at(f, z, 0.04); S.arrow(L3f_add(q, L3f_mul(sd, 3.1)), L3f_add(q, L3f_mul(sd, 0.05)), 0.012, "gold", { a: [0.85, 0.5, 0.22][p.sky] }); }
  S.arrow(ctr, L3f_add(ctr, nn), 0.016, "mint");
  if (p.sun > 0 && inc > 0.5) { const a0 = Math.atan2(nn[1], nn[0]), a1 = Math.atan2(sd[1], sd[0]), arc = []; for (let k = 0; k <= 16; k++) { const q = a0 + (a1 - a0) * k / 16; arc.push([ctr[0] + Math.cos(q) * 0.6, ctr[1] + Math.sin(q) * 0.6, 0]); } S.path(arc, 0.008, "gold", { a: 0.75 }); }
  S.label([ix, 0.56, iz + 0.2], "输出 " + num(P) + " W", "gold"); S.label(L3f_add(ctr, nn), "偏离垂直 " + inc.toFixed(0) + " 度（损失 " + ((1 - Math.max(0, Math.cos(M.rad(inc)))) * 100).toFixed(0) + "%）", "mint");
  S.label(at(0.2, Wt / 2, 0.04), "每天约发电 " + day.toFixed(1) + " 度", "ink");
  if (p.sun <= 0) S.label(L3f_add(sun, [0, 0.6, 0]), "太阳在地平线以下：没有输出", "bad"); else if (p.sky === 2) S.label(L3f_add(sun, [0, 0.7, 0]), "阴天：只剩云层散射的光", "hot"); else if (inc > 45) S.label(L3f_add(sun, [0, 0.7, 0]), "阳光斜着擦过面板", "hot");
  return { at: [-0.9 - Math.cos(sa) * 0.9, 1.3 + Math.sin(sa) * 1.2, 0.3], d: 7.8 + Math.sin(sa) * 1.0 + Math.cos(sa) * 0.6 }; } };

/* ---------------- beam bending ---------------- */
/* the side outline of the beam: top edge left to right, bottom edge back, from its centre line y(x) and thickness th */
const L3f_beamSide = (xs, yc, th) => xs.map((x, k) => [x, yc[k] + th / 2]).concat(xs.map((x, k) => [x, yc[k] - th / 2]).reverse());
LAB3D.beam = { cam: { d: 8.5, yaw: 0.42, pitch: 0.16 }, build(p, t, S, M) {
  const [E, strength] = L3f_BEAM[p.mat] || L3f_BEAM[0], r = M.beam(p.F, p.L, p.b / 1000, p.h / 1000, E), broken = r.stress > strength, soft = r.defl > p.L / 250, sf = strength / r.stress, dmm = r.defl * 1000;
  const span = 1.6 + 0.8 * Math.min(p.L, 8), half = span / 2, k = Math.min(0.003, span / (p.L * 1000)), bh = L3f_clamp(p.h * k, 0.03, 0.9), bw = L3f_clamp(p.b * k, 0.04, 1.0), Y0 = 1.3, oh = 0.22, mat = ["steel", "alu", "wood", "carbon"][p.mat] || "steel";
  const brk = broken && !S.building, sv = broken || S.building ? 0 : Math.min(0.55, span * L3f_clamp(r.defl / p.L * 6, 0.003, 0.12)), shape = x => { const a = Math.abs(x); if (a > half) return -3 * (a - half) / span; const uu = (a <= half ? half - a : 0) / span; return 3 * uu - 4 * uu ** 3; };
  const paint = [0.52, 0.6, 0.7], xc = half + oh + 0.4, yB = 0.32, Yt = Y0 + Math.max(1.5, bh + 1.1), dz = Math.max(0.3, bw / 2 + 0.1);
  S.floor(Math.max(6, span * 0.95), 0);
  /* a bending test machine: a painted bed on feet, two support anvils with rollers, two chrome columns and a top beam */
  S.step("机座", "先把试验机的机座放平，四只橡胶脚都要着地，推一推不晃。上面那块钢板是工作台，别的东西都装在它上面。");
  S.box([0, yB / 2 + 0.03, 0], [xc + 0.25, yB / 2 - 0.03, dz + 0.12], paint, { metal: 0.2, rough: 0.45, bev: 0.03 }); S.box([0, yB - 0.01, 0], [xc + 0.2, 0.012, dz + 0.06], "steel", { bev: 0.005 });
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) S.box([sx * (xc + 0.1), 0.015, sz * (dz + 0.02)], [0.09, 0.015, 0.07], "rubber", { bev: 0.01 });
  S.step("两个支座", "再在工作台上装两个支座，左右对称，顶上各横着一根钢滚棒。梁就搁在这两根滚棒上，两根滚棒之间的距离叫跨度。", { at: [-half, Y0 - 0.055, 0] });
  for (const s of [-1, 1]) { S.box([s * half, yB + 0.03, 0], [0.2, 0.03, dz], "steel", { bev: 0.008 }); S.box([s * half, (yB + 0.06 + Y0 - 0.1) / 2, 0], [0.11, (Y0 - 0.1 - yB - 0.06) / 2, dz * 0.8], paint, { metal: 0.2, rough: 0.45, bev: 0.012 });
    S.box([s * half, Y0 - 0.09, 0], [0.13, 0.025, dz * 0.85], "steel", { bev: 0.006 }); S.rod([s * half, Y0 - 0.055, -dz * 0.85], [s * half, Y0 - 0.055, dz * 0.85], 0.055, "chrome"); }
  S.step("立柱和横梁", "接着在两头竖起两根钢立柱，底下用六角螺母锁紧，再把横梁架在立柱顶上。横梁要水平，等会儿往下压梁的时候，就靠它顶住反过来的力。", { at: [0, Yt + 0.1, 0] });
  for (const s of [-1, 1]) { S.rod([s * xc, yB, 0], [s * xc, Yt, 0], 0.085, "steel", { rough: 0.3 }); S.lathe([s * xc, yB, 0], L3f_hard([[0, 0], [0.13, 0], [0.13, 0.05], [0, 0.05]]), "steel", { seg: 6 }); }
  S.box([0, Yt + 0.1, 0], [xc + 0.15, 0.13, 0.2], paint, { metal: 0.2, rough: 0.45, bev: 0.03 });
  /* the beam: bent as a beam with a load in the middle bends (the bend drawn larger so it can be seen); when it fails, wood and
     carbon snap in two, metal folds at the middle */
  S.step("试验梁", "然后把要测的梁横放在两根滚棒上，两头伸出去的长度一样，梁的正中间对准横梁的中心。");
  let midTop, botMid;
  if (!brk) { const xs = [], yc = []; for (let j = 0; j <= 28; j++) { const x = -half - oh + (span + 2 * oh) * j / 28; xs.push(x); yc.push(bh / 2 - sv * shape(x)); } S.extrude([0, Y0, 0], L3f_beamSide(xs, yc, bh), bw, mat, { bev: Math.min(0.012, bh * 0.2), ...(p.mat < 2 ? { rough: 0.45 } : {}) });
    midTop = [0, Y0 + bh - sv, 0]; botMid = [0, Y0 - sv, 0]; }
  else { const snap = p.mat >= 2, th = snap ? 0.24 : 0.13, len = half - (snap ? 0.03 : -0.01), jag = []; jag.push([-oh, 0], [len, 0]); if (snap) for (let j = 1; j < 6; j++) jag.push([len + (j % 2 ? 0.06 : 0), bh * j / 6]); jag.push([len, bh], [-oh, bh]);
    for (const s of [-1, 1]) S.extrude([s * half, Y0, 0], jag.map(q => [-s * q[0], q[1]]), bw, mat, { rz: s * th, bev: Math.min(0.01, bh * 0.2), ...(p.mat < 2 ? { rough: 0.45 } : {}) });
    midTop = [0, Y0 + bh - len * Math.sin(th), 0]; botMid = null; }
  /* the load from the top: a hydraulic cylinder, its chrome rod, a load cell and a rounded steel nose on the middle of the beam */
  S.step("液压缸和压头", "再在横梁下面装好液压缸，往下依次是测力的传感器和圆头的钢压头。把压头慢慢降下来，刚好碰到梁的正中间就停。");
  const yN = midTop[1], yC = Yt - 0.58; S.lathe([0, yC, 0], L3f_hard([[0, 0], [0.15, 0], [0.15, 0.55], [0, 0.55]]), "steel", { seg: 40 }); S.lathe([0, yC - 0.03, 0], L3f_hard([[0, 0], [0.17, 0], [0.17, 0.05], [0, 0.05]]), paint, { metal: 0.2, rough: 0.45, seg: 40 });
  S.rod([0, yN + 0.28, 0], [0, yC, 0], 0.045, "chrome"); S.lathe([0, yN + 0.16, 0], L3f_hard([[0, 0], [0.09, 0], [0.09, 0.12], [0, 0.12]]), [0.8, 0.8, 0.78], { metal: 0.6, rough: 0.3, seg: 32 }); S.rod([0, yN + 0.155, 0.09], [0.0, yN + 0.12, 0.2], 0.008, "black");
  S.box([0, yN + 0.1, 0], [0.06, 0.06, Math.max(0.1, bw / 2 + 0.04)], "steel", { bev: 0.01 }); S.rod([0, yN + 0.04, -Math.max(0.1, bw / 2 + 0.04)], [0, yN + 0.04, Math.max(0.1, bw / 2 + 0.04)], 0.04, "chrome");
  /* the dial gauge on its magnetic stand on the bed, its plunger touching the underside of the beam at the middle */
  S.step("百分表", "接着把百分表的磁力座吸在工作台上，调好横杆，让表的测头从下面顶住梁的正中间，再把表盘转到零。");
  const Rg = 0.15, Yd = 0.62, gz = 0.06, f = S.building ? 0 : Math.min(1.04, dmm / 50); S.box([0.55, yB + 0.07, -0.05], [0.1, 0.06, 0.08], "black", { bev: 0.01 }); S.rod([0.55, yB + 0.13, -0.05], [0.55, Yd, -0.05], 0.018, "chrome"); S.rod([0.55, Yd, -0.05], [0.02, Yd, -0.05], 0.014, "chrome");
  L3P.gauge(S, [0, Yd, gz + Rg * 0.2], Rg, brk ? 1.04 : f, Math.min(1, p.L * 1000 / 250 / 50)); S.rod([0, Yd + Rg * 1.08, gz], [0, Yd + Rg * 1.08 + 0.06, gz], 0.022, "chrome");
  const tipY = botMid ? botMid[1] - 0.012 : Yd + Rg * 1.08 + 0.3; S.rod([0, Yd + Rg * 1.08 + 0.06, gz], [0, tipY, gz], 0.009, "steel"); S.ball([0, tipY, gz], 0.016, "steel");
  /* loading: the force pressing down, and a straight line where the unbent beam lay */
  S.step("开始加载", "最后人站到侧面，戴上护目镜，慢慢给液压缸加压。看百分表：梁往下弯多少，指针就转多少。木头和碳纤维断的时候会崩出碎片，别把脸凑近。");
  const fz = Math.max(0.1, bw / 2 + 0.04) + 0.12; S.arrow([0.2, yN + 0.9, fz], [0.2, yN + 0.1, fz], 0.028, "hot");
  if (!brk) S.path([[-half, Y0, bw / 2 + 0.015], [half, Y0, bw / 2 + 0.015]], 0.006, "dim", { a: 0.55 });
  /* labels: the bend at the gauge, the force at the load cell, the stress on the beam, and the verdict */
  const dtxt = dmm.toFixed(r.defl < 0.01 ? 2 : 1); S.label([Rg * 0.95, Yd - Rg * 0.4, gz + Rg * 0.25], "中点下弯 " + dtxt + " mm", soft || broken ? "hot" : "gold"); S.label([-0.09, yN + 0.22, 0.05], "压力 " + num(p.F) + " N", "hot");
  S.label([-half * 0.5, Y0 + bh - (botMid ? sv * shape(-half * 0.5) : (half * 0.5) * Math.sin(p.mat >= 2 ? 0.24 : 0.13)), bw / 2], "最大应力 " + (r.stress / 1e6).toFixed(1) + " / " + (strength / 1e6).toFixed(0) + " MPa", broken ? "bad" : sf < 1.5 ? "hot" : "mint");
  if (broken) S.label([0, Yt + 0.65, 0], p.mat >= 2 ? "断了：拉应力超过了材料的强度" : "弯坏了：金属发生了永久弯曲", "bad", { free: true });
  else if (soft) S.label([0, Yt + 0.65, 0], "太软：下弯超过跨度的 1/250", "hot", { free: true }); else S.label([half * 0.6, Y0 + bh - sv * shape(half * 0.6), bw / 2], "安全系数 " + sf.toFixed(2), sf < 1.5 ? "hot" : "mint");
  return { at: [0, (Yt + 0.3) * 0.5, 0], d: 2.6 + Math.max(2 * xc + 0.5, Yt * 1.4) * 0.95 }; } };

/* ---------------- wing in a wind tunnel ---------------- */
/* a cambered wing section (NACA 2412) of chord 1, the pivot at a quarter of the chord: upper surface back to front, then lower */
const L3f_FOIL = (() => { const m = 0.02, pp = 0.4, th = 0.12, up = [], lo = [], n = 22;
  for (let k = 0; k <= n; k++) { const x = (1 - Math.cos(k / n * Math.PI)) / 2, yt = 5 * th * (0.2969 * Math.sqrt(x) - 0.126 * x - 0.3516 * x * x + 0.2843 * x ** 3 - 0.1036 * x ** 4);
    const yc = x < pp ? m / pp ** 2 * (2 * pp * x - x * x) : m / (1 - pp) ** 2 * (1 - 2 * pp + 2 * pp * x - x * x), q = Math.atan(x < pp ? 2 * m / pp ** 2 * (pp - x) : 2 * m / (1 - pp) ** 2 * (pp - x));
    up.push([x - yt * Math.sin(q) - 0.25, yc + yt * Math.cos(q)]); lo.push([x + yt * Math.sin(q) - 0.25, yc - yt * Math.cos(q)]); }
  return { up, lo, outline: up.slice().reverse().concat(lo.slice(1)) }; })();
LAB3D.lift = { cam: { d: 7.2, yaw: 0.36, pitch: 0.1 }, build(p, t, S, M) {
  const rho = 1.225 * Math.exp(-p.h / 8.5), cl = M.cl(p.aoa), L = M.lift(rho, p.v, p.S, cl), W = p.m * 1000 * 9.81, a = M.rad(p.aoa), stall = p.aoa > 15, Yc = 1.6, c = 1.5, ca = Math.cos(a), sn = Math.sin(a);
  const X0 = -2.6, X1 = 2.6, yb = 0.76, yt = 2.44, zw = 0.72, rot = q => [(q[0] * ca + q[1] * sn) * c, (-q[0] * sn + q[1] * ca) * c];
  S.floor(7.5, 0);
  /* the test section: an aluminium floor, a painted back wall (smoke shows up against it), a glass front and top,
     aluminium edges and end flanges, on two steel trestles */
  S.step("支架", "先在地上摆好两副钢支架，四条腿都要着地，前后对齐。用水平尺量一量，顶上的横梁要平。", { at: [-2.0, yb - 0.1, 0] });
  for (const x of [-2.0, 2.0]) { for (const z of [-0.6, 0.6]) S.box([x, (yb - 0.06) / 2, z], [0.05, (yb - 0.06) / 2, 0.05], "steel", { bev: 0.01 }); S.box([x, yb - 0.1, 0], [0.06, 0.04, 0.68], "steel", { bev: 0.01 }); }
  S.step("试验段", "再把风洞的试验段架到支架上：铝底板在下，深灰色的后墙立在后面，四根铝边条和两头的法兰把它框紧。后墙颜色深，等会儿白烟看得清楚。");
  S.box([0, yb - 0.03, 0], [X1, 0.03, zw + 0.03], "alu", { bev: 0.01 }); S.box([0, (yb + yt) / 2, -zw - 0.01], [X1, (yt - yb) / 2, 0.012], [0.36, 0.38, 0.42], { rough: 0.6, bev: 0.003 });
  for (const y of [yb, yt]) for (const z of [-zw, zw]) S.rod([X0, y, z], [X1, y, z], 0.028, "alu", { bev: 0.004 });
  for (const x of [X0, X1]) { for (const y of [yb - 0.02, yt + 0.02]) S.box([x, y, 0], [0.05, 0.04, zw + 0.06], "alu", { bev: 0.008 }); for (const z of [-zw - 0.02, zw + 0.02]) S.box([x, (yb + yt) / 2, z], [0.05, (yt - yb) / 2 + 0.06, 0.04], "alu", { bev: 0.008 }); }
  /* the wing section (a painted model spanning the tunnel) on a turntable in the back wall that sets the angle of attack:
     a scale of degrees on the wall, a red line on the turntable along the chord; the balance box behind the wall */
  S.step("转盘和天平", "接着在后墙上装圆形转盘，旁边刻着角度，转动它就能改变机翼的迎角。墙后面的盒子是天平，用来测机翼受到的力。");
  S.lathe([0, Yc, -zw + 0.002], L3f_hard([[0, 0], [0.5, 0], [0.5, 0.012], [0, 0.012]]), [0.55, 0.57, 0.6], { axis: [0, 0, 1], rough: 0.45, seg: 64 }); S.rod([0, Yc, -0.7], [0, Yc, -0.66], 0.03, "chrome");
  for (let d = -5; d <= 25; d += 5) { const q = Math.PI - M.rad(d), big = d % 10 === 0; S.box([Math.cos(q) * (big ? 0.6 : 0.58), Yc + Math.sin(q) * (big ? 0.6 : 0.58), -zw + 0.004], [big ? 0.07 : 0.05, d ? 0.006 : 0.009, 0.002], [0.92, 0.92, 0.9], { rz: q, bev: 0 }); }
  S.box([-ca * 0.45, Yc + sn * 0.45, -zw + 0.016], [0.08, 0.008, 0.003], [0.85, 0.12, 0.08], { rz: -a, bev: 0 }); S.box([0, Yc, -zw - 0.24], [0.34, 0.3, 0.2], [0.34, 0.36, 0.39], { rough: 0.4, bev: 0.03 });
  S.step("机翼", "然后把机翼模型从前面伸进去，固定在转盘的轴上，横跨整个试验段。机翼圆圆的前缘朝着来风，尖尖的后缘朝着风扇。");
  S.extrude([0, Yc, 0], L3f_FOIL.outline.map(q => [q[0] * c, q[1] * c]), 1.32, [0.86, 0.87, 0.88], { rz: -a, bev: 0.012, rough: 0.3 });
  /* the smoke rake upstream, just inside the front glass */
  const y0s = [-0.72, -0.46, -0.24, -0.08, 0.08, 0.24, 0.46, 0.72], xa = -2.4, xb = 2.55, speed = 0.12 + p.v / 300 * 0.55, zs = zw - 0.045;
  S.step("烟线耙", "再在机翼的上游竖一根烟线耙，上面一排小喷嘴上下排开。等会儿每个喷嘴吹出一条细细的白烟，让人看见空气是怎么流的。");
  S.rod([xa - 0.05, yb + 0.02, zs], [xa - 0.05, yt - 0.02, zs], 0.016, "steel"); for (const y0 of y0s) S.rod([xa - 0.05, Yc + y0, zs], [xa + 0.02, Yc + y0, zs], 0.008, "steel");
  S.step("玻璃窗", "接着盖上前面和顶上的玻璃，四边压紧，不能漏风。透过玻璃就能看清机翼周围的烟线。");
  S.box([0, (yb + yt) / 2, zw], [X1, (yt - yb) / 2, 0.008], "glass", { bev: 0.003 }); S.box([0, yt, 0], [X1, 0.008, zw], "glass", { bev: 0.003 });
  /* the inlet with its honeycomb screen; the fan in its round housing at the outlet, turning faster with the air speed */
  S.step("进风口", "然后在来风的一头装上进风口，里面有一层蜂窝网，把乱糟糟的风梳理成整整齐齐的直流。");
  S.box([X0 - 0.2, (yb + yt) / 2, 0], [0.2, (yt - yb) / 2 + 0.08, zw + 0.08], "alu", { bev: 0.02, op: 1 }); S.box([X0 - 0.405, (yb + yt) / 2, 0], [0.006, (yt - yb) / 2, zw], "cloth", { color: [0.62, 0.64, 0.66] });
  S.step("风扇", "再在另一头装上风扇和它的圆外壳，风扇把空气从试验段里往外抽。装好后用手拨一拨叶片，转一圈都不碰外壳。");
  S.lathe([X1 + 0.05, Yc, 0], L3f_hard([[0.95, 0], [1.02, 0], [1.02, 0.6], [0.95, 0.6]]), "alu", { axis: [1, 0, 0], seg: 56 }); L3P.prop(S, [X1 + 0.35, Yc, 0], 0.88, t * (1.5 + p.v / 25), 6, [0.78, 0.79, 0.8], [1, 0, 0]);
  S.lathe([X1 + 0.38, Yc, 0], [[0, 0], [0.2, 0.08], [0.22, 0.2], [0.22, 0.55], [0, 0.6]], [0.3, 0.32, 0.35], { axis: [1, 0, 0], rough: 0.4 }); for (let k = 0; k < 3; k++) { const q = k * 2 * Math.PI / 3 + 0.5; S.rod([X1 + 0.75, Yc + Math.sin(q) * 0.2, Math.cos(q) * 0.2], [X1 + 0.75, Yc + Math.sin(q) * 0.97, Math.cos(q) * 0.97], 0.02, "steel"); }
  /* the fan on and the smoke on: streamlines that bend over and under the wing and leave it pointing down; past the stall the
     flow leaves the upper surface and the wake churns. A puff of smoke runs along each line at the air speed */
  S.step("开风机", "最后人离开出风口，打开风机，再放烟。看烟线：机翼上面的烟线挤得更密，那里的气流更快、压力更低，机翼就被往上托。迎角太大时上面的烟会乱成一团，这叫失速。");
  const up = L3f_FOIL.up.map(rot).reverse(), lo = L3f_FOIL.lo.map(rot), surf = (pts, x) => { if (x <= pts[0][0]) return [pts[0][1], pts[0][0] - x]; const e = pts[pts.length - 1]; if (x >= e[0]) return [e[1], x - e[0]];
    for (let j = 1; j < pts.length; j++) if (x <= pts[j][0]) { const q = pts[j - 1], w = pts[j], f = (x - q[0]) / ((w[0] - q[0]) || 1); return [q[1] + (w[1] - q[1]) * f, 0]; } return [e[1], 0]; };
  const xLE = Math.min(up[0][0], lo[0][0]), xTE = Math.max(up[up.length - 1][0], lo[lo.length - 1][0]), sepX = xLE + 0.3 * c * ca, sepY = surf(up, sepX)[0];
  const line = (y0, x, j) => { const top = y0 > 0, [ys, dist] = surf(top ? up : lo, x), fall = Math.exp(-((dist / 0.45) ** 2)), w = Math.exp(-(Math.abs(y0) - 0.08) / 0.55); let y = y0 + ys * fall * w;
      y -= (stall ? 0.3 : 1) * sn * 0.55 * (1 + Math.tanh((x - xTE + 0.1) / 0.5)) / 2 * Math.exp(-Math.abs(y0) / 1.3);
      if (stall && top && x > sepX) { const g = Math.min(1, (x - sepX) / 0.7); y = Math.max(y, y0 + sepY * w * Math.exp(-(((x - sepX) / 1.8) ** 2)) * 1.05) + 0.06 * Math.sin(x * 7 - t * 9 + j) * g * Math.exp(-y0 / 0.6); }
      if (dist === 0) y = top ? Math.max(y, ys + 0.035 + 0.25 * Math.max(0, y0 - 0.08)) : Math.min(y, ys - 0.035 - 0.25 * Math.max(0, -y0 - 0.08)); return Yc + y; };
  y0s.forEach((y0, j) => { const pts = []; for (let k = 0; k <= 36; k++) { const x = xa + (xb - xa) * k / 36; pts.push([x, line(y0, x, j), zs]); } S.path(pts, 0.011, "ink", { a: 0.6 });
    const u0 = ((t * speed + j * 0.37) % 1 + 1) % 1, puff = []; for (let k = 0; k <= 4; k++) { const x = xa + (xb - xa) * Math.min(1, u0 + k * 0.018); puff.push([x, line(y0, x, j), zs]); } S.path(puff, 0.018, "ink", { a: 0.95 }); });
  if (stall) for (let k = 0; k < 3; k++) { const cx = xTE - 0.2 + k * 0.45, cy = Yc + 0.12 + 0.06 * k, rr = 0.09 + 0.03 * k, sw = []; for (let j = 0; j <= 14; j++) { const q = -t * 5 + j / 14 * 5.2; sw.push([cx + Math.cos(q) * rr, cy + Math.sin(q) * rr * 0.8, zs]); } S.path(sw, 0.008, "bad", { a: 0.7 }); }
  /* the forces, as arrows from the wing: lift up, the aircraft's weight down, to the same scale */
  const sc = 0.8 / Math.max(L, W, 1), lL = L * sc, lW = W * sc, yU = Yc + surf(up, 0)[0] + 0.03, yD = Yc + surf(lo, 0)[0] - 0.03;
  if (lL > 0.01) S.arrow([0, yU, zs], [0, yU + lL, zs], 0.03, "blue"); S.arrow([0, yD, zs], [0, yD - lW, zs], 0.03, "hot");
  S.label([0.02, yU + lL, zs], "升力 " + num(L / 1000) + " kN", "blue"); S.label([0.02, yD - lW, zs], "重力 " + num(W / 1000) + " kN", "hot"); S.label([rot([0.75, 0])[0], Yc + rot([0.75, 0])[1], 0.6], "升力系数 " + cl.toFixed(2), "ink");
  if (stall) S.label([0, yt + 0.55, 0], "失速：气流离开了机翼上表面", "bad", { free: true }); else if (p.v > 250) S.label([0, yt + 0.55, 0], "接近声速：这里的升力公式不再成立", "hot", { free: true });
  else if (L < W) S.label([0, yt + 0.55, 0], "升力不够：只有重力的 " + (L / W * 100).toFixed(0) + "%", "hot", { free: true }); else S.label([0, yt + 0.55, 0], "空气密度 " + rho.toFixed(3) + " kg/m³", "ink", { free: true });
  return { at: [0.45, 1.55, 0] }; } };

/* ---------------- satellite ---------------- */
LAB3D.satellite = { cam: { d: 10, yaw: -0.1, pitch: 0.5 }, build(p, t, S, M) {
  const r = L3f_lm(M).satellite(p.h, p.power, p.panel, p.bat, p.mass), rr = (6371 + p.h) / 6371, Rs = Math.min(1.7, 4.3 / rr), Ro = Math.max(Rs * rr, Rs * 1.35), vis = L3f_clamp(r.T / 600, 6, 30), b = t * 2 * Math.PI / vis + Math.PI * 0.75;
  /* the Sun shines from the front left along -A; the orbit is a circle through A (the middle of the Earth's shadow) and B,
     tilted so it opens towards the viewer (a geostationary orbit lies flat over the equator) */
  const sg = 0.55, A = [Math.cos(sg), 0, -Math.sin(sg)], B0 = [Math.sin(sg), 0, Math.cos(sg)], inc = r.geo ? 0 : 0.9, B = [B0[0] * Math.cos(inc), -Math.sin(inc), B0[2] * Math.cos(inc)], sunDir = L3f_mul(A, -1);
  const orb = q => L3f_add(L3f_mul(A, Ro * Math.cos(q)), L3f_mul(B, Ro * Math.sin(q))), qs = Math.PI * r.ecl;
  /* the Earth turning at its real pace against the orbit (a satellite on the geostationary orbit stays over one place), its night half */
  L3P.planet(S, [0, 0, 0], Rs, "earth", (b - Math.PI * 0.75) * r.T / 86164 + 1.2); const night = []; for (let k = 0; k <= 12; k++) { const q = k / 12 * Math.PI * 0.53; night.push([Rs * 1.012 * Math.sin(q), Rs * 1.012 * Math.cos(q)]); }
  S.lathe([0, 0, 0], night, [0.005, 0.008, 0.02], { axis: A, op: 0.62, rough: 0.95, seg: 64 });
  /* the satellite (drawn far bigger than it is, so it can be seen): a gold-foil box with a white radiator, a dish looking down,
     a thruster, and two solar wings that turn to the Sun */
  const Ps = orb(b), rh = L3f_norm(Ps), th = L3f_norm(L3f_add(L3f_mul(A, -Math.sin(b)), L3f_mul(B, Math.cos(b)))), nh = L3f_cross(th, rh), F = [th, rh, nh], e = L3f_eul(th, rh, nh), sz = L3f_clamp(0.6 * Ro + 0.3, 1.4, 2.4);
  S.step("卫星本体", "先做卫星的本体：一个方盒子，外面包着金色的隔热膜，挡住太阳的暴晒和太空的严寒。背着地球的那面白板是散热板，把里面电子设备的热散到太空里。");
  S.box(Ps, [0.085 * sz, 0.075 * sz, 0.075 * sz], "gold", { ...e, rough: 0.4, tex: 3, bev: 0.008 * sz }); S.box(L3f_at(Ps, F, [0, 0.077 * sz, 0]), [0.07 * sz, 0.004 * sz, 0.062 * sz], [0.92, 0.92, 0.9], { ...e, rough: 0.3, bev: 0.002 });
  S.step("推力器", "再在本体的一侧装上推力器。它往外喷气，反过来推着卫星走，用来调整轨道，也能让卫星转身。");
  S.cone(L3f_at(Ps, F, [-0.085 * sz, 0, 0]), L3f_at(Ps, F, [-0.115 * sz, 0, 0]), 0.022 * sz, "steel");
  S.step("天线", "接着在朝向地球的那一面装上碟形天线，中间伸出一根小杆，那是收发信号的馈源。卫星就靠它和地面站通话。");
  S.lathe(L3f_at(Ps, F, [0.02 * sz, -0.075 * sz, 0]), [[0, 0], [0.012, 0], [0.012, 0.018], [0.03, 0.021], [0.045, 0.027], [0.056, 0.035], [0.054, 0.037], [0, 0.022]], [0.93, 0.93, 0.91], { axis: L3f_mul(rh, -1), s: sz, rough: 0.35 });
  S.rod(L3f_at(Ps, F, [0.02 * sz, -0.09 * sz, 0]), L3f_at(Ps, F, [0.02 * sz, -0.125 * sz, 0]), 0.004 * sz, "steel");
  const sn = sunDir[0] * nh[0] + sunDir[1] * nh[1] + sunDir[2] * nh[2], fc = L3f_sub(sunDir, L3f_mul(nh, sn)), face = Math.hypot(...fc) > 0.05 ? L3f_norm(fc) : rh, wl = (0.12 + 0.12 * Math.sqrt(p.panel)) * sz, Z = L3f_cross(nh, face), ew = L3f_eul(nh, face, Z);
  S.step("太阳翼", "然后在两侧伸出支杆，装上两块太阳翼。发射的时候它们折叠贴在身上，进了轨道才展开，而且会一直转着对准太阳发电。", { at: L3f_at(Ps, F, [0, 0, 0.12 * sz + wl / 2]) });
  for (const s of [-1, 1]) { S.rod(L3f_at(Ps, F, [0, 0, s * 0.075 * sz]), L3f_at(Ps, F, [0, 0, s * 0.12 * sz]), 0.006 * sz, "steel"); const wc = L3f_at(Ps, F, [0, 0, s * (0.12 * sz + wl / 2)]);
    S.box(wc, [wl / 2, 0.004 * sz, 0.075 * sz], "solar", { ...ew, ts: 6.5 / sz, bev: 0.001 }); S.box(L3f_sub(wc, L3f_mul(face, 0.006 * sz)), [wl / 2 + 0.004, 0.002 * sz, 0.079 * sz], "alu", { ...ew, bev: 0.001 }); }
  /* in orbit: sunlight, the orbit (the part in the Earth's shadow drawn dim; a low orbit is drawn a little higher than it is,
     so the satellite is not hidden behind the Earth), the radiation belts when it is inside them */
  S.step("入轨运行", "最后火箭把卫星送上轨道，它绕着地球一圈一圈地飞。绿色那段在阳光里，太阳翼发电，顺便给电池充电；蓝色那段在地球的影子里，全靠电池供电。", { at: orb(Math.PI * 0.5) });
  for (const y of [-0.55, 0, 0.55]) for (const w of [-0.5, 0.5]) { const o = [B0[0] * w * Rs, y * Rs + w * 0.3, B0[2] * w * Rs]; S.arrow(L3f_add(o, L3f_mul(A, -Ro - 2.1)), L3f_add(o, L3f_mul(A, -Ro - 1.0)), 0.02, "gold", { a: 0.8 }); }
  const lit = [], dark = []; for (let k = 0; k <= 96; k++) lit.push(orb(qs + (2 * Math.PI - 2 * qs) * k / 96)); for (let k = 0; k <= 24; k++) dark.push(orb(-qs + 2 * qs * k / 24)); S.path(lit, 0.012, "mint", { a: 0.7 }); S.path(dark, 0.012, "blue", { a: 0.55 });
  if (p.h > 1000 && p.h < 20000) { S.ring([0, 0, 0], Rs * 1.6, Rs * 0.28, "violet", { axis: "y", a: 0.1, n: 72 }); S.ring([0, 0, 0], Rs * 3.9, Rs * 0.9, "violet", { axis: "y", a: 0.07, n: 96 }); }
  const tm = r.T >= 7200 ? (r.T / 3600).toFixed(2) + " 小时" : (r.T / 60).toFixed(1) + " 分钟", life = r.days < 60 ? r.days.toFixed(0) + " 天" : r.days < 36500 ? (r.days / 365).toFixed(1) + " 年" : "上百年以上";
  S.label(orb(Math.PI * 0.6), "绕一圈 " + tm + " · " + r.v.toFixed(2) + " km/s", "gold"); S.label(orb(qs * 0.55), "阴影里 " + (r.ecl * 100).toFixed(0) + "%（" + (r.ecl * r.T / 60).toFixed(0) + " 分钟）", "blue");
  S.label(L3f_at(Ps, F, [0, 0, 0.12 * sz + wl]), "平均发电 / 需要 " + r.avg.toFixed(0) + " / " + r.need.toFixed(0) + " W", r.avg < r.need ? "bad" : "mint");
  const top = [0, Math.max(Ro * Math.sin(inc), Rs) + 0.9, 0];
  if (r.avg < r.need) S.label(top, "发电不够：电池一圈比一圈亏", "bad", { free: true }); else if (r.dod > 1) S.label(top, "电池撑不过阴影里的 " + (r.ecl * r.T / 60).toFixed(0) + " 分钟", "bad", { free: true });
  else if (r.days < 30) S.label(top, "轨道太低：约 " + r.days.toFixed(0) + " 天后坠入大气层", "bad", { free: true }); else if (p.h <= 2000 && r.dod > 0.3) S.label(top, "电池每圈放掉 " + (r.dod * 100).toFixed(0) + "%：放得太深", "hot", { free: true });
  else if (p.h > 2000 && r.dod > 0.8) S.label(top, "电池每次放掉 " + (r.dod * 100).toFixed(0) + "%：几乎放空", "hot", { free: true }); else if (p.h > 1000 && p.h < 20000) S.label(top, "在范艾伦辐射带里：电路要抗辐射", "hot", { free: true });
  else if (r.geo) S.label(top, "地球同步：从地面看它停在天上不动", "mint", { free: true }); else S.label(top, "不补充燃料约能待 " + life, r.days < 365 * 5 ? "hot" : "ink", { free: true });
  return { at: [0, 0.1, 0], d: 4.2 + Ro * 2.1 }; } };

/* ---------------- quadcopter ---------------- */
LAB3D.drone = { cam: { d: 5.6, yaw: 0.62, pitch: 0.42 }, build(p, t, S, M) {
  const r = L3f_lm(M).drone(p.frame, p.S, p.mah, p.inch, p.tmax, p.payload), fly = r.twr >= 1, air = fly && !S.building, R = 0.25 + Math.min(1, p.inch / 30) * 0.7, k = R / (p.inch * 0.0254 / 2), arm = R * 1.48 + 0.12;
  const bs = 0.14 + arm * 0.13, gearH = 0.16 + arm * 0.12, y = air ? 1.25 + arm * 0.45 + 0.05 * Math.sin(t * 2) : gearH + 0.012, rm = L3f_clamp(0.045 + 0.035 * Math.sqrt(p.tmax / 1000), 0.05, 0.17) * (0.7 + 0.3 * arm), hm = rm * 0.95;
  S.floor(Math.max(4, arm * 3.4), 0);
  /* the four arms' places: the front pair (+x) red so the pilot can tell front from back; the propellers turn in pairs the opposite way */
  const spin = fly ? 10 : 13, arms = [0, 1, 2, 3].map(j => { const q = Math.PI / 4 + j * Math.PI / 2, dir = j % 2 ? 1 : -1;
    return { q, mx: Math.cos(q) * arm, mz: Math.sin(q) * arm, ang: S.building ? 0 : dir * t * spin, armCol: j === 0 || j === 3 ? [0.78, 0.14, 0.11] : [0.9, 0.9, 0.88] }; }), py = y + 0.034 + hm * 1.12;
  /* the frame: the lower circuit-board centre plate with red aluminium standoffs and four moulded arms with their motor pads */
  S.step("机架", "先装机架：下层板在正中，四根机臂向四个角伸出去，红色的两根朝前，好让人分清机头机尾。板上立好四根红色的铝柱，所有螺丝都拧紧。");
  S.box([0, y, 0], [bs, 0.01, bs * 0.72], "pcb", { bev: 0.004 });
  for (const [sx, sz] of [[1, 1], [1, -1], [-1, 1], [-1, -1]]) S.rod([sx * bs * 0.75, y + 0.01, sz * bs * 0.5], [sx * bs * 0.75, y + 0.077, sz * bs * 0.5], 0.011, [0.75, 0.2, 0.15], { metal: 1, rough: 0.3 });
  for (const { q, mx, mz, armCol } of arms) { S.box([Math.cos(q) * arm / 2, y + 0.024, Math.sin(q) * arm / 2], [arm / 2, 0.02, 0.035 + arm * 0.014], armCol, { ry: -q, rough: 0.4, bev: 0.01 });
    S.rod([mx, y + 0.01, mz], [mx, y + 0.044, mz], rm * 1.2, armCol, { rough: 0.4, bev: 0.008 }); }
  /* two landing skids */
  S.step("起落架", "再在机架下面装上两条起落架。起飞和降落时靠它撑住整架飞机，也护着下面的相机不碰地。");
  for (const s of [-1, 1]) { const zz = s * bs * 0.62; for (const sx of [-1, 1]) S.rod([sx * bs * 0.45, y - 0.005, zz * 0.7], [sx * bs * 0.55, y - gearH + 0.01, zz], 0.01, [0.86, 0.86, 0.84], { rough: 0.4 }); S.rod([-bs * 0.85, y - gearH + 0.01, zz], [bs * 0.85, y - gearH + 0.01, zz], 0.012, [0.86, 0.86, 0.84], { rough: 0.4 }); }
  /* four motors: copper stator, aluminium bell, a mark on the bell that turns with it */
  const m0 = arms[0];
  S.step("电机", "接着把四个无刷电机用螺丝固定在机臂末端。相邻的两个电机转向相反，斜对角的转向相同，这样机身才不会跟着打转。", { at: [m0.mx, y + 0.034 + hm * 0.6, m0.mz] });
  for (const { mx, mz, ang } of arms) { S.lathe([mx, y + 0.034, mz], L3f_hard([[0, 0], [rm * 0.86, 0], [rm * 0.86, hm * 0.32], [0, hm * 0.32]]), "copper", { seg: 32 });
    S.lathe([mx, y + 0.034 + hm * 0.25, mz], L3f_hard([[rm * 0.96, 0], [rm, 0.006], [rm, hm * 0.62], [rm * 0.9, hm * 0.72], [rm * 0.32, hm * 0.74], [rm * 0.3, hm * 0.82], [0, hm * 0.82]]), "alu", { seg: 36 });
    S.lathe([mx, y + 0.034 + hm * 0.25 + hm * 0.45, mz], L3f_hard([[rm * 0.99, 0], [rm * 1.005, 0], [rm * 1.005, hm * 0.14], [rm * 0.99, hm * 0.14]]), [0.7, 0.16, 0.12], { metal: 1, rough: 0.3, seg: 36 });
    S.box([mx + Math.cos(ang) * rm * 0.6, y + 0.034 + hm * 1.08, mz + Math.sin(ang) * rm * 0.6], [rm * 0.18, 0.004, rm * 0.06], "black", { ry: -ang, bev: 0 }); }
  /* the flight controller between the plates */
  S.step("飞控", "然后把飞控装在两层板中间，板上的箭头朝向机头。飞控是无人机的大脑，靠里面的陀螺仪保持平衡，再通过电调分别控制四个电机的转速。");
  S.box([0, y + 0.035, 0], [bs * 0.4, 0.006, bs * 0.4], "pcb", { bev: 0.002 }); S.box([0, y + 0.05, 0], [bs * 0.18, 0.008, bs * 0.18], "black", { bev: 0.002 });
  /* the upper plate, and a GPS on its mast at the back */
  S.step("上板和 GPS", "再盖上上层板，拧在四根铝柱上，然后在机尾竖起 GPS 天线杆。GPS 告诉飞控飞机在哪儿，杆子竖高一点，离电线远一点，免得受干扰。");
  S.box([0, y + 0.085, 0], [bs * 0.9, 0.008, bs * 0.62], "pcb", { bev: 0.004 });
  S.rod([-bs * 0.75, y + 0.09, 0], [-bs * 0.75, y + 0.26, 0], 0.008, "carbon"); S.lathe([-bs * 0.75, y + 0.26, 0], [[0, 0], [0.055, 0], [0.058, 0.012], [0.045, 0.025], [0, 0.03]], [0.9, 0.9, 0.88], { rough: 0.35 });
  /* a camera on a gimbal at the front */
  S.step("云台相机", "接着在机头下面装上云台和相机，镜头朝前。云台会自动抵消机身的晃动，拍出来的画面才稳。");
  S.box([bs * 0.8, y - 0.04, 0], [0.02, 0.035, 0.05], "black", { bev: 0.006 }); S.box([bs * 0.85, y - 0.1, 0], [0.045, 0.04, 0.05], [0.18, 0.18, 0.2], { rough: 0.35, bev: 0.012 });
  S.lathe([bs * 0.85 + 0.045, y - 0.1, 0], [[0.03, 0], [0.032, 0.01], [0.03, 0.025], [0.022, 0.028], [0, 0.026]], "glass", { axis: [1, 0, 0], op: 0.5 }); S.lathe([bs * 0.85 + 0.044, y - 0.1, 0], L3f_hard([[0, 0], [0.026, 0], [0.026, 0.004], [0, 0.004]]), "black", { axis: [1, 0, 0] });
  /* the battery strapped on top: as big as a pack of that many watt-hours really is, with its lead and plug */
  S.step("电池", "然后把电池放在上层板正中，用两条绑带勒紧，前后推一推不能滑，重心要落在机身中间。电池的插头先不要插上。");
  const vb = r.mBat / 2.2, hc = Math.cbrt(vb / 4.2), bl = L3f_clamp(3 * hc / 100 * k, 0.12, bs * 2.6), bw = L3f_clamp(1.4 * hc / 100 * k, 0.07, bs * 1.3), bh = L3f_clamp(hc / 100 * k, 0.045, 0.5), by = y + 0.093 + bh / 2;
  S.box([0, by, 0], [bl / 2, bh / 2, bw / 2], [0.17, 0.38, 0.66], { rough: 0.35, bev: Math.min(0.02, bh * 0.2) }); S.box([0, by, bw / 2 + 0.001], [bl * 0.3, bh * 0.3, 0.002], [0.92, 0.92, 0.9], { rough: 0.5, bev: 0 });
  for (const s of [-1, 1]) S.box([s * bl * 0.25, by, 0], [0.018, bh / 2 + 0.006, bw / 2 + 0.006], [0.08, 0.08, 0.09], { rough: 0.8, bev: 0.004 });
  L3P.wire(S, [[-bl / 2, by - bh * 0.2, 0.02], [-bl / 2 - 0.06, by - bh * 0.3, 0.03], [-bl / 2 - 0.05, y + 0.12, 0.08]], [0.75, 0.1, 0.08], 0.008); S.box([-bl / 2 - 0.05, y + 0.11, 0.1], [0.022, 0.012, 0.016], [0.92, 0.75, 0.12], { rough: 0.4, bev: 0.003 });
  /* the propellers */
  S.step("螺旋桨", "最后装螺旋桨。装桨之前一定确认电池没插上，免得电机突然转起来伤手。正桨和反桨要按电机的转向装，装反了一起飞就翻，最后拧紧桨帽。", { at: [m0.mx, py, m0.mz] });
  for (const { mx, mz, ang } of arms) L3P.prop(S, [mx, py, mz], R, ang, 2, [0.8, 0.81, 0.83]);
  /* taking off: the controller's light, the blur of the blades and the air pushed down */
  S.step("起飞", "要带货就先把货挂在机腹下面。然后插上电池，人退到几米外，解锁后慢慢推油门。四个桨把空气往下推，推力大过重量，飞机就离地升起来了。");
  S.light([bs * 0.3, y + 0.045, bs * 0.3], 0.008, fly ? [0.3, 1, 0.45] : [1, 0.2, 0.1], 0.8);
  for (const { mx, mz } of arms) { if (air) S.rod([mx, py - 0.002, mz], [mx, py + 0.002, mz], R, [0.62, 0.63, 0.65], { op: 0.03, rough: 1, bev: 0 });
    if (air) S.arrow([mx, y - 0.06, mz], [mx, y - 0.42 - 0.2 * r.throttle, mz], 0.012, "glass", { a: 0.35 }); }
  /* the payload: a parcel on a cord under the drone (on the ground beside it when it cannot take off) */
  let pc = null; if (p.payload > 0) { const sb = L3f_clamp(Math.cbrt(p.payload / 0.25) / 100 * k, 0.08, 0.85);
    if (air) { const top = y - gearH - 0.2; pc = [0, top - sb / 2, 0]; S.path([[0, y - 0.01, 0], [0, top, 0]], 0.005, [0.1, 0.1, 0.1], { ov: false }); } else { pc = [-(arm * 0.75 + sb / 2), sb / 2, -arm * 0.6]; S.path([[0, y - 0.01, 0], [-arm * 0.3, 0.012, -arm * 0.3], [pc[0], 0.012, pc[2]], [pc[0], sb, pc[2]]], 0.005, [0.1, 0.1, 0.1], { ov: false }); }
    S.box(pc, [sb / 2, sb / 2 * 0.8, sb / 2 * 0.9], [0.66, 0.5, 0.33], { rough: 0.9, bev: sb * 0.03 }); S.box(L3f_add(pc, [0, sb * 0.4, 0]), [0.03 + sb * 0.08, 0.002, sb / 2 * 0.9 + 0.002], [0.78, 0.66, 0.45], { rough: 0.3, bev: 0 }); }
  S.label([Math.cos(Math.PI * 1.75) * arm, y + 0.034 + hm * 1.1, Math.sin(Math.PI * 1.75) * arm], "推重比 " + r.twr.toFixed(2), fly ? (r.twr < 1.5 ? "hot" : "gold") : "bad"); S.label([-bs * 0.9, y - gearH + 0.01, bs * 0.62], "起飞重量 " + r.m.toFixed(0) + " g（电池 " + r.mBat.toFixed(0) + " g）", "ink");
  if (fly) S.label([bl / 2, by + bh * 0.3, bw / 2], "悬停 " + r.minutes.toFixed(1) + " 分钟", r.minutes < 10 ? "hot" : "mint");
  const head = [0, y + 0.95 + arm * 0.3, 0];
  if (!fly) S.label(head, "飞不起来：推力 " + 4 * p.tmax + " g，小于重量 " + r.m.toFixed(0) + " g", "bad", { free: true }); else if (r.twr < 1.5) S.label(head, "推重比太低：余量不够对付阵风", "hot", { free: true });
  else if (r.cRate > 35) S.label(head, "全油门放电 " + r.cRate.toFixed(0) + " C：电池吃不消", "hot", { free: true }); else if (r.disk > 300) S.label(head, "桨太小：悬停功率高达 " + r.hoverW.toFixed(0) + " W", "hot", { free: true });
  else if (r.minutes < 10) S.label(head, "只能悬停 " + r.minutes.toFixed(0) + " 分钟", "hot", { free: true }); else if (r.mBat / r.m > 0.55) S.label(head, "电池占了重量的 " + (r.mBat / r.m * 100).toFixed(0) + "%：再加反而更短", "hot", { free: true });
  else if (pc) S.label(pc, "挂载 " + p.payload + " g", "ink"); else S.label([-arm * 0.71, y + 0.1, arm * 0.71], "悬停功率 " + r.hoverW.toFixed(0) + " W", "ink");
  return { at: pc && !air ? [pc[0] * 0.45, 0.3, pc[2] * 0.45] : [0, air ? y - 0.12 - (pc ? 0.3 : 0) : 0.3, 0], d: 1.3 + arm * 2.7 + (pc ? 0.8 : 0) }; } };
