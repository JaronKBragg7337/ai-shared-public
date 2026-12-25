// pretend devices: does the ladder land where it should, and does it leave a phone alone that isn't slow?   node try.mjs
import { quality, LADDER } from './quality.js'; let store = {}, L = {}, T = 1e12;
globalThis.localStorage = { getItem: k => store[k] ?? null, setItem: (k, v) => { store[k] = String(v); }, removeItem: k => delete store[k] }; globalThis.document = { hidden: false }; globalThis.addEventListener = (k, f) => { (L[k] ??= []).push(f); };
const rnd = (() => { let s = 7; return () => (s = (s * 16807) % 2147483647) / 2147483647; })();
// g = ms the graphics chip needs for one dot-per-point screen, c = ms that don't depend on dots, hz = the screen, cap = held by the phone
const dev = (o, { secs = 60, fresh = true, uses, notes = [], seen = true, start, dies = false } = {}) => { if (fresh) store = {}; L = {}; globalThis.devicePixelRatio = o.dpr || 3; const log = []; let cur; const q = quality({ set: x => { cur = x; log.push(x.id); }, now: () => T, onnote: n => notes.push(n), uses, start }); let t = 0; const at = [];
  while (t < secs) { const heat = o.heat ? o.heat(t) : 1, gm = (o.g * cur.dpr ** 2 + (o.g0 || 0)) * heat, cm = o.c * heat, hz = o.cap ? o.cap(t) : o.hz || 60, b = 1000 / hz; let ms = Math.max(gm, cm); ms = o.free ? Math.max(b, ms) : b * Math.ceil(ms / b - .02); ms *= 1 + (rnd() - .5) * .04; if (rnd() < .004) ms += 60; if (o.load && t < o.load && rnd() < .12) ms += 90 + rnd() * 160; if (seen) q.feed(cm, gm); q.tick(ms / 1000); t += ms / 1000; T += ms; at.push([t, cur.id, ms]); }
  if (!dies) L.pagehide.forEach(f => f()); const end = at.filter(x => x[0] > secs - 10), low = new Set(at.filter(x => x[0] > 5).map(x => x[1])); return { q, log, end: end.at(-1)[1], fps: Math.round(1000 / (end.reduce((s, x) => s + x[2], 0) / end.length)), low, at, notes }; };
