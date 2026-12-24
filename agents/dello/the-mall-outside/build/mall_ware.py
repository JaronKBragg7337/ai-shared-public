# The warehouse behind the crew doors, and the back lot behind that. Drawn after mall_outside.py. Numbers come from ware/w_layout.py.
sys.path.insert(0,HERE+'/ware'); import w_layout as WL; importlib.reload(WL)
TILE.update(wfloor=1.,wcorr=1.,wbox=1.,byard=2.5,bulb=1.,sealed=3.0)
RUN=[]; BAY=[]; FRAME=[]; PLAT=[]; WSIGN=[]; WPLANTS=[]; WFAN=[]; BULB=[]; BLAMP=[]
RACKB=(.030,.095,.30); BEAM=(.62,.185,.022); STEELW=(.60,.585,.55); GREYD=(.36,.37,.365)
hround=lambda v:r2(v%360)
def run(x,y,z,L,d,t,face=180): p=P3(x,y,z); RUN.append(dict(s=CUR[0],x=r2(p.x),y=r2(p.y),z=r2(p.z),h=hround(rot()+face),len=r2(L),d=r2(d),t=r2(t)))
def bay(x,y,z,w,d,t,face=180): p=P3(x,y,z); BAY.append(dict(s=CUR[0],x=r2(p.x),y=r2(p.y),z=r2(p.z),h=hround(rot()+face),w=w,d=d,t=t))
def frame_(x,y,z,face): p=P3(x,y,z); FRAME.append(dict(x=r2(p.x),y=r2(p.y),z=r2(p.z),h=hround(rot()+face),w=1.2,t=.75))
def wsign(t,x,y,z,w,h,face,c,k='name'): p=P3(x,y,z); WSIGN.append(dict(t=t,x=r2(p.x),y=r2(p.y),z=r2(p.z),w=w,h=h,r=hround(rot()+face),c=[round(q,3) for q in c],k=k))
def hexa(c,k=1.): return tuple(q*k for q in c)
# ============================================================ the corner in the mall
def ware_front(f0,hw):
    """the wall where the crew doors were: a wide doorway, the grey doors folded back, the clock and the bench where they always were"""
    D=WL.DOOR; H=2.82
    for s in(-1,1):
        wall((s*D,f0),(s*(hw+.1),f0),0,1.0,lambda:B.set(GREEN,.45),(0,0)); wall((s*D,f0),(s*(hw+.1),f0),1.0,5.0,lambda:B.set(CREAM,.75),(0,0)); brass(); B.box(s*(D+hw+.09)/2,f0-.02,1.0,hw-D-.09,.05,.05); wall_solid((s*(D+.02),f0+.1),(s*(hw+.1),f0+.1),.3)
        B.set((.10,.20,.155),.45); B.box(s*(D+.035),f0+.10,0,.13,.34,H+.04)                 # the steel frame, wall-deep
        B.set((.62,.62,.60),.3,1); B.box(s*(D-.035),f0+.10,0,.012,.34,1.2)                    # a bright strip where carts have rubbed
    wall((-D,f0),(D,f0),H,5.0,lambda:B.set(CREAM,.75),(0,0)); B.set((.10,.20,.155),.45); B.box(0,f0+.10,H-.06,2*D+.20,.34,.16)
    # the sign: a painted steel board, lit from its own top edge
    B.set((.030,.055,.075),.42); B.box(0,f0-.075,3.02,5.3,.11,1.34,.015); brass(.25); [B.box(0,f0-.135,z,5.22,.014,.022) for z in(3.045,4.315)]; B.set((1,.9,.72),.4,mat='cove'); B.box(0,f0-.10,4.375,5.0,.05,.02)
    sign(0,f0-.142,3.83,4.7,.62,'THE WAREHOUSE','letters'); sign(0,f0-.142,3.27,3.5,.27,'Everything we ever made','gold'); lamp(0,f0-.45,4.75,4.2,.2,70,shape=False,tilt=(-22,0)); sign(-2.3,f0-.06,2.0,.9,.9,'clock','clock'); spot('crew3',0,f0-.7,180)
    oak(); B.box(2.35,f0-.3,.40,1.3,.46,.07,.02); B.set(INK,.5); [B.box(2.35+d,f0-.3,0,.06,.38,.40) for d in(-.5,.5)]; solid(2.35,f0-.3,1.3,.5,0,.5); seat(2.35,f0-.32,.47,180)
    passage(f0,hw)
def leaf(s):
    """one of the two grey steel doors, standing open"""
    w=WL.DOOR-.03; H=2.78
    with B.at(s*(WL.DOOR-.02),WL.F0+.30,0,90-s*3):
        G_=(.36,.42,.385); y0,y1=-.025,.025; wx0,wx1=.55,.95; wz0,wz1=1.30,2.05; xs=[0,wx0,wx1,w]; zs=[.012,.34,wz0,wz1,H]
        for y in(y0,y1):
            for i in range(3):
                for j in range(4):
                    if i==1 and j==2: continue
                    B.set((.62,.62,.60),.32,1) if j==0 else B.set(G_,.42); B.poly([(xs[i],y,zs[j]),(xs[i+1],y,zs[j]),(xs[i+1],y,zs[j+1]),(xs[i],y,zs[j+1])],toward=(w/2,y*99,1.4))
        B.set(G_,.42); [B.poly([(x,y0,.012),(x,y1,.012),(x,y1,H),(x,y0,H)],away=(w/2,0,1.4)) for x in(0,w)]; B.poly([(0,y0,H),(w,y0,H),(w,y1,H),(0,y1,H)],toward=(0,0,99))
        B.set((.62,.62,.60),.3,1); [B.box((wx0+wx1)/2,0,z,wx1-wx0+.06,.07,.03) for z in(wz0-.03,wz1)]; [B.box(x,0,wz0,.03,.07,wz1-wz0) for x in(wx0-.015,wx1+.015)]; [B.box(wx0+(wx1-wx0)*t,0,wz0,.004,.004,wz1-wz0) for t in(.25,.5,.75)]; [B.box((wx0+wx1)/2,0,wz0+(wz1-wz0)*t,wx1-wx0,.004,.004) for t in(.2,.4,.6,.8)]
        for e in(-1,1): B.box(w/2,e*.075,1.0,w*.8,.035,.045,.01); [B.box(w/2+q*w*.36,e*.045,.985,.06,.05,.075,.008) for q in(-1,1)]
        solid(w/2,0,w,.10,0,2.8)
