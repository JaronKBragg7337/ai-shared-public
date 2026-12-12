// Builds shots/deephaven-trailer-v2.json (the Deephaven ad, version 2) from readable pieces.
//   node shots/deephaven-trailer-v2.build.mjs && node reel.mjs shots/deephaven-trailer-v2.json [--fps 15]
// Serve a clean local copy of the game first (see NOTES.md in projects/games/deephaven-trailer).
// Every cut sits on the music's beat grid (bar = 3.75 s): breach at 15.0 s, big-base reveal at 18.75 s, end card at 26.25 s.
import fs from "node:fs"; import path from "node:path"; import { fileURLToPath } from "node:url";
const here = path.dirname(fileURLToPath(import.meta.url));
const BASE = process.env.DH_BASE || "http://127.0.0.1:8847/";
const lib = fs.readFileSync(path.join(here, "deephaven-trailer-v2.lib.js"), "utf8");
const js = f => "(" + f.toString() + ")()";
const shots = [], FPS = 30;
let F = 0;                                                        // frames used so far (at 30 fps)
const upto = t => { const k = Math.max(0, Math.round(t * FPS) - F); F += k; return k / FPS; };
const ev = (f, until) => { const hold = until ? upto(until) : 0; shots.push(hold ? { eval: js(f), hold } : { eval: js(f) }); };
const tap = (sel, until) => { F += Math.round(.45 * FPS); const hold = until ? upto(until) : 0; shots.push({ tap: sel, settle: 0, hold }); };

