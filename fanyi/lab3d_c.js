/* Virtual lab in three dimensions, part c: machine learning, control and vehicles, the body, biology, money and the two
   sandboxes, each built from real things you could put on a lab bench or a desk. Gradient descent is a chrome ball in a
   groove carved along an oak block; a neuron is push pins on a cork board with a glass sheet standing where it splits
   them; next-word chances are graduated cylinders of coloured liquid, with poker chips for the drawn words; PID is a
   small robot cart on rails with its response on a monitor; the electric car drives up a road model next to a power
   dial; the battery pack is real cells with nickel strips, a BMS board and a fan motor; the elbow is an anatomical arm
   holding a dumbbell, with an exoskeleton when it helps; the heart beats on its stand next to an ECG monitor; a drug is
   capsules dropping into a beaker next to its level trace; the fish live in an aquarium; compound interest is stacks of
   coins; the sandboxes are glossy balls in a glass box and marbles rolling round a chrome ball in a stretched-sheet gravity well. Paths, forces and readings are
   thin marks over the scene, like notes in AR. Same LABMATH formulas as the flat drawings in lab_3.js / lab_4.js; the
   models only read the experiment's values. Loaded after lab3d.js (LAB3D, L3fmt); the parts (L3P) are used only while
   a scene is being built. */

const L3c_cl = (x, a, b) => Math.max(a, Math.min(b, x));
const L3c_mix = (a, b, k) => [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, a[2] + (b[2] - a[2]) * k];
const L3c_wan = v => v >= 1e8 ? L3fmt(v / 1e8) + " 亿元" : L3fmt(v / 10000) + " 万元";

/* ---- parts this file needs that the shared library does not have ---- */

/* a lab monitor on a stand: a thin grey aluminium frame, a dark lit screen (a faint grid on it when o.grid = [across,
   up]), a neck and a foot on the bench. Centre c, picture w × h, facing the viewer (+z). Returns where a point of the
   picture (u across, v up, both 0…1) is, just in front of the glass, so traces can be drawn on it as light */
const L3c_monitor = (S, c, w, h, o = {}) => { const fr = Math.min(0.08, h * 0.035), dz = 0.07, grey = [0.5, 0.51, 0.53], al = { metal: 1, rough: 0.34 };
  S.box([c[0], c[1], c[2] - dz / 2], [w / 2 + fr, h / 2 + fr, dz / 2], grey, { ...al, bev: fr * 0.45 });
  S.box([c[0], c[1], c[2] + 0.001], [w / 2, h / 2, 0.002], o.bg || [0.06, 0.08, 0.1], { rough: 0.05, bev: 0, e: 0.8 });
  S.box([c[0], c[1] - h * 0.05, c[2] - dz - 0.05], [w * 0.24, h * 0.3, 0.05], grey, al);
  if (o.stand !== false) { const nz = c[2] - dz - 0.13, fy = o.floor || 0; S.box([c[0], (fy + c[1]) / 2, nz], [Math.min(0.2, w * 0.05), (c[1] - fy) / 2, 0.03], grey, al);
    S.box([c[0], fy + 0.02, nz + 0.1], [Math.min(0.75, w * 0.17), 0.02, 0.34], grey, { ...al, bev: 0.015 }); }
  const P = (u, v, lift = 0.01) => [c[0] + (u - 0.5) * w, c[1] + (v - 0.5) * h, c[2] + 0.004 + lift];
  if (o.grid) { const g = [], [nx, ny] = o.grid; for (let i = 0; i <= nx; i++) g.push(P(i / nx, 0, 0.002), P(i / nx, 1, 0.002)); for (let j = 0; j <= ny; j++) g.push(P(0, j / ny, 0.002), P(1, j / ny, 0.002)); S.lines(g, [0.22, 0.36, 0.34], { a: 0.45 }); }
  return P; };

/* the scene builder seen through a tilt about the z axis by th round the point O: parts built with it (a car, a road)
   come out tilted, as on a slope. Good for parts that are turned only about z, or along an axis */
const L3c_tilt = (S, O, th) => { const c = Math.cos(th), s = Math.sin(th), P = q => [O[0] + q[0] * c - q[1] * s, O[1] + q[0] * s + q[1] * c, O[2] + q[2]], V = q => [q[0] * c - q[1] * s, q[0] * s + q[1] * c, q[2]];
  const T = (o = {}) => o.axis ? { ...o, axis: V(o.axis) } : { ...o, rz: (o.rz || 0) + th };
  return { ...S, at: P, ball: (p, r, col, o) => S.ball(P(p), r, col, o), blob: (p, rs, col, o) => S.blob(P(p), rs, col, T(o)), rod: (a, b, r, col, o) => S.rod(P(a), P(b), r, col, o),
    cyl: (a, b, r, col, o) => S.rod(P(a), P(b), r, col, o), cone: (a, b, r, col, o) => S.cone(P(a), P(b), r, col, o), box: (p, h, col, o) => S.box(P(p), h, col, T(o)),
    lathe: (p, prof, col, o = {}) => S.lathe(P(p), prof, col, { ...o, axis: V(o.axis || [0, 1, 0]) }), extrude: (p, sh, d, col, o) => S.extrude(P(p), sh, d, col, T(o)),
    path: (pts, r, col, o) => S.path(pts.map(P), r, col, o), tube: (pts, r, col, o) => S.tube(pts.map(P), r, col, o), arrow: (a, b, r, col, o) => S.arrow(P(a), P(b), r, col, o),
    light: (p, r, col, k) => S.light(P(p), r, col, k), label: (p, tx, col, o) => S.label(P(p), tx, col, o) }; };

/* a point a fraction f of the way along a broken line */
const L3c_along = (pts, f) => { const L = []; let tot = 0; for (let k = 1; k < pts.length; k++) { const d = Math.hypot(pts[k][0] - pts[k - 1][0], pts[k][1] - pts[k - 1][1], pts[k][2] - pts[k - 1][2]); L.push(d); tot += d; }
  let s = L3c_cl(f, 0, 1) * tot; for (let k = 1; k < pts.length; k++) { if (s <= L[k - 1] || k === pts.length - 1) { const u = L[k - 1] > 0 ? Math.min(1, s / L[k - 1]) : 0, a = pts[k - 1], b = pts[k]; return [a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, a[2] + (b[2] - a[2]) * u]; } s -= L[k - 1]; } return pts[0]; };

/* a band (a strap, a printed label round a bottle) of radius R and width wd round the axis through p */
const L3c_band = (S, p, axis, R, wd, c, o = {}) => S.lathe(p, [[R - 0.012, 0], [R, 0.004], [R, wd - 0.004], [R - 0.012, wd]], c, { ...o, axis });

/* a two-tone capsule (a pill) centred on c, lying along the angle `ang` in the x-y plane, about 0.3·s long */
const L3c_capsule = (S, c, ang, s = 1, cols = [[0.78, 0.12, 0.1], [0.95, 0.94, 0.9]]) => { const d = [Math.cos(ang) * 0.15 * s, Math.sin(ang) * 0.15 * s, 0], r = 0.065 * s;
  S.rod([c[0] - d[0], c[1] - d[1], c[2]], [c[0] + d[0] * 0.08, c[1] + d[1] * 0.08, c[2]], r, cols[0], { bev: r * 0.95, rough: 0.2 }); S.rod([c[0] - d[0] * 0.08, c[1] - d[1] * 0.08, c[2]], [c[0] + d[0], c[1] + d[1], c[2]], r * 0.97, cols[1], { bev: r * 0.95, rough: 0.2 }); };

/* coins in ready rolls of up to ten, so a tall stack is a few parts and not a hundred: a roll of n unit coins (radius 1,
   thickness 0.14) with the little groove between each coin; scaled to radius r where it is placed */
const L3c_roll = n => { const t = 0.14, pr = [[0, 0], [0.965, 0]]; for (let k = 0; k < n; k++) { const y = k * t; pr.push([1, y + t * 0.16], [1, y + t * 0.84], [0.965, y + t]); } pr.push([0.86, n * t], [0.84, n * t - t * 0.1], [0, n * t - t * 0.1]); return pr; };
/* a hand-made stack of n coins standing on p: radius r, metal mat; returns the top of it */
const L3c_stack = (S, p, r, n, mat) => { let y = p[1], k = 0; n = Math.max(0, Math.round(n)); while (n > 0) { const m = Math.min(10, n), j = Math.sin((p[0] * 7.1 + k * 3.7) * 12.9898) * 43758.5453 % 1;
    S.lathe([p[0] + j * r * 0.05, y, p[2] + ((j * 7.3) % 1) * r * 0.05], L3c_roll(m), mat, { s: r, seg: 40 }); y += m * 0.14 * r; n -= m; k++; } return [p[0], y, p[2]]; };

/* a small robot cart on two rails (rail tops at height yr, the rails at z = ±0.45·s): an aluminium chassis on four rubber
   wheels turned by `spin`, yellow gear motors, two cells in a holder, a control board with a chip and a status LED of
   colour `led`, and an ultrasonic distance sensor at the front; x is where its middle is, s its size; returns its top */
const L3c_cart = (S, x, spin, led, s = 1, yr = 0.135) => { const Q = (dx, dy, dz) => [x + dx * s, yr + dy * s, dz * s], R = 0.17, g = 0.45, y = R, yc = y + 0.045, bt = yc + 0.15;
  for (const dx of [-0.36, 0.36]) { for (const z of [-g, g]) L3P.wheel(S, Q(dx, y, z), R * s, 0.08 * s, spin, "z"); S.rod(Q(dx, y, -g + 0.05), Q(dx, y, g - 0.05), 0.018 * s, "steel"); }
  for (const z of [-1, 1]) { S.box(Q(-0.36, y + 0.01, z * 0.27), [0.12 * s, 0.06 * s, 0.055 * s], [0.95, 0.74, 0.14], { rough: 0.4 }); S.rod(Q(-0.2, y + 0.01, z * 0.27), Q(-0.04, y + 0.01, z * 0.27), 0.045 * s, "steel"); }
  S.box(Q(0, y + 0.02, 0), [0.54 * s, 0.022 * s, 0.34 * s], "alu", { bev: 0.01 * s });
  S.box(Q(-0.2, yc + 0.03, 0), [0.24 * s, 0.03 * s, 0.17 * s], [0.22, 0.22, 0.24], { rough: 0.5 }); for (const z of [-0.075, 0.075]) L3P.cell(S, Q(-0.42, yc + 0.11, z), 0.44 * s, 0.068 * s, [0.15, 0.4, 0.62], [1, 0, 0]);
  for (const [dx, dz] of [[0.08, -0.22], [0.08, 0.22], [0.46, -0.22], [0.46, 0.22]]) S.rod(Q(dx, yc, dz), Q(dx, bt - 0.02, dz), 0.016 * s, "brass", { bev: 0 });
  L3P.board(S, Q(0.27, bt, 0), 0.46 * s, 0.54 * s, [[[-0.18 * s, -0.15 * s], [0.05 * s, -0.15 * s], [0.05 * s, 0.1 * s]], [[0.15 * s, 0.18 * s], [0.15 * s, -0.05 * s]]]); L3P.chip(S, Q(0.25, bt, 0.02), 0.2 * s, 0.17 * s, 8);
  L3P.led(S, Q(0.43, bt, -0.17), led, 1, 0.28 * s);
  S.box(Q(0.57, yc + 0.11, 0), [0.012 * s, 0.08 * s, 0.2 * s], [0.12, 0.3, 0.62], { rough: 0.35, bev: 0.004 }); for (const z of [-0.1, 0.1]) { S.rod(Q(0.58, yc + 0.11, z), Q(0.66, yc + 0.11, z), 0.058 * s, "alu"); S.rod(Q(0.66, yc + 0.11, z), Q(0.663, yc + 0.11, z), 0.045 * s, [0.15, 0.15, 0.16], { bev: 0 }); }
  return Q(0, bt + 0.12, 0); };

/* a prismatic LFP cell: a blue wrapped can, a grey top cover and two terminals (+ ringed red, − black); foot centre p,
   half sizes hx (the thin side, along x) and hz, height h; flip swaps the ends */