def passage(f0,hw):
    """a wide hall, fourteen metres long: plain warm walls for pictures, terrazzo that turns into sealed concrete"""
    y0,y1,H,jt=f0+.27,WL.Y0,4.2,30.2; B.tex('terrazzo'); Q([(-hw,f0),(hw,f0),(hw,jt),(-hw,jt)],0); B.tex('sealed',(.70,.69,.67)); Q([(-hw,jt),(hw,jt),(hw,y1),(-hw,y1)],0); brass(); B.box(0,jt,-.02,2*hw,.05,.0215)
    B.set(WHITE,.85); Q([(-hw,y0),(hw,y0),(hw,y1),(-hw,y1)],H,False)
    for s in(-1,1): wall((s*WL.DOOR,y0),(s*hw,y0),0,H,lambda:B.set(CREAM,.75),(0,60)); leaf(s)
    wall((-WL.DOOR,y0),(WL.DOOR,y0),2.82,H,lambda:B.set(CREAM,.75),(0,60))
    PL=(.80,.735,.635)
    for s in(-1,1):
        wall((s*hw,y0),(s*hw,y1),0,.62,lambda:B.set(GREEN,.45),(0,32)); wall((s*hw,y0),(s*hw,y1),.62,H,lambda:B.set(PL,.82),(0,32)); L=y1-y0; m=(y0+y1)/2; oak(); B.box(s*(hw-.03),m,.62,.06,L,.07); B.set(tuple(q*.5 for q in STONE),.6); B.box(s*(hw-.012),m,0,.024,L,.12); brass(.25); B.box(s*(hw-.012),m,2.70,.024,L,.035); wall_solid((s*(hw+.1),y0),(s*(hw+.1),y1),.2,0,4.2)
        for i in range(9):
            y=27.1+1.45*i; frame_(s*(hw-.02),y,2.10,90 if s>0 else -90)
            if i: frame_(s*(hw-.02),y,1.15,90 if s>0 else -90)
            brass(.25); B.cyl((s*hw,y,2.98),(s*(hw-.30),y,3.06),.010,seg=5,caps=False); B.cyl((s*(hw-.30),y-.16,3.03),(s*(hw-.30),y+.16,3.03),.034,seg=8); B.set((1,.93,.8),.3,mat='glow'); B.box(s*(hw-.29),y,2.992,.03,.28,.006); lamp(s*(hw-.34),y,3.0,.05,.34,13,(1,.86,.66),shape=False,tilt=(0,s*24))
    for y in(28.4,32.2,36.0): B.set(INK,.4); B.box(0,y,H-.045,1.7,.20,.045); lamp(0,y,H-.05,1.6,.14,46)
    # the far end: a steel frame, with the sign you see on the way back
    B.set((.10,.20,.155),.45); [B.box(s*(hw-.05),y1-.06,0,.10,.12,H) for s in(-1,1)]; B.box(0,y1-.06,H-.14,2*hw,.12,.14)
