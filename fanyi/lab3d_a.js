/* Virtual lab in three dimensions, part a: 3D models for the rocket, the heat engine, the planets, the circuits
   (series/parallel, RC, LED, MOSFET), sampling, beats, radioactive decay, the photoelectric effect, relativity and
   the user's own formula. Each one is a real thing on the lab bench (a launcher on its pad, a Stirling engine between
   a hot and a cold block, breadboards with a bench power supply and an oscilloscope, a phototube, a Geiger counter…),
   built from the experiment's own values with the same formulas as its flat drawing in lab_1.js, lab_2.js and
   lab_3.js, and it only reads those values. Loaded after lab3d.js (LAB3D, L3fmt) and lab3d_parts.js (L3P). */
const L3a_cl = (v, lo, hi) => Math.max(lo, Math.min(hi, v));
/* L3fmt, but very large or very small numbers as powers of ten so a label stays short */
const L3a_num = v => !isFinite(v) || Math.abs(v) < 1e-9 ? L3fmt(isFinite(v) ? 0 : v) : Math.abs(v) >= 1e7 || Math.abs(v) < 1e-3 ? v.toExponential(2) : L3fmt(v);
const L3a_mix = (a, b, w) => a.map((v, i) => v + (b[i] - v) * w);
/* length of a polyline, and the point at arc length s along it */
function L3a_len(pts) { let L = 0; for (let i = 1; i < pts.length; i++) L += Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1], pts[i][2] - pts[i - 1][2]); return L; }
function L3a_at(pts, s) { for (let i = 1; i < pts.length; i++) { const a = pts[i - 1], b = pts[i], l = Math.hypot(b[0] - a[0], b[1] - a[1], b[2] - a[2]); if (s <= l || i === pts.length - 1) { const f = l > 0 ? L3a_cl(s / l, 0, 1) : 0; return [a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f, a[2] + (b[2] - a[2]) * f]; } s -= l; } return pts[0]; }
/* the current shown as small bright dots running along a wire, `gap` apart and moved on by `shift` (a mark over the wire, not a thing) */
function L3a_flow(S, pts, gap, shift, r, c = "mint") { const L = L3a_len(pts); if (!(L > 0) || !isFinite(shift)) return; let n = 0; for (let s = ((shift % gap) + gap) % gap; s < L && n < 40; s += gap, n++) S.ball(L3a_at(pts, s), r, c, { ov: true }); }
/* thin wisps of grey smoke curling up from p (a burnt part): each a tube widening and thinning out as it rises */
function L3a_smoke(S, p, t, n = 3, h = 1.1, s = 1) { for (let k = 0; k < n; k++) { const pts = [], rr = [], ph = t * 1.3 + k * 2.1;
  for (let i = 9; i >= 0; i--) { const f = i / 9; pts.push([p[0] + (Math.sin(ph + f * 5) * 0.07 * (0.3 + f) + (k - 1) * 0.03) * s, p[1] + f * h * (0.8 + 0.1 * k), p[2] + Math.cos(ph * 0.8 + f * 4) * 0.06 * (0.3 + f) * s]); rr.push(s * (0.012 + 0.05 * f)); }
  S.path(pts, rr, [0.8, 0.8, 0.82], { a: 0.3, rough: 1, fade: 1, ov: false }); } }
/* a point given in a frame turned by ry about the vertical and standing at o (the same turn as a box's ry) */
const L3a_ry = (o, ry) => { const c = Math.cos(ry), s = Math.sin(ry); return v => [o[0] + v[0] * c + v[2] * s, o[1] + v[1], o[2] - v[0] * s + v[2] * c]; };
/* a smooth curve from a to b that leaves a straight up, rises `lift` and comes down straight into b: the way a lead lies between two posts */
function L3a_arc(a, b, lift, n = 14) { const c1 = [a[0], a[1] + lift, a[2]], c2 = [b[0], b[1] + lift, b[2]], pts = [];
  for (let k = 0; k <= n; k++) { const f = k / n, g = 1 - f, w = [g * g * g, 3 * g * g * f, 3 * g * f * f, f * f * f]; pts.push([0, 1, 2].map(i => w[0] * a[i] + w[1] * c1[i] + w[2] * c2[i] + w[3] * b[i])); } return pts; }
/* an insulated lead from a to b with bare tinned ends; returns its points so the current can run along it */
function L3a_lead(S, a, b, col, lift = 0.3, r = 0.028) { const pts = L3a_arc(a, b, lift); L3P.wire(S, pts.slice(1, -1), col, r); S.rod(a, pts[1], r * 0.45, "tin", { bev: 0 }); S.rod(pts[pts.length - 2], b, r * 0.45, "tin", { bev: 0 }); return pts; }
/* the colour and glow of iron at a temperature in °C: dark below about 480 °C, then dull red, orange, yellow and nearly
   white; frost on it below 0 °C. base is its colour when cold */
function L3a_heat(T, base) { if (!(T >= 0)) { const f = L3a_cl(-T / 40, 0, 1) || 0; return { color: L3a_mix(base, [0.86, 0.9, 0.95], f * 0.75), rough: 0.55 + 0.35 * f, metal: 1 - f * 0.8, e: 0 }; }
  const w = L3a_cl((T - 480) / 1000, 0, 1), g = [1, L3a_cl((T - 500) / 1500, 0.05, 0.9), L3a_cl((T - 900) / 1800, 0, 0.75)];
  return { color: L3a_mix(base, g, w), e: w * w * 2.4 + w * 0.9, rough: 0.5, metal: 0.55 * (1 - w) }; }

/* glowing seven-segment digits on a face looking along +z: o is the lower left corner, h the height of a digit */
const L3a_SEG = { 0: "abcdef", 1: "bc", 2: "abged", 3: "abgcd", 4: "fgbc", 5: "afgcd", 6: "afgedc", 7: "abc", 8: "abcdefg", 9: "abcdfg", "-": "g" };
function L3a_digits(S, o, h, text, col) { const w = h * 0.55, t = h * 0.065, seg = { a: [w / 2, h, 1], b: [w, h * 0.75, 0], c: [w, h * 0.25, 0], d: [w / 2, 0, 1], e: [0, h * 0.25, 0], f: [0, h * 0.75, 0], g: [w / 2, h / 2, 1] }; let x = o[0];
  for (const ch of String(text)) { if (ch === ".") { S.box([x - w * 0.24, o[1] + t, o[2]], [t, t, 0.003], col, { e: 2.2, bev: 0 }); continue; } const m = L3a_SEG[ch];
    if (m) for (const s of m) { const q = seg[s]; S.box([x + q[0], o[1] + q[1], o[2]], q[2] ? [w * 0.34, t, 0.003] : [t, h * 0.19, 0.003], col, { e: 2.2, bev: 0 }); } x += w * 1.45; } }
/* a knob on a panel facing +z: black body, brushed aluminium cap and a white pointer line */
function L3a_knob(S, p, r, col = "black") { S.lathe(p, [[0, 0], [r, 0], [r, r * 0.5], [r * 0.86, r * 0.72], [0, r * 0.74]], col, { axis: [0, 0, 1], seg: 28, rough: 0.4 });
  S.lathe([p[0], p[1], p[2] + r * 0.74], [[0, 0], [r * 0.66, 0], [r * 0.66, 0.004], [0, 0.004]], "alu", { axis: [0, 0, 1], seg: 28 }); S.box([p[0], p[1] + r * 0.45, p[2] + r * 0.66], [r * 0.07, r * 0.3, 0.004], [0.92, 0.92, 0.9], { bev: 0 }); }
/* a coaxial (BNC) socket on a panel facing +z */
function L3a_bnc(S, p, r) { S.lathe(p, [[0, 0], [r * 1.25, 0], [r * 1.25, r * 0.25], [r, r * 0.3], [r, r * 1.6], [r * 0.6, r * 1.6], [r * 0.6, r * 1.2], [0, r * 1.2]], "chrome", { axis: [0, 0, 1], seg: 24 }); }

/* a digital oscilloscope standing on the bench: its screen (W × H) is centred across at x, the front at z. Grey case, dark
   front panel, a lit screen with its 10 × 8 grid, soft keys, knobs, two coloured channel keys and BNC inputs. Returns P(u, v),
   the point on the screen at u (0…1 across) and v (0…1 up), the line width for a trace, and where the inputs are */
function L3a_scope(S, x, z, W, H) { const m = H * 0.12, mb = H * 0.3, Wp = W * 0.42, y0 = 0.07, x0 = x - W / 2 - m, x1 = x + W / 2 + m + Wp, y1 = y0 + mb + H + m, D = 0.45 + H * 0.5, cy = y0 + mb + H / 2;
  S.box([(x0 + x1) / 2, (y0 + y1) / 2, z - D / 2], [(x1 - x0) / 2, (y1 - y0) / 2, D / 2], [0.7, 0.71, 0.72], { rough: 0.5, bev: m * 0.35 });
  S.box([(x0 + x1) / 2, (y0 + y1) / 2, z + 0.004], [(x1 - x0) / 2 - m * 0.2, (y1 - y0) / 2 - m * 0.2, 0.01], [0.4, 0.41, 0.44], { rough: 0.5, bev: 0.008 });
  for (const sx of [x0 + 0.15, x1 - 0.15]) S.box([sx, y0 / 2, z - 0.15], [0.09, y0 / 2, 0.07], "rubber", { bev: 0.01 });
  S.path([[x0 + 0.3, y1 - 0.02, z - D * 0.45], [x0 + 0.3, y1 + 0.12, z - D * 0.45], [x1 - 0.3, y1 + 0.12, z - D * 0.45], [x1 - 0.3, y1 - 0.02, z - D * 0.45]], 0.035, [0.32, 0.33, 0.35], { ov: false, cap: true, rough: 0.5 });
  S.box([x, cy, z + 0.016], [W / 2 + 0.02, H / 2 + 0.02, 0.006], "screen", { color: [0.035, 0.05, 0.07], e: 0.55, rough: 0.05, bev: 0.004 });
  const zs = z + 0.024, P = (u, v) => [x - W / 2 + u * W, cy - H / 2 + v * H, zs], g = [];
  for (let i = 1; i < 10; i++) g.push(P(i / 10, 0), P(i / 10, 1)); for (let j = 1; j < 8; j++) g.push(P(0, j / 8), P(1, j / 8));
  for (let i = 1; i < 50; i++) if (i % 5) g.push(P(i / 50, 0.49), P(i / 50, 0.51)); for (let j = 1; j < 40; j++) if (j % 5) g.push(P(0.493, j / 40), P(0.507, j / 40));
  g.push(P(0, 0), P(1, 0), P(1, 0), P(1, 1), P(1, 1), P(0, 1), P(0, 1), P(0, 0)); S.lines(g, [0.42, 0.5, 0.52], { a: 0.5 });
  for (let k = 0; k < 6; k++) S.box([x - W / 2 + W * (k + 0.5) / 6, y0 + mb * 0.45, z + 0.02], [W / 16, mb * 0.12, 0.012], [0.62, 0.63, 0.64], { bev: 0.006 });
  const px = x + W / 2 + m + Wp / 2, kr = Math.min(Wp * 0.13, H * 0.075);
  L3a_knob(S, [px - Wp * 0.22, cy + H * 0.32, z + 0.014], kr * 1.25); L3a_knob(S, [px + Wp * 0.22, cy + H * 0.32, z + 0.014], kr * 1.25); L3a_knob(S, [px - Wp * 0.22, cy, z + 0.014], kr); L3a_knob(S, [px + Wp * 0.22, cy, z + 0.014], kr);
  S.box([px - Wp * 0.22, cy - H * 0.22, z + 0.022], [kr * 0.8, kr * 0.45, 0.012], [0.86, 0.72, 0.22], { e: 0.25, bev: 0.006 }); S.box([px + Wp * 0.22, cy - H * 0.22, z + 0.022], [kr * 0.8, kr * 0.45, 0.012], [0.25, 0.7, 0.82], { e: 0.25, bev: 0.006 });
  const bnc = [[px - Wp * 0.22, y0 + mb * 0.55, z + 0.014], [px + Wp * 0.22, y0 + mb * 0.55, z + 0.014]]; for (const b of bnc) L3a_bnc(S, b, kr * 0.45);
  return { P, r: H * 0.0085, bnc: bnc.map(b => [b[0], b[1], b[2] + kr * 0.75]), top: y1, cy }; }

/* a bench power supply standing on the bench, the middle of its front edge at p, front facing +z: grey case, dark panel,
   red glowing volts and green amps, two knobs, a power switch and red and black binding posts; returns the + and − posts */
function L3a_psu(S, p, volts, amps) { const W = 1.0, H = 0.58, D = 0.78, y = p[1] + 0.03, zf = p[2];
  S.box([p[0], y + H / 2, zf - D / 2], [W / 2, H / 2, D / 2], [0.72, 0.73, 0.74], { rough: 0.45, bev: 0.03 }); S.box([p[0], y + H / 2, zf + 0.004], [W / 2 - 0.025, H / 2 - 0.025, 0.008], [0.26, 0.27, 0.29], { rough: 0.5, bev: 0.006 });
  for (const sx of [-1, 1]) S.box([p[0] + sx * (W / 2 - 0.1), p[1] + 0.015, zf - 0.1], [0.06, 0.015, 0.05], "rubber", { bev: 0.008 });
  const dy = y + H * 0.73; for (const [sx, txt, col] of [[-1, volts, [1, 0.18, 0.08]], [1, amps, [0.3, 1, 0.4]]]) { const cx = p[0] + sx * 0.23; S.box([cx, dy, zf + 0.014], [0.2, 0.08, 0.004], "screen", { bev: 0.003 }); if (txt) L3a_digits(S, [cx - 0.165, dy - 0.045, zf + 0.02], 0.09, txt, col); }
  L3a_knob(S, [p[0] - 0.3, y + H * 0.3, zf + 0.012], 0.075); L3a_knob(S, [p[0] - 0.08, y + H * 0.3, zf + 0.012], 0.075); S.box([p[0] - 0.43, y + H * 0.3, zf + 0.02], [0.03, 0.045, 0.012], [0.85, 0.85, 0.84], { bev: 0.006 });
  const post = (x, col) => { S.lathe([x, y + H * 0.3, zf + 0.012], [[0, 0], [0.045, 0], [0.045, 0.05], [0.034, 0.06], [0.034, 0.09], [0.022, 0.1], [0, 0.1]], col, { axis: [0, 0, 1], seg: 24, rough: 0.3 }); return [x, y + H * 0.3, zf + 0.11]; };
  return { plus: post(p[0] + 0.36, [0.72, 0.08, 0.06]), minus: post(p[0] + 0.17, [0.1, 0.1, 0.11]) }; }

/* a solderless breadboard lying on the bench, centred at c: white plastic with rows of square holes, the middle channel and
   the red and blue power lines; returns the height of its top */
const L3a_keepMesh = new Map();
function L3a_breadboard(S, c, w, d) { const t = 0.05, top = c[1] + 2 * t, pitch = 0.1, key = "L3a_bb" + w.toFixed(2) + "x" + d.toFixed(2);
  S.box([c[0], c[1] + t, c[2]], [w / 2, t, d / 2], "plastic", { color: [0.9, 0.89, 0.86], rough: 0.5, bev: 0.02 }); S.box([c[0], top - 0.003, c[2]], [w / 2 - 0.08, 0.005, 0.03], [0.7, 0.69, 0.67], { bev: 0 });
  for (const s of [-1, 1]) { S.box([c[0], top + 0.001, c[2] + s * (d / 2 - 0.08)], [w / 2 - 0.2, 0.0015, 0.006], [0.78, 0.16, 0.12], { bev: 0 }); S.box([c[0], top + 0.001, c[2] + s * (d / 2 - 0.32)], [w / 2 - 0.2, 0.0015, 0.006], [0.15, 0.3, 0.72], { bev: 0 }); }
  let g = L3a_keepMesh.get(key); if (!g) { const p = [], n = [], i = [], hole = (x, z) => { const b = p.length / 3, h = pitch * 0.22; p.push(x - h, 0, z - h, x + h, 0, z - h, x + h, 0, z + h, x - h, 0, z + h); n.push(0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0); i.push(b, b + 2, b + 1, b, b + 3, b + 2); };
    const nc = Math.floor((w - 0.3) / pitch); for (let a = 0; a < nc; a++) { const x = (a - (nc - 1) / 2) * pitch; for (let r = 0; r < 5; r++) for (const s of [-1, 1]) hole(x, s * (0.09 + r * pitch)); if (a % 6 !== 5) for (const s of [-1, 1]) for (const zz of [d / 2 - 0.16, d / 2 - 0.24]) hole(x, s * zz); }
    g = { p, n, i, key }; L3a_keepMesh.set(key, g); }
  S.mesh([c[0], top + 0.002, c[2]], g, [0.13, 0.13, 0.14], { rough: 0.8 }); return top; }

