# Rustfall, second batch: base things at real size, big structures as display models, the people as block figures
from m_rust1 import *
def plinth(w,d,name=None,ground='mud',h=.06,tint=(1.1,.95,.8)):
    """an oak base with ground on top and a small brass name plate"""
    k=K('plinth'); k.tex('oak'); k.box(0,0,0,w,d,h,.012); k.tex(ground,tint); k.box(0,0,h-.004,w-.05,d-.05,.010,.003); P=[]
    if name: flat('brass',(.62,.42,.13),.3,.9); k.mat='brass'; k.c=(1,1,1,1); L=min(w*.7,.034*len(name)*.55+.06); k.box(0,-d/2-.002,h*.22,L,.006,h*.56,.002); flat('plink',(.03,.022,.012),.6); P=[label(name,h*.26,(0,-d/2-.0062,h*.50),(90,0,0),'plink',res=1)]
    return [k.build(),*P],h+.005
def model(key,sc,name,size=(None,None),ground='mud',view=(-1.1,-1.5,.5),tm=11000,turn_=0,pre=None,sh=640,pad=.14,tint=(1.1,.95,.8),aod=.10):
    def f(id):
        N.SC=sc; G=get(key); obs=stick(G['b'],.05); obs=pre(obs) or obs if pre else obs
        if turn_: turn(obs,turn_); bake_in(obs)
        lo,hi=bounds(obs); [o.data.transform(Matrix.Translation((-(lo[0]+hi[0])/2,-(lo[1]+hi[1])/2,-lo[2]))) for o in obs]; scale_all(obs,1/sc); bake_in(obs); w,d=(hi[0]-lo[0])/sc+pad,(hi[1]-lo[1])/sc+pad; p,h=plinth(size[0] or w,size[1] or d,name,ground,tint=tint); [o.data.transform(Matrix.Translation((0,0,h-.004))) for o in obs]
        go(id,obs+p,size=2048,sh=sh,view=view,tm=tm,aod=aod); N.SC=1
    return f
def near(obs,x0,x1,y0,y1,z1=99,z0=-99):
    lo,_=bounds(obs); keep=[]
    for o in obs:
        c,d=mid(o); c=c-lo
        if x0<c[0]<x1 and y0<c[1]<y1 and z0<c[2]<z1: keep.append(o)
    for o in obs:
        if o not in keep: bpy.data.objects.remove(o)
    return keep
def real(key,crop=None,extra=None,turn_=0,**kw):
    def f(id):
        obs=get(key)['b']; obs=near(obs,*crop) if crop else obs; obs=stick(obs)
        if extra: obs+=extra(obs)
        if turn_: turn(obs,turn_)
        go(id,obs,**kw)
    return f
def leafy(k,R,x,y,z,s,col):
    """one kale-like plant: a dozen curling leaves"""
    for i in range(11):
        a=i*2.4+R.uniform(-.3,.3); t=i/11; L=s*(.55+.6*t); up=1.25-.95*t; c=tuple(v*R.uniform(.75,1.2) for v in col); k.set(c,.75); d=Vector((math.cos(a),math.sin(a),0)); sd=Vector((-d.y,d.x,0)); P=[Vector((x,y,z))+d*(L*q)+Vector((0,0,L*(up*q-.62*q*q*(1+t)))) for q in (0,.35,.72,1)]; W=[.02*s/.2,.26*L,.30*L,.05*L]
        for p,q,w0,w1 in zip(P,P[1:],W,W[1:]):
            for e in (-1,1): k.poly([p,q,q+sd*e*w1+Vector((0,0,.10*L)),p+sd*e*w0+Vector((0,0,.10*L if w0>.1*L else 0))],toward=(x,y,z+9),smooth=True); k.poly([p-Vector((0,0,.002)),q-Vector((0,0,.002)),q+sd*e*w1+Vector((0,0,.10*L-.002)),p+sd*e*w0+Vector((0,0,.10*L-.002 if w0>.1*L else 0))],toward=(x,y,z-9),smooth=True)
