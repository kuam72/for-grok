// The lab: every experiment that has a quantity to vary can be watched moving ("自动演示"): the quantity runs through its
// range by itself, the picture and the read-outs follow, the tasks are not ticked by watching, and stopping puts the
// quantity back. Also: speech to text can record now, and each key box links to the place where that key is made.
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ env: { ...process.env, LANG: 'C.UTF-8' }, args: ['--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream'] }); const errs = []; let good = 0, all = 0;
  const say = (name, ok, more) => { all++; if (ok) good++; else console.log('WRONG', name, more === undefined ? '' : JSON.stringify(more)); };
  for (const [name, vp] of [['desk', { width: 1366, height: 850 }], ['phone', { width: 393, height: 852 }]]) {
    const cx = await b.newContext({ viewport: vp, isMobile: name === 'phone', hasTouch: name === 'phone', permissions: ['microphone'] }); const p = await cx.newPage(); p.on('pageerror', e => errs.push(name + ': ' + e.message.slice(0, 200)));
    await p.goto('http://127.0.0.1:8765/'); await p.waitForFunction(() => window.LAB && ST.version && ST.routes);
    await p.evaluate(() => go('lab')); await p.waitForSelector('#lab-demo');
    // every experiment offers it (those with nothing to vary are the exception)
    const ids = await p.evaluate(() => LABS.map(l => l.id)); let with_ = 0;
    for (const id of ids) { await p.evaluate(x => LAB.open(x), id); if (await p.$('#lab-demo')) with_++; }
    say(name + ' almost every experiment can be watched', with_ >= ids.length - 6, { with_, of: ids.length });
    await p.evaluate(x => LAB.open(x), ids[0]); await p.waitForSelector('#lab-demo');
    const k = await p.$eval('#lab-demo-k', e => e.value), before = await p.evaluate(x => LAB.values[x], k), tasks = await p.$$eval('#lab-tasks li.done', e => e.length);
    await p.click('#lab-demo'); const seen = new Set(); for (let i = 0; i < 12; i++) { await p.waitForTimeout(250); seen.add(await p.evaluate(x => LAB.values[x], k)); }
    say(name + ' the quantity runs by itself and the slider follows', seen.size >= 5 && /停止演示/.test(await p.$eval('#lab-demo', e => e.textContent)) && (await p.evaluate(x => +document.querySelector('#lab-params [data-k="' + x + '"]').value === LAB.values[x], k)), [...seen].slice(0, 6));
    say(name + ' watching does not tick a task', (await p.$$eval('#lab-tasks li.done', e => e.length)) === tasks);
    await p.click('#lab-demo'); await p.waitForTimeout(200);
    say(name + ' stopping puts the quantity back', (await p.evaluate(x => LAB.values[x], k)) === before && /自动演示/.test(await p.$eval('#lab-demo', e => e.textContent)) && !(await p.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1)));
    // speech to text: record now
    await p.evaluate(() => go('audio')); await p.click('#a-rec'); await p.waitForFunction(() => /结束录音/.test(document.getElementById('a-rec').textContent)); await p.waitForTimeout(1600);
    await p.click('#a-rec'); await p.waitForFunction(() => /录了|转成文字|完成|上传中|没能|识别/.test(document.getElementById('a-rec-note').textContent + document.getElementById('a-result').textContent), null, { timeout: 15000 });
    say(name + ' a recording is made and handed over', /现在录音/.test(await p.$eval('#a-rec', e => e.textContent)) && /录音-\d{4}-\d{4}\.(webm|m4a)|完成/.test(await p.$eval('#a-result', e => e.textContent)), await p.$eval('#a-result', e => e.textContent.slice(0, 80)));
    // each key box says where to get the key
    await p.evaluate(() => go('settings')); await p.waitForSelector('#s-keys .getkey');
    say(name + ' where to get a key is a link', await p.$$eval('#s-keys .getkey', e => e.length >= 7 && e.every(a => /^https:\/\//.test(a.href) && a.target === '_blank')) && !(await p.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1)));
    await cx.close(); }
  console.log('lab demo, recording, key links:', good, 'of', all, 'right'); if (good === all && all === 12) console.log('lab demo ok');
  console.log('errors', JSON.stringify(errs)); await b.close(); })().catch(e => { console.error('FAIL', e.message.slice(0, 600)); process.exit(1); });
