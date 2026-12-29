# The house kit: builds shapes from plain numbers (no Blender needed). Blender space: z up, the Trike faces -y, metres.
# Every surface gets two sets of picture numbers: uv0 = a place on the shared sheet (tex/col.png), uv1 = its own place on the light sheet (soft dark + lamp glow).
import math, random, zlib, json, os
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=json.load(open(HERE+'/../tex/cells.json')); SH=2048.
DET=1.0     # 1 = the full one, .5 = the light one for phones
A=lambda *p: np.array(p,float)
def nrm(v): v=np.asarray(v,float); return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-12)
def basis(d,up=(0,0,1)):
    z=nrm(d); x=np.cross(up,z)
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
def dn(n,lo=4): return n if DET>=1 else max(lo,int(round(n*DET)))
# how many metres one cell of the sheet stands for (along, across). 'strip' cells are whole boards
SIZE={'tin':(1.,1.),'steel':(.9,.9),'cloth':(.9,.9),'quilt':(1.35,1.35),'shing':(1.05,1.05),'woodg':(1.3,.45),'ptin':(1.1,.55),'rug':(1.7,1.06),'wool':(.6,.45),'rope':(.55,.1),'straw':(.5,.19),'brass':(.45,.45),'iron':(.5,.5),'leath':(.45,.45),'print':(.85,.85),'plain':(1.6,.2),'stripe':(1.2,.45),'brick':(.85,.32),'books':(.9,.17),'leaf':(.12,.08)}
STRIP={'wood':(2.3,.15),'pwood':(2.3,.15)}
SOLIDC={'glow','ember','blue','white','black','soil','enam','glass'}
GLOW={'glow':1.,'ember':.9,'blue':1.}
MEAN={}
FITS=False      # True for the gear and loot sheets: every side of a thing gets one whole cell, so its worn edges sit on its edges
def use(pre):
    """switch to another sheet: 'l' loot, 'g' gear"""
    global CELL,SH,FITS; CELL=json.load(open(HERE+'/../tex/%scells.json'%pre)); SH=1024.; FITS=True; SIZE.update(ropet=(.26,.1)); GLOW.update(cellt=1.,coilt=1.,lens=1.)
