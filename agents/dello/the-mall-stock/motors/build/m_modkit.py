# ModKit: Jaron's own building-set of loose industrial pieces (CC0). The shapes are his; the plain colours get real surfaces here.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from m_common import *
MK='C:/Users/lilli/AI-Shared/projects/accumulation-sort/clones/asset-pack-ue-threejs-blender-unity/exports/GLTF/SM_'
FONT=os.path.dirname(HERE)+'/src/barlow-condensed.ttf'
def label(txt,h,loc,rot=(90,0,0),mat='ink',align='CENTER',depth=.0,res=3,space=1.05):
    """flat lettering lying on a face; h = height of the capitals in metres"""
    c=bpy.data.curves.new('t','FONT'); c.body=txt; c.font=bpy.data.fonts.load(FONT,check_existing=True); c.size=h/.70; c.align_x=align; c.align_y='CENTER'; c.resolution_u=res; c.space_character=space; c.extrude=depth; o=bpy.data.objects.new('t',c); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=[math.radians(v) for v in rot]; bpy.context.view_layer.update()
    me=bpy.data.meshes.new_from_object(o); q=bpy.data.objects.new('label',me); q.matrix_world=o.matrix_world.copy(); bpy.context.scene.collection.objects.link(q); bpy.data.objects.remove(o); me.materials.clear(); me.materials.append(bpy.data.materials.get(mat)); return q
def concrete(name,col=(.36,.345,.32),grime=.45,gh=1.0,rough=.9,streak=.5,m=None):
    m=m or new_mat(name); n=N(m); sd=seed_of(name); a=n.noise(1.3,7,.62,seed=sd); b=n.noise(11,6,.7,seed=sd+2); c=n.mix(n.step(a,.28,.72),[v*.74 for v in col],[min(1,v*1.16) for v in col]); c=n.mix(n.math('MULTIPLY',n.step(b,.58,.72),.35),c,[v*.55 for v in col]); pore=n.noise(60,2,.5,seed=sd+5); c=n.mix(n.math('MULTIPLY',n.step(pore,.66,.72),.5),c,[v*.38 for v in col])
    st=n.noise(2.4,5,.62,stretch=(5,5,.4),seed=sd+9); c=n.mix(n.math('MULTIPLY',n.step(st,.52,.74),streak*.55),c,(.13,.115,.095)); e=n.edge(.02); c=n.mix(n.step(n.math('ADD',e,n.math('MULTIPLY',n.math('SUBTRACT',b,.5),.4)),.12,.34),c,[min(1,v*1.35) for v in col])
    g=n.math('MULTIPLY',n.math('MULTIPLY',n.math('SUBTRACT',1,n.step(n.axis(2),0,gh)),n.step(n.noise(2.8,5,.7,seed=sd+23),.28,.6)),grime); c=n.mix(g,c,(.085,.075,.05)); return n.done(c,rough,0)
def islands(o):
    """loose parts of a mesh as lists of face numbers"""
    me=o.data; par=list(range(len(me.vertices)))
    def f(a):
        while par[a]!=a: par[a]=par[par[a]]; a=par[a]
        return a
    key={}; 
    for v in me.vertices: k=tuple(round(c,4) for c in v.co); par[f(v.index)]=f(key.setdefault(k,v.index))
    for e in me.edges: par[f(e.vertices[0])]=f(e.vertices[1])
    G={}
    for p in me.polygons: G.setdefault(f(p.vertices[0]),[]).append(p.index)
    return list(G.values())
