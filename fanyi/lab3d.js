/* Virtual lab in three dimensions: a small WebGL renderer and the 3D scenes of the experiments, shown in AR glasses
   (each eye its own camera). Made to look like real things on a lab bench, not a cartoon: real materials (steel,
   glass, rubber, wood, tissue, boards…) lit by a soft studio light with shadows, rounded edges, and the readings as
   thin callouts. A scene is built from the experiment's own values with the same LABMATH formulas as the flat
   drawing. Loaded in name order after lab.js (LABMATH); nothing here touches the page until it is called. */
const LAB3D = {};
/* colours of the marks drawn over a scene (paths, arrows, field lines) and of the words */
const LAB3D_COL = { ink: [0.93, 0.95, 0.92], dim: [0.55, 0.62, 0.6], mint: [0.45, 0.9, 0.74], hot: [1, 0.55, 0.3], blue: [0.4, 0.62, 1], bad: [1, 0.38, 0.36],
  gold: [1, 0.82, 0.38], violet: [0.72, 0.56, 1], glass: [0.6, 0.85, 1], steel: [0.72, 0.76, 0.8], wood: [0.86, 0.66, 0.42], earth: [0.3, 0.55, 0.95], green: [0.45, 0.85, 0.45] };
/* a solid part given one of those colour names is painted, in a real paint colour rather than a loud one */
const LAB3D_PAINT = { ink: [0.86, 0.87, 0.85], dim: [0.4, 0.42, 0.44], mint: [0.22, 0.58, 0.48], hot: [0.86, 0.38, 0.15], blue: [0.18, 0.36, 0.7], bad: [0.72, 0.12, 0.1],
  violet: [0.42, 0.3, 0.64], green: [0.24, 0.5, 0.22] };
/* materials. c colour, m metal (1) or not (0), r roughness (0 mirror … 1 chalk), t surface pattern, op how much of it
   you see (glass, water), e how much it glows by itself (lamps, flames, the sun), add: light that adds up (flames, beams) */
const LAB3D_MAT = {
  steel: { c: [0.66, 0.67, 0.69], m: 1, r: 0.3, t: 1 }, chrome: { c: [0.84, 0.85, 0.86], m: 1, r: 0.07 }, alu: { c: [0.9, 0.91, 0.92], m: 1, r: 0.34, t: 1 },
  iron: { c: [0.44, 0.44, 0.45], m: 1, r: 0.6, t: 3 }, titanium: { c: [0.62, 0.6, 0.57], m: 1, r: 0.32, t: 1 }, copper: { c: [0.96, 0.64, 0.5], m: 1, r: 0.25 },
  brass: { c: [0.9, 0.76, 0.45], m: 1, r: 0.27 }, gold: { c: [1, 0.8, 0.42], m: 1, r: 0.2 }, tin: { c: [0.8, 0.81, 0.82], m: 1, r: 0.2 },
  rubber: { c: [0.09, 0.09, 0.095], m: 0, r: 0.82 }, tire: { c: [0.075, 0.075, 0.08], m: 0, r: 0.86, t: 3 }, plastic: { c: [0.88, 0.88, 0.86], m: 0, r: 0.36 },
  black: { c: [0.07, 0.07, 0.075], m: 0, r: 0.38 }, glass: { c: [0.92, 0.97, 1], m: 0, r: 0.03, op: 0.1 }, glassedge: { c: [0.7, 0.88, 0.82], m: 0, r: 0.05, op: 0.45 },
  water: { c: [0.62, 0.8, 0.92], m: 0, r: 0.04, op: 0.3 }, ice: { c: [0.86, 0.93, 0.98], m: 0, r: 0.14, op: 0.65 },
  wood: { c: [0.68, 0.47, 0.29], m: 0, r: 0.56, t: 2 }, darkwood: { c: [0.38, 0.23, 0.13], m: 0, r: 0.48, t: 2 }, ceramic: { c: [0.93, 0.93, 0.91], m: 0, r: 0.2 },
  concrete: { c: [0.56, 0.56, 0.54], m: 0, r: 0.92, t: 3 }, stone: { c: [0.5, 0.48, 0.45], m: 0, r: 0.85, t: 3 }, paper: { c: [0.93, 0.92, 0.88], m: 0, r: 0.9 },
  bench: { c: [0.17, 0.175, 0.18], m: 0, r: 0.42 }, cloth: { c: [0.3, 0.32, 0.36], m: 0, r: 0.95, t: 3 },
  skin: { c: [0.86, 0.64, 0.53], m: 0, r: 0.48, t: 3 }, muscle: { c: [0.62, 0.15, 0.13], m: 0, r: 0.34, t: 9 }, tendon: { c: [0.9, 0.86, 0.78], m: 0, r: 0.28, t: 9 },
  bone: { c: [0.9, 0.87, 0.78], m: 0, r: 0.55, t: 3 }, heart: { c: [0.56, 0.1, 0.1], m: 0, r: 0.28, t: 3 }, fat: { c: [0.95, 0.84, 0.55], m: 0, r: 0.32, t: 3 },
  artery: { c: [0.72, 0.12, 0.1], m: 0, r: 0.28 }, vein: { c: [0.24, 0.26, 0.56], m: 0, r: 0.28 },
  pcb: { c: [0.06, 0.3, 0.16], m: 0, r: 0.3, t: 13 }, silicon: { c: [0.3, 0.32, 0.42], m: 1, r: 0.14 }, solar: { c: [0.07, 0.11, 0.3], m: 0, r: 0.1, t: 7 },
  carbon: { c: [0.1, 0.1, 0.11], m: 0, r: 0.26, t: 8 }, screen: { c: [0.02, 0.02, 0.025], m: 0, r: 0.06 },
  earth: { c: [1, 1, 1], m: 0, r: 0.5, t: 4 }, sun: { c: [1, 0.72, 0.32], m: 0, r: 1, t: 5, e: 5 }, moon: { c: [0.62, 0.6, 0.57], m: 0, r: 0.95, t: 10 },
  mars: { c: [0.78, 0.42, 0.24], m: 0, r: 0.9, t: 10 }, gasgiant: { c: [0.86, 0.74, 0.58], m: 0, r: 0.6, t: 6 },
  flame: { c: [1, 0.56, 0.2], m: 0, r: 1, e: 3, add: 1, t: 11 }, beam: { c: [1, 0.92, 0.7], m: 0, r: 1, e: 2.5, add: 1, t: 11 },
  halo: { c: [1, 0.85, 0.55], m: 0, r: 1, e: 2, add: 1, t: 11 }, air: { c: [0.45, 0.7, 1], m: 0, r: 1, e: 1.2, add: 1, t: 12 }, led: { c: [1, 1, 1], m: 0, r: 0.1, e: 3 } };

/* ---- shapes made once and kept (a turned flask, an outline pushed out into a car body…) ---- */
const L3keep = (() => { const keep = new Map(); return (key, make) => { let g = keep.get(key); if (g) { keep.delete(key); keep.set(key, g); return g; }
  g = make(); g.key = key; keep.set(key, g); if (keep.size > 400) keep.delete(keep.keys().next().value); return g; }; })();
