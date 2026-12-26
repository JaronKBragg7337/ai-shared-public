# One more floor for The Mall. The floors below stay exactly as they are in the finished files; they only stand here to throw shadows and light.
#   MALL_TMP=.. MALL_OUT=..work.. blender -b --python mall_level.py -- 3 [fast] [nobake]
# Floor n gets three pieces: h<n> the walkway, rails, escalators and shop fronts (always there), x<n> the brick outside, l<n> the shops themselves (loaded when you go up).
# What stands in the shops is in level<n>.py. Then addfloor.py joins it all into mall.json. See NEW-FLOOR.md.
import sys,os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); LEVEL=int(sys.argv[sys.argv.index('--')+1]); LV=LEVEL-1; HN,XN,LN='h%d'%LEVEL,'x%d'%LEVEL,'l%d'%LEVEL; HUNG=[]
_rd=lambda f:open(HERE+'/'+f,encoding='utf8').read()
def swap(s,a,b): assert s.count(a)==1,(s.count(a),a); return s.replace(a,b)
_shops=swap(swap(_rd('mall_shops.py'),"c=Shop('low' if lv==0 else 'up',x,lv)","c=Shop({0:'low',1:'up'}.get(lv,'l%d'%(lv+1)),x,lv)"),"with use('hall'):      # what you see","with use('hall' if lv<2 else 'h%d'%(lv+1)):      # what you see")
_main=swap(swap(swap(_rd('mall.py'),"LAMPS.append(o)","LAMPS.append(o); HUNG.append(B is G['roof'])"),"exec(open(HERE+'/mall_shops.py',encoding='utf8').read())","exec(_shops)"),"exec(open(HERE+'/mall_bake.py',encoding='utf8').read())","")
exec(_main)
G[HN]=K(HN); G[XN]=K(XN); G[LN]=K(LN); B=G[HN]; N0={k:len(v) for k,v in dict(slots=SLOT,seats=SEAT,posts=POST,signs=SIGN,zones=ZONE,esc=WALKZ,edges=EDGE,solid=SOLID).items()}; S0=set(SPOT); CUR[0]='hall'
Z=LV*UP; NX0,NX1,NY=-6.085,.80,18.47      # the opening the escalators come up through, on sides 1 and 4
HOLE={k:[] for k in range(5)}              # windows cut through the back of a shop: x0,x1 along the side, z0,z1 over this floor
HOLD={}                                    # (side, bay) that is still waiting for a game
WIDE={}                                    # piers that a wide shop does without: side -> set of x
exec(_rd('level%d.py'%LEVEL).split('# ===== SHOPS')[0])       # the plan comes first: which piers stay
def walkway():
    for k in range(5):
        n=k in(1,4)
        with side(k,Z):
            T=T36; E=R1+.30
            def deck(z,up,r1):
                if n: Q([(-R0*T,R0),(NX0,R0),(NX0,NY),(-NY*T,NY)],z,up); Q([(NX1,R0),(R0*T,R0),(NY*T,NY),(NX1,NY)],z,up); Q([(-NY*T,NY),(NX0,NY),(NX1,NY),(NY*T,NY),(r1*T,r1),(-r1*T,r1)],z,up)
                else: Q([(-R0*T,R0),(R0*T,R0),(r1*T,r1),(-r1*T,r1)],z,up)
            B.tex('terrazzo'); deck(0,True,R1); B.set(WHITE,.85); deck(-.75,False,E)
            [can(x,19.8,-.75,34) for x in(-11,-6.6,-2.2,2.2,6.6,11)]; B.set((.93,.90,.84),.8); [B.box(x,20.2 if n and abs(x+2.2)<3 else 19.6,-.90,.16,3.3 if n and abs(x+2.2)<3 else 4.6,.15,skip='+z') for x in(-8.8,-4.4,0,4.4,8.8)]
            rail=[((-R0*T,R0),(NX0,R0)),((NX1,R0),(R0*T,R0)),((NX1,R0),(NX1,NY)),((NX0,NY),(NX1,NY))] if n else [((-R0*T,R0),(R0*T,R0))]
            for a,b in rail:
                balus(a,b); L=math.dist(a,b); mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2; an=math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))
                with B.at(mx,my,0,an): B.set(CREAM,.55); B.box(0,0,-.77,L+.02,.10,.76); brass(); B.box(0,0,-.09,L+.02,.13,.05); B.box(0,0,-.81,L+.02,.13,.05); B.set((1,.9,.72),.4,mat='cove'); B.box(0,0,-.835,L,.05,.02)
            if n: B.set(CREAM,.55); B.box(NX0+.0,(R0+NY)/2,-.77,.10,NY-R0,.755); B.box((NX0-4.9)/2,R0+.075,-.77,-4.9-NX0,.15,.76)
        with corner(k): [column(sx*2.45,17.46,Z,Z+4.75,.26) for sx in(-1,1)]
        with side(k,Z):
            for x in(-12,-4,4,12):
                if x in WIDE.get(k,()): continue
                B.set(STONE,.62); B.box(x,R1+.12,0,.62,.5,4.75,.03); B.set((.45,.40,.34),.5); skirt(x,R1+.12,0,.62,.5,.17); brass(); B.box(x,R1-.14,.5,.05,.02,3.55); solid(x,R1+.12,.7,.58)
        with corner(k,Z):
            hw=3.22; f0=24.85; wall((-hw-.1,f0),(hw+.1,f0),0,1.0,lambda:B.set(GREEN,.45),(0,0)); wall((-hw-.1,f0),(hw+.1,f0),1.0,4.75,lambda:B.set(CREAM,.75),(0,0)); brass(); B.box(0,f0-.02,1.0,2*hw,.05,.05); wall_solid((-hw,f0+.1),(hw,f0+.1),.3)
            CUR[0]='hall'; planter(0,f0-.75,2.4,.7,.55,'planter-l%d-%d'%(LEVEL,k)); sign(0,f0-.05,2.75,3.4,2.2,'art%d'%(5*(LV-1)+k),'art'); lamp(0,f0-1.1,4.6,1.6,.2,40,shape=False)
