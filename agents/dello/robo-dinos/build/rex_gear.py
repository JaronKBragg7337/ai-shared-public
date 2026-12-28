# the seat, the ramp, the guns and everything that can be added, swapped or left off
from rex_limbs import *
PAD=(.16,.09,.055); ORG=(1,1,1)
def seat(g,m,bone,w=.52,mat='cloth',tint=PAD,h=.80):
    """a padded chair; m = where its base sits, x right, y back, z up"""
    k=dict(bone=bone)
    def b(x,y,z,sx,sy,sz,mt,c=.03,rot=None,tn=None): g.box(m@M4(rot,(x,y,z)),sx,sy,sz,mt,c,**(dict(bone=bone,tint=tn) if tn else k))
    b(0,0,.06,w*.8,.46,.05,'dark',.01); b(0,-.02,.13,w*.62,.50,.12,mat,.045,rx(5),tint)
    for s in(-1,1): b(s*w*.40,-.02,.155,w*.17,.52,.17,mat,.05,rx(5),tint); b(s*w*.40,.27,.52,w*.17,.15,h*.72,mat,.05,rx(-14),tint); b(s*(w*.5+.05),-.02,.33,.07,.40,.045,'dark',.012)
    for i in range(4): b(0,.235+.042*i,.27+.16*i,w*.60,.12,.145,mat,.04,rx(-14),tint)
    b(0,.40,.99,w*.52,.11,.19,mat,.045,rx(-8),tint); b(0,.40,.50,w*.95,.04,.95,'dark',.01,rx(-14))
def pod():
    g=FC; b='hips'; Z=3.05
    g.box(M4(None,(0,-1.86,Z-.04)),.80,1.46,.07,'dark',.015,bone=b)
    for i in range(9): g.box(M4(None,(0,-1.26-.155*i,Z+.003)),.74,.035,.016,'steel',.004,bone=b)
    for s in(-1,1): g.box(M4(None,(s*.395,-1.86,Z+.02)),.04,1.46,.06,'brass',.008,bone=b); g.box(M4(None,(s*.368,-1.86,Z+.035)),.014,1.30,.018,'glow2',.004,bone=b); g.beam((s*.24,-1.12,Z-.20),(s*.24,-2.45,Z-.09),.07,.10,'dark',bone=b)
    seat(g,M4(None,(0,-1.62,Z)),b)
    # roll bars, from the back wall to just over the seat. nothing hangs over the way in
    for s in(-1,1): g.hose([(s*.44,-1.13,Z+.10),(s*.49,-1.24,Z+.70),(s*.46,-1.36,Z+1.25),(s*.36,-1.50,Z+1.42)],.028,10,'steel',5,bone=b); g.hose([(s*.47,-1.32,Z+1.05),(s*.30,-1.20,Z+1.20),(s*.12,-1.13,Z+1.32)],.018,8,'steel',3,bone=b)
    g.cyl((-.37,-1.50,Z+1.42),(.37,-1.50,Z+1.42),.028,10,'steel',bone=b); g.box(M4(rx(20),(0,-1.52,Z+1.375)),.34,.09,.03,'glow2',.008,bone=b)
    # controls: two sticks on arms, three screens hung from the roll bar
    for s in(-1,1):
        g.box(M4(None,(s*.42,-1.92,Z+.44)),.12,.44,.06,'dark',.015,bone=b); g.beam((s*.45,-1.60,Z+.06),(s*.43,-1.86,Z+.42),.04,.05,'steel',bone=b); g.lathe((s*.42,-2.06,Z+.47),(0,-.16,1),[(0,.030),(.03,.034),(.05,.018),(.09,.018),(.10,.026),(.20,.030),(.22,.020)],12,'rubber',bone=b)
        for i in range(3): g.lathe((s*.42+s*(.03-.03*i),-1.84-.03*i,Z+.472),(0,0,1),[(0,.011),(.012,.010)],8,('glow','brass','glow2')[i],bone=b)
    # three screens on a post that swings out of the way when it opens
    d='dash'; g.lathe((.37,-2.36,Z-.02),(0,0,1),[(0,.055),(.05,.055),(.06,.036),(.80,.030),(.82,.042),(.90,.042),(.92,.02)],14,'dark',bone=d); g.beam((.37,-2.36,Z+.86),(-.27,-2.36,Z+.86),.045,.035,'steel',bone=d); g.hose([(.37,-2.34,Z+.30),(.40,-2.33,Z+.62),(.28,-2.33,Z+.84),(.02,-2.33,Z+.84)],.012,6,'rubber',4,bone=d)
    for x,a in((-.27,24),(0,0),(.27,-24)):
        m=M4(rz(a)@rx(-10),(x,-2.31-(.05 if x==0 else 0),Z+.955)); g.box(m,.26,.030,.17,'dark',.008,bone=d); q=ap(m,np.array([(-.116,.0185,-.071),(.116,.0185,-.071),(.116,.0185,.071),(-.116,.0185,.071)])); k=int(round(x/.27))+1; g.add(q,[(3,2,1,0)],'screen',uv=[[((2-k)/3,1),((3-k)/3,1),((3-k)/3,0),((2-k)/3,0)]],bone=d)
    # cables along the back wall
    for i,x in enumerate((-.30,-.22,.20,.28)): g.hose([(x,-1.16,Z+.15),(x*1.05,-1.19,Z+.6),(x*.9,-1.17,Z+1.15),(x*.5,-1.18,Z+1.55)],.014+.004*(i%2),6,'rubber',4,bone=b)
