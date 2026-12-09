/* Loads the lab's JavaScript the way the page does (all lab*.js joined in name order) and exercises it.
   Usage: node lab_harness.js <fanyi dir> math|sweep */
const fs = require("fs"), path = require("path");
const dir = process.argv[2], mode = process.argv[3];
const src = fs.readdirSync(dir).filter(f => /^lab.*\.js$/.test(f)).sort().map(f => fs.readFileSync(path.join(dir, f), "utf8")).join("\n");
const mod = { exports: {} };
new Function("module", src + "\nmodule.exports.labRange = labRange; module.exports.labSnap = labSnap; module.exports.LAB_PRODUCTS = LAB_PRODUCTS; module.exports.LAB_DEEP = typeof LAB_DEEP !== 'undefined' ? LAB_DEEP : {}; module.exports.LAB3D = LAB3D; module.exports.lab3dScene = lab3dScene;")(mod);
const { LABMATH: M, LABS, labRange, labSnap, LAB_PRODUCTS, LAB_DEEP, LAB3D, lab3dScene } = mod.exports;

/* a canvas that accepts every call, so drawings can run without a browser */
const ctx = new Proxy({}, { get: (t, k) => k === "canvas" ? { width: 800 } : k === "measureText" ? () => ({ width: 10 }) : typeof k === "string" ? () => {} : undefined, set: () => true });
const K = { ink: "#000", muted: "#888", line: "#ccc", accent: "#080", soft: "#eee", panel: "#fff", bad: "#d00", good: "#0a0", hot: "#f60", blue: "#06f" };

function fresh(lab) { const p = {}; const params = () => lab.params.concat(lab.dyn ? lab.dyn(p) : []);
  const fill = () => { for (const q of params()) if (!(q[0] in p)) p[q[0]] = Array.isArray(q[2]) ? q[3] : q[2] === "text" ? q[3] : q[5]; };
  fill(); if (lab.init) lab.init(p); fill(); return { p, params, fill }; }