def stairs():
    """the same moving stairs as below, standing on the floor under this one and running the other way"""
    for k in(1,4):
        with side(k,Z-UP):
            for j,yc in enumerate((15.95,17.65)):      # the one by the open middle goes down
                with B.at(-.15,yc,0,180):
                    x0,x1=-4.765,4.765; W=1.0; q=[(x0-1.2,-.02),(x0,-.02),(x1,UP-.02),(x1+1.2,UP-.02),(x1+1.2,UP-.75),(x1+.2,UP-.95),(x0+1.3,-.02)]
                    for s in(-1,1):
                        yy=s*(W/2+.17); out_=s*(-1 if j else 1)>0; B.set(GREEN if out_ else (.72,.73,.74),.35,0 if out_ else 1); B.prism(q,yy-.13,yy+.13); B.set((.75,.85,.88),.05,mat='glass'); pts=[(x0-1.15,.02),(x0-.1,.02),(x1+.1,UP+.02),(x1+1.15,UP+.02)]
                        for a,b in zip(pts,pts[1:]): B.poly([(a[0],yy,a[1]),(b[0],yy,b[1]),(b[0],yy,b[1]+.92),(a[0],yy,a[1]+.92)])
                        B.set((1,.9,.72),.4,mat='cove'); B.beam((x0,yy-s*.14,.10),(x1,yy-s*.14,UP+.10),.012,.03,caps=False); cut=-.95      # in here: where the floor above begins
                        wall_solid((x0-1.3,yy),(cut,yy),.26,-.1,UP-.8); wall_solid((cut,yy),(x1+1.3,yy),.26,-.1,UP+1.3)
                    B.set((.50,.51,.52),.5,1); B.poly([(x0+1.3,-.52,-.02),(x1+.2,-.52,UP-.95),(x1+.2,.52,UP-.95),(x0+1.3,.52,-.02)],toward=(0,0,-99)); B.poly([(x1+.2,-.52,UP-.95),(x1+1.2,-.52,UP-.75),(x1+1.2,.52,UP-.75),(x1+.2,.52,UP-.95)],toward=(x1,0,-99))
                    B.set((.62,.63,.64),.35,1); B.box(x0-.75,0,0,.95,W,.012); B.box(x1+.75,0,UP,.95,W,.012); p,q_=P3(x0,0),P3(x1,0); WALKZ.append(dict(a=[r2(p.x),r2(p.y)],b=[r2(q_.x),r2(q_.y)],w=W,z0=r2(Z-UP),z1=r2(Z),dir=1 if j else -1,flat=1.2))
            CUR[0]='hall'; wall_solid((-3.0,15.2),(-3.0,18.4),.2,0,.6); planter(-4.45,16.8,1.3,2.6,.5,'under-l%d'%LEVEL,1); spot('esc%d-l%d'%(k,LEVEL),7.0,17.65,90)
