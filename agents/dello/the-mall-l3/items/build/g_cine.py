# The Little Cinema: tabletop popcorn machine and an old 35 mm projector on its stand. All drawn in code for The Mall
#   blender -b --python g_cine.py -- <ids>
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from g_new import *; import g_new as GN
ALX=lambda s,x,y,z:frame((x,y,z),(0,1,0),(0,0,s),(s,0,0))       # a round part whose axis points along x (s=1 right, s=-1 left)
ALF=lambda x,y,z:frame((x,y,z),(1,0,0),(0,0,1),(0,-1,0))          # axis toward the front
for s in(1,-1): M_=ALX(s,0,0,0)[:3,:3]; assert abs(np.linalg.det(M_)-1)<1e-6
def flatpoly(m,Q,T,uv=None):
    """a flat outline (counter-clockwise) as one face looking up in its own space"""
    Q=np.array(Q,float); tri=tessellate_polygon([[Vector((a,b,0)) for a,b in Q]]); F=[t if (Q[t[1]]-Q[t[0]])[0]*(Q[t[2]]-Q[t[0]])[1]-(Q[t[1]]-Q[t[0]])[1]*(Q[t[2]]-Q[t[0]])[0]>0 else t[::-1] for t in tri]; S.add(m,np.column_stack([Q,np.zeros(len(Q))]),np.tile([0,0,1.],(len(Q),1)),Q if uv is None else np.array([uv(*q) for q in Q]),np.array(F),np.zeros(len(Q)),T,fixuv=uv is not None)
def ico():
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=1); bm.verts.index_update(); P=np.array([v.co[:] for v in bm.verts]); F=np.array([[v.index for v in f.verts] for f in bm.faces]); bm.free(); return P,F
def kernel(seed,at_,r=.0098):
    """one popped kernel: a few soft lobes round a yellow heart"""
    def f():
        g=np.random.default_rng(seed); D,F=ico(); k=5; C=nrm(g.normal(size=(k,3)))*g.uniform(.38,.62,(k,1)); R_=g.uniform(.46,.66,k); b=D@C.T; q=R_**2-(C**2).sum(1)+b**2; t=np.where(q>0,b+np.sqrt(np.maximum(q,0)),.40).max(1); t=np.maximum(t,.42); P=D*t[:,None]*r; N=np.zeros_like(P); n=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]); [np.add.at(N,F[:,i],n) for i in range(3)]; low=t[F].mean(1)<np.quantile(t[F].mean(1),.20)
        S.add('corn',P+at_,N,P[:,:2],F[~low],np.zeros(len(P))); S.add('butter',P+at_,N,P[:,:2],F[low],np.zeros(len(P)))
    return f
