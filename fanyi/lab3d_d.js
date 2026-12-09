/* Virtual lab in three dimensions, part d: the "design a whole machine" experiments of lab_5.js — an electric car at
   its charger, a phone opened up, a desktop computer behind its glass side, a two-stage rocket flying its path, an
   airliner over its runway, a walking leg exoskeleton, a robot being pushed, a 3D printer laying layers, an off-grid
   solar home through a week, a chip lifted off its wafer, a charging lithium cell and a language model in graphics memory.
   Each one is drawn as the real thing (a see-through car body over its battery and motors, a teardown, a macro shot
   under a nozzle, an architect's model of a house…) and built from the experiment's own values with the same LABMATH
   formulas as the flat drawing: its parts grow and shrink with the choices (battery size, panel count, layer height…),
   and the part that makes the design fail shows the real fault (a curled print, a swollen cell, a spill) or turns red.
   Heavy calculations are kept in a small cache here, never written into the experiment's values. */
/* copies of the whole-machine formulas from lab_5.js (LABMATH.ev … llm), for the glasses page, which loads only lab.js and the
   lab3d files; when lab_5.js is loaded its own LABMATH versions are used instead (L3d_lm), so the numbers are the same */
const L3d_M = {
  /* electric car: battery kWh, motor kW, mass without battery kg, drag area m2, charger kW, all-wheel drive */
  ev(bat, motor, body, cda, charger, awd) {
    const mBat = bat * 1000 / 170, m = body + mBat + 80, g = 9.81, aT = (awd ? 0.95 : 0.55) * g, P = motor * 1000 * 0.92, res = v => m * g * 0.01 + 1.225 * cda * v * v / 2, dt = 0.01, curve = [[0, 0]];
    let v = 0, t = 0, grip = 0; while (v < 27.78 && t < 60) { const lim = m * aT, F = v > 0.5 ? Math.min(P / v, lim) : lim; if (F === lim) grip += dt; const a = (F - res(v)) / m; if (a <= 0.001) { t = Infinity; break; } v += a * dt; t += dt; if (Math.round(t / dt) % 10 === 0) curve.push([t, v * 3.6]); }
    let lo = 0, hi = 200; for (let i = 0; i < 50; i++) { const mid = (lo + hi) / 2; if (res(mid) * mid < P) lo = mid; else hi = mid; }
    const cons = kmh => (res(kmh / 3.6) * kmh / 3.6 / 0.9 + 800) / 1000 / kmh * 100, cMax = 3 * bat, pc = Math.min(charger, cMax);
    return { m, mBat, t100: t, grip: isFinite(t) ? grip / t : 0, top: lo * 3.6, c120: cons(120), r120: bat * 0.9 / cons(120) * 100, r50: bat * 0.9 / cons(50) * 100, tCharge: 0.7 * bat / (pc * 0.8) * 60, pc, cLimited: charger > cMax, curve }; },
  /* quadcopter: masses in grams, battery cells in series and mAh, propeller diameter in inches, maximum thrust per motor in grams */
  drone(frame, S, mah, inch, tmax, payload) { const wh = S * 3.7 * mah / 1000, mBat = wh / 180 * 1000, m = frame + mBat + payload, T = m / 1000 * 9.81 / 4, A = Math.PI * (inch * 0.0254 / 2) ** 2;
    const hoverW = 4 * Math.pow(T, 1.5) / Math.sqrt(2 * 1.225 * A) / 0.38 + 5, twr = 4 * tmax / m, iHover = hoverW / (S * 3.7), iMax = iHover * Math.pow(Math.max(twr, 1), 1.5);
    return { m, mBat, wh, twr, hoverW, minutes: wh * 0.8 / hoverW * 60, throttle: 1 / twr, iHover, iMax, cRate: iMax / (mah / 1000), disk: m / 1000 * 9.81 / (4 * A) }; },
  /* phone: battery mAh, screen inches, vertical pixel count, nits, refresh Hz, chip full-load watts, thickness mm, charger watts */
  phone(mah, inch, px, nits, hz, socW, thick, chargerW) { const w = inch * 25.4 * 9 / Math.sqrt(481), h = inch * 25.4 * 20 / Math.sqrt(481), area = w * h / 100, wh = mah * 3.87 / 1000;
    const screen = area * nits * 2.8e-5 + (hz - 60) / 60 * 0.15 + (px - 2400) / 800 * 0.2 + 0.1, R = 1 / (12 * 2 * area / 1e4), video = screen + 1.1, game = screen + 0.55 * socW + 0.5, vol = area * thick / 10, batVol = wh / 0.73;
    return { area, wh, screen, video, game, hVideo: wh / video, hGame: wh / game, tGame: 25 + game * R, sustain: 20 / R, mass: vol * 2.3, share: batVol / vol, ppi: Math.hypot(px, px * 9 / 20) / inch, chargeMin: wh / (chargerW * 0.85) * 60 * 1.35, cRate: chargerW / wh }; },
  PC_CPU: [[65, 100], [125, 160], [253, 220]], PC_GPU: [[0, 5, 0], [200, 100, 12], [320, 170, 16], [450, 250, 24]], PC_COOL: [0.45, 0.22, 0.12], PC_LOAD: [[0.15, 0.05, 8], [0.6, 1, 16], [1, 0.8, 32], [0.4, 1, 32]],
  /* desktop computer: indices into the tables above, memory GB, power supply W, resolution 0..2, task 0..3 */
  pc(cpu, gpu, ram, psu, cooler, res, task) { const [cw, cs] = this.PC_CPU[cpu], [gw, gs, vram] = this.PC_GPU[gpu], [cl, gl, need] = this.PC_LOAD[task], cpuP = cw * cl, power = cpuP + gw * gl + 60, peak = cw + gw + 60, temp = 30 + cpuP * this.PC_COOL[cooler];
    const hold = temp > 95 ? (95 - 30) / this.PC_COOL[cooler] / cpuP : 1, cpuFps = cs * 1.4 * hold, gpuFps = gs * [1.6, 1, 0.5][res];
    return { power, peak, temp: Math.min(temp, 95), raw: temp, hold, cpuFps, gpuFps, fps: Math.min(cpuFps, gpuFps), need, vram, model: vram ? vram * 0.8 / 0.6 : 0, yearCost: power * 4 * 365 / 1000 * 0.6, render: cs * cl * hold }; },
  /* two-stage launch from the ground to orbit, liftoff mass = 1; pitch goes from vertical to horizontal over `turn` seconds */
  launch(twr, isp1, isp2, frac, split, turn) { const g0 = 9.80665, R = 6371000, mu = 3.986e14, s = 0.07, m1 = 1 - frac - split, out = { pts: [[0, 0]], maxq: 0, maxg: 0, events: [], fail: "" };
    if (m1 <= 0.05) { out.fail = "mass"; return out; } if (twr <= 1) { out.fail = "twr"; return out; }
    const F1 = twr * g0, md1 = F1 / (isp1 * g0), t1 = m1 * (1 - s) / md1, F2 = 0.9 * g0 * (split + frac), md2 = F2 / (isp2 * g0), t2 = split * (1 - s) / md2, dt = 0.1; let m = 1, h = 0, x = 0, vx = 0, vy = 0, sep = false, n = 0;
    for (let t = 0; t < t1 + 3 + t2; t += dt, n++) { if (!sep && t >= t1) { sep = true; m = split + frac; out.events.push([x / 1000, h / 1000, "一级分离"]); }
      const F = t < t1 ? F1 : t >= t1 + 3 ? F2 : 0, th = Math.PI / 2 * clampv((t - 10) / turn, 0, 1), r = R + h, v = Math.hypot(vx, vy), q = 1.225 * Math.exp(-h / 8000) * v * v / 2, dk = 6e-6 * q / m / Math.max(v, 1e-6);
      const ax = F * Math.sin(th) / m - dk * vx - vx * vy / r, ay = F * Math.cos(th) / m - dk * vy - mu / (r * r) + vx * vx / r; vx += ax * dt; vy += ay * dt; h += vy * dt; x += vx * dt * R / r; if (F) m -= (t < t1 ? md1 : md2) * dt;
      out.maxq = Math.max(out.maxq, q); if (F) out.maxg = Math.max(out.maxg, F / m / g0); if (n % 20 === 0) out.pts.push([x / 1000, h / 1000]); if (h < 0) { out.fail = "crash"; break; } }
    out.pts.push([x / 1000, Math.max(0, h / 1000)]); out.h = h / 1000; out.v = Math.hypot(vx, vy); out.vx = vx; out.vy = vy; out.dvIdeal = isp1 * g0 * Math.log(1 / (1 - m1 * (1 - s))) + isp2 * g0 * Math.log((split + frac) / (split * s + frac));
    if (out.fail) return out; const r = R + h, eps = (vx * vx + vy * vy) / 2 - mu / r, hh = r * vx; if (eps >= 0) { out.escape = true; return out; }
    const a = -mu / (2 * eps), e = Math.sqrt(Math.max(0, 1 + 2 * eps * hh * hh / (mu * mu))); out.rp = (a * (1 - e) - R) / 1000; out.ra = (a * (1 + e) - R) / 1000; out.orbit = out.rp >= 120; return out; },
  /* a satellite on a circular orbit: altitude km, load W, panel m2, battery Wh, mass kg */
  satellite(h, power, panel, bat, mass) { const R = 6371, mu = 398600.4, r = R + h, T = 2 * Math.PI * Math.sqrt(r ** 3 / mu), ecl = Math.asin(R / r) / Math.PI, sun = panel * 1361 * 0.3 * 0.85, avg = sun * (1 - ecl), eEcl = power * ecl * T / 3600;
    const tab = [[160, 0], [200, 0.6], [300, 1.6], [400, 2.5], [500, 3.4], [600, 4], [800, 4.9], [1000, 5.6], [2000, 7.5]]; let lg = 7.5; for (let i = 1; i < tab.length; i++) if (h <= tab[i][0]) { const [h0, a0] = tab[i - 1], [h1, a1] = tab[i]; lg = a0 + (a1 - a0) * Math.max(0, h - h0) / (h1 - h0); break; }
    const lam = Math.acos(R / r); return { T, v: Math.sqrt(mu / r), ecl, sun, avg, need: power / 0.9, eEcl, dod: bat > 0 ? eEcl / bat : Infinity, days: Math.pow(10, lg) * (mass / (2.2 * (0.5 + panel * 0.3))) / 100, delay: h / 299.792, cover: R * lam, geo: Math.abs(T - 86164) < 600 }; },
  /* jet aircraft: mass t, wing m2, aspect ratio, total thrust kN, fuel fraction, cruise altitude km, maximum lift coefficient with flaps */
  aircraft(mt, S, AR, thrust, fuel, hkm, clmax) { const W = mt * 1000 * 9.81, T = thrust * 1000, k = 1 / (Math.PI * 0.8 * AR), cd0 = 0.022, rho = 1.225 * Math.exp(-hkm / 8.5), ld = 1 / (2 * Math.sqrt(cd0 * k));
    const vs = Math.sqrt(2 * W / (1.225 * S * clmax)), tEff = T * 0.9 - 0.04 * W, roll = tEff > 0 ? 1.44 * W * W / (9.81 * 1.225 * S * clmax * tEff) : Infinity, vc = Math.sqrt(2 * W / (rho * S)) * Math.pow(k / cd0, 0.25), a = 340 - 4.1 * Math.min(hkm, 11);
    const drag = W / ld, tAlt = T * Math.pow(rho / 1.225, 0.7); return { vs, roll, ld, vc, mach: vc / a, drag, tAlt, range: vc / (9.81 * 1.6e-5) * ld * Math.log(1 / (1 - fuel)) / 1000, climb: (T - W / ld) * vs * 1.3 / W, k, cd0, rho, W }; },
  /* leg exoskeleton: carried load, body mass, share of joint torque taken over, motor rated torque N·m, gear ratio, battery Wh, own mass, walking speed km/h */
  exosuit(load, body, assist, tq, ratio, bat, suit, kmh) { const v = kmh / 3.6, M = body + load + suit, need = 0.6 * M * Math.pow(kmh / 5, 0.6), want = assist * need, can = tq * ratio * 0.85 * 2.5, wNeed = 4 * kmh / 5, wCan = 628 / ratio;
    const ok = Math.min(1, can / Math.max(want, 1e-9)) * (wCan >= wNeed ? 1 : Math.max(0, wCan / wNeed) ** 2), met0 = 3.3 * (body + load) * v, drag = wCan >= wNeed ? 0 : 0.25 * (1 - wCan / wNeed), met = 3.3 * M * v * (1 - 0.6 * assist * ok + drag), elec = assist * ok * 0.25 * 3.3 * M * v / 0.6 + 15;
    return { need, want, can, wNeed, wCan, ok, met0, met, saving: 1 - met / met0, elec, hours: bat / elec, M }; },
  /* a standing robot pushed from behind, as an inverted pendulum whose foot can shift the point of support */
  pushed(L, m, foot, push, step) { const w = Math.sqrt(9.81 / L), v0 = push / m, dt = 0.005, trace = [], reach = 0.6 * L; let x = 0, v = v0, base = 0, steps = 0, fell = false, timer = -1;
    for (let t = 0; t < 4; t += dt) { const rel = x - base, cp = rel + v / w; if (step && timer < 0 && Math.abs(cp) > foot / 2 && steps < 4) timer = 0.3;
      if (timer >= 0) { timer -= dt; if (timer < 0) { base += clampv(x + v / w - base, -reach, reach); steps++; } }
      const p = clampv(1.3 * (x - base + v / w), -foot / 2, foot / 2); v += w * w * (x - base - p) * dt; x += v * dt; if (Math.round(t / dt) % 4 === 0) trace.push([x, base]);
      if (Math.abs(x - base) > 0.65 * L) { fell = true; break; } }
    return { v0, cp0: v0 / w, limit: foot / 2 * w * m, fell, steps, trace, settled: Math.abs(v) < 0.05 }; },
  PRINT_MAT: [["PLA", 190, 220, 45, 65, 500], ["PETG", 230, 250, 70, 85, 300], ["ABS", 230, 260, 95, 110, 300], ["TPU", 210, 230, 40, 60, 40]], PRINT_FLOW: [4, 12, 20, 28],
  printer(noz, layer, speed, temp, mat, vol) { const d = [0.2, 0.4, 0.6, 0.8][noz], M = this.PRINT_MAT[mat], flow = 1.2 * d * layer * speed, limit = this.PRINT_FLOW[noz] * clampv(1 + (temp - (M[1] + M[2]) / 2) / 150, 0.6, 1.3); return { d, flow, limit, hours: vol * 1000 / flow / 3600 * 1.25 }; },
  /* a week of an off-grid home: panels kW, battery kWh, daily use kWh, peak sun hours, cloudy days in a row */
  solarWeek(pv, bat, load, psh, cloudy) { const shape = [], lw = [2, 2, 2, 2, 2, 2, 5, 6, 4, 3, 3, 4, 5, 4, 3, 3, 4, 6, 8, 9, 8, 6, 4, 3], ls = lw.reduce((a, b) => a + b, 0); let ss = 0; for (let h = 0; h < 24; h++) { const s = h >= 6 && h <= 18 ? Math.sin(Math.PI * (h - 6) / 12) : 0; shape.push(s); ss += s; }
    let soc = bat * 0.5, unmet = 0, dark = 0, wasted = 0, made = 0, minSoc = soc; const hours = [];
    for (let d = 0; d < 7; d++) { const wx = d >= 2 && d < 2 + cloudy ? 0.2 : 1; for (let h = 0; h < 24; h++) { const g = pv * psh * 0.8 * wx * shape[h] / ss, u = load * lw[h] / ls, net = g - u; made += g;
        if (net >= 0) { const c = Math.min(net * 0.95, bat - soc); soc += c; wasted += net - c / 0.95; } else { const can = Math.max(0, soc - 0.1 * bat) * 0.95, use = Math.min(-net, can); soc -= use / 0.95; if (-net - use > 1e-6) { unmet += -net - use; dark++; } }
        minSoc = Math.min(minSoc, soc); hours.push([g, u, bat > 0 ? soc / bat : 0]); } }
    return { hours, unmet, dark, wasted, made, minSoc: bat > 0 ? minSoc / bat : 0, self: 1 - unmet / (load * 7) }; },
  CHIP_NODE: [["28 nm", 15, 0.08, 3.6, 3000], ["7 nm", 95, 0.035, 4.6, 9500], ["5 nm", 140, 0.028, 5, 17000], ["3 nm", 200, 0.022, 5.4, 20000], ["2 nm", 300, 0.018, 5.8, 30000]], CHIP_COOL: [5, 45, 150, 300, 700],
  /* a chip: process index, die area mm2, clock GHz, supply V, share of transistors switching each cycle, defects per cm2 */
  chip(node, area, ghz, vdd, act, D) { const N = this.CHIP_NODE[node], tr = N[1] * 1e6 * area, dyn = act * tr * N[2] * 1e-15 * vdd * vdd * ghz * 1e9, leak = tr * 1e-10 * vdd / 0.8, P = dyn + leak, fmax = vdd > 0.3 ? N[3] * Math.pow(vdd - 0.3, 1.3) / vdd / Math.pow(0.7, 1.3) : 0;
    const Y = Math.exp(-D * area / 100), dies = Math.max(0, Math.floor(Math.PI * 150 * 150 / area - Math.PI * 300 / Math.sqrt(2 * area))); return { tr, dyn, leak, P, density: P / (area / 100), fmax, Y, dies, good: dies * Y, cost: dies * Y >= 1 ? N[4] / (dies * Y) : Infinity }; },
  /* charging a lithium-ion cell: constant current, then constant voltage */
  charge(cap, C, temp, vmax, soc0) { const cv = clampv(85 - 10 * C, 40, 90) / 100, s0 = soc0 / 100, tau = (1 - cv) / C, pts = [[0, s0 * 100, s0 < cv ? C : 0]], t1 = Math.max(0, cv - s0) / C, to = s => s <= cv ? Math.max(0, s - s0) / C : t1 - tau * Math.log(Math.max(1e-9, 1 - (s - Math.max(cv, s0)) / (1 - Math.max(cv, s0)) * (s0 > cv ? 1 : 1)));
    const t80 = s0 >= 0.8 ? 0 : to(0.8), t100 = to(0.995); for (let i = 1; i <= 120; i++) { const t = t100 * i / 120, inCC = t < t1, s = inCC ? s0 + C * t : Math.max(cv, s0) + (1 - Math.max(cv, s0)) * (1 - Math.exp(-(t - t1) / tau)); pts.push([t * 60, s * 100, inCC ? C : C * Math.exp(-(t - t1) / tau)]); }
    const R = 0.025 * 5 / cap * (temp < 10 ? 1 + (10 - temp) / 15 : 1), I = C * cap, cycles = 800 * Math.pow(2, (4.2 - vmax) / 0.1) / (1 + 0.5 * Math.max(0, C - 1)) * (temp > 30 ? Math.pow(0.5, (temp - 30) / 10) : 1) * (temp < 10 ? 0.6 : 1);
    return { t80: t80 * 60, t100: t100 * 60, pts, peakW: I * vmax, heat: I * I * R, cycles, capFactor: 1 - (4.2 - vmax) * 0.75, cv: cv * 100 }; },
  /* running a language model: parameters in billions, bits per weight, memory GB, context in thousands of tokens, users, memory bandwidth GB/s */
  llm(B, bits, vram, ctx, users, bw) { const w = B * bits / 8, kvTok = 0.13 * Math.pow(B / 8, 0.4),   /* MB of cache per token, for models with grouped-query attention */ kv = users * ctx * 1000 * kvTok / 1024, total = w + kv + 1, single = 0.8 * bw / w, tok = single / (1 + 0.1 * (users - 1));
    return { w, kv, total, fits: total <= vram, single, tok, kwh: 350 / (tok * users) * 1e6 / 3.6e6, yuan: 350 / (tok * users) * 1e6 / 3.6e6 * 0.6 }; },
};
const L3d_lm = M => (M && typeof M.solarWeek === "function" && typeof M.llm === "function" ? M : L3d_M);
const L3d_cache = new Map();
function L3d_memo(key, fn) { if (L3d_cache.has(key)) return L3d_cache.get(key); const v = fn(); if (L3d_cache.size > 60) L3d_cache.clear(); L3d_cache.set(key, v); return v; }
const L3d_cl = (v, a, b) => Math.max(a, Math.min(b, v));
const L3d_hash = (i, j) => { let h = (Math.imul(i, 374761393) + Math.imul(j, 668265263)) | 0; h = Math.imul(h ^ (h >>> 13), 1274126177); return ((h ^ (h >>> 16)) >>> 0) / 4294967296; };
/* the point a fraction f of the way along a polyline */
function L3d_along(pts, f) { const L = []; let tot = 0; for (let i = 1; i < pts.length; i++) { const d = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1], pts[i][2] - pts[i - 1][2]); L.push(d); tot += d; }
  let s = L3d_cl(f, 0, 1) * tot; for (let i = 0; i < L.length; i++) { if (s <= L[i] || i === L.length - 1) { const k = L[i] > 0 ? L3d_cl(s / L[i], 0, 1) : 0, a = pts[i], b = pts[i + 1]; return [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, a[2] + (b[2] - a[2]) * k]; } s -= L[i]; }
  return pts[0]; }
const L3d_add = (a, b) => [a[0] + b[0], a[1] + b[1], a[2] + b[2]], L3d_sc = (a, s) => [a[0] * s, a[1] * s, a[2] * s], L3d_lerp = (a, b, f) => [a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f, a[2] + (b[2] - a[2]) * f];
const L3d_ss = (a, b, x) => { const f = L3d_cl((x - a) / (b - a), 0, 1); return f * f * (3 - 2 * f); };
/* a rounded rectangle outline w × h with corners of radius r, centred on 0 (for S.extrude) */
function L3d_rr(w, h, r, n = 4) { r = Math.max(1e-4, Math.min(r, w * 0.499, h * 0.499)); const o = [];
  for (const [cx, cy, a0] of [[w / 2 - r, h / 2 - r, 0], [r - w / 2, h / 2 - r, 1], [r - w / 2, r - h / 2, 2], [w / 2 - r, r - h / 2, 3]]) for (let k = 0; k <= n; k++) { const a = (a0 + k / n) * Math.PI / 2; o.push([cx + r * Math.cos(a), cy + r * Math.sin(a)]); }
  return o; }
/* a smooth curve through points (Catmull-Rom), n points for each span */
function L3d_smooth(pts, n = 6) { const out = [], N = pts.length; if (N < 3) return pts.slice();
  for (let i = 0; i < N - 1; i++) { const a = pts[Math.max(0, i - 1)], b = pts[i], c = pts[i + 1], d = pts[Math.min(N - 1, i + 2)];
    for (let k = 0; k < n; k++) { const t = k / n, t2 = t * t, t3 = t2 * t; out.push([0, 1, 2].map(j => 0.5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t2 + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t3))); } }
  out.push(pts[N - 1]); return out; }
/* a height read off a side outline [[x, y], …] (x growing), smoothly between its points */
function L3d_prof(pts, x) { const N = pts.length; if (x <= pts[0][0]) return pts[0][1]; if (x >= pts[N - 1][0]) return pts[N - 1][1];
  let i = 1; while (pts[i][0] < x) i++; const a = pts[Math.max(0, i - 2)][1], b = pts[i - 1][1], c = pts[i][1], d = pts[Math.min(N - 1, i + 1)][1], t = (x - pts[i - 1][0]) / (pts[i][0] - pts[i - 1][0]);
  return 0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t * t * t); }
/* energy running along a cable, pipe or bus: short bright pulses around it (an annotation over the real thing) */
function L3d_flow(S, pts, t, sp, col, r, n = 3, len = 0.07) { for (let k = 0; k < n; k++) { const f = (((t * sp + k / n) % 1) + 1) % 1 * (1 - len), seg = [];
  for (let j = 0; j <= 3; j++) seg.push(L3d_along(pts, f + len * j / 3)); S.path(seg, r, col, { fade: 1 }); } }
/* heat rising off a hot part: faint wavy lines going up (an annotation); k 0…1 how strong */
function L3d_heat(S, c, w, k, t, col = "hot") { if (!(k > 0.03)) return; for (let j = 0; j < 3; j++) { const ph = (t * 0.45 + j / 3) % 1, pts = [];
  for (let i = 0; i <= 8; i++) { const f = i / 8; pts.push([c[0] + (j - 1) * w * 0.4 + Math.sin(f * 6 + t * 3 + j * 2) * w * 0.07, c[1] + (ph * 0.5 + f * 0.4) * w * 1.6, c[2] + (j - 1) * w * 0.12]); }
  S.path(pts, w * 0.022, col, { fade: 1, a: Math.min(1, k) * (1 - ph) }); } }
/* smoke or steam puffs leaving p along dir (soft grey, see-through), n of them, size s */
function L3d_smoke(S, p, dir, t, n, s, sp = 0.6, col = [0.78, 0.78, 0.8]) { for (let k = 0; k < n; k++) { const ph = (((t * sp + k / n) % 1) + 1) % 1, r = s * (0.35 + ph);
  S.blob([p[0] + dir[0] * ph, p[1] + dir[1] * ph + r * 0.4, p[2] + dir[2] * ph], [r, r * 0.8, r], col, { op: 0.3, rough: 1, a: 0.85 * (1 - ph) }); } }
