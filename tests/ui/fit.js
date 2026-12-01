// the health page end to end, on a desktop and a phone
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ env: { ...process.env, LANG: 'C.UTF-8' } }); const errs = [];
  for (const [name, vp] of [['desk', { width: 1366, height: 850 }], ['phone', { width: 393, height: 852 }]]) {
    const cx = await b.newContext({ viewport: vp, isMobile: name === 'phone', hasTouch: name === 'phone', deviceScaleFactor: 2 }); const p = await cx.newPage();
    p.on('pageerror', e => errs.push(name + ': ' + e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(name + ' console: ' + m.text().slice(0, 200)); });
    await p.goto('http://127.0.0.1:8765/'); await p.waitForFunction(() => window.LAB && ST.version);
    await p.evaluate(() => go('fit')); await p.waitForSelector('#h-tabs button');
    const wide = async label => { const w = await p.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1); if (w) console.log(name, 'H-SCROLL at', label); };
    console.log(name, 'before a plan -> tab:', await p.$eval('#h-tabs [aria-selected=true]', e => e.textContent), '| moves listed:', await p.$$eval('#h-out .mv', e => e.length));
    await p.fill('#h-out input[type=search]', '俯卧撑'); console.log(name, 'search 俯卧撑 ->', await p.$$eval('#h-out .mv b', e => e.map(x => x.textContent).join('、')));
    await p.click('#h-out .mv summary'); await p.waitForSelector('#h-out .mv[open] .media a');
    console.log(name, 'opened ->', (await p.$eval('#h-out .mv[open] .body', e => e.textContent)).slice(0, 150), '| links:', await p.$$eval('#h-out .mv[open] .media a', e => e.map(a => a.textContent + ' ' + decodeURIComponent(a.href).slice(0, 60))));
    await p.fill('#h-out input[type=search]', '壶铃摇摆'); console.log(name, 'search unknown ->', (await p.textContent('#h-out .pcard')).slice(0, 60));
    await wide('moves');
    // fill the form
    await p.fill('#h-age', '30'); await p.fill('#h-height', '175'); await p.fill('#h-weight', '170'); await p.fill('#h-target', '145');
    await p.selectOption('#h-place', { index: 1 }); await p.click('#h-focus label:has-text("腹肌")'); await p.click('#h-focus label:has-text("胸")');
    await p.click('#h-go'); await p.waitForSelector('#h-prog');
    console.log(name, 'today ->', (await p.textContent('#h-out .pcard h3')), '|', await p.textContent('#h-prog-text'), '| stats:', await p.$$eval('#h-head .stat b', e => e.map(x => x.textContent).join(' / ')));
    console.log(name, 'today meals:', await p.$$eval('#h-out .meal .mealhead b', e => e.map(x => x.textContent).join(' | ')));
    console.log(name, 'today training:', await p.$$eval('#h-out .mv', e => e.length), 'rows; first:', await p.$$eval('#h-out .mv summary', e => e.slice(0, 7).map(x => x.textContent).join(' | ')));
    await p.click('#h-out .meal .tick'); await p.click('#h-out .mvwrap .tick'); console.log(name, 'after two ticks ->', await p.textContent('#h-prog-text'));
    await wide('today'); await p.$eval('#h-tabs', e => e.scrollIntoView()); await p.screenshot({ path: `fit-${name}-today.png` });
    for (const [tab, label] of [['food', '一周饮食'], ['train', '一周训练'], ['parts', '部位要点'], ['weight', '体重记录'], ['basis', '计算依据']]) {
      await p.click(`#h-tabs button[data-tab=${tab}]`); await p.waitForTimeout(150);
      console.log(name, label, '->', (await p.textContent('#h-out')).replace(/\s+/g, ' ').slice(0, 170)); await wide(tab);
      if (tab === 'food' || tab === 'train' || tab === 'parts') { await p.$eval('#h-tabs', e => e.scrollIntoView()); await p.screenshot({ path: `fit-${name}-${tab}.png` }); }
      if (tab === 'train') { await p.click('#h-out .daybar button:nth-child(3)'); console.log(name, '  Wednesday ->', await p.textContent('#h-out .pcard:nth-of-type(3) h3, #h-out .daybar + .pcard h3')); }
      if (tab === 'parts') { await p.click('#h-out .pcard .ghost'); await p.waitForSelector('#h-out .mv[open]'); console.log(name, '  jump to move ->', await p.$eval('#h-out .mv[open] summary', e => e.textContent)); }
      if (tab === 'weight') { for (const [d, v] of [['2026-11-10', 172], ['2026-11-17', 171], ['2026-11-24', 169.5]]) await p.evaluate(([d, v]) => { const l = JSON.parse(load('fit.log') || '[]'); l.push({ d, kg: v / 2 }); save('fit.log', JSON.stringify(l)); }, [d, v]);
        await p.fill('#h-log-in', '168'); await p.click('#h-out .wlog .primary'); await p.waitForSelector('#h-out svg'); console.log(name, '  after logging ->', (await p.textContent('#h-out .pcard p:nth-of-type(2)')), '| points:', await p.$$eval('#h-out svg circle', e => e.length)); await p.$eval('#h-tabs', e => e.scrollIntoView()); await p.screenshot({ path: `fit-${name}-weight.png` }); } }
    // comes back after a reload
    await p.reload(); await p.waitForFunction(() => window.LAB && ST.version); await p.evaluate(() => go('fit')); await p.waitForFunction(() => FIT.plan);
    console.log(name, 'after reload -> tab:', await p.$eval('#h-tabs [aria-selected=true]', e => e.textContent), '| focus kept:', await p.$$eval('#h-focus input:checked', e => e.map(x => x.value).join('、')), '| ticks kept:', await p.evaluate(() => JSON.parse(load('fit.done.' + dayKey()) || '[]').length));
    await cx.close(); }
  console.log('errors', JSON.stringify(errs)); await b.close(); })().catch(e => { console.error('FAIL', e.message.slice(0, 700)); process.exit(1); });