shots.push({ goto: "index.html", settle: 300 });
shots.push({ eval: lib });
ev(() => { let a = 2038; Math.random = () => { a |= 0; a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; });

// 1. HOOK 0-2.34 s - Day 1, close on the hatch: the ship's beam is on and aliens walk up to the door (staged with the game's own art).
ev(() => { T.seed({ floors: ["h|_"], people: 3, day: 1, quest: 0, r: { food: 36, water: 38, power: 40, mat: 86, sci: 0 } });
  T.zero = T.now; T.hook = T.now; zoom = 1.5; size(); pan = -34; cam = 14; T.cam({ zoom: 1.22, pan: -6, cam: 0 }, 2.3);
  T.cap('<b>Aliens</b> came.', { y: 69, cls: 'big red' }); T.day('DAY 1');
  T.at(1.25, () => T.cap('So we built <b>down</b>.', { y: 69, cls: 'big' })); }, 2.34);

// 2. GROW 2.34-4.69 s - tap the gold + (the room appears right away, no menu on screen), then dig a floor.
ev(() => { T.hook = 0; zoom = 1; size(); pan = cam = 0; dirty = true; T.cap('Tap <b>+</b> to build.<br>Dig deeper.'); });
tap(".buildslot");
ev(() => { closePanel(); construct(1, 'water'); }, 3.4);
tap(".dig", 4.69);

// 3. Day 6, 4.69-6.09 s - close on two farms; merge them into a hall (+25%).
ev(() => { T.seed({ floors: ["bh|ff", "wp|m_", "_|_"], people: 8, day: 6, bots: 1, merge: false, fill: .5 });
  zoom = 1.45; size(); pan = -168; cam = 6; bound(); dirty = true; T.cap('Merge rooms into<br><b>long halls</b>', { y: 70 }); T.day('DAY 6'); }, 4.95);
tap(".wallMerge");
ev(() => T.cap('Long halls make <b>+25%</b>', { y: 70, cls: 'big' }), 6.09);

// 4. Day 12, 6.09-7.69 s - rain, robots carrying, a scout comes home with a blueprint.
ev(() => { T.seed({ floors: ["bbh|fff", "wwp|mm", "rl|pd", "_|_"], people: 15, plv: 2, day: 12, frac: .43, bots: 3, fill: .45, plans: ['rifle', 'suit', 'tool', 'long'], journeys: 3, wave: 6, tech: { haul: 1 } }); speed = 4;
  const p = G.people[7]; p.job = null; p.lv = 4; p.items.push('suit'); G.trip = { id: p.id, d: 1, left: .3, total: 42, called: true, responded: true, extra: 0 };
  cam = 0; T.cam({ cam: -60 }, 1.5); T.cap('Robots haul.<br>Scouts find <b>blueprints</b>.'); T.day('DAY 12'); }, 7.69);

// 5. Day 19, 7.69-9.09 s - a baby is born. Only the top floors are shown, so the size of the last base stays a surprise.
ev(() => { T.seed(T.mid); speed = 4; G.birth = .8; cam = 0; T.cam({ cam: -34 }, 1.3); T.cap('Babies are born.<br>The shelter <b>grows</b>.'); T.day('DAY 19'); }, 9.09);

// 6. RAID step 1, 9.09-12.74 s - tower defense on three lanes: arc towers at the back, crew with carbines, robots in front.
ev(() => { T.day(''); G.wave = 16; prepare(); const a = G.raid, of = k => a.units.filter(u => u.kind === k), tw = of('tower'), bt = of('bot'), cr = of('crew').sort((p, q) => q.hit - p.hit);
  [[tw[0], 6], [tw[1], 8], [cr[0], 7], [cr[1], 3], [cr[2], 5], [cr[3], 4], [bt[0], 0], [bt[1], 2], [cr[4], 1]].forEach(([u, s]) => { if (u) u.slot = s; }); commit();
  T.cap('Then they come <b>back</b>.', { y: 73, cls: 'red' }); }, 9.49);
tap("#battle .primary");
ev(() => { speed = 3; T.cap('Three lanes. <b>Hold the line.</b>', { y: 13.5 }); T.crop(1.24, 50, 47, .7); }, 12.74);
// (Cue times inside a shot run about 0.3 s ahead of the video by this point, measured 12/11, so the cues below are written 0.3 s late.)
// RAID step 2, 12.74-15.0 s - the line fails. The red words wait until the gate bar really drops; the gate falls at 15.0 s (a bar line in the music).
// RAID step 3, 15.0-18.75 s - the bunker under attack, floor by floor, zoomed in on the ladder fight.
ev(() => { speed = 4; T.gateHold = 1;
  T.onGateHit = () => T.cap('The line <b>breaks</b>.', { y: 13.5, cls: 'red big' });
  T.at(14.0, () => { const a = G.raid; if (a && a.stage === 'fight' && a.gate >= a.full) a.gate -= 22; });
  T.at(15.27, () => { const a = G.raid; T.gateHold = 0; if (a && a.stage === 'fight') { a.gate = 0; raidStep(.05); } if (G.raid && G.raid.stage === 'inside' && T.onInside) { const f = T.onInside; T.onInside = null; f(); } });
  T.onInside = () => { T.crop(1, 50, 50, 0); zoom = 1.3; size(); pan = 0; speed = 1; T.cap('GATE BREACHED', { y: 63, cls: 'red big' }); };
  T.at(16.25, () => { speed = 2.5; T.cap('They are <b>inside</b>.', { y: 63, cls: 'red' }); });
  T.at(17.6, () => T.cap('Fight <b>floor by floor</b>.', { y: 63, cls: 'red' })); }, 18.75);

// 7. PAYOFF 18.75-26.25 s - Day 38, the big base. A slow look down the top floors, then pull all the way back and hold.
ev(() => { T.seed(T.big); speed = 1; cam = pan = 0; T.day('DAY 38'); T.cap('We rebuilt. <b>Bigger.</b>', { cls: 'big' }); T.cam({ cam: -300 }, 2.8);
  T.at(21.55, () => { const S2 = .335; T.cam({ zoom: S2 / baseScale, cam: 176 / S2 - H * .373 / S2, pan: 0 }, 2.0); });
  T.at(22.5, () => T.cap(G.people.length + ' survivors. ' + depth() + ' floors.<br><b>Every room yours.</b>', { y: 82 })); }, 26.25);

// 8. END CARD 26.25-29.4 s
ev(() => { T.cap(''); T.day(''); const e = document.createElement('div'); e.id = 'reel-end'; e.dataset.t0 = performance.now();
  e.innerHTML = '<h1>DEEPHAVEN</h1><div class="v">Build. Defend. Survive.</div><p>Free. Plays on your phone.</p><div class="u">heartbeatobservatory.com/games/deephaven</div><div class="m">Made with GPT-6.3 Astra</div>'; document.body.appendChild(e); }, 29.4);

// the two bigger saves used above (kept on T so several shots can reuse them)
const seeds = () => {
  T.mid = { floors: ["bbh|fff", "ww|ppg", "mm|ll", "dr|ff", "ab|cw", "pm|ff"], people: 22, plv: 2, day: 19, wave: 13, bots: 3, lv: 2, towers: 2, rifles: [2, 10, 18], fill: .5, tech: { haul: 2 }, journeys: 5, fights: 12, wins: 10 };
  T.big = { floors: ["bbbh|ffff", "wwww|pppp", "mmmm|llll", "ffff|wwww", "dddd|mmmm", "ggbb|rraa", "pppp|ffff", "ffcc|wwww", "mmmm|dddd", "bbbb|pppp", "llll|ffff", "wwww|mmmm", "ffff|pppp", "ddgg|wwww", "mmmm|ffff", "pppp|llll"],
    people: 80, plv: 4, kids: 4, day: 38, frac: .1, wave: 21, bots: 6, lv: (f, c) => f === 0 && c === -1 ? 4 : f === 5 && c < 0 ? 2 : f === 9 && c < 0 ? (c === -4 ? 1 : 2) : 3, towers: 4, rank: [2, 1, 1], rifles: [2, 10, 18, 26, 34], per: 1, fill: .7, tech: { haul: 2, gate: 2, aim: 2 }, journeys: 20, fights: 20, wins: 17 };
};
shots.splice(2, 0, { eval: js(seeds) });

fs.writeFileSync(path.join(here, "deephaven-trailer-v2.json"), JSON.stringify({ base: BASE, fps: FPS, freeze: true, hide: [".hbp-launch", ".hbp-scrim", ".hbp-stage"], shots }, null, 1));
console.log("wrote deephaven-trailer-v2.json:", shots.length, "shots,", (F / FPS).toFixed(2), "s");
