# The flyer's legs, and the parts you add or swap: jets, guns, lamps, the saddle. Then the lettering.
from flyer_wing import *
def leg():
    g=FL; H0,K0,A0,T0=[P(n+'.L') for n in('femur','tibia','meta','foot')]; dF=nrm(K0-H0); dS=nrm(A0-K0); dM=nrm(T0-A0); L=np.linalg.norm(K0-H0); L2=np.linalg.norm(A0-K0)
    drum(g,H0+A(.02,0,0),X,.150,.17,'steel',26,9,bone='femur.L',cap2='brass'); R=np.stack([dF,nrm(np.cross(X,dF)),X],1)
    for x in(-.075,.045): g.plate(M4(R,H0+X*x),[(.06,-.095),(L*.45,-.070),(L-.03,-.070),(L-.03,.070),(L*.45,.080),(.06,.110)],.028,'dark',.006,holes=[circ(L*.36,0,.040),circ(L*.60,0,.030)] if DET>=1 else (),bone='femur.L',r=.02)
    for t in(.25,.48,.72): c=H0+dF*L*t; g.cyl(c-X*.075,c+X*.075,.020,10,'steel',bone='femur.L')
    drum(g,K0,X,.100,.175,'steel',22,8,bone='femur.L',cap2='brass'); g.fork(K0,dS,X,.076,.20,.18,.024,'dark',bone='tibia.L')
    g.sweep([K0+dS*L2*t for t in(.12,.3,.5,.7,.92)],[(-.048,-.040),(.048,-.040),(.054,0),(.034,.048),(-.034,.048),(-.054,0)],mat='dark',bone='tibia.L',N=[(0,-1,.6)]*5,scale=[1.25,1.05,.88,.82,.90]); drum(g,A0,X,.070,.140,'steel',20,6,bone='tibia.L',cap2='brass')
    g.fork(A0,dM,X,.056,.15,.146,.018,'dark',bone='meta.L')
    for x in(-.031,.031): g.cyl(A0+dM*.09+X*x,T0-dM*.05+X*x,.027,10,'dark',bone='meta.L')
    hl=A0-dM*.01+A(0,.11,.03); g.beam(A0+A(0,.03,0),hl,.075,.050,'steel',up=X,bone='meta.L'); drum(g,T0,X,.072,.165,'steel',18,6,bone='meta.L')
    piston(g,'pl1.L',grid(TORSO,Y(.93),.60)[0]+A(.02,0,-.01),'hips',K0+dS*.22+A(0,.13,.01),'tibia.L',.034); piston(g,'pl2.L',K0+dS*.14+A(0,.145,.01),'tibia.L',hl,'meta.L',.026); piston(g,'pl3.L',H0+dF*.22+A(0,-.19,.13),'femur.L',K0+dS*.12+A(0,-.13,-.02),'tibia.L',.028)
    g.hose([A(.33,.86,2.0),H0+dF*.45+A(-.095,.15,0),K0+A(-.105,.09,.02),K0+dS*.35+A(-.07,.07,0),K0+dS*.8+A(-.07,.05,0),A0+dM*.2+A(-.06,.04,0)],.013,6,bones=['hips','femur.L','femur.L','tibia.L','tibia.L','meta.L'])
    ch('thigh_a.L',THIGH,[(.06,.16),(.34,.10),(.56,.13),(.62,.27),(.55,.44),(.28,.50),(.06,.46),(.0,.30)],'femur.L','legs',lift=.018,thick=.026,feat=dict(auto=60,hatch=[(.5,.5,.18,.13)]),r=.03); ch('thigh_b.L',THIGH,[(.64,.27),(.585,.12),(.80,.10),(.93,.20),(.94,.36),(.84,.50),(.58,.47)],'femur.L','legs',lift=(.004,.014),thick=.022,feat=dict(auto=61))
    ch('knee.L',SHIN,[(.0,.20),(.08,.16),(.15,.28),(.15,.62),(.07,.70),(.0,.64)],'tibia.L','legs',lift=.048,thick=.022,feat=dict(auto=62,hatch=[]),r=.02,step=.08); ch('shin.L',SHIN,[(.175,.14),(.66,.16),(.86,.25),(.86,.48),(.66,.60),(.175,.64)],'tibia.L','legs',lift=(.022,.012),thick=.022,feat=dict(auto=63)); ch('ankle.L',META,[(.14,.14),(.80,.12),(.90,.28),(.90,.50),(.80,.66),(.16,.62),(.06,.38)],'meta.L','legs',lift=.022,thick=.018,feat=dict(auto=64,hatch=[]),r=.02,step=.08)
    # foot
    c=A(T0[0],T0[1],0.); g.lathe(c+A(0,.01,.0),UP,[(0,.085),(.012,.100),(.050,.100),(.075,.080)],18,'rubber',bone='foot.L',up=(0,1,0)); g.lathe(c+A(0,.01,.072),UP,[(0,.090),(.04,.080),(.075,.050)],18,'dark',bone='foot.L',up=(0,1,0))
    for k,(a,l0,wd) in enumerate(((0,.29,.052),(-26,.24,.046),(26,.24,.046))):
        d=rz(a)@A(0,-1,0); s=rz(a)@A(1,0,0); b1,b2='toe%d.L'%(k+1),'nail%d.L'%(k+1); p0,p1=P(b1),P(b2); Rm=np.stack([s,-d,A(0,0,1)],1); m=(p0+p1)/2*A(1,1,0)
        g.box(M4(Rm,c+d*.11+A(0,0,.115)),wd*1.4,.18,.070,'dark',.012,bone='foot.L'); drum(g,p0,s,.050,wd*2.0,'steel',14,0,bone='foot.L',cap2='brass'); g.box(M4(Rm,m+A(0,0,.080)),wd*1.5,l0*.92,.070,'dark',.012,bone=b1); g.box(M4(Rm,m+A(0,0,.020)),wd*1.7,l0*.88,.040,'rubber',.010,bone=b1); drum(g,p1,s,.042,wd*1.9,'steel',14,0,bone=b1)
        g.sweep([p1+d*.02,p1+d*.09+A(0,0,.008),p1+d*.17+A(0,0,-.012),p1+d*.225+A(0,0,-.050),p1+d*.25+A(0,0,-.092)],[(-wd*.62,-.032),(wd*.62,-.032),(wd*.62,.006),(wd*.28,.042),(-wd*.28,.042),(-wd*.62,.006)],mat='steel',N=[(0,0,1)]*5,scale=[1.0,1.05,.80,.42,.06],bone=b2,tint=(.8,.78,.74))
        tc=tube(m+A(0,0,.045)-d*l0*.48,m+A(0,0,.045)+d*l0*.48,UP,s,[(0,.070,wd*1.05,.02,wd*1.05),(.5,.078,wd*1.05,.02,wd*1.05),(1.,.060,wd*.95,.02,wd*.95)],soft=.02); ch('toe_%s.L'%'abc'[k],tc,[(.04,.02),(.92,.04),(.97,.25),(.92,.46),(.04,.48),(.08,.25)],b1,'legs',thick=.014,ch=.004,feat=dict(auto=65+k,hatch=[]),step=.09,r=.010,lift=.004)
    p0=c+A(-.01,.10,.125); g.sweep([p0,p0+A(0,.09,-.012),p0+A(0,.15,-.055),p0+A(0,.175,-.108)],[(-.028,-.026),(.028,-.026),(.022,.028),(-.022,.028)],mat='steel',N=[(0,0,1)]*4,scale=[1,.95,.6,.08],bone='foot.L',tint=(.8,.78,.74))
