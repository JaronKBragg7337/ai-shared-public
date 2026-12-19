// Offline regression checks. No game requests, vision calls or team credentials.
import test from 'node:test';
import assert from 'node:assert/strict';
import { existsSync } from 'node:fs';
import { loadPlaywright, PROFILES } from '../lib/core.mjs';
import { stops, thumbControls, firstPerson } from '../lib/kingdom-walk.mjs';
import { mapBadges } from '../lib/kingdom.mjs';
import { frameDifference } from '../lib/kingdom-sheets.mjs';
import { visionNotes, visionReview } from '../lib/vision.mjs';

test('Route names are unique and every shot has a reachable target description', () => {
  const names = stops.map(([name])=>name);
  assert.equal(new Set(names).size, names.length);
  for(const name of ['hall','treasury-stair','vault','courtyard','gatehouse','lane','cottage',
    'farmyard','hedge-near','hedge-east','brook-east','brook-west','hedge-west','hedge-return']) {
    assert.ok(names.includes(name), name);
  }
  for(const [,region,points,yaw] of stops){
    assert.ok(region && Number.isFinite(yaw) && points.length);
    assert.ok(points.every(p=>p.length===2 && p.every(Number.isFinite)));
  }
});

test('Frame checks ignore alpha and minor noise, report changes and reject mismatched frames', () => {
  const a = [0,0,0,255, 1,0,0,255];
  assert.equal(frameDifference(a,[0,0,0,0, 10,0,0,255]).fraction,0);
  assert.equal(frameDifference(a,[132,0,0,255, 1,0,0,255]).fraction,.5);
  assert.throws(()=>frameDifference(a,[0,0,0,255]),RangeError);
});

test('No image budget leaves the review explicitly open', async () => {
  const result=await visionReview({capUsd:0,sessions:[{shots:[{motion:true}]}]});
  assert.equal(result.n,0);
  assert.match(visionNotes([],result).join(' '),/skipped/i);
});

test('Mobile gestures, view switching and map joins in a disconnected browser', async t => {
  const pw = loadPlaywright();
  const exe=existsSync(pw.chromium.executablePath())?pw.chromium.executablePath():PROFILES.desktop.exe;
  const browser=await pw.chromium.launch({headless:true,executablePath:exe});
  t.after(()=>browser.close());
  const page=await browser.newPage({viewport:{width:852,height:393},isMobile:true,hasTouch:true,offline:true});
  await page.setContent(`<meta name="viewport" content="width=device-width,initial-scale=1">
  <style>body{touch-action:none}button{min-width:60px;min-height:40px}</style>
  <button id="menuBtn" onclick="menu.hidden=false">Menu</button>
  <div id="menu" hidden><button data-open="settings" onclick="menu.hidden=true;settings.hidden=false">Settings</button>
    <button data-close onclick="menu.hidden=true">Resume</button></div>
  <div id="settings" hidden><button id="setView" onclick="KINGDOM.cam.first=!KINGDOM.cam.first">Camera</button>
    <button data-close onclick="settings.hidden=true;menu.hidden=false">Back</button></div>
  <div id="stick"></div><canvas id="mapCanvas" width="128" height="36"></canvas><span id="mapNames">1 One · 2 Two</span>
  <script>
  window.KINGDOM={K:{x:0,y:0,h:0,region:"hall"},cam:{first:false,yaw:3.08,pitch:0},frames:1};
  let prev;
  addEventListener('touchstart',e=>{
    prev=e.touches[0]; if(prev.clientX<300 && prev.clientY>150)stick.classList.add('on');
  });
  addEventListener('touchmove',e=>{
    const p=e.touches[0],c=KINGDOM.cam;
    if(stick.classList.contains('on'))KINGDOM.K.x=1;
    else { c.yaw-=(p.clientX-prev.clientX)*.0052; c.pitch-=(p.clientY-prev.clientY)*.0052; }
    prev=p;
  });
  addEventListener('touchend',()=>stick.classList.remove('on'));
  </script>`);
  const controls=await thumbControls(page);
  const seen=[];
  await controls.walk(1,0);
  assert.equal((await controls.pose()).stick,false);
  const degrees=await controls.turn(3.08,0,n=>seen.push(n));
  assert.ok(Math.abs(degrees-360)<1);
  assert.deepEqual(seen,[0,45,90,135,180,225,270,315]);
  await controls.close();
  for(const first of [true,false]){
    await firstPerson(page,first);
    assert.equal(await page.evaluate(()=>window.KINGDOM.cam.first),first);
  }
  for (const joined of [false,true]){
    await page.evaluate(close=>{
      const c=document.querySelector('canvas').getContext('2d');
      c.clearRect(0,0,128,36); c.fillStyle='#3a2c1c';
      for(const x of [18,close?25:60]){c.beginPath();c.arc(x,18,6.5,0,7);c.fill();}
    },joined);
    const r=await page.evaluate(mapBadges);
    assert.equal(r.detected,joined?1:2);
    assert.equal(!!r.joined.length,joined);
  }
});