def ramp():
    g=FC; w=.72; y=-2.60; z0=3.03; L=1.20
    for bn,yy,face in(('ramp1',y,1),('ramp2',y-.075,-1)):
        g.box(M4(None,(0,yy,z0+L/2)),w,.035,L-.03,'dark',.006,bone=bn)
        for s in(-1,1): g.box(M4(None,(s*(w/2),yy,z0+L/2)),.045,.065,L-.02,'steel',.008,bone=bn); g.box(M4(None,(s*(w/2-.035),yy+face*.028,z0+L/2)),.012,.012,L-.10,'glow2',.002,bone=bn)
        for i in range(8): g.box(M4(None,(0,yy+face*.024,z0+.09+i*.146)),w-.14,.022,.030,'steel',.005,bone=bn)
    for s in(-1,1): g.cyl((s*.30,y,z0-.015),(s*.44,y,z0-.015),.034,12,'brass',bone='hips'); g.cyl((s*.30,y-.037,z0+L),(s*.44,y-.037,z0+L),.034,12,'brass',bone='ramp1')
    # legs that hold up each open half
    h=FL; c=P('strut1.L'); h.cyl(c+A(0,0,.16),c+A(0,0,-.30),.062,16,'dark',bone='strut1.L'); h.lathe(c+A(0,0,-.30),(0,0,-1),[(0,.072),(.05,.072),(.06,.05)],16,'steel',bone='strut1.L'); h.cyl(c+A(0,0,.62),c+A(0,0,-.40),.040,14,'chrome',bone='strut2.L'); [h.box(M4(None,c+A(.075,0,z)),.10,.13,.05,'steel',.008,bone='half.L') for z in(-.20,.08)]; h.lathe(c+A(0,0,-.44),(0,0,1),[(0,.12),(.02,.13),(.045,.12),(.07,.05)],16,'steel',bone='strut2.L')
