// Kingdom's public WALK coordinates are metres. Read back position after real touch
// input. Never set the camera, player, controls, animation time or collisions.
export const stops = [
  // label, expected landing region, path, initial yaw in radians, optional burst
  ['hall', 'hall', [[0,8]], 0, 'court'],
  ['treasury-stair', 'stair', [[-3.2,13.6],[-4.6,14],[-8.3,14]], 1.57],
  ['vault','vault',[[-11.6,14],[-14.5,15.2],[-18.9,15.2]],1.57],
  ['chancellor','chanc',[[-14.5,15.2],[-11.6,14],[-5,14],[-2.6,9],[-3.2,4.5],[-4.3,1.2],[-4.3,-2.2],[-3.6,-2.6],[-3.6,-4.6],[-3.45,-6.6]],-1.14],
  ['great-chamber','great',[[-3.6,-4.6],[-3.6,-2.6],[-5.15,-2.6],[-5.15,-5.6],[-5.15,-8.1],[-3.4,-8.1],[-2.6,-7.4]],-0.9],
  ['bedchamber','kings',[[0.6,-7.3],[1.2,-6],[3,-6],[3.4,-5.2]],-1.1],
  ['hall-doors','hall',[[3,-6],[1.2,-6],[-3.4,-8.1],[-5.15,-8.1],[-5.15,-3.4],[-4.3,-2.4],[-4.3,1],[-2.5,6.5],[-3,12],[-3,20],[0,24],[0,26.6]],0],
  ['courtyard','yard',[[0,33.2]],0],
  ['kitchen','kitchen',[[6.2,33.2],[9.3,33.2],[9.6,34.6]],-1.35,'cook'],
  ['pantry','pantry',[[9.45,34.9],[9.45,36.6],[9.3,37.4]],0],
  ['buttery','buttery',[[9.45,34.9],[12.1,34.9],[12.1,36.5],[12.25,38.2]],0],
  ['larder','larder',[[12.1,36.4],[12.1,34.9],[14.35,34.9],[14.35,36.5],[14.3,37]],0],
  ['chapel','chapel',[[14.35,34.9],[9.6,34.7],[9.2,33.2],[6.2,33.2],[0,32.3],[-6.2,32.3],[-9.6,32.3],[-13.2,32.3]],1.57],
  ['guest','guest',[[-9.6,32.3],[-6.2,32.3],[-6.2,38.4],[-9.4,38.4],[-10.2,38.9]],1.25],
  ['guard','guard',[[-9.4,38.4],[-6.2,38.4],[-4.45,39.6],[-4.45,42.6],[-4.6,44.3]],1.4],
  ['marshal','marshal',[[-4.6,46.15],[-8.8,46.15],[-9.1,45.9],[-8.95,44.5],[-8.9,43.1],[-7,43]],-1.9],
  ['cell','cell',[[-8.9,43.1],[-8.95,44.5],[-9.1,45.9],[-8.8,46.15],[-4.6,46.15],[-4.5,43.6],[-4.7,42.35],[-7.2,42.35],[-10.6,42.35],[-12,43],[-12,45.3],[-12,46.4]],3],
  ['gatehouse','gate',[[-12,43],[-10.6,42.35],[-4.7,42.35],[-4.45,41],[-4.45,39.6],[0,39.5],[0,43.5]],0],
  ['lane','lane',[[0,47.5],[0,51.5]],0],
  ['cottage','cot',[[-1.6,55.2],[-4.65,55.2]],1.57,'goodwife'],
  ['field-gate','lane',[[-1.2,55.2],[0,60],[0,65.2]],0],
  ['farmyard','fyard',[[0,71],[0,86],[-0.5,89],[-5.2,89.1]],0.5,'farmhand'],
  ['barn','barn',[[-13,88.85],[-13,86.8],[-13.6,85.2]],1.4],
  ['paddock','fyard',[[-13,86.8],[-13,88.9],[-12.3,93.5],[-10.7,97.3]],0.8,'horses'],
  ['sty','fyard',[[-8.6,97.2],[-7.6,95.4]],-1.57,'pigs'],
  ['plough','fallow',[[-8,92.8],[-1.4,92.7],[0,100],[-2.6,106.4],[-2.6,116.5]],1.4,'ploughman'],
  ['wheat','roam',[[0,108],[0,100],[14,96],[22,90]],-1.3],
  ['hedge-near','roam',[[22,74.4]],Math.PI],
  ['hedge-east','roam',[[150,74.4]],-2.32],
  ['brook-east','roam',[[150,309]],-0.8],
  ['brook-west','roam',[[-75,309]],0.8],
  ['hedge-west','roam',[[-75,74.4]],2.32],
  ['hedge-return','track',[[-24,74.4],[0,74.4]],Math.PI]
];

