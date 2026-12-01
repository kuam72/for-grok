// The health page: ticking a food the person does not eat changes the menu at once.
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ env: { ...process.env, LANG: 'C.UTF-8' } }); const errs = [];
  for (const [name, vp] of [['desk', { width: 1366, height: 850 }], ['phone', { width: 393, height: 852 }]]) {
    const cx = await b.newContext({ viewport: vp, isMobile: name === 'phone', hasTouch: name === 'phone' }); const p = await cx.newPage(); p.on('pageerror', e => errs.push(name + ': ' + e.message.slice(0, 200)));
    await p.goto('http://127.0.0.1:8765/'); await p.waitForFunction(() => window.LAB && ST.version && ST.routes);
    await p.evaluate(() => go('fit')); await p.waitForSelector('#h-avoid label');
    await p.fill('#h-age', '30'); await p.fill('#h-height', '165'); await p.fill('#h-weight', '140'); await p.fill('#h-target', '120'); await p.click('#h-go'); await p.waitForSelector('#h-prog');
    await p.click('#h-tabs button[data-tab=food]'); await p.waitForSelector('#h-out .meal');
    const foods = async () => (await p.$$eval('#h-out .pcard', e => e.slice(0, 2).map(x => x.textContent).join(' ')));
    const before = await foods();
    await p.click('#h-avoid label:has-text("奶制品")'); await p.waitForFunction(t => document.querySelectorAll('#h-out .pcard').length && [...document.querySelectorAll('#h-out .pcard')].slice(0, 2).map(x => x.textContent).join(' ') !== t, before);
    const after = await foods();
    console.log(name, 'chips:', await p.$$eval('#h-avoid label', e => e.map(x => x.textContent.trim()).join('、')));
    console.log(name, 'milk before:', /牛奶|酸奶/.test(before), '| milk after:', /低脂牛奶|无糖酸奶/.test(after), '| says what was changed:', /换成/.test(after), '| still on the food tab:', await p.$eval('#h-tabs [aria-selected=true]', e => e.textContent.trim()));
    await p.reload(); await p.waitForFunction(() => window.LAB && ST.version && FIT.plan);
    console.log(name, 'avoid kept after reload:', await p.$$eval('#h-avoid input:checked', e => e.map(x => x.value).join('、')), '| h-scroll:', await p.evaluate(() => { go('fit'); return document.documentElement.scrollWidth > innerWidth + 1; }));
    await cx.close(); }
  console.log('errors', JSON.stringify(errs)); await b.close(); })().catch(e => { console.error('FAIL', e.message.slice(0, 500)); process.exit(1); });
