# castle aisle, round 2, first half: the crown, the high-backed chair, the supper table, the strongbox, the bucket, the yoke, the candle stand and the banner
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from c9_kit import *
def crown(id):
    c=C('crown',71); e=C('stones',72); G=SHINE; A,B=.0935,.1060; z0,z1=.004,.041; H=.0785; Pe=[0]; N=720
    pt=lambda a,add,z:Vector(((A+add)*math.cos(a),(B+add)*math.sin(a),z))
    for i in range(N): Pe.append(Pe[-1]+(pt((i+1)/N*math.tau,0,0)-pt(i/N*math.tau,0,0)).length)
    tot=Pe[-1]
    def ang(s):       # angle at a distance walked round the band, so all eight points are the same width
        s%=tot; lo,hi=0,N
        while hi-lo>1:
            m=(lo+hi)//2
            if Pe[m]<=s: lo=m
            else: hi=m
        return (lo+(s-Pe[lo])/(Pe[lo+1]-Pe[lo]))/N*math.tau
    s0=tot*.75; step=tot/8; flare=lambda z:.0068*max(0,(z-z1)/H)**1.3
    # the band, outside and in, a little rounded
    seg=48; prof=[(-.0030,z0+.004),(.0,z0+.004),(.0016,z0+.012),(.0021,(z0+z1)/2),(.0016,z1-.008),(.0,z1),(-.0030,z1),(-.0030,z0+.004)]; c.tex('gold',G)
    for (o0,h0),(o1,h1) in zip(prof,prof[1:]):
        for i in range(seg): a,b=i/seg*math.tau,(i+1)/seg*math.tau; c.poly([pt(a,o0,h0),pt(b,o0,h0),pt(b,o1,h1),pt(a,o1,h1)],smooth=True)
    for z,r in ((z0,.0040),(z1,.0027)): c.pipe([pt(i/seg*math.tau,.0002,z) for i in range(seg+1)],r,5,'gold',G,caps=False)
    nb=64
    for z,o in ((z0+.0076,.0008),(z1-.0062,.0012)):       # two rows of tiny beads beside the rims
        for i in range(nb):
            a=ang(tot*(i+.5)/nb); p=pt(a,o,z)
            with c.at(p.x,p.y,p.z,rz=math.degrees(math.atan2(math.sin(a)*A,math.cos(a)*B)),ry=90): dome(c,0,0,0,.0024,'gold',G,.95)
    W=step*.455; w=lambda t:W*(1-t)**1.42+.0021; ts=[0,.12,.28,.48,.72,1.0]
    for k in range(8):
        s=s0+k*step; a0=ang(s); rz=math.degrees(math.atan2(math.sin(a0)*A,math.cos(a0)*B)); big=k%2==0
        Q=lambda u,t,add:(lambda z:pt(ang(s+u*w(t)),add+flare(z)+(.0022*(1-abs(u))**1.2*(1-t*.5) if add>=0 else 0),z))(z1+t*H*(1 if big else .86)); us=[-1,-.5,0,.5,1]
        for add,sg in ((.0002,1),(-.0022,-1)):
            c.tex('gold',G if sg>0 else tuple(v*.9 for v in G)); U=us if sg>0 else [-1,0,1]
            for t0,t1 in zip(ts,ts[1:]):
                for u0,u1 in zip(U,U[1:]): q=[Q(u0,t0,add),Q(u1,t0,add),Q(u1,t1,add),Q(u0,t1,add)]; c.poly(q if sg>0 else q[::-1],smooth=True)
        E=[Q(-1,t,-.0008) for t in ts]+[Q(1,t,-.0008) for t in ts[::-1]]; c.pipe(E,.0018,4,'gold',G,caps=False)      # a wire runs up one side and down the other
        tip=Q(0,1,-.0008); c.ball(tip.x,tip.y,tip.z+.0040,.0066,seg=10,rings=7,mat='gold',col=G)
        def setting(zc,sw,sh,col,sd,add,lean=0,n=16):
            p=pt(a0,add+flare(zc),zc)
            with c.at(p.x,p.y,p.z,rz=rz,ry=90-lean):       # up is now outwards; x is down
                with c.at(rz=90):
                    c.rev([(sw/2*1.34,-.0022),(sw/2*1.27,.0014),(sw/2*1.08,.0024),(sw/2*.97,.0006)],0,0,0,n,None,'gold',col=G,squash=sh/sw)
                    M=c.stack[-1]; e.stack.append(<email>((0,0,.0008))); gem(e,sw*1.0,sh*1.0,sw*.40,col,8,sd); e.stack.pop()
                    for q in range(4 if n>12 else 0): a=(q+.5)/4*math.tau; X,Y=math.cos(a)*sw*.52,math.sin(a)*sh*.52; c.pipe([(X*1.18,Y*1.18,.0010),(X*.98,Y*.98,.0040),(X*.78,Y*.78,.0050)],[.0013,.0013,.0006],3,'gold',G,caps=False)
        ruby,saph=(.27,.002,.010),(.008,.030,.29); zc=(z0+z1)/2+.0006
        setting(zc,.0190,.0225,(ruby,saph)[k%2],k*7+1,.0018); setting(z1+H*.215,.0098,.0124,(saph,ruby)[k%2],k*5+2,.0022,lean=5,n=12)
        b0=ang(s+step/2); r2=math.degrees(math.atan2(math.sin(b0)*A,math.cos(b0)*B)); p=pt(b0,.0020,zc)
        with c.at(p.x,p.y,p.z,rz=r2,ry=90):       # between the stones: a small flower of gold beads
            dome(c,0,0,.0002,.0040,'gold',G,.9); [dome(c,math.cos(q/6*math.tau)*.0063,math.sin(q/6*math.tau)*.0063,.0002,.0028,'gold',G) for q in range(6)]
    out(id,[(c.done(),1),(e.done(),2.2)],size=1024,shelf=320,ao_dist=.010,ao=.7,uv_angle=80,view=(-.55,-1.4,.72))