export async function readPose(page) {
  return page.evaluate(() => {
    const { K, cam, frames, gate } = window.KINGDOM;
    return { x: K.x, y: K.y, h: K.h, region: K.region, mode: K.mode,
      yaw: cam.yaw, pitch: cam.pitch, frames, gate: gate?.k,
      stick: document.querySelector('#stick')?.classList.contains('on') };
  });
}

// A centred third-person camera can hide the entire worker behind the king.
// Switch with the actual Settings controls, then restore the player's view.
export async function firstPerson(page, enabled) {
  if (await page.evaluate(() => window.KINGDOM.cam.first) === enabled) return;
  // The browser may suppress a tap immediately after lifting a moving thumb.
  // Retry only when the requested transition did not happen.
  await sleep(220);
  for (const [selector, next] of [['#menuBtn','#menu'],['[data-open="settings"]','#settings'],
    ['#setView',null],['#settings [data-close]','#menu'],['#menu [data-close]','#menu[hidden]']]) {
    for(let attempt=0;attempt<2;attempt++) {
      await page.locator(selector).first().tap({timeout:3500});
      const changed=next ? page.locator(next).waitFor({state:next.includes('[hidden]')?'attached':'visible',timeout:1600})
        : page.waitForFunction(expected => window.KINGDOM.cam.first === expected, enabled, {timeout:1600});
      if(await changed.then(()=>true,()=>false))break;
      if(attempt)throw new Error('Camera control failed after tapping '+selector);
    }
  }
}

export async function frameSubject(page, controls, name) {
  const target = await page.evaluate(subject => {
    const game = window.KINGDOM;
    const person = id => {
      const p = game.people?.figs?.[id]?.root?.position;
      return p && [p.x, -p.z];
    };
    const ox = game.WORK?.circles?.[0], man = person('ploughman');
    const animals = game.W?.farm?.animals || [];
    const at = id => animals.find(a => a.id === id)?.at;
    const mid = (a,b) => a && b && [(a[0]+b[0])/2,(a[1]+b[1])/2];
    return {cook:person('cook'), goodwife:person('goodwife'), court:person('clerk'),
      horses:mid(at('horse1'),at('horse2')), pigs:at('sow'), farmhand:[-6.1,91.1],
      ploughman:mid(ox,man)}[subject];
  }, name);
  if (!target) throw new Error('No subject to frame for '+name);
  const p=await controls.pose(), distance=Math.hypot(p.x-target[0],target[1]-p.y);
  const drop = name==='pigs' ? 1.27 : name==='farmhand' ? .78 : .65;
  await controls.look(Math.atan2(p.x-target[0],target[1]-p.y), -Math.atan2(drop,distance));
}

const tau = 2 * Math.PI;
const wrap = a => Math.atan2(Math.sin(a), Math.cos(a));
const sleep = ms => new Promise(resolve => setTimeout(resolve, ms));