/* a studio monitor standing on the bench at p, turned by ry: walnut cabinet, dark front, a woofer (chrome trim, rubber
   surround, Kevlar cone pushed out by `push`, dust cap) and a silver tweeter; returns the woofer's centre and the way it faces */
function L3a_speaker(S, p, ry, push = 0) { const L = L3a_ry(p, ry), W = 0.48, H = 0.74, D = 0.44, ax = [Math.sin(ry), 0, Math.cos(ry)];
  S.box(L([0, H, 0]), [W, H, D], "wood", { ry, rough: 0.38, bev: 0.04 }); S.box(L([0, H, D + 0.004]), [W - 0.025, H - 0.025, 0.008], [0.16, 0.16, 0.17], { ry, rough: 0.6, bev: 0.012 });
  const wc = L([0, H * 0.78, D + 0.012]), tc = L([0, H * 1.62, D + 0.012]), pc = L3a_mix(wc, wc.map((v, i) => v + ax[i]), push);
  S.lathe(wc, [[0.37, 0], [0.42, 0], [0.42, 0.012], [0.38, 0.016]], "alu", { axis: ax, seg: 48 }); S.lathe(wc, [[0.3, 0.004], [0.32, 0.03], [0.345, 0.036], [0.37, 0.02], [0.375, 0.004]], "rubber", { axis: ax, seg: 48 });
  S.lathe(pc, [[0.08, -0.12], [0.16, -0.08], [0.25, -0.035], [0.31, 0.006]], [0.76, 0.62, 0.3], { axis: ax, seg: 48, rough: 0.55 }); S.blob(L3a_mix(pc, pc.map((v, i) => v + ax[i]), -0.12), [0.095, 0.05, 0.095], [0.6, 0.48, 0.22], { axis: ax, rough: 0.4 });
  S.lathe(tc, [[0.1, 0], [0.16, 0], [0.16, 0.012], [0.1, 0.012]], "black", { axis: ax, seg: 32 }); S.blob(tc, [0.075, 0.04, 0.075], "alu", { axis: ax, rough: 0.2 });
  return { woofer: wc, ax }; }

/* an analogue clock facing +z at c, radius R: chrome bezel, white face, hour marks, minute ticks, black hands and a red
   second hand. a is how far the second hand has gone round (radians); the minute and hour hands follow it as on a real clock */
function L3a_clock(S, c, R, a) { S.lathe([c[0], c[1], c[2] - R * 0.22], [[0, 0], [R * 1.04, 0], [R * 1.1, R * 0.08], [R * 1.12, R * 0.2], [R * 1.04, R * 0.3], [R * 0.95, R * 0.26], [R * 0.95, R * 0.1], [0, R * 0.1]], "chrome", { axis: [0, 0, 1], seg: 56 });
  S.rod([c[0], c[1], c[2] - R * 0.03], [c[0], c[1], c[2] - R * 0.015], R * 0.95, "ceramic", { bev: 0 }); const zf = c[2] - R * 0.01;
  for (let k = 0; k < 12; k++) { const b = k / 12 * 2 * Math.PI, big = k % 3 === 0, rr = R * (big ? 0.76 : 0.8); S.box([c[0] + Math.sin(b) * rr, c[1] + Math.cos(b) * rr, zf], [R * (big ? 0.035 : 0.022), R * (big ? 0.12 : 0.08), 0.003], [0.08, 0.08, 0.09], { rz: -b, bev: 0 }); }
  const tk = []; for (let k = 0; k < 60; k++) if (k % 5) { const b = k / 60 * 2 * Math.PI; tk.push([c[0] + Math.sin(b) * R * 0.86, c[1] + Math.cos(b) * R * 0.86, zf + 0.002], [c[0] + Math.sin(b) * R * 0.9, c[1] + Math.cos(b) * R * 0.9, zf + 0.002]); } S.lines(tk, [0.1, 0.1, 0.11], { a: 0.9 });
  const hand = (b, L, w, col, z) => S.box([c[0] + Math.sin(b) * L * 0.38, c[1] + Math.cos(b) * L * 0.38, zf + z], [w, L * 0.62, 0.004], col, { rz: -b, bev: 0 });
  hand(Math.PI * 0.33 + a / 720, R * 0.55, R * 0.035, [0.07, 0.07, 0.08], 0.006); hand(Math.PI * 1.75 + a / 60, R * 0.8, R * 0.025, [0.07, 0.07, 0.08], 0.012); hand(a, R * 0.88, R * 0.01, [0.8, 0.1, 0.07], 0.018);
  S.ball([c[0], c[1], zf + 0.02], R * 0.045, "chrome"); S.rod([c[0], c[1], c[2] + R * 0.06], [c[0], c[1], c[2] + R * 0.075], R * 0.96, "glass", { bev: 0 }); }

/* a dish of many small beads made as one shape, each bead with its own colour (kept while the beads stay the same) */
function L3a_beads(key, pts, r, cols) { let g = L3a_keepMesh.get(key); if (g) return g; const p = [], n = [], c = [], i = [], A = 8, B = 5;
  pts.forEach((q, k) => { const col = cols[k], b0 = p.length / 3; for (let b = 0; b <= B; b++) { const th = b / B * Math.PI; for (let a = 0; a <= A; a++) { const ph = a / A * 2 * Math.PI, d = [Math.sin(th) * Math.cos(ph), Math.cos(th), Math.sin(th) * Math.sin(ph)];
      p.push(q[0] + d[0] * r, q[1] + d[1] * r * 0.85, q[2] + d[2] * r); n.push(d[0], d[1], d[2]); c.push(col[0], col[1], col[2]); } }
    for (let b = 0; b < B; b++) for (let a = 0; a < A; a++) { const s = b0 + b * (A + 1) + a; i.push(s, s + A + 1, s + 1, s + 1, s + A + 1, s + A + 2); } });
  g = { p, n, c, i, key }; L3a_keepMesh.set(key, g); if (L3a_keepMesh.size > 24) L3a_keepMesh.delete(L3a_keepMesh.keys().next().value); return g; }

/* a sheet of graph paper on an aluminium frame standing on two wooden feet, its face toward +z: centre c, size w × h */
function L3a_paper(S, c, w, h) { S.box(c, [w / 2, 0.012, h / 2], "paper", { rx: Math.PI / 2, tex: 7, ts: 1, rough: 0.85, bev: 0.004 });
  S.box([c[0], c[1], c[2] - 0.03], [w / 2 + 0.05, h / 2 + 0.05, 0.02], "alu", { bev: 0.015 }); const yb = c[1] - h / 2 - 0.05;
  for (const sx of [-1, 1]) { S.rod([c[0] + sx * w * 0.38, 0, c[2] - 0.03], [c[0] + sx * w * 0.38, yb, c[2] - 0.03], 0.03, "alu"); S.box([c[0] + sx * w * 0.38, 0.03, c[2] - 0.03], [0.07, 0.03, 0.3], "darkwood", { bev: 0.015 }); }
  return c[2] + 0.014; }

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

/* ---- 多级火箭: a launcher on its pad beside the service tower. Each stage is cut open on the side you look at, so you see
   its two propellant tanks (kerosene below, liquid oxygen above); the grey band at the bottom of a stage is its empty
   structure, as the muted box in the flat drawing. The stages burn in turn: the propellant drains, the empty stage drops
   away and the rocket climbs. The thin bar on the right is the speed gained, stage by stage, against the 9.4 km/s needed ---- */
const L3a_WHITE = [0.87, 0.87, 0.86], L3a_BELL = [0.42, 0.37, 0.33];
/* a rocket engine bell whose top (the combustion chamber) is at top, hanging down: mouth radius rb, length L */
function L3a_bell(S, top, rb, L, a = 1) { S.lathe([top[0], top[1] - L * 1.2, top[2]], [[rb, 0], [rb * 0.97, L * 0.05], [rb * 0.74, L * 0.35], [rb * 0.52, L * 0.62], [rb * 0.36, L * 0.84], [rb * 0.3, L * 0.93], [rb * 0.38, L], [rb * 0.42, L * 1.06], [rb * 0.42, L * 1.2], [0, L * 1.2]], L3a_BELL, { seg: 32, metal: 1, rough: 0.32, a }); }
/* one stage standing on b (the bottom of its tanks): height h, the empty structure `dry` of it, propellant left `fuel` (0…1),
   with an interstage on top when `inter`, four fins and five engines when it is the first; a for fading as it falls */
function L3a_stage(S, b, R, h, dry, fuel, inter, first, a) { const X = (x, y, z) => [b[0] + x, b[1] + y, b[2] + z], th = h - dry, GAP = 0.78, a0 = 1.07 + GAP, o = { a };
  S.lathe(X(0, 0, 0), [[0, 0], [R * 0.96, 0], [R, 0.015], [R, dry], [R * 0.99, dry]], [0.52, 0.53, 0.55], { seg: 40, metal: 0.5, rough: 0.42, a });
  S.param(X(0, dry, 0), (u, v) => { const an = a0 + u * (2 * Math.PI - 2 * GAP); return [R * Math.cos(an), v * th, R * Math.sin(an)]; }, 36, 1, L3a_WHITE, { key: "L3a_tank" + R.toFixed(3) + ":" + th.toFixed(3), rough: 0.35, a });
  for (const an of [a0, a0 + 2 * Math.PI - 2 * GAP]) S.rod(X(R * Math.cos(an), dry, R * Math.sin(an)), X(R * Math.cos(an), h, R * Math.sin(an)), 0.012, "alu", { bev: 0, a });
  for (const y of [dry, h - 0.03]) S.lathe(X(0, y, 0), [[R * 0.99, 0], [R * 1.012, 0.006], [R * 1.012, 0.024], [R * 0.99, 0.03]], "alu", { seg: 40, a });
  const y1 = dry + 0.03, h1 = Math.max(0, th * 0.44 - 0.05), y2 = dry + th * 0.47, h2 = Math.max(0, th * 0.49 - 0.06), f = L3a_cl(fuel, 0, 1);
  if (h1 * f > 0.004) S.rod(X(0, y1, 0), X(0, y1 + h1 * f, 0), R * 0.93, "water", { color: [0.86, 0.6, 0.26], op: 0.9, bev: 0.004, a });
  if (h2 * f > 0.004) S.rod(X(0, y2, 0), X(0, y2 + h2 * f, 0), R * 0.93, "water", { color: [0.58, 0.74, 0.96], op: 0.88, bev: 0.004, a });
  S.blob(X(0, dry + th * 0.455, 0), [R * 0.95, Math.min(0.04, th * 0.04), R * 0.95], "alu", o); S.blob(X(0, h - 0.02, 0), [R * 0.95, Math.min(0.05, th * 0.05), R * 0.95], "alu", o);
  if (inter) S.rod(X(0, h, 0), X(0, h + 0.22, 0), R, "carbon", { bev: 0.01, a });
  if (first) { for (let k = 0; k < 4; k++) S.extrude(X(0, 0, 0), [[R * 0.86, -0.02], [R + 0.36, -0.08], [R + 0.38, 0.1], [R * 0.86, 0.66]], 0.035, [0.4, 0.41, 0.43], { ry: -(Math.PI / 4 + k * Math.PI / 2), bev: 0.008, a });
    L3a_bell(S, X(0, 0, 0), R * 0.3, R, a); for (let k = 0; k < 4; k++) { const an = Math.PI / 4 + k * Math.PI / 2; L3a_bell(S, X(Math.cos(an) * R * 0.56, 0, Math.sin(an) * R * 0.56), R * 0.3, R, a); } }
  else L3a_bell(S, X(0, 0, 0), R * 0.6, 0.18, a); }
