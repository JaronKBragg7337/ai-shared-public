# The outside of The Mall, drawn after mall_shops.py and in place of its old version: the parking lot, the yard behind Summit Motors, Main Street, the trail.
# Where things stand is decided in outside/o_layout.py. Cars, trees and bushes are not part of this mesh: they are listed in core/yard.json and drawn by site/mall/js/yard.js,
# but they stand here while the light is worked out, so their shadows lie on the ground.
sys.path.insert(0,HERE+'/outside'); import importlib; import o_layout as OL; importlib.reload(OL)
TILE.update(apron=3.0,lot=2.5,bank=3.0,street=2.5,trail=3.0); OLAMP=[]; vn_,fbm_=OL.vn,OL.fbm
KERB=(1.12,1.10,1.06)
def olamp(x,y,z,sx,sy,w,c=(1,.93,.80),shape=False): lamp(x,y,z,sx,sy,w,c,shape=shape); p=P3(x,y,z); OLAMP.append((p.x,p.y,p.z,w))
def sheet(mat,rows,uv=None,flip=False):
    """a soft surface through rows of points; uv(i,j) may carry how dirty the snow is"""
    B.tex(mat); up=lambda q:(*((Vector(q[0])+Vector(q[2]))/2)[:2],999)
    for i in range(len(rows)-1):
        for j in range(len(rows[0])-1):
            q=[rows[i][j],rows[i][j+1],rows[i+1][j+1],rows[i+1][j]]
            if (Vector(q[0])-Vector(q[2])).length<1e-4: continue
            B.poly(q,uv=[uv(a,b) for a,b in((i,j),(i,j+1),(i+1,j+1),(i+1,j))] if uv else [(0,0)]*4,toward=up(q),smooth=True)
def along(pts,step):
    """evenly spaced places on a line of points, with the way to the left of it"""
    P=[Vector(p) for p in pts]; L=[(b-a).length for a,b in zip(P,P[1:])]; T=sum(L); n=max(2,round(T/step)); out=[]
    for i in range(n+1):
        s=T*i/n; k=0
        while k<len(L)-1 and s>L[k]: s-=L[k]; k+=1
        d=(P[k+1]-P[k]).normalized(); q=P[k]+(P[k+1]-P[k])*min(1,s/L[k])
        if 0<k and s<.01: d=((P[k+1]-P[k]).normalized()+(P[k]-P[k-1]).normalized()).normalized()
        out.append((q,Vector((-d.y,d.x)),T*i/n))
    return out
def berm(pts,h=.55,w=2.0,z=-.05,seed=0,dirt=1.,step=1.15,ends=True,back=-.10):
    """a bank of plowed snow. It starts on the line and goes to its left"""
    A_=along(pts,step); PR=((-.12,-.035,1.),(.10,.20,.95),(.30,.62,.62),(.48,1.,.30),(.72,.72,.08),(1.0,0,0)); rows=[]; n=len(A_)
    for i,(p,l,s) in enumerate(A_):
        e=min(1,min(i,n-1-i)/2.2) if ends else 1; k=h*(.55+.85*fbm_(s*.33,seed*7.1,seed))*(.12+.88*e); q=[]
        for j,(o,t,_) in enumerate(PR): ww=w*(.82+.36*vn_(s*.45,seed*3.3+j*.2,2)); jt=(.16 if j in(0,1) else .07)*(vn_(s*1.3,j*5.7,seed+3)-.5)*w*.5; r=p+l*(o*ww+jt); bump=.13*h*(vn_(s*1.7+j,j*3.1,seed+5)-.5)*2 if 0<j<5 else 0; q.append((r.x,r.y,z+k*t+bump*e if j<5 else back))
        rows.append(q)
    sheet('bank',rows,lambda i,j:(PR[j][2]*dirt,.5))
def mound(x0,y0,x1,y1,h,z,seed=0,nx=6,ny=4,dirt=.35,edge=.45):
    rows=[]
    for i in range(nx+1):
        r=[]
        for j in range(ny+1):
            u,v=i/nx,j/ny; x,y=x0+(x1-x0)*u,y0+(y1-y0)*v; ro=min(.62,(x1-x0)/2-.01,(y1-y0)/2-.01); a_,b_=max(x0+ro,min(x1-ro,x)),max(y0+ro,min(y1-ro,y)); d_=math.hypot(x-a_,y-b_)      # round the corners like the kerb
            if d_>ro: x,y=a_+(x-a_)*ro/d_,b_+(y-b_)*ro/d_
            e=OL.sm(0,edge,min(u,1-u)*(x1-x0))*OL.sm(0,edge,min(v,1-v)*(y1-y0)); r.append((x,y,z+h*e*(.55+.9*fbm_(x*.8,y*.8,seed))+(0 if e else -.015)))
        rows.append(r)
    sheet('bank',rows,lambda i,j:(dirt*(1 if i in(0,nx) or j in(0,ny) else .25),.5))
def heap(cx,cy,a,b,H,seed,nx=16,ny=30,peaks=7):
    """what the plow pushes into a corner: load after load dumped against each other, with blocks in it"""
    R=random.Random(seed); PK=[((R.uniform(-.35,.30)),(-1+2*(i+.5)/peaks)*.80+R.uniform(-.06,.06),R.uniform(.45,1.),R.uniform(.55,.95)) for i in range(peaks)]; rows=[]
    for i in range(ny+1):
        r=[]
        for j in range(nx+1):
            u,v=j/nx*2-1,i/ny*2-1; x=cx+u*a*1.12; y=cy+v*b*1.06; q=math.hypot(u*1.12,v*1.06)*(1+.62*(fbm_(x*.55,y*.55,seed)-.5)+.16*(vn_(x*1.9,y*1.9,seed+3)-.5)); e=OL.sm(1.0,.62,q); h=1-math.prod(1-.86*p[2]*math.exp(-2.6*((u-p[0])**2+((v-p[1])*b/a/(p[3]*1.25))**2)) for p in PK); h=(.16+.84*h)*e; k=abs(vn_(x*1.25,y*1.25,seed+4)-.5)*2; k2=vn_(x*2.6,y*2.6,seed+9)-.5
            r.append((x+.20*(vn_(x*2,y*2,seed+6)-.5),y+.20*(vn_(x*2,y*2,seed+7)-.5),-.09+(H*h*(.80+.4*fbm_(x*.5,y*.5,seed+2))+e*(.62*(k-.40)+.34*k2)*min(1,.35+h) if e else 0)))
        rows.append(r)
    sheet('bank',rows,lambda i,j:(1.-.72*OL.sm(.10,.62,rows[i][j][2]/H),.5))
    for _ in range(int(14+b*2.6)):      # loose lumps round the foot of it
        t=R.random()*6.28; x=cx+math.cos(t)*a*R.uniform(.86,1.14); y=cy+math.sin(t)*b*R.uniform(.92,1.05); lump(x,y,R.uniform(.05,.13) if R.random()<.6 else R.uniform(.14,.34),R)
def lump(x,y,s,R,mat='bank',z=-.05,d=.8):
    n=6; B.tex(mat); K_=[[(x+s*f*(1+.3*(R.random()-.5))*math.cos(i/n*math.tau),y+s*f*(1+.3*(R.random()-.5))*math.sin(i/n*math.tau),z-.02+s*h) for i in range(n)] for f,h in((1,0),(.92,.5),(.5,.86))]
    for a_,b_ in zip(K_,K_[1:]):
        for i in range(n): B.poly([a_[i],a_[(i+1)%n],b_[(i+1)%n],b_[i]],uv=[(d,.5)]*4,away=(x,y,z),smooth=True)
    B.poly(K_[-1],uv=[(d*.6,.5)]*n,toward=(x,y,99),smooth=True)
