# The robot Triceratops: a heavy hauler, 9 m long, back 3.2 m up, with a cabin on springs. Joints, body shapes and small helpers.
import sys, os; sys.path.insert(0,os.path.dirname(__file__))
from kit import *
import kit
_panel=kit.panel
def panel(g,cage,pts,name='',step=.15,**k): return _panel(g,cage,pts,name,step=step*(1. if kit.DET>=1 else 2.4 if cage in(TORSO,THIGH) else 1.65),**k)   # the light one keeps the outline, with fewer points inside
_box,_plate,_bolts=Geo.box,Geo.plate,Geo.bolts
def _b2(s,m,sx,sy,sz,mat='steel',c=.01,**k):   # for the light one: plain corners, no bolt heads
    if kit.DET>=1: return _box(s,m,sx,sy,sz,mat,c,**k)
    V=np.array([(a*sx/2,b*sy/2,d*sz/2) for a in(-1,1) for b in(-1,1) for d in(-1,1)]); F=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]; T=TILE.get(mat,1.); o=(s.rng.random()*7,s.rng.random()*7); uv=[[(V[i][x]/T+o[0],V[i][y]/T+o[1]) for i in f] for f,(x,y) in zip(F,((1,2),(1,2),(0,2),(0,2),(0,1),(0,1)))]; s.add(ap(m,V),F,mat,uv=uv,**k)
def _b3(s,m,sx,sy,sz,mat='steel',c=.01,**k):   # wood: the grain runs along the longest side
    n0=len(s.f); i0=s.n; _b2(s,m,sx,sy,sz,mat,c,**k)
    if mat!='wood': return
    m=np.asarray(m,float); V=(s.v[-1]-m[:3,3])@m[:3,:3]; a=int(np.argmax((sx,sy,sz))); T=TILE['wood']; o=(s.rng.random()*7,s.rng.random()*7)
    for q in range(n0,len(s.f)):
        f=list(s.f[q]); p=V[[i-i0 for i in f[0]]]; n=int(np.argmax(np.abs(np.cross(p[1]-p[0],p[-1]-p[0])))); u,v=[x for x in(0,1,2) if x!=n]; u,v=(v,u) if v==a else (u,v); f[2]=[(x[u]/T+o[0],x[v]/T+o[1]) for x in p]; s.f[q]=tuple(f)
_lathe=Geo.lathe
def _l2(s,p,d,prof,n=16,mat='steel',**k):
    n0=len(s.f); _lathe(s,p,d,prof,n,mat,**k)
    if mat=='wood':
        for q in range(n0,len(s.f)): f=list(s.f[q]); f[2]=[(v,u) for u,v in f[2]]; s.f[q]=tuple(f)
