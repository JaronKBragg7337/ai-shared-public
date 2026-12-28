# barrel body, neck and tail of the robot Triceratops
from trike import *
ay=TORSO.s_y
def ps(l): return [(ay(y),b) for y,b in l]
CW=lambda y: (('hips',1.),) if y>=-.42 else (('chest',1.),) if y<=-.90 else (('hips',1-(-.42-y)/.48),('chest',(-.42-y)/.48))
def torso():
    g=FL
    aa=np.linspace(0,.985,dn(20,14)); ys=[float(np.interp(a,np.linspace(0,1,TORSO.nu),TORSO.P.mean(1)[:,1])) for a in aa]; liner(g,TORSO,0,.985,0,1,.075,'dark',len(aa),dn(13,9),w=[CW(y) for y in ys],mid=True)
    for y in(2.0,1.62,1.24,.90,.52,.16,-.20,-.52): rib(g,TORSO,ay(y),0,1,.045,.065,.055,'steel',dn(16,8))
    for y in(-.80,-1.10,-1.42,-1.72,-2.0): rib(g,TORSO,ay(y),0,1,.040,.06,.05,'steel',dn(16,8),bone='chest')
    # soft joint between the barrel and the chest: rubber folds
    for i,y in enumerate((-.625,-.655,-.685)): ribw(g,TORSO,ay(y),0,1,.030,.026,.05 if i%2 else .03,CW(y),n=dn(15,10))
    # works in the slot along the side: three pipes and their clamps
    for b,r,m,ins in((.632,.022,'brass',.045),(.650,.017,'rubber',.040),(.672,.026,'steel',.050)):
        yy=np.linspace(.98,-1.02,7); pts=[grid(TORSO,ay(y),b)[0]-grid(TORSO,ay(y),b)[1]*ins for y in yy]; g.hose(pts,r,8,m,2,bones=['hips' if y>-.55 else 'chest' for y in yy])
    for y in(.78,.36,-.06,-.44): m=onto(TORSO,ay(y),.651,-.030); g.box(m,.05,.17,.05,'dark',.008)
    def ch(name,pts,bone,group,**k): p=piece(name,bone,group); panel(p,TORSO,ps(pts),name,bone=bone,**k); return p
    # ---- over the back (the cabin's straps sit on these)
    ch('back_a.L',[(2.12,.03),(1.10,.03),(1.02,.20),(1.10,.375),(1.62,.42),(2.12,.36)],'hips','back',lift=.012,feat=dict(auto=1,vent=[(.30,.60,.30,.16,6,0)]))
    ch('back_b.L',[(1.085,.03),(.20,.03),(.13,.20),(.20,.375),(1.085,.375),(1.005,.20)],'hips','back',lift=.016,feat=dict(auto=2,hatch=[(.30,.70,.24,.18)]))
    ch('back_c.L',[(.185,.03),(-.635,.03),(-.635,.375),(.185,.375),(.115,.20)],'hips','back',lift=.012,feat=dict(auto=3,vent=[(.62,.70,.32,.14,7,0)]))
    ch('side_a.L',[(.74,.392),(.10,.392),(.02,.50),(.09,.618),(.66,.618),(.62,.50)],'hips','back',lift=.012,feat=dict(auto=4,vent=[(.62,.48,.36,.20,8,0)]))
    ch('side_b.L',[(.085,.392),(-.635,.392),(-.635,.618),(.075,.618),(.005,.50)],'hips','back',lift=.016,feat=dict(auto=5,hatch=[(.52,.50,.26,.20)]))
    ch('side_c.L',[(.02,.43),(-.46,.43),(-.53,.505),(-.46,.585),(.02,.585),(-.05,.505)],'hips','back',lift=.046,thick=.028,feat=dict(auto=6),r=.04)
    # ---- hips
    ch('rump.L',[(2.24,.38),(1.86,.42),(1.70,.60),(1.78,.76),(2.24,.74)],'hips','hips',lift=.010,feat=dict(auto=7))
    ch('rump_b.L',[(2.10,.06),(1.62,.06),(1.50,.18),(1.62,.33),(2.10,.31)],'hips','hips',lift=.046,thick=.03,feat=dict(auto=8,cuts=[[(.45,0),(.45,1)]]))
    # ---- lower sides and belly
    ch('low_a.L',[(.70,.690),(.10,.690),(.03,.78),(.10,.868),(.98,.868),(.86,.78)],'hips','belly',lift=.012,feat=dict(auto=9),tag='belly')
    ch('low_b.L',[(.085,.690),(-.635,.690),(-.635,.868),(.085,.868),(.015,.78)],'hips','belly',lift=.016,feat=dict(auto=10,hatch=[(.45,.5,.24,.16)]),tag='belly')
    ch('belly_a.L',[(2.20,.78),(1.62,.78),(1.10,.885),(1.10,.992),(2.20,.992)],'hips','belly',lift=.004,feat=dict(auto=11,vent=[(.70,.62,.26,.12,5,0)]),tag='belly')
    ch('belly_b.L',[(1.085,.885),(.26,.885),(.26,.992),(1.085,.992)],'hips','belly',lift=.010,feat=dict(auto=12),tag='belly')
    ch('belly_c.L',[(.245,.885),(-.635,.885),(-.635,.992),(.245,.992)],'hips','belly',lift=.004,feat=dict(auto=13),tag='belly')
    # ---- chest
    ch('chest_a.L',[(-.675,.03),(-1.34,.03),(-1.42,.20),(-1.34,.36),(-.675,.36)],'chest','shoulders',lift=.012,feat=dict(auto=14,vent=[(.5,.42,.30,.16,6,0)]))
    ch('chest_b.L',[(-1.355,.03),(-2.08,.03),(-2.08,.40),(-1.50,.40),(-1.36,.36),(-1.435,.20)],'chest','shoulders',lift=(.012,.030),feat=dict(auto=15))
    ch('chest_c.L',[(-.675,.70),(-1.30,.70),(-1.52,.80),(-1.52,.992),(-.675,.992)],'chest','belly',lift=.010,feat=dict(auto=16),tag='belly')
    ch('breast.L',[(-1.53,.70),(-1.72,.56),(-2.06,.54),(-2.08,.992),(-1.535,.992)],'chest','belly',lift=(.012,.034),feat=dict(auto=17,vent=[(.55,.62,.10,.26,3,0)]),tag='belly')
    ch('chest_d.L',[(-.675,.385),(-1.20,.385),(-1.34,.50),(-1.20,.675),(-.675,.675)],'chest','shoulders',lift=-.004,feat=dict(auto=21,vent=[(.22,.5,.16,.26,4,0)]))
    # shoulder blade: a big round shield that slides with the leg
    ch('blade.L',[(-.80,.31),(-.98,.18),(-1.30,.115),(-1.62,.18),(-1.80,.32),(-1.78,.45),(-1.60,.555),(-1.24,.575),(-.94,.53),(-.80,.43)],'scap.L','shoulders',lift=.088,thick=.040,feat=dict(auto=18,cuts=[[(.0,.40),(.38,.40),(.5,.56),(1,.56)]]),r=.10)
    ch('blade_b.L',[(-.95,.31),(-1.10,.21),(-1.34,.175),(-1.56,.23),(-1.66,.335),(-1.58,.42),(-1.30,.455),(-1.06,.415)],'scap.L','shoulders',lift=.122,thick=.032,feat=dict(auto=19),r=.08)
    # ---- frame: spine rail, exhaust stacks, tow hitch, coolers beside the hip
    for x in(.05,): g.sweep([TORSO.at(ay(y),0.)*A(0,1,1)+A(x,0,.012) for y in np.linspace(2.1,-.58,16)],[(-.03,-.05),(.03,-.05),(.03,.02),(-.03,.02)],mat='dark')
    c=A(.50,1.86,2.90); e=[c+A(-.06,-.34,-.20),c+A(.0,-.10,-.04),c+A(.05,.16,.06),c+A(.08,.46,.20)]; g.hose(e,.062,12,'steel',4); d=nrm(e[3]-e[2]); g.lathe(e[3],d,[(-.06,.066),(-.05,.080),(.02,.080),(.03,.070),(.03,.050),(-.10,.046)],16,'dark',cap=(0,0)); g.lathe(e[3]-d*.09,d,[(0,.048),(.001,0)],12,'glow',tint=(.35,.35,.35),cap=(0,0))
    for t in(.30,.50,.70): q=e[1]+(e[2]-e[1])*t; g.lathe(q,e[2]-e[1],[(0,.064),(.006,.080),(.034,.080),(.04,.064)],16,'brass' if t==.5 else 'dark',cap=(0,0))
    x=TORSO.at(ay(1.02),.52)[0]-.10
    for i in range(8): g.box(M4(None,(x,.96+.036*i,2.62)),.12,.011,.30,'steel',.002)
    for z in(2.455,2.785): g.box(M4(None,(x,1.086,z)),.14,.33,.04,'dark',.008)
    g.hose([(x+.03,1.22,2.76),(x+.09,1.30,2.80),(x+.02,1.44,2.72),(.45,1.6,2.6)],.028,8); g.hose([(x+.02,.95,2.50),(x+.08,.84,2.44),(x-.02,.72,2.40)],.024,8,'brass')
    # hip ring bolted to the body
    g.lathe(A(.60,1.30,2.30),(1,0,0),[(0,.44),(.06,.44),(.08,.41),(.11,.40),(.13,.34),(.20,.31)],32,'steel'); g.bolts(A(.66,1.30,2.30),(1,0,0),.415,14,r=.020,h=.016)
    # shoulder track: the arc the blade slides on
    t=np.linspace(.16,.62,10); a=ay(-1.30); g.sweep([grid(TORSO,a,b)[0]+grid(TORSO,a,b)[1]*.018 for b in t],[(-.05,-.03),(.05,-.03),(.05,.025),(-.05,.025)],N=[grid(TORSO,a,b)[1] for b in t],mat='steel',bone='chest')
    p,n=grid(TORSO,ay(-1.30),.30); g.cyl(p-n*.02,p+n*.10,.085,18,'dark',bone='scap.L'); g.lathe(p+n*.128,n,[(0,.075),(.02,.07),(.03,.05)],18,'brass',bone='scap.L',cap=(0,1)); g.bolts(p+n*.140,n,.055,5,r=.010,bone='scap.L')
    # the tow hitch under the tail
    c=A(0,2.24,2.02); q=FC; q.beam(c+A(0,-.30,.06),c+A(0,.10,-.06),.16,.12,'dark'); q.box(M4(None,c+A(0,.14,-.09)),.22,.10,.16,'steel',.02); hk=[c+A(0,.18,-.10),c+A(0,.30,-.10),c+A(0,.37,-.17),c+A(0,.33,-.26),c+A(0,.23,-.26),c+A(0,.20,-.21)]; q.hose(hk,.028,10,'steel',4); q.bolts(c+A(0,.19,-.09),(0,1,0),.07,4,r=.012)
    # nose plate that closes the chest
    c=TORSO.at(np.full(20,.985),np.linspace(0,1,20)); po=[(max(p[0]*.93,0),(p[2]-2.06)*.93+2.06) for p in c]; g.plate(M4(np.stack([A(1,0,0),A(0,0,1),A(0,-1,0)],1),(0,-2.07,0)),po,.04,'dark',.008,bone='chest')
