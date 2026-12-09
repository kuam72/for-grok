/* Virtual lab in three dimensions, part d: the "design a whole machine" experiments of lab_5.js — an electric car at
   its charger, a phone opened up, a desktop computer behind its glass side, a two-stage rocket flying its path, an
   airliner over its runway, a walking leg exoskeleton, a robot being pushed, a 3D printer laying layers, an off-grid
   solar home through a week, a chip lifted off its wafer, a charging lithium cell and a language model in graphics memory.
   Each machine is built from the experiment's own values with the same LABMATH formulas as the flat drawing: its parts
   grow and shrink with the choices (battery size, panel count, layer height…), and the part that makes the design fail
   turns red. Heavy calculations are kept in a small cache here, never written into the experiment's values. */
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
const L3d_mix = (a, b, f) => { const A = typeof a === "string" ? LAB3D_COL[a] : a, B = typeof b === "string" ? LAB3D_COL[b] : b; f = L3d_cl(f, 0, 1); return [A[0] + (B[0] - A[0]) * f, A[1] + (B[1] - A[1]) * f, A[2] + (B[2] - A[2]) * f]; };
/* the point a fraction f of the way along a polyline */
function L3d_along(pts, f) { const L = []; let tot = 0; for (let i = 1; i < pts.length; i++) { const d = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1], pts[i][2] - pts[i - 1][2]); L.push(d); tot += d; }
  let s = L3d_cl(f, 0, 1) * tot; for (let i = 0; i < L.length; i++) { if (s <= L[i] || i === L.length - 1) { const k = L[i] > 0 ? L3d_cl(s / L[i], 0, 1) : 0, a = pts[i], b = pts[i + 1]; return [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, a[2] + (b[2] - a[2]) * k]; } s -= L[i]; }
  return pts[0]; }
/* a fan: a ring and blades turning about the axis "x", "y" or "z" */
function L3d_fan(S, c, R, axis, ang, col) { S.ring(c, R, Math.max(0.012, R * 0.06), "steel", { axis, n: 28, a: 0.7 });
  for (let k = 0; k < 3; k++) { const a = ang + k * 2.0944, o = axis === "x" ? { rx: a } : axis === "y" ? { ry: a } : { rz: a }, h = axis === "x" ? [0.01, R * 0.85, R * 0.16] : axis === "y" ? [R * 0.85, 0.01, R * 0.16] : [R * 0.85, R * 0.16, 0.01];
    S.box(c, h, col, { ...o, a: 0.75 }); } }

/* ---- electric car, parked at a fast charger ---- */
LAB3D.ev = { cam: { d: 9.5, yaw: 0.72, pitch: 0.3 }, build(p, t, S, M) {
  const r = L3d_memo("ev" + [p.bat, p.motor, p.body, p.cda, p.charger, p.awd], () => L3d_lm(M).ev(p.bat, p.motor, p.body, p.cda, p.charger, p.awd));
  const slow = r.top < 140, grip = r.grip > 0.85 && p.motor > 150, heavy = r.mBat / r.m > 0.38;
  const hl = L3d_cl(1.7 + (p.body - 800) / 1700 * 0.6, 1.6, 2.4), hw = 0.92, wr = 0.4, by = 0.74, bh = 0.3, cab = L3d_cl(0.36 + (p.cda - 0.4) / 0.8 * 0.42, 0.3, 0.85);
  S.grid(5, 1, 0, "dim", { a: 0.18 });
  /* body: a see-through shell, rounded nose and tail, glass cabin */
  S.box([0, by, 0], [hl - 0.3, bh, hw], "blue", { a: 0.4 }); S.edges([0, by, 0], [hl - 0.3, bh, hw], "glass", { a: 0.5 });
  S.blob([hl - 0.32, by - 0.02, 0], [0.32, bh * 0.95, hw * 0.98], "blue", { a: 0.4 }); S.blob([-hl + 0.3, by, 0], [0.3, bh, hw * 0.98], "blue", { a: 0.4 });
  S.blob([-0.12 * hl, by + bh - 0.02, 0], [hl * 0.56, cab, hw * 0.86], "glass", { a: 0.4 });
  for (const z of [-0.6, 0.6]) { S.ball([hl - 0.08, by + 0.08, z], 0.08, "gold", { glow: 0.8 }); S.ball([-hl + 0.04, by + 0.1, z], 0.07, "bad", { glow: 0.6 }); }
  /* wheels and axles; the tyres turn red when the grip, not the motor, limits the acceleration */
  const ax = hl - 0.62;
  for (const x of [-ax, ax]) { S.rod([x, wr, -hw + 0.15], [x, wr, hw - 0.15], 0.04, "steel");
    for (const s of [-1, 1]) { const z = s * (hw - 0.02); S.rod([x, wr, z - 0.15], [x, wr, z + 0.15], wr, grip ? "bad" : [0.3, 0.32, 0.35], { glow: grip ? 0.3 : 0 }); S.rod([x, wr, z + s * 0.14], [x, wr, z + s * 0.17], wr * 0.55, "steel"); } }
  /* battery modules in the floor: longer and thicker as the pack grows */
  const nMod = L3d_cl(Math.round(p.bat / 12.5), 2, 12), Lb = (2 * hl - 1.4) * (0.35 + 0.65 * p.bat / 150), hb = 0.05 + 0.09 * p.bat / 150, step = Lb / nMod;
  for (let k = 0; k < nMod; k++) S.box([-Lb / 2 + step * (k + 0.5), 0.46 + hb, 0], [step / 2 - 0.02, hb, hw * 0.72], heavy ? "bad" : "hot", { glow: 0.25, a: 0.9 });
  /* motor on the rear axle, and on the front one too with four-wheel drive */
  const rM = 0.1 + Math.min(1, p.motor / 800) * 0.2;
  for (const x of p.awd ? [-ax, ax] : [-ax]) S.rod([x, wr, -0.32], [x, wr, 0.32], rM, slow ? "bad" : "mint", { glow: 0.35 });
  /* the charger and its cable; energy runs along it at the rate the battery accepts */
  const px = -hl - 0.9, pz = 1.5, pw = 0.15 + Math.min(1, p.charger / 480) * 0.25;
  S.box([px, 0.8, pz], [pw, 0.8, 0.22], "steel", { a: 0.85 }); S.box([px + pw + 0.01, 1.25, pz], [0.01, 0.18, 0.14], r.cLimited ? "bad" : "mint", { glow: 0.6 });
  const cable = [[px + pw, 1.0, pz - 0.1], [px + pw + 0.3, 0.35, pz - 0.2], [-hl - 0.1, 0.4, hw + 0.2], [-hl + 0.35, by + 0.12, hw + 0.02]];
  S.path(cable, 0.035, r.cLimited ? "bad" : "gold", { a: 0.9 });
  const sp = 0.15 + Math.min(1, r.pc / 300) * 0.8; for (let k = 0; k < 4; k++) S.ball(L3d_along(cable, (t * sp + k / 4) % 1), 0.06, r.cLimited ? "bad" : "gold", { glow: 0.9 });
  /* air flowing over the roof: more drag area, denser lines */
  const nF = p.cda > 0.85 ? 3 : 2; for (let k = 0; k < nF; k++) { const z = (k - (nF - 1) / 2) * 0.55, pts = []; for (let i = 0; i <= 24; i++) { const x = hl + 0.9 - (2 * hl + 1.8) * i / 24, xr = x / (hl * 0.62), roof = Math.abs(xr) < 1 ? cab * Math.sqrt(1 - xr * xr) : 0; pts.push([x, by + bh + 0.12 + roof + 0.05 * k, z]); }
    S.path(pts, 0.018, "glass", { a: 0.25 + 0.4 * (p.cda - 0.4) / 0.8 }); S.ball(L3d_along(pts, (t * 0.5 + k * 0.33) % 1), 0.045, "glass", { glow: 0.6 }); }
  S.label([0.6, by + bh + cab + 0.6, 0], "0→100 " + (isFinite(r.t100) ? L3fmt(r.t100) + " 秒" : "到不了"), isFinite(r.t100) ? "gold" : "bad");
  S.label([hl * 0.4, -0.2, hw + 0.4], (heavy ? "电池占车重 " + L3fmt(r.mBat / r.m * 100) + "%" : "高速续航 " + L3fmt(r.r120) + " km"), heavy ? "bad" : "hot");
  if (slow) S.label([-ax, wr + 0.75, -hw - 0.4], "电机太小 最高 " + L3fmt(r.top) + " km/h", "bad");
  else if (r.cLimited) S.label([px + 1.0, -0.3, pz], "电池只收 " + L3fmt(r.pc) + " kW", "bad");
  else if (grip) S.label([ax, wr + 0.85, hw + 0.4], "轮胎抓不住", "bad");
  else S.label([px + 1.0, -0.3, pz], "充到八成 " + (r.tCharge >= 90 ? L3fmt(r.tCharge / 60) + " 小时" : L3fmt(r.tCharge) + " 分钟"), "gold");
  return { at: [-0.8, 0.9, 0.3] }; } };

