import sys,json; sys.path.insert(0,'build/shots_tmp')
from ed import ed
ed('play.js',[
(" M.extraPeople=(t,dt)=>{mode?.people?.(t,dt);};",""" // ---- the claw: drive it over a little Shift, drop, and bring it home. There is no luck in it, only aim.
 const PL_=['plush-shift-blue','plush-shift-pink','plush-shift-mint'],HEAP=[[.075,.07,1.012,.35,0],[-.085,.135,.955,-.5,1],[.225,.03,.955,.8,2],[.12,.225,.935,-.2,1],[-.015,-.10,.955,.15,2],[.22,-.17,.90,-.7,0]],ZT=1.625,TIP=1.226,cw=()=>M.all_.find(e=>e.id==='claw-machine');let heap=null,won=0;
 const heapUp=()=>{const e=cw();if(!e?.v){heap=null;return;}if(heap?.v===e.v)return;for(const id of PL_)if(!M.model(id).n)return;const G=new THREE.Group();heap={v:e.v,L:HEAP.map(([x,y,z,r,c])=>{const m=M.make(PL_[c]);m.g.position.set(x,z,-y);m.g.rotation.set(0,r,0);st.probes.at(e.x,e.y,e.z,m.ac.value);G.add(m.g);return{x,y,z,r,id:PL_[c],m,g:m.g,at:0};})};e.v.g.add(G);};
 function claw(){const e=cw();if(!e?.v)return;heapUp();const kid=n=>e.v.g.children.find(o=>o.name===n),ga=kid('gantry'),cl=kid('claw'),fi=[1,2,3].map(i=>kid('finger_'+i));if(!ga||!cl||!heap)return;
  const h=e.h+PI/2,C=Math.cos(h),S_=Math.sin(h),t={L:1,B:1,z:e.z,x:e.x,y:e.y,h,w(u,v){return[e.x+u*C-v*S_,e.y+u*S_+v*C];}};
  // the cable gets longer, the trolley on top stays on its rails
  const src=cl.geometry,g0=src.attributes.position,n0=g0.count,B0=new Float32Array(n0*3);for(let i=0;i<n0;i++)B0.set([g0.getX(i),g0.getY(i),g0.getZ(i)],i*3);const geo=src.clone();geo.setAttribute('position',new THREE.BufferAttribute(B0.slice(),3));cl.geometry=geo;cl.frustumCulled=false;
  const spot=new THREE.Mesh(new THREE.RingGeometry(.030,.042,32).rotateX(-PI/2),new THREE.MeshBasicMaterial({color:0xfff2b0,transparent:true,opacity:.85,depthWrite:false,depthTest:false}));spot.renderOrder=6;spot.layers.set(1);e.v.g.add(spot);
  const o={t,x:-.10,y:.02,d:0,f:.2,ph:'aim',u:0,held:null,vx:0},near=()=>{let b=null,bd=9;for(const q of heap.L){if(q.gone||q===o.held)continue;const d=Math.hypot(q.x-o.x,q.y-o.y);if(d<bd){bd=d;b=q;}}return[b,bd];},pile=(x,y)=>{const r=Math.hypot(x-.07,y-.06);return r<.12?1.02:r<.24?.965:.90;};
  const face=()=>{score.innerHTML='';score.classList.remove('two');score.append(el('b','',String(won)),el('span','',won===1?'friend won':'friends won'));};face();
  const to=(p)=>{o.ph=p;o.u=0;};const go=()=>{if(o.ph!=='aim')return;const[b,d]=near();o.D=TIP-(d<.09?b.z+.045:pile(o.x,o.y));to('down');M.sfx?.('click',.7);M.sfx?.('melt',.25);};
  const pose=()=>{const P=geo.attributes.position,A=P.array;for(let i=0;i<n0;i++)A[i*3+1]=B0[i*3+1]-o.d*sm(-.03,-.19,B0[i*3+1]);P.needsUpdate=true;ga.position.z=-o.y;cl.position.set(o.x,ZT,-o.y);fi.forEach((q,i)=>{const a=(-90+i*120)*D2;q.position.set(o.x+Math.cos(a)*.027,1.364-o.d,-(o.y+Math.sin(a)*.027));q.quaternion.setFromAxisAngle(V.set(Math.cos(a),0,-Math.sin(a)).cross(W.set(0,1,0)),o.f*.62);});const q=o.held;if(q){const k=Math.min(1,(o.hold=(o.hold||0)+.05));q.g.position.set(lerp(q.x,o.x,k),TIP-o.d-.055,-lerp(q.y,o.y,k));q.g.rotation.z=o.vx*.4;}
   const[b,d]=near();spot.visible=o.ph==='aim';spot.position.set(o.x,(d<.06?b.z+.10:pile(o.x,o.y)+.03),-o.y);spot.material.color.set(d<.036?0x7dffb0:0xfff2b0);};
  o.step=(dt,jx,jy)=>{if(mode!==o)return;o.u+=dt;if(o.ph==='aim'){const X0=o.x;o.x=clamp(o.x+jx*.24*dt,-.26,.26);o.y=clamp(o.y-jy*.24*dt,-.30,.28);o.vx=lerp(o.vx,(o.x-X0)/dt,.1);o.f=lerp(o.f,.25,.1);}
   else if(o.ph==='down'){o.f=lerp(o.f,1,1-Math.exp(-dt*8));if(o.u>.25)o.d=Math.min(o.D,o.d+dt*.30);if(o.d>=o.D)to('close');}
   else if(o.ph==='close'){const[b,d]=near();if(!o.held&&o.u>.3&&d<.056){o.held=b;o.miss=d;o.hold=0;M.sfx?.('take',.6);}o.f=lerp(o.f,o.held?.42:.02,1-Math.exp(-dt*9));if(o.u>.75)to('up');}
   else if(o.ph==='up'){o.d=Math.max(0,o.d-dt*.24);if(o.held&&o.miss>.040&&o.d<o.D*.45){const q=o.held;o.held=null;q.fall={z:q.g.position.y,v:0};M.sfx?.('pop',.4);M.hint('It slipped. Closer to the middle this time.');}if(o.d<=0){if(o.held)to('home');else{if(o.miss===undefined)M.hint('Only air. Put the ring on a little Shift, then drop.');o.miss=undefined;to('aim');M.hud();}}}
   else if(o.ph==='home'){const X0=o.x;o.x+=clamp(-.26-o.x,-.24*dt,.24*dt);o.y+=clamp(-.265-o.y,-.24*dt,.24*dt);o.vx=lerp(o.vx,(o.x-X0)/dt,.1);if(Math.hypot(o.x+.26,o.y+.265)<.004&&o.u>.5)to('open');}
   else if(o.ph==='open'){o.f=lerp(o.f,1,1-Math.exp(-dt*9));if(o.held&&o.u>.22){const q=o.held;o.held=null;q.fall={z:q.g.position.y,v:0,win:1};M.sfx?.('pocket',.6);}if(o.u>1.35&&o.win){const q=o.win,[a,b]=t.w(-.55,.215);won++;leave();M.sfx?.('goal',.8);M.grab(q.id,{x:a,y:b,z:.25+e.z});M.hint('You won '+I[q.id].name.replace(/^A /,'a ')+'. It is yours to keep.',6000);}}
   for(const q of heap.L)if(q.fall){const F=q.fall;F.v+=dt*(F.win?3.2:4.5);F.z-=F.v*dt;if(F.win){q.g.position.set(-.262,F.z,.265);if(F.z<.84){q.g.visible=false;q.gone=1;q.at=M.t;q.fall=null;o.win=q;}}else{q.g.position.set(lerp(q.g.position.x,q.x,.2),Math.max(q.z,F.z),lerp(q.g.position.z,-q.y,.2));if(F.z<=q.z){q.g.position.set(q.x,q.z,-q.y);q.g.rotation.set(0,q.r,0);q.fall=null;}}}
   pose();};
  o.view=()=>{const k=clamp((cam.aspect-.46)/.9,0,1),[x,y]=t.w(-lerp(1.34,1.10,k),0),[a,b]=t.w(.02,0);cam.position.set(x,e.z+1.46,-y);cam.lookAt(a,e.z+lerp(1.06,1.14,k),-b);const f=lerp(66,56,k);if(cam.fov!==f){cam.fov=f;cam.updateProjectionMatrix();}};
  o.down=o.move=o.up=()=>false;o.end=()=>{for(const q of heap?.L||[])if(q.g.visible){q.fall=null;q.g.position.set(q.x,q.z,-q.y);q.g.rotation.set(0,q.r,0);}o.held=null;o.x=-.10;o.y=.02;o.d=0;o.f=0;pose();spot.removeFromParent();cl.geometry=src;geo.dispose();};
  o.acts=()=>[['Drop the claw',go,1],['Walk away',leave,2,'soft']];o.go=go;play(o);const[mx,my]=t.w(-1.2,0);me.x=mx;me.y=my;me.h=h;M.hint(M.phone?'Left thumb moves the claw. Put the ring on a little Shift, then drop.':'W A S D moves the claw. Put the ring on a little Shift, then drop.',6500);}
 (M.own??=[]).push(it=>it.id==='claw-machine'?['Play the claw',claw]:null);
 M.extraPeople=(t,dt)=>{mode?.people?.(t,dt);};"""),
("view(c,dt){const t=m.t,","view(c,dt){if(m.view)return m.view(dt);const t=m.t,"),
(" M.__play={hockey,pool,"," M.__play={hockey,pool,claw,heap:()=>heap,"),
("  frame(dt){n++;","  frame(dt){n++;if(n%20===3&&me.z>3){const e=cw();if(e?.v&&e.d<14)heapUp();for(const q of heap?.L||[])if(q.gone&&M.t-q.at>45&&!mode){q.gone=0;q.g.visible=true;q.g.position.set(q.x,q.z,-q.y);q.g.rotation.set(0,q.r,0);}}"),
])
f='stock/rides.json'; L=json.load(open(f,encoding='utf8')); base=next(q for q in L if q['id']=='claw-machine')
for c,n in(('blue','sky blue'),('pink','pink'),('mint','mint green')):
    if any(q['id']=='plush-shift-'+c for q in L): continue
    q={k:v for k,v in base.items() if k!='play'}; q.update(id='plush-shift-'+c,name='A little plush Shift, '+n,what='A soft little Shift with stitched feet and a felt belly. It came out of the claw machine in The Arcade.',prize=True,kind='thing',big=False); q['from']='The claw machine in The Arcade'; q['from_url']='/mall/arcade/'; L.append(q)
json.dump(L,open(f,'w',encoding='utf8'),ensure_ascii=False,indent=1)
ed('build/stocking.py',[("pool=[i for i,q in IT.items() if q['shop']==sh and (","pool=[i for i,q in IT.items() if q['shop']==sh and not q.get('prize') and (")])
