/* Gestures: a camera sees the hand and the app is steered without touching it.
   The hand is found by MediaPipe's hand tracker (vendor/mediapipe), run here on the device: the picture never leaves it.
     pinch (thumb and index finger together) and drag    turn the 3D model in the glasses
     both hands pinching, pulled apart or together        bring it nearer or farther
     while putting it together step by step: pinch        pick up the next part; bring it down and let go to put it on
     open hand held still for a second                    pause or go on with what is being explained
     a quick wave to the left / to the right              next step / step back (cooking with greasy hands too)
   handStep() turns what the camera saw into these, with no page needed (the tests feed it made-up hands); the rest
   opens the camera, draws the little picture of what it sees and does what the hand asked. */

const HAND_BONES = [[0, 1], [1, 2], [2, 3], [3, 4], [0, 5], [5, 6], [6, 7], [7, 8], [5, 9], [9, 10], [10, 11], [11, 12], [9, 13], [13, 14], [14, 15], [15, 16], [13, 17], [17, 18], [18, 19], [19, 20], [0, 17]];
const HAND_TUNE = { pinchIn: 0.32, pinchOut: 0.46, reach: 1.1, lost: 260, swipe: 0.22, swipeMs: 420, palmMs: 1000, palmStill: 0.05, down: 0.2, cool: 900 };

/* one hand, measured: landmarks are [x, y, z] with x, y from 0 to 1 across the picture (x already turned the way the
   person sees it), z on the scale of x. Sizes are measured against the palm, so near and far hands count the same. */
function handLook(lm, aspect = 4 / 3) {
  const P = i => [lm[i][0] * aspect, lm[i][1], (lm[i][2] || 0) * aspect], d = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]);
  const w = P(0), s = Math.max(1e-4, d(w, P(9)));
  const out = [[8, 6], [12, 10], [16, 14], [20, 18]].filter(([t, j]) => d(P(t), w) > d(P(j), w) * 1.12).length;
  const pinch = d(P(4), P(8)) / s, reach = d(P(8), w) / s;
  const palm = [0, 5, 9, 13, 17].reduce((a, i) => [a[0] + lm[i][0] / 5, a[1] + lm[i][1] / 5], [0, 0]);
  return { s, pinch, reach, open: out === 4 && pinch > 0.6, palm, pt: [(lm[4][0] + lm[8][0]) / 2, (lm[4][1] + lm[8][1]) / 2] };
}

function handMind() { return { tracks: [], next: 1, grip: null, both: 0, cool: 0, palmV: 0 }; }

/* what the hands did since the last picture: a list of {type: ...} for the page to carry out.
   ctx.grab: putting it together, and a next part to pick up;  ctx.aspect: the picture's width over its height */
