from rex_body import *
def ringpts(w,d,wi=None,fb=1.): wi=w*.75 if wi is None else wi; return [(-wi,0),(-wi*.72,d*.72),(0,d),(w*.74,d*.70),(w,0),(w*.76,-d*.70*fb),(0,-d*fb),(-wi*.72,-d*.72*fb)]
K_,A_,T_J=P('tibia.L'),P('meta.L'),P('foot.L')
THIGH=limb(P('femur.L'),K_,(0,-1,0),[(-.30,ringpts(.14,.26,.10)),(-.12,ringpts(.24,.50,.17)),(.10,ringpts(.30,.62,.20)),(.38,ringpts(.31,.56,.20)),(.66,ringpts(.26,.38,.18)),(.90,ringpts(.20,.25,.15)),(1.0,ringpts(.17,.20,.13))])
SHIN=limb(K_,A_,(0,-1,0),[(.0,ringpts(.17,.22,.14)),(.14,ringpts(.19,.25,.15,1.25)),(.34,ringpts(.18,.21,.14,1.45)),(.62,ringpts(.14,.16,.11,1.15)),(.88,ringpts(.12,.13,.10))])
META=limb(A_,T_J,(0,-1,0),[(.05,ringpts(.14,.15,.12)),(.35,ringpts(.12,.13,.10)),(.70,ringpts(.12,.13,.10)),(.95,ringpts(.15,.16,.13))])
def leg():
    g=FL
    def ch(nm,cage,pts,bone,group,**k): p=piece(nm,bone,group); panel(p,cage,pts,nm,bone=bone,**{**dict(step=.12),**k}); return p
    H0=P('femur.L'); dF=nrm(K_-H0); dS=nrm(A_-K_); dM=nrm(T_J-A_); X=A(1,0,0)
    # hip: big ring bolted to the body, shaft, drum
    g.lathe(A(.50,.10,3.62),X,[(0,.50),(.05,.50),(.07,.47),(.10,.46),(.12,.40),(.20,.36)],36,'steel',bone='hips'); g.bolts(A(.555,.10,3.62),X,.475,16,r=.02,h=.016,bone='hips'); g.cyl(A(.5,.10,3.62),A(1.02,.10,3.62),.20,24,'dark',bone='hips'); g.drum(A(.90,.10,3.62),X,.31,.36,'steel',32,12,bone='femur.L',cap2='brass')
    # thigh bone: two forged side plates with holes, tied by round bars
    R=np.stack([dF,nrm(np.cross(X,dF)),X],1); L=np.linalg.norm(K_-H0)
    for x in(-.13,.09):
        po=[(.10,-.17),(L*.45,-.13),(L-.05,-.13),(L-.05,.13),(L*.45,.15),(.10,.20)]; g.plate(M4(R,H0+(K_-H0)*0+A(0,0,0))@M4(None,(0,0,x)),po,.045,'dark',.008,holes=[[(L*.30+math.cos(a)*.075,math.sin(a)*.075) for a in np.arange(14)*math.pi/7],[(L*.55+math.cos(a)*.055,math.sin(a)*.055) for a in np.arange(12)*math.pi/6]],bone='femur.L',r=.03)
    for t in(.2,.43,.68): c=H0+dF*L*t; g.cyl(c-X*.13,c+X*.13,.035,12,'steel',bone='femur.L')
    g.drum(K_,X,.185,.30,'steel',28,10,bone='femur.L',cap2='brass')
    # shin
    L2=np.linalg.norm(A_-K_); R=np.stack([dS,nrm(np.cross(X,dS)),X],1); g.fork(K_,dS,X,.14,.36,.31,.04,'dark',bone='tibia.L')
    g.sweep([K_+dS*L2*t for t in(.14,.3,.5,.7,.86)],[(-.085,-.07),(.085,-.07),(.095,0),(.06,.085),(-.06,.085),(-.095,0)],mat='dark',bone='tibia.L',N=[(0,-1,.6)]*5,scale=[1.25,1.05,.88,.85,1.0])
    g.drum(A_,X,.125,.24,'steel',24,8,bone='tibia.L',cap2='brass')
    # long foot bone + heel
    g.fork(A_,dM,X,.10,.26,.25,.032,'dark',bone='meta.L'); L3=np.linalg.norm(T_J-A_)
    for x in(-.055,.055): g.cyl(A_+dM*.16+X*x,T_J-dM*.10+X*x,.05,12,'dark',bone='meta.L')
    hl=A_-dM*.02+A(0,.20,.05); g.beam(A_+A(0,.05,0),hl,.14,.09,'steel',up=X,bone='meta.L'); g.drum(T_J,X,.135,.30,'steel',24,8,bone='meta.L')
    # pistons that move the leg
    piston(g,'pl1.L',A(.62,1.02,3.62),'hips',K_+dS*.34+A(0,.24,.02),'tibia.L',.062)
    for i,x in enumerate((-.075,.075)): piston(g,'pl%d.L'%(2+i),K_+dS*.22+A(x,.27,.02),'tibia.L',hl+A(x*.8,0,0),'meta.L',.042)
    piston(g,'pl4.L',H0+dF*.38+A(.0,-.36,.26),'femur.L',K_+dS*.20+A(0,-.24,-.05),'tibia.L',.050); piston(g,'pl5.L',K_+dS*L2*.50+A(0,-.17,-.02),'tibia.L',A_+dM*.30+A(0,-.12,0),'meta.L',.030)
    q,qn=grid(TORSO,TORSO.s_y(-.86),.60); q=q+qn*.03; g.box(M4(basis(qn,(0,1,0)),q-qn*.05),.16,.16,.10,'steel',.012,bone='hips'); piston(g,'pl6.L',q+A(.02,0,-.02),'hips',H0+dF*.72+A(-.17,-.10,.02),'femur.L',.050)
    # hoses past the joints
    g.hose([A(.58,.45,3.40),A(.80,.62,3.15),H0+dF*.75+A(-.16,.26,0),K_+A(-.19,.16,.05),K_+dS*.35+A(-.13,.15,0),K_+dS*1.0+A(-.12,.10,0),A_+A(-.14,.05,.02),A_+dM*.35+A(-.10,.08,0)],.022,7,bones=['hips','femur.L','femur.L','femur.L','tibia.L','tibia.L','tibia.L','meta.L'])
    g.hose([A(.60,-.30,3.12),H0+dF*.55+A(-.19,-.18,0),K_+A(-.21,-.05,.02),K_+dS*.4+A(-.15,-.02,0),A_+A(-.15,-.03,.05)],.018,7,bones=['hips','femur.L','femur.L','tibia.L','tibia.L'])
    # armour. going round: 0 inside, .25 front, .5 outside, .75 back
    ch('thigh_a.L',THIGH,[(.04,.30),(.20,.20),(.52,.215),(.60,.36),(.585,.50),(.52,.60),(.24,.72),(.045,.64)],'femur.L','thighs',lift=.02,thick=.04,feat=dict(auto=80,hatch=[(.45,.50,.30,.22)],vent=[(.80,.60,.24,.16,5,0)]),r=.06)
    ch('thigh_c.L',THIGH,[(.16,.36),(.30,.30),(.46,.33),(.50,.48),(.42,.58),(.20,.60)],'femur.L','thighs',lift=.05,thick=.03,feat=dict(auto=88),r=.05)
    ch('thigh_b.L',THIGH,[(.615,.36),(.54,.215),(.68,.20),(.90,.27),(.93,.50),(.88,.66),(.60,.72),(.535,.61),(.60,.50)],'femur.L','thighs',lift=(.0,.02),thick=.035,feat=dict(auto=81))
    ch('knee.L',SHIN,[(-.0,.20),(.10,.17),(.155,.30),(.155,.62),(.06,.68),(.0,.64)],'tibia.L','shins',lift=.075,thick=.035,feat=dict(auto=82),r=.04)
    ch('shin_a.L',SHIN,[(.175,.16),(.62,.18),(.80,.25),(.80,.50),(.60,.58),(.175,.62)],'tibia.L','shins',lift=(.035,.02),feat=dict(auto=83,vent=[(.25,.72,.20,.10,4,0)]))
    ch('calf.L',SHIN,[(.19,.645),(.58,.605),(.70,.70),(.58,.84),(.24,.86)],'tibia.L','shins',lift=.03,feat=dict(auto=84))
    ch('ankle.L',META,[(.10,.16),(.90,.13),(.98,.30),(.98,.52),(.88,.64),(.14,.60),(.04,.38)],'meta.L','feet',lift=(.045,.05),feat=dict(auto=85),r=.04)
    # foot: pad, three toes with claws, and a small one behind
    c=A(T_J[0],T_J[1],.0); g.lathe(c+A(0,.02,.05),A(0,0,1),[(0,.17),(.03,.20),(.09,.20),(.14,.15)],20,'rubber',bone='foot.L',up=(0,1,0)); g.lathe(c+A(0,.02,.18),A(0,0,1),[(0,.17),(.05,.15),(.10,.09)],20,'dark',bone='foot.L',up=(0,1,0))
    for k,(a,l0,l1,wd) in enumerate(((0,.42,.56,.105),(-24,.36,.48,.090),(24,.36,.48,.090))):
        d=rz(a)@A(0,-1,0); s=rz(a)@A(1,0,0); b1='toe%d.L'%(k+1); b2='nail%d.L'%(k+1); p0=J[b1][1]; p1=J[b2][1]; Rm=np.stack([s,-d,A(0,0,1)],1)
        g.box(M4(Rm,c+d*.17+A(0,0,.17)),wd*1.3,.30,.12,'dark',.02,bone='foot.L'); g.drum(p0,s,.085,wd*1.9,'steel',18,6,bone='foot.L')
        g.box(M4(Rm,(p0+p1)/2*A(1,1,0)+A(0,0,.115)),wd*1.5,l0*.92,.12,'dark',.02,bone=b1); g.box(M4(Rm,(p0+p1)/2*A(1,1,0)+A(0,0,.030)),wd*1.7,l0*.86,.06,'rubber',.018,bone=b1); g.drum(p1,s,.070,wd*1.8,'steel',16,6,bone=b1)
        P_=[p1+d*.03,p1+d*.16+A(0,0,.012),p1+d*.30+A(0,0,-.018),p1+d*.40+A(0,0,-.085),p1+d*.44+A(0,0,-.135)]; g.sweep(P_,[(-wd*.62,-.055),(wd*.62,-.055),(wd*.66,.01),(wd*.30,.070),(-wd*.30,.070),(-wd*.66,.01)],mat='steel',N=[(0,0,1)]*5,scale=[1.0,1.05,.80,.42,.06],bone=b2,tint=(.8,.78,.74))
        q=piece('toe_%s.L'%'abc'[k],b1,'feet'); mid=(p0+p1)/2*A(1,1,0); tc=Cage([((0,0,t),90,[(x,-y) for x,y in((-wd*1.02,.0),(-wd*.98,.10),(-wd*.5,.175),(wd*.5,.175),(wd*.98,.10),(wd*1.02,.0))]) for t in(-l0*.50,0,l0*.50)],soft=.03,half=False); Rt=np.stack([s,A(0,0,1),d],1); tc.P=mid+A(0,0,.035)+tc.P@Rt.T; tc.N=tc.N@Rt.T; cc=tc.P.mean(1,keepdims=True)-A(0,0,.05)
        if np.mean(np.sum((tc.P-cc)*tc.N,2))<0: tc.N=-tc.N
        panel(q,tc,[(.02,.04),(.96,.04),(1.0,.5),(.96,.96),(.02,.96),(.06,.5)],q.name,bone=b1,thick=.022,ch=.006,feat=dict(auto=86+k),step=.12,r=.02)
    d=A(0,1,0); p0=c+A(-.02,.20,.24); g.sweep([p0,p0+A(0,.14,-.02),p0+A(0,.24,-.09),p0+A(0,.28,-.17)],[(-.05,-.045),(.05,-.045),(.04,.05),(-.04,.05)],mat='steel',N=[(0,0,1)]*4,scale=[1,.95,.6,.08],bone='foot.L',tint=(.8,.78,.74))