def garden(id):
    G=get('garden')['b']; lo,_=bounds(G); bed=[];man=[]
    for o in list(G):
        c,d=mid(o); c=c-lo; m=o.data.materials[0].name
        if c[0]<2.75 and c[1]<3.4 and d[0]<3 and not m.startswith('P_5d7c'): bed.append(o)
        elif 5.8<c[0]<7.4: man.append(o)
        else: bpy.data.objects.remove(o)
    a,b=bounds(bed); [o.data.transform(Matrix.Translation((-(a[0]+b[0])/2,-(a[1]+b[1])/2,-a[2]))) for o in bed]; a,b=bounds(man); [o.data.transform(Matrix.Translation((-(a[0]+b[0])/2,-(a[1]+b[1])/2+.30,-a[2]+.10))) for o in man]
    k=K('greens'); R=random.Random(3)
    for i in range(6):
        for j in range(2):
            if j==1 and i in(2,3): continue
            leafy(k,R,-.95+i*.38+R.uniform(-.04,.04),-.26+j*.54+R.uniform(-.04,.04),.27,R.uniform(.17,.25),(.10,.21,.045) if (i+j)%3 else (.16,.055,.09))
    k.tex('roughwood',(1.3,1.1,.8)); k.beam((-1.05,-.52,.30),(-1.05,-.52,.55),.02,.02); k.box(-1.05,-.535,.50,.22,.012,.10); g=k.build(); obs=bed+man+[g]; stk=stencil('KALE',.045,(-1.05,-.543,.55),col=(.05,.04,.03)); go(id,obs+[stk],sh=512,view=(-.9,-1.5,.6),tm=5000)
def rain(id):
    obs=near(get('rain')['b'],-1,2,3.4,5.2,2.3); lo,hi=bounds([o for o in obs if any(m.name.startswith('S_IND01') for m in o.data.materials)]); cx,cy=(lo[0]+hi[0])/2,(lo[1]+hi[1])/2; k=K('fun'); k.c=(1,1,1,1); painted('tin',(.33,.32,.30),.5,.45,wear=.4,rust=.45,grime=0); k.mat='tin'
    k.lathe([(.05,.30),(.05,.12),(.055,.12),(.62,.52),(.66,.52),(.655,.505),(.62,.505),(.062,.09),(.062,-.12)],cx,cy,hi[2]+.02,20); k.mat='P_55524d_44_85'
    for i in range(3): a=i/3*math.tau+.4; k.cyl((cx+math.cos(a)*.50,cy+math.sin(a)*.50,hi[2]-.05),(cx+math.cos(a)*.56,cy+math.sin(a)*.56,hi[2]+.46),.016,seg=6)
    flat('water',(.03,.055,.055),.06); k.mat='water'; k.cyl((cx,cy,hi[2]-.012),(cx,cy,hi[2]-.004),.50,seg=20); go(id,stick(obs)+[k.build()],sh=512,view=(-.9,-1.5,.55),tm=5000)
def bench(id): obs=stick(get('workbench')['b']); turn(obs,180); go(id,obs,sh=512,view=(-.9,-1.5,.6),tm=4000,aod=.2)
def poster(id):
    """the billboard gets a faded painted sign: made up for this item, nobody's real advert"""
    obs=get('billboard')['b']; big=max((o for o in obs),key=lambda o:(lambda d:d[0]*d[2])(mid(o)[1])); drop(obs,lambda o,c,d:o is not big and any(m.name.startswith(('P_','C_')) for m in o.data.materials) and d[0]>.5 and d[2]>.2 and d[1]<.2)
    c,d=mid(big); y=c[1]-d[1]/2-.004; m=big.data.materials[0]; painted('panelpaint',(.44,.38,.26),.7,.05,wear=.45,rust=.55,streak=.8,grime=0,dust=0,pic=SRC+'plates.png',tile=1.25); big.data.materials[0]=bpy.data.materials['panelpaint']; print('NOTE panel',c,d)
    flat('red_p',(.30,.045,.025),.8); flat('blue_p',(.035,.09,.13),.8); T=[label('LAST WATER',.42,(c[0],y,c[2]+.36),(90,0,0),'blue_p',res=2),label('NEXT 40 MILES: DUST',.20,(c[0],y,c[2]-.22),(90,0,0),'red_p',res=2)]; k=K('bar'); k.c=(1,1,1,1); k.mat='red_p'; k.box(c[0],y,c[2]-.62,d[0]*.80,.004,.07)
    go(id,stick(obs)+T+[k.build()],size=1024,sh=512,view=(-.6,-1.5,.15),tm=4000)
