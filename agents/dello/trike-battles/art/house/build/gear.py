# weapons, ram caps, leg boosters, wrench, backpacks (gear.glb) and boxes, bag, haul, small loot (loot.glb). Shapes only; the pictures are painted by sheets2.py, gear_bake.py shades, gear_pack.py writes.
from house import *
def face(g,m,x0,x1,z0,z1,y,cell,**k):
    """an upright picture seen from the front (-y) of m"""
    g.quad([ap(m,p) for p in((x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1))],cell,fit=True,**k)
I4=np.eye(4)
def T3(x,y,z): return M4(None,(x,y,z))
def disc(g,c,n,r,cell,k=14,up=(0,0,1),fit=True):
    """a round flat picture"""
    c=A(*c); R=basis(n,up); X,Y=-R[:,0]*-1,R[:,1]; t=np.arange(k)*2*math.pi/k; g.add([c]+[c+X*math.cos(q)*r+Y*math.sin(q)*r for q in t],[(0,1+i,1+(i+1)%k) for i in range(k)],cell,[[(.5,.5),(.5+.5*math.cos(q),.5-.5*math.sin(q)),(.5+.5*math.cos(q+2*math.pi/k),.5-.5*math.sin(q+2*math.pi/k))] for q in t],fit=fit)
def bolt(g,p,d,r=.018,h=.014,mat='steel',n=6): g.lathe(A(*p)-nrm(np.asarray(d,float))*.002,d,[(0,r*1.15),(h,r*.80)],n,mat,cap=(0,1),sm=25)
def buckle(g,p,n,up,s=1.): R=basis(n,up); g.box(M4(R,A(*p)+A(*n)*.004*s),.044*s,.036*s,.008*s,'buckle',grain=0,skip='-z')
def cog(g,c,r,t,n,mat,d=(0,0,1),hub='steel'):
    P=[]
    for i in range(n):
        for q,k in((-.31,.79),(-.20,1.),(.20,1.),(.31,.79)): a=2*math.pi*(i+q)/n; P.append((math.cos(a)*r*k,math.sin(a)*r*k))
    g.plate(M4(basis(d),c),P,t,mat); g.lathe(A(*c)-nrm(A(*d))*t*.25,d,[(0,r*.32),(t*1.55,r*.27)],7,hub,cap=(1,1),sm=30)
def cellp(g,c,d,s=1.,n=8):
    """one power cell: glass that glows between two brass ends"""
    c=A(*c); d=nrm(A(*d)); g.lathe(c-d*.088*s,d,[(0,.040*s),(.030*s,.045*s),(.038*s,.034*s)],n,'brass',cap=(1,0),sm=30); g.lathe(c-d*.052*s,d,[(0,.034*s),(.10*s,.034*s)],n,'cellt',cap=(0,0)); g.lathe(c+d*.046*s,d,[(0,.034*s),(.006*s,.045*s),(.034*s,.041*s),(.050*s,.018*s)],n,'brass',cap=(0,1),sm=30)
def thumper(N,k):
    """a stubby lobber: ring, turning fork, short fat barrel with a glowing coil. Rests level turned to the front (-y). th_tilt's rest = barrel level"""
    S_=(1.,1.12,1.28)[k-1]; A1,A2=(('cream','red'),('teal','cream'),('deep','brass'))[k-1]; R=.40*S_; br='brass' if k>1 else 'steel'
    g=N('thumper%d'%k); g.lathe((0,0,0),(0,0,1),[(0,R*1.04),(.03,R*1.08),(.050,R*1.06),(.056,R*.95),(.085,R*.95),(.09,R*.80)],20,'iron',cap=(0,1),sm=30); [bolt(g,(math.cos(a)*R*1.0,math.sin(a)*R*1.0,.053),(0,0,1),.022,.016,br) for a in np.arange(8)*math.pi/4]
    nf=3 if k<3 else 4
    for i in range(nf): a=2*math.pi*(i+.5)/nf; m=M4(rz(math.degrees(a)),(0,0,0)); g.plate(m@T3(R*.92,0,0),[(0,-.085),(R*.36,-.055),(R*.52,-.055),(R*.52,.055),(R*.36,.055),(0,.085)],.032,'haz' if k==3 else 'steel',c=.006,skip='b'); bolt(g,ap(m,(R*1.36,0,.032)),(0,0,1),.024,.018,br)
    zt=.09; g=N('th%d_turn'%k,(0,0,zt)); h=.46*S_; w=.225*S_
    g.lathe((0,0,zt),(0,0,1),[(0,R*.84),(.018,R*.88),(.058,R*.88),(.075,R*.80)],20,A1,cap=(0,1),sm=30); n=16 if k<3 else 20
    for i in range(n): a=2*math.pi*(i+.5)/n; g.box(M4(rz(math.degrees(a)),(math.cos(a)*R*.895,math.sin(a)*R*.895,zt+.036)),.035,.050,.042,'iron',skip='-x')
    for s in(1,-1):
        P=[(-.18*S_,0),(.18*S_,0),(.11*S_,h*.60),(.09*S_,h),(.052*S_,h+.075*S_),(-.052*S_,h+.075*S_),(-.09*S_,h),(-.11*S_,h*.60)]; X=np.stack([A(0,s,0),A(0,0,1),A(s,0,0)],1); g.plate(M4(X,(s*(w+.0),0,zt+.07)),P,.040,'num%d'%k,c=.008); o=A(s*(w+.036),0,zt+.07+h)
        g.lathe(o,(s,0,0),[(0,.095*S_),(.012,.095*S_),(.014,.075*S_),(.040,.075*S_),(.050,.050*S_)],14,br,sm=30); [bolt(g,o+A(s*.010,math.cos(a)*.083*S_,math.sin(a)*.083*S_),(s,0,0),.010,.010,'steel') for a in np.arange(4)*math.pi/2+.7]
        g.beam((s*(w-.01),.15*S_,zt+.075),(s*(w-.01),.045*S_,zt+.07+h*.72),.022,.045,'steel',up=(s,0,0)); g.box((s*(w+.02),0,zt+.075),.085,.40*S_,.022,'iron'); [bolt(g,(s*(w+.05),q*S_,zt+.086),(0,0,1),.013,.011) for q in(-.17,.17)]
    if k>1:   # hose and a pack of charge lights
        g.hose([(w*1.12,.16,zt+.08),(w*1.42,.22*S_,zt+.24),(w*1.30,.14*S_,zt+h*.80),(w*1.0,.05,zt+h)],.021,7,'leather' if k==2 else 'brass',4); g.box((-w*1.36,.13*S_,zt+.20),.10,.22*S_,.24,A1,.014); [g.box((-w*1.36-.052,.13*S_+q*.062,zt+.215),.010,.036,.14,'coilt',skip='+x') for q in(-1,0,1)]; g.box((-w*1.36,.13*S_,zt+.325),.11,.23*S_,.016,'iron')
    if k==3: g.sweep([(0,.26*S_,zt+.08),(0,.37*S_,zt+.30),(0,.35*S_,zt+.64)],[(-.21,-.012),(.21,-.012),(.21,.014),(-.21,.014)],N=[(0,-1,0)]*3,mat='deep',scale=[.8,1,.85],sm=20); g.hose([(-.185,.355*S_,zt+.62),(-.18,.352*S_,zt+.665),(0,.35*S_,zt+.68),(.18,.352*S_,zt+.665),(.185,.355*S_,zt+.62)],.020,7,'brass',2)
    else: g.box((0,.27*S_,zt+.10),.26,.05,.05,'haz')
    zc=zt+.07+h; g=N('th%d_tilt'%k,(0,0,zc)); r=.155*S_; L=.62*S_; o=A(0,.25*S_,zc); d=A(0,-1,0); e0=.20*S_
    g.lathe(o,d,[(0,r*.45),(.012,r*.62),(.03,r*.92),(.07,r*1.06),(e0-.02,r*1.08),(e0,r*1.02),(e0+.01,r*.86)],18,A2 if k<3 else 'deep',cap=(1,0),sm=35); g.lathe(o-d*.012,d,[(0,r*.30),(.02,r*.34)],8,br); [bolt(g,o+d*.028+A(math.cos(a),0,math.sin(a))*r*.80,-d,.013,.012) for a in np.arange(6)*math.pi/3]
    g.lathe(o+d*e0,d,[(0,r*.84),(L*.44,r*.84)],16,'coilt',cap=(0,0)); 
    for q in((.0,.215,.43) if k<3 else (.0,.145,.29,.43)): g.lathe(o+d*(e0+L*q-.012),d,[(0,r*.86),(.004,r*1.02),(.028,r*1.02),(.032,r*.86)],16,'iron' if k<3 else 'brass',cap=(0,0),sm=30)
    q=e0+L*.46; g.lathe(o+d*q,d,[(0,r*.84),(.012,r*1.10),(L*.10,r*1.16),(L*.30,r*1.30),(L*.36,r*1.40),(L*.42,r*1.40),(L*.445,r*1.28),(L*.40,r*1.10),(L*.14,r*.86)],18,A1 if k<3 else 'brass',cap=(0,0),sm=40); disc(g,o+d*(q+L*.143),d,r*.90,'lens',16)
    [bolt(g,o+d*(q+L*.39)+A(math.cos(a),0,math.sin(a))*r*1.39,A(math.cos(a),0,math.sin(a)),.014,.010,'steel') for a in np.arange(6)*math.pi/3]
    for i in range(4): a=math.pi/4+i*math.pi/2; e=A(math.cos(a),0,math.sin(a))*r*1.06; g.cyl(o+d*(e0-.05)+e,o+d*(e0+L*.50)+e,.015*S_,6,br,cap=(0,0)); g.box(M4(basis(d,e),o+d*(e0-.045)+e),.045*S_,.03*S_,.045,'iron')
    g.cyl((-w*.98,0,zc),(w*.98,0,zc),.050*S_,10,'steel'); g.box((0,0,zc-r*.98),.12*S_,.16*S_,.05*S_,'iron')
    for s in(1,-1): g.hose([o+A(s*.07,.0,.02),o+A(s*.14,.09,.03),o+A(s*.155,.15,-.05),o+A(s*.155,.15,-.15)],.018,7,'leather' if k<3 else 'brass',3); g.lathe(o+A(s*.155,.15,-.155),(0,0,1),[(0,.025),(.02,.028),(.03,.020)],7,br)