def popper(id):
    lum=np.array(json.load(open(T_+'popheap.json'))); KX,KY=.52,.42; hx,hy=.2535,.2035; z0=.2035; g=np.random.default_rng(5)
    def H(x,y):      # x,y in the machine's own space
        px,py=(x+hx)/(2*hx)*KX,(hy-y)/(2*hy)*KY; b=.030+.128*np.exp(-(((x+.045)/.19)**2+((y-.055)/.155)**2))+.030*np.exp(-(((x-.17)/.10)**2+((y+.02)/.13)**2)); d=np.sqrt(((np.stack([px,py],-1)[...,None,:]-lum)**2).sum(-1)).min(-1); return b+.0085*np.sqrt(np.clip(1-(d/.0100)**2,0,1))
    RA=(.28**2+.12**2)/.24; arch=[(RA*math.sin(t),.17-RA+RA*math.cos(t)) for t in np.linspace(math.asin(.28/RA),-math.asin(.28/RA),25)]; board=[(-.28,0),(.28,0)]+arch; zs=.7555
    def f():
        for x in(-1,1):
            for y in(-1,1): S.lathe('cordb',[(0,0),(.018,0),(.021,.004),(.019,.020),(0,.020)],at(x*.235,y*.185,0),14,0)
        S.box('redp',(.560,.460,.167),at(0,0,.018),.009,0,seg=3); flat('popbase',.500,.130,FACE(0,-.2304,.1035)); beading('goldp',.560,.460,.018,[(0,0),(.006,.001),(.007,.006),(.006,.012),(0,.013)])
        S.box('redp',(.590,.490,.014),at(0,0,.185),.004,0,seg=1); beading('goldp',.590,.490,.1865,[(0,0),(.0045,.0015),(.0060,.0055),(.0045,.0095),(0,.011)]); S.box('trayin',(.512,.412,.004),at(0,0,.199),.001,0,seg=1)
        for x in(-1,1):
            for y in(-1,1):
                S.box('redp',(.022,.022,.527),at(x*.267,y*.217,.199),.004,2,seg=1); [S.box('goldp',(.027,.027,.010),at(x*.267,y*.217,z),.002,0,seg=1) for z in(.199,.7145)]; S.tube('goldp',[(x*.2775,y*.2275,.209),(x*.2775,y*.2275,.7145)],.0022,None,n=5,caps=False)
        for x in(-1,1): S.box('goldp',(.007,.412,.007),at(x*.267,0,.199),.0015,1,seg=1); S.box('goldp',(.007,.412,.007),at(x*.267,0,.7185),.0015,1,seg=1)
        for z in(.199,.7185): S.box('goldp',(.512,.007,.007),at(0,-.217,z),.0015,0,seg=1)
        for s in(-1,1):      # two doors at the back, for the person who fills the bags
            c=s*.1275
            for x in(-1,1): S.box('redp',(.020,.014,.516),at(c+x*.1165,.217+(.004 if s>0 else -.004),.2045),.003,2,seg=1)
            for z in(.2045,.7005): S.box('redp',(.213,.014,.020),at(c,.217+(.004 if s>0 else -.004),z),.003,0,seg=1)
            S.lathe('goldp',[(0,0),(.0055,0),(.0045,.006),(.0095,.011),(.0100,.016),(.0060,.020),(0,.021)],frame((s*.0225,.224+(.004 if s>0 else -.004),.450),(-1,0,0),(0,0,1),(0,1,0)),14,0)
        # the roof: a flat red canopy, a striped scalloped edge, and a barrel top between two arched boards
        S.box('redp',(.600,.500,.030),at(0,0,.7255),.007,0,seg=2); beading('goldp',.600,.500,.7265,[(0,0),(.0045,.0015),(.0060,.0055),(.0045,.0095),(0,.011)]); S.box('redin',(.512,.412,.002),at(0,0,.7238),0,0,seg=0)
        def fringe(L,n,T):
            w=L/n
            for i in range(n): x=(i+.5)*w-L/2; q=[(x+w/2,0),(x-w/2,0),(x-w/2,-.018)]+[(x-w/2*math.cos(t),-.018-.020*math.sin(t)) for t in np.linspace(0,PI,8)[1:-1]]+[(x+w/2,-.018)]; flatpoly('cream2' if i%2 else 'redp',q,T)
        fringe(.594,14,FACE(0,-.2475,.7265)); fringe(.594,14,frame((0,.2475,.7265),(-1,0,0),(0,0,1),(0,1,0))); [fringe(.494,12,frame((s*.2975,0,.7265),(0,s,0),(0,0,1),(s,0,0))) for s in(-1,1)]
        for s in(-1,1):
            T=FACE(0,-.212,zs) if s<0 else frame((0,.212,zs),(-1,0,0),(0,0,1),(0,1,0)); S.slab('redp',board,.018,T,b=.003)
            if s<0: flatpoly('popsign',[(x*.985,.0022+z*.977) for x,z in board],T@at(0,0,.0182),lambda x,z:(x/.56+.5,z/.17))
            c=np.array([(x,z,.016) for x,z in [(.28,0)]+arch+[(-.28,0)]]); S.tube('goldp',c@T[:3,:3].T+T[:3,3],.0048,None,n=7)
            if s<0:
                for t in np.linspace(-.70,.70,15): r=RA-.0125; S.lathe('bulb',[(.0068,0),(.0072,.003),(.0050,.0068),(0,.0084)],T@at(r*math.sin(t),.17-RA+r*math.cos(t),.0182),9,0)
        rr=RA-.007; t1=math.asin(.273/rr); n=20; t=np.linspace(-t1,t1,n); P=np.array([(rr*math.sin(a),y,zs+.17-RA+rr*math.cos(a)) for y in(-.213,.213) for a in t]); N=np.array([(math.sin(a),0,math.cos(a)) for _ in(0,1) for a in t]); F=[]; [F.extend([(i,i+1,i+1+n),(i,i+1+n,i+n)]) for i in range(n-1)]; S.add('redp',P,N,P[:,[1,0]],fix(P,F,N),np.zeros(len(P)))
        for s in(-1,1): S.box('redp',(.012,.426,.046),at(s*.267,0,zs),.002,1,seg=1)
        for y in(-.075,.075): S.tube('goldp',[(rr*math.sin(a),y,zs+.17-RA+rr*math.cos(a)) for a in np.linspace(-t1,t1,16)],.0035,None,n=5,caps=False)
        # the kettle, hung from the roof, with half its lid up
        y=.030; S.lathe('kett',[(0,.4700),(.060,.4700),(.080,.4760),(.0905,.4950),(.0930,.5200),(.0930,.5780),(.0985,.5815),(.0990,.5860),(.0900,.5870),(.0885,.5800),(.0870,.5500),(0,.5500)],at(0,y,0),36,0); [S.lathe('kett',[(.0932,z),(.0950,z+.002),(.0950,z+.005),(.0932,z+.007)],at(0,y,0),36,0) for z in(.503,)]
        lid=[(.0955*math.cos(t),.0955*math.sin(t)) for t in np.linspace(0,PI,17)]; S.slab('kett',lid,.0030,at(0,y+.002,.5865),b=.0010); S.slab('kett',[(x,-q) for x,q in lid[::-1]],.0030,at(0,y-.002,.5900,rx=-62),b=.0010); S.tube('nick',[(-.090,y,.5905),(.090,y,.5905)],.0034,None,n=7); S.lathe('cordb',[(0,0),(.0045,0),(.0040,.008),(.0085,.013),(.0070,.021),(0,.023)],at(0,y+.055,.5890),12,0)
        for s in(-1,1): S.tube('nick',[(s*.140,y,.727),(s*.140,y,.560),(s*.132,y,.545),(s*.092,y,.545)],.0055,None,n=8); S.lathe('nick',[(0,0),(.013,0),(.013,.004),(0,.006)],ALX(s,s*.0915,y,.545),14,0); S.lathe('goldp',[(0,0),(.016,0),(.012,.006),(0,.006)][::1],at(s*.140,y,.7165),14,0)
        S.tube('nick',[(0,y-.093,.545),(0,y-.150,.545),(0,y-.160,.548)],.0045,None,n=7); S.lathe('cordb',[(0,0),(.0085,.001),(.0105,.012),(.0105,.036),(.0070,.043),(0,.044)],ALF(0,y-.152,.546),14,0)
        a=np.linspace(0,7*2*PI,50); S.tube('cordb',np.column_stack([.062+.0065*np.cos(a),y+.060+.0065*np.sin(a),np.linspace(.592,.722,50)]),.0017,None,n=4)
        S.lathe('goldp',[(0,.7235),(.030,.7235),(.028,.7120),(.014,.7060),(0,.7060)][::-1],at(0,-.120,0),18,0); S.lathe('bulb',[(0,.6560),(.012,.6590),(.021,.6690),(.0225,.6800),(.0170,.6950),(.0110,.7070)],at(0,-.120,0),16,0)
        # the drift
        nx,ny=54,44; X,Y=np.meshgrid(np.linspace(-hx,hx,nx),np.linspace(-hy,hy,ny)); Z=H(X,Y); P=np.stack([X,Y,z0+Z],-1); N=np.cross(np.gradient(P,axis=1),np.gradient(P,axis=0)).reshape(-1,3); U=np.stack([(X+hx)/(2*hx),(Y+hy)/(2*hy)],-1).reshape(-1,2); I=(np.arange(ny-1)[:,None]*nx+np.arange(nx-1)).ravel(); F=np.concatenate([np.stack([I,I+1,I+nx+1],1),np.stack([I,I+nx+1,I+nx],1)]); S.add('heap',P.reshape(-1,3),N,U,F,np.zeros(nx*ny),fixuv=True)
        for E_,n_,dv in((P[0],(0,-1,0),(0,1)),(P[-1],(0,1,0),(0,-1)),(P[:,0],(-1,0,0),(1,0)),(P[:,-1],(1,0,0),(-1,0))):     # what you see of it through the glass, right down to the tray
            k=len(E_); lo=E_.copy(); lo[:,2]=z0-.001; u0=np.stack([(E_[:,0]+hx)/(2*hx),(E_[:,1]+hy)/(2*hy)],-1); u1=u0+np.array(dv)*np.stack([(E_[:,2]-lo[:,2])/(2*hx),(E_[:,2]-lo[:,2])/(2*hy)],-1); q=np.vstack([E_,lo]); F=[]; [F.extend([(i,i+1,i+1+k),(i,i+1+k,i+k)]) for i in range(k-1)]; nn=np.tile(np.array(n_,float),(2*k,1)); S.add('heap',q,nn,np.vstack([u0,u1]),fix(q,F,nn),np.zeros(2*k),fixuv=True)
        # a tin scoop, pushed into the drift
        zc=z0+float(H(np.array(.135),np.array(-.075))); a=np.linspace(-1.75,1.75,13)
        def sc():
            for sg,rad in((1,.0340),(-1,.0332)):
                P=np.array([(rad*math.sin(t),y_,rad*(1-math.cos(t))) for y_ in(-.060,.050) for t in a]); N=np.array([(math.sin(t)*sg,0,-math.cos(t)*sg) for _ in(0,1) for t in a]); F=[]; [F.extend([(i,i+1,i+14),(i,i+14,i+13)]) for i in range(12)]; S.add('kett',P,N,P[:,:2],fix(P,F,N),np.zeros(26))
            flatpoly('kett',[(.034*math.sin(t),.034*(1-math.cos(t))) for t in np.linspace(-1.75,1.75,13)],frame((0,.050,0),(-1,0,0),(0,0,1),(0,1,0))); S.tube('kett',[(0,.049,.030),(0,.066,.034),(0,.080,.040)],.0055,None,n=8); S.lathe('wald',[(0,0),(.0080,.001),(.0095,.012),(.0085,.040),(.0100,.060),(.0070,.068),(0,.069)],frame((0,.078,.039),(1,0,0),(0,-.33,.94),(0,.94,.33)),12,0)
        S.group(sc,at(.135,-.075,zc-.012,rx=24,rz=-28))
    MT['cream2']=((.80,.74,.60),.55,0,0,0); body=wmesh(take(f),'popper',wear=0,angle=42,weld=4e-6)
    base=[np.array((-.10,-.14,0.)),np.array((.05,-.13,0.)),np.array((.0,-.05,0.))]; ks=[];cp={}; g=np.random.default_rng(9)
    for i,b in enumerate(base): b[2]=z0+float(H(np.array(b[0]),np.array(b[1])))+.0045; ks.append(wmesh(take(kernel(20+i,b)),'k%d'%i,wear=0,angle=80,weld=1e-7)); cp[i+1]=[]
    def put(i,p):
        R=(Matrix.Rotation(g.uniform(0,TAU),4,'Z')@Matrix.Rotation(g.uniform(0,TAU),4,'X')); cp[i+1].append(Matrix.Translation(Vector(p))@<email>(float(g.uniform(.86,1.14)),4)@Matrix.Translation(-Vector(base[i])))
    n=0
    while n<13:
        x,y=g.uniform(-.24,.24),g.uniform(-.195,.10)
        if (x-.135)**2+(y+.06)**2<.055**2: continue
        put(n%3,(x,y,z0+float(H(np.array(x),np.array(y)))+.0035)); n+=1
    for j in range(13): t=g.uniform(PI*1.04,PI*1.96); r=.080*math.sqrt(g.uniform(.05,1)); x,y=r*math.cos(t),.030+r*math.sin(t); put(j%3,(x,y,.5560+.030*(1-(r/.090)**2)+g.uniform(0,.004)))
    q=[]; a,b=.255,.217; z1,z2=.206,.7185; q+=[[(-a,-b,z1),(a,-b,z1),(a,-b,z2),(-a,-b,z2)],[(a+.012,-.205,z1),(a+.012,.205,z1),(a+.012,.205,z2),(a+.012,-.205,z2)],[(-a-.012,.205,z1),(-a-.012,-.205,z1),(-a-.012,-.205,z2),(-a-.012,.205,z2)],[(.238,.221,.222),(.017,.221,.222),(.017,.221,.703),(.238,.221,.703)],[(-.017,.213,.222),(-.238,.213,.222),(-.238,.213,.703),(-.017,.213,.703)]]
    LC.GLASS_[:]=[(panes(q),(.10,.12,.12),.06,.04)]
    done(id,[body]+ks,copies=cp,size=2048,shelf=1024,q=74,ao=.45,ao_dist=.10,back=.8,under=.35,view=(-.7,-1.5,.42),boost={'popsign':1.6,'bulb':1.3},drop=False); peek(id,'close',(0,-.4,.42),2.1,(-.4,-1.5,.35)); peek(id,'sign',(0,-.4,.85),2.4,(-.35,-1.5,.2)); peek(id,'back',(0,0,.5),1.1,(.8,1.5,.5)); peek(id,'kettle',(0,-.2,.62),2.8,(-.7,-1.4,.55))