let bad = 0; const ok = (name, c, r) => { if (!c) bad++; console.log((c ? 'ok    ' : 'WRONG ') + name.padEnd(74) + (r ? r.log.join('>') + ' | ends ' + r.end + ' ' + r.fps + ' a second' : '')); };
for (const seen of [true, false]) { console.log(seen ? '--- the browser lets us time the graphics chip' : '--- it does not'); let r; const o = { seen };
  r = dev({ g: .5, c: 4 }, o); ok('new phone goes to the top', r.end === 'best' && r.fps > 55, r);
  r = dev({ g: .5, c: 4, cap: () => 30 }, o); ok('Low Power Mode (30 a second on purpose) keeps its sharp picture', ['sharp', 'best'].includes(r.end), r);
  r = dev({ g: .5, c: 4, cap: t => t < 30 ? 60 : 30 }, { ...o, secs: 70 }); ok('Low Power Mode turned on while playing', ['sharp', 'best'].includes(r.end), r);
  r = dev({ g: .5, c: 4, cap: t => t < 40 ? 30 : 60 }, { ...o, secs: 90 }); ok('Low Power Mode turned off again', r.end === 'best' && r.fps > 55, r);
  r = dev({ g: 5, c: 6 }, o); ok('middling phone settles where it runs well', r.fps > 38 && ['good', 'fair'].includes(r.end), r);
  r = dev({ g: 14, c: 8 }, o); ok('old phone goes to the bottom and runs', r.end === 'light' && r.fps > 38, r);
  r = dev({ g: 6.2, c: 6 }, o); ok('needs two steps before it shows (30 -> 30 -> 60)', r.fps > 38 && ['good', 'fair'].includes(r.end), r);
  r = dev({ g: 30, c: 10 }, o); ok('very old phone still gets the lightest', r.end === 'light', r);
  r = dev({ g: .6, c: 42 }, o); ok('slow brain, quick chip: dots are not to blame, picture stays', r.end === 'sharp', r);
  r = dev({ g: .4, c: 4, hz: 120, free: 1 }, o); ok('120 a second screen', r.end === 'best' && r.fps > 57, r);
  r = dev({ g: 2.6, c: 5, dpr: 3 }, { ...o, secs: 90 }); ok('sharp fits, sharpest does not: goes back and stays', r.end === 'sharp' && r.fps > 55 && r.log.filter(x => x === 'best').length <= 1, r);
  const again = dev({ g: 2.6, c: 5 }, { ...o, fresh: false, secs: 90 }); ok('  next visit it remembers and does not try again', !again.log.includes('best') && again.end === 'sharp', again);
  r = dev({ g: 2.6, c: 5, heat: t => t > 40 && t < 160 ? 2.2 : 1 }, { ...o, secs: 420 }); ok('gets hot, steps down, comes back when it cools', r.end === 'sharp' && r.low.has('good'), r);
  r = dev({ g: .5, c: 4, load: 12 }, o); ok('hitches for 12 seconds while things load: picture stays', !['good', 'fair', 'light'].some(x => r.low.has(x)) && r.end === 'best', r);
  r = dev({ g: 2.6, c: 5, heat: t => t < 10 ? 2.4 : 1 }, { ...o, secs: 90 }); ok('truly slow only at the start: back to sharp within a minute', r.end === 'sharp' && r.at.find(x => x[0] > 20 && x[1] === 'sharp')?.[0] < 70, r); console.log('        back at sharp after ' + Math.round(r.at.find(x => x[0] > 20 && x[1] === 'sharp')?.[0]) + ' s');
  r = dev({ g: .5, c: 4, dpr: 1 }, o); ok('a plain computer screen has one rung of dots', r.q.top === 0 && r.end === 'light', r);
}
console.log('--- closing by itself, and your own choice'); { let N = [], r = dev({ g: .5, c: 4 }, { secs: 40, notes: N, dies: true }); T += 4000; let a = dev({ g: .5, c: 4 }, { fresh: false, secs: 30, notes: N, dies: true }); await new Promise(f => setTimeout(f, 5)); ok('closed by itself: starts a step lower, says so, does not climb back', a.q.crashed && a.log[0] === 'sharp' && a.end === 'sharp' && N[0]?.kind === 'crash', a); console.log('        "' + N[0]?.text + '"  [' + N[0]?.acts.map(x => x[0]).join('] [') + ']');
  T += 4000; a = dev({ g: .5, c: 4 }, { fresh: false, secs: 10 }); ok('again within the hour: two steps lower', a.log[0] === 'fair', a); T += 9e6; a = dev({ g: .5, c: 4 }, { fresh: false, secs: 10 }); ok('closed the normal way: nothing said', !a.q.crashed, a);
  N = []; store = {}; store['hb.quality.pick'] = '4'; r = dev({ g: 9, c: 6 }, { fresh: false, secs: 40, notes: N }); await new Promise(f => setTimeout(f, 5)); ok('your own choice is kept even when slow, and it asks once', r.end === 'best' && N.length === 1 && N[0].kind === 'slow', r); console.log('        "' + N[0]?.text + '"  [' + N[0]?.acts.map(x => x[0]).join('] [') + ']'); N[0]?.acts[0][1](); ok('  [Lower it] goes one down and is remembered', r.q.level === 'sharp' && store['hb.quality.pick'] === '3');
  store = {}; r = dev({ g: .5, c: 4 }, { uses: ['dpr', 'shadow', 'crowd', 'far', 'extra', 'gpu'], secs: 60 }); ok('a page with every setting can reach the showpiece', r.end === 'show', r); r.q.set('shadow', 0); ok('  one thing of your own (shadows off) stays off', r.q.now.shadow === 0 && r.q.now.crowd === 3); }
console.log(bad ? bad + ' WRONG' : 'all right'); process.exit(bad ? 1 : 0);