const L3c_prism = (S, p, hx, hz, h, flip) => { S.box([p[0], p[1] + h / 2, p[2]], [hx, h / 2, hz], [0.2, 0.42, 0.72], { rough: 0.35, bev: 0.02 });
  S.box([p[0], p[1] + h + 0.008, p[2]], [hx * 0.96, 0.01, hz * 0.97], [0.72, 0.73, 0.75], { rough: 0.5, bev: 0.006 });
  for (const s of [-1, 1]) { const q = [p[0], p[1] + h + 0.018, p[2] + s * hz * 0.6]; S.rod(q, [q[0], q[1] + 0.08, q[2]], hx * 0.36, "alu", { bev: 0.008 }); S.rod(q, [q[0], q[1] + 0.012, q[2]], hx * 0.5, (s > 0) !== !!flip ? [0.75, 0.1, 0.08] : [0.1, 0.1, 0.11], { bev: 0.003 }); } };

/* ---- the models ---- */

/* gradient descent: the loss curve carved as a groove along the top of an oak block. A chrome ball hops from step to
   step down it; the steps are a thin line over the groove; a blue-headed pin marks where it starts, a green one where it
   stops; when the steps are too big the ball flies off the end and lands on the bench */
LAB3D.gd = { cam: { d: 10.8, yaw: 0.3, pitch: 0.3 }, build(p, t, S, M) {
  const r = M.gd(p.x0, p.lr, p.n), xs = r.xs, F = x => Math.min(3.4, M.gdF(x)), sx = 2, Y = y => 0.34 + (y + 0.6) * 0.8, gw = 0.15, br = 0.2, up = Math.sqrt(br * br - gw * gw);
  /* the block: two walls with the curve along their top, and between them the groove, cut a little deeper */
  const edge = dy => { const o = [[-2 * sx, 0.12]]; for (let k = 0; k <= 64; k++) { const x = -2 + 4 * k / 64; o.push([x * sx, Y(F(x)) - dy]); } o.push([2 * sx, 0.12]); return o; };
  S.floor(7, 0);
  S.step("底板", "先把深色木底板平放在桌子中间，它是整个模型的地基，四个角都要贴平桌面，不翘不晃。");
  S.box([0, 0.06, 0], [4.3, 0.06, 1.0], "darkwood", { bev: 0.03 });
  S.step("刻槽木块", "再把刻好曲线的橡木块放在底板正中。木块上沿越低，表示误差越小；中间那道槽是钢球走的路，有两个谷，左边那个更深。");
  const top = edge(0); for (const z of [-0.43, 0.43]) S.extrude([0, 0, z], top, 0.56, "wood", { bev: 0.035 }); S.extrude([0, 0, 0], edge(0.07), 0.32, "wood", { bev: 0.01 });
  /* where the ball's centre is when it rests in the groove at x: lifted off the curve along its normal */
  const on = (x, lift = up) => { const m = M.gdF(x) > 3.4 ? 0 : 0.4 * M.gdDf(x), n = Math.hypot(m, 1); return [x * sx - m / n * lift, Y(F(x)) + lift / n, 0]; };
  /* map pins pushed into the wall's top: start and end */
  const pin = (x, col) => { const b = [x * sx, Y(F(x)), 0.5], h = [b[0], b[1] + 0.24, b[2]]; S.rod(b, h, 0.013, "steel", { bev: 0 }); S.ball(h, 0.075, col, { rough: 0.2 }); return h; };
  S.step("起点图钉", "接着在出发的位置按下一枚蓝色图钉，标出起点。起点不一样，最后可能落进不一样的谷底。");
  const h0 = pin(p.x0, [0.16, 0.36, 0.82]);
  /* the ball walks through the steps, about five seconds for the whole walk, then waits */
  const rate = Math.max(2.5, xs.length / 5), per = xs.length + Math.ceil(rate * 1.5), u = t * rate, k = Math.floor(u) % per, i = Math.min(k, xs.length - 1), j = Math.min(i + 1, xs.length - 1), fr = k < xs.length - 1 ? u % 1 : 0, xa = xs[i], xb = xs[j];
  let ball, arc = null;
  if (Math.abs(xa) > 2 || Math.abs(xb) > 2) { const sg = xs.find(x => !(Math.abs(x) <= 2)) > 0 ? 1 : -1, end = [sg * 3.9, br, 1.45]; let last = p.x0; for (let q = 0; q <= i; q++) if (Math.abs(xs[q]) <= 2) last = xs[q];
    const a = on(last); arc = []; for (let q = 0; q <= 18; q++) { const f = q / 18; arc.push([a[0] + (end[0] - a[0]) * f, a[1] + (end[1] - a[1]) * f + 1.6 * Math.sin(Math.PI * f) * (1 - f * 0.4), a[2] + (end[2] - a[2]) * f]); }
    ball = end; }
  else { const x = xa + (xb - xa) * fr, q = on(x); q[1] += 0.5 * Math.sin(Math.PI * fr) * Math.min(1, Math.abs(xb - xa) * 2); ball = q; }
  S.step("钢球", "然后把钢球轻轻放进蓝色图钉旁边的槽里，先用手指按住，别让它自己滚走。");
  /* while it is being put together the ball rests in the groove at the start, even when its first step flies off */
  S.ball(S.building ? on(p.x0) : ball, br, "chrome");
  S.step("开始下降", "最后松手，开始下降：钢球每次看脚下哪边低，就朝那边跳一步，坡越陡跳得越远。橙线是走过的路，停下的地方插绿色图钉；步子太大，钢球会飞出木块。");
  if (arc) S.path(arc, 0.016, "bad", { a: 0.8 });
  /* the steps: one line per run that stays on the block, a small bead at each step */
  let run = []; const flush = () => { if (run.length >= 2) S.path(run, 0.016, "hot", { a: 0.9 }); run = []; };
  xs.forEach(x => { if (Math.abs(x) > 2) flush(); else run.push(on(x)); }); flush();
  const stride = Math.max(1, Math.ceil(xs.length / 60)); xs.forEach((x, i) => { if (i % stride === 0 && i && Math.abs(x) <= 2) S.ball(on(x), 0.04, "hot", { ov: true }); });
  const xf = xs[xs.length - 1], endOk = !r.diverged && Math.abs(xf) <= 2, h1 = endOk ? pin(xf, [0.2, 0.62, 0.32]) : null;
  S.label(h0, "起点", "blue");
  const slope = endOk ? M.gdDf(xf) : NaN, moved = xs.length > 1 ? Math.abs(xf - xs[xs.length - 2]) : 1;
  if (h1) S.label(h1, "终点 " + L3fmt(xf, 3), "mint");
  const st = r.diverged ? ["飞出去了", "bad"] : moved > 0.01 && Math.abs(slope) > 0.05 ? (Math.abs(slope) > 0.5 && p.lr < 0.02 ? ["还没走到底", "gold"] : ["来回震荡", "gold"]) : xf > 0 ? ["停在较浅的谷", "gold"] : ["最深的谷底", "mint"];
  S.label([0, 4.25, 0], st[0], st[1], { free: true }); return { at: [0, 1.5, 0] }; } };

/* one neuron: the points are push pins (orange and blue) on a cork board in an oak frame; under them a printed sheet
   shows what the neuron answers everywhere (orange, blue, pale where it is unsure); a glass sheet stands on its 0.5
   line, the line it has learned; a red ring marks a pin it gets wrong */
LAB3D.neuron = { cam: { d: 10, yaw: 0.45, pitch: 0.62 }, build(p, t, S, M) {
  const pts = Array.isArray(p.pts) ? p.pts : [], w = Array.isArray(p.w) && p.w.length === 3 ? p.w : [0.3, 1, 0.2], fin = w.every(Number.isFinite), k = 0.6, top = 0.125;
  const sig = (x, y) => { const v = 1 / (1 + Math.exp(-(w[0] * x + w[1] * y + w[2]))); return Number.isFinite(v) ? v : 0.5; }, W = (x, y, h) => [x * k, h, -y * k];
  const OR = [0.92, 0.44, 0.12], BL = [0.16, 0.38, 0.84], paper = pr => pr < 0.5 ? L3c_mix([0.97, 0.62, 0.36], [0.93, 0.92, 0.88], pr * 2) : L3c_mix([0.93, 0.92, 0.88], [0.48, 0.64, 0.93], pr * 2 - 1);
  S.floor(6.5, 0);
  S.step("软木板", "先把带橡木框的软木板平放在桌上。板面就像一张坐标纸，每个位置代表神经元收到的一组输入。");
  S.box([0, 0.055, 0], [3.3, 0.055, 3.3], [0.7, 0.53, 0.36], { rough: 0.95, tex: 3, bev: 0.01 });
  for (const s of [-1, 1]) { S.box([0, 0.075, s * 3.42], [3.56, 0.075, 0.14], "wood", { bev: 0.03 }); S.box([s * 3.42, 0.075, 0], [0.14, 0.075, 3.28], "wood", { bev: 0.03 }); }
  S.step("答案纸", "再把印好的答案纸铺平在软木板上：发橙的地方，神经元认为是橙类；发蓝的地方，它认为是蓝类；发白的地方，它拿不准。");
  S.surface(-3, 3, -3, 3, 30, 30, (X, Z) => [top, paper(fin ? sig(X / k, -Z / k) : 0.5)], { rough: 0.9 });
  const g = []; for (let q = -5; q <= 5; q++) { g.push(W(q, -5, top + 0.003), W(q, 5, top + 0.003), W(-5, q, top + 0.003), W(5, q, top + 0.003)); } S.lines(g, [0.32, 0.3, 0.28], { a: 0.4 });
  /* the pins: a coloured head on a short steel needle; a red ring round the ones on the wrong side */
  S.step("图钉（数据）", "接着按坐标把图钉一个个按进板里：橙色图钉是一类，蓝色图钉是另一类，这些就是给神经元学习的例子。");
  let good = 0, ring = 0, drawn = 0; const tall = pts.length <= 80, wrong = [];
  for (const q of pts) { const [x, y, cl] = q; if (![x, y].every(Number.isFinite)) continue; const okk = (sig(x, y) >= 0.5) === (cl === 1); if (okk) good++; if (drawn++ >= 150) continue;
    const b = W(x, y, top), hd = [b[0], top + (tall ? 0.22 : 0.11), b[2]]; if (tall) S.rod(b, hd, 0.016, "steel", { bev: 0 }); S.ball(hd, 0.11, cl === 1 ? BL : OR, { rough: 0.16 });
    if (!okk && fin && ring++ < 40) wrong.push(b); }
  /* the glass sheet on the line w0·x + w1·y + w2 = 0, cut to the board */
  S.step("玻璃板（分界线）", "然后把玻璃板竖着立在答案纸橙蓝交界、发白的那条线上，用两个铝脚夹稳。它就是神经元学到的分界线，一边算橙类，一边算蓝类。");
  let gtop = null;
  if (fin) { const n2 = w[0] * w[0] + w[1] * w[1]; if (n2 > 1e-18) { const n = Math.sqrt(n2), p0 = [-w[2] * w[0] / n2, -w[2] * w[1] / n2], d = [-w[1] / n, w[0] / n]; let s0 = -1e9, s1 = 1e9;
      for (const [q, dq] of [[p0[0], d[0]], [p0[1], d[1]]]) { if (Math.abs(dq) < 1e-12) { if (Math.abs(q) > 4.9) { s0 = 1; s1 = 0; } } else { const a = (-4.9 - q) / dq, b = (4.9 - q) / dq; s0 = Math.max(s0, Math.min(a, b)); s1 = Math.min(s1, Math.max(a, b)); } }
      if (s1 - s0 > 0.1) { const A = W(p0[0] + d[0] * s0, p0[1] + d[1] * s0, top), B = W(p0[0] + d[0] * s1, p0[1] + d[1] * s1, top), L = Math.hypot(B[0] - A[0], B[2] - A[2]), ry = Math.atan2(-(B[2] - A[2]), B[0] - A[0]), Hg = 0.75, m = [(A[0] + B[0]) / 2, top, (A[2] + B[2]) / 2];
        S.box([m[0], top + Hg / 2, m[2]], [L / 2, Hg / 2, 0.014], "glass", { ry, op: 0.16, bev: 0.006 }); S.rod([A[0], top + Hg, A[2]], [B[0], top + Hg, B[2]], 0.016, "glassedge", { bev: 0 });
        for (const q of [A, B]) S.rod([q[0], top, q[2]], [q[0], top + Hg, q[2]], 0.016, "glassedge", { bev: 0 });
        for (const f of [0.18, 0.82]) S.box([A[0] + (B[0] - A[0]) * f, top + 0.05, A[2] + (B[2] - A[2]) * f], [0.13, 0.05, 0.07], "alu", { ry, bev: 0.015 });
        S.path([[A[0], top + 0.006, A[2]], [B[0], top + 0.006, B[2]]], 0.014, "mint", { a: 0.9 }); gtop = [m[0], top + Hg, m[2]]; } } }
  S.step("开始训练", "最后开始训练：每训练一步，神经元就把它的三个数改一点，玻璃板跟着挪动、转动。站错边的图钉会套上红圈，红圈越少，分得越对。");
  for (const b of wrong) S.ring([b[0], top + 0.008, b[2]], 0.2, 0.018, "bad", { n: 18 });
  const steps = Number.isFinite(p.steps) ? p.steps : 0;
  if (!fin) S.label([0, 1.5, 0], "数值爆掉了", "bad", { free: true });
  else if (pts.length) S.label(gtop || [0, 0.4, 0], "分对 " + good + " / " + pts.length, good === pts.length ? "mint" : "gold");
  else S.label([0, 1.2, 0], "还没有点", "dim", { free: true });
  S.label([0, 0.15, 3.42], "已训练 " + steps + " 步", "ink"); return { at: [0, 0.3, 0.1] }; } };

