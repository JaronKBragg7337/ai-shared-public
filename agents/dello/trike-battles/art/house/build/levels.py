# The three outsides: h1 scrap shack, h2 proper little cabin, h3 the proud one. Same floor plan. Each = four walls (inner and outer face) + a roof (with its own inside).
from house import *
IN=dict(f=('y',.20,-1),b=('y',3.20,1),l=('x',1.95,1),r=('x',-1.95,-1)); TH=.10; HW=2.35
class Wall:
    """one wall as a flat drawing: a = along it (metres, from x or y), h = up from the deck, e = out from the inner face"""
    def __init__(s,g,k,ops): s.g=g; s.k=k; s.ax,s.c,s.s=IN[k]; s.ops=ops; s.a0,s.a1=(-1.95,1.95) if s.ax=='y' else (.20,3.20); s.o=A(0,s.s,0) if s.ax=='y' else A(s.s,0,0); s.d=A(1,0,0) if s.ax=='y' else A(0,1,0); s.right=np.cross((0,0,1),s.o)@s.d   # +1 when the drawing's a runs to the right for somebody outside
    def p(s,a,h,e=0.): return (A(a,s.c,D+h) if s.ax=='y' else A(s.c,a,D+h))+s.o*e
    def face(s,a0,a1,h0,h1,e,out,mat,tint,rot=False,**k):
        """a flat piece looking out (out=1) or into the room (-1)"""
        fl=(s.right>0)==(out>0); q=[(a0,h0),(a1,h0),(a1,h1),(a0,h1)] if fl else [(a1,h0),(a0,h0),(a0,h1),(a1,h1)]; q=q[1:]+q[:1] if rot else q; s.g.quad([s.p(a,h,e) for a,h in q],mat,tint,**k)
    def slab(s,a0,a1,h0,h1,e0,e1,mat,tint=(1,1,1),skip='',c=0.,**k):
        """a box on the wall from e0 to e1. grain along its longest side. skip: i = the side to the wall, o = outside"""
        c_=s.p((a0+a1)/2,(h0+h1)/2,(e0+e1)/2); R=np.stack([s.d,np.cross((0,0,1),s.d),A(0,0,1)],1); t=float(np.sign(R[:,1]@s.o)); sk=skip.replace('i','-y' if t>0 else '+y').replace('o','+y' if t>0 else '-y'); s.g.box(M4(R,c_),abs(a1-a0),abs(e1-e0),abs(h1-h0),mat,c,sk,tint,**k)
    def strips(s,w,vert,lo,hi,a0=None,a1=None,jag=0.):
        """cuts the wall into boards about w wide that stop at the openings. gives (a0,a1,h0,h1)"""
        a0=s.a0 if a0 is None else a0; a1=s.a1 if a1 is None else a1; r=s.g.rng; ops=s.ops
        S0,S1=(a0,a1) if vert else (lo,hi); br=sorted({S0,S1}|{min(max(q,S0),S1) for o in ops for q in((o[0],o[1]) if vert else (o[2],o[3]))}); out=[]
        for x0,x1 in zip(br,br[1:]):
            if x1-x0<.004: continue
            n=max(1,round((x1-x0)/w)); e=[x0+(x1-x0)*i/n for i in range(n+1)]
            if jag and n>1: e=[e[0]]+[q+(r.random()-.5)*jag*w for q in e[1:-1]]+[e[-1]]
            for u0,u1 in zip(e,e[1:]):
                m=(u0+u1)/2; T0,T1=(lo,hi) if vert else (a0,a1); cut=sorted([(max(o[2],T0),min(o[3],T1)) if vert else (max(o[0],T0),min(o[1],T1)) for o in ops if ((o[0]<m<o[1] and o[2]<T1 and o[3]>T0) if vert else (o[2]<m<o[3] and o[0]<T1 and o[1]>T0))]); t=T0
                for c0,c1 in cut+[(T1,T1)]:
                    if c0-t>.01: out.append((u0,u1,t,c0) if vert else (t,c0,u0,u1))
                    t=max(t,c1)
        return out
    def cap(s,mat,tint):   # what you see of the wall's top when the roof is off
        a0,a1=(s.a0-TH-.0,s.a1+TH) if s.ax=='y' else (s.a0,s.a1); n=2
        for i in range(n): u0,u1=a0+(a1-a0)*i/n,a0+(a1-a0)*(i+1)/n; s.slab(u0,u1,HW-.001,HW+.03,-.005,TH+.01,mat,tint,'-z',den=.8)
    def reveal(s,o,mat,tint,sill=True,e0=0.,e1=TH):
        """the four insides of an opening"""
        a0,a1,h0,h1=o; g=s.g; f=lambda q: g.quad(q if s.right>0 else q[::-1],mat,tint,den=.8)
        f([s.p(a0,h0,e1),s.p(a0,h0,e0),s.p(a0,h1,e0),s.p(a0,h1,e1)]); f([s.p(a1,h0,e0),s.p(a1,h0,e1),s.p(a1,h1,e1),s.p(a1,h1,e0)]); f([s.p(a0,h1,e1),s.p(a0,h1,e0),s.p(a1,h1,e0),s.p(a1,h1,e1)])
        if h0>.05: f([s.p(a0,h0,e0),s.p(a0,h0,e1),s.p(a1,h0,e1),s.p(a1,h0,e0)])
    def frame(s,o,w,e0,e1,mat,tint,sill=.03,out=True,**k):
        a0,a1,h0,h1=o; sk='i' if out else 'o'; s.slab(a0-w,a0,h0 if h0<.05 else h0-.0,h1,e0,e1,mat,tint,sk,**k); s.slab(a1,a1+w,h0 if h0<.05 else h0,h1,e0,e1,mat,tint,sk,**k); s.slab(a0-w*1.25,a1+w*1.25,h1,h1+w,e0,e1+(.006 if out else -.006),mat,tint,sk,**k)
        if h0>.05: s.slab(a0-w*1.4,a1+w*1.4,h0-.045,h0,e0,e1+sill*(1 if out else -1),mat,tint,sk,**k)
    def curtain(s,o,mat,tint,open_=.36,both=True,rod=True,drop=0.,e=-.05,fit=False):
        """gathered cloth on a rod just inside, pulled to the sides and tied"""
        a0,a1,h0,h1=o; g=s.g; W=a1-a0; top=h1+.045; bot=h0+.012-drop; L=top-bot
        if rod: g.cyl(s.p(a0-.07,top,e),s.p(a1+.07,top,e),.009,6,'brass'); [g.ball(s.p(q,top,e),.017,6,'brass',k_=4) for q in((a0-.075,a1+.075) if not LO() else ())]
        for sd in((0,1) if both else (0,)):
            def f(u,v,sd=sd):
                tie=math.exp(-((v-.62)/.22)**2); w=W*open_*(1-.52*tie); x=(a0-.03+u*w) if sd==0 else (a1+.03-(1-u)*w); return s.p(x,top-.004-L*v,e-.012-.016*math.sin(u*math.pi*5+sd)*(1-.5*tie))
            g.sheet(f,8,5,mat,True,tint,den=.9,flip=(s.right>0),fit=fit)
            x=(a0-.03+W*open_*.24) if sd==0 else (a1+.03-W*open_*.24); zq=top-L*.62; g.cyl(s.p(x,zq-.012,e-.01),s.p(x,zq+.012,e-.01),W*open_*.27,8,'rope',tint=(.9,.7,.4),cap=(0,0)) if not LO() and False else 0
    def pict(s,a,h,w,hh,cell,e=0.,tint=(.45,.28,.17),mat='wood',tilt=0.):
        """a framed picture on the inner side"""
        g=s.g; sg=-1 if s.right>0 else 1; X=s.d*sg; Y=A(0,0,1); n=-s.o; c=s.p(a,h,e); R=np.stack([X,Y,n],1)@rz(tilt); m=M4(R,c)
        g.box(m@M4(None,(0,0,.010)),w+.05,hh+.05,.020,mat,.0,'-z',tint,den=1.1); q=[ap(m,(x*w/2,y*hh/2,.0215)) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))]; g.quad(q,cell,fit=True,den=1.4)
