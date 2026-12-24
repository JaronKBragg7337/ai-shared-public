# The Defender, courthouse: joinery and furniture everybody shares. Walls are drawn facing -y: x runs right as you look at them, +y goes into the wall.
import json,os; from kit import *; HERE=os.path.dirname(os.path.abspath(__file__)); SG=json.load(open(HERE+'/../out/signs.json')); k=Kit(); R=k.rnd; LAMP=[]
IV=(.84,.795,.69); BUFF=(.745,.675,.535); CEIL=(.86,.83,.75); GREEN=(.055,.125,.090); OX=(.215,.050,.036); BLACK=(.022,.021,.02); PAPER=(.84,.82,.76); STEEL=(.60,.60,.60); CUTC=(.17,.148,.125); BRONZE=(.16,.105,.06)
H=6.2; CUT=1.5
plas=lambda c=BUFF,r=.82:k.vc(c,r)
def lamp(x,y,z,w,r=.09): p=k.S[-1]@V((x,y,z)); LAMP.append((*p,w,r))
def sign(n,w,h,x=0,z=0,y=0,r=.55,fx=False):
    a,b,c,d=SG[n]; u0,u1,v0,v1=a/2048,(a+c)/2048,1-(b+d)/1024,1-b/1024; k.m='sign'; k.c=(1,1,1,fin(r)); k.face([(x-w/2,y,z-h/2),(x+w/2,y,z-h/2),(x+w/2,y,z+h/2),(x-w/2,y,z+h/2)],uv=[(u0,v0),(u1,v0),(u1,v1),(u0,v1)],out=(0,-1,0))
def lay(n,x,y,z,w,h,rot=0,t=.004,c=PAPER):
    """a sheet or a pad lying flat"""
    with k.at(x,y,z,rot):
        with k.blob(1.3): k.vc(c,.8); k.box(0,0,0,w,h,t,0,skip='-z,+z')
        with k.at(0,0,t+.0004,0,0,-90): sign(n,w,h)
