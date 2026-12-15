import {host} from '../server.mjs'
const h=host()
h.srv.listen(0,'127.0.0.1',()=>console.log(h.srv.address().port))
process.stdin.resume()
process.stdin.on('data',b=>{
 const [command,val]=b.toString().trim().split(' ')
 if(command==='stop'){h.close();process.stdin.destroy();process.exit(0)}
 if(command==='turn')for(const r of h.rooms.values())r.g.k=71*30
 if(command==='sail')for(const r of h.rooms.values())r.departAt=Date.now()-1
 if(command==='finish')for(const r of h.rooms.values()){
  for(let p of r.g.players)if(p.id!==0){p.out=true;p.hp=0}
 }
 if(command==='bank')for(const r of h.rooms.values()){r.g.score[0]=r.g.map.spec.goal}
 if(command==='cross')for(const r of h.rooms.values()){
  r.g.players[0].x=4;r.g.players[0].z=-3;r.g.players[0].hp=100;r.g.players[0].until=0
 }
})
process.stdin.on('end',()=>h.close())