def held(k,x,i):
    """a bay with nobody in it yet: a painted wall with a lit sign, so the floor never looks unfinished"""
    with side(k,Z),B.at(x,R1+.12,0,0):
        hw=3.72; B.tex('terrazzo'); Q([(-hw,-.12),(hw,-.12),(hw,.12),(-hw,.12)],0); B.set(GREEN,.45); B.box(0,.10,3.5,2*hw,.34,1.25,0); B.set(INK,.4); B.box(0,.06,3.38,2*hw+.02,.44,.14,.01); cs=[(.055,.15,.115),(.075,.175,.13),(.045,.125,.095)]
        n=8
        for a in range(n):
            u0,u1=-hw+2*hw*a/n,-hw+2*hw*(a+1)/n
            for b in range(4):
                z0,z1=.14+b*.81,.14+(b+1)*.81; f=(a+b)%2; B.set(cs[(a*7+b*5+i)%3],.6); B.poly([(u0,.12,z0),(u1,.12,z0),(u1 if f else u0,.12,z1)],toward=(0,-9,1.5)); B.set(cs[(a*5+b*3+i+1)%3] if (a*3+b*5+i)%7 else (.42,.29,.12),.6); B.poly([(u1,.12,z0),(u1,.12,z1),(u0,.12,z1)] if not f else [(u0,.12,z0),(u1,.12,z1),(u0,.12,z1)],toward=(0,-9,1.5))
        brass(); B.box(0,.11,.0,2*hw,.03,.14); wall_solid((-hw,.12),(hw,.12),.2); CUR[0]='hall'; sign(0,.09,1.95,3.6,1.5,'waiting%d'%i,'poster'); lamp(0,-.35,4.73,2*hw*.8,.06,34,shape=False,tilt=(-20,0))
