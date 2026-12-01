// the row of pictures, videos, encyclopedia and drawing in every teaching section; and the picture maker
const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const b = await chromium.launch({ env: { ...process.env, LANG: 'C.UTF-8' } }); const errs = [];
  for (const [name, vp] of [['desk', { width: 1366, height: 850 }], ['phone', { width: 393, height: 852 }]]) {
    const cx = await b.newContext({ viewport: vp, isMobile: name === 'phone', hasTouch: name === 'phone', deviceScaleFactor: 2 }); const p = await cx.newPage();
    p.on('pageerror', e => errs.push(name + ': ' + e.message)); p.on('console', m => { if (m.type() === 'error' && !/favicon|Failed to load resource/.test(m.text())) errs.push(name + ' console: ' + m.text().slice(0, 200)); });
    await p.goto('http://127.0.0.1:8765/'); await p.waitForFunction(() => window.LAB && ST.version);
    const bar = async sel => p.$$eval(sel + ' .media', e => e.length ? { bars: e.length, first: [...e[0].querySelectorAll('a,button')].filter(x => x.offsetParent).map(x => x.textContent).join(' | '), link: decodeURIComponent(e[0].querySelector('a').href) } : null);
    const wide = async label => { if (await p.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1)) console.log(name, 'H-SCROLL at', label); };
    await p.evaluate(() => go('laws')); await p.waitForSelector('#w-list .law'); console.log(name, 'laws   ->', JSON.stringify(await bar('#w-list'))); await wide('laws');
    await p.click('#w-list .media .more'); console.log(name, '  more ->', await p.$$eval('#w-list .law:first-child .media .extra a', e => e.map(x => x.textContent).join(' | ')));
    await p.screenshot({ path: `media-${name}-laws.png` });
    await p.evaluate(() => go('make')); await p.waitForSelector('#m-body .pcard'); console.log(name, 'make   ->', JSON.stringify(await bar('#m-body'))); await wide('make');
    await p.evaluate(() => go('lab')); await p.waitForTimeout(400); console.log(name, 'lab    ->', JSON.stringify(await bar('#lab'))); await wide('lab');
    await p.evaluate(() => go('fit')); await p.waitForSelector('#h-tabs button'); await p.click('#h-tabs button[data-tab=moves]'); await p.click('#h-out .mv summary'); await p.waitForSelector('#h-out .mv[open] .media'); console.log(name, 'fit    ->', JSON.stringify(await bar('#h-out .mv[open]')));
    await p.evaluate(() => { go('scan'); listObjs([{ label: '苹果', info: '一种常见的水果。' }, { label: '咖啡杯', info: '陶瓷杯。' }]); }); console.log(name, 'scan   ->', JSON.stringify(await bar('#x-list'))); await wide('scan');
    // a lesson: pick the first course and lesson
    await p.evaluate(() => go('learn')); await p.waitForTimeout(300);
    const picked = await p.evaluate(() => { const r = [...document.querySelectorAll('#e-subject input')].find(x => x.value === '物理'); if (r) { r.checked = true; r.dispatchEvent(new Event('change', { bubbles: true })); } return !!r; });
    await p.waitForTimeout(500); const lesson = await p.$('#e-stages button, .stage button'); if (lesson) { await lesson.click(); await p.waitForTimeout(600); }
    console.log(name, 'learn  -> course picked:', picked, JSON.stringify(await bar('#learn'))); await wide('learn');
    // "draw it for me" goes to the tutor and a diagram comes back
    await p.evaluate(() => { go('laws'); }); await p.click('#w-list .law .media button:has-text("画给我看")'); await p.waitForSelector('img.diagram', { timeout: 20000 });
    console.log(name, 'draw   -> section:', await p.evaluate(() => document.querySelector('section.on').id), '| diagrams:', await p.$$eval('img.diagram', e => e.length));
    // the picture maker: no key yet
    await p.evaluate(() => go('image')); console.log(name, 'who    ->', await p.textContent('#g-who'));
    await p.fill('#g-prompt', '一个切开的红苹果'); await p.click('#g-go'); await p.waitForFunction(() => document.getElementById('g-out').textContent.length > 3 && !/正在画/.test(document.getElementById('g-out').textContent));
    console.log(name, 'no key ->', await p.textContent('#g-out'));
    await cx.close(); }
  console.log('errors', JSON.stringify(errs)); await b.close(); })().catch(e => { console.error('FAIL', e.message.slice(0, 700)); process.exit(1); });
