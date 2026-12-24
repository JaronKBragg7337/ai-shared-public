# the park stands again, dressed for somebody who stands right in front: food, menus, real windows, signs you can read
from f_park1 import *
import f_park1, shelf, json as js, struct, random
D_=TMP+'/dr_'; R=random.Random
def box_of(q): P=np.array([tuple(<email>) for v in q.data.vertices]); return P.min(0),P.max(0)
def out(o,test):
    for q in [q for q in o if test(q.name)]: o.remove(q); bpy.data.objects.remove(q)
def pan(o,png,x0,x1,z0,z1,y,frame='w_steelDark',th=.03,b=.025,glowing=0,uv=None,rough=.5):
    """a printed panel that faces the front, with a frame behind it"""
    m='menu_'+png
    if not bpy.data.materials.get(m): image(m,D_+png+'.png',rough,glowing)
    u0,u1=uv or (0,1); o.append(O(m,lambda k:k.poly([(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)],uv=[(u0,0),(u1,0),(u1,1),(u0,1)],toward=((x0+x1)/2,y-9,(z0+z1)/2)),smooth=0))
    if frame: o.append(O(frame,lambda k:k.box((x0+x1)/2,y+th/2+.004,z0-b,x1-x0+2*b,th,z1-z0+2*b),.006,1))
def rev(mat,prof,at=(0,0,0),a0=0,a1=360,seg=24,sm=40):
    """turn a profile (r,z) from one angle to another; ends closed when it is not a full turn"""
    full=abs(a1-a0)>=359.9; n=seg if full else seg+1; V_=[];F=[]; m=len(prof)
    for i in range(n): a=math.radians(a0+(a1-a0)*i/seg); V_+=[(at[0]+math.cos(a)*r,at[1]+math.sin(a)*r,at[2]+z) for r,z in prof]
    for i in range(seg):
        j=(i+1)%n
        for k in range(m-1): F.append((i*m+k,j*m+k,j*m+k+1,i*m+k+1))
    if not full: F+=[tuple(range(m))[::-1],tuple((n-1)*m+k for k in range(m))]
    me=bpy.data.meshes.new('rev'); me.from_pydata(V_,[],F); me.uv_layers.new(name='uv'); me.materials.append(bpy.data.materials[mat]); q=bpy.data.objects.new('rev',me); bpy.context.scene.collection.objects.link(q); weld(q,1e-5); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); shadeauto(q,sm); return q
def food():
    s=M_('bun'); z=s.n('SeparateXYZ',{0:s.pos()}).outputs[2]; s.put(s.mix(s.ramp(s.noise(28,5),.3,.7),(.52,.235,.065),(.68,.36,.12)),.38,0); M_('crumb').put((.86,.72,.46),.8,0); s=M_('patty'); s.put(s.mix(s.ramp(s.noise(120,5),.35,.65),(.06,.025,.012),(.15,.065,.03)),.6,0,bump=s.noise(120,4),h=.004); s=M_('leaf_'); s.put(s.mix(s.ramp(s.noise(40,4),.3,.7),(.10,.28,.03),(.24,.46,.07)),.45,0); plain('ched',(.86,.42,.04),.35); plain('tom',(.62,.035,.018),.22); plain('sesame',(.86,.76,.52),.5); plain('ketch',(.55,.018,.012),.3); plain('must',(.84,.50,.02),.3); s=M_('fry'); s.put(s.mix(s.ramp(s.noise(50,3),.3,.7),(.80,.50,.12),(.90,.66,.24)),.55,0); plain('paper',(.90,.87,.80),.8); plain('white_',(.88,.88,.86),.4)
    s=M_('lem'); s.put(s.mix(s.ramp(s.noise(9,3),.3,.7),(.90,.50,.008),(.96,.62,.015)),.38,0,bump=s.noise(170,2),h=.0016); s=M_('juice'); z=s.n('SeparateXYZ',{0:s.pos()}).outputs[2]; s.put(s.mix(s.ramp(s.noise(5,4),.3,.7),(.92,.60,.055),(.97,.70,.12)),.22,0); plain('straw',(.62,.05,.04),.4); image('menu_slice',D_+'slice.png',.35)
