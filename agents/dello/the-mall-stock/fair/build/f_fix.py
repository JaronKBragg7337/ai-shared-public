# the six things a first-time visitor found least real: olive tree, hand cart, sofa, desk lamp (claw machine: f_claw.py, coupe: f_coupe.py)
from f_atlas import *
from f_garden import Mesh_
HS='C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/mall_home/src/'
def tri(x): x=x%2; return x if x<1 else 2-x
def olive(id):
    r=random.Random(31); m=Mesh_(); [M_(k).put((.2,.2,.2)) for k in('bark','stone','soil','twig','fruit')]; px=lambda x,y:(x/2048,1-y/2048)
    AX=lambda z:Vector((-.040*math.sin((z-.4)/.62*math.pi*1.05)+.012*math.sin(z*9),.022*math.sin((z-.4)*7.5),z))
    def uvf(n,p,nv):
        if n=='bark':
            c=AX(p.z); near=p.z<1.0 and (Vector((p.x,p.y,0))-Vector((c.x,c.y,0))).length<.085
            u=tri((math.atan2(p.y-c.y,p.x-c.x)/math.tau+.5)*2) if near else tri((p.x*.8+p.y*.6)*9+p.z*1.5); return px(8+688*(.04+.92*u),1352+688*tri(p.z*1.9+.2))
        if n=='stone': return px(712+1008*tri((math.atan2(p.y,p.x)/math.tau+.5)*2),1350+500*min(1,max(0,1-p.z/.46)))
        if n=='soil': return px(1888+130*p.x/.26,1504+130*p.y/.26)
        return px(1888,1750) if n=='twig' else px(1888,1850)
    # the same pot
    R,H,rb=.26,.46,.26*.72; m.add(O('stone',lambda k:k.lathe([(0,0),(rb*.92,0),(rb,H*.04),(R*.86,H*.25),(R,H*.55),(R,H*.97),(R*.97,H),(R*.91,H),(R*.89,H*.87)],seg=30),smooth=40),uvf)
    P=[(R*.9*q,a) for q in(0,.35,.7,1) for a in(0,)]; m.add(O('soil',lambda k:k.lathe([(R*.90,H*.875),(R*.62,H*.90+.004),(R*.30,H*.92+.006),(.05,H*.93+.012),(0,H*.93+.014)],seg=18)),uvf)
    # a thick twisted trunk: one skin, three ropes of wood winding round each other, that runs straight on into the leading branch
    z0,z1=H*.88,1.10; n,seg=26,24; V_=[];F=[]
    from mathutils import noise
    for j in range(n+1):
        t=j/n; z=z0+(z1-z0)*t; c=AX(z); R0=.047*(1-t)**.8+.022+.034*math.exp(-t*8.5)+.010*math.exp(-((t-.78)/.10)**2)
        for i in range(seg):
            a=i/seg*math.tau; w=1+.21*math.cos(3*a-6.2*t+.4)*(1-.45*t)+.08*math.cos(5*a+8*t+1)+.05*math.cos(2*a-13*t)+.10*noise.noise(Vector((math.cos(a)*1.7,math.sin(a)*1.7,t*7))); q=R0*w; V_.append((c.x+q*math.cos(a),c.y+q*math.sin(a),z))
    for j in range(n):
        for i in range(seg): F.append((j*seg+i,j*seg+(i+1)%seg,(j+1)*seg+(i+1)%seg,(j+1)*seg+i))
    me=bpy.data.meshes.new('trunk'); me.from_pydata(V_,[],F); me.uv_layers.new(name='uv'); me.materials.append(bpy.data.materials['bark']); [setattr(p,'use_smooth',True) for p in me.polygons]; o=bpy.data.objects.new('trunk',me); bpy.context.scene.collection.objects.link(o); m.add(o,uvf)
    # branches grow out of the wood, starting well inside it so there is no step
    clouds=[]; B=[]
    def limb(a,zs,L,up,r0,sway=0):
        s=AX(zs)-Vector((0,0,.05)); d=Vector((math.cos(a),math.sin(a),0)); q=Vector((-d.y,d.x,0)); pts=[s,s+d*.05+Vector((0,0,.085)),s+d*(.05+L*.42)+q*sway*.6+Vector((0,0,.085+up*.42)),s+d*(.05+L*.78)+q*sway+Vector((0,0,.085+up*.80)),s+d*(.05+L)+q*sway*.8+Vector((0,0,.085+up))]
        m.add(tube('bark',pts,[r0*1.25,r0,r0*.66,r0*.38,r0*.16],7,3),uvf); return pts
    top=AX(1.10); lead=[top-Vector((0,0,.06)),top+Vector((.012,-.006,.05)),top+Vector((.045,.01,.24)),top+Vector((.02,.03,.44)),top+Vector((.03,.02,.60))]; m.add(tube('bark',lead,[.024,.0225,.015,.008,.003],9,3),uvf); clouds+=[(lead[4]+Vector((0,0,.01)),.150),(lead[3]+Vector((-.08,.02,-.02)),.13),(lead[3]+Vector((.08,-.03,-.03)),.13),(lead[2]+Vector((.02,-.09,.05)),.12)]
    for i,(a,zs,L,up,r0,sw) in enumerate(((.35,.98,.27,.27,.021,.05),(2.35,.94,.29,.20,.022,-.05),(4.15,1.00,.27,.25,.020,.04),(5.35,1.06,.25,.36,.017,-.04),(1.45,1.08,.22,.42,.016,.03),(3.25,1.09,.24,.44,.016,.05))):
        P=limb(a,zs,L*.86,up,r0,sw); clouds.append((P[4]+Vector((0,0,.015)),.150)); clouds.append((P[3]+Vector((0,0,.055)),.115))
        for k,(f,da) in enumerate(((2,.9),(3,-1.0))):
            s=P[f]; d=Vector((math.cos(a+da),math.sin(a+da),r.uniform(.2,.7))).normalized(); e=s+d*r.uniform(.10,.15); m.add(tube('bark',[s-d*.01,s.lerp(e,.55)+Vector((0,0,.015)),e],[.0065,.0048,.0022],5,2),uvf); clouds.append((e+d*.02,.120))
    C0=Vector((0,0,1.40)); nr=lambda p:tuple(((Vector(p)-C0)*Vector((1,1,.8))+Vector((0,0,.22))).normalized()); cnt=0
    def spray(at,d,nn,L,v):
        nonlocal cnt; cnt+=1; d=Vector(d).normalized(); sd=d.cross(Vector(nn)).normalized(); up=sd.cross(d); W=L*.40
        for side,vv in((1,v),(-1,v+2)):
            for a,b in((0,.5),(.5,1)):
                for s0,s1 in((-1,1),):
                    Q=[]
                    for s_,t in((s0,a),(s1,a),(s1,b),(s0,b)): Q.append((Vector(at)+d*L*t+sd*s_*W/2-up*(.20*L*t*t)+up*side*.0011,(512*vv+256+side*s_*250,1340-1334*t)))
                    nn_=[tuple((Vector(nr(q[0]))*.75+up*side*.25).normalized()) for q in Q]; i=len(m.V); q=Q if ((Q[1][0]-Q[0][0]).cross(Q[2][0]-Q[0][0])).dot(up*side)>0 else Q[::-1]; nn_=nn_ if q is Q else nn_[::-1]; m.V+=[tuple(x[0]) for x in q]; m.F.append((i,i+1,i+2,i+3)); m.U+=[px(*x[1]) for x in q]; m.N+=nn_
    for li,(c,R_) in enumerate(clouds):
        k=int(235*R_)
        for i in range(k):
            f=math.acos(1-1.72*(i+.5)/k); t=i*2.39996+li; q=Vector((math.sin(f)*math.cos(t),math.sin(f)*math.sin(t),math.cos(f))); ou=(c-C0); ou=ou.normalized() if ou.length>.05 else Vector((0,0,1)); d=(q*.9+ou*.45+Vector((r.gauss(0,.22),r.gauss(0,.22),r.gauss(.10,.2)))).normalized(); L=r.uniform(.135,.200); spray(c+q*R_*r.uniform(.05,.80)-d*L*.34,d,q+Vector((r.gauss(0,.5),r.gauss(0,.5),.35)),L,i%2)
    for i in range(9): c,R_=clouds[(i*5)%len(clouds)]; m.add(ball('fruit',c+Vector((r.uniform(-.8,.8)*R_,r.uniform(-.8,.8)*R_,-.5*R_)),(.0062,.0062,.0085),6,5),uvf)
    # exactly the size it had: only what is above the pot is fitted
    X=np.array(m.V); up_=X[:,2]>.52; tx,ty,tz=.856,.823,1.868; c=(X[up_].max(0)+X[up_].min(0))/2; s=(X[up_].max(0)-X[up_].min(0)); fx,fy=tx/s[0],ty/s[1]; fz=(tz-.52)/(X[:,2].max()-.52); w=np.clip((X[:,2]-.52)/.5,0,1)[:,None]; w=w*w*(3-2*w); Y=X.copy(); Y[:,0:1]=X[:,0:1]*(1-w)+((X[:,0:1]-c[0])*fx)*w; Y[:,1:2]=X[:,1:2]*(1-w)+((X[:,1:2]-c[1])*fy)*w; Y[:,2]=np.where(up_,.52+(X[:,2]-.52)*fz,X[:,2]); m.V=[tuple(map(float,v)) for v in Y]; print('NOTE olive sprays',cnt,'fit',round(fx,3),round(fy,3),round(fz,3))
    emit(id,m.build(id),'olive',shelf=1024,view=(-.9,-1.5,.45),q=74,cut=.40)
