# Summit Motors: a modern full-size crew-cab short-bed pickup, our own design, made entirely in code (CC0).
#   blender -b --python pickup.py -- [red] [charcoal] [road] [clay]
# Everything lands in build/pickup_out/ (assets/shelf, assets/thumb, get, meta, road, work); site/mall is never written.
# How it works: the skin of each body section is one smooth surface F(p)=0 (side section + hood + nose + roof, rounded where they meet).
# Panels are outlines drawn on that skin: triangulated, pushed onto it, and given the skin's exact normals, so the shading is smooth at any
# triangle count. Panel gaps are real gaps with rolled edges. Only the left half is modelled; the right is its mirror and shares its pictures.
# Truck space while building: +X forward, +Y left, +Z up, metres, x=0 half way between the axles. The finished parts face -Y like the shop's other cars.
import sys,os,math,json,time,types
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); OUT=HERE+'/pickup_out/'
for _d in ('assets/shelf','assets/thumb','get','meta','road','work','pics'): os.makedirs(OUT+_d,exist_ok=True)
os.environ.setdefault('MALL_TMP',OUT+'work')
import numpy as np, bpy, bmesh
from mathutils import Vector,Matrix
from mathutils.geometry import delaunay_2d_cdt
pi=math.pi; A=lambda *a: np.array(a,float)
ARGS=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []

# ------------------------------------------------------------------ the shop pipeline (shelf.py), pointed at our own folder and our own unwrap
def pipeline():
    s=open(HERE+'/shelf.py',encoding='utf8').read()
    s=s.replace("os.path.dirname(HERE)+'/site/mall/'",repr(OUT)).replace("HERE+'/meta/'",repr(OUT+'meta/'))
    a=s.index("bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project"); b=s.index("bpy.ops.object.mode_set(mode='OBJECT')",a)+len("bpy.ops.object.mode_set(mode='OBJECT')")
    s=s[:a]+"_atlas(me)"+s[b:]
    assert 'orm=np.concatenate([A,' in s and 'quality=82,method=6' in s; s=s.replace('orm=np.concatenate([A,','orm=np.concatenate([A*0+1,').replace('quality=82,method=6',"quality=int(sys.argv[4]),method=6").replace("f+'.npy',f,shelf)","f+'.npy',f,shelf,84 if k=='c' else 76)")
    m=types.ModuleType('shelf_pickup'); m.__file__=HERE+'/shelf.py'
    def _atlas(me):
        n=len(me.loops); u=np.empty(n,np.float32); v=np.empty(n,np.float32); me.attributes['au'].data.foreach_get('value',u); me.attributes['av'].data.foreach_get('value',v)
        me.uv_layers['atlas'].data.foreach_set('uv',np.stack([u,v],1).ravel()); me.attributes.remove(me.attributes['au']); me.attributes.remove(me.attributes['av'])
    m._atlas=_atlas; exec(compile(s,'shelf_pickup','exec'),m.__dict__); assert m.SITE==OUT and m.META==OUT+'meta/'; return m

# ------------------------------------------------------------------ small maths
def pchip(xs,ys):
    """smooth curve through points that never overshoots, as a fast table"""
    x=np.array(xs,float); y=np.array(ys,float); h=np.diff(x); d=np.diff(y)/h; m=np.zeros(len(x)); m[0],m[-1]=d[0],d[-1]
    for i in range(1,len(x)-1):
        if d[i-1]*d[i]>0: w1=2*h[i]+h[i-1]; w2=h[i]+2*h[i-1]; m[i]=(w1+w2)/(w1/d[i-1]+w2/d[i])
    X=np.linspace(x[0],x[-1],24001); i=np.clip(np.searchsorted(x,X)-1,0,len(h)-1); t=(X-x[i])/h[i]
    Y=(2*t**3-3*t**2+1)*y[i]+(t**3-2*t**2+t)*h[i]*m[i]+(-2*t**3+3*t**2)*y[i+1]+(t**3-t**2)*h[i]*m[i+1]
    return lambda q:np.interp(q,X,Y)
def ss(t): t=np.clip(t,0,1); return t*t*(3-2*t)
def rint(a,b,r): return np.minimum(-r,np.maximum(a,b))+np.sqrt(np.maximum(a+r,0)**2+np.maximum(b+r,0)**2)   # two faces meeting in a round edge of radius r
def unit(v): return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-12)
def grad(F,p,h=.0008):
    g=np.empty_like(p)
    for i in range(3): e=np.zeros(3); e[i]=h; g[:,i]=F(p+e)-F(p-e)
    return unit(g)

# ------------------------------------------------------------------ the shape of the truck
AX=1.84; TR=.42                     # axles at x=+-1.84 (wheelbase 3.68), tyre radius
AW,AH,AN=.500,.505,2.55             # wheel arch: half width, height above the axle line, squareness
BEDZ=.868; BEDY=.800                # bed floor height, bed inside half width
BX0,BX1=-1.300,-2.935               # bed inside front and back
LOW=[(.30,.86),(.40,.905),(.47,.932),(.56,.953),(.628,.9755),(.652,.9815),(.680,.9808),(.80,.9680),(.95,.9610),(1.05,.9665),(1.118,.9790),(1.150,.9880),(1.164,.9875),(1.186,.9770),(1.25,.9610)]
CAB=pchip(*zip(*LOW,(1.322,.9525),(1.340,.9400),(1.42,.9150),(1.55,.8700),(1.68,.8220),(1.80,.7720),(2.0,.680)))
CABF=pchip(*zip(*LOW,(1.322,.9440),(1.42,.9150),(1.55,.8700),(1.68,.8220),(1.80,.7720),(2.0,.680)))
BED=pchip(*zip(*LOW,(1.33,.9590),(1.45,.9560),(2.0,.95)))
def delta(x): return .010*x+.0065*np.maximum(x,0)**2                    # the character line climbs toward the tail
def wz(z): return ss((z-.72)/.36)
def zeta(x,z): return z+delta(x)*wz(z)
def unzeta(x,t):
    z=t-delta(x)*wz(t)
    for _ in range(24): z=t-delta(x)*wz(z)
    return z
def plan(x): return -.060*np.maximum((x-1.15)/1.45,0)**2-.016*np.maximum((-x-2.0)/1.0,0)**2-.004*((x+.1)/1.3)**2*(np.abs(x+.1)<1.3)-.004*(np.abs(x+.1)>=1.3)
def arch_e(dx,z): dz=np.maximum(z-TR,0); q=((np.abs(dx)/AW)**AN+(dz/AH)**AN)**(1/AN); return (q-1)*AW
def flare(x,z):
    e=np.minimum(arch_e(x-AX,z),arch_e(x+AX,z)); return .0275*(1-.10*np.clip(e/.05,0,1))*(1-ss((e-.052)/.034))
def fs(p):
    x,y,z=p[:,0],np.abs(p[:,1]),p[:,2]; t=zeta(x,z); return y-(np.where(x<-1.222,BED(t),CAB(t)+(CABF(t)-CAB(t))*ss((x-.70)/.16))+plan(x)+flare(x,z))
ZC=pchip([.6,.9,1.16,1.6,2.0,2.4,2.6,2.75,3.1],[1.364,1.358,1.348,1.333,1.312,1.280,1.257,1.230,1.13])
def hood(x,y):
    y=np.abs(y); w=.475-.07*np.clip((x-1.2)/1.4,0,1); b=.030*ss((w+.035-y)/.07)*(1-.35*np.clip((x-1.2)/1.4,0,1))
    return ZC(x)-.050*(y/.85)**2-.012+b
def nose(y,z): return 2.735-.052*(y/.7)**2-.17*(z-.76)
def F_front(p):
    f=rint(fs(p),p[:,0]-nose(p[:,1],p[:,2]),.165); return rint(f,p[:,2]-hood(p[:,0],p[:,1]),.056)
WB=A(1.120,0,1.325); WU=unit(A(-.72,0,.535)); WN=A(.535,0,.72)/math.hypot(.535,.72)      # windshield: base point, up the slope, out of it
def roofz(x,y): return 1.930-.034*(y/.7)**2-.050*np.maximum((x+.45)/.85,0)**2-.050*np.maximum((-x-.45)/.75,0)**2
def backx(y,z): return -1.206+.13*np.maximum(z-1.33,0)+.010*(y/.7)**2
def F_cab(p):
    x,y,z=p[:,0],p[:,1],p[:,2]; f=rint(fs(p),z-roofz(x,y),.085)
    f=rint(f,(p-WB)@WN+.100*y*y,.050); return rint(f,-(x-backx(y,z)),.060)
def tailx(y): return 2.985-.020*(y/.8)**2
def F_bed(p): return rint(rint(fs(p),-p[:,0]-tailx(p[:,1]),.055),p[:,2]-1.402,.020)
def gatex(y,z):
    y=np.abs(y); box=ss((.655-y)/.022)*ss((z-.850)/.022)*ss((1.172-z)/.026); return tailx(y)-.013*box+.020*ss((z-1.275)/.05)-.004*ss((.80-z)/.03)
def F_gate(p): return rint(-p[:,0]-gatex(p[:,1],p[:,2]),p[:,2]-1.402,.016)
def bump_y(x,z): return 1.004+plan(x)-.30*(z-.625)**2
def F_bump(p):
    x,y,z=p[:,0],np.abs(p[:,1]),p[:,2]; return rint(y-bump_y(x,z),x-(2.812-.058*(y/.7)**2-.45*(z-.635)**2),.215)
def F_rbump(p):
    x,y,z=p[:,0],np.abs(p[:,1]),p[:,2]; return rint(y-(.990-.3*(z-.63)**2),-x-(3.088-.030*(y/.7)**2-.35*(z-.64)**2),.105)

# ------------------------------------------------------------------ charts: flat maps of the skin that outlines are drawn on
class Corner:
    """side view that bends round the front (or rear) corner, and over the top edge above zc"""
    def __init__(s,xc,y0,zc=9.,R=.2,sx=1,warp=False,far=1.6): s.xc,s.y0,s.zc,s.R,s.sx,s.warp,s.far=xc,y0,zc,R,sx,warp,far
    def sy(s,y): return s.xc+s.R*pi/2+(s.y0-y)            # place across the nose, by distance from the middle
    def inv(s,p):
        p=np.atleast_2d(p).astype(float); x=p[:,0]*s.sx; y=p[:,1]; z=zeta(p[:,0],p[:,2]) if s.warp else p[:,2]; a=x-s.xc; ph=np.arctan2(a,y-s.y0)
        S=np.where(a<=0,x,np.where(y>=s.y0,s.xc+s.R*ph,s.xc+s.R*pi/2+s.y0-y)); h=np.where(a<=0,y-s.y0,np.where(y>=s.y0,np.hypot(a,y-s.y0),a))
        return np.stack([S,np.where(z<=s.zc,z,s.zc+s.R*np.arctan2(z-s.zc,h))],1)
    def ray(s,q):
        S,t=q[:,0],q[:,1]; ph=np.clip((S-s.xc)/s.R,0,pi/2); th=np.maximum(t-s.zc,0)/s.R; dx,dy=np.sin(ph),np.cos(ph)
        o=np.stack([np.minimum(S,s.xc)*s.sx,s.y0-np.maximum(S-s.xc-s.R*pi/2,0),np.minimum(t,s.zc)],1); return o,np.stack([dx*np.cos(th)*s.sx,dy*np.cos(th),np.sin(th)],1)
    def out(s,p):
        if s.warp: p=p.copy(); p[:,2]=unzeta(p[:,0],p[:,2])
        return p
class Hood:
    """seen from above, bending down over the nose past xc"""
    far=1.; xc,zc,R=2.45,.98,.25
    def inv(s,p): p=np.atleast_2d(p); x=p[:,0]; return np.stack([np.where(x<=s.xc,x,s.xc+s.R*np.arctan2(x-s.xc,p[:,2]-s.zc)),p[:,1]],1)
    def ray(s,q): a=np.maximum(q[:,0]-s.xc,0)/s.R; return np.stack([np.minimum(q[:,0],s.xc),q[:,1],np.full(len(q),s.zc)],1),np.stack([np.sin(a),0*a,np.cos(a)],1)
    def out(s,p): return p
class Ball:
    """the cab seen from its middle, unrolled round the roof"""
    far=1.8; c=A(-.35,0,1.20); R=.75
    def inv(s,p): d=np.atleast_2d(p)-s.c; th=np.arctan2(np.hypot(d[:,0],d[:,1]),d[:,2]); ph=np.arctan2(d[:,1],d[:,0]); return np.stack([th*s.R*np.cos(ph),th*s.R*np.sin(ph)],1)
    def ray(s,q): r=np.hypot(q[:,0],q[:,1]); th=r/s.R; k=np.sin(th)/np.maximum(r,1e-9); return np.tile(s.c,(len(q),1)),np.stack([q[:,0]*k,q[:,1]*k,np.cos(th)],1)
    def out(s,p): return p
class Flat:
    """straight-on view: origin o, axes u v, looking in along -n"""
    def __init__(s,o,u,v,n,back=.5,far=1.): s.o,s.u,s.v,s.n,s.back,s.far=A(*o),A(*u),A(*v),A(*n),back,far
    def inv(s,p): d=np.atleast_2d(p)-s.o; return np.stack([d@s.u,d@s.v],1)
    def ray(s,q): return s.o+q[:,:1]*s.u+q[:,1:]*s.v-s.n*s.back,np.tile(s.n,(len(q),1))
    def out(s,p): return p
def cast(ch,F,q,off=0.):
    q=np.atleast_2d(np.asarray(q,float)); o,d=ch.ray(q); lo=np.zeros(len(q)); hi=np.full(len(q),float(ch.far)); off=np.broadcast_to(off,(len(q),))
    for _ in range(36): m=(lo+hi)/2; v=F(ch.out(o+d*m[:,None]))-off; lo=np.where(v<0,m,lo); hi=np.where(v<0,hi,m)
    return ch.out(o+d*((lo+hi)/2)[:,None])
SIDE=Corner(2.45,.70,1.085,.22,1,True); CABS=Corner(9,.25,9,.2,1,True); FN=Corner(2.50,.74,9,.2,1); BN=Corner(2.50,.70,9,.25,1); REAR=Corner(2.90,.86,9,.09,-1,True); RN=Corner(2.90,.86,9,.09,-1); RB=Corner(2.90,.80,9,.15,-1)
HOOD=Hood(); BALL=Ball(); WIND=Flat(WB,(0,1,0),WU,WN); BACK=Flat((-1.2,0,0),(0,1,0),(0,0,1),(-1,0,0)); GATE=Flat((-2.98,0,0),(0,1,0),(0,0,1),(-1,0,0))

# ------------------------------------------------------------------ where the parts pile up
class Pile:
    def __init__(s): s.items=[]; s.g='half'
    def add(s,V,F,mat,N=None,uv=None,at=None,w=1.,ang=42,g=None):
        """V points, F faces, N one normal per face corner (worked out when missing), uv picture coordinates per corner, at = flat map in metres per corner (unwrapped later when missing), w = share of the picture"""
        V=np.asarray(V,float).reshape(-1,3); F=[list(map(int,f)) for f in F]; F=[f for f in F if len(set(f))>2]
        if not F: return
        if N is None: N=autonorm(V,F,ang)
        g=g or s.g
        if g=='half': k=(np.abs(V[np.concatenate([np.asarray(f) for f in F]),1])<1e-5)&(np.abs(N[:,1])<.6); N=np.array(N,float); N[k,1]=0; N=unit(N)
        s.items.append(dict(V=V,F=F,N=np.asarray(N,float),mat=mat,uv=uv,at=at,w=w,g=g or s.g))
    def tris(s):
        c={}
        for i in s.items: c[i['g']]=c.get(i['g'],0)+sum(len(f)-2 for f in i['F'])
        return c
