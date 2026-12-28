# The flyer's wings: a jointed arm, a very long finger in four pieces, twelve ribs, and skin between them that folds like a fan.
from flyer_body import *
def flat(d,o,z=0.): d=nrm(d); return M4(np.stack([d,np.cross(UP,d),A(0,0,1)],1),A(*o)+A(0,0,z))
def circ(cx,cy,r,n=12): return [(cx+math.cos(a)*r,cy+math.sin(a)*r) for a in np.arange(n)*2*math.pi/n]
def arm():
    g=FL; d1=nrm(E_-S_); d2=nrm(W_-E_); d3=nrm(K_-W_); L1,L2,L3=[np.linalg.norm(q) for q in(E_-S_,W_-E_,K_-W_)]; Zu=A(0,0,1)
    # shoulder ball, upper arm: two forged plates tied by bars
    r=.178; g.lathe(S_-A(1,0,0)*r,A(1,0,0),[(r-math.cos(a)*r,math.sin(a)*r) for a in np.linspace(.35,math.pi-.35,dn(11,7))],dn(26,12),'chrome',bone='hum.L',tint=(.55,.56,.60))
    g.lathe(S_+d1*.10,d1,[(0,.135),(.03,.150),(.08,.150),(.11,.120)],24,'steel',bone='hum.L'); bolts(g,S_+d1*.18,d1,.120,8,r=.012,bone='hum.L')
    for z in(-.105,.065): g.plate(flat(d1,S_,z),[(.17,-.105),(L1*.55,-.095),(L1-.03,-.10),(L1-.03,.10),(L1*.55,.105),(.17,.115)],.040,'dark',.007,holes=[circ(L1*.40,0,.050),circ(L1*.62,0,.042)] if DET>=1 else (),bone='hum.L',r=.02)
    for t in(.30,.52,.74): g.cyl(S_+d1*L1*t-Zu*.10,S_+d1*L1*t+Zu*.10,.024,10,'steel',bone='hum.L')
    drum(g,E_,Zu,.128,.27,'steel',26,9,bone='hum.L',cap2='brass')
    # forearm: two tubes side by side
    y2=np.cross(Zu,d2); g.fork(E_,d2,Zu,.105,.24,.28,.030,'dark',bone='fore.L')
    for s,r in((-.052,.040),(.050,.034)): g.cyl(E_+d2*.14+y2*s,W_-d2*.07+y2*s*.8,r,14,'dark',bone='fore.L')
    for t in(.34,.60,.82): g.box(M4(np.stack([d2,y2,Zu],1),E_+d2*L2*t),.045,.20-.05*t,.095,'steel',.010,bone='fore.L')
    drum(g,W_,Zu,.096,.20,'steel',24,8,bone='fore.L',cap2='brass')
    # the long hand bone, and the knuckle the finger folds on
    y3=np.cross(Zu,d3); g.fork(W_,d3,Zu,.078,.20,.21,.024,'dark',bone='mc.L'); g.cyl(W_+d3*.10,K_-d3*.07,.052,16,'dark',bone='mc.L')
    for t in(.32,.52,.72): g.lathe(W_+d3*L3*t,d3,[(0,.053),(.008,.066),(.038,.066),(.046,.053)],16,'steel' if t!=.52 else 'brass',cap=(0,0),bone='mc.L')
    drum(g,K_,Zu,.118,.17,'steel',28,10,bone='mc.L',cap2='brass')
    nt=20
    if DET>=1:
        for z in(-.105,.105): g.lathe(K_+Zu*(z-.011),Zu,[(0,.060),(.002,.098),(.020,.098),(.022,.060)],nt,'brass',bone='fin1.L'); [g.box(M4(rz(360*i/nt),K_+Zu*z+rz(360*i/nt)@A(.103,0,0)),.018,.017,.018,'brass',.002,bone='fin1.L') for i in range(nt)]
    # the finger
    pts=[K_,F2,F3,F4,FT]; rr=[.088,.068,.054,.041,.014]
    for i in range(4):
        a,b=pts[i],pts[i+1]; d=nrm(b-a); L=np.linalg.norm(b-a); bn='fin%d.L'%(i+1); r0=rr[i]; g.fork(a,d,Zu,r0*.98,r0*2.3,(.19,.115,.095,.075)[i],(.020,.016,.013,.010)[i],'dark',bone=bn); g.cyl(a+d*r0*1.4,b-d*rr[i+1]*(.6 if i<3 else 0),r0*.52,12,'dark',r2=rr[i+1]*.62 if i<3 else .008,bone=bn)
        if i<3: drum(g,b,Zu,rr[i+1]*1.12,(.105,.088,.068)[i],'steel',18,6,bone=bn,cap2='brass')
    # the wing hand: a post, a flat palm with a rubber sole, three claws. it is the front foot when it walks
    g.beam(K_+A(0,-.06,0),HAND+A(0,.01,0),.085,.12,'dark',up=X,bone='mc.L'); drum(g,HAND,Zu,.058,.17,'steel',18,6,bone='mc.L',cap2='brass')
    p=HAND; b='hand.L'; g.cyl(p+A(.02,0,0),p+A(.13,-.02,0),.045,14,'dark',bone=b); g.box(M4(None,p+A(.125,-.045,0)),.060,.24,.20,'dark',.016,bone=b); g.box(M4(None,p+A(.166,-.040,0)),.038,.25,.22,'rubber',.012,bone=b); [g.box(M4(None,p+A(.1835,-.13+.045*i,0)),.004,.022,.20,'rubber',.001,bone=b) for i in range(5)]
    for k in(1,2,3):
        q=P('hcl%d.L'%k); a=(0,-14,14)[k-1]; s=ry(0)@A(0,0,1); dd=rx(-a)@A(0,-1,0); bn='hcl%d.L'%k; drum(g,q,s,.036,.058,'steel',12,0,bone=b); g.sweep([q,q+dd*.09+A(-.012,0,0),q+dd*.17+A(.010,0,0),q+dd*.225+A(.055,0,0)],[(-.026,-.028),(.026,-.028),(.022,.020),(0,.034),(-.022,.020)],mat='steel',N=[(-1,0,0)]*4,scale=[1.1,1.05,.70,.10],bone=bn,tint=(.8,.78,.74))
    # pistons: two from the chest that beat the wing, one for the elbow, two for the wrist
    piston(g,'pw1.L',grid(TORSO,Y(-.98),.66)[0]+A(.02,.02,.0),'hips',S_+d1*L1*.52+A(.02,-.05,-.135),'hum.L',.052); piston(g,'pw2.L',grid(TORSO,Y(-.16),.52)[0]+A(.015,0,0),'hips',S_+d1*L1*.44+A(-.02,.09,-.13),'hum.L',.040)
    piston(g,'pw3.L',S_+d1*L1*.34+A(.03,-.10,-.13),'hum.L',E_+d2*L2*.30+A(0,-.085,-.115),'fore.L',.034)
    for z in(-.105,.100): piston(g,'pw%d.L'%(4 if z<0 else 5),E_+d2*L2*.42+A(0,.055,z),'fore.L',W_+d3*L3*.20+A(0,.055,z*.86),'mc.L',.024)
    # hoses out to the finger
    g.hose([S_+A(-.12,.22,.08),S_+d1*.25+A(-.04,.15,.09),E_+A(-.05,.14,.10),E_+d2*.35+A(0,.10,.085),W_+A(-.05,.095,.06),W_+d3*.35+A(0,.075,.05),K_+A(-.08,.11,.05)],.017,7,bones=['hips','hum.L','hum.L','fore.L','fore.L','mc.L','mc.L']); g.hose([S_+A(-.14,.20,-.10),S_+d1*.25+A(-.05,.13,-.11),E_+A(-.04,.13,-.10),E_+d2*.35+A(0,.095,-.085),W_+A(-.05,.09,-.06)],.013,6,'brass',bones=['hips','hum.L','hum.L','fore.L','fore.L'])
