import sys; sys.path.insert(0,'build/shots_tmp')
from ed import ed
f='site/mall/js/place.js'; t=open(f,encoding='utf8').read()
# every link goes around what is in the way
i=t.index("/* a table can stand in the way: go around it */"); j=t.index("}this.node.court=c[3];")
t=t[:i]+"road(c[i],m,1.15);"+t[j:]
def r(a,b,n=1):
    global t; assert t.count(a)==n,(t.count(a),a[:90]); t=t.replace(a,b)
r("E[a].push([b,d]);E[b].push([a,d]);};","E[a].push([b,d]);E[b].push([a,d]);},\n  // the same, but if a table or a planter stands in the way, go around it\n  road=(a,b,m=1)=>{const A=N[a],Z=N[b];if(this.open(A,Z,.4))return link(a,b,m);const L=Math.hypot(Z[0]-A[0],Z[1]-A[1])||1,ux=(Z[0]-A[0])/L,uy=(Z[1]-A[1])/L;for(const w of[.4,.3])for(const o of[1,-1,1.6,-1.6,2.3,-2.3,3.1,-3.1,4,-4])for(const t of[.5,.35,.65,.2,.8,.05,.95]){const q=[A[0]+ux*L*t-uy*o,A[1]+uy*L*t+ux*o,A[2]];if(this.open(A,q,w)&&this.open(q,Z,w)){const k=add(...q,'c');link(a,k,m);link(k,b,m);return;}}link(a,b,3);};")
r("link(R[i],R[(i+1)%15]);","road(R[i],R[(i+1)%15]);")
r("link(a,b);let m=null,md=1e9;for(const r of this.ring[f])","road(a,b);let m=null,md=1e9;for(const r of this.ring[f])")
r("{md=d;m=r;}}link(a,m);}\n","{md=d;m=r;}}road(a,m);}\n")
r("link(p,near(0,p));link(s,near(1,s));","road(p,near(0,p));road(s,near(1,s));")
r("{md=d;m=c;}}link(a,m);}","{md=d;m=c;}}road(a,m);}")
r("tie=p=>{const L=[];N.forEach((q,i)=>{const d=Math.hypot(q[0]-p[0],q[1]-p[1]);if(Math.abs(q[2]-p[2])<1&&d<13&&q[3]!=='e'&&this.open(p,q))L.push([i,d]);});return L.length?L:","tie=p=>{for(const w of[.32,.14,.02]){const L=[];N.forEach((q,i)=>{const d=Math.hypot(q[0]-p[0],q[1]-p[1]);if(Math.abs(q[2]-p[2])<1&&d<13&&q[3]!=='e'&&this.open(p,q,w))L.push([i,d]);});if(L.length)return L;}return ")
r("[[this.near(...p),1]];};const L=tie(from)","[[this.near(...p),1]];};const L=tie(from)")
open(f,'w',encoding='utf8',newline='\n').write(t)
ed('crew.js',[("if(d>2.9||Math.abs(p.o.z-me.z)>1.5)continue;","if(d>2.9||Math.abs(p.o.z-me.z)>1.5||!M.clear(M.st.cam.position,{x:p.o.x,y:p.o.y,z:p.o.z+1.4}))continue;")])
ed('signs.js',[
("const[lx,ly]=label(d.name,x,y+(d.y<0?W*.05:-W*.05),'#8c3b24');","const m=1-W*.052/Math.max(1,Math.hypot(x-ox-W/2,y-cy)),[lx,ly]=label(d.name,ox+W/2+(x-ox-W/2)*m,cy+(y-cy)*m,'#8c3b24');"),
])