DOOR=(-.475,.475,0.,2.05)
WF=[DOOR,(.95,1.55,1.05,1.70),(-1.55,-.95,1.05,1.70)]; WB=[DOOR,(-1.55,-.90,1.12,1.70)]; WL=[(.95,1.75,.74,1.20),(.95,1.75,1.70,2.08)]; WR=[(.50,1.40,1.12,1.66)]
WALLS=dict(f=WF,b=WB,l=WL,r=WR)
def walls(N,lv): return {k:Wall(N('%s_wall_%s'%(lv,k),den=1.),k,WALLS[k]) for k in 'fblr'}
def corner(N,lv,mat,tint,t=.13,h=HW,lean=0.,**k):
    """posts on the four corners; they go with the front and back walls"""
    for w,y in(('f',.20-.005-t/2),('b',3.20+.005+t/2)):
        g=N('%s_wall_%s'%(lv,w))
        for s in(1,-1): x=1.955+t/2; g.beam((s*x,y,D),(s*x+lean*s*RND(g,0,1),y,D+h),t,t,mat,up=(0,1,0),tint=tint,skip='-z',den=.55,**k)
def climb(g,ztop,tint,mat='wood',yb=3.42):
    """the ladder up to the roof, on the back porch beside the door"""
    for x in(.80,1.16): g.beam((x,yb,D),(x,yb-.02,ztop),.035,.05,mat,tint=tint,up=(0,1,0),den=.6)
    n=int((ztop-D)/.31)
    for i in range(n): z=D+.28+i*.31; g.cyl((.80,yb,z),(1.16,yb,z),.017,6,mat,cap=(0,0),tint=tint,den=.5)
def stack(g,x,y,z0,z1,r=.085,mat='iron',cap=True,tint=(1,1,1),tilt=(0,0),den=.5):
    a=A(x,y,z0); b=A(x+tilt[0],y+tilt[1],z1); d=b-a; L=np.linalg.norm(d); g.lathe(a,d,[(0,r),(L,r)],dn(12,7),mat,cap=(0,0),tint=tint,den=den); g.lathe(b-nrm(d)*.03,d,[(0,r*1.08),(.03,r*1.08)],dn(12,7),mat,cap=(0,0),den=den)
    for q in np.arange(.35,L,.45): g.lathe(a+nrm(d)*q,d,[(0,r*1.06),(.008,r*1.1),(.03,r*1.1),(.038,r*1.06)],dn(12,7),'steel',cap=(0,0),den=.3)
    if cap: g.lathe(b+nrm(d)*.09,d,[(0,r*1.95),(.012,r*1.98),(.10,r*.35),(.115,0)],dn(12,7),mat,cap=(1,0),tint=tint,den=den); [g.cyl(b+basis(d)[:,:2]@A(math.cos(q),math.sin(q))*r-nrm(d)*.05,b+basis(d)[:,:2]@A(math.cos(q),math.sin(q))*r*1.3+nrm(d)*.10,.007,4,'steel',cap=(0,0)) for q in(.5,2.6,4.7)]
def railbox(g,x,y0,y1,z,h=.62,mat='wood',tint=RAW,rail='wood',rt=RAW,ropes=True,gap=None):
    """a low rail round a roof platform, open where the ladder comes up (the back)"""
    P=[(-x,y1),(-x,y0),(x,y0),(x,y1)]; Q=[(-x,y1),(-x,(y0+y1)/2),(-x,y0),(0,y0),(x,y0),(x,(y0+y1)/2),(x,y1)]
    for a in Q: g.box((*a,z+h/2),.05,.05,h,mat,0.,'-z',tint,den=.6)
    for a,b in zip(P,P[1:]):
        if ropes: g.rope([(*a,z+h-.03),(*b,z+h-.03)],.016,5,sag=.05); g.rope([(*a,z+h*.5),(*b,z+h*.5)],.013,5,sag=.05)
        else: g.hose([(*a,z+h),(*b,z+h)],.020,7,rail,1); g.hose([(*a,z+h*.52),(*b,z+h*.52)],.010,5,rail,1)
def roofside(g,x0,z0,x1,z1,y0,y1,mat,tint,n=1,up=True,den=.42,m=1):
    """one slope as flat sheets from (x0,z0) at the ridge to (x1,z1) at the eave, split in n along the house and m down the slope"""
    for i in range(n):
        for j in range(m):
            a,b=y0+(y1-y0)*i/n,y0+(y1-y0)*(i+1)/n; q0,q1=j/m,(j+1)/m; P=lambda q,y:(x0+(x1-x0)*q,y,z0+(z1-z0)*q); q=[P(q1,b),P(q1,a),P(q0,a),P(q0,b)] if (x1>x0) else [P(q1,a),P(q1,b),P(q0,b),P(q0,a)]; q=[q[1],q[0],q[3],q[2]] if up else q; g.quad(q,mat,tint,den=den)
