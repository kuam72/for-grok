// The new parts in dark mode: pictures of them, and a contrast check of every text against what is behind it.
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ env: { ...process.env, LANG: 'C.UTF-8' } }); const errs = [];
  for (const [name, vp] of [['desk', { width: 1366, height: 850 }], ['phone', { width: 393, height: 852 }]]) {
    const cx = await b.newContext({ viewport: vp, isMobile: name === 'phone', hasTouch: name === 'phone', deviceScaleFactor: 2, colorScheme: 'dark' }); const p = await cx.newPage(); p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
    await p.goto('http://127.0.0.1:8765/'); await p.waitForFunction(() => window.LAB && ST.version && ST.routes); await p.waitForTimeout(400);
    const low = new Map();
    const contrast = async where => { const rows = await p.evaluate(() => { const lum = c => { const v = c.map(x => { x /= 255; return x <= 0.03928 ? x / 12.92 : Math.pow((x + 0.055) / 1.055, 2.4); }); return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]; };
        const parse = s => { const m = s.match(/rgba?\(([^)]+)\)/); if (!m) return null; const a = m[1].split(',').map(parseFloat); return { c: a.slice(0, 3), a: a.length > 3 ? a[3] : 1 }; };
        const bgOf = el => { let acc = null; for (let e = el; e; e = e.parentElement) { const st = getComputedStyle(e); if (st.backgroundImage && st.backgroundImage !== 'none' && /gradient/.test(st.backgroundImage)) { const m = st.backgroundImage.match(/rgba?\([^)]+\)/); const g = m && parse(m[0]); if (g && g.a > 0.5) return g.c; } const b = parse(st.backgroundColor); if (b && b.a > 0.5) return b.c; } return [18, 22, 20]; };
        const out = []; for (const el of document.querySelectorAll('section.on *')) { if (!el.offsetParent || !el.childNodes.length) continue; const own = [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim().length > 1); if (!own) continue;
          const st = getComputedStyle(el), fg = parse(st.color); if (!fg || fg.a < 0.5) continue; const bg = bgOf(el), l1 = lum(fg.c), l2 = lum(bg), ratio = (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
          if (ratio < 4.5 && !(parseFloat(st.fontSize) >= 18 && ratio >= 3)) out.push([(el.className || el.tagName).toString().slice(0, 22), el.textContent.trim().slice(0, 14), ratio.toFixed(1)]); } return out; });
      for (const [cls, text, ratio] of rows) { const k = where + ' .' + cls; if (!low.has(k)) low.set(k, text + ' ' + ratio); } };
    for (const sec of ['home', 'learn', 'laws', 'image', 'settings']) { await p.evaluate(s => go(s), sec); await p.waitForTimeout(350); await contrast(sec); if (['learn', 'laws'].includes(sec)) await p.screenshot({ path: `dark-${name}-${sec}.png` }); }
    await p.evaluate(async () => { go('fit'); for (const [id, v] of [['h-age', '30'], ['h-height', '175'], ['h-weight', '170'], ['h-target', '150']]) document.getElementById(id).value = v; await fitGo(true); }); await p.waitForTimeout(300);
    for (const t of ['today', 'train', 'moves', 'parts', 'weight']) { await p.click(`#h-tabs button[data-tab=${t}]`); await p.waitForTimeout(200); if (t === 'moves') await p.click('#h-out .mv summary'); await p.waitForTimeout(150); await contrast('fit/' + t); if (t === 'today' || t === 'moves') { await p.$eval('#h-tabs', e => e.scrollIntoView()); await p.screenshot({ path: `dark-${name}-fit-${t}.png` }); } }
    console.log(name, '深色模式下对比度不足的文字：', low.size, '种'); for (const [k, v] of [...low].slice(0, 25)) console.log('  ', k, '→', v);
    await cx.close(); }
  console.log('errors', JSON.stringify(errs)); await b.close(); })().catch(e => { console.error('FAIL', e.message.slice(0, 500)); process.exit(1); });
