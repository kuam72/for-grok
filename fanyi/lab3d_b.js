/* Virtual lab in three dimensions, part b: the 3D models for the chemistry, mathematics and computing experiments
   of lab_3.js (balancing an equation on a scale of atoms, a titration with burette and flask, molecules climbing an
   energy hill, a parabola and a derivative as tracks with a rolling ball and a tangent plank, dice and a histogram of
   towers, data points with their squared residuals, a logic board with switches and a lamp, a 4-bit ripple adder,
   a 16-cell computer around its processor, sorting towers and multi-core time towers).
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

/* ---- chemistry ---- */
/* colours of atoms, close to the usual model-kit colours */
const L3b_ATOM = { H: [0.92, 0.94, 0.96], C: [0.42, 0.44, 0.5], O: [1, 0.32, 0.3], N: [0.35, 0.5, 1], S: [1, 0.86, 0.3], Cl: [0.4, 0.9, 0.35], Fe: [0.95, 0.5, 0.25], Na: [0.7, 0.5, 1], Ca: [0.55, 0.85, 0.55], K: [0.75, 0.45, 0.95], P: [1, 0.6, 0.2], Cu: [0.85, 0.55, 0.35], Mg: [0.5, 0.9, 0.5], Al: [0.75, 0.7, 0.75], Au: [1, 0.8, 0.3], Ag: [0.8, 0.82, 0.85], Zn: [0.6, 0.65, 0.85] };
const L3b_PAL = ["gold", "violet", "green", "hot", "blue", "mint"];

LAB3D.balance = { cam: { d: 10, yaw: 0.3, pitch: 0.42 }, build(p, t, S, M) {
  const X = L3b_X(M); let eq = null; try { eq = X.equation(p.eq); } catch (e) { eq = null; }
  S.grid(4, 0.5, 0); S.box([0, 0.08, 0], [1.1, 0.08, 0.6], "steel"); S.rod([0, 0.16, 0], [0, 3.05, 0], 0.07, "steel"); S.cone([0, 2.9, 0], [0, 3.12, 0], 0.16, "gold");
  const Lb = 2.2, py = 3.15;
  const scale = (tilt, ok) => { const end = s => [s * Lb * Math.cos(tilt), py + s * Lb * Math.sin(tilt), 0];
    S.box([0, py, 0], [Lb + 0.05, 0.05, 0.08], ok ? "mint" : "steel", { rz: tilt, glow: ok ? 0.25 : 0 });
    /* the pointer: a needle fixed to the beam */
    S.rod([0, py, 0.1], [-Math.sin(tilt) * 0.8, py + Math.cos(tilt) * 0.8, 0.1], 0.025, ok ? "mint" : "bad", { glow: 0.3 });
    const pans = []; for (const s of [-1, 1]) { const e = end(s), c = [e[0], e[1] - 1.65, 0]; S.ball(e, 0.06, "ink");
      for (let k = 0; k < 3; k++) { const a = k / 3 * Math.PI * 2 + 0.5; S.rod(e, [c[0] + Math.cos(a) * 0.95, c[1] + 0.04, Math.sin(a) * 0.95], 0.008, "dim", { a: 0.6 }); }
      S.rod([c[0], c[1] - 0.03, 0], [c[0], c[1] + 0.03, 0], 1.0, [0.45, 0.5, 0.55], { a: 0.55 }); S.ring([c[0], c[1] + 0.03, 0], 1.0, 0.02, "steel", { n: 40 }); pans.push(c); }
    return pans; };
  if (!eq) { scale(0, false); S.label([0, 4.4, 0], "方程式有问题", "bad"); return { at: [0, 2, 0] }; }
  const sp = eq.left.concat(eq.right), n = sp.length, given = Array.isArray(p.coef) && p.coef.length === n && p.coef.every(v => Number.isFinite(v) && v >= 1);
  const coef = given ? p.coef : new Array(n).fill(1), r = X.eqCheck(eq, coef), els = r.els, sum = o => els.reduce((s, e) => s + (o[e] || 0), 0), tL = sum(r.L), tR = sum(r.R);
  /* the heavier side (more atoms) goes down; equal counts of different atoms make it wobble */
  const tilt = tL !== tR ? L3b_clamp((tL - tR) / Math.max(tL, tR, 1) * 0.6, -0.26, 0.26) : r.ok ? 0 : 0.05 * Math.sin(t * 2.6), pans = scale(tilt, r.ok);
  /* atoms: one row per element, the same row on both pans, so the rows can be compared */
  const per = Math.max(4, Math.floor(100 / Math.max(1, els.length))), most = Math.max(1, ...els.map(e => Math.max(r.L[e] || 0, r.R[e] || 0))), unit = Math.ceil(most / per), br = 0.14;
  els.forEach((e, j) => { const z = els.length > 1 ? -0.7 + 1.4 * j / (els.length - 1) : 0, col = L3b_ATOM[e] || L3b_PAL[j % L3b_PAL.length], same = r.L[e] === r.R[e];
    [r.L[e] || 0, r.R[e] || 0].forEach((cnt, side) => { const c = pans[side], k = Math.ceil(cnt / unit), cols = 5;
      for (let i = 0; i < k; i++) { const lay = Math.floor(i / cols), q = i % cols; S.ball([c[0] - 0.6 + q * 0.3 + (lay % 2) * 0.12, c[1] + 0.03 + br + lay * 0.24, z], br, col, { glow: same ? 0.15 : 0 }); } }); });
  const okN = els.filter(e => r.L[e] === r.R[e]).length, gcd = (a, b) => b ? gcd(b, a % b) : a, common = coef.reduce(gcd);
  const status = r.orphan.length ? "不可能的反应：" + r.orphan.slice(0, 2).join("、") : r.ok ? (common > 1 ? "对上了，还能约分 " + common : "配平了") : "还没配平 " + okN + " / " + els.length;
  S.label([0, 4.5, 0], status, r.orphan.length ? "bad" : r.ok ? (common > 1 ? "gold" : "mint") : "gold");
  S.label([pans[0][0], pans[0][1] - 0.45, 0], "左 " + tL + " 个原子" + (unit > 1 ? "（每球 " + unit + "）" : ""), "ink"); S.label([pans[1][0], pans[1][1] - 0.45, 0], "右 " + tR + " 个原子", "ink");
  return { at: [0, 2.1, 0] }; } };

