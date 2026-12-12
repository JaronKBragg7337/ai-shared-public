// READ ONLY. Fable's helper for the nightly read of Tessa Tally; not part of her home and not one of her tasks.
//   node agents/fable/helpers/tessa_pages.mjs --room <room> [<room> ...]
//   node agents/fable/helpers/tessa_pages.mjs --all <out.jsonl>
// Lives her saved visits again in Node exactly as tessa_say.mjs does (her birth backup, her saved record, her pinned body;
// every mark checked) and sets the pages her inside copy of a room is built from beside the room's own pages.
// --room: for every visit of hers to the named rooms it prints each change the room went through (which thing's page, the
//   old page and the new one), which of her pages were out of date as she came in and at each flip (after her last
//   flip nothing is read); and at each flip four door answers: her own copy's (as her body gives it), the room's true one (the
//   Verifier's), and two what-ifs of MINE, not hers: her pages with only the door's page fresh, and her pages with only
//   the lamps' pages fresh. They say which out-of-date page made her copy wrong about the door.
// --all: one line for every visit of hers to a room she returns to or that was changed (not her first visits to new
//   rooms), with the same things for her first and her last flip. Keep that file out of every repository (the
//   tessa-trace folder is ignored by git).
// It changes nothing of hers: no file under second/ is touched, nothing is called (no network, no key), her saved files
// are opened for reading only. The body lived again here is a copy in this process. Her pages are read off that copy with
// three of her body's own inner readers (_order, _view, _copy), the same three her whatIf uses; they only read. Every
// visit's mark is checked against her record, so a step that came out differently would stop the run.
// Two checks of my own working-out run at every flip: over her pages it must give her body's own door answers, and over
// the room's pages it must give the Verifier's. Either one failing stops the run.
// Why it exists (Friday 12/11/2026): her misses in changed rooms come from an inside copy that is out of date. This says
// which page was out of date: the door's or a lamp's.
import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';

const SECOND = 'C:/Users/lilli/Projects/creature-observatory/second/';
const imp = (p) => import(pathToFileURL(SECOND + p).href);
const { restoreBody } = await imp('src/form.mjs');
const { LifeStream } = await imp('src/stream.mjs');
const { oneVisit } = await imp('src/world.mjs');
const { doorAt } = await imp('body/witness/verifier.mjs');

const mode = process.argv[2];
const ALL = mode === '--all' ? process.argv[3] : null;
const want = new Set(mode === '--room' ? process.argv.slice(3).map(Number).filter((x) => Number.isInteger(x) && x > 0) : []);
if (!ALL && want.size === 0) throw new Error('--room <room> [<room> ...]   or   --all <out.jsonl>');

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

const BORN = 1795832122755;                   // her birth, Friday 11/27/2026 9:15:22 PM; one room every 43.2 seconds
const when = (v) => new Date(BORN + v * 43200).toLocaleString('en-US', { timeZone: 'America/Indiana/Indianapolis', weekday: 'short', month: 'numeric', day: 'numeric', hour: 'numeric', minute: '2-digit' });
const copyThing = (t) => ({ sign: t.sign, mark: t.mark, wires: t.wires.map((w) => [w[0], w[1]]) });
const keyOf = (t) => t.mark + '|' + t.wires.map((w) => w[0] + ':' + w[1]).join(',');
const show = (t) => (t.wires.length === 0 ? 'a switch' : `on when ${t.wires.map((w) => `${w[1] >= 0 ? '+' : ''}${w[1]} x thing ${w[0]}`).join(' ')} reaches ${t.mark}`);
const onStr = (on) => on.map((x, i) => (x ? String(i + 1) : '')).join('') || '-';
const yes = (o) => Object.keys(o).filter((k) => o[k] === 1).join('') || '-';

