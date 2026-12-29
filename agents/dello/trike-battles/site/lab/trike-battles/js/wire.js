// What travels between the server and a page. Short lists of whole numbers, so it stays small on a phone.
import { T, P, UP, MODES, sum3 } from './rules.js';
const r = Math.round;
/** everything a page needs when it arrives */
export const welcome = (s, q) => ({ t: 'hi', me: q.pid, trike: q.trike, now: +s.t.toFixed(2), code: s.trike(q.trike)?.code });
/** who is who: names, colors, robots */
export const who = s => ({ T: s.trikes.map(t => [t.id, t.name, t.color, t.bot ? 1 : 0, UP.map(k => t.lv[k]), t.plates]), P: s.people.map(p => [p.id, p.home, p.skin, p.bot ? 1 : 0, p.bunk || 0]) });
export const packTrike = (t, now) => [t.id, r(t.x * 100), r(t.z * 100), r(t.a * 1000), r(t.v * 100), r(t.w * 1000), r(t.hp / T.hp[t.lv.armor] * 1000), t.broke, (now < t.safe ? 1 : 0) | (t.down ? 2 : 0) | (t.ramT > 0 ? 4 : 0) | (t.hot ? 8 : 0) | (t.lame ? 16 : 0), r(t.heat * 100), t.driver > 0 ? t.driver : 0, r(t.ay * 1000), r(t.ap * 1000), t.hop & 255];
export const readTrike = a => ({ id: a[0], x: a[1] / 100, z: a[2] / 100, a: a[3] / 1000, v: a[4] / 100, w: a[5] / 1000, hp: a[6] / 1000, broke: a[7], safe: !!(a[8] & 1), down: !!(a[8] & 2), ram: !!(a[8] & 4), hot: !!(a[8] & 8), lame: !!(a[8] & 16), heat: a[9] / 100, driver: a[10], ay: a[11] / 1000, ap: a[12] / 1000, hop: a[13] });
export const packPerson = p => [p.id, p.on, r(p.x * 100), r(p.y * 100), r(p.z * 100), r(p.a * 1000), r(p.v * 100), MODES.indexOf(p.mode), Math.ceil(sum3(p.pack) / P.pack * 3), r(p.hp), p.climb && p.mode === 'way' ? 1 : p.mode === 'open' && p.what?.k === 'door' ? 2 : 0, p.signT > 0 ? p.sign + 1 : 0];
export const readPerson = a => ({ id: a[0], on: a[1], x: a[2] / 100, y: a[3] / 100, z: a[4] / 100, a: a[5] / 1000, v: a[6] / 100, mode: MODES[a[7]], load: a[8], hp: a[9], climb: a[10] === 1, pry: a[10] === 2, sign: a[11] });
/** one player's picture of the moment. Things that seldom change go only when they changed */
export function snap(s, q) {
  const p = q.p, t = s.trike(q.trike), m = { t: 's', n: s.n, k: +s.t.toFixed(3), a: q.ack, T: s.trikes.map(o => packTrike(o, s.t)), P: s.people.map(packPerson), e: s.ev, o: q.own.length ? q.own : undefined }; q.own = [];
  // my own numbers, exact, so the page can check its guess
  m.m = { mode: p.mode, on: p.on, x: +p.x.toFixed(4), y: +p.y.toFixed(3), z: +p.z.toFixed(4), a: +p.a.toFixed(4), v: +p.v.toFixed(3), pack: [p.pack.s, p.pack.p, p.pack.c], do: p.mode === 'open' ? [p.what.k, +(p.mt / p.what.T).toFixed(3)] : 0, mt: p.mode === 'ko' || p.mode === 'wake' ? +p.mt.toFixed(1) : 0, hp: r(p.hp) };
  if (t) { m.m.t = { x: +t.x.toFixed(4), z: +t.z.toFixed(4), a: +t.a.toFixed(5), v: +t.v.toFixed(4), w: +t.w.toFixed(4), ramT: +t.ramT.toFixed(3), ramG: +t.ramG.toFixed(3), lob: +Math.max(0, t.lob - s.t).toFixed(2), chest: [t.chest.s, t.chest.p, t.chest.c], hp: r(t.hp), down: t.down ? +(t.down - s.t).toFixed(1) : 0, safe: +Math.max(0, t.safe - s.t).toFixed(1), wins: t.wins, haul: +(t.haul || 0).toFixed(2), heat: +t.heat.toFixed(3), hot: t.hot }; }
  const v = q.seen; if (v.w !== s.wv) { v.w = s.wv; m.w = who(s); } if (v.b !== s.bv) { v.b = s.bv; m.b = s.W.list.map(b => [b.whole ? 1 : 0, b.shut ? 1 : 0, b.box.reduce((a, c, i) => a | (c.full ? 1 << i : 0), 0)]); } if (v.p !== s.pv) { v.p = s.pv; m.p = s.W.props.map(o => o.live ? 1 : 0).join(''); } if (v.g !== s.gv) { v.g = s.gv; m.g = s.bags.map(g => [g.id, r(g.x * 100), r(g.z * 100), g.s, g.p, g.c, g.big ? 1 : 0]); }
  if (!(v.top > s.t)) { v.top = s.t + 2; m.top = s.trikes.map(o => [o.id, sum3(o.chest), o.wins, o.got]).sort((a, b) => b[1] + b[2] * 60 - a[1] - a[2] * 60).slice(0, 6); } return m;
}