def bun(o,x,y,z,s=1.0,rz=0,seed=1):
    r=R(seed); q=[rev('bun',[(0,0),(.052,0),(.060,.006),(.061,.016),(.057,.022),(0,.022)],seg=20),rev('patty',[(0,.030),(.060,.030),(.065,.037),(.062,.047),(0,.047)],seg=18),rev('tom',[(0,.050),(.050,.050),(.052,.054),(.050,.058),(0,.058)],seg=18),rev('bun',[(.056,.062),(.062,.066),(.062,.078),(.053,.096),(.034,.110),(.014,.115),(0,.1155)],seg=22)]
    n=30; V_=[(0,0,.026)]+[(math.cos(a)*.052,math.sin(a)*.052,.026) for a in[i/n*math.tau for i in range(n)]]+[(math.cos(a)*(.069+.004*math.sin(i*2.3)),math.sin(a)*(.069+.004*math.sin(i*2.3)),.026+(.006 if i%2 else -.006)) for i,a in[(i,i/n*math.tau) for i in range(n)]]; F=[(0,1+i,1+(i+1)%n) for i in range(n)]+[(1+i,1+n+i,1+n+(i+1)%n,1+(i+1)%n) for i in range(n)]; me=bpy.data.meshes.new('lt'); me.from_pydata(V_,[],F); me.uv_layers.new(name='uv'); me.materials.append(bpy.data.materials['leaf_']); l=bpy.data.objects.new('lt',me); bpy.context.scene.collection.objects.link(l); m=l.modifiers.new('s','SOLIDIFY'); m.thickness=.003; act(l); bpy.ops.object.modifier_apply(modifier='s'); q.append(l)
    q.append(move([O('ched',lambda k:k.poly([(-.052,-.052,.0485),(.052,-.052,.0485),(.052,.052,.0485),(-.052,.052,.0485)],toward=(0,0,9)),smooth=0)],Rz(38))[0] if 0 else O('ched',lambda k:k.prism([(-.0545,.0478),(.0545,.0478),(.0685,.033),(.0700,.0345),(.0555,.0502),(-.0555,.0502),(-.0700,.0345),(-.0685,.033)],-.0500,.0500),smooth=0))
    for _ in range(16): a=r.random()*math.tau; t=r.uniform(.006,.048); zz=.1155-.30*(t/.053)**2*.062-(t/.053)**5*.004; q.append(ball('sesame',(math.cos(a)*t,math.sin(a)*t,zz),(.0032,.0021,.0015),5,4,(0,0,r.random()*180)))
    move(q,T_(x,y,z)@Rz(rz)@Matrix.Scale(s,4)); o+=q
def bottle(o,mat,x,y,z): o+= [rev(mat,[(0,0),(.030,0),(.033,.005),(.033,.125),(.027,.146),(.012,.152),(.011,.160),(.0045,.196),(0,.196)],(x,y,z),seg=16)]
def tray(o,x,y,z,w=.42,d=.30,mat='w_steelDark'): o.append(O(mat,lambda k:(k.box(x,y,z,w,d,.012),k.box(x-w/2,y,z+.004,.014,d,.022),k.box(x+w/2,y,z+.004,.014,d,.022),k.box(x,y-d/2,z+.004,w,.014,.022),k.box(x,y+d/2,z+.004,w,.014,.022)),.003,1)); o.append(O('paper',lambda k:k.box(x,y,z+.012,w*.78,d*.82,.0015),0,smooth=0))
def fries(o,x,y,z,seed=1):
    r=R(seed); o.append(move([O('ketch',lambda k:k.beam((0,0,0),(0,0,.085),.075,.040),.003,1)],T_(x,y,z)@Rx(-6))[0])
    for i in range(13): a=(r.uniform(-.030,.030),r.uniform(-.012,.012)); o.append(O('fry',lambda k:k.beam((x+a[0],y+a[1],z+.05),(x+a[0]*1.5+r.uniform(-.006,.006),y+a[1]*1.7,z+r.uniform(.112,.148)),.0085,.0085),smooth=0))
def cups(o,x,y,z,n=6,mat='paper',r0=.034,r1=.046,h=.105):
    o.append(rev(mat,[(0,0),(r0,0),(r1,h),(r1+.002,h+.003),(r1-.002,h+.003),(r0,.006),(0,.006)] if n==1 else [(0,0),(r0,0),(r1,h),(r1+.003,h+.002)]+[p for i in range(1,n) for p in((r1-.002,h+.002+.012*i-.008),(r1+.003,h+.002+.012*i))]+[(r1-.004,h+.012*n),(r0,h*.3),(0,h*.3)],(x,y,z),seg=18))
def burger2(o):
    burger(o); out(o,lambda n:n.startswith(('fastener','sign backing'))); food(); [setattr(q,'name','warm') or q.data.materials.__setitem__(0,bpy.data.materials['w_lamp']) for q in o if q.name.startswith('warming cabinet glass')]
    pan(o,'burger',-1.0,1.0,2.13,2.572,-1.50,'w_copper')
    for x in(-.8,.8): o.append(O('w_steelDark',lambda k:k.box(x,-1.47,2.55,.04,.04,.10),0,smooth=0))
    z=1.49; tray(o,-.62,-1.68,z); bun(o,-.72,-1.70,z+.0135,1.2,20,1); fries(o,-.52,-1.66,z+.0135,2); tray(o,.62,-1.66,z); bun(o,.53,-1.70,z+.0135,1.2,70,3); bun(o,.70,-1.62,z+.0135,1.2,-30,4); bottle(o,'ketch',-.02,-1.62,z); bottle(o,'must',.08,-1.60,z); cups(o,1.32,-1.60,z,7); cups(o,1.44,-1.56,z,5)
    o.append(O('w_galvanized',lambda k:k.box(-.10-.14,-1.60,z,.13,.10,.085),.006,2)); o.append(O('paper',lambda k:k.box(-.24,-1.60,z+.085,.11,.05,.012),0,smooth=0))
    for i,x in enumerate((-1.24,-1.04,-.70,-.46)): o.append(rev('patty',[(0,0),(.075,0),(.080,.009),(.075,.02),(0,.02)],(x,.80+.12*(i%2),2.202),seg=14))
    o.append(O('w_galvanized',lambda k:(k.box(-.865,.612,1.50,1.20,.02,.66),),.004,1)); [o.append(O('w_steelDark',lambda k:k.cyl((x,.60,2.08),(x,.560,2.08),.032,seg=14),0,smooth=35)) for x in(-1.33,-1.10,-.87,-.64,-.41)]; o.append(O('w_steelDark',lambda k:k.box(-.865,.598,1.60,.86,.012,.34),.004,1)); o.append(tube('w_galvanized',[(-1.24,.56,1.985),(-.49,.56,1.985)],.012,8,1))
    for i in range(3): bun(o,1.14+.16*i,1.02,1.75,1.05,i*40,7+i)
    return o