// The pages her inside copy of a room is built from, read as her whatIf reads them: the page each holding cell holds.
const heldOf = (room) => {
  const held = new Map();
  for (const cell of body._order()) {
    const v = body._view(cell);
    if (v.hold !== null && v.hold.room === room && !held.has(v.hold.sign)) {
      const c = body._copy(cell, room, v.hold.sign);
      if (c !== null) held.set(c.sign, copyThing(c.thing));
    }
  }
  return held;
};
// The same working-out as her whatIf, over any set of pages: things in sign order; a switch is its setting; another thing
// is on when its wires' sum reaches its mark. Gives the switches whose one flip makes the door's value 1 ('-' for none),
// or null where a wire comes from a thing that is not in the set.
const doorIf = (pages, on, doorSign) => {
  const signs = [...pages.keys()].sort((a, b) => a - b);
  for (const s of signs) for (const [from] of pages.get(s).wires) if (!pages.has(from)) return null;
  const run = (flip) => {
    const values = {};
    for (const s of signs) {
      const t = pages.get(s);
      if (t.wires.length === 0) { const given = on[s - 1] ? 1 : 0; values[s] = s === flip ? 1 - given : given; continue; }
      let total = 0;
      for (const [from, w] of t.wires) total += w * (values[from] === 1 ? 1 : 0);
      values[s] = total >= t.mark ? 1 : 0;
    }
    return values;
  };
  let out = '';
  for (const s of signs) if (pages.get(s).wires.length === 0 && run(s)[doorSign] === 1) out += String(s);
  return out || '-';
};
const truthDoor = (real, on) => {             // the Verifier's: the switches whose one flip opens the real door
  let s = 0, out = '';
  on.forEach((x, i) => { if (x) s |= 1 << i; });
  for (let i = 1; i <= real.n; i++) if (doorAt(real, s ^ (1 << (i - 1))) === 1) out += String(i);
  return out || '-';
};
// Which of the room's things she holds an out-of-date page for (door: 0 or 1; lamps: how many), and how many she holds none for.
const stale = (held, truth, doorSign) => {
  let d = 0, l = 0, m = 0;
  const which = [];
  for (const [sign, t] of truth) {
    const h = held.get(sign);
    if (h === undefined) { m += 1; continue; }
    if (keyOf(h) !== keyOf(t)) { if (sign === doorSign) d = 1; else l += 1; which.push(sign); }
  }
  return { d, l, m, which };
};

// Listening only: every step goes to her body unchanged and comes back unchanged. Before a step of a followed visit the
// pages she holds for the room are read (reading only), so each flip is set beside the pages her copy was built from.
const step = body.stepVisit.bind(body);
let cur = null;
body.stepVisit = (sight, skins, opts) => {
  const before = cur === null ? null : heldOf(sight.room);
  const r = step(sight, skins, opts);
  if (cur !== null) {
    if (r.act === 'touch') cur.push({ act: 't', why: r.why, sign: r.sign, on: sight.on.slice(), before });
    else cur.push({ act: 'f', pick: r.pick + 1, on: sight.on.slice(), before, ok: r.inside.ok === true, complete: r.complete === true, own: r.inside.ok === true ? yes(r.inside.door) : '?' });
  }
  return r;
};

const seenTrue = new Map();                   // room -> { version, keys } as the room stood at HER last visit there
const verNote = new Map();                    // named rooms: room -> { version, things } at the last entry of the stream
const changeNotes = new Map();                // named rooms: the changes since her last visit there, in words
const take = () => {
  const e = stream.next();
  if (want.has(e.room)) {
    const was = verNote.get(e.room);
    if (was !== undefined && was.version !== e.version) {
      const notes = changeNotes.get(e.room) || [];
      for (const t of e.things) {
        const o = was.things.get(t.sign);
        if (o === undefined) notes.push(`v${e.version}: thing ${t.sign} is new`);
        else if (keyOf(o) !== keyOf(t)) notes.push(`v${e.version}: thing ${t.sign}, ${t.sign === e.door ? 'the door' : 'a lamp'}: was "${show(o)}", now "${show(t)}"`);
      }
      changeNotes.set(e.room, notes);
    }
    verNote.set(e.room, { version: e.version, things: new Map(e.things.map((t) => [t.sign, copyThing(t)])) });
  }
  return e;
};