/* next word: four graduated cylinders of coloured liquid, each filled to the chance of its word; the 20 drawn words drop
   in as poker chips, one every 0.55 s, piling up on a wooden tray in front of their cylinders */
LAB3D.softmax = { cam: { d: 9.6, yaw: 0.35, pitch: 0.3 }, build(p, t, S, M) {
  const words = ["晴", "雨", "雪", "鱼"], dye = [[0.9, 0.36, 0.02], [0.08, 0.28, 0.86], [0.02, 0.56, 0.6], [0.8, 0.12, 0.28]];
  const pr = M.softmax([p.z0, p.z1, p.z2, p.z3], p.T), order = pr.map((v, i) => i).sort((a, b) => pr[b] - pr[a]), best = order[0], X = i => -2.25 + i * 1.5, zt = 1.45;
  S.floor(6.5, 0);
  S.step("量筒", "先把四个空量筒一字排开立在桌上，从左到右分别代表四个候选的词：晴、雨、雪、鱼。");
  const cr = 0.32, chh = 3.2, cw = Math.max(0.005, cr * 0.06), ri = cr - cw * 1.3; pr.forEach((v, i) => L3P.cylinder(S, [X(i), 0, 0], cr, chh, 0, null));
  /* the liquid is poured here rather than by the part, a little deeper in colour and with its meniscus */
  S.step("彩色液体", "再往每个量筒里倒彩色的水，倒多高就代表这个词被选中的机会有多大，四筒水加起来正好是满满一筒。");
  const tops = pr.map((v, i) => { const b = [X(i), cr * 0.42, 0], lv = cw + (chh * 0.96 - cw) * L3c_cl(v, 0, 1);
    if (lv > cw * 1.1 + 0.02) S.lathe(b, [[0, cw * 1.1], [ri, cw * 1.1], [ri, lv + 0.02], [ri * 0.8, lv + 0.002], [0, lv - 0.006]], "water", { color: dye[i], op: 0.9, rough: 0.05, seg: 48 }); return [X(i), b[1] + lv, 0]; });
  S.step("木托盘", "接着在量筒前面摆一个长木托盘，抽中的词会变成同色的筹码，落在托盘上对应量筒的正前方。");
  S.box([0, 0.03, zt], [3.05, 0.03, 0.42], "wood", { bev: 0.015 }); for (const s of [-1, 1]) S.box([0, 0.07, zt + s * 0.4], [3.05, 0.025, 0.02], "wood", { bev: 0.008 });
  S.step("开始抽词", "最后开始抽词：按每个量筒里水的多少随机抽二十次，每抽中一次，就掉下一枚同色筹码。水越多的词，被抽中的次数越多，筹码堆得越高。");
  /* 20 draws with the same random numbers as the flat page, one every 0.55 s, then a pause */
  const rnd = M.rng(77 + (p.seed || 0)), pick = []; for (let i = 0; i < 20; i++) { let u = rnd(), k = 0; while (k < 3 && u > pr[k]) { u -= pr[k]; k++; } pick.push(k); }
  const step = t / 0.55, j = Math.floor(step) % 24, done = Math.min(j, 20), cnt = [0, 0, 0, 0], ct = 0.24 * 0.14, chip = (i, n) => [X(i), 0.06 + n * ct, zt];
  for (let i = 0; i < done; i++) { const k = pick[i]; L3P.coin(S, chip(k, cnt[k]), 0.24, dye[k]); cnt[k]++; }
  if (j < 20) { const k = pick[j], f = step % 1, end = chip(k, cnt[k]); L3P.coin(S, [end[0], end[1] + (1 - f * f) * 2.6, end[2]], 0.24, dye[k]); }
  const pct = v => (v * 100).toFixed(v < 0.001 ? 3 : 1) + "%", sec = order[1], ent = -pr.reduce((s, v) => s + (v > 0 ? v * Math.log2(v) : 0), 0);
  S.label(tops[best], "“" + words[best] + "” " + pct(pr[best]), "mint"); S.label(tops[sec], "“" + words[sec] + "” " + pct(pr[sec]), "blue");
  S.label([2.6, 0.07, zt + 0.42], "熵 " + ent.toFixed(2) + " 比特", "gold"); return { at: [0.15, 1.55, 0.4] }; } };

/* PID: a small robot cart on two steel rails drives to the red flag (position 1); its wheels turn as it rolls, its LED
   goes red when it is out of control; the response (position against time) is traced on a monitor behind it */
LAB3D.pid = { cam: { d: 10.5, yaw: 0.3, pitch: 0.28 }, build(p, t, S, M) {
  const r = M.pid(p.kp, p.ki, p.kd, 10, 0.002, p.um, p.d), ys = r.ys.length ? r.ys : [0], tt = t % 12, i = Math.min(ys.length - 1, Math.floor(tt / 0.02)), y = L3c_cl(ys[i], -0.5, 2.5), X = q => -3 + q * 3, cx = X(y), bad = r.unstable || (r.sat && r.error > 0.02);
  const cs = 1.35, rz = 0.45 * cs; S.floor(7.5, 0);
  S.step("轨道", "先把铝底板放平，上面的两根钢轨要平行，两头装好挡块，免得小车冲出去；侧边的刻度用来读小车走了多远。");
  S.box([0, 0.04, 0], [5.45, 0.04, rz + 0.2], "alu", { bev: 0.015 }); for (const z of [-rz, rz]) S.rod([-5.4, 0.1, z], [5.4, 0.1, z], 0.035, "steel");
  for (const s of [-1, 1]) S.box([s * 5.42, 0.15, 0], [0.04, 0.07, rz + 0.15], [0.2, 0.2, 0.21], { rough: 0.8 });
  for (let q = -0.5; q <= 2.5001; q += 0.25) S.box([X(q), 0.081, rz + 0.13], [0.006, 0.002, Math.abs(q * 2 - Math.round(q * 2)) < 1e-6 ? 0.055 : 0.03], [0.08, 0.08, 0.09], { bev: 0 });
  /* the target: a gold line across the track and a red flag on a steel post */
  S.step("目标红旗", "再在轨道后面刻度为一的地方立起红旗，地上那条金线就是小车要停住的目标位置。");
  const fz = -rz - 0.35; S.box([0, 0.083, 0], [0.012, 0.003, rz + 0.2], "gold", { ov: true }); S.rod([0, 0, fz], [0, 1.75, fz], 0.022, "steel"); S.ball([0, 1.76, fz], 0.035, "chrome");
  const ph = Math.round((t * 2.2) % 1 * 12) % 12; S.param([0.02, 1.6, fz], (u, v) => [u * 0.6, (v - 0.5) * 0.3, 0.045 * Math.sin(u * 6 - ph / 12 * 2 * Math.PI) * u], 10, 3, "cloth", { key: "pidflag" + ph, color: [0.78, 0.12, 0.1] });
  S.step("小车", "接着把小车放在轨道左边刻度为零的起点，四个轮子都要压在钢轨上，轻轻推一下能顺滑地滚动。");
  const led = r.unstable ? [1, 0.15, 0.1] : bad ? [1, 0.6, 0.1] : [0.2, 1, 0.35], top = L3c_cart(S, cx, -(cx - X(0)) / (0.17 * cs), led, cs);
  /* the response on the monitor: time 0…10 s across, position up; the part already run is bright */
  S.step("显示器", "然后把显示器摆在轨道后面，屏幕上会画出小车的位置随时间怎样变化，那条金色横线就是目标。");
  const U = L3c_monitor(S, [0, 2.45, -2.0], 6.0, 2.1, { grid: [10, 4] }), V = q => 0.06 + 0.88 * (L3c_cl(q, -0.2, 2) + 0.2) / 2.2, T = s => 0.03 + 0.94 * s / 10;
  S.path([U(0.03, V(1)), U(0.97, V(1))], 0.008, "gold", { a: 0.7 }); S.path([U(0.03, V(0)), U(0.97, V(0))], 0.006, "dim", { a: 0.6 });
  S.step("通电", "最后打开小车电源：控制板按 PID 算出该使多大的劲，小车朝红旗开过去。蓝箭头是速度，橙箭头是一直拖着它的阻力；屏幕上亮的线是它走过的路，冲过金线的那一截叫超调。", { at: top });
  const v = ys.length > 2 ? (ys[Math.min(ys.length - 1, i + 1)] - ys[Math.max(0, i - 1)]) / 0.04 * 3 : 0, vl = L3c_cl(v * 0.25, -1.5, 1.5);
  if (Math.abs(vl) > 0.06) S.arrow([cx, top[1] + 0.35, 0], [cx + vl, top[1] + 0.35, 0], 0.03, "blue");
  if (p.d > 0) S.arrow([cx - 0.8, 0.5, 0], [cx - 0.8 - Math.min(1.4, 0.2 + p.d * 0.25), 0.5, 0], 0.028, "hot");
  const all = [], now = []; let pk = 0; for (let q = 0; q < ys.length; q += 2) { const pt = U(T(q * 0.02), V(ys[q])); all.push(pt); if (q <= i) now.push(pt); if (L3c_cl(ys[q], -0.2, 2) > L3c_cl(ys[pk], -0.2, 2)) pk = q; } const head = U(T(i * 0.02), V(ys[i])); now.push(head);
  S.path(all, 0.008, "dim", { a: 0.45 }); S.path(now, 0.016, r.unstable ? "bad" : "mint"); S.ball(head, 0.045, "gold", { ov: true });
  S.label(r.unstable ? U(0.5, 0.95) : U(T(pk * 0.02), V(ys[pk])), r.unstable ? "失控" : "超调 " + L3fmt(r.overshoot) + " %", r.unstable ? "bad" : r.overshoot > 20 ? "gold" : "mint");
  S.label(top, r.unstable ? "越纠正越过头" : bad ? "力气不够" : "误差 " + L3fmt(r.error * 100) + " %", bad ? "bad" : r.error > 0.02 ? "gold" : "ink");
  return { at: [0, 1.3, -0.7] }; } };

/* an electric car on a road model that tilts with the slope: asphalt with white lines and a guard rail sliding by at the
   car's speed, wheels turning to match; the power it needs on a dial (red past the motor's maximum); tyre, air and
   climbing forces as thin arrows; air streaming over the roof */