/* ---- a phone, its back see-through: battery, chip, screen ---- */
LAB3D.phone = { cam: { d: 8.5, yaw: 0.62, pitch: 0.16 }, build(p, t, S, M) {
  const r = L3d_lm(M).phone(p.mah, p.inch, [2400, 2772, 3200][p.res], p.nits, [60, 90, 120][p.hz], [4, 8, 12][p.soc], p.thick, p.chg);
  const hmm = p.inch * 25.4 * 20 / Math.sqrt(481), k = Math.min(0.022, 3.4 / hmm), H = hmm * k, W = H * 9 / 20, T = Math.max(0.1, p.thick * k * 1.8), y0 = 0.25, cy = y0 + H / 2;
  const tooBig = r.share > 0.5, heat = r.tGame > 52 ? "bad" : r.tGame > 45 ? "hot" : "mint", fastC = r.cRate > 6;
  S.grid(3, 0.5, 0, "dim", { a: 0.18 }); S.box([0, 0.1, 0], [W / 2 + 0.15, 0.1, T / 2 + 0.3], "steel", { a: 0.5 });
  S.box([0, cy, 0], [W / 2, H / 2, T / 2], "steel", { a: 0.14 }); S.edges([0, cy, 0], [W / 2, H / 2, T / 2], "steel", { a: 0.7 });
  /* the screen: brighter with more nits; the rows scroll faster at a higher refresh rate */
  const b = L3d_cl(p.nits / 2000, 0.05, 1);
  S.box([0, cy, T / 2 + 0.012], [W / 2 - 0.05, H / 2 - 0.06, 0.01], [0.25 + 0.3 * b, 0.4 + 0.35 * b, 0.6 + 0.35 * b], { a: 0.22 + 0.15 * b, glow: 0.15 + 0.5 * b });
  const hz = [60, 90, 120][p.hz], room = H - 0.5; for (let i = 0; i < 5; i++) { const y = cy + H / 2 - 0.25 - ((i * room / 5 + t * 0.25 * hz / 60) % room); S.box([0, y, T / 2 + 0.03], [W * 0.32, Math.max(0.02, H * 0.012), 0.006], "glass", { a: 0.55, glow: 0.3 * b }); }
  /* battery from the bottom up: its share of the inside; red and sticking out when it cannot fit */
  const f = L3d_cl(r.share * 1.25, 0.05, 1.15), bH = f * (H - 0.2), byc = cy - H / 2 + 0.1 + bH / 2;
  S.box([0, byc, 0], [W * 0.38, bH / 2, T * 0.3], tooBig ? "bad" : "hot", { glow: tooBig ? 0.45 : 0.15, a: 0.85 });
  /* the chip near the top, and heat rising when gaming makes the body hot */
  const chipY = cy + H * 0.36; S.box([0, chipY, 0], [W * 0.13, W * 0.13, T * 0.22], heat, { glow: 0.2 + 0.6 * L3d_cl((r.tGame - 30) / 30, 0, 1) });
  S.rod([-W * 0.25, cy + H * 0.38, -T / 2], [-W * 0.25, cy + H * 0.38, -T / 2 - 0.06], W * 0.13, "steel"); S.ring([-W * 0.25, cy + H * 0.38, -T / 2 - 0.065], W * 0.09, 0.02, "glass", { axis: "z", n: 24 });
  if (r.tGame > 40) { const n = Math.min(6, Math.floor((r.tGame - 40) / 4) + 1); for (let i = 0; i < n; i++) { const ph = (t * 0.4 + i / n) % 1; S.ball([((i % 3) - 1) * W * 0.25, cy + H / 2 + 0.1 + ph * 0.7, 0], 0.07 + 0.1 * ph, heat, { a: 0.4 * (1 - ph), glow: 0.5 }); } }
  /* charging cable out of the bottom */
  const cab = [[0, y0 + 0.02, T / 2 + 0.05], [0, 0.22, T / 2 + 0.45], [0.9, 0.06, T / 2 + 0.7], [1.9, 0.06, T / 2 + 0.7]];
  S.path(cab, 0.03, fastC ? "bad" : "dim", { a: 0.9 }); const sp = 0.1 + Math.min(1, p.chg / 240) * 0.9; for (let k = 0; k < 3; k++) S.ball(L3d_along(cab, (t * sp + k / 3) % 1), 0.05, fastC ? "bad" : "gold", { glow: 0.9 });
  S.label([0, cy + H / 2 + 0.3 + (r.tGame > 40 ? 0.5 : 0), 0], "玩游戏 " + L3fmt(r.tGame) + " °C", heat === "mint" ? "ink" : heat);
  S.label([W / 2 + 1.0, cy + H * 0.15, 0], "看视频 " + L3fmt(r.hVideo) + " 小时", "mint");
  if (tooBig) S.label([W / 2 + 1.0, cy - H * 0.2, 0], "电池塞不进去", "bad");
  else if (fastC) S.label([1.9, 0.4, T / 2 + 0.7], "充电 " + L3fmt(r.cRate) + " 倍率 太猛", "bad");
  else S.label([W / 2 + 1.0, cy - H * 0.2, 0], "重 " + L3fmt(r.mass) + " 克", r.mass > 230 ? "gold" : "dim");
  return { at: [0.2, cy, 0] }; } };

/* ---- a desktop computer seen through its glass side ---- */
LAB3D.pc = { cam: { d: 8.6, yaw: 1.0, pitch: 0.25 }, build(p, t, S, M) {
  const r = L3d_lm(M).pc(p.cpu, p.gpu, [8, 16, 32, 64][p.ram], p.psu, p.cool, p.res, p.task), ram = [8, 16, 32, 64][p.ram], over = r.peak > p.psu, tight = !over && p.psu < r.peak * 1.25, hotC = r.raw > 95, cpuNeck = p.task === 1 && r.cpuFps < r.gpuFps * 0.7;
  S.grid(4, 0.5, 0, "dim", { a: 0.15 }); S.box([0, 1.7, 0], [0.8, 1.7, 1.7], "glass", { a: 0.06 }); S.edges([0, 1.7, 0], [0.8, 1.7, 1.7], "glass", { a: 0.6 });
  S.box([-0.74, 1.95, -0.05], [0.02, 1.25, 1.35], [0.18, 0.4, 0.28], { a: 0.9 });
  /* processor: its colour is its temperature */
  const cpuC = hotC ? "bad" : r.temp > 85 ? "hot" : cpuNeck ? "gold" : "mint", cy = 2.5, cz = 0.35, spin = t * (4 + r.temp / 15);
  S.box([-0.66, cy, cz], [0.06, 0.22, 0.22], cpuC, { glow: 0.3 + 0.5 * L3d_cl((r.raw - 40) / 60, 0, 1) });
  if (p.cool === 0) { S.rod([-0.6, cy, cz], [-0.42, cy, cz], 0.3, "steel", { a: 0.35 }); L3d_fan(S, [-0.4, cy, cz], 0.28, "x", spin, hotC ? "bad" : "steel"); }
  else if (p.cool === 1) { for (let i = 0; i < 9; i++) S.box([-0.5 + i * 0.075, cy, cz], [0.012, 0.45, 0.4], hotC ? "bad" : "steel", { a: 0.85 });
    for (const dz of [-0.12, 0.12]) S.rod([-0.62, cy - 0.1, cz + dz], [0.15, cy - 0.1, cz + dz], 0.025, "hot"); L3d_fan(S, [-0.2, cy, cz + 0.44], 0.38, "z", spin, "steel"); }
  else { S.rod([-0.6, cy, cz], [-0.45, cy, cz], 0.17, "steel"); S.box([0, 3.25, -0.1], [0.45, 0.08, 1.3], hotC ? "bad" : "steel", { a: 0.85 });
    for (const z of [-0.95, -0.1, 0.75]) L3d_fan(S, [0, 3.1, z], 0.34, "y", spin, "steel");
    S.path([[-0.45, cy + 0.05, cz], [-0.2, 2.9, cz + 0.4], [-0.25, 3.2, 1.2]], 0.035, "blue"); S.path([[-0.45, cy - 0.05, cz], [-0.1, 2.8, cz - 0.2], [-0.25, 3.2, -1.3]], 0.035, "blue"); }
  /* memory sticks: more and taller with more memory, gold when too little for the job */
  const nR = [1, 2, 2, 4][p.ram], hR = [0.2, 0.24, 0.28, 0.32][p.ram]; for (let i = 0; i < nR; i++) S.box([-0.64, cy, -0.12 - i * 0.11], [0.08, hR, 0.025], ram < r.need ? "gold" : "violet", { glow: 0.25 });
  /* graphics card: longer for a bigger card; gold when it is the frame-rate limit */
  const gy = 1.55; if (p.gpu > 0) { const Lg = [0, 1.5, 1.85, 2.2][p.gpu], h = 0.1 + 0.03 * p.gpu, z0 = -1.55 + Lg / 2, nf = p.gpu >= 2 ? 3 : 2, gC = p.task === 1 && !cpuNeck && r.gpuFps < r.cpuFps ? "gold" : [0.42, 0.44, 0.5];
    S.box([-0.36, gy, z0], [0.36, h, Lg / 2], gC, { a: 0.92 }); for (let i = 0; i < nf; i++) L3d_fan(S, [-0.36, gy - h - 0.03, -1.55 + Lg * (i + 0.5) / nf], Math.min(0.3, Lg / nf / 2 - 0.03), "y", -spin * 1.3, "steel"); }
  /* power supply at the bottom: bigger rating, bigger box; red when the peak load is above its rating */
  const hz = 0.42 + 0.25 * p.psu / 1600, psZ = -1.7 + hz + 0.05, psC = over ? "bad" : tight ? "gold" : "steel";
  S.box([-0.05, 0.3, psZ], [0.7, 0.26, hz], psC, { a: 0.9, glow: over ? 0.5 : 0 }); S.ring([0.66, 0.3, psZ], 0.2, 0.02, "dim", { axis: "x", n: 24 });
  const cab1 = [[0.3, 0.56, psZ + 0.2], [0.3, 1.0, 0.2], [0, gy + 0.2, 0.2]], cab2 = [[0.0, 0.56, psZ - 0.1], [-0.3, 1.6, -1.2], [-0.68, 3.0, -0.9]];
  for (const c of p.gpu > 0 ? [cab1, cab2] : [cab2]) { S.path(c, 0.025, over ? "bad" : "gold", { a: 0.7 }); for (let k = 0; k < 3; k++) S.ball(L3d_along(c, (t * (0.15 + r.power / 900) + k / 3) % 1), 0.04, over ? "bad" : "gold", { glow: 0.9 }); }
  S.label([0.9, 0.35, -0.9], "峰值 " + L3fmt(r.peak) + " / 电源 " + p.psu + " W", over ? "bad" : tight ? "gold" : "mint");
  S.label([0.4, 3.05, 1.2], "处理器 " + L3fmt(r.temp) + " °C" + (hotC ? " 降频" : ""), hotC ? "bad" : r.temp > 85 ? "gold" : "ink");
  const perf = p.task === 1 ? L3fmt(r.fps) + " 帧 " + (r.cpuFps < r.gpuFps ? "处理器在拖后腿" : "看显卡") : p.task === 3 ? (r.model ? "能跑约 " + L3fmt(r.model * 10) + " 亿参数" : "没有显卡 跑不快") : p.task === 2 ? "渲染速度 " + L3fmt(r.render) : "功耗 " + L3fmt(r.power) + " W";
  S.label([0, 3.85, 0], perf, cpuNeck || (p.task === 3 && !r.vram) ? "gold" : "blue");
  return { at: [0, 1.75, 0] }; } };