LAB3D.titration = { cam: { d: 10, yaw: 0.3, pitch: 0.22 }, build(p, t, S, M) {
  const pH = M.titration(p.Ca, p.Va, p.Cb, p.Vb), Veq = p.Ca * p.Va / p.Cb, over = p.Vb > Veq * 1.03 + 0.05;
  const hex = p.ind === 0 ? (pH < 8.2 ? null : pH < 10 ? "#f7a8cf" : "#e0469a") : p.ind === 1 ? (pH < 3.1 ? "#e5484d" : pH < 4.4 ? "#f08a3c" : "#f5d33f") : (pH < 5 ? "#e5484d" : pH < 8 ? "#a678c8" : "#3b6fd4");
  const liq = hex ? L3b_hex(hex) : [0.8, 0.9, 1], la = hex ? 0.85 : 0.42, lvl = L3b_clamp((p.Va + p.Vb) / 130, 0.15, 1);
  S.grid(4, 0.5, 0); S.box([-0.6, 0.04, 0], [1.6, 0.04, 1.2], "steel", { a: 0.6 });
  /* the conical flask: glass cone with a neck, the liquid as stacked discs that narrow upwards */
  const Hc = 2.35, R0 = 1.0, hL = 1.35 * lvl, rad = y => R0 * (1 - y / Hc) * 0.95;
  S.cone([0, 0.08, 0], [0, 0.08 + Hc, 0], R0, "glass", { a: 0.24 }); S.ring([0, 0.1, 0], R0, 0.02, "glass", { n: 40, a: 0.7 }); S.rod([0, 1.6, 0], [0, 2.35, 0], 0.3, "glass", { a: 0.2 }); S.ring([0, 2.35, 0], 0.3, 0.02, "glass", { n: 28 });
  const k = 7; for (let i = 0; i < k; i++) { const y0 = hL * i / k, y1 = hL * (i + 1) / k; S.rod([0, 0.09 + y0, 0], [0, 0.09 + y1, 0], rad((y0 + y1) / 2), liq, { a: la, glow: hex ? 0.15 : 0 }); }
  /* the burette: liquid level falls as base is let out (0 to 80 mL), a stopcock and a drop */
  const b0 = 2.85, b1 = 5.1, rem = L3b_clamp((80 - p.Vb) / 80, 0, 1);
  S.rod([0, b0, 0], [0, b1, 0], 0.12, "glass", { a: 0.22 }); if (rem > 0.005) S.rod([0, b0, 0], [0, b0 + (b1 - b0) * rem, 0], 0.095, [0.75, 0.88, 1], { a: 0.6, glow: 0.2 });
  for (let m = 0; m <= 8; m++) S.ring([0, b1 - (b1 - b0) * m / 8, 0], 0.125, 0.01, "dim", { n: 20, a: 0.7 });
  S.box([0, b0 - 0.08, 0], [0.22, 0.05, 0.05], "steel"); S.rod([0, b0 - 0.15, 0], [0, b0 - 0.02, 0], 0.05, "glass", { a: 0.4 }); S.cone([0, b0 - 0.15, 0], [0, b0 - 0.45, 0], 0.05, "glass", { a: 0.5 });
  S.rod([-1.7, 0.08, 0], [-1.7, 5.4, 0], 0.05, "steel"); S.box([-0.85, 4.3, 0], [0.85, 0.04, 0.04], "steel"); S.box([0, 4.3, 0], [0.16, 0.08, 0.16], "steel");
  if (p.Vb < 80) { const u = (t % 0.8) / 0.8, top = b0 - 0.5, bot = 0.09 + hL; S.blob([0, top - (top - bot) * u * u, 0], [0.05, 0.07, 0.05], [0.7, 0.85, 1], { a: 0.8, glow: 0.3 }); }
  /* the pH meter beside it: the titration curve as a tube, with the endpoint and the present point */
  const gx = v => 1.5 + v / 80 * 2.8, gy = h => 0.4 + L3b_clamp(h, 0, 14) / 14 * 3.2;
  S.box([2.9, 2.0, -0.12], [1.55, 1.75, 0.03], [0.1, 0.12, 0.14], { a: 0.5 }); S.edges([2.9, 2.0, -0.12], [1.55, 1.75, 0.03], "dim", { a: 0.5 });
  const cv = []; for (let i = 0; i <= 160; i++) { const v = i / 2; cv.push([gx(v), gy(M.titration(p.Ca, p.Va, p.Cb, v)), 0]); } S.path(cv, 0.03, "mint", { glow: 0.2 });
  S.rod([gx(0), gy(7), 0], [gx(80), gy(7), 0], 0.008, "dim", { a: 0.5 }); if (Veq <= 80) S.rod([gx(Veq), gy(0), 0], [gx(Veq), gy(14), 0], 0.012, "gold", { a: 0.6 });
  S.ball([gx(L3b_clamp(p.Vb, 0, 80)), gy(pH), 0], 0.1, over ? "bad" : "hot", { glow: 0.5 });
  S.label([0, -0.35, 0], "pH " + pH.toFixed(2), over ? "bad" : pH > 4 && pH < 10 ? "gold" : "ink");
  S.label([2.9, 4.1, 0], over ? "滴过头 " + L3b_num(p.Vb - Veq) + " mL" : "终点 " + L3b_num(Veq) + " mL", over ? "bad" : "gold");
  S.label([0.9, b0 - 0.25, 0], "滴入 " + L3b_num(p.Vb) + " mL", "glass");
  return { at: [1.3, 2.5, 0] }; } };

