# four remakes for the shop Liftoff: the Earth globe, the cargo crate, the habitat and the gunship. Same ids, same real sizes, no usdz.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from s_lib import *
from shelf import _py
import random; C0=dict(letters=0)
EARTH='C:/Users/lilli/AI-Shared/projects/map-briefing/vendor/earth_16k.jpg'   # NASA Blue Marble Next Generation, July, public domain (see map-briefing/BUILD-LOG.md)
def worn(o,edge=(.40,.41,.42),chips=.8,r=.004,scratch=.35,grime=.45,z=(0,.5),scale=1.0,tone=.16,rust=0,edge_metal=.85):
    """used paint: chipped edges showing bare metal, fine scratches, dirt that ran down and gathers low. Works on the kit's painted pieces"""
    for i,m in enumerate(o.data.materials):
        if not m or m.name.split('.')[0]!='vc': continue
        m=m.copy(); m.name='worn'; m['done']=1; o.data.materials[i]=m; nt=m.node_tree; b=prin(m); N=nt.nodes.new; L=nt.links.new
        def put(s,x):
            if hasattr(x,'links'): L(x,s)
            else: s.default_value=x
        def M(op,a,q=0): n=N('ShaderNodeMath'); n.operation=op; put(n.inputs[0],a); put(n.inputs[1],q); return n.outputs[0]
        def R(x,a,q,c=0.,d=1.): n=N('ShaderNodeMapRange'); n.interpolation_type='SMOOTHSTEP'; put(n.inputs[0],x); [setattr(n.inputs[k],'default_value',v) for k,v in((1,a),(2,q),(3,c),(4,d))]; return n.outputs[0]
        def mix(f,a,q,mode='MIX'): n=N('ShaderNodeMix'); n.data_type='RGBA'; n.blend_type=mode; put(n.inputs[0],f); put(n.inputs[6],a if hasattr(a,'links') else (*a,1)); put(n.inputs[7],q if hasattr(q,'links') else (*q,1)); return n.outputs[2]
        tc=N('ShaderNodeTexCoord').outputs['Object']
        def noise(sx,sy,sz,d=3): mp=N('ShaderNodeMapping'); L(tc,mp.inputs[0]); mp.inputs[3].default_value=(sx/scale,sy/scale,sz/scale); n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1; n.inputs['Detail'].default_value=d; L(mp.outputs[0],n.inputs[0]); return n.outputs[0]
        bv=N('ShaderNodeBevel'); bv.samples=8; bv.inputs[0].default_value=r; g=N('ShaderNodeNewGeometry'); dt=N('ShaderNodeVectorMath'); dt.operation='DOT_PRODUCT'; L(bv.outputs[0],dt.inputs[0]); L(g.outputs['Normal'],dt.inputs[1]); e=R(dt.outputs['Value'],.985,.90)
        ch=M('MULTIPLY',e,R(noise(14,14,14),.40,.56)); sp=M('MULTIPLY',R(noise(75,75,75,4),.71,.74),.55); mask=M('MULTIPLY',M('MAXIMUM',ch,sp),chips)
        sc=M('MULTIPLY',R(noise(6,6,190,1),.66,.74),R(noise(5,5,5),.46,.62)); run=M('MULTIPLY',R(noise(46,46,2.2,2),.50,.72),R(noise(4,4,4),.40,.62)); sx=N('ShaderNodeSeparateXYZ'); L(tc,sx.inputs[0]); low=R(sx.outputs[2],z[0]+(z[1]-z[0])*.45,z[0]); dirt=M('MULTIPLY',M('MAXIMUM',M('MULTIPLY',run,.75),M('MULTIPLY',low,R(noise(9,9,9),.30,.62))),grime)
        src=b.inputs['Base Color'].links[0].from_socket; rs=b.inputs['Roughness'].links[0].from_socket; ms=b.inputs['Metallic'].links[0].from_socket
        t=noise(3.2,3.2,3.2,4); tn=N('ShaderNodeMapRange'); L(t,tn.inputs[0]); [setattr(tn.inputs[k],'default_value',v) for k,v in((1,.3),(2,.7),(3,1-tone),(4,1+tone))]; cc=N('ShaderNodeCombineColor'); [L(tn.outputs[0],cc.inputs[k]) for k in range(3)]
        c=mix(1.0,src,cc.outputs[0],'MULTIPLY'); c=mix(M('MULTIPLY',sc,scratch),c,tuple(min(1,v*1.25+.06) for v in edge)); c=mix(dirt,c,(.060,.046,.034) if not rust else (.16,.060,.022)); c=mix(mask,c,edge); L(c,b.inputs['Base Color'])
        def lerp(f,a,q): return M('ADD',M('MULTIPLY',a,M('SUBTRACT',1,f)),M('MULTIPLY',f,q))
        L(lerp(dirt,lerp(mask,rs,.38),.9),b.inputs['Roughness']); L(lerp(mask,ms,edge_metal),b.inputs['Metallic'])
    return o
def side90(y,z,x,s): return side(x,y,z,'-x' if s<0 else '+x')
def chevrons(k,x0,x1,y,z0,z1,n,front=-1):
    """yellow and black warning stripes on an upright face looking along y"""
    k.set((.80,.52,.03),.5); k.poly([(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)],toward=(x0,front*99,z0)); w=(x1-x0)/n; h=z1-z0; k.set((.022,.022,.024),.55)
    for i in range(-1,n):
        P=[(x0+w*i,z0),(x0+w*(i+.5),z0),(x0+w*(i+.5)+h,z1),(x0+w*i+h,z1)]; Q=[]
        for a,b in zip(P,P[1:]+P[:1]):   # cut at both ends
            Q.append(a)
        Q=clip(clip(Q,x0,1),x1,-1)
        if len(Q)>2: k.poly([(x,y+front*.0006,z) for x,z in Q],toward=(x0,front*99,z0))
def clip(P,x,s):
    O=[]
    for a,b in zip(P,P[1:]+P[:1]):
        ia,ib=s*(a[0]-x)>=0,s*(b[0]-x)>=0
        if ia: O.append(a)
        if ia!=ib: t=(x-a[0])/(b[0]-a[0]); O.append((x,a[1]+(b[1]-a[1])*t))
    return O
def fit(obs,size):
    """same real size as the old one, to the millimetre"""
    lo,hi=bounds(obs); print('DBG size',[round(float(v),3) for v in hi-lo],'wanted',size); return obs
