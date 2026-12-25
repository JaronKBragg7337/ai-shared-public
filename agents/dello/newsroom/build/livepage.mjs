// open the real news page like a phone and see whether today's drawn show plays: node livepage.mjs webkit|chromium [url]
import { createRequire } from 'module'; const pw = createRequire('C:/Users/lilli/AI-Shared/tools/site-reel/package.json')('playwright-core');
const k = process.argv[2] || 'webkit', U = process.argv[3] || 'https://heartbeatobservatory.com/news/', O = 'C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/n24';
const b = await pw[k].launch(k === 'chromium' ? { args: ['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist', '--headless=new', '--autoplay-policy=no-user-gesture-required'] } : {});
const p = await (await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true })).newPage(); const bad = [], req = [];
p.on('pageerror', e => bad.push('page: ' + e.message)); p.on('response', r => { if (/drawn/.test(r.url())) req.push(r.status() + ' ' + r.url().split('/').slice(-2).join('/')); if (r.status() >= 400) bad.push(r.status() + ' ' + r.url().slice(-90)); });
await p.goto(U, { timeout: 90000, waitUntil: 'domcontentloaded' }); await p.waitForTimeout(5000); await p.screenshot({ path: `${O}/${k}_0.png` });
console.log('buttons:', await p.evaluate(() => [...document.querySelectorAll('button')].filter(e => e.offsetParent).map(e => (e.getAttribute('aria-label') || e.textContent).trim().slice(0, 30)).join(' | ').slice(0, 600)));
const st = () => p.evaluate(() => ({ media: [...document.querySelectorAll('video,audio')].map(m => [m.tagName, +m.currentTime.toFixed(1), m.paused, (m.currentSrc || '').split('/').slice(-2).join('/'), m.error && m.error.code]), canvas: [...document.querySelectorAll('canvas')].map(c => [c.width, c.height, !!c.offsetParent]) }));
console.log('before', JSON.stringify(await st())); const btn = await p.$('button[aria-label*="play" i], button[aria-label*="watch" i], .play, #play'); if (btn) await btn.click({ timeout: 8000 }).catch(e => bad.push('click ' + e.message.slice(0, 120)));
for (let i = 1; i < 4; i++) { await p.waitForTimeout(i === 1 ? 12000 : 9000); console.log(i, JSON.stringify(await st())); await p.screenshot({ path: `${O}/${k}_${i}.png` }); }
console.log('drawn files', req.length, req.slice(0, 6).join(', ')); console.log('bad', bad.length, bad.slice(0, 6)); await b.close();
