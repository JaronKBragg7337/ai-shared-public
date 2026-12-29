// what game.sh runs first inside the page: LK = camera round the person, SC = scenes
globalThis.LK = (yaw, h, d, up, fov = 42) => { game.lens = cam => { const f = game.folk.all.get(game.net.me); if (!f?.at) return; const e = f.P.o.matrixWorld.elements, a = Math.atan2(e[8], e[10]) + yaw, p = f.at; globalThis.TK && TK(f); cam.position.set(p.x + Math.sin(a) * d, p.y + h, p.z + Math.cos(a) * d); cam.fov = fov; cam.lookAt(p.x, p.y + up, p.z); const r = game.rigs.find(r => r.id === game.net.self.s.on); if (r) globalThis.OUTSIDE ? r.H.inside(null) : r.H.inside(cam.position.clone().applyMatrix4(r.home.matrix.clone().invert())); }; };
globalThis.SK = k => { T_.p().skin = k; T_.s().wv++; setTimeout(() => game.folk.drop(game.net.me), 350); };
globalThis.RS = () => { const p = T_.p(), t = T_.t(); globalThis.TK = null; if (t.driver === p.id) t.driver = 0; Object.assign(p, { on: p.home, mode: 'walk', way: [], climb: 0, v: 0, y: 5.2, x: 0, z: -1.5, a: 0, pack: { s: 0, p: 0, c: 0 }, mt: 0, hp: 100 }); t.v = 0; t.w = 0; t.safe = 1e9; T_.s().people.forEach(q => q.bot && (q.idle = 0)); return p; };
globalThis.SC = {
  drive() { const p = RS(); T_.t().driver = p.id; p.mode = 'drive'; },
  sleep() { const p = RS(); p.mode = 'wake'; p.mt = 999; globalThis.TK = f => { f.t = .2; }; },
  wake(ph) { const p = RS(); p.mode = 'wake'; p.mt = 999; globalThis.TK = f => { f.t = 1 + 1.6 * ph; }; },
  ladder(y = 4) { const p = RS(); Object.assign(p, { mode: 'way', climb: 1, x: 2.05, z: -4.65, y, way: [[2.05, -4.65, 0]], sp: 1, then: 'x' }); },
  roof() { const p = RS(); T_.lv({ thump: 1 }); Object.assign(p, { mode: 'roof', x: 0, z: -1.95, y: 8.3 }); },
  crate(d = .9) { RS(); const s = T_.s(), i = s.W.list.findIndex(b => b.box.some(o => o.k === 'crate')), b = s.W.list[i], o = b.box.find(o => o.k === 'crate'); T_.open(i); T_.foot(o.x + Math.sin(o.a) * d, o.z + Math.cos(o.a) * d); const p = T_.p(); setTimeout(() => { s.act(game.net.me, 'open'); globalThis.TK = () => { if (p.mode === 'open') p.mt = .2; }; }, 300); },
  door(d = .75) { RS(); const s = T_.s(), b = s.W.list.find(b => b.whole && b.shut), q = b.door; T_.foot(q.x + Math.sin(q.a) * d, q.z + Math.cos(q.a) * d); const p = T_.p(); setTimeout(() => { s.act(game.net.me, 'open'); globalThis.TK = () => { if (p.mode === 'open') p.mt = .2; }; }, 300); },
  street(n = 0) { RS(); T_.foot(6, 34); T_.p().pack = { s: n, p: 0, c: 0 }; }, go(k, on = 1) { dispatchEvent(new KeyboardEvent(on ? 'keydown' : 'keyup', { code: k, key: k })); },
  swing(ph) { this.street(0); globalThis.TK = f => { f.sw = .6 * ph; }; } };
for (const e of document.body.children) if (!e.querySelector('canvas') && e.tagName !== 'CANVAS') e.style.visibility = 'hidden'; 0