def lemonp(s=1.0): return [(0,-.060*s),(.011*s,-.054*s),(.033*s,-.034*s),(.043*s,-.004*s),(.036*s,.030*s),(.013*s,.053*s),(.006*s,.063*s),(0,.064*s)]
def lemon2(o):
    lemon(o); out(o,lambda n:n.startswith(('fastener','front inset panel','drink dispenser tank','lemon crate','panel seam','dispenser')) or re.match(r'lemon(\.\d+)?$',n)); food(); r=R(5)
    pan(o,'lemonade',-1.02,1.02,.555,.963,-1.034,None); z=1.37
    # the crate, slatted, and a heap of real lemons
    x0,x1,y0,y1=.22,.88,-.42,.14; o.append(O('tb_x',lambda k:([k.box((x0+x1)/2,y,z+.02+i*.085,x1-x0,.014,.066) for i in range(3) for y in(y0,y1)],k.box((x0+x1)/2,(y0+y1)/2,z+.005,x1-x0-.02,y1-y0-.02,.012)),.002,1)); o.append(O('tb_x',lambda k:([k.box(x,(y0+y1)/2,z+.02+i*.085,.014,y1-y0-.03,.066) for i in range(3) for x in(x0+.004,x1-.004)],[k.box(x,y,z,.030,.030,.27) for x in(x0+.022,x1-.022) for y in(y0+.022,y1-.022)]),.002,1))
    def L_(x,y,zz,s=1.12): q=rev('lem',lemonp(s),seg=10); move([q],T_(x,y,zz)@Rz(r.uniform(0,360))@Rx(r.uniform(66,114))); o.append(q)
    for i in range(5):
        for j in range(4): L_(x0+.095+i*.118+r.uniform(-.012,.012),y0+.095+j*.122+r.uniform(-.012,.012),z+.225+r.uniform(-.01,.01))
    for i in range(4):
        for j in range(3): L_(x0+.155+i*.118+r.uniform(-.014,.014),y0+.155+j*.122+r.uniform(-.014,.014),z+.300+r.uniform(-.008,.008))
    for i in range(3): L_(x0+.21+i*.12,y0+.22+.05*(i%2),z+.368)
    # the dispenser: glass, lemonade up to three quarters, slices against the wall
    cx,cy=-.55,-.05; o.append(rev('juice',[(0,1.425),(.270,1.425),(.270,1.875),(0,1.875)],(cx,cy,0),seg=36)); g=rev('w_glass',[(.292,1.415),(.292,2.035)],(cx,cy,0),seg=36); g.name='glass_tank'; o.append(g); o.append(rev('w_steelDark',[(0,1.37),(.318,1.37),(.322,1.378),(.312,1.425),(0,1.425)],(cx,cy,0),seg=36)); o.append(rev('w_galvanized',[(0,2.02),(.300,2.02),(.306,2.03),(.300,2.055),(.20,2.085),(.05,2.095),(0,2.095)],(cx,cy,0),seg=36)); o.append(ball('w_steelDark',(cx,cy,2.115),.028,12,8)); o.append(O('w_brass',lambda k:(k.cyl((cx,cy-.29,1.49),(cx,cy-.40,1.49),.017,seg=12),k.cyl((cx,cy-.378,1.505),(cx,cy-.378,1.425),.015,seg=12),k.box(cx,cy-.378,1.515,.016,.016,.055),k.box(cx,cy-.378,1.565,.075,.018,.018)),.002,1,smooth=35))
    for a,zz in((-150,1.55),(-128,1.74),(-112,1.52),(-88,1.66),(-66,1.80),(-60,1.55),(-38,1.70),(-15,1.56),(-172,1.78)):
        c=math.radians(a); n=Vector((math.cos(c),math.sin(c),0)); s_=Vector((-n.y,n.x,0)); p=Vector((cx,cy,zz))+n*.2745; o.append(O('menu_slice',lambda k:k.poly([tuple(p+s_*math.cos(t)*.058+Vector((0,0,math.sin(t)*.058))) for t in[i/16*math.tau for i in range(16)]],uv=[(.5+.49*math.cos(t),.5+.49*math.sin(t)) for t in[i/16*math.tau for i in range(16)]],toward=tuple(p+n*9)),smooth=0))
    cups(o,-.12,-.48,z,8); cups(o,.0,-.44,z,6)
    for i,x in enumerate((-.98,-.84,.10)):
        y=-.72+.06*(i%2); o.append(rev('juice',[(0,.004),(.033,.004),(.040,.105),(0,.105)],(x,y,z),seg=18)); g=rev('w_glass',[(.035,0),(.0435,.140)],(x,y,z),seg=18); g.name='glass_%d'%i; o.append(g); o.append(tube('straw',[(x-.01,y,z+.02),(x+.018,y,z+.20)],.004,6,1))
        n=Vector((-.25,-1,.0)).normalized(); s_=Vector((-n.y,n.x,0)); p=Vector((x+.032,y-.02,z+.142)); o.append(O('menu_slice',lambda k:[k.poly([tuple(p+n*e+s_*math.cos(t)*.030+Vector((0,0,math.sin(t)*.030))) for t in[i/14*math.tau for i in range(14)]],uv=[(.5+.49*math.cos(t),.5+.49*math.sin(t)) for t in[i/14*math.tau for i in range(14)]],toward=tuple(p+n*9*e)) for e in(.002,-.002)],smooth=0))
    return o
