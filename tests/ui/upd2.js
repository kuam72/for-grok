// "update now" in the page: progress, a failed download, the Android hand-over, and reconnecting after a restart
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const errs = [];
  for (const [name, vp] of [['desk', { width: 1366, height: 700 }], ['phone', { width: 393, height: 852 }]]) {
    const cx = await b.newContext({ viewport: vp, isMobile: name === 'phone', hasTouch: name === 'phone' }); const p = await cx.newPage(); p.on('pageerror', e => errs.push(name + ': ' + e.message));
    await p.goto('http://127.0.0.1:8765/'); await p.waitForFunction(() => window.LAB && ST.version);
    const info = { current: '0.7.0（第 10 次构建）', latest: '0.8.0（第 12 次构建）', newer: true, error: '', url: 'https://example.invalid/fanyi-setup.exe', page: 'https://github.com/kuam72/for-grok/releases', how: '手动说明', pip: false, file: 'fanyi-setup.exe', size: 31476624, sha256: 'ab', install: true, notes: '- 软件里可以一键更新\n- 设置里新增一键自检', signer: 'aa' };
    await p.route('**/api/update', r => r.request().method() === 'GET' ? r.fulfill({ contentType: 'application/json', body: JSON.stringify(info) }) : r.continue());
    const lines = arr => arr.map(x => JSON.stringify(x)).join('\n') + '\n';
    const text = async () => (await p.textContent('#s-upd')).replace(/\s+/g, ' ').slice(0, 230);
    const check = async () => { await p.evaluate(() => document.getElementById('upd2').click()); await p.waitForSelector('#upd-now'); };
    await check(); console.log(name, '1 offer   ->', await text(), '| h-scroll:', await p.evaluate(() => document.documentElement.scrollWidth > innerWidth));
    await p.screenshot({ path: `upd-${name}-offer.png` });
    // a download that fails
    await p.route('**/api/update/install', r => r.fulfill({ contentType: 'application/x-ndjson', body: lines([{ note: '正在下载新版本…' }, { got: 10485760, total: 31476624 }, { error: '新版本没能下载下来（URLError）。可以过一会儿再试；已经下载的部分会保留，下次接着下。' }]) }));
    await p.click('#upd-now'); await p.waitForFunction(() => /再试一次/.test(document.getElementById('s-upd').textContent));
    console.log(name, '2 failed  ->', await text(), '| buttons:', JSON.stringify(await p.$$eval('#s-upd button', e => e.map(x => x.textContent))), JSON.stringify(await p.$$eval('#s-upd a', e => e.map(x => x.textContent))));
    await p.unroute('**/api/update/install');
    // Android: hand-over, first without permission, then allowed; then a changed signature
    await check();
    await p.route('**/api/update/install', r => r.fulfill({ contentType: 'application/x-ndjson', body: lines([{ got: 63509124, total: 63509124 }, { done: true, apk: '/data/user/0/app.fanyi/files/update/fanyi.apk', signer: 'aa', latest: info.latest }]) }));
    await p.evaluate(() => { window.CALLS = []; window.ALLOW = false; window.FanyiNative = { signer: () => 'aa', installApk: path => { CALLS.push(path); return ALLOW ? '' : 'allow'; } }; });
    await p.click('#upd-now'); await p.waitForFunction(() => /已经允许/.test(document.getElementById('s-upd').textContent));
    console.log(name, '3 android ->', await text());
    await p.evaluate(() => { ALLOW = true; }); await p.click('#s-upd button'); console.log(name, '4 android ->', await text(), '| calls:', JSON.stringify(await p.evaluate(() => CALLS)));
    await check(); await p.evaluate(() => { window.FanyiNative.signer = () => 'bb'; }); await p.click('#upd-now'); await p.waitForFunction(() => /换了签名/.test(document.getElementById('s-upd').textContent));
    console.log(name, '5 resign  ->', await text());
    await p.evaluate(() => { delete window.FanyiNative; }); await p.unroute('**/api/update/install');
    // a computer: progress, then the app goes away and comes back; the page reloads and reports
    await check();
    await p.route('**/api/update/install', async r => { await r.fulfill({ contentType: 'application/x-ndjson', body: lines([{ note: '正在下载新版本…' }, { got: 31476624, total: 31476624 }, { note: '正在安装，装好后会自动重新打开…' }, { done: true, restart: true, latest: info.latest }]) }); });
    let phase = 0; const t0 = Date.now();
    await p.route(u => u.pathname === '/' && u.search.startsWith('?t='), r => { const dt = Date.now() - t0; if (dt < 2500) { phase = 1; return r.abort(); } phase = 2; return r.continue(); });
    await p.click('#upd-now'); await p.waitForFunction(() => /正在安装新版本/.test(document.getElementById('s-upd').textContent));
    console.log(name, '6 install ->', await text(), '| bar busy:', await p.$eval('.updbar', e => e.classList.contains('busy')));
    await p.screenshot({ path: `upd-${name}-installing.png` });
    await p.waitForEvent('load', { timeout: 15000 }); await p.waitForFunction(() => window.LAB && ST.version && !document.getElementById('newver').hidden, null, { timeout: 15000 });
    console.log(name, '7 back    ->', (await p.textContent('#newver')).replace(/\s+/g, ' '), '| phases seen:', phase);
    // and when the version after the restart is the expected one
    await p.evaluate(() => { save('upd.pending', ST.version_label || ST.version); updAfter(); });
    console.log(name, '8 success ->', (await p.textContent('#newver')).replace(/\s+/g, ' '), '| go hidden:', await p.$eval('#newver-go', e => e.hidden));
    await cx.close(); }
  console.log('errors', JSON.stringify(errs)); await b.close(); })().catch(e => { console.error('FAIL', e.message.slice(0, 600)); process.exit(1); });