def grain(o,mat='roughwood',tint=(1.3,1.1,.85),tile=1.3,vary=.18,seed=3,only=None):
    """wood that runs the right way: every loose board gets its grain along its own long side, its own piece of the picture and a slightly different tone"""
    R=random.Random(seed); me=o.data; W=o.matrix_world
    while me.uv_layers: me.uv_layers.remove(me.uv_layers[0])
    uv=me.uv_layers.new(name='uv'); [me.color_attributes.remove(a) for a in list(me.color_attributes)]; ca=me.color_attributes.new('c','FLOAT_COLOR','CORNER'); m=bpy.data.materials.get(mat) or bpy.data.materials.new(mat)
    if only is None: me.materials.clear(); me.materials.append(m); mi=0
    else: me.materials.append(m); mi=len(me.materials)-1
    for F in islands(o):
        P=np.array([tuple(<email>[i].co) for f in F for i in me.polygons[f].vertices]); d=P.max(0)-P.min(0); L=int(np.argmax(d)); of=(R.random()*3,R.random()*3); k=1+R.uniform(-vary,vary); t=(*[min(2.5,c*k*(1+R.uniform(-.03,.03))) for c in tint],1)
        for f in F:
            p=me.polygons[f]
            if only and me.materials[p.material_index].name.split('.')[0] not in only: continue
            p.material_index=mi; n=(W.to_3x3()@p.normal); ax=int(np.argmax([abs(c) for c in n])); o_=[a for a in range(3) if a!=ax]; along=L if L in o_ else o_[0]; across=[a for a in o_ if a!=along][0]
            for li in p.loop_indices: co=<email>[me.loops[li].vertex_index].co; uv.data[li].uv=((co[across]+of[0])/tile,(co[along]+of[1])/tile); ca.data[li].color=t
    return o
def kit(name,**swap):
    """load a piece and give its named plain materials real surfaces"""
    obs=load(MK+name+'.glb'); bake_in(obs)
    painted('M_RustedIron',swap.get('drum',(.05,.13,.26)),.5,wear=.6,rust=swap.get('rust',.6),grime=.35,gh=.35,edge=.012,scale=2.2); painted('M_PaintedMetal',swap.get('paint',(.075,.17,.185)),.48,wear=.45,rust=.28,grime=.35,gh=.5,edge=.010,scale=1.5); bare('M_Steel',(.150,.160,.175),.40,.55,rust=.62,grime=.35,gh=.6,scale=1.0); concrete('M_Concrete')
    for o in obs:
        for m in list(o.data.materials):
            n=m.name.split('.')[0]; t=bpy.data.materials.get(n)
            if t and t!=m: o.data.materials[list(o.data.materials).index(m)]=t
        if any(m.name.startswith('M_Wood') for m in o.data.materials): grain(o)
    return obs
def fix_names():
    pass
def simple(name,view=(-.9,-1.5,.65),turn_=0,size=1024,sh=512,extra=None,ao=.55,ao_dist=.25,tm=3000,**sw):
    def f(id):
        obs=kit(name,**sw)
        if extra: obs+=extra()
        if turn_: turn(obs,turn_)
        rk_materials(); finish(id,obs,size=size,shelf=sh,view=view,ao=ao,ao_dist=ao_dist,tris_max=tm)
    return f
def ink(): return flat('ink',(.72,.70,.62),.6)
def crate_text():
    ink(); y=-.4805; return [label('MODKIT',.13,(0,y,.60)),label('04 / 24',.075,(0,y,.43)),label('THIS SIDE UP',.055,(0,y,.31))]
def ray_y(obs,x,z):
    from mathutils.bvhtree import BVHTree
    return min(h[0].y for h in (BVHTree.FromPolygons([tuple(<email>) for v in o.data.vertices],[tuple(p.vertices) for p in o.data.polygons]).ray_cast(Vector((x,-5,z)),Vector((0,1,0))) for o in obs) if h[0])
def put(obs,x=0,y=0,z=0,rz=0,sx=1):
    M_=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(rz),4,'Z')@Matrix.Scale(sx,4,(1,0,0)); [o.data.transform(M_) for o in obs]; bpy.context.view_layer.update(); return obs
