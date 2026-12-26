# The courtroom from The Defender, piece by piece. Shapes come from defender/house/build (read only); this file cuts them free, turns them to face -y and finishes them for the hand.
#   blender -b --python a_court.py -- <ids>
import sys,os,inspect; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from l3_common import *
PI=math.pi
def H(hi=1.,oak=1.15,leat=.34,seed=7):
    k,P,fine,court,hall=house(); clean(k,hi); import kit; kit.TILE['oak']=oak; kit.TILE['leat']=leat; k.rnd.seed(seed); return k,P,fine,court,hall
def quiet(mod,*names): 
    old={n:getattr(mod,n) for n in names}; [setattr(mod,n,lambda *a,**b:None) for n in names]; return lambda:[setattr(mod,n,f) for n,f in old.items()]
def body(k,n='body',**a): return tomesh(k,n,**a)
# ------------------------------------------------------------------ chairs: the game's chairs, drawn again with rounder leather, piping, shaped arms
OXB=(.115,.022,.017)
def se(c,e): return math.copysign(abs(c)**e,c)
def pad(k,w,d,h,nu=36,nv=12,e1=.42,e2=.24,crown=.02,warp=None,welt=.0045,under=True,seams=(.62,-.62),lod=1):
    """a stuffed leather pad: middle at 0, lying flat, top up. warp bends it"""
    W=warp or (lambda p:p); 
    def at(u,v,g=1.): cu,su,cv,sv=math.cos(u),math.sin(u),math.cos(v),math.sin(v); r=se(cv,e1); x,y=w/2*r*se(cu,e2)*g,d/2*r*se(su,e2)*g; z=h/2*se(sv,e1); z+=crown*(1-(2*x/w)**2)*(1-(2*y/d)**2)*(1 if sv>0 else -.2); return W(Vector((x,y,z)))
    U=[]                                      # more points in the corners, where it bends
    for q in range(4):
        for i in range(nu//4): t=i/(nu//4); U.append((q+.5+.5*se(2*t-1,1.)*(.55+.45*abs(2*t-1)) if 0 else q+t)*PI/2)
    V_=[-PI/2+PI*((j/nv)) for j in range(nv+1)]; G=[[at(u,v) for u in U] for v in V_]; k.gid+=1; g=k.gid; n=len(U); mid=W(Vector((0,0,0)))
    for j in range(nv):
        for i in range(n):
            q=[G[j][i],G[j][(i+1)%n],G[j+1][(i+1)%n],G[j+1][i]]
            if j==0: q=[W(Vector((0,0,-h/2-crown*.2)))]+q[2:]
            elif j==nv-1: q=q[:2]+[W(Vector((0,0,h/2+crown)))]
            c=sum(q,Vector())/len(q); k.face(q,out=c-mid,smooth=1,gid=g)
    if welt:
        c0=k.c; k.c=(c0[0]*.72,c0[1]*.72,c0[2]*.72,c0[3])
        for v in seams: k.tube([at(U[i%n],v,1.008) for i in range(n+1)],welt,4 if lod else 3,False)
        k.c=c0
    return at
def ribbon(k,path,wd,ht,side=(1,0,0),seg=12,e=.55,caps=True,sub=3):
    """a shaped wooden arm: a rounded bar whose width and thickness change along a smooth path"""
    p=[Vector(q) for q in path]; n=len(p); P=[];A=[];B=[]
    for i in range(n-1):
        a,b,c,d=p[max(i-1,0)],p[i],p[i+1],p[min(i+2,n-1)]
        for j in range(sub): t=j/sub; P.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-3*c+d-a)*t**3)); s=t*t*(3-2*t); A.append(wd[i]+(wd[i+1]-wd[i])*s); B.append(ht[i]+(ht[i+1]-ht[i])*s)
    P.append(p[-1]); A.append(wd[-1]); B.append(ht[-1]); n=len(P); S=Vector(side).normalized(); R=[]; L=0; Ls=[0]
    for i in range(n):
        t=(P[min(i+1,n-1)]-P[max(i-1,0)]).normalized(); s=(S-t*S.dot(t)).normalized(); u=t.cross(s); R.append([P[i]+s*(A[i]/2*se(math.cos(a/seg*TAU),e))+u*(B[i]/2*se(math.sin(a/seg*TAU),e)) for a in range(seg)])
        if i: Ls.append(Ls[-1]+(P[i]-P[i-1]).length)
    import kit; T_=kit.TILE[k.m]; per=2*(max(A)+max(B)); k.gid+=1; g=k.gid; ox,oy=k.off
    for i in range(n-1):
        for a in range(seg): b=(a+1)%seg; k.face([R[i][a],R[i][b],R[i+1][b],R[i+1][a]],uv=[(ox+a/seg*per/T_,oy+Ls[i]/T_),(ox+(a+1)/seg*per/T_,oy+Ls[i]/T_),(ox+(a+1)/seg*per/T_,oy+Ls[i+1]/T_),(ox+a/seg*per/T_,oy+Ls[i+1]/T_)],out=(R[i][a]+R[i][b]+R[i+1][a]+R[i+1][b])/4-(P[i]+P[i+1])/2,smooth=1,gid=g)
    if caps: k.face(R[0],out=P[0]-P[1]); k.face(R[-1],out=P[-1]-P[-2])
