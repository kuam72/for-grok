/* Virtual lab in three dimensions, part b: the chemistry, mathematics and computing experiments of lab_3.js, each built
   as real things you could set out on a bench: a brass balance with ball-and-stick model molecules on its pans; a
   titration with stand, burette, flask, white tile and a pH meter; a flask on a hot plate (or in an ice bath) beside a
   carved wooden energy hill with ball bearings; bent steel wires over graph paper with beads, push pins and a steel
   ruler; real dice on a felt tray and a wooden tally board; push pins, a taut string and rubber bands for the best
   straight line; logic, adder and computer boards with chips, switches and LEDs that light; wooden blocks being sorted
   on a rack; a processor with its lid off and its work stacked on the cores as wooden blocks.
   Each model reads the experiment's values only and uses the same LABMATH formulas as the flat drawing;
   state that the flat drawing keeps under "_" keys is recomputed here from the typed text. */

/* the same number format as the flat drawing's readings */
const L3b_num = v => { if (!isFinite(v)) return "∞"; const a = Math.abs(v); return a >= 1e5 || (a !== 0 && a < 1e-3) ? v.toExponential(1) : String(+v.toPrecision(3)); };
const L3b_clamp = (x, a, b) => Math.max(a, Math.min(b, x));
/* one remembered result per experiment, so heavy work (thousands of dice, a sort's frames) runs once per change, not every frame */
const L3b_cache = {};
function L3b_memo(id, key, fn) { const c = L3b_cache[id]; if (c && c.key === key) return c.val; const val = fn(); L3b_cache[id] = { key, val }; return val; }
const L3b_hex = h => { const m = /^#?([0-9a-f]{6})$/i.exec(h); if (!m) return LAB3D_COL.glass; const n = parseInt(m[1], 16); return [(n >> 16 & 255) / 255, (n >> 8 & 255) / 255, (n & 255) / 255]; };
/* a curve sampled into pieces that stay inside the picture: points outside are dropped and the curve is cut there */
function L3b_pieces(f, x0, x1, n, ylo, yhi, P) { const out = []; let cur = [];
  for (let i = 0; i <= n; i++) { const x = x0 + (x1 - x0) * i / n, y = f(x); if (isFinite(y) && y >= ylo && y <= yhi) cur.push(P(x, y)); else { if (cur.length > 1) out.push(cur); cur = []; } }
  if (cur.length > 1) out.push(cur); return out; }

/* The glasses page loads lab.js and the 3D files but not lab_3.js, so the readers for typed text (chemical equations,
   logic, programs) and the newer dice and sorting functions are missing from LABMATH there. These are verbatim copies
   of lab_3.js's; when lab_3.js is loaded (the phone), its own LABMATH versions are used instead. */
const L3b_COPY = {
  rng(seed) { return LABMATH.rng(seed); },
  atoms(side, coef) { const o = {}; side.forEach((f, i) => { for (const e in f) o[e] = (o[e] || 0) + f[e] * coef[i]; }); return o; },
  formula(src) { const s = String(src).replace(/[₀-₉]/g, d => "₀₁₂₃₄₅₆₇₈₉".indexOf(d)).replace(/（/g, "(").replace(/）/g, ")").replace(/\s/g, ""); let i = 0; if (!s) throw new Error("少了一个化学式。");
    const group = () => { const o = {}; while (i < s.length && s[i] !== ")") { let part;
        if (s[i] === "(") { i++; part = group(); if (s[i] !== ")") throw new Error("“" + src + "”里的括号没有配对。"); i++; }
        else { const m = /^[A-Z][a-z]?/.exec(s.slice(i)); if (!m) throw new Error("“" + src + "”不是化学式。元素符号第一个字母大写、第二个小写，例如 H2O、NaCl、Ca(OH)2。"); part = { [m[0]]: 1 }; i += m[0].length; }
        const n = /^\d+/.exec(s.slice(i)), mult = n ? +n[0] : 1; if (n) i += n[0].length; for (const e in part) o[e] = (o[e] || 0) + part[e] * mult; } return o; };
    const o = group(); if (i < s.length) throw new Error("“" + src + "”里的括号没有配对。"); return o; },
  equation(src) { const parts = String(src).replace(/＋/g, "+").split(/->|→|＝|=|⟶|—>/); if (parts.length !== 2) throw new Error("请用箭头 -> 把反应物和生成物分开，例如 H2 + O2 -> H2O。");
    const side = t => t.split("+").map(x => x.trim()).map(x => ({ text: x.replace(/^\d+\s*/, ""), atoms: this.formula(x.replace(/^\d+\s*/, "")) })); const left = side(parts[0]), right = side(parts[1]);
    if (left.length + right.length > 6) throw new Error("这里最多支持 6 种物质。"); return { left, right }; },
  eqCheck(eq, coef) { const L = this.atoms(eq.left.map(s => s.atoms), coef.slice(0, eq.left.length)), R = this.atoms(eq.right.map(s => s.atoms), coef.slice(eq.left.length)), els = [...new Set(Object.keys(L).concat(Object.keys(R)))].sort();
    return { L, R, els, ok: els.every(e => L[e] === R[e]), orphan: els.filter(e => !L[e] || !R[e]) }; },
  logic(src) { const s = String(src).replace(/（/g, "(").replace(/）/g, ")").trim(); if (!s) throw new Error("还没有输入表达式。"); const toks = [], vars = new Set(); let i = 0;
    const OPS = [["与非", "nand"], ["或非", "nor"], ["异或", "xor"], ["nand", "nand"], ["nor", "nor"], ["xor", "xor"], ["and", "and"], ["or", "or"], ["not", "not"], ["与", "and"], ["且", "and"], ["或", "or"], ["非", "not"], ["&&", "and"], ["||", "or"], ["&", "and"], ["|", "or"], ["!", "not"], ["~", "not"], ["^", "xor"], ["*", "and"], ["+", "or"]];
    while (i < s.length) { if (/\s/.test(s[i])) { i++; continue; } if (s[i] === "(" || s[i] === ")") { toks.push(s[i++]); continue; } if (s[i] === "0" || s[i] === "1") { toks.push(["c", +s[i++]]); continue; }
      const low = s.slice(i).toLowerCase(), op = OPS.find(o => low.startsWith(o[0]) && !(/^[a-z]/.test(o[0]) && /^[a-z]/.test(low[o[0].length] || ""))); if (op) { toks.push(op[1]); i += op[0].length; continue; }
      if (/[A-Za-z]/.test(s[i])) { const v = s[i].toUpperCase(); toks.push(["v", v]); vars.add(v); i++; continue; } throw new Error("不认识的符号“" + s[i] + "”。输入用字母 A、B、C、D，运算用 与、或、非、异或、与非、或非，可以加括号。"); }
    if (vars.size > 4) throw new Error("最多支持 4 个输入（A、B、C、D）。"); let k = 0;
    const atom = () => { const t = toks[k++]; if (t === undefined) throw new Error("表达式没有写完。"); if (t === "not") { const a = atom(); return e => a(e) ^ 1; } if (t === "(") { const a = orx(); if (toks[k++] !== ")") throw new Error("括号没有配对。"); return a; } if (Array.isArray(t)) { if (t[0] === "c") { const v = t[1]; return () => v; } const n = t[1]; return e => e[n] & 1; } throw new Error("“" + ({ and: "与", or: "或", xor: "异或", nand: "与非", nor: "或非", ")": ")" }[t] || t) + "”的位置不对。"); };
    const bin = (next, ops) => () => { let a = next(); while (ops[toks[k]]) { const f = ops[toks[k++]], b = next(), l = a; a = e => f(l(e), b(e)); } return a; };
    const andx = bin(atom, { and: (a, b) => a & b, nand: (a, b) => (a & b) ^ 1 }), xorx = bin(andx, { xor: (a, b) => a ^ b }), orx = bin(xorx, { or: (a, b) => a | b, nor: (a, b) => (a | b) ^ 1 });
    const fn = orx(); if (k < toks.length) throw new Error("表达式在第 " + (k + 1) + " 个符号附近看不懂，是不是少了运算符？"); return { vars: [...vars].sort(), fn }; },
  truth(L) { const n = L.vars.length, rows = []; for (let m = 0; m < (1 << n); m++) { const env = {}; L.vars.forEach((v, i) => env[v] = (m >> (n - 1 - i)) & 1); rows.push(L.fn(env)); } return rows; },
  cpuParse(src) { const mem = new Array(16).fill(0), names = { "取数": 0, "取": 0, "load": 0, "加": 1, "add": 1, "减": 2, "sub": 2, "存数": 3, "存": 3, "store": 3, "非零跳转": 4, "跳转": 4, "jnz": 4, "停机": 5, "停": 5, "halt": 5 }; let at = 0, any = false;
    for (const raw of String(src).split(/[;；\n]/)) { const line = raw.trim(); if (!line) continue; const d = /^(\d+)\s*[=＝:：]\s*(-?\d+)$/.exec(line);
      if (d) { if (+d[1] > 15) throw new Error("内存只有 0 到 15 这 16 格，“" + line + "”超出了。"); mem[+d[1]] = +d[2] & 255; continue; }
      const m = /^([^\s\d]+)\s*(\d*)$/.exec(line), op = m && names[m[1].toLowerCase()]; if (op === undefined) throw new Error("看不懂“" + line + "”。指令有：取数、加、减、存数、非零跳转、停机，后面跟格子编号；数据写成 11=3。");
      if (op !== 5 && m[2] === "") throw new Error("“" + line + "”后面要写格子编号，例如 " + m[1] + " 11。"); if (+m[2] > 15) throw new Error("格子编号只能是 0 到 15。"); if (at > 15) throw new Error("程序太长，内存只有 16 格。"); mem[at++] = [op, +m[2] || 0]; any = true; }
    if (!any) throw new Error("还没有写指令。例如：取数 11; 加 12; 存数 13; 停机; 11=3; 12=4"); return mem; },
  dice(n, throws, seed, loaded) { const r = this.rng(seed), counts = new Array(5 * n + 1).fill(0); let sum = 0; for (let i = 0; i < throws; i++) { let s = 0; for (let j = 0; j < n; j++) { const u = r(); s += loaded ? (u < 0.5 ? 6 : 1 + Math.floor((u - 0.5) * 10)) : 1 + Math.floor(u * 6); } counts[s - n]++; sum += s; } return { counts, mean: sum / throws }; },
  sortTrace(n, kind, seed, order) { const r = this.rng(seed), a = Array.from({ length: n }, (_, i) => i + 1); if (order === 2) a.reverse(); else if (!order) for (let i = n - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; }
    const frames = [a.slice()]; let cmp = 0, swaps = 0; const sw = (i, j) => { [a[i], a[j]] = [a[j], a[i]]; swaps++; frames.push(a.slice()); };
    if (kind === 0) { for (let i = 0; i < n - 1; i++) for (let j = 0; j < n - 1 - i; j++) { cmp++; if (a[j] > a[j + 1]) sw(j, j + 1); } }
    else if (kind === 1) { for (let i = 1; i < n; i++) for (let j = i; j > 0; j--) { cmp++; if (a[j - 1] > a[j]) sw(j - 1, j); else break; } }
    else { const q = (lo, hi) => { if (lo >= hi) return; const pv = a[hi]; let i = lo; for (let j = lo; j < hi; j++) { cmp++; if (a[j] < pv) { if (i !== j) sw(i, j); i++; } } if (i !== hi) sw(i, hi); q(lo, i - 1); q(i + 1, hi); }; q(0, n - 1); }
    return { frames, cmp, swaps, sorted: a.every((v, i) => v === i + 1) }; }
};
const L3b_X = M => typeof M.cpuParse === "function" && typeof M.equation === "function" ? M : L3b_COPY;
/* the functions of the derivative experiment, copied from lab_3.js for the same reason */
const L3b_FNS = [x => x * x, x => x * x * x - 3 * x, Math.sin, Math.abs, x => 1 / x], L3b_DFS = [x => 2 * x, x => 3 * x * x - 3, Math.cos, x => x === 0 ? null : Math.sign(x), x => x === 0 ? null : -1 / (x * x)];

/* ---- small helpers shared by the models below ---- */
const L3b_add = (a, b) => [a[0] + b[0], a[1] + b[1], a[2] + b[2]], L3b_sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], L3b_mul = (a, s) => [a[0] * s, a[1] * s, a[2] * s];
const L3b_dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], L3b_cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
const L3b_unit = a => { const l = Math.hypot(a[0], a[1], a[2]) || 1; return [a[0] / l, a[1] / l, a[2] / l]; };
/* turn a point by rx, then rz, then ry: the same order the builder turns a box, so parts fixed to a turned box follow it */
const L3b_rot = (o, v) => { let [x, y, z] = v; const cx = Math.cos(o.rx || 0), sx = Math.sin(o.rx || 0), cz = Math.cos(o.rz || 0), sz = Math.sin(o.rz || 0), cy = Math.cos(o.ry || 0), sy = Math.sin(o.ry || 0);
  [y, z] = [y * cx - z * sx, y * sx + z * cx]; [x, y] = [x * cz - y * sz, x * sz + y * cz]; [x, z] = [x * cy + z * sy, -x * sy + z * cy]; return [x, y, z]; };
/* a number in 0…1 that is always the same for the same inputs (how a die or a molecule happens to be turned) */
const L3b_hash = (a, b = 0) => { const s = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return s - Math.floor(s); };
/* LED colours when lit */
const L3b_RED = [1, 0.16, 0.08], L3b_GRN = [0.25, 1, 0.35], L3b_AMB = [1, 0.6, 0.1], L3b_BLU = [0.25, 0.5, 1];
/* a 3 mm LED standing on a board at p, its round-topped lens tinted when dark and glowing in its colour when lit */
const L3b_led = (S, p, col, on, r = 0.055) => S.rod(p, [p[0], p[1] + r * 2.3, p[2]], r, on ? col : col.map(v => 0.3 + 0.38 * v), on ? { e: 1.7, rough: 0.1, bev: r * 0.9 } : { op: 0.85, rough: 0.12, bev: r * 0.9 });
/* a circuit board lying on four brass standoffs, its top at height y; copper tracks [[x, z], …] measured from its centre c */
function L3b_pcb(S, c, w, d, y, tracks) { L3P.board(S, [c[0], y, c[2]], w, d, tracks); const t = 0.016 + Math.min(w, d) * 0.006;
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) { S.rod([c[0] + sx * (w / 2 - 0.14), 0, c[2] + sz * (d / 2 - 0.14)], [c[0] + sx * (w / 2 - 0.14), y - 2 * t, c[2] + sz * (d / 2 - 0.14)], 0.05, "brass", { bev: 0.008 });
    S.ball([c[0] + sx * (w / 2 - 0.14), y + 0.006, c[2] + sz * (d / 2 - 0.14)], 0.045, "chrome"); } }
