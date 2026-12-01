const { chromium } = require('playwright');
// name, width, height, insets top/bottom/side (CSS px) the way such a device reports them
const SIZES = [
  ['小屏安卓 320x568', 320, 568, 24, 0, 0], ['折叠屏合上 344x882', 344, 882, 40, 24, 0], ['安卓 360x800', 360, 800, 28, 16, 0], ['安卓大屏 412x915', 412, 915, 32, 20, 0],
  ['iPhone SE 375x667', 375, 667, 20, 0, 0], ['iPhone 393x852', 393, 852, 59, 34, 0], ['iPhone Pro Max 440x956', 440, 956, 62, 34, 0],
  ['iPhone SE 横屏 667x375', 667, 375, 0, 0, 0], ['iPhone 横屏 852x393', 852, 393, 0, 21, 59], ['iPhone Pro Max 横屏 956x440', 956, 440, 0, 21, 62], ['安卓横屏 800x360', 800, 360, 0, 0, 28], ['安卓大屏横屏 915x412', 915, 412, 0, 0, 32],
  ['折叠屏展开 竖 690x830', 690, 830, 40, 24, 0], ['折叠屏展开 近方形 768x840', 768, 840, 40, 24, 0], ['折叠屏展开 竖 716x1000', 716, 1000, 44, 24, 0],
  ['折叠屏展开 横 830x690', 830, 690, 30, 24, 0], ['折叠屏展开 横 840x768', 840, 768, 30, 24, 0], ['折叠屏展开 横 1000x716', 1000, 716, 30, 24, 0],
  ['平板竖 820x1180', 820, 1180, 24, 20, 0], ['平板横 1180x820', 1180, 820, 24, 20, 0], ['电脑 1360x900', 1360, 900, 0, 0, 0]];
const PAGES = ['home', 'text', 'file', 'image', 'scan', 'audio', 'live', 'learn', 'laws', 'lab', 'make', 'fit', 'code', 'settings'];
const inset = (t, b, s) => `:root{--sat:${t}px!important;--sab:${b}px!important;--sal:${s}px!important;--sar:${s}px!important}`;
const look = ([top, side]) => { const nav = document.querySelector('nav').getBoundingClientRect(), mainEl = document.querySelector('main'), main = mainEl.getBoundingClientRect(), sec = document.querySelector('section.on');
  const vis = [...sec.querySelectorAll('button,input,select,textarea,a,summary,canvas,video,.pane,.card')].filter(e => e.offsetParent && !e.closest('.seg,.daybar,.chips.strip,.strip .subj-row'));   // rows that scroll sideways by design are not counted
  const wide = vis.filter(e => { const r = e.getBoundingClientRect(); return r.width > 0 && (r.left < side - 1 || r.right > innerWidth - side + 1); }).map(e => (e.id || e.className || e.tagName).toString().slice(0, 16));
  const bad = [];
  if (document.documentElement.scrollWidth > innerWidth || mainEl.scrollWidth > mainEl.clientWidth + 1) bad.push('横向滚动');
  if (!(nav.bottom <= innerHeight + 0.5 && nav.top >= -0.5 && nav.left >= -0.5 && nav.right <= innerWidth + 0.5)) bad.push('菜单出界');
  if (main.top < top - 0.5) bad.push('内容钻到状态栏下');
  if (main.height < 180) bad.push('内容区太矮 ' + Math.round(main.height));
  if (wide.length) bad.push('超出屏幕: ' + wide.slice(0, 3).join(','));
  const navBtns = [...document.querySelectorAll('nav button')].filter(e => e.offsetParent); const cut = navBtns.filter(e => { const r = e.getBoundingClientRect(); return r.width < 40 || r.height < 28; }).length; if (cut) bad.push('菜单按钮太小 ' + cut);
  return bad; };