def tarp(id):
    """tarped crates with the cover hanging in folds"""
    obs=get('tarp')['b']; t=[o for o in obs if any(m.name.startswith('S_IND09') for m in o.data.materials)]
    for o in t:
        act(o); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.001); bm.to_mesh(o.data); bm.free(); m=o.modifiers.new('r','REMESH'); m.mode='VOXEL'; m.voxel_size=.055; bpy.ops.object.modifier_apply(modifier='r'); c,d=mid(o); z0,z1=c[2]-d[2]/2,c[2]+d[2]/2
        import mathutils
        for v in o.data.vertices:
            p=v.co; dx,dy=p.x-c[0],p.y-c[1]; a=math.atan2(dy/d[1],dx/d[0]); f=max(0,min(1,(z1-.12-p.z)/(d[2]*.8))); w=math.sin(a*13+mathutils.noise.noise(p*1.3)*4)*.050*f+mathutils.noise.noise(p*2.2)*.045; q=Vector((dx,dy,0)); q=q.normalized() if q.length>.01 else q; s_=1+.05*f; v.co=Vector((c[0]+dx*s_,c[1]+dy*s_,p.z+mathutils.noise.noise(Vector((p.x*3,p.y*3,0)))*.035*(1-f)))+q*w
        m=o.modifiers.new('s','SMOOTH'); m.iterations=2; bpy.ops.object.modifier_apply(modifier='s'); m=o.modifiers.new('d','DECIMATE'); m.ratio=min(1,2600/tris(o)); bpy.ops.object.modifier_apply(modifier='d'); bpy.ops.object.shade_smooth()
    from mathutils.bvhtree import BVHTree
    o=t[0]; c,d=mid(o); top=c[2]+d[2]/2; T=BVHTree.FromPolygons([v.co.copy() for v in o.data.vertices],[tuple(p.vertices) for p in o.data.polygons]); drop(obs,lambda q,cc,dd:q not in t and cc[2]+dd[2]/2>top-.10)
    k=K('rope'); k.set((.30,.22,.12),.95); k2=K('grom'); k2.c=(1,1,1,1); bare('brs',(.5,.36,.14),.35,.9,rust=0); k2.mat='brs'
    for q in (-.27,.27):
        x=float(c[0]+d[0]*q); P=[]
        for i in range(17):
            a=math.radians(-24+i/16*228); dr=Vector((0,-math.cos(a),math.sin(a))); o0=Vector((x,float(c[1]),float(c[2])-d[2]*.10)); h=T.ray_cast(o0+dr*6,-dr)[0]
            if h: P.append(h+dr*.012)
        P=[Vector((x,P[0].y-.10,float(c[2]-d[2]/2)+.01))]+P+[Vector((x,P[-1].y+.10,float(c[2]-d[2]/2)+.01))]; k.tube([tuple(p) for p in P],.013,6); [k2.lathe([(.030,-.004),(.030,.004),(.016,.006),(.016,-.006)],p.x,p.y,p.z,10,'y') for p in (P[1],P[-2])]
    go(id,obs+[k.build(),k2.build()],sh=512,view=(-1,-1.4,.6),tm=4800)
