# The house: everything that is the same at every level (straps, deck, room, seat, chest, ladders, flags). Levels are in levels.py
from hk import *
import hk, plan
D=plan.D; LO=lambda: hk.DET<1
Z=np.load(HERE+'/torso.npz')
class Body:   # the Trike's back, as a surface: along (0 front .. 1), around (0 top .. 1 belly), left side
    P=Z['P'].astype(float); N=Z['N'].astype(float); nu,nv=P.shape[:2]
    def _b(s,G,a,b):
        a=np.clip(np.asarray(a,float),0,1)*(s.nu-1); b=np.clip(np.asarray(b,float),0,1)*(s.nv-1); i=np.minimum(a.astype(int),s.nu-2); j=np.minimum(b.astype(int),s.nv-2); f=(a-i)[...,None]; g=(b-j)[...,None]; return (G[i,j]*(1-f)+G[i+1,j]*f)*(1-g)+(G[i,j+1]*(1-f)+G[i+1,j+1]*f)*g
    def at(s,a,b): return s._b(s.P,a,b)
    def nat(s,a,b): return nrm(s._b(s.N,a,b))
    def ay(s,y): c=s.P.mean(1)[:,1]; o=np.argsort(c); return float(np.interp(y,c[o],np.linspace(0,1,s.nu)[o]))
B=Body()
# colours (they multiply the sheet)
RAW=(.95,.93,.90); DARKW=(.42,.36,.32); WARM=(1.,.86,.70); OLD=(.70,.70,.72); LEATHER=(.62,.36,.20); CREAM=(1.,.95,.82); CANV=(.92,.84,.66)
def circ_(r,n): return circ(r,n)
RND=lambda g,a,b: a+(b-a)*g.rng.random()
def jit(g,c,v=.12): q=1-v+2*v*g.rng.random(); return tuple(min(1.,x*q) for x in c)
# =====================================================================================================================
def cradle(N):
    g=N('cradle',den=.32); yy=np.linspace(2.75,-.80,10); aa=[B.ay(y) for y in yy]; bR=.205; M_=lambda s: A(s,1,1)
    for s in(1,-1):   # padded rails that lie along the back, and the straight beams that stand on them
        Q=[B.at(a,bR)*M_(s) for a in aa]; Nn=[B.nat(a,bR)*M_(s) for a in aa]
        g.sweep([q+n*.05 for q,n in zip(Q,Nn)],[(-.20,-.03),(.20,-.03),(.22,0),(.18,.04),(-.18,.04),(-.22,0)],N=Nn,mat='leath',tint=(.40,.26,.17)); g.sweep([q+n*.12 for q,n in zip(Q,Nn)],[(-.055,-.05),(.055,-.05),(.055,.05),(-.055,.05)],N=Nn,mat='iron')
        g.beam((s*.80,-.86,4.86),(s*.80,4.12,4.86),.11,.15,'iron',up=(0,0,1),c=.012); g.beam((s*.80,-.88,4.945),(s*.80,4.14,4.945),.16,.022,'steel',up=(0,0,1),skip='-z')
        for y in(-.70,.35,1.45,2.55): p=B.at(B.ay(y),bR)*M_(s); g.beam((s*.80,y,4.80),(p[0],p[1],p[2]+.08),.12,.13,'steel',up=(0,1,0)); g.box((s*.80,y,4.80),.20,.22,.05,'iron')
        for y0,y1 in((3.95,2.45),): g.beam((s*.80,y0,4.80),(s*.46,y1,4.52),.06,.09,'iron',up=(0,1,0)); 
    for y in(-.66,.35,1.45,2.55,3.95): g.beam((-.80,y,4.86),(.80,y,4.86),.09,.12,'iron',up=(0,0,1),skip='-z+z')
    # arms out to the springs, and the springs
    for y in(-.52,1.45,3.30):
        for s in(1,-1):
            zs=4.63; g.hose([(s*.76,y,4.86),(s*1.10,y,4.84),(s*1.42,y,4.70),(s*1.74,y,zs)],.050,8,'steel',3); g.beam((s*.80,y,4.66),(s*1.50,y,4.66),.05,.05,'iron',up=(0,0,1)); g.lathe((s*1.74,y,zs-.05),(0,0,1),[(0,.05),(.0,.105),(.05,.115),(.065,.105),(.065,.045)],12,'iron',cap=(1,0))
            T=5.2 if not LO() else 4.2; per=8 if not LO() else 4; n=int(T*per); t=np.arange(n+1)/n; an=t*T*2*math.pi; r=.082; z0,z1=zs+.02,5.045; g.sweep(np.c_[s*1.74+np.cos(an)*r,y+np.sin(an)*r,z0+(z1-z0)*t],circ(.017,4 if not LO() else 3),mat='steel',tint=(.75,.30,.12)); g.cyl((s*1.74,y,zs),(s*1.74,y,5.05),.034,8,'brass'); g.lathe((s*1.74,y,5.005),(0,0,1),[(0,.10),(.045,.115)],12,'iron',cap=(1,0))
    # three belly straps with buckles
    for y,w,lf in((-.75,.070,.075),(.30,.070,.075),(2.97,.060,.084)):
        a=B.ay(y); bb=np.linspace(0,1,22 if not LO() else 9); aa_=np.full(len(bb),a)
        for s in(1,-1):
            m=M_(s); g.sweep(B.at(aa_,bb)*m+B.nat(aa_,bb)*m*lf,[(-w,-.01),(w,-.01),(w,.013),(-w,.013)] if not LO() else ([(w,.013),(-w,.013)]),N=B.nat(aa_,bb)*m,mat='leath',tint=(.55,.32,.18),closed=not LO()); p=B.at(a,.44)*m; n=B.nat(a,.44)*m; R=basis(n,(0,1,0)); g.box(M4(R,p+n*(lf+.024)),.18,.20,.026,'brass',.008); g.box(M4(R,p+n*(lf+.042)),.11,.026,.026,'steel')
            for q in(.30,.36): p=B.at(a,q)*m; n=B.nat(a,q)*m; g.lathe(p+n*(lf+.012),n,[(0,.02),(.012,.014)],6,'brass',cap=(0,1))
# =====================================================================================================================
def post(g,x,y,h=.93,mat='wood',t=.075,cap_='brass',tint=DARKW):
    g.box((x,y,D+h/2),t,t,h,mat,0.,'-z+z',tint); g.box((x,y,D+h+.012),t+.03,t+.03,.026,cap_,skip='' if not LO() else '-z'); LO() or g.box((x,y,D+.03),t+.035,t+.035,.06,'iron',skip='-z')