function handStep(st, hands, t, ctx = {}) {
  const T = HAND_TUNE, acts = [], aspect = ctx.aspect || 4 / 3;
  /* the hands of this picture matched to the ones of the last pictures, by where the palm is */
  const seen = (hands || []).map(h => ({ ...handLook(h.lm || h, aspect) })), used = new Set();
  for (const h of seen) { let best = null, bd = 0.3;
    for (const tr of st.tracks) { if (used.has(tr)) continue; const dd = Math.hypot(tr.palm[0] - h.palm[0], tr.palm[1] - h.palm[1]); if (dd < bd) { bd = dd; best = tr; } }
    if (!best) { best = { id: st.next++, pin: false, inN: 0, outN: 0, spt: h.pt.slice(), hist: [], openT: 0, openAt: null, openDone: false, notOpen: 0 }; st.tracks.push(best); }
    used.add(best); Object.assign(best, { palm: h.palm, look: h, t }); for (let j = 0; j < 2; j++) best.spt[j] += (h.pt[j] - best.spt[j]) * 0.55;
    /* a pinch counts once it has held two pictures running, and ends the same way: a flicker of the tracker is not a pinch */
    const can = h.pinch < T.pinchIn && h.reach > T.reach;   /* a fist has the thumb on the index finger too, but that finger curled in */
    if (!best.pin) { best.inN = can ? best.inN + 1 : 0; if (best.inN >= 2) { best.pin = true; best.outN = 0; best.spt = h.pt.slice(); } }
    else { best.outN = h.pinch > T.pinchOut ? best.outN + 1 : 0; if (best.outN >= 2) best.pin = false; } }
  st.tracks = st.tracks.filter(tr => t - tr.t <= T.lost);           /* a hand gone from the picture is let go */
  const pins = st.tracks.filter(tr => tr.pin);
  const letGo = () => { const g = st.grip; if (!g) return; st.grip = null; st.cool = t + 500;
    if (g.mode === "grab") acts.push(g.v >= 0.5 ? { type: "place" } : { type: "drop" }); else acts.push({ type: "release" }); };
  if (pins.length >= 2) {                                             /* both hands: nearer or farther */
    if (st.grip && st.grip.mode === "grab") { st.grip = null; acts.push({ type: "drop" }); } else st.grip = null;
    const [a, b] = pins, dist = Math.hypot((a.spt[0] - b.spt[0]) * aspect, a.spt[1] - b.spt[1]);
    if (st.both) { const f = st.both / Math.max(1e-3, dist); if (Math.abs(f - 1) > 0.002) acts.push({ type: "zoom", f }); } else acts.push({ type: "both" });
    st.both = dist; st.cool = t + 500;
  } else if (pins.length === 1) {
    st.both = 0; const tr = pins[0];
    if (st.grip && st.grip.id !== tr.id) letGo();
    if (!st.grip) { st.grip = { id: tr.id, mode: ctx.grab ? "grab" : "turn", y0: tr.spt[1], last: tr.spt.slice(), v: 0 }; acts.push({ type: "start", grab: !!ctx.grab }); if (ctx.grab) acts.push({ type: "hold", v: 0 }); }
    else { const g = st.grip, dx = tr.spt[0] - g.last[0], dy = tr.spt[1] - g.last[1]; g.last = tr.spt.slice();
      if (g.mode === "grab") { if (Math.abs(dx) > 1e-4) acts.push({ type: "turn", dx, dy: 0 }); const v = Math.max(0, Math.min(1, (tr.spt[1] - g.y0) / T.down)); if (Math.abs(v - g.v) > 0.01) { g.v = v; acts.push({ type: "hold", v }); } }
      else if (Math.abs(dx) > 1e-4 || Math.abs(dy) > 1e-4) acts.push({ type: "turn", dx, dy }); }
    st.cool = t + 500;
  } else { st.both = 0; letGo(); }
  /* the open hand: held still it pauses or goes on, waved it turns the page; only while nothing is pinched */
  st.palmV = 0;
  const main = st.tracks.filter(tr => tr.t === t).sort((a, b) => b.look.s - a.look.s)[0];
  for (const tr of st.tracks) if (tr !== main) { tr.hist = []; tr.openT = 0; }
  if (main && !pins.length) {
    main.hist.push([t, main.palm[0], main.palm[1]]); main.hist = main.hist.filter(h => t - h[0] <= T.swipeMs);
    let swiped = 0;
    if (t >= st.cool) for (const h of main.hist) { const dx = main.palm[0] - h[1], dy = main.palm[1] - h[2];
      if (t - h[0] >= 90 && Math.abs(dx) >= T.swipe && Math.abs(dx) >= 2 * Math.abs(dy)) { swiped = dx < 0 ? -1 : 1; break; } }
    if (swiped) { acts.push({ type: swiped < 0 ? "next" : "prev" }); st.cool = t + T.cool; main.hist = []; main.openT = 0; main.openDone = true; }
    else if (main.look.open) { main.notOpen = 0;
      if (!main.openT || !main.openAt || Math.hypot(main.palm[0] - main.openAt[0], main.palm[1] - main.openAt[1]) > T.palmStill) { main.openT = t; main.openAt = main.palm.slice(); }
      const v = (t - main.openT) / T.palmMs; if (!main.openDone) { st.palmV = Math.min(1, v); if (v >= 1 && t >= st.cool) { main.openDone = true; acts.push({ type: "toggle" }); } } }
    else if (++main.notOpen >= 3) { main.openT = 0; main.openDone = false; }
  }
  return acts;
}

/* ---------------------------------------------------------------- the page: camera, little picture, what it does */
const HAND = { on: false, want: false, hold: null, st: null, lm: null, mirror: true, say: "", t: 0, vt: -1, raf: 0, hands: [] };
const HAND_V = "?v=1.2.3", HAND_DIR = "/vendor/mediapipe/";

