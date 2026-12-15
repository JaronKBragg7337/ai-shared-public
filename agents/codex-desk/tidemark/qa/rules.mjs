import assert from 'node:assert/strict'
import {fresh,free,modes,tick,objectives,blank,level,target,sight,DT,pattern,tide,context,nearestCase,offers,moveOption,dock,spawn,input} from '../public/rules.mjs'
import {pack,unpack} from '../public/wire.mjs'
import {parseRoute,slugs,roomLink} from '../public/doors.mjs'
const hands=n=>Array.from({length:n},(_,i)=>i),run=(g,n,inputs={})=>{for(let i=0;i<n;i++)tick(g,inputs)}
for(const [m,s] of modes.entries()){
 const g=fresh(m,{},hands(s.n)),M=g.map
 assert.equal(g.players.length,s.n);assert.equal(new Set(M.pieces.map(a=>a.id)).size,M.pieces.length)
 const b=M.blocks.filter(b=>b.kind!=='gap')
 for(let i=0;i<b.length;i++)for(let j=0;j<i;j++){
  const a=b[i],q=b[j]
  assert.ok(a.l>=q.r-.11||a.r<=q.l+.11||a.t>=q.b-.11||a.b<=q.t+.11,a.id+' overlaps '+q.id)
 }
 for(let p of M.drops)assert(free(M,p.x,p.z,.33))
 for(let p of g.players){
  assert(free(M,p.x,p.z,.326))
  for(let i=0;i<4;i++){p.downs++;spawn(g,p);assert(free(M,p.x,p.z,.326),'return '+p.id+' mode '+m)}
 }
 if(m===3)for(let j=0;j<24;j++)for(let k=0;k<3;k++){const p=dock(k,j);assert(free(M,p.x,p.z,.37))}
 console.log(s.place,M.pieces.length,'parts,',M.drops.length,'drops, occupied starts and overlaps 0')
}
{
 const g=fresh(0,{},hands(6)),p=g.players[0],q=g.players[1]
 Object.assign(p,target(g));run(g,239)
 assert.deepEqual(g.score,[0,0]);Object.assign(q,target(g));tick(g)
 assert(g.contested&&g.hold===0)
 q.z=-14;run(g,240);assert.deepEqual(g.score,[1,0]);assert.equal(g.relay,0)
 assert.equal(p.banks,1);Object.assign(p,target(g));run(g,240);Object.assign(p,target(g));run(g,240)
 assert.equal(g.end.team,0)
}
{
 const g=fresh(0,{},hands(6)),p=g.players[0]
 g.k=2159;p.x=4;p.z=3.49;p.pocket=2;g.players[2].kit.perk=1;g.players[2].pocket=1
 let y=1.76
 for(let i=0;i<110;i++){tick(g);assert(Math.abs(y-p.y)<.05);y=p.y;assert.equal(y,level(p.x,p.z,g.time))}
 assert(y<.13);assert.equal(p.pocket,0);assert.equal(g.players[2].pocket,1)
}
{
 const g=fresh(0,{0:{move:0}},hands(6)),p=g.players[0],q=g.players[1]
 Object.assign(p,{x:4,z:12.3});assert.equal(moveOption(g,p),'Ride')
 tick(g,[{...blank(),dash:1,skill:1}]);assert.equal(g.spools.length,1);assert(p.riding);assert.equal(g.drones.length,1)
 Object.assign(q,{x:4,z:11.95});assert.equal(context(g,q).kind,'follow');tick(g,[blank(),{...blank(),use:1}]);assert(q.riding)
 run(g,155);assert.equal(g.drones.length,0);assert.equal(g.items.length,1)
 assert.equal(g.players[0].gifts,1)
 p.x=4;p.z=0;tick(g,[{...blank(),use:1}]);assert.equal(g.items.length,0);assert(p.cd<=g.time)
}
{
 let g=fresh(0,{},hands(6));let p=g.players[0]
 Object.assign(p,{x:0,z:12.46})
 for(let tone of pattern(g)){tick(g,[{...blank(),tone}]);tick(g)}
 assert(g.openUntil>g.time)
 p.z=0;run(g,381);assert(Math.abs(p.x)>.71)
}
{
 const g=fresh(1,{},hands(10)),a=g.players[0],b=g.players[1]
 Object.assign(a,{x:4,z:4,yaw:0,guard:0});Object.assign(b,{x:4,z:-4,guard:0})
 assert.equal(sight(g,a).who,b)
 run(g,36,[{...blank(),fire:1}]);assert.equal(g.score[0],1);assert.equal(b.hp,0)
 run(g,123);assert.equal(b.hp,100);assert.equal(b.downs,1)
 g.k=419*30+29;g.score=[18,18];tick(g);assert(g.overtime&&g.end===null)
 g.score[1]++;tick(g);assert.equal(g.end.team,1)
}
{
 const g=fresh(2,{},hands(16)),p=g.players[0],q=g.players[1]
 p.x=-92;p.z=18;run(g,150);assert.equal(g.flags[0].team,0)
 run(g,30);assert.deepEqual(g.score,[1,0])
 q.x=-90;q.z=18;run(g,180);assert(g.flags[0].contested);assert.deepEqual(g.score,[1,0])
 p.z=7;run(g,150);assert.equal(g.flags[0].team,1)
 g.k=17999;g.score=[9,8];tick(g);assert(g.overtime)
 g.flags[1].team=1;tick(g);assert.equal(g.end.team,1)
}
{
 const g=fresh(3,{0:{stop:0}},hands(12)),p=g.players[0]
 let R=300
 for(let k=0;k<540;k++){const c=tide(k).r;assert(c<=R&&c>=16);R=c}
 assert.equal(R,16)
 const a=nearestCase(g,p,100)
 p.x=a.x;p.z=a.z;assert.equal(context(g,p).kind,'case')
 tick(g,[{...blank(),tone:1}]);assert.equal(g.loot[a.i],1);assert.equal(p.repair,1)
 p.hp=18;tick(g,[{...blank(),use:1}]);assert.equal(p.hp,57);assert.equal(p.repair,0)
 g.k=72*30*6;p.x=40;p.z=60;run(g,375);assert(p.out);assert(g.end)
}
for(let i=0;i<4;i++){
 const side=i===3?'basin':'east'
 const p=parseRoute(roomLink(i,'CREST',side))
 assert(p.mode===i&&p.room==='CREST'&&p.side===side&&p.view==='door')
}
assert.equal(parseRoute('s/CREST/east/').view,'door')
assert.equal(parseRoute('play/conquest/CREST/west/dish/').flag,'dish')
assert.equal(input({x:Infinity,fire:false}).x,0)
for(let m=0;m<4;m++){
 const g=fresh(m,{},[]),copy=fresh(m),time=[],sizes=[];let wall=0
 for(let i=0;i<21000&&!g.end;i++){
  const t0=performance.now();tick(g)
  const buf=pack(g)
  time.push(performance.now()-t0);sizes.push(buf.length)
  if(i%17===0||g.end){
   unpack(copy,buf)
   assert.equal(copy.k,g.k);assert.deepEqual(copy.score,g.score);assert.deepEqual(copy.end,g.end)
   for(const [j,p] of g.players.entries()){
    assert.ok(Number.isFinite(p.x+p.y+p.z+p.hp+p.yaw))
    assert.ok(Math.abs(copy.players[j].x-p.x)<=.0051)
    if(!p.riding&&!free(g.map,p.x,p.z,.29,g.openUntil>g.time))wall++
   }
  }
 }
 assert(g.end,'unresolved '+m);assert.equal(wall,0)
 time.sort((a,b)=>a-b)
 console.log(modes[m].name,Math.round(g.time),g.end,g.score,'p95 ms',time[Math.floor(time.length*.95)].toFixed(2),'peak',time.at(-1).toFixed(1),'30 Hz B/s',Math.round(sizes.reduce((a,b)=>a+b)*30/sizes.length))
}
console.log('PASS rules, starts, endings, movement, counters, map overlap, room routes and wire round trips')