def deck(N):
    g=N('deck',den=.42); r=g.rng
    # boards run side to side outside the room; the room has its own floor
    def run(y0,y1,x0,x1,split=True):
        n=max(1,round((y1-y0)/.163)); w=(y1-y0)/n
        for i in range(n):
            y=y0+w*(i+.5); xs=[x0,x1]
            if split and x1-x0>3: xs=[x0,x0+(x1-x0)*r.choice([.34,.5,.62]),x1]
            for a,b in zip(xs,xs[1:]): g.board((a,y,D-.022+RND(g,-.002,.001)),(b,y,D-.022+RND(g,-.002,.001)),w,.044,(0,0,1),'wood',(.80,.72,.64),.36,'-x+x-y-z+z',den=.9)
    run(-.90,.12,-2.4,2.4); run(3.28,4.30,-2.4,2.4); run(.12,3.28,-2.4,-2.05,False); run(.12,3.28,2.05,2.4,False)
    for i in range(4):     # what you see from the ground: dark boards between the beams
        for k in range(2): x=-2.4+1.2*i; y=-.9+2.6*k; g.quad([(x,y,D-.045),(x,y+2.6,D-.045),(x+1.2,y+2.6,D-.045),(x+1.2,y,D-.045)],'woodg',(.34,.29,.25),den=.5)
    for x in(-2.05,-1.05,1.05,2.05): g.beam((x,-.84,D-.10),(x,4.24,D-.10),.09,.11,'wood',tint=DARKW,skip='-z+z+y')
    for y in(-.52,.55,1.45,2.40,3.30): g.beam((-2.34,y,D-.10),(2.34,y,D-.10),.07,.10,'iron',up=(0,0,1),skip='-z+z+y')
    # rim: a stout timber all round with iron corners and brass bolts
    for a,b,o in(((-2.43,-.93),(2.43,-.93),(0,-1)),((-2.43,4.33),(2.43,4.33),(0,1)),((2.43,-.93),(2.43,4.33),(1,0)),((-2.43,-.93),(-2.43,4.33),(-1,0))):
        a=A(*a,D-.075); b=A(*b,D-.075); g.beam(a,b,.06,.165,'wood',up=(0,0,1),tint=(.55,.42,.32),den=1.); L=np.linalg.norm(b-a); d=(b-a)/L; O=A(*o,0); g.beam(a+O*.036+A(0,0,.052),b+O*.036+A(0,0,.052),.012,.028,'brass',up=(0,0,1),skip='-z+z'); g.nuts([a+d*L*(i+.5)/10+O*.03-A(0,0,.03) for i in range(10)],O,.022,.016,'iron')
    for x in(-1,1):
        for y in(-.93,4.33): g.box((x*2.43,y,D-.075),.085,.085,.185,'iron'); [g.box((x*(2.43-(.0 if q else .11)),y+(0 if not q else (.11 if y<0 else -.11)),D-.075),.075 if q else .25,.25 if q else .075,.12,'iron') for q in(0,1)]
    # railing
    F_=-.865; S_=2.365; Bk=4.265
    P_f=[(-S_,F_),(-1.20,F_),(-.52,F_),(.52,F_),(1.20,F_),(S_,F_)]; P_s=[.05,1.10,2.20,3.32]; P_b=[(-1.78,Bk),(-.60,Bk),(.60,Bk),(1.78,Bk)]
    for x,y in P_f+[(s*S_,y) for s in(1,-1) for y in P_s]+P_b+[(s*S_,Bk) for s in(1,-1)]: post(g,x,y)
    rail=lambda a,b,z=.955: g.beam((*a,D+z),(*b,D+z),.085,.045,'wood',up=(0,0,1),tint=(.86,.62,.42),c=.012)
    for a,b in zip(P_f,P_f[1:]): rail(a,b)
    for s in(1,-1):
        ys=[F_]+P_s+[Bk]; [rail((s*S_,a),(s*S_,b)) for a,b in zip(ys,ys[1:])]
    for a,b in zip(P_b,P_b[1:]): rail(a,b)
    ropes=[((*a,D+h),(*b,D+h)) for a,b in list(zip(P_f,P_f[1:]))+list(zip(P_b,P_b[1:])) for h in(.34,.64)]+[((s*S_,a,D+h),(s*S_,b,D+h)) for s in(1,-1) for a,b in zip([F_]+P_s,P_s+[Bk]) for h in(.34,.64)]
    for a,b in ropes: g.rope([a,b],.014,4,sag=.035)
    # canvas laced to the front rail, left and right of the driver, against wind and mud
    for x0,x1,t in((-2.30,-1.25,(.80,.42,.20)),(-1.15,-.56,(.86,.80,.62)),(.56,1.15,(.86,.80,.62)),(1.25,2.30,(.80,.42,.20))):
        g.sheet(lambda u,v,x0=x0,x1=x1: (x0+(x1-x0)*u,F_-.045-.03*math.sin(u*math.pi)*math.sin(v*math.pi)-.008*math.sin(u*19)*v,D+.90-.76*v-.02*math.sin(u*math.pi*3)*v),6,4,'cloth',True,t,den=1.1,flip=False); 
        for q in range(5): x=x0+.06+(x1-x0-.12)*q/4; g.rope([(x,F_-.05,D+.88),(x,F_-.06,D+.96),(x,F_+.0,D+.985),(x,F_+.05,D+.93)],.007,4,seg=1) if not LO() else 0
    # grab hoops by the ladders
    for s in(1,-1):
        for x in(1.835,2.275): g.hose([(s*x,Bk-.02,D+.02),(s*x,Bk-.02,D+.62),(s*x,Bk+.02,D+.98),(s*x,Bk+.10,D+1.04),(s*x,Bk+.15,D+.95),(s*x,Bk+.12,D+.60),(s*x,Bk+.07,D+.02)],.017,5,'brass',2)
        g.box((s*2.055,Bk+.02,D-.004),.42,.13,.03,'steel',skip='-z')
    # bell on the front left post, lantern on the front right one, both beside the driver's reach
    g.hose([(1.20,F_,D+.96),(1.20,F_,D+1.30),(1.13,F_,D+1.40),(1.02,F_,D+1.40)],.016,6,'iron',3); g.lathe((1.02,F_,D+1.37),(0,0,-1),[(0,.02),(.01,.05),(.05,.07),(.12,.085),(.165,.12),(.175,.122),(.165,.105)],dn(16,8),'brass',cap=(1,0)); g.ball((1.02,F_,D+1.20),.022,6,'iron',k_=4); g.rope([(1.02,F_,D+1.18),(1.02,F_-.0,D+.98)],.008,4)
    lantern(g,(-1.20,F_,D+1.36),1.,arm=(-1.20,F_,D+.96))
    washing(g)
    # left side: firewood for the stove behind straps, a planter with tomatoes. right side: water tank, cans, rope, a spare gear
    ys=np.arange(2.36,3.12,.135)
    for lay in range(4):
        for i,y in enumerate(ys[:-1] if lay%2 else ys):
            y=y+(.067 if lay%2 else 0); q=RND(g,.052,.066); g.lathe((2.07+RND(g,0,.02),y,D+.075+lay*.118),(1,0,0),[(0,q),(.24,q*.95)],7,'wood',tint=jit(g,(.62,.50,.40),.2),den=.8,cap=(0,1))
    for y in(2.50,2.96): g.sweep([(2.20,y,D+.52),(2.335,y,D+.50),(2.345,y,D+.03)],[(-.022,-.003),(.022,-.003),(.022,.004),(-.022,.004)],N=[(0,0,1),(.7,0,.7),(1,0,0)],mat='leath',tint=LEATHER)
    for s,y0,y1 in((1,.30,.98),(1,1.16,2.02),(-1,.24,.96)): planter(g,s*2.215,y0,y1,s)
    g.lathe((-2.215,1.32,D+.21),(0,1,0),[(0,.05),(.015,.10),(.05,.128),(.82,.128),(.855,.10),(.87,.05)],dn(16,8),'ptin',tint=(.34,.55,.55),den=1.1); [g.lathe((-2.215,1.32+q,D+.21),(0,1,0),[(0,.133),(.035,.133)],dn(16,8),'iron',cap=(0,0)) for q in(.14,.69)]; [g.box((-2.215,1.32+q,D+.05),.24,.06,.10,'wood',skip='-z',tint=DARKW) for q in(.16,.71)]; g.lathe((-2.30,1.75,D+.33),(0,0,1),[(0,.03),(.03,.03),(.035,.045),(.055,.045)],8,'brass'); g.hose([(-2.215,1.31,D+.17),(-2.215,1.25,D+.17),(-2.215,1.23,D+.13)],.014,6,'brass',2)
    for i,(y,c) in enumerate(((2.38,(.62,.16,.08)),(2.62,(.85,.58,.18)))): g.box((-2.215,y,D+.19),.17,.20,.36,'ptin',.02,'-z',c,den=1.1); g.box((-2.215,y,D+.395),.03,.13,.03,'iron'); g.lathe((-2.215,y-.06,D+.36),(0,-.5,1),[(0,.026),(.05,.026)],7,'brass')
    for k in range(4): R=.115-.008*k; g.hose([(-2.21+.0*k+math.cos(a)*R*.86,2.98+math.sin(a)*R*1.25,D+.03+k*.034) for a in np.linspace(0,6.28,dn(9,7))],.017,5,'rope',1)