P=Pile(); LOD=0
def autonorm(V,F,ang=42):
    """soft inside a part, crisp where it folds more than ang, big faces lead (weighted normals)"""
    fn=[];
    for f in F:
        p=V[f]; n=np.zeros(3)
        for i in range(1,len(f)-1): n+=np.cross(p[i]-p[0],p[i+1]-p[0])
        fn.append(n)
    fn=np.array(fn); un=unit(fn); key={}; vid=[key.setdefault(tuple(np.round(v/2e-5).astype(int)),len(key)) for v in V]; at={}
    for i,f in enumerate(F):
        for k in f: at.setdefault(vid[k],set()).add(i)
    c=math.cos(math.radians(ang)); out=[]
    for i,f in enumerate(F):
        for k in f: j=[a for a in at[vid[k]] if un[a]@un[i]>=c-1e-9]; out.append(unit(fn[j].sum(0)) if j else un[i])
    return np.array(out)

# ------------------------------------------------------------------ outlines
def rc(pts,r=0.,n=4):
    """a closed outline with rounded corners: pts [(x,y) or (x,y,radius)]"""
    out=[]; m=len(pts); n=max(1,n-2) if LOD else n
    for i in range(m):
        p=A(*pts[i][:2]); a=A(*pts[i-1][:2]); b=A(*pts[(i+1)%m][:2]); q=pts[i][2] if len(pts[i])>2 else r
        if q<=0: out.append(p); continue
        u=unit(a-p); v=unit(b-p); c=float(np.clip(u@v,-1,1)); half=math.acos(c)/2; d=min(q/math.tan(half),.48*np.linalg.norm(a-p),.48*np.linalg.norm(b-p)); s=p+u*d; e=p+v*d
        for k in range(n+1): t=k/n; out.append((1-t)**2*s+2*t*(1-t)*p+t*t*e)
    return np.array(out)
def loop(*segs):
    """[(points, tag), ...] joined into one closed outline; tag g = panel gap, h = rolled edge without a gap, x = nothing"""
    q=[]; T=[]
    for pts,tag in segs:
        for p in np.atleast_2d(np.asarray(pts,float)):
            if q and np.hypot(*(p-q[-1]))<2e-4: T[-1]=tag; continue
            q.append(p); T.append(tag)
    if np.hypot(*(q[0]-q[-1]))<2e-4: q.pop(); T.pop()
    return np.array(q),T
def area(q): x,y=q[:,0],q[:,1]; return .5*float(np.sum(x*np.roll(y,-1)-np.roll(x,-1)*y))
def inset(q,d,closed=True):
    """move each edge inwards by d (one number or one per edge)"""
    n=len(q); d=np.broadcast_to(np.asarray(d,float),(n,)); sg=1 if not closed or area(q)>0 else -1; out=q.copy()
    e=unit(np.roll(q,-1,0)-q); nn=np.stack([-e[:,1],e[:,0]],1)*sg
    for i in range(n):
        if not closed and i in(0,n-1): j=0 if i==0 else n-2; out[i]=q[i]+nn[j]*d[j]; continue
        a,b=nn[i-1],nn[i]; da,db=d[i-1],d[i]; D=a[0]*b[1]-a[1]*b[0]
        if abs(D)<.12: m=unit(a+b); out[i]=q[i]+m*max(da,db,key=abs)
        else: out[i]=q[i]+A((da*b[1]-db*a[1])/D,(db*a[0]-da*b[0])/D)
    return out
def refine(q,T,rows=(),cols=(),mx=9.):
    """more points where the outline crosses the grid lines"""
    Q=[]; U=[]; n=len(q)
    for i in range(n):
        a,b=q[i],q[(i+1)%n]; d=b-a; L=np.hypot(*d); c=[0.]
        k=(1,rows) if abs(d[1])>abs(d[0]) else (0,cols)
        if L>.03: c+=[t for v in k[1] for t in [(v-a[k[0]])/d[k[0]]] if .012<t*L<L-.012]
        c=sorted(c); e=[]
        for u,v in zip(c,c[1:]+[1.]): m=max(1,int(math.ceil((v-u)*L/mx-1e-6))); e+=[u+(v-u)*j/m for j in range(m)]
        Q+=[a+d*t for t in e]; U+=[T[i]]*len(e)
    return np.array(Q),U
def inside(q,p):
    x,y=p[:,0],p[:,1]; r=np.zeros(len(p),bool)
    for a,b in zip(q,np.roll(q,-1,0)):
        c=(a[1]>y)!=(b[1]>y);
        if c.any(): r^=c&(x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1]+1e-30)+a[0])
    return r
def distto(q,p,closed=True):
    d=np.full(len(p),9.)
    for a,b in zip(q if closed else q[:-1],np.roll(q,-1,0) if closed else q[1:]): e=b-a; t=np.clip(((p-a)@e)/max(e@e,1e-18),0,1); d=np.minimum(d,np.hypot(*(p-a-t[:,None]*e).T))
    return d
GAP=.0062
def evened(N,ix,Pc,deg=7):
    """where the light directions round a point nearly agree, make them agree fully; real creases stay crisp"""
    out=N.copy(); o=np.argsort(ix,kind='stable'); b=np.flatnonzero(np.r_[True,np.diff(ix[o])>0,True]); c=math.cos(math.radians(deg))
    for a,e in zip(b,b[1:]): k=o[a:e]; n=N[k]; p=Pc[k[0]]; out[k]=unit(((n@n.T)>(.85 if .70<p[0]<.90 and 1.25<p[2]<1.38 and p[1]>.8 else c)).astype(float)@n)      # the window-line crease fades out under the mirror
    return out
def panel(ch,F,outer,holes=(),rows=(),cols=(),lines=(),pts=None,mat='paint',matf=None,hem=.015,hemmat=None,off=0.,w=1.,near=.02,uvf=None,g=None,dens=.35,tie=(1,)):
    """one sheet of skin inside an outline"""
    L=[]
    for q,T in [outer,*holes]:
        o=(q,T) is outer; k=1 if len(L)==0 else -1
        q=inset(q,[k*(GAP/2 if t=='g' else 0) for t in T]) if any(t=='g' for t in T) else q; L.append(refine(q,T,rows,cols,dens))
    keep=lambda p:np.logical_and.reduce([inside(L[0][0],p)]+[~inside(q,p) for q,_ in L[1:]])
    I=[]; Ln=[]
    for l in lines:
        l=np.asarray(l,float); on=np.min([np.min(np.hypot(*(l[:,None]-q[None]).transpose(2,0,1)),1) for q,_ in L],0)<1e-7; k=on|(keep(l)&(np.min([distto(q,l) for q,_ in L],0)>.0095)); run=[]
        for p,ok in zip(l,k):
            if ok: run.append(p)
            else: Ln.append(run); run=[]
        Ln.append(run)
    Ln=[np.array(r) for r in Ln if len(r)>1]
    if len(rows) and len(cols): I=[(c,r) for c in cols for r in rows]
    I=np.array(I+([] if pts is None else [tuple(p) for p in pts])).reshape(-1,2)
    if len(I):
        d=np.min([distto(q,I) for q,_ in L]+[distto(l,I,False) for l in Ln],0); I=I[keep(I)&(d>near)]
    V=[]; E=[]
    for q,_ in L: b=len(V); V+=list(q); E+=[(b+i,b+(i+1)%len(q)) for i in range(len(q))]
    for l in Ln: b=len(V); V+=list(l); E+=[(b+i,b+i+1) for i in range(len(l)-1)]
    V+=list(I); VV=np.array(V)
    # tie the points of each grid line together, so the triangles follow the creases instead of cutting across them
    def crosses(a,b):
        for l in Ln:
            p,q=l[:-1],l[1:]; d=b-a; e=q-p; D=d[0]*e[:,1]-d[1]*e[:,0]; D=np.where(np.abs(D)<1e-12,1e-12,D); w0=p-a; t=(w0[:,0]*e[:,1]-w0[:,1]*e[:,0])/D; u=(w0[:,0]*d[1]-w0[:,1]*d[0])/D
            if ((t>1e-4)&(t<1-1e-4)&(u>1e-4)&(u<1-1e-4)).any(): return True
        return False
    for ax in tie:
        for r in (rows if ax else cols):
            ix=np.where(np.abs(VV[:,ax]-r)<2e-6)[0]; ix=ix[np.argsort(VV[ix,1-ax])]
            for a,b in zip(ix,ix[1:]):
                if VV[b,1-ax]-VV[a,1-ax]>1e-4 and keep(VV[a]+(VV[b]-VV[a])*A([.1],[.5],[.9])).all() and not crosses(VV[a],VV[b]): E.append((int(a),int(b)))
    v2,_,tr,*_=delaunay_2d_cdt([Vector(p) for p in V],E,[],0,1e-6)
    v2=np.array([tuple(v) for v in v2]); tr=np.array([t for t in tr]); c=v2[tr].mean(1); tr=tr[keep(c)]; X=cast(ch,F,v2,off); ok=(np.linalg.norm(np.cross(X[tr[:,1]]-X[tr[:,0]],X[tr[:,2]]-X[tr[:,0]]),axis=1)>4e-8)&(np.abs(np.cross(v2[tr[:,1]]-v2[tr[:,0]],v2[tr[:,2]]-v2[tr[:,0]]))>4e-8); tr=tr[ok]      # slivers along a straight outline
    # wind outwards
    n0=np.cross(X[tr[:,1]]-X[tr[:,0]],X[tr[:,2]]-X[tr[:,0]]); cc=X[tr].mean(1); gc=grad(F,cc); fl=(n0*gc).sum(1)<0; tr[fl]=tr[fl][:,::-1]
    Pc=X[tr].reshape(-1,3); N=evened(grad(F,Pc+.10*(np.repeat(cc,3,0)-Pc)),tr.reshape(-1),Pc); at=v2[tr].reshape(-1,2); uv=(uvf(Pc) if uvf else at)
    if matf is None: P.add(X,tr,mat,N,uv,at,w,g=g)
    else:
        nm=np.array(matf(cc));
        for m in dict.fromkeys(nm): k=nm==m; kk=np.repeat(k,3); P.add(X,tr[k],m,N[kk],uv[kk],at[kk],w,g=g)
    if hem and not LOD:
        for li,(q,T) in enumerate(L):
            m=len(q); X0=cast(ch,F,q,off); G=grad(F,X0)
            O=X0-cast(ch,F,inset(q,.004),off); O=unit(O*(-1 if li else 1))                    # out of the sheet, along the skin
            hh=np.array([hem if t in('g','h') else 0 for t in T]); B=X0-G*hem+O*.0015; q2=inset(q,-hem*(1 if li==0 else -1)); fc=[];fn=[];fa=[]
            for i in range(m):
                j=(i+1)%m
                if hh[i]==0: continue
                f=[i,j,m+j,m+i]; r=np.concatenate([X0,B]); nn=np.cross(r[f[1]]-r[f[0]],r[f[2]]-r[f[0]]); s4=[unit(G[i]*.8+O[i]*.6),unit(G[j]*.8+O[j]*.6),O[j],O[i]]; a4=[q[i],q[j],q2[j],q2[i]]
                if nn@(O[i]+O[j]+.2*G[i])<0: f=f[::-1]; s4=s4[::-1]; a4=a4[::-1]
                fc.append(f); fn+=s4; fa+=a4
            P.add(np.concatenate([X0,B]),fc,hemmat or (mat if matf is None else 'paint'),np.array(fn),np.array(fa),np.array(fa),w,g=g)
    return L
