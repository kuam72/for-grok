// The glasses as a screen of their own: the /glass page shows what the main page sends it (the narrated part, the
// subtitles), while the main page goes on as usual. On a computer it opens in a window of its own; the Android app
// puts it on the second screen (stood in for here); the iPhone says it cannot yet.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ env: { ...process.env, LANG: 'C.UTF-8' } });
  const errs = []; let good = 0, all = 0;
  const say = (name, ok, more) => { all++; if (ok) good++; else console.log('WRONG', name, more === undefined ? '' : JSON.stringify(more)); };
  const SVG = '<svg viewBox="0 0 100 60"><rect width="100" height="60" fill="#fff"/><circle cx="50" cy="30" r="20" fill="#2a7"/></svg>';
  for (const [name, vp] of [['desk', { width: 1366, height: 850 }], ['phone', { width: 393, height: 852 }]]) {
    const who = name;
    const cx = await b.newContext({ viewport: vp, isMobile: name === 'phone', hasTouch: name === 'phone' });
    const p = await cx.newPage(); p.on('pageerror', e => errs.push(who + ': ' + e.message.slice(0, 200)));
    await p.goto('http://127.0.0.1:8765/'); await p.waitForFunction(() => window.LAB && ST.version && ST.routes);
    const wide = (q) => (q || p).evaluate(() => document.documentElement.scrollWidth > innerWidth + 1);
    await p.evaluate(() => go('settings'));
    say(who + ' the R1 settings are explained', /120 赫兹[\s\S]*240 赫兹[\s\S]*3 档[\s\S]*57 度/.test(await p.$eval('#gl-own-card', e => e.textContent)) && !(await wide()));
    // a window of its own, as on a computer
    const [g] = await Promise.all([cx.waitForEvent('page'), p.click('#gl-own')]);
    g.on('pageerror', e => errs.push(who + ' glass: ' + e.message.slice(0, 200)));
    await g.setViewportSize({ width: 1920, height: 1080 }); await g.waitForLoadState();
    say(who + ' the glasses page opens and waits', new URL(g.url()).pathname === '/glass' && await g.isVisible('#wait') && !(await g.isVisible('#gone')));
    await p.waitForFunction(() => /已连上/.test(document.getElementById('gl-own-st').textContent), null, { timeout: 30000 });
    say(who + ' the main page sees the glasses page', (await p.$eval('#gl-own', e => e.textContent)).includes('停止单独显示') );
    // the narrated player: its part, the sentence being said and the drawing go to the glasses
    await p.evaluate(svg => talkOpen('测试讲解', [{ head: '第一段', lines: ['这是第一句。', '这是第二句。'], pic: svg }, { head: '第二段', lines: ['再讲一句。'] }], { auto: true }), SVG);
    await g.waitForFunction(() => (document.getElementById('head') || {}).textContent === '第一段', null, { timeout: 8000 }).catch(() => {});
    const t1 = await g.evaluate(() => ({ title: document.getElementById('title').textContent, head: document.getElementById('head').textContent, line: document.getElementById('lines').textContent,
      step: document.getElementById('step').textContent, pic: !!document.getElementById('pic') && document.getElementById('pic').classList.contains('diagram'), wait: !!document.getElementById('wait'),
      dots: [...document.querySelectorAll('.dots i')].map(i => i.className).join(',') }));
    say(who + ' the narrated part shows in the glasses, its drawing turned black', t1.title === '测试讲解' && t1.head === '第一段' && /这是第.句。/.test(t1.line) && t1.step === '第 1 段，共 2 段' && t1.pic && !t1.wait && t1.dots === 'on,', t1);
    say(who + ' and the phone keeps its player', await p.isVisible('#talk'));
    // a running timer (a recipe step, a rest between sets) counts down in the glasses too, warm when nearly done
    await p.evaluate(() => { const t = document.createElement('button'); t.className = 'rtimer on'; t.textContent = '还剩 0:08'; document.getElementById('talk-stage').append(t); });
    await g.waitForFunction(() => document.getElementById('timer') && /0:08/.test(document.getElementById('timer').textContent), null, { timeout: 8000 }).catch(() => {});
    say(who + ' a running timer shows in the glasses', await g.evaluate(() => !!document.getElementById('timer') && document.getElementById('timer').classList.contains('soon')));
    await p.evaluate(() => talkGo(1));
    await g.waitForFunction(() => (document.getElementById('head') || {}).textContent === '第二段', null, { timeout: 8000 }).catch(() => {});
    say(who + ' the next part follows', (await g.$eval('#head', e => e.textContent)) === '第二段' && !(await g.$('#pic')) && (await g.$eval('#step', e => e.textContent)) === '第 2 段，共 2 段');
    await p.evaluate(() => talkClose());
    await g.waitForFunction(() => !!document.getElementById('wait'), null, { timeout: 8000 }).catch(() => {});
    say(who + ' closing the player empties the glasses', await g.isVisible('#wait'));
    // the subtitle screen: the words go to the glasses, the phone stays free with a small bar
    await p.evaluate(() => hud2Open(() => [{ src: 'Good morning.', dst: '早上好。' }, { src: 'How are you?', dst: '你好吗？' }], '还没有字幕。'));
    await g.waitForFunction(() => /你好吗？/.test((document.getElementById('lines') || {}).textContent || ''), null, { timeout: 8000 }).catch(() => {});
    const rows = await g.$$eval('#lines p', e => e.map(x => x.className + ':' + x.textContent));
    say(who + ' the subtitles show in the glasses, the newest bright', JSON.stringify(rows) === JSON.stringify(['dst old:早上好。', 'dst:你好吗？']), rows);
    say(who + ' the phone is not covered, a bar says where they are', (await p.$eval('#hud2', e => e.hidden)) && /字幕正显示在眼镜里/.test(await p.$eval('#glfeed', e => e.textContent)) && !(await wide()));
    const box = await g.$eval('#lines', e => { const r = e.getBoundingClientRect(); return [r.left, r.right, r.top, r.bottom]; });
    say(who + ' the words stay in the middle of the view', box[0] >= 1920 * 0.1 - 1 && box[1] <= 1920 * 0.9 + 1 && box[2] >= 1080 * 0.1 - 1 && box[3] <= 1080 * 0.9 + 1, box);
    await p.click('#gl-bigger');
    await g.waitForFunction(() => getComputedStyle(document.documentElement).getPropertyValue('--k').trim() === '64', null, { timeout: 8000 }).catch(() => {});
    say(who + ' bigger words in the glasses', (await g.evaluate(() => getComputedStyle(document.documentElement).getPropertyValue('--k').trim())) === '64');
    await p.click('#gl-smaller');
    await p.click('#glf-here');
    say(who + ' the subtitles can come back to the phone', !(await p.$eval('#hud2', e => e.hidden)) && !(await p.$('#glfeed')));
    await p.evaluate(() => hud2Close()); await p.waitForFunction(() => !document.fullscreenElement); await p.waitForTimeout(300);
    // stopping closes the window
    await p.evaluate(() => go('settings')); await p.click('#gl-own'); await p.waitForTimeout(300);
    say(who + ' stopping closes the glasses window', g.isClosed() && (await p.$eval('#gl-own', e => e.textContent)).includes('在眼镜上单独显示'));
    // the Android app: the second screen gets the page; without one, it says why
    await p.evaluate(() => { window.ASKED = []; window.FanyiNative = { glassShow: u => { ASKED.push(u); return u && window.NOSCREEN ? '没有找到第二块屏幕：眼镜插好了吗？' : ''; } }; });
    await p.click('#gl-own');
    const asked = await p.evaluate(() => window.ASKED);
    say(who + ' Android: the glasses page goes to the second screen', asked.length === 1 && /^http:\/\/127\.0\.0\.1:8765\/glass\?k=./.test(asked[0]) && (await p.$eval('#gl-own', e => e.textContent)).includes('停止'), asked);
    await p.click('#gl-own');
    say(who + ' Android: and is taken away again', (await p.evaluate(() => JSON.stringify(window.ASKED.slice(1)))) === '[""]');
    await p.evaluate(() => { window.NOSCREEN = 1; }); await p.click('#gl-own');
    say(who + ' Android: no second screen is said plainly', /没有找到第二块屏幕/.test(await p.$eval('#gl-own-st', e => e.textContent)) && (await p.$eval('#gl-own', e => e.textContent)).includes('在眼镜上单独显示'));
    await p.evaluate(() => { delete window.FanyiNative; ST.platform = 'ios'; }); await p.click('#gl-own');
    say(who + ' iPhone: says it cannot yet, and what to use', /iPhone[\s\S]*字幕屏/.test(await p.$eval('#gl-own-st', e => e.textContent)) && !(await wide()));
    const bare = await p.$$eval('#gl-own-card button', e => e.filter(x => !x.querySelector('svg')).map(x => x.textContent));
    say(who + ' every button has its picture', !bare.length, bare);
    await cx.close();
  }
  // the glasses page on its own, phone-sized: nothing sideways; without the key it is not given out
  const cx = await b.newContext({ viewport: { width: 393, height: 852 } }); const g = await cx.newPage();
  const bad = await g.goto('http://127.0.0.1:8765/glass?k=wrong');
  const m = await g.goto('http://127.0.0.1:8765/'); const tok = await g.evaluate(() => TOKEN);
  await g.goto('http://127.0.0.1:8765/glass?k=' + encodeURIComponent(tok));
  say('the glasses page needs the key, and fits a phone', bad.status() === 403 && m.ok() && await g.isVisible('#wait') && !(await g.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1)));
  // any glasses, any resolution: words and pictures scale with the screen and stay in the middle 16:9 part
  const c2 = await b.newContext({ viewport: { width: 1366, height: 850 } }); const p2 = await c2.newPage();
  await p2.goto('http://127.0.0.1:8765/'); await p2.waitForFunction(() => window.LAB && ST.version && ST.routes);
  await p2.evaluate(() => { window.FanyiNative = { glassShow: () => '' }; go('settings'); });
  await p2.click('#gl-own');
  await p2.evaluate(() => hud2Open(() => [{ src: 'Good morning.', dst: '早上好，今天我们一起学习怎么做番茄炒蛋。' }], ''));
  const shapes = [[1280, 720], [1920, 1080], [1920, 1200], [2560, 1440], [3840, 2160], [3840, 1080], [640, 360], [393, 852]];
  const fit = [];
  for (const [w, h] of shapes) {
    await g.setViewportSize({ width: w, height: h }); await g.goto('http://127.0.0.1:8765/glass?k=' + encodeURIComponent(tok));
    await g.waitForFunction(() => /番茄炒蛋/.test((document.getElementById('lines') || {}).textContent || ''), null, { timeout: 8000 }).catch(() => {});
    fit.push(await g.evaluate(([w, h]) => { const l = document.getElementById('lines'); if (!l) return { w, h, none: true }; const r = l.getBoundingClientRect(), fs = parseFloat(getComputedStyle(l.lastElementChild).fontSize);
      const sw = Math.min(0.8 * w, 0.8 * h * 16 / 9), want = Math.max(15, 56 * Math.min(w, h) / 1080);
      return { w, h, ok: r.left >= (w - sw) / 2 - 1 && r.right <= (w + sw) / 2 + 1 && r.top >= 0.1 * h - 1 && r.bottom <= 0.9 * h + 1 && Math.abs(fs - want) < 1.5 && document.documentElement.scrollWidth <= w, fs, want }; }, [w, h]));
  }
  say('any resolution: the words scale with the screen and stay in the middle', fit.every(x => x.ok), fit.filter(x => !x.ok));
  // the glasses' left-right 3D mode: one full picture for each eye
  await g.setViewportSize({ width: 3840, height: 1080 }); await g.goto('http://127.0.0.1:8765/glass?k=' + encodeURIComponent(tok));
  await p2.click('#gl-sbs label:nth-child(2)');
  await g.waitForFunction(() => document.querySelectorAll('.eye').length === 2, null, { timeout: 8000 }).catch(() => {});
  const eyes = await g.evaluate(() => [...document.querySelectorAll('.eye')].map((e, i) => { const r = e.querySelector('.lines').getBoundingClientRect(); return { text: e.querySelector('.lines').textContent, inside: r.left >= i * 1920 && r.right <= (i + 1) * 1920 }; }));
  say('3D mode: each eye gets the whole picture in its own half', eyes.length === 2 && eyes.every(e => e.inside && /番茄炒蛋/.test(e.text)), eyes);
  // depth: the words are moved toward the nose in each eye (so they float in front), more with "更深"
  const gap = () => g.evaluate(() => { const e = [...document.querySelectorAll('.eye')]; if (e.length !== 2) return null; const x = i => e[i].querySelector('.lines').getBoundingClientRect().left - e[i].getBoundingClientRect().left; return Math.round(x(0) - x(1)); });
  const g1 = await gap(); await p2.click('#gl-depth label:nth-child(3)');
  await g.waitForFunction(() => getComputedStyle(document.documentElement).getPropertyValue('--pk').trim() === '10', null, { timeout: 8000 }).catch(() => {});
  const g2 = await gap();
  say('3D mode: the words stand in front, deeper when asked', g1 === 12 && g2 === 20, [g1, g2]);
  await p2.click('#gl-depth label:nth-child(2)');
  await p2.click('#gl-sbs label:nth-child(1)');
  await g.waitForFunction(() => document.querySelectorAll('.eye').length === 1, null, { timeout: 8000 }).catch(() => {});
  say('and back to one picture', (await g.$$('.eye')).length === 1);
  // brightness: softer indoors
  await p2.click('#gl-bright label:nth-child(1)');
  await g.waitForFunction(() => getComputedStyle(document.documentElement).getPropertyValue('--b').trim() === '0.72', null, { timeout: 8000 }).catch(() => {});
  say('brightness: "柔和" dims the glasses', (await g.evaluate(() => getComputedStyle(document.documentElement).getPropertyValue('--b').trim())) === '0.72');
  await p2.click('#gl-bright label:nth-child(2)');
  // the lab, live in the glasses: a 3D model drawn there, its readings beside it
  await g.setViewportSize({ width: 1920, height: 1080 });
  await p2.evaluate(() => { glassFeedStop(); go('lab'); LAB.open('pendulum'); });
  await g.waitForFunction(() => (document.getElementById('head') || {}).textContent === '单摆' && document.querySelectorAll('.rd').length, null, { timeout: 8000 }).catch(() => {});
  const lab1 = await g.evaluate(() => ({ gl: !!document.querySelector('#l3d canvas'), none: /画不了 3D/.test(document.getElementById('eyes').textContent), reads: [...document.querySelectorAll('.rd')].map(r => r.textContent) }));
  say('the lab shows in the glasses: the 3D model and the readings', (lab1.gl || lab1.none) && lab1.reads.length >= 2, lab1);
  if (!lab1.gl) console.log('note: no WebGL in this browser, the glasses said so');
  await g.evaluate(() => { window.C0 = document.querySelector('#l3d canvas'); window.R0 = document.querySelector('.rd b').textContent; });
  await p2.evaluate(() => { LAB.values.L = 2.5; LAB.render(); });
  await g.waitForFunction(() => document.querySelector('.rd b') && document.querySelector('.rd b').textContent !== window.R0, null, { timeout: 8000 }).catch(() => {});
  say('a changed value shows at once, the model is not drawn anew', await g.evaluate(() => document.querySelector('.rd b').textContent !== window.R0 && document.querySelector('#l3d canvas') === window.C0));
  // the model fills the glasses' view from side to side and nearly all the room between the title and the readings, and runs under neither
  const imm = await g.evaluate(() => { const b = document.getElementById('l3d'), r = b && b.getBoundingClientRect(); return { w: r ? r.width : 0, h: r ? r.height : 0, top3: r ? r.top : 0, bot3: r ? r.bottom : 0, top: document.getElementById('head').getBoundingClientRect().bottom, reads: document.getElementById('reads').getBoundingClientRect().top }; });
  say('the glasses view: the model fills the room between the title and the readings', lab1.none || imm.w >= 1919 && imm.top3 >= imm.top - 2 && imm.bot3 <= imm.reads + 2 && imm.h >= (imm.reads - imm.top) * 0.85 && imm.h >= 1080 * 0.3 && imm.top < 1080 * 0.3 && imm.reads > 1080 * 0.6, imm);
  // an experiment without a model would still show its live picture
  await p2.evaluate(() => { window.KEPT = LAB3D.money; delete LAB3D.money; LAB.open('money'); });
  await g.waitForFunction(() => document.querySelector('.pic.frame'), null, { timeout: 8000 }).catch(() => {});
  say('an experiment without a model shows its live picture', await g.evaluate(() => !!document.querySelector('.pic.frame') && /^data:image\/jpeg/.test(document.querySelector('.pic.frame').src) && !document.querySelector('.l3d')));
  await p2.evaluate(() => { LAB3D.money = window.KEPT; });
  // the phone keeps the flat picture and becomes the remote for the model in the glasses
  await p2.evaluate(() => LAB.open('gears'));
  await p2.waitForSelector('#glp-area', { timeout: 8000 }).catch(() => {});
  // the page may still be settling after it scrolls: measure again each try, and make sure the pad is what is under the finger
  let pad = null;
  for (let k = 0; k < 3; k++) { await p2.locator('#glp-area').scrollIntoViewIfNeeded().catch(() => {}); await p2.waitForTimeout(400);
    pad = await p2.$eval('#glp-area', e => { const r = e.getBoundingClientRect(), x = r.left + r.width / 2, y = r.top + r.height / 2, at = document.elementFromPoint(x, y); return at && (at === e || e.contains(at)) ? [x, y] : null; }).catch(() => null);
    if (pad) { await p2.mouse.move(pad[0], pad[1]); await p2.mouse.down(); await p2.mouse.move(pad[0] - 120, pad[1] + 40, { steps: 6 }); await p2.mouse.up(); }
    if (await g.waitForFunction(() => last && last.view && last.view.yaw > 0.5 && last.view.pitch > 0.1, null, { timeout: 4000 }).then(() => true).catch(() => false)) break; }
  const turned = await g.evaluate(() => last && last.view);
  await p2.click('#glp-near'); await p2.click('#glp-front');
  await g.waitForFunction(() => last && last.view && last.view.yaw === 0 && last.view.zoom === 1, null, { timeout: 8000 }).catch(() => {});
  const dbg = await g.evaluate(() => ({ v: last.view, c: !!document.querySelector('#l3d canvas'), f: /画不了/.test(document.getElementById('eyes').textContent) })); const lab3btn = await p2.$('#lab-3d'); say('the phone turns the model in the glasses, and back to the front', !(await p2.$('#lab-3d')) && !!pad && !!turned && turned.yaw > 0.5 && dbg.v.yaw === 0 && dbg.v.zoom === 1 && dbg.c !== dbg.f, [turned, dbg, !!lab3btn]);
  // an experiment told aloud: the model, the sentence, the voice, the clock
  await p2.click('#lab-talk');
  await g.waitForFunction(() => document.querySelector('.talkview') && (document.getElementById('lines') || {}).textContent, null, { timeout: 8000 }).catch(() => {});
  const tk = await g.evaluate(() => ({ model: !!document.querySelector('.talkview') && !!document.getElementById('l3d') || /画不了 3D/.test(document.getElementById('eyes').textContent), line: (document.getElementById('lines') || {}).textContent, voice: !!document.getElementById('voice'), clock: /^\d\d:\d\d$/.test((document.getElementById('clock') || {}).textContent || '') }));
  say('narrating an experiment: its 3D model, the words, the voice and the clock', tk.model && tk.line.length > 4 && tk.voice && tk.clock, tk);
  await p2.evaluate(() => talkClose());
  await g.waitForFunction(() => (document.getElementById('head') || {}).textContent === '齿轮传动' && !document.querySelector('.talkview'), null, { timeout: 8000 }).catch(() => {});
  say('after the narration the live lab comes back', await g.evaluate(() => (document.getElementById('head') || {}).textContent === '齿轮传动' && !!document.querySelector('.rd')));
  // putting an experiment together step by step: the phone tells one step at a time and waits; the glasses get the step,
  // keep the same model and only change the words; the phone's narration has a picture of the model so far; then it runs
  await p2.evaluate(() => LAB.open('titration'));
  await g.waitForFunction(() => (document.getElementById('head') || {}).textContent === '酸碱滴定', null, { timeout: 8000 }).catch(() => {});
  const asm0 = await p2.evaluate(() => ({ btn: !!document.getElementById('lab-build'), pad: !!document.getElementById('glp-build'), top: !!document.getElementById('glp-top'), n: LAB.steps('titration').length }));
  await p2.click('#lab-build');
  await g.waitForFunction(() => last && last.lab && last.lab.asm && last.lab.asm.k === 0 && /^第 1 步/.test((document.getElementById('head') || {}).textContent), null, { timeout: 8000 }).catch(() => {});
  await g.waitForTimeout(600); await g.evaluate(() => { window.C1 = document.querySelector('#l3d canvas'); });
  const a1 = await p2.evaluate(() => ({ next: document.getElementById('talk-next').textContent, pic: ((document.querySelector('#talk .talk-pic') || {}).src || '').slice(0, 15) }));
  await p2.evaluate(() => talkGo(2));
  await g.waitForFunction(() => last && last.lab && last.lab.asm && last.lab.asm.k === 2 && /^第 3 步/.test((document.getElementById('head') || {}).textContent), null, { timeout: 8000 }).catch(() => {});
  const a2 = await g.evaluate(() => ({ k: last.lab.asm.k, kept: !!window.C1 && document.querySelector('#l3d canvas') === window.C1, step: (document.getElementById('step') || {}).textContent, gl: !!window.C1 }));
  await p2.evaluate(() => talkGo(TALK.segs.length - 1));
  await g.waitForFunction(() => last && last.lab && last.lab.asm && last.lab.asm.k >= 8 && (document.getElementById('head') || {}).textContent === '装好了', null, { timeout: 8000 }).catch(() => {});
  const a3 = await g.evaluate(() => ({ k: last.lab.asm.k, head: document.getElementById('head').textContent, kept: document.querySelector('#l3d canvas') === window.C1 }));
  say('putting it together: one step at a time on the phone, the part comes into place in the glasses, then it runs', asm0.btn && asm0.pad && asm0.top && asm0.n >= 3 && a1.next === '下一步' && (lab1.none || /^data:image\/jpeg/.test(a1.pic)) && a2.k === 2 && /第 3 步，共/.test(a2.step) && (lab1.none || a2.kept) && a3.k === asm0.n && (lab1.none || a3.kept), { asm0, a1, a2, a3 });
  await p2.evaluate(() => talkClose()); await p2.evaluate(() => LAB.open('gears'));
  await g.waitForFunction(() => (document.getElementById('head') || {}).textContent === '齿轮传动', null, { timeout: 8000 }).catch(() => {});
  await p2.evaluate(() => go('learn'));
  await g.waitForFunction(() => !!document.getElementById('wait'), null, { timeout: 8000 }).catch(() => {});
  say('leaving the lab takes the remote away', !(await p2.$('#glpad')));
  say('leaving the lab: the waiting screen with the time and the date', await g.evaluate(() => /^\d\d:\d\d$/.test(document.querySelector('.bigclock').textContent) && /月.*日.*星期/.test(document.querySelector('.date').textContent)));
  await c2.close();
  await cx.close(); await b.close();
  console.log('errors', JSON.stringify(errs));
  console.log('glasses screen:', good, 'of', all, 'right'); if (good === all && all === 54 && !errs.length) console.log('glasses screen ok');
})();
