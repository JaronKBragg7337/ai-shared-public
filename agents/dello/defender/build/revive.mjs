// which ways of changing the picture's size keep the screen alive in Safari's engine?
import { createRequire } from 'module'; const pw = createRequire('C:/Users/lilli/AI-Shared/tools/site-reel/package.json')('playwright-core'); const sharp = null;
const ways = {
  nothing: () => {}, 'hide and show': () => { const c = document.getElementById('gl'); c.style.display = 'none'; void c.offsetWidth; c.style.display = 'block'; },
  'take out and put back': () => { const c = document.getElementById('gl'), n = c.nextSibling, f = c.parentNode; c.remove(); void f.offsetWidth; f.insertBefore(c, n); },
  'hide for two pictures': () => { const c = document.getElementById('gl'); c.style.display = 'none'; requestAnimationFrame(() => requestAnimationFrame(() => c.style.display = 'block')); },
  'nudge its size': () => { const c = document.getElementById('gl'); c.style.width = 'calc(100% + 1px)'; requestAnimationFrame(() => requestAnimationFrame(() => c.style.width = '')); },
  'nudge its layer': () => { const c = document.getElementById('gl'); c.style.transform = 'translateZ(0) scale(1.0001)'; c.style.willChange = 'transform'; } };
const b = await pw.webkit.launch(); const size = async p => { const s = await p.screenshot({ type: 'png' }); return s.length; };
for (const [name, f] of Object.entries(ways)) { const cx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true }); await cx.addInitScript(() => localStorage.setItem('hb.q2.pick', '2')); const p = await cx.newPage();
  await p.goto('http://127.0.0.1:8798/lab/the-defender-3d/?test&nosave&at=room'); await p.waitForFunction(() => document.body.classList.contains('ready'), null, { timeout: 120000 }); await p.waitForTimeout(3500); const a = await size(p);
  await p.evaluate(() => W.qual.choose(1)); await p.evaluate(f); await p.waitForTimeout(2500); const c = await size(p); await p.evaluate(() => { W.me.h += .5; }); await p.waitForTimeout(1200); const d = await size(p);
  await p.evaluate(() => W.qual.choose(3)); await p.evaluate(f); await p.waitForTimeout(2500); const e = await size(p); console.log(name.padEnd(24), 'before', a, 'after', c, 'turned', d, 'up again', e, c > a * .4 && d !== c && e > a * .4 ? 'ALIVE' : 'dead'); await cx.close(); }
await b.close();
