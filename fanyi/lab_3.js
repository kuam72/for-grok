/* Virtual lab, part 4 of 6: chemistry, mathematics, computing, machine learning,
   and the readers for what the user types in (formulas, chemical equations, logic, programs). */
Object.assign(LABMATH, {
  /* an arithmetic expression typed by the user -> { vars, fn(env) }; throws an Error with a message for the user */
  expr(src) {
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
    return { vars: [...vars].sort(), fn }; },
  /* a chemical formula such as Ca(OH)2 -> { Ca: 1, O: 2, H: 2 } */
  formula(src) { const s = String(src).replace(/[₀-₉]/g, d => "₀₁₂₃₄₅₆₇₈₉".indexOf(d)).replace(/（/g, "(").replace(/）/g, ")").replace(/\s/g, ""); let i = 0; if (!s) throw new Error("少了一个化学式。");
    const group = () => { const o = {}; while (i < s.length && s[i] !== ")") { let part;
        if (s[i] === "(") { i++; part = group(); if (s[i] !== ")") throw new Error("“" + src + "”里的括号没有配对。"); i++; }
        else { const m = /^[A-Z][a-z]?/.exec(s.slice(i)); if (!m) throw new Error("“" + src + "”不是化学式。元素符号第一个字母大写、第二个小写，例如 H2O、NaCl、Ca(OH)2。"); part = { [m[0]]: 1 }; i += m[0].length; }
        const n = /^\d+/.exec(s.slice(i)), mult = n ? +n[0] : 1; if (n) i += n[0].length; for (const e in part) o[e] = (o[e] || 0) + part[e] * mult; } return o; };
    const o = group(); if (i < s.length) throw new Error("“" + src + "”里的括号没有配对。"); return o; },
  /* "H2 + O2 -> H2O" -> { left: [{text, atoms}], right: [...] } */
  equation(src) { const parts = String(src).replace(/＋/g, "+").split(/->|→|＝|=|⟶|—>/); if (parts.length !== 2) throw new Error("请用箭头 -> 把反应物和生成物分开，例如 H2 + O2 -> H2O。");
    const side = t => t.split("+").map(x => x.trim()).map(x => ({ text: x.replace(/^\d+\s*/, ""), atoms: this.formula(x.replace(/^\d+\s*/, "")) })); const left = side(parts[0]), right = side(parts[1]);
    if (left.length + right.length > 6) throw new Error("这里最多支持 6 种物质。"); return { left, right }; },
  eqCheck(eq, coef) { const L = this.atoms(eq.left.map(s => s.atoms), coef.slice(0, eq.left.length)), R = this.atoms(eq.right.map(s => s.atoms), coef.slice(eq.left.length)), els = [...new Set(Object.keys(L).concat(Object.keys(R)))].sort();
    return { L, R, els, ok: els.every(e => L[e] === R[e]), orphan: els.filter(e => !L[e] || !R[e]) }; },
  /* smallest whole-number coefficients: the null space of the element-by-substance table, by exact elimination */
  balance(eq) { const sp = eq.left.concat(eq.right), n = sp.length, els = [...new Set(sp.flatMap(s => Object.keys(s.atoms)))], gcd = (a, b) => b ? gcd(b, a % b) : Math.abs(a);
    const A = els.map(e => sp.map((s, j) => (s.atoms[e] || 0) * (j < eq.left.length ? 1 : -1))), piv = []; let row = 0;
    for (let col = 0; col < n && row < A.length; col++) { const r = A.findIndex((v, i) => i >= row && v[col] !== 0); if (r < 0) continue; [A[row], A[r]] = [A[r], A[row]];
      for (let i = 0; i < A.length; i++) if (i !== row && A[i][col] !== 0) { const a = A[row][col], b2 = A[i][col]; A[i] = A[i].map((v, j) => v * a - A[row][j] * b2); const g = A[i].reduce((p, q) => gcd(p, q), 0); if (g > 1) A[i] = A[i].map(v => v / g); }
      piv.push(col); row++; }
    const free = []; for (let j = 0; j < n; j++) if (!piv.includes(j)) free.push(j); if (free.length !== 1) return null;
    let L = 1; piv.forEach((c, i) => { const v = Math.abs(A[i][c]); L = L * v / gcd(L, v); }); let x = new Array(n).fill(0); x[free[0]] = L; piv.forEach((c, i) => { x[c] = -A[i][free[0]] * L / A[i][c]; });
    if (x.every(v => v < 0)) x = x.map(v => -v); if (x.some(v => v <= 0 || !Number.isInteger(v))) return null; const g = x.reduce((p, q) => gcd(p, q), 0); return x.map(v => v / g); },
  /* a logic expression such as "A 与 (B 或 非 C)" -> { vars, fn(env) } */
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
  /* a program typed by the user: "取数 11; 加 12; 存数 13; 停机; 11=3; 12=4" */
  cpuParse(src) { const mem = new Array(16).fill(0), names = { "取数": 0, "取": 0, "load": 0, "加": 1, "add": 1, "减": 2, "sub": 2, "存数": 3, "存": 3, "store": 3, "非零跳转": 4, "跳转": 4, "jnz": 4, "停机": 5, "停": 5, "halt": 5 }; let at = 0, any = false;
    for (const raw of String(src).split(/[;；\n]/)) { const line = raw.trim(); if (!line) continue; const d = /^(\d+)\s*[=＝:：]\s*(-?\d+)$/.exec(line);
      if (d) { if (+d[1] > 15) throw new Error("内存只有 0 到 15 这 16 格，“" + line + "”超出了。"); mem[+d[1]] = +d[2] & 255; continue; }
      const m = /^([^\s\d]+)\s*(\d*)$/.exec(line), op = m && names[m[1].toLowerCase()]; if (op === undefined) throw new Error("看不懂“" + line + "”。指令有：取数、加、减、存数、非零跳转、停机，后面跟格子编号；数据写成 11=3。");
      if (op !== 5 && m[2] === "") throw new Error("“" + line + "”后面要写格子编号，例如 " + m[1] + " 11。"); if (+m[2] > 15) throw new Error("格子编号只能是 0 到 15。"); if (at > 15) throw new Error("程序太长，内存只有 16 格。"); mem[at++] = [op, +m[2] || 0]; any = true; }
    if (!any) throw new Error("还没有写指令。例如：取数 11; 加 12; 存数 13; 停机; 11=3; 12=4"); return mem; },
  dice(n, throws, seed, loaded) { const r = this.rng(seed), counts = new Array(5 * n + 1).fill(0); let sum = 0; for (let i = 0; i < throws; i++) { let s = 0; for (let j = 0; j < n; j++) { const u = r(); s += loaded ? (u < 0.5 ? 6 : 1 + Math.floor((u - 0.5) * 10)) : 1 + Math.floor(u * 6); } counts[s - n]++; sum += s; } return { counts, mean: sum / throws }; },
  /* snapshots of an array being sorted; kind 0 bubble, 1 insertion, 2 quick; order 0 shuffled, 1 already sorted, 2 reversed */
  sortTrace(n, kind, seed, order) { const r = this.rng(seed), a = Array.from({ length: n }, (_, i) => i + 1); if (order === 2) a.reverse(); else if (!order) for (let i = n - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; }
    const frames = [a.slice()]; let cmp = 0, swaps = 0; const sw = (i, j) => { [a[i], a[j]] = [a[j], a[i]]; swaps++; frames.push(a.slice()); };
    if (kind === 0) { for (let i = 0; i < n - 1; i++) for (let j = 0; j < n - 1 - i; j++) { cmp++; if (a[j] > a[j + 1]) sw(j, j + 1); } }
    else if (kind === 1) { for (let i = 1; i < n; i++) for (let j = i; j > 0; j--) { cmp++; if (a[j - 1] > a[j]) sw(j - 1, j); else break; } }
    else { const q = (lo, hi) => { if (lo >= hi) return; const pv = a[hi]; let i = lo; for (let j = lo; j < hi; j++) { cmp++; if (a[j] < pv) { if (i !== j) sw(i, j); i++; } } if (i !== hi) sw(i, hi); q(lo, i - 1); q(i + 1, hi); }; q(0, n - 1); }
    return { frames, cmp, swaps, sorted: a.every((v, i) => v === i + 1) }; },
});