/* the blades of a fan between hub radius rh and R, around the local y axis, turned by rot (one shape kept for each 1/16 of a blade step) */
function L3d_rotor(R, rh, nb, rot) { const st = 2 * Math.PI / nb / 16, q = ((Math.round(rot / st) % 16) + 16) % 16;
  return L3keep("L3d_rot" + R.toFixed(3) + ":" + rh.toFixed(3) + ":" + nb + ":" + q, () => { const p = [], n = [], i = [], NR = 4, NC = 4;
    for (let b = 0; b < nb; b++) { const phi = q * st + b * 2 * Math.PI / nb, base = p.length / 3, P = [];
      for (let ir = 0; ir <= NR; ir++) for (let ic = 0; ic <= NC; ic++) { const fr = ir / NR, r = rh + (R - rh) * fr, c = -1 + 2 * ic / NC, th = phi + c * (Math.PI / nb) * (0.5 + 0.18 * fr) + 0.4 * fr, y = c * R * 0.11 * (1 - 0.3 * fr) + R * 0.035 * (1 - c * c);
        P.push([r * Math.cos(th), y, r * Math.sin(th)]); }
      const at = (a, c) => P[Math.max(0, Math.min(NR, a)) * (NC + 1) + Math.max(0, Math.min(NC, c))];
      for (let ir = 0; ir <= NR; ir++) for (let ic = 0; ic <= NC; ic++) { const u = [0, 1, 2].map(k => at(ir + 1, ic)[k] - at(ir - 1, ic)[k]), v = [0, 1, 2].map(k => at(ir, ic + 1)[k] - at(ir, ic - 1)[k]), m = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]], l = Math.hypot(...m) || 1;
        p.push(...at(ir, ic)); n.push(m[0] / l, m[1] / l, m[2] / l); }
      for (let ir = 0; ir < NR; ir++) for (let ic = 0; ic < NC; ic++) { const a = base + ir * (NC + 1) + ic; i.push(a, a + NC + 1, a + 1, a + 1, a + NC + 1, a + NC + 2); } }
    return { p, n, i }; }); }
/* a cooling fan facing along axis "x", "y" or "z": shroud, hub and seven blades turned by ang; o.frame adds the square frame of a case fan */
function L3d_fan(S, c, R, ax, ang, o = {}) { const A = ax === "x" ? [1, 0, 0] : ax === "y" ? [0, 1, 0] : [0, 0, 1], d = R * 0.26, col = o.col || [0.14, 0.14, 0.15], bl = o.blade || [0.22, 0.22, 0.24];
  S.lathe(L3d_add(c, L3d_sc(A, -d / 2)), [[R * 1.03, 0], [R * 1.1, 0], [R * 1.1, d], [R * 1.03, d], [R * 1.03, 0]], col, { axis: A, seg: 40, rough: 0.5 });
  S.rod(L3d_add(c, L3d_sc(A, -d * 0.45)), L3d_add(c, L3d_sc(A, d * 0.4)), R * 0.3, col, { bev: R * 0.06, rough: 0.5 }); S.mesh(c, L3d_rotor(R * 1.0, R * 0.3, 7, ang), bl, { axis: A, rough: 0.45 });
  if (o.frame) { const U = ax === "x" ? [0, 0, 1] : [1, 0, 0], V = ax === "y" ? [0, 0, 1] : [0, 1, 0], hs = (u, v, a) => [0, 1, 2].map(k => Math.abs(U[k]) * u + Math.abs(V[k]) * v + Math.abs(A[k]) * a);
    for (const s of [-1, 1]) { S.box(L3d_add(c, L3d_sc(V, s * R * 1.13)), hs(R * 1.2, R * 0.07, d / 2), col, { rough: 0.5 }); S.box(L3d_add(c, L3d_sc(U, s * R * 1.13)), hs(R * 0.07, R * 1.2, d / 2), col, { rough: 0.5 }); } } }
/* a surface fn(u, v) kept once under `key`, with a colour for each point col(point, u, v) (paint here, tinted glass there) */
function L3d_skin(key, fn, nu, nv, col, wrapU, wrapV) { return L3keep("L3d_" + key, () => { const g = L3geo.param(fn, nu, nv, wrapU, wrapV); if (col) { g.c = [];
  for (let j = 0; j < g.p.length / 3; j++) g.c.push(...col([g.p[3 * j], g.p[3 * j + 1], g.p[3 * j + 2]], (j % (nu + 1)) / nu, Math.floor(j / (nu + 1)) / nv)); } return g; }); }

/* ---- an electric car at a charging post, drawn the way car makers show the inside of one: a see-through body over
   the real chassis (battery modules in the floor, motors on the axles, seats, wheels and brakes) ---- */
/* the car's side outline in metres, tail (−x) to nose (+x): the roof line, the floor line and the line under the windows */
const L3d_EV = { L: 2.37, W: 0.93, ax: 1.45, R: 0.35,
  top: [[-2.37, 0.86], [-2.3, 0.97], [-2.05, 1.04], [-1.45, 1.2], [-0.85, 1.36], [-0.3, 1.43], [0.15, 1.4], [0.6, 1.2], [1.02, 0.97], [1.5, 0.89], [2.05, 0.8], [2.3, 0.7], [2.37, 0.58]],
  bot: [[-2.37, 0.44], [-2.2, 0.3], [-1.9, 0.2], [1.95, 0.2], [2.25, 0.28], [2.37, 0.36]],
  belt: [[-2.37, 0.93], [-2.0, 0.98], [1.05, 0.95], [2.37, 0.9]] };
/* the body shell: a rounded section along the car, narrower above the windows, cut out over the wheels; paint below, tinted glass above */
function L3d_evBody() { const E = L3d_EV;
  const at = (u, v) => { const x = -E.L * Math.cos(Math.PI * u), xn = Math.min(1, Math.abs(x) / E.L), W = E.W * Math.pow(Math.max(0, 1 - Math.pow(xn, 5)), 0.2), lo = L3d_prof(E.bot, x), hi = Math.max(lo + 0.02, L3d_prof(E.top, x)), bl = Math.min(hi, L3d_prof(E.belt, x));
    const ph = 2 * Math.PI * v, c = Math.cos(ph), s = Math.sin(ph), cz = Math.sign(c) * Math.pow(Math.abs(c), 0.3), cy = Math.sign(s) * Math.pow(Math.abs(s), 0.3);
    let y = lo + (cy + 1) / 2 * (hi - lo); const k = y > bl ? (y - bl) / Math.max(1e-3, hi - bl) : 0, z = cz * W * (1 - 0.28 * k);
    for (const a of [-E.ax, E.ax]) { const dx = x - a, rr = 0.44; if (Math.abs(dx) < rr) { const top = E.R + Math.sqrt(rr * rr - dx * dx), f = L3d_ss(0.8, 0.95, Math.abs(cz)); if (y < top) y += (top - y) * f; } }
    return [x, y, z]; };
  return L3d_skin("evbody", at, 72, 44, q => q[1] > L3d_prof(E.belt, q[0]) + 0.025 && q[0] > -2.02 && q[0] < 1.0 ? [0.1, 0.12, 0.15] : [0.72, 0.76, 0.82], false, true); }
LAB3D.ev = { cam: { d: 7.6, yaw: 0.85, pitch: 0.3 }, build(p, t, S, M) {
  const r = L3d_memo("ev" + [p.bat, p.motor, p.body, p.cda, p.charger, p.awd], () => L3d_lm(M).ev(p.bat, p.motor, p.body, p.cda, p.charger, p.awd));
  const slow = r.top < 140, grip = r.grip > 0.85 && p.motor > 150, heavy = r.mBat / r.m > 0.38, E = L3d_EV, ox = 0.5, X = x => ox + x, drive = p.awd ? [-E.ax, E.ax] : [-E.ax];
  S.floor(6.2, 0, "bench", { at: [-0.5, 0, 0.3] });
  /* wheels with their brake discs and callipers, and the arms that hold them */
  S.step("车轮和悬架", "先把四个车轮连同悬架立在台上，摆成一个长方形。轮子里面是刹车盘，红色的刹车卡钳卡在盘边上，摆臂把轮子连向车底中间。", { at: [X(E.ax), E.R, 0.8] });
  for (const a of [-E.ax, E.ax]) for (const sd of [-1, 1]) { const z = sd * 0.8, c = [X(a), E.R, z];
    L3P.wheel(S, c, E.R, 0.24, 0, "z"); S.rod([c[0], E.R, z - sd * 0.055], [c[0], E.R, z - sd * 0.03], 0.19, "steel", { bev: 0.004 });
    S.box([c[0] - 0.12, E.R + 0.12, z - sd * 0.045], [0.06, 0.035, 0.035], [0.72, 0.1, 0.08], { rz: 0.8, rough: 0.3 });
    for (const dx of [-0.1, 0.1]) S.rod([c[0] + dx * 0.4, E.R - 0.06, z - sd * 0.09], [c[0] + dx, 0.27, sd * 0.3], 0.018, [0.38, 0.39, 0.41], { metal: 0.6, rough: 0.4 }); }
  /* the battery: a tray of modules joined by copper bars, longer and thicker for more kWh */
  const nMod = L3d_cl(Math.round(p.bat / 12.5), 2, 12), Lb = 2.25 * (0.35 + 0.65 * p.bat / 150), hb = 0.05 + 0.07 * p.bat / 150, step = Lb / nMod, bx = X(-0.03), y0 = 0.2;
  S.step("电池包", "再把电池包从下面托进前后车轮中间，它就是整块车底板。一格一格的是电池模组，铜排把它们串在一起；电池包带高压，橙色的地方不要用手碰。");
  S.box([bx, y0 - 0.012, 0], [Lb / 2 + 0.05, 0.012, 0.74], "alu", { bev: 0.008 });
  for (const sd of [-1, 1]) S.box([bx, y0 + hb / 2, sd * 0.72], [Lb / 2 + 0.05, hb / 2 + 0.012, 0.022], "alu", { bev: 0.008 });
  for (let k = 0; k < nMod; k++) { const x = bx - Lb / 2 + step * (k + 0.5); for (const sd of [-1, 1]) S.box([x, y0 + hb / 2, sd * 0.345], [step / 2 - 0.012, hb / 2, 0.33], heavy ? LAB3D_PAINT.bad : [0.3, 0.36, 0.44], { metal: 0.5, rough: 0.4, bev: 0.01 });
    S.box([x, y0 + hb + 0.006, 0], [0.018, 0.006, 0.6], "copper", { bev: 0.003 }); }
  const jb = [bx + Lb / 2 + 0.13, y0 + 0.07, 0]; S.box(jb, [0.08, 0.07, 0.24], "alu", { bev: 0.02 });
  /* the motors on the driven axles: a finned can, its gearbox, the power electronics on top and the drive shafts */
  const rM = 0.1 + Math.min(1, p.motor / 800) * 0.12, mC = slow ? LAB3D_PAINT.bad : "alu", prof = [[0, 0], [rM * 0.85, 0], [rM, 0.03]];
  for (let k = 0; k < 6; k++) { const z = 0.06 + k * 0.05; prof.push([rM, z], [rM * 1.08, z + 0.012], [rM * 1.08, z + 0.028], [rM, z + 0.04]); } prof.push([rM, 0.38], [rM * 0.85, 0.41], [0, 0.41]);
  S.step("电机和电控", "接着把电机装到后轴上，四驱车的前轴也装一台；电机上面的方盒是电控，橙色高压线接回电池包。接高压线前先拔掉电池包的维修开关，半轴插进车轮听到咔一声才算到位。", { at: [X(-E.ax + rM + 0.07), E.R + 0.1, -0.1] });
  for (const a of drive) { const s = Math.sign(a), mx = X(a - s * (rM + 0.07)), my = E.R + 0.02;
    S.lathe([mx, my, -0.3], prof, mC, { axis: [0, 0, 1], seg: 40 }); S.box([X(a), my, 0.19], [0.12, 0.13, 0.09], mC, { bev: 0.03 });
    S.box([mx, my + rM + 0.05, -0.08], [rM * 0.8, 0.05, 0.17], "alu", { bev: 0.015 });
    L3P.wire(S, L3d_smooth([[mx, my + rM + 0.08, 0.05], [mx - s * 0.1, my + rM + 0.12, 0.25], s > 0 ? [jb[0] + 0.04, jb[1] + 0.06, 0.2] : [bx - Lb / 2 - 0.03, y0 + hb, 0.25]], 4), [0.95, 0.45, 0.08], 0.022);
    for (const sd of [-1, 1]) { S.rod([X(a), E.R, sd * 0.25], [X(a), E.R, sd * 0.66], 0.022, "steel"); for (const zz of [0.3, 0.62]) S.blob([X(a), E.R, sd * zz], [0.045, 0.045, 0.06], "rubber"); } }
  /* the shell, see-through so the chassis shows; lamps: light strips at the front, a red bar at the back */
  S.step("车身和车灯", "然后把车身从上面罩下来，四周的螺栓对准底盘拧紧。这里把车身画成半透明，好看清里面；车头的灯带和车尾的红色尾灯也跟着装好。");
  S.mesh([ox, 0, 0], L3d_evBody(), [1, 1, 1], { op: 0.3, rough: 0.14 });
  for (const sd of [-1, 1]) S.box([X(2.27), 0.68, sd * 0.6], [0.02, 0.007, 0.17], [0.95, 0.97, 1], { e: S.building ? 0 : 1.1, ry: -sd * 0.5, bev: 0.003 });
  S.box([X(-2.33), 0.93, 0], [0.012, 0.014, 0.72], [0.9, 0.06, 0.04], { e: S.building ? 0 : 1.4 });
  /* seats, wheel and dashboard, so it reads as a car */
  S.step("座椅和方向盘", "再从车门把前排两个座椅和后排长座椅放进去，用螺栓固定在地板上；最后装上仪表台、中控屏和方向盘。");
  const lea = [0.6, 0.56, 0.52], seat = (x, z, w) => { S.box([X(x), 0.44, z], [0.25, 0.06, w], lea, { rough: 0.6, bev: 0.04 }); S.box([X(x - 0.3), 0.76, z], [0.06, 0.3, w], lea, { rough: 0.6, bev: 0.05, rz: 0.22 }); };
  seat(0.05, -0.4, 0.2); seat(0.05, 0.4, 0.2); seat(-0.95, 0, 0.62);
  S.box([X(0.82), 0.88, 0], [0.12, 0.06, 0.78], [0.3, 0.3, 0.32], { rough: 0.5 }); S.box([X(0.64), 1.0, 0], [0.012, 0.11, 0.17], [0.3, 0.55, 0.9], { e: S.building ? 0 : 0.9, rz: 0.25 });
  S.ring([X(0.55), 0.9, -0.4], 0.16, 0.018, [0.25, 0.25, 0.27], { axis: "x", n: 28, ov: false }); S.rod([X(0.56), 0.9, -0.4], [X(0.78), 0.86, -0.4], 0.025, [0.25, 0.25, 0.27]);
  /* the charger: a cabinet for fast charging (bigger for more kW), a wall box on a post for slow charging; a lit screen and a status light */
  const big = p.charger > 22, cw = big ? 0.26 + Math.min(1, p.charger / 480) * 0.22 : 0.17, cp = [X(-3.55), 0, 1.3], ry = 0.75, cs = Math.cos(ry), sn = Math.sin(ry), C = v => [cp[0] + v[0] * cs + v[2] * sn, cp[1] + v[1], cp[2] - v[0] * sn + v[2] * cs];
  const led = r.cLimited ? [1, 0.55, 0.1] : [0.2, 0.95, 0.45], white = [0.88, 0.89, 0.9];
  S.step("充电桩", "车装好了，在车尾旁边立好充电桩：快充桩是一个大柜子，慢充是柱子上的小盒子，底座都要用螺栓牢牢固定在地上。");
  if (big) { S.box(C([0, 0.04, 0]), [cw + 0.08, 0.04, 0.3], "concrete", { ry }); S.box(C([0, 1.0, 0]), [cw, 0.92, 0.22], white, { ry, rough: 0.35, bev: 0.08 });
    S.box(C([0, 1.36, 0.215]), [cw * 0.72, 0.2, 0.01], "screen", { ry }); S.box(C([0, 1.36, 0.224]), [cw * 0.6, 0.15, 0.004], [0.18, 0.45, 0.8], { ry, e: S.building ? 0 : 0.9, bev: 0 });
    S.box(C([0, 1.78, 0.205]), [cw * 0.8, 0.018, 0.02], led, { ry, e: S.building ? 0 : 2 }); S.box(C([cw + 0.03, 1.0, 0.05]), [0.04, 0.12, 0.07], [0.2, 0.2, 0.22], { ry }); }
  else { S.rod(C([0, 0, 0]), C([0, 1.0, 0]), 0.05, "steel"); S.box(C([0, 1.15, 0]), [0.17, 0.22, 0.08], white, { ry, bev: 0.05 }); S.box(C([0, 1.25, 0.082]), [0.1, 0.012, 0.004], led, { ry, e: S.building ? 0 : 2 }); }
  /* the cable from the charger, down to the floor and up into the port at the back of the car; pulses run along it at the rate the battery takes */
  const port = [X(-1.86), 0.8, 0.885], e0 = big ? C([cw * 0.55, 0.8, 0.2]) : C([0.06, 0.95, 0.08]);
  const cab = L3d_smooth([e0, L3d_add(e0, [0.12, -0.38, 0.12]), [e0[0] + 0.4, 0.04, e0[2] + 0.35], [(e0[0] + port[0]) / 2, 0.035, (e0[2] + port[2]) / 2 + 0.55], [port[0] - 0.12, 0.05, port[2] + 0.55], [port[0], 0.42, port[2] + 0.36], [port[0], port[1], port[2] + 0.2]], 5);
  S.step("插上充电枪", "接着从桩上取下充电枪，线顺着地面拉到车尾，打开充电口盖，把枪头对准插口推到底，听到咔嗒一声就锁住了。", { at: [port[0], port[1], port[2] + 0.12] });
  L3P.wire(S, cab, [0.2, 0.2, 0.22], 0.032); S.box([port[0], port[1], port[2] + 0.12], [0.05, 0.045, 0.1], [0.22, 0.22, 0.24], { rough: 0.4 });
  S.step("开始充电", "最后在桩的屏幕上点开始充电。线上跑动的亮点就是电流进电池，充得越快跑得越快；车顶上那几条细线是车开起来时吹过车身的风。");
  L3d_flow(S, cab, t, 0.15 + Math.min(1, r.pc / 300) * 0.8, r.cLimited ? "bad" : "gold", 0.045, 3, 0.06);
  /* air over the roof: more drag area, more lines and a rougher wake */
  const nF = p.cda > 0.85 ? 3 : 2, aF = 0.3 + 0.5 * (p.cda - 0.4) / 0.8;
  for (let k = 0; k < nF; k++) { const z = (k - (nF - 1) / 2) * 0.5, pts = []; for (let i = 0; i <= 32; i++) { const x = 3.3 - 7.0 * i / 32, ax = Math.abs(x);
      const y = ax <= E.L ? L3d_prof(E.top, x) + 0.1 + 0.05 * k : x > 0 ? 0.68 + 0.05 * k : L3d_prof(E.top, -E.L) + 0.1 + 0.05 * k - 0.22 * (ax - E.L) + 0.12 * (p.cda - 0.3) * Math.sin(x * 7 + t * 6 + k) * (ax - E.L);
      pts.push([X(x), y, z]); }
    S.path(pts, 0.011, "glass", { a: aF }); L3d_flow(S, pts, t, 0.45, "glass", 0.016, 1, 0.06); }
  if (grip) for (const a of drive) L3d_smoke(S, [X(a) - 0.3, 0.06, 0.85], [-1.6, 0.35, 0.3], t, 4, 0.32, 0.6);
  S.label([X(-0.35), 1.44, 0], "0→100 " + (isFinite(r.t100) ? L3fmt(r.t100) + " 秒" : "到不了"), isFinite(r.t100) ? "gold" : "bad");
  S.label([bx + Lb * 0.25, y0 + hb, 0.7], (heavy ? "电池占车重 " + L3fmt(r.mBat / r.m * 100) + "%" : "高速续航 " + L3fmt(r.r120) + " km"), heavy ? "bad" : "hot");
  if (slow) S.label([X(-E.ax), E.R + 0.3, -0.1], "电机太小 最高 " + L3fmt(r.top) + " km/h", "bad");
  else if (r.cLimited) S.label(C([0, big ? 1.36 : 1.15, 0.22]), "电池只收 " + L3fmt(r.pc) + " kW", "bad");
  else if (grip) S.label([X(-E.ax), E.R * 0.6, 0.92], "轮胎抓不住", "bad");
  else S.label(C([0, big ? 1.36 : 1.15, 0.22]), "充到八成 " + (r.tCharge >= 90 ? L3fmt(r.tCharge / 60) + " 小时" : L3fmt(r.tCharge) + " 分钟"), "gold");
  return { at: [X(-1.15), 0.72, 0.35] }; } };

/* ---- a phone taken apart on the bench, as in a teardown: the lit screen on the left (still joined by its ribbon cable),
   the body with its back off in the middle (battery, main board with the chip, cameras, speaker, charging port), the glass
   back with its camera bump on the right, and the charger with its cable ---- */