def ribcage(i):
    _,a,b,_=RIBS[i]; w=.040-.0015*i; c=tube(a,b,UP,(-1,0,0),[(0,.026,w,.024,w),(.12,.030,w*1.08,.026,w*1.08),(.6,.022,w*.80,.020,w*.80),(1.,.010,w*.42,.010,w*.42)],soft=.02); s=np.linspace(0,1,c.nu); c.P=c.P+(ribcurve(i,s)-(a+(b-a)*s[:,None]))[:,None,:]; return c
def ribs():
    g=FL
    for i in range(NR):
        bn='rib%d.L'%i; n=dn(9,6); s=np.linspace(0,1,n); w=.020-.0006*i; d=nrm(RIBS[i][2]-RIBS[i][1]); side=nrm(np.cross(d,(0,0,1)))
        g.sweep(ribcurve(i,s),[(-w,-.7*w),(0,-w*1.05),(w,-.7*w),(w,.7*w),(0,w*1.05),(-w,.7*w)],mat='dark',bone=bn,N=[(0,0,1)]*n,scale=list(np.linspace(1.25,.42,n)),tint=(1.3,1.3,1.3)); drum(g,RIBS[i][1],(0,0,1),.042-.0014*i,.13-.007*i,'steel',14,0,bone=bn,cap2='brass')
        t=ribcurve(i,[.965,1.012]); g.lathe(t[0],t[1]-t[0],[(0,.013),(.006,.017),(.05,.013),(.062,.004)],8,'brass',bone=bn)
    g.box(M4(None,RIBS[0][1]+A(-.05,0,0)),.10,.10,.09,'steel',.012,bone='hips')
    for i in range(1,NR):
        c=ribcage(i); g_='arms' if i<4 else 'wingtips'; ch('slat_%s.L'%'abcdefghijkl'[i],c,[(.075,.03),(.80,.06),(.84,.25),(.80,.44),(.075,.47)],'rib%d.L'%i,g_,lift=.007,feat=dict(auto=100+i,hatch=[]),step=.14,thick=.012,ch=.0035,r=.008,gap=.001)
