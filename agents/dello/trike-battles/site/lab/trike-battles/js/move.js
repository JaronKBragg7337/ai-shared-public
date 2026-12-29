// How Trikes and people move and what they bump into. The server and the page run this same file, so what you do shows at once and still agrees with everybody else.
import { T, P, DECK, DT, TOWN_R, PROPS } from './rules.js';
export const clamp = (v, a, b) => v < a ? a : v > b ? b : v, wrap = a => Math.atan2(Math.sin(a), Math.cos(a)), sm = (a, b, x) => { x = clamp((x - a) / (b - a), 0, 1); return x * x * (3 - 2 * x); };
/** a place given in a Trike's own axes (x = its left, z = forward) -> the world, and back */
export const out = (t, x, z) => { const s = Math.sin(t.a), c = Math.cos(t.a); return [t.x + c * x + s * z, t.z - s * x + c * z]; };
export const into = (t, X, Z) => { const s = Math.sin(t.a), c = Math.cos(t.a), dx = X - t.x, dz = Z - t.z; return [c * dx - s * dz, s * dx + c * dz]; };
const G = 8;
export class Town {
  constructor(j, plan) {
    this.j = j; this.plan = plan; this.R = TOWN_R; const turn = s => ({ ...s, c: Math.cos(s.a || 0), s: Math.sin(s.a || 0), h: s.h ?? 3, y0: s.y0 || 0 });
    this.solids = j.solids.map(turn); this.b = {}; this.list = plan.buildings.map((b, i) => { const a = b.a * Math.PI / 180, f = j.fronts.find(q => q.id === b.id), F = f && turn({ ...f, k: 'box' }), d = f?.door || { x: b.x + Math.sin(a) * b.d / 2, z: b.z + Math.cos(a) * b.d / 2, a, w: 1.1 }; const o = this.b[b.id] = { ...b, i, a, foot: turn({ k: 'box', x: b.x, z: b.z, hw: b.w / 2, hd: b.d / 2, a, h: b.h + (b.roof === 'gable' ? 2 : .6) }), front: F, door: d, whole: true, shut: true, floor: j.floors?.find(q => q.b === b.id)?.y ?? .1, loot: j.loot.filter(l => l.b === b.id) }; return o; });
    this.props = j.props.filter(p => PROPS[p.k]).map((p, i) => ({ ...p, i, y: p.y || 0, live: true, hp: PROPS[p.k].hp, r: PROPS[p.k].r, h: PROPS[p.k].h })); this.trikeSolids = [...this.list.map(b => b.foot), ...this.solids.filter(s => !s.b && s.h > .9 && s.y0 < 4)]; this.footSolids = this.solids.filter(s => s.y0 < 1.6 && s.h > .35);
    this.gT = this.index(this.trikeSolids); this.gF = this.index(this.footSolids); this.gP = this.index(this.props.map(p => p));
  }
  index(L) { const m = new Map(); for (const s of L) { const r = s.r ?? Math.hypot(s.hw, s.hd); for (let a = Math.floor((s.x - r) / G); a <= Math.floor((s.x + r) / G); a++) for (let b = Math.floor((s.z - r) / G); b <= Math.floor((s.z + r) / G); b++) { const k = a * 4096 + b; (m.get(k) || m.set(k, []).get(k)).push(s); } } return m; }
  near(g, x, z, r) { const o = NEAR; o.clear(); for (let a = Math.floor((x - r) / G); a <= Math.floor((x + r) / G); a++) for (let b = Math.floor((z - r) / G); b <= Math.floor((z + r) / G); b++) { const L = g.get(a * 4096 + b); if (L) for (const s of L) o.add(s); } return o; }
  /** how far a round thing has to step back from one solid. Writes into H */
  one(s, x, z, r) {
    if (s.r !== undefined && s.k !== 'box') { const dx = x - s.x, dz = z - s.z, d = Math.hypot(dx, dz) || 1e-3, g = s.r + r - d; if (g <= 0) return 0; H[0] = dx / d * g; H[1] = dz / d * g; return g; }
    const dx = x - s.x, dz = z - s.z; if (Math.abs(dx) + Math.abs(dz) > (s.hw + s.hd + r) * 1.5) return 0; const lx = dx * s.c - dz * s.s, lz = dx * s.s + dz * s.c, qx = clamp(lx, -s.hw, s.hw), qz = clamp(lz, -s.hd, s.hd); let nx = lx - qx, nz = lz - qz, d = Math.hypot(nx, nz), g;
    if (d < 1e-4) { const a = s.hw - Math.abs(lx), b = s.hd - Math.abs(lz); if (a < b) { nx = Math.sign(lx) || 1; nz = 0; g = a + r; } else { nx = 0; nz = Math.sign(lz) || 1; g = b + r; } } else { g = r - d; if (g <= 0) return 0; nx /= d; nz /= d; } H[0] = (nx * s.c + nz * s.s) * g; H[1] = (-nx * s.s + nz * s.c) * g; return g;
  }
  push(L, x, z, r) { let ox = 0, oz = 0; for (const s of L) if (this.one(s, x + ox, z + oz, r)) { ox += H[0]; oz += H[1]; } return [ox, oz]; }
  /** people: walls, furniture, shut doors, whole fronts, boxes in the street */
  foot(x, z, r) {
    let [ox, oz] = this.push(this.near(this.gF, x, z, r + 1), x, z, r); for (const b of this.list) { const f = b.front; if (!f || !b.whole) continue; if (Math.abs(x - f.x) + Math.abs(z - f.z) > 14) continue; if (!b.shut) { const d = b.door, dx = x + ox - d.x, dz = z + oz - d.z, s = Math.sin(d.a), c = Math.cos(d.a), side = dx * c - dz * s, along = dx * s + dz * c; if (Math.abs(along) < 1.2 && Math.abs(side) < d.w / 2 + .25) { const lim = Math.max(0, d.w / 2 - r + .06); if (Math.abs(side) > lim) { const k = (Math.sign(side) * lim - side) * .5; ox += c * k; oz -= s * k; } continue; } } if (this.one(f, x + ox, z + oz, r)) { ox += H[0]; oz += H[1]; } }
    for (const p of this.near(this.gP, x, z, r + 2)) if (p.live && p.y < 1 && p.k !== 'pole') { const d = Math.hypot(x + ox - p.x, z + oz - p.z) || .01, g = p.r * .86 + r - d; if (g > 0) { ox += (x + ox - p.x) / d * g; oz += (z + oz - p.z) / d * g; } } return [ox, oz];
  }
  /** which building this place is inside, or null */
  inside(x, z, m = 0) { for (const b of this.list) { const f = b.foot, dx = x - f.x, dz = z - f.z; if (Math.abs(dx * f.c - dz * f.s) < f.hw + m && Math.abs(dx * f.s + dz * f.c) < f.hd + m) return b; } return null; }
  /** a straight line for shots: the first building, wall, box or the ground. {t, b, front, prop} */
  ray(ax, ay, az, dx, dy, dz, L, inB) {
    let best = null; const see = (t, o) => { if (t !== null && t >= 0 && t <= L && (!best || t < best.t)) best = { t, ...o }; }; if (dy < 0) see(-ay / dy, { ground: 1 }); const mx = ax + dx * L / 2, mz = az + dz * L / 2, R = L / 2 + 2;
    for (const s of this.near(this.gT, mx, mz, R)) see(s.r !== undefined && s.k !== 'box' ? cyl(ax, ay, az, dx, dy, dz, s.x, s.z, s.r, 0, s.h) : box(ax, ay, az, dx, dy, dz, s, s.y0, s.h), { solid: s });
    if (best?.solid) { const b = this.list.find(q => q.foot === best.solid); if (b) { if (inB === b) best = null; else { best.b = b; const f = b.front; if (f && b.whole) { const X = ax + dx * best.t, Z = az + dz * best.t, qx = X - f.x, qz = Z - f.z; if (Math.abs(qx * f.c - qz * f.s) < f.hw + .3 && ay + dy * best.t < f.h + .3 && Math.abs(qx * f.s + qz * f.c) < 1.6) best.front = b; } } } }
    for (const p of this.near(this.gP, mx, mz, R)) if (p.live) see(cyl(ax, ay, az, dx, dy, dz, p.x, p.z, p.r, p.y, p.y + p.h), { prop: p, solid: null, b: null, front: null, ground: 0 }); return best;
  }
}
const H = [0, 0], NEAR = new Set();
export function cyl(ax, ay, az, dx, dy, dz, x, z, r, y0, y1) { const ox = ax - x, oz = az - z, A = dx * dx + dz * dz, B = ox * dx + oz * dz, C = ox * ox + oz * oz - r * r, D = B * B - A * C; let t = null; if (C < 0 && ay > y0 && ay < y1) return 0; if (A > 1e-9 && D >= 0) { const q = (-B - Math.sqrt(D)) / A, y = ay + dy * q; if (q >= 0 && y >= y0 && y <= y1) t = q; } if (dy < 0 && ay > y1) { const q = (y1 - ay) / dy; if (Math.hypot(ox + dx * q, oz + dz * q) < r && (t === null || q < t)) t = q; } return t; }
export function box(ax, ay, az, dx, dy, dz, s, y0, y1) { const px = ax - s.x, pz = az - s.z, o = [px * s.c - pz * s.s, ay, px * s.s + pz * s.c], e = [dx * s.c - dz * s.s, dy, dx * s.s + dz * s.c], lo = [-s.hw, y0, -s.hd], hi = [s.hw, y1, s.hd]; let t0 = 0, t1 = 1e9; for (let i = 0; i < 3; i++) { if (Math.abs(e[i]) < 1e-9) { if (o[i] < lo[i] || o[i] > hi[i]) return null; continue; } let p = (lo[i] - o[i]) / e[i], q = (hi[i] - o[i]) / e[i]; if (p > q) [p, q] = [q, p]; t0 = Math.max(t0, p); t1 = Math.min(t1, q); if (t0 > t1) return null; } return t0; }
export function ball(ax, ay, az, dx, dy, dz, x, y, z, r) { const a = ax - x, b = ay - y, c = az - z, B = a * dx + b * dy + c * dz, C = a * a + b * b + c * c - r * r, D = B * B - C; if (D < 0) return null; const t = -B - Math.sqrt(D); return t >= 0 ? t : C < 0 ? 0 : null; }
/** a Trike hit by a line: body, head, house. {t, part: 'body' | 'head' | 'house'} */
export function hitTrike(t, ax, ay, az, dx, dy, dz, L) {
  const s = Math.sin(t.a), c = Math.cos(t.a), at = f => [t.x + s * f, t.z + c * f]; let best = null; const see = (q, part) => { if (q !== null && q <= L && (!best || q < best.t)) best = { t: q, part }; }; const y = t.down ? -1.3 : 0;
  for (const [f, r] of [[1.4, 1.75], [-1.2, 1.8], [-3.2, 1.3]]) { const p = at(f); see(cyl(ax, ay, az, dx, dy, dz, p[0], p[1], r, 0, 4.9 + y), 'body'); } const h = at(4.9); see(ball(ax, ay, az, dx, dy, dz, h[0], 3.5 + y, h[1], 1.65), 'head'); const m = at(-1.7); HB.x = m[0]; HB.z = m[1]; HB.c = c; HB.s = s; see(box(ax, ay, az, dx, dy, dz, HB, 5.0 + y, 8.3 + y), 'house'); return best;
}
const HB = { x: 0, z: 0, c: 1, s: 0, hw: 2.2, hd: 1.9 };
/** one step of a Trike. i = { x, z: which way (length 0 to 1), run, ram, face } */
export function trikeStep(t, i, W, others, dt = DT) {
  if (t.ramT > 0) t.ramT -= dt; if (t.ramG > 0) t.ramG -= dt; const free = !t.down; let mx = free ? i?.x || 0 : 0, mz = free ? i?.z || 0 : 0, mag = Math.min(1, Math.hypot(mx, mz)); if (mag < .05) mag = 0; const k = T.legs[t.lv.legs] * (t.lame ? .72 : 1), charging = t.ramT > 0;
  let e = 0, vt = 0, wt = 0; if (charging && free) { if (mag) e = clamp(wrap(Math.atan2(mx, mz) - t.a), -.6, .6); vt = T.charge * k; wt = clamp(e * 1.6, -.5, .5); } else if (mag) { e = wrap(Math.atan2(mx, mz) - t.a); const top = (i.run ? T.run : T.walk + (T.run - T.walk) * sm(.55, 1, mag) * .6) * k; vt = top * Math.min(1, mag * 1.05) * Math.pow(Math.max(0, Math.cos(e)), .8); wt = clamp(e * 2.4, -1, 1) * T.turn * (1 - .32 * sm(T.walk, T.run, t.v)); } else if (free && i && i.face !== undefined && i.face !== null) { const q = wrap(i.face - t.a); if (Math.abs(q) > .55) wt = clamp(q * 1.6, -1, 1) * T.turn * .85; }
  t.v += clamp(vt - t.v, -T.stop * dt, (charging ? 14 : T.acc) * dt); t.w += (wt - t.w) * (1 - Math.exp(-dt * 5)); if (Math.abs(t.w) < .002) t.w = 0; t.a = wrap(t.a + t.w * dt); const s = Math.sin(t.a), c = Math.cos(t.a); t.x += s * t.v * dt; t.z += c * t.v * dt;
  let hit = 0; t.touch = null; for (const [f, r] of T.bump) { const x = t.x + s * f, z = t.z + c * f; let ox = 0, oz = 0; for (const q of W.near(W.gT, x, z, r + 1)) if (W.one(q, x + ox, z + oz, r)) { ox += H[0]; oz += H[1]; if (f > 3) t.touch = q; } if (others) for (const q of others) if (q !== t && !q.gone) { const qs = Math.sin(q.a), qc = Math.cos(q.a); for (const [g, u] of T.bump) { const dx = x + ox - q.x - qs * g, dz = z + oz - q.z - qc * g, d = Math.hypot(dx, dz) || .01, k = r + u - d; if (k > 0) { ox += dx / d * k; oz += dz / d * k; if (f > 3) t.touch = q; } } } if (ox || oz) { const l = Math.hypot(ox, oz), k = Math.min(1, .6 / l); t.x += ox * k; t.z += oz * k; hit = Math.max(hit, -(ox * s + oz * c) / l); if (f > 3 || f < -1) t.a += clamp((ox * c - oz * s) * (f > 0 ? .08 : -.08), -.025, .025); } }
  t.knock = 0; if (hit > .3) { t.knock = t.v; t.v *= 1 - .85 * hit; if (charging && hit > .5) t.ramT = 0; } const d = Math.hypot(t.x, t.z); if (d > W.R) { t.x *= W.R / d; t.z *= W.R / d; } return t;
}
/** one step of a person on their feet, on the ground or on a deck. load = how full the pack is, 0 to 1 */
export function walkStep(p, i, W, load = 0, dt = DT) {
  let mx = i?.x || 0, mz = i?.z || 0, mag = Math.min(1, Math.hypot(mx, mz)); if (mag < .06) mag = 0; const top = (i?.run && !p.on ? P.run : P.walk) * (1 - P.slow * load) * mag; p.v += clamp(top - p.v, -22 * dt, 15 * dt);
  if (mag) { const to = Math.atan2(mx, mz); p.a = wrap(p.a + wrap(to - p.a) * (1 - Math.exp(-dt * 14))); p.mx = mx / Math.hypot(mx, mz); p.mz = mz / Math.hypot(mx, mz); } if (p.v < .02) { p.v = 0; return p; } p.x += (p.mx || 0) * p.v * dt; p.z += (p.mz || 0) * p.v * dt;
  if (p.on) { deck(p); return p; } const [ox, oz] = W.foot(p.x, p.z, P.r); if (ox || oz) { const l = Math.hypot(ox, oz), k = Math.min(1, .4 / l); p.x += ox * k; p.z += oz * k; } const d = Math.hypot(p.x, p.z), R = W.R + 4; if (d > R) { p.x *= R / d; p.z *= R / d; } return p;
}
/** stay on the deck: railings, house walls, furniture */
export function deck(p, r = .27) { const D = DECK; p.x = clamp(p.x, -D.x, D.x); p.z = clamp(p.z, D.z0, D.z1); for (let n = 0; n < 2; n++) for (const L of [D.walls, D.things]) for (const [x0, x1, z0, z1] of L) { const qx = clamp(p.x, x0, x1), qz = clamp(p.z, z0, z1), dx = p.x - qx, dz = p.z - qz, d = Math.hypot(dx, dz); if (d > r) continue; if (d < 1e-5) { const e = [p.x - x0, x1 - p.x, p.z - z0, z1 - p.z], m = Math.min(...e), k = e.indexOf(m); if (k === 0) p.x = x0 - r; else if (k === 1) p.x = x1 + r; else if (k === 2) p.z = z0 - r; else p.z = z1 + r; } else { p.x = qx + dx / d * r; p.z = qz + dz / d * r; } } p.x = clamp(p.x, -D.x, D.x); p.z = clamp(p.z, D.z0, D.z1); }
/** a way across the deck from where somebody stands to a spot, through the doors */
export function deckWay(x, z, tx, tz) { const w = [], S = z > -.26 ? 2 : z > -3.26 ? 1 : 0, E = tz > -.26 ? 2 : tz > -3.26 ? 1 : 0; let s = S; if (s < E) { if (s === 0) { w.push([0, -3.6], [0, -2.9]); s = 1; } if (s < E) w.push([0, -.7], [.0, -.02]); } else if (s > E) { if (s === 2) { w.push([0, -.05], [0, -.7]); s = 1; } if (s > E) w.push([0, -2.9], [0, -3.6]); } w.push([tx, tz]); return w; }
