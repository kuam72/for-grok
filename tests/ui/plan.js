// "看实景，一步步教我" in a real browser: a stand-in camera and the stand-in model. A photo is taken (the camera's picture
// shows first so it can be aimed) or picked from the gallery, the plan comes back and is said step by step with the photo,
// it reaches the glasses, and a step is checked with a new photo; the camera is let go every time.
const { chromium } = require('playwright');
const PORT = process.env.FANYI_PORT || 8765, BASE = `http://127.0.0.1:${PORT}`;
(async () => {
  const b = await chromium.launch({ args: ['--use-fake-device-for-media-stream', '--use-fake-ui-for-media-stream'], env: { ...process.env, LANG: 'C.UTF-8' } });
  const errs = []; let good = 0, all = 0;
  const say = (name, ok, more) => { all++; if (ok) good++; else console.log('WRONG', name, more === undefined ? '' : JSON.stringify(more).slice(0, 500)); };
  // a small real picture, as a photo from the gallery would be
  const PNG = Buffer.from('iVBORw0KGgoAAAANSUhEUgAAABAAAAAQCAIAAACQkWg2AAAAFklEQVR4nGPQWFBBEmIY1TCqYfhqAADPt0AQXcOVswAAAABJRU5ErkJggg==', 'base64');
  for (const [who, vp] of [['desk', { width: 1366, height: 850 }], ['phone', { width: 393, height: 852 }]]) {
    const cx = await b.newContext({ viewport: vp, isMobile: who === 'phone', hasTouch: who === 'phone', permissions: ['camera'] });
    const p = await cx.newPage(); p.on('pageerror', e => errs.push(who + ': ' + e.message.slice(0, 200)));
    await p.goto(BASE + '/'); await p.waitForFunction(() => window.LAB && ST.version && ST.routes);
    const wide = () => p.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1);
    await p.evaluate(() => go('scan'));
    const card = await p.evaluate(() => ({ t: document.getElementById('pl-card').textContent, go: document.getElementById('pl-go').disabled,
      cams: document.querySelectorAll('#x-cam option').length, icons: ['pl-shot', 'pl-pick', 'pl-go'].every(id => !!document.querySelector('#' + id + ' svg')) }));
    say(who + ' the card explains itself and the glasses camera; nothing to plan before a photo', /一步步教我/.test(card.t) && /Eye/.test(card.t) && /R1/.test(card.t) && /从相册选/.test(card.t) && card.go && card.cams >= 1 && card.icons && !(await wide()), card);

    // 拍一张: first the camera's picture to aim with, then the photo; the camera is let go
    await p.click('#pl-shot');
    await p.waitForFunction(() => { const v = document.querySelector('#pl-view video'); return v && v.readyState >= 2 && v.currentTime > 0.3; }, null, { timeout: 15000 }).catch(() => {});
    const aim = await p.evaluate(() => { const v = document.querySelector('#pl-view video'), r = v ? v.getBoundingClientRect() : {}; return { v: !!v && v.videoWidth, btn: document.getElementById('pl-shot').textContent, st: document.getElementById('pl-status').textContent, in: r.left >= 0 && r.right <= innerWidth,
      cams: [...document.querySelectorAll('#x-cam option')].map(o => o.textContent) }; });
    say(who + ' the camera shows first, to aim; the button now takes the photo', aim.v > 0 && /拍下来/.test(aim.btn) && /对准/.test(aim.st) && aim.in && aim.cams.length >= 2 && !(await wide()), aim);
    await p.evaluate(() => { window.TRACK = SHOT.cam.getVideoTracks()[0]; });
    await p.click('#pl-shot');
    const shot = await p.evaluate(() => ({ img: !document.getElementById('pl-img').hidden && /^data:image\/jpeg/.test(document.getElementById('pl-img').src), go: document.getElementById('pl-go').disabled,
      video: !!document.querySelector('#pl-view video'), track: TRACK.readyState, btn: document.getElementById('pl-shot').textContent, w: SCENE.c && SCENE.c.width }));
    say(who + ' the photo is taken, shown, and the camera let go', shot.img && !shot.go && !shot.video && shot.track === 'ended' && /拍一张/.test(shot.btn) && shot.w > 100, shot);

    // nothing written: it asks what to do; then the plan comes back and is said
    await p.click('#pl-go');
    say(who + ' without a goal it asks for one', /先在上面写一句/.test(await p.$eval('#pl-status', e => e.textContent)));
    await p.fill('#pl-goal', '做酸碱滴定');
    await p.click('#pl-go');
    await p.waitForSelector('#talk', { timeout: 20000 }).catch(() => {});
    const talk = await p.evaluate(() => ({ on: TALK.on, auto: TALK.auto, title: TALK.title, heads: TALK.segs.map(s => s.head), first: TALK.segs[0].lines.join('|'),
      pic: (document.querySelector('#talk .talk-pic') || {}).src || '', steps: document.querySelectorAll('#pl-out li').length, out: document.getElementById('pl-out').textContent,
      again: !!document.getElementById('pl-talk') }));
    say(who + ' the plan is said step by step with the photo, and kept on the page', talk.on && !talk.auto && talk.title === '实景规划：做酸碱滴定' &&
      JSON.stringify(talk.heads) === JSON.stringify(['我看到的', '第 1 步：把铁架台放到桌子中间去', '第 2 步：夹上滴定管', '第 3 步：倒入溶液', '做完了']) &&
      /铁架台/.test(talk.first) && /还要准备：滴定管/.test(talk.first) && /护目镜/.test(talk.first) && /^data:image\/jpeg/.test(talk.pic) &&
      talk.steps === 3 && /注意安全/.test(talk.out) && talk.again, talk);

    // the glasses (on a computer, a window of its own): the step and the photo are there
    let g = null;
    if (who === 'desk') {
      await p.evaluate(() => talkClose());
      await p.evaluate(() => go('settings'));
      [g] = await Promise.all([cx.waitForEvent('page'), p.click('#gl-own')]);
      g.on('pageerror', e => errs.push('glass: ' + e.message.slice(0, 200)));
      await g.setViewportSize({ width: 1920, height: 1080 }); await g.waitForLoadState();
      await p.waitForFunction(() => /已连上/.test(document.getElementById('gl-own-st').textContent), null, { timeout: 30000 });
      await p.evaluate(() => go('scan')); await p.click('#pl-talk');
    }
    await p.evaluate(() => talkGo(1));
    if (g) {
      await g.waitForFunction(() => (document.getElementById('head') || {}).textContent === '第 1 步：把铁架台放到桌子中间去', null, { timeout: 8000 }).catch(() => {});
      const gl = await g.evaluate(() => ({ head: (document.getElementById('head') || {}).textContent, step: (document.getElementById('step') || {}).textContent,
        pic: !!document.getElementById('pic') && /^data:image\/jpeg/.test(document.getElementById('pic').src) && !document.getElementById('pic').classList.contains('diagram') }));
      say(who + ' in the glasses: the step, where it is, and the photo', gl.head === '第 1 步：把铁架台放到桌子中间去' && gl.step === '第 1 步，共 3 步' && gl.pic, gl);
    }

    // a step checked with a new photo: the camera shows in the player instead of the photo, then the AI says
    const tools = await p.evaluate(() => [...document.querySelectorAll('#talk .plan-tools button')].map(x => x.textContent.trim()));
    say(who + ' a step can be checked with a photo or one from the gallery', tools.length === 2 && /拍一下，看我做对没有/.test(tools[0]) && /从相册选一张/.test(tools[1]), tools);
    await p.click('#talk .plan-tools button.primary');
    await p.waitForFunction(() => { const v = document.querySelector('#talk .plan-view video'); return v && v.readyState >= 2 && v.currentTime > 0.3; }, null, { timeout: 15000 }).catch(() => {});
    const aim2 = await p.evaluate(() => { const v = document.querySelector('#talk .plan-view video'), r = v ? v.getBoundingClientRect() : {};
      return { v: !!v, paused: TALK.wait, shooting: document.getElementById('talk-stage').classList.contains('shooting'), pic: getComputedStyle(document.querySelector('#talk .talk-pic')).display,
        btn: document.querySelector('#talk .plan-tools button.primary').textContent, in: r.top >= 0 && r.bottom <= innerHeight + 1 && r.left >= 0 && r.right <= innerWidth }; });
    say(who + ' in the player the camera shows where the photo was, the talk paused', aim2.v && aim2.paused && aim2.shooting && aim2.pic === 'none' && /拍下来/.test(aim2.btn) && aim2.in, aim2);
    const before = await p.evaluate(() => TALK.segs[1].pic);
    await p.waitForTimeout(800);   // the stand-in camera starts its picture again each time it opens: a later moment, another picture
    await p.evaluate(() => { window.TRACK = SHOT.cam.getVideoTracks()[0]; });
    await p.click('#talk .plan-tools button.primary');
    await p.waitForFunction(() => /做对了|还差|出错|密钥|没有/.test((document.querySelector('#talk .plan-said') || {}).textContent || ''), null, { timeout: 20000 }).catch(() => {});
    const checked = await p.evaluate(() => ({ said: document.querySelector('#talk .plan-said').textContent, ok: document.querySelector('#talk .plan-said').classList.contains('ok'),
      li: document.getElementById('pl-step-0').classList.contains('ok'), track: TRACK.readyState, video: !!document.querySelector('#talk video'), i: TALK.i,
      shooting: document.getElementById('talk-stage').classList.contains('shooting'), pic: getComputedStyle(document.querySelector('#talk .talk-pic')).display }));
    const after = await p.evaluate(() => TALK.segs[1].pic);
    say(who + ' the AI looked at the new photo: done right, said aloud, marked on the page, the new photo shown', /^做对了。铁架台已经在桌子中间/.test(checked.said) && checked.ok && checked.li &&
      checked.track === 'ended' && !checked.video && checked.i === 1 && !checked.shooting && checked.pic !== 'none' && after !== before && /^data:image\/jpeg/.test(after), { ...checked, same: after === before, lens: [before.length, after.length] });
    if (g) {
      await g.waitForFunction(() => /做对了/.test((document.getElementById('lines') || {}).textContent || ''), null, { timeout: 8000 }).catch(() => {});
      say(who + ' what the AI said shows in the glasses too', /做对了/.test(await g.evaluate(() => (document.getElementById('lines') || {}).textContent)));
    }
    // from the gallery: a photo is checked; something that is not a photo is refused plainly
    await p.evaluate(() => talkGo(2));
    await p.setInputFiles('#talk .plan-tools input[type=file]', { name: 'step.png', mimeType: 'image/png', buffer: PNG });
    await p.waitForFunction(() => /做对了|还差|出错/.test((document.querySelector('#talk .plan-said') || {}).textContent || ''), null, { timeout: 20000 }).catch(() => {});
    const fromPick = await p.evaluate(() => ({ said: document.querySelector('#talk .plan-said').textContent, li: document.getElementById('pl-step-1').classList.contains('ok') }));
    await p.setInputFiles('#talk .plan-tools input[type=file]', { name: 'notes.txt', mimeType: 'text/plain', buffer: Buffer.from('hi') });
    await p.waitForTimeout(300);
    const notPic = await p.$eval('#talk .plan-said', e => e.textContent);
    say(who + ' a gallery photo is checked too; a file that is not a photo is refused plainly', /^做对了/.test(fromPick.said) && fromPick.li && /不是照片/.test(notPic), { fromPick, notPic });
    // the camera opened in the player and then left (next step, or the player closed): it is let go
    await p.click('#talk .plan-tools button.primary');
    await p.waitForFunction(() => !!SHOT.cam, null, { timeout: 15000 }).catch(() => {});
    await p.evaluate(() => { window.TRACK = SHOT.cam && SHOT.cam.getVideoTracks()[0]; });
    await p.evaluate(() => talkClose());
    await p.waitForTimeout(900);
    const left = await p.evaluate(() => ({ cam: !!SHOT.cam, track: window.TRACK && TRACK.readyState }));
    say(who + ' the player closed while the camera was open: the camera is let go', !left.cam && left.track === 'ended', left);
    if (g) await p.evaluate(() => glassOwn(false));

    // a photo from the gallery for the plan itself, and the camera chosen is kept
    await p.setInputFiles('#pl-file', { name: 'desk.png', mimeType: 'image/png', buffer: PNG });
    await p.waitForFunction(() => !document.getElementById('pl-img').hidden && /照片好了/.test(document.getElementById('pl-status').textContent), null, { timeout: 8000 }).catch(() => {});
    const picked = await p.evaluate(() => ({ img: !document.getElementById('pl-img').hidden, go: document.getElementById('pl-go').disabled, w: SCENE.c && SCENE.c.width }));
    const opts = await p.$$eval('#x-cam option', o => o.map(x => x.value));
    if (opts[1]) await p.selectOption('#x-cam', opts[1]);
    const kept = await p.evaluate(() => load('scan.cam'));
    say(who + ' a gallery photo can be planned from; the camera chosen is kept', picked.img && !picked.go && picked.w === 16 && (!opts[1] || kept === opts[1]), { picked, kept, opts });
    await cx.close();
  }
  console.log('errors', JSON.stringify(errs.slice(0, 6)));
  const want = 2 * 11 + 2;
  console.log(good === all && all === want && !errs.length ? 'plan ok ' + good + '/' + all : 'FAIL plan ' + good + '/' + all + ' (want ' + want + ')');
  await b.close();
})();