def strips(ch,F,q,prof,mat,closed=True,w=1.,ang=50,g=None,mats=None,cap=False):
    """a moulding that follows an outline: prof [(inwards, above the skin), ...]"""
    q=np.asarray(q,float); R=[cast(ch,F,inset(q,a,closed) if a else q,o) for a,o in prof]; m=len(q); V=np.concatenate(R); sg=1 if not closed or area(q)>0 else -1; fc=[]; e=m if closed else m-1
    G=grad(F,R[0]);
    for k in range(len(R)-1): fc+=[[k*m+i,k*m+(i+1)%m,(k+1)*m+(i+1)%m,(k+1)*m+i] for i in range(e)]
    fc=orient(V,fc,prof,m,G,q,closed,ch,F)
    if mats is None: P.add(V,fc,mat,w=w,ang=ang,g=g)
    else:
        N=autonorm(V,fc,ang);
        for mm in dict.fromkeys(mats): ix=[i for i in range(len(fc)) if mats[i//e]==mm]; P.add(V,[fc[i] for i in ix],mm,N=np.concatenate([N[4*i:4*i+4] for i in ix]),w=w,g=g)
    return R
def orient(V,fc,prof,m,G,q,closed,ch,F):
    """turn every face of a moulding to its open side"""
    e=m if closed else m-1; out=[]; J=unit(cast(ch,F,inset(q,.004,closed))-cast(ch,F,q))
    for k in range(len(prof)-1):
        da,do=prof[k+1][0]-prof[k][0],prof[k+1][1]-prof[k][1]; F0=fc[k*e:(k+1)*e]; s=0
        for f in F0: p=V[f]; i=f[0]-k*m; s+=float(np.cross(p[2]-p[0],p[3]-p[1])@(G[i]*da-J[i]*do))
        out+=[f[::-1] for f in F0] if s<0 else F0
    return out

# ------------------------------------------------------------------ simple solids
def quadgrid(R,closed=False,flip=False):
    """faces between rings of points"""
    m=len(R[0]); F=[[k*m+i,k*m+(i+1)%m,(k+1)*m+(i+1)%m,(k+1)*m+i] for k in range(len(R)-1) for i in range(m if closed else m-1)]
    return np.concatenate(R),[f[::-1] for f in F] if flip else F
def outward(V,F,c=None):
    """flip a closed convex-ish solid so it faces away from its middle"""
    V=np.asarray(V,float); c=V.mean(0) if c is None else A(*c); r=[]
    for f in F: p=V[f]; n=sum(np.cross(p[i]-p[0],p[i+1]-p[0]) for i in range(1,len(f)-1)); r.append(f[::-1] if n@(p.mean(0)-c)<0 else f)
    return r
def loft(R,mat,closed=True,caps=(1,1),c=None,**k):
    V,F=quadgrid([np.asarray(r,float) for r in R],closed); m=len(R[0]); n=len(R)
    if caps[0]: F.append(list(range(m))[::-1])
    if caps[1]: F.append([(n-1)*m+i for i in range(m)])
    # face away from each ring's own middle
    cs=[np.mean(r,0) for r in R]; G=[]
    for i,f in enumerate(F):
        p=V[f]; q=sum(np.cross(p[j]-p[0],p[j+1]-p[0]) for j in range(1,len(f)-1))
        if i<len(F)-sum(map(bool,caps)): kk=f[0]//m; o=p.mean(0)-(cs[kk]+cs[min(kk+1,n-1)])/2
        else: first=(caps[0] and i==len(F)-sum(map(bool,caps))); o=(cs[0]-cs[1]) if first else (cs[-1]-cs[-2])
        G.append(f[::-1] if q@o<0 else f)
    P.add(V,G,mat,**k)
def box(c,s,mat,b=0.,M=None,skip='',**k):
    """centre, size; b = bevel; skip e.g. '-z' leaves a side out"""
    h=A(*s)/2; V=[];F=[]
    def pt(sg,ax): V.append([sg[i]*(h[i] if i==ax or b<=0 else h[i]-b) for i in range(3)]); return len(V)-1
    sk=skip.split(',')
    for ax in range(3):
        o=[i for i in range(3) if i!=ax]
        for d in (-1,1):
            if ('-' if d<0 else '+')+'xyz'[ax] in sk: continue
            f=[]
            for a_,b_ in ((-1,-1),(1,-1),(1,1),(-1,1)): sg=[0,0,0]; sg[ax]=d; sg[o[0]]=a_; sg[o[1]]=b_; f.append(pt(sg,ax))
            F.append(f)
    if b>0:
        for ax in range(3):
            o=[i for i in range(3) if i!=ax]
            for a_ in (-1,1):
                for b_ in (-1,1):
                    if any(('-' if q<0 else '+')+'xyz'[x] in sk for q,x in ((a_,o[0]),(b_,o[1]))): continue
                    f=[]
                    for d,fx in ((-1,o[0]),(1,o[0]),(1,o[1]),(-1,o[1])): sg=[0,0,0]; sg[ax]=d; sg[o[0]]=a_; sg[o[1]]=b_; f.append(pt(sg,fx))
                    F.append(f)
        for sg in [(a_,b_,d) for a_ in (-1,1) for b_ in (-1,1) for d in (-1,1)]:
            if any(('-' if sg[i]<0 else '+')+'xyz'[i] in sk for i in range(3)): continue
            F.append([pt(sg,i) for i in range(3)])
    V=A(*[tuple(v) for v in V]); F=outward(V,F,(0,0,0))
    if M is not None: V=V@A(*M).T
    P.add(V+A(*c),F,mat,ang=k.pop('ang',50),**k)
def frame(d,up=(0,0,1)):
    d=unit(A(*d)); x=np.cross(A(*up),d); x=unit(x) if np.linalg.norm(x)>1e-4 else A(1,0,0); return x,np.cross(d,x),d
def cyl(a,b,r0,r1=None,seg=12,mat='black',caps=(1,1),**k):
    a,b=A(*a),A(*b); r1=r0 if r1 is None else r1; x,y,_=frame(b-a); an=np.arange(seg)/seg*2*pi; u=np.cos(an)[:,None]*x+np.sin(an)[:,None]*y; loft([a+u*r0,b+u*r1],mat,caps=caps,**k)
def tube(pts,r,seg,mat,caps=(1,1),**k):
    pts=A(*pts); R=[]; an=np.arange(seg)/seg*2*pi; t=unit(np.gradient(pts,axis=0)); x=None
    for p,d in zip(pts,t):
        if x is None: x,y,_=frame(d)
        else: x=unit(x-d*(x@d)); y=np.cross(d,x)
        R.append(p+(np.cos(an)[:,None]*x+np.sin(an)[:,None]*y)*r)
    loft(R,mat,caps=caps,**k)
def lathe(prof,c,ax,seg,mat,up=(0,0,1),ph=0.,mats=None,uvx=None,**k):
    """spin a profile [(radius, along the axis)] round ax; it faces the left-hand side of the profile as drawn (radius right, along up)"""
    x,y,d=frame(ax,up); an=np.arange(seg+1)/seg*2*pi+ph; u=np.cos(an)[:,None]*x+np.sin(an)[:,None]*y; V=[]; F=[]; mt=[]; uv=[]; L=np.r_[0,np.cumsum([math.hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(prof,prof[1:])])]
    V=np.concatenate([A(*c)+u*r+d*h for r,h in prof]); m=seg+1
    for j,(p,q) in enumerate(zip(prof,prof[1:])):
        nr,nh=-(q[1]-p[1]),(q[0]-p[0])                                   # left of the direction of travel
        for i in range(seg):
            f=[j*m+i,j*m+i+1,(j+1)*m+i+1,(j+1)*m+i]; t=[(i,L[j]),(i+1,L[j]),(i+1,L[j+1]),(i,L[j+1])]
            if p[0]<1e-6: f=[f[0],f[2],f[3]]; t=[t[0],t[2],t[3]]
            elif q[0]<1e-6: f=f[:3]; t=t[:3]
            w=V[f]; n=np.cross(w[1]-w[0],w[2]-w[0]); o=(u[i]+u[i+1])/2*nr+d*nh
            if n@o<0: f=f[::-1]; t=t[::-1]
            F.append(f); uv+=[(a/seg,b) for a,b in t]; mt.append(mats[j] if mats else mat)
    ang=k.pop('ang',42); N=autonorm(V,F,ang); uv=np.array(uv); st=np.r_[0,np.cumsum([len(f) for f in F])]
    for mm in dict.fromkeys(mt): ix=[i for i in range(len(F)) if mt[i]==mm]; cc=np.concatenate([np.arange(st[i],st[i+1]) for i in ix]); P.add(V,[F[i] for i in ix],mm,N=N[cc],uv=uv[cc],**k)

# ------------------------------------------------------------------ the cut lines, drawn once, used by every panel that meets there
def Z(pts):
    """side-view (x,z) points to the chart whose rows follow the character line"""
    return np.array([(p[0],float(zeta(A(p[0]),A(p[1]))[0]),*p[2:]) for p in pts])
def archline(cx,z0,n,e=0.,z1=None):
    """the wheel opening from the front leg (starting at height z1) over to the back leg (down to z0), e outside it"""
    w,h=AW+e,AH+e*AH/AW; f=lambda z:math.asin(min(1,max(0,(z-TR)/h)**(AN/2))); a=np.linspace(f(z0 if z1 is None else z1),pi-f(z0),n); c,s=np.cos(a),np.sin(a)
    return np.stack([cx+np.sign(c)*np.abs(c)**(2/AN)*w,TR+np.abs(s)**(2/AN)*h],1)
XD0,XB,XR=.955,-.055,-1.030          # door cuts: front, middle, rear
ROWS=[.622,.668,.82,.95,1.112,1.150,1.168,1.190,1.322,1.345,1.374,1.748]
def cuts():
    C=types.SimpleNamespace()
    # hood side cut and front cut
    yh=lambda x:.800-.052*np.clip((x-1.15)/1.4,0,1)**1.5
    xs=np.linspace(1.15,2.45,2 if LOD else 5); t=np.linspace(HOOD.xc,HOOD.xc+HOOD.R*pi/2,400); q=np.stack([t,np.full(400,yh(2.6))],1); p=cast(HOOD,F_front,q); C.zcut=1.131; te=float(np.interp(-C.zcut,-p[:,2],t))
    C.hoodside=np.array([(x,yh(x)) for x in xs]+[(a,yh(2.6)) for a in np.linspace(HOOD.xc,te,3 if LOD else 5)[1:]])      # hood chart
    y1=yh(2.6); C.hoodfront=cast(FN,F_front,[(FN.sy(y),C.zcut) for y in np.linspace(y1,0,3 if LOD else 6)])
    # head lamp opening, in the nose chart (s, z)
    s=FN.sy; C.lamp=rc([(s(.612),.828,.018),(s(.612),1.106,.018),(s(.80),1.102,.05),(2.62,1.092,.05),(2.425,1.066,.012),(2.440,.965,.03),(2.60,.885,.08),(s(.80),.828,.05)],n=2); C.lamp=refine(C.lamp,['h']*len(C.lamp),[],[2.53,2.60,2.67,2.74])[0]
    return C
def doors():
    f=rc([(XD0,.566,.035),(XD0,1.262,.03),(.868,1.330,.03),(.295,1.797,.07),(-.078,1.814,.012),(XB,1.335,0),(XB,.566,.012)],n=4)
    r=rc([(XB,.566,.012),(XB,1.335,0),(-.078,1.814,.012),(-.862,1.800,.07),(-.985,1.360,.05),(XR,1.235,.08),(XR,.735,.12),(-.965,.566,.06)],n=4)
    wf=rc([(.762,1.356,.018),(.258,1.752,.06),(-.018,1.768,.014),(-.004,1.356,.014)],n=3); wr=rc([(-.112,1.356,.014),(-.126,1.768,.014),(-.838,1.755,.06),(-.948,1.400,.05),(-.952,1.356,.018)],n=3)
    return Z(f)[:,:2],Z(r)[:,:2],Z(wf)[:,:2],Z(wr)[:,:2]
def tagall(q,t='g'): return q,[t]*len(q)
def shell():
    """the painted skin: hood, fender, doors, sill, cab, bed side, tailgate"""
    C=cuts(); D0,D1,W0,W1=doors(); C.D0,C.D1,C.W0,C.W1=D0,D1,W0,W1; R=ROWS if not LOD else [.66,.95,1.150,1.168,1.190,1.341]
    # ---- hood
    hs=C.hoodside; hf=HOOD.inv(C.hoodfront); hf[-1,1]=0; q=loop(([(1.15,0),(1.15,.40),(1.15,.60),(1.15,.80)],'h'),(hs,'g'),(hf,'g'),([hf[-1],(1.15,0)],'x'))
    w=lambda x:.475-.07*np.clip((x-1.2)/1.4,0,1); X=[1.6,2.05,2.45] if not LOD else [1.75,2.3]
    def nosept(y,a):
        r=.056; x=2.6
        for _ in range(8): z=float(hood(A(x),A(y))[0]); x=float(nose(y,z-r))-r
        return HOOD.inv(A([x+r*math.sin(a*pi/2),y,z-r+r*math.cos(a*pi/2)]))[0]
    we=w(2.6); Y=[.24,we-.033,we-.010,we+.014,we+.035,.56,.66,.725] if not LOD else [.25,we,.62]; ar_=(0,.35,.68,1.) if not LOD else (0,1.)
    ln=[[(x,w(x)+d) for x in [1.17,*X]]+[nosept(we+d,a) for a in ar_]+[(HOOD.inv(C.hoodfront)[-1,0]-.012,we+d)] for d in ((-.033,-.010,.014,.035) if not LOD else (0,))]
    ln+=[[nosept(y,a) for y in [0.,*Y]] for a in ar_]; ln=[[tuple(p) for p in l] for l in ln]
    q=loop(([(1.15,0),(1.15,.40),(1.15,.60),(1.15,.80)],'h'),(hs,'g'),(hf,'g'),([hf[-1],*[nosept(0.,a) for a in ar_[::-1]],(2.05,0),(1.15,0)],'x'))
    panel(HOOD,F_front,q,cols=X,rows=[.24,.62] if not LOD else [.25,.6],lines=ln,mat='paint',near=.016,tie=(0,1))
    # ---- front fender: door cut, top edge, hood cut, lamp, bumper top, wheel arch, sill
    lamp=C.lamp; L3=cast(FN,F_front,lamp); L=SIDE.inv(L3); hs3=cast(HOOD,F_front,hs); H=SIDE.inv(hs3); top=SIDE.inv(cast(HOOD,F_front,[(XD0,.80),(1.05,.80)]))
    # lamp corners: the outline runs from the inner bottom, up, across the top and round to the side, then back underneath
    i0=int(np.argmin(np.hypot(*(lamp-A(FN.sy(H[-1,0]*0+.748),1.060)).T))); nb=9 if not LOD else 5
    under=[np.r_[SIDE.inv(cast(FN,F_front,[(u,.772)]))[0]] for u in np.linspace(FN.sy(.612),2.50,nb if not LOD else 3)]
    lt=[k for k in range(len(lamp)) if lamp[k,1]>1.0 and lamp[k,0]<FN.sy(.76)]; lt=sorted(lt,key=lambda k:-lamp[k,0]); lb=[k for k in range(len(lamp)) if lamp[k,1]<1.0 and lamp[k,0]<FN.sy(.625)]; lb=sorted(lb,key=lambda k:lamp[k,0])
    NA=13 if not LOD else 10; ar=archline(AX,.47,NA,0,.772)
    side=lambda p:Z(p)[:,:2]
    q=loop((side([(XD0,.47),(XD0,.566),(XD0,1.262)]),'g'),([[XD0,top[0,1]-.05],top[0]],'x'),(top,'x'),(H,'g'),([H[-1],L[lt[0]]],'x'),(L[lt],'x'),(L[lb],'x'),([L[lb[-1]],under[0]],'x'),(under,'g'),([under[-1],side(ar[:1])[0]],'g'),(side(ar),'h'),(side([(XD0,.47)]),'x'))
    ring=[side(archline(AX,.485,NA,e,.80)) for e in ((.030,.052,.069,.086) if not LOD else (.030,.056,.086))]
    def edge(i,a):
        """a line along the round top edge, i metres in from the side and a = place round it (0 side, 1 top)"""
        L=[]
        for x,ph in ((.97,0),(1.30,0),(1.70,0),(2.05,0),(2.32,0),(2.48,0),(2.545,.17),(2.585,.38),(2.62,.62),(2.64,.86),(2.655,1.10)) if not LOD else ((1.0,0),(1.8,0),(2.45,0),(2.63,.8)):
            x0=min(x,2.565); y=float(-fs(A([x0,0,1.12]))[0]); r=.056; k=r*(1-math.sin(a*pi/2))-r; c=.165; h=i+r-r*math.cos(a*pi/2)
            px=x0+(c-h)*math.sin(ph); py=y-c+(c-h)*math.cos(ph); L.append((px,py,float(hood(A(px),A(py))[0])-r+r*math.sin(a*pi/2)))
        return SIDE.inv(cast(SIDE,F_front,SIDE.inv(np.array(L))))
    tl=[edge(0,a) for a in (0,.35,.68,1.)]+[edge(.045,1.)] if not LOD else [edge(0,.0),edge(0,.5),edge(0,1.)]
    panel(SIDE,F_front,q,rows=[r for r in R if r<1.17],cols=[1.13,1.50,1.95,2.30,2.42,2.50,2.57,2.63,2.69] if not LOD else [1.5,2.1,2.5],lines=ring+tl,near=.020)
    # ---- doors
    blk=lambda c:['gloss' if (1.374<t<1.748 and -.135<x<.012) else 'paint' for x,t in zip(c[:,0],zeta(c[:,0],c[:,2]))]
    for D,W,cols in ((D0,W0,(.75,.45,.15)),(D1,W1,(-.30,-.62,-.90))): panel(CABS,F_cab,tagall(D),holes=[tagall(W,'h')],rows=R,cols=cols,hem=.014,near=.02,matf=blk,hemmat='paint')
    # ---- sill under the doors
    panel(CABS,F_cab,loop((side([(XD0,.47),(-.965,.47)]),'x'),(side([(-.965,.47),(-.965,.566)]),'x'),(side([(-.965,.566),(XD0,.566)]),'g'),(side([(XD0,.566),(XD0,.47)]),'g')),rows=[.52],cols=[.3,-.3],near=.01)
    # ---- roof and pillars: one sheet above the belt; below it the rear quarter wraps round to the back of the cab
    CR=Corner(1.10,.84,9,.1,-1,True); BT=1.341; ce=CR.sy(0)
    vt=lambda y:.828-.030*(y/.62)**2; m=5 if not LOD else 3; ws=np.array([(0,vt(0)),(.21,vt(.21)),(.42,vt(.42)),*rc([(.42,vt(.42)),(.632,vt(.62),.060),(.850,.012)],n=4)[1:1+m],*[(.632+.218*f,.798-.786*f) for f in ((.3,.55,.8) if not LOD else (.5,))],(.850,.012)]); W=cast(WIND,F_cab,ws); C.wind=ws
    d0=D0[(D0[:,1]>1.20)&((D0[:,0]>.2)|(D0[:,1]>1.70))]; d0=d0[np.argsort(-d0[:,0])]; d1=D1[(D1[:,0]<-.079)&(D1[:,1]>1.36)]; hi=d1[d1[:,1]>1.70]; lo=d1[d1[:,1]<=1.70]; hi=hi[np.argsort(-hi[:,0])]; lo=lo[np.argsort(-lo[:,1])]
    al=np.array([d0[d0[:,1]<1.40][-1],d0[d0[:,1]>1.70][0]]); al=[al[0]+(al[1]-al[0])*f for f in ((.25,.5,.75) if not LOD else (.5,))]; e=D1[np.argmin(np.abs(D1[:,1]-1.36)+(D1[:,0]>-.5)*9)]
    d0=np.concatenate([d0[d0[:,1]<1.40],al,d0[d0[:,1]>1.70]]); xbelt=float(np.interp(BT,[p[1] for p in lo[::-1]]+[9],[p[0] for p in lo[::-1]]+[0])) if len(lo) and lo[-1,1]<BT else None
    # where the rear door cut meets the belt
    DD=np.concatenate([D1,D1[:1]]); xb=next(a[0]+(b[0]-a[0])*(BT-a[1])/(b[1]-a[1]) for a,b in zip(DD,DD[1:]) if (a[1]-BT)*(b[1]-BT)<0 and a[0]<-.5)
    lo=lo[lo[:,1]>BT+.004]; lm=[] if not len(lo) else [lo[0]+(np.array([xb,BT])-lo[0])*f for f in ((.33,.66) if not LOD else ())]
    dc=cast(CABS,F_cab,np.concatenate([d0,hi,lo[:1],*([np.array(lm)] if len(lm) else []),[(xb,BT)]]))
    cols=[1.10,1.13,1.165,1.20,1.24,1.257] if not LOD else [1.13,1.24]; belt=cast(CR,F_cab,[(c,BT) for c in cols+([1.45,1.70] if not LOD else [1.6])+[ce]])
    bl=np.array([(0,1.398),(.30,1.398),*rc([(0,1.398),(.60,1.398,.05),(.565,1.772,.05),(0,1.772)],n=4)[1:-1],(.30,1.772),(0,1.772)] if not LOD else [(0,1.398),(.58,1.398),(.55,1.772),(0,1.772)]); C.back=bl; B=cast(BACK,F_cab,bl); bi=BALL.inv; top=Flat((0,0,1.2),(1,0,0),(0,1,0),(0,0,1),0.)
    q=loop((bi(W),'h'),([bi(W[-1:])[0],bi(dc[:1])[0]],'x'),(bi(dc),'g'),(np.concatenate([bi(dc[-1:]),bi(belt)]),'x'),(bi(B),'h'),(bi(cast(top,F_cab,[(x,0) for x in ((-1.02,-.80,-.45,-.10,.16) if not LOD else (-.9,-.4,.05))])),'x'),([bi(W[:1])[0]],'x')); ln=[]
    for y in ((.44,.60,.655,.695,.722) if not LOD else (.40,.69)): ln.append(bi(cast(top,F_cab,[(x,y) for x in ((.16,-.10,-.45,-.80,-1.02) if not LOD else (.05,-.9))])))
    def cp(z,ph): r=.060; y=float(CAB(z))-.004-r; x=float(backx(y,z))+r; return A(x-r*math.sin(ph),y+r*math.cos(ph),z)
    for ph in ((-.25,.12,.5,1.07,1.45,1.8) if not LOD else (.78,)): ln.append(bi(np.array([cp(z,ph)+(A(.06,0,0) if ph==-.25 else A(0,-.05,0) if ph==1.8 else 0) for z in ((1.40,1.52,1.64,1.73,1.79) if not LOD else (1.45,1.72))])))
    r=.050; H={0:[],1:[],2:[]}
    for z in ((1.345,1.40,1.50,1.63,1.735,1.79) if not LOD else (1.40,1.70)):
        k=A(.6,.9,z)
        for _ in range(30): k[1]=float(-fs(A([k[0],0,z]))[0]); k[0]=WB[0]-((z-WB[2])*WN[2]+.100*k[1]**2)/WN[0]
        a=grad(fs,k[None])[0]; b=unit(WN+A(0,.2*k[1],0)); c=k-r*(a+b)/(1+a@b)
        for j,n in enumerate((a,unit(a+b),b)): H[j].append(c+n*r)
    for j in ((0,1,2) if not LOD else (1,)): ln.append(bi(cast(BALL,F_cab,bi(np.array(H[j])))))
    panel(BALL,F_cab,q,lines=ln,pts=bi(cast(top,F_cab,[(x,.2) for x in (.16,-.10,-.45,-.80,-1.02)])) if not LOD else None,near=.02,dens=9)
    lower=D1[(D1[:,0]<-.5)&(D1[:,1]<BT)]; lower=lower[np.argsort(-lower[:,1])]; lower=np.concatenate([[(xb,BT)],lower]); lower=np.stack([-lower[:,0],lower[:,1]],1)
    j=int(np.argmax(np.diff(lower[:,0])*0+(lower[:-1,1]>.60)*0+np.arange(len(lower)-1)*0)); bot=[(.965,.47),*[(c,.47) for c in cols],(1.257+.04,.47),(1.257+.04,.90),(ce,.90)]
    lower=lower[(lower[:,0]>=.965-1e-6)]
    q=loop((lower,'g'),([(.965,.566)],'x'),(bot,'x'),([(ce,BT)],'x'),([(c,BT) for c in [ce,*([1.70,1.45] if not LOD else [1.6]),*cols[::-1]]],'x'))
    panel(CR,F_cab,q,rows=[r for r in R if r<1.33],cols=cols if not LOD else [1.10,1.2],near=.012)
    # ---- bed side
    ar=archline(-AX,.47,NA); ar=np.stack([-ar[:,0],ar[:,1]],1); rz=lambda pts:np.array([(s,float(zeta(A(-min(s,2.96)),A(z))[0])) for s,z in pts]); T0,T1=.982,1.372; ye=REAR.sy(.784)
    tl=[(ye,T0),(2.93,T0),(2.845,T0),(2.832,T0+.012),(2.832,T1-.012),(2.845,T1),(2.93,T1),(ye,T1)]; C.tail=tl
    def r3(pts,F=F_bed): return REAR.inv(cast(RN,F,pts))
    q=loop((r3([(1.237,.47)]),'x'),(r3(ar),'h'),(r3([(2.772,.525)]),'h'),(r3([(2.772,.525),(2.772,.742)]),'h'),(r3([(2.772,.742),(2.88,.742),(2.95,.742),(3.0,.742),(ye,.742)]),'h'),(r3([(ye,.742),(ye,T0)]),'g'),(r3(tl),'h'),(r3([(ye,T1),(ye,1.388)]),'g'),(r3([(ye,1.388),(3.0,1.388),(2.95,1.388),(2.88,1.388),(1.237,1.388)]),'x'),(r3([(1.237,1.388),(1.237,.47)]),'h'))
    ring=[r3([(-x,z) for x,z in archline(-AX,.485,NA,e)]) for e in ((.030,.052,.069,.086) if not LOD else (.030,.056,.086))]
    panel(REAR,F_bed,q,rows=[r for r in R if r<1.3],cols=[1.45,1.95,2.45,2.70,2.87,2.93,2.99],lines=ring,near=.022)
    # ---- tailgate
    q=loop(([(0,.752),(.777,.752),(.777,1.386)],'g'),([(.777,1.386),(0,1.386)],'x'),([(0,1.386),(0,1.296),(.135,1.296),(.142,1.288),(.142,1.228),(.135,1.220),(0,1.220)],'h'),([(0,1.220),(0,.752)],'x'))
    panel(GATE,F_gate,q,rows=[.851,.861,.871,1.147,1.159,1.171,1.278,1.322] if not LOD else [.851,.871,1.147,1.171,1.29],cols=[.25,.634,.644,.654] if not LOD else [.25,.634,.654],near=.009)
    return C

# ------------------------------------------------------------------ everything that is not painted sheet metal
def rect(a,b,c,d,r=0,n=3): return rc([(a,c,r),(b,c,r),(b,d,r),(a,d,r)],n=n) if r else A((a,c),(b,c),(b,d),(a,d))
EYES=dict(L=(A(.05,3.05,1.62),A(-.12,0,1.42),1.02),R=(A(.05,-3.05,1.62),A(-.12,0,1.42),1.02),W=(A(3.75,0,1.66),A(.3,0,1.50),1.25),B=(A(-3.9,0,1.72),A(-1.1,0,1.55),1.25))   # where a visitor stands to look in: eye, aim, zoom
def eyeuv(k):
    e,a,z=EYES[k]; d=unit(a-e); r=unit(np.cross(d,A(0,0,1))); u=np.cross(r,d); i='LRWB'.index(k)
    def f(p): q=p-e; w=q@d; return np.stack([(np.clip(.5+z*(q@r)/w,.002,.998)+i)/4,np.clip(.5+z*(q@u)/w,.002,.998)],1)
    return f
def glass(C):
    for W,k in ((C.W0,'0'),(C.W1,'1')):
        for sd,mir in (('L',1),('R',-1)):
            n=len(P.items); panel(CABS,F_cab,(inset(W,-.004),['x']*len(W)),off=-.0105,mat='glass',hem=0,rows=[1.5,1.62] if not LOD else [],cols=(.45,.15) if k=='0' else (-.35,-.70),w=1.5,g='one')
            for it in P.items[n:]:
                if mir<0: it['V']=it['V']*A(1,-1,1); it['N']=(it['N']*A(1,-1,1)).reshape(-1,3,3)[:,::-1].reshape(-1,3); it['F']=[f[::-1] for f in it['F']]; it['at']=it['at'].reshape(-1,3,2)[:,::-1].reshape(-1,2)
                it['uv']=eyeuv(sd)(it['V'][np.array(it['F']).ravel()])
        strips(CABS,F_cab,W,[(-.0135,.0008),(-.0015,.0036),(.002,-.009)] if not LOD else [(-.013,.002),(.004,-.004)],'trim')
    ws=C.wind; q=np.concatenate([ws,[(0,.012)]]); Q=np.concatenate([q,(q[1:-1]*A(-1,1))[::-1]]); panel(WIND,F_cab,(inset(Q,-.004),['x']*len(Q)),off=-.008,mat='glass',hem=0,rows=[.27,.56] if not LOD else [.4],cols=[-.45,-.15,.15,.45] if not LOD else [0],uvf=eyeuv('W'),w=1.3,g='one')
    strips(WIND,F_cab,ws[::-1],[(-.003,-.0035),(.030,-.0068)],'frit',closed=False)
    bl=C.back; Q=np.concatenate([bl,(bl[1:-1]*A(-1,1))[::-1]]); panel(BACK,F_cab,(inset(Q,-.004),['x']*len(Q)),off=-.009,mat='glass',hem=0,rows=[1.58] if not LOD else [],cols=[-.4,-.13,.13,.4] if not LOD else [],uvf=eyeuv('B'),w=1.2,g='one')
    strips(BACK,F_cab,bl,[(-.010,.001),(-.001,.003),(.022,-.0075)] if not LOD else [(-.01,.002),(.022,-.006)],'trim',closed=False)
    if not LOD: strips(BACK,F_cab,A((.215,1.402),(.212,1.768)),[(-.011,-.0085),(-.009,-.004),(.009,-.004),(.011,-.0085)],'trim',closed=False)
    # drip moulding over the doors
    if not LOD:
        D0,D1=C.D0,C.D1; a=[p for p in D0 if p[1]>1.40 and p[0]>-.07]; a=[(.80,1.40),(.68,1.494),(.56,1.588),(.44,1.682)]+sorted([p for p in a],key=lambda p:-p[0]); b=sorted([p for p in D1 if p[1]>1.72 and p[0]<-.079],key=lambda p:-p[0]); q=np.array([p for i,p in enumerate([*a,*b]) if i==0 or np.hypot(*(A(*p)-A(*([*a,*b][i-1]))))>.03])
        strips(CABS,F_cab,inset(q,-.021,False),[(-.007,0),(-.004,.006),(.004,.006),(.007,0)],'trim',closed=False)
def gaps(C):
    """what you see down a panel gap: near-black, just behind it"""
    side=lambda p:Z(p)[:,:2]; k=dict(mat='gap',hem=0,w=.06)
    panel(CABS,F_cab,(side([(1.02,.475),(1.02,1.24),(.80,1.31),(-1.10,1.33),(-1.10,.475)]),['x']*5),rows=[.655,.95,1.152,1.30],cols=[.5,-.05,-.6],off=-.024 if not LOD else -.034,**k)
    for q in ([(-.0665,1.33),(-.079,1.80)],) : strips(CABS,F_cab,side(q),[(-.02,-.016),(.02,-.016)],'gap',closed=False,w=.06)
    D=C.D0; q=sorted([p for p in D if p[1]>1.31 and p[0]>-.07],key=lambda p:-p[0]); q+=sorted([p for p in C.D1 if p[1]>1.72 and p[0]<-.079],key=lambda p:-p[0])+[p for p in sorted(C.D1,key=lambda p:-p[1]) if p[1]<1.72 and p[1]>1.30 and p[0]<-.5]
    q=np.array([p for i,p in enumerate(q) if i==0 or np.hypot(*(A(*p)-A(*q[i-1])))>.02]); strips(CABS,F_cab,q,[(-.02,-.017),(.02,-.017)],'gap',closed=False,w=.06)
    strips(HOOD,F_front,np.concatenate([[(1.13,.80)],C.hoodside,HOOD.inv(C.hoodfront)[1:]]),[(-.02,-.019),(.03,-.019)] if not LOD else [(-.02,-.030),(.02,-.030)],'gap',closed=False,w=.06)
    P.add([(-2.935,.72,.70),(-2.935,.825,.70),(-2.935,.825,1.38),(-2.935,.72,1.38)],[(0,3,2,1)],'gap',w=.06)
def lamps(C):
    s=FN.sy; q=C.lamp
    strips(FN,F_front,q,[(-.001,-.001),(.006,-.004),(.013,-.050)] if not LOD else [(0,-.002),(.01,-.03)],'lampwall',ang=30)
    panel(FN,F_front,(inset(q,.011),['x']*len(q)),off=-.050 if not LOD else -.03,mat='lampback',hem=0,w=1.6)
    d=[(s(.86),.860),(s(.655),.860),(s(.641),.874),(s(.641),1.062),(s(.655),1.076),(s(.80),1.073),(2.70,1.069),(2.60,1.062),(2.47,1.046)] if not LOD else [(s(.80),.858),(s(.641),.858),(s(.641),1.074),(s(.80),1.072),(2.60,1.062),(2.47,1.046)]
    strips(FN,F_front,A(*d),[(-.0075,-.046),(-.0058,-.013),(.0058,-.013),(.0075,-.046)] if not LOD else [(-.011,-.012),(.011,-.012)],'drl',closed=False,w=1.8,ang=30)
    for y in (.705,.808):
        c=cast(FN,F_front,[(s(y),.966)],-.044)[0]; n=unit(grad(F_front,cast(FN,F_front,[(s(y),.966)]))[0]*.45+A(.55,0,0)); 
        if LOD: lathe([(.045,.012),(0,.02)],c,n,8,'lens'); continue
        lathe([(.047,.0),(.0455,.024),(.038,.027)],c,n,14,'chrome',ang=30,w=1.5); lathe([(.038,.024),(.024,.034),(.0,.038)],c,n,14,'lens',ang=80,w=2.)
    if not LOD:
        panel(FN,F_front,(A((2.462,.985),(2.500,.962),(2.548,.950),(2.548,1.022),(2.464,1.010)),['h']*5),off=-.016,hem=.032,mat='amber',w=1.5)
def grille(C):
    s=FN.sy; top=A(*[(s(y),z) for y,z in ((0,1.092),(.27,1.092),(.543,1.092),(.562,1.086),(.570,1.070),(.570,.880),(.563,.862),(.515,.812),(.497,.803),(.25,.803),(0,.803))])
    if LOD: top=top[[0,2,4,5,8,10]]
    strips(FN,F_front,top,[(-.031,-.006),(-.027,.009),(-.006,.012),(.004,.004),(.008,-.075)] if not LOD else [(-.030,.004),(0,.008),(.006,-.05)],'frame',closed=False,mats=['frame','frame','frame','black'] if not LOD else ['frame','black'],ang=35,w=1.2)
    q=np.concatenate([top,top[:1]])[:-1]; panel(FN,F_front,(inset(q,[.004]*(len(q)-1)+[0]),['x']*len(q)),off=-.072 if not LOD else -.045,mat='mesh',hem=0,w=1.3)
    for z,ye in ((.876,.572),(.948,.572),(1.020,.572)):
        ys=(0,.3,ye) if not LOD else (0,ye); p=A(*[(s(y),z) for y in ys])[::-1]
        strips(FN,F_front,p,[(-.0165,-.052),(-.0135,-.008),(.0,.0015),(.0135,-.008),(.0165,-.052)] if not LOD else [(-.015,-.03),(-.008,0),(.008,0),(.015,-.03)],'bar',closed=False,ang=20,w=1.3)
    if not LOD:
        for i in range(7): y=.0385+.077*i; strips(FN,F_front,A((s(y),.80 if y<.5 else .84),(s(y),1.094)),[(-.0045,-.070),(-.0045,-.026),(.0045,-.026),(.0045,-.070)],'black',closed=False,ang=20,w=.8)
def archx(z): return AX+AW*(1-np.clip((z-TR)/AH,0,1)**AN)**(1/AN)
def front_bumper(C):
    s=BN.sy; z0,z1=.478,.732; st=[0,.32,.55,.73,.85,.95] if not LOD else [0,.6,.85,1.0]; S=[s(y) for y in st]; e0,e1=float(archx(z0)),float(archx(z1))
    S=[q for q in S if q>2.46]+[2.42]; it=[(s(0),.572),(s(.395),.572),(s(.425),.552),(s(.410),.500),(s(0),.500)]; fog=rc([(s(.548),.517,.014),(s(.548),.628,.03),(s(.792),.638,.035),(s(.792),.517,.014)],n=3); fog=refine(fog,['h']*len(fog),[],[s(.62),s(.70),s(.75)])[0]
    q=loop(([(a,z0) for a in S]+[(e0,z0)],'x'),([(float(archx(z)),z) for z in (z0,.56,.65,z1)],'h'),([(e1,z1)]+[(a,z1) for a in S[::-1]],'x'),([(s(0),z1),it[0]],'x'),(it,'h'),([it[-1],(s(0),z0)],'x'))
    panel(BN,F_bump,q,holes=[tagall(fog,'h')] if not LOD else [],rows=[.60,.682] if not LOD else [.6],cols=[s(.47),s(.66),s(.78),s(.85),s(.95)] if not LOD else [s(.75),s(.88)],mat='chrome',hem=.02,near=.012,w=1.1)
    path=A(*[(e1,0),*[(a,0) for a in S[::-1]]]); up=path+A(0,z1); dn=path[::-1]*A(1,0)+A(0,z0); dn[-1,0]=e0
    strips(BN,F_bump,up,[(0,0),(.009,-.003),(.015,-.012),(.015,-.090)] if not LOD else [(0,0),(.012,-.012),(.012,-.09)],'chrome',closed=False,mats=['chrome','chrome','black'] if not LOD else ['chrome','black'],ang=60)
    strips(BN,F_bump,dn,[(0,0),(.014,-.028)] if not LOD else [(0,0),(.016,-.03)],'chrome',closed=False,ang=60)
    strips(BN,F_bump,dn,[(.014,-.020),(.060,-.026),(.075,-.036),(.130,-.105)] if not LOD else [(.014,-.02),(.12,-.09)],'black',closed=False,ang=50,w=.8)
    iq=A(*it); strips(BN,F_bump,iq[::1],[(0,.0),(-.005,-.055)],'black',closed=False) if False else None
    p=np.concatenate([iq,iq[:1]])[:-1]; panel(BN,F_bump,(p,['x']*len(p)),off=-.055,mat='mesh',hem=0,w=.8)
    if not LOD:
        rim=iq[::-1] if area(iq)>0 else iq
        strips(BN,F_bump,iq,[(-.004 if area(iq)>0 else .004,.001),(.004 if area(iq)>0 else -.004,-.055)],'black',closed=False,w=.8)
        strips(BN,F_bump,A((s(.415),.537),(s(.2),.537),(s(0),.537)),[(-.008,-.05),(-.006,-.012),(.006,-.012),(.008,-.05)],'black',closed=False,w=.8)
        # fog lamps
        strips(BN,F_bump,fog,[(-.007,.001),(-.001,.0045),(.012,-.040)],'black',ang=40); panel(BN,F_bump,(inset(fog,.011),['x']*len(fog)),off=-.040,mat='black',hem=0)
        c=cast(BN,F_bump,[(s(.672),.580)],-.038)[0]; lathe([(.043,0),(.041,.018),(.035,.020),(.034,.012)],c,(1,.12,0),14,'chrome',ang=30); lathe([(.034,.013),(.020,.019),(0,.021)],c,(1,.12,0),14,'foglens',ang=80,w=1.6)
        # tow hook
        x=2.785; tube([(x-.08,.318,.536),(x+.010,.316,.534),(x+.034,.332,.533),(x+.034,.358,.533),(x+.010,.374,.534),(x-.08,.372,.536)],.0125,5,'hook',caps=(0,0))
        # blank plate holder
        panel(BN,F_bump,loop(([(s(0),.584),(s(.158),.584)],'h'),([(s(.158),.584),(s(.158),.728)],'h'),([(s(.158),.728),(s(0),.728)],'h'),([(s(0),.728),(s(0),.584)],'x')),off=.012,hem=.014,mat='plateh')
def cowl(C):
    ys=(0,.2,.4,.6,.8,.875) if not LOD else (0,.5,.87); a=A(*[(1.175,y,float(hood(A(1.175),A(y))[0])-.020) for y in ys]); b=cast(WIND,F_cab,[(y,.004) for y in ys],.002); m=(a*.45+b*.55)-A(0,0,.012)
    V,F=quadgrid([a,m,b]); n=np.cross(V[F[0][1]]-V[F[0][0]],V[F[0][2]]-V[F[0][0]]); P.add(V,F if n[2]>0 else [f[::-1] for f in F],'black',ang=60,w=.7)
    if LOD: return
    # wipers, both laid the same way
    for y0 in (.70,.02):
        q=A((y0,.055),(y0-.22,.060),(y0-.44,.075),(y0-.62,.098)); strips(WIND,F_cab,q[::-1],[(-.006,.0),(-.002,.016),(.002,.016),(.006,.0)],'black',closed=False,g='one',w=.6)
        c=cast(WIND,F_cab,[(y0-.06,-.020)],.004)[0]; d=cast(WIND,F_cab,[(y0-.36,.068)],.020)[0]; tube([c,c*.55+d*.45+A(.004,0,.012),d],.007,4,'black',g='one',w=.5); cyl(c-A(0,0,.02),c+A(.006,0,.014),.016,.012,8,'black',caps=(0,1),g='one',w=.5)
def mirrors(C):
    side=lambda p:Z(p)[:,:2]
    if not LOD: panel(CABS,F_cab,(side([(.835,1.346),(.640,1.350),(.640,1.462)]),['h']*3),off=.005,hem=.012,mat='gloss')
    n=12 if not LOD else 8; an=(np.arange(n)+.5)/n*2*pi; c=np.cos(an); q=np.sin(an); sq=np.stack([np.sign(c)*np.abs(c)**.48*.106,np.sign(q)*np.abs(q)**.48*.130],1); o=A(.765,1.112,1.515)
    def ring(k,x,dz=0,dy=0): return np.stack([np.full(n,o[0]+x)-.05*(sq[:,0]*k/.106)**1*.35,o[1]+dy+sq[:,0]*k,o[2]+dz+sq[:,1]*k],1)
    if LOD: loft([ring(.7,.07),ring(1,.0),ring(1,-.045)],'paint'); 
    else:
        R=[ring(.45,.082),ring(.86,.066),ring(1.0,.022),ring(1.0,-.040),ring(.955,-.050)]; V,F=quadgrid(R,True); F=outward(V,F,(o[0]-.01,o[1],o[2])); f0=list(range(n)); f0=f0 if np.cross(V[1]-V[0],V[2]-V[0])[0]>0 else f0[::-1]; Nn=autonorm(V,F+[f0],60); N=Nn[:4*len(F)]; up=[i for i,f in enumerate(F) if i<n or (i<3*n and i%n not in (7,8,9))]; dn=[i for i in range(len(F)) if i not in up]
        P.add(V,[F[i] for i in up],'paint',N=N.reshape(-1,4,3)[up].reshape(-1,3),w=1.1); P.add(V,[F[i] for i in dn],'black',N=N.reshape(-1,4,3)[dn].reshape(-1,3)); P.add(V,[f0],'paint',N=Nn[4*len(F):]); f=list(range(n))
        r=ring(.955,-.050); P.add(r,[f if np.cross(r[1]-r[0],r[2]-r[0])[0]<0 else f[::-1]],'mirror',w=1.2)
    # the arm
    R=[]
    for x,y,z,a,b in ((.755,.925,1.392,.050,.022),(.757,.985,1.400,.040,.018),(.760,1.030,1.414,.036,.017),(.762,1.060,1.440,.034,.020)): R.append(A((x+a,y,z-b),(x+a,y,z+b*.6),(x+a*.5,y,z+b),(x-a*.6,y,z+b),(x-a,y,z+b*.4),(x-a,y,z-b)))
    loft(R if not LOD else R[::3],'black',caps=(0,1),ang=50)
def handles(C):
    if LOD: 
        for x in (.10,-.865): strips(CABS,F_cab,Z([(x+.09,1.095),(x-.09,1.095)]),[(-.012,.004),(0,.02),(.012,.004)],'chrome',closed=False)
        return
    for x in (.105,-.862):
        t=1.098; e=np.array([(x+.112*np.sign(math.cos(a))*abs(math.cos(a))**.7,t+.034*math.sin(a)) for a in np.arange(12)/12*2*pi]); panel(CABS,F_cab,(e,['x']*12),off=.0012,hem=0,mat='cup',w=1.2)
        R=[]
        for u,h,w in ((-.098,.002,.011),(-.080,.022,.0125),(-.045,.031,.0135),(.045,.031,.0135),(.080,.022,.0125),(.098,.002,.011)):
            g=lambda dt,o:cast(CABS,F_cab,[(x+u,t+dt)],o)[0]; R.append([g(-w,h),g(-w*.55,h+.0085),g(w*.55,h+.0085),g(w,h),g(w*.5,h-.004),g(-w*.5,h-.004)])
        loft([A(*r) for r in R],'chrome',caps=(0,0),ang=60,w=1.4)
def boards(C):
    pr=A((.80,.398),(.950,.398),(.992,.394),(1.004,.382),(1.002,.362),(.975,.344),(.80,.344)); R=[]
    for x,k in ((1.185,.90),(1.150,1.),(-1.120,1.),(-1.155,.90)): p=pr.copy(); p[:,0]=.80+(p[:,0]-.80)*k; R.append(np.c_[np.full(len(p),x),p])
    if LOD: R=[r[[0,2,4,6]] for r in R[1:3]]
    V,F=quadgrid(R,False); F=outward(V,F,(0,.88,.371)); up=[f for f in F if V[f][:,2].min()>.392]; dn=[f for f in F if f not in up]; P.add(V,up,'tread',uv=np.concatenate([V[f][:,:2] for f in up]),ang=30); P.add(V,dn,'black',ang=50); m=len(R[0])
    P.add(V,[list(range(m)),[(len(R)-1)*m+i for i in range(m)][::-1]] if True else [],'black',w=.5)
    for x in (.80,-.80) if not LOD else (): box((x,.80,.42),(.07,.24,.03),'under',w=.3)
def quadf(pts,mat,toward,**k):
    """one flat face turned toward a direction"""
    V=A(*pts); n=np.cross(V[1]-V[0],V[2]-V[0]); P.add(V,[list(range(len(V)))[::(1 if n@A(*toward)>0 else -1)]],mat,**k)
def bed(C):
    x0,x1=BX0,BX1; yb=BEDY; zt=1.372
    # ribbed floor: raised flats with sloped sides, running front to back
    ys=[];p=.1062
    for i in range(8):
        y=i*p
        if i==0: ys+=[(0,BEDZ),(p*.32,BEDZ)]
        else: ys+=[(y-p*.32,BEDZ),(y+p*.32,BEDZ)]
        ys+=[(y+p*.32+.009,BEDZ-.012),(y+p*.68-.009,BEDZ-.012)]
    ys=[q for q in ys if q[0]<yb-.03]+[(yb-.022,BEDZ-.0),(yb,BEDZ+.022)]
    if LOD: ys=[(0,BEDZ),(yb,BEDZ)]
    V=[(x,y,z) for x in (x0+.012,x1) for y,z in ys]; m=len(ys); P.add(V,[[i,m+i,m+i+1,i+1] for i in range(m-1)],'bedfloor',uv=np.concatenate([[(V[j][0],V[j][1]) for j in (i,m+i,m+i+1,i+1)] for i in range(m-1)]),ang=25,w=1.)
    # side wall with a long pressed panel, and the lip under the rail
    w=[(BEDZ+.018,0),(BEDZ+.050,0),(BEDZ+.062,.010),(1.262,.010),(1.274,0),(1.318,0),(1.326,-.012),(zt,-.012)] if not LOD else [(BEDZ,0),(zt,0)]
    for a,b in zip(w,w[1:]): quadf([(x0,yb+a[1],a[0]),(x1,yb+a[1],a[0]),(x1,yb+b[1],b[0]),(x0,yb+b[1],b[0])],'bedwall',(0,-1,0) if abs(a[0]-b[0])>.02 else (0,-1,1 if (b[1]-a[1])*(b[0]-a[0])>0 else -1),w=.8)
    # front wall with three upright presses
    h=[(0,0),(.10,0),(.115,.010),(.245,.010),(.26,0),(.40,0),(.415,.010),(.545,.010),(.56,0),(yb,0)] if not LOD else [(0,0),(yb,0)]
    for a,b in zip(h,h[1:]): quadf([(x0+a[1],a[0],BEDZ-.012),(x0+b[1],b[0],BEDZ-.012),(x0+b[1],b[0],zt),(x0+a[1],a[0],zt)],'bedwall',(-1,0,0),w=.8)
    # inside of the tailgate
    quadf([(x1,0,BEDZ-.012),(x1,yb-.02,BEDZ-.012),(x1,yb-.02,zt),(x1,0,zt)],'bedwall',(1,0,0),w=.8)
    if not LOD:
        for a,b,c,d in ((.0,.30,.95,1.26),(.36,.70,.95,1.26)): quadf([(x1+.004,a,c),(x1+.004,b,c),(x1+.004,b,d),(x1+.004,a,d)],'bedpress',(1,0,0),w=.8)
    # wheel hump
    cx=-AX; H=1.108; y0=.640
    def pr(k,e): 
        f=[(.415,BEDZ-.012),(.415,.985),(.385,1.055),(.315,1.098),(.22,H)] if not LOD else [(.415,BEDZ),(.40,1.02),(.27,H)]
        g=f+[(-a,b) for a,b in f[::-1]]; return A(*[(cx+a-np.sign(a)*k,e,b-(k if b>.98 else 0)) for a,b in g])
    R=[pr(0,yb+.004),pr(0,y0+.035),pr(.010,y0+.010),pr(.034,y0)] if not LOD else [pr(0,yb),pr(0,y0)]
    V,F=quadgrid(R); F=outward(V,F,(cx,yb,.80)); P.add(V,F,'bedwall',ang=50,w=.9); f=list(range((len(R)-1)*len(R[0]),len(R)*len(R[0]))); quadf([tuple(V[i]) for i in f],'bedwall',(0,-1,0),w=.9)
    # tie-down loops
    if not LOD:
        for x in (x0+.10,x1+.12): box((x,yb-.012,1.292),(.070,.024,.050),'black',b=0,skip='+y',w=.6); pass
    # caps along the rails, over the front wall and the tailgate
    X=[-1.243,-1.75,-2.2,-2.6,-2.86,-2.945,-2.972,-2.985] if not LOD else [-1.243,-2.2,-2.98]; prf=[(.004,1.366),(.0075,1.394),(-.003,1.4105),(-.125,1.4125),(-.166,1.404),(-.170,1.352)] if not LOD else [(.004,1.37),(.0,1.41),(-.166,1.41)]
    R=[]
    for x in X:
        yo=float(BED(1.386+delta(x))+plan(A(min(x,-1.25)))[0]); t=max(0,(-x-2.945)/.04)**2*.050; R.append(A(*[(x,min(yo+a-t,9) if a>-.05 else yb+.166+a+.0,z) for a,z in prf]))
    V,F=quadgrid(R); F=outward(V,F,(-2.1,.875,1.30)); P.add(V,F,'railcap',ang=50); f=[(len(R)-1)*len(prf)+i for i in range(len(prf))]; quadf([tuple(V[i]) for i in f],'railcap',(-1,0,0)); quadf([tuple(V[i]) for i in range(len(prf))],'railcap',(1,0,0),w=.3)
    q=[(-1.243,1.366),(-1.243,1.404),(-1.250,1.4115),(-1.296,1.4115),(-1.306,1.404),(-1.306,1.352)] if not LOD else [(-1.243,1.37),(-1.243,1.41),(-1.306,1.41),(-1.306,1.36)]
    V,F=quadgrid([A(*[(x,y,z) for x,z in q]) for y in (0,.812)]); P.add(V,outward(V,F,(-1.275,.4,1.36)),'railcap',ang=50,w=.8)
    q=[(BX1+.010,1.352),(BX1+.010,1.402),(BX1,1.4115),(-2.994,1.4115),(-3.007,1.403),(-3.008,1.372)] if not LOD else [(BX1+.01,1.36),(BX1+.01,1.41),(-3.0,1.41),(-3.0,1.37)]
    V,F=quadgrid([A(*[(x+.018*(y/.8)**2*(x<-2.95),y,z) for x,z in q]) for y in ((0,.4,.772) if not LOD else (0,.77))]); P.add(V,outward(V,F,(-2.965,.4,1.35)),'railcap',ang=50); quadf([(x+.018*(x<-2.95),.772,z) for x,z in q],'railcap',(0,1,0),w=.4)
    # outside of the front wall and underside, dark
    quadf([(-1.247,0,.80),(-1.247,.93,.80),(-1.247,.93,1.37),(-1.247,0,1.37)],'under',(1,0,0),w=.25)
def tail(C):
    q=A(*C.tail); q=inset(q,.0015); z0,z1=q[:,1].min(),q[:,1].max(); s0,s1=q[:,0].min(),q[:,0].max()
    uvf=lambda p:np.stack([(RN.inv(p)[:,0]-s0)/(s1-s0),(p[:,2]-z0)/(z1-z0)],1)
    panel(RN,F_bed,(q,['h']*len(q)),rows=[1.18],cols=[2.885,2.925,2.965,3.005],off=.007 if not LOD else .013,hem=.022,mat='tail',hemmat='tailedge',uvf=uvf,w=2.2 if not LOD else 1.5,near=.008)
    # tailgate handle: a dark pocket with a pull across it; a small camera eye over it
    if not LOD:
        panel(GATE,F_gate,(A((0,1.217),(.146,1.217),(.146,1.299),(0,1.299)),['x']*4),off=-.030,mat='black',hem=0); p=A(*C.gate) if hasattr(C,'gate') else A((0,1.296),(.135,1.296),(.142,1.288),(.142,1.228),(.135,1.220),(0,1.220))
        strips(GATE,F_gate,p,[(.0,-.010),(.004,-.031)],'black',closed=False)
        g=lambda y,z,o:cast(GATE,F_gate,[(y,z)],o)[0]; loft([A(g(y,1.250,-.012),g(y,1.252,.004),g(y,1.266,.009),g(y,1.284,.004),g(y,1.287,-.012)) for y in (0,.100,.112)],'chrome',caps=(0,1),ang=45,w=1.3)
        lathe([(.011,0),(.011,.006),(0,.007)],g(0,1.318,-.001)*A(1,0,1),(-1,0,0),8,'gloss',g='one')
        # high brake lamp over the back glass
        panel(BACK,F_cab,loop(([(0,1.786),(.150,1.786),(.157,1.791),(.157,1.800),(.150,1.805),(0,1.805)],'h'),([(0,1.805),(0,1.786)],'x')),off=.006,hem=.010,mat='red')
def rear_bumper(C):
    s=RB.sy; z0,z1=.552,.706; Sx=[s(y) for y in ((0,.30,.55,.76,.86) if not LOD else (0,.5,.84))]+([2.955,2.92,2.86] if not LOD else [2.88]); e=2.782
    it=[(s(0),z1-.002),(s(.196),z1-.002),(s(.196),.574),(s(.184),.562),(s(0),.562)]
    q=loop(([(a,z0) for a in Sx]+[(e,z0)],'x'),([(e,z0),(e,z1)],'h'),([(e,z1)]+[(a,z1) for a in Sx[::-1] if a<s(.2)],'x'),(it[1:],'h'),([it[-1],(s(0),z0)],'x'))
    panel(RB,F_rbump,q,rows=[.60,.655] if not LOD else [],cols=[s(.40),s(.66),s(.81),2.94,2.985] if not LOD else [],mat='chrome',hem=.02,near=.012,w=1.1)
    path=A(*[(e,0),*[(a,0) for a in Sx[::-1]]]); up=path+A(0,z1); dn=path[::-1]+A(0,z0)
    strips(RB,F_rbump,up,[(0,0),(.007,-.003),(.012,-.011)] if not LOD else [(0,0),(.012,-.011)],'chrome',closed=False,ang=60); r=strips(RB,F_rbump,up,[(.0118,-.010),(.0165,-.016),(.0165,-.125)] if not LOD else [(.012,-.011),(.012,-.12)],'tread',closed=False,ang=40)
    strips(RB,F_rbump,dn,[(0,0),(.012,-.012),(.018,-.08)] if not LOD else [(0,0),(.018,-.04)],'chrome',closed=False,ang=60)
    p=A(*it); panel(RB,F_rbump,(p,['x']*len(p)),off=-.048 if not LOD else -.03,mat='black',hem=0)
    if not LOD:
        strips(RB,F_rbump,p[1:],[(.004,0),(-.004,-.05)] if area(np.concatenate([p]))<0 else [(-.004,0),(.004,-.05)],'black',closed=False)
        panel(RB,F_rbump,loop(([(s(0),.572),(s(.1525),.572),(s(.1525),.700)],'h'),([(s(.1525),.700),(s(0),.700)],'h'),([(s(0),.700),(s(0),.572)],'x')),off=-.036,hem=.008,mat='plate',uvf=lambda p:p[:,1:],w=1.2)
        # rear corner reflectors, hitch
        box((-3.02,0,.486),(.20,.078,.078),'under',w=.6,skip='+x'); quadf([(-3.1202,-.028,.458),(-3.1202,.028,.458),(-3.1202,.028,.514),(-3.1202,-.028,.514)],'gap',(-1,0,0),g='one',w=.5); box((-2.93,.30,.50),(.09,.60,.06),'under',w=.3)
    quadf([(-2.93,0,.49),(-2.93,.90,.49),(-2.93,.90,.78),(-2.93,0,.78)],'under',(-1,0,0),w=.2); quadf([(-2.93,0,.750),(-2.99,0,.750),(-2.985,.78,.750),(-2.93,.78,.750)],'under',(0,0,-1),w=.2)
def under(C):
    """wheel wells, floor, frame, axles: seen from low, and through the wheel openings"""
    for cx,yi in ((AX,.46),(-AX,.50)):
        n=10 if not LOD else 6; a=archline(cx,.44,n,.012); R=[np.c_[a[:,0],np.full(n,y),a[:,1]] for y in (.958,yi)] if not LOD else [np.c_[a[:,0],np.full(n,y),a[:,1]] for y in (.958,yi)]
        V,F=quadgrid(R); c=A(cx,0,.42); F=[f if np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]])@(A(cx,V[f][:,1].mean(),.42)-V[f].mean(0))>0 else f[::-1] for f in F]; P.add(V,F,'liner',ang=60,w=.45)
        quadf([(p[0],yi,p[1]) for p in a],'liner',(0,1,0),w=.35)
    k=dict(w=.18); X0,X1=1.33,-1.33
    quadf([(X0,0,.452),(X0,.925,.462),(X1,.925,.462),(X1,0,.452)],'under',(0,0,-1),**k); quadf([(-1.33,0,.80),(-1.33,.95,.80),(-2.76,.94,.80),(-2.76,0,.80)],'under',(0,0,-1),**k); quadf([(-2.76,0,.80),(-2.76,.94,.80),(-2.93,.86,.80),(-2.93,0,.80)],'under',(0,0,-1),**k); quadf([(2.66,0,.352),(2.62,.56,.352),(1.32,.50,.40),(1.32,0,.40)],'under',(0,0,-1),**k); quadf([(-1.33,0,.452),(-1.33,.925,.46),(-1.33,.95,.80),(-1.33,0,.80)],'under',(-1,0,0),**k)
    quadf([(1.33,0,.40),(1.33,.93,.47),(1.33,.93,.9),(1.33,0,.9)],'under',(1,0,0),**k); quadf([(2.36,.46,.42),(2.36,.95,.47),(2.36,.95,.75),(2.36,.46,.75)],'under',(-1,0,0),**k); quadf([(-2.36,.5,.50),(-2.36,.95,.50),(-2.36,.95,.80),(-2.36,.5,.80)],'under',(1,0,0),**k); quadf([(-2.36,.5,.505),(-2.36,.925,.505),(-2.93,.86,.53),(-2.93,.5,.53)],'under',(0,0,-1),**k)
    # frame rails, axles, brake calipers, springs
    box((-.35,.43,.415),(5.1,.075,.13),'frame2',w=.3); cyl((-AX,0,TR),(-AX,.74,TR),.042,seg=8 if not LOD else 5,mat='frame2',caps=(0,0),w=.35); cyl((AX,.30,TR+.02),(AX,.74,TR),.026,seg=6 if not LOD else 4,mat='frame2',caps=(0,0),w=.3)
    if LOD: return
    loft([[(-AX+r*math.cos(a),y,TR+r*math.sin(a)) for a in np.arange(8)/8*2*pi] for y,r in ((.17,.045),(.10,.115),(0,.135))],'frame2',caps=(0,0),w=.3)
    for z,o in ((.335,.02),(.60,0)): tube([(AX+.17,.45,z+.02),(AX+o,.70,z),(AX-.17,.45,z+.02)],.020,4,'frame2',caps=(0,0),w=.3)
    tube([(-1.40,.56,.44),(-AX,.56,.37),(-2.30,.56,.45)],.026,4,'frame2',caps=(0,0),w=.3)
    box((AX-.150,.800,TR+.075),(.085,.085,.17),'caliper',skip='-y',w=.6); box((-AX+.150,.800,TR+.075),(.075,.080,.14),'caliper',skip='-y',w=.6)
    cyl((1.2,0,.44),(-AX+.1,0,.43),.038,seg=6,mat='frame2',caps=(0,0),w=.2)
    P.g='one'; tube([(.6,-.24,.43),(-1.3,-.26,.43),(-2.2,-.70,.58),(-2.60,-.74,.455)],.032,5,'frame2',caps=(0,0),w=.3); tube([(-2.58,-.73,.455),(-2.70,-.83,.44),(-2.79,-.905,.437)],.040,9,'chrome',caps=(0,1),w=.6); lathe([(.37,-.05),(.37,.05),(.29,.085),(0,.07)],(-2.50,0,.66),(0,0,-1),12,'tyre',w=.2); P.g='half'
