// The learning page says where the learner stands: nothing before a first lesson; then the lesson to go on with; once
// the tutor confirms a lesson, the next one, the count over all built-in courses, and each course begun with its bar.
// The button brings the learner back to that course and lesson from anywhere, also after the page is opened again.
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ env: { ...process.env, LANG: 'C.UTF-8' } }); const errs = []; let good = 0, all = 0;
  const say = (name, ok, more) => { all++; if (ok) good++; else console.log('WRONG', name, more === undefined ? '' : JSON.stringify(more)); };
  for (const [name, vp] of [['desk', { width: 1366, height: 850 }], ['phone', { width: 393, height: 852 }]]) {
    const cx = await b.newContext({ viewport: vp, isMobile: name === 'phone', hasTouch: name === 'phone' }); const p = await cx.newPage(); p.on('pageerror', e => errs.push(name + ': ' + e.message.slice(0, 200)));
    await p.goto('http://127.0.0.1:8765/'); await p.waitForFunction(() => window.LAB && ST.version && ST.routes && ST.courses);
    const wide = () => p.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1);
    const idle = () => p.waitForFunction(() => !document.getElementById('e-go').disabled && lesson.length && lesson[lesson.length - 1].role === 'assistant');
    await p.evaluate(() => { go('learn'); const r = document.querySelector('#e-subject input[value="物理"]'); r.checked = true; r.dispatchEvent(new Event('change', { bubbles: true })); });
    say(name + ' nothing to go on with before a first lesson', await p.$eval('#e-over', e => e.hidden));
    const topics = await p.evaluate(() => ST.courses['物理'].flatMap(s => s.topics)), total = await p.evaluate(() => Object.values(ST.courses).reduce((n, c) => n + c.reduce((m, s) => m + s.topics.length, 0), 0));
    await p.click('#e-road .stage .ghost >> nth=0'); await idle();
    say(name + ' the lesson begun is the one to go on with', (await p.$eval('#e-resume', e => e.textContent.trim())) === '接着上次学：物理 · ' + topics[0] && (await p.$eval('#e-over .hint', e => e.textContent)).includes('已掌握 0 / ' + total + ' 节') && !(await p.$('#e-courses')) && !(await wide()));
    await p.fill('#e-in', '我答对了'); await p.click('#e-go'); await p.waitForFunction(() => /上一节学完了/.test((document.getElementById('e-resume') || {}).textContent || ''));
    const row = await p.$eval('#e-courses .ecourse', e => ({ text: e.textContent, width: e.querySelector('i b').style.width }));
    say(name + ' a lesson confirmed: the next one, the count, the course with its bar', (await p.$eval('#e-resume', e => e.textContent.trim())) === '上一节学完了，下一节：物理 · ' + topics[1] && (await p.$eval('#e-over .hint', e => e.textContent)).includes('已掌握 1 / ' + total + ' 节，开始学了 1 门课') && row.text.includes('物理') && row.text.includes('1 / ' + topics.length + ' 节') && row.text.includes('下一节：' + topics[1]) && /^\d+%$/.test(row.width), row);
    // from another course, and after the page is opened again
    await p.evaluate(() => { const r = document.querySelector('#e-subject input[value="化学"]'); r.checked = true; r.dispatchEvent(new Event('change', { bubbles: true })); });
    await p.reload(); await p.waitForFunction(() => window.LAB && ST.version && ST.routes && ST.courses); await p.evaluate(() => go('learn')); await p.waitForSelector('#e-resume');
    const before = await p.evaluate(() => picked('e-subject'));
    await p.click('#e-resume'); await p.waitForFunction(t => picked('e-subject') === '物理' && lessonNow === t, topics[1]); await idle();
    say(name + ' the button brings the learner back to course and lesson', before === '化学' && (await p.evaluate(() => lesson[lesson.length - 2].content)).includes(topics[1]) && (await p.$eval('#e-resume', e => e.textContent.trim())) === '接着上次学：物理 · ' + topics[1] && !(await wide()));
    await p.$eval('#e-courses summary', e => e.click()); await p.evaluate(() => { const r = document.querySelector('#e-subject input[value="化学"]'); r.checked = true; r.dispatchEvent(new Event('change', { bubbles: true })); });
    await p.$eval('#e-courses', e => { e.open = true; }); await p.click('#e-courses .ecourse'); await p.waitForFunction(() => picked('e-subject') === '物理');
    say(name + ' a course in the list opens that course', (await p.$$eval('#e-road .stage .ghost.done', e => e.length)) === 1 && !(await wide()));
    // each page keeps its place: away to another page and back
    await p.$eval('#e-road', e => e.scrollIntoView({ block: 'start' })); const at = await p.evaluate(() => document.querySelector('main').scrollTop);
    await p.evaluate(() => go('laws')); const other = await p.evaluate(() => document.querySelector('main').scrollTop); await p.evaluate(() => go('learn'));
    say(name + ' a page keeps its place when you come back', at > 100 && other === 0 && Math.abs((await p.evaluate(() => document.querySelector('main').scrollTop)) - at) < 5, { at, other });
    await p.screenshot({ path: `learnover-${name}.png` });
    await cx.close(); }
  console.log('learning overview:', good, 'of', all, 'right'); if (good === all && all === 12) console.log('learn overview ok');
  console.log('errors', JSON.stringify(errs)); await b.close(); })().catch(e => { console.error('FAIL', e.message.slice(0, 600)); process.exit(1); });