# ---- skin ----
ROWS=[0,.05,.115,.130,.24,.35,.46,.475,.58,.69,.80,.812,.875,.945,.96,1.]
TOPC=(.040,.100,.118); UNDC=(.105,.130,.125); COR=(.62,.120,.045); HEM=(.030,.036,.040)
def band(k,top):
    s=(ROWS[k]+ROWS[k+1])/2; base=TOPC if top else UNDC
    if s<.115: return tuple(x*.55 for x in base)
    if .115<s<.13 or .46<s<.475: return tuple(x*2.1 for x in base)
    if .80<s<.812 or .945<s<.96: return (.62,.40,.09)
    if .812<s<.945: return COR if top else tuple(x*.85 for x in COR)
    if s>.96: return HEM
    return base
def skincol(i,u,s):
    """a point of the skin between rib i and rib i+1 (u 0..1 across, s 0..1 root to edge) and which bones hold it"""
    e=1-.085*(1-(2*u-1)**2) if i<NR-1 else 1-.05*(1-(2*u-1)**2); t=np.asarray(s)*e; a,b,m=ribcurve(i,t),ribcurve(i+1,t),midcurve(i,t); lift=.012*(1-(2*u-1)**2); fb='fold%d.L'%i; ra='rib%d.L'%i; rb='rib%d.L'%(i+1) if i+1<NR else 'fin4.L'
    if u==0: return a,((ra,1.),)
    if u==1: return b,((rb,1.),)
    if u==.5: return m,((fb,1.),)
    if u<.5: q=2*u; return a*(1-q)+m*q,((ra,1-q),(fb,q))
    q=2*u-1; return m*(1-q)+b*q,((fb,1-q),(rb,q))
