# the face: skull, beak, jaw, horns, and the big frill with its row of loose edge plates
from trike_body import *
S_K=SKULL.tk; R3=HM[:3,:3]; RU=R3/HS
hd=lambda x,f,h: nrm(R3@A(x,-f,h))       # a direction in the head's own space
def tube(Pt,r,nu=100,nv=48):
    """a bent, tapering round body. Pt = points along the middle, r = radius at each"""
    Pt=np.asarray(Pt,float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Pt,axis=0),axis=1))]; s/=s[-1]
    def fr(a): 
        C=pchip(s,Pt,a); T=nrm(pchip(s,Pt,np.clip(a+.01,0,1))-pchip(s,Pt,np.clip(a-.01,0,1))); X=nrm(np.cross(T,np.broadcast_to(hd(1,0,0),T.shape))); return C,T,X,np.cross(T,X)
    def fn(u,v): C,T,X,Y=fr(u[:,0]); q=v*2*math.pi; R=pchip(s,np.asarray(r,float)[:,None],u[:,0])[:,0]; return C[:,None]+(X[:,None]*np.cos(q)[...,None]+Y[:,None]*np.sin(q)[...,None])*R[:,None,None]
    c=Surf(fn,lambda P_: P_-P_.mean(1,keepdims=True),nu,nv); c.fr=fr; c.r=lambda a: float(np.interp(a,s,r)); return c