/* a chip in a DIP package lying along x with its top on the board at p: n legs on each long side going down into the board */
function L3b_dip(S, p, n, s = 1) { const q = 0.1 * s, L = n * q + 0.08 * s, w = 0.32 * s, t = 0.055 * s, y0 = p[1] + 0.03 * s;
  S.box([p[0], y0 + t, p[2]], [L / 2, t, w / 2], [0.15, 0.15, 0.16], { rough: 0.55, bev: t * 0.35 });
  for (let k = 0; k < n; k++) for (const sg of [-1, 1]) S.box([p[0] - (n - 1) * q / 2 + k * q, p[1] + 0.032 * s, p[2] + sg * (w / 2 + 0.018 * s)], [0.022 * s, 0.035 * s, 0.018 * s], "tin", { bev: 0 });
  S.rod([p[0] - L / 2 + 0.08 * s, y0 + 2 * t - 0.002, p[2]], [p[0] - L / 2 + 0.08 * s, y0 + 2 * t + 0.002, p[2]], 0.03 * s, [0.08, 0.08, 0.08], { bev: 0 }); }

/* ---- chemistry: a ball-and-stick model kit ---- */
/* glossy plastic atoms in the usual kit colours: carbon charcoal, hydrogen white, oxygen red, nitrogen blue, chlorine
   green, sulphur yellow, phosphorus orange; metals in their own colours */
const L3b_KIT = { H: [0.92, 0.92, 0.9], C: [0.2, 0.2, 0.22], O: [0.8, 0.1, 0.08], N: [0.14, 0.27, 0.8], S: [0.93, 0.76, 0.14], Cl: [0.18, 0.64, 0.22], F: [0.56, 0.86, 0.32], Br: [0.55, 0.13, 0.08], I: [0.42, 0.12, 0.56],
  P: [0.93, 0.46, 0.1], Na: [0.52, 0.32, 0.8], K: [0.46, 0.26, 0.72], Li: [0.62, 0.36, 0.82], Ca: [0.6, 0.66, 0.58], Mg: [0.36, 0.64, 0.3], Fe: [0.72, 0.37, 0.17], Cu: "copper", Zn: [0.52, 0.54, 0.68],
  Al: [0.74, 0.68, 0.7], Au: "gold", Ag: "steel", Si: [0.76, 0.63, 0.43], B: [0.95, 0.68, 0.6], Ba: [0.22, 0.6, 0.32] };
/* how many bonds each atom makes (sulphur and phosphorus at their most, as in sulphate and phosphate) */
const L3b_VAL = { H: 1, F: 1, Cl: 1, Br: 1, I: 1, Na: 1, K: 1, Li: 1, Ag: 1, Au: 1, O: 2, Ca: 2, Mg: 2, Zn: 2, Cu: 2, Ba: 2, N: 3, B: 3, Al: 3, Fe: 3, C: 4, Si: 4, P: 5, S: 6 };
/* ball sizes of the kit (hydrogen small, carbon, oxygen and nitrogen alike, the rest larger) */
const L3b_KR = { H: 0.3, C: 0.44, N: 0.42, O: 0.42, F: 0.38, Cl: 0.52 }, L3b_kr = e => L3b_KR[e] || 0.55;
const L3b_TET = [[1, 0, 0], [-1 / 3, 0.9428, 0], [-1 / 3, -0.4714, 0.8165], [-1 / 3, -0.4714, -0.8165]];
/* where the bonds of an atom with k neighbours point (the first one towards the atom it hangs from): four to the corners
   of a tetrahedron, three flat (or a pyramid for nitrogen), two in a line or bent like water */
function L3b_tpl(k, el, single) {
  if (k <= 1) return [[1, 0, 0]];
  if (k === 2) return single && /^(O|S|N|C)$/.test(el) ? [[1, 0, 0], [-0.334, 0.9426, 0]] : [[1, 0, 0], [-1, 0, 0]];
  if (k === 3) return single && (el === "N" || el === "P") ? L3b_TET.slice(0, 3) : [[1, 0, 0], [-0.5, 0.866, 0], [-0.5, -0.866, 0]];
  if (k === 4) return L3b_TET;
  if (k === 5) return [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -0.5, 0.866], [0, -0.5, -0.866]];
  if (k === 6) return [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]];
  const o = []; for (let j = 0; j < k; j++) { const y = 1 - 2 * (j + 0.5) / k, r = Math.sqrt(1 - y * y), a = j * 2.39996; o.push([y, r * Math.cos(a), r * Math.sin(a)]); } return o; }
const L3b_mols = new Map();
/* one molecule as a kit model, made from its formula: the carbon backbone first (it zigzags), then the other atoms on the
   atoms that still have bonds free, hydrogen last (on oxygen and nitrogen first), spare bonds made double or triple;
   laid flat as it would rest on a pan. Kept once made. At most 36 atoms are built for a giant formula. */
function L3b_molecule(at) { const key = Object.keys(at).sort().map(e => e + at[e]).join(""); if (L3b_mols.has(key)) return L3b_mols.get(key);
  const less = (s, b) => { for (let k = 0; k < s.length; k++) if (s[k] !== b[k]) return s[k] < b[k]; return false; };
  const els = Object.keys(at).filter(e => e !== "H" && at[e] > 0).sort((a, b) => (b === "C") - (a === "C") || (L3b_VAL[b] || 2) - (L3b_VAL[a] || 2) || at[a] - at[b] || (a < b ? -1 : 1));
  let order = []; if (els.length) { const first = els[0]; order.push(first); if (first === "C") for (let k = 1; k < at.C; k++) order.push("C");
    for (const e of els.slice(1)) for (let k = 0; k < at[e]; k++) order.push(e); if (first !== "C") for (let k = 1; k < at[first]; k++) order.push(first); }
  order = order.slice(0, 36); const nH = Math.min(at.H || 0, 36 - order.length);
  const A = order.map(el => ({ el, free: L3b_VAL[el] || 2, nb: [], par: -1 })), bonds = [];
  const link = (i, j) => { bonds.push([i, j, 1]); A[i].nb.push(j); A[j].nb.push(i); A[i].free--; A[j].free--; A[j].par = i; };
  for (let j = 1; j < A.length; j++) { const e = A[j].el; let best = 0, bs = null;
    for (let i = 0; i < j; i++) { const a = A[i], s = [a.free > 0 ? 0 : 1, e === "C" ? (a.el === "C" ? 0 : 1) : (a.el !== e ? 0 : 1), e === "C" ? -i : a.nb.filter(k => A[k].el === e).length, -a.free, a.nb.length]; if (!bs || less(s, bs)) { best = i; bs = s; } }
    link(best, j); }
  const NEG = { O: 1, N: 1, S: 1, F: 1, Cl: 1, Br: 1, I: 1 };
  for (let k = 0; k < nH; k++) { const h = A.length; A.push({ el: "H", free: 1, nb: [], par: -1 }); if (!h) continue; let best = 0, bs = null;
    for (let i = 0; i < h; i++) { const a = A[i], s = [a.free > 0 ? 0 : 1, a.el === "H" ? 2 : NEG[a.el] ? 0 : 1, -a.free, a.nb.length]; if (!bs || less(s, bs)) { best = i; bs = s; } } link(best, h); }
  for (const b of bonds) while (b[2] < 3 && A[b[0]].free > 0 && A[b[1]].free > 0) { b[2]++; A[b[0]].free--; A[b[1]].free--; }
  /* positions: each atom carries a frame; a child's frame looks back at its parent and is flipped, so chains zigzag */
  const P = [[0, 0, 0]], F = [[[1, 0, 0], [0, 1, 0], [0, 0, 1]]], queue = A.length ? [0] : [];
  while (queue.length) { const i = queue.shift(), a = A[i], kids = a.nb.filter(j => A[j].par === i).sort((p, q) => (A[p].el === "H") - (A[q].el === "H"));
    const single = bonds.every(b => (b[0] !== i && b[1] !== i) || b[2] === 1), tpl = L3b_tpl(a.nb.length, a.el, single), slots = a.par >= 0 ? tpl.slice(1) : tpl, f = F[i];
    kids.forEach((j, k) => { const t = slots[Math.min(k, slots.length - 1)], d = L3b_unit(L3b_add(L3b_add(L3b_mul(f[0], t[0]), L3b_mul(f[1], t[1])), L3b_mul(f[2], t[2])));
      P[j] = L3b_add(P[i], L3b_mul(d, L3b_kr(a.el) + L3b_kr(A[j].el) + 0.5)); const x = L3b_mul(d, -1); let y = L3b_sub(f[1], L3b_mul(x, L3b_dot(f[1], x)));
      if (Math.hypot(...y) < 1e-6) y = L3b_cross(x, Math.abs(x[1]) < 0.9 ? [0, 1, 0] : [1, 0, 0]); y = L3b_mul(L3b_unit(y), -1); F[j] = [x, y, L3b_cross(x, y)]; queue.push(j); }); }
  /* laid flat (the zigzag plane horizontal) and centred */
  const flat = A.map((a, i) => { const q = P[i] || [0, 0, 0]; return [q[0], -q[2], q[1]]; }), c = flat.reduce((s, q) => L3b_add(s, L3b_mul(q, 1 / Math.max(1, flat.length))), [0, 0, 0]);
  const atoms = A.map((a, i) => ({ el: a.el, p: L3b_sub(flat[i], c), r: L3b_kr(a.el) })), rho = Math.max(0.3, ...atoms.map(q => Math.hypot(q.p[0], q.p[2]) + q.r)), ylo = Math.min(0, ...atoms.map(q => q.p[1] - q.r));
  const m = { atoms, bonds, rho, ylo, items: atoms.length + bonds.reduce((s, b) => s + b[2], 0) }; if (L3b_mols.size > 200) L3b_mols.clear(); L3b_mols.set(key, m); return m; }
/* one model molecule resting on a surface at q, kit size u, turned by ry; lite leaves out the sticks */
function L3b_mol(S, m, q, u, ry, lite) { const c = Math.cos(ry), s = Math.sin(ry), w = m.atoms.map(a => [q[0] + (a.p[0] * c + a.p[2] * s) * u, q[1] + (a.p[1] - m.ylo) * u, q[2] + (-a.p[0] * s + a.p[2] * c) * u]);
  m.atoms.forEach((a, i) => S.ball(w[i], a.r * u, L3b_KIT[a.el] || [0.82, 0.48, 0.66], { rough: 0.14 }));
  if (!lite) for (const [i, j, o] of m.bonds) { const d = L3b_sub(w[j], w[i]), L = Math.hypot(...d); if (L < 1e-9) continue; const n = L3b_mul(d, 1 / L), a = L3b_add(w[i], L3b_mul(n, m.atoms[i].r * u * 0.5)), b = L3b_sub(w[j], L3b_mul(n, m.atoms[j].r * u * 0.5));
    const side = L3b_unit(L3b_cross(n, Math.abs(n[1]) < 0.9 ? [0, 1, 0] : [1, 0, 0])); for (let k = 0; k < o; k++) { const off = L3b_mul(side, (k - (o - 1) / 2) * 0.17 * u); S.rod(L3b_add(a, off), L3b_add(b, off), (o > 1 ? 0.05 : 0.065) * u, [0.8, 0.8, 0.78], { rough: 0.4, bev: 0 }); } } }
/* molecules packed side by side in rows (largest first) on a round pan: positions in kit units and how far the heap reaches */
function L3b_pack(list) { const items = list.map((m, k) => ({ m, k, r: m.rho })).sort((a, b) => b.r - a.r), Wt = Math.sqrt(items.reduce((s, q) => s + 4 * q.r * q.r, 0)) * 1.12; let x = 0, z = 0, row = 0;
  for (const q of items) { if (x > 0 && x + 2 * q.r > Wt) { z += row; x = 0; row = 0; } q.x = x + q.r; q.z = z + q.r; x += 2 * q.r; row = Math.max(row, 2 * q.r); }
  const w = Math.max(0, ...items.map(q => q.x + q.r)), d = z + row; items.forEach(q => { q.x -= w / 2; q.z -= d / 2; }); return { out: items, ext: Math.max(0.3, ...items.map(q => Math.hypot(q.x, q.z) + q.r)) }; }