def kerb(pts,closed=False,h=.135,w=.16,z=-.05):
    """a concrete kerb. The road is on the right of the line, the top goes to the left"""
    P=[Vector(p) for p in pts]; n=len(P); m=n if closed else n-1; N=[]
    for i in range(n):
        a=P[(i-1)%n] if closed or i else None; b=P[(i+1)%n] if closed or i<n-1 else None; d=[]; 
        if a is not None: d.append((P[i]-a).normalized())
        if b is not None: d.append((b-P[i]).normalized())
        q=sum(d,Vector((0,0))).normalized(); l=Vector((-q.y,q.x)); N.append(l/max(.4,l.dot(Vector((-d[0].y,d[0].x)))))
    B.tex('concrete',KERB)
    for i in range(m):
        j=(i+1)%n; a,b,la,lb=P[i],P[j],N[i],N[j]; o=-((a+b)/2+(la+lb)*-5); f=lambda p,l,t,zz:(p.x+l.x*t,p.y+l.y*t,z+zz); mid=(a+b)/2; out=(mid.x-la.x*9,mid.y-la.y*9,.05)
        B.poly([f(a,la,0,-.01),f(b,lb,0,-.01),f(b,lb,.018,h-.022),f(a,la,.018,h-.022)],toward=out); B.poly([f(a,la,.018,h-.022),f(b,lb,.018,h-.022),f(b,lb,.045,h),f(a,la,.045,h)],toward=(mid.x-la.x*2,mid.y-la.y*2,3)); B.poly([f(a,la,.045,h),f(b,lb,.045,h),f(b,lb,w,h),f(a,la,w,h)],toward=(mid.x,mid.y,99))
def roundbox(x0,y0,x1,y1,r=.75,n=4):
    """corners rounded, going round clockwise, so the road is on the outside"""
    o=[]
    for cx,cy,a0 in((x1-r,y1-r,90),(x1-r,y0+r,0),(x0+r,y0+r,-90),(x0+r,y1-r,-180)): o+=[(cx+r*math.cos(math.radians(a0-90*t/n)),cy+r*math.sin(math.radians(a0-90*t/n))) for t in range(n+1)]
    return o[::-1]
def lot_lamp(x,y,rz=0,heads=2,w=680,h=8.1,z=-.05):
    with B.at(x,y,0,rz):
        B.tex('concrete',(1.05,1.04,1.0)); B.lathe([(.29,z),(.29,.66),(.25,.70),(0,.70)],0,0,0,14); B.set((.085,.09,.095),.45); B.cyl((0,0,.70),(0,0,h+.10),.085,.062,8,caps=False); B.box(0,0,.70,.30,.30,.035); B.set((.085,.09,.095),.45); solid(0,0,.6,.6,0,3)
        for s in(-1,1)[2-heads:]: B.beam((0,s*.05,h+.02),(0,s*.50,h+.06),.055,.055,caps=False); B.box(0,s*.86,h,.34,.72,.10,.02); olamp(0,s*.88,h+.02,.26,.54,w,shape=True)
def bollard(x,y,z=-.02):
    G_,C_=(.026,.060,.045),(.74,.72,.66)      # one post in bands, so nothing lies on top of anything else
    for c,q in((G_,[(.064,0),(.064,.62)]),(C_,[(.064,.62),(.064,.67)]),(G_,[(.064,.67),(.064,.72)]),(C_,[(.064,.72),(.064,.77)]),(G_,[(.064,.77),(.064,.86),(.046,.905),(0,.92)])): B.set(c,.42); B.lathe(q,x,y,z,12)
    solid(x,y,.16,.16,0,.95)
def post_sign(x,y,face,col,h=2.0,z=-.05):
    """a small road sign on a steel post"""
    with B.at(x,y,0,face):
        B.set((.42,.43,.44),.45,1); B.box(0,0,z,.05,.04,h+.1); B.set(col,.5); B.box(0,-.03,h-.38,.30,.012,.45); B.set((.80,.81,.82),.5); c=h-.155
        def bar(p,q,w): dx,dz=q[0]-p[0],q[1]-p[1]; l=math.hypot(dx,dz) or 1; nx,nz=-dz/l*w/2,dx/l*w/2; B.poly([(p[0]+nx,-.047,c+p[1]+nz),(q[0]+nx,-.047,c+q[1]+nz),(q[0]-nx,-.047,c+q[1]-nz),(p[0]-nx,-.047,c+p[1]-nz)],toward=(0,-9,h))
        B.poly([(-.035+.024*math.cos(i/8*math.tau),-.047,c+.105+.024*math.sin(i/8*math.tau)) for i in range(8)],toward=(0,-9,h)); bar((-.035,.075),(-.020,-.02),.030); bar((-.03,.035),(.045,.028),.016); bar((-.025,-.02),(.05,-.02),.026); bar((.045,-.015),(.078,-.095),.022); bar((.075,-.095),(.105,-.085),.018)
        W_=[(-.010+.070*math.cos(math.radians(t)),-.050+.070*math.sin(math.radians(t))) for t in range(125,376,25)]; [bar(p,q,.016) for p,q in zip(W_,W_[1:])]; solid(0,0,.12,.12,0,2)
# ============================================================ the lot
def door_front(F,hw,nm): _old_door(F,hw,nm)
_old_door=outside_door
def outside_door(F,hw,nm):
    """the brick front is the one from before; only what is under your feet and what stops you is new"""
    n=len(SOLID); _old_door(F,hw,'The Mall'); del SOLID[n+4:]      # keep the columns and the brick, drop the three see-through walls
    B.set((.024,.066,.047),.45); B.box(0,F+.13,2.64,3.5,.10,.44,.012); brass(.25); [B.box(0,F+.186,z,3.44,.012,.018) for z in(2.655,3.047)]; sign(0,F+.20,2.855,2.7,.34,'THE MALL','gold',0)
    for s in(-1,1):      # wreaths on the glass, a boot mat, snow left in the corners
        R=random.Random(6); n=13; c=(s*2.32,F+.085,1.62)
        for i in range(n):
            a=i/n*math.tau; r=.235; d=.075+.02*R.random(); p=(c[0]+r*math.cos(a),c[1],c[2]+r*math.sin(a)); g=.8+.6*R.random(); B.set((.020*g,.070*g,.034*g),.95); q=[(p[0]+d*math.cos(a+k),c[1]+(.055 if o else 0),p[2]+d*math.sin(a+k)) for k,o in((0,0),(1.57,0),(3.14,0),(4.71,0))]; t=(p[0],c[1]+.075,p[2]); [B.poly([q[k],q[(k+1)%4],t],toward=(p[0],F+9,p[2]),smooth=True) for k in range(4)]
        B.set((.52,.018,.016),.5); [B.poly([(c[0],c[1]+.085,c[2]-.235),(c[0]+e*.13,c[1]+.075,c[2]-.165),(c[0]+e*.13,c[1]+.075,c[2]-.305)],toward=(c[0],F+9,c[2])) for e in(-1,1)]; [B.poly([(c[0]-.012+e*.02,c[1]+.082,c[2]-.24),(c[0]+.012+e*.02,c[1]+.082,c[2]-.24),(c[0]+e*.085+.02,c[1]+.075,c[2]-.44),(c[0]+e*.085-.02,c[1]+.075,c[2]-.44)],toward=(c[0],F+9,c[2])) for e in(-1,1)]