LABS.push({ id: "formula", name: "自己写公式", field: "自由创造",
  about: "输入任何你想研究的公式，x 是横轴，其余字母自动变成可以调的参数。支持 + - * / ^、括号，以及 sin、cos、tan、sqrt、abs、exp、ln、log，常数 pi 和 e。可以省略乘号，例如 2x、a(x+1)。",
  laws: ["导数的定义", "微积分基本定理", "一元二次方程求根公式"],
  params: [["f", "公式 y =", "text", "a*sin(b*x) + c", "例如 a*x^2 + b*x + c"], ["g", "对比的第二条 y =（可不填）", "text", "", "例如 x"], ["x0", "横轴从", -100, 100, 0.5, -10, "", [-1000000.0, 1000000.0]], ["x1", "到", -100, 100, 0.5, 10, "", [-1000000.0, 1000000.0]], ["xc", "读数位置 x", -100, 100, 0.1, 1, "", [-1000000.0, 1000000.0]]],
  dyn(p) { const names = new Set(); for (const src of [p.f, p.g]) { if (!src) continue; try { LABMATH.expr(src).vars.forEach(v => names.add(v)); } catch (e) { /* shown in the picture */ } } names.delete("x"); return [...names].sort().map(v => ["v_" + v, "参数 " + v, -10, 10, 0.1, 1, "", [-1e6, 1e6]]); },
  scenes: [["正弦波", { f: "a*sin(b*x) + c", g: "" }], ["抛物线", { f: "a*x^2 + b*x + c", g: "" }], ["指数增长与直线", { f: "a*exp(k*x)", g: "x", x0: -2, x1: 5 }], ["阻尼振动", { f: "exp(-k*x) * cos(w*x)", g: "exp(-k*x)", x0: 0, x1: 20 }], ["钟形曲线", { f: "exp(-(x-m)^2 / (2s^2))", g: "" }], ["有断点：1/x", { f: "1/x", g: "", x0: -5, x1: 5 }]],
  tasks: [["写一个至少带两个参数的公式并画出来", p => { try { return LABMATH.expr(p.f).vars.filter(v => v !== "x").length >= 2; } catch (e) { return false; } }], ["画出两条曲线，并调参数让它们相交", p => { try { const a = LABMATH.expr(p.f), b = LABMATH.expr(p.g), env = {}; for (const k in p) if (k.startsWith("v_")) env[k.slice(2)] = p[k]; let last = 0; for (let i = 0; i <= 400; i++) { env.x = p.x0 + (p.x1 - p.x0) * i / 400; const d = a.fn(env) - b.fn(env); if (isFinite(d) && isFinite(last) && i && d * last <= 0) return true; last = d; } return false; } catch (e) { return false; } }]],
  draw(c, W, H, p, t, K) { let F, Gf; try { F = LABMATH.expr(p.f); Gf = p.g && p.g.trim() ? LABMATH.expr(p.g) : null; } catch (e) { txt(c, "公式有问题", W / 2, H / 2, K.bad, "center", 18); return out([["状态", "等待修改"]], "bad", e.message); }
    if (p.x1 <= p.x0) return out([["状态", "横轴范围不对"]], "bad", "横轴的终点要大于起点。");
    const env = {}; for (const k in p) if (k.startsWith("v_")) env[k.slice(2)] = p[k]; const f = x => { env.x = x; return F.fn(env); }, g2 = Gf ? x => { env.x = x; return Gf.fn(env); } : null, ys = []; let gaps = 0;
    for (let i = 0; i <= 400; i++) { const x = p.x0 + (p.x1 - p.x0) * i / 400; for (const h of g2 ? [f, g2] : [f]) { const y = h(x); if (isFinite(y)) ys.push(y); else gaps++; } }
    if (!ys.length) return out([["状态", "没有可画的点"]], "bad", "在这个范围里公式处处没有定义（例如对负数开平方、取对数）。换一个横轴范围试试。");
    ys.sort((a, b) => a - b); let lo = ys[Math.floor(ys.length * 0.02)], hi = ys[Math.ceil(ys.length * 0.98) - 1]; if (hi - lo < 1e-9) { lo -= 1; hi += 1; } const pad = (hi - lo) * 0.12, g = plot(c, K, W, H, { x: [p.x0, p.x1], y: [lo - pad, hi + pad], xl: "x", yl: "y" });
    if (lo - pad < 0 && hi + pad > 0) g.hline(0, K.muted); if (p.x0 < 0 && p.x1 > 0) g.vline(0, K.muted); if (g2) g.curve(g2, K.blue, 2, 600); g.curve(f, K.accent, 2.5, 600);
    const xc = clampv(p.xc, p.x0, p.x1), yc = f(xc), h = (p.x1 - p.x0) * 1e-5, slope = (f(xc + h) - f(xc - h)) / (2 * h); let area = 0; const n = 2000, dx = (p.x1 - p.x0) / n; for (let i = 0; i < n; i++) { const y = f(p.x0 + (i + 0.5) * dx); if (isFinite(y)) area += y * dx; }
    if (isFinite(yc)) { g.vline(xc, K.hot); g.dot(xc, yc, K.hot, 6); }
    const rows = [["x = " + num(xc) + " 处的值", isFinite(yc) ? num(yc) : "没有定义"], ["这里的斜率（导数）", isFinite(slope) ? num(slope) : "—"], ["曲线下的面积（整个范围）", num(area)]];
    if (gaps) return out(rows, "warn", "有些位置公式没有定义或趋向无穷（例如除以零、对负数开平方、对非正数取对数），曲线在那里断开，面积一项也只算了有定义的部分。");
    return out(rows, "ok", "绿色是你的公式" + (g2 ? "，蓝色是对比的那条" : "") + "。拖动参数滑块看每个参数管什么：有的管高矮，有的管胖瘦，有的管左右或上下平移。"); } });

LABS.push({ id: "balance", name: "配平化学方程式", field: "化学",
  about: "化学反应只是原子重新组合，反应前后每种原子的数目必须相等。点每种物质上面的 + 和 − 调整系数，直到两边的原子数全部对上。可以选现成的反应，也可以自己输入任何反应。",
  laws: ["质量守恒定律", "物质的量的关系", "产率与原子利用率"],
  params: [["eq", "反应（用 -> 分开两边）", "text", "H2 + O2 -> H2O", "例如 Fe + O2 -> Fe2O3"]],
  scenes: [["氢气燃烧", { eq: "H2 + O2 -> H2O" }], ["甲烷燃烧", { eq: "CH4 + O2 -> CO2 + H2O" }], ["合成氨", { eq: "N2 + H2 -> NH3" }], ["铁生锈", { eq: "Fe + O2 -> Fe2O3" }], ["丙烷燃烧", { eq: "C3H8 + O2 -> CO2 + H2O" }], ["光合作用", { eq: "CO2 + H2O -> C6H12O6 + O2" }], ["酸碱中和", { eq: "Ca(OH)2 + HCl -> CaCl2 + H2O" }], ["不可能的反应", { eq: "H2O -> Au" }]],
  tasks: [["配平丙烷燃烧：C3H8 + O2 -> CO2 + H2O", p => p._bal && /C3H8/.test(p.eq) && /CO2/.test(p.eq)], ["配平光合作用", p => p._bal && /C6H12O6/.test(p.eq)], ["自己输入一个上面没有列出的反应并配平", p => p._bal && !["H2 + O2 -> H2O", "CH4 + O2 -> CO2 + H2O", "N2 + H2 -> NH3", "Fe + O2 -> Fe2O3", "C3H8 + O2 -> CO2 + H2O", "CO2 + H2O -> C6H12O6 + O2", "Ca(OH)2 + HCl -> CaCl2 + H2O"].some(s => s.replace(/\s/g, "") === String(p.eq).replace(/\s/g, ""))]],
  actions: [["系数全部归 1", p => { p.coef = null; }], ["告诉我答案", p => { try { const eq = LABMATH.equation(p.eq), b = LABMATH.balance(eq); if (b) p.coef = b; else p._say = "算不出唯一的一组系数：这个反应可能写错了（缺了某种物质），或者它其实是几个反应混在一起。"; } catch (e) { /* the picture shows the error */ } }]],
  draw(c, W, H, p, t, K) { let eq; p._bal = false; try { eq = LABMATH.equation(p.eq); } catch (e) { txt(c, "方程式有问题", W / 2, H / 2, K.bad, "center", 18); return out([["状态", "等待修改"]], "bad", e.message); }
    const sp = eq.left.concat(eq.right), n = sp.length; if (p._eq !== p.eq || !p.coef || p.coef.length !== n) { p.coef = new Array(n).fill(1); p._eq = p.eq; }
    const r = LABMATH.eqCheck(eq, p.coef), cw = Math.min(120, (W - 20) / (n + 0.6)), x0 = (W - cw * (n + 0.6)) / 2, small = cw < 70, kh = small ? 26 : 30; let x = x0;
    sp.forEach((s, i) => { if (i === eq.left.length) { txt(c, "→", x + cw * 0.3, 78, K.ink, "center", 20); x += cw * 0.6; } else if (i) txt(c, "+", x - 2, 78, K.muted, "center", 16);
      const cx = x + cw / 2; key(c, K, p, cx - kh - 3, 12, kh, kh, "−", false, () => { p.coef[i] = Math.max(1, p.coef[i] - 1); }); key(c, K, p, cx + 3, 12, kh, kh, "+", true, () => { p.coef[i] = Math.min(99, p.coef[i] + 1); });
      txt(c, String(p.coef[i]), cx, 74, K.hot, "center", small ? 18 : 22); txt(c, s.text, cx, 100, K.ink, "center", small ? 11 : 14); x += cw; });
    const ty = 126, rh = Math.min(26, (H - ty - 8) / (r.els.length + 1)); txt(c, "原子", W * 0.2, ty, K.muted, "center", 12); txt(c, "左边", W * 0.42, ty, K.muted, "center", 12); txt(c, "右边", W * 0.64, ty, K.muted, "center", 12);
    r.els.forEach((e, i) => { const y = ty + (i + 1) * rh, okk = r.L[e] === r.R[e]; txt(c, e, W * 0.2, y, K.ink, "center", 14); txt(c, String(r.L[e] || 0), W * 0.42, y, K.ink, "center", 14); txt(c, String(r.R[e] || 0), W * 0.64, y, K.ink, "center", 14); txt(c, okk ? "✓ 相等" : "✗ 不等", W * 0.84, y, okk ? K.good : K.bad, "center", 13); });
    const gcd = (a, b) => b ? gcd(b, a % b) : a, common = p.coef.reduce(gcd), rows = [["已经对上的原子", r.els.filter(e => r.L[e] === r.R[e]).length + " / " + r.els.length + " 种"], ["当前的写法", eq.left.map((s, i) => (p.coef[i] > 1 ? p.coef[i] : "") + s.text).join(" + ") + " → " + eq.right.map((s, i) => (p.coef[eq.left.length + i] > 1 ? p.coef[eq.left.length + i] : "") + s.text).join(" + ")]];
    if (p._say) { const s = p._say; p._say = ""; return out(rows, "bad", s); }
    if (r.orphan.length) return out(rows, "bad", "这个反应不可能发生：元素 " + r.orphan.join("、") + " 只出现在一边。化学反应不能凭空造出或消灭一种元素（那是核反应的事，点石成金做不到）。检查一下化学式有没有写错。");
    if (!r.ok) return out(rows, "warn", "还没配平。先从只在两边各出现一次的元素下手，最后再调单质（如 O2）。不能改化学式右下角的小数字，那会变成另一种物质，只能改前面的系数。");
    p._bal = true; return out(rows, common > 1 ? "warn" : "ok", common > 1 ? "原子数已经对上，但所有系数还能同时除以 " + common + "。习惯上要写成最简的整数比。" : "配平了。系数之比就是各物质反应时的分子数之比，也是物质的量之比，由它可以算出要用多少原料、能得到多少产物。"); } });

