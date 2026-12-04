/* Virtual lab, whole products: design a complete machine and see whether it works as a system.
   Each model strings together the part-level formulas used elsewhere in the lab. They are
   first-order engineering estimates: right in their trends and orders of magnitude, not design tools. */
Object.assign(LABMATH, {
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
});

/* which experiments belong to each entry of the product maps */
const LAB_PRODUCTS = { "智能手机": ["phone", "charge"], "外骨骼": ["exosuit", "elbow"], "电动汽车": ["ev", "vehicle", "pack"], "四旋翼无人机": ["drone"], "机械臂": ["arm"], "AI 应用": ["llm", "neuron", "softmax"], "计算机": ["pc", "cpu", "amdahl"], "芯片": ["chip", "mosfet", "logic"],
  "锂离子电池": ["charge", "pack"], "运载火箭": ["launch", "rocket"], "人造卫星": ["satellite", "orbit"], "飞机": ["aircraft", "lift"], "3D 打印机": ["printer"], "太阳能发电系统": ["solarsys", "solar"], "人形机器人": ["humanoid", "arm"],
  "电动自行车": ["vehicle", "pack", "charge"], "空调": ["engine", "gas", "pid"], "洗衣机": ["resonance", "gears", "pid"], "扫地机器人": ["pid", "sort", "pack"],
  "智能手表": ["heart", "charge", "sampling"], "无线耳机": ["beats", "sampling", "charge"], "无线路由器": ["sampling", "logic", "cpu"], "数码相机": ["lens", "sampling", "fringe"],
  "电视": ["led", "sampling", "mosfet"], "燃油汽车": ["engine", "gears", "vehicle"], "高铁": ["vehicle", "gears", "lift"], "电梯": ["pid", "lever", "gears"],
  "风力发电机": ["lift", "gears", "pid"], "家用储能与充电桩": ["pack", "charge", "solarsys"], "微波炉": ["resonance", "gas", "circuit"] };
function bars(c, K, W, H, items, unit) { const n = items.length, rh = Math.min(46, (H - 24) / n), x0 = Math.min(150, W * 0.36), bw = W - x0 - 86, max = Math.max(...items.map(i => Math.max(i[1], i[2] || 0)), 1e-9);
  items.forEach(([label, v, lim, col], i) => { const y = 14 + i * rh; txt(c, label, x0 - 8, y + rh * 0.55, K.ink, "right", W < 480 ? 11 : 13); box(c, x0, y + 6, bw, rh - 16, 5, K.soft); box(c, x0, y + 6, clampv(v / max, 0, 1) * bw, rh - 16, 5, col || K.accent);
    if (lim) seg(c, x0 + clampv(lim / max, 0, 1) * bw, y + 2, x0 + clampv(lim / max, 0, 1) * bw, y + rh - 6, K.ink, 2, [3, 3]); txt(c, num(v) + (unit ? " " + unit : ""), x0 + bw + 6, y + rh * 0.55, K.ink, "left", 12); }); }

LABS.push({ id: "ev", name: "设计一台电动汽车", field: "整机设计",
  about: "你来定电池多大、电机多强、车身多重、风阻多大。程序把它们连起来算：整车多重、加速多快、能跑多远、充电多久。每一项都互相牵制：加电池能多跑，但车更重、更耗电、更难加速。",
  laws: ["行驶所需功率", "电池容量与续航", "充电功率与充电时间", "功率、扭矩与转速", "滑动摩擦定律"],
  params: [["bat", "电池", 20, 150, 1, 75, "kWh"], ["motor", "电机功率", 40, 800, 5, 200, "kW"], ["body", "不含电池的车重", 800, 2500, 10, 1400, "kg"], ["cda", "风阻系数 × 迎风面积", 0.4, 1.2, 0.01, 0.58, "m²"], ["charger", "充电桩功率", 7, 480, 1, 150, "kW"], ["awd", "驱动", ["两轮驱动", "四轮驱动"], 0]],
  scenes: [["家用轿车", { bat: 75, motor: 200, body: 1400, cda: 0.58, charger: 150, awd: 0 }], ["微型代步车", { bat: 20, motor: 40, body: 800, cda: 0.62, charger: 7, awd: 0 }], ["性能车", { bat: 100, motor: 600, body: 1500, cda: 0.55, charger: 250, awd: 1 }], ["大电池越野车", { bat: 150, motor: 400, body: 2300, cda: 1, charger: 150, awd: 1 }], ["大马力两驱：轮胎抓不住", { bat: 80, motor: 600, body: 1400, cda: 0.58, charger: 150, awd: 0 }], ["小电机上高速", { bat: 60, motor: 40, body: 1500, cda: 0.9, charger: 60, awd: 0 }]],
  tasks: [["以 120 km/h 能跑 500 公里以上，整车不超过 2200 公斤", p => { const r = LABMATH.ev(p.bat, p.motor, p.body, p.cda, p.charger, p.awd); return r.r120 >= 500 && r.m <= 2200; }], ["0 到 100 km/h 做到 3.5 秒以内", p => LABMATH.ev(p.bat, p.motor, p.body, p.cda, p.charger, p.awd).t100 <= 3.5], ["10% 到 80% 充电不超过 20 分钟，而且充电桩功率没有超过电池能接受的上限", p => { const r = LABMATH.ev(p.bat, p.motor, p.body, p.cda, p.charger, p.awd); return r.tCharge <= 20 && !r.cLimited; }]],
  draw(c, W, H, p, t, K) { const r = memo(p, [p.bat, p.motor, p.body, p.cda, p.charger, p.awd].join(), () => LABMATH.ev(p.bat, p.motor, p.body, p.cda, p.charger, p.awd)), tm = isFinite(r.t100) ? Math.max(6, r.t100 * 1.15) : 20, g = plot(c, K, W, H, { x: [0, tm], y: [0, 120], xl: "时间 (s)", yl: "车速 (km/h)" });
    g.path(r.curve, K.accent); g.hline(100, K.muted, "100 km/h"); if (isFinite(r.t100)) { g.vline(r.t100, K.hot); g.dot(r.t100, 100, K.hot, 6); }
    const rows = [["整车质量（电池 " + r.mBat.toFixed(0) + " kg）", r.m.toFixed(0) + " kg"], ["0 到 100 km/h", isFinite(r.t100) ? r.t100.toFixed(1) + " 秒" : "到不了"], ["最高车速（只看功率，不计电机转速上限）", r.top.toFixed(0) + " km/h"], ["续航：120 km/h ／ 50 km/h", r.r120.toFixed(0) + " ／ " + r.r50.toFixed(0) + " km"], ["10% 到 80% 充电", r.tCharge >= 90 ? (r.tCharge / 60).toFixed(1) + " 小时" : r.tCharge.toFixed(0) + " 分钟"]];
    if (r.top < 140) return out(rows, "bad", "电机太小：最高只能跑到 " + r.top.toFixed(0) + " km/h，上不了高速，也没有超车的余量。电机功率要按“最高车速时的阻力 × 车速”来选，再留出爬坡和加速的余量。");
    if (r.cLimited) return out(rows, "warn", "充电桩给得出 " + p.charger + " 千瓦，但这块电池最多只能接受约 " + r.pc.toFixed(0) + " 千瓦（3 倍率）。再大的桩也快不了，硬充会析锂、过热。想充得更快，要么加大电池，要么换能承受更高倍率的电芯。");
    if (r.grip > 0.85 && p.motor > 150) return out(rows, "warn", "加速全程受轮胎抓地力限制：电机的劲使不出来，再加功率加速也不会变快，只会烧胎。" + (p.awd ? "四驱已经用上了全部车重，剩下的只有换更黏的轮胎。" : "改成四轮驱动，把全车的重量都用来抓地，才快得起来。"));
    if (r.mBat / r.m > 0.38) return out(rows, "warn", "电池已占整车重量的 " + (r.mBat / r.m * 100).toFixed(0) + "%：越往上加，多出来的电越是用来驮电池自己，续航的增长越来越慢。降低风阻和车重，比继续堆电池划算。");
    return out(rows, "ok", "各项指标互相牵制：电池决定续航也决定车重，车重和风阻决定耗电，电机和驱动方式决定加速。注意高速续航比低速短得多，因为空气阻力随速度的平方增长。"); } });

LABS.push({ id: "drone", name: "设计一架四旋翼无人机", field: "整机设计",
  about: "选机架、电池、螺旋桨和电机，看它飞不飞得起来、能悬停多久、还能带多重。无人机设计的核心矛盾：电池越大飞得越久，但电池本身的重量又要更多的电来托住。",
  laws: ["多旋翼的悬停条件", "推重比", "电池的基本计算", "电池容量与续航"],
  params: [["frame", "机架、电机、电路的重量", 100, 8000, 10, 600, "g"], ["S", "电池串联节数", 2, 12, 1, 4, "串"], ["mah", "电池容量", 500, 30000, 100, 5000, "mAh"], ["inch", "螺旋桨直径", 3, 30, 0.5, 10, "英寸"], ["tmax", "单个电机的最大推力", 100, 12000, 50, 1200, "g"], ["payload", "挂载的重量", 0, 10000, 50, 0, "g"]],
  scenes: [["航拍机", { frame: 600, S: 4, mah: 5000, inch: 10, tmax: 1200, payload: 0 }], ["穿越机：小而猛", { frame: 320, S: 6, mah: 1300, inch: 5, tmax: 1500, payload: 0 }], ["载重机", { frame: 4500, S: 12, mah: 22000, inch: 28, tmax: 9000, payload: 5000 }], ["电池加太多", { frame: 600, S: 4, mah: 26000, inch: 10, tmax: 1200, payload: 0 }], ["挂了太重的东西", { frame: 600, S: 4, mah: 5000, inch: 10, tmax: 1200, payload: 4000 }], ["小桨带重机", { frame: 1500, S: 6, mah: 8000, inch: 5, tmax: 1800, payload: 0 }]],
  tasks: [["悬停 30 分钟以上，推重比不低于 2", p => { const r = LABMATH.drone(p.frame, p.S, p.mah, p.inch, p.tmax, p.payload); return r.minutes >= 30 && r.twr >= 2; }], ["挂着 2 公斤还能悬停 15 分钟以上，推重比不低于 1.5", p => { const r = LABMATH.drone(p.frame, p.S, p.mah, p.inch, p.tmax, p.payload); return p.payload >= 2000 && r.minutes >= 15 && r.twr >= 1.5; }], ["找到“再加电池，悬停时间反而变短”的那一点（先加到飞不起来为止）", p => LABMATH.drone(p.frame, p.S, p.mah, p.inch, p.tmax, p.payload).twr < 1]],
  draw(c, W, H, p, t, K) { const r = LABMATH.drone(p.frame, p.S, p.mah, p.inch, p.tmax, p.payload), cx = W * 0.3, cy = H / 2, arm = Math.min(W * 0.2, H * 0.3), pr = clampv(p.inch * arm / 16, 8, arm * 0.95), fly = r.twr >= 1;
    for (const [dx, dy] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) { seg(c, cx, cy, cx + dx * arm * 0.7, cy + dy * arm * 0.7, K.ink, 5); c.save(); c.globalAlpha = 0.25; dot(c, cx + dx * arm * 0.7, cy + dy * arm * 0.7, pr, fly ? K.accent : K.bad); c.restore(); dot(c, cx + dx * arm * 0.7, cy + dy * arm * 0.7, 5, K.ink); }
    box(c, cx - 22, cy - 14, 44, 28, 6, K.muted); if (p.payload > 0) box(c, cx - 10, cy + 16, 20, 14, 3, K.blue);
    const gx = W * 0.62, gw = W * 0.3, gy = H * 0.3; txt(c, "悬停需要的油门", gx, gy - 12, K.muted, "left", 12); box(c, gx, gy, gw, 22, 6, K.soft); box(c, gx, gy, gw * clampv(r.throttle, 0, 1), 22, 6, r.throttle > 1 ? K.bad : r.throttle > 0.66 ? "#e0a23a" : K.good); txt(c, (r.throttle * 100).toFixed(0) + "%", gx + gw / 2, gy + 16, K.ink, "center", 13);
    txt(c, "重量的构成", gx, gy + 56, K.muted, "left", 12); let x = gx; for (const [v, col] of [[p.frame, K.muted], [r.mBat, K.hot], [p.payload, K.blue]]) { const w = gw * v / r.m; box(c, x, gy + 66, Math.max(0, w), 22, 3, col); x += w; } txt(c, "机架　电池　挂载", gx, gy + 106, K.muted, "left", 11);
    const rows = [["起飞重量（电池 " + r.mBat.toFixed(0) + " g）", r.m.toFixed(0) + " g"], ["推重比", r.twr.toFixed(2)], ["悬停功率", r.hoverW.toFixed(0) + " W"], ["悬停时间", fly ? r.minutes.toFixed(1) + " 分钟" : "飞不起来"], ["全油门时电池放电倍率", r.cRate.toFixed(0) + " C"]];
    if (!fly) return out(rows, "bad", "飞不起来：四个电机全开的总推力 " + (4 * p.tmax) + " 克，小于起飞重量 " + r.m.toFixed(0) + " 克。减重、换更大推力的电机和桨，或者少带点电池。");
    if (r.twr < 1.5) return out(rows, "warn", "能离地，但推重比只有 " + r.twr.toFixed(2) + "：悬停就要用掉 " + (r.throttle * 100).toFixed(0) + "% 的油门，剩下的余量不够对付阵风和急转，容易失控掉下来。一般要求推重比在 2 以上。");
    if (r.cRate > 35) return out(rows, "warn", "全油门时电池要以 " + r.cRate.toFixed(0) + " C 放电，超过了普通动力电池的能力（约 25 到 35 C）：电压会被拉垮，电池鼓包、寿命骤减。穿越机因此用专门的高倍率电池（标称 100 C 以上），代价是只能用几十到一百多次；其他机型应该加大电池容量。");
    if (r.disk > 300) return out(rows, "warn", "桨太小：每平方米桨盘要托起 " + (r.disk / 9.81).toFixed(0) + " 公斤，空气被推得又急又少，悬停功率高达 " + r.hoverW.toFixed(0) + " 瓦，是换成大桨时的好几倍。小桨的好处只有灵活和结实。");
    if (r.minutes < 10) return out(rows, "warn", "只能悬停 " + r.minutes.toFixed(0) + " 分钟，扣掉起飞、返航和保留电量，能干活的时间只有一半左右。");
    if (r.mBat / r.m > 0.55) return out(rows, "warn", "电池占了起飞重量的 " + (r.mBat / r.m * 100).toFixed(0) + "%。悬停功率随重量的 1.5 次方增长，电池加到一定程度后，多出来的电还不够托住电池自己，悬停时间开始下降。");
    return out(rows, "ok", "同样的重量，桨越大越省电：大桨推动更多的空气、但推得更慢，产生同样推力所需的功率更小。所以长航时的无人机都用大桨慢转，穿越机用小桨是为了灵活。"); } });