def chunk(R,at,r,mat,flatten_=.75):
    """a lump of broken concrete"""
    bm=bmesh.new(); P=[Vector((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1))).normalized()*R.uniform(.75,1.05) for _ in range(16)]; [bm.verts.new((p.x*r*R.uniform(.9,1.2),p.y*r,p.z*r*flatten_)) for p in P]; bmesh.ops.convex_hull(bm,input=bm.verts); bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS'); me=bpy.data.meshes.new('chunk'); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new('chunk',me); bpy.context.scene.collection.objects.link(o); me.materials.append(bpy.data.materials[mat]); o.rotation_euler=(R.uniform(-.5,.5),R.uniform(-.5,.5),R.uniform(0,6.3)); o.location=at; bpy.context.view_layer.update(); bake_in([o]); lo,hi=bounds([o]); 
    if lo[2]<0: o.data.transform(Matrix.Translation((0,0,-lo[2])))
    return soften(o,r*.035,1,20)
def door(id):
    """the doorway wall, the frame and the door as one working set, door standing ajar"""
    w=kit('Wall_Doorway_4m'); f=put(kit('Doorframe'),2,.1); d=kit('Door_Panel'); put(d,.6,0); put(d,1.4,.02,0,-62); rk_materials(); finish(id,w+f+d,size=1024,shelf=512,view=(-.9,-1.5,.5),ao_dist=.3)
def hut(id):
    """floor, four different walls, pitched roof: what the loose pieces are for"""
    P=[]; P+=kit('Floor_4m'); P+=kit('Wall_Doorway_4m'); P+=put(kit('Doorframe'),2,.1); d=kit('Door_Panel'); put(d,.6,0); P+=put(d,1.4,.02,0,-68)
    P+=put(kit('Wall_Reinforced_4m'),4,4,0,180); P+=put(kit('Wall_Window_4m'),0,3.8,0,-90,.9); P+=put(kit('Wall_Window_4m'),4,.2,0,90,.9); P+=put(kit('Roof_Pitched_4m',paint=(.24,.055,.035)),0,0,3); painted('roof',(.23,.05,.032),.5,wear=.45,rust=.5,streak=.6,grime=0,dust=.35,pic=os.path.dirname(HERE)+'/src/corr.png',tile=1.3)
    for o in P[-1:]: o.data.materials.clear(); o.data.materials.append(bpy.data.materials['roof'])
    ink(); P.append(label('MODKIT',.20,(.72,-.012,2.55),mat='ink')); k=K('step'); k.mat='M_Concrete'; k.c=(1,1,1,1); k.box(2,-.42,-.2,1.6,.62,.10,.012); P.append(k.build()); rk_materials(); finish(id,P,size=2048,shelf=768,tris_max=9000,view=(-1.2,-1.5,.55),ao_dist=.5)
def drum_open(id):
    """an open drum with its lid leaning on it, rebuilt: the kit's own one is torn along its ribs"""
    red='drum'; painted(red,(.30,.050,.030),.5,wear=.6,rust=.75,grime=.35,gh=.35,edge=.012,scale=2.2); painted('inside',(.10,.055,.035),.8,.1,wear=.2,rust=.9,grime=0,dust=0); flat('oil',(.012,.010,.009),.08); k=K('drum'); k.c=(1,1,1,1); k.mat=red; r=.285; H=.90
    prof=[(0,0),(r-.012,0),(r,.012)]
    for z in (.24,.45,.66): prof+=[(r,z-.028),(r+.014,z-.010),(r+.014,z+.010),(r,z+.028)]
    k.lathe(prof+[(r,H-.02),(r+.012,H-.012),(r+.012,H+.004),(r-.008,H+.004)],seg=36); k.mat='inside'; k.lathe([(r-.008,H+.004),(r-.012,H-.03),(r-.012,.34)],seg=36); k.mat='oil'; k.lathe([(r-.012,.34),(0,.34)],seg=36); k.mat=red
    with k.at(-r-.135,-.10,.283,rz=12,ry=-72): k.lathe([(0,.004),(r-.035,.004),(r-.02,.018),(r+.006,.018),(r+.010,-.012),(r+.002,-.014),(r-.004,.006),(0,-.006)],seg=36); k.cyl((.16,.05,0),(.16,.05,.022),.030,seg=12)
    finish(id,[k.build()],size=1024,shelf=384,view=(-1.1,-1.3,1.0),ao_dist=.25)