LAB3D.phone = { cam: { d: 7.4, yaw: 0.16, pitch: 0.8 }, build(p, t, S, M) {
  const r = L3d_lm(M).phone(p.mah, p.inch, [2400, 2772, 3200][p.res], p.nits, [60, 90, 120][p.hz], [4, 8, 12][p.soc], p.thick, p.chg);
  const hmm = p.inch * 25.4 * 20 / Math.sqrt(481), wmm = hmm * 9 / 20, k = Math.min(0.021, 3.3 / hmm), H = (hmm + 8) * k, W = (wmm + 5) * k, T = Math.max(0.08, p.thick * k * 1.4), cr = Math.min(W * 0.17, 0.26);
  const tooBig = r.share > 0.5, heat = r.tGame > 52 ? "bad" : r.tGame > 45 ? "hot" : "mint", fastC = r.cRate > 6, sx = W + 0.5, flat = { rx: Math.PI / 2 }, out = L3d_rr(W, H, cr, 5);
  S.floor(5.2, 0);
  /* the body: an aluminium frame, the dark inner plate, and what sits on it */
  S.step("中框", "先把手机的中框平放在台上：外面一圈是金属边框，里面是深色的底板，后面所有零件都装在它上面。");
  S.extrude([0, T / 2, 0], out, T, "titanium", { ...flat, bev: T * 0.4 }); const yF = T + 0.008, zT = -H / 2 + 0.07;
  S.extrude([0, T + 0.004, 0], L3d_rr(W - 0.1, H - 0.1, cr * 0.75, 5), 0.008, [0.3, 0.31, 0.33], { ...flat, metal: 0.6, rough: 0.5, bev: 0.002 });
  /* main board at the top with the chip under a shield and a copper heat spreader, the cameras beside it */
  S.step("主板", "再戴上防静电手环，把主板放进中框上端，对准螺丝孔拧上小螺丝。中间那块银色金属罩下面就是处理器芯片，上面贴着铜片帮它散热。");
  const bH = H * 0.13, bz = zT + bH; S.box([0, yF + 0.012, bz], [W / 2 - 0.09, 0.012, bH], "pcb", { bev: 0.004, ts: 3 });
  const cs = W * (0.12 + 0.025 * p.soc), chip = [W * 0.13, yF + 0.05, bz + bH * 0.15]; S.box(chip, [cs, 0.022, cs * 0.85], "tin", { bev: 0.006 }); S.box([chip[0], chip[1] + 0.025, chip[2]], [cs * 0.8, 0.003, cs * 0.65], "copper", { bev: 0.002 });
  S.box([W * 0.13, yF + 0.04, bz - bH * 0.65], [W * 0.18, 0.012, bH * 0.22], "black", { bev: 0.004 });
  S.step("摄像头", "接着把三个摄像头模组放进主板旁边的孔位，把它们的排线扣到主板的插座上，用指肚按下去，轻轻咔一声就扣好了。");
  const cams = [[-W * 0.26, zT + W * 0.13], [-W * 0.26, zT + W * 0.37], [-W * 0.05, zT + W * 0.25]];
  for (const [x, z] of cams) { S.box([x, yF + 0.045, z], [W * 0.1, 0.045, W * 0.1], [0.16, 0.16, 0.17], { bev: 0.01 }); S.lathe([x, yF + 0.09, z], [[0, 0], [W * 0.075, 0], [W * 0.075, 0.012], [0, 0.016]], [0.08, 0.1, 0.16], { rough: 0.05 }); }
  /* the battery from the bottom of its bay upward: the bigger its share of the inside, the longer; too big and it rides up over the board */
  S.step("电池", "然后把电池放进中间的电池仓，用背胶粘牢，不能折弯，也不能用尖东西撬。电池的排线要等别的都装好最后才扣上，拆机时也第一个断开它。");
  const z1 = H / 2 - 0.07 - H * 0.1, z0 = zT + bH * 2 + 0.03, bay = z1 - z0, bl = Math.min(1.45, r.share / 0.5) * bay, bc = [-0.02, yF + 0.03 + (tooBig ? 0.06 : 0), z1 - bl / 2];
  S.box(bc, [W / 2 - 0.15, 0.03, bl / 2], tooBig ? LAB3D_PAINT.bad : [0.42, 0.45, 0.5], { metal: 0.3, rough: 0.35, bev: 0.012 });
  S.box([bc[0], bc[1] + 0.031, bc[2]], [W * 0.28, 0.002, Math.min(bl * 0.32, 0.5)], [0.86, 0.86, 0.84], { rough: 0.7, bev: 0 });
  for (let k2 = 0; k2 < 3; k2++) S.box([bc[0] - W * 0.08, bc[1] + 0.034, bc[2] - 0.12 + k2 * 0.1], [W * 0.15 - k2 * W * 0.03, 0.001, 0.012], [0.25, 0.25, 0.27], { bev: 0 });
  /* bottom: speaker, the little motor that buzzes, the charging port, and the flex cable along the side up to the board */
  S.step("扬声器和充电口", "再在底部装上扬声器、振动马达和充电口，侧边那条橙色排线把底部的小板和上面的主板连起来，两头都要扣紧。", { at: [0, yF + 0.03, H / 2 - 0.07 - H * 0.05] });
  S.box([W / 2 - 0.11, yF + 0.006, (z0 + z1) / 2], [0.035, 0.004, bay / 2 + 0.05], [0.82, 0.5, 0.14], { rough: 0.35, bev: 0 });
  S.box([W * 0.2, yF + 0.025, H / 2 - 0.07 - H * 0.05], [W * 0.2, 0.025, H * 0.04], [0.18, 0.18, 0.19], { bev: 0.008 }); S.box([-W * 0.22, yF + 0.025, H / 2 - 0.07 - H * 0.05], [W * 0.1, 0.025, H * 0.035], "steel", { bev: 0.008 });
  S.box([0, T * 0.5, H / 2 - 0.02], [0.08, T * 0.22, 0.04], "alu", { bev: 0.01 });
  /* the screen: glass over a lit picture, brighter with more nits; app icons, the hole for the selfie camera */
  const D = -sx, bri = 0.15 + 1.1 * L3d_cl(p.nits / 2000, 0, 1), yS = 0.062;
  S.step("屏幕和排线", "接着把屏幕面朝上放在左边，它的排线绕过来扣到主板的屏幕插座上。真手机是先扣好这根排线，再把屏幕粘到中框正面压紧。", { at: [D, yS, 0] });
  S.extrude([D, 0.03, 0], out, 0.06, "screen", { ...flat, bev: 0.022, rough: 0.05 });
  S.rod([D, yS, -H / 2 + 0.13], [D, yS + 0.006, -H / 2 + 0.13], 0.03, [0.01, 0.01, 0.01], { bev: 0 });
  /* the ribbon cable from the screen to the board */
  const fx0 = D + W / 2 - 0.12, fx1 = -W / 2 + 0.2, fz = -H / 2 + H * 0.32; S.path(L3d_smooth([[fx0, yS, fz], [(fx0 + fx1) / 2 - 0.05, 0.12, fz], [fx1, yF + 0.03, fz]], 6), 0.012, [0.85, 0.52, 0.14], { ov: false, rough: 0.35 });
  /* the glass back, outside up: frosted glass and the camera bump with its lenses and flash */
  const Bk = sx, bw = W * 0.5, bp = [Bk - W / 2 + 0.07 + bw / 2, 0, -H / 2 + 0.07 + bw / 2];
  S.step("玻璃后盖", "然后把玻璃后盖外面朝上放在右边：凸起的一块是摄像头的镜片和装饰圈，旁边的小圆点是闪光灯。真装的时候四周要涂一圈防水胶，压紧等它干透。");
  S.extrude([Bk, 0.025, 0], out, 0.05, [0.62, 0.66, 0.7], { ...flat, bev: 0.02, rough: 0.3 }); S.extrude([bp[0], 0.062, bp[2]], L3d_rr(bw, bw, bw * 0.24, 4), 0.03, [0.6, 0.64, 0.68], { ...flat, bev: 0.012, rough: 0.18 });
  for (const [x, z] of cams) { const c = [Bk + x, 0.077, z], lr = W * 0.085; S.lathe(c, [[lr * 0.8, 0], [lr * 1.15, 0], [lr * 1.15, 0.022], [lr * 0.95, 0.028], [lr * 0.82, 0.016]], "chrome", { seg: 36 });
    S.lathe([c[0], c[1] + 0.005, c[2]], [[0, 0.012], [lr * 0.82, 0.01], [lr * 0.5, 0.016], [0, 0.018]], [0.05, 0.06, 0.12], { rough: 0.04, seg: 36 }); }
  S.rod([Bk + W * 0.15, 0.077, zT + W * 0.12], [Bk + W * 0.15, 0.083, zT + W * 0.12], W * 0.04, [0.95, 0.9, 0.7], { bev: 0.003 });
  /* the charger and its cable into the port; pulses run along it at the charging power */
  const cs2 = (12 + 13 * Math.min(1, p.chg / 200)) * k, br = [sx + W * 0.05, cs2, H / 2 + 0.62], port = [0, T * 0.5, H / 2 + 0.05];
  S.step("充电器和线", "再把充电头放在旁边，线的一头插进手机底部的充电口，另一头插进充电头，两头都要插到底。");
  S.box(br, [cs2, cs2, cs2 * 0.75], [0.9, 0.9, 0.88], { rough: 0.45, bev: cs2 * 0.25 }); S.box([br[0] - cs2 - 0.005, br[1], br[2]], [0.003, cs2 * 0.12, cs2 * 0.3], [0.1, 0.1, 0.1], { bev: 0 });
  const cab = L3d_smooth([[port[0], port[1], port[2] + 0.06], [0.03, 0.03, port[2] + 0.32], [br[0] * 0.45, 0.025, br[2] + 0.12], [br[0] - cs2 - 0.3, 0.03, br[2]], [br[0] - cs2 - 0.05, br[1], br[2]]], 6);
  S.box([port[0], port[1], port[2] + 0.04], [0.07, T * 0.26, 0.08], [0.92, 0.92, 0.9], { bev: 0.02 }); L3P.wire(S, cab, [0.92, 0.92, 0.9], 0.022);
  /* switched on: the picture lights up on the screen, power runs along the cable */
  S.step("开机充电", "最后长按电源键开机，屏幕亮起来，开始充电。线上跑动的亮点是电流，芯片和电池上冒出的波纹表示它们在发热。");
  S.surface(D - W / 2 + 0.07, D + W / 2 - 0.07, -H / 2 + 0.07, H / 2 - 0.07, 6, 10, (x, z) => { const u = (z + H / 2) / H, v = (x - D) / W + 0.5;
    return [yS, [0.14 + 0.62 * u * u + 0.08 * v, 0.16 + 0.22 * u + 0.1 * (1 - v) * (1 - u), 0.5 - 0.1 * u + 0.12 * v]]; }, { e: bri, rough: 0.08 });
  const ICON = [[0.92, 0.3, 0.25], [0.25, 0.7, 0.35], [0.2, 0.5, 0.92], [0.98, 0.75, 0.2], [0.95, 0.95, 0.95], [0.55, 0.35, 0.85], [0.2, 0.75, 0.85], [0.95, 0.5, 0.2]], is = W * 0.085;
  for (let rw = 0; rw < 6; rw++) for (let c = 0; c < 4; c++) { if (rw === 4) continue; const z = rw === 5 ? H / 2 - 0.07 - W * 0.17 : -H / 2 + H * 0.2 + rw * W * 0.25;
    S.box([D + (c - 1.5) * W * 0.22, yS + 0.004, z], [is, 0.003, is], ICON[(rw * 4 + c * 3) % 8], { e: bri * 0.8, bev: is * 0.42, rough: 0.3 }); }
  S.box([D, yS + 0.004, -H / 2 + H * 0.1], [W * 0.34, 0.002, H * 0.035], [0.85, 0.87, 0.92], { e: bri * 0.5, bev: 0.03, op: 0.5 });
  L3d_flow(S, cab, t, 0.1 + Math.min(1, p.chg / 240) * 0.9, fastC ? "bad" : "gold", 0.03, 3, 0.07);
  L3d_heat(S, [chip[0], chip[1] + 0.05, chip[2]], 0.35, (r.tGame - 38) / 20, t, heat === "mint" ? "hot" : heat); if (fastC) L3d_heat(S, [bc[0], bc[1] + 0.05, bc[2]], 0.45, 0.8, t + 1, "bad");
  S.label([chip[0], chip[1] + 0.03, chip[2]], "玩游戏 " + L3fmt(r.tGame) + " °C", heat === "mint" ? "ink" : heat);
  S.label([D, yS, H * 0.05], "看视频 " + L3fmt(r.hVideo) + " 小时", "mint");
  if (tooBig) S.label([bc[0], bc[1] + 0.03, bc[2] - bl * 0.3], "电池塞不进去", "bad");
  else if (fastC) S.label([br[0], br[1] + cs2, br[2]], "充电 " + L3fmt(r.cRate) + " 倍率 太猛", "bad");
  else S.label([W / 2, T, H * 0.25], "重 " + L3fmt(r.mass) + " 克", r.mass > 230 ? "gold" : "dim");
  return { at: [0, 0, 0.35] }; } };

/* ---- a desktop computer behind its tempered-glass side: a white case, the motherboard with its memory, the processor
   cooler you chose, the graphics card, the power supply under its cover, the fans and the power cables ---- */
LAB3D.pc = { cam: { d: 7.6, yaw: 1.22, pitch: 0.18 }, build(p, t, S, M) {
  const r = L3d_lm(M).pc(p.cpu, p.gpu, [8, 16, 32, 64][p.ram], p.psu, p.cool, p.res, p.task), ram = [8, 16, 32, 64][p.ram], over = r.peak > p.psu, tight = !over && p.psu < r.peak * 1.25, hotC = r.raw > 95, cpuNeck = p.task === 1 && r.cpuFps < r.gpuFps * 0.7;
  const white = [0.86, 0.87, 0.86], dark = [0.17, 0.17, 0.18], spin = t * (4 + r.temp / 15), o = { rough: 0.45 };
  S.floor(4.6, 0);
  /* the case: white steel panels, rubber feet, a mesh front (the glass side goes on last) */
  S.step("机箱", "先把机箱立在桌上：左边这面是装主板的背板，上下前后都是白色钢板，前面是透气的网罩，脚下垫着橡胶脚垫。");
  S.box([-0.79, 1.7, 0], [0.012, 1.7, 1.7], white, o); S.box([0, 3.39, 0], [0.8, 0.012, 1.7], "cloth", { color: [0.32, 0.33, 0.34], op: 0.4 }); S.box([0, 0.03, 0], [0.8, 0.012, 1.7], white, o); S.box([0, 1.7, -1.69], [0.8, 1.7, 0.012], white, o);
  S.box([0, 1.7, 1.69], [0.8, 1.7, 0.02], white, o); S.box([0, 1.75, 1.712], [0.62, 1.48, 0.006], "cloth", { color: [0.36, 0.37, 0.38], bev: 0.004 }); for (const x of [-0.6, 0.6]) for (const z of [-1.45, 1.45]) S.rod([x, 0, z], [x, 0.03, z], 0.07, "rubber");
  for (const [y, z] of [[3.39, 1.69], [3.39, -1.69], [0.03, 1.69], [0.03, -1.69]]) S.box([0.79, y, z], [0.02, y > 1 ? 0.03 : 0.03, 0.03], white, o);
  S.step("机箱风扇", "再装机箱风扇：前面三把往里吸冷风，后面一把往外排热风。风扇框侧面的箭头就是吹风的方向，装对方向再拧紧四颗螺丝。", { at: [0, 2.05, 1.6] });
  /* the fans that move air through the case: three at the front, one at the back */
  for (const y of [1.15, 2.05, 2.95]) L3d_fan(S, [0, y, 1.6], 0.4, "z", spin * 0.8); L3d_fan(S, [-0.25, 2.75, -1.6], 0.38, "z", spin * 0.8, { frame: true });
  /* the power supply: longer for more watts, a rating plate on its side; red when the peak is above its rating */
  const hz = 0.42 + 0.25 * p.psu / 1600, psZ = -1.66 + hz, psC = over ? LAB3D_PAINT.bad : tight ? [0.6, 0.5, 0.25] : [0.4, 0.41, 0.43];
  S.step("电源", "接着把电源从机箱底部塞进电源仓，用四颗螺丝固定在后面板上，再盖上电源仓的盖板。电源屁股上的开关先拨到关。", { at: [0.6, 0.36, psZ] });
  S.box([0, 0.36, psZ], [0.6, 0.31, hz], psC, { rough: 0.4, bev: 0.03 }); S.box([0.605, 0.36, psZ], [0.004, 0.18, hz * 0.6], [0.85, 0.86, 0.86], { rough: 0.6, bev: 0 });
  /* the cover over the power supply, open at the back so the supply shows */
  S.box([0, 0.72, 0], [0.78, 0.012, 1.67], white, o); S.box([0.77, 0.37, 0.95], [0.012, 0.35, 0.72], white, o);
  /* motherboard on the tray: board, heatsinks round the socket, the back connectors, slots */
  S.step("主板和内存", "然后装主板：先摸一下机箱金属放掉身上的静电，在桌上把 CPU 对准三角标记放进插座、压下压杆，再把内存条对准缺口按到两头卡扣扣上；最后把主板对准螺丝柱放进机箱，拧上螺丝。");
  const bx = -0.755; S.box([bx, 2.06, -0.62], [0.012, 1.12, 0.9], [0.2, 0.22, 0.26], { tex: 13, rough: 0.35, ts: 1.5 });
  S.box([-0.68, 2.98, -0.78], [0.07, 0.09, 0.42], "alu", { bev: 0.02 }); S.box([-0.68, 2.55, -1.34], [0.07, 0.36, 0.09], "alu", { bev: 0.02 }); S.box([-0.68, 2.78, -1.48], [0.07, 0.36, 0.04], [0.3, 0.31, 0.33], { bev: 0.01 });
  S.box([-0.7, 1.25, 0.0], [0.05, 0.16, 0.18], "alu", { bev: 0.02 }); S.box([-0.72, 1.6, -0.55], [0.03, 0.015, 0.55], "alu", { bev: 0.006 });
  S.box([-0.72, 1.86, -0.58], [0.035, 0.02, 0.52], "steel", { bev: 0.005 }); S.box([-0.72, 2.25, 0.2], [0.045, 0.2, 0.035], [0.12, 0.12, 0.13]);
  /* memory sticks in their slots (more and taller for more GB); amber when there is too little for the job */
  const slots = [[1], [1, 3], [1, 3], [0, 1, 2, 3]][p.ram], hR = [0.27, 0.29, 0.31, 0.33][p.ram], rC = [0.82, 0.84, 0.86], rL = ram < r.need ? [1, 0.6, 0.15] : [0.55, 0.75, 1];
  for (const i of slots) { const z = -0.22 + i * 0.09; S.box([-0.74 + hR / 2, 2.4, z], [hR / 2, 0.47, 0.022], rC, { metal: 0.7, rough: 0.35, bev: 0.008 }); S.box([-0.74 + hR + 0.012, 2.4, z], [0.012, 0.45, 0.018], rL, { e: S.building ? 0 : 1.1, bev: 0.004 }); }
  /* the processor cooler: the stock fan, a tower of fins with heat pipes and a fan, or a pump with hoses to a radiator up top */
  const cy = 2.55, cz = -0.72, cC = hotC ? LAB3D_PAINT.bad : "alu";
  S.step("处理器散热器", "接着在 CPU 顶上挤一小粒导热硅脂，把散热器压上去，对角拧紧螺丝，风扇线插到主板上标着 CPU 风扇的插针；水冷的冷排装在机箱顶上，水管不要折。");
  if (p.cool === 0) { const prof = [[0, 0]]; for (let k = 0; k < 7; k++) prof.push([0.26, k * 0.036], [0.26, k * 0.036 + 0.02], [0.2, k * 0.036 + 0.022], [0.2, k * 0.036 + 0.034]); prof.push([0.26, 0.26], [0, 0.26]);
    S.lathe([-0.74, cy, cz], prof, cC, { axis: [1, 0, 0], seg: 40 }); L3d_fan(S, [-0.43, cy, cz], 0.24, "x", spin); }
  else if (p.cool === 1) { S.box([-0.71, cy, cz], [0.03, 0.2, 0.2], "copper", { bev: 0.01 });
    for (let k = 0; k < 4; k++) S.path([[-0.69, cy - 0.12 + k * 0.08, cz], [-0.5, cy - 0.12 + k * 0.08, cz], [-0.45, cy - 0.36 + k * 0.24, cz - 0.02], [0.2, cy - 0.36 + k * 0.24, cz - 0.02]], 0.022, "copper", { ov: false });
    for (let k = 0; k < 12; k++) S.box([-0.5 + k * 0.065, cy, cz], [0.006, 0.5, 0.19], cC, { bev: 0.002 }); S.box([0.24, cy, cz], [0.02, 0.52, 0.21], hotC ? LAB3D_PAINT.bad : white, { rough: 0.35 });
    for (let k = 0; k < 4; k++) S.rod([0.24, cy - 0.36 + k * 0.24, cz - 0.02], [0.27, cy - 0.36 + k * 0.24, cz - 0.02], 0.024, "chrome"); L3d_fan(S, [-0.15, cy, cz + 0.26], 0.42, "z", spin, { frame: true }); }
  else { S.box([-0.66, cy, cz], [0.09, 0.2, 0.2], [0.25, 0.25, 0.27], { bev: 0.05 }); S.rod([-0.56, cy, cz], [-0.555, cy, cz], 0.16, [0.25, 0.55, 0.9], { e: S.building ? 0 : 0.9, bev: 0 });
    S.box([0, 3.2, 0.05], [0.42, 0.1, 1.45], hotC ? LAB3D_PAINT.bad : [0.25, 0.25, 0.27], { bev: 0.02 }); for (let k = 0; k < 18; k++) S.box([0.43, 3.2, -1.3 + k * 0.155], [0.004, 0.08, 0.05], "alu", { bev: 0 });
    for (const dz of [-0.08, 0.08]) S.path(L3d_smooth([[-0.56, cy + 0.12, cz + dz], [-0.3, cy + 0.35, cz + dz], [-0.2, 2.95, 0.9 + dz * 2], [-0.25, 3.12, 1.45 + dz]], 5), 0.04, "rubber", { ov: false });
    for (const z of [-0.95, -0.05, 0.85]) L3d_fan(S, [0, 2.98, z], 0.4, "y", spin); }
  /* graphics card: shroud, heatsink, backplate and a light strip along the side; longer for a bigger card */
  const gy = 1.84, Lg = [0, 1.75, 2.15, 2.5][p.gpu], gth = 0.24 + 0.05 * p.gpu, gz0 = -1.62, gL = p.task === 1 && !cpuNeck && r.gpuFps < r.cpuFps ? [1, 0.65, 0.2] : [0.55, 0.75, 1], gC = white;
  S.step("显卡和电源线", "然后装显卡（配了的话）：对准主板上那条长插槽竖直压下去，咔一声扣上。再插电源线：主板的大插头、CPU 供电线、显卡供电线，每根都插到卡扣扣上，插松了会发热。", p.gpu > 0 ? { at: [-0.29, gy - gth / 2, gz0 + Lg / 2] } : {});
  if (p.gpu > 0) { const zc = gz0 + Lg / 2; S.box([-0.29, gy - 0.05, zc], [0.43, 0.045, Lg / 2], "alu", { bev: 0.01 }); S.box([-0.29, gy - 0.05 - gth / 2, zc], [0.4, gth / 2 - 0.05, Lg / 2 - 0.04], "alu", { tex: 1, color: [0.6, 0.61, 0.63] });
    S.box([-0.29, gy - gth + 0.02, zc], [0.44, 0.03, Lg / 2 + 0.01], gC, { rough: 0.35, bev: 0.02 }); S.box([0.15, gy - gth / 2, zc], [0.012, gth / 2, Lg / 2], gC, { rough: 0.35, bev: 0.008 });
    S.box([0.165, gy - gth / 2, zc], [0.004, 0.012, Lg / 2 - 0.08], gL, { e: S.building ? 0 : 1.0, bev: 0 }); S.box([-0.29, gy - 0.66 * gth, gz0 - 0.01], [0.44, gth * 0.66, 0.01], "steel", { bev: 0 });
    const nf = p.gpu >= 2 ? 3 : 2; for (let i = 0; i < nf; i++) L3d_fan(S, [-0.29, gy - gth + 0.0, gz0 + Lg * (i + 0.5) / nf], Math.min(0.38, Lg / nf / 2 - 0.04), "y", -spin * 1.3, { col: [0.2, 0.2, 0.21] }); }
  /* power cables: to the board, to the processor, to the graphics card; pulses show the power flowing */
  const cab1 = L3d_smooth([[0.3, 0.7, 0.45], [0.3, 1.25, 0.55], [-0.4, 2.0, 0.5], [-0.68, 2.25, 0.25]], 5), cab2 = L3d_smooth([[-0.3, 0.68, psZ + 0.2], [-0.6, 1.2, -1.55], [-0.68, 3.05, -1.55], [-0.7, 3.1, -1.25]], 5);
  const cab3 = p.gpu > 0 ? L3d_smooth([[0.2, 0.7, gz0 + Lg - 0.5], [0.25, 1.1, gz0 + Lg + 0.05], [0.0, gy + 0.08, gz0 + Lg - 0.15]], 5) : null;
  for (const c of cab3 ? [cab1, cab2, cab3] : [cab1, cab2]) L3P.wire(S, c, [0.14, 0.14, 0.15], 0.04);
  /* the glass side */
  S.step("玻璃侧板", "最后检查一遍：线都插紧了，机箱里没有掉进去的螺丝。然后把钢化玻璃侧板装上，四个角的手拧螺丝拧紧，玻璃边要轻拿轻放。");
  S.box([0.8, 1.71, 0], [0.006, 1.67, 1.67], "glass", { bev: 0.004 }); S.edges([0.8, 1.71, 0], [0.006, 1.67, 1.67], "glassedge", { a: 0.8 });
  S.step("开机", "一切装好，插上电源线，把电源开关拨到开，按下机箱的开机键。线上跑动的亮点是电在流，风扇转起来；处理器太热时上方会冒出红色波纹。");
  for (const c of cab3 ? [cab1, cab2, cab3] : [cab1, cab2]) L3d_flow(S, c, t, 0.15 + r.power / 900, over ? "bad" : "gold", 0.055, 2, 0.08);
  L3d_heat(S, [p.cool === 1 ? 0.0 : -0.4, cy + 0.6, cz], 0.6, (r.raw - 80) / 25, t, "bad");
  S.label([0.6, 0.45, psZ + hz * 0.3], "峰值 " + L3fmt(r.peak) + " / 电源 " + p.psu + " W", over ? "bad" : tight ? "gold" : "mint");
  S.label([p.cool === 1 ? 0.24 : -0.45, cy + 0.3, cz], "处理器 " + L3fmt(r.temp) + " °C" + (hotC ? " 降频" : ""), hotC ? "bad" : r.temp > 85 ? "gold" : "ink");
  const perf = p.task === 1 ? L3fmt(r.fps) + " 帧 " + (r.cpuFps < r.gpuFps ? "处理器在拖后腿" : "看显卡") : p.task === 3 ? (r.model ? "能跑约 " + L3fmt(r.model * 10) + " 亿参数" : "没有显卡 跑不快") : p.task === 2 ? "渲染速度 " + L3fmt(r.render) : "功耗 " + L3fmt(r.power) + " W";
  S.label(p.gpu > 0 ? [0.15, gy - gth / 2, gz0 + Lg * 0.75] : [-0.7, 2.4, -0.1], perf, cpuNeck || (p.task === 3 && !r.vram) ? "gold" : "blue");
  return { at: [0, 1.75, 0] }; } };

/* ---- a two-stage rocket flying its computed path to orbit, over a curved relief model of the Earth (a slice of a globe on
   a wooden block, launch site on the coast); the path is drawn as a thin line, the height exaggerated so it can be seen ---- */
/* smooth value noise for the map */
const L3d_vn = (x, z) => { const i = Math.floor(x), j = Math.floor(z), fx = x - i, fz = z - j, a = fx * fx * (3 - 2 * fx), b = fz * fz * (3 - 2 * fz);
  return L3d_hash(i, j) * (1 - a) * (1 - b) + L3d_hash(i + 1, j) * a * (1 - b) + L3d_hash(i, j + 1) * (1 - a) * b + L3d_hash(i + 1, j + 1) * a * b; };