LAB3D.rocket = { cam: { d: 10.8, yaw: 0.5, pitch: 0.12, spin: 0 }, build(p, t, S, M) {
  const r = M.stages(p.isp, p.n, p.s / 100, p.frac / 100), dv = r.dv / 1000, ok = dv >= 9.4, n = L3a_cl(Math.round(p.n), 1, 6), R = 0.3, IS = 0.22, pad = 0.26, lift = 0.42;
  const per = 1.8, cyc = 0.8 + n * per + 2, u = t % cyc, k = u < 0.8 ? -1 : Math.min(n, Math.floor((u - 0.8) / per)), q = k >= 0 && k < n ? (u - 0.8 - k * per) / per : 0;
  const alt = tt => { const pr = L3a_cl((tt - 0.8) / (n * per), 0, 1); return 2.2 * Math.pow(pr, 1.2) + 0.35 * Math.min(1.5, Math.max(0, tt - 0.8 - n * per)); };
  const hs = [], dr = [], off = []; let m = 1, y = 0; for (let i = 0; i < n; i++) { const st = m * (1 - r.lam), h = Math.max(0.14, 3.1 * st); hs.push(h); dr.push(Math.min(h - 0.06, Math.max(0.04, h * p.s / 100))); off.push(y); y += h + IS; m *= r.lam; }
  S.floor(6, 0);
  /* the pad: concrete, a steel grate over the flame trench, four hold-down posts; the service tower with its two arms */
  S.step("发射台", "先在发射场浇好混凝土发射台：中间盖着钢格栅，下面是导流槽，点火时的火焰和热气从这里排走；四根压紧柱等着抱住火箭的底部。");
  S.box([0, pad / 2, 0], [1.7, pad / 2, 1.4], "concrete", { bev: 0.04 }); S.box([0, pad + 0.01, 0], [0.6, 0.012, 0.6], "iron", { bev: 0.004 });
  for (let j = 0; j < 4; j++) { const an = j * Math.PI / 2; S.box([Math.cos(an) * (R + 0.12), pad + 0.21, Math.sin(an) * (R + 0.12)], [0.05, 0.21, 0.05], "steel", { ry: -an }); }
  S.step("发射塔", "再在发射台旁边立起钢架发射塔。它比火箭还高，工人坐电梯上到各层，加注燃料的管子和电缆也都顺着它接到火箭上。");
  const tx = -1.3, tz = -0.2, tw = 0.22, TH = 5.4, TC = [0.62, 0.6, 0.57], tm = { metal: 0.6, rough: 0.45, bev: 0 };
  for (const [dx, dz] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) S.rod([tx + dx * tw, pad, tz + dz * tw], [tx + dx * tw, TH, tz + dz * tw], 0.03, TC, tm);
  for (let l = 1; l <= 10; l++) { const y1 = pad + (TH - pad) * l / 10, y0 = pad + (TH - pad) * (l - 1) / 10, s = l % 2 ? 1 : -1;
    S.rod([tx - tw, y1, tz + tw], [tx + tw, y1, tz + tw], 0.018, TC, tm); S.rod([tx + tw, y1, tz - tw], [tx + tw, y1, tz + tw], 0.018, TC, tm);
    S.rod([tx - s * tw, y0, tz + tw], [tx + s * tw, y1, tz + tw], 0.012, TC, tm); S.rod([tx + tw, y0, tz - s * tw], [tx + tw, y1, tz + s * tw], 0.012, TC, tm); }
  S.box([tx, TH + 0.03, tz], [tw + 0.08, 0.03, tw + 0.08], TC, tm); S.rod([tx, TH, tz], [tx, TH + 0.6, tz], 0.012, "steel");
  const swing = L3a_cl((u - 0.55) / 0.5, 0, 1) * 1.25, yb0 = pad + lift;
  const yS = off[n - 1] + hs[n - 1];
  /* the rocket: live stages stacked on the climbing base, spent ones falling away behind */
  const base = alt(u), top = yb0 + base + yS;
  S.step("各级箭体", "然后用吊车把箭体竖着吊到发射台上：最下面是带五台发动机和四片尾翼的第一级，压紧柱把它抱牢。多级火箭再把上面各级对准接口，一级一级叠上去。");
  for (let i = 0; i < n; i++) {
    if (i < k) { const ts0 = 0.8 + (i + 1) * per, ts = u - ts0, a = L3a_cl(1 - ts * 1.3, 0, 1); if (a < 0.05) continue; const dy = 0.9 * ts * ts + 0.3 * ts;
      L3a_stage(S, [-0.8 * ts, yb0 + alt(ts0) + off[i] - dy, -0.8 * ts], R, hs[i], dr[i], 0, i < n - 1, i === 0, a); continue; }
    const fuel = i === k ? 1 - q : 1, b = [0, yb0 + base + off[i], 0]; L3a_stage(S, b, R, hs[i], dr[i], fuel, i < n - 1, i === 0, 1); }
  /* the fairing with the payload, on top of the last stage */
  S.step("整流罩（载荷）", "接着把卫星装进白色的整流罩，再把整流罩吊到最上面一级的顶上扣好。它像一顶尖帽子，护着卫星穿过大气层，出了大气层就分成两半丢掉。");
  const Lf = 0.95, fair = [[0, 0], [R, 0], [R, 0.22]]; for (let j = 1; j <= 9; j++) { const f = j / 9; fair.push([R * Math.pow(1 - f * f, 0.55), 0.22 + (Lf - 0.22) * f]); }
  S.lathe([0, top, 0], fair, L3a_WHITE, { seg: 40, rough: 0.35 }); S.lathe([0, top, 0], [[R * 1.005, 0], [R * 1.012, 0.005], [R * 1.012, 0.02], [R * 1.005, 0.025]], [0.3, 0.3, 0.32], { seg: 40 });
  /* the tower's two arms swing in to the rocket (and away again just before lift-off) */
  S.step("摆杆", "现在把发射塔上的两根摆杆转过来搭到箭体上，接好加注管和电缆，给火箭加注燃料。全部检查无误后，所有人撤到安全的地方。", { at: [(tx + tw - R) / 2, yb0 + hs[0] * 0.8, tz + 0.05] });
  for (const ya of [yb0 + hs[0] * 0.8, yb0 + yS + 0.2]) { const piv = [tx + tw, Math.min(TH - 0.1, ya), tz + 0.05], L = Math.abs(piv[0]) - R - 0.02; S.box([piv[0] + Math.cos(swing) * L / 2, piv[1], piv[2] - Math.sin(swing) * L / 2], [L / 2, 0.035, 0.06], TC, { ...tm, ry: swing, bev: 0.01 }); }
  S.step("点火", "倒计时到零就点火：摆杆转开，第一级喷出火焰，推力一超过重力，压紧柱松开，火箭离开发射台。一级的燃料烧完就分离掉下，下一级接着点火；右边的刻度是攒下的速度。");
  if (k >= 0 && k < n) { const b = [0, yb0 + base + off[k], 0], fl = k === 0 ? [R * 0.95, 1.5] : [R * 0.5, 0.95], tip = k === 0 ? R * 1.2 : 0.216; L3P.flame(S, [0, b[1] - tip, 0], [0, -1, 0], fl[1], fl[0], t); S.light([0, b[1] - tip - 0.12, 0], fl[0] * 0.6, [1, 0.72, 0.4], 1.6); }
  /* steam and smoke boiling out of the trench while the first stage lifts off */
  if (k === 0 || (k === 1 && u - 0.8 - per < 1)) { const g = L3a_cl((u - 0.8) / 1.5, 0, 1), fade = k === 0 ? 1 : 1 - (u - 0.8 - per);
    for (let j = 0; j < 18; j++) { const sd = j % 2 ? 1 : -1, c = j >> 1, d = 0.9 + (c % 3) * 0.45 + 0.9 * g, rr = (0.2 + 0.05 * (c % 4)) * (0.6 + 0.8 * g), wob = Math.sin(j * 2.3 + t * 0.7) * 0.08;
      S.blob([sd * d + wob, pad + 0.1 + rr * 0.6 + (c / 3 | 0) * 0.07 * g, ((c % 3) - 1) * 0.5 + Math.cos(j * 1.7) * 0.2], [rr * 1.25, rr * 0.85, rr], [0.9, 0.89, 0.87], { rough: 1, a: (0.22 + 0.06 * (c % 2)) * fade }); } }
  /* the speed gained, as a thin scale beside the rocket: each stage adds an equal share */
  const xb = 1.9, zb = 0.4, sMax = Math.max(12, dv * 1.08), sc = 4.6 / sMax, y0 = 0.4, seg = dv / n * sc, tk = [];
  S.path([[xb, y0, zb], [xb, y0 + sMax * sc, zb]], 0.012, "dim", { a: 0.5 }); for (let v = 0; v <= sMax; v += 2) tk.push([xb - 0.07, y0 + v * sc, zb], [xb + 0.07, y0 + v * sc, zb]); S.lines(tk, "dim", { a: 0.6 });
  for (let i = 0; i < n; i++) { const fill = k >= n || i < k ? 1 : i === k ? q : 0; if (fill > 0.001) S.path([[xb, y0 + i * seg, zb], [xb, y0 + (i + fill) * seg, zb]], 0.05, i % 2 ? "blue" : "mint"); }
  S.path([[xb - 0.28, y0 + 9.4 * sc, zb], [xb + 0.28, y0 + 9.4 * sc, zb]], 0.018, "gold");
  S.label([R * 0.55, top + 0.4, R * 0.8], "载荷 " + L3fmt(p.frac) + "%", "hot"); S.label([xb, y0 + dv * sc, zb], "速度增量 " + L3fmt(dv) + " km/s", ok ? "mint" : "bad");
  S.label([xb + 0.28, y0 + 9.4 * sc, zb], ok ? "入轨需要 9.4" : "还差 " + L3fmt(9.4 - dv) + " km/s", ok ? "gold" : "bad");
  /* the view tilts up after the rocket only once its nose would leave the top of the picture */
  return { at: [0.2, 3.0 + Math.max(0, top + Lf - 6.3), 0] }; } };

/* ---- 热机的效率上限: a Stirling engine on a walnut board between a hot iron block (over a gas burner; it glows when hot
   enough) and a cold finned aluminium block, each with its dial thermometer. The gas in the glass cylinder is pushed between
   the hot and the cold end, the piston turns the brass flywheel. Thin marks: the heat taken from the hot block, the work
   to the flywheel and the waste heat to the cold block, their thickness by their share ---- */
LAB3D.engine = { cam: { d: 9.2, yaw: 0.32, pitch: 0.2, spin: 0 }, build(p, t, S, M) {
  const Th = p.th + 273.15, Tc = p.tc + 273.15, eta = 1 - Tc / Th, okk = Th > Tc, e = okk ? L3a_cl(eta, 0, 1) : 0, ang = okk ? t * (0.8 + 6 * e) : 0;
  S.floor(6.5, 0);
  S.step("木底板", "先把胡桃木底板平放在实验台中间，整台热机都装在它上面。用手按一按四个角，不翘不晃就放好了。");
  S.box([0, 0.05, 0], [3.15, 0.05, 1.05], "darkwood", { bev: 0.02 });
  const hb = [-2.2, 1.0, 0], cb = [2.2, 1.0, 0], hs = [0.55, 0.45, 0.6], hh = L3a_heat(S.building ? 20 : p.th, [0.56, 0.56, 0.58]), hc = L3a_heat(p.tc, [0.86, 0.87, 0.88]);
  S.step("热端铁块和炉子", "再把小燃气炉放在底板左边，把四条钢腿撑着的铁块架在炉子上方，正面装一只温度表。这一头是热端，火从下面烧它。");
  S.box(hb, hs, "iron", { ...hh, bev: 0.05 }); for (const [dx, dz] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) S.rod([hb[0] + dx * 0.45, 0.1, dz * 0.5], [hb[0] + dx * 0.45, 0.56, dz * 0.5], 0.03, "steel");
  S.lathe([hb[0], 0.1, 0], [[0, 0], [0.22, 0], [0.22, 0.05], [0.15, 0.09], [0.15, 0.17], [0, 0.17]], "brass", { seg: 32 });
  L3P.gauge(S, [hb[0], hb[1] + 0.04, hs[2] + 0.07], 0.27, p.th / 2500, 0.8);
  S.step("冷端散热块", "然后在右边放一个木座，上面摆带散热片的铝块，正面也装一只温度表。这一头是冷端：铝导热快，散热片把热散到空气里，让它一直保持凉。");
  S.box([cb[0], 0.32, 0], [0.42, 0.23, 0.48], "darkwood", { bev: 0.02 }); S.box(cb, hs, "alu", { ...hc, bev: 0.04 });
  for (let j = 0; j < 7; j++) S.box([cb[0] - 0.45 + j * 0.15, cb[1] + hs[1] + 0.26, 0], [0.022, 0.26, 0.56], "alu", { ...hc, bev: 0.008 });
  L3P.gauge(S, [cb[0], cb[1] + 0.04, hs[2] + 0.07], 0.27, (p.tc + 50) / 350, 0.8);
  /* the engine: glass displacer cylinder from the hot block to the cold one, a finned power cylinder on top, crank and flywheel */
  S.step("玻璃气缸", "接着把玻璃气缸横着架在热端和冷端之间，两头的铝圈贴紧两个块。缸里有一块排气活塞，来回移动，把空气一会儿推到热端，一会儿推到冷端。");
  S.lathe([-1.65, 1.0, 0], [[0.3, 0], [0.3, 3.3]], "glass", { axis: [1, 0, 0], seg: 40 }); for (const x of [-1.65, 1.58]) S.lathe([x, 1.0, 0], [[0.28, 0], [0.38, 0], [0.38, 0.07], [0.28, 0.07]], "alu", { axis: [1, 0, 0], seg: 40 });
  const xd = 0.8 * Math.sin(ang); S.rod([xd - 0.6, 1.0, 0], [xd + 0.6, 1.0, 0], 0.255, [0.74, 0.66, 0.52], { rough: 0.85, bev: 0.05 });
  S.step("动力气缸", "现在把带散热片的小动力气缸竖着装在玻璃气缸正上方，拧紧。空气受热膨胀时，就推着它里面的活塞往上走。");
  S.rod([0, 1.22, 0], [0, 1.36, 0], 0.24, "alu"); const fins = [[0, 0], [0.2, 0]]; for (let j = 0; j < 6; j++) { const yy = 0.05 + j * 0.11; fins.push([0.2, yy], [0.28, yy + 0.01], [0.28, yy + 0.045], [0.2, yy + 0.055]); } fins.push([0.2, 0.72], [0.16, 0.74], [0, 0.74]);
  S.lathe([0, 1.36, 0], fins, "alu", { seg: 36 });
  const C = [0, 2.95], rc = 0.17, Lr = 0.62, pin = [C[0] + rc * Math.sin(ang), C[1] + rc * Math.cos(ang)], yw = C[1] + rc * Math.cos(ang) - Math.sqrt(Lr * Lr - (rc * Math.sin(ang)) ** 2);
  S.step("支架和飞轮", "再在后面竖起铝支架，把轴穿过顶上的轴承，后头装黄铜飞轮，前头装曲柄盘。用手转一转，飞轮转得顺、不卡、不晃才行。");
  S.box([0, 1.58, -0.42], [0.06, 1.48, 0.04], "alu", { bev: 0.015 }); S.box([0, C[1], -0.42], [0.11, 0.11, 0.08], "steel", { bev: 0.02 });
  S.rod([0, C[1], -0.72], [0, C[1], 0.04], 0.04, "chrome"); S.rod([0, C[1], 0.02], [0, C[1], 0.09], 0.24, "brass"); S.rod([pin[0], pin[1], 0.06], [pin[0], pin[1], 0.17], 0.03, "chrome");
  S.lathe([0, C[1], -0.72], [[0.72, 0], [0.86, 0], [0.86, 0.11], [0.72, 0.11]], "brass", { axis: [0, 0, 1], seg: 56 }); S.rod([0, C[1], -0.74], [0, C[1], -0.59], 0.11, "brass");
  for (let j = 0; j < 6; j++) { const b = ang + j * Math.PI / 3; S.rod([0.1 * Math.cos(b), C[1] + 0.1 * Math.sin(b), -0.665], [0.74 * Math.cos(b), C[1] + 0.74 * Math.sin(b), -0.665], 0.035, "brass"); }
  S.step("活塞杆和连杆", "然后把活塞杆从动力气缸顶上伸出来，用连杆接到曲柄盘的销子上。这样活塞一上一下，就带着飞轮转圈。");
  S.rod([0, 2.08, 0], [0, yw, 0], 0.035, "chrome"); S.box([0, yw, 0.06], [0.06, 0.05, 0.08], "steel", { bev: 0.015 }); S.rod([0, yw, 0.13], [pin[0], pin[1], 0.13], 0.03, "steel");
  S.step("点火", "最后点着燃气炉加热铁块，等热端烫起来，用手轻轻拨一下飞轮，热机就自己转起来。热端很烫，千万别用手碰。两头温差越大，能做的功就越多。");
  if (p.th > Math.max(40, p.tc)) { L3P.flame(S, [hb[0], 0.28, 0], [0, 1, 0], 0.25, 0.1, t, [0.35, 0.5, 1]); S.light([hb[0], 0.33, 0], 0.05, [0.5, 0.6, 1], 0.8); }
  if (p.th > 100) for (let j = 0; j < 3; j++) { const pts = []; for (let i = 0; i <= 10; i++) { const f = i / 10; pts.push([hb[0] - 0.3 + j * 0.3 + 0.05 * Math.sin(f * 9 + t * 4 + j), hb[1] + hs[1] + 0.08 + f * 0.7, 0]); } S.path(pts, 0.012, "hot", { a: 0.3, fade: 1 }); }
  /* the three flows of energy, as marks with little packets moving along them */
  const zf = 0.45, hot = [[-1.6, 1.15, zf], [-0.4, 1.15, zf]], cold = [[0.4, 0.85, zf], [1.6, 0.85, zf]], work = [[0.3, 1.5, zf], [0.45, 2.0, 0.3], [0.62, 2.55, 0.05]];
  if (okk) { S.arrow(hot[0], hot[1], 0.05, "hot"); for (let i = 0; i < 6; i++) S.ball(L3a_at(hot, ((t * 0.9 + i / 6) % 1) * 1.2), 0.04, "hot", { ov: true }); if (e < 0.999) { S.arrow(cold[0], cold[1], Math.max(0.012, 0.05 * Math.sqrt(1 - e)), "blue"); const nw = Math.round(6 * (1 - e)); for (let i = 0; i < nw; i++) S.ball(L3a_at(cold, ((t * 0.9 + i / nw) % 1) * 1.2), 0.035, "blue", { ov: true }); }
    if (e > 0.003) { S.path(work, Math.max(0.012, 0.05 * Math.sqrt(e)), "gold"); S.cone(work[2], [0.72, 2.85, -0.1], Math.max(0.03, 0.11 * Math.sqrt(e)), "gold", { ov: true }); const nk = Math.round(6 * e), Lw = L3a_len(work); for (let i = 0; i < nk; i++) S.ball(L3a_at(work, ((t * 0.9 + i / nk) % 1) * Lw), 0.035, "gold", { ov: true }); } }
  S.label([hb[0] - 0.1, hb[1] + 0.2, hs[2] + 0.1], "高温 " + L3fmt(p.th) + " °C", "hot"); S.label([cb[0] + 0.1, cb[1] + 0.2, hs[2] + 0.1], "低温 " + L3fmt(p.tc) + " °C", "blue");
  S.label([0, C[1] + 0.86, -0.66], okk ? "效率上限 " + L3fmt(eta * 100, 1) + "%" : "没有温差，不能做功", okk ? (eta < 0.15 ? "gold" : "mint") : "bad");
  return { at: [0, 1.6, 0] }; } };

/* ---- 在别的星球上: a globe of the chosen world in a brass cradle, a figure jumping on it from a bathroom scale (real air
   time, slowed past 5 s; the scale reads what the same person would weigh on Earth, and zero in the air). Behind, a walnut
   display: every world on a rod as tall as its surface gravity, the chosen one on brass, Earth's level as a thin line ---- */