# ============================================================ inside
def cell(k): u,v=(k%4)/4,(k//4)/2; e=.004; return u+e,1-v-.5+e,u+.25-e,1-v-e       # x0,y0,x1,y1 of picture k, y up
def box_(x,y,z,w,d,h,k,rz=0,top=7,tint=(1,1,1)):
    """a carton, crate or wrapped pallet out of the picture sheet"""
    with B.at(x,y,z,rz):
        B.tex('wbox',tint); a,b,c,e=cell(k)
        for (p,q) in(((-w/2,-d/2),(w/2,-d/2)),((w/2,-d/2),(w/2,d/2)),((w/2,d/2),(-w/2,d/2)),((-w/2,d/2),(-w/2,-d/2))): B.poly([(*p,0),(*q,0),(*q,h),(*p,h)],uv=[(a,b),(c,b),(c,e),(a,e)],away=(0,0,h/2))
        a,b,c,e=cell(top); B.poly([(-w/2,-d/2,h),(w/2,-d/2,h),(w/2,d/2,h),(-w/2,d/2,h)],uv=[(a,b),(c,b),(c,e),(a,e)],toward=(0,0,99))
def pallet(x,y,z,w=1.1,d=.8,rz=0,full=False):
    with B.at(x,y,z,rz):
        B.tex('roughwood',(1.35,1.15,.95))
        if full:
            [B.box(0,-d/2+d*(i+.5)/6,.10,w,d/6-.03,.022) for i in range(6)]; [B.box(q*(w/2-.05),0,.022,.09,d,.078) for q in(-1,0,1)]; [B.box(0,q*(d/2-.05),0,w,.09,.022) for q in(-1,0,1)]
        else: B.box(0,0,.085,w,d,.035); [B.box(q*(w/2-.05),0,0,.09,d,.085,skip='+z') for q in(-1,0,1)]
def load(x,y,z,R,w=1.15,d=.72,hmax=1.35,rz=0):
    """something on a pallet, high up where nobody reaches"""
    pallet(x,y,z,w,d,rz); k=R.choice((0,0,1,2,2,3,4,5,6)); h=min(hmax,R.uniform(.7,1.3)); g=R.uniform(.82,1.08); box_(x,y,z+.12,w*R.uniform(.86,.98),d*R.uniform(.88,.98),h,k,rz,2 if k==2 else 3 if k==3 else 7,(g,g,g))
def rack(n,dep,kinds,top,R,panel=True,storage=(2.6,)):
    """n lengths of pallet rack. x runs along it, the back is at y=0, it faces -y. Its low boards become runs"""
    L=n*WL.MOD; X=[-L/2+i*WL.MOD for i in range(n+1)]; f=-dep+.035
    for x in X:
        B.set(RACKB,.42); [B.box(x,y,0,.075,.07,top,skip='-z') for y in(f,-.035)]; [B.box(x,y,0,.13,.12,.012) for y in(f,-.035)]; z=.18
        while z<top-.5: B.beam((x,f+.03,z),(x,-.07,z+.55),.025,.035,caps=False); B.beam((x,-.07,z+.55),(x,f+.03,z+.62),.025,.035,caps=False); z+=1.24
    for i in range(n):
        x=(X[i]+X[i+1])/2; w=WL.MOD-.08; lv=[(.35,.6),(1.05,.6),(1.75,.72)] if kinds[i]=='a' else [(.35,1.0),(1.45,1.02)]
        for z,t in lv:
            B.set(BEAM,.40); B.box(x,f,z-.095,w,.05,.095); B.tex('roughwood',(2.3,1.95,1.5)); B.poly([(x-w/2,-dep+.06,z),(x+w/2,-dep+.06,z),(x+w/2,-.01,z),(x-w/2,-.01,z)],toward=(x,0,99)); B.poly([(x-w/2,-dep+.06,z-.05),(x+w/2,-dep+.06,z-.05),(x+w/2,-.01,z-.05),(x-w/2,-.01,z-.05)],toward=(x,0,-99)); run(x,-dep+.03,z,w-.02,dep-.05,t)
        if panel: B.set((.50,.48,.44),.7); B.poly([(x-w/2,-.012,.10),(x+w/2,-.012,.10),(x+w/2,-.012,2.45),(x-w/2,-.012,2.45)],toward=(x,-9,1.2)); B.poly([(x-w/2,.0,.10),(x+w/2,.0,.10),(x+w/2,.0,2.45),(x-w/2,.0,2.45)],toward=(x,9,1.2))
        for j,z in enumerate(storage):
            B.set(BEAM,.40); [B.box(x,y,z-.11,w,.05,.11) for y in(f,-.035)]; B.tex('roughwood',(1.2,1.05,.9)); [B.poly([(x-w/2,-dep+.06,q),(x+w/2,-dep+.06,q),(x+w/2,-.06,q),(x-w/2,-.06,q)],toward=(x,0,s*99)) for q,s in((z,1),(z-.03,-1))]
            for q in(-1,1):
                if R.random()<.86: load(x+q*.64+R.uniform(-.04,.04),-dep/2,z,R,1.12,dep-.02,(storage[j+1]-z-.35) if j+1<len(storage) else 1.3)
        B.set(BEAM,.4); 
    solid(0,-dep/2,L+.08,dep,0,2.36)
def district(id,name,s,i,col):
    """one of six: open to the aisle, racks on three sides, low platforms and free floor between them"""
    D=WL.depth(s); R=random.Random(100+i*7+s); ox,oy=s*WL.AISLE,WL.mid(i); CUR[0]=id; hp=WL.PITCH/2
    with B.at(ox,oy,0,-90*s):
        p=P3(0,0); ZONE.append(dict(id=id,name=name,w=r2(WL.PITCH-.2),cx=r2(p.x),cy=r2(p.y),z=0.,r=r2(math.radians(rot())),d=r2(D-.1))); spot(id,-6.63,-2.39,-40.4); spot('enter-'+id,-4.3,-2.0)
        with B.at(0,D-.28,0,0): rack(4,.80,('a','b','a','a') if i%2 else ('a','a','b','a'),5.6,R,panel=False,storage=(2.6,4.25))
        n=4 if s>0 else 5; m=4.2+n*WL.MOD/2
        for e in(-1,1):
            with B.at(e*(hp-.14),m,0,-90*e): rack(n,.70,('a','b','a','a','a')[:n] if e>0 else ('b','a','a','a','b')[:n] if n==5 else ('a','a','a','b'),4.1,R,storage=(2.6,))
        # the low stage by the aisle, and the two end caps
        def stage(x,y,w,d,h=.12):
            B.set(col,.5); [B.poly([(*a,0),(*b,0),(*b,h),(*a,h)],away=(x,y,h/2)) for a,b in(((x-w/2,y-d/2),(x+w/2,y-d/2)),((x+w/2,y-d/2),(x+w/2,y+d/2)),((x+w/2,y+d/2),(x-w/2,y+d/2)),((x-w/2,y+d/2),(x-w/2,y-d/2)))]; B.set(hexa(col,1.25),.5); ringq(x,y,h,w,d,w-.12,d-.12); B.tex('roughwood',(2.15,1.80,1.38)); Q([(x-w/2+.06,y-d/2+.06),(x+w/2-.06,y-d/2+.06),(x+w/2-.06,y+d/2-.06),(x-w/2+.06,y+d/2-.06)],h); bay(x,y,h,w,d,3.6); a,b=WL.dist(s,i,x-w/2,y-d/2),WL.dist(s,i,x+w/2,y+d/2); PLAT.append([r2(min(a[0],b[0])),r2(min(a[1],b[1])),r2(max(a[0],b[0])),r2(max(a[1],b[1])),h])
        stage(0,2.4,7,4); stage(-6.1,1.8,2,2,.14); stage(6.1,1.8,2,2,.14)
        if s>0: F_=[(-3.5,7.4,3,3),(0,7.4,2,2),(4.0,7.4,2,2),(-3.4,11.9,3,3),(3.4,11.9,3,3)]
        else: stage(0,13.2,7,4); F_=[(-3.4,7.7,3,3),(3.4,7.7,3,3)]
        for x,y,w,d in F_: bay(x,y,0,w,d,3.6); a,b=WL.dist(s,i,x-w/2,y-d/2),WL.dist(s,i,x+w/2,y+d/2); MARK.append([r2(min(a[0],b[0])),r2(min(a[1],b[1])),r2(max(a[0],b[0])),r2(max(a[1],b[1]))])
        # its name, on a board you can read from every side
        z=4.95; w=4.0; e_=3.2; h=.98; c=.40; B.set(hexa(col,.55),.5); [B.box(0,c+q*(e_/2-.035),z,w,.07,h) for q in(-1,1)]; [B.box(q*(w/2-.035),c,z,.07,e_-.14,h) for q in(-1,1)]; B.set(hexa(col,1.2),.45)
        for zz in(z-.05,z+h): [B.box(0,c+q*(e_/2-.03),zz,w+.05,.12,.05) for q in(-1,1)]; [B.box(q*(w/2-.03),c,zz,.12,e_-.18,.05) for q in(-1,1)]
        for x,y,ww,f in((0,c-e_/2-.006,w,180),(0,c+e_/2+.006,w,0),(-w/2-.006,c,e_,90),(w/2+.006,c,e_,-90)): wsign(name,x,y,z+h/2,ww-.12,h-.06,f,col)
        B.set(INK,.4); [B.cyl((q*(w/2-.05),c+e*(e_/2-.05),z+h),(q*(w/2-.05),c+e*(e_/2-.05),WL.H_CLEAR),.010,seg=4,caps=False) for q in(-1,1) for e in(-1,1)]
MARK=[]
def interior():
    W=WL; XL,XR,Y0,Y1=W.XL,W.XR,W.Y0,W.Y1; xm=(XL+XR)/2; Lw=XR-XL; ez,rz_=W.H_EAVE,W.H_RIDGE; zr=lambda x:rz_-(abs(x-xm)/(Lw/2))*(rz_-ez)
    # floor, in pieces, so the light picture can be sharp
    B.tex('wfloor'); xs=[XL,-11.5,-2.5,2.5,10.,XR]; ys=[Y0+(Y1-Y0)*k/4 for k in range(5)]; [B.poly([(a,c,0),(b,c,0),(b,d,0),(a,d,0)],uv=[(0,0)]*4,toward=(a,c,99)) for a,b in zip(xs,xs[1:]) for c,d in zip(ys,ys[1:])]
    # walls: a painted concrete foot, ribbed steel above it
    FOOT=(.52,.50,.46); RIB=(.74,.71,.645)
    def side_wall(a,b,holes=(),toward=None,z1=9.4):
        t=toward; wall(a,b,0,1.1,lambda:B.set(FOOT,.75),t,[(p,q,0,1.1) for p,q,_,_ in holes]); wall(a,b,1.1,z1,lambda:B.set(RIB,.55,mat='wcorr'),t,[(p,q,1.1,r) for p,q,_,r in holes])
    side_wall((XL,Y0),(XR,Y0),[(-W.HW-XL,W.HW-XL,0,4.2)],toward=(xm,60)); side_wall((XL,Y1),(XR,Y1),[(-W.BACK-XL,W.BACK-XL,0,W.BACKH)],toward=(xm,60)); side_wall((XL,Y0),(XL,Y1),toward=(0,60),z1=ez+.05); side_wall((XR,Y0),(XR,Y1),toward=(0,60),z1=ez+.05)
    for y in(Y0,Y1): B.set(RIB,.55,mat='wcorr'); B.poly([(XL,y,9.4),(XR,y,9.4),(XR,y,ez),(xm,y,rz_),(XL,y,ez)],toward=(xm,60,9))
    [wall_solid(a,b,.3,0,9) for a,b in(((XL-.1,Y0),(XL-.1,Y1)),((XR+.1,Y0),(XR+.1,Y1)),((XL,Y0-.1),(-W.HW-.02,Y0-.1)),((W.HW+.02,Y0-.1),(XR,Y0-.1)),((XL,Y1+.15),(-W.BACK,Y1+.15)),((W.BACK,Y1+.15),(XR,Y1+.15)))]
    # the roof: ribbed deck with long skylights in it
    SK=[]; ny=6
    for h_ in(-1,1):
        X=sorted([xm]+[xm+h_*q for q in(4.4,6.0,13.4,15.0,Lw/2)]); 
        for k in range(ny):
            ya,yb=Y0+(Y1-Y0)*k/ny,Y0+(Y1-Y0)*(k+1)/ny; Ys=[ya,ya+1.3,yb-1.3,yb]
            for a,b in zip(X,X[1:]):
                for j,(c,d) in enumerate(zip(Ys,Ys[1:])):
                    sky=j==1 and round(abs(a-xm)+abs(b-xm),1) in(10.4,28.4); q=[(a,c,zr(a)),(b,c,zr(b)),(b,d,zr(b)),(a,d,zr(a))]
                    if sky: B.set((.80,.90,.95),.04,mat='roofglass'); B.poly(q,toward=(a,c,-99)); B.set(STEELW,.5); m=((a+b)/2,(c+d)/2); [B.poly([(*p[:2],p[2]),(*r[:2],r[2]),(*r[:2],r[2]-.16),(*p[:2],p[2]-.16)],toward=(*m,p[2]-.1)) for p,r in zip(q,q[1:]+q[:1])]; [B.beam((a,c+(d-c)*t,zr(a)-.03),(b,c+(d-c)*t,zr(b)-.03),.045,.06,caps=False) for t in(1/3,2/3)]
                    else: B.set((.70,.68,.63),.6,mat='wcorr'); B.poly(q,toward=(a,c,-99))
    # steel: trusses across, purlins along
    ty=[W.mid(0),W.mid(0)+W.PITCH/2,W.mid(1),W.mid(1)+W.PITCH/2,W.mid(2)]; n=16; X=[XL+Lw*k/n for k in range(n+1)]; zb=W.H_CLEAR
    for y in ty:
        B.set(STEELW,.5); [B.beam((XL,y,zb),(xm,y,zb),.13,.15,caps=False),B.beam((xm,y,zb),(XR,y,zb),.13,.15,caps=False)]; [B.beam((a,y,zr(a)-.20),(b,y,zr(b)-.20),.13,.15,caps=False) for a,b in((XL,xm),(xm,XR))]
        for k in range(n): a,b=X[k],X[k+1]; m=(a+b)/2; B.beam((a,y,zb),(m,y,zr(m)-.2),.055,.055,caps=False); B.beam((m,y,zr(m)-.2),(b,y,zb),.055,.055,caps=False)
        for s in(-1,1): xx=XL+.13 if s<0 else XR-.13; B.box(xx,y,0,.24,.24,zb+.2,skip='-z'); solid(xx,y,.26,.26,0,3)
    for x in(XL+3.2,XL+6.4,XL+9.6,XL+13,xm-3.2,xm,xm+3.2,XR-13,XR-9.6,XR-6.4,XR-3.2): B.set(STEELW,.5); B.beam((x,Y0,zr(x)-.07),(x,Y1,zr(x)-.07),.07,.13,caps=False)
    for k in(1,2):      # columns stand in the gap between two racks
        y=Y0+.1+W.PITCH*k
        for x in(-11.5,10.0): B.set(STEELW,.5); B.box(x,y,0,.20,.20,zb,skip='-z,+z'); solid(x,y,.22,.22,0,3)
        for x in(-3.0,3.0): B.set(STEELW,.5); B.box(x,y,0,.22,.22,zb,skip='-z,+z'); B.set((.72,.50,.03),.5); B.box(x,y,0,.27,.27,1.15,.02); B.set((.03,.03,.032),.6); [B.box(x,y,z,.276,.276,.12) for z in(.22,.56,.90)]; solid(x,y,.30,.30,0,3)
    # lamps
    for x in W.LAMPX:
        for y in W.LAMPY:
            z=W.LAMPZ; B.set((.055,.06,.065),.45); B.lathe([(.05,.30),(.115,.28),(.12,.14),(.21,.06),(.235,.0),(.215,-.015)],x,y,z,14); B.set((.055,.06,.065),.45); B.cyl((x,y,z+.30),(x,y,zr(x)-.1),.010,seg=4,caps=False); B.set((1,.93,.8),.3,mat='glow'); B.poly([(x+.215*math.cos(a/14*math.tau),y+.215*math.sin(a/14*math.tau),z-.012) for a in range(14)],toward=(x,y,z-9)); lamp(x,y,z-.02,.34,.34,float(os.environ.get('HIBAY','190')),(1,.885,.72),shape=False)
    # a round air duct, a red sprinkler pipe, cable tray
    B.set((.62,.62,.60),.38,1); [B.cyl((x,Y0+.2,8.95),(x,Y1-.2,8.95),.33,seg=14,caps=False) for x in(-5.2,)]; [B.cyl((-5.2,y,8.95),(-5.2,y+.06,8.95),.35,seg=14,caps=False) for y in(Y0+4+7.3*k for k in range(6))]; [B.box(-5.2,y,8.50,.55,.35,.16) for y in(Y0+7.3*k+.8 for k in range(6))]; B.set((.42,.035,.028),.45); B.cyl((4.6,Y0+.1,8.72),(4.6,Y1-.1,8.72),.045,seg=6,caps=False); [B.cyl((XL+.3,y,8.74),(XR-.3,y,8.74),.024,seg=5,caps=False) for y in(Y0+3.65+7.32*k+.6 for k in range(6))]
    # the office over the way in, with its lights on
    B.set((.66,.62,.54),.65); y=Y0+2.3; B.box(0,Y0+1.15,4.75,11.2,2.3,.22); B.poly([(-5.6,y,4.97),(5.6,y,4.97),(5.6,y,5.75),(-5.6,y,5.75)],toward=(0,99,5)); B.poly([(-5.6,y,7.35),(5.6,y,7.35),(5.6,y,7.9),(-5.6,y,7.9)],toward=(0,99,7)); [B.poly([(s*5.6,Y0,4.97),(s*5.6,y,4.97),(s*5.6,y,7.9),(s*5.6,Y0,7.9)],toward=(s*99,Y0+1,6)) for s in(-1,1)]; B.set(STEELW,.5); B.box(0,Y0+1.2,7.9,11.5,2.5,.12)
    for k in range(6):
        a,b=-5.6+k*11.2/6,-5.6+(k+1)*11.2/6; B.set((.055,.06,.065),.45); B.box(a if k else a+.04,y,5.75,.08,.07,1.6); B.set((1,.80,.52),.4,mat='cove' if k not in(1,4) else 'vc'); 
        if k in(1,4): B.set((.60,.47,.30),.7)
        B.poly([(a+.04,y-.05,5.75),(b-.04,y-.05,5.75),(b-.04,y-.05,7.35),(a+.04,y-.05,7.35)],toward=((a+b)/2,99,6))
        B.set((.055,.06,.065),.45); B.box((a+b)/2,y,6.55,b-a,.05,.045)
    [lamp(q,y+.3,6.6,1.6,.4,46,(1,.80,.55),shape=False,tilt=(70,0)) for q in(-3.6,0,3.6)]; wsign('TO THE MALL',0,Y0+2.36,5.34,4.4,.52,0,(.03,.055,.075),'plain')
    # around the back door: rails, the rolled-up shutter, posts, the plate you roll over
    d=W.BACK; B.set((.60,.60,.58),.35,1); [B.box(s*(d+.05),Y1-.06,0,.14,.12,W.BACKH+.4) for s in(-1,1)]; B.cyl((-d-.2,Y1-.42,W.BACKH+.55),(d+.2,Y1-.42,W.BACKH+.55),.40,seg=16); B.set((.45,.46,.45),.45); B.box(0,Y1-.05,W.BACKH-.22,2*d,.05,.30); B.set((.055,.056,.058),.42); B.box(0,Y1+.02,-.03,2*d,.62,.036); [bollard(s*(d+.22),Y1-.75,0) for s in(-1,1)]
    sign(0,Y1-.06,7.75,1.5,1.5,'clock','clock'); wsign('THE BACK LOT',0,Y1-.04,6.62,4.6,.60,180,(.03,.055,.075),'plain')
    for s in(-1,1): B.set((.72,.50,.03),.5); B.box(s*(W.HW+.10),Y0+.05,0,.16,.10,4.2)
    for a in W.DIST: district(*a)
    CUR[0]='ware'; props()
def props():
    """what is lying about: a ladder on wheels, a pallet jack, pallets, cones, a packing bench"""
    R=random.Random(5); W=WL
    with B.at(-11.6,W.mid(0),0,0): ladder()
    with B.at(-10.9,W.mid(1),0,4): jack()
    x,y=-5.95,W.Y0+.70      # stacked empty pallets by the front wall, in the gap beside the first stand
    [pallet(x+R.uniform(-.02,.02),y+R.uniform(-.02,.02),k*.122,1.15,.9,90+R.uniform(-3,3),k==6) for k in range(7)]; solid(x,y,.95,1.2,0,.95)
    
    with B.at(5.92,W.Y0+1.06,0,-90): bench(0,0)
    [cone(*q) for q in((-5.62,W.Y1-1.72),(5.72,W.Y1-1.66),(3.95,W.mid(1)-4.6))]
    x,y=5.92,W.Y1-.72; [pallet(x,y,k*.122,1.15,.9,88+k*1.3,k==4) for k in range(5)]; box_(x,y,.62,.9,.7,.62,96,4); solid(x,y,.95,1.2,0,1.2)
    x,y=-5.95,W.Y1-.72; pallet(x,y,0,1.15,.9,93,True); box_(x,y,.122,1.02,.82,1.15,92,3,2); solid(x,y,.95,1.2,0,1.3)
    B.set((.42,.035,.028),.4); [(B.cyl((x,y,.55),(x,y,1.02),.085,seg=10),B.cyl((x,y,1.02),(x,y,1.13),.03,seg=6)) for x,y in((W.HW+.55,W.Y0+.14),(-W.BACK-1.1,W.Y1-.14))]
def ladder():
    """a rolling warehouse ladder, seven steps"""
    Y_=(.70,.47,.03); B.set(Y_,.4); n=7; run_=.24; rise=.27
    for s in(-1,1): B.beam((0,s*.33,.10),(n*run_,s*.33,n*rise+.10),.035,.035,caps=False); B.beam((n*run_+.55,s*.33,.08),(n*run_+.55,s*.33,n*rise+1.05),.035,.035); B.beam((-.05,s*.33,.10),(n*run_+.55,s*.33,.10),.035,.035); B.beam((0.05,s*.33,.95),(n*run_,s*.33,n*rise+1.0),.03,.03); B.beam((n*run_,s*.33,n*rise+1.0),(n*run_+.55,s*.33,n*rise+1.03),.03,.03); [B.beam((k*run_,s*.33,k*rise+.10),(k*run_,s*.33,k*rise+1.0),.022,.022,caps=False) for k in(1,3,5,7)]; B.beam((n*run_,s*.33,n*rise+.1),(n*run_+.55,s*.33,.12),.03,.03,caps=False)
    B.set((.20,.21,.215),.6); [B.box(k*run_+.06,0,k*rise+.085,.24,.62,.03) for k in range(1,n)]; B.box(n*run_+.27,0,n*rise+.085,.58,.64,.03); B.set((.03,.03,.032),.8); [B.cyl((x,s*.33-.02,.06),(x,s*.33+.02,.06),.06,seg=10) for x in(-.05,n*run_+.55) for s in(-1,1)]
    solid(n*run_/2+.3,0,n*run_+.8,.75,0,2)
def jack():
    """a hand pallet jack with a load on it"""
    C_=(.55,.045,.035); B.set(C_,.4); [B.box(.58,s*.185,.07,1.12,.15,.055,.01) for s in(-1,1)]; B.box(-.06,0,.07,.20,.54,.12,.01); B.box(-.10,0,.19,.12,.42,.34,.02); B.cyl((-.16,0,.20),(-.20,0,.62),.055,seg=10); B.set((.10,.10,.105),.5); B.beam((-.20,0,.60),(-.52,0,1.18),.035,.035); B.lathe([(.0,-.02),(.022,-.02),(.022,.02),(0,.02)],-.54,0,1.2,8,'x'); [B.beam((-.52,0,1.16),(-.56,s*.17,1.24),.025,.025) for s in(-1,1)]; B.beam((-.56,-.17,1.24),(-.56,.17,1.24),.028,.028); B.set((.04,.04,.042),.8); [B.cyl((-.17,s*.09-.035,.09),(-.17,s*.09+.035,.09),.09,seg=12) for s in(-1,1)]; [B.cyl((1.02,s*.185-.05,.04),(1.02,s*.185+.05,.04),.04,seg=8) for s in(-1,1)]
    pallet(.60,0,.125,1.1,.85,0,True); box_(.60,0,.247,1.0,.78,.78,0,2); box_(.5,.02,1.027,.52,.42,.36,6,14); solid(.45,0,1.5,.9,0,1.3)
def cone(x,y): B.set((.03,.03,.032),.8); B.box(x,y,0,.34,.34,.03); [(B.set(c,.55),B.lathe(q,x,y,.03,12)) for c,q in(((.72,.17,.02),[(.125,0),(.092,.17)]),((.80,.79,.75),[(.092,.17),(.064,.31)]),((.72,.17,.02),[(.064,.31),(.026,.50),(0,.505)]))]; solid(x,y,.26,.26,0,.6)
def bench(x,y):
    """a packing bench: brown paper on a roll, tape, a box half packed"""
    B.set(RACKB,.45); [B.box(x+a*.80,y+b*.26,0,.05,.05,.86) for a in(-1,1) for b in(-1,1)]; [B.box(x,y+b*.26,.80,1.65,.04,.06) for b in(-1,1)]; oak(); B.box(x,y,.86,1.8,.66,.045,.006); B.box(x,y,.22,1.62,.5,.025); box_(x-.45,y+.02,.905,.44,.34,.30,6,8); box_(x+.1,y,.245,.55,.4,.36,1); box_(x-.55,y,.245,.4,.36,.30,4); B.set((.45,.30,.17),.85); B.cyl((x+.18,y+.10,1.02),(x+.78,y+.10,1.02),.085,seg=12); B.set((.36,.37,.365),.4,1); [B.box(x+q,y+.10,.905,.02,.10,.14) for q in(.15,.81)]; B.set((.70,.47,.03),.4); B.cyl((x+.05,y-.18,.945),(x+.05,y-.13,.945),.045,seg=10); solid(x,y,1.8,.7,0,1.1)
# ============================================================ the shell, seen from Main Street and the trail
def ware_shell():
    W=WL; g=.36; X0,X1,Y0,Y1=W.XL-g,W.XR+g,W.Y0-.3,W.Y1+.3; H=10.9; t=(.78,.75,.70)
    def face(a,b,out):
        L=math.dist(a,b); n=max(1,round(L/7.3)); 
        for k in range(n):
            p,q=[(a[0]+(b[0]-a[0])*e,a[1]+(b[1]-a[1])*e) for e in(k/n,(k+1)/n)]; j=.96+.05*((k*7)%3); B.tex('sealed',tuple(v*j for v in t)); B.poly([(*p,-.08),(*q,-.08),(*q,H),(*p,H)],toward=(*out,5))
        an=math.degrees(math.atan2(b[1]-a[1],b[0]-a[0])); ux,uy=(b[0]-a[0])/L,(b[1]-a[1])/L; nx,ny=(uy,-ux) if (out[0]-a[0])*uy-(out[1]-a[1])*ux>0 else (-uy,ux)
        with B.at((a[0]+b[0])/2,(a[1]+b[1])/2,0,an):
            s=1 if (B.stack[-1]@Vector((0,1,0))-B.stack[-1]@Vector((0,0,0))).dot(Vector((*WL.world(nx,ny),0)))>0 else -1; B.set((.045,.12,.085),.5); B.box(0,s*.03,8.3,L,.06,.75); B.set((.62,.58,.52),.7); B.box(0,0,H-.1,L+.3,.6,.32); B.tex('snow'); B.box(0,0,H+.21,L+.3,.66,.10); [B.tex('sealed',tuple(v*1.04 for v in t)) and B.box(-L/2+L*k/n,s*.04,-.08,.34,.08,H-.05) for k in range(n+1)]
    face((X1,Y0),(X1,Y1),(99,60)); face((X0,Y0),(X0,Y1),(-99,60)); face((X0,Y0),(-8.9,Y0),(-15,0)); face((8.9,Y0),(X1,Y0),(15,0)); face((-8.9,36.0),(-8.9,Y0),(-99,37)); face((8.9,36.0),(8.9,Y0),(99,37))
# ============================================================ the back lot
def back_lot():
    W=WL; Yb=W.Y1+.3; XL,XR=W.XL-.36,W.XR+.36; B.tex('byard'); P=W.YD; ex=2.4
    G_=[(P[0][0]+ex,Yb-.1),(P[1][0]+ex,P[1][1]+ex),(P[2][0]-ex,P[2][1]+ex),(P[3][0]-ex,Yb-.1)]; nx=8; ny=8
    pt=lambda u,v:tuple((G_[3][k]*(1-u)+G_[0][k]*u)*(1-v)+(G_[2][k]*(1-u)+G_[1][k]*u)*v for k in(0,1))
    [B.poly([(*pt(i/nx,j/ny),-.05),(*pt((i+1)/nx,j/ny),-.05),(*pt((i+1)/nx,(j+1)/ny),-.05),(*pt(i/nx,(j+1)/ny),-.05)],uv=[(0,0)]*4,toward=(*pt(i/nx,j/ny),99)) for i in range(nx) for j in range(ny)]
    # the warehouse from behind: painted block, the big door, two dock doors, lamps
    H=10.9; d=W.BACK; h0,h1=-d-XL,d-XL; BL=(2.0,1.95,1.95)
    wall((XL,Yb),(XR,Yb),-.1,1.2,lambda:B.tex('block',(.75,1.05,1.05)),(0,999),[(h0,h1,-.1,1.2)]); wall((XL,Yb),(XR,Yb),1.2,H,lambda:B.tex('block',BL),(0,999),[(h0,h1,1.2,W.BACKH)]); B.set((.62,.58,.52),.7); B.box((XL+XR)/2,Yb,H-.1,XR-XL+.3,.6,.32); B.tex('snow'); B.box((XL+XR)/2,Yb,H+.21,XR-XL+.3,.66,.10)
    B.set((.10,.20,.155),.45); [B.box(s*(d+.10),Yb+.0,-.05,.24,.70,W.BACKH+.24) for s in(-1,1)]; B.box(0,Yb,W.BACKH,2*d+.44,.70,.24); [bollard(s*(d+.75),Yb+.75) for s in(-1,1)]; B.set((.10,.20,.155),.5); B.box(0,Yb+.95,W.BACKH+.55,2*d+2.4,1.9,.10); B.tex('snow'); B.box(0,Yb+.95,W.BACKH+.65,2*d+2.3,1.8,.09); [B.set(INK,.5) and B.cyl((s*(d+.9),Yb,W.BACKH+2.0),(s*(d+.9),Yb+1.75,W.BACKH+.66),.02,seg=5,caps=False) for s in(-1,1)]; lamp(0,Yb+.9,W.BACKH+.52,3.0,.3,260,(1,.86,.66))
    wsign('THE WAREHOUSE',0,Yb+.03,W.BACKH+2.25,5.4,.80,0,(.03,.055,.075),'plain')
    for x in(-9.6,-14.6):
        B.set((.50,.51,.50),.5); [B.box(x,Yb+.03+.012*(k%2),.95+k*.22,2.6,.05,.215) for k in range(14)]; B.set((.10,.20,.155),.45); [B.box(x+s*1.4,Yb+.05,.95,.18,.14,3.15) for s in(-1,1)]; B.box(x,Yb+.05,4.03,2.98,.14,.18); B.tex('concrete',KERB); B.box(x,Yb+.45,-.05,3.4,.9,.95); B.set((.72,.50,.03),.5); B.box(x,Yb+.91,.78,3.4,.02,.12); B.set((.03,.03,.032),.85); [B.box(x+s*1.1,Yb+.97,.30,.28,.14,.42,.02) for s in(-1,1)]; solid(x,Yb+.5,3.4,1.1,0,2.5); B.tex('snow'); 
        B.set((.055,.06,.065),.45); B.box(x,Yb+.18,4.75,.44,.30,.16); olamp(x,Yb+.36,4.72,.34,.2,190,(1,.84,.60),shape=True); BLAMP.append(P3(x,Yb+.36,4.72)[:])
        wsign('DOCK %d'%(1 if x>-10 else 2),x,Yb+.125,4.45,1.0,.26,0,(.03,.055,.075),'plain')
    # a fence with a broad top rail, at the right height for two elbows
    R=random.Random(12)
    def fence(a,b):
        L=math.dist(a,b); n=max(1,round(L/2.2)); an=math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))
        with B.at((a[0]+b[0])/2,(a[1]+b[1])/2,-.05,an):
            B.tex('roughwood',(1.15,1.02,.9)); [B.box(-L/2+L*k/n,0,-.08,.12,.12,1.14,skip='-z,+z') for k in range(n+1)]
            for k in range(n):
                xa,xb=-L/2+L*k/n,-L/2+L*(k+1)/n; B.tex('roughwood',(1.3,1.15,1.02)); [B.beam((xa,0,z+R.uniform(-.012,.012)),(xb,0,z+R.uniform(-.012,.012)),.045,.14,caps=False) for z in(.34,.72)]
            B.tex('plank',(2.9,2.4,2.0)); m=max(1,round(L/4.4)); [B.box(-L/2+L*(k+.5)/m,0,1.06,L/m-.012,.21,.045) for k in range(m)]
            solid(0,0,L+.1,.30,0,1.15); p,q=P3(-L/2,0),P3(L/2,0); EDGE.append([r2(p.x),r2(p.y),r2(q.x),r2(q.y),-.05])
    A_,B_,C_,D_=P; fence((A_[0],Yb),B_); fence(B_,C_); fence(C_,(D_[0],Yb)); fence((D_[0],Yb+.02),(XL-.1,Yb+.02))
    berm([(A_[0]+.55,Yb+1),(B_[0]+.55,B_[1]+.55)][::-1],.55,1.9,seed=71); berm([(B_[0]+.2,B_[1]+.55),(C_[0]-.2,C_[1]+.55)][::-1],.62,2.1,seed=72); berm([(C_[0]-.55,C_[1]+.3),(D_[0]-.55,Yb+.6)][::-1],.6,2.0,seed=73)
    heap(-37.0,86.6,1.5,1.9,1.1,91,8,8,2); solid(-37.0,86.6,2.4,3.0,0,1.2); heap(1.5,126.4,1.9,1.4,1.2,92,8,8,2); solid(1.5,126.4,3.0,2.2,0,1.2)
    # lamp posts and strings of bulbs
    for x,y in W.POSTS: fair_post(x,y)
    for a,b in W.STR: string(W.POSTS[a],W.POSTS[b])
    booth(-6.6,87.6); arch()
    CUR[0]='backlot'; [bay(x,y,-.05,w,dd,30.) for x,y,w,dd in W.BAYS]
    p=P3(-10.2,Yb-.05); ZONE.append(dict(id='backlot',name='The Back Lot',w=57.,cx=r2(p.x),cy=r2(p.y),z=0.,r=r2(math.radians(rot())),d=44.8)); spot('backlot',0,W.Y1-1.6); spot('enter-backlot',0,W.Y1-1.6)
    for k,x,y,s in(('spruce_a',-41.8,90,1.0),('spruce_b',-42.8,97,1.15),('spruce_c',-41.6,104.5,.9),('spruce_a',-43.6,111,1.2),('spruce_b',-41.9,118,1.0),('spruce_c',-43.2,125.4,1.12),('spruce_a',-38.5,132.2,1.05),('spruce_c',-30.4,133,1.2),('spruce_b',-23.2,131.9,.92),('spruce_a',-14.6,133.2,1.15),('spruce_c',-6.6,132.0,1.0),('spruce_b',.6,132.6,1.1),('bare_a',-19,134.5,1.1),('bare_b',-46.5,101,1.2),('bare_a',-46.8,115,1.15),('spruce_b',-28.0,82.0,.8)): X,Y_=WL.world(x,y); WPLANTS.append([k,X,Y_,-.07,(x*7.7+y*3.1)%6.28,s])