def linen(c,x0,x1,z0,z1,y,n=5,dep=.014,face=-1,tint=1.0,ax='x'):
    """a linenfold panel: cloth folds cut in wood, their ends scalloped. ax x: stands across, looking to -y; ax y: stands along, looking to +/-x"""
    W,H=x1-x0,z1-z0; nu=n*6; vs=[0,.03,.12,.88,.97,1]; nv=len(vs)-1
    def prof(u): p=(u*n)%1; return .5-.5*math.cos(p*math.tau) if 0<u<1 else 0
    def fn(u,v): k=prof(u); e=min(v,1-v); s=.115-.085*k; dd=dep*(.15+.85*k)*(1 if e>=s else e/s); q=x0+W*u; return ((q,y+face*dd,z0+H*v) if ax=='x' else (y+face*dd,q,z0+H*v))
    def fv(i,j): return fn(i/nu,vs[j])
    for j in range(nv):
        for i in range(nu):
            q=[fv(i,j),fv(i+1,j),fv(i+1,j+1),fv(i,j+1)]; k=prof((i+.5)/nu); g=(.42+1.05*k)*tint*(.75 if j in(0,nv-1) else 1); c.tex('carved',(g,g,g)); uv=[(q_[0 if ax=='x' else 1]*.9,q_[2]*.9) for q_ in q]; m=Vector(q[0])+Vector(q[2]); m/=2; c.poly(q,uv=uv,toward=m+(Vector((0,face*9,0)) if ax=='x' else Vector((face*9,0,0))),smooth=True)