/* ---- a two-stage rocket flying its computed path to orbit ---- */
LAB3D.launch = { cam: { d: 12, yaw: 0.28, pitch: 0.16 }, build(p, t, S, M) {
  const r = L3d_memo("launch" + [p.twr, p.isp1, p.isp2, p.frac, p.split, p.turn], () => { const o = L3d_lm(M).launch(p.twr, p.isp1, p.isp2, p.frac / 100, p.split / 100, p.turn), xs = o.pts.map(q => q[0]), hs = o.pts.map(q => q[1]);
    return { o, xm: Math.max(300, ...xs) * 1.05, ym: Math.max(250, ...hs) * 1.1 }; }), o = r.o, broke = o.maxq > 60000, good = o.orbit && !broke;
  const P = q => [-3.9 + q[0] / r.xm * 7.8, 0.05 + q[1] / r.ym * 4.2, 0], m1 = Math.max(0, 1 - p.frac / 100 - p.split / 100);
  S.grid(5, 1, 0, "dim", { a: 0.18 }); const yK = P([0, 100])[1]; S.box([0, yK, 0], [4.8, 0.004, 1.2], "glass", { a: 0.1 }); S.lines([[-4.8, yK, -1.2], [4.8, yK, -1.2], [-4.8, yK, 1.2], [4.8, yK, 1.2]], "glass", { a: 0.4 });
  S.rod([-4.3, 0, 0], [-4.3, 1.6, 0], 0.05, "steel", { a: 0.8 }); S.box([-3.9, 0.03, 0], [0.45, 0.03, 0.45], "steel", { a: 0.6 });
  const n = o.pts.length, st = Math.max(1, Math.ceil(n / 400)), line = o.pts.filter((q, i) => i % st === 0 || i === n - 1).map(P);
  if (line.length > 1) S.path(line, 0.035, good ? "mint" : o.escape ? "gold" : "bad", { a: 0.85, glow: 0.2 });
  let sepI = -1; for (const [x, y] of o.events) { S.ball(P([x, y]), 0.1, "hot", { glow: 0.6 }); let best = Infinity; o.pts.forEach((q, i) => { const d = Math.hypot(q[0] - x, q[1] - y); if (d < best) { best = d; sepI = i; } }); }
  const l1 = 0.4 + 0.75 * m1, l2 = 0.18 + 1.0 * p.split / 100, l3 = 0.12 + 2.2 * p.frac / 100, rr = 0.12;
  const rocket = (tip0, d, first, burn, col) => { const L = (first ? l1 : 0) + l2 + l3, lift = Math.max(0, 0.06 - (tip0[1] - d[1] * L)), tip = [tip0[0], tip0[1] + lift, tip0[2]], tail = [tip[0] - d[0] * L, tip[1] - d[1] * L, tip[2] - d[2] * L], at = s => [tail[0] + d[0] * s, tail[1] + d[1] * s, tail[2] + d[2] * s];
    if (first) S.rod(tail, at(l1), rr, col || "ink"); const b2 = first ? l1 : 0; S.rod(at(b2), at(b2 + l2), rr * 0.9, col || "steel"); S.cone(at(b2 + l2), tip, rr * 0.9, col || "gold");
    if (burn) S.cone(tail, [tail[0] - d[0] * (0.35 + 0.12 * Math.sin(t * 30)), tail[1] - d[1] * (0.35 + 0.12 * Math.sin(t * 30)), tail[2] - d[2] * (0.35 + 0.12 * Math.sin(t * 30))], rr * 1.1, "hot", { glow: 1, a: 0.85 }); };
  let tag = [0, 1.7, 0];
  if (o.fail === "twr" || o.fail === "mass") { const L = l1 + l2 + l3; rocket([-3.9, 0.06 + L, 0], [0, 1, 0], o.fail === "twr", o.fail === "twr", "bad"); tag = [-3.0, L + 0.7, 0]; }
  else { const u = Math.min(1, (t % 9) / 7.5), i = Math.min(n - 1, Math.floor(u * (n - 1))), a = P(o.pts[Math.max(0, i - 1)]), b = P(o.pts[Math.min(n - 1, i + 1)]); let d = [b[0] - a[0], b[1] - a[1], 0]; const dl = Math.hypot(d[0], d[1]); d = dl > 1e-6 ? [d[0] / dl, d[1] / dl, 0] : [0, 1, 0];
    const first = sepI < 0 || i < sepI; rocket(P(o.pts[i]), d, first, i < n - 1, broke ? "bad" : null);
    if (!first) { const s = P(o.pts[sepI]), fall = Math.min(s[1] - 0.1, (i - sepI) * 0.03); S.rod([s[0] - 0.2, s[1] - fall, 0], [s[0] - 0.2 - l1 * 0.6, s[1] - fall - l1 * 0.3, 0], rr, "dim", { a: 0.6 }); }
    const e = P(o.pts[n - 1]); tag = [Math.min(2.6, e[0] - 0.6), e[1] + 0.6, 0]; }
  const res = o.fail === "twr" ? "没有离开发射台" : o.fail === "mass" ? "一级没有燃料" : broke ? "动压太大 解体" : o.fail === "crash" ? "坠回地面" : o.escape ? "飞离地球 " + L3fmt(o.v / 1000) + " km/s" : o.orbit ? "入轨 " + L3fmt(o.v / 1000) + " km/s" : "没入轨 " + L3fmt(o.v / 1000) + " km/s";
  S.label(tag, res, good ? "mint" : o.escape ? "gold" : "bad");
  S.label([-2.3, 0.25, 1.2], "最大动压 " + L3fmt(o.maxq / 1000) + " kPa", broke ? "bad" : "gold");
  S.label([3.3, yK + 0.2, 1.2], "100 km", "dim");
  return { at: [0, 2.1, 0] }; } };

