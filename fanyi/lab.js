/* Virtual lab, part 1 of 6: the calculations and the drawing helpers.
   The page is served with every lab*.js file joined in name order.
   LABMATH holds pure functions so that tests can check them against textbook values. */
const LABMATH = {
  G: 6.674e-11, g0: 9.80665, Rgas: 8.314462618,
  rad: d => d * Math.PI / 180,
  deg: r => r * 180 / Math.PI,
  rng(seed) { let a = seed >>> 0; return () => { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; },

  /* ---- mechanics ---- */
  projectile(v0, deg, g) { const a = this.rad(deg); return { R: v0 * v0 * Math.sin(2 * a) / g, H: (v0 * Math.sin(a)) ** 2 / (2 * g), T: 2 * v0 * Math.sin(a) / g }; },
  /* flight with quadratic air drag (acceleration = -k*|v|*v) from a launch height h0; midpoint steps that shrink when drag is strong.
     Points are [x, y, time]. */
  flight(v0, deg, g, k = 0, h0 = 0) {
    const a = this.rad(deg), vy0 = v0 * Math.sin(a), Tv = (vy0 + Math.sqrt(vy0 * vy0 + 2 * g * h0)) / g, base = Tv / 4000, all = [[0, h0, 0]]; let x = 0, y = h0, vx = v0 * Math.cos(a), vy = vy0, t = 0, H = h0;
    const acc = (vx, vy) => { const v = Math.hypot(vx, vy); return [-k * v * vx, -g - k * v * vy]; };
    for (let i = 0; i < 600000; i++) { const dt = Math.min(base, 0.02 / (k * Math.hypot(vx, vy) + 1e-12)), [ax, ay] = acc(vx, vy), mx = vx + ax * dt / 2, my = vy + ay * dt / 2, [bx, by] = acc(mx, my), nx = x + mx * dt, ny = y + my * dt;
      if (ny < 0) { const f = y / (y - ny); x += (nx - x) * f; t += dt * f; vx += bx * dt * f; vy += by * dt * f; y = 0; break; }
      x = nx; y = ny; vx += bx * dt; vy += by * dt; t += dt; H = Math.max(H, y); if (i % 8 === 7) all.push([x, y, t]); }
    all.push([x, 0, t]); const stride = Math.ceil(all.length / 500), pts = all.filter((q, i) => i % stride === 0 || i === all.length - 1); return { R: x, H, T: t, pts, vEnd: Math.hypot(vx, vy) }; },
  agm(a, b) { for (let i = 0; i < 40; i++) { const t = (a + b) / 2; b = Math.sqrt(a * b); a = t; } return a; },
  /* exact pendulum period for any amplitude, through the arithmetic-geometric mean */
  pendulum(L, g, deg) { const small = 2 * Math.PI * Math.sqrt(L / g); return { small, exact: small / this.agm(1, Math.cos(this.rad(deg) / 2)) }; },
  /* orbit around a unit mass (GM = 1) starting at r = 1 with speed k times the circular speed; velocity Verlet */
  orbit(k, dt = 0.002, maxT = 60) {
    let x = 1, y = 0, vx = 0, vy = k, t = 0; const pts = [[x, y]], E0 = k * k / 2 - 1; let rmin = 1, rmax = 1;
    const acc = (x, y) => { const r3 = Math.pow(x * x + y * y, 1.5); return [-x / r3, -y / r3]; };
    let [ax, ay] = acc(x, y); const a = 1 / (2 - k * k), period = a > 0 ? 2 * Math.PI * Math.pow(a, 1.5) : Infinity, end = Math.min(maxT, period);
    while (t < end) { vx += ax * dt / 2; vy += ay * dt / 2; x += vx * dt; y += vy * dt; [ax, ay] = acc(x, y); vx += ax * dt / 2; vy += ay * dt / 2; t += dt;
      const r = Math.hypot(x, y); rmin = Math.min(rmin, r); rmax = Math.max(rmax, r); if (pts.length < 4000 && Math.round(t / dt) % 10 === 0) pts.push([x, y]); if (r > 40) break; }
    const E = (vx * vx + vy * vy) / 2 - 1 / Math.hypot(x, y);
    return { pts, rmin, rmax, period, a, bound: k * k < 2, drift: Math.abs(E - E0) / Math.max(1e-9, Math.abs(E0)) }; },
  /* head-on collision with restitution e (1 = elastic, 0 = they stick together) */
  collide(m1, v1, m2, v2, e) { const M = m1 + m2, pm = m1 * v1 + m2 * v2; const u1 = (pm - m2 * e * (v1 - v2)) / M, u2 = (pm + m1 * e * (v1 - v2)) / M;
    return { u1, u2, p0: pm, p1: m1 * u1 + m2 * u2, k0: (m1 * v1 * v1 + m2 * v2 * v2) / 2, k1: (m1 * u1 * u1 + m2 * u2 * u2) / 2 }; },
  /* steady amplitude of a driven, damped oscillator relative to the static deflection; r = drive / natural frequency */
  resonance(r, zeta) { return 1 / Math.sqrt((1 - r * r) ** 2 + (2 * zeta * r) ** 2); },
  /* n equal stages; payload = frac of lift-off mass; each stage's empty shell = s of that stage */
  stages(isp, n, s, frac) { const lam = Math.pow(frac, 1 / n), ratio = 1 / (lam + s * (1 - lam)); return { dv: n * isp * this.g0 * Math.log(ratio), ratio, lam }; },
  /* a typical wing: lift coefficient grows about 0.11 per degree and collapses after the stall angle of 15 degrees */
  cl(aoa) { return aoa <= 15 ? Math.max(0, 0.11 * (aoa + 2)) : Math.max(0.3, 1.87 - 0.16 * (aoa - 15)); },
  lift(rho, v, S, cl) { return rho * v * v * S * cl / 2; },
  /* simply supported rectangular beam with a load at the middle */
  beam(F, L, b, h, E) { const I = b * h ** 3 / 12; return { I, defl: F * L ** 3 / (48 * E * I), stress: F * L * h / (8 * I) }; },
  gasP(n, T, V) { return n * this.Rgas * T / V; },
  body(M, R) { const g = this.G * M / (R * R); return { g, v1: Math.sqrt(this.G * M / R), v2: Math.sqrt(2 * this.G * M / R) }; },

  /* ---- electricity and electronics ---- */
  rc(U, R, C, t) { return U * (1 - Math.exp(-t / (R * C))); },
  /* two loads on a source with internal resistance r, in series (mode 0) or in parallel (mode 1) */
  circuit(U, R1, R2, mode, r) { const Rl = mode ? R1 * R2 / (R1 + R2) : R1 + R2, I = U / (Rl + r), Ut = I * Rl;
    const I1 = mode ? Ut / R1 : I, I2 = mode ? Ut / R2 : I; return { Rl, I, Ut, I1, I2, P1: I1 * I1 * R1, P2: I2 * I2 * R2, Pr: I * I * r }; },
  ledI(Us, Uf, R) { return Math.max(0, (Us - Uf) / R); },
  mosId(vgs, vds, vth, k) { const ov = vgs - vth; if (ov <= 0) return 0; return vds < ov ? k * (ov * vds - vds * vds / 2) : k / 2 * ov * ov; },
  alias(f, fs) { return Math.abs(f - fs * Math.round(f / fs)); },
  /* radius of the circle a charged particle follows in a magnetic field */
  gyro(m, q, v, B) { return { r: m * v / (q * B), T: 2 * Math.PI * m / (q * B) }; },

  /* ---- light, waves, modern physics ---- */
  lens(f, u) { const v = 1 / (1 / f - 1 / u); return { v, m: -v / u }; },
  fringe(lambdaNm, dMm, Lm) { return lambdaNm * 1e-9 * Lm / (dMm * 1e-3) * 1e3; },           /* spacing in mm */
  snell(n1, n2, deg) { const s = n1 / n2 * Math.sin(this.rad(deg)); return Math.abs(s) > 1 ? null : this.deg(Math.asin(s)); },
  critical(n1, n2) { return n1 > n2 ? this.deg(Math.asin(n2 / n1)) : null; },
  halfLife(N0, t, T) { return N0 * Math.pow(2, -t / T); },
  photon(nm) { return 1239.84 / nm; },                                                          /* energy in eV */
  gamma(beta) { return 1 / Math.sqrt(1 - beta * beta); },
  wavelengthColor(nm) { let r = 0, g = 0, b = 0; if (nm < 380) { r = 0.4; b = 0.6; } else if (nm < 440) { r = (440 - nm) / 60; b = 1; } else if (nm < 490) { g = (nm - 440) / 50; b = 1; } else if (nm < 510) { g = 1; b = (510 - nm) / 20; } else if (nm < 580) { r = (nm - 510) / 70; g = 1; } else if (nm < 645) { r = 1; g = (645 - nm) / 65; } else r = 1; return [r, g, b].map(v => Math.round(255 * Math.max(0, Math.min(1, v)))); },

  /* ---- chemistry ---- */
  /* strong acid (Ca mol/L, Va mL) titrated with strong base (Cb mol/L, Vb mL), including water's own ionisation */
  titration(Ca, Va, Cb, Vb) { const d = (Ca * Va - Cb * Vb) / (Va + Vb), h = (d + Math.sqrt(d * d + 4e-14)) / 2; return -Math.log10(h); },
  arrhenius(EaKJ, t1, t2) { return Math.exp(EaKJ * 1000 / this.Rgas * (1 / (t1 + 273.15) - 1 / (t2 + 273.15))); },
  /* atoms on each side of an equation; sides are lists of formulas given as {element: count} */
  atoms(side, coef) { const o = {}; side.forEach((f, i) => { for (const e in f) o[e] = (o[e] || 0) + f[e] * coef[i]; }); return o; },

  /* ---- mathematics ---- */
  quad(a, b, c) { const d = b * b - 4 * a * c, vx = -b / (2 * a); return { d, vx, vy: c - b * b / (4 * a), roots: d < 0 ? [] : d === 0 ? [vx] : [(-b - Math.sqrt(d)) / (2 * a), (-b + Math.sqrt(d)) / (2 * a)].sort((p, q) => p - q) }; },
  dice(n, throws, seed) { const r = this.rng(seed), counts = new Array(5 * n + 1).fill(0); let sum = 0; for (let i = 0; i < throws; i++) { let s = 0; for (let j = 0; j < n; j++) s += 1 + Math.floor(r() * 6); counts[s - n]++; sum += s; } return { counts, mean: sum / throws }; },
  fit(pts) { const n = pts.length; if (n < 2) return null; let sx = 0, sy = 0, sxx = 0, sxy = 0, syy = 0; for (const [x, y] of pts) { sx += x; sy += y; sxx += x * x; sxy += x * y; syy += y * y; }
    const den = n * sxx - sx * sx; if (Math.abs(den) < 1e-12) return null; const k = (n * sxy - sx * sy) / den, b = (sy - k * sx) / n, st = syy - sy * sy / n; let sr = 0; for (const [x, y] of pts) sr += (y - k * x - b) ** 2;
    return { k, b, r2: st > 1e-12 ? 1 - sr / st : 1 }; },

  /* ---- computing ---- */
  gate(kind, a, b) { return [a & b, a | b, a ^ 1, (a & b) ^ 1, (a | b) ^ 1, a ^ b][kind]; },
  fullAdder(a, b, c) { const x = a ^ b; return { s: x ^ c, c: (a & b) | (x & c) }; },
  add4(A, B) { let c = 0, sum = 0; const bits = []; for (let i = 0; i < 4; i++) { const r = this.fullAdder((A >> i) & 1, (B >> i) & 1, c); bits.push({ a: (A >> i) & 1, b: (B >> i) & 1, cin: c, s: r.s, cout: r.c }); sum |= r.s << i; c = r.c; } return { sum, carry: c, bits }; },
  /* a tiny accumulator computer: memory cells hold either an instruction [op, address] or a number */
  CPU_OPS: ["取数", "加", "减", "存数", "非零跳转", "停机"],
  cpuPrograms: [
    { name: "3 + 4", mem: { 0: [0, 11], 1: [1, 12], 2: [3, 13], 3: [5, 0], 11: 3, 12: 4, 13: 0 }, result: 13 },
    { name: "5 × 3（用循环相加）", mem: { 0: [0, 13], 1: [1, 11], 2: [3, 13], 3: [0, 12], 4: [2, 14], 5: [3, 12], 6: [4, 0], 7: [5, 0], 11: 5, 12: 3, 13: 0, 14: 1 }, result: 13 },
    { name: "从 3 倒数到 0", mem: { 0: [0, 11], 1: [2, 12], 2: [3, 11], 3: [4, 0], 4: [5, 0], 11: 3, 12: 1 }, result: 11 },
    { name: "出错：忘了写停机", mem: { 0: [0, 11], 1: [1, 12], 2: [3, 13], 11: 3, 12: 4, 13: 0 }, result: 13 },
  ],
  cpuNew(i) { const mem = new Array(16).fill(0), src = this.cpuPrograms[i].mem; for (const k in src) mem[k] = Array.isArray(src[k]) ? src[k].slice() : src[k]; return { mem, pc: 0, acc: 0, halted: false, crashed: "", steps: 0, last: "还没有开始。按“走一步”。" }; },
  cpuStep(s) { if (s.halted || s.crashed) return s; const ins = s.mem[s.pc], at = s.pc;
    if (!Array.isArray(ins)) { s.crashed = "第 " + at + " 格里是数据 " + ins + "，不是指令。计算机分不清程序和数据，把数据当指令执行就出错了。"; s.last = s.crashed; return s; }
    const [op, ad] = ins, val = s.mem[ad]; s.steps++; s.pc = (at + 1) % 16;
    if (op <= 2 && Array.isArray(val)) { s.crashed = "第 " + ad + " 格里是指令，不能当作数来运算。"; s.last = s.crashed; return s; }
    if (op === 0) { s.acc = val; s.last = "从第 " + ad + " 格取出 " + val + " 放进累加器。"; }
    else if (op === 1) { s.acc = (s.acc + val) & 255; s.last = "把第 " + ad + " 格的 " + val + " 加到累加器，得 " + s.acc + "。"; }
    else if (op === 2) { s.acc = (s.acc - val) & 255; s.last = "从累加器减去第 " + ad + " 格的 " + val + "，得 " + s.acc + "。"; }
    else if (op === 3) { s.mem[ad] = s.acc; s.last = "把累加器里的 " + s.acc + " 存进第 " + ad + " 格。"; }
    else if (op === 4) { if (s.acc !== 0) { s.pc = ad; s.last = "累加器是 " + s.acc + "，不是 0，所以跳回第 " + ad + " 格继续。"; } else s.last = "累加器是 0，不跳转，接着往下走。"; }
    else { s.halted = true; s.pc = at; s.last = "停机。程序结束。"; }
    return s; },
  /* snapshots of an array being sorted; kind 0 bubble, 1 insertion, 2 quick */
  sortTrace(n, kind, seed) { const r = this.rng(seed), a = Array.from({ length: n }, (_, i) => i + 1); for (let i = n - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; }
    const frames = [a.slice()]; let cmp = 0, swaps = 0; const sw = (i, j) => { [a[i], a[j]] = [a[j], a[i]]; swaps++; frames.push(a.slice()); };
    if (kind === 0) { for (let i = 0; i < n - 1; i++) for (let j = 0; j < n - 1 - i; j++) { cmp++; if (a[j] > a[j + 1]) sw(j, j + 1); } }
    else if (kind === 1) { for (let i = 1; i < n; i++) for (let j = i; j > 0; j--) { cmp++; if (a[j - 1] > a[j]) sw(j - 1, j); else break; } }
    else { const q = (lo, hi) => { if (lo >= hi) return; const pv = a[hi]; let i = lo; for (let j = lo; j < hi; j++) { cmp++; if (a[j] < pv) { if (i !== j) sw(i, j); i++; } } if (i !== hi) sw(i, hi); q(lo, i - 1); q(i + 1, hi); }; q(0, n - 1); }
    return { frames, cmp, swaps, sorted: a.every((v, i) => v === i + 1) }; },
  amdahl(p, n) { return 1 / ((1 - p) + p / n); },

  /* ---- machine learning ---- */
  gdF: x => (x * x - 1) ** 2 + 0.3 * x, gdDf: x => 4 * x * (x * x - 1) + 0.3,
  gd(x0, lr, n = 40) { const xs = [x0]; let x = x0; for (let i = 0; i < n; i++) { x -= lr * this.gdDf(x); if (!isFinite(x) || Math.abs(x) > 50) { xs.push(x); return { xs, diverged: true }; } xs.push(x); } return { xs, diverged: false }; },
  /* one neuron (logistic regression) trained by gradient descent; points are [x, y, label] */
  neuronTrain(pts, w, lr, iters) { const [a, b, c] = w; let w0 = a, w1 = b, w2 = c; for (let it = 0; it < iters; it++) { let g0 = 0, g1 = 0, g2 = 0; for (const [x, y, t] of pts) { const e = 1 / (1 + Math.exp(-(w0 * x + w1 * y + w2))) - t; g0 += e * x; g1 += e * y; g2 += e; } const n = pts.length || 1; w0 -= lr * g0 / n; w1 -= lr * g1 / n; w2 -= lr * g2 / n; } return [w0, w1, w2]; },
  neuronScore(pts, w) { let ok = 0, loss = 0; for (const [x, y, t] of pts) { const p = 1 / (1 + Math.exp(-(w[0] * x + w[1] * y + w[2]))); if ((p >= 0.5) === (t === 1)) ok++; loss -= Math.log(Math.max(1e-12, t ? p : 1 - p)); } return { acc: pts.length ? ok / pts.length : 0, loss: pts.length ? loss / pts.length : 0 }; },
  softmax(z, T) { const m = Math.max(...z), e = z.map(v => Math.exp((v - m) / T)), s = e.reduce((p, q) => p + q, 0); return e.map(v => v / s); },

  /* ---- control, machines, products ---- */
  /* position control of a mass with friction and a constant load: y'' = u - y' - dist; PID on the error to a target of 1; the actuator can saturate */
  pid(kp, ki, kd, T = 10, dt = 0.002, umax = Infinity, dist = 0) {
    let y = 0, v = 0, integ = 0, prev = 1, peak = 0, sat = false; const ys = [];
    for (let t = 0; t < T; t += dt) { const e = 1 - y; integ += e * dt; let u = kp * e + ki * integ + kd * (e - prev) / dt; prev = e; if (Math.abs(u) > umax) { u = Math.sign(u) * umax; sat = true; } v += (u - v - dist) * dt; y += v * dt;
      if (!isFinite(y) || Math.abs(y) > 1e6) return { ys, overshoot: Infinity, settle: Infinity, error: Infinity, unstable: true, sat }; peak = Math.max(peak, y); if (ys.length < T / dt / 10 + 1 && Math.round(t / dt) % 10 === 0) ys.push(y); }
    let settle = T; for (let i = ys.length - 1; i >= 0; i--) { if (Math.abs(ys[i] - 1) > 0.02) { settle = (i + 1) * dt * 10; break; } if (i === 0) settle = 0; }
    const tail = ys.slice(-100), swing = Math.max(...tail) - Math.min(...tail);
    return { ys, overshoot: Math.max(0, (peak - 1) * 100), settle, error: Math.abs(1 - y), unstable: swing > 0.5, sat }; },
  fk(l1, l2, d1, d2) { const a = this.rad(d1), b = this.rad(d1 + d2); return { ex: l1 * Math.cos(a), ey: l1 * Math.sin(a), x: l1 * Math.cos(a) + l2 * Math.cos(b), y: l1 * Math.sin(a) + l2 * Math.sin(b) }; },
  ik(l1, l2, x, y) { const c = (x * x + y * y - l1 * l1 - l2 * l2) / (2 * l1 * l2); if (c < -1 || c > 1) return null; const t2 = Math.acos(c);
    return { t1: (Math.atan2(y, x) - Math.atan2(l2 * Math.sin(t2), l1 + l2 * Math.cos(t2))) * 180 / Math.PI, t2: t2 * 180 / Math.PI }; },
  /* power to hold a steady speed: rolling resistance + air drag + climbing; slope in percent */
  drive(m, v, cda, crr, slope) { const th = Math.atan(slope / 100), roll = m * 9.81 * crr * Math.cos(th), air = 1.225 * cda * v * v / 2, climb = m * 9.81 * Math.sin(th); return { roll, air, climb, P: (roll + air + climb) * v }; },
  pack(S, P, cellV = 3.6, cellAh = 5, cellG = 70, cellMohm = 20) { return { U: S * cellV, Ah: P * cellAh, kWh: S * P * cellV * cellAh / 1000, kg: S * P * cellG / 1000, r: S * cellMohm / P / 1000, cells: S * P }; },
  solar(area, eff, sunDeg, tiltDeg) { const c = Math.sin(this.rad(sunDeg + tiltDeg)); return sunDeg <= 0 ? 0 : 1000 * area * eff * Math.max(0, c); },

  /* ---- life, body, money ---- */
  /* amount of a medicine in the body with a dose every tau hours and a half-life of T hours */
  drug(dose, T, tau, t) { let s = 0; for (let k = 0; k * tau <= t; k++) s += dose * Math.pow(2, -(t - k * tau) / T); return s; },
  logistic(N0, r, K, t) { return K / (1 + (K / N0 - 1) * Math.exp(-r * t)); },
  fv(P, monthly, rate, years) { const i = rate / 12, n = years * 12, f = Math.pow(1 + i, n); return i === 0 ? P + monthly * n : P * f + monthly * (f - 1) / i; },
  /* torque at the elbow when holding a load in the hand; forearm 0.33 m long, 1.5 kg; biceps lever arm 4 cm */
  elbow(load, deg, assist) { const tq = 9.81 * Math.cos(this.rad(deg)) * (load * 0.33 + 1.5 * 0.15); return { tq, human: tq * (1 - assist), motor: tq * assist, muscle: Math.abs(tq) * (1 - assist) / 0.04 }; },
  heart(age, rest, x) { const max = 220 - age; return (max - rest) * x + rest; },
};

const LABS = [];

/* ---------- drawing helpers shared by the experiments ---------- */
function num(v) { if (!isFinite(v)) return "∞"; const a = Math.abs(v); return a >= 1e5 || (a !== 0 && a < 1e-3) ? v.toExponential(1) : String(+v.toPrecision(3)); }
function fmtT(s) { return s >= 1 ? s.toFixed(2) + " s" : (s * 1000).toFixed(1) + " ms"; }
/* readings with a status line: level is "ok", "warn" or "bad" */
function out(rows, level, text) { rows.note = [level || "ok", text || ""]; return rows; }
function clampv(v, lo, hi) { return Math.max(lo, Math.min(hi, v)); }
function dot(c, x, y, r, col) { c.fillStyle = col; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); }
function seg(c, x1, y1, x2, y2, col, w, dash) { c.save(); c.strokeStyle = col; c.lineWidth = w || 1; if (dash) c.setLineDash(dash); c.beginPath(); c.moveTo(x1, y1); c.lineTo(x2, y2); c.stroke(); c.restore(); }
function txt(c, s, x, y, col, align, size) { c.save(); c.fillStyle = col; c.textAlign = align || "left"; if (size) c.font = (size > 14 ? "600 " : "") + size + "px system-ui,sans-serif"; c.fillText(s, x, y); c.restore(); }
function box(c, x, y, w, h, r, fill, stroke) { c.beginPath(); c.roundRect(x, y, w, h, r); if (fill) { c.fillStyle = fill; c.fill(); } if (stroke) { c.strokeStyle = stroke; c.lineWidth = 1.5; c.stroke(); } }
function arrow(c, col, x1, y1, x2, y2, w) { const a = Math.atan2(y2 - y1, x2 - x1), n = 9; seg(c, x1, y1, x2, y2, col, w || 3); c.fillStyle = col; c.beginPath(); c.moveTo(x2, y2); c.lineTo(x2 - n * Math.cos(a - 0.45), y2 - n * Math.sin(a - 0.45)); c.lineTo(x2 - n * Math.cos(a + 0.45), y2 - n * Math.sin(a + 0.45)); c.fill(); }
/* a region of the picture that reacts to a tap */
function hit(p, x, y, w, h, fn) { (p._hit || (p._hit = [])).push({ x, y, w, h, fn }); }
/* a button drawn in the picture */
function key(c, K, p, x, y, w, h, label, on, fn, col) { box(c, x, y, w, h, Math.min(10, h / 3), on ? (col || K.accent) : K.soft, on ? null : K.line); txt(c, label, x + w / 2, y + h / 2 + 5, on ? "#fff" : K.ink, "center", Math.min(16, h * 0.5)); if (fn) hit(p, x, y, w, h, fn); }
/* axes with a grid; returns functions that map values to the picture */
function plot(c, K, W, H, o) {
  const ox = 50, top = 14, oy = H - 34, pw = W - ox - 16, ph = oy - top, [x0, x1] = o.x, [y0, y1] = o.y;
  const X = x => ox + (x - x0) / (x1 - x0) * pw, Y = y => oy - (clampv(y, y0 - (y1 - y0), y1 + (y1 - y0)) - y0) / (y1 - y0) * ph;
  c.save(); c.lineWidth = 1; c.font = "12px system-ui,sans-serif";
  for (let i = 0; i <= 4; i++) { const xv = x0 + (x1 - x0) * i / 4, yv = y0 + (y1 - y0) * i / 4; c.strokeStyle = K.line; c.beginPath(); c.moveTo(X(xv), oy); c.lineTo(X(xv), top); c.moveTo(ox, Y(yv)); c.lineTo(ox + pw, Y(yv)); c.stroke();
    c.fillStyle = K.muted; c.textAlign = "center"; c.fillText(num(xv), X(xv), oy + 15); c.textAlign = "right"; c.fillText(num(yv), ox - 6, Y(yv) + 4); }
  c.textAlign = "right"; c.fillText(o.xl || "", ox + pw, oy + 30); c.textAlign = "left"; c.fillText(o.yl || "", ox + 6, top + 12); c.restore();
  const clip = f => { c.save(); c.beginPath(); c.rect(ox, top, pw, ph); c.clip(); f(); c.restore(); };
  return { X, Y, ox, oy, pw, ph, top,
    curve(f, col, w, n) { n = n || 240; clip(() => { c.strokeStyle = col; c.lineWidth = w || 2.5; c.beginPath(); let pen = false; for (let i = 0; i <= n; i++) { const x = x0 + (x1 - x0) * i / n, y = f(x); if (!isFinite(y)) { pen = false; continue; } pen ? c.lineTo(X(x), Y(y)) : c.moveTo(X(x), Y(y)); pen = true; } c.stroke(); }); },
    path(pts, col, w) { clip(() => { c.strokeStyle = col; c.lineWidth = w || 2.5; c.beginPath(); pts.forEach(([x, y], i) => i ? c.lineTo(X(x), Y(y)) : c.moveTo(X(x), Y(y))); c.stroke(); }); },
    dot(x, y, col, r) { dot(c, X(x), Y(y), r || 5, col); },
    vline(x, col, label) { seg(c, X(x), oy, X(x), top, col, 1.5, [5, 4]); if (label) txt(c, label, clampv(X(x) + 5, ox, ox + pw - 40), top + 26, col, "left", 12); },
    hline(y, col, label) { seg(c, ox, Y(y), ox + pw, Y(y), col, 1.5, [5, 4]); if (label) txt(c, label, ox + pw - 4, Y(y) - 5, col, "right", 12); } };
}