const L3a_KINDS = ["moon", "mercury", "venus", "earth", "mars", "jupiter", "saturn", "uranus", "neptune", "pluto"];
const L3a_POSE = { stand: { hipL: 0.06, hipR: -0.04, kneeL: 0.06, kneeR: 0.04, shL: 0.12, shR: -0.1, elL: 0.2, elR: 0.2, lean: 0 },
  crouch: { hipL: 1.05, hipR: 1.0, kneeL: 1.95, kneeR: 1.9, shL: -0.75, shR: -0.7, elL: 0.3, elR: 0.3, lean: 0.45 }, air: { hipL: 0.3, hipR: 0.12, kneeL: 0.5, kneeR: 0.3, shL: 2.7, shR: 2.55, elL: 0.15, elR: 0.15, lean: 0.05 } };
LAB3D.planets = { cam: { d: 9.2, yaw: 0.3, pitch: 0.2, spin: 0 }, build(p, t, S, M) {
  const names = L3a_BODY_NAMES, all = L3a_BODIES.map(d => M.body(d[0], d[1])), i0 = L3a_cl(Math.round(p.body), 0, all.length - 1) || 0, r = all[i0], ge = all[3].g, jump = p.jump * ge / r.g, gas = i0 >= 5 && i0 <= 8;
  S.floor(6.5, 0); const gc = [-1.35, 1.6, 0.35], Rg = 1.25, top = [gc[0], gc[1] + Rg, gc[2]], ry0 = gc[1] - Math.sqrt(Rg * Rg - 0.82 * 0.82);
  S.step("木座和铜托架", "先把圆木座放在实验台左边，装上三根铜腿，腿上托着一个铜圈。这个托架是用来放星球模型的，摇一摇不晃才算装好。");
  S.lathe([gc[0], ry0 - 0.03, gc[2]], [[0.8, 0], [0.88, 0], [0.9, 0.03], [0.88, 0.06], [0.8, 0.06]], "brass", { seg: 56 });
  for (let j = 0; j < 3; j++) { const a = j * 2.094 + 0.6; S.rod([gc[0] + Math.cos(a) * 0.84, ry0, gc[2] + Math.sin(a) * 0.84], [gc[0] + Math.cos(a) * 0.6, 0.12, gc[2] + Math.sin(a) * 0.6], 0.035, "brass"); }
  S.lathe([gc[0], 0, gc[2]], [[0, 0], [0.78, 0], [0.8, 0.03], [0.76, 0.12], [0, 0.12]], "darkwood", { seg: 48 });
  S.step("星球模型", "再把选中的星球模型轻轻放进铜圈里，让它坐正。表面的颜色和花纹都照着真的星球做，它会慢慢自转。");
  L3P.planet(S, gc, Rg, L3a_KINDS[i0], t * 0.12);
  /* the jump: air time 2*sqrt(2h/g), the height drawn to the figure's scale (1.7 m tall) */
  const T = 2 * Math.sqrt(2 * jump / r.g), Td = L3a_cl(T, 0.5, 5) || 0.5, cyc = 0.35 + Td + 0.3 + 0.6, u = t % cyc, ph = 0.9, jv = Math.min(jump * ph / 1.7, 1.15), P = L3a_POSE;
  const mixp = (a, b, w) => { const o = {}; for (const kk in a) o[kk] = a[kk] + (b[kk] - a[kk]) * w; return o; }, sm = x => x * x * (3 - 2 * x);
  let pose, hy = 0, air = false; if (u < 0.35) pose = mixp(P.stand, P.crouch, sm(u / 0.35)); else if (u < 0.35 + Td) { const s = (u - 0.35) / Td; hy = jv * 4 * s * (1 - s); air = true; pose = mixp(P.air, P.crouch, Math.max(0, (s - 0.75) / 0.25)); }
  else if (u < 0.65 + Td) pose = mixp(P.crouch, P.stand, sm((u - 0.35 - Td) / 0.3)); else pose = P.stand;
  const drop = ph * 0.245 * (2 - (Math.cos(pose.hipL) + Math.cos(pose.hipL - pose.kneeL) + Math.cos(pose.hipR) + Math.cos(pose.hipR - pose.kneeR)) / 2), sh = gas ? 0 : 0.045;
  S.step("体重秤和小人", "然后在球顶放一台小体重秤，让小人站上去，秤上显示他在这颗星球上称出的体重。木星这类气态行星没有地面，就不放秤，小人站在云顶上。");
  if (!gas) { S.box([top[0], top[1] + 0.02, top[2]], [0.2, 0.022, 0.15], [0.9, 0.9, 0.88], { rough: 0.3, bev: 0.012 }); S.rod([top[0] + 0.1, top[1] + 0.04, top[2] + 0.06], [top[0] + 0.1, top[1] + 0.046, top[2] + 0.06], 0.035, "ceramic", { bev: 0 });
    const fa = air ? 0 : L3a_cl(p.m * r.g / ge / 180, 0, 1) * 5.3; S.box([top[0] + 0.1 + Math.sin(fa) * 0.016, top[1] + 0.048, top[2] + 0.06 - Math.cos(fa) * 0.016], [0.002, 0.002, 0.018], [0.8, 0.1, 0.06], { ry: -fa, bev: 0 }); }
  L3P.person(S, [top[0] - 0.02, top[1] + sh + hy - drop + 0.012, top[2]], ph, pose, [0.82, 0.8, 0.76], -0.75);
  /* the display of all ten worlds: each on a rod as tall as its gravity */
  S.step("重力对比展架", "接着在后面摆上胡桃木展架：十个天体各插在一根杆上，杆越高，那里的重力越大。选中的那一个用铜杆，一眼就能找到。");
  const bx0 = 0.55, bz = -0.75, dx = 0.33, gy = g => 0.12 + g / 26 * 3.3; S.box([bx0 + 4.5 * dx, 0.06, bz], [5 * dx + 0.12, 0.06, 0.3], "darkwood", { bev: 0.03 });
  all.forEach((b, j) => { const x = bx0 + j * dx, me = j === i0, h = gy(b.g), rr = 0.065 + 0.045 * Math.log10(L3a_BODIES[j][1] / 1e6);
    S.lathe([x, 0.12, bz], [[0, 0], [0.07, 0], [0.07, 0.02], [0.035, 0.05], [0, 0.05]], me ? "brass" : "steel", { seg: 24 }); S.rod([x, 0.12, bz], [x, h - rr * 0.7, bz], me ? 0.026 : 0.018, me ? "brass" : "steel");
    L3P.planet(S, [x, h, bz], rr, L3a_KINDS[j], t * 0.3); });
  S.step("起跳", "一切摆好，让小人起跳：他先蹲下，再用力往上跳。重力越小，跳得越高，在空中停得越久。展架上那条金线是地球的重力，可以比一比。", { at: [top[0], top[1] + 0.5, top[2]] });
  const mx = top[0] - 0.6; S.path([[mx, top[1] + sh, top[2]], [mx, top[1] + sh + jv, top[2]]], 0.01, "dim", { a: 0.5 }); S.path([[mx - 0.12, top[1] + sh + jv, top[2]], [mx + 0.12, top[1] + sh + jv, top[2]]], 0.016, "gold");
  /* the figure's two labels start from the same point, so they stack neatly: the jump, and the scale's reading or that there is no ground */
  const lp = [mx - 0.12, top[1] + sh + jv, top[2]]; S.label(lp, "能跳 " + L3fmt(jump) + " m", "gold"); S.label(lp, gas ? "云顶，没有地面" : "感觉像 " + L3fmt(p.m * r.g / ge, 1) + " kg", gas ? "gold" : "ink");
  { const x = bx0 + i0 * dx, h = gy(r.g), rr = 0.065 + 0.045 * Math.log10(L3a_BODIES[i0][1] / 1e6); S.label([x, h + rr, bz], names[i0] + " " + L3fmt(r.g) + " m/s²", "mint"); }
  S.path([[bx0 - 0.25, gy(ge), bz], [bx0 + 9 * dx + 0.25, gy(ge), bz]], 0.012, "gold", { a: 0.6 });
  return { at: [-0.15, 1.75, 0] }; } };

/* ---- 电路：串联与并联: a school circuit kit on a wooden board: a battery, two lamp modules (bulbs in black sockets with brass
   terminals) and a glass cartridge fuse, joined by insulated leads. The bulbs glow by their power; small bright dots run along
   each lead at a speed set by its current; the fuse wire breaks above 5 A ---- */
/* a lamp module: a white block with a bulb on top and a brass terminal at each end (along x, or along z when turned) */
function L3a_lamp(S, c, watts, turned) { const ax = turned ? [0, 0, 1] : [1, 0, 0], h = 0.07; S.box([c[0], c[1] + h, c[2]], turned ? [0.22, h, 0.34] : [0.34, h, 0.22], "plastic", { color: [0.88, 0.88, 0.86], rough: 0.4, bev: 0.025 });
  S.lathe([c[0], c[1] + 2 * h, c[2]], [[0, 0], [0.13, 0], [0.13, 0.09], [0.1, 0.12], [0, 0.12]], "black", { seg: 32 }); L3P.bulb(S, [c[0], c[1] + 2 * h + 0.1, c[2]], 0.55, L3a_cl(watts / 5, 0, 2), false);
  return [-1, 1].map(s => { const q = [c[0] + ax[0] * s * 0.26, c[1] + 2 * h, c[2] + ax[2] * s * 0.26]; S.lathe(q, [[0, 0], [0.05, 0], [0.05, 0.04], [0.032, 0.05], [0.032, 0.09], [0.05, 0.09], [0.05, 0.11], [0, 0.11]], "brass", { seg: 20 }); return [q[0], q[1] + 0.1, q[2]]; }); }
LAB3D.circuit = { cam: { d: 7.8, yaw: 0.35, pitch: 0.6 }, build(p, t, S, M) {
  const r = M.circuit(p.U, p.R1, p.R2, p.mode, p.r), blown = r.I > 5, par = p.mode === 1, P1 = blown ? 0 : r.P1, P2 = blown ? 0 : r.P2, yb = 0.1;
  S.floor(5.5, 0);
  S.step("木底板", "先把木底板平放在桌上，电池、灯泡和保险丝都装在它上面。");
  S.box([0, yb / 2, 0], [2.75, yb / 2, 1.7], "wood", { bev: 0.02 });
  /* the battery: a sealed block with a printed label, + and − terminals on top */
  S.step("电池", "再把电池放在底板左边。顶上有两个接线柱：红色的是正极，黑色的是负极，电流从正极出发，绕一圈回到负极。");
  const bx = -2.05; S.box([bx, yb + 0.36, 0], [0.32, 0.36, 0.56], [0.6, 0.64, 0.68], { rough: 0.5, bev: 0.03 }); S.box([bx, yb + 0.74, 0], [0.33, 0.035, 0.57], [0.22, 0.23, 0.25], { rough: 0.45, bev: 0.015 });
  S.box([bx + 0.322, yb + 0.38, 0], [0.004, 0.2, 0.44], "paper", { bev: 0 }); S.box([bx + 0.326, yb + 0.48, 0], [0.002, 0.04, 0.44], [0.15, 0.4, 0.7], { bev: 0 });
  const term = (z, col) => { S.lathe([bx, yb + 0.775, z], [[0, 0], [0.07, 0], [0.07, 0.05], [0.05, 0.06], [0.05, 0.13], [0, 0.13]], col, { seg: 24, rough: 0.35 }); return [bx, yb + 0.9, z]; };
  const Bp = term(-0.35, [0.72, 0.08, 0.06]), Bm = term(0.35, [0.12, 0.12, 0.13]);
  /* the fuse: a glass tube with chrome caps in two clips on a dark holder; its wire breaks and the glass soots when it blows */
  S.step("保险丝", "然后在前面装上保险丝座，把玻璃管保险丝按进两个夹子里，卡紧。管里那根细金属丝，电流太大时会熔断，把电路断开，保护其他元件。");
  const fz = 1.1, fx = 0.25, fb = blown && !S.building; S.box([fx, yb + 0.04, fz], [0.44, 0.04, 0.13], [0.26, 0.26, 0.28], { bev: 0.015 }); for (const s of [-1, 1]) S.box([fx + s * 0.3, yb + 0.12, fz], [0.035, 0.06, 0.075], "chrome", { bev: 0.01 });
  S.lathe([fx - 0.27, yb + 0.15, fz], [[0.058, 0], [0.058, 0.54]], "glass", { axis: [1, 0, 0], seg: 24, color: fb ? [0.3, 0.29, 0.28] : undefined, op: fb ? 0.6 : undefined });
  for (const s of [-1, 1]) S.rod([fx + s * 0.27, yb + 0.15, fz], [fx + s * 0.35, yb + 0.15, fz], 0.065, "chrome");
  if (fb) { S.rod([fx - 0.27, yb + 0.15, fz], [fx - 0.06, yb + 0.16, fz], 0.006, "tin"); S.rod([fx + 0.05, yb + 0.14, fz], [fx + 0.27, yb + 0.15, fz], 0.006, "tin"); } else S.rod([fx - 0.27, yb + 0.15, fz], [fx + 0.27, yb + 0.15, fz], 0.006, "tin");
  const Fa = [fx - 0.5, yb + 0.12, fz], Fb = [fx + 0.5, yb + 0.12, fz]; for (const q of [Fa, Fb]) S.lathe([q[0], yb, q[2]], [[0, 0], [0.05, 0], [0.05, 0.08], [0.035, 0.09], [0.035, 0.12], [0, 0.12]], "brass", { seg: 20 });
  /* the two lamps and the leads between them */
  S.step("两个灯泡", "接着放上两个灯座，把小灯泡顺着螺纹拧进去，拧到底就行，别太用力。串联时两个灯排成一行，并联时两个灯并排放。", { at: par ? [-0.45, yb + 0.4, -0.1] : [-0.55, yb + 0.4, -0.85] });
  const L1 = L3a_lamp(S, par ? [-0.45, yb, -0.1] : [-0.55, yb, -0.85], S.building ? 0 : P1, par), L2 = L3a_lamp(S, par ? [1.1, yb, -0.1] : [1.0, yb, -0.85], S.building ? 0 : P2, par);
  S.step("导线", "现在用导线把电池、灯泡和保险丝连起来：串联是一条路走到底，并联是两个灯各走一条岔路。每个接线柱都要拧紧，裸露的线头不要碰在一起。");
  const RED = [0.75, 0.1, 0.08], BLK = [0.12, 0.12, 0.13], YEL = [0.86, 0.68, 0.12], BLU = [0.16, 0.36, 0.72];
  const leads = par ? [[Bp, L1[0], RED, r.I], [L1[0], L2[0], YEL, r.I2], [L2[1], L1[1], BLU, r.I2], [L1[1], Fb, YEL, r.I], [Fa, Bm, BLK, r.I]]
    : [[Bp, L1[0], RED, r.I], [L1[1], L2[0], YEL, r.I], [L2[1], Fb, BLU, r.I], [Fa, Bm, BLK, r.I]];
  const runs = leads.map(([a, b, col]) => L3a_lead(S, a, b, col, 0.22 + 0.04 * Math.hypot(b[0] - a[0], b[2] - a[2])));
  S.step("通电", "最后检查一遍接线，电路就通了：电流从电池正极出发，流过灯泡和保险丝，回到负极，灯泡亮起来。电流太大时保险丝会熔断，灯就灭了。");
  leads.forEach(([, , , I], j) => { if (!blown && I > 1e-6) L3a_flow(S, runs[j], 0.3, t * L3a_cl(I * 0.8, 0.12, 2.5), 0.03); });
  S.label([bx, yb + 0.9, -0.35], L3fmt(p.U) + " V　电流 " + L3fmt(r.I) + " A", blown ? "bad" : "ink");
  if (!blown) S.label([par ? -0.45 : -0.55, yb + 0.62, par ? -0.1 : -0.85], "灯1 " + L3fmt(r.P1) + " W　灯2 " + L3fmt(r.P2) + " W", "gold"); else S.label([fx, yb + 0.2, fz], "保险丝熔断", "bad");
  return { at: [0, 0.3, -0.2] }; } };

/* ---- 电容充放电: a breadboard fed by a bench power supply: a slide switch (charge or discharge), the resistor with its colour
   bands and an electrolytic capacitor as big as its capacitance. An oscilloscope probe on the capacitor draws its voltage
   on the screen as time passes (five time constants across, a cursor at one τ); dots on the leads move with the charge ---- */
