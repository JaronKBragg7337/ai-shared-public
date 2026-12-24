const C='C:/Users/lilli/AI-Shared/projects/accumulation-sort/clones/';
const syl=`const P=await use('${C}SYL-Full-Game/src/render/props.js');let s=7;const f=()=>(s=(s*16807)%2147483647)/2147483647;const rng=Object.assign(f,{next:f,range:(a,b)=>a+f()*(b-a),int:(a,b)=>Math.floor(a+f()*(b-a+1)),pick:a=>a[Math.floor(f()*a.length)],chance:p=>f()<p,float:f});`;
const S=(k)=>syl+`return P.${k};`;
export default{
 sylastro:S('makeAstronaut()'),sylastro2:S('makeAstronaut(0xd9dde0,0x2f7dd3)'),
 sylhall:S('makeGabledBuilding(rng,9,5,12,0x8d99a3,0xd32f2f)'),sylhut:S('makeQuonsetHut(rng,7,11,0x7d8a94,0xffa000)'),syltower:S('makeBlockTower(rng,5,12,0x8d99a3,0xd32f2f)'),syltank:S('makeStorageTank(rng,2.6,4.5,0xb0bec5)'),sylmast:S('makeLatticeMast(rng,13,0x90a4ae,0xff5252)'),
 syldish:S('makeDish(rng,2.2,0xcfd8dc)'),sylpad:S('makeLandingPad(0xffa000)'),sylcontainer:S('makeContainer(rng,0xb5532f)'),sylsolar:S('makeSolarArray(rng)'),sylcanopy:S('makeCanopy(rng,4.5,3.6,0xc0532f)'),sylbanner:S('makeBanner(rng,0xd32f2f)'),
 sylcrystal:S('makeCrystalCluster(rng,0x7e57c2)'),sylice:S('makeIceSpire(rng,0xa7d8ee)'),sylvent:S('makeVent(rng,0x4a3f3a)'),sylrock:S('makeBoulderCluster(rng,0x8a7768)'),syltree:S('makeTree(rng,0x6d5a48,0x3fae8f)'),sylpine:S('makePine(rng,0x6d5a48,0x2f7d6a)'),
 syltransport:`const m=await usex('${C}SYL-Full-Game/src/world/civilTransport.js',['buildTransportVisual']);return m.__buildTransportVisual();`,
 orarm:`const m=await use('${C}origin-works/src/geom/arm.js');const a=m.buildArm(),e=await use('${C}origin-works/src/geom/endeffectors.js'),g=e.buildGripper();const J=[20,-62,-78,-40,90,0];const F=[];a.root.traverse(o=>{if(o.name.startsWith('joint:'))F.push(o);});const ax=(a.joints||[]).map(j=>j.spec.axis);F.forEach((p,i)=>{const v=J[i]*Math.PI/180,x=ax[i]||[0,0,1];p.rotation.set(x[0]*v,x[1]*v,x[2]*v);});let t=null;a.root.traverse(o=>{if(o.name==='toolMount')t=o;});g.root.rotation.x=0;t.add(g.root);window.__log=Object.keys(a)+' '+F.length+' '+JSON.stringify(ax);if(!a.joints)throw Error(window.__log);return a.root;`,
 orarmgrip:`const m=await use('${C}origin-works/src/geom/arm.js'),e=await use('${C}origin-works/src/geom/endeffectors.js');const a=m.buildArm(),g=e.buildGripper();window.__arm=[Object.keys(a),Object.keys(g)];return g;`,
 ortruck:`const m=await use('${C}origin-works/src/geom/vehicles.js');return m.buildTruck();`,
 orfork:`const m=await use('${C}origin-works/src/geom/vehicles.js');return m.buildForklift();`,
 orpallet:`const m=await use('${C}origin-works/src/geom/vehicles.js');return m.buildPallet();`,
 orsaw:`const m=await use('${C}origin-works/src/geom/saw.js');return m.buildSaw();`,
 orconv:`const m=await use('${C}origin-works/src/geom/conveyor.js');return m.buildConveyor(2400);`,
};
