/* The gestures, without a camera: made-up hands (fist, pinch, open palm) are moved through the pictures and what
   lab_hand.js makes of them is checked.   Usage: node hand_harness.js <fanyi dir>   (prints "hand ok" or what went wrong) */
const fs = require("fs"), path = require("path");
const src = fs.readFileSync(path.join(process.argv[2], "lab_hand.js"), "utf8");
const { handLook, handMind, handStep, HAND_TUNE } = new Function(src + "\nreturn { handLook, handMind, handStep, HAND_TUNE };")();

/* a right hand held up, palm to the camera: the wrist at (x, y), s the length of the palm in picture units */
function hand(x, y, shape = "open", s = 0.18) {
  const P = (dx, dy) => [x + dx * s, y + dy * s, 0], lm = new Array(21);
  lm[0] = P(0, 0); lm[1] = P(-0.3, -0.3); lm[2] = P(-0.5, -0.5); lm[3] = P(-0.65, -0.7);
  const mcp = { 5: [-0.25, -0.95], 9: [0, -1], 13: [0.22, -0.92], 17: [0.42, -0.8] };
  for (const [m, [mx, my]] of Object.entries(mcp)) { const i = +m; lm[i] = P(mx, my);
    if (shape === "open") { lm[i + 1] = P(mx, my - 0.4); lm[i + 2] = P(mx, my - 0.65); lm[i + 3] = P(mx, my - 0.85); }
    else { lm[i + 1] = P(mx, my - 0.35); lm[i + 2] = P(mx + 0.02, my - 0.15); lm[i + 3] = P(mx + 0.02, my + 0.35); } }   // curled in
  if (shape === "open") lm[4] = P(-0.78, -0.85);
  else if (shape === "fist") lm[4] = P(-0.2, -0.62);                // the thumb laid over the curled fingers
  else if (shape === "pinch") { lm[6] = P(-0.3, -1.35); lm[7] = P(-0.45, -1.42); lm[8] = P(-0.58, -1.3); lm[3] = P(-0.6, -1.0); lm[4] = P(-0.55, -1.25); }
  return lm;
}
const fails = [];
const check = (name, ok, more) => { if (!ok) fails.push(name + (more === undefined ? "" : " " + JSON.stringify(more))); };
/* runs a list of [hands, ms] pictures, 50 ms apart unless said, and gathers what was done */
function run(frames, ctx = {}) { const st = handMind(), acts = []; let t = 1000;
  for (const f of frames) { const [hs, dt] = Array.isArray(f) && f.length === 2 && typeof f[1] === "number" ? f : [f, 50]; t += dt; for (const a of handStep(st, hs, t, ctx)) acts.push(a); }
  return { st, acts, types: acts.map(a => a.type) }; }
const many = (n, f) => Array.from({ length: n }, (_, i) => f(i));
const count = (r, type) => r.types.filter(x => x === type).length;

// what one hand looks like
const o = handLook(hand(0.5, 0.8, "open")), p = handLook(hand(0.5, 0.8, "pinch")), f = handLook(hand(0.5, 0.8, "fist"));
check("an open hand is open", o.open && o.pinch > 0.6, o);
check("a pinch is a pinch", p.pinch < HAND_TUNE.pinchIn && p.reach > HAND_TUNE.reach && !p.open, p);
check("a fist is not a pinch, though the thumb lies on the finger", f.pinch < HAND_TUNE.pinchIn && f.reach < HAND_TUNE.reach && !f.open, f);
check("near and far hands measure the same", Math.abs(handLook(hand(0.5, 0.8, "pinch", 0.09)).pinch - p.pinch) < 1e-6);

// a fist held, a hand coming into view from below: nothing happens
let r = run(many(20, () => [hand(0.5, 0.8, "fist")]));
check("a fist does nothing", r.acts.length === 0, r.types);
r = run(many(12, i => [hand(0.5, 1.1 - i * 0.04, "open")]));
check("a hand raised into view is not a wave", !r.types.some(x => x === "next" || x === "prev"), r.types);

// a pinch for one picture is a flicker, not a pinch
r = run([[hand(0.5, 0.8)], [hand(0.5, 0.8, "pinch")], [hand(0.5, 0.8)], [hand(0.5, 0.8)]]);
check("one picture of a pinch is ignored", !r.types.includes("start"), r.types);

// pinch and drag: turns; let go: released
r = run([...many(3, () => [hand(0.5, 0.8)]), ...many(12, i => [hand(0.5 + i * 0.02, 0.8, "pinch")]), ...many(4, () => [hand(0.72, 0.8)])]);
const dx = r.acts.filter(a => a.type === "turn").reduce((a, b) => a + b.dx, 0);
check("pinch and drag to the right turns it that way", count(r, "start") === 1 && dx > 0.12 && dx < 0.25 && count(r, "release") === 1, { types: r.types, dx });
check("dragging sideways hardly tips it", Math.abs(r.acts.filter(a => a.type === "turn").reduce((a, b) => a + b.dy, 0)) < 0.01);