def the_lot():
    with corner(0):
        Y=lambda u,v:OL.local(OL.LOT,*OL.world(OL.YARD,u,v)); pts=[(10.6,36.2),(10.6,44.0),(30.5,44.0),(30.5,88.),(-27.5,88.),(-27.5,60.4),Y(14,62.6),Y(-24.2,62.6),Y(-24.2,34.2),Y(14.2,34.2),(-8.0,36.2)]; B.tex('lot'); B.poly([(*p,-.05) for p in pts],uv=[(0,0)]*len(pts),toward=(pts[0][0],pts[0][1],99))
        # the way in from the lot: apron, bollards, bins
        apron(-9.0,9.5,45.62); [bollard(x,45.05) for x in(-6.6,-4.95,-3.3,-1.65,1.65,3.3,4.95,6.6)]
        for x in(-4.9,5.6): B.set((.055,.075,.065),.5); B.lathe([(.25,0),(.27,.05),(.27,.82),(.29,.84),(.29,.90),(.20,1.02),(.12,1.05),(.12,1.0)],x,38.0,-.02,14); solid(x,38.0,.56,.56,0,1.05)
        B.set((.60,.61,.62),.3,1); [B.tube([(7.0+i*.62,39.4,-.02),(7.0+i*.62,39.4,.62),(7.0+i*.62,39.52,.78),(7.0+i*.62,39.78,.78),(7.0+i*.62,39.90,.62),(7.0+i*.62,39.90,-.02)],.022,6) for i in range(3)]; solid(7.6,39.65,1.5,.6,0,.85)
        # right of the door and along the front: kerb, snow, spruces behind
        kerb([(26.4,85.0),(26.4,46.6),(25.4,45.6),(10.4,45.6),(9.5,44.7),(9.5,36.5)]); berm([(25.2,45.35),(12.9,45.35),(11.5,45.0),(10.5,44.1),(9.95,42.8),(9.75,41.0),(9.75,36.8)],.55,2.2,seed=2); berm([(26.65,46.8),(26.65,84.6)][::-1],.72,2.3,seed=3); berm([(25.9,85.25),(-19.2,85.25)][::-1],.66,2.3,seed=4); kerb([(26.4,85.0),(-22.0,85.0)][::-1])
        solid(18.2,44.35,17.6,2.1,0,1.3); solid(10.75,40.6,2.1,8.6,0,1.3); solid(27.75,65.8,2.3,42,0,1.3); solid(3.0,86.35,49,2.3,0,1.3)
        heap(*OL.HEAP,2.9,11); heap(*OL.HEAP2,1.6,12,10,9,2); hx,hy,ha,hb=OL.HEAP; solid(hx-.2,hy,ha*1.62,hb*1.9,0,2.3); solid(hx,hy,ha*1.95,hb*1.3,0,2.3); hx,hy,ha,hb=OL.HEAP2; solid(hx,hy,ha*1.7,hb*1.7,0,1.5)
        for i,(x0,y0,x1,y1) in enumerate(OL.ISLES): kerb(roundbox(x0,y0,x1,y1)); mound(x0+.14,y0+.14,x1-.14,y1-.14,.34,.075,seed=20+i,nx=max(4,round((x1-x0)/1.05)),ny=4); solid((x0+x1)/2,(y0+y1)/2,x1-x0-.1,y1-y0-.1,0,.6)
        for i,(x,y) in enumerate(OL.LAMPS): lot_lamp(x,y,90 if i<3 else 0)
        post_sign(6.15,53.85,0,(.02,.10,.40)); post_sign(-6.15,53.85,0,(.02,.10,.40))
        for k,x,y,s in OL.TREES: X,Y_=OL.world(OL.LOT,x,y); PLANTS.append([k,X,Y_,.16,(x*7.7+y*3.1)%6.28,s]); solid(x,y,.35,.35,0,3)
        CARS_[:]=OL.cars()
        for kind,X,Y_,h,c,sn,far in CARS_:
            if not far: x,y=OL.local(OL.LOT,X,Y_); L,W=dict(sedan=(4.8,1.84),suv=(4.68,1.9),hatch=(4.24,1.78),pickup=(5.72,2.0))[kind]; a=math.degrees(h)-rot(); solid(x,y,L-.05,W,0,1.55,a)
    with corner(0):
        for q in([(9.9,36.4),(11.9,36.4),(11.9,44.2),(9.9,45.0)],[(9.9,45.0),(11.9,42.6),(26.0,42.6),(27.4,45.2)],[(26.9,45.2),(29.2,45.2),(29.2,86.2),(26.9,86.2)],[(-21,85.5),(27,85.5),(27,88.2),(-21,88.2)]): B.tex('bank'); B.poly([(*p,-.035) for p in q],uv=[(.0,.5)]*4,toward=(q[0][0],q[0][1],99))
    with side(1):
        kerb(roundbox(*OL.DIVIDE,.6)); mound(OL.DIVIDE[0]+.12,OL.DIVIDE[1]+.12,OL.DIVIDE[2]-.12,OL.DIVIDE[3]-.12,.26,.06,seed=31,nx=3,ny=12); kerb([(21.6,59.9),(-21.4,59.9),(-21.4,36.4)]); mound(-21.5,60.0,22.8,61.6,.28,.05,seed=32,nx=34,ny=3); solid(22.2,54,1.4,15.4,0,1.2); solid(.7,60.9,46,2.0,0,1.2)
        berm([(-21.62,59.6),(-21.62,36.2)][::-1],.85,2.6,seed=33); solid(-22.9,48,2.4,28,0,1.3)
        for i,(x,y) in enumerate(OL.YLAMPS): lot_lamp(x,y,180,1,1700)
        for x in(-10.2,10.2): B.set((.085,.09,.095),.45); B.box(x,34.78,6.9,.46,.36,.20,.02); B.box(x,34.62,6.95,.16,.24,.10); olamp(x,34.96,6.86,.30,.22,1100,(1,.88,.70),shape=True)      # two floodlights over the open front
def apron(xl,xr,y1):
    """the poured concrete in front of a door; the page draws its joints, salt and wet boot prints"""
    B.tex('apron'); q=[(xl,36.0),(xr,36.0),(xr,y1),(xl,y1)]; B.poly([(*p,-.018) for p in q],uv=[(x/10+.5,(y-36)/10) for x,y in q],toward=(0,40,99)); B.tex('concrete',KERB); [B.poly([(a[0],a[1],-.018),(b[0],b[1],-.018),(b[0],b[1],-.06),(a[0],a[1],-.06)],toward=(*t,-.04)) for a,b,t in((q[2],q[3],(0,99)),(q[3],q[0],(-99,40)))]
def yard_wall():
    """the plain back of the building beside the show windows"""
    with side(1):
        B.tex('brick',(1.25,1.1,1.0)); [B.box(s*12.82,34.42,-.06,2.36,.20,4.68) for s in(-1,1)]
        for s in(-1,): B.tex('brick',(1.25,1.1,1.0)); B.poly([(s*14,34.4,-.06),(s*25.2,34.4,-.06),(s*25.2,34.4,11),(s*14,34.4,11)],toward=(0,99,5)); B.set((.62,.58,.52),.7); B.box(s*19.6,34.4,10.9,11.2,.7,.35); B.box(s*19.6,34.43,0,11.2,.12,.62)
        solid(-18.85,34.6,14.4,1.0,0,3)
# ============================================================ Main Street
class plain_boxes:
    """across the street nobody can see a one-centimetre bevel, and it costs four times the triangles"""
    def __enter__(s): s.f=K.box; f=s.f; K.box=lambda k,x,y,z,sx,sy,sz,b=0.0,skip='':f(k,x,y,z,sx,sy,sz,0,skip)
    def __exit__(s,*a): K.box=s.f
