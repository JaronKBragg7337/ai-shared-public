(() => {
  const T = window.T = {};
  T.K = { h: 'home', b: 'beds', w: 'water', f: 'farm', p: 'power', m: 'mine', l: 'lab', d: 'depot', r: 'bot', a: 'arm', g: 'guard', c: 'med' };
  // Build a save from a small description and switch the running game to it (no reload).
  // floors: rows written as seen on screen, "west|east", e.g. "bbh|fff"; "_" = dug but empty.
  T.seed = o => {
    counter = 0; const g = fresh(); g.layout = []; g.slots = [];
    const lvOf = (f, c) => typeof o.lv === 'function' ? o.lv(f, c) : (o.lv || 1);
    const add = (f, c, ch) => { g.layout.push([f, c]); g.slots.push(!ch || ch === '_' ? null : { k: T.K[ch], lv: lvOf(f, c) }); };
    o.floors.forEach((row, f) => { const [w, e] = row.split('|');
      add(f, -1, w[w.length - 1]); add(f, 1, e[0]);
      for (let i = w.length - 2, c = -2; i >= 0; i--, c--) add(f, c, w[i]);
      for (let i = 1; i < e.length; i++) add(f, i + 1, e[i]); });
    const perkList = ['Builder', 'Strong', 'Sharpshooter', 'Genius', 'Engineer', 'Grower', 'Medic', 'Scout'];
    g.people = []; const n = o.people || 3;
    for (let i = 0; i < n; i++) { const p = human(i, perkList[i % 8]); p.lv = 1 + (o.plv ? i % o.plv : 0); g.people.push(p); }
    for (let i = 0; i < (o.kids || 0); i++) g.people[n - 1 - i].kid = 900 + i * 9;
    (o.rifles || []).forEach(i => g.people[i] && g.people[i].items.push('rifle'));
    // jobs: prefer a room whose perk matches, at most `per` workers per room
    const per = o.per || 2, load = g.slots.map(() => 0); let idle = o.idle || 0;
    g.people.forEach((p, i) => { if (p.kid) return; if (i >= n - (o.kids || 0) - idle) return;
      let best = -1;
      g.slots.forEach((s, j) => { if (!s || load[j] >= per) return; const m = rooms[s.k].perk === p.perk ? 0 : 1, sc = m * 100 + load[j] * 10 + (j * 7 + i * 3) % 9; if (best < 0 || sc < best[0]) best = [sc, j]; });
      if (best !== -1) { p.job = best[1]; load[best[1]]++; } });
    g.bots = []; for (let i = 0; i < (o.bots || 0); i++) { const tg = (i * 5 + 1) % g.slots.length; g.bots.push({ id: 'b' + i, idx: i, target: g.slots[tg] ? tg : 0, prev: 0, progress: (i * .37 + .3) % 1, lv: 1 + (o.botlv || 0) }); }
    Object.assign(g.tech, o.tech || {}); g.towers = o.towers || 0; g.plans = o.plans || []; g.bag = o.bag || [];
    g.t = ((o.day || 1) - 1) * 345 + (o.frac ?? .12) * 345;
    g.wave = o.wave || 1; g.next = o.next ?? 236; g.door = 1e9; g.birth = o.birth ?? 1e9;
    g.quest = o.quest ?? 9; g.fights = o.fights || 0; g.wins = o.wins || 0; g.journeys = o.journeys || 0;
    if (o.rank) g.val.rank = o.rank; g.mute = true; g.serial = counter;
    G = g;
    if (o.merge !== false) for (let i = 0; i < G.slots.length; i++) if (G.slots[i] && !G.slots[i].joined && canJoin(i)) { const ids = [i, ...neighbors(i)].sort((a, b) => rx(a) - rx(b)); for (const j of ids) G.slots[j].joined = ids; }
    const lim = cap(); for (const k of keys) G.r[k] = Math.round(lim * (o.fill ?? .62)); Object.assign(G.r, o.r || {});
    G.raid = null; G.road = null; speed = 1; shots = []; debris = [];
    panel = null; $('modal').hidden = true; $('fx').replaceChildren(); $('toast').hidden = true;
    eco = economy(); centerView(); dirty = true; hud(); labels(); save();
    return G.slots.length + ' rooms, ' + G.people.length + '/' + beds() + ' people, day ' + day();
  };
  // camera: move cam/pan/zoom smoothly on the page clock (which the recorder steps frame by frame)
  T.cam = (to, dur) => { const t0 = T.now, from = { cam, pan, zoom }; const e = t => t < .5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2;
    T._cam = () => { const k = Math.min(1, (T.now - t0) / (dur * 1000)), q = e(k);
      const z = from.zoom * Math.pow((to.zoom ?? from.zoom) / from.zoom, q);
      if (z !== zoom) { zoom = z; size(true); skyDue = 0; makeSky(); }
      cam = from.cam + ((to.cam ?? from.cam) - from.cam) * q; pan = from.pan + ((to.pan ?? from.pan) - from.pan) * q; dirty = true;
      if (k >= 1) T._cam = null; }; };
  // text over the picture (big, readable with the sound off)
  T.cap = (html, o = {}) => { let el = document.getElementById('reel-cap');
    if (!el) { el = document.createElement('div'); el.id = 'reel-cap'; document.body.appendChild(el); }
    el.innerHTML = html ? '<span>' + html + '</span>' : ''; el.style.top = (o.y ?? 76) + '%'; el.dataset.t0 = T.now; el.className = o.cls || ''; if (o.over) el.dataset.over = 1; else delete el.dataset.over; };
  T.day = s => { let el = document.getElementById('reel-day');
    if (!el) { el = document.createElement('div'); el.id = 'reel-day'; document.body.appendChild(el); }
    el.textContent = s || ''; el.style.display = s ? '' : 'none'; el.dataset.t0 = T.now; };

  // --- v2 additions ---
  // cues on the video's own clock: T.zero is set at the first shot; T.at(seconds, fn) runs fn once at that video time
  T.cues = []; T.zero = null; T.at = (t, fn) => T.cues.push([t, fn]);
  // crop-in for the raid screen (the game locks its own zoom there): scales the game canvas only, HUD stays put
  T.crop = (s, x, y, dur) => { const t0 = T.now, cv = document.getElementById('world'), from = T._cs || 1; cv.style.transformOrigin = x + '% ' + y + '%';
    if (!dur) { T._cs = s; cv.style.transform = s === 1 ? '' : 'scale(' + s + ')'; T._crop = null; return; }
    T._crop = () => { const k = Math.min(1, (T.now - t0) / (dur * 1000)), q = k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2; T._cs = from + (s - from) * q; cv.style.transform = 'scale(' + T._cs + ')'; if (k >= 1) T._crop = null; }; };
  // staged opening (the game's own alien art, drawn on the surface): a bright beam under the patrol ship, aliens walking to the hatch
  const surf = surface; surface = function () { surf();
    if (!T.hook) return; const t = (T.now - T.hook) / 1000;
    const ux = Math.min(189, SW * .255) + Math.sin(tm * .13) * 13, uy = -cy * .325 + Math.sin(tm * .79) * 2;
    c.save(); c.globalAlpha = .34 + .16 * Math.sin(t * 22); poly('#ff9bf0', ux - 6, uy + 4, ux + 6, uy + 4, ux + 24, 0, ux - 24, 0); c.restore();
    glow(ux, -2, 30, '#ff7fe0aa');
    const walk = (x0, d) => { const x = Math.max(34 + d, x0 - t * 46); monster(x, -1 + (x > 34 + d ? Math.abs(Math.sin(t * 9 + x0)) * -1.5 : 0)); };
    walk(96, 0); walk(140, 17); walk(188, 34);
    const k = Math.min(1, t / 1.3); if (k < 1) monster(ux, uy + 16 + (-uy - 17) * k); else walk(ux - 0.0001 + 1.3 * 46, 52);
  };
  const st = document.createElement('style');
  st.textContent = `#mission,#view{display:none!important}
  #reel-cap{position:fixed;left:0;right:0;transform:translateY(-50%);z-index:50;text-align:center;pointer-events:none;padding:0 14px}
  #reel-cap span{display:inline-block;background:#12131fee;border:2px solid #ffbd4e;border-radius:14px;padding:9px 16px;color:#fff3bd;font:800 25px/1.15 system-ui,-apple-system,"Segoe UI",sans-serif;letter-spacing:.2px;box-shadow:0 6px 0 #0009;max-width:372px}
  #reel-cap.red span{border-color:#fc6854;color:#ffd9d2;background:#2a0f14f2}
  #reel-cap b{color:#ffbd4e}
  #reel-day{position:fixed;left:14px;top:27.5%;z-index:50;pointer-events:none;background:#ffbd4e;color:#191827;font:900 24px/1 "SFMono-Regular",Consolas,monospace;padding:7px 11px;border-radius:9px;box-shadow:0 4px 0 #0009}
  #reel-end{position:fixed;inset:0;z-index:60;display:grid;place-content:center;gap:14px;text-align:center;background:#0d0e18ec;color:#fff3bd;pointer-events:none;padding:0 20px}
  #reel-end h1{margin:0;font:900 50px/1 "SFMono-Regular",Consolas,monospace;letter-spacing:3px;color:#ffbd4e;text-shadow:0 5px 0 #000}
  #reel-end p{margin:0;font:800 25px/1.2 system-ui,sans-serif}
  #reel-end .u{font:700 16.5px/1.2 system-ui,sans-serif;color:#64efeb}
  #reel-end .v{font:900 27px/1.2 system-ui,sans-serif;color:#fff3bd;letter-spacing:.3px}
  #reel-cap.big span{font-size:31px;padding:11px 18px}
  #reel-end .m{font:600 14px/1.2 system-ui,sans-serif;color:#a9a6b8;margin-top:10px}`;
  document.head.appendChild(st);
  // Everything below runs on the game's own frame clock (the recorder steps it), just before the game draws.
  T.now = last;   // the game's own last frame time
  T.tick = () => {
    if (T._cam) T._cam(); if (T._crop) T._crop();
    if (T.zero != null) { const v = (T.now - T.zero) / 1000; for (let i = 0; i < T.cues.length; i++) if (T.cues[i][0] <= v) { const f = T.cues[i][1]; T.cues.splice(i--, 1); f(); } }
    { const r = G.raid; if (r && r.stage === 'fight' && T.onGateHit && r.gate < r.full) { const f = T.onGateHit; T.onGateHit = null; f(); } }
    const a = G.raid;
    if (a && a.stage === 'fight' && T.gateHold && a.gate < a.full * .6) a.gate = a.full * .6;   // keeps the breach on its cue
    if (a && a.stage === 'inside') { if (T.onInside) { const f = T.onInside; T.onInside = null; f(); }
      if (a.level >= depth() - 2) speed = Math.min(speed, .5); }                                   // never reach the result screen on camera
    for (const id of ['reel-cap', 'reel-day', 'reel-end']) { const el = document.getElementById(id); if (!el) continue; const k = Math.min(1, (T.now - (+el.dataset.t0 || 0)) / 220);
      el.style.opacity = (id !== 'reel-end' && panel && !el.dataset.over) ? 0 : k; if (id !== 'reel-end') el.style.scale = String(.86 + .14 * k); }
    for (const an of document.getAnimations()) { if (an.__t0 == null) { an.__t0 = T.now; an.pause(); } try { an.currentTime = T.now - an.__t0; } catch (e) { } }
  };
  const game = frame; frame = function (now) { T.now = now; T.tick(); game(now); };
  return 'ok';
})()