const lines = [];
let checked = 0;
for (const row of rows) {
  if (row.visit !== checked + 1) throw new Error(`her saved record skips from visit ${checked} to ${row.visit}`);
  let entry = take();
  while (entry.v < row.entry) entry = take();
  if (entry.v !== row.entry) throw new Error(`entry ${entry.v} is not ${row.entry} at visit ${row.visit}`);
  const follow = ALL ? row.kind !== 'new' : want.has(row.room);
  cur = follow ? [] : null;
  const rec = oneVisit(body, { room: entry.room, things: entry.things, n: entry.n, door: entry.door });
  const steps = cur;
  cur = null;
  const same = rec.visit === row.visit && rec.room === row.room && rec.mark === row.mark && rec.touches === row.touches && rec.flips.join(',') === row.flips.join(',');
  if (!same) throw new Error(`NOT THE SAME at visit ${row.visit}: nothing is read from this run. A fault in this helper or in her replay, never a discovery.`);
  checked += 1;
  const truth = new Map(entry.things.map((t) => [t.sign, copyThing(t)]));
  if (follow) {
    const real = { things: entry.things, n: entry.n, door: entry.door }, door = entry.door;
    const at = (f) => {                       // one flip: her own answer, the true one, my two what-ifs, what was out of date
      const tru = truthDoor(real, f.on), mine = doorIf(f.before, f.on, door);
      if (f.ok && mine !== f.own) throw new Error(`my working-out over her pages (${mine}) is not her body's own answer (${f.own}) at visit ${row.visit}`);
      const all = doorIf(truth, f.on, door);
      if (all !== tru) throw new Error(`my working-out over the room's pages (${all}) is not the Verifier's (${tru}) at visit ${row.visit}`);
      const withDoor = new Map(f.before), withLamps = new Map(f.before);
      withDoor.set(door, truth.get(door));
      for (const [sign, t] of truth) if (sign !== door && t.wires.length > 0) withLamps.set(sign, t);
      return { own: f.own, tru, fd: doorIf(withDoor, f.on, door) ?? 'n/a', fl: doorIf(withLamps, f.on, door) ?? 'n/a', s: stale(f.before, truth, door), pick: f.pick };
    };
    const flips = steps.filter((x) => x.act === 'f').map(at);
    const came = stale(steps[0].before, truth, door);   // (after her last flip nothing is read, so that flip's pages are the ones she leaves with)
    const was = seenTrue.get(row.room);
    let cd = 0, cl = 0;
    if (was !== undefined) for (const [sign, t] of truth) if (was.keys.get(sign) !== keyOf(t)) { if (sign === door) cd = 1; else cl += 1; }
    if (ALL) {
      const pack = (x) => [x.own, x.tru, x.fd, x.fl, x.s.d, x.s.l, x.s.m, x.pick];
      lines.push(JSON.stringify({ visit: row.visit, room: row.room, version: row.version, kind: row.kind, n: row.n, F: row.F, opened: row.opened, k: flips.length, touches: row.touches,
        since: was === undefined ? null : [cd, cl, row.version - was.version], e: [came.d, came.l, came.m], f1: pack(flips[0]), fz: pack(flips[flips.length - 1]) }));
    } else {
      const name = (sign) => `thing ${sign}${sign === door ? ' (the door)' : truth.get(sign).wires.length === 0 ? ' (a switch)' : ' (a lamp)'}`;
      const list = (s) => (s.which.length === 0 ? 'none' : s.which.map(name).join(', ')) + (s.m > 0 ? `; holds no page for ${s.m}` : '');
      console.log(`\n== visit ${row.visit}, ${when(row.visit)}: room ${row.room} v${row.version} ${row.kind}, ${row.n} switches; touches ${row.touches}; flips [${row.flips.join(', ')}]; fewest ${row.F}; ${row.opened ? 'opened' : 'SHUT'}; ${row.feeling}`);
      for (const note of changeNotes.get(row.room) || []) console.log(`   changed since her last visit: ${note}`);
      changeNotes.delete(row.room);
      if (was === undefined) for (const [sign, t] of truth) if (t.wires.length > 0) console.log(`   the room: ${name(sign)}: ${show(t)}`);
      console.log(`   as she came in, out of date in her copy: ${list(came)}`);
      for (const sign of came.which) console.log(`      ${name(sign)}: hers "${show(steps[0].before.get(sign))}"; the room's "${show(truth.get(sign))}"`);
      let k = 0;
      for (const x of steps) {
        if (x.act === 't') { console.log(`   touch (${x.why}): ${name(x.sign)} at on ${onStr(x.on)}`); continue; }
        const f = flips[k];
        k += 1;
        console.log(`   flip ${String(k).padStart(2)}: on ${onStr(x.on).padEnd(5)} door answer yes: her copy ${f.own.padEnd(5)} true ${f.tru.padEnd(5)} | mine: door page fresh ${String(f.fd).padEnd(5)} lamp pages fresh ${String(f.fl).padEnd(5)} | out of date: ${list(f.s)} | she flips ${f.pick}`);
      }
    }
  }
  seenTrue.set(row.room, { version: row.version, keys: new Map(entry.things.map((t) => [t.sign, keyOf(t)])) });
}
if (ALL) { fs.mkdirSync(path.dirname(ALL), { recursive: true }); fs.writeFileSync(ALL, lines.join('\n') + '\n'); }
console.log(`\nlived again from her birth to visit ${checked}, every mark the same; my working-out agreed with her body and with the Verifier at every flip followed; ${ALL ? 'written ' + ALL : 'nothing written'}`);