const L3geo = (() => {
  const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
  const nrm = a => { const l = Math.hypot(a[0], a[1], a[2]); return l > 1e-12 ? [a[0] / l, a[1] / l, a[2] / l] : [0, 1, 0]; };
  const bound = p => { let lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9]; for (let i = 0; i < p.length; i += 3) for (let k = 0; k < 3; k++) { lo[k] = Math.min(lo[k], p[i + k]); hi[k] = Math.max(hi[k], p[i + k]); }
    const c = [(lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, (lo[2] + hi[2]) / 2]; return [c[0], c[1], c[2], Math.hypot(hi[0] - c[0], hi[1] - c[1], hi[2] - c[2])]; };
  /* a tube along points; r is one radius or one per point; fade dims the start (a trail); cap rounds the two ends */
  function tube(pts, r, closed, fade, cap, k = 14) { const p = [], n = [], c = [], i = [], N = pts.length, rr = j => Array.isArray(r) ? r[j] : r; let ref = null;
    const ring = (q, x, y, R, f, nx) => { for (let s = 0; s <= k; s++) { const a = s / k * Math.PI * 2, cs = Math.cos(a), sn = Math.sin(a), d = [x[0] * cs + y[0] * sn, x[1] * cs + y[1] * sn, x[2] * cs + y[2] * sn];
      p.push(q[0] + d[0] * R, q[1] + d[1] * R, q[2] + d[2] * R); const m = nx ? nrm([d[0] * nx[1] + nx[0][0] * nx[2], d[1] * nx[1] + nx[0][1] * nx[2], d[2] * nx[1] + nx[0][2] * nx[2]]) : d; n.push(...m); c.push(f, f, f); } };
    const frames = []; for (let j = 0; j < N; j++) { const a = pts[Math.max(0, j - 1)], b = pts[Math.min(N - 1, j + 1)], d = nrm(sub(closed && (j === 0 || j === N - 1) ? (j === 0 ? pts[1] : pts[0]) : b, closed && j === 0 ? pts[N - 1] : a));
      if (!ref) ref = Math.abs(d[1]) < 0.9 ? [0, 1, 0] : [1, 0, 0]; let x = nrm(cross(ref, d)); const y = cross(d, x); ref = y; frames.push([x, y, d]); }
    const rows = []; if (cap && !closed) { const [x, y, d] = frames[0], R = rr(0); for (let s = 0; s < 4; s++) { const a = (s / 4) * Math.PI / 2; rows.push([[pts[0][0] - d[0] * R * Math.cos(a), pts[0][1] - d[1] * R * Math.cos(a), pts[0][2] - d[2] * R * Math.cos(a)], x, y, R * Math.sin(a), 0, [[-d[0], -d[1], -d[2]], Math.sin(a), Math.cos(a)]]); } }
    for (let j = 0; j < N; j++) rows.push([pts[j], frames[j][0], frames[j][1], rr(j), j, null]);
    if (cap && !closed) { const [x, y, d] = frames[N - 1], R = rr(N - 1); for (let s = 3; s >= 0; s--) { const a = (s / 4) * Math.PI / 2; rows.push([[pts[N - 1][0] + d[0] * R * Math.cos(a), pts[N - 1][1] + d[1] * R * Math.cos(a), pts[N - 1][2] + d[2] * R * Math.cos(a)], x, y, R * Math.sin(a), N - 1, [d, Math.sin(a), Math.cos(a)]]); } }
    for (const [q, x, y, R, j, nx] of rows) ring(q, x, y, R, fade ? 0.15 + 0.85 * j / Math.max(1, N - 1) : 1, nx);
    const M = rows.length, last = closed ? M : M - 1; for (let j = 0; j < last; j++) { const j2 = (j + 1) % M; for (let s = 0; s < k; s++) { const a = j * (k + 1) + s, b = j2 * (k + 1) + s; i.push(a, b, a + 1, a + 1, b, b + 1); } }
    return { p, n, i, c }; }
  function surf(v, cs, nx, nz) { const p = [], n = [], c = [], i = [], W = nx + 1; for (const q of v) p.push(...q); for (const q of cs) c.push(...q);
    const at = (a, b) => v[Math.max(0, Math.min(nz, b)) * W + Math.max(0, Math.min(nx, a))];
    for (let j = 0; j <= nz; j++) for (let x = 0; x <= nx; x++) n.push(...nrm(cross(sub(at(x, j + 1), at(x, j - 1)), sub(at(x + 1, j), at(x - 1, j)))));
    for (let j = 0; j < nz; j++) for (let x = 0; x < nx; x++) { const a = j * W + x, b = a + W; i.push(a, b, a + 1, a + 1, b, b + 1); } return { p, n, i, c }; }
  /* turned on a lathe: profile [[radius, height], …] from bottom to top; a point given twice makes a sharp edge */
  function lathe(prof, seg = 48) { const p = [], n = [], i = [], P = prof.length, same = (a, b) => a && b && Math.abs(a[0] - b[0]) < 1e-9 && Math.abs(a[1] - b[1]) < 1e-9;
    const dir = (a, b) => { const d = [b[0] - a[0], b[1] - a[1]], l = Math.hypot(d[0], d[1]) || 1; return [d[0] / l, d[1] / l]; };
    for (let j = 0; j < P; j++) { const a = prof[j - 1], b = prof[j + 1], q = prof[j]; let t;
      if (!a || same(a, q)) t = b ? dir(q, b) : [0, 1]; else if (!b || same(b, q)) t = dir(a, q); else { const u = dir(a, q), w = dir(q, b); t = [u[0] + w[0], u[1] + w[1]]; const l = Math.hypot(t[0], t[1]) || 1; t = [t[0] / l, t[1] / l]; }
      const nr = [t[1], -t[0]]; for (let s = 0; s <= seg; s++) { const ang = s / seg * Math.PI * 2, cs = Math.cos(ang), sn = Math.sin(ang); p.push(q[0] * cs, q[1], q[0] * sn); n.push(nr[0] * cs, nr[1], nr[0] * sn); } }
    for (let j = 0; j < P - 1; j++) { if (same(prof[j], prof[j + 1])) continue; for (let s = 0; s < seg; s++) { const a = j * (seg + 1) + s, b = a + seg + 1; i.push(a, b, a + 1, a + 1, b, b + 1); } }
    return { p, n, i }; }
  /* an outline [[x, y], …] pushed out along z to `depth`, its edges rounded by `bev` */
  function extrude(shape, depth, bev = 0, kb = 3) { let S = shape.slice(); const area = S.reduce((s, q, j) => { const r = S[(j + 1) % S.length]; return s + q[0] * r[1] - r[0] * q[1]; }, 0); if (area < 0) S.reverse();
    const N = S.length, en = j => { const a = S[j], b = S[(j + 1) % N], d = [b[0] - a[0], b[1] - a[1]], l = Math.hypot(d[0], d[1]) || 1; return [d[1] / l, -d[0] / l]; };
    const V = []; for (let j = 0; j < N; j++) { const n0 = en((j - 1 + N) % N), n1 = en(j), cosA = n0[0] * n1[0] + n0[1] * n1[1], m = [n0[0] + n1[0], n0[1] + n1[1]], ml = Math.hypot(m[0], m[1]) || 1, mi = [m[0] / ml, m[1] / ml], k = 1 / Math.max(0.35, mi[0] * n1[0] + mi[1] * n1[1]);
      if (cosA > 0.82) V.push({ q: S[j], m: [mi[0] * k, mi[1] * k], ns: [mi] }); else V.push({ q: S[j], m: [mi[0] * k, mi[1] * k], ns: [n0, n1] }); }
    const p = [], n = [], i = [], hz = depth / 2, b = Math.min(bev, hz * 0.9), rows = [];
    if (b > 0) { for (let s = 0; s <= kb; s++) { const a = s / kb * Math.PI / 2; rows.push([-hz + b - b * Math.cos(a), b - b * Math.sin(a), Math.sin(a), -Math.cos(a)]); } for (let s = kb; s >= 0; s--) { const a = s / kb * Math.PI / 2; rows.push([hz - b + b * Math.cos(a), b - b * Math.sin(a), Math.sin(a), Math.cos(a)]); } }
    else rows.push([-hz, 0, 1, 0], [hz, 0, 1, 0]);
    const per = V.reduce((s, v) => s + v.ns.length, 0);
    for (const [z, inset, sx, sz] of rows) for (const v of V) for (const nn of v.ns) { p.push(v.q[0] - v.m[0] * inset, v.q[1] - v.m[1] * inset, z); n.push(nn[0] * sx, nn[1] * sx, sz); }
    const idx = []; let c = 0; for (const v of V) { idx.push(c); c += v.ns.length; }
    for (let r = 0; r < rows.length - 1; r++) for (let j = 0; j < N; j++) { const v = V[j], j2 = (j + 1) % N, a = r * per + idx[j] + v.ns.length - 1, b2 = r * per + idx[j2], a2 = a + per, b3 = b2 + per; i.push(a, a2, b2, b2, a2, b3); }
    /* the two flat faces: ear clipping */
    const tri = []; { const L = S.map((q, j) => j); let guard = 0; const ccw = (a, b, c2) => (b[0] - a[0]) * (c2[1] - a[1]) - (b[1] - a[1]) * (c2[0] - a[0]);
      const inside = (pt, a, b2, c2) => ccw(a, b2, pt) >= 0 && ccw(b2, c2, pt) >= 0 && ccw(c2, a, pt) >= 0;
      while (L.length > 3 && guard++ < 5000) { let cut = false; for (let j = 0; j < L.length; j++) { const a = S[L[(j - 1 + L.length) % L.length]], b2 = S[L[j]], c2 = S[L[(j + 1) % L.length]];
          if (ccw(a, b2, c2) <= 1e-12) continue; if (L.some((o, k) => k !== j && k !== (j - 1 + L.length) % L.length && k !== (j + 1) % L.length && inside(S[o], a, b2, c2))) continue;
          tri.push(L[(j - 1 + L.length) % L.length], L[j], L[(j + 1) % L.length]); L.splice(j, 1); cut = true; break; } if (!cut) break; }
      if (L.length === 3) tri.push(L[0], L[1], L[2]); }
    for (const [z, sz] of [[-hz, -1], [hz, 1]]) { const base = p.length / 3, inset = b; for (const v of V) { p.push(v.q[0] - v.m[0] * inset, v.q[1] - v.m[1] * inset, z); n.push(0, 0, sz); } for (const t of tri) i.push(base + t); }
    return { p, n, i }; }
  /* a surface fn(u, v) → [x, y, z] over u, v in 0…1; wrapU / wrapV join the seams smoothly */
  function param(fn, nu, nv, wrapU, wrapV) { const p = [], n = [], i = [], P = []; for (let b = 0; b <= nv; b++) for (let a = 0; a <= nu; a++) { const q = fn(a / nu, b / nv); P.push(q); p.push(q[0], q[1], q[2]); }
    const W = nu + 1, at = (a, b) => { if (wrapU) a = (a + nu) % nu; else a = Math.max(0, Math.min(nu, a)); if (wrapV) b = (b + nv) % nv; else b = Math.max(0, Math.min(nv, b)); return P[b * W + a]; };
    for (let b = 0; b <= nv; b++) for (let a = 0; a <= nu; a++) { let du = sub(at(a + 1, b), at(a - 1, b)), dv = sub(at(a, b + 1), at(a, b - 1)); if (Math.hypot(...du) < 1e-9) du = sub(at(a + 1, b + (b < nv / 2 ? 1 : -1)), at(a - 1, b + (b < nv / 2 ? 1 : -1))); n.push(...nrm(cross(dv, du))); }
    for (let b = 0; b < nv; b++) for (let a = 0; a < nu; a++) { const q = b * W + a; i.push(q, q + W, q + 1, q + 1, q + W, q + W + 1); } return { p, n, i }; }
  return { tube, surf, lathe, extrude, param, bound };
})();

