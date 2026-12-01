// Accessibility of every section, checked with axe-core: names for screen readers, contrast, roles, focus order.
//   node a11y.js [light|dark]
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const scheme = process.argv[2] || 'light';
const axe = fs.readFileSync(path.join(__dirname, 'node_modules/axe-core/axe.min.js'), 'utf8');
(async () => { const b = await chromium.launch({ env: { ...process.env, LANG: 'C.UTF-8' } }); const found = new Map(); let pages = 0;
  for (const [name, vp] of [['desk', { width: 1366, height: 850 }], ['phone', { width: 393, height: 852 }]]) {
    const cx = await b.newContext({ viewport: vp, isMobile: name === 'phone', hasTouch: name === 'phone', colorScheme: scheme }); const p = await cx.newPage();
    await p.goto('http://127.0.0.1:8765/'); await p.waitForFunction(() => window.LAB && ST.version && ST.routes); await p.waitForTimeout(400);
    const run = async where => { await p.evaluate(axe); pages++;
      const res = await p.evaluate(async () => { const r = await axe.run(document.querySelector('section.on') ? ['section.on', 'nav'] : document, { runOnly: ['wcag2a', 'wcag2aa', 'best-practice'], resultTypes: ['violations'] });
        return r.violations.map(v => ({ id: v.id, impact: v.impact, help: v.help, nodes: v.nodes.slice(0, 3).map(n => n.target.join(' ').slice(0, 70) + ' :: ' + (n.failureSummary || '').split('\n').slice(1, 2).join(' ').trim().slice(0, 110)), count: v.nodes.length })); });
      for (const v of res) { const k = v.id; const cur = found.get(k) || { impact: v.impact, help: v.help, count: 0, where: new Set(), nodes: [] }; cur.count += v.count; cur.where.add(name + ':' + where); if (cur.nodes.length < 4) cur.nodes.push(...v.nodes.slice(0, 2)); found.set(k, cur); } };
    for (const sec of await p.$$eval('section[id]', e => e.map(x => x.id))) {
      await p.evaluate(s => go(s), sec); await p.waitForTimeout(450);
      if (sec === 'fit') { await p.evaluate(async () => { for (const [id, v] of [['h-age', '30'], ['h-height', '175'], ['h-weight', '170'], ['h-target', '150']]) document.getElementById(id).value = v; await fitGo(true); });
        for (const t of ['today', 'moves', 'weight']) { await p.click(`#h-tabs button[data-tab=${t}]`); await p.waitForTimeout(450); await run('fit/' + t); } continue; }
      if (sec === 'scan') await p.evaluate(() => listObjs([{ label: '苹果', info: '水果。' }]));
      await run(sec); }
    await cx.close(); }
  console.log(`${scheme}：检查了 ${pages} 个画面，${found.size} 类问题`);
  for (const [id, v] of [...found].sort((a, b) => b[1].count - a[1].count)) { console.log(` - [${v.impact}] ${id}：${v.help}（${v.count} 处；${[...v.where].slice(0, 5).join(' ')}${v.where.size > 5 ? ' …' : ''}）`); for (const n of v.nodes.slice(0, 3)) console.log('      ' + n); }
  await b.close(); })().catch(e => { console.error('FAIL', e.message.slice(0, 500)); process.exit(1); });