def chair(id):
    c=C('chair',73); D=dict(mat='dwood')
    with c.at(rz=180):       # drawn facing -y, then turned: the old file looks to +y
        X=.315; yf,yb=-.262,.292
        for sx in (1,-1):
            c.slab(sx*X,yb,0,.072,.072,1.045,'dwood',ch=.008); c.slab(sx*X,yf,0,.072,.072,.445,'dwood',ch=.008)
            c.rev([(.034,1.045),(.034,1.052),(.020,1.063),(.036,1.086),(.034,1.102),(.010,1.126),(.012,1.133),(0,1.141)],sx*X,yb,0,12,None,'dwood')
            c.rev([(.036,.445),(.036,.454),(.019,.468),(.019,.484),(.035,.543),(.036,.566),(.018,.622),(.034,.640),(.036,.664)],sx*X,yf,0,14,None,'dwood')
            # arms: a long shallow curve that rolls over in front
            pr=[(yb-.03,.662),(yf+.05,.654),(yf+.012,.640)]+[(yf-.030+math.cos(a)*.040,.666+math.sin(a)*.040) for a in [math.radians(q) for q in (-52,-85,-118,-150,-182,-214,-246,-274)]]+[(yf+.05,.704),(-.02,.700),(.14,.706),(yb-.03,.722)]
            c.m('dwood',(1.06,1.03,1),.04)
            with c.at(sx*X,0,0,rz=90): K.prism(c.B,pr,-.043,.043,b=.006,smooth=False)
            for s2 in (1,-1): c.tex('dwood',(.9,.9,.9)); c.pipe([(sx*X+s2*.0425,yf-.030+math.cos(a)*r,.666+math.sin(a)*r) for a,r in [(i/11*math.tau*1.4,.032-.0022*i) for i in range(12)]],.0040,3,'dwood',(1.25,1.2,1.15),flat=1); c.ball(sx*X+s2*.043,yf-.030,.666,.0095,seg=6,rings=4,mat='dwood',col=(1.3,1.25,1.2))
            # sides: rail, folded panel, rail; and three turned spindles under the arm
            c.slab(sx*X,.015,.385,.050,.49,.075,'dwood',ch=.006); c.slab(sx*X,.015,.055,.050,.49,.060,'dwood',ch=.006); linen(c,yf+.036,yb-.036,.112,.388,sx*(X+.004),5,.018,sx,ax='y'); c.slab(sx*(X-.006),.015,.112,.012,.49,.276,'dwood')
            for y in (-.115,.015,.145): c.rev([(.015,.458),(.015,.468),(.010,.480),(.019,.552),(.010,.640),(.015,.652),(.015,.664)],sx*X,y,0,8,None,'dwood')
        # front: carved rail, folded panel, foot rail
        c.slab(0,yf,.372,.56,.054,.088,'dwood',ch=.006); c.slab(0,yf,.055,.56,.054,.060,'dwood',ch=.006); c.slab(0,yf+.006,.112,.56,.012,.262,'dwood'); linen(c,-.278,.278,.114,.372,yf-.004,6,.018)
        for i in range(8):       # a row of little round arches along the seat rail
            x=(i-3.5)*.066; c.pipe([(x+math.cos(a)*.027,yf-.0275,.388+math.sin(a)*.040) for a in [q/6*math.pi for q in range(7)]],.0048,3,'carved',(1.5,1.42,1.35)); c.ball(x,yf-.026,.402,.0095,1,.55,1.4,6,4,'dwood',(1.15,1.1,1.05))
        c.planks(0,.012,.440,.60,.55,.022,3,'dwood','x',ch=.004)
        # back: frame, two folded panels, and the star of the Kingdom cut in a ring above them
        yp=yb-.004; c.slab(0,yb,.440,.56,.050,.070,'dwood',ch=.005); c.slab(0,yb,.690,.56,.050,.052,'dwood',ch=.005); c.slab(0,yb,.505,.045,.048,.190,'dwood',ch=.004)
        c.slab(0,yb+.004,.505,.56,.014,.51,'carved',ch=.001); [linen(c,x0,x1,.508,.690,yb-.006,3,.016) for x0,x1 in ((-.279,-.022),(.022,.279))]
        zc=.870; c.pipe([(math.cos(a)*.108,yb-.006,zc+math.sin(a)*.108) for a in [i/28*math.tau for i in range(29)]],.0100,5,'carved',(1.4,1.33,1.26),caps=False); None
        for i in range(8):       # eight rays, each with a sharp ridge
            a=math.pi/2+i/8*math.tau; L=.082 if i%2==0 else .062; o=(0,yb-.024,zc); t=(math.cos(a)*L,yb-.005,zc+math.sin(a)*L)
            for s2 in (1,-1): b=a+s2*math.pi/8; e=(math.cos(b)*.026,yb-.005,zc+math.sin(b)*.026); g=1.75 if s2>0 else .95; c.tex('carved',(g,g*.97,g*.93)); q=[o,t,e]; c.poly(q,uv=[(p[0],p[2]) for p in q],toward=(0,-9,zc))
        for sx in (1,-1):       # a leaf in each corner, and one long one each side
            for sz in (1,-1):
                for k,(da,l) in enumerate(((0,.082),(30,.062),(-30,.062))): p=Vector((sx*.262,yb-.004,zc+sz*.112)); a=math.atan2(-sz,-sx)+math.radians(da); d=Vector((math.cos(a),0,math.sin(a))); c.pipe([p,p+d*l*.45,p+d*l],[.004,.0135,.002],4,'carved',(1.45,1.38,1.3),flat=1)
            c.pipe([(sx*.262,yb-.004,zc-.06),(sx*.200,yb-.006,zc),(sx*.262,yb-.004,zc+.06)],[.003,.010,.003],4,'carved',(1.4,1.33,1.26))
        c.m('dwood',(1,1,1),.05); cr=[(-.281,1.000),(.281,1.000),(.281,1.040),(.215,1.046),(.150,1.062),(.085,1.078),(.040,1.100),(0,1.124),(-.040,1.100),(-.085,1.078),(-.150,1.062),(-.215,1.046),(-.281,1.040)]
        K.prism(c.B,cr,yb-.030,yb+.030,b=.006)
        for x,z,r in ((.245,1.046,.012),(.180,1.058,.013),(.115,1.075,.013),(.060,1.096,.012)): [c.ball(s2*x,yb,z,r,seg=7,rings=5,mat='dwood',col=(1.1,1.05,1.0)) for s2 in (1,-1)]
        c.ball(0,yb,1.124,.0165,seg=12,rings=8,mat='dwood',col=(1.1,1.05,1.0)); c.pipe([(x,yb-.031,1.018+.040*max(0,1-abs(x)/.12)) for x in [-.27,-.12,0,.12,.27]],.0045,3,'carved',(1.5,1.42,1.35))
    q=C('cush',74)
    with q.at(rz=180):
        VR=(.135,.006,.013); pillow(q,0,-.022,.500,.565,.515,.165,'plush',VR,n=13,seed=4,flat=.62,piping=None)
        def edge(a,b): e=1; k=1+.10*(a*a*b*b)-.05*(a*a*(1-b*b)+b*b*(1-a*a)); return (a*.2825*k,-.022+b*.2575*k,.500+.004*math.sin((a*3+b*5)+4))
        m=8; P=[edge(-1+2*i/m,-1) for i in range(m)]+[edge(1,-1+2*i/m) for i in range(m)]+[edge(1-2*i/m,1) for i in range(m)]+[edge(-1,1-2*i/m) for i in range(m)]; P.append(P[0]); n=len(P); L=[]
        for a,b in zip(P,P[1:]): L+=[Vector(a).lerp(Vector(b),t) for t in (0,.5)]
        L.append(Vector(P[0])); q.pipe(L,.0092,5,'gilt',GOLD,caps=False); q.pipe([p+Vector((math.cos(i*1.9)*.0052,math.sin(i*1.9)*.0052,math.sin(i*1.9)*.0062)) for i,p in enumerate(L)],.0056,3,'gilt',tuple(v*1.25 for v in GOLD),caps=False)
        for sx in (1,-1):
            for sy in (1,-1): x,y,z=edge(sx,sy); q.ball(x,y,z,.0145,seg=8,rings=5,mat='gilt',col=GOLD); tassel(q,x+sx*.004,y+sy*(.018 if sy<0 else .004),z-.006,.092,.0180)
        None
    out(id,[(c.done(),1),(q.done(),1.35)],size=1536,shelf=448,ao_dist=.10,ao=.7,view=(-1,1.4,.65))