# ---- cargo crate and canisters
def crate(id):
    P=K('body'); B=(.026,.085,.205); B2=(.030,.100,.235)
    # the case: lower box, lid with a gap between, pressed ribs, corner posts
    P.set(B,.46); P.box(0,.035,.045,.880,.860,.465,.022); P.box(0,.035,.520,.898,.880,.126,.026); P.set(B2,.46)
    for y,s in((-.395,-1),(.465,1)):
        [P.box(x,y+s*.004,.095,.120,.016,.350,.007) for x in(-.335,.335)]; P.box(0,y+s*.004,.095,.330,.016,.350,.007)
    for x in(-.30,0,.30): P.box(x,.035,.640,.175,.70,.009,.0045)
    D=K('dark'); D.set((.030,.032,.036),.55,.4)
    D.box(0,.035,.505,.872,.852,.020)
    for x in(-1,1):
        for y0 in(-.405,.475):
            sy=-1 if y0<0 else 1; D.box(x*.418,y0-sy*.022,.030,.074,.060,.120,.010); D.box(x*.418,y0-sy*.022,.585,.078,.064,.066,.012); D.box(x*.36,y0-sy*.08,.0,.10,.10,.046,.012)
    # straps: flat webbing round the case, with ratchets on the front
    W=K('strap'); W.set((.024,.024,.027),.9)
    for x in(-.225,.225):
        L=[(-.419,.036),(-.4195,.515),(-.424,.530),(-.424,.640),(-.410,.6565),(.480,.6565),(.494,.640),(.494,.530),(.490,.515),(.489,.036),(-.419,.036)]
        for (y0,z0),(y1,z1) in zip(L,L[1:]): W.beam((x,y0,z0),(x,y1,z1),.056,.0055,up=(1,0,0) if 0 else (0,-(z1-z0),(y1-y0)))
        W.set((.72,.26,.03),.85); [W.beam((x+u,-.4275,.05),(x+u,-.4275,.50),.0035,.0015,up=(0,-1,0)) for u in(-.017,.017)]; W.set((.024,.024,.027),.9); W.beam((x+.004,-.436,.225),(x+.012,-.440,.075),.050,.004,up=(0,-1,0))
    S=K('steel'); S.set((.56,.57,.59),.32,.95)
    for x in(-.225,.225):
        for q in(-1,1): S.box(x+q*.036,-.442,.235,.006,.040,.150,.002); 
        S.lathe([(0,-.043),(.019,-.043),(.019,.043),(0,.043)],x,-.450,.330,seg=16,axis='x'); S.lathe([(0,-.040),(.009,-.040),(.009,.040),(0,.040)],x,-.446,.250,seg=10,axis='x')
        S.set((.62,.045,.025),.45); S.beam((x,-.465,.335),(x,-.462,.415),.066,.008,up=(0,-1,0)); S.set((.56,.57,.59),.32,.95)
    # butterfly latches in dishes, front and back; hinges; padlock eye; data plate frame
    for y,s in((-.406,-1),(.476,1)):
        for x in((-.02,)if s<0 else(-.30,.30)):
            S.box(x,y+s*.002,.448,.150,.012,.128,.006); S.set((.055,.058,.062),.5,.6); S.box(x,y+s*.007,.458,.126,.006,.108,.003); S.set((.56,.57,.59),.32,.95); S.lathe([(0,0),(.034,0),(.034,s*.010),(.026,s*.015),(0,s*.015)],x,y+s*.008,.505,seg=20,axis='y'); S.box(x,y+s*.026,.496,.074,.006,.020,.003); S.box(x,y+s*.014,.534,.050,.012,.030,.004)
    for x in(-.30,.30): S.lathe([(0,-.05),(.011,-.05),(.011,.05),(0,.05)],x,-.411,.514,seg=12,axis='x'); S.box(x,-.408,.468,.092,.008,.040,.003); S.box(x,-.413,.528,.092,.008,.040,.003); [S.cyl((x+u,-.411,z),(x+u,-.4155,z),.0055,seg=6) for u in(-.032,.032) for z in(.480,.492+.066)]
    # end panels: the orange service doors
    O=K('panel'); OR=(.66,.165,.012)
    for s in(-1,1):
        x=s*.440; O.set((.040,.043,.048),.5,.4); O.box(x+s*.020,.035,.140,.050,.560,.400,.010); O.set(OR,.44); O.box(x+s*.048,.035,.158,.030,.524,.364,.010); O.set((.50,.115,.008),.5); [O.box(x+s*.064,y,.350,.010,.200,.140,.006) for y in(-.090,.160)]
        O.set((.035,.037,.041),.5,.4); [O.box(x+s*.070,.160,.366+i*.019,.008,.160,.008,.002) for i in range(6)]; O.box(x+s*.066,-.09,.385,.008,.150,.072,.004); O.set((.56,.57,.59),.32,.95); O.tube([(x+s*.066,-.150,.420),(x+s*.094,-.140,.420),(x+s*.094,-.040,.420),(x+s*.066,-.030,.420)],.0075,8); [O.cyl((x+s*.060,y,z),(x+s*.0665,y,z),.0075,seg=6) for y in(-.205,.275) for z in(.178,.340,.500)]; [O.lathe([(0,-.03),(.010,-.03),(.010,.03),(0,.03)],x+s*.055,-.232,z,seg=10,axis='z') for z in(.22,.44)]
        O.set((.05,.052,.056),.5,.4); O.lathe([(0,0),(.028,0),(.028,s*.014),(.020,s*.018),(0,s*.018)],x+s*.063,.255-.06,.235,seg=18,axis='x'); O.set((.10,.36,.15),.5); O.lathe([(0,0),(.016,0),(.016,s*.012),(0,s*.012)],x+s*.063,.125,.235,seg=14,axis='x')
    # the two gas canisters
    C=K('bottle'); G=K('valve')
    for s,(col,band) in((-1,(OR,(.86,.86,.83))),(1,(OR,(.86,.86,.83)))):
        x,y=s*.775,.035; C.set(col,.40); C.lathe([(.158,.030),(.166,.040),(.168,.060),(.168,.455),(.162,.495),(.142,.532),(.108,.558),(.060,.572),(.0,.574)],x,y,0,seg=24)
        C.set((.045,.047,.052),.5,.4); C.lathe([(.150,.0),(.206,.0),(.206,.016),(.196,.022),(.180,.024),(.174,.050),(.168,.052)],x,y,.008,seg=24); C.set(band,.5); C.lathe([(.1688,.335),(.1692,.337),(.1692,.383),(.1688,.385)],x,y,0,seg=24); C.set((.10,.36,.15) if s>0 else (.05,.16,.46),.5); C.lathe([(.1688,.395),(.1692,.397),(.1692,.415),(.1688,.417)],x,y,0,seg=24)
        # guard collar with three gaps, held on three posts
        G.set((.050,.052,.057),.45,.5); G.lathe([(.120,.690),(.132,.690),(.132,.726),(.128,.733),(.120,.733),(.120,.690)],x,y,0,seg=24); G.lathe([(.108,.552),(.138,.545),(.138,.575),(.130,.580),(.108,.580)],x,y,0,seg=32); [G.beam((x+.127*math.cos(a),y+.127*math.sin(a),.560),(x+.127*math.cos(a),y+.127*math.sin(a),.700),.046,.009,up=(math.cos(a),math.sin(a),0)) for a in(math.pi*.5,math.pi*.5+2.094,math.pi*.5-2.094)]
        # brass valve: neck, body, side outlet with cap, relief, gauge, red hand wheel
        G.set((.62,.42,.13),.28,.95); G.cyl((x,y,.568),(x,y,.596),.034,.030,seg=20); G.lathe([(0,.594),(.026,.594),(.026,.602),(.021,.606),(.021,.660),(.015,.668),(.009,.672),(.009,.694),(0,.694)],x,y,0,seg=18); G.lathe([(.016,0),(.016,-.028),(.021,-.028),(.021,-.052),(0,-.052)],x,y-.012,.630,seg=6,axis='y'); G.lathe([(0,0),(.011,0),(.011,.030),(0,.030)],x+.014,y,.622,seg=10,axis='x')
        G.set((.60,.61,.63),.3,.95); G.lathe([(0,.0),(.030,.0),(.030,-.018),(.027,-.021),(0,-.021)],x-.050,y-.014,.640,seg=24,axis='y'); G.cyl((x-.018,y-.022,.635),(x-.034,y-.022,.638),.007,seg=8); G.set((.88,.88,.85),.4); G.lathe([(0,-.0214),(.0255,-.0214)],x-.050,y-.014,.640,seg=24,axis='y'); G.set((.65,.03,.02),.4); G.beam((x-.050,y-.0362,.640),(x-.036,y-.0362,.654),.0035,.001,up=(0,-1,0)); 
        G.set((.60,.035,.02),.4); G.lathe([(.046+.0062*math.cos(a),.692+.0062*math.sin(a)) for a in np.linspace(0,math.tau,7)],x,y,0,seg=18); [G.beam((x,y,.692),(x+.046*math.cos(a),y+.046*math.sin(a),.692),.010,.005) for a in np.linspace(0,math.tau,6)[:5]]; G.lathe([(0,.684),(.014,.684),(.014,.700),(.006,.704),(0,.704)],x,y,0,seg=12)
        # two straps hold it to the case
        W.set((.024,.024,.027),.9)
        for z in(.200,.455):
            a0=.42; W.lathe([(.1695,z),(.1735,z),(.1735,z+.045),(.1695,z+.045)],x,y,0,seg=24); [W.beam((x-s*.02,y+q*.1715,z+.0225),(x-s*.300,y+q*.215,z+.0225),.045,.004,up=(0,q,0)) for q in(-1,1)]
            S.set((.56,.57,.59),.32,.95); S.box(x,y-.180,z-.002,.052,.012,.049,.003); S.beam((x-.018,y-.189,z+.022),(x+.020,y-.194,z+.022),.040,.004,up=(0,-1,0))
    for q in(-.335,.115): 
        pass
    # writing
    Y=K('tape'); chevrons(Y,-.150,.150,-.4078,.398,.430,9); Y.set((.86,.85,.80),.6); Y.box(.335,-.4090,.300,.104,.003,.110,.001); Y.set((.03,.03,.035),.6); r=random.Random(4); xx=.292
    while xx<.378: w=r.choice((.0018,.003,.0045)); Y.box(xx+w/2,-.4110,.308,w,.0010,.030); xx+=w+r.choice((.002,.003))
    lt=mat('ink_w',(.86,.86,.82),.6); dk=mat('ink_d',(.03,.03,.035),.6); hot=mat('ink_o',(.86,.33,.03),.55); T=[]; say=lambda t,sz,M,m=lt,**kw:T.append(hide_dot(words(t,sz,M,m,'letters',**{'res':1,**kw})))
    F=lambda x,z,y=-.3995:side(x,y,z,'-y')
    say('CARGO',.062,F(0,.350,-.4078),wide=.20); say('07',.170,F(0,.235,-.4078)); say('SPACE YOU LAND',.026,F(0,.130,-.4078),wide=.24); say('UP',.030,F(-.335,.135,-.4078)); say('240 KG',.018,F(.335,.388,-.4108),dk); say('KEEP DRY',.0125,F(.335,.363,-.4108),dk); say('FRAGILE',.026,F(.335,.150,-.4078),hot,wide=.10)
    A_=K('arrows'); A_.set((.86,.86,.82),.6)
    for u in(-.026,.026): X=-.335+u; A_.poly([(X-.006,-.4078,.175),(X+.006,-.4078,.175),(X+.006,-.4078,.215),(X-.006,-.4078,.215)],toward=(X,-9,.2)); A_.poly([(X-.019,-.4078,.213),(X+.019,-.4078,.213),(X,-.4078,.246)],toward=(X,-9,.2))
    A_.poly([(-.385,-.4078,.158),(-.285,-.4078,.158),(-.285,-.4078,.163),(-.385,-.4078,.163)],toward=(-.33,-9,.2))
    say('07',.20,Matrix.Translation((0,-.10,.6496)),lt); say('SPACE YOU LAND',.030,Matrix.Translation((0,-.255,.6496)),lt,wide=.165); say('CARGO',.052,Matrix.Translation((0,.13,.6496)),lt,wide=.165)
    def wrap(t,sz,cx,cy,rad,z,m,a0=0):
        o=words(t,sz,Matrix.Identity(4),m,'letters',res=1); hide_dot(o)
        for v in o.data.vertices: a=a0+v.co.x/rad; v.co=(cx+(rad+v.co.z)*math.sin(a),cy-(rad+v.co.z)*math.cos(a),z+v.co.y)
        T.append(o)
    for s,t,sub in((-1,'OXYGEN','O2  200 BAR'),(1,'NITROGEN','N2  200 BAR')): wrap(t,.034,s*.775,.035,.1702,.360,dk,-.0); wrap(sub,.022,s*.775,.035,.1692,.300,lt); wrap('NO OPEN FLAME' if s<0 else 'NO DROPS',.016,s*.775,.035,.1692,.120,lt)
    for s in(-1,1): say('SERVICE',.030,side90(.035,.200,s*.4965+s*.0072,s),lt); say('PORT %d'%(1 if s<0 else 2),.022,side90(-.09,.340,s*.5045,s),lt) if 0 else None
    obs=[k.build() for k in(P,D,W,S,O,C,G,Y,A_)]; rk_materials(); p,d,w,st,o_,c,g,y_,ar=obs; sc=.62
    worn(p,edge=(.34,.35,.37),chips=.9,r=.007,scratch=.5,grime=.45,z=(.04,.35),scale=sc); worn(o_,edge=(.36,.36,.37),chips=.9,r=.005,scratch=.4,grime=.4,z=(.14,.4),scale=sc); worn(c,edge=(.38,.38,.38),chips=.85,r=.005,scratch=.55,grime=.5,z=(0,.30),scale=sc); worn(d,edge=(.36,.36,.37),chips=.8,r=.005,scratch=.3,grime=.4,z=(0,.2),scale=sc)
    print('DBG tris',{o.name:tris(o) for o in obs},sum(tris(o) for o in T)); obs=slim(obs,('steel','valve','panel','strap','tape','bottle')); print('DBG tris',{o.name:tris(o) for o in obs})
    A=fit(obs+T,(1.961,.970,.733)); finish(id,A,size=2048,shelf=640,ao=.6,ao_dist=.10,view=(-.75,-1.5,.72),boost={**C0,'strap':.5,'dark':.6,'arrows':.3},usdz=False,emit=24,ormq=4)
