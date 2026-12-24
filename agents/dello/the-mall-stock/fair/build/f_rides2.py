from f_park import *
from f_park1 import board,mv
def rings(mat,R,n=24,caps=(0,0),name='rings'):
    """a body from flat rounded outlines stacked up: (z, half x, half y, shift y, squareness 2 = round, 4 = boxy)"""
    V_=[];F=[]
    for z,a,b,dy,e in R:
        for i in range(n): c,s=math.cos(i/n*math.tau),math.sin(i/n*math.tau); V_.append((a*math.copysign(abs(c)**(2/e),c),dy+b*math.copysign(abs(s)**(2/e),s),z))
    for j in range(len(R)-1):
        for i in range(n): F.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    if caps[0]: F.append(tuple(range(n))[::-1])
    if caps[1]: F.append(tuple((len(R)-1)*n+i for i in range(n)))
    me=bpy.data.meshes.new(name); me.from_pydata(V_,[],F); me.uv_layers.new(name='uv'); me.materials.append(bpy.data.materials[mat]); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); [setattr(p,'use_smooth',True) for p in me.polygons]; shadeauto(o,42); return o
def bumper(col,num,pole=3.2):
    """one bumper car, 1.75 m long, nose to -Y, on z=0"""
    if not bpy.data.materials.get('b_num'): image('b_num',TMP+'/sg_num.png',.35); metal('b_chrome',(.80,.82,.84),.12,.12,20); s=M_('b_seat'); s.put(s.mix(1,(.05,.045,.045),s.ramp(s.noise(30,4),.3,.7,.8,1.2),'MULTIPLY'),.5,0,bump=s.noise(90,3),h=.0006); paint('b_tub',(.03,.03,.032),.7,0); glow('b_lamp',(1,.86,.6),.9); s=M_('b_rub'); s.put(s.mix(s.ramp(s.noise(5,5),.5,.8,0,.5),(.022,.022,.024),(.10,.095,.09)),.8,0)
        # sparkle paint, with scuffs
    if not bpy.data.materials.get('b_'+col):
        c={'red':(.50,.02,.022),'yellow':(.80,.42,.03),'teal':(.02,.26,.27)}[col]; s=M_('b_'+col); f=s.n('TexVoronoi',{'Vector':s.pos(),'Scale':260}).outputs['Color']; g=s.n('SeparateColor',{0:f}).outputs[0]; sc=s.ramp(s.noise(14,6,rough=.75),.60,.72,0,.55); s.put(s.mix(sc,s.mix(1,c,s.ramp(g,0,1,.75,1.45),'MULTIPLY'),[q*.5+.05 for q in c]),s.math('ADD',.16,s.math('MULTIPLY',sc,.5)),.25)
    B='b_'+col; e=2.7; o=[]
    o.append(rings('b_rub',[(.13,.70,.78,0,e),(.12,.80,.88,0,e),(.17,.845,.925,0,e),(.255,.865,.945,0,e),(.34,.845,.925,0,e),(.38,.79,.87,0,e),(.37,.70,.78,0,e)],28))
    o.append(rings(B,[(.36,.77,.85,0,e),(.44,.775,.855,0,e),(.56,.755,.835,0,e),(.66,.70,.79,.005,e),(.715,.64,.73,.01,e),(.725,.59,.68,.015,e),(.70,.555,.645,.02,e)],28)); o.append(rings('b_chrome',[(.375,.778,.858,0,e),(.385,.79,.87,0,e),(.405,.79,.87,0,e),(.415,.778,.858,0,e)],28))
    o.append(rings('b_tub',[(.70,.557,.647,.02,e),(.42,.52,.60,.03,e),(.24,.50,.58,.03,e)],20,(0,1)))
    # nose cowl with a lamp and a number, seat, headrest
    from f_rides1 import loft
    c=loft(B,[(.03,.66,.42,.10),(.16,.735,.43,.155),(.36,.72,.41,.17),(.56,.655,.36,.14),(.70,.58,.26,.09),(.775,.52,.13,.04)],n=14,sub=2); o.append(c)
    o.append(loft('b_seat',[(.10,.50,.50,.07),(-.08,.52,.52,.085),(-.26,.52,.51,.08)],n=10)); bk=rings('b_seat',[(.50,.50,.075,.0,3.4),(.70,.52,.085,.02,3.4),(.86,.49,.080,.06,3.4),(.95,.40,.05,.08,3)],18,(0,1)); move(bk,T_(0,.40,0)); o.append(bk); sh=rings(B,[(.62,.55,.10,.0,3.6),(.80,.55,.11,.03,3.6),(.93,.50,.09,.075,3.6),(.99,.40,.04,.09,3)],18,(0,1)); move(sh,T_(0,.485,0)); o.append(sh)
    for x in(-.17,0,.17): o.append(tube('b_tub',[(x,.335,.56),(x,.335,.74),(x,.375,.90)],.006,4,1,caps=False))
    o.append(tube('b_chrome',[(-.49,.46,.88),(-.36,.545,.985),(.36,.545,.985),(.49,.46,.88)],.014,6,3))
    # lamp in the nose, side lamps, roundels, steering, pole
    o.append(O('b_chrome',lambda k:(k.lathe([(.085,-.04),(.105,.0),(.10,.035),(.085,.045)],0,0,0,14,'y')))); move(o[-1],T_(0,-.745,.585)@Rx(180)); o.append(ball('b_lamp',(0,-.755,.585),(.082,.035,.082),12,6))
    def badge(x,y,z,r,M):
        k=K('n'); k.set(mat='b_num'); P_=[M@Vector((r*math.cos(i/16*math.tau),0,r*math.sin(i/16*math.tau))) for i in range(16)]; i0=num%3; j0=num//3; k.poly([p+Vector((x,y,z)) for p in P_],uv=[((i0+.5+.455*math.cos(i/16*math.tau))/3,1-(j0+.5-.455*math.sin(i/16*math.tau))/2) for i in range(16)],toward=Vector((x,y,z))+M@Vector((0,-9,0))); return k.build(smooth=False)
    o.append(badge(0,-.445,.905,.125,(Rx(-72)).to_3x3())); o.append(badge(0,.60,.80,.115,(Rz(180)@Rx(-8)).to_3x3()))
    o.append(tube('b_chrome',[(0,-.13,.70),(0,.02,.88)],.018,6,1)); w=O('b_tub',lambda k:k.lathe([(.150+.016*math.cos(t/6*math.tau),.016*math.sin(t/6*math.tau)) for t in range(7)],seg=18)); w2=O('b_chrome',lambda k:([k.cyl((0,0,0),(.145*math.cos(a),.145*math.sin(a),0),.009,seg=4,caps=False) for a in(.5,2.64,4.71)],k.cyl((0,0,-.02),(0,0,.018),.03,seg=8))); move([w,w2],T_(0,.03,.89)@Rx(40)); o+=[w,w2]
    if pole: o.append(tube('b_chrome',[(0,.60,.60),(0,.66,1.4),(0,.70,pole-.1)],.017,6,2)); o.append(O('b_chrome',lambda k:k.lathe([(.045,.58),(.040,.70),(.02,.74)],0,.605,0,8))); o.append(O('b_tub',lambda k:k.box(0,.70,pole-.1,.10,.22,.03,.008)))
    return o