# ---------------------------------------------------------------- the projector
def projector(id):
    fx=-.115; RY=-.030; U0,L0=1.395,.600
    def reel(y,z,rf):
        n=44; o=[(.185*math.cos(i/n*TAU),.185*math.sin(i/n*TAU)) for i in range(n)]; hs=[[(.112*math.cos(j/5*TAU+.3)+.037*math.cos(-i/16*TAU),.112*math.sin(j/5*TAU+.3)+.037*math.sin(-i/16*TAU)) for i in range(16)] for j in range(5)]; al=np.array(o+[p for h in hs for p in h]); tri=tessellate_polygon([[Vector((a,b,0)) for a,b in q] for q in [o]+hs])
        for s in(-1,1):
            T=ALX(s,fx+s*.0195,y,z); P=np.column_stack([al,np.zeros(len(al))]); N=np.tile([0,0,1.],(len(al),1)); F=[t if np.cross(al[t[1]]-al[t[0]],al[t[2]]-al[t[0]])>0 else t[::-1] for t in tri]; S.add('nick',P,N,al,np.array(F),np.zeros(len(al)),T); S.lathe('nick',[(.1832,-.0012),(.1862,-.0008),(.1868,.0008),(.1848,.0022),(.1822,.0008)],T,n,0)
            for h in hs: q=np.array([(a,b,.0004) for a,b in h+h[:1]]); S.tube('nick',q@T[:3,:3].T+T[:3,3],.0011,None,n=4,caps=False)
            S.lathe('nick',[(.044,0),(.044,.0022),(.030,.0030),(.028,.0052),(.012,.0056),(.011,.0085),(0,.0088)],T,24,0)
        S.lathe('filmb',[(.030,-.0174),(rf,-.0174),(rf,.0174),(.030,.0174)],ALX(1,fx,y,z),48,0); [S.lathe('filmr',[(r+.0006,-.0177),(r+.0016,-.0177)][::-1] if s<0 else [(r+.0016,.0177),(r+.0006,.0177)],ALX(1,fx,y,z),48,0) for r in np.arange(.046,rf-.004,.0105) for s in(-1,1)]
    def strip(path,w=.0349):
        Q=S.spline(path,4); n=len(Q); d=np.gradient(Q,axis=0); d=nrm(d); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]; P=np.vstack([[(fx+s*w/2,a,b) for a,b in Q] for s in(-1,1)]); N=np.tile(np.column_stack([np.zeros(n),d[:,1],-d[:,0]]),(2,1)); F=[]; [F.extend([(i,i+1,i+1+n),(i,i+1+n,i+n)]) for i in range(n-1)]; S.add('film35',P,N,np.vstack([np.column_stack([np.full(n,u),-L/.076]) for u in(0,1)]),fix(P,F,N),np.zeros(2*n),fixuv=True)
    def f():
        # stand: an iron foot, a tapered column, a tilting block and the table
        S.slab('cast',rpoly([(-.215,-.285),(.215,-.285),(.215,.315),(-.215,.315)],.07,6),.030,at(0,0,.026),b=.009)
        for x in(-1,1):
            for y in(-.225,.255): S.lathe('cordb',[(0,0),(.024,0),(.025,.005),(.016,.014),(.010,.016),(.010,.027),(0,.027)],at(x*.155,y,0),16,0); S.lathe('nick',[(0,0),(.013,0),(.013,.009),(.006,.010),(.006,.022),(0,.024)],at(x*.155,y,.0555),6,0)
        S.box('cast',(.180,.270,.014),at(0,.020,.054),.004,1,seg=1); [S.lathe('nick',[(0,0),(.009,0),(.009,.006),(0,.007)],at(x*.075,.020+y*.118,.0675),6,0) for x in(-1,1) for y in(-1,1)]
        S.slab('enam',[(-.085,.066),(.125,.066),(.088,.800),(-.062,.800)],.116,SIDE(-.058),b=.012); S.slab('enamd',rpoly([(-.052,.130),(.092,.130),(.066,.560),(-.030,.560)],.012,3),.0030,SIDE(.0575),b=.0022)
        S.box('gunm',(.140,.150,.047),at(0,.010,.798),.008,0,seg=2); [S.lathe('nick',[(0,0),(.026,0),(.026,.005),(.018,.008),(.010,.009),(.010,.016),(0,.017)],ALX(s,s*.070,.010,.822),20,0) for s in(-1,1)]
        S.box('cast',(.290,.250,.025),at(.060,-.065,.845),.006,0,seg=2); S.box('cast',(.420,.300,.025),at(.010,.205,.845),.006,0,seg=2)
        # control box on the front of the column
        S.box('enamd',(.092,.036,.140),at(0,-.092,.600,rx=0),.006,2,seg=2); T=FACE(0,-.1100,.670); S.lathe('nick',[(0,0),(.012,0),(.012,.003),(.009,.004),(0,.004)],T@at(-.022,.036,0),16,0); S.lathe('ruby',[(.0085,.004),(.0080,.008),(.0045,.0112),(0,.0122)],T@at(-.022,.036,0),14,0)
        for x in(-.022,.022): S.lathe('nick',[(0,0),(.0075,0),(.0075,.003),(.0045,.004),(0,.004)],T@at(x,-.018,0),8,0); S.tube('nick',[(0,0,0),(0,.007 if x>0 else -.007,.013)],[.0020,.0034],T@at(x,-.018,.003),n=7)
        S.lathe('cordb',[(0,0),(.0135,0),(.0125,.008),(.0110,.011),(0,.011)],T@at(.022,.036,0),16,0); S.box('goldp',(.0018,.0085,.0010),T@at(.022,.0405,.0109),0,1,seg=0)
        # the lamp house: round-shouldered, with cooling slats, a ruby peephole and a chimney
        lx,ly=-.045,.215; S.box('enam',(.300,.270,.345),at(lx,ly,.869),.030,2,seg=4); S.box('enamd',(.292,.262,.012),at(lx,ly,.868),.004,0,seg=1)
        S.lathe('enam',[(.060,0),(.054,.006),(.052,.040),(0,.040)],at(-.030,.225,1.212),28,0); S.lathe('gap',[(.047,.038),(.047,.058)],at(-.030,.225,1.212),24,0); [S.box('enam',(.006,.012,.022),at(-.030,.225,1.250)@at(0,0,0,rz=i*45)@at(.049,0,0),0,2,seg=0) for i in range(8)]; S.lathe('enam',[(0,.056),(.066,.056),(.069,.060),(.062,.070),(.030,.080),(0,.082)],at(-.030,.225,1.212),28,0); S.lathe('nick',[(0,0),(.006,0),(.005,.006),(.009,.011),(.006,.018),(0,.019)],at(-.030,.225,1.293),12,0)
        for s,xw in((-1,lx-.150),(1,lx+.150)):
            T=frame((xw,ly,0),(0,s,0),(0,0,1),(s,0,0)); S.slab('gap',rpoly([(-.082,1.075),(.082,1.075),(.082,1.172),(-.082,1.172)],.010,3),.0012,T,b=.0004)
            for i in range(6): S.box('enam',(.160,.0120,.0035),T@at(0,1.0835+i*.0162,.0030,rx=38),.0012,0,seg=1)
            S.lathe('nick',[(.0150,0),(.0215,0),(.0215,.004),(.0190,.0065),(.0150,.0050)],T@at(0,1.034,0),24,0); S.lathe('ruby',[(0,.0008),(.0152,.0008),(.0110,.0036),(0,.0046)][1:],T@at(0,1.034,0),18,0)
        T=frame((lx-.150,ly,.948),(0,-1,0),(0,0,1),(-1,0,0)); S.slab('goldp',rpoly([(-.062,-.0255),(.062,-.0255),(.062,.0255),(-.062,.0255)],.005,3),.0020,T,b=.0006); flat('projplate',.1200,.0480,T@at(0,0,.00215)); [S.lathe('goldp',[(0,0),(.0024,0),(.0018,.0011),(0,.0014)],T@at(x*.0575,y*.0215,.0020),8,0) for x in(-1,1) for y in(-1,1)]
        S.lathe('cordb',[(0,0),(.007,0),(.006,.010),(.013,.016),(.012,.026),(0,.028)],frame((lx+.10,ly+.134,1.04),(-1,0,0),(0,0,1),(0,1,0)),16,0); [S.box('nick',(.016,.006,.050),at(lx-.125,ly+.136,z),.002,2,seg=1) for z in(.93,1.13)]
        # the light's way: snout, shutter housing, gate, lens
        S.lathe('enam',[(.046,0),(.046,.018),(.034,.060),(.027,.084),(0,.084)],ALF(fx,.082,1.030),28,0); S.lathe('nick',[(.0465,.001),(.0490,.002),(.0490,.007),(.0465,.008)],ALF(fx,.082,1.030),28,0); S.lathe('enamd',[(0,0),(.070,0),(.074,.003),(.074,.015),(.070,.018),(0,.018)],ALF(fx+.006,.002,1.030),36,0); S.lathe('nick',[(0,0),(.012,0),(.012,.004),(0,.006)],ALF(fx+.006+.045,-.016,1.075),12,0)
        S.box('nick',(.047,.070,.104),at(fx,-.056,.978),.003,2,seg=1); S.box('gunm',(.044,.006,.070),at(fx,-.1050,.995),.002,2,seg=1); [S.box('nick',(.004,.014,.090),at(fx+s*.0215,-.100,.985),.001,2,seg=1) for s in(-1,1)]
        S.lathe('gunm',[(0,0),(.023,0),(.023,.016),(.0295,.020),(.0295,.092),(.0325,.096)],ALF(fx,-.107,1.030),32,0); S.lathe('nick',[(.0325,.096),(.0335,.098),(.0335,.120),(.0325,.122)],ALF(fx,-.107,1.030),32,0); S.lathe('gunm',[(.0325,.122),(.0325,.150),(.0365,.156),(.0370,.200),(.0355,.2045),(.0325,.2045),(.0305,.190)],ALF(fx,-.107,1.030),32,0); S.lathe('lens',[(.0310,.1890),(.0220,.1945),(.0110,.1975),(0,.1985)],ALF(fx,-.107,1.030),28,0)
        [S.lathe('nick',[(.0330,z),(.0345,z+.001),(.0345,z+.0025),(.0330,z+.0035)],ALF(fx,-.107,1.030),32,0) for z in(.100,.107,.114)]
        S.lathe('enamd',[(.0295,0),(.041,0),(.043,.002),(.043,.026),(.041,.028),(.0295,.028)],ALF(fx,-.137,1.030),28,0); S.box('enamd',(.030,.028,.040),at(fx+.040,-.151,1.010),.004,2,seg=1); S.lathe('nick',[(0,0),(.004,0),(.004,.010),(.010,.011),(.010,.019),(0,.020)],at(fx,-.151,1.0725),12,0)
        # the head: gears live inside, film runs down the outside
        S.box('enam',(.170,.225,.320),at(0,-.0575,.869),.018,2,seg=3); T=frame((.085,-.058,0),(0,1,0),(0,0,1),(1,0,0)); S.slab('enamd',rpoly([(-.088,.895),(.088,.895),(.088,1.010),(-.088,1.010)],.012,3),.004,T,b=.0015)
        for y,z in((-.075,1.160),(-.075,.906)): S.lathe('gunm',[(0,0),(.021,0),(.021,.006),(.0185,.0085),(.0185,.0115),(.0150,.0118),(.0150,.0482),(.0185,.0485),(.0185,.0515),(.010,.0525),(.009,.056),(0,.057)],ALX(-1,-.0845,y,z),24,0); [S.box('nick',(.0022,.0040,.0026),ALX(-1,-.0845,y,z)@at(0,0,0,rz=i*30)@at(.0165,0,q),0,0,seg=0) for i in range(12) for q in(.0140,.0440)]
        for y,z in((-.112,1.186),(-.112,.882)): S.lathe('nick',[(0,0),(.006,0),(.006,.010),(.0105,.012),(.0105,.048),(.006,.050),(0,.051)],ALX(-1,-.0845,y,z),16,0)
        strip([(RY-.1255,U0),(-.1520,1.330),(-.1300,1.240),(-.0980,1.180),(-.0915,1.160),(-.0980,1.142),(-.1260,1.126),(-.1420,1.108),(-.1360,1.090),(-.1090,1.078),(-.0985,1.060),(-.0985,1.030),(-.0985,.998),(-.1090,.980),(-.1360,.966),(-.1420,.950),(-.1260,.934),(-.0980,.922),(-.0915,.906),(-.0980,.886),(-.1130,.800),(-.1170,.700),(RY-.0815,L0)])
        # reels and what carries them
        S.slab('enamd',rpoly([(-.062,1.180),(.002,1.180),(-.012,U0+.020),(-.048,U0+.020)],[.004,.004,.017,.017],5),.014,SIDE(-.076),b=.0035); S.lathe('nick',[(0,0),(.0075,0),(.0075,.096),(0,.096)],ALX(-1,-.060,RY,U0),14,0); S.lathe('gunm',[(0,0),(.0130,0),(.0115,.012),(0,.014)],ALX(-1,-.1465,RY,U0),6,0)
        S.lathe('gunm',[(0,0),(.034,0),(.030,.010),(.016,.016),(.016,.034),(0,.034)],ALX(-1,-.0570,RY,L0),24,0); S.lathe('nick',[(0,0),(.0075,0),(.0075,.060),(0,.060)],ALX(-1,-.088,RY,L0),14,0); S.lathe('gunm',[(0,0),(.0130,0),(.0115,.012),(0,.014)],ALX(-1,-.1465,RY,L0),6,0)
        reel(RY,U0,.125); reel(RY,L0,.081)
        # motor, flywheel and belt on the far side
        my,mz,wy,wz=-.010,.926,-.060,1.100; S.lathe('enamd',[(0,0),(.034,0),(.043,.008),(.043,.080),(.034,.088),(0,.088)],ALX(1,.1000,my,mz),28,0); [S.lathe('enam',[(.0432,z),(.0455,z+.001),(.0455,z+.004),(.0432,z+.005)],ALX(1,.1000,my,mz),28,0) for z in(.018,.030,.042,.054,.066)]; S.box('cast',(.070,.060,.026),at(.145,my,.866),.003,0,seg=1); S.lathe('nick',[(0,0),(.006,0),(.006,.008),(.0175,.009),(.0145,.0135),(.0175,.018),(.006,.019),(0,.020)],ALX(1,.186,my,mz),20,0)
        S.lathe('nick',[(0,0),(.010,0),(.010,.112),(0,.112)],ALX(1,.084,wy,wz),16,0); S.lathe('gunm',[(.010,.107),(.056,.107),(.062,.109),(.0590,.1135),(.062,.118),(.056,.120),(.020,.120),(.016,.128),(0,.130)],ALX(1,.088,wy,wz),36,0); S.lathe('cordb',[(0,0),(.006,0),(.006,.008),(.0105,.012),(.0105,.028),(.006,.033),(0,.034)],ALX(1,.2055,wy-.040,wz),14,0)
    def hull(p):
        p=sorted(set((round(a,6),round(b,6)) for a,b in p)); cr=lambda o,a,b:(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0]); h=[]
        for q in(p,p[::-1]):
            k=len(h)
            for v in q:
                while len(h)-k>=2 and cr(h[-2],h[-1],v)<=0: h.pop()
                h.append(v)
            h.pop()
        return h
    def g_():
        f(); my,mz,wy,wz=-.010,.926,-.060,1.100; h=hull([(wy+.0600*math.cos(t),wz+.0600*math.sin(t)) for t in np.linspace(0,TAU,40)[:-1]]+[(my+.0155*math.cos(t),mz+.0155*math.sin(t)) for t in np.linspace(0,TAU,24)[:-1]]); S.tube('beltm',[(.2013,a,b) for a,b in h+h[:2]][:-1],.0024,None,n=6,caps=False)
        S.tube('cordb',S.spline([(.075,.345,.905),(.082,.362,.880),(.084,.368,.780),(.080,.330,.500),(.070,.200,.260),(.050,.135,.150),(.045,.118,.120)],5),.0045,None,n=7)
    MT['filmr']=((.075,.050,.036),.30,0,0,0)
    done(id,[wmesh(take(g_),'projector',wear=0,angle=40,weld=4e-6)],size=2048,shelf=1024,q=80,ao=.5,ao_dist=.12,back=.9,view=(-1.1,-1.35,.38),boost={'projplate':2.4,'film35':1.5,'lens':1.4},drop=True); peek(id,'close',(-.1,-.1,.64),2.4,(-1.2,-1.1,.25)); peek(id,'plate',(-.4,.2,.62),3.4,(-1.4,-.35,.25)); peek(id,'other',(0,0,.5),1.1,(1.3,-1.1,.4)); peek(id,'back',(0,0,.5),1.1,(-.8,1.5,.4)); peek(id,'top',(-.2,0,.86),2.4,(-1.3,-.9,.3))
ITEMS={'cinema-popcorn-machine':popper,'cinema-projector':projector}
if __name__=='__main__': run(ITEMS,os.environ.get('TAG','cine'))