async function handModel() {
  if (HAND.lm) return HAND.lm;
  const { HandLandmarker } = await import(HAND_DIR + "vision_bundle.mjs" + HAND_V);
  const files = { wasmLoaderPath: HAND_DIR + "vision_wasm_internal.js" + HAND_V, wasmBinaryPath: HAND_DIR + "vision_wasm_internal.wasm" + HAND_V };
  const opts = delegate => ({ baseOptions: { modelAssetPath: HAND_DIR + "hand_landmarker.task" + HAND_V, delegate }, runningMode: "VIDEO", numHands: 2,
    minHandDetectionConfidence: 0.6, minHandPresenceConfidence: 0.6, minTrackingConfidence: 0.5 });
  try { HAND.lm = await HandLandmarker.createFromOptions(files, opts("GPU")); } catch (e) { HAND.lm = await HandLandmarker.createFromOptions(files, opts("CPU")); }
  return HAND.lm;
}
async function handCams() { try { return (await navigator.mediaDevices.enumerateDevices()).filter(d => d.kind === "videoinput"); } catch (e) { return []; } }
async function handCamera() {
  const id = load("hand.cam"), size = { width: { ideal: 640 }, height: { ideal: 480 }, frameRate: { ideal: 30 } };
  try { return await navigator.mediaDevices.getUserMedia({ video: id ? { ...size, deviceId: { exact: id } } : { ...size, facingMode: "user" } }); }
  catch (e) { if (id && (e.name === "OverconstrainedError" || e.name === "NotFoundError")) { save("hand.cam", ""); return navigator.mediaDevices.getUserMedia({ video: { ...size, facingMode: "user" } }); } throw e; }
}
/* the picture as the person sees themselves: a camera facing them is shown (and read) the other way round */
function handMirror(track) { const s = (track.getSettings && track.getSettings()) || {};
  return s.facingMode ? s.facingMode !== "environment" : !/back|rear|environment|后置|xreal|glass|眼镜/i.test(track.label || ""); }