Geo.lathe=_l2; Geo.box=_b3; Geo.plate=lambda s,m,poly,th,mat='steel',c=.006,**k: _plate(s,m,poly,th,mat,c if kit.DET>=1 else 0,**k); Geo.bolts=lambda s,*a,**k: _bolts(s,*a,**k) if kit.DET>=1 else None
# ---- joints (left side; .R is made by mirroring) ----
J={}
def j(n,parent,p): J[n]=(parent,A(*p))
j('root',None,(0,0,0)); j('hips','root',(0,1.30,2.36)); j('chest','hips',(0,-.62,2.24)); j('cabin','hips',(0,.42,3.44))
TL=8; ty=[2.12]
for i in range(TL): ty.append(ty[-1]+.42-.018*i)
TLEN=ty[TL]-ty[0]; tz=lambda y:2.47-1.02*((max(y,2.12)-2.12)/TLEN)+.24*((max(y,2.12)-2.12)/TLEN)**2
for i in range(TL): j('tail%d'%(i+1),'hips' if i==0 else 'tail%d'%i,(0,ty[i],tz(ty[i])))
TEND=A(0,ty[TL],tz(ty[TL]))
NK=[(-2.02,2.12),(-2.20,2.11),(-2.37,2.09)]; HEAD=(-2.54,2.07); HS=1.08
for i,(y,z) in enumerate(NK): j('neck%d'%(i+1),'chest' if i==0 else 'neck%d'%i,(0,y,z))
j('head','neck3',(0,*HEAD)); HM=M4(rx(14)*HS,(0,*HEAD))   # the head's own space -> resting place (nose down)
def H(x,f,h): return ap(HM,A(x,-f,h))
j('jaw','head',tuple(H(0,.10,-.36)))
j('scap.L','chest',(.62,-1.30,2.44)); j('humer.L','scap.L',(.95,-1.50,1.78)); j('radius.L','humer.L',(1.09,-1.13,1.16)); j('hand.L','radius.L',(1.00,-1.42,.50))
FT=A(1.00,-1.66,.13)   # front of the hand, where its toes bend
for k,a in((1,0),(2,-34),(3,34)): d=rz(a)@A(0,-1,0); j('fing%d.L'%k,'hand.L',A(FT[0],FT[1]+.22,FT[2])+d*.22)
j('femur.L','hips',(.94,1.30,2.30)); j('tibia.L','femur.L',(1.02,.80,1.42)); j('meta.L','tibia.L',(.98,1.33,.70)); j('foot.L','meta.L',(.98,1.17,.24))
for k,a in((1,0),(2,-32),(3,32)): d=rz(a)@A(0,-1,0); j('toe%d.L'%k,'foot.L',A(.98,1.17,.13)+d*.24)
j('gun.L','chest',(1.16,-1.36,3.36)); j('barrel.L','gun.L',(1.16,-1.75,3.36))
for n in list(J):
    if n.endswith('.L'): p,q=J[n]; J[flipname(n)]=(flipname(p),q*A(-1,1,1))
P=lambda n: J[n][1]
# ---- body shapes ----
def sec(w,ht,hb): return [(0,ht),(.22*w,ht*.985),(.64*w,ht*.78),(.94*w,ht*.33),(1.0*w,-hb*.12),(.90*w,-hb*.56),(.54*w,-hb*.91),(0,-hb)]
def st(y,w,top,bot,cz,tilt=0): return ((0,y,cz),tilt,sec(w,top-cz,cz-bot))
TORSO=Cage([st(2.30,.40,2.82,2.02,2.42),st(1.78,.60,3.06,1.68,2.38),st(1.15,.77,3.20,1.38,2.32),st(.45,.97,3.22,1.14,2.22),st(-.25,1.08,3.14,1.02,2.12),st(-.90,1.00,2.99,1.03,2.06),st(-1.42,.84,2.82,1.14,2.04),st(-1.84,.70,2.63,1.34,2.06,-7),st(-2.12,.57,2.52,1.54,2.08,-10)],soft=.022)
CHS=TORSO.s_y(-.66)      # where the chest section starts
def nsec(w,ht,hb): return [(0,ht),(.35*w,ht*.96),(.80*w,ht*.55),(w,0.),(.84*w,-hb*.58),(.45*w,-hb*.93),(0,-hb)]
NECK=Cage([((0,-1.98,2.10),-8,nsec(.55,.42,.52)),((0,-2.22,2.10),-8,nsec(.50,.38,.46)),((0,-2.46,2.07),-6,nsec(.45,.35,.40)),((0,-2.66,2.04),-4,nsec(.41,.32,.36))],soft=.03)
def tsec(w,ht,hb): return [(0,ht),(.30*w,ht*.95),(.80*w,ht*.50),(w,-.05*hb),(.80*w,-hb*.60),(.36*w,-hb*.95),(0,-hb)]
TAIL=Cage([((0,y,tz(y)),0,tsec(w,h,b)) for y,w,h,b in((1.98,.50,.42,.48),(2.5,.42,.36,.40),(3.1,.32,.28,.31),(3.8,.21,.19,.21),(4.4,.125,.115,.125),(4.86,.07,.06,.065),(TEND[1]+.02,.03,.03,.03))],soft=.03)
# skull, built level (snout toward -Y) at the head joint; (forward distance, half outline from top centre to lower edge)
SK=[(-.08,[(0,.40),(.18,.39),(.33,.29),(.40,.10),(.42,-.12),(.38,-.31),(0,-.31)]),(.16,[(0,.46),(.21,.455),(.385,.36),(.43,.15),(.49,-.10),(.455,-.335),(0,-.335)]),(.42,[(0,.455),(.22,.45),(.40,.375),(.355,.17),(.425,-.06),(.40,-.335),(0,-.335)]),
    (.66,[(0,.385),(.17,.38),(.31,.31),(.285,.13),(.325,-.07),(.30,-.325),(0,-.325)]),(.92,[(0,.325),(.125,.32),(.225,.24),(.245,.08),(.245,-.09),(.22,-.32),(0,-.32)]),(1.14,[(0,.255),(.10,.25),(.175,.175),(.20,.03),(.20,-.12),(.175,-.325),(0,-.325)]),(1.27,[(0,.17),(.085,.165),(.145,.10),(.17,-.02),(.17,-.14),(.15,-.335),(0,-.335)])]
