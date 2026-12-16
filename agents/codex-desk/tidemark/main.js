import {gameView} from './stage.js'
import {navigatorUI,offline} from './network.js'
import {hands,sonics} from './hands.js'
import {fresh,blank,tick,DT,clamp,crewNames,modes,sight,dist,target,level,clear,moveOption,context,pattern,bearing,wrap,loadout,offers,tide,nearestCase,near} from './public/rules.mjs'
const $=id=>document.getElementById(id),show=(id,ok)=>$(id).hidden=!ok,msg=(id,s)=>{if($(id).textContent!==s)$(id).textContent=s}
const clock=s=>Math.floor(Math.max(0,s)/60)+':'+('0'+Math.ceil(Math.max(0,s))%60).slice(-2)
let v,g,mode=0,me=0,screen='load',dialog='',pos=0,last=performance.now(),acc=0,prevSeq=0,prevHit=-1,prevPulse=0,respawned=true,connected=false
const audio=sonics()
const settings={left:false,sound:true,quality:2,sensitivity:1,quiet:matchMedia('(prefers-reduced-motion:reduce)').matches,grid:false,style:0}
let kit={move:0,skill:0,perk:0,stop:0}
try{
 const prefs=JSON.parse(localStorage.getItem('tidemark.prefs.v1'))
 if(prefs){
  for(let k of ['left','sound','quiet'])if(typeof prefs[k]==='boolean')settings[k]=prefs[k]
  if([0,1,2].includes(prefs.quality))settings.quality=prefs.quality
  if([.68,1,1.38].includes(prefs.sensitivity))settings.sensitivity=prefs.sensitivity
  kit=loadout(prefs.kit)
 }
}catch{}
function save(){
 try{localStorage.setItem('tidemark.prefs.v1',JSON.stringify({...settings,kit}))}catch{}
 audio.set(settings.sound);$('hud').classList.toggle('left',settings.left);v?.qualityLevel(settings.quality);v?.inspect(settings.grid,settings.style)
}
const ctl=hands(()=>({play:screen==='game'&&!dialog,...settings}),()=>pause(),audio.unlock)
function sync(){
 $('lobby').inert=dialog==='credits'
 show('load',screen==='load');show('lobby',screen==='home');show('hud',screen==='game')
 show('shade',screen==='home'||screen==='result');show('overlay',!!dialog)
}
function panel(kind,title,body,actions=[]){
 ctl.clear();dialog=kind
 $('panel').innerHTML='<h2>'+title+'</h2>'+body+'<footer>'+actions.map(([action,label,main])=>'<button data-do="'+action+'" class="'+(main?'primary':'')+'">'+label+'</button>').join('')+'</footer>'
 if(['pause','result','credits'].includes(kind))$('panel').append($('studioLink').content.cloneNode(true))
 $('panel').scrollTop=0;sync()
}
function close(){dialog='';sync();last=performance.now();ctl.clear()}
function goHome(next=0){
 connected=false;mode=next;screen='home';me=0;g=fresh(mode,{0:kit});dialog=''
 Object.assign(g.players[0],{x:-.641,z:13.777,y:0,yaw:0})
 v.reset(g);v.show(g,0,.016,true);ctl.clear();sync()
 const m=modes[mode]
 msg('modeName','Field kit');msg('mapName',(kit.move?'Skim':'Spool')+'  /  '+(kit.skill?'Second Print':'Railbird')+'  /  '+(kit.perk?'Carryover':'Dockhand'));show('rooms',!offline)
 msg('setup',offline?'Offline · practice with bots':'Solo with bots   ·   Multiplayer with friends')
 msg('edition','09   /   '+m.place)
}
function start(next=mode){
 mode=next;connected=false;audio.unlock();g=fresh(mode,{0:kit});me=0;screen='game';acc=0;prevSeq=0;prevHit=-1;prevPulse=0;respawned=true
 pop('');ctl.clear();ctl.set(g.players[me].yaw);v.reset(g);close()
}
const btn=(a,l,s=false)=>'<button data-do="'+a+'" aria-pressed="'+s+'">'+l+'</button>'
const options=(label,items,desc='')=>'<div class="label">'+label+'</div><div class="options">'+items.map(o=>btn(...o)).join('')+'</div>'+(desc?'<p class="fine">'+desc+'</p>':'')
function fieldKit(){
 panel('kit','Field kit',
 options('Movement  /  18 seconds',[['move0','Step spool',kit.move===0],['move1','Skim plate',kit.move===1]],kit.move?'Glide forward for half a second. You commit to one direction.':'Ride from a marked ramp to the deck. Anyone can follow for four seconds.')+
 options('Skill  /  once per tide',[['skill0','Railbird',!kit.skill],['skill1','Second Print',!!kit.skill]],kit.skill?'See the next crossing for three seconds. People stay hidden.':'Deliver a movement refill in five seconds. Either crew can pick it up.')+
 options('Pocket',[['perk0','Dockhand',!kit.perk],['perk1','Carryover',!!kit.perk]],kit.perk?'One pocket. Your refill survives the bell.':'Two pockets. Unused refills expire at the bell.'),[['close','Ready',1]])
}
function prefs(){
 panel('settings','Settings',
 options('Graphics',[['q0','Cool',settings.quality===0],['q1','Balanced',settings.quality===1],['q2','High',settings.quality===2]])+
 options('Look speed',[['s0','Slow',settings.sensitivity<1],['s1','Normal',settings.sensitivity===1],['s2','Fast',settings.sensitivity>1]])+
 options('Controls',[['left',settings.left?'Left fire':'Right fire',settings.left],['sound','Audio '+(settings.sound?'on':'off'),settings.sound],['quiet','Less motion',settings.quiet]])+
 options('Inspect',[['grid','IDs and grid',settings.grid],['style','View · '+['Normal','Clay','Flat'][settings.style],!!settings.style]]),
 [[screen==='game'?'pause':'close','Back',1]])
}
function how(){
 panel('help','How to play','<p><strong>'+modes[mode].intro+'</strong> '+(mode===3?'Start at one of three ferries. Get close to a case to pick one upgrade. Watch the gold boundary and get inside before the blue tide reaches it. After a knockout you can watch the survivors.':mode===2?'Stay inside a flag circle for five seconds. A contested flag stops scoring. The first crew to 180 points wins.':mode===0?'A rival entering the circle resets the hold. The relay switches sides after a capture.':'Each broken link is worth one point. Keep your kit when you return.')+'</p>'+
 '<p>Drag on the left to move and on the right to look. Hold Chorus to send light pulses. Empty a suit meter to break its link. In team play the link returns in four seconds.</p>'+
 '<p>Every 72 seconds the two lifts swap heights, carrying riders with them. Tap Ride beside a ramp, or choose Skim in Field kit. Send Railbird and collect its refill before another player does.</p>'+
 '<p>At a console, repeat three shapes to raise the narrow middle walk. Answer from the other shore to extend the time.</p>'+
 '<p class="fine">Keyboard · WASD to move, mouse or arrows to look, click or Space for Chorus, Shift to move fast, Q for skill, E to use, 1–3 for the console and Esc for the menu.</p>',
 [[screen==='game'?'pause':'close','Back',1]])
}
function pause(){
 if(screen!=='game')return
 panel('pause',connected?'Room menu':'Match paused','<p>'+modes[mode].place+'  /  '+modes[mode].name+'</p><p>'+modes[mode].intro+'</p>'+options('Match',[['help','How to play'],['settings','Settings']])+(connected?'<p>The room keeps running.</p>':''),[['home','Leave'],['close','Resume',1]])
}
function result(){
 screen='result';ctl.clear();const p=g.players[me],team=g.end.team
 if(g.mode===3){
  panel('result',team<0?'Shared first':team===p.id?'Last link standing':g.players[team].name+' wins',
   '<span class="label">Sable Reach  /  Battle Royale</span><p>Time on the clock · '+clock(Math.floor(g.time))+'</p><p>'+p.tags+' links broken &nbsp; · &nbsp; '+Math.floor(p.banks)+'s on the final platform</p><p class="fine">'+(g.end.why==='last'?'One suit link remained.':'The tide reached the final platform.')+'</p>',[['home','Back to station'],['again','Rematch',1]])
  return
 }
 panel('result',team===p.team?'Your crew wins':crewNames[team]+' wins',
 '<span class="label">'+modes[g.mode].name+'</span><p><strong>Cinder '+g.score[0]+' &nbsp; / &nbsp; Current '+g.score[1]+'</strong> &nbsp; · &nbsp; '+clock(Math.floor(g.time))+'</p><p>'+(g.mode===1?p.downs+' returns':p.banks+(mode===2?' flags taken':' relay holds'))+' &nbsp; · &nbsp; '+p.tags+' links broken &nbsp; · &nbsp; '+p.gifts+' deliveries</p><p class="fine">'+(g.overtime?'Overtime finish':g.end.why==='clock'?'Time expired':'Score reached')+'</p>',
 [['home','Back to station'],['again','Rematch',1]])
}
let kitReturn=false
const nav=navigatorUI({
 home:goHome,panel,kit:()=>kit,practice:start,kitMenu(){kitReturn=true;fieldKit()},
 notice:s=>pop(s,10),orient:(yaw,pitch)=>{ctl.clear();ctl.set(yaw,pitch)},
 joined(game,id,resume){
  g=game;me=id;mode=g.mode;connected=true;screen='game'
  prevPulse=g.players[id].shots;prevHit=g.players[id].hit;prevSeq=g.seq
  acc=0;v.reset(g);ctl.set(g.players[id].yaw,g.players[id].pitch)
  close();pop(resume?'Back in the room':(mode===3?g.players[id].name:crewNames[g.players[id].team%2])+'  /  '+nav.path().room,1.6)
 }
})
function doAction(k){
 audio.unlock();audio.cue('click')
 if(k.startsWith('nav-'))return nav.action(k.slice(4))
 if(k==='credits'){
  panel('credits','Credits',$('creditRoll').innerHTML,[['close','Back to station',1]])
  const title=$('panel').querySelector('h2');title.tabIndex=-1;title.focus({preventScroll:true});return
 }
 if(k==='close'){
  if(dialog==='credits'){close();$('makers').focus({preventScroll:true});return}
  if(dialog==='kit'){if(kitReturn){kitReturn=false;return nav.go(nav.path().view==='solo'?'solo/':'play/')}return goHome()}
  return close()
 }
 if(k==='home')return connected?nav.action('team'):nav.go('')
 if(k==='again')return connected?nav.again():start()
 if(k==='play')return nav.go('solo/')
 if(k==='rooms')return nav.go('play/')
 if(k==='pause')return pause()
 if(k==='help')return how()
 if(k==='settings')return prefs()
 if(k==='kit')return fieldKit()
 if(k==='selectMode')return fieldKit()
 if(/^(move|skill|perk)[01]$/.test(k)){kit[k.slice(0,-1)]=+k.slice(-1);save();fieldKit();return}
 if(['left','quiet','sound','grid'].includes(k))settings[k]=!settings[k]
 if(/^q[0-2]$/.test(k))settings.quality=+k[1]
 if(/^s[0-2]$/.test(k))settings.sensitivity=[.68,1,1.38][+k[1]]
 if(k==='style')settings.style=(settings.style+1)%3
 save();prefs()
}
for(const name of ['play','rooms','selectMode','kit','pause','help','settings'])$(name).onclick=()=>doAction(name)
$('makers').onclick=()=>doAction('credits')
$('panel').onclick=e=>{let b=e.target.closest('[data-do]');if(b)doAction(b.dataset.do)}
document.getElementById('puzzle').addEventListener('pointerdown',e=>{
 const i=Number(e.target.closest('[data-n]')?.dataset.n)
 if(i&&g?.mode!==3){audio.unlock();audio.note([0,294,392,523][i],.314,.4)}
})
$('retry').onclick=()=>location.reload()
document.addEventListener('keydown',e=>{
 if(e.code==='Escape'&&dialog&&dialog!=='result'){e.stopImmediatePropagation();if(dialog==='page')nav.go('');else doAction('close')}
},true)
document.addEventListener('visibilitychange',()=>{
 if(document.hidden){ctl.clear();if(screen==='game'&&!dialog&&!connected)pause()}
 last=performance.now()
})
$('world').addEventListener('webglcontextlost',e=>{e.preventDefault();fail('The graphics session ended. Reload to return to the station.')})
let until=0
function pop(s,duration=2){msg('announce',s);until=(g?.time||0)+duration}
function cue(){
 const p=g.players[me]
 for(let a of g.calls)if(a.seq>prevSeq){
  prevSeq=a.seq
  const k=a.type,local=a.id===me
  if(k==='flag')pop(crewNames[a.team]+' took '+g.flags[a.id].n)
  if(k==='bank')pop(crewNames[a.team]+' captured the relay')
  if(k==='warn')pop('Lifts swap in 12 seconds')
  if(k==='change')pop((g.cycle%2?'West lift rising':'East lift rising')+' · skills ready')
  if(k==='tag'&&a.by===me)pop('Link broken · '+g.players[a.id].name,1.26)
  if(k==='send'&&local)pop('Railbird · 5 seconds')
  if(k==='drop'&&local)pop('Movement refill delivered')
  if(k==='collect'&&local)pop('Kit replenished')
  if(k==='loot'&&local)pop('Supplies collected')
  if(k==='print'&&local)pop('Next deck heights · 3s')
  if(k==='platform')pop('Middle walk raised')
  if(k==='tag'&&a.by===me||['bank','change','warn','end','platform'].includes(k)||local)audio.cue(k)
  if(k==='warn'&&!settings.quiet)navigator.vibrate?.([43,110,43])
 }
 if(g.time>=until)msg('announce','')
 if(p.hit>prevHit){prevHit=p.hit;audio.cue('hit')}
 if(p.shots!==prevPulse){prevPulse=p.shots;audio.cue('fire')}
}
let pins=0,spots=[],puzzle='',statLast=0
const showPin=(at,cls,str,hp=null)=>{
 const x=clamp(at.x*100,7,93),y=clamp(at.y*100,26,83),px=x*innerWidth/100,py=y*innerHeight/100
 if(hp!==null){
  if(Math.abs(px-innerWidth*.5)<58&&Math.abs(py-innerHeight*.5)<24||spots.some(a=>Math.abs(a.x-px)<73&&Math.abs(a.y-py)<27))return
  if(py<106&&Math.abs(px-innerWidth*.5)<127&&$('announce').textContent)return
 }
 spots.push({x:px,y:py})
 let o=$('pins').children[pins++]
 if(!o){o=document.createElement('div');$('pins').appendChild(o)}
 o.hidden=false;o.className=cls;o.style.left=clamp(at.x*100,7,93)+'%';o.style.top=clamp(at.y*100,26,83)+'%'
 if(o.dataset.label!==str){
  o.textContent=str;o.dataset.label=str
  if(hp!==null)o.appendChild(document.createElement('i'))
 }
 if(hp!==null&&o.lastElementChild)o.lastElementChild.style.width=hp+'%'
}
function hud(){
 const p=g.players[me],spec=modes[g.mode],t=g.time,next=72-t%72
 msg('clock',g.overtime?'OT':clock(Math.ceil(spec.max-t)))
 msg('goal','First to '+spec.goal);msg('cinder',g.score[0]);msg('current',g.score[1])
 msg('count',Math.ceil(next)+'s');$('tide').classList.toggle('warning',next<=12)
 msg('moveText',next<12?'Lifts swap':'Next tide')
 msg('crew',crewNames[p.team%2]);msg('hp',Math.ceil(p.hp))
 $('hpBar').style.width=p.hp+'%';$('hpBar').style.background=p.team%2?'#7ae9ff':'#ff8f58'
 msg('pockets',(p.kit.perk?'Carry':'Pockets')+'  '+p.pocket+'/'+(p.kit.perk?1:2)+'   ·   '+p.tags+' links')
 const a=sight(g,p),cursor=v.project(a.x,a.y,a.z)
 for(const k of ['aim','impact']){
  $(k).style.left=clamp(cursor.inside?cursor.x:.5,.29,.71)*100+'%'
  $(k).style.top=clamp(cursor.inside?cursor.y:.5,.26,.71)*100+'%'
 }
 $('aim').classList.toggle('on',!!a.who)
 $('impact').style.opacity=t-p.confirm<.126?'1':'0'
 $('wash').style.background=t-p.hit<.389?'radial-gradient(ellipse,transparent 46%,#ed603887)':''
 const moving=moveOption(g,p),m=p.kit.move?'Skim':'Spool'
 $('dash').classList.toggle('empty',!moving)
 $('dash').lastElementChild.textContent=p.cd>t?Math.ceil(p.cd-t)+'s':moving||m
 $('skill').lastElementChild.textContent=p.used===g.cycle?Math.ceil(next)+'s':p.kit.skill?'Print':'Railbird'
 $('skill').classList.toggle('empty',p.used===g.cycle)
 const o=context(g,p),using=o&&o.kind!=='switch'
 show('use',!!using);if(using)msg('use',o.text)
 const tuning=o?.kind==='switch'&&p.hp>0
 show('puzzle',tuning)
 if(tuning){
  const n=g.console[g.map.switches.indexOf(o.value)]
  const k=n+'/'+g.cycle
  if(k!==puzzle){
   puzzle=k
   const shape=['','◆','●','▲']
   $('puzzle').innerHTML='<small>Tune &nbsp; '+pattern(g).map((a,i)=>i<n?'✓':shape[a]).join(' ')+'</small><br>'+[1,2,3].map(i=>'<button aria-label="Tone '+i+'" data-act="tone" data-n="'+i+'">'+shape[i]+'</button>').join('')
  }
 }
 let hint=t<6&&mode===2?'◆ Ours  ·  ◇ Rivals  ·  × Contested':t<6?'Drag to move and look · Hold Chorus':t<11&&!p.kit.move?'Tap Ride beside a lift':''
 if(!tuning&&p.hp>0&&t>=6&&t<15&&!p.kit.skill&&g.cycle!==p.used)hint='Call Railbird for a movement refill'
 if(g.openUntil>t)hint='Middle walk · '+Math.ceil(g.openUntil-t)+'s'
 if(p.hp<=0||tuning)hint=''
 if(g.mode===3&&g.boarding>0)hint='Waiting for the other ferries'
 msg('tips',hint)
 show('returning',p.hp<=0);show('field',p.hp>0);show('aim',p.hp>0)
 if(!p.hp)msg('returning','Returning in '+Math.max(1,Math.ceil(p.until-t)))
 pins=0;spots=[]
 if(g.mode===3){
  const W=tide(t),R=Math.hypot(p.x,p.z),rem=g.players.filter(a=>!a.out),lost=R>W.r,need=R>W.next
  const dir=wrap(bearing(p,{x:0,z:0})-p.yaw)
  const arrow=Math.abs(dir)<.27?'↑':Math.abs(dir)>2.82?'↓':dir>0?'→':'←'
  msg('goal','Still in');msg('cinder',rem.length);msg('current',spec.n)
  msg('crew',p.name);msg('pockets','Repair '+p.repair+'  ·  Refills '+p.pocket)
  msg('order',g.boarding>0?'Ferry leaves in '+Math.ceil(g.boarding)+'s':lost?'Tide '+Math.ceil(p.tide)+'%  ·  '+arrow+' '+Math.ceil(R-W.r)+'m to dry ground':need?'Next line '+arrow+' '+Math.ceil(R-W.next)+'m':W.final?'Final platform':'Inside next line  ·  '+Math.ceil(W.next)+'m radius')
  msg('moveText',W.final?'Last hold':W.closing?'Closing':'Tide moves')
  msg('count',W.final?clock(Math.ceil(540-t)):Math.max(1,Math.ceil((W.closing?72:48)-t%72))+'s')
  $('tide').classList.toggle('warning',W.closing||lost)
  if(lost)$('wash').style.background='radial-gradient(ellipse,transparent 20%,#087bbaa8)'
  const item=nearestCase(g,p,25)
  if(item&&p.hp>0){
   const at=v.project(item.x,.957,item.z)
   if(at.inside&&at.y>.264&&dist(p,item)>2.47)showPin(at,'pin','CASE '+Math.ceil(dist(p,item))+'m')
   if(dist(p,item)<=2.47){
    const choices=offers(p,item.i),k='loot/'+item.i+'/'+p.kit.move+'/'+p.repair+'/'+p.pocket
    if(puzzle!==k){
     puzzle=k;const full=p.pocket+p.repair>=(p.kit.perk?1:2)
     $('puzzle').innerHTML='<small>Choose one'+(full?' · pockets full':'')+'</small><br>'+choices.map((s,j)=>'<button data-act="tone" data-n="'+(j+1)+'" '+(full&&['Repair','Refill'].includes(s)?'disabled':'')+' style="font-size:14px">'+s+'</button>').join('')
    }
    show('puzzle',true);msg('tips','')
    if(o?.kind==='case')show('use',false)
   }
  }
  if(p.hp<=0){
   const spectate=rem[0];msg('returning','Out · Watching '+(spectate?.name||'the finish'))
   show('puzzle',false);show('field',false);show('aim',false)
  }
 }
 if(g.mode!==3){
  const pack=near(g.items,p,22)
  if(pack&&dist(pack,p)>2.43){
   const at=v.project(pack.x,level(pack.x,pack.z,g.time)+1.006,pack.z)
   if(at.inside&&at.y>.31&&clear(g.map,p,pack))showPin(at,'tag','REFILL')
  }
 }
 if(g.mode===2){
  let text=''
  for(let i=0;i<3;i++){
   const f=g.flags[i],c=String.fromCharCode(65+i)
   const d=dist(p,f),near=d<(i===1?3:6.12)
   let state=f.contested?'×':f.team===p.team?'◆':f.team<0?'·':'◇'
   const at=v.project(f.x,level(f.x,f.z,t)+4.281,f.z)
   const side=wrap(bearing(p,f)-p.yaw)>0?'›':'‹'
   text+=c+state+(near?(f.contested?' Contested':f.hold>0?' '+Math.ceil(5-f.hold)+'s':' '+f.n):' '+Math.round(d)+'m'+(at.inside?'':side))+'   '
   if(at.inside&&d<116&&at.y>.26&&!near)showPin(at,'pin',c+' · '+f.n)
  }
  msg('order',text)
 }
 if(g.mode===1)msg('order',t<7?'Team Deathmatch':g.score[p.team]===g.score[1-p.team]?'Tied':g.score[p.team]>g.score[1-p.team]?'Leading':'Behind')
 if(g.mode===0){
  const dest=target(g),at=v.project(dest.x,dest.y+1.61,dest.z),d=dist(p,dest)
  const own=g.owner===p.team
  const label=g.contested?'Contested':g.owner>=0?(own?'Holding':'Rivals')+'  '+g.hold.toFixed(1)+' / 8 s':'Hold the relay · 8s'
  msg('order',label)
  if(d>3.12){
   if(at.inside&&Math.abs(at.x-.5)*innerWidth<71&&Math.abs(at.y-.5)*innerHeight<54)at.y=Math.max(.266,at.y-56/innerHeight)
   const edge=wrap(bearing(p,dest)-p.yaw)>0
   showPin(at.inside&&at.y>.245?at:{x:at.inside?.5:edge?.864:.135,y:at.inside?.288:.465},'pin',(at.inside?'':edge?'→ ':'← ')+'RELAY   '+Math.round(d)+'m')
  }
 }
 for(let q of g.players){
  if(p.out||q===p||q.hp===0||dist(p,q)>32||!clear(g.map,p,q))continue
  const rival=q.team!==p.team
  const h=v.project(q.x,q.y+2.14,q.z)
  if(h.inside&&h.y>.21&&h.y<.78)showPin(h,'tag'+(rival?' rival':''),(q.bot?'BOT ':'')+q.name,q.hp)
 }
 for(let i=pins;i<$('pins').children.length;i++)$('pins').children[i].hidden=true
 show('debug',settings.grid)
 if(settings.grid){
  const markers=g.map.pieces.filter(a=>a.kind!=='gap'&&dist(p,a)<32).map(a=>{
   const h=v.project(a.x,a.h*.65,a.z)
   return h.inside?'<b style="left:'+h.x*100+'%;top:'+h.y*100+'%">'+a.id+' '+Math.round(a.x)+','+Math.round(a.z)+'</b>':''
  }).join('')
  $('debug').innerHTML=markers+'<b style="top:80px;left:12px">X '+p.x.toFixed(1)+' Z '+p.z.toFixed(1)+'</b>'
 }
 cue()
}
function draw(now){
 const dt=Math.min(.139,Math.max(0,(now-last)*.001));last=now
 if(!document.hidden&&v&&screen!=='load'){
  if(screen==='home'&&!dialog){
   const p=g.players[0]
   g.time+=settings.quiet?0:dt
   v.show(g,0,settings.quiet?0:dt,true)
  }else if(screen==='game'&&(!dialog||connected)){
   if(connected){nav.advance(g,dt,dialog?{...blank(),yaw:g.players[me].yaw}:ctl.read(dt))}
   else {acc+=dt
   while(acc>=DT&&!g.end){
    const c=dialog?blank():ctl.read(DT)
    tick(g,{[me]:c});acc-=DT
    const p=g.players[me]
    if(p.hp===0)respawned=false
    else if(!respawned){ctl.clear();ctl.set(p.yaw);respawned=true}
   }
   }
   const viewing=g.mode===3&&g.players[me].out?g.players.find(a=>!a.out):null
   v.show(g,me,dt,false,viewing);hud()
   if(g.end)result()
  }
 }
 requestAnimationFrame(draw)
}
function fail(s){screen='load';dialog='';sync();show('loadBar',false);show('retry',true);msg('loadText',s)}
async function boot(){
 try{
  v=await gameView($('world'),()=>{$('loadBar').value++})
  save();msg('loadText','Checking the crossing');$('loadBar').value=14
  await document.fonts.ready
  nav.init();requestAnimationFrame(draw)
 }catch(e){
  console.error(e)
  fail('The hall could not open. Check the connection and WebGL 2 support, then retry.')
 }
}
boot()