def cars(id):
    B=park('createBumperCars'); PV={}
    for q in list(B):
        m=re.match(r'bumper car animation pivot (\d+)/(.*)',q.name)
        if m:
            P=np.array([tuple(<email>) for v in q.data.vertices]); c=(P.min(0)+P.max(0))/2; d=PV.setdefault(int(m[1]),{}); d['b' if 'perimeter' in m[2] else 'w' if m[2].startswith('steering wheel') else 'x']=c; B.remove(q); bpy.data.objects.remove(q)
    mv(B,lambda n:'sign decal' in n,(0,-.10,.28)); board(B,'sign decal')
    print('NOTE pivots',{k:[round(float(v),2) for v in d['b'][:2]] for k,d in sorted(PV.items())})
    for k,(x,z,ph) in {7:(1.75,1.25,5.1),8:(3.15,2.2,5.85)}.items():   # the small-phone version of the game leaves two of the eight cars out; its own layout says where they stand
        PV[k]={'b':np.array([x,-z,0]),'w':np.array([x-.28*math.cos(ph)+.52*math.sin(ph),-z-(.28*math.sin(ph)+.52*math.cos(ph)),0])}
    parts=[]
    for i,(k,d) in enumerate(sorted(PV.items())):
        f=(d['w']-d['b'])[:2]; a=math.degrees(math.atan2(f[1],f[0]))+90; j=join(bumper(('red','yellow','teal')[i%3],i,3.90),'car_%d'%(i+1)); act(j); m=j.modifiers.new('d','DECIMATE'); m.ratio=min(1,980/tris(j)); bpy.ops.object.modifier_apply(modifier='d'); j.location=(d['b'][0],d['b'][1],.38); j.rotation_euler=(0,0,math.radians(a)); parts.append(j)
    base=join(B,'base'); bpy.context.view_layer.update(); print('NOTE cars',tris(base),[tris(p) for p in parts]); finish(id,[base,*parts],size=2048,shelf=1024,q=58,parts=True,view=(-.8,-1.5,.32),ao_dist=.5,ao=.55,boost={'sign':2.4,'b_':1.5,'b_num':2},cs=6)
