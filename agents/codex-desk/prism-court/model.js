import * as T from 'three'
import {mergeGeometries} from 'three/examples/jsm/utils/BufferGeometryUtils.js'
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js'
const PI=Math.PI, P2=2*PI
export const group=(parent,name,x=0,y=0,z=0)=>{
 const g=new T.Group();g.name=name;parent.add(g);g.position.set(x,y,z);return g
}
export function part(p,g,m,x=0,y=0,z=0,rx=0,ry=0,rz=0){
 const obj=new T.Mesh(g,m);obj.position.set(x,y,z);obj.rotation.set(rx,ry,rz);p.add(obj);obj.castShadow=obj.receiveShadow=!m.transparent&&!m.isMeshBasicMaterial;return obj
}
export function band(p,m,x,y,z,r,t,rx=0,ry=0,rz=0,arc=P2,n=64){
 return part(p,new T.TorusGeometry(r,t,7,n,arc),m,x,y,z,rx,ry,rz)
}
export function box(p,m,x,y,z,w,h,d,b=.04,ry=0,rz=0){
 return part(p,new RoundedBoxGeometry(w,h,d,1,b),m,x,y,z,0,ry,rz)
}
export function profile(p,m,xy,x=0,y=0,z=0,rx=0,ry=0,rz=0,n=48){
 return part(p,new T.LatheGeometry(xy.map(([a,b])=>new T.Vector2(a,b)),n),m,x,y,z,rx,ry,rz)
}
export function thread(p,m,pts,r){
 return part(p,new T.TubeGeometry(new T.CatmullRomCurve3(pts.map(a=>new T.Vector3(...a))),18,r,6),m)
}
// Bake stationary assemblies together by surface. No per-frame hum from hundreds of calls.
export function bake(root){
 const parts=new Map();root.updateWorldMatrix(true,true);
 const inv=root.matrixWorld.clone().invert()
 root.traverse(o=>{
  if(o.isMesh){
   const b=o.geometry.index?o.geometry.toNonIndexed():o.geometry.clone();
   b.applyMatrix4(new T.Matrix4().multiplyMatrices(inv,o.matrixWorld))
   if(!parts.has(o.material))parts.set(o.material,[])
   parts.get(o.material).push(b)
  }
 })
 root.clear()
 for(const [m,geos] of parts){
  const geo=mergeGeometries(geos),mesh=part(root,geo,m)
  mesh.name=root.name+'.'+m.name
  for(let g of geos)g.dispose()
 }
 return root
}
export function canvasTex(w,h,draw){
 const c=document.createElement('canvas');c.width=w;c.height=h;draw(c.getContext('2d'),w,h)
 const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;return t
}
export function materials(tex){
 const make=(name,src,colour,r,metalness=0,scale=.24,opts={})=>{
  let m=new T.MeshStandardMaterial({name,color:colour,roughness:r,metalness,...tex[src],normalScale:new T.Vector2(scale,scale),...opts});return m
 }
 const lit=(name,color)=>new T.MeshBasicMaterial({name,color,toneMapped:false})
 const mats={
  ivory:make('ceramic','marble_01',0xfff8ea,.58,0,.45),
  jade:make('court','smooth_concrete_floor',0x537783,.67,0,.38),
  vault:make('cast stone','smooth_concrete_floor',0xecdac0,.88,0,.75),
  ink:make('obsidian','metal_plate_02',0x39475b,.67,1,.16),
  black:make('rubber','smooth_concrete_floor',0x202835,.81,0,.23),
  gold:make('gold','marble_01',0xffbe72,.36,1,.12),
  steel:make('silver','marble_01',0xd8ecff,.28,1,.12),
  blue:make('teal','marble_01',0x1587a7,.4,0,.3),
  orange:make('red lacquer','marble_01',0xf04018,.47,0,.4),
  glass:make('dichroic','marble_01',0x45ccec,.23,0,.14,{transparent:true,opacity:.24,side:T.DoubleSide,depthWrite:false,envMapIntensity:2}),
  water:make('glass floor','marble_01',0x15435a,.24,0,.55),
  cyan:lit('lumen',0x93ffff),amber:lit('sun',0xffbe65),white:lit('spark',0xfffbe3),
  elm:lit('light blue',0x2fefff),fire:lit('orange',0xff6b28)
 }
 const texture=canvasTex(128,128,(c,w,h)=>{
  let g=c.createRadialGradient(64,64,0,64,64,63)
  for(let [s,a] of [[0,1],[.13,.64],[.39,.22],[.76,.035],[1,0]])g.addColorStop(s,'rgba(255,255,255,'+a+')')
  c.fillStyle=g;c.fillRect(0,0,w,h)
 })
 mats.flare=(p,color,size,x,y,z,opacity=.6)=>{
  const sprite=new T.Sprite(new T.SpriteMaterial({map:texture,color,depthWrite:false,opacity,transparent:true,blending:T.AdditiveBlending,toneMapped:false}))
  p.add(sprite);sprite.position.set(x,y,z);sprite.scale.setScalar(size);return sprite
 }
 return mats
}
// The handheld prism is an optical sculpture: a blown-glass heart between sweeping ceramic fins.
export function makePrism(parent,M){
 let rig=group(parent,'P01'),core=group(rig,'P02'),shell=group(rig,'P03'),frame=group(rig,'P04'),halo=group(rig,'P05')
 const ring=(p,m,z,r,t)=>band(p,m,0,0,z,r,t)
 const spun=(p,m,a)=>profile(p,m,a,0,0,0,-PI/2)
 spun(frame,M.ink,[[.01,-.30],[.126,-.29],[.173,-.205],[.186,-.15],[.184,-.09],[.147,-.052],[.126,-.012],[.124,.013],[.118,.02],[.105,-.155],[.01,-.172]])
 spun(frame,M.ivory,[[.01,-.33],[.125,-.33],[.15,-.29],[.179,-.23],[.19,-.18],[.185,-.17],[.171,-.17],[.127,-.26],[.01,-.26]])
 for(let [z,r,t,m] of [[.17,.177,.014,M.gold],[.151,.18,.008,M.cyan],[.12,.176,.006,M.steel],[.066,.151,.009,M.ink],[.058,.153,.003,M.gold],[.012,.124,.011,M.gold],[0,.113,.006,M.cyan],[-.35,.107,.009,M.gold],[-.36,.105,.015,M.ink],[-.38,.108,.004,M.cyan],[-.42,.099,.01,M.gold],[-.445,.085,.009,M.steel]])ring(frame,m,z,r,t)
 spun(frame,M.ink,[[.008,.32],[.103,.32],[.11,.35],[.106,.39],[.078,.47],[.014,.46]])
 // Fluted ceramic sides swept along five sections, each lit by the crystal.
 for(let j=0;j<3;j++){
  let arm=group(shell,'petal'+j);arm.rotation.z=P2*j/3+.36;
  const blade=(r,width,m,lower=0)=>{
   const g=new T.BufferGeometry(),v=[],uv=[],ii=[]
   let sections=[[-.468,.082,.09],[-.438,.108,.35],[-.39,.143,.63],[-.34,.165,.68],[-.285,.177,.38],[-.225,.184,.24],[-.12,.192,.25],[-.05,.197,.56],[.055,.205,1],[.165,.194,1],[.233,.164,.8],[.297,.133,.36],[.302,.105,.02]]
   for(let [k,[z,rad,w]] of sections.entries()){
    for(let h=0;h<=16;h++){
     let a=h/16*P2,ax=Math.sin(a),ay=Math.cos(a);
     let f=Math.sign(ay)*Math.pow(Math.abs(ay),.65)*r*Math.sqrt(w),x=ax*w*width
     v.push(x,rad+f+lower-.15*x*x/width,z);uv.push(h/16,k/12)
     if(k&&h){let n=k*17+h;ii.push(n-18,n-1,n,n-18,n,n-17)}
    }
   }
   g.setAttribute('position',new T.Float32BufferAttribute(v,3));g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));g.setIndex(ii);g.computeVertexNormals()
   m.side=T.DoubleSide;part(arm,g,m)
  }
  blade(.032,.092,M.ivory);blade(.014,.033,M.gold,.022);blade(.009,.019,M.ink,.034)
  thread(arm,M.cyan,[[0,.189,-.37],[0,.206,-.3],[0,.22,-.12],[0,.232,-.02],[0,.249,.057],[0,.245,.14]],.004)
  for(let k=0;k<5;k++)box(arm,M.ink,.06,.222,.035+k*.02,.028,.006,.008,.002,0,-.22)
  for(let s of [-1,1])thread(arm,M.gold,[[s*.06,.198,.15],[s*.055,.199,.023],[s*.02,.185,-.1],[s*.02,.171,-.25],[s*.053,.143,-.345]],.0045)
 }
 for(let j=0;j<30;j++){
  let a=j*P2/30,h=group(halo,'index');h.rotation.z=a;
  box(h,j%5?M.gold:M.cyan,0,.19,.153,.009,j%5?.015:.022,.022,.002)
 }
 for(let i=0;i<3;i++){
  let o=ring(core,i==0?M.cyan:M.gold,-.18,.088+i*.015,.005)
  o.rotation.x=(i+1)*.8;o.rotation.y=-i*1.1
 }
 let seed=part(core,new T.OctahedronGeometry(.087,0),M.cyan,0,0,-.18)
 seed.scale.z=1.5
 const clear=part(rig,new T.SphereGeometry(.125,40,22),M.glass,0,0,-.18);clear.scale.z=1.27
 let glow=M.flare(rig,0x16efff,.49,.01,.012,-.11,.85)
 let l=new T.PointLight(0x36eeff,.12,.84,2);rig.add(l);l.position.set(0,0,-.155)
 for(let o of [core,shell,frame,halo])bake(o)
 rig.traverse(o=>{o.castShadow=false;o.receiveShadow=false})
 return {rig,step(t,q,snap){
  core.rotation.z=t*1.6+q*2.4;halo.rotation.z=-t*.38-q
  shell.rotation.z=q*.25; shell.position.z=-q*.038
  glow.scale.setScalar(.46+q*.24+snap*.3+Math.sin(t*4)*.035);l.intensity=.09+.29*q+.16*snap
 }}
}
