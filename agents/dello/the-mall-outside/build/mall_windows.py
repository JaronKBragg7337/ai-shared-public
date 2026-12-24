# The shops across Main Street, seen through their windows: eight small rooms with real things in them.
# Each room is photographed from the street in four layers (goods at the glass, goods behind them, the middle, the back wall), and the page throws those
# pictures onto light shapes of the same things. So you get the full look of the fine models, real depth as you walk past, and few triangles.
#   WIN_OUT=<folder>/ blender -b --python mall_windows.py -- [fast] [look] [only=Bakery,Diner]
# Writes windows.glb (one mesh 'rooms' + one mesh 'panes'), windows.webp and windows.json. Only what can be seen from the street is kept.
import sys,os,math,json,random,time; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import bpy,bmesh,numpy as np; from rk import *; import rk; from mathutils import Vector,Matrix; from mathutils.bvhtree import BVHTree
A=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []; FAST='fast' in A; ONLY=next((a[5:].split(',') for a in A if a.startswith('only=')),None); ROOT=os.path.dirname(HERE); OUT=os.environ['WIN_OUT']; T0=time.time(); SHELF=ROOT+'/../the-mall-next/site/mall/assets/shelf/'; TEX=ROOT+'/site/mall/assets/tex/'
Y0=58.4; DEEP=3.3; CEIL=2.92; FLOOR=.10
SHOPS=[]; x=-34.
for k,(L,n) in enumerate(((8,'Barber'),(7,'Books'),(9,'Hardware'),(8,'Bakery'),(9,'Piano Lessons'),(7,'Diner'),(8,'Flowers'),(9,'Shoe Repair'))): SHOPS.append((n,x,L,k)); x+=L
TILE.update(terrazzo=2.4,plaster=3.0,marble=2.4,tiles=1.2,carpet=2.0,weave=1.1)
reset(); gpu(); sc=bpy.context.scene; R=random.Random(11); CARDS=json.load(open(ROOT+'/work/win/cards.json'))
ITEMS=[]; LAMPS=[]
class only:
    """with only('pic'): fine things that lie flat on something, wanted in the photograph but not as shapes. with only('geo'): a plain shape that stands in for them. with only(lay=2): all of this belongs to one layer"""
    def __init__(s,w=None,lay=None): s.w=w; s.l=lay
    def __enter__(s): s.o=(B.w,B.lay); B.w=s.w or B.w; B.lay=s.l if s.l is not None else B.lay
    def __exit__(s,*a): B.w,B.lay=s.o
class Two:
    """draws everything twice: as it is for the photograph, and plainer for the page. layers: 0 at the glass, 1 behind that, 2 the middle, 3 the back wall and the room itself"""
    def __init__(s): s.stack=[Matrix.Identity(4)]; s.k={}; s.w=None; s.lay=None; s.shop=0; s.m=('set',((.5,.5,.5),),{})
    def kit(s,w,l):
        q=(s.shop,l,w)
        if q not in s.k: s.k[q]=K('%s_%d_%d'%(w,s.shop,l)); s.k[q].stack=s.stack
        k=s.k[q]; getattr(k,s.m[0])(*s.m[1],**s.m[2]); return k
    def set(s,*a,**k): s.m=('set',a,k); return s
    def tex(s,*a,**k): s.m=('tex',a,k); return s
    @property
    def mat(s): return s.m
    def at(s,*a,**k): return K.at(s,*a,**k)
    def layer(s,p):
        if s.lay is not None: return s.lay
        y=(s.stack[-1]@Vector(p)).y-Y0; return 0 if y<.42 else 1 if y<1.0 else 2 if y<2.5 else 3
    def do(s,f,p,a,k,ga=None,gk=None):
        l=s.layer(p)
        if s.w!='geo': getattr(s.kit('pic',l),f)(*a,**k)
        if s.w!='pic': getattr(s.kit('geo',l),f)(*(ga or a),**(gk or k))
    def poly(s,pts,**k): s.do('poly',sum((Vector(p) for p in pts),Vector())/len(pts),(pts,),k)
    def box(s,x,y,z,sx,sy,sz,b=0.,skip=''): s.do('box',(x,y,z+sz/2),(x,y,z,sx,sy,sz,b,skip),{},(x,y,z,sx,sy,sz,0.,skip))
    def beam(s,a,b,w,h,**k): s.do('beam',(Vector(a)+Vector(b))/2,(a,b,w,h),k)
    def cyl(s,a,b,r0,r1=None,seg=16,**k): s.do('cyl',(Vector(a)+Vector(b))/2,(a,b,r0,r1,seg*2),k,(a,b,r0,r1,max(4,min(10,round(seg*.6)))))
    def lathe(s,prof,x=0,y=0,z=0,seg=20,axis='z',**k): s.do('lathe',(x,y,z),(prof,x,y,z,seg*2,axis),k,(prof,x,y,z,max(5,min(11,round(seg*.6))),axis))
    def prism(s,prof,y0,y1,b=0.,**k): s.do('prism',(sum(p[0] for p in prof)/len(prof),(y0+y1)/2,0),(prof,y0,y1,b),k,(prof,y0,y1,0.))
B=Two()
# ---- materials
def image(p,cs='sRGB'): i=bpy.data.images.load(p,check_existing=True); i.colorspace_settings.name=cs; return i
def mats():
    for m in bpy.data.materials:
        if m.get('done') or m.name.startswith('it_') or not m.users: continue
        n=m.name.split('.')[0]; m['done']=1; m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; c=nt.nodes.new('ShaderNodeVertexColor'); c.layer_name='c'; b.inputs['Roughness'].default_value=.6; b.inputs['Specular IOR Level'].default_value=.25
        if n=='vc': nt.links.new(c.outputs[0],b.inputs['Base Color'])
        elif n=='glow': nt.links.new(c.outputs[0],b.inputs['Emission Color']); nt.links.new(c.outputs[0],b.inputs['Base Color']); b.inputs['Emission Strength'].default_value=1.6
        else:
            t=nt.nodes.new('ShaderNodeTexImage'); t.image=image(ROOT+'/work/win/cards.png' if n in('card','neon') else TEX+n+'.webp'); u=nt.nodes.new('ShaderNodeUVMap'); u.uv_map='uv'; nt.links.new(u.outputs[0],t.inputs[0])
            if n in('card','neon'):
                nt.links.new(t.outputs[0],b.inputs['Base Color'])
                if n=='neon': nt.links.new(t.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=1.5
            else: mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; nt.links.new(t.outputs[0],mx.inputs[6]); nt.links.new(c.outputs[0],mx.inputs[7]); nt.links.new(mx.outputs[2],b.inputs['Base Color'])
# ---- our own models from the shelves, made light. the same thing standing about many times shares one place in the picture
SRC={}
def item(name,x,y,z=0,rz=0,s=1.,n=400,rx=0,ry=0,share=True,g=.30):
    """front faces the street at rz=0. n*g = triangles of the light copy"""
    if name not in SRC:
        for o in bpy.context.view_layer.objects: o.select_set(False)
        bpy.ops.import_scene.gltf(filepath=SHELF+name+'.glb'); new=[o for o in bpy.context.selected_objects]; ms=[o for o in new if o.type=='MESH']; names=[o.name for o in new]
        for o in ms: w=o.matrix_world.copy(); o.parent=None; o.data.transform(w); o.matrix_world=Matrix.Identity(4)
        act(ms[0]); [o.select_set(True) for o in ms]; o=ms[0]
        if len(ms)>1: bpy.ops.object.join()
        me=o.data; lo=min(v.co.z for v in me.vertices); me.transform(Matrix.Translation((0,0,-lo)))
        for m in me.materials: m.name='it_'+name if not m.name.startswith('it_') else m.name
        SRC[name]=me; me.use_fake_user=True; [bpy.data.objects.remove(bpy.data.objects[q]) for q in names if q in bpy.data.objects]
    n=max(12,round(n*g)); key=(name,n)
    if key not in SRC:
        me=SRC[name].copy(); o=bpy.data.objects.new('t',me); sc.collection.objects.link(o); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-3); bm.to_mesh(me); bm.free(); t=sum(len(p.vertices)-2 for p in me.polygons)
        if t>n: d=o.modifiers.new('d','DECIMATE'); d.ratio=n/t; d.use_collapse_triangulate=True; act(o); bpy.ops.object.modifier_apply(modifier='d')
        SRC[key]=o.data; o.data.use_fake_user=True; bpy.data.objects.remove(o)
    m=B.stack[-1]@Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(rz),4,'Z')@Matrix.Rotation(math.radians(ry),4,'Y')@Matrix.Rotation(math.radians(rx),4,'X')@Matrix.Scale(s,4); l=B.layer((x,y,z))
    for w,me in(('pic',SRC[name]),('geo',SRC[key].copy())):
        if B.w and B.w!=w: continue
        ob=bpy.data.objects.new('it',me); ob.matrix_world=m; sc.collection.objects.link(ob); ITEMS.append((ob,B.shop,l,w))