const L3d_fbm = (x, z) => L3d_vn(x, z) * 0.55 + L3d_vn(x * 2.1 + 5.3, z * 2.1 + 1.7) * 0.3 + L3d_vn(x * 4.3 + 9.1, z * 4.3 + 3.3) * 0.15;
/* the colour of the map at (x, z): land at the launch site, sea downrange, a few islands, clouds */
function L3d_mapCol(x, z) { const coast = -3.1 + (L3d_fbm(0.7, z * 0.9) - 0.5) * 1.6 + (L3d_vn(3.3, z * 3) - 0.5) * 0.25, isl = L3d_fbm(x * 1.2 + 20, z * 1.2), land = x < coast || isl > 0.7, g = L3d_fbm(x * 3.1, z * 3.1);
  let c = land ? L3d_lerp([0.24, 0.34, 0.17], [0.52, 0.46, 0.32], L3d_cl((g - 0.35) * 2.2, 0, 1)) : L3d_lerp([0.13, 0.33, 0.46], [0.07, 0.2, 0.36], L3d_cl((x - coast) / 2.5, 0, 1) * (0.8 + 0.4 * g));
  if (!land && (x - coast < 0.18 || isl > 0.66)) c = [0.25, 0.48, 0.52]; const cl = L3d_fbm(x * 1.6 + 7, z * 3.2 + 2) * 0.7 + L3d_vn(x * 5 + 1, z * 9) * 0.3;
  return L3d_lerp(c, [0.9, 0.91, 0.93], L3d_cl((cl - 0.6) * 5, 0, 0.92)); }
/* a two-stage rocket with its tail at `tail`, pointing along d (in the x-y plane): first stage with fins and three engines
   (when `first`), black interstage, second stage, fairing; a flame from the engines when burning, wider high up. `part`
   draws one piece only, as it is stacked: 1 the first stage, 2 the interstage and second stage, 3 the fairing, 4 the flame */
function L3d_rocket(S, tail, d, L, first, burn, t, plume, paint, part = 0) { const K = L.k, rr = 0.065 * K, at = s => [tail[0] + d[0] * s, tail[1] + d[1] * s, tail[2]], back = [-d[0], -d[1], 0], nrm = [d[1], -d[0], 0], th = Math.atan2(-d[0], d[1]), o = { axis: d, seg: 32, rough: 0.35 };
  const s0 = first ? L.l1 : 0, bell = [[0.4, 0], [0.47, 0.4], [0.65, 1.3], [0.9, 2.5], [1, 3]].map(q => [q[0] * 0.031 * K, q[1] * 0.031 * K]), all = !part;
  if ((all || part === 1) && first) { S.lathe(tail, [[0, 0], [rr * 0.92, 0], [rr, 0.02 * K], [rr, L.l1]], paint, o); for (const k of [0.25, 0.55]) S.lathe(at(L.l1 * k), [[rr * 1.003, 0], [rr * 1.003, 0.025 * K]], [0.15, 0.15, 0.16], o);
    for (let k = 0; k < 4; k++) { const a = k * Math.PI / 2, off = [nrm[0] * Math.cos(a) * rr * 1.9, nrm[1] * Math.cos(a) * rr * 1.9, Math.sin(a) * rr * 1.9], c = L3d_add(at(0.08 * K), off);
      S.box(c, k % 2 ? [0.006 * K, 0.07 * K, rr * 0.95] : [rr * 0.95, 0.07 * K, 0.006 * K], [0.2, 0.2, 0.21], { rz: th }); }
    for (let k = 0; k < 3; k++) { const a = k * 2.094 + 0.5, b = L3d_add(tail, [nrm[0] * Math.cos(a) * rr * 0.45, nrm[1] * Math.cos(a) * rr * 0.45, Math.sin(a) * rr * 0.45]);
      S.lathe(b, bell, [0.38, 0.32, 0.29], { axis: back, seg: 20, metal: 0.8, rough: 0.4 }); } }
  if (all || part === 2) { if (!first) S.lathe(at(0), bell.map(q => [q[0] * 1.7, q[1] * 1.75]), [0.42, 0.34, 0.3], { axis: back, seg: 24, metal: 0.8, rough: 0.35 });
    S.lathe(at(s0), [[rr, 0], [rr, 0.07 * K]], "carbon", o); S.lathe(at(s0 + 0.07 * K), [[rr, 0], [rr, L.l2]], paint, o); }
  if (all || part === 3) { const f = L.l3, fp = [[rr, 0], [rr * 1.12, 0.03 * K], [rr * 1.12, f * 0.42]]; for (let k = 1; k <= 6; k++) { const a = k / 6 * Math.PI / 2; fp.push([rr * 1.12 * Math.cos(a), f * 0.42 + f * 0.58 * Math.sin(a)]); }
    S.lathe(at(s0 + 0.07 * K + L.l2), fp, paint, o); }
  if ((all || part === 4) && burn) L3P.flame(S, L3d_add(tail, L3d_sc(back, (first ? 0.09 : 0.16) * K)), back, (first ? 0.36 : 0.28) * K * (1 + plume * 0.8), (first ? 0.05 : 0.035) * K * (1 + plume * 2.2), t, [1, 0.55, 0.2]); }
LAB3D.launch = { cam: { d: 11, yaw: 0.36, pitch: 0.2 }, build(p, t, S, M) {
  const r = L3d_memo("launch" + [p.twr, p.isp1, p.isp2, p.frac, p.split, p.turn], () => { const o = L3d_lm(M).launch(p.twr, p.isp1, p.isp2, p.frac / 100, p.split / 100, p.turn), xs = o.pts.map(q => q[0]), hs = o.pts.map(q => q[1]);
    let iq = 0, qm = -1; for (let j = 1; j < o.pts.length - 1; j++) { const v = Math.hypot(o.pts[j][0] - o.pts[j - 1][0], o.pts[j][1] - o.pts[j - 1][1]) * 500, q = 0.6125 * Math.exp(-o.pts[j][1] / 8) * v * v; if (q > qm) { qm = q; iq = j; } }
    return { o, iq, xm: Math.max(300, ...xs) * 1.05, ym: Math.max(250, ...hs) * 1.1 }; }), o = r.o, broke = o.maxq > 60000, good = o.orbit && !broke;
  const sx = 7.8 / r.xm, vs = 4.2 / r.ym, drop = x => Math.pow(x / sx, 2) / (2 * 6371) * vs, yc = 0.35 + drop(4.6), sf = x => yc - drop(x), P = q => { const X = -3.9 + q[0] * sx; return [X, sf(X) + q[1] * vs, 0]; }, m1 = Math.max(0, 1 - p.frac / 100 - p.split / 100);
  S.floor(6.2, 0);
  /* the relief model: the map on top, wooden sides */
  S.step("地球模型", "先把这块地球模型放在台上：左边是发射场所在的陆地，右边是大海和云，弧形的面就是地球表面的弯曲，四周包着木头边。");
  S.mesh([0, 0, 0], L3d_skin("map" + r.xm.toFixed(1) + ":" + r.ym.toFixed(1), (u, v) => { const x = -4.6 + 9.2 * u; return [x, sf(x), -1.9 + 3.8 * v]; }, 150, 44, q => L3d_mapCol(q[0], q[2])), [1, 1, 1], { rough: 0.6 });
  for (const z of [-1.9, 1.9]) S.param([0, 0, z], (u, v) => { const x = -4.6 + 9.2 * u; return [x, v * sf(x), 0]; }, 23, 1, "wood", { key: "L3d_eside" + yc.toFixed(3) + ":" + r.xm.toFixed(0) });
  for (const x of [-4.6, 4.6]) S.box([x, sf(x) / 2, 0], [0.006, sf(x) / 2, 1.9], "wood", { bev: 0.004 });
  /* the edge of space (100 km), drawn once it flies */
  const kar = []; for (let k = 0; k <= 24; k++) { const x = -4.6 + 9.2 * k / 24; kar.push([x, sf(x) + 100 * vs, 0]); }
  const n = o.pts.length, line = o.pts.map(P), pad = P([0, 0]), col = good ? "mint" : o.escape ? "gold" : "bad";
  /* the launch pad: a concrete pad and a service tower */
  S.step("发射台", "再在海岸边装好发射台：一块水泥平台，旁边立着钢架服务塔，塔上一层层红色平台是工人上下火箭用的。");
  S.box([pad[0], pad[1] + 0.02, 0], [0.4, 0.02, 0.4], "concrete", { bev: 0.01 }); for (const [dx, dz] of [[-0.34, -0.08], [-0.2, -0.08], [-0.34, 0.08], [-0.2, 0.08]]) S.rod([pad[0] + dx, pad[1], dz], [pad[0] + dx, pad[1] + 1.8, dz], 0.011, "steel");
  for (let k = 1; k <= 7; k++) S.box([pad[0] - 0.27, pad[1] + k * 0.25, 0], [0.075, 0.008, 0.09], [0.72, 0.3, 0.2], { bev: 0 });
  const K = 1.45, L = { k: K, l1: (0.45 + 0.65 * m1) * K, l2: (0.16 + 0.9 * p.split / 100) * K, l3: (0.14 + 1.6 * p.frac / 100) * K }, Lall = L.l1 + 0.07 * K + L.l2 + L.l3, white = [0.9, 0.9, 0.88];
  let sepI = -1; for (const [x, y] of o.events) { let best = Infinity; o.pts.forEach((q, i) => { const d = Math.hypot(q[0] - x, q[1] - y); if (d < best) { best = d; sepI = i; } }); }
  /* where the rocket is now: standing on the pad when it cannot go, else along its path (on the pad at the start) */
  const onPad = o.fail === "twr" || o.fail === "mass", burn = o.fail === "twr";
  let end = 0, i = 0, j = 0, first = true, lift = 0, pl = 0, wreck = false, rk = null;
  const dirAt = k => { const a = line[Math.max(0, k - 1)], b = line[Math.min(n - 1, k + 1)], d = [b[0] - a[0], b[1] - a[1], 0], l = Math.hypot(d[0], d[1]); return l > 1e-6 ? [d[0] / l, d[1] / l, 0] : [0, 1, 0]; };
  if (onPad) rk = [[pad[0], pad[1] + 0.17, 0], [0, 1, 0], true, burn, 0, white];
  else { end = broke ? Math.max(1, r.iq) : n - 1; const u = Math.min(1, (t % 9) / 7.5); i = Math.min(n - 1, Math.floor(u * (n - 1))); j = Math.min(i, end);
    first = sepI < 0 || j < sepI; lift = j === 0 ? 0.17 : Math.max(0, pad[1] + 0.17 - line[j][1]) * (1 - Math.min(1, j / 3)); pl = L3d_cl(o.pts[j][1] / 120, 0, 1); wreck = broke && i > end;
    if (!wreck) rk = [[line[j][0], line[j][1] + lift, 0], dirAt(j), first, j < n - 1, pl, broke ? [0.9, 0.86, 0.82] : white]; }
  const rocket = part => { if (rk) L3d_rocket(S, rk[0], rk[1], L, rk[2], rk[3], t, rk[4], rk[5], part); };
  S.step("一级火箭", "接着用吊车把一级火箭竖起来，稳稳立在发射台正中：三台发动机的喷口朝下，四片尾翼对齐，再用夹具夹住。");
  rocket(1);
  S.step("二级火箭", "然后把二级火箭吊到一级的头上，中间黑色的一段叫级间段，对准以后一圈螺栓拧紧。二级要等一级烧完、分离以后才点火。");
  rocket(2);
  S.step("整流罩", "最后把装着卫星的整流罩扣在最上面，尖头朝天。它护着卫星穿过大气层，飞出大气以后就分成两半抛掉。");
  rocket(3);
  /* lift-off: the flame, the path (dim ahead, bright where the rocket has been), the stage falling away, the readings */
  S.step("点火发射", "人员全部撤离，倒计时归零，点火发射！火箭先竖直往上，再慢慢转向水平；亮线是它飞过的路线，上面那条暗线是一百公里高的太空边界，高度画得夸张了。");
  rocket(4); S.path(kar, 0.01, "dim", { a: 0.45 });
  let tag = [0, 2, 0];
  if (onPad) { if (burn) L3d_smoke(S, [pad[0], pad[1] + 0.05, 0], [1.2, 0.25, 0.5], t, 5, 0.32, 0.5);
    tag = [pad[0] + 0.3, pad[1] + Lall + 0.4, 0]; }
  else { if (line.length > 1) { S.path(line.slice(0, end + 1), 0.018, col, { a: 0.35 }); if (j > 0) S.path(line.slice(0, j + 1), 0.022, col, { fade: 1 }); if (broke && end < n - 1) S.path(line.slice(end), 0.012, "dim", { a: 0.2 }); }
    if (wreck) { const k = i - end, bp = line[end], d0 = dirAt(end); for (const [m, off, spn] of [[0, -0.5, 1], [1, 0.3, -1.3], [2, 0.8, 0.8]]) { const a = Math.atan2(d0[1], d0[0]) + spn * k * 0.08, d = [Math.cos(a), Math.sin(a), 0], c = [bp[0] + d0[0] * (off + k * 0.02 * (2 - m)), bp[1] + d0[1] * off - 0.002 * k * k * (m + 1) * 0.3, (m - 1) * k * 0.015];
        if (c[1] > sf(c[0]) + 0.05) S.lathe(c, m === 0 ? [[0, 0], [0.065 * K, 0], [0.065 * K, L.l1 * 0.6]] : m === 1 ? [[0.065 * K, 0], [0.065 * K, L.l2]] : [[0.07 * K, 0], [0.072 * K, L.l3 * 0.5], [0, L.l3]], m === 1 ? white : m === 0 ? [0.82, 0.8, 0.78] : white, { axis: d, seg: 24, rough: 0.4 }); }
      if (k < 25) { L3P.flame(S, bp, [0, 1, 0], 0.5 * (1 - k / 25), 0.25 * (1 - k / 30), t, [1, 0.5, 0.18]); } L3d_smoke(S, bp, [0.5, 0.4, 0.3], t, 4, 0.35, 0.4); }
    else if (j < 6) L3d_smoke(S, [pad[0], pad[1] + 0.05, 0], [0.8, 0.2, 0.5], t, 3, 0.2, 0.6);
    if (!first && sepI > 0 && !wreck) { const k = j - sepI, sp = line[sepI], v = [line[sepI][0] - line[sepI - 1][0], line[sepI][1] - line[sepI - 1][1]], c = [sp[0] + v[0] * k * 0.5, sp[1] + v[1] * k * 0.5 - 0.0035 * k * k, 0.0];
      if (c[1] > sf(c[0]) + 0.05) { const a = Math.atan2(v[1], v[0]) - Math.PI / 2 + k * 0.06, d = [-Math.sin(a), Math.cos(a), 0]; S.lathe(c, [[0, 0], [0.06 * K, 0], [0.065 * K, 0.02], [0.065 * K, L.l1]], white, { axis: d, seg: 24, rough: 0.4 }); } }
    if (sepI > 0) S.ring(line[sepI], 0.07, 0.008, "hot", { axis: "z", n: 20, a: 0.8 });
    const e = broke ? line[end] : line[n - 1]; tag = [Math.min(3.2, e[0]), e[1] + 0.5, 0]; }
  const res = o.fail === "twr" ? "没有离开发射台" : o.fail === "mass" ? "一级没有燃料" : broke ? "动压太大 解体" : o.fail === "crash" ? "坠回地面" : o.escape ? "飞离地球 " + L3fmt(o.v / 1000) + " km/s" : o.orbit ? "入轨 " + L3fmt(o.v / 1000) + " km/s" : "没入轨 " + L3fmt(o.v / 1000) + " km/s";
  S.label(tag, res, good ? "mint" : o.escape ? "gold" : "bad");
  S.label(n > 2 && !o.fail.match(/twr|mass/) ? line[r.iq] : [pad[0], pad[1] + 0.6, 0], "最大动压 " + L3fmt(o.maxq / 1000) + " kPa", broke ? "bad" : "gold");
  S.label(kar[21], "100 km", "dim");
  return { at: [0.2, 2.1, 0] }; } };

/* ---- an airliner climbing away over its runway: a white fuselage, swept tapered wings with a real airfoil, engines under
   the wings (a propeller on a light plane), a coloured tail; the take-off roll marked on the runway ---- */
/* a wing (or tail) as a surface: root chord cr, tip chord ct, span, sweep and dihedral (radians), thickness tc; LE toward +x,
   span along +z (side 1), −z (side −1) or +y (a fin); NACA-like section, closed at the tip */
function L3d_wing(cr, ct, span, sweep, dih, tc, side) { return (u, v) => { const ch = cr + (ct - cr) * u, th = 2 * Math.PI * v, x = 0.5 * (1 + Math.cos(th)), sx = Math.sqrt(Math.max(0, x)),
  half = (u >= 0.999 ? 0.15 : 1) * 5 * (tc - 0.03 * u) * (0.2969 * sx - 0.126 * x - 0.3516 * x * x + 0.2843 * x * x * x - 0.1015 * x * x * x * x), y = (Math.sin(th) >= 0 ? 1 : -1) * half * ch + 0.015 * ch * Math.sin(Math.PI * x);
  const X = -u * span * Math.tan(sweep) + ch * (0.25 - x) - cr * 0.25 + cr * 0.25; return side === 0 ? [X, u * span, y] : [X, y + u * span * Math.tan(dih), side * u * span]; }; }
LAB3D.aircraft = { cam: { d: 10.5, yaw: 0.55, pitch: 0.42 }, build(p, t, S, M) {
  const r = L3d_lm(M).aircraft(p.m, p.S, p.AR, p.T, p.fuel / 100, p.h, p.cl), Lf = 9 * Math.cbrt(p.m), b = Math.sqrt(p.AR * p.S), c = p.S / b, s = 6.2 / Math.max(Lf, b);
  const noRoll = !isFinite(r.roll), ceiling = r.tAlt < r.drag, longRoll = r.roll > 4000, fast = r.mach > 0.85, engBad = noRoll || ceiling, ground = noRoll || longRoll;
  const L = Lf * s, D = Math.max(0.1, Lf / 10 * s), R = D / 2, sw = L3d_cl((r.mach - 0.45) * 1.2, 0.03, 0.55), hs = b / 2 * s, cs = c * s, lam = p.m < 3 ? 0.6 : 0.3, cr = 2 * cs / (1 + lam), ct = cr * lam;
  const ne = p.m >= 300 ? 4 : p.m < 3 ? 0 : 2, white = [0.92, 0.93, 0.94], tailC = [0.14, 0.28, 0.6], q = v => +v.toFixed(3);
  /* where the plane is: climbing out past the end of the runway, or still on the runway when it cannot get off; while it is
     being put together it stands on its wheels at the start of the runway */
  const rest = ground || S.building, gearH = R * 1.5, pc = ground ? [noRoll ? -4.3 + L * 0.55 : 4.3 - L * 0.5, R + gearH, 0] : S.building ? [-4.3 + L * 0.55, R + gearH, 0] : [1.4, 2.3 + 0.06 * Math.sin(t * 1.3), 0], pitch = rest ? 0 : 0.13, cp = Math.cos(pitch), spn = Math.sin(pitch);
  const T = v => [pc[0] + v[0] * cp - v[1] * spn, pc[1] + v[0] * spn + v[1] * cp, pc[2] + v[2]], dirX = [cp, spn, 0], rot = { rz: pitch };
  S.floor(6.5, 0);
  /* the runway: asphalt, edge lines, centre line, threshold stripes */
  S.step("跑道", "先铺好跑道：灰色的沥青道面，两边是白色边线，中间是一段一段的中线，两头画着白色的入口条纹。");
  S.box([0, 0.012, 0], [4.5, 0.012, 0.5], "concrete", { color: [0.27, 0.27, 0.28], bev: 0.006 });
  for (const z of [-0.44, 0.44]) S.box([0, 0.026, z], [4.4, 0.002, 0.012], [0.9, 0.9, 0.88], { bev: 0 });
  for (let k = 0; k < 14; k++) S.box([-3.6 + k * 0.56, 0.026, 0], [0.16, 0.002, 0.012], [0.9, 0.9, 0.88], { bev: 0 });
  for (const x of [-4.3, 4.3]) for (let k = 0; k < 6; k++) S.box([x, 0.026, -0.36 + k * 0.144], [0.11, 0.002, 0.035], [0.9, 0.9, 0.88], { bev: 0 });
  /* the take-off roll: 4000 m of runway is the whole strip */
  const lr = noRoll ? 8.8 : Math.min(r.roll, 4400) / 4000 * 8.8, rC = noRoll || longRoll ? "bad" : r.roll > 2500 ? "gold" : "mint", xl = -4.4 + lr;
  /* fuselage: round nose, straight cabin, a tail cone that sweeps up; the wheels down under it when it is still on the ground */
  S.step("机身", "再把机身摆上去：机头、客舱、尾锥几段对接成一整根，一圈圈铆牢，两侧是一排舷窗。起落架装在机身下面，飞起来以后就收进去。");
  const xw = 0.06 * L + cr * 0.3, wy = -R * 0.55, wC = white;
  const ln = 1.7 * D, lt = 3.3 * D, body = (u, v) => { const x = -L / 2 + u * L, ph = 2 * Math.PI * v; let rr = R, yc = 0;
    if (x > L / 2 - ln) { const f = (x - L / 2 + ln) / ln; rr = R * Math.sqrt(Math.max(0, 1 - f * f)); yc = -0.12 * R * f * f; } else if (x < -L / 2 + lt) { const f = (-L / 2 + lt - x) / lt; rr = R * (1 - 0.86 * Math.pow(f, 1.4)); yc = 0.5 * R * Math.pow(f, 1.6); }
    return [x, yc + rr * 1.04 * Math.sin(ph), rr * Math.cos(ph)]; };
  S.param(T([0, 0, 0]), body, 40, 24, white, { key: "L3d_fus" + q(L) + ":" + q(D), wrapV: true, rough: 0.28, ...rot });
  for (const sd of [-1, 1]) { S.box(T([0.02 * L, R * 0.3, sd * R * 0.955]), [(L - ln - lt) / 2, R * 0.055, 0.003], [0.14, 0.16, 0.2], { ...rot, bev: 0 }); S.box(T([0.02 * L, R * 0.05, sd * R * 1.0]), [(L - ln - lt) / 2, R * 0.04, 0.003], tailC, { ...rot, bev: 0 }); }
  S.blob(T([L / 2 - ln * 0.5, R * 0.35, 0]), [ln * 0.22, R * 0.3, R * 0.74], [0.1, 0.12, 0.15], { ...rot, rough: 0.05 });
  /* wheels down when it is still on the ground */
  if (rest) for (const [x, z, n] of [[L / 2 - ln * 1.2, 0, 1], [xw - cr * 0.3, R * 1.1, 2], [xw - cr * 0.3, -R * 1.1, 2]]) { S.rod(T([x, -R * 0.6, z]), T([x, -R - gearH + 0.05, z]), 0.018, "steel");
    for (let k = 0; k < n; k++) { const zz = z + (k - (n - 1) / 2) * 0.12 + (n === 1 ? 0 : 0); S.rod(T([x, -R - gearH + gearH * 0.45, zz - 0.04]), T([x, -R - gearH + gearH * 0.45, zz + 0.04]), gearH * 0.45, "tire"); } }
  /* wings: span = √(aspect ratio × area), chord = area ÷ span, swept back more for a faster cruise */
  S.step("机翼", "接着把左右两片机翼装到机身中段的两侧，翼根和机身对接的螺栓一颗颗拧紧。机翼越细长，飞起来越省油。", { at: T([xw - (hs - R * 0.6) * 0.5 * Math.tan(sw) + cr * 0.1, wy, R * 0.6 + (hs - R * 0.6) * 0.5]) });
  for (const sd of [-1, 1]) S.param(T([xw, wy, sd * R * 0.6]), L3d_wing(cr, ct, hs - R * 0.6, sw, 0.08, 0.13, sd), 14, 22, wC, { key: "L3d_wing" + [q(cr), q(ct), q(hs), q(sw), sd], wrapV: true, rough: 0.3, ...rot });
  if (p.m >= 3) for (const sd of [-1, 1]) { const tip = [xw - (hs - R * 0.6) * Math.tan(sw) + cr * 0.25 - ct * 0.3, wy + (hs - R * 0.6) * Math.tan(0.08), sd * (hs - 0.004)]; S.box(T(L3d_add(tip, [0, ct * 0.35, 0])), [ct * 0.3, ct * 0.38, 0.006], tailC, { rz: pitch + 0.0, ry: 0 }); }
  /* tailplane and fin */
  const xt = -L / 2 + lt * 0.42, yt = R * 0.42, hc = cr * 0.48;
  S.step("尾翼", "然后在机尾装上左右两片水平尾翼和一片竖着的垂直尾翼。它们像箭尾的羽毛，让飞机飞得稳，还能抬头、低头和转弯。");
  for (const sd of [-1, 1]) S.param(T([xt, yt, sd * R * 0.2]), L3d_wing(hc, hc * 0.4, hs * 0.33, sw + 0.08, 0.1, 0.1, sd), 8, 16, white, { key: "L3d_ht" + [q(hc), q(hs), q(sw), sd], wrapV: true, rough: 0.3, ...rot });
  S.param(T([xt + hc * 0.1, yt + R * 0.3, 0]), L3d_wing(hc * 1.25, hc * 0.5, hs * 0.36, sw + 0.18, 0, 0.1, 0), 8, 16, tailC, { key: "L3d_vt" + [q(hc), q(hs), q(sw)], wrapV: true, rough: 0.3, ...rot });
  /* engines: size from the thrust each one gives (fan about 0.18 × √kN metres across), fan blades turning; a propeller on a light plane */
  const eC = engBad ? LAB3D_PAINT.bad : [0.86, 0.87, 0.88], fE = (ne === 4 ? 0.3 : 0.35) * (hs - R * 0.6), hot = [];
  S.step("发动机", "再把发动机挂到机翼下面的吊挂上，前面一圈是风扇叶片，螺栓、油管和电线都要接好；小飞机则是在机头装上螺旋桨。", { at: ne === 0 ? T([L / 2, 0, 0]) : T([xw - fE * Math.tan(sw) + cr * 0.25, wy + fE * Math.tan(0.08) - R * 0.3, R * 0.6 + fE]) });
  if (ne === 0) L3P.prop(S, T([L / 2 + 0.02, -0.06 * R, 0]), Math.max(0.25, D * 0.9), t * 30, 2, [0.42, 0.42, 0.44], dirX);
  else { const dE = Math.max(0.06, 0.18 * Math.sqrt(p.T / ne) * s), lE = dE * 2.1, spans = ne === 4 ? [0.3, 0.6] : [0.35];
    for (const sd of [-1, 1]) for (const f of spans) { const span = f * (hs - R * 0.6), le = xw - span * Math.tan(sw) + cr * 0.25 + (ct - cr) * f * 0.25, y = wy + span * Math.tan(0.08) - dE * 0.62, z = sd * (R * 0.6 + span), x0 = le + lE * 0.55;
      const prof = [[dE * 0.44, 0], [dE * 0.5, lE * 0.04], [dE * 0.52, lE * 0.25], [dE * 0.48, lE * 0.7], [dE * 0.36, lE], [dE * 0.3, lE * 1.02]];
      S.lathe(T([x0, y, z]), prof, eC, { axis: L3d_sc(dirX, -1), seg: 36, rough: 0.3 }); S.lathe(T([x0 - lE * 1.0, y, z]), [[dE * 0.26, 0], [dE * 0.1, lE * 0.22], [0, lE * 0.26]], [0.5, 0.48, 0.46], { axis: L3d_sc(dirX, -1), metal: 0.7, rough: 0.4 });
      S.rod(T([x0 - lE * 0.05, y, z]), T([x0 - lE * 0.07, y, z]), dE * 0.45, [0.08, 0.08, 0.09], { bev: 0 }); S.mesh(T([x0 - lE * 0.04, y, z]), L3d_rotor(dE * 0.43, dE * 0.12, 18, t * 40 * sd), [0.55, 0.56, 0.58], { axis: dirX, metal: 0.8, rough: 0.35 });
      S.cone(T([x0 - lE * 0.04, y, z]), T([x0 + dE * 0.12, y, z]), dE * 0.12, "chrome"); S.box(T([le - lE * 0.1, y + dE * 0.45, z]), [lE * 0.35, dE * 0.12, dE * 0.06], white, { ...rot, bev: dE * 0.04 });
      if (!ground) hot.push([T([x0 - lE * 1.4, y - dE * 0.2, z]), dE * 1.4]); } }
  /* take-off: the roll marked on the runway, hot air behind the engines, shock lines on a wing that is too fast */
  S.step("起飞", "最后发动机推到起飞推力，飞机在跑道上加速、抬头离地。跑道上的彩色线是滑跑用掉的长度，发动机后面的波纹是喷出的热气。");
  S.path([[-4.4, 0.04, 0.22], [xl, 0.04, 0.22]], 0.02, rC); S.path([[xl, 0.04, 0.22], [xl, 0.45, 0.22]], 0.012, rC, { a: 0.8 });
  for (const [c, w] of hot) L3d_heat(S, c, w, 0.6, t, "hot");
  if (fast && !rest) for (const sd of [-1, 1]) { const pts = []; for (let k = 0; k <= 8; k++) { const f = 0.1 + 0.8 * k / 8, span = f * (hs - R * 0.6), ch = cr + (ct - cr) * f; pts.push(T([xw - span * Math.tan(sw) + ch * 0.25 - ch * 0.55 + cr * 0.0, wy + span * Math.tan(0.08) + ch * 0.1, sd * (R * 0.6 + span)])); } S.path(pts, 0.012, "blue", { a: 0.8 }); }
  S.label(T([0, R * 1.1, 0]), "航程 " + L3fmt(r.range) + " km", "gold");
  S.label([L3d_cl(xl, -4.2, 4.2), 0.06, 0.22], noRoll ? "推力不够 离不了地" : "滑跑 " + L3fmt(r.roll) + " m" + (longRoll ? " 跑道不够" : ""), rC);
  const wl = T([xw - hs * 0.55 * Math.tan(sw), wy, -hs * 0.55]);
  S.label(wl, ceiling ? "推力不够 飞不到 " + L3fmt(p.h) + " km" : fast ? L3fmt(r.mach) + " 倍声速 太快" : "升阻比 " + L3fmt(r.ld), ceiling ? "bad" : fast ? "gold" : "ink");
  return { at: [0.4, ground ? 0.6 : 1.3, 0] }; } };