def sandbags(id):
    """a curved wall of real-looking bags: filled, sagging over the ones below, with tied ends"""
    from mathutils import noise as mn
    k=K('bags'); k.c=(1,1,1,1); R=random.Random(5); T=[]
    for i,cn in enumerate(((.40,.31,.19),(.34,.27,.17),(.44,.36,.235))): cloth('bag%d'%i,cn,.95,.45,90); 
    def bag(x,y,z,rz,L=.56,W=.33,H=.165):
        k.mat='bag%d'%R.randrange(3); ph=R.uniform(0,50); n,m=9,10; M=Matrix.Translation((x,y,z))@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(R.uniform(-.04,.04),4,'Y'); G=[]
        for i in range(n+1):
            u=i/n*2-1; e=(1-abs(u)**3.2)**.45 if abs(u)<1 else 0; e=max(e,.10); row=[]
            for j in range(m):
                a=j/m*math.tau; ca,sa=math.cos(a),math.sin(a); yy=W/2*math.copysign(abs(ca)**.75,ca)*(.35+.65*e); zz=H/2*math.copysign(abs(sa)**.72,sa)*e; p=Vector((u*L/2,yy,H/2+zz)); q=mn.noise(p*7+Vector((ph,0,0))); p+=Vector((0,q*.018,q*.014)); p.z=max(p.z-.018*(1-u*u)*(1 if sa>0 else .3),.0); row.append(M@p)
            G.append(row)
        for i in range(n):
            for j in range(m): k.poly([G[i][j],G[i+1][j],G[i+1][(j+1)%m],G[i][(j+1)%m]],away=tuple(M@Vector(((i+.5)/n*L-L/2,0,H/2))),smooth=True)
        for g,s_ in ((G[0],-1),(G[-1],1)): k.poly(g,toward=tuple(M@Vector((s_*9,0,0))))
        k.mat='bag1'; e=M@Vector((L/2+.03,0,H*.5)); b=M@Vector((L/2-.01,0,H*.5)); k.cyl(tuple(b),tuple(e),.020,.040,6)
    rad=1.55
    for r in range(5):
        nb=9 if r%2==0 else 8; span=math.radians(176)
        for i in range(nb):
            a=math.pi*1.5-span/2+(i+.5)/9*span+(.5/9*span if r%2 else 0)
            if r==4 and 3<=i<=5: continue                                                                    # a gap to look through
            bag(math.cos(a)*(rad+R.uniform(-.02,.02)),math.sin(a)*rad+.6,r*.142,a+math.pi/2+R.uniform(-.06,.06))
    k.set((.24,.16,.09),.9); k.tex('roughwood',(1.0,.85,.65)); k.beam((-.34,-1.02,.70),(.34,-1.02,.70),.24,.05) if 0 else None
    go(id,[k.build()],sh=512,view=(-.9,1.4,.9) if 0 else (-1.0,-1.4,.8),tm=7600,aod=.15)