/* ---- building a scene ---- */
function lab3dBuilder() {
  const items = [], labels = [], steps = []; let cur = -1;
  const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], len = a => Math.hypot(a[0], a[1], a[2]), cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
  const norm = a => { const l = len(a) || 1; return [a[0] / l, a[1] / l, a[2] / l]; }, sc = (a, s) => [a[0] * s, a[1] * s, a[2] * s];
  const ok = (...v) => v.every(a => Array.isArray(a) ? a.every(Number.isFinite) : Number.isFinite(a));
  /* an orthonormal frame whose y axis points along d */
  function frame(d) { const y = norm(d), ref = Math.abs(y[1]) < 0.9 ? [0, 1, 0] : [1, 0, 0], x = norm(cross(ref, y)), z = cross(x, y); return [x, y, z]; }
  /* columns of a model matrix (x, y, z, then position) */
  const mat = (x, y, z, p) => [x[0], x[1], x[2], 0, y[0], y[1], y[2], 0, z[0], z[1], z[2], 0, p[0], p[1], p[2], 1];
  /* turned by rx, then rz, then ry (radians), or with its y axis along `axis` */
  const turn = o => { if (o.axis) return frame(o.axis); const ry = o.ry || 0, rz = o.rz || 0, rx = o.rx || 0, cy = Math.cos(ry), sy = Math.sin(ry), cz = Math.cos(rz), sz = Math.sin(rz), cx = Math.cos(rx), sx = Math.sin(rx);
    const rot = v => { let [x, y, z] = v; [y, z] = [y * cx - z * sx, y * sx + z * cx]; [x, y] = [x * cz - y * sz, x * sz + y * cz]; [x, z] = [x * cy + z * sy, -x * sy + z * cy]; return [x, y, z]; };
    return [rot([1, 0, 0]), rot([0, 1, 0]), rot([0, 0, 1])]; };
  const real = c => typeof c === "string" && !!LAB3D_MAT[c];
  /* what a solid part is made of */
  const solid = (c, o) => { const b = real(c) ? LAB3D_MAT[c] : { c: typeof c === "string" ? (LAB3D_PAINT[c] || LAB3D_COL[c] || LAB3D_PAINT.ink) : c, m: 0, r: 0.38, t: 0 };
    return { c: o.color || b.c, m: o.metal ?? b.m ?? 0, r: o.rough ?? b.r ?? 0.4, t: o.tex ?? b.t ?? 0, op: o.op ?? b.op ?? 1, e: o.e ?? (b.e || (o.glow || 0) * 0.3), add: o.add ?? b.add ?? 0, ts: o.ts || 1 }; };
  /* a mark drawn over the scene: a path, an arrow, a field line */
  const mark = (c, o) => ({ ov: 1, c: (typeof c === "string" ? (LAB3D_COL[c] || LAB3D_PAINT[c] || LAB3D_COL.ink) : c).map(v => Math.min(1, v * (1 + (o.glow || 0) * 0.35))) });
  const lineLike = (c, o) => o.ov === false ? false : o.ov === true ? true : !(typeof c === "string" && LAB3D_MAT[c] && (!LAB3D_COL[c] || c === "steel" || c === "wood"));
  const put = (it, o) => { let a = o.a ?? 1; if (!it.mat.ov && !it.mat.add && (it.mat.op ?? 1) >= 0.999 && a >= 0.8) a = 1; it.a = a; it.c = it.mat.c; it.st = cur; items.push(it); return it; };
  const S = {
    items, labels, steps,
    /* putting it together: what is drawn from here on is mounted in this step ("夹上滴定管"), told in `say` as to a
       beginner; what comes before the first step (the bench) is always there. o.at: where the words about it point */
    step(name, say, o = {}) { steps.push({ name: String(name), say: String(say || ""), at: ok(o.at || []) && o.at ? o.at : null }); cur = steps.length - 1; },
    ball(p, r, c, o = {}) { if (ok(p, r) && r > 0) put({ mesh: "sphere", m: mat([r, 0, 0], [0, r, 0], [0, 0, r], p), mat: o.ov ? mark(c, o) : solid(c, o), bs: [p[0], p[1], p[2], r] }, o); },
    blob(p, rs, c, o = {}) { if (!ok(p, rs)) return; const [x, y, z] = turn(o); put({ mesh: "sphere", m: mat(sc(x, rs[0]), sc(y, rs[1]), sc(z, rs[2]), p), mat: o.ov ? mark(c, o) : solid(c, o), bs: [p[0], p[1], p[2], Math.max(...rs.map(Math.abs))] }, o); },
    /* a cylinder from a to b with gently rounded rims (bev) */
    rod(a, b, r, c, o = {}) { if (!ok(a, b, r)) return; const d = sub(b, a), L = len(d); if (L < 1e-9 || r <= 0) return; const [x, y, z] = frame(d), ov = o.ov ?? (r <= 0.015 && (c === "dim" || c === "ink"));
      const bev = Math.max(0, Math.min(o.bev ?? r * 0.3, r * 0.95, L * 0.45)); put({ mesh: "cyl", m: mat(x, y, z, a), k1: [r - bev, L - 2 * bev, r - bev], k2: [0, bev, 0], b: bev, mat: ov ? mark(c, o) : solid(c, o), bs: [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2, Math.hypot(L / 2, r)] }, o); },
    cyl(a, b, r, c, o) { S.rod(a, b, r, c, o); },
    cone(a, b, r, c, o = {}) { if (!ok(a, b, r)) return; const d = sub(b, a), L = len(d); if (L < 1e-9) return; const [x, , z] = frame(d); put({ mesh: "cone", m: mat(sc(x, r), d, sc(z, r), a), mat: o.ov ? mark(c, o) : solid(c, o), bs: [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2, Math.hypot(L / 2, r)] }, o); },
    /* arrows are marks (a force, a speed), not things */
    arrow(a, b, r, c, o = {}) { if (!ok(a, b, r)) return; const d = sub(b, a), L = len(d); if (L < 1e-6) return; const ov = o.ov ?? true, rr = ov ? r * 0.8 : r, head = Math.min(L * 0.4, rr * 5), m = [b[0] - d[0] / L * head, b[1] - d[1] / L * head, b[2] - d[2] / L * head];
      S.rod(a, m, rr, c, { ...o, ov, bev: 0 }); S.cone(m, b, rr * 2.6, c, { ...o, ov }); },
    /* a box: centre, half sizes, turned by rx, rz, ry; its edges rounded by bev (a little by default, as real things are) */
    box(p, h, c, o = {}) { if (!ok(p, h)) return; const [x, y, z] = turn(o), mn = Math.min(Math.abs(h[0]), Math.abs(h[1]), Math.abs(h[2])), bev = Math.max(0, Math.min(o.bev ?? Math.min(0.04, mn * 0.16), mn * 0.98));
      put({ mesh: "cube", m: mat(x, y, z, p), k1: [Math.abs(h[0]) - bev, Math.abs(h[1]) - bev, Math.abs(h[2]) - bev], k2: [0, 0, 0], b: bev, mat: o.ov ? mark(c, o) : solid(c, o), bs: [p[0], p[1], p[2], len(h)] }, o); },
    /* a tube along points: a mark (trail, field line) for mark colours, a real wire, spring or vessel for a material; r may be one per point */
    path(pts, r, c, o = {}) { const keep = pts.map((q, j) => ok(q) ? j : -1).filter(j => j >= 0), p = keep.map(j => pts[j]), rr = Array.isArray(r) ? keep.map(j => r[j]) : r; if (p.length < 2 || !(Array.isArray(rr) ? rr.every(v => v >= 0) : rr > 0)) return;
      const ov = lineLike(c, o); let lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9]; for (const q of p) for (let k = 0; k < 3; k++) { lo[k] = Math.min(lo[k], q[k]); hi[k] = Math.max(hi[k], q[k]); }
      const R = Array.isArray(rr) ? Math.max(...rr) : rr; put({ mesh: "tube", pts: p, r: ov ? (Array.isArray(rr) ? rr.map(v => v * 0.75) : rr * 0.75) : rr, fade: o.fade || 0, closed: !!o.closed, cap: !!o.cap, mat: ov ? mark(c, o) : solid(c, o), bs: [(lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, (lo[2] + hi[2]) / 2, len(sub(hi, lo)) / 2 + R] }, o); },
    tube(pts, r, c, o = {}) { S.path(pts, r, c, { cap: true, ...o }); },
    ring(p, R, r, c, o = {}) { const n = o.n || 64, ax = o.axis || "y", pts = []; for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2, u = R * Math.cos(a), v = R * Math.sin(a); pts.push(ax === "y" ? [p[0] + u, p[1], p[2] + v] : ax === "z" ? [p[0] + u, p[1] + v, p[2]] : [p[0], p[1] + u, p[2] + v]); } S.path(pts, r, c, { ...o, closed: true }); },
    /* a coil spring from a to b: R coil radius, w wire radius */
    spring(a, b, R, w, turns, c = "steel", o = {}) { if (!ok(a, b, R, w, turns)) return; const d = sub(b, a), [x, y, z] = frame(d), L = len(d), n = Math.max(24, Math.round(turns * 24)), pts = [];
      for (let k = 0; k <= n; k++) { const f = k / n, an = f * turns * Math.PI * 2, u = R * Math.cos(an), v = R * Math.sin(an); pts.push([a[0] + x[0] * u + z[0] * v + y[0] * L * f, a[1] + x[1] * u + z[1] * v + y[1] * L * f, a[2] + x[2] * u + z[2] * v + y[2] * L * f]); } S.path(pts, w, c, { ov: false, cap: true, ...o }); },
    /* the bench or floor the experiment stands on: a soft-edged surface that takes the shadows */
    floor(R = 5, y = 0, c = "bench", o = {}) { if (!ok(R, y)) return; const q = o.at || [0, y, 0]; put({ mesh: "disc", m: mat([R, 0, 0], [0, 1, 0], [0, 0, R], [q[0], y, q[2]]), fade: [q[0], q[2], R], mat: solid(c, o), bs: [q[0], y, q[2], R] }, o); },
    /* the old "floor of lines" is now a bench top */
    grid(half, step, y = 0) { S.floor(half * 1.25, y); },
    lines(v, c, o = {}) { if (v.length >= 2) put({ mesh: "lines", v: v.filter(q => ok(q)), mat: mark(c, o), bs: [0, 0, 0, 0] }, { a: o.a ?? 0.6 }); },
    /* a surface over x-z: fn(x, z) -> [height, colour] */
    surface(x0, x1, z0, z1, nx, nz, fn, o = {}) { const v = [], cs = []; for (let j = 0; j <= nz; j++) for (let i = 0; i <= nx; i++) { const x = x0 + (x1 - x0) * i / nx, z = z0 + (z1 - z0) * j / nz, [y, cc] = fn(x, z); v.push([x, ok(y) ? y : 0, z]); const k = typeof cc === "string" ? (LAB3D_PAINT[cc] || LAB3D_COL[cc] || LAB3D_COL.ink) : cc; cs.push(k); }
      let lo = 1e9, hi = -1e9; for (const q of v) { lo = Math.min(lo, q[1]); hi = Math.max(hi, q[1]); } const m = solid([1, 1, 1], { rough: 0.5, ...o });
      put({ mesh: "surf", v, cs, nx, nz, mat: m, bs: [(x0 + x1) / 2, (lo + hi) / 2, (z0 + z1) / 2, Math.hypot(x1 - x0, z1 - z0, hi - lo) / 2] }, o); },
    /* a glass box's edges: the thicker, greener glass you see at its corners */
    edges(p, h, c = "glassedge", o = {}) { const r = Math.max(0.006, Math.min(0.022, Math.min(...h) * 0.03)), X = [-1, 1], m = real(c) ? c : "glassedge";
      for (const a of X) for (const b of X) { S.rod([p[0] - h[0], p[1] + a * h[1], p[2] + b * h[2]], [p[0] + h[0], p[1] + a * h[1], p[2] + b * h[2]], r, m, { bev: 0, a: o.a }); S.rod([p[0] + a * h[0], p[1] - h[1], p[2] + b * h[2]], [p[0] + a * h[0], p[1] + h[1], p[2] + b * h[2]], r, m, { bev: 0, a: o.a });
        S.rod([p[0] + a * h[0], p[1] + b * h[1], p[2] - h[2]], [p[0] + a * h[0], p[1] + b * h[1], p[2] + h[2]], r, m, { bev: 0, a: o.a }); } },
    /* turned on a lathe around `axis` (up by default) from `p`: profile [[radius, height], …] in scene units */
    lathe(p, prof, c, o = {}) { if (!ok(p) || prof.length < 2 || !prof.every(q => ok(q))) return; const seg = o.seg || 48, g = L3keep("L" + seg + ":" + prof.map(q => q[0].toFixed(4) + "," + q[1].toFixed(4)).join(";"), () => L3geo.lathe(prof, seg)); S.mesh(p, g, c, o); },
    /* an outline [[x, y], …] pushed out to `depth` along z, edges rounded by o.bev; placed at p, turned like a box */
    extrude(p, shape, depth, c, o = {}) { if (!ok(p, depth) || shape.length < 3 || !shape.every(q => ok(q))) return; const bev = o.bev ?? Math.min(0.03, depth * 0.12), g = L3keep("E" + depth.toFixed(4) + ":" + bev.toFixed(4) + ":" + shape.map(q => q[0].toFixed(4) + "," + q[1].toFixed(4)).join(";"), () => L3geo.extrude(shape, depth, bev)); S.mesh(p, g, c, o); },
    /* any surface fn(u, v) → [x, y, z]; give o.key when the shape does not change, so it is made only once */
    param(p, fn, nu, nv, c, o = {}) { if (!ok(p)) return; let g; try { g = o.key ? L3keep("P" + o.key + ":" + nu + "," + nv, () => L3geo.param(fn, nu, nv, o.wrapU, o.wrapV)) : L3geo.param(fn, nu, nv, o.wrapU, o.wrapV); } catch (e) { return; } if (!g.p.every(Number.isFinite)) return; S.mesh(p, g, c, o); },
    /* a ready mesh {p, n, i} placed at p, turned like a box, scaled by o.s */
    mesh(p, g, c, o = {}) { if (!g.bs) g.bs = L3geo.bound(g.p); const [x, y, z] = turn(o), s = o.s || 1, sv = Array.isArray(s) ? s : [s, s, s], M = mat(sc(x, sv[0]), sc(y, sv[1]), sc(z, sv[2]), p), b = g.bs;
      const ctr = [M[0] * b[0] + M[4] * b[1] + M[8] * b[2] + p[0], M[1] * b[0] + M[5] * b[1] + M[9] * b[2] + p[1], M[2] * b[0] + M[6] * b[1] + M[10] * b[2] + p[2]];
      put({ mesh: "gen", g, m: M, mat: o.ov ? mark(c, o) : solid(c, o), bs: [ctr[0], ctr[1], ctr[2], b[3] * Math.max(...sv.map(Math.abs))] }, o); },
    /* a lamp, LED or hot spot: the glowing thing and the soft light around it */
    light(p, r, c = [1, 0.85, 0.55], k = 1) { if (!ok(p, r, k) || r <= 0 || k <= 0) return; const col = typeof c === "string" ? (LAB3D_COL[c] || LAB3D_PAINT[c]) : c; S.ball(p, r, col, { e: 2.5 * k, rough: 0.2 }); S.ball(p, r * (2.2 + k), "halo", { color: col, e: 0.6 * k }); },
    /* words: a callout with a thin line to the point; o.free for a heading with no line */
    label(p, text, c = "ink", o = {}) { if (ok(p)) labels.push({ p, text: String(text), c: typeof c === "string" ? (LAB3D_COL[c] || LAB3D_PAINT[c] || LAB3D_COL.ink) : c, big: !!o.big, free: !!o.free, st: cur }); },
  };
  return S;
}

