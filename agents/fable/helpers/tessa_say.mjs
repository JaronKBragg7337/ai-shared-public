// READ ONLY. Fable's helper for the nightly read of Tessa Tally; not part of her home and not one of her tasks.
//   node agents/fable/helpers/tessa_say.mjs <visit> [visit ...]
// Lives her saved visits again in Node exactly as tessa_trace.mjs does (her birth backup, her saved record, her pinned
// body; every mark checked), and for the visits named it prints every step her body took in that visit, as her body
// itself gives it back: each touch (why: curiosity or surprise, and which thing) and each flip (whether her inside copy
// was complete, the door answers and lamp answers her inside copy gave, her hands' scores, the switch she flipped).
// It changes nothing of hers: no file under second/ is touched, nothing is called (no network, no key), her saved files
// are opened for reading only, and it writes no file (it prints). The copy of her body lived again here is a copy in this
// process; the one line that listens to its steps passes every step through unchanged, and every visit's mark is checked
// against her record, so a step that came out differently would stop the run.
// Why it exists (Friday 12/11/2026): on a return or in a changed room her own door and lamp answers come from her inside
// copy of the room, and her record keeps only her flips and a count of touches. Her body gives back, at every flip, what
// her copy answered and whether it was complete (she senses a door or lamp answer only when it is complete).
import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';

const SECOND = 'C:/Users/lilli/Projects/creature-observatory/second/';
const imp = (p) => import(pathToFileURL(SECOND + p).href);
const { restoreBody } = await imp('src/form.mjs');
const { LifeStream } = await imp('src/stream.mjs');
const { oneVisit } = await imp('src/world.mjs');

// With --all <out.jsonl> it writes ONE file instead of printing: for every visit of her record one line with every step
// (a touch: ['t', 'c' curiosity or 's' surprise, the thing's sign, 's' switch / 'l' lamp / 'd' door / 'x' other, the
// setting; a flip: ['f', the setting, her copy complete 0/1, her copy answers 0/1, its door answers, its lamp answers,
// the switch she flipped]). Keep that file out of every repository (the tessa-trace folder is ignored by git).
const ALL = process.argv[2] === '--all' ? process.argv[3] : null;
if (process.argv[2] === '--all' && !ALL) throw new Error('--all takes the out file');
const want = new Set(ALL ? [] : process.argv.slice(2).map(Number).filter((x) => Number.isInteger(x) && x > 0));
if (!ALL && want.size === 0) throw new Error('name at least one visit, or --all <out.jsonl>');
const last = ALL ? Infinity : Math.max(...want);
const allLines = [];
const data = 'C:/Users/lilli/Projects/creature-second-data';
const ex = path.join(data, 'exports');
const full = fs.readdirSync(ex).filter((d) => /^\d{8}-\d{6}-\d+$/.test(d) && fs.existsSync(path.join(ex, d, 'state.json'))).sort();
if (full.length === 0) throw new Error(`no full export in ${ex}`);
const her = JSON.parse(fs.readFileSync(path.join(ex, full[full.length - 1], 'state.json'), 'utf8'));
const body = restoreBody(her.birth.body), stream = LifeStream.load(her.birth.stream);
if (body.mark() !== her.meta.born.birthMark) throw new Error(`her birth backup has mark ${body.mark()}, her birth said ${her.meta.born.birthMark}`);
let rows = [];
for (const f of fs.readdirSync(path.join(ex, 'record')).filter((f) => f.endsWith('.json')).sort()) rows = rows.concat(JSON.parse(fs.readFileSync(path.join(ex, 'record', f), 'utf8')).rows);
rows.sort((a, b) => a.visit - b.visit);

// Listening only: every step goes to her body unchanged and comes back unchanged; for a named visit a copy is kept.
const step = body.stepVisit.bind(body);
let log = null;
body.stepVisit = (sight, skins, opts) => {
  const r = step(sight, skins, opts);
  if (log !== null) log.push(JSON.parse(JSON.stringify({ on: sight.on, open: sight.open, door: sight.door, lamps: sight.lamps, n: sight.n, r })));
  return r;
};
const onStr = (on) => on.map((x, i) => (x ? String(i + 1) : '')).join('') || '-';
const yes = (o) => (o ? Object.keys(o).filter((k) => o[k] === 1).join('') || '-' : '?');