LABS.push({ id: "phone", name: "设计一部手机", field: "整机设计",
  about: "屏幕、电池、芯片、机身厚度，都塞进一块巴掌大的板子里。看续航、发热、重量怎样互相打架：屏幕越亮越大越耗电，芯片越强越烫，电池越大越重、越占地方。",
  laws: ["屏幕的像素密度", "散热与热阻", "电池容量与续航", "充电功率与充电时间", "刷新率与帧时间"],
  params: [["mah", "电池容量", 2000, 8000, 100, 5000, "mAh", [500, 12000]], ["inch", "屏幕尺寸", 5, 7.6, 0.1, 6.7, "英寸", [3, 13]], ["res", "分辨率", ["1080P（2400 × 1080）", "1.5K（2772 × 1240）", "2K（3200 × 1440）"], 0], ["nits", "屏幕亮度", 100, 2000, 50, 500, "尼特"], ["hz", "刷新率", ["60 Hz", "90 Hz", "120 Hz"], 2], ["soc", "芯片", ["省电的中端芯片（满载约 4 W）", "旗舰芯片（满载约 8 W）", "极限性能（满载约 12 W）"], 0], ["thick", "机身厚度", 6, 12, 0.1, 8, "mm", [4, 20]], ["chg", "充电功率", 10, 240, 1, 67, "W"]],
  scenes: [["主流旗舰", { mah: 5000, inch: 6.7, res: 1, nits: 500, hz: 2, soc: 1, thick: 8, chg: 67 }], ["长续航千元机", { mah: 6500, inch: 6.7, res: 0, nits: 400, hz: 0, soc: 0, thick: 8.6, chg: 33 }], ["追求轻薄", { mah: 6000, inch: 6.3, res: 1, nits: 500, hz: 2, soc: 1, thick: 6, chg: 45 }], ["户外强光下拉满亮度", { mah: 5000, inch: 6.7, res: 2, nits: 2000, hz: 2, soc: 1, thick: 8, chg: 67 }], ["游戏手机", { mah: 6000, inch: 6.8, res: 1, nits: 600, hz: 2, soc: 2, thick: 9.5, chg: 120 }]],
  tasks: [["看视频能撑 20 小时以上，重量不超过 210 克", p => { const r = LABS.find(l => l.id === "phone").calc(p); return r.hVideo >= 20 && r.mass <= 210; }], ["让玩游戏时的机身表面不超过 45 度", p => LABS.find(l => l.id === "phone").calc(p).tGame <= 45], ["做一部“电池塞不进去”的手机", p => LABS.find(l => l.id === "phone").calc(p).share > 0.5]],
  calc(p) { return LABMATH.phone(p.mah, p.inch, [2400, 2772, 3200][p.res], p.nits, [60, 90, 120][p.hz], [4, 8, 12][p.soc], p.thick, p.chg); },
  draw(c, W, H, p, t, K) { const r = this.calc(p), sc = Math.min((H - 30) / 175, W * 0.3 / 80), ph = p.inch * 25.4 * 20 / Math.sqrt(481) * sc, pw = p.inch * 25.4 * 9 / Math.sqrt(481) * sc, x = W * 0.2 - pw / 2, y = (H - ph) / 2, hot = clampv((r.tGame - 35) / 25, 0, 1);
    box(c, x, y, pw, ph, 14, K.panel, K.ink); c.save(); c.globalAlpha = 0.25 + hot * 0.5; box(c, x + 4, y + 4, pw - 8, ph - 8, 11, hot > 0.4 ? K.bad : K.accent); c.restore(); const bh = ph * clampv(r.share, 0.05, 1) * 0.9; box(c, x + pw * 0.15, y + ph - bh - 8, pw * 0.7, bh, 6, r.share > 0.5 ? K.bad : K.hot); txt(c, "电池", x + pw / 2, y + ph - bh / 2 - 4, "#fff", "center", 12);
    const sx = x + pw + 26; box(c, sx, y, Math.max(3, p.thick * sc), ph, 3, K.muted); txt(c, p.thick + " mm", sx + p.thick * sc / 2, y + ph + 16, K.muted, "center", 11);
    c.save(); c.translate(W * 0.44, 0); bars(c, K, W * 0.56, H, [["屏幕耗电", r.screen, 0, K.blue], ["看视频总耗电", r.video, 0, K.accent], ["玩游戏总耗电", r.game, r.sustain, r.tGame > 45 ? K.bad : K.hot]], "W"); c.restore(); txt(c, "虚线：机身靠自然散热能长期承受的功率", W * 0.44 + 10, H - 10, K.muted, "left", 11);
    const rows = [["看视频", r.hVideo.toFixed(1) + " 小时"], ["玩游戏", r.hGame.toFixed(1) + " 小时"], ["玩游戏时机身表面", r.tGame.toFixed(0) + " °C"], ["重量", r.mass.toFixed(0) + " g"], ["像素密度 ／ 充满电", r.ppi.toFixed(0) + " ppi ／ " + r.chargeMin.toFixed(0) + " 分钟"]];
    if (r.share > 0.5) return out(rows, "bad", "电池塞不进去：它要占掉机身 " + (r.share * 100).toFixed(0) + "% 的体积，主板、摄像头、扬声器、无线充电线圈就没有地方了。实际的手机里电池大约占三成。要么加厚机身，要么减小电池。");
    if (r.tGame > 52) return out(rows, "bad", "太烫：持续玩游戏时机身表面会到 " + r.tGame.toFixed(0) + " 度，超过手能握住的温度（约 45 度）。真实的手机不会真烫到这样，而是自动降频、降亮度，于是你买的旗舰性能只能维持几分钟。手机没有风扇，长期能散掉的热只有 " + r.sustain.toFixed(1) + " 瓦左右。");
    if (r.cRate > 6) return out(rows, "warn", "充电功率相当于 " + r.cRate.toFixed(1) + " 倍率，单块电芯承受不了。量产的百瓦快充是把电池分成两块串联、用电荷泵降压，并配上专门的散热，代价是容量小一些、寿命短一些。");
    if (r.mass > 230) return out(rows, "warn", "超过 230 克，长时间单手拿会累。大电池、大屏幕和轻薄不可兼得。");
    return out(rows, r.tGame > 45 ? "warn" : "ok", r.tGame > 45 ? "玩游戏时机身约 " + r.tGame.toFixed(0) + " 度，偏热，玩久了会降频。" : "这是一组能平衡的设计。像素密度超过约 400 之后，正常距离下肉眼已分辨不出差别，多出来的像素只是多耗电。"); } });