LAB3D.rate = { cam: { d: 10, yaw: 0.3, pitch: 0.45 }, build(p, t, S, M) {
  const k = M.arrhenius(p.Ea, 25, p.T), hill = 0.35 + p.Ea / 200 * 2.2, Tk = p.T + 273.15;
  /* the energy landscape: reactants in the left valley, a hill as high as the activation energy, products lower on the right */
  const E = x => 0.55 - 0.4 / (1 + Math.exp(-3 * x)) + (hill - 0.35) * Math.exp(-x * x / 0.55) + 0.9 * Math.max(0, Math.abs(x) - 2.5) ** 2;
  S.surface(-3.2, 3.2, -1.2, 1.2, 64, 12, (x, z) => { const y = E(x), h = L3b_clamp(y / 2.6, 0, 1); return [y, [0.18 + 0.5 * h, 0.22 + 0.25 * h, 0.45 - 0.25 * h]]; }, { a: 0.85 });
  S.grid(4, 0.5, 0);
  /* molecules: they shake harder when hot; each one crosses the hill as often as the rate allows */
  const rnd = M.rng(11), hot = L3b_clamp((Tk - 243) / 230, 0, 1), col = [0.4 + 0.6 * hot, 0.62 + 0.1 * hot - 0.25 * hot, 1 - 0.7 * hot], amp = 0.18 + 0.35 * L3b_clamp(Tk / 600, 0, 1.4), rate = L3b_clamp(0.05 * k, 0, 1.2);
  for (let i = 0; i < 22; i++) { const off = rnd(), z = -0.9 + 1.8 * rnd(), ph = rnd() * 6.3, sp = 0.6 + 0.8 * rnd(), w = 3 + 4 * rnd(), u = (off * 0.72 + t * rate * sp) % 1;
    const jig = Math.sin(t * w + ph) * amp; let x;
    if (u < 0.75) x = -1.8 + jig; else if (u < 0.88) { const s = (u - 0.75) / 0.13; x = -1.8 + 3.6 * s; } else x = 1.8 + jig;
    S.ball([x, E(x) + 0.1, z + Math.sin(t * w * 0.7 + ph) * 0.08], 0.1, u >= 0.88 ? "mint" : col, { glow: 0.35 }); }
  /* a thermometer */
  const fr = L3b_clamp((p.T + 30) / 230, 0.02, 1), tx = -3.7; S.rod([tx, 0.45, 0], [tx, 3.6, 0], 0.11, "glass", { a: 0.25 }); S.ball([tx, 0.35, 0], 0.2, "bad", { glow: 0.3 });
  S.rod([tx, 0.4, 0], [tx, 0.45 + 3.1 * fr, 0], 0.06, "bad", { glow: 0.3 }); for (let m = 0; m <= 4; m++) S.rod([tx - 0.15, 0.45 + 3.1 * m / 4, 0], [tx + 0.15, 0.45 + 3.1 * m / 4, 0], 0.012, "dim");
  S.label([tx, 4.0, 0], L3b_num(p.T) + " °C", p.T > 200 || p.T < -30 ? "bad" : "ink");
  S.label([0, hill + 0.9, 0], "活化能 " + L3b_num(p.Ea) + " kJ/mol", "gold");
  S.label([1.8, 2.2, 1.2], k >= 1 ? "快 " + L3b_num(k) + " 倍" : "慢到 " + L3b_num(k) + " 倍", k > 1000 ? "bad" : k < 0.2 ? "blue" : "mint");
  return { at: [-0.4, 1.3, 0] }; } };

/* ---- mathematics ---- */
/* a function drawn as a two-rail track with sleepers, so it has depth and a ball can roll on it */
function L3b_track(S, f, x0, x1, ylo, yhi, X, Y, col) {
  for (const zz of [-0.3, 0.3]) for (const seg of L3b_pieces(f, x0, x1, 200, ylo, yhi, (x, y) => [X(x), Y(y), zz])) S.path(seg, 0.035, col, { glow: 0.2 });
  const step = (x1 - x0) / 24; for (let i = 0; i <= 24; i++) { const x = x0 + step * i, y = f(x), y2 = f(x + step * 0.1); if (!isFinite(y) || y < ylo || y > yhi) continue;
    const sl = isFinite(y2) ? Math.atan2(Y(y2) - Y(y), X(x + step * 0.1) - X(x)) : 0; S.box([X(x), Y(y) - 0.03, 0], [0.035, 0.02, 0.36], "wood", { rz: sl, a: 0.8 }); } }

LAB3D.quadratic = { cam: { d: 10, yaw: 0.35, pitch: 0.28 }, build(p, t, S, M) {
  const X = x => x * 0.4, Y = y => 2 + y * 0.09, f = x => p.a * x * x + p.b * x + p.c;
  S.grid(4.5, 0.5, 0); S.box([0, Y(0), 0], [4.2, 0.004, 0.9], "glass", { a: 0.12 }); S.edges([0, Y(0), 0], [4.2, 0.004, 0.9], "glass", { a: 0.4 }); S.rod([X(0), Y(-20), 0], [X(0), Y(20), 0], 0.01, "dim", { a: 0.5 });
  L3b_track(S, f, -10, 10, -20, 20, X, Y, "mint");
  const root = x => { S.ball([X(x), Y(0), 0], 0.12, "hot", { glow: 0.5 }); S.ring([X(x), Y(0), 0], 0.3, 0.02, "hot", { n: 28, a: 0.7 }); };
  let mid = 0, labs = [];
  if (p.a === 0) { const r0 = p.b ? -p.c / p.b : null; if (r0 !== null && Math.abs(r0) <= 10) root(r0);
    labs = [["a = 0：一条直线", "gold"], [r0 === null ? (p.c === 0 ? "处处在横轴上" : "没有交点") : "交点 x = " + L3b_num(r0), "hot"]]; }
  else { const r = M.quad(p.a, p.b, p.c); mid = L3b_clamp(r.vx, -8, 8); r.roots.forEach(x => { if (Math.abs(x) <= 10) root(x); });
    if (Math.abs(r.vx) <= 10 && Math.abs(r.vy) <= 20) { S.ball([X(r.vx), Y(r.vy), 0], 0.11, "blue", { glow: 0.5 }); S.rod([X(r.vx), Y(r.vy), 0], [X(r.vx), Y(0), 0], 0.012, "blue", { a: 0.5 }); }
    labs = [["顶点 (" + L3b_num(r.vx) + ", " + L3b_num(r.vy) + ")", "blue"], [r.d < 0 ? "判别式 < 0：没有交点" : Math.abs(r.d) < 1e-9 ? "判别式 = 0：一个交点" : "判别式 " + L3b_num(r.d) + "：两个交点", r.d < 0 ? "gold" : "hot"]]; }
  /* a ball rolling to and fro along the track around the vertex */
  const xb = L3b_clamp(mid + 3 * Math.sin(t * 1.1), -10, 10), yb = f(xb); if (isFinite(yb) && Math.abs(yb) <= 20) S.ball([X(xb), Y(yb) + 0.14, 0], 0.12, "gold", { glow: 0.3 });
  S.label([0, 4.3, 0], labs[0][0], labs[0][1]); S.label([0, -0.05, 1.2], labs[1][0], labs[1][1]);
  return { at: [0, 2, 0] }; } };

