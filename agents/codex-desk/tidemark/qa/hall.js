import {gameView} from '../stage.js'
import {fresh,blank,tick} from '../public/rules.mjs'
async function init(){
 const v=await gameView(document.querySelector('canvas')),g=fresh(0,{},[])
 window.draw=(a,k,menu)=>{
  if(a===1)g.players[0].yaw=Math.PI
  else if(a===2){g.players[0].yaw=0;g.players[0].x=4;g.players[0].z=9}
  else g.players[0].yaw=0
  for(let i=0;i<k;i++)tick(g)
  v.show(g,0,.032,menu)
 }
 window.stats=()=>[v.gl.info.render.calls,v.gl.info.render.triangles]
 draw(0,0,false)
}
init().catch(console.error)