def drape(c,l,d,h,D,mat='cloth',col=(.80,.76,.66),seed=1,flap=.30,dx=.095,band=None):
    """linen thrown over a table: straight on top, folds along the edges, and the four corners falling in a soft point the way real cloth has to"""
    X,Y=l/2,d/2; t=TILE[mat]; ns=lambda s:NZ.noise(Vector((s*3.1+seed,seed*.7,0)))
    def side(s,q): k=min(1,q/.20)**1.2; return .004+.030*q/D*.6+(.0135*math.sin(s*14+seed+2.2*ns(s))+.006*math.sin(s*31+seed*2+ns(s*2)))*k
    def down(q): r=.014; return (r*math.sin(min(q/r,1.57)),(r*(1-math.cos(min(q/r,1.57)))+max(0,q-r*1.57)))
    def pt(kind,a,q):       # kind 'e': along an edge (k, 0..1) ; 'c': round a corner (k, angle)
        k,s=a
        if kind=='e':
            p,g=((-X,-Y),(X,-Y)) if k==0 else ((X,-Y),(X,Y)) if k==1 else ((X,Y),(-X,Y)) if k==2 else ((-X,Y),(-X,-Y)); N=((0,-1),(1,0),(0,1),(-1,0))[k]; x,y=p[0]+(g[0]-p[0])*s,p[1]+(g[1]-p[1])*s
            if q<=0: return Vector((x+N[0]*q,y+N[1]*q,h)),(x+N[0]*q,y+N[1]*q)
            o,z=down(q); f=side(x*1.0+y*1.3+k,q); return Vector((x+N[0]*(o+f),y+N[1]*(o+f),h-z)),(x+N[0]*q,y+N[1]*q)
        cx,cy=((X,-Y),(X,Y),(-X,Y),(-X,-Y))[k]; N0,N1=((0,-1),(1,0),(0,1),(-1,0))[k],((0,-1),(1,0),(0,1),(-1,0))[(k+1)%4]
        if q<=0: return Vector((cx+(N0[0]+N1[0])*q,cy+(N0[1]+N1[1])*q,h)),(cx+(N0[0]+N1[0])*q,cy+(N0[1]+N1[1])*q)
        ph=s*math.pi/2; m=min(ph,math.pi/2-ph); rho=q/math.cos(m); ou=rho*math.sin(m)*1.414*flap; o,z=down(q); z=z+math.sqrt(max(rho*rho-ou*ou,0))-q; f0=side(cx*1.0+cy*1.3+k,q); f1=side(cx*1.0+cy*1.3+(k+1)%4,q); w=s
        dg=Vector((N0[0]+N1[0],N0[1]+N1[1],0))/1.4142; tg=Vector((N0[0]-N1[0],N0[1]-N1[1],0))/1.4142; b=.026*math.sin(4*ph)*min(1,q/.18); p=Vector((cx,cy,h-z))+Vector((*N0,0))*(o+f0)*math.cos(ph)+Vector((*N1,0))*(o+f1)*math.sin(ph)+dg*ou+tg*b
        return p,(cx+(N0[0]*math.cos(ph)+N1[0]*math.sin(ph))*rho,cy+(N0[1]*math.cos(ph)+N1[1]*math.sin(ph))*rho)
    ring=[]
    for k in range(4):
        L=(l,d,l,d)[k]; n=max(6,round(L/dx)); ring+=[('e',(k,i/n)) for i in range(n)]+[('c',(k,i/7)) for i in range(7)]
    qs=[-.045,0,.012,.050,.110,.170,D-.075,D-.055,D-.006,D]; n=len(ring); G=[[pt(kd,a,q) for kd,a in ring] for q in qs]
    for j in range(len(qs)-1):
        for i in range(n):
            e=(i+1)%n; q=[G[j][i],G[j][e],G[j+1][e],G[j+1][i]]; b=(q[0][0]-q[1][0]).length<1e-6; q=q[1:] if b else q
            c.tex(mat,band if band and j==6 else tuple(v*.90 for v in col) if j==8 else col); c.poly([p for p,_ in q][::-1],uv=[(u/t,v/t) for _,(u,v) in q][::-1],smooth=True)
    top=[g for i,g in enumerate(G[0]) if (g[0]-G[0][i-1][0]).length>1e-6]; c.tex(mat,col); c.poly([p for p,_ in top],uv=[(u/t,v/t) for _,(u,v) in top],toward=(0,0,99),smooth=True)
def spoon(c,x,y,z,rz=0,l=.17,col=(1.2,1.05,.9)):
    with c.at(x,y,z,rz=rz): c.pipe([(0,0,.004),(l*.45,0,.010),(l*.80,0,.007),(l,0,.006)],[.0052,.0040,.0036,.0050],5,'oak',col); c.ball(-.022,0,.006,.021,1.35,.95,.42,10,4,'oak',col); c.ball(-.022,0,.0105,.017,1.35,.95,.30,10,4,'oak',tuple(v*.6 for v in col))