LAB3D.balance = { cam: { d: 9.7, yaw: 0.26, pitch: 0.3, at: [0, 1.95, 0] }, build(p, t, S, M) {
  const X = L3b_X(M), Lb = 2.55, py = 3.5, hang = 1.8, Rp = 1.22;
  /* everything that depends only on the equation and the coefficients is worked out once */
  const st = L3b_memo("balance", String(p.eq) + "|" + (Array.isArray(p.coef) ? p.coef.join(",") : ""), () => { let eq; try { eq = X.equation(p.eq); } catch (e) { return null; }
    const sp = eq.left.concat(eq.right), n = sp.length, given = Array.isArray(p.coef) && p.coef.length === n && p.coef.every(v => Number.isFinite(v) && v >= 1);
    const coef = given ? p.coef.slice() : new Array(n).fill(1), r = X.eqCheck(eq, coef), els = r.els, sum = o => els.reduce((s, e) => s + (o[e] || 0), 0), mols = sp.map(s => L3b_molecule(s.atoms));
    /* each model on a pan stands for `unit` molecules when there are too many to build */
    const cnt = u => mols.reduce((s, m, i) => s + Math.ceil(coef[i] / u) * m.items, 0); let unit = 1; while (cnt(unit) > 180 && unit < Math.max(...coef)) unit++;
    const side = (a, b) => { const l = []; for (let i = a; i < b; i++) for (let k = 0; k < Math.ceil(coef[i] / unit); k++) l.push(mols[i]); return L3b_pack(l); }, packs = [side(0, eq.left.length), side(eq.left.length, n)];
    const gcd = (a, b) => b ? gcd(b, a % b) : a;
    return { r, els, tL: sum(r.L), tR: sum(r.R), unit, lite: cnt(unit) > 260, packs, u: Math.min(0.48, Rp * 0.8 / packs[0].ext, Rp * 0.8 / packs[1].ext), common: coef.reduce(gcd), okN: els.filter(e => r.L[e] === r.R[e]).length }; });
  S.floor(6.5, 0);
  /* a walnut plinth on brass feet, a turned brass pillar, a steel knife-edge block; an ivory scale on the pillar's front */
  S.step("底座和立柱", "先把木底座平放在实验台中间，四只铜脚都要着地，按一按不晃。底座正中竖着铜立柱，顶上的钢块是横梁的支点，立柱前面那块白色小板是刻度板。");
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) S.rod([sx * 1.4, 0, sz * 0.48], [sx * 1.4, 0.04, sz * 0.48], 0.07, "brass", { bev: 0.015 });
  S.box([0, 0.15, 0], [1.6, 0.11, 0.62], "wood", { color: [0.5, 0.31, 0.18], bev: 0.04 }); S.box([0, 0.275, 0], [0.5, 0.015, 0.36], "brass", { bev: 0.01 });
  const H = py - 0.36; S.lathe([0, 0.29, 0], [[0, 0], [0.2, 0], [0.2, 0.05], [0.13, 0.09], [0.095, 0.2], [0.075, 0.32], [0.068, H - 0.3], [0.09, H - 0.24], [0.11, H - 0.16], [0.07, H - 0.1], [0.06, H], [0, H]], "brass", { seg: 40 });
  S.box([0, py - 0.03, 0], [0.09, 0.07, 0.12], "steel", { bev: 0.015 }); S.rod([0, py, -0.15], [0, py, 0.15], 0.03, "chrome");
  const sy = py - 1.98; S.box([0, sy, 0.085], [0.4, 0.1, 0.01], "ceramic", { bev: 0.006 });
  for (let k = -3; k <= 3; k++) { const a = k * 0.075; S.box([Math.sin(a) * 1.92, py - Math.cos(a) * 1.92 - (k ? 0.015 : 0.03), 0.097], [0.006, k ? 0.03 : 0.045, 0.002], k ? [0.1, 0.1, 0.1] : [0.7, 0.1, 0.08], { rz: a, bev: 0 }); }
  /* the beam: brass, thicker in the middle, turned by the tilt (held level while the balance is being put together);
     a pointer fixed under it swings over the scale */
  const tilt = !st || S.building ? 0 : st.tL !== st.tR ? L3b_clamp((st.tL - st.tR) / Math.max(st.tL, st.tR, 1) * 0.6, -0.26, 0.26) : st.r.ok ? 0 : 0.05 * Math.sin(t * 2.6);
  S.step("横梁和指针", "再把铜横梁正中的刀口轻轻搁到立柱顶上的支点上，左右两臂一样长。横梁下面固定着一根长指针，垂下来正对着刻度板，空着的时候指针应停在正中。");
  S.extrude([0, py, 0], [[-Lb - 0.05, -0.028], [-0.35, -0.05], [0, -0.075], [0.35, -0.05], [Lb + 0.05, -0.028], [Lb + 0.05, 0.028], [0.35, 0.05], [0, 0.07], [-0.35, 0.05], [-Lb - 0.05, 0.028]], 0.08, "brass", { rz: tilt, bev: 0.012 });
  const pd = [Math.sin(tilt), -Math.cos(tilt)]; S.rod([0, py, 0.11], [pd[0] * 1.9, py + pd[1] * 1.9, 0.11], 0.013, "steel", { bev: 0.004 }); S.cone([pd[0] * 1.9, py + pd[1] * 1.9, 0.11], [pd[0] * 1.98, py + pd[1] * 1.98, 0.11], 0.013, "steel");
  /* a pan hanging from each end of the beam */
  S.step("两个秤盘", "接着在横梁两头各挂一个铜秤盘：吊杆挂在横梁末端，三根细钢丝把盘子吊平。挂好以后先用手轻轻托住横梁，往盘里放东西时别让它乱晃。", { at: [-Lb * Math.cos(tilt), py - Lb * Math.sin(tilt) - hang + 0.1, 0] });
  const pans = []; for (const s of [-1, 1]) { const e = [s * Lb * Math.cos(tilt), py + s * Lb * Math.sin(tilt), 0], j = [e[0], e[1] - 0.2, 0], c = [e[0], e[1] - hang, 0];
    S.ball([e[0], e[1] + 0.01, 0], 0.05, "brass"); S.rod([e[0], e[1] - 0.02, 0], j, 0.018, "brass"); S.ball(j, 0.035, "brass");
    for (let k = 0; k < 3; k++) { const a = k / 3 * Math.PI * 2 + 0.52; S.rod(j, [c[0] + Math.cos(a) * Rp * 0.97, c[1] + Rp * 0.12, Math.sin(a) * Rp * 0.97], 0.008, "steel", { bev: 0 }); }
    S.lathe(c, [[0, 0], [Rp * 0.7, 0], [Rp * 0.93, Rp * 0.06], [Rp, Rp * 0.12], [Rp * 0.985, Rp * 0.135], [Rp * 0.91, Rp * 0.08], [Rp * 0.69, Rp * 0.024], [0, Rp * 0.024]], "brass", { seg: 56 }); pans.push(c); }
  /* the model molecules on the two pans: one model per molecule (or per `unit` molecules when there are very many) */
  const load = s => { if (!st) return; const c = pans[s]; for (const q of st.packs[s].out) L3b_mol(S, q.m, [c[0] + q.x * st.u, c[1] + Rp * 0.024, c[2] + q.z * st.u], st.u, L3b_hash(q.k + 1, s + 3) * 6.283, st.lite); };
  S.step("左盘：反应物", "然后照着方程式的左边，把反应物的分子模型摆进左盘。黑球是碳，白球是氢，红球是氧，蓝球是氮，小棍是化学键；系数是几，就放几个这样的分子。");
  load(0);
  S.step("右盘：生成物", "再照着方程式的右边，把生成物的分子模型摆进右盘。在这台天平上，每个原子球都算一样重，所以哪边原子多，哪边就重。");
  load(1);
  S.step("松开横梁", "最后慢慢松开托着横梁的手，让它自己摆。哪边原子多，哪边就往下沉；指针停在正中间、每种原子两边一样多，方程式就配平了。", { at: [0, py + 0.05, 0] });
  if (!st) { S.label([0, py + 0.1, 0], "方程式有问题", "bad"); return { at: [0, 1.95, 0] }; }
  const { r, tL, tR } = st;
  const status = r.orphan.length ? "不可能的反应：" + r.orphan.slice(0, 2).join("、") : r.ok ? (st.common > 1 ? "对上了，还能约分 " + st.common : "配平了") : "还没配平 " + st.okN + " / " + st.els.length;
  S.label([0, py + 0.08, 0], status, r.orphan.length ? "bad" : r.ok ? (st.common > 1 ? "gold" : "mint") : "gold");
  S.label([pans[0][0] - Rp * 0.6, pans[0][1] + 0.05, Rp * 0.5], "左 " + tL + " 个原子" + (st.unit > 1 ? "（每个模型 = " + st.unit + " 个分子）" : ""), "ink"); S.label([pans[1][0] + Rp * 0.6, pans[1][1] + 0.05, Rp * 0.5], "右 " + tR + " 个原子", "ink");
  return { at: [0, 1.95, 0] }; } };

LAB3D.titration = { cam: { d: 9.3, yaw: -0.36, pitch: 0.22, at: [0.95, 2.05, -0.55] }, build(p, t, S, M) {
  const pH = M.titration(p.Ca, p.Va, p.Cb, p.Vb), Veq = p.Ca * p.Va / p.Cb, over = p.Vb > Veq * 1.03 + 0.05;
  const hex = p.ind === 0 ? (pH < 8.2 ? null : pH < 10 ? "#f7a8cf" : "#e0469a") : p.ind === 1 ? (pH < 3.1 ? "#e5484d" : pH < 4.4 ? "#f08a3c" : "#f5d33f") : (pH < 5 ? "#e5484d" : pH < 8 ? "#a678c8" : "#3b6fd4");
  const lvl = L3b_clamp((p.Va + p.Vb) / 130, 0.15, 1), rem = L3b_clamp((80 - p.Vb) / 80, 0, 1), fz = -0.45, ty = 0.128;
  S.floor(6.5, 0);
  /* the retort stand; on its foot a white tile (so the colour change shows) and the conical flask with acid and indicator */
  S.step("铁架台", "先把铁架台放在实验台中间：沉的底座在下，竖杆朝上，摇一摇不晃才算放稳。");
  L3P.stand(S, -0.168, -1.2, 5.1);
  S.step("白瓷板", "再在底座上铺一块白瓷板。白色垫在下面，瓶里的颜色一变就看得清清楚楚。");
  S.box([0, 0.113, fz], [0.56, 0.015, 0.56], "ceramic", { bev: 0.006 });
  S.step("锥形瓶（装酸）", "然后把锥形瓶放在白瓷板正中。瓶里先用移液管量好要测的酸，再滴两三滴指示剂，轻轻摇匀。");
  const surf = L3P.flask(S, [0, ty, fz], 0.55, 1.45, lvl, hex ? L3b_hex(hex) : null);
  /* the burette in its clamp: sodium hydroxide falls from 0 to 80 mL as it is let out; the tap is open while it drips */
  const bp = [0, ty + 1.25, fz], bh = 3.1, br = 0.075;
  S.step("滴定管夹", "接着把滴定管夹拧在竖杆上，高度大约在锥形瓶口上方一拃，夹口朝向瓶子，拧紧螺丝。");
  L3P.clamp(S, [-0.168, 3.6, -1.2], [0, 3.6, fz - br - 0.02]); S.ring([0, 3.6, fz], br + 0.025, 0.014, "alu", { n: 20 });
  S.step("滴定管（装碱）", "现在把滴定管竖直夹进夹子里，下端的尖嘴伸进锥形瓶口一点点。管里装好已知浓度的氢氧化钠，先放掉一点赶走尖嘴里的气泡，再读一下起始刻度。");
  L3P.burette(S, bp, br, bh, rem, null, p.Vb < 80); const lvY = bp[1] + bh * 0.12 + bh * 0.86 * rem;
  /* the pH electrode dipping in the flask; its cable runs to a tablet */
  S.step("pH 电极", "再把 pH 电极斜着伸进锥形瓶，玻璃泡要完全泡在液体里，但不要碰到瓶底和瓶壁。");
  const e0 = [0.075, ty + 0.2, fz + 0.02], e1 = [0.2, ty + 1.75, fz + 0.06], e2 = [0.235, ty + 2.25, fz + 0.07];
  S.ball(e0, 0.042, "glass", { op: 0.4 }); S.rod(e0, e1, 0.032, "glass", { op: 0.3 }); S.rod(e1, e2, 0.038, [0.16, 0.17, 0.2], { rough: 0.4 });
  /* the tablet leans back on an aluminium stand; its app draws the titration curve as the base goes in. P(x, v, w) is a
     point of the tablet (x across, v up the screen, w out of it) */
  S.step("平板和数据线", "最后把平板立在旁边，接上电极的数据线，打开记录软件，屏幕上会画出 pH 随滴入量变化的曲线。");
  const th = 0.26, ry = -0.3, T0 = [2.45, 1.3, -0.9], c = Math.cos(th), sn = Math.sin(th), cy = Math.cos(ry), sy = Math.sin(ry), o = { rx: -th, ry };
  const P = (x, v, w = 0) => { const y = v * c + w * sn, z = -v * sn + w * c; return [T0[0] + x * cy + z * sy, T0[1] + y, T0[2] - x * sy + z * cy]; };
  const foot = P(0, -0.3, -0.45); S.box([foot[0], 0.02, foot[2]], [0.5, 0.02, 0.32], "alu", { ry, bev: 0.015 }); S.rod([foot[0], 0.03, foot[2]], P(0, -0.25, -0.03), 0.06, "alu", { bev: 0.01 });
  S.box(P(0, -0.87, 0.03), [0.55, 0.03, 0.07], "alu", { ...o, bev: 0.012 });
  S.box(P(0, 0, -0.012), [1.23, 0.835, 0.022], [0.72, 0.73, 0.75], { ...o, metal: 1, rough: 0.35, bev: 0.03 }); S.box(P(0, 0, 0.011), [1.216, 0.821, 0.003], "black", { ...o, rough: 0.06, bev: 0.002 });
  S.box(P(0, 0.01, 0.0145), [1.13, 0.74, 0.0015], [0.93, 0.95, 0.97], { ...o, e: 0.7, rough: 0.05, bev: 0 });
  const cb = P(-1.23, -0.4, 0); S.path([e2, [0.32, ty + 2.55, fz + 0.04], [0.8, 2.55, -0.55], [1.1, 1.75, -0.55], [cb[0] - 0.12, cb[1] - 0.05, cb[2] + 0.04], cb], 0.018, [0.14, 0.14, 0.15], { ov: false, cap: true, rough: 0.5 });
  const sw = 0.018, gx = v => -1.0 + L3b_clamp(v, 0, 80) / 80 * 2.0, gy = h => -0.56 + L3b_clamp(h, 0, 14) / 14 * 1.16, G = (v, h) => P(gx(v), gy(h), sw), cv = [];
  for (let i = 0; i <= 160; i++) { const v = i / 2; cv.push(G(v, M.titration(p.Ca, p.Va, p.Cb, v))); } S.path(cv, 0.011, [0.1, 0.36, 0.78]);
  S.rod(G(0, 7), G(80, 7), 0.005, [0.55, 0.58, 0.62], { ov: true, a: 0.7 }); S.rod(G(0, 0), G(80, 0), 0.006, [0.2, 0.22, 0.25], { ov: true, a: 0.8 }); S.rod(G(0, 0), G(0, 14), 0.006, [0.2, 0.22, 0.25], { ov: true, a: 0.8 });
  if (Veq <= 80) S.rod(G(Veq, 0), G(Veq, 14), 0.007, [0.85, 0.6, 0.1], { ov: true, a: 0.85 });
  S.ball(G(p.Vb, pH), 0.04, over ? [0.85, 0.15, 0.12] : [0.95, 0.45, 0.1], { ov: true });
  S.step("开始滴定", "一切装好，开始滴定：慢慢拧开滴定管的活塞，一滴一滴往下滴，同时轻轻摇锥形瓶。快到终点时颜色会闪一下又褪掉，这时要更慢；颜色不再褪去，就是终点，马上关上活塞读数。");
  if (p.Vb < 80) { const u = (t % 0.8) / 0.8, top = bp[1] - 0.01, y = top - (top - surf[1]) * u * u; S.blob([0, y, fz], [0.022, 0.032, 0.022], "water", { op: 0.6 }); }
  S.label([0, surf[1] - 0.2, fz + 0.45], "pH " + pH.toFixed(2), over ? "bad" : pH > 4 && pH < 10 ? "gold" : "ink");
  S.label(over ? G(p.Vb, pH) : G(Math.min(Veq, 80), 13), over ? "滴过头 " + L3b_num(p.Vb - Veq) + " mL" : "终点 " + L3b_num(Veq) + " mL", over ? "bad" : "gold");
  S.label([0, lvY, fz + br], "滴入 " + L3b_num(p.Vb) + " mL", "glass");
  return { at: [0.95, 2.05, -0.55] }; } };

