# four strong legs: forged side plates, round housings, rams, hoofed toes, armour outside
from trike_head import *
X_=A(1,0,0)
def ch_(nm,cage,pts,bone,group,**k): p=piece(nm,bone,group); panel(p,cage,pts,nm,bone=bone,**{**dict(step=.12),**k}); return p
def sideplates(g,a,b,bone,h0,h1,x=(-.12,.085),th=.045,holes=((.30,.062),(.56,.050)),e0=.10,e1=.05):
    """two forged plates from joint to joint, tied by bars"""
    d=nrm(b-a); L=np.linalg.norm(b-a); y=nrm(np.cross(X_,d)); R=np.stack([d,y,nrm(np.cross(d,y))],1)
    if kit.DET<1: x=(x[0],x[1]); [g.beam(a+d*e0+R[:,2]*(q+th/2),b-d*e1*0+R[:,2]*(q+th/2),(h0+h1)*.95,th,'dark',up=X_,bone=bone) for q in x]; return d,L
    for q in x: g.plate(M4(R,a)@M4(None,(0,0,q)),[(e0,-h0),(L*.5,-(h0+h1)*.44),(L-e1,-h1),(L-e1,h1),(L*.5,(h0+h1)*.47),(e0,h0*1.1)],th,'dark',.008,holes=[[(L*t+math.cos(k)*r,math.sin(k)*r) for k in np.arange(dn(12,6))*2*math.pi/dn(12,6)] for t,r in holes],bone=bone,r=.03)
    for t in(.2,.43,.70): c=a+d*L*t; g.cyl(c+R[:,2]*(x[0]+.01),c+R[:,2]*(x[1]+.035),.032,8,'steel',bone=bone)
    return d,L