def extras(C):
    """things on one side only"""
    if LOD: return
    r=rc([(1.322,.945,.02),(1.470,.945,.02),(1.470,1.098,.02),(1.322,1.098,.02)],n=2); r=REAR.inv(cast(RN,F_bed,r)); n=len(r)
    strips(REAR,F_bed,r,[(-.0045,.0032),(.004,.0032)],'gap',g='one'); panel(REAR,F_bed,(inset(r,.0012),['h']*n),off=.0050,hem=.0035,mat='paint',g='one')
    # antenna fin
    R=[]
    for z,x0,x1,w in ((0,.105,-.085,.030),(.020,.055,-.079,.022),(.052,-.045,-.070,.006)):
        a=np.arange(8)/8*2*pi; b=float(roofz(A(-.92),A(0))[0])-.004; R.append(np.c_[-.92+(x0+x1)/2+(x0-x1)/2*np.cos(a),w*np.sin(a),np.full(8,b+z)])
    loft(R,'gloss',caps=(0,1),ang=70,g='one')
def wheel():
    """one wheel at the origin, its outer face toward +Y"""
    P.g='wheel'; y=(0,1,0); n=32 if not LOD else 22; k=dict(g='wheel')
    if LOD:
        lathe([(.272,.104),(.340,.137),(.402,.120),(.420,.088),(.420,-.088),(.36,-.135)],(0,0,0),y,n,'tyre',ang=50); lathe([(.272,.104),(.250,.090),(.235,.02)],(0,0,0),y,n,'rimdark'); lathe([(.245,.02),(0,.02)],(0,0,0),y,n,'gap',w=.4)
        for i in range(6):
            a=i/6*2*pi+pi/2; r,t=A(math.cos(a),0,math.sin(a)),A(-math.sin(a),0,math.cos(a)); V=[r*q+t*w+A(0,h,0) for q,w,h in ((.0,-.03,.095),(.0,.03,.095),(.258,.045,.100),(.258,-.045,.100))]; quadf([tuple(v) for v in V],'rim',(0,1,0))
        lathe([(.075,.090),(.060,.108),(0,.110)],(0,0,0),y,8,'rim'); return
    W=.1375; y=(0,1,0)
    # tyre: bead and rim guard, round sidewall, shoulder, tread, inner side
    lathe([(.268,.098),(.288,.117),(.336,W),(.384,W-.007)],(0,0,0),y,n,'tyre',ang=45,w=1.1); lathe([(.384,W-.007),(.4165,W-.036)],(0,0,0),y,n,'shoulder',ang=50,w=1.1); lathe([(.4165,W-.036),(.4165,-W+.036)],(0,0,0),y,n,'crown',ang=60,w=1.); lathe([(.4165,-W+.036),(.246,-.118)],(0,0,0),y,n,'tyre',ang=50,w=.35)
    # shoulder blocks stand proud
    m=20
    for i in range(m):
        a0=(i+.15)/m*2*pi; a1=(i+.85)/m*2*pi; T=lambda a,p:(p[0]*math.cos(a),p[1],p[0]*math.sin(a)); pf=[(.4215,W-.052),(.4125,W-.0150),(.385,W+.0008)]; q=(.398,W-.034)
        V=[T(a0+.018,p) for p in pf]+[T(a1-.018,p) for p in pf]+[T(a0,q),T(a1,q)]; F=[[0,1,4,3],[1,2,5,4],[6,0,1],[6,1,2],[7,4,3],[7,5,4]]; P.add(V,outward(V,F,A(*T((a0+a1)/2,(.385,W-.045)))),'shoulder',ang=35,w=.9,**k)
    # rim: bright outer lip, dark barrel, brake disc and hat behind
    lathe([(.273,.100),(.274,.1175),(.260,.1175),(.2535,.103)],(0,0,0),y,40,'rim',ang=50,w=1.2); lathe([(.2535,.103),(.238,-.055)],(0,0,0),y,24,'rimdark',ang=50,w=.5); lathe([(.242,-.050),(.175,-.050)],(0,0,0),y,16,'gap',w=.2)
    lathe([(.180,-.022),(.090,-.022),(.085,.010)],(0,0,0),y,16,'disc',ang=30,w=.8)
    # six spokes: machined face, dark sides, a shallow channel down the middle
    for i in range(6):
        a=i/6*2*pi+pi/2; r,t=A(math.cos(a),0,math.sin(a)),A(-math.sin(a),0,math.cos(a)); R=[]
        for q,w,h in ((.060,.0335,.0885),(.150,.0350,.0965),(.2560,.0530,.1080)): R.append([r*q+t*x*w+A(0,h+o,0) for x,o in ((-1.18,-.046),(-1.0,-.006),(-.86,0),(-.30,0),(0,-.0105),(.30,0),(.86,0),(1.0,-.006),(1.18,-.046))])
        V,F=quadgrid([A(*x) for x in R]); nn=len(R[0]); F=[f if np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]])@(A(0,1,0)+t*np.sign((V[f].mean(0)@t))*.6*(1 if (j%(nn-1)) in(0,nn-2) else 0))>0 else f[::-1] for j,f in enumerate(F)]
        fc=[f for j,f in enumerate(F) if (j%(nn-1)) in(1,2,5,6)]; dk=[f for j,f in enumerate(F) if (j%(nn-1)) not in(1,2,5,6)]; P.add(V,fc,'rim',ang=35,w=1.5,**k); P.add(V,dk,'rimdark',ang=35,w=1.2,**k)
    lathe([(.087,.060),(.085,.0905),(.046,.0905),(.041,.102),(.0,.106)],(0,0,0),y,16,'rimdark',mats=['rimdark','rim','rim','capc'],ang=35,w=1.5)
    for i in range(6): a=(i+.5)/6*2*pi+pi/2; c=A(math.cos(a)*.0635,.089,math.sin(a)*.0635); lathe([(.0098,0),(.0085,.015),(0,.0175)],c,y,6,'chrome',ang=25,w=1.5)