def jets():
    g=piece('jet.L','hips','jets'); d=JD; at=lambda z,r=0.,a=0.: JA+d*z+JETC.R[:,0]*math.sin(a)*r+JETC.R[:,1]*math.cos(a)*r
    # pylons down to the back
    for z in(.30,.70): p=at(z); q,n=grid(TORSO,Y(p[1]),.20); g.beam(q-n*.03,p-A(0,0,.10),.060,.12,'dark',up=d); g.box(M4(basis(n,(0,1,0)),q+n*.004),.13,.16,.03,'steel',.008); bolts(g,q+n*.018,n,.055,4,r=.010,a0=.78)
    # intake lip, fan, cone, body, nozzle petals, hot ring
    g.lathe(at(0),d,[(.14,.150),(.02,.158),(-.02,.172),(-.025,.186),(.0,.200),(.07,.208),(.10,.196)],32,'steel',cap=(0,0)); g.lathe(at(.10),d,[(0,.02),(.0,.150),(.03,.150)],28,'dark',cap=(0,0)); g.lathe(at(-.02),d,[(0,.004),(.03,.026),(.09,.045),(.13,.050)],14,'brass',cap=(0,0))
    nb=dn(13,9)
    for i in range(nb): a=i*2*math.pi/nb; e=A(*(JETC.R[:,0]*math.sin(a)+JETC.R[:,1]*math.cos(a))); tq=np.cross(d,e); p0,p1=at(.085,.045,a),at(.075,.147,a); V=[p0-tq*.014-d*.012,p0+tq*.014+d*.016,p1+tq*.030+d*.022,p1-tq*.030-d*.018]; g.add(V,[(0,1,2,3)],'steel'); g.add(V,[(3,2,1,0)],'steel')
    g.lathe(at(.10),d,[(0,.170),(.22,.190),(.55,.170),(.80,.135)],28,'dark',cap=(0,0))
    for z,r in((.30,.196),(.52,.186)): g.lathe(at(z),d,[(0,r-.01),(.006,r+.004),(.030,r+.004),(.036,r-.01)],28,'steel',cap=(0,0))
    np_=dn(14,10)
    for i in range(np_):
        a0=2*math.pi*i/np_; a1=a0+2*math.pi/np_*.88; am=(a0+a1)/2; V=[at(.80,.146,a0),at(.80,.150,am),at(.80,.146,a1),at(JL+.03,.104,a1),at(JL+.04,.108,am),at(JL+.03,.104,a0)]; V+=[at(.80,.132,a0),at(.80,.132,a1),at(JL+.02,.092,a1),at(JL+.02,.092,a0)]; g.add(V,[(0,1,4,5)[::-1],(1,2,3,4)[::-1],(6,7,8,9),(5,4,3,8,9)[::-1],(0,5,9,6)[::-1],(3,2,7,8)[::-1]],'steel',smooth=False,tint=(.62,.58,.55))
    g.lathe(at(.80),d,[(0,.128),(.17,.094)],24,'glow',cap=(0,0),tint=(1,.6,.35)); g.lathe(at(.97),-d,[(0,.094),(.17,.128)],24,'glow',cap=(0,0),tint=(1,.6,.35)); g.lathe(at(.83),d,[(0,.118),(.004,0)],24,'glow',cap=(0,0)); g.lathe(at(.83),d,[(0,.050),(.10,.032),(.14,.004)],14,'dark',cap=(0,0))
    g.hose([at(.40,.19,-1.9),at(.42,.25,-2.0)-A(0,0,.02),grid(TORSO,Y(.62),.30)[0]],.016,7); g.hose([at(.55,.18,-1.3),at(.60,.23,-1.6)-A(0,0,.02),grid(TORSO,Y(.80),.30)[0]],.013,6,'brass')
    k=dict(thick=.018,ch=.005,r=.02,step=.09); ch('jet_a.L',JETC,[(.105,.03),(.44,.03),(.50,.16),(.44,.46),(.105,.47)],'hips','jets',lift=.010,feat=dict(auto=70),**k); ch('jet_b.L',JETC,[(.105,.50),(.44,.49),(.40,.70),(.44,.98),(.105,.985)],'hips','jets',lift=.010,feat=dict(auto=71),tag='belly',**k); ch('jet_c.L',JETC,[(.46,.02),(.74,.03),(.74,.97),(.46,.98),(.42,.72),(.455,.48),(.52,.17)],'hips','jets',lift=(.006,.004),feat=dict(auto=72,vent=[(.62,.30,.10,.16,4,0)],hatch=[]),**k)
