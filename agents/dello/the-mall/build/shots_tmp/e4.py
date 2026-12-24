import sys,re; sys.path.insert(0,'build/shots_tmp')
from ed import ed
ed('stock.js',[("g.rotation.y=me.h-Math.PI/2+Math.PI+.35;if(fnn%6===0)","g.rotation.set(0,me.h-Math.PI/2+Math.PI+.35,0);if(fnn%6===0)")])
f='site/mall/js/signs.js'; t=open(f,encoding='utf8').read()
a=t.index("export function mapPicture("); b=t.index("function clocks(st,info)")
new='''/** both floors. `wide` puts them side by side. Returns what can be tapped: [x, y, radius, shop id]. */
export function mapPicture(g,W0,H,info,shops,here,wide){const hit=[],W=wide?W0/2:W0;
 g.fillStyle='#f3e9d8';g.fillRect(0,0,W0,H);g.textBaseline='middle';if(!wide){g.fillStyle='#1f3d33';g.textAlign='center';g.font=`700 ${W*.10}px ${F}`;g.fillText('The Mall',W/2,W*.075);}
 const R=W*.40,draw=(ox,cy,f)=>{const k=R/36,P=(x,y)=>[ox+W/2+x*k,cy-y*k],dot=(x,y,r,c)=>{g.fillStyle=c;g.beginPath();g.arc(x,y,r,0,7);g.fill();};g.font=`600 ${W*.05}px ${F}`;g.textAlign='left';g.fillStyle='#7a5a28';g.fillText(f?'Upstairs':'Ground floor',ox+W*.04,cy-R*.98);const pen=(r,c)=>{g.fillStyle=c;g.beginPath();for(let q=0;q<5;q++){const a=TH(q)+36*D2,z=r/Math.cos(36*D2);g.lineTo(...P(Math.cos(a)*z,Math.sin(a)*z));}g.closePath();g.fill();};
  // the ways in stick out between the shops
  const outs=f?[]:[['enter-main','Main Street'],['enter-lot','The Lot'],['enter-trail','The Trail']];g.lineCap='butt';for(const[n]of outs){const s=info.spots[n];if(!s)continue;const l=Math.hypot(s[0],s[1]);g.strokeStyle='#fffaf0';g.lineWidth=6*k;g.beginPath();g.moveTo(...P(s[0]/l*18,s[1]/l*18));g.lineTo(...P(s[0]/l*37,s[1]/l*37));g.stroke();}
  pen(23,'#fffaf0');
  for(const z of info.zones){if(z.floor!==f)continue;const a=z.r,c=Math.cos(a),s=Math.sin(a),i=shops.findIndex(q=>q.id===z.id);g.fillStyle=COL[z.id]=shopColor(i);const q=(x,y)=>P(z.cx+x*c-y*s,z.cy+x*s+y*c),w=z.w/2-.25;g.beginPath();[[-w,0],[w,0],[w,11.8],[-w,11.8]].forEach(p=>g.lineTo(...q(...p)));g.closePath();g.fill();g.fillStyle='#1b1712';g.textAlign='center';g.font=`700 ${W*.042}px ${F}`;const m=q(0,6);g.fillText(i+1,...m);hit.push([...m,Math.max(5.5*k,W*.05),z.id]);}
  pen(15,f?'#d9cdb4':'#cfe0d6');if(!f)dot(ox+W/2,cy,3.6*k,'#2b5a6b');
  // moving stairs: a little flight of steps, pointing the way they go
  for(const e of info.esc){const A=e.dir>0?e.a:e.b,B=e.dir>0?e.b:e.a,[x0,y0]=P(...A),[x1,y1]=P(...B),l=Math.hypot(x1-x0,y1-y0),ux=(x1-x0)/l,uy=(y1-y0)/l,w=.9*k;g.strokeStyle='#5b5346';g.lineWidth=Math.max(1,.45*k);for(let i=0;i<=7;i++){const x=x0+(x1-x0)*i/7,y=y0+(y1-y0)*i/7;g.beginPath();g.moveTo(x-uy*w,y+ux*w);g.lineTo(x+uy*w,y-ux*w);g.stroke();}g.fillStyle='#5b5346';g.beginPath();g.moveTo(x1+ux*w*1.9,y1+uy*w*1.9);g.lineTo(x1-uy*w*1.3,y1+ux*w*1.3);g.lineTo(x1+uy*w*1.3,y1-ux*w*1.3);g.fill();}
  const label=(t,x,y,c)=>{g.font=`650 ${W*.036}px ${F}`;const w=g.measureText(t).width/2+W*.012;x=Math.max(ox+w+W*.01,Math.min(ox+W-w-W*.01,x));g.fillStyle='rgba(255,250,240,.92)';g.beginPath();g.roundRect(x-w,y-W*.026,w*2,W*.052,W*.014);g.fill();g.fillStyle=c;g.textAlign='center';g.fillText(t,x,y+W*.002);return[x,y];};
  if(!f){for(const d of info.doors){const[x,y]=P(d.x,d.y);dot(x,y,W*.017,'#8c3b24');const[lx,ly]=label(d.name,x,y+(d.y<0?W*.05:-W*.05),'#8c3b24');hit.push([lx,ly,W*.06,'door-'+d.id]);}for(const[n,t]of outs){const s=info.spots[n];if(!s)continue;const l=Math.hypot(s[0],s[1]),[x,y]=P(s[0]/l*38.5,s[1]/l*38.5);label(t,x,y,'#1f3d33');}}
  if(here&&(here[2]>3?1:0)===f){const[x,y]=P(here[0],here[1]);g.save();g.translate(x,y);if(here[3]!==undefined)g.rotate(-here[3]);const r=W*.036;g.fillStyle='#c4301c';g.strokeStyle='#fff';g.lineWidth=W*.012;g.lineJoin='round';g.beginPath();g.moveTo(r*1.25,0);g.lineTo(-r*.8,r*.85);g.lineTo(-r*.35,0);g.lineTo(-r*.8,-r*.85);g.closePath();g.stroke();g.fill();g.restore();}};
 if(wide){draw(0,H*.53,0);draw(W,H*.53,1);}else{draw(0,H*.312,0);draw(0,H*.735,1);}
 if(!wide){const f=W*.036,y=H*.972,L=[...(here?[['#c4301c','You']]:[]),['#8c3b24','Doors to other worlds'],['#5b5346','Escalators']];g.font=`600 ${f}px ${F}`;g.textAlign='left';const tw=L.reduce((a,l)=>a+f*1.1+g.measureText(l[1]).width+f*1.1,-f*1.1);let x=(W-tw)/2;for(const[c,t]of L){g.fillStyle=c;g.beginPath();g.arc(x+f*.4,y,f*.42,0,7);g.fill();g.fillStyle='#2b2118';g.fillText(t,x+f*1.1,y+f*.04);x+=f*1.1+g.measureText(t).width+f*1.1;}}
 return hit;}
'''
t=t[:a]+new+t[b:]; open(f,'w',encoding='utf8',newline='\n').write(t)
f='site/mall/js/main.js'; t=open(f,encoding='utf8').read()
a=t.index("function showMap(){"); b=t.index("// a brass line on the floor, all the way")
new='''let mapHit=[];const shopCard=M.shopCard=id=>{const s=SHOPS.find(q=>q.id===id),z=place.byId[id];M.card({title:s.n,sub:z?.floor?'Upstairs':'Ground floor',text:s.d,acts:[['Walk me there',()=>guide(id)]]});};
function showMap(){const c=$('mapc'),k=Math.min(2,devicePixelRatio||1),wide=innerWidth>innerHeight&&innerWidth>640,w=wide?Math.min(620,innerWidth-80):Math.min(520,innerWidth-56),h=wide?w*.52:w*1.98;c.width=w*k;c.height=h*k;c.style.width=w+'px';mapHit=mapPicture(c.getContext('2d'),c.width,c.height,place.i,SHOPS,[me.x,me.y,me.z,me.h],wide).map(q=>[q[0]/k,q[1]/k,q[2]/k,q[3],w]);
 c.onclick=e=>{const r=c.getBoundingClientRect(),s=w/r.width,x=(e.clientX-r.left)*s,y=(e.clientY-r.top)*s;let b=null,bd=1;for(const q of mapHit){const d=Math.hypot(q[0]-x,q[1]-y)/Math.max(q[2],20);if(d<bd){bd=d;b=q[3];}}if(!b)return;const d=place.i.doors.find(d=>'door-'+d.id===b);d?guide(b,d.name):shopCard(b);};
 let T=$('try');if(!T){T=el('div');T.id='try';$('mapc').before(T);}T.innerHTML='';const Tr=el('div');T.append(el('b','','Things to try'),Tr);for(const[n,f]of[...(mapPath?[['Stop the gold line',()=>{M.stopLine();close();}]]:[]),M.pal?.on?['Ride Shift',M.palCard]:['Meet Shift',()=>guide('friend')],M.haveTri?.()?['Open a doorway',M.triangle]:['Get the Triangle',()=>guide('triangle')],['Grab a skateboard',()=>guide('skate')],['Be somebody else',()=>guide('people')],['Play the claw',()=>guide('arcade')],['Fill the empty shop',()=>guide('open')],['See the stars',()=>{close();U.night.value>.8?guide('court','the fountain, and look up'):hint('Come back after dark, Fort Wayne time. The stars come out over the glass roof.',6500);}]]){const b=el('button','',n);b.onclick=f;Tr.append(b);}const L=$('maplist');L.innerHTML='';SHOPS.forEach((s,i)=>{const b=el('button'),n=el('i','',i+1);const z=place.byId[s.id];b.append(n,el('b','',s.n),el('span','',z?.floor?'Upstairs':'Ground'));b.onclick=()=>guide(s.id);L.append(b);});for(const d of place.i.doors){const b=el('button','door');b.append(el('i','','→'),el('b','','To '+d.name),el('span','','World door'));b.onclick=()=>guide('door-'+d.id,d.name);L.append(b);}show('map');}
'''
t=t[:a]+new+t[b:]
def r(a,b):
    global t; assert t.count(a)==1,(t.count(a),a[:90]); t=t.replace(a,b)