def truck(lod=0):
    global P,LOD; P=Pile(); LOD=lod; C=shell(); P.g='half'
    for f in (glass,gaps,lamps,grille,front_bumper,cowl,mirrors,handles,boards,bed,tail,rear_bumper,under,extras):
        n=len(P.items); f(C); print('PART',f.__name__,sum(len(q)-2 for i in P.items[n:] for q in i['F']))
    wheel(); P.g='half'; t=P.tris(); print('TRIS',t,'whole truck',t['half']*2+t.get('one',0)+t['wheel']*4); return P

# ------------------------------------------------------------------ the cabin: never shipped, only photographed through each window and laid on the glass
def cabin():
    b=lambda *a,**k:box(*a,**k,g='one'); T='c_trim'; S='c_seat'
    quadf([(1.1,-.9,.52),(1.1,.9,.52),(-1.15,.9,.52),(-1.15,-.9,.52)],T,(0,0,1),g='one'); quadf([(.42,-.70,1.835),(.42,.70,1.835),(-1.10,.70,1.835),(-1.10,-.70,1.835)],'c_roof',(0,0,-1),g='one')
    for sd in (1,-1):
        quadf([(1.0,sd*.90,.5),(-1.12,sd*.90,.5),(-1.12,sd*.90,1.335),(1.0,sd*.90,1.335)],T,(0,-sd,0),g='one')
        for x in (.12,-.80): b((x,sd*.86,1.10),(.50,.07,.06),T,b=.02)
        y=sd*.40
        b((.10,y,.86),(.54,.50,.17),S,b=.05); b((.36,y,.70),(.03,.4,.2),T); M=Matrix.Rotation(math.radians(-14),3,'Y'); b((-.20,y,1.175),(.15,.49,.62),S,b=.055,M=[tuple(r) for r in M]); b((-.285,y,1.575),(.095,.27,.19),S,b=.04,M=[tuple(r) for r in M])
        for k in (-.05,.05): cyl((-.268,y+k,1.44),(-.280,y+k,1.52),.007,seg=6,mat='c_metal',g='one')
        b((-1.055,y,1.54),(.09,.25,.15),S,b=.04)
    b((-.72,0,.86),(.54,1.42,.17),S,b=.05); M=Matrix.Rotation(math.radians(-12),3,'Y'); b((-1.00,0,1.14),(.14,1.42,.58),S,b=.05,M=[tuple(r) for r in M]); b((.02,0,.86),(.70,.24,.30),T,b=.04); b((-1.0,0,1.50),(.08,.2,.12),S,b=.03)
    # dash, screen, wheel, mirror
    b((.90,0,1.19),(.42,1.66,.24),T,b=.06); b((.70,0,1.235),(.035,.30,.20),'c_screen',b=.008); b((.73,.38,1.315),(.10,.36,.07),T,b=.02)
    c=A(.515,.38,1.235); ax=unit(A(-.90,0,.42)); x,y,_=frame(ax); R=[]
    for a in np.arange(28)/28*2*pi: d=x*math.cos(a)+y*math.sin(a); R.append(A(*[c+d*(.188+.016*math.cos(t))+ax*.016*math.sin(t) for t in np.arange(8)/8*2*pi]))
    V,F=quadgrid(R+[R[0]],True); P.add(V,F,'c_wheel',g='one'); b(tuple(c+A(.02,0,-.01)),(.05,.14,.12),'c_wheel',b=.02)
    for a in (0,pi,-pi/2): d=x*math.cos(a)+y*math.sin(a); tube([c+d*.05,c+d*.18],.015,6,'c_wheel',g='one')
    cyl(tuple(c),(.80,.38,1.10),.03,seg=8,mat='c_wheel',g='one'); b((.385,0,1.715),(.03,.24,.07),'c_wheel',b=.012); cyl((.39,0,1.74),(.44,0,1.80),.008,seg=6,mat='c_wheel',g='one')

