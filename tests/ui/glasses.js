// The glasses check in 设置: what the app can reach of AR glasses plugged into the phone or computer.
// Once as a computer browser that sees one screen, once as the Android app with glasses on the USB-C port (the native
// side is stood in for: it reports a second screen and a USB headset, as the real phone would).
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ args: ['--use-fake-device-for-media-stream', '--use-fake-ui-for-media-stream'], env: { ...process.env, LANG: 'C.UTF-8' } });
  const errs = []; let good = 0, all = 0;
  const say = (name, ok, more) => { all++; if (ok) good++; else console.log('WRONG', name, more === undefined ? '' : JSON.stringify(more)); };
  for (const [name, vp] of [['desk', { width: 1366, height: 850 }], ['phone', { width: 393, height: 852 }]]) {
    for (const native of [false, true]) {
      const who = name + (native ? ' android' : ' browser');
      const cx = await b.newContext({ viewport: vp, isMobile: name === 'phone', hasTouch: name === 'phone', permissions: ['microphone', 'clipboard-read', 'clipboard-write'] });
      if (native) await cx.addInitScript(() => {
        window.SAID = []; window.ROUTED = [];
        window.FanyiNative = {
          speak: (t) => window.SAID.push(t), stop: () => {}, speaking: () => false, awake: () => {},
          glasses: () => JSON.stringify({ displays: [{ id: 0, name: '内置屏幕', w: 1080, h: 2400, hz: 120, main: true }, { id: 2, name: 'XREAL One', w: 1920, h: 1080, hz: 60, main: false }],
            outputs: [{ name: 'Pixel', kind: 'phone' }, { name: 'XREAL Glasses', kind: 'usb' }], inputs: [{ name: 'Pixel', kind: 'phone' }, { name: 'XREAL Glasses', kind: 'usb' }], route: '' }),
          glassesAudio: (on) => { window.ROUTED.push(on); return on ? '已改用 XREAL Glasses 收音和出声。' : '已改回手机收音和出声。'; },
        };
      });
      const p = await cx.newPage(); p.on('pageerror', e => errs.push(who + ': ' + e.message.slice(0, 200)));
      await p.goto('http://127.0.0.1:8765/'); await p.waitForFunction(() => window.LAB && ST.version && ST.routes);
      const wide = () => p.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1);
      await p.evaluate(() => go('settings')); await p.click('#gl-go'); await p.waitForSelector('#gl-report');
      const first = await p.$eval('#gl-out .glrow p', e => ({ text: e.textContent, ok: e.classList.contains('glok') }));
      if (native) say(who + ' the glasses are found as a second screen', first.ok && first.text.includes('发现第二块屏幕：XREAL One 1920×1080，60 赫兹'), first);
      if (native) say(who + ' the refresh rate is explained for the R1', /现在是 60 赫兹：手机只给了这么多/.test(await p.$eval('#gl-out .glrow', e => e.textContent))
        && /插帧加速[\s\S]*120 赫兹/.test(await p.evaluate(() => glHzSay(240))) && /清晰模式/.test(await p.evaluate(() => glHzSay(120))));
      else say(who + ' one screen: says so, and asks to look', !first.ok && /没发现第二块屏幕|读不到/.test(first.text), first);
      await p.click('#gl-see-no');
      say(who + ' no picture: what to do', /USB-C 口要能输出画面/.test(await p.$eval('#gl-out', e => e.textContent)) && (await p.$eval('#gl-see-no', e => e.classList.contains('primary'))));
      await p.click('#gl-see-yes');
      say(who + ' the answer can be changed', !(await p.$('.glhelp')) && /眼镜里看得到画面：看得到/.test(await p.$eval('#gl-report', e => e.textContent)));
      await p.click('#gl-say');
      say(who + ' the sentence being played is shown', /正在放：“这是眼镜喇叭测试/.test(await p.$eval('#gl-out', e => e.textContent)));
      await p.click('#gl-hear-phone');
      const rows = await p.$$eval('#gl-out .glrow', e => e.map(x => x.textContent));
      say(who + ' sound: a sentence to hear, and where it came from', /在手机的声音设置里把输出改到眼镜/.test(rows[1]) && (!native || (await p.evaluate(() => window.SAID.some(t => t.includes('眼镜喇叭测试'))))), rows[1].slice(0, 120));
      if (native) say(who + ' the glasses are named where sound goes out and comes in', rows[1].includes('XREAL Glasses（USB）') && rows[2].includes('XREAL Glasses（USB）') && !rows[1].includes('Pixel'), [rows[1].slice(0, 80), rows[2].slice(0, 80)]);
      await p.click('#gl-mic'); await p.waitForFunction(() => GL.mic, null, { timeout: 15000 });
      const mic = await p.evaluate(() => ({ mic: GL.mic, name: GL.micName, said: document.querySelector('#gl-out .glrow:nth-of-type(3) p.hint').textContent }));
      say(who + ' the microphone heard for five seconds, its name said', mic.mic === '收到声音' && !!mic.name && mic.said.includes('用的是：' + mic.name), mic);
      if (native) {
        await p.click('#gl-route');
        say(who + ' sound and microphone moved to the glasses', (await p.evaluate(() => JSON.stringify(window.ROUTED))) === '[true]' && /切换：已改用 XREAL Glasses/.test(await p.$eval('#gl-report', e => e.textContent)));
        await p.click('#gl-unroute');
      }
      const report = await p.$eval('#gl-report', e => e.textContent);
      say(who + ' a report of all of it', report.startsWith('fanyi 眼镜检查') && /声音从：手机/.test(report) && /试收音：收到声音/.test(report) && (!native || /另一块 XREAL One 1920×1080 60Hz/.test(report)), report);
      say(who + ' what the app cannot reach is said plainly', /转头感应[\s\S]*摄像头：ROG XREAL R1 没有摄像头/.test(await p.$eval('#gl-out', e => e.textContent)));
      const bare = await p.$$eval('#gl-out button', e => e.filter(x => !x.querySelector('svg')).map(x => x.textContent));
      say(who + ' every button has its picture', !bare.length, bare);
      await p.click('#gl-copy'); await p.waitForFunction(() => /已复制|没能复制/.test(document.getElementById('gl-copy').textContent));
      say(who + ' copied to pass on, nothing sideways', (await p.evaluate(() => navigator.clipboard.readText())).startsWith('fanyi 眼镜检查') && !(await wide()));
      await cx.close();
    }
  }
  await b.close();
  console.log('errors', JSON.stringify(errs));
  console.log('glasses check:', good, 'of', all, 'right'); if (good === all && all === 46 && !errs.length) console.log('glasses ok');
})();
