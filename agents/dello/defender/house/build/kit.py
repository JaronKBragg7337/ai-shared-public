# The Defender, courthouse: shape kit. Metres, x east, y north, z up. Every face knows its finish, its picture layout and which flat patch of the light picture it belongs to.
import math,random,json,os; from mathutils import Vector as V,Matrix as M
T=math.tau; TILE=dict(oak=1.15,lime=1.6,ashlar=2.88,terr=1.5,marb=1.9,carp=1.0,leat=.34,grass=2.2,conc=2.4,asph=3.0,sign=1,vc=1,glow=1,glass=1,lay=1,view=1,dark=1)
fin=lambda r=.6,m=0:min(r,.98)*.5 if m else .5+min(r,1)*.5
LD=V((-.42,-.22,.88)).normalized()   # where most of the light comes from, for the shading of details too small for the light picture
class Chart:
    __slots__=('o','u','v','d','f'); 
    def __init__(s,o=None,u=None,v=None,d=1): s.o,s.u,s.v,s.d,s.f=o,u,v,d,0
class Kit:
    def __init__(s): s.F=[]; s.S=[M.Identity(4)]; s.m='vc'; s.c=(.5,.5,.5,1); s.g=V((0,0,1)); s.off=(0,0); s.nd='x'; s.grp='x'; s.ch=None; s.bl=None; s.dn=1; s.gid=0; s.rnd=random.Random(7); s.piv={}; s.solid=[]; s.floor=[]; s.uvq=None
    # ---- where, what, which
    class _C:
        def __init__(s,a,b): s.a,s.b=a,b
        def __enter__(s): return s.a()
        def __exit__(s,*e): s.b()
    def at(s,x=0,y=0,z=0,rz=0,ry=0,rx=0,sc=1):
        m=M.Translation((x,y,z))@M.Rotation(math.radians(rz),4,'Z')@M.Rotation(math.radians(ry),4,'Y')@M.Rotation(math.radians(rx),4,'X')@M.Scale(sc,4); return s._C(lambda:s.S.append(s.S[-1]@m),lambda:s.S.pop())
    def mtx(s,m): return s._C(lambda:s.S.append(s.S[-1]@m),lambda:s.S.pop())
    def node(s,n,grp=None,piv=None):
        o=(s.nd,s.grp)
        def a(): s.nd=n; s.grp=grp or s.grp; s.piv.setdefault(n,(tuple(s.S[-1]@V(piv)) if piv else None,s.grp))
        def b(): s.nd,s.grp=o
        return s._C(a,b)
    def dens(s,d): o=s.dn; return s._C(lambda:setattr(s,'dn',o*d),lambda:setattr(s,'dn',o))
    def flat(s,u=(1,0,0),v=(0,0,1),d=1):
        """everything drawn inside shares one flat patch of the light picture"""
        o=s.ch; return s._C(lambda:setattr(s,'ch',Chart(None,(s.S[-1].to_3x3()@V(u)).normalized(),(s.S[-1].to_3x3()@V(v)).normalized(),s.dn*d)),lambda:setattr(s,'ch',o))
    def blob(s,d=1):
        """small round things: six little patches, one per side"""
        o=s.bl; 
        def a(): s.bl=o or {k:Chart(None,V(u),V(v),s.dn*d) for k,(u,v) in {(0,1):((0,1,0),(0,0,1)),(0,-1):((0,1,0),(0,0,1)),(1,1):((1,0,0),(0,0,1)),(1,-1):((1,0,0),(0,0,1)),(2,1):((1,0,0),(0,1,0)),(2,-1):((1,0,0),(0,1,0))}.items()}
        return s._C(a,lambda:setattr(s,'bl',o))
    # ---- finishes
    def board(s): s.off=(s.rnd.random()*7,s.rnd.random()*7); return 1+(s.rnd.random()-.5)*.16
    def oak(s,g='z',k=1.,r=.36): b=s.board(); s.m='oak'; w=s.rnd.random()*.05; s.c=(k*b,k*b*(1-w),k*b*(1-w*2),fin(r)); s.G(g); return s
    def G(s,g): s.g=(s.S[-1].to_3x3()@V({'x':(1,0,0),'y':(0,1,0),'z':(0,0,1)}[g] if isinstance(g,str) else g)).normalized()
    def tx(s,m,c=(1,1,1),r=.5,g='z'): s.m=m; s.c=(*c,fin(r)); s.off=(0,0); s.G(g); return s
    def vc(s,c,r=.6,m=0): s.m='vc'; s.c=(*c,fin(r,m)); return s
    def brass(s,r=.26,k=1): return s.vc((.76*k,.52*k,.22*k),r,1)
    def leather(s,c=(.20,.045,.035),r=.42): b=s.board(); s.m='leat'; s.c=(c[0]*b*1.25,c[1]*b*1.25,c[2]*b*1.25,fin(r)); s.G('z'); return s
    # ---- faces
    def face(s,p,uv=None,lm=None,ch=None,out=None,smooth=0,gid=None,k=1):
        W=s.S[-1]; p=[W@V(q) for q in p]; n=V((0,0,0))
        for i in range(1,len(p)-1): n+=(p[i]-p[0]).cross(p[i+1]-p[0])
        if n.length<1e-10: return
        n.normalize()
        if out is not None and n.dot(W.to_3x3()@V(out))<0: p.reverse(); uv=uv[::-1] if uv else None; lm=lm[::-1] if lm else None; n=-n
        if uv is None:
            t=TILE[s.m]; g=s.g-n*s.g.dot(n)
            if g.length<.3: g=V((0,1,0)) if abs(n.y)<.7 else V((1,0,0)); g=g-n*g.dot(n)
            g.normalize(); u=g.cross(n); uv=[(q.dot(u)/t+s.off[0],q.dot(g)/t+s.off[1]) for q in p]
        if lm is None:
            if s.bl is not None and ch is None: ax=max(range(3),key=lambda i:abs(n[i])); c=s.bl[(ax,1 if n[ax]>0 else -1)]
            else:
                c=ch or s.ch
                if c is None: g=V((0,0,1)) if abs(n.z)<.7 else V((0,1,0)); g=(g-n*g.dot(n)).normalized(); c=Chart(None,g.cross(n),g,s.dn)
            lm=[(q.dot(c.u),q.dot(c.v)) for q in p]
        else: c=ch
        c.f+=1
        if gid is None: s.gid+=1; gid=s.gid
        col=s.c if k==1 else (s.c[0]*k,s.c[1]*k,s.c[2]*k,s.c[3]); s.F.append((s.nd,s.grp,gid,[tuple(q) for q in p],s.m,col,uv,c,lm,smooth))
    def quad(s,o,u,v,w,h,**k): o,u,v=V(o),V(u),V(v); s.face([o,o+u*w,o+u*w+v*h,o+v*h],**k)
    def shade(s,n,n0,a=.8): r=s.S[-1].to_3x3(); return max(.35,min(1.5,1+a*((r@V(n)).normalized()-(r@V(n0)).normalized()).dot(LD)))
    def box(s,x,y,z,sx,sy,sz,b=.004,g=None,skip='',jit=True):
        """x,y middle, z bottom, b = softened edge. Wood grain runs along the longest side unless told"""
        if s.m=='oak' and jit: c0=s.c; j=s.board(); s.c=(c0[0]*j,c0[1]*j,c0[2]*j,c0[3]); s.G(g or 'xyz'[max(range(3),key=lambda i:(sx,sy,sz)[i])])
        h=(sx/2,sy/2,sz/2); c=V((x,y,z+sz/2)); b=min(b,min(h)*.45); sk=skip.split(',') if skip else []; W=s.S[-1].to_3x3(); s.gid+=1
        CH={}
        if s.bl is None and s.ch is None:
            for a in range(3):
                for d in(-1,1): o=[i for i in range(3) if i!=a]; e=[V((1,0,0)),V((0,1,0)),V((0,0,1))]; CH[a,d]=Chart(None,(W@e[o[0]]).normalized(),(W@e[o[1]]).normalized(),s.dn)
        P=lambda sg,a:c+V([sg[i]*(h[i] if i==a else h[i]-b) for i in range(3)]); nm=lambda a,d:('-' if d<0 else '+')+'xyz'[a]
        for a in range(3):
            o=[i for i in range(3) if i!=a]
            for d in(-1,1):
                if nm(a,d) in sk: continue
                q=[]
                for i,j in((-1,-1),(1,-1),(1,1),(-1,1)): sg=[0,0,0]; sg[a]=d; sg[o[0]]=i; sg[o[1]]=j; q.append(P(sg,a))
                n=[0,0,0]; n[a]=d; s.face(q,ch=CH.get((a,d)),out=n)
        if b>0:
            for a in range(3):
                o=[i for i in range(3) if i!=a]
                for i in(-1,1):
                    for j in(-1,1):
                        if nm(o[0],i) in sk or nm(o[1],j) in sk: continue
                        e=[]
                        for d,f in((-1,o[0]),(1,o[0]),(1,o[1]),(-1,o[1])): sg=[0,0,0]; sg[a]=d; sg[o[0]]=i; sg[o[1]]=j; e.append(P(sg,f))
                        n=[0,0,0]; n[o[0]]=i; n[o[1]]=j; s.face(e,ch=CH.get((o[1],j)),out=n,k=1.10)
            if b>.006:
                for i in(-1,1):
                    for j in(-1,1):
                        for d in(-1,1):
                            if any(nm(a,q) in sk for a,q in((0,i),(1,j),(2,d))): continue
                            s.face([P((i,j,d),a) for a in range(3)],ch=CH.get((2,d)),out=(i,j,d))
        if s.m=='oak' and jit: s.c=c0
    def sweep(s,prof,path,closed=False,n=(0,0,1),caps=False,smooth=1,flip=1,dn=1,k=None,miter=False):
        """push a side view along a path. prof = (out, along n) from bottom to top; out = to the left of travel (seen from the tip of n)"""
        n=V(n); p=[V(q) for q in path]; N=len(p); seg=N if closed else N-1; t=[(p[(i+1)%N]-p[i]).normalized() for i in range(seg)]; sd=[n.cross(a)*flip for a in t]; R=[]
        for i in range(N):
            a=sd[(i-1)%seg] if (closed or i>0) else sd[0]; b=sd[i%seg] if (closed or i<N-1) else sd[-1]; m=(a+b).normalized(); m=m/max(.3,m.dot(b)); R.append([p[i]+m*q[0]+n*q[1] for q in prof])
        if miter: R[0]=[v+t[0]*q[0] for v,q in zip(R[0],prof)]; R[-1]=[v-t[-1]*q[0] for v,q in zip(R[-1],prof)]   # both ends cut at 45 degrees, for the inside corners of a room
        arc=[0]
        for a,b in zip(prof,prof[1:]): arc.append(arc[-1]+math.hypot(b[0]-a[0],b[1]-a[1]))
        L=0; TL=TILE[s.m]; W=s.S[-1]
        for i in range(seg):
            a,b=R[i],R[(i+1)%N]; l=(p[(i+1)%N]-p[i]).length; c=s.ch or Chart(d=s.dn*dn); s.gid+=1; gi=s.gid; of=s.off if s.m!='oak' else (s.rnd.random()*5,s.rnd.random()*5)
            for j in range(len(prof)-1):
                da,db=prof[j+1][0]-prof[j][0],prof[j+1][1]-prof[j][1]; q=[a[j],b[j],b[j+1],a[j+1]]; e=[(p[(i+1)%N] if r is b else p[i]) for r in(a,b)]
                y0=[(v-p[i]).dot(t[i]) for v in q]; uv=[(of[0]+arc[j+w]/TL,of[1]+(L+yy)/TL) for yy,w in zip(y0,(0,0,1,1))]; lm=None if s.ch else [(yy,arc[j+w]) for yy,w in zip(y0,(0,0,1,1))]
                s.face(q,uv=uv if s.m not in('sign',) else None,lm=lm,ch=c,out=sd[i]*db-n*da,smooth=smooth,gid=gi,k=1 if k is None else k[j])
            L+=l
        if caps and not closed:
            for q,d in((R[0],-t[0]),(R[-1],t[-1])): s.face(q,out=d)
    def lathe(s,prof,x=0,y=0,z=0,seg=16,axis='z',a0=0,a1=360,dn=1,smooth=1,ridge=0):
        """prof = (radius, along) from bottom to top"""
        Q={'z':lambda r,a,h:V((x+r*math.cos(a),y+r*math.sin(a),z+h)),'y':lambda r,a,h:V((x+r*math.cos(a),y+h,z-r*math.sin(a))),'x':lambda r,a,h:V((x+h,y+r*math.cos(a),z+r*math.sin(a)))}[axis]; A0,A1=math.radians(a0),math.radians(a1); R=max(q[0] for q in prof); c=None if (s.bl or s.ch) else Chart(d=s.dn*dn); arc=[0]; s.gid+=1; gi=s.gid; TL=TILE[s.m]
        for a,b in zip(prof,prof[1:]): arc.append(arc[-1]+math.hypot(b[0]-a[0],b[1]-a[1]))
        for j,((r0,h0),(r1,h1)) in enumerate(zip(prof,prof[1:])):
            for i in range(seg):
                a,b=A0+(A1-A0)*i/seg,A0+(A1-A0)*(i+1)/seg; am=(a+b)/2; k=1 if not ridge or i%2 else ridge; q=[Q(r0,a,h0),Q(r0,b,h0),Q(r1,b,h1),Q(r1,a,h1)]; uv=[(a*R/TL,arc[j]/TL),(b*R/TL,arc[j]/TL),(b*R/TL,arc[j+1]/TL),(a*R/TL,arc[j+1]/TL)]; lm=[(u*TL,v*TL) for u,v in uv]
                if r0<1e-6: q,uv,lm=q[1:],uv[1:],lm[1:]
                elif r1<1e-6: q,uv,lm=q[:3],uv[:3],lm[:3]
                o=Q(1,am,0)-Q(0,am,0); up=Q(0,0,1)-Q(0,0,0); s.face(q,uv=uv,lm=lm if c else None,ch=c,out=o*(h1-h0)-up*(r1-r0),smooth=smooth,gid=gi,k=k)
    def cyl(s,a,b,r,r1=None,seg=10,caps=True): 
        a,b=V(a),V(b); d=b-a; L=d.length; q=d.normalized().to_track_quat('Z','Y').to_matrix().to_4x4(); r1=r if r1 is None else r1; pr=[(r,0),(r1,L)]
        if caps: pr=[(0,0)]+pr+[(0,L)]
        with s.mtx(M.Translation(a)@q): s.lathe(pr,seg=seg)
    def tube(s,path,r,seg=6,caps=True):
        p=[V(q) for q in path]; n=len(p); t=[(p[min(i+1,n-1)]-p[max(i-1,0)]).normalized() for i in range(n)]; x=t[0].orthogonal().normalized(); rr=r if isinstance(r,(list,tuple)) else [r]*n; R=[]; L=[0]
        for i in range(n): x=(x-t[i]*x.dot(t[i])).normalized(); y=t[i].cross(x); R.append([p[i]+(x*math.cos(a/seg*T)+y*math.sin(a/seg*T))*rr[i] for a in range(seg)]); L.append(L[-1]+((p[i+1]-p[i]).length if i<n-1 else 0))
        c=None if (s.bl or s.ch) else Chart(d=s.dn); s.gid+=1; gi=s.gid; w=T*max(rr); TL=TILE[s.m]
        for i in range(n-1):
            for a in range(seg): b=(a+1)%seg; m=(R[i][a]+R[i][b])/2-p[i]; lm=[(a/seg*w,L[i]),((a+1)/seg*w,L[i]),((a+1)/seg*w,L[i+1]),(a/seg*w,L[i+1])]; s.face([R[i][a],R[i][b],R[i+1][b],R[i+1][a]],uv=[(u/TL,v/TL) for u,v in lm],lm=lm if c else None,ch=c,out=m,smooth=1,gid=gi)
        if caps: s.face(R[0],out=-t[0]); s.face(R[-1],out=t[-1])
    def globe(s,x,y,z,r,seg=12,rings=7,sq=1): s.lathe([(r*math.sin(math.pi*i/rings) if 0<i<rings else 0,-r*sq*math.cos(math.pi*i/rings)) for i in range(rings+1)],x,y,z,seg)
    def cushion(s,w,d,h,r=.05,bulge=.02,n=3,tuft=None):
        """a stuffed pad lying on z=0..h, middle at 0,0"""
        def ring(ins,z,rc):
            o=[]
            for qx,qy,a0 in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)):
                for i in range(n+1): a=math.radians(a0+90*i/n); o.append(V((qx*(w/2-r)+math.cos(a)*r*rc-qx*ins*(w/2-r)/(w/2),qy*(d/2-r)+math.sin(a)*r*rc-qy*ins*(d/2-r)/(d/2),z)))
            return o
        e=min(h*.38,r); R=[ring(0,0,.75),ring(0,e*.45,.97),ring(0,h*.45,1.03),ring(0,h-e*.45,.97),ring(0,h-.12*e,.72),ring(min(w,d)*.16,h+bulge*.45,.6),ring(min(w,d)*.32,h+bulge*.85,.3)]; m=len(R[0]); s.gid+=1; g=s.gid; mid=V((0,0,h/2))
        for a,b in zip(R,R[1:]):
            for i in range(m): j=(i+1)%m; c=(a[i]+a[j]+b[i]+b[j])/4; s.face([a[i],a[j],b[j],b[i]],out=(c-mid)*V((1,1,1)) if a is not R[-2] and a is not R[-3] else (0,0,1),smooth=1,gid=g)
        s.face(R[-1],out=(0,0,1),smooth=1,gid=g)
    def prism(s,o,y0,y1,b=.004,k=1):
        """a cut-out board: outline (x,z), from y0 to y1"""
        n=len(o); ar=sum(o[i][0]*o[(i+1)%n][1]-o[(i+1)%n][0]*o[i][1] for i in range(n)); sg=1 if ar>0 else -1; s.gid+=1; N=[]
        for i in range(n): a=V((o[i][0]-o[i-1][0],o[i][1]-o[i-1][1])).normalized(); c=V((o[(i+1)%n][0]-o[i][0],o[(i+1)%n][1]-o[i][1])).normalized(); q=V((a.y+c.y,-a.x-c.x))*sg; N.append(q.normalized()/max(.5,math.sqrt(max(.1,(1+a.dot(c))/2))))
        I=[(p[0]-q.x*b,p[1]-q.y*b) for p,q in zip(o,N)]; s.face([(p[0],y0,p[1]) for p in I],out=(0,-1,0)); s.face([(p[0],y1,p[1]) for p in I],out=(0,1,0)); L=0; c=None if (s.bl or s.ch) else Chart(d=s.dn); g=s.gid; TL=TILE[s.m]; w=y1-y0
        for i in range(n):
            j=(i+1)%n; p,q=o[i],o[j]; e=math.hypot(q[0]-p[0],q[1]-p[1]); nn=((q[1]-p[1])*sg,0,-(q[0]-p[0])*sg); uv=[(0,L/TL),(0,(L+e)/TL),(w/TL,(L+e)/TL),(w/TL,L/TL)]; lm=[(L,0),(L+e,0),(L+e,w),(L,w)]; L+=e
            s.face([(p[0],y0+b,p[1]),(q[0],y0+b,q[1]),(q[0],y1-b,q[1]),(p[0],y1-b,p[1])],uv=uv,lm=lm if c else None,ch=c,out=nn,smooth=1,gid=g)
            for y,d,yy in((y0,-1,y0+b),(y1,1,y1-b)): s.face([(p[0],yy,p[1]),(q[0],yy,q[1]),(I[j][0],y,I[j][1]),(I[i][0],y,I[i][1])],uv=[uv[0],uv[1],uv[1],uv[0]],lm=[(lm[0][0],0 if d<0 else w),(lm[1][0],0 if d<0 else w),(lm[1][0],0 if d<0 else w),(lm[0][0],0 if d<0 else w)] if c else None,ch=c,out=(nn[0]*.7,d*e,nn[2]*.7),k=1.1)
    def grid(s,P,uv,smooth=1,out=None,ch=None):
        s.gid+=1; g=s.gid
        for i in range(len(P)-1):
            for j in range(len(P[0])-1): s.face([P[i][j],P[i][j+1],P[i+1][j+1],P[i+1][j]],uv=[uv(i,j),uv(i,j+1),uv(i+1,j+1),uv(i+1,j)],smooth=smooth,gid=g,ch=ch,out=out)
    # ---- where feet can go and what stops a body (world x,y)
    def stop(s,x,y,sx,sy,z0=0,z1=2.2,rz=0): p=s.S[-1]@V((x,y,0)); m=s.S[-1]; a=math.atan2(m[1][0],m[0][0])+math.radians(rz); r=lambda v:round(float(v),3); s.solid.append([r(p.x),r(p.y),r(sx/2),r(sy/2),r(a),r(p.z+z0),r(p.z+z1)])
    def walk(s,x0,x1,y0,y1,z): s.floor.append([x0,x1,y0,y1,z])