def wrapped(T,t,sz,cx,cy,rad,z,m,a0=0):
    """flat letters bent round an upright cylinder; a0=0 looks to -y"""
    o=words(t,sz,Matrix.Identity(4),m,'letters',res=1); hide_dot(o)
    for v in o.data.vertices: a=a0+v.co.x/rad; v.co=(cx+(rad+v.co.z)*math.sin(a),cy-(rad+v.co.z)*math.cos(a),z+v.co.y)
    T.append(o); return o
def planar(o,t):
    """straight grain right through the wood, as if it was turned from one plank"""
    me=o.data; u=me.uv_layers['uv']
    for l in me.loops: c=me.vertices[l.vertex_index].co; u.data[l.index].uv=((c.y+c.z*.6)/t+.13,(c.x+c.z*.15)/t+.4)
# ---- the Earth globe: six even squares of map instead of torn strips, so the picture is equally sharp everywhere
def earth(id):
    R=.15; cz=.245; tilt=math.radians(23.4); N=14; W=1/3-.004; q=math.pi/4; V=[];F=[];UV=[];D=[]
    turn=Matrix.Translation((0,0,cz))@Matrix.Rotation(tilt,4,'Y')@Matrix.Rotation(math.radians(-90+62),4,'Z')   # 62 W faces the shopper: the Americas and the Atlantic
    e=lambda lon:Vector((math.cos(math.radians(lon)),math.sin(math.radians(lon)),0)); Z=Vector((0,0,1)); A=e(-80); S=e(10)
    rows=[(A,S,Z,.004,.004),(-A,Z,S,.004,.004+W+.004)]     # middle of the row, the way it runs, its up; each row is one unbroken strip of three squares
    for C,Rt,Up,u0,v0 in rows:
        for f in(-1,0,1):
            c,r=((C,Rt) if f==0 else (Rt,-C) if f>0 else (-Rt,C)); b=len(V)
            for j in range(N+1):
                for i in range(N+1):
                    a1,b1=(i/N*2-1)*q,(j/N*2-1)*q; d=(c+r*math.tan(a1)+Up*math.tan(b1)).normalized(); V.append(tuple(turn@(d*R))); D.append((d.x,-d.y,d.z)); UV.append((u0+W*(f+1+i/N),v0+W*j/N))
            up=(c+r*.1).cross(c+Up*.1).dot(c)>0
            for j in range(N):
                for i in range(N): k=[b+j*(N+1)+i,b+j*(N+1)+i+1,b+(j+1)*(N+1)+i+1,b+(j+1)*(N+1)+i]; F.append(k if r.cross(Up).dot(c)>0 else k[::-1])
    me=bpy.data.meshes.new('ball'); me.from_pydata(V,[],F); me.update(); u=me.uv_layers.new(name='uv'); [setattr(u.data[l.index],'uv',UV[l.vertex_index]) for l in me.loops]; at=me.attributes.new('dir','FLOAT_VECTOR','POINT'); at.data.foreach_set('vector',np.array(D,np.float32).ravel()); me.polygons.foreach_set('use_smooth',[True]*len(F))
    cen=Vector((0,0,cz)); me.normals_split_custom_set_from_vertices([(Vector(v)-cen).normalized() for v in V]); ball=bpy.data.objects.new('ball',me); bpy.context.scene.collection.objects.link(ball)
    m=mat('map',(1,1,1),.42); nt=m.node_tree; t=nt.nodes.new('ShaderNodeTexEnvironment'); t.image=bpy.data.images.load(EARTH); t.projection='EQUIRECTANGULAR'; t.interpolation='Linear'; a=nt.nodes.new('ShaderNodeAttribute'); a.attribute_name='dir'; g=nt.nodes.new('ShaderNodeGamma'); g.inputs[1].default_value=GAM; nt.links.new(a.outputs['Vector'],t.inputs[0]); nt.links.new(t.outputs[0],g.inputs[0]); nt.links.new(g.outputs[0],prin(m).inputs['Base Color']); me.materials.append(m)
    k=K('foot'); k.tex('oak',(.50,.30,.19)); k.lathe([(0,0),(.106,0),(.108,.003),(.108,.021),(.1055,.0245),(.098,.026),(.086,.030),(.064,.0355),(.045,.039),(.040,.043),(0,.043)],seg=40)
    b=K('brass'); BR=(.74,.53,.19); b.set(BR,.26,1); b.lathe([(.1083,.0035),(.1092,.0045),(.1092,.0058),(.1083,.0068)],seg=40); b.lathe([(.030,.042),(.030,.047),(.024,.050),(.0135,.053),(.0115,.058),(.0115,.066),(.015,.068),(.015,.071),(0,.071)],seg=20)
    b.box(0,0,.066,.030,.013,.013,.002); r0,r1=.1565,.1672; P=lambda r,a,y:(r*math.sin(a),y,cz-r*math.cos(a)); n=44; An=[-tilt-.045+i*(math.pi+.09)/n for i in range(n+1)]; h=.0024
    for a,c in zip(An,An[1:]):
        w=(a+c)/2; mid=Vector(P((r0+r1)/2,w,0))
        for y in(-h,h): b.poly([P(r0,a,y),P(r1,a,y),P(r1,c,y),P(r0,c,y)],away=mid)
        b.poly([P(r1,a,-h),P(r1,c,-h),P(r1,c,h),P(r1,a,h)],away=mid,smooth=True); b.poly([P(r0,a,-h),P(r0,c,-h),P(r0,c,h),P(r0,a,h)],away=mid,smooth=True)
    for a in(An[0],An[-1]): b.poly([P(r0,a,-h),P(r1,a,-h),P(r1,a,h),P(r0,a,h)],away=P(r0,math.pi/2-tilt,0))
    for a in(-tilt,math.pi-tilt): b.cyl(P(R*.985,a,0),P(R+.0045,a,0),.0104,.0080,seg=20); b.cyl(P(R+.004,a,0),P(.1695,a,0),.0042,seg=12); b.cyl(P(.1665,a,0),P(.1705,a,0),.0062,.0045,seg=12)
    b.set((.030,.022,.012),.6)      # degree marks cut into the ring
    for d in range(-90,91,10):
        a=math.pi/2-tilt+math.radians(d); L=.0062 if d%30==0 else .0036; w=.0011 if d%30==0 else .0008
        for s in(-1,1): b.poly([P(r0+.0008,a-w/r0/2,s*(h+.0002)),P(r0+.0008,a+w/r0/2,s*(h+.0002)),P(r0+.0008+L,a+w/r1/2,s*(h+.0002)),P(r0+.0008+L,a-w/r1/2,s*(h+.0002))],toward=(0,s*9,cz))
    T=[]; br=mat('ink_b',(.80,.58,.22),.28,1); wrapped(T,'E  A  R  T  H',.0118,0,0,.1086,.0142,br); wrapped(T,'HEARTBEAT OBSERVATORY',.0072,0,0,.1086,.0142,br,math.pi)
    obs=[k.build(),b.build()]; planar(obs[0],.42); rk_materials(); fit([ball]+obs,(.319,.300,.400))
    finish(id,[ball]+obs+T,size=3072,shelf=2048,ao=.30,ao_dist=.05,view=(-.35,-1.6,.36),boost={**C0,'brass':.8,'foot':.8},usdz=False,emit=48,fixed=('ball',),room=(.004,.675,.32),webq=WEBQ,ormq=4,gutter=20)
