// Listening instead of reading: a law, a lesson, a product and a recipe can each be played like a video — the picture
// of each part, its heading, the sentence being spoken as a subtitle — with pause, previous and next; a recipe waits
// after each step until the cook says next. Without a speech voice the subtitles still move on.
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ env: { ...process.env, LANG: 'C.UTF-8' } }); const errs = []; let good = 0, all = 0;
  const say = (name, ok, more) => { all++; if (ok) good++; else console.log('WRONG', name, more === undefined ? '' : JSON.stringify(more)); };
  for (const [name, vp] of [['desk', { width: 1366, height: 850 }], ['phone', { width: 360, height: 760 }]]) {
    const cx = await b.newContext({ viewport: vp, isMobile: name === 'phone', hasTouch: name === 'phone' }); const p = await cx.newPage(); p.on('pageerror', e => errs.push(name + ': ' + e.message.slice(0, 200)));
    await p.goto('http://127.0.0.1:8765/'); await p.waitForFunction(() => window.LAB && ST.version && ST.routes);
    const wide = () => p.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1);
    const state = () => p.evaluate(() => ({ head: (document.querySelector('#talk .talk-head') || {}).textContent || '', sub: document.getElementById('talk-sub').textContent, i: TALK.i, n: TALK.segs.length, play: document.getElementById('talk-play').textContent, pic: !!document.querySelector('#talk .talk-pic'), big: (document.querySelector('#talk .talk-big') || {}).textContent || '', lit: document.querySelectorAll('#talk-lit .now').length }));
    // a law
    await p.evaluate(() => go('laws')); await p.fill('#w-q', '牛顿第二定律'); await p.waitForFunction(() => [...document.querySelectorAll('#w-list .law h3')].some(h => h.textContent.startsWith('牛顿第二定律')));
    await p.evaluate(() => [...document.querySelectorAll('#w-list .law')].find(x => x.querySelector('h3').textContent.startsWith('牛顿第二定律')).querySelector('.talkbtn').click());
    await p.waitForSelector('#talk'); await p.evaluate(() => { TALK.rate = 40; });
    const a = await state();
    say(name + ' a law plays: heading, formula, spoken line', a.head === '牛顿第二定律' && /F = m·a/.test(a.big) && /F 等于 m 乘 a/.test(a.sub) && a.n >= 5 && !(await wide()), a);
    await p.waitForFunction(() => TALK.i >= 1, null, { timeout: 15000 });
    { const s2 = await state(); say(name + ' it moves on by itself', ['公式里的每个字母', '看图'].includes(s2.head), s2); }
    await p.click('#talk-play'); const paused = await state(); await p.waitForTimeout(1600);
    say(name + ' pause holds it', paused.play === '继续' && (await state()).i === paused.i && (await state()).sub === paused.sub, paused);
    await p.click('#talk-next'); await p.click('#talk-prev'); await p.keyboard.press('Escape');
    say(name + ' Escape closes it', !(await p.$('#talk')) && !(await p.evaluate(() => document.body.classList.contains('talking'))));
    // a lesson with its drawings
    await p.evaluate(() => { go('learn'); const r = document.querySelector('#e-subject input[value="物理"]'); r.checked = true; r.dispatchEvent(new Event('change', { bubbles: true })); lessonNow = '抛体运动'; lessonExtra(); });
    await p.waitForSelector('#e-talk'); await p.click('#e-talk'); await p.waitForSelector('#talk'); await p.evaluate(() => { TALK.rate = 40; });
    await p.waitForFunction(() => document.querySelector('#talk .talk-pic'), null, { timeout: 20000 });
    say(name + ' a lesson plays with its drawings', await p.evaluate(() => { const i = document.querySelector('#talk .talk-pic'); return i.complete && i.naturalWidth > 0 && i.getBoundingClientRect().right <= innerWidth + 1; }) && !(await wide()));
    await p.click('#talk-close');
    // a product map with its diagram
    await p.evaluate(() => go('make')); await p.waitForSelector('#m-body .talkbtn'); await p.click('#m-body .talkbtn'); await p.waitForSelector('#talk .talk-pic');
    say(name + ' a product plays over its diagram', await p.evaluate(() => /\/api\/product\/diagram/.test(document.querySelector('#talk .talk-pic').src)) && (await state()).n >= 8);
    await p.click('#talk-close');
    // a recipe: one step at a time, waiting for the cook
    await p.evaluate(() => { go('fit'); fitTab('recipes'); }); await p.waitForSelector('#rc-list .rcard'); await p.fill('#rc-q', '宫保鸡丁');
    await p.waitForFunction(() => document.querySelectorAll('#rc-list .rcard').length === 1); await p.click('#rc-list .rcard'); await p.waitForSelector('#rc-talk');
    await p.click('#rc-more'); await p.waitForSelector('#rc-talk'); await p.click('#rc-talk'); await p.waitForSelector('#talk'); await p.evaluate(() => { TALK.rate = 40; });
    const lines = await p.evaluate(() => TALK.segs[0].lines.join('|'));
    say(name + ' the recipe begins with what to get ready, in today\'s amounts', /人的量/.test(await p.$eval('#talk .talk-top b', e => e.textContent)) && /生抽 \d+(\.5)? 克/.test(lines), lines.slice(0, 120));
    await p.click('#talk-next'); await p.waitForFunction(() => /这一步做完了/.test(document.getElementById('talk-sub').textContent), null, { timeout: 30000 });
    const w = await state(); await p.waitForTimeout(1500);
    say(name + ' after a step it waits for the cook', /^第 1 步/.test(w.head) && /\d+ 克/.test(w.big) && w.sub === '这一步做完了，点“下一步”接着讲。' && (await state()).i === w.i && w.play === '继续' && (await p.$eval('#talk-next', e => e.textContent.trim())) === '下一步', w);
    await p.click('#talk-next'); await p.waitForFunction(() => TALK.i === 2);
    say(name + ' next goes on to the next step, the sentence read lit up', /^第 2 步/.test((await state()).head) && (await state()).lit === 1 && !(await wide()));
    await p.screenshot({ path: `talk-${name}.png` }); await p.click('#talk-close');
    await cx.close(); }
  console.log('listening:', good, 'of', all, 'right'); if (good === all && all === 18) console.log('talk ok');
  console.log('errors', JSON.stringify(errs)); await b.close(); })().catch(e => { console.error('FAIL', e.message.slice(0, 600)); process.exit(1); });