LAB3D.rc = { cam: { d: 8.8, yaw: 0.22, pitch: 0.4, spin: 0 }, build(p, t, S, M) {
  const tau = p.R * 1e3 * p.C * 1e-6, over = p.U > 16, dis = p.dir === 1, x = Math.min(5, t % 7), V = dis ? p.U * Math.exp(-x) : p.U * (1 - Math.exp(-x)), fn = v => dis ? p.U * Math.exp(-v) : p.U * (1 - Math.exp(-v));
  S.floor(6.5, 0);
  S.step("稳压电源", "先把直流稳压电源放在左边。开机前把电压旋钮拧到最小，输出先关着，等全部接好再通电。");
  const ps = L3a_psu(S, [-2.55, 0, 0.2], S.building ? "" : p.U < 10 ? p.U.toFixed(2) : p.U.toFixed(1), S.building ? "" : (dis ? 0 : p.U / (p.R * 1000) * Math.exp(-x)).toFixed(3));
  S.step("示波器", "再把示波器放在后面正中，屏幕朝着你。它会把电容两端的电压随时间怎样变化，画成一条曲线。");
  const sc = L3a_scope(S, 0.9, -0.55, 2.4, 1.5), bc = [0.15, 0, 1.15];
  S.step("面包板", "然后把面包板放在前面。板上一排排小孔，同一小排的孔在下面是连通的，元件的脚插进去就接上了，不用焊接。");
  const top = L3a_breadboard(S, bc, 2.9, 1.8), hz = z => bc[2] + z;
  /* the switch: a black body and a white slider, toward the supply when charging */
  S.step("开关和电阻", "接着插上拨动开关和电阻。开关拨向电源一边是充电，拨向另一边是放电；电阻上的色环表示阻值，电阻越大，充放电越慢。");
  const sw = [-1.05, top, hz(-0.2)]; S.box([sw[0], top + 0.07, sw[2]], [0.16, 0.07, 0.07], [0.15, 0.15, 0.16], { bev: 0.012 }); S.box([sw[0] + (dis ? 0.06 : -0.06), top + 0.17, sw[2]], [0.035, 0.035, 0.035], "plastic", { bev: 0.01 });
  /* the resistor from the switch to the capacitor, with its legs down into the holes */
  const ra = [-0.75, top + 0.14, hz(-0.2)], rb = [0.05, top + 0.14, hz(-0.2)]; S.rod([ra[0], top, ra[2]], ra, 0.008, "tin", { bev: 0 }); S.rod([rb[0], top, rb[2]], rb, 0.008, "tin", { bev: 0 }); L3P.resistor(S, ra, rb, p.R * 1000, 0);
  S.step("电解电容", "再插上电解电容。它分正负极，长脚是正极，绝对不能插反；外壳上印着耐压，加的电压不能超过它，否则会鼓包，甚至炸开。");
  const cr = 0.075 + 0.028 * (Math.log10(Math.max(0.1, p.C)) + 1), ch = 0.2 + 1.4 * cr, cp = [0.45, top + ch * 0.25, hz(-0.2)]; L3P.capacitor(S, cp, ch, cr);
  /* the leads: supply + to the switch, capacitor − and the switch's other side to the − line, supply − to it */
  S.step("导线", "现在接线，电源一定要关着：电源正极接到开关，负极接到面包板的负极线；电容的负脚和开关的另一边也都接到负极线上。");
  const RED = [0.75, 0.1, 0.08], BLK = [0.12, 0.12, 0.13], rail = hz(-0.66);
  const wp = L3a_lead(S, ps.plus, [sw[0] - 0.11, top, sw[2]], RED, 0.35), wm = L3a_lead(S, ps.minus, [-1.45, top, rail], BLK, 0.3);
  const wc = L3a_lead(S, [cp[0] + cr * 0.4, top, cp[2]], [cp[0] + cr * 0.4, top, rail], BLK, 0.12, 0.018), wd = L3a_lead(S, [sw[0] + 0.11, top, sw[2]], [sw[0] + 0.11, top, rail], [0.2, 0.55, 0.25], 0.12, 0.018);
  S.step("示波器探头", "然后把示波器探头的钩子钩在电容的正脚上，探头线的另一头插进示波器的第一个输入口，拧紧。");
  const probe = L3a_arc([cp[0] - cr * 0.4, top + 0.25, cp[2] + 0.05], sc.bnc[0], 0.5, 16); L3P.wire(S, probe, [0.55, 0.57, 0.6], 0.02); S.rod([cp[0] - cr * 0.4, top + 0.05, cp[2] + 0.05], [cp[0] - cr * 0.4, top + 0.3, cp[2] + 0.05], 0.03, [0.55, 0.57, 0.6]);
  S.step("通电", "检查无误后打开电源输出，把开关拨到充电：电荷流进电容，屏幕上的电压曲线先快后慢地升上去；拨到放电，曲线又先快后慢地落下来。");
  if (over) { S.blob([cp[0], cp[1] + ch + 0.01, cp[2]], [cr * 0.7, cr * 0.35, cr * 0.7], "alu"); L3a_smoke(S, [cp[0], cp[1] + ch + 0.02, cp[2]], t, 3, 1.1, 1.2); }
  const moved = (1 - Math.exp(-x)) * 1.6 * (dis ? -1 : 1), loop = dis ? [wd, [ra, rb], wc] : [wp, [ra, rb], wc, wm]; for (const w of loop) L3a_flow(S, w, 0.25, moved, 0.028);
  /* the screen: 0…5 τ across, 0…U up; the trace drawn so far, last sweep faint, the cursor at one τ */
  const U = (v, w) => sc.P(v / 5, 0.08 + 0.84 * w / p.U), all = [], done = []; for (let i = 0; i <= 100; i++) { const v = 5 * i / 100; all.push(U(v, fn(v))); if (v <= x) done.push(U(v, fn(v))); } done.push(U(x, V));
  S.path(all, sc.r, "gold", { a: 0.25 }); if (done.length > 1) S.path(done, sc.r * 1.3, over ? "bad" : "gold"); const cur = []; for (let j = 0; j < 16; j++) cur.push(sc.P(0.2, j / 16), sc.P(0.2, j / 16 + 0.03)); S.lines(cur, "hot", { a: 0.8 });
  S.ball(U(1, fn(1)), sc.r * 3, "hot", { ov: true }); S.ball(U(x, V), sc.r * 3.5, over ? "bad" : "gold", { ov: true });
  S.label(sc.P(0.2, 0.05), "τ = " + fmtT(tau), "gold"); S.label(U(x, V), "电压 " + L3fmt(V) + " V", over ? "bad" : "mint"); if (over) S.label([cp[0], cp[1] + ch + 0.05, cp[2]], "超过耐压 16 V", "bad");
  return { at: [0.1, 0.75, 0.4] }; } };

/* ---- 点亮一只 LED: a bench power supply showing its volts and amps, leads to a breadboard with the colour-banded resistor and
   a 5 mm LED. The LED lights by its current, stays dark when turned round or short of voltage, or burns and smokes; the
   resistor gets hot past a quarter watt. Dots on the leads show the current ---- */
/* a 5 mm LED with its legs in the board at p; the long leg (anode) on the −x side, or on +x when `flip` */
function L3a_led(S, p, col, k, s, burnt, flip) { const r = 0.12 * s, leg = 0.5 * s, b = [p[0], p[1] + leg, p[2]], sd = flip ? -1 : 1;
  S.path([[p[0] - sd * r * 0.45, p[1], p[2]], [p[0] - sd * r * 0.45, b[1], p[2]]], r * 0.07, "tin", { ov: false }); S.path([[p[0] + sd * r * 0.45, p[1] + leg * 0.15, p[2]], [p[0] + sd * r * 0.45, b[1], p[2]]], r * 0.07, "tin", { ov: false });
  const prof = [[0, 0], [r * 1.18, 0], [r * 1.18, r * 0.2], [r, r * 0.22], [r, r * 1.3]]; for (let j = 1; j <= 6; j++) { const a = j / 6 * Math.PI / 2; prof.push([r * Math.cos(a), r * 1.3 + r * Math.sin(a)]); }
  S.lathe(b, prof, burnt ? [0.2, 0.17, 0.15] : col.map(v => 0.12 + 0.88 * v), { op: burnt ? 0.95 : 0.62, rough: 0.06, e: k * 1.2 }); S.box([b[0], b[1] + r * 0.6, b[2]], [r * 0.32, r * 0.22, r * 0.12], "steel", { bev: 0 });
  if (k > 0.02 && !burnt) S.light([b[0], b[1] + r * 1.4, b[2]], r * 0.35, col, Math.min(2.5, k)); return [b[0], b[1] + r * 2.3, b[2]]; }
LAB3D.led = { cam: { d: 6.6, yaw: 0.3, pitch: 0.4, spin: 0 }, build(p, t, S, M) {
  const Uf = [2, 2.1, 3, 3.1, 3.1][p.col] || 2, tint = [[0.9, 0.28, 0.3], [0.96, 0.77, 0.1], [0.18, 0.75, 0.44], [0.23, 0.51, 0.96], [0.96, 0.96, 0.94]][p.col] || [0.9, 0.28, 0.3], rev = p.way === 1;
  const I = rev ? 0 : M.ledI(p.U, Uf, p.R), mA = I * 1000, burnt = rev ? p.U > 5 : mA > 30, Pr = I * I * p.R;
  S.floor(6, 0);
  S.step("稳压电源", "先把直流稳压电源放在左边。开机前把电压旋钮拧到最小，输出先关着，等全部接好再通电。");
  const ps = L3a_psu(S, [-1.9, 0, 0.1], S.building ? "" : p.U < 10 ? p.U.toFixed(2) : p.U.toFixed(1), S.building ? "" : (burnt ? 0 : I).toFixed(3)), bc = [0.85, 0, 0.75];
  S.step("面包板", "再把面包板放在右边。板上一排排小孔，同一小排的孔在下面是连通的，元件的脚插进去就接上了，不用焊接。");
  const top = L3a_breadboard(S, bc, 3.0, 1.8);
  S.step("限流电阻", "然后插上限流电阻。没有它，电流会一下子冲得很大，LED 马上就烧坏；电阻上的色环表示它的阻值。");
  const ra = [-0.05, top + 0.14, bc[2] - 0.29], rb = [0.85, top + 0.14, bc[2] - 0.29]; S.rod([ra[0], top, ra[2]], ra, 0.008, "tin", { bev: 0 }); S.rod([rb[0], top, rb[2]], rb, 0.008, "tin", { bev: 0 });
  const hot = Pr > 0.25; L3P.resistor(S, ra, rb, p.R, hot && !S.building ? L3a_cl(Pr / 1.2, 0.35, 1) : 0);
  S.step("LED 灯", "接着把 LED 插在电阻右边。它的两只脚不一样长：长脚是正极，要和电阻插在同一排；短脚是负极。插反了它就不亮。");
  const lp = [1.0, top, bc[2] - 0.29], g = L3a_cl(mA / 20, 0, 1), lit = !burnt && mA > 0.05, head = L3a_led(S, lp, tint, lit && !S.building ? 0.25 + 1.6 * g : 0, 1.3, burnt && !S.building, rev);
  S.step("导线", "现在接线，电源要关着：红线从电源正极接到电阻的另一头，黑线从电源负极接到 LED 短脚那一排。");
  const RED = [0.75, 0.1, 0.08], BLK = [0.12, 0.12, 0.13], wp = L3a_lead(S, ps.plus, [ra[0], top, ra[2] + 0.1], RED, 0.35), wm = L3a_lead(S, ps.minus, [1.15, top, bc[2] + 0.11], BLK, 0.55);
  S.step("通电", "检查无误后打开电源，慢慢把电压调上去：电流流过电阻和 LED，LED 亮起来。电流越大越亮，但超过它能承受的电流，就会冒烟烧坏。");
  if (hot) for (let j = 0; j < 3; j++) { const pts = []; for (let i = 0; i <= 8; i++) { const f = i / 8; pts.push([0.2 + j * 0.2 + 0.04 * Math.sin(f * 8 + t * 5 + j), top + 0.25 + f * 0.6, ra[2]]); } S.path(pts, 0.01, "hot", { a: 0.35, fade: 1 }); }
  if (burnt) L3a_smoke(S, [lp[0], head[1] - 0.05, lp[2]], t, 3, 1.0, 1);
  if (I > 0 && !burnt) { const sp = t * L3a_cl(mA * 0.05, 0.08, 2.5); L3a_flow(S, wp, 0.3, sp, 0.028); L3a_flow(S, [ra, rb, [lp[0] - 0.07, top + 0.4, lp[2]], [lp[0] + 0.07, top + 0.4, lp[2]]], 0.3, sp, 0.028); L3a_flow(S, wm.slice().reverse(), 0.3, sp, 0.028); }
  S.label([ps.plus[0] - 0.55, 0.47, 0.12], "+" + L3fmt(p.U) + " V", "hot"); S.label(head, "电流 " + L3fmt(mA, 1) + " mA", burnt ? "bad" : lit ? "gold" : "dim");
  const st = rev ? (burnt ? ["接反，反向击穿", "bad"] : ["接反了，不亮", "gold"]) : p.U <= Uf ? ["电压不够，不亮", "gold"] : burnt ? ["烧了", "bad"] : Pr > 0.25 ? ["电阻发烫", "gold"] : mA > 20 ? ["超过 20 mA", "gold"] : null;
  if (st) S.label([(ra[0] + rb[0]) / 2, top + 0.2, ra[2]], st[0], st[1]);
  return { at: [-0.1, 0.5, 0.45] }; } };

/* ---- 晶体管（MOSFET）: a cut-open MOSFET die as in a textbook: silicon substrate, the two n-type wells (source and drain),
   the thin gate oxide, the polysilicon gate and aluminium contacts with gold bond wires, on a copper heat spreader. When the
   gate is above the threshold the channel (electrons, drawn as a glowing sheet) forms under the oxide, thinning toward the
   drain and pinched off in saturation; electrons run through it. Beside it a curve tracer shows the output curves ---- */
