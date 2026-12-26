// A visitor at iPhone size on Make anything and the phone test page. The scene writer is stubbed with saved scenes: nothing paid is called, nothing is posted.
//   node play.mjs <base> <tag> [chromium|webkit] [case,case...] [full]
import { createRequire } from 'node:module'; import fs from 'node:fs'; import path from 'node:path';
const pw = createRequire('C:/Users/lilli/AI-Shared/tools/site-reel/package.json')('playwright-core');
const [base, tag, eng = 'chromium', only = '', size = ''] = process.argv.slice(2); const HB = 'C:/Users/lilli/Projects/hb-render/', OUT = 'C:/Users/lilli/AI-Shared/agents/dello/hb-render/site/out/' + tag + '/'; fs.mkdirSync(OUT, { recursive: true });
const C = { bush: 'out/anything-a-bush-by-concrete-sidewalk-and-yellow-f', truck: 'out/anything-a-parking-lot-by-a-building-a-truck-a-ca', lighthouse: 'out/anything-a-lighthouse-on-a-rocky-shore-at-sunset', bedroom: 'scenes/_owner-bedroom', diner: 'scenes/_owner-restaurant', kenney: 'scenes/_kenney-test', building: 'scenes/_building-test', look: 'scenes/bedroom-look', surfaces: '../../AI-Shared/agents/dello/hb-render/site/surfaces' };
const WORDS = { bush: 'a bush by a concrete sidewalk and yellow flowers', truck: 'a parking lot by a building, a truck, a car', lighthouse: 'a red canoe on a misty lake at dawn', bedroom: 'a messy teenage bedroom at night', diner: 'the inside of a restaurant' };
const list = only ? only.split(',') : [...Object.keys(C).filter((k) => !/look|surfaces/.test(k)), 'phone'];
const src = fs.readFileSync(HB + 'tools/render.mjs', 'utf8'), chrome = (src.match(/CHROME\s*=\s*[^'"]*['"]([^'"]+)['"]/) || [])[1];
const b = await pw[eng].launch(eng === 'chromium' ? { headless: true, ...(chrome && fs.existsSync(chrome) ? { executablePath: chrome } : {}), args: ['--enable-unsafe-webgpu', '--ignore-gpu-blocklist', '--force_high_performance_gpu'] } : { headless: true });
const x = await b.newContext({ ...pw.devices['iPhone 15'], defaultBrowserType: undefined }); let scene = null, bad = [], fails = 0;
await x.route((u) => !u.href.startsWith(base) && /supabase|vercel|insight|analytics|ntfy/.test(u.href), (r) => r.abort());
await x.route('**/api/render-anything', (r) => r.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify({ scene }) }));
await x.route('**/phone-results', (r) => r.fulfill({ status: 200, contentType: 'application/json', body: '{"saved":"test"}' }));
if (process.env.BREAK) await x.route('**/finish.wgsl*', (r) => r.fulfill({ status: 200, contentType: 'text/plain', body: 'this is not a shader' }));
const open = async (url) => { const p = await x.newPage(); bad = []; p.on('pageerror', (e) => bad.push('PAGE ' + e.message)); p.on('console', (m) => { if (m.type() === 'error' && !/ERR_FAILED|favicon/.test(m.text())) bad.push(m.text().slice(0, 200) + ' ' + (m.location().url || '')); }); await p.goto(base + url, { waitUntil: 'load', timeout: 40000 }); return p; };
const grab = async (p, f) => fs.writeFileSync(OUT + f + '.png', Buffer.from((await p.evaluate(() => document.getElementById('cv').toDataURL('image/png'))).split(',')[1], 'base64'));
for (const k of list) {
  const t0 = Date.now(); let say = '';
  try {
    if (k === 'phone') {
      const p = await open('/render/'); await p.tap('#quick'); await p.waitForFunction(() => document.getElementById('status').textContent === 'done', null, { timeout: 90000 }); await grab(p, 'phone');
      say = (await p.evaluate(() => [...document.querySelectorAll('#results tr')].map((r) => r.innerText.replace(/\s+/g, ' ')).join(' | '))).slice(0, 420); if (/failed/.test(say)) fails++; await p.screenshot({ path: OUT + 'phone_page.png' }); await p.close();
    } else {
      const j = JSON.parse(fs.readFileSync(HB + C[k] + '.json', 'utf8')); scene = j.scene || j; if (process.env.REST) scene.rest = true; if (size !== 'full') scene.render = { ...scene.render, width: 640, height: 360, samples: 32 }; else scene.render = { ...scene.render, width: 1280, height: 720, samples: 64 };
      const p = await open('/render/anything/'); await p.fill('#prompt', WORDS[k] || 'saved scene ' + k); if (process.env.PLAIN) await p.uncheck('#rich'); await p.tap('#go'); await p.waitForFunction(() => /^(done|could not)/.test(document.getElementById('status').textContent), null, { timeout: 90000 }); say = await p.textContent('#status'); if (!/^done/.test(say)) { fails++; say += ' ' + (await p.textContent('#log')).slice(0, 300); }
      await grab(p, k); const wide = await p.evaluate(() => document.documentElement.scrollWidth - screen.width); if (wide > 0) say += ` PAGE ${wide}px TOO WIDE`; const miss = await p.evaluate(() => [...document.querySelectorAll('#report tr')].map((r) => r.innerText).filter((t) => /failed to load/.test(t)).length); if (process.env.BREAK) say += ' | log: ' + (await p.textContent('#log')).split('\n').find((l) => /better light/.test(l)); if (miss) say += ` ${miss} parts failed to load`;
      if (k === list[0]) { await p.tap('#more'); await p.waitForFunction(() => /^done: 1[0-9][0-9]/.test(document.getElementById('status').textContent), null, { timeout: 60000 }); say += ' | More works: ' + (await p.textContent('#status')); await p.screenshot({ path: OUT + 'page.png', fullPage: true }); }
      await p.close();
    }
  } catch (e) { fails++; say = 'FAIL ' + e.message.split('\n')[0]; }
  console.log(`${tag} ${k.padEnd(10)} ${((Date.now() - t0) / 1000).toFixed(1)}s  ${say}${bad.length ? '\n    problems: ' + [...new Set(bad)].slice(0, 4).join(' ; ') : ''}`);
}
await b.close(); console.log(fails ? fails + ' FAILED' : 'all passed');
