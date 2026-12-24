import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from s_lib import *; from s_lib import _py; import random
from s_4 import mats; from s_8 import unit,W,D,lz,shade
# ---- World 2's shelves of books, records, cups and plates, and folded clothes. Every printed face uses one sheet of pictures (s_15_art.py) that fills the top half of the piece's picture, so titles stay sharp
SW,SH=2048,1008
import shelf,subprocess,json; HERE=shelf.HERE
def art(n): subprocess.run(['python',HERE+'/s_15_art.py',TMP,n],check=True); return TMP+'/sheet_%s.png'%n
class Sheet:
    """flat faces cut out of one picture; rect = (x,y,w,h) in its pixels, y from the top"""
    def __init__(s,name,rough): s.n=name; s.r=rough; s.v=[]; s.f=[]; s.u=[]; s.sm=[]
    def poly(s,P,U,toward,smooth=False):
        P=[Vector(p) for p in P]; U=list(U); n=Vector((0,0,0)); c=sum(P,Vector())/len(P)
        for i in range(1,len(P)-1): n+=(P[i]-P[0]).cross(P[i+1]-P[0])
        if n.dot(Vector(toward)-c)<0: P.reverse(); U.reverse()
        i0=len(s.v); s.v+=[tuple(p) for p in P]; s.f.append(list(range(i0,i0+len(P)))); s.u+=[(x/SW,1-y/SH) for x,y in U]; s.sm.append(smooth)
    def quad(s,P,r,toward,rot=0):
        """P: bottom left, bottom right, top right, top left as you look at it; rot=1: a spine lying on its side"""
        x,y,w,h=r; x+=1; y+=1; w-=2; h-=2; s.poly(P,[(x,y+h),(x+w,y+h),(x+w,y),(x,y)] if not rot else [(x,y),(x,y+h),(x+w,y+h),(x+w,y)],toward)
    def disc(s,M,R,cx,cy,rp,n=24):
        """M puts it in place; it faces -Y"""
        A=[(math.cos(i/n*math.tau),math.sin(i/n*math.tau)) for i in range(n)]; c=M@Vector((0,-9,0)); s.poly([M@Vector((a*R,0,b*R)) for a,b in A],[(cx+a*rp,cy-b*rp) for a,b in A],c)
    def build(s):
        me=bpy.data.meshes.new('sheet'); me.from_pydata(s.v,[],s.f); u=me.uv_layers.new(name='uv')
        for i,p in enumerate(me.polygons):
            p.use_smooth=s.sm[i]
            for li in p.loop_indices: u.data[li].uv=s.u[me.loops[li].vertex_index]
        me.materials.append(pic('sheet_'+s.n,TMP+'/sheet_%s.png'%s.n,s.r)); o=bpy.data.objects.new('sheet',me); bpy.context.scene.collection.objects.link(o); return o
T4=lambda x,y,z,rz=0,ry=0,rx=0:Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(rz),4,'Z')@Matrix.Rotation(math.radians(ry),4,'Y')@Matrix.Rotation(math.radians(rx),4,'X')
lin=lambda c,k=1:tuple(min(1,((v/255+.055)/1.055)**2.4*k) for v in c)
def wood_back(): wood('oakb',(.30,.19,.10),.6,'z',.6,1,.25)
def pipe(k,pts,rx,ry=None,seg=8,side=(0,1,0),ends=True):
    """one unbroken pipe through the points; rx across the bend, ry along 'side'"""
    ry=ry or rx; P=[Vector(p) for p in pts]; u=Vector(side); rings=[]
    for i,p in enumerate(P):
        d=((P[min(i+1,len(P)-1)]-p).normalized() if i<len(P)-1 else Vector())+((p-P[i-1]).normalized() if i else Vector()); d.normalize(); w=u-d*u.dot(d); w.normalize(); v=d.cross(w); rings.append([p+v*math.cos(a)*rx+w*math.sin(a)*ry for a in [j/seg*math.tau for j in range(seg)]])
    for i,(a,b) in enumerate(zip(rings,rings[1:])): c=(P[i]+P[i+1])/2; [k.poly([a[j],a[(j+1)%seg],b[(j+1)%seg],b[j]],away=c,smooth=True) for j in range(seg)]
    if ends: k.poly(rings[0],away=P[1]); k.poly(rings[-1],away=P[-2])