def rect(x0,x1,z0,z1,y=0,out=-1,**a): k.face([(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)],out=(0,out,0),**a)
def top(x0,x1,y0,y1,z,up=1): k.face([(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],out=(0,0,up))
def cells(xs,ys,f,z=0,up=1):
    xs=sorted(set(round(v,4) for v in xs)); ys=sorted(set(round(v,4) for v in ys))
    for a,b in zip(xs,xs[1:]):
        for c,d in zip(ys,ys[1:]):
            if f((a+b)/2,(c+d)/2): top(a,b,c,d,z,up)
def panels(x0,x1,zs,cols=None,y=0,st=.095,rl=.10,kk=1.,r=.34,deep=.016,xs=None):
    """framed oak panels with a raised middle. zs = the heights of the rails"""
    n=cols or max(1,round((x1-x0)/.72)); xs=xs or [x0+(x1-x0)*i/n for i in range(n+1)]; n=len(xs)-1; zs=list(zs)
    with k.flat():
        for j,z in enumerate(zs):
            a=z if j==0 else z-rl/2; b=z+rl*1.15 if j==0 else (z if j==len(zs)-1 else z+rl/2); a=z-rl if j==len(zs)-1 else a; k.oak('x',kk,r); rect(x0,x1,a,b,y)
        for i,x in enumerate(xs):
            a=x if i==0 else x-st/2; b=x+st if i==0 else (x if i==n else x+st/2); a=x-st if i==n else a
            for j in range(len(zs)-1): c=zs[j]+(rl*1.15 if j==0 else rl/2); d=zs[j+1]-(rl if j==len(zs)-2 else rl/2); k.oak('z',kk,r); rect(a,b,c,d,y)
        for i in range(n):
            for j in range(len(zs)-1):
                a=xs[i]+(st if i==0 else st/2); b=xs[i+1]-(st if i==n-1 else st/2); c=zs[j]+(rl*1.15 if j==0 else rl/2); d=zs[j+1]-(rl if j==len(zs)-2 else rl/2)
                if b-a<.05 or d-c<.05: continue
                g=min(1.,(min(b-a,d-c))/.26); L=[(0,0),(.006*g,deep*.35),(.016*g,deep),(.036*g,deep),(.080*g,deep*.12)]; rg=lambda q:[(a+q,c+q),(b-q,c+q),(b-q,d-q),(a+q,d-q)]; k.oak('z',kk*1.03,r)
                for (p,e),(q,f) in zip(L,L[1:]):
                    A,B=rg(p),rg(q)
                    for m in range(4):
                        o=(m+1)%4; nn=V(((0,1),(-1,0),(0,-1),(1,0))[m]+(0,)); nn=V((nn.x*(f-e),-(q-p),nn.y*(f-e))); k.face([(A[m][0],y+e,A[m][1]),(A[o][0],y+e,A[o][1]),(B[o][0],y+f,B[o][1]),(B[m][0],y+f,B[m][1])],out=nn,k=k.shade(nn,(0,-1,0),1.0)*(1 if abs(f-e)>1e-5 else .90))
                z_=rg(L[-1][0]); k.face([(p[0],y+L[-1][1],p[1]) for p in z_],out=(0,-1,0))
BASE=[(.050,0),(.050,.145),(.042,.165),(.030,.178),(.022,.195),(.022,.21)]
CAP=[(.020,1.372),(.032,1.380),(.040,1.405),(.044,1.425),(.070,1.452),(.082,1.462),(.082,1.488),(.074,1.5),(0,1.5)]
def shades(p): return [k.shade((0,-(b[1]-a[1]),-(b[0]-a[0])),(0,-1,0),.55) for a,b in zip(p,p[1:])]
def run(prof,x0,x1,y=0,z=0,closed=False,ends=False,**a):
    """a moulding along the wall, with little returns into the wall at the ends if asked"""
    p=[(q[0],q[1]+z) for q in prof]; path=[(x1,y,0),(x0,y,0)]
    if ends: e=.0; path=[(x1,y+max(q[0] for q in prof),0)]+path+[(x0,y+max(q[0] for q in prof),0)]
    k.sweep(p,path,k=shades(prof),**a)
def wainscot(x0,x1,zt=1.5,cols=None):
    k.oak('x',.92); run(BASE,x0,x1); panels(x0,x1,[.20,1.385],cols,y=-.021); k.oak('x',.97); run(CAP,x0,x1)
CASE=[(.150,0),(.150,.052),(.128,.052),(.116,.036),(.055,.030),(.044,.040),(.018,.040),(.010,.026),(0,.024),(0,-.02)]
def casing(x0,x1,z1,z0=0,prof=CASE,arch=False,d=0,mat=None):
    """trim round an opening"""
    (mat or (lambda:k.oak('z',.98)))(); pr=[(a if a else -.0025,b) for a,b in prof]
    if arch: r=(x1-x0)/2; c=(x0+x1)/2; P=[(x0,d,z0)]+[(c-r*math.cos(a/16*math.pi),d,z1+r*math.sin(a/16*math.pi)) for a in range(17)]+[(x1,d,z0)]
    else: P=[(x0,d,z0),(x0,d,z1),(x1,d,z1),(x1,d,z0)]
    k.sweep(pr,P,n=(0,-1,0))
def holewall(x0,x1,z0,z1,holes=(),y=0,step=None):
    """flat wall with square openings (a,b,c,d) or arched ones (a,b,c,spring,'arch')"""
    xs=sorted({x0,x1,*[v for q in holes for v in q[:2] if x0<v<x1]}); 
    for a,b in zip(xs,xs[1:]):
        m=(a+b)/2; q=next((q for q in holes if q[0]<m<q[1]),None)
        if q is None: rect(a,b,z0,z1,y); continue
        if q[2]>z0: rect(a,b,z0,min(q[2],z1),y)
        if len(q)>4:
            r=(b-a)/2; 
            for s in(-1,1): P=[(m+s*r,y,q[3])]+[(m+s*r*math.cos(i/8*math.pi/2),y,q[3]+r*math.sin(i/8*math.pi/2)) for i in range(1,9)]+[(m,y,z1),(m+s*r,y,z1)]; k.face(P,out=(0,-1,0))
        elif q[3]<z1: rect(a,b,q[3],z1,y)
def reveal(x0,x1,z0,z1,d,arch=False,sill=True,y=0):
    """the thickness of the wall seen inside an opening"""
    if arch: r=(x1-x0)/2; c=(x0+x1)/2; P=[(x0,z0)]+[(c-r*math.cos(a/16*math.pi),z1+r*math.sin(a/16*math.pi)) for a in range(17)]+[(x1,z0)]; mid=(c,z1)
    else: P=[(x0,z0),(x0,z1),(x1,z1),(x1,z0)]; mid=((x0+x1)/2,(z0+z1)/2)
    ch=Chart(); L=0; k.gid+=1; g=k.gid
    for a,b in zip(P,P[1:]): e=math.dist(a,b); m=((a[0]+b[0])/2,(a[1]+b[1])/2); k.face([(a[0],y,a[1]),(b[0],y,b[1]),(b[0],y+d,b[1]),(a[0],y+d,a[1])],lm=[(L,0),(L+e,0),(L+e,d),(L,d)],ch=ch,out=(mid[0]-m[0],0,mid[1]-m[1]) if not(arch and abs(m[0]-mid[0])>.99*(x1-x0)/2) else (mid[0]-m[0],0,0),smooth=1,gid=g); L+=e
    if sill: k.face([(x0,y,z0),(x1,y,z0),(x1,y+d,z0),(x0,y+d,z0)],out=(0,0,1))
def window(c,w,z0,zs,arch=True,d=.32,rows=(2.38,3.2),cols=2,frame=None,sashy=.15,trim=True,glass=True,zt=None):
    """a tall sash window: opening c-w/2..c+w/2, sill z0, straight part up to zs"""
    r=w/2; f=frame or (lambda:k.oak('z',1.0)); plas(IV); reveal(c-r,c+r,z0,zs,d,arch)
    if trim: casing(c-r,c+r,zs,z0,arch=arch); k.oak('x'); k.box(c,-.045,z0-.045,w+.42,.17,.045,.012); k.box(c,-.02,z0-.125,w+.30,.045,.08,.006)
    if trim and arch: k.oak('z'); k.prism([(c-.055,zs+r-.02),(c+.055,zs+r-.02),(c+.085,zs+r+.19),(c-.085,zs+r+.19)],-.075,0,.006)
    f(); y=sashy; pr=[(0,-.03),(0,.03),(-.055,.03),(-.06,.0),(-.06,-.03)]
    if arch: P=[(c-r,y,z0)]+[(c-r*math.cos(a/16*math.pi),y,zs+r*math.sin(a/16*math.pi)) for a in range(17)]+[(c+r,y,z0)]
    else: P=[(c-r,y,z0),(c-r,y,zs),(c+r,y,zs),(c+r,y,z0)]
    with k.blob(1.15):
        k.sweep(pr,P,n=(0,-1,0)); k.box(c,y,z0,w-.1,.06,.07,.004)
        for i in range(1,cols+1): k.box(c-r+w*i/(cols+1),y,z0+.05,.028,.034,zs-z0-(.05 if arch else .1),.003)
        for i,z in enumerate(rows): k.box(c,y-(.012 if i==len(rows)-1 else 0),z-.016,w-.1,.05 if i==len(rows)-1 else .034,.05 if i==len(rows)-1 else .028,.003)
        if arch:
            k.box(c,y,zs-.03,w-.1,.05,.06,.003); q=r*.42; k.sweep([(.014,-.017),(.014,.017),(-.014,.017),(-.014,-.017)],[(c-q*math.cos(a/8*math.pi),y,zs+.03+q*math.sin(a/8*math.pi)) for a in range(9)],n=(0,-1,0))
            for a in(36,72,108,144): a=math.radians(a); k.tube([(c+math.cos(a)*q,y,zs+.03+math.sin(a)*q),(c+math.cos(a)*(r-.03),y,zs+math.sin(a)*(r-.03))],.014,4,False)
    if glass:
        k.tx('glass',(1,1,1),.05); G=[(p[0],y+.004,p[2]) for p in P]; k.face(G,out=(0,-1,0))
def pilaster(x,w,d,z0,z1,c=IV,mat=None,base=True):
    m=mat or (lambda:plas(c,.7)); m(); path=[(x+w/2,0,0),(x+w/2,-d,0),(x-w/2,-d,0),(x-w/2,0,0)]; k.sweep([(0,z0),(0,z1)],path)
    m(); e=.13 if base else 0
    if base: k.sweep([(.022,z0),(.022,z0+.09),(.012,z0+.11),(0,z0+.13)],path)
    k.sweep([(0,z1-.30),(.014,z1-.29),(.014,z1-.265),(0,z1-.255)],path); k.sweep([(0,z1-.17),(.012,z1-.15),(.035,z1-.10),(.040,z1-.075),(.052,z1-.07),(.052,z1)],path)
def fluted(x,w,d,z0,z1,n=5,kk=1.):
    """an oak half-column with grooves"""
    k.oak('z',kk); g=w*.80/n; p=[(-w/2,0),(-w/2,d)]
    for i in range(n): a=-w*.40+i*g; p+=[(a+g*.12,d),(a+g*.26,d-.011),(a+g*.5,d-.016),(a+g*.74,d-.011),(a+g*.88,d)]
    p+=[(w/2,d),(w/2,0)]; p=[(-a,b) for a,b in p]
    ks=[]
    for a,b in zip(p,p[1:]): n_=V((-(b[1]-a[1])*-1,0,0)); ks.append(1)
    with k.flat():
        for (a,b),(c,e) in zip(p,p[1:]): nn=V((-(e-b)*-1 if 0 else (e-b),0,0)); x0,x1=x+a,x+c; out=V((e-b,-abs(c-a),0)); k.face([(x0,-b,z0),(x1,-e,z0),(x1,-e,z1),(x0,-b,z1)],out=(out.x,out.y,0),k=k.shade(out,(0,-1,0),1.1),smooth=1)
    path=[(x+w/2,0,0),(x+w/2,-d,0),(x-w/2,-d,0),(x-w/2,0,0)]; k.oak('x',kk); k.sweep([(.020,z0),(.020,z0+.10),(.010,z0+.125),(.0,z0+.135)],path); k.sweep([(0,z1-.15),(.010,z1-.14),(.010,z1-.12),(.004,z1-.11),(.010,z1-.09),(.034,z1-.05),(.036,z1-.03),(.044,z1-.03),(.044,z1)],path)
def dentils(x0,x1,z,y,s=.055,h=.07,d=.045,gap=.055):
    n=int((x1-x0)/(s+gap)); st=(x1-x0)/n
    with k.flat():
        for i in range(n): k.box(x0+(i+.5)*st,y-d/2,z,s,d,h,0,skip='+y,+z',jit=False)
def leaf(w,h,style='court',t=.045,kick=True,pull=True,sgn=None):
    """a door leaf: hinge at x=0, reaching +x"""
    for s in(0,1):
        with k.at(w if s else 0,0,0,180 if s else 0):
            y=-t/2
            if style=='court':
                panels(0,w,[0,1.02,h],1 if w<1.05 else 2,y=y,st=.13,rl=.16)
                if s==0 or 1:
                    k.brass(.22); x=w-.34 if not s else .34; 
                    with k.blob(): k.box(w/2,y-.004,1.42,.20,.012,.50,.003)
                    k.tx('glass',(1,1,1),.05); rect(w/2-.075,w/2+.075,1.46,1.88,y-.0112); k.vc((.10,.09,.08),.3); rect(w/2-.078,w/2+.078,1.457,1.883,y-.0106)
            elif style=='front':
                k.oak('x',.9); 
                with k.flat():
                    for a,b in((0,.30),(.92,1.08),(h-.16,h)): k.oak('x',.88); rect(0,w,a,b,y)
                    for a,b in((0,.12),(w-.12,w)): 
                        for c,d in((.30,.92),(1.08,h-.16)): k.oak('z',.88); rect(a,b,c,d,y)
                panels(.12,w-.12,[.30,.92],1,y=y+.012,st=.05,rl=.05,kk=.88); k.oak('x',.88); top(.12,w-.12,y,y+.014,.30); k.oak('z',.8); reveal(.12,w-.12,1.08,h-.16,t/2,y=y)
                if not s: k.tx('glass',(1,1,1),.05); rect(.12,w-.12,1.08,h-.16,0)
                k.oak('z',.8); 
                with k.blob(1.6): k.box(w/2,-.006,1.08,.02,.012,h-1.24,0); k.box(w/2,-.006,1.08+(h-1.24)*.62,w-.24,.012,.02,0)
            elif style=='six': panels(0,w,[0,.92,1.62,h],2,y=y,st=.11,rl=.13)
            elif style=='frost':
                with k.flat():
                    for a,b in((0,.24),(.86,1.0),(h-.14,h)): k.oak('x',.95); rect(0,w,a,b,y)
                    for a,b in((0,.12),(w-.12,w)):
                        for c,d in((.24,.86),(1.0,h-.14)): k.oak('z',.95); rect(a,b,c,d,y)
                panels(.12,w-.12,[.24,.86],1,y=y+.012,st=.05,rl=.05); k.oak('x',.95); top(.12,w-.12,y,y+.014,.24); top(.12,w-.12,y,y+.014,1.0); k.vc((.62,.64,.60),.42); rect(.12,w-.12,1.0,h-.14,y+.012)
            if kick: k.brass(.30,.95); rect(.05,w-.05,.035,.24,y-.0016)
            x=w-.075
            if pull=='bar':
                k.brass(.2)
                with k.blob(): k.box(x,y-.003,.92,.075,.006,.40,0); k.tube([(x,y-.01,.98),(x,y-.055,.99),(x,y-.06,1.04),(x,y-.06,1.20),(x,y-.055,1.25),(x,y-.01,1.26)],.010,6)
            elif pull:
                k.brass(.2)
                with k.blob(): k.box(x,y-.003,.90,.055,.006,.24,.0); k.lathe([(.0,-.060),(.022,-.056),(.029,-.042),(.022,-.026),(.010,-.020),(.010,0)][::-1] if 0 else [(0,-.062),(.022,-.057),(.029,-.043),(.022,-.027),(.010,-.020),(.012,0)],x,y,1.02,8,'y')
    k.oak('z',.85)
    with k.blob(.6): 
        for x,n in((0,(-1,0,0)),(w,(1,0,0))): k.face([(x,-t/2,0),(x,t/2,0),(x,t/2,h),(x,-t/2,h)],out=n)
        k.face([(0,-t/2,h),(w,-t/2,h),(w,t/2,h),(0,t/2,h)],out=(0,0,1))
# ---- furniture
def leg(x,y,h,s=.065,z=0): k.oak('z'); k.box(x,y,z,s,s,h,.006)
def table(x,y,w,d,z0=0,h=.76,front=True,inlay=GREEN,name=None):
    """a counsel table: open on the south, where knees go"""
    with k.at(x,y,z0):
        k.oak('x',1.0,.26); T_=.042; k.sweep([(-.012,h-T_),(0,h-T_+.012),(0,h-.012),(-.012,h)],[(-w/2,-d/2,0),(w/2,-d/2,0),(w/2,d/2,0),(-w/2,d/2,0)][::-1],True); ins=.115
        with k.flat((1,0,0),(0,1,0),1.5):
            for a,b,c,e,g in((-w/2+.012,w/2-.012,-d/2+.012,-d/2+ins,'x'),(-w/2+.012,w/2-.012,d/2-ins,d/2-.012,'x'),(-w/2+.012,-w/2+ins,-d/2+ins,d/2-ins,'y'),(w/2-ins,w/2-.012,-d/2+ins,d/2-ins,'y')): k.oak(g,1.0,.26); top(a,b,c,e,h)
            i2=ins+.010
            if inlay: 
                k.brass(.35,.9); cells([-w/2+ins,-w/2+i2,w/2-i2,w/2-ins],[-d/2+ins,-d/2+i2,d/2-i2,d/2-ins],lambda a,b:abs(a)>w/2-i2 or abs(b)>d/2-i2,h); k.leather(inlay,.45); top(-w/2+i2,w/2-i2,-d/2+i2,d/2-i2,h)
            else: k.oak('x',1.02,.26); top(-w/2+ins,w/2-ins,-d/2+ins,d/2-ins,h)
        k.oak('x',.8,.6); top(-w/2+.01,w/2-.01,-d/2+.01,d/2-.01,h-T_,-1); a=w/2-.07; b=d/2-.06
        for sx in(-1,1):
            for sy in(-1,1): leg(sx*a,sy*b,h-T_,.07)
        k.oak('x'); k.box(0,b,h-T_-.10,2*a-.07,.022,.10,0); k.box(0,-b,h-T_-.07,2*a-.07,.022,.07,0)
        for sx in(-1,1): k.oak('y'); k.box(sx*a,0,h-T_-.10,.022,2*b-.07,.10,0)
        if front:
            with k.at(0,b+.043,0,180): panels(-a+.03,a-.03,[.22,h-T_-.01],max(2,round(w/.75)))
            with k.at(0,b+.018,0): panels(-a+.03,a-.03,[.22,h-T_-.01],max(2,round(w/.75)),deep=.004)
        k.stop(0,0,w,d,0,h)
def swivel(x,y,z,h,tall=False,c=OX,arms=True,base='star'):
    """leather armchair. h = heading in radians, seat top .45"""
    with k.at(x,y,z,math.degrees(h)-90):
        bw=.54 if tall else .50
        with k.blob(1.2):
            k.leather(c)
            with k.at(0,.015,.345): k.cushion(bw,.50,.105,.07,.0)
        with k.blob(1.2):
            k.leather(c); hh=.80 if tall else .50
            with k.at(0,-.235,.44,0,0,-90+(8 if tall else 11)):
                with k.at(0,-hh/2,-.01): k.cushion(bw-.02,hh,.09,.08,.018)
        if tall:
            k.brass(.3)
            with k.blob(): [k.globe((i-1.5)*.115+(.0575 if j%2 else 0)-.0287,-.135-.018*j-.012,.62+j*.135,.009,5,4) for i in range(4) for j in range(4)]
        with k.blob(1.1):
            if arms:
                for s in(-1,1):
                    k.oak('y',.9,.3); k.tube([(s*(bw/2+.045),.20,.42),(s*(bw/2+.055),.215,.56),(s*(bw/2+.055),.19,.645),(s*(bw/2+.05),.02,.665),(s*(bw/2+.04),-.20,.665),(s*(bw/2+.005),-.265,.62)],[.016,.018,.022,.026,.022,.014],6); k.box(s*(bw/2+.03),.17,.40,.05,.06,.03,.0)
        with k.blob(.8):
            if base=='star':
                k.vc(BRONZE,.4,1); k.cyl((0,0,.09),(0,0,.36),.028,seg=8); k.box(0,0,.325,.30,.30,.025,0)
                for i in range(5): a=i/5*T+.3; c_,s_=math.cos(a),math.sin(a); k.oak('x',.8); k.tube([(c_*.02,s_*.02,.125),(c_*.16,s_*.16,.115),(c_*.285,s_*.285,.075)],[.026,.022,.015],5); k.vc(BLACK,.5); k.cyl((c_*.285-s_*.014,s_*.285+c_*.014,.027),(c_*.285+s_*.014,s_*.285-c_*.014,.027),.027,seg=7)
            elif base=='post': k.vc(BRONZE,.4,1); k.lathe([(.15,0),(.15,.012),(.045,.035),(.036,.06),(.036,.33),(.10,.345)],seg=10)
def woodchair(x,y,z,h,c=OX,arms=False):
    """a plain oak chair with a leather pad"""
    with k.at(x,y,z,math.degrees(h)-90):
        with k.blob():
            for sx in(-1,1):
                k.oak('z'); k.box(sx*.195,.19,0,.036,.036,.41,.003); k.tube([(sx*.19,-.27,0),(sx*.19,-.21,.42),(sx*.185,-.225,.66),(sx*.18,-.30,.93)],[.018,.021,.019,.016],5); k.oak('y'); k.box(sx*.195,-.01,.36,.022,.37,.05,0); k.box(sx*.195,-.03,.16,.018,.38,.022,0)
                if arms: k.tube([(sx*.215,.17,.40),(sx*.235,.17,.63),(sx*.235,0,.655),(sx*.20,-.23,.66)],[.015,.017,.024,.016],6)
            k.oak('x'); k.box(0,.19,.36,.37,.022,.05,0); k.box(0,-.21,.36,.37,.022,.05,0); k.box(0,-.292,.86,.36,.026,.10,.006)
            for i in range(5): k.tube([((i-2)*.066,-.215,.42),((i-2)*.066,-.235,.66),((i-2)*.066,-.290,.88)],.008,4,False)
        with k.blob(1.2):
            k.leather(c)
            with k.at(0,-.005,.40): k.cushion(.44,.43,.045,.05,.005,2)
def mic(x,y,z,h=0,L=.38,lean=.16):
    """a gooseneck microphone on a small round foot; h = which way it leans, degrees"""
    with k.at(x,y,z,h-90):
        with k.blob(): k.vc(BLACK,.35); k.lathe([(.052,0),(.052,.012),(.040,.022),(.012,.026),(0,.026)],seg=12); k.tube([(0,0,.02),(0,.005,L*.5),(0,lean*.45,L*.86),(0,lean,L)],.0048,5); k.lathe([(0,0),(.012,.004),(.0135,.02),(.0135,.045),(.008,.058),(0,.060)],0,lean-.0,L-.01,8)
def pitcher(x,y,z,cups=3,tray=True):
    with k.at(x,y,z):
        with k.blob(1.2):
            if tray: k.vc((.62,.60,.56),.28,1); k.lathe([(.175,0),(.185,.012),(.178,.014),(.170,.006),(0,.005)],seg=20)
            k.vc((.72,.71,.68),.20,1); k.lathe([(.050,.008),(.066,.035),(.070,.09),(.058,.15),(.046,.19),(.050,.215),(.054,.222),(.044,.218),(.040,.19),(0,.17)],-.06,0,0,14); k.tube([(-.115,0,.175),(-.158,0,.175),(-.168,0,.12),(-.145,0,.065),(-.122,0,.06)],.0065,5)
            for i in range(cups): a=(-.9+i*.9); k.vc((.86,.86,.84),.5); k.lathe([(.022,.007),(.032,.085),(.034,.088),(.030,.084),(.021,.014),(0,.012)],.055+math.cos(a)*.052,math.sin(a)*.095,0,10)
def cup(x,y,z,c=(.86,.86,.84)): 
    with k.blob(): k.vc(c,.5); k.lathe([(.024,0),(.034,.088),(.036,.092),(.032,.088),(.022,.008),(0,.006)],x,y,z,10)
def pens(x,y,z,n=2):
    with k.blob(): 
        for i in range(n): a=R.random()*3; k.vc(R.choice([(.03,.05,.16),BLACK,(.30,.03,.03)]),.35); k.cyl((x+i*.03,y,z+.005),(x+i*.03+math.cos(a)*.14,y+math.sin(a)*.14,z+.005),.0048,seg=5)
def folder(x,y,z,rot=0,n=3,c=(.62,.46,.25)):
    with k.at(x,y,z,rot):
        with k.blob(1.2):
            k.vc(c,.8); k.box(0,0,0,.24,.31,.003,0); k.vc(PAPER,.85); k.box(.004,.003,.003,.215,.28,.004*n,0); k.vc(c,.8)
            with k.at(0,0,.0055+.004*n,0,1.0): k.box(0,0,0,.24,.31,.002,0); k.box(.135,.08,0,.03,.09,.0015,0)
def books(x,y,z,n,lying=False,rot=0):
    with k.at(x,y,z,rot):
        a=0
        for i in range(n):
            w=R.uniform(.030,.052); h=R.uniform(.225,.262); c=R.choice([(.13,.025,.02),(.04,.075,.05),(.26,.15,.06),(.035,.05,.10),(.20,.13,.07)])
            with k.blob(1.1):
                if lying: k.vc(c,.55); k.box(R.uniform(-.008,.008),0,a,h,.17,w,.003); k.brass(.4,.8); k.box(0,-.0855,a+w*.3,h*.55,.001,w*.4,0)
                else: k.vc(c,.55); k.box(a+w/2,0,0,w,.17,h,.003); k.brass(.4,.8); k.box(a+w/2,-.0855,h*.62,w*.8,.001,.035,0); k.box(a+w/2,-.0855,h*.12,w*.8,.001,.008,0)
            a+=w+.001
def bankers(x,y,z,rot=0):
    """the brass desk lamp with the green glass shade"""
    with k.at(x,y,z,rot):
        with k.blob(1.3):
            k.brass(.22); k.lathe([(.085,0),(.088,.012),(.070,.024),(.030,.034),(.014,.05),(.011,.09),(.017,.11),(.010,.13),(.010,.30),(0,.31)],seg=14); k.tube([(-.10,0,.30),(.10,0,.30)],.006,5); [k.globe(s*.128,0,.335,.012,6,4) for s in(-1,1)]; k.tube([(-.10,0,.30),(-.128,0,.335)],.005,4); k.tube([(.10,0,.30),(.128,0,.335)],.005,4)
        k.vc((.02,.17,.085),.12); P=[]
        for i in range(8):
            a=math.radians(-78+i*156/7); P.append([(x_,.078*math.sin(a)*1.05,.285+.078*math.cos(a)) for x_ in(-.125,-.11,.11,.125)])
        with k.blob(1.3): k.grid(P,lambda i,j:(0,0))
        k.tx('glow',(1,.86,.6),.4); k.face([(-.10,-.05,.300),(.10,-.05,.300),(.10,.05,.300),(-.10,.05,.300)],out=(0,0,-1)); lamp(0,0,.27,5,.03)
def filebox(x,y,z,rot=0,lid=True,c=(.60,.50,.36)):
    """a cardboard box of case files"""
    with k.at(x,y,z,rot):
        with k.dens(.8):
            k.vc(c,.88); k.box(0,0,0,.32,.40,.25,.003); k.vc(tuple(v*.18 for v in c),.9); 
            for s in(-1,1): k.box(0,s*.2005,.15,.09,.001,.03,0)
            if lid: k.vc(tuple(v*1.06 for v in c),.88); k.box(0,0,.20,.335,.415,.065,.004)
            else:
                k.vc((.10,.08,.05),.9); k.box(0,0,.252,.30,.38,.001,0)
                for i in range(9): k.vc(R.choice([(.62,.46,.25),(.66,.52,.32),(.50,.28,.20),PAPER]),.85); k.box(0,-.17+i*.036+R.random()*.01,.12,.28,.006+R.random()*.014,.15+R.random()*.025,0)
        with k.at(.0,-.204,.10): sign('tag',.085,.075)
def monitor(x,y,z,rot=0,w=.52,h=.31,pic='monitor'):
    """rot 0: the screen looks toward -y"""
    with k.at(x,y,z,rot):
        with k.blob(1.1): k.vc(BLACK,.4); k.box(0,.06,0,.22,.17,.012,.003); k.box(0,.075,.01,.05,.03,.20,.003); k.box(0,.02,.12,w,.03,h,.006)
        sign(pic,w-.03,h-.03,0,.12+h/2,.0045,.25)
def baluster(x,y,z,h,r=.030,seg=8):
    with k.blob(.75): k.oak('z',1.,.36); q=h; k.lathe([(r*.62,0),(r*.62,.06),(r*.95,.075),(r*.55,.10),(r*.70,q*.20),(r,q*.34),(r*.82,q*.46),(r*.48,q*.68),(r*.60,q*.80),(r*.92,q*.86),(r*.6,q*.89),(r*.62,q)],x,y,z,seg)
def radiator(x,n=12,h=.72,y=-.16,c=(.62,.58,.50)):
    """cast iron, against the wall under a window"""
    k.vc(c,.38,1) if 0 else k.vc(c,.35)
    with k.at(x,y,0):
        for i in range(n):
            with k.blob(.7): u=(i-(n-1)/2)*.075; [k.box(u,j*.055,.08,.050,.040,h-.10,.014,skip='-z') for j in(-1,0,1)]; k.box(u,0,h-.075,.058,.165,.055,.018); k.box(u,0,.06,.058,.165,.05,.016)
        with k.blob(.7): k.brass(.35,.6); k.cyl(((n/2)*.075+.02,0,0),((n/2)*.075+.02,0,.20),.014,seg=6); k.vc(BLACK,.5); k.globe((n/2)*.075+.02,0,.22,.028,8,5,.6); k.box(-(n/2)*.075+.05,0,0,.03,.12,.07,0); k.box((n/2)*.075-.05,0,0,.03,.12,.07,0)
    k.stop(x,y,n*.075+.1,.22,0,h)
def pew(x,y,L):
    """an oak bench, 45 cm high, facing north"""
    with k.at(x,y,0):
        with k.dens(.72):
            k.oak('x',1.02,.30); k.gid+=1
            pr=[(.235,.405),(.243,.425),(.232,.446),(.10,.442),(-.05,.432),(-.20,.440),(-.225,.46)]; k.sweep(pr[::-1] if 0 else [(q[0],q[1]) for q in pr],[(-L/2,0,0),(L/2,0,0)],flip=1); k.oak('x',.7,.6); top(-L/2,L/2,-.22,.235,.405,-1)
            k.oak('x',1.02,.30); bk=[(-.205,.44),(-.215,.60),(-.262,.84),(-.268,.905),(-.285,.925),(-.312,.92),(-.318,.895),(-.292,.80),(-.262,.62),(-.250,.30)]; k.sweep(bk,[(-L/2,0,0),(L/2,0,0)])
            for s in(-1,1):
                with k.at(s*(L/2+.012),0,0,90 if 1 else 0):
                    k.oak('z',.98,.34); o=[(-.30,0),(.27,0),(.27,.05),(.225,.09),(.215,.34),(.25,.44),(.262,.60),(.215,.655),(.06,.665),(-.09,.70),(-.20,.80),(-.262,.93),(-.300,.965),(-.352,.95),(-.352,.90),(-.300,.70),(-.262,.45),(-.262,.10),(-.30,.05)]; k.prism([(a,b) for a,b in o],-.024,.024,.006)
            for s in(-.17,.17): k.oak('z',.8); k.box(s*L,0,0,.035,.36,.405,0)
        k.stop(0,-.04,L+.06,.52,0,.95)
def opal(x,y,z,r=.13,w=30,drop=0,seg=14):
    """a white glass globe with a brass collar; drop = the rod above it"""
    k.tx('glow',(1,.90,.72),.3); k.lathe([(r*.42,r*.92),(r*.40,r*.86),(r*.72,r*.66),(r*.96,r*.26),(r,-.06*r),(r*.90,-r*.44),(r*.62,-r*.78),(r*.28,-r*.95),(0,-r)][::-1],x,y,z,seg); lamp(x,y,z,w,r*.7)
    with k.blob(): k.brass(.22); k.lathe([(r*.44,r*.88),(r*.50,r*.94),(r*.46,r*1.10),(r*.20,r*1.22),(.010,r*1.34)],x,y,z,12); drop and k.cyl((x,y,z+r*1.3),(x,y,z+drop-.02),.009,seg=6); drop and k.lathe([(.01,-.09),(.035,-.075),(.075,-.02),(.080,0)],x,y,z+drop,12)
def sconce(x,z,w=5):
    """a wall lamp with one globe"""
    with k.blob(): k.brass(.22); k.lathe([(0,-.030),(.020,-.028),(.052,-.012),(.058,0)],x,0,z,12,'y'); k.tube([(x,-.02,z),(x,-.09,z-.045),(x,-.16,z-.03),(x,-.175,z+.03)],.008,6); k.lathe([(.014,0),(.045,.022),(.050,.035),(.040,.040)],x,-.175,z+.03,10)
    r=.095; k.tx('glow',(1,.90,.72),.3); k.lathe([(.040,0),(.078,.025),(r,.085),(.088,.135),(.052,.172),(0,.182)],x,-.175,z+.062,12); lamp(x,-.24,z+.15,w,.06)
def framed(n,w,h,x,z,fw=.075):
    """a painting in a gilt and oak frame"""
    sign(n,w,h,x,z,-.02,.35); k.oak('x',.7,.35); k.sweep([(fw,0),(fw,.035),(fw*.7,.052),(fw*.45,.040),(fw*.25,.040)],[(x-w/2,0,z-h/2),(x-w/2,0,z+h/2),(x+w/2,0,z+h/2),(x+w/2,0,z-h/2)],True,n=(0,-1,0)); k.brass(.35,1); k.sweep([(fw*.25,.040),(fw*.12,.036),(0,.022)],[(x-w/2,0,z-h/2),(x-w/2,0,z+h/2),(x+w/2,0,z+h/2),(x+w/2,0,z-h/2)],True,n=(0,-1,0))
def letters(t,size,x,z,y=0,depth=.012,mat=None,font='EBGaramond.ttf',space=1.08,al='CENTER',wt=.0):
    """raised letters on a wall"""
    import bpy
    f=bpy.data.fonts.load(HERE+'/../fonts/'+font,check_existing=True); c=bpy.data.curves.new('t','FONT'); c.body=t; c.font=f; c.size=size; c.align_x=al; c.align_y='CENTER'; c.resolution_u=2; c.space_character=space; c.offset=wt; o=bpy.data.objects.new('t',c); bpy.context.scene.collection.objects.link(o); dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); (mat or k.brass)()
    with k.flat():
        P=[v.co.copy() for v in me.vertices]; E={}
        for p in me.polygons:
            q=list(p.vertices); k.face([(x+P[i].x,y-depth,z+P[i].y) for i in q],out=(0,-1,0))
            for a,b in zip(q,q[1:]+q[:1]): E[a,b]=1
        for a,b in E:
            if (b,a) in E: continue
            A,B=P[a],P[b]; n=((B.y-A.y),0,-(B.x-A.x)); k.face([(x+A.x,y,z+A.y),(x+B.x,y,z+B.y),(x+B.x,y-depth,z+B.y),(x+A.x,y-depth,z+A.y)],out=n,k=.72)
    bpy.data.objects.remove(o); return