LAB3D.derivative = { cam: { d: 10.5, yaw: 0.35, pitch: 0.38 }, build(p, t, S, M) {
  const fi = L3b_clamp(Math.round(p.fn) || 0, 0, 4), f = L3b_FNS[fi], d = L3b_DFS[fi](p.x), X = x => x * 0.9, Y = y => 2 + y * 0.3;
  S.grid(4, 0.5, 0); S.rod([X(-4), Y(0), 0], [X(4), Y(0), 0], 0.01, "dim", { a: 0.5 }); S.rod([0, Y(-6), 0], [0, Y(6), 0], 0.01, "dim", { a: 0.5 });
  for (const seg of L3b_pieces(f, -4, 4, 400, -6, 6, (x, y) => [X(x), Y(y), 0])) S.path(seg, 0.045, "mint", { glow: 0.2 });
  /* a curtain of thin posts under the curve gives it depth */
  for (let i = 0; i <= 32; i++) { const x = -4 + i / 4, y = f(x); if (isFinite(y) && Math.abs(y) <= 6) S.rod([X(x), Y(Math.max(-6, Math.min(0, y))), 0], [X(x), Y(Math.max(0, y)), 0], 0.01, "mint", { a: 0.25 }); }
  const y0 = f(p.x), y1 = f(p.x + p.h), sec = (y1 - y0) / p.h, P = [X(p.x), Y(y0), 0], inside = y => isFinite(y) && Math.abs(y) <= 6;
  const clipLine = (sl, c, r, o) => { for (const g of L3b_pieces(x => y0 + sl * (x - p.x), Math.max(-4, p.x - 2.5), Math.min(4, p.x + 2.5), 60, -6, 6, (x, y) => [X(x), Y(y), 0])) S.rod(g[0], g[g.length - 1], r, c, o); };
  if (inside(y0)) {
    if (isFinite(sec)) clipLine(sec, "blue", 0.022, { a: 0.85 });
    if (inside(y1)) S.ball([X(p.x + p.h), Y(y1), 0], 0.09, "blue", { glow: 0.4 });
    /* the tangent as a plank resting on the curve; where there is none (the corner of |x|) it rocks between the two slopes */
    const sl = d !== null ? d : Math.sin(t * 2.2), ang = Math.atan2(sl * 0.3, 0.9);
    S.box(P, [1.3, 0.04, 0.6], d !== null ? "hot" : "bad", { rz: ang, a: 0.55, glow: 0.2 });
    if (d !== null && Math.abs(d * 0.3) < 2.2) { const q = [P[0] + 0.9, P[1], 0], r = [P[0] + 0.9, P[1] + d * 0.3, 0]; S.rod(P, q, 0.015, "gold", { a: 0.8 }); S.rod(q, r, 0.015, "gold", { a: 0.8 }); }
    S.ball(P, 0.11, "hot", { glow: 0.5 }); }
  const lp = [L3b_clamp(P[0], -3.2, 3.2), inside(y0) ? Y(y0) + 0.6 : 4.2, 0];
  if (d === null) S.label(lp, fi === 3 ? "尖角：导数不存在" : "断开：导数不存在", "bad");
  else { S.label(lp, "导数 " + d.toFixed(4), Math.abs(d) < 1e-9 ? "mint" : "hot"); }
  S.label([L3b_clamp(P[0], -3.2, 3.2), inside(y0) ? Y(y0) - 0.7 : 3.7, 0.5], isFinite(sec) ? "割线 " + sec.toFixed(4) : "割线算不出", "blue");
  return { at: [0, 2, 0] }; } };

LAB3D.dice = { cam: { d: 10, yaw: 0.3, pitch: 0.35 }, build(p, t, S, M) {
  const n = L3b_clamp(Math.round(p.n), 1, 12), N = Math.max(1, Math.round(p.N)), seed = p.seed || 0, r = L3b_memo("dice", [n, N, p.bias, seed].join(), () => L3b_X(M).dice(n, N, 42 + seed, p.bias));
  const k = r.counts.length, max = Math.max(...r.counts), mu = p.bias ? n * 4.5 : 3.5 * n, varr = (p.bias ? 3.25 : 35 / 12) * n, ym = Math.max(max / N, 1 / Math.sqrt(2 * Math.PI * varr)) * 1.15;
  /* the histogram as towers with depth, the bell curve as a tube along their tops */
  const W = 7.2, bw = W / k, X = s => -W / 2 + (s - n + 0.5) * bw, H = v => v / ym * 3.2;
  S.grid(4, 0.5, 0); r.counts.forEach((v, i) => { const h = Math.max(0.005, H(v / N)), s = i + n; S.box([X(s), h / 2, -0.4], [bw * 0.4, h / 2, 0.45], s === r.counts.indexOf(max) + n ? "gold" : "mint", { a: 0.9, glow: 0.1 }); });
  if (n >= 2) { const cv = []; for (let i = 0; i <= 200; i++) { const x = n - 0.5 + (5 * n + 1) * i / 200; cv.push([X(x) - bw * 0.0, H(Math.exp(-((x - mu) ** 2) / (2 * varr)) / Math.sqrt(2 * Math.PI * varr)), 0.1]); } S.path(cv, 0.03, "hot", { glow: 0.3 }); }
  S.rod([X(mu), 0, 0.1], [X(mu), 3.5, 0.1], 0.012, "hot", { a: 0.5 });
  /* the dice themselves, thrown again every two seconds: they tumble, then land showing their faces */
  const cyc = Math.floor(t / 2), ph = (t % 2) / 2, rolling = ph < 0.4, PIPS = [[], [[0, 0]], [[-1, -1], [1, 1]], [[-1, -1], [0, 0], [1, 1]], [[-1, -1], [1, -1], [-1, 1], [1, 1]], [[-1, -1], [1, -1], [0, 0], [-1, 1], [1, 1]], [[-1, -1], [1, -1], [-1, 0], [1, 0], [-1, 1], [1, 1]]];
  const rr = M.rng((cyc * 7919 + seed * 101 + 1) >>> 0), rows = n > 6 ? 2 : 1, perRow = Math.ceil(n / rows), hs = 0.22;
  for (let i = 0; i < n; i++) { const u = rr(), v = p.bias ? (u < 0.5 ? 6 : 1 + Math.floor((u - 0.5) * 10)) : 1 + Math.floor(u * 6), row = Math.floor(i / perRow), col = i % perRow;
    const cx = (col - (perRow - 1) / 2) * 0.6, cz = 1.4 + row * 0.6, hop = rolling ? Math.abs(Math.sin(ph / 0.4 * Math.PI * 2)) * 0.5 * (1 - ph / 0.4) : 0, cy = hs + hop, spin = rolling ? (1 - ph / 0.4) * 9 + i : 0;
    S.box([cx, cy, cz], [hs, hs, hs], [0.92, 0.92, 0.95], { rx: spin, ry: spin * 0.7, rz: spin * 1.3, a: 0.95 });
    if (!rolling) for (const [a, b] of PIPS[v]) S.blob([cx + a * hs * 0.5, cy + hs + 0.005, cz + b * hs * 0.5], [0.04, 0.014, 0.04], v === 6 && p.bias ? "bad" : [0.15, 0.15, 0.2]); }
  S.label([X(mu), 3.85, 0], "理论平均 " + mu.toFixed(2), "hot");
  S.label([-W / 2 + 1.5, 2.7, -0.4], "这一轮平均 " + r.mean.toFixed(3), "mint");
  if (p.bias) S.label([0, -0.1, 2.3], "灌了铅的骰子", "bad"); else if (N < 100) S.label([0, -0.1, 2.3], "只掷了 " + N + " 次", "gold");
  return { at: [0, 1.5, 0.4] }; } };