def tubev(m): return 'woodg' if m=='wood' and 'woodg' in CELL else m+'t' if m+'t' in CELL else m
class Geo:
    def __init__(s,name,origin=(0,0,0),den=1.): s.name=name; s.o=A(*origin); s.den=den; s.rng=random.Random(zlib.crc32(name.encode())); s.P=[]   # list of primitives
    def tris(s): return sum(len(f)-2 for p in s.P for f in p['F'])
    def add(s,V,F,mat,uv,isl=None,cut=None,tint=(1,1,1),fit=False,sm=38,den=None,glow=0.,lay='u',cell=None):
        """uv = per face a list of (along, across) in metres. isl = island number per face (light sheet). cut = the same for the shared sheet"""
        n=len(F); isl=[0]*n if isl is None else list(isl); cut=isl if cut is None else list(cut); U0=[None]*n; r=s.rng; G={}
        for i,c in enumerate(cut): G.setdefault(c,[]).append(i)
        for c,L in G.items():
            Q=np.concatenate([np.asarray(uv[i],float) for i in L]); lo=Q.min(0); sz=np.maximum(Q.max(0)-lo,1e-6)
            if mat in STRIP: cn=cell or '%s%d'%(mat,r.randrange(8)); T=STRIP[mat]
            else: cn=cell or mat; T=SIZE.get(cn,(1.,1.))
            x,y,w,h=CELL[cn]; ins=2.5; w-=2*ins; h-=2*ins; x+=ins; y+=ins; fl=r.random()<.5; fv=r.random()<.5; ft=fit or ('r' if FITS else False)
            if cn in SOLIDC or mat in SOLIDC: a0,a1,b0,b1=.5,.5,.5,.5; fl=fv=False
            elif ft: a0,a1,b0,b1=0.,1.,0.,1.; fl,fv=(fl,fv) if ft=='r' else (False,False)
            else:
                fa=min(1.,sz[0]/T[0]); fb=min(1.,sz[1]/T[1])
                if mat in STRIP:
                    if fa>.42: fa=1.
                    a0=0. if fa==1. else r.choice([0.,1-fa,r.random()*(1-fa)]); fb=1. if sz[1]>.055 else max(.10,fb); b0=0. if fb==1. else .12+r.random()*(.76-min(fb,.76))
                else: a0=r.random()*(1-fa); b0=r.random()*(1-fb); 
                if cn in('tin','shing','print','rug','stripe'): fl=fv=False
                a1=a0+fa; b1=b0+fb
            for i in L:
                q=(np.asarray(uv[i],float)-lo)/sz; 
                if fl: q[:,0]=1-q[:,0]
                if fv: q[:,1]=1-q[:,1]
                U0[i]=np.c_[(x+(a0+(a1-a0)*q[:,0])*w)/SH,(y+(b0+(b1-b0)*q[:,1])*h)/SH]
        s.P.append(dict(V=np.asarray(V,float),F=[tuple(f) for f in F],U0=U0,U1=[np.asarray(q,float) for q in uv],isl=isl,tint=tuple(tint),sm=sm,den=den if den is not None else 1.,mat=mat,glow=max(glow,GLOW.get(mat,0.))))
        return s.P[-1]
    # ---- shapes ----
    def quad(s,p,mat,tint=(1,1,1),fit=False,two=False,wh=None,**k):
        """four corners, seen counter-clockwise; the first side runs along the picture, left to right, then up"""
        p=np.asarray(p,float); w=np.linalg.norm(p[1]-p[0]); h=np.linalg.norm(p[3]-p[0]); u=[(0,h),(w,h),(w,0),(0,0)]; s.add(p,[(0,1,2,3)],mat,[u],tint=tint,fit=fit,**k)
        if two: s.add(p,[(3,2,1,0)],mat,[u[::-1]],tint=tint,fit=fit,**k)
    def box(s,m,sx,sy,sz,mat='steel',c=0.,skip='',tint=(1,1,1),grain=None,**k):
        """centred on m. skip = sides nobody sees, like '-z+x' in its own axes. Boards: the grain runs along the longest side"""
        m=M4(None,m) if np.shape(m)==(3,) else np.asarray(m,float); H=A(sx,sy,sz)/2; c=min(c,*(H*.7)) if DET>=1 or c>.03 else 0; g=int(np.argmax(H)) if grain is None else grain; V=[]; F=[]; U=[]; I=[]; n=0; sk={skip[i:i+2] for i in range(0,len(skip),2)}
        for ax in range(3):
            o=[i for i in range(3) if i!=ax]; o=o if o[0]==g or (o[1]!=g and H[o[0]]>=H[o[1]]) else o[::-1]
            for d in(-1,1):
                nm='-+'[d>0]+'xyz'[ax]; isl=ax*2+(d>0)
                if nm in sk: continue
                q=[]
                for a,b in((-1,-1),(1,-1),(1,1),(-1,1)): v=np.zeros(3); v[ax]=d*H[ax]; v[o[0]]=a*(H[o[0]]-c); v[o[1]]=b*(H[o[1]]-c); q.append(v)
                polys=[q]
                if c>0:   # bevels go with the side they lean to: every side takes the two edges along its long way
                    for b in(-1,1):
                        if ('-+'[b>0]+'xyz'[o[1]]) in sk: pass
                        if ax<o[1]: e=[]
                        else: continue
                        for a,(da,db) in((-1,(d*H[ax],b*(H[o[1]]-c))),(1,(d*H[ax],b*(H[o[1]]-c))),(1,(d*(H[ax]-c),b*H[o[1]])),(-1,(d*(H[ax]-c),b*H[o[1]]))): v=np.zeros(3); v[ax]=da; v[o[1]]=db; v[o[0]]=a*(H[o[0]]-c); e.append(v)
                        polys.append(e)
                    for a in(-1,1):
                        if ax<o[0]: e=[]
                        else: continue
                        for b,(da,db) in((-1,(d*H[ax],a*(H[o[0]]-c))),(1,(d*H[ax],a*(H[o[0]]-c))),(1,(d*(H[ax]-c),a*H[o[0]])),(-1,(d*(H[ax]-c),a*H[o[0]]))): v=np.zeros(3); v[ax]=da; v[o[0]]=db; v[o[1]]=b*(H[o[1]]-c); e.append(v)
                        polys.append(e)
                    if ax==0:
                        for a in(-1,1):
                            for b in(-1,1):
                                e=[]; S=[0,0,0]; S[0]=d; S[1]=a; S[2]=b
                                for t in range(3): v=np.array([S[i]*(H[i]-(0 if i==t else c)) for i in range(3)]); e.append(v)
                                polys.append(e)
                for e in polys:
                    e=np.array(e); nn=np.cross(e[1]-e[0],e[2]-e[0]); e=e if <email>(0)>0 else e[::-1]; F.append(tuple(range(n,n+len(e)))); n+=len(e); V+=list(e); U.append([(v[o[0]]+(c if False else 0),v[o[1]]) for v in e]); I.append(isl)
        if not V: return
        V=np.array(V); 
        if c>0: V,F=weld(V,F)
        s.add(ap(m,V),F,mat,U,I,tint=tint,sm=50 if c>0 else 20,**k)
    def board(s,a,b,w,t,up=(0,0,1),mat='wood',tint=(1,1,1),var=.28,skip='',**k):
        """a plank from a to b, w wide, t thick; up = the way its flat side looks. Its own axes: x across, y up, z along"""
        a=np.asarray(a,float); b=np.asarray(b,float); q=1-var/2+var*s.rng.random(); L=np.linalg.norm(b-a); z=(b-a)/L; y=np.asarray(up,float); y=nrm(y-z*(y@z)); x=np.cross(y,z); s.box(M4(np.stack([x,y,z],1),(a+b)/2),w,t,L,mat,0.,skip,tuple(min(1.6,e*q) for e in tint),2,**k)
    def beam(s,a,b,w,h,mat='wood',up=(0,0,1),c=0.,tint=(1,1,1),skip='',**k): a=np.asarray(a,float); b=np.asarray(b,float); s.box(M4(basis(b-a,up),(a+b)/2),w,h,np.linalg.norm(b-a),mat,c,skip,tint,2,**k)
    def lathe(s,p,d,prof,n=16,mat='steel',up=(0,0,1),cap=(1,1),tint=(1,1,1),a0=0,a1=360,fitv=False,**k):
        n=dn(n,5) if n>6 else min(n,5) if DET<1 else n; B=basis(d,up); p=np.asarray(p,float); full=abs(a1-a0)>=359; m=n if full else n+1; an=np.radians(a0+(a1-a0)*np.arange(m)/n); Cc=np.stack([np.cos(an),np.sin(an)],1); V=[]; F=[]; U=[]; I=[]; L=0; ls=[0]; mt=tubev(mat)
        for i in range(1,len(prof)): L+=math.hypot(prof[i][0]-prof[i-1][0],prof[i][1]-prof[i-1][1]); ls.append(L)
        rm=max(r for _,r in prof); per=2*math.pi*rm*abs(a1-a0)/360
        for z,r in prof: V+=list(p+B[:,2]*z+(Cc*r)@B[:,:2].T)
        for i in range(len(prof)-1):
            for j in range(n):
                a,b=i*m+j,i*m+(j+1)%m; c,e=b+m,a+m; ua,ub=per*j/n,per*(j+1)/n; va,vb=ls[i],ls[i+1]
                if prof[i][1]<1e-6: F.append((a,c,e)); U.append([(va,(ua+ub)/2),(vb,ub),(vb,ua)])
                elif prof[i+1][1]<1e-6: F.append((a,b,e)); U.append([(va,ua),(va,ub),(vb,(ua+ub)/2)])
                else: F.append((a,b,c,e)); U.append([(va,ua),(va,ub),(vb,ub),(vb,ua)])
                I.append(0)
        def capf(i,rev,k_):
            q=[i*m+j for j in range(m)]; r=prof[i][1]; u=[(Cc[j][0]*r,Cc[j][1]*r) for j in range(m)]; o=len(V); V.extend([V[x] for x in q]); q=[o+j for j in range(m)]; F.append(tuple(q[::-1] if rev else q)); U.append(u[::-1] if rev else u); I.append(k_)
        if cap[0] and prof[0][1]>1e-6: capf(0,True,1)
        if cap[1] and prof[-1][1]>1e-6: capf(len(prof)-1,False,2)
        if FITS and mt!=mat:      # round ends take the flat picture, the wall takes the one that closes on itself
            for t,m_ in((0,mt),(1,mat if mat in CELL else mt)):
                L_=[i for i in range(len(F)) if (I[i]>0)==(t>0)]
                if L_: s.add(np.array(V),[F[i] for i in L_],m_,[U[i] for i in L_],[I[i] for i in L_],tint=tint,**k)
            return
        s.add(np.array(V),F,mt,U,I,tint=tint,**k)
    def cyl(s,a,b,r,n=12,mat='steel',ch=0.,r2=None,**k):
        a=np.asarray(a,float); b=np.asarray(b,float); L=np.linalg.norm(b-a); r2=r if r2 is None else r2; c=min(ch,L*.4,r*.5,r2*.5) if DET>=1 else 0
        s.lathe(a,b-a,[(0,r-c),(c,r),(L-c,r2),(L,r2-c)] if c>0 else [(0,r),(L,r2)],n,mat,**k)
    def sweep(s,P,sec,N=None,mat='steel',closed=True,cap=True,up=(0,0,1),scale=None,tint=(1,1,1),step=None,**k):
        P=np.asarray(P,float); T=nrm(np.gradient(P,axis=0)); sec=np.asarray(sec,float); n=len(sec); V=[]; ln=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; mt=tubev(mat)
        if N is None:
            u=np.asarray(up,float); u=u-T[0]*(u@T[0]); u=nrm(u) if np.linalg.norm(u)>1e-3 else nrm(np.cross(T[0],(1,0,.1))); N=[u]
            for i in range(1,len(P)): v=N[-1]-T[i]*(N[-1]@T[i]); N.append(nrm(v))
        for i in range(len(P)): y=nrm(np.asarray(N[i],float)-T[i]*(np.asarray(N[i])@T[i])); x=np.cross(y,T[i]); q=sec*(scale[i] if scale is not None else 1); V+=list(P[i]+q[:,:1]*x+q[:,1:]*y)
        F=[]; U=[]; I=[]; C=[]; pl=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.r_[sec,sec[:1]],axis=0),axis=1))]; step=step or SIZE.get(mt,(1,1))[0]*1.6; c0=0; l0=0
        for i in range(len(P)-1):
            if ln[i+1]-l0>step and ln[i]>l0: c0+=1; l0=ln[i]
            for j in range(n if closed else n-1): a,b=i*n+j,i*n+(j+1)%n; F.append((a,b,b+n,a+n)); U.append([(ln[i],pl[j]),(ln[i],pl[j+1]),(ln[i+1],pl[j+1]),(ln[i+1],pl[j])]); I.append(0); C.append(c0)
        if closed and cap: q=tuple(range(n)); e=(len(P)-1)*n; F+=[q[::-1],tuple(e+i for i in q)]; u=[(p[0],p[1]) for p in sec]; U+=[u[::-1],u]; I+=[1,2]; C+=[901,902]
        s.add(V,F,mt,U,I,C,tint=tint,**k)
    def hose(s,pts,r,n=8,mat='steel',seg=4,scale=None,**k):
        """a bent pipe or rope through points"""
        n=dn(n,4) if n>3 else n; seg=dn(seg,1); p=np.asarray(pts,float); q=np.r_[[2*p[0]-p[1]],p,[2*p[-1]-p[-2]]]; P=[]
        for i in range(len(p)-1):
            for j in range(seg+(i==len(p)-2)): t=j/seg; a,b,c,d=q[i:i+4]; P.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
        an=np.arange(n)*2*math.pi/n; s.sweep(P,np.stack([np.cos(an),np.sin(an)],1)*r,mat=mat,scale=scale,**k)
    def rope(s,pts,r=.012,n=5,sag=0.,seg=4,tint=(1,1,1),**k):
        p=[np.asarray(q,float) for q in pts]
        if sag and len(p)==2: a,b=p; p=[a+(b-a)*t-A(0,0,sag*4*t*(1-t)) for t in np.linspace(0,1,dn(6,3))]; seg=1
        k.setdefault('cap',False); n=3 if DET<1 else n
        s.hose(p,r,n,'rope',seg,tint=tint,**k)
    def sheet(s,fn,nu,nv,mat='cloth',two=True,tint=(1,1,1),th=0.,fit=False,flip=False,**k):
        """a cloth: fn(u,v) -> point, u along the picture (left to right), v down. two = seen from both sides"""
        nu,nv=dn(nu,2),dn(nv,2); u,v=np.meshgrid(np.linspace(0,1,nu+1),np.linspace(0,1,nv+1),indexing='ij'); X=np.array([[fn(a,b) for a,b in zip(x,y)] for x,y in zip(u,v)],float); lu=np.linalg.norm(np.diff(X,axis=0),axis=2).sum(0).max(); lv=np.linalg.norm(np.diff(X,axis=1),axis=2).sum(1).max(); V=X.reshape(-1,3); m=nv+1; F=[]; U=[]
        for i in range(nu):
            for j in range(nv): f=(i*m+j,i*m+j+1,(i+1)*m+j+1,(i+1)*m+j); F.append(f); U.append([(q//m/nu*lu,q%m/nv*lv) for q in f])
        if flip: F=[f[::-1] for f in F]; U=[q[::-1] for q in U]
        s.add(V,F,mat,U,tint=tint,fit=fit,sm=80,**k)
        if two:
            W=V
            nn=np.zeros_like(V)     # the other side sits a hair behind, so the two do not shade each other black
            for f in F: q=np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]]); nn[list(f)]+=q
            W=V-nrm(nn)*(th or .004)
            s.add(W,[f[::-1] for f in F],mat,[q[::-1] for q in U],tint=tint,fit=fit,sm=80,**k)
    def plate(s,m,poly,th,mat='steel',tint=(1,1,1),skip='',c=0.,**k):
        """a flat outline in m's x,y from z=0 to z=th"""
        p=np.asarray(poly,float); a=.5*np.sum(p[:,0]*np.roll(p[:,1],-1)-np.roll(p[:,0],-1)*p[:,1]); p=p if a>0 else p[::-1]; n=len(p); T=ears(p); V=[]; F=[]; U=[]; I=[]; c=c if DET>=1 else 0
        if c>0: return s._bevel(m,p,th,mat,tint,skip,c,T,**k)
        if 't' not in skip: o=len(V); V+=[(*q,th) for q in p]; F+=[tuple(o+i for i in t) for t in T]; U+=[[tuple(p[i]) for i in t] for t in T]; I+=[0]*len(T)
        if 'b' not in skip: o=len(V); V+=[(*q,0.) for q in p]; F+=[tuple(o+i for i in t[::-1]) for t in T]; U+=[[tuple(p[i]) for i in t[::-1]] for t in T]; I+=[1]*len(T)
        if 'e' not in skip:
            l=np.r_[0,np.cumsum(np.linalg.norm(np.roll(p,-1,0)-p,axis=1))]
            for i in range(n): j=(i+1)%n; o=len(V); V+=[(*p[i],0.),(*p[j],0.),(*p[j],th),(*p[i],th)]; F.append((o,o+1,o+2,o+3)); U.append([(l[i],0),(l[i+1],0),(l[i+1],th),(l[i],th)]); I.append(2)
        s.add(ap(m if np.shape(m)==(4,4) else M4(None,m),np.array(V)),F,mat,U,I,tint=tint,**k)
    def _bevel(s,m,p,th,mat,tint,skip,c,T,**k):
        a=np.roll(p,1,0); b=np.roll(p,-1,0); e0=nrm(p-a); e1=nrm(b-p); n0=np.stack([-e0[:,1],e0[:,0]],1); n1=np.stack([-e1[:,1],e1[:,0]],1); mm=nrm(n0+n1); q=p+mm*(c/np.maximum((mm*n0).sum(1),.45))[:,None]; n=len(p); V=[]; F=[]; U=[]; I=[]
        def ring(o,z): i=len(V); V.extend([(*x,z) for x in o]); return i
        t0,t1=ring(q,th),ring(p,th-c); b1,b0=ring(p,c if 'b' not in skip else 0),ring(q,0)
        F+=[tuple(t0+i for i in t) for t in T]; U+=[[tuple(p[i]) for i in t] for t in T]; I+=[0]*len(T)
        if 'b' not in skip: F+=[tuple(b0+i for i in t[::-1]) for t in T]; U+=[[tuple(p[i]) for i in t[::-1]] for t in T]; I+=[1]*len(T)
        l=np.r_[0,np.cumsum(np.linalg.norm(np.roll(p,-1,0)-p,axis=1))]; mg=1.0+c/max(1e-6,np.ptp(p,0).max())
        for i in range(n):
            j=(i+1)%n; F.append((t1+i,t1+j,t0+j,t0+i)); U.append([tuple(p[i]),tuple(p[j]),tuple(q[j]),tuple(q[i])]); I.append(0); F.append((b1+i,b1+j,t1+j,t1+i)); U.append([(l[i],0),(l[i+1],0),(l[i+1],th),(l[i],th)]); I.append(2)
            if 'b' not in skip: F.append((b0+i,b0+j,b1+j,b1+i)); U.append([tuple(q[i]),tuple(q[j]),tuple(p[j]),tuple(p[i])]); I.append(1)
        s.add(ap(m if np.shape(m)==(4,4) else M4(None,m),np.array(V)),F,mat,U,I,tint=tint,sm=30,**k)
    def band(s,P,N,w,mat='strap',th=.005,rep=.42,tint=(1,1,1),edge=None,back=True,**k):
        """a flat strap along a path, N = its outer side at each point. The picture runs along it, one length every rep metres"""
        P=np.asarray(P,float); T=nrm(np.gradient(P,axis=0)); N=np.array([nrm(np.asarray(n,float)-t*(np.asarray(n,float)@t)) for n,t in zip(N,T)]); X=np.cross(N,T)*w/2; ln=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; n=len(P); c=[min(int(ln[i]/rep+1e-6),max(0,round(ln[-1]/rep)-1)) for i in range(n-1)]; A_=P+N*th
        def strip(a,b,m,v0,v1,isl,two=False):
            V=np.concatenate([a,b]); F=[(i,i+1,n+i+1,n+i) for i in range(n-1)]; U=[[(ln[i],v1),(ln[i+1],v1),(ln[i+1],v0),(ln[i],v0)] for i in range(n-1)]; s.add(V,F,m,U,[isl]*(n-1),[isl*99+q for q in c],tint=tint,sm=60,**k)
        strip(A_-X,A_+X,mat,0,w,0); e=edge or mat
        if back: strip(P+X,P-X,e,0,w,1)
        strip(A_+X,P+X,e,0,th,2); strip(P-X,A_-X,e,0,th,3)
    def ball(s,c,r,n=10,mat='steel',sq=1.,k_=6,**k):
        n,k_=(4,2) if DET<1 and r<.04 else (n,dn(k_,3)); s.lathe(A(*c)-A(0,0,r*sq),(0,0,1),[(r*sq*(1-math.cos(math.pi*i/k_)),r*math.sin(math.pi*i/k_) if 0<i<k_ else 0.) for i in range(k_+1)],n,mat,cap=(0,0),sm=80,**k)
    def nuts(s,pts,d,r=.012,h=.009,mat='steel',n=6,**k):
        if DET<1 and r<.03: return
        for p in pts: s.lathe(A(*p)-nrm(d)*.002,d,[(0,r),(h,r*.8)],n,mat,cap=(0,1),den=.4,**k)
    def join(s,g,m=None):
        """take over another shape's pieces, moved by m"""
        for p in g.P: q=dict(p); q['V']=ap(m,p['V']) if m is not None else p['V']; s.P.append(q)