# =====================================================================================================================
SCRAP=[('wood',(.95,.90,.84)),('wood',(.70,.66,.62)),('wood',(1.,.84,.64)),('wood',(.80,.78,.78)),('pwood',(.16,.40,.40)),('pwood',(.60,.16,.08)),('pwood',(.80,.52,.14)),('pwood',(.62,.66,.58)),('wood',(.60,.50,.42)),('pwood',(.22,.30,.42))]
def h1(N):
    W=walls(N,'h1'); corner(N,'h1','wood',(.62,.52,.44),.14,HW+.02,.05)
    for k,w in W.items():
        g=w.g; r=g.rng; O=w.ops; pick=lambda p=(6,5,6,4,3,2,1,2,4,1): SCRAP[r.choices(range(10),p)[0]]
        # outside: upright boards of every kind, none the same length or thickness
        for a0,a1,h0,h1_ in w.strips(.165,True,0.,HW,w.a0-.02,w.a1+.02,.5):
            m,t=pick(); e=TH-.012+r.random()*.022; lo=h0-(r.random()*.05 if h0<.01 else 0); w.slab(a0+.003,a1-.003,max(lo,-.05),h1_-(0 if h1_<HW-.01 else r.random()*.04),TH-.045,e,m,jit(g,t,.16),'i-z+z',den=.36)
        # inside: boards laid flat, one here and there painted, newspaper and cloth where the wind came in
        for a0,a1,h0,h1_ in w.strips(.19,False,0.,HW,jag=.3):
            L=a1-a0; cuts=[a0]+([a0+L*r.uniform(.35,.65)] if L>1.5 else [])+[a1]; t=r.choice([(.95,.80,.64),(.86,.70,.54),(1.,.86,.70),(.80,.68,.56)])
            for u0,u1 in zip(cuts,cuts[1:]): m,t2=('pwood',(.42,.56,.50)) if r.random()<.13 else ('pwood',(.80,.62,.36)) if r.random()<.08 else ('wood',t); w.face(u0,u1,h0,h1_,0.,-1,m,jit(g,t2,.13))
        w.cap('wood',(.74,.62,.50))
        for o in O:
            w.reveal(o,'wood',(.72,.58,.44)); 
            m,t=r.choice([('wood',(.80,.70,.60)),('pwood',(.72,.66,.52)),('pwood',(.18,.38,.38))]); w.frame(o,.085,TH-.01,TH+.035,m,t,.05,den=.7); w.frame(o,.06,0.,-.018,'wood',(.78,.56,.38),.05,out=False,den=.8)
            if o[2]>.05:   # one bent bar in the window, cloth inside
                a0,a1,h0_,h1_=o; g.cyl(w.p((a0+a1)/2+.02,h0_,TH*.6),w.p((a0+a1)/2-.02,h1_,TH*.6),.011,6,'iron',cap=(0,0)); g.cyl(w.p(a0,(h0_+h1_)/2+.02,TH*.6),w.p(a1,(h0_+h1_)/2-.01,TH*.6),.010,6,'iron',cap=(0,0)) if h1_-h0_>.45 else 0
                w.curtain(o,'print' if k in 'fb' else 'cloth',(1.,.92,.78) if k in 'fb' else (.80,.36,.18),.40)
    f,b,l,r_=W['f'],W['b'],W['l'],W['r']
    # tin sheets nailed over the worst places, a flat painted plate, a sewn canvas patch
    def tinp(w,a0,a1,h0,h1_,t=(1,1,1),e=TH+.018,m='tin',tilt=0.,den=.8):
        c=w.p((a0+a1)/2,(h0+h1_)/2,e); sg=1 if w.right>0 else -1; R=np.stack([w.d*sg,A(0,0,1),w.o],1)@rz(tilt); w.g.box(M4(R,c),a1-a0,h1_-h0,.012,m,0.,'-z',t,grain=0,den=den); return M4(R,c)
    tinp(l,1.90,3.10,.02,1.05,tilt=-1.5); tinp(l,2.25,3.12,1.02,2.02,(.92,.88,.84),TH+.032,tilt=2.); tinp(l,.24,.86,.30,1.28,(1,.92,.86),tilt=1.2); tinp(r_,2.0,3.12,.55,1.72,tilt=1.3); tinp(r_,1.55,2.25,.04,.92,(.9,.86,.84),TH+.03,tilt=-2.4)
    for w,a0,a1,h0,h1_,t in((r_,.26,1.08,.12,.86,(.84,.50,.12)),(f,1.02,1.86,.10,.82,(.18,.42,.42)),(b,-1.88,-1.02,.16,.88,(.66,.18,.09))): m=tinp(w,a0,a1,h0,h1_,t,TH+.02,'ptin',RND(w.g,-3,3)); w.g.nuts([ap(m,(x*(a1-a0-.08)/2,y*(h1_-h0-.08)/2,.006)) for x in(-1,1) for y in(-1,1)],w.o,.022,.012,'iron')
    m=tinp(b,1.22,1.88,1.10,1.72,(.90,.84,.68),TH+.022,'cloth',4.); [w_.g.rope([ap(m,(x0,y0,.012)),ap(m,(x1,y1,.012))],.007,4,seg=1) for w_ in(b,) for x0,y0,x1,y1 in((-.31,-.29,.31,-.29),(.31,-.29,.31,.29),(.31,.29,-.31,.29),(-.31,.29,-.31,-.29))]
    # crooked braces across two walls
    l.g.beam(l.p(.26,.06,TH+.045),l.p(.92,1.95,TH+.05),.10,.028,'wood',up=l.o,tint=(.70,.60,.52),den=.6); r_.g.beam(r_.p(3.12,.10,TH+.045),r_.p(1.62,2.12,TH+.05),.11,.028,'wood',up=r_.o,tint=(.86,.74,.60),den=.6)
    # front way in: a curtain pushed aside. back way in: a half door standing open against the wall outside
    g=f.g; g.cyl(f.p(-.72,2.10,-.05),f.p(.55,2.10,-.05),.012,6,'iron'); g.sheet(lambda u,v: f.p(-.70+(.26-.10*math.exp(-((v-.55)/.2)**2))*u,2.10-1.92*v,-.055-.025*math.sin(u*14+.4)),8,6,'cloth',True,(.70,.24,.13),den=.9,flip=True)
    halfdoor(b,(.18,.42,.42),(.62,.50,.40))
    # small things: a horseshoe-shaped bit of pipe over the door, bottles hung to chime, an oil lamp by each door
    g.hose([f.p(-.10,2.16,TH+.05),f.p(-.12,2.26,TH+.05),f.p(0,2.33,TH+.05),f.p(.12,2.26,TH+.05),f.p(.10,2.16,TH+.05)],.016,6,'iron',3); lantern(g,f.p(.70,1.98,TH+.13),.9,arm=f.p(.70,1.98,TH)); lantern(b.g,b.p(-.70,1.98,TH+.13),.9,arm=b.p(-.70,1.98,TH))
    pics(W,'h1'); climb(b.g,8.28,(.80,.68,.56))
    # ---- roof: tin sheets, a tarp, old tyres to hold it all down ----
    g=N('h1_roof',den=.60); r=g.rng; ZR,ZE,XE=8.12,7.66,2.42; y0,y1=-.22,3.66; X0=-.10     # the ridge sits a little off the middle
    zat=lambda x: ZR-(ZR-ZE)*abs(x-X0)/(XE-X0*(1 if x>X0 else -1))
    for s in(1,-1):
        xe=s*XE; sl=nrm(A(xe-X0,0,ZE-ZR)); nn=nrm(np.cross((0,1,0),sl)*s); nn=nn if nn[2]>0 else -nn; L=np.linalg.norm(A(xe-X0,0,ZE-ZR)); y=y0; i=0
        while y<y1-.05:
            w=min(r.uniform(.72,.92),y1-y+.02)
            for q0,q1,lift in((.44,1.02,.0),(-.01,.50,.016)):
                a=r.uniform(-1.6,1.6); L0,L1=L*q0,L*q1+r.uniform(-.05,.05); c=A(X0,y+w/2,ZR)+sl*(L0+L1)/2+nn*(.03+lift+.007*(i%2)); R=np.stack([A(0,1,0)*s,-sl,nn],1)@rz(a); g.box(M4(R,c),w+.05,L1-L0,.010,'tin',0.,'',r.choice([(1,1,1),(.95,.86,.80),(.88,.90,.92),(1.,.80,.68)]),grain=0,den=.7)
            y+=w; i+=1
        for y in(.02,.85,1.70,2.55,3.40): a=A(X0,y,ZR-.05); b_=A(xe*.985,y,ZE-.05); g.beam(a,b_,.06,.09,'wood',up=(0,0,1),tint=(.72,.58,.46),skip='-z',den=.8)
        g.beam((s*2.02,y0+.04,D+HW+.05),(s*2.02,y1-.04,D+HW+.05),.10,.09,'wood',up=(0,0,1),tint=(.70,.58,.48),skip='-z')
        roofside(g,X0,ZR-.02,xe*.99,ZE-.02,y0+.04,y1-.04,'woodg',(.80,.64,.50),2,False,.7,2)
    g.beam((X0,y0,ZR-.06),(X0,y1,ZR-.06),.08,.13,'wood',tint=(.7,.55,.44),skip='-z+z'); g.sweep([(X0,y,ZR+.045+.01*math.sin(y*5)) for y in np.linspace(y0-.04,y1+.04,5)],[(-.17,-.055),(0,.012),(.17,-.055),(.17,-.045),(0,.024),(-.17,-.045)],mat='steel',tint=(.85,.70,.60),N=[(0,0,1)]*5)
    # gables in odd boards
    for y,s in((.12,-1),(3.28,1)):
        x=-2.0
        while x<1.98:
            w=min(r.uniform(.13,.21),2.0-x); m,t=SCRAP[r.choices(range(10),(6,5,6,4,3,2,1,2,4,1))[0]]; za,zb=zat(x)-.06,zat(x+w)-.06; e=y+s*r.uniform(0,.02); v=[(x,e,D+HW-.02),(x+w,e,D+HW-.02),(x+w,e,max(zb,D+HW)),(x,e,max(za,D+HW))]
            g.add(v,[(0,1,2,3)] if s<0 else [(3,2,1,0)],m,[[(0,0),(0,w),(zb-D-HW+.02,w),(za-D-HW+.02,0)] if s<0 else [(za-D-HW+.02,0),(zb-D-HW+.02,w),(0,w),(0,0)]],[0],tint=jit(g,t,.15),den=.36); vi=[(a,y-s*.05,c) for a,b_,c in v]; g.add(vi,[(3,2,1,0)] if s<0 else [(0,1,2,3)],'wood',[[(.4,0),(.4,w),(0,w),(0,0)] if s<0 else [(0,0),(0,w),(.4,w),(.4,0)]],[0],tint=(.8,.62,.48),den=.7); x+=w
    # tarp over the left front, tied down
    def tarp(u,v): y=-.30+1.75*u; x=.10+2.42*v; return (x,y+.03*math.sin(v*9),zat(min(x,2.42))+.105+.016*math.sin(u*11+v*4)+.012*math.sin(v*15)-max(0,x-2.42)*.9-(.05*math.sin(u*9)*max(0,v-.8)))
    g.sheet(tarp,9,8,'cloth',True,(.26,.40,.44),den=.6,flip=True)
    for u in(.02,.35,.68,.98): p=A(*tarp(u,.99)); g.rope([p,p+A(-.10,.0,-.32),A(2.13,p[1],D+HW-.42)],.008,4,seg=1)
    for x,y,a in((1.45,1.05,0),(-1.35,.55,8),(-1.45,2.55,0),(1.30,2.10,-6)): tyre(g,(x,y,zat(x)+.115),nrm(A((ZR-ZE)/XE*(1 if x>0 else -1),0,1)))
    g.beam((-.55,1.55,zat(-1.)+.12),(-2.0,1.45,zat(-2.)+.09),.16,.035,'wood',up=(0,0,1),tint=(.75,.65,.55)); g.box(M4(ry(-11)@rz(12),(-1.75,1.47,zat(-1.75)+.16)),.20,.11,.09,'brick',tint=(1,.8,.7))
    x,y,z=plan.LEV['h1']['pipe']; stack(g,x,y,D+HW-.1,z,.082,'iron',True,(1,.85,.75),(.05,.03)); g.lathe((x+.03,y+.01,zat(x)+.0),(0,0,1),[(0,.20),(.02,.17),(.10,.10)],10,'steel',cap=(0,0),tint=(.8,.6,.5)); [g.hose([(x+.04,y+.02,z-.25),(x+dx,y+dy,zat(x+dx)+.03)],.005,4,'iron',1) for dx,dy in((-.75,-.2),(.45,-.45),(.2,.62))]
    # the lookout: a pallet on posts, with rope round it
    gx,gy,gz=plan.LEV['h1']['gun']; platform(g,gx,gy-.62,gy+1.12,gz,.72,'wood',(.86,.74,.62),lambda x:zat(x),.3); railbox(g,.70,gy-.60,gy+1.10,gz,.58,'wood',(.74,.62,.52))
