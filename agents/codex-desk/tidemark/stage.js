import * as T from 'three'
import {studio} from './visual.js'
import {V,P,S,C,forge,paper,clearForms} from './forge.js'
import {operator,CREWS,LIGHT} from './crew.js'
import {hall} from './hall.js'
import {clamp,dist,target,cast,level,clear,sight,deckY,decks,mix,wrap,tide} from './public/rules.mjs'
function robot(mats){
 const group=new T.Group(),f=forge(mats),{oval:o,box:b,cyl:c,rod:r,ring:t}=f
 o('shell',0xe3d8b7,0,0,0,.209,.112,.17)
 o('shell',0x28404a,0,-.066,0,.161,.079,.14)
 c('glass',0x55d5e7,0,-.025,-.14,.08,.081,P/2)
 t('glow',0x89fcff,0,-.025,-.18,.062,.011)
 for(let s of [-1,1]){
  b('shell',0xf5743f,s*.106,.077,0,.04,.061,.163,.017)
  r('alloy',0xb4c1c7,[s*.085,-.079,0],[s*.14,-.162,0],.016)
  for(let v of [-1,1]){
   r('shell',0x334d59,[s*.126,.012,v*.062],[s*.257,.012,v*.153],.026)
   t('shell',0xe8dcca,s*.258,.036,v*.173,.134,.021,P/2,0,0,20)
   c('paint',0x426176,s*.258,.036,v*.173,.11,.008,0,0,0,16)
   c('glow',0x65d1e0,s*.258,.039,v*.173,.028,.017,0,0,0,8)
  }
 }
 f.finish(group,'Railbird',false);return group
}
const up=V(0,1,0),pos=V(),dir=V(),point=V()
export async function gameView(canvas,onload){
 const v=await studio(canvas,onload),{cam,mats,scene}=v
 const actors=[],pool={},used={},stowed=new Map()
 const drone=robot(mats)
 let district,mode=-1,baseTeam=0,actionTime=0,debug='',simplified=false
 const shadowGeo=new T.PlaneGeometry(1.38,.959)
 const ring=new T.RingGeometry(.975,1,96);ring.rotateX(-P/2)
 const disc=new T.CircleGeometry(1,48);disc.rotateX(-P/2)
 const line=new T.CylinderGeometry(.012,.03,1,6)
 const pulse=new T.SphereGeometry(.097,10,7)
 const band=new T.CylinderGeometry(1,1,1,48,1,true)
 const contour=new T.CylinderGeometry(1,1,1,196,1,true)
 const box=new T.BoxGeometry()
 const shader=(color,opacity=1)=>new T.MeshBasicMaterial({color,opacity,transparent:opacity<1,depthWrite:opacity>=1,side:T.DoubleSide,toneMapped:false})
 function fx(key,make){
  const n=used[key]=(used[key]||0)+1,arr=pool[key]||(pool[key]=[])
  let o=arr[n-1]
  if(!o){o=make();o.name='effect/'+key+'/'+n;scene.add(o);arr.push(o)}
  o.visible=true;return o
 }
 function effect(key,geo,color,alpha,x,y,z,w=1,h=w,d=w){
  const o=fx(key,()=>new T.Mesh(geo,shader(color,alpha)))
  o.material.color.set(color);o.material.opacity=alpha;o.position.set(x,y,z);o.scale.set(w,h,d)
  return o
 }
 function dot(x,y,z,c,scale){
  return effect('dot',pulse,c,1,x,y,z,scale)
 }
 function line3(a,b,color,width=1){
  pos.set(b.x-a.x,b.y-a.y,b.z-a.z)
  const o=effect('line',line,color,.91,(a.x+b.x)*.5,(a.y+b.y)*.5,(a.z+b.z)*.5,width,pos.length(),width)
  if(pos.lengthSq()>.0001)o.quaternion.setFromUnitVectors(up,pos.normalize())
 }
 function zone(x,y,z,r,color,t,on=true){
  effect('edge',ring,color,.96,x,y+.039,z,r)
  effect('edge',ring,color,.44,x,y+.041,z,r*(.895+.031*S(3*t)))
  effect('disc',disc,color,.12,x,y+.024,z,r)
  effect('column',band,color,.183,x,y+.129,z,r,.198,r)
  if(on)for(let k=0;k<8;k++){
   const a=t*.69+k*.7854
   effect('stroke',box,color,.87,x+S(a)*r,y+.17,z+C(a)*r,.058,.288,.058)
  }
 }
 function getRig(team,detail){
  const k=team*3+detail
  if(!stowed.has(k))stowed.set(k,[])
  const held=stowed.get(k)
  return held.length?held.pop():operator(mats,team,detail)
 }
 function reclaim(a){
  if(!a)return
  a.rig.body.visible=false;stowed.get(a.team*3+a.detail).push(a.rig)
 }
 function reset(g){
  for(const a of actors)reclaim(a)
  actors.length=0
  if(mode===g.mode)return
  district?.dispose()
  mode=g.mode;district=hall(v,g.map);clearForms()
 }
 function actor(p,me,dt,t,menu=false){
  const i=p.id,team=p.team%2,d=dist(p,me)
  let a=actors[i],detail=i===me.id?2:d<(a?.detail===1?15:12)?1:0
  if(!a||a.team!==team||a.detail!==detail){
   reclaim(a)
   let rig=getRig(team,detail)
   if(!rig.body.parent)scene.add(rig.body)
   a=actors[i]={rig,team,detail}
   rig.body.name='crew-'+p.id
  }
  const {body,step}=a.rig
  const active=p.hp>0
  body.visible=active&&d<95
  if(!body.visible)return
  body.position.set(p.x,p.y,p.z)
  const slide=p.dash>0?1:0,hurt=clamp(1-(t-p.hit)*4,0,1)
  step(dt,t+i,p.vx,p.vz,p.yaw,p.pitch,t-p.lastFire<.92?1:0,slide,hurt)
  const foot=fx('shadow',()=>{const o=new T.Mesh(shadowGeo,mats.occlusion);o.rotation.x=-P/2;return o})
  foot.position.set(p.x,Math.max(level(p.x,p.z,t),Math.abs(p.z)<6.39?.204:0)+.027,p.z)
  foot.scale.setScalar(p.riding?.61:1)
  if(hurt>.05)effect('hit',band,0x98fbff,.19*hurt,p.x,p.y+1,p.z,.384+(.23-hurt*.23),1.64,.39)
  if(p.guard>t&&!menu)effect('edge',ring,LIGHT[team],.41,p.x,p.y+.032,p.z,.502)
 }
 function camera(g,p,menu,t){
  if(menu){
   const tall=cam.aspect<1,a=-.32+.086*S(.29*t)
   cam.position.set(p.x+1.25*S(a),p.y+1.379,p.z-(tall?1.42:1.28)*C(a))
   cam.lookAt(p.x+(tall?-.027:.499),p.y+(tall?1.21:1.32),p.z)
   return
  }
  const {yaw:a,pitch:u}=p,px=p.x,py=p.y+1.36,pz=p.z
  const drift=Math.min(.706,.866*cam.aspect),arm=cam.aspect<1?2.67:2.26,up=.297
  const X=-S(a)*arm*C(u)+C(a)*drift,Y=up-S(u)*arm,Z=C(a)*arm*C(u)+S(a)*drift
  dir.set(X,Y,Z).normalize()
  let room=cast(g.map,px,py,pz,dir.x,dir.y,dir.z,Math.hypot(X,Y,Z),.212)
  const spec=g.map.spec
  if(dir.x>0)room=Math.min(room,(spec.x-.195-px)/dir.x)
  if(dir.x<0)room=Math.min(room,(-spec.x+.195-px)/dir.x)
  if(dir.z>0)room=Math.min(room,(spec.z-.195-pz)/dir.z)
  if(dir.z<0)room=Math.min(room,(-spec.z+.195-pz)/dir.z)
  room=Math.max(0,room)
  cam.position.set(px,py,pz).addScaledVector(dir,room)
  cam.position.y=Math.max(cam.position.y,level(cam.position.x,cam.position.z,g.time)+.337)
  cam.lookAt(px+S(a)*16,py+Math.tan(u)*16+.21,pz-C(a)*16)
  if(room<1.04&&actors[p.id])actors[p.id].rig.body.visible=false
 }
 function project(x,y,z){
  point.set(x,y,z).project(cam)
  return {x:(point.x+1)/2,y:(1-point.y)/2,inside:point.z<1&&point.z>0&&Math.abs(point.x)<.97&&Math.abs(point.y)<.9}
 }
 function show(g,id,dt,menu=false,focus=null){
  if(g.mode!==mode)reset(g)
  actionTime+=dt
  const t=g.time,me=focus||g.players[id],a=menu?actionTime:t
  v.size()
  for(const key in used)used[key]=0
  district.update(g)
  for(const p of g.players){
   if(!menu||p===me)actor(p,me,dt,t,menu)
   else if(actors[p.id])actors[p.id].rig.body.visible=false
  }
  camera(g,me,menu,a)
  if(g.mode===0){
   const b=target(g);zone(b.x,Math.max(.198,b.y),b.z,2.891,g.contested?0xffae52:g.owner<0?0x89ffe4:LIGHT[g.owner],a)
  }
  if(g.mode===3){
   const W=tide(t)
   const near=Math.hypot(me.x,me.z)>W.r-9
   effect('tide',contour,near?0xff8050:0x66cddc,.37,0,5.26,0,W.r,11.15,W.r)
   for(const h of [.35,1.75,4.125,10.54])effect('tide',contour,0x95f9ff,.86,0,h,0,W.r,.109,W.r)
   effect('tide',contour,0xffcc85,.89,0,.33,0,W.next,.286,W.next)
   for(let i=0;i<g.map.drops.length;i++){
    if(g.loot[i])continue
    const b=g.map.drops[i]
    if(dist(b,me)>65)continue
    const y=Math.max(.021,level(b.x,b.z,t))
    const item=fx('case',()=>{
     const group=new T.Group(),f=forge(mats)
     f.box('paint',0x132d37,0,.241,0,.88,.467,.573,.049)
     f.box('shell',0xe9b065,0,.459,0,.91,.147,.596,.039)
     for(let j of [-1,1]){
      f.box('shell',0x222f3a,j*.306,.282,0,.076,.536,.623,.024)
      f.box('glow',0x9cfbff,0,.309,j*.289,.321,.052,.013)
     }
     f.finish(group,'pack',false);return group
    })
    item.position.set(b.x,y,b.z)
    effect('edge',ring,0xffc877,.86,b.x,y+.031,b.z,.71)
    dot(b.x,y+.97+.19*S(a*3),b.z,0xffcb78,.923)
   }
  }
  if(g.mode===2)for(let j=0;j<3;j++){
   const b=g.flags[j],y=Math.max(j===1?.198:0,level(b.x,b.z,t)),col=b.contested?0xffd56e:b.team<0?0xeee5ca:LIGHT[b.team]
   zone(b.x,y,b.z,j===1?2.931:6.04,col,a)
   effect('standard',box,0x354a4a,1,b.x,y+2.799,b.z,.085,5.589,.085)
   for(let i=0;i<8;i++){
    const flag=effect('fabric',box,col,1,b.x+(i+.5)*.286,y+4.886-.09*S(i*.57+a),b.z+.092*S(i*.99-a*2),.291,1.38,.057)
    flag.rotation.y=-.27*C(i*.99-a*2)
   }
   dot(b.x,y+5.717,b.z,col,1.35)
  }
  if(g.time%72>=60||me.print>t){
   for(let i=0;i<2;i++){
    const h=deckY(i,t+75-t%72+.6)
    const ghost=effect('future',box,0x94f5ff,me.print>t?.237:.106,decks[i],h,0,6.42,.2,12.777)
    ghost.material.depthTest=!(me.print>t)
    for(let s of [-1,1])line3({x:decks[i]+3*s,y:h,z:-6.4},{x:decks[i]+3*s,y:h,z:6.4},0x99ffff,.78)
   }
  }
  for(const s of g.spools){
   line3({x:s.x,y:.71,z:s.z},{x:s.x,y:level(s.x,0,t)+1,z:0},0xffd583,2)
   zone(s.x,0,s.z,1.04,0xffc76c,a,false)
  }
  for(let d of g.drones){
   const k=clamp((t-d.t)/5,0,1),x=mix(d.x,d.a,k),z=mix(d.z,d.b,k)
   const o=fx('robot',()=>drone.clone())
   o.position.set(x,mix(d.y+1.9,level(d.a,d.b,t)+.697,k)+S(P*k)*3.66,z)
   o.scale.setScalar(1);o.rotation.set(.081,-Math.atan2(d.a-d.x,d.z-d.b),.138*S(a*5))
  }
  if(menu&&cam.aspect>=1){
   const o=fx('robot',()=>drone.clone());o.position.set(me.x-(cam.aspect<1?.236:.421),me.y+(cam.aspect<1?1.372:1.528)+.032*S(a*2),me.z+.16)
   o.rotation.set(.026,.012,.115*S(a*2));o.scale.setScalar(cam.aspect<1?.334:.465)
  }
  for(const it of g.items){
   const y=level(it.x,it.z,t)
   const o=effect('refill',box,0xffda7b,.92,it.x,y+.62+.09*S(t*5),it.z,.235)
   o.rotation.set(.6,t*1.71,.3);effect('edge',ring,0xffca69,.87,it.x,y+.04,it.z,.67)
  }
  for(let f of g.flashes){
   const team=g.players[f.i].team%2,k=clamp((t-f.t)*6,0,1)
   line3({x:mix(f.a,f.x,k),y:mix(f.b,f.y,k),z:mix(f.c,f.z,k)},f,LIGHT[team],.61+1.19*(1-k))
   dot(f.x,f.y,f.z,LIGHT[team],k*1.31)
  }
  for(const k in pool)for(let i=used[k]||0;i<pool[k].length;i++)pool[k][i].visible=false
  v.draw(a)
 }
 return {...v,show,reset,project,actors}
}