# ---- guns: chunky glowing game cannons ----
def cannons():
    c=P('gun.L'); q=P('barrel.L'); g=piece('mount.L','half.L','guns')
    g.lathe(A(.66,-2.30,4.28),nrm(A(.75,0,.45)),[(0,.17),(.04,.17),(.06,.14),(.22,.12),(.24,.15),(.30,.15)],22,'steel',bone='half.L'); g.bolts(A(.66,-2.30,4.28)+nrm(A(.75,0,.45))*.04,A(.75,0,.45),.145,8,r=.012,bone='half.L'); g.beam(A(.84,-2.30,4.36),c+A(-.04,0,-.02),.16,.15,'dark',bone='half.L'); g.drum(c,(1,0,0),.13,.22,'steel',22,8,bone='half.L',cap2='brass')
    g=piece('gun.L','gun.L','guns'); X=q[0]; Z=q[2]
    body=[(-.42,-.17),(.30,-.19),(.48,-.10),(.48,.10),(.30,.17),(-.30,.19),(-.46,.08)]; g.plate(M4(np.stack([A(0,-1,0),A(0,0,1),A(-1,0,0)],1),(X+.15,-2.42,Z)),body,.30,'paint',.025,r=.03,tint=(.115,.12,.13)); 
    g.box(M4(None,(X,-2.18,Z+.18)),.20,.46,.07,'dark',.015); g.box(M4(None,(X+.165,-2.40,Z)),.03,.40,.16,'dark',.01)
    for i in range(6): g.box(M4(None,(X+.185,-2.56+.065*i,Z)),.012,.022,.13,'steel',.003)
    for i in range(5): g.box(M4(None,(X,-2.34+.075*i,Z+.225)),.17,.030,.06,'steel',.006)
    g.lathe(A(X,-2.88,Z),(0,1,0),[(0,.150),(.03,.165),(.16,.165),(.18,.140)],24,'steel'); g.bolts(A(X,-2.885,Z),(0,-1,0),.135,8,r=.010)
    g.lathe(A(X-.02,-2.10,Z-.24),(0,-1,0),[(0,.10),(.03,.13),(.40,.13),(.43,.10)],20,'dark'); g.lathe(A(X-.02,-2.18,Z-.24),(0,-1,0),[(0,.134),(.02,.138),(.04,.134)],20,'brass',cap=(0,0)); g.lathe(A(X-.02,-2.42,Z-.24),(0,-1,0),[(0,.134),(.02,.138),(.04,.134)],20,'brass',cap=(0,0))
    g.hose([A(X-.05,-2.0,Z-.05),A(X-.16,-1.86,Z-.10),A(.86,-2.02,4.34),A(.68,-2.12,4.30)],.030,8,'rubber',5,bone='gun.L',rib=3)
    e=A(X+.02,-2.72,Z+.20); g.box(M4(None,e),.10,.22,.09,'dark',.015); g.lathe(e+A(0,-.11,0),(0,-1,0),[(0,.036),(.02,.036),(.022,.028)],14,'steel',cap=(1,0)); g.lathe(e+A(0,-.125,0),(0,-1,0),[(0,.028),(.006,0)],14,'glow',cap=(0,0))
    g=piece('barrel.L','barrel.L','guns')
    for i in range(3):
        a=math.radians(90+120*i); o=A(math.cos(a)*.075,0,math.sin(a)*.075); s=A(X,-2.90,Z)+o; g.lathe(s,(0,-1,0),[(0,.044),(.70,.044),(.71,.056),(.80,.056),(.81,.048),(.96,.050),(1.00,.060),(1.08,.060),(1.08,.036),(1.00,.034)],16,'dark',cap=(1,0)); g.lathe(s+A(0,-1.0,0),(0,-1,0),[(0,.034),(.001,0)],12,'glow',cap=(0,0))
        for k in range(5): g.lathe(s+A(0,-.14-.10*k,0),(0,-1,0),[(0,.046),(.008,.058),(.030,.058),(.038,.046)],14,'brass',cap=(0,0))
    for y in(-3.02,-3.42,-3.72): g.lathe(A(X,y,Z),(0,-1,0),[(0,.128),(.01,.142),(.05,.142),(.06,.128)],22,'steel')
    g.lathe(A(X,-2.92,Z),(0,-1,0),[(0,.036),(.78,.036)],12,'glow',cap=(0,0))
def lamps():
    g=piece('lamps.L','half.L','lamps'); c=A(1.02,-2.52,4.62); g.lathe(A(.66,-2.30,4.28),nrm(A(.75,0,.45)),[(0,.17),(.04,.17),(.06,.12),(.20,.10)],22,'steel'); g.hose([A(.78,-2.30,4.34),A(.95,-2.32,4.45),c+A(0,.20,-.05)],.045,10,'steel',5)
    for i,(x,z) in enumerate(((0,0),(.0,.27),(.27,.0))): p=c+A(x,0,z); g.lathe(p+A(0,.13,0),(0,-1,0),[(0,.05),(.04,.10),(.16,.125),(.20,.13),(.22,.118)],20,'dark',cap=(1,0)); g.lathe(p+A(0,-.085,0),(0,-1,0),[(0,.118),(.004,0)],20,'glow2',cap=(0,0))