def armchair(k,tall=False,base='star',c=OXB,lod=2,tacks=None):
    """faces -y. seat top about .47"""
    hi=lod>1; k.leather(c,.40); bw=.56 if tall else .52; nu=48 if hi else 20; nv=14 if hi else 6
    def ws(p): f=max(0,(-p.y-.10)/.16); return Vector((p.x,p.y-.005,p.z+.412-.022*f*f+.006*abs(p.x/.26)**2))
    pad(k,bw,.53,.115,nu,nv,crown=.016,warp=ws,lod=hi,welt=.0045 if hi else 0)
    hh=.82 if tall else .53; re=math.radians(8 if tall else 12); ca,sa=math.cos(re),math.sin(re); th=.105 if tall else .085; w2=bw-.01
    B=[(x*.112*2+(0 if j%2 else .112),(j-2)*.118-.0) for j in range(5) for x in((-1,0,1) if j%2 else (-1.5+.5-.0,0))] if 0 else ([(x,(j-2)*.125) for j in range(5) for x in((-.165,-.055,.055,.165) if j%2==0 else (-.11,0,.11))] if tall and hi else [])
    def wb(p):   # pad space: x across, y up the back, z toward the sitter
        x,y,z=p; y0=y/(hh/2); wv=1-.05*max(0,y0)**2-.03*max(0,-y0)**2; x*=wv
        z2=z+.055*(x/(bw/2))**2 - .030*(y0**2) + (.018*math.exp(-((y+.12*hh)/(.22*hh))**2) if z>0 else 0)
        if z>0:
            for bx,by in B: r2=((p.x-bx)**2+(p.y-by)**2); z2-=.017*math.exp(-r2/.00055)+.0055*math.exp(-r2/.0045)
        yy=.265+(-z2)*ca+ (y+hh/2)*sa - .012; zz=.455+(y+hh/2)*ca+z2*sa; return Vector((x,yy-.0,zz))
    n2=(72,26) if tall and hi else (nu,nv); pad(k,w2,hh,th,n2[0],n2[1],e1=.42 if not(tall and hi) else .5,crown=.012,warp=wb,lod=hi,welt=.0045 if hi else 0) if not(tall and hi) else back(k,w2,hh,th,wb,B)
    if hi:
        k.brass(.28)
        with k.blob():
            for bx,by in B: q=wb(Vector((bx,by,th/2+.012))); k.leather((c[0]*.8,c[1]*.8,c[2]*.8),.38); k.globe(q.x,q.y-.0015,q.z,.0085,8,5,.7)
        n=64 if tall else 0; k.brass(.25)
        for i in range(n):    # brass nail heads round the side of the back
            u=i/n*TAU; r=1.004; p=wb(Vector((w2/2*se(math.cos(u),.24)*r,hh/2*se(math.sin(u),.24)*r,.0))); q=wb(Vector((w2/2*se(math.cos(u),.24)*.8,hh/2*se(math.sin(u),.24)*.8,0))); d=(p-q).normalized(); m=Matrix.Translation(p)@d.to_track_quat('Z','Y').to_matrix().to_4x4()
            with k.mtx(m): k.lathe([(.0062,-.001),(.0050,.0022),(0,.0036)],seg=4 if k.hi>1.4 else 6)
    # arms
    for s in(-1,1):
        x=s*(bw/2+.036); k.oak('y',.62,.26); pt=[(x-s*.030,-.150,.372),(x,-.170,.400),(x+s*.006,-.186,.500),(x+s*.008,-.185,.590),(x+s*.008,-.140,.650),(x+s*.006,-.020,.668),(x+s*.002,.110,.664),(x-s*.016,.215,.640),(x-s*.034,.262,.622)]
        ribbon(k,pt,[.040,.036,.032,.036,.050,.060,.054,.036,.030],[.030,.030,.030,.032,.030,.026,.026,.028,.026],seg=14 if hi else 7,sub=4 if hi else 1)
    k.vc((.030,.027,.024),.5); k.box(0,0,.335,bw*.74,.36,.030,.006)      # the plate under the seat
    k.vc((.20,.135,.075),.34,1); 
    if base=='star':
        k.lathe([(.0,.075),(.050,.078),(.056,.090),(.056,.128),(.046,.142),(.033,.150),(.030,.158),(.030,.215),(.037,.220),(.037,.232),(.027,.238),(.027,.318),(.060,.326),(.095,.337)],seg=16 if hi else 8)
        for i in range(5):
            a=i/5*TAU-PI/2+.2; q=Vector((math.cos(a),math.sin(a),0)); sd=(-q.y,q.x,0); k.oak('x',.60,.28); ribbon(k,[q*.040+Vector((0,0,.112)),q*.12+Vector((0,0,.116)),q*.21+Vector((0,0,.100)),q*.285+Vector((0,0,.078)),q*.312+Vector((0,0,.073))],[.048,.046,.040,.036,.034],[.044,.040,.032,.026,.022],side=sd,seg=10 if hi else 6,sub=3 if hi else 1)
            c_=q*.288; w=Vector(sd); k.vc((.20,.135,.075),.34,1); k.cyl(c_+Vector((0,0,.044)),c_+Vector((0,0,.070)),.0075,seg=8); f=q*.012
            k.vc((.018,.017,.016),.42); [k.lathe_at(c_+f+w*(t*.0135)+Vector((0,0,.0245)),w,[(0,-.0085),(.017,-.0085),(.0225,-.0075),(.0245,-.005),(.0245,.005),(.0225,.0075),(.017,.0085),(0,.0085)],14) for t in(-1,1)]; k.vc((.20,.135,.075),.34,1); k.cyl(c_+f-w*.024+Vector((0,0,.0245)),c_+f+w*.024+Vector((0,0,.0245)),.0055,seg=6); k.box(c_.x+f.x*.4,c_.y+f.y*.4,.040,.020,.020,.012,.002)
    else:
        k.lathe([(0,0),(.150,0),(.153,.004),(.150,.010),(.128,.016),(.078,.024),(.052,.036),(.041,.056),(.037,.080),(.037,.200),(.046,.204),(.048,.212),(.046,.220),(.035,.224),(.035,.300),(.050,.318),(.095,.336)],seg=20 if hi else 10)
        if hi: k.vc((.26,.18,.10),.25,1); [k.lathe([(.011,0),(.011,.004),(.007,.008),(0,.009)],math.cos(a)*.122,math.sin(a)*.122,.0165,8) for a in[(i+.5)/4*TAU for i in range(4)]]