LABS.push({ id: "titration", name: "酸碱滴定", field: "化学",
  about: "往一杯浓度未知的盐酸里一滴一滴加氢氧化钠，用指示剂的变色判断什么时候刚好中和，从而算出酸的浓度。在曲线上左右拖动就是滴加。注意终点附近：一滴之差，pH 会跳好几个单位。",
  laws: ["酸碱滴定", "pH 的定义", "酸碱质子理论", "水的离子积"],
  params: [["Ca", "酸的浓度", 0.01, 1, 0.01, 0.1, "mol/L"], ["Va", "酸的体积", 5, 50, 1, 25, "mL"], ["Cb", "碱的浓度", 0.01, 1, 0.01, 0.1, "mol/L"], ["Vb", "已经滴入的碱", 0, 80, 0.05, 10, "mL", [0, 80]], ["ind", "指示剂", ["酚酞", "甲基橙", "石蕊"], 0]],
  scenes: [["刚开始滴", { Ca: 0.1, Va: 25, Cb: 0.1, Vb: 5 }], ["快到终点了", { Ca: 0.1, Va: 25, Cb: 0.1, Vb: 24.9 }], ["正好到终点", { Ca: 0.1, Va: 25, Cb: 0.1, Vb: 25 }], ["滴过头了", { Ca: 0.1, Va: 25, Cb: 0.1, Vb: 30 }], ["碱太浓，很难控制", { Ca: 0.05, Va: 10, Cb: 1, Vb: 0.4 }]],
  tasks: [["用酚酞：滴到溶液刚刚变成粉色就停（pH 8.2 到 10.5）", p => { const h = LABMATH.titration(p.Ca, p.Va, p.Cb, p.Vb); return p.ind === 0 && h >= 8.2 && h <= 10.5; }], ["把 pH 精确停在 6.5 到 7.5 之间", p => { const h = LABMATH.titration(p.Ca, p.Va, p.Cb, p.Vb); return h >= 6.5 && h <= 7.5; }], ["酸 0.2 mol/L、20 mL，碱 0.1 mol/L：滴到终点，看用了多少毫升", p => Math.abs(p.Ca - 0.2) < 1e-9 && p.Va === 20 && Math.abs(p.Cb - 0.1) < 1e-9 && Math.abs(p.Vb - 40) <= 0.1]],
  drag(x, y, W, H, p) { const g = p._g; if (g) p.Vb = Math.round(clampv((x - g.ox) / g.pw * 80, 0, 80) * 20) / 20; },
  draw(c, W, H, p, t, K) { const pH = LABMATH.titration(p.Ca, p.Va, p.Cb, p.Vb), Veq = p.Ca * p.Va / p.Cb, fw = Math.min(110, W * 0.2); c.save(); c.translate(fw, 0); const g = plot(c, K, W - fw, H, { x: [0, 80], y: [0, 14], xl: "滴入的碱 (mL)", yl: "pH" }); p._g = { ox: g.ox + fw, pw: g.pw };
    g.curve(x => LABMATH.titration(p.Ca, p.Va, p.Cb, x), K.accent, 2.5, 1600); g.hline(7, K.muted, "中性"); if (Veq <= 80) g.vline(Veq, K.muted, "终点 " + num(Veq)); g.dot(p.Vb, pH, K.hot, 7); c.restore();
    const col = p.ind === 0 ? (pH < 8.2 ? "rgba(200,220,235,.5)" : pH < 10 ? "#f7a8cf" : "#e0469a") : p.ind === 1 ? (pH < 3.1 ? "#e5484d" : pH < 4.4 ? "#f08a3c" : "#f5d33f") : (pH < 5 ? "#e5484d" : pH < 8 ? "#a678c8" : "#3b6fd4");
    const fx = fw / 2 + 4, fy = H * 0.72, lvl = clampv((p.Va + p.Vb) / 130, 0.15, 1); c.fillStyle = col; c.beginPath(); c.moveTo(fx - 30, fy + 30); c.lineTo(fx + 30, fy + 30); c.lineTo(fx + 30 - 22 * lvl, fy + 30 - 60 * lvl); c.lineTo(fx - 30 + 22 * lvl, fy + 30 - 60 * lvl); c.fill();
    c.strokeStyle = K.ink; c.lineWidth = 1.5; c.beginPath(); c.moveTo(fx - 8, fy - 46); c.lineTo(fx - 8, fy - 30); c.lineTo(fx - 30, fy + 30); c.lineTo(fx + 30, fy + 30); c.lineTo(fx + 8, fy - 30); c.lineTo(fx + 8, fy - 46); c.stroke(); box(c, fx - 5, 12, 10, fy - 70, 2, K.soft, K.ink); txt(c, "pH " + pH.toFixed(2), fx, fy + 48, K.ink, "center", 13);
    const over = p.Vb > Veq * 1.03 + 0.05, rows = [["现在的 pH", pH.toFixed(2)], ["恰好中和需要", num(Veq) + " mL"], ["由读数反推酸的浓度", Math.abs(p.Vb - Veq) < 0.06 ? num(p.Cb * p.Vb / p.Va) + " mol/L" : "要先滴到终点"], ["指示剂的颜色", p.ind === 0 ? (pH < 8.2 ? "无色" : "粉红") : p.ind === 1 ? (pH < 3.1 ? "红" : pH < 4.4 ? "橙" : "黄") : (pH < 5 ? "红" : pH < 8 ? "紫" : "蓝")]];
    if (Veq < 2) return out(rows, "warn", "碱太浓了：总共只需要 " + num(Veq) + " 毫升就到终点，而滴定管一滴约 0.05 毫升，读数的相对误差会很大。实际操作要把滴定液配稀一些，让用量落在 20 毫升左右。");
    if (over) return out(rows, "bad", "滴过头了：碱已经过量 " + num(p.Vb - Veq) + " 毫升，这一次的数据作废，只能重做。所以接近终点时要一滴一滴加，每加一滴都摇匀。");
    if (pH > 4 && pH < 10) return out(rows, "warn", "正处在突跃区：这里曲线几乎是竖直的，多加或少加一滴（0.05 毫升），pH 就会变化好几个单位。指示剂正是利用这一段来指示终点。");
    return out(rows, "ok", "还没到终点，溶液仍然是强酸性。离终点较远时可以滴快些。注意 pH 在前面大半程变化很慢，这不代表没有反应，而是因为 pH 是对数。"); } });

LABS.push({ id: "rate", name: "温度与反应快慢", field: "化学",
  about: "温度升高，分子运动加快，更多的分子有足够的能量越过“活化能”这道坎，反应就变快，而且是成倍地变快。冰箱保鲜、高压锅炖肉、电池过热失控，背后是同一个公式。",
  laws: ["阿伦尼乌斯方程", "反应速率方程", "电池寿命与温度", "电池的热失控"],
  params: [["Ea", "活化能", 10, 200, 1, 53, "kJ/mol"], ["T", "温度", -30, 200, 1, 35, "°C", [-200, 2000]]],
  scenes: [["每升 10 度翻一倍", { Ea: 53, T: 35 }], ["放进冰箱（4 度）", { Ea: 53, T: 4 }], ["冷冻（零下 18 度）", { Ea: 53, T: -18 }], ["高压锅（120 度）", { Ea: 80, T: 120 }], ["电池过热到 150 度", { Ea: 100, T: 150 }], ["酶催化：活化能很低", { Ea: 20, T: 37 }]],
  tasks: [["让反应比 25 度时快 100 倍以上", p => LABMATH.arrhenius(p.Ea, 25, p.T) > 100], ["靠降温把反应减慢到 25 度时的十分之一以下", p => LABMATH.arrhenius(p.Ea, 25, p.T) < 0.1], ["找到一个“升温 10 度只快 1.3 倍以内”的活化能", p => LABMATH.arrhenius(p.Ea, 25, 35) < 1.3]],
  draw(c, W, H, p, t, K) { const k = LABMATH.arrhenius(p.Ea, 25, p.T), lo = Math.log10(LABMATH.arrhenius(p.Ea, 25, -30)), hi = Math.log10(LABMATH.arrhenius(p.Ea, 25, 200)), g = plot(c, K, W, H, { x: [-30, 200], y: [lo, hi], xl: "温度 (°C)", yl: "相对 25 °C 的快慢（10 的几次方）" });
    g.curve(x => Math.log10(LABMATH.arrhenius(p.Ea, 25, x)), K.accent); g.hline(0, K.muted, "25 °C 时"); g.vline(p.T, K.hot); g.dot(p.T, Math.log10(k), K.hot, 6);
    const rows = [["相对 25 °C", k >= 1 ? "快 " + num(k) + " 倍" : "慢到 " + num(k) + " 倍"], ["在这个温度再升 10 度", "快 " + LABMATH.arrhenius(p.Ea, p.T, p.T + 10).toFixed(2) + " 倍"], ["原来 1 小时的反应现在要", fmtT(3600 / k).replace(" s", " 秒").replace(" ms", " 毫秒")]];
    if (k > 1000) return out(rows, "bad", "快了上千倍。如果反应本身放热，就会形成恶性循环：越热越快、越快越热，直到失控。锂电池的热失控、化工厂的反应釜爆炸都是这样发生的，所以必须有散热和温度保护。");
    return out(rows, k < 0.2 ? "warn" : "ok", k < 0.2 ? "反应被大大减慢，但没有停止：冰箱只是让食物坏得慢，冷冻的食物放久了同样会变质。" : "活化能越高，反应对温度越敏感。很多常见反应的活化能在 50 kJ/mol 上下，所以有“每升高 10 度快一倍”的经验说法。"); } });

LABS.push({ id: "quadratic", name: "二次函数", field: "数学",
  about: "y = a·x² + b·x + c。拖动三个系数，或者直接在图上拖动抛物线的顶点。看 a 管开口，c 管上下，判别式决定它和横轴有几个交点。",
  laws: ["一元二次方程求根公式", "韦达定理", "极值的必要条件"],
  params: [["a", "a", -5, 5, 0.1, 1, ""], ["b", "b", -20, 20, 0.1, -2, ""], ["c", "c", -20, 20, 0.1, -3, ""]],
  scenes: [["两个交点", { a: 1, b: -2, c: -3 }], ["正好碰到横轴", { a: 1, b: -4, c: 4 }], ["没有交点", { a: 1, b: 0, c: 2 }], ["开口向下（像抛出去的球）", { a: -0.5, b: 3, c: 0 }], ["a 等于 0", { a: 0, b: 2, c: 1 }]],
  tasks: [["让抛物线和横轴正好只有一个交点", p => p.a !== 0 && Math.abs(p.b * p.b - 4 * p.a * p.c) < 1e-9], ["让两个根是 −2 和 3", p => { const r = p.a ? LABMATH.quad(p.a, p.b, p.c).roots : []; return r.length === 2 && Math.abs(r[0] + 2) < 0.02 && Math.abs(r[1] - 3) < 0.02; }], ["让顶点落在 (2, −5)", p => p.a !== 0 && (() => { const r = LABMATH.quad(p.a, p.b, p.c); return Math.abs(r.vx - 2) < 0.06 && Math.abs(r.vy + 5) < 0.15; })()]],
  drag(x, y, W, H, p) { const g = p._g; if (!g || !p.a) return; const vx = Math.round(clampv(-10 + (x - g.ox) / g.pw * 20, -9, 9) * 10) / 10, vy = Math.round(clampv(20 - (y - g.top) / g.ph * 40, -19, 19) * 10) / 10; p.b = Math.round(clampv(-2 * p.a * vx, -20, 20) * 10) / 10; p.c = Math.round(clampv(p.a * vx * vx + vy, -20, 20) * 10) / 10; },
  draw(c, W, H, p, t, K) { const g = plot(c, K, W, H, { x: [-10, 10], y: [-20, 20], xl: "x", yl: "y" }); p._g = g; g.hline(0, K.muted); g.vline(0, K.muted); g.curve(x => p.a * x * x + p.b * x + p.c, K.accent);
    if (p.a === 0) { const root = p.b ? -p.c / p.b : null; if (root !== null) g.dot(root, 0, K.hot, 6); return out([["图像", "一条直线"], ["与横轴的交点", root === null ? (p.c === 0 ? "处处重合" : "没有") : num(root)]], "warn", "a 等于 0 时，x² 这一项消失了，它不再是二次函数，而是一条直线。求根公式里要除以 2a，这时公式也不能用。"); }
    const r = LABMATH.quad(p.a, p.b, p.c); g.dot(r.vx, r.vy, K.blue, 6); r.roots.forEach(x => g.dot(x, 0, K.hot, 6));
    const rows = [["顶点", "(" + num(r.vx) + ", " + num(r.vy) + ")"], ["判别式 b² − 4ac", num(r.d)], ["与横轴的交点", r.roots.length ? r.roots.map(num).join(" 和 ") : "没有"], ["开口", p.a > 0 ? "向上，顶点是最低点" : "向下，顶点是最高点"]];
    if (r.d < 0) return out(rows, "warn", "判别式小于零：抛物线整个在横轴的" + (p.a > 0 ? "上" : "下") + "方，方程在实数范围内没有解（求根公式里出现了负数的平方根，这正是引入虚数的起点）。");
    return out(rows, "ok", Math.abs(r.d) < 1e-9 ? "判别式等于零：抛物线恰好与横轴相切，两个根合并成一个。" : "蓝点是顶点，橙点是根。两个根关于顶点左右对称，它们的和是 −b/a，积是 c/a。"); } });