def crushed(id):
    """a small car after the crusher: folded roof, buckled sides, flat tyres, broken lamps"""
    from mathutils import noise as mn
    painted('teal',(.055,.23,.22),.42,.15,wear=.55,rust=.6,grime=.35,gh=.5,edge=.02,streak=.3); bare('steel2',(.20,.19,.18),.45,.7,rust=.6); flat('gls',(.014,.022,.024),.12,.3); flat('blk2',(.015,.015,.016),.8); bare('chr',(.52,.52,.53),.22,.95,rust=.15); flat('amb',(.55,.16,.01),.3); flat('redl',(.38,.01,.01),.3)
    nx,ny=54,24; L,W=3.9,1.72; k=K('car'); k.c=(1,1,1,1)
    def rg(v): return 1-2*abs(v)
    def top(u,v):
        x=(u-.5)*L; y=(v-.5)*W; cab=max(0,1-((u-.54)/.24)**4) if abs(u-.54)<.24 else 0; e=min(1,min(u,1-u)*9,min(v,1-v)*7); base=.40+.07*e+.17*cab*min(1,min(v,1-v)*6); f=rg(mn.noise(Vector((x*1.1+y*.5,y*1.7,1.3))))*.085+rg(mn.noise(Vector((x*2.7,y*2.2-x*.6,5))))*.050+mn.noise(Vector((x*6,y*6,2)))*.018; return Vector((x+.05*mn.noise(Vector((y*3,x,7))),y,base+f*(.45+.55*e)))
    def matof(u,v):
        c=abs(u-.54); q=mn.noise(Vector((u*9,v*7,3)))
        if .175<c<.235 and .14<v<.86 and q>-.25: return 'gls'
        return 'steel2' if q>.42 else 'teal'
    G=[[top(i/nx,j/ny) for j in range(ny+1)] for i in range(nx+1)]
    for i in range(nx):
        for j in range(ny): k.mat=matof((i+.5)/nx,(j+.5)/ny); k.poly([G[i][j],G[i+1][j],G[i+1][j+1],G[i][j+1]],toward=(0,0,99))
    def side(P,out,n=5):
        R_=[]
        for ip,p in enumerate(P):
            c=[]
            for q in range(n+1): t=q/n; b=min(1,min(ip,len(P)-1-ip)/3)*.10*math.sin(t*math.pi)+min(1,min(ip,len(P)-1-ip)/3)*.075*rg(mn.noise(Vector((p.x*1.9,p.y*1.9,t*2.4))))*math.sin(t*math.pi); c.append(Vector((p.x+out[0]*b,p.y+out[1]*b,p.z*(1-t)+.10*t)))
            R_.append(c)
        for i in range(len(R_)-1):
            u=abs(P[i].x); arch=out[1] and (abs(abs(P[i].x)-1.22)<.27)
            for q in range(n): 
                if arch and q>=n-2: continue
                k.mat='teal' if mn.noise(Vector((i*.4,q,8)))<.35 else 'steel2'; k.poly([R_[i][q],R_[i+1][q],R_[i+1][q+1],R_[i][q+1]],toward=(P[i].x+out[0]*99,P[i].y+out[1]*99,.3))
    side([G[i][0] for i in range(nx+1)],(0,-1)); side([G[i][ny] for i in range(nx+1)],(0,1)); side([G[0][j] for j in range(ny+1)],(-1,0)); side([G[nx][j] for j in range(ny+1)],(1,0))
    k.mat='blk2'; k.box(0,0,.085,L*.95,W*.93,.10)
    for sx in (-1,1):
        for sy in (-1,1):                                                                                  # tyres pressed flat
            n=16; x0,y0=sx*1.22,sy*(W/2-.02); pr=lambda a,r:(x0+math.cos(a)*r*1.12,max(.0,.20+math.sin(a)*r*.74)); 
            for q in range(n):
                a0,a1=q/n*math.tau,(q+1)/n*math.tau; p0,p1=pr(a0,.27),pr(a1,.27); i0,i1=pr(a0,.16),pr(a1,.16); y1,y2=y0+sy*.075,y0-sy*.12; k.mat='blk2'; k.poly([(p0[0],y1,p0[1]),(p1[0],y1,p1[1]),(p1[0],y2,p1[1]),(p0[0],y2,p0[1])],away=(x0,(y1+y2)/2,.2),smooth=True); k.poly([(p0[0],y1,p0[1]),(p1[0],y1,p1[1]),(i1[0],y1+sy*.012,i1[1]),(i0[0],y1+sy*.012,i0[1])],toward=(x0,y1+sy*9,.2)); k.mat='steel2'; k.poly([(i0[0],y1-sy*.01,i0[1]),(i1[0],y1-sy*.01,i1[1]),(x0,y1-sy*.05,.20)],toward=(x0,y1+sy*9,.2))
    k.mat='chr'; pts=[(-L/2-.10,-.80,.20),(-L/2-.15,-.45,.23),(-L/2-.09,-.05,.18),(-L/2-.17,.35,.24),(-L/2-.08,.80,.17)]; k.tube(pts,.045,7); pts=[(L/2+.08,-.78,.26),(L/2+.15,-.3,.22),(L/2+.09,.2,.27),(L/2+.05,.66,.10)]; k.tube(pts,.042,7)
    for s in (-1,1): k.mat='chr'; k.lathe([(.10,0),(.105,-.03),(.085,-.035),(.07,-.01),(0,.01)],-L/2-.03,s*.60,.34,14,'x'); k.mat='gls'; k.cyl((-L/2-.035,s*.60,.34),(-L/2-.050,s*.60,.34),.07,seg=12); k.mat='redl'; k.box(L/2+.06,s*.66,.31,.03,.20,.08,.01); k.mat='amb'; k.box(-L/2-.07,s*.79,.30,.03,.07,.05,.01)
    o=k.build(); o.data.transform(Matrix.Rotation(math.radians(90),4,'Z')); go(id,[o],size=1024,sh=640,view=(-1.2,-1.3,.7),tm=6500)