LABS.push({ id: "pc", name: "配一台电脑", field: "整机设计",
  about: "选处理器、显卡、内存、电源和散热器，再告诉它你要拿来做什么。程序会算出功耗够不够、会不会过热、谁在拖后腿。配电脑最常见的错误都在这里：电源不够、散热不够、某一个部件成了瓶颈。",
  laws: ["散热与热阻", "焦耳定律与电功率", "阿姆达尔定律", "处理器的性能方程", "刷新率与帧时间"],
  params: [["cpu", "处理器", ["入门 6 核（65 W）", "主流 8 核（125 W）", "旗舰 24 核（253 W）"], 1], ["gpu", "显卡", ["不装独立显卡", "中端（200 W，12 GB 显存）", "高端（320 W，16 GB）", "旗舰（450 W，24 GB）"], 1], ["ram", "内存", ["8 GB", "16 GB", "32 GB", "64 GB"], 1], ["psu", "电源额定功率", 300, 1600, 50, 650, "W"], ["cool", "处理器散热器", ["原装小风扇", "塔式风冷", "360 水冷"], 1], ["res", "显示器分辨率", ["1080P", "2K", "4K"], 1], ["task", "主要用途", ["办公上网", "玩大型游戏", "视频剪辑与渲染", "本地跑大模型"], 1]],
  scenes: [["办公机", { cpu: 0, gpu: 0, ram: 1, psu: 300, cool: 0, res: 0, task: 0 }], ["主流游戏机", { cpu: 1, gpu: 1, ram: 1, psu: 650, cool: 1, res: 1, task: 1 }], ["顶配 4K 游戏", { cpu: 2, gpu: 3, ram: 2, psu: 1000, cool: 2, res: 2, task: 1 }], ["旗舰显卡配入门处理器", { cpu: 0, gpu: 3, ram: 1, psu: 850, cool: 1, res: 0, task: 1 }], ["电源买小了", { cpu: 2, gpu: 3, ram: 2, psu: 550, cool: 2, res: 2, task: 1 }], ["旗舰处理器配原装风扇", { cpu: 2, gpu: 1, ram: 2, psu: 750, cool: 0, res: 1, task: 2 }], ["用核显跑大模型", { cpu: 1, gpu: 0, ram: 2, psu: 450, cool: 1, res: 0, task: 3 }]],
  tasks: [["4K 游戏达到 100 帧以上，电源留出 25% 余量，处理器不超过 85 度", p => { const L = LABS.find(l => l.id === "pc"), r = L.calc(p); return p.task === 1 && p.res === 2 && r.fps >= 100 && p.psu >= r.peak * 1.25 && r.raw <= 85; }], ["配出一台“显卡再强帧数也不涨”的处理器瓶颈机（1080P 游戏）", p => { const r = LABS.find(l => l.id === "pc").calc(p); return p.task === 1 && p.res === 0 && p.gpu >= 2 && r.cpuFps < r.gpuFps * 0.7; }], ["让电源过载", p => { const r = LABS.find(l => l.id === "pc").calc(p); return r.peak > p.psu; }]],
  calc(p) { return LABMATH.pc(p.cpu, p.gpu, [8, 16, 32, 64][p.ram], p.psu, p.cool, p.res, p.task); },
  draw(c, W, H, p, t, K) { const r = this.calc(p), ram = [8, 16, 32, 64][p.ram], over = r.peak > p.psu, tight = !over && p.psu < r.peak * 1.25, hotC = r.raw > 95, items = [["这项任务的功耗", r.power, 0, K.accent], ["全部满载时的功耗", r.peak, p.psu, over ? K.bad : tight ? "#e0a23a" : K.blue], ["处理器温度", r.temp, 95, hotC ? K.bad : r.temp > 85 ? "#e0a23a" : K.good]];
    if (p.task === 1) items.push(["处理器能供给的帧数", r.cpuFps, 0, K.hot], ["显卡能画出的帧数", r.gpuFps, 0, K.blue]); bars(c, K, W, H, items, ""); txt(c, "虚线：电源额定功率、处理器的温度上限 95 °C", 12, H - 8, K.muted, "left", 11);
    const perf = p.task === 1 ? ["游戏帧数", r.fps.toFixed(0) + " 帧（" + (r.cpuFps < r.gpuFps ? "被处理器限制" : "被显卡限制") + "）"] : p.task === 3 ? ["显存能装下的模型（4 位量化）", r.model ? "约 " + (r.model * 10).toFixed(0) + " 亿参数以内" : "没有独立显卡"] : p.task === 2 ? ["渲染速度（相对值）", r.render.toFixed(0)] : ["表现", "绰绰有余"];
    const rows = [["这项任务的功耗", r.power.toFixed(0) + " W"], ["满载峰值 ／ 电源", r.peak.toFixed(0) + " ／ " + p.psu + " W"], ["处理器温度", r.temp.toFixed(0) + " °C" + (hotC ? "（已降频到 " + (r.hold * 100).toFixed(0) + "%）" : "")], perf, ["每天用 4 小时的年电费", r.yearCost.toFixed(0) + " 元"]];
    if (over) return out(rows, "bad", "电源过载：处理器和显卡同时满载需要 " + r.peak.toFixed(0) + " 瓦，超过了电源的 " + p.psu + " 瓦。表现是一进游戏或一开始渲染就黑屏重启。电源要按峰值再留两到三成余量来选，劣质电源还可能连带烧毁其他部件。");
    if (hotC) return out(rows, "bad", "处理器过热：这个散热器压不住 " + (LABMATH.PC_CPU[p.cpu][0] * LABMATH.PC_LOAD[p.task][0]).toFixed(0) + " 瓦的发热，温度顶到 95 度的上限后自动降频，性能只剩 " + (r.hold * 100).toFixed(0) + "%。花了旗舰的钱，得到的是中端的速度。换更强的散热器。");
    if (ram < r.need) return out(rows, "warn", "内存不够：这项用途至少要 " + r.need + " GB，你只有 " + ram + " GB。系统会把放不下的内容挪到硬盘上，硬盘比内存慢上千倍，表现就是切换程序时长时间卡住。");
    if (p.task === 3 && !r.vram) return out(rows, "warn", "没有独立显卡：大模型只能放在内存里用处理器算，速度大约是显卡的几十分之一，每秒只能出一两个字。跑大模型最看重的是显存大小，其次是显存带宽。");
    if (p.task === 1 && r.cpuFps < r.gpuFps * 0.7) return out(rows, "warn", "处理器成了瓶颈：显卡每秒能画 " + r.gpuFps.toFixed(0) + " 帧，但处理器只来得及准备 " + r.cpuFps.toFixed(0) + " 帧的数据，显卡有三成以上的能力在空等。分辨率越低，瓶颈越容易落在处理器上。");
    if (tight) return out(rows, "warn", "电源刚好够，但余量不到 25%：长期贴着上限工作，电源发热大、噪音大、寿命短，升级显卡时还得再换一次。");
    return out(rows, "ok", p.task === 1 && r.gpuFps < r.cpuFps * 0.5 ? "配置合理，帧数由显卡决定。想更流畅，降低分辨率或画质，或者换更强的显卡；这时换处理器没有用。" : "这套配置没有明显的短板。整机的表现取决于最慢的那一环，钱要花在瓶颈上。"); } });

LABS.push({ id: "launch", name: "发射一枚火箭入轨", field: "整机设计",
  about: "从点火到入轨的全过程，一步一步算出来：推力、重力、空气阻力、越来越轻的箭体、一二级分离。入轨不是“飞得够高”，而是“横着飞得够快”（每秒约 7.8 公里）。什么时候开始转弯是关键：太早会在稠密的大气里被撕碎，太晚则把燃料白白耗在对抗重力上。",
  laws: ["火箭方程（齐奥尔科夫斯基公式）", "推重比", "火箭的推力与比冲", "宇宙速度", "活力公式", "多级火箭的总速度增量"],
  params: [["twr", "起飞推重比", 0.8, 2.5, 0.01, 1.35, ""], ["isp1", "一级比冲", 230, 360, 1, 300, "秒", [150, 1000]], ["isp2", "二级比冲", 280, 470, 1, 348, "秒", [150, 1000]], ["frac", "有效载荷占起飞质量", 0.5, 6, 0.1, 2, "%"], ["split", "二级占起飞质量", 5, 40, 0.5, 20, "%"], ["turn", "用多久从竖直转到水平", 60, 600, 5, 280, "秒"]],
  scenes: [["标准的两级火箭", { twr: 1.35, isp1: 300, isp2: 348, frac: 2, split: 20, turn: 280 }], ["推重比不到 1", { twr: 0.95 }], ["转弯太早", { twr: 1.35, isp1: 300, isp2: 348, frac: 2, split: 20, turn: 60 }], ["一直往上冲，不转弯", { twr: 1.35, isp1: 300, isp2: 348, frac: 2, split: 20, turn: 600 }], ["载荷太贪心", { twr: 1.35, isp1: 300, isp2: 348, frac: 5, split: 20, turn: 280 }], ["氢氧上面级", { twr: 1.35, isp1: 300, isp2: 450, frac: 4, split: 22, turn: 300 }], ["推力过猛", { twr: 2.4, isp1: 300, isp2: 348, frac: 2, split: 20, turn: 200 }]],
  tasks: [["把载荷送入轨道（近地点不低于 120 公里）", p => { const r = LABS.find(l => l.id === "launch").calc(p); return r.orbit && r.maxq <= 60000; }], ["载荷占到 3.5% 以上还能入轨", p => { const r = LABS.find(l => l.id === "launch").calc(p); return p.frac >= 3.5 && r.orbit && r.maxq <= 60000; }], ["让箭体因为动压过大而解体", p => { const r = LABS.find(l => l.id === "launch").calc(p); return !r.fail && r.maxq > 60000 || r.fail === "crash" && r.maxq > 60000; }]],
  calc(p) { return memo(p, [p.twr, p.isp1, p.isp2, p.frac, p.split, p.turn].join(), () => LABMATH.launch(p.twr, p.isp1, p.isp2, p.frac / 100, p.split / 100, p.turn)); },
  draw(c, W, H, p, t, K) { const r = this.calc(p), xm = Math.max(300, ...r.pts.map(q => q[0])) * 1.05, ym = Math.max(250, ...r.pts.map(q => q[1])) * 1.1, g = plot(c, K, W, H, { x: [0, xm], y: [0, ym], xl: "水平飞出的距离 (km)", yl: "高度 (km)" }), broke = r.maxq > 60000;
    g.hline(100, K.muted, "100 km：太空的边界"); g.path(r.pts, r.orbit && !broke ? K.accent : K.bad); for (const [x, y, name] of r.events) { g.dot(x, y, K.hot, 5); txt(c, name, g.X(x) + 8, g.Y(y) + 4, K.hot, "left", 12); } const last = r.pts[r.pts.length - 1]; g.dot(last[0], last[1], r.orbit && !broke ? K.good : K.bad, 6);
    const rows = [["结果", r.fail === "twr" ? "没有离开发射台" : r.fail === "mass" ? "没有给一级留下质量" : broke ? "升空途中解体" : r.fail === "crash" ? "坠回地面" : r.escape ? "飞离地球" : r.orbit ? "入轨" : "亚轨道，会落回来"], ["关机时的速度 ／ 高度", r.fail === "twr" || r.fail === "mass" ? "—" : (r.v / 1000).toFixed(2) + " km/s ／ " + Math.max(0, r.h).toFixed(0) + " km"], ["轨道的近地点 ／ 远地点", r.rp !== undefined ? r.rp.toFixed(0) + " ／ " + r.ra.toFixed(0) + " km" : "—"], ["最大动压 ／ 最大过载", (r.maxq / 1000).toFixed(0) + " kPa ／ " + r.maxg.toFixed(1) + " g"], ["理想速度增量（不计损失）", r.dvIdeal ? (r.dvIdeal / 1000).toFixed(2) + " km/s" : "—"]];
    if (r.fail === "twr") return out(rows, "bad", "推重比不到 1：发动机的推力还没有火箭自己重，点火后它只是坐在发射台上烧燃料。实际火箭的起飞推重比在 1.2 到 1.6 之间：太小，燃料大量浪费在对抗重力上；太大，结构和乘员承受不了。");
    if (r.fail === "mass") return out(rows, "bad", "二级和载荷加起来已经占满了起飞质量，一级没有燃料可带。");
    if (broke) return out(rows, "bad", "箭体解体：最大动压达到 " + (r.maxq / 1000).toFixed(0) + " 千帕，超过了箭体能承受的约 60 千帕。动压 = 空气密度 × 速度² ÷ 2，在低空稠密的大气里飞得太快、太平就会这样。真实的火箭在这一段会主动收油门，并尽量垂直穿出大气。");
    if (r.fail === "crash") return out(rows, "bad", "坠回地面：火箭在发动机还工作时就掉回来了，通常是转弯太早、推力又不足以维持高度。");
    if (r.orbit) return out(rows, r.maxg > 6 ? "warn" : "ok", "入轨了：关机时横向速度够快，轨道最低点也在大气层之外。" + (r.maxg > 6 ? "但最大过载 " + r.maxg.toFixed(1) + " g，载人任务一般控制在 4 到 5 g 以内，快烧完时要收小推力。" : "") + "理想速度增量是 " + (r.dvIdeal / 1000).toFixed(1) + " km/s，其中约 1.5 到 2 km/s 被重力和空气阻力吃掉了。");
    if (r.escape) return out(rows, "warn", "速度超过了逃逸速度，载荷会离开地球，而不是留在轨道上。");
    return out(rows, "bad", "没有入轨：关机时速度 " + (r.v / 1000).toFixed(2) + " km/s，" + (r.rp !== undefined ? "算出来的轨道最低点在 " + r.rp.toFixed(0) + " 公里（要高于 120 才不会被大气拖回来），" : "") + "绕不满一圈就会落回大气层。" + (r.vy > 800 ? "关机时还在快速往上冲：转弯太晚，燃料用在了爬高而不是加速上。" : r.h < 120 ? "高度不够：转弯太早或推力偏小。" : "横向速度不够：减少载荷、提高比冲，或调整两级的质量分配。")); } });

