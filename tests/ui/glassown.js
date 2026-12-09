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
    say(who + ' the glasses page opens and waits', new URL(g.url()).pathname === '/glass' && await g.isVisible('#wait'));
    await p.waitForFunction(() => /已连上/.test(document.getElementById('gl-own-st').textContent), null, { timeout: 30000 });
    say(who + ' the main page sees the glasses page', (await p.$eval('#gl-own', e => e.textContent)).includes('停止单独显示') );
    // the narrated player: its part, the sentence being said and the drawing go to the glasses
    await p.evaluate(svg => talkOpen('测试讲解', [{ head: '第一段', lines: ['这是第一句。', '这是第二句。'], pic: svg }, { head: '第二段', lines: ['再讲一句。'] }], { auto: true }), SVG);
    await g.waitForFunction(() => document.getElementById('head').textContent === '第一段', null, { timeout: 8000 }).catch(() => {});
    const t1 = await g.evaluate(() => ({ title: document.getElementById('title').textContent, head: document.getElementById('head').textContent, line: document.getElementById('lines').textContent,
      step: document.getElementById('step').textContent, pic: !document.getElementById('pic').hidden && document.getElementById('pic').classList.contains('diagram'), wait: !document.getElementById('wait').hidden }));
    say(who + ' the narrated part shows in the glasses, its drawing turned black', t1.title === '测试讲解' && t1.head === '第一段' && /这是第.句。/.test(t1.line) && t1.step === '第 1 段，共 2 段' && t1.pic && !t1.wait, t1);
    say(who + ' and the phone keeps its player', await p.isVisible('#talk'));
    await p.evaluate(() => talkGo(1));
    await g.waitForFunction(() => document.getElementById('head').textContent === '第二段', null, { timeout: 8000 }).catch(() => {});
    say(who + ' the next part follows', (await g.$eval('#head', e => e.textContent)) === '第二段' && (await g.$eval('#pic', e => e.hidden)) && (await g.$eval('#step', e => e.textContent)) === '第 2 段，共 2 段');
    await p.evaluate(() => talkClose());
    await g.waitForFunction(() => !document.getElementById('wait').hidden, null, { timeout: 8000 }).catch(() => {});
    say(who + ' closing the player empties the glasses', await g.isVisible('#wait'));
    // the subtitle screen: the words go to the glasses, the phone stays free with a small bar
    await p.evaluate(() => hud2Open(() => [{ src: 'Good morning.', dst: '早上好。' }, { src: 'How are you?', dst: '你好吗？' }], '还没有字幕。'));
    await g.waitForFunction(() => /你好吗？/.test(document.getElementById('lines').textContent), null, { timeout: 8000 }).catch(() => {});
    const rows = await g.$$eval('#lines p', e => e.map(x => x.className + ':' + x.textContent));
    say(who + ' the subtitles show in the glasses, the newest bright', JSON.stringify(rows) === JSON.stringify(['dst old:早上好。', 'dst:你好吗？']), rows);
    say(who + ' the phone is not covered, a bar says where they are', (await p.$eval('#hud2', e => e.hidden)) && /字幕正显示在眼镜里/.test(await p.$eval('#glfeed', e => e.textContent)) && !(await wide()));
    const box = await g.$eval('#lines', e => { const r = e.getBoundingClientRect(); return [r.left, r.right, r.top, r.bottom]; });
    say(who + ' the words stay in the middle of the view', box[0] >= 1920 * 0.1 - 1 && box[1] <= 1920 * 0.9 + 1 && box[2] >= 1080 * 0.1 - 1 && box[3] <= 1080 * 0.9 + 1, box);
    await p.click('#gl-bigger');
    await g.waitForFunction(() => getComputedStyle(document.documentElement).getPropertyValue('--size').trim() === '64px', null, { timeout: 8000 }).catch(() => {});
    say(who + ' bigger words in the glasses', (await g.evaluate(() => getComputedStyle(document.documentElement).getPropertyValue('--size').trim())) === '64px');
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
  await cx.close(); await b.close();
  console.log('errors', JSON.stringify(errs));
  console.log('glasses screen:', good, 'of', all, 'right'); if (good === all && all === 37 && !errs.length) console.log('glasses screen ok');
})();