def cart(id):
    """a platform truck that has done some work: steel rim, worn ply, rubber corners, casters in forks, bent handle"""
    BL=paint('bl',(.055,.125,.215),.42,.9,(.36,.35,.33),.006,.13,9,dirt=.40,undermetal=1); ST=metal('st',(.60,.60,.59),.34,.4,14,dark=.35); GV=metal('gv',(.55,.57,.57),.42,.4,18,dark=.35); RU=paint('ru',(.026,.026,.028),.82,.6,(.12,.115,.105),.004,.2,16,dirt=.5); s=M_('gum'); n=s.noise(26,6,rough=.7); s.put(s.mix(s.ramp(n,.42,.72,0,.75),(.075,.078,.082),(.20,.185,.16)),.75,0)
    # worn birch ply: grain, gray traffic down the middle, dark wheel marks, scratches, a coffee-coloured stain
    s=M_('ply'); g=s.pic(RT+'oak.webp',.62); x=s.n('SeparateXYZ',{0:s.pos()}).outputs; base=s.mix(1,s.mix(.35,g,(.62,.47,.31)),(1.02,.88,.70),'MULTIPLY'); tr=s.math('MULTIPLY',s.ramp(s.math('ABSOLUTE',x[0]),.30,.10),s.ramp(s.noise(3.2,6,s.pos((1,.45,1)),.7),.34,.66)); c=s.mix(s.math('MULTIPLY',tr,.72),base,(.22,.195,.165)); sc=s.ramp(s.noise(34,4,s.pos((1,.045,1)),.6),.655,.69); sc2=s.ramp(s.noise(26,4,s.pos((.05,1,1)),.6),.675,.70); c=s.mix(s.math('MULTIPLY',sc,.7),c,(.66,.54,.39)); c=s.mix(s.math('MULTIPLY',sc2,.55),c,(.10,.085,.07))
    ed=s.math('MAXIMUM',s.ramp(s.math('ABSOLUTE',x[0]),.285,.325),s.ramp(s.math('ABSOLUTE',x[1]),.585,.625)); c=s.mix(s.math('MULTIPLY',ed,.55),c,(.09,.075,.06)); st=s.n('VectorMath',{0:s.pos(),1:(.13,-.31,.24)},operation='DISTANCE').outputs['Value']; rg=s.math('MULTIPLY',s.ramp(st,.040,.046),s.ramp(st,.058,.050)); c=s.mix(s.math('MULTIPLY',rg,.55),c,(.10,.055,.03)); s.put(c,s.ramp(tr,0,1,.50,.78),0,bump=s.noise(60,4,s.pos((1,.06,1))),h=.0008)
    M_('dk').put((.02,.02,.022),.7,0); cloth('grip',(.030,.031,.034),scale=34,h=1.0); s=M_('lab'); s.put((.70,.52,.06),.5,0); o=[]; Zt=.268
    # rim: folded steel, a little proud of the board
    def ring(w,d,r_,c=5): return [(sx*(w-r_)+r_*math.cos(a),sy*(d-r_)+r_*math.sin(a)) for sx,sy,a0 in((1,1,0),(-1,1,.5),(-1,-1,1),(1,-1,1.5)) for a in[(a0+q/c/2)*math.pi for q in range(c+1)]]
    def rim(k):
        S_=[(.342,.642,.034,.228),(.344,.644,.036,.226),(.344,.644,.036,.2675),(.341,.641,.033,.2710),(.326,.626,.020,.2710),(.3235,.6235,.018,.2685),(.3235,.6235,.018,.258)]; R=[[(x,y,z) for x,y in ring(w,d,r_)] for w,d,r_,z in S_]; n=len(R[0])
        for a,b in zip(R,R[1:]):
            for i in range(n): k.poly([a[i],a[(i+1)%n],b[(i+1)%n],b[i]],away=(0,0,(a[i][2]+b[i][2])/2) if a is not R[4] and a is not R[5] else (a[i][0]*2,a[i][1]*2,a[i][2]),smooth=True)
    o.append(O(BL,rim,smooth=35)); o.append(O('ply',lambda k:k.box(0,0,.244,.650,1.250,.022,.0015),smooth=0)); o.append(O(BL,lambda k:([k.box(0,y,.208,.64,.055,.036,.004) for y in(-.50,-.17,.17,.50)],[k.box(sx*.30,0,.214,.05,1.24,.030,.004) for sx in(1,-1)]),smooth=0))
    # carriage bolts, their washers
    B=[(sx*.285,y) for sx in(1,-1) for y in(-.575,-.20,.20,.575)]+[(0,-.575),(0,.575)]; o.append(O(ST,lambda k:[(k.lathe([(.0125,.2655),(.0125,.2668),(.0085,.2670),(.0078,.2690),(.0045,.2702),(0,.2706)],x,y,0,12)) for x,y in B]))
    # rubber corner bumpers, bolted on
    for sx in(1,-1):
        for sy in(1,-1):
            def bump(k):
                P=[]; r_=.040
                for w,d,z,e in((.336,.636,.214,0),(.3485,.6485,.218,0),(.350,.650,.226,0),(.350,.650,.262,0),(.3485,.6485,.270,0),(.340,.640,.274,0),(.328,.628,.2735,0),(.326,.626,.268,0)):
                    q=[(w,d-.115),(w,d-r_)]+[(w-r_+r_*math.cos(a),d-r_+r_*math.sin(a)) for a in[i/7*math.pi/2 for i in range(1,7)]]+[(w-r_,d),(w-.115,d)]; P.append([(sx*x,sy*y,z) for x,y in q])
                for a,b in zip(P,P[1:]):
                    for i in range(len(a)-1): k.poly([a[i],a[i+1],b[i+1],b[i]],away=(sx*.30,sy*.60,.244),smooth=True)
                for j in(0,-1): k.poly([p[j] for p in P],toward=((sx*.35,sy*.3,.24) if j==0 else (sx*.0,sy*.65,.24)))
            o.append(O(RU,bump,smooth=45)); o.append(O(ST,lambda k:[k.lathe([(.009,-.001),(.009,.0015),(.005,.003),(0,.003)],*((sx*.3498,sy*.565,.244) if ax=='x' else (sx*.265,sy*.6498,.244)),10,ax) for ax in()]))
    # four casters: plate, swivel, fork, tyre
    for i,(sx,sy) in enumerate(((1,-1),(-1,-1),(1,1),(-1,1))):
        M=T_(sx*.245,sy*.50,0)@(Rz((24,-37)[i]) if sy<0 else Rz(0)); R=.078; tr=.030 if sy<0 else .0
        q=[O(GV,lambda k:(k.box(0,0,.200,.105,.115,.007,.002),[k.lathe([(.008,.193),(.008,.200),(0,.200)],a*.038,b*.042,0,6) for a in(1,-1) for b in(1,-1)]),smooth=0)]
        if sy<0: q.append(O(GV,lambda k:k.lathe([(0,.200),(.040,.200),(.043,.194),(.043,.185),(.036,.181),(.036,.177),(0,.177)],seg=20)))
        q.append(O(GV,lambda k:([k.prism([(-.036,.179),(.036,.179),(.030+tr,.10),(.016+tr,R-.018),(-.016+tr,R-.018),(-.030+tr*.4,.12)],s_*.0265-.002,s_*.0265+.002,.0008) for s_ in(1,-1)],k.box(0,0,.174,.070,.057,.006,.001)),smooth=0)); move(q[-1],Rz(90)); q[-1].data.transform(Matrix.Identity(4))
        yo=tr; w=[O(RU,lambda k:k.lathe([(.056,-.017),(.070,-.0175),(.0765,-.013),(.078,-.006),(.078,.006),(.0765,.013),(.070,.0175),(.056,.017)],0,0,0,28,'x')),O('gum',lambda k:k.lathe([(.056,-.0168),(.052,-.012),(.020,-.009),(.020,.009),(.052,.012),(.056,.0168)],0,0,0,20,'x')),O(ST,lambda k:(k.lathe([(0,-.036),(.0095,-.036),(.0095,-.029),(.017,-.029),(.017,-.022),(.015,-.010),(.015,.010),(.017,.022),(.017,.029),(.0095,.029),(.0095,.036),(0,.036)],0,0,0,12,'x')))]; [move(p,T_(0,yo,R)) for p in w]; q+=w
        if sy>0: q.append(O(paint('red',(.42,.03,.02),.45,.6,(.35,.34,.33),.003,.12,20,dirt=.4) if i==2 else 'red',lambda k:(k.box(.0,-.088,.118,.040,.045,.007,.002),k.box(0,-.062,.120,.052,.012,.045,.002)),smooth=0))
        [move(p,M) for p in q]; o+=q
    # handle: one bent tube, sockets bolted to the rim, a lower rail, worn rubber grip
    y=.632; top=1.0655-.0165; lean=lambda z:(y-.008,)[0]; Hn=[(-.268,y-.006,.200),(-.268,y-.006,.34),(-.268,y-.004,.70),(-.268,y,top-.075),(-.262,y,top-.030),(-.240,y,top-.007),(-.200,y,top),(0,y,top),(.200,y,top),(.240,y,top-.007),(.262,y,top-.030),(.268,y,top-.075),(.268,y-.004,.70),(.268,y-.006,.34),(.268,y-.006,.200)]
    o.append(tube(BL,Hn,.0155,12,2)); o.append(tube(BL,[(-.262,y-.004,.66),(0,y-.004,.66),(.262,y-.004,.66)],.0115,10,1)); o.append(tube('grip',[(-.185,y,top),(-.09,y,top+.0004),(0,y,top),(.09,y,top+.0004),(.185,y,top)],[.0163,.0165,.0160,.0165,.0163],14,2)); o.append(O('dk',lambda k:[k.lathe([(.0155,-.004),(.0185,-.004),(.0185,.004),(.0155,.004)],s_*.187,y,top,16,'x') for s_ in(1,-1)]))
    for s_ in(1,-1): o.append(O(BL,lambda k:k.lathe([(.0155,.312),(.0205,.310),(.0215,.300),(.0215,.205),(.0155,.203)],s_*.268,y-.006,0,16))); o.append(O(ST,lambda k:([k.lathe([(0,-.034),(.0065,-.034),(.0075,-.030),(.0075,-.0225)],s_*.268,y-.006,z,6,'y') for z in(.288,)],k.lathe([(0,.026),(.007,.025),(.008,.0215)],s_*.268-0,y-.006,.288,8,'y'))))
    o.append(O('lab',lambda k:k.box(0,-.6452,.236,.13,.0015,.024,0),smooth=0)); o.append(O('dk',lambda k:[k.box(-.052+.0125*i,-.6462,.2405+(.004 if i%3 else 0),.0075,.001,.015-(.004 if i%3 else 0),0) for i in range(9)],smooth=0))
    print('NOTE cart',sum(tris(q) for q in o)); finish(id,o,size=1024,shelf=768,q=74,tris_max=8000,view=(-1.25,-1.2,.75),ao_dist=.12,ao=.6,cs=8,boost={'ply':1.35})