def rubble(id):
    """a heap of broken concrete with bent bars sticking out"""
    concrete('M_Concrete'); bare('bar',(.16,.09,.06),.7,.3,rust=.8); R=random.Random(12); P=[]
    from mathutils.bvhtree import BVHTree
    V=[];F=[]
    for i in range(38):
        a=R.uniform(0,6.283); d=min(.62,abs(R.gauss(0,.27))); r=R.uniform(.10,.20)*(1-.5*d) if i<30 else R.uniform(.03,.06); d=d if i<30 else R.uniform(.45,.72); o=chunk(R,(0,0,2),r,'M_Concrete',R.uniform(.5,.85)); lo,hi=bounds([o]); x,y=math.cos(a)*d*1.1,math.sin(a)*d; top=0
        if V:
            t=BVHTree.FromPolygons(V,F); H=[t.ray_cast(Vector((x+dx*r,y+dy*r,5)),Vector((0,0,-1)))[0] for dx,dy in ((0,0),(.5,0),(-.5,0),(0,.5),(0,-.5))]; H=sorted(h.z for h in H if h); top=max(0,H[0]-.05) if len(H)>2 else 0
        o.data.transform(Matrix.Translation((x,y,top-lo[2]-.012))); n=len(V); V+=[tuple(v.co) for v in o.data.vertices]; F+=[tuple(n+q for q in p.vertices) for p in o.data.polygons]; P.append(o)
    k=K('bars'); k.mat='bar'; k.c=(1,1,1,1)
    for i in range(6): a=R.uniform(0,6.283); x,y=math.cos(a)*.18,math.sin(a)*.18; b=a+R.uniform(-.5,.5); k.tube([(x,y,.22),(x+math.cos(b)*.16,y+math.sin(b)*.16,.40+R.uniform(0,.06)),(x+math.cos(b+.6)*.27,y+math.sin(b+.6)*.27,.43+R.uniform(-.12,.10))],.009,5)
    rk_materials(); finish(id,P+[k.build()],size=1024,shelf=384,tris_max=2400,view=(-.9,-1.4,.6),ao=.7,ao_dist=.2)
def crate_broken(id):
    """a small crate that has been dropped: two boards snapped, the lid off, straw showing"""
    R=random.Random(5); k=K('crate'); S=.62; t=.022; W=lambda s=1:k.tex('roughwood',tuple(c*s*(1+R.uniform(-.12,.12)) for c in (1.35,1.12,.84)))
    def slab(x,y,z,sx,sy,sz): W(); k.box(x,y,z,sx,sy,sz,.004)
    for sx in (-1,1):
        for sy in (-1,1): slab(sx*(S/2-.03),sy*(S/2-.03),0,.055,.055,S)
    n=5; h=S/n
    def side(rz,skip=(),snap=()):
        with k.at(rz=rz):
            for i in range(n):
                if i in skip: continue
                z=i*h+.004
                if i in snap:
                    for sg,L in ((-1,.36),(1,.17)):
                        W(); x0=sg*S/2; x1=x0-sg*L*S/.62; J=[(x0,z),(x1,z+.01),(x1-sg*.05,z+h*.30),(x1+sg*.02,z+h*.45),(x1-sg*.075,z+h*.62),(x1+sg*.015,z+h*.8),(x1-sg*.02,z+h-.012),(x0,z+h-.012)]
                        with k.at(0,-S/2,0,rx=0): k.prism(J,-t/2,t/2)
                else: slab(0,-S/2,z,S+.004,t,h-.010)
    side(0,(3,),(2,)); side(90,(),()); side(180,(4,),()); side(270,(),(3,)); W(.7); k.box(0,0,.01,S-.06,S-.06,.02)
    k.tex('roughwood',(1.9,1.45,.62))
    for i in range(130): a=R.uniform(0,6.283); x,y=R.uniform(-.25,.25),R.uniform(-.25,.25); z=.30+.10*math.cos(x*5)*math.cos(y*5)+R.uniform(-.03,.03); L=R.uniform(.06,.14); d=Vector((math.cos(a),math.sin(a),R.uniform(-.25,.45)))*L; k.beam((x,y,z),Vector((x,y,z))+d,.007,.002,caps=False)
    k.tex('roughwood',(1.2,.92,.42)); k.box(0,0,.03,S-.07,S-.07,.25)
    with k.at(.44,-.10,.0,rz=8,ry=-68): 
        for i in range(5): slab(.31,(i-2)*.125,0,.62,.115,t)
        for x in (.10,.52): slab(x,0,t,.055,.60,.024)
    with k.at(-.18,-.52,0,rz=24): slab(0,0,.0,.30,.11,t)
    o=k.build(); rk_materials(); finish(id,[o],size=1024,shelf=384,view=(-.8,-1.5,.8),ao=.65,ao_dist=.2)