def round_(P,n=3):
    """cut the corners of a path, twice"""
    P=[Vector(p) for p in P]
    for _ in range(n): P=[P[0]]+[q for a,b in zip(P,P[1:]) for q in (a.lerp(b,.25),a.lerp(b,.75))][1:-1]+[P[-1]]
    return P
def shut(k,H): k.tex('oakb'); k.box(0,D/2-.018,H-.062,W-.08,.010,.028)   # closes the slit between the back and the top board
def label(k,s,x,z,r,w=.15,h=.030):
    """a card in a small brass holder on the edge of a board"""
    y=-D/2+.014; k.set((.72,.50,.20),.32,1); k.box(x,y-.0025,z-h/2-.012-.003,w+.010,.005,h+.006,b=.001); s.quad([(x-w/2,y-.0056,z-h/2-.012),(x+w/2,y-.0056,z-h/2-.012),(x+w/2,y-.0056,z+h/2-.012),(x-w/2,y-.0056,z+h/2-.012)],r,(x,-9,z))
# ---- books
def book(k,s,M,t,h,d,i,col,rot=0):
    """spine at the front, bottom left front corner at M; rot=1 lies on its side (t up, h across)"""
    q=lambda x,y,z:M@Vector((x,y,z) if not rot else (z,y,x)); c=q(t/2,d/2,h/2); pg=.004; far=lambda x,y,z:c+(q(x,y,z)-q(0,0,0))*90
    s.quad([q(0,0,0),q(t,0,0),q(t,0,h),q(0,0,h)] if not rot else [q(0,0,0),q(0,0,h),q(t,0,h),q(t,0,0)],(i*64,0,64,480),far(0,-1,0),rot)
    k.set(col,.55); k.poly([q(0,0,0),q(0,d,0),q(0,d,h),q(0,0,h)],toward=far(-1,0,0)); k.poly([q(t,0,0),q(t,d,0),q(t,d,h),q(t,0,h)],toward=far(1,0,0)); k.poly([q(0,0,h),q(t,0,h),q(t,.010,h),q(0,.010,h)],toward=far(0,0,1)); [k.poly([q(a,.010,h),q(b,.010,h),q(b,d,h),q(a,d,h)],toward=far(0,0,1)) for a,b in ((0,.0025),(t-.0025,t))]
    k.set((.72,.66,.52),.9); k.poly([q(.0025,.010,h-pg),q(t-.0025,.010,h-pg),q(t-.0025,d,h-pg),q(.0025,d,h-pg)],toward=far(0,0,1)); 
BAG=[]
def pick_(r):
    if not BAG: q=list(range(32)); r.shuffle(q); BAG.extend(q)
    return BAG.pop()
def run_books(k,s,r,x0,x1,y,z,hm,cs,lean=False):
    x=x0
    while True:
        t=r.uniform(.024,.043)
        if x+t>x1-(.080 if lean else 0): break
        i=pick_(r); h=hm*r.uniform(.78,1); d=r.uniform(.16,.20); book(k,s,T4(x,y+r.uniform(-.006,.006),z),t-.0012,h,d,i,lin(cs[i],r.uniform(.8,1))); x+=t
    if lean: i=pick_(r); t=.030; h=hm*.86; a=11; book(k,s,T4(x+math.sin(math.radians(a))*h+.002,y,z,0,-a),t,h,.18,i,lin(cs[i]))
