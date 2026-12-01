const { chromium } = require('playwright');
// name, width, height, insets top/bottom/side (CSS px) the way such a device reports them
const SIZES = [
  ['小窗口 1024x600', 1024, 600, 0, 0, 0], ['Windows 笔记本 1366x768（网页区约 1366x650）', 1366, 650, 0, 0, 0], ['Windows 笔记本 125% 缩放 1536x730', 1536, 730, 0, 0, 0], ['Windows 笔记本 150% 缩放 1280x600', 1280, 600, 0, 0, 0],
  ['MacBook Air 13 1470x840', 1470, 840, 0, 0, 0], ['MacBook Pro 14 1512x870', 1512, 870, 0, 0, 0], ['MacBook Pro 16 1728x1000', 1728, 1000, 0, 0, 0],
  ['台式机 1920x950', 1920, 950, 0, 0, 0], ['iMac 24 2240x1150', 2240, 1150, 0, 0, 0], ['27 寸 2560x1300', 2560, 1300, 0, 0, 0], ['带鱼屏 3440x1300', 3440, 1300, 0, 0, 0], ['4K 不缩放 3840x2000', 3840, 2000, 0, 0, 0],
  ['半屏并排 960x1000', 960, 1000, 0, 0, 0], ['窄窗口 700x900', 700, 900, 0, 0, 0], ['软件窗口 1280x860', 1280, 860, 0, 0, 0]];
const PAGES = ['home', 'text', 'file', 'image', 'scan', 'audio', 'live', 'learn', 'laws', 'lab', 'make', 'fit', 'code', 'settings'];
const inset = (t, b, s) => `:root{--sat:${t}px!important;--sab:${b}px!important;--sal:${s}px!important;--sar:${s}px!important}`;
const look = ([top, side]) => { const nav = document.querySelector('nav').getBoundingClientRect(), mainEl = document.querySelector('main'), main = mainEl.getBoundingClientRect(), sec = document.querySelector('section.on');
  const vis = [...sec.querySelectorAll('button,input,select,textarea,a,summary,canvas,video,.pane,.card')].filter(e => e.offsetParent && !e.closest('.chips.strip,.strip .subj-row'));   // rows that scroll sideways by design are not counted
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
    const touch = false; const cx = await b.newContext({ viewport: { width: w, height: h }, hasTouch: touch, isMobile: touch, deviceScaleFactor: /MacBook|iMac/.test(name) ? 2 : /125%/.test(name) ? 1.25 : /150%/.test(name) ? 1.5 : 1 }); const p = await cx.newPage();
    p.on('pageerror', e => errs.push(name + ': ' + e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(name + ' console: ' + m.text().slice(0, 150)); });
    await p.goto('http://127.0.0.1:8765/'); await p.waitForFunction(() => window.LAB && typeof STUDY === 'object' && STUDY); await p.addStyleTag({ content: inset(top, bottom, side) });
    const out = [];
    for (const page of PAGES) { await p.evaluate(g => go(g), page); await p.waitForTimeout(110); total++; const bad = await p.evaluate(look, [top, side]); if (bad.length) { failed++; out.push(page + '[' + bad.join('；') + ']'); }
      if (page === 'lab') { const c = await p.evaluate(() => { const c = document.getElementById('lab-canvas'), r = c.getBoundingClientRect(), d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; let n = 0; for (let i = 3; i < d.length; i += 400) if (d[i] > 0) n++; return { w: Math.round(r.width), h: Math.round(r.height), painted: n, params: document.querySelectorAll('#lab-params .lab-row').length }; }); if (c.painted < 20 || c.w < 240 || c.h < 120 || !c.params) { failed++; out.push('lab 画面 ' + JSON.stringify(c)); } } }
    const shown = await p.evaluate(() => { const n = document.querySelector('nav'), last = [...n.querySelectorAll('button')].filter(x => x.offsetParent).pop().getBoundingClientRect(); go('lab'); const sec = document.querySelector('section.on').getBoundingClientRect(), c = document.getElementById('lab-canvas'); return [...document.querySelectorAll('nav button')].filter(x => x.offsetParent).length + ' | 侧栏' + (n.scrollHeight > n.clientHeight + 1 ? '可滚动' : '完整显示') + ' | 内容宽 ' + Math.round(sec.width) + ' | 实验画面 ' + c.clientWidth + 'x' + c.clientHeight + ' 清晰度 ' + (c.width / c.clientWidth).toFixed(2); });
    console.log((out.length ? '✗ ' : '✓ ') + name, '| 菜单项', shown, '|', out.length ? out.join('  ') : '14 个板块都正常');
    if (/1366x768|MacBook Air|27 寸|带鱼屏/.test(name)) for (const page of ['home', 'lab', 'text']) { await p.evaluate(g => go(g), page); await p.waitForTimeout(150); await p.screenshot({ path: `${S}/SC-${w}x${h}-${page}.png` }); }
    await cx.close(); }
  console.log('共检查', total, '个画面，有问题', failed, '个'); console.log('errors', JSON.stringify(errs.slice(0, 8))); await b.close(); })().catch(e => { console.error('FAIL', e.message.slice(0, 600)); process.exit(1); });
