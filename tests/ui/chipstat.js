// Every choice chip: does it have an icon, and which? Lists chips with none and chips with the plain dot; takes pictures.
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ env: { ...process.env, LANG: 'C.UTF-8' } }); const errs = [];
  for (const [name, vp] of [['desk', { width: 1366, height: 850 }], ['phone', { width: 393, height: 852 }]]) {
    const cx = await b.newContext({ viewport: vp, isMobile: name === 'phone', hasTouch: name === 'phone', deviceScaleFactor: 2 }); const p = await cx.newPage(); p.on('pageerror', e => errs.push(name + ': ' + e.message.slice(0, 200)));
    await p.goto('http://127.0.0.1:8765/'); await p.waitForFunction(() => window.LAB && ST.version && ST.routes); await p.waitForTimeout(500);
    let total = 0; const none = new Set(), dots = new Set(), used = {}, wide = [];
    for (const sec of await p.$$eval('section[id]', e => e.map(x => x.id))) {
      await p.evaluate(s => go(s), sec); await p.waitForTimeout(300);
      if (sec === 'lab') { await p.click('#lab-fields label:nth-child(3)'); await p.waitForTimeout(250); }
      const rows = await p.$$eval('section.on .chips label > span', e => e.map(x => ({ text: x.textContent.trim().slice(0, 16), box: (x.closest('.chips') || {}).id || '', icon: (x.querySelector('svg') || { dataset: {} }).dataset.bi || '' })));
      for (const r of rows) { total++; if (!r.icon) none.add(sec + '/' + r.box + ': ' + r.text); else { used[r.icon] = (used[r.icon] || 0) + 1; if (r.icon === 'dot') dots.add(sec + '/' + r.box + ': ' + r.text); } }
      if (await p.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1)) wide.push(sec);
      if (['text', 'learn', 'lab', 'laws', 'fit', 'make'].includes(sec)) await p.screenshot({ path: `chips-${name}-${sec}.png` });
    }
    console.log(name, '选项标签', total, '个；没有图标', none.size, '；通用圆点', dots.size, '；页面变宽:', wide.join(',') || '无');
    if (name === 'desk') { console.log('  用到的图标:', Object.entries(used).sort((a, b) => b[1] - a[1]).map(([k, v]) => k + ' ' + v).join(', ')); for (const d of [...none].slice(0, 20)) console.log('  无: ' + d); for (const d of [...dots].slice(0, 40)) console.log('  圆点: ' + d); }
    await cx.close(); }
  console.log('errors', JSON.stringify(errs)); await b.close(); })().catch(e => { console.error('FAIL', e.message.slice(0, 500)); process.exit(1); });
