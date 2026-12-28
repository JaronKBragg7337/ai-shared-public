# The flyer's body, neck, head, crest and tail.
from flyer import *
PIECES=[]   # (geo, bone, group, mirrored?)
FL=Geo('frame','hips'); FC=Geo('frameC','hips'); X=A(1,0,0)
def piece(name,bone,group,mir=True): g=Geo(name,bone); PIECES.append((g,bone,group,mir)); return g
def liner(g,cage,a0,a1,b0,b1,inset,mat='dark',na=10,nb=10,bone=None,tint=None):
    """the machine's own hull just under the armour"""
    na,nb=dn(na,5),dn(nb,5); aa=np.linspace(a0,a1,na); bb=np.linspace(b0,b1,nb); u,v=np.meshgrid(aa,bb,indexing='ij'); Pp=cage.at(u,v)-cage.nat(u,v)*inset; V=Pp.reshape(-1,3); F=[(i*nb+k,(i+1)*nb+k,(i+1)*nb+k+1,i*nb+k+1) for i in range(na-1) for k in range(nb-1)]
    m=(na//2)*(nb-1)+nb//2; f=F[min(m,len(F)-1)]; n=np.cross(V[f[1]]-V[f[0]],V[f[3]]-V[f[0]])
    if <email>(np.array([aa[na//2]]),np.array([bb[nb//2]]))[0]<0: F=[f[::-1] for f in F]
    k=TILE[mat]; la,lb=np.linalg.norm(Pp[1,0]-Pp[0,0]),np.linalg.norm(Pp[0,1]-Pp[0,0]); g.add(V,F,mat,uv=[[(i//nb*la/k,i%nb*lb/k) for i in f] for f in F],bone=bone,tint=tint)
def grid(cage,a,b): return cage.at(np.array([a]),np.array([b]))[0],cage.nat(np.array([a]),np.array([b]))[0]
def onto(cage,a,b,h=0.,spin=0):
    """a flat spot on a body shape: x = along it, y = round it, z = out"""
    p,n=grid(cage,a,b); e=.02 if a<.97 else -.02; q=grid(cage,a+e,b)[0]; x=nrm((q-p)*np.sign(e)); x=nrm(x-n*(x@n)); return M4(np.stack([x,np.cross(n,x),n],1)@rz(spin),p+n*h)
def ch(nm,cage,pts,bone,group,**k):
    p=piece(nm,bone,group); k={**dict(step=.12),**k}
    if kit.DET<1: k['step']*=1.7   # fewer triangles for phones; the outline and its corners stay the same
    panel(p,cage,pts,nm,bone=bone,**k); return p
Y=lambda y: TORSO.s_y(y)
def ty(pts): return [(Y(y),b) for y,b in pts]
# ================= torso =================
def torso():
    g=FL; liner(g,TORSO,.0,.99,0,1,.062,'dark',20,14)
    for y in(1.05,.36,.22,-.30,-.40,-.98,-1.10): rib(g,TORSO,Y(y),.0,1,.036,.055,.05,'steel',dn(18,9))
    for b in(.30,.62,.80): rail(g,TORSO,b,Y(1.0),Y(-1.25),.040,.045,.04,'dark',14)
    t=lambda nm,pts,gr,**k: ch(nm,TORSO,ty(pts),'hips',gr,**k)
    # back
    t('back_a.L',[(1.22,.05),(.40,.05),(.36,.16),(.44,.33),(.80,.36),(1.20,.34)],'back',lift=.010,feat=dict(auto=1))
    t('back_b.L',[(.37,.05),(-.27,.05),(-.31,.16),(-.24,.31),(.12,.35),(.40,.33),(.32,.16)],'back',lift=.012,feat=dict(auto=2,vent=[(.72,.70,.24,.13,6,0)]))
    t('back_c.L',[(-.30,.05),(-.93,.05),(-.96,.14),(-.80,.155),(-.62,.150),(-.42,.175),(-.33,.165)],'back',lift=.016,feat=dict(auto=3))
    # flanks and chest
    t('chest_a.L',[(.10,.38),(-.27,.345),(-.32,.40),(-.36,.55),(-.34,.70),(.14,.70)],'chest',lift=.010,feat=dict(auto=4,vent=[(.42,.5,.26,.22,6,0)]))
    t('chest_b.L',[(-.39,.545),(-.62,.60),(-.86,.555),(-1.00,.50),(-1.02,.66),(-.90,.79),(-.38,.79)],'chest',lift=.020,feat=dict(auto=5,hatch=[(.38,.55,.24,.16)]))
    t('chest_c.L',[(-.97,.05),(-1.24,.05),(-1.27,.20),(-1.20,.46),(-1.03,.475),(-.92,.36),(-.99,.16)],'chest',lift=(.016,.030),feat=dict(auto=6))
    t('chest_d.L',[(-1.05,.50),(-1.20,.49),(-1.27,.62),(-1.26,.985),(-1.05,.985),(-1.00,.82),(-1.055,.66)],'chest',lift=(.012,.028),feat=dict(auto=7),tag='belly')
    t('collar.L',[(-1.27,.05),(-1.50,.05),(-1.50,.985),(-1.295,.985),(-1.30,.62),(-1.235,.47),(-1.305,.20)],'chest',lift=(.040,.050),feat=dict(auto=8),step=.10)
    t('hip_a.L',[(1.20,.38),(.86,.395),(.84,.52),(.90,.66),(1.18,.68)],'back',lift=.008,feat=dict(auto=9),step=.10)
    # belly
    t('belly_a.L',[(1.18,.72),(.88,.70),(.66,.80),(.30,.78),(.30,.985),(1.18,.985)],'belly',feat=dict(auto=10),tag='belly')
    t('belly_b.L',[(.27,.78),(.16,.735),(-.345,.735),(-.345,.985),(.27,.985)],'belly',lift=.006,feat=dict(auto=11,vent=[(.5,.40,.30,.10,6,0)]),tag='belly')
    t('belly_c.L',[(-.375,.82),(-.90,.825),(-1.01,.86),(-1.01,.985),(-.375,.985)],'belly',lift=.016,feat=dict(auto=12),tag='belly',step=.09)
    # the wing's socket: a deep ring on the shoulder, a ball sits in it (the ball belongs to the arm)
    d=nrm(A(1,-.06,.20)); c=S_; g.lathe(c-d*.26,d,[(0,.300),(.05,.300),(.07,.285),(.13,.270),(.145,.245),(.205,.240),(.22,.225),(.215,.180),(.16,.172)],34,'steel'); g.lathe(c-d*.145,d,[(0,.274),(.012,.287),(.030,.287),(.042,.274)],34,'brass',cap=(0,0)); bolts(g,c-d*.208,d,.262,14,r=.017,h=.02)
    # hip ring
    h=P('femur.L'); g.lathe(A(.24,h[1],h[2]),X,[(0,.215),(.05,.215),(.065,.20),(.075,.185),(.085,.12),(.10,.11)],28,'steel'); bolts(g,A(.297,h[1],h[2]),X,.195,12,r=.013,h=.012); g.cyl(A(.2,h[1],h[2]),A(.44,h[1],h[2]),.085,18,'dark')
    # what shows between the plates: a tank and pipes behind the shoulder, cooling fins ahead of the hip
    for z,m,r in((2.335,'brass',.055),(2.20,'steel',.055)): x=TORSO.at(Y(.27),.46)[0]-.035; g.lathe((x,.14,z),(0,1,0),[(0,r*.6),(.02,r),(.24,r),(.26,r*.6)],14,m)
    x=TORSO.at(Y(.36),.60)[0]-.045
    for i in range(6): g.box(M4(None,(x,.34+.026*i,2.02)),.09,.008,.22,'steel',.002)
    q=lambda y,b,o=.0: (lambda p,n:p+n*o)(*grid(TORSO,Y(y),b)); g.hose([q(-.10,.33,-.03),q(-.33,.37,.03),q(-.44,.33,.05),S_+A(-.10,.26,.05)],.022,8); g.hose([q(-.24,.72,-.03),q(-.36,.66,.025),q(-.38,.50,.03),S_+A(-.08,.25,-.10)],.018,7,'brass'); g.hose([q(.12,.36,-.03),q(.24,.365,.02),q(.42,.37,.02),q(.50,.36,-.04)],.018,7); g.hose([q(-.94,.62,-.03),q(-1.03,.58,.03),q(-1.10,.48,.03),q(-1.24,.44,-.03)],.020,7)
    g.hose([q(.95,.37,-.03),q(.80,.42,.02),q(.82,.56,.02),q(.93,.69,-.03)],.017,7)
    p,n=grid(TORSO,.985,.5); po=[(max(0,v[0]*.94),v[1],v[2]) for v in TORSO.at(np.full(16,.985),np.linspace(0,1,16))]; g.add(po,[tuple(range(16))],'dark')
# ================= neck =================
CUT=[.0,.17,.325,.48,.635,.79,.935]; NB=['neck%d'%(i+1) for i in range(6)]
def neck():
    g=FL; a=np.linspace(0,1,dn(44,30)); bb=['hips']+NB+['head']; kk=[-.03,.09,.255,.41,.565,.72,.87,.985]; wt=[]
    for x in a: i=max(0,min(6,int(np.searchsorted(kk,x,'right')-1))); t=min(1,max(0,(x-kk[i])/(kk[i+1]-kk[i]))); t=t*t*(3-2*t); wt.append(((bb[i],1-t),(bb[i+1],t)) if 0<t<1 else ((bb[i+(t>=1)],1.),))
    na,nb=len(a),dn(12,8); u,v=np.meshgrid(a,np.linspace(0,1,nb),indexing='ij'); ins=np.where(np.arange(na)%2,.050,.070)[:,None,None]; Pp=NECK.at(u,v)-NECK.nat(u,v)*ins; Pp[...,0]=np.maximum(Pp[...,0],0.); V=Pp.reshape(-1,3); F=[(i*nb+k,(i+1)*nb+k,(i+1)*nb+k+1,i*nb+k+1) for i in range(na-1) for k in range(nb-1)]
    m=F[(na//2)*(nb-1)+nb//2]; n=np.cross(V[m[1]]-V[m[0]],V[m[3]]-V[m[0]]); F=[f[::-1] for f in F] if <email>(.5,.5)<0 else F; g.add(V,F,'rubber',w=[w for w in wt for _ in range(nb)])
    for i in range(6):
        a0,a1=CUT[i],min(.985,CUT[i+1]+.034); b=NB[i]; nm='neck_%s.L'%'abcdef'[i]
        ch(nm,NECK,[(a0,.02),(a1-.008,.02),(a1+.010,.22),(a1-.004,.47),(a0+.012,.49),(a0+.026,.24)],b,'neck',lift=(.040,.012),feat=dict(auto=20+i),step=.09,thick=.024)
        ch('throat_%s.L'%'abcdef'[i],NECK,[(a0+.014,.515),(a1-.018,.50),(a1-.034,.78),(a1-.038,.985),(a0-.004,.985),(a0+.002,.80)],b,'neck',lift=(.026,.006),feat=dict(auto=30+i),step=.09,thick=.022,tag='belly')
    for b,r,m in((.29,.017,'rubber'),(.345,.013,'brass'),(.70,.019,'rubber')): g.hose([grid(NECK,x,b)[0]-grid(NECK,x,b)[1]*.052 for x in(.01,.17,.325,.48,.635,.79,.96)],r,7,m,4,bones=['hips','neck2','neck3','neck4','neck5','neck6','head'])
    piston(g,'pn1.L',grid(TORSO,.915,.50)[0]+A(.030,0,0),'hips',grid(NECK,.405,.497)[0]+A(.012,0,0),'neck3',.028); piston(g,'pn2.L',grid(NECK,.52,.30)[0]*A(.95,1,1),'neck4',H(.125,-.01,.09),'head',.024)
# ================= head =================
EYE=H(.168,.425,.105)
def head():
    g=FL; b='head'; s=SKULL.tk; f_=lambda f:f/2.45; k0=dict(step=.075,gap=.005,r=.016,thick=.022,ch=.006)
    # hull: whole behind the eye and in the beak; between them an open window you can see through, held by struts
    liner(g,SKULL,.0,f_(.62),0,.985,.036,'dark',9,12,bone=b); liner(g,SKULL,f_(1.26),.985,0,.985,.020,'dark',12,10,bone=b); liner(g,SKULL,f_(.60),f_(1.28),0,s[2]-.03,.030,'dark',6,5,bone=b); liner(g,SKULL,f_(.60),f_(1.28),s[4]-.02,.985,.030,'dark',6,6,bone=b)
    for f,h0,h1 in((.70,-.10,.19),(.88,-.11,.17),(1.06,-.11,.14)): g.beam(H(.075,f,h0),H(.060,f+.09,h1),.026,.030,'steel',up=X,bone=b)
    for f,h0,h1 in((.79,.18,-.11),(.97,.16,-.11)): g.beam(H(.072,f-.02,h0),H(.078,f+.10,h1),.016,.018,'brass',up=X,bone=b)
    g.lathe(H(.0,.68,-.03),HM[:3,:3]@A(0,-1,-.10),[(0,.030),(.01,.042),(.50,.036),(.52,.02)],12,'dark',bone=b); [g.lathe(H(0,.76+.10*i,-.038-.010*i),HM[:3,:3]@A(0,-1,-.10),[(0,.044),(.012,.052),(.038,.052),(.05,.044)],14,'glow' if i%2 else 'steel',cap=(0,0),bone=b) for i in range(5)]
    g.hose([H(.06,.60,.10),H(.085,.80,.09),H(.080,1.0,.055),H(.055,1.28,.02)],.011,6,bone=b); g.hose([H(.07,.60,.02),H(.098,.78,-.035),H(.092,1.02,-.05),H(.06,1.28,-.04)],.009,6,'brass',bone=b)
    C=lambda nm,pts,**k: ch(nm,SKULL,[(f_(f),v) for f,v in pts],b,'head',**{**k0,**k})
    C('crown.L',[(.0,.012),(.60,.012),(.635,s[2]-.02),(.55,s[2]+.02),(.30,s[2]+.035),(.0,s[2]+.03)],lift=(.012,.020),feat=dict(auto=40))
    C('beak_a.L',[(.615,.012),(1.42,.012),(1.42,s[4]-.02),(1.30,s[4]-.03),(1.23,s[3]-.02),(1.12,s[2]+.02),(.66,s[2]+.005),(.652,s[2]-.03)],lift=.010,feat=dict(auto=41,hatch=[]))
    C('beak_b.L',[(1.435,.012),(2.435,.012),(2.435,s[5]-.012),(1.435,s[5]-.012)],lift=(.010,.003),feat=dict(auto=42),thick=.015,ch=.004,r=.01)
    C('cheek.L',[(.0,s[2]+.045),(.27,s[2]+.05),(.31,s[3]+.02),(.32,s[5]-.012),(.0,s[5]-.012)],lift=.016,feat=dict(auto=43))
    C('lip.L',[(.335,s[4]-.02),(.60,s[4]-.045),(.70,s[4]-.012),(1.14,s[4]-.012),(1.28,s[4]-.012),(1.42,s[4]-.005),(1.42,s[5]-.012),(.335,s[5]-.012)],lift=.008,feat=dict(auto=44))
    # brow: a hood over the eye
    m=[H(.172,.20,.205),H(.212,.36,.195),H(.205,.55,.150),H(.150,.72,.120)]; g.sweep([m[0]+(m[1]-m[0])*t for t in(0,.5,1)]+[m[1]+(m[2]-m[1])*t for t in(.33,.66,1)]+[m[2]+(m[3]-m[2])*t for t in(.5,1)],[(-.055,-.026),(.026,-.030),(.042,-.012),(.018,.026),(-.055,.028)],mat='dark',tint=(2.2,2.2,2.2),bone=b,scale=[.6,.95,1.05,1.05,1,.9,.65,.35])
    # the eye
    e=EYE; d=nrm(HM[:3,:3]@A(.86,-.46,-.06)); B=basis(d); nq=dn(20,12); q=lambda r,h,z:[e+d*z+B[:,0]*math.cos(a)*r+B[:,1]*(math.sin(a)*h) for a in np.arange(nq)*2*math.pi/nq]
    def disc(r,h,z0,r2,h2,z1,mat,**k): V=q(r,h,z0)+q(r2,h2,z1); g.add(V,[(i,(i+1)%nq,nq+(i+1)%nq,nq+i) for i in range(nq)],mat,bone=b,**k)
    disc(.084,.074,-.10,.084,.074,.004,'steel'); disc(.084,.074,.004,.070,.058,.014,'steel'); disc(.070,.058,.014,.058,.046,-.016,'dark'); disc(.058,.046,-.015,.046,.036,-.013,'glow'); disc(.046,.036,-.013,.016,.018,.002,'glow',tint=(1,.62,.30)); g.add(q(.016,.018,.003),[tuple(range(nq))],'glass',bone=b); g.add(q(.058,.046,-.024),[tuple(range(nq))],'dark',bone=b)
    # gripping edges, top and bottom
    lip=lambda f: grid(SKULL,f_(f),s[5]-.010)[0]; fs=np.linspace(.40,2.38,dn(26,14)); g.sweep([lip(f)+A(-.016,0,-.002) for f in fs],[(-.020,-.010),(.010,-.012),(.010,.014),(-.020,.014)],mat='steel',bone=b,N=[(0,0,1)]*len(fs),scale=list(np.linspace(1.2,.42,len(fs))))
    bj='jaw'; jf=lambda f:(f-.02)/2.36; jl=lambda f: grid(JAWC,jf(f),.0)[0]; g.sweep([jl(f)+A(-.014,0,.004) for f in np.linspace(.36,2.32,dn(26,14))],[(-.020,-.014),(.010,-.014),(.010,.010),(-.020,.010)],mat='steel',bone=bj,N=[(0,0,1)]*dn(26,14),scale=list(np.linspace(1.2,.42,dn(26,14))))
    def notch(p,L,r,up,bn):
        V=[p+A(-.008,-r,0),p+A(.008,-r,0),p+A(.008,r,0),p+A(-.008,r,0),p+A(0,r*.6,up*L)]; F=[(0,1,4),(1,2,4),(2,3,4),(3,0,4)]; g.add(V,F if up>0 else [f[::-1] for f in F],'chrome',bone=bn,tint=(.86,.82,.74),smooth=False)
    for i,f in enumerate(np.linspace(.66,2.24,dn(34,18))): t=1-.55*(f-.66)/1.6; notch(lip(f)+A(-.012,0,-.008),.030*t,.019*t,-1,b); notch(jl(f+.024)+A(-.010,0,.010),.026*t,.018*t,1,bj)
    # lower jaw
    liner(g,JAWC,.0,.985,.0,.985,.022,'dark',14,8,bone=bj); J_=lambda nm,pts,**k: ch(nm,JAWC,[(jf(f),v) for f,v in pts],bj,'head',**{**k0,**dict(lift=.007),**k})
    J_('jaw_a.L',[(.02,.05),(.62,.05),(.70,.35),(.66,.985),(.02,.985)],feat=dict(auto=45),tag='belly'); J_('jaw_b.L',[(.635,.05),(1.44,.05),(1.44,.985),(.675,.985),(.715,.35)],feat=dict(auto=46),tag='belly'); J_('jaw_c.L',[(1.455,.05),(2.37,.05),(2.37,.985),(1.455,.985)],feat=dict(auto=47),tag='belly',thick=.014,ch=.004,r=.01,lift=(.007,.002))
    q_=[H(.0,.10,-.245),H(.13,.12,-.245),H(.115,.6,-.250),H(.075,1.2,-.215),H(.035,1.75,-.180),H(.0,1.80,-.178)]; g.add(q_,[(0,1,2,3,4,5)[::-1]],'dark',bone=bj); g.box(M4(HM[:3,:3],H(.055,.20,-.19)),.10,.03,.05,'glow',.008,bone=b)
    # end caps so the hull is closed at the back, jaw joint and its piston
    for C_,a_,bn in((SKULL,.004,b),(JAWC,.004,bj)): V=[v*A(.86,1,1) for v in C_.at(np.full(14,a_),np.linspace(0,1,14))]; g.add(V,[tuple(range(14))[::-1]],'dark',bone=bn); g.add(V,[tuple(range(14))],'dark',bone=bn)
    jt=H(.165,.10,-.20); drum(g,jt,X,.070,.075,'steel',20,6,bone=b,cap2='brass'); g.cyl(H(.0,.10,-.20),H(.16,.10,-.20),.03,10,'dark',bone=b); piston(g,'pj.L',H(.196,.12,-.06),'head',H(.178,.36,-.255),'jaw',.018,n=10)
    g.lathe(H(.0,.05,.0),HM[:3,:3]@A(0,1,0),[(0,.15),(.08,.145),(.12,.11)],18,'dark',bone=b)
def crest():
    """a blade of three painted pieces on each side; the ribs inside stay when it is taken off"""
    g=FC; b='head'; pt=lambda f,h,x=0.: ap(HM,A(x,-f,h)); fs=[r[0] for r in CR]; bt=[r[1] for r in CR]; tp=[r[2] for r in CR]; lo=lambda f: float(np.interp(-f,[-x for x in fs],bt)); hi=lambda f: float(np.interp(-f,[-x for x in fs],tp))
    F=np.linspace(1.05,-1.28,dn(16,9)); n=len(F); sec_=[(-.012,-.016),(.012,-.016),(.012,.012),(-.012,.012)]
    g.sweep([pt(f,hi(f)-.030) for f in F],sec_,mat='steel',bone=b,N=[(0,0,1)]*n); F2_=np.linspace(-.05,-1.28,dn(9,6)); g.sweep([pt(f,lo(f)+.030) for f in F2_],sec_,mat='steel',bone=b,N=[(0,0,-1)]*len(F2_))
    for f in(.62,.32,.02,-.26,-.54,-.80,-1.04): g.beam(pt(f,lo(f)+.02),pt(f-.05,hi(f-.05)-.03),.022,.030,'dark',up=X,bone=b)
    for p,q in(((-.0,.30),(-.95,.70)),((.35,.28),(-.60,.72))): g.hose([pt(*p),pt((p[0]+q[0])/2,(p[1]+q[1])/2+.02),pt(*q)],.010,6,'brass',3,bone=b)
    k=dict(step=.085,gap=.005,r=.018,thick=.012,ch=.004,lift=.004); fa=lambda f: CREST.s_y(float(ap(HM,A(0,-f,.4))[1]))
    for nm,p in(('crest_a.L',[(1.24,.04),(.34,.04),(.18,.96),(1.24,.96)]),('crest_b.L',[(.325,.04),(-.50,.04),(-.62,.96),(.165,.96)]),('crest_c.L',[(-.515,.04),(-1.31,.04),(-1.31,.96),(-.635,.96)])): ch(nm,CREST,[(fa(f),v) for f,v in p],b,'crest',tag='belly',**{**k,'feat':dict(auto=48,hatch=[])})
# ================= tail stub =================
def tail():
    g=FC; seg=[P('tail1'),P('tail2'),TEND]
    for i in range(2):
        a,b=seg[i],seg[i+1]; d=nrm(b-a); L=np.linalg.norm(b-a); r=(.13,.078)[i]; bn='tail%d'%(i+1); g.lathe(a-d*.03,d,[(0,r*.5),(.03,r),(L*.22,r*1.02),(L*.25,r*.72),(L*.85,r*.60),(L*.88,r*.85),(L*1.02,r*.66),(L*1.04,r*.3)],16,'dark',bone=bn)
        for k in range(3): z=L*(.32+.17*k); rr=r*(.98-.10*k); g.lathe(a+d*z,d,[(0,rr*.70),(.006,rr*.86),(.030,rr*.86),(.036,rr*.70)],14,'steel',bone=bn,cap=(0,0))
    ty_=lambda y: TAIL.s_y(y)
    for i,(y0,y1,bn) in enumerate(((1.15,1.55,'tail1'),(1.52,1.875,'tail2'))):
        a0,a1=ty_(y0),ty_(y1); ch('tail_%s.L'%'ab'[i],TAIL,[(a0,.03),(a1-.03,.03),(a1,.25),(a1-.02,.52),(a0+.02,.52),(a0+.05,.25)],bn,'tail',lift=(.006,.022),feat=dict(auto=50+i),step=.09,thick=.018,ch=.005,r=.015); ch('under_%s.L'%'ab'[i],TAIL,[(a0+.03,.57),(a1-.04,.57),(a1-.07,.98),(a0,.98)],bn,'tail',lift=(.002,.012),feat=dict(auto=54+i),step=.09,thick=.016,ch=.004,r=.015,tag='belly')
    # two small steering vanes
    r0,r1=A(.06,1.70,2.285),A(.50,1.93,2.285); V_=tube(r0,r1,UP,FR,[(0,.020,.11,.020,.12),(.5,.016,.095,.016,.11),(1.,.007,.055,.007,.075)],soft=.012); p=piece('vane.L','tail2','tail')
    for q in([(.10,.03),(.98,.05),(.98,.46),(.10,.47)],[(.10,.53),(.98,.54),(.98,.95),(.10,.97)]): panel(p,V_,q,'vane',lift=.002,feat=dict(auto=56,hatch=[]),step=.10,thick=.010,ch=.003,r=.010,gap=.003)
    FL.cyl(r0-A(.03,.01,0),lerp(r0,r1,.55),.014,10,'steel',bone='tail2'); drum(FL,r0+A(.02,0,0),nrm(r1-r0),.034,.05,'steel',12,0,bone='tail2')
