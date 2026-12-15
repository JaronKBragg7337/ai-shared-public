import * as T from 'three'
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js'
export const {PI:P,sin:S,cos:C}=Math, V=(...a)=>new T.Vector3(...a)
export function rng(seed){return ()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296)}
export function paper(w,h,paint){
 const canvas=document.createElement('canvas');canvas.width=w;canvas.height=h
 paint(canvas.getContext('2d'),w,h)
 const t=new T.CanvasTexture(canvas);t.anisotropy=4;t.colorSpace=T.SRGBColorSpace
 return t
}
const cache=new Map(),col=new T.Color(),v=V(),nor=V(),q=new T.Quaternion(),rot=new T.Euler()
function cached(k,mk){if(!cache.has(k))cache.set(k,mk());return cache.get(k)}
export function clearForms(){cache.clear()}
// Seam-matched elliptical cross sections, optionally cut for visor and shoulder panels.
function form(rows,n=20,wrinkle=0,arc=2*P,phase=0){
 const p=[],uv=[],ix=[],last=rows.length-1
 for(let j=0;j<=last;j++){
  const [y,a,b,x=0,z=0,flatten=1]=rows[j]
  for(let i=0;i<=n;i++){
   const t=phase+(i/n-.5)*arc, fold=wrinkle*S(P*j/last)*(S(4*t+17*y)+.57*S(7*t-41*y+j*.76)+.43*S(3*t+j*2.05))
   const f=u=>Math.sign(u)*Math.pow(Math.abs(u),flatten)
   p.push(x+f(S(t))*(a+fold),y+fold*.68,z+f(C(t))*(b+fold*.8))
   uv.push(i/n,(y-rows[0][0])/(rows[last][0]-rows[0][0]||1))
   const a0=j*(n+1)+i,b0=a0+n+1
   if(i<n&&j<last)ix.push(a0,a0+1,b0,b0,a0+1,b0+1)
  }
 }
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));g.setIndex(ix);g.computeVertexNormals()
 if(arc>=2*P)for(let j=0;j<=last;j++){
  const a=j*(n+1),b=a+n,u=g.attributes.normal
  v.fromBufferAttribute(u,a).add(nor.fromBufferAttribute(u,b)).normalize()
  u.setXYZ(a,v.x,v.y,v.z);u.setXYZ(b,v.x,v.y,v.z)
 }
 return g
}
const normaxis=V(0,1,0),sub=V(),ori=new T.Quaternion(),one=V(1,1,1)
export function forge(mats,rig=false){
 let groups=new Map(),bone=0
 function add(m,color,g,x,y,z,rx=0,ry=0,rz=0,scale=one,orient=null){
  if(!groups.has(m))groups.set(m,{pos:[],normal:[],uv:[],color:[],index:[],bones:[]})
  const b=groups.get(m),o=b.pos.length/3,{position,normal,uv}=g.attributes,index=g.index
  if(orient)q.copy(orient);else q.setFromEuler(rot.set(rx,ry,rz,'YXZ'))
  col.set(color)
  const repeat=mats[m]?.userData.meters||0
  for(let i=0;i<position.count;i++){
   v.fromBufferAttribute(position,i).multiply(scale).applyQuaternion(q)
   nor.fromBufferAttribute(normal,i).divide(scale).applyQuaternion(q).normalize()
   const X=x+v.x,Y=y+v.y,Z=z+v.z
   b.pos.push(X,Y,Z);b.normal.push(nor.x,nor.y,nor.z)
   const ao=rig?Math.min(1,.92+nor.y*.13):Math.min(1,.88+nor.y*.15)
   b.color.push(col.r*ao,col.g*ao,col.b*ao)
   if(repeat){
    const u=Math.abs(nor.x),w=Math.abs(nor.y),l=Math.abs(nor.z)
    b.uv.push((u>l&&u>w?Z:X)/repeat,(w>u&&w>l?Z:Y)/repeat)
   }else b.uv.push(uv.getX(i),uv.getY(i))
   if(rig)b.bones.push(bone,0,0,0)
  }
  if(index)for(let i=0;i<index.count;i++)b.index.push(o+index.getX(i))
  else for(let i=0;i<position.count;i++)b.index.push(o+i)
 }
 function box(m,c,x,y,z,w,h,d,r=0,rx=0,ry=0,rz=0){
  if(!r)return add(m,c,cached('unit',()=>new T.BoxGeometry()),x,y,z,rx,ry,rz,V(w,h,d))
  const shape=cached([w,h,d,r].join('/'),()=>new RoundedBoxGeometry(w,h,d,1,Math.min(r,w*.48,h*.48,d*.48)))
  add(m,c,shape,x,y,z,rx,ry,rz)
 }
 function cyl(m,c,x,y,z,r,h,rx=0,ry=0,rz=0,n=20,top=1){
  add(m,c,cached('c'+n+':'+top,()=>new T.CylinderGeometry(top,1,1,n)),x,y,z,rx,ry,rz,V(r,h,r))
 }
 function rod(m,c,from,to,r,n=10,top=1){
  const [x,y,z]=from,[a,b,d]=to
  sub.set(a-x,b-y,d-z)
  const len=sub.length();ori.setFromUnitVectors(normaxis,sub.normalize())
  add(m,c,cached('c'+n+':'+top,()=>new T.CylinderGeometry(top,1,1,n)),(x+a)/2,(y+b)/2,(z+d)/2,0,0,0,V(r,len,r),ori)
 }
 function ring(m,c,x,y,z,r,w,rx=0,ry=0,rz=0,n=36,arc=2*P){
  add(m,c,cached('t'+[r,w,n,arc].join('/'),()=>new T.TorusGeometry(r,w,7,n,arc)),x,y,z,rx,ry,rz)
 }
 function oval(m,c,x,y,z,a,b,d,rx=0,ry=0,rz=0,n=16){
  add(m,c,cached('s'+n,()=>new T.SphereGeometry(1,n,Math.max(6,n/2))),x,y,z,rx,ry,rz,V(a,b,d))
 }
 function loft(m,c,rows,n,w,arc,angle){add(m,c,form(rows,n,w,arc,angle),0,0,0)}
 function sheet(m,c,x,y,z,w,h,rx=0,ry=0,rz=0){add(m,c,cached('plane',()=>new T.PlaneGeometry()),x,y,z,rx,ry,rz,V(w,h,1))}
 function finish(parent,name,shadow=true){
  for(const [key,b] of groups){
   const geo=new T.BufferGeometry()
   for(const [k,arr,s] of [['position',b.pos,3],['normal',b.normal,3],['uv',b.uv,2],['color',b.color,3]])geo.setAttribute(k,new T.Float32BufferAttribute(arr,s))
   geo.setIndex(b.index)
   if(rig){
    geo.setAttribute('skinIndex',new T.Uint16BufferAttribute(b.bones,4))
    const w=new Float32Array(b.bones.length)
    for(let i=0;i<w.length;i+=4)w[i]=1
    geo.setAttribute('skinWeight',new T.BufferAttribute(w,4))
   }
   const mat=mats[key]
   if(!mat)throw Error('Missing finish '+key)
   const mesh=rig?new T.SkinnedMesh(geo,mat):new T.Mesh(geo,mat)
   mesh.name=name+'/'+key;mesh.castShadow=shadow&&!mat.isMeshBasicMaterial&&!mat.transparent;mesh.receiveShadow=shadow&&!mat.isMeshBasicMaterial
   if(rig)mesh.frustumCulled=false
   parent.add(mesh)
  }
  groups.clear();return parent
 }
 return {box,cyl,rod,oval,ring,loft,sheet,add,finish,joint:i=>{bone=i}}
}
