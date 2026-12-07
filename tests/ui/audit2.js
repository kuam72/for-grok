// What the second audit found broken, checked: without a key a lesson opens its built-in text instead of failing, and
// the learner can mark it learnt and go to the next; the phone's back button closes the player and a recipe before it
// leaves the page; the screen is kept on while the player or a kitchen timer runs; a step's every time is a timer, also
// inside "跟着做"; formulas are shown and read as a teacher would; a sentence in English is read in an English voice.
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ env: { ...process.env, LANG: 'C.UTF-8' } }); const errs = []; let good = 0, all = 0;
  const say = (name, ok, more) => { all++; if (ok) good++; else console.log('WRONG', name, more === undefined ? '' : JSON.stringify(more)); };
  for (const [name, vp] of [['desk', { width: 1366, height: 850 }], ['phone', { width: 393, height: 852 }]]) {
    const cx = await b.newContext({ viewport: vp, isMobile: name === 'phone', hasTouch: name === 'phone' }); const p = await cx.newPage(); p.on('pageerror', e => errs.push(name + ': ' + e.message.slice(0, 200)));
    await p.goto('http://127.0.0.1:8765/'); await p.waitForFunction(() => window.LAB && ST.version && ST.routes && ST.courses);
    const wide = () => p.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1);
    // no key: "从头开始教我" opens the first lesson's text, nothing is sent
    await p.evaluate(() => { ST.configured = false; go('learn'); const r = document.querySelector('#e-subject input[value="物理"]'); r.checked = true; r.dispatchEvent(new Event('change', { bubbles: true })); });
    const first = await p.evaluate(() => ST.courses['物理'][0].topics[0]), second = await p.evaluate(() => ST.courses['物理'][0].topics[1]);
    await p.click('#e-quick [data-say] >> nth=0'); await p.waitForFunction(() => document.getElementById('e-text') && document.getElementById('e-text').open && document.querySelector('#e-text .ltextbody').childNodes.length);
    say(name + ' no key: the lesson text opens', (await p.evaluate(() => lessonNow)) === first && (await p.evaluate(() => lesson.length)) === 0 && /内置讲义/.test(await p.$eval('#e-status', e => e.textContent)) && !(await wide()));
    await p.click('#e-mastered'); await p.waitForFunction(() => document.getElementById('e-mastered') && document.getElementById('e-mastered').disabled);
    say(name + ' marked learnt without a key', (await p.evaluate(() => lessonDone())).includes(first) && (await p.$$eval('#e-road .stage .ghost.done', e => e.length)) === 1);
    await p.click('#e-next'); await p.waitForFunction(t => lessonNow === t && document.getElementById('e-text') && document.getElementById('e-text').open, second);
    say(name + ' next lesson opens its text', (await p.$eval('#e-text summary', e => e.textContent)).includes(second));
    // a formula in a lesson or the laws is shown as a formula
    await p.evaluate(() => { go('laws'); document.getElementById('w-q').value = '牛顿第二定律'; lawsShow(); });
    say(name + ' a law formula is shown the way a teacher writes it', (await p.$eval('#w-list code', e => e.textContent)).startsWith('F = m·a'));
    // the back button closes the player, then the page stays
    const depth0 = await p.evaluate(() => history.length);
    await p.click('#w-list .talkbtn'); await p.waitForSelector('#talk');
    say(name + ' the screen is kept on while the player runs', await p.evaluate(() => WAKE.why.has('talk')));
    await p.goBack(); await p.waitForFunction(() => !document.getElementById('talk'));
    say(name + ' back closes the player and stays on the page', (await p.evaluate(() => document.body.dataset.sec)) === 'laws' && !(await p.evaluate(() => WAKE.why.size)));
    await p.click('#w-list .talkbtn'); await p.waitForSelector('#talk'); await p.click('#talk-close'); await p.waitForTimeout(300);
    say(name + ' closing with the button leaves no step behind', (await p.evaluate(() => history.length)) <= depth0 + 1 && !(await p.evaluate(() => history.state && history.state.depth)) && (await p.evaluate(() => document.body.dataset.sec)) === 'laws');
    // a recipe: timers for every time in a step, back closes it
    await p.evaluate(() => { go('fit'); recOpen('中国·汤与粥/小米南瓜粥'); }); await p.waitForSelector('#rc-detail .rtimer');
    const labels = await p.$$eval('#rc-detail .rsteps li:nth-child(2) .rtimer', e => e.map(x => x.textContent));
    say(name + ' every time in a step is a timer', JSON.stringify(labels) === JSON.stringify(['计时 6～8 分钟', '计时 2 分钟']), labels);
    say(name + ' half minutes and rhythms', JSON.stringify(await p.evaluate(() => recTimes('煎 1 分半钟，再煮 4 到 5 分钟，每 10 分钟搅一次，炖 1.5 小时').map(x => [x.secs, x.label]))) === JSON.stringify([[90, '计时 1 分半'], [240, '计时 4～5 分钟'], [5400, '计时 1.5 小时']]));
    await p.click('#rc-detail .rsteps li:nth-child(2) .rtimer >> nth=1'); await p.waitForFunction(() => /还剩/.test(document.querySelector('#rc-detail .rsteps li:nth-child(2) .rtimer:nth-of-type(2)').textContent));
    say(name + ' the screen is kept on while a timer runs', await p.evaluate(() => WAKE.why.has('timer')));
    await p.click('#rc-talk'); await p.waitForSelector('#talk'); await p.click('#talk-next'); await p.click('#talk-next');
    await p.waitForSelector('#talk .talk-tools .rtimer');
    say(name + ' 跟着做 shows the step timers, the running one counting', /还剩/.test(await p.$eval('#talk .talk-tools .rtimer >> nth=1', e => e.textContent)) && !(await wide()));
    await p.goBack(); await p.waitForFunction(() => !document.getElementById('talk'));
    say(name + ' back closes the player first, the recipe stays', !!(await p.evaluate(() => RC.open)) && !!(await p.$('#rc-detail')));
    await p.goBack(); await p.waitForFunction(() => !RC.open);
    say(name + ' then back closes the recipe', (await p.evaluate(() => document.body.dataset.sec)) === 'fit' && !(await p.evaluate(() => WAKE.why.size)));
    // voices
    say(name + ' each line in its own voice', JSON.stringify(await p.evaluate(() => ['How are you?', '你好，hello', 'こんにちは', '안녕하세요', 'Bonjour, ça va ?'].map(voiceLang))) === JSON.stringify(['en-US', 'zh-CN', 'ja-JP', 'ko-KR', 'fr-FR']));
    say(name + ' a formula read in words', (await p.evaluate(() => talkSentences('位移是 `x = v0*t + a*t^2/2`。')[0])) === '位移是 x 等于 v0 乘 t 加 a 乘 t 的平方 除以 2。');
    await cx.close(); }
  console.log('second audit:', good, 'of', all, 'right'); if (good === all && all === 30) console.log('audit2 ok');
  console.log('errors', JSON.stringify(errs)); await b.close(); })().catch(e => { console.error('FAIL', e.message.slice(0, 600)); process.exit(1); });
