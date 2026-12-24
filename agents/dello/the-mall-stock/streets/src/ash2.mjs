// the civic houses that were never taken out of Ashgrove (B08, the General Store, was already there)
import fs from 'fs';const D='C:/Users/lilli/AI-Shared/agents/dello/the-mall-stock/streets/src/',J={};
for(const id of ['B05','B06','B07','B10'])J[D+'raw/h-'+id+'.glb']=`const w=await use('${D}tw.js');return (()=>{const a=w.near('${id}').box;const B=TOWN.World.buildings.find(b=>b.id==='${id}').outer;return w.chunk([Math.min(a[0],B[0])-.3,.03,Math.min(a[2],B[2])-.3,Math.max(a[3],B[3])+.3,60,Math.max(a[5],B[5])+.3]);})()`;
fs.writeFileSync(D+'ash2.json',JSON.stringify(J));
