import * as T from 'three'
import {HDRLoader} from 'three/examples/jsm/loaders/HDRLoader.js'
import {part,profile,band,box,group,bake,canvasTex,materials,makePrism} from './model.js'
import {makeCourt} from './court.js'
import {dir,clamp,reach,direction} from './public/rules.mjs'
const P=Math.PI,TAU=P*2
const v=(...a)=>new T.Vector3(...a)
export async function setup(c,loaded){
 const renderer=new T.WebGLRenderer({antialias:true,canvas:c,alpha:false,powerPreference:'high-performance'})
 renderer.outputColorSpace=T.SRGBColorSpace;renderer.toneMapping=T.ACESFilmicToneMapping;renderer.toneMappingExposure=1.07;
 renderer.shadowMap.enabled=true;renderer.shadowMap.type=T.PCFSoftShadowMap
 const scene=new T.Scene(), cam=new T.PerspectiveCamera(56,1,.035,180);
 scene.add(cam)
 const loader=new T.TextureLoader(),tex={};let num=0
 await Promise.all(['marble_01','metal_plate_02','smooth_concrete_floor'].flatMap(n=>{
  tex[n]={};return ['diff','nor_gl','rough'].map(async(k,j)=>{
   const t=await loader.loadAsync('./assets/'+n+'_'+k+'.webp');t.anisotropy=4
   if(!j)t.colorSpace=T.SRGBColorSpace;
   t.wrapS=t.wrapT=T.RepeatWrapping;tex[n][['map','normalMap','roughnessMap'][j]]=t;loaded(++num);
  })
 }).concat([new HDRLoader().loadAsync('./assets/sky.hdr').then(env=>{
  env.mapping=T.EquirectangularReflectionMapping;scene.environment=env
  scene.environmentIntensity=1.05;scene.backgroundIntensity=.79;scene.backgroundBlurriness=0
  scene.environmentRotation.y=2.99;loaded(++num)
 })]))
 const backdrop=await loader.loadAsync('./assets/lake.webp')
 backdrop.colorSpace=T.SRGBColorSpace
 const skyBall=new T.Mesh(new T.SphereGeometry(118,64,40),new T.MeshBasicMaterial({map:backdrop,side:T.BackSide,fog:false,toneMapped:false}))
 skyBall.scale.x=-1;skyBall.material.side=T.BackSide;skyBall.rotation.y=.13;scene.add(skyBall)
 scene.fog=new T.FogExp2(0xffd4ac,.013)
 const sun=new T.DirectionalLight(0xffdcab,3.25);sun.position.set(-10,9,-7);scene.add(sun);
 sun.castShadow=true;Object.assign(sun.shadow.camera,{left:-17,right:17,top:17,bottom:-17,near:.3,far:48});sun.shadow.mapSize.set(1536,1536);sun.shadow.normalBias=.017;sun.shadow.bias=-.00027;
 const sky=new T.HemisphereLight(0xc8eaff,0x98807c,.8);scene.add(sky)
 const mats=materials(tex),m=mats,court=makeCourt(scene,m),prism=makePrism(cam,m)
 const ball=group(scene,'B01'),orb=group(ball,'B01-body')
 let crystal=part(orb,new T.IcosahedronGeometry(.405,1),m.orange)
 let heart=part(orb,new T.IcosahedronGeometry(.393,2),m.amber)
 const shell=part(orb,new T.IcosahedronGeometry(.455,2),m.glass)
 for(let i=0;i<3;i++){
  let p=group(orb,'orbit');p.rotation.set(i*.96,i*1.05,0)
  band(p,m.gold,0,0,0,.438,.034)
  band(p,m.white,0,0,0,.474,.023)
  for(let j of [-1,1])band(p,m.gold,0,0,j*.047,.429,.019)
 }
 bake(orb)
 const sunglow=m.flare(ball,0xffaf32,2.32,0,0,0,.59)
 const bounce=new T.PointLight(0xff880e,6,4.1,2)
 bounce.position.y=-.31;ball.add(bounce)
 const bot=group(scene,'K01'),case0=group(bot,'K01-body')
 // A hovering opal keeper with an articulated aperture and enamel wings.
 profile(case0,m.ivory,[[.035,-.59],[.18,-.55],[.33,-.39],[.5,-.15],[.55,.08],[.49,.25],[.38,.39],[.22,.46],[0,.5]])
 profile(case0,m.ink,[[.02,-.32],[.36,-.26],[.39,.18],[.32,.31],[0,.36]],0,.06,.28,P/2)
 for(let [z,r,mat] of [[.56,.34,m.gold],[.59,.24,m.ink],[.62,.17,m.fire],[.63,.096,m.white]])band(case0,mat,0,.06,z,r,.036)
 let wings=[]
 for(let d of [-1,1]){
  let p=group(bot,d>0?'K01-left':'K01-right',d*.41,.14,0)
  for(let j=0;j<3;j++){
   let g=group(p,'feather',d*(.3-j*.035),-.2*j,.13*j)
   g.rotation.z=d*(.46-.2*j)
   profile(g,j===1?m.gold:m.orange,[[0,-.35],[.059,-.34],[.142,-.16],[.139,.12],[.065,.52],[0,.64]],0,0,0,0,0,-d*P/2,20)
   box(g,m.fire,d*.24,.082,.08,.36,.032,.049,.012)
  }
  wings.push(bake(p))
 }
 bake(case0)
 for(const o of [ball,bot])o.traverse(k=>k.castShadow=false)
 renderer.shadowMap.autoUpdate=false;renderer.shadowMap.needsUpdate=true
 const eyelight=m.flare(bot,0xff5827,1.22,0,.06,.73,.55)
 const dark=canvasTex(128,128,(c,w,h)=>{
  let g=c.createRadialGradient(64,64,0,64,64,64)
  g.addColorStop(0,'#101522df');g.addColorStop(.45,'#10152299');g.addColorStop(1,'#10152200')
  c.fillStyle=g;c.fillRect(0,0,w,h)
 })
 const blob=(size)=>part(scene,new T.PlaneGeometry(size,size),new T.MeshBasicMaterial({map:dark,transparent:true,depthWrite:false,opacity:.7}),0,.029,0,-P/2)
 let bs=blob(1.65),ks=blob(2.6)
 let tray=group(scene,'B01-glint')
 band(tray,m.amber,0,.037,0,.54,.014,-P/2)
 let tail=[],ripple=[];
 for(let i=0;i<10;i++){
  let p=m.flare(scene,0xff8428,.45,0,0,0,.42-i*.04);p.visible=false;tail.push(p)
 }
 const motes=new T.BufferGeometry(),particles=[]
 for(let i=0;i<146;i++)particles.push(7*Math.cos(i*51.2),.3+4*(.5+.5*Math.sin(i*15.93)),12*Math.sin(i*31.1))
 motes.setAttribute('position',new T.Float32BufferAttribute(particles,3))
 let pollen=new T.Points(motes,new T.PointsMaterial({color:0xffda99,size:.031,opacity:.69,transparent:true,depthWrite:false}));scene.add(pollen)
 const path=group(scene,'T01'),arrow=[]
 for(let j=0;j<8;j++){
  const mark=group(path,'mark'+j)
  for(let d of [-1,1]){
   const g=part(mark,new T.PlaneGeometry(.148,.038),m.cyan,d*.054,.034,0,-P/2)
   g.rotation.order='YXZ';g.rotation.y=-d*.71
  }
  arrow.push(mark)
 }
 const rails=new T.PointLight(0x39e4ff,0,3.25,2);scene.add(rails)
 const skySeed=canvasTex(32,32,c=>{let g=c.createRadialGradient(16,16,0,16,16,15);g.addColorStop(0,'#ffffea');g.addColorStop(1,'#fffcee00');c.fillStyle=g;c.fillRect(0,0,32,32)})
 pollen.material.map=skySeed;pollen.material.sizeAttenuation=false;pollen.material.size=4;pollen.material.needsUpdate=true
 let last=-1,worldQ=0,soft=false,debug='',real=new Map()
 const gray=new T.MeshStandardMaterial({color:0x969696,roughness:.78})
 const grid=new T.GridHelper(24,24,0xccffff,0x8cdde0);grid.position.y=.059;scene.add(grid);grid.visible=false
 const tags=[]
 for(let root of [scene.getObjectByName('A00'),scene.getObjectByName('G01'),scene.getObjectByName('G02'),scene.getObjectByName('R01'),scene.getObjectByName('R02'),bot,ball,prism.rig,...court.cloth.map(a=>a[0])]){
  let p=document.createElement('button');p.className='tag';p.onclick=()=>{p.classList.toggle('focus');document.querySelector('#tags').classList.toggle('solo',!!document.querySelector('.tag.focus'))}
  document.querySelector('#tags').appendChild(p);tags.push([root,p])
 }
 const setDebug=(kind)=>{
  debug=kind;grid.visible=kind==='grid';document.querySelector('#tags').hidden=!grid.visible
  scene.traverse(o=>{if(!o.isMesh||o===skyBall)return;if(!real.has(o))real.set(o,o.material);o.material=kind==='clay'?gray:real.get(o)})
  sky.intensity=kind==='flat'?2.8:.8;sun.intensity=kind==='flat'?0:3.25
  scene.environmentIntensity=kind==='flat'?.19:.87
 }
 const backing=Math.round(Math.min(1800,Math.max(innerWidth,innerHeight)*Math.min(1.65,devicePixelRatio)))
 const fixed=/AppleWebKit/i.test(navigator.userAgent)&&!/Chrome|Chromium/i.test(navigator.userAgent)
 if(fixed)renderer.setSize(backing,backing,false)
 function resize(q=worldQ){
  worldQ=q;const w=innerWidth,h=innerHeight;cam.aspect=w/h
  cam.fov=cam.aspect<1?Math.min(99,2*Math.atan(.53/cam.aspect)*180/P):57;cam.updateProjectionMatrix()
  let px=Math.min(devicePixelRatio,[1.65,1.25,1,.78][q]||1,Math.sqrt(1800000/(w*h)))
  if(fixed){
   px=Math.min(px,backing/Math.max(w,h))
   let rw=Math.round(w*px),rh=Math.round(h*px)
   c.style.width=c.style.height=backing/px+'px'
   renderer.setViewport(0,backing-rh,rw,rh);renderer.setScissor(0,backing-rh,rw,rh);renderer.setScissorTest(true)
  }else{renderer.setPixelRatio(px);renderer.setSize(w,h,false)}
  renderer.shadowMap.needsUpdate=true
  if(q>=2&&sun.shadow.mapSize.x>768){sun.shadow.mapSize.set(768,768);sun.shadow.map?.dispose();sun.shadow.map=null}
 }
 resize();window.addEventListener('resize',()=>{resize();requestAnimationFrame(()=>resize())})
 const point=v()
 function screen(o){
  o.getWorldPosition(point);point.project(cam)
  return [(point.x+1)*innerWidth/2,(1-point.y)*innerHeight/2,point.z]
 }
 function draw(s,i,t,mode,spin=0,lean=0,light=false){
  const active=mode==='live',opening=mode==='menu'||mode==='inspect',me=s.p[i],d=dir(i),them=s.p[1-i],b=s.b
  let x=b.x*d,z=b.z*d,own=me.x*d,enemy=them.x*d
  let q=mode==='inspect'&&light?1:me.charge,kick=me.pulse?clamp(1-(s.t-me.pulse)*4.9,0,1):0,port=cam.aspect<1
  let cx=own*(port?.51:.78)+x*(port?.40:.15),cz=me.z*d+(port?2.42:.82);
  if(opening){cx=port?-1.55:-2.55;cz=10.95}
  let pan=clamp((z+1)/9,0,1),osc=soft?0:Math.sin(t*1.8)
  cam.position.set(cx,1.87+osc*.012+(port?.32:0)+pan*.26,cz);skyBall.position.copy(cam.position)
  cam.lookAt(x*(.52+.43*pan)+(opening?(port?-.47:-2.6):0),.55+pan*.3,z*.69-1)
  let scale=Math.tan(cam.fov*P/360)/.543
  // View-relative instrument keeps its silhouette clear of the play surface and score.
  let r=prism.rig; r.scale.setScalar(scale*(port?.255:.54))
  r.position.set((port?.094:.329)*scale+(opening?(port?.013:.055):0),((port?-.174:-.226)+osc*.006)*scale,-.62+.057*kick)
  r.rotation.set(.216+(soft?0:kick*.14),.57+(soft?0:Math.sin(t*.75)*.013),-.35+.018*me.vx*d)
  if(mode==='inspect'){
    let fit=Math.min(1,cam.aspect/.98)
    r.scale.setScalar(.79*scale*fit)
    r.position.set(0,(port?.019:-.008)*scale,-.92)
    r.rotation.order='YXZ'
    r.rotation.set(-.18+lean,1.17+spin+(soft?0:Math.sin(t*.54)*.23),-.45)
    ball.visible=bot.visible=ks.visible=bs.visible=tray.visible=false
   }else{
    r.rotation.order='XYZ'
    ball.visible=bot.visible=ks.visible=bs.visible=tray.visible=true
   }
   prism.step(soft?0:t,q,kick)
   path.visible=active&&reach(s,i)&&me.cd<=0
   if(path.visible){
    const [vx,vz]=direction(s,i)
    path.position.set(x,0,z);path.rotation.y=Math.atan2(-vx*d,-vz*d)
    for(let j=0;j<arrow.length;j++){
     const along=.87+j*.42+(soft?0:(t*.7)%.42)
     arrow[j].position.z=-along
     arrow[j].visible=j<3+5*q&&Math.abs(x+vx*d*along)<5.36&&z+vz*d*along> -8.1
     arrow[j].scale.setScalar(1.3-.062*j)
    }
   }
   rails.position.set(cx+.34,.405,cz-2.4);rails.intensity=active&&worldQ<3?1.1*q+kick*3.45:0
   sunglow.material.opacity=.57+.09*Math.sin(t*3.6)
   eyelight.material.opacity=.39+them.charge*.55
  let yy=.83+Math.sin(t*3.42)*.044+(opening?.09:0)
  ball.position.set(x,yy,z);ball.scale.setScalar(opening?1.24:1)
  orb.rotation.set(-z*.8+t*.36,x*.78+t*.44,t*.32)
  tray.position.set(x,0,z);bs.position.set(x,.024,z)
  bot.position.set(enemy,1.32+osc*.09,-Math.abs(them.z)+.98)
  bot.rotation.set(.07,Math.atan2(cx-enemy,cz-bot.position.z),-.034*them.vx*d)
  wings.forEach((wing,j)=>wing.rotation.z=(j?1:-1)*(.08+osc*.084+them.charge*.46))
  ks.position.set(enemy,.025,bot.position.z)
  bounce.intensity=5+Math.sin(t*3)*.62+kick*2
  for(let h=0;h<tail.length;h++){const f=tail[h];f.visible=active&&s.count<=0;f.position.set(x-b.vx*d*(h+1)*.011,yy,z-b.vz*d*(h+1)*.011)}
  if(!soft){pollen.position.y=.16*Math.sin(t*.74);pollen.rotation.y=t*.009}
  if(!soft)court.animate(t)
  if(last!==s.event){
   last=s.event
   if(s.last&&active){
    let e=s.last,hit=v(e.x*d,yy,e.z*d),local=e.i===i,clr=e.kind==='wall'?m.white:local?m.elm:m.fire
    if(e.kind==='pulse'){
     r.updateWorldMatrix(true,false)
     let src=local?r.localToWorld(v(0,0,-.46)):bot.position.clone()
     let light=part(scene,new T.TubeGeometry(new T.LineCurve3(src,hit),2,.032,6),clr)
     light.castShadow=false;ripple.push([light,t,.135,0])
    }
    let pop=band(scene,clr,hit.x,hit.y,hit.z,.46,.025,-.75)
    ripple.push([pop,t,.36,1])
   }
  }
  for(let j=ripple.length-1;j>=0;j--){
   let [o,born,life,expand]=ripple[j],u=(t-born)/life
   if(u>=1){scene.remove(o);o.geometry.dispose();ripple.splice(j,1)}
   else if(expand)o.scale.setScalar(.8+u*2.3)
  }
  renderer.render(scene,cam)
  if(grid.visible){
   for(let [obj,el] of tags){
    const [u,w,a]=screen(obj);el.hidden=!obj.visible||a>1||a<0||u<0||u>innerWidth||w<0||w>innerHeight;
    el.style.left=clamp(u,53,innerWidth-53)+'px';el.style.top=clamp(w,20,innerHeight-20)+'px'
    el.textContent=obj.name+' '+(point.setFromMatrixPosition(obj.matrixWorld).x*d).toFixed(1)+', '+(point.z*d).toFixed(1)
   }
   document.querySelector('#coords').textContent='CAM '+cam.position.toArray().map(n=>n.toFixed(1)).join('  ')
  }
 }
 return {draw,resize,setDebug,reduce:k=>{soft=k},info:()=>[worldQ,renderer.info.render.calls,renderer.info.render.triangles]}
}