LABS.push({ id: "satellite", name: "设计一颗卫星", field: "整机设计",
  about: "轨道高度一旦选定，周期、速度、每圈有多久在地球的阴影里、信号往返要多久，就全定了。在此基础上给它配太阳能板和电池：要在晒得到太阳的那段时间里，攒够阴影里用的电。",
  laws: ["轨道周期与同步轨道", "宇宙速度", "太阳常数", "无线链路预算", "开普勒第三定律"],
  params: [["h", "轨道高度", 160, 40000, 10, 550, "km", [160, 40000]], ["power", "卫星用电", 20, 5000, 10, 300, "W"], ["panel", "太阳能板面积", 0.1, 40, 0.1, 2, "m²"], ["bat", "电池", 10, 10000, 10, 700, "Wh"], ["mass", "卫星质量", 1, 5000, 1, 250, "kg"]],
  scenes: [["低轨互联网卫星", { h: 550, power: 300, panel: 2, bat: 700, mass: 250 }], ["空间站的高度", { h: 400, power: 300, panel: 2, bat: 700, mass: 250 }], ["太低：很快掉下来", { h: 200, power: 300, panel: 2, bat: 700, mass: 250 }], ["导航卫星", { h: 20200, power: 1500, panel: 8, bat: 3000, mass: 1000 }], ["地球同步轨道", { h: 35790, power: 3000, panel: 15, bat: 6000, mass: 3000 }], ["板子太小", { h: 550, power: 800, panel: 1, bat: 2000, mass: 250 }], ["电池太小", { h: 550, power: 300, panel: 2, bat: 60, mass: 250 }], ["辐射带里", { h: 5000, power: 300, panel: 2, bat: 1500, mass: 250 }]],
  tasks: [["把卫星放上地球同步轨道（绕一圈正好一个恒星日）", p => LABMATH.satellite(p.h, p.power, p.panel, p.bat, p.mass).geo], ["在 550 公里给 1000 瓦的设备供电：发电够用，电池每圈放电不超过 30%", p => { const r = LABMATH.satellite(p.h, p.power, p.panel, p.bat, p.mass); return Math.abs(p.h - 550) <= 10 && p.power >= 1000 && r.avg >= r.need && r.dod <= 0.3; }], ["找一条寿命不到一个月的轨道", p => LABMATH.satellite(p.h, p.power, p.panel, p.bat, p.mass).days < 30]],
  draw(c, W, H, p, t, K) { const r = LABMATH.satellite(p.h, p.power, p.panel, p.bat, p.mass), rr = (6371 + p.h) / 6371, s = Math.min(W * 0.36, H * 0.46) / (rr * 1.08), cx = W * 0.42, cy = H / 2, Re = Math.max(6, s), ro = rr * s, half = Math.asin(1 / rr);
    c.fillStyle = "rgba(0,0,0,.12)"; c.fillRect(cx, cy - Re, W - cx, 2 * Re); for (let i = 0; i < 4; i++) arrow(c, "#f0a020", 8, cy - Re * 0.9 + i * Re * 0.6, 8 + Math.min(40, W * 0.06), cy - Re * 0.9 + i * Re * 0.6, 2); txt(c, "阳光", 8, cy - Re - 12 < 12 ? 14 : cy - Re - 12, "#f0a020", "left", 12);
    dot(c, cx, cy, Re, K.blue); c.strokeStyle = K.accent; c.lineWidth = 2; c.beginPath(); c.arc(cx, cy, ro, half, 2 * Math.PI - half); c.stroke(); c.strokeStyle = K.ink; c.lineWidth = 3; c.beginPath(); c.arc(cx, cy, ro, -half, half); c.stroke(); const a = t * 0.5 + 2.4; dot(c, cx + ro * Math.cos(a), cy + ro * Math.sin(a), 5, K.hot);
    const tm = r.T >= 7200 ? (r.T / 3600).toFixed(2) + " 小时" : (r.T / 60).toFixed(1) + " 分钟", life = r.days < 60 ? r.days.toFixed(0) + " 天" : r.days < 36500 ? (r.days / 365).toFixed(1) + " 年" : "上百年以上";
    const rows = [["绕一圈 ／ 速度", tm + " ／ " + r.v.toFixed(2) + " km/s"], ["每圈在阴影里", (r.ecl * 100).toFixed(0) + "%（" + (r.ecl * r.T / 60).toFixed(0) + " 分钟）"], ["平均发电 ／ 需要", r.avg.toFixed(0) + " ／ " + r.need.toFixed(0) + " W"], ["电池每圈放掉", isFinite(r.dod) ? (r.dod * 100).toFixed(0) + "%" : "—"], ["不补充燃料能待多久（粗估）", life], ["信号单程延迟 ／ 能看到的地面半径", r.delay.toFixed(1) + " ms ／ " + r.cover.toFixed(0) + " km"]];
    if (r.avg < r.need) return out(rows, "bad", "发电不够：一圈平均下来只有 " + r.avg.toFixed(0) + " 瓦，而设备加上充电损耗要 " + r.need.toFixed(0) + " 瓦，电池会一圈比一圈亏，几圈之后断电。加大太阳能板，或降低功耗。");
    if (r.dod > 1) return out(rows, "bad", "电池撑不过阴影：每圈有 " + (r.ecl * r.T / 60).toFixed(0) + " 分钟晒不到太阳，这段时间要用 " + r.eEcl.toFixed(0) + " 瓦时，电池只有 " + p.bat + " 瓦时，中途就没电了。");
    if (r.days < 30) return out(rows, "bad", "轨道太低：这里仍有稀薄的大气，阻力让卫星不断降低，大约 " + r.days.toFixed(0) + " 天后坠入大气层烧毁。越低大气越密，掉得越快。低于约 300 公里的卫星必须不停地开发动机维持高度。");
    if (p.h <= 2000 && r.dod > 0.3) return out(rows, "warn", "电池每圈要放掉 " + (r.dod * 100).toFixed(0) + "%。低轨卫星一年要充放五千多次，放得这么深，电池一两年就衰减报废。一般把每圈的放电深度控制在 30% 以内，所以电池要选得比“刚好够用”大几倍。");
    if (p.h > 2000 && r.dod > 0.8) return out(rows, "warn", "电池每次进阴影要放掉 " + (r.dod * 100).toFixed(0) + "%，几乎放空，没有留余量。高轨卫星一年只有几十到一百多次阴影，可以放得比低轨深，但一般也不超过 70% 到 80%。");
    if (p.h > 1000 && p.h < 20000) return out(rows, "warn", "这个高度处在范艾伦辐射带里：高能粒子会让普通电子器件出错甚至损坏，电路要专门做抗辐射加固，太阳能板也衰减得更快。所以大多数卫星要么在它下面，要么在它上面。");
    if (r.geo) return out(rows, "ok", "地球同步轨道：绕一圈的时间正好等于地球自转一周，从地面看它停在天上不动，一颗就能覆盖三分之一个地球。代价是太远：信号单程约 120 毫秒，打电话能感觉到迟滞；发射所需的能量也大得多。");
    return out(rows, r.days < 365 * 5 ? "warn" : "ok", r.days < 365 * 5 ? "能用，但轨道不算高，估计 " + life + " 后会因大气阻力坠落，要带燃料定期抬升。好处是离地面近，信号延迟小、拍照清楚，报废后也会自己掉下来、不留垃圾。" : "供电和轨道都没有问题。轨道越低，延迟越小、每颗看到的范围也越小，所以低轨互联网需要成千上万颗卫星接力。"); } });

LABS.push({ id: "aircraft", name: "设计一架飞机", field: "整机设计",
  about: "给定重量、机翼、发动机和燃油，看它起飞要多长的跑道、巡航飞多快、最远能飞多远。图上的曲线是不同速度下需要的推力：飞得太慢要靠大迎角硬撑，飞得太快空气阻力猛增，中间有一个最省力的速度。",
  laws: ["升力公式", "失速速度", "布雷盖航程公式", "推重比", "空气阻力公式", "失速"],
  params: [["m", "起飞质量", 0.5, 600, 0.5, 70, "吨"], ["S", "机翼面积", 8, 900, 0.5, 122.5, "m²"], ["AR", "展弦比（机翼的细长程度）", 4, 30, 0.1, 9.5, ""], ["T", "发动机总推力", 1, 1500, 1, 240, "kN"], ["fuel", "燃油占起飞质量", 5, 50, 1, 25, "%"], ["h", "巡航高度", 0, 13, 0.5, 11, "km"], ["cl", "放下襟翼后的最大升力系数", 1.2, 2.8, 0.05, 2.2, ""]],
  scenes: [["单通道客机", { m: 70, S: 122.5, AR: 9.5, T: 240, fuel: 25, h: 11, cl: 2.2 }], ["双通道远程客机", { m: 350, S: 437, AR: 9.6, T: 1020, fuel: 41, h: 10.5, cl: 2.3 }], ["小型私人飞机", { m: 1.1, S: 16, AR: 7.5, T: 2.6, fuel: 12, h: 2.5, cl: 1.8 }], ["滑翔机式的细长机翼", { m: 0.6, S: 14, AR: 28, T: 1, fuel: 5, h: 2, cl: 1.4 }], ["机翼太小", { m: 70, S: 50, AR: 9.5, T: 240, fuel: 25, h: 11, cl: 2.2 }], ["发动机太弱", { m: 70, S: 122.5, AR: 9.5, T: 70, fuel: 25, h: 11, cl: 2.2 }]],
  tasks: [["让航程超过 12000 公里", p => { const r = LABS.find(l => l.id === "aircraft").calc(p); return r.range >= 12000 && r.tAlt >= r.drag && r.mach <= 0.85 && r.roll <= 4000; }], ["让 70 吨以上的飞机在 1000 米以内离地", p => p.m >= 70 && LABS.find(l => l.id === "aircraft").calc(p).roll <= 1000], ["把最大升阻比做到 22 以上", p => LABS.find(l => l.id === "aircraft").calc(p).ld >= 22]],
  calc(p) { return LABMATH.aircraft(p.m, p.S, p.AR, p.T, p.fuel / 100, p.h, p.cl); },
  draw(c, W, H, p, t, K) { const r = this.calc(p), vmax = Math.max(r.vc * 1.6, 60), D = v => { const q = r.rho * v * v / 2 * p.S, clv = r.W / q; return q * (r.cd0 + r.k * clv * clv) / 1000; }, top = Math.max(r.tAlt / 1000 * 1.3, r.drag / 1000 * 2.5), g = plot(c, K, W, H, { x: [0, vmax * 3.6], y: [0, top], xl: "巡航高度上的飞行速度 (km/h)", yl: "推力 (kN)" });
    g.curve(x => x > 20 ? D(x / 3.6) : NaN, K.accent); g.hline(r.tAlt / 1000, K.hot, "这个高度上发动机能给的推力"); g.vline(r.vc * 3.6, K.muted, "最省力"); g.dot(r.vc * 3.6, r.drag / 1000, K.blue, 6);
    const rows = [["失速速度（起飞状态）", (r.vs * 3.6).toFixed(0) + " km/h"], ["起飞滑跑距离", isFinite(r.roll) ? r.roll.toFixed(0) + " m" : "离不了地"], ["最大升阻比", r.ld.toFixed(1)], ["巡航速度", (r.vc * 3.6).toFixed(0) + " km/h（" + r.mach.toFixed(2) + " 倍声速）"], ["航程", r.range.toFixed(0) + " km"]];
    if (!isFinite(r.roll)) return out(rows, "bad", "离不了地：发动机的推力连克服地面滚动阻力和空气阻力都不够，飞机在跑道上加不起速。");
    if (r.tAlt < r.drag) return out(rows, "bad", "爬不到这个高度：越高空气越稀薄，发动机吸进的空气少了，推力只剩地面的 " + (r.tAlt / (p.T * 1000) * 100).toFixed(0) + "%，已经小于最省力时所需的 " + (r.drag / 1000).toFixed(0) + " 千牛。每架飞机都有它的升限。");
    if (r.roll > 4000) return out(rows, "bad", "跑道不够：需要滑跑 " + r.roll.toFixed(0) + " 米才能离地，而世界上最长的民用跑道也只有四千多米。机翼太小或襟翼太弱，离地速度太高。加大机翼、加强襟翼或加大推力。");
    if (r.mach > 0.85) return out(rows, "warn", "最省力的速度已经到了 " + r.mach.toFixed(2) + " 倍声速：接近声速时机翼上方局部气流会先超过声速，产生激波，阻力陡增，这里用的公式不再成立。民航机因此都停在 0.78 到 0.85 倍声速；要更快，机翼就得后掠、变薄。可以加大机翼或飞低一些。");
    if (r.roll > 2500) return out(rows, "warn", "起飞要滑跑 " + r.roll.toFixed(0) + " 米，只有大型机场的跑道够长，高原或炎热天气下（空气更稀薄）还会更长。");
    return out(rows, "ok", "航程 = 速度 ÷ 油耗率 × 升阻比 × ln(起飞重量 ÷ 落地重量)。所以远程飞机要做三件事：发动机省油、机翼细长（升阻比高）、把尽量多的重量留给燃油。展弦比越大升阻比越高，但机翼更重、更容易抖，客机一般在 9 到 11。"); } });