LABS.push({ id: "circle", name: "单位圆与三角函数", field: "数学",
  about: "半径为 1 的圆上有一个点，绕着圆心转。它的横坐标就是余弦，纵坐标就是正弦。拖动圆上的点，同时看右边的波形是怎样被“画”出来的。",
  laws: ["三角恒等式", "勾股定理", "弧度、弧长与扇形面积", "简谐振动方程"],
  params: [["deg", "角度", -360, 720, 1, 40, "度"]],
  scenes: [["30 度", { deg: 30 }], ["45 度", { deg: 45 }], ["90 度", { deg: 90 }], ["第二象限 150 度", { deg: 150 }], ["转过一整圈再多 30 度", { deg: 390 }], ["负角度", { deg: -60 }]],
  tasks: [["在 90 到 180 度之间找到正弦等于 0.5 的角", p => p.deg === 150], ["找到正弦和余弦相等的一个角", p => Math.abs(Math.sin(LABMATH.rad(p.deg)) - Math.cos(LABMATH.rad(p.deg))) < 1e-9], ["找到一个正切不存在的角", p => ((p.deg % 180) + 180) % 180 === 90]],
  drag(x, y, W, H, p) { const o = p._o; if (!o) return; let d = Math.round(LABMATH.deg(Math.atan2(o[1] - y, x - o[0]))); if (d < 0) d += 360; p.deg = d; },
  draw(c, W, H, p, t, K) { const a = LABMATH.rad(p.deg), s = Math.sin(a), co = Math.cos(a), wide = W > 520, cw = wide ? Math.min(W * 0.45, H) : W, R = Math.min(cw, H) / 2 - 26, cx = cw / 2, cy = H / 2; p._o = [cx, cy];
    seg(c, cx - R - 14, cy, cx + R + 14, cy, K.line, 1); seg(c, cx, cy - R - 14, cx, cy + R + 14, K.line, 1); c.strokeStyle = K.muted; c.lineWidth = 1.5; c.beginPath(); c.arc(cx, cy, R, 0, 7); c.stroke();
    const px = cx + R * co, py = cy - R * s; seg(c, cx, cy, px, py, K.ink, 2); seg(c, cx, cy, px, cy, K.blue, 4); seg(c, px, cy, px, py, K.hot, 4); dot(c, px, py, 8, K.accent); txt(c, "cos", (cx + px) / 2, cy + 16, K.blue, "center", 12); txt(c, "sin", px + (co >= 0 ? 6 : -6), (cy + py) / 2, K.hot, co >= 0 ? "left" : "right", 12);
    c.strokeStyle = K.accent; c.lineWidth = 2; c.beginPath(); c.arc(cx, cy, 20, 0, -(((p.deg % 360) + 360) % 360) * Math.PI / 180, true); c.stroke();
    if (wide) { c.save(); c.translate(cw, 0); const lo = Math.min(0, p.deg), hi = Math.max(360, p.deg), g = plot(c, K, W - cw, H, { x: [lo, hi], y: [-1.2, 1.2], xl: "角度", yl: "" }); g.curve(x => Math.sin(LABMATH.rad(x)), K.hot, 2); g.curve(x => Math.cos(LABMATH.rad(x)), K.blue, 2); g.vline(p.deg, K.muted); g.dot(p.deg, s, K.hot, 5); g.dot(p.deg, co, K.blue, 5); c.restore(); }
    const noTan = Math.abs(co) < 1e-9, rows = [["sin", s.toFixed(4)], ["cos", co.toFixed(4)], ["tan", noTan ? "不存在" : (s / co).toFixed(4)], ["弧度", (a / Math.PI).toFixed(3) + " π"]];
    if (noTan) return out(rows, "warn", "正切不存在：tan = sin ÷ cos，这里 cos 等于 0，除数为零。从图上看，这时半径竖直向上（或向下），它的“斜率”是无穷大。计算器在这里会报错。");
    return out(rows, "ok", "不管转到哪里，sin² + cos² 总等于 1，这就是勾股定理。角度超过 360 度就是多转了一圈，回到同样的位置，所以三角函数每 360 度重复一次。"); } });

LABS.push({ id: "derivative", name: "导数：切线的斜率", field: "数学",
  about: "曲线上取两个点连成一条割线；把两个点越靠越近，割线就越来越接近切线，它的斜率就是导数。拖动图上的点换位置，再把间距 h 调小。也试试有尖角和断点的函数：那里导数不存在。",
  laws: ["导数的定义", "极值的必要条件", "泰勒展开"],
  params: [["fn", "函数", ["x²", "x³ − 3x", "sin x", "|x|（有尖角）", "1/x（有断点）"], 0], ["x", "位置 x", -4, 4, 0.05, 1, ""], ["h", "两点的间距 h", 0.001, 2, 0.001, 1, ""]],
  scenes: [["割线离切线还很远", { fn: 0, x: 1, h: 1.5 }], ["把 h 缩小", { fn: 0, x: 1, h: 0.01 }], ["极值点：切线是平的", { fn: 1, x: 1, h: 0.01 }], ["尖角处", { fn: 3, x: 0, h: 0.5 }], ["断点处", { fn: 4, x: 0, h: 0.5 }]],
  tasks: [["把 h 调小，让割线斜率和导数相差不到 0.01", p => { const L = LABS.find(l => l.id === "derivative"), f = L.fns[p.fn], d = L.dfs[p.fn](p.x); return d !== null && Math.abs((f(p.x + p.h) - f(p.x)) / p.h - d) < 0.01; }], ["在 x³ − 3x 上找到一个导数为 0 的点", p => p.fn === 1 && Math.abs(Math.abs(p.x) - 1) < 1e-9], ["找到一个导数不存在的点", p => (p.fn === 3 || p.fn === 4) && p.x === 0]],
  fns: [x => x * x, x => x * x * x - 3 * x, Math.sin, Math.abs, x => 1 / x], dfs: [x => 2 * x, x => 3 * x * x - 3, Math.cos, x => x === 0 ? null : Math.sign(x), x => x === 0 ? null : -1 / (x * x)],
  drag(x, y, W, H, p) { const g = p._g; if (g) p.x = Math.round(clampv(-4 + (x - g.ox) / g.pw * 8, -4, 4) * 20) / 20; },
  draw(c, W, H, p, t, K) { const f = this.fns[p.fn], d = this.dfs[p.fn](p.x), g = plot(c, K, W, H, { x: [-4, 4], y: [-6, 6], xl: "x", yl: "y" }); p._g = g; g.hline(0, K.muted); g.vline(0, K.muted);
    if (p.fn === 4) { g.curve(x => x < -0.01 ? 1 / x : NaN, K.accent, 2.5, 800); g.curve(x => x > 0.01 ? 1 / x : NaN, K.accent, 2.5, 800); } else g.curve(f, K.accent);
    const y0 = f(p.x), y1 = f(p.x + p.h), sec = (y1 - y0) / p.h; if (isFinite(y0)) { if (isFinite(sec)) g.curve(x => y0 + sec * (x - p.x), K.blue, 1.5, 2); if (d !== null) g.curve(x => y0 + d * (x - p.x), K.hot, 2, 2); g.dot(p.x, y0, K.hot, 6); if (isFinite(y1)) g.dot(p.x + p.h, y1, K.blue, 5); }
    const rows = [["割线的斜率（蓝）", isFinite(sec) ? sec.toFixed(4) : "算不出"], ["导数，即切线的斜率（橙）", d === null ? "不存在" : d.toFixed(4)], ["两者相差", d === null || !isFinite(sec) ? "—" : Math.abs(sec - d).toExponential(1)]];
    if (d === null) return out(rows, "bad", p.fn === 3 ? "导数不存在：这里是一个尖角。从右边靠近，斜率是 +1；从左边靠近，斜率是 −1。两边对不上，就没有唯一的切线。神经网络里常用的 ReLU 函数在 0 点就是这种情况。" : "导数不存在：函数在这里根本没有定义（除以零），曲线断成了两支，谈不上切线。");
    if (Math.abs(d) < 1e-9) return out(rows, "ok", "导数为 0：切线是水平的，这里是曲线的一个峰顶或谷底。求最大值、最小值，就是找导数为零的点；训练神经网络也是在找这样的点。");
    return out(rows, Math.abs(sec - d) > 0.1 ? "warn" : "ok", Math.abs(sec - d) > 0.1 ? "h 还比较大，割线和切线明显不同。把 h 调小，看蓝线怎样转向橙线。" : "h 很小时，割线几乎和切线重合。导数就是这个“h 趋向 0 时的极限”，它表示函数在这一点变化得多快。"); } });