def tyre(g,c,d,R=.30,r=.105,tint=(1,1,1)): n=dn(16,9); P=[(math.cos(a)*r,math.sin(a)*r) for a in np.linspace(-math.pi,math.pi,dn(8,6)+1)[:-1]]; g.lathe(c,d,[(z*.95,R+x*.9) for x,z in P]+[(P[0][1]*.95,R+P[0][0]*.9)],n,'black',cap=(0,0),tint=(1.6*.6,.95,.9),den=.5)
def platform(g,x,y0,y1,z,hw,mat,tint,zf,var=.25,legs=True):
    n=max(6,round((y1-y0)/.15)); w=(y1-y0)/n
    for i in range(n): g.board((x-hw,y0+w*(i+.5),z-.02),(x+hw,y0+w*(i+.5),z-.02),w-.008,.04,(0,0,1),mat,tint,var,den=.8)
    for s in(1,-1):
        g.beam((x+s*(hw-.08),y0,z-.085),(x+s*(hw-.08),y1,z-.085),.07,.09,mat,tint=tint,skip='+z')
        for y in(y0+.10,(y0+y1)/2,y1-.10): g.beam((x+s*(hw-.08),y,z-.12),(x+s*(hw-.08),y,zf(x+s*(hw-.08))-.05),.07,.07,mat,up=(0,1,0),tint=tint,skip='-z+z') if legs else 0
def halfdoor(b,c1,c2,brass='iron',mat='pwood'):
    """back door: a half door swung right open, flat against the outside of the wall"""
    g=b.g; x0,x1=-.52,-1.40; y=TH+.075; n=6; w=(x1-x0)/n
    for i in range(n): u0,u1=x0+w*i,x0+w*(i+1); b.slab(min(u0,u1)+.002,max(u0,u1)-.002,.05,1.00,y-.018,y+.012,mat,jit(g,c1,.12),'',den=.36)
    for h in(.16,.80): b.slab(x1+.03,x0-.03,h,h+.10,y+.012,y+.034,'wood',c2,'i',den=.36)
    g.beam(b.p(x0-.06,.27,y+.022),b.p(x1+.06,.79,y+.022),.09,.020,'wood',up=b.o,tint=c2,den=.36); [b.slab(x0-.30,x0+.045,h+.03,h+.07,y+.034,y+.044,brass,(1,1,1),'i') for h in(.16,.80)]
    for h in(.20,.84): g.cyl(b.p(x0+.05,h-.05,TH+.05),b.p(x0+.05,h+.05,TH+.05),.017,6,brass)
def pics(W,lv):
    f,b,l,r=W['f'],W['b'],W['l'],W['r']; fr={'h1':((.60,.44,.32),'wood'),'h2':((.92,.88,.78),'pwood'),'h3':((.95,.95,.95),'brass')}[lv]; t,m=fr
    b.pict(.79,1.98,.36,.225,'sampler',tint=t,mat=m,tilt=2 if lv=='h1' else 0); r.pict(2.02,1.62,.20,.25,'pic0',tint=t,mat=m,tilt=-3 if lv=='h1' else 0); r.pict(2.36,1.74,.17,.215,'pic1',tint=t,mat=m,tilt=2 if lv=='h1' else 0); r.pict(2.34,1.40,.15,.19,'pic4',tint=t,mat=m); r.pict(2.76,1.62,.44,.275,'map',tint=t,mat=m,tilt=1 if lv=='h1' else 0); f.pict(-.74,1.46,.17,.215,'pic5',tint=t,mat=m,tilt=-2 if lv=='h1' else 0); f.pict(.74,1.58,.16,.20,'pic2',tint=t,mat=m); b.pict(-.70,1.40,.17,.215,'pic3',tint=t,mat=m)
    # coat hooks by the front door with a hat, a scarf and a satchel
    q=-1.0
    g=b.g; b.slab(-.94,-.62,1.72,1.79,0.,-.02,'wood',(.75,.52,.36),'o',den=1.); [g.hose([b.p(x,1.75,-.02),b.p(x,1.735,-.075),b.p(x,1.77,-.085)],.007,5,'brass',1) for x in(-.88,-.70)]
    c=b.p(-.70,1.70,-.08); g.lathe(c,(0,-.95,.45),[(-.02,.150),(.0,.152),(.012,.095),(.08,.082),(.10,.05),(.102,0)],dn(14,8),'cloth',cap=(0,0),tint=(.62,.40,.22)); g.sheet(lambda u,v: b.p(-.95+.13*u,1.76-.62*v,-.085-.012*math.sin(u*9+v*3)),4,6,'stripe',True,(1,1,1),den=.9,flip=(b.right>0))