LAB3D.regression = { cam: { d: 10.5, yaw: 0.55, pitch: 0.3 }, build(p, t, S, M) {
  const pts = Array.isArray(p.pts) ? p.pts.filter(q => Array.isArray(q) && isFinite(q[0]) && isFinite(q[1])) : [], X = x => -4 + L3b_clamp(x, 0, 10) * 0.8, Y = y => 0.2 + L3b_clamp(y, 0, 10) * 0.36, r = M.fit(pts);
  S.grid(4.5, 0.5, 0); S.rod([X(0), Y(0), 0], [X(10), Y(0), 0], 0.012, "dim", { a: 0.6 }); S.rod([X(0), Y(0), 0], [X(0), Y(10), 0], 0.012, "dim", { a: 0.6 });
  S.box([0, Y(5), -0.02], [4, 1.8, 0.01], [0.12, 0.14, 0.16], { a: 0.25 });
  if (r) { const seg = L3b_pieces(x => r.k * x + r.b, 0, 10, 80, 0, 10, (x, y) => [X(x), Y(y), 0]); for (const s of seg) S.path(s, 0.04, "mint", { glow: 0.35 }); }
  /* each point stands on a pin; its miss from the line is a rod, and the square of that miss is drawn as a real square
     standing out of the board: least squares makes the total area of these squares as small as possible */
  pts.forEach(([x, y], i) => { const P = [X(x), Y(y), 0]; S.ball(P, 0.1, "hot", { glow: 0.3 }); if (pts.length <= 60) S.rod([P[0], 0, 0], P, 0.008, "dim", { a: 0.3 });
    if (r && i < 100) { const yl = L3b_clamp(r.k * x + r.b, 0, 10), q = [P[0], Y(yl), 0], s = Math.abs(P[1] - q[1]); if (s > 0.01) { S.rod(P, q, 0.018, y > yl ? "gold" : "blue", { a: 0.8 });
      if (i < 60) S.box([P[0], (P[1] + q[1]) / 2, s / 2], [0.006, s / 2, s / 2], y > yl ? "gold" : "blue", { a: 0.18 }); } } });
  if (!r) S.label([0, 2.2, 0], pts.length < 2 ? "至少要两个点" : "一条竖线，画不出", "gold");
  else { S.label([2.4, 4.2, 0], "R² " + r.r2.toFixed(3), r.r2 < 0.3 ? "bad" : "mint"); S.label([-2.2, 4.2, 0], "斜率 " + L3b_num(r.k), "ink"); if (pts.length === 2) S.label([0, -0.3, 1], "两个点：没有意义", "gold"); }
  return { at: [0, 2, 0.4] }; } };

/* ---- computing ---- */
const L3b_PCB = [0.08, 0.28, 0.18], L3b_CHIP = [0.13, 0.13, 0.16];
function L3b_chip(S, c, h, legs) { S.box(c, h, L3b_CHIP); const n = legs || 4; for (let i = 0; i < n; i++) for (const s of [-1, 1]) { const z = c[2] - h[2] + (i + 0.5) * 2 * h[2] / n; S.box([c[0] + s * (h[0] + 0.05), c[1] - h[1] * 0.4, z], [0.05, 0.02, 0.03], "steel"); } }

