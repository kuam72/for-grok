// Gesture control in a real browser: a stand-in camera, the real hand tracker loaded from the app (and nothing fetched
// from anywhere else), then made-up hands fed through the same path a camera picture takes, steering the narration
// (open hand held: pause; a wave: next or back) and the step-by-step build in the glasses (pinch, bring down, let go).
const { chromium } = require('playwright');
const PORT = process.env.FANYI_PORT || 8765, BASE = `http://127.0.0.1:${PORT}`;
(async () => {
  const b = await chromium.launch({ args: ['--use-fake-device-for-media-stream', '--use-fake-ui-for-media-stream'], env: { ...process.env, LANG: 'C.UTF-8' } });
  const errs = [], away = []; let good = 0, all = 0;
  const say = (name, ok, more) => { all++; if (ok) good++; else console.log('WRONG', name, more === undefined ? '' : JSON.stringify(more).slice(0, 400)); };
  const watch = (pg, who) => { pg.on('pageerror', e => errs.push(who + ': ' + e.message.slice(0, 200)));
    pg.on('request', r => { if (!/^(http:\/\/127\.0\.0\.1[:/]|data:|blob:)/.test(r.url())) away.push(r.url().slice(0, 120)); }); };
  /* in the page: made-up hands as the tracker gives them (x as the camera sees it), and a script of them over time */
  const PLAY = () => {
    window.mkHand = (x, y, shape = 'open', s = 0.18) => { const P = (dx, dy) => [x + dx * s, y + dy * s], lm = new Array(21);
      lm[0] = P(0, 0); lm[1] = P(-0.3, -0.3); lm[2] = P(-0.5, -0.5); lm[3] = P(-0.65, -0.7);
      for (const [i, mx, my] of [[5, -0.25, -0.95], [9, 0, -1], [13, 0.22, -0.92], [17, 0.42, -0.8]]) { lm[i] = P(mx, my);
        if (shape === 'open') { lm[i + 1] = P(mx, my - 0.4); lm[i + 2] = P(mx, my - 0.65); lm[i + 3] = P(mx, my - 0.85); }
        else { lm[i + 1] = P(mx, my - 0.35); lm[i + 2] = P(mx + 0.02, my - 0.15); lm[i + 3] = P(mx + 0.02, my + 0.35); } }
      if (shape === 'open') lm[4] = P(-0.78, -0.85); else if (shape === 'fist') lm[4] = P(-0.2, -0.62);
      else { lm[6] = P(-0.3, -1.35); lm[7] = P(-0.45, -1.42); lm[8] = P(-0.58, -1.3); lm[3] = P(-0.6, -1.0); lm[4] = P(-0.55, -1.25); }
      return lm.map(([px, py]) => ({ x: HAND.mirror ? 1 - px : px, y: py, z: 0 })); };
    /* parts: [ms, k => [hands...]] with k from 0 to 1 through the part; resolves when the script is over */
    window.playHands = parts => new Promise(done => { const t0 = performance.now(), total = parts.reduce((a, p) => a + p[0], 0);
      window.SEEN = 0; HAND.lm = { detectForVideo: (v, t) => { window.SEEN++; let at = t - t0; if (at >= total) { setTimeout(done, 0); return { landmarks: [] }; }
        for (const [ms, f] of parts) { if (at < ms) return { landmarks: f(at / ms) }; at -= ms; } return { landmarks: [] }; } }; });
  };

  for (const [who, vp] of [['desk', { width: 1366, height: 850 }], ['phone', { width: 393, height: 852 }]]) {
    const cx = await b.newContext({ viewport: vp, isMobile: who === 'phone', hasTouch: who === 'phone', permissions: ['camera'] });
    const p = await cx.newPage(); watch(p, who);
    await p.goto(BASE + '/'); await p.waitForFunction(() => window.LAB && ST.version && ST.routes); await p.evaluate(PLAY);
    const wide = () => p.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1);
    await p.evaluate(() => go('settings'));
    const card = await p.$eval('#hand-card', e => ({ t: e.textContent, opts: e.querySelectorAll('#hand-cam-pick option').length }));
    say(who + ' the settings explain gestures, the camera choice and the glasses camera', /捏住/.test(card.t) && /不上传/.test(card.t) && /R1/.test(card.t) && card.opts >= 1 && !(await wide()), card);
    // switched on: the stand-in camera opens and the real tracker, kept in the app, reads its pictures
    await p.click('#hand-go');
    await p.waitForFunction(() => HAND.on || /打不开|没能|出错/.test((document.getElementById('hand-say') || {}).textContent || ''), null, { timeout: 60000 }).catch(() => {});
    const on = await p.evaluate(() => ({ on: HAND.on, say: (document.getElementById('hand-say') || {}).textContent, btn: document.getElementById('hand-go').textContent, live: !!HAND.cam && HAND.cam.getVideoTracks()[0].readyState === 'live' }));
    say(who + ' gestures switch on: camera open, tracker loaded', on.on && on.live && /关掉/.test(on.btn), on);
    if (!on.on) { await cx.close(); continue; }
    const real = await p.evaluate(async () => { const lm = HAND.lm; let n = 0; const f = lm.detectForVideo.bind(lm); lm.detectForVideo = (v, t) => { n++; return f(v, t); };
      await new Promise(r => setTimeout(r, 1500)); return { n, cams: document.querySelectorAll('#hand-cam-pick option').length }; });
    say(who + ' the real tracker reads the camera pictures, many a second', real.n >= 8 && real.cams >= 2, real);
    const panel = await p.$eval('#hand', e => { const r = e.getBoundingClientRect(); return { l: r.left, r: r.right, t: r.top, b: r.bottom, cv: !!e.querySelector('canvas') }; });
    say(who + ' the little camera picture sits inside the screen', panel.cv && panel.l >= 0 && panel.r <= vp.width && panel.t >= 0 && panel.b <= vp.height && !(await wide()), panel);
    // the narration: an open hand held still pauses it; a wave to the left goes on to the next part, to the right back
    const long = '这一句话故意写得很长，好让它在测试的时候一直在讲，不会自己讲完停下来等着，这样就能看清楚手势有没有让它暂停。';
    await p.evaluate(l => talkOpen('手势测试', [{ head: '第一段', lines: [l] }, { head: '第二段', lines: [l] }, { head: '第三段', lines: [l] }], { auto: false }), long);
    const top = await p.evaluate(() => { const h = document.getElementById('talk-hand'), c = document.getElementById('talk-close'), r1 = h.getBoundingClientRect(), r2 = c.getBoundingClientRect();
      return { t: h.textContent, pressed: h.getAttribute('aria-pressed'), in: r1.left >= 0 && r2.right <= innerWidth, apart: r1.right <= r2.left + 1 }; });
    say(who + ' the player has a gestures button beside close', /关掉手势/.test(top.t) && top.pressed === 'true' && top.in && top.apart, top);
    await p.evaluate(() => playHands([[1500, () => [mkHand(0.5, 0.8)]]]));
    const paused = await p.evaluate(() => ({ wait: TALK.wait, i: TALK.i, say: document.getElementById('hand-say').textContent, seen: SEEN }));
    say(who + ' an open hand held still a second: paused', paused.wait && paused.i === 0 && /暂停/.test(paused.say), paused);
    await p.evaluate(() => playHands([[300, () => []], [300, () => [mkHand(0.72, 0.8)]], [260, k => [mkHand(0.72 - 0.45 * k, 0.8)]], [300, () => [mkHand(0.27, 0.8)]], [300, () => []]]));
    const nx = await p.evaluate(() => ({ i: TALK.i, say: document.getElementById('hand-say').textContent }));
    await p.evaluate(() => playHands([[300, () => [mkHand(0.27, 0.8)]], [260, k => [mkHand(0.27 + 0.45 * k, 0.8)]], [300, () => [mkHand(0.72, 0.8)]], [300, () => []]]));
    const bk = await p.evaluate(() => TALK.i);
    say(who + ' a wave to the left: next part; to the right: back', nx.i === 1 && /下一步/.test(nx.say) && bk === 0, { nx, bk });
    await p.evaluate(() => talkClose());

    if (who === 'desk') {
      // the glasses: putting an experiment together with the hand, the part in the hand shown hovering there
      const [g] = await Promise.all([cx.waitForEvent('page'), p.click('#gl-own')]); watch(g, 'glass');
      await g.setViewportSize({ width: 1920, height: 1080 }); await g.waitForLoadState();
      await p.waitForFunction(() => /已连上/.test(document.getElementById('gl-own-st').textContent), null, { timeout: 30000 });
      await p.evaluate(() => { go('lab'); LAB.open('titration'); });
      await p.waitForSelector('#glp-hand', { timeout: 8000 }).catch(() => {});
      const padBtn = await p.$eval('#glp-hand', e => e.textContent).catch(() => '');
      await p.click('#lab-build');
      await g.waitForFunction(() => last && last.lab && last.lab.asm && last.lab.asm.k === 0, null, { timeout: 8000 }).catch(() => {});
      await g.evaluate(() => { window.HOLDS = []; const keep = window.show; window.show = d => { if (d && d.lab && d.lab.asm && typeof d.lab.asm.hold === 'number') HOLDS.push(d.lab.asm.hold); return keep(d); }; });
      await p.evaluate(() => playHands([[300, () => [mkHand(0.5, 0.5)]], [300, () => [mkHand(0.5, 0.5, 'pinch')]], [700, k => [mkHand(0.5, 0.5 + 0.28 * k, 'pinch')]], [200, () => [mkHand(0.5, 0.78, 'pinch')]], [400, () => [mkHand(0.5, 0.78)]], [200, () => []]]));
      await g.waitForFunction(() => last && last.lab && last.lab.asm && last.lab.asm.k === 1 && last.lab.asm.hold === undefined, null, { timeout: 8000 }).catch(() => {});
      const put = await g.evaluate(() => ({ holds: HOLDS.slice(), k: last.lab.asm.k, hold: last.lab.asm.hold, head: (document.getElementById('head') || {}).textContent }));
      const phone1 = await p.evaluate(() => ({ i: TALK.i, say: document.getElementById('hand-say').textContent }));
      say(who + ' pinch picks the next part up, it hovers in the glasses and comes down with the hand; let go: it is on', /手势/.test(padBtn) && put.holds.length >= 3 && Math.max(...put.holds) >= 0.9 && put.k === 1 && phone1.i === 1 && /装上了/.test(phone1.say) && /^第 2 步/.test(put.head), { put, phone1, padBtn });
      await g.evaluate(() => { HOLDS.length = 0; });
      await p.evaluate(() => playHands([[300, () => [mkHand(0.5, 0.5)]], [300, () => [mkHand(0.5, 0.5, 'pinch')]], [300, k => [mkHand(0.5, 0.5 + 0.03 * k, 'pinch')]], [400, () => [mkHand(0.5, 0.53)]], [200, () => []]]));
      await g.waitForFunction(() => last && last.lab && last.lab.asm && last.lab.asm.hold === undefined && HOLDS.length > 0, null, { timeout: 8000 }).catch(() => {});
      const back = await p.evaluate(() => ({ i: TALK.i, hold: HAND.hold, say: document.getElementById('hand-say').textContent }));
      say(who + ' let go too high: the part goes back, the step stays', back.i === 1 && back.hold === null && /放回去/.test(back.say) && (await g.evaluate(() => last.lab.asm.k === 1 && last.lab.asm.hold === undefined)), back);
      await p.evaluate(() => talkClose());
      // the live lab in the glasses: pinch and drag turns the model, both hands pulled apart bring it nearer
      await g.waitForFunction(() => last && last.kind === 'lab', null, { timeout: 8000 }).catch(() => {});
      await p.evaluate(() => { GLASS.view.yaw = 0; GLASS.view.zoom = 1; GLASS.view.n++; });
      await p.evaluate(() => playHands([[300, () => [mkHand(0.4, 0.7)]], [200, () => [mkHand(0.4, 0.7, 'pinch')]], [600, k => [mkHand(0.4 + 0.25 * k, 0.7, 'pinch')]], [300, () => [mkHand(0.65, 0.7)]], [200, () => []]]));
      await g.waitForFunction(() => last && last.view && last.view.yaw < -0.5, null, { timeout: 8000 }).catch(() => {});
      const turned = await g.evaluate(() => last.view);
      await p.evaluate(() => playHands([[300, () => [mkHand(0.4, 0.7), mkHand(0.6, 0.7)]], [200, () => [mkHand(0.4, 0.7, 'pinch'), mkHand(0.6, 0.7, 'pinch')]], [600, k => [mkHand(0.4 - 0.15 * k, 0.7, 'pinch'), mkHand(0.6 + 0.15 * k, 0.7, 'pinch')]], [300, () => []]]));
      await g.waitForFunction(() => last && last.view && last.view.zoom < 0.8, null, { timeout: 8000 }).catch(() => {});
      const zoomed = await g.evaluate(() => last.view);
      say(who + ' in the glasses: pinch and drag turns the model, both hands pulled apart bring it nearer', turned.yaw < -0.5 && zoomed.zoom < 0.8, { turned, zoomed });
      await p.evaluate(() => glassOwn(false));
    }
    // switched off: the camera is let go and the picture goes away
    await p.evaluate(() => { const t = HAND.cam.getVideoTracks()[0]; window.TRACK = t; });
    await p.evaluate(() => go('settings')); await p.click('#hand-go');
    const off = await p.evaluate(() => ({ on: HAND.on, panel: !!document.getElementById('hand'), track: TRACK.readyState, btn: document.getElementById('hand-go').textContent }));
    say(who + ' switched off: camera let go, picture gone', !off.on && !off.panel && off.track === 'ended' && off.btn === '打开手势控制', off);
    await cx.close();
  }
  say('nothing was fetched from outside this device', away.length === 0, away.slice(0, 5));
  console.log('errors', JSON.stringify(errs.slice(0, 6)));
  console.log(good === all && all === 20 && !errs.length ? 'hand ok ' + good + '/' + all : 'FAIL hand ' + good + '/' + all);
  await b.close();
})();