LAB3D.rate = { cam: { d: 10.4, yaw: 0.36, pitch: 0.3, at: [-0.45, 1.2, 0.1] }, build(p, t, S, M) {
  const k = M.arrhenius(p.Ea, 25, p.T), hill = 0.35 + p.Ea / 200 * 2.2, Tk = p.T + 273.15;
  /* the energy curve: reactants in the left hollow, a ridge as high as the activation energy, products lower on the right */
  const E = x => 0.55 - 0.4 / (1 + Math.exp(-3 * x)) + (hill - 0.35) * Math.exp(-x * x / 0.55) + 0.9 * Math.max(0, Math.abs(x) - 2.5) ** 2;
  S.floor(6.5, 0);
  /* the reaction flask: on a hot plate, or in a bowl of iced water when it is cold (while it is being put together the
     plate is still off: its knob at the lowest, its lamp dark) */
  const fx = -3.3, fz = 0.8, cold = p.T < 15; let fy;
  S.step("加热板或冰水", "先准备控制温度的东西：要加热，就把电热板放平，旋钮先拧到最小，周围别放易燃的东西；要降温，就在大烧杯里装上冰水，多放些冰块。");
  if (cold) { L3P.beaker(S, [fx, 0, fz], 1.08, 0.75, 0.72, null); fy = 0.04;
    for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2 + 0.3, rr = 0.84 + 0.08 * L3b_hash(i, 1); S.box([fx + Math.cos(a) * rr, 0.5 + 0.03 * Math.sin(t * 1.3 + i), fz + Math.sin(a) * rr], [0.11, 0.09, 0.1], "ice", { rx: L3b_hash(i, 2) * 2, ry: L3b_hash(i, 3) * 3, rz: L3b_hash(i, 4), bev: 0.025 }); } }
  else { S.box([fx, 0.2, fz], [0.82, 0.2, 0.84], [0.87, 0.88, 0.86], { rough: 0.35, bev: 0.06 }); S.box([fx, 0.415, fz - 0.03], [0.73, 0.016, 0.73], "ceramic", { bev: 0.01 }); fy = 0.43;
    const knob = (x, a) => { S.lathe([x, 0.2, fz + 0.84], [[0, 0], [0.12, 0], [0.12, 0.06], [0.1, 0.085], [0, 0.085]], [0.15, 0.15, 0.16], { axis: [0, 0, 1], rough: 0.4 }); S.box([x + Math.cos(a) * 0.06, 0.2 + Math.sin(a) * 0.06, fz + 0.927], [0.055, 0.01, 0.003], "ceramic", { rz: a, bev: 0 }); };
    const heat = p.T > 25 && !S.building; knob(fx - 0.32, 2.2 - 4.4 * L3b_clamp(S.building ? 0 : p.T / 300, 0, 1)); knob(fx + 0.18, 0.4); S.rod([fx + 0.55, 0.2, fz + 0.83], [fx + 0.55, 0.2, fz + 0.865], 0.035, heat ? [1, 0.45, 0.1] : [0.45, 0.35, 0.28], heat ? { e: 2 } : { rough: 0.2 }); }
  S.step("锥形瓶", "再把装着反应液的锥形瓶放上去：加热时放在电热板正中，降温时稳稳坐进冰水里。液体装到瓶子一半左右就够了。");
  const fr = 0.62, fh = 1.5, surf = L3P.flask(S, [fx, fy, fz], fr, fh, 0.55, null), nr = fr * 0.3, cy = fh * 0.68;
  /* a cork with the thermometer through it */
  S.step("塞子和温度计", "然后把温度计穿过软木塞，塞到瓶口，下端的红色玻璃泡要泡进液体里。塞子只轻轻塞上，不能塞死：反应会放出气体，憋在瓶里会把瓶子胀破。");
  S.lathe([fx, fy + fh * 0.95, fz], [[0, 0], [nr * 0.92, 0], [nr * 1.12, 0.17], [0, 0.17]], [0.68, 0.5, 0.32], { rough: 0.85, tex: 3 });
  L3P.thermometer(S, [fx + 0.05, fy + 0.06, fz], 2.55, L3b_clamp((p.T + 30) / 230, 0.02, 1), 1.1);
  /* a block of wood carved to that curve */
  S.step("能量坡木块", "接着在旁边摆上这块刻成山坡形状的木块，它是一张能量图：左边的低谷是反应前，中间的山顶是要翻过去的活化能，右边更低的谷是反应后。");
  const bx = 0.9, bz = -0.55, base = 0.16, prof = []; for (let i = 0; i <= 64; i++) { const x = -3.2 + 6.4 * i / 64; prof.push([x, base + E(x)]); } prof.push([3.2, 0], [-3.2, 0]);
  S.extrude([bx, 0, bz], prof, 2.3, "wood", { color: [0.74, 0.53, 0.33], bev: 0.03 });
  /* steel ball bearings for the molecules: they rattle harder when hot; each one rolls over the ridge as often as the rate
     allows and comes out as product (brass) */
  S.step("钢珠（分子）", "再往左边的低谷里放一把钢珠，每颗钢珠代表一个分子。分子要攒够了劲，翻过山顶，才能变成生成物；翻过去的用铜色珠子表示。");
  const rnd = M.rng(11), amp = 0.18 + 0.35 * L3b_clamp(Tk / 600, 0, 1.4), rate = L3b_clamp(0.05 * k, 0, 1.2);
  for (let i = 0; i < 22; i++) { const off = rnd(), z = -0.9 + 1.8 * rnd(), ph = rnd() * 6.3, sp = 0.6 + 0.8 * rnd(), w = 3 + 4 * rnd(), u = (off * 0.72 + t * rate * sp) % 1;
    const jig = Math.sin(t * w + ph) * amp; let x;
    if (u < 0.75) x = -1.8 + jig; else if (u < 0.88) { const s = (u - 0.75) / 0.13; x = -1.8 + 3.6 * s; } else x = 1.8 + jig;
    S.ball([bx + x, base + E(x) + 0.1, bz + z + Math.sin(t * w * 0.7 + ph) * 0.06], 0.1, u >= 0.88 ? "brass" : "chrome"); }
  /* gas bubbles rising through the liquid: more and faster as the reaction speeds up */
  S.step("开始反应", "最后打开电热板，或者让冰水把瓶子冷下来，反应就开始了：温度越高，瓶里的气泡冒得越多越快，木坡上的钢珠抖得越厉害，翻过山顶的也越多。");
  const nb = k < 0.01 ? 0 : L3b_clamp(Math.round(3 * Math.pow(k, 0.4)), 1, 26), spd = 0.25 + 0.3 * L3b_clamp(Math.log10(k + 1), 0, 3), lh = surf[1] - fy - 0.06;
  for (let i = 0; i < nb; i++) { const u = (t * spd * (0.7 + 0.6 * L3b_hash(i, 5)) + L3b_hash(i, 3)) % 1, y = fy + 0.05 + u * lh, rad = fr - (fr - nr) * L3b_clamp((y - fy) / cy, 0, 1), a = L3b_hash(i, 7) * 6.283, rr = (0.15 + 0.55 * L3b_hash(i, 9)) * rad * 0.8;
    S.ball([fx + Math.cos(a) * rr, y, fz + Math.sin(a) * rr], 0.022 + 0.03 * u, "glass", { op: 0.6 }); }
  S.label([bx + 1.8, base + E(1.8) + 0.1, bz + 1.0], k >= 1 ? "快 " + L3b_num(k) + " 倍" : "慢到 " + L3b_num(k) + " 倍", k > 1000 ? "bad" : k < 0.2 ? "blue" : "mint");
  S.label([fx + 0.05, fy + 0.2 + 2.55 * L3b_clamp((p.T + 30) / 230, 0.02, 1), fz], L3b_num(p.T) + " °C", p.T > 200 || p.T < -30 ? "bad" : "ink");
  S.label([bx, base + E(0) + 0.02, bz - 1.0], "活化能 " + L3b_num(p.Ea) + " kJ/mol", "gold");
  return { at: [-0.45, 1.2, 0.1] }; } };

/* ---- mathematics: wires over graph paper on a drawing board ---- */
/* a drawing board leaning back like a drafting easel, so the studio light falls on the paper. P(x, v, w) takes a point of
   the board (x across, v up the paper from the bench, w out of the paper) into the scene, d(…) a direction; o(ang) turns
   a part lying on the paper by ang within it; n is the way the paper faces */
function L3b_easel(th) { const c = Math.cos(th), s = Math.sin(th);
  return { n: [0, s, c], P: (x, v, w = 0) => [x, v * c + w * s, -v * s + w * c], d: (dx, dv, dw = 0) => [dx, dv * c + dw * s, -dv * s + dw * c],
    o: (ang = 0) => ({ rx: Math.atan2(-s, c * Math.cos(ang)), rz: Math.asin(c * Math.sin(ang)), ry: Math.atan2(s * Math.sin(ang), Math.cos(ang)) }) }; }
/* a sheet of graph paper on that board in a thin aluminium frame, a ledge along the bottom and two struts behind; lines
   printed every `step`, darker every fifth, lined up with the origin (ox, oy); the axes printed in black. Drawn in three
   parts so it can be put up a step at a time: "stand" the ledge it stands on and the struts behind, "board" the board
   with its paper and frame, "axes" the two axes */
function L3b_graph(S, E, x0, x1, v0, v1, ox, oy, step, part) { const cx = (x0 + x1) / 2, cv = (v0 + v1) / 2, hx = (x1 - x0) / 2, hv = (v1 - v0) / 2, o = E.o(0);
  if (part === "stand") { S.box(E.P(cx, v0 - 0.1, 0.03), [hx + 0.12, 0.035, 0.1], "alu", { ...o, bev: 0.015 });
    for (const s of [-1, 1]) { const top = E.P(cx + s * (hx - 0.45), v1 - 0.35, -0.1); S.rod(top, [top[0], 0.02, top[2] - 1.1], 0.03, "alu", { bev: 0.01 }); S.rod([top[0], 0, top[2] - 1.1], [top[0], 0.03, top[2] - 1.1], 0.05, "rubber"); } return; }
  if (part === "board") { S.box(E.P(cx, cv, -0.04), [hx, hv, 0.036], "paper", { ...o, bev: 0.004 });
    for (const s of [-1, 1]) { S.box(E.P(cx, cv + s * (hv + 0.03), -0.04), [hx + 0.06, 0.03, 0.05], "alu", { ...o, bev: 0.012 }); S.box(E.P(cx + s * (hx + 0.03), cv, -0.04), [0.03, hv, 0.05], "alu", { ...o, bev: 0.012 }); }
    const minor = [], major = [], w = -0.002;
    for (let k = Math.ceil((x0 - ox) / step - 1e-9); ox + k * step <= x1 + 1e-9; k++) { const x = ox + k * step; (k % 5 ? minor : major).push(E.P(x, v0, w), E.P(x, v1, w)); }
    for (let k = Math.ceil((v0 - oy) / step - 1e-9); oy + k * step <= v1 + 1e-9; k++) { const v = oy + k * step; (k % 5 ? minor : major).push(E.P(x0, v, w), E.P(x1, v, w)); }
    S.lines(minor, [0.4, 0.6, 0.7], { a: 0.35 }); S.lines(major, [0.28, 0.48, 0.6], { a: 0.65 }); return; }
  if (ox >= x0 && ox <= x1) S.box(E.P(ox, cv, -0.003), [0.008, hv, 0.0025], [0.12, 0.12, 0.13], { ...o, bev: 0 }); if (oy >= v0 && oy <= v1) S.box(E.P(cx, oy, -0.003), [hx, 0.008, 0.0025], [0.12, 0.12, 0.13], { ...o, bev: 0 }); }
/* a push pin stuck into the paper at p (its point), its coloured plastic head out along n */
const L3b_pin = (S, p, n, col, s = 1) => { S.rod(p, L3b_add(p, L3b_mul(n, 0.035 * s)), 0.006 * s, "steel", { bev: 0 });
  S.lathe(L3b_add(p, L3b_mul(n, 0.025 * s)), [[0, 0], [0.045 * s, 0], [0.047 * s, 0.012 * s], [0.026 * s, 0.022 * s], [0.022 * s, 0.038 * s], [0.052 * s, 0.045 * s], [0.054 * s, 0.056 * s], [0, 0.06 * s]], col, { axis: n, rough: 0.3 }); };
/* a bead threaded on the wire at c, its hole along the wire's direction d */
const L3b_bead = (S, c, d, col, s = 1) => S.lathe(c, [[0.032 * s, -0.07 * s], [0.07 * s, -0.064 * s], [0.094 * s, -0.03 * s], [0.1 * s, 0], [0.094 * s, 0.03 * s], [0.07 * s, 0.064 * s], [0.032 * s, 0.07 * s], [0.032 * s, -0.07 * s]], col, { axis: d, rough: 0.25 });
/* a curve bent from steel wire (pieces of [x, v] on the board), held a little off the paper by a steel post at each end */
function L3b_wire(S, E, segs, w) { for (const seg of segs) { S.path(seg.map(q => E.P(q[0], q[1], w)), 0.026, "steel", { ov: false, cap: true }); for (const q of [seg[0], seg[seg.length - 1]]) S.rod(E.P(q[0], q[1], -0.004), E.P(q[0], q[1], w), 0.012, "steel", { bev: 0.003 }); } }