/* ---- a person walking on a treadmill in a powered leg exoskeleton, with a pack on the back: white shells and aluminium
   struts down the outside of each leg, a motor and its gearbox at the hip and at the knee, padded cuffs round thigh and
   shin, a hip belt carrying the battery, the pack riding on a frame down to the belt; the help each joint motor gives is
   drawn as a thin arc. The legs swing with the walking speed and the belt runs at that speed under the feet ---- */
LAB3D.exosuit = { cam: { d: 7.6, yaw: -0.5, pitch: 0.16 }, build(p, t, S, M) {
  const r = L3d_lm(M).exosuit(p.load, p.body, p.assist / 100, p.tq, p.ratio, p.bat, p.suit, p.v);
  const slowJ = r.wCan < r.wNeed, worse = r.saving < 0, weakM = r.can < r.want * 0.99, shortB = r.hours < 1.5;
  /* while the suit is being put on, the person stands still with straight legs */
  const h = 3.0, yD = 0.22, sv = Math.sqrt(p.v / 5), ph = t * 2 * Math.PI * 0.8 * sv, amp = S.building ? 0 : Math.min(0.6, 0.32 * sv), kb = q => S.building ? 0.06 : 0.12 + 0.55 * Math.max(0, Math.sin(q + 1.7)) * sv;
  const dir = a => [Math.sin(a), -Math.cos(a)], hipY = 0.53 * h, lean = 0.04 + Math.min(0.12, p.load / 500), up = [Math.sin(lean), Math.cos(lean)], back = [-Math.cos(lean), Math.sin(lean)];
  /* each leg from the same angles the mannequin uses: hip, knee and ankle points (z +1 is the left leg) */
  const legs = [[1, ph], [-1, ph + Math.PI]].map(([z, q]) => { const a = amp * Math.sin(q), k = kb(q), hip = [0, hipY - 0.02 * h, z * 0.055 * h], d1 = dir(a), d2 = dir(a - k);
    const knee = [hip[0] + d1[0] * 0.245 * h, hip[1] + d1[1] * 0.245 * h, hip[2]], ank = [knee[0] + d2[0] * 0.245 * h, knee[1] + d2[1] * 0.245 * h, hip[2]]; return { z, a, k, hip, knee, ank, d1, d2, w: Math.cos(q) }; });
  const y0 = yD - Math.min(...legs.map(g => g.ank[1] - 0.047 * h)), W = v => [v[0], v[1] + y0, v[2]];
  S.floor(4.2, 0);
  /* the treadmill: base, running belt with its ribs moving back at the walking speed, foot rails, motor hood, uprights, console */
  S.step("跑步机", "先把跑步机放稳在平地上：下面是底座和黑色跑带，两边是踏板，前头是电机罩、扶手和控制面板。", { at: [0.3, yD, 0] });
  const vb = p.v / 3.6 * h / 1.75, grey = [0.5, 0.51, 0.54], white = [0.88, 0.89, 0.9];
  S.box([0, yD - 0.1, 0], [1.56, 0.08, 0.5], grey, { rough: 0.45, bev: 0.04 }); S.box([0, yD - 0.012, 0], [1.44, 0.012, 0.4], [0.27, 0.27, 0.29], { rough: 0.85, bev: 0.008 });
  for (let k = 0; k < 12; k++) { const x = ((k * 0.24 - t * vb) % 2.88 + 2.88) % 2.88 - 1.44; S.box([x, yD + 0.001, 0], [0.007, 0.002, 0.39], [0.38, 0.38, 0.4], { bev: 0 }); }
  for (const z of [-0.46, 0.46]) S.box([0, yD - 0.005, z], [1.5, 0.022, 0.056], "alu", { bev: 0.01 });
  S.box([1.72, yD - 0.03, 0], [0.18, 0.12, 0.5], white, { rough: 0.35, bev: 0.07 });
  for (const z of [-0.43, 0.43]) { S.rod([1.74, yD + 0.05, z], [1.52, yD + 1.56, z], 0.04, "alu"); S.rod([1.5, yD + 1.42, z * 1.16], [0.95, yD + 1.38, z * 1.16], 0.026, "alu"); S.rod([0.95, yD + 1.38, z * 1.16], [0.95, yD + 1.3, z * 1.16], 0.026, [0.25, 0.25, 0.27], { rough: 0.8 }); }
  S.box([1.52, yD + 1.62, 0], [0.07, 0.15, 0.48], white, { rz: -0.55, rough: 0.35, bev: 0.04 }); S.box([1.47, yD + 1.6, 0], [0.012, 0.1, 0.28], [0.12, 0.3, 0.42], { rz: -0.55, e: 0.6, rough: 0.1, bev: 0.006 });
  /* the person: a plain grey mannequin, leaning a little into the load, arms swinging against the legs */
  const sk = [0.74, 0.73, 0.71], pose = { hipL: legs[0].a, kneeL: legs[0].k, hipR: legs[1].a, kneeR: legs[1].k, shL: -0.7 * amp * Math.sin(ph), shR: 0.7 * amp * Math.sin(ph), elL: 0.3, elR: 0.3, lean };
  S.step("试穿的人", "再请试穿的人站到跑步机上，站直，两脚分开和肩差不多宽。这里用一个灰色的人体模型代替真人。");
  const per = L3P.person(S, [0, y0, 0], h, pose, sk);
  /* the frame: shells and struts red when the suit costs more than it saves */
  const shell = worse ? LAB3D_PAINT.bad : white, motorC = weakM ? [0.85, 0.56, 0.16] : [0.82, 0.83, 0.85], gearC = slowJ ? LAB3D_PAINT.bad : "titanium", strap = [0.34, 0.36, 0.4], aC = slowJ ? "bad" : weakM ? "gold" : "mint";
  /* hip belt round the pelvis, a back plate with the battery, two frame tubes up to the pack */
  S.step("腰带和背板", "接着给他系上髋部腰带，松紧以能塞进一根手指为准；腰后是一块碳纤维背板，外骨骼的力都从这里传到身体上。");
  S.lathe(W([0, hipY - 0.01 * h, 0]), [[1, -0.032 * h], [1.03, 0], [1, 0.032 * h]], strap, { s: [0.108 * h, 1, 0.132 * h], seg: 40, rough: 0.85 });
  S.box(W([-0.115 * h, hipY, 0]), [0.012 * h, 0.06 * h, 0.09 * h], "carbon", { bev: 0.006 * h });
  const bh = (0.03 + p.bat / 1500 * 0.06) * h, bat = W([-0.15 * h, hipY - 0.005 * h, 0]);
  S.step("电池", "然后把电池插进背板后面的电池仓，推到听见咔一声锁住。插电池之前，先确认外骨骼的总开关是关着的。");
  S.box(bat, [0.024 * h, bh, 0.075 * h], [0.72, 0.73, 0.76], { rough: 0.4, bev: 0.008 * h });
  const chest = [up[0] * 0.24 * h, hipY + up[1] * 0.24 * h], packF = v => W([chest[0] + back[0] * v[0] + up[0] * v[1], chest[1] + back[1] * v[0] + up[1] * v[1], v[2]]);
  /* each leg: hip motor and gearbox, thigh shell and strut, padded thigh cuff, knee motor and gearbox, shin strut and cuff,
     ankle hinge and a carbon foot plate */
  const act = (c, z, R0, sd) => { S.rod(W([c[0], c[1], c[2]]), W([c[0], c[1], c[2] + sd * R0 * 0.55]), R0, gearC, { bev: R0 * 0.15, rough: 0.35 });
    S.rod(W([c[0], c[1], c[2] + sd * R0 * 0.55]), W([c[0], c[1], c[2] + sd * R0 * 1.35]), R0 * 0.74, motorC, { bev: R0 * 0.12, metal: weakM ? 0 : 0.6, rough: 0.3 });
    S.rod(W([c[0], c[1], c[2] + sd * R0 * 1.35]), W([c[0], c[1], c[2] + sd * R0 * 1.45]), R0 * 0.5, [0.3, 0.31, 0.33], { bev: R0 * 0.04 }); };
  const near = [], g1 = legs[0];
  S.step("腿部支架和电机", "再把两条腿的铝支架挂到腰带两侧：髋部和膝部的电机要正好对着人的关节，脚下的碳纤维踏板垫进鞋底下面。", { at: W([g1.knee[0], g1.knee[1], 0.15 * h]) });
  for (const g of legs) { const sd = g.z, H = [g.hip[0], g.hip[1], sd * 0.135 * h], K = [g.knee[0], g.knee[1], sd * 0.1 * h], A = [g.ank[0], g.ank[1], sd * 0.075 * h];
    act(H, 0, 0.05 * h, sd); act(K, 0, 0.038 * h, sd);
    const mt = [(H[0] + K[0]) / 2, (H[1] + K[1]) / 2, (H[2] + K[2]) / 2], ms = [(K[0] + A[0]) / 2, (K[1] + A[1]) / 2, (K[2] + A[2]) / 2];
    S.rod(W(H), W(K), 0.012 * h, "alu"); S.rod(W(K), W(A), 0.01 * h, "alu");
    S.box(W([mt[0], mt[1], mt[2] + sd * 0.006 * h]), [0.034 * h, 0.075 * h, 0.006 * h], shell, { rz: g.a, rough: 0.3, bev: 0.005 * h });
    S.box(W([ms[0], ms[1], ms[2] + sd * 0.005 * h]), [0.024 * h, 0.06 * h, 0.005 * h], shell, { rz: g.a - g.k, rough: 0.3, bev: 0.004 * h });
    S.rod(W([A[0], A[1], A[2] - sd * 0.012 * h]), W([A[0], A[1], A[2] + sd * 0.012 * h]), 0.016 * h, "titanium");
    S.rod(W(A), W([g.ank[0], g.ank[1] - 0.04 * h, sd * 0.06 * h]), 0.008 * h, "alu");
    S.box(W([g.ank[0] + 0.035 * h, g.ank[1] - 0.042 * h, g.ank[2]]), [0.066 * h, 0.005 * h, 0.034 * h], "carbon", { bev: 0.003 * h });
    if (sd > 0) near.push(H, K); }
  /* the padded cuffs round thigh and shin */
  S.step("腿上绑带", "然后在大腿和小腿上扣好软垫绑带，把支架绑在腿上。松紧以不压疼、走起来不往下滑为准。", { at: W([g1.hip[0] + g1.d1[0] * 0.16 * h, g1.hip[1] + g1.d1[1] * 0.16 * h, g1.hip[2] + 0.064 * h]) });
  for (const g of legs) { const tc = [g.hip[0] + g.d1[0] * 0.16 * h, g.hip[1] + g.d1[1] * 0.16 * h, g.hip[2]], scf = [g.knee[0] + g.d2[0] * 0.12 * h, g.knee[1] + g.d2[1] * 0.12 * h, g.hip[2]];
    S.rod(W([tc[0] - g.d1[0] * 0.03 * h, tc[1] - g.d1[1] * 0.03 * h, tc[2]]), W([tc[0] + g.d1[0] * 0.03 * h, tc[1] + g.d1[1] * 0.03 * h, tc[2]]), 0.064 * h, strap, { rough: 0.85, bev: 0.01 * h });
    S.rod(W([scf[0] - g.d2[0] * 0.025 * h, scf[1] - g.d2[1] * 0.025 * h, scf[2]]), W([scf[0] + g.d2[0] * 0.025 * h, scf[1] + g.d2[1] * 0.025 * h, scf[2]]), 0.047 * h, strap, { rough: 0.85, bev: 0.008 * h }); }
  /* the frame tubes up to the pack, and the pack on them */
  S.step("背架和背包", "接着把两根铝管背架插到背板上，再挂上背包，调好肩带，让背包贴着后背，重量落在腰带上而不是压在肩膀上。");
  for (const z of [-0.06 * h, 0.06 * h]) S.rod(W([-0.125 * h, hipY + 0.05 * h, z]), packF([0.115 * h, p.load > 0 ? 0.08 * h : -0.04 * h, z]), 0.009 * h, "alu");
  if (p.load > 0) { const sl = (0.15 + 0.13 * Math.cbrt(p.load / 10)) * 0.88, pc = [0.13 * h + sl * 0.55, sl * 0.25, 0], tan = [0.58, 0.51, 0.4];
    S.box(packF(pc), [sl * 0.55, sl, sl * 0.85], tan, { rz: -lean, rough: 0.92, tex: 3, bev: sl * 0.3 }); S.blob(packF([pc[0] - sl * 0.05, pc[1] + sl * 0.95, 0]), [sl * 0.5, sl * 0.22, sl * 0.8], tan, { rz: -lean, rough: 0.92 });
    S.box(packF([pc[0] + sl * 0.58, pc[1] - sl * 0.3, 0]), [sl * 0.12, sl * 0.4, sl * 0.6], [0.52, 0.46, 0.36], { rz: -lean, rough: 0.92, bev: sl * 0.1 });
    for (const z of [-0.085 * h, 0.085 * h]) S.tube([packF([0.13 * h, 0.09 * h, z]), packF([0.03 * h, 0.115 * h, z]), packF([-0.07 * h, 0.08 * h, z * 1.05]), packF([-0.1 * h, -0.04 * h, z * 0.95])], 0.008 * h, strap, { rough: 0.85 }); }
  /* switched on: the battery lights */
  S.step("通电行走", "最后打开总开关，电池灯亮起来，启动跑步机开始走。髋和膝旁边的弧形箭头表示电机在帮着使劲，箭头越长帮得越多。");
  const lit = shortB ? 1 : Math.min(4, Math.max(1, Math.ceil(r.hours / 2))); for (let k = 0; k < 4; k++) S.box([bat[0] - 0.025 * h, bat[1] - bh * 0.6 + k * bh * 0.4, bat[2] + 0.04 * h], [0.003, bh * 0.14, 0.012 * h], k < lit ? (shortB ? [1, 0.6, 0.15] : [0.35, 0.95, 0.55]) : [0.2, 0.2, 0.22], { e: k < lit ? 1.6 : 0, bev: 0 });
  /* the help each motor gives, as a thin arc round the near hip and knee, turning the way the leg swings */
  const g0 = legs[0], frac = L3d_cl(p.assist / 80, 0, 1) * Math.min(1, r.ok + 0.15);
  if (frac > 0.02) for (const [J, R0, base] of [[near[0], 0.11 * h, g0.a], [near[1], 0.085 * h, g0.a - g0.k]]) { const sg = g0.w >= 0 ? 1 : -1, pts = [];
    for (let k = 0; k <= 14; k++) { const ang = base - sg * 0.9 * frac + sg * 1.8 * frac * k / 14, d = dir(ang); pts.push(W([J[0] + d[0] * R0, J[1] + d[1] * R0, J[2] + 0.06 * h])); }
    S.path(pts, 0.008, aC); S.arrow(pts[12], [pts[14][0] + (pts[14][0] - pts[12][0]) * 0.6, pts[14][1] + (pts[14][1] - pts[12][1]) * 0.6, pts[14][2]], 0.01, aC); }
  S.label([per.head[0], per.head[1] + 0.02 * h, 0], "人净省力 " + L3fmt(r.saving * 100) + "%", worse ? "bad" : "mint");
  S.label([bat[0] - 0.03 * h, bat[1], bat[2]], "续航 " + L3fmt(r.hours) + " 小时", shortB ? "gold" : "ink");
  if (slowJ) S.label(W([near[1][0], near[1][1], near[1][2] + 0.06 * h]), "减速比太大 跟不上", "bad"); else if (weakM) S.label(W([near[0][0], near[0][1], near[0][2] + 0.07 * h]), "力矩只够 " + L3fmt(r.can / r.want * 100) + "%", "gold");
  else S.label(p.load > 0 ? packF([0.13 * h + 0.2, 0.3, 0.1]) : W([-0.12 * h, hipY + 0.1 * h, 0]), "一共要驮 " + L3fmt(r.M) + " kg", "dim");
  return { at: [0.15, 1.75, 0] }; } };

/* ---- a humanoid robot pushed from behind on a test mat: white shells over aluminium joints, a dark visor with its
   light strip. It leans about the ankle like an inverted pendulum (the same trace as the flat drawing); when the ankle
   cannot hold it, it swings a leg forward and steps; if it still cannot, it falls flat. A push pole with a rubber pad gives
   the shove; the ring on the mat is where the body is heading (the capture point) ---- */