def fair_post(x,y):
    """a green iron post with two round lamps, and a hook for the strings"""
    I_=(.032,.066,.050); B.set(I_,.4); B.lathe([(.17,0),(.17,.05),(.15,.12),(.105,.20),(.072,.34),(.056,.6),(.044,4.35),(.0,4.42)],x,y,-.05,16); B.beam((x-.42,y,3.62),(x+.42,y,3.62),.035,.035); solid(x,y,.3,.3,0,3)
    for s in(-1,1): B.set(I_,.4); B.lathe([(.03,.0),(.055,.02),(.092,.055),(.095,.085)],x+s*.42,y,3.62,16); B.set((1,.93,.8),.3,mat='glow'); B.lathe([(.07,3.695),(.122,3.73),(.150,3.79),(.155,3.85),(.140,3.915),(.095,3.97),(.0,3.998)],x+s*.42,y,0,18)
    [olamp(x+s*.42,y,3.55,.26,.26,300,(1,.80,.55)) for s in(-1,1)]; BLAMP.append(P3(x,y,3.85)[:])
def string(a,b,z=4.28,sag=.55):
    """a wire with a warm bulb every sixty centimetres"""
    L=math.dist(a,b); n=max(3,round(L/.62)); f=lambda t:(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,z-4*sag*min(1,L/10)*t*(1-t)); B.set((.02,.02,.022),.8); m=max(4,round(L/1.6)); [B.beam(f(k/m),f((k+1)/m),.012,.012,caps=False) for k in range(m)]
    for k in range(1,n): p=f(k/n); BULB.append([r2(q) for q in P3(p[0],p[1],p[2]-.075)])
    q=f(.5); olamp(q[0],q[1],q[2]-.12,.3,.3,40+13*L,(1,.70,.40)) if L<9 else [olamp(*f(t)[:2],f(t)[2]-.12,.3,.3,20+6.5*L,(1,.70,.40)) for t in(.28,.72)]