/* the scene for an experiment now: null when this one has none */
/* o.building: it is being put together (any step but the last, which starts it), so a model may stand in its resting pose
   (a drone on the bench, a lever level, a lamp not yet lit) */
function lab3dScene(id, v, t, o) { const def = LAB3D[id]; if (!def || !v) return null; const S = lab3dBuilder(); S.building = !!(o && o.building); let cam;
  try { cam = def.build(v, t || 0, S, LABMATH) || {}; } catch (e) { return null; }
  return { items: S.items, labels: S.labels, steps: S.steps, cam: { d: 9, yaw: 0.5, pitch: 0.32, at: [0, 1, 0], spin: 0.06, ...def.cam, ...cam } }; }

/* The experiment being put together, step k of its steps (0 the first): what was mounted before stands in place, the
   part of step k comes down from above and settles (p from 0 to 1), the rest is not there yet. Its readings are left out
   until it is all together; one callout names the part being mounted. The last step is starting it (switching on, letting
   go): what it brings (light, a trail, a drop) appears where it is. k at or past the last step: the whole thing. */
function lab3dAssemble(sc, k, p, o) {
  const n = sc && sc.steps ? sc.steps.length : 0; if (!n || !(k >= 0) || k >= n) return sc;
  /* o.hold (0 to 1): the part of the next step is in the hand, hovering above its place and brought down that far;
     o.solid: it was let go there, so it goes on down from where it was without fading in again */
  const H = Math.max(0.8, sc.cam.d * 0.22), held = o && typeof o.hold === "number" && k + 1 < n && sc.items.some(it => it.st === k + 1) ? Math.max(0, Math.min(1, o.hold)) : null;
  if (held !== null) p = 1;
  p = Math.max(0, Math.min(1, p)); const e = 1 - Math.pow(1 - p, 3), lift = k === n - 1 ? 0 : H * (1 - e), fade = o && o.solid ? 1 : Math.min(1, p * (k === n - 1 ? 1.6 : 2.5));
  const moved = (it, dy, f) => { if (!dy && f >= 1) return it; const up = q => [q[0], q[1] + dy, q[2]], c = { ...it, a: it.a * f }; if (it.m) { c.m = it.m.slice(); c.m[13] += dy; } if (it.pts) c.pts = it.pts.map(up); if (it.v) c.v = it.v.map(up); if (it.bs) c.bs = [it.bs[0], it.bs[1] + dy, it.bs[2], it.bs[3]]; return c; };
  /* the middle of what a step puts down */
  const spot = st => { const lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9]; let any = false;
    for (const it of sc.items) if (it.st === st && it.bs && it.bs[3] > 0 && it.bs.every(Number.isFinite) && !it.mat.ov) { any = true; for (let j = 0; j < 3; j++) { lo[j] = Math.min(lo[j], it.bs[j] - it.bs[3] * 0.5); hi[j] = Math.max(hi[j], it.bs[j] + it.bs[3] * 0.5); } }
    return any ? [(lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, (lo[2] + hi[2]) / 2] : null; };
  const items = [], hy = held === null ? 0 : H * (1 - held);
  for (const it of sc.items) { if (it.st > k + (held === null ? 0 : 1)) continue; items.push(it.st === k + 1 ? moved(it, hy, 0.85) : it.st === k ? moved(it, lift, fade) : it); }
  const lab = (s, c, dy, st) => [{ p: [c[0], c[1] + dy, c[2]], text: s.name, c: LAB3D_COL.gold, big: true, free: false, whole: true, st }];
  if (held !== null) { const s = sc.steps[k + 1]; return { ...sc, items, labels: lab(s, s.at || spot(k + 1), s.at ? 0 : hy, k + 1) }; }
  const s = sc.steps[k], c = spot(k), at = s.at || c || sc.cam.at;
  /* a step that only starts it (no part of its own, nowhere given to point) is named by the words above, not by a line to nothing */
  return { ...sc, items, labels: p > 0.35 && (c || s.at) ? lab(s, at, s.at ? 0 : lift, k) : [] }; }

/* ---- helpers the models share (the models themselves are in lab3d_*.js) ---- */
const L3fmt = (x, d = 2) => { if (!isFinite(x)) return "—"; const a = Math.abs(x); return a >= 1000 ? Math.round(x).toLocaleString("en") : a >= 100 ? x.toFixed(0) : a >= 10 ? x.toFixed(1) : +x.toFixed(d) + ""; };
const L3tri = x => { x = ((x % 2) + 2) % 2; return x < 1 ? x : 2 - x; };