LAB3D.humanoid = { cam: { d: 7.4, yaw: 0.5, pitch: 0.15 }, build(p, t, S, M) {
  const R = L3d_memo("hum" + [p.L, p.m, p.foot, p.push, p.step], () => { const o = L3d_lm(M).pushed(p.L, p.m, p.foot, p.push, p.step); let span = 0.3; const ch = [];
    o.trace.forEach(([x, b], k) => { span = Math.max(span, Math.abs(x), Math.abs(b)); if (k > 0 && Math.abs(b - o.trace[k - 1][1]) > 1e-6) ch.push([k, b]); }); return { o, span, ch }; }), r = R.o;
  const n = r.trace.length, dur = n * 0.02 + 1.2, tt = t % dur, i = Math.min(n - 1, Math.floor(tt / 0.02)), [x, base] = r.trace[i], down = r.fell && i >= n - 1;
  const s = Math.min(3.0 / (p.L * 1.75), 7.2 / (R.span + 0.6)), ox = -R.span * s / 2, X = v => ox + v * s, Ls = p.L * s, ah = 0.08 * Ls, fl = p.foot * s;
  /* the test mat with tape marks every half metre */
  const x0 = Math.min(X(0), X(R.span * -0.2)) - 1.2, x1 = X(R.span) + 1.4; S.floor(Math.max(5, (x1 - x0) * 0.75), 0);
  S.step("测试垫", "先在地上铺好测试垫，每隔半米贴一条胶带当刻度，用来量机器人被推出去多远。");
  S.box([(x0 + x1) / 2, 0.012, 0], [(x1 - x0) / 2, 0.012, 1.0], [0.42, 0.45, 0.5], { rough: 0.92, tex: 3, bev: 0.01 });
  for (let k = Math.ceil((x0 - ox) / s * 2); k <= Math.floor((x1 - ox) / s * 2) && k < 80; k++) S.box([X(k * 0.5), 0.026, 0], [0.008, 0.002, k % 2 ? 0.25 : 0.9], [0.86, 0.84, 0.72], { bev: 0 });
  /* the feet: both side by side at first; each step moves the foot that is behind to the new support point, lifting it on the way */
  const feet = [[0, 0], [0, 0]]; let last = -1;
  R.ch.forEach(([k, b], j) => { const f = feet[j % 2], k0 = k - 15; if (i >= k) { f[0] = b; f[1] = 0; last = j; } else if (i >= k0) { const u = (i - k0) / 15, e = u * u * (3 - 2 * u); f[0] += (b - f[0]) * e; f[1] = 0.14 * Ls * Math.sin(Math.PI * u); } });
  /* the lean about the support ankle; after the trace ends with a fall, the body keeps going down to the mat */
  const dx = x - base; let lam = Math.asin(L3d_cl(dx / p.L, -0.99, 0.99));
  if (down) { const te = Math.max(0, tt - (n - 1) * 0.02), f = Math.min(1, (te / 0.55) ** 2); lam += ((dx >= 0 ? 1 : -1) * 1.4 - lam) * f; }
  const F = [X(base), ah, 0], cl = Math.cos(lam), sl = Math.sin(lam), P = (a, b, z) => [F[0] + a * sl * Ls + b * cl * Ls, F[1] + a * cl * Ls - b * sl * Ls, z * Ls], rz = -lam;
  const wh = [0.9, 0.9, 0.91], dk = [0.3, 0.31, 0.33], led = down ? [1, 0.25, 0.2] : [0.35, 0.95, 0.8], sh = { rough: 0.3 };
  /* legs: hip joint on the pelvis, knee found from the two link lengths so the foot lands where it is put */
  S.step("双腿", "再把机器人的两条腿立在垫子上，两只脚并排放平。髋、膝、脚踝都是电机关节，装的时候先锁住，别让它弯下去。");
  const lk = 0.47 * Ls; for (const [j, z] of [[0, 0.11], [1, -0.11]]) { const H = P(0.9, 0, z), ft = feet[j], A = [X(ft[0]), ah + ft[1], z * Ls];
    let vx = A[0] - H[0], vy = A[1] - H[1]; const d = Math.hypot(vx, vy) || 1e-6; vx /= d; vy /= d; const dd = Math.min(d, 2 * lk * 0.999), Aa = [H[0] + vx * dd, H[1] + vy * dd, A[2]];
    let px = -vy, py = vx; if (px < 0) { px = -px; py = -py; } const hk = Math.sqrt(Math.max(0, lk * lk - dd * dd / 4)), K = [H[0] + vx * dd / 2 + px * hk, H[1] + vy * dd / 2 + py * hk, A[2]];
    S.tube([H, [(H[0] * 2 + K[0]) / 3, (H[1] * 2 + K[1]) / 3, A[2]], K], [0.075 * Ls, 0.072 * Ls, 0.058 * Ls], wh, sh); S.tube([K, [(K[0] + Aa[0]) / 2, (K[1] + Aa[1]) / 2, A[2]], Aa], [0.055 * Ls, 0.05 * Ls, 0.036 * Ls], wh, sh);
    S.rod([K[0], K[1], A[2] - 0.065 * Ls], [K[0], K[1], A[2] + 0.065 * Ls], 0.05 * Ls, "alu"); S.rod([H[0], H[1], A[2] - 0.07 * Ls], [H[0], H[1], A[2] + 0.07 * Ls], 0.06 * Ls, "titanium");
    S.rod([Aa[0], Aa[1], A[2] - 0.045 * Ls], [Aa[0], Aa[1], A[2] + 0.045 * Ls], 0.035 * Ls, "alu");
    const fx = Aa[0] + fl * 0.12, fy = Aa[1] - ah * 0.6; S.box([fx, fy, A[2]], [fl / 2, 0.022 * Ls, 0.055 * Ls], wh, { rough: 0.35, bev: 0.012 * Ls }); S.box([fx, fy - 0.028 * Ls, A[2]], [fl / 2, 0.008 * Ls, 0.055 * Ls], dk, { rough: 0.85, bev: 0.004 * Ls }); }
  /* pelvis, waist, torso, shoulders and arms, neck and head with the visor (their lights come on when it is switched on) */
  S.step("腰和躯干", "接着把骨盆装到两条腿上面，再把躯干接到腰上，螺栓按对角的顺序拧紧。电池和主控电脑都装在躯干里面。");
  S.box(P(0.97, 0, 0), [0.1 * Ls, 0.075 * Ls, 0.16 * Ls], dk, { rz, rough: 0.4, bev: 0.03 * Ls }); S.rod(P(1.02, 0, 0), P(1.12, 0, 0), 0.075 * Ls, "alu", { bev: 0.01 * Ls });
  S.box(P(1.3, -0.01, 0), [0.125 * Ls, 0.19 * Ls, 0.18 * Ls], wh, { rz, rough: 0.28, bev: 0.07 * Ls }); S.box(P(1.32, 0.11, 0), [0.022 * Ls, 0.11 * Ls, 0.1 * Ls], dk, { rz, rough: 0.25, bev: 0.012 * Ls });
  S.step("手臂", "然后在肩膀两侧装上两条手臂，把肩和肘的插头插好。被推的时候，它会甩开手臂帮自己找平衡。", { at: P(1.25, 0.05, 0.26) });
  const arm = down ? 1.2 : 0.12 + 0.6 * Math.min(1, Math.abs(lam) * 1.4); for (const z of [-0.235, 0.235]) { const Sh = P(1.44, 0, z), sw = (z > 0 ? 1 : 0.8) * arm, E = P(1.44 - 0.3 * Math.cos(sw), 0.3 * Math.sin(sw), z * 1.04), wr = P(1.44 - 0.3 * Math.cos(sw) - 0.27 * Math.cos(sw + 0.5), 0.3 * Math.sin(sw) + 0.27 * Math.sin(sw + 0.5), z * 1.06);
    S.rod([Sh[0], Sh[1], Sh[2] - 0.06 * Ls * Math.sign(z)], [Sh[0], Sh[1], Sh[2] + 0.05 * Ls * Math.sign(z)], 0.06 * Ls, "titanium"); S.tube([Sh, E], [0.05 * Ls, 0.042 * Ls], wh, sh); S.ball(E, 0.044 * Ls, "alu"); S.tube([E, wr], [0.04 * Ls, 0.032 * Ls], wh, sh); S.blob(wr, [0.035 * Ls, 0.05 * Ls, 0.025 * Ls], dk, { rz: rz + sw, rough: 0.6 }); }
  S.step("头部", "再把头装到脖子上。深色的面罩后面是摄像头和传感器，用来看路，判断自己有没有站直。");
  S.rod(P(1.48, 0, 0), P(1.6, 0, 0), 0.035 * Ls, "alu"); const hd = P(1.69, 0.01, 0); S.box(hd, [0.1 * Ls, 0.095 * Ls, 0.085 * Ls], wh, { rz, rough: 0.28, bev: 0.06 * Ls });
  S.box(P(1.7, 0.085, 0), [0.025 * Ls, 0.05 * Ls, 0.072 * Ls], [0.08, 0.09, 0.11], { rz, metal: 0.4, rough: 0.06, bev: 0.02 * Ls });
  /* switched on: the chest and visor lights; then the push: a pole with a rubber pad that hits the back, then draws back */
  S.step("开机推一把", "最后开机，等胸口和面罩的灯亮了、它自己站稳，再用推杆从背后推它一下。地上的圈是它身体要倒向的地方；真机做这个实验时头顶要挂安全绳。");
  S.box(P(1.36, 0.133, 0), [0.004 * Ls, 0.012 * Ls, 0.06 * Ls], led, { rz, e: 1.6, bev: 0 });
 S.box(P(1.71, 0.108, 0), [0.003 * Ls, 0.008 * Ls, 0.045 * Ls], led, { rz, e: 2, bev: 0 });
  if (p.push > 0) { const bk = X(0) - 0.15 * Ls, back = i < 12 ? 0 : Math.min(0.9, (i - 12) * 0.04), y = ah + 1.25 * Ls, px = bk - back;
    S.rod([px - 0.05, y, 0], [px, y, 0], 0.085 * Ls, [0.5, 0.5, 0.52], { rough: 0.85 }); S.rod([px - 1.7, y, 0], [px - 0.05, y, 0], 0.022, "alu"); S.rod([px - 1.78, y, 0], [px - 1.68, y, 0], 0.032, dk, { rough: 0.8 });
    const xs = bk - 1.25; S.rod([xs - 0.09, y, 0], [xs + 0.09, y, 0], 0.045, dk, { rough: 0.5 }); S.rod([xs, 0.02, 0], [xs, y - 0.04, 0], 0.03, "alu");
    for (let k = 0; k < 3; k++) { const a = k * 2.094 + 0.5; S.rod([xs, 0.5, 0], [xs + 0.4 * Math.cos(a), 0.02, 0.4 * Math.sin(a)], 0.018, "alu"); }
    if (i < 12) S.arrow([px - 0.9, y + 0.22, 0], [px - 0.1, y + 0.22, 0], 0.025, "hot"); }
  /* where the body is heading (capture point), and the earlier footholds */
  const cpx = L3d_cl(X(r.cp0), x0 + 0.2, x1 - 0.2); S.ring([cpx, 0.03, 0], 0.2, 0.01, "hot", { a: i < 25 ? 1 : 0.5, n: 32 }); S.path([[cpx, 0.03, 0], [cpx, 0.32, 0]], 0.008, "hot", { a: 0.6 });
  for (let j = 0; j <= last; j++) { const b = j === 0 ? 0 : R.ch[j - 1][1]; if (feet.some(f => Math.abs(f[0] - b) < 1e-6)) continue; const xc = X(b), z = (j % 2 ? -0.11 : 0.11) * Ls;
    S.path([[xc - fl / 2, 0.03, z - 0.05 * Ls], [xc + fl / 2, 0.03, z - 0.05 * Ls], [xc + fl / 2, 0.03, z + 0.05 * Ls], [xc - fl / 2, 0.03, z + 0.05 * Ls]], 0.006, "dim", { closed: true, a: 0.6 }); }
  S.label(P(1.82, 0, 0), r.fell ? "倒了" : r.steps ? "跨了 " + r.steps + " 步站住" : "原地站稳", r.fell ? "bad" : "mint");
  S.label([cpx, 0.32, 0], "落点 " + L3fmt(r.cp0 * 100) + " cm", "hot");
  S.label([F[0] + fl * 0.4, 0.06, 0.11 * Ls], "脚踝最多扛 " + L3fmt(r.limit) + " N·s", "dim");
  return { at: [X(x) * 0.5, 1.4, 0] }; } };

/* ---- a close-up under the nozzle of an FDM 3D printer, like a macro photo: the textured PEI sheet on the heated aluminium
   bed, the part growing line by line in the filament's colour, and the hotend sweeping over it (brass nozzle, heater block
   in its silicone sock, heat break, finned heatsink, cooling duct). A bad setting shows as the
   real fault: corners lifting off a cold bed, round beads that do not fuse, thin broken lines when the hotend cannot melt
   enough, a sagging edge on a steep overhang, strings when it is too hot ---- */
/* one printed layer: n lines side by side (each a flattened bead, fused a little into the next), x from −1.2 to 1.2,
   z from 0 to n·lw, y from −lh/2 to lh/2; the ends taper closed; curled up at the ends when `warp` */
function L3d_layer(n, lw, lh, warp) { const N = n * 8, hw = lw / 2 * 1.12, r = lh / 2, z0 = lw / 2 - hw, z1 = n * lw - lw / 2 + hw, zc = n * lw / 2;
  const top = z => { let y = 0; for (let j = 0; j < n; j++) { const q = Math.abs(z - (j + 0.5) * lw) / hw; if (q < 1) y = Math.max(y, r * Math.pow(1 - q ** 4, 0.25)); } return y; };
  const out = []; for (let k = 0; k < N; k++) { const z = z0 + (z1 - z0) * k / N; out.push([z, top(z)]); } for (let k = 0; k < N; k++) { const z = z1 - (z1 - z0) * k / N; out.push([z, -top(z) * 0.9]); }
  return L3keep("L3d_lay" + [n, lw.toFixed(3), lh.toFixed(3), warp ? 1 : 0], () => L3geo.param((u, v) => { const x = -1.2 + 2.4 * u, e = Math.min(1, Math.min(u, 1 - u) * 30), k = Math.min(out.length - 1, Math.round(v * out.length) % out.length), q = out[k];
    return [x, q[1] * e + (warp ? 0.3 * (x / 1.2) ** 4 : 0), zc + (q[0] - zc) * Math.min(1, e * 1.4)]; }, 60, out.length, false, true)); }
function L3d_printCheck(p, r, Mt) {
  if (p.layer > 0.8 * r.d) return ["bad", "层太厚：会分层", "part"]; if (p.temp < Mt[1]) return ["bad", "温度太低：会堵头", "heat"]; if (r.flow > r.limit) return ["bad", "欠挤出：熔不过来", "heat"];
  if (p.mat === 2 && p.bed < Mt[3]) return ["bad", "热床太冷：翘边", "bed"]; if (p.bed < Mt[3] - 15) return ["warn", "热床偏冷：粘不牢", "bed"]; if (p.hang > 60) return ["bad", "悬空太大：会塌", "part"];
  if (p.speed > Mt[5]) return ["warn", "这种料打不了这么快", "heat"]; if (p.temp > Mt[2]) return ["warn", "温度偏高：拉丝", "heat"]; if (p.hang > 45) return ["warn", "悬空偏大：要支撑", "part"];
  if (p.layer < 0.25 * r.d) return ["warn", "层很薄：很慢", "part"]; return ["ok", "这组参数配得上", "part"]; }
LAB3D.printer = { cam: { d: 10.4, yaw: 0.6, pitch: 0.26 }, build(p, t, S, M) {
  const r = L3d_lm(M).printer(p.noz, p.layer, p.speed, p.temp, p.mat, p.vol), Mt = L3d_lm(M).PRINT_MAT[p.mat], ck = L3d_printCheck(p, r, Mt), bad = ck[0] === "bad";
  const warp = p.mat === 2 && p.bed < Mt[3], round = p.layer > 0.8 * r.d, starve = p.temp < Mt[1] || r.flow > r.limit, kk = 1.6, lw = 1.2 * r.d * kk, lh = p.layer * kk, nl = L3d_cl(Math.round(2.6 / lw), 2, 6), nL = L3d_cl(Math.floor(2.0 / lh), 1, 16), sh = Math.tan(M.rad(Math.min(p.hang, 80))) * lh;
  const yb = 0.6, zS = -nl * lw / 2 - Math.min(nL * sh, 1.6) / 2, zOf = (i, j) => zS + j * lw + lw / 2 + i * sh, inZ = z => Math.abs(z) <= 1.6 + lw / 2;
  /* filament colours: PLA green, PETG glossy blue, ABS ochre, TPU violet */
  const fc = [[0.3, 0.66, 0.52], [0.3, 0.5, 0.82], [0.86, 0.68, 0.32], [0.52, 0.4, 0.72]][p.mat], fo = { rough: p.mat === 1 ? 0.18 : 0.42 };
  S.floor(4.6, 0);
  /* the bed: yoke underneath, red silicone heater pad, aluminium plate, textured PEI sheet */
  S.step("热床支架", "先装好热床的支架：一根横梁架在两根钢柱上，热床就装在它上面，打印时带着零件前后移动。");
  S.box([0, yb - 0.36, 0], [1.7, 0.1, 0.4], [0.42, 0.43, 0.46], { rough: 0.5 }); for (const x of [-1.5, 1.5]) S.rod([x, 0.02, 0], [x, yb - 0.4, 0], 0.08, "steel");
  S.step("铝热床", "再把铝热床放到支架上用螺丝固定。它底下贴着红色的硅胶加热垫，通电后能把床面加热到设定温度；接线时打印机一定要先断电。");
  S.box([0, yb - 0.13, 0], [2.0, 0.01, 1.6], [0.7, 0.3, 0.16], { rough: 0.7, bev: 0.004 }); S.box([0, yb - 0.065, 0], [2.25, 0.055, 1.85], "alu", { bev: 0.02 });
  S.step("打印板", "接着把磁吸的打印板贴到热床上，四边对齐。它表面带细纹，塑料粘得牢；打完把板子弯一弯，零件就下来了。");
  S.box([0, yb - 0.006, 0], [2.2, 0.006, 1.8], [0.62, 0.48, 0.28], { rough: 0.6, metal: 0.3, tex: 3, ts: 3, bev: 0.003 });
  /* where the nozzle is: just over the top of the part, sweeping back and forth */
  const yTop = yb + nL * lh, zc = L3d_cl(zOf(nL, 0), -1.5, 1.5), hx = -1.2 + 2.4 * L3tri(t * (0.15 + p.speed / 500 * 1.2)), tip = yTop + Math.min(lh, 0.3) + 0.02, yl = yTop + Math.min(lh, 0.4) / 2, rl = Math.min(lh, lw, 0.4) / 2 * 0.9;
  /* the hotend seen close up, as in a macro photo: the brass nozzle (its flat tip about twice as wide as the bead), the
     heater block in its silicone sock with the heater cartridge and its wires, the heat break and the finned heatsink going
     up out of view, and the part-cooling duct blowing on the fresh plastic */
  const dn = r.d * kk, rt = Math.max(0.62 * lw, 0.2), hot = (p.temp - 160) / 140, at = (x, y, z) => [hx + x, tip + y, zc + z];
  S.step("散热器和喉管", "然后在上面装喷头。最上面是一圈圈铝散热片，下面拧上细细的钢喉管，它把熔化塑料的热区和上面要保持凉的地方隔开。", { at: at(0, 2.15, 0.3) });
  S.rod(at(0, 2.0, 0), at(0, 2.45, 0), 0.3, "steel", { rough: 0.45 }); S.rod(at(0, 2.4, 0), at(0, 4.4, 0), 0.5, "alu"); for (let k = 0; k < 9; k++) S.rod(at(0, 2.45 + k * 0.21, 0), at(0, 2.56 + k * 0.21, 0), 1.12, "alu", { bev: 0.03 });
  S.step("加热块", "再把加热块拧到喉管下面，套上白色的硅胶套，插进加热棒和测温探头：红线连着加热棒，白线连着测温探头。");
  S.box(at(0, 1.5, 0), [1.7, 0.5, 1.25], [0.9, 0.89, 0.87], { rough: 0.85, bev: 0.24 }); S.rod(at(-1.72, 1.45, 0.55), at(-2.0, 1.45, 0.55), 0.22, "steel");
  S.tube([at(-2.0, 1.45, 0.62), at(-2.4, 1.7, 0.7), at(-2.5, 2.6, 0.6)], 0.06, [0.74, 0.2, 0.14], { rough: 0.6 }); S.tube([at(-2.0, 1.45, 0.48), at(-2.35, 1.75, 0.4), at(-2.42, 2.6, 0.35)], 0.06, [0.74, 0.2, 0.14], { rough: 0.6 });
  S.rod(at(-1.72, 1.45, -0.6), at(-1.9, 1.45, -0.6), 0.12, "steel"); S.tube([at(-1.9, 1.45, -0.6), at(-2.2, 1.9, -0.6), at(-2.25, 2.6, -0.55)], 0.04, [0.92, 0.92, 0.9], { rough: 0.6 });
  S.step("喷嘴", "接着把黄铜喷嘴拧进加热块底下。真机要先把喷头加热到打印温度，再拧紧最后一下，这样才不会漏料。");
  S.lathe(at(0, 0, 0), [[dn * 0.5, 0], [rt, 0], [rt, 0.05], [rt + 0.42, 0.45], [0.9, 0.58]], "brass", { seg: 48, rough: 0.26 }); S.lathe(at(0, 0.56, 0), [[0.9, 0], [1.08, 0.06], [1.08, 0.4], [0.9, 0.46]], "brass", { seg: 6, rough: 0.3 });
  S.step("风扇风道", "然后在喷头旁边装上模型风扇的风道，出风口斜对着喷嘴下方，把刚挤出来的塑料吹凉定型。");
  S.box(at(1.55, 0.55, -0.1), [0.55, 0.2, 0.75], [0.38, 0.39, 0.42], { rz: 0.55, rough: 0.5, bev: 0.08 });
  /* printing: the bed and the hotend heat up, the part grows layer by layer, the fresh line under the nozzle, the cooling air */
  S.step("开始打印", "最后热床和喷头升到设定温度，开始打印：喷嘴来回走，把熔化的塑料一条条铺下去，一层叠一层长出零件。");
  if (p.bed > 40) for (const x of [-1.7, 1.7]) L3d_heat(S, [x, yb + 0.02, 1.4], 0.5, (p.bed - 40) / 80, t, "hot");
  /* the part: whole layers where the lines fuse; separate round beads when the layer is too thick; thin broken lines in the
     top layers when it is starved of melted plastic; the outer line sagging when the overhang is too steep */
  const sag = p.hang > 60;
  for (let i = 0; i < nL; i++) { const y = yb + i * lh + lh / 2, thin = starve && i >= nL * 0.55;
    let j0 = 0, j1 = nl - 1; while (j0 <= j1 && !inZ(zOf(i, j0))) j0++; while (j1 >= j0 && !inZ(zOf(i, j1))) j1--; if (sag && j1 === nl - 1) j1--; if (j1 < j0 && !(sag && inZ(zOf(i, nl - 1)))) continue;
    if (round || thin) { for (let j = j0; j <= j1; j++) { const z = zOf(i, j), rr = round ? Math.min(lh, lw) / 2 * 0.92 : Math.min(lh, lw) * 0.22;
        if (thin) for (let k = 0; k < 3; k++) { const a = -1.2 + k * 0.82 + 0.08 * ((i + j + k) % 3), b = a + 0.56 - 0.1 * ((i * 3 + j + k) % 2), yy = y - lh / 2 + rr; S.rod([a, yy, z], [b, yy, z], rr, fc, fo); }
        else S.rod([-1.2, y, z], [1.2, y, z], rr, fc, fo); } }
    else if (j1 >= j0) S.mesh([0, y, zOf(i, j0) - lw / 2], L3d_layer(j1 - j0 + 1, lw, lh, warp), fc, fo);
    if (sag && inZ(zOf(i, nl - 1))) { const sg = Math.min(i * lh * 0.3, 0.8), z = zOf(i, nl - 1); S.tube([[-1.2, y, z], [-0.6, y - sg * 0.75, z], [0, y - sg, z], [0.6, y - sg * 0.75, z], [1.2, y, z]], Math.min(lh, lw) / 2 * 0.9, fc, fo); } }
  /* the line being laid now, under the nozzle, and the cooling air */
  if (starve) for (let a = -1.2; a < hx - 0.05; a += 0.3) S.rod([a, yl, zc], [Math.min(hx, a + 0.18), yl, zc], rl * 0.45, fc, fo); else if (hx > -1.15) S.box([(hx - 1.2) / 2, yl, zc], [(hx + 1.2) / 2, rl * 0.9, rl * 1.15], fc, { ...fo, bev: rl * 0.85 });
  for (let k = 0; k < 3; k++) { const z = (k - 1) * 0.35; S.path([at(1.15, 0.25, z), at(0.75, 0.05, z * 0.7), at(0.35, -0.1, z * 0.4)], 0.008, "blue", { a: 0.45, fade: 1 }); }
  /* heat from the hotend; strings when it runs too hot; a red outline round the part of the machine that is failing */
  L3d_heat(S, at(0, 2.1, 1.3), 0.8, hot * 0.8, t, "hot");
  if (p.temp > Mt[2]) for (let k = 0; k < 4; k++) { const a = hx - 0.3 - k * 0.35; if (a < -1.1) break; S.path([[hx - 0.02, tip + 0.02, zc], [(a + hx) / 2, yl + 0.12 + 0.05 * k, zc + 0.04 * k], [a, yl + 0.02, zc + 0.05 * k]], 0.009, fc, { ov: false }); }
  if (bad) { const zA = zOf(0, 0) - lw / 2, zB = Math.min(1.6 + lw / 2, zOf(nL - 1, nl - 1) + lw / 2), yA = yb + 0.02, yB = yTop + (warp ? 0.3 : 0);
    if (ck[2] === "heat") S.path([at(-1.8, 0.95, 1.3), at(1.8, 0.95, 1.3), at(1.8, 2.05, 1.3), at(-1.8, 2.05, 1.3)], 0.012, "bad", { closed: true });
    else if (ck[2] === "bed") S.path([[-2.25, yb + 0.01, -1.85], [2.25, yb + 0.01, -1.85], [2.25, yb + 0.01, 1.85], [-2.25, yb + 0.01, 1.85]], 0.012, "bad", { closed: true });
    else S.path([[-1.3, yA, zB + 0.08], [1.3, yA, zB + 0.08], [1.3, yB, zB + 0.08], [-1.3, yB, zB + 0.08]], 0.01, "bad", { closed: true }); }
  S.label(at(1.2, 1.7, 1.25), "流量 " + L3fmt(r.flow) + " / " + L3fmt(r.limit) + " mm³/s", r.flow > r.limit ? "bad" : "gold");
  S.label([-1.4, yb - 0.06, 1.85], "打印 " + (r.hours >= 1 ? L3fmt(r.hours) + " 小时" : L3fmt(r.hours * 60) + " 分钟"), "ink");
  S.label(ck[2] === "bed" ? [1.9, yb, 1.6] : ck[2] === "heat" ? at(-0.75, 0.3, 0.3) : [1.2, yb + Math.min(nL * lh, 2) * 0.6, Math.min(1.6, zOf(nL - 1, nl - 1) + lw / 2)], ck[1], bad ? "bad" : ck[0] === "warn" ? "gold" : "mint");
  return { at: [0, 2.3, 0] }; } };

/* ---- an off-grid home through one week, an hour every third of a second, as an architect's model on a plinth: white
   walls and a slate roof carrying the solar panels (more on a ground rack when there are many), a stack of home-battery
   modules whose lights show the charge, the inverter on the wall. The sun crosses the sky (behind clouds on the cloudy
   days), the moon at night; windows light up in the evening and go dark when the power runs out ---- */