def verge(F=36.,s=1,x=7.15,y1=44.4,bushes=True):
    """what stops you beside a door: a kerb, a bank of snow and low evergreens"""
    a=[(s*x,F+.7),(s*x,y1)]; a=a if s<0 else a[::-1]; kerb(a); berm(a,.42,1.9,seed=40+s,step=1.0); solid(s*(x+1.0),(F+y1)/2+.3,1.9,y1-F+.4,0,1.2)
ENDS=(-33.3,30.3); AMBER=[]; RAISE=[]      # where the road work closes Main Street; its lamps; ground that lies higher
def barricade(x,y,face,w=2.35,boards=3,words=None):
    """the striped boards that close a road: two steel legs on long feet, an amber lamp on each end"""
    with B.at(x,y,0,face):
        z0=-.055 if boards==3 else 0; H=1.52 if boards==3 else 1.02
        for s in(-1,1): B.set((.40,.41,.42),.45,1); B.box(s*(w/2-.22),0,z0,.05,.05,H-z0); B.box(s*(w/2-.22),0,z0,.06,1.25,.05); B.set((.07,.065,.06),.9); [B.box(s*(w/2-.22),q*.50,z0+.05,.34,.24,.12,.03) for q in(-1,1)]
        for i in range(boards):
            z=H-.22-i*.42; n=round(w/.21); B.set((.80,.79,.76),.55); B.box(0,-.045,z,w,.03,.20)
            for q in(-1,1):
                yy=-.045+q*.0205; B.set((.80,.13,.008),.5)
                for k in range(0,n+1,2):
                    a=-w/2+(k-.55)*w/n; P=[(a,z),(a+w/n,z),(a+w/n+.20,z+.20),(a+.20,z+.20)]; P=[(min(w/2,max(-w/2,u)),v) for u,v in P]
                    if P[1][0]-P[0][0]+P[2][0]-P[3][0]>.03: B.poly([(u,yy,v) for u,v in P],toward=(0,q*99,z))
        for s in(-1,1):
            B.set((.80,.55,.05),.5); B.box(s*(w/2-.22),-.02,H,.10,.09,.07,.01); B.set((.95,.40,.03),.25); B.lathe([(.075,0),(.09,.03),(.09,.13),(.06,.17),(0,.175)],s*(w/2-.22),-.02,H+.07,10); p=P3(s*(w/2-.22),-.02,H+.16); AMBER.append([r2(p.x),r2(p.y),r2(p.z)])
        if words: B.set((.82,.81,.78),.5); B.box(0,-.075,H-.02,1.22,.02,.34); [B.box(q*.45,-.05,H-.1,.03,.02,.35) for q in(-1,1)]; sign(0,-.088,H+.15,1.12,.25,words,'dark',180,tone='#171310')
def cone(x,y,z=-.055):
    B.set((.05,.05,.05),.8); B.box(x,y,z,.36,.36,.03); q=[(.135,.03),(.098,.24),(.066,.42),(.040,.62),(.026,.70),(0,.70)]
    for i,(a,b) in enumerate(zip(q,q[1:])): B.set((.82,.81,.78) if i in(1,) else (.80,.12,.008),.5); B.lathe([a,b],x,y,z,10)
def street_bench(x,y,face,z=.07):
    with B.at(x,y,z,face):
        oak(); [B.box(0,-.17+i*.115,.43,1.55,.09,.035,.008) for i in range(4)]; [B.beam((-.775,.25+i*.045,.56+i*.135),(.775,.25+i*.045,.56+i*.135),.028,.09) for i in range(3)]; B.set((.022,.026,.028),.4)
        for s in(-.62,.62): B.box(s,-.17,0,.05,.05,.43); B.box(s,.20,0,.05,.05,.43); B.box(s,.02,.38,.05,.44,.05); B.beam((s,.21,.40),(s,.36,.92),.05,.045); B.box(s,-.02,.63,.05,.42,.035); B.box(s,-.20,.43,.045,.045,.2)
        B.tex('snow'); mm=B.mat; [B.box(0,-.17+i*.115,.462,1.48,.085,.014) for i in(2,3)]
    solid(x,y,1.55,.62,0,.95,face)
def main_street():
    """what you see through the north doors: a small brick street in winter"""
    apron(-7.1,7.1,45.0)
    X_=[-167,-145,-123,-101,-79,-57,-35,33,55,77,99,121,143]      # in short lengths, or the light picture has to shrink to fit them; but one piece where you walk, so no join shows
    for i,(a,b) in enumerate(zip(X_,X_[1:])):
        e=i%2*.0008; B.tex('apron'); [B.poly([(x,y,z-e) for x,y in q],uv=[(x/10+.5,(y-36)/10) for x,y in q],toward=(a,50,99)) for q,z in(([(a,45),(b,45),(b,47.58),(a,47.58)],-.02),([(a,55.74),(b,55.74),(b,58.4),(a,58.4)],.07))]; kerb([(a,55.60),(b,55.60)],z=-.06); B.tex('street')
        B.poly([(a,47.5,-.055-e),(b,47.5,-.055-e),(b,55.62,-.055-e),(a,55.62,-.055-e)],uv=[(0,0)]*4,toward=(a,51,99))
    for x in(-26,-13,13,26): street_lamp(x,46.7,1); solid(x,46.7,.3,.3,0,3.4)
    for x in(-19.5,-6.8,6.8,19.5): street_lamp(x,56.4,1); solid(x,56.4,.3,.3,0,3.4)
    x=-34.; S_=((8,7.4,(1.5,1.2,1.0),(.10,.16,.22),'Barber'),(7,9.9,(1.0,.85,.8),(.30,.05,.04),'Books'),(9,7.2,(1.7,1.55,1.4),(.05,.14,.10),'Hardware'),(8,10.2,(1.15,.95,.85),(.35,.20,.06),'Bakery'),(9,7.6,(1.35,1.05,.9),(.07,.12,.18),'Piano Lessons'),(7,9.8,(1.65,1.5,1.35),(.33,.06,.05),'Diner'),(8,7.3,(1.05,.9,.82),(.08,.18,.12),'Flowers'),(9,9.9,(1.4,1.2,1.05),(.12,.10,.20),'Shoe Repair')); H_=[0]+[q[1] for q in S_]+[0]
    with plain_boxes():
        for k,(L,h,t,tr,n) in enumerate(S_): storefront(x,x+L,h,t,tr,58.4,n,k,sides=(H_[k],H_[k+2])); x+=L
    # a railing on both sides, open where the crosswalk is
    for s in(-1,1): B.set(GREEN,.4); [B.cyl((s*(3.0+i*1.05),44.6,-.02),(s*(3.0+i*1.05),44.6,.92),.034 if i==0 else .028,seg=8) for i in range(5)]; [B.beam((s*3.0,44.6,z),(s*7.2,44.6,z),.045,.045) for z in(.45,.92)]; brass(.4); [B.lathe([(0,.0),(.045,.03),(.045,.06),(0,.10)] if i else [(0,-.01),(.06,.03),(.06,.075),(0,.125)],s*(3.0+i*1.05),44.6,.90,8) for i in range(5)]; solid(s*5.1,44.6,4.3,.1,0,1.0)
    # across the road you can walk along the shops; the road work at both ends is where it stops
    RAISE.append([-60,55.62,60,58.6,.07]); solid(-1.5,58.75,65.4,.9,0,3)
    for e,s,f in((ENDS[0],-1,90),(ENDS[1],1,-90)):
        barricade(e,46.25,f,2.2,2); barricade(e,49.05,f); barricade(e,51.6,f,2.35,3,'ROAD CLOSED'); barricade(e,54.15,f); barricade(e,57.05,f,2.2,2); solid(e,51.7,.5,14.2,0,1.4); [cone(e-s*.75,y) for y in(47.95,55.3)]; heap(e+s*3.6,51.5,1.9,4.0,1.7,int(e)&31,9,14,5); heap(e+s*2.9,57.0,1.3,1.3,.8,int(e)&15,6,7,2)
    for x,f in((-29.0,180),(-10.9,180),(12.6,180)): street_bench(x,57.72,f+180)
    for s in(-1,1):
        with B.at(s*5.4,41.0): B.set(CREAM,.6); B.box(0,0,-.02,.62,.62,.52,.03); B.set((.05,.035,.025),.98); B.box(0,0,.48,.54,.54,.03,0,skip='-z'); X,Y_,_=P3(0,0); PLANTS.append(['spruce_b',X,Y_,.45,s*1.3,.30]); solid(0,0,.62,.62,0,1.9)
        verge(36.,s,y1=45.0); solid(s*(7.2+(23.3 if s>0 else 26.3)/2),44.15,23.3 if s>0 else 26.3,1.5,0,1.1); berm([(31.2,45.05),(20,45.0),(8.0,45.0)] if s>0 else [(-8.0,45.0),(-20,45.0),(-34.4,45.05)],.62,1.9,seed=44+s,step=1.3); snowline([(s*(34.8+i*3.4),43.9) for i in range(8)],seed=44+s)
    for a,b in((-60,-20.6),(-7.4,-3.4),(3.4,8.2),(14.8,60)): snowline([(a,47.95),(b,47.95)],h=.26,w=.95,seed=int(a)&15,z=-.055,back=-.055)
    for a,b in((-60,-3.2),(3.2,60)): snowline([(a,55.25),(b,55.25)],h=.24,w=.85,seed=int(b)&15,z=-.055,back=-.055)
    for x,f in((-10.5,90),(-17.2,90),(11.5,90)): slot(x,48.75,-.055,2.2,5.4,2.0,f,'street','floor')