def back(k,w,h,t,W,B):
    """the judge's back: a fine front sheet that can hold deep buttons, a plain rear, soft sides"""
    nx,ny=30,42; ex=.24; rim=[]
    def sh(x,y): return (1-abs(x)**7)**.35*(1-abs(y)**9)**.35 if abs(x)<1 and abs(y)<1 else 0
    f=lambda i,n:math.sin((2*i/n-1)*PI/2*.995)/math.sin(PI/2*.995)
    def pt(i,j,s):
        x,y=f(i,nx),f(j,ny); rx=1-.10*max(0,abs(y)-.86)/.14*max(0,(abs(y)-.86)/.14); ry=1; a=max(abs(x),1e-6); X=x*w/2*(1-.055*max(0,(abs(y)-.80)/.20)**2.2); Y=y*h/2*(1-.040*max(0,(abs(x)-.75)/.25)**2.2); return W(Vector((X,Y,s*t/2*sh(x,y)*(1.0 if s>0 else .8)+(.004 if s>0 else -.004))))
    for s in(1,-1):
        G=[[pt(i,j,s) for i in range(nx+1)] for j in range(ny+1)]; st=1 if s>0 else 3; k.gid+=1; g=k.gid; I=list(range(0,nx+1,st)); J=list(range(0,ny+1,st)); 
        if I[-1]!=nx: I.append(nx)
        if J[-1]!=ny: J.append(ny)
        for a,b in zip(J,J[1:]):
            for c,d in zip(I,I[1:]):
                q=[G[a][c],G[a][d],G[b][d],G[b][c]]; k.face(q,out=(0,-s,.1),smooth=1,gid=g)
    ed=[pt(i,0,1)+(pt(i,0,-1)-pt(i,0,1))*.5 for i in range(nx+1)]+[pt(nx,j,1)+(pt(nx,j,-1)-pt(nx,j,1))*.5 for j in range(1,ny+1)]+[pt(i,ny,1)+(pt(i,ny,-1)-pt(i,ny,1))*.5 for i in range(nx-1,-1,-1)]+[pt(0,j,1)+(pt(0,j,-1)-pt(0,j,1))*.5 for j in range(ny-1,-1,-1)]
    c0=k.c; k.c=(c0[0]*.8,c0[1]*.8,c0[2]*.8,c0[3]); T0=k.hi; k.hi=1; k.tube(ed,.0085,6,False); k.hi=T0; k.c=c0
def chair_kit(oak=.55):
    k,P,fine,court,hall=H(1.,oak,.30)
    def lathe_at(p,d,pr,seg):
        with k.mtx(Matrix.Translation(p)@Vector(d).to_track_quat('Z','Y').to_matrix().to_4x4()): k.lathe(pr,seg=seg)
    k.lathe_at=lathe_at; return k
CH=dict(size=2048,shelf=768,q=80,normal=True,ao_dist=.25)
def judges_chair(id):
    k=chair_kit(); armchair(k,True); done(id,[body(k,angle=50)],**CH); peek(id,'close',(0,-.1,.62),2.2); peek(id,'back',(0,0,.5),1.2,(1.1,1.3,.6))
def jury_chair(id):
    k=chair_kit(); armchair(k,False,'post'); done(id,[body(k,angle=50)],**CH); peek(id,'close',(0,-.1,.6),2.2); peek(id,'back',(0,0,.5),1.2,(1.1,1.3,.6))
def counsel_chair(id):
    k=chair_kit(); armchair(k,False,'star'); done(id,[body(k,angle=50)],**CH); peek(id,'close',(0,-.1,.35),2.2)
# ------------------------------------------------------------------ tables and stands
def counsel_table(id):
    k,P,*_=H(1.3); P.table(0,0,2.3,.9); x=2.3/2-.07; y=.9/2-.06; h=.76-.042
    k.oak('x',1.); k.box(0,y+.027,.215,2*x-.055,.030,h-.216,.002); k.oak('z',1.); [k.box(q*(x-.045),y+.027,.215,.05,.033,h-.216,.002) for q in(-1,1)]      # the front panel is a real board, tight between the legs
    k.brass(.3); [k.lathe([(0,0),(.022,0),(.022,.006),(.018,.012)],q*x,w*y,0,14) for q in(-1,1) for w in(-1,1)]
    done(id,[body(k,rot=180)],size=2048,shelf=1024,q=86); peek(id,'close',(-.25,-.3,.8),3); peek(id,'back',(0,0,.6),1.4,(.8,1.4,.9))
def lectern(id):
    k,P,fine,court,hall=H(2.); court.lectern(); q=math.tan(math.radians(12)); zt=lambda y:1.045+(y+.02)*q-.0005
    for s_ in(-1,1): k.oak('z',.97); k.face([(s_*.28,3-.2,1.0),(s_*.28,3+.2,1.0),(s_*.28,3+.2,zt(.2)),(s_*.28,3-.2,zt(-.2))],out=(s_,0,0)); k.face([(s_*.262,3-.17,.985),(s_*.262,3+.19,.985),(s_*.262,3+.19,zt(.19)),(s_*.262,3-.17,zt(-.17))],out=(-s_,0,0)); k.box(s_*.2707,3-.1855,.12,.0175,.031,.875,.001)
    k.oak('x',.97); k.face([(-.28,3.2,1.0),(.28,3.2,1.0),(.28,3.2,zt(.2)),(-.28,3.2,zt(.2))],out=(0,1,0)); k.box(0,3.19,.12,.52,.018,.90,.001); k.oak('x',1.); k.box(0,2.81,.955,.525,.022,.052,.002)
    fine.beads(-.26,.26,1.022,-3.2,.0065,.022) if 0 else None
    with k.at(0,3.2,0,180): fine.rosette(0,.56,.052,-.016)
    done(id,[body(k,rot=180,at=(0,3,0))],size=2048,shelf=1024,q=86); peek(id,'back',(0,0,.8),2.4,(.7,1.4,.9)); peek(id,'close',(0,-.2,.8),2.2)