LABS.push({ id: "dice", name: "掷骰子：从随机到规律", field: "数学",
  about: "每次掷若干个骰子，把点数加起来，记下来，重复很多次。单看一次完全是随机的；次数多了，分布的形状就稳定下来，而且骰子越多越像一口钟。这就是大数定律和中心极限定理。",
  laws: ["大数定律与中心极限定理", "正态分布", "期望与方差", "概率的加法与乘法公式"],
  params: [["n", "每次掷几个骰子", 1, 12, 1, 2, "个"], ["N", "总共掷多少次", 10, 50000, 10, 600, "次"], ["bias", "骰子", ["公平的", "灌了铅：一半的时候出 6"], 0]],
  scenes: [["一个骰子：六种结果一样多", { n: 1, N: 6000, bias: 0 }], ["两个骰子：7 最常见", { n: 2, N: 6000, bias: 0 }], ["十个骰子：钟形", { n: 10, N: 20000, bias: 0 }], ["只掷 20 次：看不出规律", { n: 2, N: 20, bias: 0 }], ["灌铅的骰子", { n: 1, N: 6000, bias: 1 }]],
  tasks: [["让平均值和理论值相差不到 0.01（提示：多掷）", p => p.bias === 0 && Math.abs(LABMATH.dice(p.n, p.N, 42 + (p.seed || 0), 0).mean - 3.5 * p.n) < 0.01], ["只掷 30 次以内，连换 3 批，看每次的图都不一样", p => p.N <= 30 && (p.seed || 0) >= 3], ["用灌铅的骰子，看平均值偏到了多少", p => p.bias === 1 && p.N >= 1000]],
  actions: [["再掷一遍", p => { p.seed = (p.seed || 0) + 1; }]],
  draw(c, W, H, p, t, K) { const r = memo(p, [p.n, p.N, p.bias, p.seed].join(), () => LABMATH.dice(p.n, p.N, 42 + (p.seed || 0), p.bias)), k = r.counts.length, max = Math.max(...r.counts), mu = p.bias ? p.n * 4.5 : 3.5 * p.n, varr = (p.bias ? 3.25 : 35 / 12) * p.n, sd = Math.sqrt(varr);
    const g = plot(c, K, W, H, { x: [p.n - 0.5, 6 * p.n + 0.5], y: [0, Math.max(max / p.N, 1 / Math.sqrt(2 * Math.PI * varr)) * 1.15], xl: "点数之和", yl: "出现的比例" }), bw = g.pw / k;
    r.counts.forEach((v, i) => { const y = g.Y(v / p.N); box(c, g.ox + i * bw + 1, y, Math.max(1, bw - 2), g.oy - y, 2, K.accent); }); if (p.n >= 2) g.curve(x => Math.exp(-((x - mu) ** 2) / (2 * varr)) / Math.sqrt(2 * Math.PI * varr), K.hot, 2);
    const mode = r.counts.indexOf(max) + p.n, rows = [["这一轮的平均值", r.mean.toFixed(3)], ["理论平均值", mu.toFixed(2)], ["出现最多的和", String(mode)], ["平均值的误差大约", "±" + (sd / Math.sqrt(p.N)).toFixed(3)]];
    if (p.bias) return out(rows, "warn", "骰子被做了手脚：6 出现得特别多，平均值从 " + (3.5 * p.n).toFixed(1) + " 偏到了 " + mu.toFixed(1) + " 左右。只掷几次看不出来，掷得足够多，统计结果就会暴露它。检验药效、查作弊、做质量检测，用的是同一个思路。");
    if (p.N < 100) return out(rows, "warn", "次数太少：图坑坑洼洼，再掷一遍形状就变了，这时下任何结论都不可靠。平均值的误差与次数的平方根成反比：想把误差缩小到十分之一，要多掷一百倍。");
    return out(rows, "ok", p.n === 1 ? "一个骰子：六种点数出现得差不多一样多（均匀分布）。" : "多个骰子的和：中间的值有更多种凑法，所以更常见。橙线是正态分布（钟形曲线），骰子越多贴得越紧。身高、测量误差、考试分数近似服从它，原因相同：它们都是许多小的随机因素加在一起。"); } });

LABS.push({ id: "regression", name: "给数据画一条最合适的直线", field: "数学",
  about: "在图上点一下就添加一个数据点，再点一次同一个点就删掉它。程序会画出离所有点“总体最近”的那条直线（最小二乘法）。试试加一个离群的点，看它能把结果带偏多少。",
  laws: ["最小二乘法", "一元线性回归", "协方差与相关系数"],
  params: [],
  scenes: [["明显的直线关系", { pts: [[1, 1.8], [2, 2.9], [3, 3.6], [4, 5.2], [5, 5.9], [6, 7.1], [7, 7.8], [8, 9.3]] }], ["没有关系的一团点", { pts: [[2, 7], [3, 2], [4, 8], [5, 4], [6, 6.5], [7, 2.5], [8, 7.5], [3.5, 5], [6.5, 3.5]] }], ["一个离群点带偏了结果", { pts: [[1, 2], [2, 2.6], [3, 3.1], [4, 3.4], [5, 4.1], [6, 4.4], [9, 0.5]] }], ["其实是曲线", { pts: [[1, 9], [2, 5.2], [3, 2.8], [4, 1.6], [5, 1.4], [6, 2.4], [7, 4.6], [8, 8.2]] }], ["清空，自己点", { pts: [] }]],
  tasks: [["点出 6 个以上的点，让 R² 超过 0.95", p => p.pts.length >= 6 && (LABMATH.fit(p.pts) || {}).r2 > 0.95], ["有 7 个以上的点，R² 却低于 0.2", p => p.pts.length >= 7 && (LABMATH.fit(p.pts) || { r2: 1 }).r2 < 0.2], ["做出一条斜率为负的拟合直线（至少 5 个点）", p => p.pts.length >= 5 && (LABMATH.fit(p.pts) || { k: 0 }).k < -0.3]],
  init(p) { p.pts = [[1, 1.8], [2, 2.9], [3, 3.6], [4, 5.2], [5, 5.9], [6, 7.1], [7, 7.8], [8, 9.3]]; },
  actions: [["清空", p => { p.pts = []; }], ["撤销最后一个点", p => { p.pts.pop(); }]],
  click(x, y, W, H, p) { const g = p._g; if (!g) return; const dx = (x - g.ox) / g.pw * 10, dy = (g.oy - y) / g.ph * 10; if (dx < 0 || dx > 10 || dy < 0 || dy > 10) return; const i = p.pts.findIndex(q => Math.hypot((q[0] - dx) / 10 * g.pw, (q[1] - dy) / 10 * g.ph) < 14); if (i >= 0) p.pts.splice(i, 1); else if (p.pts.length < 200) p.pts.push([Math.round(dx * 20) / 20, Math.round(dy * 20) / 20]); },
  draw(c, W, H, p, t, K) { const g = plot(c, K, W, H, { x: [0, 10], y: [0, 10], xl: "x", yl: "y" }); p._g = g; const r = LABMATH.fit(p.pts);
    if (r) { g.curve(x => r.k * x + r.b, K.accent, 2.5, 2); p.pts.forEach(([x, y]) => seg(c, g.X(x), g.Y(y), g.X(x), g.Y(clampv(r.k * x + r.b, 0, 10)), K.line, 1)); } p.pts.forEach(([x, y]) => g.dot(x, y, K.hot, 5));
    if (!p.pts.length) txt(c, "在这里点一下，添加数据点", g.ox + g.pw / 2, g.top + g.ph / 2, K.muted, "center", 14);
    if (!r) return out([["数据点", p.pts.length + " 个"], ["直线", "还画不出来"]], "warn", p.pts.length < 2 ? "至少要两个点才能确定一条直线。" : "所有点的 x 都相同，是一条竖线，写不成 y = kx + b 的形式。");
    const rows = [["数据点", p.pts.length + " 个"], ["直线", "y = " + num(r.k) + " x " + (r.b >= 0 ? "+ " : "− ") + num(Math.abs(r.b))], ["R²（直线解释了多少变化）", r.r2.toFixed(3)]];
    if (p.pts.length === 2) return out(rows, "warn", "两个点永远能被一条直线完美穿过，R² 是 1，但这不说明任何规律。数据太少时的“完美拟合”没有意义。");
    if (r.r2 < 0.3) return out(rows, "warn", "R² 很低：这条线几乎解释不了数据的变化。可能两者本来就没有关系，可能关系不是直线（先看图再拟合！），也可能被个别离群的点带偏了。这时拿这条线去预测是不可靠的。");
    return out(rows, "ok", "灰色的短线是每个点到直线的竖直距离，最小二乘法让这些距离的平方之和最小。注意：因为用的是平方，离得远的点影响特别大；另外，两个量一起变，不等于一个导致了另一个。"); } });

LABS.push({ id: "logic", name: "逻辑门与真值表", field: "信息与计算",
  about: "计算机里的一切最终都由“与、或、非”这样的逻辑门搭成。点上面的开关改变输入，看输出的灯。表达式可以自己写：用字母 A、B、C、D 表示输入，用 与、或、非、异或、与非、或非 和括号把它们连起来。",
  laws: ["德摩根定律", "CMOS 逻辑门的晶体管数", "布尔代数的基本定律"],
  params: [["ex", "逻辑表达式", "text", "A 与 B", "例如 (A 或 B) 与 非 C"]],
  scenes: [["与", { ex: "A 与 B" }], ["或", { ex: "A 或 B" }], ["非", { ex: "非 A" }], ["与非", { ex: "A 与非 B" }], ["异或", { ex: "A 异或 B" }], ["三人表决", { ex: "(A 与 B) 或 (B 与 C) 或 (A 与 C)" }], ["全加器的本位和", { ex: "A 异或 B 异或 C" }], ["永远是 0", { ex: "A 与 非 A" }]],
  tasks: [["不用“异或”，写出一个只在 A、B 不同时输出 1 的表达式", p => { try { const L = LABMATH.logic(p.ex); return !/异或|xor|\^/i.test(p.ex) && L.vars.join() === "A,B" && LABMATH.truth(L).join("") === "0110"; } catch (e) { return false; } }], ["只用“与非”做出“非 A”", p => { try { const L = LABMATH.logic(p.ex); return /与非|nand/i.test(p.ex) && !/非\s*A|not|[!~]/i.test(p.ex.replace(/与非/g, "")) && L.vars.join() === "A" && LABMATH.truth(L).join("") === "10"; } catch (e) { return false; } }], ["写出三人表决器：三个输入里至少两个是 1 就输出 1", p => { try { const L = LABMATH.logic(p.ex); return L.vars.join() === "A,B,C" && LABMATH.truth(L).join("") === "00010111"; } catch (e) { return false; } }]],
  draw(c, W, H, p, t, K) { let L; try { L = LABMATH.logic(p.ex); } catch (e) { txt(c, "表达式有问题", W / 2, H / 2, K.bad, "center", 18); return out([["状态", "等待修改"]], "bad", e.message); }
    p.inp = p.inp || {}; const n = L.vars.length, env = {}; L.vars.forEach(v => env[v] = p.inp[v] ? 1 : 0); const y = L.fn(env), tb = LABMATH.truth(L), ones = tb.filter(v => v).length;
    const kw = 54, gap = 12, tot = n * kw + (n - 1) * gap, sx = W * 0.26 - tot / 2; L.vars.forEach((v, i) => { const x = Math.max(8, sx) + i * (kw + gap); txt(c, v, x + kw / 2, 26, K.ink, "center", 14); key(c, K, p, x, 34, kw, 40, env[v] ? "1" : "0", !!env[v], () => { p.inp[v] = !p.inp[v]; }); });
    if (!n) txt(c, "没有输入", W * 0.26, 56, K.muted, "center", 13);
    const lx = W * 0.26, ly = H * 0.66; if (y) { c.save(); c.globalAlpha = 0.35; dot(c, lx, ly, 46, "#f6c343"); c.restore(); } dot(c, lx, ly, 28, y ? "#f6c343" : K.soft); c.strokeStyle = K.ink; c.lineWidth = 1.5; c.beginPath(); c.arc(lx, ly, 28, 0, 7); c.stroke(); txt(c, "输出 " + y, lx, ly + 54, K.ink, "center", 15); seg(c, lx, 78, lx, ly - 30, K.muted, 1.5, [4, 4]);
    const rowsN = tb.length, tx = W * 0.56, cwid = Math.min(40, (W - tx - 10) / (n + 1)), rh = Math.min(24, (H - 40) / (rowsN + 1)), cur = L.vars.reduce((m, v) => m * 2 + env[v], 0); L.vars.concat(["输出"]).forEach((v, i) => txt(c, v, tx + i * cwid + cwid / 2, 22, K.muted, "center", 12));
    tb.forEach((v, m) => { const yy = 30 + m * rh; if (m === cur) box(c, tx - 4, yy, cwid * (n + 1) + 8, rh, 5, K.soft, K.accent); for (let i = 0; i < n; i++) txt(c, String((m >> (n - 1 - i)) & 1), tx + i * cwid + cwid / 2, yy + rh * 0.7, K.ink, "center", 13); txt(c, String(v), tx + n * cwid + cwid / 2, yy + rh * 0.7, v ? K.hot : K.muted, "center", 14); });
    const rows = [["现在的输出", String(y)], ["输入的组合", rowsN + " 种"], ["其中输出为 1 的", ones + " 种"]];
    if (ones === 0) return out(rows, "warn", "这个电路的输出永远是 0，不管输入是什么（例如“A 与 非 A”：一件事不可能同时成立又不成立）。它等于一根直接接地的线，里面的门全是浪费。");
    if (ones === rowsN) return out(rows, "warn", "这个电路的输出永远是 1，和输入无关。化简之后它不需要任何门。");
    return out(rows, "ok", "右边是真值表：把所有输入组合都列出来，绿框是当前这一行。任何逻辑功能都可以只用“与非”门搭出来，芯片正是这样做的：一个二输入与非门只要 4 个晶体管。"); } });