def engine(id): obs=stick(get('engine')['b']); go(id,obs,sh=512,view=(-1.1,-1.4,.5))
def people(id):
    """the survivors are plain block figures in the game, so that is what they become: painted toy figures on one stand, 1:8"""
    N.SC=8; obs=[]; k=K('st'); k.tex('oak',(1.0,1.0,1.0)); k.box(0,0,0,1.12,.24,.022,.005); flat('face',(.03,.022,.018),.6); names=['WANDERER','FARMER','SCRAPPER','GUARD','TRADER','SHAMBLER']; flat('plink',(.03,.022,.012),.6); reset_=None; A=load(RAW); G={}
    for o in A: G.setdefault(o.name.split('|')[0],[]).append(o)
    P=[G['p%d'%i] for i in range(6)]; only_these(A,[o for p in P for o in p])
    for p in P:
        bake_in(p)
        for o in p:
            for m in o.data.materials:
                if not m.get('done'): m['done']=1; surf(m.name.split('.')[0],m)
            soften(o,.022,2,40)
    for i,p in enumerate(P): lo,hi=bounds(p); scale_all(p,1/8); bake_in(p); a,b=bounds(p); [o.data.transform(Matrix.Translation((-.46+i*.184-(a[0]+b[0])/2,-(a[1]+b[1])/2+.01,.022-a[2]))) for o in p]; obs+=p; obs.append(label(names[i],.009,(-.46+i*.184,-.1205,.011),(90,0,0),'plink',res=1))
    go(id,obs+[k.build()],size=1024,sh=512,view=(-.4,-1.6,.45),tm=9000,aod=.04); N.SC=1
def gate(obs): pass
def track_bed(obs):
    """rails and sleepers under the boxcar"""
    lo,hi=bounds(obs); k=K('rails'); k.c=(1,1,1,1); bare('rail',(.22,.17,.14),.45,.6,rust=.6); L=hi[0]-lo[0]; cy=(lo[1]+hi[1])/2; k.tex('roughwood',(.75,.62,.50))
    for i in range(24): k.box(lo[0]+(i+.5)*L/24,cy,lo[2]-.30,.24,2.5,.16)
    k.mat='rail'; k.c=(1,1,1,1)
    for s in (-1,1): k.box((lo[0]+hi[0])/2,cy+s*.75,lo[2]-.14,L,.07,.14); k.box((lo[0]+hi[0])/2,cy+s*.75,lo[2]-.14,L,.14,.03)
    k.tex('gravel',(1.1,1.05,1.0)); 
    with k.at((lo[0]+hi[0])/2,cy,lo[2]-.40,rz=90): k.prism([(-1.9,0),(1.9,0),(1.5,.20),(-1.5,.20)],-L/2,L/2)
    return obs+[k.build()]