def clerks_desk(id):
    k,P,fine,court,hall=H(1.3); back=quiet(court,'swivel','bankers'); court.clerk(); back()
    with k.at(-3.4,6.60,0): fine.beads(-.82,.82,1.035,-.004,.008,.028); fine.plate(0,.975,.20,.05,-.014); P.letters('CLERK',.032,0,.975,-.0195,.0015,lambda:k.vc((.16,.10,.03),.5))
    k.oak('z',.95); [k.box(-3.4+q*.836,7.0,.156,.027,.80,.703,.002) for q in(-1,1)]; [k.box(-3.4+q*.836,6.735,.858,.027,.262,.262,.002) for q in(-1,1)]; [k.box(-3.4+q*.853,6.842,.862,.034,.050,.0378,.002) for q in(-1,1)]; [ends(k,-3.4+q*.85,q,6.8405,[[(0,1.04),(.02,1.05),(.03,1.08),(.045,1.085),(.045,1.112),(.036,1.12),(0,1.12)]]) for q in(-1,1)]
    F=cut(k.F,lambda x,y,z:z>.156 and -4.5<x<-2.3); done(id,[body(k,F=F,at=(-3.4,7,.15))],size=2048,shelf=1024,q=84); peek(id,'close',(0,-.4,.85),2.6); peek(id,'back',(0,0,.7),1.5,(.7,1.4,.9))
def reporters(id):
    k,P,fine,court,hall=H(2.); court.reporter(); done(id,[body(k,rot=205,at=(1.52,6.05,0))]); peek(id,'close',(0,-.2,.8),2.2)
# ------------------------------------------------------------------ the big pieces
def ends(k,x,s,y,profs):
    """close the cut end of a moulding that runs along a side: profile given as (outward, height)"""
    for pr in profs: k.oak('z',1.); k.face([(x+s*o,y,z) for o,z in pr],out=(0,1,0))
def judges_bench(id):
    k,P,fine,court,hall=H(1.); back=quiet(court,'swivel','flag','monitor'); court.bench(); back()
    with k.at(0,7.2,0):
        fine.scales(.80); fine.beads(-2.28,2.28,1.347,-.004,.010,.034)
        for x in(-2.21,-.93,.93,2.21): fine.rosette(x,1.315,.045,-.040); fine.rosette(x,.225,.040,-.040)
        for s in(-1,1): fine.rosette(s*1.47,.78,.075,-.018)
    fine.pen(-.10,7.66,1.36,200)
    def keep(x,y,z):
        if x<-2.32 and y>8.3: return False
        if abs(x+2.30)<.012 and y>8.46: return False
        if abs(x-2.30)<.012 and y>9.29: return False
        if z<.6005 and y>7.45 and abs(x)<2.31 and not(abs(x)>2.275): return False   # the old platform
        return True
    k.F[:]=cut(k.F,keep); L,R_,Y0,Y1,YS=-2.3,2.3,7.5,9.4,8.45
    # the judge's floor, with two steps let into the corner behind the bench
    with k.at(0,Y1,0,180): P.panels(-2.3,1.74,[0,.585],4,st=.09,rl=.10,deep=.010); k.oak('x',.95); P.rect(1.74,2.02,0,.385); P.rect(2.02,2.3,0,.185)
    with k.at(R_,9.35,0,90): k.oak('z',.95); P.rect(-.05,.05,0,.585)
    with k.at(0,9.30,0,180): k.oak('z',1.); P.rect(-2.30,-2.02,.585,1.505)
    with k.at(0,YS,0,180): k.oak('z',1.); P.rect(2.02,2.30,.18,.62); k.oak('x',.95); P.rect(1.74,2.02,.38,.585)
    k.tx('carp',(.080,.195,.130),.97); P.top(-2.02,2.02,Y0,YS+.0,.60); P.top(-1.74,2.02,YS,Y1-.02,.60); P.top(2.02,2.3,9.30,Y1-.02,.60)
    # the counter is a real board: its inner edge and the ends of its mouldings are closed
    k.oak('x',1.,.24); k.box(0,Y0-.010,1.499,4.07,.030,.0508,.004); k.oak('y',1.,.24); k.box(-2.02-.010,(Y0+8.45)/2,1.499,.030,8.45-Y0+.01,.0508,.004); k.box(2.02+.010,(Y0+9.30)/2,1.499,.030,9.30-Y0+.01,.0508,.004)
    ends(k,2.3,1,9.30,[[(.060,0),(.060,.13),(.050,.155),(.040,.165),(.0,.19),(0,0)],[(0,1.36),(.014,1.365),(.02,1.385),(.045,1.42),(.075,1.445),(.085,1.47),(.085,1.505),(.105,1.505),(.118,1.512),(.118,1.538),(.105,1.55),(0,1.55)]]); ends(k,-2.3,-1,8.45,[[(0,1.36),(.014,1.365),(.02,1.385),(.045,1.42),(.075,1.445),(.085,1.47),(.085,1.505),(.105,1.505),(.118,1.512),(.118,1.538),(.105,1.55),(0,1.55)],[(.060,0),(.060,.13),(.050,.155),(.040,.165),(.0,.19),(0,0)]])
    with k.at(0,9.301,0,180): k.oak('x',1.); P.rect(-2.302,-2.02,1.495,1.55)
    with k.at(0,8.451,0,180): k.oak('x',1.); P.rect(2.02,2.302,1.495,1.55)
    for x in(-2.21,-.93,.93,2.21): k.oak('x',.95); P.top(x-.1088,x+.1088,7.0855,7.2,1.3398)      # the column heads are closed on top
    for i,(a,b) in enumerate(((-2.3,-2.02),(-2.02,-1.74),(-1.74,-1.70))):
        z=.2*(i+1); k.oak('y',1.0,.3); k.box((a+b)/2-.010,(YS+Y1)/2,z-.032,b-a+.02,Y1-YS-.004,.032 if i<2 else .034,.006); k.oak('y',.9)
        with k.at(a,(YS+Y1)/2,0,-90): P.rect(-.475,.475,z-.2,z-.032)
    k.oak('x',1.,.3); k.box(.28,Y1-.012,.566,4.04,.03,.036,.006)
    done(id,[body(k,at=(0,8.2,0))],size=2048,shelf=1024,q=80); peek(id,'close',(0,-.5,.55),2.6); peek(id,'back',(-.1,0,.5),1.35,(-.8,1.4,.8))