def fins():
    s=[(.10,.26),(.24,.30)]; ys=[.95,.62,.28,-.08,-.45,-.82]; 
    for i,y in enumerate(ys+[-1.45,-1.85,-2.25,-2.62,-2.95]):
        bn='hips' if y>-1.15 else 'half.L'; a=TORSO.s_y(y); p,n=grid(TORSO,a,.085); g=piece('fin_%s.L'%'abcdefghijk'[i],bn,'fins'); h=.20+.13*math.sin((i+1)/11*math.pi); q,_=grid(TORSO,min(1,a+.02),.085); d=nrm(q-p); u=nrm(n*.86+A(.18,0,0)); R=np.stack([d,u,np.cross(d,u)],1); g.plate(M4(R,p+n*.0),[(-.13,-.02),(.15,-.02),(.10,h*.35),(-.13,h),(-.17,h*.92)],.030,'steel',.008,bone=bn); g.box(M4(R,p+u*.02),.30,.06,.075,'dark',.012,bone=bn)
    for i in range(7):
        y=ty[i]+.18; a=TAIL.s_y(y); p,n=grid(TAIL,a,.02); g=piece('tfin_%s'%'abcdefg'[i],'tail%d'%(i+1),'fins',False); h=.22*(1-i/9); d=nrm(grid(TAIL,a-.02,.02)[0]-p); d=nrm(d*A(0,1,1)); u=nrm(np.cross(A(1,0,0),d)); u=u if u[2]>0 else -u; p=p*A(0,1,1); g.plate(M4(np.stack([d,u,np.cross(d,u)],1),p-np.cross(d,u)*.014),[(-.13,-.03),(.13,-.03),(.08,h*.3),(-.15,h),(-.19,h*.9)],.028,'steel',.007)
def horns():
    g=piece('horn.L','head.L','horns'); g.lathe(H(.30,.36,.42),nrm(HM[:3,:3]@A(.55,-.05,.8)),[(0,.115),(.05,.12),(.07,.10)],16,'dark',bone='head.L'); P_=[H(.31,.36,.44),H(.42,.40,.56),H(.52,.52,.68),H(.55,.70,.76),H(.53,.86,.80)]; an=np.arange(9)*2*math.pi/9; g.sweep(P_,[(math.cos(a)*.085,math.sin(a)*.085) for a in an],mat='steel',scale=[1.05,.92,.70,.40,.05],bone='head.L',tint=(.75,.68,.56)); 
    for t,s in((.0,1.12),(.32,1.0)): c=P_[0]+(P_[1]-P_[0])*t*2; g.lathe(c,P_[1]-P_[0],[(0,.09*s),(.01,.10*s),(.035,.10*s),(.045,.09*s)],14,'brass',cap=(0,0),bone='head.L')
def club():
    t=TEND; g=piece('club','tailtip','club',False); g.lathe(t+A(0,-.30,0),(0,1,0),[(0,.07),(.05,.10),(.30,.10),(.34,.14),(.42,.26),(.62,.34),(.82,.31),(.96,.18),(1.0,.08)],18,'dark'); 
    for i in range(6): a=i*math.pi/3; d=A(math.cos(a),0,math.sin(a)); g.lathe(t+A(0,.36,0)+d*.27,nrm(d+A(0,.15,0)),[(0,.10),(.05,.095),(.24,0)],7,'steel',tint=(.8,.78,.74))
    for y in(.12,.56): g.lathe(t+A(0,y,0),(0,1,0),[(0,.29),(.01,.335),(.05,.335),(.06,.29)],20,'brass',cap=(0,0))
def blade():
    t=TEND; g=piece('blade','tailtip','blade',False); g.lathe(t+A(0,-.30,0),(0,1,0),[(0,.07),(.05,.10),(.36,.10),(.40,.07)],16,'dark')
    m=M4(np.stack([A(0,1,0),A(0,0,1),A(1,0,0)],1),t+A(-.02,.02,0)); g.plate(m,[(-.10,-.05),(.28,-.10),(.62,-.40),(1.12,-.62),(.92,-.18),(1.02,.02),(.98,.30),(1.32,.92),(.66,.52),(.26,.12),(-.10,.06)],.040,'steel',.018,tint=(.85,.86,.88)); g.plate(m@M4(None,(0,0,-.02)),[(-.05,-.07),(.30,-.11),(.52,-.22),(.55,.28),(.28,.13),(-.05,.08)],.08,'dark',.012); g.bolts(t+A(.062,.30,.01),(1,0,0),.075,5,r=.014)