def snowline(pts,h=.34,w=1.5,z=-.05,seed=0,back=None,dirt=.9,step=1.4):
    """a low ridge with the same slope on both sides"""
    A_=along(pts,step); n=len(A_); PR=((-.5,0,1),(-.24,.62,.6),(.02,1,.35),(.26,.60,.6),(.5,0,1)); rows=[]
    for i,(p,l,s) in enumerate(A_): e=min(1,min(i,n-1-i)/1.6); k=h*(.45+1.0*fbm_(s*.42,seed*5.3,seed))*(.02+.98*e); ww=w*(.7+.5*vn_(s*.6,seed*2.1,4))*(.35+.65*e); rows.append([(p.x+l.x*(o*ww+.10*(vn_(s*1.4,j*4.1,seed)-.5)),p.y+l.y*(o*ww+.10*(vn_(s*1.4,j*4.1,seed)-.5)),z-.012+k*t) for j,(o,t,_) in enumerate(PR)])
    sheet('bank',rows,lambda i,j:(PR[j][2]*dirt,.5))
# ============================================================ the trail
def the_trail():
    """a trodden path between split rails, out to a frozen pond"""
    apron(-7.0,7.0,44.62)
    ds=[0,.45,.9,1.2,1.5,1.9,2.4,3.0,3.8,5.2,7.2,10,14,19.5,26]; D=[-d for d in ds[:0:-1]]+ds; ss=[36.4,38.4,40.4,42.2,43.6,44.4]+[45.1+.95*i for i in range(35)]+[79.4,81.6,84.2]
    pos=lambda s,d:(*OL.tpt(s,d*(1+.0*s)),OL.tground(s,d)); dd=lambda s,d:d*OL.thalf(s)/OL.TW if abs(d)<=OL.TW and s>66 else d
    def dw(s,d):      # the columns follow the edge of the trodden part when it widens at the end
        w=OL.thalf(s)-OL.TW if s>50 else 0; return d+(1 if d>0 else -1)*w*OL.sm(0,1.2,abs(d)) if d else 0
    rows=[[pos(s,dw(s,d)) for d in D] for s in ss]; sheet('trail',rows,lambda i,j:(dw(ss[i],D[j])/3+.5,ss[i]/6))
    def rail_fence(P,seed,cap=True):
        R=random.Random(seed)
        for i,p in enumerate(P):
            r=R.uniform(-9,9)
            with B.at(p[0],p[1],0,r): B.tex('roughwood',(1.1,1,.9)); B.box(0,0,p[2]-.15,.13,.13,1.22,.012); B.tex('bank'); sh=[(-.07,-.07),(.07,-.07),(.07,.07),(-.07,.07)]; t=p[2]+1.07; [B.poly([(*sh[k],t),(*sh[(k+1)%4],t),(sh[(k+1)%4][0]*.55,sh[(k+1)%4][1]*.55,t+.055),(sh[k][0]*.55,sh[k][1]*.55,t+.055)],uv=[(0,.5)]*4,away=(0,0,t),smooth=True) for k in range(4)]; B.poly([(a*.55,b*.55,t+.055) for a,b in sh],uv=[(0,.5)]*4,toward=(0,0,99),smooth=True)
        for a,b in zip(P,P[1:]):
            for z in(.42,.86):
                j0,j1=R.uniform(-.03,.03),R.uniform(-.03,.03); B.tex('roughwood',(1.25,1.12,1.0)); B.beam((a[0],a[1],a[2]+z+j0),(b[0],b[1],b[2]+z+j1),.06,.12)
                if z>.5: A_,C=Vector((a[0],a[1],a[2]+z+j0+.06)),Vector((b[0],b[1],b[2]+z+j1+.06)); d=(C-A_).normalized(); n=Vector((-d.y,d.x,0))*.03; u=Vector((0,0,.032)); A_+=d*.07; C-=d*.07; B.tex('bank'); [B.poly([A_+n*k,C+n*k,C+u,A_+u],uv=[(0,.5)]*4,toward=(*((A_+C)/2+n*k*40)[:2],9),smooth=True) for k in(-1,1)]
    G_=lambda s,d:(*OL.tpt(s,d),OL.tground(s,d)); FD=1.12; FP={}
    for sd in(-1,1):
        S=[46.6+i*2.0 for i in range(12)]+[70.4,72.4,74.4]; P=[G_(s,sd*(OL.thalf(s)+FD)) for s in S]; rail_fence(P,60+sd); FP[sd]=P
        for i in range(len(S)-1): a,b=P[i],P[i+1]; m=((a[0]+b[0])/2,(a[1]+b[1])/2); d=Vector((b[0]-a[0],b[1]-a[1])); L=d.length; an=math.degrees(math.atan2(d.y,d.x)); n=Vector((d.y,-d.x)).normalized()*sd; solid(m[0]+n.x*.62,m[1]+n.y*.62,L+.35,1.5,0,1.15,an)
        rail_fence([(sd*(2.35+i*1.65),44.55,OL.tground(44.55,sd*(2.35+i*1.65))+.0) for i in range(4)],64+sd); solid(sd*4.95,45.25,5.5,1.6,0,1.15)
        Q_=[(sd*7.32,36.9+i*1.9,OL.tground(36.9+i*1.9,sd*7.32)) for i in range(5)]; rail_fence(Q_,68+sd); solid(sd*8.0,40.6,1.6,9.0,0,1.15)
    for sd in(-1,1): snowline([(sd*6.95,37.0),(sd*6.95,44.7)],h=.17,w=.95,seed=50+sd,z=-.03,dirt=.12,step=.9); snowline([(sd*2.55,44.72),(sd*7.0,44.72)],h=.17,w=.85,seed=54+sd,z=-.03,dirt=.12,step=.9)
    e=[FP[-1][-1]]+[G_(OL.TEND-abs(d)**2*.055,d) for d in(-3.4,-1.7,0,1.7,3.4)]+[FP[1][-1]]; rail_fence(e,70)
    for a,b,n_ in((e[0],e[1],1),(e[5],e[6],1)): L=math.dist(a[:2],b[:2]); an=math.atan2(b[1]-a[1],b[0]-a[0]); solid((a[0]+b[0])/2-math.sin(an)*.55,(a[1]+b[1])/2+math.cos(an)*.55,L+1.0,1.3,0,1.15,math.degrees(an))
    c=OL.tpt(OL.TEND+.35,0); solid(c[0],c[1],12.5,1.9,0,1.15,math.degrees(math.atan2(-OL.tdir(OL.TEND)[0],OL.tdir(OL.TEND)[1])))
    B.tex('bark',(1.3,1.2,1.1)); [B.cyl((s*2.1,44.55,-.05),(s*2.1,44.55,3.5),.17,.14,12,capmat='logend') for s in(-1,1)]; B.cyl((-2.9,44.55,3.35),(2.9,44.55,3.35),.13,.12,12,capmat='logend'); [solid(s*2.1,44.55,.36,.36,0,3.5) for s in(-1,1)]
    n=7; T_=[[(-2.86+5.72*i/12,44.55+.135*q,3.35+.128*math.sqrt(max(0,1-(q*.98)**2))+.075*(1-q*q)*(.55+.9*fbm_(i*.7,3.3,5))*min(1,min(i,12-i)/1.)) for q in(-1,-.6,0,.6,1)] for i in range(13)]; sheet('bank',T_,lambda i,j:(0,.5))
    B.tex('plank',(2.0,1.6,1.3)); B.box(0,44.55,2.55,2.7,.07,.56,.01); [B.set(INK,.5) and B.cyl((s*1.1,44.55,3.11),(s*1.1,44.55,3.25),.012,seg=6) for s in(-1,1)]; CUR[0]='hall'; sign(0,44.508,2.83,2.3,.36,'THE TRAIL','gold',180)
    # lanterns: two on the gate, more on the fence, so the way is lit after dark
    def lantern(x,y,z,w=26):
        B.set((.03,.032,.034),.45); B.box(x,y,z,.15,.15,.025); B.box(x,y,z+.21,.17,.17,.025); B.lathe([(.075,0),(.02,.07),(0,.075)],x,y,z+.235,8); [B.box(x+a*.062,y+b*.062,z+.025,.012,.012,.19) for a in(-1,1) for b in(-1,1)]; B.set((1,.93,.8),.3,mat='glow'); B.lathe([(0,0),(.03,.02),(.034,.07),(.018,.13),(0,.16)],x,y,z+.03,8); olamp(x,y,z+.02,.34,.34,w,(1,.74,.44)); LANT.append([*[round(q,2) for q in P3(x,y,z+.11)]])
    for s in(-1,1): B.set((.03,.032,.034),.45); B.beam((s*2.1,44.38,2.52),(s*2.1,44.14,2.52),.02,.02); B.cyl((s*2.1,44.16,2.52),(s*2.1,44.16,2.40),.006,seg=5,caps=False); lantern(s*2.1,44.16,2.06,34)
    for sd,k in((1,3),(-1,6),(1,9),(-1,12),(1,13)): x,y,z=FP[sd][k]; lantern(x,y,z+1.13)
    B.tex('plank',(1.7,1.4,1.15)); m=((e[2][0]+e[3][0])/2,(e[2][1]+e[3][1])/2,(e[2][2]+e[3][2])/2); an=math.degrees(math.atan2(e[3][1]-e[2][1],e[3][0]-e[2][0]))
    with B.at(m[0],m[1],m[2],an): B.box(0,-.075,.50,1.10,.03,.34,.006); sign(0,-.095,.67,.92,.23,'THIN ICE','gold',180)
    # the gate stands open against the fence
    with B.at(-2.02,44.72,.10,96):
        B.tex('roughwood',(1.2,1.05,.95)); [B.box(1.75,0,z,3.5,.05,.13,.008) for z in(.16,.52,.88)]; [B.box(x,.045,.08,.12,.04,1.0,.006) for x in(.10,1.75,3.4)]; B.beam((.12,.05,.18),(3.35,.05,.96),.10,.03,up=(0,1,0)); solid(1.75,0,3.5,.12,0,1.1)
    R=random.Random(4)
    for s,d,r in((47.6,4.3,.62),(48.3,5.3,.38),(53.2,-4.6,.66),(58.8,4.4,.74),(74.0,7.4,.8),(78.8,-3.4,.7)):      # boulders under snow
        x,y=OL.tpt(s,d); z=OL.tground(s,d)-.12; n=9; P=[1+.34*(R.random()-.5) for _ in range(n)]; K_=[[(x+r*P[i]*k*math.cos(i/n*math.tau),y+r*P[i]*k*math.sin(i/n*math.tau),z+h*r*(1+.16*(R.random()-.5))) for i in range(n)] for k,h in((1.02,0),(1.05,.34),(.90,.62),(.55,.86))]
        for j in range(3):
            for i in range(n):
                q=[K_[j][i],K_[j][(i+1)%n],K_[j+1][(i+1)%n],K_[j+1][i]]
                if j<2: g=.8+.4*R.random(); B.set((.20*g,.19*g,.18*g),.92); B.poly(q,away=(x,y,z),smooth=j==0)
                else: B.tex('bank'); B.poly(q,uv=[(.05,.5)]*4,away=(x,y,z),smooth=True)
        B.tex('bank'); B.poly(K_[3],uv=[(0,.5)]*n,toward=(x,y,99),smooth=True)