def sheetadd(g,cols,ws,dz,rev,mat,tint,uv=None,isl=-1):
    """cols: list of columns of points; ws: weights per point"""
    G=np.stack(cols); nc,nr=G.shape[:2]; V=G.reshape(-1,3)+A(0,0,dz); F=[(i*nr+k,(i+1)*nr+k,(i+1)*nr+k+1,i*nr+k+1) for i in range(nc-1) for k in range(nr-1)]; n=np.cross(V[F[0][1]]-V[F[0][0]],V[F[0][3]]-V[F[0][0]]); up=n[2]>0; F=[f if up!=rev else f[::-1] for f in F]
    U=[[uv[i] for i in f] for f in F] if uv is not None else [[(V[i][0]/.6,V[i][1]/.6) for i in f] for f in F]; g.add(V,F,mat,uv=U,w=[x for c in ws for x in c],tint=tint,isl=isl,nn=None if isl==-1 else np.tile(A(0,0,-1. if rev else 1.),(len(V),1)))
def skin():
    g=FL; us=(0,.25,.5,.75) if DET>=1 else (0,.5); al=[(i,u) for i in range(NR) for u in us]+[(NR-1,1)]; rows=ROWS if DET>=1 else [ROWS[k] for k in(0,2,3,5,6,7,9,10,11,13,14,15)]
    C=[skincol(i,u,rows) for i,u in al]
    for k in range(len(rows)-1):
        kk=ROWS.index(rows[k]) if DET>=1 else min(range(len(ROWS)-1),key=lambda q:abs((ROWS[q]+ROWS[q+1])/2-(rows[k]+rows[k+1])/2))
        for dz,rev in((.006,False),(-.006,True)): sheetadd(g,[c[k:k+2] for c,_ in C],[[w,w] for _,w in C],dz,rev,'cloth',band(kk,not rev))
    # a cable sewn into the edge
    E=[(skincol(i,u,[1.])[0][0],skincol(i,u,[1.])[1]) for i,u in al]; an=np.arange(5)*2*math.pi/5; g.sweep([e for e,_ in E],np.stack([np.cos(an),np.sin(an)],1)*.010,mat='dark',w=[w for _,w in E],N=[(0,0,1)]*len(E),tint=(1.6,1.6,1.6))
    # big lettering on the skin: the number on top, the name underneath
    def word(cell,i0,i1,s0,s1,top):
        u0,v0,u1,v1=kit.CELLS[cell]; co=[(i,u) for i in range(i0,i1) for u in(0,.25,.5,.75)]+[(i1-1,1)]; S=np.linspace(s0,s1,7); Q=[skincol(i,u,S) for i,u in co]; x=[q[0][0][0] for q in Q]; xa,xb=x[0],x[-1]; uv=[]
        for c in x:
            f=(c-xa)/(xb-xa); f=1-f if top else f; uv+=[(u0+(u1-u0)*f,1-(v0+(v1-v0)*r/6)) for r in range(7)]
        kit.CL.append((u0,u1)); sheetadd(g,[q[0] for q in Q],[[q[1]]*7 for q in Q],.0105 if top else -.0105,not top,'decal',None,uv=uv,isl=-1-len(kit.CL))
    if kit.CELLS: word('02',3,5,.17,.72,True); word('hb',1,5,.30,.66,False)
    # the small skin in front of the elbow
    from flyer_moves import armedge
    un=np.linspace(0,1,9 if DET>=1 else 5); vs=[0,.12,.4,.7,1.]; fb=['hips','pro1.L','pro2.L','pro3.L','fore.L']; CO=[]; WS=[]
    for u in un:
        c0=cable(u)[0]; q,bn=armedge(u); x=u*4; k=min(3,int(x+1e-9)); t=x-k; fw={}; 
        for b,w in((fb[k],1-t),(fb[k+1],t)): fw[b]=fw.get(b,0)+w
        col=[]; ww=[]
        for v in vs:
            m={b:w*(1-v) for b,w in fw.items()}; m[bn+'.L']=m.get(bn+'.L',0)+v; col.append(c0+(q-c0)*v+A(0,0,.05*4*v*(1-v)*.5)); ww.append(tuple((b,w) for b,w in m.items() if w>1e-4))
        CO.append(np.array(col)); WS.append(ww)
    for k,(t0,t1) in enumerate(((COR,COR),(TOPC,UNDC),(TOPC,UNDC),(TOPC,UNDC))):
        for dz,rev in((.006,False),(-.006,True)): sheetadd(g,[c[k:k+2] for c in CO],[w[k:k+2] for w in WS],dz,rev,'cloth',t1 if rev else t0)
    g.sweep([c[0] for c in CO],np.stack([np.cos(an),np.sin(an)],1)*.012,mat='dark',w=[w[0] for w in WS],N=[(0,0,1)]*len(CO),tint=(1.8,1.8,1.8)); g.box(M4(None,PA+A(-.03,0,0)),.09,.06,.05,'steel',.008,bone='hips'); drum(g,PB,(0,0,1),.028,.05,'steel',10,0,bone='fore.L')