let checked = 0;
for (const row of rows) {
  if (row.visit !== checked + 1) throw new Error(`her saved record skips from visit ${checked} to ${row.visit}`);
  let entry = stream.next();
  while (entry.v < row.entry) entry = stream.next();
  if (entry.v !== row.entry) throw new Error(`entry ${entry.v} is not ${row.entry} at visit ${row.visit}`);
  log = ALL || want.has(row.visit) ? [] : null;
  const rec = oneVisit(body, { room: entry.room, things: entry.things, n: entry.n, door: entry.door });
  const same = rec.visit === row.visit && rec.room === row.room && rec.mark === row.mark && rec.touches === row.touches && rec.flips.join(',') === row.flips.join(',');
  if (!same) throw new Error(`NOT THE SAME at visit ${row.visit}: nothing is read from this run. A fault in this helper or in her replay, never a discovery.`);
  checked += 1;
  if (ALL) {
    const steps = log.map((e) => {
      if (e.r.act === 'touch') {
        const lamps = new Set(e.lamps.map((x) => x[0]));
        return ['t', e.r.why === 'surprise' ? 's' : 'c', e.r.sign, e.r.sign === e.door ? 'd' : lamps.has(e.r.sign) ? 'l' : e.r.sign <= e.n ? 's' : 'x', onStr(e.on)];
      }
      return ['f', onStr(e.on), e.r.complete ? 1 : 0, e.r.inside.ok ? 1 : 0, yes(e.r.inside.door), yes(e.r.inside.lamp), e.r.pick + 1];
    });
    allLines.push(JSON.stringify({ visit: row.visit, room: row.room, version: row.version, kind: row.kind, n: row.n, F: row.F, H: row.H, touches: row.touches, opened: row.opened, feeling: row.feeling, steps }));
    continue;
  }
  if (log !== null) {
    console.log(`== visit ${row.visit}: room ${row.room} v${row.version} ${row.kind}, ${row.n} switches, touches ${row.touches}, flips [${row.flips.join(', ')}], fewest ${row.F}, ${row.feeling}`);
    let k = 0;
    for (const e of log) {
      const lamps = new Set(e.lamps.map((x) => x[0]));
      if (e.r.act === 'touch') {
        const what = e.r.sign === e.door ? 'the door' : lamps.has(e.r.sign) ? 'a lamp' : e.r.sign <= e.n ? 'a switch' : 'a thing';
        console.log(`  touch (${e.r.why}): thing ${e.r.sign}, ${what}; read ${e.r.read}; at: on ${onStr(e.on)}, door ${e.open ? 'open' : 'shut'}`);
      } else {
        k += 1;
        const ins = e.r.inside;
        const copy = ins.ok ? (e.r.complete ? 'complete' : 'answers, NOT complete (a thing she sees is not held)') : `does NOT answer (${ins.reason})`;
        const sensed = e.r.complete ? '' : ' (she senses neither)';
        console.log(`  flip ${String(k).padStart(2)}: on ${onStr(e.on).padEnd(5)} her copy ${copy}; its door answer yes: ${yes(ins.door).padEnd(5)} its lamp answer yes: ${yes(ins.lamp).padEnd(5)}${sensed} scores [${e.r.scores.map((s) => Math.round(s * 10) / 10).join(', ')}] she flips ${e.r.pick + 1}`);
      }
    }
  }
  if (row.visit >= last) break;
}
if (ALL) { fs.mkdirSync(path.dirname(ALL), { recursive: true }); fs.writeFileSync(ALL, allLines.join('\n') + '\n'); }
console.log(`lived again from her birth to visit ${checked}, every mark the same; ${ALL ? 'written ' + ALL : 'nothing written'}`);