PLANTS=[]; CARS_=[]; LANT=[]
def walks():
    """walking lines outside, so the gold line knows the way home from anywhere: [{join: a spot, n: [[x,y,z]...], l: [[i,j]...]}]. Looked up from the solid things and the places where big items stand"""
    BX=[(c[0],c[1],c[2],c[3],math.cos(c[4]),math.sin(c[4])) for c in SOLID if c[5]<1. and c[6]>.4]+[(s['x'],s['y'],s['w']/2+.1,s['d']/2+.1,math.cos(math.radians(s['h'])+math.pi/2*0),math.sin(math.radians(s['h']))) for s in SLOT if s['on']=='floor' and math.hypot(s['x'],s['y'])>36]
    def tight(x,y,w=.42): return any(abs((x-a)*c+(y-b)*s)<hx+w and abs(-(x-a)*s+(y-b)*c)<hy+w for a,b,hx,hy,c,s in BX)
    def clear(p,q): n=max(2,int(math.dist(p[:2],q[:2])/.2)); return not any(tight(p[0]+(q[0]-p[0])*i/n,p[1]+(q[1]-p[1])*i/n,.36) for i in range(n+1))
    def web(join,L,far):
        i0=[0]; seen={0}; E=[]
        while i0:
            i=i0.pop()
            for j in range(len(L)):
                if j!=i and math.dist(L[i][:2],L[j][:2])<far and abs(L[i][2]-L[j][2])<.3 and clear(L[i],L[j]):
                    if (j,i) not in E and (i,j) not in E: E.append((i,j))
                    if j not in seen: seen.add(j); i0.append(j)
        ids=sorted(seen); m={k:n for n,k in enumerate(ids)}; print('WALK',join,len(ids),'of',len(L),'points',len(E),'lines'); return dict(join=join,n=[[r2(L[k][0]),r2(L[k][1]),L[k][2]] for k in ids],l=[[m[a],m[b]] for a,b in E if a in m and b in m])
    out=[]
    X_=(-32.2,-28.6,-23.2,-16.2,-9.5,-4.6,0,4.6,9.5,16.2,23.2,28.6); L=[(0,38.2,-.05),(0,41.8,-.05),(0,45.9,-.05)]+[(x,46.0,-.05) for x in X_ if x]+[(x,52.2,-.05) for x in X_]+[(x,57.15 if abs(x)>2 else 57.0,.07) for x in X_]; out.append(web('enter-main',[p for i,p in enumerate(L) if i<3 or not tight(*p[:2])],8.2))
    L=[(*OL.world(OL.TRAIL,OL.tc(y) if y>45 else 0,y),-.05) for y in(38.2,42,46,50,54,58,62,66,70,74)]; out.append(web('enter-trail',L,5.4))
    L=[(*OL.world(OL.LOT,0,y),-.05) for y in(38.2,43.0,46.9)]
    for i in range(12):
        for j in range(10):
            p=(*OL.world(OL.LOT,-18+i*4.0,47.4+j*4.05),-.05)
            if not tight(*p[:2]): L.append(p)
    for i in range(11):
        for j in range(6):
            p=(*OL.world(OL.YARD,-20.0+i*4.0,37.6+j*4.3),-.05)
            if not tight(*p[:2]) and min(math.dist(p[:2],q[:2]) for q in L)>2.2: L.append(p)
    out.append(web('enter-lot',L,6.2)); return out