(async () => { const S = process.argv[2]; const b = await chromium.launch(); const errs = []; let total = 0, failed = 0;
  for (const [name, w, h, top, bottom, side] of SIZES) {
    const touch = !/电脑/.test(name); const cx = await b.newContext({ viewport: { width: w, height: h }, hasTouch: touch, isMobile: touch, deviceScaleFactor: 2 }); const p = await cx.newPage();
    p.on('pageerror', e => errs.push(name + ': ' + e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(name + ' console: ' + m.text().slice(0, 150)); });
    await p.goto('http://127.0.0.1:8765/'); await p.waitForFunction(() => window.LAB && typeof STUDY === 'object' && STUDY); await p.addStyleTag({ content: inset(top, bottom, side) });
    const out = [];
    for (const page of PAGES) { await p.evaluate(g => go(g), page); await p.waitForTimeout(110); total++; const bad = await p.evaluate(look, [top, side]); if (bad.length) { failed++; out.push(page + '[' + bad.join('；') + ']'); }
      if (page === 'lab') { const c = await p.evaluate(() => { const c = document.getElementById('lab-canvas'), r = c.getBoundingClientRect(), d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; let n = 0; for (let i = 3; i < d.length; i += 400) if (d[i] > 0) n++; return { w: Math.round(r.width), h: Math.round(r.height), painted: n, params: document.querySelectorAll('#lab-params .lab-row').length }; }); if (c.painted < 20 || c.w < 240 || c.h < 120 || !c.params) { failed++; out.push('lab 画面 ' + JSON.stringify(c)); } } }
    const shown = await p.evaluate(() => [...document.querySelectorAll('nav button')].filter(x => x.offsetParent).length);
    console.log((out.length ? '✗ ' : '✓ ') + name, '| 菜单项', shown, '|', out.length ? out.join('  ') : '14 个板块都正常');
    if (/393x852|852x393|768x840|1000x716|344x882/.test(name)) for (const page of ['home', 'lab', 'text']) { await p.evaluate(g => go(g), page); await p.waitForTimeout(150); await p.screenshot({ path: `${S}/SC-${w}x${h}-${page}.png` }); }
    await cx.close(); }
  // folding, unfolding and turning the phone while in use: nothing reloads, nothing is lost, the picture follows
  const cx = await b.newContext({ viewport: { width: 393, height: 852 }, hasTouch: true, isMobile: true }); const p = await cx.newPage(); p.on('pageerror', e => errs.push('turn: ' + e.message));
  await p.goto('http://127.0.0.1:8765/'); await p.waitForFunction(() => window.LAB && typeof STUDY === 'object' && STUDY);
  await p.evaluate(() => { go('text'); const t = document.querySelector('#text textarea'); t.value = '转屏以后这句话还在'; t.dispatchEvent(new Event('input')); window.__mark = 1; });
  const steps = [['合上竖屏', 344, 882], ['展开', 768, 840], ['展开后转横', 840, 768], ['直板机横屏', 852, 393], ['转回竖屏', 393, 852]]; let turnBad = [];
  for (const [label, w, h] of steps) { await p.setViewportSize({ width: w, height: h }); await p.waitForTimeout(200);
    for (const page of PAGES) { await p.evaluate(g => go(g), page); await p.waitForTimeout(60); total++; const bad = await p.evaluate(look, [0, 0]); if (bad.length) { failed++; turnBad.push(label + ' ' + page + '[' + bad.join('；') + ']'); } }
    const lab = await p.evaluate(() => { go('lab'); const c = document.getElementById('lab-canvas'), r = c.getBoundingClientRect(), par = c.parentElement.getBoundingClientRect(); return [Math.round(r.width), Math.round(par.width)]; }); if (lab[0] > lab[1] + 1 || lab[0] < lab[1] * 0.8) turnBad.push(label + ' 实验画面没跟着变 ' + lab); }
  const kept = await p.evaluate(() => [document.querySelector('#text textarea').value, window.__mark]);
  console.log('折叠/展开/转屏 5 步:', turnBad.length ? turnBad.join('  ') : '都正常', '| 输入的文字还在:', kept[0] === '转屏以后这句话还在', '| 页面没有重新加载:', kept[1] === 1);
  console.log('共检查', total, '个画面，有问题', failed, '个'); console.log('errors', JSON.stringify(errs.slice(0, 8))); await b.close(); })().catch(e => { console.error('FAIL', e.message.slice(0, 600)); process.exit(1); });