def witness_stand(id):
    k,P,fine,court,hall=H(1.2); q=inspect.getsource(court.witness); assert q.count('top(x0,x1,y0,y1,.30)')==1; ns=dict(vars(court)); exec(q.replace('top(x0,x1,y0,y1,.30)','top(x0+.05,x1-.05,y0+.05,7.5,.30); top(x0+.05,x1,7.5,y1,.30)'),ns); ns['witness'](); k.hi=1.
    with k.at(3.4,6.7,0): fine.beads(-.66,.66,1.028,-.004,.008,.028); fine.rosette(0,.61,.060,-.018); k.oak('x',.7); fine.plate(0,.96,.26,.052,-.014); P.letters('WITNESS',.034,0,.96,-.0195,.0015,lambda:k.vc((.16,.10,.03),.5))
    with k.at(2.7,0,0,-90): fine.beads(-8.26,-6.74,1.028,-.004,.008,.028)
    fine.corner(2.705,6.705,0,1.045,.085); fine.corner(4.095,6.705,0,1.045,.085); k.brass(.3); k.box(4.425,7.9,.128,.008,.80,.024,.002); k.box(4.105,7.9,.278,.008,.80,.024,.002)
    W_=[[(.045,0),(.045,.12),(.030,.15),(0,.165),(0,0)],[(0,1.045),(.018,1.05),(.022,1.075),(.045,1.10),(.045,1.105),(.058,1.112),(.058,1.138),(.046,1.15),(-.10,1.15),(-.112,1.138),(-.112,1.112),(-.10,1.10),(-.06,1.10),(-.06,1.045)]]
    ends(k,4.1,1,7.5,W_); ends(k,2.7,-1,8.3,W_)
    # in the game a wall stands behind it; here the back is closed
    with k.at(3.4,8.3,0,180): k.oak('x',.92); P.rect(-.70,.70,0,.30)
    with k.at(0,8.31,0,180): k.oak('x',.9); P.rect(-4.42,-4.1,0,.115,.01)
    done(id,[body(k,at=(3.4,7.5,0))],size=2048,shelf=1024,q=80); peek(id,'close',(0,-.4,.8),2.4); peek(id,'back',(0,0,.5),1.3,(.9,1.3,.9))
def jury_box(id):
    k,P,fine,court,hall=H(1.); at=[]; old=court.swivel; court.swivel=lambda x,y,z,h,*a:at.append((x,y,z)); k.solid=[[]]
    src=inspect.getsource(court.jurybox).replace('k.sweep(cap,pth)','k.sweep(cap,pth,caps=True)').replace('k.sweep(cap,[(4.98,y1,0),(x1,y1,0)][::-1])','k.sweep(cap,[(4.98,y1,0),(x1,y1,0)][::-1],caps=True)').replace('(.04,.11)][1:],pth)','(.04,.11)][1:],pth,caps=True)'); assert src.count('caps=True')==3; ns=dict(vars(court)); ns['swivel']=court.swivel; exec(src,ns); ns['jurybox'](); court.swivel=old
    k.oak('z',1.); [k.box(6.4925,y,0,.017,.082,.892,.002) for y in(0,5.75)]; k.box(6.4925,-.0625,0,.017,.047,.092,.002)
    with k.at(4.01,0,0,-90): fine.beads(-5.70,-.02,.855,-.004,.009,.032)
    with k.at(0,-.04,0): fine.beads(4.06,6.48,.855,-.004,.009,.034)
    for x,y in((4.05,0),(4.05,5.75)): fine.corner(x,y,0,.88,.115)
    with k.at(6.5,0,0,90): P.panels(0,5.75,[0,.33],8,st=.08,rl=.075,deep=.010)
    k.oak('y',1.,.3); k.box(6.488,2.875,.316,.03,5.75,.036,.006)
    c=(5.275,2.875,0); box=body(k,rot=90,at=c); chair_kit(.55)
    with k.at(*at[0],-90): armchair(k,False,'post',lod=1)
    ch=body(k,'chair',rot=90,at=c,angle=50); R=Matrix.Rotation(PI/2,4,'Z'); a0=Vector(at[0])
    ms=[Matrix.Translation(R@(Vector(a)-a0)) for a in at[1:]]; done(id,[box,ch],{1:ms},size=2048,shelf=1024,q=78); peek(id,'close',(-.3,-.5,.8),3.2); peek(id,'back',(0,0,.5),1.3,(.8,1.3,.9))
def bar_gate(id):
    k,P,fine,court,hall=H(1.3); s=inspect.getsource(court.bar).replace('P=[.62,1.97,3.32,4.67,6.42]','P=[.62,1.97]').replace('a,b=P[0],6.5','a,b=P[0],2.045').replace('y,0),(s*a+s*.07,y,0)])','y,0),(s*a+s*.07,y,0)],caps=True)'); ns=dict(vars(court)); exec(s,ns); ns['bar'](); k.oak('x',1.); [k.box(q*.2825,-1.4,.838,.424,.034,.024,.001) for q in(-1,1)]; done(id,[body(k,at=(0,-1.4,0))],size=2048,shelf=1024,q=80); peek(id,'close',(0,-.2,.7),2.6)