LABS.push({ id: "exosuit", name: "设计一套助力外骨骼", field: "整机设计",
  about: "给背着重物行走的人设计一套腿部外骨骼。电机、减速器、电池和骨架本身都有重量，这些重量也要人和它自己来驮。真实的外骨骼研发了几十年才做到“穿上比不穿省力”，难点就在这笔账上。",
  laws: ["关节力矩与肌肉力", "直流电机的基本关系", "齿轮传动比", "步态周期", "人体的功率", "串联弹性驱动器"],
  params: [["load", "背的重量", 0, 80, 1, 30, "kg"], ["body", "体重", 45, 110, 1, 70, "kg"], ["assist", "外骨骼分担的关节力矩", 0, 80, 1, 40, "%"], ["tq", "电机额定扭矩", 0.2, 5, 0.1, 1.5, "N·m"], ["ratio", "减速比", 5, 200, 1, 50, ""], ["bat", "电池", 50, 1500, 10, 400, "Wh"], ["suit", "外骨骼自重", 3, 40, 0.5, 12, "kg"], ["v", "行走速度", 2, 8, 0.1, 5, "km/h"]],
  scenes: [["背 30 公斤行军", { load: 30, body: 70, assist: 40, tq: 1.5, ratio: 50, bat: 400, suit: 12, v: 5 }], ["太重的早期样机", { load: 30, body: 70, assist: 30, tq: 1.5, ratio: 50, bat: 800, suit: 35, v: 5 }], ["减速比太大：腿迈不快", { load: 30, body: 70, assist: 40, tq: 1.5, ratio: 190, bat: 400, suit: 12, v: 6 }], ["电机太小", { load: 50, body: 70, assist: 60, tq: 0.3, ratio: 30, bat: 400, suit: 8, v: 5 }], ["轻量化的民用助行", { load: 0, body: 65, assist: 25, tq: 0.8, ratio: 40, bat: 150, suit: 4, v: 4 }], ["电池太小", { load: 40, body: 70, assist: 60, tq: 2.5, ratio: 50, bat: 60, suit: 12, v: 5 }]],
  tasks: [["背 40 公斤，让人净省力 25% 以上，并且能走 4 小时以上", p => { const r = LABS.find(l => l.id === "exosuit").calc(p); return p.load >= 40 && r.saving >= 0.25 && r.hours >= 4; }], ["做一套“穿上比不穿更累”的外骨骼", p => LABS.find(l => l.id === "exosuit").calc(p).saving < 0], ["把减速比调到关节跟不上步子为止", p => { const r = LABS.find(l => l.id === "exosuit").calc(p); return r.wCan < r.wNeed; }]],
  calc(p) { return LABMATH.exosuit(p.load, p.body, p.assist / 100, p.tq, p.ratio, p.bat, p.suit, p.v); },
  draw(c, W, H, p, t, K) { const r = this.calc(p); bars(c, K, W, H, [["要外骨骼出的力矩", r.want, 0, K.blue], ["外骨骼出得了的力矩", r.can, r.want, r.can >= r.want ? K.good : K.bad], ["关节需要的转速", r.wNeed, 0, K.blue], ["关节转得到的转速", r.wCan, r.wNeed, r.wCan >= r.wNeed ? K.good : K.bad], ["不穿时人的消耗", r.met0, 0, K.muted], ["穿上后人的消耗", r.met, r.met0, r.met <= r.met0 ? K.good : K.bad]], ""); txt(c, "力矩 N·m　转速 rad/s　消耗 W；虚线是要达到的值", 12, H - 8, K.muted, "left", 11);
    const rows = [["行走时关节的峰值力矩", r.need.toFixed(0) + " N·m"], ["外骨骼出力 ／ 要求", r.can.toFixed(0) + " ／ " + r.want.toFixed(0) + " N·m"], ["人净省力", (r.saving * 100).toFixed(0) + "%"], ["耗电 ／ 续航", r.elec.toFixed(0) + " W ／ " + r.hours.toFixed(1) + " 小时"], ["人和外骨骼一共要驮", r.M.toFixed(0) + " kg"]];
    if (r.wCan < r.wNeed) return out(rows, "bad", "关节跟不上步子：减速比 " + p.ratio + " 把电机的转速降到了每秒 " + r.wCan.toFixed(1) + " 弧度，而以这个速度走路关节要转到 " + r.wNeed.toFixed(1) + "。电机不但帮不上忙，还拖着腿走，人得额外使劲去“带”它。减速比是扭矩和速度之间的交换，不能两头都要。");
    if (r.saving < 0) return out(rows, "bad", "穿上比不穿更累：外骨骼自重 " + p.suit + " 公斤带来的额外消耗，超过了它帮你省下的。这正是外骨骼几十年来最难过的一关。出路是减重（碳纤维骨架、小而高功率密度的电机）、提高助力比例，或者只在最费力的关节上助力。");
    if (r.can < r.want * 0.99) return out(rows, "warn", "电机出不了要求的力矩：只能给到 " + (r.can / r.want * 100).toFixed(0) + "%。可以加大减速比（代价是变慢），或换扭矩更大的电机（代价是变重）。");
    if (r.hours < 1.5) return out(rows, "warn", "续航只有 " + r.hours.toFixed(1) + " 小时。电池再加就更重，于是人更累、耗电更多。野外用的外骨骼因此倾向于“少助力、长续航”，甚至用弹簧储能的无动力方案。");
    return out(rows, "ok", "净省力 " + (r.saving * 100).toFixed(0) + "%。注意它不是“分担多少就省多少”：电机只能替代肌肉做功的那一部分，而外骨骼自己的重量始终要算进去。目前实验室里最好的结果，是让负重行走的代谢消耗下降 10% 到 25%。"); } });

LABS.push({ id: "humanoid", name: "人形机器人：被推一把", field: "整机设计", animated: true,
  about: "机器人站着，从背后被推了一下。它有两种办法不倒：靠脚踝发力，把压在地上的力的中心挪到脚尖，把自己“撑”回来；撑不住时就向前跨一步，把脚放到身体要倒去的那个点。人也是这样做的。",
  laws: ["零力矩点（ZMP）判据", "行走的倒立摆模型与弗劳德数", "PID 控制", "动量定理（冲量定理）"],
  params: [["L", "重心离地的高度", 0.3, 1.3, 0.01, 0.9, "m"], ["m", "机器人质量", 10, 150, 1, 60, "kg"], ["foot", "脚长", 0.08, 0.45, 0.01, 0.24, "m"], ["push", "被推的那一下（冲量）", 0, 250, 1, 15, "N·s"], ["step", "应对方式", ["只靠脚踝", "脚踝撑不住就跨步"], 0]],
  scenes: [["轻轻一推：脚踝就够", { L: 0.9, m: 60, foot: 0.24, push: 15, step: 0 }], ["推得重一些：只靠脚踝会倒", { L: 0.9, m: 60, foot: 0.24, push: 40, step: 0 }], ["同样的推力，允许跨步", { L: 0.9, m: 60, foot: 0.24, push: 40, step: 1 }], ["猛推：跨步也救不回来", { L: 0.9, m: 60, foot: 0.24, push: 230, step: 1 }], ["大脚板", { L: 0.9, m: 60, foot: 0.45, push: 40, step: 0 }], ["矮而重的机器人", { L: 0.45, m: 120, foot: 0.24, push: 60, step: 0 }]],
  tasks: [["只靠脚踝，站稳一次 30 N·s 以上的推", p => { const r = LABMATH.pushed(p.L, p.m, p.foot, p.push, 0); return p.step === 0 && p.push >= 30 && !r.fell; }], ["找一个“只靠脚踝会倒、跨步就能站住”的推力", p => p.step === 1 && !LABMATH.pushed(p.L, p.m, p.foot, p.push, 1).fell && LABMATH.pushed(p.L, p.m, p.foot, p.push, 0).fell], ["把会跨步的机器人也推倒", p => p.step === 1 && LABMATH.pushed(p.L, p.m, p.foot, p.push, 1).fell]],
  draw(c, W, H, p, t, K) { const r = memo(p, [p.L, p.m, p.foot, p.push, p.step].join(), () => LABMATH.pushed(p.L, p.m, p.foot, p.push, p.step)), n = r.trace.length, dur = n * 0.02 + 1.2, i = Math.min(n - 1, Math.floor((t % dur) / 0.02)), [x, base] = r.trace[i], s = Math.min((H - 70) / 1.5, W / 3.2), gy = H - 34, ox = W * 0.3;
    seg(c, 8, gy, W - 8, gy, K.muted, 1.5); const bx = ox + base * s, hx = ox + x * s, dx = (x - base), hy = gy - Math.sqrt(Math.max(0.01, p.L * p.L - dx * dx)) * s, down = r.fell && i >= n - 1;
    box(c, bx - p.foot * s / 2, gy - 8, p.foot * s, 8, 3, K.ink); seg(c, bx, gy - 8, hx, hy, down ? K.bad : K.accent, 7); dot(c, hx, hy, 15, down ? K.bad : K.accent); seg(c, hx, hy, hx + (hx - bx) * 0.15, hy - 0.45 * p.L * s * 0.6, down ? K.bad : K.accent, 9);
    if (i < 12 && p.push > 0) arrow(c, K.hot, hx - 70, hy, hx - 18, hy, 4); const cpx = ox + (base + (i === 0 ? r.cp0 : 0)) * s; if (i < 25) { dot(c, ox + r.cp0 * s, gy + 10, 4, K.hot); txt(c, "身体要倒向的落点", ox + r.cp0 * s + 8, gy + 22, K.hot, "left", 11); }
    const rows = [["被推后的速度", r.v0.toFixed(2) + " m/s"], ["要站住，脚得踩到前方", (r.cp0 * 100).toFixed(0) + " cm 处"], ["只靠脚踝能承受的最大推力", r.limit.toFixed(0) + " N·s"], ["结果", r.fell ? "倒了" : r.steps ? "跨了 " + r.steps + " 步后站住" : "原地站稳"]];
    if (r.fell) return out(rows, "bad", p.step ? "跨步也没救回来：要踩到的落点在 " + (r.cp0 * 100).toFixed(0) + " 厘米之外，超过了腿一步能迈到的范围（约为腿长的 0.6 倍），连跨几步也追不上。真实的机器人这时会转入“安全摔倒”：收拢四肢、保护头部和电池。" : "倒了：身体要倒向的落点已经超出了脚掌（脚尖在前方 " + (p.foot * 50).toFixed(0) + " 厘米处），脚踝再怎么发力，压力中心最多只能挪到脚尖，撑不回来。这时唯一的办法是跨步，把脚放到那个落点上。");
    return out(rows, "ok", r.steps ? "它向前跨了 " + r.steps + " 步，把脚踩在了身体要倒去的位置附近，站住了。这个“落点”（捕获点）= 重心位置 + 速度 × √(重心高度 ÷ g)，是双足机器人平衡控制的核心概念。" : "原地站稳：落点还在脚掌范围内，脚踝把压力中心挪到落点前面一点，就把身体推了回来。脚越长、重心越低，只靠脚踝能承受的推力越大。"); } });