LAB3D.quadratic = { cam: { d: 10.6, yaw: 0.18, pitch: 0.38, at: [0, 1.75, -0.8] }, build(p, t, S, M) {
  const E = L3b_easel(0.45), X = x => x * 0.4, Y = y => 2 + y * 0.09, f = x => p.a * x * x + p.b * x + p.c, z = 0.1, B = (x, y, w = z) => E.P(X(x), Y(y), w);
  S.floor(6, 0);
  S.step("画架", "先在桌上支好画架：前面的铝托条平放着地，后面两根撑脚斜着撑开，脚底的橡胶垫要踩稳，推一推不打滑。");
  L3b_graph(S, E, -4.25, 4.25, 0.14, 3.88, 0, 2, 0.2, "stand");
  S.step("画板和坐标纸", "再把画板斜靠上去，下沿搁在托条上，背面顶住撑脚。板上贴着坐标纸，印着一个个小方格，每五格有一条粗线，两条黑线是横轴和纵轴。");
  L3b_graph(S, E, -4.25, 4.25, 0.14, 3.88, 0, 2, 0.2, "board"); L3b_graph(S, E, -4.25, 4.25, 0.14, 3.88, 0, 2, 0.2, "axes");
  /* red pins where it crosses the x axis, a blue pin at the vertex */
  const RED = [0.78, 0.1, 0.08], BLUE = [0.15, 0.3, 0.75], root = x => L3b_pin(S, B(x, 0, 0), E.n, RED, 1.7);
  const r = p.a === 0 ? null : M.quad(p.a, p.b, p.c), r0 = p.a === 0 && p.b ? -p.c / p.b : null, top = !!r && Math.abs(r.vx) <= 10 && Math.abs(r.vy) <= 20;
  S.step("图钉（交点和顶点）", "接着先把关键的点算出来，用图钉按在纸上：红图钉按在曲线和横轴相交的地方，蓝图钉按在顶点，也就是曲线拐弯处最低或最高的那一点。");
  if (!r) { if (r0 !== null && Math.abs(r0) <= 10) root(r0); }
  else { r.roots.forEach(x => { if (Math.abs(x) <= 10) root(x); }); if (top) L3b_pin(S, B(r.vx, r.vy, 0), E.n, BLUE, 1.7); }
  /* a brass bead sliding to and fro along the wire around the vertex */
  const mid = r ? L3b_clamp(r.vx, -8, 8) : 0, xb = L3b_clamp(mid + 3 * Math.sin(t * 1.1), -10, 10), yb = f(xb), bead = isFinite(yb) && Math.abs(yb) <= 20;
  S.step("钢丝和铜珠", "然后照着函数把钢丝弯成曲线，先穿上一颗铜珠，再把两头的小钢柱插在纸上，让钢丝离开纸面一点，正好从图钉上方经过。", { at: bead ? B(xb, yb) : null });
  L3b_wire(S, E, L3b_pieces(f, -10, 10, 200, -20, 20, (x, y) => [X(x), Y(y)]), z);
  if (bead) L3b_bead(S, B(xb, yb), E.d(0.4, 0.09 * (2 * p.a * xb + p.b)), "brass", 1.3);
  S.step("推动铜珠", "最后轻轻推一下铜珠，让它沿着钢丝来回滑，看曲线在哪里往下走、在哪里往上走。顶点和横轴之间连了一条细蓝线，交点和顶点的位置也标出来了。", { at: bead ? B(xb, yb) : null });
  let labs = [], anchor = [B(0, 19, 0), B(0, 0, 0.05)];
  if (!r) { if (r0 !== null && Math.abs(r0) <= 10) anchor[1] = B(r0, 0, 0.05);
    labs = [["a = 0：一条直线", "gold"], [r0 === null ? (p.c === 0 ? "处处在横轴上" : "没有交点") : "交点 x = " + L3b_num(r0), "hot"]]; }
  else { const rx = r.roots.filter(x => Math.abs(x) <= 10); if (rx.length) anchor[1] = B(rx[rx.length - 1], 0, 0.05);
    if (top) { S.rod(B(r.vx, r.vy, 0.01), B(r.vx, 0, 0.01), 0.008, "blue", { ov: true, a: 0.6 }); anchor[0] = B(r.vx, r.vy); }
    labs = [["顶点 (" + L3b_num(r.vx) + ", " + L3b_num(r.vy) + ")", "blue"], [r.d < 0 ? "判别式 < 0：没有交点" : Math.abs(r.d) < 1e-9 ? "判别式 = 0：一个交点" : "判别式 " + L3b_num(r.d) + "：两个交点", r.d < 0 ? "gold" : "hot"]]; }
  S.label(anchor[0], labs[0][0], labs[0][1], p.a === 0 ? { free: true } : {}); S.label(anchor[1], labs[1][0], labs[1][1]);
  return { at: [0, 1.75, -0.8] }; } };

LAB3D.derivative = { cam: { d: 9.8, yaw: 0.18, pitch: 0.38, at: [0, 1.75, -0.8] }, build(p, t, S, M) {
  const fi = L3b_clamp(Math.round(p.fn) || 0, 0, 4), f = L3b_FNS[fi], d = L3b_DFS[fi](p.x), X = x => x * 0.9, Y = y => 2 + y * 0.3, z = 0.09;
  const E = L3b_easel(0.45), B = (x, y, w = z) => E.P(X(x), Y(y), w);
  S.floor(5.5, 0);
  S.step("画架", "先在桌上支好画架：前面的铝托条平放着地，后面两根撑脚斜着撑开，脚底的橡胶垫要踩稳，推一推不打滑。");
  L3b_graph(S, E, -3.85, 3.85, 0.14, 3.86, 0, 2, 0.15, "stand");
  S.step("画板和坐标纸", "再把画板斜靠上去，下沿搁在托条上，背面顶住撑脚。板上贴着坐标纸，印着一个个小方格，每五格有一条粗线，两条黑线是横轴和纵轴。");
  L3b_graph(S, E, -3.85, 3.85, 0.14, 3.86, 0, 2, 0.15, "board"); L3b_graph(S, E, -3.85, 3.85, 0.14, 3.86, 0, 2, 0.15, "axes");
  const y0 = f(p.x), y1 = f(p.x + p.h), sec = (y1 - y0) / p.h, inside = y => isFinite(y) && Math.abs(y) <= 6, slope = x => (f(x + 1e-4) - f(x - 1e-4)) / 2e-4;
  /* the curve bent from wire, with two beads on it: red at the point, blue a step h to the right */
  S.step("钢丝和两颗珠子", "然后照着函数把钢丝弯好，先穿上两颗珠子：红珠子停在要研究的那一点，蓝珠子停在它右边隔一小段的地方，再把两头的小钢柱插在纸上。", { at: inside(y0) ? B(p.x, y0) : null });
  L3b_wire(S, E, L3b_pieces(f, -4, 4, 240, -6, 6, (x, y) => [X(x), Y(y)]), z);
  if (inside(y0)) {
    if (inside(y1)) { const s1 = slope(p.x + p.h); L3b_bead(S, B(p.x + p.h, y1), E.d(0.9, 0.3 * (isFinite(s1) ? s1 : 0)), [0.2, 0.36, 0.78], 1.1); }
    L3b_bead(S, B(p.x, y0), E.d(0.9, 0.3 * (d !== null ? d : 0)), [0.82, 0.28, 0.1], 1.25); }
  S.step("量斜率", "最后量斜率：把蓝色细线穿过两颗珠子拉直，这是割线；再把钢尺贴着红珠子那里的曲线靠上，这是切线。两颗珠子越靠越近，割线就越接近切线，切线的斜率就是导数。");
  if (inside(y0)) {
    /* the secant: a blue thread pulled tight through the two beads */
    if (isFinite(sec)) { const g = L3b_pieces(x => y0 + sec * (x - p.x), Math.max(-4, p.x - 2.5), Math.min(4, p.x + 2.5), 60, -6, 6, (x, y) => [x, y]); for (const s of g) S.rod(B(...s[0]), B(...s[s.length - 1]), 0.01, [0.16, 0.3, 0.72], { rough: 0.7, bev: 0 }); }
    /* the tangent: a steel ruler laid against the curve at the point, on the side away from the bend; where there is
       none (the corner of |x|) it rocks between the two slopes */
    const sl = d !== null ? d : Math.sin(t * 2.2), ang = Math.atan2(sl * 0.3, 0.9), bend = f(p.x + 0.05) + f(p.x - 0.05) - 2 * y0, side = bend > 0 ? -1 : 1, nx = -Math.sin(ang) * side, ny = Math.cos(ang) * side, rw = z + 0.06, P0 = [X(p.x), Y(y0)];
    S.box(E.P(P0[0] + nx * 0.08, P0[1] + ny * 0.08, rw), [1.35, 0.08, 0.008], [0.8, 0.82, 0.84], { ...E.o(ang), metal: 1, rough: 0.3, bev: 0.004 });
    const tk = [], ca = Math.cos(ang), sa = Math.sin(ang); for (let k = -13; k <= 13; k++) { const L = k % 5 ? 0.04 : 0.07, x = k * 0.1; tk.push(E.P(P0[0] + x * ca, P0[1] + x * sa, rw + 0.009), E.P(P0[0] + x * ca + nx * L, P0[1] + x * sa + ny * L, rw + 0.009)); } S.lines(tk, [0.05, 0.05, 0.06], { a: 0.9 });
    if (d !== null && Math.abs(d * 0.3) < 2.2) { const a = E.P(P0[0], P0[1], rw + 0.02), q = E.P(P0[0] + 0.9, P0[1], rw + 0.02), r = E.P(P0[0] + 0.9, P0[1] + d * 0.3, rw + 0.02); S.rod(a, q, 0.008, "gold", { ov: true, a: 0.85 }); S.rod(q, r, 0.008, "gold", { ov: true, a: 0.85 }); } }
  const lp = inside(y0) ? B(p.x, y0) : B(L3b_clamp(p.x, -3.5, 3.5), 5.5);
  if (d === null) S.label(lp, fi === 3 ? "尖角：导数不存在" : "断开：导数不存在", "bad", inside(y0) ? {} : { free: true });
  else S.label(lp, "导数 " + d.toFixed(4), Math.abs(d) < 1e-9 ? "mint" : "hot", inside(y0) ? {} : { free: true });
  const both = inside(y1) && inside(y0);
  S.label(both ? B(p.x + p.h, y1) : B(L3b_clamp(p.x, -3.5, 3.5), 4.3), isFinite(sec) ? "割线 " + sec.toFixed(4) : "割线算不出", "blue", both ? {} : { free: true });
  return { at: [0, 1.75, -0.8] }; } };

/* the pips of a die of edge 1, made once as two shapes (the red one and four, as on Chinese dice, and the black rest),
   so that a whole die costs three parts. Faces: 1 up, 6 down, 2 front, 5 back, 3 right, 4 left (opposite faces add to 7) */
const L3b_PIPS = (() => { const P = { 1: [[0, 0]], 2: [[-1, -1], [1, 1]], 3: [[-1, -1], [0, 0], [1, 1]], 4: [[-1, -1], [1, -1], [-1, 1], [1, 1]], 5: [[-1, -1], [1, -1], [0, 0], [-1, 1], [1, 1]], 6: [[-1, -1], [1, -1], [-1, 0], [1, 0], [-1, 1], [1, 1]] };
  const F = { 1: [[0, 1, 0], [1, 0, 0], [0, 0, 1]], 6: [[0, -1, 0], [1, 0, 0], [0, 0, 1]], 2: [[0, 0, 1], [1, 0, 0], [0, 1, 0]], 5: [[0, 0, -1], [1, 0, 0], [0, 1, 0]], 3: [[1, 0, 0], [0, 0, 1], [0, 1, 0]], 4: [[-1, 0, 0], [0, 0, 1], [0, 1, 0]] };
  const make = (faces, key) => { const p = [], n = [], i = []; for (const f of faces) { const [N, U, V] = F[f], r = f === 1 ? 0.12 : 0.072;
      for (const [a, b] of P[f]) { const c = [0, 1, 2].map(k => N[k] * 0.506 + (U[k] * a + V[k] * b) * 0.25), base = p.length / 3; p.push(...c); n.push(...N);
        for (let s = 0; s <= 18; s++) { const g = s / 18 * Math.PI * 2; p.push(...[0, 1, 2].map(k => c[k] + (U[k] * Math.cos(g) + V[k] * Math.sin(g)) * r)); n.push(...N); } for (let s = 0; s < 18; s++) i.push(base, base + 1 + s, base + 2 + s); } }
    return { p, n, i, key }; };
  return { red: make([1, 4], "L3b_pipsRed"), blk: make([2, 3, 5, 6], "L3b_pipsBlack") }; })();
/* how a die lies to show each face on top */
const L3b_FACE = { 1: {}, 6: { rx: Math.PI }, 2: { rx: -Math.PI / 2 }, 5: { rx: Math.PI / 2 }, 3: { rz: Math.PI / 2 }, 4: { rz: -Math.PI / 2 } };
/* a die of edge s centred at c, turned by o; a loaded one is see-through red with its lead slug inside, by the 1 */
function L3b_die(S, c, s, o, loaded) { const h = s / 2;
  if (loaded) { S.box(c, [h, h, h], [0.74, 0.06, 0.05], { ...o, bev: s * 0.12, rough: 0.06, op: 0.5 }); S.box(L3b_add(c, L3b_rot(o, [0, s * 0.3, 0])), [s * 0.3, s * 0.07, s * 0.3], [0.42, 0.43, 0.45], { ...o, metal: 1, rough: 0.5, bev: s * 0.02 });
    for (const g of [L3b_PIPS.red, L3b_PIPS.blk]) S.mesh(c, g, [0.95, 0.95, 0.92], { ...o, s, rough: 0.4 }); return; }
  S.box(c, [h, h, h], [0.94, 0.92, 0.87], { ...o, bev: s * 0.16, rough: 0.26 }); S.mesh(c, L3b_PIPS.red, [0.72, 0.05, 0.05], { ...o, s, rough: 0.35 }); S.mesh(c, L3b_PIPS.blk, [0.05, 0.05, 0.06], { ...o, s, rough: 0.35 }); }