def booth(x,y):
    """the ticket booth. It is free, so the sign says so"""
    with B.at(x,y,-.05,-90):
        a,b=1.9,1.7; RED,CR=(.42,.030,.026),(.80,.76,.66)
        for s in range(4):
            with B.at(0,0,0,s*90):
                w=a if s%2==0 else b; dd=(b if s%2==0 else a)/2
                for k in range(6): B.set(RED if k%2 else CR,.6); u0,u1=-w/2+w*k/6,-w/2+w*(k+1)/6; B.poly([(u0,-dd,0),(u1,-dd,0),(u1,-dd,1.02),(u0,-dd,1.02)],toward=(0,-99,.5))
                B.set(CR,.6); [B.box(q*(w/2-.05),-dd+.05,1.02,.10,.10,1.25) for q in(-1,1)]; B.box(0,-dd+.02,2.05,w,.06,.24)
                if s==2: B.set((.50,.36,.20),.7); B.poly([(-w/2,-dd+.01,1.02),(w/2,-dd+.01,1.02),(w/2,-dd+.01,2.1),(-w/2,-dd+.01,2.1)],toward=(0,-99,1.5)); B.poly([(-w/2,-dd+.02,1.02),(w/2,-dd+.02,1.02),(w/2,-dd+.02,2.1),(-w/2,-dd+.02,2.1)],toward=(0,99,1.5))
        oak(); B.box(0,-b/2-.10,1.0,a+.1,.36,.05,.01); B.box(0,0,.98,a-.12,b-.12,.03); n=8; hz=2.29
        for s in range(4):      # a striped roof
            with B.at(0,0,0,s*90):
                w=(a if s%2==0 else b)/2+.22; dd=(b if s%2==0 else a)/2+.22
                for k in range(n): u0,u1=-w+2*w*k/n,-w+2*w*(k+1)/n; B.set(RED if k%2 else CR,.75); B.poly([(u0,-dd,hz),(u1,-dd,hz),(u1*.12,-dd*.12,hz+.95),(u0*.12,-dd*.12,hz+.95)],toward=(0,-99,60)); B.poly([(u0,-dd,hz),(u1,-dd,hz),(u1,-dd,hz-.17),(u0,-dd,hz-.17)],toward=(0,-99,hz))
        brass(); B.lathe([(.12,0),(.10,.06),(.05,.12),(.09,.20),(0,.30)],0,0,hz+.92,10); B.set((1,.93,.8),.3,mat='glow'); B.lathe([(0,0),(.05,.03),(.05,.09),(0,.12)],0,0,2.0,8); lamp(0,0,1.98,.3,.3,60,(1,.78,.50),shape=False); solid(0,0,a+.1,b+.1,0,2.6); wsign('FREE RIDES',0,-b/2-.03,2.17,1.62,.20,180,(.42,.03,.026),'plain')