# ---- shelf packing of the light patches
def pack(faces,N,pad=1.5):
    import numpy as np
    C={}
    for f in faces:
        c=f[7]; 
        if f[4] in('glow','glass','view','lay','dark'): continue
        b=C.setdefault(id(c),[c,1e9,1e9,-1e9,-1e9])
        for a,q in f[8]: b[1]=min(b[1],a); b[2]=min(b[2],q); b[3]=max(b[3],a); b[4]=max(b[4],q)
    B=list(C.values()); w=np.array([(b[3]-b[1])*b[0].d for b in B]); h=np.array([(b[4]-b[2])*b[0].d for b in B]); rot=h>w; w,h=np.where(rot,h,w),np.where(rot,w,h)
    def lay(k):
        W=np.maximum(np.ceil(w*k),1); H=np.maximum(np.ceil(h*k),1); 
        if W.max()+2*pad>N: return None
        o=np.lexsort((-W,-H)); X=np.zeros(len(B)); Y=np.zeros(len(B)); x=y=0.; sh=0.
        # shelves; short pieces fill the ends of taller shelves
        free=[]
        for i in o:
            ww,hh=W[i]+2*pad,H[i]+2*pad; best=None
            for q in free:
                if q[2]>=ww and q[3]>=hh and (best is None or q[3]<best[3]): best=q
            if best is None:
                if y+hh>N: return None
                best=[0.,y,float(N),hh]; free.append(best); y+=hh
            X[i],Y[i]=best[0],best[1]
            if best[3]-hh>=2+2*pad: free.append([best[0],best[1]+hh,ww,best[3]-hh])
            best[0]+=ww; best[2]-=ww
            if len(free)>260: free=[q for q in free if q[2]>4+2*pad]; free=sorted(free,key=lambda q:-q[2]*q[3])[:200]
        return X,Y,W,H
    lo,hi=2.,400.; res=None
    for _ in range(18):
        m=(lo+hi)/2; r=lay(m)
        if r: lo,res,ks=m,r,m
        else: hi=m
    X,Y,W,H=res; out={}
    for i,b in enumerate(B): out[id(b[0])]=(b[1],b[2],max(b[3]-b[1],1e-6),max(b[4]-b[2],1e-6),rot[i],X[i]+pad,Y[i]+pad,W[i],H[i])
    print('PACK',N,'patches',len(B),'cm per dot',round(100/ks,2),'fill',round(float((W*H).sum()/N/N),3))
    def uv(f):
        q=out.get(id(f[7]))
        if q is None or f[4] in('glow','glass','view','lay','dark'): return [(0.,0.)]*len(f[8])
        x0,y0,w,h,r,X,Y,W,H=q; o=[]
        for a,b in f[8]:
            a,b=(a-x0)/w,(b-y0)/h
            if r: a,b=b,a
            o.append(((X+a*W)/N,(Y+b*H)/N))
        return o
    return uv