def lamp(id):
    """Poly Haven's arm lamp, standing on a round weighted foot we added"""
    A=load(HS+'render/assets/models/desk_lamp_arm_01/desk_lamp_arm_01_2k.gltf'); flatten(A); P=np.vstack([np.array([<email> for v in o.data.vertices]) for o in A]); lo,hi=P.min(0),P.max(0); print('NOTE lamp',[list(np.round(v,3)) for v in(lo,hi)],[m.name for o in A for m in o.data.materials])
    M=T_(-(lo[0]+hi[0])/2,-(lo[1]+hi[1])/2,-lo[2]); [move(o,M) for o in A]; P=P-np.array([(lo[0]+hi[0])/2,(lo[1]+hi[1])/2,lo[2]]); f=P[P[:,2]<.02]; c=(f.min(0)+f.max(0))/2; print('NOTE foot',c)
    s=M_('or'); n=s.noise(16,7,rough=.7); f_=s.noise(90,5,rough=.7); e=s.math('MULTIPLY',s.edge(.0035),s.ramp(f_,.42,.60)); ch=s.ramp(s.noise(34,6,rough=.75),.70,.73); wr=s.math('MAXIMUM',e,ch); s.put(s.mix(wr,s.mix(1,(.62,.085,.012),s.ramp(n,.3,.7,.86,1.10),'MULTIPLY'),(.10,.085,.075)),s.math('ADD',s.ramp(n,.3,.7,.24,.40),s.math('MULTIPLY',wr,.3)),s.math('MULTIPLY',wr,.6)); M_('felt').put((.035,.036,.036),.95,0); metal('sc',(.60,.60,.58),.3,.3,40,dark=.3)
    x,y=float(c[0]),float(c[1]); o=[O('or',lambda k:k.lathe([(.0885,.003),(.0915,.006),(.0925,.011),(.0900,.0165),(.082,.0205),(.058,.0245),(.034,.0275),(.0225,.0300),(.0190,.0335),(.0178,.0400),(.0172,.0480),(.0150,.0500),(.0118,.0500),(.0112,.0470),(.0112,.030),(0,.030)],x,y,0,48),smooth=50),O('felt',lambda k:k.lathe([(.0870,0),(.0885,.0032),(0,.0032)],x,y,0,40)) ,O('sc',lambda k:(k.lathe([(0,-.0290),(.0052,-.0290),(.0062,-.0275),(.0062,-.0225),(.0035,-.0215),(.0035,-.0165)],x,y,.0425,14,'y')))]
    finish(id,A+o,size=2048,shelf=640,tris_max=7000,normal=True,view=(-.8,-1.5,.55),ao=.5,ao_dist=.10,q=74,centre=False)