SKULL=Cage([((0,-f,0),0,q) for f,q in SK],soft=.016)
# beak: a curved line from the snout down to the hook, thinner as it goes
def bsec(w,t,b): return [(0,t),(.34*w,t*.93),(.80*w,t*.45),(w,-.15*b),(.86*w,-b),(0,-b)]
BK=[(1.10,-.04,2,.203,.290,.300),(1.25,-.05,10,.190,.248,.300),(1.39,-.10,24,.160,.212,.270),(1.51,-.19,42,.118,.168,.200),(1.578,-.305,62,.072,.112,.130),(1.595,-.415,82,.026,.040,.050)]
BEAK=Cage([((0,-f,h),-a,bsec(w,t,b)) for f,h,a,w,t,b in BK],soft=.02)
JW=[(.02,[(.355,-.30),(.385,-.40),(.31,-.55),(0,-.57)]),(.30,[(.345,-.335),(.37,-.44),(.29,-.605),(0,-.625)]),(.62,[(.255,-.345),(.275,-.44),(.215,-.585),(0,-.605)]),(.95,[(.185,-.35),(.20,-.43),(.155,-.555),(0,-.575)]),(1.16,[(.145,-.355),(.155,-.42),(.12,-.53),(0,-.55)]),(1.36,[(.085,-.33),(.095,-.385),(.072,-.48),(0,-.50)]),(1.47,[(.024,-.30),(.028,-.34),(.02,-.40),(0,-.415)])]
JAWC=Cage([((0,-f,0),0,q) for f,q in JW],soft=.02,half=False)
class Surf(Cage):
    """a body shape given by a formula instead of outlines. fn(a, b) -> points; out = which way is outside"""
    def __init__(s,fn,out,nu=120,nv=70):
        u,v=np.meshgrid(np.linspace(0,1,nu),np.linspace(0,1,nv),indexing='ij'); s.P=np.asarray(fn(u,v),float); s.nu,s.nv=nu,nv; du=np.gradient(s.P,axis=0); dv=np.gradient(s.P,axis=1); s.du=np.linalg.norm(du,axis=2)*(nu-1); s.dv=np.linalg.norm(dv,axis=2)*(nv-1); s.N=nrm(np.cross(du,dv)); s.flip=False
        o=np.asarray(out(s.P) if callable(out) else out,float)
        if np.mean(np.sum(s.N*o,2))<0: s.N=-s.N; s.flip=True
        s.C=s.P.mean(1); s.us=np.linspace(0,1,nu); s.tk=np.linspace(0,1,nv)
# frill: a big shield fanned round the back of the skull. th = degrees from straight up, q = 0 at the skull .. 1 at the rim
FO,FV,FN_=A(0,-.12,.10),A(0,.72,.694),A(0,-.694,.72); THM=108.
fR=lambda th: pchip([0,20,45,75,95,THM],[[1.27],[1.31],[1.34],[1.23],[1.09],[.95]],np.abs(np.ravel(th)))[:,0].reshape(np.shape(th))
fr0=lambda th: pchip([0,40,80,THM],[[.40],[.43],[.48],[.53]],np.abs(np.ravel(th)))[:,0].reshape(np.shape(th))
def frillp(th,q,off=0.):
    """in the head's own space"""
    th=np.asarray(th,float); q=np.asarray(q,float); th,q=np.broadcast_arrays(th,q); R,r0=fR(th),fr0(th); r=r0+(R-r0)*q; t=np.radians(th); u=r*np.sin(t)*.97; v=r*np.cos(t); d=-.34*u*u+.11*np.clip(q,0,2)**3+.012*np.cos(np.radians(th*360/29))*np.clip(q,0,1)**2+off
    return FO+u[...,None]*A(1,0,0)+v[...,None]*FV+d[...,None]*FN_