# =====================================================================================================================
def h2(N):
    SEA=(.30,.52,.50); TRIM=(.98,.92,.78); BR=(.52,.13,.075); W=walls(N,'h2'); corner(N,'h2','pwood',TRIM,.115,HW)
    for k,w in W.items():
        g=w.g; r=g.rng
        for a0,a1,h0,h1_ in w.strips(.158,False,.10,HW):   # clapboards: each leans out over the one below
            L=a1-a0; cuts=[a0]+([a0+L*r.uniform(.3,.7)] if L>1.9 and r.random()<.7 else [])+[a1]; c=jit(g,SEA,.10)
            for u0,u1 in zip(cuts,cuts[1:]):
                fl=w.right>0; P=[w.p(u0,h0,TH+.022),w.p(u1,h0,TH+.022),w.p(u1,h1_+.008,TH+.002),w.p(u0,h1_+.008,TH+.002)]; g.quad(P if fl else [P[1],P[0],P[3],P[2]],'pwood',c,den=.36); q=[w.p(u0,h0,TH-.0),w.p(u1,h0,TH-.0),P[1],P[0]]; g.quad(q if fl else [q[1],q[0],q[3],q[2]],'pwood',tuple(x*.7 for x in c),den=.3)
        for a0,a1,h0,h1_ in w.strips(9.,False,-.03,.10): w.slab(a0,a1,h0,h1_,TH-.01,TH+.034,'pwood',TRIM,'i-z',den=.36)
        # inside: cream boards above a rail, honey-colored boards below
        for a0,a1,h0,h1_ in w.strips(.155,True,0.,.86): w.face(a0,a1,h0,h1_,0.,-1,'wood',jit(g,(1.,.78,.54),.08),rot=True)
        for a0,a1,h0,h1_ in w.strips(.187,False,.86,HW): w.face(a0,a1,h0,h1_,0.,-1,'pwood',jit(g,(.96,.86,.66),.05))
        for a0,a1,h0,h1_ in w.strips(9.,False,.84,.90): w.slab(a0,a1,h0,h1_,0.,-.022,'pwood',(.22,.42,.40),'o')
        w.cap('pwood',TRIM)
        for o in w.ops:
            w.reveal(o,'pwood',TRIM); w.frame(o,.085,TH,TH+.035,'pwood',TRIM,.045,den=.7); w.frame(o,.060,0.,-.020,'pwood',(.22,.42,.40),.05,out=False,den=.8)
            if o[2]>.05:
                a0,a1,h0_,h1_=o; w.slab((a0+a1)/2-.014,(a0+a1)/2+.014,h0_,h1_,TH*.45,TH*.75,'pwood',TRIM,'-z+z'); 
                if h1_-h0_>.45: w.slab(a0,a1,(h0_+h1_)/2-.012,(h0_+h1_)/2+.012,TH*.48,TH*.72,'pwood',TRIM,'-x+x')
                w.curtain(o,'print',(1,1,1),.36)
                if k!='l' or h0_<1.: windowbox(w,o,BR)
                shutters(w,o,BR,(.62,.19,.11))
    f,b,l,r_=W['f'],W['b'],W['l'],W['r']; g=f.g
    g.cyl(f.p(-.72,2.10,-.05),f.p(.55,2.10,-.05),.012,6,'brass'); g.sheet(lambda u,v: f.p(-.70+(.25-.10*math.exp(-((v-.55)/.2)**2))*u,2.10-1.95*v,-.055-.025*math.sin(u*14+.4)),8,6,'print',True,(1.,.92,.8),den=.9,flip=True)
    halfdoor(b,BR,(.95,.90,.76),'brass'); lantern(f.g,f.p(.72,1.98,TH+.14),1.,arm=f.p(.72,1.98,TH+.02)); lantern(b.g,b.p(-.72,1.98,TH+.14),1.,arm=b.p(-.72,1.98,TH+.02)); pics(W,'h2'); climb(b.g,8.74,TRIM,'pwood')
    # ---- roof ----
    g=N('h2_roof',den=.60); r=g.rng; ZR,ZE,XE=8.56,7.62,2.40; y0,y1=-.16,3.60; zat=lambda x: ZR-(ZR-ZE)*abs(x)/XE
    for s in(1,-1):
        sl=nrm(A(s*XE,0,ZE-ZR)); nn=nrm(np.cross((0,1,0),sl)*s); nn=nn if nn[2]>0 else -nn; n=8
        for i in range(n): c=jit(g,BR,.12); a,e=y0+(y1-y0)*i/n,y0+(y1-y0)*(i+1)/n; roofside(g,0,ZR+.03,s*(XE+.05),ZE+.01,a,e,'ptin',c,1,True,.62)
        for i in range(n+1): y=y0+(y1-y0)*i/n; g.beam(A(0,y,ZR+.045),A(s*(XE+.05),y,ZE+.025),.022,.042,'ptin',up=nn,tint=(BR[0]*1.15,BR[1]*1.1,BR[2]),skip='-y',den=.3)
        roofside(g,0,ZR-.03,s*XE,ZE-.03,y0+.03,y1-.03,'pwood',(.92,.84,.66),6,False,.62,1)
        for y in(.25,1.0,1.75,2.5,3.22): g.beam((0,y,ZR-.09),(s*XE*.98,y,ZE-.075),.055,.10,'wood',up=(0,0,1),tint=(1.,.76,.52),den=.7)
        g.beam((s*(XE+.03),y0-.02,ZE-.03),(s*(XE+.03),y1+.02,ZE-.03),.028,.13,'pwood',up=(0,0,1),tint=TRIM,den=.6); g.beam((s*2.0,y0+.3,D+HW+.05),(s*2.0,y1-.3,D+HW+.05),.09,.10,'pwood',up=(0,0,1),tint=TRIM,skip='-z')
        g.sweep([(s*(XE+.09),y,ZE-.02-.012*i) for i,y in enumerate((y0-.03,(y0+y1)/2,y1+.03))],[(-.055,.03),(-.045,-.03),(0,-.05),(.045,-.03),(.055,.03),(.045,.03),(.036,-.022),(0,-.038),(-.036,-.022),(-.045,.03)],N=[(0,0,1)]*3,mat='steel',tint=(.9,.9,.9))
        for y,o in((y0,-1),(y1,1)): g.beam((0,y+o*.012,ZR-.055),(s*(XE+.05),y+o*.012,ZE-.055),.030,.17,'pwood',up=(0,0,1),tint=TRIM,den=.7)
    g.lathe((0,y0-.03,ZR+.035),(0,1,0),[(0,.05),(.01,.075),(y1-y0+.05,.075),(y1-y0+.06,.05)],8,'ptin',tint=(BR[0]*1.1,BR[1],BR[2]))
    for y,s in((.12,-1),(3.28,1)):   # gables: upright boards with a heart cut in the middle one
        n=24; x=-2.0; w=4.0/n
        for i in range(n):
            a,c_=x+w*i,x+w*(i+1); za,zb=zat(a)-.05,zat(c_)-.05; t=jit(g,TRIM,.05)
            for e,o_,tt in((y,s,t),(y-s*.05,-s,(.95,.85,.66))): v=[(a,e,D+HW),(c_,e,D+HW),(c_,e,zb),(a,e,za)]; u=[(0,0),(0,w),(zb-D-HW,w),(za-D-HW,0)]; g.add(v,[(0,1,2,3)] if o_<0 else [(3,2,1,0)],'pwood',[u if o_<0 else u[::-1]],[0],tint=tt,den=.36)
        P=[(.0,-.13),(.05,-.09),(.12,-.01),(.13,.05),(.10,.095),(.05,.10),(0,.06),(-.05,.10),(-.10,.095),(-.13,.05),(-.12,-.01),(-.05,-.09)]; g.plate(M4(np.stack([A(1,0,0)*(-s),A(0,0,1),A(0,s,0)],1),(0,y+s*.004,8.03)),[(p*1.2,q*1.2) for p,q in P],.012,'ptin',tint=BR,skip='b',den=.8)
    awning(g,(1,1,1)); bulbs(g,[(-2.35,-.2,7.60),(0,-.22,7.60),(2.35,-.2,7.60)],16); bulbs(g,[(2.52,-.1,7.52),(2.52,1.7,7.54),(2.52,3.6,7.52)],14); bulbs(g,[(-2.52,-.1,7.52),(-2.52,1.7,7.54),(-2.52,3.6,7.52)],14); bulbs(g,[(-2.35,3.64,7.60),(0,3.66,7.60),(2.35,3.64,7.60)],14)
    x,y,z=plan.LEV['h2']['pipe']; stack(g,x,y,D+HW-.1,z,.092,'iron'); g.lathe((x,y,zat(x)-.02),(0,0,1),[(0,.22),(.05,.19),(.16,.115),(.18,.10)],12,'steel',cap=(0,0))
    gx,gy,gz=plan.LEV['h2']['gun']; platform(g,gx,gy-.62,gy+1.12,gz,.72,'wood',(1.,.80,.60),zat,.14); railbox(g,.70,gy-.60,gy+1.10,gz,.62,'pwood',TRIM,'brass',ropes=False)