def fire(id):
    """the camp's ring of stones and log seats, with a real fire: split wood, embers, curling flames, and a pot on a tripod"""
    obs=near(get('post')['b'],7.4,10.8,1.5,3.9); st=[]; keep=[]
    for o in list(obs):
        c,d=mid(o); m=o.data.materials[0].name; print('NOTE fire',m,[round(float(v),2) for v in (*c,*d)])
    lo,hi=bounds(obs); hot=[o for o in obs if o.data.materials[0].name.startswith(('G_','P_','E_')) and any(q in o.data.materials[0].name for q in ('ff','e0','d9','f'))]
    ring=[o for o in obs if mid(o)[1].max()<.42 and mid(o)[1].min()>.10]; C=bounds(ring) if ring else (lo,hi); cx,cy=(C[0][0]+C[1][0])/2,(C[0][1]+C[1][1])/2; g=float(lo[2])
    for o in list(obs):
        c,d=mid(o); r=math.hypot(c[0]-cx,c[1]-cy)
        if r<.36 and d.max()<1.2: obs.remove(o); bpy.data.objects.remove(o)
    k=K('fire'); R=random.Random(6); k.tex('bark',(.75,.62,.52))
    for i in range(9): a=i*.70+R.uniform(-.1,.1); r=.40+R.uniform(-.05,.05); t=Vector((cx-math.cos(a)*.05,cy-math.sin(a)*.05,g+.40+R.uniform(-.03,.06))); k.cyl((cx+math.cos(a)*r,cy+math.sin(a)*r,g+.04),t,.036+R.uniform(-.008,.01),.024,seg=6)
    flat('ash',(.10,.09,.085),.95); flat('ember',(.5,.10,.02),.9,0,(1,.20,.02),1.0); k.mat='ash'; k.c=(1,1,1,1); k.lathe([(.44,g),(.34,g+.035),(.15,g+.06),(0,g+.065)],cx,cy,seg=20); k.mat='ember'; [k.ball((cx+math.cos(a)*r,cy+math.sin(a)*r,g+.065),R.uniform(.025,.05),6,4) if hasattr(k,'ball') else k.box(cx+math.cos(a)*r,cy+math.sin(a)*r,g+.05,.07,.06,.04,.01) for a,r in [(R.uniform(0,6.28),R.uniform(.02,.26)) for _ in range(18)]]
    for n,c in enumerate(((1,.16,.015),(1,.40,.04),(1,.74,.20))): flat('fl%d'%n,c,.9,0,c,1.0)
    for i in range(15):
        n=0 if i<6 else 1 if i<11 else 2; k.mat='fl%d'%n; a=i*2.4; r=(.19,.12,.05)[n]*R.uniform(.7,1.1); h=(.42,.56,.40)[n]*R.uniform(.75,1.15); w=(.10,.085,.06)[n]; x,y=cx+math.cos(a)*r,cy+math.sin(a)*r; ph=R.uniform(0,6); P=[]
        for q in range(7): u=q/6; rr=w*(math.sin(min(1,u*1.6+.18)*math.pi/2)*(1-u)**.8+.0) if q else w*.45; P.append((Vector((x-math.cos(a)*r*.9*u+.045*math.sin(ph+u*5)*u,y-math.sin(a)*r*.9*u+.045*math.cos(ph+u*4)*u,g+.07+h*u)),max(rr,.002)))
        for (p,r0),(q,r1) in zip(P,P[1:]):
            for j in range(6): b0,b1=j/6*math.tau,(j+1)/6*math.tau; k.poly([p+Vector((math.cos(b0)*r0,math.sin(b0)*r0*.7,0)),p+Vector((math.cos(b1)*r0,math.sin(b1)*r0*.7,0)),q+Vector((math.cos(b1)*r1,math.sin(b1)*r1*.7,0)),q+Vector((math.cos(b0)*r1,math.sin(b0)*r1*.7,0))],away=tuple((p+q)/2),smooth=True)
    bare('iron',(.050,.048,.046),.6,.7,rust=.25,grime=.3); k.mat='iron'; k.c=(1,1,1,1); top=Vector((cx,cy,g+1.62))
    for i in range(3): a=i*math.tau/3+.5; k.cyl((cx+math.cos(a)*.74,cy+math.sin(a)*.74,g),top+Vector((-math.cos(a)*.05,-math.sin(a)*.05,.07)),.016,seg=7)
    k.lathe([(.05,-.02),(.055,.0),(.05,.02)],cx,cy,g+1.60,10); k.cyl((cx,cy,g+1.58),(cx,cy,g+1.26),.006,seg=5); z=g+.80; k.lathe([(0,0),(.12,.005),(.17,.05),(.185,.12),(.175,.20),(.19,.215),(.19,.225),(.165,.22),(.165,.17),(0,.165)],cx,cy,z,20); k.tube([(cx-.18,cy,z+.20),(cx-.15,cy,z+.36),(cx,cy,z+.46),(cx+.15,cy,z+.36),(cx+.18,cy,z+.20)],.007,6)
    flat('stew',(.22,.075,.02),.35); k.mat='stew'; k.cyl((cx,cy,z+.166),(cx,cy,z+.172),.163,seg=18); go(id,obs+[k.build()],sh=512,view=(-1.0,-1.4,.65),tm=5200)
