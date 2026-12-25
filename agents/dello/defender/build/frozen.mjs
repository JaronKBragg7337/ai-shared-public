// Does the SCREEN keep moving after the picture's sharpness changes? (Safari's engine can keep showing a still photo while the page draws on underneath.)
// node frozen.mjs webkit|chromium [host] [page] [query]
import { createRequire } from 'module'; import fs from 'fs'; const pw = createRequire('C:/Users/lilli/AI-Shared/tools/site-reel/package.json')('playwright-core');
const [kind = 'webkit', H = 'http://127.0.0.1:8798', PAGE = '', q = 'at=room'] = process.argv.slice(2); const b = await pw[kind].launch(kind === 'chromium' ? { args: ['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist', '--headless=new'] } : {});
const cx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true }); await cx.addInitScript(() => { if (!localStorage.getItem('hb.q2.pick')) localStorage.setItem('hb.q2.pick', '3'); }); const p = await cx.newPage(); p.on('pageerror', e => console.log('ERR', e.message));
await p.goto(H + '/lab/the-defender-3d/' + PAGE + '?test&nosave&' + q); await p.waitForFunction(() => document.body.classList.contains('ready'), null, { timeout: 120000 }); await p.waitForTimeout(6000);
const dir = 'out/frozen'; fs.mkdirSync(dir, { recursive: true }); let last = null, n = 0;
const { default: zlib } = await import('zlib'); const sig = async () => { const s = await p.screenshot({ type: 'png' }); fs.writeFileSync(`${dir}/${kind}_${++n}.png`, s); return s; };
const same = (a, c) => a && a.equals(c); const turn = () => p.evaluate(() => { W.me.h += .9; });
const look = async t => { const a = await sig(); await turn(); await p.waitForTimeout(1500); const c = await sig(); console.log(t.padEnd(34), same(a, c) ? 'STILL PHOTO' : 'moves', await p.evaluate(() => [document.getElementById('gl').width, W.qual?.name, W.R?.info.render.frame].join(' '))); };
await look('as it opens'); await p.evaluate(() => W.qual.choose(0)); await p.waitForTimeout(1500); await look('after going down to Lightest'); await p.evaluate(() => W.qual.choose(3)); await p.waitForTimeout(1500); await look('back up to Sharp'); await p.waitForTimeout(4000); await look('4 seconds later'); await b.close();
