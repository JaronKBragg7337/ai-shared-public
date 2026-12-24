import sys; sys.path.insert(0,'build/shots_tmp')
f='site/mall/js/place.js'; t=open(f,encoding='utf8').read()
i=t.index(" open(a,b,w=.32){"); j=t.index("\n",i)
t=t[:i]+""" open(a,b,w=.32){const dx=b[0]-a[0],dy=b[1]-a[1],l=Math.hypot(dx,dy)||1,z=a[2]+.5;
  for(const[x,y,hx,hy,c,s,z0,z1]of this.all){if(z<z0||z>z1)continue;const px=a[0]-x,py=a[1]-y,u=px*c+py*s,v=-px*s+py*c,du=dx*c+dy*s,dv=-dx*s+dy*c;let ex=hx+w,ey=hy+w;if(Math.abs(u)<ex&&Math.abs(v)<ey||Math.abs(u+du)<ex&&Math.abs(v+dv)<ey){ex=hx+.01;ey=hy+.01;}
   let t0=0,t1=1;if(Math.abs(du)<1e-6){if(Math.abs(u)>ex)continue;}else{const p=(-ex-u)/du,q=(ex-u)/du;t0=Math.max(t0,Math.min(p,q));t1=Math.min(t1,Math.max(p,q));if(t0>t1)continue;}if(Math.abs(dv)<1e-6){if(Math.abs(v)>ey)continue;}else{const p=(-ey-v)/dv,q=(ey-v)/dv;t0=Math.max(t0,Math.min(p,q));t1=Math.min(t1,Math.max(p,q));if(t0>t1)continue;}return false;}
  for(let s=.3;s<l;s+=.45)if(Math.abs(this.floor(a[0]+dx*s/l,a[1]+dy*s/l,a[2])-a[2])>.3)return false;return true;}"""+t[j:]
def r(a,b,n=1):
    global t; assert t.count(a)==n,(t.count(a),a[:90]); t=t.replace(a,b)
r("this.i=info;this.cell=new Map();","this.i=info;this.cell=new Map();this.all=[];")
r("b=[x,y,hx,hy,c,s,q[5],q[6]];","b=[x,y,hx,hy,c,s,q[5],q[6]];this.all.push(b);")
r("for(const w of[.4,.3])for(const o of[1,-1,1.6,-1.6,2.3,-2.3,3.1,-3.1,4,-4])for(const t of[.5,.35,.65,.2,.8,.05,.95])","for(const w of[.4,.25,.1])for(const o of[.8,-.8,1.4,-1.4,2.1,-2.1,2.9,-2.9,3.8,-3.8,5,-5])for(const t of[.5,.35,.65,.2,.8,.05,.95])")
open(f,'w',encoding='utf8',newline='\n').write(t)