function handSay(text, act) { HAND.say = text; if (act) HAND.sayAt = performance.now(); const p = document.getElementById("hand-say"); if (p) p.textContent = text; const st = document.getElementById("hand-st"); if (st && HAND.on) st.textContent = text; }
function handButtons() {
  for (const [id, on, off] of [["glp-hand", "关掉手势", "用手势控制"], ["talk-hand", "关掉手势", "手势"], ["hand-go", "关掉手势控制", "打开手势控制"]]) {
    const b = document.getElementById(id); if (!b) continue; b.textContent = HAND.want ? on : off; b.setAttribute("aria-pressed", HAND.want ? "true" : "false"); if (window.icons) icons(b.parentNode || b); }
}
function handPanel() {
  let c = document.getElementById("hand"); if (c) return c;
  c = el("div", "hand"); c.id = "hand"; c.setAttribute("role", "region"); c.setAttribute("aria-label", "手势控制");
  const cv = el("canvas"); cv.id = "hand-cv"; cv.width = 240; cv.height = 180; cv.setAttribute("aria-hidden", "true");
  const say = el("p", "hand-say", HAND.say); say.id = "hand-say"; say.setAttribute("role", "status"); say.setAttribute("aria-live", "polite");
  const bar = el("div", "hand-bar"), sw = el("button", "ghost", "换摄像头"), off = el("button", "ghost", "关掉");
  sw.type = off.type = "button"; sw.id = "hand-switch"; off.id = "hand-off"; sw.hidden = true;
  sw.onclick = () => handSwitch(); off.onclick = () => handOff(); bar.append(sw, off); c.append(cv, say, bar); document.body.append(c); if (window.icons) icons(c); return c;
}
async function handOn() {
  HAND.want = true; handButtons(); if (HAND.on) return; handPanel();
  if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) { handSay("这里打不开摄像头（浏览器不支持）。"); return; }
  handSay("正在打开摄像头…"); let cam;
  try { cam = await handCamera(); } catch (e) {
    handSay(e && e.name === "NotAllowedError" ? "没有允许使用摄像头。请在弹出的提示里点“允许”，或在系统设置里给 fanyi 打开摄像头权限，再点一次。" :
      e && (e.name === "NotFoundError" || e.name === "OverconstrainedError") ? "没找到摄像头。电脑上请接一个摄像头再试。" : "摄像头打不开：" + ((e && e.message) || e) + "。");
    HAND.want = false; handButtons(); return; }
  if (!HAND.want) { cam.getTracks().forEach(x => x.stop()); return; }
  const v = HAND.video || (HAND.video = Object.assign(document.createElement("video"), { muted: true, playsInline: true, autoplay: true }));
  v.setAttribute("playsinline", ""); v.srcObject = cam; HAND.cam = cam; const track = cam.getVideoTracks()[0]; HAND.mirror = handMirror(track);
  try { await v.play(); } catch (e) { /* plays once there is a picture */ }
  handSay("正在载入认手的模型（第一次要几秒）…");
  try { await handModel(); } catch (e) { handSay("认手的模型没能载入：" + ((e && e.message) || e) + "。"); handStopCam(); HAND.want = false; handButtons(); return; }
  if (!HAND.want) { handStopCam(); return; }
  HAND.on = true; HAND.st = handMind(); HAND.hold = null; HAND.vt = -1; wakeKeep("hand", true);
  handSay("抬起手，对着摄像头。" + handHelp()); handCamList(); HAND.raf = requestAnimationFrame(handLoop);
  if (!HAND.vis) { HAND.vis = true; document.addEventListener("visibilitychange", () => { if (document.hidden && HAND.on) { handStopCam(); HAND.on = false; } else if (!document.hidden && HAND.want && !HAND.on) handOn(); }); }
}
function handStopCam() { cancelAnimationFrame(HAND.raf); if (HAND.cam) HAND.cam.getTracks().forEach(x => x.stop()); HAND.cam = null; if (HAND.video) HAND.video.srcObject = null; }
function handOff() { HAND.want = false; HAND.on = false; handStopCam(); if (HAND.hold !== null) { HAND.hold = null; handPush(); } wakeKeep("hand", false); const c = document.getElementById("hand"); if (c) c.remove(); handButtons(); const st = document.getElementById("hand-st"); if (st) st.textContent = ""; }
function handToggle() { if (HAND.want) handOff(); else handOn(); }
async function handSwitch() {
  const list = await handCams(); if (list.length < 2) return; const now = HAND.cam && HAND.cam.getVideoTracks()[0], id = now && now.getSettings ? now.getSettings().deviceId : "";
  const k = list.findIndex(d => d.deviceId === id), nx = list[(k + 1) % list.length]; save("hand.cam", nx.deviceId);
  const pick = document.getElementById("hand-cam-pick"); if (pick) pick.value = nx.deviceId;
  HAND.on = false; handStopCam(); handOn();
}
async function handCamList() {
  const list = await handCams(), sw = document.getElementById("hand-switch"); if (sw) sw.hidden = list.length < 2;
  const pick = document.getElementById("hand-cam-pick"); if (!pick) return; const keep = load("hand.cam");
  pick.textContent = ""; pick.append(new Option("默认摄像头（手机上用前置的）", ""));
  list.forEach((d, i) => pick.append(new Option((d.label || "摄像头 " + (i + 1)) + (/xreal|glass|眼镜/i.test(d.label || "") ? "（眼镜）" : ""), d.deviceId)));
  pick.value = list.some(d => d.deviceId === keep) ? keep : "";
}
function handHelp() {
  const t = typeof TALK !== "undefined" && TALK.on, g = typeof GLASS !== "undefined" && GLASS.on && GLASS.view && glassLabOn();
  return (g ? "捏住拖动：转眼镜里的模型；两只手捏住拉开：拉近。" : "") + (t && TALK.asm ? "捏住：抓起下一个零件，往下放、松开就装上。" : "") +
    (t ? "张开手掌停一秒：暂停或继续；手往左一挥：下一步，往右一挥：上一步。" : g ? "" : "打开“听讲解”、菜谱的一步步做，或眼镜里的 3D 实验，就能用手势了。");
}
/* putting it together: a next part to pick up (not the last step, that one only starts it) */
function handCanGrab() { return typeof TALK !== "undefined" && TALK.on && !!TALK.asm && TALK.i + 1 < TALK.segs.length - 2; }
function handPush() { if (typeof GLASS !== "undefined" && GLASS.on && typeof TALK !== "undefined" && TALK.on) glassTalk(GLASS.tline || ""); }
const handSayA = text => handSay(text, true);
function handDo(a) {
  const talk = typeof TALK !== "undefined" && TALK.on, g = typeof GLASS !== "undefined" && GLASS.on && GLASS.view && glassLabOn(), name = () => { const s = TALK.segs[TALK.i + 1]; return (s && s.head || "下一个零件").replace(/^第 \d+ 步：/, ""); };
  if (a.type === "turn") { if (g) glassTurn(v => { v.yaw -= a.dx * 5; v.pitch += a.dy * 4; }); }
  else if (a.type === "zoom") { if (g) glassTurn(v => { v.zoom *= a.f; }); }
  else if (a.type === "both") handSayA(g ? "两只手捏住了：拉开拉近，合拢拉远。" : "两只手捏住了。");
  else if (a.type === "start") handSayA(a.grab ? "抓起了：" + name() + "。往下放，松开就装上。" : g ? "捏住了：拖动转模型。" : "捏住了。");
  else if (a.type === "hold") { HAND.hold = a.v; handPush(); }
  else if (a.type === "place") { HAND.hold = null; if (talk && TALK.asm) { handSayA("装上了：" + name() + "。"); talkGo(TALK.i + 1); } }
  else if (a.type === "drop") { HAND.hold = null; handPush(); handSayA("没放到位，零件放回去了。往下放过一半再松开。"); }
  else if (a.type === "release") handSayA("松开了。");
  else if (a.type === "next" || a.type === "prev") {
    if (!talk) { handSayA("现在没有在讲解，挥手翻步用不上。" + handHelp()); return; }
    const k = TALK.i + (a.type === "next" ? 1 : -1);
    if (k < 0 || k >= TALK.segs.length) { handSayA(k < 0 ? "已经是第一步了。" : "已经是最后一步了。"); return; }
    handSayA(a.type === "next" ? "下一步。" : "上一步。"); talkGo(k); }
  else if (a.type === "toggle") { if (!talk) { handSayA("现在没有在讲解。" + handHelp()); return; } const was = TALK.wait; talkToggle(); handSayA(was ? "接着讲。" : "暂停了。想接着讲：先放下手，再张开手掌停一秒。"); }
}
function handLoop() {
  if (!HAND.on) return; HAND.raf = requestAnimationFrame(handLoop);
  const v = HAND.video, now = performance.now(); if (!v || v.readyState < 2 || !v.videoWidth || now - HAND.t < 45 || v.currentTime === HAND.vt) return;
  HAND.t = now; HAND.vt = v.currentTime; let r;
  try { r = HAND.lm.detectForVideo(v, now); } catch (e) { handSay("认手时出错了：" + ((e && e.message) || e) + "。"); HAND.on = false; handStopCam(); return; }
  const hands = (r && r.landmarks || []).map(lm => lm.map(p => [HAND.mirror ? 1 - p.x : p.x, p.y, p.z || 0]));
  if (!hands.length !== !HAND.hands.length) HAND.owe = true;
  if (HAND.owe && now - (HAND.sayAt || 0) > 2500) { HAND.owe = false; handSay(hands.length ? "看到手了。" + handHelp() : "没看到手。把手抬到摄像头前面。"); }
  HAND.hands = hands;
  for (const a of handStep(HAND.st, hands, now, { aspect: v.videoWidth / v.videoHeight, grab: handCanGrab() })) handDo(a);
  handDraw();
}
/* the little picture: what the camera sees, the hand drawn over it, the pinch and the held-open palm marked */
function handDraw() {
  const cv = document.getElementById("hand-cv"), v = HAND.video; if (!cv || !v) return; const x = cv.getContext("2d"), W = cv.width, H = cv.height;
  x.save(); if (HAND.mirror) { x.translate(W, 0); x.scale(-1, 1); } try { x.drawImage(v, 0, 0, W, H); } catch (e) { x.fillStyle = "#000"; x.fillRect(0, 0, W, H); } x.restore();
  x.fillStyle = "rgba(0,0,0,.25)"; x.fillRect(0, 0, W, H);
  const st = HAND.st;
  for (const lm of HAND.hands) {
    const tr = st && st.tracks.find(t => Math.hypot(t.palm[0] - [0, 5, 9, 13, 17].reduce((a, i) => a + lm[i][0] / 5, 0), t.palm[1] - [0, 5, 9, 13, 17].reduce((a, i) => a + lm[i][1] / 5, 0)) < 0.02), pin = tr && tr.pin;
    x.lineWidth = 2; x.strokeStyle = pin ? "#f0c060" : "#7fe0c0"; x.beginPath(); for (const [a, b] of HAND_BONES) { x.moveTo(lm[a][0] * W, lm[a][1] * H); x.lineTo(lm[b][0] * W, lm[b][1] * H); } x.stroke();
    x.fillStyle = "#e9f1ee"; for (const p of lm) { x.beginPath(); x.arc(p[0] * W, p[1] * H, 2, 0, 7); x.fill(); }
    if (pin) { x.fillStyle = "#f0c060"; x.beginPath(); x.arc(tr.spt[0] * W, tr.spt[1] * H, 7, 0, 7); x.fill(); }
  }
  if (st && st.palmV > 0.05 && HAND.hands.length) { const main = st.tracks.filter(t => t.t === HAND.t).sort((a, b) => b.look.s - a.look.s)[0];
    if (main) { x.strokeStyle = "#9fe0c6"; x.lineWidth = 4; x.beginPath(); x.arc(main.palm[0] * W, main.palm[1] * H, 20, -Math.PI / 2, -Math.PI / 2 + st.palmV * Math.PI * 2); x.stroke(); } }
  if (HAND.hold !== null) { x.fillStyle = "rgba(240,192,96,.9)"; x.fillRect(W - 10, H * (1 - HAND.hold), 6, H * HAND.hold); }
}