LAB3D.solarsys = { cam: { d: 10, yaw: 0.5, pitch: 0.26 }, build(p, t, S, M) {
  const r = L3d_memo("sol" + [p.pv, p.bat, p.load, p.psh, p.cloudy], () => L3d_lm(M).solarWeek(p.pv, p.bat, p.load, p.psh, p.cloudy));
  const hi = Math.floor(t * 3) % 168, day = Math.floor(hi / 24), hr = hi % 24, [g, u, frac] = r.hours[hi], cloudy = day >= 2 && day < 2 + p.cloudy, over = p.peak > p.inv;
  const out = g < u - 1e-6 && (p.bat === 0 || frac <= 0.1 + 1e-4), night = hr < 6 || hr > 18, eve = hr >= 17 || hr < 7;
  S.floor(5, 0);
  /* the plinth with a lawn and a paved path */
  S.step("底座和草坪", "先放好模型的木头底座，上面铺一层草坪，门前铺一条小路。");
  S.box([0, 0.06, 0], [3.9, 0.06, 2.5], "wood", { bev: 0.03 }); S.box([0, 0.125, 0], [3.8, 0.008, 2.4], [0.42, 0.5, 0.32], { rough: 0.95, tex: 3, ts: 4, bev: 0 }); S.box([0.2, 0.135, 1.7], [0.3, 0.006, 0.7], [0.72, 0.7, 0.66], { rough: 0.8, bev: 0 });
  const y0 = 0.13, W = 1.5, D = 1.0, Hw = 1.4, ra = Math.atan2(0.75, D + 0.15), white = [0.9, 0.89, 0.86];
  /* the house: walls, gable ends, slate roof with its ridge, door, windows (warm light in the evening, dark when the power is out) */
  S.step("房子", "再把房子放上去：白墙、两头的山墙、灰色的瓦屋顶和烟囱，装好门和窗框。");
  S.box([0, y0 + Hw / 2, 0], [W, Hw / 2, D], white, { rough: 0.75, bev: 0.02 });
  for (const sd of [-1, 1]) S.extrude([sd * (W - 0.05), y0 + Hw, 0], [[-D, 0], [D, 0], [0, 0.72]], 0.1, white, { ry: Math.PI / 2, rough: 0.75, bev: 0.01 });
  const rl = Math.hypot(0.75, D + 0.15) / 2; for (const sd of [-1, 1]) S.box([0, y0 + Hw + 0.375, sd * (D + 0.15) / 2], [W + 0.12, 0.035, rl + 0.04], [0.33, 0.34, 0.37], { rx: sd * ra, rough: 0.7, tex: 3, bev: 0.01 });
  S.rod([-W - 0.12, y0 + Hw + 0.76, 0], [W + 0.12, y0 + Hw + 0.76, 0], 0.045, [0.28, 0.29, 0.31], { rough: 0.6 }); S.box([0.9, y0 + Hw + 0.6, -0.35], [0.12, 0.3, 0.12], [0.62, 0.42, 0.34], { rough: 0.85, tex: 3 });
  S.box([0.2, y0 + 0.45, D + 0.005], [0.22, 0.45, 0.02], [0.5, 0.36, 0.24], { rough: 0.6, tex: 2 });
  const lit = eve && !out, winC = lit ? [1, 0.78, 0.48] : [0.18, 0.22, 0.27];
  for (const x of [-0.85, 0.95]) { S.box([x, y0 + 0.85, D + 0.01], [0.32, 0.26, 0.02], [0.95, 0.95, 0.93], { bev: 0.01 }); S.box([x, y0 + 0.85, D + 0.04], [0.012, 0.21, 0.01], [0.95, 0.95, 0.93], { bev: 0 }); }
  for (const z of [-0.45, 0.45]) S.box([W + 0.01, y0 + 0.85, z], [0.02, 0.24, 0.2], [0.95, 0.95, 0.93], { bev: 0.01 });
  /* solar panels: one per ~0.45 kW, twelve on the roof facing the sun, the rest on a tilted rack beside the house; each a
     blue cell sheet in an aluminium frame */
  S.step("太阳能板", "接着在屋顶上装太阳能板：先固定好导轨，再把板子一块块压上去拧紧；屋顶放不下的，装到旁边草地上的斜支架上。");
  const nP = L3d_cl(Math.round(p.pv / 0.45), 1, 30), dir = [0, -Math.sin(ra), Math.cos(ra)], nrm = [0, Math.cos(ra), Math.sin(ra)], top = y0 + Hw + 0.75;
  for (let k = 0; k < Math.min(12, nP); k++) { const row = Math.floor(k / 6), col = k % 6, d = 0.3 + row * 0.6, c = [-1.25 + col * 0.5, top + dir[1] * d + nrm[1] * 0.05, dir[2] * d + nrm[2] * 0.05];
    S.box(L3d_add(c, L3d_sc(nrm, -0.012)), [0.235, 0.012, 0.285], "alu", { rx: ra, bev: 0.006 }); S.box(c, [0.22, 0.01, 0.27], "solar", { rx: ra, ts: 2.3, rough: 0.32, color: [0.1, 0.16, 0.4], bev: 0.002 }); }
  for (let k = 12; k < nP; k++) { const q = k - 12, col = q % 3, row = Math.floor(q / 3), c = [-2.15 - col * 0.5, y0 + 0.42, -1.9 + row * 0.62];
    S.box([c[0], c[1] - 0.02, c[2]], [0.235, 0.012, 0.285], "alu", { rx: 0.6, bev: 0.006 }); S.box(c, [0.22, 0.01, 0.27], "solar", { rx: 0.6, ts: 2.3, rough: 0.32, color: [0.1, 0.16, 0.4], bev: 0.002 });
    if (col === 0 || col === 2 || q === nP - 13) for (const dz of [-0.18, 0.18]) S.rod([c[0], y0, c[2] + dz], [c[0], c[1] - (dz > 0 ? 0.13 : -0.07), c[2] + dz], 0.018, "alu"); }
  /* the home battery: 5 kWh modules (bigger ones past 100 kWh, never more than twenty) stacked in towers of five against
     the right wall, each with a light strip that is lit while the charge reaches it */
  const mk = Math.max(5, p.bat / 20), nM = p.bat > 0 ? Math.max(1, Math.ceil(p.bat / mk - 1e-9)) : 0, bx = W + 0.55, low = frac <= 0.12;
  const mod = k => [bx + Math.floor(k / 5) * 0.6, y0 + 0.08 + 0.13 + (k % 5) * 0.27, -0.2 + Math.floor(k / 5) * 0.0];
  S.step("电池、逆变器和电缆", "然后在右边墙脚把家用电池一块块叠起来，墙上挂好逆变器，它把板子发的直流电变成家用的交流电。再用电缆把板子、逆变器和电池连起来；板子见光就带电，接线前先把它盖住，开关全断开。");
  for (let k = 0; k < nM; k++) S.box(mod(k), [0.26, 0.125, 0.17], [0.88, 0.88, 0.89], { rough: 0.35, bev: 0.03 });
  if (nM > 0) S.box([bx + (Math.ceil(nM / 5) - 1) * 0.3, y0 + 0.04, -0.2], [0.3 + (Math.ceil(nM / 5) - 1) * 0.3, 0.04, 0.2], [0.35, 0.36, 0.38], { bev: 0.01 });
  /* the inverter on the wall, bigger for more power, its display, and the cables: panels → inverter → battery and house */
  const ih = 0.15 + p.inv / 20 * 0.25, iv = [W + 0.06, y0 + 1.0, 0.5];
  S.box(iv, [0.05, ih, 0.2], [0.86, 0.87, 0.88], { rough: 0.4, bev: 0.025 });
  const cab = [[W + 0.08, top - 0.3, 0.4], [W + 0.12, iv[1] + ih + 0.1, 0.5], [iv[0], iv[1] + ih, iv[2]]], cbt = [[iv[0], iv[1] - ih, iv[2] - 0.05], [iv[0] + 0.08, y0 + 0.9, 0.1], [bx, y0 + 0.08 + 0.27 * Math.min(5, nM), -0.2]];
  S.tube(cab, 0.016, [0.25, 0.26, 0.28], { rough: 0.6 }); if (nM > 0) S.tube(cbt, 0.016, [0.25, 0.26, 0.28], { rough: 0.6 });
  /* switched on: the lights in the windows, the battery's charge lights, the inverter's display, power flowing, the sky turning */
  S.step("合闸送电", "最后合上开关送电。太阳在天上走一圈就是一天，线上跑的亮点是电往哪里流；天黑后窗户亮灯，电用光了窗户就黑了。");
  for (const x of [-0.85, 0.95]) S.box([x, y0 + 0.85, D + 0.025], [0.27, 0.21, 0.012], winC, { e: lit ? 1.1 : 0, rough: 0.1, bev: 0 });
  for (const z of [-0.45, 0.45]) S.box([W + 0.025, y0 + 0.85, z], [0.012, 0.19, 0.16], winC, { e: lit ? 1.1 : 0, rough: 0.1, bev: 0 });
  for (let k = 0; k < nM; k++) { const c = mod(k), on = frac * nM > k + 0.02;
    S.box([c[0], c[1], c[2] + 0.172], [0.17, 0.008, 0.004], on ? (low ? [1, 0.35, 0.3] : [0.35, 0.95, 0.6]) : [0.3, 0.31, 0.33], { e: on ? 1.5 : 0, bev: 0 }); }
  S.box([iv[0] + 0.052, iv[1] + ih * 0.45, iv[2]], [0.003, 0.05, 0.1], over ? [0.6, 0.12, 0.1] : [0.15, 0.35, 0.45], { e: 0.8, bev: 0 });
  S.ball([iv[0] + 0.055, iv[1] - ih * 0.6, iv[2] + 0.12], 0.018, over ? [1, 0.25, 0.2] : [0.35, 0.95, 0.6], { e: 2 });
  if (g > 0.01) L3d_flow(S, cab, t, 0.8, "gold", 0.022); if (nM > 0 && Math.abs(g - u) > 0.05 && frac > 0.001 && !(g > u && frac > 0.999)) L3d_flow(S, g > u ? cbt : cbt.slice().reverse(), t, 0.8, g > u ? "mint" : "blue", 0.022);
  if (over) S.path([[iv[0] + 0.07, iv[1] - ih - 0.05, iv[2] - 0.25], [iv[0] + 0.07, iv[1] - ih - 0.05, iv[2] + 0.25], [iv[0] + 0.07, iv[1] + ih + 0.05, iv[2] + 0.25], [iv[0] + 0.07, iv[1] + ih + 0.05, iv[2] - 0.25]], 0.012, "bad", { closed: true });
  /* the sky: the sun on its arc (dimmer behind cloud), the moon at night, clouds on the cloudy days */
  if (!night) { const a = Math.PI * (hr - 6) / 12, sun = [-4.6 * Math.cos(a), 1.6 + 2.9 * Math.sin(a), -0.6]; L3P.planet(S, sun, cloudy ? 0.2 : 0.28, "sun");
    if (g > 0) for (const x of [-0.6, 0.6]) S.path([sun, [x, top - 0.25, 0.45]], 0.008, "gold", { a: (cloudy ? 0.1 : 0.2) + 0.4 * L3d_cl(g / Math.max(p.pv, 0.1), 0, 1), fade: 1 }); }
  else { const a = Math.PI * (((hr + 6) % 24) / 12), moon = [-4 * Math.cos(a), 2.2 + 1.6 * Math.sin(a), -1.2]; L3P.planet(S, moon, 0.2, "moon"); }
  if (cloudy) for (const [x, y, z, s] of [[-1.6, 4.1, -0.9, 0.5], [0.3, 4.4, -1.2, 0.42], [1.9, 4.0, -0.7, 0.46]]) for (const [dx, dy, k] of [[-0.6, -0.05, 0.75], [0, 0.1, 1], [0.6, -0.04, 0.8]])
    S.blob([x + dx * s, y + dy * s, z], [s * k, s * 0.62 * k, s * 0.8 * k], [0.95, 0.95, 0.97], { op: 0.6, e: 0.3, rough: 1 });
  /* the seven days along the front edge of the plinth: today bright, cloudy days dim */
  for (let d = 0; d < 7; d++) S.path([[-2.1 + d * 0.62, 0.135, 2.38], [-1.65 + d * 0.62, 0.135, 2.38]], d === day ? 0.025 : 0.012, d === day ? "gold" : d >= 2 && d < 2 + p.cloudy ? "dim" : "ink", { a: d === day ? 1 : 0.55 });
  S.label([0, top + 0.05, 0], "一周停电 " + r.dark + " 小时", r.dark > 0 ? "bad" : "mint");
  S.label(nM > 0 ? [bx + 0.26, y0 + 0.3, -0.03] : [0.2, y0 + 0.45, D + 0.03], "第 " + (day + 1) + " 天 " + hr + " 点 电池 " + (p.bat > 0 ? Math.round(frac * 100) + "%" : "无"), out ? "bad" : "ink");
  if (over) S.label([iv[0] + 0.06, iv[1], iv[2] + 0.2], "逆变器过载 " + p.peak + " kW", "bad");
  else if (p.bat === 0) S.label([bx, y0 + 0.2, -0.2], "没有电池", "bad");
  else S.label([-0.75, top - 0.35, 0.65], "此刻发电 " + L3fmt(g) + " kW", "gold");
  return { at: [0, 1.6, 0.2] }; } };

/* ---- a chip from wafer to cooler: a 300 mm silicon wafer on the ceramic vacuum chuck of a prober, its dies shining in
   thin-film colours with an ink dot on every die that failed the test; above it one die, packaged and pulled apart as in
   an exploded drawing: solder balls, substrate, the die with its cores, the heat spreader lid, then the cooler the
   setting gives (a copper sheet in a phone, a heat pipe and blower in a laptop, a tower with a fan, a water block, a
   data-centre cold plate). A clock edge races across the die; heat rises when the cooler cannot keep up ---- */
/* the dies on the wafer as one kept shape: a quad per whole die, tinted by the thin films on it, an ink dot on the bad ones */
function L3d_wafer(R, side, Y) { return L3keep("L3d_waf" + [R, side.toFixed(4), Y.toFixed(3)], () => { const p = [], n = [], i = [], c = [], tints = [[0.62, 0.55, 0.78], [0.5, 0.64, 0.7], [0.72, 0.64, 0.5], [0.6, 0.6, 0.68]], g = Math.min(0.012, side * 0.08);
  const quad = (x0, z0, x1, z1, y, col) => { const b = p.length / 3; p.push(x0, y, z0, x1, y, z0, x1, y, z1, x0, y, z1); for (let k = 0; k < 4; k++) { n.push(0, 1, 0); c.push(...col); } i.push(b, b + 1, b + 2, b, b + 2, b + 3); };
  const dot = (x, z, r, y) => { const b = p.length / 3; p.push(x, y, z); n.push(0, 1, 0); c.push(0.32, 0.08, 0.07); for (let k = 0; k < 8; k++) { const a = k * Math.PI / 4; p.push(x + r * Math.cos(a), y, z + r * Math.sin(a)); n.push(0, 1, 0); c.push(0.32, 0.08, 0.07); } for (let k = 0; k < 8; k++) i.push(b, b + 1 + k, b + 1 + (k + 1) % 8); };
  const N = Math.floor(2 * R / side + 1e-9), off = (2 * R - N * side) / 2;
  for (let a = 0; a < N && p.length < 180000; a++) for (let b = 0; b < N; b++) { const x0 = -R + off + a * side, z0 = -R + off + b * side, x1 = x0 + side, z1 = z0 + side;
    if (Math.max(Math.hypot(x0, z0), Math.hypot(x1, z0), Math.hypot(x0, z1), Math.hypot(x1, z1)) > R * 0.985) continue; const ok = L3d_hash(a, b) < Y, tn = tints[Math.floor(L3d_hash(b + 7, a + 3) * 4) % 4];
    if (side < 0.08) quad(x0 + g, z0 + g, x1 - g, z1 - g, 0, ok ? tn : [0.36, 0.12, 0.1]); else { quad(x0 + g, z0 + g, x1 - g, z1 - g, 0, tn); if (!ok) dot((x0 + x1) / 2, (z0 + z1) / 2, side * 0.18, 0.002); } }
  return { p, n, i, c }; }); }
LAB3D.chip = { cam: { d: 10.4, yaw: 0.55, pitch: 0.4 }, build(p, t, S, M) {
  const r = L3d_lm(M).chip(p.node, p.area, p.ghz, p.vdd, p.act / 100, p.D), lim = L3d_lm(M).CHIP_COOL[p.cool], R = 2.4, side = Math.sqrt(p.area) / 150 * R, slowF = p.ghz > r.fmax, dens = r.density > 150, hotP = r.P > lim;
  S.floor(4.5, 0);
  /* the prober's chuck and the wafer on it */
  S.step("探针台吸盘", "先看下面这台晶圆测试机：浅色的大圆台叫吸盘，它用真空把晶圆牢牢吸住，测试时一点也不会动。");
  S.lathe([0, 0, 0], [[0.9, 0], [1.1, 0.02], [1.1, 0.3], [R + 0.25, 0.32], [R + 0.25, 0.44], [0, 0.44]], [0.82, 0.82, 0.8], { seg: 64, rough: 0.5 });
  S.step("晶圆", "再用专用镊子夹着晶圆的边，轻轻放到吸盘正中，打开真空吸住。上面一格一格的就是芯片，测试不合格的会被点上一个墨点。");
  S.lathe([0, 0.44, 0], [[R, 0], [R + 0.005, 0.01], [R, 0.022], [0, 0.022]], "silicon", { seg: 96, rough: 0.12 });
  S.mesh([0, 0.468, 0], L3d_wafer(R, side, r.Y), [1, 1, 1], { metal: 0.45, rough: 0.22 });
  /* one die lifted out of the wafer, packaged, and the stack pulled apart */
  const ds = L3d_cl(0.7 + Math.sqrt(p.area / 850) * 1.3, 0.7, 2.0), y = 2.35, hr = r.P / lim, sub = ds * 1.5;
  S.step("封装基板", "接着看上面拆开的这一颗芯片怎么封装：先放下绿色的封装基板，它把芯片上极细的触点引到粗得多的焊点上。");
  S.box([0, y - 0.38, 0], [sub / 2, 0.045, sub / 2], [0.18, 0.34, 0.26], { tex: 13, ts: 2 / sub, rough: 0.4, bev: 0.01 }); for (let k = 0; k < 6; k++) S.box([(k - 2.5) * sub / 7, y - 0.33, sub * 0.42], [sub * 0.03, 0.012, sub * 0.025], [0.62, 0.5, 0.32], { metal: 0.6, bev: 0.004 });
  /* the die: silicon with its cores in a grid and the shared cache between them; a thin line back to where it was cut from */
  S.step("芯片裸片", "然后把从晶圆上切下来的那一小块芯片焊到基板正中。上面一格一格的是处理器核心，夹在中间的是它们共用的缓存。");
  S.path([[R * 0.35, 0.5, R * 0.2], [ds * 0.3, y - 0.45, ds * 0.2]], 0.006, "dim", { a: 0.5 });
  S.box([0, y - 0.05, 0], [ds / 2, 0.03, ds / 2], "silicon", { rough: 0.14, bev: 0.006 });
  const nc = [2, 3, 4, 4, 5][p.node], cs = ds * 0.9 / nc; for (let a = 0; a < nc; a++) for (let b = 0; b < nc; b++) S.box([-ds * 0.45 + (a + 0.5) * cs, y - 0.018, -ds * 0.45 + (b + 0.5) * cs], [cs * 0.4, 0.004, cs * 0.4], (a + b) % 2 ? [0.55, 0.5, 0.7] : [0.48, 0.58, 0.66], { metal: 0.5, rough: 0.2, bev: 0 });
  /* the lid: nickel-plated copper heat spreader */
  const ly = y + 0.32;
  S.step("顶盖", "再在芯片背面涂一层导热材料，盖上镀镍的铜顶盖，四边粘牢。它保护芯片，还把热量均匀地摊开传出去。");
  S.box([0, ly, 0], [ds * 0.62, 0.035, ds * 0.62], [0.82, 0.82, 0.83], { metal: 1, rough: 0.18, bev: 0.02 }); for (const sx of [-1, 1]) S.box([sx * ds * 0.66, ly - 0.03, 0], [ds * 0.05, 0.015, ds * 0.66], [0.8, 0.8, 0.81], { metal: 1, rough: 0.2, bev: 0.008 });
  /* the solder balls under the substrate */
  S.step("锡球", "接着在基板底面植上一颗颗小锡球。以后把芯片焊到电路板上，就靠这些锡球连通。");
  const nb = L3d_cl(Math.round(sub / 0.16), 4, 14), bp = sub / nb; S.mesh([0, y - 0.48, 0], L3keep("L3d_bga" + nb + ":" + bp.toFixed(3), () => { const p = [], n = [], i = [], br = bp * 0.32;
    for (let a = 0; a < nb; a++) for (let b = 0; b < nb; b++) { const cx = (a - (nb - 1) / 2) * bp, cz = (b - (nb - 1) / 2) * bp, base = p.length / 3; for (let u = 0; u <= 4; u++) for (let v = 0; v <= 6; v++) { const th = Math.PI * u / 4, ph = 2 * Math.PI * v / 6, nx = Math.sin(th) * Math.cos(ph), ny = Math.cos(th), nz = Math.sin(th) * Math.sin(ph); p.push(cx + br * nx, br * ny, cz + br * nz); n.push(nx, ny, nz); }
      for (let u = 0; u < 4; u++) for (let v = 0; v < 6; v++) { const q = base + u * 7 + v; i.push(q, q + 7, q + 1, q + 1, q + 7, q + 8); } } return { p, n, i }; }), "tin", { rough: 0.25 });
  /* the cooler */
  const cy = ly + 0.42, cu = "copper", fanR = 0.42, flows = [];
  S.step("散热器", "然后装散热器：在顶盖上抹一薄层导热硅脂，再压上铜底的散热片、风扇或水冷头。芯片发热越多，散热器就要越大。");
  if (p.cool === 0) { S.box([0, cy - 0.15, 0], [ds * 0.95, 0.012, ds * 0.95], cu, { rough: 0.3, bev: 0.006 }); S.box([0, cy - 0.12, 0], [ds * 0.9, 0.004, ds * 0.9], [0.3, 0.3, 0.32], { rough: 0.6, bev: 0 }); }
  else if (p.cool === 1) { S.box([0, cy - 0.12, 0], [ds * 0.5, 0.04, ds * 0.5], cu, { rough: 0.3, bev: 0.01 }); const fx = ds * 0.5 + 1.0;
    S.tube([[-ds * 0.3, cy - 0.06, 0], [ds * 0.5, cy - 0.06, 0], [fx - 0.5, cy - 0.06, 0]], 0.05, cu, { rough: 0.3 }); for (let k = 0; k < 8; k++) S.box([fx - 0.55 + k * 0.035, cy - 0.06, 0], [0.006, 0.1, fanR], "alu", { bev: 0 });
    S.lathe([fx + 0.45, cy - 0.2, 0], [[fanR + 0.05, 0], [fanR + 0.08, 0.02], [fanR + 0.08, 0.26], [fanR + 0.05, 0.28]], [0.6, 0.61, 0.63], { rough: 0.45 }); L3d_fan(S, [fx + 0.45, cy - 0.06, 0], fanR, "y", t * 30, { col: [0.5, 0.51, 0.53], blade: [0.62, 0.63, 0.65] }); }
  else if (p.cool === 2) { S.box([0, cy - 0.12, 0], [ds * 0.5, 0.05, ds * 0.5], cu, { rough: 0.3, bev: 0.01 }); const ht = 1.5, fw = Math.max(0.9, ds * 0.7);
    for (let k = 0; k < 4; k++) { const z = (k - 1.5) * ds * 0.22; S.tube([[-fw * 0.7, cy + ht, z], [-fw * 0.7, cy, z], [fw * 0.7, cy, z], [fw * 0.7, cy + ht, z]], 0.045, cu, { rough: 0.3 }); }
    for (let k = 0; k < 13; k++) S.box([0, cy + 0.35 + k * 0.095, 0], [fw, 0.007, fw * 0.62], "alu", { bev: 0 }); S.box([0, cy + 0.35 + 13 * 0.095, 0], [fw, 0.02, fw * 0.62], [0.9, 0.9, 0.91], { rough: 0.4, bev: 0.01 });
    L3d_fan(S, [fw + 0.1, cy + 0.95, 0], 0.55, "x", t * 20, { frame: true, col: [0.3, 0.31, 0.33], blade: [0.4, 0.41, 0.43] }); }
  else { const big = p.cool === 4, w = ds * (big ? 0.75 : 0.55); S.box([0, cy - 0.12, 0], [w, 0.05, w], cu, { rough: 0.3, bev: 0.01 });
    S.box([0, cy + 0.02, 0], [w, 0.09, w], big ? [0.78, 0.79, 0.8] : "glass", big ? { metal: 1, rough: 0.3, bev: 0.03 } : { op: 0.35, bev: 0.03 }); if (!big) for (let k = 0; k < 9; k++) S.box([(k - 4) * w / 5, cy - 0.04, 0], [0.006, 0.04, w * 0.8], cu, { bev: 0 });
    const hc = big ? [[0.3, 0.5, 0.85], [0.78, 0.79, 0.8]] : [[0.35, 0.36, 0.38], [0.35, 0.36, 0.38]];
    for (const [k, z] of [[0, -w * 0.4], [1, w * 0.4]]) { const pts = [[0, cy + 0.11, z], [0, cy + 0.55, z], [w + 0.4, cy + 0.85, z * 1.6], [w + 1.6, cy + 0.9, z * 2.4]]; S.tube(pts, big ? 0.07 : 0.06, hc[k], { rough: 0.5 }); S.rod([0, cy + 0.08, z], [0, cy + 0.25, z], big ? 0.1 : 0.085, big ? "steel" : [0.3, 0.31, 0.33]);
      flows.push(k ? pts : pts.slice().reverse()); } }
  /* running: the clock edge, the coolant flowing, the heat it cannot get rid of */
  S.step("通电运行", "最后通电运行。芯片上那条金色的线是时钟信号从一头跑到另一头，它必须在下一拍之前跑完；热量散不掉，上方就会冒出红色的波纹。");
  /* a clock edge racing across the die; when the voltage is too low it cannot reach the far side before the next tick */
  const reach = slowF ? L3d_cl(r.fmax / p.ghz, 0, 1) : 1, A = [-ds * 0.42, y - 0.005, ds * 0.42], B = [ds * 0.42, y - 0.005, -ds * 0.42], at = f => [A[0] + (B[0] - A[0]) * f, A[1], A[2] + (B[2] - A[2]) * f];
  if (reach > 0.02) S.path([A, at(reach)], 0.012, "gold"); if (reach < 0.98) S.path([at(reach), B], 0.012, "bad", { a: 0.7 }); S.ball(at(reach * ((t * (0.3 + 0.15 * p.ghz)) % 1)), 0.035, slowF ? "bad" : "gold", { ov: true });
  if (hotP || dens) S.path([[-ds / 2 - 0.05, y - 0.01, -ds / 2 - 0.05], [ds / 2 + 0.05, y - 0.01, -ds / 2 - 0.05], [ds / 2 + 0.05, y - 0.01, ds / 2 + 0.05], [-ds / 2 - 0.05, y - 0.01, ds / 2 + 0.05]], 0.01, "bad", { closed: true });
  for (const f of flows) L3d_flow(S, f, t, 0.5, "blue", 0.075, 2);
  const top = p.cool === 2 ? cy + 1.7 : cy + 0.3; if (hotP) L3d_heat(S, [0, top, 0.3], Math.max(0.8, ds), Math.min(1, hr - 0.9), t, "bad"); else if (hr > 0.6) L3d_heat(S, [0, top, 0.3], Math.max(0.8, ds), (hr - 0.6) * 1.5, t, "hot");
  S.label([0, top + 0.05, 0], "功耗 " + L3fmt(r.P) + " W／能散 " + lim + " W", hotP ? "bad" : "mint");
  S.label([R * 0.72, 0.48, R * 0.66], "良率 " + L3fmt(r.Y * 100) + "%", r.Y < 0.3 ? "gold" : "mint");
  S.label([ds * 0.45, y, ds * 0.45], slowF ? "跑不到 最高 " + L3fmt(r.fmax) + " GHz" : dens ? "发热 " + L3fmt(r.density) + " W/cm²" : "晶体管 " + L3fmt(r.tr / 1e8) + " 亿", slowF || dens ? "bad" : "ink");
  return { at: [0, 1.7, 0] }; } };

