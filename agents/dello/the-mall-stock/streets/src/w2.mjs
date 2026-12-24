// makes the World 2 job list for s_grab.mjs many
import fs from 'fs';const D='C:/Users/lilli/AI-Shared/agents/dello/the-mall-stock/streets/src/',R=D+'raw/';fs.mkdirSync(R,{recursive:true});
const city=(body)=>`const c=await use('${D}city_x.js');const T=await import('https://cdn.jsdelivr.net/npm/three@0.182.0/build/three.module.js');c.makeMaterials();const g=new T.Group();${body};c.flush(g,c._MATS);return g`;
const shop=(body)=>`const s=await use('${D}shops_x.js');const T=await import('https://cdn.jsdelivr.net/npm/three@0.182.0/build/three.module.js');const m=s.materials();const K=s.makeKit(),C=s._C,R=s._rng(77);const w=C('#a8845a'),wd=C('#6a4c32'),mt=C('#2a2c30');${body};const g=new T.Group();K.finish(g,m);for(const q of [...g.children])if(/blob|mark/.test(q.name))g.remove(q);return g`;
const J={};
J['courthouse']=city(`c.buildCourthouse(3,1,c.rng(5),[],[])`);
J['newsstand']=city(`c.buildNewsstand([],[])`);
J['busstop']=city(`c.buildBusStop({out:[0,1],shelterX:0,shelterZ:0})`);
J['courierbike']=city(`const M=new T.Matrix4();c.bikeInto('metal',M,c.lin(0xd0562a),true)`);
J['bus']=`const c=await use('${D}city_x.js');const T=await import('https://cdn.jsdelivr.net/npm/three@0.182.0/build/three.module.js');const q=c.busGeometries(),g=new T.Group();for(const k of ['paint','dark','lights']){const e=new T.Mesh(q[k],new T.MeshStandardMaterial({vertexColors:k!=='dark',color:k==='dark'?0x15171a:0xffffff}));e.name=k;g.add(e);}return g`;
for(const k of ['sedan','suv'])J['car-'+k]=`const c=await use('${D}city_x.js');const T=await import('https://cdn.jsdelivr.net/npm/three@0.182.0/build/three.module.js');const q=c.carGeometries('${k}'),g=new T.Group();for(const k of ['paint','dark','lights']){const e=new T.Mesh(q[k],new T.MeshStandardMaterial({vertexColors:k==='lights',color:k==='dark'?0x15171a:0xffffff}));e.name=k;g.add(e);}return g`;
// one ordinary brick shop building and the theater sign
J['signs']=`const c=await use('${D}city_x.js');const T=await import('https://cdn.jsdelivr.net/npm/three@0.182.0/build/three.module.js');c.makeMaterials();const g=new T.Group();const L=(x)=>({ox:x,oz:0,fx:0,fz:1,w:20,d:10});c.buildAnimatedSigns(g,{theater:L(0),news:L(40),tv:L(80),studio:L(120),sparks:L(160),station:L(200)});return g`;
for(const k of ['books','records','boxes','cans','paint','bottles','jars','bags','cups','plates','folded','shoes','toys','cameras','radios','plants','vases','bread','yarn','clocks','guitars'])J['shelf-'+k]=shop(`s.shelfUnit(K,1.2,'${k}',R,w)`);
J['register']=shop(`s.register(K,C('#1f4d3a'))`);J['guitar']=shop(`s.guitar(K,0,0,0,C('#b8742e'))`);J['espresso']=shop(`s.espresso(K,0,0,0)`);J['booth']=shop(`s.booth(K,C('#7a2a2a'),w)`);
fs.writeFileSync(D+'w2.json',JSON.stringify(Object.fromEntries(Object.entries(J).map(([k,v])=>[R+k+'.glb',v]))));
