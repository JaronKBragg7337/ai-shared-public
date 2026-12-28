from rex import *
PIECES=[]   # (geo, bone, group, mirrored?)
FL=Geo('frame','hips'); FC=Geo('frameC','hips')
def piece(name,bone,group,mir=True): g=Geo(name,bone); PIECES.append((g,bone,group,mir)); return g
def liner(g,cage,a0,a1,b0,b1,inset,mat='dark',na=10,nb=10,back=None,bone=None,w=None):
    """the machine's own hull just under the armour"""
    aa=np.linspace(a0,a1,na); bb=np.linspace(b0,b1,nb); u,v=np.meshgrid(aa,bb,indexing='ij'); Pp=cage.at(u,v)-cage.nat(u,v)*np.broadcast_to(np.asarray(inset if np.isscalar(inset) else np.interp(u,[a0,a1],inset),float),u.shape)[...,None]; V=Pp.reshape(-1,3); F=[]
    for i in range(na-1):
        for k in range(nb-1): q=(i*nb+k,(i+1)*nb+k,(i+1)*nb+k+1,i*nb+k+1); F.append(q)
    n=np.cross(V[F[0][1]]-V[F[0][0]],V[F[0][3]]-V[F[0][0]]); 
    if <email>(aa[0],bb[0])<0: F=[f[::-1] for f in F]
    k=TILE[mat]; U=lambda f:[(i//nb*(np.linalg.norm(Pp[1,0]-Pp[0,0]))/k,i%nb*np.linalg.norm(Pp[0,1]-Pp[0,0])/k) for i in f]
    g.add(V,F,mat,uv=[U(f) for f in F],bone=bone,w=([x for x in w for _ in range(nb)] if w else None))
    if back is not None: V2=(Pp-cage.nat(u,v)*back).reshape(-1,3); g.add(V2,[f[::-1] for f in F],'inner',uv=[U(f)[::-1] for f in F],bone=bone)
def grid(cage,a,b): return cage.at(np.array([a]),np.array([b]))[0],cage.nat(np.array([a]),np.array([b]))[0]
def onto(cage,a,b,h=0.,spin=0):
    """a flat spot on the body shape: x = along it, y = round it, z = out"""
    p,n=grid(cage,a,b); q,_=grid(cage,min(a+.02,1),b); 
    if a>.97: q=2*p-grid(cage,a-.02,b)[0]
    x=nrm(q-p); x=nrm(x-n*(x@n)); R=np.stack([x,np.cross(n,x),n],1)@rz(spin); return M4(R,p+n*h)
T_=TORSO.tk; N_=NECK.tk; S_=SKULL.tk; L_=TAIL.tk; W_=JAWC.tk
# ================= torso =================
def torso():
    g=FL
    liner(g,TORSO,.0,SPL,0,1,.075,'dark',9,14); liner(g,TORSO,SPL+.004,.985,0,1,.06,'dark',14,14,back=.05,bone='half.L')
    for a in np.linspace(.05,SPL-.012,4): rib(g,TORSO,a,.0,1,.045,.07,.05,'steel',16)
    for a in np.linspace(SPL+.02,.95,6): rib(g,TORSO,a,.0,1,.035,.06,.05,'steel',16,bone='half.L')
    # inside the opening: hoops, light strip and the padded wall round the seat
    for a in np.linspace(SPL+.03,.66,5): rib(g,TORSO,a,.03,.97,.145,.05,.07,'steel',16,bone='half.L')
    for b in(.30,.58,.80): rail(g,TORSO,b,SPL+.01,.70,.15,.05,.05,'brass' if b==.58 else 'dark',10,bone='half.L')
    rail(g,TORSO,.42,SPL+.03,.68,.172,.045,.02,'glow2',10,bone='half.L')
    q=lambda a,b,h=0.: onto(TORSO,a,b,-.115-h,0)
    g.box(q(.735,.38),.30,.22,.09,'dark',.015,bone='half.L'); g.box(q(.735,.38,.05),.22,.14,.02,'steel',.006,bone='half.L'); g.box(q(.80,.55),.20,.30,.08,'steel',.015,bone='half.L')
    m=q(.72,.62,.05); g.lathe(m[:3,3]-m[:3,1]*.17,m[:3,1],[(0,.05),(.02,.062),(.28,.062),(.32,.03),(.36,.03)],14,'paint',bone='half.L',tint=(.55,.03,.02))
    g.hose([q(.70,.36)[:3,3],q(.76,.46,.02)[:3,3],q(.80,.55,.05)[:3,3]],.014,6,bone='half.L'); g.hose([q(.66,.25)[:3,3],q(.74,.22,.02)[:3,3],q(.82,.24,.02)[:3,3],q(.90,.30)[:3,3]],.018,7,bone='half.L'); g.hose([q(.66,.74)[:3,3],q(.74,.76,.02)[:3,3],q(.82,.72,.02)[:3,3],q(.90,.60)[:3,3]],.018,7,'brass',bone='half.L')
    def ch(name,pts,bone,group,**k): p=piece(name,bone,group); panel(p,TORSO,pts,name,bone=bone,**k); return p
    s=SPL
    ch('back_a.L',[(.035,.045),(.20,.045),(.235,.24),(.215,.40),(.05,.38)],'hips','back',lift=.01,feat=dict(auto=1,vent=[(.45,.55,.34,.16,6,0)]))
    ch('back_b.L',[(.212,.045),(s-.006,.045),(s-.006,.40),(.29,.44),(.226,.40),(.247,.24)],'hips','back',lift=.012,feat=dict(auto=2,hatch=[(.60,.30,.26,.20)]))
    ch('flank_a.L',[(.03,.41),(.10,.41),(.125,.60),(.10,.78),(.03,.78)],'hips','hips',feat=dict(auto=3))
    ch('belly_a.L',[(.03,.80),(.11,.80),(.20,.88),(s-.006,.84),(s-.006,.992),(.03,.992)],'hips','belly',feat=dict(auto=4,vent=[(.70,.55,.30,.12,5,0)]),tag='belly')
    ch('side_a.L',[(.335,.62),(s-.006,.56),(s-.006,.825),(.30,.86)],'hips','belly',feat=dict(auto=5),tag='belly')
    # the half that swings
    ch('shoulder_a.L',[(s+.006,.045),(.66,.045),(.70,.20),(.665,.41),(s+.006,.40)],'half.L','shoulders',lift=.018,feat=dict(auto=6,hatch=[(.28,.62,.30,.22)],vent=[(.72,.45,.36,.18,7,0)]))
    ch('shoulder_b.L',[(.672,.045),(.86,.045),(.88,.30),(.83,.43),(.678,.42),(.713,.20)],'half.L','shoulders',lift=(.034,.012),feat=dict(auto=7))
    ch('side_b.L',[(s+.006,.415),(.60,.425),(.66,.53),(.62,.70),(s+.006,.70)],'half.L','chest',lift=.008,feat=dict(auto=8,vent=[(.36,.5,.42,.24,8,0)]))
    ch('side_c.L',[(.612,.43),(.83,.45),(.80,.60),(.69,.70),(.633,.70),(.672,.53)],'half.L','chest',lift=.02,feat=dict(auto=9,hatch=[(.55,.42,.22,.16)]))
    ch('belly_b.L',[(s+.006,.715),(.62,.715),(.665,.84),(.655,.992),(s+.006,.992)],'half.L','belly',feat=dict(auto=10,cuts=[[(0,.5),(1,.5)]]),tag='belly')
    ch('keel.L',[(.632,.715),(.70,.715),(.82,.62),(.93,.66),(.965,.992),(.668,.992),(.678,.84)],'half.L','chest',lift=.018,feat=dict(auto=11),tag='belly')
    ch('collar.L',[(.873,.045),(.985,.045),(.985,.60),(.94,.64),(.842,.59),(.845,.45),(.893,.31)],'half.L','neck',lift=(.02,.045),feat=dict(auto=12))
    # what shows through the gap beside the hip: tanks, radiator, pipes
    for i,(z,r) in enumerate(((3.92,.075),(3.72,.075))): x=TORSO.at(TORSO.s_y(-.72),.44)[0]-.075; g.lathe((x,-1.04,z),(0,1,0),[(0,r*.6),(.03,r),(.42,r),(.45,r*.6)],16,'steel' if i else 'brass',bone='hips'); [g.lathe((x,-1.04+q,z),(0,1,0),[(0,r*1.02),(.006,r*1.1),(.03,r*1.1),(.036,r*1.02)],16,'dark',cap=(0,0),bone='hips') for q in(.09,.32)]
    x=TORSO.at(TORSO.s_y(.75),.52)[0]-.06
    for i in range(9): g.box(M4(None,(x,.62+.034*i,3.70)),.12,.010,.40,'steel',.002,bone='hips')
    for z in(3.49,3.91): g.box(M4(None,(x,.755,z)),.14,.34,.04,'dark',.008,bone='hips')
    g.hose([(x+.04,.95,3.88),(x+.10,1.02,3.7),(x+.02,1.12,3.52),(.30,1.2,3.4)],.028,8,bone='hips'); g.hose([(.60,-.55,3.92),(.66,-.42,3.98),(.60,-.25,4.05),(.50,-.1,4.02)],.026,8,'brass',bone='hips'); g.hose([(.60,-.55,3.72),(.67,-.40,3.70),(.60,-.22,3.60)],.024,8,bone='hips')
    ch('shoulder_c.L',[(.40,.10),(.56,.10),(.60,.22),(.565,.34),(.43,.34)],'half.L','shoulders',lift=.046,thick=.03,feat=dict(auto=13,vent=[(.5,.5,.24,.20,6,0)]))
    ch('back_c.L',[(.245,.10),(s-.02,.10),(s-.02,.32),(.285,.33),(.262,.24)],'hips','back',lift=.040,thick=.03,feat=dict(auto=14))
    ch('keel_b.L',[(.715,.72),(.80,.66),(.87,.70),(.90,.90),(.73,.90),(.70,.82)],'half.L','chest',lift=.044,thick=.028,feat=dict(auto=15),tag='belly')
    # hinge posts on the outside edge, so the split has something to turn on
    for z,b in((4.18,.30),(3.42,.52),(3.02,.70)):
        p,n=grid(TORSO,SPL,b); c=A(p[0]-.02,p[1],p[2]); g.cyl(c-A(0,0,.10),c-A(0,0,.035),.05,14,'steel',bone='hips'); g.cyl(c-A(0,0,.030),c+A(0,0,.030),.052,14,'brass',bone='half.L'); g.cyl(c+A(0,0,.035),c+A(0,0,.10),.05,14,'steel',bone='hips')
    # back of the seat bay: the wall between the hips and the part that opens
    c=TORSO.at(np.full(24,SPL-.004),np.linspace(0,1,24)); n=TORSO.nat(np.full(24,SPL-.004),np.linspace(0,1,24)); q=c-n*.08; po=[(p[0],p[2]) for p in q]; po=[(max(x,0.),z) for x,z in po]
    m=M4(np.stack([A(1,0,0),A(0,0,1),A(0,-1,0)],1),(0,-1.09,0)); g.plate(m,po,.05,'inner',.008,bone='hips'); rib(g,TORSO,SPL-.006,0,1,.10,.06,.07,'steel',18)
    for z in(3.0,3.35,4.15,4.45): g.beam((.04,-1.155,z),(.66 if z<4.3 else .5,-1.155,z),.05,.045,'dark')
# ================= neck =================
def neck():
    g=FL; bs=['half.L','neck1.L','neck2.L','neck3.L','neck4.L','neck5.L','head.L']; ys=[-3.46]+[y for y,_ in NK][1:]+[-4.74,-4.9]; sy=lambda y: NECK.s_y(y); cut=[0,.13,.31,.49,.67,.83,.97]
    bone=['neck1.L','neck2.L','neck3.L','neck4.L','neck5.L']
    # bellows: a soft ribbed sleeve that bends with the neck
    a=np.linspace(0,1,36); wt=[]; kk=[.02,.20,.38,.56,.74,.92]; bb=['half.L']+bone
    kk=[0.0,.12,.31,.50,.68,.86]
    for x in a:
        i=max(0,min(len(kk)-2,int(np.searchsorted(kk,x,'right')-1))); t=min(1,max(0,(x-kk[i])/(kk[i+1]-kk[i]))); t=t*t*(3-2*t); wt.append(((bb[i],1-t),(bb[i+1],t)) if 0<t<1 else ((bb[i+(t>=1)],1.),))
    na,nb=36,12; u,v=np.meshgrid(a,np.linspace(0,1,nb),indexing='ij'); ins=np.where(np.arange(na)%2,.085,.11)[:,None,None]; Pp=NECK.at(u,v)-NECK.nat(u,v)*ins; Pp[...,0]=np.maximum(Pp[...,0],0.); V=Pp.reshape(-1,3); F=[(i*nb+k,(i+1)*nb+k,(i+1)*nb+k+1,i*nb+k+1) for i in range(na-1) for k in range(nb-1)]
    n=np.cross(V[F[0][1]]-V[F[0][0]],V[F[0][3]]-V[F[0][0]]); F=[f[::-1] for f in F] if <email>(0.,.0)<0 else F; g.add(V,F,'rubber',w=[w for w in wt for _ in range(nb)])
    # collars, each one tucked under the next like a lobster tail
    for i in range(5):
        a0,a1=cut[i],cut[i+1]+.035; nm='neck_%s.L'%'abcde'[i]; p=piece(nm,bone[i],'neck')
        panel(p,NECK,[(a0,.02),(a1-.01,.02),(a1+.012,.25),(a1-.004,.50),(a0+.010,.50),(a0+.022,.25)],nm,lift=(.050,.012),bone=bone[i],feat=dict(auto=20+i),step=.12)
        nm2='throat_%s.L'%'abcde'[i]; p=piece(nm2,bone[i],'neck'); panel(p,NECK,[(a0+.012,.525),(a1-.02,.525),(a1-.035,.80),(a1-.04,.985),(a0-.01,.985),(a0,.80)],nm2,lift=(.032,.006),bone=bone[i],feat=dict(auto=30+i),step=.12,tag='belly')
    # inside faces of the two halves + hoses
    for i in range(5):
        a0,a1=cut[i]+.01,cut[i+1]-.012; q0,q1=NECK.at(np.array([a0,a0,a1,a1]),np.array([0.02,.98,.98,.02])),None; po=[(p[1],p[2]) for p in q0]; m=M4(np.stack([A(0,1,0),A(0,0,1),A(1,0,0)],1),(.004,0,0)); c=np.mean(po,0); po=[(c+(np.array(p)-c)*.80) for p in po]; g.plate(m,po,.05,'inner',.008,bone=bone[i],r=.05)
        c3=A(.0,c[0],c[1]); g.lathe(c3+A(.0015,0,0),A(-1,0,0),[(-.02,.09),(0.0,.085),(0.0,.06)],20,'glow2',bone=bone[i],cap=(0,0)); g.lathe(c3+A(.03,0,0),A(-1,0,0),[(0,.05),(.026,.05)],12,'steel',bone=bone[i])
    for b,r in((.30,.022),(.36,.016),(.70,.026)): pts=[grid(NECK,x,b)[0]-grid(NECK,x,b)[1]*.10 for x in(.0,.2,.4,.6,.8,.97)]; g.hose(pts,r,7,'rubber',4,bones=['half.L','neck1.L','neck2.L','neck3.L','neck5.L','head.L'])
    piston(FL,'pn1.L',grid(TORSO,.90,.55)[0]*A(.80,1,1),'half.L',grid(NECK,.50,.62)[0]*A(.80,1,1),'neck3.L',.036); piston(FL,'pn2.L',grid(NECK,.40,.30)[0]*A(.80,1,1),'neck2.L',H(.20,.02,.14),'head.L',.032)
# ================= head =================
def head():
    g=FL; b='head.L'
    liner(g,SKULL,.0,.985,0,.985,.055,'dark',16,14,bone=b)
    s=S_
    def ch(nm,cage,pts,bone,group,**k): p=piece(nm,bone,group); panel(p,cage,pts,nm,bone=bone,step=.085,**k); return p
    ch('crown.L',SKULL,[(.0,.012),(.44,.012),(.47,s[1]),(.445,s[2]+.018),(.20,s[2]+.03),(.0,s[2]+.02)],b,'head',lift=(.012,.028),thick=.035,feat=dict(auto=40),gap=.005,r=.02)
    ch('nose.L',SKULL,[(.452,.012),(.995,.012),(.995,s[4]-.03),(.90,s[4]-.045),(.60,s[3]-.01),(.50,s[3]-.03),(.462,s[2]+.02),(.482,s[1])],b,'head',lift=.012,feat=dict(auto=41,vent=[(.86,.62,.13,.05,3,8)]),gap=.005,r=.02)
    ch('cheek.L',SKULL,[(.0,s[2]+.035),(.205,s[2]+.045),(.262,s[3]+.03),(.275,s[4]+.01),(.25,s[5]-.01),(.10,s[5]-.01),(.0,s[4]+.04)],b,'head',lift=.018,feat=dict(auto=42),gap=.005,r=.02)
    ch('lip.L',SKULL,[(.285,s[4]+.005),(.40,s[4]-.015),(.505,s[3]+.0),(.60,s[3]+.005),(.90,s[4]-.03),(.985,s[4]-.01),(.985,s[5]-.012),(.262,s[5]-.012)],b,'head',lift=.006,feat=dict(auto=43),gap=.005,r=.015)
    # brow: a heavy hood that cuts across the top of the eye
    m=[H(.385,.30,.40),H(.475,.46,.375),H(.43,.70,.285),H(.285,.93,.215)]; g.sweep([m[0]+(m[1]-m[0])*t for t in np.linspace(0,1,4)]+[m[1]+(m[2]-m[1])*t for t in np.linspace(.25,1,4)]+[m[2]+(m[3]-m[2])*t for t in np.linspace(.3,1,3)],[(-.10,-.045),(.045,-.055),(.075,-.02),(.03,.045),(-.10,.05)],mat='dark',tint=(2.2,2.2,2.2),bone=b,scale=[.6,.85,1,1.05,1.08,1.08,1.05,.95,.85,.65,.40])
    # the eye: a narrow lens deep in its socket, looking forward and out
    e=H(.350,.60,.165); d=nrm(HM[:3,:3]@A(.78,-.60,-.12)); B=basis(d); q=lambda r,h,z:[e+d*z+B[:,0]*math.cos(a)*r+B[:,1]*(math.sin(a)*h) for a in np.arange(20)*math.pi/10]
    def disc(r,h,z0,r2,h2,z1,mat,**k): V=q(r,h,z0)+q(r2,h2,z1); g.add(V,[(i,(i+1)%20,20+(i+1)%20,20+i) for i in range(20)],mat,bone=b,**k)
    disc(.13,.092,-.10,.13,.092,-.01,'steel'); disc(.13,.092,-.01,.105,.070,.004,'steel'); disc(.105,.070,.004,.088,.055,-.03,'dark'); disc(.088,.055,-.028,.070,.042,-.026,'glow'); disc(.070,.042,-.026,.018,.036,-.004,'glow',tint=(1,.55,.35)); g.add(q(.018,.036,-.003),[tuple(range(20))],'glass',bone=b)
    g.add(q(.088,.055,-.040),[tuple(range(20))],'dark',bone=b)
    # little horns in front of the eye and along the nose
    for f,x,h,l in((.86,.255,.325,.10),(1.08,.150,.35,.075),(1.28,.135,.345,.06)): g.sweep([H(x,f,h-.03),H(x+.012,f-.03,h+l*.55),H(x+.02,f-.085,h+l)],[(-.045,-.022),(.045,-.022),(.05,.012),(0,.03),(-.05,.012)],mat='steel',bone=b,scale=[1.25,.75,.12],N=[(0,-1,.3)]*3)
    # gum bars and steel teeth
    lip=lambda f: grid(SKULL,f/1.765,s[5]-.012)
    fs=np.linspace(.50,1.72,22); g.sweep([lip(f)[0]*A(1,1,1)+A(-.045,0,-.004) for f in fs],[(-.05,-.022),(.012,-.022),(.012,.03),(-.05,.03)],mat='steel',bone=b,N=[(0,0,1)]*22)
    def tooth(p,L,r,dn,lean,bone):
        ax=nrm(A(0,0,dn)+A(0,1,0)*lean); P=[p+ax*L*t+A(0,1,0)*(L*.22*t*t) for t in(0,.3,.6,.85,1)]; g.sweep(P,[(math.cos(a)*r*.62,math.sin(a)*r) for a in np.arange(7)*2*math.pi/7],mat='chrome',N=[(0,1,.01)]*5,scale=[1,.9,.62,.30,.03],bone=bone,tint=(.86,.80,.70)); g.lathe(p-ax*.012,ax,[(0,r*1.18),(.022,r*1.2),(.03,r*.98)],8,'dark',cap=(0,0),bone=bone)
    rnd=random.Random(5)
    for i,f in enumerate(np.linspace(.56,1.69,12)): p,_=lip(f); L=(.13+.095*math.sin(min(1,i/7)*math.pi*.62+.3)*(1 if i%3 else 1.2))*(1 if i<10 else .74); tooth(p+A(-.030,0,-.006),L,.032+.007*(L>.19),-1,.10+rnd.random()*.08,b)
    # lower jaw
    bj='jaw.L'; jl=lambda f: grid(JAWC,(f-.02)/1.67,.0)
    liner(g,JAWC,.0,.985,.0,.985,.045,'dark',12,9,bone=bj)
    ch('jaw_a.L',JAWC,[(.0,.05),(.30,.05),(.355,.30),(.33,.62),(.30,.985),(.0,.985)],bj,'jaw',lift=.012,feat=dict(auto=44),gap=.005,r=.02)
    ch('jaw_b.L',JAWC,[(.312,.05),(.985,.05),(.985,.985),(.312,.985),(.342,.62),(.367,.30)],bj,'jaw',lift=.006,feat=dict(auto=45),gap=.005,r=.02)
    fs=np.linspace(.42,1.66,18); g.sweep([jl(f)[0]+A(-.035,0,.004) for f in fs],[(-.045,-.03),(.012,-.03),(.012,.02),(-.045,.02)],mat='steel',bone=bj,N=[(0,0,1)]*18)
    for i,f in enumerate(np.linspace(.60,1.62,11)): p,_=jl(f); tooth(p+A(-.030,0,.012),.085+.045*math.sin(i*.4+.3)+.016*(i%2),.025,1,-.02,bj)
    # floor of the mouth, tongue plates, throat light
    q=[H(.0,.10,-.42),H(.30,.12,-.42),H(.25,.7,-.44),H(.17,1.2,-.42),H(.08,1.58,-.38),H(.0,1.60,-.38)]; g.add(q,[(0,1,2,3,4,5)[::-1]],'dark',bone=bj)
    for i in range(6): f=.42+i*.17; g.box(M4(HM[:3,:3]@rx(-4),H(.045,f,-.385+.010*math.sin(i))),.09-.006*i,.155,.03,'rubber',.012,bone=bj)
    g.box(M4(HM[:3,:3],H(.10,.16,-.31)),.20,.03,.10,'glow',.01,bone=b)
    end=lambda C,a,k=.97: [((q[0])*k,q[1],q[2]) for q in C.at(np.full(15,a),np.linspace(0,1,15))]
    inv=np.linalg.inv(HM)
    def cap(C,a,th,bn,mat,k=.98,grow=0.):
        q=ap(inv,np.array(end(C,a))); c=q.mean(0); f=-q[:,1].mean(); po=[(max(.004,c[0]+(x-c[0])*k),c[2]+(z-c[2])*k) for x,_,z in q]; g.plate(HM@M4(np.stack([A(1,0,0),A(0,0,1),A(0,-1,0)],1),(0,-f+.0,0)),po,th,mat,.014,bone=bn); return c,f
    c,f=cap(SKULL,.965,.075,b,'dark'); 
    for i in range(4): g.box(HM@M4(ry(12),(.074-.006*i,-f-.072,.115-.042*i)),.085,.02,.016,'steel',.004,bone=b)
    cap(JAWC,.965,.05,bj,'dark')
    # jaw joint, jaw pistons, ear drum
    jt=H(.36,.10,-.24); g.drum(jt+A(.03,0,0),(1,0,0),.115,.16,'steel',22,8,bone=b,cap2='brass'); g.cyl(H(.0,.10,-.24),H(.34,.10,-.24),.05,12,'dark',bone=b)
    piston(FL,'pj.L',H(.41,.17,-.10),'head.L',H(.40,.47,-.40),'jaw.L',.032)
    # the flat inside faces of the split head: a plate with windows, the works behind it
    po=[(-f,h) for f,h in((.03,.31),(.25,.40),(.5,.41),(.72,.36),(1.0,.31),(1.30,.27),(1.52,.2),(1.66,.06),(1.66,-.20),(.03,-.24))]; m=HM@M4(np.stack([A(0,1,0),A(0,0,1),A(1,0,0)],1),(.004,0,0)); rr=lambda f0,f1,h0,h1,r=.04: pround(ccw([(-f0,h0),(-f1,h0),(-f1,h1),(-f0,h1)]),r)
    g.plate(m,po,.03,'inner',.006,bone=b,r=.04,holes=[rr(.10,.52,-.13,.28,.06),rr(.60,.92,-.12,.22),rr(1.0,1.42,-.10,.15),rr(1.50,1.60,-.12,.02,.02)])
    c=lambda f,h,x=.0: H(x,f,h); X_=(1,0,0)
    g.lathe(c(.31,.08,.03),X_,[(0,.10),(.01,.125),(.05,.125),(.06,.10)],20,'dark',bone=b); g.lathe(c(.31,.08,.02),X_,[(0,.055),(-.0,.085),(.02,.085)],20,'glow',cap=(1,0),bone=b); g.bolts(c(.31,.08,.03),(-1,0,0),.112,8,r=.009,bone=b)
    for a in range(6): q=math.radians(60*a+30); g.hose([c(.31+math.cos(q)*.11,.08+math.sin(q)*.11,.05),c(.31+math.cos(q)*.17,.08+math.sin(q)*.15,.035),c(.31+math.cos(q)*.20,.08+math.sin(q)*.17,.10)],.010,6,('rubber','brass')[a%2],3,bone=b)
    for f,h,r,t in((.70,.10,.075,12),(.81,-.02,.060,10),(.70,-.06,.045,8)):
        g.lathe(c(f,h,.02),X_,[(0,r*.3),(.006,r*.9),(.03,r*.9),(.036,r*.3)],t*2 if DET>=1 else t,'steel' if t!=10 else 'brass',bone=b)
        if DET>=1:
            for a in range(t): q=2*math.pi*a/t; g.box(M4(HM[:3,:3]/HS@rx(math.degrees(q)),c(f,h,.035)+HM[:3,:3]/HS@A(0,-math.sin(q)*r*0+math.cos(q)*r,math.sin(q)*r)),.024,.022,.016,'steel' if t!=10 else 'brass',.003,bone=b)
    for i in range(4): g.lathe(c(1.05+.095*i,.025,.05),HM[:3,:3]@A(0,0,1),[(-.10,.030),(-.09,.036),(.09,.036),(.10,.030)],12,'brass' if i%2 else 'steel',bone=b)
    g.hose([c(.55,.2,.05),c(.75,.21,.03),c(1.0,.12,.03),c(1.2,.13,.05),c(1.45,.02,.03)],.014,6,bone=b); g.hose([c(.50,-.08,.05),c(.8,-.10,.03),c(1.2,-.08,.03),c(1.5,-.08,.05)],.012,6,'brass',bone=b)
    for f,h in((.06,.24),(.56,.34),(.96,.25),(1.46,.12),(.06,-.17),(.56,-.17),(.96,-.17),(1.46,-.16)): g.lathe(c(f,h,.0035),(-1,0,0),[(-.01,.026),(.0025,.022)],10,'brass',bone=b)
    po=[(-f,h) for f,h in((.05,-.33),(.6,-.36),(1.1,-.35),(1.58,-.345),(1.62,-.41),(1.3,-.50),(.7,-.58),(.1,-.50))]; m=HM@M4(np.stack([A(0,1,0),A(0,0,1),A(1,0,0)],1),(.004,0,0)); g.plate(m,po,.03,'inner',.006,bone=bj,r=.03)
# ================= tail =================
def tail():
    g=FC; seg=[J['tail%d'%(i+1)][1] for i in range(TL)]+[TEND]
    for i in range(TL):
        a,b=seg[i],seg[i+1]; bn='tail%d'%(i+1); d=nrm(b-a); L=np.linalg.norm(b-a); s0=TAIL.s_y(a[1]); s1=TAIL.s_y(b[1]); r=float(np.linalg.norm(TAIL.at(s0,.35)-A(0,a[1],a[2])))*.62; r1=float(np.linalg.norm(TAIL.at(s1,.35)-A(0,b[1],b[2])))*.62
        g.lathe(a,d,[(.0,r*.55),(.02,r*.95),(L*.16,r),(L*.18,r*.72),(L*.80,r1*.72),(L*.82,r1*.98),(L*.97,r1*.92),(L,r1*.5)],16,'dark',bone=bn)
        for k in range(3): z=L*(.28+.17*k); rr=r+(r1-r)*(.28+.17*k); g.lathe(a+d*z,d,[(0,rr*.70),(.008,rr*.86),(.045,rr*.86),(.053,rr*.70)],16,'steel',bone=bn,cap=(0,0))
        h=.30*(1-i/TL)+.05; m=M4(np.stack([d,nrm(np.cross(A(1,0,0),d)),A(1,0,0)],1),a+d*L*.1-A(.02,0,0)); 
        if i<9: g.plate(m,[(0,0),(L*.7,0),(L*.62,-r*1.0),(L*.2,-r*1.12)],.04,'steel',.006,bone=bn)
        # hoses along the sides
    for x,z,r in((.62,.25,.026),(.62,-.30,.022)):
        pts=[]; bb=[]
        for i in range(10): p=seg[i]; w=TAIL.at(TAIL.s_y(p[1]),.42 if z>0 else .62); pts.append(A(w[0]*.74,p[1],p[2]+(w[2]-p[2])*.8)); bb.append('tail%d'%(i+1))
        FL.hose(pts,r,7,'rubber',4,bones=bb)
    for i in range(TL):
        bn='tail%d'%(i+1); a,b=seg[i],seg[i+1]; s0=TAIL.s_y(a[1])-.004; s1=TAIL.s_y(b[1])+.022*(1-i/TL)+.004; s1=min(s1,.985); nm='tail_%s.L'%'abcdefghijkl'[i]; grp='tail1' if i<4 else 'tail2' if i<8 else 'tail3'
        p=piece(nm,bn,grp); w=(s1-s0); panel(p,TAIL,[(s0,.02),(s1-w*.10,.02),(s1+w*.06,.22),(s1-w*.02,.52),(s0+w*.04,.52),(s0+w*.10,.22)],nm,lift=(.012,.046*(1-i/TL)+.012),bone=bn,feat=dict(auto=50+i),step=.13,thick=.028 if i<8 else .018,ch=.007 if i<8 else .004,r=.03 if i<8 else .012)
        if i<9: q=piece('under_%s.L'%'abcdefghijkl'[i],bn,grp); panel(q,TAIL,[(s0+w*.06,.56),(s1-w*.06,.56),(s1-w*.14,.80),(s1-w*.16,.985),(s0+w*.0,.985),(s0+w*.02,.80)],q.name,lift=(.004,.026*(1-i/TL)+.004),bone=bn,feat=dict(auto=70+i),step=.13,tag='belly',thick=.024,ch=.006)