def card(n,x,y,z,w,face=0,tilt=0,mat='card',back=True):
    """a printed thing; z = its lower edge"""
    u0,v0,u1,v1=CARDS[n]; h=w*(v1-v0)/(u1-u0)
    with B.at(x,y,z,face,0,-tilt):
        B.tex(mat); B.poly([(-w/2,-.006,0),(w/2,-.006,0),(w/2,-.006,h),(-w/2,-.006,h)],uv=[(u0,v0),(u1,v0),(u1,v1),(u0,v1)],toward=(0,-9,h/2))
        if back: B.set((.30,.24,.18),.7); B.box(0,.006,0,w,.02,h)
def lamp(x,y,z,sx,sy,w,c=(1,.80,.58),tilt=0):
    l=bpy.data.lights.new('l','AREA'); l.shape='RECTANGLE'; l.size=sx; l.size_y=sy; l.energy=w; l.color=c; o=bpy.data.objects.new('l',l); o.location=B.stack[-1]@Vector((x,y,z)); o.rotation_euler=(math.radians(tilt),0,0); sc.collection.objects.link(o); LAMPS.append(o)
def pendant(x,y,z,c=(.55,.10,.07),r=.17,w=26):
    B.set((.05,.05,.05),.6); B.cyl((x,y,z+.18),(x,y,CEIL),.008,seg=4,caps=False); B.set(c,.4); B.lathe([(.03,.20),(.05,.17),(r,.0)],x,y,z,12); B.set((1,.86,.62),.5,mat='glow'); B.lathe([(0,-.045),(.04,-.03),(.055,.01),(.04,.05)],x,y,z,8); lamp(x,y,z-.06,.2,.2,w)
WOOD=(.30,.17,.09); DARK=(.10,.06,.04); IVORY=(.80,.76,.66); STEEL=(.52,.54,.56); BLACK=(.018,.018,.02); GOLD=(.72,.50,.18)
oak=lambda t=(1,.92,.80):B.tex('oak',t); plank=lambda t=(1.2,1.0,.8):B.tex('plank',t)
def room(L,wall,floor,back=None,dado=None,ceil=(.80,.77,.70)):
    B.lay=3; a,b=.32,L-.32; D=DEEP; B.tex(*floor); B.poly([(a,0,FLOOR),(b,0,FLOOR),(b,D,FLOOR),(a,D,FLOOR)],toward=(L/2,1,99)); (B.tex(*back) if back else B.set(wall,.8)); B.poly([(a,D,FLOOR),(b,D,FLOOR),(b,D,CEIL),(a,D,CEIL)],toward=(L/2,-9,1)); B.set(wall,.8); [B.poly([(e,0,FLOOR),(e,D,FLOOR),(e,D,CEIL),(e,0,CEIL)],toward=(L/2,1,1)) for e in(a,b)]; B.set(ceil,.9); B.poly([(a,0,CEIL),(b,0,CEIL),(b,D,CEIL),(a,D,CEIL)],toward=(L/2,1,-9)); B.set(DARK if dado is None else dado,.6); B.box(L/2,D-.02,FLOOR,b-a,.05,.14); B.box(L/2,D-.02,CEIL-.09,b-a,.06,.09)
    for i in range(3):
        X=L*(i+.5)/3; B.set((1,.90,.74),.5,mat='glow'); B.w='pic'; B.poly([(X+.13*math.cos(q/24*math.tau),1.9+.13*math.sin(q/24*math.tau),CEIL-.012) for q in range(24)],toward=(X,1.9,-9)); B.w=None; lamp(X,1.9,CEIL-.05,.9,1.2,46)
    B.lay=None; lamp(L/2,.10,2.80,L-.9,.12,42,(1,.84,.64),26); lamp(L/2,-1.5,2.2,L-1.2,.5,58,(1,.86,.70),64)      # a row of small lamps over the window goods, and some light on their faces
def sill(L,d=.80,h=.45,top=None,front=IVORY,x0=.33,x1=None):
    x1=L-.33 if x1 is None else x1; (top or oak)(); B.box((x0+x1)/2,d/2,h-.04,x1-x0,d,.04); B.set(front,.6); B.box((x0+x1)/2,d-.03,FLOOR,x1-x0,.04,h-.04-FLOOR)
def step(x,y,z,w,d,h,c=IVORY): B.set(c,.6); B.box(x,y,z,w,d,h,.006)
def book(x,y,z,i,w=.17,rz=0,tilt=12): card('book%d'%i,x,y,z,w,rz,tilt)
def stack(x,y,z,n,rz=0):
    """a pile of books, each a little askew"""
    for i in range(n):
        w=R.uniform(.15,.19); t=R.uniform(.022,.040); B.set(R.choice([(.30,.05,.04),(.05,.13,.22),(.06,.16,.10),(.52,.36,.13),(.62,.56,.44),(.09,.08,.10),(.36,.17,.08)]),.6)
        with B.at(x,y,z,rz+R.uniform(-13,13)): B.box(0,0,0,.24,w,t); B.set((.72,.68,.56),.9); B.box(.0,-.004,.003,.234,w-.004,t-.007)
        z+=t
def books_row(x0,x1,y,z,h=.24,d=.17):
    X=x0; o=B.w; B.w='geo'; B.box((x0+x1)/2,y,z,x1-x0-.02,d,h*.88); B.w='pic'
    while X<x1-.02:
        w=R.uniform(.020,.046); hh=h*R.uniform(.74,1.); B.set(R.choice([(.30,.05,.04),(.05,.13,.22),(.06,.16,.10),(.52,.36,.13),(.60,.54,.42),(.09,.08,.10),(.36,.17,.08),(.16,.08,.20),(.10,.24,.26)]),.55); lean=0 if R.random()<.93 else .02; B.box(X+w/2,y,z,w*.94,d,hh); X+=w+lean
    B.w=o
def tin(x,y,z,r,h,c,lid=STEEL): B.set(c,.45); B.cyl((x,y,z),(x,y,z+h),r,seg=12,caps=False); B.set(lid,.35); B.lathe([(r*1.03,h-.008),(r*1.03,h+.004),(r*.9,h+.004),(r*.86,h-.004),(0,h-.004)],x,y,z,12)
def crescent(x,y,z,rz=0,s=1.):
    """a croissant"""
    with B.at(x,y,z,rz,0,0,s):
        with only('geo'): B.lathe([(0,-.10),(.035,-.05),(.042,0),(.035,.05),(0,.10)],0,.0,.030,8,'x')
        o=B.w; B.w='pic'; rings=[]
        for i in range(8):
            t=i/7*2-1; a=t*1.15; r=.034*(1-abs(t)**2.2*.78)*(1.+.10*(i%2)); c=Vector((.085*math.sin(a),-.085*math.cos(a)+.06,r*.9)); u=Vector((math.sin(a),-math.cos(a),0)); rings.append([c+u*(r*math.cos(q/7*math.tau))+Vector((0,0,r*.9*math.sin(q/7*math.tau))) for q in range(7)])
        for i,(p,q) in enumerate(zip(rings,rings[1:])): B.set((.62,.33,.10) if i%2 else (.50,.23,.06),.5); [B.poly([p[j],p[(j+1)%7],q[(j+1)%7],q[j]],away=(sum(p,Vector())/7+sum(q,Vector())/7)/2,smooth=True) for j in range(7)]
        B.w=o
