// Things an audit of the whole app found: a reply's Markdown is shown as headings, lists, tables and code (and never as
// HTML); on a phone the translation comes into view and long rows of choices scroll sideways; the course is remembered;
// the no-key banner stays off pages that need no key.
const { chromium } = require('playwright');
const REPLY = '## 欧姆定律\n\n**电压**等于电流乘以电阻，写作 `U = I*R`。\n\n1. 先看单位\n2. 再代入数字\n\n- 电压：伏\n- 电流：安\n\n| 量 | 单位 |\n|---|---|\n| 电压 | 伏 |\n| 电阻 | 欧 |\n\n```python\nprint(3 * 4)\n```\n\n> 记住：先统一单位。\n\n<img src=x onerror="window.HACKED=1"><script>window.HACKED=1</script>\n最后一段，\n分两行。';
(async () => { const b = await chromium.launch({ env: { ...process.env, LANG: 'C.UTF-8' } }); const errs = []; let good = 0;
  const say = (name, ok, more) => { if (ok) good++; else console.log('WRONG', name, more || ''); };
  for (const [name, vp] of [['desk', { width: 1366, height: 850 }], ['phone', { width: 393, height: 852 }]]) {
    const cx = await b.newContext({ viewport: vp, isMobile: name === 'phone', hasTouch: name === 'phone' }); const p = await cx.newPage(); p.on('pageerror', e => errs.push(name + ': ' + e.message.slice(0, 200)));
    await p.goto('http://127.0.0.1:8765/'); await p.waitForFunction(() => window.LAB && ST.version && ST.routes);
    // Markdown
    const md = await p.evaluate(t => { const d = document.createElement('div'); d.className = 'msg'; document.getElementById('e-out').append(d); renderMsg(d, t);
      const q = s => d.querySelectorAll(s).length; return { h: q('[role=heading]'), strong: q('strong'), code: q('code.ic'), fx: d.querySelector('.fx') ? d.querySelector('.fx').textContent : '', ol: q('ol li'), ul: q('ul li'), th: q('th'), td: q('td'), pre: d.querySelector('pre') ? d.querySelector('pre').textContent : '',
        quote: q('blockquote'), img: q('img'), script: q('script'), hacked: !!window.HACKED, raw: /\*\*|^#|\|---/m.test(d.textContent), tail: d.querySelector('.mp:last-child').textContent, shown: /<img src=x/.test(d.textContent) }; }, REPLY);
    say(name + ' markdown', md.h === 1 && md.strong === 1 && md.code === 0 && md.fx === 'U = I·R' && md.ol === 2 && md.ul === 2 && md.th === 2 && md.td === 4 && md.pre === 'print(3 * 4)' && md.quote === 1 && !md.raw && /最后一段，\n分两行/.test(md.tail), JSON.stringify(md));
    say(name + ' a reply is never HTML', md.img === 0 && md.script === 0 && !md.hacked && md.shown, JSON.stringify(md));
    // the banner: shown where a model is needed, not on the pages that work without one
    await p.evaluate(() => { document.getElementById('banner').style.display = 'block'; });
    const seen = {}; for (const s of ['text', 'laws', 'lab', 'fit', 'make', 'settings', 'learn']) { await p.evaluate(x => go(x), s); seen[s] = await p.$eval('#banner', e => getComputedStyle(e).display !== 'none'); }
    say(name + ' banner', seen.text && seen.learn && !seen.laws && !seen.lab && !seen.fit && !seen.make && !seen.settings, JSON.stringify(seen));
    await p.evaluate(() => { document.getElementById('banner').style.display = ''; });
    // the course and the level are remembered across a reload
    await p.evaluate(() => go('learn')); await p.click('#e-subject label:has-text("化学")'); await p.selectOption('#e-level', '想深入'); await p.reload(); await p.waitForFunction(() => window.LAB && ST.version && ST.routes);
    say(name + ' course remembered', (await p.evaluate(() => picked('e-subject'))) === '化学' && (await p.$eval('#e-level', e => e.value)) === '想深入');
    if (name === 'phone') {
      // rows of choices scroll sideways and leave the list on the first screen
      await p.evaluate(() => go('laws')); await p.waitForSelector('#w-fields label');
      const laws = await p.evaluate(() => { const r = document.getElementById('w-fields'), first = document.querySelector('#laws .law'); return { h: r.getBoundingClientRect().height, scrolls: r.scrollWidth > r.clientWidth + 50, top: first ? first.getBoundingClientRect().top : 9999, wide: document.documentElement.scrollWidth > innerWidth + 1 }; });
      say('phone laws: one row of fields, the list starts on the first screen', laws.h < 70 && laws.scrolls && laws.top < 620 && !laws.wide, JSON.stringify(laws));
      await p.click('#w-fields label:nth-of-type(12)'); await p.waitForTimeout(500);
      say('phone laws: the chosen field is in view', await p.evaluate(() => { const c = document.querySelector('#w-fields input:checked').closest('label').getBoundingClientRect(); return c.left >= 0 && c.right <= innerWidth; }));
      await p.screenshot({ path: 'polish-laws-phone.png' });
      // the translation comes into view
      await p.evaluate(() => go('text')); await p.fill('#t-src', '今天天气很好，我们去公园散步吧。\n\n第二段：请把这份合同翻译成英文。'); await p.click('#t-go');
      await p.waitForFunction(() => document.getElementById('t-out').textContent.length > 5 && !document.getElementById('t-go').disabled); await p.waitForTimeout(700);
      const t = await p.evaluate(() => { const o = document.getElementById('t-out').getBoundingClientRect(), bar = document.querySelector('#text .stickbar').getBoundingClientRect(); return { top: o.top, room: bar.top - o.top }; });
      say('phone text: the translation is in view above the bar', t.top >= 0 && t.room > 200, JSON.stringify(t));
      await p.screenshot({ path: 'polish-text-phone.png' }); }
    await cx.close(); }
  console.log('polish:', good, 'of 11 right'); if (good === 11) console.log('polish ok');
  console.log('errors', JSON.stringify(errs)); await b.close(); })().catch(e => { console.error('FAIL', e.message.slice(0, 500)); process.exit(1); });