def washing(g):
    """a line with washing over the right side, from a pole on the rail to the flag pole"""
    x=-2.40; ya,yb=1.98,4.235; zl=D+1.98; g.hose([(-2.365,2.20,D+.95),(-2.385,2.16,D+1.5),(x,ya+.02,zl+.05)],.016,6,'wood',2,tint=(.8,.6,.42)); at=lambda t: A(x,ya+(yb-ya)*t,zl-.13*4*t*(1-t)); g.hose([at(t) for t in np.linspace(0,1,7 if not LO() else 4)],.006,4,'rope',1)
    def cloth(t0,t1,L,mat,tint,taper=0.,w=.03): g.sheet(lambda u,v: at(t0+(t1-t0)*(.5+(u-.5)*(1-taper*v)))+A((.02+w*math.sin(u*8+t0*20))*v-.10*v*v,0,-L*v-.012*math.sin(u*math.pi*2)*v),5,4,mat,True,tint,den=.6)
    cloth(.05,.24,.52,'stripe',(1,1,1)); cloth(.44,.66,.62,'print',(.85,.92,1.))
    # a shirt: body and two sleeves; a pair of socks
    cloth(.29,.40,.50,'cloth',(.34,.50,.56)); [cloth(*q,.24,'cloth',(.34,.50,.56),.3) for q in((.265,.292),(.398,.425))]
    for t in(.70,.745): p=at(t); g.sweep([p,p-A(.01,0,.13),p-A(.02,.02,.22),p-A(.02,.085,.25)],[(-.03,-.010),(.03,-.010),(.03,.010),(-.03,.010)],N=[(1,0,0)]*4,mat='wool',tint=(.78,.26,.16))
    for t in(.055,.145,.235,.30,.39,.45,.55,.65,.70,.745): p=at(t); g.box(p-A(0,0,.005),.018,.012,.055,'wood',tint=(1.,.8,.55),den=.3)
def lantern(g,c,s=1.,arm=None):
    c=np.asarray(c,float); z=A(0,0,1)
    if arm is not None: arm=np.asarray(arm,float); g.hose([arm,arm+(c-arm)*.6+A(0,0,.02),c+z*.05*s,c],.011*s,6,'iron',2)
    t=c-z*.05*s; g.hose([c+z*.01*s,t],.006*s,4,'brass',1); g.lathe(t-z*.055*s,z,[(0,.085*s),(.012*s,.088*s),(.040*s,.040*s),(.060*s,.012*s)],dn(10,6),'brass',cap=(1,1)); g.lathe(t-z*.200*s,z,[(0,.050*s),(.03*s,.056*s),(.115*s,.056*s),(.145*s,.046*s)],dn(8,6),'glow',cap=(0,0)); g.lathe(t-z*.235*s,z,[(0,.045*s),(.010*s,.075*s),(.030*s,.075*s),(.040*s,.055*s)],dn(10,6),'brass')
    for i in range(4): a=math.pi/4+i*math.pi/2; o=A(math.cos(a),math.sin(a),0)*.068*s; g.cyl(t+o-z*.205*s,t+o-z*.050*s,.0055*s,4,'brass',cap=(0,0))
