// Click every button, link, switch and choice in every section, one at a time, and write down what goes wrong:
// a script error, a failed request, a control that does nothing, a page that ends up wider than the screen.
//   node clickall.js [desk|phone] [section ...]
const { chromium } = require('playwright');
const which = process.argv[2] || 'desk', only = process.argv.slice(3);
const VP = { desk: { width: 1366, height: 850 }, phone: { width: 393, height: 852 } }[which];
const CAP = process.env.CAP === undefined ? 3 : +process.env.CAP;   // 0: click every repeated row too
const SKIP = /^(quit|bk-in)$/;                       // quitting ends the app; the file chooser is tried separately
const SEL = ['button', 'a[href]', 'a[tabindex]', 'summary', 'input[type=checkbox]', 'input[type=radio]', 'select', '[role=button]'];
(async () => {
  const b = await chromium.launch({ args: ['--use-fake-device-for-media-stream', '--use-fake-ui-for-media-stream'], env: { ...process.env, LANG: 'C.UTF-8' } });
  const cx = await b.newContext({ viewport: VP, isMobile: which === 'phone', hasTouch: which === 'phone', permissions: ['camera', 'microphone', 'clipboard-read', 'clipboard-write'] });
  const p = await cx.newPage(); let errs = [], reqFail = [], outside = [];
  p.on('pageerror', e => errs.push(e.message.slice(0, 160)));
  p.on('console', m => { if (m.type() === 'error' && !/Failed to load resource|favicon/.test(m.text())) errs.push('console: ' + m.text().slice(0, 160)); });
  p.on('response', r => { const u = new URL(r.url()); if (u.hostname === '127.0.0.1' && r.status() >= 400 && !/favicon/.test(u.pathname)) reqFail.push(r.status() + ' ' + u.pathname); });
  p.on('dialog', d => d.dismiss().catch(() => {}));
  cx.on('page', async q => { outside.push(q.url() || 'new window'); await q.close().catch(() => {}); });          // links that open another window
  await cx.route(u => !/^(127\.0\.0\.1|localhost)$/.test(u.hostname), r => r.abort());                               // nothing leaves this machine
  const fresh = async () => { await p.goto('http://127.0.0.1:8765/'); await p.waitForFunction(() => window.LAB && ST.version && ST.routes); };
  await fresh();
  const sections = (await p.$$eval('section[id]', e => e.map(x => x.id))).filter(s => !only.length || only.includes(s));
  const report = []; let total = 0, skipped = 0; const seenKinds = {};
  // the health page shows most of its buttons only once a plan exists
  const prepare = async sec => { await p.evaluate(s => go(s), sec); await p.waitForTimeout(250);
    if (sec === 'fit') await p.evaluate(async () => { for (const [id, v] of [['h-age', '30'], ['h-height', '175'], ['h-weight', '170'], ['h-target', '150']]) document.getElementById(id).value = v; await fitGo(true); });
    if (sec === 'text') await p.evaluate(() => { const t = document.querySelector('#text textarea'); if (t && !t.value) { t.value = 'Good morning.'; t.dispatchEvent(new Event('input', { bubbles: true })); } }); };
  for (const sec of sections) {
    const all = SEL.map(x => `section#${sec} ${x}`).join(', ');
    await fresh(); await prepare(sec);
    // every state of the section worth walking through: its tabs, if it has any
    const tabs = sec === 'fit' ? await p.$$eval('#h-tabs button', e => e.map(x => x.dataset.tab)) : [''];
    for (const tab of tabs) {
      const enter = async () => { await fresh(); await prepare(sec); if (tab) { await p.click(`#h-tabs button[data-tab=${tab}]`); await p.waitForTimeout(150); } };
      await enter();
      const count = await p.$$eval(all, e => e.length);
      let dirty = false;
      for (let i = 0; i < count; i++) {
        if (dirty) { await enter(); dirty = false; }
        const h = (await p.$$(all))[i]; if (!h) continue;
        const info = await h.evaluate(e => ({ vis: !!e.offsetParent && !e.disabled && getComputedStyle(e).visibility !== 'hidden', tag: e.tagName, id: e.id, type: e.type || '', text: (e.textContent || e.value || e.getAttribute('aria-label') || '').trim().replace(/\s+/g, ' ').slice(0, 24), href: e.getAttribute('href') || '', checked: !!e.checked, label: e.closest('label') ? e.closest('label').textContent.trim().slice(0, 24) : '' }));
        if (!info.vis || SKIP.test(info.id)) continue;
        const chip = (info.type === 'radio' || info.type === 'checkbox') ? await h.evaluateHandle(e => e.closest('label') || e) : h;
        if (!(await chip.isVisible())) continue;                    // inside a closed fold: nothing a person could click
        // a list repeats the same control on every row: three of each kind are tried, the rest run the same code
        const kind = sec + '|' + tab + '|' + info.tag + '|' + (info.id ? '#' + info.id : info.text || info.label); seenKinds[kind] = (seenKinds[kind] || 0) + 1; if (CAP && !info.id && seenKinds[kind] > CAP) { skipped++; continue; }
        const name = `${sec}${tab ? '/' + tab : ''} · ${info.tag.toLowerCase()}${info.id ? '#' + info.id : ''} “${info.text || info.label}”`;
        errs = []; reqFail = []; outside = []; total++;
        // what counts as a response: the page changes, a request goes out, a window opens, focus moves, something is copied or downloaded
        await p.evaluate(() => { window.__n = 0; if (window.__o) window.__o.disconnect(); window.__o = new MutationObserver(m => { window.__n += m.length; }); window.__o.observe(document.body, { subtree: true, childList: true, attributes: true, characterData: true });
          window.__sec = document.querySelector('section.on').id; window.__clip = 0; window.__focus = document.activeElement; window.__full = 0; if (!window.__fs) { window.__fs = 1; const rf = Element.prototype.requestFullscreen; if (rf) Element.prototype.requestFullscreen = function () { window.__full++; return rf.apply(this, arguments).catch(() => {}); }; } const w = navigator.clipboard && navigator.clipboard.writeText; if (w && !navigator.clipboard.__spy) { navigator.clipboard.__spy = 1; navigator.clipboard.writeText = function (t) { window.__clip++; return w.call(this, t); }; } });
        let reqs = 0, dl = 0, chooser = 0; const onReq = () => reqs++, onDl = () => dl++, onCh = () => chooser++; p.on('request', onReq); p.on('download', onDl); p.on('filechooser', onCh);
        let clickErr = '';
        try { if (info.tag === 'SELECT') { const opts = await h.$$eval('option', o => o.map(x => x.value)); if (opts.length > 1) { const cur = await h.inputValue(); await h.selectOption(opts.find(v => v !== cur) || opts[0]); if ((await h.inputValue()) !== cur) reqs++; } else reqs++; }
          else { await chip.scrollIntoViewIfNeeded({ timeout: 2000 }).catch(() => {}); await chip.click({ timeout: 3000 }); } } catch (e) { clickErr = e.message.split('\n')[0].slice(0, 110); }
        await p.waitForTimeout(260);
        p.off('request', onReq); p.off('download', onDl); p.off('filechooser', onCh);
        const nowChecked = await h.evaluate(e => !!e.checked).catch(() => null);
        const after = await p.evaluate(() => ({ n: window.__n, sec: document.querySelector('section.on').id, was: window.__sec, clip: window.__clip, full: window.__full, focused: document.activeElement !== window.__focus && /^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement.tagName), wide: document.documentElement.scrollWidth > innerWidth + 1 })).catch(() => ({ n: 1, gone: true }));
        if (after.full) await p.evaluate(() => document.fullscreenElement && document.exitFullscreen()).catch(() => {});
        if (await p.$('#talk')) await p.evaluate(() => talkClose());          // the narrated player covers the page: close it, as a person would
        if (await p.$('#picfull')) await p.click('#picfull .talk-top button');   // so does a picture shown full screen
        const bad = [];
        if (clickErr) bad.push('点不到：' + clickErr);
        if (errs.length) bad.push('报错：' + [...new Set(errs)].join(' ‖ '));
        if (reqFail.length) bad.push('请求失败：' + [...new Set(reqFail)].join(' '));
        if (after.wide) bad.push('点完页面比屏幕宽');
        const responded = (nowChecked !== null && nowChecked !== info.checked) || (info.type === 'radio' && info.checked) || after.n > 0 || reqs > 0 || dl > 0 || chooser > 0 || outside.length > 0 || after.clip > 0 || after.full > 0 || after.focused || after.sec !== after.was || (info.href && /^https?:/.test(info.href));
        if (!clickErr && !responded) bad.push('点了没有任何反应');
        if (bad.length) report.push(name + '  →  ' + bad.join('；'));
        if (after.gone || after.sec !== sec || /^(e-clear|h-go|s-save|x-go|l-go|bk-out|upd2|upd)$/.test(info.id)) dirty = true;      // the walk continues from a clean section
        else if (tab && await p.evaluate(t => FIT.tab !== t, tab)) dirty = true;
      }
    }
    console.log(`${which} ${sec}: done`);
  }
  console.log(`\n${which}：一共点了 ${total} 个控件（另有 ${skipped} 个是列表里重复的同一种，每种点了三个），${report.length} 个有情况`);
  for (const r of report) console.log(' - ' + r);
  await b.close();
  process.exit(report.length ? 1 : 0);
})().catch(e => { console.error('FAIL', e.message.slice(0, 600)); process.exit(1); });