LABS.push({ id: "printer", name: "调一台 3D 打印机", field: "整机设计",
  about: "熔融沉积打印机把塑料丝熔化，一层一层挤出来。喷嘴粗细、层高、速度、温度、材料必须互相配得上，配不上就会堵头、欠料、翘边、塌掉。这里把最常见的几种失败都算给你看。",
  laws: ["热膨胀", "傅里叶导热定律", "质量守恒定律", "比热容公式"],
  params: [["noz", "喷嘴直径", ["0.2 mm", "0.4 mm", "0.6 mm", "0.8 mm"], 1], ["layer", "层高", 0.04, 0.7, 0.01, 0.2, "mm"], ["speed", "打印速度", 10, 500, 5, 80, "mm/s"], ["temp", "喷嘴温度", 160, 300, 1, 210, "°C"], ["mat", "材料", ["PLA（最容易）", "PETG", "ABS", "TPU（软胶）"], 0], ["bed", "热床温度", 0, 120, 1, 60, "°C"], ["hang", "模型上最斜的悬空角度", 0, 85, 1, 30, "度"], ["vol", "零件的体积", 1, 500, 1, 30, "cm³"]],
  scenes: [["标准的 PLA 设置", { noz: 1, layer: 0.2, speed: 80, temp: 210, mat: 0, bed: 60, hang: 30, vol: 30 }], ["求快：速度拉满", { noz: 1, layer: 0.28, speed: 400, temp: 210, mat: 0, bed: 60, hang: 30, vol: 30 }], ["层高太厚", { noz: 1, layer: 0.4, speed: 60, temp: 210, mat: 0, bed: 60, hang: 30, vol: 30 }], ["温度太低", { noz: 1, layer: 0.2, speed: 80, temp: 175, mat: 0, bed: 60, hang: 30, vol: 30 }], ["ABS 用了 PLA 的参数", { noz: 1, layer: 0.2, speed: 80, temp: 210, mat: 2, bed: 60, hang: 30, vol: 30 }], ["软胶打太快", { noz: 1, layer: 0.2, speed: 100, temp: 220, mat: 3, bed: 50, hang: 30, vol: 30 }], ["大悬空不加支撑", { noz: 1, layer: 0.2, speed: 80, temp: 210, mat: 0, bed: 60, hang: 70, vol: 30 }], ["粗喷嘴打大件", { noz: 3, layer: 0.5, speed: 60, temp: 220, mat: 0, bed: 60, hang: 30, vol: 400 }]],
  tasks: [["用 PLA 在 1 小时内打完 30 立方厘米的零件，不出任何问题", p => { const L = LABS.find(l => l.id === "printer"); return p.mat === 0 && p.vol >= 30 && L.check(p).level === "ok" && L.calc(p).hours <= 1; }], ["配出一组能正常打 ABS 的参数", p => p.mat === 2 && LABS.find(l => l.id === "printer").check(p).level === "ok"], ["制造一次“欠挤出”（塑料来不及熔化）", p => { const r = LABS.find(l => l.id === "printer").calc(p); return r.flow > r.limit; }]],
  calc(p) { return LABMATH.printer(p.noz, p.layer, p.speed, p.temp, p.mat, p.vol); },
  check(p) { const r = this.calc(p), M = LABMATH.PRINT_MAT[p.mat], name = M[0];
    if (p.layer > 0.8 * r.d) return { level: "bad", text: "层高超过了喷嘴直径的 80%：挤出来的料是圆的，压不扁，上下两层只有一条线接触，粘不牢，零件一掰就分层。层高一般取喷嘴直径的 25% 到 75%。" };
    if (p.temp < M[1]) return { level: "bad", text: "喷嘴温度太低：" + name + " 要 " + M[1] + " 到 " + M[2] + " 度才能充分熔化。现在料是半熔的，挤出阻力大，会打滑、堵头，层与层之间也熔不到一起。" };
    if (r.flow > r.limit) return { level: "bad", text: "欠挤出：这组设置要求每秒熔化 " + r.flow.toFixed(1) + " 立方毫米的塑料，而这个喷嘴的加热块最多熔得了约 " + r.limit.toFixed(1) + "。料来不及熔透，实际挤出的比该挤的少，表面出现缺口和细线，强度大降。要降速、降层高，或换大喷嘴。" };
    if (p.mat === 2 && p.bed < M[3]) return { level: "bad", text: "会翘边：ABS 冷却时收缩很大，热床只有 " + p.bed + " 度，底层先冷先缩，四角被拉离热床。ABS 需要 " + M[3] + " 到 " + M[4] + " 度的热床，最好再罩上保温罩，避免穿堂风。" };
    if (p.bed < M[3] - 15) return { level: "warn", text: "热床偏冷：第一层粘不牢，打到一半零件可能被喷嘴带走。" + name + " 的热床建议 " + M[3] + " 到 " + M[4] + " 度。" };
    if (p.hang > 60) return { level: "bad", text: "悬空 " + p.hang + " 度：新挤出的料下面没有东西托着，会下垂、卷曲，甚至整段塌掉。超过约 45 度就该在切片软件里加支撑，或者把模型换个方向摆。" };
    if (p.speed > M[5]) return { level: "warn", text: name + " 不适合打这么快（建议不超过 " + M[5] + " mm/s）：" + (p.mat === 3 ? "软胶像面条一样，推快了会在挤出机里打弯、缠住。" : "冷却跟不上，转角会鼓包、拉丝。") };
    if (p.temp > M[2]) return { level: "warn", text: "喷嘴温度偏高：料太稀，会拉丝、流挂，停留久了还会碳化变色。" + name + " 的上限约 " + M[2] + " 度。" };
    if (p.hang > 45) return { level: "warn", text: "悬空超过 45 度，下表面会比较粗糙，最好加支撑。" };
    if (p.layer < 0.25 * r.d) return { level: "warn", text: "层高很薄：表面会非常细腻，但打印时间成倍增加，而且流量太小，挤出不稳定。" };
    return { level: "ok", text: "这组参数配得上。层越薄表面越细但越慢；喷嘴越粗越快但细节越差。打印时间基本由“体积 ÷ 体积流量”决定，所以想快就得提高流量，而流量受加热能力限制。" }; },
  draw(c, W, H, p, t, K) { const r = this.calc(p), chk = this.check(p), d = r.d, sc = Math.min(60, (W * 0.5) / (1.2 * d * 6)), lw = 1.2 * d * sc, lh = p.layer * sc, x0 = W * 0.08, base = H - 40, n = Math.min(9, Math.floor((H - 80) / Math.max(lh, 3))), shift = Math.tan(LABMATH.rad(Math.min(p.hang, 80))) * lh;
    seg(c, 8, base, W * 0.62, base, K.muted, 2); for (let i = 0; i < n; i++) for (let j = 0; j < 4; j++) { const x = x0 + j * lw + i * shift, y = base - (i + 1) * lh, sag = p.hang > 60 && j === 3 ? i * 1.5 : 0; if (x + lw > W * 0.62) continue; box(c, x + 1, y + sag, lw - 2, Math.max(2, lh - 1), Math.min(lh / 2, lw / 2), chk.level === "bad" ? K.bad : j === 3 ? K.hot : K.accent); }
    txt(c, "剖面：每一条是挤出的一道料", x0, 18, K.muted, "left", 12); c.save(); c.translate(W * 0.6, 20); bars(c, K, W * 0.4, 120, [["要求的流量", r.flow, r.limit, r.flow > r.limit ? K.bad : K.accent]], "mm³/s"); c.restore(); txt(c, "虚线：加热块熔得了的上限", W * 0.62, 96, K.muted, "left", 11);
    const rows = [["每秒要熔化的塑料", r.flow.toFixed(1) + " mm³（上限 " + r.limit.toFixed(1) + "）"], ["打印时间", r.hours >= 1 ? r.hours.toFixed(1) + " 小时" : (r.hours * 60).toFixed(0) + " 分钟"], ["线宽 ／ 层高", (1.2 * d).toFixed(2) + " ／ " + p.layer + " mm"], ["一共多少层（按 50 mm 高）", String(Math.round(50 / p.layer))]];
    return out(rows, chk.level, chk.text); } });