LAB3D.dice = { cam: { d: 9.6, yaw: 0.3, pitch: 0.36, at: [0, 1.3, 0.4] }, build(p, t, S, M) {
  const n = L3b_clamp(Math.round(p.n), 1, 12), N = Math.max(1, Math.round(p.N)), seed = p.seed || 0, r = L3b_memo("dice", [n, N, p.bias, seed].join(), () => L3b_X(M).dice(n, N, 42 + seed, p.bias));
  const k = r.counts.length, max = Math.max(...r.counts), mu = p.bias ? n * 4.5 : 3.5 * n, varr = (p.bias ? 3.25 : 35 / 12) * n, ym = Math.max(max / N, 1 / Math.sqrt(2 * Math.PI * varr)) * 1.15;
  const W = 7.2, bw = W / k, X = s => -W / 2 + (s - n + 0.5) * bw, H = v => v / ym * 3.2, y0 = 0.16, bz = -0.5, mode = r.counts.indexOf(max) + n;
  S.floor(6.5, 0);
  /* the tally: a walnut rail with one maple bar per total, as tall as how often that total came up (the most common
     one stained darker); a brass pointer on the rail's front edge marks this round's average */
  S.step("计数木架", "先把长条的胡桃木计数架放在桌子后面。它用来记录每次掷出的点数之和：每种和占一个位置，这个和出现得越多，那里的木条就摞得越高。");
  S.box([0, 0.08, bz], [W / 2 + 0.25, 0.08, 0.36], "wood", { color: [0.5, 0.31, 0.18], bev: 0.03 });
  /* the dice on a felt tray, thrown again every two seconds: they tumble, bounce and land showing the throw's faces
     (while it is being put together they just lie in the tray) */
  const cyc = Math.floor(t / 2), ph = (t % 2) / 2, rolling = !S.building && ph < 0.4, rr = M.rng((cyc * 7919 + seed * 101 + 1) >>> 0), rows = n > 6 ? 2 : 1, perRow = Math.ceil(n / rows), ds = 0.46;
  const tw = Math.max(1.6, perRow * 0.36 + 0.5), td = rows > 1 ? 0.95 : 0.65, tz = 1.6;
  S.step("骰子托盘", "再把铺着绿色绒布的木托盘放在前面。四边有木挡板，骰子掷进去不会滚出来；绒布软，骰子落下去不会弹得太远。");
  S.box([0, 0.03, tz], [tw, 0.03, td], "cloth", { color: [0.08, 0.34, 0.2], bev: 0.01 });
  for (const s of [-1, 1]) { S.box([0, 0.11, tz + s * (td + 0.05)], [tw + 0.1, 0.11, 0.05], "wood", { color: [0.45, 0.27, 0.15], bev: 0.025 }); S.box([s * (tw + 0.05), 0.11, tz], [0.05, 0.11, td], "wood", { color: [0.45, 0.27, 0.15], bev: 0.025 }); }
  S.step("骰子", "然后把骰子放进托盘。普通骰子六个面朝上的机会一样多，相对两面的点数加起来是七；灌了铅的骰子是透明红色的，里面藏着一块铅，更容易出六点。");
  for (let i = 0; i < n; i++) { const u = rr(), v = p.bias ? (u < 0.5 ? 6 : 1 + Math.floor((u - 0.5) * 10)) : 1 + Math.floor(u * 6), row = Math.floor(i / perRow), col = i % perRow, q = rolling ? 1 - ph / 0.4 : 0;
    const cx = (col - (perRow - 1) / 2) * 0.7 + q * 0.5 * (L3b_hash(cyc, i) - 0.5), cz = tz + (rows > 1 ? (row - 0.5) * 0.8 : 0) + q * 0.3 * (L3b_hash(i, cyc) - 0.5);
    const hop = rolling ? Math.abs(Math.sin(ph / 0.4 * Math.PI * 2)) * 0.55 * q : 0, spin = q * (9 + i * 0.7), b = L3b_FACE[v], yaw = (L3b_hash(cyc + 3, i) - 0.5) * 1.2;
    L3b_die(S, [cx, 0.06 + ds / 2 + hop, cz], ds, { rx: (b.rx || 0) + spin, rz: (b.rz || 0) + spin * 1.3, ry: yaw + spin * 0.7 }, !!p.bias); }
  S.step("开始掷骰子", "最后开始掷：每次把骰子一起掷出去，把朝上的点数加起来，在计数架对应的位置加高一点。掷的次数越多，木条排出来的形状就越接近理论上该有的样子。");
  const mx = L3b_clamp(X(r.mean), -W / 2, W / 2); S.cone([mx, 0.08, bz + 0.375], [mx, 0.2, bz + 0.375], 0.05, "brass", { rough: 0.25 });
  r.counts.forEach((v, i) => { if (!v) return; const h = Math.max(0.01, H(v / N)), s = i + n; S.box([X(s), y0 + h / 2, bz], [h / 2, bw * 0.4, 0.26], "wood", { color: s === mode ? [0.62, 0.3, 0.14] : [0.86, 0.68, 0.45], rz: Math.PI / 2, bev: Math.min(0.02, bw * 0.15) }); });
  /* the bell curve the bars should approach, and the theoretical mean, drawn over the board */
  if (n >= 2) { const cv = []; for (let i = 0; i <= 160; i++) { const x = n - 0.5 + (5 * n + 1) * i / 160; cv.push([X(x), y0 + H(Math.exp(-((x - mu) ** 2) / (2 * varr)) / Math.sqrt(2 * Math.PI * varr)), bz + 0.3]); } S.path(cv, 0.022, "hot"); }
  S.rod([X(mu), y0, bz + 0.3], [X(mu), 3.55, bz + 0.3], 0.008, "hot", { ov: true, a: 0.55 });
  S.label([X(mu), y0 + H(n >= 2 ? 1 / Math.sqrt(2 * Math.PI * varr) : max / N) + 0.15, bz + 0.3], "理论平均 " + mu.toFixed(2), "hot");
  S.label([mx, 0.2, bz + 0.375], "这一轮平均 " + r.mean.toFixed(3), "mint");
  if (p.bias) S.label([tw * 0.6, 0.2, tz + td], "灌了铅的骰子", "bad"); else if (N < 100) S.label([tw * 0.6, 0.2, tz + td], "只掷了 " + N + " 次", "gold");
  return { at: [0, 1.3, 0.4] }; } };

LAB3D.regression = { cam: { d: 10.6, yaw: 0.22, pitch: 0.38, at: [0, 1.75, -0.8] }, build(p, t, S, M) {
  const pts = Array.isArray(p.pts) ? p.pts.filter(q => Array.isArray(q) && isFinite(q[0]) && isFinite(q[1])) : [], X = x => -4 + L3b_clamp(x, 0, 10) * 0.8, Y = y => 0.2 + L3b_clamp(y, 0, 10) * 0.36, r = M.fit(pts), z = 0.14;
  const E = L3b_easel(0.45), B = (x, y, w = z) => E.P(X(x), Y(y), w), o = E.o(0);
  S.floor(6, 0);
  S.step("画架", "先在桌上支好画架：前面的铝托条平放着地，后面两根撑脚斜着撑开，脚底的橡胶垫要踩稳，推一推不打滑。");
  L3b_graph(S, E, -4.3, 4.3, 0.1, 3.95, -4, 0.2, 0.2, "stand");
  S.step("画板和坐标纸", "再把画板斜靠上去，下沿搁在托条上，背面顶住撑脚。板上贴着坐标纸，印着一个个小方格，每五格有一条粗线，方便按坐标找位置。");
  L3b_graph(S, E, -4.3, 4.3, 0.1, 3.95, -4, 0.2, 0.2, "board");
  /* the axes, and each data point a push pin (with many points only a round head, to stay light) */
  const many = pts.length > 60, YEL = [0.88, 0.68, 0.16], BLU = [0.2, 0.4, 0.84], PIN = [0.84, 0.3, 0.1];
  S.step("坐标轴和数据点", "接着沿着纸的左边和下边画出纵轴和横轴，再按每个数据的横坐标和纵坐标找到它的位置，按上一颗橙色图钉。图钉要按到底，不能歪。", { at: pts.length ? B(pts[0][0], pts[0][1]) : null });
  L3b_graph(S, E, -4.3, 4.3, 0.1, 3.95, -4, 0.2, 0.2, "axes");
  pts.forEach(([x, y]) => { if (many) S.ball(B(x, y), 0.055, PIN, { rough: 0.3 }); else L3b_pin(S, B(x, y, 0), E.n, PIN, 2.3); });
  /* the line: a red string pulled tight between two nails */
  S.step("拉线找直线", "最后拉一根红线，用橡皮筋把它和每颗图钉连起来，让橡皮筋上下的拉力互相平衡，再在两头钉上钢钉。透明方块的面积是每个点偏差的平方，这条线让它们加起来最小。");
  const line = r ? L3b_pieces(x => r.k * x + r.b, 0, 10, 80, 0, 10, (x, y) => [x, y]) : [];
  for (const s of line) { const a = s[0], b = s[s.length - 1]; S.rod(B(...a), B(...b), 0.011, [0.78, 0.13, 0.1], { rough: 0.8, bev: 0 });
    for (const q of [a, b]) { S.rod(B(q[0], q[1], -0.004), B(q[0], q[1], z + 0.04), 0.014, "steel", { bev: 0.004 }); S.rod(B(q[0], q[1], z + 0.04), B(q[0], q[1], z + 0.055), 0.03, "steel", { bev: 0.006 }); } }
  /* a rubber band pulls the string towards each pin (yellow above the line, blue below), and the square of that miss is
     a sheet of tinted acrylic standing out of the board: least squares makes the total area of these squares as small as
     possible */
  pts.forEach(([x, y], i) => {
    if (r && i < 100) { const yl = L3b_clamp(r.k * x + r.b, 0, 10), sv = Math.abs(Y(y) - Y(yl)), above = y > yl; if (sv > 0.01) { S.rod(B(x, y), B(x, yl), 0.016, above ? YEL : BLU, { rough: 0.5, bev: 0 });
      if (i < 60) S.box(E.P(X(x), (Y(y) + Y(yl)) / 2, sv / 2), [0.005, sv / 2, sv / 2], above ? YEL : BLU, { ...o, op: 0.34, rough: 0.08, bev: 0.002 }); } } });
  if (!r) S.label(E.P(0, 2.2, 0.2), pts.length < 2 ? "至少要两个点" : "一条竖线，画不出", "gold", { free: true });
  else { const last = line.length ? line[line.length - 1] : null, first = line.length ? line[0][0] : [5, 5];
    S.label(last ? B(...last[last.length - 1]) : B(9, 9), "R² " + r.r2.toFixed(3), r.r2 < 0.3 ? "bad" : "mint"); S.label(B(...first), "斜率 " + L3b_num(r.k), "ink");
    if (pts.length === 2) S.label(E.P(0, 3.6, z), "两个点：没有意义", "gold", { free: true }); }
  return { at: [0, 1.75, -0.8] }; } };

/* ---- computing: boards with chips, switches and LEDs ---- */
/* a small toggle switch on the board at p: a steel body, a threaded collar and a chrome lever thrown to +x when on */
function L3b_toggle(S, p, on) { S.box([p[0], p[1] + 0.08, p[2]], [0.16, 0.08, 0.12], [0.2, 0.22, 0.26], { rough: 0.45, bev: 0.02 }); S.rod([p[0], p[1] + 0.16, p[2]], [p[0], p[1] + 0.24, p[2]], 0.065, "chrome", { bev: 0.01 });
  const a = on ? 0.5 : -0.5, tip = [p[0] + Math.sin(a) * 0.34, p[1] + 0.24 + Math.cos(a) * 0.34, p[2]]; S.rod([p[0], p[1] + 0.22, p[2]], tip, 0.024, "chrome"); S.ball(tip, 0.034, "chrome"); }
/* a jumper wire arching from a to b */
const L3b_jump = (S, a, b, col, h = 0.35) => { const pts = []; for (let k = 0; k <= 8; k++) { const u = k / 8; pts.push([a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u + Math.sin(u * Math.PI) * h, a[2] + (b[2] - a[2]) * u]); } L3P.wire(S, pts, col, 0.022); };

/* the power corner every real board has: a barrel jack for the adapter and a smoothing capacitor beside it */
function L3b_power(S, x, z, by) { S.box([x, by + 0.14, z], [0.2, 0.14, 0.26], [0.1, 0.1, 0.11], { rough: 0.45, bev: 0.025 }); S.rod([x, by + 0.16, z - 0.27], [x, by + 0.16, z - 0.24], 0.09, "steel", { bev: 0.01 });
  L3P.capacitor(S, [x, by, z + 0.47], 0.42, 0.13); }

LAB3D.logic = { cam: { d: 8.1, yaw: 0.3, pitch: 0.64, at: [0, 0.35, -0.05] }, build(p, t, S, M) {
  const X = L3b_X(M); let L = null; try { L = X.logic(p.ex); } catch (e) { L = null; }
  const by = 0.2, cx = -0.2, cz = 0.55, bx = 2.2; S.floor(6, 0);
  S.step("电路板", "先把绿色电路板放在桌上，四个角的铜柱把它垫高，板子底下不碰桌面。板上铜色的细线是印好的导线，把各个零件连起来。");
  L3b_pcb(S, [0, 0, 0], 6.2, 3.9, by, [[[cx + 0.55, cz], [bx - 0.25, cz]], [[cx - 0.75, cz - 0.3], [cx - 0.75, -0.2], [-2.75, -0.2]], [[2.15, -1.2], [2.15, -0.12], [cx + 0.5, -0.12], [cx + 0.5, cz - 0.3]], [[-2.75, 1.75], [2.75, 1.75]], [[2.75, 1.75], [2.75, cz + 0.4]]]);
  S.step("电源接口", "再看右后角的电源部分：黑色方块是电源插口，以后插电源适配器；旁边的蓝色圆筒是电容，让电压更平稳。装零件的时候一直不要通电。");
  L3b_power(S, 2.15, -1.45, by);
  S.step("逻辑芯片", "然后把逻辑芯片插在板子中间，带小圆点的那一头是第一脚，方向不能插反。芯片里面就是与、或、非这些逻辑门。");
  L3b_dip(S, [cx, by, cz], 7, 1.4);
  const inp = p.inp && typeof p.inp === "object" ? p.inp : {}, n = L ? L.vars.length : 0, env = {}; if (L) L.vars.forEach(v => env[v] = inp[v] ? 1 : 0); const y = L ? L.fn(env) : 0, tb = L ? X.truth(L) : [], ones = tb.filter(v => v).length;
  /* a toggle switch for each input, a green LED (with its resistor) that lights while it is 1, a jumper wire to the chip;
     while it is being put together the power is off, so no LED or lamp is lit */
  const WC = [[0.78, 0.14, 0.1], [0.9, 0.74, 0.14], [0.15, 0.35, 0.8], [0.9, 0.9, 0.88]], q = 0.14, zOf = i => n > 1 ? 1.4 * i / (n - 1) : cz;
  S.step("开关和指示灯", "接着在左边装输入：每个输入一个拨动开关，拨向右是 1，拨向左是 0。旁边的绿色 LED 亮就表示这个输入是 1，它前面串着一个电阻，防止电流太大把灯烧坏。");
  if (L) L.vars.forEach((v, i) => { const zz = zOf(i), on = env[v]; L3b_toggle(S, [-2.6, by, zz], on); L3b_led(S, [-2.1, by, zz - 0.12], L3b_GRN, !!on && !S.building, 0.065);
    if (i < 4) L3P.resistor(S, [-2.1, by + 0.04, zz + 0.06], [-1.75, by + 0.04, zz + 0.06], 330); });
  S.step("跳线", "再用彩色跳线把每个开关那一路接到芯片的输入脚上，一个输入一根线，两头都要插牢，不要插错位置。");
  if (L) L.vars.forEach((v, i) => { const zz = zOf(i); L3b_jump(S, [-1.7, by + 0.03, zz + 0.06], [cx - 3 * q + (i % 7) * q, by + 0.03, cz + 0.3], WC[i % 4], 0.25 + 0.05 * i); });
  /* the output: a lamp in a ceramic socket that lights when the answer is 1 */
  S.step("灯座和灯泡", "然后在右边拧上白色灯座和小灯泡，它接在芯片的输出脚上：算出来是 1，灯就亮；是 0，灯就不亮。");
  if (L) { S.lathe([bx, by, cz], [[0, 0], [0.22, 0], [0.22, 0.16], [0.17, 0.2], [0, 0.2]], "ceramic"); L3P.bulb(S, [bx, by + 0.16, cz], 1.4, y && !S.building ? 1 : 0); }
  /* the truth table as rows of LEDs at the back: one column per input combination (inputs green, the answer amber),
     the present combination framed in white */
  const rowsN = tb.length, cur = L ? L.vars.reduce((m, v) => m * 2 + env[v], 0) : 0, cw = Math.min(0.36, 4.6 / rowsN), z0 = -1.5, dz = 0.25, zo = z0 + n * dz + 0.08, xm = -0.35;
  S.step("真值表指示灯", "后面这几排 LED 是真值表：每一列是一种开关组合，绿灯是这一列的输入，离你最近的一排琥珀色灯是这种组合算出来的结果。");
  tb.forEach((out, m) => { const x = xm + (m - (rowsN - 1) / 2) * cw; for (let i = 0; i < n; i++) L3b_led(S, [x, by, z0 + i * dz], L3b_GRN, !!((m >> (n - 1 - i)) & 1) && !S.building, 0.055); L3b_led(S, [x, by, zo], L3b_AMB, !!out && !S.building, 0.065); });
  S.step("通电", "最后把接线再检查一遍，插上电源。拨动左边的开关，看灯泡亮不亮；后面白框框住的那一列，就是现在这种开关组合。");
  if (!L) { S.label([cx, by + 0.6, cz], "表达式有问题", "bad"); return { at: [0, 0.35, -0.05] }; }
  { const x = xm + (cur - (rowsN - 1) / 2) * cw, x0 = x - cw * 0.45, x1 = x + cw * 0.45, za = z0 - 0.15, zb = zo + 0.16; for (const [a, b] of [[[x0, za], [x1, za]], [[x1, za], [x1, zb]], [[x1, zb], [x0, zb]], [[x0, zb], [x0, za]]]) S.box([(a[0] + b[0]) / 2, by + 0.003, (a[1] + b[1]) / 2], [Math.abs(b[0] - a[0]) / 2 + 0.012, 0.003, Math.abs(b[1] - a[1]) / 2 + 0.012], [0.92, 0.92, 0.88], { bev: 0 }); }
  S.label([bx, by + 1.2, cz], "输出 " + y, y ? "gold" : "dim");
  if (n) S.label([-2.6, by + 0.45, n > 1 ? 0.7 : cz], L.vars.map(v => v + (n <= 2 ? " = " : "") + env[v]).join(n <= 2 ? "，" : " "), "ink");
  S.label([xm, by + 0.15, z0 - 0.1], ones === 0 ? "永远是 0" : ones === rowsN ? "永远是 1" : "为 1：" + ones + " / " + rowsN + " 种", ones === 0 || ones === rowsN ? "gold" : "mint");
  return { at: [0, 0.35, -0.05] }; } };