def neck():
    g=FL; bone=['neck1','neck2','neck3']; bb=['chest']+bone+['head']; a=np.linspace(0,1,dn(22,14)); kk=[0.,.17,.45,.70,.95]; wt=[]
    for x in a:
        i=max(0,min(len(kk)-2,int(np.searchsorted(kk,x,'right')-1))); t=min(1,max(0,(x-kk[i])/(kk[i+1]-kk[i]))); t=t*t*(3-2*t); wt.append(((bb[i],1-t),(bb[i+1],t)) if 0<t<1 else ((bb[i+(t>=1)],1.),))
    na,nb=len(a),10; u,v=np.meshgrid(a,np.linspace(0,1,nb),indexing='ij'); ins=np.where(np.arange(na)%2,.055,.085)[:,None,None]; Pp=NECK.at(u,v)-NECK.nat(u,v)*ins; Pp[...,0]=np.maximum(Pp[...,0],0.); V=Pp.reshape(-1,3); F=[(i*nb+k,(i+1)*nb+k,(i+1)*nb+k+1,i*nb+k+1) for i in range(na-1) for k in range(nb-1)]; n=np.cross(V[F[5][1]]-V[F[5][0]],V[F[5][3]]-V[F[5][0]]); F=[f[::-1] for f in F] if <email>(0.,.45)<0 else F; g.add(V,F,'rubber',w=[w for w in wt for _ in range(nb)])
    cut=[.04,.34,.62,.90]
    for i in range(3):
        a0,a1=cut[i],cut[i+1]+.04; nm='neck_%s.L'%'abc'[i]; p=piece(nm,bone[i],'neck'); panel(p,NECK,[(a0,.03),(a1-.02,.03),(a1+.02,.27),(a1-.01,.50),(a0+.02,.50),(a0+.04,.27)],nm,lift=(.050,.012),bone=bone[i],feat=dict(auto=20+i),step=.12)
        nm='throat_%s.L'%'abc'[i]; p=piece(nm,bone[i],'neck'); panel(p,NECK,[(a0+.02,.525),(a1-.03,.525),(a1-.05,.80),(a1-.06,.985),(a0,.985),(a0,.80)],nm,lift=(.034,.004),bone=bone[i],feat=dict(auto=30+i),step=.12,tag='belly')
    # big rams that swing the head, and hoses
    piston(g,'pn1.L',grid(TORSO,ay(-1.86),.62)[0]+A(.02,-.06,-.02),'chest',H(.38,-.02,-.20),'head',.050); piston(g,'pn2.L',A(.20,-2.02,2.44),'chest',H(.17,-.02,.28),'head',.042)
    for b,r in((.40,.022),(.62,.020),(.74,.026)) if kit.DET>=1 else (): g.hose([grid(NECK,x,b)[0]-grid(NECK,x,b)[1]*.03 for x in(.0,.25,.5,.75,.98)],r,7,'rubber',4,bones=['chest','neck1','neck2','neck3','head'])