def face_book(k,s,x,y,z,i,cc,w=.150,h=.226,back=9,n=1):
    """standing with its cover to you, leaning back a little; n = how many copies behind it"""
    for j in range(n)[::-1]:
        t=.022; M=T4(x+j*.004,y+j*.030,z,0,0,-back); q=lambda a,b,c:M@Vector((a,b,c)); c=lin(cc[i]); F=lambda a,b,e:M@Vector((a*9,b*9,h/2+e*9)); X=w/2
        s.quad([q(-X,0,0),q(X,0,0),q(X,0,h),q(-X,0,h)],(i%12*170+(1 if i%12 else 0),484+i//12*262,169,256),F(0,-1,0)); k.set(c,.5); k.poly([q(-X,0,0),q(-X,t,0),q(-X,t,h),q(-X,0,h)],toward=F(-1,0,0)); k.poly([q(-X,t,0),q(X,t,0),q(X,t,h),q(-X,t,h)],toward=F(0,1,0))
        k.poly([q(-X,0,h),q(X,0,h),q(X,.0025,h),q(-X,.0025,h)],toward=F(0,0,1)); k.poly([q(X,0,0),q(X,.0025,0),q(X,.0025,h),q(X,0,h)],toward=F(1,0,0)); k.set((.74,.68,.54),.9); k.poly([q(-X,.0025,h-.003),q(X-.003,.0025,h-.003),q(X-.003,t,h-.003),q(-X,t,h-.003)],toward=F(0,0,1)); k.poly([q(X-.003,.0025,0),q(X-.003,t,0),q(X-.003,t,h-.003),q(X-.003,.0025,h-.003)],toward=F(1,0,0))
def shelf_books(id):
    art('books'); C=json.load(open(TMP+'/sheet_books.json')); mats(); k=K(id); s=Sheet('books',.62); r=random.Random(21); rows=(.12,.46,.80,1.14,1.48); x0,x1=unit(k,rows,1.84); shut(k,1.84); y=-.125
    P=(('S.34','F0','F10','L'),('F6','S.40','F13','F8'),('F4','F16','S.30','H'),('S.44','F7','F19'),('F2','F18','S.26','F21'))
    for z,p in zip(rows,P):
        fixed=sum(.172 if q[0]=='F' else .25 if q=='H' else 0 for q in p); free=[q for q in p if q[0] in 'SL']; w=(x1-x0-fixed)/len(free); x=x0
        for q in p:
            if q[0]=='F': face_book(k,s,x+.086,y-.012,z,int(q[1:]),C['cover'],n=3 if r.random()<.6 else 2); x+=.172
            elif q=='H':
                zz=z; 
                for j in range(5): i=pick_(r); t=r.uniform(.028,.042); h=.24*r.uniform(.86,1); book(k,s,T4(x+(.25-h)/2+r.uniform(-.006,.006),y+r.uniform(-.006,.004),zz,r.uniform(-2,2)),t,h,.17,i,lin(C['spine'][i]),1); zz+=t+.0004
                x+=.25
            else: run_books(k,s,r,x+.004,x+w-.004,y,z,.262,C['spine'],q=='L' or len(q)>3 and p.index(q)==len(p)-1); x+=w
    wood_back(); finish(id,[k.build(),s.build()],size=2048,shelf=640,shared='sheet_',view=(-.55,-1.6,.30))
# ---- records
def sleeves(k,s,r,x0,x1,y,z,C):
    """packed upright, edges to the front"""
    x=x0; S=.312; n=0
    while x<x1-.005:
        t=r.uniform(.0036,.0052); c=r.choice(C) if r.random()<.62 else r.choice(((226,218,200),(24,24,26),(150,140,122))); y0=y+r.uniform(-.004,.005); h=S-r.uniform(0,.003); k.set(lin(c,r.uniform(.7,1)),.6); a,b=x,x+t*.86; k.poly([(a,y0,z),(b,y0,z),(b,y0,z+h),(a,y0,z+h)],toward=(x,-9,z)); k.poly([(a,y0,z+h),(b,y0,z+h),(b,y0+.30,z+h),(a,y0+.30,z+h)],toward=(x,y,z+9)); n+=1
        if n%26==14: k.set((.84,.79,.66),.8); k.box(x+t,y0-.003,z,.0014,.05,S+.010)
        x+=t
    k.set((.10,.09,.08),.8); k.poly([(x0,y+.004,z),(x0,y+.30,z),(x0,y+.30,z+S*.98),(x0,y+.004,z+S*.98)],toward=(-9,y,z)); k.poly([(x1,y+.004,z),(x1,y+.30,z),(x1,y+.30,z+S*.98),(x1,y+.004,z+S*.98)],toward=(9,y,z)); k.poly([(x0,y+.006,z),(x1,y+.006,z),(x1,y+.006,z+S*.985),(x0,y+.006,z+S*.985)],toward=(x0,-9,z))
def sleeve(k,s,x,y,z,i,C,back=9,n=3,disc=False,r=None):
    S=.312
    if disc: M=T4(x+.012,y+.0045,z,0,0,-back)@Matrix.Translation((0,0,S*.5+.082)); s.disc(M,.150,162,844,159,32); s.disc(<email>((0,.002,0))@Matrix.Rotation(math.pi,4,'Z'),.150,162,844,159,24)
    for j in range(n)[::-1]:
        M=T4(x+j*.003*(-1)**j,y+j*.011,z,0,0,-back); q=lambda a,b,c:M@Vector((a,b,c)); F=lambda a,b,e:M@Vector((a*9,b*9,e*9)); X=S/2; ii=(i+j*5)%12; c=lin(C[ii]); s.quad([q(-X,0,0),q(X,0,0),q(X,0,S),q(-X,0,S)],(ii%6*340,ii//6*340,338,338),F(0,-1,0)); k.set(c,.6); t=.0035; k.poly([q(-X,0,S),q(X,0,S),q(X,t,S),q(-X,t,S)],toward=F(0,0,1)); [k.poly([q(a*X,0,0),q(a*X,t,0),q(a*X,t,S),q(a*X,0,S)],toward=F(a,0,.02)) for a in (-1,1)]; k.poly([q(-X,t,0),q(X,t,0),q(X,t,S),q(-X,t,S)],toward=F(0,1,0))
def shelf_records(id):
    art('records'); C=json.load(open(TMP+'/sheet_records.json')); mats(); k=K(id); s=Sheet('records',.5); r=random.Random(5); rows=(.12,.55,.98,1.41); x0,x1=unit(k,rows,1.86); shut(k,1.86); y=-.150; k.tex('oak_x')
    P=((('S',.48),('F',7),('F',10)),(('F',2),('S',.48),('F',4)),(('F',0),('F',8),('S',.48)),(('S',.13),('F',11),('F',1),('F',3)))
    for (z,p),lb in zip(zip(rows,P),((1,2),(4,6),(3,7),(0,5))):
        x=x0; g=(x1-x0-sum(q[1] if q[0]=='S' else .322 for q in p))/max(1,len(p)-1)
        for j,q in enumerate(p):
            if q[0]=='S': sleeves(k,s,r,x+.004,x+q[1]-.004,y,z,C); k.tex('oak_z'); [k.box(xx,y+.155,z,.010,.30,.30,b=.002) for xx in ([x+q[1]+.002] if j==0 else [x-.002] if j==len(p)-1 else [x-.002,x+q[1]+.002])]; x+=q[1]+g
            else: sleeve(k,s,x+.161,y+.006,z,q[1],C,disc=(q[1] in(4,0,1)),r=r); x+=.322+g
        # a low lip keeps the front ones from sliding off
        k.tex('oak_x'); k.box(0,-D/2+.016,z,W-.08,.010,.020,b=.002); [label(k,s,sx*.30,z,(350+a%4*220,700+a//4*70,210,60),.105) for sx,a in zip((-1,1),lb)]
    wood_back(); finish(id,[k.build(),s.build()],size=2048,shelf=640,shared='sheet_',view=(-.55,-1.6,.30))
# ---- cups and plates
GZ=[(.80,.75,.64),(.10,.23,.40),(.62,.20,.07),(.20,.36,.33),(.70,.46,.14),(.055,.075,.13),(.15,.25,.14)]
HN=round_([(.95,.80,0),(1.62,.93,0),(1.80,.52,0),(1.45,.22,0),(.88,.20,0)],1)
def cup(k,x,y,z,c,rz=0,s=1,inn=None,sau=None,R=.041,H=.086,g=12):
    with k.at(x,y,z,rz=rz,sc=s):
        z0=0
        if sau: k.set(sau,.16); k.lathe([(.030,0),(.070,.014),(.069,.017),(.030,.008)],0,0,0,16); z0=.008
        k.set(c,.16); k.lathe([(R*.68,z0),(R*.95,z0+H*.35),(R,z0+H*.7),(R*1.02,z0+H)],0,0,0,g); k.set(inn or (.80,.76,.66),.16); k.lathe([(R*1.02,z0+H),(R*.93,z0+H-.002),(R*.88,z0+H*.35),(0,z0+H*.16)],0,0,0,g); k.set(c,.16); pipe(k,[(R*a,0,z0+H*b) for a,b in [(q.x,q.y) for q in HN]],.0050,.0075,5,ends=False)
def stack_plates(k,x,y,z,n,c,R=.125,r=None):
    h=.0125
    for i in range(n): k.set(shade(c,r,.07),.16); q=R*(1-.004*(i%2)); zz=z+i*h; k.lathe([(q*.72 if i else q*.56,zz-z+.002),(q*.99,zz-z+.0140),(q*.975,zz-z+.0175)],x,y,z,18)
    t=n*h; k.lathe([(R*.975,t+.0050),(R*.66,t-.0010),(R*.60,t-.0045),(0,t-.0045)],x,y,z,18)
def bowl(k,x,y,z,R,H,c,inn,n=1,step=.022,r=None):
    for i in range(n):
        zz=i*step; k.set(shade(c,r,.08),.16); k.lathe([(R*.45,zz),(R*.80,zz+H*.45),(R*.97,zz+H*.85),(R,zz+H)] if i==0 else [(R*.95,zz+H*.76),(R,zz+H)],x,y,z,14)
        if i<n-1: k.lathe([(R,zz+H),(R*.95,zz+H-.001)],x,y,z,14)
    zz=(n-1)*step; k.set(inn,.16); k.lathe([(R,zz+H),(R*.955,zz+H-.002),(R*.80,zz+H*.5),(R*.45,zz+H*.16),(0,zz+H*.10)],x,y,z,14)
def jug(k,x,y,z,c,rz=0):
    with k.at(x,y,z,rz=rz):
        k.set((.66,.52,.36),.6); k.lathe([(.050,0),(.054,.006),(.070,.045)],0,0,0,14); k.set(c,.16); k.lathe([(.070,.045),(.076,.090),(.064,.150),(.052,.185),(.057,.215)],0,0,0,14); k.set((.72,.68,.58),.16); k.lathe([(.057,.215),(.052,.213),(.046,.18),(0,.16)],0,0,0,14); k.set(c,.16); pipe(k,round_([(.052,0,.200),(.110,0,.212),(.124,0,.150),(.108,0,.100),(.070,0,.080)],1),.0060,.0100,6,ends=False); k.poly([(-.050,-.020,.214),(-.050,.020,.214),(-.080,0,.222)],toward=(0,0,9)); k.poly([(-.052,-.022,.212),(-.080,0,.220),(-.056,-.0,.175)],toward=(-9,-9,0)); k.poly([(-.052,.022,.212),(-.080,0,.220),(-.056,0,.175)],toward=(-9,9,0))
def shelf_cups(id):
    art('plates'); mats(); k=K(id); s=Sheet('plates',.15); r=random.Random(12); rows=(.12,.52,.90,1.28); H=1.70; x0,x1=unit(k,rows,H); shut(k,H); cr=(.76,.71,.60)
    # bottom: mixing bowls and jugs
    z=rows[0]; bowl(k,-.40,-.01,z,.135,.115,(.62,.42,.22),cr,2,.030,r); bowl(k,-.40,-.01,z+.055,.112,.095,(.10,.23,.40),cr,1,.03,r); jug(k,-.155,-.02,z,GZ[1],-20); jug(k,.045,.03,z,GZ[4],200); bowl(k,.34,-.005,z,.150,.125,cr,(.62,.20,.07),1,.03,r); [cup(k,.185+i*.0,-.095+i*.1,z,GZ[2],-70,.95) for i in range(1)]
    # plates standing in a peg rack, their faces to you
    z=rows[1]; k.tex('oak_x'); [k.box(0,yy,z,x1-x0-.01,.022,.018,b=.003) for yy in (-.085,.045)]; k.box(0,.045,z+.060,x1-x0-.01,.016,.016,b=.003); k.tex('oak_y')
    for i,a in enumerate((0,3,1,7)):
        x=x0+.145+i*.2765; R=.1330; k.tex('oak_z'); [k.cyl((x+q*.088,.045,z+.015),(x+q*.088,.045,z+.140),.0055,seg=6) for q in (-1,1)]
        for j,(b,dy) in enumerate(((a,0),((a+2)%8,.024))):
            M=T4(x+(.0 if j==0 else .012),-.082+dy,z+.018,0,0,-12)@Matrix.Translation((0,0,R)); s.disc(<email>((0,.006,0)),R*.985,b%4*506+254,b//4*504+252,247,24); c=lin([(44,84,132),(202,112,60),(62,96,58),(28,42,74),(120,92,62),(176,74,36),(128,164,158),(200,148,48)][b]); 
            k.set(c,.16); n=24; A=[(math.cos(t),math.sin(t)) for t in [e/n*math.tau for e in range(n+1)]]; q=lambda R_,yy,a_:M@Vector((a_[0]*R_,yy,a_[1]*R_)); C_=M@Vector((0,.03,0))
            for u,v in zip(A,A[1:]): k.poly([q(R*.985,.006,u),q(R*.985,.006,v),q(R,.008,v),q(R,.008,u)],toward=q(R*2,-.2,u),smooth=True); k.set((.76,.71,.60),.2) ; k.poly([q(R,.008,u),q(R,.008,v),q(R*.60,.021,v),q(R*.60,.021,u)],toward=q(R,9,u),smooth=True); k.set(c,.16)
    # stacks
    z=rows[2]; stack_plates(k,-.41,0,z,9,cr,.130,r); stack_plates(k,-.135,0,z,6,GZ[3],.125,r); stack_plates(k,-.135,0,z+.076,5,cr,.100,r); bowl(k,.135,0,z,.085,.066,GZ[1],cr,5,.024,r); bowl(k,.325,-.06,z,.066,.055,GZ[2],cr,4,.021,r); bowl(k,.325,.085,z,.066,.055,GZ[4],cr,3,.021,r); bowl(k,.475,-.0,z,.066,.055,cr,GZ[5],4,.021,r)
    # cups on saucers, and mugs behind
    z=rows[3]
    for i in range(6): cup(k,x0+.105+i*.182,-.085,z,GZ[(i*2+1)%7],r.uniform(-50,10),1,None,GZ[(i*2+1)%7])
    for i in range(7): cup(k,x0+.085+i*.158,.060,z,GZ[(i*3)%7] if i%3 else cr,r.uniform(-60,30),1.12,g=8)
    # mugs on hooks under the top
    for i in range(6):
        x=x0+.10+i*.184; k.set((.70,.48,.18),.28,1); k.tube([(x,-.02,H-.035),(x,-.02,H-.062),(x,-.036,H-.076),(x,-.050,H-.064)],.0024,5)
        with k.at(x,-.036,H-.076,ry=-102 if i%2 else -78): k.stack.append(k.stack[-1]@Matrix.Translation((-.0610,0,-.047))); cup(k,0,0,0,GZ[(i*3+2)%7],0,.95,g=10); k.stack.pop()
    wood_back(); finish(id,[k.build(),s.build()],size=2048,shelf=640,shared='sheet_',view=(-.55,-1.6,.30))
# ---- folded clothes
def fold(s,x,y,z,w,d,h,i,r,nx=4):
    """one folded thing: a soft roll at the front, layers showing at the sides"""
    X0,Y0=i%4*512,i//4*252; n=5; prof=[(d/2,h*.93),(d*.12,h),(-d*.28,h)]+[(-d/2+h*.5-math.sin(a)*h*.5,h*.5+math.cos(a)*h*.5) for a in [j/n*math.pi for j in range(n+1)]]+[(d*.1,0)]
    L=[0]
    for (a,b),(e,f) in zip(prof,prof[1:]): L.append(L[-1]+math.hypot(e-a,f-b))
    sd=r.uniform(0,9); sk=r.uniform(-.004,.004); P=[]
    for j in range(nx+1):
        u=j/nx; e=(abs(2*u-1))**4; q=[]
        for (a,b) in prof: v=nz(u*2.2+sd,a*9,b*20)*.006*min(1,h/.05); q.append(Vector((x+(u-.5)*w*(1-.012*(b/h-.5)**2)+sk*(a/d),y+a*(1-.02*e)+v,z+b*(1-.10*e*(b>h*.5))+(abs(v)*.4 if b>h*.5 else 0))))
        P.append(q)
    m=len(prof); U=lambda j,l:(X0+3+j/nx*410,Y0+3+min(1,L[l]/L[-2])*243)
    for j in range(nx):
        for l in range(m-1): c=(P[j][l]+P[j+1][l+1])/2; s.poly([P[j][l],P[j+1][l],P[j+1][l+1],P[j][l+1]],[U(j,l),U(j+1,l),U(j+1,l+1),U(j,l+1)],c+(c-Vector((c.x,y+max(-d/2+h*.5,min(d/2,c.y-y)),z+h/2)))*40,smooth=True)
    for q,sg in ((P[0],-1),(P[-1],1)): s.poly([p for p in q],[(X0+421+(prof[l][0]/d+.5)*86,Y0+246-prof[l][1]/h*240) for l in range(m)],Vector((sg*99,y,z+h/2)))
def collar(k,x,y,z,c,rn):
    """shirt collar and buttons on the top one, towards you"""
    k.set(c,.85); yy=y-.050; [k.poly([(x+a*.002,yy-.036,z+.016),(x+a*.052,yy-.020,z+.012),(x+a*.058,yy+.022,z+.013),(x+a*.036,yy+.040,z+.016),(x+a*.016,yy+.004,z+.018)],toward=(x,y-2,z+9)) for a in (-1,1)]; k.poly([(x-.036,yy+.040,z+.016),(x-.016,yy+.004,z+.018),(x+.016,yy+.004,z+.018),(x+.036,yy+.040,z+.016),(x+.020,yy+.056,z+.016),(x-.020,yy+.056,z+.016)],toward=(x,y,z+9))
    k.set(tuple(v*.35 for v in c),.9); k.poly([(x-.024,yy+.036,z+.0176),(x,yy+.012,z+.0186),(x+.024,yy+.036,z+.0176),(x,yy+.050,z+.0172)],toward=(x,y,z+9)); k.set(c,.85)
    for a in (-1,1): k.poly([(x+a*.052,yy-.020,z+.012),(x+a*.058,yy+.022,z+.013),(x+a*.060,yy+.022,z+.0),(x+a*.054,yy-.022,z+.0)],toward=(x+a*9,y,z)); k.poly([(x+a*.002,yy-.036,z+.016),(x+a*.052,yy-.020,z+.012),(x+a*.054,yy-.022,z),(x+a*.002,yy-.040,z)],toward=(x,-9,z))
    k.set((.86,.84,.78),.3); [k.lathe([(.0045,0),(.004,.0018),(0,.0018)],x,yy-.050-j*.034,z+.0005,8) for j in range(1)]
def shelf_folded(id):
    art('cloth'); mats(); k=K(id); s=Sheet('cloth',.93); r=random.Random(8); rows=(.12,.48,.86,1.24); x0,x1=unit(k,rows,1.62); shut(k,1.62); C=json.load(open(TMP+'/sheet_cloth.json'))['rgb']
    S=((0,.044,(5,4,6),(0,1,2)),(3,.062,(3,4,3),(3,4,5,6,7)),(8,.036,(6,5,7),(8,9,10,11)),(12,.034,(5,6,5),(12,13,14,15)))
    for z,(b,h,N_,pal) in zip(rows,S):
        for j,n in enumerate(N_):
            x=(j-1)*.362; zz=z; i0=r.randrange(len(pal))
            for q in range(n): i=pal[(i0+j+(q//2 if b in(0,8) else q))%len(pal)]; hh=h*r.uniform(.93,1.06); fold(s,x+r.uniform(-.005,.005),-.012+r.uniform(-.006,.006),zz,.300*r.uniform(.985,1.01),.255,hh,i,r); zz+=hh*.955
            if b==12: collar(k,x,-.03,zz-.001,lin(C[i]),r)
    wood_back(); finish(id,[k.build(),s.build()],size=2048,shelf=640,shared='sheet_',view=(-.55,-1.6,.30))
IT={'shelf-of-books':shelf_books,'shelf-of-records':shelf_records,'shelf-of-cups-and-plates':shelf_cups,'shelf-of-folded-clothes':shelf_folded}
if __name__=='__main__': run(IT)
