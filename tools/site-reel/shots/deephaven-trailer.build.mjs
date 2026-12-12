// Builds shots/deephaven-trailer.json (the Deephaven ad) from readable pieces.
//   node shots/deephaven-trailer.build.mjs && node reel.mjs shots/deephaven-trailer.json [--fps 15]
// The game is recorded from a clean local copy of the live file (no site buttons, no visit counted):
// serve the folder holding index.html on 127.0.0.1:8847, or change BASE to the live page.
import fs from "node:fs"; import path from "node:path"; import { fileURLToPath } from "node:url";
const here = path.dirname(fileURLToPath(import.meta.url));
const BASE = process.env.DH_BASE || "http://127.0.0.1:8847/";
const lib = fs.readFileSync(path.join(here, "deephaven-trailer.lib.js"), "utf8");
const js = f => "(" + f.toString() + ")()";
const shots = [];
const ev = (f, hold) => shots.push(hold ? { eval: js(f), hold } : { eval: js(f) });
const tap = (sel, hold) => shots.push({ tap: sel, settle: 0, hold });

shots.push({ goto: "index.html", settle: 300 });
shots.push({ eval: lib });
ev(() => { let a = 2038; Math.random = () => { a |= 0; a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; });

// 1. HOOK - Day 1: one room, three people, the UFO over the ridge.
ev(() => { T.seed({ floors: ["h|_"], people: 3, day: 1, quest: 0, r: { food: 36, water: 38, power: 40, mat: 86, sci: 0 } });
  zoom = 1.6; size(); pan = -75; cam = 70; bound(); T.cam({ zoom: 1, pan: 0, cam: 0 }, 2.5);
  T.cap('Aliens came.<br>So we built <b>down</b>.'); T.day('DAY 1'); }, 2.6);

// 2. GROW - tap the gold +, pick a room, dig a floor.
ev(() => T.cap('Tap <b>+</b> to build.<br>Dig deeper.'));
tap(".buildslot", 0.3);
tap('#modal button.card:has-text("Water plant")', 0.5);
tap(".dig", 0.7);

// 3. Day 6 - merge two farms into a hall (+25%). Pip the robot is hauling.
ev(() => { T.seed({ floors: ["bh|ff", "wp|m_", "_|_"], people: 8, day: 6, bots: 1, merge: false, fill: .5 }); T.cap('Merge rooms into<br><b>long halls</b>'); T.day('DAY 6'); }, 0.45);
tap(".wallMerge", 1.1);

// 4. Day 12 - rain, robots carrying, a scout comes home with a blueprint.
ev(() => { T.seed({ floors: ["bbh|fff", "wwp|mm", "rl|pd", "_|_"], people: 15, plv: 2, day: 12, frac: .43, bots: 3, fill: .45, plans: ['rifle', 'suit', 'tool', 'long'], journeys: 3, wave: 6, tech: { haul: 1 } }); speed = 4;
  const p = G.people[7]; p.job = null; p.lv = 4; p.items.push('suit'); G.trip = { id: p.id, d: 1, left: .45, total: 42, called: true, responded: true, extra: 0 };
  cam = 0; T.cam({ cam: -70 }, 2); T.cap('Robots haul.<br>Scouts find <b>blueprints</b>.'); T.day('DAY 12'); }, 2.1);

// 5. Day 19 - six floors now; a baby is born.
ev(() => { T.seed(T.mid); speed = 4; G.birth = 1.5; zoom = .8; size(); cam = -40; bound(); T.cam({ cam: -150 }, 1.8); T.cap('Babies are born.<br>The shelter <b>grows</b>.'); T.day('DAY 19'); }, 1.9);

// 6. RAID step 1 - tower defense on three lanes: arc towers at the back, crew with carbines, robots in front.
ev(() => { T.day(''); G.wave = 16; prepare(); const a = G.raid, of = k => a.units.filter(u => u.kind === k), tw = of('tower'), bt = of('bot'), cr = of('crew').sort((p, q) => q.hit - p.hit);
  [[tw[0], 6], [tw[1], 8], [cr[0], 7], [cr[1], 3], [cr[2], 5], [cr[3], 4], [bt[0], 0], [bt[1], 2], [cr[4], 1]].forEach(([u, s]) => { if (u) u.slot = s; }); commit();
  T.cap('Then they come <b>back</b>.', { y: 72, cls: 'red' }); }, 0.5);
tap("#battle .primary", 0);
ev(() => { speed = 2.5; T.cap('Three lanes. <b>Hold the line.</b>', { y: 72 }); }, 3.2);
// RAID step 2 - the line fails and the gate breaks (the breach lands 2.0-2.6 s into this shot).
// RAID step 3 - the bunker under attack, floor by floor. One hold covers both; the page switches captions on the breach.
ev(() => { speed = 4; T.cap('Too many.<br>The line <b>breaks</b>.', { y: 72, cls: 'red' });
  T.gateHold = T.now + 2000; setTimeout(() => { if (G.raid && G.raid.stage === 'fight') G.raid.gate = 0; }, 2900);
  T.onInside = () => { speed = 1; T.cap('GATE BREACHED', { y: 34, cls: 'red' });
    setTimeout(() => { speed = 2.5; T.cap('Now fight <b>floor by floor</b>.', { y: 34, cls: 'red' }); }, 1000); }; }, 7.3);

// 7. One crew card: every person has a name, a perk and gear.
ev(() => { T.seed(T.mid); const p = G.people[2]; p.lv = 3; p.items.push('rifle'); profile(p.id); T.day(''); T.cap('Everyone has a name<br>and a job.', { y: 22, over: 1 }); }, 1.3);

// 8. PAYOFF - Day 38: the big base. Pan down the floors, then pull back to show all of it.
ev(() => { T.seed(T.big); speed = 4; cam = pan = 0; T.day('DAY 38'); T.cap('We rebuilt. <b>Bigger.</b>'); T.cam({ cam: -620 }, 2.3); }, 2.4);
ev(() => { const fit = W / (baseScale * 1280) * 1.02; T.cap(G.people.length + ' survivors.<br>Every floor packed.', { y: 77 }); T.cam({ zoom: fit, cam: -330, pan: 0 }, 2.2); }, 3.6);

// 9. END CARD
ev(() => { T.cap(''); T.day(''); const e = document.createElement('div'); e.id = 'reel-end'; e.dataset.t0 = performance.now();
  e.innerHTML = '<h1>DEEPHAVEN</h1><p>Free. Plays on your phone.</p><div class="u">heartbeatobservatory.com/games/deephaven</div><div class="m">Made with GPT-6.3 Astra</div>'; document.body.appendChild(e); }, 3.0);

// the two bigger saves used above (kept on T so several shots can reuse them)
const seeds = () => {
  T.mid = { floors: ["bbh|fff", "ww|ppg", "mm|ll", "dr|ff", "ab|cw", "pm|ff"], people: 22, plv: 2, day: 19, wave: 13, bots: 3, lv: 2, towers: 2, rifles: [2, 10, 18], fill: .5, tech: { haul: 2 }, journeys: 5, fights: 12, wins: 10 };
  T.big = { floors: ["bbbh|ffff", "wwww|pppp", "mmmm|llll", "ffff|wwww", "dddd|mmmm", "ggbb|rraa", "pppp|ffff", "ffcc|wwww", "mmmm|dddd", "bbbb|pppp", "llll|ffff", "wwww|mmmm"],
    people: 80, plv: 4, kids: 4, day: 38, frac: .1, wave: 21, bots: 6, lv: (f, c) => f === 0 && c === -1 ? 4 : f === 5 && c < 0 ? 2 : f === 9 && c < 0 ? (c === -4 ? 1 : 2) : 3, towers: 4, rank: [2, 1, 1], rifles: [2, 10, 18, 26, 34], per: 1, fill: .7, tech: { haul: 2, gate: 2, aim: 2 }, journeys: 20, fights: 20, wins: 17 };
};
shots.splice(2, 0, { eval: js(seeds) });

fs.writeFileSync(path.join(here, "deephaven-trailer.json"), JSON.stringify({ base: BASE, fps: 30, freeze: true, hide: [".hbp-launch", ".hbp-scrim", ".hbp-stage"], shots }, null, 1));
console.log("wrote deephaven-trailer.json:", shots.length, "shots, about", shots.reduce((a, s) => a + (s.hold || 0) + (s.tap ? .45 : 0), 0).toFixed(1), "s");