HP=[H(.262,.40,.33),H(.318,.545,.62),H(.375,.79,.88),H(.420,1.10,1.055),H(.440,1.44,1.12)]; HORN=tube(HP,[.150,.132,.106,.072,.022])
NP=[H(0,.98,.25),H(0,1.045,.42),H(0,1.13,.56),H(0,1.235,.655)]; NHORN=tube(NP,[.125,.095,.060,.016],70,40)
def headpanel(nm,cage,pts,bone,group,mir=True,**k): p=piece(nm,bone,group,mir); panel(p,cage,pts,nm,bone=bone,**{**dict(step=.085,gap=.005,r=.02),**k}); return p
def head():
    g=FL; b='head'; s=S_K; ch=headpanel; fa_=lambda f: float(np.interp(f,[q[0] for q in SK],SKULL.us))
    liner(g,SKULL,.0,1.,0,.985,.055,'dark',dn(13,9),dn(12,8),bone=b,mid=True)
    ch('crown.L',SKULL,[(.0,.012),(fa_(.50),.012),(fa_(.56),s[1]),(fa_(.53),s[2]-.01),(fa_(.20),s[2]+.02),(.0,s[2]+.02)],b,'head',lift=(.012,.026),thick=.035,feat=dict(auto=40))
    ch('nose.L',SKULL,[(fa_(.515),.012),(fa_(1.14),.012),(fa_(1.14),s[2]+.02),(fa_(1.09),s[2]+.02),(fa_(1.04),s[3]-.115),(fa_(.90),s[3]-.105),(fa_(.82),s[3]-.03),(fa_(.68),s[3]-.02),(fa_(.60),s[2]+.03),(fa_(.575),s[1])],b,'head',lift=.012,feat=dict(auto=41))
    ch('cheek.L',SKULL,[(.0,s[2]+.035),(fa_(.19),s[2]+.035),(fa_(.27),s[3]),(fa_(.27),s[4]-.01),(fa_(.16),s[4]+.02),(.0,s[4]-.02)],b,'head',lift=.018,feat=dict(auto=42))
    ch('jugal.L',SKULL,[(.0,s[4]-.005),(fa_(.16),s[4]+.035),(fa_(.285),s[4]+.005),(fa_(.40),s[4]+.03),(fa_(.33),s[5]-.03),(fa_(.20),s[5]+.004),(fa_(.04),s[5]+.002),(.0,s[5]-.04)],b,'head',lift=.034,feat=dict(auto=43))
    ch('lip.L',SKULL,[(fa_(.285),s[3]+.055),(fa_(.60),s[3]+.02),(fa_(.82),s[3]+.01),(fa_(.90),s[3]+.085),(fa_(1.04),s[3]+.085),(fa_(1.14),s[3]+.05),(fa_(1.14),s[5]-.05),(fa_(.90),s[5]-.062),(fa_(.43),s[5]-.045),(fa_(.415),s[4]+.02)],b,'head',lift=.010,feat=dict(auto=44))
    # beak: the dark hook at the front, on a steel core with a cutting edge
    liner(g,BEAK,0,1,0,1,.020,'dark',dn(12,8),dn(9,6),bone=b,mid=True); ch('beak_a.L',BEAK,[(.05,.008),(.93,.008),(.93,.60),(.55,.655),(.05,.655)],b,'head',lift=.008,thick=.018,ch=.006,feat=dict(auto=45),r=.012,gap=.003); v=np.linspace(.04,.97,14); e=.660
    g.sweep(BEAK.at(v,np.full(14,e))-BEAK.nat(v,np.full(14,e))*.004,[(-.018,-.022),(.014,-.016),(.020,.0),(.006,.012),(-.018,.010)],N=BEAK.nat(v,np.full(14,e)),mat='steel',bone=b,scale=np.linspace(1.1,.55,14))
    FC.sweep([H(0,1.545,-.225),H(0,1.590,-.310),H(0,1.612,-.385),H(0,1.606,-.455),H(0,1.572,-.518)],circ(.046,9),mat='steel',scale=[.30,.86,.92,.62,.10],bone=b)
    # nostril: a round air intake with fins
    c=H(.256,.975,.045); d=hd(.93,.30,.14); B=basis(d,HM[:3,2]/HS)
    g.lathe(c-d*.05,d,[(0,.112),(.055,.112),(.075,.100),(.078,.082),(.040,.074),(.0,.070)],24,'steel',bone=b,cap=(1,0)); g.lathe(c-d*.02,d,[(0,.076),(.002,.0)],16,'dark',bone=b,cap=(0,0)); g.bolts(c+d*.024,d,.094,7,r=.0085,bone=b)
    for i in range(4): t=-.045+.030*i; w=math.sqrt(.074**2-t*t); g.beam(c+B[:,1]*t-B[:,0]*w+d*.012,c+B[:,1]*t+B[:,0]*w+d*.012,.034,.007,'dark',up=nrm(d+B[:,1]*.8),bone=b,c=.002)
    # eye: round and calm, set deep, lids of steel
    e=H(.338,.475,.165); d=hd(.88,.44,.02); B=basis(d,HM[:3,2]/HS); X,Y=B[:,0],B[:,1]
    g.lathe(e-d*.09,d,[(0,.150),(.085,.150),(.105,.138),(.108,.118),(.060,.110)],26,'steel',bone=b,cap=(1,0)); g.lathe(e-d*.035,d,[(0,.112),(.001,0)],18,'dark',bone=b,cap=(0,0)); g.bolts(e+d*.014,d,.130,9,r=.008,bone=b)
    g.lathe(e-d*.032,d,[(0,.088),(.018,.084),(.030,.072),(.036,.052)],24,'glow',bone=b,cap=(0,0)); g.lathe(e-d*.032,d,[(0,.108),(.016,.104),(.018,.084)],24,'brass',bone=b,cap=(0,0)); q=[e+d*.0045+X*math.cos(t)*.054+Y*math.sin(t)*.046 for t in np.arange(18)*math.pi/9]; g.add(q,[tuple(range(18))],'glass',bone=b); hl=e+d*.0065+X*.018+Y*.020; g.lathe(hl,d,[(0,.009),(.001,.0)],8,'glow2',bone=b,cap=(0,0))
    def lid(t0,t1,sc,mat,flip=1):
        n1,n2=dn(11,8),dn(5,3); V=[]
        for i in range(n1):
            a=math.pi*i/(n1-1)
            for k in range(n2): t=t0+(t1-t0)*k/(n2-1); r=.118*sc; V.append(e-d*.045+X*math.cos(a)*r+(Y*math.sin(t)*flip+d*math.cos(t))*math.sin(a)*r*.86)
        V=np.array(V); F=[(i*n2+k,(i+1)*n2+k,(i+1)*n2+k+1,i*n2+k+1) for i in range(n1-1) for k in range(n2-1)]; f=F[len(F)//2]; n=np.cross(V[f[1]]-V[f[0]],V[f[3]]-V[f[0]]); F=[f[::-1] for f in F] if n@(V[f[0]]-(e-d*.045))<0 else F; g.add(V,F,mat,bone=b); g.add(V-d*.004,[f[::-1] for f in F],mat,bone=b)
    lid(math.radians(38),math.radians(100),1.,'dark'); lid(math.radians(52),math.radians(100),1.,'dark',-1)
    m=[H(.345,.20,.330),H(.418,.33,.335),H(.440,.47,.325),H(.392,.63,.285),H(.300,.80,.225)]; mm=pchip(np.linspace(0,1,5),np.array(m),np.linspace(0,1,11)); g.sweep(mm,[(-.10,-.045),(.040,-.055),(.075,-.02),(.035,.045),(-.10,.05)],mat='dark',tint=(2.2,2.2,2.2),bone=b,scale=[.5,.8,1,1.08,1.1,1.1,1.05,.95,.80,.60,.30])
    # cheek spike
    c=H(.500,.13,-.27); d=hd(.62,-.10,-.78); g.lathe(c-d*.03,d,[(0,.105),(.04,.108),(.06,.092),(.075,.074)],16,'dark',bone=b); g.sweep([c+d*t+hd(.35,-1,0)*(.10*t*t) for t in(.03,.12,.21,.29,.33)],circ(.070,9),mat='steel',tint=BONE,scale=[1.05,.92,.65,.30,.04],bone=b); g.lathe(c+d*.055,d,[(0,.070),(.008,.082),(.026,.080),(.032,.066)],14,'brass',cap=(0,0),bone=b)
    # gums and grinding teeth in the cheek
    lo=lambda f: grid(SKULL,fa_(f),s[5]-.022); jl=lambda f: grid(JAWC,(f-.02)/1.45,.0)[0]
    fs=np.linspace(.40,1.14,14); g.sweep([lo(f)[0]+A(-.050,0,.004) for f in fs],[(-.05,-.022),(.016,-.022),(.016,.04),(-.05,.04)],mat='steel',bone=b,N=[(0,0,1)]*14)
    for i,f in enumerate(np.linspace(.44,1.08,10)):
        p=lo(f)[0]+A(-.046,0,-.040); g.box(M4(RU@rz(-6)@rx(6),p),.052,.060,.078,'paint',.012,bone=b,tint=IV)
    # throat light, back wall of the mouth
    g.box(M4(RU,H(.10,.20,-.345)),.18,.03,.07,'glow',.01,bone=b)
    # ---- lower jaw
    bj='jaw'; liner(g,JAWC,.0,1.,.0,.985,.045,'dark',dn(11,8),dn(8,6),bone=bj,mid=True)
    ch('jaw_a.L',JAWC,[(.0,.05),(.27,.05),(.33,.30),(.31,.62),(.27,.985),(.0,.985)],bj,'jaw',lift=.012,feat=dict(auto=46)); ch('jaw_b.L',JAWC,[(.285,.05),(.735,.05),(.70,.40),(.735,.985),(.285,.985),(.325,.62),(.345,.30)],bj,'jaw',lift=.008,feat=dict(auto=47)); ch('beak_b.L',JAWC,[(.750,.02),(.985,.02),(.985,.985),(.750,.985),(.716,.40)],bj,'jaw',lift=.012,thick=.016,ch=.005,feat=dict(auto=48),r=.010,gap=.003)
    fs=np.linspace(.36,1.10,12); g.sweep([jl(f)+A(-.040,0,.0) for f in fs],[(-.045,-.03),(.012,-.03),(.012,.016),(-.045,.016)],mat='steel',bone=bj,N=[(0,0,1)]*12)
    for i,f in enumerate(np.linspace(.41,1.05,10)): g.box(M4(RU@rz(-6)@rx(-5),jl(f)+A(-.050,0,.036)),.046,.058,.060,'paint',.012,bone=bj,tint=IV)
    q=[H(.0,.08,-.43),H(.30,.10,-.43),H(.24,.6,-.44),H(.15,1.05,-.42),H(.05,1.3,-.38),H(.0,1.32,-.38)]; g.add(q,[(0,1,2,3,4,5)[::-1]],'dark',bone=bj)
    for i in range(5): g.box(M4(RU@rx(-4),H(.045,.36+i*.155,-.40)),.10-.007*i,.14,.03,'rubber',.012,bone=bj)
    jt=H(.375,.10,-.375); g.drum(jt+A(.02,0,0),(1,0,0),.095,.14,'steel',20,7,bone=b,cap2='brass'); g.cyl(H(.0,.10,-.36),H(.34,.10,-.36),.045,12,'dark',bone=b)
    piston(FL,'pj.L',H(.435,.315,-.17),'head',H(.350,.60,-.465),'jaw',.028)
def horns():
    for nm,C,bn,mir,a1 in(('horn',HORN,'head',True,.80),('nosehorn',NHORN,'head',False,.74)):
        g=piece(nm+('.L' if mir else ''),bn,'horns',mir); k=dict(bone=bn); aa=lambda a: [x[0] for x in C.fr(np.array([a]))]
        # core, collar, two half shells with a dark seam, rings, a bright steel point
        t=np.linspace(0,.97,12); CC=C.fr(t); g.sweep(CC[0],circ(1.,10),N=CC[2],mat='dark',scale=[C.r(x)*.74 for x in t],**k); c,T,X,Y=aa(.0); r=C.r(0)
        g.lathe(c-T*.05,T,[(0,r*1.34),(.045,r*1.38),(.075,r*1.30),(.080,r*1.12),(.110,r*1.10),(.115,r*1.0)],24,'dark',**k); g.bolts(c+T*.022,T,r*1.24,8,r=.0125,**k)
        for i in range(2): panel(g,C,[(.075,.012+.5*i),(a1,.018+.5*i),(a1,.482+.5*i),(.075,.488+.5*i)],nm+'_'+'ab'[i],lift=.0,thick=.014,ch=.005,gap=.002,r=.01,step=.095 if mir else .075,feat=dict(auto=60+i),bone=bn)
        for a,m,w in((.07,'brass',1.),(.30 if mir else .36,'steel',.8),(a1,'brass',.9)): c,T,X,Y=aa(a); r=C.r(a); h=.030*w; g.lathe(c-T*h*.5,T,[(0,r*.96),(h*.15,r*1.12),(h*.85,r*1.11),(h,r*.96)],20,m,cap=(0,0),**k)
        t=np.linspace(a1,1,7); CC=C.fr(t); e=(t-a1)/(1-a1); g.sweep(CC[0],circ(1.,12),N=CC[2],mat='chrome',tint=(.72,.72,.74),scale=[C.r(x)*(1.0-.35*q) if q<1 else .004 for x,q in zip(t,e)],**k)
def frill():
    g=FC; b='head'; fp=lambda th,q,off=0.: ap(HM,frillp(th,q,off)); nf=lambda th,q: grid(FRILL,fa(th),q)[1]
    # behind: a dark skin, spokes, hoops and stays, because the people riding look at this side
    liner(g,FRILL,fa(-105),fa(105),.0,.94,.040,'dark',dn(28,16),dn(6,4),back=.012,bone=b,bmat='paint',btint=(.30,.225,.115))
    for th in(-104,-90,-76,-62,-47,-32,-17,17,32,47,62,76,90,104):
        q=np.linspace(.0,.97,8); big=abs(th) in(17,47,76,104); g.sweep([fp(th,x,-.085 if big else -.070) for x in q],[(-.03,-.035),(.03,-.035),(.03,.03),(-.03,.03)] if big else [(-.012,-.025),(.012,-.025),(.012,.02),(-.012,.02)],N=[nf(th,x) for x in q],mat='steel' if big else 'dark',scale=np.linspace(1.35,.85,8),bone=b)
    for q,w,m in((.97,.034,'steel'),(.62,.026,'dark'),(.30,.026,'dark')): t=np.linspace(-106,106,dn(30,18)); g.sweep([fp(x,q,-.050 if q>.9 else -.090) for x in t],[(-w,-w*.8),(w,-w*.8),(w,w*.8),(-w,w*.8)],N=[nf(x,q) for x in t],mat=m,bone=b)
    h=FL
    for th,q,p in((17,.70,(.10,-.10,.20)),(47,.70,(.20,-.10,.12)),(76,.66,(.27,-.10,-.02))):
        a0=H(*p); a1=fp(th,q,-.12); u=nrm(a1-a0); h.cyl(a0,a1,.026,10,'steel',bone=b); h.lathe(a1-u*.05,u,[(0,.030),(.01,.044),(.05,.044),(.06,.030)],12,'brass',bone=b); h.box(M4(basis(nf(th,q)),fp(th,q,-.105)),.12,.12,.045,'dark',.01,bone=b)
    h.hose([H(.16,-.09,.10),fp(28,.35,-.13),fp(33,.60,-.12),fp(40,.88,-.11)],.016,7,bone=b); h.hose([H(.26,-.09,.0),fp(62,.35,-.13),fp(66,.60,-.12),fp(70,.88,-.11)],.016,7,'brass',bone=b)
    # front: one tall plate in the middle, five on each side
    F_=lambda nm,pts,mir=True,**k: headpanel(nm,FRILL,[(fa(t),q) for t,q in pts],b,'frill',mir,**{**dict(step=.10,thick=.032,r=.03,back='dark',lift=.006),**k})
    F_('frill_top',[(-19,.02),(19,.02),(16.4,.50),(19,.945),(-19,.945),(-16.4,.50)],False,lift=.020,feat=dict(auto=61,hatch=[(9,9,.1,.1)]))
    F_('frill_a.L',[(20.6,.02),(61,.02),(57,.30),(59,.505),(18,.505)],feat=dict(auto=62)); F_('frill_b.L',[(63,.02),(105,.02),(106.5,.49),(83,.525),(61,.505),(59,.30)],feat=dict(auto=63))
    F_('frill_c.L',[(18,.525),(48,.525),(52,.70),(49,.945),(20.5,.945)],feat=dict(auto=64)); F_('frill_d.L',[(49.8,.525),(60.5,.525),(82,.545),(79,.74),(81,.945),(50.8,.945),(53.8,.70)],feat=dict(auto=65)); F_('frill_e.L',[(83.8,.545),(106.5,.51),(106.5,.945),(82.8,.945),(80.8,.74)],feat=dict(auto=66))
    # the scalloped edge: every plate is its own piece, so they can be knocked off one at a time
    for i in range(9):
        th=i*11.9; w=6.1; hh=.165 if i%2==0 else .135; nm='rim_%s'%'abcdefghi'[i]+('' if i==0 else '.L'); R,r0=float(fR(th)),float(fr0(th)); q0=.925; q1=1+hh/(R-r0)
        sf=Surf(lambda a,bb: ap(HM,frillp(th+(a*2-1)*w*(1-.06*bb),q0+(q1-q0)*bb,.026+.050*(1-(a*2-1)**2)*(1-bb**2*.45)-.07*np.clip(q0+(q1-q0)*bb-1,0,1))),HM[:3,:3]@FN_,30,24); p=piece(nm,b,'frill',i>0)
        panel(p,sf,[(.0,.0),(1.,.0),(1.,.34),(.80,.72),(.60,.98),(.40,.98),(.20,.72),(.0,.34)],nm,lift=0.,thick=.055,ch=.010,gap=.005,r=.018,step=.08,back='dark',bone=b,feat=dict(auto=70+i))
        n=grid(sf,.5,.2)[1]
        for x in(.25,.75): c=grid(sf,x,.20)[0]; p.lathe(c-n*.004,n,[(0,.019),(.010,.019),(.016,.012)],6,'brass',cap=(0,1))
        p.box(M4(basis(n,hd(0,-.72,.69)),grid(sf,.5,.10)[0]-n*.075),.14,.10,.045,'dark',.01)