/* ---- an airliner over its runway ---- */
LAB3D.aircraft = { cam: { d: 10.5, yaw: 0.45, pitch: 0.95 }, build(p, t, S, M) {
  const r = L3d_lm(M).aircraft(p.m, p.S, p.AR, p.T, p.fuel / 100, p.h, p.cl), Lf = 9 * Math.cbrt(p.m), b = Math.sqrt(p.AR * p.S), c = p.S / b, s = 6.2 / Math.max(Lf, b), y = 2.4 + 0.08 * Math.sin(t * 1.3);
  const noRoll = !isFinite(r.roll), ceiling = r.tAlt < r.drag, longRoll = r.roll > 4000, fast = r.mach > 0.85, engBad = noRoll || ceiling;
  const L = Lf * s, D = Math.max(0.1, Lf / 10 * s), xw = 0.06 * L, sw = L3d_cl((r.mach - 0.45) * 1.2, 0.03, 0.55), hs = b / 2 * s, cs = c * s, wy = y - D * 0.25;
  /* fuselage, nose, tail cone, cockpit */
  S.rod([-L / 2 + D * 0.8, y, 0], [L / 2 - D * 0.9, y, 0], D / 2, "steel"); S.blob([L / 2 - D * 0.9, y, 0], [D * 0.9, D / 2, D / 2], "steel"); S.cone([-L / 2 + D * 0.8, y, 0], [-L / 2, y + D * 0.3, 0], D / 2, "steel");
  S.blob([L / 2 - D * 0.85, y + D * 0.2, 0], [D * 0.4, D * 0.18, D * 0.36], "glass", { glow: 0.3 });
  /* wings: span = √(aspect ratio × area), chord = area ÷ span; swept back more for a faster cruise */
  const wC = longRoll ? "bad" : fast ? "gold" : "steel";
  for (const sd of [-1, 1]) S.box([xw - Math.sin(sw) * hs / 2, wy, sd * Math.cos(sw) * hs / 2], [cs / 2, Math.max(0.02, Math.min(0.12, cs * 0.06)), hs / 2], wC, { ry: sd > 0 ? -sw : sw, a: 0.95 });
  const ht = hs * 0.3, hc = cs * 0.45, xt = -L / 2 + hc * 0.6 + D * 0.3; for (const sd of [-1, 1]) S.box([xt - Math.sin(sw) * ht / 2, y + D * 0.1, sd * Math.cos(sw) * ht / 2], [hc / 2, 0.02, ht / 2], "steel", { ry: sd > 0 ? -sw : sw });
  const hf = Math.max(0.15, hs * 0.16); S.box([xt - hf * 0.3, y + D / 2 + hf, 0], [hc * 0.55, hf, 0.025], "steel", { rz: 0.3 });
  /* engines: size from the thrust each one gives (fan diameter ≈ 0.18 × √kN); a propeller on a light plane */
  const ne = p.m >= 300 ? 4 : p.m < 3 ? 0 : 2;
  if (ne === 0) for (let k = 0; k < 2; k++) S.box([L / 2 + 0.03, y, 0], [0.012, D * 1.4, 0.05], engBad ? "bad" : "ink", { rx: t * 25 + k * Math.PI / 2 });
  else { const dE = Math.max(0.06, 0.18 * Math.sqrt(p.T / ne) * s), spans = ne === 4 ? [0.3, 0.6] : [0.34];
    for (const sd of [-1, 1]) for (const f of spans) { const zc = sd * f * hs * Math.cos(sw), xc = xw - f * hs * Math.sin(sw) + cs * 0.25, yc = wy - dE * 0.65;
      S.rod([xc - 0.9 * dE, yc, zc], [xc + 0.9 * dE, yc, zc], dE / 2, engBad ? "bad" : "steel", { glow: engBad ? 0.3 : 0 }); S.ring([xc + 0.9 * dE, yc, zc], dE * 0.42, 0.015, "dim", { axis: "x", n: 20 });
      for (let k = 0; k < 3; k++) { const q = (t * 1.5 + k / 3) % 1; S.ball([xc - 0.9 * dE - q * 1.1, yc, zc], dE * 0.22 * (1 - q) + 0.01, "hot", { a: 0.6 * (1 - q), glow: 0.8 }); } } }
  /* the runway is 4000 m long; the bar is the take-off roll */
  S.box([0, 0.02, 0], [4.4, 0.02, 0.45], "dim", { a: 0.3 }); S.rod([4.4, 0, -0.5], [4.4, 0.5, -0.5], 0.03, "dim");
  const lr = noRoll ? 8.8 : Math.min(r.roll, 4400) / 4000 * 8.8, rC = noRoll || longRoll ? "bad" : r.roll > 2500 ? "gold" : "mint";
  S.box([-4.4 + lr / 2, 0.06, 0], [lr / 2, 0.03, 0.12], rC, { glow: 0.3 });
  S.label([1.5, y + 1.2, 0], "航程 " + L3fmt(r.range) + " km", "gold");
  S.label([L3d_cl(-4.4 + lr, -2.6, 3.2), 0.5, 0.6], noRoll ? "推力不够 离不了地" : "滑跑 " + L3fmt(r.roll) + " m" + (longRoll ? " 跑道不够" : ""), rC);
  S.label([-2.2, y + 0.4, -0.4], ceiling ? "推力不够 飞不到 " + L3fmt(p.h) + " km" : fast ? L3fmt(r.mach) + " 倍声速 太快" : "升阻比 " + L3fmt(r.ld), ceiling ? "bad" : fast ? "gold" : "ink");
  return { at: [0, 1.4, 0] }; } };

/* ---- a leg exoskeleton on a person walking with a load ---- */
LAB3D.exosuit = { cam: { d: 7, yaw: 0.45, pitch: 0.14 }, build(p, t, S, M) {
  const r = L3d_lm(M).exosuit(p.load, p.body, p.assist / 100, p.tq, p.ratio, p.bat, p.suit, p.v);
  const slowJ = r.wCan < r.wNeed, worse = r.saving < 0, weakM = r.can < r.want * 0.99, shortB = r.hours < 1.5;
  const sv = Math.sqrt(p.v / 5), th = 0.9, sh = 0.88, ph = t * 2 * Math.PI * 0.8 * sv, amp = Math.min(0.6, 0.32 * sv), wid = L3d_cl(Math.sqrt(p.body / 70), 0.8, 1.25);
  /* the legs first, at hip height 0, then lifted so the lower foot stands on the ground */
  const leg = (sd, q) => { const a = amp * Math.sin(q), kb = 0.12 + 0.55 * Math.max(0, Math.sin(q + 1.7)) * sv, z = sd * 0.16, hip = [0, 0, z], knee = [th * Math.sin(a), -th * Math.cos(a), z], a2 = a - kb, ank = [knee[0] + sh * Math.sin(a2), knee[1] - sh * Math.cos(a2), z]; return { hip, knee, ank }; };
  const Lg = [leg(1, ph), leg(-1, ph + Math.PI)], lift = -Math.min(Lg[0].ank[1], Lg[1].ank[1]) + 0.08, up = v => [v[0], v[1] + lift, v[2]], hy = lift;
  S.grid(3, 0.5, 0, "dim", { a: 0.18 }); for (let k = 0; k < 5; k++) for (const z of [-0.75, 0.75]) { const x = ((k * 1.2 - t * p.v / 3.6 * 1.8) % 6 + 6) % 6 - 3; S.box([x, 0.01, z], [0.25, 0.01, 0.04], "dim", { a: 0.5 }); }
  const skin = [0.92, 0.74, 0.58], frame = worse ? "bad" : "steel", motorC = weakM ? "gold" : "mint", gearC = slowJ ? "bad" : "steel", rm = 0.07 + 0.035 * p.tq, glow = 0.15 + 0.6 * p.assist / 80;
  Lg.forEach((g, i) => { const sd = i === 0 ? 1 : -1, H = up(g.hip), K = up(g.knee), A = up(g.ank);
    S.rod(H, K, 0.1 * wid, skin, { a: 0.5 }); S.rod(K, A, 0.08 * wid, skin, { a: 0.5 }); S.box([A[0] + 0.1, A[1] - 0.03, A[2]], [0.15, 0.05, 0.07], skin, { a: 0.5 });
    const o = [0, 0, sd * 0.13 * wid]; S.rod([H[0], H[1], H[2] + o[2]], [K[0], K[1], K[2] + o[2]], 0.045, frame); S.rod([K[0], K[1], K[2] + o[2]], [A[0], A[1], A[2] + o[2]], 0.04, frame);
    for (const [J, f] of [[H, 1], [K, 0.8]]) { const z0 = J[2] + o[2]; S.rod([J[0], J[1], z0], [J[0], J[1], z0 + sd * 0.14 * f], rm * f, motorC, { glow }); S.rod([J[0], J[1], z0 + sd * 0.14 * f], [J[0], J[1], z0 + sd * 0.19 * f], rm * f * 1.3, gearC, { glow: slowJ ? 0.5 : 0 }); } });
  /* body, arms swinging against the legs, head */
  S.blob([0, hy + 0.55, 0], [0.2 * wid, 0.55, 0.27 * wid], skin, { a: 0.5 }); S.ball([0.05, hy + 1.33, 0], 0.19, skin, { a: 0.55 });
  for (const sd of [-1, 1]) { const a = -sd * amp * 0.7 * Math.sin(ph), sh0 = [0, hy + 0.95, sd * 0.33 * wid]; S.rod(sh0, [sh0[0] + 0.95 * Math.sin(a), sh0[1] - 0.95 * Math.cos(a), sh0[2]], 0.06, skin, { a: 0.5 }); }
  /* hip belt, spine and the load on the back; the battery on the belt */
  S.ring([0, hy + 0.05, 0], 0.3 * wid, 0.03, frame, { n: 32 }); S.rod([-0.28, hy, 0], [-0.28, hy + 1.0, 0], 0.03, frame);
  if (p.load > 0) { const sl = 0.15 + 0.13 * Math.cbrt(p.load / 10); S.box([-0.32 - sl * 0.6, hy + 0.7, 0], [sl * 0.6, sl, sl * 0.9], "hot", { a: 0.85 }); }
  const bb = 0.06 + p.bat / 1500 * 0.16; S.box([-0.36, hy - 0.05, 0], [0.07, bb, 0.2], shortB ? "gold" : "violet", { glow: 0.3 });
  S.label([0, hy + 1.7, 0], "人净省力 " + L3fmt(r.saving * 100) + "%", worse ? "bad" : "mint");
  S.label([-1.2, hy - 0.45, 0], "续航 " + L3fmt(r.hours) + " 小时", shortB ? "gold" : "ink");
  if (slowJ) S.label([0.9, hy - 0.6, 0.6], "减速比太大 跟不上", "bad"); else if (weakM) S.label([0.9, hy + 0.2, 0.6], "力矩只够 " + L3fmt(r.can / r.want * 100) + "%", "gold");
  else S.label([0.9, 0.35, 0.6], "一共要驮 " + L3fmt(r.M) + " kg", "dim");
  return { at: [0, 1.6, 0] }; } };

