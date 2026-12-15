import {input,wrap,clamp} from './public/rules.mjs'
const el=s=>document.getElementById(s)
export function hands(state,openMenu,unlock){
 const keys=new Set(),touches=new Map(),queue=[],joy=el('joy'),used={},keyMap={ShiftLeft:'dash',ShiftRight:'dash',KeyQ:'skill',KeyE:'use',Digit1:1,Digit2:2,Digit3:3}
 let tapped=false,yaw=0,pitch=0,sx=0,sz=0,cool=0
 const clear=()=>{
  tapped=false;touches.clear();keys.clear();queue.length=0;cool=0;sx=sz=0;joy.hidden=true
  for(const id of ['fire','dash','skill','use'])el(id).classList.remove('held')
 }
 const look=(dx,dy)=>{
  const n=state().sensitivity*2.97/Math.min(Math.max(365,innerHeight),780)
  yaw=wrap(yaw+dx*n);pitch=clamp(pitch-dy*n*.63,-.549,.486)
 }
 function fire(e){
  const s=state()
  if(!s.play||e.button>0&&e.button!==2)return
  const btn=e.target.closest('button')
  if(btn&&!btn.dataset.act)return
  let action=btn?.dataset.act
  if(!action&&e.target!==el('world'))return
  unlock()
  if(!action){
   if(e.pointerType==='mouse')action=e.button===0?'fire':'look'
   else if((s.left?e.clientX>innerWidth*.57:e.clientX<innerWidth*.43)&&!joyVisible())action='walk'
   else action='look'
  }
  e.preventDefault()
  const t={action,x:e.clientX,y:e.clientY}
  if(action==='fire')tapped=true
  touches.set(e.pointerId,t)
  try{(btn||e.target).setPointerCapture(e.pointerId)}catch{}
  if(action==='walk'){
   joy.style.left=t.x+'px';joy.style.top=t.y+'px';joy.firstElementChild.style.transform='translate(0,0)';joy.hidden=false
  }else if(btn){
   if(action!=='tone')btn.classList.add('held')
   if(action!=='fire')queue.push(action==='tone'?Number(btn.dataset.n):action)
  }
 }
 function joyVisible(){for(let v of touches.values())if(v.action==='walk')return true;return false}
 function move(e){
  if(!state().play)return
  const t=touches.get(e.pointerId)
  if(!t){
   if(e.pointerType==='mouse'&&e.target===el('world')&&Math.abs(e.movementX)+Math.abs(e.movementY)<157)look(e.movementX,e.movementY)
   return
  }
  if(t.action==='walk'){
   let x=e.clientX-t.x,y=e.clientY-t.y,d=Math.max(42,Math.hypot(x,y))
   sx=x/d;sz=-y/d
   joy.firstElementChild.style.transform='translate('+sx*38+'px,'+-sz*38+'px)'
  }else if(t.action==='look'||t.action==='fire'){
   look(e.clientX-t.x,e.clientY-t.y);t.x=e.clientX;t.y=e.clientY
  }
 }
 function drop(e){
  const a=touches.get(e.pointerId);if(!a)return
  if(a.action==='walk'){sx=0;sz=0;joy.hidden=true}
  touches.delete(e.pointerId)
  el(a.action)?.classList.remove('held')
 }
 window.addEventListener('pointerdown',fire,{passive:false})
 window.addEventListener('pointermove',move,{passive:false})
 for(const event of ['pointerup','pointercancel','lostpointercapture'])window.addEventListener(event,drop)
 window.addEventListener('contextmenu',e=>{if(state().play)e.preventDefault()})
 window.addEventListener('blur',clear)
 window.addEventListener('resize',clear)
 window.addEventListener('keydown',e=>{
  if(!state().play)return
  if(e.code==='Escape'||e.code==='KeyP'){openMenu();e.preventDefault();return}
  if(e.code in keyMap&&!e.repeat)queue.push(keyMap[e.code])
  keys.add(e.code)
  if(e.code==='Space'||e.code.startsWith('Arrow'))e.preventDefault()
 })
 window.addEventListener('keyup',e=>keys.delete(e.code))
 const on=code=>keys.has(code)?1:0
 function read(dt){
  yaw=wrap(yaw+dt*2.52*(on('ArrowRight')-on('ArrowLeft')))
  pitch=clamp(pitch+dt*(on('ArrowUp')-on('ArrowDown')),-.549,.486)
  let action=cool<=0&&queue.shift();cool=Math.max(0,cool-dt)
  if(action)cool=.083
  const tap=tapped;tapped=false
  return input({yaw,pitch,x:sx+on('KeyD')-on('KeyA'),z:sz+on('KeyW')-on('KeyS'),fire:tap||on('Space')||Array.from(touches.values()).some(t=>t.action==='fire'),
   use:action==='use',tone:typeof action==='number'?action:0,skill:action==='skill',dash:action==='dash'})
 }
 return {clear,read,set:(a,b=0)=>{yaw=a;pitch=b},get:()=>({yaw,pitch})}
}
export function sonics(){
 let ctx,vol,on=true
 function unlock(){
  try{
   if(!on)return
   if(!ctx){
    ctx=new (window.AudioContext||window.webkitAudioContext)()
    vol=ctx.createGain();vol.gain.value=.194;vol.connect(ctx.destination)
   }
   if(ctx.state==='suspended')ctx.resume().catch(()=>{})
  }catch{}
 }
 function note(freq,tail=.16,level=.24,delay=0,end=freq,type='sine'){
  if(!on||!ctx||ctx.state!=='running')return
  const s=ctx.createOscillator(),amp=ctx.createGain(),t=ctx.currentTime+delay
  s.type=type;s.frequency.setValueAtTime(freq,t);s.frequency.exponentialRampToValueAtTime(end,t+tail)
  amp.gain.setValueAtTime(.0001,t);amp.gain.linearRampToValueAtTime(level,t+.009);amp.gain.exponentialRampToValueAtTime(.0001,t+tail)
  s.connect(amp);amp.connect(vol);s.start(t);s.stop(t+tail+.013)
 }
 function cue(k){
  if(k==='fire'){note(510,.126,.341,0,96,'triangle');note(1060,.094,.12,.017,280)}
  if(k==='tag'){note(486,.132,.35);note(732,.224,.27,.071)}
  if(k==='hit'){note(126,.21,.4,0,60,'triangle')}
  if(k==='bank'||k==='end'){[293,440,587,880].forEach((n,i)=>note(n,.429,.43,.12*i))}
  if(k==='warn'||k==='change'){note(104,.397,.52,0,48);note(122,.342,.5,.269,61);if(k==='change')note(458,.83,.52,.3,89,'triangle')}
  if(k==='move'||k==='send'||k==='print'||k==='collect'||k==='platform')note(216,.239,.34,0,873)
  if(k==='click')note(644,.106,.21,0,583)
 }
 return {cue,note,unlock,set:v=>{on=v;if(vol)vol.gain.value=on?.194:0}}
}