def pew(id):
    k,P,*_=H(1.); P.pew(0,0,2.4); done(id,[body(k,rot=180)],size=2048,shelf=1024,q=80); peek(id,'close',(-.35,-.3,.7),2.6)
def hall_bench(id):
    """the plain oak bench from the courthouse hallway, with shaped ends and a rail along the top"""
    k,P,fine,court,hall=H(1.); L=1.9
    k.oak('x',1.,.3); k.box(0,-.012,.408,L-.10,.43,.042,.010); k.box(0,-.215,.375,L-.16,.022,.045,.004); k.box(0,.05,.13,L-.16,.030,.085,.005)
    with k.at(0,.19,.50,0,0,-7): k.oak('x',1.02,.3); k.box(0,0,.02,L-.10,.026,.135,.008); k.box(0,0,.185,L-.10,.026,.135,.008); k.oak('x',.98,.28); k.box(0,-.002,.335,L-.02,.058,.034,.012); k.oak('z',.95); [k.box(x,.006,-.09,.055,.022,.42,.004) for x in(-.30,.30)]
    o=[(-.215,0),(-.135,0),(-.118,.05),(-.095,.10),(-.02,.135),(.07,.115),(.115,.05),(.135,0),(.255,0),(.262,.05),(.235,.16),(.228,.40),(.252,.62),(.283,.855),(.262,.872),(.232,.862),(.205,.70),(.180,.655),(.05,.640),(-.12,.648),(-.205,.640),(-.222,.622),(-.212,.602),(-.185,.592),(-.190,.42),(-.205,.12),(-.222,.05)]
    for s_ in(-1,1):
        with k.at(s_*(L/2-.045),0,0,-90): k.oak('z',.97,.32); k.prism([(-a_,b_) for a_,b_ in o] if 0 else [(-q[0],q[1]) for q in o],-.022,.022,.005)
    done(id,[body(k)],size=2048,shelf=1024,q=86); peek(id,'close',(-.35,-.3,.6),2.4); peek(id,'back',(0,0,.5),1.3,(.8,1.4,.8))
def chandelier(id):
    """six white globes on brass arms, from the courtroom ceiling, on a shorter rod"""
    k,P,fine,court,hall=H(1.); zb=0; sm=lambda pr,n=4:[(max(0,float(q[0])),float(q[1])) for q in smooth2(pr,n)]
    with k.blob():
        k.brass(.2); top=1.26; k.lathe(sm([(.011,top-.17),(.026,top-.155),(.060,top-.105),(.128,top-.045),(.150,top-.018)],4)+[(.153,top-.012),(.153,top),(0,top)],seg=24); k.cyl((0,0,.48),(0,0,top-.15),.0105,seg=12); k.globe(0,0,.88,.022,14,8)
        k.lathe(sm([(0,-.172),(.012,-.168),(.019,-.150),(.011,-.128)],3)+sm([(.022,-.118),(.075,-.092),(.130,-.060),(.150,-.030)],4)+sm([(.146,-.022),(.110,.004),(.055,.028),(.032,.070),(.045,.120),(.075,.160),(.055,.210),(.024,.250),(.018,.300),(.018,.360)],3)+sm([(.034,.366),(.040,.384),(.034,.402),(.018,.410)],2)+[(.013,.44),(.0105,.50)],seg=22)
        for i in range(6):
            a=i/6*TAU+PI/6; c,s_=math.cos(a),math.sin(a); pt=smooth2([(.012,.080),(.06,.045),(.13,-.022),(.22,-.070),(.31,-.078),(.40,-.045),(.458,.012),(.475,.075),(.475,.112)],3); k.brass(.2); k.tube([(c*r,s_*r,z) for r,z in pt],.0108,8,False)
            k.lathe(sm([(.009,-.030),(.013,-.018),(.030,-.004),(.050,.010)],2)+[(.054,.014),(.054,.026),(.046,.030)],c*.475,s_*.475,.112,18)
            k.lathe(sm([(.0,.0),(.010,-.004),(.014,-.014),(.010,-.024),(.004,-.030),(0,-.032)],1)[::-1],c*.262,s_*.262,-.083,8)
        k.tx('glow',(1,.90,.72),.25)
        for i in range(6): a=i/6*TAU+PI/6; r=.098; n=10; k.lathe([(r*math.sin(t),-r*math.cos(t)) for t in[.42+(PI-.42)*j/n for j in range(n)]]+[(0,r)],math.cos(a)*.475,math.sin(a)*.475,.142+r*math.cos(.42),20)
    done(id,[body(k,angle=50)],size=2048,shelf=768,q=84,view=(-.8,-1.5,.25)); peek(id,'close',(0,0,.2),2.2,(-.5,-1.5,.15)); peek(id,'arm',(-.35,-.1,.12),6,(-.5,-1.5,.4))
def smooth2(p,n=4):
    p=[Vector((float(a),float(b),0)) for a,b in p]; q=[p[0]*2-p[1],*p,p[-1]*2-p[-2]]; o=[]
    for i in range(len(p)-1):
        a,b,c,d=q[i:i+4]
        for j in range(n): t=j/n; v=.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-3*c+d-a)*t**3); o.append((v.x,v.y))
    o.append((p[-1].x,p[-1].y)); return o