/* ---- a robot pushed from behind: ankle or step ---- */
LAB3D.humanoid = { cam: { d: 7.2, yaw: 0.4, pitch: 0.16 }, build(p, t, S, M) {
  const R = L3d_memo("hum" + [p.L, p.m, p.foot, p.push, p.step], () => { const o = L3d_lm(M).pushed(p.L, p.m, p.foot, p.push, p.step); let span = 0.3; for (const [x, b] of o.trace) span = Math.max(span, Math.abs(x), Math.abs(b)); return { o, span }; }), r = R.o;
  const n = r.trace.length, dur = n * 0.02 + 1.2, i = Math.min(n - 1, Math.floor((t % dur) / 0.02)), [x, base] = r.trace[i], down = r.fell && i >= n - 1;
  const s = Math.min(3.0 / (p.L * 1.75), 7.2 / (R.span + 0.6)), ox = -R.span * s / 2, X = v => ox + v * s, bw = 0.12 * s * Math.cbrt(p.m / 60) * Math.max(0.6, p.L);
  S.grid(5, 0.5, 0, "dim", { a: 0.18 });
  /* earlier footholds */
  let prev = r.trace[0][1]; for (let k = 1; k <= i; k++) { const b = r.trace[k][1]; if (Math.abs(b - prev) > 1e-6) { S.box([X(prev), 0.015, 0], [p.foot * s / 2, 0.015, 0.2], "dim", { a: 0.35 }); prev = b; } }
  /* where the body is heading to fall: the capture point */
  const cpx = L3d_cl(X(r.cp0), -4.8, 4.8); S.ring([cpx, 0.02, 0], 0.2, 0.025, "hot", { a: i < 25 ? 1 : 0.5, n: 28 }); S.rod([cpx, 0, 0], [cpx, 0.3, 0], 0.015, "hot", { a: 0.6 });
  const col = down ? "bad" : "steel", dx = x - base, hy = Math.sqrt(Math.max(0.01, p.L * p.L - dx * dx)) * s, foot = [X(base), 0.1, 0], com = [X(x), 0.1 + hy, 0], ll = Math.hypot(com[0] - foot[0], com[1] - foot[1]) || 1, u = [(com[0] - foot[0]) / ll, (com[1] - foot[1]) / ll, 0], lean = -Math.atan2(u[0], u[1]), Ls = p.L * s;
  S.box([X(base), 0.05, 0], [p.foot * s / 2, 0.05, 0.22], down ? "bad" : "mint", { glow: 0.2 });
  for (const z of [-0.12, 0.12]) { S.rod([foot[0], foot[1], z * s / 2], [com[0], com[1], z * s / 2], bw * 0.45, col); S.ball([foot[0] + u[0] * ll * 0.5, foot[1] + u[1] * ll * 0.5, z * s / 2], bw * 0.55, "mint"); }
  const tc = [com[0] + u[0] * Ls * 0.3, com[1] + u[1] * Ls * 0.3, 0]; S.box(tc, [bw, Ls * 0.3, bw * 1.7], col, { rz: lean, a: 0.95 });
  const head = [com[0] + u[0] * Ls * 0.72, com[1] + u[1] * Ls * 0.72, 0]; S.ball(head, Ls * 0.1, col); S.ball([head[0] + Ls * 0.08 * Math.cos(lean), head[1] + Ls * 0.08 * Math.sin(lean), 0], Ls * 0.04, down ? "bad" : "mint", { glow: 0.8 });
  for (const z of [-1, 1]) { const sh = [com[0] + u[0] * Ls * 0.52, com[1] + u[1] * Ls * 0.52, z * bw * 2]; S.ball(sh, bw * 0.5, "mint"); S.rod(sh, [sh[0] - u[0] * Ls * 0.42 + (down ? 0.15 : 0.05) * s, sh[1] - u[1] * Ls * 0.42, sh[2] * 1.1], bw * 0.35, col); }
  if (i < 12 && p.push > 0) S.arrow([com[0] - 1.7, com[1] + Ls * 0.15, 0], [com[0] - bw - 0.1, com[1] + Ls * 0.15, 0], 0.06, "hot", { glow: 0.5 });
  S.label([com[0], head[1] + Ls * 0.1 + 0.35, 0], r.fell ? "倒了" : r.steps ? "跨了 " + r.steps + " 步站住" : "原地站稳", r.fell ? "bad" : "mint");
  S.label([cpx, 0.6, 0.4], "落点 " + L3fmt(r.cp0 * 100) + " cm", "hot");
  S.label([X(base), -0.35, 0.5], "脚踝最多扛 " + L3fmt(r.limit) + " N·s", "dim");
  return { at: [X(x) * 0.5, 1.4, 0] }; } };

/* ---- a 3D printer laying layers ---- */
function L3d_printCheck(p, r, Mt) {
  if (p.layer > 0.8 * r.d) return ["bad", "层太厚：会分层", "part"]; if (p.temp < Mt[1]) return ["bad", "温度太低：会堵头", "heat"]; if (r.flow > r.limit) return ["bad", "欠挤出：熔不过来", "heat"];
  if (p.mat === 2 && p.bed < Mt[3]) return ["bad", "热床太冷：翘边", "bed"]; if (p.bed < Mt[3] - 15) return ["warn", "热床偏冷：粘不牢", "bed"]; if (p.hang > 60) return ["bad", "悬空太大：会塌", "part"];
  if (p.speed > Mt[5]) return ["warn", "这种料打不了这么快", "heat"]; if (p.temp > Mt[2]) return ["warn", "温度偏高：拉丝", "heat"]; if (p.hang > 45) return ["warn", "悬空偏大：要支撑", "part"];
  if (p.layer < 0.25 * r.d) return ["warn", "层很薄：很慢", "part"]; return ["ok", "这组参数配得上", "part"]; }
LAB3D.printer = { cam: { d: 10, yaw: 0.62, pitch: 0.3 }, build(p, t, S, M) {
  const r = L3d_lm(M).printer(p.noz, p.layer, p.speed, p.temp, p.mat, p.vol), Mt = L3d_lm(M).PRINT_MAT[p.mat], ck = L3d_printCheck(p, r, Mt), bad = ck[0] === "bad", mc = ["mint", "blue", "gold", "violet"][p.mat];
  const warp = p.mat === 2 && p.bed < Mt[3], round = p.layer > 0.8 * r.d, kk = 1.6, lw = 1.2 * r.d * kk, lh = p.layer * kk, nl = L3d_cl(Math.round(2.6 / lw), 2, 6), nL = L3d_cl(Math.floor(2.0 / lh), 1, 16), sh = Math.tan(M.rad(Math.min(p.hang, 80))) * lh;
  const yb = 0.6, zS = -nl * lw / 2 - Math.min(nL * sh, 1.6) / 2, zOf = (i, j) => zS + j * lw + lw / 2 + i * sh;
  /* frame, bed (warmer = redder) */
  S.grid(4, 0.5, 0, "dim", { a: 0.15 }); for (const x of [-2.3, 2.3]) for (const z of [-1.8, 1.8]) S.rod([x, 0, z], [x, 4.1, z], 0.05, "steel", { a: 0.7 });
  for (const z of [-1.8, 1.8]) S.rod([-2.3, 4.1, z], [2.3, 4.1, z], 0.04, "steel", { a: 0.7 });
  S.box([0, yb - 0.06, 0], [2.0, 0.06, 1.6], ck[2] === "bed" && bad ? "bad" : L3d_mix("steel", "hot", p.bed / 120), { glow: p.bed / 120 * 0.35, a: 0.9 }); S.rod([0, 0, 0], [0, yb - 0.12, 0], 0.08, "steel");
  /* the part: each bar is one extruded line; flattened when the layer is thin enough, round beads when it is too thick */
  const line = (i, j) => { const z = zOf(i, j); if (Math.abs(z) > 1.6 + lw / 2) return; const sag = p.hang > 60 && j === nl - 1 ? Math.min(i * lh * 0.3, 0.8) : 0, y = yb + i * lh + lh / 2 - sag, c = bad ? "bad" : j === nl - 1 ? "hot" : mc;
    if (warp) { const pts = []; for (let k = 0; k <= 8; k++) { const x = -1.2 + 2.4 * k / 8; pts.push([x, y + 0.3 * (x / 1.2) ** 4, z]); } S.path(pts, Math.min(lh, lw) / 2 * 0.95, c); }
    else if (round) S.rod([-1.2, y, z], [1.2, y, z], Math.min(lh, lw) / 2 * 0.95, c, { glow: 0.1 });
    else S.box([0, y, z], [1.2, lh / 2 * 0.9, lw / 2 * 0.95], c, { glow: 0.1 }); };
  for (let i = 0; i < nL; i++) for (let j = 0; j < nl; j++) line(i, j);
  /* the head sweeping back and forth over the top, laying the next line */
  const yTop = yb + nL * lh, zc = L3d_cl(zOf(nL, 0), -1.5, 1.5), hx = -1.2 + 2.4 * L3tri(t * (0.15 + p.speed / 500 * 1.2)), tip = yTop + Math.min(lh, 0.3) + 0.02, heatBad = ck[2] === "heat" && bad;
  S.rod([-1.2, yTop + Math.min(lh, 0.4) / 2, zc], [hx, yTop + Math.min(lh, 0.4) / 2, zc], Math.min(lh, 0.4) / 2 * 0.9, bad ? "bad" : mc, { glow: 0.6, a: 0.9 });
  S.cone([hx, tip + 0.32, zc], [hx, tip, zc], 0.06 + r.d * 0.2, "gold"); S.box([hx, tip + 0.5, zc], [0.24, 0.16, 0.24], heatBad ? "bad" : L3d_mix("steel", "hot", (p.temp - 160) / 140), { glow: heatBad ? 0.6 : (p.temp - 160) / 140 * 0.6 });
  S.box([hx, tip + 0.88, zc], [0.2, 0.22, 0.2], "steel", { a: 0.85 }); S.rod([-2.3, tip + 1.2, zc], [2.3, tip + 1.2, zc], 0.04, "steel", { a: 0.8 });
  S.ring([2.6, 3.4, 0], 0.4, 0.07, mc, { axis: "z", n: 28 }); S.path([[2.6, 3.0, 0], [1.2, tip + 1.6, zc * 0.5], [hx, tip + 1.1, zc]], 0.02, mc, { a: 0.8 });
  S.label([0, tip + 1.65, zc], "流量 " + L3fmt(r.flow) + " / " + L3fmt(r.limit) + " mm³/s", r.flow > r.limit ? "bad" : "gold");
  S.label([0, 0.15, 2.1], "打印 " + (r.hours >= 1 ? L3fmt(r.hours) + " 小时" : L3fmt(r.hours * 60) + " 分钟"), "ink");
  S.label(ck[2] === "bed" ? [-2.0, yb + 0.35, 1.9] : ck[2] === "heat" ? [hx + 1.3, tip + 0.5, zc] : [1.9, yb + Math.min(nL * lh, 2) * 0.5, 1.4], ck[1], bad ? "bad" : ck[0] === "warn" ? "gold" : "mint");
  return { at: [0, 1.7, 0] }; } };