def arm():
    g=FL; S0,E0,W0=P('arm1.L'),P('arm2.L'),P('hand.L'); X=A(1,0,0); d1=nrm(E0-S0); d2=nrm(W0-E0)
    g.drum(S0+A(.02,0,0),X,.135,.20,'steel',24,8,bone='half.L',cap2='brass'); g.fork(S0,d1,X,.10,.20,.21,.03,'dark',bone='arm1.L'); g.cyl(S0+d1*.12,E0-d1*.06,.055,14,'dark',bone='arm1.L'); g.drum(E0,X,.080,.17,'steel',18,6,bone='arm1.L')
    g.fork(E0,d2,X,.06,.14,.18,.022,'dark',bone='arm2.L'); g.cyl(E0+d2*.08,W0-d2*.04,.042,12,'dark',bone='arm2.L'); g.drum(W0,X,.060,.14,'steel',16,6,bone='arm2.L')
    g.box(M4(basis(nrm(A(0,-1,-.45)),X),W0+A(0,-.08,-.03)),.10,.17,.13,'dark',.015,bone='hand.L')
    for n in('claw1.L','claw2.L'): p=P(n); g.drum(p,X,.036,.07,'steel',12,0,bone='hand.L'); g.sweep([p,p+A(0,-.10,-.02),p+A(0,-.19,-.08),p+A(0,-.22,-.17)],[(-.026,-.03),(.026,-.03),(.018,.034),(-.018,.034)],mat='steel',N=[(0,0,1)]*4,scale=[1.1,1,.65,.08],bone=n,tint=(.8,.78,.74))
    piston(g,'pa1.L',S0+A(.0,.13,.10),'half.L',E0+d2*.10+A(0,.06,.03),'arm2.L',.026)
    UA=limb(S0,E0,(0,-1,0),[(-.25,ringpts(.12,.14,.09)),(.2,ringpts(.14,.17,.10)),(.8,ringpts(.10,.12,.08))]); FA=limb(E0,W0,(0,-.5,1),[(.0,ringpts(.10,.11,.08)),(.4,ringpts(.10,.12,.08)),(.95,ringpts(.07,.08,.06))])
    p=piece('uparm.L','arm1.L','arms'); panel(p,UA,[(.02,.22),(.80,.24),(.92,.48),(.80,.74),(.02,.76)],p.name,bone='arm1.L',lift=.02,thick=.022,ch=.005,feat=dict(auto=90),step=.10); p=piece('forearm.L','arm2.L','arms'); panel(p,FA,[(.12,.14),(.92,.20),(.96,.48),(.90,.72),(.12,.80)],p.name,bone='arm2.L',lift=.018,thick=.020,ch=.005,feat=dict(auto=91),step=.10)