def cannons():
    c=P('gun.L'); q=P('barrel.L'); g=piece('mount.L','hips','guns'); p,n=grid(TORSO,Y(-.90),.64); g.lathe(p-n*.02,n,[(0,.090),(.05,.090),(.065,.075),(.10,.070)],20,'steel'); bolts(g,p+n*.03,n,.074,6,r=.010); g.beam(p+n*.05,c+A(0,.02,.09),.085,.10,'dark'); g.cyl(c+A(0,0,.13),c+A(0,0,.05),.060,16,'steel')
    g=piece('gun.L','gun.L','guns'); x,Z_=c[0],c[2]; g.plate(M4(np.stack([A(0,-1,0),A(0,0,1),A(-1,0,0)],1),(x+.085,c[1],Z_)),[(-.24,-.085),(.12,-.105),(.24,-.060),(.24,.065),(.14,.095),(-.18,.100),(-.26,.040)],.17,'paint',.016,r=.02,tint=(.115,.12,.13)); g.box(M4(None,(x+.090,c[1]+.02,Z_)),.018,.22,.09,'dark',.006)
    for i in range(5): g.box(M4(None,(x+.102,c[1]-.06+.04*i,Z_)),.010,.015,.074,'steel',.002)
    g.lathe(A(x,c[1]-.25,Z_),(0,1,0),[(0,.088),(.02,.098),(.09,.098),(.10,.082)],22,'steel'); g.lathe(A(x-.01,c[1]+.14,Z_-.125),(0,-1,0),[(0,.045),(.02,.060),(.24,.060),(.26,.045)],16,'dark'); [g.lathe(A(x-.01,c[1]+y,Z_-.125),(0,-1,0),[(0,.062),(.01,.065),(.025,.062)],16,'brass',cap=(0,0)) for y in(.09,-.04)]
    g.hose([A(x-.02,c[1]+.22,Z_),A(x-.08,c[1]+.36,Z_+.04),A(x-.12,c[1]+.40,Z_+.16),grid(TORSO,Y(-.62),.70)[0]],.018,7,'rubber',4,rib=3)
    g=piece('barrel.L','barrel.L','guns'); s=A(x,c[1]-.24,Z_); g.lathe(s,(0,-1,0),[(0,.052),(.36,.052),(.37,.070),(.44,.074),(.52,.078),(.58,.072),(.58,.046),(.50,.042)],20,'dark',cap=(1,0)); g.lathe(s+A(0,-.50,0),(0,-1,0),[(0,.042),(.001,0)],16,'glow',cap=(0,0))
    for i in range(4): g.lathe(s+A(0,-.06-.075*i,0),(0,-1,0),[(0,.054),(.006,.076),(.030,.076),(.036,.054)],18,'brass',cap=(0,0)); g.lathe(s+A(0,-.098-.075*i,0),(0,-1,0),[(0,.0535),(.036,.0535)],14,'glow',cap=(0,0))