/* ---- an off-grid home through one week, an hour every third of a second ---- */
LAB3D.solarsys = { cam: { d: 9.6, yaw: 0.42, pitch: 0.22 }, build(p, t, S, M) {
  const r = L3d_memo("sol" + [p.pv, p.bat, p.load, p.psh, p.cloudy], () => L3d_lm(M).solarWeek(p.pv, p.bat, p.load, p.psh, p.cloudy));
  const hi = Math.floor(t * 3) % 168, day = Math.floor(hi / 24), hr = hi % 24, [g, u, frac] = r.hours[hi], cloudy = day >= 2 && day < 2 + p.cloudy, over = p.peak > p.inv;
  const out = g < u - 1e-6 && (p.bat === 0 || frac <= 0.1 + 1e-4), night = hr < 6 || hr > 18, gl = L3d_cl(g / Math.max(p.pv, 0.1), 0, 1);
  S.grid(5, 0.5, 0, "dim", { a: 0.15 });
  /* the house; windows lit at night, red when the power is out */
  S.box([0, 0.75, 0], [1.5, 0.75, 1.0], [0.5, 0.42, 0.34], { a: 0.9 }); S.edges([0, 0.75, 0], [1.5, 0.75, 1.0], "wood", { a: 0.5 });
  const ra = Math.atan2(0.75, 1.15), rl = Math.hypot(0.75, 1.15) / 2; for (const sd of [-1, 1]) S.box([0, 1.5 + 0.375, sd * 0.575], [1.62, 0.035, rl + 0.06], [0.55, 0.3, 0.25], { rx: sd * ra });
  for (const x of [-0.75, 0.75]) S.box([x, 0.9, 1.01], [0.3, 0.24, 0.02], out ? "bad" : night ? "gold" : "glass", { glow: out ? 0.2 : night ? 0.8 : 0.1, a: out ? 0.6 : night ? 0.95 : 0.35 });
  S.box([0, 0.4, 1.01], [0.2, 0.4, 0.02], "wood", { a: 0.8 });
  /* panels: one per ~0.45 kW, twelve on the roof, the rest on a rack beside the house */
  const nP = L3d_cl(Math.round(p.pv / 0.45), 1, 30), pc = [0.2 + 0.5 * gl, 0.35 + 0.4 * gl, 0.8 + 0.2 * gl], dir = [0, -Math.sin(ra), Math.cos(ra)], nrm = [0, Math.cos(ra), Math.sin(ra)];
  for (let k = 0; k < nP; k++) { if (k < 12) { const row = Math.floor(k / 6), col = k % 6, d = 0.35 + row * 0.62, c = [-1.35 + col * 0.54, 2.25 + dir[1] * d + nrm[1] * 0.05, dir[2] * d + nrm[2] * 0.05]; S.box(c, [0.25, 0.015, 0.28], pc, { rx: ra, glow: 0.1 + 0.6 * gl }); }
    else { const q = k - 12, col = q % 3, row = Math.floor(q / 3); S.box([-2.3 - col * 0.58, 0.45, -1.5 + row * 0.62], [0.26, 0.015, 0.28], pc, { rx: 0.6, glow: 0.1 + 0.6 * gl }); if (col === 0) S.rod([-2.3, 0, -1.5 + row * 0.62], [-2.3, 0.4, -1.5 + row * 0.62], 0.025, "steel"); } }
  /* battery cabinet: taller for a bigger battery, filled to its charge now */
  const hB = p.bat > 0 ? 0.25 + p.bat / 100 * 2.3 : 0.6, bx = 2.55;
  S.box([bx, hB / 2, 0.2], [0.35, hB / 2, 0.45], p.bat > 0 ? "glass" : "bad", { a: p.bat > 0 ? 0.15 : 0.12 }); S.edges([bx, hB / 2, 0.2], [0.35, hB / 2, 0.45], p.bat > 0 ? "glass" : "bad", { a: 0.7 });
  if (p.bat > 0) { const fh = Math.max(0.02, frac * hB); S.box([bx, fh / 2, 0.2], [0.3, fh / 2, 0.4], frac <= 0.12 ? "bad" : "mint", { glow: 0.35 }); }
  /* the inverter on the wall: red when the appliances on at once ask for more than it can give */
  S.box([1.6, 0.95, 0.45], [0.08, 0.15 + p.inv / 20 * 0.25, 0.22], over ? "bad" : "steel", { glow: over ? 0.7 : 0.1 }); S.path([[1.68, 0.8, 0.45], [2.0, 0.25, 0.45], [bx - 0.35, 0.25, 0.3]], 0.025, over ? "bad" : "gold", { a: 0.7 });
  /* the sun crossing the sky, behind clouds on the cloudy days */
  if (!night) { const a = Math.PI * (hr - 6) / 12, sun = [-4.2 * Math.cos(a), 1.2 + 3.0 * Math.sin(a), -1.6]; S.ball(sun, 0.35, "gold", { glow: cloudy ? 0.2 : 1, a: cloudy ? 0.5 : 1 });
    if (g > 0) for (const z of [-0.4, 0.4]) S.path([sun, [0, 1.95, z + 0.4]], 0.012, "gold", { a: 0.15 + 0.6 * gl }); }
  if (cloudy) for (const [x, y, z, rr] of [[-1.2, 3.7, -1.2, 0.6], [0.2, 3.9, -1.4, 0.45], [1.4, 3.6, -1.0, 0.5]]) S.blob([x, y, z], [rr * 1.6, rr * 0.6, rr], "dim", { a: 0.45 });
  /* the seven days, today highlighted, cloudy days dim */
  for (let d = 0; d < 7; d++) S.ball([-1.8 + d * 0.6, 0.08, 2.1], d === day ? 0.12 : 0.07, d === day ? "gold" : d >= 2 && d < 2 + p.cloudy ? "dim" : "ink", { glow: d === day ? 0.7 : 0, a: d === day ? 1 : 0.5 });
  S.label([0, 4.35, 0], "一周停电 " + r.dark + " 小时", r.dark > 0 ? "bad" : "mint");
  S.label([0, 0.45, 2.3], "第 " + (day + 1) + " 天 " + hr + " 点 电池 " + (p.bat > 0 ? Math.round(frac * 100) + "%" : "无"), out ? "bad" : "ink");
  if (over) S.label([2.5, 1.6, 1.0], "逆变器过载 " + p.peak + " kW", "bad");
  else if (p.bat === 0) S.label([bx, hB + 0.4, 0.2], "没有电池", "bad");
  else S.label([-1.6, 2.9, 0.6], "此刻发电 " + L3fmt(g) + " kW", "gold");
  return { at: [0.3, 1.5, 0.3] }; } };

