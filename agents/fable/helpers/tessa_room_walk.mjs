// READ ONLY. Fable's helper for the nightly read of Tessa Tally; not part of her home and not one of her tasks.
//   node agents/fable/helpers/tessa_room_walk.mjs <visit> [<visit> ...]
// For each named visit it finds the room of that visit (from her birth backup's room stream, along her saved record: the
// same way her nightly replay finds it) and walks her own saved flips through that room with the Verifier's truth table.
// For every flip it prints: which switches were on, which switches had a door answer of yes (one flip opens the door),
// which had a lamp answer of yes (one flip changes a lamp), and the switch she flipped. No body is restored and nothing of
// hers is lived again here; it calls nothing (no network, no key) and writes nothing.
import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';

const SECOND = 'C:/Users/lilli/Projects/creature-observatory/second/';
const imp = (p) => import(pathToFileURL(SECOND + p).href);
const { LifeStream } = await imp('src/stream.mjs');
const { doorAt, openSet, fewest, bits } = await imp('body/witness/verifier.mjs');

const want = new Set(process.argv.slice(2).map(Number));
const data = 'C:/Users/lilli/Projects/creature-second-data';
const ex = path.join(data, 'exports');
const full = fs.readdirSync(ex).filter((d) => /^\d{8}-\d{6}-\d+$/.test(d) && fs.existsSync(path.join(ex, d, 'state.json'))).sort();
const her = JSON.parse(fs.readFileSync(path.join(ex, full[full.length - 1], 'state.json'), 'utf8'));
const stream = LifeStream.load(her.birth.stream);
let rows = [];
for (const f of fs.readdirSync(path.join(ex, 'record')).filter((f) => f.endsWith('.json')).sort()) rows = rows.concat(JSON.parse(fs.readFileSync(path.join(ex, 'record', f), 'utf8')).rows);
rows.sort((a, b) => a.visit - b.visit);
const last = Math.max(...want);
const on = (n, s) => { const o = []; for (let i = 1; i <= n; i++) if ((s >> (i - 1)) & 1) o.push(i); return o.join('') || '-'; };
for (const row of rows) {
  if (row.visit > last) break;
  let entry = stream.next();
  while (entry.v < row.entry) entry = stream.next();
  if (entry.v !== row.entry) throw new Error(`entry ${entry.v} is not ${row.entry} at visit ${row.visit}`);
  if (!want.has(row.visit)) continue;
  const room = { room: entry.room, things: entry.things, n: entry.n, door: entry.door };
  if (entry.room !== row.room) throw new Error(`room ${entry.room} is not ${row.room} at visit ${row.visit}`);
  const open = openSet(room), F = fewest(room);
  const lamps = entry.things.filter((t) => t.mark !== 0 && t.sign !== entry.door).length;
  console.log(`\n== visit ${row.visit}: room ${row.room} v${row.version} ${row.kind}, ${row.n} switches, ${entry.things.length} things (${lamps} lamps); ${open.length} of ${2 ** row.n} settings open the door; fewest ${F} (her record says ${row.F}); the settings with the fewest: ${open.filter((s) => on(row.n, s).replace('-', '').length === F).map((s) => on(row.n, s)).join(', ')}${open.length <= 8 ? '; every setting that opens it: ' + open.map((s) => on(row.n, s)).join(', ') : ''}`);
  let s = 0, prev = 0, noDoor = 0, followedLamp = 0, lampYesAny = 0, repeats = 0;
  const flippedYet = new Set();
  const seen = new Map();
  row.flips.forEach((f, k) => {
    const b = bits(room, s);
    const door = [], lamp = [];
    for (let i = 1; i <= row.n; i++) { if (b.door[i] === 1) door.push(i); if (b.lamp[i] === 1) lamp.push(i); }
    if (door.length === 0) noDoor += 1;
    if (lamp.length) lampYesAny += 1;
    if (lamp.includes(f)) followedLamp += 1;
    if (seen.has(s)) repeats += 1;
    seen.set(s, (seen.get(s) || 0) + 1);
    console.log(`  flip ${String(k + 1).padStart(2)}: on ${on(row.n, s).padEnd(5)} door answer yes: ${(door.join('') || '-').padEnd(5)} lamp answer yes: ${(lamp.join('') || '-').padEnd(5)} she flips ${f}${door.includes(f) ? ' (door yes)' : ''}${lamp.includes(f) ? ' (lamp yes)' : ''}${f === prev ? ' (the one she flipped last)' : ''}${flippedYet.has(f) ? '' : ' (not flipped yet)'}`);
    flippedYet.add(f); prev = f; s ^= 1 << (f - 1);
  });
  console.log(`  after her last flip: on ${on(row.n, s)}; door ${doorAt(room, s) === 1 ? 'open' : 'SHUT'}; flips with no door answer of yes at all: ${noDoor} of ${row.flips.length}; flips on a switch with a lamp answer of yes: ${followedLamp} (some lamp answer was yes at ${lampYesAny}); flips made at a setting she had already stood at: ${repeats}; different settings stood at: ${seen.size}`);
}