def outside():
    global B; B=G['out']
    for k in range(5):
        with side(k):
            if k==1:
                B.tex('concrete',(1.1,1.08,1.05)); Q([(-14,34),(14,34),(14,37),(-14,37)],0.0); CUR[0]='cars'
                for x,y,f in((-15,46.5,180),(-9,47,180),(-3.2,47,180),(3.2,47,180),(9.4,46.6,180),(15.6,46.6,180)): slot(x,y,-.05,3.4,12,4.4,f,'lot','floor')
                [(slot(x,y,-.05,w,d,h,f,g,'floor'),solid(x,y,w*.8,d*.96,0,2.5)) for x,y,w,d,h,f,g in((-18.9,47.6,1.7,4.3,1.6,90,'cart'),(-18.9,43.6,1.2,2.8,2.0,180,'carthorse'),(19.1,46.6,2.7,6.3,2.9,180,'wagon'),(6.3,43.4,1.3,3.6,2.4,180,'forklift'))]; spot('lot',0,39,0)
        with side(k):          # the outside walls, seen from the lot and through the doors
            if k!=1: B.tex('brick',(1.25,1.1,1.0)); B.poly([(-14,34.4,-.08),(14,34.4,-.08),(14,34.4,11),(-14,34.4,11)],toward=(0,99,5))
            else: B.set((.70,.68,.64),.7); B.poly([(-14,34.4,4.6),(14,34.4,4.6),(14,34.4,11),(-14,34.4,11)],toward=(0,99,7)); B.set((.045,.05,.055),.5); B.box(0,34.5,4.7,24,.3,1.3); CUR[0]='cars'; sign(0,34.68,5.35,9,.95,'Summit Motors','letters',0,tone='#ffffff')
            B.set((.62,.58,.52),.7); B.box(0,34.4,10.9,28,.7,.35)
    with side(4):      # the upper row of boards was added later, so it keeps the last numbers
        c_=Shop('low',-8,0); CUR[0]='skate'; [slot(sx*3.62,2.2+i*.95,2.27,.3,.1,.9,sx*90,'deckwall','hang') for sx in(-1,1) for i in range(5)]; c_.__exit__(None)
    with corner(2): main_street()
    with corner(4): the_trail()
    the_lot(); yard_wall()
    for k,x,y,z,h,s in OL.pines(): PLANTS.append([k,x,y,z,h,s])
    with corner(4):
        for k,X,Y,z,h,s in OL.pines():
            x,y=OL.local(OL.TRAIL,X,Y); d=x-OL.tc(y)
            if s<.5 and abs(d)<OL.thalf(y)+1.6: solid(x,y,1.1,1.1,0,2)      # the little ones by the path are real too
    for k,x,y,z,h,s in OL.lawn(): PLANTS.append([k,x,y,z,h,s])
    for x,y,z,h,s in OL.bushes(): PLANTS.append(['bush',x,y,z,h,s])
# ============================================================ while the light is worked out
def stand_ins():
    """cars, trees and bushes stand here only to throw their shadows"""
    f=os.environ.get('MODELS',ROOT+'/work/m/models.blend'); kinds={p[0] for p in PLANTS}|{'car_'+c[0] for c in CARS_}
    with bpy.data.libraries.load(f) as(a,b): b.objects=[n for n in a.objects if n in kinds]
    src={o.name.split('.')[0]:o for o in b.objects if o}; n=0
    for k,x,y,z,h,s in PLANTS+[['car_'+c[0],c[1],c[2],-.05,c[3],1] for c in CARS_ if not c[6]]: o=bpy.data.objects.new('cast',src[k].data); o.location=(x,y,z); o.rotation_euler=(0,0,h); o.scale=(s,s,s); sc.collection.objects.link(o); n+=1
    bm=bmesh.new()
    for x,y,z,h,(l,t,w),_ in OL.hedges(): bmesh.ops.create_cube(bm,size=1,matrix=Matrix.Translation((x,y,z+t*.49))@Matrix.Rotation(h,4,'Z')@Matrix.Diagonal((l,w*1.9,t*.98,1)))
    me=bpy.data.meshes.new('hedge'); bm.to_mesh(me); bm.free(); me.materials.append(bpy.data.materials.get('hedge') or bpy.data.materials.new('hedge')); sc.collection.objects.link(bpy.data.objects.new('cast',me)); print('STAND-INS',n)
def cast_material(m,n,nt,b):
    """what the stand-ins are made of. True if it was one of theirs"""
    if n=='plants':
        im=bpy.data.images.load(ROOT+'/site/mall/assets/tex/plants.webp',check_existing=True); t=nt.nodes.new('ShaderNodeTexImage'); t.image=im; tr=nt.nodes.new('ShaderNodeBsdfTransparent'); mx=nt.nodes.new('ShaderNodeMixShader'); gt=nt.nodes.new('ShaderNodeMath'); gt.operation='GREATER_THAN'; gt.inputs[1].default_value=.4; nt.links.new(t.outputs['Alpha'],gt.inputs[0]); nt.links.new(gt.outputs[0],mx.inputs[0]); nt.links.new(tr.outputs[0],mx.inputs[1]); nt.links.new(b.outputs[0],mx.inputs[2]); b.inputs['Base Color'].default_value=(.10,.13,.12,1); nt.links.new(mx.outputs[0],nt.nodes['Material Output'].inputs[0]); return True
    if n=='hedge': b.inputs['Base Color'].default_value=(.06,.08,.05,1); return True
    if n=='cars': b.inputs['Base Color'].default_value=(.10,.10,.11,1); return True
    if n in FLAT_: b.inputs['Base Color'].default_value=(*FLAT_[n],1); return True
    return False