# ------------------------------------------------------------------ materials
def linear(c): c=np.asarray(c,float); return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def picture_of(name,a,sp='Non-Color'):
    """numpy picture (rows bottom up, linear values) to a Blender image"""
    h,w=a.shape[:2]; im=bpy.data.images.new(name,w,h,alpha=False,float_buffer=True); im.colorspace_settings.name=sp; q=np.ones((h,w,4),np.float32); q[...,:3]=a if a.ndim==3 else a[...,None]; im.pixels.foreach_set(q.ravel()); im.update(); return im
def material(name,col=(.5,.5,.5),rough=.5,metal=0.,emit=None,img=None,rimg=None,eimg=None,scale=(1,1),rep=True,mimg=None):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if emit: b.inputs['Emission Color'].default_value=(*emit,1); b.inputs['Emission Strength'].default_value=1
    if img or rimg or eimg or mimg:
        u=nt.nodes.new('ShaderNodeUVMap'); u.uv_map='uv'; mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(*scale,1); nt.links.new(u.outputs[0],mp.inputs[0])
        for im,k in ((img,'Base Color'),(rimg,'Roughness'),(eimg,'Emission Color'),(mimg,'Metallic')):
            if im is None: continue
            t=nt.nodes.new('ShaderNodeTexImage'); t.image=im; t.extension='REPEAT' if rep else 'EXTEND'; nt.links.new(mp.outputs[0],t.inputs[0]); nt.links.new(t.outputs[0],b.inputs[k])
            if k=='Emission Color': b.inputs['Emission Strength'].default_value=1
    return m