/* ---- charging a lithium-ion cell on a battery analyser: a cylindrical cell in its holder (a large prismatic aluminium
   cell for big capacities), red and black leads with clips from the analyser, whose dial shows the current and whose
   light bar shows the charge; a glass thermometer beside the cell; the charge curve on a monitor (charge in green,
   current in orange, the dot moving along them: constant current first, then constant voltage). Overcharging swells the
   cell and it vents; charging below zero frosts it; a hot cell gives off heat ---- */
function L3d_chargeCheck(p, r) { if (p.vmax > 4.25) return ["bad", "过充：会鼓包"]; if (p.temp < 0 && p.C > 0.2) return ["bad", "析锂：零下快充"]; if (p.temp < 10 && p.C > 0.7) return ["warn", "又冷又快：会析锂"];
  if (p.temp > 45) return ["warn", "温度偏高：伤电池"]; if (p.C > 3) return ["warn", "倍率太高"]; if (r.heat / (p.cap * 3.7) > 0.25) return ["warn", "发热 " + L3fmt(r.heat) + " W"]; return ["ok", "寿命约 " + L3fmt(r.cycles) + " 次"]; }
LAB3D.charge = { cam: { d: 9.2, yaw: 0.3, pitch: 0.2 }, build(p, t, S, M) {
  const r = L3d_lm(M).charge(p.cap, p.C, p.temp, p.vmax, p.soc), n = r.pts.length, u = Math.min(1, (t % 9) / 7.5), fi = u * (n - 1), i0 = Math.floor(fi), i1 = Math.min(n - 1, i0 + 1), w = fi - i0, q = [0, 1, 2].map(k => r.pts[i0][k] * (1 - w) + r.pts[i1][k] * w);
  const ck = L3d_chargeCheck(p, r), cv = q[1] > r.cv + 0.01 && q[2] < p.C * 0.999, cur = L3d_cl(q[2] / Math.max(p.C, 1e-9), 0, 1), stC = ck[0] === "bad" ? "bad" : ck[0] === "warn" ? "gold" : "mint";
  const over = p.vmax > 4.25, cold = p.temp < 0 && p.C > 0.2, hot = p.temp > 45 || r.heat / (p.cap * 3.7) > 0.25, phC = cv ? "gold" : "mint";
  S.floor(5, 0);
  /* the cell: a 18650 or 21700 lying in its holder, or a prismatic aluminium can for big capacities (bigger for more Ah) */
  const cx = -2.3, cyl = p.cap <= 6, sw = over ? 0.35 * (0.4 + 0.6 * u) : 0; let pos, neg, top, box, fault;
  S.step("电芯", "先把要充电的锂电芯放好：小的圆柱电芯按正负极卡进电池座，带弹簧的那头接负极；大的方形电芯直接立在台上，两个接线柱朝上。");
  if (cyl) { const big = p.cap > 3.5, rc = big ? 0.3 : 0.25, hc = big ? 1.9 : 1.75, y = 0.12 + rc;
    S.box([cx, 0.08, 0], [hc / 2 + 0.22, 0.08, rc + 0.08], [0.4, 0.41, 0.44], { rough: 0.5, bev: 0.03 }); for (const sd of [-1, 1]) S.box([cx + sd * (hc / 2 + 0.17), y * 0.9, 0], [0.05, y * 0.8, rc + 0.06], [0.4, 0.41, 0.44], { rough: 0.5, bev: 0.02 });
    S.spring([cx - hc / 2 - 0.12, y, 0], [cx - hc / 2 - 0.005, y, 0], rc * 0.35, 0.012, 4, "steel"); S.rod([cx + hc / 2 + 0.03, y, 0], [cx + hc / 2 + 0.12, y, 0], rc * 0.45, "steel");
    L3P.cell(S, [cx - hc / 2, y, 0], hc, rc, [0.2, 0.42, 0.62], [1, 0, 0]);
    fault = () => { if (sw > 0) S.lathe([cx + hc / 2 - 0.01, y, 0], [[0, 0], [rc * 0.6, 0], [rc * 0.45, sw * 0.3], [0, sw * 0.38]], "steel", { axis: [1, 0, 0] });
      if (cold) S.rod([cx - hc / 2 + 0.02, y, 0], [cx + hc / 2 - 0.02, y, 0], rc * 1.06, "ice", { op: 0.45, rough: 0.9, tex: 3 }); };
    pos = [cx + hc / 2 + 0.12, y, 0]; neg = [cx - hc / 2 - 0.12, y, 0]; top = [cx, y + rc, 0]; box = [hc / 2 + 0.25, rc + 0.1, rc + 0.12, y]; }
  else { const k = Math.log10(p.cap / 6) / Math.log10(50), W = 1.3 + 0.9 * k, H = 1.2 + 0.9 * k, D = 0.45 + 0.35 * k, y = H / 2 + 0.02;
    S.box([cx, y, 0], [W / 2, H / 2, D / 2], "alu", { bev: 0.05 }); S.box([cx, y - H * 0.08, D / 2 + 0.004], [W * 0.4, H * 0.3, 0.003], [0.22, 0.42, 0.66], { rough: 0.4, bev: 0 });
    S.box([cx, H + 0.025, 0], [W * 0.1, 0.006, D * 0.2], [0.55, 0.56, 0.58], { metal: 1, bev: 0.004 });
    for (const [sd, m] of [[1, "alu"], [-1, "copper"]]) { S.box([cx + sd * W * 0.3, H + 0.06, 0], [0.16, 0.04, 0.14], [0.2, 0.2, 0.22], { rough: 0.6, bev: 0.01 }); S.rod([cx + sd * W * 0.3, H + 0.1, 0], [cx + sd * W * 0.3, H + 0.22, 0], 0.07, m); }
    fault = () => { if (sw > 0) for (const sd of [-1, 1]) S.blob([cx, y, sd * D / 2], [W * 0.46, H * 0.44, sw * 0.6], "alu", {});
      if (cold) S.box([cx, y, 0], [W / 2 + 0.03, H / 2 + 0.03, D / 2 + 0.03], "ice", { op: 0.4, rough: 0.9, tex: 3, bev: 0.06 }); };
    pos = [cx + W * 0.3, H + 0.22, 0]; neg = [cx - W * 0.3, H + 0.22, 0]; top = [cx, H + 0.02, 0]; box = [W / 2 + 0.08, H / 2 + 0.08, D / 2 + 0.1, y]; }
  /* the glass thermometer standing beside the cell */
  S.step("温度计", "再在电芯旁边立一支温度计，充电时随时看电池温度：太冷或太热都不能快充。");
  L3P.thermometer(S, [cx - 0.5, 0, -0.75], 1.7, L3d_cl((p.temp + 20) / 80, 0.02, 1), 1.3);
  /* the analyser: grey case, dial for the current, ten-light bar for the charge, binding posts, leads with clips */
  /* (switched off while it is being set up: the needle at zero, the lights dark) */
  const ax = 1.0, az = 0.8, ah = 0.62;
  S.step("电池分析仪", "接着把电池分析仪放在右边，先确认它的电源开关是关着的。表盘指示充电电流，那一排小灯显示充进去多少电。");
  S.box([ax, ah, az], [0.95, ah, 0.5], [0.8, 0.81, 0.83], { rough: 0.4, bev: 0.06 }); S.box([ax, ah, az + 0.5], [0.88, ah - 0.06, 0.004], [0.3, 0.31, 0.34], { rough: 0.5, bev: 0 });
  L3P.gauge(S, [ax - 0.45, ah + 0.18, az + 0.56], 0.3, S.building ? 0 : cur * 0.75, 0.85);
  for (let k = 0; k < 10; k++) { const on = !S.building && q[1] >= k * 10 + 5; S.box([ax + 0.18 + k * 0.065, ah + 0.18, az + 0.508], [0.022, 0.09, 0.004], on ? (cv ? [1, 0.78, 0.3] : [0.35, 0.95, 0.6]) : [0.2, 0.21, 0.23], { e: on ? 1.4 : 0, bev: 0 }); }
  const pR = [ax + 0.55, ah - 0.32, az + 0.5], pB = [ax + 0.25, ah - 0.32, az + 0.5]; S.rod(pR, L3d_add(pR, [0, 0, 0.12]), 0.05, [0.72, 0.12, 0.1], { rough: 0.35 }); S.rod(pB, L3d_add(pB, [0, 0, 0.12]), 0.05, [0.22, 0.22, 0.24], { rough: 0.35 });
  S.step("测试线和夹子", "然后接线：红线从分析仪的红色接线柱夹到电芯正极，黑线夹到负极。两个夹子千万不能碰在一起，会短路打火。", { at: L3d_add(pos, [0, 0.12, 0]) });
  const leadR = L3d_smooth([L3d_add(pR, [0, 0, 0.12]), [ax + 0.4, 0.06, az + 0.85], [-0.4, 0.06, 0.95], [pos[0] + 0.3, 0.1, 0.5], L3d_add(pos, [0.12, 0.05, 0])], 5), leadB = L3d_smooth([L3d_add(pB, [0, 0, 0.12]), [ax, 0.06, az + 0.7], [-0.6, 0.06, 0.8], [neg[0] - 0.3, 0.1, 0.4], L3d_add(neg, [-0.12, 0.05, 0])], 5);
  S.tube(leadR, 0.028, [0.72, 0.12, 0.1], { rough: 0.45 }); S.tube(leadB, 0.028, [0.25, 0.25, 0.27], { rough: 0.45 });
  for (const [P, c] of [[pos, [0.72, 0.12, 0.1]], [neg, [0.25, 0.25, 0.27]]]) { S.box(L3d_add(P, [0, 0.06, 0]), [0.07, 0.035, 0.05], "steel", { bev: 0.015 }); S.box(L3d_add(P, [0, 0.12, 0]), [0.08, 0.035, 0.055], c, { rough: 0.45, bev: 0.02 }); }
  /* the monitor with the charge curve: time across, charge (green) and current (orange) up, 80 % marked */
  const mc = [2.85, 1.7, -0.9], mw = 2.8, mh = 1.85;
  S.step("显示器", "再把显示器立在后面，用数据线接到分析仪上，充电的曲线会画在屏幕上。");
  S.rod([mc[0], 0.02, mc[2] - 0.1], [mc[0], mc[1] - mh / 2, mc[2] - 0.1], 0.06, "alu"); S.box([mc[0], 0.02, mc[2] - 0.1], [0.45, 0.02, 0.3], "alu", { bev: 0.01 });
  L3P.screen(S, mc, mw, mh, [0.05, 0.08, 0.12], S.building ? 0 : 0.5); const zs = mc[2] + 0.045, T = Math.max(r.t100, 1e-6), X = m => mc[0] - mw * 0.42 + m / T * mw * 0.84, Y = s => mc[1] - mh * 0.4 + s / 100 * mh * 0.8;
  /* charging: the curves on the screen, current along the red lead, and what goes wrong with the cell */
  S.step("开始充电", "最后打开分析仪开始充电：先用不变的电流充，绿线很快往上走；快满时改成不变的电压，橙色的电流线慢慢降下来。");
  fault();
  if (over && u > 0.45) L3d_smoke(S, cyl ? pos : top, [0.2, 1.1, 0], t, 4, 0.25, 0.5);
  if (hot) L3d_heat(S, [cx, top[1] + 0.15, 0], 0.9, 0.8, t, "hot");
  if (over || cold) { const [bw, bh, bd, by] = box; S.path([[cx - bw, by - bh, bd], [cx + bw, by - bh, bd], [cx + bw, by + bh, bd], [cx - bw, by + bh, bd]], 0.012, "bad", { closed: true }); }
  if (cur > 0.01) L3d_flow(S, leadR, t, 0.15 + 0.6 * cur, phC, 0.04, 3);
  S.path([[X(0), Y(0), zs], [X(T) + 0.05, Y(0), zs]], 0.006, "dim", { a: 0.7 }); S.path([[X(0), Y(0), zs], [X(0), Y(100) + 0.05, zs]], 0.006, "dim", { a: 0.7 }); S.path([[X(0), Y(80), zs], [X(T), Y(80), zs]], 0.004, "dim", { a: 0.5 });
  const st = Math.max(1, Math.ceil(n / 160)), sp = r.pts.filter((_, i) => i % st === 0 || i === n - 1);
  S.path(sp.map(z => [X(z[0]), Y(z[1]), zs]), 0.014, "mint"); S.path(sp.map(z => [X(z[0]), Y(z[2] / Math.max(p.C, 1e-9) * 75), zs]), 0.011, "hot", { a: 0.85 });
  if (r.t80 > 0) S.path([[X(r.t80), Y(0), zs], [X(r.t80), Y(80), zs]], 0.005, "dim", { a: 0.6 });
  S.ball([X(q[0]), Y(q[1]), zs], 0.05, "gold", { ov: true }); S.ball([X(q[0]), Y(cur * 75), zs], 0.04, "hot", { ov: true });
  const mm = v => v >= 120 ? L3fmt(v / 60) + " 小时" : L3fmt(v) + " 分钟";
  S.label(top, "电量 " + L3fmt(q[1]) + "%", phC);
  S.label([L3d_cl(X(r.t80), X(0), X(T)), Y(80), zs], "充到八成 " + mm(r.t80), "ink");
  S.label([ax - 0.45, ah + 0.5, az + 0.55], ck[1], stC);
  return { at: [0.3, 1.0, 0.3] }; } };

/* ---- a language model on a graphics card, shown with things you could put on a desk: the bare accelerator board (GPU die
   in the middle, memory stacks beside it, the memory bus between them carrying data faster for more bandwidth); the
   memory as a graduated glass cylinder filled with layers of liquid — the model's weights, a layer of cache for each
   user, the system's share — spilling over onto the bench when it does not fit; words leaving the chip as letter tiles;
   and the document as pages in a wooden tray under a glass case as long as the context window: pages outside the case
   are never read ---- */
LAB3D.llm = { cam: { d: 10.8, yaw: 0.45, pitch: 0.3 }, build(p, t, S, M) {
  const r = L3d_lm(M).llm(p.B, [16, 8, 4][p.bits], p.vram, p.ctx, p.users, p.bw), top = Math.max(r.total, p.vram), u = 3.1 / top, tx = -2.1, long = p.doc > p.ctx;
  S.floor(5, 0);
  /* the accelerator board: circuit board, gold edge fingers, power stages, the GPU die on its interposer, memory stacks */
  const bx = 1.0, bz = -0.35, bus = [];
  S.step("电路板", "先把显卡的电路板平放在桌上：一边金色的一排是插进主板的金手指，另一边一排小方块是给芯片供电的电源模块。");
  S.box([bx, 0.05, bz], [1.55, 0.035, 1.0], "pcb", { ts: 1.4, bev: 0.01 }); S.box([bx, 0.05, bz + 1.0], [1.2, 0.03, 0.04], "gold", { bev: 0.005 });
  for (let k = 0; k < 8; k++) S.box([bx - 1.3 + k * 0.12, 0.13, bz - 0.82], [0.045, 0.045, 0.045], [0.45, 0.46, 0.48], { rough: 0.5, bev: 0.008 });
  S.step("图形芯片", "再把图形芯片连同下面的中介层装到电路板正中，对准焊点压平。大模型的全部计算都在这块芯片上做。");
  S.box([bx, 0.1, bz], [0.95, 0.012, 0.62], [0.32, 0.36, 0.42], { metal: 0.6, rough: 0.3, bev: 0.004 }); S.box([bx, 0.13, bz], [0.36, 0.022, 0.32], "silicon", { rough: 0.12, bev: 0.004 });
  const nH = L3d_cl(Math.ceil(p.vram / 24), 2, 8), per = Math.ceil(nH / 2), sp = 0.1 + Math.log10(p.bw) * 0.2;
  S.step("显存", "接着在芯片两边装上显存颗粒。金色的细线是连接它们的显存总线，带宽越大，数据来回跑得越快。");
  for (let k = 0; k < nH; k++) { const sd = k < per ? -1 : 1, j = k % per, z = bz + (j - (per - 1) / 2) * Math.min(0.3, 1.1 / per), x = bx + sd * 0.62, hb = [x, 0.155, z];
    S.box(hb, [0.13, 0.045, Math.min(0.12, 0.5 / per)], [0.5, 0.51, 0.54], { metal: 0.7, rough: 0.3, bev: 0.006 });
    const a = [x - sd * 0.13, 0.115, z], b = [bx + sd * 0.36, 0.115, bz + (z - bz) * 0.6]; for (const dz of [-0.04, 0, 0.04]) S.rod(L3d_add(a, [0, 0, dz]), L3d_add(b, [0, 0, dz]), 0.006, "gold", { bev: 0 });
    bus.push(sd < 0 ? [a, b] : [b, a]); }
  /* the memory: a graduated cylinder as tall as the card's memory; weights, a cache layer per user, the system's share */
  const R0 = 0.55, hT = p.vram * u;
  S.step("量筒", "然后在左边立一个量筒，它代表显存：量筒有多高，显存就有多大。");
  L3P.cylinder(S, [tx, 0, 0], R0, hT, 0); const b0 = R0 * 0.42 + 0.04, ri = R0 * 0.9, fill = [[0.2, 0.6, 0.55], [0.95, 0.62, 0.28], [0.85, 0.47, 0.22], [0.6, 0.62, 0.65]];
  /* the document: pages standing in a wooden tray, a glass case over the part the model can read at once */
  const v = 5.8 / Math.max(p.doc, p.ctx), zT = 1.75, x0 = -3.1, Lw = p.ctx * v, Ld = p.doc * v;
  S.step("文档托盘", "再在前面放一个木托盘，把要让模型读的文档一页一页竖着插进去。");
  S.box([x0 + Math.max(Lw, Ld) / 2, 0.05, zT], [Math.max(Lw, Ld) / 2 + 0.08, 0.05, 0.34], "wood", { bev: 0.02 });
  const nS = L3d_cl(Math.round(Ld / 0.2), 1, 34), sw = Ld / nS; for (let k = 0; k < nS; k++) { const x = x0 + (k + 0.5) * sw, outC = x > x0 + Lw + 1e-6; S.box([x, 0.3, zT], [0.008, 0.2, 0.24], outC ? [0.55, 0.55, 0.55] : "paper", { rz: -0.12, bev: 0.002 }); }
  const gw = [x0 + Lw / 2, 0.32, zT], gh = [Lw / 2 + 0.04, 0.26, 0.3];
  S.step("玻璃罩", "接着在托盘上罩一个玻璃罩。它有多长，模型一次就能读多少，这叫上下文长度；罩子外面的页它读不到。");
  S.box(gw, gh, "glass", { op: 0.12, bev: 0.01 }); S.edges(gw, gh);
  /* running: the model poured into memory, data on the memory bus, the words coming out */
  S.step("运行模型", "最后加载模型开始运行：量筒里倒进液体，下层是模型参数，上面一层层是每个用户的缓存，装不下就会溢出来；飞出来的字块就是生成的字。");
  for (const q of bus) L3d_flow(S, q, t, sp, "gold", 0.016, 2, 0.12);
  let yy = b0; const layer = (h, c) => { const h2 = Math.min(h, Math.max(0, b0 + hT * 0.98 - yy)); if (h2 > 0.002) S.rod([tx, yy, 0], [tx, yy + h2, 0], ri, c, { rough: 0.18, bev: 0.002 }); yy += h; };
  layer(r.w * u, fill[0]); if (p.users <= 24) for (let k = 0; k < p.users; k++) layer(r.kv / p.users * u, fill[1 + k % 2]); else layer(r.kv * u, fill[1]); layer(1 * u, fill[3]);
  /* what does not fit spills over the rim, down the glass and onto the bench */
  if (!r.fits) { const ex = (r.total - p.vram) * u, rim = b0 + hT; S.blob([tx, rim + 0.02, 0], [ri * 1.05, Math.min(0.25, ex * 0.3) + 0.04, ri * 1.05], "water", { color: [0.85, 0.25, 0.2], op: 0.75 });
    for (const a of [0.4, 2.2, 4.0]) { const c = [Math.cos(a), Math.sin(a)], s0 = [tx + c[0] * R0 * 1.22, rim, c[1] * R0 * 1.22]; S.tube([s0, [tx + c[0] * R0 * 1.08, rim * 0.5, c[1] * R0 * 1.08], [tx + c[0] * R0 * 1.15, 0.05, c[1] * R0 * 1.15]], 0.035, "water", { color: [0.85, 0.25, 0.2], op: 0.75 }); }
    const pr = Math.min(1.6, R0 * 1.3 + Math.sqrt(ex) * 0.6); S.blob([tx + 0.2, 0.012, 0.2], [pr, 0.012, pr * 0.8], "water", { color: [0.85, 0.25, 0.2], op: 0.75, rough: 0.05 }); }
  /* the words coming out as letter tiles, faster with more bandwidth per gigabyte of weights */
  const path = [[bx, 0.2, bz], [bx + 0.6, 1.1, bz + 0.1], [bx + 1.4, 1.9, bz + 0.2], [bx + 2.4, 2.3, bz + 0.3]]; S.path(path, 0.006, "dim", { a: 0.35 });
  if (r.fits) { const rate = L3d_cl(Math.log10(1 + r.tok) * 0.35, 0.04, 1.2); for (let k = 0; k < 8; k++) { const f = (t * rate + k / 8) % 1; S.box(L3d_along(path, f), [0.07, 0.07, 0.018], [0.93, 0.89, 0.8], { ry: 0.4, rz: f * 1.2, rough: 0.5, tex: 2, bev: 0.012, a: f < 0.08 ? f / 0.08 : 1 }); } }
  if (long) S.path([[x0 + Lw + 0.06, 0.56, zT], [x0 + Ld + 0.04, 0.56, zT]], 0.012, "bad");
  S.label([tx, b0 + Math.max(hT, r.total * u) + 0.25, 0], "需要 " + L3fmt(r.total) + " / " + p.vram + " GB", r.fits ? "mint" : "bad");
  S.label(r.fits ? path[3] : [bx, 0.2, bz], r.fits ? "每人 " + L3fmt(r.tok) + " 词元/秒" : "装不下 一个字也出不来", !r.fits ? "bad" : r.tok < 5 ? "gold" : "mint");
  if (long) S.label([L3d_cl(x0 + (Lw + Ld) / 2, -2.6, 2.6), 0.56, zT], "文档超出 " + L3fmt(p.doc - p.ctx) + " 千词元", "bad");
  else if (r.kv > r.w) S.label([tx + ri, b0 + (r.w + r.kv / 2) * u, 0.3], "缓存比模型还大", "gold");
  else S.label([x0 + Lw / 2, 0.58, zT], "上下文 " + p.ctx + " 千词元", "blue");
  return { at: [0, 1.5, 0.4] }; } };