def facade():
    """the outside, one floor taller: same brick, same stone, and real windows where a shop has them"""
    global B; B=G[XN]; TR=(.62,.58,.52); z0,z1=Z+.02,Z+5.40; f=36.45; brick=lambda:B.tex('brick',(1.25,1.1,1.0))
    for k in range(5):
        with side(k):
            H=[(a+14,b+14,Z+c,Z+d) for a,b,c,d in HOLE[k]]; wall((-14,34.4),(14,34.4),z0,z1,brick if k!=1 else (lambda:B.set((.70,.68,.64),.7)),(0,99),H); B.set(TR,.7); B.box(0,34.4,z1-.05,28,.7,.38,.02); B.box(0,34.42,z1-.40,28,.42,.14,.02); [B.box(x,34.46,z0,.46,.16,z1-z0,.02) for x in(-13.7,-4.0,4.0,13.7) if not any(a-.2<x<b+.2 for a,b,_,_ in HOLE[k])]
            for a,b,c,d in HOLE[k]: B.set(TR,.7); B.box((a+b)/2,34.46,Z+c-.16,b-a+.36,.24,.16,.01); B.box((a+b)/2,34.45,Z+d,b-a+.36,.18,.24,.01); [B.box(x,34.44,Z+c,.13,.12,d-c,.01) for x in(a-.07,b+.07)]
            for x in(-11,-8,-5,-1.6,1.6,5,8,11):
                if any(a-1.1<x<b+1.1 for a,b,_,_ in HOLE[k]): continue
                fake(x,34.4,Z+1.0)
        with corner(k):
            brick(); [B.poly([(s*0,f,z0),(s*10.7,f,z0),(s*10.7,f,z1),(s*0,f,z1)],toward=(0,99,Z)) for s in(-1,1)]; [B.poly([(s*10.7,f,z0),(s*10.7,34.74,z0),(s*10.7,34.74,z1),(s*10.7,f,z1)],toward=(s*99,f,Z)) for s in(-1,1)]; B.set(TR,.7); [B.box(x,f+.09,z0+.30,.46,.18,z1-z0-.3,.02) for x in(-10.6,-3.62,3.62,10.6)]; B.box(0,f-.10,z1-.05,22.1,.72,.38,.03); B.box(0,f-.05,z1-.42,21.8,.40,.14,.02); [fake(x,f,Z+1.0) for x in(-8.7,-5.5,-1.7,1.7,5.5,8.7)]
def fake(x,f,z):
    B.set((.62,.58,.52),.7); B.box(x,f+.05,z-.15,1.5,.12,.14,.01); B.box(x,f+.05,z+2.7,1.5,.12,.20,.01); B.set((.02,.03,.035),.06); B.poly([(x-.6,f+.012,z),(x+.6,f+.012,z),(x+.6,f+.012,z+2.7),(x-.6,f+.012,z+2.7)],toward=(x,f+99,z)); B.set(GREEN,.4); [B.box(x+q,f+.03,z,.05,.05,2.7) for q in(-.6,0,.6)]; [B.box(x,f+.03,z+q,1.2,.05,.05) for q in(.85,1.75)]
def backwall(k,cx,hw,H,holes,paint,wains=None,wz=0,frame=INK,bars=2):
    """the back of a shop with real windows in it. holes: x0,x1,z0,z1 in the shop's own terms"""
    hs=[(a+hw,b+hw,c,d) for a,b,c,d in holes]
    if wains: wall((-hw,DP),(hw,DP),0,wz,wains,(0,6)); B.set(frame,.5); B.box(0,DP-.02,wz,2*hw,.05,.05)
    wall((-hw,DP),(hw,DP),wz,H,paint,(0,6),hs); wall_solid((-hw,DP+.1),(hw,DP+.1),.3,0,5); B.set((.045,.036,.030),.6); B.box(0,DP-.012,0,2*hw,.024,.12); y1=34.4-R1-.12
    for a,b,c,d in holes:
        HOLE[k].append((cx+a,cx+b,c,d)); m=((a+b)/2,(DP+y1)/2,(c+d)/2); B.set(WHITE,.7)
        for q in([(a,DP,c),(b,DP,c),(b,y1,c),(a,y1,c)],[(a,DP,d),(b,DP,d),(b,y1,d),(a,y1,d)],[(a,DP,c),(a,y1,c),(a,y1,d),(a,DP,d)],[(b,DP,c),(b,y1,c),(b,y1,d),(b,DP,d)]): B.poly(q,toward=m)
        B.set(frame,.45); y=y1-.12; [B.box(x,y,c,.07,.07,d-c) for x in(a+.035,b-.035)]; [B.box((a+b)/2,y,z,b-a,.07,.07) for z in(c,d-.07)]; [B.box(a+(b-a)*i/bars,y,c,.045,.05,d-c) for i in range(1,bars)]; [B.box((a+b)/2,y,c+(d-c)*t,b-a,.05,.045) for t in(.36,.70)]
        B.set((.75,.85,.88),.05,mat='glass'); B.poly([(a,y,c),(b,y,c),(b,y,d),(a,y,d)]); oak(.8) if frame!=INK else B.set(WHITE,.6); B.box((a+b)/2,DP-.03,c-.05,b-a+.2,.22,.05,.01)
