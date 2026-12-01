// READ ONLY. Fable's helper for the nightly read of Tessa Tally; not part of her home and not one of her tasks.
//   node agents/fable/helpers/tessa_trace.mjs [out.jsonl] [data folder]
// Lives her saved visits again in Node, from her birth backup (kept inside every full export her own night task saves on
// the MSI) along her saved record, with her pinned body: exactly what her nightly replay does. After every visit it writes
// down the smallest, the largest and the sum of each of her skin cells' eight learned numbers. It calls nothing (no
// network, no key), opens her saved files for reading only, and writes ONE file: the out file (default: in Fable's notes).
// If one visit does not come out the same as her record, it stops and nothing is read from it: that is then a fault in
// this helper or in her replay, never a discovery (her own 12:40 AM replay is the gate, not this).
// Why it exists (Monday 11/30/2026): her home keeps her numbers every 100 rooms (her fine record). Her door answer number
// moves in single rooms, and her lamp answer number came within 37 of it between two fine records that both said 44 or
// more. Read the day from this file with: python agents/fable/helpers/tessa_trace_read.py
import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';

const SECOND = 'C:/Users/lilli/Projects/creature-observatory/second/';
const imp = (p) => import(pathToFileURL(SECOND + p).href);
const { restoreBody, skinOf } = await imp('src/form.mjs');
const { LifeStream } = await imp('src/stream.mjs');
const { oneVisit } = await imp('src/world.mjs');
const { R1 } = await imp('body/core/books.mjs');

const out = process.argv[2] || 'C:/Users/lilli/AI-Shared/agents/fable/notes/tessa-trace/life.jsonl';
const data = process.argv[3] || 'C:/Users/lilli/Projects/creature-second-data';
const ex = path.join(data, 'exports');
const full = fs.readdirSync(ex).filter((d) => /^\d{8}-\d{6}-\d+$/.test(d) && fs.existsSync(path.join(ex, d, 'state.json'))).sort();
if (full.length === 0) throw new Error(`no full export in ${ex}`);
const her = JSON.parse(fs.readFileSync(path.join(ex, full[full.length - 1], 'state.json'), 'utf8'));
const body = restoreBody(her.birth.body), stream = LifeStream.load(her.birth.stream);
if (body.mark() !== her.meta.born.birthMark) throw new Error(`her birth backup has mark ${body.mark()}, her birth said ${her.meta.born.birthMark}`);
let rows = [];
for (const f of fs.readdirSync(path.join(ex, 'record')).filter((f) => f.endsWith('.json')).sort()) rows = rows.concat(JSON.parse(fs.readFileSync(path.join(ex, 'record', f), 'utf8')).rows);
rows.sort((a, b) => a.visit - b.visit);
const skin = skinOf(body);
const numbers = () => {
  const all = skin.map(({ q, r }) => body.weights(q, r, R1.URGE));
  const o = [];
  for (let x = 0; x < 8; x++) { let lo = Infinity, hi = -Infinity, sum = 0; for (const w of all) { if (w[x] < lo) lo = w[x]; if (w[x] > hi) hi = w[x]; sum += w[x]; } o.push([lo, hi, sum]); }
  return o;
};
const lines = [];
let before = numbers(), checked = 0;
for (const row of rows) {
  if (row.visit !== checked + 1) throw new Error(`her saved record skips from visit ${checked} to ${row.visit}`);
  let entry = stream.next();
  while (entry.v < row.entry) entry = stream.next();
  if (entry.v !== row.entry) throw new Error(`entry ${entry.v} is not ${row.entry} at visit ${row.visit}`);
  const rec = oneVisit(body, { room: entry.room, things: entry.things, n: entry.n, door: entry.door });
  const same = rec.visit === row.visit && rec.room === row.room && rec.mark === row.mark && rec.touches === row.touches && rec.flips.join(',') === row.flips.join(',');
  if (!same) throw new Error(`NOT THE SAME at visit ${row.visit}: nothing is read from this run. A fault in this helper or in her replay, never a discovery.`);
  const after = numbers();
  lines.push(JSON.stringify({ visit: row.visit, room: row.room, version: row.version, kind: row.kind, n: row.n, H: row.H, F: row.F, C: row.C, touches: row.touches, opened: row.opened, feeling: row.feeling, before, after }));
  before = after; checked += 1;
}
fs.mkdirSync(path.dirname(out), { recursive: true });
fs.writeFileSync(out, lines.join('\n') + '\n');
console.log(`lived again from her birth: ${checked} visits, every mark the same, to visit ${checked}; written ${out}`);
