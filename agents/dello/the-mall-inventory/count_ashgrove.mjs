// Counts triangles of the Ashgrove furniture + street props by running the town's own builder in memory. Reads only.
import { readFileSync } from 'node:fs'; import vm from 'node:vm';
const R = 'C:/Users/lilli/Projects/heartbeat-observatory/world3/town/render/';
const any = new Proxy(function () {}, { get: (t, k) => k === Symbol.toPrimitive ? () => 1 : k === 'length' ? 0 : any, apply: () => any, construct: () => any, set: () => true });
const win = { devicePixelRatio: 1, innerWidth: 800, innerHeight: 600, addEventListener() {}, location: { search: '', href: 'http://x/' }, matchMedia: () => ({ matches: false, addEventListener() {} }), localStorage: { getItem: () => null, setItem() {} } };
const ctx = vm.createContext(Object.assign(win, { window: win, console, Math, document: any, navigator: { userAgent: 'x', maxTouchPoints: 0 }, performance, URLSearchParams, setTimeout, requestAnimationFrame() {}, fetch: () => new Promise(() => {}), Image: function () {} }));
for (const f of ['core', 'geom', 'plan', 'furniture', 'buildings', 'props']) { try { vm.runInContext(readFileSync(R + f + '.js', 'utf8'), ctx, { filename: f }); } catch (e) { console.error(f, String(e).slice(0, 160)); } }
const T = win.TOWN, mats = {}; const mat = (k) => mats[k] ??= { name: k, world: 1, id: k };
T.Mats = new Proxy({}, { get: (t, k) => mat(String(k)) });
if (!T.World) T.World = {}; for (const k of ['colliders', 'assets', 'lights', 'items']) T.World[k] ??= [];
const out = {}; const rnd = () => 0.5;
const run = (k, fn) => { const b = new T.Builder(); try { fn(b); out[k] = b.tris; } catch (e) { out[k] = 'ERR ' + String(e).slice(0, 90); } };
for (const [k, d] of Object.entries(T.FURN)) run('furn:' + k, (b) => d.build(b, { w: 2.4, d: 1, len: 2.4, n: 3, big: 1, seed: 1, l: 2.4, tint: [1, 1, 1], variant: 0, kind: 'general', c: 0, h: 1 }));
const P = T.Props || {}; const dt = new T.Builder();
run('prop:tree', (b) => P.tree(b, 0, 0, rnd, 1)); run('prop:bush', (b) => P.bush(b, 0, 0, rnd)); run('prop:lamp', (b) => P.lamp(b, dt, 0, 0, 0));
for (const k of ['hydrant', 'bench', 'mailbox', 'car', 'bin', 'playSet', 'sign', 'fence']) if (P[k]) { run('prop:' + k, (b) => P[k](b, 0, 0, 0, rnd)); if (typeof out['prop:' + k] === 'string') run('prop:' + k, (b) => P[k](b, 0, 0, rnd, 0)); }
console.log(JSON.stringify(out, null, 1));
