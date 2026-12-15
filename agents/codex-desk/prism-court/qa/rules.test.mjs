import assert from 'node:assert/strict'
import {fresh,empty,tick,DT,brain,input,W,END,GOAL,R} from '../public/rules.mjs'
const go=(s,a=empty(),b=empty())=>tick(s,[a,b])
const hold={...empty(),down:true}
function serve(n,x=0){
 let s=fresh(0);s.p[0].x=x
 while(n-->0)go(s,hold);go(s);return s
}
const equalStart=fresh()
assert.equal(equalStart.p[0].z,-equalStart.p[1].z)
go(equalStart)
assert.equal(equalStart.p[0].z,-equalStart.p[1].z)
const quick=serve(1),charged=serve(70)
assert(Math.abs(charged.b.vz)>Math.abs(quick.b.vz)+5)
assert(serve(5,2).b.vx<0&&serve(5,-2).b.vx>0)
let last=quick.event;go(quick,hold);go(quick);assert.equal(last,quick.event)
let s=fresh(0)
s.b.x=W-R-.005;s.b.vx=13;go(s);assert(s.b.vx<0)
s.b.z=-END+R+.004;s.b.vz=-15;s.b.x=GOAL+.2;go(s);assert(s.b.vz>0)
for(let i=0;i<3;i++){
 s.count=0;s.b.x=.1;s.b.z=-END+R+.01;s.b.vz=-14;go(s)
 assert.equal(s.score[0],i+1);if(i<2){let snap=s.b.z;go(s,hold);assert.equal(s.b.z,snap)}
}
assert.equal(s.win,0)
let final=JSON.stringify(s);go(s);assert.equal(JSON.stringify(s),final)
assert.deepEqual(input({x:NaN,z:3,down:'yes'}),{x:0,z:1,down:false})
let steps=0,rematches=0,maxZ=0,wins=0
for(let k=1;k<=120;k++){
 let g=fresh(.05);g.serve=k%2
 for(let t=0;t<90*100&&g.win<0;t++){
  go(g,{x:Math.sin(t*.03+k),z:Math.cos(t*.075),down:(t%(35+k))%109<k%30+24},brain(g,1,k%2))
  assert(Math.abs(g.b.x)<=W-R+.001)
  assert(Math.abs(g.b.z)<END)
  for(let p of g.p)assert(Math.abs(p.x)<=4.95&&Math.abs(p.z)>=9.9&&Math.abs(p.z)<=11.85&&p.charge<=1&&p.cd>=0)
  assert(g.p[0].z>END&&g.p[1].z< -END)
  steps++
 }
 if(g.win>=0)rematches++
 if(g.win===0)wins++
}
console.log('PASS charge, angle, blocked shot, rebound, finish, movement bounds, finite inputs.',steps,'steps.',rematches,'finished of 120 runs,',wins,'script wins')
assert(rematches>=118)