/* ---- drawing it: a studio light, shadows, real materials ---- */
const G3D = (() => {
  const mul = (a, b) => { const o = new Array(16); for (let c = 0; c < 4; c++) for (let r = 0; r < 4; r++) { let s = 0; for (let k = 0; k < 4; k++) s += a[k * 4 + r] * b[c * 4 + k]; o[c * 4 + r] = s; } return o; };
  const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
  const nrm = a => { const l = Math.hypot(a[0], a[1], a[2]) || 1; return [a[0] / l, a[1] / l, a[2] / l]; };
  function look(eye, at, up) { const z = nrm(sub(eye, at)), x = nrm(cross(up, z)), y = cross(z, x); return [x[0], y[0], z[0], 0, x[1], y[1], z[1], 0, x[2], y[2], z[2], 0, -dot(x, eye), -dot(y, eye), -dot(z, eye), 1]; }
  /* an off-axis frustum: each eye looks straight ahead, and the two pictures agree at the distance `focus` */
  function frustum(fovy, aspect, n, f, shift) { const top = n * Math.tan(fovy / 2), bot = -top, right = top * aspect + shift, left = -top * aspect + shift;
    return [2 * n / (right - left), 0, 0, 0, 0, 2 * n / (top - bot), 0, 0, (right + left) / (right - left), (top + bot) / (top - bot), -(f + n) / (f - n), -1, 0, 0, -2 * f * n / (f - n), 0]; }
  const ortho = (l, r, b, t, n, f) => [2 / (r - l), 0, 0, 0, 0, 2 / (t - b), 0, 0, 0, 0, -2 / (f - n), 0, -(r + l) / (r - l), -(t + b) / (t - b), -(f + n) / (f - n), 1];
  /* the camera for one eye: -1 left, 0 middle, 1 right; `sep` is the distance between the eyes in scene units */
  function camera(cam, aspect, eye, sep) { const cp = Math.cos(cam.pitch), dir = [cp * Math.sin(cam.yaw), Math.sin(cam.pitch), cp * Math.cos(cam.yaw)], at = cam.at, pos = [at[0] + dir[0] * cam.d, at[1] + dir[1] * cam.d, at[2] + dir[2] * cam.d];
    const right = nrm(cross([0, 1, 0], dir)), o = eye * sep / 2, e = [pos[0] + right[0] * o, pos[1] + right[1] * o, pos[2] + right[2] * o], t = [at[0] + right[0] * o, at[1] + right[1] * o, at[2] + right[2] * o];
    const n = Math.max(0.05, cam.d * 0.02), P = frustum(cam.fov || 0.7, aspect, n, Math.max(200, cam.d * 30), -o * n / cam.d); return { V: look(e, t, [0, 1, 0]), P, eye: e }; }

  /* the studio: a big soft light above front-left (it casts the shadows), a tall strip on the right, a low strip behind,
     and a wide dim card in front so upright metal faces turned to the viewer have something to mirror */
  const panel = (a, w, h) => { const A = nrm(a), u = nrm(cross([0, 1, 0], A)), v = cross(A, u); return { A, u, v, w, h }; };
  const KEY = panel([-0.22, 1, 0.18], 0.5, 0.34), FILL = panel([1, 0.3, 0.25], 0.1, 0.8), RIM = panel([-0.3, 0.35, -1], 0.8, 0.1), FRONT = panel([0.12, 0.3, 1], 0.95, 0.2), LD = KEY.A;
  const v3 = a => "vec3(" + a.map(x => x.toFixed(5)).join(",") + ")", box = q => "sbox(d," + v3(q.A) + "," + v3(q.u) + "," + v3(q.v) + ",vec2(" + q.w + "," + q.h + "),w)";

  /* unit meshes: {p, n, i}; a box and a cylinder are drawn at any size with the same rounded edge (see the vertex shader) */
  function sphere(nu = 40, nv = 28) { const p = [], n = [], i = []; for (let v = 0; v <= nv; v++) for (let u = 0; u <= nu; u++) { const th = v / nv * Math.PI, ph = u / nu * Math.PI * 2, x = Math.sin(th) * Math.cos(ph), y = Math.cos(th), z = Math.sin(th) * Math.sin(ph); p.push(x, y, z); n.push(x, y, z); }
    for (let v = 0; v < nv; v++) for (let u = 0; u < nu; u++) { const a = v * (nu + 1) + u, b = a + nu + 1; i.push(a, b, a + 1, a + 1, b, b + 1); } return { p, n, i }; }
  function rcyl(k = 40, kb = 4) { const p = [], n = [], i = [], rows = []; for (let j = 0; j <= kb; j++) { const f = -Math.PI / 2 + j / kb * Math.PI / 2; rows.push([0, Math.sin(f), Math.cos(f)]); } for (let j = 0; j <= kb; j++) { const f = j / kb * Math.PI / 2; rows.push([1, Math.sin(f), Math.cos(f)]); }
    for (const [yf, ny, nr] of rows) for (let s = 0; s <= k; s++) { const a = s / k * Math.PI * 2, c = Math.cos(a), si = Math.sin(a); p.push(c, yf, si); n.push(c * nr, ny, si * nr); }
    for (let r = 0; r < rows.length - 1; r++) for (let s = 0; s < k; s++) { const a = r * (k + 1) + s, b = a + k + 1; i.push(a, b, a + 1, a + 1, b, b + 1); }
    for (const [yf, up] of [[0, -1], [1, 1]]) { const base = p.length / 3; p.push(0, yf, 0); n.push(0, up, 0); for (let s = 0; s <= k; s++) { const a = s / k * Math.PI * 2; p.push(Math.cos(a), yf, Math.sin(a)); n.push(0, up, 0); } for (let s = 0; s < k; s++) i.push(base, base + 1 + s, base + 2 + s); }
    return { p, n, i }; }
  function cone(k = 40) { const p = [], n = [], i = [], s2 = Math.SQRT1_2; for (let s = 0; s <= k; s++) { const a = s / k * Math.PI * 2, am = (s + 0.5) / k * Math.PI * 2, c = Math.cos(a), si = Math.sin(a); p.push(c, 0, si, 0, 1, 0); n.push(c * s2, s2, si * s2, Math.cos(am) * s2, s2, Math.sin(am) * s2); }
    for (let s = 0; s < k; s++) { const a = s * 2; i.push(a, a + 1, a + 2); } const base = p.length / 3; p.push(0, 0, 0); n.push(0, -1, 0); for (let s = 0; s <= k; s++) { const a = s / k * Math.PI * 2; p.push(Math.cos(a), 0, Math.sin(a)); n.push(0, -1, 0); } for (let s = 0; s < k; s++) i.push(base, base + 1 + s, base + 2 + s);
    return { p, n, i }; }
  function rbox(k = 4) { const p = [], n = [], i = [], add = (s, q) => { p.push(...s); n.push(...q); };
    for (let ax = 0; ax < 3; ax++) for (const sg of [-1, 1]) { const u = (ax + 1) % 3, v = (ax + 2) % 3, base = p.length / 3; for (const [a, b] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) { const s = [0, 0, 0], q = [0, 0, 0]; s[ax] = sg; s[u] = a; s[v] = b; q[ax] = sg; add(s, q); } i.push(base, base + 1, base + 2, base, base + 2, base + 3); }
    for (let ax = 0; ax < 3; ax++) { const u = (ax + 1) % 3, v = (ax + 2) % 3; for (const su of [-1, 1]) for (const sv of [-1, 1]) { const base = p.length / 3;
      for (let j = 0; j <= k; j++) { const a = j / k * Math.PI / 2, q = [0, 0, 0]; q[u] = su * Math.cos(a); q[v] = sv * Math.sin(a); for (const e of [-1, 1]) { const s = [0, 0, 0]; s[ax] = e; s[u] = su; s[v] = sv; add(s, q); } }
      for (let j = 0; j < k; j++) { const a = base + j * 2; i.push(a, a + 1, a + 2, a + 2, a + 1, a + 3); } } }
    for (const sx of [-1, 1]) for (const sy of [-1, 1]) for (const sz of [-1, 1]) { const base = p.length / 3;
      for (let a = 0; a <= k; a++) for (let b = 0; b <= k; b++) { const th = a / k * Math.PI / 2, ph = b / k * Math.PI / 2; add([sx, sy, sz], [sx * Math.cos(th) * Math.cos(ph), sy * Math.sin(th), sz * Math.cos(th) * Math.sin(ph)]); }
      for (let a = 0; a < k; a++) for (let b = 0; b < k; b++) { const q = base + a * (k + 1) + b; i.push(q, q + k + 1, q + 1, q + 1, q + k + 1, q + k + 2); } }
    return { p, n, i }; }
  function disc(k = 96) { const p = [0, 0, 0], n = [0, 1, 0], i = []; for (let s = 0; s <= k; s++) { const a = s / k * Math.PI * 2; p.push(Math.cos(a), 0, Math.sin(a)); n.push(0, 1, 0); } for (let s = 0; s < k; s++) i.push(0, 1 + s, 2 + s); return { p, n, i }; }

  /* a vertex is p·K1 + K2 + n·B: plain meshes use K1 = 1; a rounded box puts its corners at ±(half size − B) and pushes out by B */
  const VS = "attribute vec3 p;attribute vec3 n;attribute vec3 c;uniform mat4 M,VP;uniform vec3 K1,K2;uniform float B;varying vec3 vn,vc,vw,vl;void main(){vec3 q=p*K1+K2+n*B;vec4 w=M*vec4(q,1.);vw=w.xyz;vl=q;" +
    "vec3 a=M[0].xyz,b=M[1].xyz,d=M[2].xyz;vn=n.x*a/max(dot(a,a),1e-12)+n.y*b/max(dot(b,b),1e-12)+n.z*d/max(dot(d,d),1e-12);vc=c;gl_Position=VP*w;}";
  const FS = "#ifdef GL_FRAGMENT_PRECISION_HIGH\nprecision highp float;\n#else\nprecision mediump float;\n#endif\n" +
    "uniform vec3 col,eye;uniform float alpha,metal,rough,tex,emit,op,ov,ts,add,shOn;uniform vec4 fade;uniform vec2 shk;uniform sampler2D sh;uniform mat4 LVP;varying vec3 vn,vc,vw,vl;" +
    "float h1(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}" +
    "float nz(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h1(i),h1(i+vec3(1,0,0)),f.x),mix(h1(i+vec3(0,1,0)),h1(i+vec3(1,1,0)),f.x),f.y),mix(mix(h1(i+vec3(0,0,1)),h1(i+vec3(1,0,1)),f.x),mix(h1(i+vec3(0,1,1)),h1(i+vec3(1,1,1)),f.x),f.y),f.z);}" +
    "float fbm(vec3 x){float s=0.,a=.5;for(int k=0;k<5;k++){s+=a*nz(x);x=x*2.03+vec3(1.7,9.2,3.1);a*=.5;}return s;}" +
    "float sbox(vec3 d,vec3 ax,vec3 u,vec3 v,vec2 hs,float w){float t=dot(d,ax);if(t<=0.)return 0.;vec3 q=d/t;return smoothstep(hs.x+w,hs.x-w,abs(dot(q,u)))*smoothstep(hs.y+w,hs.y-w,abs(dot(q,v)))*hs.x*hs.y/((hs.x+w)*(hs.y+w));}" +
    "vec3 env(vec3 d,float r){float w=.02+r*r*1.4;vec3 c=mix(vec3(.045,.043,.04),vec3(.17,.175,.18),smoothstep(-.3,.12,d.y));c=mix(c,vec3(.34,.35,.37),smoothstep(.12,1.,d.y));" +
    "c+=vec3(7.,6.8,6.4)*" + box(KEY) + ";c+=vec3(2.8,2.9,3.1)*" + box(FILL) + ";c+=vec3(1.7,1.7,1.8)*" + box(RIM) + ";c+=vec3(1.25,1.25,1.3)*" + box(FRONT) + ";return c;}" +
    "vec3 eb(vec3 F0,float r,float NdV){vec4 q=r*vec4(-1.,-.0275,-.572,.022)+vec4(1.,.0425,1.04,-.04);float a=min(q.x*q.x,exp2(-9.28*NdV))*q.x+q.y;vec2 AB=vec2(-1.04,1.04)*a+q.zw;return F0*AB.x+AB.y;}" +
    "float up(vec4 c){return dot(c,vec4(1.,1./255.,1./65025.,1./16581375.));}" +
    "float shade(vec3 w,vec3 N,float nl){if(shOn<.5)return 1.;vec4 q=LVP*vec4(w+N*shk.y*3.,1.);vec3 s=q.xyz/q.w*.5+.5;if(s.x<.002||s.x>.998||s.y<.002||s.y>.998)return 1.;float z=min(s.z,.9995)-.0012-.004*(1.-nl),l=0.,a=h1(floor(gl_FragCoord.xyx))*6.2832;" +
    "for(int i=0;i<12;i++){float t=float(i)*2.3998+a,r=sqrt((float(i)+.5)/12.)*7.;l+=step(z,up(texture2D(sh,s.xy+vec2(cos(t),sin(t))*r*shk.x)));}return l/12.;}" +
    "vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}" +
    "void main(){vec3 base=col*vc;vec3 N=normalize(vn),V=normalize(eye-vw);if(dot(N,V)<0.)N=-N;float NdV=max(dot(N,V),.001);" +
    "if(ov>.5){gl_FragColor=vec4(base*(.72+.28*NdV)*alpha,alpha);return;}" +
    "vec3 L=pow(max(base,vec3(0.)),vec3(2.2));float ro=rough,A=alpha;vec3 P=vl*ts;" +
    "if(tex>.5&&(tex<10.5||tex>12.5)){" +
    "if(tex<1.5){float g=nz(vec3(P.x*2.,P.y*90.,P.z*90.));L*=.95+.07*g;ro=clamp(ro+(g-.5)*.08,.03,1.);}" +                                   /* brushed metal */
    "else if(tex<2.5){float g=fbm(P*vec3(1.5,9.,9.));float r=fract(length(P.yz)*11.+g*2.6);L*=mix(.7,1.06,smoothstep(0.,.45,r)*smoothstep(1.,.62,r))*(.92+.16*nz(P*vec3(3.,80.,80.)));}" +   /* wood */
    "else if(tex<3.5){float g=fbm(P*6.);L*=.84+.32*g;ro=clamp(ro+(g-.5)*.22,.03,1.);}" +                                                        /* grain: cast metal, stone, skin */
    "else if(tex<4.5){vec3 d=normalize(vl);float ld=smoothstep(.5,.535,fbm(d*2.4+vec3(3.1,1.,7.)));L=mix(vec3(.004,.022,.075),mix(vec3(.04,.1,.025),vec3(.3,.22,.1),smoothstep(.45,.62,fbm(d*7.))),ld);ro=mix(.22,.85,ld);" +
    "float ic=smoothstep(.8,.86,abs(d.y)+(fbm(d*9.)-.5)*.12);L=mix(L,vec3(.78,.82,.88),ic);float cl=smoothstep(.52,.72,fbm(d*4.5+vec3(8.,2.,1.)));L=mix(L,vec3(.82),cl*.8);ro=mix(ro,.9,cl);}" +   /* the Earth */
    "else if(tex<5.5){vec3 d=normalize(vl);L=vec3(1.,.5,.13)*(.7+.6*fbm(d*16.));}" +                                                         /* the Sun */
    "else if(tex<6.5){vec3 d=normalize(vl);float b=d.y*6.+(fbm(d*vec3(2.,8.,2.))-.5)*1.6;L*=.72+.22*sin(b*3.1)+.14*sin(b*7.3);}" +             /* a gas giant's bands */
    "else if(tex<7.5){vec2 g=abs(fract(P.xz*5.)-.5);float l=smoothstep(.46,.49,max(g.x,g.y));L=mix(L,vec3(.55),l*.6);ro=mix(ro,.3,l);}" +       /* cells and tracks */
    "else if(tex<8.5){vec2 g=P.xz*28.;float k=step(.5,fract(g.x*.5+step(.5,fract(g.y*.5))*.5));L*=.75+.5*k*abs(sin(g.y*3.1416));}" +           /* carbon weave */
    "else if(tex<9.5){L*=.8+.28*nz(vec3(P.x*70.,P.y*3.,P.z*70.));}" +                                                                         /* muscle fibres */
    "else if(tex<10.5){vec3 d=normalize(vl);L*=.62+.5*fbm(d*4.)+.18*fbm(d*16.);}else{vec2 g=abs(fract(P.xz*vec2(7.,3.)+vec2(fbm(P*3.)*.3,0.))-.5);L*=.9+.18*smoothstep(.44,.5,max(g.x,g.y));}}" +                                                                        /* craters and dust */
    "if(tex>11.5&&tex<12.5)A*=pow(1.-NdV,2.5);else if(tex>10.5&&tex<11.5)A*=pow(NdV,1.6);" +
    "if(fade.w>.5)A*=1.-smoothstep(.25,1.,length(vw.xz-fade.xy)/fade.z);" +
    "if(add>.5){vec3 o=pow(aces(L*emit),vec3(1./2.2))*A;gl_FragColor=vec4(o,max(o.r,max(o.g,o.b))*.5);return;}" +
    "float NdL=max(dot(N," + v3(LD) + "),0.),s=shade(vw,N,NdL);vec3 F0=mix(vec3(.04),L,metal);vec3 sp=env(reflect(-V,N),ro)*eb(F0,ro,NdV)*mix(.45,1.,s);" +
    "vec3 irr=mix(vec3(.045,.04,.035),vec3(.32,.33,.35),N.y*.5+.5)+vec3(2.7,2.6,2.45)*NdL*s+vec3(.5,.52,.58)*max(dot(N," + v3(FILL.A) + "),0.)+vec3(.32)*max(dot(N," + v3(RIM.A) + "),0.);" +
    "vec3 df=L*(1.-metal)*irr*.318;vec3 o=df+sp+L*emit;" +
    "if(op<.999){float fr=.04+.96*pow(1.-NdV,5.);A=alpha*clamp(op+fr*.8,0.,1.);o=df*op+sp+L*emit;gl_FragColor=vec4(pow(aces(o*1.1),vec3(1./2.2))*alpha,A);return;}" +
    "gl_FragColor=vec4(pow(aces(o*1.1),vec3(1./2.2))*A,A);}";
  /* the shadow map: the depth of everything as the key light sees it, packed into a colour */
  const SVS = "attribute vec3 p;attribute vec3 n;uniform mat4 M,VP;uniform vec3 K1,K2;uniform float B;void main(){gl_Position=VP*M*vec4(p*K1+K2+n*B,1.);}";
  const SFS = "precision highp float;vec4 pk(float d){vec4 e=fract(d*vec4(1.,255.,65025.,16581375.));e-=e.yzww*vec4(1./255.,1./255.,1./255.,0.);return e;}void main(){gl_FragColor=pk(gl_FragCoord.z);}";

  function create(canvas) {
    let gl = null; try { gl = canvas.getContext("webgl", { antialias: true, alpha: true, premultipliedAlpha: true, preserveDrawingBuffer: true }) || canvas.getContext("experimental-webgl"); } catch (e) { gl = null; }
    if (!gl) return null;
    const sh = (type, src) => { const s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s); return s; };
    const program = (vs, fs, names) => { const pr = gl.createProgram(); gl.attachShader(pr, sh(gl.VERTEX_SHADER, vs)); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, fs)); gl.bindAttribLocation(pr, 0, "p"); gl.linkProgram(pr);
      if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) return null; const U = {}; for (const k of names) U[k] = gl.getUniformLocation(pr, k); return { pr, U, A: { p: gl.getAttribLocation(pr, "p"), n: gl.getAttribLocation(pr, "n"), c: gl.getAttribLocation(pr, "c") } }; };
    const main = program(VS, FS, ["M", "VP", "K1", "K2", "B", "eye", "col", "alpha", "metal", "rough", "tex", "emit", "op", "ov", "ts", "add", "shOn", "fade", "shk", "sh", "LVP"]); if (!main) return null;
    /* shadows need exact depth in the fragment shader; without it (or a frame buffer) the scene is drawn without them */
    let shadow = null, SZ = 1536; try { const hp = gl.getShaderPrecisionFormat(gl.FRAGMENT_SHADER, gl.HIGH_FLOAT); if (hp && hp.precision > 0) shadow = program(SVS, SFS, ["M", "VP", "K1", "K2", "B"]); } catch (e) { shadow = null; }
    let fbo = null, stex = null; if (shadow) { SZ = Math.min(SZ, gl.getParameter(gl.MAX_TEXTURE_SIZE) || 1024); stex = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, stex); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, SZ, SZ, 0, gl.RGBA, gl.UNSIGNED_BYTE, null);
      for (const [k, v] of [[gl.TEXTURE_MIN_FILTER, gl.NEAREST], [gl.TEXTURE_MAG_FILTER, gl.NEAREST], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]]) gl.texParameteri(gl.TEXTURE_2D, k, v);
      const rb = gl.createRenderbuffer(); gl.bindRenderbuffer(gl.RENDERBUFFER, rb); gl.renderbufferStorage(gl.RENDERBUFFER, gl.DEPTH_COMPONENT16, SZ, SZ); fbo = gl.createFramebuffer(); gl.bindFramebuffer(gl.FRAMEBUFFER, fbo);
      gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, stex, 0); gl.framebufferRenderbuffer(gl.FRAMEBUFFER, gl.DEPTH_ATTACHMENT, gl.RENDERBUFFER, rb);
      if (gl.checkFramebufferStatus(gl.FRAMEBUFFER) !== gl.FRAMEBUFFER_COMPLETE) shadow = null; gl.bindFramebuffer(gl.FRAMEBUFFER, null); }
    const ext = gl.getExtension("OES_element_index_uint");
    const upload = (m, buf) => { buf = buf || { p: gl.createBuffer(), n: gl.createBuffer(), c: gl.createBuffer(), i: gl.createBuffer() }; gl.bindBuffer(gl.ARRAY_BUFFER, buf.p); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(m.p), gl.DYNAMIC_DRAW);
      gl.bindBuffer(gl.ARRAY_BUFFER, buf.n); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(m.n), gl.DYNAMIC_DRAW); if (m.c) { gl.bindBuffer(gl.ARRAY_BUFFER, buf.c); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(m.c), gl.DYNAMIC_DRAW); }
      const big = m.p.length / 3 > 65535 && ext; gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, buf.i); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, big ? new Uint32Array(m.i) : new Uint16Array(m.i), gl.DYNAMIC_DRAW); buf.count = m.i.length; buf.type = big ? gl.UNSIGNED_INT : gl.UNSIGNED_SHORT; buf.vc = !!m.c; return buf; };
    const units = { sphere: upload(sphere()), cyl: upload(rcyl()), cone: upload(cone()), cube: upload(rbox()), disc: upload(disc()) }, pool = [], kept = new Map(); let used = 0;
    const lineBuf = gl.createBuffer(), I4 = [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1], ONE = [1, 1, 1], ZERO = [0, 0, 0];
    /* the buffers for an item this frame: unit meshes are shared, kept shapes stay on the card, the rest is sent each frame */
    function bufFor(it) { if (units[it.mesh]) return units[it.mesh];
      if (it.mesh === "gen" && it.g.key) { let b = kept.get(it.g.key); if (b) { kept.delete(it.g.key); kept.set(it.g.key, b); return b; } b = upload(it.g); kept.set(it.g.key, b);
        if (kept.size > 300) { const [k0, b0] = kept.entries().next().value; kept.delete(k0); for (const x of [b0.p, b0.n, b0.c, b0.i]) gl.deleteBuffer(x); } return b; }
      const m = it.mesh === "gen" ? it.g : it.mesh === "tube" ? L3geo.tube(it.pts, it.r, it.closed, it.fade, it.cap) : L3geo.surf(it.v, it.cs, it.nx, it.nz); const b = upload(m, pool[used]); pool[used++] = b; return b; }
    function bind(pg, buf) { const A = pg.A; gl.bindBuffer(gl.ARRAY_BUFFER, buf.p); gl.enableVertexAttribArray(A.p); gl.vertexAttribPointer(A.p, 3, gl.FLOAT, false, 0, 0);
      if (A.n >= 0) { gl.bindBuffer(gl.ARRAY_BUFFER, buf.n); gl.enableVertexAttribArray(A.n); gl.vertexAttribPointer(A.n, 3, gl.FLOAT, false, 0, 0); }
      if (A.c >= 0) { if (buf.vc) { gl.bindBuffer(gl.ARRAY_BUFFER, buf.c); gl.enableVertexAttribArray(A.c); gl.vertexAttribPointer(A.c, 3, gl.FLOAT, false, 0, 0); } else { gl.disableVertexAttribArray(A.c); gl.vertexAttrib3f(A.c, 1, 1, 1); } }
      gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, buf.i); }
    const shape = (U, it) => { gl.uniformMatrix4fv(U.M, false, it.mesh === "tube" || it.mesh === "surf" ? I4 : it.m); gl.uniform3fv(U.K1, it.k1 || ONE); gl.uniform3fv(U.K2, it.k2 || ZERO); gl.uniform1f(U.B, it.b || 0); };
    let prepared = null, LVP = I4, shOn = 0, shk = [0, 0];
    /* once a frame: send the shapes, then draw the shadow map from the key light, fitted to what casts shadows */
    function prepare(scene) { prepared = scene; used = 0; for (const it of scene.items) if (it.mesh !== "lines") it._b = bufFor(it); shOn = 0; if (!shadow) return;
      const cast = scene.items.filter(it => it.mesh !== "lines" && it.mesh !== "disc" && !it.mat.ov && !it.mat.add && (it.mat.op ?? 1) >= 0.5 && it.a >= 0.5 && it.bs && it.bs[3] > 0 && it.bs.every(Number.isFinite)); if (!cast.length) return;
      let lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9]; for (const it of cast) for (let k = 0; k < 3; k++) { lo[k] = Math.min(lo[k], it.bs[k] - it.bs[3]); hi[k] = Math.max(hi[k], it.bs[k] + it.bs[3]); }
      const c = [(lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, (lo[2] + hi[2]) / 2], R = Math.min(60, Math.max(0.5, Math.hypot(hi[0] - lo[0], hi[1] - lo[1], hi[2] - lo[2]) / 2)), V = look([c[0] + LD[0] * R * 3, c[1] + LD[1] * R * 3, c[2] + LD[2] * R * 3], c, [0, 0, -1]);
      let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9, z0 = 1e9, z1 = -1e9; for (const it of cast) { const b = it.bs, r = Math.min(b[3], R * 2), x = V[0] * b[0] + V[4] * b[1] + V[8] * b[2] + V[12], y = V[1] * b[0] + V[5] * b[1] + V[9] * b[2] + V[13], z = -(V[2] * b[0] + V[6] * b[1] + V[10] * b[2] + V[14]);
        x0 = Math.min(x0, x - r); x1 = Math.max(x1, x + r); y0 = Math.min(y0, y - r); y1 = Math.max(y1, y + r); z0 = Math.min(z0, z - r); z1 = Math.max(z1, z + r); }
      const m = R * 0.05, P = ortho(x0 - m, x1 + m, y0 - m, y1 + m, Math.max(0.01, z0 - m), z1 + R * 3); LVP = mul(P, V); shk = [1 / SZ, Math.max(x1 - x0, y1 - y0) / SZ];
      gl.bindFramebuffer(gl.FRAMEBUFFER, fbo); gl.viewport(0, 0, SZ, SZ); gl.disable(gl.SCISSOR_TEST); gl.clearColor(1, 1, 1, 1); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT); gl.enable(gl.DEPTH_TEST); gl.depthMask(true); gl.disable(gl.BLEND);
      gl.enable(gl.POLYGON_OFFSET_FILL); gl.polygonOffset(1.5, 3); gl.useProgram(shadow.pr); gl.uniformMatrix4fv(shadow.U.VP, false, LVP);
      for (const it of cast) { shape(shadow.U, it); bind(shadow, it._b); gl.drawElements(gl.TRIANGLES, it._b.count, it._b.type, 0); }
      gl.disable(gl.POLYGON_OFFSET_FILL); gl.bindFramebuffer(gl.FRAMEBUFFER, null); shOn = 1; }
    /* draw a scene into the part (x, y, w, h) of the canvas for one eye; returns where each label lands */
    function draw(scene, view, eye, sep, bg) { if (prepared !== scene) prepare(scene); const { x, y, w, h } = view, U = main.U; gl.useProgram(main.pr); gl.viewport(x, y, w, h); gl.enable(gl.SCISSOR_TEST); gl.scissor(x, y, w, h);
      gl.clearColor(bg[0] * bg[3], bg[1] * bg[3], bg[2] * bg[3], bg[3]); gl.depthMask(true); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT); gl.enable(gl.DEPTH_TEST); gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
      const C = camera(scene.cam, w / h, eye, sep), VP = mul(C.P, C.V); gl.uniformMatrix4fv(U.VP, false, VP); gl.uniform3fv(U.eye, C.eye); gl.uniformMatrix4fv(U.LVP, false, LVP); gl.uniform1f(U.shOn, shOn); gl.uniform2fv(U.shk, shk);
      gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, shOn ? stex : null); gl.uniform1i(U.sh, 0);
      const one = it => { const m = it.mat; gl.uniform3fv(U.col, it.mesh === "surf" ? ONE : m.c); gl.uniform1f(U.alpha, it.a); gl.uniform1f(U.metal, m.m || 0); gl.uniform1f(U.rough, m.r ?? 0.4); gl.uniform1f(U.tex, m.t || 0); gl.uniform1f(U.emit, m.e || 0);
        gl.uniform1f(U.op, m.op ?? 1); gl.uniform1f(U.ov, m.ov ? 1 : 0); gl.uniform1f(U.ts, m.ts || 1); gl.uniform1f(U.add, m.add ? 1 : 0); gl.uniform4fv(U.fade, it.fade ? [it.fade[0], it.fade[1], it.fade[2], 1] : [0, 0, 1, 0]);
        if (it.mesh === "lines") { gl.uniformMatrix4fv(U.M, false, I4); gl.uniform3fv(U.K1, ONE); gl.uniform3fv(U.K2, ZERO); gl.uniform1f(U.B, 0); gl.bindBuffer(gl.ARRAY_BUFFER, lineBuf); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(it.v.flat()), gl.DYNAMIC_DRAW);
          gl.enableVertexAttribArray(main.A.p); gl.vertexAttribPointer(main.A.p, 3, gl.FLOAT, false, 0, 0); gl.disableVertexAttribArray(main.A.n); gl.vertexAttrib3f(main.A.n, 0, 1, 0); gl.disableVertexAttribArray(main.A.c); gl.vertexAttrib3f(main.A.c, 1, 1, 1); gl.drawArrays(gl.LINES, 0, it.v.length); return; }
        shape(U, it); bind(main, it._b); gl.drawElements(gl.TRIANGLES, it._b.count, it._b.type, 0); };
      const far = it => { const b = it.bs || [0, 0, 0]; return -Math.hypot(b[0] - C.eye[0], b[1] - C.eye[1], b[2] - C.eye[2]); };
      const floor = [], solid = [], clear = [], glow = []; for (const it of scene.items) (it.mesh === "disc" ? floor : it.mat.add ? glow : it.a >= 0.999 && (it.mat.op ?? 1) >= 0.999 ? solid : clear).push(it);
      gl.depthMask(true); floor.forEach(one); solid.forEach(one); gl.depthMask(false); clear.sort((a, b) => far(a) - far(b)).forEach(one);
      gl.blendFuncSeparate(gl.ONE, gl.ONE, gl.ONE, gl.ONE); glow.forEach(one); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA); gl.depthMask(true); gl.disable(gl.SCISSOR_TEST);
      return scene.labels.map(l => { const p = l.p, cx = VP[0] * p[0] + VP[4] * p[1] + VP[8] * p[2] + VP[12], cy = VP[1] * p[0] + VP[5] * p[1] + VP[9] * p[2] + VP[13], cw = VP[3] * p[0] + VP[7] * p[1] + VP[11] * p[2] + VP[15];
        return cw > 0 ? { ...l, x: (cx / cw * 0.5 + 0.5) * w, y: (1 - (cy / cw * 0.5 + 0.5)) * h } : null; }).filter(Boolean); }
    return { gl, draw, lost: () => gl.isContextLost(), shadows: () => !!shadow };
  }
  return { create, camera };
})();