def loaf(x,y,z,rz=0,L=.26,r=.055,c=(.55,.29,.10)):
    with B.at(x,y,z,rz):
        q=[(0,-L/2),(r*.7,-L*.43),(r,-L*.25),(r*1.02,0),(r,L*.25),(r*.7,L*.43),(0,L/2)]; B.set(c,.7); B.lathe([(a,b) for a,b in q],0,0,r*.8,9,'x'); B.set((.80,.62,.36),.8); n=max(3,int(L/.075)); o=B.w; B.w='pic'; [B.beam((-L*.36+i*L*.72/(n-1)-.012,-r*.42,r*1.70),(-L*.36+i*L*.72/(n-1)+.012,r*.42,r*1.70),.012,.012) for i in range(n)]; B.w=o
def cakestand(x,y,z,r=.16,h=.14): B.set((.84,.84,.82),.25); B.lathe([(r*.5,0),(r*.46,.012),(.018,.03),(.018,h-.02),(r*.5,h-.012),(r,h-.008),(r,h),(0,h)],x,y,z,14)
def baguettes(x,y,z,n=5):
    B.tex('weave',(1.1,.8,.5)); B.lathe([(.11,0),(.15,.34),(.155,.34),(.12,.02),(0,.02)],x,y,z,12)
    for i in range(n):
        a=i/n*math.tau; p=Vector((x+.06*math.cos(a),y+.06*math.sin(a),z+.05)); q=p+Vector((.09*math.cos(a+.4),.05*math.sin(a+.4),.62+.06*(i%3))); B.set((.60,.34,.12),.7); d=(q-p); B.cyl(p,p+d*.93,.034,.036,7); B.cyl(p+d*.93,q,.036,.008,7)
def stool(x,y,z,c=(.55,.05,.04)):
    B.set(STEEL,.3); B.lathe([(.19,0),(.19,.02),(.05,.05),(.032,.09),(.032,.60),(.10,.64),(0,.64)],x,y,z,14); B.lathe([(.185,.65),(.195,.665),(.195,.70),(.185,.715)],x,y,z,16); B.set(c,.4); B.lathe([(.18,.64),(.18,.72),(.15,.745),(0,.75)],x,y,z,16); B.set(STEEL,.3); B.lathe([(.14,.24),(.15,.25),(.14,.26)],x,y,z,14)