def supper(id):
    t=C('boards',75); f=C('food',76); l,d,h=2.27,.755,.768
    t.slab(0,0,h-.050,l-.02,d-.02,.045,'oak',ch=.004,skip='t')
    for sx in (1,-1):
        x=sx*.90; t.slab(x,0,h-.110,.085,d-.10,.062,'timber',ch=.006); t.slab(x,0,.215,.050,d-.24,.065,'timber',ch=.005)
        for sy in (1,-1): t.board((x,sy*(d/2-.012),0),(x,sy*(d/2-.165),h-.10),.075,.062,'timber',(1,0,0),ch=.007,taper=.92)
    t.board((-.94,0,.248),(.94,0,.248),.040,.080,'timber',ch=.005)
    drape(t,l,d,h,.300,seed=3,band=(.115,.17,.33)); z=h+.0015
    with f.at(-.045,-.015,z): f.head(.205,.022,4,up=1,seg=28); f.tex('oak',(.9,.9,.9)); f.lathe([(.198,0),(.205,.004),(.205,.022)],seg=28)
    loaves=[loaf_obj(-.135,.030,z+.022,.100,1.0,1,.4,.028),loaf_obj(.052,.046,z+.022,.094,1.05,2,1.3,.028),loaf_obj(-.040,-.118,z+.022,.090,1.0,3,2.2,.028)]
    with f.at(.365,.035,z): f.head(.185,.018,3,up=1,seg=28); f.tex('oak',(.86,.84,.82)); f.lathe([(.180,0),(.185,.004),(.185,.018)],seg=28)
    cheese(f,.365,.040,z+.018,.150,.092,rz=-105); wedge(f,.330,-.118,z+.0185,.125,.088,rz=-38,a=.62)
    with f.at(.52,-.215,z+.004,rz=14):       # the knife that cut it
        f.tex('steel',(.42,.42,.43)); P=[(0,-.010),(.15,-.010),(.168,.002),(.17,.008),(0,.010)]; f.poly([(x,y,.004) for x,y in P],toward=(0,0,9)); f.pipe([(-.105,0,.006),(-.05,0,.007),(.004,0,.006)],[.0095,.0085,.0075],8,'horn',(.22,.13,.07))
    for x,y,rz,s in ((-.800,-.110,35,2),(.860,-.125,140,5)):
        f.rev([(.050,0),(.060,.006),(.100,.048),(.114,.053),(.114,.058),(.099,.054),(.080,.030)],x,y,z,24,None,'pewter',col=(.42,.41,.40)); R=random.Random(s); f.rev([(.0965,.0465),(.060,.0495),(0,.0500)],x,y,z,24,None,'bread',col=(.33,.235,.075))
        for i in range(11): a=i*2.4+s; q=.076*math.sqrt((i+.5)/11); g=R.choice([(.20,.34,.07),(.60,.24,.04),(.66,.54,.30),(.24,.38,.08)]); f.ball(x+math.cos(a)*q,y+math.sin(a)*q,z+.0480,.0088*R.uniform(.8,1.35),1,1,.6,6,4,'plain',g)
    spoon(f,-.655,-.205,z,-62); spoon(f,.700,-.225,z,-118)
    for x,y in ((-.345,-.165),(.135,.205),(.655,-.055),(-.560,.225)):
        goblet(f,x,y,z)
    jug(f,-.600,.045,z,1.0,21,rz=150,seed=3); jug(f,.640,.150,z,1.0,21,rz=25,seed=6)
    for x,s in ((-.975,1),(.990,4)): stick(f,x,.150,z,.190,True,s)
    F_=f.done(); out(id,[(t.done(),1),(F_,2.4),(loaves,2.5)],size=2048,shelf=544,ao_dist=.13,ao=.7,view=(-.7,-1.4,.95))
def strongbox(id):
    c=C('strong',77); w,d,h,lid=1.70,.775,.615,.072; W=.052
    c.planks(0,-d/2+.018,.055,w,.036,h-.055,3,'dwood','x',ch=.005); c.planks(0,d/2-.018,.055,w,.036,h-.055,3,'dwood','x',ch=.005); c.slab(0,0,.045,w-.07,d-.07,.02,'dwood',skip='t')
    for sx in (1,-1): c.planks(sx*(w/2-.018),0,.055,.036,d-.074,h-.055,3,'dwood','y',ch=.005); [c.slab(sx*(w/2-.075),sy*(d/2-.055),0,.15,.10,.06,'dwood',tint=(.75,.75,.75),ch=.008) for sy in (1,-1)]
    c.planks(0,0,h+.004,w+.030,d+.030,lid-.016,4,'dwood','x',ch=.008,gap=.002)
    big=lambda p,n,r=.0125: c.ball(*p,r,seg=7,rings=4,mat='iron',col=(1.7,1.65,1.6))
    def band(a,b,up,n,wd=W): c.strap(a,b,wd,up,th=.006,nails=0); a,b,u=Vector(a),Vector(b),Vector(up); [c.nail(a.lerp(b,(i+.5)/n)+u*.006,u,.0115,(1.75,1.7,1.65)) for i in range(n)]
    y0=-d/2; y1=d/2; ly=d/2+.015; top=h+lid-.012
    for x in (-.80,-.40,.40,.80):       # the bands: over the lid, down the front and the back
        band((x,-ly,top),(x,ly,top),(0,0,1),5); band((x,-ly,top+.004),(x,-ly,h+.006),(0,-1,0),1); band((x,y0,h-.004),(x,y0,.058),(0,-1,0),4); band((x,y1,h-.004),(x,y1,.058),(0,1,0),2); c.tex('iron'); c.cyl((x-W/2,y1+.017,h),(x+W/2,y1+.017,h),.012,seg=8)
    for sy,y in ((-1,y0),(1,y1)): band((-w/2,y,.085),(w/2,y,.085),(0,sy,0),9 if sy<0 else 4,.044)
    for sx in (1,-1):       # the ends: corner irons, a cross band, a plate and a heavy drop handle
        x=sx*w/2; [band((x,sy*(d/2-.026),h-.004),(x,sy*(d/2-.026),.058),(sx,0,0),4) for sy in (1,-1)]; band((x,-d/2,.085),(x,d/2,.085),(sx,0,0),5,.044); c.board((x+sx*.004,-.115,.395),(x+sx*.004,.115,.395),.085,.007,'iron',(sx,0,0),ch=.002); [c.nail((x+sx*.007,y,z),(sx,0,0),.009,(1.7,1.65,1.6)) for y in (-.098,.098) for z in (.368,.422)]
        for y in (-.070,.070): c.pipe([(x+sx*.006,y-.016,.40),(x+sx*.022,y,.40),(x+sx*.006,y+.016,.40)],.0062,5,'iron')
        c.pipe(curve([(x+sx*.014,-.070,.402),(x+sx*.020,-.078,.372),(x+sx*.026,-.060,.325),(x+sx*.029,0,.312),(x+sx*.026,.060,.325),(x+sx*.020,.078,.372),(x+sx*.014,.070,.402)],2),[.0062,.0068,.0074,.0082,.009,.0102,.0112,.0102,.009,.0082,.0074,.0068,.0062],6,'iron',(1.25,1.2,1.15))
    # the big lock in the middle, its plate cut like a shield; a hasp comes down over it, and two padlocks beside it
    y=y0-.0005; pl=[(-.085,h-.022),(.085,h-.022),(.092,h-.10),(.070,h-.175),(.030,h-.205),(0,h-.232),(-.030,h-.205),(-.070,h-.175),(-.092,h-.10)]; c.tex('iron',(1.12,1.08,1.04)); K.prism(c,pl,y-.007,y+.002,b=.0025); [c.nail((q*.80,y-.007,(z-h+.11)*.80+h-.11),(0,-1,0),.007,(1.9,1.8,1.7)) for q,z in pl if abs(q)>.04]
    c.board((0,-ly-.004,top+.006),(0,-ly-.004,h-.085),.050,.008,'iron',(0,-1,0),ch=.003,tint=(1.25,1.2,1.15)); c.pipe([(0,-ly-.010,h-.050),(0,-ly-.026,h-.058),(0,-ly-.010,h-.072)],.0055,5,'iron')
    c.tex('soot',(.01,.008,.007)); c.cyl((0,y-.0066,h-.128),(0,y-.0082,h-.128),.0105,seg=12); c.board((0,y-.0076,h-.166),(0,y-.0076,h-.128),.0085,.0014,'soot',(0,-1,0),tint=(.01,.008,.007),ch=.0001); c.pipe([(math.cos(a)*.0155,y-.0075,h-.128+math.sin(a)*.0155) for a in [q/12*math.tau for q in range(13)]],.0024,4,'iron',(1.6,1.5,1.4),caps=False)
    for sx in (1,-1):
        x=sx*.60; c.board((x,-ly-.003,top+.004),(x,-ly-.003,h-.075),.040,.006,'iron',(0,-1,0),ch=.002); c.board((x,y-.004,h-.02),(x,y-.004,h-.115),.060,.006,'iron',(0,-1,0),ch=.002); c.pipe([(x-.012,y-.006,h-.055),(x,-ly-.016,h-.055),(x+.012,y-.006,h-.055)],.0055,5,'iron')
        c.pipe([(x-.021,-ly-.017,h-.105)]+[(x+math.cos(a)*.021,-ly-.017,h-.075+math.sin(a)*.024) for a in [math.pi*(1-q/6) for q in range(7)]]+[(x+.021,-ly-.017,h-.105)],.0055,6,'iron',(1.5,1.45,1.4)); c.m('iron',(1.35,1.3,1.22)); K.prism(c.B,[(x-.034,h-.100),(x+.034,h-.100),(x+.037,h-.130),(x+.022,h-.162),(x,h-.172),(x-.022,h-.162),(x-.037,h-.130)],-ly-.030,-ly-.006,b=.004); c.tex('soot',(.01,.008,.007)); c.cyl((x,-ly-.0296,h-.130),(x,-ly-.0308,h-.130),.0055,seg=8)
    out(id,[(c.done(),1)],size=1536,shelf=448,ao_dist=.12,ao=.7,view=(-.9,-1.4,.8))
