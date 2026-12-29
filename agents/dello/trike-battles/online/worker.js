// Trike Battles on Cloudflare: one Durable Object = one town. NOT DEPLOYED and not yet run: wrangler isn't installed here, and going online is Jaron's call.
// It is only the door. The game itself is the same js/room.js the local server and the practice town use.
import { DurableObject } from 'cloudflare:workers'; import { Room } from '../site/lab/trike-battles/js/room.js'; import town from '../site/lab/trike-battles/a/town/town.json'; import plan from '../site/lab/trike-battles/a/town/plan.json';
const HOME = 'https://heartbeatobservatory.com';
export default { async fetch(q, env) { const u = new URL(q.url); if (u.pathname !== '/town' || q.headers.get('Upgrade') !== 'websocket') return new Response('Trike Battles', { status: 404 }); if (q.headers.get('Origin') !== HOME) return new Response('no', { status: 403 }); const code = /^[A-Z]{5}$/.test(u.searchParams.get('room') || '') ? u.searchParams.get('room') : 'OPEN'; return env.TOWN.get(env.TOWN.idFromName(code)).fetch(q); } };
export class Town extends DurableObject {
  constructor(ctx, env) { super(ctx, env); ctx.blockConcurrencyWhile(async () => { this.saves = (await ctx.storage.get('saves')) || {}; }); }
  fetch() { this.room ??= new Room(town, plan, { trikes: 6, saves: this.saves }); const [a, b] = Object.values(new WebSocketPair()); b.accept(); const e = this.room.enter({ send: t => { try { b.send(t); } catch { } }, close: () => b.close(1000) }); b.addEventListener('message', m => typeof m.data === 'string' && e.got(m.data)); const bye = () => { e.left(); if (!this.room.humans) this.rest(); }; b.addEventListener('close', bye); b.addEventListener('error', bye); this.go(); return new Response(null, { status: 101, webSocket: a }); }
  go() { this.tick ??= setInterval(() => this.room.run(Date.now() / 1000), 16); this.keep ??= setInterval(() => this.ctx.storage.put('saves', this.room.s.saves), 20000); }
  /** nobody here: save and stop, so an empty town costs nothing */
  rest() { setTimeout(() => { if (this.room.humans) return; clearInterval(this.tick); clearInterval(this.keep); this.tick = this.keep = null; this.ctx.storage.put('saves', this.room.s.saves); }, 25000); }
}
