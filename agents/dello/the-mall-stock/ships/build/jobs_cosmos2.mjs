// the port, the desert machines and the settlements, on flat ground
const flat=[['const groundY = (x, z) => { const p','const groundY = (x, z) => { return 0; const p']];
export const patch={'worlds/moon/kit.js':flat,'worlds/ceres/outpost.js':flat,'worlds/callisto/camp.js':flat};
const env=`const T=await import('three'),s=await use('./src/ship/shipTextures.js'),mats=s.makeShipMaterials({});const scene=new T.Scene(),engine={scene,track:()=>({}),untrack(){},addUpdater(){},removeUpdater(){},camera:new T.PerspectiveCamera(),renderer:{}};const pi={point:{x:0,y:1e6,z:0},up:{x:0,y:1,z:0},east:{x:1,y:0,z:0},north:{x:0,y:0,z:-1}};const body={id:'x',padInfo:pi,surfaceRadius:()=>1e6,playerPad:()=>({...pi}),ports:[{point:{x:0,y:1e6,z:-1200}}],sampleSites:[],spec:{}};const world={id:'x',tier:'high',body,frame:{id:'x'},space:null};const space={ship:{matsExt:mats},peopleLib:null};`;
const clean=`const drop=r=>{const k=[];r.traverse(q=>{if(q.isSkinnedMesh||/person|people|halo|glow-?pool|haze/i.test(q.name))k.push(q);if(q.isMesh&&[].concat(q.material).some(m=>m.blending===2))k.push(q);});k.forEach(q=>q.visible=false);return r;};`;
const world=(id,file,fn)=>env+clean+`world.id=body.id='${id}';const m=await use('./src/worlds/${file}');const o=m.${fn}({engine,world,space,tier:'high'});`;
export default{
 tug:env+`const m=await usex('./src/port/traffic.js',['buildTug','HITCH_M','WHEEL_R']);const v=m.__buildTug(mats,false);v.trailer.position.set(0,0,m.__HITCH_M);v.beacon.visible=true;return v.root;`,
 stall:env+`const m=await usex('./src/economy/shopView.js',['ShopView']);const h=new T.Group();const o={mp:{ship:{matsExt:mats},hallRoot:h},stalls:new Map()};m.__ShopView.prototype.buildStalls.call(o);const q=[...o.stalls.values()][0];q.shutter.visible=false;q.sign.visible=false;q.g.position.set(0,0,0);return q.g;`,
 elevator:env+`const m=await use('./src/port/portSystem.js');const g=new T.Group();const o={root:g,materials:(await use('./src/port/portArt.js')).makePortMaterials('high',mats).mats};try{m.PortSystem.prototype.buildElevator.call(o,false);}catch(e){console.log(e);}return g;`,
 board:`const m=await use('./src/missions/boardProp.js');return m.buildBoard({x:0,z:0,face:'south',title:'JOBS',sub:'HANDS FOR HIRE · ASK THE DISPATCHER',seed:11});`,
 gate:env+`const m=await use('./src/space/laneGate.js');const o=m.buildLaneGate({engine,frame:{id:'mars'},point:{x:0,y:0,z:0},toward:{x:0,y:0,z:1},low:false});return o.group;`,
 ...Object.fromEntries(['Solar','Borrow','Well','Mast','Landing'].map(n=>['desert'+n,env+`const m=await usex('./src/port/desert.js',['PortDesert','Geo','signAtlas'],[['g.at(S.x, y - 0.75, S.z, 0.5, 0.11, -0.06)','g.at(S.x, y, S.z, 0, 0, 0)']]);const G=m.__Geo,o=Object.create(m.__PortDesert.prototype);Object.assign(o,{low:false,root:new T.Group(),clusters:[],people:[],blinkAt:[],L:new G(0),H:new G(0),S:new G(0),line:new G(.22),_road:{g:new G(.25)},gy:()=>0,heap(){},rocks(){},atlas:m.__signAtlas(false),mat:new T.MeshStandardMaterial({vertexColors:true,roughness:.88,metalness:.06,side:2})});o.build${n}();for(const[g,k]of[[o.L,'lamps'],[o.S,'signs']])if(g.p.length)o.root.add(g.mesh(k==='lamps'?new T.MeshBasicMaterial({vertexColors:true}):new T.MeshStandardMaterial({map:o.atlas.tex,roughness:.9}),k));return o.root;`])),
 hub:world('moon','moon/hub.js','buildHub')+`return drop(o.root||o);`,
 shackleton:world('shackleton','moon/shackleton.js','buildShackleton')+`return drop(o.root||o);`,
 complex:world('earth','earth/complex.js','buildComplex')+`return drop(o.root||o);`,
 ceres:world('ceres','ceres/outpost.js','buildOutpost')+`return drop(o.root||o);`,
 callisto:world('callisto','callisto/camp.js','buildCamp')+`return drop(o.root||o);`,
 callistoport:world('callisto','callisto/camp.js','buildCamp')+`return drop(o.portRoot);`,
};