def red_car(obs):
    big=max(obs,key=lambda o:(lambda d:d[0]*d[1]*d[2])(mid(o)[1])); lo,hi=bounds(obs); m0=big.data.materials[0].name; painted('oxred',(.235,.050,.030),.62,wear=.45,rust=.55,grime=.35,gh=1.6,streak=.6,edge=.02,pic=SRC+'corr.png',tile=1.1)
    for o in obs:
        for i,m in enumerate(o.data.materials):
            if m and m.name==m0: o.data.materials[i]=bpy.data.materials['oxred']
    b0,b1=bounds([big]); k=K('coup'); k.c=(1,1,1,1); bare('dk',(.09,.085,.08),.5,.6,rust=.4); k.mat='dk'; cy=float(b0[1]+b1[1])/2; z=float(b0[2])-.10; [k.box(float(e)+s*.10,cy,z,.75,.22,.20,.02) for s,e in ((-1,b0[0]),(1,b1[0]))]; return track_bed(obs)+[k.build()]
R2={'rustfall-workbench':bench,'rustfall-rain-catcher':rain,'rustfall-garden-bed':garden,'rustfall-trading-post':real('post',(3.3,7.2,2.8,5.6),sh=640,size=2048,view=(-1.1,-1.4,.5),tm=9000),'rustfall-campfire':fire,
 'rustfall-water-tower':model('tower',4,'WATER TOWER 1:4',view=(-1.1,-1.5,.25)),'rustfall-watchtower':model('watch',4,'WATCHTOWER 1:4',view=(-1.1,-1.5,.35)),'rustfall-gas-station':model('gas',8,'ABANDONED GAS STATION 1:8',view=(-1.0,-1.5,.7),pad=.10),'rustfall-boxcar':model('boxcar',6,'BOXCAR 1:6',pre=red_car,ground='gravel',view=(-1.0,-1.5,.45),pad=.12,tint=(1,1,1)),
 'rustfall-crane':model('crane',4,'YARD CRANE 1:4',view=(-1.3,-1.4,.35)),'rustfall-crash-site':model('crash',16,'CRASH SITE 1:16',view=(-1.3,-1.2,.9),pad=.10,aod=.06),'rustfall-boss':model('boss',6,'THE BOSS 1:6',view=(-.8,-1.6,.3),ground='concrete',tint=(.8,.78,.74)),
 'rustfall-aircraft-engine':engine,'rustfall-barrels':real('drums',sh=384),'rustfall-tarped-crates':tarp,'rustfall-billboard':poster,'rustfall-crushed-car':crushed,'rustfall-sandbag-nest':sandbags,'rustfall-loot-cache':real('cache',sh=384,view=(-.9,-1.4,.7),tm=2600),'rustfall-block-figures':people}
if __name__=='__main__': run(R2)