def wingarmour():
    k=dict(thick=.024,step=.11,r=.03)
    ch('armtop_a.L',HUMC,[(.27,.15),(.84,.16),(.885,.38),(.83,.555),(.29,.575),(.215,.36)],'hum.L','arms',lift=.022,feat=dict(auto=80,hatch=[(.45,.5,.18,.13)]),**k); ch('armlow_a.L',HUMC,[(.31,.60),(.83,.58),(.875,.72),(.82,.86),(.33,.86),(.27,.73)],'hum.L','arms',lift=.014,feat=dict(auto=81),tag='belly',**k)
    ch('armtop_b.L',FORC,[(.15,.12),(.53,.13),(.60,.35),(.54,.565),(.16,.58),(.10,.35)],'fore.L','arms',lift=.024,feat=dict(auto=82,vent=[(.70,.40,.18,.12,5,0)]),**k); ch('armtop_c.L',FORC,[(.545,.13),(.90,.14),(.935,.35),(.89,.56),(.555,.565),(.615,.35)],'fore.L','arms',lift=(.016,.010),feat=dict(auto=83),**k)
    ch('armlow_b.L',FORC,[(.17,.605),(.89,.585),(.92,.72),(.88,.87),(.18,.88),(.13,.74)],'fore.L','arms',lift=.012,feat=dict(auto=84),tag='belly',**k)
    ch('mctop.L',MCC,[(.15,.12),(.80,.13),(.84,.35),(.80,.57),(.15,.58),(.11,.35)],'mc.L','wingtips',lift=(.014,.020),feat=dict(auto=85),**k); ch('mclow.L',MCC,[(.16,.605),(.80,.595),(.83,.73),(.80,.87),(.17,.88)],'mc.L','wingtips',lift=.010,feat=dict(auto=86),tag='belly',**k)
    for i in range(4):
        a0=(.20,.13,.13,.14)[i]; a1=(.90,.90,.905,.985)[i]; c=FINC[i]; ch('fing_%d.L'%(i+1),c,[(a0,.10),(a1-.02,.11),(a1,.32),(a1-.02,.54),(a0,.555),(a0-.05*(i<3),.33)],'fin%d.L'%(i+1),'wingtips',lift=.010,feat=dict(auto=87+i,hatch=[]),**{**k,'thick':.016,'ch':.005,'r':.015}); ch('finl_%d.L'%(i+1),c,[(a0+.01,.585),(a1-.02,.575),(a1-.01,.73),(a1-.03,.89),(a0+.01,.90)],'fin%d.L'%(i+1),'wingtips',lift=.006,feat=dict(auto=91+i,hatch=[]),tag='belly',**{**k,'thick':.014,'ch':.004,'r':.012})
    # a guard over the back of the wing hand
    c=tube(HAND+A(.06,-.17,0),HAND+A(.06,.06,0),(-1,0,0),(0,0,1),[(0,.03,.105,.03,.105),(.4,.055,.115,.03,.115),(1.,.05,.10,.03,.10)]); ch('knuckle.L',c,[(.02,.03),(.95,.05),(.95,.46),(.02,.47),(-.0,.25)],'hand.L','wingtips',lift=.010,feat=dict(auto=95,hatch=[]),thick=.016,ch=.005,r=.012,step=.08)
