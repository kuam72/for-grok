// Keyboard and speed.
// 1. Is anything clickable that the keyboard cannot reach (a click handler on something that takes no focus)?
// 2. Does the focus ring show on a button reached by Tab?
// 3. How fast: time to a usable page, cost of putting the icons on, and how long a change of section blocks the page,
//    on a desktop and on a phone slowed down four times.
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ env: { ...process.env, LANG: 'C.UTF-8' } });
  for (const [name, vp, slow] of [['desk', { width: 1366, height: 850 }, 1], ['phone ×4 slower', { width: 393, height: 852 }, 4]]) {
    const cx = await b.newContext({ viewport: vp, isMobile: name !== 'desk', hasTouch: name !== 'desk' }); const p = await cx.newPage();
    if (slow > 1) { const cdp = await cx.newCDPSession(p); await cdp.send('Emulation.setCPUThrottlingRate', { rate: slow }); }
    const t0 = Date.now(); await p.goto('http://127.0.0.1:8765/'); await p.waitForFunction(() => window.LAB && ST.version && ST.routes); const ready = Date.now() - t0;
    const nav = await p.evaluate(() => { const n = performance.getEntriesByType('navigation')[0]; const paint = performance.getEntriesByName('first-contentful-paint')[0]; return { dcl: Math.round(n.domContentLoadedEventEnd), load: Math.round(n.loadEventEnd), fcp: paint ? Math.round(paint.startTime) : -1, bytes: n.transferSize, perf: window.PERF || {} }; });
    const icon = await p.evaluate(() => { document.querySelectorAll('svg.bi').forEach(x => x.remove()); const t = performance.now(); iconize(document.body); return { ms: Math.round(performance.now() - t), n: document.querySelectorAll('svg.bi').length }; });
    // how long the page is blocked when the section changes (longest task), for the heaviest sections
    const block = {};
    for (const sec of ['laws', 'learn', 'lab', 'fit', 'settings', 'home']) { block[sec] = await p.evaluate(async s => { const t = performance.now(); go(s); await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))); return Math.round(performance.now() - t); }, sec); }
    // typing in the search box of the laws must stay responsive: time per keystroke until the list has been redrawn
    await p.evaluate(() => go('laws')); await p.waitForSelector('#w-list .law');
    const type = await p.evaluate(async () => { const q = document.getElementById('w-q'); const times = []; for (const ch of ['牛', '顿', '第', '二']) { const t = performance.now(); q.value += ch; q.dispatchEvent(new Event('input', { bubbles: true })); await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))); times.push(Math.round(performance.now() - t)); } return times; });
    console.log(name, '| 可用', ready, 'ms，首次绘制', nav.fcp, 'ms，页面', Math.round(nav.bytes / 1024), 'KB | 配图标', icon.n, '个用', icon.ms, 'ms | 切换板块(ms)', JSON.stringify(block), '| 搜索每键(ms)', JSON.stringify(type));
    if (name === 'desk') {
      // anything with a click handler that cannot take focus
      const dead = new Set();
      for (const sec of await p.$$eval('section[id]', e => e.map(x => x.id))) { await p.evaluate(s => go(s), sec); await p.waitForTimeout(250);
        for (const d of await p.evaluate(() => [...document.querySelectorAll('section.on *, nav *')].filter(e => e.offsetParent && typeof e.onclick === 'function' && !e.matches('button,a[href],input,select,textarea,summary,[tabindex],label') && !e.closest('button,a[href],label,summary')).map(e => (e.id ? '#' + e.id : e.tagName.toLowerCase() + '.' + e.className).slice(0, 40)))) dead.add(sec + ': ' + d); }
      console.log('键盘够不着的可点击元素:', dead.size, [...dead].slice(0, 12).join(' | '));
      await p.evaluate(() => go('text')); await p.keyboard.press('Tab'); await p.keyboard.press('Tab'); await p.keyboard.press('Tab');
      const ring = await p.evaluate(() => { const e = document.activeElement, st = getComputedStyle(e); return { tag: e.tagName + (e.id ? '#' + e.id : ''), outline: st.outlineStyle + ' ' + st.outlineWidth, shadow: st.boxShadow !== 'none' }; });
      console.log('Tab 三次后的焦点:', JSON.stringify(ring));
      // Tab reaches every section's controls: count the stops in one section against its visible controls
      await p.evaluate(() => go('settings')); const stops = await p.evaluate(() => [...document.querySelectorAll('section.on button, section.on a[href], section.on a[tabindex], section.on input, section.on select, section.on summary, section.on textarea')].filter(e => e.offsetParent && !e.disabled).every(e => e.tabIndex >= 0));
      console.log('设置页所有控件都能用 Tab 到达:', stops); }
    await cx.close(); }
  await b.close(); })().catch(e => { console.error('FAIL', e.message.slice(0, 500)); process.exit(1); });