LAB3D.logic = { cam: { d: 10.5, yaw: 0.35, pitch: 0.5 }, build(p, t, S, M) {
  const X = L3b_X(M); let L = null; try { L = X.logic(p.ex); } catch (e) { L = null; }
  S.box([0, 0.05, 0], [3.8, 0.05, 1.7], L3b_PCB, { a: 0.9 }); S.edges([0, 0.05, 0], [3.8, 0.05, 1.7], "green", { a: 0.4 }); L3b_chip(S, [0, 0.3, 0], [0.8, 0.2, 0.8], 5);
  if (!L) { S.label([0, 1.6, 0], "表达式有问题", "bad"); return { at: [0, 0.5, 0] }; }
  const inp = p.inp && typeof p.inp === "object" ? p.inp : {}, n = L.vars.length, env = {}; L.vars.forEach(v => env[v] = inp[v] ? 1 : 0); const y = L.fn(env), tb = X.truth(L), ones = tb.filter(v => v).length;
  /* the switches on the left, wires that light up when they carry a 1 */
  L.vars.forEach((v, i) => { const z = n > 1 ? -1.2 + 2.4 * i / (n - 1) : 0, on = env[v], sx = -3.1;
    S.box([sx, 0.18, z], [0.25, 0.08, 0.18], "steel"); const ang = on ? 0.5 : -0.5; S.rod([sx, 0.25, z], [sx + Math.sin(ang) * 0.45, 0.25 + Math.cos(ang) * 0.45, z], 0.04, on ? "gold" : "dim", { glow: on ? 0.5 : 0 });
    const w = [[sx + 0.25, 0.13, z], [-1.6, 0.13, z], [-1.2, 0.13, z * 0.5], [-0.85, 0.13, z * 0.5]]; S.path(w, 0.03, on ? "gold" : "dim", { glow: on ? 0.6 : 0, a: on ? 1 : 0.6 });
    if (on) { const u = (t * 0.8 + i * 0.3) % 1, a = w[1], b = w[0]; S.ball([b[0] + (a[0] - b[0]) * u, 0.15, z], 0.05, "gold", { glow: 1 }); } });
  /* the output wire and the lamp */
  S.path([[0.85, 0.13, 0], [2.4, 0.13, 0]], 0.035, y ? "gold" : "dim", { glow: y ? 0.6 : 0 }); S.rod([2.7, 0.1, 0], [2.7, 0.45, 0], 0.2, "steel");
  S.ball([2.7, 0.85, 0], 0.4, y ? "gold" : "glass", { a: y ? 0.95 : 0.25, glow: y ? 0.9 : 0 }); if (y) S.ball([2.7, 0.85, 0], 0.62, "gold", { a: 0.15, glow: 1 });
  /* the truth table at the back: one column per input combination, input bits stacked, the output on top, this row framed */
  const rowsN = tb.length, cur = L.vars.reduce((m, v) => m * 2 + env[v], 0), cw = Math.min(0.7, 6.6 / rowsN);
  tb.forEach((out, m) => { const x = (m - (rowsN - 1) / 2) * cw, z = -2.5; for (let i = 0; i < n; i++) { const bit = (m >> (n - 1 - i)) & 1; S.box([x, 0.15 + i * 0.3, z], [cw * 0.38, 0.12, 0.16], bit ? "mint" : "dim", { a: bit ? 0.9 : 0.3 }); }
    S.box([x, 0.2 + n * 0.3, z], [cw * 0.38, 0.17, 0.2], out ? "hot" : "dim", { a: out ? 1 : 0.3, glow: out ? 0.3 : 0 });
    if (m === cur) S.edges([x, (0.37 + n * 0.3) / 2, z], [cw * 0.48, (0.37 + n * 0.3) / 2 + 0.06, 0.26], "gold", { a: 0.9 }); });
  S.label([2.7, 1.75, 0], "输出 " + y, y ? "gold" : "dim");
  if (n) S.label([-2.7, 1.3, 0.6], L.vars.map(v => v + (n <= 2 ? " = " : "") + env[v]).join(n <= 2 ? "，" : " "), "ink");
  S.label([0, 0.85 + n * 0.3, -2.5], ones === 0 ? "永远是 0" : ones === rowsN ? "永远是 1" : "为 1：" + ones + " / " + rowsN + " 种", ones === 0 || ones === rowsN ? "gold" : "mint");
  return { at: [0, 0.6, -0.5] }; } };

LAB3D.adder = { cam: { d: 11.5, yaw: 0.25, pitch: 0.6 }, build(p, t, S, M) {
  const A = L3b_clamp(Math.round(p.A), 0, 15), B = L3b_clamp(Math.round(p.B), 0, 15), r = M.add4(A, B), sg = v => v > 7 ? v - 16 : v, bin = v => v.toString(2).padStart(4, "0");
  const bad = p.mode === 1 ? sg(A) + sg(B) !== sg(r.sum) : !!r.carry, xs = i => 2.0 - i * 1.35;
  S.box([-0.55, 0.05, 0], [3.55, 0.05, 2.1], L3b_PCB, { a: 0.9 }); S.edges([-0.55, 0.05, 0], [3.55, 0.05, 2.1], "green", { a: 0.4 });
  /* the carry ripples from the lowest bit (right) to the highest (left): each bit's answer is ready a moment after the one before */
  const ph = t % 4, ready = i => ph >= 0.4 + i * 0.6;
  const bitBlock = (c, v, col, on) => { const h = v ? 0.28 : 0.04; S.box([c[0], 0.1 + h, c[2]], [0.26, h, 0.22], v ? col : "dim", { a: v ? (on ? 1 : 0.35) : 0.4, glow: v && on ? 0.35 : 0 }); };
  r.bits.forEach((b, i) => { const x = xs(i); L3b_chip(S, [x, 0.3, 0], [0.5, 0.18, 0.45], 3);
    bitBlock([x - 0.3, 0, -1.5], b.a, "mint", true); bitBlock([x + 0.3, 0, -1.5], b.b, "blue", true);
    S.path([[x - 0.3, 0.14, -1.25], [x - 0.3, 0.14, -0.5]], 0.025, b.a ? "mint" : "dim", { a: 0.8 }); S.path([[x + 0.3, 0.14, -1.25], [x + 0.3, 0.14, -0.5]], 0.025, b.b ? "blue" : "dim", { a: 0.8 });
    const on = ready(i); bitBlock([x, 0, 1.4], b.s, "hot", on); S.path([[x, 0.14, 0.5], [x, 0.14, 1.15]], 0.025, b.s && on ? "hot" : "dim", { a: 0.8 });
    /* the carry wire to the next bit on the left */
    const a0 = [x - 0.55, 0.2, 0], a1 = [x - 0.82, 0.2, 0]; S.path([a0, a1], 0.035, b.cout && on ? "gold" : "dim", { glow: b.cout && on ? 0.6 : 0 });
    if (b.cout && ph >= 0.4 + i * 0.6 && ph < 1.0 + i * 0.6) { const u = (ph - 0.4 - i * 0.6) / 0.6; S.ball([a0[0] + (a1[0] - a0[0]) * u, 0.22, 0], 0.08, "gold", { glow: 1 }); } });
  /* the carry out of the top bit: in unsigned mode a 1 here is an overflow */
  const co = r.carry, done = ready(3); S.ball([xs(3) - 0.95, 0.35, 0], 0.2, co ? (p.mode === 0 ? "bad" : "gold") : "dim", { a: co && done ? 1 : 0.35, glow: co && done ? 0.7 : 0 });
  const lineA = p.mode === 1 ? "(" + sg(A) + ") + (" + sg(B) + ") = " + (sg(A) + sg(B)) : A + " + " + B + " = " + (A + B);
  S.label([0, 1.5, -1.5], lineA, "ink");
  S.label([0.6, 1.25, 1.9], bad ? "溢出！存下 " + (p.mode === 1 ? sg(r.sum) : r.sum) : "4 位结果 " + (p.mode === 1 ? sg(r.sum) : r.sum), bad ? "bad" : "mint");
  S.label([xs(3) - 0.95, 1.0, 0], "和 " + (r.carry ? "1 " : "") + bin(r.sum), "hot");
  return { at: [-0.55, 0.3, 0] }; } };