export async function thumbControls(page, { onRegion = () => {}, checkTime = () => {} } = {}) {
  const session = await page.context().newCDPSession(page);
  const touch = (type, x, y) => session.send('Input.dispatchTouchEvent', {
    type, touchPoints: x == null ? [] : [{ x, y, id: 1, radiusX: 2, radiusY: 2, force: 0.8 }]
  });
  const release = () => touch('touchEnd');
  let lastRegion;
  async function pose() {
    const p = await readPose(page);
    if (p.region !== lastRegion) { lastRegion = p.region; onRegion(p); }
    if (![p.x, p.y, p.h, p.yaw, p.pitch].every(Number.isFinite)) throw new Error('Invalid position or camera');
    return p;
  }
  async function drag(dx,dy,ms) {
    const {width:w,height:h} = page.viewportSize();
    const x=w*.69-dx/2, y=h*.46-dy/2;
    const n=Math.max(2,Math.ceil(ms/32));
    await touch('touchStart',x,y);
    try {
      const t=Date.now();
      for(let i=1;i<=n;i++){
        await sleep(Math.max(0,t+ms*i/n-Date.now()));
        await touch('touchMove',x+dx*i/n,y+dy*i/n);
      }
    } finally { await release(); }
  }
  async function look(yaw,pitch=-0.1,secondsPerRad=.14) {
    const {width:w,height:h} = page.viewportSize();
    const scale=.0052*(w>=h ? 1 : 82/55);
    for(let i=0;i<12;i++){
      checkTime();
      const p=await pose();
      const da=wrap(yaw-p.yaw), db=pitch-p.pitch;
      if(Math.hypot(da,db)<.017)return p;
      const frac=Math.min(1,.42*w*scale/Math.abs(da||.0001),.53*h*scale/Math.abs(db||.0001));
      await drag(-da*frac/scale,-db*frac/scale,Math.max(45,1000*secondsPerRad*Math.hypot(da,db)*frac));
    }
    throw new Error('Look gesture failed to reach its angle');
  }
  async function turn(yaw,pitch,shot) {
    const start=await look(yaw,pitch);
    await sleep(350);
    let prev=start, total=0;
    for(let i=0;i<8;i++){
      await shot(i*45,prev);
      const cur=await look(start.yaw+(i+1)*tau/8,pitch,.88);
      const change=wrap(cur.yaw-prev.yaw);
      if(Math.abs(change-tau/8)>.055)throw new Error('Missing turn sector');
      total+=change;prev=cur;
    }
    if(Math.abs(total-tau)>.04)throw new Error('Incomplete turn');
    return total*180/Math.PI;
  }
  async function walk(x,y) {
    checkTime();
    const {width:w,height:h}=page.viewportSize();
    const ox=Math.round(w*.19), oy=Math.round(h*.69);
    let p=await pose(),best=Infinity, progress=Date.now();
    if(Math.hypot(x-p.x,y-p.y)<.10)return p;
    await touch('touchStart',ox,oy);
    try {
      p=await pose();
      if(!p.stick)throw new Error('Touch did not engage the on-screen stick');
      let prev;
      while(true){
        checkTime();
        const dx=x-p.x,dy=y-p.y,dist=Math.hypot(dx,dy);
        if(dist<.098)return p;
        if(dist<best-.035){best=dist;progress=Date.now();}
        if(Date.now()-progress>4000)throw new Error('Blocked heading to '+[x,y]+' from '+[p.x.toFixed(2),p.y.toFixed(2),p.region]);
        const c=Math.cos(p.yaw),s=Math.sin(p.yaw);
        const radius=dist>.45?54:dist>.22?38:23;
        const tx=ox+radius*(dx*c+dy*s)/dist,ty=oy-radius*(dy*c-dx*s)/dist;
        if(!prev||Math.hypot(tx-prev[0],ty-prev[1])>.7){
          await touch('touchMove',tx,ty);
          prev=[tx,ty];
        }
        await sleep(Math.min(110,Math.max(8,(dist-.28)*210)));
        p=await pose();
      }
    } finally { await release(); }
  }
  return { pose, walk, look, turn, close: () => session.detach() };
}