def sofa(id):
    """Poly Haven's sofa_03: the pictures keep their own colours, the cloth gets back the weave that is lost at one metre"""
    A=load(HS+'games/corner-cafe/models/sofa_03/'+[f for f in os.listdir(HS+'games/corner-cafe/models/sofa_03') if f.endswith('.gltf')][0]); flatten(A); o=A[0] if len(A)==1 else join(A,'sofa'); print('NOTE sofa',tris(o),[m.name for m in o.data.materials],[u.name for u in o.data.uv_layers]); me=o.data; uv=me.uv_layers[0].data; src=me.materials[0]
    img={n.image.name:n.image for n in src.node_tree.nodes if n.type=='TEX_IMAGE'}; d=next(v for k,v in img.items() if 'diff' in k); W,H=d.size; px_=np.array(d.pixels[:],dtype=np.float32).reshape(H,W,4)[...,:3]; g=px_.mean(2)
    # which faces are woven cloth: their picture is busy (many light and dark threads), the leather and wood are calm
    from collections import defaultdict
    busy=np.zeros(len(me.polygons)); 
    for p in me.polygons:
        q=np.array([uv[l].uv for l in p.loop_indices]); c=q.mean(0); x0,x1=int((c[0]%1)*W)-7,int((c[0]%1)*W)+7; y0,y1=int((c[1]%1)*H)-7,int((c[1]%1)*H)+7; t=g[max(0,y0):y1,max(0,x0):x1]; busy[p.index]=t.std()/max(.02,t.mean()) if t.size else 0
    nb=defaultdict(list); [nb[k].append(p.index) for p in me.polygons for k in p.edge_keys]; b=busy.copy()
    for _ in range(3): b=np.array([np.mean([b[j] for k in p.edge_keys for j in nb[k]]) for p in me.polygons])
    wov=b>.20; print('NOTE woven share',round(float(wov.mean()),2),np.round(np.percentile(b,(5,25,50,75,95)),3))
    def variant(nm,fn):
        m=src.copy(); m.name=nm; nt=m.node_tree; bs=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); s=N_wrap(m); fn(s,nt,bs); return m
    class N_wrap:
        def __init__(s,m): s.m=m; s.nt=m.node_tree
        def node(s,t,ins={},**k):
            n=s.nt.nodes.new('ShaderNode'+t); [setattr(n,a,v) for a,v in k.items()]
            for i,v in ins.items(): (s.nt.links.new(v,n.inputs[i]) if hasattr(v,'links') else setattr(n.inputs[i],'default_value',v))
            return n
    def times(s,nt,bs,fac,rough=None):
        col=bs.inputs['Base Color'].links[0].from_socket; x=s.node('Mix',data_type='RGBA',blend_type='MULTIPLY',clamp_result=False); x.inputs[0].default_value=1; nt.links.new(col,x.inputs[6]); nt.links.new(s.node('CombineColor',{0:fac,1:fac,2:fac}).outputs[0],x.inputs[7]); nt.links.new(x.outputs[2],bs.inputs['Base Color'])
    def box(s,f,k): tc=s.node('TexCoord'); im=bpy.data.images.load(KT+f,check_existing=True); t=s.node('TexImage',{0:s.node('Mapping',{0:tc.outputs['Object'],3:(k,k,k)}).outputs[0]},projection='BOX',projection_blend=.2); t.image=im; q=np.array(im.pixels[:],dtype=np.float32).reshape(-1,4)[::97,:3].mean(1); return s.node('RGBToBW',{0:t.outputs[0]}).outputs[0],float(np.percentile(q,4)),float(np.percentile(q,96))
    def weave(s,nt,bs):
        b,lo,hi=box(s,'rough_linen.webp',2.1); times(s,nt,bs,s.node('MapRange',{0:b,1:lo,2:hi,3:.48,4:1.62}).outputs[0]); bs.inputs['Roughness'].default_value=.9
    def hide(s,nt,bs):
        b,lo,hi=box(s,'brown_leather.webp',1.9); times(s,nt,bs,s.node('MapRange',{0:b,1:lo,2:hi,3:.62,4:1.42}).outputs[0])
    a_,b_=variant('sofa_hide',hide),variant('sofa_cloth',weave); me.materials.clear(); me.materials.append(a_); me.materials.append(b_)
    for p in me.polygons: p.material_index=int(wov[p.index])
    finish(id,[o],size=2048,shelf=2048,ns=512,tris_max=9000,normal=True,view=(-.7,-1.5,.7),ao=.5,q=46,oq=40,cs=8,boost={'cloth':1.45})
if __name__=='__main__': run({'olive-tree':olive,'road-hand-cart':cart,'desk-lamp':lamp,'long-sofa':sofa})