LAB3D.adder = { cam: { d: 8.3, yaw: 0.24, pitch: 0.62, at: [-0.5, 0.35, 0] }, build(p, t, S, M) {
  const A = L3b_clamp(Math.round(p.A), 0, 15), B = L3b_clamp(Math.round(p.B), 0, 15), r = M.add4(A, B), sg = v => v > 7 ? v - 16 : v, bin = v => v.toString(2).padStart(4, "0");
  const bad = p.mode === 1 ? sg(A) + sg(B) !== sg(r.sum) : !!r.carry, xs = i => 1.65 - i * 1.2, by = 0.2;
  /* the carry ripples from the lowest bit (right) to the highest (left): each bit's answer is ready a moment after the one before */
  const ph = t % 4, ready = i => ph >= 0.4 + i * 0.6, tracks = [];
  for (let i = 0; i < 4; i++) { const x = xs(i); tracks.push([[x - 0.12, -1.4], [x - 0.28, -1.25], [x - 0.28, -0.36]], [[x + 0.12, -1.4], [x + 0.28, -1.25], [x + 0.28, -0.36]], [[x, 0.16], [x, 1.05]], [[x - 0.4, -0.1], [x - 0.84, -0.1]]); }
  tracks.push([[2.4, -1.1], [2.4, -0.6], [2.15, -0.6]], [[-3.3, 1.65], [2.4, 1.65]]);
  S.floor(6, 0);
  S.step("电路板", "先把长条电路板放平，四角的铜柱垫稳。板上有四组一模一样的线路，每组管二进制数的一位，最右边那组是最低位。");
  L3b_pcb(S, [-0.5, 0, 0], 6.6, 4.0, by, tracks.map(tr => tr.map(q => [q[0] + 0.5, q[1]])));
  S.step("电源接口", "再看右后角的电源部分：黑色方块是电源插口，旁边的蓝色圆筒是电容，让电压平稳。装零件的时候一直不要通电。");
  L3b_power(S, 2.4, -1.35, by);
  /* a full adder chip for each bit */
  S.step("全加器芯片", "然后每一位插一块全加器芯片，带小圆点的一头都朝同一边。每块芯片把这一位的 A、B，再加上右边一位送来的进位，算出这一位的和与新的进位。", { at: [xs(0), by + 0.2, -0.1] });
  r.bits.forEach((b, i) => L3b_dip(S, [xs(i), by, -0.1], 4, 1.5));
  /* the two input bits: a red DIP switch with two white sliders (pushed back for 1) and an LED for each (dark while it is
     being put together: the power is not on yet) */
  S.step("输入开关", "接着在后排装输入：每一位一个红色拨码开关，里面两个白色小拨杆，左边管 A，右边管 B，往后推是 1。旁边绿灯亮表示 A 这一位是 1，蓝灯亮表示 B 这一位是 1。", { at: [xs(0), by + 0.15, -1.55] });
  r.bits.forEach((b, i) => { const x = xs(i);
    S.box([x, by + 0.06, -1.55], [0.3, 0.06, 0.17], [0.72, 0.12, 0.1], { rough: 0.4, bev: 0.02 }); for (const [dx, v] of [[-0.12, b.a], [0.12, b.b]]) S.box([x + dx, by + 0.13, -1.55 + (v ? -0.06 : 0.06)], [0.05, 0.025, 0.06], [0.94, 0.94, 0.9], { rough: 0.4, bev: 0.01 });
    L3b_led(S, [x - 0.28, by, -1.15], L3b_GRN, !!b.a && !S.building, 0.065); L3b_led(S, [x + 0.28, by, -1.15], L3b_BLU, !!b.b && !S.building, 0.065); });
  /* each bit's sum LED in front of its chip */
  S.step("和的指示灯", "再在每块芯片前面装一个红色的大 LED，显示这一位加出来的结果：亮是 1，不亮是 0。从左往右读，就是二进制的和。", { at: [xs(0), by + 0.5, 1.15] });
  r.bits.forEach((b, i) => L3P.led(S, [xs(i), by, 1.15], L3b_RED, b.s && ready(i) ? 1 : 0, 0.85));
  /* the carry LED left of each chip (lit once the carry has arrived); the carry out of the top bit: in unsigned mode a 1
     here is an overflow (red), in two's complement just a carry (amber) */
  S.step("进位指示灯", "然后在每块芯片左边装一个琥珀色的小灯，亮了表示这一位有进位，要送给左边一位。最左边单独的那个大灯，是最高位再往外送出去的进位。", { at: [xs(0) - 0.6, by + 0.1, 0.12] });
  r.bits.forEach((b, i) => L3b_led(S, [xs(i) - 0.6, by, 0.12], L3b_AMB, !!(b.cout && ready(i)), 0.065));
  const co = r.carry, done = ready(3), cx = xs(3) - 0.9; L3P.led(S, [cx, by, -0.1], co && p.mode === 0 ? L3b_RED : L3b_AMB, co && done ? 1 : 0, 1.1);
  /* the carry running from bit to bit */
  S.step("通电", "最后插上电源，拨好两个数。进位像接力一样，从最右边一位一位往左传，每一位要等右边的进位到了，才能算出最后的结果。");
  r.bits.forEach((b, i) => { const x = xs(i); if (b.cout && ph >= 0.4 + i * 0.6 && ph < 1.0 + i * 0.6) { const u = (ph - 0.4 - i * 0.6) / 0.6; S.ball([x - 0.4 - 0.44 * u, by + 0.05, -0.1], 0.05, "gold", { ov: true }); } });
  const lineA = p.mode === 1 ? "(" + sg(A) + ") + (" + sg(B) + ") = " + (sg(A) + sg(B)) : A + " + " + B + " = " + (A + B);
  S.label([-0.15, by + 0.2, -1.55], lineA, "ink");
  S.label([xs(0) + 0.2, by + 0.6, 1.15], bad ? "溢出！存下 " + (p.mode === 1 ? sg(r.sum) : r.sum) : "4 位结果 " + (p.mode === 1 ? sg(r.sum) : r.sum), bad ? "bad" : "mint");
  S.label([cx, by + 0.8, -0.1], "和 " + (r.carry ? "1 " : "") + bin(r.sum), "hot");
  return { at: [-0.5, 0.35, 0] }; } };

/* instruction colours: load, add, subtract, store, jump, halt (the marks, and the plastic caps of the memory cells) */
const L3b_OPC = ["blue", "green", "violet", "gold", "hot", "steel"], L3b_CAP = [[0.18, 0.36, 0.72], [0.24, 0.55, 0.26], [0.45, 0.32, 0.66], [0.88, 0.66, 0.16], [0.86, 0.36, 0.14], [0.62, 0.63, 0.65]];
/* where memory cell i sits: the 16 places round the edge of a 5 × 5 square, clockwise from the front left */
const L3b_cell = i => { const g = 1.15, k = ((i % 16) + 16) % 16; return k < 5 ? [(k - 2) * g, 2 * g] : k < 8 ? [2 * g, (6 - k) * g] : k < 13 ? [(10 - k) * g, -2 * g] : [-2 * g, (k - 14) * g]; };
/* a byte shown as eight LED segments in a dark module (lit = 1, the highest bit on the left), along x or turned by ry */
function L3b_byte(S, c, v, col, ry = 0) { S.box([c[0], c[1] + 0.05, c[2]], [0.4, 0.05, 0.17], [0.13, 0.13, 0.14], { ry, rough: 0.4, bev: 0.015 });
  for (let b = 0; b < 8; b++) if ((v >> b) & 1) { const q = L3b_rot({ ry }, [(3.5 - b) * 0.095, 0, 0]); S.box([c[0] + q[0], c[1] + 0.102, c[2] + q[2]], [0.034, 0.004, 0.12], col, { ry, e: 1.5, rough: 0.2, bev: 0 }); } }

