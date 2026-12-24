// three people of Corner Cafe (MakeHuman, CC0), dressed and posed with the game's own js/people.js, each with something from the cafe
export const page='/games/corner-cafe/',wait=5000;
export const out='C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/ware_inside/raw';
export const drop='q=>q.userData.noShadow';
export const pre="const a=await use('./js/assets.js');await a.loadAssets();window.CM=await use('./js/models.js');window.PP=await use('./js/people.js');await PP.loadPeopleData();return JSON.stringify(PP.PEOPLE_OPTS)";
const mk=(o,st,rot,give)=>`const p=PP.makePerson(${JSON.stringify(o)});PP.animatePerson(p,${JSON.stringify(st)},0);const b=p.userData.bones;const R=(n,x,y,z)=>b[n].rotation.set(x,y,z);for(const n in b)if(b[n].rotation)b[n].rotation.set(0,0,0);${rot};p.updateMatrixWorld(true);await wait(2500);p.traverse(q=>{if(q.isSkinnedMesh){q.skeleton.update();}});const V=()=>p.position.clone(),r=p.userData.rightHand.getWorldPosition(V()),l=p.userData.leftHand.getWorldPosition(V());const food=(n,x,y,z)=>{const c=CM.foodModel(n);c.traverse(q=>{q.name='food'});c.position.set(x,y,z);p.add(c);};${give};let M0=null;CM.foodModel('latte').traverse(q=>{if(q.isMesh&&!M0)M0=q;});for(const n of ['elL','elR','wrL','wrR','hndL','hndR','neck','shL','shR','head','hipL','hipR','knL','knR']){const w=b[n].getWorldPosition(V()),m=new M0.constructor(M0.geometry,M0.material);m.name='mk_'+n;m.scale.setScalar(.001);m.position.copy(w);p.add(m);}p.updateMatrixWorld(true);return p`;
export const items=[
 {id:'pp_woman',js:mk({sex:'f',skin:'young_african_female',top:'female_elegantsuit01',hair:'braid01',hairTint:'black',height:1.68},{},"0","food('latte',r.x,r.y+.02,r.z+.05)")},
 {id:'pp_man',js:mk({sex:'m',skin:'old_caucasian_male',top:'male_elegantsuit01',hair:'short02',hairTint:'grey',height:1.76},{},"0","")},
 {id:'pp_cook',js:mk({sex:'f',skin:'young_asian_female',top:'female_sportsuit01',hair:'ponytail01',hairTint:'dark',height:1.64,apron:'#b5533c'},{},"0","food('soup',(r.x+l.x)/2-.07,(r.y+l.y)/2+.045,(r.z+l.z)/2+.06);food('pancakes',(r.x+l.x)/2+.10,(r.y+l.y)/2+.045,(r.z+l.z)/2+.06)")}
];