LAB3D.mosfet = { cam: { d: 9.4, yaw: 0.25, pitch: 0.36, spin: 0 }, build(p, t, S, M) {
  const I = M.mosId(p.vgs, p.vds, p.vth, p.k), ov = p.vgs - p.vth, Pw = I * p.vds, hot = Pw > 100, sat = ov > 0 && p.vds >= ov, Imax = Math.max(1e-9, M.mosId(5, 5, p.vth, p.k)), cx = -1.75, cz = 0.55;
  S.floor(6.5, 0);
  S.step("铜散热片", "这是把一只晶体管的芯片放大很多倍、切开来看的教学模型。先放一块铜散热片当底座，晶体管工作时会发热，铜导热快，能把热带走。");
  S.box([cx, 0.06, cz], [1.55, 0.06, 0.95], "copper", { bev: 0.02 });
  const Y = 0.95, sub = [0.6, 0.61, 0.66], well = [0.34, 0.44, 0.7];
  S.step("硅衬底", "再在铜片上放一大块硅衬底，它是 p 型硅，整个晶体管都做在它上面。");
  S.box([cx, 0.12 + (Y - 0.12) / 2, cz], [1.3, (Y - 0.12) / 2, 0.75], sub, { metal: 0.35, rough: 0.42, bev: 0.02 });
  S.step("源极和漏极", "然后在衬底上面的左右两头，各做出一块掺了杂质的 n 型区：左边叫源极，右边叫漏极，电子要从源极跑到漏极去。", { at: [cx - 0.86, Y - 0.05, cz + 0.5] });
  for (const s of [-1, 1]) S.box([cx + s * 0.86, Y - 0.14, cz], [0.42, 0.14 + 0.003, 0.753], well, { metal: 0.3, rough: 0.38, bev: 0.004 });
  S.step("栅氧化层", "接着在源极和漏极中间的表面上，盖一层极薄的二氧化硅。它是绝缘的，像一层透明的玻璃，电流过不去。");
  S.box([cx, Y + 0.015, cz], [0.48, 0.015, 0.72], "glass", { color: [0.7, 0.85, 0.92], op: 0.55, bev: 0.002 });
  S.step("栅极", "现在在氧化层上面盖上多晶硅做的栅极。它和下面的硅不相通，只靠电压隔着氧化层去吸引电子。");
  S.box([cx, Y + 0.1, cz], [0.44, 0.07, 0.7], [0.62, 0.4, 0.34], { rough: 0.45, bev: 0.008 });
  /* gold bond wires from the three contacts to the three leads at the back */
  S.step("电极和金线", "再在源极、栅极和漏极上各做一块铝电极，用细细的金线连到后面的三只引脚上，外面的电路就从这三只脚接进来。");
  S.box([cx, Y + 0.2, cz], [0.28, 0.03, 0.42], "alu", { bev: 0.008 }); for (const s of [-1, 1]) S.box([cx + s * 0.95, Y + 0.035, cz], [0.24, 0.035, 0.42], "alu", { bev: 0.008 });
  for (const [xa, ya, xl] of [[cx - 0.95, Y + 0.07, cx - 0.9], [cx, Y + 0.23, cx], [cx + 0.95, Y + 0.07, cx + 0.9]]) { const a = [xa, ya, cz - 0.1], b = [xl, 0.07, cz - 1.25];
    S.path(L3a_arc(a, b, 0.45, 12), 0.012, "gold", { ov: false }); S.box([xl, 0.035, cz - 1.25], [0.09, 0.035, 0.09], "tin", { bev: 0.01 }); S.box([xl, 0.02, cz - 1.75], [0.05, 0.02, 0.45], "tin", { bev: 0.008 }); }
  /* the curve tracer: drain voltage 0…5 V across, current up; a curve for every half volt of gate, the bright one now */
  S.step("曲线测试仪", "然后在右边放一台曲线测试仪。它给晶体管加上电压，量出电流，在屏幕上画出电流随漏极电压变化的曲线。");
  const sc = L3a_scope(S, 1.5, -0.45, 2.4, 1.6), top = Math.max(1, M.mosId(Math.max(p.vgs, 2.5), 5, p.vth, p.k) * 1.15), Q = (vd, i) => sc.P(vd / 5, L3a_cl(i / top, 0, 1)), fam = [];
  S.step("加电压", "最后给栅极和漏极加上电压：栅极电压超过开启电压，氧化层下面就聚起一层电子，连成导电的沟道，电子从源极流到漏极。", { at: [cx, Y - 0.02, cz + 0.6] });
  /* the channel: its thickness follows the local overdrive, pinched near the drain in saturation */
  if (ov > 0) { const ve = Math.min(p.vds, ov), th = 0.015 + 0.05 * Math.min(1, ov / 3);
    for (let i = 0; i < 12; i++) { const s = (i + 0.5) / 12, loc = Math.sqrt(Math.max(0, ov * ov - s * (2 * ov * ve - ve * ve))) / ov, h = Math.max(0.004, th * loc); S.box([cx - 0.44 + 0.88 * s, Y - h, cz + 0.02], [0.88 / 24 + 0.002, h, 0.735], "mint", { ov: true, a: 0.55 }); }
    if (I > 0) { const rnd = M.rng(3), v = 0.3 + 1.5 * Math.min(1, I / Imax); for (let i = 0; i < 14; i++) { const ph = rnd(), zz = cz + (rnd() - 0.5) * 1.3, f = (t * v * 0.5 + ph) % 1; S.ball([cx - 0.95 + 1.9 * f, Y - 0.03, zz], 0.03, "ink", { ov: true }); } } }
  if (hot) for (let j = 0; j < 4; j++) { const pts = []; for (let i = 0; i <= 8; i++) { const f = i / 8; pts.push([cx - 0.6 + j * 0.4 + 0.05 * Math.sin(f * 8 + t * 5 + j), Y + 0.3 + f * 0.8, cz]); } S.path(pts, 0.012, "bad", { a: 0.4, fade: 1 }); }
  S.label([cx, Y + 0.22, cz + 0.3], ov <= 0 ? "截止（断开）" : sat ? "饱和区" : "线性区", ov <= 0 ? "dim" : "mint");
  for (let v = Math.ceil(p.vth * 2) / 2 + 0.5; v <= 5; v += 0.5) for (let i = 0; i < 40; i++) fam.push(Q(5 * i / 40, M.mosId(v, 5 * i / 40, p.vth, p.k)), Q(5 * (i + 1) / 40, M.mosId(v, 5 * (i + 1) / 40, p.vth, p.k)));
  for (let i = 0; i < 40; i++) { const a = 5 * i / 40, b = 5 * (i + 1) / 40; if (p.k / 2 * a * a <= top) fam.push(Q(a, p.k / 2 * a * a), Q(b, p.k / 2 * b * b)); }
  if (fam.length) S.lines(fam, [0.35, 0.7, 0.55], { a: 0.55 }); const cur = []; for (let i = 0; i <= 50; i++) { const vd = 5 * i / 50; cur.push(Q(vd, M.mosId(p.vgs, vd, p.vth, p.k))); } S.path(cur, sc.r * 1.4, "gold");
  const pt = Q(p.vds, I); S.ball(pt, sc.r * 3.5, hot ? "bad" : "hot", { ov: true });
  S.label(pt, hot ? "过热 " + L3fmt(Pw) + " mW" : "电流 " + L3fmt(I) + " mA", hot ? "bad" : "gold");
  return { at: [0.35, 0.95, 0.1] }; } };

/* ---- 采样与混叠: a bicycle wheel spinning at the signal's frequency with a red reflector on its rim, lit by a strobe that
   takes three photos a second: the wheel is drawn where each photo catches it, so it seems to turn at the alias frequency.
   The oscilloscope shows the true signal, the samples, and (when sampled too slowly) the false slower wave through them ---- */
LAB3D.sampling = { cam: { d: 9.8, yaw: 0.3, pitch: 0.2, spin: 0 }, build(p, t, S, M) {
  const f = p.f, fs = p.fs, fa = f - fs * Math.round(f / fs), bad = fs < 2 * f, edge = Math.abs(fs - 2 * f) < 1e-9, T = Math.min(1, 12 / f), tw = 2 * Math.PI;
  S.floor(6.5, 0); const xw = -2.2, cy = 1.45, zw = 0.35, R = 1.0;
  /* the wheel on its fork, turned to where the last photo caught it */
  const m = Math.floor(t * 3), th = tw * ((f * m / fs) % 1);
  S.step("车轮支架", "先把铁底座放在左边，上面竖着两根镀铬的叉杆，像自行车的前叉一样，用来夹住车轮的轴。");
  S.box([xw, 0.04, zw], [0.55, 0.04, 0.4], "iron", { bev: 0.015 });
  for (const s of [-1, 1]) S.rod([xw, cy, zw + s * 0.16], [xw + s * 0.02, 0.08, zw + s * 0.34], 0.03, "chrome");
  S.step("自行车轮", "再把自行车轮的轴卡进叉杆顶上，拧紧两头的螺母，用手拨一下，能顺顺地转。轮圈上贴着一个红色反光片，待会儿就盯着它看。");
  S.lathe([xw, cy, zw - 0.045], [[R * 0.9, 0.01], [R * 0.95, 0], [R, 0.02], [R, 0.07], [R * 0.95, 0.09], [R * 0.9, 0.08]], "tire", { axis: [0, 0, 1], seg: 64 });
  S.lathe([xw, cy, zw - 0.035], [[R * 0.82, 0.01], [R * 0.9, 0], [R * 0.9, 0.07], [R * 0.82, 0.06]], "alu", { axis: [0, 0, 1], seg: 64 }); S.rod([xw, cy, zw - 0.17], [xw, cy, zw + 0.17], 0.05, "chrome");
  for (let k = 0; k < 16; k++) { const b = th + k * tw / 16, s = k % 2 ? 1 : -1; S.rod([xw + Math.cos(b) * 0.05, cy + Math.sin(b) * 0.05, zw + s * 0.06], [xw + Math.cos(b) * R * 0.83, cy + Math.sin(b) * R * 0.83, zw], 0.007, "steel", { bev: 0 }); }
  S.box([xw + Math.cos(th) * R * 0.62, cy + Math.sin(th) * R * 0.62, zw + 0.02], [0.08, 0.035, 0.012], [0.8, 0.08, 0.06], { rz: th, rough: 0.2, e: 0.1 });
  /* the strobe lamp on the bench, flashing at each photo */
  const sl = [-0.75, 0.55, 1.45], fl = Math.exp(-((t * 3) % 1) * 9), sd = [xw - sl[0], cy - sl[1], zw - sl[2]], sn = Math.hypot(...sd), su = sd.map(v => v / sn), at = k => sl.map((v, i) => v + su[i] * k);
  S.step("频闪灯", "然后把频闪灯放在右前方，灯头斜着对准车轮。它会按固定的快慢一下一下地闪，每闪一下，就像给车轮拍了一张照片。");
  S.lathe([sl[0], 0, sl[2]], [[0, 0], [0.2, 0], [0.2, 0.03], [0.05, 0.05], [0, 0.05]], "iron", { seg: 32 }); S.rod([sl[0], 0.05, sl[2]], [sl[0], sl[1] - 0.1, sl[2]], 0.022, "chrome"); S.box([sl[0], sl[1] - 0.1, sl[2]], [0.05, 0.05, 0.05], "black", { bev: 0.015 });
  S.lathe(at(-0.28), [[0, 0], [0.13, 0], [0.14, 0.03], [0.14, 0.26], [0.12, 0.28], [0, 0.28]], [0.78, 0.79, 0.81], { axis: su, seg: 36, rough: 0.4 });
  S.lathe(at(0), [[0.1, 0], [0.18, 0.08], [0.24, 0.14], [0.245, 0.15], [0.235, 0.15], [0.17, 0.09], [0.09, 0.01]], "chrome", { axis: su, seg: 40 });
  /* the oscilloscope: the signal, the samples on it, and the alias through them */
  S.step("示波器", "接着在后面放一台示波器，屏幕朝着你。它把车轮的转动画成一条波，再把每次闪光采到的那一点标出来。");
  const sc = L3a_scope(S, 1.35, -0.4, 2.5, 1.6), Q = (tt, v) => sc.P(tt / T, 0.5 + 0.4 * v), N = L3a_cl(Math.ceil(f * T * 26), 80, 340), sig = [];
  S.step("转动车轮，开灯", "最后让车轮转起来，再打开频闪灯，注意别一直盯着闪光看。闪得够快，看到的就是真的转动；闪得太慢，车轮看起来会变慢，甚至倒着转，这就叫混叠。");
  S.ball(at(0.06), 0.06, "glass", { color: [0.95, 0.97, 1], op: 0.7, e: 2.2 * fl }); S.light(at(0.07), 0.035, [0.9, 0.95, 1], 0.15 + 1.4 * fl);
  for (let i = 0; i <= N; i++) { const tt = T * i / N; sig.push(Q(tt, Math.sin(tw * f * tt))); } S.path(sig, sc.r, "gold", { a: 0.6 });
  if (bad || edge) { const n2 = L3a_cl(Math.ceil(Math.abs(fa) * T * 26), 40, 200), al = []; for (let i = 0; i <= n2; i++) { const tt = T * i / n2; al.push(Q(tt, Math.sin(tw * fa * tt))); } S.path(al, sc.r * 1.5, "bad"); }
  const stems = []; for (let n = 0; n <= fs * T + 1e-9 && n < 120; n++) { const tt = n / fs, q = Q(tt, Math.sin(tw * f * tt)); S.ball(q, sc.r * 2.6, bad ? "bad" : "mint", { ov: true }); stems.push(Q(tt, 0), q); } S.lines(stems, bad ? "bad" : "mint", { a: 0.35 });
  S.label([xw, cy + R + 0.1, zw], Math.abs(fa) < 0.005 ? "看起来静止" : "看起来 " + L3fmt(Math.abs(fa)) + " Hz" + (fa < 0 ? " 倒转" : ""), bad || edge ? "bad" : "mint");
  S.label(sc.P(0.75, 0.9), edge ? "临界：每周期 2 个点" : "每周期 " + L3fmt(fs / f) + " 个点", edge ? "gold" : bad ? "bad" : "ink");
  return { at: [0.5, 1.2, 0.2] }; } };

/* ---- 声音的叠加与拍: two studio monitors, each playing one tone, and a microphone between them wired to an oscilloscope:
   the two tones on top, their sum below with its swelling envelope. A level meter on the scope swings with the beat
   (steady when the beat is too fast to follow). Thin arcs: the sound leaving each speaker ---- */
LAB3D.beats = { cam: { d: 10.0, yaw: 0.2, pitch: 0.26, spin: 0 }, build(p, t, S, M) {
  const fb = Math.abs(p.f1 - p.f2), span = fb > 0 && fb <= 40 ? Math.min(2, 3 / fb) : 0.03, fm = (p.f1 + p.f2) / 2, C = Math.min(fm * span, 36), fc = C / span, f1 = fc + (p.f1 - fm), f2 = fc + (p.f2 - fm), tw = 2 * Math.PI;
  /* when the true tone has too many waves to draw, the drawn tone is slowed; the difference (the beat) is kept exact */
  const tau = u => u * span + t * span / 6; S.floor(6.5, 0);
  S.step("两只音箱", "先把两只音箱分别放在左右两边，喇叭斜着朝向中间。每只音箱只放一个音，两个音的高低只差一点点。", { at: [-2.75, 0.75, 0.35] });
  const sp = [[-2.75, 0.35, 0.5, p.f1, "mint"], [2.75, 0.35, -0.5, p.f2, "blue"]].map(([x, z, ry, fr, c]) => ({ ...L3a_speaker(S, [x, 0, z], ry, 0.012 * Math.sin(t * 40 + x)), fr, c }));
  const mic = [0.15, 0, 1.25];
  S.step("麦克风", "再在两只音箱中间靠前的地方立一支麦克风，网罩朝上，离两只音箱差不多远，这样两个声音它都能收到。");
  S.lathe(mic, [[0, 0], [0.22, 0], [0.22, 0.03], [0.05, 0.05], [0, 0.05]], "iron", { seg: 32 }); S.rod([mic[0], 0.05, mic[2]], [mic[0], 1.05, mic[2]], 0.022, "chrome");
  S.lathe([mic[0], 1.05, mic[2]], [[0.02, 0], [0.035, 0], [0.045, 0.22], [0.06, 0.26], [0, 0.26]], "black", { seg: 24 }); S.ball([mic[0], 1.36, mic[2]], 0.075, "steel", { rough: 0.55 });
  S.step("示波器", "然后在后面放一台示波器，屏幕朝着你。上面两条线是两个音各自的波形，下面一条是两个音合在一起的样子。");
  const sc = L3a_scope(S, -0.35, -0.65, 2.4, 1.6);
  /* the level meter on top of the scope: its needle follows the loudness (a real meter cannot follow more than about 12 swings a second) */
  S.step("音量表", "接着在示波器顶上放一只音量表，放稳。它的指针会跟着声音的强弱，一会儿摆高，一会儿落低。");
  const lv = fb === 0 ? 1 : fb > 12 ? 2 / Math.PI : Math.abs(Math.cos(Math.PI * fb * t)), mx = 1.55; S.box([mx, sc.top + 0.32, -0.85], [0.42, 0.32, 0.22], [0.72, 0.73, 0.74], { rough: 0.45, bev: 0.03 }); L3P.gauge(S, [mx, sc.top + 0.33, -0.56], 0.25, 0.1 + 0.75 * lv, 0.8);
  S.step("麦克风线", "现在用信号线把麦克风接到示波器的第一个输入口，插头插到底，再拧紧。线贴着桌面走，别绊着。");
  L3P.wire(S, [[mic[0] + 0.1, 0.02, mic[2]], [0.3, 0.02, 0.6], [sc.bnc[0][0], 0.02, 0.1], sc.bnc[0]], [0.12, 0.12, 0.13], 0.018);
  S.step("放音", "最后先把音量调小，再让两只音箱同时放音。两个音高低差得越少，声音一强一弱地起伏就越慢，这种起伏就叫拍。");
  /* sound leaving each speaker toward the microphone */
  for (const s of sp) { const fwd = Math.atan2(s.ax[0], s.ax[2]); for (let j = 0; j < 3; j++) { const fr = (t * 0.7 + j / 3) % 1, rad = 0.45 + fr * 1.7, arc = [];
    for (let i = 0; i <= 14; i++) { const a = fwd + (i / 14 - 0.5) * 1.6; arc.push([s.woofer[0] + Math.sin(a) * rad, s.woofer[1], s.woofer[2] + Math.cos(a) * rad]); } S.path(arc, 0.012, s.c, { a: 0.6 * (1 - fr) }); } }
  /* the screen: tone 1 and tone 2 on top, their sum and its envelope below */
  const one = (fr, v0) => { const L = []; let prev = null; for (let i = 0; i <= 260; i++) { const u = i / 260, q = sc.P(u, v0 + 0.07 * Math.sin(tw * fr * tau(u))); if (prev) L.push(prev, q); prev = q; } return L; };
  S.lines(one(f1, 0.84), "mint", { a: 0.9 }); S.lines(one(f2, 0.63), "blue", { a: 0.9 });
  const sum = []; for (let i = 0; i <= 360; i++) { const u = i / 360, v = tau(u); sum.push(sc.P(u, 0.27 + 0.1 * (Math.sin(tw * f1 * v) + Math.sin(tw * f2 * v)))); } S.path(sum, sc.r * 1.2, "gold");
  if (fb > 0 && fb <= 40) for (const sg of [1, -1]) { const env = []; for (let i = 0; i <= 80; i++) { const u = i / 80; env.push(sc.P(u, 0.27 + sg * 0.2 * Math.abs(Math.cos(Math.PI * fb * tau(u))))); } S.path(env, sc.r, "hot", { a: 0.8 }); }
  for (const s of sp) S.label([s.woofer[0], s.woofer[1] + 0.45, s.woofer[2]], L3fmt(s.fr) + " Hz", s.c);
  S.label(sc.P(0.5, 0.47), fb === 0 ? "完全一致，没有拍" : fb > 20 ? "听成两个音" : "每秒强弱 " + L3fmt(fb) + " 次", fb > 20 ? "gold" : "hot");
  return { at: [0, 1.2, 0.2] }; } };