def lamps():
    g=piece('lamps.L','hips','lamps'); p,n=grid(TORSO,Y(-1.38),.60); c=p+n*.16+A(0,-.10,.0); g.beam(p-n*.02,c+A(0,.07,0),.05,.05,'steel'); g.lathe(c+A(0,.09,0),(0,-1,0),[(0,.035),(.03,.070),(.11,.088),(.14,.092),(.155,.082)],20,'dark',cap=(1,0)); g.lathe(c+A(0,-.06,0),(0,-1,0),[(0,.082),(.004,0)],20,'glow2',cap=(0,0)); g.lathe(c+A(0,-.045,0),(0,-1,0),[(0,.092),(.006,.097),(.018,.097),(.024,.090)],20,'brass',cap=(0,0))
TOP=lambda y: float(TORSO.at(Y(y),.0)[2])
LE=(.20,.095,.045); ST=(.15,.075,.035)
def saddle():
    """rider on top, just behind the neck, knees ahead of the wing roots"""
    g=piece('saddle','hips','saddle',False); m1=A(-1,1,1); bw=lambda y: float(np.interp(y,[-.95,-.80,-.34,-.22,.24],[.135,.140,.150,.290,.300]))
    for sg in(1,-1):
        ny,nb=dn(15,9),dn(9,6); ys=np.linspace(.22,-.93,ny); Q=np.array([[(TORSO.at(Y(y),t*bw(y))+TORSO.nat(Y(y),t*bw(y))*.050) for t in np.linspace(0,1,nb)] for y in ys]); Q[...,0]*=sg; V=Q.reshape(-1,3); F=[(i*nb+k,(i+1)*nb+k,(i+1)*nb+k+1,i*nb+k+1) for i in range(ny-1) for k in range(nb-1)]; n=np.cross(V[F[0][1]]-V[F[0][0]],V[F[0][3]]-V[F[0][0]]); F=F if n[2]>0 else [f[::-1] for f in F]; uv=lambda F:[[(V[i][0]/.6,V[i][1]/.6) for i in f] for f in F]
        g.add(V,F,'cloth',uv=uv(F),tint=(.30,.075,.035)); Fr=[f[::-1] for f in F]; g.add(V-A(0,0,.012),Fr,'cloth',uv=uv(Fr),tint=(.10,.04,.03)); g.sweep(Q[:,-1],[(-.016,-.007),(.016,-.007),(.016,.011),(-.016,.011)],N=[TORSO.nat(Y(y),bw(y))*A(sg,1,1) for y in ys],mat='brass')
    for y,b0 in((.10,.0),(-1.00,.0)):
        bb=np.linspace(b0,1,dn(24,14)); a=Y(y)
        for sg in(1,-1): g.sweep([TORSO.at(a,q)*A(sg,1,1)+TORSO.nat(a,q)*A(sg,1,1)*.052 for q in bb],[(-.034,-.007),(.034,-.007),(.034,.009),(-.034,.009)],N=[TORSO.nat(a,q)*A(sg,1,1) for q in bb],mat='cloth',tint=ST); p,n=grid(TORSO,a,.44); g.box(M4(basis(n*A(sg,1,1),(0,1,0)),(p+n*.068)*A(sg,1,1)),.080,.095,.018,'brass',.005)
    z=TOP(-.40)+.05
    # a steel frame, the seat, a low back rest
    for sg in(1,-1): g.hose([(sg*.17,-.86,z-.02),(sg*.19,-.74,z+.075),(sg*.20,-.40,z+.085),(sg*.20,-.02,z+.075),(sg*.18,.14,z-.02)],.018,9,'steel',4)
    for y in(-.68,-.36,-.06): g.cyl((-.20,y,z+.080),(.20,y,z+.080),.014,8,'steel')
    prof=[(-.70,.165),(-.60,.150),(-.45,.125),(-.28,.120),(-.14,.155),(-.05,.235)]; g.sweep([(0,y,z+q) for y,q in prof],[(-.20,-.060),(-.14,-.012),(-.05,.012),(.05,.012),(.14,-.012),(.20,-.060),(.19,-.085),(-.19,-.085)],N=[(0,-.15,1)]*6,mat='cloth',tint=LE,scale=[.42,.66,.95,1.05,1.0,.86])
    for i in range(3): g.box(M4(rx(-16),(0,-.005+.030*i,z+.29+.105*i)),.34-.02*i,.075,.098,'cloth',.030,tint=LE)
    g.box(M4(rx(-16),(0,.060,z+.36)),.30,.022,.34,'dark',.008)
    for sg in(1,-1): g.beam((sg*.13,.10,z+.03),(sg*.13,.085,z+.42),.030,.030,'steel')
    # grab bars, a small dash with a screen, a wind shield
    g.hose([(-.17,-.78,z+.05),(-.20,-.86,z+.30),(-.27,-.80,z+.40),(-.30,-.70,z+.42)],.017,9,'steel',4); g.hose([(.17,-.78,z+.05),(.20,-.86,z+.30),(.27,-.80,z+.40),(.30,-.70,z+.42)],.017,9,'steel',4); g.cyl((-.20,-.855,z+.29),(.20,-.855,z+.29),.015,10,'steel')
    for sg in(1,-1): g.cyl((sg*.268,-.805,z+.398),(sg*.306,-.675,z+.424),.025,12,'rubber'); g.lathe((sg*.306,-.675,z+.424),(sg*.28,1,.18),[(0,.018),(.008,.026),(.016,.020)],10,'glow')
    m=M4(rx(-34),(0,-.865,z+.36)); g.box(m,.26,.045,.17,'dark',.012); g.add(ap(m,np.array([(-.11,.0245,-.065),(.11,.0245,-.065),(.11,.0245,.065),(-.11,.0245,.065)])),[(3,2,1,0)],'screen',uv=[[(1/3,1),(2/3,1),(2/3,0),(1/3,0)]]); [g.lathe(ap(m,A(-.07+.047*i,.022,-.085)),m[:3,1],[(0,.010),(.008,.008)],8,('glow','brass','glow2','brass')[i]) for i in range(4)]
    n=dn(9,6); V=[]; 
    for k in range(4):
        for i in range(n): a=math.radians(-62+124*i/(n-1)); r=.215-.022*k; V.append((math.sin(a)*r,-.83-math.cos(a)*r*.55+.042*k,z+.40+.062*k))
    F=[(k*n+i,k*n+i+1,(k+1)*n+i+1,(k+1)*n+i) for k in range(3) for i in range(n-1)]; g.add(V,F,'glass',tint=(1,1,1)); g.add(V,[f[::-1] for f in F],'glass'); g.hose([V[0]]+[V[k*n] for k in(1,2)]+[V[3*n+i] for i in range(0,n,2)]+[V[k*n+n-1] for k in(2,1,0)],.008,6,'steel',2)
    # stirrups on steel arms, in front of the wing roots
    for sg in(1,-1):
        c=A(sg*.475,-1.02,z-.26); g.hose([(sg*.19,-.74,z+.06),(sg*.34,-.90,z-.005),(sg*.44,-1.00,z-.09),c+A(0,0,.105)],.015,8,'steel',4); g.hose([c+A(0,0,.11),c+A(0,.075,.055),c+A(0,.070,-.045),c+A(0,-.070,-.045),c+A(0,-.075,.055),c+A(0,0,.11)],.011,8,'steel',4); g.box(M4(None,c+A(0,0,-.052)),.105,.15,.020,'rubber',.006); g.box(M4(None,c+A(0,0,-.066)),.085,.13,.012,'steel',.004)
        g.beam(c+A(-sg*.03,.02,-.06),grid(TORSO,Y(-1.02),.42)[0]*A(sg,1,1),.022,.030,'steel')
    # a rolled blanket behind the seat and two small bags
    g.lathe((-.21,.22,z+.055),(1,0,0),[(0,.045),(.02,.060),(.40,.060),(.42,.045)],14,'cloth',tint=(.10,.13,.08)); [g.lathe((x,.22,z+.055),(1,0,0),[(0,.062),(.03,.062)],14,'cloth',cap=(0,0),tint=ST) for x in(-.12,.09)]