/* The words over the picture, like callouts on an engineering drawing: a small dot on the thing, a thin line up to the
   words; the name in soft white, the number brighter, a message in its own colour. Kept apart so none overlap, and inside
   opts.band (top and bottom as parts of the height) so they stay clear of a title above and readings below. */
function lab3dCallouts(x, labels, ox, w, H, fs, opts = {}) {
  const font = opts.font || "system-ui,'PingFang SC','Microsoft YaHei',sans-serif", mid = ox + w / 2, placed = [];
  const list = labels.filter(l => l.x > -40 && l.x < w + 40 && l.y > -40 && l.y < H + 40).map(l => ({ ...l, ax: ox + l.x, ay: l.y })).sort((a, b) => a.ay - b.ay);
  for (const l of list) { const f = l.big ? fs * 1.25 : fs, m = l.whole ? null : /^(?:(?=[-+−]?\d)|(.*?)\s+)([-+−]?\d[\s\S]*)$/.exec(l.text), name = m ? m[1] || "" : "", val = m ? m[2] : l.text, col = l.c.map(v => Math.round(v * 255));
    x.font = "500 " + (f * 0.86).toFixed(1) + "px " + font; const wn = name ? x.measureText(name).width + f * 0.32 : 0; x.font = "650 " + f.toFixed(1) + "px " + font; const wv = x.measureText(val).width, tw = wn + wv, th = f * 1.3, pad = f * 0.34;
    /* where the words go: beside the point, outward from the middle; kept inside the picture first, then moved up or down
       (and if that is not enough, to the other side) until they cover no other label; if nothing is free, the least covered place */
    const band = opts.band || [0, 1], lo = H * band[0] + f * 0.2, hi = H * band[1] - th - f * 0.2, cx = v => Math.max(ox + f * 0.3, Math.min(ox + w - tw - f * 0.3, v)), cy = v => Math.max(lo, Math.min(hi, v));
    const cover = (a, b) => placed.reduce((s, p) => s + Math.max(0, Math.min(a + tw + pad, p[2]) - Math.max(a - pad, p[0])) * Math.max(0, Math.min(b + th + pad, p[3]) - Math.max(b - pad, p[1])), 0);
    const side0 = l.ax < mid ? -1 : 1, y0 = l.free ? l.ay - th / 2 : l.ay - f * 1.6 - th / 2, step = th + pad * 2.2; let tx = 0, ty = 0, best = Infinity;
    for (const side of l.free ? [0] : [side0, -side0]) { const x0 = cx(l.free ? l.ax - tw / 2 : side > 0 ? l.ax + f * 0.9 : l.ax - f * 0.9 - tw);
      for (const k of [0, -1, 1, -2, 2, -3, 3, -4, 4]) { const yk = cy(y0 + k * step), c = cover(x0, yk); if (c < best - 0.5) { best = c; tx = x0; ty = yk; } if (!c) break; } if (!best) break; }
    const dir = tx + tw / 2 >= l.ax ? 1 : -1; placed.push([tx - pad, ty - pad, tx + tw + pad, ty + th + pad]);
    x.fillStyle = opts.plate || "rgba(0,0,0,.42)"; x.beginPath(); if (x.roundRect) x.roundRect(tx - pad, ty - pad * 0.6, tw + pad * 2, th + pad * 1.2, f * 0.3); else x.rect(tx - pad, ty - pad * 0.6, tw + pad * 2, th + pad * 1.2); x.fill();
    if (!l.free) { const base = ty + th + pad * 0.35, ex = dir > 0 ? tx - pad * 0.2 : tx + tw + pad * 0.2, lw = Math.max(1, f * 0.06);
      x.strokeStyle = "rgba(" + col.join(",") + ",.85)"; x.lineWidth = lw; x.beginPath(); x.moveTo(l.ax, l.ay); x.lineTo(ex, base); x.lineTo(dir > 0 ? tx + tw + pad * 0.2 : tx - pad * 0.2, base); x.stroke();
      x.fillStyle = "rgba(0,0,0,.55)"; x.beginPath(); x.arc(l.ax, l.ay, f * 0.17, 0, Math.PI * 2); x.fill(); x.fillStyle = "rgb(" + col.join(",") + ")"; x.beginPath(); x.arc(l.ax, l.ay, f * 0.11, 0, Math.PI * 2); x.fill(); }
    x.textAlign = "left"; x.textBaseline = "middle"; const yy = ty + th / 2;
    if (name) { x.font = "500 " + (f * 0.86).toFixed(1) + "px " + font; x.fillStyle = "rgba(224,228,222,.8)"; x.fillText(name, tx, yy); }
    x.font = "650 " + f.toFixed(1) + "px " + font; x.fillStyle = m ? "rgb(248,249,246)" : "rgb(" + col.map(v => Math.round(v * 0.7 + 255 * 0.3)).join(",") + ")"; x.fillText(val, tx + wn, yy); }
}

