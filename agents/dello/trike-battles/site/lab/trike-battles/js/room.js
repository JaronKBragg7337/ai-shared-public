// One town with people in it: takes messages in, sends pictures of the moment out. The server uses it for everybody; the page uses the same one for practice.
import { DT, VERSION } from './rules.js'; import { Sim } from './sim.js'; import { welcome, snap } from './wire.js';
export class Room {
  constructor(town, plan, o = {}) { this.s = new Sim(town, plan, o); this.all = new Map(); this.every = o.every || 2; this.max = o.max || 12; this.n = 0; }
  get humans() { return this.all.size; }
  /** c = anything with send(text) and close(). returns what to do with its messages */
  enter(c) {
    let pl = null, n = 0, t0 = 0; return { got: x => { const s = this.s; if (s.t - t0 > 1) { t0 = s.t; n = 0; } if (++n > 90) return; let m; try { m = JSON.parse(x); } catch { return; } if (!m || typeof m !== 'object') return;
      if (m.t === 'hi' && !pl) { if (m.v !== VERSION) { c.send('{"t":"old"}'); return c.close(); } if (typeof m.id !== 'string' || !/^[\w-]{12,60}$/.test(m.id)) return c.close(); if (this.all.size >= this.max && !this.all.has(m.id)) { c.send('{"t":"full"}'); return c.close(); } const was = this.all.get(m.id); if (was && was.c !== c) { was.c.send('{"t":"twice"}'); was.c.close(); } pl = s.join(m.id, { crew: typeof m.crew === 'string' ? m.crew.slice(0, 5) : null, skin: Number.isInteger(m.skin) ? Math.min(7, Math.max(0, m.skin)) : undefined }); pl.seen = {}; pl.last = 0; pl.ack = 0; this.all.set(m.id, { c, pl }); c.send(JSON.stringify(welcome(s, pl))); return; }
      if (!pl) return; try { if (m.t === 'i' && Array.isArray(m.k)) s.input(pl.pid, m.k.slice(0, 12)); else if (m.t === 'do' && typeof m.a === 'string') s.act(pl.pid, m.a, m.x); else if (m.t === 'p') c.send(JSON.stringify({ t: 'p', x: +m.x || 0 })); } catch (e) { console.error('message', e); } }, left: () => { if (pl && this.all.get(pl.key)?.c === c) { this.all.delete(pl.key); this.s.leave(pl.pid); } } };
  }
  /** one step. Every second or third step everybody gets a picture */
  step() { const s = this.s; s.step(); if (++this.n % this.every) return; for (const { c, pl } of [...this.all.values()]) if (!(c.waiting > 200000)) c.send(JSON.stringify(snap(s, pl))); s.ev = []; }
  /** call often with the real time in seconds */
  run(now) { this.at ??= now; if (now - this.at > .5) this.at = now - .5; let k = 0; while (this.at + DT <= now && k++ < 20) { this.at += DT; this.step(); } }
}
