import * as T from 'three'
import {HDRLoader} from 'three/examples/jsm/loaders/HDRLoader.js'
import {paper,P,C,S,V} from './forge.js'
export async function studio(canvas,onload=()=>{}){
 const gl=new T.WebGLRenderer({canvas,antialias:true,powerPreference:'high-performance',alpha:false})
 gl.outputColorSpace=T.SRGBColorSpace;gl.toneMapping=T.ACESFilmicToneMapping;gl.toneMappingExposure=1.045
 gl.shadowMap.enabled=true;gl.shadowMap.type=T.PCFSoftShadowMap
 const scene=new T.Scene(),cam=new T.PerspectiveCamera(53,1,.052,270)
 const loader=new T.TextureLoader(),textures={},loaded=t=>{onload();return t}
 await Promise.all(['metal_plate_02','smooth_concrete_floor','cloth'].map(async(n,i)=>{
  let maps={}
  await Promise.all(['diff','rough','nor_gl'].map(async (s,k)=>{
   const t=loaded(await loader.loadAsync('./assets/'+n+'_'+s+'.webp'))
   if(k===0)t.colorSpace=T.SRGBColorSpace
   t.wrapS=t.wrapT=T.RepeatWrapping;t.anisotropy=i===1?4:2
   maps[['map','roughnessMap','normalMap'][k]]=t
  }))
  textures[['paint','stone','fabric'][i]]=maps
 }).concat([
  new HDRLoader().loadAsync('./assets/sky.hdr').then(t=>{
   t.mapping=T.EquirectangularReflectionMapping;scene.environment=loaded(t);scene.environmentIntensity=.57;scene.environmentRotation.y=2.32
  }),
  loader.loadAsync('./assets/sky.webp').then(t=>{
   t.colorSpace=T.SRGBColorSpace;textures.sky=loaded(t)
  })
 ]))
 const sky=new T.Mesh(new T.SphereGeometry(224,48,32),new T.MeshBasicMaterial({toneMapped:false,fog:false,map:textures.sky,side:T.BackSide}))
 sky.scale.x=-1;sky.rotation.y=2.32;sky.position.y=-10;scene.add(sky)
 const mats={}
 function pbr(n,f,meters,r,ns,metal=0,props={}){
  const m=new T.MeshStandardMaterial({...textures[f],vertexColors:true,roughness:r,metalness:metal,normalScale:new T.Vector2(ns,ns),...props})
  m.userData.meters=meters;m.name=n;mats[n]=m;return m
 }
 pbr('cloth','fabric',.079,1,.21)
 pbr('shell','paint',.53,.86,.17)
 pbr('alloy','paint',1.1,.61,.19,1)
 pbr('glass','paint',.55,.18,.025,1,{envMapIntensity:2.15})
 pbr('concrete','stone',4,1,.73)
 pbr('paint','paint',2.3,.85,.47)
 pbr('floor','stone',3.63,.41,.73)
 pbr('wet','stone',3.14,.362,.54)
 pbr('glazing','paint',4,.31,.072,1,{envMapIntensity:1.5})
 const water=pbr('water','paint',4.657,.108,1.15,0,{color:0x3bafc7,envMapIntensity:1.89})
 water.map=null;water.normalMap=textures.stone.normalMap.clone();water.normalMap.needsUpdate=true;water.roughnessMap=null
 mats.glow=new T.MeshBasicMaterial({color:new T.Color(1.36,1.36,1.36),vertexColors:true,toneMapped:false})
 mats.ink=new T.MeshBasicMaterial({vertexColors:true,side:T.DoubleSide})
 const map=paper(128,128,(g,w)=>{
  const grd=g.createRadialGradient(w/2,w/2,0,w/2,w/2,w/2)
  for(let [k,a] of [[0,.85],[.3,.67],[.62,.29],[1,0]])grd.addColorStop(k,'rgba(0,0,0,'+a+')')
  g.fillStyle=grd;g.fillRect(0,0,w,w)
 })
 mats.occlusion=new T.MeshBasicMaterial({color:0x080f17,map,depthWrite:false,transparent:true,opacity:.84})
 const sun=new T.DirectionalLight(0xffcd8c,3.43)
 const ambient=new T.HemisphereLight(0xb4d9ff,0x7d9aa4,.628)
 const rim=new T.DirectionalLight(0x88daff,.774);rim.position.set(1,1.4,-2.87)
 sun.position.set(-17,24,14);sun.castShadow=true;sun.shadow.mapSize.set(1536,1536)
 Object.assign(sun.shadow.camera,{left:-23,right:23,bottom:-23,top:23,near:.5,far:85})
 sun.shadow.bias=-.00027;sun.shadow.normalBias=.025;sun.shadow.camera.updateProjectionMatrix()
 scene.add(ambient,sun,sun.target,rim)
 scene.fog=new T.FogExp2(0xa4b4bf,.0122)
 const grid=new T.GridHelper(64,32,0x57fff1,0x7bd4f1)
 grid.visible=false;grid.material.transparent=true;grid.material.opacity=.65;grid.renderOrder=3;scene.add(grid)
 const originals=new WeakMap(),clay=new T.MeshStandardMaterial({color:0xbdc4c9,roughness:.841}),flats=new Map()
 let style=0
 function inspect(enabled,kind){
  grid.visible=enabled
  if(kind===style&&!style)return
  scene.traverse(o=>{
   if(!o.isMesh||o===sky||o.material?.transparent)return
   let ref=originals.get(o)
   if(!ref){ref=o.material;originals.set(o,ref)}
   if(kind===2&&!flats.has(ref))flats.set(ref,new T.MeshBasicMaterial({color:ref.color,map:ref.map,vertexColors:ref.vertexColors,side:ref.side}))
   o.material=kind===1?clay:kind===2?flats.get(ref):ref
  })
  style=kind
 }
 let ratio=1.75,quality=1,oldWidth=0,oldHeight=0
 const apple=/AppleWebKit/i.test(navigator.userAgent)&&!/Chrom(e|ium)/i.test(navigator.userAgent)
 const edge=Math.min(1740,Math.ceil(Math.max(innerWidth,innerHeight)*Math.min(devicePixelRatio,1.62)))
 if(apple)gl.setSize(edge,edge,false)
 function size(){
  const w=innerWidth,h=innerHeight
  const dpr=Math.min(devicePixelRatio||1,ratio,Math.sqrt(1110000/(w*h)),apple?edge/Math.max(w,h):Infinity)
  const W=Math.round(w*dpr),H=Math.round(h*dpr)
  if(oldWidth!==W||oldHeight!==H){
   if(apple){
    canvas.style.width=canvas.style.height=edge/dpr+'px'
    gl.setViewport(0,edge-H,W,H);gl.setScissor(0,edge-H,W,H);gl.setScissorTest(true)
   }else gl.setSize(W,H,false)
   oldWidth=W;oldHeight=H;cam.aspect=w/h;cam.fov=cam.aspect<1?67:53;cam.updateProjectionMatrix()
  }
 }
 size()
 addEventListener('resize',size)
 function qualityLevel(a){
  quality=a;ratio=[.84,1.27,1.75][a]
  const resolution=[512,1024,1536][a]
  if(sun.shadow.mapSize.x!==resolution){
   sun.shadow.map?.dispose();sun.shadow.map=null;sun.shadow.mapSize.set(resolution,resolution)
  }
  size()
 }
 function draw(t){
  if(grid.visible)grid.position.set(Math.round(cam.position.x/2)*2,.058,Math.round(cam.position.z/2)*2)
  if(style)inspect(grid.visible,style)
  sky.position.copy(cam.position);sky.position.y-=10
  water.normalMap.offset.set(t*.019,t*.008)
  const dx=Math.round(cam.position.x/4)*4,dz=Math.round(cam.position.z/4)*4
  sun.target.position.set(dx,0,dz);sun.position.set(dx-23,17,dz+12)
  gl.render(scene,cam)
 }
 return {gl,scene,cam,mats,draw,inspect,size,qualityLevel,sky,sun,ambient,rim}
}
