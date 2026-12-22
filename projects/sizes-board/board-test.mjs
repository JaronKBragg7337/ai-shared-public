import { webkit, devices } from 'file:///C:/Users/lilli/AI-Shared/tools/site-reel/node_modules/playwright-core/index.mjs';
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path';
const root = 'C:/Users/lilli/AppData/Local/Temp/claude/s/149369679599/scratchpad/stages/', live = process.argv[2];
const srv = http.createServer((q, r) => { let u = q.url.split('?')[0]; if (u.endsWith('/')) u += 'index.html'; if (u === '/hb-supabase.js') { r.setHeader('content-type', 'text/javascript'); return r.end('export const getSupabase=async()=>({rpc:async()=>({data:true})});'); } try { const b = fs.readFileSync(path.join(root, 'site', u)); r.setHeader('content-type', u.endsWith('.js') ? 'text/javascript' : 'text/html; charset=utf-8'); r.end(b); } catch { r.statusCode = 404; r.end(); } }).listen(0);
await new Promise(r => srv.on('listening', r)); const base = live || `http://localhost:${srv.address().port}/sizes/`;
const b = await webkit.launch(), out = [], errs = [];
const ok = (n, c, x = '') => out.push((c ? 'PASS ' : 'FAIL ') + n + (x ? ' | ' + x : ''));
async function page(init) { const c = await b.newContext({ ...devices['iPhone 13'] }); if (init) await c.addInitScript(init); const p = await c.newPage(); p.on('pageerror', e => errs.push(e.message.slice(0, 200))); await p.goto(base, { waitUntil: 'load' }); await p.waitForSelector('.row'); await p.waitForTimeout(500); return p; }
const rows = p => p.locator('.at').evaluateAll(a => a.filter(x => x.closest('.row')).map(x => x.textContent));
await Promise.all([
 (async () => { const p = await page();
  ok('new visitor is on nothing', (await rows(p)).every(t => t.startsWith('Not on it yet')), (await rows(p))[0]);
  await p.screenshot({ path: root + 'b1.png' });
  await p.tap('[data-open="games"]'); await p.waitForSelector('.size'); ok('field opens at the top', (await p.evaluate(() => scrollY)) < 5);
  await p.locator('.have label').nth(0).tap(); await p.locator('.have label').nth(1).tap(); ok('two checks = size 1', (await p.textContent('#now')).includes("You're at size 1"), await p.textContent('#now'));
  ok('badge on card 1 only', await p.locator('.here:visible').count() === 1 && await p.locator('.size.me[data-n="1"]').count() === 1);
  await p.locator('.gap button').first().tap(); ok('between opens', await p.locator('.gap ol').first().isVisible());
  await p.fill('#other input', '<b>Blender</b>'); await p.tap('#other button'); ok('other saved as plain text', (await p.textContent('#mine')).includes('<b>Blender</b>'));
  await p.screenshot({ path: root + 'b2.png', fullPage: true });
  await p.tap('#back'); await p.waitForSelector('.row'); ok('back shows the board', (await rows(p))[1].includes('Size 1'), (await rows(p))[1]);
  await p.reload(); await p.waitForSelector('.row'); ok('answers survive a reload', (await rows(p))[1].includes('Size 1'));
  await p.tap('[data-f="river"]'); ok('filter hides a field', await p.locator('.row').count() === 3); await p.tap('[data-f="river"]');
  await p.fill('#find', 'dam'); ok('search finds river power', await p.locator('.row').count() === 1 && (await p.textContent('.row')).includes('River')); await p.fill('#find', 'zzz'); ok('empty search explains itself', (await p.textContent('#rows')).includes("don't have that field")); await p.fill('#find', '');
  ok('no sideways scroll', await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
  const small = await p.evaluate(() => [...document.querySelectorAll('main button,main input')].filter(e => e.offsetParent && e.getBoundingClientRect().height < 44).length); ok('all buttons 44px+', small === 0, String(small)); })(),
 live ? null : (async () => { const p = await page(() => localStorage.setItem('sb-test-auth-token', '1')); ok("Jaron's board fills in", (await p.textContent('#who')) === "Jaron's board", (await rows(p)).join(' / ')); await p.screenshot({ path: root + 'b3.png', fullPage: true }); })(),
]);
console.log(out.join('\n')); console.log('page errors', errs.length, errs.join(' ; ')); await b.close(); srv.close();