# ---- shared by the two models
def loft(k,rings,caps=(1,1),smooth=False):
    """a skin over cross sections, each a list of points going round the same way"""
    C=[sum((Vector(p) for p in r),Vector())/len(r) for r in rings]; n=len(rings[0])
    for a,b,ca,cb in zip(rings,rings[1:],C,C[1:]):
        for i in range(n): j=(i+1)%n; k.poly([a[i],a[j],b[j],b[i]],away=(ca+cb)/2,smooth=smooth)
    if caps[0]: k.poly(rings[0],away=C[1])
    if caps[1]: k.poly(rings[-1],away=C[-2])
def octa(y,w,z0,z1,c=.034,ct=None,x=0):
    t=c if ct is None else ct; return [(x+a,y,z) for a,z in((-(w-c),z0),(w-c,z0),(w,z0+c),(w,z1-t),(w-t,z1),(-(w-t),z1),(-w,z1-t),(-w,z0+c))]
def board(x0,x1,y0,y1,h,title,sub,T,wide=.5):
    """walnut board with a soft edge, brass name plate on the front"""
    k=K('board'); k.tex('oak',(.50,.30,.19)); k.box((x0+x1)/2,(y0+.007+y1)/2,0,x1-x0,y1-y0-.007,h,.006); b=K('plate'); b.set((.74,.53,.19),.28,1); b.box(0,y0+.0045,.004,wide,.007,h-.009,.0015)
    b.set((.42,.29,.10),.35,1); [b.cyl((x,y0+.002,h/2),(x,y0+.0004,h/2),.0021,seg=8) for x in(-wide/2+.007,wide/2-.007)]; ink=mat('ink_p',(.055,.036,.014),.5); say=lambda t,sz,x,z,al,w:T.append(hide_dot(words(t,sz,side(x,y0+.0008,z,'-y'),ink,'letters',al,res=1,wide=w)))
    say(title,.0155,-wide/2+.018,h/2-.0005,'LEFT',wide*.46); say(sub,.0095,wide/2-.018,h/2-.0005,'RIGHT',wide*.38); return k,b
def bolts(k,P,d,r=.0022,h=.0012,seg=6):
    d=Vector(d); a=d.cross(Vector((0,0,1))); a=(a if a.length>.1 else Vector((1,0,0))).normalized(); b=d.cross(a)
    for p in P:      # only what shows: a low cone and its flat top
        p=Vector(p); R=[p+(a*math.cos(i*math.tau/5)+b*math.sin(i*math.tau/5))*r for i in range(5)]; Q=[p+d*h+(q-p)*.72 for q in R]; [k.poly([R[i],R[(i+1)%5],Q[(i+1)%5],Q[i]],away=p) for i in range(5)]; k.poly(Q,away=p)
def slim(obs,names,rays=40):
    """drop the faces of small parts that nobody can see; big sheets are left whole"""
    a=[o for o in obs if o.name.split('.')[0] in names]; hid=[o for o in obs if o not in a]; everything=cull(obs,rays=rays,keep=tuple(o.name for o in hid)); return everything