FRILL=Surf(lambda a,b: frillp((a*2-1)*THM,b),FN_,200,60)
fa=lambda th: (th/THM+1)/2       # degrees -> place along FRILL
for c in(SKULL,JAWC,BEAK,FRILL): c.P=ap(HM,c.P); c.N=nrm(c.N@HM[:3,:3].T); c.du=c.du*HS; c.dv=c.dv*HS; c.C=ap(HM,c.C)
# legs: closed rings of points round a line from joint to joint
def limb(a,b,fw,st,soft=.03):
    """st: (part of the way, [(out, forward)...]) ; fw = which way is forward"""
    a=np.asarray(a,float); b=np.asarray(b,float); d=nrm(b-a); f=nrm(np.asarray(fw,float)-d*(np.asarray(fw,float)@d)); o=np.cross(f,d); o=o if o[0]>0 else -o; R=np.stack([o,f,d],1); L=np.linalg.norm(b-a)
    c=Cage([((0,0,t*L),90,[(x,-y) for x,y in q]) for t,q in st],soft=soft,half=False,ring=True); c.P=a+c.P@R.T; c.N=c.N@R.T; c.C=a+c.C@R.T; m=c.P.mean(1,keepdims=True)
    if np.mean(np.sum((c.P-m)*c.N,2))<0: c.N=-c.N; c.flip=not c.flip
    c.R=R; return c
