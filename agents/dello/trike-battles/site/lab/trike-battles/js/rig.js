// One Trike on the screen: the robot with its house, ladders, weapons and flags. Trikes far away borrow a light one.
import * as THREE from 'three'; import { Mech } from '/lib/robots/1/mech.js'; import { Bot } from '/lib/robots/1/bot.js'; import { SCALE, T, DECK, COLORS } from './rules.js'; import { GROUPS } from './parts.js'; import { clamp, wrap, sm } from './move.js';
const V3 = THREE.Vector3, M4 = THREE.Matrix4, FLIP = new M4().makeRotationX(Math.PI / 2), near = (dt, k) => 1 - Math.exp(-dt * k), v = new V3(), v2 = new V3(), IDLE = {};
export class Rig {
  /** big = the sharp one for computers, far = the light one for Trikes down the street */
  static async make(A, big, far) { const base = '/lab/robo-dino-look/assets/dinos/', gltf = far ? { loadAsync: () => A.gltf.loadAsync('a/far/trike.glb?v=' + HBV) } : A.gltf, m = new Mech(await Bot.load('trike', gltf, base, big), A.scene); return new Rig(A, m, big, far); }
  constructor(A, m, big, far) {
    this.A = A; this.m = m; this.big = big; this.far = !!far; const b = m.b; b.root.scale.setScalar(SCALE); for (const q of b.list) { q.mid.multiplyScalar(SCALE); q.half.multiplyScalar(SCALE); } for (const g of ['carriage', 'cargo', 'saddle']) b.show(g, false); b.show('guns', true); b.show('lamps', true); b.sort(); this.id = 0; this.halo = b.halos;
    const inv = n => { const r = b.rest[n] || b.rest.hips; return new M4().makeTranslation(-r[0], -r[1], -r[2]).multiply(FLIP).multiply(new M4().makeScale(1 / SCALE, 1 / SCALE, 1 / SCALE)); }; this.inv = inv; this.tied = []; this.fix = { cabin: inv('cabin'), hips: inv('hips'), head: inv('head') };
    this.home = new THREE.Group(); this.home.matrixAutoUpdate = false; this.crad = new THREE.Group(); this.crad.matrixAutoUpdate = false; this.snout = new THREE.Group(); this.snout.matrixAutoUpdate = false; A.scene.add(this.home, this.crad, this.snout); this.H = A.house.dress(this); this.lad = 1; this.open = 0; this.lampA = 0; this.lampV = 0; this.smoke = Math.random();
    m.on.step = (m_, p, k) => A.on.step?.(this, p, k); b.onbreak = (g, G) => { for (const q of G.p) { q.old = 0; q.calm = 0; b.num(q, 0, .46); for (const o of q.m) { o.layers.disable(1); o.castShadow = o.userData.n !== 'decal'; } } }; b.onland = (q, p) => A.on.clank?.(p); this.show(false);
  }
  /** something bolted to one bone, given in the Trike's own axes at rest */
  tie(bone, o) { if (!this.m.b.bones[bone]) return false; let t = this.tied.find(q => q.b === bone); if (!t) { t = { b: bone, g: new THREE.Group(), f: this.inv(bone) }; t.g.matrixAutoUpdate = false; t.g.visible = this.on; this.A.scene.add(t.g); this.tied.push(t); } t.g.add(o); return true; }
  get parts() { return [this.m.b.root, this.home, this.crad, this.snout, ...this.tied.map(t => t.g)]; }
  show(on) { this.on = on; for (const t of this.tied) t.g.visible = on; this.m.b.root.visible = this.home.visible = this.crad.visible = this.snout.visible = on; this.m.b.halos.visible = on; if (!on) for (const q of this.m.b.loose) q.o.visible = false; }
  /** become somebody's Trike */
  take(e) { this.id = e.id; this.e = e; this.iv = -1; this.br = -1; this.hop = -1; this.show(true); const b = this.m.b; b.mend(); for (const q of b.list) { q.o.visible = true; for (const o of q.m) o.layers.enable(1); } this.m.full = null; this.m.down = false; this.m.upA = null; for (const n in this.m.F) this.m.F[n].w = 0; this.dress(true); }
  free() { this.id = 0; this.e = null; this.show(false); }
  dress(now) { const i = this.e.i; if (this.iv === i.v) return; this.iv = i.v; const b = this.m.b, l = i.lv; if (this.al !== l.armor) { this.al = l.armor; b.setLevel(null, l.armor).catch(() => { }); } this.H.wear(l, COLORS[i.color]); if (!this.far) this.H.shelf(i.plates, COLORS); }
  /** pieces that are gone. quiet = they were gone before we looked */
  broken(mask, quiet) { if (this.br === mask) return; const b = this.m.b, was = this.br < 0 ? 0 : this.br; this.br = mask; for (let g = 0; g < GROUPS.length; g++) { const on = mask >> g & 1, w = was >> g & 1; if (on && !w) { b.break(GROUPS[g]); if (quiet) for (const q of b.groups[GROUPS[g]].p) { q.o.visible = false; q.rest = 9; q.old = 99; } } if (!on && w) { for (const q of b.groups[GROUPS[g]].p) { q.o.visible = true; for (const o of q.m) o.layers.enable(1); } b.mend(GROUPS[g]); } } }
  /** a hit: the nearest plate gets a dent and a hot spot. at = in the Trike's own axes */
  dent(at, d) { const b = this.m.b; v.set(at[0], at[1], at[2]).applyMatrix4(new M4().makeRotationY(this.m.head).setPosition(this.m.pos)); let q = null, bd = 9; for (const p of b.list) { const g = b.groups[p.g]; if (!g.on || g.off) continue; const e = v2.copy(p.mid).divideScalar(SCALE).applyMatrix4(p.o.matrixWorld).distanceToSquared(v); if (e < bd) { bd = e; q = p; } } this.m.flinch = Math.min(1, this.m.flinch + .12 + d / 400); if (!q) return v; b.num(q, 0, Math.min(.82, b.num(q, 0) + d / 160)); b.num(q, 1, 1); const l = q.o.worldToLocal(v.clone()).applyMatrix4(q.bind); b.num(q, 4, l.x); b.num(q, 5, l.y); b.num(q, 6, l.z); return v; }
  mended(f) { const b = this.m.b; for (const q of b.list) { const w = b.num(q, 0); if (w > 0 && !b.groups[q.g].off) b.num(q, 0, Math.min(w, Math.max(0, (1 - f) * 1.3))); } }
  roar() { this.m.roar(); }
  /** where a cannon's tip is */
  tip(side) { const g = this.m.guns[side > 0 ? 0 : 1] || this.m.guns[0]; if (!g) return v.copy(this.m.pos).setY(5); g.k = 1; return this.m.muzzle(g, new V3()); }
  tick(dt, s, aim, fire, cam) {
    const m = this.m, b = m.b; this.dress(); if (this.hop !== s.hop) { const first = this.hop < 0; if (!first) this.A.on.gone?.(this); this.hop = s.hop; this.lad = 1; if (!first) { m.full = null; m.down = false; for (const n in m.F) m.F[n].w = 0; b.mend(); for (const q of b.list) { q.o.visible = true; for (const o of q.m) o.layers.enable(1); } this.br = 0; } } this.broken(s.broke, this.br < 0); if (s.hp > .98 && !s.down) this.mended(1);
    m.pos.set(s.x, 0, s.z); m.head = s.a; m.v = Math.max(0, s.v / SCALE); m.w = s.w; if (s.down && !m.down) { m.down = true; m.body('kneel', 1); } if (!s.down && m.down) { m.down = false; if (m.full) m.full.dir = -1; }
    m.pose(dt); IDLE.aim = s.down ? null : aim; IDLE.fire = fire && !s.hot; m.aim(dt, IDLE); m.place(); b.root.updateMatrixWorld(true); m.steps(); b.shine(); b.fall(dt); for (const q of b.loose) { q.old = (q.old || 0) + dt; if (q.rest > .5 && !q.calm) { q.calm = 1; for (const o of q.m) o.castShadow = false; } const L = this.big ? 26 : 13; if (q.old > L && q.o.visible) { const k = 1 - (q.old - L) / 1.2; if (k <= 0) q.o.visible = false; else q.o.scale.setScalar(SCALE * k); } }
    this.home.matrix.multiplyMatrices((b.bones.cabin || b.bones.hips).matrixWorld, this.fix.cabin); this.crad.matrix.multiplyMatrices(b.bones.hips.matrixWorld, this.fix.hips); this.snout.matrix.multiplyMatrices(b.bones.head.matrixWorld, this.fix.head);
    // the ladders roll up while it walks. The lamp swings with every turn
    this.lad += ((Math.abs(s.v) < 1.4 || s.down ? 1 : 0) - this.lad) * near(dt, 4); const force = -s.w * 1.4 - (s.v - (this.lv || 0)) * .5; this.lv = s.v; this.lampV += (-this.lampA * 22 - this.lampV * 1.1 + force * 3) * dt; this.lampA = clamp(this.lampA + this.lampV * dt, -.5, .5); this.H.tick(dt, this, s, aim, cam); for (const t of this.tied) { t.g.matrix.multiplyMatrices(b.bones[t.b].matrixWorld, t.f); t.g.updateMatrixWorld(true); } for (const g of [this.home, this.crad, this.snout]) g.updateMatrixWorld(true);
  }
  /** deck place -> world */
  world(x, y, z, o = new V3()) { return o.set(x, y, z).applyMatrix4(this.home.matrix); }
}
