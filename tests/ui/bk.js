// backup and restore: export, wipe, import, and everything is back
const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const b = await chromium.launch(); const errs = [];
  for (const [name, vp] of [['desk', { width: 1366, height: 800 }], ['phone', { width: 393, height: 852 }]]) {
    const cx = await b.newContext({ viewport: vp, isMobile: name === 'phone', hasTouch: name === 'phone', acceptDownloads: true }); const p = await cx.newPage(); p.on('pageerror', e => errs.push(name + ': ' + e.message));
    await p.goto('http://127.0.0.1:8765/'); await p.waitForFunction(() => window.LAB && ST.version);
    const tok = await p.evaluate(() => TOKEN);
    const post = (path, body) => p.evaluate(async ([path, body]) => (await (await api(path, { method: 'POST', body: JSON.stringify(body) })).json()), [path, body]);
    await post('/api/settings', { keys: { deepseek: 'sk-test-12345' }, models: { brain: 'my-model' } });
    await p.evaluate(() => { save('done.数学.加法', '1'); save('hud.size', '48'); save('upd.last', '123'); go('settings'); });
    const [dl] = await Promise.all([p.waitForEvent('download'), p.click('#bk-out')]);
    const file = `backup-${name}.json`; await dl.saveAs(file); const data = JSON.parse(fs.readFileSync(file, 'utf8'));
    console.log(name, 'export ->', (await p.textContent('#bk-res')).slice(0, 60), '| file:', dl.suggestedFilename(), '| keys:', JSON.stringify(Object.keys(data.config.keys)), 'model:', data.config.models && data.config.models.brain, '| local:', JSON.stringify(Object.keys(data.local)), '| upd.* left out:', !Object.keys(data.local).some(k => k.includes('upd.')));
    // wipe
    await post('/api/settings', { remove: ['deepseek'], models: { brain: '' } }); await p.evaluate(() => localStorage.clear());
    await p.reload(); await p.waitForFunction(() => window.LAB && ST.version);
    console.log(name, 'wiped  -> key saved:', await p.evaluate(() => !!ST.keys.deepseek), '| progress:', await p.evaluate(() => load('done.数学.加法')));
    await p.evaluate(() => go('settings'));
    // a file that is not a backup
    fs.writeFileSync('notbackup.json', '{"hello":1}'); await p.setInputFiles('#bk-file', 'notbackup.json'); await p.waitForFunction(() => /不是/.test(document.getElementById('bk-res').textContent));
    console.log(name, 'wrong file ->', await p.textContent('#bk-res'));
    await p.setInputFiles('#bk-file', file); await p.waitForSelector('#bk-yes'); console.log(name, 'ask    ->', (await p.textContent('#bk-res')).slice(0, 80));
    await Promise.all([p.waitForEvent('load'), p.click('#bk-yes')]); await p.waitForFunction(() => window.LAB && ST.version && ST.keys);
    console.log(name, 'import -> key saved:', await p.evaluate(() => !!ST.keys.deepseek), '| progress:', await p.evaluate(() => load('done.数学.加法')), '| hud.size:', await p.evaluate(() => load('hud.size')));
    // without keys: the keys on the device stay
    await p.evaluate(() => { go('settings'); document.getElementById('bk-keys').checked = false; });
    const [dl2] = await Promise.all([p.waitForEvent('download'), p.click('#bk-out')]); await dl2.saveAs('nokeys.json'); const d2 = JSON.parse(fs.readFileSync('nokeys.json', 'utf8'));
    await p.setInputFiles('#bk-file', 'nokeys.json'); await p.waitForSelector('#bk-yes'); await Promise.all([p.waitForEvent('load'), p.click('#bk-yes')]); await p.waitForFunction(() => window.LAB && ST.version && ST.keys);
    console.log(name, 'no-key backup -> keys in file:', Object.keys(d2.config.keys).length, '| key on device kept:', await p.evaluate(() => !!ST.keys.deepseek), '| h-scroll:', await p.evaluate(() => { go('settings'); return document.documentElement.scrollWidth > innerWidth; }));
    await p.$eval('#bk-out', e => e.scrollIntoView({ block: 'center' })); await p.screenshot({ path: `bk-${name}.png` });
    await post('/api/settings', { remove: ['deepseek'] }); await cx.close(); }
  console.log('errors', JSON.stringify(errs)); await b.close(); })().catch(e => { console.error('FAIL', e.message.slice(0, 600)); process.exit(1); });