LABS.push({ id: "adder", name: "加法器与溢出", field: "信息与计算",
  about: "计算机怎样做加法：每一位用几个逻辑门算出本位的和与进位，进位传给左边一位。直接点上面的 0 和 1 改变两个数。4 位只能表示 16 个数，加出界就会溢出，这是很多软件事故的根源。",
  laws: ["整数溢出", "二进制的表示能力", "补码", "CMOS 逻辑门的晶体管数"],
  params: [["A", "A", 0, 15, 1, 6, ""], ["B", "B", 0, 15, 1, 7, ""], ["mode", "把这 4 位看作", ["无符号数（0 到 15）", "补码表示的有符号数（−8 到 7）"], 0]],
  scenes: [["6 + 7", { A: 6, B: 7, mode: 0 }], ["15 + 1：全部进位", { A: 15, B: 1, mode: 0 }], ["9 + 9：装不下", { A: 9, B: 9, mode: 0 }], ["补码：7 + 1 变成 −8", { A: 7, B: 1, mode: 1 }], ["补码：5 + (−3)", { A: 5, B: 13, mode: 1 }]],
  tasks: [["制造一次无符号溢出", p => p.mode === 0 && p.A + p.B > 15], ["在补码模式下算 7 + 1，看它变成了多少", p => p.mode === 1 && p.A === 7 && p.B === 1], ["在补码模式下算出 −1 + 1 = 0（提示：−1 的四位补码是 1111）", p => p.mode === 1 && ((p.A === 15 && p.B === 1) || (p.A === 1 && p.B === 15))]],
  draw(c, W, H, p, t, K) { const r = LABMATH.add4(p.A, p.B), bw = Math.min(64, (W - 130) / 4), right = W / 2 + bw * 2 + 30, rh = Math.min(48, (H - 20) / 5.4), names = ["A", "B", "进位输入", "本位和", "进位输出"], get = [b => b.a, b => b.b, b => b.cin, b => b.s, b => b.cout];
    for (let i = 0; i < 4; i++) txt(c, "第 " + i + " 位", right - (i + 0.5) * bw, 14, K.muted, "center", 11);
    names.forEach((nm, j) => { const y = 22 + j * rh; txt(c, nm, right - 4 * bw - 10, y + rh * 0.55, K.muted, "right", 13);
      r.bits.forEach((b, i) => { const v = get[j](b), x = right - (i + 1) * bw + 4, fn = j === 0 ? () => { p.A ^= 1 << i; } : j === 1 ? () => { p.B ^= 1 << i; } : null; key(c, K, p, x, y + 3, bw - 8, rh - 8, String(v), !!v, fn, j >= 2 ? K.hot : K.accent); }); });
    const sg = v => v > 7 ? v - 16 : v, bin = v => v.toString(2).padStart(4, "0");
    if (p.mode === 0) { const rows = [["十进制", p.A + " + " + p.B + " = " + (p.A + p.B)], ["二进制", bin(p.A) + " + " + bin(p.B) + " = " + (r.carry ? "1 " : "") + bin(r.sum)], ["4 位里实际存下的", r.sum + ""]];
      return r.carry ? out(rows, "bad", "溢出：正确答案 " + (p.A + p.B) + " 需要 5 位，最高位的进位没有地方放，被丢掉了，留下的是错误的 " + r.sum + "。就像里程表转满归零。真实事故：一枚火箭曾因为把一个大数塞进太小的变量而在升空后自毁。") : out(rows, "ok", "点 A 和 B 那两行的格子可以直接改数。从右边最低位开始看：1 + 1 得 0 并向左进 1，和十进制“满十进一”是同一个道理，只不过是满二进一。"); }
    const a = sg(p.A), b = sg(p.B), s = sg(r.sum), bad = a + b !== s, rows = [["十进制", "(" + a + ") + (" + b + ") = " + (a + b)], ["二进制", bin(p.A) + " + " + bin(p.B) + " = " + bin(r.sum)], ["4 位里存下的结果读作", String(s)]];
    return bad ? out(rows, "bad", "溢出：两个" + (a > 0 ? "正" : "负") + "数相加，结果却成了" + (s < 0 ? "负" : "正") + "数 " + s + "。补码里最高位表示正负，结果超出 −8 到 7 的范围时，这一位就被“冲”掉了。程序里计数器加到最大值突然变成负数，就是这个现象。") :
      out(rows, "ok", "补码的妙处：负数用“取反加一”表示（−3 是 1101），之后加法器完全不用区分正负，照常相加就得到正确结果。减法也就变成了加法，硬件上省掉了一套减法电路。"); } });

LABS.push({ id: "cpu", name: "一台最小的计算机", field: "信息与计算",
  about: "它只有 16 格内存、一个累加器和 6 种指令，但工作方式和所有计算机一样：取出一条指令，执行，再取下一条。按“走一步”看它怎样一步步算出结果。可以选现成的程序，也可以自己写。",
  laws: ["冯·诺依曼结构", "处理器的性能方程", "二进制的表示能力"],
  params: [["prog", "程序", ["3 + 4", "5 × 3（用循环相加）", "从 3 倒数到 0", "出错：忘了写停机", "自己写"], 0], ["code", "自己写的程序（先在上面选“自己写”）", "text", "取数 11; 减 12; 存数 13; 停机; 11=9; 12=4", "指令用分号隔开；数据写成 11=9"]],
  tasks: [["把“5 × 3”运行到停机，确认结果是 15", p => p.prog === 1 && p.cpu && p.cpu.halted && p.cpu.mem[13] === 15], ["亲眼看一次“把数据当成指令执行”的崩溃", p => !!(p.cpu && p.cpu.crashed)], ["自己写程序算出 9 − 4 并正常停机", p => p.prog === 4 && p.cpu && p.cpu.halted && /减|sub/i.test(p.code) && p.cpu.mem.some(v => v === 5)], ["自己写一个永远停不下来的程序（死循环）", p => p.prog === 4 && p.cpu && p.cpu.looping]],
  actions: [["走一步", p => { if (p.cpu) LABMATH.cpuStep(p.cpu); }], ["一直运行", p => { if (!p.cpu) return; let n = 0; while (!p.cpu.halted && !p.cpu.crashed && n++ < 500) LABMATH.cpuStep(p.cpu); if (n > 500) { p.cpu.looping = true; p.cpu.last = "已经连续执行了 500 步还没有停：这是死循环。真正的计算机不会自己发现这一点，程序“卡死”就是这样来的。"; } }], ["从头再来", p => { p._key = ""; }]],
  draw(c, W, H, p, t, K) { const key2 = p.prog + "|" + (p.prog === 4 ? p.code : ""); if (p._key !== key2 || !p.cpu) { p._key = key2; p._err = ""; try { if (p.prog === 4) { p.cpu = LABMATH.cpuNew(0); p.cpu.mem = LABMATH.cpuParse(p.code); } else p.cpu = LABMATH.cpuNew(p.prog); } catch (e) { p.cpu = null; p._err = e.message; } }
    if (!p.cpu) { txt(c, "程序有问题", W / 2, H / 2, K.bad, "center", 18); return out([["状态", "等待修改"]], "bad", p._err); }
    const s = p.cpu, cols = 4, gx = W > 560 ? W * 0.36 : 8, cw = (W - gx - 8) / cols, ch = (H - 16) / 4;
    for (let i = 0; i < 16; i++) { const x = gx + (i % cols) * cw, y = 8 + Math.floor(i / cols) * ch, v = s.mem[i], isPc = i === s.pc && !s.halted; box(c, x + 3, y + 3, cw - 6, ch - 6, 8, isPc ? K.soft : K.panel, isPc ? K.accent : K.line); txt(c, String(i), x + 10, y + 18, K.muted, "left", 11);
      txt(c, Array.isArray(v) ? LABMATH.CPU_OPS[v[0]] + (v[0] === 5 ? "" : " " + v[1]) : String(v), x + cw / 2, y + ch / 2 + 9, Array.isArray(v) ? K.ink : K.hot, "center", cw < 76 ? 11 : 14); }
    if (W > 560) { box(c, 14, 20, gx - 34, 64, 10, K.soft, K.line); txt(c, "累加器", 26, 42, K.muted, "left", 12); txt(c, String(s.acc), 26, 70, K.ink, "left", 22); box(c, 14, 96, gx - 34, 64, 10, K.soft, K.line); txt(c, "下一条指令在第几格", 26, 118, K.muted, "left", 12); txt(c, String(s.pc), 26, 146, K.accent, "left", 22); txt(c, "黑字是指令，橙字是数据", 14, 186, K.muted, "left", 12); txt(c, "绿框是马上要执行的那一格", 14, 206, K.muted, "left", 12); }
    const res = p.prog < 4 ? LABMATH.cpuPrograms[p.prog].result : null, rows = [["累加器", String(s.acc)], ["下一条指令的位置", s.halted ? "已停机" : "第 " + s.pc + " 格"], ["已经执行", s.steps + " 步"], ["结果", res !== null ? "第 " + res + " 格 = " + s.mem[res] : "看内存里的橙色数字"]];
    if (s.crashed) return out(rows, "bad", s.crashed + " 这类错误在真实计算机上表现为程序崩溃，也是很多安全漏洞的来源：攻击者设法让计算机把他送来的数据当成指令执行。");
    if (s.looping) return out(rows, "bad", s.last);
    return out(rows, s.halted ? "ok" : "ok", s.last + (s.halted ? "" : "")); } });