def scoop(mat,c,r,seed,skirt=.24):
    q=ball(mat,(0,0,0),r,36,24); rr=R(seed); ph=[rr.random()*6 for _ in range(4)]
    for v in q.data.vertices:
        a=math.atan2(v.co.y,v.co.x); h=v.co.z/r; w=math.sin(a*5+ph[0])*.5+math.sin(a*9+ph[1])*.3+math.sin(a*14+ph[2])*.2; b=math.exp(-((h+.60)/.10)**2); n=v.co.normalized(); v.co+=n*r*(skirt*b*(1+.55*w)+.012*math.sin(a*7+h*9+ph[3]))
        if h<-.70: v.co.z=-r*.70+(v.co.z+r*.70)*.3
    q.location=c; return q
def ice2(o):
    ice(o); out(o,lambda n:n.startswith(('fastener','strawberry scoop','vanilla scoop','waffle cone','riveted','panel seam','left freezer','right freezer','compostable','cup dispenser'))); food(); r=R(3)
    for n,c in(('sc_straw',(.80,.26,.33)),('sc_van',(.86,.74,.50)),('sc_mint',(.36,.66,.47)),('sc_choc',(.12,.045,.02)),('sc_lem',(.88,.66,.16)),('sc_blue',(.22,.17,.42)),('sc_car',(.58,.27,.07)),('sc_pis',(.42,.50,.17))): s=M_(n); b=s.noise(30,6,rough=.7); s.put(s.mix(s.ramp(b,.3,.7),tuple(q*.86 for q in c),tuple(min(1,q*1.12) for q in c)),.62,0,bump=b,h=.012)
    s=M_('waf'); s.put(s.mix(s.ramp(s.noise(12,5),.3,.7),(.50,.235,.065),(.68,.37,.125)),.62,0); s=M_('waf2'); s.put(s.mix(s.ramp(s.noise(14,5),.3,.7),(.60,.31,.10),(.76,.46,.18)),.58,0)
    pan(o,'ice',-.94,.94,.50,1.152,-.675,'w_paintTeal',.03,.04)
    # the big cone in its brass stand
    X,Y,Z0=0,-.86,1.60; H=.62; RT_=.225; rad=lambda t:.012+(RT_-.012)*t; o.append(rev('waf',[(0,0)]+[(rad(t/8),H*t/8) for t in range(9)]+[(RT_-.03,H)],(X,Y,Z0),seg=36))
    for d in(1,-1):
        for i in range(11): o.append(tube('waf2',[(X+math.cos(i/11*math.tau+d*t*2.6)*(rad(t)+.002),Y+math.sin(i/11*math.tau+d*t*2.6)*(rad(t)+.002),Z0+H*t) for t in[.10+.90*j/9 for j in range(10)]],[.0035+.0035*j/9 for j in range(10)],4,1,caps=False))
    o.append(rev('waf2',[(RT_-.012,H-.02),(RT_+.012,H-.022),(RT_+.016,H+.008),(RT_,H+.022),(RT_-.02,H+.01)],(X,Y,Z0),seg=36))
    o+= [scoop('sc_straw',(X,Y,Z0+H+.150),.238,1),scoop('sc_van',(X+.02,Y+.01,Z0+H+.445),.205,2)]; o.append(ball('ketch',(X+.03,Y,Z0+H+.680),.042,14,10)); o.append(tube('w_steelDark',[(X+.03,Y,Z0+H+.715),(X+.04,Y,Z0+H+.77),(X+.075,Y,Z0+H+.81)],.0045,6))
    for i in range(8): a=i/8*math.tau+.3; l=r.uniform(.05,.13); o.append(tube('sc_straw',[(X+math.cos(a)*(RT_+.018),Y+math.sin(a)*(RT_+.018),Z0+H+.03),(X+math.cos(a)*(RT_+.024),Y+math.sin(a)*(RT_+.024),Z0+H-.02),(X+math.cos(a)*(rad(1-l/H)+.018),Y+math.sin(a)*(rad(1-l/H)+.018),Z0+H-l)],[.030,.023,.019],8,3)); o.append(ball('sc_straw',(X+math.cos(a)*(rad(1-l/H)+.018),Y+math.sin(a)*(rad(1-l/H)+.018),Z0+H-l-.004),(.021,.021,.026),8,6))
    zr=.30; rr=rad(zr/H)+.014; o.append(tube('w_brass',[(X+math.cos(a)*rr,Y+math.sin(a)*rr,Z0+zr) for a in[i/20*math.tau for i in range(20)]],.010,8,1,closed=True)); [o.append(tube('w_brass',[(X+math.cos(a)*rr,Y+math.sin(a)*rr,Z0+zr),(X+math.cos(a)*.17,Y+math.sin(a)*.17,Z0+.13),(X+math.cos(a)*.20,Y+math.sin(a)*.20,1.575)],.009,7,4)) for a in(.5,2.6,4.7)]
    # eight tubs in the freezer
    o.append(O('w_galvanized',lambda k:([k.box(-1.02+i*.51,.05,1.47,.03,1.24,.055) for i in range(5)],[k.box(0,y,1.47,2.07,.03,.055) for y in(-.57,.05,.67)]),.004,1)); o.append(O('w_steelDark',lambda k:k.box(0,.05,1.44,2.04,1.24,.02),0,smooth=0))
    for i,n in enumerate(('sc_van','sc_straw','sc_mint','sc_choc','sc_lem','sc_blue','sc_car','sc_pis')):
        q=ball(n,(0,0,0),1,22,12); r2=R(i+9); a1,a2,a3=[r2.random()*6 for _ in range(3)]; bm=bmesh.new(); bm.from_mesh(q.data); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z<-.12],context='VERTS'); bm.to_mesh(q.data); bm.free()
        for v in q.data.vertices: p=v.co; se=lambda t:math.copysign(abs(t)**.62,t); v.co=Vector((se(p.x)*.222,se(p.y)*.285,p.z*.085+.012*math.sin(p.x*7+a1)*math.cos(p.y*5+a2)))
        q.location=(-.765+(i%4)*.51,-.26+(i//4)*.62,1.475); o.append(q)
    # sugar cones stacked in a holder, paper cups
    o.append(O('w_paintRed',lambda k:k.box(-.80,-.86,1.57,.30,.20,.10),.01,2))
    for x in(-.88,-.72):
        for j in range(5): o.append(rev('waf' if j%2 else 'waf2',[(.004,0),(.030,.115),(.033,.115),(.031,.122)],(x,-.86,1.60+j*.030),seg=14))
    cups(o,.62,-.88,1.57,9,'paper',.036,.050,.07); cups(o,.76,-.84,1.57,6,'paper',.036,.050,.07); return o
def pie(o,x,y,z,s=1,miss=0,kind=0,seed=1):
    r=R(seed); a1=360-miss; q=[rev('crust',[(0,0),(.170,0),(.186,.008),(.190,.022),(.180,.033),(.165,.028),(.160,.018)],a0=0,a1=a1,seg=36 if not miss else 30),rev('cheese',[(0,.019),(.08,.020),(.163,.0185)],a0=0,a1=a1,seg=36 if not miss else 30)]
    def spot(f,n,rr=.14):
        for _ in range(n): a=math.radians(r.uniform(8,a1-8)); t=math.sqrt(r.random())*rr; q.append(f(math.cos(a)*t,math.sin(a)*t))
    if kind==0: spot(lambda a,b:ball('mozz',(a,b,.021),(.021,.019,.006),12,6),8); spot(lambda a,b:move([ball('basil',(0,0,0),(.018,.010,.003),8,5)],T_(a,b,.028)@Rz(r.random()*360)@Rx(12))[0],7,.12)
    elif kind==1: spot(lambda a,b:rev('mush',[(0,.022),(.016,.022),(.018,.025),(.015,.028),(0,.028)],(a,b,0),seg=10),15); spot(lambda a,b:move([ball('basil',(0,0,0),(.008,.004,.002),6,4)],T_(a,b,.026)@Rz(r.random()*360))[0],10)
    else: spot(lambda a,b:rev('tom',[(0,.021),(.022,.021),(.0235,.024),(.021,.026),(0,.026)],(a,b,0),seg=12),12); spot(lambda a,b:rev('olive',[(.004,.022),(.009,.022),(.010,.027),(.004,.027)],(a,b,0),seg=9),9)
    move(q,T_(x,y,z)@Rz(r.random()*360 if not miss else 250)@Matrix.Scale(s,4)); o+=q
def pizza2(o):
    out(o,lambda n:n.startswith(('fastener','chalk menu','menu chalk','sneeze guard mullion'))); food(); wood('pboard',(1.1,.85,.6),1.4,.5); s=M_('crust'); s.put((q:=s.mix(s.ramp(s.noise(22,6,rough=.7),.38,.66),(.76,.45,.17),(.36,.15,.04))),.7,0,emit=q,k=.24,bump=s.noise(40,4),h=.004); s=M_('cheese'); n=s.noise(17,5,rough=.6); s.put(s.mix(s.ramp(n,.40,.58),(.58,.075,.018),s.mix(s.ramp(s.noise(34,4),.45,.7),(.90,.58,.17),(.74,.33,.06))),.36,0,bump=n,h=.004); lk=s.b.inputs['Base Color'].links[0].from_socket; s.to(lk,s.b.inputs['Emission Color']); s.b.inputs['Emission Strength'].default_value=.28; M_('mozz').put((.92,.86,.70),.4,0,emit=(.92,.84,.64),k=.22); plain('basil',(.05,.20,.025),.4); M_('mush').put((.66,.50,.32),.6,0,emit=(.66,.48,.28),k=.18); plain('olive',(.03,.025,.03),.25)
    mv(o,lambda n:'sign decal' in n,(0,-.17,.60)); board(o,'sign decal',2.72)
    pan(o,'pizza',1.80,2.60,1.36,2.217,-.565,'tb_x',.03,.03)
    g=O('w_glass',lambda k:k.poly([(-1.65,-.74,1.68),(1.65,-.74,1.68),(1.65,-.66,2.02),(-1.65,-.66,2.02)],toward=(0,-9,1.8)),smooth=0,name='glass_guard'); out(o,lambda n:n.startswith('counter sneeze')); o.append(g)
    for x in(-1.65,0,1.65): o.append(O('w_brass',lambda k:k.beam((x,-.735,1.665),(x,-.655,2.03),.022,.022,up=(1,0,0)),.003,1))
    o.append(O('w_brass',lambda k:k.beam((-1.66,-.656,2.03),(1.66,-.656,2.03),.022,.022),.003,1))
    for i,(x,kd,ms) in enumerate(((-1.12,0,0),(-.38,1,60),(.38,2,0),(1.12,0,45))): n0=len(o); o.append(rev('pboard',[(0,0),(.225,0),(.230,.006),(.225,.018),(0,.018)],(0,0,0),seg=28)); pie(o,0,0,.0185,1.1,ms,kd,i+1); move(o[n0:],T_(x,-.42,1.79)@Rx(27)); o.append(O('w_steelDark',lambda k:k.prism([(-.10,1.668),(.10,1.668),(.10,1.70),(-.10,1.70)],-.50,-.32),0,smooth=0)); o[-1].data.transform(T_(x,0,0)); o.append(O('w_steelDark',lambda k:k.beam((x,-.33,1.69),(x,-.36,1.81),.16,.012),0,smooth=0))
    for x,c in((-.75,'must'),(.75,'ketch')): bottle(o,c,x,-.34,1.67)
    cups(o,1.50,-.36,1.67,6); 
    for q in o:
        if q.name.startswith('oven fire'): q.data.materials[0]=bpy.data.materials['w_lamp']
    # fire you can see
    M_('flame').put((1,.36,.05),.6,0,emit=(1,.36,.05),k=1); r=R(6)
    for i in range(7): x=-1.52+i*.057; h=r.uniform(.10,.22); o.append(tube('flame',[(x,.515,1.0),(x+r.uniform(-.02,.02),.512,1.0+h*.5),(x+r.uniform(-.03,.03),.515,1.0+h)],[.030,.024,.002],6,3))
    # a small vase and shakers on each table
    for x in(-1.72,1.72): o.append(rev('w_paintTeal',[(0,0),(.028,0),(.036,.03),(.022,.075),(.026,.095),(.020,.095),(.017,.07),(0,.02)],(x,-1.66,.88),seg=14)); [o.append(tube('leaf_',[(x,-1.66,.94),(x+a*.03,-1.66+b*.03,1.03),(x+a*.07,-1.66+b*.07,1.10)],.003,5,3)) or o.append(ball('mozz',(x+a*.07,-1.66+b*.07,1.108),(.020,.020,.012),8,6)) for a,b in((1,.3),(-.6,.8),(-.4,-.9))]
    return o
def ramp(o,x0,x1,yb,yt,yf,z):
    """level from yb to yt, then down to the ground at yf"""
    A=[(yb,.02),(yb,z),(yt,z),(yf+.02,.035),(yf,.02),(yf,0),(yb,0)]; o.append(O('w_concrete',lambda k:([k.poly([(x,y,q) for y,q in A],toward=(x*9+s_*99,(yb+yf)/2,0)) for x,s_ in((x0,-1),(x1,1))],[k.poly([(x0,*a),(x1,*a),(x1,*b),(x0,*b)],toward=((x0+x1)/2,(a[0]+b[0])/2-1.0,9)) for a,b in zip(A[1:5],A[2:6])]),smooth=0)); o.append(O('w_paintYellow',lambda k:k.box((x0+x1)/2,yt+.03,z-.004,x1-x0-.10,.045,.008),0,smooth=0))
def lever(o,x,y,z,d):
    o+= [O('w_galvanized',lambda k:(k.cyl((x,y,z),(x,y-.012,z),.034,seg=18),k.cyl((x,y,z),(x,y-.065,z),.012,seg=10)),0,smooth=35),tube('w_galvanized',[(x,y-.062,z),(x+d*.05,y-.066,z),(x+d*.135,y-.062,z-.006)],[.0125,.012,.010],8,3)]
def rest2(o):
    out(o,lambda n:n.startswith(('fastener','lever handle','flush threshold'))); ramp(o,-2.15,-.40,-1.67,-1.88,-2.33,.27); ramp(o,.40,2.15,-1.67,-1.88,-2.33,.27); mv(o,lambda n:'sign decal' in n,(0,-.175,-.08)); board(o,'sign decal')
    for x,p in((-1.28,'wc_a'),(1.28,'wc_b')): pan(o,p,x-.22,x+.22,1.50,1.855,-1.80,'w_brass',.014,.010); lever(o,x+(.55 if x<0 else -.55),-1.782,1.22,-1 if x<0 else 1); o.append(O('w_galvanized',lambda k:[k.box(x,-1.79,.48+i*.045,.62,.014,.022) for i in range(5)],.003,1))
    return o
def aid2(o):
    aid(o); out(o,lambda n:n.startswith(('fastener','clinic lever','canopy wall stay','flush accessible','accessible approach'))); ramp(o,.27,1.99,-1.65,-2.02,-2.86,.27)
    for q in o:
        if q.name.startswith('entry canopy support post'): [setattr(v.co,'z',.12) for v in q.data.vertices if v.co.z<1.6]
    mv(o,lambda n:n.startswith('first aid') and 'sign' not in n,(.18,-.20,.62)); mv(o,lambda n:'sign decal' in n,(.30,-.19,.62)); board(o,'sign decal',2.80); o.append(O('w_steelDark',lambda k:[k.box(x,-1.80,2.68,.05,.05,.12) for x in(-1.25,-.90)],0,smooth=0))
    lever(o,1.74,-1.645,1.24,-1); out(o,lambda n:n.startswith('door observation')); pan(o,'aid',.77,1.49,1.42,1.88,-1.655,'w_paintWhite',.012,.012)
    for q in o:
        if q.name.startswith('reception window glazing'): q.name='glass_window'
    # inside: a curtain half drawn, a cupboard with the green cross, a lamp, a chair
    clo=M_('curt'); clo.put(clo.mix(clo.ramp(clo.noise(200,3),.3,.7),(.30,.52,.42),(.40,.62,.51)),.9,0); V_=[];F=[]
    for i in range(61): x=-1.74+i*.0115; y=-1.36+.030*math.sin(i*.85); V_+=[(x,y,.86),(x,y,2.10)]
    F=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(60)]; me=bpy.data.meshes.new('cu'); me.from_pydata(V_,[],F); me.uv_layers.new(name='uv'); [setattr(p,'use_smooth',True) for p in me.polygons]; me.materials.append(bpy.data.materials['curt']); q=bpy.data.objects.new('curtain',me); bpy.context.scene.collection.objects.link(q); m=q.modifiers.new('s','SOLIDIFY'); m.thickness=.004; act(q); bpy.ops.object.modifier_apply(modifier='s'); o.append(q); o.append(tube('w_galvanized',[(-1.80,-1.36,2.12),(.08,-1.36,2.12)],.011,8,1))
    o+= [O('w_paintWhite',lambda k:(k.box(-.55,1.42,1.45,.80,.20,.62),),.01,2),O('w_paintGreen',lambda k:(k.box(-.55,1.312,1.72,.26,.012,.085),k.box(-.55,1.312,1.6325,.085,.012,.26)),0,smooth=0),O('w_galvanized',lambda k:k.box(-1.45,1.35,.18,.55,.34,.72),.01,2)]
    for x,c in((-1.60,'w_paintGreen'),(-1.45,'w_paintCream'),(-1.30,'w_paintTeal')): o.append(rev(c,[(0,0),(.05,0),(.052,.13),(.045,.15),(.048,.17),(0,.17)],(x,1.34,.90),seg=14))
    o.append(O('w_paintWhite',lambda k:k.box(-1.45,.20,.72,.42,.52,.09),.03,3)); return o
def info2(o):
    out(o,lambda n:n.startswith(('fastener','map destination','map primary','park map','brochure rack pocket','printed brochure'))); i=0
    for q in o:
        if 'glazing' in q.name and q.data.materials[0].name=='w_glass': q.name='glass_%d'%i; i+=1
    pan(o,'map',-1.40,-.12,1.46,2.286,-1.10,'tb_x',.03,.03)
    for j,(x,z) in enumerate(((.98,1.72),(1.18,1.72),(.98,1.44),(1.18,1.44))): pan(o,'leaf',x-.075,x+.075,z+.02,z+.212,-1.128,None,uv=(j/4+.004,j/4+.246)); o.append(O('paper',lambda k:k.box(x,-1.110,z+.02,.150,.030,.192),0,smooth=0) if bpy.data.materials.get('paper') else O(plain('paper',(.90,.87,.80),.8),lambda k:k.box(x,-1.110,z+.02,.150,.030,.192),0,smooth=0)); o.append(O('w_galvanized',lambda k:(k.box(x,-1.136,z,.170,.006,.075),k.box(x,-1.110,z,.170,.056,.008),k.box(x-.083,-1.110,z,.006,.056,.085),k.box(x+.083,-1.110,z,.006,.056,.085)),0,smooth=0))
    o.append(O('w_steelDark',lambda k:k.box(1.08,-1.074,1.42,.42,.012,.56),.004,1))
    # inside: shelves of folded maps at the back, a stool, a lamp on the counter, a brass bell outside
    cl=['w_paintRed','w_paintTeal','w_paintYellow','w_paintCream']; r=R(2)
    for z in(1.36,1.74,2.12): o.append(O('tb_x',lambda k:k.box(0,.90,z,2.70,.22,.025),.003,1)); [o.append(O(cl[(i+int(z*10))%4],lambda k:k.box(-1.24+i*.225,.90,z+.025,.17,.10+.03*(i%2),r.uniform(.17,.24)),.004,1)) for i in range(12)]
    o.append(rev('w_brass',[(0,0),(.075,0),(.078,.010),(.02,.018),(.012,.26),(0,.26)],(-.35,.05,1.34),seg=18)); o.append(rev('w_paintTeal',[(.050,.36),(.135,.22),(.130,.22),(.046,.355)],(-.35,.05,1.34),seg=22)); o.append(ball('w_lamp',(-.35,.05,1.60),.045,12,8))
    o.append(rev('w_steelDark',[(0,0),(.055,0),(.055,.010),(0,.010)],(.45,-1.42,1.35),seg=20)); o.append(rev('w_brass',[(.050,.012),(.050,.022),(.038,.045),(.016,.058),(.010,.060),(.010,.070),(0,.071)],(.45,-1.42,1.35),seg=20)); return o
def hut2(o):
    out(o,lambda n:n.startswith(('fastener','rota board rule','duty rota','door vision','crew door lever'))); lever(o,1.29,-1.022,1.06,-1); mv(o,lambda n:'sign decal' in n,(.35,-.33,.45)); board(o,'sign decal'); pan(o,'crew',.61,1.17,1.40,1.848,-1.038,'w_steelDark',.012,.010); return o
def cash2(o):
    out(o,lambda n:n.startswith(('fastener','screen glazing','screen backlight'))); pan(o,'cash',-.20,.20,1.48,1.76,-.398,None,glowing=.7,rough=.12); return o
def glassy(id,alpha=.17):
    for p,nm in((shelf.SITE+'get/%s.glb'%id,id),(shelf.SITE+'assets/shelf/%s.glb'%id,id+'_s')):
        d=open(p,'rb').read(); n=struct.unpack('<I',d[12:16])[0]; j=js.loads(d[20:20+n]); rest=d[20+n:]; m=j['materials'][0]; g=js.loads(js.dumps(m)); g['name']=nm+'_glass'; g['pbrMetallicRoughness']['baseColorFactor']=[1,1,1,alpha]; g['alphaMode']='BLEND'; m.pop('alphaMode',None); j['materials']=[m,g]
        for nd in j['nodes']:
            if 'mesh' in nd and nd['name'].startswith('glass'): nd.pop('translation',None); [q.__setitem__('material',1) for q in j['meshes'][nd['mesh']]['primitives']]
        b=js.dumps(j,separators=(',',':')).encode(); b+=b' '*(-len(b)%4); open(p,'wb').write(struct.pack('<4sII',b'glTF',2,20+len(b)+len(rest))+struct.pack('<I4s',len(b),b'JSON')+b+rest)
def dressed(f,edit,**kw):
    def g(id):
        o=park(f); [bpy.data.materials.get('w_'+n) or paint('w_'+n,tuple(min(1,q*1.12) for q in srgb(PAINT[n])),.40,.55,(.30,.27,.23),.010,.12,5,dirt=.38) for n in('paintRed','paintTeal','paintYellow','paintCream','paintGreen','paintWhite') if n in PAINT]
        for n,a in(('w_brass',((.72,.47,.17),.30,.35,12)),('w_galvanized',((.42,.44,.44),.42,.35,9)),('w_copper',((.55,.25,.12),.36,.35,9))): bpy.data.materials.get(n) or metal(n,*a,dark=.3)
        bpy.data.materials.get('w_lamp') or glow('w_lamp',(1,.78,.42),1); bpy.data.materials.get('w_glass') or M_('w_glass').put((.36,.55,.60),.05,0)
        if not bpy.data.materials.get('tb_x'): grain('tb_x','x')
        o=edit(o) or o; V=(-.9,-1.5,.6); k=dict(size=2048,shelf=1024,q=58,ao_dist=.35,ao=.6,boost={'sign':2.4,'menu_burger':3.6,'menu_ice':2.6,'menu_pizza':3.0,'menu_crew':3.0,'menu_aid':3.0,'menu_leaf':4.0,'menu_map':4.2,'menu_cash':3.0,'menu_slice':1.0,'menu_':2.3,'bun':1.5,'patty':1.3,'cheese':1.8,'crust':1.5,'sc_':1.3,'waf':1.3,'lem':1.2,'ketch':1.2,'w_concrete':.7},view=V,cs=6); k.update(kw)
        gl=[q for q in o if q.name.startswith('glass')]; ob=[q for q in o if q not in gl]
        if not gl: finish(id,ob,**k); return
        [setattr(q,'name','zz') for q in ob]; al=k.pop('alpha_',.13); body,gg=join(ob,'body'),join(gl,'glass'); P=[]
        for q in(body,gg): q.data.transform(q.matrix_world); q.matrix_world=Matrix.Identity(4); P+=[tuple(v.co) for v in q.data.vertices]
        P=np.array(P); lo,hi=P.min(0),P.max(0); of=T_(-(lo[0]+hi[0])/2,-(lo[1]+hi[1])/2,-lo[2]); [q.data.transform(of) for q in(body,gg)]; gg.location=(0,60,0); bpy.context.view_layer.update(); finish(id,[body,gg],parts=True,thumb=False,centre=False,ground=False,**k); glassy(id,al)
        mf=shelf.META+id+'.json'; mt=js.load(open(mf)); mt['size']=[round(float(v),3) for v in hi-lo]; js.dump(mt,open(mf,'w'))
        fin=[q for q in bpy.context.scene.objects if q.name.startswith('x_')]; gg=next(q for q in fin if 'glass' in q.name); gg.location=(0,0,0); bpy.context.view_layer.update(); m=gg.data.materials[0].copy(); gg.data.materials[0]=m; m.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=al; shelf.picture(shelf.SITE+'assets/thumb/%s.webp'%id,fin,V)
    return g
if __name__=='__main__': run({'parkworks-burger-stand':dressed('createBurgerKiosk',burger2),'parkworks-lemonade-stand':dressed('createLemonadeStand',lemon2),'parkworks-ice-cream-cart':dressed('createIceCreamCart',ice2),'parkworks-pizza-kitchen':dressed('createPizzaKitchen',pizza2,alpha_=.05),'parkworks-restroom':dressed('createRestroom',rest2),'parkworks-first-aid':dressed('createFirstAid',aid2),'parkworks-information-booth':dressed('createInformationBooth',info2),'parkworks-maintenance-hut':dressed('createMaintenanceHut',hut2),'parkworks-cash-machine':dressed('createCashMachine',cash2,q=62)})