def weld(V,F):
    key={}; ix=[]; W=[]
    for v in V:
        k=tuple(np.round(v,6)); 
        if k not in key: key[k]=len(W); W.append(v)
        ix.append(key[k])
    return np.array(W),[tuple(ix[i] for i in f) for f in F]
def ears(p):
    n=len(p); ix=list(range(n)); T=[]; cr=lambda a,b,c:(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]); g=0
    while len(ix)>3 and g<4*n:
        g+=1
        for i in range(len(ix)):
            a,b,c=ix[i-1],ix[i],ix[(i+1)%len(ix)]
            if cr(p[a],p[b],p[c])<=1e-10: continue
            if any(cr(p[a],p[b],p[q])>-1e-10 and cr(p[b],p[c],p[q])>-1e-10 and cr(p[c],p[a],p[q])>-1e-10 for q in ix if q not in(a,b,c)): continue
            T.append((a,b,c)); ix.pop(i); break
    T.append(tuple(ix[:3])) if len(ix)>=3 else 0; return T
def circ(r,n=8,a0=0.,r2=None): return [(math.cos(a0+i*2*math.pi/n)*r,math.sin(a0+i*2*math.pi/n)*(r2 or r)) for i in range(n)]
def hexc(h): h=h.lstrip('#'); return tuple(((int(h[i:i+2],16)/255)**2.2) for i in(0,2,4))