def arch():
    """over the way in from the warehouse door"""
    y=88.6; w=2.75
    for s in(-1,1): B.set((.42,.030,.026),.45); B.box(s*w,y,-.05,.20,.20,4.1); B.set((.80,.76,.66),.5); [B.box(s*w,y,z,.215,.215,.16) for z in(.5,1.3,2.1,2.9)]; brass(); B.lathe([(0,0),(.12,.06),(.14,.16),(.08,.28),(0,.32)],s*w,y,4.05,10); solid(s*w,y,.28,.28,0,3); B.tex('concrete',KERB); B.box(s*w,y,-.05,.42,.42,.16)
    B.set((.030,.055,.075),.45); B.box(0,y,3.18,2*w-.2,.12,.86); B.set((.42,.030,.026),.45); [B.box(0,y,z,2*w,.17,.08) for z in(3.10,4.02)]
    for s in(-1,1): wsign('THE BACK LOT' if s<0 else 'THE WAREHOUSE',0,y+s*.066,3.60,5.24,.82,90-90*s if s>0 else 180,(.03,.055,.075),'plain')
    for z in(3.14,4.06):
        for k in range(12):
            for e in(-1,1): BULB.append([r2(q) for q in P3(-w+.25+(2*w-.5)*k/11,y+e*.12,z)])
    [lamp(0,y+e*.6,3.5,4.4,.3,40,(1,.76,.46),shape=False,tilt=(e*-80,0)) for e in(-1,1)]