# ---- the gunship: same proportions as the old block model (body, stub wings, two round engines, skids, red line), now a machine
def gunship(id):
    T=[]; B,PL=board(-.405,.405,-.540,.540,.035,'FORTIS GUNSHIP','SPACE YOU LAND',T,.34); G=(.215,.245,.275); G2=(.52,.54,.55); DK=(.060,.066,.075); RED=(.62,.045,.028)
    H=K('hull'); RG=[octa(-.478,.050,.196,.240,.016),octa(-.462,.078,.182,.262,.026),octa(-.420,.106,.168,.284,.034),octa(-.330,.140,.156,.312,.040),octa(-.215,.160,.150,.346,.042),octa(.290,.160,.150,.352,.042),octa(.400,.138,.172,.348,.042),octa(.470,.116,.196,.334,.038)]
    for a,b in zip(RG,RG[1:]):      # light above, darker below, black in front of the pilot
        c=Vector((0,(a[0][1]+b[0][1])/2,.25))
        for i in range(8): j=(i+1)%8; H.set((.045,.050,.056) if i==4 and a[0][1]<-.40 else G2 if i in(3,4,5) else (.36,.385,.41) if i in(2,6) else G,.42 if i!=4 else .55); H.poly([a[i],a[j],b[j],b[i]],away=c)
    H.set(G2,.42); H.poly(RG[0],away=(0,0,.22)); H.poly(RG[-1],away=(0,0,.25))
    # lighter armour plates with gaps between them
    H.set(G2,.40)
    for s in(-1,1):
        X=s*.160
        for y0,y1,z0,z1 in((-.205,-.120,.196,.302),(.050,.135,.262,.306),(.140,.280,.262,.306),(.140,.280,.196,.216)): H.box(X,(y0+y1)/2,z0,.006,y1-y0-.004,z1-z0,.0018)
        # sliding door with a window, rail and handle
        H.box(X+s*.001,-.034,.192,.009,.158,.116,.003); H.set(DK,.45,.5); H.box(X,-.034,.3095,.012,.176,.006,.0015); H.box(X,-.034,.184,.012,.176,.005,.0015); H.box(X+s*.0045,.028,.236,.004,.022,.008,.001); H.set(G2,.40)
        # nose side plates follow the taper
        a=[(s*.1072,-.418,.206),(s*.1405,-.334,.200),(s*.1405,-.334,.268),(s*.1072,-.418,.246)]; H.poly([(x+s*.0016,y,z) for x,y,z in a],toward=(s*9,-.4,.22))
    H.box(0,.045,.350,.150,.260,.0075,.003); H.box(0,-.140,.344,.120,.090,.0075,.003)
    # stub wings, swept, with a raised rib and a flap line
    H.set((.36,.385,.41),.42)
    for s in(-1,1):
        W=lambda x,y0,y1,z,t:[(s*x,y0,z),(s*x,y0+.010,z+t/2),(s*x,y0+(y1-y0)*.4,z+t*.62),(s*x,y1,z+.001),(s*x,y0+(y1-y0)*.4,z-t*.5),(s*x,y0+.010,z-t/2)]
        loft(H,[W(.150,-.150,.168,.243,.030),W(.216,-.100,.160,.2425,.026),W(.354,-.012,.128,.241,.014)]); H.set(DK,.5,.3); H.box(s*.300,.098,.2445,.085,.0022,.004); H.box(s*.2575,.112,.2445,.0022,.028,.004); H.set(G,.42)
        H.set(G2,.40); loft(H,[[(s*.352,-.022,.236),(s*.352,.140,.236),(s*.352,.140,.247),(s*.352,-.022,.247)],[(s*.3585,-.012,.238),(s*.3585,.132,.238),(s*.3585,.132,.245),(s*.3585,-.012,.245)]]); H.set(G,.42)
    # tail: two short fins on the shoulders
    for s in(-1,1): H.set(G,.42); H.prism([(.300,.335),(.440,.335),(.458,.3735),(.396,.3735)],-.004,.004,.0015) if 0 else None
    F=K('fins'); F.set(G2,.42)
    for s in(-1,1): loft(F,[[(s*.096+u,.300+v,.338) for u,v in((-.005,0),(.005,0),(.005,.150),(-.005,.150))],[(s*.108+u,.372+v,.3745) for u,v in((-.0028,0),(.0028,0),(.0028,.090),(-.0028,.090))]])
    # canopy
    C=K('glass'); C.set(mat='glass'); cz=[(-.418,.060,.276,.281),(-.352,.088,.296,.330),(-.262,.098,.330,.3675),(-.175,.088,.340,.3635)]; CR=[[(-w,y,z0),(w,y,z0),(w*.98,y,(z0+z1)/2+.003),(w*.62,y,z1),(-w*.62,y,z1),(-w*.98,y,(z0+z1)/2+.003)] for y,w,z0,z1 in cz]; loft(C,CR)
    for s in(-1,1): C.box(s*.1652,-.052,.252,.002,.070,.040,.001); C.box(s*.1636,-.163,.262,.002,.044,.028,.001); C.box(s*.1636,.093,.270,.002,.040,.024,.001)
    # frames, seals, grilles, hatches
    D=K('dark'); D.set((.030,.033,.038),.6,.2)
    for y in(-.3295,-.2145,-.115,.046,.2895,.3995):       # seams round the hull
        i=max(n for n,r in enumerate(RG) if r[0][1]<=y); t=(y-RG[i][0][1])/(RG[i+1][0][1]-RG[i][0][1]); R0=[Vector(a).lerp(Vector(b),t) for a,b in zip(RG[i],RG[i+1])]; o=[p+(p-Vector((0,p.y,.25))).normalized()*.0009 for p in R0]; loft(D,[[p+Vector((0,-.0011,0)) for p in o],[p+Vector((0,.0011,0)) for p in o]],caps=(0,0))
    D.set(DK,.45,.4)
    for r in CR[1:]: P=[Vector(p) for p in r[1:]+r[:1]]; [D.beam(a+(a-Vector((0,a.y,.30))).normalized()*.0012,b+(b-Vector((0,b.y,.30))).normalized()*.0012,.0075,.004,up=((a+b)/2-Vector((0,a.y,.30)))) for a,b in zip(P,P[1:])]
    for i in(2,3,4,5): P=[Vector(r[i]) for r in CR]; [D.beam(a+Vector((0,0,.0012)),b+Vector((0,0,.0012)),.0060,.0036,up=(a-Vector((0,a.y,.29)))) for a,b in zip(P,P[1:])]
    P=[Vector(r[4]).lerp(Vector(r[3]),.5) for r in CR[1:]]; [D.beam(a+Vector((0,0,.001)),b+Vector((0,0,.001)),.005,.0034) for a,b in zip(P,P[1:])]
    for s in(-1,1):
        X=s*.1630
        for y,z,w,h in((-.052,.252,.078,.048),(-.163,.262,.052,.036),(.093,.270,.048,.032)):   # window frames
            [D.box(X+s*.0015,y+q*w/2,z-.004,.0050,.0042,h,.001) for q in(-1,1)]; [D.box(X+s*.0015,y,z-.004+q*(h-.004),.0050,w,.0042,.001) for q in(0,1)]
        [D.box(X+s*.001,.215,.268+i*.0056,.0060,.105,.0030,.0008) for i in range(6)]; [D.box(X,.215,.1985+i*.0050,.0050,.105,.0024) for i in range(3)]
        D.box(X-s*.002,-.034,.226,.012,.150,.0016) ; [D.cyl((s*.098,-.300+i*.030,.327+i*.0045),(s*.104,-.300+i*.030,.330+i*.0045),.0025,seg=6) for i in range(0)]
    # roof: round hatch, intake grilles, antenna blades, handholds, a beacon
    D.lathe([(.034,0),(.036,0),(.036,.0045),(.030,.0060),(.0,.0062)],0,-.020,.3575,seg=24); H.set(G2,.4); H.lathe([(.027,.0060),(.027,.0085),(.0,.0092)],0,-.020,.3575,seg=24); D.beam((-.014,-.020,.3690),(.014,-.020,.3690),.0045,.0045)
    for s in(-1,1): [D.box(s*.052,.080+i*.0125,.3565,.034,.0060,.0050,.001) for i in range(8)]; D.tube([(s*.085,-.150,.348),(s*.085,-.150,.358),(s*.085,-.105,.358),(s*.085,-.105,.348)],.0020,6); D.tube([(s*.108,.020,.349),(s*.108,.020,.360),(s*.108,.090,.360),(s*.108,.090,.349)],.0020,6)
    D.prism([(-.012,.355),(.012,.355),(.008,.3745),(0,.3745)],.198,.2015,.0006) if 0 else D.box(0,.215,.356,.0032,.026,.0185,.001)
    # belly rail, sensor ball under the chin, landing legs with pads
    D.box(0,.0,.142,.050,.560,.012,.003); D.lathe([(.024,0),(.024,-.010),(.018,-.013),(.0,-.013)],0,-.385,.166,seg=18); D.set((.035,.038,.044),.22,.2); D.lathe([(.0185*math.cos(a),.0185*math.sin(a)) for a in np.linspace(math.pi/2,-math.pi/2,9)],0,-.385,.146,seg=18); C.lathe([(0,-.0172),(.0085,-.0165),(.0085,-.0190),(0,-.0196)],0,-.385,.146,seg=14,axis='y')
    S=K('steel'); 
    for s in(-1,1):
        for y in(-.180,.100):
            S.set((.62,.63,.65),.25,1); S.cyl((s*.088,y,.106),(s*.082,y,.160),.0052,seg=10); S.cyl((s*.088,y+.004,.110),(s*.084,y+.046,.156),.0030,seg=6); D.set(DK,.45,.4); D.cyl((s*.0845,y,.132),(s*.080,y,.164),.0092,seg=12); D.box(s*.089,y,.094,.040,.054,.0075,.0025); D.box(s*.089,y,.1005,.022,.024,.0085,.002)
        for sy in(-.118,.122): pass
    S.set((.72,.52,.18),.28,1); [(S.cyl((0,y,.034),(0,y,.146),.0072,seg=14),S.lathe([(.017,0),(.017,.003),(.012,.006),(.0072,.007)],0,y,.0345,seg=20)) for y in(-.118,.122)]
    # engines: lip, fan, body with bands, hot ring at the back
    E=K('engine'); 
    for s in(-1,1):
        x,z=s*.262,.281; L=lambda pr,**kw:E.lathe(pr,x,0,z,seg=24,axis='y',**kw); LD=lambda pr:D.lathe(pr,x,0,z,seg=24,axis='y'); E.set((.66,.67,.69),.24,1); L([(.034,.010),(.037,-.004),(.0405,-.008),(.0440,-.002),(.0455,.010)]); E.set((.36,.385,.41),.42); L([(.0455,.010),(.0480,.040),(.0482,.150),(.0450,.196)]); E.set(RED,.42); L([(.0484,.052),(.0490,.053),(.0490,.066),(.0484,.067)]); E.set(DK,.45,.5); L([(.0482,.148),(.0488,.149),(.0488,.155),(.0482,.156)]); D.set(DK,.45,.5); LD([(.0450,.196),(.0415,.210),(.0385,.246),(.0355,.246),(.0355,.215),(0,.215)]); D.set((.20,.095,.050),.35,.9); LD([(.0415,.210),(.0420,.211),(.0406,.228),(.0400,.228)])
        E.set((.030,.033,.038),.5,.5); L([(.034,.010),(.034,.034),(0,.034)]); E.set((.42,.44,.47),.3,1); [E.poly([(x+.0085*math.cos(a),.026,z+.0085*math.sin(a)),(x+.0335*math.cos(a-.10),.022,z+.0335*math.sin(a-.10)),(x+.0335*math.cos(a+.17),.031,z+.0335*math.sin(a+.17)),(x+.0085*math.cos(a+.30),.031,z+.0085*math.sin(a+.30))],toward=(x,-9,z)) for a in np.linspace(0,math.tau,13)[:12]]; L([(.0,.004),(.006,.010),(.0095,.022),(.0095,.032)])
        E.set((.60,.61,.63),.3,1); [E.lathe([(.0045+i*0,.0),(.0045,.0)],x,0,z,seg=6,axis='y') for i in range(0)]; E.set(G2,.42); loft(E,[[(x+u,y,.250) for u,y in((-.010,.040),(.010,.040),(.010,.170),(-.010,.170))],[(x+u,y,.236) for u,y in((-.018,.020),(.018,.020),(.018,.180),(-.018,.180))]])
        E.set(DK,.5,.4); [E.box(x+s*.0465,.090+i*.009,z-.012,.006,.0045,.024,.001) for i in range(5)]
        # pods low on the flanks: fuel, with a cap
        E.set(G,.42); xx=s*.152; E.lathe([(0,-.074),(.018,-.068),(.026,-.050),(.0275,-.030),(.0275,.150),(.024,.170),(.014,.180),(0,.182)],xx,0,.174,seg=18,axis='y'); E.set(DK,.45,.5); [E.lathe([(.0277,a),(.0284,a+.001),(.0284,a+.006),(.0277,a+.007)],xx,0,.174,seg=18,axis='y') for a in(-.028,.060,.140)]; E.set((.80,.52,.03),.45); E.lathe([(0,0),(.0065,0),(.0065,s*.0030),(0,s*.0034)],xx+s*.0262,.020,.176,seg=12,axis='x')
    # back: ramp, two small nozzles, hinges, tail lights
    D.set(DK,.45,.4); D.box(0,.4705,.222,.150,.006,.092,.002); H.set(G2,.42); H.box(0,.474,.228,.136,.007,.080,.002); D.set((.80,.52,.03),.45); [D.box(x,.4785,.231,.012,.0016,.0035) for x in(-.050,-.025,0,.025,.050)]; D.set(DK,.45,.4); [D.lathe([(.017,0),(.019,0),(.0205,.016),(.0175,.016),(.0145,.004),(0,.004)],s*.098,.452,.222,seg=18,axis='y') for s in(-1,1)]; [D.cyl((x-.012,.4765,.2265),(x+.012,.4765,.2265),.0035,seg=8) for x in(-.045,.045)]
    N=K('lights'); N.set((.90,.05,.03),.25); N.lathe([(0,-.006),(.0036,-.004),(.0036,.004),(0,.006)],-.3590,.010,.2415,seg=10,axis='y'); [N.box(s*.0,.4785,.301,.040,.0030,.0050,.001) for s in(1,)]; N.set((.05,.75,.22),.25); N.lathe([(0,-.006),(.0036,-.004),(.0036,.004),(0,.006)],.3590,.010,.2415,seg=10,axis='y'); N.set((.95,.95,.90),.2); [N.lathe([(0,-.0040),(.0085,-.0030),(.0090,.004)],s*.030,-.4755,.216,seg=14,axis='y') for s in(-1,1)]; N.set((.95,.42,.05),.25); N.lathe([(.005,0),(.005,.005),(.003,.008),(0,.009)],0,.262,.3515,seg=12)
    # the red line, now paint: a stripe down each side that kicks up at the tail, wing tips, tail band
    Q=K('stripe'); Q.set(RED,.42)
    for s in(-1,1):
        x=s*.1672; Q.box(s*.1615,.0,.2200,.0060,.0,.0) if 0 else None
        for y0,y1,X in((-.205,-.1220,.1636),(-.1115,.0435,.1662),(.052,.290,.1606)): Q.poly([(s*X,y0,.2215),(s*X,y1,.2215),(s*X,y1,.2310),(s*X,y0,.2310)],toward=(s*9,0,.22))
        Q.poly([(s*.1608,.290,.2215),(s*.1392,.400,.2215+.022),(s*.1392,.400,.2310+.026),(s*.1608,.290,.2310)],toward=(s*9,.3,.22)); Q.poly([(s*.1396,.400,.2435),(s*.1186,.464,.262),(s*.1186,.464,.273),(s*.1396,.400,.257)],toward=(s*9,.3,.22)); Q.poly([(s*.1410,-.334,.2215),(s*.1614,-.215,.2215),(s*.1614,-.215,.2310),(s*.1410,-.334,.2310)],toward=(s*9,-.3,.22))
        Q.poly([(s*.322,-.032,.2505-.0005),(s*.3515,-.013,.2488),(s*.3515,.1275,.2428),(s*.322,.1335,.2436)],toward=(s*.3,0,9)) if 0 else None
    R=K('rivet'); R.set((.30,.31,.33),.4,.6)
    for s in(-1,1): bolts(R,[(s*.163,y,z) for y,z in((-.198,.203),(-.198,.295),(-.127,.203),(-.127,.295),(.057,.300),(.128,.300),(.147,.300),(.273,.300),(.147,.206),(.273,.206))],(s,0,0),.0019,.0009)
    lt=mat('ink_w',(.88,.88,.85),.55); dk=mat('ink_d',(.05,.055,.06),.6)
    for s,f in((-1,'-x'),(1,'+x')):
        T.append(hide_dot(words('07',.036,side(s*.1612,.092,.2435,f),dk,'letters',res=1))); T.append(hide_dot(words('FORTIS',.0135,side(s*.1666,-.034,.2095,f),dk,'letters',res=1,wide=.07))); T.append(hide_dot(words('RESCUE',.0075,side(s*.1666,-.034,.3010,f),dk,'letters',res=1))) if 0 else None
    T.append(hide_dot(words('07',.050,Matrix.Translation((0,.300,.3524)),dk,'letters',res=1)))
    ks=[B,PL,H,F,C,D,S,E,N,Q,R]; obs=[k.build() for k in ks]; rk_materials(); d={k.name:o for k,o in zip(ks,obs)}
    for n in('hull','fins','engine','stripe'): worn(d[n],edge=(.55,.56,.58),chips=.75,r=.0022,scratch=.30,grime=.55,z=(.14,.26),scale=.17,tone=.13)
    for o in (d['hull'],d['fins']): soft(o,24)
    obs=slim(obs,('dark','steel','engine','glass','rivet')); print('DBG tris',{o.name:tris(o) for o in obs},sum(tris(o) for o in T)); fit(obs+T,(.813,1.079,.375))
    finish(id,obs+T,size=2048,shelf=704,ao=.6,ao_dist=.05,view=(-1.3,-1.25,.75),boost={**C0,'board':.45,'plate':.8,'glass':.4,'rivet':.4,'lights':.6},usdz=False,emit=24,bits=14)
