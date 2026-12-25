// Spoken replies for Skydive. Talks to the voice service already running on this computer (127.0.0.1:8848) and nothing else.
//   say.cmd                        opens a window: type a line, press Enter, hear it
//   node say.mjs "One reply."      says one thing, waits until it has been spoken, then exits (0 = spoken, 1 = not)
//   node say.mjs --file reply.txt  says a text file        --voice af_bella  another voice        --check  is the service up? (silent)
import http from 'node:http'; import readline from 'node:readline'; import fs from 'node:fs'; import { fileURLToPath } from 'node:url';
const BASE = 'http://127.0.0.1:8848', FROM = 'skydive';
export const VOICES = { heart: 'af_heart', bella: 'af_bella', emma: 'bf_emma', michael: 'am_michael', puck: 'am_puck' };
let voice = VOICES.heart; const pick = v => VOICES[v] || (/^[a-z]{2}_[a-z]+$/.test(v || '') ? v : null), sleep = ms => new Promise(r => setTimeout(r, ms));

// what is written is not always what should be read out
export function plain(t) {
  return String(t).replace(/```[\s\S]*?```/g, ' There is some code on the screen. ').replace(/`([^`]+)`/g, '$1').replace(/!?\[([^\]]+)\]\([^)]*\)/g, '$1')
    .replace(/https?:\/\/(?:www\.)?([^\s/)]+)\S*/g, (_, h) => h.replace(/\.$/, '').replace(/\./g, ' dot ')).replace(/^\s*(?:[-*•]|\d+[.)]|#{1,6}|>)\s+/gm, '').replace(/(?<![\w*])(\*\*|__|\*|~~)(?=\S)(.+?)(?<=\S)\1(?![\w*])/g, '$2')
    .replace(/[\p{Extended_Pictographic}\u200d\ufe0f]/gu, '').replace(/\s*[—–]\s*/g, ', ').replace(/&/g, ' and ').replace(/([^.!?:;,\s])[ \t]*\n+/g, '$1. ').replace(/\s+/g, ' ').trim();
}
// the voice cuts long text off without saying so, so it gets a sentence or two at a time; short pieces also start sooner
export function parts(t, max = 140) {
  const out = []; let cur = ''; const add = s => { if (cur && cur.length + s.length + 1 > max) { out.push(cur); cur = ''; } cur = cur ? cur + ' ' + s : s; };
  for (const s of t.split(/(?<=[.!?]['\u2019\")]?)\s+/)) { let r = s.trim(); while (r.length > max) { let i = Math.max(r.lastIndexOf(', ', max), r.lastIndexOf('; ', max)); if (i < 60) i = r.lastIndexOf(' ', max); if (i < 1) i = max; add(r.slice(0, i + 1).trim()); r = r.slice(i + 1).trim(); } if (r) add(r); }
  if (cur) out.push(cur); return out;
}
// the service answers nothing while it is making speech (7 s for a short line, 12/24), so slow means busy; a service that is down refuses at once
// (a new connection every time: the service drops kept-open ones while it is busy)
const call = (p, body) => new Promise((ok, no) => { const q = http.request(BASE + p, { method: body ? 'POST' : 'GET', agent: false, timeout: 60000, headers: { 'content-type': 'application/json' } }, r => { let b = ''; r.on('data', d => b += d); r.on('end', () => { try { r.statusCode < 300 ? ok(JSON.parse(b)) : no(Error('the voice service answered ' + r.statusCode)); } catch (e) { no(e); } }); });
  q.on('timeout', () => q.destroy(Error('the voice service has been busy for a minute'))); q.on('error', no); q.end(body && JSON.stringify(body)); });
const why = e => e?.code === 'ECONNREFUSED' ? 'the voice service is not running (127.0.0.1:8848)' : e.message;
async function say(text, cut = false) { const p = parts(plain(text)); for (let i = 0; i < p.length; i++) await call('/say', { text: p[i], from: FROM, voice, interrupt: cut && !i }); return p.length; }
async function finish(max = 180000) { const t = Date.now(); await sleep(250); while (Date.now() - t < max) { const h = await call('/health'); if (!h.speaking && !h.queued) return (Date.now() - t) / 1000; await sleep(200); } return null; }

if (process.argv[1] && fileURLToPath(import.meta.url).toLowerCase() === fs.realpathSync(process.argv[1]).toLowerCase()) {
  const a = process.argv.slice(2), words = []; let file, check = 0;
  for (let i = 0; i < a.length; i++) { if (a[i] === '--voice') { const v = pick(a[++i]); if (!v) { console.log('NOT SPOKEN: no voice called ' + a[i]); process.exit(1); } voice = v; } else if (a[i] === '--file') file = a[++i]; else if (a[i] === '--check') check = 1; else words.push(a[i]); }
  try {
    const h = await call('/health'); if (h.backend !== 'kokoro') console.log(`Note: the good voices are not loaded (${h.backend}), so this may sound like plain Windows speech.`);
    if (check) { console.log(`READY. Voice service: ${h.backend}. Skydive's voice: ${voice}.`); process.exit(0); }
    const text = file ? fs.readFileSync(file, 'utf8') : words.join(' ');
    if (text.trim()) { const n = await say(text), s = n && await finish(); console.log(n && s !== null ? `SPOKEN in ${s.toFixed(1)} s (${voice})` : 'NOT SPOKEN: ' + (n ? 'it is still talking after 3 minutes' : 'nothing to read out')); process.exit(n && s !== null ? 0 : 1); }
  } catch (e) { console.log('NOT SPOKEN: ' + why(e)); process.exit(1); }
  console.log(`Skydive's voice is ready (${voice}).\nType a reply and press Enter to say it out loud.\n  /stop           stop talking\n  /voice NAME     ${Object.keys(VOICES).join(', ')}\n  /test           say a short test\n  /quit           close`);
  const rl = readline.createInterface({ input: process.stdin, output: process.stdout, prompt: 'say> ' }); let open = true; rl.on('close', () => open = false); rl.prompt();
  for await (const line of rl) { const l = line.trim(), [c, arg] = l.split(/\s+/); try {
    if (c === '/quit') break; else if (c === '/stop') { await say('Okay.', true); console.log('stopped'); }
    else if (c === '/voice') { const v = pick(arg); if (v) { voice = v; await say('This is how I sound now.', true); console.log('voice: ' + v); } else console.log('voices: ' + Object.keys(VOICES).join(', ')); }
    else if (c === '/test') { await say('Hi, this is Skydive. If you can hear this, spoken replies are working.', true); console.log('test sent'); }
    else if (l.startsWith('/')) console.log('not a command: ' + c); else if (l) console.log(await say(l) ? 'sent' : 'nothing to read out');
  } catch (e) { console.log('NOT SPOKEN: ' + why(e)); } if (open) rl.prompt(); }
  process.exit(0);
}
