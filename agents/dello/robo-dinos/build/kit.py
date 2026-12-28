# Robot kit: curved armour cut from a body shape, machine parts, joints and pistons. Blender space: Z up, faces -Y, metres.
# Everything on the left (+X) is made once and mirrored. Bones all rest with no turn, so a pose is just "turn this joint".
import bpy, math, random, zlib
import numpy as np
from mathutils import Vector, Matrix
from mathutils.geometry import delaunay_2d_cdt
MATS=['skin','steel','dark','chrome','rubber','inner','brass','paint','glow','glow2','glass','decal','cloth','wood','screen']
DET=1.0   # 1 = full, .5 = the light one for phones. Only roundness changes, never the shape of the armour
def dn(n,lo=6): return n if DET>=1 else max(lo,int(round(n*DET)))
TILE={'steel':.8,'dark':.8,'chrome':.5,'rubber':.4,'inner':1.2,'brass':.5,'paint':1.2,'cloth':.6,'wood':1.0}
def A(*p): return np.array(p,float)
def nrm(v): v=np.asarray(v,float); l=np.linalg.norm(v,axis=-1,keepdims=True); return v/np.maximum(l,1e-12)
def basis(d,up=(0,0,1)):
    z=nrm(d); x=np.cross(up,z); 
    if np.linalg.norm(x)<1e-4: x=np.cross((0,1,0),z)
    x=nrm(x); return np.stack([x,np.cross(z,x),z],1)
def M4(R=None,t=(0,0,0)):
    m=np.eye(4); 
    if R is not None: m[:3,:3]=R
    m[:3,3]=t; return m
def rx(a): c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def ry(a): c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def rz(a): c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); return np.array([[c,-s,0],[s,c,0],[0,0,1]])
def ap(m,p): p=np.asarray(p,float); return p@m[:3,:3].T+m[:3,3]
# --- flat shapes -----------------------------------------------------------------------------------------------
def area(p): x,y=p[:,0],p[:,1]; return .5*np.sum(x*np.roll(y,-1)-np.roll(x,-1)*y)
def ccw(p): p=np.asarray(p,float); return p if area(p)>0 else p[::-1]
def poff(p,d):
    """move every side of a counter-clockwise outline inward by d"""
    p=np.asarray(p,float); a=np.roll(p,1,0); b=np.roll(p,-1,0); e0=nrm(p-a); e1=nrm(b-p); n0=np.stack([-e0[:,1],e0[:,0]],1); n1=np.stack([-e1[:,1],e1[:,0]],1)
    m=nrm(n0+n1); c=np.maximum(np.sum(m*n0,1),.35); return p+m*(d/c)[:,None]
def pround(p,r,seg=3):
    p=np.asarray(p,float); o=[]
    for i in range(len(p)):
        a,b,c=p[i-1],p[i],p[(i+1)%len(p)]; u,v=a-b,c-b; lu,lv=np.linalg.norm(u),np.linalg.norm(v); u/=lu; v/=lv; k=min(max(float(u@v),-1),1); ang=math.acos(k)
        if ang>2.9 or r<=0: o.append(b); continue
        d=min(r/math.tan(ang/2),lu*.45,lv*.45); q0,q1=b+u*d,b+v*d
        for j in range(seg+1): t=j/seg; o.append((1-t)**2*q0+2*t*(1-t)*b+t*t*q1)
    return np.array(o)
def resamp(p,step):
    o=[]
    for i in range(len(p)): a,b=p[i],p[(i+1)%len(p)]; n=max(1,int(math.ceil(np.linalg.norm(b-a)/step))); o+=[a+(b-a)*j/n for j in range(n)]
    return np.array(o)
def inside(P,poly):
    x,y=P[:,0],P[:,1]; r=np.zeros(len(P),bool); n=len(poly)
    for i in range(n):
        (x0,y0),(x1,y1)=poly[i-1],poly[i]; c=(y0>y)!=(y1>y); 
        if y1!=y0: r^=c&(x<(x1-x0)*(y-y0)/(y1-y0)+x0)
    return r
def tri(rings,extra=None):
    """triangles of an outline (first ring) with holes (the others) and points inside. returns points, triangles; the first points are the rings in order"""
    pts=[]; ed=[]
    for r in rings: i0=len(pts); pts+=[tuple(q) for q in r]; ed+=[(i0+j,i0+(j+1)%len(r)) for j in range(len(r))]
    if extra is not None: pts+=[tuple(q) for q in extra]
    vo,_,fo,ov,_,_=delaunay_2d_cdt([Vector(q) for q in pts],ed,[],0,1e-6); V=np.array([(v.x,v.y) for v in vo]); T=[tuple(f) for f in fo]
    c=np.array([V[list(t)].mean(0) for t in T]); k=inside(c,rings[0])
    for h in rings[1:]: k&=~inside(c,h)
    mp={}
    for i,o in enumerate(ov):
        for q in o: mp[q]=i
    return V,[(t if area(V[list(t)])>0 else t[::-1]) for t,g in zip(T,k) if g],mp