/* The camera turns freely: from straight above (nearly) down to the bench top, never under a bench it would see from below */
function lab3dPitch(sc, pitch, d) { let fy = Infinity; for (const it of sc.items) if (it.mesh === "disc" && it.m) fy = Math.min(fy, it.m[13]);
  const lo = isFinite(fy) ? Math.asin(Math.max(-0.95, Math.min(0.3, (fy + 0.12 - sc.cam.at[1]) / Math.max(0.1, d)))) : -0.7; return Math.max(lo, Math.min(1.45, pitch)); }

/* A still picture of an experiment, for the narration on the phone (the phone shows pictures, the glasses the live model):
   o.asm the step being put together (the part of it in place, named), o.w × o.h pixels. "" when this device has no WebGL. */
const lab3dShot = (() => { let cv = null, R = null;
  return function (id, vals, o = {}) { if (typeof document === "undefined") return ""; const W = o.w || 960, H = o.h || 640;
    try { if (R === false) return ""; if (!R || R.lost()) { cv = document.createElement("canvas"); R = G3D.create(cv) || false; } if (!R) return ""; let sc = lab3dScene(id, vals, o.t || 0); if (!sc) return ""; if (o.asm >= 0 && o.asm < sc.steps.length - 1) sc = lab3dScene(id, vals, o.t || 0, { building: true }) || sc;
      if (o.asm >= 0) sc = lab3dAssemble(sc, o.asm, 1); cv.width = W; cv.height = H; sc.cam = { ...sc.cam, fov: 0.62, yaw: sc.cam.yaw + (o.yaw || 0), pitch: lab3dPitch(sc, sc.cam.pitch + (o.pitch || 0), sc.cam.d), d: sc.cam.d * (o.zoom || 1) };
      const out = document.createElement("canvas"); out.width = W; out.height = H; const x = out.getContext("2d"), bg = x.createRadialGradient(W * 0.5, H * 0.42, H * 0.05, W * 0.5, H * 0.5, W * 0.75);
      bg.addColorStop(0, "#2a2f33"); bg.addColorStop(1, "#0c0e10"); x.fillStyle = bg; x.fillRect(0, 0, W, H);
      const labels = R.draw(sc, { x: 0, y: 0, w: W, h: H }, 0, 0, [0, 0, 0, 0]); x.drawImage(cv, 0, 0); lab3dCallouts(x, labels, 0, W, H, Math.max(14, H * 0.04), {});
      return out.toDataURL("image/jpeg", 0.88); } catch (e) { return ""; } }; })();