LABS.push({ id: "sort", name: "排序算法的快慢", field: "信息与计算", animated: true,
  about: "把一堆乱序的数从小到大排好。同样的任务，不同的方法需要的比较次数可以差几十倍，数据越多差得越多。再试试“意外情况”：把已经排好的数据交给快速排序。",
  laws: ["算法的时间复杂度", "比较排序的下界", "阿姆达尔定律"],
  params: [["n", "数据个数", 5, 80, 1, 30, "个"], ["algo", "方法", ["冒泡排序", "插入排序", "快速排序"], 0], ["order", "一开始的顺序", ["打乱的", "已经排好的", "完全倒过来的"], 0]],
  scenes: [["冒泡排序", { algo: 0, order: 0 }], ["快速排序", { algo: 2, order: 0 }], ["已排好的数据交给插入排序：最好情况", { algo: 1, order: 1 }], ["已排好的数据交给快速排序：最坏情况", { algo: 2, order: 1 }], ["倒序交给冒泡排序", { algo: 0, order: 2 }]],
  tasks: [["让快速排序的比较次数超过同样数据量下的冒泡排序的八成", p => p.algo === 2 && p.n >= 20 && LABMATH.sortTrace(p.n, 2, 9, p.order).cmp >= 0.8 * p.n * (p.n - 1) / 2], ["找到一种只需要 n − 1 次比较的情况", p => LABMATH.sortTrace(p.n, p.algo, 9, p.order).cmp === p.n - 1], ["60 个以上打乱的数据，用不超过 600 次比较排好", p => p.n >= 60 && p.order === 0 && LABMATH.sortTrace(p.n, p.algo, 9, 0).cmp <= 600]],
  draw(c, W, H, p, t, K) { const r = memo(p, [p.n, p.algo, p.order].join(), () => LABMATH.sortTrace(p.n, p.algo, 9, p.order)), dur = 5, f = r.frames[Math.min(r.frames.length - 1, Math.floor((t % (dur + 1.5)) / dur * r.frames.length))], bw = (W - 30) / p.n, done = (t % (dur + 1.5)) >= dur;
    f.forEach((v, i) => { const h = v / p.n * (H - 40); box(c, 15 + i * bw + 0.5, H - 16 - h, Math.max(1, bw - 1.5), h, Math.min(3, bw / 3), v === i + 1 ? (done ? K.good : K.accent) : K.hot); });
    const nlog = p.n * Math.log2(p.n), n2 = p.n * (p.n - 1) / 2, rows = [["比较了", r.cmp + " 次"], ["交换了", r.swaps + " 次"], ["理论上最少约需", nlog.toFixed(0) + " 次（n × log₂n）"], ["最笨的情况", n2.toFixed(0) + " 次（约 n²/2）"]];
    if (p.algo === 2 && r.cmp > 0.8 * n2) return out(rows, "bad", "快速排序掉进了最坏情况：数据本来就有序时，这里每次都选最后一个数当“基准”，结果每次只能分出去一个数，退化得和冒泡排序一样慢。真实的程序库会随机选基准或取三个数的中间值来避免，否则别人可以故意构造数据把你的服务器拖垮。");
    if (r.cmp === p.n - 1) return out(rows, "ok", "最好情况：数据本来就排好了，插入排序每个数只比较一次就发现不用动，总共只要 n − 1 次。所以对“差不多已经有序”的数据，简单的插入排序反而最快。");
    return out(rows, r.cmp > 0.6 * n2 ? "warn" : "ok", r.cmp > 0.6 * n2 ? "比较次数接近 n²/2。数据量翻 10 倍，时间就要翻 100 倍：一万个数还行，一亿个数就要算上很多天。" : "比较次数接近 n × log₂n，这已经接近任何“靠比较来排序”的方法的理论极限。数据量翻 10 倍，时间只多十几倍。"); } });

LABS.push({ id: "amdahl", name: "多核能快多少", field: "信息与计算",
  about: "一个程序里总有一部分只能一步一步做，不能分给多个处理器同时做。这一小部分决定了加速的上限：哪怕只有 5% 不能并行，核再多也超不过 20 倍。",
  laws: ["阿姆达尔定律", "处理器的性能方程", "摩尔定律"],
  params: [["par", "能并行的部分", 0, 100, 0.5, 90, "%"], ["n", "处理器核数", 1, 1024, 1, 16, "个"]],
  scenes: [["90% 能并行，16 核", { par: 90, n: 16 }], ["99% 能并行，256 核", { par: 99, n: 256 }], ["一半能并行，64 核", { par: 50, n: 64 }], ["完全能并行", { par: 100, n: 64 }], ["完全不能并行", { par: 0, n: 64 }]],
  tasks: [["用不超过 16 个核得到 10 倍以上的加速", p => p.n <= 16 && LABMATH.amdahl(p.par / 100, p.n) >= 10], ["找到“用上 256 个核也到不了 5 倍”的情况", p => p.n >= 256 && LABMATH.amdahl(p.par / 100, p.n) < 5]],
  draw(c, W, H, p, t, K) { const f = p.par / 100, S = LABMATH.amdahl(f, p.n), lim = f < 1 ? 1 / (1 - f) : Infinity, xm = Math.max(16, p.n), ym = Math.min(xm, isFinite(lim) ? Math.max(lim * 1.15, 2) : xm), g = plot(c, K, W, H, { x: [1, xm], y: [0, ym], xl: "核数", yl: "加速倍数" });
    g.curve(x => x, K.line, 1.5, 2); g.curve(x => LABMATH.amdahl(f, x), K.accent); if (isFinite(lim) && lim <= ym) g.hline(lim, K.hot, "上限 " + num(lim) + " 倍"); g.dot(p.n, S, K.hot, 6);
    const rows = [["加速", S.toFixed(2) + " 倍"], ["上限（核数无穷多）", isFinite(lim) ? num(lim) + " 倍" : "没有上限"], ["每个核的利用率", (S / p.n * 100).toFixed(1) + " %"]];
    if (S / p.n < 0.5 && p.n > 1) return out(rows, "warn", "加核已经不划算：" + p.n + " 个核只换来 " + S.toFixed(1) + " 倍，一多半的算力在空等那段不能并行的部分。这时该做的不是加核，而是想办法缩短串行的那一段。");
    return out(rows, "ok", "灰色斜线是理想情况（几个核就快几倍）。真实曲线总在它下面，而且越来越平。所以手机芯片不会无限堆核，显卡和人工智能芯片则专挑那些几乎能完全并行的计算来做。"); } });

LABS.push({ id: "gd", name: "梯度下降", field: "机器学习与人工智能",
  about: "训练神经网络的核心方法：站在一条起伏的曲线上，每次朝着下坡的方向走一步。步子（学习率）太小走得慢，太大会来回震荡甚至飞出去；起点不同，可能落进不同的谷底。可以在图上拖动起点。",
  laws: ["梯度与梯度下降", "随机梯度下降", "极值的必要条件", "学习率与收敛"],
  params: [["x0", "起点", -1.9, 1.9, 0.05, 1.7, ""], ["lr", "学习率（步子大小）", 0.002, 0.6, 0.002, 0.05, ""], ["n", "走多少步", 1, 200, 1, 40, "步"]],
  scenes: [["步子合适", { x0: 1.7, lr: 0.05, n: 40 }], ["步子太小", { x0: 1.7, lr: 0.004, n: 40 }], ["来回震荡", { x0: 1.7, lr: 0.22, n: 40 }], ["飞出去了", { x0: 1.7, lr: 0.5, n: 40 }], ["从左边出发：落进更深的谷", { x0: -1.7, lr: 0.05, n: 40 }], ["一步就翻过山", { x0: 0.6, lr: 0.3, n: 40 }]],
  tasks: [["从右边（起点大于 0.5）出发，最后落进左边更深的谷底", p => { const r = LABMATH.gd(p.x0, p.lr, p.n), x = r.xs[r.xs.length - 1]; return p.x0 > 0.5 && !r.diverged && x < -0.9 && Math.abs(LABMATH.gdDf(x)) < 0.05; }], ["只用 10 步以内走到谷底（坡度小于 0.01）", p => { const r = LABMATH.gd(p.x0, p.lr, p.n); return p.n <= 10 && Math.abs(p.x0) > 1.3 && !r.diverged && Math.abs(LABMATH.gdDf(r.xs[r.xs.length - 1])) < 0.01; }], ["让它发散", p => LABMATH.gd(p.x0, p.lr, p.n).diverged]],
  drag(x, y, W, H, p) { p.x0 = Math.round(clampv(-2 + (x - 30) / (W - 60) * 4, -1.9, 1.9) * 20) / 20; },
  draw(c, W, H, p, t, K) { const r = LABMATH.gd(p.x0, p.lr, p.n), X = x => 30 + (x + 2) / 4 * (W - 60), Y = y => H - 30 - (y + 0.6) / 4 * (H - 60), F = x => Math.min(3.4, LABMATH.gdF(x));
    c.strokeStyle = K.muted; c.lineWidth = 2.5; c.beginPath(); for (let i = 0; i <= 200; i++) { const x = -2 + 4 * i / 200; i ? c.lineTo(X(x), Y(F(x))) : c.moveTo(X(x), Y(F(x))); } c.stroke();
    c.strokeStyle = K.hot; c.lineWidth = 1.5; c.beginPath(); let pen = false; r.xs.forEach(x => { if (Math.abs(x) > 2) { pen = false; return; } pen ? c.lineTo(X(x), Y(F(x))) : c.moveTo(X(x), Y(F(x))); pen = true; }); c.stroke();
    r.xs.forEach((x, i) => { if (Math.abs(x) <= 2) dot(c, X(x), Y(F(x)), i === 0 ? 7 : i === r.xs.length - 1 ? 7 : 3, i === 0 ? K.blue : i === r.xs.length - 1 ? K.accent : K.hot); }); txt(c, "起点", X(p.x0), Y(F(p.x0)) - 12, K.blue, "center", 12);
    const xf = r.xs[r.xs.length - 1], slope = r.diverged ? NaN : LABMATH.gdDf(xf), moved = r.xs.length > 1 ? Math.abs(xf - r.xs[r.xs.length - 2]) : 1, rows = [["最后的位置", r.diverged ? "飞出去了" : xf.toFixed(3)], ["这里的高度", r.diverged ? "—" : LABMATH.gdF(xf).toFixed(3)], ["这里的坡度", r.diverged ? "—" : slope.toFixed(4)]];
    if (r.diverged) return out(rows, "bad", "发散：步子太大，每一步都跨过谷底落到对面更高的地方，越走越远，数值很快变成无穷大。训练神经网络时损失突然变成 NaN，多半就是学习率太大。");
    if (moved > 0.01 && Math.abs(slope) > 0.05) return out(rows, "warn", Math.abs(slope) > 0.5 && p.lr < 0.02 ? "还没走到底：步子太小，" + p.n + " 步不够。可以加大学习率，或多走些步。" : "在谷底两侧来回跳，停不下来：步子偏大。实际训练中会让学习率随时间逐渐减小。");
    return out(rows, xf > 0 ? "warn" : "ok", xf > 0 ? "停在了右边较浅的谷底。它不是全局最低点，但梯度下降只看脚下的坡度，走到这里就以为到底了。换个起点、加大步子，或者像真实训练那样加入随机性，才可能跳出去。" : "落进了左边更深的谷底，这是整条曲线的最低点。"); } });