def grid(w,h): return np.meshgrid((np.arange(w)+.5)/w,(np.arange(h)+.5)/h)
def soft(x,a,b): return np.clip((x-a)/(b-a),0,1)
def pictures():
    I={}
    # grille mesh: small hexagon holes. One tile is 36 x 20.8 mm
    x,y=grid(128,74); X=x*36.; Y=y*20.785; d=np.full_like(X,99.)
    for cx in (0,18,36):
        for cy in (0,20.785): d=np.minimum(d,np.maximum(np.abs(X-cx)*.866+np.abs(Y-cy)*.5,np.abs(Y-cy)))
    for cx in (9,27): d=np.minimum(d,np.maximum(np.abs(X-cx)*.866+np.abs(Y-10.39)*.5,np.abs(Y-10.39)))
    k=soft(d,7.2,8.4); I['mesh']=picture_of('mesh',.0025+k*.040)
    # step pads: ribs across
    x,y=grid(64,64); r=np.abs(((y*2)%1)-.5)*2; I['tread']=picture_of('tread',.014+.030*soft(r,.35,.6))
    # tyre: sidewall rings, fine ribs near the tread, raised blocks of a plain band (u once round, v = metres along the profile, 0 at the rim)
    w,h=2048,96; x,y=grid(w,h); v=y*.13; c=np.full_like(x,.021); rib=(np.sin(x*2*pi*180)>.0)*1.; band=(v>.098)&(v<.116); c+=band*rib*.013
    for q in (.030,.088): c+=.016*np.exp(-((v-q)/.0014)**2)
    # a plain made-up size mark pattern: small raised bars twice round, not a name
    rs=np.random.RandomState(4)
    for o in (.06,.56):
        z=o
        for ln in (.010,.006,.010,.012,.004,.010,.010,.006,.012,.010): 
            on=(x>z)&(x<z+ln)&(v>.050)&(v<.074); c+=on*.022; z+=ln+.0045
    I['tyre']=picture_of('tyre',c)
    # tread: staggered blocks with grooves (u once round, v across)
    w,h=2048,192; x,y=grid(w,h); c=np.full_like(x,.024); W=.203; v=y*W
    g=np.zeros_like(x)
    for q in (.052,.1015,.151): g=np.maximum(g,1-soft(np.abs(v-q-.004*np.sin(x*2*pi*40)),.0035,.0050))
    lane=np.digitize(v,[.052,.1015,.151]); ph=np.array([0,.5,.18,.66])[lane]; t=((x*40+ph+(v-.1)*np.array([1.5,-3.,3.,-1.5])[lane])%1); g=np.maximum(g,1-soft(np.abs(t-.5),.055,.085)); si=((x*80+ph+(v-.1)*4)%1); g=np.maximum(g,.45*(1-soft(np.abs(si-.5),.03,.06))); I['crown']=picture_of('crown',c*(1-.88*g))
    # tail lamp (u round the corner from the side to the tailgate, v up)
    w,h=256,512; x,y=grid(w,h); red=np.array([.36,.006,.006]); C=np.ones((h,w,3))*red*(.70+.18*np.sin(x*2*pi*22)[...,None]*np.ones(3)); E=np.zeros((h,w,3))
    def rr(x0,x1,y0,y1,s=.010): return soft(x-x0,0,s*2)*soft(x1-x,0,s*2)*soft(y-y0,0,s)*soft(y1-y,0,s)
    def put(k,col,e=None):
        nonlocal C,E
        k=k[...,None]; C=C*(1-k)+np.array(col)*k; E=E*(1-k)+(np.array(e) if e is not None else 0)*k
    edge=1-rr(.02,.98,.012,.988); put(edge,(.035,.004,.004)); put(rr(.20,.93,.43,.565),(.02,.02,.02)); put(rr(.23,.90,.447,.548),(.60,.62,.64)); put(rr(.23,.90,.447,.548)*(np.sin(x*2*pi*16)>.2)*.5,(.30,.32,.34))
    for a,b in ((.60,.94),(.06,.40)): put(rr(.17,.93,a,b),(.10,.003,.003)); put(rr(.21,.89,a+.024,b-.024),(.80,.030,.020),(.42,.010,.006)); put(rr(.29,.81,a+.066,b-.066),(.17,.004,.004)); put(rr(.29,.81,a+.066,b-.066)*(np.abs(((y*46)%1)-.5)>.30),(.34,.010,.008))
    put(rr(.04,.12,.10,.90),(.52,.02,.012)); I['tail']=picture_of('tail',C); I['taile']=picture_of('taile',E)
    # plate: blank, with a thin frame and two bolts (u = metres from the middle, v = metres up from .572)
    x,y=grid(256,128); X=x*.16; Y=y*.13; c=np.full((128,256),.62); c[(X>.149)|(Y<.0035)|(Y>.1245)]=.05; c[(X>.140)&(X<.1425)|(Y<.0125)&(Y>.0100)&(X<.1425)|(Y>.1155)&(Y<.118)&(X<.1425)]=.25; c[np.hypot(X-.088,Y-.106)<.0045]=.18; I['plate']=picture_of('plate',c)
    # lamp insides: fine upright reflector ribs (metres along the nose)
    x,y=grid(64,8); I['ribs']=picture_of('ribs',.012+.10*soft(np.abs(x-.5)*2,.72,.98))
    return I
