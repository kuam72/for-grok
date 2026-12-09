/* Virtual lab, part 6 of 6: the page controller. Builds the controls for the chosen experiment,
   lets every value be typed as well as dragged, keeps the user's own scenes, and checks the tasks. */
if (typeof module !== "undefined") module.exports = { LABMATH, LABS };

/* units whose values must stay inside the slider's range; other quantities may be typed up to ten times beyond it */
const LAB_STRICT = new Set(["", "度", "%", "倍", "级", "个", "齿", "串", "并", "次", "步", "岁", "‰", "c", "条", "年", "次/分"]);
/* counts and other whole-number settings stay whole when typed */
function labSnap(q, v) { const [lo, hi] = labRange(q); v = Math.max(lo, Math.min(hi, v)); return LAB_STRICT.has(q[6]) && Number.isInteger(q[4]) && Number.isInteger(q[2]) ? Math.round(v) : v; }
function labRange(q) { if (q[7]) return q[7]; if (LAB_STRICT.has(q[6])) return [q[2], q[3]]; return [q[2] > 0 ? q[2] / 10 : q[2] * 10, q[3] * 10]; }

(function () {
  if (typeof document === "undefined") return;
  if (typeof CanvasRenderingContext2D !== "undefined" && !CanvasRenderingContext2D.prototype.roundRect) CanvasRenderingContext2D.prototype.roundRect = function (x, y, w, h, r) { if (w < 0) { x += w; w = -w; } if (h < 0) { y += h; h = -h; } r = Math.max(0, Math.min(typeof r === "number" ? r : 0, w / 2, h / 2)); this.moveTo(x + r, y); this.arcTo(x + w, y, x + w, y + h, r); this.arcTo(x + w, y + h, x, y + h, r); this.arcTo(x, y + h, x, y, r); this.arcTo(x, y, x + w, y, r); this.closePath(); };
  const $ = id => document.getElementById(id); if (!$("lab-list")) return;
  const el = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text !== undefined) e.textContent = text; return e; };
  const store = { get(k, d) { try { const v = localStorage.getItem(k); return v ? JSON.parse(v) : d; } catch (e) { return d; } }, set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { /* private mode: nothing is kept */ } } };
  const css = n => getComputedStyle(document.documentElement).getPropertyValue(n).trim();
  const fields = [...new Set(LABS.map(l => l.field))], cvs = $("lab-canvas");
  let lab = LABS[0], vals = {}, start = performance.now(), raf = 0, field = "", done = new Set(store.get("fanyi-lab-done", [])), mine = store.get("fanyi-lab-scenes", {}), lastTask = 0;

  /* ---- choosing an experiment ---- */
  function chips(box, name, items, current, onPick) { box.textContent = ""; items.forEach(([value, label, mark]) => { const lb = el("label"), inp = el("input"), sp = el("span", "", label + (mark || "")); inp.type = "radio"; inp.name = name; inp.value = value; inp.checked = value === current; inp.onchange = () => onPick(value); lb.append(inp, sp); box.append(lb); }); }
  function menu() { chips($("lab-fields"), "labfield", fields.map(f => [f, f + " " + LABS.filter(l => l.field === f).length]).concat([["*", "全部 " + LABS.length]]), field, f => { field = f; menu(); });
    const shown = LABS.filter(l => field === "*" || l.field === field); chips($("lab-list"), "lab", shown.map(l => [l.id, l.name, l.tasks && l.tasks.length && l.tasks.every((_, i) => done.has(l.id + ":" + i)) ? " ✓" : ""]), lab.id, id => open(id));
    const total = LABS.reduce((s, l) => s + (l.tasks ? l.tasks.length : 0), 0); $("lab-progress").textContent = "共 " + LABS.length + " 个实验，" + total + " 个动手任务，已完成 " + [...done].filter(k => LABS.some(l => l.id === k.split(":")[0])).length + " 个"; }
  const kept = {};   /* what each experiment looked like when it was left, so that coming back does not lose the work */
  function open(id, reset) { const next = LABS.find(l => l.id === id); if (!next) return false; if (lab && Object.keys(vals).length) kept[lab.id] = vals; lab = next; const keep = !reset && kept[id]; if (keep) vals = kept[id]; if (field !== "*" && lab.field !== field) field = lab.field; store.set("fanyi-lab-last", id); if (!keep) { vals = {}; defaults(); if (lab.init) lab.init(vals); } start = performance.now(); menu(); build(); return true; }
  function params() { return lab.params.concat(lab.dyn ? lab.dyn(vals) : []); }
  function defaults() { for (const q of params()) if (!(q[0] in vals)) vals[q[0]] = Array.isArray(q[2]) ? q[3] : q[2] === "text" ? q[3] : q[5]; }

  /* ---- the controls ---- */
  function build() { defaults(); $("lab-about").textContent = lab.about; $("lab-field").textContent = lab.field; cvs.style.touchAction = lab.drag ? "none" : "manipulation"; $("lab-hint").textContent = lab.drag ? "可以直接在画面上按住拖动。" : lab.click ? "可以直接在画面上点。" : "";
    const box = $("lab-params"); box.textContent = "";
    for (const q of params()) { const k = q[0], row = el("label", "lab-row"); row.append(el("span", "lab-name", q[1]));
      if (Array.isArray(q[2])) { const sel = el("select"); q[2].forEach((o, i) => { const op = el("option", "", o); op.value = i; sel.append(op); }); sel.value = vals[k]; sel.dataset.k = k; sel.onchange = () => { vals[k] = +sel.value; changed(); }; row.classList.add("wide"); row.append(sel); }
      else if (q[2] === "text") { const inp = el("input"); inp.type = "text"; inp.value = vals[k]; inp.placeholder = q[4] || ""; inp.dataset.k = k; inp.autocomplete = "off"; inp.spellcheck = false; let timer = 0; const apply = () => { clearTimeout(timer); if (vals[k] === inp.value) return; vals[k] = inp.value; if (lab.dyn) { const keep = document.activeElement === inp, pos = inp.selectionStart; build(); if (keep) { const again = box.querySelector('input[data-k="' + k + '"]'); again.focus(); try { again.setSelectionRange(pos, pos); } catch (e) { /* not supported for this input */ } } } changed(); };
        inp.oninput = () => { clearTimeout(timer); timer = setTimeout(apply, 500); }; inp.onchange = apply; row.classList.add("wide"); row.append(inp); }
      else { const [lo, hi] = labRange(q), sl = el("input"), nb = el("input", "lab-num"), unit = el("i", "", q[6]); sl.type = "range"; sl.min = q[2]; sl.max = q[3]; sl.step = q[4]; sl.value = vals[k]; sl.dataset.k = k; sl.setAttribute("aria-label", q[1]);
        nb.type = "number"; nb.min = lo; nb.max = hi; nb.step = "any"; nb.value = vals[k]; nb.dataset.n = k; nb.inputMode = lo < 0 ? "text" : "decimal"; nb.setAttribute("aria-label", q[1] + "（直接输入数值）"); nb.title = "可以直接输入，范围 " + num(lo) + " 到 " + num(hi);
        sl.oninput = () => { vals[k] = +sl.value; nb.value = sl.value; changed(); }; nb.onchange = () => { let v = parseFloat(nb.value); if (!isFinite(v)) v = vals[k]; v = labSnap(q, v); vals[k] = v; nb.value = v; sl.value = v; changed(); };
        const wrap = el("span", "lab-val"); wrap.append(nb, unit); row.append(sl, wrap); }
      box.append(row); }
    const acts = $("lab-actions"); acts.textContent = ""; for (const [label, fn] of lab.actions || []) { const b = el("button", "ghost", label); b.type = "button"; b.onclick = () => { fn.call(lab, vals); sync(); changed(); }; acts.append(b); }
    /* "show me": one quantity runs through its range by itself and the picture follows, so that every experiment can be watched moving */
    stopDemo(false); const nums = params().filter(q => typeof q[2] === "number" && typeof q[3] === "number" && q[3] > q[2]);
    if (nums.length) { const wrap = el("span", "lab-demo"), b = el("button", "ghost", "自动演示"), sel = el("select"); b.type = "button"; b.id = "lab-demo"; sel.id = "lab-demo-k"; sel.setAttribute("aria-label", "自动演示哪个量");
      nums.forEach(q => { const o = el("option", "", "让“" + q[1] + "”自己变"); o.value = q[0]; sel.append(o); });
      b.onclick = () => { if (demo) stopDemo(true); else startDemo(nums.find(q => q[0] === sel.value) || nums[0], b); }; sel.onchange = () => { if (demo) { stopDemo(true); startDemo(nums.find(q => q[0] === sel.value), b); } };
      wrap.append(b, sel); acts.append(wrap); box.addEventListener("input", () => { if (demo) stopDemo(false, true); }); }
    const reset = el("button", "ghost", "恢复默认"); reset.type = "button"; reset.onclick = () => open(lab.id, true); acts.append(reset);
    if (has3d(lab.id)) { const b3 = el("button", "ghost", ""); b3.type = "button"; b3.id = "lab-3d"; b3.onclick = () => { store.set("fanyi-lab-3d", !store.get("fanyi-lab-3d", false)); stage3d(); }; acts.prepend(b3); }
    stage3d();
    const deep = typeof LAB_DEEP !== "undefined" && LAB_DEEP[lab.id], dbox = $("lab-deep"); dbox.hidden = !deep; dbox.open = false;
    if (deep) { const body = $("lab-deep-body"); body.textContent = ""; for (const [k, title] of [["why", "公式从哪来"], ["limits", "这个模型的边界"], ["pro", "专业上怎么做"], ["make", "自己创作"]]) { const para = el("p"); para.append(el("b", "", title + "："), deep[k]); body.append(para); } }
    scenes(); const lw = $("lab-laws"); lw.textContent = ""; for (const n of lab.laws) { const b = el("button", "ghost", n); b.type = "button"; b.dataset.law = n; lw.append(b); }
    const lm = $("lab-media"); if (lm && typeof mediaBar === "function") { lm.textContent = ""; lm.append(mediaBar(lab.name, "实验 原理"));
      if (typeof talkButton === "function") { const tb = talkButton("听讲解", talk); tb.id = "lab-talk"; lm.querySelector(".media").prepend(tb); } }
    tasks(); render(); arm(); }
  /* ---- the same experiment as a 3D model: laid over the flat picture (which keeps running for the readings), turned with a finger ---- */
  const has3d = id => typeof LAB3D !== "undefined" && !!LAB3D[id] && typeof lab3dView === "function";
  let view3d = null;
  function stage3d() { const on = has3d(lab.id) && store.get("fanyi-lab-3d", false), st = cvs.parentNode, b = $("lab-3d");
    if (b) { b.textContent = on ? "回到平面" : "立体 3D"; b.setAttribute("aria-pressed", on ? "true" : "false"); b.title = on ? "回到平面画面（可以在画面上拖、点）" : "用 3D 模型看这个实验，手指拖动可以转着看"; }
    let box = $("lab-3d-box");
    if (!on) { if (view3d) { view3d.stop(); view3d = null; } if (box) box.remove(); cvs.removeAttribute("aria-hidden"); return; }
    if (!box) { box = el("div", "lab-3d"); box.id = "lab-3d-box"; box.setAttribute("role", "img"); const tip = el("p", "l3d-tip", "拖动可以转着看，滚轮或双指缩放。戴着眼镜打开“眼镜单独显示”，会在眼镜里立体显示。"); box.append(tip); st.append(box); }
    box.setAttribute("aria-label", lab.name + "的 3D 模型");
    if (!view3d) { view3d = lab3dView(box, () => ({ id: lab.id, vals }), { bg: () => [0.035, 0.05, 0.045, 1], text: 0.05 });
      if (!view3d) { box.remove(); store.set("fanyi-lab-3d", false); if (b) { b.textContent = "这台设备不能显示 3D"; b.disabled = true; } return; }
      /* pinch with two fingers to zoom */
      const pts = new Map(); let pinch = 0; view3d.canvas.addEventListener("pointerdown", e => pts.set(e.pointerId, [e.clientX, e.clientY]));
      view3d.canvas.addEventListener("pointermove", e => { if (!pts.has(e.pointerId)) return; pts.set(e.pointerId, [e.clientX, e.clientY]); if (pts.size === 2) { const [a, c] = [...pts.values()], d = Math.hypot(a[0] - c[0], a[1] - c[1]); if (pinch) view3d.canvas.dispatchEvent(new WheelEvent("wheel", { deltaY: (pinch - d) * 3, cancelable: true })); pinch = d; } });
      for (const ev of ["pointerup", "pointercancel"]) view3d.canvas.addEventListener(ev, e => { pts.delete(e.pointerId); pinch = 0; }); }
    cvs.setAttribute("aria-hidden", "true"); }
  /* a reading in words to be heard: "20 m/s" is said "20 米每秒", not letter by letter */
  const UNIT_WORDS = [["kg·m/s", "千克米每秒"], ["m/s²", "米每二次方秒"], ["km/s", "千米每秒"], ["km/h", "千米每小时"], ["m/s", "米每秒"], ["kg/m³", "千克每立方米"], ["mm³", "立方毫米"], ["N·m", "牛米"], ["N·s", "牛秒"],
    ["MPa", "兆帕"], ["kPa", "千帕"], ["GHz", "吉赫兹"], ["Hz", "赫兹"], ["kW", "千瓦"], ["mW", "毫瓦"], ["kN", "千牛"], ["km", "千米"], ["kg", "千克"], ["mm", "毫米"], ["cm", "厘米"], ["nm", "纳米"], ["ns", "纳秒"], ["ms", "毫秒"],
    ["mA", "毫安"], ["mL", "毫升"], ["mg", "毫克"], ["eV", "电子伏"], ["°C", "摄氏度"], ["Ah", "安时"], ["GB", "吉字节"], ["Ω", "欧"], ["J", "焦"], ["W", "瓦"], ["V", "伏"], ["A", "安"], ["N", "牛"], ["C", "库"], ["m", "米"], ["s", "秒"], ["g", "克"]];
  const UNIT_RE = new RegExp("(\\d)\\s*(" + UNIT_WORDS.map(([u]) => u.replace(/[.*+?^${}()|[\]\\/]/g, "\\$&")).join("|") + ")(?![A-Za-z²³])", "g"), UNIT_MAP = Object.fromEntries(UNIT_WORDS);
  function labWords(v) { return String(v).replace(UNIT_RE, (m, d, u) => d + " " + UNIT_MAP[u]).replace(/\s*[／/]\s*(?=[\d-−])/g, "，").replace(/\s*→\s*/g, " 变成 ").replace(/±/g, "正负").replace(/π/g, "派"); }
  /* the experiment told aloud: what it is, what the picture shows now (a snapshot of it), the laws, the tasks, and the deeper notes */
  function talk() { render(); let pic = ""; try { pic = cvs.width ? cvs.toDataURL("image/png") : ""; } catch (e) { pic = ""; }
    const say = t => talkSentences(t), nums = "一二三四五六七八九十", segs = [{ head: lab.name, pic, lines: say(lab.about) }];
    const last = window.LAB.last || { rows: [], note: ["ok", ""] }, rows = (last.rows || []).filter(r => r && r[0] && r[1]);
    if (rows.length) segs.push({ head: "现在的读数", pic, lines: rows.map(([label, value]) => label + "：" + labWords(value) + "。").concat(last.note && last.note[1] ? say((last.note[0] === "bad" ? "出事了：" : last.note[0] === "warn" ? "注意：" : "") + last.note[1]) : [], ["把上面的数值改一改，再点听讲解，会按新的数值讲。"]) });
    if (lab.laws && lab.laws.length) segs.push({ head: "用到的定律", lines: ["这个实验用到这些定律：" + lab.laws.join("、") + "。", "在实验下面点它们，可以看公式，也能听公式的讲解。"] });
    if (lab.tasks && lab.tasks.length) segs.push({ head: "动手任务", lines: lab.tasks.map((t, i) => "任务" + (nums[i] || i + 1) + "：" + t[0] + (done.has(lab.id + ":" + i) ? "。这一项你已经做到了。" : "。")) });
    const deep = typeof LAB_DEEP !== "undefined" && LAB_DEEP[lab.id];
    if (deep) for (const [k, title] of [["why", "公式从哪来"], ["limits", "这个模型的边界"], ["pro", "专业上怎么做"], ["make", "自己创作"]]) if (deep[k]) segs.push({ head: title, lines: say(deep[k]) });
    return { title: "实验：" + lab.name, segs }; }
  function sync() { document.querySelectorAll("#lab-params [data-k]").forEach(inp => { const v = vals[inp.dataset.k]; if (document.activeElement !== inp && String(inp.value) !== String(v)) inp.value = v; }); document.querySelectorAll("#lab-params [data-n]").forEach(inp => { const v = vals[inp.dataset.n]; if (document.activeElement !== inp) inp.value = typeof v === "number" ? +v.toPrecision(10) : v; }); }
  function changed() { render(); check(); }
  let demo = null;
  function startDemo(q, b) { demo = { q, b, t0: performance.now(), from: vals[q[0]], still: matchMedia("(prefers-reduced-motion: reduce)").matches }; b.textContent = "停止演示"; b.setAttribute("aria-pressed", "true");
    if (demo.still) demo.timer = setInterval(() => demoStep(performance.now()), 900); else demo.raf = requestAnimationFrame(demoStep); }
  function demoStep(now) { if (!demo) return; if (!$("lab").classList.contains("on")) return stopDemo(true);
    const q = demo.q, ph = ((now - demo.t0) % 7000) / 7000, tri = ph < 0.5 ? ph * 2 : 2 - ph * 2, eased = (1 - Math.cos(Math.PI * tri)) / 2;
    let v = q[2] + (q[3] - q[2]) * eased; if (q[4]) v = Math.round(v / q[4]) * q[4]; vals[q[0]] = labSnap(q, +v.toFixed(6)); sync(); render();   /* the tasks are not checked: watching is not doing */
    if (!demo.still) demo.raf = requestAnimationFrame(demoStep); }
  function stopDemo(restore, keepValue) { if (!demo) return; cancelAnimationFrame(demo.raf); clearInterval(demo.timer); const d = demo; demo = null;
    if (d.b && d.b.isConnected) { d.b.textContent = "自动演示"; d.b.setAttribute("aria-pressed", "false"); }
    if (restore && !keepValue) { vals[d.q[0]] = d.from; sync(); render(); } }

  /* ---- scenes: the ones that come with the experiment, and the user's own ---- */
  function snapshot() { const o = {}; for (const k in vals) if (k[0] !== "_" && typeof vals[k] !== "function") o[k] = vals[k]; return JSON.parse(JSON.stringify(o)); }
  function scenes() { const box = $("lab-scenes"); box.textContent = ""; const own = mine[lab.id] || [];
    for (const [name, v] of lab.scenes || []) { const b = el("button", "ghost", name); b.type = "button"; b.onclick = () => { if (lab.applyScene) lab.applyScene(vals, v); else Object.assign(vals, JSON.parse(JSON.stringify(v))); if (lab.dyn) build(); else { sync(); render(); arm(); } start = performance.now(); }; box.append(b); }
    own.forEach(([name, v], i) => { const g = el("span", "lab-mine"), b = el("button", "ghost", name), x = el("button", "ghost", "×"); b.type = x.type = "button"; b.title = "我保存的场景"; x.setAttribute("aria-label", "删除我保存的场景：" + name);
      b.onclick = () => { for (const k in vals) if (k[0] !== "_") delete vals[k]; Object.assign(vals, JSON.parse(JSON.stringify(v))); defaults(); if (lab.dyn) build(); else { sync(); render(); arm(); } }; x.onclick = () => { own.splice(i, 1); mine[lab.id] = own; store.set("fanyi-lab-scenes", mine); scenes(); }; g.append(b, x); box.append(g); });
    $("lab-scene-row").hidden = !((lab.scenes || []).length + own.length); }
  $("lab-save").onclick = () => { const inp = $("lab-save-name"), name = inp.value.trim() || "我的场景 " + ((mine[lab.id] || []).length + 1); (mine[lab.id] = mine[lab.id] || []).push([name.slice(0, 20), snapshot()]); if (mine[lab.id].length > 12) mine[lab.id].shift(); store.set("fanyi-lab-scenes", mine); inp.value = ""; scenes(); $("lab-saved").textContent = "已保存。它会出现在上面的“场景”里。"; setTimeout(() => { $("lab-saved").textContent = ""; }, 4000); };

  /* ---- tasks ---- */
  function tasks() { const box = $("lab-tasks"); box.textContent = ""; (lab.tasks || []).forEach(([text], i) => { const li = el("li", done.has(lab.id + ":" + i) ? "done" : "", text); li.dataset.i = i; box.append(li); }); $("lab-task-card").hidden = !(lab.tasks || []).length; }
  /* A task counts only when the user's own change makes it come true: one that is already true when an
     experiment or a ready-made scene is opened has to be left and reached again. */
  let armed = new Set();
  const holds = test => { try { return test(vals) === true; } catch (e) { return false; } };
  function arm() { armed = new Set(); (lab.tasks || []).forEach(([, test], i) => { if (!holds(test)) armed.add(i); }); }
  function check() { let fresh = false; (lab.tasks || []).forEach(([, test], i) => { const key = lab.id + ":" + i, ok = holds(test); if (!ok) { armed.add(i); return; } if (done.has(key) || !armed.has(i)) return; done.add(key); fresh = true; });
    if (fresh) { store.set("fanyi-lab-done", [...done]); tasks(); menu(); } }

  /* ---- drawing ---- */
  let nodes = [], lastNote = "";
  function point(e) { const r = cvs.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top, r.width, r.height]; }
  let held = false;
  cvs.addEventListener("pointerdown", e => { const [x, y, w, h] = point(e);
    if (lab.drag) { held = true; try { cvs.setPointerCapture(e.pointerId); } catch (err) { /* older browsers */ } lab.drag(x, y, w, h, vals); }
    else if (lab.click) lab.click(x, y, w, h, vals);
    else { const hit = (vals._hit || []).find(q => x >= q.x && x <= q.x + q.w && y >= q.y && y <= q.y + q.h); if (!hit) return; hit.fn(); }
    e.preventDefault(); sync(); changed(); });
  cvs.addEventListener("pointermove", e => { if (!held) return; const [x, y, w, h] = point(e); lab.drag(x, y, w, h, vals); sync(); changed(); });
  for (const ev of ["pointerup", "pointercancel", "pointerleave"]) cvs.addEventListener(ev, () => { held = false; });
  function render() { if (!$("lab").classList.contains("on")) return;   /* hidden: nothing to draw, and measuring would force a layout */
    const W = cvs.clientWidth; if (!W) return; const tall = ["cpu", "balance", "adder", "logic", "sandbox", "gravity", "neuron", "regression", "pc", "exosuit", "chip", "phone", "satellite", "humanoid"].includes(lab.id), H = Math.round(tall ? Math.min(480, Math.max(320, W * 0.62)) : Math.min(440, Math.max(260, W * 0.5))), dpr = window.devicePixelRatio || 1;
    if (cvs.width !== Math.round(W * dpr) || cvs.height !== Math.round(H * dpr)) { cvs.style.height = H + "px"; cvs.width = Math.round(W * dpr); cvs.height = Math.round(H * dpr); }
    const c = cvs.getContext("2d"); c.setTransform(dpr, 0, 0, dpr, 0, 0); c.clearRect(0, 0, W, H); c.font = "13px system-ui,-apple-system,'PingFang SC','Microsoft YaHei',sans-serif"; c.lineWidth = 1; c.lineCap = "butt"; c.textAlign = "left"; c.globalAlpha = 1; c.setLineDash([]);
    const K = { ink: css("--ink"), muted: css("--muted"), line: css("--line"), accent: css("--accent"), soft: css("--soft"), panel: css("--panel"), bad: css("--danger") || "#d64541", good: "#2f9e6b", hot: "#e0723a", blue: "#3b6fd4" };
    vals._hit = []; let res; try { res = lab.draw(c, W, H, vals, (performance.now() - start) / 1000, K); } catch (e) { res = out([["状态", "这组数值算不出来"]], "bad", "这组数值超出了这个模型能算的范围，请改回一个合理的值，或按“恢复默认”。"); }
    const box = $("lab-out"); if (nodes.length !== res.length) { box.textContent = ""; nodes = res.map(() => { const d = el("div"), b = el("b"), s = el("span"); d.append(b, s); box.append(d); return [b, s]; }); }
    res.forEach(([label, value], i) => { if (nodes[i][0].textContent !== value) nodes[i][0].textContent = value; if (nodes[i][1].textContent !== label) nodes[i][1].textContent = label; });
    const note = res.note || ["ok", ""], sig = note[0] + note[1]; if (sig !== lastNote) { lastNote = sig; const n = $("lab-note"); n.className = "lab-note " + note[0]; n.textContent = ""; n.append(el("b", "", note[0] === "bad" ? "出事了" : note[0] === "warn" ? "注意" : "正常"), el("span", "", note[1])); n.hidden = !note[1]; }
    window.LAB.last = { rows: res, note }; }
  function loop() { if (lab.animated && $("lab").classList.contains("on") && !document.hidden) { if (matchMedia("(prefers-reduced-motion: reduce)").matches) { /* still picture only */ } else { render(); const now = performance.now(); if (now - lastTask > 700) { lastTask = now; check(); } } } raf = requestAnimationFrame(loop); }

  window.LAB = { render, words: labWords, snap: snapshot, has3d, open(id) { return open(id); }, get current() { return lab; }, get values() { return vals; }, last: null,
    forLaw(name) { return LABS.filter(l => l.laws.includes(name)).map(l => [l.id, l.name]); },
    name(id) { const l = LABS.find(x => x.id === id); return l ? l.name : id; },
    forProduct(name) { return (LAB_PRODUCTS[name] || []).map(id => LABS.find(l => l.id === id)).filter(Boolean).map(l => [l.id, l.name]); },
    describe() { const set = params().map(q => q[1] + "：" + (Array.isArray(q[2]) ? q[2][vals[q[0]]] : vals[q[0]] + (q[2] === "text" ? "" : " " + q[6]))).join("；"), L = window.LAB.last; return { name: lab.name, settings: set, readings: L ? L.rows.map(r => r[1] + " " + r[0]).join("；") : "", note: L ? L.note[1] : "" }; } };
  $("lab-list").onchange = null; addEventListener("resize", render); document.addEventListener("click", e => { if (e.target.closest('[data-go="lab"]')) setTimeout(render, 30); });
  const first = store.get("fanyi-lab-last", ""); if (!open(first)) open(LABS[0].id); loop();
  if (typeof window.onLabReady === "function") window.onLabReady();
})();