LABS.push({ id: "neuron", name: "训练一个神经元", field: "机器学习与人工智能",
  about: "一个神经元能做的事，就是在平面上画一条直线，把两类点分开。先选要添加哪一类点，在图上点出数据，再按“训练”，看那条线怎样自己挪到合适的位置。然后摆一组它永远分不开的数据。",
  laws: ["逻辑回归与 sigmoid", "梯度与梯度下降", "全连接层的反向传播", "感知机与线性可分"],
  params: [["cls", "点一下添加的是", ["橙色的点", "蓝色的点"], 0], ["lr", "学习率", 0.01, 5, 0.01, 0.5, ""]],
  scenes: [["能分开的两团", { pts: "blobs" }], ["异或：一条线分不开", { pts: [[-2.5, -2.5, 0], [-2, -3, 0], [2.5, 2.5, 0], [3, 2, 0], [-2.5, 2.5, 1], [-3, 2, 1], [2.5, -2.5, 1], [2, -3, 1]] }], ["两类混在一起", { pts: [[-2, 1, 0], [-1, -1, 0], [0, 0.5, 0], [1, 1.5, 0], [0.5, -0.5, 0], [-1.5, -0.5, 1], [0, -1, 1], [1, 0, 1], [2, 1, 1], [-0.5, 1, 1]] }], ["一圈围住中间", { pts: [[0, 0, 0], [0.5, 0.3, 0], [-0.4, 0.2, 0], [0, -0.5, 0], [3, 0, 1], [-3, 0, 1], [0, 3, 1], [0, -3, 1], [2, 2, 1], [-2, -2, 1], [2, -2, 1], [-2, 2, 1]] }], ["清空，自己摆", { pts: [] }]],
  tasks: [["摆出两类各 4 个以上的点，训练到全部分对", p => p.pts.filter(q => q[2] === 0).length >= 4 && p.pts.filter(q => q[2] === 1).length >= 4 && p.steps > 0 && LABMATH.neuronScore(p.pts, p.w).acc === 1], ["摆出一组训练 500 步以上仍然分不对的数据", p => p.steps >= 500 && p.pts.length >= 4 && LABMATH.neuronScore(p.pts, p.w).acc < 1]],
  init(p) { this.fresh(p, "blobs"); },
  fresh(p, pts) { if (pts === "blobs" || !pts) { const r = LABMATH.rng(3); p.pts = []; for (let i = 0; i < 9; i++) { p.pts.push([-2 + (r() - 0.5) * 3, 1.5 + (r() - 0.5) * 3, 0]); p.pts.push([2 + (r() - 0.5) * 3, -1.5 + (r() - 0.5) * 3, 1]); } } else p.pts = pts.map(q => q.slice()); p.w = [0.3, 1, 0.2]; p.steps = 0; },
  applyScene(p, v) { this.fresh(p, v.pts); },
  actions: [["训练 1 步", function (p) { p.w = LABMATH.neuronTrain(p.pts, p.w, p.lr, 1); p.steps++; }], ["训练 100 步", function (p) { p.w = LABMATH.neuronTrain(p.pts, p.w, p.lr, 100); p.steps += 100; }], ["把线打乱重来", p => { p.w = [0.3, 1, 0.2]; p.steps = 0; }], ["清空所有点", p => { p.pts = []; p.steps = 0; }]],
  click(x, y, W, H, p) { const g = p._g; if (!g) return; const dx = -5 + (x - g.ox) / g.pw * 10, dy = 5 - (y - g.top) / g.ph * 10; if (Math.abs(dx) > 5 || Math.abs(dy) > 5) return; const i = p.pts.findIndex(q => Math.hypot((q[0] - dx) / 10 * g.pw, (q[1] - dy) / 10 * g.ph) < 14); if (i >= 0) p.pts.splice(i, 1); else if (p.pts.length < 200) p.pts.push([dx, dy, p.cls]); },
  draw(c, W, H, p, t, K) { const g = plot(c, K, W, H, { x: [-5, 5], y: [-5, 5], xl: "", yl: "" }); p._g = g; const [a, b, d] = p.w, s = LABMATH.neuronScore(p.pts, p.w);
    if (Math.abs(b) > 1e-9) g.curve(x => -(a * x + d) / b, K.accent, 3, 2); else if (Math.abs(a) > 1e-9) g.vline(-d / a, K.accent);
    p.pts.forEach(([x, y, cl]) => { const pr = 1 / (1 + Math.exp(-(a * x + b * y + d))), okk = (pr >= 0.5) === (cl === 1); g.dot(x, y, cl ? K.blue : K.hot, 6); if (!okk) { c.strokeStyle = K.bad; c.lineWidth = 2; c.beginPath(); c.arc(g.X(x), g.Y(y), 10, 0, 7); c.stroke(); } });
    if (!p.pts.length) txt(c, "先在上面选颜色，再在这里点出数据", g.ox + g.pw / 2, g.top + g.ph / 2, K.muted, "center", 14);
    const rows = [["分对了", p.pts.length ? Math.round(s.acc * p.pts.length) + " / " + p.pts.length + " 个" : "—"], ["损失（越小越好）", p.pts.length ? s.loss.toFixed(4) : "—"], ["已经训练", p.steps + " 步"], ["学到的三个数", p.w.map(v => v.toFixed(2)).join("，")]];
    if (!isFinite(s.loss) || p.w.some(v => !isFinite(v))) return out(rows, "bad", "数值爆掉了：学习率太大。按“把线打乱重来”，把学习率调小再试。");
    if (p.pts.length < 2 || new Set(p.pts.map(q => q[2])).size < 2) return out(rows, "warn", "要有两种颜色的点才谈得上“分开”。只有一类数据时，模型学到的就是“全猜这一类”，这在真实数据严重不平衡时是很常见的陷阱。");
    if (p.steps >= 200 && s.acc < 1) return out(rows, "warn", "训练了 " + p.steps + " 步，还有红圈标出的点分不对。如果怎么训练都这样，说明这些数据不能用一条直线分开。一个神经元的能力就到此为止；要解决它，需要把很多神经元叠成多层，这正是“深度”学习的由来。");
    return out(rows, s.acc === 1 && p.steps > 0 ? "ok" : "ok", p.steps === 0 ? "还没有训练，绿线是随便放的。按“训练”，它会一点点挪动：每一步都朝着让损失变小的方向改那三个数。" : s.acc === 1 ? "全部分对了。这三个数（两个权重、一个偏置）就是它“学到的知识”。大模型也是如此，只不过有上千亿个这样的数。" : "还在学。继续训练，或者调大学习率。"); } });

LABS.push({ id: "softmax", name: "大模型怎样选下一个词", field: "机器学习与人工智能",
  about: "语言模型每一步都会给所有候选的词打分，再把分数变成概率，然后按概率抽一个。“温度”控制它有多敢冒险：温度低，几乎总选分数最高的；温度高，冷门的词也常被选中。四个词的分数可以自己改。",
  laws: ["softmax", "温度采样", "香农信息熵", "softmax 加交叉熵的梯度"],
  params: [["T", "温度", 0.05, 5, 0.05, 1, ""], ["z0", "“晴”的分数", -5, 8, 0.1, 3, ""], ["z1", "“雨”的分数", -5, 8, 0.1, 2, ""], ["z2", "“雪”的分数", -5, 8, 0.1, 0.5, ""], ["z3", "“鱼”的分数", -5, 8, 0.1, -2, ""]],
  scenes: [["温度 1：照原样", { T: 1 }], ["温度很低：稳定但死板", { T: 0.1 }], ["温度很高：接近乱选", { T: 5 }], ["两个词势均力敌", { T: 1, z0: 2, z1: 2, z2: -1, z3: -3 }], ["模型非常确定", { T: 1, z0: 8, z1: 1, z2: 0, z3: -2 }]],
  tasks: [["让最可能的词的概率超过 99%", p => Math.max(...LABMATH.softmax([p.z0, p.z1, p.z2, p.z3], p.T)) > 0.99], ["不改分数，只调温度，让四个词的概率都落在 10% 到 40% 之间", p => p.z0 === 3 && p.z1 === 2 && p.z2 === 0.5 && p.z3 === -2 && LABMATH.softmax([3, 2, 0.5, -2], p.T).every(v => v > 0.1 && v < 0.4)], ["抽 20 个词，看看冷门的“鱼”有没有被抽中过（至少抽 3 轮）", p => (p.seed || 0) >= 3]],
  actions: [["按概率抽 20 个词", p => { p.seed = (p.seed || 0) + 1; }]],
  draw(c, W, H, p, t, K) { const words = ["晴", "雨", "雪", "鱼"], pr = LABMATH.softmax([p.z0, p.z1, p.z2, p.z3], p.T), bw = (W - 80) / 4, base = H - 60, top = 24, best = pr.indexOf(Math.max(...pr)); txt(c, "明天的天气是 ……", 20, 18, K.muted, "left", 13);
    pr.forEach((v, i) => { const x = 40 + i * bw, h = v * (base - top); box(c, x + bw * 0.18, base - h, bw * 0.64, Math.max(1, h), 6, i === best ? K.accent : K.blue); txt(c, words[i], x + bw / 2, base + 22, K.ink, "center", 18); txt(c, (v * 100).toFixed(v < 0.001 ? 3 : 1) + "%", x + bw / 2, base - h - 7, K.ink, "center", 13); });
    let sample = "还没有抽"; if (p.seed) { const r = LABMATH.rng(77 + p.seed), o = []; for (let i = 0; i < 20; i++) { let u = r(), k = 0; while (k < 3 && u > pr[k]) { u -= pr[k]; k++; } o.push(words[k]); } sample = o.join(" "); } txt(c, sample, W / 2, H - 10, K.hot, "center", W < 420 ? 12 : 15);
    const ent = -pr.reduce((s, v) => s + (v > 0 ? v * Math.log2(v) : 0), 0), rows = [["最可能的词", "“" + words[best] + "” " + (pr[best] * 100).toFixed(1) + "%"], ["不确定程度（熵）", ent.toFixed(2) + " 比特（最大 2）"], ["刚抽到的 20 个词", sample]];
    if (p.T < 0.2) return out(rows, "warn", "温度很低：几乎百分之百选分数最高的词。回答稳定、可重复，适合写代码、做计算；但写出来的东西千篇一律，而且一旦开头选错就会一路错下去。");
    if (p.T > 2.5) return out(rows, "warn", "温度很高：四个词的概率拉平了，连“明天的天气是鱼”也常被选中。写出来的东西出人意料，但也开始胡说。模型“一本正经地编造”与此有关。");
    return out(rows, "ok", "概率 = e^(分数 ÷ 温度)，再除以总和。分数只差 1，概率就差约 2.7 倍。注意模型不是“知道”答案，它只是在按概率接话。"); } });