LAB3D.vehicle = { cam: { d: 9.6, yaw: 0.5, pitch: 0.2 }, build(p, t, S, M) {
  const r = M.drive(p.m, p.v / 3.6, p.cda, 0.01, p.slope), kW = r.P / 0.9 / 1000, range = kW > 0 ? p.bat * 0.9 / kW * p.v : Infinity, over = kW > p.motor, th = Math.atan(p.slope / 100), c = Math.cos(th), s = Math.sin(th);
  const O = [0, 0.16 + 5.3 * Math.abs(s) + 0.24 * c, 0], R = L3c_tilt(S, O, th), L = 3, run = t * p.v / 3.6 * 0.12;
  S.floor(7.5, 0);
  const pier = R.at([3.6, -0.24, 0]);
  S.step("桥墩", "先把两个水泥桥墩一左一右立在桌上，路面就架在它们上面；两个桥墩一高一低，就摆出了上坡或下坡。", { at: [pier[0], pier[1] / 2, 0.9] });
  for (const x of [-3.6, 3.6]) { const q = R.at([x, -0.24, 0]); S.box([q[0], q[1] / 2, 0], [0.35, Math.max(0.01, q[1] / 2), 0.9], "concrete", { bev: 0.02 }); }
  S.step("路面", "再把柏油路面架到两个桥墩上，两头都要压实，放稳不晃。路面两边是白色边线，中间是白色虚线。");
  R.box([0, -0.12, 0], [5.3, 0.12, 1.6], [0.25, 0.25, 0.26], { rough: 0.9, tex: 3, bev: 0.03 });
  for (const z of [-1.38, 1.38]) R.box([0, 0.004, z], [5.25, 0.004, 0.04], [0.92, 0.92, 0.9], { rough: 0.6, bev: 0 });
  const sp = 1.4, off = run % sp; for (let u = -5.2 + sp - off; u < 5.1; u += sp) R.box([u, 0.004, 0], [0.32, 0.004, 0.045], [0.92, 0.92, 0.9], { rough: 0.6, bev: 0 });
  S.step("护栏", "接着沿路的外侧装上水泥路肩和钢护栏，立柱要竖直，护栏板要和立柱拧紧。");
  R.box([0, 0.05, -1.5], [5.3, 0.05, 0.08], "concrete", { bev: 0.015 }); R.box([0, 0.42, -1.52], [5.3, 0.06, 0.012], "steel", { bev: 0.006 });
  const ps = 1.75, po = run % ps; for (let u = -5.2 + ps - po; u < 5.2; u += ps) R.rod([u, 0.1, -1.52], [u, 0.46, -1.52], 0.03, "steel");
  S.step("电动车", "然后把电动车模型放在路中间，车头朝右，四个轮子都要着地。");
  L3P.car(R, [0, 0, 0], L, [0.82, 0.83, 0.84], -run / (L * 0.074));
  /* the power dial on its post: full scale a quarter past the motor's maximum, red beyond it */
  S.step("功率表", "再在路边立起功率表，表盘朝向你。指针指的是车现在要用的功率，红色区域表示超过了电机的最大功率，车就带不动了。");
  const gc = [2.3, O[1] + 1.85, -2.1], full = Math.max(1, p.motor * 1.25); S.rod([gc[0], 0, gc[2] - 0.2], [gc[0], gc[1] - 0.7, gc[2] - 0.2], 0.05, "steel"); S.box([gc[0], 0.03, gc[2] - 0.2], [0.35, 0.03, 0.35], "iron", { bev: 0.02 });
  L3P.gauge(S, gc, 0.68, Math.max(0, kW) / full, p.motor / full);
  S.step("开车", "最后开车：车按设定的速度往前跑，路面和护栏往后退。蓝箭头是空气阻力，白箭头是轮胎的滚动阻力，上坡时橙箭头是爬坡多出来的力；车越快，空气阻力涨得越猛。");
  /* air streaming back over the roof, more visible the faster it goes */
  const fl = Math.min(0.75, 0.15 + p.v / 160); for (let k = 0; k < 6; k++) { const ph = (t * (0.2 + p.v / 200) + k / 6) % 1, u = 4.2 - ph * 8.4, h = 1.05 + 0.12 * (k % 3), z = -0.35 + 0.35 * (k % 3); R.path([[u, h, z], [u + 0.8, h, z]], 0.012, "glass", { a: fl, fade: 1 }); }
  const tot = Math.abs(r.roll) + Math.abs(r.air) + Math.abs(r.climb) || 1, len = f => 2.4 * Math.abs(f) / tot;
  if (len(r.air) > 0.05) R.arrow([-1.6, 0.55, 0], [-1.6 - len(r.air), 0.55, 0], 0.04, "blue");
  if (len(r.roll) > 0.05) R.arrow([-0.96, 0.06, 0.9], [-0.96 - len(r.roll), 0.06, 0.9], 0.035, "ink");
  if (len(r.climb) > 0.05) { const sg = r.climb > 0 ? -1 : 1; R.arrow([0, 0.5, -1.0], [sg * len(r.climb), 0.5, -1.0], 0.04, "hot"); }
  S.label([gc[0] + 0.48, gc[1] + 0.48, gc[2]], kW < 0 ? "回充 " + L3fmt(-kW) + " kW" : (over ? "带不动 需 " : "需要 ") + L3fmt(kW) + " kW", over ? "bad" : kW < 0 ? "mint" : "gold");
  S.label(R.at([0.1, 0.95, 0]), isFinite(range) ? "续航 " + L3fmt(range) + " km" : "一直在回充", "mint"); return { at: [0.5, O[1] + 0.75, -0.5] }; } };

/* a battery pack on a fibreglass plate: real cells standing in rows (series left to right, parallel front to back, every
   other group upside down as in a real pack), nickel strips welded across their ends, a BMS board with its balance
   wires and a status LED, thick red and black leads to a fan motor that spins with the load; little marks run along
   the lead with the current, heat shimmers over the pack when it is pushed too hard */
LAB3D.pack = { cam: { d: 11, yaw: 0.42, pitch: 0.55 }, build(p, t, S, M) {
  const cells = [[3.6, 5, 70, 20, 3], [3.6, 3, 47, 30, 5], [3.2, 100, 2000, 0.6, 1]], ce = cells[p.cell] || cells[0], r = M.pack(p.S, p.P, ce[0], ce[1], ce[2], ce[3]), I = p.load * 1000 / r.U, C = I / r.Ah, over = C > ce[4], heat = I * I * r.r;
  const prism = p.cell === 2, cols = Math.max(1, Math.min(p.S, 10)), rows = Math.max(1, Math.min(p.P, prism ? 2 : 5)), rc = p.cell === 1 ? 0.18 : 0.2, hc = prism ? 1.7 : p.cell === 1 ? 1.3 : 1.4;
  const sx = prism ? 0.38 : rc * 2 + 0.03, sz = prism ? 1.32 : rc * 2 + 0.03, Wd = cols * sx, Dz = rows * sz, ox = -0.9 - Math.min(1.2, Wd * 0.12), X = i => ox + (i - (cols - 1) / 2) * sx, Z = j => (j - (rows - 1) / 2) * sz, y0 = 0.05;
  const xr = ox + Wd / 2, xb = xr + 0.75, xm = xb + 1.25, nk = { metal: 1, rough: 0.32, bev: 0.002 }, NI = [0.82, 0.81, 0.78];
  S.floor(7.5, 0);
  S.step("玻纤底板", "先把玻纤底板平放在桌上。它不导电，电芯、保护板和电机都要装在这块板上。");
  S.box([(ox - Wd / 2 - 0.2 + xb + 0.55) / 2, y0 / 2, 0], [(xb + 0.55 - ox + Wd / 2 + 0.2) / 2, y0 / 2, Dz / 2 + 0.22], [0.78, 0.74, 0.52], { rough: 0.6, bev: 0.01 });
  const yt = y0 + hc + (prism ? 0.11 : 0.016);
  S.step("电芯", "再把电芯一排排立在底板左边：从左到右是串联，从前到后是并联。相邻两组要一正一反地放，正负极才能首尾相接。");
  if (prism) { for (let i = 0; i < cols; i++) for (let j = 0; j < rows; j++) L3c_prism(S, [X(i), y0, Z(j)], 0.17, 0.6, hc, i % 2 === 1); }
  else { const wrap = p.cell === 1 ? [0.2, 0.5, 0.33] : [0.16, 0.42, 0.62];
    for (let i = 0; i < cols; i++) for (let j = 0; j < rows; j++) { if (i % 2 === 0) L3P.cell(S, [X(i), y0, Z(j)], hc, rc, wrap); else L3P.cell(S, [X(i), y0 + hc, Z(j)], hc, rc, wrap, [0, -1, 0]); } }
  S.step("镍片", "接着装连接片：圆柱电芯用点焊机把镍片焊在两端，方壳电芯用螺丝拧上连接排，同一组并起来，相邻两组串起来。点焊时戴好护目镜，焊完拽一拽不松才算牢。");
  if (prism) { for (let i = 0; i + 1 < cols; i++) for (let j = 0; j < rows; j++) S.box([(X(i) + X(i + 1)) / 2, y0 + hc + 0.1, Z(j) + (i % 2 ? -1 : 1) * 0.36], [sx / 2 + 0.07, 0.01, 0.075], NI, nk); }
  else {
    /* nickel strips on top: a ladder over each pair of groups joined there (and the last group alone when the count is odd) */
    for (let i = 0; i < cols; i += 2) { const pair = i + 1 < cols; for (const c2 of pair ? [i, i + 1] : [i]) S.box([X(c2), yt, 0], [0.065, 0.004, Dz / 2 - sz * 0.3], NI, nk);
      if (pair) for (let j = 0; j < rows; j++) S.box([(X(i) + X(i + 1)) / 2, yt, Z(j)], [sx / 2, 0.004, 0.045], NI, nk); } }
  /* the pack's two ends: − at the bottom of the first group, + at the last group (top or bottom); the BMS between − and the load */
  const plusTop = prism || cols % 2 === 1, tabM = [X(0) - sx / 2 - 0.06, y0 + 0.03, Z(rows - 1) * 0.5], tabP = plusTop ? [X(cols - 1) + 0.05, yt + 0.01, Z(0) * 0.5] : [X(cols - 1) + sx / 2 + 0.06, y0 + 0.03, Z(0) * 0.5];
  S.box(tabM, [0.1, 0.004, 0.1], NI, nk); if (!plusTop) S.box(tabP, [0.1, 0.004, 0.1], NI, nk);
  S.step("保护板", "然后用四根铜柱把保护板架在电芯右边，螺丝拧紧。保护板时刻盯着每一组电芯的电压和电流，防止过充、过放和电流过大。");
  const bt = 0.18; for (const [dx, dz] of [[-0.3, -0.5], [-0.3, 0.5], [0.3, -0.5], [0.3, 0.5]]) S.rod([xb + dx, y0, dz], [xb + dx, bt - 0.02, dz], 0.02, "brass", { bev: 0 });
  L3P.board(S, [xb, bt, 0], 0.8, 1.3, [[[-0.3, -0.55], [-0.3, 0.2]], [[0.25, -0.5], [0.25, 0.5]]]); L3P.chip(S, [xb - 0.12, bt, 0.15], 0.24, 0.2, 8);
  for (let k = 0; k < 4; k++) { const q = [xb + 0.18, bt, -0.45 + k * 0.22]; S.box([q[0], q[1] + 0.03, q[2]], [0.1, 0.03, 0.08], [0.08, 0.08, 0.09], { rough: 0.5, bev: 0.006 }); S.box([q[0] + 0.12, q[1] + 0.008, q[2]], [0.04, 0.006, 0.07], "tin", { bev: 0.002 }); }
  S.box([xb - 0.25, bt + 0.06, -0.48], [0.08, 0.06, 0.14], [0.92, 0.91, 0.86], { rough: 0.4, bev: 0.01 }); L3P.led(S, [xb - 0.15, bt, 0.48], over ? [1, 0.15, 0.1] : [0.2, 1, 0.35], 1, 0.3);
  S.step("均衡线", "再从每一组电芯引一根细的彩色均衡线到保护板，按从低到高的顺序排好；插上保护板之前，先用万用表量一遍每根线的电压对不对。");
  const bal = [[0.95, 0.15, 0.1], [0.95, 0.85, 0.2], [0.2, 0.6, 0.95], [0.95, 0.95, 0.95], [0.25, 0.75, 0.3], [0.9, 0.5, 0.15]], nb = Math.min(6, cols);
  for (let k = 0; k < nb; k++) { const i = Math.round(k * (cols - 1) / Math.max(1, nb - 1)), a = [X(i) + 0.03, yt + 0.006, -Dz / 2 + sz * 0.3], e = [xb - 0.25, bt + 0.1, -0.5 + k * 0.012], zb = -Dz / 2 - 0.05 - k * 0.022, yb = y0 + 0.12 + k * 0.022;
    L3P.wire(S, [a, [a[0], yt + 0.02, -Dz / 2 + 0.02], [a[0], yt - 0.1, zb], [a[0], yb + 0.08, zb], [a[0] + 0.1, yb, zb], [xb - 0.55, yb, zb], [e[0] - 0.12, bt + 0.12, e[2]], e], bal[k], 0.012); }
  /* the load: a motor standing on the plate with a fan on top, turning faster with more power */
  S.step("电机和风扇", "接着把带风扇的小电机立在底板最右边，铝座放平，风扇叶片装正，用手拨一下能转得顺。它就是这组电池要带动的负载。");
  L3P.motor(S, [xm, y0, 0], [0, 1, 0], 0.3, 0.75); S.box([xm, y0 + 0.02, 0], [0.42, 0.02, 0.42], "alu", { bev: 0.01 }); const fs = t * Math.min(12, 1 + Math.log10(1 + p.load * 1000) * 2.5); L3P.prop(S, [xm, y0 + 0.75 + 0.27, 0], 0.65, fs, 3, "plastic");
  S.step("粗导线", "然后接粗导线：黑线从电池组负极接到保护板，再从保护板接到电机；红线从正极直接接到电机。红黑两个线头千万别碰在一起，那就是短路，会打火发烫。");
  const blk = [[tabM[0], tabM[1] + 0.02, tabM[2]], [tabM[0] - 0.25, 0.12, tabM[2]], [tabM[0] - 0.2, 0.1, Dz / 2 + 0.16], [xb - 0.38, 0.1, Dz / 2 + 0.16], [xb - 0.38, bt + 0.04, 0.4]];
  L3P.wire(S, blk, [0.12, 0.12, 0.13], 0.035); L3P.wire(S, [[xb + 0.38, bt + 0.04, 0.4], [xb + 0.6, 0.1, 0.5], [xm - 0.15, 0.1, 0.5], [xm - 0.15, 0.3, 0.29]], [0.12, 0.12, 0.13], 0.035);
  const zr = Math.min(-0.8, -Dz / 2 - 0.15), red = (plusTop ? [[tabP[0], tabP[1] + 0.02, tabP[2]], [xr + 0.12, yt + 0.06, tabP[2]], [xr + 0.2, yt - 0.2, tabP[2] - 0.1]] : [[tabP[0], tabP[1] + 0.02, tabP[2]], [tabP[0] + 0.12, 0.12, tabP[2]]]).concat([[xr + 0.22, 0.12, zr], [xm - 0.2, 0.12, zr], [xm, 0.25, -0.45], [xm, 0.4, -0.29]]);
  L3P.wire(S, red, [0.75, 0.1, 0.08], 0.035);
  S.step("通电", "最后通电：电流从正极出来，经过电机回到负极，红线上跑动的亮点就是电流。放电越猛，亮点跑得越快，风扇转得也越快；电流太大时电池组会冒热气，保护板的灯变红。", { at: [xm, y0 + 1.0, 0] });
  /* the current: small marks running along the red lead, faster at a higher discharge rate */
  const speed = 0.12 + Math.min(1.5, C) * 0.3; for (let k = 0; k < 5; k++) { const q = L3c_along(red, (t * speed + k / 5) % 1); S.ball([q[0], q[1] + 0.05, q[2]], 0.03, over ? "bad" : "gold", { ov: true }); }
  /* heat shimmering up from the pack when it works hard */
  const hot = over ? 1 : heat > 0.05 * p.load * 1000 ? 0.5 : 0; if (hot) for (let k = 0; k < 3; k++) { const x = X(0) + (k + 0.5) / 3 * (X(cols - 1) - X(0)), hl = []; for (let q = 0; q <= 12; q++) { const yy = yt + 0.15 + q * 0.08; hl.push([x + 0.08 * Math.sin(yy * 7 - t * 4 + k), yy, 0]); } S.path(hl, 0.012, over ? "bad" : "hot", { a: 0.4 + 0.3 * hot, fade: 1 }); }
  S.label([X(Math.floor((cols - 1) / 2)), yt + 0.02, 0], L3fmt(r.U) + " V · " + L3fmt(r.kWh) + " 度", "gold");
  S.label([xm, y0 + 0.5, 0.3], (over ? "过流 " : "放电 ") + L3fmt(C) + " C", over ? "bad" : heat > 0.05 * p.load * 1000 ? "gold" : "mint");
  S.label([ox, y0, Dz / 2 + 0.22], p.S + " 串 × " + p.P + " 并", "dim"); return { at: [(ox - Wd / 2 + xm) / 2 + 0.2, 0.45, 0.2], d: 6 + (xm - ox + Wd / 2 + 1) * 0.64 }; } };

