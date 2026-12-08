// The recipes on the health page: two sets, search, a dish opened; more people or more of a main ingredient changes
// every amount in the list and in the steps (oil more slowly, blanching water not at all); steps can be ticked and
// timed; the weekly menu leads to the recipe of each dish in the amounts of that meal.
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ env: { ...process.env, LANG: 'C.UTF-8' } }); const errs = []; let good = 0, all = 0;
  const say = (name, ok, more) => { all++; if (ok) good++; else console.log('WRONG', name, more === undefined ? '' : JSON.stringify(more)); };
  for (const [name, vp] of [['desk', { width: 1366, height: 850 }], ['phone', { width: 393, height: 852 }]]) {
    const cx = await b.newContext({ viewport: vp, isMobile: name === 'phone', hasTouch: name === 'phone', colorScheme: name === 'phone' ? 'dark' : 'light' }); const p = await cx.newPage(); p.on('pageerror', e => errs.push(name + ': ' + e.message.slice(0, 200)));
    await p.goto('http://127.0.0.1:8765/'); await p.waitForFunction(() => window.LAB && ST.version && ST.routes);
    await p.evaluate(() => { go('fit'); fitTab('recipes'); }); await p.waitForSelector('#rc-list .rcard');
    const wide = () => p.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1);
    const count = async () => +(await p.$eval('#rc-count', e => e.textContent)).match(/(\d+) 道/)[1];
    const diet = await count(); await p.click('#rc-set label:nth-of-type(3)'); await p.waitForFunction(() => picked('rc-set') === '日常'); const daily = await count();
    say(name + ' two sets', diet >= 80 && daily >= 280, { diet, daily });
    // someone who has never cooked: the first dishes, in the order to learn them
    await p.click('#rc-set label:nth-of-type(1)'); await p.waitForFunction(() => picked('rc-set') === '新手');
    const firsts = await p.$$eval('#rc-list .rcard b', e => e.map(x => x.textContent));
    say(name + ' the first dishes to learn, in order', (await count()) === firsts.length && firsts.length >= 30 && firsts[0] === '1. 电饭锅白米饭' && firsts.every((x, i) => x.startsWith((i + 1) + '. ')) && /按顺序学/.test(await p.$eval('#rc-set', e => e.parentElement.textContent)) && !(await wide()), firsts.slice(0, 3));
    await p.click('#rc-set label:nth-of-type(3)'); await p.waitForFunction(() => picked('rc-set') === '日常');
    say(name + ' the world by region', (await p.$$eval('#rc-region label', e => e.map(x => x.textContent.trim()))).filter(x => /全世界|中国|东亚|东南亚|中亚与西亚|欧洲|北美|拉丁美洲|大洋洲/.test(x)).length >= 8 && !(await p.$$eval('#rc-region label', e => e.some(x => /^南亚|非洲/.test(x.textContent.trim())))));
    await p.click('#rc-region label:has-text("欧洲")'); await p.waitForSelector('#rc-cuisine label');
    say(name + ' a region opens its cuisines', (await p.$$eval('#rc-cuisine label', e => e.map(x => x.textContent.trim()))).filter(x => /意大利|法国|西班牙|希腊|德国|英国|俄罗斯/.test(x)).length >= 6 && (await count()) >= 40);
    await p.click('#rc-region label:first-child'); await p.waitForFunction(() => picked('rc-region') === '');
    say(name + ' what to know before the first dish', (await p.$$eval('#h-out .rbasics b', e => e.length)) >= 6);
    await p.fill('#rc-q', '鸡胸肉'); await p.waitForFunction(() => /找到/.test(document.getElementById('rc-count').textContent)); say(name + ' search by ingredient', (await count()) >= 10 && !(await wide()));
    await p.fill('#rc-q', '宫保鸡丁'); await p.waitForFunction(() => document.querySelectorAll('#rc-list .rcard').length === 1); await p.click('#rc-list .rcard'); await p.waitForSelector('#rc-detail .rsteps li');
    const read = () => p.evaluate(() => { const items = {}; for (const li of document.querySelectorAll('#rc-detail .ritems li')) { const inp = li.querySelector('input'); items[li.querySelector('span').textContent] = inp ? +inp.value : parseFloat(li.querySelector('i').textContent); }
      return { people: document.getElementById('rc-people').textContent, items, amts: [...document.querySelectorAll('#rc-detail .rsteps .amt')].map(e => e.textContent), raw: /\{|\}/.test(document.querySelector('#rc-detail .rsteps').textContent), steps: document.querySelectorAll('#rc-detail .rsteps li').length }; });
    const a = await read(), main = Object.keys(a.items)[0];
    say(name + ' a dish: grams for everything, steps refer to them', a.steps >= 4 && !a.raw && Object.values(a.items).every(v => v > 0) && a.amts.some(t => /生抽 \d/.test(t)) && /人的量/.test(a.people), a);
    say(name + ' a kitchen word can be looked up in place', await p.evaluate(() => { const t = document.querySelector('#rc-detail .rsteps .term'); if (!t) return false; t.click(); const n = t.closest('li').querySelector('.termnote'); return !n.hidden && n.textContent.length > 12 && t.getAttribute('aria-expanded') === 'true'; }));
    say(name + ' the order things go in, at a glance', (await p.$$eval('#rc-detail .rorder li', e => e.length)) >= 3);
    await p.$eval('#rc-detail .rplan summary', x => x.click()); await p.waitForSelector('#rc-detail .rplan table tr:nth-child(4)');
    say(name + ' the steps as data for a machine', await p.evaluate(() => { const rows = [...document.querySelectorAll('#rc-detail .rplan table tr')].slice(1).map(r => [...r.cells].map(c => c.textContent)); return rows.length >= 4 && rows.some(r => /火/.test(r[2]) && /秒|分钟/.test(r[3]) && /\d/.test(r[1])); }));
    await p.click('#rc-more'); await p.waitForFunction(was => document.getElementById('rc-people').textContent !== was, a.people); const m = await read(), k = parseFloat(m.people) / parseFloat(a.people);
    const near = (x, y, tol) => Math.abs(x - y) <= Math.max(tol || 1, y * 0.04);
    say(name + ' one more person: food and sauces in proportion', near(m.items[main], a.items[main] * k, 3) && near(m.items['生抽'], a.items['生抽'] * k), { k, was: a.items, now: m.items });
    say(name + ' one more person: oil grows more slowly', m.items['烹调油'] > a.items['烹调油'] && m.items['烹调油'] < a.items['烹调油'] * k - 0.4, [a.items['烹调油'], m.items['烹调油']]);
    say(name + ' the steps carry the new amounts', m.amts.join('|') !== a.amts.join('|') && m.amts.some(t => t === '生抽 ' + String(m.items['生抽']).replace(/\.0$/, '') + ' 克' || /生抽/.test(t)));
    // the cook sets the weight of the main ingredient: everything follows
    await p.fill('#rc-detail .ritems input', String(a.items[main] * 2)); await p.$eval('#rc-detail .ritems input', e => e.dispatchEvent(new Event('change', { bubbles: true })));
    await p.waitForFunction(v => { const e = document.querySelector('#rc-detail .ritems input'); return e && +e.value === v; }, a.items[main] * 2); const d = await read();
    say(name + ' twice the main ingredient: twice the sauce, twice the people', near(d.items['生抽'], a.items['生抽'] * 2) && near(parseFloat(d.people), parseFloat(a.people) * 2, 0.5) && /已经按/.test(await p.$eval('#rc-detail', e => e.textContent)), d);
    // a step ticked stays ticked when the amounts change; a timer runs
    await p.click('#rc-detail .rsteps li:first-child .tick'); const tb = await p.$('#rc-detail .rtimer'); if (tb) { await tb.click(); await p.waitForFunction(() => /还剩/.test(document.querySelector('#rc-detail .rtimer.on') ? document.querySelector('#rc-detail .rtimer.on').textContent : '')); }
    await p.click('#rc-reset'); await p.waitForFunction(() => !document.getElementById('rc-reset'));
    say(name + ' ticks and timers survive a change of amounts', await p.evaluate(() => document.querySelector('#rc-detail .rsteps li:first-child .tick').checked && (!document.querySelector('#rc-detail .rtimer') || !!document.querySelector('#rc-detail .rtimer.on'))));
    say(name + ' goes with: a meal', (await p.$$('#rc-detail .rpairs button')).length >= 2 && /每人约 \d+ 千卡/.test(await p.$eval('#rc-detail .rpairs', e => e.textContent)) && !(await wide()));
    say(name + ' pictures and videos', (await p.$$('#rc-detail .media a')).length >= 3);
    await p.screenshot({ path: `recipe-${name}.png`, fullPage: false });
    // from the weekly menu to the recipe, in the amounts of that meal
    await p.click('#rc-back'); await p.waitForSelector('#rc-list');
    await p.fill('#h-age', '30'); await p.fill('#h-height', '165'); await p.fill('#h-weight', '140'); await p.fill('#h-target', '120'); await p.click('#h-go'); await p.waitForSelector('#h-prog');
    await p.click('#h-tabs button[data-tab=food]'); await p.waitForSelector('#h-out .mealhow button');
    const label = await p.$eval('#h-out .mealhow button', e => e.textContent.trim()); await p.click('#h-out .mealhow button'); await p.waitForSelector('#rc-detail .rsteps li');
    say(name + ' the menu leads to the recipe', label.includes(await p.$eval('#rc-detail h3', e => e.textContent)) && (await p.$eval('#h-tabs [aria-selected=true]', e => e.dataset.tab)) === 'recipes', label);
    // a dish the collection does not have: the model writes it, the checks pass it, it is kept under its own heading, and can be removed
    const dish = '试验蛋酱面' + (name === 'desk' ? '甲' : '乙');
    await p.evaluate(() => { RC.open = null; fitTab('recipes'); }); await p.waitForSelector('#rc-q'); await p.fill('#rc-q', dish); await p.waitForSelector('#rc-write'); await p.click('#rc-write');
    say(name + ' nothing found: the dish can be written now', (await p.$eval('#rc-dish', e => e.value)) === dish && (await p.$eval('#rc-make', e => e.open)) && !(await wide()));
    await p.click('#rc-go'); await p.waitForSelector('#rc-mine-note'); await p.waitForSelector('#rc-detail .rsteps li'); const w = await read();
    say(name + ' a written dish opens like any other, and says who wrote it', (await p.$eval('#rc-detail h3', e => e.textContent)) === dish && w.steps === 7 && !w.raw && w.items['意大利面'] === 200 && /没有人照着做过/.test(await p.$eval('#rc-mine-note', e => e.textContent)) && /模型写的 · 意大利/.test(await p.$eval('#rc-detail > .hint', e => e.textContent)) && (await p.$$('#rc-detail .rtaste li')).length === 3 && !(await wide()), w);
    await p.click('#rc-more'); await p.waitForFunction(was => document.getElementById('rc-people').textContent !== was, w.people); const w3 = await read();
    say(name + ' and follows the cook', w3.items['意大利面'] === 300 && w3.items['清水'] === 2000 && w3.amts.some(t => t === '培根 120 克'), w3);
    await p.click('#rc-back'); await p.waitForSelector('#rc-list .rcard');
    say(name + ' kept under its own heading', (await p.evaluate(() => picked('rc-set'))) === '我的' && (await count()) === 1 && /模型写的 · 意大利/.test(await p.$eval('#rc-list .rcard small', e => e.textContent)) && /（1 道）/.test(await p.$eval('#rc-set label:nth-of-type(4)', e => e.textContent)));
    await p.click('#rc-list .rcard'); await p.waitForSelector('#rc-remove'); await p.click('#rc-remove'); await p.waitForFunction(() => /确认删除/.test(document.getElementById('rc-remove').textContent)); await p.click('#rc-remove'); await p.waitForSelector('#rc-count');
    say(name + ' removed when the cook says so', (await count()) === 0 && /（0 道）/.test(await p.$eval('#rc-set label:nth-of-type(4)', e => e.textContent)) && !(await wide()));
    // the catalogue: dishes known by name only, listed after the written ones; a tap hands the name to the model
    await p.click('#rc-set label:nth-of-type(3)'); await p.waitForFunction(() => picked('rc-set') === '日常'); await p.click('#rc-region label:has-text("中国")'); await p.waitForSelector('#rc-cuisine label');
    await p.click('#rc-cuisine label:has-text("川菜")'); await p.waitForSelector('#rc-names .rname');
    say(name + ' names beyond the written dishes', /另有 \d+ 道只有菜名/.test(await p.$eval('#rc-names-count', e => e.textContent)) && (await p.$$eval('#rc-names .rname b', e => e.map(x => x.textContent))).includes('夫妻肺片') && /另有菜名 \d+/.test(await p.$eval('#rc-cuisine label:has-text("川菜")', e => e.textContent)) && (await count()) >= 20 && !(await wide()));
    const kindsNow = await p.$$eval('#rc-kind label', e => e.map(x => x.textContent.trim()));
    say(name + ' every kind is offered with its numbers, snacks by their usual name', kindsNow.length >= 7 && kindsNow.some(t => /^小吃（\d+/.test(t)) && kindsNow.some(t => /^汤（\d+，另有菜名 \d+）/.test(t)) && !kindsNow.some(t => /小食/.test(t)), kindsNow);
    await p.click('#rc-kind label:has-text("汤")'); await p.waitForFunction(() => picked('rc-kind') === '汤' && [...document.querySelectorAll('#rc-names .rname span')].length > 0 && [...document.querySelectorAll('#rc-names .rname span')].every(x => /· 汤$/.test(x.textContent)));
    say(name + ' a kind narrows the written dishes and the names alike', (await p.$$eval('#rc-names .rname b', e => e.map(x => x.textContent))).includes('连锅汤') && (await p.$$eval('#rc-list .rcard small', e => e.every(x => / · 汤 · /.test(x.textContent)))));
    await p.click('#rc-kind label:first-child'); await p.waitForSelector('#rc-names .rname[data-name="开水白菜"]');
    // back from a dish: the same place in the list, with the names shown as before
    await p.$eval('#rc-names .rnames-more', e => e.click()); await p.waitForFunction(() => document.querySelectorAll('#rc-names .rname').length > 60);
    const names = await p.$$eval('#rc-names .rname', e => e.length); await p.$eval('#rc-list .rcard:nth-of-type(5)', e => e.scrollIntoView({ block: 'center' }));
    const top = await p.evaluate(() => document.querySelector('main').scrollTop); await p.click('#rc-list .rcard:nth-of-type(5)'); await p.waitForSelector('#rc-detail .rsteps li');
    await p.click('#rc-back'); await p.waitForFunction(n => document.querySelectorAll('#rc-names .rname').length >= n, names); await p.waitForTimeout(300);
    say(name + ' back from a dish to the same place in the list', Math.abs((await p.evaluate(() => document.querySelector('main').scrollTop)) - top) < 30 && top > 200, { top, now: await p.evaluate(() => document.querySelector('main').scrollTop) });
    await p.click('#rc-names .rname[data-name="开水白菜"]');
    say(name + ' a name goes to the form', (await p.$eval('#rc-dish', e => e.value)) === '开水白菜' && (await p.$eval('#rc-make', e => e.open)) && /目录里的介绍：白菜心/.test(await p.$eval('#rc-make-note', e => e.textContent)));
    await p.click('#rc-go'); await p.waitForSelector('#rc-mine-note');
    await p.click('#rc-back'); await p.waitForSelector('#rc-q'); await p.fill('#rc-q', '开水白菜'); await p.waitForSelector('#rc-names .rname[data-name="开水白菜"]');
    say(name + ' once written, the name opens the dish', /已写好/.test(await p.$eval('#rc-names .rname[data-name="开水白菜"] span', e => e.textContent)) && (await count()) === 1);
    await p.click('#rc-names .rname[data-name="开水白菜"]'); await p.waitForSelector('#rc-remove'); await p.click('#rc-remove'); await p.waitForFunction(() => /确认删除/.test(document.getElementById('rc-remove').textContent)); await p.click('#rc-remove'); await p.waitForSelector('#rc-count');
    await cx.close(); }
  console.log('recipes:', good, 'of', all, 'right'); if (good === all && all === 58) console.log('recipes ok');
  console.log('errors', JSON.stringify(errs)); await b.close(); })().catch(e => { console.error('FAIL', e.message.slice(0, 600)); process.exit(1); });