def leafy(g,c,h,n,sz=.07,tint=(1,1,1),spread=.10):
    """a small plant: folded leaves on bent stalks"""
    c=np.asarray(c,float); n=n if not LO() else max(3,n//2); sz=sz if not LO() else sz*1.35
    for i in range(n):
        a=RND(g,0,6.28); q=RND(g,.25,1.); hh=h*RND(g,.45,1.); d=A(math.cos(a),math.sin(a),0); p=c+d*spread*q+A(0,0,hh); s=sz*RND(g,.7,1.25); o=nrm(d+A(0,0,RND(g,-.25,.5))); w=nrm(np.cross(o,(0,0,1)))*s*.30; up=np.cross(w/np.linalg.norm(w),o)*s*.13; t=jit(g,tint,.25)
        P=[p-o*s*.45,p+w+up,p+o*s*.55,p-w+up,p+up*-.3]; V=np.array([P[0],P[1],P[2],P[3]]); 
        g.add(V,[(0,1,2),(0,2,3)],'leaf',[[(0,.04),(.05,.08),(.12,.04)],[(0,.04),(.12,.04),(.05,0)]],[0,0],tint=t,cell='leaf',fit=True,den=.4); up_=nrm(np.cross(V[1]-V[0],V[2]-V[0])); g.add(V-up_*.004,[(2,1,0),(3,2,0)],'leaf',[[(.12,.04),(.05,.08),(0,.04)],[(.05,0),(.12,.04),(0,.04)]],[0,0],tint=t,cell='leaf',fit=True,den=.4)
def planter(g,x,y0,y1,s):
    L=y1-y0; yc=(y0+y1)/2; g.box((x,yc,D+.13),.24,L,.22,'wood',.0,'-z+z',(.75,.55,.40),den=1.1); g.quad([(x-.12,y0,D+.215),(x+.12,y0,D+.215),(x+.12,y1,D+.215),(x-.12,y1,D+.215)],'soil',den=.4)
    for y in(y0+.06,y1-.06): g.box((x,y,D+.13),.262,.03,.23,'iron',skip='-z+z')
    k=int(L/.17)
    for i in range(k): y=y0+L*(i+.5)/k; leafy(g,(x,y,D+.20),.34,7,.10,(1.,1.,1.),.09); 
    if s>0:
        for i in range(k*2): y=y0+.05+(L-.1)*g.rng.random(); g.ball((x+.05+.05*g.rng.random(),y,D+.27+.18*g.rng.random()),.021,6,'enam',tint=(.86,.10,.04) if g.rng.random()>.3 else (.9,.55,.08),k_=4,den=.3)
# =====================================================================================================================
def room(N):
    g=N('room',den=1.); r=g.rng; I=(1.,.84,.68)
    n=20; w=3.9/n
    for i in range(n):   # floor boards run front to back
        x=-1.95+w*(i+.5); c=r.choice([1.0,1.4,1.75,2.2]); ys=[.12,.12+c,3.28]
        for a,b in zip(ys,ys[1:]): g.board((x,a,D-.022),(x,b,D-.022),w,.044,(0,0,1),'wood',(.92,.72,.55),.30,'-x+x-y-z+z',den=1.15)
    # rug down the middle with a fringe
    g.sheet(lambda u,v:(-.52+1.04*v,.62+1.66*u,D+.012+.004*math.sin(u*9)*math.sin(v*7)),4,3,'rug',False,(1,1,1),fit=True,den=1.3)
    for q in range(16 if not LO() else 0):
        for y,s in((.62,-1),(2.28,1)): x=-.50+1.0*q/15; g.quad([(x-.012,y,D+.012),(x+.012,y,D+.012),(x+.012+RND(g,-.01,.01),y+s*.06,D+.004),(x-.012,y+s*.06,D+.004)][::s],'wool',den=.4)
    # ---- the beam the lamp hangs from ----
    g.beam((-1.95,1.70,D+2.31),(1.95,1.70,D+2.31),.11,.10,'wood',up=(0,0,1),tint=(.55,.42,.32),c=.008); g.lathe((0,1.70,D+2.258),(0,0,-1),[(0,.035),(.012,.030)],8,'iron')
    bunks(g); stove(g); bench(g)
    # boots, a crate stool, a plant by the bench, things along the floor
    for x,y,a in((.86,.36,20),(.80,.62,-14))[:1 if LO() else 2]: boot(g,(x,y,D),a)
    plant(g,(-1.70,1.90,D),.95)
    # between bench and chest: a basket with rolled maps
    g.lathe((-1.34,1.86,D),(0,0,1),[(0,.10),(.02,.115),(.16,.125),(.28,.14),(.30,.145),(.30,.125),(.05,.10)],dn(12,7),'rope',cap=(1,0),tint=(.95,.80,.60),den=1.2)
    for i,(dx,dy,h) in enumerate(((.03,.02,.62),(-.05,.03,.55),(.0,-.05,.70),(.06,-.03,.50))): c=A(-1.34+dx,1.86+dy,D+.04); t=nrm(A(dx*1.6,dy*1.6,1)); g.cyl(c,c+t*h,.022,7,'paper',tint=jit(g,(1.,.95,.85),.1)); g.lathe(c+t*h*.72,t,[(0,.025),(.015,.025)],7,'cloth',cap=(0,0),tint=(.6,.12,.08))
def boot(g,c,a,s=1.,tint=(.50,.30,.18)):
    for k,o in((0,-.075),(1,.075)):
        m=M4(rz(a+(4 if k else -3)),c)@M4(None,(o,0,0)); P=[(0,-.045,.03),(0,-.02,.10),(0,.03,.17),(0,.035,.30)]
        g.sweep(ap(m,[(0,-.17,.045),(0,-.14,.055),(0,-.05,.062),(0,.03,.066),(0,.075,.062)]),circ(.048,dn(8,6),0,.045),N=[(0,0,1)]*5,mat='leath',tint=tint,scale=[.45,.85,1,1.02,.6]); g.sweep(ap(m,[(0,.022,.06),(0,.022,.16),(0,.026,.27),(0,.03,.33)]),circ(.050,dn(8,6)),up=(0,-1,0),mat='leath',tint=tint,scale=[.95,.95,1.08,1.14],cap=False); g.lathe(ap(m,(0,.029,.31)),(0,.02,1),[(0,.058),(.02,.060),(.022,.045),(-.10,.040)],dn(8,6),'wool',cap=(0,0),tint=(.8,.7,.55)); g.box(m@M4(None,(0,-.05,.012)),.088,.25,.024,'black')
def plant(g,c,h):
    c=A(*c); g.lathe(c,(0,0,1),[(0,.10),(.03,.11),(.20,.14),(.225,.155),(.25,.155),(.25,.135),(.22,.13)],dn(12,7),'plain',cap=(1,0),tint=(.85,.36,.20),den=1.2); g.lathe(c+A(0,0,.22),(0,0,1),[(0,.13),(.004,.0)],dn(10,6),'soil',cap=(0,0),den=.5)
    for i in range(9 if not LO() else 6):
        a=i*2.4+.3; L=h*RND(g,.55,1.); d=A(math.cos(a),math.sin(a),0); 
        if c[0]<0 and d[0]<-.3: L*=.62
        w=.05*RND(g,.8,1.2); fn=lambda u,v: c+A(0,0,.22)+d*(L*.55*u**1.5)+A(0,0,L*(1.05*u-.55*u*u))+np.cross(d,(0,0,1))*(v-.5)*2*w*math.sin(math.pi*min(1,.12+u*.88))+A(0,0,-abs(v-.5)*.05)
        g.sheet(fn,4,2,'leaf',True,jit(g,(.9,1.,.85),.2),fit=True,den=.6)
def bunks(g):
    x0,x1,y0,y1=1.08,1.94,.27,2.31; W=(.98,.70,.48)
    for x in(x0+.035,x1-.04):
        for y in(y0+.035,y1-.035): g.box((x,y,D+.93),.075,.075,1.86,'wood',.008,'-z',(.85,.58,.38)); g.ball((x,y,D+1.89),.045,8,'wood',tint=(.9,.55,.32),k_=5)
    for h,mat_h in((.34,.48),(1.36,1.50)):
        g.board((x0+.012,y0+.07,D+h),(x0+.012,y1-.07,D+h),.17,.035,(-1,0,0),'wood',W,.1); g.board((x1-.02,y0+.07,D+h),(x1-.02,y1-.07,D+h),.17,.03,(1,0,0),'wood',W,.1)
        for y in(y0+.02,y1-.02): g.board((x0+.07,y,D+h),(x1-.07,y,D+h),.17,.03,(0,1 if y>1 else -1,0),'wood',W,.1); g.board((x0+.07,y,D+h+.27),(x1-.07,y,D+h+.27),.13,.025,(0,1 if y>1 else -1,0),'wood',W,.1)
        g.quad([(x0+.03,y0+.03,D+h-.06),(x0+.03,y1-.03,D+h-.06),(x1-.03,y1-.03,D+h-.06),(x1-.03,y0+.03,D+h-.06)],'woodg',(.7,.5,.36),den=.8)
        # mattress, pillow at the back end, blanket with a soft edge hanging over the side
        g.box(((x0+x1)/2+.01,(y0+y1)/2,D+mat_h-.085),x1-x0-.09,y1-y0-.10,.15,'cloth',.045,'-z',(.92,.86,.74)); 
        for q in range(1 if mat_h>1 else 2): g.sheet(pillow((1.51+.03*q,2.04-.05*q,D+mat_h+.045+.07*q),.62,.36,.13,8-20*q),6,5,'cloth',False,((.95,.92,.84),(.72,.30,.18))[q],den=1.3)
        qu='quilt' if mat_h<1 else 'print'; tq=(1,1,1) if mat_h<1 else (.82,.90,1.); z=D+mat_h
        def bl(u,v,z=z,k=mat_h): 
            y=.34+1.36*u; t=v*1.10; x=1.87-t; f=.018*math.sin(u*17+v*3)+.012*math.sin(u*31)
            if x<1.085: d=1.085-x; return (1.075-.022*math.sin(min(1,d/.06)*1.57)-.4*abs(f)*min(1,d/.1),y,z+.018-max(0,d-.02)*.96+.004*math.sin(u*40))
            return (x,y+.03*math.sin(v*5)*(u-.5)*0,z+.018+.018*math.sin(u*9+1.3)*math.sin(v*7)+.6*f*(.3+v)+.03*math.exp(-((u-1)/.05)**2))
        g.sheet(bl,16,14,qu,False,tq,den=1.35,flip=True)
        g.hose([(1.86,1.71,z+.035),(1.5,1.72,z+.045),(1.12,1.71,z+.035),(1.06,1.71,z-.03),(1.055,1.71,z-.18)],.030,6,'cloth',3,tint=tq if qu!='quilt' else (.75,.30,.18))
    # rail on the upper bunk, ladder on its end, a net shelf, a book, slippers
    g.hose([(x0,.62,D+1.44),(x0,.62,D+1.62),(x0,.635,D+1.685),(x0,.70,D+1.70),(x0,1.11,D+1.70),(x0,1.52,D+1.70),(x0,1.585,D+1.685),(x0,1.60,D+1.62),(x0,1.60,D+1.44)],.015,7,'brass',2)
    for y in(1.84,2.16): g.beam((x0-.045,y,D),(x0-.02,y,D+1.62),.034,.05,'wood',up=(1,0,0),tint=W)
    for h in(.28,.56,.84,1.12): g.cyl((x0-.045+.025*h/1.62,1.83,D+h),(x0-.045+.025*h/1.62,2.17,D+h),.017,7,'wood',tint=W,cap=(0,0))
    # books and a mug on a ledge at the lower bunk's foot end; a stuffed toy: a small triceratops
    LO() or toy(g,(1.74,1.50,D+.525),1.25)
    # drawers under the lower bunk: baskets
    for y,t in((.72,(.95,.76,.54)),(1.36,(.85,.62,.42)),(1.98,(.95,.76,.54))): g.box((1.45,y,D+.13),.62,.50,.22,'rope',.03,'-z',t,den=1.); g.box((1.135,y,D+.17),.02,.13,.035,'leath',tint=LEATHER)
def pillow(c,w,h,t,a=0):
    c=A(*c); R=rz(a)
    def f(u,v): x,y=(u-.5),(v-.5); q=max(0,(1-(2*abs(x))**3.0)*(1-(2*abs(y))**3.0))**.5; e=1-.10*(1-q); return c+R@A(x*w*e,-y*h*e,t*(q-.45)-.0+.008*math.sin(u*13+v*9))
    return f
def toy(g,c,s):
    c=A(*c); t=(.86,.56,.24); d=A(-1,-.35,0)/np.linalg.norm(A(-1,-.35,0)); e=A(-d[1],d[0],0); P=lambda f,o,h: c+(d*f+e*o+A(0,0,h))*s
    g.sweep([P(-.10,0,.05),P(-.05,0,.06),P(.02,0,.065),P(.075,0,.07)],circ(.055*s,8),mat='wool',tint=t,scale=[.5,1.05,1.05,.7]); g.sweep([P(.07,0,.085),P(.12,0,.08),P(.165,0,.06)],circ(.042*s,7),mat='wool',tint=t,scale=[1.0,.9,.45]); g.lathe(P(.065,0,.10),d*.35+A(0,0,-.10)*0+d*.2,[(0,.075*s),(.014*s,.078*s)],10,'wool',tint=(.75,.32,.14)); g.sweep([P(-.10,0,.05),P(-.16,0,.035),P(-.20,.01,.03)],circ(.026*s,6),mat='wool',tint=t,scale=[1,.6,.15])
    for f in(-.055,.045):
        for o in(-.04,.04): g.cyl(P(f,o,-.01),P(f,o,.05),.022*s,6,'wool',tint=t)
    for o in(-.03,.03): g.cyl(P(.10,o,.105),P(.17,o*1.2,.135),.010*s,5,'cloth',r2=.002,tint=CREAM); g.ball(P(.138,o*.9,.088),.007*s,5,'black',k_=4)
def stove(g):
    x,y=1.52,2.78; z=D
    g.box((1.53,2.78,z+.02),.80,.76,.04,'brick',tint=(1,1,1),skip='-z',den=1.); 
    for a in(-.20,.20):
        for b in(-.18,.18): g.hose([(x+a,y+b,z+.22),(x+a*1.25,y+b*1.25,z+.13),(x+a*1.2,y+b*1.2,z+.04)],.020,6,'iron',2)
    g.box((x,y,z+.42),.50,.46,.42,'iron',.03,tint=(.9,.9,.95),den=1.2); g.box((x-.01,y,z+.645),.58,.54,.035,'iron',.01,den=1.2); g.box((x-.02,y,z+.225),.54,.50,.03,'iron',.008)
    # door with a glowing window, hinges, a coiled handle
    fx=x-.262; g.box((fx,y,z+.43),.03,.32,.29,'iron',.008,'+x'); g.box((fx-.018,y,z+.445),.010,.21,.15,'ember',0,'+x',den=1.); 
    for q in(-.05,.0,.05): g.box((fx-.026,y+q,z+.445),.010,.010,.155,'iron',skip='+x')
    g.box((fx-.016,y,z+.30),.012,.18,.022,'ember',skip='+x'); [g.box((fx-.012,y+.165,z+.43+q),.03,.03,.05,'brass') for q in(-.09,.09)]; g.hose([(fx-.02,y-.135,z+.44),(fx-.07,y-.14,z+.44),(fx-.07,y-.14,z+.36)],.011,6,'brass',2)
    for q in(-.13,.12): g.lathe((x+.02,y+q,z+.662),(0,0,1),[(0,.095),(.006,.095),(.008,.085)],dn(14,8),'iron',tint=(.7,.7,.7))
    # pipe up to the roof
    px,py=1.62,2.86; g.lathe((px,py,z+.66),(0,0,1),[(0,.105),(.03,.105),(.05,.078),(1.69,.078)],dn(14,8),'iron',cap=(0,0),tint=(1.,1.,1.),den=.8); [g.lathe((px,py,z+h),(0,0,1),[(0,.084),(.006,.088),(.034,.088),(.04,.084)],dn(14,8),'steel',cap=(0,0)) for h in(1.12,1.78)]
    # heat shield behind it with a shelf on top: tins, cups on hooks, plates
    g.box((1.52,3.165,z+.80),.80,.018,1.50,'tin',tint=(.92,.84,.76),skip='+y-z',den=1.1); g.box((1.925,2.80,z+.70),.018,.72,1.30,'tin',tint=(.92,.84,.76),skip='+x-z',den=1.1)
    g.board((1.10,3.07,z+1.56),(1.94,3.07,z+1.56),.22,.03,(0,0,1),'wood',WARM,.1); [g.box((q,3.10,z+1.48),.025,.14,.12,'brass') for q in(1.16,1.88)]
    for i,(q,c,h,rr) in enumerate(((1.17,(.75,.22,.12),.15,.052),(1.30,(.30,.45,.42),.12,.052),(1.42,(.88,.72,.40),.17,.046),(1.80,(.80,.78,.70),.10,.05))): g.lathe((q,3.08,z+1.575),(0,0,1),[(0,rr),(h,rr),(h+.004,rr*1.05),(h+.022,rr*1.05),(h+.026,rr*.7)],dn(12,7),'ptin',tint=c)
    for i,(q,c) in enumerate(((1.20,(.80,.18,.10)),(1.33,(.95,.90,.78)),(1.46,(.20,.42,.46)))):
        p=A(q,3.0,z+1.43); g.lathe(p,(0,0,1),[(0,.030),(.006,.038),(.075,.042),(.077,.037),(.012,.032)],dn(10,6),'enam',cap=(1,0),tint=c); g.hose([p+A(0,-.040,.062),p+A(0,-.070,.05),p+A(0,-.066,.022),p+A(0,-.038,.014)],.006,5,'enam',2,tint=c); g.hose([(q,3.0,z+1.545),(q,2.985,z+1.51),(q,2.955,z+1.505),(q,2.94,z+1.52)],.004,4,'brass',1)
    # kettle (blue enamel) with a spout and a bail, a pan on the other plate
    k=A(x+.02,y-.13,z+.672); g.lathe(k,(0,0,1),[(0,.085),(.01,.102),(.05,.108),(.10,.090),(.125,.060),(.130,.062),(.140,.055),(.150,.020),(.165,.016),(.175,.022),(.185,.010)],dn(16,9),'enam',tint=(.08,.22,.34),cap=(0,1),den=1.4); g.hose([k+A(-.085,0,.055),k+A(-.135,0,.085),k+A(-.155,0,.125)],.017,7,'enam',2,tint=(.08,.22,.34),scale=None); g.hose([k+A(0,-.062,.12),k+A(0,-.075,.19),k+A(0,0,.235),k+A(0,.075,.19),k+A(0,.062,.12)],.008,5,'iron',3)
    p=A(x-.04,y+.13,z+.672); g.lathe(p,(0,0,1),[(0,.085),(.005,.09),(.035,.105),(.037,.098),(.008,.082)],dn(14,8),'iron',cap=(1,0)); g.lathe(p+A(0,0,.012),(0,0,1),[(0,.084),(.012,.075),(.013,0)],dn(12,7),'plain',cap=(0,0),tint=(.80,.36,.12)); g.beam(p+A(-.10,.0,.03),p+A(-.26,.03,.05),.02,.012,'iron')
    # poker and shovel
    for q,h in((.0,.62),(.06,.55)): g.cyl((1.20,3.08+q*.6,z+.03),(1.17,3.12+q*.6,z+h),.008,5,'iron'); g.ball((1.17,3.12+q*.6,z+h),.016,6,'brass',k_=4)
def bench(g):
    x0,x1,y0,y1=-1.93,-1.31,.30,1.60; h=.90; W=(.92,.66,.44)
    for i in range(4): w=(x1-x0)/4; g.board((x0+w*(i+.5),y0,D+h-.03),(x0+w*(i+.5),y1,D+h-.03),w,.06,(0,0,1),'wood',W,.22,'-y'+('-x' if i else '')+('+x' if i<3 else ''),den=1.3)
    g.board((x1-.03,y0+.03,D+h-.12),(x1-.03,y1-.03,D+h-.12),.13,.03,(1,0,0),'wood',(.80,.52,.33),.1); [g.board((x0+.04,y,D+h-.12),(x1-.04,y,D+h-.12),.13,.03,(0,s,0),'wood',(.80,.52,.33),.1) for y,s in((y0+.03,-1),(y1-.03,1))]
    for x in(x0+.05,x1-.06):
        for y in(y0+.06,y1-.06): g.box((x,y,D+(h-.06)/2),.075,.075,h-.06,'wood',.0,'-z+z',(.80,.52,.33))
    g.board((x0+.31,y0+.06,D+.20),(x0+.31,y1-.06,D+.20),.52,.03,(0,0,1),'wood',(.80,.60,.44),.1)     # low shelf with bins of bolts and a crate
    for y,c in((.50,(.62,.16,.08)),(.80,(.20,.40,.42)),(1.10,(.86,.60,.20))): g.box((-1.60,y,D+.31),.40,.24,.19,'ptin',.012,'-z+z',c); g.box((-1.60,y,D+.37),.37,.21,.03,'steel',skip='-z',tint=(.55,.5,.45))
    g.lathe((-1.60,1.38,D+.215),(0,0,1),[(0,.11),(.03,.125),(.22,.13),(.24,.12)],dn(12,7),'ptin',tint=(.45,.50,.40)); 
    # the hutch: uprights stand on the bench and carry the trophy shelf with four empty places
    for y in(y0+.02,y1-.02): g.board((-1.86,y,D+h),(-1.86,y,D+2.10),.16,.03,(0,1 if y>1 else -1,0),'wood',W,.1)
    zt=1.78; g.board((-1.83,y0-.02,D+zt),(-1.83,y1+.02,D+zt),.24,.035,(0,0,1),'wood',(1.,.72,.48),.05,den=1.4); g.board((-1.83,y0-.02,D+2.10),(-1.83,y1+.02,D+2.10),.24,.03,(0,0,1),'wood',W,.05); g.board((-1.94,y0+.02,D+1.94),(-1.94,y1-.02,D+1.94),.30,.012,(1,0,0),'pwood',(.16,.26,.26),.05,'-y')
    for y in(.42,.77,1.13,1.48): g.lathe((-1.80,y,D+zt+.018),(0,0,1),[(0,.075),(.012,.075),(.016,.068)],dn(14,8),'brass',tint=(.8,.8,.8)); g.box((-1.704,y,D+zt),.006,.10,.022,'brass')
    for y in(.595,.95,1.305): g.board((-1.84,y,D+zt+.018),(-1.84,y,D+2.085),.20,.018,(0,1,0),'wood',W,.05)
    # tool board on both sides of the window
    for y0_,y1_ in((.335,.49),(1.41,1.565)): g.board((-1.925,(y0_+y1_)/2,D+.92),(-1.925,(y0_+y1_)/2,D+1.75),y1_-y0_,.018,(1,0,0),'wood',(.62,.46,.34),.1)
    def tool(y,z,L,kind):
        x=-1.905; T=(.95,.55,.28)
        if kind=='hammer': g.cyl((x,y,D+z),(x,y,D+z+L),.012,6,'wood',tint=T); g.box((x,y,D+z+L),.030,.11,.032,'steel',.006)
        elif kind=='spanner': g.box((x,y,D+z+L/2),.010,.022,L,'steel'); [g.lathe((x-.006,y,D+q),(1,0,0),[(0,.026),(.012,.026)],8,'steel') for q in(z,z+L)]
        elif kind=='saw': g.plate(M4(np.stack([A(0,1,0),A(0,0,1),A(1,0,0)],1),(x,y-.03,D+z)),[(0,0),(.075,.0),(.10,L),(.055,L)],.004,'steel'); g.box((x,y+.045,D+z+L+.03),.022,.10,.07,'wood',.012,tint=T)
        elif kind=='driver': g.cyl((x,y,D+z),(x,y,D+z+L*.55),.005,5,'steel'); g.cyl((x,y,D+z+L*.55),(x,y,D+z+L),.015,7,'enam',tint=(.8,.2,.08))
    tool(.38,1.32,.30,'hammer'); tool(.45,1.24,.26,'spanner'); tool(.40,1.02,.18,'driver'); tool(1.46,1.12,.42,'saw'); tool(1.535,1.36,.22,'driver'); tool(1.50,.98,.10,'spanner')
    # vice at the near corner
    v=A(-1.40,1.42,D+h); g.lathe(v,(0,0,1),[(0,.075),(.02,.075),(.03,.045),(.06,.045)],10,'iron',tint=(.3,.55,.62)); g.box(v+A(-.02,0,.105),.11,.11,.10,'iron',.012,tint=(.45,.8,.9)); g.box(v+A(.075,0,.105),.045,.11,.10,'iron',.008,tint=(.45,.8,.9)); g.box(v+A(-.02,0,.160),.10,.115,.012,'steel'); g.box(v+A(.075,0,.160),.045,.115,.012,'steel'); g.cyl(v+A(.0,0,.085),v+A(.17,0,.085),.014,7,'steel'); g.cyl(v+A(.155,-.08,.085),v+A(.155,.08,.085),.007,5,'steel')
    # work in progress: a gear, a bolt cannon coil, a mug of pencils, blueprint, small lamp on a bent arm
    gear(g,(-1.55,.86,D+h+.004),.10,.028,11,'brass'); gear(g,(-1.42,.74,D+h+.004),.055,.022,8,'steel'); g.sheet(lambda u,v:(-1.84+.36*v,1.00+.46*u,D+h+.004+.012*max(0,u-.85)*6),3,1,'map',False,(1,1,1),fit=True,den=1.4)
    c=A(-1.80,.44,D+h); g.lathe(c,(0,0,1),[(0,.036),(.10,.038),(.10,.032),(.02,.032)],9,'enam',cap=(1,0),tint=(.85,.60,.2)); [g.cyl(c+A(0,0,.03),c+A(.025*math.cos(q),.025*math.sin(q),.17+.02*q%.03),.004,5,'enam',tint=t) for q,t in((0,(.8,.2,.1)),(2,(.9,.7,.2)),(4.2,(.2,.4,.5)))]
    b=A(-1.82,.62,D+h); g.lathe(b,(0,0,1),[(0,.065),(.015,.065),(.025,.02)],10,'brass'); g.hose([b+A(0,0,.02),b+A(-.02,-.02,.22),b+A(.05,.02,.36),b+A(.16,.06,.34)],.008,6,'brass',3); h_=b+A(.17,.065,.335); dl=nrm(A(.35,.15,-1)); g.lathe(h_-dl*.03,dl,[(0,.022),(.03,.03),(.10,.080),(.102,.074),(.04,.025)],dn(12,7),'enam',cap=(1,0),tint=(.10,.34,.30)); g.lathe(h_+dl*.03,dl,[(0,.02),(.03,.030),(.05,.018)],8,'glow',cap=(0,1))
def gear(g,c,r,t,n,mat,d=(0,0,1)):
    n=dn(n,7); P=[]
    for i in range(n):
        for q,k in((-.30,.80),(-.20,1.),(.20,1.),(.30,.80)): a=2*math.pi*(i+q)/n; P.append((math.cos(a)*r*k,math.sin(a)*r*k))
    g.plate(M4(basis(d),c),P,t,mat,skip='b'); g.lathe(A(*c),d,[(0,r*.34),(t*1.35,r*.34),(t*1.35,r*.18),(t*.9,r*.18),(t*.9,0)],8,mat,cap=(0,0))
# =====================================================================================================================
def seat(N):
    g=N('seat',(0,-.25,D),den=1.); O=A(0,-.25,D); T=(.66,.30,.15)
    # a tractor seat grown into an armchair: iron foot, one big spring, patched leather, a sheepskin
    g.lathe(O,(0,0,1),[(0,.20),(.02,.21),(.035,.19),(.05,.09),(.10,.065),(.16,.06)],dn(14,8),'iron'); T_=4; n=T_*dn(9,6); t=np.arange(n+1)/n; an=t*T_*2*math.pi; g.sweep(np.c_[np.cos(an)*.085,-.25+np.sin(an)*.085,D+.14+.16*t],circ(.013,dn(5,4)),mat='steel'); g.lathe(O+A(0,0,.29),(0,0,1),[(0,.12),(.015,.14),(.03,.14)],12,'iron')
    g.box((0,-.25,D+.335),.50,.46,.05,'wood',.01,tint=(.7,.45,.3)); g.box((0,-.265,D+.392),.50,.46,.11,'leath',.045,'-z',T)
    m=M4(rx(-6),(0,-.085,D+.68)); g.box(m,.50,.09,.60,'leath',.045,'',T); g.box(m@M4(None,(0,.048,0)),.46,.016,.56,'wood',.005,tint=(.62,.40,.27)); [g.box(m@M4(None,(0,-.046,q)),.40,.022,.13,'leath',.02,tint=(.72,.34,.17)) for q in(-.10,.05,.20)]
    for s in(1,-1): g.box(M4(None,(s*.275,-.24,D+.585)),.075,.40,.055,'leath',.024,tint=T); g.hose([(s*.275,-.40,D+.56),(s*.278,-.38,D+.42),(s*.255,-.32,D+.335)],.014,6,'iron',2); g.hose([(s*.275,-.08,D+.56),(s*.27,-.08,D+.45),(s*.25,-.10,D+.335)],.014,6,'iron',2)
    g.sheet(lambda u,v:(-.21+.42*u+.02*math.sin(v*9),(-.10-.36*(v-.45)/.55 if v>.45 else -.135+.055*(1-v/.45)-.012),(D+.462+.02*math.sin(u*8+v*5) if v>.45 else D+.47+.42*(1-v/.45))),7,8,'wool',False,(1.,.96,.88),den=1.2,flip=False)
    # the stand with the dials, in front of the knees
    g.box((0,-.775,D+.30),.62,.10,.60,'wood',.0,'-z',(.62,.42,.28)); g.box(M4(rx(-32),(0,-.755,D+.655)),.66,.20,.05,'wood',.008,'',(.85,.55,.34)); m=M4(rx(-32),(0,-.755,D+.655))
    for i,x in enumerate((-.21,0,.21)): c=ap(m,(x,-.0,.026)); d=m[:3,2]; g.lathe(c,d,[(0,.082),(.022,.082),(.030,.072)],dn(16,9),'brass',cap=(0,0)); cc=ap(m,(x,0,.050)); X,Y=m[:3,0],m[:3,1]; g.quad([cc+X*.070+Y*.070,cc-X*.070+Y*.070,cc-X*.070-Y*.070,cc+X*.070-Y*.070],'dial%d'%[1,2,3][i],fit=True,den=1.4)
    for s in(1,-1): g.box((s*.34,-.62,D+.20),.13,.22,.40,'iron',.012,'-z',den=1.); g.box((s*.34,-.62,D+.405),.10,.19,.012,'brass'); g.box((s*.34,-.62,D+.412),.028,.15,.004,'black',skip='-z')
    g.beam((-.30,-.70,D+.10),(.30,-.70,D+.10),.10,.03,'steel',up=(0,.4,1))
def levers(N):
    for s,n in((1,'lever_L'),(-1,'lever_R')):
        o=(s*.34,-.62,D+.42); g=N(n,o,den=.8); o=A(*o); g.lathe(o-A(.03,0,0),(1,0,0),[(0,.045),(.06,.045)],10,'steel'); g.hose([o,o+A(0,-.02,.20),o+A(0,.0,.36),o+A(0,.015,.44)],.013,7,'steel',2); g.lathe(o+A(0,.015,.43),(0,.03,1),[(0,.016),(.02,.022),(.08,.024),(.13,.020),(.14,.0)],dn(10,6),'wood',tint=(.80,.22,.10)); g.hose([o+A(0,-.018,.24),o+A(0,-.05,.30),o+A(0,-.025,.42)],.005,4,'brass',2)
def chest(N):
    x0,x1,y0,y1=-1.80,-1.08,2.20,3.16; h=.50; yc=(y0+y1)/2; W=(.80,.50,.32); L=y1-y0; w=x1-x0
    g=N('chest',(-1.45,2.70,D),den=1.35)
    for i in range(3):
        z=D+.06+(h-.06)*(i+.5)/3; t=(h-.06)/3; g.board((x1-.015,y0,z),(x1-.015,y1,z),t,.03,(1,0,0),'wood',W,.18,'-y-z+z'); g.board((x0+.015,y0,z),(x0+.015,y1,z),t,.03,(-1,0,0),'wood',W,.18,'-y-z+z')
        for y,s in((y0+.015,-1),(y1-.015,1)): g.board((x0+.03,y,z),(x1-.03,y,z),t,.03,(0,s,0),'wood',W,.18,'-y-z+z')
    # inside: cloth lining and things that show there is something in it
    zi=D+.27; g.quad([(x0+.03,y0+.03,zi),(x1-.03,y0+.03,zi),(x1-.03,y1-.03,zi),(x0+.03,y1-.03,zi)],'cloth',(.62,.16,.10))
    for a,b in(((x0+.03,y0+.03),(x0+.03,y1-.03)),((x0+.03,y1-.03),(x1-.03,y1-.03)),((x1-.03,y1-.03),(x1-.03,y0+.03)),((x1-.03,y0+.03),(x0+.03,y0+.03))): g.quad([(*a,zi),(*b,zi),(*b,D+h),(*a,D+h)],'cloth',(.62,.16,.10))
    gear(g,(-1.30,2.95,zi+.02),.09,.03,10,'brass',(.3,.1,1)); gear(g,(-1.58,2.42,zi+.02),.11,.03,12,'steel',(-.2,.3,1)); g.cyl((-1.40,2.45,zi+.04),(-1.22,2.75,zi+.06),.03,8,'steel'); g.cyl((-1.52,2.86,zi+.03),(-1.52,2.86,zi+.17),.05,10,'blue'); [g.lathe((-1.52,2.86,zi+q),(0,0,1),[(0,.058),(.03,.058)],10,'brass') for q in(.0,.15)]; g.box(M4(rz(24)@ry(14),(-1.32,2.56,zi+.09)),.16,.10,.05,'steel',.008)
    for x in(x0,x1):   # top rim
        g.box((x+(.012 if x==x0 else -.012),yc,D+h-.02),.036,L+.02,.045,'iron',.006)
    for y in(y0,y1): g.box(((x0+x1)/2,y+(.012 if y==y0 else -.012),D+h-.02),w,.036,.045,'iron',.006)
    for y in(y0+.10,yc,y1-.10): g.box((x1+.004,y,D+h/2),.014,.075,h-.02,'iron',.004,'-x'); g.box((x0-.004,y,D+h/2),.014,.075,h-.02,'iron',.0,'+x'); g.nuts([(x1+.011,y,D+q) for q in(.07,.19,.31,.43)],(1,0,0),.013,.010,'brass')
    for x in(x0,x1):
        for y in(y0,y1): g.box((x,y,D+.05),.09,.09,.10,'iron',.012,'-z'); g.box((x+(-.03 if x>-1.4 else .03),y+(.03 if y<2.7 else -.03),D+h-.05),.085,.085,.10,'iron',.01)
    for y,s in((y0,-1),(y1,1)): g.hose([(-1.56,y+s*.012,D+.34),(-1.555,y+s*.05,D+.27),(-1.44,y+s*.062,D+.25),(-1.325,y+s*.05,D+.27),(-1.32,y+s*.012,D+.34)],.014,6,'rope',2); [g.box((q,y+s*.008,D+.34),.05,.02,.06,'brass') for q in(-1.56,-1.32)]
    g.box((x1+.014,yc,D+h-.075),.022,.13,.13,'brass',.008,'-x'); g.box((x1+.028,yc,D+h-.085),.006,.018,.05,'black')
    # strap round the whole thing, tied to rings in the floor: the house walks
    for y in(y0+.25,): g.box((x1+.03,y,D+.012),.05,.06,.02,'iron')
    o=(x0,yc,D+h); g=N('lid',o,den=1.35); n=7; R=w/2; H_=.24; pr=lambda t: (x0+R-math.cos(t)*R,D+h+math.sin(t)**.85*H_)
    ts=np.linspace(0,math.pi,n+1); P=[pr(t) for t in ts]
    for (xa,za),(xb,zb) in zip(P,P[1:]):
        d=nrm(A(xb-xa,0,zb-za)); up=A(-d[2],0,d[0]); q=np.hypot(xb-xa,zb-za); c=A((xa+xb)/2,0,(za+zb)/2)-up*.0; g.board(c+A(0,y0,0),c+A(0,y1,0),q,.03,up,'wood',W,.20,'-x+x-y-z+z')
    V=[(x,z) for x,z in P]
    for y,s in((y0,-1),(y1,1)): g.plate(M4(np.stack([A(1,0,0),A(0,0,1),A(0,-1,0)],1),(0,y+.0 if s<0 else y,0)),[(x,z) for x,z in V],.0,'woodg',tint=(.52,.32,.2),skip='eb' if s<0 else 'et',den=1.2)
    Pi=[(x0+R+(x-x0-R)*.92,D+h+(z-D-h)*.88) for x,z in P]     # lining, with a picture pinned inside
    for (xa,za),(xb,zb) in zip(Pi,Pi[1:]): g.quad([(xb,y0+.02,zb),(xa,y0+.02,za),(xa,y1-.02,za),(xb,y1-.02,zb)],'cloth',(.62,.16,.10))
    for y,s in((y0+.02,1),(y1-.02,-1)): g.plate(M4(np.stack([A(1,0,0),A(0,0,1),A(0,-1,0)],1),(0,y,0)),Pi,.0,'cloth',tint=(.55,.14,.09),skip='eb' if s<0 else 'et')
    for x in(x0+.004,x1-.004): g.box((x,yc,D+h+.018),.034,L+.02,.036,'iron',.006)
    for y in(y0,y1): g.box(((x0+x1)/2,y,D+h+.018),w,.030,.036,'iron')
    for y in(y0+.10,yc,y1-.10): g.sweep([(pr(t)[0]-math.cos(t)*.012,y,pr(t)[1]+math.sin(t)*.012) for t in np.linspace(.05,math.pi-.05,dn(9,7))],[(-.038,-.007),(.038,-.007),(.038,.007),(-.038,.007)],N=[(-math.cos(t),0,math.sin(t)+.01) for t in np.linspace(.05,math.pi-.05,dn(9,7))],mat='iron'); g.nuts([(pr(t)[0]-math.cos(t)*.02,y,pr(t)[1]+math.sin(t)*.02) for t in(.7,1.57,2.44)],(0,0,1),.013,.010,'brass')
    g.box((x1+.014,yc,D+h+.03),.024,.075,.09,'brass',.006); g.cyl((x0-.012,yc-.30,D+h),(x0-.012,yc+.30,D+h),.014,7,'brass')
def lamp(N):
    o=(0,1.70,D+2.27); g=N('lamp',o,den=1.2); c=A(*o); g.hose([c,c-A(0,0,.05)],.006,5,'iron',1); s=1.35; t=c-A(0,0,.05); z=A(0,0,1)
    g.lathe(t-z*.11,z,[(0,.155),(.008,.160),(.030,.120),(.060,.060),(.085,.035),(.10,.030),(.11,.012)],dn(16,9),'enam',tint=(.10,.34,.30),cap=(0,1)); g.lathe(t-z*.112,z,[(0,.155),(.055,.055),(.056,0)],dn(16,9),'enam',cap=(0,0),tint=(1.,.95,.85),glow=.55); 
    p=g.P[-1]; p['F']=[f[::-1] for f in p['F']]; p['U0']=[u[::-1] for u in p['U0']]; p['U1']=[u[::-1] for u in p['U1']]
    g.lathe(t-z*.225,z,[(0,.045),(.02,.062),(.06,.064),(.10,.045),(.115,.034)],dn(12,7),'glow',cap=(0,0)); g.lathe(t-z*.275,z,[(0,.05),(.008,.085),(.035,.09),(.05,.06),(.055,.05)],dn(14,8),'brass')
    for i in range(3): a=i*2.094+.5; e=A(math.cos(a),math.sin(a),0); g.hose([t-z*.245+e*.085,t-z*.17+e*.092,t-z*.10+e*.10],.005,4,'brass',1,cap=False)
def ladders(N):
    for s,n in((1,'ladder_L'),(-1,'ladder_R')):
        x=s*2.05; o=A(x,4.30,D); g=N(n,o,den=.5); L=D-.15; y=4.375
        for q in(-.19,.19): g.hose([(x+q,4.31,D+.015),(x+q,4.36,D+.005),(x+q,y,D-.06),(x+q,y,D-L*.5),(x+q,y,D-L+.02)],.015,5,'rope',3); g.lathe((x+q,y,D-L),(0,0,1),[(0,.026),(.05,.026)],6,'iron')
        k=16
        for i in range(k): z=D-.26-i*(L-.36)/(k-1); g.cyl((x-.225,y,z),(x+.225,y,z),.021,dn(7,5),'wood',tint=jit(g,(.90,.66,.46),.15)); [g.lathe((x+q-.014,y,z),(1,0,0),[(0,.029),(.028,.029)],6,'steel',cap=(0,0)) for q in((-.19,.19) if not LO() else ())]
def flags(N):
    d=N('deck',den=.42)
    for s,n in((1,'flag'),(-1,'flag2')):
        x=s*2.365; y=4.265; top=D+3.45; tx,ty=x+s*.02,y+.02; d.hose([(x,y,D+.9),(x,y,D+2.),(tx,ty,top)],.018,6,'wood',2,tint=(.8,.55,.36)); d.ball((tx,ty,top+.02),.032,8,'brass',k_=5); [d.box((x,y,D+q),.10,.10,.035,'iron') for q in(.55,.84)]
        g=N(n,(tx,ty,top-.30),den=.5); L=1.32   # a swallow tail: the cloth's lower and upper halves run out to two points
        def f(u,v):
            e=abs(v-.5)*2; q=u*(1-.26*(1-e)); w=.52*(1-.30*q); return (tx+s*(.05*q+.055*q*math.sin(q*7+.5)),ty+.012+L*q,top-.05-.05*q-.16*q*q-v*w-(.52-w)*.35+.018*math.sin(q*9+v))
        g.sheet(f,9,4,'white',True,(1,1,1),th=.012); [d.lathe((tx,ty,top-z-.012),(0,0,1),[(0,.024),(.024,.024)],6,'brass',cap=(0,0)) for z in(.07,.54)]