# --- a mesh being built ----------------------------------------------------------------------------------------
class Geo:
    def __init__(s,name='',bone='hips'): s.name=name; s.bone=bone; s.v=[]; s.nn=[]; s.w=[]; s.f=[]; s.n=0; s.rng=random.Random(zlib.crc32(name.encode())); s.tint=(1,1,1); s.info={}
    def add(s,V,F,mat,uv=None,tint=None,bone=None,w=None,isl=-1,smooth=True,nn=None):
        """V points, F faces, uv = one list of (u,v) per face or None (metres, by the way each face looks)"""
        V=np.asarray(V,float); i0=s.n; s.v.append(V); s.nn.append(np.zeros_like(V) if nn is None else np.asarray(nn,float)); s.n+=len(V); b=bone or s.bone
        s.w+=(w if w is not None else [((b,1.),)]*len(V)); o=(s.rng.random()*7,s.rng.random()*7); k=TILE.get(mat,1.); m=MATS.index(mat); t=tint or s.tint; t=tuple(min(1.,x*(.45 if mat=='dark' else 1.)) for x in t)
        for j,f in enumerate(F):
            if uv is not None: q=uv[j]
            else:
                P=V[list(f)]; n=np.cross(P[1]-P[0],P[-1]-P[0]); a=int(np.argmax(np.abs(n))); ij=[(1,2),(0,2),(0,1)][a]; q=[(p[ij[0]]/k+o[0],p[ij[1]]/k+o[1]) for p in P]
            s.f.append((tuple(i0+i for i in f),m,q,t,isl,smooth))
    def lathe(s,p,d,prof,n=16,mat='steel',up=(0,0,1),cap=(1,1),a0=0,a1=360,**k):
        """prof = [(along, radius)...]"""
        n=dn(n,5) if n>6 else n; B=basis(d,up); p=np.asarray(p,float); full=abs(a1-a0)>=359; m=n if full else n+1; an=np.radians(a0+(a1-a0)*np.arange(m)/n); C=np.stack([np.cos(an),np.sin(an)],1); V=[]; F=[]; U=[]; T=TILE.get(mat,1.); o=(s.rng.random()*5,s.rng.random()*5); L=0; ls=[0]
        for i in range(1,len(prof)): L+=math.hypot(prof[i][0]-prof[i-1][0],prof[i][1]-prof[i-1][1]); ls.append(L)
        rm=max(r for _,r in prof)
        for z,r in prof: V+=list(p+B[:,2]*z+(C*r)@B[:,:2].T)
        for i in range(len(prof)-1):
            for j in range(n):
                a,b=i*m+j,i*m+(j+1)%m; c,e=b+m,a+m; ua,ub=[2*math.pi*rm*q/n*abs(a1-a0)/360/T+o[0] for q in (j,j+1)]; va,vb=ls[i]/T+o[1],ls[i+1]/T+o[1]
                if prof[i][1]<1e-6: F.append((a,c,e)); U.append([(ua,va),(ub,vb),(ua,vb)])
                elif prof[i+1][1]<1e-6: F.append((a,b,e)); U.append([(ua,va),(ub,va),(ua,vb)])
                else: F.append((a,b,c,e)); U.append([(ua,va),(ub,va),(ub,vb),(ua,vb)])
        def capf(i,rev):
            q=[i*m+j for j in range(m)]; r=prof[i][1]; u=[(C[j][0]*r/T+o[0],C[j][1]*r/T+o[1]) for j in range(m)]; F.append(tuple(q[::-1] if rev else q)); U.append(u[::-1] if rev else u)
        if cap[0] and prof[0][1]>1e-6: capf(0,True)
        if cap[1] and prof[-1][1]>1e-6: capf(len(prof)-1,False)
        s.add(V,F,mat,uv=U,**k)
    def cyl(s,a,b,r,n=14,mat='steel',ch=.006,r2=None,**k):
        a=np.asarray(a,float); b=np.asarray(b,float); L=np.linalg.norm(b-a); r2=r if r2 is None else r2; c=min(ch,L*.4,r*.5,r2*.5)
        s.lathe(a,b-a,[(0,r-c),(c,r),(L-c,r2),(L,r2-c)] if c>0 else [(0,r),(L,r2)],n,mat,**k)
    def box(s,m,sx,sy,sz,mat='steel',c=.01,**k):
        """m = 4x4, box centred on it"""
        H=A(sx/2,sy/2,sz/2); c=min(c,*(H*.6)); V=[]; ix={}
        for sg in [(a,b,d) for a in(-1,1) for b in(-1,1) for d in(-1,1)]:
            for ax in range(3): ix[sg,ax]=len(V); V.append([sg[i]*(H[i] if i==ax else H[i]-c) for i in range(3)])
        V=np.array(V); F=[]
        def out(f): P=V[list(f)]; n=np.cross(P[1]-P[0],P[2]-P[0]); F.append(tuple(f) if <email>(0)>0 else tuple(f[::-1]))
        for ax in range(3):
            o=[i for i in range(3) if i!=ax]
            for d in(-1,1):
                q=[]
                for a,b in((-1,-1),(1,-1),(1,1),(-1,1)): g=[0,0,0]; g[ax]=d; g[o[0]]=a; g[o[1]]=b; q.append(ix[tuple(g),ax])
                out(q)
            for a in(-1,1):
                for b in(-1,1):
                    e=[]
                    for d,x in((-1,o[0]),(1,o[0]),(1,o[1]),(-1,o[1])): g=[0,0,0]; g[ax]=d; g[o[0]]=a; g[o[1]]=b; e.append(ix[tuple(g),x])
                    out(e)
        for sg in [(a,b,d) for a in(-1,1) for b in(-1,1) for d in(-1,1)]: out([ix[sg,0],ix[sg,1],ix[sg,2]])
        uv=[]; T=TILE.get(mat,1.); o=(s.rng.random()*7,s.rng.random()*7)
        for f in F:
            P=V[list(f)]; n=np.cross(P[1]-P[0],P[-1]-P[0]); i,j=[(1,2),(0,2),(0,1)][int(np.argmax(np.abs(n)))]; uv.append([(p[i]/T+o[0],p[j]/T+o[1]) for p in P])
        s.add(ap(m,V),F,mat,uv=uv,**k)
    def beam(s,a,b,w,h,mat='steel',up=(0,0,1),c=.01,**k): a=np.asarray(a,float); b=np.asarray(b,float); s.box(M4(basis(b-a,up),(a+b)/2),w,h,np.linalg.norm(b-a),mat,c,**k)
    def plate(s,m,poly,th,mat='steel',c=.006,holes=(),r=0,seg=3,**k):
        """flat outline in m's x,y, from z=0 to z=th"""
        p=ccw(poly); p=pround(p,r,seg) if r else p; hs=[ccw(h) for h in holes]; V=[]; F=[]; 
        def lay(z,ins): return [np.c_[poff(p,ins),np.full(len(p),z)]]+[np.c_[poff(h,-ins),np.full(len(h),z)] for h in hs]
        L=[lay(0,c),lay(c,0),lay(th-c,0),lay(th,c)] if c>0 else [lay(0,0),lay(th,0)]; off=[]
        for l in L:
            o=[]
            for q in l: o.append(len(V)); V+=list(q)
            off.append(o)
        for a in range(len(L)-1):
            for hi in range(len(L[0])):
                n=len(L[0][hi]); 
                for j in range(n):
                    q=(off[a][hi]+j,off[a][hi]+(j+1)%n,off[a+1][hi]+(j+1)%n,off[a+1][hi]+j); F.append(q if hi==0 else q[::-1])
        rg=[p]+hs; Q_,T,mp=tri(rg); inv={v:k_ for k_,v in mp.items()}; top=[off[-1][hi]+j for hi in range(len(rg)) for j in range(len(rg[hi]))]; bot=[off[0][hi]+j for hi in range(len(rg)) for j in range(len(rg[hi]))]
        for i in sorted({i for t in T for i in t}-set(inv)): inv[i]=len(top); top.append(len(V)); V.append((*Q_[i],th)); bot.append(len(V)); V.append((*Q_[i],0))
        for t in T: F.append(tuple(top[inv[i]] for i in t)); F.append(tuple(bot[inv[i]] for i in t[::-1]))
        s.add(ap(m,np.array(V)),F,mat,**k)
    def sweep(s,P,sec,N=None,mat='steel',closed=True,cap=True,w=None,up=(0,0,1),scale=None,**k):
        """a flat section carried along a path. N = which way is 'out' at each point"""
        P=np.asarray(P,float); T=nrm(np.gradient(P,axis=0)); sec=np.asarray(sec,float); n=len(sec); V=[]; ln=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
        if N is None:
            u=np.asarray(up,float); u=u-T[0]*(u@T[0]); u=nrm(u) if np.linalg.norm(u)>1e-3 else nrm(np.cross(T[0],(1,0,.1))); N=[u]
            for i in range(1,len(P)): v=N[-1]-T[i]*(N[-1]@T[i]); N.append(nrm(v))
        for i in range(len(P)): y=nrm(np.asarray(N[i],float)-T[i]*(np.asarray(N[i])@T[i])); x=np.cross(y,T[i]); q=sec*(scale[i] if scale is not None else 1); V+=list(P[i]+q[:,:1]*x+q[:,1:]*y)
        F=[]; U=[]; k0=TILE.get(mat,1.); pl=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.r_[sec,sec[:1]],axis=0),axis=1))]; o=(s.rng.random()*5,s.rng.random()*5)
        for i in range(len(P)-1):
            for j in range(n if closed else n-1):
                a,b=i*n+j,i*n+(j+1)%n; F.append((a,b,b+n,a+n)); U.append([(pl[j]/k0+o[0],ln[i]/k0+o[1]),(pl[j+1]/k0+o[0],ln[i]/k0+o[1]),(pl[j+1]/k0+o[0],ln[i+1]/k0+o[1]),(pl[j]/k0+o[0],ln[i+1]/k0+o[1])])
        if closed and cap: q=tuple(range(n)); e=(len(P)-1)*n; F+=[q[::-1],tuple(e+i for i in q)]; u=[(p[0]/k0,p[1]/k0) for p in sec]; U+=[u[::-1],u]
        s.add(V,F,mat,uv=U,w=([x for i in range(len(P)) for x in [w[i]]*n] if w is not None else None),**k)
    def hose(s,pts,r,n=8,mat='rubber',seg=5,bones=None,rib=0,**k):
        """a bent hose through points; bones = the bone at each point, blended between"""
        n=dn(n,4); seg=dn(seg,2); rib=rib if DET>=1 else 0
        p=np.asarray(pts,float); q=np.r_[[2*p[0]-p[1]],p,[2*p[-1]-p[-2]]]; P=[]; W=[]
        for i in range(len(p)-1):
            for j in range(seg+(i==len(p)-2)):
                t=j/seg; a,b,c,d=q[i:i+4]; P.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
                if bones: x,y=bones[i],bones[i+1]; u=t*t*(3-2*t); W.append(((x,1.),) if x==y or u<=0 else ((y,1.),) if u>=1 else ((x,1-u),(y,u)))
        an=np.arange(n)*2*math.pi/n; sc=None
        if rib: 
            P2=[];W2=[];sc=[]
            for i in range(len(P)-1):
                for h in range(rib): t=h/rib; P2.append(P[i]+(P[i+1]-P[i])*t); sc.append(1 if h%2 else 1.22); W2.append(W[i] if W else None)
            P=P2+[P[-1]]; sc.append(1); W=(W2+[W[-1]]) if W else W
        s.sweep(P,np.stack([np.cos(an),np.sin(an)],1)*r,mat=mat,w=W or None,scale=sc,**k)
    def bolts(s,c,d,R,cnt,r=.014,h=.012,mat='steel',a0=0,n=6,**k):
        B=basis(d); c=np.asarray(c,float)
        if DET<1 and r<.017: return
        for i in range(cnt): a=2*math.pi*i/cnt+a0; s.lathe(c+B[:,:2]@A(math.cos(a),math.sin(a))*R,d,[(-.004,r),(h*.75,r),(h,r*.72)],n,mat,cap=(0,1),**k)
    def drum(s,c,d,r,w,mat='steel',n=28,bolt=8,core='dark',cap2=None,**k):
        """a round joint housing on axis d, centred on c, w wide"""
        if DET<1 and r<.10: c=np.asarray(c,float); d=nrm(d); return s.lathe(c-d*w/2,d,[(0,r*.8),(w*.08,r),(w*.92,r),(w,r*.8)],n,mat,**k)
        c=np.asarray(c,float); d=nrm(d); q=c-d*w/2
        s.lathe(q,d,[(0,r*.60),(0,r*.88),(w*.06,r*.97),(w*.20,r*.97),(w*.22,r*.90),(w*.30,r*.90),(w*.32,r),(w*.68,r),(w*.70,r*.90),(w*.78,r*.90),(w*.80,r*.97),(w*.94,r*.97),(w,r*.88),(w,r*.60)],n,mat,cap=(0,0),**k)
        for g in(-1,1):
            e=c+d*g*w/2; s.lathe(e-d*g*.03,d*g,[(0,r*.60),(.012,r*.58),(.012,r*.42),(.03,r*.38),(.055,r*.36),(.062,r*.30)],max(12,n//2),core,cap=(0,1),**k); s.lathe(e+d*g*.028,d*g,[(0,r*.18),(.02,r*.17),(.024,r*.13)],6,cap2 or 'steel',cap=(0,1),**k)
            if bolt: s.bolts(e,d*g,r*.74,bolt,r=max(.008,r*.05),h=max(.008,r*.05),**k)
    def fork(s,c,d,axis,r,L,w,t,mat='dark',**k):
        """two ears round a joint at c, going off along d"""
        ax=nrm(axis); d=nrm(d); y=np.cross(ax,d); m0=np.stack([d,y,ax],1)
        a=np.radians(np.linspace(75,285,9)); po=[(math.cos(q)*r,math.sin(q)*r) for q in a]+[(L,-r*.62),(L,r*.62)]
        for g in(-1,1): s.plate(M4(m0,np.asarray(c,float)+ax*(g*(w/2+t/2)-t/2)),po,t,mat,.008,**k)
# --- a body shape: stations of the left half, top centre to bottom centre ---------------------------------------
def pchip(x,Y,xq):
    x=np.asarray(x,float); Y=np.asarray(Y,float); sh=Y.shape[1:]; Y=Y.reshape(len(x),-1); h=np.diff(x)[:,None]; d=np.diff(Y,axis=0)/h; m=np.zeros_like(Y)
    if len(x)>2:
        w1=2*h[1:]+h[:-1]; w2=h[1:]+2*h[:-1]; s=(d[:-1]*d[1:])>0
        with np.errstate(divide='ignore',invalid='ignore'): v=(w1+w2)/(w1/d[:-1]+w2/d[1:])
        m[1:-1]=np.where(s,v,0); m[0]=((2*h[0]+h[1])*d[0]-h[0]*d[1])/(h[0]+h[1]); m[-1]=((2*h[-1]+h[-2])*d[-1]-h[-1]*d[-2])/(h[-1]+h[-2]); m[0]=np.where(m[0]*d[0]<0,0,np.clip(m[0],-3*abs(d[0]),3*abs(d[0]))); m[-1]=np.where(m[-1]*d[-1]<0,0,np.clip(m[-1],-3*abs(d[-1]),3*abs(d[-1])))
    else: m[:]=d[0]
    xq=np.asarray(xq,float); i=np.clip(np.searchsorted(x,xq,'right')-1,0,len(x)-2); t=((xq-x[i])/(x[i+1]-x[i]))[:,None]; H=(x[i+1]-x[i])[:,None]
    return ((2*t**3-3*t**2+1)*Y[i]+(t**3-2*t**2+t)*H*m[i]+(-2*t**3+3*t**2)*Y[i+1]+(t**3-t**2)*H*m[i+1]).reshape((len(xq),)+sh)
class Cage:
    def __init__(s,st,soft=.03,half=True,nu=200,nv=120,tk=None,ring=False):
        """st: list of (centre, tilt in degrees, [(x,h)...]). half: mirrored across the middle. ring: the outline closes on itself"""
        C=np.array([q[0] for q in st],float); an=np.radians([q[1] for q in st]); K=np.array([q[2] for q in st],float); s.m=len(st)
        W=np.zeros((len(st),K.shape[1],3)); W[...,0]=C[:,None,0]+K[...,0]; W[...,1]=C[:,None,1]-K[...,1]*np.sin(an)[:,None]; W[...,2]=C[:,None,2]+K[...,1]*np.cos(an)[:,None]
        if ring: W=np.concatenate([W,W[:,:1]],1)
        d=np.linalg.norm(np.diff(C,axis=0),axis=1); s.us=np.r_[0,np.cumsum(d)]/d.sum(); u=np.linspace(0,1,nu); G=pchip(s.us,W,u)
        ln=np.linalg.norm(np.diff(W,axis=1),axis=2).mean(0); s.tk=np.r_[0,np.cumsum(ln)]/ln.sum() if tk is None else np.asarray(tk,float); t=np.linspace(0,1,nv); j=np.clip(np.searchsorted(s.tk,t,'right')-1,0,len(s.tk)-2); f=((t-s.tk[j])/(s.tk[j+1]-s.tk[j]))[None,:,None]; P=G[:,j]*(1-f)+G[:,j+1]*f
        r=int(soft*nv*3)+1; x=np.arange(-r,r+1); g=np.exp(-.5*(x/(soft*nv))**2); g/=g.sum()
        if ring: Q=np.concatenate([P[:,-1-r:-1],P,P[:,1:r+1]],1)
        elif half: fl=np.array([-1,1,1]); Q=np.concatenate([P[:,r:0:-1]*fl,P,P[:,-2:-r-2:-1]*fl],1)
        else: Q=np.concatenate([2*P[:,:1]-P[:,r:0:-1],P,2*P[:,-1:]-P[:,-2:-r-2:-1]],1)
        s.P=sum(g[i]*Q[:,i:i+nv] for i in range(2*r+1)); s.nu,s.nv=nu,nv; du=np.gradient(s.P,axis=0); dv=np.gradient(s.P,axis=1); s.du=np.linalg.norm(du,axis=2)*(nu-1); s.dv=np.linalg.norm(dv,axis=2)*(nv-1); N=np.cross(du,dv); s.N=nrm(N); c=s.P.mean(1,keepdims=True)
        if half and not ring: c=c*A(0,1,1)
        if np.mean(np.sum((s.P-c)*s.N,2))<0: s.N=-s.N; s.flip=True
        else: s.flip=False
        s.C=C
    def _b(s,G,a,b):
        a=np.clip(np.asarray(a,float),0,1)*(s.nu-1); b=np.clip(np.asarray(b,float),0,1)*(s.nv-1); i=np.minimum(a.astype(int),s.nu-2); j=np.minimum(b.astype(int),s.nv-2); f=a-i; g=b-j
        if G.ndim==3: f=f[...,None]; g=g[...,None]
        return (G[i,j]*(1-f)+G[i+1,j]*f)*(1-g)+(G[i,j+1]*(1-f)+G[i+1,j+1]*f)*g
    def at(s,a,b): return s._b(s.P,a,b)
    def nat(s,a,b): return nrm(s._b(s.N,a,b))
    def s_y(s,y): 
        c=s.P.mean(1)[:,1]; o=np.argsort(c); return float(np.interp(y,c[o],np.linspace(0,1,s.nu)[o]))
ISL=[]
def panel(g,cage,pts,name='',gap=.008,lift=0.,thick=.03,ch=.008,r=.03,step=.15,feat=None,back='inner',bone=None,w=None,tag='',flat=False,rim='dark'):
    """armour cut from a body shape. pts = outline in the shape's own (along, around). lift = metres off the shape, or (at the start, at the end)"""
    q=np.asarray(pts,float); a0,b0=q.min(0); a1,b1=q.max(0); gs,gt=np.meshgrid(np.linspace(a0,a1,9),np.linspace(b0,b1,9)); Lu=float(cage._b(cage.du,gs,gt).mean()); Lv=float(cage._b(cage.dv,gs,gt).mean())
    lf=lift if callable(lift) else (lambda a,b,L=lift: np.full(np.shape(a),L) if np.isscalar(L) else L[0]+(L[1]-L[0])*np.clip((a-a0)/max(a1-a0,1e-9),0,1))
    met=ccw(np.c_[(q[:,0]-a0)*Lu,(q[:,1]-b0)*Lv]); o0=poff(met,gap); o0=pround(o0,r) if r else o0; o0=resamp(o0,step); o1=poff(o0,ch); mg=ch+thick*.8
    lo=o0.min(0)-mg; hi=o0.max(0)+mg; xs=np.arange(lo[0]+step*.5,hi[0],step); ys=np.arange(lo[1]+step*.5,hi[1],step); G=np.array([(x+(step*.5 if k%2 else 0),y) for k,y in enumerate(ys) for x in xs]) if len(xs) and len(ys) else np.zeros((0,2))
    if len(G): G=G[inside(G,poff(o1,step*.38))] if len(G) else G
    def S(p,h): a=a0+p[:,0]/Lu; b=b0+p[:,1]/Lv; return cage.at(a,b)+cage.nat(a,b)*(lf(a,b)+h)[:,None] if np.ndim(h) else cage.at(a,b)+cage.nat(a,b)*(lf(a,b)+h)[:,None]
    Vt,T,mp=tri([o1],G); isl=len(ISL); n=len(o0); V=[]; F=[]; U=[]; uv=lambda p:(p[0]-lo[0],p[1]-lo[1])
    top=S(Vt,0.); r0=S(o0,-ch); outw=nrm(o0-poff(o0,.01)); rb=S(o0,-thick); inv={v:k for k,v in mp.items()}
    base=0; V=np.concatenate([top,r0,rb]); k1=len(top); k2=k1+n; eu=[uv(o0[j]+outw[j]*.001) for j in range(n)]; eb=[uv(o0[j]+outw[j]*(mg-.004)) for j in range(n)]
    fl=cage.flip
    def f_(t,u): F.append(tuple(t) if not fl else tuple(t[::-1])); U.append(list(u) if not fl else list(u[::-1]))
    # the shape's (along, around) may be left- or right-handed: test one triangle against the outward direction
    t=max(T,key=lambda t: area(Vt[list(t)])); nn=np.cross(top[t[1]]-top[t[0]],top[t[2]]-top[t[0]]); c=Vt[list(t)].mean(0)[None]; fl=(<email>(a0+c[:,0]/Lu,b0+c[:,1]/Lv)[0])<0
    for t in T: f_(t,[uv(Vt[i]) for i in t])
    for j in range(n): i,k=j,(j+1)%n; a,b=mp[i],mp[k]; f_((k1+i,k1+k,b,a),[eu[i],eu[k],uv(Vt[b]),uv(Vt[a])]); f_((k2+i,k2+k,k1+k,k1+i),[eb[i],eb[k],eu[k],eu[i]])
    nn=np.zeros_like(V); nn[:k1]=cage.nat(a0+Vt[:,0]/Lu,b0+Vt[:,1]/Lv); g.add(V,F,'skin',uv=U,isl=isl,bone=bone,w=w,nn=nn)
    G2=np.array([(x,y) for y in np.arange(lo[1]+.2,hi[1],.32) for x in np.arange(lo[0]+.2,hi[0],.32)]); G2=G2[inside(G2,poff(o0,.12))] if len(G2) else None
    if back:
        Vb,Tb,_=tri([o0],G2 if G2 is not None and len(G2) else None); g.add(S(Vb,-thick),[tuple(t[::-1]) if not fl else tuple(t) for t in Tb],back,bone=bone)
    sz=hi-lo; gx,gy=np.meshgrid(np.linspace(0,sz[0],40),np.linspace(0,sz[1],40)); pp=np.c_[gx.ravel()+lo[0],gy.ravel()+lo[1]]; aa,bb=a0+pp[:,0]/Lu,b0+pp[:,1]/Lv
    ISL.append(dict(name=name or g.name,piece=g.name,tag=tag,w=float(sz[0]),h=float(sz[1]),outline=(o0-lo).tolist(),feat=feat or {},bb=[float(x) for x in (met.min(0)-lo).tolist()+(met.max(0)-lo).tolist()],pos=cage.at(aa,bb).reshape(40,40,3),nor=cage.nat(aa,bb).reshape(40,40,3)))
    return isl
def rib(g,cage,a,b0,b1,inset,w,h,mat='dark',n=18,**k):
    """a hoop that follows the body shape at one place along it"""
    t=np.linspace(b0,b1,n); N=cage.nat(np.full(n,a),t); g.sweep(cage.at(np.full(n,a),t)-N*inset,[(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)],N=N,mat=mat,**k)
def rail(g,cage,b,a0,a1,inset,w,h,mat='dark',n=14,**k):
    a=np.linspace(a0,a1,n); N=cage.nat(a,np.full(n,b)); g.sweep(cage.at(a,np.full(n,b))-N*inset,[(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)],N=N,mat=mat,**k)
# --- pistons: a body on one bone, a rod on another, always pointing at each other --------------------------------
CELLS={}   # name -> (u0,v0,u1,v1) on the decal sheet
CL=[]
def decal(g,cage,a,b,w,h,cell,rot=0.,lift=.004,bone=None,n=5):
    p=cage.at(np.array([a]),np.array([b]))[0]; e=1e-3; pa=(cage.at(np.array([min(1,a+e)]),np.array([b]))[0]-cage.at(np.array([max(0,a-e)]),np.array([b]))[0])/((min(1,a+e)-max(0,a-e))); pb=(cage.at(np.array([a]),np.array([min(1,b+e)]))[0]-cage.at(np.array([a]),np.array([max(0,b-e)]))[0])/((min(1,b+e)-max(0,b-e))); la,lb=np.linalg.norm(pa),np.linalg.norm(pb)
    # read left to right with the nose on the reader's left: +along = left, +round = down
    c,s_=math.cos(math.radians(rot)),math.sin(math.radians(rot)); V=[];nn=[];u0,v0,u1,v1=CELLS[cell]; uv=[]
    for i in range(n):
        for j in range(n): x=(i/(n-1)-.5)*w; y=(j/(n-1)-.5)*h; xx,yy=x*c-y*s_,x*s_+y*c; q=(np.array([a-xx/la]),np.array([b+yy/lb])); N=cage.nat(*q)[0]; V.append(cage.at(*q)[0]+N*lift); nn.append(N); uv.append((u0+(u1-u0)*i/(n-1),1-(v0+(v1-v0)*j/(n-1))))
    F=[(i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1) for i in range(n-1) for j in range(n-1)]; V=np.array(V); m=np.cross(V[F[0][1]]-V[F[0][0]],V[F[0][3]]-V[F[0][0]]); F=[f[::-1] for f in F] if m@nn[0]<0 else F; CL.append((u0,u1)); g.add(V,F,'decal',uv=[[uv[i] for i in f] for f in F],isl=-1-len(CL),bone=bone,nn=nn)
PIST=[]
def piston(g,name,a,ba,b,bb,r,mat='dark',mid=.56,n=14,tint=None):
    """a on bone ba (the thick body), b on bone bb (the shiny rod)"""
    a=np.asarray(a,float); b=np.asarray(b,float); d=b-a; L=np.linalg.norm(d); u=d/L; A1,B1=name+'_a',name+'_b'; PIST.append((A1,ba,a,B1,bb,b)); ax=basis(u)[:,0]
    body=L*mid; k=dict(tint=tint) if tint else {}
    g.lathe(a-ax*r*.9,ax,[(0,r*.7),(r*.15,r*.85),(r*1.65,r*.85),(r*1.8,r*.7)],12,'steel',bone=A1); g.lathe(a+u*r*.55,u,[(0,r*.62),(r*.3,r*.98),(r*.75,r),(r*.8,r*1.12),(r*1.25,r*1.12),(r*1.3,r),(body-r*1.6,r),(body-r*1.55,r*1.14),(body-r*.9,r*1.14),(body-r*.7,r*.8),(body-r*.7,r*.56)],n,mat,cap=(1,0),bone=A1,**k)
    g.lathe(b-u*(L-r*2.2),u,[(0,r*.52),(L-r*3.0,r*.52)],max(10,n-2),'chrome',cap=(1,0),bone=B1); g.lathe(b-u*r*1.5,u,[(0,r*.55),(r*.1,r*.72),(r*.6,r*.72),(r*.9,r*.5)],10,'steel',bone=B1); g.lathe(b-ax*r*.8,ax,[(0,r*.62),(r*.12,r*.76),(r*1.48,r*.76),(r*1.6,r*.62)],12,'steel',bone=B1)
# --- mirror + Blender mesh ---------------------------------------------------------------------------------------
def flipname(b): return b[:-2]+('.R' if b.endswith('.L') else '.L') if b[-2:] in('.L','.R') else (b.replace('.L_','.R_') if '.L_' in b else b)
def mirror(g,name=None):
    m=Geo(name or flipname(g.name),flipname(g.bone)); m.n=g.n; m.v=[v*A(-1,1,1) for v in g.v]; m.nn=[v*A(-1,1,1) for v in g.nn]; m.w=[tuple((flipname(b),w) for b,w in x) for x in g.w]; m.f=[(f[::-1],a,(q[::-1] if i>-2 else [(CL[-2-i][0]+CL[-2-i][1]-u,v) for u,v in q][::-1]),t,i,sm) for f,a,q,t,i,sm in g.f]; m.info=dict(g.info); return m
def mirror_pist(): 
    for A1,ba,a,B1,bb,b in list(PIST):
        if '.L' in A1: PIST.append((flipname(A1),flipname(ba),a*A(-1,1,1),flipname(B1),flipname(bb),b*A(-1,1,1)))
def pack(size=4096,pad=6):
    """place every island on one square picture. returns metres->pixels and each island's corner"""
    o=sorted(range(len(ISL)),key=lambda i:-max(ISL[i]['h'],.0)); 
    def tryit(k):
        sky=[(0,0,size)]; at={}
        for i in o:
            w=int(math.ceil(ISL[i]['w']*k))+pad*2; h=int(math.ceil(ISL[i]['h']*k))+pad*2; best=None
            for j in range(len(sky)):
                x=sky[j][0]; 
                if x+w>size: break
                y=0; q=j; left=w
                while left>0: y=max(y,sky[q][1]); left-=sky[q][2]-max(0,x-sky[q][0]) if q==j else sky[q][2]; q+=1
                if y+h<=size and (best is None or y+h<best[0]): best=(y+h,x,y)
            if best is None: return None
            _,x,y=best; at[i]=(x+pad,y+pad); ns=[]; 
            for (sx,sy,sw) in sky:
                e=sx+sw
                if e<=x or sx>=x+w: ns.append((sx,sy,sw)); continue
                if sx<x: ns.append((sx,sy,x-sx))
                if e>x+w: ns.append((x+w,sy,e-x-w))
            ns.append((x,y+h,w)); ns.sort(); sky=ns
        return at
    lo,hi=50,3000; r=None
    for _ in range(22):
        m=(lo+hi)/2; t=tryit(m)
        if t: lo=m; r=(m,t)
        else: hi=m
    return r
MATOBJ={}
def material(n):
    if n not in MATOBJ: m=bpy.data.materials.new(n); m.use_nodes=True; MATOBJ[n]=m
    return MATOBJ[n]
def to_obj(g,origin,pk,size=4096):
    """origin = the bone's resting place (pieces are stored relative to it); None = leave in place"""
    V=np.concatenate(g.v) if g.v else np.zeros((0,3)); o=np.zeros(3) if origin is None else np.asarray(origin,float); me=bpy.data.meshes.new(g.name); me.from_pydata((V-o).tolist(),[],[f[0] for f in g.f]); used=sorted({f[1] for f in g.f})
    for m in used: me.materials.append(material(MATS[m]))
    me.polygons.foreach_set('material_index',[used.index(f[1]) for f in g.f]); me.polygons.foreach_set('use_smooth',[f[5] for f in g.f]); uv=[]; col=[]
    k,at=pk if pk else (1,{})
    for f in g.f:
        if f[4]>=0 and pk: x,y=at[f[4]]; uv+=[c for q in f[2] for c in ((x+q[0]*k)/size,1-(y+q[1]*k)/size)]
        else: uv+=[c for q in f[2] for c in q]
        col+=[*f[3],1.]*len(f[0])
    me.uv_layers.new(name='UVMap').data.foreach_set('uv',uv); c=me.color_attributes.new('Color','FLOAT_COLOR','CORNER'); c.data.foreach_set('color',col); me.validate(clean_customdata=False); me.set_sharp_from_angle(angle=math.radians(34)); me.update(); Q=np.concatenate(g.nn) if g.nn else np.zeros((0,3))
    if len(Q) and np.abs(Q).max()>0:
        cn=np.zeros(len(me.loops)*3); me.corner_normals.foreach_get('vector',cn); cn=cn.reshape(-1,3); ls=0
        for f in g.f:
            n=len(f[0]); q=Q[list(f[0])]
            if (f[4]>=0 or f[4]<-1) and (np.abs(q).sum(1)>0).all(): cn[ls:ls+n]=q
            ls+=n
        me.normals_split_custom_set(cn.tolist())
    ob=bpy.data.objects.new(g.name,me); bpy.context.scene.collection.objects.link(ob); return ob