def bucket(id):
    kk.PIC['oak']=(*kk.PIC['oak'][:3],(.60,.455,.33),*kk.PIC['oak'][4:])      # well-used oak: the mall's light bleaches it otherwise
    c=C('bucket',78); r,h=.156,.300; pr=[(r*.83,0),(r*.92,h*.5),(r,h)]; c.staves(pr,14,'oak',inside=.015,tint=(1.02,1.0,.96)); c.head(r*.83-.016,.030,3,up=1,seg=28); c.head(r*.83-.016,.010,3,up=-1,seg=28); f=lambda z:r*(.83+.17*z/h)
    for z,w in ((.055,.028),(h-.052,.028)): c.hoop(f(z-w/2)+.0008,f(z+w/2)+.0008,z,w,th=.0032,seg=28,rivet=-1.1)
    for sx in (1,-1):       # two long staves stand up as ears, and the rope goes through them
        x=sx*(r-.0075); c.board((x-sx*.004,0,h-.02),(x+sx*.003,0,h+.045),.062,.016,'oak',(sx,0,0),tint=(1.08,1.04,.98),ch=.004); c.tex('soot',(.03,.02,.015)); c.cyl((x-.0095,0,h+.020),(x+.0095,0,h+.020),.0105,seg=10); c.ball(x+sx*.0075,0,h+.018,.0150,.55,1,1,seg=8,rings=6,mat='rope',col=(.52,.38,.20),lump=.25,seed=sx)
    P=[(math.cos(t)*(r-.028)+math.cos(t)*.030*max(0,1-math.sin(t)*1.9),0,h+.020+math.sin(t)*.108) for t in [i/16*math.pi for i in range(17)]]
    for k in range(3): c.pipe([Vector(p)+Vector((math.cos(i*.95+k*2.094)*.0042,math.sin(i*.95+k*2.094)*.0050,0)) for i,p in enumerate(P)],.0050,4,'rope',(.60,.45,.25),caps=False)
    out(id,[(c.done(),1)],size=768,shelf=320,ao_dist=.10,ao=.65,view=(-.9,-1.4,.9))