LABS.push({ id: "solarsys", name: "设计一套离网太阳能系统", field: "整机设计",
  about: "不接电网，全靠屋顶的太阳能板和一组电池供一户人家用电。程序按小时模拟一整周，中间可以安排几个连续的阴天。板子、电池、逆变器哪一样配小了，都会在某个时刻停电。",
  laws: ["光伏发电量估算", "电池的基本计算", "焦耳定律与电功率", "太阳常数"],
  params: [["pv", "太阳能板", 0.5, 30, 0.1, 6, "kW"], ["bat", "电池", 0, 100, 0.5, 20, "kWh"], ["load", "每天用电", 2, 80, 0.5, 12, "度"], ["psh", "晴天的峰值日照", 2, 7, 0.1, 4.5, "小时"], ["cloudy", "中间连续阴天", 0, 5, 1, 0, "天"], ["inv", "逆变器功率", 1, 20, 0.5, 5, "kW"], ["peak", "同时开的电器最大功率", 0.5, 20, 0.1, 3.5, "kW"]],
  scenes: [["普通家庭，一周晴天", { pv: 6, bat: 20, load: 12, psh: 4.5, cloudy: 0, inv: 5, peak: 3.5 }], ["中间一个阴天", { pv: 6, bat: 20, load: 12, psh: 4.5, cloudy: 1, inv: 5, peak: 3.5 }], ["电池配小了", { pv: 6, bat: 8, load: 12, psh: 4.5, cloudy: 1, inv: 5, peak: 3.5 }], ["没有电池", { pv: 6, bat: 0, load: 12, psh: 4.5, cloudy: 0, inv: 5, peak: 3.5 }], ["连阴三天", { pv: 6, bat: 20, load: 12, psh: 4.5, cloudy: 3, inv: 5, peak: 3.5 }], ["板子装多了", { pv: 15, bat: 12, load: 12, psh: 4.5, cloudy: 0, inv: 5, peak: 3.5 }], ["同时开空调和电磁炉", { pv: 6, bat: 20, load: 12, psh: 4.5, cloudy: 0, inv: 3, peak: 6 }], ["日照差的地方", { pv: 6, bat: 20, load: 12, psh: 2.5, cloudy: 1, inv: 5, peak: 3.5 }]],
  tasks: [["每天用 12 度电、连阴 3 天也不停电", p => { const r = LABS.find(l => l.id === "solarsys").calc(p); return p.load >= 12 && p.cloudy >= 3 && r.dark === 0 && p.peak <= p.inv && p.psh <= 4.5; }], ["每天 12 度电、中间一个阴天：用不超过 6 kW 的板子和 20 度的电池做到全周不停电", p => { const r = LABS.find(l => l.id === "solarsys").calc(p); return p.load >= 12 && p.cloudy >= 1 && p.pv <= 6 && p.bat <= 20 && r.dark === 0 && p.psh <= 4.5 && p.peak <= p.inv; }], ["让逆变器过载", p => p.peak > p.inv]],
  calc(p) { return memo(p, [p.pv, p.bat, p.load, p.psh, p.cloudy].join(), () => LABMATH.solarWeek(p.pv, p.bat, p.load, p.psh, p.cloudy)); },
  draw(c, W, H, p, t, K) { const r = this.calc(p), top = Math.max(...r.hours.map(q => Math.max(q[0], q[1])), 0.1) * 1.15, g = plot(c, K, W, H, { x: [0, 7], y: [0, top], xl: "第几天", yl: "功率 (kW)" });
    g.path(r.hours.map((q, i) => [i / 24, q[0]]), "#f0a020", 2); g.path(r.hours.map((q, i) => [i / 24, q[1]]), K.blue, 2); g.path(r.hours.map((q, i) => [i / 24, q[2] * top]), K.accent, 2.5); txt(c, "橙：发电　蓝：用电　绿：电池电量（顶端为满）", g.ox + 6, g.top + 28, K.muted, "left", 11);
    const rows = [["一周里停电", r.dark + " 小时"], ["用电由自己满足", (r.self * 100).toFixed(0) + "%"], ["发了却没处用的电", (r.wasted / Math.max(r.made, 1e-9) * 100).toFixed(0) + "%"], ["电池最低剩", (r.minSoc * 100).toFixed(0) + "%"], ["一周发电 ／ 用电", r.made.toFixed(0) + " ／ " + (p.load * 7).toFixed(0) + " 度"]];
    if (p.peak > p.inv) return out(rows, "bad", "逆变器过载：同时开的电器要 " + p.peak + " 千瓦，逆变器只能给 " + p.inv + " 千瓦，会直接跳闸断电，哪怕电池是满的。逆变器要按“同时用电的最大功率”选，电机类电器（空调、水泵、冰箱）启动瞬间还要三到五倍的电流。");
    if (p.bat === 0) return out(rows, "bad", "没有电池：太阳一下山就没电，一周停了 " + r.dark + " 小时；中午发的电又大半用不掉。太阳能发电和家里用电的时间恰好错开（中午发得多，晚上用得多），所以离网系统必须有储能。");
    if (r.dark > 0) return out(rows, "bad", "一周里停电 " + r.dark + " 小时，缺 " + r.unmet.toFixed(1) + " 度电。" + (r.made < p.load * 7 ? "总发电量本身就不够用，要加板子。" : "总发电量是够的，但阴天或夜里电池接不上，要加大电池，或者把洗衣、烧水这类用电挪到中午。"));
    if (r.wasted / Math.max(r.made, 1e-9) > 0.4) return out(rows, "warn", "有 " + (r.wasted / r.made * 100).toFixed(0) + "% 的电发出来没处用：电池早早充满了，板子只能空晒。板子装得过多而电池偏小。可以减少板子、加大电池，或者并网把多余的电卖掉。");
    return out(rows, "ok", "这一周没有停电。设计离网系统要按最差的情况算：冬天日照最短、连续阴天最多的那几天。为了那几天而配的容量，其余时间大多是闲置的，这是离网系统比并网贵得多的原因。"); } });

LABS.push({ id: "chip", name: "设计一颗芯片", field: "整机设计",
  about: "选工艺、定面积、定频率和电压，看这颗芯片有多少晶体管、耗多少电、散不散得掉热、一片晶圆能切出多少颗好的、每颗多少钱。芯片设计就是在性能、功耗、面积和成本之间反复取舍。",
  laws: ["芯片的良率", "CMOS 的动态功耗", "登纳德缩放", "摩尔定律", "散热与热阻", "光刻的分辨率"],
  params: [["node", "制造工艺", ["28 nm", "7 nm", "5 nm", "3 nm", "2 nm"], 2], ["area", "芯片面积", 5, 850, 1, 100, "mm²", [5, 850]], ["ghz", "时钟频率", 0.5, 7, 0.1, 3, "GHz"], ["vdd", "工作电压", 0.45, 1.4, 0.01, 0.7, "V", [0.35, 1.6]], ["act", "每个周期在翻转的晶体管", 0.2, 15, 0.1, 0.6, "%"], ["cool", "散热条件", ["手机：没有风扇（约 5 W）", "笔记本（约 45 W）", "台式机风冷（约 150 W）", "水冷（约 300 W）", "数据中心液冷（约 700 W）"], 0], ["D", "缺陷密度", 0.03, 1, 0.01, 0.1, "个/cm²"]],
  scenes: [["手机芯片", { node: 2, area: 100, ghz: 3, vdd: 0.7, act: 0.6, cool: 0, D: 0.1 }], ["手机芯片全速运行：过热", { node: 2, area: 100, ghz: 3.4, vdd: 0.8, act: 2, cool: 0, D: 0.1 }], ["台式机处理器", { node: 1, area: 250, ghz: 5.2, vdd: 1.25, act: 1.8, cool: 2, D: 0.1 }], ["人工智能加速器：巨大的芯片", { node: 2, area: 810, ghz: 2, vdd: 0.8, act: 6, cool: 4, D: 0.1 }], ["老工艺做大芯片", { node: 0, area: 400, ghz: 3, vdd: 1, act: 3, cool: 2, D: 0.1 }], ["电压太低，频率跑不上去", { node: 2, area: 100, ghz: 4.5, vdd: 0.55, act: 1, cool: 0, D: 0.1 }], ["新工艺刚投产：缺陷多", { node: 4, area: 600, ghz: 3, vdd: 0.7, act: 3, cool: 3, D: 0.8 }]],
  tasks: [["做一颗能放进手机的芯片：晶体管不少于 100 亿个，功耗不超过 5 瓦，频率跑得到", p => { const r = LABS.find(l => l.id === "chip").calc(p); return r.tr >= 1e10 && r.P <= 5 && p.ghz <= r.fmax && p.ghz >= 2; }], ["把良率做到 90% 以上，同时晶体管不少于 50 亿个", p => { const r = LABS.find(l => l.id === "chip").calc(p); return r.Y >= 0.9 && r.tr >= 5e9; }], ["做一只“电炉”：每平方厘米发热超过 150 瓦", p => LABS.find(l => l.id === "chip").calc(p).density > 150]],
  calc(p) { return LABMATH.chip(p.node, p.area, p.ghz, p.vdd, p.act / 100, p.D); },
  draw(c, W, H, p, t, K) { const r = this.calc(p), lim = LABMATH.CHIP_COOL[p.cool], R = Math.min(W * 0.22, H / 2 - 16), cx = W * 0.26, cy = H / 2, side = Math.sqrt(p.area) / 150 * R, rnd = LABMATH.rng(11); c.strokeStyle = K.muted; c.lineWidth = 1.5; c.beginPath(); c.arc(cx, cy, R, 0, 7); c.stroke();
    for (let x = -R; x < R; x += side) for (let y = -R; y < R; y += side) { if (Math.hypot(x, y) > R || Math.hypot(x + side, y) > R || Math.hypot(x, y + side) > R || Math.hypot(x + side, y + side) > R) continue; const good = rnd() < r.Y; if (side > 2.2) box(c, cx + x + 0.5, cy + y + 0.5, side - 1, side - 1, 1, good ? K.accent : K.bad); }
    txt(c, "一片 300 mm 晶圆：绿色是好的，红色有缺陷", 10, H - 8, K.muted, "left", 11); c.save(); c.translate(W * 0.5, 0); bars(c, K, W * 0.5, H * 0.75, [["功耗", r.P, lim, r.P > lim ? K.bad : K.accent], ["想跑的频率", p.ghz, r.fmax, p.ghz > r.fmax ? K.bad : K.blue], ["每平方厘米发热", r.density, 150, r.density > 150 ? K.bad : K.hot]], ""); c.restore(); txt(c, "虚线：散热能力、这个电压下的最高频率、发热密度的极限", W * 0.5 + 8, H * 0.78, K.muted, "left", 11);
    const yi = n => n >= 1e8 ? (n / 1e8).toFixed(n >= 1e10 ? 0 : 1) + " 亿" : (n / 1e4).toFixed(0) + " 万", rows = [["晶体管", yi(r.tr) + " 个"], ["功耗（其中漏电 " + r.leak.toFixed(1) + " W）", r.P.toFixed(1) + " W"], ["这个电压下最高能跑", r.fmax.toFixed(1) + " GHz"], ["良率 ／ 每片晶圆的好芯片", (r.Y * 100).toFixed(0) + "% ／ " + r.good.toFixed(0) + " 颗"], ["每颗的制造成本", isFinite(r.cost) ? "约 " + r.cost.toFixed(0) + " 美元" : "一颗也做不出来"]];
    if (p.ghz > r.fmax) return out(rows, "bad", "跑不到 " + p.ghz + " GHz：电压只有 " + p.vdd + " 伏，晶体管开关不够快，一个时钟周期内信号走不完最长的那条路径，算出来的结果是错的（时序违例）。要么加电压，要么降频率，要么把这条路径切成更多级流水线。");
    if (r.density > 150) return out(rows, "bad", "发热密度 " + r.density.toFixed(0) + " 瓦每平方厘米，是电热板的十几倍，已经到了核反应堆堆芯的量级，任何常规散热都带不走，芯片会在几秒内烧毁。这就是“功耗墙”：2005 年前后处理器的主频停止上涨、转向多核，原因正在于此。");
    if (r.P > lim) return out(rows, "bad", "散不掉：芯片发热 " + r.P.toFixed(0) + " 瓦，这种散热条件只带得走约 " + lim + " 瓦。它会热到自动降频，实际跑不到设计的性能。功耗与电压的平方成正比，所以降一点电压最管用；其次是降频率、减少同时工作的部分。");
    if (r.Y < 0.3) return out(rows, "warn", "良率只有 " + (r.Y * 100).toFixed(0) + "%：芯片越大，上面落到一个致命缺陷的概率越高，良率随面积按指数下降。一片晶圆上大多数芯片是废的，成本飞涨。办法是把大芯片拆成几块小的再封装到一起（芯粒），或者等工艺成熟、缺陷密度降下来。");
    return out(rows, "ok", "这颗芯片造得出来、跑得起来、也散得了热。动态功耗 = 翻转比例 × 电容 × 电压² × 频率，所以同样的工艺，手机芯片靠低电压和“大部分电路在休息”把功耗压到几瓦，服务器芯片则靠液冷去换性能。"); } });

