import * as T from 'three'
import {part,profile,band,box,group,bake,thread,canvasTex} from './model.js'
import {W,END} from './public/rules.mjs'
const P=Math.PI,TW=2*P
export function makeCourt(scene,m) {
 const land=group(scene,'A00'), bound=group(scene,'A01'),detail=group(scene,'A02'),a=group(scene,'A03'),extras=group(scene,'A04')
 const tile=m.jade.clone();tile.name='polished slate'
 for(let k of ['map','normalMap','roughnessMap']){
  tile[k]=tile[k].clone();tile[k].repeat.set(4.8,8.6);tile[k].wrapS=tile[k].wrapT=T.RepeatWrapping
 }
 tile.roughness=.43;tile.envMapIntensity=1.1;
 let floor=part(land,new T.PlaneGeometry(W*2,24),tile,0,0,0,-P/2);floor.castShadow=false
 const line=(x,z,width,length,mat,y=.009)=>part(detail,new T.PlaneGeometry(width,length),mat,x,y,z,-P/2)
 for(let i=-3;i<=3;i++)line(i*1.61,0,.011,24,m.black,.003)
 for(let i=-6;i<=6;i++)line(0,i*1.9,2*W,.012,m.black,.003)
 for(let r of [2.35,2.44,2.61,.96,.87,.09]){
  band(detail,r===2.44||r===.87?m.gold:m.ivory,0,.008,0,r,r==2.44?.035:.014,-P/2,0,0,TW,100)
 }
 for(let j=0;j<60;j++){
  const f=j/60*TW,h=j%5?.08:.22
  const o=line(Math.cos(f)*(2.75+h/2),Math.sin(f)*(2.75+h/2),h,j%5?.018:.039,m.ivory)
  o.rotation.order='YXZ';o.rotation.y=-f
 }
 const cloth=[],labels=[]
 for(let d of [-1,1]){
  const color=d===1?m.cyan:m.fire, paint=d===1?m.blue:m.orange,gate=group(scene,d>0?'G01':'G02',0,0,d*END)
  gate.rotation.y=d===1?P:0
  for(let r of [2.46,2.6,2.8,3.04]){
   band(gate,r===2.6?m.gold:r===3.04?m.ink:color,0,.04,-.3,r,r===2.6?.112:r===3.04?.059:.04,0,0,0,P)
  }
  for(let k=0;k<18;k++) {
   let f=(k+.5)*P/18,knot=group(gate,'rib',0,.04,-.3);knot.rotation.z=f
   box(knot,k%3?m.ivory:paint,2.87,0,0,.27,.053,.42,.022)
   box(knot,m.gold,3.07,0,0,.12,.088,.22,.02)
  }
  for(let s of [-1,1]){
   box(gate,m.ink,s*4.12,.39,-.24,3.45,.8,.46,.075)
   box(gate,paint,s*4.12,.72,.02,3.4,.14,.08,.037)
   box(gate,m.gold,s*4.12,.94,-.2,3.44,.09,.61,.036)
   for(let i=0;i<6;i++)box(gate,color,s*(2.82+i*.42),.36,.006,.174,.039,.04,.02,0,-s*.44)
   box(gate,m.ivory,s*2.59,.35,-.21,.42,.74,.94,.09)
   box(gate,color,s*2.37,.36,.184,.05,.6,.151,.022)
   let spill=m.flare(gate,d===1?0x00baff:0xff531c,2.75,s*2.4,.48,.36,.43);spill.name='spill'
  }
  // Keep the opening clear, with the keeper visible beyond it.
  for(let s of [-1,1]){
   let x=s*4.07
   line(x,d*(END-.9),2.96,.048,paint);line(x,d*(END-.76),2.95,.023,m.gold)
  }
  for(let r of [2.66,2.76,3.21])band(detail,r===2.76?paint:m.ivory,0,.004,d*(END-.14),r,r===2.76?.06:.017,-d*P/2,0,0,P)
  const trim=group(scene,'R'+(d>0?'01':'02'),d*(W+.15),0,0)
  box(trim,m.ink,0,.2,0,.34,.42,23.8,.042)
  box(trim,m.glass,0,.735,0,.055,.67,23.6,.02)
  box(trim,m.gold,0,1.064,0,.175,.093,23.85,.036)
  for(let i=-6;i<=6;i++){
   box(trim,m.gold,0,.675,i*1.9,.15,.85,.089,.025)
   box(trim,m.ivory,0,.25,i*1.9,.42,.23,.24,.038)
  }
  for(let i=-4;i<=4;i++){
   let z=i*1.9
   box(trim,m.ivory,-d*.15,.211,z,.17,.27,1.865,.025)
   box(trim,z<0?m.fire:z===0?m.white:m.cyan,-d*.185,.42,z,.067,.03,1.84,.011)
  }
  line(d*(W-.16),0,.065,23.75,m.gold);line(d*(W-.31),0,.029,23.75,m.ivory)
  line(d*(W/2+1.44),0,W-2.88,.052,m.ivory)
  for(let j=-8;j<=8;j++)line(d*(W-.53),j*.89,.214,.028,j<0?m.orange:m.blue)
  bake(trim)
  const sprites=gate.children.filter(o=>o.isSprite);for(let spr of sprites)scene.attach(spr)
  bake(gate);if(d>0)gate.visible=false
  for(let s of [-1,1]){
   let p=group(a,'rostrum',d*(W+1.58),0,s*6.45)
   // Stacked plinth, fluted sunstone uprights and gilded capitals.
   profile(p,m.vault,[[0,-1.2],[1.29,-1.2],[1.27,.05],[1.21,.12],[1.09,.15],[1.04,.49],[.91,.72],[.8,.78],[0,.78]],0,0,0,0,0,0,12)
   profile(p,m.ivory,[[.683,.4],[.8,.49],[.77,.9],[.6,1.12],[.523,5.83],[.64,6.12],[.85,6.21],[.85,6.4],[0,6.4]],0,0,0,0,0,0,18)
   for(let j=0;j<12;j++){
    let f=j*P/6;box(p,m.gold,.57*Math.sin(f),3.62,.57*Math.cos(f),.046,4.63,.06,.015,f)
   }
   for(let [y,r] of [[.21,1.1],[.77,.835],[1.1,.65],[5.82,.57],[6.15,.78],[6.44,.845]])band(p,m.gold,0,y,0,r,.051,P/2,0,0,TW,18)
   box(p,m.ink,0,6.51,0,1.74,.15,1.74,.035,P/4)
   let flag=new T.PlaneGeometry(1.25,3.85,10,15)
   let fp=part(scene,flag,s===-1?m.orange:m.blue,d*6.39,4.18,s*6.15,0,-d*.6,0);fp.material.side=T.DoubleSide
   fp.name='F'+cloth.length;cloth.push([fp,flag.attributes.position.array.slice()])
   for(let j=0;j<2;j++)box(p,m.gold,-d*.84,6.12-j*.13,-s*.23,2.34,.068,.077,.03,-d*.6)
   for(let i=0;i<3;i++){
    let x=d*(8.2+i*1.44),h=.5+i*.27
    box(a,m.vault,x,h/2-1,s*3.95,1.445,h+1.08,12,.06)
    box(a,m.gold,x,h-.47,s*3.95,1.44,.057,12,.02)
   }
  }
  // The wing frames draw the eye to the gate without closing off the horizon.
  for(let s of [-1,1]){
   let pillar=group(extras,'support',s*4.52,-.25,d*12.2)
   profile(pillar,m.ink,[[.58,0],[.59,.42],[.427,1.66],[.171,5.27],[0,6.04]],0,0,0,0,0,0,8)
   for(let r of [1.59,1.36,.52])band(pillar,r<1?m.ink:m.gold,0,4,0,r,.054)
   for(let i=0;i<7;i++)box(pillar,i===3?color:m.gold,(i-3)*.122,4,0,.051,4.54-.51*Math.abs(i-3),.087,.018)
   box(pillar,m.ivory,0,.55,0,1.66,1.1,1.5,.081)
  }
  for(let j=0;j<3;j++)band(extras,j===1?m.gold:m.ivory,0,-.42,d*12.7,8.33+j*.27,j===1?.096:.16,0,0,0,P,68)
 }
 // Distant stone piers sit in the lake. Keep the center open to the real horizon.
 part(land,new T.PlaneGeometry(90,90),m.water,0,-3.1,0,-P/2)
 for(let i=0;i<22;i++){
  let a0=i*.287,r=23+Math.sin(i*22)*4.5
  if(Math.abs(Math.sin(a0))<.21)continue
  let p=group(extras,'pier',Math.sin(a0)*r,-2,Math.cos(a0)*r)
  let h=5+Math.sin(i*513)*2.5
  profile(p,m.vault,[[1.52,-1],[1.32,.4],[.88,1.6],[.55,h],[.68,h+.13],[0,h+.3]],0,0,0,0,0,0,10)
  band(p,m.gold,0,h,0,.62,.08,P/2)
 }
 for(let obj of [land,bound,detail,a,extras]){if(obj.children.length)bake(obj)}
 for(let o of [...land.children,...detail.children])o.castShadow=false
 return {cloth,animate(t){
  for(let [obj,a] of cloth){
   let pos=obj.geometry.attributes.position;
   for(let i=0;i<pos.count;i++){
    let u=a[i*3],v=a[i*3+1],w=(1.93-v)/3.85
    pos.setZ(i,w*(.174*Math.sin(6*u+v*1.25+t*2)+.24*Math.cos(v*1.6+t*1.52)))
    pos.setY(i,v+w*w*.055*Math.sin(6*u+t*2.5))
   }
   pos.needsUpdate=true;obj.geometry.computeVertexNormals()
  }
 }}
}