def onecar(id): o=join(bumper('red',2,2.45),'car'); finish(id,[o],size=1024,shelf=512,q=72,view=(-1.0,-1.4,.75),ao_dist=.25,ao=.6,boost={'b_num':1.8},cs=8)
def tower(id):
    B=park('createDropTower'); mv(B,lambda n:'sign decal' in n,(0,-.12,.30)); board(B,'sign decal',1.2)
    for q in list(B):          # softer seats
        if 'padded seat back' in q.name or 'seat base' in q.name: bevel(q,.03,2,30); shadeauto(q,50)
    c=group(B,lambda n:n.startswith('guided drop'),'carriage',(0,0,1.5)); b=join([q for q in bpy.context.scene.objects if q.type=='MESH' and q!=c],'base'); print('NOTE',tris(b),tris(c)); finish(id,[b,c],size=2048,shelf=1024,q=58,parts=True,view=(-.9,-1.5,.35),ao_dist=.4,ao=.55,boost=BO,cs=6)
def ship(id):
    """the Copper Corsair: the game's frame and gate; a real hull, sail and lantern"""
    B=park('createPirateShip'); piv=Vector((0,0,5.18))
    for q in list(B):
        if '/' in q.name: B.remove(q); bpy.data.objects.remove(q)
    mv(B,lambda n:'sign decal' in n,(0,-.10,.10)); board(B,'sign decal',1.2)
    PL=wood('p_plank',(1.15,.72,.42),.9,.5,(0,0,0),tex='plank',gain=1.7,wear=.3); DK=wood('p_dark',(.75,.48,.32),1.1,.5,tex='plank',gain=1.2,wear=.4); RED=paint('p_red',(.46,.03,.03),.40,.6,(.36,.22,.12),.012,.12,5,dirt=.15); TE=paint('p_teal',(.02,.20,.22),.42,.6,(.36,.22,.12),.012,.12,5,dirt=.15); GO=metal('p_gold',(.88,.58,.20),.28,.3,8,dark=.2); s=M_('p_sail'); u=s.n('SeparateXYZ',{0:s.pos()}).outputs[2]; st=s.math('GREATER_THAN',s.math('FRACT',s.math('MULTIPLY',u,1.55)),.5); s.put(s.mix(1,s.mix(st,(.80,.70,.52),(.46,.04,.035)),s.ramp(s.noise(2.5,6),.3,.75,1.05,.78),'MULTIPLY'),.9,0); STL='w_steelDark'; SEAT=paint('p_seat',(.36,.03,.03),.5,0,scale=14)
    N=26; L_=4.55
    def beam(t): return max(.05,1.36*(1-abs(t)**(2.4 if t>0 else 3.4))**.62+(.45*max(0,-t)**5))
    keel=lambda t:2.62+1.75*abs(t)**3.2; gun=lambda t:4.22+1.25*abs(t)**2.4
    def sec(t,k,inn=0): b=beam(t)-inn; z0,z1=keel(t)+inn*1.2,gun(t); return (b*math.sin(k*math.pi/2)**.62,z0+(z1-z0)*k**1.35)
    ks=[0,.12,.28,.45,.62,.78,.90,1]; o=[]
    def shell(k,lo,hi,inn,sg):
        for i in range(N):
            t0,t1=-1+2*i/N,-1+2*(i+1)/N
            for a,b in zip(ks,ks[1:]):
                if a<lo-1e-6 or b>hi+1e-6: continue
                q=[(t0,a),(t1,a),(t1,b),(t0,b)]; k.poly([(t*L_,sg*sec(t,h,inn)[0],sec(t,h,inn)[1]) for t,h in q],**({'away':((t0+t1)/2*L_,0,4.6)} if not inn else {'toward':((t0+t1)/2*L_,0,4.9)}),smooth=True)
    for mt,lo,hi in((DK,0,.45),(PL,.45,.78),(RED,.78,1)): o.append(O(mt,lambda k:[shell(k,lo,hi,0,sg) for sg in(1,-1)],smooth=35))
    o.append(O(PL,lambda k:[shell(k,.45,1,.07,sg) for sg in(1,-1)],smooth=35))
    # transom at the stern, trim lines, rails, keel band
    o.append(O(TE,lambda k:k.poly([(-L_-.002,sg*sec(-1,h)[0],sec(-1,h)[1]) for sg,H in((1,ks),(-1,ks[::-1][:-1])) for h in H],away=(0,0,4)),smooth=0))
    line=lambda h,off,n=N:[[( -L_+2*L_*i/n,sg*(sec(-1+2*i/n,h)[0]+off),sec(-1+2*i/n,h)[1]) for i in range(n+1)] for sg in(1,-1)]
    for h,r,m in((1,.055,GO),(.78,.028,GO),(.45,.032,DK)):
        for P in line(h,.012 if h<1 else -.03): o.append(tube(m,P,r,6,1))
    o.append(tube(GO,[(L_*t,0,keel(t)-.03) for t in[-1+2*i/20 for i in range(21)]],.07,6,1)); 
    # scroll at the bow, lantern at the stern, round shields along the side
    sp=[(L_-.02,0,5.30)]+[(L_+.42+.42*(1-i/13)*math.cos(math.pi*1.05-i*.62),0,5.62+.42*(1-i/13)*math.sin(math.pi*1.05-i*.62)) for i in range(12)]; o.append(tube(GO,sp,[.12]+[.12-.006*i for i in range(12)],8,2))
    o.append(O(GO,lambda k:(k.lathe([(.05,0),(.05,.28),(.16,.32),(.17,.36)],-L_+.12,0,5.42,8),k.lathe([(.20,.74),(.06,.90),(.03,.98),(0,1.0)],-L_+.12,0,5.42,8)),smooth=0)); o.append(O('w_lamp' if bpy.data.materials.get('w_lamp') else glow('w_lamp',(1,.78,.42),1),lambda k:k.lathe([(.14,.36),(.17,.74)],-L_+.12,0,5.42,8),smooth=0)); o.append(O(GO,lambda k:[k.cyl((-L_+.12+.16*math.cos(a),.16*math.sin(a),5.78),(-L_+.12+.19*math.cos(a),.19*math.sin(a),6.16),.016,seg=4,caps=False) for a in[(i+.5)/8*math.tau for i in range(8)]]))
    for i,t in enumerate((-.66,-.42,-.18,.18,.42,.66)):
        for sg in(1,-1):
            y,z=sec(t,.62); d=O((TE,GO,RED)[i%3],lambda k:k.lathe([(0,.075),(.10,.07),(.23,.035),(.25,0)],seg=12)); r=O(GO,lambda k:k.lathe([(.235,.03),(.265,.04),(.275,.0)],seg=12)); move([d,r],T_(t*L_,sg*(y+.0),z)@Rx(-90*sg-8*sg)); o+=[d,r]
    # deck, benches that face each other, lap bars
    dk=3.55; o.append(O(PL,lambda k:k.poly([(L_*t,sg*(sec(t,.62,.07)[0]),dk) for sg,T in((1,[-.86+.172*i for i in range(11)]),(-1,[.86-.172*i for i in range(11)])) for t in T],toward=(0,0,9)),smooth=0))
    for x in(-3.0,-2.05,-1.1,1.1,2.05,3.0):
        s_=1 if x>0 else -1; w=2*(sec(x/L_,.78,.07)[0])-.16; up=.10*abs(x)-.05; o.append(O(SEAT,lambda k:(k.box(x,0,dk+.36+up,.40,w,.11),k.beam((x+s_*.20,0,dk+.42+up),(x+s_*.33,0,dk+1.00+up),w,.10,up=(1,0,0))),.03,2)); o.append(O(PL,lambda k:k.box(x,0,dk,.34,w*.94,.38+up),0,smooth=0)); o.append(tube(GO,[(x-s_*.05,w/2-.02,dk+.52+up),(x-s_*.24,w/2-.10,dk+.74+up),(x-s_*.24,-w/2+.10,dk+.74+up),(x-s_*.05,-w/2+.02,dk+.52+up)],.022,6,1))
    # hangers from the axle, mast, yard, a full sail, ropes, pennant
    for sg in(1,-1):
        o.append(O(STL,lambda k:([k.beam((0,sg*1.52,5.18),(x,sg*1.47,4.30),.12,.09,up=(0,1,0)) for x in(-1.35,-.45,.45,1.35)],k.beam((-1.55,sg*1.47,4.27),(1.55,sg*1.47,4.27),.13,.12),k.lathe([(0,-.10),(.34,-.10),(.34,.10),(0,.10)],0,sg*1.52,5.18,14,'y'))))
        for x in(-1.35,1.35): o.append(tube(GO,[(x,sg*1.47,4.27),(x,sg*(sec(x/L_,1)[0]-.03),4.24)],.05,6,1))
    mx=.0; o.append(O(PL,lambda k:(k.cyl((mx,0,dk),(mx,0,9.1),.11,.06,seg=10),k.cyl((mx,-1.75,8.35),(mx,1.75,8.35),.055,seg=8),k.cyl((mx,-1.55,6.05),(mx,1.55,6.05),.045,seg=8)))); o.append(ball(GO,(mx,0,9.14),.10,10,6))
    V_=[];F=[];a,b=10,8
    for j in range(b+1):
        for i in range(a+1): u,v=i/a,j/b; w=1.62-.12*(1-v); V_.append((mx+.16+.62*math.sin(math.pi*v)**.8*math.sin(math.pi*u)**.6,(u-.5)*2*w,6.08+2.24*v-.10*math.sin(math.pi*u)*(1-v)))
    for j in range(b):
        for i in range(a): q=j*(a+1)+i; F.append((q,q+1,q+a+2,q+a+1))
    me=bpy.data.meshes.new('sail'); me.from_pydata(V_,[],F); me.uv_layers.new(name='uv'); me.materials.append(bpy.data.materials['p_sail']); [setattr(p,'use_smooth',True) for p in me.polygons]; q=bpy.data.objects.new('sail',me); bpy.context.scene.collection.objects.link(q); m=q.modifiers.new('s','SOLIDIFY'); m.thickness=.02; act(q); bpy.ops.object.modifier_apply(modifier='s'); o.append(q)
    for x,z in((L_+.05,5.36),(-L_+.12,6.40)): o.append(tube(DK,[(mx,0,8.9),(x*.5,0,(8.9+z)/2-.12),(x,0,z)],.018,4,2,caps=False))
    for sg in(1,-1):
        for x in(-.75,.75): o.append(tube(DK,[(mx,0,8.7),(x,sg*1.30,4.30)],.014,4,1,caps=False))
    o.append(strip(RED,[(mx,0,9.0),(mx-.45,.04,9.03),(mx-.95,-.05,8.94),(mx-1.5,.03,8.98)],[(0,0,1)]*4,[.30,.24,.16,.02],.012,3))
    sw=join(o,'ship'); sw.data.transform(Matrix.Translation(-piv)); sw.location=piv; b=join(B,'base'); bpy.context.view_layer.update(); print('NOTE ship',tris(b),tris(sw)); finish(id,[b,sw],size=2048,shelf=1024,q=58,parts=True,view=(-.75,-1.5,.35),ao_dist=.5,ao=.55,boost={'sign':2.4,'p_':1.4},cs=6)