LABS.push({ id: "charge", name: "给锂电池充电", field: "整机设计",
  about: "充电不是把电“灌”进去那么简单。先用恒定的电流充，电压升到上限后改成恒定电压、电流自己慢慢变小。充得太快、太满、太冷、太热，都会伤电池，严重时会起火。这里可以看到快充为什么“前快后慢”。",
  laws: ["充电功率与充电时间", "电池寿命与温度", "电池的热失控", "库仑效率", "电池的基本计算", "阿伦尼乌斯方程"],
  params: [["cap", "电池容量", 1, 300, 0.5, 5, "Ah"], ["C", "充电倍率", 0.1, 6, 0.05, 1, "C"], ["temp", "电池温度", -20, 60, 1, 25, "°C"], ["vmax", "充到多少伏为止", 3.9, 4.5, 0.01, 4.2, "V", [3.6, 4.6]], ["soc", "开始时的电量", 0, 90, 1, 10, "%"]],
  scenes: [["标准充电", { C: 1, temp: 25, vmax: 4.2, soc: 10 }], ["过夜慢充", { C: 0.3, temp: 25, vmax: 4.2, soc: 10 }], ["快充", { C: 3, temp: 30, vmax: 4.2, soc: 10 }], ["冬天在室外快充", { C: 1.5, temp: -10, vmax: 4.2, soc: 10 }], ["只充到八成的养护模式", { C: 0.7, temp: 25, vmax: 4.05, soc: 10 }], ["想多充一点：调高截止电压", { C: 1, temp: 25, vmax: 4.4, soc: 10 }], ["夏天暴晒的车里充电", { C: 1, temp: 50, vmax: 4.2, soc: 10 }]],
  tasks: [["30 分钟内从 10% 充到 80%，并且不触发任何警告", p => { const L = LABS.find(l => l.id === "charge"), r = L.calc(p); return p.soc <= 10 && r.t80 <= 30 && L.check(p, r)[0] === "ok"; }], ["把估计的循环寿命做到 2000 次以上", p => LABS.find(l => l.id === "charge").calc(p).cycles >= 2000], ["在零度以下制造一次“析锂”", p => p.temp < 0 && p.C > 0.2]],
  calc(p) { return LABMATH.charge(p.cap, p.C, p.temp, p.vmax, p.soc); },
  check(p, r) { if (p.vmax > 4.25) return ["bad", "过充：截止电压 " + p.vmax + " 伏超过了这类电芯的上限 4.2 伏。容量只多出几个百分点，代价是正极结构被破坏、电解液分解产气，寿命成倍缩短；再高就会鼓包、热失控起火。保护电路的第一件事就是防止这个。"];
    if (p.temp < 0 && p.C > 0.2) return ["bad", "析锂：零度以下锂离子嵌进负极的速度很慢，充得稍快，锂就直接以金属的形式镀在负极表面，长成针状的枝晶。它不可逆地吃掉容量，还可能刺穿隔膜造成内部短路。所以电动车冬天要先把电池加热到零度以上才允许快充。"];
    if (p.temp < 10 && p.C > 0.7) return ["warn", "电池偏冷又充得快，有析锂的风险。10 度以下应把倍率降到 0.5 以内，或先预热。"];
    if (p.temp > 45) return ["warn", "温度偏高：高温会加速电解液分解，电池寿命大约每高 10 度减半；再叠加快充的发热，有可能越过热失控的起点。超过 45 度一般会限制或停止充电。"];
    if (p.C > 3) return ["warn", "倍率超过 3：只有专门设计的快充电芯（更薄的电极、更好的导热）才承受得了，普通电芯这样充会严重发热、析锂，寿命只剩几百次。"];
    if (r.heat / (p.cap * 3.7) > 0.25) return ["warn", "发热较大（" + r.heat.toFixed(1) + " 瓦），需要主动散热，否则充着充着温度就上去了。"];
    return ["ok", p.vmax < 4.15 ? "截止电压调低到 " + p.vmax + " 伏：容量少了约 " + ((1 - r.capFactor) * 100).toFixed(0) + "%，换来的是寿命成倍延长。手机和电动车的“充到 80%”养护模式就是这个原理。" : "前半段电流恒定，电量直线上升；到约 " + r.cv.toFixed(0) + "% 时电压顶到上限，转为恒压，电流越来越小，所以最后那一截特别慢。倍率越高，转入恒压越早，这就是快充“前快后慢”的原因。"]; },
  draw(c, W, H, p, t, K) { const r = this.calc(p), g = plot(c, K, W, H, { x: [0, Math.max(r.t100, 1)], y: [0, 105], xl: "时间 (分钟)", yl: "电量 (%)　／　电流（相对值）" }); g.path(r.pts.map(q => [q[0], q[1]]), K.accent); g.path(r.pts.map(q => [q[0], q[2] / Math.max(p.C, 1e-9) * 100]), K.hot, 2); g.hline(80, K.muted, "80%"); if (r.t80 > 0) g.vline(r.t80, K.muted);
    txt(c, "绿：电量　橙：充电电流", g.ox + 6, g.top + 28, K.muted, "left", 11); const mm = v => v >= 120 ? (v / 60).toFixed(1) + " 小时" : v.toFixed(0) + " 分钟", chk = this.check(p, r);
    return out([["充到 80%", mm(r.t80)], ["充满", mm(r.t100)], ["最大充电功率 ／ 电流", r.peakW.toFixed(1) + " W ／ " + (p.C * p.cap).toFixed(1) + " A"], ["电池自己的发热", r.heat.toFixed(2) + " W"], ["估计的循环寿命", r.cycles.toFixed(0) + " 次"]], chk[0], chk[1]); } });

LABS.push({ id: "llm", name: "部署一个大模型", field: "整机设计",
  about: "把一个语言模型装进显卡里跑起来。能不能装下，看“参数量 × 每个参数占几位”；除此之外，每个用户正在处理的上下文还要另占一份显存。速度则取决于显卡每秒能读多少数据，因为每生成一个词都要把全部权重读一遍。",
  laws: ["量化", "词元（token）", "自注意力的计算量", "推理的缓存", "注意力机制"],
  params: [["B", "模型的参数量", 0.5, 200, 0.5, 7, "十亿", [0.5, 2000]], ["bits", "每个参数用几位存", ["16 位（原始精度）", "8 位", "4 位"], 2], ["vram", "显存", 4, 640, 1, 24, "GB"], ["ctx", "上下文长度", 1, 1000, 1, 8, "千词元"], ["users", "同时使用的人数", 1, 200, 1, 1, "人"], ["bw", "显存带宽", 50, 4000, 10, 1000, "GB/s"], ["doc", "要一次读完的文档", 1, 2000, 1, 6, "千词元"]],
  scenes: [["家用显卡跑小模型", { B: 7, bits: 2, vram: 24, ctx: 8, users: 1, bw: 1000, doc: 6 }], ["不量化：装不下", { B: 70, bits: 0, vram: 24, ctx: 8, users: 1, bw: 1000, doc: 6 }], ["同一个模型量化到 4 位", { B: 70, bits: 2, vram: 48, ctx: 8, users: 1, bw: 1000, doc: 6 }], ["文档比上下文长", { B: 7, bits: 2, vram: 24, ctx: 8, users: 1, bw: 1000, doc: 60 }], ["长上下文吃掉显存", { B: 7, bits: 2, vram: 24, ctx: 400, users: 1, bw: 1000, doc: 300 }], ["很多人同时用", { B: 7, bits: 2, vram: 24, ctx: 8, users: 60, bw: 1000, doc: 6 }], ["数据中心的大模型", { B: 400, bits: 2, vram: 640, ctx: 32, users: 8, bw: 4000, doc: 20 }]],
  tasks: [["把 700 亿参数的模型装进 48 GB 显存，每秒生成 10 个词元以上", p => { const r = LABS.find(l => l.id === "llm").calc(p); return p.B >= 70 && p.vram <= 48 && r.fits && r.tok >= 10 && p.doc <= p.ctx; }], ["让 20 个人同时用 70 亿参数的模型，每人每秒 20 个词元以上，显存不超过 24 GB", p => { const r = LABS.find(l => l.id === "llm").calc(p); return p.B >= 7 && p.users >= 20 && p.vram <= 24 && r.fits && r.tok >= 20; }], ["制造一次“文档比上下文长”", p => p.doc > p.ctx]],
  calc(p) { return LABMATH.llm(p.B, [16, 8, 4][p.bits], p.vram, p.ctx, p.users, p.bw); },
  draw(c, W, H, p, t, K) { const r = this.calc(p), x0 = 40, bw = W - 80, y = H * 0.3, max = Math.max(r.total, p.vram) * 1.05, X = v => x0 + v / max * bw; txt(c, "显存里装了什么", x0, y - 14, K.muted, "left", 12); box(c, x0, y, bw, 40, 8, K.soft);
    let x = 0; for (const [v, col, name] of [[r.w, K.accent, "模型权重"], [r.kv, K.hot, "上下文缓存"], [1, K.muted, ""]]) { box(c, X(x), y, Math.max(1, X(x + v) - X(x)), 40, 4, col); if (X(x + v) - X(x) > 70) txt(c, name + " " + num(v) + " GB", (X(x) + X(x + v)) / 2, y + 25, "#fff", "center", 12); x += v; }
    seg(c, X(p.vram), y - 10, X(p.vram), y + 54, r.fits ? K.ink : K.bad, 2.5, [5, 4]); txt(c, "显存 " + p.vram + " GB", X(p.vram), y + 70, r.fits ? K.ink : K.bad, X(p.vram) > W - 90 ? "right" : "center", 12);
    const y2 = H * 0.72; txt(c, "文档与上下文", x0, y2 - 14, K.muted, "left", 12); const m2 = Math.max(p.doc, p.ctx) * 1.05; box(c, x0, y2, bw * p.ctx / m2, 16, 4, K.blue); box(c, x0, y2 + 20, bw * p.doc / m2, 16, 4, p.doc > p.ctx ? K.bad : K.accent); txt(c, "上下文 " + p.ctx + "k", x0 + bw * p.ctx / m2 + 6, y2 + 13, K.blue, "left", 11); txt(c, "文档 " + p.doc + "k", x0 + bw * p.doc / m2 + 6, y2 + 33, K.ink, "left", 11);
    const rows = [["模型权重", num(r.w) + " GB"], ["上下文缓存（" + p.users + " 人）", num(r.kv) + " GB"], ["一共要 ／ 显存", num(r.total) + " ／ " + p.vram + " GB"], ["每人的生成速度", num(r.tok) + " 词元/秒"], ["每生成一百万词元的电费", "约 " + r.yuan.toFixed(2) + " 元"]];
    if (!r.fits) return out(rows, "bad", "装不下：需要 " + num(r.total) + " GB，显存只有 " + p.vram + " GB。" + (r.w > p.vram ? "光是模型权重就放不进去。把每个参数从 16 位量化到 4 位，体积只剩四分之一，回答质量只有轻微下降，这是在自己电脑上跑大模型的标准做法。" : "权重放得下，是上下文缓存把显存撑爆了：每个用户、每个词元都要存一份中间结果。缩短上下文或减少同时使用的人数。"));
    if (p.doc > p.ctx) return out(rows, "bad", "文档比上下文长：模型一次最多只能看 " + p.ctx + " 千个词元，文档有 " + p.doc + " 千个，超出的部分根本没有进到模型里。它不会告诉你“我没看完”，而是照样自信地回答，于是漏掉或编造内容。办法是加大上下文、把文档分段总结，或者先检索出相关的段落再交给它。");
    if (r.tok < 5) return out(rows, "warn", "每秒只有 " + num(r.tok) + " 个词元，比人读得还慢，用起来像在等打字机。每生成一个词元都要把 " + num(r.w) + " GB 的权重读一遍，速度的上限就是“显存带宽 ÷ 权重大小”。换小一点的模型、量化得更狠，或换带宽更高的显卡。");
    if (r.kv > r.w) return out(rows, "warn", "上下文缓存占的显存已经超过模型本身。长上下文和多用户的代价主要在这里，而不在模型大小。");
    return out(rows, "ok", "能装下、也够快。同一块显卡上，模型越大越聪明但越慢；多人同时用时，每个人的速度会下降，但总的产出更高，所以服务商都是把很多请求拼在一起算。"); } });