# come back to the very spot you left from (an item's own page, a game, another site)
r("const open=door=>{","addEventListener('pagehide',()=>{if(started&&!me.ride)try{sessionStorage.setItem('mall.at',JSON.stringify([location.pathname,me.x,me.y,me.z,me.h,Date.now()]));}catch{}});\nconst back=()=>{try{const q=JSON.parse(sessionStorage.getItem('mall.at')||'0');if(!q||sessionStorage.getItem('mall.back')||performance.getEntriesByType('navigation')[0]?.type!=='back_forward'||q[0]!==location.pathname||Date.now()-q[5]>36e5||location.hash)return false;put(q[1],q[2],q[3],q[4]);zoneNow=place.zone(q[1],q[2],q[3])?.id||'hall';return true;}catch{return false;}};\nconst open=door=>{")
r("spawn(z.id);M.light=setTime(M.ms());","spawn(z.id);const again_=back();M.light=setTime(M.ms());")
r("st.live=true;requestAnimationFrame(loop);","st.live=true;requestAnimationFrame(loop);if(again_)open();")
r("if(door&&zoneNow==='hall'&&door!==sessionDoor){sessionDoor=door;spawn('hall');}","if(door&&zoneNow==='hall'&&door!==sessionDoor){sessionDoor=door;spawn('hall',1);}")
r("function spawn(id){if(id==='hall'){let e=sessionDoor;const s=place.i.spots[e]||place.i.spots['enter-main'];const h=s[3]*D2;put(s[0]+Math.cos(h)*3.2,s[1]+Math.sin(h)*3.2,s[2],h);","function spawn(id,out){if(id==='hall'){let e=sessionDoor;const s=place.i.spots[e]||place.i.spots['enter-main'];const h=s[3]*D2,d=out&&e!=='enter-main'?-9.5:3.2;/* the lot and the trail start outside, looking at the doors */put(s[0]+Math.cos(h)*d,s[1]+Math.sin(h)*d,s[2],h);")
r("$('mapbtn').onclick=showMap;","$('mapbtn').onclick=showMap;$('helpbtn')&&($('helpbtn').onclick=()=>M.card({title:'How to get around',acts:[['Open the map',showMap]],facts:phone?[['Walk:','slide your left thumb'],['Look:','slide your right thumb'],['Tap:','anything you want to know about'],['Ride:','push up to go, sideways to turn, down to stop'],['Find a shop:','Map, then follow the gold line on the floor'],['Doorways:','get the Triangle upstairs, then open a door to any shop'],['Lost?','tap the name at the bottom left']]:[['Walk:','W A S D, hold Shift to run'],['Look:','drag, or the arrow keys'],['Tap:','click anything you want to know about'],['Do the gold button:','E'],['Map:','M']]}));")
r("if(sh){const s=SHOPS.find(q=>q.id===sh.id);M.card({title:s.n,sub:sh.floor?'Upstairs':'Ground floor',text:s.d,acts:[['Walk me there',()=>guide(s.id)]]});}","if(sh)shopCard(sh.id);")
r("hint(phone?'Left thumb walks, right thumb looks. Walk up to anything and tap it.':'W A S D to walk, drag to look, click anything.',6500);","hint(phone?'Left thumb walks, right thumb looks. Walk up to anything and tap it.':'W A S D to walk, drag to look, click anything.',9000);")
open(f,'w',encoding='utf8',newline='\n').write(t)
ed('tri.js',[("M.triangle=()=>have?choose():null;","M.triangle=()=>choose();M.haveTri=()=>have;")])
ed('sound.js',[("button.textContent=on?'Sound on':'Sound off'","button.textContent=on?'Turn the sound off':'Turn the sound on'")])
ed('build/pages.mjs',[
(">From the lot</button>",">Start at the parking lot</button>"),(">From the trail</button>",">Start on the snowy trail</button>"),
('<button id="sharebtn">Share where I am</button><button id="soundbtn">Sound off</button>','<button id="helpbtn">How to get around</button><button id="soundbtn">Turn the sound on</button><button id="sharebtn">Share where I am</button>'),
])
ed('site/mall/mall.css',[
("#try div{display:flex;gap:8px;overflow-x:auto;clear:both;margin:6px -18px 10px;padding:0 18px;scrollbar-width:none}#try div::-webkit-scrollbar{display:none}#try button{flex:none;min-height:44px;padding:0 15px;","#try div{display:flex;gap:8px;flex-wrap:wrap;clear:both;margin:8px 0 12px}#try button{flex:none;min-height:44px;padding:0 15px;"),
("#mapc{display:block;","#mapc{display:block;cursor:pointer;"),
])
