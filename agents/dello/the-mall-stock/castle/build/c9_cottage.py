# castle aisle, round 2: the peasant cottage. Door side +x, long side along y, as before.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from c9_kit import *
DAUB=(1.70,1.64,1.56); TIM=(.92,.84,.78); X,Y,ZE=2.50,4.50,2.42; RID=5.02      # outer wall faces, wall top, top of the thatch at the ridge
nz=lambda *p:NZ.noise(Vector(p))
def shade(obs,f):
    """change the colour by place: damp at the foot, moss on the shady side"""
    for o in obs:
        me=o.data; a=me.color_attributes['c']; co=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); K_=np.array([f(Vector(p)) for p in co],np.float32); c=np.empty(len(a.data)*4,np.float32); a.data.foreach_get('color',c); c=c.reshape(-1,4)
        if a.domain=='CORNER': vi=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',vi); K_=K_[vi]
        c[:,:3]*=K_; a.data.foreach_set('color',c.ravel())
def wall_out(p):       # daub laid by hand: it swells between the posts and is never flat
    return .030*nz(p[0]*.55+3,p[1]*.8,p[2]*.8)+.014*nz(p[0]*2.1,p[1]*2.3,p[2]*2.3)
def cottage(id):
    W=C('walls',111); T=C('timbers',112); H=C('thatch',113); I=C('inside',114); P=C('props',115); S=random.Random(4)
    # ---- daub, laid panel by panel between the posts
    def panel(side,a0,a1,z0,z1,nu,nv,mat='daub',col=DAUB):       # side +x or -x; a = place along y
        k=1 if side>0 else -1; W.grid(lambda u,v:(lambda y,z:(k*(X+wall_out((k*X,y,z))),y,z))(a0+(a1-a0)*u,z0+(z1-z0)*v),nu,nv,mat,col,size=(abs(a1-a0),z1-z0),flip=k<0)
    def hole(side,y0,y1,z0,z1,depth=.20):       # the thickness of the wall seen in an opening
        k=side; q=lambda x,y,z:(k*x,y,z); W.tex('daub',tuple(v*.62 for v in DAUB)); x0,x1=X-depth,X+.012; m=(k*(X-.1),(y0+y1)/2,(z0+z1)/2)
        for A in (((y0,z0),(y1,z0)),((y1,z0),(y1,z1)),((y1,z1),(y0,z1)),((y0,z1),(y0,z0))): (a,b),(c_,d)=A; W.poly([q(x1,a,b),q(x1,c_,d),q(x0,c_,d),q(x0,a,b)],toward=m,uv=[(0,a+b),(0,c_+d),(.1,c_+d),(.1,a+b)])
    F0=.20; DY=(-2.02,-.96); DZ=2.06; W1=(-3.94,-3.26,1.06,1.64); W2=(.46,1.14,1.06,1.64); W3=(-.55,.05,1.10,1.60)
    def windowed(side,a0,a1,w): y0,y1,z0,z1=w; panel(side,a0,y0,F0,ZE,3,7); panel(side,y1,a1,F0,ZE,3,7); panel(side,y0,y1,F0,z0,3,3); panel(side,y0,y1,z1,ZE,3,3); hole(side,*w)
    windowed(1,-Y,-2.70,W1); panel(1,-2.70,DY[0],F0,ZE,3,7); panel(1,DY[0],DY[1],DZ,ZE,4,2); hole(1,*DY,.05,DZ,.24); panel(1,DY[1],.02,F0,ZE,4,7); windowed(1,.02,1.62,W2); panel(1,1.62,3.02,F0,ZE,5,7)
    windowed(-1,-1.45,.95,W3); panel(-1,-Y,-2.95,F0,ZE,5,6); panel(-1,-2.95,-1.45,F0,ZE,5,6); panel(-1,.95,2.70,F0,ZE,5,6); panel(-1,2.70,Y,F0,ZE,5,6)
    # the last panel at the front has lost a piece: the woven hazel shows
    a0,a1=3.02,Y; cy,cz=3.80,1.62; ca=[math.atan2(z-cz,y-cy)%math.tau for y in (a0,a1) for z in (F0,ZE)]; A=sorted({round(q,5) for q in ca}|{round(i/22*math.tau,5) for i in range(22)}); A.append(A[0]+math.tau)
    inn=lambda a:(cy+math.cos(a)*(.40+.13*nz(math.cos(a)*1.7,math.sin(a)*1.7,2)+.07*nz(math.cos(a)*5,math.sin(a)*5,4)),cz+math.sin(a)*(.34+.13*nz(math.cos(a)*1.7,math.sin(a)*1.7,7)+.06*nz(math.cos(a)*5,math.sin(a)*5,9)))
    def rim(a): c_,s_=math.cos(a),math.sin(a); t=min((((a1 if c_>0 else a0)-cy)/c_) if abs(c_)>1e-6 else 99,(((ZE if s_>0 else F0)-cz)/s_) if abs(s_)>1e-6 else 99); return (cy+c_*t,cz+s_*t)
    def at(a,t): (y0,z0),(y1,z1)=inn(a),rim(a); y,z=y0+(y1-y0)*t,z0+(z1-z0)*t; return Vector((X+wall_out((X,y,z)),y,z))
    for a,b in zip(A,A[1:]):
        for t0,t1 in ((0,.12),(.12,.5),(.5,1)): W.tex('daub',DAUB); q=[at(a,t0),at(b,t0),at(b,t1),at(a,t1)]; W.poly(q,uv=[(p.y/2,p.z/2) for p in q],toward=(99,cy,cz),smooth=True)
        W.tex('daub',tuple(v*.80 for v in (1.5,1.3,1.05))); p,q=at(a,0),at(b,0); m=Vector((X,cy,cz)); W.poly([p,q,q+Vector((-.055,0,0))-(q-m)*.05,p+Vector((-.055,0,0))-(p-m)*.05],toward=(X,cy,cz),uv=[(0,0),(.05,0),(.05,.03),(0,.03)])
    W.tex('daub',(.42,.36,.30)); W.poly([(X-.115,cy-.62,cz-.60),(X-.115,cy+.62,cz-.60),(X-.115,cy+.62,cz+.60),(X-.115,cy-.62,cz+.60)],toward=(99,cy,cz))
    for i in range(5): y=cy-.46+.23*i; T.pipe([(X-.070,y,cz-.62),(X-.066,y+.01,cz),(X-.070,y,cz+.62)],.021,5,'timber',(1.15,1.05,.92),caps=False)
    for r in range(19): z=cz-.53+r*.059; v=S.uniform(.75,1.35); T.pipe([(X-.070+(.026 if (i+r)%2 else -.026),cy-.575+.23*i,z+S.uniform(-.006,.006)) for i in range(6)],.0225,4,'timber',(1.05*v,.92*v,.74*v),caps=False)
    # ---- gables
    RL=lambda y_:ZE+(RID-.42-ZE)*(1-abs(y_)/(X+.02))       # underside of the roof over the end walls
    for sy in (1,-1): W.grid(lambda u,v:(lambda x,z:(x,sy*(Y+wall_out((x,sy*Y,z))),z))(-X+2*X*u,F0+(max(ZE-.02,RL(-X+2*X*u)+.06)-F0)*v),12,8,'daub',DAUB,size=(2*X,3.6),flip=sy>0)
    # ---- field-stone footing
    def foot(p,q,n):
        p,q=Vector(p),Vector(q); d=(q-p); nm=Vector((d.y,-d.x,0)).normalized()
        def f(u,v): r=p+d*u; b=.055+.030*nz(r.x*3.1,r.y*3.1,v*2)+.014*nz(r.x*9,r.y*9,v*4); return r+nm*(b*(1,1.1,.95,.0)[round(v*3)])+Vector((0,0,(0,.13,.235,.262)[round(v*3)]+(.045*nz(r.x*2.7,r.y*2.7,5) if v>.5 else 0)))
        W.grid(f,n,3,'rubble',(1.65,1.60,1.50),size=(d.length,.42))
    e=.0; k_=.062; foot((X,-Y-k_,0),(X,DY[0]-.04,0),13); foot((X,DY[1]+.04,0),(X,Y+k_,0),27); foot((-X,Y+k_,0),(-X,-Y-k_,0),30); foot((X+k_,Y,0),(-X-k_,Y,0),18); foot((-X-k_,-Y,0),(X+k_,-Y,0),18)
    # ---- the frame: posts, wall plates, crucks at the ends
    def post(x,y,z0,z1,w=.17,sk='01',t=TIM,dx=0,dy=0): T.board((x,y,z0),(x+dx,y+dy,z1),w if abs(x)>X-.2 and abs(y)<Y else w,.15,'timber',(1,0,0) if abs(y)<Y-.05 else (0,1,0),tint=t,ch=.016,wob=.012,skip=sk,var=.14)
    xf=X-.035
    for y in (-2.70,.02,1.62,3.02): post(xf,y,.20,ZE)
    for y in (-2.95,-1.45,.95,2.70): post(-xf,y,.20,ZE)
    for y in (DY[0]-.075,DY[1]+.075): post(xf+.012,y,.04,ZE,w=.16,t=(1.02,.92,.84))
    for sx in (1,-1):
        for sy in (1,-1): T.board((sx*(X-.055),sy*(Y-.055),.18),(sx*(X-.055),sy*(Y-.055),ZE+.05),.21,.21,'timber',(0,1,0),tint=TIM,ch=.022,wob=.012,skip='01')
        T.board((sx*(X-.03),-Y-.24,ZE-.03),(sx*(X-.03),Y+.24,ZE-.03),.16,.17,'timber',(0,0,1),tint=TIM,ch=.016,wob=.01)      # wall plate, its ends showing under the eaves
        for (y,z0,z1) in (((.02,1.62) if sx>0 else (2.70,Y)),)*0: pass
    for y0,y1,sx in ((1.62,3.02,1),(-Y,-2.95,-1),(2.70,Y,-1)): T.board((sx*xf,y0+.05,1.25 if y0>0 else ZE-.1),(sx*xf,y1-.05,ZE-.1 if y0>0 else 1.25),.13,.13,'timber',(1,0,0),tint=TIM,ch=.014,wob=.01,skip='01')      # bracing
    for sy in (1,-1):
        yy=sy*(Y-.030)
        for sx in (1,-1): T.pipe(curve([(sx*2.06,yy,.20),(sx*2.10,yy,1.25),(sx*1.93,yy,2.35),(sx*1.28,yy,3.30),(sx*.05,yy,4.58)],3),[.125]*4+[.12]*5+[.105]*4,8,'timber',(TIM[0]*1.05,TIM[1]*1.05,TIM[2]*1.05),caps=False)      # the cruck: one bent oak split down the middle, a half each side
        T.board((-X+.02,yy,ZE-.02),(X-.02,yy,ZE-.02),.15,.19,'timber',(0,0,1),tint=TIM,ch=.018,wob=.012,skip='01'); T.board((-1.42,yy,3.30),(1.42,yy,3.30),.13,.15,'timber',(0,0,1),tint=TIM,ch=.014,wob=.01,skip='01')
        T.board((0,yy,.20),(0,yy,3.28),.16,.13,'timber',(0,1,0),tint=TIM,ch=.014,wob=.01,skip='01')
        # the smoke hole high in the gable
        W.tex('soot',(.030,.024,.020)); y_=sy*(Y+.036); W.poly([(-.30,y_,3.66),(.30,y_,3.66),(0,y_,4.10)],toward=(0,sy*99,3.8)); [T.board((a,sy*(Y+.045),b),(c_,sy*(Y+.045),d),.06,.05,'timber',(0,sy,0),tint=TIM,ch=.006) for a,b,c_,d in ((-.38,3.64,.38,3.64),(-.36,3.62,0,4.14),(.36,3.62,0,4.14))]
        [T.board((x,sy*(Y+.040),3.66),(x,sy*(Y+.040),4.06-abs(x)*1.4),.035,.03,'timber',(0,sy,0),ch=.004,skip='01') for x in (-.12,.12)]
        # purlin and ridge ends under the thatch
        for x,z in ((0,4.60),(1.22,3.42),(-1.22,3.42)): T.pipe([(x,sy*(Y-.05),z),(x,sy*(Y+.26),z)],.075,8,'timber',TIM)
    # ---- door, step, windows, shutters
    T.board((X+.004,DY[0]-.20,DZ+.075),(X+.004,DY[1]+.20,DZ+.075),.19,.17,'timber',(0,0,1),tint=(1.05,.95,.86),ch=.018,wob=.008); P.board((X+.10,DY[0]+.02,.045),(X+.10,DY[1]-.02,.045),.40,.09,'rubble',ch=.02,wob=.012,tint=(1.9,1.8,1.65))
    with T.at(X-.12,DY[0]+.02,0,rz=161):       # standing open, into the room
        for i in range(5): T.slab(.095+i*.196,0,.06,.190,.036,1.95+.012*(i%2),'planks','z',ch=.006,tint=(.98,.90,.82),var=.2)
        for z in (.42,1.62): T.slab(.49,.034,z-.06,.92,.034,.12,'planks','x',ch=.006,tint=(.85,.78,.70)); T.strap((.0,-.018,z),(.72,-.018,z),.05,(0,-1,0),nails=4)
        T.pipe([(.86,-.022,1.12),(.86,-.062,1.10),(.86,-.062,.98),(.86,-.022,.96)],.009,5,'iron',(1.3,1.25,1.2))
    def window(sx,w,bars=2):
        y0,y1,z0,z1=w; x=sx*(X+.004); u=(sx,0,0)
        for (a,b),(c_,d) in (((y0-.09,z0-.035),(y1+.09,z0-.035)),((y0-.09,z1+.035),(y1+.09,z1+.035)),((y0-.03,z0),(y0-.03,z1)),((y1+.03,z0),(y1+.03,z1))): T.board((x,a,b),(x,c_,d),.075,.13,'timber',u,tint=(1.05,.95,.86),ch=.010,wob=.004)
        for i in range(bars): y=y0+(y1-y0)*(i+1)/(bars+1); T.pipe([(sx*(X-.09),y,z0-.01),(sx*(X-.09),y,z1+.01)],.021,4,'timber',(1.0,.9,.8),caps=False)
    window(1,W1); window(1,W2); window(-1,W3)
    def shutter(w_,h_,n):
        for i in range(n): T.slab(-w_/2+(i+.5)*w_/n,0,0,w_/n-.006,.024,h_,'planks','z',ch=.004,tint=(1.0,.92,.84),var=.22)
        for z in (.12,h_-.12): T.slab(0,.024,z-.035,w_-.05,.022,.07,'planks','x',ch=.004,tint=(.85,.78,.70))
    with T.at(X+.055,W1[1]+.40,W1[2]-.02,rz=90): shutter(.66,.62,4)      # hooked back flat against the wall
    y0,y1,z0,z1=W2
    with T.at(X+.07,(y0+y1)/2,z1+.07,rz=90,rx=0):
        with T.at(0,0,0,rx=180+38): shutter(.74,.60,4)
    T.pipe([(X+.03,y0+.10,z0+.0),(X+.40,y0+.14,z1-.36)],.014,5,'timber',(1.1,1,.9))
    # ---- thatch: thick, rounded at the eaves and the ends, cut back in courses
    N=34; ys=[-4.90+9.80*i/N for i in range(N+1)]; ys[1]=-4.83; ys[-2]=4.83; ys[2]=-4.62; ys[-3]=4.62
    sl=Vector((2.98,0,2.28-RID)); L=sl.length; sl/=L; nn=Vector((-sl.z,0,sl.x)); nn=nn if nn.z>0 else -nn       # down the slope, and up out of it
    pr=[(0,.0),(.14*L,.0),(.30*L,-.004),(.325*L,-.040),(.48*L,-.036),(.62*L,-.034),(.645*L,-.072),(.80*L,-.068),(.93*L,-.074),(.985*L,-.10),(1.0*L,-.17),(.985*L,-.27),(.93*L,-.355),(.80*L,-.385),(.40*L,-.40),(.0,-.42)]
    sag=lambda y:-.045*math.cos(y/4.9*math.pi/2)+.020*nz(y*.5,1,3)
    def th(sg,i,j):
        y=ys[i]; s,h=pr[j]; g=min(1,(4.90-abs(y))/.22); r=math.sqrt(max(0,1-(1-g)**2)); mid=-.20; h=mid+(h-mid)*(.42+.58*r); y0=y
        big=.030*nz(y*.9,s*.9,sg*3)+.012*nz(y*3.1,s*2.2,sg*5); rag=(.030*nz(y*6.5,sg,4)+.018*nz(y*15,sg,8)) if 9<=j<=11 else 0
        p=sl*(s+rag-(1-r)*.05*(s/L))+nn*(h+(big if j<11 else 0)); return Vector((sg*p.x,y0+(.02*nz(s*4,sg,abs(y)) if g<1 else 0),RID+p.z+sag(y)))
    uvL=[0]; [uvL.append(uvL[-1]+math.hypot(b[0]-a[0],b[1]-a[1])) for a,b in zip(pr,pr[1:])]
    for sg in (1,-1):
        for i in range(N):
            for j in range(len(pr)-1):
                k=.50 if j in (3-1,6-1) else .55 if j>=11 else 1; k*=1+.10*nz(ys[i]*2.3,j,sg); H.tex('straw',(1.02*k,.96*k,.90*k)); q=[th(sg,i,j),th(sg,i+1,j),th(sg,i+1,j+1),th(sg,i,j+1)]; u=lambda a,b:(ys[a]/1.1,uvL[b]/1.1); t=[u(i,j),u(i+1,j),u(i+1,j+1),u(i,j+1)]
                H.poly(q if sg<0 else q[::-1],uv=t if sg<0 else t[::-1],smooth=True)
        for i,s_ in ((0,-1),(N,1)): r=[th(sg,i,j) for j in range(len(pr))]; m=[r[0]]+r[1:]; [ (H.tex('straw',(.62,.58,.54)),H.poly([m[a],m[a+1],m[-2-a],m[-1-a]],toward=(0,s_*99,3.5),uv=[(p.x/1.1,p.z/1.1) for p in (m[a],m[a+1],m[-2-a],m[-1-a])])) for a in range(len(m)//2-1)]
    # the ridge: a saddle of fresh straw, its edge cut in points, pinned with split hazel
    M=56; yr=[-4.88+9.76*i/M for i in range(M+1)]
    def rd(sg,i,t):
        y=yr[i]; g=min(1,(4.88-abs(y))/.30); r=math.sqrt(max(0,1-(1-g)**2)); cut=.74+(.13 if i%4==2 else .055 if i%2 else -.02); s=cut*t; h=(.085+.025*(1-t))*(.12+.88*r); p=sl*s+nn*(h if t>.08 else h*.4); z=RID+p.z+sag(y)+(.055 if t<.08 else 0)*r; big=.030*nz(y*.9,s*.9,sg*3); return Vector((sg*max(0,p.x),y,z+big*.8))
    for sg in (1,-1):
        for i in range(M):
            for a,b in ((0,.18),(.18,.6),(.6,1)): H.tex('straw',(1.32,1.22,1.05)); q=[rd(sg,i,a),rd(sg,i+1,a),rd(sg,i+1,b),rd(sg,i,b)]; t=[(yr[i],a*.7),(yr[i+1],a*.7),(yr[i+1],b*.7),(yr[i],b*.7)]; H.poly(q if sg<0 else q[::-1],uv=t if sg<0 else t[::-1],smooth=True)
            p,q=rd(sg,i,1),rd(sg,i+1,1); H.tex('straw',(.66,.60,.52)); d=nn*-.10; d=Vector((sg*d.x,0,d.z)); H.poly([p,q,q+d,p+d],toward=p+Vector((sg*9,0,-9)),uv=[(yr[i],0),(yr[i+1],0),(yr[i+1],.09),(yr[i],.09)])
        for e,s_ in ((0,-1),(M,1)): r=[rd(sg,e,t) for t in (0,.18,.6,1)]; H.tex('straw',(.80,.74,.64)); H.poly(r+[r[-1]+Vector((0,0,-.12)),r[0]+Vector((0,0,-.16))],toward=(0,s_*99,4.6))
        on=lambda y,t:(lambda i:rd(sg,int(i),t).lerp(rd(sg,min(M,int(i)+1),t),i-int(i)))((y+4.88)/9.76*M)+Vector((sg*.012,0,.014))
        K_=22
        for t in (.30,.68): T.pipe([on(-4.78+9.56*i/K_,t) for i in range(K_+1)],.017,4,'timber',(1.35,1.18,.92),caps=False)
        for i in range(K_): y0,y1=-4.78+9.56*i/K_,-4.78+9.56*(i+1)/K_; a,b=(.30,.68) if i%2 else (.68,.30); T.pipe([on(y0,a),on(y1,b)],.013,3,'timber',(1.25,1.08,.84),caps=False)
        for i in range(46):       # loose ends along the eave
            y=S.uniform(-4.75,4.75); j=min(range(N+1),key=lambda k:abs(ys[k]-y)); p=th(sg,j,10); p.y=y; l=S.uniform(.06,.15); v=S.uniform(.6,1.2); H.pipe([p+Vector((-sg*.05,0,.05)),p+Vector((sg*(.02+l*.25),S.uniform(-.03,.03),-l))],[.012,.002],3,'plain',(.42*v,.31*v,.13*v),caps=False)
    # ---- the room behind the door
    x0,x1,y0,y1=-X+.20,X-.215,-Y+.2,Y-.2; d=(1.5,1.4,1.25)
    I.grid(lambda u,v:(-X+(2*X-.02)*u,-3.6+4.7*v,.05),9,9,'mud',(2.4,2.2,2.0),size=(5,4.7)); I.grid(lambda u,v:(x0,-3.6+4.7*u,.05+(ZE-.05)*v),9,4,'daub',d,size=(4.7,2.4))
    for a,b in ((y0,-3.6),(1.1,y1)): I.tex('mud',(2.2,2,1.8)); I.poly([(-X,a,.05),(X-.2,a,.05),(X-.2,b,.05),(-X,b,.05)],toward=(0,0,99),uv=[(0,0),(2.3,0),(2.3,1),(0,1)]); I.tex('daub',d); I.poly([(x0,a,.05),(x0,b,.05),(x0,b,ZE),(x0,a,ZE)],toward=(9,0,1),uv=[(0,0),(1,0),(1,1),(0,1)])
    I.tex('daub',d); [I.poly([(x0,y,.05),(x1,y,.05),(x1,y,ZE),(x0,y,ZE)],toward=(0,0,1),uv=[(0,0),(2,0),(2,1),(0,1)]) for y in (y0,y1)]; I.tex('soot',(.06,.045,.035)); I.poly([(x0,y0,ZE),(x1,y0,ZE),(x1,y1,ZE),(x0,y1,ZE)],toward=(0,0,-9))
    hx,hy=.25,-1.25
    for i in range(9): a=i/9*math.tau; I.ball(hx+math.cos(a)*.42,hy+math.sin(a)*.42,.10,.115,1,.85,.75,6,4,'stone',(.46*S.uniform(.8,1.2),.42,.36),lump=.4,seed=i)
    with I.at(hx,hy,.06): I.coals(0,0,0,.30,n=5,size=.085,dome=.05)
    for i in range(3): a=i*2.1+.4; I.pipe([(hx+math.cos(a)*.26,hy+math.sin(a)*.26,.12),(hx-math.cos(a)*.05,hy-math.sin(a)*.05,.21)],[.045,.038],7,'bark',(.5,.42,.36)); I.flame(hx+math.cos(a)*.08,hy+math.sin(a)*.08,.17,h=.26-.05*i,w=.055)
    for i in range(3): a=i*2.094+.5; I.pipe([(hx+math.cos(a)*.50,hy+math.sin(a)*.50,.05),(hx,hy,1.30)],.020,6,'timber',(.8,.7,.6))
    I.pipe([(hx,hy,1.27),(hx,hy,.80)],.007,4,'iron'); I.rev([(0,.40),(.13,.42),(.185,.52),(.18,.64),(.155,.69),(.175,.72),(.150,.72),(.14,.68),(0,.67)],hx,hy,0,16,None,'iron',col=(.8,.78,.76)); I.pipe([(hx,hy-.16,.70),(hx,hy-.09,.80),(hx,hy,.83),(hx,hy+.09,.80),(hx,hy+.16,.70)],.007,4,'iron')
    with I.at(1.15,-.62,.05): I.rev([(0,.36),(.15,.36),(.155,.375),(.155,.405),(.145,.415),(0,.415)],0,0,0,14,None,'oak'); [I.pipe([(math.cos(a)*.09,math.sin(a)*.09,.37),(math.cos(a)*.17,math.sin(a)*.17,0)],[.018,.021],6,'oak') for a in (.3,2.4,4.5)]
    I.slab(-1.75,-1.35,.70,.62,1.6,.05,'oak',ch=.006); [I.slab(-1.75,y,.05,.5,.06,.65,'oak',ch=.006,skip='01') for y in (-1.95,-.75)]; I.rev([(.03,0),(.07,.01),(.13,.05),(.14,.075),(.13,.075),(.10,.04),(0,.03)],-1.68,-1.10,.75,16,None,'clay',col=(.34,.17,.09)); I.ball(-1.70,-1.55,.80,.12,1,1,.55,14,7,'bread',(.40,.20,.08))
    # ---- outside by the wall: bench, wood, pail
    bx=X+.235; h=.45; T.board((bx,-.42,h),(bx,1.36,h),.29,.05,'timber',(0,0,1),tint=(1.15,1.05,.95),ch=.009,wob=.006); [T.board((bx,y,0),(bx,y+s_*-.05,h-.02),.24,.05,'timber',(0,1,0),tint=(1.0,.92,.84),ch=.007) for y,s_ in ((-.22,-1),(1.16,1))]; T.board((bx,-.24,.24),(bx,1.18,.24),.035,.07,'timber',ch=.005)
    l=.40
    for r in range(4):
        for k in range(7-r):
            y=2.72+.155*(k-(6-r)/2); z=.083+.134*r; R=.079*S.uniform(.90,1.04); xx=X+.075+l/2+S.uniform(-.02,.03); b=S.uniform(.8,1.25); sp=S.random()<.35; a0=S.random()*6; n=9; q=[(math.cos(a0+i/n*math.tau)*R*S.uniform(.93,1.05),math.sin(a0+i/n*math.tau)*R*S.uniform(.93,1.05)) for i in range(n)]
            if sp: q=q[:6]+[(math.cos(a0+.3)*.01,math.sin(a0+.3)*.01)]
            m=len(q); cg=(xx,y+sum(p[0] for p in q)/m,z+sum(p[1] for p in q)/m)
            for i in range(m): j=(i+1)%m; wd=sp and i>=m-2; P.tex('oak' if wd else 'bark',(1.35,1.25,1.1) if wd else (1.2*b,1.05*b,.92*b)); P.poly([(xx-l/2,y+q[i][0],z+q[i][1]),(xx+l/2,y+q[i][0],z+q[i][1]),(xx+l/2,y+q[j][0],z+q[j][1]),(xx-l/2,y+q[j][0],z+q[j][1])],uv=[(i*.05,0),(i*.05,.36),(i*.05+.05,.36),(i*.05+.05,0)],away=cg,smooth=not wd)
            P.tex('logend',(b*1.05,b*1.02,b*.96)); P.poly([(xx+l/2,y+p[0],z+p[1]) for p in q],uv=[(.5+p[0]/R*.46,.5+p[1]/R*.46) for p in q],toward=(99,y,z))
    px,py=X+.27,-2.72; P.rev([(0,.012),(.115,.0),(.118,.0),(.150,.29),(.138,.29),(.108,.03),(0,.03)],px,py,0,16,None,'timber',col=(1.15,1.05,.95)); P.tex('water',(.05,.07,.075)); P.lathe([(.134,.235),(0,.235)],px,py,0,seg=16); [P.hoop(.118+.032*z/.29,.118+.032*(z+.02)/.29,z,.022,px,py,0,seg=16,rivet=0) for z in (.055,.215)]; P.pipe([(px,py-.150,.285),(px+.03,py-.12,.36),(px+.05,py,.395),(px+.03,py+.12,.36),(px,py+.150,.285)],.0065,4,'iron')
    # weeds along the footing
    for i in range(34):
        sd=S.choice((0,0,1,2,3)); u=S.uniform(-1,1); x,y=((X+.09,u*4.3),(-X-.09,u*4.3),(u*2.3,Y+.09),(u*2.3,-Y-.09))[sd]
        if sd==0 and (-2.2<y<-.75): continue
        for k in range(2): a=S.uniform(0,6.3); hh=S.uniform(.07,.22); v=S.uniform(.6,1.3); P.pipe([(x+S.uniform(-.03,.03),y+S.uniform(-.05,.05),0),(x+math.cos(a)*.03,y+math.sin(a)*.04,hh*.6),(x+math.cos(a)*.08,y+math.sin(a)*.10,hh)],[.008,.011,.001],3,'plain',(.12*v,.20*v,.055*v),caps=False,flat=1)
    w,t,r,n_,p=W.done(),T.done(),H.done(),I.done(),P.done()
    sm=lambda a,b,v:(lambda q:q*q*(3-2*q))(max(0,min(1,(v-a)/(b-a))))
    shade(w,lambda q:(lambda k,m:(k*(1-.10*m),k*(1-.02*m),k*(1-.22*m)))((.62+.38*sm(.15,.85,q.z+.22*nz(q.x*1.3,q.y*1.3,2)))*(1+.13*nz(q.x*.8,q.y*.8,q.z*1.1)),1-sm(.2,.7,q.z)) if q.z>.02 else (.55,.55,.5))
    def moss(q): m=.62*sm(.05,.42,nz(q.x*.9+7,q.y*.55,q.z*.9)+(.16 if q.x<0 else -.10)+.25*(3.3-q.z)/1.3*.3); k=1+.18*nz(q.x*.6,q.y*1.4,q.z*.6); return (k*(1-.42*m),k*(1-.16*m),k*(1-.42*m))
    shade(r,moss)
    def fire(q): e=(q-Vector((.25,-1.25,.35))).length; g=1/(1+(e/.85)**2); return (.30+3.6*g,.27+2.0*g,.25+.95*g)
    shade(n_,fire)
    out(id,[(w,1),(t,1.15),(r,.95),(n_,.45),(p,1.35)],size=2048,shelf=640,ao_dist=.7,ao=.85,view=(1.35,.95,.42))
if __name__=='__main__': run({'kingdom-cottage':cottage})