/* ---- 放射性衰变: the same 400 atoms as the flat drawing, as small beads in a glass petri dish: the ones still unstable are
   uranium-glass green, the decayed ones dull grey lead. The newest decays shoot out a particle; a Geiger counter's probe lies by
   the dish, its needle and click lamp following how many are left. Behind, the decay curve on graph paper ---- */
LAB3D.decay = { cam: { d: 8.4, yaw: 0.3, pitch: 0.42, spin: 0 }, build(p, t, S, M) {
  const T = [5730, 8.02, 30.2, 5.27, 4.47e9][p.iso] || 5730, unit = p.iso === 1 ? "天" : "年", seed = p.seed || 1, rnd = M.rng(1000 + seed), rp = M.rng(77), dc = [-0.95, 0, 0.45], Rd = 1.12, pts = [], cols = [], fresh = [];
  let left = 0; S.floor(6, 0);
  S.step("培养皿", "先把一个干净的玻璃培养皿放在实验台中间，皿底要平，放稳。");
  S.lathe(dc, [[0, 0], [1.3, 0], [1.33, 0.02], [1.33, 0.16], [1.315, 0.168], [1.3, 0.16], [1.3, 0.026], [0, 0.026]], "glass", { seg: 64 });
  S.step("原子小珠", "再往皿里平铺四百颗小珠，每一颗代表一个放射性原子：绿的还没衰变，灰的已经变成了稳定的铅。真的放射源不能用手碰，要用镊子夹。");
  for (let i = 0; i < 400; i++) { const life = -Math.log2(1 - rnd()), alive = life > p.h, rr = Rd * Math.sqrt((i + 0.5) / 400), a = i * 2.39996, q = [rr * Math.cos(a), 0.072, rr * Math.sin(a)], w = 0.92 + 0.08 * Math.sin(i * 7.31);
    pts.push(q); cols.push(alive ? [0.52 * w, 0.84 * w, 0.3 * w] : [0.4 * w, 0.41 * w, 0.44 * w]); if (alive) left++; else if (life > p.h - 0.25 && fresh.length < 12) fresh.push(q); }
  S.mesh(dc, L3a_beads("L3a_atoms" + seed + ":" + (+p.h).toFixed(4), pts, 0.046, cols), [1, 1, 1], { rough: 0.22 });
  /* the Geiger counter: a yellow case with its dial, a knob, the click lamp, a handle; the probe on a cable beside the dish */
  S.step("盖革计数器", "然后把黄色的盖革计数器放在右边。射线看不见，它却能数出来：每飞来一个粒子，它就咔嗒响一声，小红灯闪一下。");
  const gc = [1.55, 0, 0.75], act = left / 400, ck = !S.building && M.rng(Math.floor(t * 18) + 7)() < 0.6 * act; S.box([gc[0], 0.34, gc[2]], [0.5, 0.3, 0.3], [0.84, 0.66, 0.2], { rough: 0.45, bev: 0.04 });
  S.path([[gc[0] - 0.32, 0.62, gc[2]], [gc[0] - 0.28, 0.85, gc[2]], [gc[0] + 0.28, 0.85, gc[2]], [gc[0] + 0.32, 0.62, gc[2]]], 0.035, [0.2, 0.2, 0.21], { ov: false, cap: true });
  L3P.gauge(S, [gc[0] - 0.12, 0.38, gc[2] + 0.35], 0.21, act * 0.85 + 0.015 * Math.sin(t * 13), 0.8); L3a_knob(S, [gc[0] + 0.3, 0.26, gc[2] + 0.3], 0.06);
  S.rod([gc[0] + 0.3, 0.48, gc[2] + 0.29], [gc[0] + 0.3, 0.48, gc[2] + 0.31], 0.035, ck ? [1, 0.2, 0.1] : [0.35, 0.08, 0.06], { e: ck ? 2.5 : 0, bev: 0 });
  S.step("探头和电缆", "接着把计数器的探头平放在培养皿旁边，探头口对着小珠，尾巴上的电缆接回计数器。");
  const pa = [1.0, 0.06, 1.55], pm = [0.72, 0.06, 1.38], pb = [0.42, 0.06, 1.2]; S.rod(pa, pm, 0.055, [0.2, 0.2, 0.21]); S.rod(pm, pb, 0.05, "alu"); S.rod(pb, [0.37, 0.06, 1.17], 0.045, "steel");
  L3P.wire(S, [[1.05, 0.06, 1.58], [1.3, 0.03, 1.6], [1.75, 0.03, 1.3], [gc[0] + 0.5, 0.2, gc[2] + 0.1]], [0.15, 0.15, 0.16], 0.02);
  /* the decay curve on graph paper: 0…10 half-lives across, 100 % high; the point is this batch */
  S.step("衰变曲线纸", "再在后面立起一张坐标纸，上面画好了理论上的衰变曲线：每过一个半衰期，剩下的原子就少一半。");
  const pc = [1.25, 1.5, -0.85], fz = L3a_paper(S, pc, 2.6, 1.6), X = h => pc[0] - 1.15 + h / 10 * 2.3, Yv = v => pc[1] - 0.68 + v / 100 * 1.36, curve = []; for (let i = 0; i <= 60; i++) { const h = 10 * i / 60; curve.push([X(h), Yv(100 * Math.pow(2, -h)), fz + 0.01]); }
  S.lines([[X(0), Yv(0), fz + 0.005], [X(10), Yv(0), fz + 0.005], [X(0), Yv(0), fz + 0.005], [X(0), Yv(100), fz + 0.005]], [0.15, 0.15, 0.16], { a: 0.9 }); S.path(curve, 0.016, [0.3, 0.42, 0.75]);
  S.step("开始计数", "最后打开计数器开始计数。时间一长，原子一个个衰变，飞出粒子；剩下的越少，咔嗒声越稀。曲线上那个亮点，就是这一批实际剩下多少。", { at: [dc[0], 0.35, dc[2]] });
  for (const q of fresh) { const a = rp() * 6.283, b = 0.4 + rp() * 0.6, s = Math.sqrt(1 - b * b), f = (t * 0.8 + rp()) % 1, d0 = 0.1 + f * 1.4, d1 = d0 + 0.25, P0 = [dc[0] + q[0], dc[1] + q[1], dc[2] + q[2]];
    S.path([[P0[0] + Math.cos(a) * s * d0, P0[1] + b * d0, P0[2] + Math.sin(a) * s * d0], [P0[0] + Math.cos(a) * s * d1, P0[1] + b * d1, P0[2] + Math.sin(a) * s * d1]], 0.014, "gold", { a: 1 - f * 0.8 }); }
  if (ck) S.light([gc[0] + 0.3, 0.48, gc[2] + 0.33], 0.02, [1, 0.25, 0.1], 1);
  const hh = L3a_cl(p.h, 0, 10), bq = [X(hh), Yv(left / 4), fz + 0.02]; S.ball(bq, 0.05, "hot", { ov: true }); S.lines([[bq[0], Yv(0), fz + 0.01], bq], "hot", { a: 0.7 });
  const th = 400 * Math.pow(2, -p.h), yrs = p.h * T, ys = yrs >= 1e8 ? L3fmt(yrs / 1e8) + " 亿" : L3fmt(yrs) + " ";
  S.label([dc[0], 0.12, dc[2] + 0.4], "剩 " + left + " 个（理论 " + L3fmt(th, 1) + "）", th < 8 ? "gold" : "mint"); S.label(bq, "过了 " + ys + unit, "hot");
  return { at: [0.25, 0.75, 0.2] }; } };

/* ---- 光电效应: a glass vacuum phototube on its bakelite base: a curved cathode of the chosen metal and a thin anode wire in
   front of it. A lamp with a colour filter shines on the cathode (photons as little wave packets); if one photon has enough
   energy, electrons fly to the anode and the microammeter reads a current that grows with the light. On the left, the energy
   of one photon against the metal's work function ---- */
LAB3D.photo = { cam: { d: 9.0, yaw: 0.25, pitch: 0.22, spin: 0 }, build(p, t, S, M) {
  const Wk = [2.14, 2.36, 4.33, 4.65, 5.65][p.metal] || 2.36, E = M.photon(p.nm), ke = E - Wk, cc = M.wavelengthColor(p.nm).map(v => v / 255), lift = Math.max(0.35, ...cc), col = cc.map(v => Math.min(1, v / lift * 0.9 + 0.08));
  const MET = [[0.86, 0.78, 0.55], [0.84, 0.84, 0.82], [0.7, 0.74, 0.8], [0.96, 0.64, 0.5], [0.82, 0.82, 0.8]][p.metal] || [0.84, 0.84, 0.82], tc = [-0.25, 0, 0.15], lamp = [2.55, 1.45, 1.35];
  S.floor(6, 0); const phL = Math.atan2(lamp[2] - tc[2], lamp[0] - tc[0]), ca = phL + Math.PI, cy0 = 0.95, cy1 = 2.05, rc = 0.5;
  S.step("光电管", "先把光电管立在中间。它是抽成真空的玻璃管：里面弯弯的金属片是阴极，正中那根细金属杆是阳极。拿的时候握住底座，别碰玻璃。");
  S.lathe(tc, [[0, 0], [0.44, 0], [0.45, 0.03], [0.45, 0.24], [0.38, 0.32], [0, 0.32]], [0.32, 0.2, 0.12], { seg: 40, rough: 0.35 });
  const env = [[0.3, 0.3]]; for (let j = 1; j <= 7; j++) { const a = j / 7 * Math.PI / 2; env.push([0.3 + 0.42 * Math.sin(a), 0.3 + 0.75 * (1 - Math.cos(a))]); }
  for (let j = 1; j <= 8; j++) { const a = j / 8 * Math.PI / 2; env.push([0.72 * Math.cos(a), 1.85 + 0.8 * Math.sin(a)]); } env.splice(env.length - 1, 0, [0.03, 2.7], [0.02, 2.76]); env[env.length - 1] = [0, 2.78];
  S.lathe(tc, env, "glass", { seg: 48 });
  S.param([tc[0], cy0, tc[2]], (u, v) => { const a = ca + (u - 0.5) * 2.6; return [rc * Math.cos(a), v * (cy1 - cy0), rc * Math.sin(a)]; }, 24, 1, MET, { key: "L3a_cathode", metal: 1, rough: 0.25 });
  S.rod([tc[0], 0.3, tc[2]], [tc[0], 2.15, tc[2]], 0.022, "steel"); S.rod([tc[0] + rc * Math.cos(ca), 0.3, tc[2] + rc * Math.sin(ca)], [tc[0] + rc * Math.cos(ca), cy0, tc[2] + rc * Math.sin(ca)], 0.015, "steel");
  /* the lamp: a grey housing with fins, the coloured filter at its front; the beam to the cathode */
  const d = [tc[0] + rc * 0.6 * Math.cos(ca) - lamp[0], 1.5 - lamp[1], tc[2] + rc * 0.6 * Math.sin(ca) - lamp[2]], Ld = Math.hypot(...d), un = d.map(v => v / Ld), back = lamp.map((v, i) => v - un[i] * 0.55);
  S.step("光源和滤光片", "再把光源放在右前方，灯口斜着对准阴极，拧紧灯架。灯口装一片滤光片，只让一种颜色的光通过，换一片就换一种颜色。", { at: lamp });
  S.lathe([back[0], 0, back[2]], [[0, 0], [0.25, 0], [0.25, 0.04], [0, 0.05]], "iron", { seg: 32 }); S.rod([back[0], 0, back[2]], back, 0.035, "chrome");
  S.lathe(back, [[0, 0], [0.24, 0], [0.26, 0.05], [0.26, 0.5], [0.22, 0.55], [0, 0.55]], [0.4, 0.41, 0.43], { axis: un, seg: 40, rough: 0.4 }); for (let j = 1; j < 5; j++) S.lathe(back.map((v, i) => v + un[i] * j * 0.1), [[0.25, 0], [0.31, 0.01], [0.31, 0.03], [0.25, 0.04]], [0.4, 0.41, 0.43], { axis: un, seg: 40 });
  S.lathe(lamp, [[0.2, 0], [0.2, 0.03], [0, 0.03]], "glass", { axis: un, seg: 32, color: col, op: 0.55 });
  /* the microammeter on a stand, wired to the tube's pins */
  const mc = [-1.75, 0, 1.0];
  S.step("微安表", "然后把微安表放在左前方，表盘朝着你。它非常灵敏，连极小的电流也能量出来。");
  S.box([mc[0], 0.36, mc[2]], [0.38, 0.36, 0.2], [0.72, 0.73, 0.74], { rough: 0.45, bev: 0.03 }); L3P.gauge(S, [mc[0], 0.42, mc[2] + 0.25], 0.26, ke > 0 ? 0.08 * p.I : 0, 0.9);
  S.step("导线", "接着用红线和黑线把微安表接到光电管底座的两个接脚上，接线时光源先关着。接头要插紧，不能松动。");
  L3a_lead(S, [mc[0] + 0.2, 0.72, mc[2] - 0.05], [tc[0] - 0.3, 0.18, tc[2] + 0.3], [0.75, 0.1, 0.08], 0.25, 0.02); L3a_lead(S, [mc[0] - 0.2, 0.72, mc[2] - 0.05], [tc[0] - 0.36, 0.12, tc[2] - 0.15], [0.12, 0.12, 0.13], 0.35, 0.02);
  S.step("开灯", "最后打开光源，不要直视灯光。光照到阴极上，只要一个光子的能量大过金属的逸出功，就能打出电子飞向阳极，微安表的指针就动起来。");
  S.light(lamp.map((v, i) => v + un[i] * 0.05), 0.06, L3a_mix(col, [1, 1, 1], 0.3), 0.3 + 0.06 * p.I);
  const tgt = lamp.map((v, i) => v + un[i] * (Ld - 0.05)); S.cone(tgt, lamp, 0.24, "beam", { color: L3a_mix(col, [1, 1, 1], 0.3), e: 0.1 + 0.025 * p.I });
  const rnd = M.rng(11), nP = Math.round(p.I * 2), wl = L3a_cl(p.nm / 800, 0.15, 1) * 0.3, side = [-un[2], 0, un[0]];
  for (let i = 0; i < nP; i++) { const off = [(rnd() - 0.5) * 0.3, (rnd() - 0.5) * 0.3], f = (t * 0.6 + rnd()) % 1, pk = [];
    for (let j = 0; j <= 14; j++) { const s = Math.min(Ld, f * Ld + (j / 14 - 1) * 0.6); if (s < 0) continue; const w = 0.06 * Math.sin(s / wl * 6.283), sp = s / Ld; pk.push([lamp[0] + un[0] * s + side[0] * (w + off[0] * sp), lamp[1] + un[1] * s + off[1] * sp + w * 0.3, lamp[2] + un[2] * s + side[2] * (w + off[0] * sp)]); }
    if (pk.length > 1) S.path(pk, 0.016, col); }
  if (ke > 0) { const spd = (40 + Math.sqrt(ke) * 90) / 200, re = M.rng(5); for (let i = 0; i < p.I * 3; i++) { const ph = re(), a = ca + (re() - 0.5) * 2.2, y0 = cy0 + 0.1 + re() * (cy1 - cy0 - 0.2), f = (t * spd + ph) % 1, rr = rc * (1 - f * 0.92);
    S.ball([tc[0] + rr * Math.cos(a), y0 + (re() - 0.5) * 0.15 * f, tc[2] + rr * Math.sin(a)], 0.035, "blue", { ov: true }); } }
  /* energy of one photon against the work function, as a mark beside the tube */
  const ex = -2.3, ez = -0.4, sc = 0.32, Eh = Math.min(E, 9) * sc; S.path([[ex - 0.45, Wk * sc, ez], [ex + 0.45, Wk * sc, ez]], 0.02, "ink"); S.path([[ex - 0.45, 0.02, ez], [ex + 0.45, 0.02, ez]], 0.012, "dim", { a: 0.6 });
  S.arrow([ex, 0.02, ez], [ex, Eh, ez], 0.035, col); if (ke > 0) S.path([[ex + 0.12, Wk * sc, ez], [ex + 0.12, Eh, ez]], 0.04, "blue");
  S.label([ex, Math.max(Eh, Wk * sc), ez], "光子 " + L3fmt(E) + (ke > 0 ? " ＞ " : " ≤ ") + "逸出功 " + L3fmt(Wk) + " eV", "ink");
  S.label([tc[0], 1.5, tc[2] + 0.1], ke > 0 ? "电子动能 " + L3fmt(ke) + " eV" : "打不出电子", ke > 0 ? "blue" : "bad");
  return { at: [0.1, 1.25, 0.2] }; } };

