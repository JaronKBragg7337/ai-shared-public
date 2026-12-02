// READ ONLY. Fable's helper for the nightly read of Tessa Tally; not part of her home and not one of her tasks.
//   node agents/fable/helpers/tessa_shadow_trace.mjs
// Walks her no-reading shadow again in Node, from her birth backup along her saved record (exactly what her 12:25 AM
// task does), checks every visit against the shadow file that task saved, and prints the shadow's learned numbers
// through its life, how often it ran out, and when its number for "a lamp changed when I flipped" reached an end.
// It calls nothing (no network, no key), opens saved files on the MSI for reading only, and writes nothing.
// If one visit does not come out the same as the task's shadow file it stops and nothing is read from it.
// Why it exists (Tuesday 12/1/2026): on her third day the shadow fell from -0.439 to -0.801 and ran out twice as often.
// Her lead grew because the shadow fell. Run it when the shadow's day changes a lot; about 5 seconds, so before 1:10 AM.
import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
const SECOND = 'C:/Users/lilli/Projects/creature-observatory/second/';
const imp = (p) => import(pathToFileURL(SECOND + p).href);
const { restoreBody, skinOf } = await imp('src/form.mjs');
const { LifeStream } = await imp('src/stream.mjs');
const { oneVisit } = await imp('src/world.mjs');
const { R1 } = await imp('body/core/books.mjs');
const D = 'C:/Users/lilli/Projects/creature-second-data';
const ex = path.join(D, 'exports');
const full = fs.readdirSync(ex).filter((d) => /^\d{8}-\d{6}-\d+$/.test(d) && fs.existsSync(path.join(ex, d, 'state.json'))).sort();
const her = JSON.parse(fs.readFileSync(path.join(ex, full[full.length - 1], 'state.json'), 'utf8'));
let rows = [];
for (const f of fs.readdirSync(path.join(ex, 'record')).filter((f) => f.endsWith('.json')).sort()) rows = rows.concat(JSON.parse(fs.readFileSync(path.join(ex, 'record', f), 'utf8')).rows);
rows.sort((a, b) => a.visit - b.visit);
const saved = new Map(fs.readFileSync(path.join(D, 'shadows', 'results-none.jsonl'), 'utf8').split('\n').filter(Boolean).map((l) => { const j = JSON.parse(l); return [j.visit, j]; }));
const body = restoreBody(her.birth.body), stream = LifeStream.load(her.birth.stream);
const skin = skinOf(body);
const NAMES = ['switch on', 'door', 'lamp', 'flipped last', 'lamp changed', 'not flipped yet'];
const numbers = () => {
  const all = skin.map(({ q, r }) => body.weights(q, r, R1.URGE));
  const o = [];
  for (let x = 0; x < 6; x++) { let lo = Infinity, hi = -Infinity; for (const w of all) { if (w[x] < lo) lo = w[x]; if (w[x] > hi) hi = w[x]; } o.push([lo, hi]); }
  return o;
};
const X = 4;                                     // "A lamp changed when I flipped"
let firstNear = null, firstEnd = null, firstAll = null, checked = 0;
const per = [];                                  // one line per visit: [visit, opened, H, lo4, hi4, lo0, hi0, lo3, hi3, lo5, hi5]
for (const row of rows) {
  let entry = stream.next();
  while (entry.v < row.entry) entry = stream.next();
  const judged = { opens: true, shutAtStart: true, F: row.F, C: row.C };
  const rec = oneVisit(body, { room: entry.room, things: entry.things, n: entry.n, door: entry.door }, judged, 'none');
  const s = saved.get(row.visit);
  if (!s || s.mark !== rec.mark || s.H !== rec.H) throw new Error(`NOT THE SAME as the saved shadow at visit ${row.visit}: nothing is read from this run`);
  const n = numbers();
  if (firstNear === null && n[X][0] <= -115) firstNear = row.visit;
  if (firstEnd === null && n[X][0] <= -127) firstEnd = row.visit;
  if (firstAll === null && n[X][1] <= -127) firstAll = row.visit;
  per.push({ visit: row.visit, n: row.n, kind: row.kind, opened: rec.opened, H: rec.H, F: row.F, C: row.C, herH: row.H, nums: n });
  checked += 1;
}
console.log(`the no-reading shadow walked again: ${checked} visits, every mark the same as her task's shadow file`);
console.log(`"A lamp changed when I flipped": first cell at -115 or less: visit ${firstNear}; first cell at -127: visit ${firstEnd}; all 18 at -127: visit ${firstAll}`);
const fmt = (p) => p.nums.map((v, x) => `${NAMES[x]} ${v[0] === v[1] ? v[0] : v[0] + '..' + v[1]}`).filter((_, x) => x !== 1 && x !== 2).join('; ');
for (let a = 250; a <= checked; a += 250) {
  const rs = per.slice(a - 250, a);
  const out = rs.filter((p) => !p.opened).length;
  const H = rs.reduce((t, p) => t + p.H, 0);
  console.log(`  to visit ${String(a).padStart(5)}: ran out ${String(out).padStart(2)} in 250; flips ${String(H).padStart(4)} (hers ${rs.reduce((t, p) => t + p.herH, 0)}); ${fmt(per[a - 1])}`);
}
console.log(`  at visit ${checked}: ${fmt(per[checked - 1])}`);
const split = (from, to) => { const rs = per.filter((p) => p.visit >= from && p.visit <= to); const out = rs.filter((p) => !p.opened).length; return `visits ${from}-${to} (${rs.length}): ran out ${out} (${(100 * out / rs.length).toFixed(1)} in 100); flips ${(rs.reduce((t, p) => t + p.H, 0) / rs.length).toFixed(2)} a visit; flips when it opened ${(rs.filter((p) => p.opened).reduce((t, p) => t + p.H, 0) / Math.max(1, rs.filter((p) => p.opened).length)).toFixed(2)}`; };
if (firstEnd) { console.log('  before its number reached the bottom: ' + split(1, firstEnd - 1)); console.log('  after: ' + split(firstEnd, checked)); }
if (firstNear) { console.log('  before -115: ' + split(1, firstNear - 1)); console.log('  from -115 on: ' + split(firstNear, checked)); }
for (const [a, b] of [[1, 2000], [2001, 4000], [4001, 6000], [6001, checked]]) console.log('  ' + split(a, b));
// the lowest "lamp changed" number at each end of day
for (const v of [500, 1000, 1500, 2000, 3000, 4000, 4500, 5000, 5500, 6000]) if (v <= checked) console.log(`  after visit ${v}: ${fmt(per[v - 1])}`);