def rope_posts(id):
    k,P,fine,court,hall=H(2.); a,b=(-.72,0),(.72,0)
    with k.blob():
        k.brass(.2)
        for q in(a,b): k.lathe([(0,0),(.155,0),(.160,.003),(.163,.009),(.160,.015),(.140,.024),(.095,.036),(.050,.050),(.034,.060),(.028,.072),(.022,.080),(.022,.884),(.030,.888),(.034,.894),(.034,.914),(.030,.921),(.022,.926),(.022,.934),(.032,.942),(.0385,.954),(.0405,.967),(.0385,.980),(.032,.993),(.022,1.003),(.011,1.009),(0,1.011)],q[0],q[1],0,17)
    with k.blob():
        n=26; pt=lambda t,r=0:Vector((-.66+1.32*t,0,.885-.24*(1-(2*t-1)**2)))
        # a twisted rope: three strands round each other
        for s in range(3):
            q=[]
            for i in range(n*3+1): t=i/(n*3); c=pt(t); d=(pt(min(1,t+.01))-pt(max(0,t-.01))).normalized(); u=Vector((0,1,0)); w=d.cross(u); an=t*TAU*17+s*TAU/3; q.append(c+(u*math.cos(an)+w*math.sin(an))*.0085)
            k.hi=1; k.vc((.36,.022,.036),.72); k.tube(q,.0098,5)
        k.hi=2; k.brass(.2)
        for s in(-1,1): e=pt(0 if s<0 else 1); d=(pt(.04 if s<0 else .96)-e).normalized(); k.cyl(e-d*.006,e+d*.045,.0215,.0205,12); k.tube([e-d*.004,e-d*.026+Vector((0,0,.004)),(s*.693,0,.905),(s*.688,0,.925),(s*.70,0,.930)],.0055,6); k.lathe([(.0225,0),(.031,.004),(.031,.010),(.0225,.014)],s*.72,0,.905,12)
    done(id,[body(k)]); peek(id,'close',(-.4,0,.85),3.2)
