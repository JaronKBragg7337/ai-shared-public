import {parseRoute,slugs,rooms,roomLink,codeOK,playable,sides,stops,flags} from './public/doors.mjs'
import {modes,fresh,blank,clamp,control,DT,wrap,level} from './public/rules.mjs'
import {unpack,version} from './public/wire.mjs'
export const offline=!!window.tidemarkData||location.protocol==='file:'
const root=new URL(document.baseURI)
const host=document.querySelector('meta[name="match-host"]')?.content.trim()
const endpoint=host?new URL('/tidemark-72/',host):root
// Only the permanent rooms have static directories. Put new codes after the
// hash on each mode page so a copied invitation works on a plain static host.
function address(key){
 const d=parseRoute(key)
 if(host&&d.room&&d.room!==rooms[d.mode]){
  const path='play/'+slugs[d.mode]+'/'
  return new URL(path+'#'+key.slice(path.length),root)
 }
 return new URL(key,root)
}
function href(key){
 const u=address(key)
 return u.pathname+u.hash
}
function pathAt(){
 const key=location.pathname.slice(root.pathname.length)
 if(host&&parseRoute(key).view==='list'&&/^#[A-Z0-9]{8}(?:\/[a-z]+){0,2}\/?$/.test(location.hash))
  return key.replace(/\/?$/,'/')+location.hash.slice(1)
 return key
}
const entrance=(mode,room,s,flag='')=>address(roomLink(mode,room,s,flag)).href
export function navigatorUI(app){
 let lastTeam='',serial=0,channel=null,retry=0,refresh=0,latest=null,pass='',path=null,gone=false,index=-1,lastInput=0,lastState=0,sessionKey='',wasAlive=true,prevSent=null,sampled=0
 const $=s=>document.getElementById(s)
 const url=(mode=-1,id='')=>new URL('rooms?mode='+mode+(id?'&room='+id:''),endpoint)
 const a=(to,text,note='',className='')=>'<a class="pick '+className+'" href="'+href(to)+'" data-go="'+to+'"><b>'+text+'</b><small>'+note+'</small><i>›</i></a>'
 function storage(value){
  try{if(value===null)sessionStorage.removeItem(sessionKey)
   else if(value)sessionStorage.setItem(sessionKey,value)
   else return sessionStorage.getItem(sessionKey)||''
  }catch{}return ''
 }
 function stop(forget=true){
  clearTimeout(retry);clearTimeout(refresh);gone=true;latest=null
  if(channel){
   if(channel.readyState===1&&forget)channel.send(JSON.stringify({type:'leave'}))
   channel.close();channel=null
  }
  if(forget&&sessionKey)storage(null)
  pass='';sessionKey='';index=-1;lastState=lastInput=0;prevSent=null
 }
 function go(key,replace=false){
  if(!offline){
   const dest=href(key)
   if(dest!==location.pathname+location.hash)history[replace?'replaceState':'pushState']({},'',dest)
  }
  visit(key)
 }
 function menu(title,body,actions){
  app.panel('page',title,body,actions)
 }
 function modeList(solo){
  let h='<div class="pageList">'
  for(let i=0;i<modes.length;i++){
   const m=modes[i],note=m.place+'  ·  '+(i===3?m.n+' solo':m.n/2+'v'+m.n/2)
   if(i>=playable)h+='<div class="coming"><b>'+m.name+'</b><small>Coming</small></div>'
   else if(solo)h+='<button class="pick" data-nav="solo-'+i+'"><b>'+m.name+'</b><small>'+note+'  ·  '+(m.n-1)+' bots</small><i>›</i></button>'
   else h+=a('play/'+slugs[i]+'/',m.name,note)
  }
  h+='</div>'
  menu(solo?'Solo practice':'Multiplayer',h,[['nav-root','Main menu'],['nav-kit','Field kit']])
 }
 async function request(u,method='GET'){
  const begun=performance.now(),ctl=new AbortController(),timeout=setTimeout(()=>ctl.abort(),5400)
  try{
   const r=await fetch(u,{method,cache:'no-store',signal:ctl.signal})
   if(!r.ok)throw Object.assign(Error(),{status:r.status})
   const obj=await r.json()
   return {obj,ms:Math.max(1,Math.round(performance.now()-begun))}
  }finally{clearTimeout(timeout)}
 }
 function missing(mode,fail='The match service is unavailable. Solo practice works on this page.'){
  menu('Room unavailable','<p id="roomError"></p>',[['nav-list','Back to rooms'],['nav-solo','Solo',1]])
  $('roomError').textContent=fail
 }
 async function board(d,token){
  const m=d.mode??-1
  const u=url(m)
  const title=m<0?'Open rooms':modes[m].name
  menu(title,'<div id="servers"><p>Checking the rooms…</p></div><p class="fine" id="netNotice"></p>',[['nav-modes','Modes'],...(m>=0?[['nav-new','New room'],['nav-private','Unlisted',1]]:[])])
  async function update(){
   try{
    const {obj,ms}=await request(u)
    if(token!==serial||!$('servers'))return
    const items=obj.rooms.filter(r=>codeOK(r.id)&&Number.isInteger(r.mode)&&r.mode>=0&&r.mode<playable&&typeof r.people==='number'&&typeof r.capacity==='number')
    $('servers').innerHTML=items.map(r=>a(roomLink(r.mode,r.id),r.id,'<span>'+r.people+' / '+r.capacity+' players &nbsp; · &nbsp; '+ms+' ms</span>'+(r.end?' · Final':r.closed?' · Departed':r.taken===r.capacity?' · Full':r.people?' · In play':' · Open'))).join('')||'<p>No open rooms.</p>'
    $('netNotice').textContent='Ping is the round trip to the shared host. Bots fill open places.'
    refresh=setTimeout(update,3800)
   }catch{
    if(token!==serial||!$('servers'))return
    $('servers').innerHTML='<p>Could not reach the match host. Solo still works.</p>'
    $('netNotice').innerHTML='<button data-nav="reload">Retry</button>'
   }
  }
  await update()
 }
 async function make(hidden){
  if(path.mode===undefined)return
  const token=serial
  try{
   const u=url(path.mode);if(hidden)u.searchParams.set('private','1')
   const {obj}=await request(u,'POST')
   if(token!==serial)return
   if(!codeOK(obj.id))throw Error()
   go(roomLink(path.mode,obj.id))
  }catch{if(token===serial)missing(path.mode)}
 }
 async function teams(d,token){
  const {mode:m,room:r}=d
  menu(r+'  /  '+modes[m].place,'<div id="teamList"><p>Checking seats…</p></div><p class="fine" id="copied"></p>',[['nav-list','Rooms'],['nav-share','Copy room link']])
  try{
   const {obj}=await request(url(m,r))
   if(token!==serial||!$('teamList'))return
   if(obj.closed||obj.end){$('teamList').innerHTML='<p>That round has closed. Choose an open room.</p>';return}
   if(m===3){
    $('teamList').innerHTML='<span class="label">Choose a ferry</span>'+stops.map((s,i)=>a(roomLink(m,r,s),['Quay','Basin','Harbour'][i],'Solo entry')).join('')
    return
   }
   $('teamList').innerHTML='<span class="label">Choose your crew</span>'+sides.map((s,i)=>{
    const n=Math.max(0,modes[m].n/2-Number(obj.counts[i])),text=i?'East  /  Current':'West  /  Cinder'
    if(n<=0)return '<div class="coming"><b>'+text+'</b><small>Full</small></div>'
    const detail=n+(n===1?' human seat':' human seats')+' open'
    return '<div class="pickRow">'+a(roomLink(m,r,s),text,detail,i?'east':'west')+'<button data-nav="copy-'+s+'" aria-label="Copy '+s+' entrance">Link</button></div>'
   }).join('')
   if(m===2){
    $('teamList').insertAdjacentHTML('beforeend','<p class="fine">The crew buttons use Works. For an alternate base choose its entrance.</p>'+sides.map((s,i)=>'<div class="bases">'+flags.map((f,j)=>a(roomLink(m,r,s,f),['Ferry','Works','Dish'][j],s,i?'east':'west')).join('')+'</div>').join(''))
   }
  }catch(e){if(token===serial)missing(m,e.status===404?'That invitation has expired. Choose another room.':undefined)}
 }
 async function share(side=''){
  const link=entrance(path.mode,path.room,...side.split('/'))
  const region=$('copied')
  try{await navigator.clipboard.writeText(link);if(region)region.textContent=(side||'Room')+' link copied.'}
  catch{if(region){region.innerHTML='<input readonly aria-label="Room link">';region.firstChild.value=link;region.firstChild.select()}}
 }
 function visit(key){
  stop();const token=++serial
  path=parseRoute(key);const d=path
  app.home(d.mode??0)
  if(d.view==='menu')return
  if(d.view==='solo')return modeList(true)
  if(offline)return modeList(true)
  if(d.view==='modes')return modeList(false)
  if(d.view==='list'||d.view==='all')return board(d,token)
  if(d.view==='team')return teams(d,token)
  if(d.view==='door'){
   sessionKey='tm.room.'+d.mode+'.'+d.room;pass=storage()
   gone=false;menu('Entering '+d.room,'<p>Joining the exchange…</p>',[['nav-team','Choose again']])
   connect(d,token,false)
  }
 }
 function connect(d,token,reconnect){
  if(token!==serial||gone)return
  const u=new URL(host?slugs[d.mode]+'/'+d.room:'match',endpoint);u.protocol=u.protocol==='https:'?'wss:':'ws:'
  let ws
  try{ws=new WebSocket(u)}catch{return missing(d.mode)}
  channel=ws;ws.binaryType='arraybuffer'
  const accepted=()=>ws===channel&&serial===token&&!gone
  let joined=false,first=true,resetting=false
  const timeout=setTimeout(()=>{if(!joined&&accepted())ws.close()},5300)
  ws.onopen=()=>{
   if(!accepted())return
   ws.send(JSON.stringify({type:'join',mode:d.mode,room:d.room,side:d.side,flag:d.flag,kit:app.kit(),pass,version}))
  }
  ws.onmessage=ev=>{
   if(!accepted())return
   if(typeof ev.data==='string'){
    const m=JSON.parse(ev.data)
    if(m.type==='notice'){
     stop();app.home(d.mode);missing(d.mode,m.why);return
    }
    if(m.type==='joined'){
     clearTimeout(timeout);joined=true;index=m.n;pass=m.pass;storage(pass)
     latest=fresh(d.mode);lastState=performance.now()
    }
    if(m.type==='reset'){first=true;resetting=true;latest=fresh(d.mode)}
    return
   }
   if(!joined)return
   unpack(latest,ev.data)
   lastState=performance.now()
   if(first){
    first=false
    const display=fresh(d.mode);unpack(display,ev.data)
    wasAlive=display.players[index].hp>0
    app.joined(display,index,reconnect||resetting)
    resetting=false
   }
  }
  ws.onclose=()=>{
   clearTimeout(timeout)
   if(!accepted())return
   if(index===-1||lastState&&performance.now()-lastState>27500){
    stop();app.home(d.mode);missing(d.mode,'The connection closed. Choose a room to try again.');return
   }
   app.notice('Reconnecting…')
   retry=setTimeout(()=>connect(d,token,true),700)
  }
 }
 function advance(display,dt,ctrl){
  const p=display.players[index],now=performance.now()
  if(!p||!latest||!channel||channel.readyState!==1)return
  if(!latest.end&&now-lastState>4500){channel.close();return}
  if(!latest.end&&(now-lastInput>=64||ctrl.skill||ctrl.dash||ctrl.use||ctrl.tone||prevSent?.fire!==ctrl.fire)){
   channel.send(JSON.stringify({type:'control',c:ctrl}));prevSent=ctrl;lastInput=now
  }
  const base=latest.players[index]
  if(!wasAlive&&base.hp>0)app.orient(base.yaw,base.pitch)
  wasAlive=base.hp>0
  const people=display.players
  Object.assign(display,latest);display.players=people
  for(let i=0;i<people.length;i++){
   const dst=people[i],src=latest.players[i],own=i===index,blend=clamp(dt*20,.05,1)
   const x=dst.x,z=dst.z,y=dst.y,yaw=dst.yaw
   Object.assign(dst,src)
   if(src.hp<=0||src.riding||Math.hypot(x-src.x,z-src.z)>1.33)continue
   if(own){
    dst.yaw=ctrl.yaw;dst.pitch=ctrl.pitch
    const lead=Math.min((now-lastState)/1000+.035,.11)
    dst.x=x+(src.x+src.vx*lead-x)*blend;dst.z=z+(src.z+src.vz*lead-z)*blend
    dst.y=level(dst.x,dst.z,display.time)
   }else{
    dst.x=x+(src.x-x)*blend;dst.z=z+(src.z-z)*blend;dst.y=y+(src.y-y)*blend
    dst.yaw=yaw+wrap(src.yaw-yaw)*blend
   }
  }
  // The address follows the visited side. Possession of a seat survives a crossing.
  if(display.mode!==3&&p.hp>0&&Math.abs(p.z)>.55){
   const side=sides[p.z<0?1:0]
   if(side!==path.side){
    path.side=side
    history.replaceState({},'',href(roomLink(display.mode,path.room,side)))
   }
  }
 }
 function again(){
  if(channel?.readyState===1)channel.send(JSON.stringify({type:'again'}))
  menu('Rematch requested','<p>Waiting for the other players to join the next round.</p>',[['nav-team','Leave room']])
 }
 function action(k){
  if(k==='root')return go('')
  if(k==='solo')return go('solo/')
  if(k==='modes')return go('play/')
  if(k==='kit')return app.kitMenu()
  if(k==='list')return go(path.mode===undefined?'s/':'play/'+slugs[path.mode]+'/')
  if(k==='team')return go(roomLink(path.mode,path.room))
  if(k==='reload')return visit(pathAt())
  if(k==='new'||k==='private')return make(k==='private')
  if(k==='share')return share()
  if(k.startsWith('copy-'))return share(k.slice(5))
  if(k==='solo-3'){
   menu('Choose a ferry','<p>One life. Take a case upgrade, then stay inside the shrinking tide.</p>'+stops.map((f,i)=>'<button class="pick" data-nav="stop-'+i+'" data-stop="'+i+'"><b>'+['Quay','Basin','Harbour'][i]+'</b><small>'+['West customs pier','Northern depot','East packet yard'][i]+'</small><i>›</i></button>').join(''),[['nav-solo','Back']]);return
  }
  if(k.startsWith('stop-')){app.kit().stop=Number(k.slice(5));return app.practice(3)}
  if(k==='solo-2'){
   menu('Choose a base','<p>Hold a flag for five seconds. Each flag your crew controls scores every six seconds.</p>'+flags.map((f,i)=>'<button class="pick" data-nav="base-'+i+'"><b>'+['Ferry','Works','Dish'][i]+'</b><small>'+['West pier','Lift exchange','Tracking station'][i]+'</small><i>›</i></button>').join(''),[['nav-solo','Back']]);return
  }
  if(k.startsWith('base-')){app.kit().base=Number(k.slice(5));return app.practice(2)}
  if(k.startsWith('solo-'))return app.practice(Number(k.slice(5)))
 }
 document.addEventListener('click',e=>{
  const a=e.target.closest('[data-go]'),button=e.target.closest('[data-nav]')
  if(a&&!e.ctrlKey&&!e.metaKey&&!e.shiftKey&&!e.altKey){e.preventDefault();go(a.dataset.go)}
  if(button)action(button.dataset.nav)
 })
 window.addEventListener('popstate',()=>visit(pathAt()))
 window.addEventListener('pagehide',()=>stop(false))
 window.addEventListener('pageshow',e=>{if(e.persisted)visit(pathAt())})
 return {go,action,advance,again,init:()=>visit(pathAt()),path:()=>path}
}