def yoke(id):
    kk.PIC['timber']=(*kk.PIC['timber'][:3],(.98,.70,.48),*kk.PIC['timber'][4:])
    c=C('yoke',79); L=.662
    with c.at(rz=90):       # drawn along x, then turned to lie along y like the old file
        def mid(x): a=abs(x); n=math.exp(-((a-.37)/.115)**2); return .262+.030*n-.030*max(0,(a-.52)/.14)**1.6, .050+.004*math.cos(x*5)-.010*n-.016*max(0,(a-.55)/.11)**2, .063-.007*n-.018*max(0,(a-.55)/.11)**2      # height of the middle, half its height, half its thickness
        def top(u,v):
            x=(v*2-1)*L; z,hh,ht=mid(x); a=u*math.tau; e=.62; cs,sn=math.cos(a),math.sin(a); k=1+.03*NZ.noise(Vector((x*7,cs*2,sn*2))); return (x,ht*k*math.copysign(abs(cs)**e,cs),z+hh*k*math.copysign(abs(sn)**e,sn))
        c.grid(top,16,30,'timber',lambda u,v:(lambda n:(1.12+.30*n,1.08+.26*n,1.02+.2*n))(math.exp(-((abs(v*2-1)*L-.37)/.09)**2)*(1 if .5<u<1 else 0)),size=(.42,2*L))      # polished pale where the necks rub
        for sx in (1,-1): x=sx*L; z,hh,ht=mid(x); R0=[top(i/16,1 if sx>0 else 0) for i in range(16)]; c.tex('timber',(.75,.66,.58)); c.poly([Vector(p)+Vector((sx*.004,0,0)) for p in R0],uv=[(p[1],p[2]) for p in R0],toward=(sx*9,0,z))
        for sx in (1,-1):       # the bows: one steamed rod each, bent under the neck and pinned above the beam
            X=sx*.37; w=.112; P=curve([(X-w,0,.338),(X-w,0,.22),(X-w*.99,0,.120),(X-w*.74,0,.046),(X-w*.38,0,.017),(X,0,.012),(X+w*.38,0,.017),(X+w*.74,0,.046),(X+w*.99,0,.120),(X+w,0,.22),(X+w,0,.338)],2); c.pipe(P,.0125,8,'oak',(1.12,1.02,.90))
            for s2 in (1,-1): x=X+s2*w; z,hh,_=mid(x); c.pipe([(x,-.030,z+hh+.016),(x,.030,z+hh+.016)],.0048,5,'iron'); c.rev([(.021,z+hh-.004),(.020,z+hh+.003),(.0125,z+hh+.004)],x,0,0,10,None,'iron')
        # iron in the middle: two bands, a staple and the ring the chain hooks on
        z,hh,ht=mid(0)
        for x in (-.050,.050): S=[Vector((x+((-1)**0)*0,ht*1.05*math.copysign(abs(math.cos(a))**.62,math.cos(a)),z+hh*1.06*math.copysign(abs(math.sin(a))**.62,math.sin(a)))) for a in [i/16*math.tau for i in range(17)]]; c.tex('iron'); [c.poly([p+Vector((-.014,0,0)),p+Vector((.014,0,0)),q+Vector((.014,0,0)),q+Vector((-.014,0,0))],away=(x,0,z),smooth=True) for p,q in zip(S,S[1:])]; [c.nail((x,sy*ht*1.05,z),(0,sy,0),.006) for sy in (1,-1)]
        c.pipe([(-.020,0,z-hh+.004),(-.018,0,z-hh-.018),(0,0,z-hh-.030),(.018,0,z-hh-.018),(.020,0,z-hh+.004)],.0062,6,'iron'); zr=z-hh-.030-.036; c.pipe([(0+.0*a,math.cos(a)*.046,zr+math.sin(a)*.046) for a in [i/20*math.tau for i in range(21)]],.0070,6,'iron',(1.3,1.25,1.2),caps=False)
    out(id,[(c.done(),1)],size=1024,shelf=384,ao_dist=.10,ao=.6,view=(-1.6,-.4,.6))
def stand(id):
    c=C('stand',80); T=1.84
    for k in range(4):       # four feet drawn out of the bar and curled
        a=k*math.pi/2; u=lambda r,z:(math.cos(a)*r,math.sin(a)*r,z); P=curve([u(.012,.205),u(.050,.190),u(.092,.130),u(.120,.055),u(.146,.012),u(.166,.020),u(.166,.046),u(.148,.050),u(.146,.036)],3); n=len(P); c.pipe(P,[.0125*(1-.52*(i/(n-1))**2.2) for i in range(n)],6,'iron')
    ring=lambda z,r,q=.012: c.rev([(r*.62,z-q),(r,z-q*.45),(r,z+q*.45),(r*.62,z+q)],0,0,0,16,None,'iron',col=(1.15,1.1,1.06))
    c.pipe([(0,0,z) for z in (.165,.215,.30)],[.017,.0155,.0145],10,'iron',caps=False); ring(.205,.030,.014)
    def twist(z0,z1,turns,r=.0165):       # a square bar twisted while it was hot
        n=int(turns*9); c.tex('iron',(1.05,1.02,1)); q=[[(math.cos(j*math.pi/2+i/n*turns*math.tau)*r,math.sin(j*math.pi/2+i/n*turns*math.tau)*r,z0+(z1-z0)*i/n) for j in range(4)] for i in range(n+1)]
        for A,B in zip(q,q[1:]): [c.poly([A[j],A[(j+1)%4],B[(j+1)%4],B[j]],uv=[(j*.03,A[j][2]),(j*.03+.03,A[j][2]),(j*.03+.03,B[j][2]),(j*.03,B[j][2])],smooth=True) for j in range(4)]
    twist(.32,.78,2.6); ring(.315,.024); ring(.785,.024); c.rev([(.016,.785),(.016,.835),(.034,.865),(.040,.890),(.034,.915),(.016,.945),(.016,.99)],0,0,0,16,None,'iron',col=(1.15,1.1,1.06)); twist(.995,1.395,2.3); ring(.990,.024); ring(1.40,.024); c.pipe([(0,0,1.40),(0,0,1.46),(0,0,1.535)],[.0145,.0125,.013],10,'iron',caps=False)
    cr=lambda a,t:(1+(.045*math.cos(a*10) if .30<t<.72 else 0),(.007*math.cos(a*10) if .30<t<.72 else 0)); c.rev([(.014,1.505),(.030,1.522),(.058,1.533),(.084,1.549),(.090,1.557),(.084,1.556),(.056,1.542),(.030,1.538)],0,0,0,40,cr,'iron',col=(1.1,1.06,1.02)); c.rev([(.030,1.538),(.034,1.575),(.0335,1.580),(.028,1.578)],0,0,0,18,None,'iron',col=(1.2,1.15,1.1))
    # the candle, with no flame of its own: the mall lights this one
    Z=1.560; r=.0265; H=T-.016-Z; c.rev([(r,0),(r,.03),(r*.985,H*.55),(r*.97,H-.030),(r*.95,H-.006),(r*.84,H),(r*.62,H-.006),(0,H-.009)],0,0,Z,22,lambda a,t:1+.02*math.sin(a*3)+.012*math.sin(a*5+2),'wax',col=(.88,.79,.58))
    for a,l,q in ((.5,.105,1),(2.3,.060,.85),(3.9,.150,1.1),(5.4,.045,.8)): X,Y=math.cos(a)*r*.98,math.sin(a)*r*.98; c.pipe([(X,Y,Z+H-l-.004),(X,Y,Z+H-l+.004),(X,Y,Z+H-l*.55),(X,Y,Z+H-.006)],[.0016*q,.0052*q,.0032*q,.0030*q],6,'wax',(.92,.83,.63))
    c.pipe([(0,0,Z+H-.010),(.0008,0,Z+H+.004),(0,0,T)],[.0020,.0018,.0012],5,'soot',(.03,.022,.018))
    out(id,[(c.done(),1)],size=1024,shelf=320,ao_dist=.10,ao=.55,view=(-.9,-1.5,.4))