TOP=lambda y: float(TORSO.at(TORSO.s_y(y),.0)[2])
def person_mount(y,z): return M4(None,(0,y,z))
def saddle():
    g=piece('saddle','hips','saddle',False); b='hips'; z=TOP(.0)+.05
    # blanket and girth straps that follow the back
    for a0,a1,m,ins,t1 in((TORSO.s_y(.62),TORSO.s_y(-.92),'cloth',-.045,.50),):
        for sg in(1,-1):
            aa=np.linspace(a0,a1,12); bb=np.linspace(0,t1*.78,10); u,v=np.meshgrid(aa,bb,indexing='ij'); Q=TORSO.at(u,v)+TORSO.nat(u,v)*.055; Q[...,0]*=sg; V=Q.reshape(-1,3); F=[(i*10+k,(i+1)*10+k,(i+1)*10+k+1,i*10+k+1) for i in range(11) for k in range(9)]; n=np.cross(V[F[0][1]]-V[F[0][0]],V[F[0][3]]-V[F[0][0]]); F=F if n[2]>0 else [f[::-1] for f in F]; g.add(V,F,'cloth',tint=(.09,.16,.17)); g.add(V-A(0,0,.012),[f[::-1] for f in F],'cloth',tint=(.05,.09,.10))
            e=[TORSO.at(a,t1*.78)*A(sg,1,1)+TORSO.nat(a,t1*.78)*A(sg,1,1)*.055 for a in aa]; g.sweep(e,[(-.02,-.008),(.02,-.008),(.02,.012),(-.02,.012)],N=[TORSO.nat(a,t1*.78)*A(sg,1,1) for a in aa],mat='brass')
    for y in(.36,-.62):
        a=TORSO.s_y(y); bb=np.linspace(0,1,26)
        for sg in(1,-1): g.sweep([TORSO.at(a,q)*A(sg,1,1)+TORSO.nat(a,q)*A(sg,1,1)*.075 for q in bb],[(-.045,-.008),(.045,-.008),(.045,.010),(-.045,.010)],N=[TORSO.nat(a,q)*A(sg,1,1) for q in bb],mat='cloth',tint=(.15,.075,.035))
        p,n=grid(TORSO,a,.52); 
        for sg in(1,-1): g.box(M4(basis(n*A(sg,1,1),(0,1,0)),(p+n*.095)*A(sg,1,1)),.10,.12,.02,'brass',.006)
    # frame, seat, grab bar, stirrups
    for sg in(1,-1): g.hose([(sg*.24,-.80,z+.02),(sg*.25,-.62,z+.14),(sg*.25,.0,z+.15),(sg*.25,.40,z+.12),(sg*.22,.56,z+.02)],.024,10,'steel',4)
    for y in(-.55,-.1,.35): g.cyl((-.25,y,z+.14),(.25,y,z+.14),.018,8,'steel')
    prof=[(-.62,.30),(-.50,.26),(-.25,.20),(.05,.20),(.25,.27),(.42,.44),(.50,.52)]; P_=[(0,y,z+q) for y,q in prof]; g.sweep(P_,[(-.23,-.05),(-.12,-.02),(.12,-.02),(.23,-.05),(.25,-.09),(.13,-.075),(-.13,-.075),(-.25,-.09)],N=[(0,-.2,1)]*7,mat='cloth',tint=(.20,.095,.045),scale=[.55,.8,1,1.05,1.05,.95,.75])
    g.hose([(-.20,-.66,z+.16),(-.21,-.78,z+.46),(-.12,-.84,z+.60),(.12,-.84,z+.60),(.21,-.78,z+.46),(.20,-.66,z+.16)],.022,10,'steel',5); g.cyl((-.11,-.84,z+.60),(.11,-.84,z+.60),.030,12,'rubber')
    for sg in(1,-1):
        c=A(sg*.60,-.42,z-.44); g.sweep([(sg*.27,-.20,z+.14),(sg*.44,-.30,z-.02),(sg*.58,-.40,z-.26),(sg*.60,-.42,z-.33)],[(-.022,-.005),(.022,-.005),(.022,.005),(-.022,.005)],N=[(sg,0,.6)]*4,mat='cloth',tint=(.15,.075,.035)); g.hose([c+A(0,0,.11),c+A(0,.075,.05),c+A(0,.07,-.05),c+A(0,-.07,-.05),c+A(0,-.075,.05),c+A(0,0,.11)],.013,8,'steel',4); g.box(M4(None,c+A(0,0,-.055)),.11,.15,.022,'steel',.006)
    g.lathe((.27,.52,z+.05),(0,0,1),[(0,.05),(.02,.055),(.30,.055),(.33,.04)],14,'brass'); g.lathe((-.24,.55,z+.06),(0,1,0),[(0,.07),(.02,.085),(.02,.085),(.36,.085),(.38,.07)],14,'cloth',tint=(.10,.13,.08))