def hoof(p0,d,l,wd,bone,home,group,nm,auto,big=1.):
    """one blunt toe: knuckle, block, rubber sole, a round steel nail, a small armour cap. p0 = its joint, on the ground side z=0"""
    g=FL; s=A(-d[1],d[0],0); s=s if s[0]>0 else -s; Rm=np.stack([s,nrm(np.cross(A(0,0,1),s)),A(0,0,1)],1); f=1 if Rm[:,1]@d>0 else -1
    kw=wd*1.7; r_=.095*big; g.lathe(p0-s*kw/2,s,[(0,r_*.75),(kw*.08,r_),(kw*.92,r_),(kw,r_*.75)] if kit.DET<1 else [(0,r_*.55),(.004,r_*.86),(kw*.10,r_*.97),(kw*.24,r_*.97),(kw*.27,r_*.84),(kw*.36,r_*.84),(kw*.39,r_),(kw*.61,r_),(kw*.64,r_*.84),(kw*.73,r_*.84),(kw*.76,r_*.97),(kw*.90,r_*.97),(kw-.004,r_*.86),(kw,r_*.55)],16,'steel',bone=home); c=p0*A(1,1,0)
    g.box(M4(Rm,c+d*l*.42+A(0,0,.105*big)),wd*1.55,l*.95,.13*big,'dark',.022,bone=bone); g.box(M4(Rm,c+d*l*.44+A(0,0,.028)),wd*1.75,l*1.0,.056,'rubber',.018,bone=bone)
    pr=[(.62,1.0,.155),(.80,1.04,.140),(.96,.98,.112),(1.08,.80,.070),(1.13,.62,.030)]; V=[]; n=dn(9,6); pr=pr if kit.DET>=1 else pr[0:1]+pr[2:]
    for t,w,h in pr:
        for k in range(n): a=math.pi*k/(n-1); V.append(c+d*l*t+s*math.cos(a)*wd*w+A(0,0,.004+h*big*(math.sin(a)**.62)))
    F=[(i*n+k,(i+1)*n+k,(i+1)*n+k+1,i*n+k+1) for i in range(len(pr)-1) for k in range(n-1)]+[tuple((len(pr)-1)*n+k for k in range(n))]; V=np.array(V); q=F[n//2]; nn=np.cross(V[q[1]]-V[q[0]],V[q[3]]-V[q[0]]); F=F if nn[2]>0 else [f_[::-1] for f_ in F]; F.append(tuple(i*n for i in range(len(pr)))+tuple(i*n+n-1 for i in range(len(pr)-1,-1,-1))); g.add(V,F,'steel',bone=bone,tint=BONE)
    W=wd*1.02; cp=Surf(lambda a,b: c+d*((a*.80-.12)*l)[...,None]+s*(np.cos(math.pi*b)*W*(1-.06*a))[...,None]+A(0,0,1)*(.050+(.150+.035*np.sin(math.pi*np.clip(a*1.1,0,1)))*big*np.sin(math.pi*b)**.55)[...,None],A(0,0,1),24,24); q=piece(nm,bone,group); panel(q,cp,[(.0,.07),(.86,.07),(1.0,.35),(1.0,.65),(.86,.93),(.0,.93),(.07,.5)],nm,bone=bone,thick=.020,ch=.006,feat=dict(auto=auto),step=.10,r=.02)
def backleg():
    g=FL; H0=P('femur.L')
    # hip: shaft and drum
    g.cyl(A(.62,1.30,2.30),A(1.02,1.30,2.30),.19,24,'dark',bone='hips'); g.drum(H0+A(.02,0,0),X_,.29,.34,'steel',26,10,bone='femur.L',cap2='brass')
    dF,L=sideplates(g,H0,K_,'femur.L',.18,.14); g.drum(K_,X_,.200,.32,'steel',22,8,bone='femur.L',cap2='brass')
    dS=nrm(A_-K_); L2=np.linalg.norm(A_-K_); g.fork(K_,dS,X_,.155,.38,.33,.045,'dark',bone='tibia.L'); g.sweep([K_+dS*L2*t for t in(.14,.3,.5,.7,.86)],[(-.10,-.085),(.10,-.085),(.115,0),(.075,.10),(-.075,.10),(-.115,0)],mat='dark',bone='tibia.L',N=[(0,-1,.6)]*5,scale=[1.25,1.08,.95,.90,1.0]); g.drum(A_,X_,.140,.28,'steel',18,7,bone='tibia.L',cap2='brass')
    dM=nrm(T_-A_); L3=np.linalg.norm(T_-A_); g.fork(A_,dM,X_,.115,.26,.29,.038,'dark',bone='meta.L'); g.cyl(A_+dM*.12,T_-dM*.02,.105,16,'dark',bone='meta.L',r2=.13)
    for k in(.42,.66): g.lathe(A_+dM*L3*k,dM,[(0,.115),(.008,.145),(.030,.145),(.038,.115)],16,'steel',cap=(0,0),bone='meta.L')
    hl=A_+A(0,.20,.05); g.beam(A_+A(0,.05,0),hl,.16,.10,'steel',up=X_,bone='meta.L')
    piston(g,'pl1.L',A(.70,1.98,2.36),'hips',K_+dS*.36+A(0,.27,.02),'tibia.L',.066)
    for i,x in enumerate((-.085,.085)): piston(g,'pl%d.L'%(2+i),K_+dS*.20+A(x,.29,.02),'tibia.L',hl+A(x*.8,0,0),'meta.L',.044)
    piston(g,'pl4.L',H0+dF*.40+A(0,-.38,.22),'femur.L',K_+dS*.20+A(0,-.26,-.04),'tibia.L',.052)
    g.hose([A(.62,1.72,2.20),A(.72,1.70,1.92),H0+dF*.72+A(-.17,.30,0),K_+A(-.20,.18,.05),K_+dS*.35+A(-.15,.16,0),A_+A(-.16,.06,.04),A_+dM*.30+A(-.13,.10,0)],.024,7,bones=['hips','femur.L','femur.L','femur.L','tibia.L','tibia.L','meta.L'])
    g.hose([A(.60,.92,1.90),H0+dF*.55+A(-.21,-.20,0),K_+A(-.22,-.05,.02),K_+dS*.4+A(-.17,-.02,0),A_+A(-.17,-.03,.05)],.019,7,'brass',bones=['hips','femur.L','femur.L','tibia.L','tibia.L'])
    # armour. going round: 0 inside, .25 front, .5 outside, .75 back
    ch_('thigh_a.L',THIGH,[(.03,.30),(.16,.215),(.46,.22),(.56,.36),(.545,.50),(.47,.62),(.22,.74),(.03,.66)],'femur.L','thighs',lift=.02,thick=.045,feat=dict(auto=80,hatch=[(.40,.55,.30,.22)],vent=[(.80,.45,.26,.18,6,0)]),r=.07)
    ch_('thigh_c.L',THIGH,[(.10,.37),(.22,.30),(.40,.32),(.46,.47),(.39,.585),(.18,.63),(.08,.52)],'femur.L','thighs',lift=.055,thick=.034,feat=dict(auto=88),r=.06)
    ch_('thigh_b.L',THIGH,[(.575,.36),(.48,.215),(.66,.20),(.90,.27),(.935,.50),(.90,.66),(.58,.745),(.49,.63),(.56,.50)],'femur.L','thighs',lift=(.0,.022),thick=.038,feat=dict(auto=81))
    ch_('knee.L',SHIN,[(-.02,.20),(.10,.17),(.17,.30),(.17,.62),(.07,.68),(-.02,.64)],'tibia.L','shins',lift=.080,thick=.038,feat=dict(auto=82),r=.05)
    ch_('shin_a.L',SHIN,[(.19,.16),(.66,.18),(.86,.25),(.86,.50),(.66,.58),(.19,.62)],'tibia.L','shins',lift=(.030,.020),feat=dict(auto=83,vent=[(.32,.70,.20,.10,4,0)]))
    ch_('calf.L',SHIN,[(.21,.645),(.64,.605),(.76,.70),(.64,.84),(.26,.86)],'tibia.L','shins',lift=.03,feat=dict(auto=84))
    ch_('ankle.L',META,[(.12,.14),(.86,.10),(.98,.30),(.98,.52),(.86,.68),(.14,.64),(.04,.38)],'meta.L','feet',lift=(.050,.034),feat=dict(auto=85),r=.05)
    c=T_*A(1,1,0); g.lathe(c+A(0,.03,.0),A(0,0,1),[(0,.255),(.02,.275),(.075,.275),(.10,.25)],22,'rubber',bone='foot.L',up=(0,1,0)); g.lathe(c+A(0,.03,.10),A(0,0,1),[(0,.255),(.06,.235),(.14,.17),(.17,.13)],22,'dark',bone='foot.L',up=(0,1,0)); g.lathe(c+A(0,.03,.115),A(0,0,1),[(0,.258),(.008,.262),(.022,.256)],22,'steel',cap=(0,0),bone='foot.L',up=(0,1,0)); g.drum(T_,X_,.135,.30,'steel',18,0,bone='meta.L')
    for k,(a,l,w) in enumerate(((0,.34,.120),(-32,.31,.108),(32,.31,.108))): d=rz(a)@A(0,-1,0); hoof(J['toe%d.L'%(k+1)][1],d,l,w,'toe%d.L'%(k+1),'foot.L','feet','toe_%s.L'%'abc'[k],86+k)
def foreleg():
    g=FL; dU=nrm(E_-S_); dA=nrm(W_-E_); L2=np.linalg.norm(W_-E_); sc='scap.L'
    # shoulder: the blade's arm comes down inside and carries the joint
    p,n=grid(TORSO,ay(-1.30),.34); g.sweep([p+n*.045,A(.93,-1.36,2.12),S_+A(-.13,.02,.12),S_+A(-.13,0,0)],[(-.12,-.030),(.12,-.030),(.12,.030),(-.12,.030)],N=[n,(1,0,0),(1,0,0),(1,0,0)],mat='dark',bone=sc,scale=[.8,1.05,1,.9]); g.drum(S_,X_,.215,.30,'steel',22,8,bone=sc,cap2='brass'); g.cyl(S_-X_*.20,S_-X_*.12,.12,18,'dark',bone=sc)
    sideplates(g,S_,E_,'humer.L',.15,.12,x=(-.115,.075),holes=((.34,.052),(.60,.042))); g.drum(E_,X_,.165,.28,'steel',20,8,bone='humer.L',cap2='brass')
    g.fork(E_,dA,X_,.130,.30,.29,.040,'dark',bone='radius.L'); g.sweep([E_+dA*L2*t for t in(.14,.32,.52,.72,.88)],[(-.09,-.075),(.09,-.075),(.105,0),(.07,.09),(-.07,.09),(-.105,0)],mat='dark',bone='radius.L',N=[(0,-1,.3)]*5,scale=[1.22,1.05,.95,.92,1.0]); g.drum(W_,X_,.125,.26,'steel',18,7,bone='radius.L',cap2='brass')
    ol=E_+A(0,.19,.10); g.beam(E_+A(0,.04,.0),ol,.15,.10,'steel',up=X_,bone='radius.L')
    for i,x in enumerate((-.07,.07)): piston(g,'pf%d.L'%(1+i),A(.96+x,-1.12,2.10),sc,ol+A(x*.9,0,0),'radius.L',.044)
    g.beam(A(.90,-1.30,2.14),A(.96,-1.10,2.11),.20,.08,'dark',bone=sc)
    q,qn=grid(TORSO,ay(-1.88),.66); g.box(M4(basis(qn,(0,1,0)),q-qn*.01),.15,.15,.08,'steel',.012,bone='chest'); piston(g,'pf3.L',q+qn*.05,'chest',S_+dU*.40+A(-.03,-.28,.02),'humer.L',.050)
    piston(g,'pf4.L',E_+dA*.24+A(-.175,-.03,.0),'radius.L',W_+A(-.185,-.05,-.17),'hand.L',.032)
    g.hose([A(.84,-1.05,1.96),S_+dU*.45+A(-.17,.24,0),E_+A(-.19,.12,.02),E_+dA*.35+A(-.14,.15,0),W_+A(-.15,.05,.03),W_+A(-.13,.05,-.16)],.022,7,bones=['chest','humer.L','humer.L','radius.L','radius.L','hand.L'])
    # hand: a short round column over a pad
    c=A(FT[0],-1.44,0); dH=nrm(c+A(0,0,.12)-W_); g.fork(W_,dH,X_,.10,.20,.27,.034,'dark',bone='hand.L'); g.cyl(W_+dH*.09,c+A(0,0,.10),.100,16,'dark',bone='hand.L',r2=.135); g.lathe(W_+dH*.20,dH,[(0,.105),(.008,.140),(.030,.140),(.038,.105)],16,'steel',cap=(0,0),bone='hand.L')
    g.lathe(c+A(0,.02,0),A(0,0,1),[(0,.225),(.02,.245),(.075,.245),(.10,.22)],22,'rubber',bone='hand.L',up=(0,1,0)); g.lathe(c+A(0,.02,.10),A(0,0,1),[(0,.228),(.05,.215),(.11,.16),(.14,.12)],22,'dark',bone='hand.L',up=(0,1,0)); g.lathe(c+A(0,.02,.112),A(0,0,1),[(0,.230),(.008,.236),(.022,.230)],22,'steel',cap=(0,0),bone='hand.L',up=(0,1,0))
    for k,(a,l,w) in enumerate(((0,.27,.100),(-34,.25,.090),(34,.25,.090))): d=rz(a)@A(0,-1,0); hoof(J['fing%d.L'%(k+1)][1],d,l,w,'fing%d.L'%(k+1),'hand.L','foreleg','fing_%s.L'%'abc'[k],96+k,.92)
    # armour
    ch_('uparm_a.L',UARM,[(-.0,.30),(.14,.205),(.50,.21),(.62,.36),(.61,.50),(.52,.62),(.24,.73),(.0,.66)],'humer.L','foreleg',lift=.022,thick=.040,feat=dict(auto=90,hatch=[(.45,.52,.24,.18)]),r=.06)
    ch_('uparm_b.L',UARM,[(.635,.36),(.52,.205),(.74,.20),(.94,.28),(.96,.50),(.92,.66),(.66,.74),(.54,.63),(.625,.50)],'humer.L','foreleg',lift=(.0,.026),thick=.034,feat=dict(auto=91))
    ch_('uparm_c.L',UARM,[(.08,.38),(.20,.30),(.40,.32),(.48,.46),(.41,.57),(.18,.62),(.06,.52)],'humer.L','foreleg',lift=.054,thick=.030,feat=dict(auto=92),r=.05)
    ch_('elbow.L',FARM,[(-.03,.34),(.05,.30),(.15,.42),(.16,.62),(.08,.80),(-.03,.80)],'radius.L','foreleg',lift=.074,thick=.034,feat=dict(auto=93),r=.04)
    ch_('forearm_a.L',FARM,[(.16,.14),(.70,.16),(.86,.25),(.86,.50),(.70,.58),(.20,.60)],'radius.L','foreleg',lift=(.030,.018),feat=dict(auto=94,vent=[(.30,.72,.18,.10,4,0)]))
    ch_('forearm_b.L',FARM,[(.22,.625),(.70,.605),(.80,.70),(.70,.85),(.26,.88)],'radius.L','foreleg',lift=.028,feat=dict(auto=95))
    ch_('armhand.L',HANDC,[(.10,.13),(.80,.10),(.90,.30),(.90,.52),(.80,.70),(.12,.66),(.02,.38)],'hand.L','foreleg',lift=(.046,.030),feat=dict(auto=99),r=.05)