function draw(lab, p, W, H, t) { p._hit = []; const r = lab.draw(ctx, W, H, p, t, K);
  if (!Array.isArray(r) || !r.length) throw new Error("no readings");
  for (const row of r) if (typeof row[0] !== "string" || typeof row[1] !== "string") throw new Error("reading is not text: " + JSON.stringify(row));
  for (const row of r) if (/NaN|undefined|\[object/.test(row[1])) throw new Error("bad reading: " + row.join(" = "));
  if (!r.note || !["ok", "warn", "bad"].includes(r.note[0]) || typeof r.note[1] !== "string" || /undefined|\[object/.test(r.note[1])) throw new Error("bad note: " + JSON.stringify(r.note));
  if (!r.note[1]) throw new Error("empty note");
  return r; }

if (mode === "sweep") {
  const problems = [], levels = {}; let draws = 0;
  for (const lab of LABS) {
    const tryIt = (what, f) => { try { f(); } catch (e) { problems.push(lab.id + " [" + what + "]: " + e.message); } };
    const seen = new Set();
    const look = (what, p) => tryIt(what, () => { for (const [W, H] of [[820, 410], [330, 260], [1300, 440]]) for (const t of [0, 0.4, 3.7]) { seen.add(draw(lab, p, W, H, t).note[0]); draws++; } });
    let s = fresh(lab); look("default", s.p);
    for (const [name, v] of lab.scenes || []) { s = fresh(lab); tryIt("scene " + name, () => { if (lab.applyScene) lab.applyScene(s.p, v); else Object.assign(s.p, JSON.parse(JSON.stringify(v))); s.fill(); }); look("scene " + name, s.p); }
    /* every control at both ends of its slider and of its typed range, one at a time and all together */
    s = fresh(lab); const nums = s.params().filter(q => !Array.isArray(q[2]) && q[2] !== "text");
    for (const q of nums) for (const v of [q[2], q[3], ...labRange(q)]) { const u = fresh(lab); u.p[q[0]] = v; look(q[0] + "=" + v, u.p); }
    for (const pick of [0, 1]) for (const typed of [0, 1]) { const u = fresh(lab); for (const q of nums) u.p[q[0]] = (typed ? labRange(q) : [q[2], q[3]])[pick]; look("all " + (pick ? "max" : "min") + (typed ? " typed" : ""), u.p); }
    for (const q of s.params().filter(q => Array.isArray(q[2]))) q[2].forEach((_, i) => { const u = fresh(lab); u.p[q[0]] = i; look(q[0] + "=" + i, u.p); });
    const rnd = M.rng(lab.id.length * 97 + 5); for (let n = 0; n < 60; n++) { const u = fresh(lab); for (const q of u.params()) { if (Array.isArray(q[2])) u.p[q[0]] = Math.floor(rnd() * q[2].length); else if (q[2] !== "text") { const [lo, hi] = n % 2 ? labRange(q) : [q[2], q[3]]; u.p[q[0]] = labSnap(q, lo + (hi - lo) * rnd()); } } look("random " + n, u.p); }
    /* text typed by a user, including nonsense */
    for (const q of s.params().filter(q => q[2] === "text")) for (const text of ["", "   ", "???", "((", "1/0", "x^^2", "sin", "H2 +", "-> H2O", "A 与", "取数", "取数 99", "a".repeat(300), "<script>alert(1)</script>", "🙂"]) { const u = fresh(lab); u.p[q[0]] = text; if (lab.id === "cpu") u.p.prog = 4; u.fill(); look(q[0] + "=" + JSON.stringify(text.slice(0, 12)), u.p); }
    /* buttons, taps and drags */
    for (const [label, fn] of lab.actions || []) { const u = fresh(lab); if (/听一听/.test(label)) continue; tryIt("action " + label, () => { draw(lab, u.p, 820, 410, 0); for (let i = 0; i < 30; i++) fn.call(lab, u.p); }); look("after " + label, u.p); }
    if (lab.id === "cpu") for (let prog = 0; prog < 5; prog++) { const u = fresh(lab); u.p.prog = prog; tryIt("run program " + prog, () => { draw(lab, u.p, 820, 410, 0); lab.actions[1][1].call(lab, u.p); }); look("ran program " + prog, u.p); }
    const pts = [[0, 0], [410, 205], [819, 409], [100, 300], [700, 60], [-50, -50], [2000, 2000]];
    if (lab.drag) { const u = fresh(lab); tryIt("drag", () => { draw(lab, u.p, 820, 410, 0); for (const [x, y] of pts) { lab.drag(x, y, 820, 410, u.p); draw(lab, u.p, 820, 410, 0.1); } }); }
    if (lab.click) { const u = fresh(lab); tryIt("click", () => { draw(lab, u.p, 820, 410, 0); for (let n = 0; n < 6; n++) for (const [x, y] of pts) lab.click(x + n * 13, y + n * 7, 820, 410, u.p); for (let i = 0; i < 200; i++) draw(lab, u.p, 820, 410, i * 0.03); }); }
    { const u = fresh(lab); tryIt("taps on drawn keys", () => { draw(lab, u.p, 820, 410, 0); for (let n = 0; n < 40; n++) { const hits = u.p._hit.slice(); if (!hits.length) break; hits[n % hits.length].fn(); draw(lab, u.p, 820, 410, 0); } }); }
    /* tasks must never throw, whatever the state */
    for (const [text, test] of lab.tasks || []) { const u = fresh(lab); tryIt("task " + text.slice(0, 10), () => { draw(lab, u.p, 820, 410, 0); if (typeof test(u.p) !== "boolean") throw new Error("task does not answer yes or no"); }); }
    levels[lab.id] = [...seen].sort();
  }
  console.log(JSON.stringify({ labs: LABS.length, draws, problems, levels, fields: [...new Set(LABS.map(l => l.field))], tasks: LABS.reduce((s, l) => s + (l.tasks || []).length, 0), scenes: LABS.reduce((s, l) => s + (l.scenes || []).length, 0),
    laws: [...new Set(LABS.flatMap(l => l.laws))], ids: LABS.map(l => l.id), products: LAB_PRODUCTS, mathNames: Object.keys(M).length,
    deep: { keys: Object.keys(LAB_DEEP), bad: Object.entries(LAB_DEEP).flatMap(([k, d]) => ["why", "limits", "pro", "make"].filter(f => typeof d[f] !== "string" || d[f].length < 60 || d[f].length > 180).map(f => k + "." + f).concat(/[=∝≈]/.test(d.why || "") ? [] : [k + ".why has no formula"])) }, noTasks: LABS.filter(l => !(l.tasks || []).length).map(l => l.id), noScenes: LABS.filter(l => !(l.scenes || []).length && l.params.length).map(l => l.id) }));
} else if (mode === "3d") {
  /* every 3D model builds, with finite numbers, for the defaults, the scenes, both ends of every control and any time,
     and the way the glasses page has it: with only lab.js and the lab3d*.js files, not the experiments themselves */
  const glassSrc = ["lab.js"].concat(fs.readdirSync(dir).filter(f => /^lab3d.*\.js$/.test(f)).sort()).map(f => fs.readFileSync(path.join(dir, f), "utf8")).join("\n");
  const gm = { exports: {} }; new Function("module", glassSrc + "\nmodule.exports = { scene: lab3dScene, assemble: lab3dAssemble, LABS };")(gm);
  if (gm.exports.LABS.length) throw new Error("the glasses page should not have the experiments");
  const problems = []; let built = 0; const most = {}, steps = {}, sig = {};
  for (const id of Object.keys(LAB3D)) { const lab = LABS.find(l => l.id === id); if (!lab) { problems.push(id + ": no such experiment"); continue; }
    const sets = [fresh(lab).p]; for (const [, v] of lab.scenes || []) sets.push({ ...fresh(lab).p, ...v });
    for (const q of lab.params) { if (Array.isArray(q[2])) q[2].forEach((_, i) => sets.push({ ...fresh(lab).p, [q[0]]: i })); else if (q[2] !== "text") for (const v of [q[2], q[3], ...labRange(q)]) sets.push({ ...fresh(lab).p, [q[0]]: v }); }
    for (const p of sets) { const keep = JSON.stringify(p); for (const t of [0, 0.5, 2.3, 17, 123.4]) { const sc = gm.exports.scene(id, JSON.parse(keep), t); built++;
      if (!sc || !sc.items.length) { problems.push(id + " " + JSON.stringify(p) + " t=" + t + ": nothing"); continue; }
      most[id] = Math.max(most[id] || 0, sc.items.length);
      /* how it is put together: the same steps for every setting and time; each step but the last puts a real part down,
         the last (starting it) brings something; a short name and a sentence to be heard */
      const names = sc.steps.map(x => x.name).join("|"); if (!(id in sig)) { sig[id] = names; steps[id] = sc.steps.length;
        sc.steps.forEach((x, k) => { const last = k === sc.steps.length - 1; if (x.name.length < 2 || x.name.length > 14 || x.say.length < 14 || x.say.length > 140) problems.push(id + " step " + (k + 1) + ": name or sentence length");
          if (last ? !sc.items.some(it => it.st === k) && !sc.labels.some(l => l.st === k) : !sc.items.some(it => it.st === k && !it.mat.ov)) problems.push(id + " step " + (k + 1) + ": puts nothing in place"); }); }
      else if (sig[id] !== names) problems.push(id + ": the steps change with the settings or time");
      if (t === 0) { const b = gm.exports.scene(id, JSON.parse(keep), 0, { building: true }); if (!b || b.steps.map(x => x.name).join("|") !== names) problems.push(id + ": the steps differ while it is being put together"); }
      const nums = []; const walk = x => { if (Array.isArray(x)) x.forEach(walk); else if (typeof x === "number") nums.push(x); };
      for (const it of sc.items) for (const k of ["m", "pts", "v", "r", "c", "a"]) if (it[k] !== undefined) walk(it[k]); for (const l of sc.labels) walk(l.p);
      if (nums.some(x => !Number.isFinite(x)) || sc.labels.some(l => /NaN|undefined|Infinity/.test(l.text))) problems.push(id + " " + JSON.stringify(p) + " t=" + t + ": not a number");
      /* every point of a line or a surface is a point in space (x, y, z): a flat one is drawn nowhere */
      if (sc.items.some(it => (it.pts || []).concat(it.v || []).some(q => !Array.isArray(q) || q.length !== 3))) problems.push(id + " t=" + t + ": a line or surface with points that are not x, y, z");
      /* while it is put together by hand, the part held is drawn over its place, and on it when brought all the way down */
      if (t === 0 && p === sets[0]) for (let k = 0; k + 1 < sc.steps.length - 1; k++) { const b = gm.exports.scene(id, JSON.parse(keep), 0, { building: true }), mine = b.items.filter(it => it.st === k + 1);
        const lo = gm.exports.assemble(b, k, 1, { hold: 0 }), hi = gm.exports.assemble(b, k, 1, { hold: 1 }), at = r => JSON.stringify(r.items.filter(it => it.st === k + 1).map(it => [it.m, it.pts, it.v]));
        if (mine.length && (lo.items.filter(it => it.st === k + 1).length !== mine.length || at(lo) === at(b) || at(hi) !== at(b) || !lo.labels.length || lo.labels[0].st !== k + 1)) problems.push(id + " step " + (k + 2) + ": the part in the hand is not drawn right"); } }
      if (JSON.stringify(p) !== keep) problems.push(id + ": the model changed the experiment's values"); } }
  /* a phone drives the glasses: no scene may have more than 400 parts */
  for (const [id, n] of Object.entries(most)) if (n > 400) problems.push(id + ": " + n + " parts in one scene (at most 400)");
  console.log(JSON.stringify({ models: Object.keys(LAB3D), labs: LABS.map(l => l.id), built, most, steps, problems: [...new Set(problems)].slice(0, 20) }));
} else if (mode === "tasks") {
  /* every task must be achievable: by the default, by a built-in scene, by the steps written here, or by some slider setting */
  const run = (lab, p, secs) => { for (let t = 0; t <= secs; t += 0.04) draw(lab, p, 820, 410, t); };
  const press = (lab, p, label, times) => { const a = lab.actions.find(q => q[0] === label); for (let i = 0; i < (times || 1); i++) { a[1].call(lab, p); draw(lab, p, 820, 410, 0); } };
  const manual = {
    "pendulum:0": p => Object.assign(p, { g: 1.6, L: 0.16, deg: 5, b: 0 }), "lever:0": p => Object.assign(p, { m1: 70, d1: 0.5, m2: 20, d2: 1.75 }), "rc:1": p => Object.assign(p, { R: 1, C: 1 }),
    "snell:2": p => Object.assign(p, { n1: 1.33, n2: 1, deg: 49 }), "decay:2": (p, lab) => press(lab, p, "换一批原子", 3),
    "formula:1": p => Object.assign(p, { f: "a*exp(k*x)", g: "x", v_a: 0.3, v_k: 1, x0: -2, x1: 5 }),
    "balance:0": (p, lab) => { p.eq = "C3H8 + O2 -> CO2 + H2O"; draw(lab, p, 820, 410, 0); p.coef = [1, 5, 3, 4]; }, "balance:1": (p, lab) => { p.eq = "CO2 + H2O -> C6H12O6 + O2"; draw(lab, p, 820, 410, 0); p.coef = [6, 6, 1, 6]; },
    "balance:2": (p, lab) => { p.eq = "Al + H2SO4 -> Al2(SO4)3 + H2"; draw(lab, p, 820, 410, 0); press(lab, p, "告诉我答案"); },
    "titration:2": p => Object.assign(p, { Ca: 0.2, Va: 20, Cb: 0.1, Vb: 40 }), "quadratic:1": p => Object.assign(p, { a: 1, b: -1, c: -6 }), "dice:1": (p, lab) => { p.N = 30; press(lab, p, "再掷一遍", 3); },
    "regression:2": p => { p.pts = [[1, 9], [3, 7], [5, 5], [7, 3], [9, 1.2]]; }, "logic:0": p => { p.ex = "(A 与 非 B) 或 (非 A 与 B)"; }, "logic:1": p => { p.ex = "A 与非 A"; },
    "cpu:0": (p, lab) => { p.prog = 1; draw(lab, p, 820, 410, 0); press(lab, p, "一直运行"); }, "cpu:1": (p, lab) => { p.prog = 3; draw(lab, p, 820, 410, 0); press(lab, p, "走一步", 4); },
    "cpu:2": (p, lab) => { p.prog = 4; draw(lab, p, 820, 410, 0); press(lab, p, "一直运行"); }, "cpu:3": (p, lab) => { p.prog = 4; p.code = "取数 11; 非零跳转 0; 11=1"; draw(lab, p, 820, 410, 0); press(lab, p, "一直运行"); },
    "neuron:0": (p, lab) => press(lab, p, "训练 100 步", 4), "neuron:1": (p, lab) => { lab.applyScene(p, lab.scenes[1][1]); press(lab, p, "训练 100 步", 5); },
    "softmax:1": p => { p.T = 4.5; }, "softmax:2": (p, lab) => press(lab, p, "按概率抽 20 个词", 3), "money:2": p => Object.assign(p, { m: 0, rate: 6, y: 12 }),
    "sandbox:0": (p, lab) => { Object.assign(p, { g: 0, e: 1, drag: 0 }); press(lab, p, "撒 10 个球"); const ke = () => p.balls.reduce((s, b) => s + b.r * b.r * (b.vx * b.vx + b.vy * b.vy) / 2, 0), k0 = ke(); run(lab, p, 11); if (Math.abs(ke() - k0) / k0 > 1e-6) throw new Error("kinetic energy drifted from " + k0 + " to " + ke()); },
    "sandbox:1": (p, lab) => { run(lab, p, 40); }, "sandbox:2": (p, lab) => { p.e = 1.1; run(lab, p, 6); },
    "printer:0": p => Object.assign(p, { noz: 1, layer: 0.3, speed: 75, temp: 220, mat: 0, bed: 60, hang: 30, vol: 30 }), "solarsys:1": p => Object.assign(p, { pv: 6, bat: 20, load: 12, psh: 4.5, cloudy: 1, inv: 5, peak: 3.5 }),
    "llm:1": p => Object.assign(p, { B: 7, bits: 2, vram: 24, ctx: 8, users: 20, bw: 1000, doc: 3 }),
    "titration:0": p => Object.assign(p, { Ca: 0.1, Va: 25, Cb: 0.1, Vb: 25.05, ind: 0 }), "quadratic:2": p => Object.assign(p, { a: 1, b: -4, c: -1 }), "arm:0": p => Object.assign(p, { t1: 6, t2: 97 }), "heart:1": p => Object.assign(p, { age: 60, x: 65 }),
    "gravity:0": (p, lab) => { lab.click(410 + 60, 205, 820, 410, p); lab.click(410, 205 - 120, 820, 410, p); run(lab, p, 21); if (p.bodies.length < 4) throw new Error("planets were lost: " + p.bodies.length); },
    "gravity:1": (p, lab) => { p.bodies = []; const s = 410 / 9; lab.click(410 + s, 205, 820, 410, p); lab.click(410 + 4 * s, 205, 820, 410, p); },
    "gravity:2": (p, lab) => { p.k = 0; lab.click(500, 205, 820, 410, p); run(lab, p, 8); }, "gravity:3": (p, lab) => { p.k = 1.6; p.speed = 5; lab.click(470, 205, 820, 410, p); run(lab, p, 30); },
  };
  const unsolved = [], how = { default: 0, scene: 0, steps: 0, search: 0 };
  for (const lab of LABS) { const open = new Set(lab.tasks.map((_, i) => i));
    const test = (p, tag) => { for (const i of [...open]) { let ok = false; try { ok = lab.tasks[i][1](p) === true; } catch (e) { ok = false; } if (ok) { open.delete(i); how[tag]++; } } };
    let s = fresh(lab); try { draw(lab, s.p, 820, 410, 0); } catch (e) { /* reported by the sweep */ } test(s.p, "default");
    for (const [, v] of lab.scenes || []) { s = fresh(lab); if (lab.applyScene) lab.applyScene(s.p, v); else Object.assign(s.p, JSON.parse(JSON.stringify(v))); s.fill(); try { draw(lab, s.p, 820, 410, 0); } catch (e) { /* reported by the sweep */ } test(s.p, "scene"); }
    for (const i of [...open]) { const f = manual[lab.id + ":" + i]; if (!f) continue; s = fresh(lab); try { f(s.p, lab); s.fill(); draw(lab, s.p, 820, 410, 0); } catch (e) { unsolved.push(lab.id + " #" + i + " steps failed: " + e.message); continue; } let ok = false; try { ok = lab.tasks[i][1](s.p) === true; } catch (e) { ok = false; } if (ok) { open.delete(i); how.steps++; } }
    const rnd = M.rng(lab.id.length * 31 + 7); let n = 0;
    while (open.size && n++ < 6000) { s = fresh(lab); for (const q of lab.params) { if (Array.isArray(q[2])) s.p[q[0]] = Math.floor(rnd() * q[2].length); else if (q[2] !== "text") { const steps = Math.round((q[3] - q[2]) / q[4]); s.p[q[0]] = +(q[2] + Math.floor(rnd() * (steps + 1)) * q[4]).toFixed(6); } } test(s.p, "search"); }
    for (const i of open) unsolved.push(lab.id + " #" + i + ": " + lab.tasks[i][0]); }
  console.log(JSON.stringify({ tasks: LABS.reduce((s, l) => s + l.tasks.length, 0), how, unsolved }));
} else {
  const o = {};
  o.proj = M.projectile(20, 30, 9.8); const fl = M.flight(20, 30, 9.8); o.flight = { R: fl.R, H: fl.H, T: fl.T };
  o.proj45 = M.projectile(20, 45, 9.8).R; o.proj40 = M.projectile(20, 40, 9.8).R; o.proj50 = M.projectile(20, 50, 9.8).R;
  o.dragR = M.flight(30, 45, 9.8, 0.013).R; o.vacR = M.flight(30, 45, 9.8, 0).R; o.terminal = M.flight(0.01, 5, 9.8, 0.21, 400).vEnd;
  o.pend = M.pendulum(1, 9.8, 5); o.pend80 = M.pendulum(1, 9.8, 80);
  o.circ = M.orbit(1); o.ell = M.orbit(1.2); o.esc = M.orbit(1.45); for (const k of ["circ", "ell", "esc"]) delete o[k].pts;
  o.col = M.collide(2, 4, 2, 0, 1); o.stick = M.collide(3, 4, 3, -4, 0); o.heavy = M.collide(10, 3, 0.5, 0, 1);
  o.res = [M.resonance(1, 0.05), M.resonance(0, 0.3), M.resonance(3, 0.1)];
  o.stage1 = M.stages(311, 1, 0.06, 0.02).dv; o.stage2 = M.stages(311, 2, 0.06, 0.02).dv; o.direct = 311 * M.g0 * Math.log(1 / (0.02 + 0.06 * 0.98));
  o.lift = M.lift(1.225, 62, 16, M.cl(2)); o.cl = [M.cl(-2), M.cl(15), M.cl(20)];
  o.beam = M.beam(800, 3, 0.2, 0.04, 10e9); o.beamUp = M.beam(800, 3, 0.04, 0.2, 10e9);
  o.gas = M.gasP(1, 273.15, 0.022414); o.earth = M.body(5.972e24, 6.371e6); o.moon = M.body(7.342e22, 1.7374e6);
  o.rcTau = M.rc(5, 1e4, 1e-4, 1.0); o.series = M.circuit(6, 12, 12, 0, 0); o.parallel = M.circuit(6, 12, 12, 1, 0); o.shorted = M.circuit(6, 0.1, 0.1, 1, 0.2).I;
  o.led = M.ledI(5, 2, 220); o.mos = [M.mosId(0.5, 3, 0.7, 4), M.mosId(1.7, 3, 0.7, 4), M.mosId(1.7, 0.5, 0.7, 4)]; o.alias = [M.alias(9, 10), M.alias(24, 25), M.alias(3, 30)];
  o.gyro = M.gyro(9.109e-31, 1.602e-19, 1e7, 1e-3);
  o.lens = M.lens(10, 30); o.mag = M.lens(10, 5); o.fringe = M.fringe(550, 0.2, 1); o.snell = M.snell(1, 1.33, 45); o.tir = M.snell(1.33, 1, 60); o.crit = M.critical(1.33, 1);
  o.half = M.halfLife(400, 2, 1); o.photon = M.photon(400); o.gamma = [M.gamma(0.6), M.gamma(0.8)];
  o.ph = [M.titration(0.1, 25, 0.1, 0), M.titration(0.1, 25, 0.1, 25), M.titration(0.1, 25, 0.1, 50), M.titration(0.1, 25, 0.1, 12.5)]; o.arr = M.arrhenius(53, 25, 35);
  o.eq = ["H2 + O2 -> H2O", "CH4 + O2 -> CO2 + H2O", "N2 + H2 -> NH3", "Fe + O2 -> Fe2O3", "C3H8 + O2 -> CO2 + H2O", "CO2 + H2O -> C6H12O6 + O2", "Ca(OH)2 + HCl -> CaCl2 + H2O", "Al + H2SO4 -> Al2(SO4)3 + H2", "KMnO4 + HCl -> KCl + MnCl2 + H2O + Cl2"].map(e => M.balance(M.equation(e)).join(" "));
  o.formula = M.formula("Ca3(PO4)2"); o.orphan = M.eqCheck(M.equation("H2O -> Au"), [1, 1]).orphan;
  o.expr = [["2x^2 - 3x + 1", { x: 2 }], ["a*sin(b*x) + c", { a: 2, b: Math.PI / 2, c: 1, x: 1 }], ["exp(-(x-m)^2 / (2s^2))", { x: 1, m: 1, s: 3 }], ["2(x+1)(x-1)", { x: 3 }], ["-x^2", { x: 3 }], ["2^3^2", {}], ["sqrt(16) + ln(e) + log(1000) + abs(-2)", {}], ["2pi", {}], ["1/2x", { x: 4 }], ["３ × ｘ".replace("３", "3").replace("ｘ", "x"), { x: 5 }]].map(([s, env]) => M.expr(s).fn(env));
  o.exprVars = M.expr("a*x^2 + b*x + c").vars; o.exprErr = ["", "2 +", "(1", "x $ 2", "sin x", "1 2 )"].map(s => { try { M.expr(s); return "accepted"; } catch (e) { return e.message.slice(0, 6); } });
  o.logic = ["A 与 B", "A 或 B", "非 A", "A 与非 B", "A 或非 B", "A 异或 B", "(A 与 非 B) 或 (非 A 与 B)", "A and not B", "A & !B | C", "(A 与 B) 或 (B 与 C) 或 (A 与 C)", "A 与非 A"].map(s => M.truth(M.logic(s)).join(""));
  o.logicErr = ["", "A 与", "(A", "A B", "A 与 B 与 C 与 D 与 E", "甲 与 乙"].map(s => { try { M.logic(s); return "accepted"; } catch (e) { return "rejected"; } });
  o.add = []; for (let a = 0; a < 16; a++) for (let b = 0; b < 16; b++) { const r = M.add4(a, b); o.add.push(r.sum + 16 * r.carry === a + b); }
  o.cpu = M.cpuPrograms.map((_, i) => { const s = M.cpuNew(i); let n = 0; while (!s.halted && !s.crashed && n++ < 500) M.cpuStep(s); return { halted: s.halted, crashed: !!s.crashed, result: s.mem[M.cpuPrograms[i].result], steps: s.steps }; });
  { const s = M.cpuNew(0); s.mem = M.cpuParse("取数 11; 减 12; 存数 13; 停机; 11=9; 12=4"); let n = 0; while (!s.halted && !s.crashed && n++ < 500) M.cpuStep(s); o.custom = { halted: s.halted, v: s.mem[13] }; }
  { const s = M.cpuNew(0); s.mem = M.cpuParse("取数 11; 非零跳转 0; 11=1"); let n = 0; while (!s.halted && !s.crashed && n++ < 500) M.cpuStep(s); o.loop = { halted: s.halted, crashed: !!s.crashed, n }; }
  o.cpuErr = ["", "飞 3", "取数", "取数 99", "20=1"].map(s => { try { M.cpuParse(s); return "accepted"; } catch (e) { return "rejected"; } });
  o.sort = [0, 1, 2].map(k => [0, 1, 2].map(ord => { const r = M.sortTrace(40, k, 9, ord); return [r.cmp, r.sorted]; }));
  o.amdahl = [M.amdahl(0.9, 16), M.amdahl(0.95, 1e9), M.amdahl(1, 64), M.amdahl(0, 64)];
  o.dice = M.dice(2, 60000, 42, 0); o.dice.peak = o.dice.counts.indexOf(Math.max(...o.dice.counts)) + 2; delete o.dice.counts; o.loaded = M.dice(1, 60000, 42, 1).mean;
  o.fit = M.fit([[0, 1], [1, 3], [2, 5], [3, 7]]); o.fitNoise = M.fit([[1, 1], [2, 3], [3, 2], [4, 5]]); o.fitNone = [M.fit([[1, 1]]), M.fit([[2, 1], [2, 5]])];
  o.quad = [M.quad(1, -2, -3), M.quad(1, -4, 4), M.quad(1, 0, 2)];
  o.gdOk = M.gd(1.7, 0.05); o.gdBig = M.gd(1.7, 0.5); o.gdLeft = M.gd(-1.7, 0.05); for (const k of ["gdOk", "gdBig", "gdLeft"]) o[k] = { last: o[k].xs[o[k].xs.length - 1], diverged: o[k].diverged }; o.df = M.gdDf(o.gdOk.last);
  { const r = M.rng(3), pts = []; for (let i = 0; i < 9; i++) { pts.push([-2 + (r() - 0.5) * 3, 1.5 + (r() - 0.5) * 3, 0]); pts.push([2 + (r() - 0.5) * 3, -1.5 + (r() - 0.5) * 3, 1]); } const w = M.neuronTrain(pts, [0.3, 1, 0.2], 0.5, 400); o.neuron = M.neuronScore(pts, w).acc;
    const xor = [[-2, -2, 0], [2, 2, 0], [-2, 2, 1], [2, -2, 1]]; o.xor = M.neuronScore(xor, M.neuronTrain(xor, [0.3, 1, 0.2], 0.5, 2000)).acc; }
  o.soft = M.softmax([3, 2, 0.5, -2], 1); o.softCold = M.softmax([3, 2, 0.5, -2], 0.05)[0]; o.softHot = M.softmax([3, 2, 0.5, -2], 100);
  o.pidP = M.pid(4, 0, 0, 10, 0.002, Infinity, 0.5); o.pidGood = M.pid(40, 20, 8, 10, 0.002, Infinity, 0.5); o.pidBad = M.pid(4, 30, 0, 10, 0.002, Infinity, 0.5); o.pidWeak = M.pid(40, 20, 8, 10, 0.002, 0.4, 0.5); for (const k of ["pidP", "pidGood", "pidBad", "pidWeak"]) delete o[k].ys;
  o.fk = M.fk(1.2, 0.9, 30, 60); o.ik = M.ik(1.2, 0.9, o.fk.x, o.fk.y); o.far = M.ik(1.2, 0.9, 3, 0);
  o.drive = M.drive(1800, 100 / 3.6, 0.58, 0.01, 0); o.pack = M.pack(96, 46); o.sun = [M.solar(20, 0.21, 60, 30), M.solar(20, 0.21, 0, 30), M.solar(20, 0.21, 30, 0)];
  o.drug = [M.drug(500, 6, 8, 0), M.drug(500, 6, 8, 6), M.drug(500, 6, 8, 800)]; o.logi = [M.logistic(50, 0.5, 1000, 0), M.logistic(50, 0.5, 1000, 100)]; o.fv = [M.fv(10000, 0, 0.06, 12), M.fv(0, 1000, 0, 10), M.fv(0, 1000, 0.07, 30)];
  o.elbow = M.elbow(10, 0, 0); o.elbowDown = M.elbow(10, -90, 0).muscle; o.heart = M.heart(30, 65, 0.65);
  /* whole products */
  o.ev = M.ev(75, 200, 1400, 0.58, 150, 0); o.ev4 = M.ev(100, 600, 1500, 0.55, 250, 1).t100; o.ev2 = M.ev(100, 600, 1500, 0.55, 250, 0).t100; o.evWeak = M.ev(60, 40, 1500, 0.9, 60, 0).top; delete o.ev.curve;
  o.drone = M.drone(600, 4, 5000, 10, 1200, 0); o.droneBig = M.drone(600, 4, 5000, 20, 1200, 0).hoverW; o.droneHeavy = M.drone(600, 4, 5000, 10, 1200, 4000).twr;
  o.phone = M.phone(5000, 6.7, 2400, 500, 120, 4, 8, 67); o.phoneThin = M.phone(6000, 6.3, 2772, 500, 120, 8, 6, 45).share;
  o.pc = M.pc(1, 1, 16, 650, 1, 1, 1); o.pcHot = M.pc(2, 1, 32, 750, 0, 1, 2); o.pcBottle = M.pc(0, 3, 16, 850, 1, 0, 1);
  o.launch = M.launch(1.35, 300, 348, 0.02, 0.2, 280); o.launchNo = M.launch(0.95, 300, 348, 0.02, 0.2, 280).fail; o.launchGreedy = M.launch(1.35, 300, 348, 0.05, 0.2, 280).orbit; o.launchEarly = M.launch(1.35, 300, 348, 0.02, 0.2, 60).maxq; delete o.launch.pts;
  o.sat400 = M.satellite(400, 300, 2, 700, 250); o.geo = M.satellite(35786, 3000, 15, 6000, 3000); o.satLow = M.satellite(200, 300, 2, 700, 250).days;
  o.air = M.aircraft(70, 122.5, 9.5, 240, 0.25, 11, 2.2); o.airWeak = M.aircraft(70, 122.5, 9.5, 70, 0.25, 11, 2.2); o.glider = M.aircraft(0.6, 14, 28, 1, 0.05, 2, 1.4).ld;
  o.exo = M.exosuit(30, 70, 0.4, 1.5, 50, 400, 12, 5); o.exoHeavy = M.exosuit(30, 70, 0.3, 1.5, 50, 800, 35, 5).saving; o.exoSlow = M.exosuit(30, 70, 0.4, 1.5, 190, 400, 12, 6);
  o.push = [15, 40].map(v => M.pushed(0.9, 60, 0.24, v, 0)).map(r => [r.fell, r.limit]); o.pushStep = [M.pushed(0.9, 60, 0.24, 40, 1), M.pushed(0.9, 60, 0.24, 230, 1)].map(r => [r.fell, r.steps]);
  o.print = M.printer(1, 0.2, 80, 210, 0, 30);
  o.week = M.solarWeek(6, 20, 12, 4.5, 1); o.weekNoBat = M.solarWeek(6, 0, 12, 4.5, 0); o.weekSmall = M.solarWeek(6, 8, 12, 4.5, 1).dark; for (const k of ["week", "weekNoBat"]) { o[k].sumUse = o[k].hours.reduce((a, q) => a + q[1], 0); delete o[k].hours; }
  o.chip = M.chip(2, 100, 3, 0.7, 0.006, 0.1); o.chipSlow = M.chip(2, 100, 4.5, 0.55, 0.006, 0.1).fmax; o.chipBig = M.chip(4, 600, 3, 0.7, 0.03, 0.8).Y;
  o.charge = M.charge(5, 1, 25, 4.2, 10); o.chargeFast = M.charge(5, 3, 30, 4.2, 10); o.chargeCare = M.charge(5, 0.7, 25, 4.05, 10).cycles; for (const k of ["charge", "chargeFast"]) { o[k].end = o[k].pts[o[k].pts.length - 1][1]; delete o[k].pts; }
  o.llm = M.llm(7, 4, 24, 8, 1, 1000); o.llmBig = M.llm(70, 16, 24, 8, 1, 1000).fits; o.llm70 = M.llm(70, 4, 48, 8, 1, 1000);
  console.log(JSON.stringify(o));
}
