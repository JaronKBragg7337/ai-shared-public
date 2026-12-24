// The drawn show as a plain video file: node film.mjs <day folder> <episode.wav> <out.mp4> [--from s] [--to s]
// Same shape as the Unreal file (1920x1080, 24 a second, no words on it), so everything after it stays the same.
// The studio files (/news/drawn/) come from the live site, the same ones every visitor's phone gets; if the site can't be
// reached, from the checkout on this PC. The day folder is the one day.py made. Nothing else has to be running.
// It ends itself if drawing stops for 90 seconds, and looks at its own film before calling it good.
//   exit 0 = good film    3 = drawing got stuck or failed    4 = the film looks wrong (length, black or frozen picture)
// PACE=90 pictures a second at most (0 = flat out, about 170). On 12/23 the MSI lost power while this ran flat out beside other
// jobs, so it now takes about 5 minutes instead of 3, on purpose. The card's heat and power are written down every 15 seconds.
// BIG=0 draws on the small graphics chip instead of the NVIDIA card (slow, about 15 minutes).  LOCAL=1 skips the live site.
import http from 'http'; import fs from 'fs'; import path from 'path'; import { createRequire } from 'module'; import { spawn, spawnSync, execFile } from 'child_process';
const PW = createRequire('C:/Users/lilli/AI-Shared/tools/site-reel/package.json')('playwright-core');
const [, , DAY, WAV, OUT, ...fl] = process.argv, opt = (n, d) => fl.includes(n) ? +fl[fl.indexOf(n) + 1] : d;
const SITE = process.env.NEWS_SITE || 'C:/Users/lilli/Projects/heartbeat-observatory', LIVE = process.env.LOCAL === '1' ? '' : 'https://heartbeatobservatory.com';
const W = 1920, H = 1080, F = 24, SS = +(process.env.SS || 1.5), PACE = +(process.env.PACE ?? 90), t0 = Date.now(), log = (...a) => console.log(((Date.now() - t0) / 1000).toFixed(0).padStart(4) + ' s ', ...a);
const day = JSON.parse(fs.readFileSync(path.join(DAY, 'day.json'), 'utf8')), n0 = Math.round(opt('--from', 0) * F), n1 = Math.min(Math.round(day.length * F), Math.round(opt('--to', 1e9) * F));
const T = { js: 'text/javascript', json: 'application/json', webp: 'image/webp', glb: 'model/gltf-binary', m4a: 'audio/mp4', dat: 'application/octet-stream' };
const PAGE = `<!DOCTYPE html><meta charset="utf-8"><script type="importmap">{"imports":{"three":"/news/drawn/vendor/three.module.min.js","three/addons/":"/news/drawn/vendor/"}}</script><body style="margin:0;background:#07080b"></body>`;
let from = { live: 0, here: 0 };
async function studio(p) {      // one studio file: the live one, else the one on this PC
  if (LIVE) for (let i = 0; i < 2; i++) try { const r = await fetch(LIVE + p, { signal: AbortSignal.timeout(20000) }); if (r.ok) { from.live++; return Buffer.from(await r.arrayBuffer()); } break; } catch (e) { }
  const b = fs.readFileSync(path.join(SITE, p)); from.here++; return b;
}
const server = http.createServer(async (q, s) => {
  const p = decodeURIComponent(q.url.split('?')[0]);
  try {
    if (p.includes('..')) throw 0; if (p === '/') { s.writeHead(200, { 'content-type': 'text/html' }); return s.end(PAGE); }
    const b = p.startsWith('/day/') ? fs.readFileSync(path.join(DAY, p.slice(5))) : p.startsWith('/news/drawn/') ? await studio(p) : null; if (!b) throw 0;
    s.writeHead(200, { 'content-type': T[p.split('.').pop()] || 'application/octet-stream', 'cache-control': 'no-store' }); s.end(b);
  } catch (e) { if (p !== '/favicon.ico') log('missing', p); s.writeHead(404); s.end(); }
});
await new Promise(r => server.listen(0, '127.0.0.1', r));
let b, f, beat = Date.now(), done = false; const quit = async (c, m) => { if (done) return; done = true; if (m) log(m); try { if (f && f.exitCode === null) f.kill(); } catch (e) { } try { await Promise.race([b && b.close(), new Promise(r => setTimeout(r, 8000))]); } catch (e) { } process.exit(c); };
const seen = []; const feel = setInterval(() => execFile('nvidia-smi', ['--query-gpu=temperature.gpu,power.draw,utilization.gpu,clocks.gr', '--format=csv,noheader,nounits'], { windowsHide: true, timeout: 8000 }, (e, o) => { if (e) return; const x = o.trim().split(', ').map(Number); seen.push(x); log(`card: ${x[0]} C, ${x[1]} W, ${x[2]}% busy, ${x[3]} MHz`); }), 15000);
setInterval(() => { if (Date.now() - beat > 90000) quit(3, 'STUCK: no new picture for 90 seconds'); }, 5000);
for (const n of ['unhandledRejection', 'uncaughtException']) process.on(n, e => quit(3, 'FAILED: ' + String(e && e.message || e).slice(0, 400)));
b = await PW.chromium.launch({ args: [...(process.env.BIG === '0' ? [] : ['--force_high_performance_gpu']), '--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist', '--headless=new', '--disable-background-timer-throttling', '--disable-renderer-backgrounding'] });
const p = await b.newPage({ viewport: { width: 600, height: 400 } }); p.on('pageerror', e => log('page error:', e.message.slice(0, 300))); p.on('console', m => { if (m.type() === 'warning' || m.type() === 'error') log('page:', m.text().slice(0, 200)); });
await p.goto('http://127.0.0.1:' + server.address().port + '/');
log(await p.evaluate(() => { const g = document.createElement('canvas').getContext('webgl2'); return g.getParameter(g.getExtension('WEBGL_debug_renderer_info').UNMASKED_RENDERER_WEBGL).slice(0, 60); }));
await p.evaluate(async ([w, h]) => { const { drawnPlayer } = await import('/news/drawn/player.js'); const v = drawnPlayer('/day/', { still: 1, size: [w, h], who: 'alien' }); document.body.append(v); v.style.cssText += ';width:480px;height:270px;position:relative'; window.v = v; await v.dayReady; }, [W * SS, H * SS]);
fs.mkdirSync(path.dirname(OUT), { recursive: true }); const tmp = OUT.replace(/\.mp4$/i, '') + '.part.mp4';
f = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'h264', '-framerate', String(F), '-i', '-', '-ss', String(n0 / F), '-t', String((n1 - n0) / F), '-i', WAV, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-threads', '6', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', tmp], { stdio: ['pipe', 'inherit', 'inherit'] });
f.on('error', e => quit(3, 'ffmpeg: ' + e.message)); f.stdin.on('error', () => 0); const closed = new Promise(r => f.on('close', r));
await p.exposeFunction('put', async s => { beat = Date.now(); if (!f.stdin.write(Buffer.from(s, 'base64'))) await new Promise(r => f.stdin.once('drain', r)); });
await p.exposeFunction('at', i => log(`${i} of ${n1} pictures`));
const r = await p.evaluate(async ([n0, n1, F, W, H, SS, PACE]) => {
  for (let i = 36; i > 0; i--) await v.shoot(Math.max(0, (n0 - i) / F));      // heads and eyes settle first
  let last = Promise.resolve(), bad = null; const b64 = u => { let s = ''; for (let i = 0; i < u.length; i += 32768) s += String.fromCharCode.apply(null, u.subarray(i, i + 32768)); return btoa(s); };
  const cfg = { codec: 'avc1.640028', width: W, height: H, bitrate: 24e6, framerate: F, hardwareAcceleration: 'prefer-hardware', avc: { format: 'annexb' }, latencyMode: 'quality' }; if (!(await VideoEncoder.isConfigSupported(cfg)).supported) throw new Error('no encoder');
  const e = new VideoEncoder({ output: c => { const u = new Uint8Array(c.byteLength); c.copyTo(u); const s = b64(u); last = last.then(() => put(s)); }, error: x => bad = x }); e.configure(cfg);
  const small = SS === 1 ? null : new OffscreenCanvas(W, H), x = small && small.getContext('2d', { alpha: false }); if (x) x.imageSmoothingQuality = 'high'; const t0 = performance.now();
  for (let i = n0; i < n1; i++) {
    if (bad) throw bad; const c = await v.shoot(i / F); let s = c; if (x) { x.drawImage(c, 0, 0, W, H); s = small; } const q = new VideoFrame(s, { timestamp: Math.round((i - n0) * 1e6 / F), alpha: 'discard' }); e.encode(q, { keyFrame: (i - n0) % 48 === 0 }); q.close();
    while (e.encodeQueueSize > 6) await new Promise(r => setTimeout(r, 1)); if (i % 240 === 0) await last; if (PACE) { const early = (i - n0) * 1000 / PACE - (performance.now() - t0); if (early > 4) await new Promise(r => setTimeout(r, early)); } if (i % 4800 === 0) at(i);
  }
  await e.flush(); await last; return `${n1 - n0} pictures, ${((n1 - n0) * 1000 / (performance.now() - t0)).toFixed(0)} a second`;
}, [n0, n1, F, W, H, SS, PACE]).catch(e => quit(3, 'FAILED: ' + e.message.slice(0, 400)));
if (done) await new Promise(() => 0);
clearInterval(feel); if (seen.length) log(`card at its hottest ${Math.max(...seen.map(x => x[0]))} C, most power ${Math.max(...seen.map(x => x[1] || 0))} W`);
f.stdin.end(); const beater = setInterval(() => { beat = Date.now(); }, 5000), code = await Promise.race([closed, new Promise(r => setTimeout(() => r('late'), 240000))]); clearInterval(beater); if (code !== 0) await quit(3, 'ffmpeg ended with ' + code);
log(r, `| studio files: ${from.live} from the live site, ${from.here} from this PC`);
// ---- look at the film: right length, sound in it, never black, never frozen
const want = (n1 - n0) / F, probe = JSON.parse(spawnSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration:stream=codec_type,duration', '-of', 'json', tmp], { encoding: 'utf8' }).stdout || '{}'), len = +((probe.format || {}).duration || 0), wrong = [];
if (Math.abs(len - want) > 1) wrong.push(`length ${len.toFixed(1)} s, wanted ${want.toFixed(1)}`); if (!(probe.streams || []).some(s => s.codec_type === 'audio')) wrong.push('no sound');
let before = null, same = 0; const dark = [], light = [], N = 24; for (let i = 0; i < N; i++) {
  const t = want * (i + .5) / N, g = spawnSync('ffmpeg', ['-v', 'error', '-ss', t.toFixed(2), '-i', tmp, '-frames:v', '1', '-vf', 'scale=96:54', '-pix_fmt', 'gray', '-f', 'rawvideo', '-'], { maxBuffer: 1e7 }).stdout, m = g && g.length ? g.reduce((a, c) => a + c, 0) / g.length : 0, sd = g && g.length ? Math.sqrt(g.reduce((a, c) => a + (c - m) ** 2, 0) / g.length) : 0;
  if (m < 7 || sd < 5) dark.push(`${t.toFixed(0)} s (light ${m.toFixed(0)}, contrast ${sd.toFixed(0)})`); if (before && g.length === before.length) { let d = 0; for (let k = 0; k < g.length; k++) d += Math.abs(g[k] - before[k]); if (d / g.length < .15) same++; } before = g; light.push(m); beat = Date.now();
}
light.sort((x, y) => x - y); log(`light in ${N} looks: darkest ${light[0].toFixed(0)}, middle ${light[N >> 1].toFixed(0)}, brightest ${light[N - 1].toFixed(0)}`);
if (dark.length > 1) wrong.push('black or empty at ' + dark.join(', '));      // a dark story picture is fine: 12/23 had a real shot at 17 if (same > N / 3) wrong.push(`${same} of ${N - 1} looks are the same picture`);
if (wrong.length) { log('kept for a look: ' + tmp); await quit(4, 'THE FILM LOOKS WRONG: ' + wrong.join('; ')); }
fs.renameSync(tmp, OUT); log(`GOOD ${OUT} ${(fs.statSync(OUT).size / 1e6).toFixed(1)} MB, ${len.toFixed(1)} s`); await quit(0);
