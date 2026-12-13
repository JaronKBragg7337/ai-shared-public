// Local regression checks. Run with node check.js
'use strict';
const assert=require('node:assert/strict'),{Grid:G}=require('./sim');
let seed=411;Math.random=()=>((seed=seed*16807%2147483647)/2147483647);
const idle={gas:0,brake:0,steer:0},gas={...idle,gas:1,assist:true};
function run(w,seconds,u=idle){
 for(let i=0;i<seconds*60;i++)G.step(w,{[w.me]:u})
}
const eight=G.track(1);
assert(eight.pos(0).y-eight.pos(eight.len/2).y>10);
const w=G.setup(0,3,0,0,undefined,true),c=w.cars[0];
w.time=1;c.v=42;c.fuel=.04;run(w,12,gas);assert.equal(c.fuel,0);assert.equal(c.v,0);
G.hit(w,c,'front',.71,1);G.hit(w,c,'left',.89,-1);G.hit(w,c,'rear',.9,-1);
assert(c.dmg.engine>0&&c.dmg.radiator>0&&c.dmg.suspension>0&&c.missing);
for(let kind of ['tire','bumper','shard','wing'])assert(w.debris.some(b=>b.kind===kind));
run(w,1);assert(w.crew&&w.debris.length);
G.command(w,0,'tow');run(w,58);
assert.equal(c.pit,0);assert(c.fuel>90&&c.tires>90);assert.deepEqual(c.dmg,G.empty());assert(!c.missing);
run(w,95);assert.equal(w.debris.length,0);assert(!w.crew);
for(let plan of [0,1,2,3]){
 let race=G.setup(0,3,0,0,undefined,true),p=race.cars[0];race.time=1;p.s=G.track(0).len-121;p.fuel=34;p.tires=37;p.dmg.engine=.39;
 G.command(race,0,'pit',plan);run(race,28);
 assert.equal(p.stops,1);assert.equal(p.pit,0);
 assert.equal(p.fuel>80,plan===0||plan===1);
 assert.equal(p.tires>80,plan===0||plan===2);
 assert.equal(p.dmg.engine===0,plan===0||plan===3)
}
let shard=G.setup(0,3,0,0,undefined,true);shard.time=1;shard.cars[0].v=38;shard.debris.push({kind:'shard',id:1,age:3,s:1,l:-2,h:0,vs:0,vy:0,vl:0});
run(shard,.3);assert(shard.cars[0].flat);
for(let id=0;id<4;id++){
 let race=G.setup(id,5);
 for(let i=0;i<60*370&&race.cars.some(c=>!c.done);i++)G.step(race,{});
 assert(race.cars.every(c=>c.done&&c.lap===5&&c.stops>0));
 assert.deepEqual(G.pack(G.unpack(JSON.parse(JSON.stringify(G.pack(race))))),G.pack(race));
 console.log(G.tracks[id][0], 'finished with',race.cars.reduce((sum,c)=>sum+c.stops,0),'stops')
}
console.log('Simulation checks passed')