/* ---- 接近光速: a long white starship with fusion engines and radiator wings flying past, every length along its motion
   shortened by 1/γ; stars streak by. An analogue clock by the Earth and one carried by the ship: the ship's second hand
   turns γ times slower. Behind, the γ curve as a thin mark ---- */
LAB3D.relativity = { cam: { d: 9.4, yaw: 0.3, pitch: 0.18, spin: 0 }, build(p, t, S, M) {
  const G = M.gamma(Math.min(p.beta, 0.999999999999)), b = p.beta, sy = 1.7, L0 = 3.4, k = 1 / G, X = dx => dx * k, w = 1.05;
  /* the Earth with its clock: the Earth's second hand turns at w */
  S.step("地球和地上的钟", "这是一个太空里的教学模型。先在左边摆一个地球，在它上方挂一只钟，这只钟走的是留在地球上的人的时间。");
  L3P.planet(S, [-3.0, 0.65, 0.9], 0.62, "earth", t * 0.2); L3a_clock(S, [-3.0, 2.05, 0.9], 0.48, t * w);
  /* the ship, built along +x from its tail and shrunk along x by 1/γ */
  S.step("飞船船身", "再把白色的飞船船身横着摆在中间，船头朝右。靠近船头那一圈深色的是驾驶舱的窗，侧面一排小黑点是舷窗。");
  const tail = [X(-L0 / 2), sy, 0], ax = { axis: [1, 0, 0], s: [1, k, 1] }, hull = [[0, 0], [0.2, 0], [0.27, 0.12], [0.3, 0.45], [0.3, 2.35], [0.27, 2.75], [0.19, 3.08], [0.09, 3.32], [0, L0]];
  S.lathe(tail, hull, L3a_WHITE, { ...ax, seg: 40, rough: 0.32 }); for (const [x0, x1] of [[0.55, 0.65], [1.6, 1.72]]) S.lathe([X(-L0 / 2 + x0), sy, 0], [[0.305, 0], [0.305, x1 - x0]], [0.36, 0.37, 0.4], { ...ax, seg: 40 });
  S.lathe([X(-L0 / 2 + 2.62), sy, 0], [[0.276, 0], [0.285, 0.05], [0.25, 0.32], [0.22, 0.4]], [0.06, 0.08, 0.11], { ...ax, seg: 40, rough: 0.06 });
  for (let j = 0; j < 5; j++) S.blob([X(-L0 / 2 + 2.0 + j * 0.12), sy + 0.12, 0.27], [X(0.03), 0.03, 0.012], [0.08, 0.1, 0.14], { rough: 0.05 });
  S.step("散热翼和发动机", "然后在船身左右两侧各装一片散热翼，飞船发动机产生的废热靠它们散掉；船尾再装上四个发动机喷口。");
  for (const s of [-1, 1]) S.extrude([X(-L0 / 2 + 0.8), sy, 0], [[0, 0], [X(0.7), 0], [X(0.55), 0.55], [X(0.1), 0.55]].map(q => [q[0], q[1] + 0.29]), 0.025, "solar", { rx: s * Math.PI / 2, bev: 0.006 });
  for (const [dy, dz] of [[0, 0], [0.15, 0.13], [-0.15, 0.13], [0, -0.17]]) S.lathe([X(-L0 / 2 + 0.02), sy + dy, dz], [[0.1, 0], [0.085, 0.06], [0.06, 0.16], [0.05, 0.2]], L3a_BELL, { axis: [-1, 0, 0], s: [1, k, 1], seg: 24, metal: 1, rough: 0.3 });
  /* the ship's clock: its second hand turns at w/γ */
  S.step("飞船上的钟", "接着在飞船上方挂一只一模一样的钟，它跟着飞船一起飞，走的是飞船上的人的时间。两只钟出发前对得一样准。");
  L3a_clock(S, [0, sy + 1.2, 0], 0.48, t * w * k);
  S.step("加速飞行", "最后让飞船加速：越接近光速，飞船顺着飞行方向看起来越短，船上的钟也走得越慢。后面那条曲线表示，速度越接近光速，变慢的倍数涨得越快。");
  const rnd = M.rng(21), sp = b * 9, st = []; for (let i = 0; i < 40; i++) { const x0 = rnd() * 11 - 5.5, y = rnd() * 4.6 - 0.2, z = rnd() * 3.4 - 2.6, x = ((x0 - t * sp + 5.5) % 11 + 11) % 11 - 5.5, len = 0.02 + b * 0.9; st.push([x, y, z], [x + len, y, z]); } S.lines(st, "ink", { a: 0.75 });
  if (b > 0.0005) { L3P.flame(S, [tail[0] - X(0.22), sy, 0], [-1, 0, 0], 0.4 + 1.4 * b, 0.16, t, [0.45, 0.6, 1]); S.light([tail[0] - X(0.24), sy, 0], 0.07, [0.6, 0.75, 1], 1.5); }
  const ys = p.years * k; S.label([0, sy + 1.68, 0.05], "飞船上过 " + (ys < 1 ? L3fmt(ys * 365.25) + " 天" : L3fmt(ys) + " 年"), "mint");
  S.label([-3.0, 2.53, 0.95], "地球上 " + L3fmt(p.years) + " 年", "blue");
  /* the γ curve on the far side, up to 12 like the flat drawing */
  const z = -2.4, PX = v => -2.6 + v * 5.6, PY = g => 0.1 + (Math.min(g, 12) - 1) / 11 * 3.3, cv = []; for (let i = 0; i <= 120; i++) { const v = Math.min(0.9999, 1 - Math.pow(1 - i / 120, 2)); cv.push([PX(v), PY(M.gamma(v)), z]); }
  S.lines([[PX(0), 0.1, z], [PX(1), 0.1, z], [PX(1), 0.1, z], [PX(1), 3.5, z]], "dim", { a: 0.5 }); S.path(cv, 0.022, "dim", { a: 0.7 });
  const gp = [PX(b), PY(G), z]; S.ball(gp, 0.09, "gold", { ov: true }); S.label(gp, "γ = " + L3fmt(G, 3), G > 5 ? "bad" : "gold");
  return { at: [-0.3, 1.7, 0] }; } };

/* ---- 自己写公式: the user's f as a bent steel wire held on pins in front of a sheet of graph paper, the second curve g as a
   copper wire; solder joints where they cross. The area under f is shaded on the paper; a red bead sits on the wire at the
   reading point with a steel ruler laid along the tangent ---- */
LAB3D.formula = { cam: { d: 10.8, yaw: 0.25, pitch: 0.16, spin: 0 }, build(p, t, S, M) {
  S.floor(6, 0);
  S.step("坐标纸画板", "先把坐标纸画板立在桌上：两只木脚放稳，铝框里绷着一张坐标纸，横着的是 x 轴，竖着的是 y 轴。");
  const pc = [0, 1.85, 0], fz = L3a_paper(S, pc, 7.6, 3.5), at = { at: [0, 1.8, 0] }, zw = fz + 0.07;
  /* what is wrong, if anything: then only the paper stands, with the words */
  let F, Gx, bad = ""; try { F = L3a_expr(p.f); Gx = p.g && String(p.g).trim() ? L3a_expr(p.g) : null; } catch (e) { bad = "公式有问题"; }
  const x0 = p.x0, x1 = p.x1; if (!bad && (!(x1 > x0) || !isFinite(x1 - x0))) bad = "横轴范围不对";
  const env = {}; for (const k in p) if (k.startsWith("v_")) env[k.slice(2)] = p[k];
  const f = x => { env.x = x; return F.fn(env); }, g = Gx ? x => { env.x = x; return Gx.fn(env); } : null, ys = [];
  if (!bad) for (let i = 0; i <= 400; i++) { const x = x0 + (x1 - x0) * i / 400; for (const h of g ? [f, g] : [f]) { const y = h(x); if (isFinite(y)) ys.push(y); } }
  if (!bad && !ys.length) bad = "没有可画的点";
  ys.sort((a, b) => a - b); let lo = ys[Math.floor(ys.length * 0.02)], hi = ys[Math.ceil(ys.length * 0.98) - 1]; if (hi - lo < 1e-9) { lo -= 1; hi += 1; } const pad = (hi - lo) * 0.12, ylo = lo - pad, yhi = hi + pad;
  const X = x => -3.5 + (x - x0) / (x1 - x0) * 7, Y = y => 0.3 + (y - ylo) / (yhi - ylo) * 3, inR = y => isFinite(y) && y >= ylo && y <= yhi;
  /* the axes printed on the paper */
  const ax = []; if (!bad) { if (ylo < 0 && yhi > 0) ax.push([-3.7, Y(0), fz + 0.003], [3.7, Y(0), fz + 0.003]); if (x0 < 0 && x1 > 0) ax.push([X(0), 0.15, fz + 0.003], [X(0), 3.55, fz + 0.003]); } if (ax.length) S.lines(ax, [0.12, 0.12, 0.14], { a: 0.95 });
  /* a curve as a wire, broken where it is undefined or leaves the paper; pins hold it every so often */
  const wire = (h, mat, r) => { let seg = [], n = 0, pins = 0; const flush = () => { if (seg.length > 1 && n < 30) { S.path(seg, r, mat, { ov: false, cap: true }); n++; const L = L3a_len(seg); for (let s = 0.4; s < L && pins < 12; s += 1.3, pins++) { const q = L3a_at(seg, s); S.rod([q[0], q[1], fz], [q[0], q[1], zw], 0.012, "brass", { bev: 0 }); } } seg = []; }; let py = NaN;
    for (let i = 0; i <= 220; i++) { const x = x0 + (x1 - x0) * i / 220, y = h(x);
      if (inR(y)) { if (!seg.length && isFinite(py) && i) seg.push([X(x), Y(L3a_cl(py, ylo, yhi)), zw]); seg.push([X(x), Y(y), zw]); }
      else { if (seg.length && isFinite(y)) seg.push([X(x), Y(L3a_cl(y, ylo, yhi)), zw]); flush(); } py = y; } flush(); };
  /* area under f: the same sum as the flat drawing (shaded on the paper when it is read) */
  const y0 = Y(L3a_cl(0, ylo, yhi)); let area = 0; if (!bad) { const nA = 2000, dx = (x1 - x0) / nA; for (let i = 0; i < nA; i++) { const y = f(x0 + (i + 0.5) * dx); if (isFinite(y)) area += y * dx; } }
  S.step("弯好的金属丝", "再照着公式把一根钢丝弯成曲线的样子，用小铜钉一颗颗钉在纸前面。有第二个公式，就再弯一根铜丝；两根丝交叉的地方点上一滴焊锡。");
  if (!bad) { if (g) wire(g, "copper", 0.032); wire(f, "steel", 0.038); }
  /* crossings of f and g: a solder joint where the wires meet */
  let nc = 0, c1 = null; if (!bad && g) { let pd = NaN, px = x0; for (let i = 0; i <= 400; i++) { const x = x0 + (x1 - x0) * i / 400, fv = f(x), d = fv - g(x);
    if (i && isFinite(d) && isFinite(pd) && (d * pd < 0 || (d === 0 && pd !== 0))) { const xs = pd === d ? x : px + (x - px) * pd / (pd - d), ys2 = f(xs);
      if (inR(ys2) && nc < 12) { nc++; const q = [X(xs), Y(ys2), zw]; S.ball(q, 0.07, "tin"); if (!c1) c1 = q; } }
    pd = d; px = x; } }
  /* the reading point: a red bead on the wire and a steel ruler along the tangent */
  S.step("红珠和直尺", "然后在要读数的位置往钢丝上套一颗红珠，再把一把钢直尺顺着曲线在这一点的方向贴好。直尺越斜，曲线在这里就越陡。");
  const xc = L3a_cl(p.xc, x0, x1), yc = bad ? NaN : f(xc), hh = (x1 - x0) * 1e-5, slope = bad ? NaN : (f(xc + hh) - f(xc - hh)) / (2 * hh), on = !bad && inR(yc), q = [X(xc), Y(yc), zw];
  if (on) { S.ball(q, 0.1, [0.78, 0.1, 0.08], { rough: 0.2 });
    if (isFinite(slope)) { const sy = slope * (x1 - x0) / 7 * 3 / (yhi - ylo), an = Math.atan(sy), cs = Math.cos(an), sn = Math.sin(an), rq = [q[0] - sn * 0.13, q[1] + cs * 0.13, zw + 0.06];
      S.box(rq, [0.9, 0.09, 0.008], [0.84, 0.85, 0.87], { rz: an, metal: 0.3, rough: 0.45, bev: 0.004 }); const tk = []; for (let j = -17; j <= 17; j++) { const l = j % 5 ? 0.04 : 0.07, bx = rq[0] + cs * j * 0.05 + sn * 0.09, by = rq[1] + sn * j * 0.05 - cs * 0.09; tk.push([bx, by, rq[2] + 0.01], [bx - sn * l, by + cs * l, rq[2] + 0.01]); } S.lines(tk, [0.08, 0.08, 0.09], { a: 0.9 }); } }
  S.step("开始读数", "最后来读数：纸上浅绿色的阴影是曲线下面的面积，红珠旁边写着这一点的数值。改一改公式里的参数，钢丝就跟着弯成新的形状。");
  if (!bad) for (let i = 0; i < 48; i++) { const x = x0 + (x1 - x0) * (i + 0.5) / 48, y = f(x); if (!isFinite(y)) continue; const yy = Y(L3a_cl(y, ylo, yhi)), hgt = Math.abs(yy - y0) / 2;
    if (hgt > 0.002) S.box([X(x), (yy + y0) / 2, fz + 0.004], [7 / 96 + 0.001, hgt, 0.002], y >= 0 ? "mint" : "violet", { ov: true, a: 0.22, bev: 0 }); }
  if (bad) { S.label([0, 1.85, fz], bad, "bad"); return at; }
  if (on) { S.lines([[q[0], 0.15, fz + 0.004], [q[0], q[1], fz + 0.004]], "hot", { a: 0.6 }); S.label(q, "x=" + L3a_num(xc) + " 时 " + L3a_num(yc), "hot"); }
  else S.label([X(xc), 3.45, fz], "x=" + L3a_num(xc) + (isFinite(yc) ? " 时 " + L3a_num(yc) : " 处没有定义"), isFinite(yc) ? "hot" : "bad");
  S.label([2.6, Math.min(y0, 3.2) - 0.05, fz + 0.01], "面积 " + L3a_num(area), "mint"); if (g) S.label(c1 || [-2.6, 3.3, zw], nc ? "交点 " + nc + " 个" : "没有交点", nc ? "gold" : "dim");
  return at; } };