/* instruction colours: load, add, subtract, store, jump, halt */
const L3b_OPC = ["blue", "green", "violet", "gold", "hot", "steel"];
LAB3D.cpu = { cam: { d: 10, yaw: 0.3, pitch: 0.6 }, build(p, t, S, M) {
  let s = p.cpu && Array.isArray(p.cpu.mem) && p.cpu.mem.length === 16 ? p.cpu : null, err = "";
  if (!s) try { if (p.prog === 4) { s = M.cpuNew(0); s.mem = L3b_X(M).cpuParse(p.code); } else s = M.cpuNew(L3b_clamp(Math.round(p.prog) || 0, 0, 3)); } catch (e) { s = null; err = e.message; }
  const R = 3.0, cell = i => { const a = Math.PI / 2 + i / 16 * Math.PI * 2; return [R * Math.cos(a), 0, R * Math.sin(a)]; };
  S.grid(4, 0.5, 0); S.ring([0, 0.02, 0], R, 0.015, "dim", { a: 0.5 });
  /* the processor in the middle, with the accumulator as a glass column filled to its value */
  L3b_chip(S, [0, 0.25, 0], [0.75, 0.2, 0.75], 4);
  if (!s) { for (let i = 0; i < 16; i++) { const c = cell(i); S.box([c[0], 0.08, c[2]], [0.3, 0.06, 0.3], "dim", { ry: -Math.atan2(c[2], c[0]), a: 0.5 }); } S.label([0, 2, 0], "程序有问题", "bad"); return { at: [0, 0.6, 0] }; }
  const acc = L3b_clamp(+s.acc || 0, 0, 255), ah = 0.08 + 1.5 * Math.sqrt(acc / 255); S.rod([0, 0.45, 0], [0, 2.1, 0], 0.3, "glass", { a: 0.2 }); S.rod([0, 0.46, 0], [0, 0.46 + ah, 0], 0.24, "mint", { glow: 0.35, a: 0.9 });
  const pc = L3b_clamp(Math.round(s.pc) || 0, 0, 15), live = !s.halted && !s.crashed;
  for (let i = 0; i < 16; i++) { const c = cell(i), v = s.mem[i], here = i === pc, ry = -Math.atan2(c[2], c[0]);
    S.box([c[0], 0.05, c[2]], [0.34, 0.05, 0.34], here && live ? "mint" : here && s.crashed ? "bad" : "steel", { ry, a: here ? 0.9 : 0.45, glow: here && live ? 0.5 : 0 });
    if (Array.isArray(v)) { const op = L3b_clamp(v[0] | 0, 0, 5); S.box([c[0], 0.2 + (here && live ? 0.15 : 0), c[2]], [0.26, 0.08, 0.26], L3b_OPC[op], { ry, glow: here ? 0.4 : 0.1 }); }
    else { const h = 0.04 + 0.65 * Math.sqrt(L3b_clamp(+v || 0, 0, 255) / 255); S.rod([c[0], 0.1, c[2]], [c[0], 0.1 + h * 2, c[2]], 0.18, "hot", { a: v ? 0.95 : 0.35, glow: 0.15 }); }
    if (i === 0) S.cone([c[0] * 1.2, 0.05, c[2] * 1.2], [c[0] * 1.32, 0.05, c[2] * 1.32], 0.1, "gold"); }
  /* the bus from the processor to the cell being read, and for an instruction with an address, an arch to that cell */
  const pcC = cell(pc), ins = s.mem[pc];
  S.path([[0, 0.3, 0], [pcC[0] * 0.88, 0.3, pcC[2] * 0.88]], 0.03, live ? "mint" : "dim", { glow: live ? 0.4 : 0, a: 0.8 });
  if (live) { const u = (t * 0.9) % 1; S.ball([pcC[0] * 0.88 * (1 - u), 0.3, pcC[2] * 0.88 * (1 - u)], 0.07, "mint", { glow: 1 }); }
  if (Array.isArray(ins) && ins[0] !== 5) { const ad = L3b_clamp(ins[1] | 0, 0, 15), q = cell(ad), arc = [], col = L3b_OPC[L3b_clamp(ins[0] | 0, 0, 5)];
    for (let k = 0; k <= 30; k++) { const u = k / 30; arc.push([pcC[0] + (q[0] - pcC[0]) * u, 0.45 + Math.sin(u * Math.PI) * 1.6, pcC[2] + (q[2] - pcC[2]) * u]); }
    if (ad !== pc) { S.path(arc, 0.025, col, { a: 0.8, glow: 0.3 }); if (live) { const u = (t * 0.6) % 1, j = Math.min(30, Math.floor(u * 30)); S.ball(arc[j], 0.07, col, { glow: 1 }); } } }
  const res = p.prog < 4 && M.cpuPrograms[p.prog] ? M.cpuPrograms[p.prog].result : null;
  S.label([pcC[0] * 0.62, 1.1, pcC[2] * 0.62], s.halted ? "停机" : Array.isArray(ins) ? "第 " + pc + " 格：" + M.CPU_OPS[L3b_clamp(ins[0] | 0, 0, 5)] + (ins[0] === 5 ? "" : " " + ins[1]) : "第 " + pc + " 格是数据 " + ins, s.crashed ? "bad" : "mint");
  S.label([0, 2.5, 0], "累加器 " + acc, "mint");
  S.label([0, 3.2, 0], s.crashed ? "崩溃：把数据当指令" : s.looping ? "死循环" : s.halted ? (res !== null ? "已停机，第 " + res + " 格 = " + s.mem[res] : "已停机") : "已执行 " + (s.steps || 0) + " 步", s.crashed || s.looping ? "bad" : s.halted ? "gold" : "ink");
  return { at: [0, 0.6, 0] }; } };

