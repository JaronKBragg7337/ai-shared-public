// usage: node d_cap.mjs <town|world2|ashgrove> <spots.json> <outdir> <scale>
// spots: [{name, eye:[x,y,z], yaw (deg, three.js convention: forward = -sin,-cos), tod?}]
import { createRequire } from 'module';
import fs from 'fs';
const { chromium } = createRequire('C:/Users/lilli/AI-Shared/tools/site-reel/package.json')('playwright-core');
const [world, spotsFile, out, scaleS] = process.argv.slice(2);
const spots = JSON.parse(fs.readFileSync(spotsFile)), scale = +scaleS;
const BASE = 'https://www.heartbeatobservatory.com';   // the local copy lacks some assets (town, world2 textures, ashgrove roofs)
const PPT = 3072 / (200 * Math.PI / 180) * 1.5 * scale;          // source pixels per tan unit
const HH = 27 * Math.PI / 180, TV = 1.60;
const W = Math.round(2 * Math.tan(HH) * PPT), H = Math.round(2 * TV * PPT);
const OFF = [-80, -40, 0, 40, 80];
const url = { town: '/engine/hub/?dev=1&preview=1&tod=' + (spots[0].tod ?? 0.3), world2: '/world2/?dev=1&tod=' + (spots[0].tod ?? 0.2), ashgrove: '/world3/' }[world];
let exe; 
const b = await chromium.launch({ channel: 'chrome', args: ['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist', '--headless=new'] });
try {
  const p = await b.newPage({ viewport: world === 'ashgrove' ? { width: W, height: H } : { width: 900, height: 600 }, deviceScaleFactor: 1 });
  p.on('pageerror', e => console.log('PAGEERR', e.message.slice(0, 200)));
  // no accounts, presence, chat or analytics from a capture run
  await p.route(/supabase\.co|_vercel|hb-editor|bubble\.js/, r => r.abort());
  if (world === 'ashgrove') await p.route('**/world3/town/render/main.js*', async r => {
    const res = await r.fetch(); let s = await res.text();
    s = s.replace(/T\.GL\.resize\(\);(\s+)const ex = Cam\.eye\[0\]/, 'T.GL.resize();\n  if (window.__mallCam) { const m = window.__mallCam; Cam.eye = m.eye.slice(); Cam.yaw = m.yaw; Cam.pitch = 0; }$1const ex = Cam.eye[0]')
         .replace('m4.persp(proj, 1.08,', 'm4.persp(proj, window.__mallCam ? window.__mallCam.fov : 1.08,');
    s = s.replace('function frame(ts) {', 'window.__mallDraw = (t, st) => draw(t, st);\nfunction frame(ts) {');
    if (!s.includes('__mallCam.fov') || !s.includes('m.eye.slice') || !s.includes('__mallDraw')) console.log('PATCH FAILED');
    await r.fulfill({ response: res, body: s });
  });
  let missing = 0; p.on('response', r => { if (r.status() === 404) { missing++; console.log('404', r.url().slice(0, 140)); } });
  await p.goto(BASE + url, { waitUntil: 'load', timeout: 40000 });
  if (world === 'world2') await p.waitForFunction(() => window.__w2Ready && window.W2, null, { timeout: 40000 });
  if (world === 'town') await p.waitForFunction(() => window.HB, null, { timeout: 40000 });
  if (world === 'ashgrove') await p.waitForFunction(() => window.TOWN && TOWN.Town && TOWN.Town.spawn && TOWN.GL && TOWN.GL.drawCalls > 5, null, { timeout: 45000 });
  await p.waitForTimeout(world === 'town' ? 6000 : 4000);
  if (world === 'ashgrove') console.log('spawn', await p.evaluate(() => JSON.stringify([TOWN.Town.spawn, TOWN.Town.roadsX, TOWN.Town.roadsZ, TOWN.World.buildings.map(b => [b.def.key, Math.round((b.bounds[0] + b.bounds[3]) / 2), Math.round((b.bounds[2] + b.bounds[5]) / 2)])])));
  for (const s of spots) {
    const faces = OFF.map(o => ({ eye: s.eye, yaw: (s.yaw - o) * Math.PI / 180, W, H, fov: 2 * Math.atan(TV), aspect: W / H }));
    const mid = faces[2];
    let datas;
    // every face is drawn inside ONE frame, so nothing (cars, people, clouds) moves between them
    if (world === 'ashgrove') {
      await p.evaluate(a => { window.__mallCam = a; if (TOWN.Q) TOWN.Q.detailDist = 220; }, mid);
      await p.waitForTimeout(4000);
      datas = await p.evaluate(faces => new Promise(res => requestAnimationFrame(ts => {
        const out = faces.map(f => { window.__mallCam = f; window.__mallDraw(ts, true); return document.querySelector('canvas').toDataURL('image/png'); });
        window.__mallCam = faces[2]; res(out);
      })), faces);
    } else {
      await p.evaluate(([a, world]) => {
        const g = world === 'town' ? window.HB : window.W2, c = g.camera, e = a.eye;
        c.fov = 140; c.aspect = 1.5; c.updateProjectionMatrix();                        // wide while settling: nothing around gets culled
        if (world === 'world2') window.__camOverride = [...e, e[0] - Math.sin(a.yaw), e[1], e[2] - Math.cos(a.yaw)];
      }, [mid, world]);
      await p.waitForTimeout(3500);
      datas = await p.evaluate(([faces, world]) => new Promise(res => requestAnimationFrame(() => {
        const g = world === 'town' ? window.HB : window.W2, { scene, camera, renderer } = g;
        const hidden = [];
        renderer.setPixelRatio(1); renderer.setSize(faces[0].W, faces[0].H, false);
        const out = faces.map(a => {
          camera.fov = a.fov * 180 / Math.PI; camera.aspect = a.aspect; camera.far = Math.max(camera.far, 500);
          camera.position.set(...a.eye); camera.rotation.order = 'YXZ'; camera.rotation.set(0, a.yaw, 0); camera.updateProjectionMatrix(); camera.updateMatrixWorld();
          scene.traverse(o => {
            if (o.material && o.material.uniforms && o.material.uniforms.sunDir) o.position.copy(camera.position);   // sky dome follows the eye
            if (o.isSprite && o.visible) { o.visible = false; hidden.push(o); }                                     // floating name tags
          });
          renderer.shadowMap.needsUpdate = true;
          renderer.render(scene, camera);
          return renderer.domElement.toDataURL('image/png');
        });
        hidden.forEach(o => o.visible = true); res(out);
      })), [faces, world]);
    }
    datas.forEach((d, i) => fs.writeFileSync(`${out}/${s.name}_${i}.png`, Buffer.from(d.split(',')[1], 'base64')));
    console.log('done', s.name, W, H, '404s', missing);
  }
} finally { await b.close(); }
