// The download page: every kind of device is offered its own package, with the version, size and steps;
// it still works when the release pages cannot be read; nothing spills sideways on a phone.
const { chromium } = require('playwright');
const path = require('path');
const page_ = 'file://' + path.resolve(__dirname, '../../site/index.html');
const release = tag => ({ tag_name: tag, body: '说明\n<!-- changes -->\n- 第一条变化\n- 第二条变化\n<!-- /changes -->\nfanyi-version: 9.9.9 build 77\nfanyi-version-mac: 9.9.8 build 70\n',
  assets: ['fanyi-setup.exe', 'fanyi.exe', 'fanyi-mac.dmg', 'fanyi-mac-intel.dmg', 'fanyi.apk', 'fanyi-unsigned.ipa'].map((n, i) => ({ name: n, size: (30 + i) * 1048576, updated_at: '2026-12-01T00:00:00Z', digest: 'sha256:' + String(i).repeat(64) })) });
const UA = {
  win: ['Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36', 'Win32', 0, { width: 1280, height: 800 }],
  mac: ['Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Safari/605.1.15', 'MacIntel', 0, { width: 1280, height: 800 }],
  android: ['Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Mobile Safari/537.36', 'Linux armv81', 5, { width: 393, height: 852 }],
  iphone: ['Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1', 'iPhone', 5, { width: 390, height: 844 }],
  ipad: ['Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Safari/605.1.15', 'MacIntel', 5, { width: 820, height: 1180 }],
  wechat: ['Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Mobile Safari/537.36 MicroMessenger/8.0.50', 'Linux armv81', 5, { width: 360, height: 780 }],
  harmony: ['Mozilla/5.0 (Phone; OpenHarmony 5.0) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0 Safari/537.36 ArkWeb/4.1 Mobile', 'Linux', 5, { width: 360, height: 780 }],
  linux: ['Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36', 'Linux x86_64', 0, { width: 1280, height: 800 }],
};
const WANT = { win: 'fanyi-setup.exe', mac: 'fanyi-mac.dmg fanyi-mac-intel.dmg', android: 'fanyi.apk', iphone: 'fanyi-unsigned.ipa', ipad: 'fanyi-unsigned.ipa', wechat: 'fanyi.apk', harmony: 'fanyi.apk', linux: 'fanyi-setup.exe fanyi-mac.dmg fanyi.apk' };
(async () => { const b = await chromium.launch({ env: { ...process.env, LANG: 'C.UTF-8' } }); const errs = []; let good = 0;
  for (const [name, [ua, platform, touch, vp]] of Object.entries(UA)) {
    for (const online of [true, false]) {
      const cx = await b.newContext({ userAgent: ua, viewport: vp, colorScheme: name === 'android' ? 'dark' : 'light' }); const p = await cx.newPage();
      p.on('pageerror', e => errs.push(name + ': ' + e.message.slice(0, 200)));
      await p.addInitScript(([pf, tp]) => { Object.defineProperty(navigator, 'platform', { get: () => pf }); Object.defineProperty(navigator, 'maxTouchPoints', { get: () => tp }); Object.defineProperty(navigator, 'userAgentData', { get: () => undefined });
        HTMLCanvasElement.prototype.getContext = () => null; }, [platform, touch]);                     // a browser that does not say which chip it runs on
      await p.route('https://api.github.com/**', r => online ? r.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify(release(r.request().url().split('/').pop())) }) : r.abort());
      await p.goto(page_); await p.waitForFunction(() => document.documentElement.dataset.ready === '1');
      const files = (await p.$$eval('#mine-btns a', e => e.map(a => a.href.split('/').pop()))).join(' ');
      const hrefs = await p.$$eval('a[download]', e => e.map(a => a.href));
      const meta = await p.$eval('#mine-meta', e => e.textContent), notes = await p.$$eval('#mine-notes .note', e => e.map(x => x.textContent).join(' | '));
      const wide = await p.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1);
      const sums = await p.$$eval('#sums code', e => e.length), news = await p.$eval('#news', e => !e.hidden);
      const ok = files === WANT[name] && hrefs.length === 6 && hrefs.every(h => /^https:\/\/github\.com\/kuam72\/for-grok\/releases\/download\/(desktop|android|ios)-latest\/fanyi/.test(h)) && !wide
        && (online ? /9\.9\.[89]/.test(meta) && sums === 6 && news : /读不到/.test(meta) && sums === 0)
        && (name !== 'mac' || (/关于本机/.test(notes) && (!online || /9\.9\.8（第 70 次构建）/.test(meta)))) && (name !== 'wechat' || /在浏览器中打开/.test(notes)) && (name !== 'harmony' || /不能安装安卓应用/.test(notes));
      if (ok) good++; else console.log('WRONG', name, online ? 'online' : 'offline', '| offered:', files, '| meta:', meta, '| notes:', notes.slice(0, 80), '| links:', hrefs.length, '| sums:', sums, '| sideways:', wide);
      if (online && (name === 'android' || name === 'win')) await p.screenshot({ path: `site-${name}.png`, fullPage: true });
      await cx.close(); } }
  // mirror case: the page served from the publisher's own mirror, GitHub unreachable. The packages and the versions come from next to the page.
  const http = require('http'), fs = require('fs');
  const srv = http.createServer((q, r) => { const n = q.url.split('?')[0].replace(/^\//, '') || 'index.html';
    if (n === 'index.html') { r.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' }); return r.end(fs.readFileSync(path.resolve(__dirname, '../../site/index.html'))); }
    const m = n.match(/^(desktop|android|ios)-latest\.json$/); if (!m) { r.writeHead(404); return r.end(); }
    const j = release(n.replace('.json', '')); j.assets.forEach(a => { a.browser_download_url = 'http://127.0.0.1:' + srv.address().port + '/' + a.name; }); r.writeHead(200, { 'Content-Type': 'application/json' }); r.end(JSON.stringify(j)); });
  await new Promise(done => srv.listen(0, '127.0.0.1', done));
  { const cx = await b.newContext({ userAgent: UA.android[0], viewport: UA.android[3] }); const p = await cx.newPage(); p.on('pageerror', e => errs.push('mirror: ' + e.message.slice(0, 200)));
    await p.route('https://api.github.com/**', r => r.abort());
    await p.goto('http://127.0.0.1:' + srv.address().port + '/index.html'); await p.waitForFunction(() => document.documentElement.dataset.ready === '1');
    const hrefs = await p.$$eval('a[download]', e => e.map(a => a.href)), meta = await p.$eval('#mine-meta', e => e.textContent), notes = await p.$$eval('#mine-notes .note', e => e.map(x => x.textContent).join(' | '));
    const ok = hrefs.length === 6 && hrefs.every(h => h.startsWith('http://127.0.0.1:' + srv.address().port + '/fanyi')) && /9\.9\.9/.test(meta) && /国内下载线路/.test(notes) && (await p.$$eval('#sums code', e => e.length)) === 6;
    console.log('mirror case:', ok ? 'ok' : 'WRONG ' + JSON.stringify({ hrefs, meta, notes })); if (!ok) good = -99; await cx.close(); }
  srv.close();
  console.log('download page:', good, 'of', Object.keys(UA).length * 2, 'cases right'); if (good === Object.keys(UA).length * 2) console.log('download page ok');
  console.log('errors', JSON.stringify(errs)); await b.close(); })().catch(e => { console.error('FAIL', e.message.slice(0, 500)); process.exit(1); });