PAINTS=dict(red=((.355,.0115,.0100),.19,.16),charcoal=((.052,.057,.065),.20,.34))
def materials(paint,glasspic=None):
    I=pictures(); (c,r,mt)=PAINTS[paint]; red=paint=='red'; M={}
    def m(n,*a,**k): M[n]=material(n,*a,**k)
    m('paint',c,r,mt); m('cup',tuple(q*.42 for q in c),r+.05,mt); m('black',(.017,.017,.018),.50); m('gloss',(.006,.006,.007),.09); m('trim',(.011,.011,.012),.32); m('frit',(.005,.005,.006),.14); m('gap',(.0015,.0015,.0015),.9)
    m('chrome',(.66,.67,.69),.11,1.); m('frame',*(((.62,.63,.65),.16,1.) if red else ((.050,.052,.057),.20,.7))); m('bar',*(((.52,.53,.55),.20,1.) if red else ((.040,.042,.046),.24,.7)))
    if not red: m('chrome',(.60,.61,.63),.13,1.)
    m('mesh',rough=.5,img=I['mesh'],scale=(1/.036,1/.020785)); m('lampwall',(.030,.031,.034),.22,.6); m('lampback',rough=.18,metal=.55,img=I['ribs'],scale=(1/.014,1)); m('drl',(.80,.82,.86),.25,emit=(.62,.66,.72)); m('lens',(.055,.075,.105),.035,.35); m('amber',(.50,.115,.008),.12); m('foglens',(.62,.65,.68),.10,.30)
    m('hook',(.42,.014,.010) if not red else (.020,.020,.022),.38); m('plateh',(.012,.012,.013),.55); m('mirror',(.62,.66,.70),.03,1.); m('tread',rough=.75,img=I['tread'],scale=(1/.05,1/.05)); m('under',(.012,.012,.012),.9); m('liner',(.010,.010,.010),.95); m('frame2',(.022,.022,.023),.65,.2); m('caliper',(.16,.16,.165),.45,.6)
    m('bedfloor',(.040,.040,.042),.60); m('bedwall',(.036,.036,.038),.58); m('bedpress',(.027,.027,.029),.58); m('railcap',(.019,.019,.020),.60)
    m('tail',rough=.09,img=I['tail'],eimg=I['taile'],rep=False); m('tailedge',(.13,.004,.004),.15); m('red',(.40,.008,.008),.15,emit=(.10,.0,.0)); m('plate',rough=.45,img=I['plate'],scale=(1/.16,1/.13),rep=False); M['plate'].node_tree.nodes['Mapping'].inputs['Location'].default_value=(0,-.572/.13,0)
    m('tyre',rough=.86,img=I['tyre'],scale=(1,1/.13)); m('shoulder',(.024,.024,.0245),.90); m('crown',rough=.90,img=I['crown'],scale=(1,1/.203))
    m('rim',*(((.66,.67,.69),.20,1.) if red else ((.60,.61,.63),.20,1.))); m('rimdark',(.045,.046,.050),.34,.6); m('disc',(.30,.29,.285),.36,.9); m('capc',(.020,.020,.022),.22,.2)
    if glasspic: m('glass',rough=.085,img=picture_of('glasspic',np.load(glasspic)),rep=False)
    else: m('glass',(.02,.025,.03),.05)
    for n,c,r in (('c_trim',(.055,.055,.058),.7),('c_seat',(.17,.165,.155),.6),('c_roof',(.42,.41,.39),.9),('c_metal',(.5,.5,.5),.3),('c_wheel',(.018,.018,.019),.45),('c_screen',(.012,.014,.018),.1)): m(n,c,r)
    return M

# ------------------------------------------------------------------ from the pile to Blender objects
def corners(it): return np.concatenate([np.asarray(f) for f in it['F']])
def flip(it):
    """the mirror image across the middle of the truck, sharing the same place in the picture"""
    st=np.r_[0,np.cumsum([len(f) for f in it['F']])]; ix=np.concatenate([np.arange(a,b)[::-1] for a,b in zip(st,st[1:])]); m=A(1,-1,1); r=dict(it); r['V']=it['V']*m; r['F']=[f[::-1] for f in it['F']]; r['N']=(it['N']*m)[ix]
    for k in ('uv','at','au'):
        if it.get(k) is not None: r[k]=np.asarray(it[k])[ix]
    return r
def unwrap(items):
    """one picture for everything: panels keep their flat maps, the rest is unfolded, important parts get more room"""
    V=[];F=[];n=0; ch=[]; w=[]
    for it in items:
        V.append(it['V']); F+=[[i+n for i in f] for f in it['F']]; n+=len(it['V']); ch+=[it['at'] is not None]*len(it['F']); w+=[it['w']]*sum(map(len,it['F']))
    V=np.concatenate(V); _,ui,inv=np.unique(np.round(V/3e-5).astype(np.int64),axis=0,return_index=True,return_inverse=True); inv=inv.ravel(); k0=[len(set(inv[f]))==len(f) for f in F]; assert all(k0),('tiny face',k0.count(False)); V=V[ui]; F=[[int(inv[i]) for i in f] for f in F]
    me=bpy.data.meshes.new('uw'); me.from_pydata(V.tolist(),[],F); me.update(); o=bpy.data.objects.new('uw',me); bpy.context.scene.collection.objects.link(o); uv=me.uv_layers.new(name='a'); at=np.concatenate([np.asarray(it['at'],float) if it['at'] is not None else np.zeros((sum(map(len,it['F'])),2)) for it in items]); uv.data.foreach_set('uv',at.astype(np.float32).ravel())
    for q in bpy.context.view_layer.objects: q.select_set(False)
    o.select_set(True); bpy.context.view_layer.objects.active=o; ch=np.array(ch); me.polygons.foreach_set('select',~ch); O=bpy.ops
    O.object.mode_set(mode='EDIT'); O.mesh.select_mode(type='FACE'); O.object.mode_set(mode='OBJECT'); me.polygons.foreach_set('select',~ch); O.object.mode_set(mode='EDIT'); O.uv.smart_project(angle_limit=math.radians(62),island_margin=0); O.uv.select_all(action='SELECT'); O.uv.average_islands_scale(); O.object.mode_set(mode='OBJECT')
    U=np.empty(len(me.loops)*2,np.float32); me.uv_layers['a'].data.foreach_get('uv',U); U=U.reshape(-1,2)
    # unfolded parts come out at some scale of their own: bring them to metres like the charts
    a3=[];a2=[]
    for q in me.polygons:
        if not ch[q.index]: p=U[list(q.loop_indices)]; a3.append(q.area); a2.append(abs(sum((p[j][0]-p[0][0])*(p[j+1][1]-p[0][1])-(p[j][1]-p[0][1])*(p[j+1][0]-p[0][0]) for j in range(1,len(p)-1)))/2)
    k=(sum(a3)/max(sum(a2),1e-9))**.5; U[~np.repeat(ch,[len(f) for f in F])]*=k; print('UNFOLD scale',round(k,3),'spread',U.min(0),U.max(0)); U=U*np.array(w)[:,None]; me.uv_layers['a'].data.foreach_set('uv',U.astype(np.float32).ravel())
    O.object.mode_set(mode='EDIT'); O.mesh.select_all(action='SELECT'); O.uv.select_all(action='SELECT'); O.uv.pack_islands(rotate=True,margin_method='FRACTION',margin=.0014 if not LOD else .003,shape_method='CONCAVE'); O.object.mode_set(mode='OBJECT'); me.uv_layers['a'].data.foreach_get('uv',U2:=np.empty(len(me.loops)*2,np.float32)); U=U2.reshape(-1,2); p=0
    for it in items: k=sum(map(len,it['F'])); it['au']=U[p:p+k].copy(); p+=k
    T=np.array([[U[l] for l in q.loop_indices[:3]] for q in me.polygons]); print('ROOM USED',round(float(sum(abs((b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]))/2*(len(q.loop_indices)-2) for (a,b,c),q in zip(T,me.polygons))),3)); bpy.data.objects.remove(o)
def mesh_object(name,items,M,at=(0,0,0)):
    """facing -Y, like every car in the shop"""
    V=[];F=[];n=0;N=[];uv=[];au=[];mi=[];mats=list(dict.fromkeys(i['mat'] for i in items)); T=A((0,1,0),(-1,0,0),(0,0,1))
    for it in items: V.append(it['V']); F+=[[i+n for i in f] for f in it['F']]; n+=len(it['V']); k=sum(map(len,it['F'])); N.append(it['N']); uv.append(np.zeros((k,2)) if it['uv'] is None else np.asarray(it['uv'])); au.append(it['au'] if it.get('au') is not None else np.zeros((k,2))); mi+=[mats.index(it['mat'])]*len(it['F'])
    me=bpy.data.meshes.new(name); me.from_pydata((np.concatenate(V)@T.T).tolist(),[],F); me.update(); [me.materials.append(M[k]) for k in mats]; me.polygons.foreach_set('material_index',mi); me.polygons.foreach_set('use_smooth',[True]*len(F)); me.uv_layers.new(name='uv').data.foreach_set('uv',np.concatenate(uv).astype(np.float32).ravel())
    au=np.concatenate(au)
    for k,q in (('au',0),('av',1)): me.attributes.new(k,'FLOAT','CORNER').data.foreach_set('value',au[:,q].astype(np.float32))
    me.normals_split_custom_set(unit(np.concatenate(N)@T.T).tolist()); o=bpy.data.objects.new(name,me); o.location=tuple(T@A(*at)); bpy.context.scene.collection.objects.link(o); return o
WY=.848
def objects(M):
    I=P.items; half=[i for i in I if i['g']=='half']; one=[i for i in I if i['g']=='one']; wh=[i for i in I if i['g']=='wheel']; whr=[flip(i) for i in wh]
    out=[mesh_object('body',half+[flip(i) for i in half]+one,M)]
    for n,x,y in (('wheel_fl',AX,1),('wheel_fr',AX,-1),('wheel_rl',-AX,1),('wheel_rr',-AX,-1)): out.append(mesh_object(n,wh if y>0 else whr,M,(x,y*WY,TR)))
    bpy.context.view_layer.update(); return out
def glass_picture(sh,path,res=640):
    """photograph the cabin from where a visitor stands, once per side, and darken it the way tinted glass does"""
    truck(0); keep=[i for i in P.items if i['mat'] not in('glass',)]; P.items[:]=keep; cabin(); M=materials('charcoal'); b=M['paint'].node_tree.nodes['Principled BSDF'].inputs; b['Base Color'].default_value=(.10,.10,.10,1); b['Metallic'].default_value=0; b['Roughness'].default_value=.8
    M['gap'].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.05,.05,.05,1); objects(M); s=bpy.context.scene; sh.gpu(); w=s.world or bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; g=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground'); wo=next((n for n in w.node_tree.nodes if n.type=='OUTPUT_WORLD'),None) or w.node_tree.nodes.new('ShaderNodeOutputWorld'); w.node_tree.links.new(g.outputs[0],wo.inputs[0]); g.inputs[0].default_value=(1,.98,.95,1); g.inputs[1].default_value=1.
    s.cycles.samples=160; s.cycles.use_denoising=True; s.render.resolution_x=s.render.resolution_y=res; s.render.image_settings.file_format='OPEN_EXR'; s.view_settings.view_transform='Raw'; T=A((0,1,0),(-1,0,0),(0,0,1)); out=[]
    for k in 'LRWB':
        e,a,z=EYES[k]; cd=bpy.data.cameras.new(k); c=bpy.data.objects.new(k,cd); s.collection.objects.link(c); c.location=tuple(T@e); c.rotation_euler=(Vector(T@a)-Vector(T@e)).to_track_quat('-Z','Y').to_euler(); cd.sensor_width=36; cd.lens=36*z; s.camera=c; s.render.filepath=OUT+'work/cab_'+k+'.exr'; bpy.ops.render.render(write_still=True)
        im=bpy.data.images.load(OUT+'work/cab_'+k+'.exr'); q=np.empty(res*res*4,np.float32); im.pixels.foreach_get(q); out.append(q.reshape(res,res,4)[...,:3])
    pic=[]
    for k,q in zip('LRWB',out):
        q=np.minimum(q,1.); q=q/(1+3.2*q); t=dict(L=.40,R=.40,W=.46,B=.34)[k]; q=q**1.15*t*np.array([.93,1.,1.03])+np.array([.0025,.0032,.0036])
        pic.append(q)
    a=np.concatenate(pic,1).astype(np.float32); np.save(path,a); print('GLASS',a.mean(),a.max())

def road(paint,name,gp):
    """the light one that drives past: one 512 picture, one material, five parts, plain glTF"""
    sh=pipeline(); sh.SITE=OUT+'work/road/'; sh.META=OUT+'work/road/meta/'
    for d in ('assets/shelf','assets/thumb','get','meta'): os.makedirs(sh.SITE+d,exist_ok=True)
    sh.reset(); truck(1); unwrap(P.items); M=materials(paint,gp)
    for k in ('chrome','frame','bar','rim'): c=M[k].node_tree.nodes['Principled BSDF'].inputs['Base Color']; c.default_value=(*[v*(.50 if v>.3 else 1) for v in c.default_value[:3]],1)      # no mirror finish here, so bright metal has to be a mid gray
    sh.finish('road-'+name,objects(M),size=512,shelf=512,parts=True,view=(-1.3,-1.2,.55),ao=.60,ao_dist=.40)
    # keep the colour picture only
    sh.reset(); bpy.ops.import_scene.gltf(filepath=sh.SITE+'get/road-'+name+'.glb')
    for m in bpy.data.materials:
        nt=m.node_tree; b=next((n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'),None)
        if not b: continue
        for l in list(nt.links):
            if l.to_node==b and l.to_socket.name!='Base Color': nt.links.remove(l)
        b.inputs['Metallic'].default_value=0; b.inputs['Roughness'].default_value=.38; b.inputs['Emission Strength'].default_value=0; m.name=name
        for n in [n for n in nt.nodes if n.type=='GROUP']: nt.nodes.remove(n)
    f=OUT+'road/'+name+'.glb'; bpy.ops.object.select_all(action='SELECT'); bpy.ops.export_scene.gltf(filepath=f,export_format='GLB',export_yup=True,export_image_format='JPEG',export_jpeg_quality=88,export_animations=False,export_draco_mesh_compression_enable=False); print('ROAD',name,os.path.getsize(f)//1024,'KB')

# ==== RUN
def main():
    want=[a for a in ARGS if a in('red','charcoal','road')] or ['red','charcoal','road']; sh=pipeline(); gp=OUT+'work/glass.npy'
    if 'glass' in ARGS or not os.path.exists(gp): sh.reset(); glass_picture(sh,gp)
    for w in want:
        if w=='road': [road(p,n,gp) for p,n in (('charcoal','pickup'),('red','pickup2'))]; continue
        t=time.time(); sh.reset(); truck(0); unwrap(P.items); M=materials(w,gp); o=objects(M); print('BUILT',w,round(time.time()-t,1))
        md=sh.finish('summit-pickup-'+w,o,size=2048,shelf=1024,parts=True,view=(-1.3,-1.2,.55),ao=.60,ao_dist=.40); print('DONE',w,round(time.time()-t,1),md)
main()
