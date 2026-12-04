// The reference says what each letter of a formula is and in what unit; a product map shows its block diagram, which
// on a phone scrolls sideways inside its own frame and never makes the page wider.
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ env: { ...process.env, LANG: 'C.UTF-8' } }); const errs = []; let good = 0, all = 0;
  const say = (name, ok, more) => { all++; if (ok) good++; else console.log('WRONG', name, more === undefined ? '' : JSON.stringify(more)); };
  for (const [name, vp] of [['desk', { width: 1366, height: 850 }], ['phone', { width: 360, height: 780 }]]) {
    const cx = await b.newContext({ viewport: vp, isMobile: name === 'phone', hasTouch: name === 'phone', colorScheme: name === 'phone' ? 'dark' : 'light' }); const p = await cx.newPage(); p.on('pageerror', e => errs.push(name + ': ' + e.message.slice(0, 200)));
    await p.goto('http://127.0.0.1:8765/'); await p.waitForFunction(() => window.LAB && ST.version && ST.routes);
    const wide = () => p.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1);
    await p.evaluate(() => go('laws')); await p.fill('#w-q', '牛顿第二定律'); await p.waitForFunction(() => [...document.querySelectorAll('#w-list .law h3')].some(h => h.textContent.startsWith('牛顿第二定律')));
    const leg = await p.evaluate(() => { const c = [...document.querySelectorAll('#w-list .law')].find(x => x.querySelector('h3').textContent.startsWith('牛顿第二定律')); const dl = c && c.querySelector('.lsym'); return dl ? [...dl.querySelectorAll('dt')].map((t, i) => t.textContent + '=' + dl.querySelectorAll('dd')[i].textContent) : []; });
    say(name + ' a formula says what its letters are', leg.length >= 3 && leg.some(x => /^F=.*合外力/.test(x)) && leg.some(x => /^m=.*质量.*千克/.test(x)) && !(await wide()), leg);
    const n = await p.evaluate(() => LAWS.filter(l => l.symbols && l.symbols.length).length);
    say(name + ' legends across the reference', n >= 100, n);
    await p.evaluate(() => go('make')); await p.waitForSelector('#m-body .pdiag img');
    await p.waitForFunction(() => { const i = document.querySelector('#m-body .pdiag img'); return i.complete && i.naturalWidth > 0; });
    const pic = await p.evaluate(() => { const i = document.querySelector('#m-body .pdiag img'), w = i.parentNode; return { nat: i.naturalWidth, shown: i.getBoundingClientRect().width, frame: w.clientWidth, scrolls: w.scrollWidth > w.clientWidth + 1 }; });
    say(name + ' the product map shows its diagram', pic.nat > 300 && pic.shown >= Math.min(560, pic.frame) - 1 && !(await wide()) && (name === 'phone' ? pic.scrolls : !pic.scrolls), pic);
    await p.screenshot({ path: `refpics-${name}.png` });
    await cx.close(); }
  console.log('reference pictures:', good, 'of', all, 'right'); if (good === all && all === 6) console.log('reference pictures ok');
  console.log('errors', JSON.stringify(errs)); await b.close(); })().catch(e => { console.error('FAIL', e.message.slice(0, 600)); process.exit(1); });