# ------------------------------------------------------------------ small things
def dial():
    p=SH.TMP+'/dial.png'
    SH._py("""
import sys,math; from PIL import Image,ImageDraw,ImageFont
o,ft=sys.argv[1:]; S=2048; im=Image.new('RGB',(S,S),(243,237,222)); d=ImageDraw.Draw(im); c=S/2; ink=(34,28,22); R=c*.965
for r,w in((R,9),(R*.925,4)): d.ellipse([c-r,c-r,c+r,c+r],outline=ink,width=w)
for i in range(60):
    a=i*math.tau/60; q=i%5==0; r0,r1=(R*.885 if q else R*.925),R; w=.016 if q else .0045; u,v=math.sin(a),-math.cos(a); x,y=v,-u
    d.polygon([(c+u*r0+x*w*c,c+v*r0+y*w*c),(c+u*r1+x*w*c,c+v*r1+y*w*c),(c+u*r1-x*w*c,c+v*r1-y*w*c),(c+u*r0-x*w*c,c+v*r0-y*w*c)],fill=ink)
f=ImageFont.truetype(ft,226)
try: f.set_variation_by_axes([600])
except Exception: pass
for i,t in enumerate(['XII','I','II','III','IIII','V','VI','VII','VIII','IX','X','XI']): a=i*math.tau/12; d.text((c+math.sin(a)*R*.715,c-math.cos(a)*R*.715),t,font=f,fill=ink,anchor='mm')
g=ImageFont.truetype(ft,100); d.text((c,c+R*.33),'Harlan County',font=g,fill=(92,80,64),anchor='mm'); im.save(o)
""",p,HOUSE+'/../fonts/EBGaramond.ttf'); return p
def wall_clock(id):
    k,P,fine,court,hall=H(2.); r=.26; court.wallclock(0,0,'a','b'); k.lathe([(0,0),(r*1.28,0)],0,0,0,28,'y'); T_={'a':10+9/60,'b':9/5.}; F=[]
    for f in k.F:
        if f[4]=='sign': continue
        if f[0] in T_: a=T_[f[0]]/12*TAU; f=list(f); f[3]=[(x*math.cos(a)+z*math.sin(a),y,-x*math.sin(a)+z*math.cos(a)) for x,y,z in f[3]]
        F.append(f)
    o=body(k,F=F); n=64; me=bpy.data.meshes.new('dial'); me.from_pydata([(math.cos(i/n*TAU)*r,-.034,math.sin(i/n*TAU)*r) for i in range(n)],[],[list(range(n))]); u=me.uv_layers.new(name='uv')
    for l in me.loops: v=me.vertices[l.vertex_index].co; u.data[l.index].uv=(.5+v.x/r*.5*.985,.5+v.z/r*.5*.985)
    m=bpy.data.materials.new('sign'); m.use_nodes=True; t=m.node_tree.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(dial()); b=m.node_tree.nodes['Principled BSDF']; m.node_tree.links.new(t.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.4; me.materials.append(m); d=bpy.data.objects.new('dial',me); bpy.context.scene.collection.objects.link(d)
    done(id,[o,d],size=1024,shelf=768,view=(-.45,-1.5,.18),boost={'sign':1.3}); peek(id,'close',(0,-.4,.6),2,(-.3,-1.5,.2))
def gavel(id):
    k,P,*_=H(1.,.30); W=lambda c=.50,g='z':(k.oak(g,1,.22),setattr(k,'c',(c*.62,c*.47,c*.40,k.c[3])))
    # the block: a turned round with a groove, felt under it
    k.vc((.03,.10,.06),.95); k.lathe([(0,0),(.052,0),(.052,.002)],seg=48); W(.52,'x'); k.lathe([(.054,.002),(.0575,.004),(.0585,.008),(.0575,.012),(.0545,.0135),(.0545,.0155),(.0565,.017),(.0565,.021),(.054,.0245),(.050,.026),(.046,.0262),(.0445,.0252),(.043,.0262)],seg=48); k.face([(math.cos(i/48*TAU)*.043,math.sin(i/48*TAU)*.043,.0262) for i in range(48)],out=(0,0,1))
    with k.at(.0,0,.0266+.0285,0,0,0):
        with k.at(0,0,0,-24):
            # the head lies along x: two striking faces, beads and a brass band
            W(.55,'x'); pr=[(0,-.0480),(.012,-.0478),(.0215,-.0462),(.0262,-.0430),(.0282,-.0385),(.0285,-.0345),(.0272,-.0312),(.0236,-.0300),(.0232,-.0288),(.0262,-.0274),(.0270,-.0256),(.0258,-.0238),(.0228,-.0226),(.0222,-.0212),(.0236,-.0190),(.0256,-.0130),(.0262,-.0076)]
            k.lathe(pr[1:],0,0,0,48,'x'); [k.face([(s_*.0478,math.cos(i/48*TAU)*.012,math.sin(i/48*TAU)*.012) for i in range(48)],out=(s_,0,0)) for s_ in(-1,1)]; k.lathe([(r,-h) for r,h in pr[1:]][::-1],0,0,0,48,'x'); k.brass(.2); k.lathe([(.0262,-.0076),(.0272,-.0070),(.0274,0),(.0272,.0070),(.0262,.0076)],0,0,0,48,'x')
            with k.at(0,0,0,0,0,104):   # the handle, toward the viewer, its end resting low
                W(.53,'z'); hp=[(.0,.0),(.0095,.020),(.0095,.029),(.0118,.0305),(.0125,.0335),(.0112,.0365),(.0078,.0385),(.0068,.045),(.0066,.060),(.0074,.085),(.0092,.110),(.0104,.128),(.0102,.140),(.0084,.151),(.0066,.157),(.0066,.160),(.0096,.1625),(.0118,.168),(.0126,.1745),(.0118,.181),(.0088,.186),(.0045,.1885),(0,.189)]; k.lathe(hp,seg=32)
    o=body(k,angle=50); bpy.context.view_layer.update(); lo=min(v.co.z for v in o.data.vertices); print('GAVEL low',lo); done(id,[o],size=1024,shelf=1024,ao_dist=.06,normal=False,view=(-1.0,-1.4,.9),q=84); peek(id,'close',(0,0,.55),2,(-.9,-1.2,.9))
def desk_lamp(id):
    k,P,*_=H(1.); k.brass(.2); s=36
    with k.blob():
        k.lathe([(0,0),(.084,0),(.0875,.003),(.0885,.0075),(.086,.012),(.078,.0145),(.075,.018),(.062,.0225),(.040,.028),(.026,.034),(.018,.042),(.0135,.052),(.0115,.062),(.0110,.078),(.0145,.084),(.0185,.092),(.0195,.100),(.0170,.109),(.0120,.116),(.0095,.124),(.0125,.129),(.0125,.133),(.0090,.139),(.0085,.18),(.0085,.284),(.0125,.289),(.0125,.294),(.0085,.299),(.0065,.306),(.010,.311),(.0085,.319),(0,.323)],seg=s)
        # the yoke that carries the shade
        for q in(-1,1): k.tube([(0,0,.291),(q*.05,0,.291),(q*.105,0,.291),(q*.128,0,.300),(q*.1375,0,.318),(q*.1375,0,.338)],.0052,10); k.lathe([(.0,-.004),(.0105,-.002),(.0125,.004),(.0105,.010),(.006,.013),(.0065,.017),(.003,.021),(0,.022)],q*.1375,0,.338,16)
    # the shade: green glass over white, with real thickness and rounded ends
    R,L,n,m=.078,.128,30,10; a0=math.radians(100)
    def ring(r,g): 
        out=[]
        prof=[(-L,r*.70)]+[(-L+.030*(1-math.cos(t*PI/2)),r*(.70+.30*math.sin(t*PI/2))) for t in(.25,.5,.75,1)]; prof=prof+[(0,r)]+[(-x,q) for x,q in prof[::-1]]
        for x,q in prof: out.append([(x*g,q*math.sin(-a0+2*a0*i/n)*1.05,.276+q*math.cos(-a0+2*a0*i/n)*.92) for i in range(n+1)])
        return out
    A,B=ring(R,1),ring(R-.0035,.985); k.vc((.012,.155,.070),.07); k.grid(A,lambda i,j:(0,0)); k.vc((.86,.90,.80),.35); k.grid(B[::-1],lambda i,j:(0,0)); k.vc((.02,.20,.09),.1)
    for e in(0,-1): k.grid([A[e],B[e]],lambda i,j:(0,0))
    for j in(0,-1): k.grid([[q[j] for q in A],[q[j] for q in B]],lambda i,j:(0,0))
    k.vc((.012,.155,.070),.07)
    for e,s_ in((0,-1),(-1,1)): c=(A[e][0][0],0,.276); k.face([A[e][i] for i in range(n+1)],out=(s_,0,0))
    k.brass(.2); 
    for q in(-1,1): k.cyl((q*.122,0,.334),(q*.1375,0,.334),.0045,seg=10)
    k.tx('glow',(1,.88,.62),.4); k.lathe([(0,-.07),(.012,-.068),(.014,-.06),(.014,.06),(.012,.068),(0,.07)],0,0,.302,14,'x')
    k.brass(.25); [k.globe(.030,-.018,.268-i*.0062,.0024,6,4) for i in range(16)]; k.globe(.030,-.018,.166,.0055,10,6); k.vc((.30,.17,.06),.95)
    done(id,[body(k,angle=45)],size=1024,shelf=768,ao_dist=.12,view=(-.8,-1.5,.35)); peek(id,'close',(0,0,.7),1.8,(-.7,-1.5,.15))
ITEMS={'court-judges-chair':judges_chair,'court-jury-chair':jury_chair,'court-counsel-chair':counsel_chair,'court-gavel':gavel,'court-desk-lamp':desk_lamp,'court-counsel-table':counsel_table,'court-lectern':lectern,'court-clerks-desk':clerks_desk,'court-reporters-desk':reporters,'court-judges-bench':judges_bench,'court-witness-stand':witness_stand,'court-jury-box':jury_box,'court-bar-gate':bar_gate,'court-gallery-pew':pew,'court-hall-bench':hall_bench,'court-chandelier':chandelier,'court-rope-posts':rope_posts,'court-wall-clock':wall_clock}
if __name__=='__main__': run(ITEMS,os.environ.get('TAG','court'))