def tail():
    g=FC; sg=[J['tail%d'%(i+1)][1] for i in range(TL)]+[TEND]
    for i in range(TL):
        a,b=sg[i],sg[i+1]; bn='tail%d'%(i+1); d=nrm(b-a); L=np.linalg.norm(b-a); r=float(np.linalg.norm(TAIL.at(TAIL.s_y(a[1]),.35)-A(0,a[1],a[2])))*.66; r1=float(np.linalg.norm(TAIL.at(min(1,TAIL.s_y(b[1])),.35)-A(0,b[1],b[2])))*.66
        g.lathe(a,d,[(.0,r*.55),(.02,r*.95),(L*.16,r),(L*.18,r*.74),(L*.80,r1*.74),(L*.82,r1*.98),(L*.97,r1*.92),(L,r1*.5)],12,'dark',bone=bn)
        for k in range(2 if kit.DET>=1 else 1): z=L*(.32+.24*k); rr=r+(r1-r)*(.32+.24*k); g.lathe(a+d*z,d,[(0,rr*.70),(.008,rr*.88),(.045,rr*.88),(.053,rr*.70)],12,'steel',bone=bn,cap=(0,0))
    for b,r in((.45,.024),(.66,.022)):
        pts=[];bb=[]
        for i in range(6): p=sg[i]; w=TAIL.at(TAIL.s_y(p[1]),b); pts.append(A(w[0]*.82,p[1],p[2]+(w[2]-p[2])*.85)); bb.append('tail%d'%(i+1))
        FL.hose(pts,r,7,'rubber',4,bones=bb)
    for i in range(TL):
        bn='tail%d'%(i+1); a,b=sg[i],sg[i+1]; s0=TAIL.s_y(a[1])-.004; s1=min(TAIL.s_y(b[1])+.030*(1-i/TL)+.004,.985); nm='tail_%s.L'%'abcdefgh'[i]; w=s1-s0; f=1-i/TL
        p=piece(nm,bn,'tail'); panel(p,TAIL,[(s0,.03),(s1-w*.10,.03),(s1+w*.05,.24),(s1-w*.02,.53),(s0+w*.04,.53),(s0+w*.10,.24)],nm,lift=(.012,.050*f+.012),bone=bn,feat=dict(auto=50+i),step=.13,thick=.030 if i<6 else .018,ch=.007 if i<6 else .004,r=.03 if i<6 else .012)
        if i<7: q=piece('under_%s.L'%'abcdefgh'[i],bn,'tail'); panel(q,TAIL,[(s0+w*.06,.565),(s1-w*.06,.565),(s1-w*.14,.80),(s1-w*.16,.985),(s0+w*.0,.985),(s0+w*.02,.80)],q.name,lift=(.004,.030*f+.004),bone=bn,feat=dict(auto=70+i),step=.13,tag='belly',thick=.024,ch=.006)
        # low steel studs down the middle, like the scutes of the animal
        if i<7: c=TAIL.at((s0*.45+s1*.55),.0)*A(0,1,1); n=TAIL.nat((s0*.45+s1*.55),.0); u=nrm(n*A(0,1,1)); h=.12*f+.03; q=piece('stud_%s'%'abcdefgh'[i],bn,'tail',False); q.lathe(c+u*.004,u,[(0,.085*f+.02),(.028,.080*f+.02),(.030,.055*f+.016),(h,.012),(h+.004,.0)],8,'steel',tint=BONE)