exec(_rd('level%d.py'%LEVEL))
B=G[HN]; walkway(); stairs(); [held(k,x,i) for i,(k,x) in enumerate(sorted(HOLD))]; shops_here(); facade()
B=G[HN]; CUR[0]='hall'
# ---- build it
bake=_rd('mall_bake.py'); objs={}
for n,g in G.items(): objs[n]=g.build(); objs[n].name=n
objs['roof'].location.z=UP*(LV-1)
for o,h in zip(LAMPS,HUNG):
    if h: o.location.z+=UP*(LV-1)
stand_ins(); new=[HN,XN,LN]; print('BUILT',{n:sum(len(p.vertices)-2 for p in objs[n].data.polygons) for n in new},'slots',len(SLOT)-N0['slots'],'seats',len(SEAT)-N0['seats'],'solids',len(SOLID)-N0['solid'],round(time.time()-T0,1),'s')
LVD=dict(level=LEVEL,slots=SLOT[N0['slots']:],seats=SEAT[N0['seats']:],posts=POST[N0['posts']:],signs=SIGN[N0['signs']:],spots={k:v for k,v in SPOT.items() if k not in S0},zones=ZONE[N0['zones']:],esc=WALKZ[N0['esc']:],edges=EDGE[N0['edges']:],solid=SOLID[N0['solid']:],hole=[NX0,NX1,NY],holes=HOLE); json.dump(LVD,open(OUT+'level%d.json'%LEVEL,'w'),separators=(',',':'))
exec(bake[bake.index('MEAN={'):bake.index("Sz={")]); Sz={HN:1536,XN:1024,LN:2048}
if FAST: Sz={k:v//2 for k,v in Sz.items()}
for n in new:
    o=objs[n]; unwrap(o,Sz[n])
    if 'nobake' not in A: bakes(o,Sz[n],32 if FAST else 144)
    o.data.uv_layers.active=o.data.uv_layers['uv']; o.data.uv_layers['uv'].active_render=True
if 'nobake' not in A:
    p=bake[bake.index('def probes():'):bake.index("if 'nobake' not in A: probes()")]
    p=swap(swap(swap(swap(p,"for s in SLOT]","for s in LVD['slots']]"),"for c in SOLID]","for c in LVD['solid']]"),"for lv in(0,1):","for lv in(LV,):"),"if lv==1 and r<15.2: z=UP+1.05","if r<14.6: continue"); p=swap(p,"OUT+'probes.bin'","OUT+'probes%d.bin'%LEVEL"); exec(p); probes()
    import subprocess; print(subprocess.run([bpy.app.binary_path,'-b','--python',HERE+'/quiet.py','--',TMP],capture_output=True,text=True).stdout.count('QUIET'),'light pictures cleaned',flush=True)
    sys.argv,_a=[HERE+'/lightpics.py',TMP,OUT],sys.argv; code=_rd('lightpics.py').replace("('hall','roof','low','up','out','ware','back')",repr(tuple(new))); open(TMP+'/lp.py','w',encoding='utf8').write(code); sys.argv=_a; print(subprocess.run(['python',TMP+'/lp.py',TMP,OUT],capture_output=True,text=True).stdout)
for n in new: export(OUT+n+'.glb',[objs[n]])
print('LEVEL',LEVEL,'done',round(time.time()-T0,1),'s')