def carriage():
    g=piece('carriage','hips','carriage',False); z=TOP(-.45)+.30; W=1.10; Y0,Y1=-1.45,1.25; yc=(Y0+Y1)/2; Lx=2*W
    # springs and feet onto the back
    for y in(-.92,.60):
        for sg in(1,-1):
            p,n=grid(TORSO,TORSO.s_y(y),.16); p=p*A(sg,1,1); n=n*A(sg,1,1); g.lathe(p-n*.02,n,[(0,.12),(.05,.12),(.07,.08)],16,'dark'); q=A(sg*.62,y,z-.04); g.cyl(p+n*.04,q,.045,12,'dark'); u=q-(p+n*.04); L=np.linalg.norm(u); u/=L; B=basis(u); N_t=46; g.sweep([p+n*.04+u*(L*(.12+.74*i/N_t))+B[:,0]*math.cos(i*.78)*.085+B[:,1]*math.sin(i*.78)*.085 for i in range(N_t+1)],[(math.cos(a)*.016,math.sin(a)*.016) for a in np.arange(6)*math.pi/3],mat='steel',up=u)
    for y in(-.92,.60):
        a=TORSO.s_y(y+.12); bb=np.linspace(.1,1,24)
        for sg in(1,-1): g.sweep([TORSO.at(a,q)*A(sg,1,1)+TORSO.nat(a,q)*A(sg,1,1)*.070 for q in bb],[(-.055,-.008),(.055,-.008),(.055,.010),(-.055,.010)],N=[TORSO.nat(a,q)*A(sg,1,1) for q in bb],mat='cloth',tint=(.15,.075,.035))
    # deck
    for x in(-.78,-.26,.26,.78): g.beam((x,Y0,z),(x,Y1,z),.08,.09,'dark')
    for y in(Y0+.05,yc,Y1-.05): g.beam((-W,y,z-.02),(W,y,z-.02),.09,.08,'dark')
    n=15; dy=(Y1-Y0)/n
    for i in range(n): c=.75+.5*g.rng.random(); g.box(M4(None,(0,Y0+dy*(i+.5),z+.065)),Lx,dy-.012,.035,'wood',.006,tint=(c,c*.97,c*.93))
    for sg in(1,-1): g.box(M4(None,(sg*W,yc,z+.03)),.05,Y1-Y0+.06,.13,'steel',.01)
    for y in(Y0,Y1): g.box(M4(None,(0,y,z+.03)),Lx+.06,.05,.13,'steel',.01)
    zd=z+.085; H_=.82; HR=2.02
    # sides: posts, planked panels, rails. a gap on the left for getting in
    def wall(a,b,gate=False):
        a=A(*a,0); b=A(*b,0); d=b-a; L=np.linalg.norm(d); d/=L; nn=A(-d[1],d[0],0); m=lambda t,h:a+d*t+A(0,0,zd+h)
        for t in np.linspace(0,L,max(2,int(L/.75)+1)): g.beam(m(t,0),m(t,H_),.05,.05,'dark',up=d)
        if not gate:
            for h in(.12,.29,.46): c=.7+.45*g.rng.random(); g.beam(m(.03,h),m(L-.03,h),.15,.025,'wood',up=nn,tint=(c,c*.97,c*.92))
            g.hose([m(0,.66),m(L/2,.66),m(L,.66)],.014,8,'steel',3)
        g.hose([m(0,H_),m(L/2,H_),m(L,H_)],.026,10,'brass',3)
    wall((-W,Y0),(-W,Y1)); wall((W,Y1),(W,.15)); wall((W,-.55),(W,Y0)); wall((W,Y0),(-W,Y0)); wall((-W,Y1),(W,Y1))
    # roof on four corner posts, cloth with a scalloped edge
    cs=[(-W,Y0),(W,Y0),(W,Y1),(-W,Y1)]
    for x,y in cs: g.lathe((x,y,zd),(0,0,1),[(0,.05),(.05,.05),(.06,.034),(H_,.034),(H_+.02,.045),(H_+.06,.045),(H_+.08,.030),(HR,.030)],12,'steel')
    nx,ny=17,21; V=[]
    for i in range(nx):
        for k in range(ny): x=-1+2*i/(nx-1); y=-1+2*k/(ny-1); V.append((x*(W+.16),yc+y*((Y1-Y0)/2+.18),zd+HR+.30*(1-abs(x)**2.2)*(1-.25*abs(y)**2)-.035*(math.sin((y+1)*3*math.pi)**2)*abs(x)))
    F=[(i*ny+k,(i+1)*ny+k,(i+1)*ny+k+1,i*ny+k+1) for i in range(nx-1) for k in range(ny-1)]; CL=(.42,.10,.05); CR=(.62,.52,.36)
    for off,fl in((0,0),(-.015,1)):
        for (i,k),f in zip([(i,k) for i in range(nx-1) for k in range(ny-1)],F): pass
        g2=[F[j] if not fl else F[j][::-1] for j in range(len(F))]; A1=[g2[j] for j in range(len(F)) if (j%(ny-1))//2%2==0]; A2=[g2[j] for j in range(len(F)) if (j%(ny-1))//2%2]; Vq=np.array(V)+A(0,0,off); g.add(Vq,A1,'cloth',tint=CL); g.add(Vq,A2,'cloth',tint=CR)
    ed=[V[k] for k in range(ny)]+[V[i*ny+ny-1] for i in range(1,nx)]+[V[(nx-1)*ny+k] for k in range(ny-2,-1,-1)]+[V[i*ny] for i in range(nx-2,-1,-1)]
    for i in range(len(ed)-1):
        a,b=A(*ed[i]),A(*ed[i+1]); q=[a,b]+[a+(b-a)*t-A(0,0,.10+.07*math.sin(math.pi*t)) for t in(1,.75,.5,.25,0)]; t=CL if (i//2)%2==0 else CR; o=nrm(np.cross(b-a,(0,0,1)))*.006; g.add(np.array(q)+o,[tuple(range(7))],'cloth',tint=t); g.add(np.array(q)-o,[tuple(range(7))[::-1]],'cloth',tint=t)
    g.hose([A(*p)-A(0,0,.02) for p in ed[::4]],.020,8,'steel',4)
    for i in (0,4,8,12,16): g.hose([A(*V[i*ny+k])-A(0,0,.03) for k in range(0,ny,5)],.012,6,'steel',3)
    # benches, lantern, ladder
    for y,ry in((Y1-.34,0),(Y0+.62,0)):
        g.box(M4(None,(-.05,y,zd+.42)),1.7,.42,.05,'wood',.01); g.box(M4(None,(-.05,y,zd+.475)),1.62,.40,.07,'cloth',.03,tint=(.10,.17,.18))
        for x in(-.80,-.05,.70): g.box(M4(None,(x,y,zd+.20)),.05,.34,.40,'dark',.008)
    g.box(M4(None,(-.05,Y1-.09,zd+.74)),1.62,.07,.40,'cloth',.03,tint=(.10,.17,.18))
    for y in(Y0+.15,Y1-.2): c=A(0,y,zd+HR-.02); g.cyl(c,c+A(0,0,.20),.007,6,'steel'); g.lathe(c-A(0,0,.20),(0,0,1),[(0,.05),(.02,.07),(.03,.06)],10,'brass'); g.lathe(c-A(0,0,.17),(0,0,1),[(0,.052),(.12,.052)],10,'glow',cap=(0,0)); g.lathe(c-A(0,0,.05),(0,0,1),[(0,.075),(.05,.03),(.06,.012)],10,'brass')
    x=W+.05
    for sg in(-.45,.05): g.hose([(x,sg,zd+.02),(x+.10,sg,zd-.4),(x+.17,sg,zd-1.3),(x+.16,sg,zd-1.9)],.016,6,'cloth',4,tint=(.35,.24,.12))
    for i in range(7): t=.10+i*.28; xx=x+np.interp(t,[0,.4,1.3,1.9],[.0,.10,.17,.16]); g.cyl((xx,-.48,zd-t),(xx,.08,zd-t),.018,8,'wood')
def cargo():
    g=piece('cargo','hips','cargo',False); z=TOP(-.1)+.14
    for x in(-.42,.42): g.beam((x,-1.0,z),(x,1.0,z),.07,.07,'dark')
    for y in(-.85,0,.85): g.beam((-.62,y,z+.02),(.62,y,z+.02),.07,.06,'steel')
    for y in(-.85,.85):
        for sg in(1,-1): p,n=grid(TORSO,TORSO.s_y(y*.8),.10); g.cyl(p*A(sg,1,1),(sg*.42,y,z),.035,10,'dark')
    def crate(x,y,zz,sx,sy,sz,t,m='paint'):
        g.box(M4(None,(x,y,zz+sz/2)),sx,sy,sz,m,.025,tint=t)
        for s in(-1,1):
            for q in(-1,1): g.box(M4(None,(x+s*(sx/2-.02),y+q*(sy/2-.02),zz+sz/2)),.065,.065,sz+.02,'steel',.008)
        g.box(M4(None,(x,y-sy/2-.008,zz+sz*.62)),.18,.02,.05,'dark',.006); g.box(M4(None,(x,y+sy/2+.008,zz+sz*.62)),.18,.02,.05,'dark',.006)
    crate(-.30,-.55,z+.05,.62,.78,.50,(.75,.80,.55)); crate(.34,-.52,z+.05,.56,.80,.62,(.95,.95,.95)); crate(.02,.42,z+.05,1.10,.72,.46,(.55,.65,.72)); crate(-.18,.40,z+.52,.60,.58,.36,(.9,.55,.3))
    for x in(.30,.50): g.lathe((x*1.0,.16,z+.62),(0,1,0),[(0,.07),(.03,.10),(.52,.10),(.55,.07)],14,'brass')
    for y in(-.55,.42):
        P_=[(-.66,y,z+.04),(-.64,y,z+.60 if y<0 else z+.52),(-.40,y,z+.62 if y<0 else z+.90),(.10,y,z+.70 if y<0 else z+.92),(.62,y,z+.66 if y<0 else z+.54),(.66,y,z+.04)]; g.sweep(P_,[(-.03,-.004),(.03,-.004),(.03,.006),(-.03,.006)],N=[(-1,0,0),(-1,0,.5),(-.3,0,1),(.2,0,1),(1,0,.6),(1,0,0)],mat='cloth',tint=(.75,.35,.05))
def writing():
    G={g.name:g for g,_,_,_ in PIECES}; D_=lambda nm,cage,a,b,w,h,cell,rot=0.,lift=.02: decal(G[nm],cage,a,b,w,h,cell,rot,lift+.0035,bone=G[nm].bone)
    D_('back_c.L',TORSO,.300,.22,.72,.161,'hb',0,.040); D_('back_a.L',TORSO,.13,.24,.42,.033,'fw',0,.010); D_('thigh_c.L',THIGH,.33,.455,.40,.324,'01',96,.05); D_('side_b.L',TORSO,SPL+.075,.50,.46,.036,'ser',0,.008); D_('side_c.L',TORSO,.725,.56,.26,.104,'open',0,.02)
    for b in(.17,.33): D_('shoulder_a.L',TORSO,SPL+.020,b,.42,.032,'haz',90,.018)
    for b in(.50,.62): D_('side_b.L',TORSO,SPL+.020,b,.36,.032,'haz',90,.008)
    D_('belly_b.L',TORSO,SPL+.020,.80,.42,.032,'haz',90,.0); D_('back_b.L',TORSO,SPL-.022,.38,.24,.030,'haz',90,.012); D_('side_a.L',TORSO,SPL-.022,.69,.44,.032,'haz',90,0.); D_('side_a.L',TORSO,.40,.72,.26,.12,'lift',0,0.); D_('belly_b.L',TORSO,.55,.79,.32,.091,'keep',0,0.)
    D_('shoulder_b.L',TORSO,.75,.30,.30,.09,'tally',0,.026); D_('neck_b.L',NECK,.235,.36,.15,.125,'heart',20,.036); D_('shin_a.L',SHIN,.38,.40,.20,.08,'nostep',90,.028); D_('side_c.L',TORSO,.675,.60,.10,.10,'ring',0,.02)