def banner(id):
    c=C('ban',81); W,H=1.10,2.475; low=lambda u:.27*(1-abs(2*u-1)); nu,nv=20,18
    def f(u,v,off=0):       # hangs in soft folds that open towards the tails
        z=low(u)+(H-low(u))*v; k=(1-v)**.8; g=.0135*math.sin(u*12.2+v*1.7)+.0065*math.sin(u*23+1.3-v*2); y=g*(.35+.75*k)+off; dr=.010*math.sin(u*5*math.pi)**2*(1 if v>.999 else 0); return Vector(((u-.5)*W*(1-.012*k),y,z-dr))
    c.tex('arms',(1,1,1))
    for j in range(nv):
        for i in range(nu): q=[(i/nu,j/nv),((i+1)/nu,j/nv),((i+1)/nu,(j+1)/nv),(i/nu,(j+1)/nv)]; c.tex('arms',(1,1,1)); c.poly([f(*a) for a in q],uv=[(a[0],f(*a).z/H) for a in q],smooth=True)
    for i in range(nu//2):       # a plain lining behind
        for j in range(nv//2): q=[(i/(nu//2),j/(nv//2)),((i+1)/(nu//2),j/(nv//2)),((i+1)/(nu//2),(j+1)/(nv//2)),(i/(nu//2),(j+1)/(nv//2))]; c.tex('cloth',(.30,.07,.07)); c.poly([f(*a,off=.006) for a in q][::-1],uv=[(a[0]*W,a[1]*H) for a in q][::-1],smooth=True)
    E=[f(i/(nu*2),0) for i in range(nu*2+1)]; c.pipe([p+Vector((0,-.001,.004)) for p in E],.0075,5,'gilt',GOLD)
    n=66      # gold fringe along both tails
    for i in range(n): u=(i+.5)/n; p=f(u,0)+Vector((0,-.001,0)); l=.034+.004*math.sin(i*2.3); c.tex('gilt',tuple(v*(.85+.3*((i*7)%3)/2) for v in GOLD)); w=W/n*.44; c.poly([p+Vector((-w,0,0)),p+Vector((-w*.7,.001,-l)),p+Vector((w*.7,.001,-l)),p+Vector((w,0,0))],toward=p+Vector((0,-9,0)),smooth=True)
    zr=H+.040
    for k in range(6):       # cloth loops over the rod
        x=-W/2+.045+(W-.09)*k/5; g=lambda u,v:(x+(u-.5)*.070,-math.cos(v*math.pi*1.0)*.024+(-.0)+ (0),zr+math.sin(v*math.pi)*.024) ; c.grid(lambda u,v:(x+(u-.5)*.070,(-.0235+.0),H-.030+v*(zr-H+.030)),1,1,'cloth',(.62,.44,.12),size=(.07,.07)); c.grid(g,2,8,'cloth',(.62,.44,.12),size=(.07,.08)); c.grid(lambda u,v:(x+(u-.5)*.070,.0235,H-.030+v*(zr-H+.030)),1,1,'cloth',(.55,.38,.10),size=(.07,.07),flip=True)
    c.pipe([(-.655,0,zr),(0,0,zr),(.655,0,zr)],.0175,10,'iron',caps=False)
    for sx in (1,-1):
        with c.at(sx*.640,0,zr,ry=sx*90): c.rev([(.0175,0),(.026,.003),(.026,.009),(.014,.014),(.024,.028),(.030,.036),(.024,.044),(.010,.050),(.006,.054),(0,.056)],0,0,0,12,None,'gilt',col=GOLD)
    out(id,[(c.done(),1)],size=1536,shelf=512,ao_dist=.08,ao=.5,view=(-.4,-1.6,.2))
if __name__=='__main__': run({'kingdom-crown':crown,'kingdom-chair':chair,'kingdom-supper-table':supper,'kingdom-treasury-chest':strongbox,'kingdom-bucket':bucket,'kingdom-ox-yoke':yoke,'kingdom-candlestand':stand,'kingdom-banner':banner})