/* the elbow: an anatomical arm on a display stand (bones, biceps that swells with the force, see-through skin) holding a
   chrome dumbbell with iron plates sized by the load; when the exoskeleton helps, aluminium braces strapped to the arm and
   a motor at the elbow (its LED red when overloaded). An overloaded muscle trembles. Gravity is a thin arrow */
LAB3D.elbow = { cam: { d: 7.8, yaw: 0.55, pitch: 0.12 }, build(p, t, S, M) {
  const r = M.elbow(p.load, p.deg, p.assist / 100), humanBad = Math.abs(r.human) > 70, motorBad = Math.abs(r.motor) > 60, s = 1.45, sh = [-0.55, 4.0, 0];
  const shake = humanBad ? 0.012 * Math.sin(t * 37) + 0.008 * Math.sin(t * 23) : 0, bend = Math.PI / 2 + M.rad(p.deg) + shake, effort = L3c_cl(r.muscle / 2500, 0, 1), fa = [Math.sin(bend), -Math.cos(bend), 0];
  S.floor(6, 0); const px = sh[0] - 0.5, pz = -0.62;
  S.step("展示架", "先把展示架放稳：木底座平放在桌上，镀铬立杆竖直朝上，顶上的横杆伸向前方，用来挂手臂模型的肩膀。");
  S.box([px + 0.35, 0.05, pz + 0.15], [0.8, 0.05, 0.55], "darkwood", { bev: 0.03 });
  S.rod([px, 0.1, pz], [px, sh[1] + 0.28, pz], 0.045, "chrome"); S.rod([px, sh[1] + 0.28, pz], [sh[0], sh[1] + 0.12, -0.06], 0.035, "chrome"); S.ball([px, sh[1] + 0.28, pz], 0.06, "chrome");
  S.step("手臂模型", "再把手臂模型的肩关节挂到横杆头上，上臂自然下垂。透过透明的皮肤，能看到骨头、前面的肱二头肌和后面的肱三头肌。");
  const A = L3P.arm(S, sh, bend, effort, s), el = A.elbow, hd = A.hand;
  S.step("外骨骼和哑铃", "接着，要外骨骼帮忙时，先把它的铝支架贴在手臂后面，电机对准肘关节，两条绑带扎紧；然后把哑铃放进手里，两边铁片一样多，外侧的卡箍拧紧。");
  /* the dumbbell: a chrome bar, on each side a stack of grey cast plates (more and bigger for a heavier load), chrome collars */
  let grav = null;
  if (p.load > 0) { const pr = 0.16 + Math.sqrt(p.load) * 0.048, np = Math.max(1, Math.min(5, Math.ceil(p.load / 12))), pt = 0.035 + p.load * 0.0045 / np, z0 = 0.2, zl = z0 + np * (pt + 0.006);
    S.rod([hd[0], hd[1], -(zl + 0.14)], [hd[0], hd[1], zl + 0.14], 0.032, "chrome");
    for (const sg of [-1, 1]) { for (let k = 0; k < np; k++) { const za = z0 + k * (pt + 0.006); S.lathe([hd[0], hd[1], sg > 0 ? za : -za - pt], [[0.035, 0], [pr * 0.95, 0], [pr, pt * 0.15], [pr, pt * 0.85], [pr * 0.95, pt], [0.035, pt]], [0.5, 0.51, 0.53], { axis: [0, 0, 1], rough: 0.5, tex: 3 }); }
      S.rod([hd[0], hd[1], sg * zl], [hd[0], hd[1], sg * (zl + 0.06)], 0.055, "chrome"); S.rod([hd[0], hd[1], sg * (z0 - 0.04)], [hd[0], hd[1], sg * z0], 0.05, "chrome"); }
    const gl = Math.min(1.6, 0.35 + p.load * 0.02), ga = [hd[0] + pr + 0.15, hd[1], 0]; grav = [ga, [ga[0], ga[1] - gl, 0]]; }
  /* the exoskeleton behind the arm */
  let mp = null; if (p.assist > 0) { const zb = -0.4, L1 = 1.1 * s, L2 = 1.0 * s; L3P.motor(S, [el[0], el[1], -0.2], [0, 0, -1], 0.17, 0.3); mp = [el[0] + fa[0] * L2 * 0.8, el[1] + fa[1] * L2 * 0.8, zb];
    S.box([el[0], el[1] + L1 * 0.45, zb], [0.045, L1 * 0.42, 0.018], "alu", { bev: 0.01 }); const fc = [el[0] + fa[0] * L2 * 0.42, el[1] + fa[1] * L2 * 0.42, zb]; S.box(fc, [L2 * 0.4, 0.045, 0.018], "alu", { rz: bend - Math.PI / 2, bev: 0.01 });
    const strap = [0.3, 0.34, 0.4], uy = el[1] + L1 * 0.6, ur = 0.237 * s + 0.012; L3c_band(S, [el[0], uy - 0.07, 0], [0, 1, 0], ur, 0.14, "cloth", { color: strap }); S.box([el[0], uy, (zb - ur) / 2], [0.035, 0.05, (ur + zb) / -2 + 0.01], "alu");
    const fr2 = 0.153 * s + 0.012, fq = [el[0] + fa[0] * (L2 * 0.6 - 0.07), el[1] + fa[1] * (L2 * 0.6 - 0.07), 0]; L3c_band(S, fq, fa, fr2, 0.14, "cloth", { color: strap });
    const fm = [el[0] + fa[0] * L2 * 0.6, el[1] + fa[1] * L2 * 0.6]; S.box([fm[0], fm[1], (zb - fr2) / 2], [0.035, 0.05, (fr2 + zb) / -2 + 0.01], "alu", { rz: bend - Math.PI / 2 }); }
  S.step("开始发力", "最后让手臂发力，把前臂停在设定的角度。肌肉拉在离肘很近的地方，所以要出的力是哑铃重量的好多倍；紫箭头是重力，外骨骼通电后，电机会分担一部分。");
  if (grav) S.arrow(grav[0], grav[1], 0.03, "violet");
  if (p.assist > 0) S.light([el[0] + 0.1, el[1] + 0.1, -0.52], 0.022, motorBad ? [1, 0.15, 0.1] : [0.2, 1, 0.35], 1);
  /* where the biceps bulges most, for its label */
  const ori = [sh[0] + 0.1 * s, sh[1] - 0.12 * s], ins = [el[0] + fa[0] * 0.2 * s, el[1] + fa[1] * 0.2 * s], mid = [(ori[0] + ins[0]) / 2 + 0.12 * s * (1 + effort * 0.4), (ori[1] + ins[1]) / 2];
  const bm = [0.25 * ori[0] + 0.5 * mid[0] + 0.25 * ins[0] + 0.14 * s * (1 + 0.35 * effort), 0.25 * ori[1] + 0.5 * mid[1] + 0.25 * ins[1], 0.05];
  S.label(bm, "肌肉 " + L3fmt(r.muscle) + " N", humanBad ? "bad" : r.muscle > 1500 ? "gold" : "hot");
  S.label(el, "力矩 " + L3fmt(r.tq) + " N·m", "ink");
  if (p.assist > 0) S.label(mp, "电机 " + L3fmt(r.motor) + " N·m", motorBad ? "bad" : "mint"); else if (p.load > 0) S.label([hd[0], hd[1] + 0.2, 0.3], p.load + " kg", "blue");
  return { at: [0.2, 2.55, 0] }; } };

/* heart rate: an anatomical heart on a stand, beating at the computed rate, next to a patient monitor that sweeps the ECG
   across its screen; under the trace the four intensity zones as a bar with a marker at the chosen intensity; the
   monitor's lamp blinks with each beat */