/* ---- a chip: its wafer, and one die lifted up with its cooler ---- */
LAB3D.chip = { cam: { d: 9.5, yaw: 0.5, pitch: 0.42 }, build(p, t, S, M) {
  const r = L3d_lm(M).chip(p.node, p.area, p.ghz, p.vdd, p.act / 100, p.D), lim = L3d_lm(M).CHIP_COOL[p.cool], R = 2.4, side = Math.sqrt(p.area) / 150 * R, slowF = p.ghz > r.fmax, dens = r.density > 150, hotP = r.P > lim;
  S.rod([0, -0.05, 0], [0, 0, 0], R + 0.05, "steel", { a: 0.45 });
  /* dies across the 300 mm wafer: green good, red hit by a defect (the share of good ones is the yield) */
  const full = (i, j) => { const x0 = -R + i * side, z0 = -R + j * side; return Math.hypot(x0, z0) <= R && Math.hypot(x0 + side, z0) <= R && Math.hypot(x0, z0 + side) <= R && Math.hypot(x0 + side, z0 + side) <= R; };
  const good = [0.3, 0.78, 0.6], badC = [0.92, 0.36, 0.34];
  if (Math.PI * R * R / (side * side) <= 260) { for (let i = 0; i * side < 2 * R; i++) for (let j = 0; j * side < 2 * R; j++) if (full(i, j)) S.box([-R + (i + 0.5) * side, 0.02, -R + (j + 0.5) * side], [side / 2 - 0.012, 0.02, side / 2 - 0.012], L3d_hash(i, j) < r.Y ? good : badC, { glow: 0.15 }); }
  else if (2 * R / side <= 44) { for (let j = 0; (j + 1) * side <= 2 * R + 1e-9; j++) { let i0 = -1, i1 = -1; for (let i = 0; (i + 1) * side <= 2 * R + 1e-9; i++) if (full(i, j)) { if (i0 < 0) i0 = i; i1 = i; } if (i0 < 0) continue;
      /* one strip per row of dies: a vertex at each die's centre in its colour, dark ones on the saw lines between dies */
      const x0 = -R + i0 * side, z0 = -R + j * side, nd = i1 - i0 + 1;
      S.surface(x0, x0 + nd * side, z0, z0 + side, 2 * nd, 2, (x, z) => { const k = Math.round((x - x0) / (side / 2)), m = Math.round((z - z0) / (side / 2)); if (k % 2 === 0 || m !== 1) return [0.015, [0.12, 0.14, 0.16]];
        return [0.03, L3d_hash(i0 + (k - 1) / 2, j) < r.Y ? good : badC]; }, { glow: 0.15 }); } }
  else { const nb = 26; for (let bnd = 0; bnd < nb; bnd++) { const z0 = -R + 2 * R * bnd / nb, z1 = z0 + 2 * R / nb, zm = (z0 + z1) / 2, cw = Math.sqrt(Math.max(0, R * R - zm * zm)); if (cw < 0.05) continue;
      S.surface(-cw, cw, z0, z1, Math.max(4, Math.round(60 * cw / R)), 2, (x, z) => { const fi = (x + R) / side, fj = (z + R) / side, i = Math.floor(fi), j = Math.floor(fj);
        if (!full(i, j)) return [0.015, [0.32, 0.34, 0.38]]; return [0.015, L3d_hash(i, j) < r.Y ? good : badC]; }, { glow: 0.15 }); } }
  /* one die, enlarged: its colour is its heat against what the cooling can carry away */
  const ds = L3d_cl(0.7 + Math.sqrt(p.area / 850) * 1.3, 0.7, 2.0), y = 2.0, hr = r.P / lim, dC = hotP || dens ? "bad" : hr > 0.7 ? "hot" : "violet";
  S.rod([0, 0.05, 0], [0, y - 0.15, 0], 0.012, "dim", { a: 0.4 }); S.box([0, y - 0.1, 0], [ds * 0.75, 0.06, ds * 0.75], [0.2, 0.42, 0.3]);
  S.box([0, y, 0], [ds / 2, 0.05, ds / 2], dC, { glow: dens ? 1 : Math.min(0.8, 0.15 + hr * 0.5) });
  const nc = [2, 3, 4, 4, 5][p.node], cs = ds / nc; for (let a = 0; a < nc; a++) for (let b = 0; b < nc; b++) S.box([-ds / 2 + (a + 0.5) * cs, y + 0.06, -ds / 2 + (b + 0.5) * cs], [cs * 0.4, 0.012, cs * 0.4], "glass", { a: 0.35 });
  /* a clock signal racing across the die; when the voltage is too low it cannot reach the far side before the next tick */
  const reach = slowF ? L3d_cl(r.fmax / p.ghz, 0, 1) : 1, A = [-ds * 0.42, y + 0.09, ds * 0.42], B = [ds * 0.42, y + 0.09, -ds * 0.42], at = f => [A[0] + (B[0] - A[0]) * f, A[1], A[2] + (B[2] - A[2]) * f];
  if (reach > 0.02) S.path([A, at(reach)], 0.02, "gold", { glow: 0.5 }); if (reach < 0.98) S.path([at(reach), B], 0.02, "bad", { a: 0.7 });
  S.ball(at(reach * ((t * (0.3 + 0.15 * p.ghz)) % 1)), 0.06, slowF ? "bad" : "gold", { glow: 1 });
  /* the cooling: a bare plate in a phone, a fan, fins, a water block, a cold plate */
  const cy = y + 0.6;
  if (p.cool === 0) S.box([0, y + 0.3, 0], [ds * 0.6, 0.012, ds * 0.6], "dim", { a: 0.45 });
  else if (p.cool === 1) { S.box([0, y + 0.2, 0], [ds * 0.5, 0.04, ds * 0.5], "steel", { a: 0.6 }); S.rod([0, y + 0.2, 0], [ds * 0.5 + 0.8, y + 0.2, 0], 0.04, "hot"); L3d_fan(S, [ds * 0.5 + 0.8, y + 0.2, 0], 0.35, "y", t * 6, "steel"); }
  else if (p.cool === 2) { S.box([0, y + 0.16, 0], [ds * 0.55, 0.04, ds * 0.55], "steel"); for (let k = 0; k < 9; k++) S.box([-ds * 0.5 + k * ds / 8, cy, 0], [0.012, 0.4, ds * 0.55], "steel", { a: 0.8 }); }
  else { S.box([0, y + 0.2, 0], [ds * 0.5, 0.08, ds * 0.5], "steel", { a: 0.8 }); const np = p.cool === 4 ? 4 : 2; for (let k = 0; k < np; k++) { const z = (k - (np - 1) / 2) * ds * 0.3, pts = [[0, y + 0.28, z], [0, y + 0.7, z], [ds * 0.5 + 0.5, y + 0.9, z * 2]]; S.path(pts, 0.04, "blue", { a: 0.85 }); S.ball(L3d_along(pts, (t * 0.5 + k / np) % 1), 0.05, "blue", { glow: 0.8 }); } }
  if (hotP) for (let k = 0; k < 4; k++) { const ph = (t * 0.5 + k / 4) % 1; S.ball([(k - 1.5) * ds * 0.25, y + 0.4 + ph * 1.1, 0], 0.06 + 0.1 * ph, "bad", { a: 0.4 * (1 - ph), glow: 0.6 }); }
  S.label([0, y + 1.75, 0], "功耗 " + L3fmt(r.P) + " W／能散 " + lim + " W", hotP ? "bad" : "mint");
  S.label([R * 0.8, 0.35, R * 0.8], "良率 " + L3fmt(r.Y * 100) + "%", r.Y < 0.3 ? "gold" : "mint");
  S.label([0, y - 0.45, ds * 0.75 + 0.5], slowF ? "跑不到 最高 " + L3fmt(r.fmax) + " GHz" : dens ? "发热 " + L3fmt(r.density) + " W/cm²" : "晶体管 " + L3fmt(r.tr / 1e8) + " 亿", slowF || dens ? "bad" : "ink");
  return { at: [0, 1.0, 0] }; } };

/* ---- charging a lithium-ion cell: constant current, then constant voltage ---- */
function L3d_chargeCheck(p, r) { if (p.vmax > 4.25) return ["bad", "过充：会鼓包"]; if (p.temp < 0 && p.C > 0.2) return ["bad", "析锂：零下快充"]; if (p.temp < 10 && p.C > 0.7) return ["warn", "又冷又快：会析锂"];
  if (p.temp > 45) return ["warn", "温度偏高：伤电池"]; if (p.C > 3) return ["warn", "倍率太高"]; if (r.heat / (p.cap * 3.7) > 0.25) return ["warn", "发热 " + L3fmt(r.heat) + " W"]; return ["ok", "寿命约 " + L3fmt(r.cycles) + " 次"]; }
