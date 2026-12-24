import sys; sys.path.insert(0,'build/shots_tmp')
from ed import ed
ed('place.js',[
("open(a,b){const dx=b[0]-a[0],dy=b[1]-a[1],l=Math.hypot(dx,dy)||1,ox=-dy/l*.32,oy=dx/l*.32;","open(a,b,w=.32){const dx=b[0]-a[0],dy=b[1]-a[1],l=Math.hypot(dx,dy)||1,ox=-dy/l*w,oy=dx/l*w;"),
("if(L.length)","if(L.length)") if False else ("const p=this.path(n,b).map(i=>N[i].slice(0,3));for(const i of back)E[i].pop();N.length=E.length=n;return p;}",
 "const p=this.path(n,b).map(i=>[N[i][0],N[i][1],N[i][2],N[i][3]==='e'?1:0]);for(const i of back)E[i].pop();N.length=E.length=n;return this.pull(p);}\n // pull the line tight, like a string: skip every corner you can see past, and round the ones you can't\n pull(p){const ok=(a,b)=>Math.abs(a[2]-b[2])<.5&&this.open(a,b);for(let n=0;n<2;n++)for(let i=0;i<p.length-2;i++){let j=i+1;for(let q=i+2;q<p.length&&!p[q-1][3];q++)if(ok(p[i],p[q]))j=q;if(j>i+1){p.splice(i+1,j-i-1);continue;}const a=p[i+1],b=p[i+2];if(a[3]||Math.abs(a[2]-b[2])>.3)continue;for(let t=.9;t>.05;t-=.1){const q=[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2],0];if(ok(p[i],q)&&ok(q,b)){p[i+1]=q;break;}}}return p.map(q=>q.slice(0,3));}"),
("link(c[i],m,1.15);}this.node.court=c[3];",
 "/* a table can stand in the way: go around it */const A=N[c[i]],Z=N[m];if(this.open(A,Z,.4))link(c[i],m,1.15);else{const L=Math.hypot(Z[0]-A[0],Z[1]-A[1]),ux=(Z[0]-A[0])/L,uy=(Z[1]-A[1])/L;let done=false;for(const o of[1.5,-1.5,2.1,-2.1,2.8,-2.8,3.6,-3.6]){for(const t of[.5,.35,.65,.2,.8]){const q=[A[0]+ux*L*t-uy*o,A[1]+uy*L*t+ux*o,0];if(this.open(A,q,.4)&&this.open(q,Z,.4)){const k=add(...q,'c');link(c[i],k);link(k,m,1.1);done=true;break;}}if(done)break;}if(!done)link(c[i],m,3);}}this.node.court=c[3];"),
])
ed('main.js',[
# buttons: one job at a time, and nothing jumps under your thumb
("L.sort((a,b)=>(a[2]||5)-(b[2]||5));const top=L.slice(0,3),k=top.map(a=>a[0]).join('|');","const only=L.filter(a=>a[4]);const top=(only.length?only:L).sort((a,b)=>(a[2]??5)-(b[2]??5)).slice(0,3),k=top.map(a=>a[0]+(a[3]||'')).join('|');"),
# is it in front of me?
("const clear=M.clear=","/** is this spot in front of you (or right at your feet)? */\nM.ahead=(x,y,k=.5)=>{const a=x-me.x,b=y-me.y,d=Math.hypot(a,b);return d<.5||(a*Math.cos(me.h)+b*Math.sin(me.h))/d>k;};\n// how far it is open that way, up to n meters\nM.space=(x,y,z,h,n=4)=>{const c=Math.cos(h),s=Math.sin(h);for(let i=.4;i<=n;i+=.3){const X=x+c*i,Y=y+s*i;if(place.blocked(X,Y,z+.5)||wallAt(X,Y,z+1.3)||z>3&&!place.upper(X,Y)&&!place.onEsc(X,Y,z))return i;}return n;};\nconst clear=M.clear="),
("let turnTo=null;function face(){const p=mapPath?.p;if(!p||me.ride||me.sit)return;","let turnTo=null;const turn=M.turn=h=>{if(me.ride)me.ride.face?.(h);else turnTo=h;};function face(){const p=mapPath?.p;if(!p||me.sit)return;"),
("i++;turnTo=Math.atan2(p[i][1]-me.y,p[i][0]-me.x);}","i++;turn(Math.atan2(p[i][1]-me.y,p[i][0]-me.x));}\nM.stopLine=()=>{mapPath=null;lineO.visible=false;};M.line=()=>mapPath;"),
# look down a little at what you stopped in front of
(" for(const m of M.mods)m.before?.(dt);"," tilt(dt,l);\n for(const m of M.mods)m.before?.(dt);"),
("const S=M.speed={walk:2.5,run:4.6};","const S=M.speed={walk:2.5,run:4.6};\n// stop in front of something low and you look down at it, the way you would. Walk on, or move your own eyes, and it lets go.\nlet tl=null,glance=null,still=0;M.glance=(x,y,z,s=1.7)=>{glance={x,y,z,t:s};me.eyes=0;turn(Math.atan2(y-me.y,x-me.x));};\nfunction tilt(dt,l){if(me.ride||me.sit||M.shot||M.__play?.mode){tl=null;glance=null;return;}if(l>.25)me.eyes=0;still=l<.1?still+dt:0;let g=null;const at=(x,y,z)=>Math.atan2(z-(me.z+1.6),Math.max(.35,Math.hypot(x-me.x,y-me.y)));if(glance){glance.t-=dt;g=clamp(at(glance.x,glance.y,glance.z)+.10,-.85,0);if(glance.t<0||l>.25)glance=null;}else if(!M.third&&still>.3&&!me.eyes&&M.near){const e=M.near,p=at(e.x,e.y,e.z+e.it.size[2]*.5*(e.k||1));if(e.R<1.3&&p<(tl?tl.p0:me.pitch)-.30)g=clamp(p+.17,-.80,0);}\n if(me.eyes)tl=null;else if(g!==null){tl??={p0:me.pitch};me.pitch=lerp(me.pitch,g,1-Math.exp(-dt*3.4));}else if(tl&&l>.1){me.pitch=lerp(me.pitch,tl.p0,1-Math.exp(-dt*3));if(Math.abs(me.pitch-tl.p0)<.02)tl=null;}}"),
("me.lookT=2.2;}else me.h-=k;me.pitch=","me.lookT=2.2;}else me.h-=k;me.eyes=1;me.pitch="),
# the camera behind you keeps out of walls
("if(z<me.z+.25||wallAt(x,y,z)||place.blocked(x,y,z)&&i<d){k=Math.max(.7,i-.3);break;}}","if(z<me.z+.25||wallAt(x,y,z)||wallAt(x-s*.24,y+c*.24,z)||wallAt(x+s*.24,y-c*.24,z)||place.blocked(x,y,z)&&i<d){k=Math.max(.05,i-.38);break;}}"),
("camD=k<camD?k:lerp(camD,k,.08);","camD=k<camD?k:lerp(camD,k,.08);M.close_=camD<.85;/* no room behind you: look out of your own eyes instead */if(M.close_)up=lerp(up,1.62,1-camD/.85);"),
])
ed('rides.js',[
("const ride={turn(d){R.h=wrap(R.h+d);camH+=d;},","const ride={turn(d){R.h=wrap(R.h+d);camH+=d;R.face=undefined;},face(h){R.face=h;},"),
("R.h=wrap(R.h-w*dt);","R.h=wrap(R.h-w*dt);/* turn to look down the gold line, until you steer */if(R.face!==undefined){const d=wrap(R.face-R.h);if(Math.abs(x)>.2||Math.abs(d)<.03)R.face=undefined;else R.h=wrap(R.h+d*Math.min(1,dt*3.2));}"),
("me.h=camH;me.pitch=-.03;const side=r.h+PI/2;[me.x,me.y]=place.free(me.x+Math.cos(side)*.75,me.y+Math.sin(side)*.75,me.z);",
 "me.h=camH;me.pitch=-.03;/* step off to the side with room, and end up facing open floor, not a wall */const L=M.space(me.x,me.y,me.z,r.h+PI/2,2),Rr=M.space(me.x,me.y,me.z,r.h-PI/2,2),side=r.h+(L>=Math.min(1.2,Rr)?PI/2:-PI/2);[me.x,me.y]=place.free(me.x+Math.cos(side)*.75,me.y+Math.sin(side)*.75,me.z);if(M.space(me.x,me.y,me.z,me.h,3)<2.2){let b=0,to=me.h;for(const a of[.6,-.6,1.2,-1.2,1.9,-1.9,2.6,-2.6,PI]){const q=M.space(me.x,me.y,me.z,me.h+a,5)-Math.abs(a)*.35;if(q>b+.2){b=q;to=me.h+a;}}M.turn(to);}"),
# Shift: says it twice in its life, stands where you can see it, and always has its button
("let calm=0,told=0;","let calm=0,told=0;const heard=()=>+(keep('mall.told')||0);"),
("(told===0&&calm>4||told===1&&calm>95)&&room()){told++;","(told===0&&calm>4||told===1&&calm>95)&&heard()<2&&room()){told++;keep('mall.told',heard()+1);"),
("keep('mall.friend','1');tell('Tap me! I turn into things you can ride.',18);","keep('mall.friend','1');if(heard()<2){keep('mall.told',heard()+1);tell('Tap me! I turn into things you can ride.',14);}"),
("<(pal.tell&&M.t<pal.till?5:2.6))","<(pal.tell&&M.t<pal.till?5:3.5)&&M.ahead(pal.x,pal.y,.35))"),
("<1.9&&Math.abs(parked.z-me.z)<1)","<1.9&&Math.abs(parked.z-me.z)<1&&M.ahead(parked.x,parked.y,.1))"),
])
