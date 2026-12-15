import * as T from 'three'
import {studio} from '../visual.js'
import {operator} from '../crew.js'
async function open(){
 const v=await studio(document.querySelector('canvas'))
 const a=operator(v.mats,0),b=operator(v.mats,1,1),c=operator(v.mats,1,0)
 let floor=new T.Mesh(new T.PlaneGeometry(15,15,1,1),new T.MeshStandardMaterial({color:0x455660}))
 floor.rotation.x=-Math.PI/2;floor.receiveShadow=true;v.scene.add(floor,a.body,b.body,c.body)
 b.body.position.x=.955;c.body.position.x=1.865
 const draw=(yaw,motion=0,face=false)=>{
  for(let who of [a,b,c])who.step(.05,1,0,-motion,0,motion?.12:0,motion?.5:0)
  if(face)v.cam.position.set(-.39,1.69,-.797)
  else v.cam.position.set(.68+2.28*Math.sin(yaw),1.105,2.28*Math.cos(yaw))
  v.cam.lookAt(face?0:.69,face?1.466:.92,0)
  v.draw(.6)
 }
 window.draw=draw;draw(Math.PI)
 window.stats=()=>[v.gl.info.render.calls,v.gl.info.render.triangles]
}
open().catch(e=>console.error(e))