LAB3D.cpu = { cam: { d: 9.8, yaw: 0.28, pitch: 0.78, at: [0, 0.3, 0.1] }, build(p, t, S, M) {
  let s = p.cpu && Array.isArray(p.cpu.mem) && p.cpu.mem.length === 16 ? p.cpu : null, err = "";
  if (!s) try { if (p.prog === 4) { s = M.cpuNew(0); s.mem = L3b_X(M).cpuParse(p.code); } else s = M.cpuNew(L3b_clamp(Math.round(p.prog) || 0, 0, 3)); } catch (e) { s = null; err = e.message; }
  const by = 0.2, inward = i => { const c = L3b_cell(i), k = ((i % 16) + 16) % 16; return k < 5 ? [0, -1] : k < 8 ? [-1, 0] : k < 13 ? [0, 1] : [1, 0]; };
  const ledAt = i => { const c = L3b_cell(i), w = inward(i); return [c[0] + w[0] * 0.42, c[1] + w[1] * 0.42]; };
  S.floor(6, 0);
  S.step("电路板", "先把方形电路板放平，四角的铜柱把它垫起来。从中间向四周伸出去的铜线，是处理器连到每一格内存的线路。");
  L3b_pcb(S, [0, 0, 0], 6.4, 6.4, by, Array.from({ length: 16 }, (_, i) => { const q = ledAt(i), a = Math.atan2(q[1], q[0]); return [[Math.cos(a) * 1.0, Math.sin(a) * 1.0], [q[0] * 0.9, q[1] * 0.9]]; }));
  /* the processor in the middle */
  S.step("处理器芯片", "再把处理器芯片放在正中间，四边的引脚对准焊盘，角上的小圆点是第一脚。它一次只做一件事：取一条指令，照着做，再去取下一条。");
  L3P.chip(S, [0, by, 0], 1.25, 1.25, 28, [0.17, 0.17, 0.18]);
  const acc = s ? L3b_clamp(+s.acc || 0, 0, 255) : 0, pc = s ? L3b_clamp(Math.round(s.pc) || 0, 0, 15) : 0, live = !!s && !s.halted && !s.crashed;
  /* a socket for every memory cell, a small LED beside it that lights at the cell being executed (while it is being put
     together nothing runs yet: no cell LED lit, the accumulator dark, the cap being executed pushed fully home) */
  S.step("内存插座", "接着围着芯片装一圈十六个内存插座，从左前角金色小方块旁边那一格开始，依次是第 0 到第 15 格。每格旁边有个小 LED，正在执行哪一格，哪一格的灯就亮。", { at: [L3b_cell(0)[0], by + 0.1, L3b_cell(0)[1]] });
  for (let i = 0; i < 16; i++) { const c = L3b_cell(i), ry = inward(i)[0] ? Math.PI / 2 : 0; S.box([c[0], by + 0.03, c[1]], [0.45, 0.03, 0.27], [0.2, 0.2, 0.22], { ry, rough: 0.5, bev: 0.012 }); }
  S.box([L3b_cell(0)[0] - 0.62, by + 0.003, L3b_cell(0)[1]], [0.06, 0.003, 0.06], [0.92, 0.82, 0.4], { metal: 1, rough: 0.3, bev: 0 });
  if (s) for (let i = 0; i < 16; i++) { const here = i === pc, q = ledAt(i); L3b_led(S, [q[0], by, q[1]], here && s.crashed ? L3b_RED : here && s.halted ? L3b_AMB : L3b_GRN, here && !S.building, 0.05); }
  /* the accumulator's eight LEDs in front of the processor */
  S.step("累加器显示", "然后在芯片前面装累加器的显示条：八个小灯就是八个二进制位，亮是 1，灭是 0，左边是最高位。累加器就像处理器手边的一张草稿纸。");
  if (s) L3b_byte(S, [0, by, 1.25], S.building ? 0 : acc, L3b_AMB);
  /* each cell: an instruction is a cap in its colour (load blue, add green, subtract violet, store yellow, jump orange,
     halt grey); data is a byte of red LEDs */
  S.step("程序和数据", "再把程序和数据放进内存：每条指令是一个彩色帽子，蓝色取数、绿色加、紫色减、黄色存数、橙色跳转、灰色停机；放数据的格子用一排红灯显示数字。", { at: [L3b_cell(0)[0], by + 0.2, L3b_cell(0)[1]] });
  if (s) for (let i = 0; i < 16; i++) { const c = L3b_cell(i), v = s.mem[i], ry = inward(i)[0] ? Math.PI / 2 : 0, here = i === pc;
    if (Array.isArray(v)) { const op = L3b_clamp(v[0] | 0, 0, 5); S.box([c[0], by + 0.06 + 0.07 + (here && live && !S.building ? 0.05 : 0), c[1]], [0.38, 0.07, 0.22], L3b_CAP[op], { ry, rough: 0.35, bev: 0.03 }); }
    else L3b_byte(S, [c[0], by + 0.06, c[1]], L3b_clamp(+v || 0, 0, 255) | 0, L3b_RED, ry); }
  /* the bus from the processor to the cell being read, and for an instruction with an address, an arch to that cell */
  S.step("运行程序", "最后通电运行：处理器沿着亮起来的线路去读当前那一格，照着指令去做；要用到别的格子时，会有一道弧线连过去。一直做到停机为止。");
  if (!s) { S.label([0, by + 0.6, 0], "程序有问题", "bad"); return { at: [0, 0.3, 0.1] }; }
  const pcC = L3b_cell(pc), pq = ledAt(pc), ins = s.mem[pc];
  S.path([[0, by + 0.25, 0], [pq[0], by + 0.25, pq[1]]], 0.02, live ? "mint" : "dim", { a: 0.8 });
  if (live) { const u = (t * 0.9) % 1; S.ball([pq[0] * (1 - u), by + 0.25, pq[1] * (1 - u)], 0.05, "mint", { ov: true }); }
  if (Array.isArray(ins) && ins[0] !== 5) { const ad = L3b_clamp(ins[1] | 0, 0, 15), q = L3b_cell(ad), arc = [], col = L3b_OPC[L3b_clamp(ins[0] | 0, 0, 5)];
    for (let k = 0; k <= 30; k++) { const u = k / 30; arc.push([pcC[0] + (q[0] - pcC[0]) * u, by + 0.35 + Math.sin(u * Math.PI) * 1.5, pcC[1] + (q[1] - pcC[1]) * u]); }
    if (ad !== pc) { S.path(arc, 0.018, col, { a: 0.85 }); if (live) { const u = (t * 0.6) % 1, j = Math.min(30, Math.floor(u * 30)); S.ball(arc[j], 0.05, col, { ov: true }); } } }
  const res = p.prog < 4 && M.cpuPrograms[p.prog] ? M.cpuPrograms[p.prog].result : null;
  S.label([pcC[0], by + 0.3, pcC[1]], s.halted ? "停机" : Array.isArray(ins) ? "第 " + pc + " 格：" + M.CPU_OPS[L3b_clamp(ins[0] | 0, 0, 5)] + (ins[0] === 5 ? "" : " " + ins[1]) : "第 " + pc + " 格是数据 " + ins, s.crashed ? "bad" : "mint");
  S.label([0.4, by + 0.1, 1.25], "累加器 " + acc, "mint");
  S.label([0.5, by + 0.32, -0.55], s.crashed ? "崩溃：把数据当指令" : s.looping ? "死循环" : s.halted ? (res !== null ? "已停机，第 " + res + " 格 = " + s.mem[res] : "已停机") : "已执行 " + (s.steps || 0) + " 步", s.crashed || s.looping ? "bad" : s.halted ? "gold" : "ink");
  return { at: [0, 0.3, 0.1] }; } };

LAB3D.sort = { cam: { d: 10.4, yaw: 0.3, pitch: 0.28, at: [0, 1.6, 0] }, build(p, t, S, M) {
  const n = L3b_clamp(Math.round(p.n), 2, 80), r = L3b_memo("sort", [n, p.algo, p.order].join(), () => L3b_X(M).sortTrace(n, p.algo, 9, p.order)), dur = 5, tt = t % (dur + 1.5), done = tt >= dur;
  const F = r.frames.length, pos = done ? F - 1 : Math.min(F - 1, tt / dur * F), fi = Math.min(F - 1, Math.floor(pos)), f = r.frames[fi], W = 8, bw = W / n, at = i => -W / 2 + (i + 0.5) * bw;
  S.floor(6, 0);
  /* the rack: a walnut base with a back rail and end stops */
  S.step("底板", "先把长长的胡桃木底板平放在桌子中间，摆正、放平，按一按四个角都不翘。它要够长，能把所有木块并排立在上面。");
  S.box([0, 0.06, 0], [W / 2 + 0.3, 0.06, 0.5], "wood", { color: [0.48, 0.29, 0.16], bev: 0.025 });
  S.step("挡板", "再装上后面的长挡板和两头的挡块。木块立起来以后靠着后挡板，两头也挡住了，排的时候就不会倒，也不会滑出去。", { at: [0, 0.3, -0.44] });
  S.box([0, 0.2, -0.44], [W / 2 + 0.3, 0.14, 0.06], "wood", { color: [0.48, 0.29, 0.16], bev: 0.02 });
  for (const s of [-1, 1]) S.box([s * (W / 2 + 0.24), 0.26, 0], [0.06, 0.14, 0.44], "wood", { color: [0.48, 0.29, 0.16], bev: 0.02 });
  S.step("木块", "然后把木块一块块立到架子上，木块越高，代表的数越大。一开始的顺序可以是打乱的、已经排好的，或者完全倒过来的。");
  /* the two blocks being swapped now: one lifts and passes over the other (only when the swaps are slow enough to see) */
  let sw = null; if (!done && fi + 1 < F && dur / F > 0.1) { const g = r.frames[fi + 1], d = []; f.forEach((v, i) => { if (v !== g[i]) d.push(i); }); if (d.length === 2) sw = { a: d[0], b: d[1], u: pos - fi }; }
  f.forEach((v, i) => { const h = v / n * 3.4; let x = at(i), y = 0.12, zz = 0;
    if (sw && (i === sw.a || i === sw.b)) { const e = sw.u * sw.u * (3 - 2 * sw.u), to = i === sw.a ? sw.b : sw.a; x = at(i) + (at(to) - at(i)) * e; if (i === sw.a) { y += Math.sin(Math.PI * e) * 0.5; zz = Math.sin(Math.PI * e) * 0.35; } }
    const placed = v === i + 1; S.box([x, y + h / 2, zz], [h / 2, bw * 0.4, 0.3], "wood", { color: placed ? (done ? [0.36, 0.66, 0.36] : [0.3, 0.52, 0.32]) : [0.86, 0.67, 0.44], rz: Math.PI / 2, bev: Math.min(0.03, bw * 0.15) }); });
  S.step("开始排序", "最后开始排序：每次比较两块木块的高矮，顺序不对就把它们对调。已经到了最终位置的木块会变成绿色，旁边记着一共比较了多少次。");
  const n2 = n * (n - 1) / 2, worst = p.algo === 2 && r.cmp > 0.8 * n2, best = r.cmp === n - 1;
  S.label([0, 3.95, 0], ["冒泡排序", "插入排序", "快速排序"][p.algo] || "排序", "ink", { free: true });
  S.label([W / 2 - 0.5, 0.12, 0.5], "比较了 " + r.cmp + " 次", worst ? "bad" : best ? "mint" : r.cmp > 0.6 * n2 ? "gold" : "mint");
  const ends = [-W / 2 + 0.3, 0.12, 0.5]; if (worst) S.label(ends, "最坏情况：退化成 n²/2", "bad"); else if (best) S.label(ends, "最好情况：n − 1 次", "mint"); else if (done) S.label(ends, "排好了", "green");
  return { at: [0, 1.6, 0] }; } };

LAB3D.amdahl = { cam: { d: 8.6, yaw: 0.38, pitch: 0.3, at: [-0.25, 1.55, 0] }, build(p, t, S, M) {
  const f = L3b_clamp(p.par / 100, 0, 1), n = Math.max(1, Math.round(p.n)), Sp = M.amdahl(f, n), lim = f < 1 ? 1 / (1 - f) : Infinity, H = 3.6, waste = Sp / n < 0.5 && n > 1;
  /* time goes upwards. Left: one core does all the work. Right: the serial part (red-stained blocks) still runs on one core
     while the others wait (the clear spacer), then the parallel part (maple blocks) is shared out, so the stack is lower
     by the speed-up */
  const SER = [0.6, 0.24, 0.12], PAR = [0.87, 0.69, 0.46], y0 = 0.115;
  S.floor(6, 0);
  /* a processor package with its lid off: green substrate, the bare silicon, a few tiny capacitors */
  const pkg = (x, half, die) => { S.box([x, 0.045, 0], [half, 0.045, half], "pcb", { bev: 0.02, ts: 0.4 }); S.box([x, 0.1, 0], [die, 0.012, die], "silicon", { bev: 0.004 });
    for (let k = 0; k < 6; k++) { const a = k / 6 * Math.PI * 2 + 0.4, rr = (die + half) / 2; S.box([x + Math.cos(a) * rr * 0.98, 0.1, Math.sin(a) * rr * 0.98], [0.05, 0.012, 0.025], [0.6, 0.45, 0.3], { ry: a, rough: 0.5, bev: 0.004 }); } };
  const lx = -1.9, cx = 1.25, D = 2.4, Lc = Math.min(n, 64), g = Math.ceil(Math.sqrt(Lc)), cs = D / g, ys = (1 - f) * H, hp = Math.max(0.02, f / n * H);
  const at = i => [cx - D / 2 + (i % g + 0.5) * cs, -D / 2 + (Math.floor(i / g) + 0.5) * cs];
  S.step("单核处理器", "先在左边放一块揭开了盖子的处理器：绿色的是基板，中间亮亮的那一小块是硅芯片，它只有一个核。周围的小方块是贴片电容。");
  pkg(lx, 0.58, 0.4);
  S.step("多核处理器", "再在右边放一块大一些的多核处理器。芯片上一格一格的小方块，每一格就是一个核，它们可以同时干活。");
  pkg(cx, D / 2 + 0.35, D / 2 + 0.06);
  for (let i = 0; i < Lc; i++) { const [x, z] = at(i); S.box([x, y0 - 0.002, z], [cs * 0.42, 0.008, cs * 0.42], "silicon", { color: [0.4, 0.42, 0.52], bev: 0.002 }); }
  /* the work on one core: the serial part below, the parallel part on top */
  S.step("单核的工作", "接着在单核上竖着摞木块，木块的高度代表要花的时间：下面红色的是只能一步一步做的串行部分，上面浅色的是能分给大家一起做的并行部分。");
  if (f < 1) S.box([lx, y0 + (1 - f) * H / 2, 0], [(1 - f) * H / 2, 0.3, 0.3], "wood", { color: SER, rz: Math.PI / 2, bev: 0.025 });
  if (f > 0) S.box([lx, y0 + (1 - f) * H + f * H / 2, 0], [f * H / 2, 0.3, 0.3], "wood", { color: PAR, rz: Math.PI / 2, bev: 0.025 });
  /* the same work on many cores */
  S.step("多核分工", "然后在右边摆上同样的工作：红色的串行部分只能放在一个核上，其他核只能等着，用透明垫块垫高；浅色的并行部分平分给所有的核，每个核上的木块就矮多了。");
  const [x0, z0] = at(0); if (f < 1) S.box([x0, y0 + ys / 2, z0], [ys / 2, cs * 0.38, cs * 0.38], "wood", { color: SER, rz: Math.PI / 2, bev: Math.min(0.025, cs * 0.1) });
  if (f > 0) { if (n <= 64) for (let i = 0; i < Lc; i++) { const [x, z] = at(i); S.box([x, y0 + ys + hp / 2, z], [hp / 2, cs * 0.38, cs * 0.38], "wood", { color: PAR, rz: Math.PI / 2, bev: Math.min(0.02, hp * 0.3, cs * 0.1) }); }
    else { S.box([cx, y0 + ys + hp / 2, 0], [D / 2, hp / 2, D / 2], "wood", { color: PAR, bev: Math.min(0.02, hp * 0.3) }); const v = [], y = y0 + ys + hp + 0.004; for (let k = 1; k < 16; k++) { const u = -D / 2 + D * k / 16; v.push([cx + u, y, -D / 2], [cx + u, y, D / 2], [cx - D / 2, y, u], [cx + D / 2, y, u]); } S.lines(v, [0.25, 0.15, 0.08], { a: 0.7 }); }
    /* the cores that wait during the serial part hold their work up on a clear acrylic spacer */
    if (f < 1 && n > 1) S.box([cx, y0 + ys / 2, 0], [D / 2, ys / 2, D / 2], "glass", { op: 0.1, bev: 0.02 }); }
  /* a clock climbing both stacks at the same speed: the right one finishes first */
  const tau = ((t % 5) / 4) * H, endR = H / Sp, yl = y0 + Math.min(tau, H), yr = y0 + Math.min(tau, endR);
  S.step("开始计时", "最后开始计时：两边的圆圈以同样的速度往上爬，爬到木块顶就算做完。右边先到顶，快了几倍就是加速比；红框是核再多也快不过去的上限。", { at: [cx, yr, D / 2 + 0.25] });
  S.ring([lx, yl, 0], 0.48, 0.016, tau >= H ? "green" : "gold", { n: 32 }); S.ring([cx, yr, 0], D / 2 + 0.25, 0.016, tau >= endR ? "green" : "gold", { n: 48 });
  let limAt = [cx, y0, D / 2 + 0.35];
  if (isFinite(lim) && lim > 1 && n > 1) { const yLim = y0 + H / lim, e = D / 2 + 0.18; S.path([[cx - e, yLim, -e], [cx + e, yLim, -e], [cx + e, yLim, e], [cx - e, yLim, e]], 0.01, "bad", { closed: true }); limAt = [cx + e, yLim, e]; }
  S.label([lx, y0 + H + 0.05, 0], "1 核", "ink");
  S.label([cx, Math.max(y0 + ys + hp, 0.3) + 0.05, 0], n + " 核：快 " + Sp.toFixed(2) + " 倍", waste ? "gold" : "mint");
  S.label(limAt, isFinite(lim) ? "上限 " + L3b_num(lim) + " 倍" : "没有上限", "hot");
  return { at: [-0.25, 1.55, 0] }; } };
