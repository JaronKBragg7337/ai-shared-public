import sys; sys.path.insert(0,'build/shots_tmp')
from ed import ed
ed('rides.js',[
("w=pal.meet;let tx=me.x+Math.cos(side)*far,ty=me.y+Math.sin(side)*far,rem=","w=pal.meet;/* somewhere it can stand and you can see it: not in a counter, not behind a wall */if(!w&&(pal.ck=(pal.ck||0)+1)%9===1){const at=[me.x,me.y,me.z],ok=(a,k)=>{const q=[me.x+Math.cos(side+a)*far*k,me.y+Math.sin(side+a)*far*k,me.z];return!place.blocked(q[0],q[1],me.z+.3)&&place.open(at,q,.22);};let f=null;if(!place.onEsc(me.x,me.y,me.z)){for(const q of[[0,1],[-.6,1],[.55,.8],[-1.1,.8],[0,.6],[-.5,.55],[1.4,.7],[-1.8,.7],[PI,.6]])if(ok(...q)){f=q;break;}pal.lost=place.open(at,[pal.x,pal.y,me.z],.1)?0:(pal.lost||0)+1;}pal.da=f?f[0]:0;pal.dk=f?f[1]:1;}const sd=side+(w?0:pal.da||0),fk=w?1:pal.dk||1;let tx=me.x+Math.cos(sd)*far*fk,ty=me.y+Math.sin(sd)*far*fk;if(!w&&pal.lost>16){pal.lost=0;[pal.x,pal.y]=place.free(tx,ty,me.z,.2);pal.z=me.z;pal.sq=1;M.sfx?.('pop',.35);}let rem="),
])
ed('stock.js',[
# what is right in front of you, even at your feet
("const a=(dx*fx+dy*fy+dz*fz)/(d+1e-3);if(a<.80)continue;const q=(1-a)*7+d*.35;","let a=(dx*fx+dy*fy+dz*fz)/(d+1e-3);/* close by, what counts is where you face, not whether you look down at it */const d2=Math.hypot(dx,dy),fl=(dx*Math.cos(me.h)+dy*Math.sin(me.h))/(d2+.01);let q=a<.80?1e9:(1-a)*7+d*.35;if(d2<1.15+e.R*.5&&(fl>.62||d2<.42))q=Math.min(q,(1-(d2<.42?.9:fl))*6+d2*.4+.75);if(q>50)continue;"),
# you see where it lands
("all.push(stand(m));save();","const o=stand(m);all.push(o);o.d=0;show(o);o.fall={t:0,k:h.k,p:h.v.g.position.clone(),r:h.v.g.rotation.y};M.glance?.(x,y,me.z+it.size[2]*.5);save();"),
("hold=null;h.v.free();M.sfx?.('down',.7);const m=","hold=null;const m="),
("if(st2.length>24)","h.v.free();if(st2.length>24)"),
("  late(dt){// what is right in front of you?","  late(dt){for(const e of all)if(e.fall&&e.v){const f=e.fall;f.t=Math.min(1,f.t+dt*2.3);const u=f.t,k=u<.72?(u/.72)**2:1-Math.sin((u-.72)/.28*Math.PI)*.045,g=e.v.g;g.position.lerpVectors(f.p,V.set(e.x,e.z,-e.y),k);g.scale.setScalar(lerp(f.k,e.k||1,Math.min(1,u/.72)));g.rotation.y=lerp(f.r,e.h+Math.round((f.r-e.h)/6.2832)*6.2832,Math.min(1,u/.72));if(u>.70&&!f.s){f.s=1;M.sfx?.('down',.7);}if(u>=1){g.position.set(e.x,e.z,-e.y);g.scale.setScalar(e.k||1);g.rotation.y=e.h;e.fall=null;blobDirty=true;}}\n   // what is right in front of you?"),
("if(it.kind==='link')o.push(['Who made this?',()=>card(it.id,near),2]);","if(it.kind==='link')return[['Who made this?',()=>card(it.id,near),2]];"),
])
ed('crew.js',[
("const NAMES=['Ada','Bram','Cleo','Dov','Esme','Finn','Goldie','Hank','Iris','Juno']","const NAMES=['Robin','Quinn','Marlo','Remy','Ellis','Sage','Sunny','Rowan','Wren','Juno']"),
("hide=Math.abs((q.z||0)-M.me.z)<1.5","hide=Math.abs((q.z||0)-M.me.z)<1.5") if False else ("b.mesh.visible=!hide;}let l=","b.mesh.visible=!hide;}else if(key==='me')b.mesh.visible=!(M.close_&&!M.shot);let l="),
("const say=o=>{const j=JOB[o.job],","const say=o=>{M.turn(Math.atan2(o.y-me.y,o.x-me.x));const j=JOB[o.job],"),
("text:'“'+j[2]+'”',","text:'“'+j[2]+'” Everybody on the crew melts into a new job every six hours.',"),
("facts:[['Before this',JOB[o.was][0]],['Up next',JOB[o.next][0]],['Changes in',when]]","facts:[['Last job:',JOB[o.was][0]],['Next job:',JOB[o.next][0]+', in '+when]]"),
("const q=near.find(q=>q.d<2.2+(M.third?2.5:0)&&(q.crew||q.cast));","/* the one you are looking at, not just the closest */let q=null,bs=.62;const cc=Math.cos(me.h),ss=Math.sin(me.h);for(const p of near){if(!(p.crew||p.cast))continue;const x=p.o.x-me.x,y=p.o.y-me.y,d=Math.hypot(x,y);if(d>2.9||Math.abs(p.o.z-me.z)>1.5)continue;const f=(x*cc+y*ss)/(d+.01)-d*.04;if(f>bs){bs=f;q=p;}}"),
("if(q?.cast)o.push(['Become them',()=>become(q.cast.body),2]);","if(q?.cast&&q.cast.body!==me.body)o.push(['Be the '+who(q.cast.body),()=>become(q.cast.body),2]);"),
(" function castCard(c){M.card({title:'Walk as this person',"," function castCard(c){const n=who(c.body);M.card({title:n[0].toUpperCase()+n.slice(1),sub:'Walk as this person',"),
("acts:[['Become them',()=>","acts:[['Be the '+n,()=>"),
(" // ---- Casting\n"," // ---- Casting\n const who=b=>(M.items?.['person-'+b]?.name||{crew_guard:'Door guard',crew_cook:'Cook'}[b]||'one').toLowerCase();\n"),
("That one drives. Well, it is parked. The big trucks are out the back door, on the lot.","Pick one up. I mean it, it shrinks to fit your hands. The big trucks are out the back door, on the lot."),
])
ed('tri.js',[
("b.onclick=()=>{pick=s;M.close();M.hint('Aim at the floor and shoot.');M.hud();};","b.onclick=()=>{pick=s;mt=0;M.close();M.hint('The doorway will open where the floor glows. Turn to move it.');M.hud();};"),
("const aim=()=>{const p=me.pitch;let d=clamp(p<-.12?1.6/Math.tan(-p):4.2,2.1,6);for(;d>1.2;d-=.25){const x=me.x+Math.cos(me.h)*d,y=me.y+Math.sin(me.h)*d;if(M.clear({x:me.x,y:me.z+1.2,z:-me.y},{x,y,z:me.z+1})&&flat(x,y,me.z,me.h))return[x,y,me.z,me.h];}return null;};",
 "// where you look first; if there is no room there, the closest place that has some\n const spotFor=(h,d0,d1)=>{const ok=d=>{const x=me.x+Math.cos(h)*d,y=me.y+Math.sin(h)*d;return M.clear({x:me.x,y:me.z+1.2,z:-me.y},{x,y,z:me.z+1})&&place.open([me.x,me.y,me.z],[x,y,me.z],.2)&&flat(x,y,me.z,h)?[x,y,me.z,h]:null;};for(let d=d0;d>1.7;d-=.25){const q=ok(d);if(q)return q;}for(let d=d0+.25;d<d1;d+=.3){const q=ok(d);if(q)return q;}return null;};\n const aim=()=>{const p=me.pitch,d=clamp(p<-.12?1.6/Math.tan(-p):4.2,me.ride?3.2:2.1,6);for(const a of[0,.25,-.25,.5,-.5,.8,-.8,1.1,-1.1,1.5,-1.5,1.9,-1.9,2.4,-2.4,PI]){const q=spotFor(me.h+a,d,7);if(q)return q;}return null;};\n // a soft glow on the floor shows where it will open\n const mark=new THREE.Mesh(new THREE.PlaneGeometry(1,1).rotateX(-PI/2),new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,uniforms:{a:{value:0},tm:U.time},vertexShader:'varying vec2 u;void main(){u=uv*2.-1.;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec2 u;uniform float a,tm;void main(){float y=abs(u.y),x=abs(u.x),w=smoothstep(1.,.90,x),l=smoothstep(.16,.03,y)*w,g=pow(max(1.-y,0.),2.4)*smoothstep(1.,.6,x)*.30;float p=.75+.25*sin(tm*5.+u.x*4.);gl_FragColor=vec4(vec3(.37,1.,.74)*(l*1.5+g)*p*a,1.);}'}));mark.scale.set(W*2,1,1.1);mark.renderOrder=3;mark.visible=false;mark.frustumCulled=false;st.s.add(mark);let mt=0,mq=null,mn=0;"),
("if(!a){M.hint('No room there. Turn toward some open floor.');","if(!a){M.hint('There is no room for a doorway here. Take a few steps and try again.');"),
("const s=pick,q=spotOf(s.id);pick=null;flash=1;","const s=pick,q=spotOf(s.id);pick=null;flash=1;if(Math.abs(wrap(a[3]-me.h))>.12)M.turn(a[3]);"),
("   if(bolt){bolt.t+=dt/.22;","   if(pick&&!M.shot){if(mn++%5===0)mq=aim();mt=lerp(mt,mq?1:0,1-Math.exp(-dt*8));if(mq){mark.visible=true;mark.position.set(mq[0],mq[2]+.02,-mq[1]);mark.rotation.y=mq[3]+PI/2;}}else mt=Math.max(0,mt-dt*4);mark.material.uniforms.a.value=mt;if(mt<.01)mark.visible=false;\n   if(bolt){bolt.t+=dt/.22;"),
("if(pick&&!me.ride){o.push(['Shoot',shoot,0],['Not now',()=>{pick=null;M.hud();},9,'soft']);return o;}","if(pick&&!me.sit){o.push(['Shoot',shoot,0,'',1],['Not now',()=>{pick=null;M.hud();},9,'soft',1]);return o;}"),
("M.openTo=id=>","M.triangle=()=>have?choose():null;M.openTo=id=>"),
])
ed('visitor.js',[
("||now.l.w||Math.hypot(now.x-me.x,now.y-me.y)>2.6+(M.third?2.5:0))return[];","||Math.hypot(now.x-me.x,now.y-me.y)>3.6||!M.ahead(now.x,now.y,.35))return[];"),
])