LAB3D.charge = { cam: { d: 11, yaw: 0.3, pitch: 0.2 }, build(p, t, S, M) {
  const r = L3d_lm(M).charge(p.cap, p.C, p.temp, p.vmax, p.soc), n = r.pts.length, u = Math.min(1, (t % 9) / 7.5), fi = u * (n - 1), i0 = Math.floor(fi), i1 = Math.min(n - 1, i0 + 1), w = fi - i0, q = [0, 1, 2].map(k => r.pts[i0][k] * (1 - w) + r.pts[i1][k] * w);
  const ck = L3d_chargeCheck(p, r), cv = q[1] > r.cv + 0.01 && q[2] < p.C * 0.999, cur = L3d_cl(q[2] / Math.max(p.C, 1e-9), 0, 1), stC = ck[0] === "bad" ? "bad" : ck[0] === "warn" ? "gold" : "mint";
  S.grid(5, 0.5, 0, "dim", { a: 0.12 });
  /* the cell: wider for more amp-hours, filled to its charge; green while the current is constant, gold once the voltage is */
  const rc = 0.45 + 0.17 * Math.log10(p.cap), hC = 2.6, cx = -2.5;
  S.rod([cx, 0.05, 0], [cx, 0.05 + hC, 0], rc, "glass", { a: 0.16 }); S.ring([cx, 0.05 + hC, 0], rc, 0.02, "glass", { a: 0.6 }); S.ring([cx, 0.05, 0], rc, 0.02, "glass", { a: 0.6 });
  S.rod([cx, 0.07, 0], [cx, 0.07 + Math.max(0.01, q[1] / 100 * (hC - 0.04)), 0], rc * 0.9, cv ? "gold" : "mint", { glow: 0.35, a: 0.85 }); S.rod([cx, 0.05 + hC, 0], [cx, 0.17 + hC, 0], rc * 0.3, "steel");
  if (p.vmax > 4.25) S.blob([cx, 0.05 + hC / 2, 0], [rc * 1.3, hC * 0.56, rc * 1.3], "bad", { a: 0.22, glow: 0.3 });
  if (p.temp < 0 && p.C > 0.2) for (let k = 0; k < 7; k++) { const a = k * 0.9, rr = rc * 0.55 * (k % 2 ? 1 : 0.5), base = [cx + rr * Math.cos(a), 0.08, rr * Math.sin(a)]; S.cone(base, [base[0] + 0.05 * Math.cos(a), 0.08 + (0.25 + 0.15 * (k % 3)) * (0.3 + 0.7 * u), base[2]], 0.05, "bad", { glow: 0.5 }); }
  /* thermometer beside it */
  const tx = cx + rc + 0.45, tl = L3d_cl((p.temp + 20) / 80, 0.02, 1); S.rod([tx, 0.3, 0], [tx, 2.5, 0], 0.07, "glass", { a: 0.25 }); S.ball([tx, 0.25, 0], 0.13, p.temp < 0 ? "blue" : p.temp > 45 ? "bad" : "hot", { glow: 0.5 });
  S.rod([tx, 0.3, 0], [tx, 0.3 + tl * 2.2, 0], 0.04, p.temp < 0 ? "blue" : p.temp > 45 ? "bad" : "hot", { glow: 0.5 });
  /* the charger and the current flowing down the cable */
  S.box([-4.0, 0.3, 0], [0.3, 0.3, 0.3], "steel", { a: 0.85 }); const cab = [[-4.0, 0.6, 0], [-4.0, 3.3, 0], [cx, 3.3, 0], [cx, hC + 0.2, 0]]; S.path(cab, 0.03, "dim", { a: 0.8 });
  for (let k = 0; k < 6; k++) S.ball(L3d_along(cab, (t * (0.1 + 0.5 * cur) + k / 6) % 1), 0.03 + 0.05 * cur, cv ? "gold" : "mint", { glow: 0.9, a: 0.3 + 0.7 * cur });
  /* the charge curve standing beside it: charge in front, current behind, both against time */
  const T = Math.max(r.t100, 1e-6), X = m => -0.4 + m / T * 4.0, Y = s => 0.02 + s / 100 * 2.6;
  S.rod([-0.4, 0, 0], [3.7, 0, 0], 0.015, "dim", { a: 0.6 }); S.rod([-0.4, 0, 0], [-0.4, 2.8, 0], 0.015, "dim", { a: 0.6 }); S.rod([-0.4, Y(80), 0], [3.6, Y(80), 0], 0.008, "dim", { a: 0.4 });
  const st = Math.max(1, Math.ceil(n / 200)), soc = r.pts.filter((_, i) => i % st === 0 || i === n - 1);
  S.path(soc.map(z => [X(z[0]), Y(z[1]), 0]), 0.035, "mint", { glow: 0.2 }); S.path(soc.map(z => [X(z[0]), 0.02 + z[2] / Math.max(p.C, 1e-9) * 2.0, -0.6]), 0.028, "hot", { a: 0.8 });
  if (r.t80 > 0) S.rod([X(r.t80), 0, 0], [X(r.t80), Y(80), 0], 0.01, "dim", { a: 0.5 });
  S.ball([X(q[0]), Y(q[1]), 0], 0.09, "gold", { glow: 0.8 }); S.ball([X(q[0]), 0.02 + cur * 2.0, -0.6], 0.07, "hot", { glow: 0.8 });
  const mm = v => v >= 120 ? L3fmt(v / 60) + " 小时" : L3fmt(v) + " 分钟";
  S.label([cx, hC + 0.65, 0], "电量 " + L3fmt(q[1]) + "%", cv ? "gold" : "mint");
  S.label([L3d_cl(X(r.t80), 0.8, 2.6), 3.2, 0], "充到八成 " + mm(r.t80), "ink");
  S.label([cx, -0.35, 0.8], ck[1], stC);
  return { at: [-0.1, 1.4, 0] }; } };

/* ---- a language model in graphics memory ---- */
LAB3D.llm = { cam: { d: 10.5, yaw: 0.45, pitch: 0.3 }, build(p, t, S, M) {
  const r = L3d_lm(M).llm(p.B, [16, 8, 4][p.bits], p.vram, p.ctx, p.users, p.bw), top = Math.max(r.total, p.vram), u = 3.1 / top, tx = -2.0, y0 = 0.3, hw = 0.75, long = p.doc > p.ctx;
  S.grid(5, 0.5, 0, "dim", { a: 0.12 });
  /* the card, the processor and the memory bus (more lines for more bandwidth, packets moving faster) */
  S.box([-1.0, 0.18, 0], [2.2, 0.06, 1.05], [0.18, 0.4, 0.28], { a: 0.95 }); S.box([0.4, 0.3, 0], [0.38, 0.06, 0.38], "steel", { glow: 0.3 });
  const nb = L3d_cl(Math.round(Math.log2(p.bw / 50)) + 2, 2, 9), sp = 0.1 + Math.log10(p.bw) * 0.2;
  for (let k = 0; k < nb; k++) { const z = (k - (nb - 1) / 2) * 0.12, a = [tx + hw, 0.27, z], b = [0.02, 0.27, z]; S.rod(a, b, 0.012, "gold", { a: 0.6 }); const f = (t * sp + k * 0.37) % 1; S.ball([a[0] + (b[0] - a[0]) * f, 0.27, z], 0.03, "gold", { glow: 1 }); }
  /* the memory as a glass tank, filled with weights, a slab of cache per user, and the system's share; what does not fit spills out red */
  const hT = p.vram * u; S.box([tx, y0 + hT / 2, 0], [hw, hT / 2, hw], r.fits ? "glass" : "bad", { a: 0.1 }); S.edges([tx, y0 + hT / 2, 0], [hw, hT / 2, hw], r.fits ? "glass" : "bad", { a: 0.8 });
  let yy = y0; const slab = (h, c, o) => { if (h > 0.002) S.box([tx, yy + h / 2, 0], [hw * 0.92, h / 2 * 0.98, hw * 0.92], c, o); yy += h; };
  slab(r.w * u, "mint", { a: 0.85, glow: 0.15 });
  if (p.users <= 24) for (let k = 0; k < p.users; k++) slab(r.kv / p.users * u, k % 2 ? "hot" : [1, 0.68, 0.45], { a: 0.85 }); else slab(r.kv * u, "hot", { a: 0.85 });
  slab(1 * u, "dim", { a: 0.8 });
  if (!r.fits) { const h = (r.total - p.vram) * u; S.box([tx, y0 + hT + h / 2, 0], [hw * 1.02, h / 2, hw * 1.02], "bad", { a: 0.3, glow: 0.4 }); }
  /* the words coming out: faster with more bandwidth per gigabyte of weights */
  const path = [[0.4, 0.4, 0], [0.8, 1.4, 0], [1.6, 2.2, 0], [2.9, 2.6, 0]]; S.path(path, 0.015, "dim", { a: 0.35 });
  if (r.fits) { const rate = L3d_cl(Math.log10(1 + r.tok) * 0.35, 0.04, 1.2); for (let k = 0; k < 8; k++) S.ball(L3d_along(path, (t * rate + k / 8) % 1), 0.07, r.tok < 5 ? "hot" : "gold", { glow: 0.9 }); }
  /* the context window on a tray in front, and the document's pages: pages past the window are never read */
  const v = 5.8 / Math.max(p.doc, p.ctx), zT = 1.9, x0 = -3.1; S.box([x0 + p.ctx * v / 2, 0.25, zT], [p.ctx * v / 2, 0.22, 0.32], "blue", { a: 0.1 }); S.edges([x0 + p.ctx * v / 2, 0.25, zT], [p.ctx * v / 2, 0.22, 0.32], "blue", { a: 0.9 });
  const nS = L3d_cl(Math.round(p.doc * v / 0.2), 1, 34), sw = p.doc * v / nS; for (let k = 0; k < nS; k++) { const x = x0 + (k + 0.5) * sw; S.box([x, 0.22, zT], [Math.min(0.06, sw * 0.35), 0.18, 0.25], x > x0 + p.ctx * v + 1e-6 ? "bad" : "glass", { a: 0.7 }); }
  S.label([tx, y0 + Math.max(hT, r.total * u) + 0.45, 0], "需要 " + L3fmt(r.total) + " / " + p.vram + " GB", r.fits ? "mint" : "bad");
  S.label([r.fits ? 2.3 : 1.4, r.fits ? 3.15 : 2.9, 0], r.fits ? "每人 " + L3fmt(r.tok) + " 词元/秒" : "装不下 一个字也出不来", !r.fits ? "bad" : r.tok < 5 ? "gold" : "mint");
  if (long) S.label([L3d_cl(x0 + (p.ctx + p.doc) * v / 2, -2, 1.4), 0.75, zT], "文档超出 " + L3fmt(p.doc - p.ctx) + " 千词元", "bad");
  else if (r.kv > r.w) S.label([tx + hw + 0.9, y0 + (r.w + r.kv / 2) * u, 0], "缓存比模型还大", "gold");
  else S.label([x0 + p.ctx * v / 2, 0.8, zT], "上下文 " + p.ctx + " 千词元", "blue");
  return { at: [0, 1.4, 0.4] }; } };
