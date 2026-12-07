// Training along with the voice: a day's training opens in the player, one move per part with its picture; the move's
// how-to is said; "做完一组" counts the sets, starts the rest countdown and, after the last set, ticks the move off in
// today's list; a timed move has its timer; the screen is kept on; back closes the player.
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ env: { ...process.env, LANG: 'C.UTF-8' } }); const errs = []; let good = 0, all = 0;
  const say = (name, ok, more) => { all++; if (ok) good++; else console.log('WRONG', name, more === undefined ? '' : JSON.stringify(more)); };
  for (const [name, vp] of [['desk', { width: 1366, height: 850 }], ['phone', { width: 360, height: 760 }]]) {
    const cx = await b.newContext({ viewport: vp, isMobile: name === 'phone', hasTouch: name === 'phone' }); const p = await cx.newPage(); p.on('pageerror', e => errs.push(name + ': ' + e.message.slice(0, 200)));
    await p.goto('http://127.0.0.1:8765/'); await p.waitForFunction(() => window.LAB && ST.version && ST.routes);
    const wide = () => p.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1);
    await p.evaluate(() => go('fit')); await p.waitForSelector('#h-tabs button');
    await p.fill('#h-age', '30'); await p.fill('#h-height', '175'); await p.fill('#h-weight', '170'); await p.fill('#h-target', '145');
    await p.click('#h-go'); await p.waitForSelector('#h-prog');
    // make today a training day whatever the date, so that ticking off can be seen
    await p.evaluate(() => { const g = FIT.plan.programme.days, t = (new Date().getDay() + 6) % 7, d = g.find(x => !x.rest); g[t] = d; fitTab('today'); });
    await p.waitForSelector('#h-out .trainbtn');
    const day = await p.evaluate(() => FIT.plan.programme.days[(new Date().getDay() + 6) % 7]);
    const strength = day.blocks.find(x => x.items.some(i => /组/.test(i.dose))), move = strength.items.find(i => /组/.test(i.dose)), sets = +move.dose.match(/^(\d+)/)[1];
    await p.click('#h-out .trainbtn'); await p.waitForSelector('#talk');
    const n = await p.evaluate(() => TALK.segs.length), moves = day.blocks.reduce((k, x) => k + x.items.length, 0);
    say(name + ' one part per move, an opening and an end', n === moves + 2, { n, moves });
    say(name + ' the screen is kept on', await p.evaluate(() => WAKE.why.has('talk')));
    const at = await p.evaluate(m => TALK.segs.findIndex(s => s.head.startsWith(m + ' · ')), move.move);
    await p.evaluate(k => talkGo(k), at); await p.waitForSelector('#talk .trainset');
    const seg = await p.evaluate(() => ({ head: document.querySelector('#talk .talk-head').textContent, pic: !!document.querySelector('#talk .talk-pic'), lines: TALK.segs[TALK.i].lines }));
    say(name + ' the move is said: name, sets, how', seg.head.startsWith(move.move) && seg.lines[0].includes(move.move) && seg.lines[0].includes(sets + ' 组，每组') && seg.lines.some(l => /^起始：/.test(l)), seg);
    await p.click('#talk .trainset'); await p.waitForFunction(() => /还剩/.test(document.querySelector('#talk .cd[data-cd^="rest:"]').textContent));
    say(name + ' a set done starts the rest', (await p.$eval('#talk .trainset', e => e.textContent)).includes('1 / ' + sets) && await p.evaluate(() => WAKE.why.has('count')));
    for (let i = 1; i < sets; i++) await p.click('#talk .trainset');
    await p.waitForFunction(() => document.querySelector('#talk .trainset').disabled);
    say(name + ' all sets done: the rest stops, the move is ticked off today', (await p.$eval('#talk .trainset', e => e.textContent)).includes(sets + ' 组都做完了') && !(await p.evaluate(() => Object.keys(CD).length)) &&
      (await p.evaluate(m => [...document.querySelectorAll('#h-out .tick')].find(x => x.getAttribute('aria-label') === '完成：' + m).checked, move.move)));
    const timed = await p.evaluate(() => TALK.segs.findIndex(s => /秒|分钟/.test(s.head.split(' · ')[1] || '')));
    await p.evaluate(k => talkGo(k), timed); await p.waitForSelector('#talk .cd');
    say(name + ' a timed move has its timer', /^计时 \d/.test(await p.$eval('#talk .cd', e => e.textContent)) && !(await wide()));
    await p.screenshot({ path: `train-${name}.png` });
    await p.goBack(); await p.waitForFunction(() => !document.getElementById('talk'));
    say(name + ' back closes the player', (await p.evaluate(() => document.body.dataset.sec)) === 'fit');
    await cx.close(); }
  console.log('training along:', good, 'of', all, 'right'); if (good === all && all === 14) console.log("train ok");
  console.log('errors', JSON.stringify(errs)); await b.close(); })().catch(e => { console.error('FAIL', e.message.slice(0, 600)); process.exit(1); });