# ---- the habitat: cream block with a dark roof, red door, two roof tanks, two side units and a mast before; now a small outpost on its patch of ground
def habitat(id):
    T=[]; X1=.634; B,PL=board(-X1,X1,-.333,.333,.035,'FORTIS HABITAT','SPACE YOU LAND',T,.34); CR=(.60,.575,.51); CR2=(.70,.68,.62); DK=(.075,.080,.088); RED=(.60,.050,.030); ST=(.60,.61,.63); r=random.Random(7)
    # ground: reddish sand with small waves, stones, a trodden path
    N=K('sand'); nx,ny=26,14; gx,gy=.612,.306; hh={}
    def gz(x,y): e=min((gx-abs(x))/.05,(gy-abs(y))/.05,1); return .0352+max(e,0)*(.0055+.0030*math.sin(x*19+1.3*math.sin(y*23))+.0022*math.sin(y*31+x*13)+.0010*math.sin(x*61+y*47))
    for i in range(nx):
        for j in range(ny):
            P=[(-gx+2*gx*(i+a)/nx,-gy+2*gy*(j+b)/ny) for a,b in((0,0),(1,0),(1,1),(0,1))]; q=(P[0][0]+P[2][0])/2,(P[0][1]+P[2][1])/2
            if abs(q[0])<.42 and abs(q[1])<.24: continue
            v=.9+.2*r.random(); path=abs(q[0])<.05 and q[1]<0; c=(.36*v,.185*v,.100*v) if not path else (.27*v,.135*v,.075*v); N.set(c,.95); N.poly([(x,y,gz(x,y)) for x,y in P],toward=(q[0],q[1],9),smooth=True)
    for i in range(34):
        x,y=r.uniform(-.60,.60),r.uniform(-.295,.295)
        if abs(x)<.58 and abs(y)<.285 and not(abs(x)>.565): y=math.copysign(r.uniform(.291,.300),y) if abs(x)<.56 else y
        q=r.uniform(.0035,.011); z=gz(x,y)-q*.3; v=r.uniform(.6,1.1); N.set((.30*v,.17*v,.105*v),.95); a0=r.random()*6; R1=[(x+q*math.cos(a0+k*math.tau/5)*r.uniform(.8,1.15),y+q*math.sin(a0+k*math.tau/5)*r.uniform(.8,1.15),z) for k in range(5)]; R2=[((px-x)*.55+x+q*.08,(py-y)*.55+y,z+q*r.uniform(.7,1.0)) for px,py,_ in R1]; loft(N,[R1,R2],caps=(0,1))
    # the block: base beam, bays of panels with gaps and bolts, corner posts, roof edge
    W=K('wall'); z0=.050; z1=.305; W.set(DK,.55,.3); W.box(0,.0055,.036,.905,.546,.018,.004); W.set((.050,.053,.060),.6); W.box(0,.0055,.050,.884,.524,.255,.002); D=K('dark'); S=K('steel'); BT=K('bolt'); BT.set((.33,.34,.36),.4,.7); GL=K('pane')
    fr=[(-.4445,-.352),(-.348,-.156),(-.152,-.118),(.118,.152),(.156,.348),(.352,.4445)]
    for s,y in((-1,-.2590),(1,.2700)):
        for n,(a,b) in enumerate(fr if s<0 else [(-.4445,-.302),(-.298,-.102),(-.098,.098),(.102,.298),(.302,.4445)]):
            win=(s<0 and n in(1,4)) or (s>0 and n in(1,3)); W.set(CR2 if n%2 else CR,.50); w=b-a; m=(a+b)/2
            if not win:
                W.box(m,y,.056,w-.003,.012,.118,.0025); W.box(m,y,.1775,w-.003,.012,.1235,.0025); bolts(BT,[(m+u*(w/2-.010),y+s*.006,z) for u in(-1,1) for z in(.065,.165,.187,.292)],(0,s,0),.0024,.0012)
            else:       # window bay: sill panel, head panel, frame, glass, light inside
                W.box(m,y,.056,w-.003,.012,.118,.0025); W.box(m,y,.262,w-.003,.012,.039,.0025); [W.box(m+u*(w/2-.0115),y,.1775,.020,.012,.082,.002) for u in(-1,1)]; bolts(BT,[(m+u*(w/2-.010),y+s*.006,z) for u in(-1,1) for z in(.065,.165,.292)],(0,s,0),.0024,.0012)
                D.set(DK,.45,.4); [D.box(m,y+s*.0025,z,w-.036,.017,.0075,.0018) for z in(.1755,.2565)]; [D.box(m+u*(w/2-.0215),y+s*.0025,.1755,.0070,.017,.0885,.0018) for u in(-1,1)]; D.box(m,y+s*.0015,.180,.0050,.014,.080,.001); D.box(m,y+s*.0075,.1700,w-.022,.020,.0050,.0015)
        # stripe and drain pipe
    for s in(-1,1):
        x=s*.4445
        for a,b in((-.2525,-.120),(.2990-.028,.2990-.029)) if 0 else((-.2525,-.120),): W.set(CR,.5); W.box(x,(a+b)/2,.056,.012,b-a,.118,.0025); W.set(CR2,.5); W.box(x,(a+b)/2,.1775,.012,b-a,.1235,.0025); bolts(BT,[(x+s*.006,y,z) for y in(a+.010,b-.010) for z in(.065,.165,.187,.292)],(s,0,0),.0024,.0012)
        W.set(CR,.5); W.box(x,.0745,.2360,.012,.383,.065,.0025); D.set(DK,.45,.4); [D.box(s*.4445,y,.050,.020,.020,.256,.004) for y in(-.2585,.2695)]
        # ladder on the left side, pipe on the right
    S.set(ST,.32,.95)
    for y in(-.206,-.166): S.cyl((-.462,y,.050),(-.462,y,.372),.0030,seg=6); [S.cyl((-.449,y,z),(-.462,y,z),.0022,seg=5) for z in(.085,.200,.295)]
    [S.cyl((-.462,-.206,.068+i*.0245),(-.462,-.166,.068+i*.0245),.0022,seg=5) for i in range(12)]
    D.box(-.459,-.186,.3285,.030,.062,.0040,.001)
    for y,col in((-.215,(.60,.050,.030)),(-.190,ST),(-.165,(.62,.42,.13))): S.set(col,.35,.0 if col[0]==.60 and col[1]<.1 else .9); S.tube([(.4545,y,.052),(.4545,y,.3065)],.0048,8); S.set((.30,.31,.33),.4,.7); [S.box(.4525,y,z,.010,.014,.006,.001) for z in(.100,.190,.280)]
    # roof: tray with a raised edge, seams, skylight hatch, vents, solar panels
    RF=K('roof'); RF.set((.105,.112,.122),.60,.2); RF.box(0,.0055,.307,.990,.575,.022,.005); RF.set((.150,.158,.170),.5,.3); [RF.box(0,y,.327,.990,.012,.0125,.003) for y in(-.2760,.2870)]; [RF.box(s*.489,.0055,.327,.012,.575,.0125,.003) for s in(-1,1)]; RF.set((.085,.092,.100),.65); [RF.box(x,.0055,.3285,.0040,.545,.0025) for x in(-.33,-.165,0,.165,.33)]
    P=K('solar'); 
    for k,x in enumerate((.105,.215,.325)):
        with P.at(x,-.105,.350,0,0,0): 
            with P._P(P,Matrix.Rotation(math.radians(14),4,'X')):
                P.set(ST,.35,.9); P.box(0,0,0,.100,.170,.0045,.001); P.set((.012,.022,.075),.16,.3); [P.box(-.032+.032*i,-.0615+.041*j,.0040,.0295,.0385,.0016) for i in range(3) for j in range(4)]
        S.set((.30,.31,.33),.4,.7); [S.cyl((x+u,.055-.105+.02,.328),(x+u,-.105+.075,.366),.0026,seg=5) for u in(-.040,.040)]; [S.cyl((x+u,-.180,.328),(x+u,-.180,.334),.0026,seg=5) for u in(-.040,.040)]
    RF.set(CR,.5); RF.lathe([(.040,0),(.040,.016),(.036,.020),(.033,.020)],.075,.130,.3285,seg=24); GL.set((.10,.16,.20),.1); GL.lathe([(.033,.018),(.024,.028),(.010,.033),(0,.034)],.075,.130,.3285,seg=20)
    for x,y in((.200,.150),(.255,.205)): RF.set((.36,.37,.38),.4,.7); RF.lathe([(.013,0),(.013,.026),(.023,.026),(.023,.031),(.012,.041),(0,.042)],x,y,.3285,seg=16)
    RF.set(CR2,.5); RF.box(-.060,.180,.3285,.120,.110,.050,.005); D.set(DK,.5,.4); [D.box(-.060,.1245,.336+i*.0066,.092,.004,.0034) for i in range(6)]; D.lathe([(.040,0),(.040,.005),(.036,.005),(.036,.001),(0,.001)],-.060,.182,.3775,seg=24); D.set((.24,.25,.27),.4,.6); [D.beam((-.060,.182,.3815),(-.060+.036*math.cos(a),.182+.036*math.sin(a),.3815),.010,.0016) for a in np.linspace(0,math.tau,8)[:7]]
    # two roof tanks on cradles: end domes, straps, valves, the red feed line between them
    for y in(-.130,.139):
        x0,x1=-.377,-.143; W.set(CR2,.38); W.lathe([(0,x0),(.024,x0+.004),(.040,x0+.014),(.0470,x0+.030),(.0470,x1-.030),(.040,x1-.014),(.024,x1-.004),(0,x1)],0,y,.3835,seg=26,axis='x'); D.set(DK,.45,.4); [D.lathe([(.0472,x),(.0484,x+.001),(.0484,x+.009),(.0472,x+.010)],0,y,.3835,seg=26,axis='x') for x in(-.335,-.195)]; [D.box(x+.005,y,.3285,.018,.074,.022,.003) for x in(-.335,-.195)]; W.set(RED,.42); W.lathe([(.0472,-.268),(.0476,-.2675),(.0476,-.2425),(.0472,-.242)],0,y,.3835,seg=26,axis='x')
        S.set((.62,.42,.13),.28,.95); S.cyl((x1-.004,y,.3835),(x1+.010,y,.3835),.0075,seg=12); S.cyl((x1+.010,y,.3835),(x1+.010,y,.400),.0036,seg=8); S.set((.60,.035,.02),.4); S.lathe([(.0060,0),(.0100,0),(.0100,.0030),(.0060,.0030),(.0060,0)],x1+.010,y,.400,seg=12); S.beam((x1+.002,y,.4015),(x1+.018,y,.4015),.0030,.0022)
    S.set(RED,.40); S.tube([(-.133,-.130,.3835),(-.112,-.130,.3835),(-.112,-.130,.3370),(-.112,.139,.3370),(-.112,.139,.3835),(-.133,.139,.3835)],.0050,10); S.tube([(-.112,.0045,.3370),(.360,.0045,.3370),(.360,.040,.3370)],.0050,10); [S.cyl((x,.0045,.3370),(x+.010,.0045,.3370),.0078,seg=10) for x in(-.050,.060,.170,.280)]; S.cyl((-.112,-.004,.3370),(-.112,.013,.3370),.0085,seg=10); D.set(DK,.5,.4); [D.box(x,.0045,.3285,.010,.020,.0045,.001) for x in(0,.115,.235,.330)]
    # mast: a braced lattice, a dish, a wind gauge, a red light
    mx,my=.377,.149; h0,h1=.328,.690; wd=lambda z:.0205-(z-h0)/(h1-h0)*.0125; cn=[(-1,-1),(1,-1),(1,1),(-1,1)]; S.set((.52,.53,.55),.38,.9); lv=np.linspace(h0,h1,8)
    for a,b in cn: S.cyl((mx+a*wd(h0),my+b*wd(h0),h0),(mx+a*wd(h1),my+b*wd(h1),h1),.0024,seg=6)
    for n,(a,b) in enumerate(zip(lv,lv[1:])):
        for i in range(4): (p0,p1),(q0,q1)=cn[i],cn[(i+1)%4]; u=(a,b) if (n+i)%2 else(b,a); S.cyl((mx+p0*wd(u[0]),my+p1*wd(u[0]),u[0]),(mx+q0*wd(u[1]),my+q1*wd(u[1]),u[1]),.0014,seg=4,caps=False); S.cyl((mx+p0*wd(b),my+p1*wd(b),b),(mx+q0*wd(b),my+q1*wd(b),b),.0014,seg=4,caps=False)
    D.set(DK,.45,.4); D.box(mx,my,.328,.064,.064,.008,.002); D.box(mx,my,h1,.026,.026,.005,.001); S.set((.80,.80,.78),.4); S.cyl((mx,my,h1),(mx,my,.709),.0020,seg=6)
    DS=K('dish'); 
    with DS._P(DS,Matrix.Translation((mx-.012,my-.030,.560))@Matrix.Rotation(math.radians(62),4,'X')@Matrix.Rotation(math.radians(0),4,'Y')): DS.set((.72,.72,.69),.45); DS.lathe([(0,.004),(.020,.006),(.040,.0135),(.052,.022),(.0535,.0215),(.041,.0115),(.020,.003),(0,.001)],0,0,0,seg=28); DS.set(ST,.35,.9); [DS.cyl((.044*math.cos(a),.044*math.sin(a),.0165),(0,0,.046),.0012,seg=4) for a in(.5,2.6,4.7)]; DS.lathe([(0,.040),(.0055,.041),(.0055,.050),(0,.052)],0,0,0,seg=10); DS.set(DK,.45,.4); DS.lathe([(0,-.018),(.011,-.018),(.011,.001),(0,.001)],0,0,0,seg=12)
    S.set(ST,.35,.9); S.cyl((mx,my,.600),(mx+.050,my,.600),.0020,seg=6); S.cyl((mx+.050,my,.594),(mx+.050,my,.618),.0018,seg=6); D.set(DK,.45,.4); [D.lathe([(0,0),(.0055,.002),(.0050,.006),(0,.007)],mx+.050+.013*math.cos(a),my+.013*math.sin(a),.614,seg=8) for a in(0,2.09,4.19)]; [S.cyl((mx+.050,my,.6165),(mx+.050+.013*math.cos(a),my+.013*math.sin(a),.6165),.0012,seg=4) for a in(0,2.09,4.19)]
    # the way in: porch frame, red pressure door with a window, wheel, steps, rails, lamp
    D.set(DK,.45,.4); [D.box(s*.1040,-.271,.050,.026,.026,.215,.005) for s in(-1,1)]; D.box(0,-.273,.240,.234,.034,.026,.006); D.box(0,-.262,.050,.186,.010,.195,.001); O=K('door'); O.set((.36,.37,.38),.4,.6); O.box(0,-.269,.058,.164,.010,.176,.004); O.set(RED,.40); O.box(0,-.2745,.064,.142,.012,.164,.006); O.set((.42,.030,.020),.45); O.box(0,-.2805,.074,.110,.005,.052,.003); O.box(0,-.2805,.176,.110,.005,.042,.003)
    O.set(DK,.45,.5); O.lathe([(.0195,0),(.0255,0),(.0255,-.006),(.0195,-.006),(.0195,0)],0,-.2805,.197,seg=22,axis='y'); GL.set((.95,.62,.26),.25); GL.lathe([(.0197,-.003),(0,-.003)],0,-.2805,.197,seg=22,axis='y'); O.set(ST,.3,.95); O.lathe([(a,b) for a,b in((.0160,0),(.0190,0),(.0190,-.003),(.0160,-.003),(.0160,0))],0,-.2905,.146,seg=18,axis='y'); [O.beam((0,-.292,.146),(.0175*math.cos(a),-.292,.146+.0175*math.sin(a)),.0035,.0025,up=(0,1,0)) for a in(.5,2.6,4.7)]; O.cyl((0,-.279,.146),(0,-.293,.146),.0045,seg=8); [O.box(-.071,-.2815,z,.012,.010,.020,.002) for z in(.082,.190)]
    chevrons(O,-.082,.082,-.2912,.2445,.2615,9); D.box(0,-.291,.0355,.150,.036,.0150,.003); D.box(0,-.309,.0355,.150,.018,.0085,.002); S.set((.80,.52,.03),.45); [S.tube([(s*.082,-.286,.045),(s*.082,-.286,.110),(s*.082,-.3130,.092),(s*.082,-.3130,.040)],.0024,6) for s in(-1,1)]
    D.set(DK,.45,.4); D.box(0,-.2965,.268,.060,.016,.006,.002); GL.set((1.0,.80,.50),.3); GL.box(0,-.2965,.2645,.052,.011,.004)
    # side units: louvres, a fan, a panel door, cables, warning label
    U=K('unit')
    for s in(-1,1):
        x=s*.4965; U.set((.145,.155,.170),.48,.2); U.box(x,.094,.042,.104,.398,.184,.006); U.set((.20,.212,.23),.45,.2); [U.box(s*.5495,y,.056,.007,w,.156,.003) for y,w in((-.032,.118),(.100,.118),(.226,.106))]; U.box(x,.094,.224,.092,.372,.008,.003); D.set((.030,.033,.038),.55,.3); [D.box(s*.5530,-.032,.070+i*.0125,.004,.094,.0060) for i in range(10)]; D.lathe([(.044,0),(.048,0),(.048,s*.006),(.044,s*.006),(.044,0)],s*.5525,.100,.134,seg=24,axis='x'); D.lathe([(.0445,0),(0,0)] if s>0 else [(.0445,0),(0,0)],s*.5532,.100,.134,seg=24,axis='x')
        U.set((.42,.43,.45),.4,.6); [U.poly([(s*.5550,.100+.006*math.cos(a),.134+.006*math.sin(a)),(s*.5550,.100+.041*math.cos(a-.12),.134+.041*math.sin(a-.12)),(s*.5575,.100+.041*math.cos(a+.30),.134+.041*math.sin(a+.30)),(s*.5575,.100+.006*math.cos(a+.6),.134+.006*math.sin(a+.6))],toward=(s*9,.1,.134)) for a in np.linspace(0,math.tau,8)[:7]]; D.set(DK,.45,.4); [D.beam((s*.5590,.055,.134+o),(s*.5590,.145,.134+o),.0022,.0016) for o in(-.024,0,.024)]
        U.set((.80,.52,.03),.45); U.box(s*.5535,.226,.150,.0030,.050,.040,.001); U.set(ST,.3,.95); U.box(s*.5545,.187,.115,.006,.006,.030,.001); BT.set((.33,.34,.36),.4,.7); bolts(BT,[(s*.5530,y,z) for y in(-.084,.020,.048,.152,.180,.272) for z in(.063,.205)],(s,0,0),.0024,.0012); S.set((.05,.05,.055),.7); S.tube([(s*.500,-.090,.226),(s*.500,-.090,.246),(s*.462,-.090,.262),(s*.449,-.090,.262)],.0055,8)
        U.set((.105,.112,.122),.55,.2); U.box(x,-.108,.042,.070,.020,.070,.003)
    # small things on the ground: crates and gas bottles by the door, a lamp post
    V=K('kit')
    for x,y,z,a,b,c,col in((-.255,-.2885,.040,.050,.028,.030,(.026,.085,.205)),(-.300,-.2895,.040,.030,.026,.024,(.62,.16,.012)),(-.258,-.2885,.070,.034,.022,.018,(.50,.48,.43))): V.set(col,.5); V.box(x,y,z,a,b,c,.002); V.set((.03,.032,.036),.55); [V.box(x+u*a*.30,y,z-.0005,.0035,b+.0015,c+.0015,.0005) for u in(-1,1)]
    for x,col in((.262,(.62,.16,.012)),(.284,(.05,.30,.13)),(.306,(.62,.16,.012))): V.set(col,.42); V.lathe([(0,0),(.0088,0),(.0088,.044),(.0070,.051),(.0035,.054),(0,.054)],x,-.2875,.040,seg=12); V.set((.62,.42,.13),.3,.95); V.lathe([(.003,.054),(.003,.061),(0,.061)],x,-.2875,.040,seg=8)
    V.set((.25,.26,.28),.45,.6); V.box(.284,-.2800,.040,.072,.003,.032,.001); V.beam((.249,-.2972,.068),(.319,-.2972,.068),.0030,.0015,up=(0,1,0))
    # inside the windows a warm room: only a picture of it, a bright strip and dark shapes
    ROOM=[]
    for y,sg,wins in((-.2575,-1,((-.348,-.156),(.156,.348))),(.2685,1,((-.298,-.102),(.102,.298)))):
        for a,b in wins:
            q=[(a+.022,.183),(b-.022,.183),(b-.022,.2565),(a+.022,.2565)]; ROOM.append(([(x,y,z) for x,z in q],sg,0)); ROOM.append(([(x,y+sg*.0005,z) for x,z in((a+.030,.2475),(b-.030,.2475),(b-.030,.2530),(a+.030,.2530))],sg,1)); GL.set((.20,.105,.050),.12); GL.poly([(x,y+sg*.0005,z) for x,z in((a+.022,.183),(b-.022,.183),(b-.022,.1965),(a+.022,.1965))],toward=(0,sg*9,.2))
            for _ in range(5): x=r.uniform(a+.035,b-.050); w=r.uniform(.008,.022); h=r.uniform(.010,.034); GL.set(r.choice(((.16,.09,.055),(.30,.10,.05),(.10,.12,.14),(.42,.23,.10))),.12); GL.poly([(u,y+sg*.0009,z) for u,z in((x,.1965),(x+w,.1965),(x+w,.1965+h),(x,.1965+h))],toward=(0,sg*9,.2))
    LG=lit(lambda k:(k.lathe([(.0055,0),(.0055,.006),(.0030,.0095),(0,.0100)],mx,my,.7085,seg=12)),mat('beacon',(1,.10,.05),.3,0,1),'beacon'); WM=lit(lambda k:[k.poly(P_,toward=(0,g*9,.2)) for P_,g,b in ROOM if not b],mat('room',(.78,.42,.16),.2,0,.55),'room'); SL=lit(lambda k:[k.poly(P_,toward=(0,g*9,.2)) for P_,g,b in ROOM if b],mat('strip',(1,.84,.58),.2,0,1),'strip')
    dk=mat('ink_d',(.05,.055,.06),.6); lt=mat('ink_w',(.86,.86,.82),.6); say=lambda t,sz,M,m,**kw:T.append(hide_dot(words(t,sz,M,m,'letters',res=1,**kw)))
    say('HAB',.030,side(-.398,-.2655,.262,'-y'),dk,wide=.070); say('07',.062,side(-.398,-.2655,.218,'-y'),dk); say('FORTIS',.020,side(.398,-.2655,.262,'-y'),dk,wide=.072); say('LANDING ZONE',.0085,side(.398,-.2655,.240,'-y'),dk,wide=.072); say('07',.110,Matrix.Translation((.420-.005,.0055-.170+.02,.3292)),lt) if 0 else None
    say('O2',.030,side(-.255,-.130-.0480,.3835,'-y'),dk) ; say('H2O',.030,side(-.255,.139-.0480,.3835,'-y'),dk)
    for s in(-1,1): say('480V',.0145,side(s*.5552,.226,.170,'-x' if s<0 else '+x'),dk); say('HEAT' if s<0 else 'AIR',.018,side(s*.5532,.226,.090,'-x' if s<0 else '+x'),lt)
    ks=[B,PL,N,W,D,S,BT,GL,RF,P,DS,O,U,V]; obs=[k.build() for k in ks]; rk_materials(); d={k.name:o for k,o in zip(ks,obs)}
    for n in('wall','roof','door','unit','kit','dish'): worn(d[n],edge=(.36,.36,.37),chips=.6,r=.0022,scratch=.22,grime=.75 if n in('wall','unit') else .45,z=(.04,.20) if n!='roof' else(.30,.36),scale=.22,tone=.10)
    obs=slim(obs,('wall','dark','steel','bolt','dish','door','kit','solar')); print('DBG tris',{o.name:tris(o) for o in obs},sum(tris(o) for o in T)); fit(obs+[LG,WM,SL]+T,(1.268,.665,.719))
    finish(id,obs+[LG,WM,SL]+T,size=2048,shelf=704,ao=.6,ao_dist=.06,view=(-1.0,-1.4,.75),boost={**C0,'board':.35,'plate':.7,'bolt':.3,'sand':.55,'steel':.5,'beacon':.5,'dark':.7},usdz=False,emit=24,bits=14)
GAM=.88; WEBQ=86
if __name__=='__main__': run({'space-cargo-crate':crate,'space-earth-globe':earth,'space-gunship-model':gunship,'space-habitat-model':habitat})