def writing():
    """the kit's lettering reads right on shapes like the body; on the round arms and legs 'round' runs the other way, so those get the cell turned over"""
    for k_ in [k for k in kit.CELLS if k[-1]!='~']: u0,v0,u1,v1=kit.CELLS[k_]; kit.CELLS[k_+'~']=[u1,v0,u0,v1]
    def hand(c,a,b): p,n=grid(c,a,b); e=.01; return np.sign(np.cross(grid(c,a+e,b)[0]-p,grid(c,a,b+e)[0]-p)@n)
    h0=hand(TORSO,.5,.5); G={g.name:g for g,_,_,_ in PIECES}
    def D_(nm,cage,a,b,w,h,cell,rot=0.,lift=.02): decal(G[nm],cage,a,b,w,h,cell+('' if hand(cage,a,b)==h0 else '~'),rot,lift+.0035,bone=G[nm].bone)
    D_('chest_a.L',TORSO,Y(-.10),.54,.30,.243,'02',0,.010); D_('chest_b.L',TORSO,Y(-.70),.70,.34,.034,'ser2',0,.020); D_('chest_c.L',TORSO,Y(-1.13),.28,.13,.108,'heart',0,.024); D_('back_a.L',TORSO,Y(.80),.21,.40,.0895,'hb',0,.010)
    D_('belly_b.L',TORSO,Y(-.02),.86,.22,.10,'lift',0,.006); D_('armtop_a.L',HUMC,.58,.26,.18,.072,'nostep',0,.022); D_('armtop_c.L',FORC,.76,.27,.17,.068,'nostep',0,.013); D_('armtop_b.L',FORC,.33,.25,.26,.058,'hb',0,.024); D_('mctop.L',MCC,.48,.335,.150,.1215,'02',90,.017)
    D_('fing_1.L',FINC[0],.55,.28,.30,.030,'ser2',0,.010); D_('jet_c.L',JETC,.67,.40,.24,.021,'haz',90,.0045); D_('jet_a.L',JETC,.30,.36,.14,.056,'fluid',0,.010); D_('thigh_a.L',THIGH,.30,.27,.18,.146,'02',90,.018); D_('shin.L',SHIN,.42,.38,.12,.048,'nostep',90,.017)