/* Puts a live 3D view of an experiment in `box`: one picture, or one for each eye (`opts.sbs`), with the labels
   drawn as callouts on top. `get()` returns {id, vals} each frame; a drag turns the camera; it turns slowly by itself. */
function lab3dView(box, get, opts = {}) {
  if (typeof document === "undefined") return null;
  const cv = document.createElement("canvas"), ov = document.createElement("canvas"); cv.className = "l3d-gl"; ov.className = "l3d-text";
  for (const c of [cv, ov]) Object.assign(c.style, { position: "absolute", inset: "0", width: "100%", height: "100%", display: "block" }); ov.style.pointerEvents = "none";
  box.append(cv, ov); const R = G3D.create(cv); if (!R) { cv.remove(); ov.remove(); return null; }
  let raf = 0, alive = true, yaw = 0, pitch = 0, zoom = 1, drag = null, t0 = performance.now(), tb = t0, lastIn = 0, key = "", nS = 0, asmK = -1, asmT = 0, aim = null, held = null, solid = false;
  const st = { get sbs() { return !!(typeof opts.sbs === "function" ? opts.sbs() : opts.sbs); } };
  if (opts.turn !== false) { cv.style.touchAction = "none"; cv.style.cursor = "grab";
    cv.addEventListener("pointerdown", e => { drag = [e.clientX, e.clientY, yaw, pitch]; lastIn = performance.now(); try { cv.setPointerCapture(e.pointerId); } catch (err) { /* old browsers */ } });
    cv.addEventListener("pointermove", e => { if (!drag) return; yaw = drag[2] - (e.clientX - drag[0]) / 160; pitch = Math.max(-1, Math.min(1.3, drag[3] + (e.clientY - drag[1]) / 200)); lastIn = performance.now(); });
    for (const ev of ["pointerup", "pointercancel"]) cv.addEventListener(ev, () => { drag = null; });
    cv.addEventListener("wheel", e => { e.preventDefault(); zoom = Math.max(0.5, Math.min(2.2, zoom * (e.deltaY > 0 ? 1.08 : 0.93))); lastIn = performance.now(); }, { passive: false }); }
  /* turned from elsewhere (the phone turning the model in the glasses): eased toward, and the slow turn pauses for a while */
  const far = { yaw: 0, pitch: 0, zoom: 1, n: -1 }; let last = 0;
  /* how sharp the 3D picture is drawn (the words stay sharp): a phone that cannot keep up gets a little less, and more again when it can */
  let q = 1, slow = 0, quick = 0;
  function frame(now) { if (!alive) return; raf = requestAnimationFrame(frame); const dt = Math.min(0.1, last ? (now - last) / 1000 : 0.016); last = now; if (document.hidden || !box.isConnected) return;
    if (dt > 0.03) { slow += dt; quick = 0; } else if (dt < 0.014) { quick += dt; slow = Math.max(0, slow - dt); } if (slow > 1.5 && q > 0.55) { q = Math.max(0.55, q * 0.85); slow = 0; } if (quick > 5 && q < 1) { q = Math.min(1, q * 1.12); quick = 0; }
    const dpr = Math.min(2, window.devicePixelRatio || 1), W = Math.round(box.clientWidth * dpr), H = Math.round(box.clientHeight * dpr); if (!W || !H) return;   /* hidden: nothing to draw */
    const g = get(); if (!g || !g.id) return; const k = g.id; if (k !== key) { key = k; yaw = 0; pitch = 0; zoom = 1; t0 = tb = now; asmK = -1; aim = null; held = null; const s0 = lab3dScene(g.id, g.vals, 0); nS = s0 && s0.steps ? s0.steps.length : 0;
      cv.style.transition = "none"; cv.style.opacity = "0"; requestAnimationFrame(() => { cv.style.transition = "opacity .6s ease"; cv.style.opacity = "1"; }); }
    /* being put together (g.asm.k, the step): it stands still, the part of that step comes down; once it is all together the experiment starts from its beginning */
    const ak = g.asm && g.asm.k >= 0 && g.asm.k < nS ? Math.floor(g.asm.k) : -1, hold = g.asm && typeof g.asm.hold === "number" ? g.asm.hold : null;
    if (ak !== asmK) { if (asmK >= 0 && ak < 0) tb = now;
      /* the part was in the hand and let go: it goes on down from where the hand left it */
      solid = ak === asmK + 1 && held !== null && ak < nS - 1; asmT = solid ? now - (1 - Math.cbrt(1 - Math.min(0.99, held))) * 900 : now; asmK = ak; }
    held = hold;
    const still = matchMedia("(prefers-reduced-motion: reduce)").matches, sc0 = ak >= 0 ? lab3dScene(g.id, g.vals, 0, { building: ak < nS - 1 }) : lab3dScene(g.id, g.vals, (now - tb) / 1000); if (!sc0) return;
    const sc = ak >= 0 ? lab3dAssemble(sc0, ak, still ? 1 : (now - asmT) / 900, { hold, solid }) : sc0;
    const Wg = Math.max(2, Math.round(W * q)), Hg = Math.max(2, Math.round(H * q)); if (cv.width !== Wg || cv.height !== Hg) { cv.width = Wg; cv.height = Hg; } if (ov.width !== W || ov.height !== H) { ov.width = W; ov.height = H; }
    const rv = opts.view ? opts.view() : null; if (rv && rv.n !== far.n) { if (far.n !== -1) lastIn = now; far.n = rv.n; } const ease = 1 - Math.exp(-dt * 10);
    if (rv) { far.yaw += ((rv.yaw || 0) - far.yaw) * ease; far.pitch += ((rv.pitch || 0) - far.pitch) * ease; far.zoom += ((rv.zoom || 1) - far.zoom) * ease; }
    const idle = now - lastIn > 4000 && !(rv && rv.auto === false), spin = opts.spin === false ? 0 : sc.cam.spin; if (idle && spin && !still) yaw += spin * dt * (opts.spinBoost || 1);
    /* where the camera looks glides there (a drone that takes off at the end of putting it together, a model that reframes itself) */
    const ga = 1 - Math.exp(-dt * 3); if (!aim) aim = { at: sc.cam.at.slice(), d: sc.cam.d }; else { for (let j = 0; j < 3; j++) aim.at[j] += (sc.cam.at[j] - aim.at[j]) * ga; aim.d += (sc.cam.d - aim.d) * ga; }
    sc.cam = { ...sc.cam, at: aim.at.slice(), d: aim.d };
    const d = sc.cam.d * zoom * far.zoom * (opts.zoom || 1) * (1 + 0.22 * Math.exp(-(now - t0) / 260));   /* a new model eases in */
    sc.cam = { ...sc.cam, fov: opts.fov || sc.cam.fov, yaw: sc.cam.yaw + yaw + far.yaw + Math.sin(now / 9000) * 0.12 * (idle ? 1 : 0), pitch: lab3dPitch(sc, sc.cam.pitch + pitch + far.pitch + (opts.tilt || 0), d), d };
    const bg = opts.bg ? opts.bg() : [0, 0, 0, 0], sbs = st.sbs, depth = opts.depth ? opts.depth() : 1, sep = sc.cam.d * 0.035 * depth, x = ov.getContext("2d");
    x.setTransform(1, 0, 0, 1, 0, 0); x.clearRect(0, 0, W, H);
    const eyes = opts.eye ? [[opts.eye, 0, W]] : sbs ? [[-1, 0, W / 2], [1, W / 2, W / 2]] : [[0, 0, W]];
    for (const [e, ox, w] of eyes) { const labels = R.draw(sc, { x: Math.round(ox * q), y: 0, w: Math.round(w * q), h: Hg }, e, sep, bg).map(l => ({ ...l, x: l.x / q, y: l.y / q }));
      lab3dCallouts(x, labels, ox, w, H, Math.max(12 * dpr, Math.min(H, w) * ((typeof opts.text === "function" ? opts.text() : opts.text) || 0.045)), opts); }
    if (opts.onFrame) opts.onFrame(); }
  raf = requestAnimationFrame(frame);
  return { stop() { alive = false; cancelAnimationFrame(raf); try { const x = R.gl.getExtension("WEBGL_lose_context"); if (x) x.loseContext(); } catch (e) { /* already gone */ } cv.remove(); ov.remove(); }, canvas: cv, get gl() { return R.gl; }, get quality() { return q; } };
}