# ---- the eight rooms (x = left to right as you look in, y = into the shop)
def bakery(L,dx):
    room(L,(.72,.60,.42),('tiles',(1.05,1.0,.92)),('tiles',(1.15,1.06,.90)))
    B.set((.62,.42,.20),.6); B.box(L/2,DEEP-.03,1.02,L-.7,.05,.06)
    # the window: tiers of cakes, loaves in baskets
    x1=dx-.62; sill(L,.82,.45,lambda:B.tex('marble',(1.05,1.03,1.0)),(.62,.42,.20),x1=x1); step(1.35,.56,.45,1.7,.36,.20); step(1.35,.66,.65,1.7,.18,.18); step(3.55,.60,.45,1.5,.34,.24)
    for i in range(5): crescent(.62+i*.20,.22+.02*(i%2),.455,R.uniform(-25,25),1.1)
    for i in range(3): crescent(.74+i*.20,.36,.455,R.uniform(-25,25),1.1)
    for i in range(4): item('sprinkle-donut',1.86+i%2*.13,.20+i//2*.13,.452,i*70,1.15,260)
    B.set((.84,.84,.82),.3); B.box(1.93,.265,.446,.36,.32,.008,.003); B.box(2.45,.24,.446,.48,.30,.008,.003)
    for i in range(6): item('cinnamon-roll',2.30+i%3*.15,.17+i//3*.14,.454,i*50,1.25,260)
    for i in range(4): loaf(.72+i*.32,.52,.655,90+R.uniform(-8,8),.24,.062)
    for i in range(6): item('cafe-muffin',.66+i*.27,.67,.832,i*40,.62,240)
    cakestand(2.62,.60,.45,.19,.26); item('cafe-chocolate-cake',2.62,.60,.712,20,1.25,700)
    for i,(r,h) in enumerate(((.17,.12),(.125,.11),(.08,.10))): z=.69+.02+[0,.12,.23][i]; B.set((.86,.80,.74),.5); B.cyl((3.25,.60,z),(3.25,.60,z+h),r,seg=18); B.set((.60,.08,.08),.4); B.w='pic'; [B.lathe([(0,.02),(.013,.012),(0,0)],3.25+r*.96*math.cos(a/14*math.tau),.60+r*.96*math.sin(a/14*math.tau),z,5) for a in range(14)]; B.w=None
    B.set((.84,.84,.82),.3); B.cyl((3.25,.60,.69),(3.25,.60,.712),.21,seg=18)
    cakestand(3.80,.62,.69,.15,.16); item('cherry-pie',3.80,.62,.852,0,1.5,500); item('cherry-pie',3.50,.22,.452,40,1.6,500); item('cafe-cake-slice',3.95,.24,.452,-30,.95,500); item('cafe-cake-slice',3.08,.22,.452,10,.95,500)
    baguettes(4.40,.30,.45); card('bakery',.72,.86,1.12,.62,0,0)
    B.set((.05,.05,.05),.6); [B.cyl((.72+q*.25,.87,1.85),(.72+q*.25,.87,CEIL),.004,seg=3,caps=False) for q in(-1,1)]
    # behind: a long glass counter, shelves of bread to the ceiling
    B.set((.62,.42,.20),.6); B.box(3.0,1.75,FLOOR,4.6,.62,.50,.01); B.set(IVORY,.6); B.box(3.0,1.75,.60,4.62,.64,.03); B.box(3.0,1.92,.88,4.4,.28,.015); B.tex('marble'); B.box(3.0,1.75,1.12,4.66,.66,.035,.006); B.set(STEEL,.3); [B.box(.70+i*1.533,1.45,.63,.03,.03,.49) for i in range(4)]
    for i in range(12): crescent(1.0+i*.17,1.62,.632,R.uniform(-30,30),1.2)
    for i in range(6): item('cherry-pie',3.4+i%3*.42,1.62,.632,i*60,1.5,500)
    for i in range(9): item('sprinkle-donut',1.0+i*.16,1.92,.896,i*33,1.2,260)
    for i in range(4): item('cafe-chocolate-cake',2.8+i*.44,1.92,.896,i*33,1.0,700)
    item('shelf-of-bread',1.25,DEEP-.24,FLOOR+.55,0,1.15,2600); item('kingdom-bread-shelves',3.05,DEEP-.24,FLOOR+.32,0,1.1,2200); item('shelf-of-bread',4.85,DEEP-.24,FLOOR+.55,0,1.15,2600)
    B.set((.10,.11,.12),.4); B.box(6.75,DEEP-.45,FLOOR,.95,.75,1.55,.02); B.set((.95,.42,.12),.5,mat='glow'); B.box(6.75,DEEP-.83,.95,.62,.02,.30); B.set(STEEL,.3); B.cyl((6.40,DEEP-.88,1.36),(7.10,DEEP-.88,1.36),.018,seg=6); B.box(6.75,DEEP-.83,.45,.62,.02,.30)
    [pendant(x,1.7,2.05,(.70,.44,.16)) for x in(1.6,3.2,4.8)]
def piano(L,dx):
    room(L,(.20,.30,.36),('parquet',(.95,.85,.72)),None,(.70,.66,.56)); B.set((.70,.66,.56),.6); B.box(L/2,DEEP-.03,.98,L-.7,.05,.05)
    x0=dx+.62; sill(L,.60,.45,plank,(.70,.66,.56),x0=x0)
    # a baby grand on a low stage, its curved side and open lid toward the street
    B.lay=2
    B.tex('carpet',(1.0,.42,.36)); B.box(5.35,1.62,FLOOR,4.0,1.9,.05,.01); gx,gy=5.2,1.75; O_=[(-.95,.72),(1.20,.72),(1.34,.60),(1.36,.42),(1.24,.26),(1.00,.16),(.72,.10),(.46,-.02),(.24,-.26),(.02,-.52),(-.22,-.66),(-.50,-.72),(-.95,-.72)]      # keys at the left, straight side at the back
    P=lambda z,f=1.:[(gx+a*f,gy+b*f,z) for a,b in O_]; B.set(BLACK,.12); n=len(O_)
    for i in range(n): (a,b),(c,d)=O_[i],O_[(i+1)%n]; B.poly([(gx+a,gy+b,.72),(gx+c,gy+d,.72),(gx+c,gy+d,1.03),(gx+a,gy+b,1.03)],away=(gx+.1,gy+.05,.9),smooth=True)
    B.poly(P(.72),toward=(gx,gy,-9)); B.set((.34,.20,.09),.5); I=[(gx+.05+(a-.05)*.955,gy+.05+(b-.05)*.94) for a,b in O_]; [B.poly([(*I[i],1.03),(*I[(i+1)%n],1.03),(*I[(i+1)%n],.93),(*I[i],.93)],toward=(gx+.1,gy,.98)) for i in range(n)]; B.set(BLACK,.15); [B.poly([(gx+O_[i][0],gy+O_[i][1],1.03),(gx+O_[(i+1)%n][0],gy+O_[(i+1)%n][1],1.03),(*I[(i+1)%n],1.03),(*I[i],1.03)],toward=(gx,gy,99)) for i in range(n)]
    B.set(GOLD,.35); B.poly([(a,b,.935) for a,b in I],toward=(gx,gy,99)); B.w='pic'; B.set((.30,.20,.10),.6); [B.beam((gx-.55+i*.16,gy+.62,.948),(gx-.55+i*.16+.02,gy-.60+max(0,i-3)*.16,.948),.035,.010) for i in range(9)]; B.set((.80,.78,.70),.3); [B.beam((gx-.60+i*.055,gy+.60-.0*i,.956),(gx-.56+i*.055,gy-.62+max(0,i-9)*.055,.956),.004,.004,caps=False) for i in range(26)]; B.w=None
    # lid, propped open on the far side
    a=math.radians(36); lz=lambda p:(gx+p[0],gy+.72-(.72-p[1])*math.cos(a),1.045+(.72-p[1])*math.sin(a)); up=[lz(p) for p in O_]; B.set(BLACK,.10); B.poly(up,toward=(gx,gy-5,1.0)); B.poly([(p[0],p[1]+.012,p[2]+.018) for p in up],toward=(gx,gy+5,9)); [B.poly([up[i],up[(i+1)%n],(up[(i+1)%n][0],up[(i+1)%n][1]+.012,up[(i+1)%n][2]+.018),(up[i][0],up[i][1]+.012,up[i][2]+.018)],away=(gx,gy+.1,1.4)) for i in range(n)]; B.beam((gx+.42,gy-.02,1.0),lz((.42,.0)),.018,.018)
    # keys, music desk, legs, pedals
    B.set(BLACK,.15); B.box(gx-1.05,gy,.66,.36,1.44,.08,.01); [B.box(gx-1.07,gy+q*.68,.74,.32,.08,.14,.01) for q in(-1,1)]; B.set((.86,.84,.78),.25); B.box(gx-1.10,gy,.74,.20,1.27,.035); B.w='pic'; B.set((.25,.24,.22),.5); [B.box(gx-1.10,gy-.61+i*.0244,.7752,.20,.002,.0006) for i in range(1,51)]; B.set((.012,.012,.014),.2); [B.box(gx-1.055,gy-.61+i*.0244,.775,.12,.012,.014) for i in range(1,51) if i%7 not in(0,3)]; B.w=None
    B.set(BLACK,.12); B.beam((gx-.74,gy-.36,1.05),(gx-.74,gy+.36,1.05),.02,.02); B.beam((gx-.70,gy,1.05),(gx-.60,gy,1.30),.70,.014,up=(0,1,0)); card('music1',gx-.745,gy-.14,1.07,.20,-90,16,back=False); card('music2',gx-.745,gy+.10,1.07,.20,-90,16,back=False)
    for a_,b_ in((-.78,-.56),(-.78,.56),(1.02,.44)): B.set(BLACK,.15); B.lathe([(.035,.04),(.045,.10),(.05,.40),(.075,.52),(.075,.58)],gx+a_,gy+b_,FLOOR+.05,10); B.set(GOLD,.3); B.lathe([(.0,0),(.028,.012),(.028,.036),(0,.05)],gx+a_,gy+b_,FLOOR+.05,8)
    B.set(BLACK,.15); [B.beam((gx-.62,gy+q*.10,.72),(gx-.62,gy+q*.07,.22),.03,.03) for q in(-1,1)]; B.box(gx-.62,gy,.20,.10,.26,.05); B.set(GOLD,.3); [B.box(gx-.72,gy+q*.06,.20,.12,.025,.012) for q in(-1,0,1)]
    B.set(BLACK,.2); B.box(gx-1.62,gy,.56,.36,.76,.04); [B.box(gx-1.62+a_*.15,gy+b_*.34,.15,.035,.035,.42) for a_ in(-1,1) for b_ in(-1,1)]; B.set((.05,.045,.05),.5); B.box(gx-1.62,gy,.60,.34,.74,.06,.02)
    # an upright against the back wall, open, with a stool
    B.lay=3
    ux=1.75; B.set((.26,.12,.05),.3); B.box(ux,DEEP-.20,FLOOR,1.50,.34,1.18,.012); B.box(ux,DEEP-.20,FLOOR+1.18,1.56,.40,.035,.01); B.box(ux,DEEP-.47,FLOOR+.62,1.50,.26,.07,.01); [B.box(ux+q*.72,DEEP-.47,FLOOR,.06,.24,.72,.01) for q in(-1,1)]; B.set((.86,.84,.78),.25); B.box(ux,DEEP-.50,FLOOR+.69,1.34,.17,.03); B.set((.012,.012,.014),.2); B.w='pic'; [B.box(ux-.66+i*.026,DEEP-.46,FLOOR+.72,.013,.10,.014) for i in range(1,51) if i%7 not in(0,3)]; B.w=None; B.set((.20,.09,.04),.3); B.box(ux,DEEP-.385,FLOOR+.80,1.30,.02,.32,.006); card('music2',ux-.12,DEEP-.42,FLOOR+.84,.20,0,12,back=False); card('music1',ux+.12,DEEP-.42,FLOOR+.84,.20,0,12,back=False); B.set(GOLD,.3); B.lathe([(.05,0),(.04,.02),(.012,.05),(.012,.16),(.03,.18)],ux+.58,DEEP-.2,FLOOR+1.215,10); B.set((1,.85,.6),.5,mat='glow'); B.lathe([(.06,.16),(.09,.20),(.05,.30)],ux+.58,DEEP-.2,FLOOR+1.215,10); lamp(ux+.58,DEEP-.45,FLOOR+1.5,.1,.1,7)
    B.set((.26,.12,.05),.3); B.lathe([(.20,0),(.18,.03),(.05,.06),(.04,.40),(.16,.44)],ux,DEEP-1.0,FLOOR,12); B.set((.42,.06,.06),.6); B.lathe([(.18,.44),(.19,.47),(.17,.51),(0,.52)],ux,DEEP-1.0,FLOOR,14)
    # window goods and walls
    B.lay=None
    card('lessons',x0+.45,.42,.452,.50,8,8); card('recital',L-.72,.40,.452,.40,-8,8); item('acoustic-guitar',7.9,.75,FLOOR+.0,-16,1.12,900,rx=-8); item('seam-guitar-on-stand',7.75,2.6,FLOOR,-20,1.0,500)
    for i,n_ in enumerate(('art1','art3','art2')): card(n_,3.95+i*1.05,DEEP-.045,1.50+.06*(i%2),.62)
    for i in range(3): B.set((.80,.76,.64),.8); B.box(x0+1.2+i*.62,.30,.452,.21,.29,.008); card(('music1','music2')[i%2],x0+1.2+i*.62,.34,.452,.24,(6,-8,4)[i],16)
    B.set((.32,.16,.06),.4); B.lathe([(.055,0),(.052,.02),(.022,.20),(0,.215)],L-1.35,.36,.45,4); B.set(GOLD,.3); B.beam((L-1.35,.30,.48),(L-1.39,.315,.64),.004,.004)
    pendant(3.3,1.6,2.15,(.70,.52,.22)); lamp(gx,gy-1.2,2.7,.6,.3,55,(1,.85,.66),-20)
def diner(L,dx):
    room(L,(.60,.62,.56),('vc',(.3,.3,.3)),None,(.45,.05,.04)); a,b=.32,L-.32; q=.33; nx=int((b-a)/q); ny=int(DEEP/q)
    B.w='pic'; B.lay=3
    for i in range(nx+1):
        for j in range(ny): B.set((.74,.72,.66) if (i+j)%2 else (.035,.035,.04),.25); X0=a+i*q; X1=min(b,X0+q); B.poly([(X0,j*q,FLOOR+.001),(X1,j*q,FLOOR+.001),(X1,(j+1)*q,FLOOR+.001),(X0,(j+1)*q,FLOOR+.001)],toward=(L/2,1,99)) if X1>X0+.01 else None
    B.w=B.lay=None; B.tex('tiles',(1.12,1.10,1.02)); B.box(L/2,DEEP-.02,.95,L-.68,.03,.75); B.set((.45,.05,.04),.4); B.box(L/2,DEEP-.03,1.70,L-.68,.05,.05)
    # counter with a row of stools
    cx=2.9; W=4.6; B.set((.50,.05,.04),.35); B.box(cx,1.95,FLOOR,W,.50,.90,.01); B.set(STEEL,.25); B.w='pic'; [B.box(cx,1.945,FLOOR+.18+i*.10,W+.01,.505,.022) for i in range(6)]; B.w=None; B.box(cx,1.92,FLOOR+.90,W+.08,.64,.055,.012); B.set((.82,.80,.74),.25); B.box(cx,1.92,FLOOR+.956,W+.02,.58,.006); [stool(.95+i*.78,1.30,FLOOR) for i in range(6)]
    Z=FLOOR+.965
    for i in range(3): X=1.35+i*1.5; B.set(STEEL,.25); B.box(X,1.98,Z,.12,.09,.12,.01); B.set((.84,.82,.78),.8); B.box(X,1.93,Z+.02,.09,.012,.09); B.set((.62,.05,.03),.4); B.lathe([(.028,0),(.03,.02),(.03,.12),(.012,.15),(.006,.19)],X+.14,1.98,Z,8); B.set((.80,.60,.08),.4); B.lathe([(.028,0),(.03,.02),(.03,.12),(.012,.15),(.006,.19)],X+.21,1.98,Z,8); item('news-mug',X-.30,1.78,Z,i*70,1.0,160); item('cafe-pancakes' if i%2==0 else 'cherry-pie',X-.32,1.96,Z,0,.9,500)
    cakestand(4.75,1.95,Z,.16,.12); item('cherry-pie',4.75,1.95,Z+.122,0,1.5,500)
    # behind it: coffee, shelves of cups, the board
    B.set(STEEL,.3); B.box(cx,DEEP-.26,FLOOR,W,.46,.86,.01); B.set((.80,.80,.78),.3); B.box(cx,DEEP-.26,FLOOR+.86,W,.48,.03); Z2=FLOOR+.89
    for X in(1.4,2.0): B.set((.10,.10,.11),.35); B.box(X,DEEP-.24,Z2,.34,.34,.05,.01); B.box(X,DEEP-.14,Z2,.34,.12,.46,.01); B.box(X,DEEP-.24,Z2+.36,.34,.34,.13,.01); B.set((.12,.05,.02),.12); B.lathe([(.06,0),(.075,.03),(.07,.12),(.045,.16)],X,DEEP-.30,Z2+.05,12); B.set((.85,.40,.05),.4); B.lathe([(.047,.16),(.05,.17),(.05,.185),(.04,.19)],X,DEEP-.30,Z2+.05,12)
    B.set(STEEL,.25); [B.box(3.75,DEEP-.13,z,2.1,.22,.018) for z in(1.28,1.55)]
    for j,z in enumerate((1.298,1.568)):
        B.w='pic'
        for i in range(12): X=2.82+i*.17; B.set((.84,.82,.76) if j==0 else (.60,.72,.74),.2); B.lathe([(.028,0),(.038,.03),(.040,.085)] if j==0 else [(.026,0),(.032,.12)],X,DEEP-.13,z,9)
    B.w=None; B.set((.72,.74,.76),.25); B.box(3.2,DEEP-.24,Z2,.42,.34,.40,.02); B.set((.05,.05,.06),.2); B.box(3.2,DEEP-.415,Z2+.06,.34,.01,.26)
    card('menu',cx,DEEP-.05,1.92,2.45); card('soup',5.75,DEEP-.045,1.45,.55); [pendant(1.3+i*1.15,1.92,1.98,(.60,.06,.04),.18,22) for i in range(4)]
    # booths at the window, neon, a jukebox glow
    item('diner-booth',1.55,.62,FLOOR,0,.92,1500); item('diner-booth',3.72,.62,FLOOR,0,.92,1500) if dx>4.9 else None; card('open',.98,.10,2.02,.62,0,0,'neon'); item('to-go-coffee-cup',1.5,.55,FLOOR+.78,0,1.,160); item('news-mug',3.65,.50,FLOOR+.78,30,1.,160)
    B.set((.36,.14,.06),.35); B.box(6.05,DEEP-.32,FLOOR,.78,.52,1.05,.02); B.lathe([(.39,-.26),(.39,.26)],6.05,DEEP-.32,FLOOR+1.05,20,'y'); B.set((1.,.42,.10),.4,mat='glow'); B.lathe([(.30,-.275),(.36,-.275)],6.05,DEEP-.32,FLOOR+1.05,20,'y'); B.set((.18,.55,.80),.4,mat='glow'); B.box(6.05,DEEP-.585,FLOOR+.28,.50,.01,.42); B.set((.70,.62,.40),.3); [B.box(6.05+i*.085,DEEP-.592,FLOOR+.28,.014,.01,.42) for i in range(-2,3)]; B.set((.9,.82,.6),.4,mat='glow'); B.box(6.05,DEEP-.585,FLOOR+.86,.52,.01,.20)
def books(L,dx):
    room(L,(.24,.32,.24),('parquet',(.80,.66,.52)),None,(.20,.11,.06)); x1=dx-.62; sill(L,.80,.45,oak,(.20,.11,.06),x1=x1); step(2.05,.58,.45,3.0,.36,.16,(.30,.17,.09)); step(2.05,.67,.61,3.0,.18,.17,(.30,.17,.09))
    for i in range(12):
        X=.66+(i%6)*.55; z,y=((.452,.24),(.782,.66))[i//6]; book(X+(.12 if i>5 else 0),y,z,i,.21 if i<6 else .22,R.uniform(-10,10)); 
    for i in range(6): book(.80+i*.52,.46,.612,(i*5+3)%12,.17,R.uniform(-9,9))
    for X,y,z,n in((.92,.30,.452,3),(1.95,.28,.452,4),(3.05,.26,.452,3),(1.10,.50,.612,4),(2.72,.50,.612,3)): stack(X,y,z,n)
    item('space-earth-globe',3.58,.32,.452,0,1.1,700); item('snow-globe',1.45,.20,.452,0,.8,400)
    for i in range(4): item('seam-bookshelf',1.10+i*1.52,DEEP-.20,FLOOR,0,1.0,200,share=False)
    # shelves we fill ourselves down the right wall, a table of new books, a reading chair and lamp
    B.lay=3; X=L-.52; B.set((.20,.11,.06),.6); [B.box(X,1.85,FLOOR+z,.30,2.2,.03) for z in(.10,.48,.86,1.24,1.62,2.0,2.36)]; [B.box(X,1.85+q*1.1,FLOOR,.32,.04,2.40) for q in(-1,0,1)]
    for z in(.13,.51,.89,1.27,1.65,2.03):
        with B.at(X,1.85,FLOOR+z,-90): books_row(-1.06,-.03,0,0,.28,.20); books_row(.03,1.06,0,0,.28,.20)
    B.lay=None; oak((.8,.62,.45)); B.box(2.0,1.62,FLOOR+.70,1.7,.72,.04,.008); [B.box(2.0+a*.75,1.62+b*.28,FLOOR,.06,.06,.70) for a in(-1,1) for b in(-1,1)]
    for i in range(7): stack(1.32+i*.23,1.50+.22*(i%2),FLOOR+.74,2+i%4)
    for i in range(3): book(1.5+i*.5,1.42,FLOOR+.74,(i*3+1)%12,.17)
    item('mid-century-lounge-chair',4.15,1.75,FLOOR,28,.92,1500); B.set(GOLD,.35); B.lathe([(.14,0),(.13,.02),(.014,.04),(.014,1.42)],4.92,2.25,FLOOR,10); B.set((.95,.78,.50),.6,mat='glow'); B.lathe([(.20,1.36),(.13,1.62)],4.92,2.25,FLOOR,14); lamp(4.92,2.0,FLOOR+1.34,.2,.2,24)
    B.tex('carpet',(.85,.36,.30)); B.box(4.0,1.8,FLOOR,2.0,1.5,.012); pendant(2.0,1.6,2.1,(.10,.20,.14),.2,34)
def hardware(L,dx):
    room(L,(.56,.55,.50),('concrete',(1.1,1.05,1.0)),None,(.12,.20,.16)); x0=dx+.62; sill(L,.80,.45,plank,(.10,.22,.16),x0=x0)
    # the window: snow shovels, sleds, paint in a pyramid, a red tool chest
    for i in range(4):
        X=x0+.38+i*.30; B.set((.46,.28,.13),.6); B.cyl((X,.50,.78),(X+.02,.66,1.92),.016,seg=7); B.set(BLACK,.5); B.box(X+.02,.665,1.90,.13,.03,.05,.01); c=((.62,.06,.04),(.05,.16,.34),(.62,.06,.04),(.72,.50,.04))[i]; B.set(c,.4); B.poly([(X-.19,.40,.455),(X+.19,.40,.455),(X+.17,.52,.86),(X-.17,.52,.86)],toward=(X,-9,.9)); B.poly([(X-.19,.40,.455),(X-.19,.33,.47),(X-.17,.46,.86),(X-.17,.52,.86)],toward=(X-9,.4,.6)); B.poly([(X+.19,.40,.455),(X+.19,.33,.47),(X+.17,.46,.86),(X+.17,.52,.86)],toward=(X+9,.4,.6)); B.set(STEEL,.3); B.box(X,.395,.452,.38,.012,.03)
    card('sale1',x0+.82,.24,.452,.42,0,10)
    for q in range(2):      # wooden sleds, stood on end
        X=x0+2.02+q*.52
        with B.at(X,.52,.452,0,0,-9):
            oak((1.1,.85,.55)); [B.box(a*.115,0,.12,.085,.018,1.12,.004) for a in(-1.5,-.5,.5,1.5)]; [B.box(0,.022,z,.50,.02,.06) for z in(.22,.66,1.08)]; B.set((.62,.05,.04),.4)
            for s in(-1,1): B.beam((s*.20,.07,.02),(s*.20,.07,1.14),.016,.035); B.beam((s*.20,.07,1.14),(s*.20,-.06,1.28),.016,.035)
            B.beam((-.24,-.02,1.26),(.24,-.02,1.26),.03,.03)
    card('sale3',x0+2.28,.22,.452,.36,-5,10)
    px=x0+3.42; C_=((.62,.06,.04),(.05,.20,.42),(.78,.52,.05),(.08,.30,.16),(.74,.72,.66),(.70,.24,.05)); k=0
    for lv,n in enumerate((5,4,3,2)):
        for i in range(n): tin(px+(i-(n-1)/2)*.205,.50,.452+lv*.20,.092,.185,C_[k%6]); k+=1
    item('seam-tool-chest',x0+4.62,.52,.45,-10,.72,700); card('sale2',px,.20,.452,.30,6,10); item('kingdom-bucket',x0+4.05,.24,.45,0,.8,224)
    # the wall of tools on brown board
    bx,bw=3.6,4.9; B.set((.42,.28,.15),.8); B.box(bx,DEEP-.03,1.02,bw,.03,1.62); B.set((.16,.09,.05),.9); [B.box(bx-bw/2+.08+i*.12,DEEP-.047,1.08+j*.12,.014,.004,.014) for i in range(40) for j in range(13) if (i+j)%2==0] if False else None; y=DEEP-.075
    def hammer(X,Z): B.set((.52,.32,.14),.6); B.cyl((X,y,Z),(X,y,Z+.30),.014,seg=6); B.set(STEEL,.3); B.box(X,y,Z+.29,.12,.032,.035,.006); B.beam((X-.05,y,Z+.31),(X-.11,y,Z+.27),.026,.014)
    def saw(X,Z): B.set((.60,.62,.64),.25); B.poly([(X-.05,y,Z+.10),(X+.42,y,Z+.02),(X+.42,y,Z+.09),(X-.05,y,Z+.23)],toward=(X,-9,Z)); B.set((.48,.26,.10),.5); B.box(X-.11,y,Z+.08,.13,.026,.16,.02)
    def wrench(X,Z,s): B.set(STEEL,.3); B.box(X,y,Z+.03*s,.026*s,.012,.20*s); [B.lathe([(.016*s,-.008),(.032*s,-.008),(.032*s,.008),(.016*s,.008)],X,y,Z+q*s,10,'y') for q in(.02,.245)]
    def driver(X,Z,c): B.set(c,.4); B.cyl((X,y,Z+.14),(X,y,Z+.25),.017,seg=7); B.set(STEEL,.3); B.cyl((X,y,Z),(X,y,Z+.14),.005,seg=5)
    def pliers(X,Z,c): B.set(c,.4); [B.beam((X+q*.035,y,Z),(X+q*.010,y,Z+.13),.018,.016) for q in(-1,1)]; B.set(STEEL,.3); B.box(X,y,Z+.12,.036,.016,.07,.006)
    B.w='pic'
    for i in range(6): hammer(1.42+i*.20,2.14)
    for i in range(4): saw(2.86+i*.66,2.30 if i%2==0 else 2.22)
    for i in range(8): wrench(1.36+i*.12,1.76,.72+i*.07)
    for i in range(10): driver(2.50+i*.09,1.80,C_[i%6])
    for i in range(8): pliers(3.52+i*.13,1.80,C_[(i*2)%6])
    for i in range(5): B.set(C_[(i+1)%6],.5); B.lathe([(.05,-.02),(.10,-.02),(.10,.02),(.05,.02)],4.80+i*.25,y,1.92,12,'y')
    for i in range(16): B.set(C_[(i*5)%6],.6); B.box(1.32+i*.29,y,1.40,.15,.03,.20); B.set((.84,.82,.76),.7); B.box(1.32+i*.29,y-.017,1.46,.11,.004,.10)
    B.w=None; oak((.75,.58,.42)); B.box(bx,DEEP-.32,FLOOR+.86,bw,.58,.05,.01); B.set((.12,.20,.16),.6); B.box(bx,DEEP-.30,FLOOR,bw,.52,.86); B.w='pic'; [ (B.set((.20,.32,.26),.5),B.box(1.45+i*.61,DEEP-.565,FLOOR+.12+j*.24,.54,.02,.20),B.set(GOLD,.3),B.box(1.45+i*.61,DEEP-.58,FLOOR+.21+j*.24,.10,.02,.02)) for i in range(8) for j in range(3)]; B.w=None
    item('road-hand-plane',2.2,DEEP-.4,FLOOR+.91,70,1.3,400); item('kingdom-bucket',4.9,DEEP-.4,FLOOR+.91,0,.7,224); [tin(3.1+i*.21,DEEP-.36,FLOOR+.91,.085,.17,C_[i%6]) for i in range(6)]
    for i in range(2): item('shelf-of-paint',6.85+i*1.32,DEEP-.22,FLOOR,0,1.0,2400)
    B.set((.68,.44,.05),.5)      # a stepladder
    for s in(-1,1): B.beam((1.05+s*.22,1.35,FLOOR),(1.05+s*.15,1.75,FLOOR+1.7),.03,.06); B.beam((1.05+s*.22,2.15,FLOOR),(1.05+s*.15,1.78,FLOOR+1.7),.03,.04)
    [B.box(1.05,1.35+i*.062,FLOOR+.27*i,.42-.02*i,.09,.025) for i in range(1,7)]; oak((.8,.62,.45)); B.box(5.0,1.55,FLOOR+.42,1.4,.6,.03); B.set((.20,.32,.26),.6); [B.box(5.0+a*.6,1.55+b*.24,FLOOR,.05,.05,.42) for a in(-1,1) for b in(-1,1)]; [tin(4.5+i*.24,1.45,FLOOR+.45,.09,.18,C_[(i+2)%6]) for i in range(5)]; [pendant(x,1.6,2.1,(.10,.24,.18),.2,34) for x in(3.0,5.6)]
def barber(L,dx):
    room(L,(.66,.62,.54),('vc',(.3,.3,.3)),None,(.10,.16,.26)); a,b=.32,L-.32; q=.40
    B.w='pic'; B.lay=3
    for i in range(int((b-a)/q)+1):
        for j in range(int(DEEP/q)): B.set((.72,.70,.64) if (i+j)%2 else (.05,.07,.11),.3); X0=a+i*q; X1=min(b,X0+q); B.poly([(X0,j*q,FLOOR+.001),(X1,j*q,FLOOR+.001),(X1,(j+1)*q,FLOOR+.001),(X0,(j+1)*q,FLOOR+.001)],toward=(L/2,1,99)) if X1>X0+.01 else None
    B.w=B.lay=None; B.set((.10,.16,.26),.5); B.box(L/2,DEEP-.02,FLOOR,L-.68,.04,.90); x0=dx+.62; sill(L,.42,.45,oak,(.10,.16,.26),x0=x0)
    for i in range(3):      # chairs, each with its mirror and shelf
        X=3.35+i*1.62; item('barber-chair',X,1.55,FLOOR,(24,-16,30)[i],1.05,1300); B.set(GOLD,.4); B.box(X,DEEP-.035,1.25,.98,.04,1.22,.01); B.set((.50,.54,.55),.08); B.box(X,DEEP-.058,1.30,.88,.01,1.12); B.set((.64,.67,.66),.1); B.poly([(X-.40,DEEP-.065,1.55),(X-.10,DEEP-.065,2.36),(X+.12,DEEP-.065,2.36),(X-.40,DEEP-.065,1.32)],toward=(X,-9,1.8)); oak((.62,.42,.28)); B.box(X,DEEP-.18,1.08,1.30,.32,.05,.01); B.box(X,DEEP-.16,.62,1.1,.26,.42,.01)
        B.w='pic'
        for j,c in enumerate(((.05,.30,.50),(.62,.20,.05),(.10,.36,.20),(.70,.66,.56),(.35,.06,.10))): B.set(c,.2); B.lathe([(.028,0),(.03,.01),(.03,.10),(.010,.13),(.010,.16)],X-.45+j*.10,DEEP-.18,1.13,8)
        B.set((.80,.78,.74),.8); [B.box(X+.34,DEEP-.18,1.13+k*.035,.22,.16,.032,.01) for k in range(4)]; B.set((1,.88,.68),.5,mat='glow'); [B.lathe([(0,-.05),(.045,-.03),(.05,0),(.03,.03)],X+q_*.56,DEEP-.10,1.95,8) for q_ in(-1,1)]; lamp(X,DEEP-.9,2.6,.8,.1,9,tilt=20); B.w=None
    # the pole
    X=x0+.30; H=.80
    with only('geo'): B.cyl((X,.25,.565),(X,.25,1.365),.07,seg=14,caps=False)
    B.set(STEEL,.25); [B.lathe([(.05,0),(.095,.02),(.095,.09),(.075,.11)],X,.25,z,14) for z in(.46,1.36)]; B.w='pic'
    for i in range(24):
        for s in range(6): z0=.565+i*H/24; a0=(s/6+i/24*1.5)*math.tau; a1=a0+math.tau/6; da=1.5/24*math.tau; r=.07; B.set(((.70,.04,.04),(.86,.85,.82),(.05,.13,.42),(.86,.85,.82),(.70,.04,.04),(.86,.85,.82))[s],.2); B.poly([(X+r*math.cos(a0),.25+r*math.sin(a0),z0),(X+r*math.cos(a1),.25+r*math.sin(a1),z0),(X+r*math.cos(a1+da),.25+r*math.sin(a1+da),z0+H/24),(X+r*math.cos(a0+da),.25+r*math.sin(a0+da),z0+H/24)],away=(X,.25,z0+H/48),smooth=True)
    B.w=None; B.set((1,.92,.78),.4,mat='glow'); B.lathe([(.06,0),(.09,.05),(.07,.13),(0,.16)],X,.25,1.47,12)
    card('barber',x0+1.0,.30,.452,.46,5,8); item('snake-plant',L-.70,.24,.45,0,.8,400); 
    for i in range(6): B.set(((.05,.30,.50),(.62,.20,.05),(.10,.36,.20))[i%3],.2); B.lathe([(.034,0),(.036,.01),(.036,.13),(.012,.16),(.012,.20)],x0+2.1+i*.13,.22,.452,8)
    [item('cafe-dining-chair',.80,1.35+i*.62,FLOOR,90,.95,900) for i in range(3)]; B.lay=3; card('art1',.345,1.6,1.45,.6,90); card('art4',.345,2.45,1.45,.6,90); card('art2',2.35,DEEP-.045,1.55,.56); B.lay=None
def flowers(L,dx):
    room(L,(.52,.60,.48),('terrazzo',(1.05,1.02,.98)),('brick',(1.5,1.42,1.3)),(.70,.68,.60)); x0=dx+.62; sill(L,.80,.45,plank,(.70,.68,.60),x0=x0); step(5.0,.60,.45,4.0,.36,.22,(.36,.42,.32))
    def bunch(X,Y,Z,c,n=9,h=.34,r=.13,s=.035,pail=STEEL):
        B.set(pail,.4); B.lathe([(.075,0),(.105,.24),(.11,.24),(.10,.23),(0,.21)],X,Y,Z,12); 
        for i in range(n):
            a=i*2.4; q=r*math.sqrt((i+.5)/n); p=Vector((X+q*math.cos(a),Y+q*math.sin(a),Z+.24+h*(1-.35*(q/r)**2)*R.uniform(.72,1.))); B.set((.05,.16,.05),.7); B.w='pic'; B.beam((X+q*.4*math.cos(a),Y+q*.4*math.sin(a),Z+.2),p,.008,.008,caps=False); B.w=None; k=R.uniform(.82,1.12); B.set(tuple(v*k for v in c),.6); B.lathe([(0,-s*.5),(s*.75,-s*.2),(s,.25*s),(s*.62,s*.72),(0,s*.6)],*p,7)
            if i%2==0: B.set((.06,.20,.06),.7); w=Vector((-math.sin(a),math.cos(a),0))*.03; m=Vector((X+q*.8*math.cos(a),Y+q*.8*math.sin(a),Z+.24+h*.4)); o=Vector((math.cos(a),math.sin(a),.5))*.10; B.poly([m,m+o*.5+w,m+o,m+o*.5-w],toward=(X,-9,Z+2)); 
    def poinsettia(X,Y,Z,s=1.):
        B.set((.60,.10,.06),.6); B.lathe([(.055*s,0),(.085*s,.12*s),(.09*s,.12*s),(.08*s,.11*s),(0,.11*s)],X,Y,Z,10)
        for c,rr,z,n in(((.05,.17,.06),.19,.20,8),((.52,.02,.03),.17,.27,8),((.66,.04,.04),.10,.31,6)):
            for i in range(n): a=i/n*math.tau+z*9; d=Vector((math.cos(a),math.sin(a),0)); w=Vector((-d.y,d.x,0))*.045*s; q=Vector((X,Y,Z+z*s)); B.set(tuple(v*R.uniform(.8,1.15) for v in c),.6); B.poly([q,q+d*rr*.5*s+w+Vector((0,0,.03*s)),q+d*rr*s-Vector((0,0,.02*s)),q+d*rr*.5*s-w+Vector((0,0,.03*s))],toward=(X,Y-2,Z+5))
        B.set((.80,.60,.10),.6); B.lathe([(0,.0),(.022*s,.01),(0,.025)],X,Y,Z+.32*s,6)
    F=((.72,.05,.08),(.80,.62,.12),(.80,.76,.70),(.62,.20,.42),(.36,.16,.52),(.82,.34,.10))
    for i in range(6): poinsettia(3.05+i*.52,.24,.452,.95)
    for i in range(7): bunch(3.20+i*.56,.62,.672,F[i%6],10,.36,.14,.038,(.62,.64,.64) if i%2 else (.30,.42,.34))
    for i in range(4): bunch(1.0+i*.44,1.5,FLOOR,F[(i+2)%6],11,.42,.16,.04)
    item('shelf-of-plants',1.25,DEEP-.24,FLOOR,0,1.1,2600); item('shelf-of-vases',2.75,DEEP-.24,FLOOR,0,1.1,2000); item('shelf-of-plants',4.25,DEEP-.24,FLOOR,0,1.1,2600); [item('winter-wreath',5.55+i*.95,DEEP-.12,1.55+.2*(i%2),0,1.05,900) for i in range(2)]
    oak((.8,.66,.48)); B.box(5.6,1.95,FLOOR+.86,2.3,.62,.05,.01); B.set((.36,.42,.32),.6); B.box(5.6,1.95,FLOOR,2.2,.54,.86,.01); bunch(4.85,1.90,FLOOR+.91,F[2],10); bunch(5.35,1.95,FLOOR+.91,F[0],10); B.set((.55,.38,.20),.8); B.cyl((5.9,1.85,FLOOR+.99),(6.5,1.85,FLOOR+.99),.075,seg=12); item('snake-plant',7.05,1.35,FLOOR,0,1.35,500); card('flowers',6.95,.42,.672,.34,-6,6); pendant(3.4,1.7,2.15,(.36,.42,.32),.2,34); pendant(5.6,1.8,2.15,(.36,.42,.32),.2,34)
def shoes(L,dx):
    room(L,(.50,.42,.34),('plank',(1.0,.82,.62)),None,(.16,.10,.20)); x1=dx-.62; sill(L,.80,.45,oak,(.16,.12,.24),x1=x1); step(2.4,.60,.45,3.8,.36,.18,(.30,.17,.09)); step(2.4,.69,.63,3.8,.18,.16,(.30,.17,.09))
    def boot(X,Y,Z,rz,c,h=.27,s=1.):
        with B.at(X,Y,Z,rz,0,0,s): B.set((.05,.035,.025),.6); B.box(-.03,0,0,.27,.085,.02,.008); B.box(.075,0,.02,.07,.08,.02); B.set(c,.45); B.prism([(-.165,.02),(.11,.04),(.115,.12),(.10,h),(-.005,h),(-.015,.13),(-.10,.085),(-.16,.065)],-.042,.042,.014); B.set(tuple(v*.45 for v in c),.6); B.box(.048,0,h-.004,.09,.062,.008); B.set((.70,.60,.40),.7); B.w='pic'; [B.box(-.020-(.006*i),0,.12+i*.03,.012,.066,.006) for i in range(4)]; B.w=None
    CL=((.26,.10,.04),(.05,.035,.03),(.40,.20,.07),(.18,.04,.03),(.10,.12,.10))
    for i in range(5): X=.78+i*.62; c=CL[i]; boot(X,.26,.452,-14,c); boot(X+.05,.13,.452,-8,c)
    for i in range(6): item('leather-shoes',.80+i*.58,.52,.632,(-16,12)[i%2],.95,500)
    for i in range(7): c=CL[(i+2)%5]; boot(.72+i*.52,.68,.792,(-18,162)[i%2],c,.20,.86)
    for i in range(3): tin(4.42,.24+i*.02,.452+i*.042,.045,.038,((.12,.06,.03),(.03,.03,.03),(.36,.05,.03))[i])
    [tin(4.55,.22,.452+i*.042,.045,.038,((.36,.05,.03),(.12,.06,.03))[i%2]) for i in range(4)]; card('shoes',.86,.88,1.42,.62)
    B.set((.05,.05,.05),.6); [B.cyl((.86+q*.25,.89,2.02),(.86+q*.25,.89,CEIL),.004,seg=3,caps=False) for q in(-1,1)]
    # the bench where the work is done: a black sewing machine, lasts, a wheel
    oak((.7,.52,.36)); B.box(3.1,1.85,FLOOR+.80,3.0,.70,.06,.01); [B.box(3.1+a*1.4,1.85+b*.28,FLOOR,.08,.08,.80) for a in(-1,1) for b in(-1,1)]; B.box(3.1,1.85,FLOOR+.25,2.8,.5,.03)
    Z=FLOOR+.86; B.set((.02,.02,.022),.2); X=2.5; B.box(X,1.80,Z,.52,.20,.05,.012); B.box(X+.17,1.80,Z+.05,.11,.10,.26,.03); B.box(X-.03,1.80,Z+.25,.42,.085,.09,.03); B.box(X-.20,1.80,Z+.10,.06,.06,.17,.012); B.set(GOLD,.3); B.box(X,1.755,Z+.28,.22,.004,.03); B.box(X,1.698,Z+.018,.34,.004,.014); B.set(STEEL,.3); B.lathe([(.03,-.02),(.085,-.02),(.085,.02),(.03,.02)],X+.27,1.80,Z+.27,14,'x'); B.cyl((X-.20,1.80,Z+.05),(X-.20,1.80,Z+.12),.005,seg=5)
    for i in range(4): boot(3.15+i*.30,1.78,Z,(-20,10,170,-8)[i],CL[(i+1)%5],.24)
    for i in range(5): item('leather-shoes',2.0+i*.52,1.85,FLOOR+.28,i*20,.9,500)
    B.set((.30,.32,.33),.4); B.box(5.35,2.5,FLOOR,.62,.55,.95,.02); [ (B.set(c,.8),B.lathe([(0,-.05),(.15,-.05),(.15,.05),(0,.05)],5.15+i*.38,2.40,FLOOR+1.12,16,'x')) for i,c in enumerate(((.55,.42,.26),(.24,.20,.17)))]; B.set(STEEL,.3); B.cyl((5.0,2.40,FLOOR+1.12),(5.75,2.40,FLOOR+1.12),.02,seg=8)
    [item('shelf-of-shoes',1.15+i*1.36,DEEP-.22,FLOOR,0,1.05,2600) for i in range(3)]; item('seam-shoe-rack',7.6,DEEP-.23,FLOOR,0,1.0,1500); card('art4',5.45,DEEP-.045,1.65,.62); item('toy-wooden-chair',6.6,1.2,FLOOR,-20,1.0,300) if False else None; item('white-oak-chair',7.75,1.35,FLOOR,-28,.9,400); pendant(3.0,1.7,2.0,(.36,.16,.06),.2,40); pendant(6.3,1.7,2.1,(.36,.16,.06),.2,30)
FN={'Bakery':bakery,'Piano Lessons':piano,'Diner':diner,'Books':books,'Hardware':hardware,'Barber':barber,'Flowers':flowers,'Shoe Repair':shoes}
PANES=K('panes'); PANES.set((1,1,1),.1,mat='pane')
for n,x0,L,k in SHOPS:
    if ONLY and n not in ONLY: continue
    R.seed(k*17+3); B.shop=k; B.w=B.lay=None; dx=L/2+(L*.24 if k%2 else -L*.24)
    with B.at(x0,Y0): FN[n](L,dx)
    PANES.poly([(x0+.35,Y0+.02,.45),(x0+L-.35,Y0+.02,.45),(x0+L-.35,Y0+.02,2.75),(x0+.35,Y0+.02,2.75)],uv=[(0,0),(1,0),(1,1),(0,1)],toward=(x0,-99,1.6))
OB=[(o,s_,l,w) for o,s_,l,w in ITEMS]+[(k.build(merge=False),q[0],q[1],q[2]) for q,k in B.k.items()]; mats(); tri=lambda w:sum(sum(len(p.vertices)-2 for p in o.data.polygons) for o,_,_,w_ in OB if w_==w)
print('SHAPES photograph',tri('pic'),'page',tri('geo'),{l:sum(sum(len(p.vertices)-2 for p in o.data.polygons) for o,_,l_,w in OB if w=='geo' and l_==l) for l in range(4)},round(time.time()-T0,1),'s',flush=True)
sc.world.use_nodes=True; sc.world.node_tree.nodes['Background'].inputs[0].default_value=(.05,.06,.08,1); sc.world.node_tree.nodes['Background'].inputs[1].default_value=.4
exec(open(HERE+'/outside/w_shoot.py',encoding='utf8').read())