LAB3D.heart = { cam: { d: 10, yaw: 0.22, pitch: 0.14 }, build(p, t, S, M) {
  const max = 220 - p.age, hr = M.heart(p.age, p.rest, p.x / 100), f = Math.max(0.2, hr / 60), ph = (t * f) % 1;
  const sq = Math.min(1, Math.exp(-(((ph - 0.14) / 0.08) ** 2)) + 0.35 * Math.exp(-(((ph - 0.03) / 0.035) ** 2))), beat = Math.round(sq * 10) / 10;
  const zones = [[30, 40, "很轻", "dim"], [40, 60, "中等：健康减脂", "green"], [60, 85, "较大：提高心肺", "gold"], [85, 100, "极限", "bad"]], zi = p.x < 40 ? 0 : p.x < 60 ? 1 : p.x < 85 ? 2 : 3;
  S.floor(6.5, 0); const hc = [-1.85, 2.35, 0.3];
  S.step("展示架", "先把圆木底座放在桌子左边，镀铬支杆竖直插进底座中间，摇一摇不晃。");
  S.lathe([hc[0], 0, hc[2]], [[0, 0], [0.55, 0], [0.58, 0.04], [0.55, 0.09], [0.12, 0.12], [0, 0.12]], "darkwood"); S.rod([hc[0], 0.1, hc[2]], [hc[0], hc[1] - 0.6, hc[2]], 0.04, "chrome");
  S.step("心脏模型", "再把心脏模型插到支杆顶上，正面朝着你。上面红色的粗管是主动脉，蓝色的是静脉，表面那条细红管是给心脏自己供血的冠状动脉。");
  L3P.heart(S, hc, 0.95, beat);
  S.step("心电监护仪", "接着把心电监护仪放在心脏右后方，屏幕朝向你，插好电源线。");
  const U = L3c_monitor(S, [1.45, 2.4, -0.5], 3.7, 2.6, { grid: [10, 6] });
  S.step("开始监测", "最后开始监测：心脏按算出来的心率跳动，屏幕上从左往右扫出心电图，每跳一下，右上角的灯闪一次；上面的色条标出这个运动强度落在哪一档。");
  /* the ECG: a bright line written left to right, wiping out the old one just ahead of it, one sweep every 4 s */
  const sig = q => 1.1 * Math.exp(-(((q - 0.1) / 0.03) ** 2)) - 0.25 * Math.exp(-(((q - 0.14) / 0.025) ** 2)) + 0.22 * Math.exp(-(((q - 0.4) / 0.06) ** 2)) + 0.1 * Math.exp(-(((q - 0.02) / 0.03) ** 2));
  const head = (t / 4) % 1, a = [], b = []; for (let k = 0; k <= 160; k++) { const x = k / 160, age = x <= head ? head - x : head - x + 1; if (age > 0.96) continue; const q = ((((t - age * 4) * f) % 1) + 1) % 1, pt = U(0.03 + 0.94 * x, 0.3 + sig(q) * 0.3); (x <= head ? a : b).push(pt); }
  if (a.length > 1) S.path(a, 0.014, "mint"); if (b.length > 1) S.path(b, 0.014, "mint", { a: 0.8 }); if (a.length) S.ball(a[a.length - 1], 0.035, "mint", { ov: true });
  /* the zones as a bar along the top of the screen, the chosen intensity marked on it */
  const zu = v => 0.06 + (v - 30) / 70 * 0.88, zv = 0.84; zones.forEach(([lo, hi, , c], i) => S.box(U((zu(lo) + zu(hi)) / 2, zv), [(zu(hi) - zu(lo)) / 2 * 3.7 - 0.02, 0.055, 0.003], c, { ov: true, a: i === zi ? 1 : 0.35, bev: 0 }));
  const xu = zu(L3c_cl(p.x, 30, 100)); S.cone(U(xu, zv - 0.11), U(xu, zv - 0.035), 0.05, "ink", { ov: true });
  if (beat >= 0.5) S.light([1.45 + 1.68, 2.4 + 1.33, -0.49], 0.028, [0.3, 1, 0.45], 1);
  S.label([hc[0] - 0.55, hc[1] + 0.55, hc[2] + 0.3], "♥ " + Math.round(hr) + " 次/分", "hot"); S.label(U((zu(zones[zi][0]) + zu(zones[zi][1])) / 2, zv + 0.03), zones[zi][2], zones[zi][3] === "dim" ? "ink" : zones[zi][3]);
  S.label(U(0.94, zv + 0.03), "最大 " + max + " 次/分", "dim"); return { at: [-0.2, 2.2, 0] }; } };

/* a drug in the body: the body is a beaker of liquid whose level is the amount in it now, a red line marked where it
   turns toxic and a green line where it starts to work; at each dose a capsule drops in and dissolves; a pill bottle
   stands by; the dose curve (each dose a jump, then halving every half-life) is traced on a monitor behind */
LAB3D.drug = { cam: { d: 11, yaw: 0.25, pitch: 0.2 }, build(p, t, S, M) {
  const f = Math.pow(2, -p.tau / p.T), peak = p.dose / (1 - f), trough = peak * f, span = Math.max(48, Math.min(240, Math.ceil(p.T * 6 / 24) * 24)), top = Math.max(peak * 1.2, p.hi * 1.15);
  S.floor(7, 0);
  /* the curve, built dose by dose: right after each dose the amount jumps, then halves every half-life */
  const n = Math.ceil(span / p.tau), per = Math.max(1, Math.min(16, Math.floor(360 / n))), pts = []; let A = 0, pk = null;
  for (let k = 0; k < n; k++) { const s = k * p.tau; A += p.dose; for (let j = 0; j <= per; j++) { const h = Math.min(span, s + p.tau * j / per), v = A * Math.pow(2, -(h - s) / p.T); pts.push([h, v]); if (!pk || v > pk[1]) pk = [h, v]; if (h >= span) break; } A *= f; }
  const hNow = (t * span / 12) % span, now = M.drug(p.dose, p.T, p.tau, hNow);
  /* the beaker: level = amount now, on the same scale as the screen */
  S.step("烧杯（身体）", "先把大烧杯放在桌子右边，它代表人的身体，杯里的液体有多高，体内就有多少药。杯壁上的红线是中毒线，绿线是开始起效的线。");
  const bp = [2.35, 0, 0.45], br = 0.8, bh = 3.0, w = Math.max(0.006, br * 0.035), lvl = v => bp[1] + w + (bh * 0.95 - w) * L3c_cl(v / top, 0, 1), fill = Math.round(L3c_cl(now / top, 0, 1) * 240) / 240;
  const ly = L3P.beaker(S, bp, br, bh, fill, now > p.hi ? [0.86, 0.3, 0.2] : [0.95, 0.66, 0.22]);
  S.ring([bp[0], lvl(p.hi), bp[2]], br * 1.035, 0.014, "bad", { n: 44 }); if (p.lo > 0 && p.lo <= top) S.ring([bp[0], lvl(p.lo), bp[2]], br * 1.035, 0.014, "green", { n: 44 });
  S.step("药瓶", "再把棕色药瓶放在烧杯右后方，倒出两粒胶囊放在桌上备用。吃药前先看清瓶上的标签：吃多少、隔多久吃一次。");
  const pb = [3.75, 0, -0.35]; S.lathe(pb, [[0, 0], [0.27, 0], [0.3, 0.03], [0.3, 0.7], [0.26, 0.8], [0.18, 0.84], [0.18, 0.92], [0, 0.92]], "glass", { color: [0.62, 0.32, 0.08], op: 0.78, rough: 0.12 });
  S.lathe(pb, [[0, 0.88], [0.205, 0.88], [0.205, 1.06], [0, 1.06]], "plastic", { rough: 0.45 }); L3c_band(S, [pb[0], 0.2, pb[2]], [0, 1, 0], 0.305, 0.36, "paper");
  L3c_capsule(S, [3.2, 0.072, 0.35], 0.3, 1.1); L3c_capsule(S, [3.55, 0.072, 0.55], -0.9, 1.1);
  S.step("显示器", "接着把显示器摆在左后方，屏幕上会画出体内药量随时间怎样变化，屏幕上的红线和绿线跟烧杯上的一样。");
  const U = L3c_monitor(S, [-1.45, 2.25, -0.7], 4.4, 2.8, { grid: [8, 5] }), Xh = h => 0.04 + 0.92 * h / span, Yv = v => 0.06 + 0.88 * Math.min(1.05, v / top);
  const P = q => U(Xh(q[0]), Yv(q[1])), cur = P([hNow, now]);
  S.path([U(0.03, Yv(p.hi)), U(0.97, Yv(p.hi))], 0.008, "bad", { a: 0.85 }); if (p.lo > 0 && p.lo <= top) S.path([U(0.03, Yv(p.lo)), U(0.97, Yv(p.lo))], 0.008, "green", { a: 0.85 });
  S.step("开始服药", "最后开始按时吃药：每到吃药的时间，就有一粒胶囊掉进烧杯溶开，液面一下子升高，之后每过一个半衰期降掉一半。液面最好一直待在红线和绿线之间。");
  S.path(pts.map(P), 0.008, "dim", { a: 0.5 }); S.path(pts.filter(q => q[0] <= hNow).map(P).concat([cur]), 0.016, "mint"); S.ball(cur, 0.045, "gold", { ov: true });
  /* at each dose a capsule drops in, tumbling, and dissolves at the surface */
  const since = (hNow % p.tau) / (span / 12); if (since < 0.6) { const e = since / 0.6, y = bh + 1.4 - (bh + 1.4 - ly[1] - 0.05) * e * e; L3c_capsule(S, [bp[0] + 0.1, y, bp[2]], 0.8 + since * 9, 1.1); }
  else if (since < 1.3) L3c_capsule(S, [bp[0] + 0.1, ly[1] - 0.1 - (since - 0.6) * 0.4, bp[2]], 0.8 + 0.6 * 9, 1.1 * (1 - (since - 0.6) / 0.7));
  S.label(P(pk), (peak > p.hi ? "峰值超中毒线 " : "峰值 ") + L3fmt(peak) + " mg", peak > p.hi ? "bad" : "gold");
  S.label(U(0.3, Yv(trough)), "谷值 " + L3fmt(trough) + " mg", trough < p.lo ? "hot" : "dim");
  S.label([bp[0] + br * 0.6, ly[1], bp[2]], "体内 " + L3fmt(now) + " mg", now > p.hi ? "bad" : now < p.lo ? "gold" : "mint"); return { at: [0.4, 1.9, 0] }; } };

/* the fish population: an aquarium with gravel, stones and swaying weed, goldfish swimming (as many as the population
   now), a landing net dipping in when there is fishing; the 40-year curve on a monitor beside it */