def ringpts(w,d,wi=None,fb=1.): wi=w*.75 if wi is None else wi; return [(-wi,0),(-wi*.72,d*.72),(0,d),(w*.74,d*.70),(w,0),(w*.76,-d*.70*fb),(0,-d*fb),(-wi*.72,-d*.72*fb)]
S_,E_,W_,K_,A_,T_=P('humer.L'),P('radius.L'),P('hand.L'),P('tibia.L'),P('meta.L'),P('foot.L')
THIGH=limb(P('femur.L'),K_,(0,-1,0),[(-.36,ringpts(.15,.28,.10)),(-.14,ringpts(.27,.52,.15)),(.14,ringpts(.33,.63,.19)),(.42,ringpts(.32,.55,.21)),(.72,ringpts(.28,.41,.21)),(.95,ringpts(.24,.31,.18)),(1.05,ringpts(.20,.25,.15))])
SHIN=limb(K_,A_,(0,-1,0),[(-.05,ringpts(.21,.27,.17)),(.14,ringpts(.235,.29,.18,1.2)),(.38,ringpts(.23,.26,.17,1.3)),(.70,ringpts(.19,.21,.15,1.15)),(.95,ringpts(.17,.18,.14))])
META=limb(A_,T_,(0,-1,0),[(.0,ringpts(.19,.20,.16)),(.45,ringpts(.195,.21,.165)),(1.0,ringpts(.24,.25,.21))])
UARM=limb(S_,E_,(0,-1,0),[(-.44,ringpts(.17,.24,.08)),(-.12,ringpts(.26,.38,.12)),(.25,ringpts(.27,.39,.16)),(.65,ringpts(.235,.30,.17)),(1.0,ringpts(.19,.23,.15))])
FARM=limb(E_,W_,(0,-1,0),[(-.05,ringpts(.19,.24,.15)),(.20,ringpts(.21,.25,.16)),(.60,ringpts(.175,.20,.145)),(1.0,ringpts(.165,.18,.14))])
HANDC=limb(W_,A(FT[0],-1.52,.10),(0,-1,0),[(.0,ringpts(.17,.18,.15)),(.5,ringpts(.19,.20,.165)),(1.0,ringpts(.24,.25,.21))])
# ---- helpers ----
PIECES=[]   # (geo, bone, group, mirrored?)
FL=Geo('frame','hips'); FC=Geo('frameC','hips')
def piece(name,bone,group,mir=True): g=Geo(name,bone); PIECES.append((g,bone,group,mir)); return g
def liner(g,cage,a0,a1,b0,b1,inset,mat='dark',na=10,nb=10,back=None,bone=None,w=None,mid=False,bmat='dark',btint=None):
    """the machine's own hull just under the armour"""
    aa=np.linspace(a0,a1,na); bb=np.linspace(b0,b1,nb); u,v=np.meshgrid(aa,bb,indexing='ij'); Pp=cage.at(u,v)-cage.nat(u,v)*inset; 
    if mid: Pp[...,0]=np.maximum(Pp[...,0],0.)
    V=Pp.reshape(-1,3); F=[(i*nb+k,(i+1)*nb+k,(i+1)*nb+k+1,i*nb+k+1) for i in range(na-1) for k in range(nb-1)]; c=len(F)//2; n=np.cross(V[F[c][1]]-V[F[c][0]],V[F[c][3]]-V[F[c][0]]); i,k=divmod(c,nb-1)
    if <email>(aa[i],bb[k])<0: F=[f[::-1] for f in F]
    k=TILE[mat]; U=lambda f:[(i//nb*(np.linalg.norm(Pp[1,nb//2]-Pp[0,nb//2]))/k,i%nb*np.linalg.norm(Pp[na//2,1]-Pp[na//2,0])/k) for i in f]
    g.add(V,F,mat,uv=[U(f) for f in F],bone=bone,w=([x for x in w for _ in range(nb)] if w else None))
    if back is not None: V2=(Pp-cage.nat(u,v)*back).reshape(-1,3); g.add(V2,[f[::-1] for f in F],bmat,uv=[U(f)[::-1] for f in F],bone=bone,tint=btint)
def grid(cage,a,b): return cage.at(np.array([a]),np.array([b]))[0],cage.nat(np.array([a]),np.array([b]))[0]
def onto(cage,a,b,h=0.,spin=0):
    """a flat spot on the body shape: x = along it, y = round it, z = out"""
    p,n=grid(cage,a,b); q=grid(cage,a+.02,b)[0] if a<=.97 else 2*p-grid(cage,a-.02,b)[0]; x=nrm(q-p); x=nrm(x-n*(x@n)); return M4(np.stack([x,np.cross(n,x),n],1)@rz(spin),p+n*h)
def ribw(g,cage,a,b0,b1,inset,wd,h,wt,mat='rubber',n=22):
    """a hoop like the kit's rib, but shared between two bones"""
    t=np.linspace(b0,b1,n); N=cage.nat(np.full(n,a),t); g.sweep(cage.at(np.full(n,a),t)-N*inset,[(-wd/2,-h/2),(wd/2,-h/2),(wd/2,h/2),(-wd/2,h/2)],N=N,mat=mat,w=[wt]*n)
def circ(r,n=8,a0=0.): return [(math.cos(a0+i*2*math.pi/n)*r,math.sin(a0+i*2*math.pi/n)*r) for i in range(n)]
def coil(g,a,b,R,r,turns,mat='steel',per=9,n=5,**k):
    """a real spring from a to b"""
    a=np.asarray(a,float); b=np.asarray(b,float); B=basis(b-a); per=dn(per,6); N=int(turns*per); L=np.linalg.norm(b-a); T=np.arange(N+1)/per*2*math.pi; q=np.arange(N+1)/N; e=np.clip(np.minimum(q,1-q)*turns,0,1); z=q
    g.sweep(a+B[:,2]*(z*L)[:,None]+B[:,0]*(np.cos(T)*R)[:,None]+B[:,1]*(np.sin(T)*R)[:,None],circ(r,dn(n,4)),mat=mat,up=b-a,**k)
IV,BONE,LEATH=(.80,.64,.46),(.74,.64,.48),(.16,.08,.038)