def rail(id):
    B=park('createMiniRailway'); mv(B,lambda n:'sign decal' in n,(0,-.13,.42)); board(B,'sign decal')
    ps=[]
    for nm,t in(('engine',lambda n:n.startswith('miniature railway train')),('carriage_1',lambda n:n.startswith('railway carriage 1')),('carriage_2',lambda n:n.startswith('railway carriage 2'))):
        g=[q for q in B if t(q.name)]
        if not g: print('NOTE nothing for',nm,{q.name.split('/')[0] for q in B if '/' in q.name}); continue
        B=[q for q in B if q not in g]; j=join(g,nm); c=centre_of(j); c.z=.38; j.data.transform(Matrix.Translation(-c)); j.location=c; ps.append(j)
    b=join(B,'base'); bpy.context.view_layer.update(); print('NOTE rail',tris(b),[tris(p) for p in ps]); finish(id,[b,*ps],size=2048,shelf=1024,q=56,parts=True,view=(-.8,-1.5,.5),ao_dist=.3,ao=.6,boost={'sign':2.4,'brass':1.3,'w_paintGreen':1.5},cs=6)
def engine(id):
    """the Willow Line engine by itself, turned to face the front, with spoked wheels and coupling rods"""
    B=park('createMiniRailway'); G=[q for q in B if q.name.startswith('miniature railway train')]; [bpy.data.objects.remove(q) for q in B if q not in G]; bar=next(q for q in G if 'boiler barrel' in q.name); chim=next(q for q in G if q.name.endswith('/chimney')); cab=next(q for q in G if 'driver cab' in q.name); d=centre_of(chim)-centre_of(cab); a=math.degrees(math.atan2(d.y,d.x)); j0=centre_of(bar); hubs=[centre_of(q)-j0 for q in G if 'wheel bearing hub' in q.name]; M=Rz(-90-a)@T_(-j0.x,-j0.y,0)
    G=[q for q in G if not any(k in q.name for k in('driving wheel','wheel bearing hub','coupling rod')) or bpy.data.objects.remove(q)]; move(G,M); W=[Rz(-90-a)@h for h in hubs]; ax=sorted({round(w.y,1) for w in W}); X=max(abs(w.x) for w in W); print('NOTE axles',ax,X,sorted(round(w.y,2) for w in W))
    RED=paint('e_red',(.44,.03,.025),.38,.4,(.3,.28,.26),.004,.1,16); ST=metal('e_steel',(.62,.62,.60),.25,.3,20,dark=.25); R=.215; zc=.57; ys=[sum(w.y for w in W if round(w.y,1)==q)/max(1,len([w for w in W if round(w.y,1)==q])) for q in ax]; ys=ys if len(ys)==3 else [min(w.y for w in W),(min(w.y for w in W)+max(w.y for w in W))/2,max(w.y for w in W)]; P=[]
    for i,y in enumerate(ys):
        o=[]
        for sg in(1,-1):
            o.append(O(ST,lambda k:k.lathe([(.180,-.035),(R+.028,-.035),(R+.028,-.022),(R,-.018),(R-.004,.035),(.180,.035),(.180,-.035)],sg*0,0,0,22,'x'))); o.append(O(RED,lambda k:(k.lathe([(.182,-.018),(.160,-.018),(.160,.018),(.182,.018)],0,0,0,22,'x'),k.lathe([(0,-.03),(.055,-.03),(.055,.03),(0,.03)],0,0,0,10,'x'),[k.beam((0,.05*math.cos(t),.05*math.sin(t)),(0,.165*math.cos(t),.165*math.sin(t)),.024,.020,up=(1,0,0),caps=False) for t in[u/10*math.tau for u in range(10)]],k.box(0,0,-.16,.030,.17,.07,.0)))); o.append(O(ST,lambda k:k.lathe([(0,-.075),(.022,-.075),(.022,.075),(0,.075)],0,.0,.105,8,'x')))
            for q in o[-3:]: move(q,(Matrix.Scale(-1,4,(1,0,0)) if sg<0 else Matrix.Identity(4))@T_(X+.02,0,0)); 
            if sg<0: [q.data.flip_normals() for q in o[-3:]]
        o.append(O(ST,lambda k:k.cyl((-X,0,0),(X,0,0),.03,seg=8,caps=False))); w=join(o,'axle_%d'%(i+1)); w.location=(0,y,zc); P.append(w)
    G.append(O(ST,lambda k:[(k.box(sg*(X+.095),(ys[0]+ys[-1])/2,zc+.075,.022,ys[-1]-ys[0]+.12,.055,.006),[k.lathe([(0,-.018),(.045,-.018),(.045,.018),(0,.018)],sg*(X+.095),y,zc+.105,10,'x') for y in ys]) for sg in(1,-1)]))
    b=join(G,'body'); lo=zc-R-.0; b.data.transform(T_(0,0,-lo)); [setattr(p,'location',p.location-Vector((0,0,lo))) for p in P]; bpy.context.view_layer.update(); print('NOTE',tris(b),[tris(p) for p in P]); finish(id,[b,*P],size=2048,shelf=512,q=74,parts=True,view=(-1.1,-1.4,.55),ao_dist=.2,ao=.65,cs=8)
if __name__=='__main__': run({'parkworks-bumper-car':onecar,'parkworks-bumper-cars':cars,'parkworks-drop-tower':tower,'parkworks-pirate-ship':ship,'parkworks-little-railway':rail,'parkworks-little-engine':engine})
