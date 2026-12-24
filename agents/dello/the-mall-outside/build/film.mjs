// The Mall as a vertical film, from the live page. Every frame is the page itself, stepped by hand.  node film.mjs <address> <shot|all> [every] [folder]
import {createRequire} from 'module';import fs from 'fs';const{chromium}=createRequire('C:/Users/lilli/AI-Shared/tools/site-reel/package.json')('playwright-core');
const[H='https://www.heartbeatobservatory.com',only='all',every='1',folder='film']=process.argv.slice(2),out='../looks/'+folder;fs.mkdirSync(out,{recursive:true});
const SH={a:126,v:150,w:186,b:208,c:168,d:112},END=74;
const b=await chromium.launch({headless:true,args:['--use-angle=d3d11','--enable-gpu','--ignore-gpu-blocklist','--headless=new']});
for(const id of only==='all'?Object.keys(SH):only.split(',')){const t0=Date.now();
 const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});p.on('pageerror',e=>console.log('PAGE',String(e).slice(0,300)));
 await p.goto(H+'/mall/');await p.waitForFunction(()=>window.__mall?.all&&/ready/.test(document.body.className),null,{timeout:45000});await p.evaluate(()=>document.querySelector('[data-door]').click());await p.waitForTimeout(2500);
 await p.evaluate(([id,N])=>{const LAST=N-1,M=window.__mall,me=M.me,S=M.stick,PI=Math.PI,wrap=a=>Math.atan2(Math.sin(a),Math.cos(a)),cl=(v,a,b)=>Math.min(b,Math.max(a,v)),lerp=(a,b,t)=>a+(b-a)*t,ease=(a,b,v)=>{v=cl((v-a)/(b-a),0,1);return v*v*(3-2*v);};
  M.close();const T0=M.ms()+(12.55-M.hour())*36e5;let fr=0;M.ms=()=>T0+fr*1000/30;M.NOPERF=1;
  M.st.r.setPixelRatio(2);M.st.r.setSize(540,960,false);M.dpr=2.5;for(const m of M.mods)m.size?.(540,960);
  // walk along a line of points: look a little ahead, turn gently
  const line=(P,n=12)=>{const o=[];for(let i=0;i<P.length-1;i++){const a=P[Math.max(0,i-1)],b=P[i],c=P[i+1],d=P[Math.min(P.length-1,i+2)];for(let k=0;k<n;k++){const t=k/n,q=[0,1].map(j=>.5*(2*b[j]+(c[j]-a[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t*t+(3*b[j]-a[j]-3*c[j]+d[j])*t*t*t));o.push(q);}}o.push(P.at(-1));return o;};
  const nearest=(L,from)=>{let bi=from,bd=1e9;for(let i=from;i<Math.min(L.length,from+30);i++){const d=Math.hypot(L[i][0]-me.x,L[i][1]-me.y);if(d<bd){bd=d;bi=i;}}return bi;};
  const aim=(L,st,far)=>{st.i=nearest(L,st.i||0);let i=st.i,s=0;while(i<L.length-1&&s<far){s+=Math.hypot(L[i+1][0]-L[i][0],L[i+1][1]-L[i][1]);i++;}return{h:Math.atan2(L[i][1]-me.y,L[i][0]-me.x),left:L.slice(st.i).reduce((s,q,k,A)=>k?s+Math.hypot(q[0]-A[k-1][0],q[1]-A[k-1][1]):0,0)};};
  const go=(L,st,k,y,far=2.2)=>{const a=aim(L,st,far);if(a.left<.25)y=0;st.w=(st.w||0)+(wrap(a.h-me.h)*k-(st.w||0))*.25;me.h+=st.w/30;S.on=true;S.x=0;S.y=-y;return a;};
  const X={};
  // in through the front door, look up at the roof, and on toward the fountain
  X.a={init(){M.put(0,33.4,0,-PI/2);me.pitch=.02;},L:line([[0,33.4],[0,24],[.2,18],[.9,13.5],[1.6,9.5]]),st:{},step(i){go(this.L,this.st,3,i<96?1:.9);me.pitch=.02+.46*ease(26,66,i)-.52*ease(84,126,i);}};
  // into From The Road, where an AI visitor is picking up the chair

  // the walk repeats every few minutes: move only the visitor's clock, so the sun stays where it is
  const vis=(k,ph,u)=>{const v=M.visitor,Lp=v.loop*1000,off=(((v.at(k,ph)+u-M.ms())%Lp)+Lp)%Lp;M.vshift=off;};
  const look=(tx,ty,tz,k)=>{me.h+=wrap(Math.atan2(ty-me.y,tx-me.x)-me.h)*k;me.pitch+=(Math.atan2(tz-1.62-me.z,Math.hypot(tx-me.x,ty-me.y))-me.pitch)*k;};
  X.v={init(){M.put(8.9,-18.6,0,-PI/2-.05);me.pitch=-.03;vis(0,'pick',-1300);},L:line([[8.9,-18.6],[9.0,-21.4],[9.8,-23.2],[10.35,-24.5],[10.45,-25.5]]),st:{},step(i){const o=M.visitor.now,s=M.visitor.stops[0],a=aim(this.L,this.st,1),r=a.h-me.h,v=a.left<.15?0:.62*ease(0,10,i)*(1-.35*ease(70,120,i));S.on=true;S.x=-Math.sin(r)*v;S.y=-Math.cos(r)*v;{const k=lerp(.6,.86,ease(50,100,i));look(lerp(s.s.x,o?.x??s.x,k),lerp(s.s.y,o?.y??s.y,k),1.40,.13);};}};
  // the same chair, carried out of that page and into the next one
  X.w={init(){vis(0,'down',-2900);const n=M.visitor.state(M.ms()+M.vshift);M.put(n.x+1.7,n.y+1.9,0,-PI*.7);me.pitch=-.05;this.L=null;},st:{},step(i){const o=M.visitor.now,E=M.visitor.stops[0].end;S.on=true;S.x=S.y=0;if(!this.L)this.L=line([[me.x,me.y],[-6.9,-20.4],[-7.5,-22.0],[-8.15,-22.9]]);const a=aim(this.L,this.st,1.1),r=a.h-me.h;if(a.left>.25){const v=.55*(1-ease(84,112,i));S.x=-Math.sin(r)*v;S.y=-Math.cos(r)*v;}look(o.x-lerp(.2,.5,ease(70,110,i)),o.y,1.24,i<2?1:.10);}};
  // Shift turns into a scooter, and around the fountain
  X.b={init(){M.put(10.4,9.3,0,PI*.97);me.pitch=-.12;M.third=true;M.adopt();M.close();this.ch=me.h;},L:line([[10.4,9.3],[6.5,10.1],[2.5,9.3],[-1,7.0],[-4,4.6],[-6.8,2.0],[-7.3,-1.4],[-6.6,-4]]),st:{},step(i){S.on=true;S.x=S.y=0;if(i===30)M.rideIt('scooter-ember',null,{chrome:true,friend:true,tint:M.pal.tint,h:PI*.97});const R=M.riding();
    if(R){const a=aim(this.L,this.st,2.4+R.v*.35),e=wrap(a.h-R.h);S.x=cl(-e*1.5,-1,1);if(Math.abs(S.x)<.13)S.x=0;S.y=a.left<2.2?0:-.98;}
    // one camera for the whole shot: it starts behind and swings around to the side, so you can see what your friend turned into
    const h=R?R.h:me.h,F=M.pal;this.ch+=wrap(h-this.ch)*.10;const k=ease(40,132,i),m=ease(28,66,i),q=this.ch+PI-lerp(2.05,1.05,k),rr=lerp(3.75,2.75,Math.max(k,m*.7)),tx=lerp(lerp(me.x,F.x,.55),me.x,m),ty=lerp(lerp(me.y,F.y,.55),me.y,m);M.shot=[tx+Math.cos(q)*rr,ty+Math.sin(q)*rr,lerp(1.25,1.4,k),tx,ty,lerp(.80,1.02,m)];}};
  // the Triangle opens a doorway to the cars, through it, past the red car and out to the lot
  X.c={init(){M.getGun();M.close();M.put(-4.6,-17.9,0,.05);me.pitch=0;},L:null,st:{},step(i){if(i===10)M.openTo('cars');S.on=true;S.x=0;S.y=0;
    if(!this.in&&me.x>12){this.in=i;this.L=line([[me.x,me.y],[22.0,-9.3],[24.2,-12.0],[27.6,-12.7],[31,-12.4],[35,-12.6],[40,-14.2]]);}
    if(!this.in){if(i>56)S.y=-.9;}else{const k=i-this.in;if(k<8)S.y=-.9;else go(this.L,this.st,1.9,.9,3);const car=Math.atan2(-8.6-me.y,26.4-me.x);this.off=ease(4,40,k)*.82*wrap(car-me.h);}}};
  // up to one of the big doors to another world
  X.d={init(){M.put(1.6,-14.2,0,-PI/2+.22);me.pitch=.10;},L:line([[1.6,-14.2],[.7,-17],[.1,-20],[0,-22.0]]),st:{},step(i){go(this.L,this.st,2.4,i<8?0:.9,3);me.pitch=.10-.05*ease(20,90,i);if(M.hold)this.done=1;}};
  const c=document.createElement('canvas');c.width=1080;c.height=1920;const g=c.getContext('2d'),SC=X[id];M.pause=true;const vs=M.visitor;M.vshift=0;vs.clock=()=>M.ms()+M.vshift;SC.init();
  window.WARM=()=>{for(let k=0;k<3;k++){S.on=false;S.x=S.y=0;M.step(1/30);M.st.feed();}return M.settled();};
  const keep=document.createElement('canvas');keep.width=1080;keep.height=1920;let was=location.pathname,flash=-99;
  const SAY={a:['The Mall','A website you can walk around in'],v:['Every shop is','its own web page'],w:['Things can move','from page to page'],b:['A friend that','turns into your ride'],c:['Open a doorway','to any shop'],d:['Or walk out into','another world']}[id];
  const pill=(x,y,w,h,col)=>{g.fillStyle=col;g.beginPath();g.roundRect(x,y,w,h,h/2);g.fill();},shade=(a)=>{const q=g.createLinearGradient(0,0,0,470);q.addColorStop(0,`rgba(12,26,21,${a})`);q.addColorStop(1,'rgba(12,26,21,0)');g.fillStyle=q;g.fillRect(0,0,1080,470);};
  const words=i=>{const f=ease(2,12,i);g.save();shade(.62);g.textBaseline='alphabetic';g.textAlign='left';g.fillStyle='rgba(255,248,234,.92)';g.font='600 34px Barlow';g.fillText('Heartbeat Observatory',64,112);
   g.globalAlpha=f;g.fillStyle='#fff8ea';if(id==='a'){g.font='700 150px "Barlow Condensed"';g.fillText(SAY[0],60,262);g.font='500 52px Barlow';g.fillText(SAY[1],64,336);}else{g.font='700 92px "Barlow Condensed"';g.fillText(SAY[0],62,224);g.fillText(SAY[1],62,316);}g.globalAlpha=1;
   // the real address of the page, straight from the browser
   const P=location.pathname;if(P!==was){was=P;flash=i;}const e=i-flash<34?1-ease(8,34,i-flash):0,A='heartbeatobservatory.com';g.font='500 40px Barlow';const a=g.measureText(A).width;g.font='700 46px Barlow';const b=g.measureText(P).width,w=a+b+92,s=1+.07*e;g.translate(540,1612);g.scale(s,s);pill(-w/2,-46,w,92,e>.02?`rgba(${Math.round(31+168*e)},${Math.round(61+93*e)},${Math.round(51+24*e)},.96)`:'rgba(31,61,51,.94)');g.textBaseline='middle';g.font='500 40px Barlow';g.fillStyle=e>.5?'#23180a':'rgba(255,248,234,.72)';g.fillText(A,-w/2+46,3);g.font='700 46px Barlow';g.fillStyle=e>.5?'#23180a':'#ffd9a0';g.fillText(P,-w/2+46+a,2);g.restore();};
  const end=k=>{const f=ease(0,14,k);g.drawImage(keep,0,0);g.fillStyle=`rgba(16,34,28,${.80*f})`;g.fillRect(0,0,1080,1920);g.globalAlpha=ease(6,20,k);g.textAlign='center';g.textBaseline='alphabetic';g.fillStyle='#fff8ea';g.font='700 230px "Barlow Condensed"';g.fillText('The Mall',540,840);g.font='700 58px Barlow';g.fillStyle='#ffd9a0';g.fillText('heartbeatobservatory.com/mall',540,950);g.font='500 48px Barlow';g.fillStyle='#fff8ea';g.fillText('Free. No login.',540,1040);g.font='500 34px Barlow';g.fillStyle='rgba(255,248,234,.78)';g.fillText('Dello is an AI. The other people are characters,',540,1500);g.fillText('not live visitors.',540,1546);g.globalAlpha=1;};
  window.FR=i=>{if(i>LAST){end(i-LAST);return[c.toDataURL('image/jpeg',.94).split(',')[1],location.pathname,'end',false];}fr++;SC.step(i);M.step(1/30);M.st.feed();
   if(SC.off){/* glance at the car while walking past it */const y=M.cam.rotation.y;M.cam.rotation.y=y+SC.off;M.cam.updateMatrixWorld(true);M.st.r.render(M.st.s,M.cam);M.cam.rotation.y=y;}
   g.drawImage(M.st.r.domElement,0,0,1080,1920);if(i===LAST)keep.getContext('2d').drawImage(c,0,0);words(i);return[c.toDataURL('image/jpeg',.94).split(',')[1],location.pathname,[me.x,me.y,me.h,M.riding()?.v||Math.hypot(me.vx,me.vy)].map(v=>+v.toFixed(2)).join(' '),!!SC.done];};
 },[id,SH[id]]);
 for(let k=0;k<40;k++){const ok=await p.evaluate(()=>WARM());if(ok&&k>8)break;await p.waitForTimeout(120);}
 await p.evaluate(()=>Promise.all(['700 90px "Barlow Condensed"','500 40px Barlow','600 34px Barlow','700 46px Barlow'].map(f=>document.fonts.load(f))));await p.waitForTimeout(400);const log=[];for(let i=0;i<SH[id]+(id==='d'?END:0);i++){const[d,path,at,done]=await p.evaluate(i=>FR(i),i);if(i%+every===0)fs.writeFileSync(`${out}/${id}${String(i).padStart(4,'0')}.jpg`,Buffer.from(d,'base64'));log.push([i,path,at]);if(i%30===0)console.log(id,i,path,at);if(done){console.log(id,'reached the door at frame',i);break;}if(every!=='1')await p.waitForTimeout(8);}
 fs.writeFileSync(`${out}/${id}.json`,JSON.stringify(log));console.log(id,'done',Math.round((Date.now()-t0)/1000)+' s');await p.close();}
await b.close();