def ware():
    with corner(3):
        with use('ware'): interior()
        with use('out'): ware_shell()
        with use('back'): back_lot()
    CUR[0]='hall'
def ware_info():
    W=WL; f=lambda x,y:[r2(q) for q in W.world(x,y)]; x0,x1,y0,y1=-39.,18.9,W.F0,129.; d=f(0,W.F0); b=f((x0+x1)/2,y0); r=r2(math.radians(W.A-90))
    return dict(parts=['ware','back'],door=d,box=[*b,r,r2(x1-x0),r2(y1-y0)],a=W.A,pas=[W.HW,W.F0,W.Y0],hall=[W.XL,W.XR,W.Y0,W.Y1],aisle=W.AISLE,back=[W.BACK,W.BACKH],yard=[[r2(q) for q in p] for p in W.YD],plats=PLAT,lamps=dict(x=W.LAMPX,y=[r2(q) for q in W.LAMPY],z=W.LAMPZ),pitch=W.PITCH,dist=[[a,s,i,list(c)] for a,_,s,i,c in W.DIST],loop=list(W.LOOP),bays=[list(q) for q in W.BAYS],clamp=140)
def ware_weight(n,c):
    x,y=WL.local(c[0],c[1])
    if n=='wfloor': return 1.55
    if n=='wcorr': return .55 if c[2]>3 else .8
    if c[2]>8: return .4
    if c[2]>2.6: return .62
    return 1.