LAB3D.population = { cam: { d: 11.5, yaw: 0.3, pitch: 0.3 }, build(p, t, S, M) {
  const pts = [[0, p.N0]], dt = 0.01; let N = p.N0, dead = false; for (let i = 1; i <= 4000; i++) { N += (p.r * N * (1 - N / p.K) - p.h) * dt; if (N <= 0) { N = 0; dead = true; } if (i % 10 === 0) pts.push([i * dt, N]); }
  const msy = p.r * p.K / 4, top = Math.max(p.K, p.N0) * 1.15, yr = Math.min(40, (t * 3) % 46), idx = Math.min(pts.length - 1, Math.floor(yr * 10)), Nn = pts[idx][1];
  S.floor(7, 0); const cx = -2.0, hx = 1.8, hz = 0.95, H = 2.1, yb = 0.07, wt = yb + H * 0.9;
  S.step("鱼缸", "先把鱼缸放在结实平整的台面上，黑色底座垫在下面，玻璃缸放正，四个角都落实，推一推不晃。");
  S.box([cx, yb / 2, 0], [hx + 0.06, yb / 2, hz + 0.06], [0.24, 0.24, 0.26], { rough: 0.45, bev: 0.015 }); S.box([cx, yb + H / 2, 0], [hx, H / 2, hz], "glass", { op: 0.07, bev: 0.01 }); S.edges([cx, yb + H / 2, 0], [hx, H / 2, hz]);
  S.step("沙石", "再把洗干净的沙石倒进缸底，用手摊平，大约一指厚。");
  S.box([cx, yb + 0.1, 0], [hx - 0.02, 0.1, hz - 0.02], "stone", { color: [0.66, 0.6, 0.5], rough: 0.95, bev: 0.02 });
  S.step("石头和水草", "接着在后面摆上两块石头，把水草的根埋进沙里压紧，让鱼有地方躲藏。");
  S.blob([cx - 1.0, yb + 0.26, -0.45], [0.38, 0.24, 0.3], "stone", { ry: 0.5 }); S.blob([cx + 0.9, yb + 0.22, -0.55], [0.28, 0.17, 0.22], "stone", { ry: 1.4 });
  for (let k = 0; k < 5; k++) { const bx = cx - 1.4 + k * 0.62, bz = -0.6 + (k % 2) * 0.25, pl = []; for (let q = 0; q <= 6; q++) { const f = q / 6; pl.push([bx + 0.12 * Math.sin(t * 0.9 + k + f * 2) * f, yb + 0.2 + f * (0.9 + 0.25 * (k % 3)), bz + 0.05 * Math.sin(t * 0.7 + k) * f]); } S.tube(pl, pl.map((q, j) => 0.035 * (1 - j / 8)), [0.2, 0.48, 0.22], { rough: 0.5 }); }
  S.step("清水", "然后慢慢往缸里加水：先把水倒在一个盘子上让它漫出去，免得冲乱沙子和水草，加到离缸口还有一点点就停。");
  S.box([cx, (yb + 0.2 + wt) / 2, 0], [hx - 0.02, (wt - yb - 0.2) / 2, hz - 0.02], "water", { op: 0.18, bev: 0.01 });
  /* the fish: as many as the population (up to 40), each on its own loop round the tank */
  S.step("金鱼", "接着把装金鱼的袋子先在水面上泡一刻钟左右，等里外水温一样，再把鱼放出来。一开始放进去多少条，就是起始的鱼数。");
  const nf = Nn > 0 ? Math.max(1, Math.min(40, Math.round(Math.min(1.2, Nn / p.K) * 33))) : 0, rnd = M.rng(5);
  for (let i = 0; i < 40; i++) { const ax = 0.4 + 1.0 * rnd(), az = 0.2 + 0.5 * rnd(), wv = (0.25 + 0.35 * rnd()) * (i % 2 ? 1 : -1), ph0 = rnd() * 6.283, fy = yb + 0.45 + (wt - yb - 0.7) * rnd(); if (i >= nf) continue;
    const a = t * wv + ph0, pos = [cx + ax * Math.sin(a), fy + 0.06 * Math.sin(a * 1.7), az * Math.sin(2 * a)], d = [ax * Math.cos(a) * wv, 0.06 * 1.7 * Math.cos(a * 1.7) * wv, 2 * az * Math.cos(2 * a) * wv], dl = Math.hypot(...d) || 1, u = d.map(v => v / dl);
    const col = i % 4 === 3 ? [0.92, 0.9, 0.86] : [0.95, 0.46, 0.1], sz = 0.8 + 0.4 * ((i * 0.37) % 1); S.blob(pos, [0.045 * sz, 0.14 * sz, 0.075 * sz], col, { axis: u, rough: 0.28 });
    const wag = 0.25 * Math.sin(t * 9 + i), tu = [u[0] - u[2] * wag, u[1], u[2] + u[0] * wag]; S.blob([pos[0] - u[0] * 0.17 * sz, pos[1] - u[1] * 0.17 * sz, pos[2] - u[2] * 0.17 * sz], [0.012, 0.06 * sz, 0.07 * sz], col, { axis: tu, rough: 0.3, op: 0.85 }); }
  /* the 40-year curve on the monitor */
  S.step("显示器", "再把显示器放在鱼缸右边，它会画出四十年里鱼的数量怎样变化；那条灰色横线，是这个鱼缸最多能养活的鱼数。");
  const Um = L3c_monitor(S, [2.35, 2.15, -0.5], 3.7, 2.5, { grid: [8, 5] }), P = q => Um(0.05 + 0.9 * q[0] / 40, 0.06 + 0.88 * L3c_cl(q[1] / top, 0, 1));
  S.path([P([0, p.K]), P([40, p.K])], 0.007, "dim", { a: 0.8 });
  S.step("开始养鱼", "最后让时间走起来：一年年过去，鱼越生越多，地方挤了就长得慢，最多长到能养活的上限。要是在捕鱼，网会定时伸进水里；捞得太狠，鱼会被捞光。", { at: [cx, yb + H * 0.55, 0] });
  /* the landing net when there is fishing: it dips in every four seconds */
  if (p.h > 0) { const dip = Math.max(0, Math.sin(t * Math.PI / 2)), rc = [cx + 1.0, wt + 0.45 - 0.6 * dip, 0.35]; S.ring(rc, 0.28, 0.012, "steel", { n: 32 }); S.blob([rc[0], rc[1] - 0.2, rc[2]], [0.27, 0.22, 0.27], "cloth", { color: [0.8, 0.8, 0.76], op: 0.45 });
    S.rod([rc[0] + 0.28, rc[1], rc[2]], [rc[0] + 1.3, rc[1] + 1.2, rc[2] + 0.3], 0.025, "alu"); }
  if (p.h > 0 && p.h <= msy) { const d = Math.sqrt(1 - 4 * p.h / (p.r * p.K)); S.path([P([0, p.K * (1 - d) / 2]), P([40, p.K * (1 - d) / 2])], 0.008, "hot", { a: 0.8 }); }
  S.path(pts.map(P), 0.008, dead ? "bad" : "dim", { a: 0.45 }); S.path(pts.slice(0, idx + 1).map(P).concat([P(pts[idx])]), 0.016, dead ? "bad" : "mint"); S.ball(P(pts[idx]), 0.045, "gold", { ov: true });
  S.label([cx + 0.2, wt, hz * 0.5], "第 " + Math.floor(yr) + " 年 " + L3fmt(Nn) + " 条", dead && Nn <= 0 ? "bad" : "mint");
  S.label(P([20, p.K]), dead ? "崩溃：鱼捞光了" : "每年最多能捞 " + L3fmt(msy) + " 条", dead ? "bad" : p.h > 0.9 * msy && p.h > 0 ? "gold" : "ink"); return { at: [0.2, 1.4, 0] }; } };

/* compound interest: one stack of coins for each period on a wooden board, growing coin by coin from left to right; the
   money put in is silver coins at the bottom, the interest gold coins on top (copper when it is a debt growing); a thin
   blue ring round each stack at what the money can still buy after inflation */
LAB3D.money = { cam: { d: 11.5, yaw: 0.35, pitch: 0.3 }, build(p, t, S, M) {
  const fvAt = x => M.fv(p.P, p.m, p.rate / 100, x), end = fvAt(p.y), paid = p.P + p.m * 12 * p.y, real = end / Math.pow(1 + p.inf / 100, p.y), top = Math.max(end, paid, 1), Hm = 3.6, n = Math.max(1, Math.min(p.y, 10)), sp = 8.4 / n, cr = Math.min(0.3, sp * 0.36), ct = cr * 0.14, Xk = k => -4.2 + (k - 0.5) * sp;
  const debt = p.rate >= 15, prog = Math.min(1, 0.15 + (t % 12) / 3), H = v => Hm * L3c_cl(v / top, 0, 1), gold = debt ? "copper" : "gold";
  S.floor(7, 0);
  S.step("长木板", "先把长木板平放在桌上，从左到右分成一格一格，每一格代表一段时间，越往右时间越久。");
  S.box([0, 0.04, 0], [4.55, 0.04, 0.7], "wood", { bev: 0.02 }); const y0 = 0.08;
  S.step("本金（银币）", "再在格子里摞银币，银币代表你自己放进去的钱：一开始的本金，加上每个月存进去的。");
  const piles = []; for (let k = 1; k <= n; k++) { const yr = p.y * k / n, g = L3c_cl(prog * n - (k - 1), 0, 1); if (g <= 0) break; const x = Xk(k), nOwn = Math.round(H(p.P + p.m * 12 * yr) / ct), nTot = Math.max(nOwn, Math.round(H(fvAt(yr)) / ct)), show = Math.floor(nTot * g);
    piles.push({ yr, g, x, nOwn, nTot, show, a: L3c_stack(S, [x, y0, 0], cr, Math.min(nOwn, show), "steel") }); }
  S.step("利息（金币）", "接着在银币上面摞金币，金币是利息生出来的钱，利息也会再生利息；要是欠债，就换成铜币，表示越滚越多的债。");
  for (const q of piles) q.b = L3c_stack(S, q.a, cr, q.show - Math.min(q.nOwn, q.show), gold);
  S.step("开始计息", "最后让时间走起来：一年年过去，硬币从左往右一摞摞长高，越往后金币长得越快，这就是利滚利。蓝色细圈标出扣掉通货膨胀以后，这些钱实际能买到多少东西。");
  let last = null; for (const { yr, g, x, nOwn, nTot, show, a, b } of piles) {
    if (g < 1) L3P.coin(S, [b[0], b[1] + (1 - (nTot * g) % 1) * 0.9, b[2]], cr, show < nOwn ? "steel" : gold);
    if (p.inf > 0 && g >= 1) S.ring([x, y0 + H(fvAt(yr) / Math.pow(1 + p.inf / 100, yr)), 0], cr + 0.07, 0.014, "blue", { n: 28 }); if (g >= 1) last = { x, own: a, top: b }; }
  if (prog >= 1 && last) { S.label(last.top, (debt ? "要还 " : "到期 ") + L3c_wan(end), debt ? "bad" : "gold"); if (p.inf > 0) S.label([last.x - cr - 0.07, y0 + H(real), 0], "购买力 " + L3c_wan(real), "blue"); }
  S.label([last ? last.x : 0, last ? y0 + (last.own[1] - y0) * 0.4 : y0, cr], "其中本金 " + L3c_wan(paid), "dim"); return { at: [0.7, 1.6, 0] }; } };

/* the mechanics sandbox: glossy balls where the flat page has moved them, in a glass box on a walnut base, each with its
   own shadow; their speeds as thin arrows, gravity as a violet arrow beside the box */
LAB3D.sandbox = { cam: { d: 11, yaw: 0.35, pitch: 0.22 }, build(p, t, S, M) {
  const B = (Array.isArray(p.balls) ? p.balls : []).filter(b => b && [b.x, b.y, b.r].every(Number.isFinite)).slice(0, 60), k = 0.8, PAINT = [[0.18, 0.6, 0.5], [0.9, 0.42, 0.12], [0.16, 0.36, 0.82], [0.5, 0.32, 0.74], [0.95, 0.76, 0.18]];
  const hgt = Math.min(9, Math.max(5.6, ...B.map(b => b.y + b.r))), Wh = 5 * k, Ht = hgt * k, D = 0.7, yb = 0.12;
  S.floor(7, 0);
  S.step("木底座", "先把胡桃木底座平放在桌子中间，它是整个玻璃箱的托子，放平放稳。");
  S.box([0, yb / 2, 0], [Wh + 0.15, yb / 2, D + 0.15], "darkwood", { bev: 0.03 });
  S.step("玻璃箱", "再把玻璃箱稳稳地放在底座上，四边对齐。小球都在这个箱子里运动，碰到玻璃壁就会弹回来。");
  S.box([0, yb + Ht / 2, 0], [Wh, Ht / 2, D], "glass", { op: 0.06, bev: 0.008 }); S.edges([0, yb + Ht / 2, 0], [Wh, Ht / 2, D]);
  S.step("小球", "接着把彩色小球放进箱子里，摆在和手机屏幕上一样的位置；球越大，就越重。");
  let ke = 0, pe = 0; const vel = []; for (const b of B) { const c = [(b.x - 5) * k, yb + b.y * k, 0], rr = Math.max(0.03, b.r * k), vx = Number.isFinite(b.vx) ? b.vx : 0, vy = Number.isFinite(b.vy) ? b.vy : 0, m = b.r * b.r;
    ke += m * (vx * vx + vy * vy) / 2; pe += m * p.g * b.y; S.ball(c, rr, PAINT[Math.abs(b.c | 0) % 5], { rough: 0.12 });
    const sp = Math.hypot(vx, vy); if (sp > 0.5) { const l = Math.min(1.3, sp * 0.08) / sp; vel.push([[c[0] + vx / sp * rr, c[1] + vy / sp * rr, 0], [c[0] + vx * l + vx / sp * rr * 1.1, c[1] + vy * l + vy / sp * rr * 1.1, 0]]); } }
  S.step("放手", "最后放手：重力把小球往下拉，它们落下、相撞、弹来弹去。白色细箭头是每个球的速度，紫色箭头是重力的方向。");
  for (const [a, e] of vel) S.arrow(a, e, 0.022, "ink", { a: 0.8 });
  if (p.g) { const gl = Math.min(2, 0.3 + Math.abs(p.g) * 0.08), y0 = yb + Ht / 2 + (p.g > 0 ? gl / 2 : -gl / 2); S.arrow([Wh + 0.55, y0, 0], [Wh + 0.55, y0 - Math.sign(p.g) * gl, 0], 0.045, "violet"); }
  S.label([0, yb + Ht + 0.35, 0], B.length ? "球 " + B.length + " 个 · 总动能 " + L3fmt(ke) : "点一下放球", B.length ? "ink" : "dim", { free: true });
  if (p.e > 1) S.label([Wh, yb, D + 0.15], "能量凭空变多", "bad"); else if (B.length) S.label([Wh, yb, D + 0.15], "动能+势能 " + L3fmt(ke + pe), "gold");
  return { at: [0, yb + Ht / 2 + 0.3, 0], d: 8.5 + Ht * 1.1 }; } };