def frame_of(HC,HT,HX,HY,HR,t):
    q=np.linspace(0,1,len(HC)); I=lambda a: np.array([np.interp(t,q,a[:,i]) for i in range(3)]); return I(HC),nrm(I(HT)),nrm(I(HX)),nrm(I(HY)),float(np.interp(t,q,HR))
def ram(N,k):
    """caps for the three horns and a beak plate, at the head's resting place"""
    g=N('ram%d@head'%k); H_=lambda s,t: (lambda c,T,X,Y,r:(c*A(s,1,1),T*A(s,1,1),X*A(s,1,1),Y*A(s,1,1),r))(*frame_of(Z['HC'],Z['HT'],Z['HX'],Z['HY'],Z['HR'],t)); NH=lambda t: frame_of(Z['NC'],Z['NT'],Z['NX'],Z['NY'],Z['NR'],t); m='ram%d'%k
    def cap(F,a,over,n,tip,sides=14):
        T=np.linspace(a,1.,n); c=[F(t) for t in T]; e=F(1.); P=[q[0] for q in c]+[e[0]+e[1]*tip*.7,e[0]+e[1]*tip]; sc=[max(q[4]*(1.22-.05*i/n)+over*(1-i/n*.55),.040) for i,q in enumerate(c)]; sc+=[sc[-1]*.62,.004]; g.sweep(P,circ(1.,sides),mat=m,scale=sc,N=[q[3] for q in c]+[e[3]]*2,cap=False,step=99.,sm=60)
        c=F(a); r=sc[0]; g.lathe(c[0]-c[1]*.012,c[1],[(0,r*.80),(0,r*1.0),(.014,r*1.03)],sides,'steel',cap=(0,0),sm=30)
    def ring(F,t,w,mat,add=.0,studs=6,sm='steel'):
        c,T,X,Y,r=F(t); r=r*1.22+.012*k+.012+add; g.lathe(c-T*w/2,T,[(0,r*.95),(w*.14,r*1.11),(w*.80,r*1.10),(w,r*.93)],14,mat,cap=(0,0),sm=35)
        for a in np.arange(studs)*2*math.pi/max(1,studs): o=X*math.cos(a)+Y*math.sin(a); bolt(g,c+o*r*1.105,o,.018+.003*k,.018,sm)
    for s in(1,-1):
        F=lambda t,s=s: H_(s,t); cap(F,(.42,.34,.28)[k-1],.012*k,8,.10+.05*k); [ring(F,t,w,mt,studs=n) for t,w,mt,n in((((.45,.06,'iron',5),(.66,.035,'steel',0)),((.375,.08,'brass',6),(.62,.05,'steel',4)),((.315,.09,'brass',6),(.50,.055,'brass',0),(.68,.05,'brass',0)))[k-1])]
        if k==1:   # a strip of plate wired round it, and a bent bar bolted along the top
            c0,c1,c2=F(.46),F(.60),F(.76); g.sweep([c[0]+c[3]*(c[4]*1.22+.028) for c in(c0,c1,c2)],[(-.030,-.008),(.030,-.008),(.030,.010),(-.030,.010)],N=[c[3] for c in(c0,c1,c2)],mat='rust'); [bolt(g,c[0]+c[3]*(c[4]*1.22+.036),c[3],.018,.016) for c in(c0,c2)]
        if k==3:   # three short brass teeth along the lower edge
            for t in(.40,.56,.72): c=F(t); g.lathe(c[0]-c[3]*(c[4]*1.18),-c[3],[(0,.050),(.03,.042),(.10,.006),(.102,0)],8,'brass',cap=(0,0))
    cap(NH,(.30,.30,.16)[k-1],.014*k,6,.08+.05*k,12); ring(NH,(.34,.34,.21)[k-1],.06+.01*k,('iron','brass','brass')[k-1],studs=5)
    BK=Z['BK']; BN=Z['BKN']; nu,nv=BK.shape[:2]; a0,a1=((.42,.93),(.24,.95),(.10,.96))[k-1]; b1=(.50,.66,.80)[k-1]; off=.030+.012*k; na,nb=8,8
    U=np.linspace(a0,a1,na); W_=np.linspace(0,b1,nb); nn_=lambda u,v: nrm(BN[int(u*(nu-1)),int(v*(nv-1))]); X=np.array([[BK[int(u*(nu-1)),int(v*(nv-1))]+nn_(u,v)*(off+.02*k*math.sin(math.pi*min(1,v/b1))) for v in W_] for u in U]); E_=('iron','iron','brass')[k-1]
    for s in(1,-1):
        V=(X*A(s,1,1)).reshape(-1,3); I=lambda i,j:i*nb+j; F=[]; Uq=[]; lu=np.linalg.norm(X[-1,0]-X[0,0]); lv=np.linalg.norm(X[na//2,-1]-X[na//2,0]); q=np.cross(V[I(1,0)]-V[0],V[1]-V[0]); fl=(q@(BN[int(a0*(nu-1)),0]*A(s,1,1)))<0
        for i in range(na-1):
            for j in range(nb-1): f=(I(i,j),I(i+1,j),I(i+1,j+1),I(i,j+1)); u=[(a/(na-1)*lu,b/(nb-1)*lv) for a,b in((i,j),(i+1,j),(i+1,j+1),(i,j+1))]; F.append(f[::-1] if fl else f); Uq.append(u[::-1] if fl else u)
        g.add(V,F,m,Uq,sm=60,fit=True); rr=.028 if k<3 else .034; m3=A(s,1,1)
        g.hose([X[i,-1]*m3 for i in range(na)],rr,5,E_,1,cap=False); g.hose([X[0,j]*m3 for j in range(nb)],rr,5,'brass' if k>1 else 'iron',1,cap=False); g.hose([X[-1,j]*m3 for j in range(nb)],rr*.8,5,E_,1,cap=False); [g.ball(X[i,-1]*m3,rr*1.5,7,E_,k_=4) for i in(0,na-1)]
        for j in(2,5):
            for i in(1,4,6 if k>1 else 5): p=X[i,j]*m3; d=nn_(U[i],W_[j])*m3; bolt(g,p-d*.004,d,.026,.024,'steel' if k<3 else 'brass')
    if k==1: c=X[2,0]; d=nn_(U[2],0); g.sweep([X[i,0]+nn_(U[i],0)*.018 for i in range(na)],[(-.045,-.012),(.045,-.012),(.038,.014),(-.038,.014)],N=[nn_(U[i],0) for i in range(na)],mat='rust')
    if k>=2:
        for i in range(1,na-1,1 if k==3 else 2): p=X[i,0]; d=nn_(U[i],0); g.lathe(p-d*.02,d,[(0,.082),(.02,.082),(.03,.066),(.10+.03*(k-2),.022),(.115+.03*(k-2),0)],8,'steel' if k==2 else 'brass',cap=(0,0),sm=30)
def boosters(N,k):
    """pistons with a glow on the feet, one set per leg, each tied to one bone"""
    J={str(q[0]):A(*[float(x) for x in q[2:]]) for q in Z['J']}; T=('red','deep')[k-1]; br=('steel','brass')[k-1]
    for leg,bone,j0,j1,sz in(('hind','meta','meta','foot',1.0),('fore','radius','radius','hand',.86)):
        for sd,s in(('L',1),('R',-1)):
            a=J[j0+'.L']*A(s,1,1); b=J[j1+'.L']*A(s,1,1); g=N('leg%d@%s%s'%(k,bone,sd)); d=nrm(a-b); side=A(s,0,0); back=nrm(np.cross(side,d)); back=back if back[1]>0 else -back; L=np.linalg.norm(a-b); w=(.40 if leg=='hind' else .345); R=np.stack([side,back,d],1); R=R if np.linalg.det(R)>0 else np.stack([side,-back,d],1)
            for q,rr in((.22,.40 if leg=='hind' else .33),(.72,.36 if leg=='hind' else .32)):   # two hoops with a buckle
                c=b+d*L*q; an=np.linspace(0,2*math.pi,15); Pq=[c+side*math.cos(t)*rr+back*math.sin(t)*rr*1.12 for t in an]; Nq=[side*math.cos(t)+back*math.sin(t) for t in an]; g.band(Pq if s<0 else Pq[::-1],Nq if s<0 else Nq[::-1],.10,'iron' if k==1 else T,.016,9.); 
                for t in(1.2,-1.2,2.4,-2.4): o=side*math.cos(t)+back*math.sin(t); bolt(g,c+side*math.cos(t)*rr+back*math.sin(t)*rr*1.12+o*.014,o,.018,.016,br)
                c2=c+back*rr*1.12; g.box(M4(basis(back,d),c2+back*.03),.13,.10,.045,'iron',.008); bolt(g,c2+back*.05,back,.028,.018,br)
            for i,o in enumerate((-.13,.13) if k==1 else (-.17,0,.17)):
                c=b+side*(w+.055)+back*o*sz; p1=c+d*L*1.04; q=.066; g.lathe(p1,-d,[(0,.034),(.014,q),(L*.50,q),(L*.515,q*1.14),(L*.58,q*1.14),(L*.60,.034)],9,T,cap=(1,0),sm=35); g.cyl(c+d*L*.02,p1-d*L*.56,.026,8,'steel',cap=(0,0)); g.lathe(p1-d*L*.13,-d,[(0,q*1.02),(.010,q*1.12),(.020,q*1.02)],8,br,cap=(0,0)); g.lathe(p1-d*L*.16,-d,[(0,q*1.03),(L*.24,q*1.03)],9,'coilt',cap=(0,0)); g.lathe(p1-d*L*.42,-d,[(0,q*1.02),(.010,q*1.12),(.020,q*1.02)],8,br,cap=(0,0)); g.lathe(p1+d*.012,-d,[(0,.024),(.03,.036)],7,br,cap=(1,0))
                g.lathe(c+d*L*.02-back*.045,back,[(0,.032),(.008,.046),(.082,.046),(.09,.032)],9,br,sm=30)
            for q in(.10,.90): c=b+side*(w+.018)+d*L*q; g.box(M4(R,c),.10,(.48 if k>1 else .40)*sz,.075,'iron' if k==1 else 'brass',.010); [bolt(g,c+side*.05+back*o*sz,side,.017,.013) for o in((-.17,.17) if k==1 else (-.21,-.085,.085,.21))]
            if k==2: face(g,M4(np.stack([back*(-s if s<0 else 1)*(1),-side,d],1) if False else np.eye(3)),0,0,0,0,0,'haz') if False else 0
            for o in((0,) if k==1 else (-.10,.10)):   # nozzles at the heel
                c=b+back*(.42 if leg=='hind' else .36)*1.05+side*o+d*L*.50; q=nrm(back*.55-d); g.lathe(c-q*.13,q,[(0,.050),(.02,.079),(.12,.080),(.135,.058),(.24,.112),(.245,.098),(.17,.060)],11,'iron' if k==1 else 'brass',cap=(1,0),sm=35); disc(g,c+q*.078,q,.062,'lens',10); g.beam(c-q*.05,c-back*.16,.07,.09,'iron'); g.hose([c-q*.13,c-q*.20+back*.03,c+d*.20-back*.06+side*.06,c+d*.24-back*.16+side*.10],.016,5,'leather' if k==1 else 'brass',2,cap=False)
def wrench(N):
    g=N('wrench'); X=np.stack([A(0,0,1),A(1,0,0),A(0,1,0)],1); t=.024     # grip at the origin, head up (+z); 0.6 m. drawn along x
    P=[(-.125,-.020),(.0,-.016),(.12,-.015),(.27,-.019),(.315,-.030),(.350,-.060),(.415,-.070),(.468,-.050),(.448,-.020),(.412,-.034),(.385,-.020),(.385,.018),(.412,.030),(.462,.012),(.476,.040),(.420,.068),(.350,.058),(.315,.028),(.27,.019),(.12,.015),(.0,.016),(-.125,.020)]
    g.plate(M4(X,(0,-t/2,0)),P,t,'wr',c=.0045,fit=True); g.plate(M4(X,(0,-.019,0)),[(.318,-.030),(.350,-.057),(.405,-.066),(.418,-.036),(.378,-.026),(.378,.022),(.418,.032),(.405,.064),(.350,.055),(.318,.028)],.038,'steel',c=.004)
    g.lathe((0,-.024,.345),(0,1,0),[(0,.012),(.003,.020),(.045,.020),(.048,.012)],8,'brass',sm=30); g.sweep([(0,0,z) for z in(-.118,-.06,.0,.055)],circ(1.,10,0,1.),mat='tape',scale=[.0235,.0255,.0245,.0225],sm=60,cap=True); [g.lathe((0,0,z),(0,0,1),[(0,.0245),(.002,.028),(.010,.028),(.012,.0245)],10,'brass',cap=(0,0),sm=30) for z in(-.124,.052)]
    g.lathe((0,0,-.150),(0,0,1),[(0,.012),(.004,.024),(.020,.024),(.026,.012)],8,'steel',sm=30); g.hose([(0,0,-.148),(.018,0,-.172),(0,0,-.196),(-.018,0,-.172),(0,0,-.148)],.0035,5,'rope',3,cap=False)
def pack_(N,k):
    """origin between the shoulder blades, its back side toward +y in Blender (= -z on the page)"""
    g=N('pack%d'%k); dp=(.135,.205,.30)[k-1]; w=(.31,.345,.40)[k-1]; h=(.36,.43,.46)[k-1]; y0=.015; z0=-.31; NU,NV=(20,8)
    bul=(0.,.35,1.)[k-1]
    def f(u,v):   # one round trip of the bag. u: .25 = middle of the outside, .75 = against the back. v 0 = opening .. 1 = bottom
        a=u*2*math.pi; q=1-v; cx,cy=math.cos(a),math.sin(a); x=math.copysign(abs(cx)**.55,cx)*w/2; y=(math.copysign(abs(cy)**.75,cy)*.5+.5)*dp; b=1-.30*(1-q)**5-.10*max(0,q-.82)/.18; fat=1+bul*.13*math.sin(math.pi*min(1,q*1.05))**.8+(.05*math.sin(v*17+u*25)+.04*math.sin(u*44))*bul; sl=0.
        if k==1: sl=.030*math.sin(u*6.28*2+v*8)*(q)-.035*q*q*(cy>0)*cy; b*=1-.16*q*q
        out=max(0.,cy); return (x*b*fat,y0+y*b*(1+(fat-1)*2.0*out)+sl,z0+q*h-(.05*q*q*abs(cx)**2 if k==1 else 0))
    g.sheet(f,NU,NV,'pw',False,fit=True,den=1.); c0=A(0,y0+dp*.45,0); g.sheet(lambda u,v: tuple(A(*f(u,1.))*(1-v)+(c0+A(0,0,z0-.012))*v),NU,1,'canvas',False); top=z0+h
    lift={1:-.05,2:.02,3:.03}[k]; g.sheet(lambda u,v: tuple(A(*f(u,0.))*(1-v)+(c0+A(0,0,top+lift))*v),NU,2,'canvas',False,flip=True)
    O=lambda x,q: (lambda P:P)(max((f(u,1-q) for u in np.linspace(.08,.42,18)),key=lambda P:-abs(P[0]-x)))      # the outside of the bag at x, height part q
    # leather bottom edge and two long straps that run down the outside, with buckles
    g.band([A(*f(u,.93))+A(0,0,0) for u in np.linspace(0,1,17)][::-1],[A(math.cos(u*6.28)*-1,math.sin(u*6.28),0) for u in np.linspace(0,1,17)][::-1],.055,'leather',.006,9.)
    if k<3:   # the flap comes over from the back
        bk=A(0,y0+.0,top); 
        def fl(u,v):
            x=-(u-.5)*w*1.06; 
            if v<.38: t=v/.38; o=O(x,.97); return (x,(y0-.005)*(1-t)+(o[1]+.012)*t,top+.012+(.045 if k==2 else .012)*math.sin(t*math.pi)-(.03 if k==1 else 0)*t)
            t=(v-.38)/.62; q=.97-t*(.44 if k==2 else .50); o=O(x,q); return (x,o[1]+.014+.006*math.sin(u*9),z0+q*h-(.02 if k==1 else 0)*t)
        g.sheet(fl,8,8,'flap',True,fit=True,den=1.,th=.007)
    xs=w*.27
    for s in(1,-1):
        q0,q1=(.62,.08) if k<3 else (.98,.05); Q_=np.linspace(q0,q1,6); P=[A(s*xs,O(s*xs,q)[1]+(.024 if k<3 and q>.50 else .010),z0+q*h) for q in Q_]; g.band(P,[(0,1,.05)]*6,.026,'strap',.005,9.); qb=.44 if k<3 else .60; o=O(s*xs,qb); buckle(g,(s*xs,o[1]+(.022 if k<3 else .016),z0+qb*h),A(0,1,0),A(0,0,1),1.05)
        # shoulder straps toward the wearer: padded, with a loop at the chest
        SP=[(s*.075,y0+.02,top-.03),(s*.092,y0-.045,top+.022),(s*.104,y0-.15,top+.008),(s*.114,y0-.215,top-.09),(s*.122,y0-.205,top-.21),(s*.135,y0-.10,z0+.09),(s*.140,y0+.01,z0+.045)]; SN=[(0,-.2,1),(0,-.35,1),(0,-.85,.7),(0,-1,.1),(0,-1,-.1),(0,-.75,-.65),(0,-.3,-1)]; g.band(SP,SN,.050,'strap',.010,.42,edge='leather'); buckle(g,A(*SP[4])+A(0,-.012,.03),A(0,-1,0),A(0,0,1),1.25)
    # carrying loop on top, bedroll under the flap, tin cup on the side
    g.hose([(-.045,y0+.012,top-.005),(-.040,y0+.0,top+.045),(0,y0-.004,top+.062),(.040,y0+.0,top+.045),(.045,y0+.012,top-.005)],.009,6,'leather',2)
    yb=y0+dp*(.55 if k<3 else .60); zb=z0-.050; rb=.056; wl=w*1.16; g.lathe((-wl/2,yb,zb),(1,0,0),[(0,rb*.90),(.008,rb),(wl-.008,rb),(wl,rb*.90)],12,'roll',cap=(0,0),sm=60)
    [disc(g,(s*wl/2,yb,zb),(s,0,0),rb*.91,'spiral',12) for s in(1,-1)]
    for s in(1,-1): an=np.linspace(-.6,2*math.pi-.6,13); x=s*w*.36; g.band([(x,yb+math.cos(t)*(rb+.002),zb+math.sin(t)*(rb+.002)) for t in an][::-1],[(0,math.cos(t),math.sin(t)) for t in an][::-1],.024,'strap',.004,9.); buckle(g,(x,yb+rb+.005,zb+.004),A(0,1,0),A(0,0,1),.9)
    cc=A(-w*.5-.045-.02*(k==3),y0+dp*.45,z0+h*.42); g.lathe(cc,(0,0,1),[(0,.030),(.005,.036),(.070,.039),(.074,.041),(.074,.035),(.010,.032),(.010,0)],10,'enam',cap=(1,0),sm=40); g.hose([cc+A(0,.038,.058),cc+A(0,.066,.050),cc+A(0,.064,.022),cc+A(0,.036,.014)],.005,5,'enam',2,cap=False); g.hose([cc+A(.03,0,.072),cc+A(.036,0,.105),cc+A(.050,0,.110)],.004,5,'brass',2,cap=False)
    # what is in it
    c=A(0,y0+dp*.5,top)
    if k==2: g.cyl(c+A(-.095,-.01,-.10),c+A(-.135,.015,.15),.017,8,'steel'); g.lathe(c+A(-.135,.015,.15),(-.16,.1,1),[(0,.017),(.004,.026),(.022,.026),(.026,.017)],8,'steel',cap=(0,1),sm=30); cog(g,c+A(.085,.035,.050),.072,.020,9,'brass',(.35,.75,.45)); g.cyl(c+A(-.05,.03,-.10),c+A(-.062,.055,.10),.012,7,'brass')
    if k==3:
        cog(g,c+A(-.115,.045,.075),.105,.026,10,'brass',(-.35,.80,.40)); cog(g,c+A(.02,.075,.060),.066,.022,9,'steel',(.1,.9,.3)); g.box(M4(rz(20)@ry(24),c+A(.03,-.045,.085)),.20,.13,.11,'teal',.012); g.box(M4(rz(-35)@ry(-38),c+A(-.03,-.02,.085)),.24,.15,.012,'rust'); cellp(g,c+A(.145,.01,.075),(.35,.15,1),1.0); g.cyl(c+A(-.17,-.03,-.06),c+A(-.235,-.01,.20),.020,8,'steel'); g.lathe(c+A(-.235,-.01,.20),(-.25,.08,1),[(0,.020),(.004,.032),(.026,.032),(.03,.020)],8,'steel',cap=(0,1),sm=30); g.hose([c+A(-.19,.03,-.05),c+A(-.10,.06,.10),c+A(.02,.03,.165),c+A(.12,.04,.11),c+A(.19,.03,-.04)],.012,6,'rope',4,cap=False)
        cog(g,(w*.60,y0+dp*.55,z0+.25),.075,.022,9,'steel',(1,.25,0)); g.hose([(w*.52,y0+dp*.5,z0+.36),(w*.60,y0+dp*.53,z0+.335),(w*.62,y0+dp*.55,z0+.28)],.006,5,'rope',2,cap=False); T_=np.linspace(0,1,21); [g.hose([A(*f(t,1-z))*A(1.02,1.0,1)+A(0,.010*max(0,math.sin(t*6.28)),0) for t in T_],.010,5,'rope',1,cap=False) for z in(.34,.70)]
def gear_all():
    hk.use('g'); G={}
    def N(n,o=(0,0,0),den=1.):
        if n not in G: G[n]=Geo(n,o,den)
        return G[n]
    for k in(1,2,3): thumper(N,k); ram(N,k); pack_(N,k)
    for k in(1,2): boosters(N,k)
    wrench(N); return G
# ---- loot: front = -y in Blender (+z on the page), origin bottom middle ----
def crate(g,opened):
    w,d,h=.755,.50,.55; hb=h-.045; a,b=w/2,d/2; t=.022; z0=.025
    face(g,I4,-a,a,z0,hb,-b,'cf'); face(g,M4(rz(180)),-a,a,z0,hb,-b,'cf'); face(g,M4(rz(90)),-b,b,z0,hb,-a,'cs'); face(g,M4(rz(-90)),-b,b,z0,hb,-a,'cs'); g.quad([(-a,-b,z0),(-a,b,z0),(a,b,z0),(a,-b,z0)],'plank0')
    for x in(-1,1):
        for y in(-1,1): g.box((x*(a+.004),y*(b+.004),hb/2),.070,.070,hb,'post',0.,'-z' if opened else '-z+z'); [g.box((x*(a+.008),y*(b+.008),z),.084,.084,.070,'corner') for z in(.036,hb-.030)]
    for y in(-1,1): g.box((0,y*(b+.008),z0+.030),w-.07,.022,.050,'post',0.,'+y' if y<0 else '-y'); g.beam((-a+.045,y*(b+.009),z0+.060),(a-.045,y*(b+.009),hb-.015),.055,.018,'post',up=(0,y,0),skip='-y') if y>0 else 0
    for x in(-1,1): g.box((x*(a+.008),0,z0+.030),.022,d-.07,.050,'post',0.,'+x' if x<0 else '-x'); g.box((x*(a+.010),0,hb-.075),.026,.26,.045,'post',0.,'+x' if x<0 else '-x'); g.hose([(x*(a+.018),-.085,hb-.070),(x*(a+.034),-.080,hb-.11),(x*(a+.040),0,hb-.135),(x*(a+.034),.080,hb-.11),(x*(a+.018),.085,hb-.070)],.013,6,'rope',1); [g.lathe((x*(a+.018),q,hb-.066),(x,0,0),[(0,.022),(.016,.020)],6,'rope',cap=(0,1)) for q in(-.087,.087)]
    def lid(m):
        for i in range(4): y=-d/2+d*(i+.5)/4; g.box(m@T3(0,y+.002*(i-1.5),.003*math.sin(i*2.1)),w+.075,d/4-.005,.026,'plank%d'%(i%2),0.,'')
        for x in(-.265,.265): g.box(m@T3(x,0,.021),.070,d+.045,.018,'post',0.,'-z'); [bolt(g,ap(m,(x,q,.029)),m[:3,2],.013,.008) for q in(-.17,.17)]
        for x in(-.265,.265): g.box(m@T3(x,0,-.020),.060,d-.06,.016,'post',0.,'+z') if opened else 0
    if not opened:
        lid(T3(0,0,h-.033))
        for x in(-.115,.115):   # two steel bands with a seal
            P=[(x,-b-.012,z0+.02),(x,-b-.012,h-.040),(x,-b-.004,h-.016),(x,b+.004,h-.016),(x,b+.012,h-.040),(x,b+.012,z0+.02)]; g.band(P,[(0,-1,0),(0,-1,.2),(0,-.7,1),(0,.7,1),(0,1,.2),(0,1,0)],.026,'band',.003,.75,back=False); g.box((x,-b-.018,h-.11),.036,.012,.030,'brass',0.,'+y')
    else:
        i_=t; [face(g,M4(rz(r)),-(p-i_),p-i_,z0,hb,q-i_,c) for r,p,q,c in((0,a,b,'plank0'),(180,a,b,'plank0'),(90,b,a,'plank1'),(-90,b,a,'plank1'))]     # inner sides
        for y in(-1,1): g.quad([(-a,y*b-(0 if y<0 else t),hb),(a,y*b-(0 if y<0 else t),hb),(a,y*b+(t if y<0 else 0),hb),(-a,y*b+(t if y<0 else 0),hb)],'post')
        for x in(-1,1): g.quad([(x*a-(0 if x<0 else t),-b+t,hb),(x*a+(t if x<0 else 0),-b+t,hb),(x*a+(t if x<0 else 0),b-t,hb),(x*a-(0 if x<0 else t),b-t,hb)],'post')
        g.sheet(lambda u,v:(-a+t+(w-2*t)*u,b-t-(d-2*t)*v,.19+.05*math.sin(u*7+1)*math.sin(v*6)+.13*(2*abs(u-.5))**3+.09*(2*abs(v-.5))**3),7,5,'straw',False)
        for i,(x,y,r) in enumerate(((-.23,-b+.03,-10),(.17,-b+.025,15),(a-.03,.05,95))): m=M4(rz(r),(x,y,hb-.05)); g.sheet(lambda u,v:tuple(ap(m,(-.09+.18*u,.035-.115*v,.055*math.sin(min(1,v*1.5)*math.pi*.75)-.10*max(0,v-.55)))),3,4,'straw',True)
        lid(M4(rx(69)@rz(3),(.04,b+.165,.262))); 
def toolbox(g,opened):
    w,d,h=.55,.30,.21; a,b=w/2,d/2
    if not opened: g.box((0,0,h/2),w,d,h,'tb',.010,'')
    else:
        for r,p,q,c in((0,a,b,'tb'),(180,a,b,'tb'),(90,b,a,'red_'),(-90,b,a,'red_')): c='tb'; face(g,M4(rz(r)),-p,p,0,h,-q,c); face(g,M4(rz(r)),-(p-.012),p-.012,.03,h,q-.012,'iron')
        g.quad([(-a+.01,-b+.01,.035),(a-.01,-b+.01,.035),(a-.01,b-.01,.035),(-a+.01,b-.01,.035)],'red'); g.quad([(-a,-b,0),(-a,b,0),(a,b,0),(a,-b,0)],'iron'); [g.box((0,y,h-.004),w+.006,.016,.014,'steel') for y in(-b+.006,b-.006)]; [g.box((x,0,h-.004),.016,d-.02,.014,'steel') for x in(-a+.006,a-.006)]; g.box((-.08,0,.10),.010,d-.03,.13,'steel')
    face(g,I4,-a+.028,a-.028,.012,h-.014,-b-.0025,'tbf')
    for x in(-1,1):
        for y in(-1,1): g.box((x*(a-.016),y*(b-.016),.022),.044,.044,.050,'corner')
        g.box((x*(a+.004),0,h*.62),.012,.13,.028,'steel')
    g.cyl((-a+.03,b+.006,h),(a-.03,b+.006,h),.009,7,'steel'); m=I4 if not opened else T3(0,b+.004,h)@M4(rx(-106))@T3(0,-b,-h)
    Pl=[(-b,0),(b,0),(b,.026),(d*.23,.080),(-d*.23,.080),(-b,.026)]; X=np.stack([A(0,1,0),A(0,0,1),A(1,0,0)],1); g.plate(m@M4(X,(-a,0,h+.001)),Pl,w,'tb',skip='',c=.007)
    [g.box(m@T3(x,0,h+.043),.020,d*.47,.080,'steel',.0,'-z') for x in(-a+.075,a-.075)]; g.box(m@T3(0,0,h+.083),w-.16,.10,.008,'steel',0.,'-z')
    for x in(-.115,.115): g.box(m@T3(x,0,h+.092),.026,.045,.022,'iron')
    g.hose([ap(m,p) for p in((-.115,0,h+.095),(-.112,0,h+.115),(-.085,0,h+.128),(.085,0,h+.128),(.112,0,h+.115),(.115,0,h+.095))],.008,6,'steel',1); g.cyl(ap(m,(-.070,0,h+.128)),ap(m,(.070,0,h+.128)),.015,8,'leather')
    for x in(-.165,.165): g.box((x,-b-.007,h-.050),.050,.012,.060,'brass'); g.box(m@T3(x,-b-.007,h+.013),.044,.012,.026,'brass'); g.box((x,-b-.018,h-.036) if not opened else (x,-b-.022,h-.066),.032,.012,.062 if not opened else .05,'steel'); g.cyl((x-.028,-b-.014,h-.078),(x+.028,-b-.014,h-.078),.006,6,'steel')
def cells(g,opened):
    w,d,h=.40,.35,.30; a,b=w/2,d/2
    g.box((0,0,.050),w,d,.080,'iron',.010); [g.box((x*(a-.05),y*(b-.05),.006),.06,.06,.014,'black',0.,'+z') for x in(-1,1) for y in(-1,1)]
    for r,p,q in((0,a,b),(180,a,b),(90,b,a),(-90,b,a)): face(g,M4(rz(r)),-p+.012,p-.012,.064,.086,-q-.002,'haz')
    face(g,I4,-.085,.085,.013,.061,-b-.002,'clf'); face(g,M4(rz(180)),-.085,.085,.013,.061,-b-.002,'clf')
    for x in(-1,1):
        for y in(-1,1): g.cyl((x*(a-.028),y*(b-.028),.085),(x*(a-.028),y*(b-.028),h-.050),.013,7,'brass',cap=(0,0)); g.lathe((x*(a-.028),y*(b-.028),.088),(0,0,1),[(0,.022),(.010,.022),(.014,.013)],8,'steel',cap=(0,0),sm=30)
    for y in(-1,1): g.box((0,y*(b-.012),h*.62),w-.05,.008,.022,'steel'); 
    top=lambda m: (g.box(m@T3(0,0,0),w,d,.045,'iron',.010),face(g,m@M4(None,(0,0,0)),-a+.012,a-.012,-.014,.012,-b-.002,'haz'),face(g,m@M4(rz(180)),-a+.012,a-.012,-.014,.012,-b-.002,'haz'),[bolt(g,ap(m,(x*(a-.028),y*(b-.028),.022)),m[:3,2],.016,.014,'brass') for x in(-1,1) for y in(-1,1)],[g.box(m@T3(x,0,.027),.030,.050,.016,'steel') for x in(-.095,.095)],g.hose([ap(m,p) for p in((-.095,0,.030),(-.092,0,.058),(-.066,0,.070),(.066,0,.070),(.092,0,.058),(.095,0,.030))],.009,6,'brass',1),g.cyl(ap(m,(-.055,0,.070)),ap(m,(.055,0,.070)),.016,8,'leather'))
    if not opened:
        top(T3(0,0,h-.030))
        for x in(-.105,0,.105):
            for y in(-.075,.075): cellp(g,(x,y,.180),(0,0,1),1.02,8)
    else:
        top(M4(ry(-64)@rz(4),(-a-.085,.02,.155)))
        for x in(-.105,0,.105):
            for y in(-.075,.075): g.lathe((x,y,.090),(0,0,1),[(0,.050),(.020,.048),(.021,.038),(.003,.034),(.002,0)],8,'brass',cap=(0,0),sm=30)
        g.hose([(a-.03,-b+.04,.10),(a+.03,-b-.01,.12),(a+.06,-b-.05,.05),(a+.02,-b-.10,.012)],.010,6,'black',3); g.lathe((a+.02,-b-.10,.012),(-.5,-1,-.05),[(0,.012),(.006,.018),(.03,.018),(.034,.010)],7,'brass')
def safe(g,opened):
    w,d,h=.90,.70,1.20; z0=.075; a,b=w/2,d/2; hh=h-z0; ft=.028
    for x in(-1,1):
        for y in(-1,1): g.lathe((x*(a-.10),y*(b-.10),0),(0,0,1),[(0,.060),(.040,.052),(.080,.068)],9,'iron',cap=(0,0),sm=30)
    sides=((180,a,b),(90,b,a),(-90,b,a))
    if not opened: g.box((0,0,z0+hh/2),w,d,hh,'ss',.022,'')
    else:
        [face(g,M4(rz(r)),-p,p,z0,h,-q,'ss') for r,p,q in sides]; g.quad([(-a,-b,h),(a,-b,h),(a,b,h),(-a,b,h)],'ss'); g.quad([(-a,-b,z0),(-a,b,z0),(a,b,z0),(a,-b,z0)],'iron'); t=.085; x0,x1,z1,z2=-a+t,a-t,z0+t,h-t; yf,yb=-b,b-t
        for q in([(-a,z0),(a,z0),(x1,z1),(x0,z1)],[(a,z0),(a,h),(x1,z2),(x1,z1)],[(a,h),(-a,h),(x0,z2),(x1,z2)],[(-a,h),(-a,z0),(x0,z1),(x0,z2)]): g.quad([(x,yf,z) for x,z in q],'steel')
        g.quad([(x0,yf,z1),(x0,yf,z2),(x0,yb,z2),(x0,yb,z1)][::-1] if False else [(x0,yb,z1),(x0,yf,z1),(x0,yf,z2),(x0,yb,z2)][::-1],'steel'); g.quad([(x1,yf,z1),(x1,yb,z1),(x1,yb,z2),(x1,yf,z2)][::-1],'steel'); g.quad([(x0,yb,z1),(x1,yb,z1),(x1,yb,z2),(x0,yb,z2)],'steel'); g.quad([(x0,yf,z2),(x0,yb,z2),(x1,yb,z2),(x1,yf,z2)],'steel'); g.sheet(lambda u,v:(x0+(x1-x0)*u,yb-(yb-yf)*v,z1+.010+.016*math.sin(u*9)*math.sin(v*8)+.02*max(0,u-.8)*5*v),6,4,'red',False)
        for z in(.50,.82): g.box((0,(yf+yb)/2+.04,z),x1-x0,yb-yf-.08,.016,'steel'); g.box((0,yf+.075,z),x1-x0,.014,.030,'brass')
    m=T3(0,-b,z0+hh/2) if not opened else T3(-a+.035,-b-.0,z0+hh/2)@M4(rz(-116))@T3(a-.035,0,0); wd,hd=w-.085,hh-.10; dt=.070
    g.box(m@T3(0,.010,0),wd,dt,hd,'ss',.014,''); face(g,m,-wd/2+.012,wd/2-.012,-hd/2+.012,hd/2-.012,.010-dt/2-.002,'sf'); yo=.010-dt/2; o=m[:3,:3]@A(0,-1,0); X,Y=m[:3,0],m[:3,2]
    if opened: face(g,m@M4(rz(180)),-wd/2+.05,wd/2-.05,-hd/2+.05,hd/2-.05,-.050,'steel'); [g.cyl(ap(m,(wd/2-.06,.030,z)),ap(m,(wd/2+.035,.030,z)),.024,9,'steel') for z in(-.34,0,.34)]; [g.box(m@T3(wd/2-.10,.052,z),.10,.022,.075,'brass') for z in(-.34,0,.34)]; g.box(m@T3(wd/2-.10,.054,0),.022,.012,.70,'steel')
    c=ap(m,(.0,yo-.002,.150)); g.lathe(c,o,[(0,.104),(.012,.110),(.022,.104),(.024,.088)],18,'brass',cap=(0,0),sm=35); g.lathe(c+o*.018,o,[(0,.092),(.012,.092),(.018,.086)],18,'steel',cap=(0,0),sm=35); disc(g,c+o*.0365,o,.087,'sdial',18); g.lathe(c+o*.036,o,[(0,.030),(.020,.026),(.024,.018)],10,'steel',cap=(0,1),sm=30); g.box(M4(np.stack([X,Y,o],1),c+Y*.118+o*.004),.018,.030,.012,'brass')
    c=ap(m,(.0,yo-.002,-.140)); g.lathe(c,o,[(0,.070),(.008,.074),(.016,.070),(.020,.044),(.060,.034),(.085,.040),(.100,.034)],12,'brass',cap=(0,1),sm=35)
    for i in range(5): t=i*1.2566+.3; e=X*math.cos(t)+Y*math.sin(t); g.lathe(c+o*.080+e*.02,e+o*.06,[(0,.012),(.115,.010)],7,'steel',cap=(0,0)); g.ball(c+o*.088+e*.145,.024,8,'brass',k_=5)
    for z in(-.33,.33): p=ap(m,(-wd/2-.006,-.022,z)); g.lathe(p-Y*.080,Y,[(0,.024),(.010,.031),(.076,.031),(.080,.024),(.084,.031),(.150,.031),(.160,.024)],8,'brass',sm=30)
    if not opened:
        for x in(-1,1): g.box((x*(a-.005),0,z0+.03),.022,d-.10,.045,'iron'); [bolt(g,(x*a,y,h-.10),(x,0,0),.022,.016,'brass') for y in(-.22,.22)]
def bag(g):
    R_=[.02,.18,.222,.214,.158,.060,.078,.108]; Z_=[0,.004,.095,.20,.290,.335,.375,.398]
    def f(u,v):
        a=(u-.28)*2*math.pi; q=(1-v)*7; i=min(6,int(q)); t=q-i; t=t*t*(3-2*t) if i in(4,5) else t; r=R_[i]*(1-t)+R_[i+1]*t; z=Z_[i]*(1-t)+Z_[i+1]*t; r*=1+.05*math.sin(a*3+q)+.07*math.sin(a*9)*max(0,q-3.6)/3.4+.03*math.sin(a*5-q*2); return (math.sin(a)*r*1.12+.022*q/3,-math.cos(a)*r+.012*math.sin(q),z)
    g.sheet(f,16,12,'bagc',False,fit=True); 
    def on(u,v,o=.0):   # a place on the cloth, o off it
        p=A(*f(u,v)); e=A(*f(u+.01,v))-A(*f(u-.01,v)); q=A(*f(u,min(1,v+.02)))-A(*f(u,max(0,v-.02))); n=nrm(np.cross(q,e)); return p+n*o,n
    for v in(.255,.300): R=[on(u,v)[0] for u in np.linspace(0,1,12)[:-1]]; c=np.mean(R,0); r=max(np.linalg.norm(p-c) for p in R); g.lathe(c-A(0,0,.011),(.05,.05,1),[(0,r*.96),(.007,r+.012),(.015,r+.012),(.022,r*.96)],11,'rope',cap=(0,0),sm=60)
    for u,v1 in((.36,.62),(.41,.52)): P=[on(u+.02*math.sin(i*1.9),v,.012)[0] for i,v in enumerate(np.linspace(.29,v1,5))]; g.hose(P,.010,6,'rope',1); g.ball(P[-1]-A(0,0,.012),.018,7,'rope',k_=4)
    S_=[on(u,v,.004) for u,v in((.985,.34),(.98,.44),(.985,.55),(1.0,.68),(1.02,.80))]; SP=[p for p,n in S_]+[A(-.235,-.17,.012),A(-.13,-.27,.010),A(-.02,-.29,.010)]; g.band(SP,[n for p,n in S_]+[(-.4,-.3,1),(0,0,1),(0,0,1)],.040,'strap',.007,.42); buckle(g,(-.13,-.27,.018),A(0,0,1),A(.3,1,0),1.2)
    cog(g,(.225,-.185,.004),.060,.018,9,'brass'); g.box(M4(rz(35)@ry(10),(-.02,-.36,.016)),.13,.055,.012,'rust'); cog(g,(.15,-.27,.004),.036,.014,8,'steel')
def haul(g):
    """what a beaten Trike drops: a big strongbox, burst open, things running out of it"""
    w,d,h=1.15,.75,.52; m=M4(rz(8)@rx(-7),(0,.10,.0)); B2=lambda c,sx,sy,sz,mat,c_=0.,sk='',r=None: g.box(m@M4(r,c),sx,sy,sz,mat,c_,sk)
    for i in range(3):
        z=.06+(h-.06)*(i+.5)/3; t=(h-.06)/3-.004; B2((0,d/2-.02,z),w-.04,.035,t,'dplank'); [B2((s*(w/2-.02),0,z),.035,d-.04,t,'dplank') for s in(1,-1)]
    B2((-.30,-d/2+.02,.14),.50,.035,.15,'dplank'); B2((.30,-d/2+.0,.13),.52,.035,.15,'dplank',0,'',rx(16)); g.beam((-.52,-.62,.03),(.02,-.70,.03),.15,.03,'dplank',up=(0,0,1)); g.beam((.28,-.74,.02),(.66,-.46,.05),.14,.03,'dplank',up=(0,.1,1)); B2((0,0,.05),w-.03,d-.03,.03,'dplank')
    for x in(-w/2+.10,0,w/2-.10): B2((x,d/2+.002,h/2),.07,.014,h,'iron'); [bolt(g,ap(m,(x,d/2+.008,z)),m[:3,:3]@A(0,1,0),.016,.012,'brass') for z in(.12,.40)]
    for x in(-w/2,w/2):
        for y in(-d/2,d/2): B2((x,y,.07),.09,.09,.14,'corner')
        B2((x,d/2,h-.06),.09,.09,.12,'corner'); s=np.sign(x); g.hose([ap(m,p) for p in((x+s*.005,-.12,.34),(x+s*.045,-.10,.28),(x+s*.055,.0,.255),(x+s*.045,.10,.28),(x+s*.005,.12,.34))],.014,6,'rope',1); [B2((x+s*.008,q,.345),.02,.05,.055,'brass',.004) for q in(-.12,.12)]
    ml=m@M4(rx(-112),(0,d/2,h)); n=6; R=d/2; P=[(-(R-math.cos(t)*R),math.sin(t)*.24) for t in np.linspace(0,math.pi,n+1)]     # lid thrown back
    for (ya,za),(yb,zb_) in zip(P,P[1:]): q=nrm(A(0,yb-ya,zb_-za)); up=A(0,-q[2],q[1]); up=-up if up[2]<0 else up; g.beam(ap(ml,(-w/2,(ya+yb)/2,(za+zb_)/2)),ap(ml,(w/2,(ya+yb)/2,(za+zb_)/2)),math.hypot(yb-ya,zb_-za)*1.02,.03,'dplank',up=ml[:3,:3]@up)
    for x in(-w/2+.10,0,w/2-.10): g.band([ap(ml,(x,y,z+.018)) for y,z in P],[ml[:3,:3]@A(0,-(y+R)*-1,z+.05) for y,z in P],.074,'iron',.010,9.)
    c=ap(ml,(0,-d+.01,.02)); g.box(M4(ml[:3,:3],c),.13,.03,.12,'brass',.008); B2((.02,-d/2-.02,.235),.12,.02,.09,'brass',.006,'',ry(24))
    hz=lambda x,y: ((.42+.05*math.cos(x*5)-.06*max(0,abs(x)-.2)) if y>-.18 else max(.012,.42-(-.18-y)*.72))*(1-max(0,abs(x)-.36)*(.4 if y>-.3 else 1.6))
    edge_=lambda u,v:.05*math.sin(u*23)+.03*math.sin(u*51); 
    def hp(u,v): y=.42-(1.16+edge_(u,v)*max(0,v-.7)/.3)*v; x=(-.50+1.0*u)*(1-.22*max(0,v-.6)/.4*abs(2*u-1)); return (x,y,max(-.004,hz(x,y)-.012+.028*math.sin(u*14+v*20)*math.sin(v*13+u*4)-(.02 if v>.97 else 0)))
    g.sheet(hp,10,11,'heap',False,fit=True); r=g.rng
    for i in range(24):
        x,y=r.uniform(-.47,.47),r.uniform(-.74,.28); z=hz(x,y)+r.uniform(-.005,.02); d3=nrm(A(r.uniform(-.8,.8),r.uniform(-1.1,.3),1)); g.box(M4(basis(d3)@rz(r.uniform(0,180)),(x,y,z)),r.uniform(.10,.24),r.uniform(.07,.14),r.uniform(.008,.022),r.choice(('rust','steel','teal','must','tb','iron')),0.,'-z')
    for i in range(14):
        x,y=r.uniform(-.44,.44),r.uniform(-.84,.25); z=hz(x,y)+.045; k_=i%4; d3=nrm(A(r.uniform(-1,1),r.uniform(-1,.3),r.uniform(.3,1)))
        if k_==0: cog(g,(x,y,z),r.uniform(.07,.12),.026,9,'brass' if r.random()<.7 else 'steel',d3)
        elif k_==1: g.cyl(A(x,y,z)-d3*.15,A(x,y,z)+d3*.15,.022,8,'steel' if r.random()<.5 else 'brass')
        elif k_==2: cellp(g,(x,y,z+.02),nrm(d3*A(1,1,.4)),1.05)
        else: g.hose([(x-.10,y,z-.03),(x-.05,y+.03,z+.05),(x+.05,y-.02,z+.05),(x+.12,y-.05,z-.03)],.013,6,'brass',2)
def loot_all():
    hk.use('l'); G={}
    def N(n,o=(0,0,0),den=1.):
        if n not in G: G[n]=Geo(n,o,den)
        return G[n]
    for n,fn in(('crate',crate),('toolbox',toolbox),('cells',cells),('safe',safe)): fn(N(n),False); fn(N(n+'_open'),True)
    bag(N('bag')); haul(N('haul'))
    g=N('scrap'); g.box(M4(rz(20)@rx(25),(0,0,0)),.17,.12,.012,'rust'); g.box(M4(rz(-30)@ry(30),(.02,.01,.02)),.05,.19,.012,'teal'); g.cyl((-.07,-.05,-.03),(.06,.06,.05),.014,8,'steel'); g.lathe((.05,-.05,.02),(.3,-.4,1),[(0,.030),(.022,.030)],6,'steel',sm=20)
    g=N('part'); cog(g,(0,0,-.015),.085,.026,11,'brass'); cog(g,(.065,.055,.010),.046,.020,8,'steel',(.1,.1,1),'brass')
    g=N('cell'); cellp(g,(0,0,0),(0,0,1),1.15,12); return G