FLAT_={'apron':(.24,.235,.22),'lot':(.10,.10,.10),'bank':(.50,.52,.56),'street':(.09,.09,.09),'trail':(.50,.52,.55)}
def weight(n,c):
    """how much of the light picture a piece deserves: the ground at your feet more, far walls less"""
    x,y=c[0],c[1]; a_,b_=WL.local(x,y)
    if b_>38 and -22<a_<19.5 and n in("sealed","vc","snow"): return .3      # the warehouse from outside
    if n=='street' or n in('concrete','apron') and y>45 and abs(math.atan2(x,y))<1.2: return .9 if abs(x)<24 else .5 if abs(x)<50 else .22
    return dict(lot=1.4,apron=1.6,trail=1.25,bank=1.0,brick=.62,snow=.5).get(n,1.)
def yard_json():
    """tell the page where everything stands and how much light reaches it"""
    from mathutils.bvhtree import BVHTree; dg=bpy.context.evaluated_depsgraph_get(); T=[BVHTree.FromObject(objs[n],dg) for n in('hall','up','low','out')]
    def sun(x,y,z): return sum(all(t.ray_cast(Vector((x,y,z+h)),SUND)[0] is None for t in T) for h in(.7,1.6,3.))/3
    # every lamp that really hangs outside counts: the street's, the ones under the canopies and on the walls, not only the parking lot's
    big=max; LIT=OLAMP+[(*o.location[:],o.data.energy) for o in LAMPS if big(o.location.x*math.cos(math.radians(-90+72*k))+o.location.y*math.sin(math.radians(-90+72*k)) for k in range(5))>36.3 and not(-26<WL.local(*o.location[:2])[0]<19 and 38<WL.local(*o.location[:2])[1]<83)]
    def lampy(x,y,z):
        b=(0,(x+2,y+2,z+7))
        for lx,ly,lz,w in LIT:
            d2=(lx-x)**2+(ly-y)**2+(lz-z)**2; v=w*max(.15,(lz-z)/math.sqrt(d2))/(9.87*d2)
            if v>b[0]: b=(v,(lx,ly,lz))
        return round(min(b[0],1.6),3),[round(q,2) for q in b[1]]
    f=lambda v,n=2:round(float(v),n); R=random.Random(3); J=dict(cars=[],plants=[])
    for k,x,y,h,c,sn,far in CARS_: l,p=lampy(x,y,1); J['cars'].append([k,f(x),f(y),-.05 if not far else -.055,f(h,3),1,[f(q,3) for q in c],[sn,f(sun(x,y,0)),l,f(R.random())],p,far])
    for k,x,y,z,h,s in PLANTS: l,p=lampy(x,y,2); J['plants'].append([k,f(x),f(y),f(z,3),f(h),f(s),[1,1,1],[1,f(sun(x,y,z)),l,f(R.random())],p])
    J['amber']=AMBER; J['hedge']=[]
    def glow(x,y,z):      # all lamps together: how bright, and from where. it changes evenly along a hedge, so its pieces meet without a step
        b=0; P=[0,0,0]
        for lx,ly,lz,w in LIT: d2=(lx-x)**2+(ly-y)**2+(lz-z)**2; v=w*max(.15,(lz-z)/math.sqrt(d2))/(9.87*d2); b+=v*v; k=v*v; P=[P[0]+(lx-x)/math.sqrt(d2)*k,P[1]+(ly-y)/math.sqrt(d2)*k,P[2]+(lz-z)/math.sqrt(d2)*k]
        n=math.hypot(*P) or 1; return round(min(math.sqrt(b),1.3),3),[round(q/n,2) for q in P]
    for x,y,z,h,s,c in OL.hedges():
        e=[(x+q*s[0]/2*math.cos(h),y+q*s[0]/2*math.sin(h)) for q in(-1,1)]; (l0,p0),(l1,p1)=[glow(*q,1) for q in e]; s0,s1=[sum(sun(q[0]+dx*math.sin(h)*.5,q[1]-dx*math.cos(h)*.5,z) for dx in(-1,0,1))/3 for q in e]
        J['hedge'].append([f(x),f(y),f(z,3),f(h,3),[f(q,3) for q in s],[f(q) for q in c],[f(s0),f(s1),l0,l1],[round((a+b)/2,2) for a,b in zip(p0,p1)]])
    J['fill']=[[f(q) for q in t] for t in OL.fill()]; J['town']=[[*[f(q) for q in OL.world(OL.LOT,x,y)],w,d,h,k,-54] for x,y,w,d,h,k in OL.TOWN]+[[x,y,w,d,h,k,90] for x,y,w,d,h,k in OL.MTOWN]; J['poles']=[[f(q) for q in p] for p in OL.poles()]; J['lamps']=[[f(q) for q in p] for p in OLAMP if p[3]>200]; J['lant']=LANT
    json.dump(J,open(OUT+'yard.json','w'),separators=(',',':')); print('YARD',{k:len(v) for k,v in J.items()},os.path.getsize(OUT+'yard.json')//1024,'KB')
def split_out(o):
    """cut the outside into its three places, so the page only draws the one you can see"""
    me=o.data; V=np.array([p.center[:] for p in me.polygons]); D=np.stack([V[:,0]*math.cos(math.radians(a))+V[:,1]*math.sin(math.radians(a)) for a in(-36,90,234)],1); w=D.argmax(1); out=[]
    for i,n in enumerate(('out_lot','out_main','out_trail')):
        q=o.copy(); q.data=me.copy(); q.name=n; sc.collection.objects.link(q); bm=bmesh.new(); bm.from_mesh(q.data); bm.faces.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[f for f in bm.faces if w[f.index]!=i],context='FACES'); bm.to_mesh(q.data); bm.free(); q.data.color_attributes.active_color=q.data.color_attributes['c']; used={p.material_index for p in q.data.polygons}; print('PART',n,sum(len(p.vertices)-2 for p in q.data.polygons),'triangles',len(used),'materials'); out.append(q)
    return [w_ for q in out for w_ in peel(q)]
PLAIN={'apron':'concrete','lot':'asphalt','street':'asphalt','bank':'snow','trail':'snow'}
def peel(q):
    """the four special grounds leave as objects of their own"""
    L=[q]
    for sp,plain in PLAIN.items():
        i=next((i for i,m in enumerate(q.data.materials) if m.name.split('.')[0]==sp),-1)
        if i<0 or not any(p.material_index==i for p in q.data.polygons): continue
        o=q.copy(); o.data=q.data.copy(); o.name=sp+q.name[3:]; sc.collection.objects.link(o)
        for ob,keep in((o,True),(q,False)): bm=bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.delete(bm,geom=[f for f in bm.faces if (f.material_index==i)!=keep],context='FACES'); bm.to_mesh(ob.data); bm.free(); ob.data.color_attributes.active_color=ob.data.color_attributes['c']
        for k in range(len(o.data.materials)): o.data.materials[k]=bpy.data.materials.get(plain) or bpy.data.materials.new(plain)
        for p in o.data.polygons: p.material_index=0
        L.append(o)
    return L
def outside_ground(x,y):
    """is this open ground a visitor can stand on? the page needs light there for the people and the rides"""
    a,b=OL.local(OL.LOT,x,y)
    if -19<a<26.5 and 37<b<85.2: return True
    a,b=OL.local(OL.YARD,x,y)
    if abs(a)<21.6 and 34<b<60: return True
    a,b=OL.local(OL.TRAIL,x,y)
    if 36<b<77.5 and abs(a-OL.tc(b))<OL.thalf(b)+1.6: return True
    return abs(x)<8 and 36<y<45.5 or ENDS[0]-.3<x<ENDS[1]+.3 and 44.9<y<58.2
