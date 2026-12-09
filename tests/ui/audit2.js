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
    const labels = await p.$$eval('#rc-detail .rsteps li', e => e.slice(1, 4).map(l => [...l.querySelectorAll('.rtimer')].map(x => x.textContent)));
    say(name + ' every time in a step is a timer', JSON.stringify(labels) === JSON.stringify([['计时 6～8 分钟'], ['计时 2 分钟'], ['计时 25 分钟']]), labels);
    say(name + ' half minutes and rhythms', JSON.stringify(await p.evaluate(() => recTimes('煎 1 分半钟，再煮 4 到 5 分钟，每 10 分钟搅一次，炖 1.5 小时').map(x => [x.secs, x.label]))) === JSON.stringify([[90, '计时 1 分半'], [240, '计时 4～5 分钟'], [5400, '计时 1.5 小时']]));
    // without scales: about how many or how many spoonfuls, next to the grams, in the list and in the steps
    say(name + ' grams come with a count or spoonfuls', JSON.stringify(await p.evaluate(() => [['鸡蛋', 150], ['鸡蛋', 25], ['蒜', 10], ['盐', 2.5], ['盐', 0.5], ['生抽', 15], ['烹调油', 20], ['水', 30], ['水', 280], ['白胡椒粉', 0.5], ['白糖', 5], ['香醋', 0.5], ['鸡胸肉', 200]].map(x => recHandy(x[0], x[1]))))
      === JSON.stringify(['约 3 个', '约半个', '约 2 瓣', '约半茶匙', '一小撮', '约 1 汤匙', '约 1 汤匙半', '约 2 汤匙', '约 280 毫升', '约 1/4 茶匙', '约 1 茶匙多一点', '几滴', '']));
    say(name + ' the dish shows them', /约 \d+ 毫升/.test(await p.$eval('#rc-detail .ritems .handy', e => e.textContent)) && /（约 \d+ 毫升）/.test(await p.$eval('#rc-detail .rsteps .handy', e => e.textContent)) && !(await wide()));
    // a step that uses a technique shows its drawing on a tap
    await p.click('#rc-detail .rsteps li:nth-child(1) .howbtn'); await p.waitForFunction(() => { const i = document.querySelector('#rc-detail .rsteps li:nth-child(1) .howpic img'); return i && i.complete && i.naturalWidth > 0; });
    say(name + ' a step shows the drawing of its technique', (await p.$eval('#rc-detail .rsteps li:nth-child(1) .howbtn', e => e.textContent)).includes('切块') && /切块/.test(await p.$eval('#rc-detail .rsteps li:nth-child(1) .howpic figcaption', e => e.textContent)) && !(await wide()));
    await p.click('#rc-detail .rsteps li:nth-child(1) .howbtn');
    say(name + ' a second tap hides it', await p.$eval('#rc-detail .rsteps li:nth-child(1) .howpic', e => e.hidden));
    await p.click('#rc-detail .rsteps li:nth-child(3) .rtimer'); await p.waitForFunction(() => /还剩/.test(document.querySelector('#rc-detail .rsteps li:nth-child(3) .rtimer').textContent));
    say(name + ' the screen is kept on while a timer runs', await p.evaluate(() => WAKE.why.has('timer')));
    await p.click('#rc-talk'); await p.waitForSelector('#talk'); await p.click('#talk-next'); await p.click('#talk-next'); await p.click('#talk-next');
    await p.waitForFunction(() => [...document.querySelectorAll('#talk .talk-tools .rtimer')].some(e => /还剩/.test(e.textContent)), null, { timeout: 8000 }).catch(() => {});   // the third click may land a moment later
    say(name + ' 跟着做 shows the step timers, the running one counting', (await p.$$eval('#talk .talk-tools .rtimer', e => e.some(x => /还剩/.test(x.textContent)))) && !(await wide()));
    await p.waitForFunction(() => { const i = document.querySelector('#talk .talk-how img'); return i && i.complete && i.naturalWidth > 0; });
    say(name + ' 跟着做 shows the drawing and says what it means the first time', await p.evaluate(() => TALK.segs[3].lines.some(x => x.startsWith('看图：撇浮沫')) && document.querySelector('#talk .talk-how figcaption').textContent === '撇浮沫'));
    say(name + ' the drawing fits on the screen', await p.evaluate(() => { const r = document.querySelector('#talk .talk-how img').getBoundingClientRect(); return r.right <= innerWidth + 1 && r.height <= innerHeight * 0.31; }));
    await p.goBack(); await p.waitForFunction(() => !document.getElementById('talk'));
    say(name + ' back closes the player first, the recipe stays', !!(await p.evaluate(() => RC.open)) && !!(await p.$('#rc-detail')));
    await p.goBack(); await p.waitForFunction(() => !RC.open);
    say(name + ' then back closes the recipe', (await p.evaluate(() => document.body.dataset.sec)) === 'fit' && !(await p.evaluate(() => WAKE.why.size)));
    // an example's answer is checked
    say(name + ' numbers read from an answer', JSON.stringify(await p.evaluate(() => numsIn('35%，7/20、5.8e5 和 5.8×10^5，1370 亿，1,200'))) === JSON.stringify([35, 0.35, 580000, 580000, 137000000000, 1200]));
    const graded = await p.evaluate(() => { const g = gradeBox({ nums: [250, 12.5] }); document.getElementById('e-example').append(g); const i = g.querySelector('input'), b = g.querySelector('button'), r = [];
      for (const v of ['', '250', '250 12.49']) { i.value = v; b.click(); r.push(g.querySelector('p').textContent.slice(0, 12)); } g.remove(); return r; });
    say(name + ' an answer is checked: none, part, all', graded[0] === '先填一个数。' && graded[1].startsWith('对上了 1 / 2') && graded[2].startsWith('✓ 对了'), graded);
    // favourites, and the size of everything
    await p.evaluate(() => { go('laws'); document.getElementById('w-q').value = '牛顿第二定律'; lawsShow(); });
    await p.click('#w-list .favbtn'); await p.evaluate(() => go('home'));
    say(name + ' a law kept is on the home page, and opens', (await p.$eval('#favs', e => !e.hidden && e.textContent.includes('定律 · 牛顿第二定律'))) && await (async () => { await p.click('#favs .favrow button'); return (await p.evaluate(() => document.body.dataset.sec)) === 'laws'; })());
    await p.evaluate(() => { go('settings'); const s = document.getElementById('s-zoom'); s.value = '1.3'; s.dispatchEvent(new Event('change')); go('home'); });
    say(name + ' everything larger, nothing sideways', (await p.evaluate(() => document.documentElement.style.zoom)) === '1.3' && !(await wide()));
    await p.evaluate(() => { const s = document.getElementById('s-zoom'); s.value = '1'; s.dispatchEvent(new Event('change')); });
    // the colours chosen by hand: black for AR glasses, dark, light, and back to the system's
    const colours = v => p.evaluate(v => { const s = document.getElementById('s-theme'); s.value = v; s.dispatchEvent(new Event('change')); const b = getComputedStyle(document.body), m = x => x.match(/\d+/g).slice(0, 3).map(Number);
      return { bg: m(b.backgroundColor), ink: m(b.color), kept: localStorage.getItem('fanyi.theme'), set: document.documentElement.dataset.theme || '' }; }, v);
    const black = await colours('black'); await p.evaluate(() => go('fit')); const blackWide = await wide();
    say(name + ' pure black for AR glasses, light letters, remembered', black.bg.join() === '0,0,0' && Math.min(...black.ink) > 180 && black.kept === 'black' && black.set === 'black' && !blackWide, black);
    const dark = await colours('dark'), light = await colours('light');
    say(name + ' dark and light by hand, whatever the system says', Math.max(...dark.bg) < 40 && Math.min(...dark.ink) > 180 && Math.min(...light.bg) > 200 && Math.max(...light.ink) < 90, { dark, light });
    const back = await colours(''); await p.evaluate(() => go('home'));
    say(name + ' back to the system', back.set === '' && !back.kept && Math.min(...back.bg) > 200 && (await p.evaluate(() => document.documentElement.style.colorScheme)) === '', back);
    // the word book: added from a translation, reviewed, back after a day when remembered, again today when forgotten
    await p.evaluate(() => { go('learn'); document.getElementById('v-card').open = true; }); await p.click('#v-list');
    say(name + ' an empty word book says how to fill it', /还没有单词[\s\S]*加入单词本/.test(await p.$eval('#v-all', e => e.textContent)));
    await p.click('#v-list');
    await p.evaluate(() => { go('text'); document.getElementById('t-src').value = 'reliable'; document.getElementById('t-out').textContent = '可靠的'; document.getElementById('t-word').click(); });
    const added = await p.evaluate(() => vWords());
    say(name + ' a translated word goes into the word book', added.length === 1 && added[0].w === 'reliable' && added[0].m === '可靠的' && (await p.$eval('#t-status', e => e.textContent)).startsWith('✓'));
    await p.evaluate(() => { vAdd('sturdy', '结实的'); go('learn'); document.getElementById('v-card').open = true; }); await p.click('#v-go');
    await p.click('.vcard .primary'); await p.click('.vcard [data-how="2"]'); await p.click('.vcard .primary'); await p.click('.vcard [data-how="0"]');
    const after = await p.evaluate(() => vWords().map(x => [x.w, x.box, x.due - vToday()]));
    say(name + ' remembered comes back tomorrow, forgotten comes again today', JSON.stringify(after) === JSON.stringify([['reliable', 1, 1], ['sturdy', 0, 0]]) && !!(await p.$('.vcard .vword')) && !(await wide()), after);
    await p.evaluate(() => save('vocab', '[]'));
    // a part without a picture shows its points, the one being said lit; a diagram can be seen on the whole screen
    await p.evaluate(() => talkOpen('试', [{ head: '要点', lines: ['第一句。', '第二句。', '第三句。'] }]));
    say(name + ' a part without a picture shows its points', (await p.$$eval('#talk .talk-points li', e => e.length)) === 3 && (await p.$$eval('#talk .talk-points li.now', e => e.length)) === 1);
    await p.click('#talk-close');
    await p.evaluate(() => go('make')); await p.waitForSelector('#make button, #make .tile, #make [data-p]');
    await p.evaluate(() => picFull('/api/product/diagram?' + qs({ name: '智能手机', k: TOKEN }), '智能手机的结构图'));
    say(name + ' a diagram on the whole screen, back closes it', !!(await p.$('#picfull img')) && await (async () => { await p.goBack(); await p.waitForFunction(() => !document.getElementById('picfull')); return (await p.evaluate(() => document.body.dataset.sec)) === 'make'; })());
    // the product talk-through lights the part it speaks about on the diagram
    await p.click('#m-body .talkbtn'); await p.evaluate(() => talkGo(1)); await p.waitForFunction(() => { const i = document.querySelector('#talk .talk-pic'); return i && i.complete && i.naturalWidth > 0; });
    say(name + ' the product talk lights the part being spoken about', await p.evaluate(() => { const u = new URL(document.querySelector('#talk .talk-pic').src); return u.searchParams.get('lit') === TALK.segs[1].head && !!TALK.segs[1].head; }));
    await p.click('#talk-close');
    // voices
    say(name + ' each line in its own voice', JSON.stringify(await p.evaluate(() => ['How are you?', '你好，hello', 'こんにちは', '안녕하세요', 'Bonjour, ça va ?'].map(voiceLang))) === JSON.stringify(['en-US', 'zh-CN', 'ja-JP', 'ko-KR', 'fr-FR']));
    say(name + ' a formula read in words', (await p.evaluate(() => talkSentences('位移是 `x = v0*t + a*t^2/2`。')[0])) === '位移是 x 等于 v0 乘 t 加 a 乘 t 的平方 除以 2。');
    await cx.close(); }
  console.log('second audit:', good, 'of', all, 'right'); if (good === all && all === 68) console.log('audit2 ok');
  console.log('errors', JSON.stringify(errs)); await b.close(); })().catch(e => { console.error('FAIL', e.message.slice(0, 600)); process.exit(1); });