/* the gravity sandbox as the science-museum "gravity well": a dark stretchy sheet clamped in a polished hoop on four
   legs, pulled down in the middle by a heavy chrome ball, the star. The sheet sags as -1/r, the same well the star makes
   on the flat page (printed rings and spokes on it show the shape), and wraps the ball where it touches it. The planets
   roll round it where the flat page has moved them: glass marbles when they weigh nothing, coloured steel balls (bigger
   when heavier) when they have mass, with thin fading trails on the sheet. The star's mass is fixed on the flat page,
   so the chrome ball always has one size */
LAB3D.gravity = { cam: { d: 13.2, yaw: 0.35, pitch: 0.6 }, build(p, t, S, M) {
  const B = (Array.isArray(p.bodies) ? p.bodies : []).filter(b => b && [b.x, b.y].every(Number.isFinite)).slice(0, 24), s = 0.9;
  /* the sheet: its edge 4.7 page units out; its height r page units from the middle is -1/r as before */
  const Rs = 4.7, Rw = Rs * s, Yh = 1.95, wy = r => -0.35 - 0.45 * Math.min(3.5, 1 / Math.max(1e-6, r)), well = r => Yh + wy(r) - wy(Rs);
  /* the ball rests where its side has the same slope as the sheet; inside that the sheet is wrapped round the ball */
  const Rb = 0.4, wslope = R => 0.45 * s / (R * R); let lo = 0.26, hi = Rb - 1e-6;
  for (let i = 0; i < 40; i++) { const m = (lo + hi) / 2; if (m / Math.sqrt(Rb * Rb - m * m) < wslope(m)) lo = m; else hi = m; }
  const Rc = lo, rc = Rc / s, sc = [0, well(rc) + Math.sqrt(Rb * Rb - Rc * Rc), 0];
  const H = r => r * s >= Rc ? well(r) : sc[1] - Math.sqrt(Math.max(0, Rb * Rb - r * r * s * s)) - 0.012, slope = r => r * s > Rc && r < Rs ? wslope(r * s) : 0;
  const prof = []; for (let i = 0; i <= 8; i++) prof.push([Rc * i / 8, H(rc * i / 8 * 0.999) - Yh]);
  for (let i = 0; i <= 30; i++) { const r = rc * Math.pow(Rs / rc, i / 30); prof.push([r * s, H(r) - Yh]); } prof.push([Rw + 0.03, 0]);
  S.floor(8, 0);
  const ink = { color: [0.43, 0.44, 0.46], rough: 0.6, metal: 0 }, torus = (R, rt) => { const q = []; for (let i = 0; i <= 16; i++) { const a = -Math.PI / 2 + i / 16 * Math.PI * 2; q.push([R + rt * Math.cos(a), rt * Math.sin(a)]); } return q; };
  /* four splayed brushed-steel legs with rubber feet and a ring tying them together low down */
  const legR = y => Rw + 0.04 + 0.28 * (1 - (y - 0.04) / (Yh - 0.25));
  const leg = [(Rw + 0.04 + legR(0.04)) / 2 * Math.cos(Math.PI / 4), Yh / 2, (Rw + 0.04 + legR(0.04)) / 2 * Math.sin(Math.PI / 4)];
  S.step("支架腿", "先把四条不锈钢腿立好，脚下的橡胶垫都要踩实，下面那圈钢环把四条腿连成一体，推一推不晃。", { at: leg });
  for (let i = 0; i < 4; i++) { const a = Math.PI / 4 + i * Math.PI / 2, c = Math.cos(a), z = Math.sin(a), lo = legR(0.04);
    S.rod([(Rw + 0.04) * c, Yh - 0.21, (Rw + 0.04) * z], [lo * c, 0.05, lo * z], 0.05, "steel"); S.rod([lo * c, 0, lo * z], [lo * c, 0.06, lo * z], 0.075, "rubber", { color: [0.2, 0.2, 0.21] }); }
  S.lathe([0, 0.55, 0], torus(legR(0.55), 0.028), "steel", { seg: 72 });
  /* the polished hoop the sheet is pulled over, the brushed frame ring under it with its bolts and a brass plaque */
  S.step("圆框和钢圈", "再把铝圆框架到四条腿顶上，一圈螺栓都拧紧，框上装好抛光的钢圈，前面贴着铜铭牌。", { at: [0, Yh - 0.1, Rw + 0.18] });
  S.lathe([0, Yh - 0.215, 0], [[Rw - 0.05, 0], [Rw + 0.15, 0], [Rw + 0.17, 0.02], [Rw + 0.17, 0.12], [Rw + 0.15, 0.14], [Rw - 0.05, 0.14]], "alu", { seg: 96 });
  for (let i = 0; i < 12; i++) { const a = (i + 0.5) / 12 * Math.PI * 2, c = Math.cos(a), z = Math.sin(a); S.rod([(Rw + 0.165) * c, Yh - 0.145, (Rw + 0.165) * z], [(Rw + 0.2) * c, Yh - 0.145, (Rw + 0.2) * z], 0.03, "steel", { bev: 0.008 }); }
  S.box([0, Yh - 0.145, Rw + 0.178], [0.32, 0.045, 0.006], "brass", { bev: 0.004 });
  S.lathe([0, Yh - 0.01, 0], torus(Rw + 0.03, 0.075), "chrome", { seg: 96 });
  S.step("弹力布", "接着把印着圆圈和放射线的深色弹力布绷到钢圈上，四周拉匀、拉紧，布面上不要有褶子。");
  S.lathe([0, Yh, 0], prof, "rubber", { color: [0.3, 0.305, 0.32], rough: 0.85, tex: 3, ts: 1.5, seg: 72 });
  /* the printed lines: rings at even steps out and spokes down into the well, a little lighter than the cloth */
  for (const r of [0.75, 1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5]) S.lathe([0, H(r) + 0.004, 0], torus(r * s, 0.012), "plastic", { ...ink, seg: 72 });
  const spoke = (u, v) => { const r = rc * Math.pow(Rs / rc, u), w = (v - 0.5) * 0.026; return [r * s, H(r) - Yh + 0.006, w]; };
  for (let i = 0; i < 16; i++) S.param([0, Yh, 0], spoke, 36, 1, "plastic", { ...ink, key: "gwell-spoke", ry: i / 16 * Math.PI * 2 });
  /* the star: a heavy chrome ball */
  S.step("恒星钢球", "然后把沉甸甸的镀铬钢球轻轻放在布的正中间，布被压出一个漏斗形的坑，这就是恒星造成的引力井。");
  S.ball(sc, Rb, "chrome");
  /* the planets' colours, the same order as the flat page's dots */
  const b0 = B.find(b => { const r = Math.hypot(b.x, b.y); return r < Rs + 1.3 && r >= 1e-6; });
  S.step("行星小球", "再把行星小球放到布上，摆在和手机屏幕上一样的位置：没有质量的用玻璃弹珠，有质量的用彩色钢球，越重的球越大。", { at: b0 ? [b0.x * s, H(Math.min(Math.hypot(b0.x, b0.y), Rs)) + 0.15, -b0.y * s] : null });
  const cols = [[0.1, 0.66, 0.68], [0.2, 0.42, 0.95], [0.95, 0.38, 0.15], [0.62, 0.4, 0.86], [0.22, 0.72, 0.4]]; let heavy = null; const trails = [];
  for (const b of B) { const ci = Math.abs(b.c | 0) % 5, col = cols[ci], on = q => { const r = Math.hypot(q[0], q[1]); return [q[0] * s, H(r) + 0.025, -q[1] * s]; };
    /* the trail as thin lines lying on the sheet; broken where it runs off the sheet */
    const segs = []; let cur = [], last = null; for (const q of Array.isArray(b.trail) ? b.trail : []) { const fine = Array.isArray(q) && Number.isFinite(q[0]) && Number.isFinite(q[1]) && Math.hypot(q[0], q[1]) < Rs;
      if (!fine || (last && Math.hypot(q[0] - last[0], q[1] - last[1]) > 0.6)) { if (cur.length > 2) segs.push(cur); cur = []; } if (fine) { cur.push(on(q)); last = q; } else last = null; }
    if (cur.length > 2) segs.push(cur); for (const g of segs.slice(-3)) trails.push([g, col]);
    /* the ball itself, sitting on the sheet (just past the hoop it is flying off the edge) */
    const r = Math.hypot(b.x, b.y); if (!(r < Rs + 1.3) || r < 1e-6) continue;
    const m = Number.isFinite(b.m) ? L3c_cl(b.m, 0, 0.2) : 0, rr = 0.15 + Math.sqrt(m * 1000) * 0.03, u = [b.x / r, 0, -b.y / r], g = slope(r), gl = Math.hypot(g, 1);
    const n = [-g * u[0] / gl, 1 / gl, -g * u[2] / gl], c = [b.x * s + n[0] * rr, H(Math.min(r, Rs)) + n[1] * rr, -b.y * s + n[2] * rr];
    if (m > 0.01 && (!heavy || rr > heavy[3])) heavy = [c[0], c[1] + rr + 0.05, c[2], rr];
    if (m > 0) { S.ball(c, rr, "steel", { color: L3c_mix(col, [1, 1, 1], 0.2), metal: 1, rough: 0.2, tex: 0 }); continue; }
    /* a glass marble with a coloured twist inside that turns as it rolls along its orbit */
    const vx = Number.isFinite(b.vx) ? b.vx : 0, vy = Number.isFinite(b.vy) ? b.vy : 0; let v = [vx, 0, -vy]; const vd = v[0] * n[0] + v[2] * n[2]; v = [v[0] - vd * n[0], -vd * n[1], v[2] - vd * n[2]];
    const vl = Math.hypot(...v); v = vl > 1e-9 ? v.map(x => x / vl) : [n[1], -n[0], 0];
    const k = Math.max(1, Math.round((Number.isFinite(b.r0) ? b.r0 : r) * s / rr)), a = (b.x * vy - b.y * vx >= 0 ? 1 : -1) * Math.atan2(b.y, b.x) * k, ca = Math.cos(a), sa = Math.sin(a);
    S.ball(c, rr, "glass", { color: L3c_mix([0.92, 0.97, 1], col, 0.3), op: 0.3 });
    S.blob(c, [rr * 0.24, rr * 0.86, rr * 0.24], col, { axis: n.map((x, j) => x * ca + v[j] * sa), rough: 0.3 });
    S.blob(c, [rr * 0.24, rr * 0.86, rr * 0.24], col, { axis: v.map((x, j) => x * ca - n[j] * sa), rough: 0.3 }); }
  S.step("放手", "最后顺着坑边轻轻推一下就放手：小球绕着钢球一圈圈地转，太慢会掉进中间，太快会冲出去。布上的细线是它们走过的路。");
  for (const [g, col] of trails) S.path(g, 0.014, L3c_mix(col, [1, 1, 1], 0.25), { fade: 1, a: 0.7 });
  const cr = p.crashed | 0, es = p.escaped | 0, big = B.some(b => b.m > 0.01);
  S.label([0, Yh + 0.45, -Rw], B.length ? "行星 " + B.length + " 颗" : "点一下放行星", B.length ? "ink" : "dim", { free: true });
  const top = [0, sc[1] + Rb + 0.05, 0]; if (cr || es) S.label(top, "坠入 " + cr + " / 逃走 " + es, cr ? "bad" : "gold"); else if (big) S.label(heavy ? heavy.slice(0, 3) : top, "大行星互相干扰", "gold");
  return { at: [0, 1.0, 0], d: 13.2 }; } };
