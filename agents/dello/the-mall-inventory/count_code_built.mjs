// Counts triangles of code-built things by calling their own builders in Node (no renderer, nothing written to the games).
// Prints JSON. Read-only: imports the site's modules and builds geometry in memory.
import { registerHooks } from 'node:module';
import { pathToFileURL } from 'node:url';
const SITE = 'C:/Users/lilli/Projects/heartbeat-observatory/';
const COS = SITE + 'games/the-cosmos/';
const u = (p) => pathToFileURL(p).href;
import { existsSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
const CLONES = 'C:/Users/lilli/AI-Shared/projects/accumulation-sort/clones/';
registerHooks({ resolve(s, c, n) {
  if (s === 'three' || s === 'three/webgpu' || s === 'three/tsl' || s.startsWith('three/src/') || /^https:.*three\.module\.js/.test(s)) return { url: u(COS + 'lib/three.module.js'), shortCircuit: true };
  const ad = s.match(/^three\/(?:addons|examples\/jsm)\/(.+)$/);
  if (ad) { const base = 'C:/Users/lilli/Projects/netlify-unwrapped/tree/node_modules/three/examples/jsm/'; let p = base + ad[1]; if (!/\.js$/.test(p)) p += '.js'; if (!existsSync(p)) for (const d of ['geometries', 'utils', 'curves', 'environments', 'loaders']) if (existsSync(base + d + '/' + ad[1])) p = base + d + '/' + ad[1]; return { url: u(p), shortCircuit: true }; }
  if (/^\.\.?\//.test(s) && c.parentURL?.startsWith('file:') && !/\.(m?js|ts|json)(\?.*)?$/.test(s)) { const b = fileURLToPath(new URL(s, c.parentURL)); for (const e of ['.ts', '.js', '/index.ts']) if (existsSync(b + e)) return { url: pathToFileURL(b + e).href, shortCircuit: true }; }
  if (s === '@riftclash/shared') return { url: u(CLONES + 'rift-clash/shared/src/index.ts'), shortCircuit: true };
  if (/\.js$/.test(s) && c.parentURL?.endsWith('.ts')) { const b = fileURLToPath(new URL(s, c.parentURL)).replace(/\.js$/, '.ts'); if (existsSync(b)) return { url: u(b), shortCircuit: true }; }
  return n(s, c); },
  load(url, c, n) { const r = n(url, c); if (/\.(ts|js|mjs)$/.test(url.split('?')[0]) && r.source && url.includes('/clones/')) { const t = typeof r.source === 'string' ? r.source : Buffer.from(r.source).toString('utf8'); if (t.includes('import.meta.env')) r.source = t.replaceAll('import.meta.env', '({BASE_URL:"/",DEV:false,PROD:true})'); 
    // type-only imports in Rift Clash, and Rustfall's picture sheet (not loaded here): both only matter in a real browser
    if (url.includes('/rift-clash/')) r.source = String(r.source).replace(/import \{([^}]*)\} from ["'](\.\/types|@riftclash\/shared)["']/g, 'import type {$1} from "$2"');
    if (url.endsWith('rustfall/src/game/textures.ts')) r.source = String(r.source).replace(/throw new Error\(\s*`cardTexture[\s\S]*?\);/, 'return new THREE.CanvasTexture(document.createElement("canvas"));');
  } return r; } });
// a stand-in for the browser's canvas so texture painters run and return blank pictures
const ctx = () => new Proxy(function () {}, { get: (t, k) => k === 'measureText' ? () => ({ width: 10 }) : k === 'getImageData' || k === 'createImageData' ? (a, b2, w, h) => ({ data: new Uint8ClampedArray(4 * ((w || a) * (h || b2) || 4)), width: w || a, height: h || b2 }) : k === Symbol.toPrimitive ? () => '' : (k in t ? t[k] : (t[k] = typeof k === 'string' && /^create.*(Gradient|Pattern)$/.test(k) ? () => ({ addColorStop() {} }) : () => {})), set: (t, k, v) => { t[k] = v; return true; } });
const el = () => ({ width: 300, height: 150, style: {}, dataset: {}, getContext: () => ctx(), toDataURL: () => '', addEventListener() {}, appendChild() {}, setAttribute() {}, classList: { add() {}, remove() {}, toggle() {} } });
const stubDom = () => { globalThis.document = { createElement: el, createElementNS: el, addEventListener() {}, getElementById: () => el(), querySelector: () => el(), body: el(), head: el() }; globalThis.window ??= globalThis; globalThis.location ??= { search: '', href: 'http://localhost/', hostname: 'localhost', pathname: '/' }; globalThis.addEventListener ??= () => {}; globalThis.innerWidth = 390; globalThis.innerHeight = 844; globalThis.matchMedia = () => ({ matches: false, addEventListener() {} }); };
const THREE = await import('three');
const out = {};
const tris = (root) => { let t = 0, m = 0; root.updateMatrixWorld?.(true); const b = new THREE.Box3();
  root.traverse((o) => { if (!o.isMesh || !o.geometry?.attributes?.position) return; m++; const g = o.geometry; const n = (g.index ? g.index.count : g.attributes.position.count) / 3; t += n * (o.isInstancedMesh ? o.count : 1); });
  try { b.setFromObject(root); } catch {} const s = new THREE.Vector3(); b.getSize(s);
  return { tris: Math.round(t), meshes: m, size: [s.x, s.y, s.z].map((v) => +v.toFixed(2)) }; };
const run = async (id, fn) => { try { const r = await fn(); out[id] = r.isObject3D ? tris(r) : r; } catch (e) { out[id] = { error: String(e.message || e).slice(0, 160) }; } };
const S = COS + 'src/';
const { makeShipMaterials } = await import(u(S + 'ship/shipTextures.js'));
const { shipDef, shipTypes } = await import(u(S + 'ships/registry.js'));
const { visualsFor } = await import(u(S + 'ships/visuals.js'));
const { buildInterior } = await import(u(S + 'ship/shipInterior.js'));
const mats = makeShipMaterials({ tier: 'high' });
for (const t of shipTypes()) {
  const D = shipDef(t), V = visualsFor(t), L = D.layout;
  const Lx = V.custom ? { ...L, custom: V.custom } : L;
  await run('ship:' + t, () => { const ex = V.buildExterior(Lx, mats, { tier: 'high', def: D }); try { V.applyNeutralPose(ex); } catch {} const r = tris(ex.root); r.name = D.name; r.cls = D.class; return r; });
  await run('interior:' + t, () => tris(buildInterior(Lx, mats, { tier: 'high' }).root));
}
const imp = (p) => import(u(S + p));
await run('rover', async () => { const m = await imp('vehicles/survey/mesh.js'); const r = m.buildSurveyRover(mats, { tier: 'high' }); return r.isObject3D ? r : (r.root || r.group); });
await run('beacon', async () => { const r = (await imp('space/hardware.js')).buildSampleBeacon({}); return r.isObject3D ? r : (r.root || r.group); });
await run('cargo-module', async () => { const r = (await imp('space/hardware.js')).buildCargoModule({}); return r.isObject3D ? r : (r.root || r.group); });
await run('lane-gate', async () => { const r = (await imp('space/laneGate.js')).buildLaneGate({}); return r.isObject3D ? r : (r.root || r.group); });
await run('job-board', async () => { const r = (await imp('missions/boardProp.js')).buildBoard({ x: 0, z: 0, face: 'south', y: 0 }); return r.isObject3D ? r : (r.root || r.group); });
const art = await imp('opening/art.js');
await run('passenger-cabin', () => { const r = art.passengerCabin(mats); return r.isObject3D ? r : (r.root || r.group); });
await run('rescue-rover', () => { const r = art.rescueRover(mats); return r.isObject3D ? r : (r.root || r.group); });
await run('supply-crate', () => { const r = art.supplyCrate(mats); return r.isObject3D ? r : (r.root || r.group); });
stubDom();
const root = (r) => (r && r.isObject3D ? r : r && (r.root || r.group || r.object || r.mesh || r.g || r.model));
await run('job-board', async () => root((await imp('missions/boardProp.js')).buildBoard({ x: 0, z: 0, face: 'south', y: 0 })));
await run('lane-gate', async () => root((await imp('space/laneGate.js')).buildLaneGate({ id: 'x', gate: { id: 'x' }, lane: { id: 'x' } })));
// ---- Corner Cafe
try { const m = await import(u(SITE + 'games/corner-cafe/js/models.js'));
  const D = await import(u(SITE + 'games/corner-cafe/js/data.js')).catch(() => ({}));
  const eq = []; const walk = (o, d) => { if (!o || typeof o !== 'object' || d > 5) return; if (Array.isArray(o)) return o.forEach((x) => walk(x, d + 1)); for (const [k, v] of Object.entries(o)) if (v && typeof v === 'object') { if (typeof v.kind === 'string') eq.push([v.id || k, v]); walk(v, d + 1); } }; walk(D, 0);
  const seen = new Set(); for (const [id, t] of eq) if (!seen.has(id)) { seen.add(id); await run(`cafe:equip:${id}:${t.kind}`, () => root(m.buildEquip(id, t))); }
  for (const f of ['buildPantry', 'buildDumpster', 'buildExtinguisher', 'buildTray', 'buildCar']) await run('cafe:' + f, () => root(m[f]()));
  await run('cafe:sink', () => root(m.buildSink('sink'))); await run('cafe:dishwasher', () => root(m.buildSink('dishwasher')));
  for (const t of ['table_2', 'table_4', 'table_round', 'table_vip', 'round', 'vip']) await run('cafe:table:' + t, () => root(m.buildTable(t)));
  for (const t of ['small', 'big', 'press', 'bin_small', 'bin_big', 'bin_press']) await run('cafe:bin:' + t, () => root(m.buildBin(t)));
  for (const f of ['chicken', 'drip', 'burger', 'fries', 'pancakes', 'soup', 'pasta', 'muffin', 'cake', 'pizza', 'drip_coffee', 'tea', 'latte', 'shake', 'smoothie', 'coffee', 'milkshake']) await run('cafe:food:' + f, () => root(m.foodModel(f)));
} catch (e) { out['cafe'] = { error: String(e).slice(0, 200) }; }
// ---- TypeScript games (Jaron's repos)
const C = (p) => import(u(CLONES + p));
try { const m = await C('parkworks-tycoon/src/world/AssetFactory.ts'); const f = m.createAssetFactory({});
  for (const k of Object.getOwnPropertyNames(Object.getPrototypeOf(f)).filter((k) => /^create[A-Z]/.test(k) && !/Placeable|Landscape|Humanoid/.test(k))) await run('park:' + k, () => root(f[k]()));
  for (const k of ['buildRailwayLocomotive']) await run('park:' + k, () => root(f[k]()));
  await run('park:buildRailwayCarriage', () => root(f.buildRailwayCarriage(0)));
} catch (e) { out['park'] = { error: String(e).slice(0, 300) }; }
try { const m = await C('rift-clash/client/src/render/models.ts'); const d = await C('rift-clash/server/src/game/champions/data.ts');
  const list = Object.values(d).flatMap((v) => Array.isArray(v) ? v : (v && typeof v === 'object' ? Object.values(v) : [])).filter((x) => x && x.visual);
  for (const c of list) await run('rift:' + (c.id || c.name), () => root(m.buildChampionModel(c, 'order')));
  for (const t of ['tower', 'inhibitor', 'nexus']) await run('rift:structure:' + t, () => root(m.buildStructureModel(t, 'order')));
  for (const t of ['melee', 'caster', 'siege', 'cannon']) await run('rift:minion:' + t, () => root(m.buildMinionModel('order', t)));
  for (const t of ['dragon', 'baron', 'wolves', 'raptors', 'krugs', 'gromp', 'blue', 'red']) await run('rift:monster:' + t, () => root(m.buildMonsterModel(t)));
} catch (e) { out['rift'] = { error: String(e).slice(0, 300) }; }
const lib = () => { const c = {}; return new Proxy(c, { get: (t, k) => typeof k === 'string' ? (t[k] ??= new THREE.MeshStandardMaterial({ name: k })) : t[k] }); };
const V3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
try { const m = await C('robot-evolution-lab/src/character/MEC01.ts'); await run('robot:MEC01', () => new m.MEC01(lib(), 'high')); } catch (e) { out['mec'] = { error: String(e).slice(0, 200) }; }
try { const m = await C('atlas-field-unit/src/character/AtlasFieldUnit.ts'); await run('robot:Atlas', () => new m.AtlasFieldUnit(lib(), 'high')); } catch (e) { out['atlas'] = { error: String(e).slice(0, 200) }; }
try { const m = await C('Air-Vehicles-/src/jet.ts'); await run('jet', () => new m.JetRig().group); } catch (e) { out['jetx'] = { error: String(e).slice(0, 200) }; }
try { const m = await C('Pirate-World-Sea-Of-Fortune-/src/game/ship.ts'); const t = await C('Pirate-World-Sea-Of-Fortune-/src/types/game.ts').catch(() => ({})); await run('pirate:ship', () => new m.Ship({ hullColor: '#6b4423', sailColor: '#eee', color: '#6b4423', size: 1, length: 12, width: 4, cannons: 6, maxHealth: 100, speed: 10, name: 'x', type: 'sloop', scale: 1 }).mesh); } catch (e) { out['piratex'] = { error: String(e).slice(0, 200) }; }
try { const e = await C('rustfall/src/game/entities.ts'), f = await C('rustfall/src/game/figures.ts'), w = await C('rustfall/src/game/weapons.ts');
  await run('rust:worker-robot', () => root(new e.Robot(V3(), false, V3(), V3()))); await run('rust:hostile-robot', () => root(new e.Robot(V3(), true)));
  for (const k of ['StalkerBot', 'Shambler', 'RunnerShambler', 'SporeBoar', 'Boss', 'Buggy', 'Truck', 'Mech']) await run('rust:' + k, () => root(new e[k](V3())));
  for (const k of Object.keys(f.STYLES)) await run('rust:figure:' + k, () => new f.Humanoid(f.STYLES[k]).group);
  await run('rust:rifle', () => w.makeRifleProp()); await run('rust:shotgun', () => w.makeShotgunProp());
} catch (e) { out['rustx'] = { error: String(e).slice(0, 300) }; }
try { const a = 'MindGames/src/world/assemblies/'; const cfg = new Proxy({}, { get: (t, k) => k === 'palette' || k === 'colors' ? new Proxy({}, { get: () => 0x888888 }) : k === Symbol.toPrimitive ? () => 0x888888 : 0x888888 });
  const mats2 = new Proxy({}, { get: (t, k) => t[k] ??= Object.assign((...a) => new THREE.MeshStandardMaterial({ name: String(k) }), {}) });
  const matOf = new Proxy({}, { get: (t, k) => { if (t[k]) return t[k]; const m = new THREE.MeshStandardMaterial({ name: String(k) }); return t[k] = /^(paint|textured|glow|emissive|screen|pbr|create.*|get.*|make.*|clone.*|tinted|status)$/.test(String(k)) ? () => new THREE.MeshStandardMaterial() : m; } }); const libM = () => matOf;
  await run('mind:fabricator', async () => { const g = new THREE.Group(); new (await C(a + 'FabricatorAssembly.ts')).FabricatorAssembly(g, libM(), cfg); return g; });
  await run('mind:robot', async () => root((await C(a + 'AssemblerRobot.ts')).createAssemblerRobot(libM(), cfg)));
  await run('mind:micro', async () => root((await C(a + 'MicroFabricator.ts')).createMicroFabricator(libM(), cfg)));
  await run('mind:portal', async () => { const g = new THREE.Group(); new (await C(a + 'PortalTerminal.ts')).PortalTerminal(g, libM(), cfg, 'north'); return g; });
} catch (e) { out['mindx'] = { error: String(e).slice(0, 200) }; }
for (const [f, k] of [['vehicles', 'buildTruck'], ['vehicles', 'buildForklift'], ['vehicles', 'buildPallet'], ['arm', 'buildArm'], ['saw', 'buildSaw']]) await run('origin:' + k, async () => root((await C(`origin-works/src/geom/${f}.js`))[k]()));
try { const p = await C('SYL-Full-Game/src/render/props.js'); const r = () => 0.5; const args = { makeGabledBuilding: [r, 8, 4, 10, 0x888888, 0xcc4444], makeQuonsetHut: [r, 8, 14, 0x888888, 0xcc4444], makeBlockTower: [r, 8, 24, 0x888888, 0xcc4444], makeStorageTank: [r, 3, 6, 0x888888], makeLatticeMast: [r, 20, 0x888888, 0xff0000], makeDish: [r, 3, 0x888888], makeLandingPad: [0xcc4444], makeContainer: [r, 0x888888], makeSolarArray: [r], makeCanopy: [r, 6, 6, 0x888888], makeBanner: [r, 0xcc4444], makeAstronaut: [], makeRock: [r, 0x888888], makeTree: [r, 0x664422, 0x448844], makePine: [r, 0x664422, 0x448844], makeIceSpire: [r, 0xaaccff], makeCrystalCluster: [r, 0xaa66ff], makeVent: [r, 0x444444] };
  for (const [k, a] of Object.entries(args)) await run('syl:' + k, () => root(p[k](...a)));
} catch (e) { out['sylx'] = { error: String(e).slice(0, 200) }; }
console.log(JSON.stringify(out, null, 1));
process.exit(0);
