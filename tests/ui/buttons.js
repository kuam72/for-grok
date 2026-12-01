// List every button in the app (id, class, text), each kind once, so icons can be designed for all of them.
// With "check" as the argument it reports instead which buttons have no icon.
const { chromium } = require('playwright');
const check = process.argv[2] === 'check';
(async () => { const b = await chromium.launch({ env: { ...process.env, LANG: 'C.UTF-8' } });
  const cx = await b.newContext({ viewport: { width: 1366, height: 850 } }); const p = await cx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  await cx.route(u => !/^(127\.0\.0\.1|localhost)$/.test(u.hostname), r => r.abort());
  await p.goto('http://127.0.0.1:8765/'); await p.waitForFunction(() => window.LAB && ST.version && ST.routes);
  const seen = new Map(); let total = 0, bare = [];
  const grab = async where => { const rows = await p.$$eval('button, a.ghost, .media a, a[tabindex], summary', (e, where) => e.filter(x => x.offsetParent || x.closest('details')).map(x => ({ where, tag: x.tagName.toLowerCase(), id: x.id, cls: (x.className && x.className.baseVal === undefined ? x.className : '').toString().trim(), text: (x.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 26), icon: !!x.querySelector('svg'), nav: !!x.closest('nav'), tile: x.classList.contains('tile'), vis: !!x.offsetParent })), where);
    for (const r of rows) { if (r.tag === 'summary') continue; total++; const key = r.id ? '#' + r.id : r.cls + '|' + r.text; if (!seen.has(key)) seen.set(key, r); if (check && !r.icon && r.vis && !/^[⇄×✕+\-−＋A]{1,2}[−＋]?$/.test(r.text)) bare.push(`${where}: ${r.tag}${r.id ? '#' + r.id : ''}.${r.cls} “${r.text}”`); } };
  for (const sec of await p.$$eval('section[id]', e => e.map(x => x.id))) {
    await p.evaluate(s => go(s), sec); await p.waitForTimeout(350);
    if (sec === 'fit') { await p.evaluate(async () => { for (const [id, v] of [['h-age', '30'], ['h-height', '175'], ['h-weight', '170'], ['h-target', '150']]) document.getElementById(id).value = v; await fitGo(true); });
      for (const t of await p.$$eval('#h-tabs button', e => e.map(x => x.dataset.tab))) { await p.click(`#h-tabs button[data-tab=${t}]`); await p.waitForTimeout(150); await p.evaluate(() => document.querySelectorAll('#h-out details').forEach(d => { d.open = true; })); await p.waitForTimeout(120); await grab('fit/' + t); } continue; }
    if (sec === 'scan') await p.evaluate(() => listObjs([{ label: '苹果', info: '水果。' }]));
    if (sec === 'settings') { await p.evaluate(() => { document.getElementById('upd2').click(); }); await p.waitForTimeout(1500); }
    if (sec === 'learn') { await p.evaluate(() => { const r = [...document.querySelectorAll('#e-subject input')].find(x => x.value === '物理'); r.checked = true; r.dispatchEvent(new Event('change', { bubbles: true })); }); await p.waitForTimeout(500); const l = await p.$('.stage button'); if (l) { await l.click(); await p.waitForTimeout(500); } }
    await p.evaluate(() => document.querySelectorAll('section.on details').forEach(d => { d.open = true; })); await p.waitForTimeout(150);
    await grab(sec); }
  if (check) { const uniq = [...new Set(bare)]; console.log(`按钮一共 ${total} 个，没有图标的 ${bare.length} 个（${uniq.length} 种）`); for (const u of uniq.slice(0, 60)) console.log(' - ' + u); }
  else { console.log(`按钮一共 ${total} 个，${seen.size} 种`); for (const r of seen.values()) if (!r.nav && !r.tile) console.log(`${r.where}\t${r.icon ? '有' : '无'}\t${r.id ? '#' + r.id : ''}\t.${r.cls}\t${r.text}`); }
  console.log('errors', JSON.stringify(errs)); await b.close(); })().catch(e => { console.error('FAIL', e.message.slice(0, 500)); process.exit(1); });