def windowbox(w,o,c,flowers=True):
    a0,a1,h0,_=o; g=w.g; w.slab(a0-.02,a1+.02,h0-.22,h0-.06,TH+.03,TH+.20,'pwood',c,'i+z',den=.7); q=[w.p(a0,h0-.08,TH+.03),w.p(a1,h0-.08,TH+.03),w.p(a1,h0-.08,TH+.19),w.p(a0,h0-.08,TH+.19)]; g.quad(q if w.right<0 else q[::-1],'soil',den=.3)
    n=int((a1-a0)/.10)
    for i in range(n if not LO() else n//2):
        a=a0+.04+(a1-a0-.08)*i/max(1,n-1 if not LO() else n//2-1); leafy(g,w.p(a,h0-.08,TH+.11),.16,4,.085,spread=.06); 
        p=w.p(a+RND(g,-.02,.02),h0+RND(g,.02,.09),TH+.11+RND(g,-.03,.05)); g.ball(p,.024,6,'enam',tint=g.rng.choice([(.90,.16,.08),(.96,.66,.12),(.96,.90,.84)]),k_=4,den=.3)
def shutters(w,o,t,t2,hinge='iron',width=.235):
    """a pair of board shutters, open against the wall, with two battens and hinges"""
    a0,a1,h0,h1=o; g=w.g; e=TH+.006
    for x0,x1 in((a0-.10-width,a0-.10),(a1+.10,a1+.10+width)):
        if x0<w.a0-.10 or x1>w.a1+.10: continue
        for i in range(2): w.slab(x0+width*i/2+.002,x0+width*(i+1)/2-.002,h0-.02,h1+.02,e,e+.024,'pwood',jit(g,t,.10),'i',den=.5)
        for h in(h0+.06,h1-.13): w.slab(x0+.015,x1-.015,h,h+.07,e+.024,e+.040,'pwood',t2,'i',den=.5)
        xh=x1 if x1<a0 else x0
        for h in((h0+.095,h1-.095) if not LO() else ()): w.slab(min(xh,xh+(.12 if x0>a1 else -.12)),max(xh,xh+(.12 if x0>a1 else -.12)),h-.014,h+.014,e+.040,e+.047,hinge,(1,1,1),'i',den=.4)
def bulbs(g,P,n,sag=.10):
    P=[A(*p) for p in P]; L=[]
    for a,b in zip(P,P[1:]):
        m=max(3,n//(len(P)-1)) if not LO() else max(3,n//(len(P)-1)//2)
        for i in range(m): t=(i+.5)/m; q=a+(b-a)*t-A(0,0,sag*4*t*(1-t)); L.append(q)
        g.hose([a+(b-a)*t-A(0,0,sag*4*t*(1-t)) for t in np.linspace(0,1,dn(7,4))],.006,4,'black',1,den=.2)
    for q in L:
        if LO(): g.lathe(q-A(0,0,.10),(0,0,1),[(0,0),(.045,.034),(.09,0)],4,'glow',cap=(0,0),den=.5)
        else: g.cyl(q-A(0,0,.035),q,.012,4,'black',den=.2,cap=(0,0)); g.ball(q-A(0,0,.062),.031,6,'glow',k_=4,den=.5)
def awning(g,tint,z0=7.42,z1=7.10,yb=.10,yf=-1.02,hw=1.75,mat='stripe',poles='wood',pt=(.95,.88,.72)):
    """striped cloth over the driver on two poles, with a scalloped edge"""
    n=8
    for i in range(3): x0,x1=-hw+2*hw*i/3,-hw+2*hw*(i+1)/3; g.sheet(lambda u,v,x0=x0,x1=x1:(x0+(x1-x0)*u,yb+(yf-yb)*v,z0+(z1-z0)*v-.07*math.sin(math.pi*v)*(.6+.4*math.sin(math.pi*(x0+(x1-x0)*u+hw)/2/hw))),5,5,mat,True,tint,den=.8,flip=True); g.sheet(lambda u,v,x0=x0,x1=x1:(x0+(x1-x0)*u,yf-.012-.01*math.sin(u*20),z1-(.13+.05*abs(math.sin(u*math.pi*4)))*v),12,1,mat,True,tint,den=.7)
    g.cyl((-hw-.03,yf,z1),(hw+.03,yf,z1),.018,7,poles,tint=pt); g.cyl((-hw-.03,yb,z0+.0),(hw+.03,yb,z0+.0),.018,7,poles,tint=pt)
    for s in(1,-1): g.cyl((s*hw,yf,z1),(s*1.22,-.875,D+.95),.020,7,poles,tint=pt); g.cyl((s*hw,yf,z1),(s*hw,yb,z0),.014,6,poles,tint=pt)
# =====================================================================================================================
def h3(N):
    DEEP=(.030,.105,.115); PLUM=(.42,.30,.36); TRIM=(1.,.90,.70); OXB=(.36,.055,.045); BRS=(1,1,1); W=walls(N,'h3'); corner(N,'h3','pwood',(.045,.14,.15),.13,HW,c=.012)
    for k,w in W.items():
        g=w.g; r=g.rng
        for a0,a1,h0,h1_ in w.strips(.20,True,.16,HW-.10): w.face(a0,a1,h0,h1_,TH+.004,1,'pwood',jit(g,DEEP,.10),rot=True,den=.36)
        for a0,a1,h0,h1_ in (w.strips(.20,True,.16,HW-.10,w.a0+.10,w.a1-.10) if not LO() else []): w.slab(a1-.016,a1+.016,h0,h1_,TH+.004,TH+.026,'pwood',jit(g,(.045,.15,.16),.1),'i-z+z',den=.4)
        for lo,hi,m,t,e in((-.03,.16,'pwood',OXB,.040),(.155,.178,'brass',BRS,.050),(HW-.12,HW,'pwood',OXB,.034),(HW-.135,HW-.115,'brass',BRS,.045)):
            for a0,a1,h0,h1_ in w.strips(9.,False,lo,hi): w.slab(a0,a1,h0,h1_,TH,TH+e,m,t,'i',den=.55)
        for a0,a1,h0,h1_ in w.strips(.24,True,0.,.92): w.face(a0,a1,h0,h1_,0.,-1,'wood',jit(g,(.72,.36,.21),.10),rot=True)
        for a0,a1,h0,h1_ in w.strips(9.,False,.92,HW): 
            n=max(1,round((a1-a0)/.85)); [w.face(a0+(a1-a0)*i/n,a0+(a1-a0)*(i+1)/n,h0,h1_,0.,-1,'print',(.92,.80,.56),fit=False) for i in range(n)]
        for lo,hi,m,t in((.90,.965,'wood',(.62,.30,.17)),(.965,.978,'brass',BRS),(.0,.11,'wood',(.52,.26,.15)),(HW-.07,HW,'wood',(.62,.30,.17))):
            for a0,a1,h0,h1_ in w.strips(9.,False,lo,hi): w.slab(a0,a1,h0,h1_,0.,-.026,m,t,'o')
        w.cap('wood',(.62,.32,.19))
        for o in w.ops:
            w.reveal(o,'wood',(.66,.34,.20)); w.frame(o,.080,TH,TH+.045,'pwood',OXB,.05,den=.7); w.frame((o[0]+.0,o[1]-.0,o[2],o[3]),.018,TH+.045,TH+.054,'brass',BRS,.0,den=.4) if not LO() else 0; w.frame(o,.065,0.,-.024,'wood',(.62,.30,.17),.05,out=False,den=.8)
            if o[2]>.05:
                a0,a1,h0_,h1_=o; m=(a0+a1)/2; hm=(h0_+h1_)/2; g.cyl(w.p(m,h0_,TH*.6),w.p(m,h1_,TH*.6),.010,6,'brass',cap=(0,0)); g.cyl(w.p(a0,hm,TH*.6),w.p(a1,hm,TH*.6),.010,6,'brass',cap=(0,0)); g.lathe(w.p(m,hm,TH*.6-.008),w.o,[(0,.05),(.016,.05)],12,'brass',cap=(1,1)); w.curtain(o,'cloth',(.50,.075,.055),.34)
                shutters(w,o,(.055,.19,.20),(.36,.055,.045),'brass')
                if k!='l' or h0_<1.: windowbox(w,o,(.045,.15,.16)); w.slab(a0-.03,a1+.03,h0_-.075,h0_-.06,TH+.03,TH+.215,'brass',BRS,'i')
    f,b,l,r_=W['f'],W['b'],W['l'],W['r']; g=f.g
    g.cyl(f.p(-.72,2.10,-.05),f.p(.55,2.10,-.05),.012,6,'brass'); g.sheet(lambda u,v: f.p(-.70+(.25-.10*math.exp(-((v-.55)/.2)**2))*u,2.10-1.95*v,-.055-.025*math.sin(u*14+.4)),8,6,'cloth',True,(.50,.075,.055),den=.9,flip=True)
    halfdoor(b,OXB,(.78,.40,.24),'brass'); pics(W,'h3'); climb(b.g,9.03,(1,1,1),'brass')
    for w,a in((f,.72),(b,-.72)): lantern(w.g,w.p(a,1.98,TH+.16),1.15,arm=w.p(a,1.98,TH+.02))
    for s in(1,-1): lantern(f.g,(s*2.24,-.02,D+2.12),1.15,arm=(s*2.02,.10,D+2.16)); lantern(b.g,(s*2.24,3.42,D+2.12),1.15,arm=(s*2.02,3.30,D+2.16))
    # ---- roof: shingles with a flare at the eaves, brass ridge, three horns on each end ----
    g=N('h3_roof',den=.60); r=g.rng; ZR,ZE,XE=8.80,7.60,2.46; y0,y1=-.20,3.62; pr=lambda q: (XE*q,ZR-(ZR-ZE)*(1-(1-q)**1.35)); zat=lambda x: ZR-(ZR-ZE)*(1-(1-min(1,abs(x)/XE))**1.35); rows=8 if not LO() else 5; RF,GF=(5,7) if not LO() else (3,4)
    for s in(1,-1):
        for j in range(rows):   # courses, each lying over the next one down
            q0,q1=j/rows,(j+1)/rows; xa,za=pr(q0); xb,zb=pr(min(1.,q1)); d=nrm(A(xb-xa,0,zb-za)); nn=A(-d[2],0,d[0]); h=.030; n=5 if not LO() else 3
            for i in range(n):
                a,e=y0+(y1-y0)*i/n,y0+(y1-y0)*(i+1)/n; c=jit(g,PLUM,.16); u0=A(xa,0,za)+nn*.004; u1=A(xb,0,zb)+d*.03+nn*h; P=[u1+A(0,e,0),u1+A(0,a,0),u0+A(0,a,0),u0+A(0,e,0)]; P=[p*A(s,1,1) for p in P]; g.quad(P if s<0 else [P[1],P[0],P[3],P[2]],'shing',c,den=.70); lo=[u1-nn*h+A(0,e,0),u1-nn*h+A(0,a,0),u1+A(0,a,0),u1+A(0,e,0)]; lo=[p*A(s,1,1) for p in lo]; g.quad(lo if s<0 else [lo[1],lo[0],lo[3],lo[2]],'woodg',tuple(x*.55 for x in PLUM),den=.3)
        S=np.linspace(0,1,5)
        for q0,q1 in zip(S,S[1:]): (xa,za),(xb,zb)=pr(q0),pr(q1); roofside(g,s*xa,za-.03,s*xb,zb-.03,y0+.03,y1-.03,'wood',(.80,.44,.27),4,False,.62)
        for y in(.25,1.0,1.75,2.5,3.22): g.sweep([(s*pr(q)[0]*.99,y,pr(q)[1]-.075) for q in np.linspace(0,1,RF)],[(-.028,-.05),(.028,-.05),(.028,.045),(-.028,.045)],N=[(0,0,1)]*RF,mat='wood',tint=(.62,.30,.17),den=.7)
        for y,o in((y0,-1),(y1,1)): g.sweep([(s*pr(q)[0],y+o*.015,pr(q)[1]-.045) for q in np.linspace(0,1,GF)],[(-.017,-.10),(.017,-.10),(.017,.075),(-.017,.075)],N=[(0,0,1)]*GF,mat='pwood',tint=OXB,den=.6); g.sweep([(s*pr(q)[0],y+o*.036,pr(q)[1]+.035) for q in np.linspace(0,1,GF)],[(-.012,-.012),(.012,-.012),(.012,.012),(-.012,.012)],N=[(0,0,1)]*GF,mat='brass',den=.3); g.lathe((s*XE,y+o*.015-.035,ZE-.045),(0,1,0),[(0,.05),(.008,.075),(.062,.075),(.07,.05)],10,'brass',den=.4)
        g.hose([(s*(XE+.05),y0,ZE+.0),(s*(XE+.05),(y0+y1)/2,ZE-.012),(s*(XE+.05),y1,ZE)],.030,8,'brass',2,den=.4); g.beam((s*2.0,y0+.3,D+HW+.05),(s*2.0,y1-.3,D+HW+.05),.09,.10,'pwood',up=(0,0,1),tint=OXB,skip='-z')
    g.lathe((0,y0-.04,ZR+.03),(0,1,0),[(0,.05),(.01,.072),(y1-y0+.07,.072),(y1-y0+.08,.05)],9,'brass',den=.5); [g.lathe((0,y,ZR+.03),(0,1,0),[(0,.075),(.01,.092),(.05,.092),(.06,.075)],9,'brass',cap=(0,0),den=.3) for y in(y0+.10,y1-.14)]
    for y,o in((y0-.03,-1),(y1+.03,1)):
        c=A(0,y,ZR+.05)
        for sx in(1,-1): g.sweep([c+A(sx*.03,0,.0),c+A(sx*.13,o*.07,.15),c+A(sx*.17,o*.19,.30),c+A(sx*.15,o*.34,.40)],circ(.040,dn(8,5)),mat='brass',scale=[1.1,.9,.6,.08],den=.5)
        g.sweep([c+A(0,o*.02,-.07),c+A(0,o*.14,-.03),c+A(0,o*.24,.06)],circ(.036,dn(8,5)),mat='brass',scale=[1.1,.8,.08],den=.5); g.lathe(c-A(0,.06,0),(0,1,0),[(0,.07),(.012,.115),(.11,.115),(.12,.07)],12,'brass',den=.5)
    for y,s in((.12,-1),(3.28,1)):   # gables with the round window
        n=20; w=4.0/n; zc=8.10; R=.30
        for i in range(n):
            a,c_=-2+w*i,-2+w*(i+1); za,zb=zat(a)-.05,zat(c_)-.05; 
            for e,o_,tt in((y,s,jit(g,DEEP,.1)),(y-s*.05,-s,(.92,.80,.56))): v=[(a,e,D+HW),(c_,e,D+HW),(c_,e,max(zb,D+HW)),(a,e,max(za,D+HW))]; u=[(0,0),(0,w),(max(zb-D-HW,0),w),(max(za-D-HW,0),0)]; g.add(v,[(0,1,2,3)] if o_<0 else [(3,2,1,0)],'pwood',[u if o_<0 else u[::-1]],[0],tint=tt,den=.36)
        for o_,e in((s,y+s*.010),(-s,y-s*.058)): 
            X=A(1,0,0)*(-o_); c=A(0,e,zc); n2=dn(20,12); V=[c]+[c+X*math.cos(t)*R+A(0,0,math.sin(t)*R) for t in np.arange(n2)*2*math.pi/n2]; g.add(V,[(0,1+i,1+(i+1)%n2) for i in range(n2)],'rose',[[(.3,.3),(.3+.3*math.cos(i*2*math.pi/n2),.3-.3*math.sin(i*2*math.pi/n2)),(.3+.3*math.cos((i+1)*2*math.pi/n2),.3-.3*math.sin((i+1)*2*math.pi/n2))] for i in range(n2)],tint=(1,1,1),fit=True,glow=.75,den=1.); g.lathe(c-A(0,o_*.012,0),(0,o_,0),[(0,R*.98),(0,R*1.14),(.018,R*1.17),(.045,R*1.13),(.050,R*1.02),(.03,R*.98)],24,'brass',cap=(0,0),den=.8)
    awning(g,(.52,.085,.06),mat='cloth',poles='brass',pt=(1,1,1))
    # chimney of brick with a brass-ringed pot and a cap
    x,y,z=plan.LEV['h3']['pipe']; zb=zat(x)-.12; g.lathe((x,y,D+HW-.08),(0,0,1),[(0,.078),(zb-D-HW+.12,.078)],12,'iron',cap=(0,0)); g.box((x,y,zb-.03),.46,.46,.03,'steel',tint=(.55,.45,.40))
    for k in range(3): h=(z-.35-zb)/3; g.box((x,y,zb+h*(k+.5)),.40,.40,h,'brick',.0,'-z+z',grain=0,den=.8)
    g.box((x,y,z-.33),.50,.50,.07,'steel',.01,tint=(.62,.56,.52)); g.box((x,y,z-.27),.44,.44,.05,'steel',tint=(.55,.5,.46)); g.lathe((x,y,z-.25),(0,0,1),[(0,.13),(.06,.115),(.24,.10),(.25,.115),(.28,.115)],12,'plain',cap=(0,1),tint=(.75,.34,.20)); g.lathe((x,y,z+.08),(0,0,1),[(0,.20),(.012,.20),(.10,.05),(.13,0)],12,'brass',cap=(1,0)); [g.cyl((x+math.cos(q)*.10,y+math.sin(q)*.10,z+.0),(x+math.cos(q)*.13,y+math.sin(q)*.13,z+.09),.008,4,'iron') for q in(.5,2.6,4.7)]; g.box((x,y,zb+.17),.50,.50,.05,'steel',tint=(.4,.36,.34))
    # crow's nest: a round-cornered basket of staves on brackets, with a brass rail
    gx,gy,gz=plan.LEV['h3']['gun']; cy=gy+.28; hx,hy=.78,.92; platform(g,gx,cy-hy+.08,cy+hy-.08,gz,.70,'wood',(.92,.56,.36),zat,.14)
    def ring(q,e=0.): t=q*2*math.pi; c,s_=math.cos(t),math.sin(t); p=2.6; return A(gx+math.copysign(abs(c)**(2/p),c)*(hx+e),cy+math.copysign(abs(s_)**(2/p),s_)*(hy+e),0)
    n=dn(26,16); gap=lambda q: abs(((q-.25+.5)%1)-.5)<.055     # open at the back where the ladder comes up
    for i in range(n):
        q=(i+.5)/n
        if gap(q): continue
        a,b_=ring((i+.04)/n),ring((i+.96)/n); a2,b2=ring((i+.04)/n,.07),ring((i+.96)/n,.07); z0,z1=gz-.16,gz+.56; P=[a+A(0,0,z0),b_+A(0,0,z0),b2+A(0,0,z1),a2+A(0,0,z1)]; c=jit(g,(.055,.17,.18) if i%2 else OXB,.1); u=[(0,0),(0,.15),(.72,.15),(.72,0)]; g.add(P,[(0,1,2,3)],'pwood',[u],[0],tint=c,den=.6); nn=nrm(A(P[0][0]-gx,P[0][1]-cy,0))*.022; g.add([p-nn for p in P],[(3,2,1,0)],'wood',[u[::-1]],[0],tint=(.80,.46,.28),den=.6)
    for z,e,rr,m in((gz+.585,.075,.026,'brass'),(gz+.02,.022,.016,'brass'),(gz+.36,.055,.012,'brass')): T=np.linspace(.25+.055,1.25-.055,dn(26,16)); g.hose([ring(t,e)+A(0,0,z) for t in T],rr,5 if not LO() else 3,m,1,den=.5)
    for t in(.0,.5,.75): p=ring(t); g.hose([p+A(0,0,gz-.14),p*A(.8,1,1)+A(0,0,gz-.42)+A(0,(cy-p[1])*.25,0),A(p[0]*.55,cy+(p[1]-cy)*.5,zat(p[0]*.55)-.02)],.022,6,'brass',2,den=.4)
    # second little roof: a lantern room at the back of the ridge, its four windows lit
    ly=2.86; hw=.44; zb=8.46; zt=9.28
    for s in(1,-1):
        for o in(1,-1): g.box((s*hw,ly+o*hw,(zb+zt)/2),.075,.075,zt-zb,'pwood',0.,'-z+z',OXB,den=.5)
    for a in range(4):
        M=M4(rz(90*a),(0,ly,0)); F_=lambda x,y,z: ap(M,(x,y,z)); g.quad([F_(-hw,-hw,zb),F_(hw,-hw,zb),F_(hw,-hw,zb+.40),F_(-hw,-hw,zb+.40)],'pwood',DEEP,den=.6); g.quad([F_(-hw,-hw+.01,zb+.40),F_(hw,-hw+.01,zb+.40),F_(hw,-hw+.01,zt-.04),F_(-hw,-hw+.01,zt-.04)],'glow',(1.,.72,.40),den=.6,glow=.62); g.box(M@M4(None,(0,-hw-.01,zb+.40)),2*hw+.06,.05,.05,'brass',den=.4); g.box(M@M4(None,(0,-hw-.0,zt-.04)),2*hw+.06,.06,.08,'pwood',0.,'',OXB,den=.4); [g.box(M@M4(None,(q,-hw-.0,(zb+.40+zt)/2)),.022,.03,zt-zb-.42,'brass',skip='-z+z',den=.3) for q in(-.15,.15)]
    pk=A(0,ly,9.92); e=.62; n=4
    for a in range(4):
        M=M4(rz(90*a),(0,ly,0)); Q=[(0.,e,zt),(.35,e*.70,zt+.14),(.7,e*.36,zt+.36),(1.,.045,zt+.60)]
        for (q0,w0,z0),(q1,w1,z1) in zip(Q,Q[1:]): g.quad([ap(M,p) for p in((-w0,-w0,z0),(w0,-w0,z0),(w1,-w1,z1),(-w1,-w1,z1))],'ptin',(.20,.42,.36),den=.6)
        g.quad([ap(M,p) for p in((-e,-e,zt),(-hw,-hw,zt),(hw,-hw,zt),(e,-e,zt))],'pwood',TRIM,den=.4); g.hose([ap(M,(w,-w,z+.012)) for _,w,z in Q],.016,5,'brass',1,den=.3); g.beam(ap(M,(-e,-e,zt+.0)),ap(M,(e,-e,zt+.0)),.03,.05,'brass',den=.3)
    g.lathe((0,ly,zt+.58),(0,0,1),[(0,.06),(.03,.07),(.05,.035),(.10,.055),(.14,.055),(.17,.02),(.34,.008),(.35,0)],10,'brass',cap=(0,0),den=.4)
LV=dict(h1=h1,h2=h2,h3=h3)
def make(levels=('h1','h2','h3')):
    G={}
    def N(name,o=(0,0,0),den=None):
        if name not in G: G[name]=Geo(name,o,den if den is not None else 1.)
        return G[name]
    cradle(N); deck(N); room(N); seat(N); levers(N); chest(N); lamp(N); ladders(N); flags(N)
    for l in levels: LV[l](N)
    return G
