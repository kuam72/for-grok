// Every explanation can be heard: each experiment in the lab (what it is, a snapshot of its picture, the readings
// now, the laws, the tasks, the deeper notes), and every answer of the teacher in 学习 (with its drawings).
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ env: { ...process.env, LANG: 'C.UTF-8' } });
  const errs = []; let good = 0, all = 0;
  const say = (name, ok, more) => { all++; if (ok) good++; else console.log('WRONG', name, more === undefined ? '' : JSON.stringify(more).slice(0, 600)); };
  for (const [name, vp] of [['desk', { width: 1366, height: 850 }], ['phone', { width: 393, height: 852 }]]) {
    const cx = await b.newContext({ viewport: vp, isMobile: name === 'phone', hasTouch: name === 'phone' });
    const p = await cx.newPage(); p.on('pageerror', e => errs.push(name + ': ' + e.message.slice(0, 200)));
    await p.goto('http://127.0.0.1:8765/'); await p.waitForFunction(() => window.LAB && ST.version && ST.routes);
    const wide = () => p.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1);
    // the lab
    await p.evaluate(() => { go('lab'); LAB.open('projectile'); }); await p.waitForTimeout(300);
    await p.click('#lab-talk'); await p.waitForSelector('#talk');
    const t = await p.evaluate(() => ({ title: TALK.title, heads: TALK.segs.map(s => s.head), pic: (TALK.segs[0].pic || '').slice(0, 22), first: TALK.segs[0].lines[0], read: TALK.segs[1].lines.slice(0, 2), img: !!document.querySelector('#talk .talk-pic') }));
    say(name + ' an experiment is told: what it is, its picture, the readings, laws and tasks', t.title === '实验：抛体运动' && t.heads[0] === '抛体运动' && t.heads.includes('现在的读数') && t.heads.includes('用到的定律') && t.heads.includes('动手任务')
      && t.pic === 'data:image/png;base64,' && t.img && /斜着抛出去/.test(t.first) && t.read.every(x => /：.+。$/.test(x)) && !(await wide()), t);
    await p.evaluate(() => talkClose());
    const w = await p.evaluate(() => ['20 m/s', '9.8 m/s²（地球的 1 倍）', '3 / 5 km/s', '12 kg·m/s → 8 kg·m/s', '45 度', '220 V / 10 A', '36.6 °C', '5 mm³（上限 9）', 'y = 2 x + 1'].map(LAB.words));
    say(name + ' readings are said in words', JSON.stringify(w) === JSON.stringify(['20 米每秒', '9.8 米每二次方秒（地球的 1 倍）', '3，5 千米每秒', '12 千克米每秒 变成 8 千克米每秒', '45 度', '220 伏，10 安', '36.6 摄氏度', '5 立方毫米（上限 9）', 'y = 2 x + 1']), w);
    // every experiment, told without a fault: parts with something to say, nothing empty
    const labs = await p.evaluate(async () => { const bad = []; let n = 0;
      for (const l of LABS) { LAB.open(l.id); await new Promise(r => setTimeout(r, 20)); document.getElementById('lab-talk').click();
        const segs = TALK.segs || []; n++;
        if (!document.getElementById('talk') || segs.length < 3 || segs.some(s => !s.head || !s.lines.length || s.lines.some(x => !x || /undefined|NaN|\[object/.test(x))) || !segs[0].pic) bad.push(l.id);
        talkClose(); }
      return { n, bad }; });
    say(name + ' every experiment can be heard', labs.n === 69 && !labs.bad.length, labs);
    // the teacher: every answer has its own player; ticked, the player starts by itself
    await p.evaluate(() => { go('learn'); ask('欧姆定律是什么？'); });
    await p.waitForFunction(() => document.querySelectorAll('#e-out .msg:not(.me) .msgtalk').length >= 1, null, { timeout: 20000 });
    await p.click('#e-out .msg:not(.me) .msgtalk'); await p.waitForSelector('#talk');
    const a = await p.evaluate(() => ({ title: TALK.title, n: TALK.segs.length, lines: TALK.segs.reduce((k, s) => k + s.lines.length, 0), sub: document.getElementById('talk-sub').textContent }));
    say(name + ' a teacher answer can be heard', a.n >= 1 && a.lines >= 1 && !!a.title && !(await wide()), a);
    await p.evaluate(() => talkClose());
    await p.check('#e-speak'); await p.evaluate(() => lessonSay('再讲一遍。'));
    await p.waitForSelector('#talk', { timeout: 20000 }).catch(() => {});
    say(name + ' ticked, the next answer is told by itself', !!(await p.$('#talk')) && (await p.$$eval('#e-out .msg:not(.me) .msgtalk', e => e.length)) === 2);
    await p.evaluate(() => talkClose()); await p.uncheck('#e-speak');
    // after coming back, old answers keep their players
    await p.evaluate(() => lessonShow());
    say(name + ' old answers keep theirs', (await p.$$eval('#e-out .msg:not(.me) .msgtalk', e => e.length)) === 2 && !(await p.$('#e-out .msg.me .msgtalk')));
    // an explanation of code
    await p.evaluate(() => { go('code'); document.querySelector('input[name=c-mode][value=explain]').click(); document.getElementById('c-src').value = 'print(sum(range(10)))'; });
    await p.click('#c-go'); await p.waitForFunction(() => !document.getElementById('c-go').disabled, null, { timeout: 20000 });
    const shown = await p.isVisible('#c-talk'); if (shown) { await p.click('#c-talk'); await p.waitForSelector('#talk'); }
    say(name + ' an explanation of code can be heard', shown && (await p.evaluate(() => TALK.segs.length >= 1 && /代码|讲解|./.test(TALK.title))));
    await p.evaluate(() => talkClose());
    const bare = await p.$$eval('#e-out .msgtalk, #lab-talk, #c-talk', e => e.filter(x => !x.querySelector('svg')).map(x => x.textContent));
    say(name + ' the buttons have their pictures', !bare.length, bare);
    await cx.close();
  }
  await b.close();
  console.log('errors', JSON.stringify(errs));
  console.log('more to hear:', good, 'of', all, 'right'); if (good === all && all === 16 && !errs.length) console.log('talk more ok');
})();