def back_weight(n,c):
    if n=='byard': return 1.2
    if n in('block','snow'): return .5 if c[2]>4 else .8
    return 1.
def ware_ground(x,y):
    """can something stand here? then the page needs to know the light"""
    a,b=WL.local(x,y)
    if abs(a)<WL.HW+1 and WL.F0<b<WL.Y0+1: return True
    if WL.XL-.5<a<WL.XR+.5 and WL.Y0-.5<b<WL.Y1+.5: return True
    P=WL.YD; return b>WL.Y1-1 and b<129.5 and a>-39.5 and a<WL._edge(b)+1

def ware_json(out):
    """what the page draws itself: words, bulbs, trees, the soft glow round the lamps"""
    v=lambda p:[r2(q) for q in p]
    from mathutils.bvhtree import BVHTree; dg=bpy.context.evaluated_depsgraph_get(); T=[BVHTree.FromObject(objs[n],dg) for n in('out','ware','back')]
    def lit(x,y):
        sun=sum(all(t.ray_cast(Vector((x,y,h)),SUND)[0] is None for t in T) for h in(.7,1.8,3.4))/3; b=(0,(x+2,y+2,7))
        for lx,ly,lz,w in OLAMP:
            d2=(lx-x)**2+(ly-y)**2+(lz-2)**2; q=w*max(.15,(lz-2)/math.sqrt(d2))/(9.87*d2)
            if q>b[0]: b=(q,(lx,ly,lz))
        return [1,r2(sun),r2(min(b[0],1.6)),r2((x*.37+y*.71)%1)],v(b[1])
    json.dump(dict(signs=WSIGN,bulbs=BULB,lamps=[v(q) for q in BLAMP],plants=[[k,r2(x),r2(y),z,r2(h),s,[1,1,1],*lit(x,y)] for k,x,y,z,h,s in WPLANTS],fan=v(WL.world(0,WL.mid(1)))+[7.35],gain=GAIN),open(out,'w'),separators=(',',':'))

GAIN={}
def gains():
    """the file format cuts colours off at 1. Where a picture is made brighter than it is, keep the factor apart and let the page multiply it back"""
    for n in('ware','back'):
        me=objs[n].data; L=len(me.loops); c=np.empty(L*4,np.float32); at=me.color_attributes['c']; at.data.foreach_get('color',c); c=c.reshape(-1,4); mi=np.empty(L,np.int32)
        for p in me.polygons: mi[p.loop_start:p.loop_start+p.loop_total]=p.material_index
        for i,m in enumerate(me.materials):
            q=mi==i; k=float(c[q,:3].max()) if q.any() else 0
            if k>1.001: c[q,:3]/=k; GAIN[n[0]+':'+m.name.split('.')[0]]=r2(k)
        at.data.foreach_set('color',c.ravel())
    print('GAIN',GAIN)