LAB3D.sort = { cam: { d: 11, yaw: 0.3, pitch: 0.32 }, build(p, t, S, M) {
  const n = L3b_clamp(Math.round(p.n), 2, 80), r = L3b_memo("sort", [n, p.algo, p.order].join(), () => L3b_X(M).sortTrace(n, p.algo, 9, p.order)), dur = 5;
  const f = r.frames[Math.min(r.frames.length - 1, Math.floor((t % (dur + 1.5)) / dur * r.frames.length))], done = (t % (dur + 1.5)) >= dur, W = 8, bw = W / n;
  S.grid(4.5, 0.5, 0); S.box([0, 0.03, 0], [W / 2 + 0.2, 0.03, 0.5], "steel", { a: 0.35 });
  f.forEach((v, i) => { const h = v / n * 3.4; S.box([-W / 2 + (i + 0.5) * bw, 0.06 + h / 2, 0], [bw * 0.38, h / 2, 0.3], v === i + 1 ? (done ? "green" : "mint") : "hot", { glow: v === i + 1 && done ? 0.3 : 0.05 }); });
  const n2 = n * (n - 1) / 2, worst = p.algo === 2 && r.cmp > 0.8 * n2, best = r.cmp === n - 1;
  S.label([0, 4.1, 0], ["冒泡排序", "插入排序", "快速排序"][p.algo] || "排序", "ink");
  S.label([0, -0.3, 0.8], "比较了 " + r.cmp + " 次", worst ? "bad" : best ? "mint" : r.cmp > 0.6 * n2 ? "gold" : "mint");
  if (worst) S.label([0, 3.6, 0], "最坏情况：退化成 n²/2", "bad"); else if (best) S.label([0, 3.6, 0], "最好情况：n − 1 次", "mint"); else if (done) S.label([0, 3.6, 0], "排好了", "green");
  return { at: [0, 1.7, 0] }; } };

LAB3D.amdahl = { cam: { d: 10, yaw: 0.45, pitch: 0.3 }, build(p, t, S, M) {
  const f = L3b_clamp(p.par / 100, 0, 1), n = Math.max(1, Math.round(p.n)), Sp = M.amdahl(f, n), lim = f < 1 ? 1 / (1 - f) : Infinity, H = 3.6, waste = Sp / n < 0.5 && n > 1;
  /* time goes upwards. Left: one core does everything. Right: the serial part still runs on one core while the others wait,
     then the parallel part is shared out, so the tower is shorter by the speed-up */
  S.grid(4.5, 0.5, 0);
  const lx = -2.6; S.box([lx, 0.05, 0], [0.4, 0.05, 0.4], L3b_CHIP); if (f < 1) S.box([lx, 0.1 + (1 - f) * H / 2, 0], [0.3, (1 - f) * H / 2, 0.3], "hot", { a: 0.9 });
  if (f > 0) S.box([lx, 0.1 + (1 - f) * H + f * H / 2, 0], [0.3, f * H / 2, 0.3], "mint", { a: 0.9 });
  const cx = 1.4, D = 2.4, Lc = Math.min(n, 64), g = Math.ceil(Math.sqrt(Lc)), cs = D / g, ys = (1 - f) * H, hp = Math.max(0.02, f / n * H);
  S.box([cx, 0.05, 0], [D / 2 + 0.1, 0.05, D / 2 + 0.1], L3b_CHIP);
  const at = i => [cx - D / 2 + (i % g + 0.5) * cs, -D / 2 + (Math.floor(i / g) + 0.5) * cs];
  for (let i = 0; i < Lc; i++) { const [x, z] = at(i); S.box([x, 0.12, z], [cs * 0.38, 0.02, cs * 0.38], i === 0 ? "hot" : "steel", { a: 0.8 }); }
  const [x0, z0] = at(0); if (f < 1) S.box([x0, 0.1 + ys / 2, z0], [cs * 0.38, ys / 2, cs * 0.38], "hot", { a: 0.9 });
  if (f > 0) { if (n <= 64) for (let i = 0; i < Lc; i++) { const [x, z] = at(i); S.box([x, 0.1 + ys + hp / 2, z], [cs * 0.38, hp / 2, cs * 0.38], "mint", { a: 0.9, glow: 0.15 }); }
    else { S.box([cx, 0.1 + ys + hp / 2, 0], [D / 2, hp / 2, D / 2], "mint", { a: 0.9, glow: 0.15 }); const v = [], y = 0.1 + ys + hp + 0.005; for (let k = 0; k <= 16; k++) { const u = -D / 2 + D * k / 16; v.push([cx + u, y, -D / 2], [cx + u, y, D / 2], [cx - D / 2, y, u], [cx + D / 2, y, u]); } S.lines(v, "ink", { a: 0.4 }); }
    /* the idle cores during the serial part, drawn as empty glass */
    if (f < 1 && n > 1) S.box([cx, 0.1 + ys / 2, 0], [D / 2, ys / 2, D / 2], "glass", { a: 0.06 }); }
  /* a clock climbing both towers at the same speed: the right one finishes first */
  const tau = ((t % 5) / 4) * H, endR = H / Sp, yl = 0.1 + Math.min(tau, H), yr = 0.1 + Math.min(tau, endR);
  S.ring([lx, yl, 0], 0.5, 0.03, tau >= H ? "green" : "gold", { glow: 0.6, n: 32 }); S.ring([cx, yr, 0], D / 2 + 0.25, 0.03, tau >= endR ? "green" : "gold", { glow: 0.6, n: 48 });
  if (isFinite(lim) && lim > 1 && n > 1) { const yLim = 0.1 + H / lim; S.box([cx, yLim, 0], [D / 2 + 0.15, 0.004, D / 2 + 0.15], "bad", { a: 0.25 }); }
  S.label([lx, H + 0.55, 0], "1 核", "ink");
  S.label([cx, Math.max(0.1 + ys + hp, 0.4) + 0.75, 0], n + " 核：快 " + Sp.toFixed(2) + " 倍", waste ? "gold" : "mint");
  S.label([cx, -0.35, D / 2 + 0.4], isFinite(lim) ? "上限 " + L3b_num(lim) + " 倍" : "没有上限", "hot");
  return { at: [0, 1.7, 0] }; } };
