f='site/mall/js/place.js'; t=open(f,encoding='utf8').read()
def r(a,b,n=1):
    global t; assert t.count(a)==n,(t.count(a),a[:90]); t=t.replace(a,b)
r("road(c[i],m,1.15);}this.node.court=c[3];","road(c[i],m,1.15);}this.node.court=c[3];\n  // stepping stones across the open floor, so the way there is close to straight\n  const G=[[],[]];for(const f of[0,1])for(let k=0;k<5;k++)for(const v of f?[16.5]:[8.4,12,15.6])for(let u=-v*.66;u<=v*.66+.01;u+=v*.66/(f?3:v<9?1:2)){const[x,y]=fromSide(k,u,v),z=f*UP;if(f&&!this.upper(x,y))continue;const[a,b]=this.free(x,y,z,.45);if(Math.hypot(a-x,b-y)>.05||this.onEsc(x,y,z))continue;G[f].push(add(x,y,z,'g'));}\n  for(const f of[0,1])for(const a of G[f])N.forEach((q,i)=>{if(i===a||q[3]==='e'&&0||q[3]==='s'||Math.abs(q[2]-f*UP)>.5||q[3]==='g'&&i<a)return;const d=Math.hypot(q[0]-N[a][0],q[1]-N[a][1]);if(d<6.2&&!(q[3]==='e'&&this.onEsc(q[0],q[1],q[2]))&&this.open(N[a],q,.4))link(a,i);});")
open(f,'w',encoding='utf8',newline='\n').write(t)
f='site/mall/js/main.js'; t=open(f,encoding='utf8').read()
r("if(mapPath&&fn%12===0)","if(mapPath&&fn%16===0)")
open(f,'w',encoding='utf8',newline='\n').write(t)
