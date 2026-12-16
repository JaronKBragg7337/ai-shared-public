import {setup} from './view.js'
import {tick,brain,fresh,empty,reach,clamp,DT} from './public/rules.mjs'
const $=id=>document.getElementById(id)
let view,state=fresh(),mode='menu',me=0,held=empty(),active=new Map(),keys=new Set(),time=0,last=0,acc=0,levels=0;
state.b.z=3
function modeTo(to){
 mode=to;$('menu').hidden=mode!=='menu';$('game').hidden=mode!=='live';$('tools').hidden=false
 document.body.classList.toggle('live',mode==='live')
 document.body.classList.toggle('inspect',mode==='inspect');$('bench').hidden=mode!=='inspect'
}
let rot=0,tipAngle=0,lit=false,turn=null,tapPending=false
let audio,audible=true,motion=!matchMedia('(prefers-reduced-motion: reduce)').matches,quality='auto',style='',help=true,winCount=0,played=0
function prefs(){
 try{localStorage.setItem('prism-prefs',JSON.stringify({v:1,audible,motion,help,played,winCount,levels}))}catch{}
}
try{
 const data=JSON.parse(localStorage.getItem('prism-prefs'))
 if(data?.v===1){
  audible=data.audible!==false;motion=data.motion!==false;help=data.help!==false
  played=Number.isSafeInteger(data.played)?Math.max(0,data.played):0;winCount=Number.isSafeInteger(data.winCount)?clamp(data.winCount,0,played):0;levels=data.levels===1?1:0
 }
}catch{}
let ws=null,net=false,joined=false,room='',resume='',resetWait=0,sentAt=0,attempt=0,waiting=false,finishShown=false,lastEvent=0
const writeSession=()=>{
 try{if(resume)sessionStorage.setItem('pc-seat',JSON.stringify({room,resume}))
 else sessionStorage.removeItem('pc-seat')}catch{}
}
function unlock(){
 if(!audible)return
 try{if(!audio)audio=new (window.AudioContext||window.webkitAudioContext)();if(audio.state==='suspended')audio.resume().catch(()=>{})}catch{}
}
function note(hz,d=.12,vol=.08,shape='sine',end=hz,after=0){
 if(!audible||!audio||document.hidden)return
 const a=audio,now=a.currentTime+after,o=a.createOscillator(),gain=a.createGain()
 o.type=shape;o.frequency.setValueAtTime(hz,now);o.frequency.exponentialRampToValueAtTime(end,now+d)
 gain.gain.setValueAtTime(.0001,now);gain.gain.exponentialRampToValueAtTime(vol,now+.008);gain.gain.exponentialRampToValueAtTime(.0001,now+d)
 o.connect(gain).connect(a.destination);o.start(now);o.stop(now+d+.015)
}
function soundUI(){
 $('waves').setAttribute('d',audible?'M16 9q3 3 0 6m3-9q6 6 0 12':'M16 9l6 6m0-6-6 6')
 $('sound').setAttribute('aria-label',audible?'Mute':'Unmute')
}
function flipSound(){audible=!audible;soundUI();if(audible){unlock();note(660)}else audio?.suspend().catch(()=>{});prefs()}
function changes(){
 if(state.event!==lastEvent){
  lastEvent=state.event
  let e=state.last
  if(e?.kind==='pulse'){note(320+e.power*210,.21,.12,'triangle',110);note(745,.26,.057,'sine',1230)}
  if(e?.kind==='wall')note(320,.12,.082,'triangle',190)
  if(e?.kind==='serve')note(659,.25)
  if(e?.kind==='goal'){
   let hz=e.i===me?440:220
   for(let n of [0,1,2])note(hz*[1,1.25,1.5][n],.39,.12,'sine',hz*[1,1.25,1.5][n],n*.09)
  }
 }
 if(state.win>=0&&!finishShown){
  finishShown=true;resetInput()
  if(!net){played++;if(state.win===me)winCount++;prefs()}
  stats()
 }
}
function pop(title,detail,rows,caption='PRISM COURT',extra='',studio=false){
 const panel=$('panel');$('overlay').hidden=false
 for(const id of ['menu','tools','game','bench','tags'])$(id).inert=true
 panel.innerHTML='<div class="overline"></div><h2 id="paneltitle"></h2><p></p>'+extra
 panel.querySelector('.overline').textContent=caption;$('paneltitle').textContent=title;panel.querySelector('p').textContent=detail
 for(const [text,run,hot=false] of rows){
  const b=document.createElement('button');b.textContent=text;b.className=hot?'hot':'';b.onclick=run;panel.appendChild(b)
 }
 if(studio)panel.append($('studioLink').content.cloneNode(true))
 panel.scrollTop=0
}
function leaveCredits(){hide();$('makers').focus({preventScroll:true})}
function credits(){
 pop('Credits','',[['Back to court',leaveCredits,true]],'PRISM COURT',$('creditRoll').innerHTML,true)
 const title=$('paneltitle');title.tabIndex=-1;title.focus({preventScroll:true})
}
function hide(){for(const id of ['menu','tools','game','bench','tags'])$(id).inert=false;$('overlay').hidden=true;$('panel').replaceChildren()}
const host=document.querySelector('meta[name=match-host]')?.content.trim()
let generation=0,received=0
function home(tell=true){
 generation++
 if(tell)send({kind:'leave'})
 net=joined=waiting=finishShown=false;resume=room='';writeSession();attempt=0;clearTimeout(resetWait);resetInput();hide()
 let w=ws;ws=null;if(w)w.close()
 lastEvent=0;me=0;acc=0;state=fresh();state.b.z=3;state.b.x=.2;modeTo('menu');$('tip').hidden=true
}
function settings(back=hide){
 const next=['','grid','clay','flat'],label=['Off','Grid & IDs','Clay','Flat light']
 pop('Settings','Practice results on this device · '+winCount+' wins in '+played+' matches',[
  ['Done',back,true],
  ['Sound  ·  '+(audible?'On':'Off'),()=>{flipSound();settings(back)}],
  ['Motion  ·  '+(motion?'Full':'Reduced'),()=>{motion=!motion;view.reduce(!motion);prefs();settings(back)}],
  ['Practice rival  ·  '+(levels?'Expert':'Regular'),()=>{levels=1-levels;prefs();settings(back)}],
  ['Detail  ·  '+quality,()=>{quality=quality==='auto'?'low':quality==='low'?'high':'auto';view.resize(quality==='low'?3:0);settings(back)}],
  ['Inspect  ·  '+label[next.indexOf(style)],()=>{style=next[(next.indexOf(style)+1)%next.length];view.setDebug(style);settings(back)}],
  ['How to play',()=>guide(()=>settings(back))]
 ])
}
function guide(back){
 pop('First to three','Send the gold ball through the orange arch. Slide your left thumb to move. Hold anywhere on the right to charge. Release when the ball is on your half and the ring lights up. Move off center to bank it off the side. On a computer use WASD or arrows and hold Space or the mouse.',[['Got it',back,true]],'LIGHTBALL  /  01')
}
function pause(){
 if(mode!=='live')return
 if(net){resetInput();send({kind:'input',...empty()});pop('Leave court?','The duel continues while you decide.',[['Keep playing',hide,true],['Leave match',()=>home()]],'LIVE  /  '+room,'',true);return}
 resetInput();modeTo('pause')
 pop('Paused','First player to three points wins.',[['Resume',()=>{hide();modeTo('live');unlock()},true],['How to play',()=>guide(()=>{modeTo('live');pause()})],['Restart',start],['Main menu',()=>home()]],'PRISM COURT','',true)
}
function stats(){
 modeTo('finish')
 let again=net?()=>{send({kind:'again'});pop('Rematch?','Waiting for the other player.',[['Main menu',()=>home()]])}:start
 pop(state.win===me?'You win':'Rival wins',state.score[me]+'  –  '+state.score[1-me]+(net?'  ·  Court '+room:'  ·  '+winCount+' practice wins in '+played+' matches'),[[net?'Request rematch':'Play again',again,true],['Main menu',()=>home()]],net?'DUEL  /  RESULT':'PRACTICE  /  RESULT','',true)
}
function start(){
 home();unlock();me=0;state=fresh(2.35);modeTo('live');$('theirname').textContent='NOVA';$('tip').hidden=!help;note(440,.15)
}
function showLive(){
 modeTo('live');hide();resetInput();finishShown=false;lastEvent=0;$('theirname').textContent='RIVAL';$('tip').hidden=!help;note(554,.14)
}
function send(obj){
 if(ws?.readyState===WebSocket.OPEN&&ws.bufferedAmount<12000)ws.send(JSON.stringify(obj))
}
function sendControl(force=false){
 if(!joined||mode!=='live'||!net)return
 const now=performance.now()
 if(force||now-sentAt>31){send({kind:'input',...controls()});sentAt=now}
}
function fail(reason){
 home(false);pop('Court unavailable',reason,[['Practice offline',start,true],['Try another court',friends],['Main menu',hide]])
}
function friends(){
 unlock();pop('Play a friend','Create a court, or enter the five characters your friend sees.',[
  ['Create court',()=>connect(''),true],
  ['Join court',()=>{let c=$('code').value.toUpperCase().trim();if(/^[A-Z0-9]{5}$/.test(c))connect(c);else {$('code').focus();$('panel').querySelector('p').textContent='Enter all five letters or digits to join.'}}],
  ['Back',hide]
 ],'TWO PLAYERS','<input id="code" autocomplete="off" aria-label="Court code" placeholder="Court code" maxlength="5" spellcheck="false">')
 $('code').onkeydown=e=>{if(e.key==='Enter')$('panel').querySelectorAll('button')[1].click()}
}
async function connect(c,retry=false){
 const attemptId=++generation
 clearTimeout(resetWait);if(!retry){attempt=0;room=c;resume='';writeSession()}
 net=true;waiting=true;joined=false;resetInput()
 modeTo('connect');pop(retry?'Reconnecting':'Finding court',retry?'Your spot is held for up to 30 seconds.':'Opening a live connection…',[['Cancel',()=>home()]])
 let url
 try{
  if(host&&!room){
   const ac=new AbortController(),timeout=setTimeout(()=>ac.abort(),5000)
   try{
    const res=await fetch(new URL('/prism-court/rooms',host),{method:'POST',signal:ac.signal})
    if(!res.ok)throw Error()
    const {id}=await res.json()
    if(generation!==attemptId)return
    if(!/^[A-Z0-9]{5}$/.test(id))throw Error()
    room=id
   }finally{clearTimeout(timeout)}
  }
  url=host?new URL('/prism-court/duel/'+room,host):new URL('./match',location.href)
  url.protocol=url.protocol==='https:'?'wss:':'ws:'
 }catch{if(generation===attemptId)fail('The court service is unavailable. Practice works here.');return}
 let w;try{w=new WebSocket(url);ws=w}catch{return fail('The match service is offline. Practice works here.')}
 w.onopen=()=>{if(w===ws)send({kind:'join',code:room,resume})}
 const timeout=setTimeout(()=>{if(w===ws&&!joined)w.close()},4900)
 w.onmessage=ev=>{
  if(w!==ws)return
  let msg;try{msg=JSON.parse(ev.data)}catch{return}
  if(msg.kind==='end')return fail(msg.reason)
  if(msg.kind==='welcome'){
   clearTimeout(timeout);joined=true;attempt=0;room=msg.code;me=msg.side;resume=msg.resume;writeSession()
   return
  }
  if(msg.kind!=='state')return
  state=msg.s;received=performance.now()
  if(!msg.online.every(Boolean)&&!msg.bots?.some(Boolean)){
   if(mode!=='wait'){
    modeTo('wait');waiting=true;resetInput()
    if(msg.started)pop('Play on hold','Your friend has 30 seconds to return.',[['Leave court',()=>home()]],'COURT  /  '+room)
    else pop(room,'Have your friend enter this code under Play a friend. The match starts when they join.',[['Cancel',()=>home()]],'YOUR COURT CODE')
   }
  }else{
   if(waiting||mode==='finish'&&state.win<0){waiting=false;showLive()}
   $('theirname').textContent=msg.bots?.[1-me]?'NOVA · BOT':'RIVAL'
   changes();hud()
  }
 }
 w.onclose=()=>{
  clearTimeout(timeout)
  if(w!==ws||!net)return
  joined=false;resetInput()
  if(resume&&attempt++<8){
   modeTo('connect');pop('Connection lost','Trying to return to your court…',[['Cancel',()=>home()]])
   resetWait=setTimeout(()=>connect(room,true),Math.min(2350,400*attempt))
  }else fail('No match host answered. You can still play a practice match on this device.')
 }
 w.onerror=()=>{}
}
function init(){
 soundUI();view.reduce(!motion)
 $('makers').onclick=credits
 $('inspect').onclick=()=>{modeTo('inspect');rot=tipAngle=0;turn=null;lit=false;$('ignite').textContent='Charge'}
 $('closebench').onclick=()=>home()
 $('ignite').onclick=()=>{lit=!lit;$('ignite').textContent=lit?'Release':'Charge';note(lit?550:760,.32,.086,'sine',lit?890:225)}
 $('spin').onpointerdown=e=>{turn=[e.pointerId,e.clientX,e.clientY,rot,tipAngle];$('spin').setPointerCapture(e.pointerId)}
 $('spin').onpointermove=e=>{if(e.pointerId===turn?.[0]){rot=turn[3]+(e.clientX-turn[1])*.013;tipAngle=clamp(turn[4]+(e.clientY-turn[2])*.01,-1,1)}}
 $('spin').onlostpointercapture=()=>turn=null
 $('sound').onclick=flipSound
 $('play').onclick=start;$('pvp').onclick=friends;$('learn').onclick=()=>guide(hide)
 $('stop').onclick=pause
 $('settings').onclick=()=>{
  const live=mode==='live'
  if(live){resetInput();if(!net)modeTo('pause');else sendControl(true)}
  settings(()=>{hide();if(live)modeTo('live')})
 }
 $('tip').textContent=matchMedia('(pointer:fine)').matches?'WASD · Hold Space, release on cyan  ×':'Move on left · Hold right, release on cyan  ×'
 $('tip').onclick=()=>{help=false;prefs();$('tip').hidden=true}
 try{const pos=JSON.parse(sessionStorage.getItem('pc-seat'))
 if(location.protocol!=='file:'&&typeof pos?.resume==='string'&&/^[A-Z0-9]{5}$/.test(pos.room)){room=pos.room;resume=pos.resume;connect(room,true)}
 }catch{}
}
function interrupted(){
 resetInput()
 if(net){send({kind:'cancel'});sendControl(true)}
 else if(mode==='live')pause()
 if(document.hidden)audio?.suspend().catch(()=>{})
}
window.addEventListener('blur',interrupted)
document.addEventListener('visibilitychange',()=>{if(document.hidden)interrupted();else if(audible)unlock()})
window.addEventListener('resize',()=>{resetInput();if(net)send({kind:'cancel'});sendControl(true)})
window.addEventListener('pagehide',()=>{if(net){let w=ws;ws=null;w?.close()}})
window.addEventListener('pageshow',e=>{if(e.persisted&&resume)connect(room,true)})
window.addEventListener('pointerdown',unlock,{once:true})
function resetInput(){if(!net){state.p[me].down=false;state.p[me].charge=0}tapPending=false;active.clear();held=empty();keys.clear();$('stick').hidden=true}
function onPointer(e){
 let a=active.get(e.pointerId)
 if(!a)return
 if(a.move){
  const dx=e.clientX-a.x,dy=e.clientY-a.y,r=Math.max(40,Math.hypot(dx,dy))
  held.x=dx/r;held.z=-dy/r
  $('stick').firstElementChild.style.transform='translate('+40*held.x+'px,'+(-40*held.z)+'px)'
 }
}
$('touch').onpointerdown=e=>{
 const move=e.pointerType!=='mouse'&&e.clientX<innerWidth*.47;
 if([...active.values()].some(a=>a.move===move))return
 $('touch').setPointerCapture(e.pointerId)
 let x=clamp(e.clientX,44,innerWidth-44),y=clamp(e.clientY,44,innerHeight-44)
 active.set(e.pointerId,{move,x,y})
 if(move){$('stick').hidden=false;Object.assign($('stick').style,{left:x+'px',top:y+'px'})}
 else {held.down=true;tapPending=!net;$('tip').hidden=true}
 onPointer(e);sendControl(true)
}
$('touch').onpointermove=onPointer
$('touch').onlostpointercapture=$('touch').onpointercancel=$('touch').onpointerup=e=>{
 const a=active.get(e.pointerId);if(!a)return;active.delete(e.pointerId)
 if(a.move){held.x=held.z=0;$('stick').hidden=true}
 else {held.down=false;if(e.type==='pointercancel'){tapPending=false;state.p[me].down=false;state.p[me].charge=0;if(net)send({kind:'cancel'})}}
 sendControl(true)
}
document.onkeydown=e=>{
 if(e.code==='Escape'&&$('panel').querySelector('.makers')){leaveCredits();return}
 if(mode!=='live'||e.repeat||!$('overlay').hidden)return
 if(e.code==='Escape'){pause();return}
 unlock()
 keys.add(e.code)
 if(e.code==='Space'){e.preventDefault();held.down=true;tapPending=!net;$('tip').hidden=true;sendControl(true)}
}
document.onkeyup=e=>{keys.delete(e.code);if(e.code==='Space'){held.down=false;sendControl(true)}}
const key=(a,b)=>+(keys.has(a)||keys.has(b))
function controls(){
 return {x:held.x||key('KeyD','ArrowRight')-key('KeyA','ArrowLeft'),z:held.z||key('KeyW','ArrowUp')-key('KeyS','ArrowDown'),down:held.down}
}
function hud(){
 let p=state.p[me];$('mypts').textContent=state.score[me];$('theirpts').textContent=state.score[1-me];
 $('notice').textContent=state.count>0?(state.count>1&&state.round?(state.last.i===me?'Your point':'Rival scores'):('Ready · '+Math.ceil(state.count))):state.win>=0?(state.win===me?'You win':'Try again'):'';
 $('fire').style.setProperty('--q',p.charge*100+'%');$('fire').classList.toggle('off',!reach(state,me)||p.cd>0)
}
let elapsed=0,n=0,cooldown=0
function perf(delta,now){
 if(quality!=='auto'||document.hidden||delta<=0)return
 elapsed+=delta;n++
 if(elapsed>=2.75){
  let fps=n/elapsed,q=view.info()[0]
  if(fps<42&&q<3&&now>cooldown){view.resize(q+1);cooldown=now+2300}
  elapsed=0;n=0
 }
}
function frame(now){
 let delta=last?Math.min((now-last)/1000,.125):0;last=now;time+=delta;
 if(mode==='live'){
  if(net){if(received&&now-received>5300)ws?.close();else sendControl()}
  else{
   acc+=Math.min(.25,delta)
   while(acc>=DT){const input=controls();if(tapPending){input.down=true;tapPending=false}tick(state,[input,brain(state,1,levels)]);acc-=DT}
   changes()
  }
  hud()
 }
 perf(delta,now)
 view.draw(state,me,time,mode,rot,tipAngle,lit);requestAnimationFrame(frame)
}
async function load(){
 try{
  view=await setup($('art'),n=>$('progress').textContent='Opening court · '+n*9+'%')
  modeTo('menu');init();view.draw(state,me,time,'menu')
  $('load').hidden=true;requestAnimationFrame(frame)
 }catch(e){console.error(e);$('progress').textContent='The court needs WebGL 2 and all its art files. Reload to try again.'}
}
load()