def crate_stack(id):
    """three of the small crates, stacked the way people really stack them"""
    P=kit('Crate_Small'); P+=put(kit('Crate_Small'),.70,.05,0,5); P+=put(kit('Crate_Small'),.30,.02,.62,-13); rk_materials(); finish(id,P,size=1024,shelf=512,view=(-.9,-1.5,.65),ao_dist=.25)
def sign():
    ink(); lo,hi=bounds([o for o in bpy.data.objects if o.type=='MESH' and 'Sign' in o.name and not o.hide_render]); SX=(lo[0]+hi[0])/2; FY=min(v.co.y for o in bpy.data.objects if o.type=='MESH' and 'Sign' in o.name for v in o.data.vertices if abs(v.co.x-SX)<.40 and .12<v.co.z<.43)-.003 if any(abs(v.co.x-SX)<.40 and .12<v.co.z<.43 for o in bpy.data.objects if o.type=='MESH' and 'Sign' in o.name for v in o.data.vertices) else ray_y([o for o in bpy.data.objects if o.type=='MESH' and 'Sign' in o.name],SX,.28)-.003; return [label('LOADING BAY 2',.115,(SX,FY,.335)),label('KEEP THE YELLOW LINES CLEAR',.042,(SX,FY,.19))]
if __name__=='__main__':
    shelf.PAINT[0]=24
    run({'modkit-barrel':simple('Barrel',size=1024,sh=384,tm=1800),'modkit-barrel-dented':simple('Barrel_Dented',sh=384,tm=2200,drum=(.55,.30,.02),rust=.5),'modkit-barrel-open':drum_open,
     'modkit-crate-small':simple('Crate_Small',sh=384),'modkit-crate-large':simple('Crate_Large',extra=crate_text,sh=512),'modkit-crate-broken':crate_broken,'modkit-crate-stack':crate_stack,
     'modkit-rubble':rubble,'modkit-debris':simple('Debris_Scatter',sh=384,view=(-.9,-1.4,.9)),'modkit-pipe':simple('Pipe_2m',sh=384),'modkit-hatch':simple('Floor_Hatch',sh=384,view=(-.9,-1.4,1.0)),'modkit-sign':simple('Sign_Wall',sh=512,extra=sign),'modkit-vent':simple('Vent_Wall',sh=384),
     'modkit-column':simple('Support_Column_3m',sh=512),'modkit-stairs':simple('Stairs_4m',sh=512),'modkit-wall-window':simple('Wall_Window_4m'),'modkit-wall-damaged':simple('Wall_Damaged_4m'),'modkit-wall-arch':simple('Wall_Arch_4m'),'modkit-wall-reinforced':simple('Wall_Reinforced_4m'),'modkit-wall-door':door,'modkit-hut':hut})