// putting it together: pinch picks the part up, down and let go puts it on; let go too high puts it back
const down = (to, after = []) => run([...many(3, () => [hand(0.5, 0.6)]), ...many(10, i => [hand(0.5, 0.6 + to * i / 9, "pinch")]), ...after], { grab: true });
r = down(0.25, many(4, () => [hand(0.5, 0.85)]));
const holds = r.acts.filter(a => a.type === "hold").map(a => a.v);
check("picked up, brought down, put on", r.acts.find(a => a.type === "start").grab && holds[0] === 0 && holds.at(-1) >= 0.95 && holds.every((v, i) => !i || v >= holds[i - 1]) && count(r, "place") === 1 && !r.types.includes("drop"), { types: r.types, holds });
r = down(0.05, many(4, () => [hand(0.5, 0.65)]));
check("let go too high: the part goes back", count(r, "drop") === 1 && !r.types.includes("place"), r.types);
r = down(0.25, many(8, () => []));
check("the hand leaves the picture low: the part is put on", count(r, "place") === 1, r.types);
r = down(0.25, many(3, () => [hand(0.5, 0.85, "pinch"), hand(0.2, 0.6, "pinch")]));
check("the second hand pinching puts the part back first", count(r, "drop") === 1 && !r.types.includes("place"), r.types);

// both hands pinching and pulled apart: nearer
r = run([...many(2, () => [hand(0.4, 0.8), hand(0.6, 0.8)]), ...many(12, i => [hand(0.4 - i * 0.015, 0.8, "pinch"), hand(0.6 + i * 0.015, 0.8, "pinch")])]);
const zoom = r.acts.filter(a => a.type === "zoom").reduce((a, b) => a * b.f, 1);
check("pulled apart with both hands: nearer", count(r, "both") === 1 && zoom < 0.75 && !r.types.includes("start"), { types: r.types, zoom });

// an open hand held still: pause once; held on: not again; put down and held up again: go on
r = run([...many(26, () => [hand(0.5, 0.8)]), ...many(40, () => [hand(0.5, 0.8)])]);
check("open hand held still for a second: one pause", count(r, "toggle") === 1, r.types);
r = run([...many(26, () => [hand(0.5, 0.8)]), ...many(4, () => [hand(0.5, 0.8, "fist")]), ...many(26, () => [hand(0.5, 0.8)])]);
check("closed and opened again: goes on", count(r, "toggle") === 2, r.types);
r = run(many(30, i => [hand(0.3 + 0.4 * (i % 2), 0.8)]));
check("a hand that keeps moving does not pause", count(r, "toggle") === 0, r.types);
r = run(many(15, () => [hand(0.5, 0.8)]));
check("held for less than a second: nothing yet", count(r, "toggle") === 0 && r.st.palmV > 0.5 && r.st.palmV < 1, r.st.palmV);

// a wave: left is next, right is back; a slow drift is neither, and one wave is one step
r = run([...many(4, () => [hand(0.7, 0.8)]), ...many(6, i => [hand(0.7 - i * 0.08, 0.8)]), ...many(6, () => [hand(0.3, 0.8)])]);
check("a wave to the left: next", count(r, "next") === 1 && count(r, "prev") === 0 && count(r, "toggle") === 0, r.types);
r = run([...many(4, () => [hand(0.3, 0.8)]), ...many(6, i => [hand(0.3 + i * 0.08, 0.8)])]);
check("a wave to the right: back", count(r, "prev") === 1 && count(r, "next") === 0, r.types);
r = run(many(40, i => [hand(0.7 - i * 0.01, 0.8)]));
check("a slow drift is not a wave", !r.types.some(x => x === "next" || x === "prev"), r.types);
r = run([...many(3, () => [hand(0.7, 0.8)]), ...many(6, i => [hand(0.7 - i * 0.08, 0.8)]), ...many(6, i => [hand(0.3 + i * 0.08, 0.8)])]);
check("the hand coming back right after a wave is not a second one", r.types.filter(x => x === "next" || x === "prev").length === 1, r.types);
r = run([...many(4, () => [hand(0.5, 0.6)]), ...many(6, i => [hand(0.5, 0.6 + i * 0.07)])]);
check("a hand moved down is not a wave", !r.types.some(x => x === "next" || x === "prev"), r.types);

// the picture is wider than tall: distances are measured in the same units both ways
const side = hand(0.5, 0.8, "open").map(q => [0.5 + (q[1] - 0.8), 0.8 - (q[0] - 0.5), 0]);    // the hand turned on its side
check("the shape of the picture is taken into account", Math.abs(handLook(side, 16 / 9).s / handLook(side, 4 / 3).s - 4 / 3) < 1e-6 && handLook(side, 16 / 9).open);

console.log(fails.length ? "WRONG\n" + fails.join("\n") : "hand ok");
