// The health page: an opened exercise shows its drawing (start, halfway, end) and says what counts as standard,
// and every exercise in the library has both.
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ env: { ...process.env, LANG: 'C.UTF-8' } }); const errs = [];
  for (const [name, vp, scheme] of [['desk', { width: 1366, height: 850 }, 'light'], ['phone', { width: 393, height: 852 }, 'dark']]) {
    const cx = await b.newContext({ viewport: vp, isMobile: name === 'phone', hasTouch: name === 'phone', colorScheme: scheme }); const p = await cx.newPage(); p.on('pageerror', e => errs.push(name + ': ' + e.message.slice(0, 200)));
    await p.goto('http://127.0.0.1:8765/'); await p.waitForFunction(() => window.LAB && ST.version && ST.routes);
    await p.evaluate(() => go('fit')); await p.waitForSelector('#h-avoid label');
    await p.fill('#h-age', '30'); await p.fill('#h-height', '165'); await p.fill('#h-weight', '140'); await p.fill('#h-target', '120'); await p.click('#h-go'); await p.waitForSelector('#h-prog');
    const rows = await p.$$('#h-out details.mv'); let seen = 0, told = 0, n = 0; const plain = [];
    for (const r of rows) { const nm = await r.$eval('summary b', e => e.textContent); await r.$eval('summary', x => x.click());
      if (!(await p.evaluate(x => FIT.figs.has(x), nm))) { plain.push(nm); continue; }      // an activity (swimming, cycling), not a movement
      n++; await r.waitForSelector('.fig img', { state: 'attached', timeout: 10000 });
      await r.$eval('.fig img', im => im.scrollIntoView({ block: 'center' }));          // the pictures load when they come into view
      seen += await r.$eval('.fig img', im => new Promise(done => { const ok = () => done(im.naturalWidth > 0 && im.getBoundingClientRect().width > 200 ? 1 : 0);
        if (im.complete) return ok(); im.addEventListener('load', ok); im.addEventListener('error', () => done(0)); setTimeout(() => done(0), 8000); }));
      told += await r.evaluate(d => d.querySelectorAll('ul.std li').length >= 3 && /做到一半|过程中/.test(d.textContent) && /节奏和呼吸/.test(d.textContent) ? 1 : 0); }
    // "动起来看": the drawing becomes a short film, and back
    const film = await p.evaluate(async () => { const b = document.querySelector('#h-out details.mv[open] .figplay'); if (!b) return 'no button'; const im = b.parentNode.querySelector('img');
      const loaded = () => new Promise(done => { im.addEventListener('load', () => done(true), { once: true }); im.addEventListener('error', () => done(false), { once: true }); setTimeout(() => done(false), 8000); });
      b.scrollIntoView({ block: 'center' }); let w = loaded(); b.click(); const on = await w && /move=1/.test(im.src) && im.naturalWidth > 0 && /看三步图/.test(b.textContent) && b.parentNode.classList.contains('film');
      w = loaded(); b.click(); const off = await w && !/move=1/.test(im.src) && /动起来看/.test(b.textContent) && !b.parentNode.classList.contains('film'); return on && off ? 'ok' : 'on ' + on + ' off ' + off; });
    const wide = await p.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1);
    await rows[0].scrollIntoViewIfNeeded(); await p.screenshot({ path: `fig-${name}.png` });
    const all = await p.evaluate(async () => { let ok = 0; const bad = []; for (const m of FIT.lib) { const r = await fetch('/api/figure?' + new URLSearchParams({ name: m.name, k: TOKEN })); const t = await r.text(); (r.ok && FIT.figs.has(m.name) && FIT.std[m.name] && t.startsWith('<svg')) ? ok++ : bad.push(m.name); } return { ok, bad, n: FIT.lib.length }; });
    console.log(name, 'drawings shown in today\'s plan:', seen, 'of', n, '| told what is standard:', told, '| without a drawing:', plain.join('、') || 'none', '| film:', film, '| sideways scroll:', wide, '| library:', all.ok, 'of', all.n, 'missing', JSON.stringify(all.bad));
    if (seen === n && told === n && n > 5 && plain.length === 0 && film === 'ok' && !wide && all.ok === all.n) console.log(name, 'drawings ok'); await cx.close(); }
  console.log('errors', JSON.stringify(errs)); await b.close(); })().catch(e => { console.error('FAIL', e.message.slice(0, 500)); process.exit(1); });
