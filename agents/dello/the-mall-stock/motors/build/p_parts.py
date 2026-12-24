# Second batch (12/23): Rustfall's tyre stack and pallet pile rebuilt, the plain ModKit parts, and The Road's cut tree top.
from m_trees import *
from m_modkit import simple,kit,put,painted,bare,concrete,rubber
from m_rust1 import go
shelf.PAINT[0]=24
SRC_=os.path.dirname(HERE)+'/src/'
def tyre(k,r,w,seg=26,lugs=15):
    """one worn tyre, axle upright: tread blocks, bulging sides, and a real hollow you can look into"""
    h=w/2; k.lathe([(r*.60,-h*.70),(r*.62,-h*.86),(r*.72,-h*1.0),(r*.86,-h*.98),(r*.955,-h*.80),(r*.965,h*.0),(r*.955,h*.80),(r*.86,h*.98),(r*.72,h*1.0),(r*.62,h*.86),(r*.60,h*.70),(r*.66,h*.66),(r*.88,h*.70),(r*.90,0),(r*.88,-h*.70),(r*.66,-h*.66),(r*.60,-h*.70)],seg=seg)
    for i in range(lugs):
        for s in (-1,1):
            with k.at(rz=(i+(.5 if s>0 else 0))/lugs*360):
                with k.at(r*.972,0,s*h*.47,rx=s*32): k.box(0,0,-h*.52,r*.060,r*.115,h*1.04,.006)
                with k.at(r*.930,0,s*h*.90,ry=s*-38): k.box(0,0,-h*.12,r*.045,r*.125,h*.24,.005)
def tyres(id):
    rubber('rub',(.034,.033,.032),grime=.55,gh=1.2); rubber('rub2',(.052,.049,.045),grime=.7,gh=1.4); painted('wht',(.46,.43,.37),.85,0,wear=.95,rust=.12,grime=.75,gh=2.0,base=(.055,.052,.050),edge=.022,scale=1.6); R=random.Random(7); L=[]; z=0; r,w=.47,.255
    for i in range(5):
        k=K('t%d'%i); k.c=(1,1,1,1); k.mat='wht' if i==3 else ('rub2' if i in (1,4) else 'rub'); q=1-.03*(i%3); tyre(k,r*q,w*q); o=k.build(); a=R.uniform(0,6.28); tilt=(0,1.0,-.8,1.4,3.2)[i]; o.data.transform(Matrix.Translation((math.cos(a)*(.045 if i else 0),math.sin(a)*(.045 if i else 0),z+w*q/2+(.022 if i==4 else 0)))@Matrix.Rotation(math.radians(tilt),4,'XY'[i%2])@Matrix.Rotation(R.uniform(0,6),4,'Z')); z+=w*q*.985; L.append(o)
    k=K('lean'); k.c=(1,1,1,1); k.mat='rub'; tyre(k,r*.98,w*.95); o=k.build(); lean=math.radians(72); o.data.transform(Matrix.Translation((-.74,-.10,.0))@Matrix.Rotation(math.radians(9),4,'Z')@Matrix.Rotation(lean,4,'Y')); o.data.transform(Matrix.Translation((0,0,-min(v.co.z for v in o.data.vertices)))); L.append(o)
    bpy.context.view_layer.update(); go(id,L,tm=9500,sh=512,view=(-.9,-1.4,.95),aod=.30)
def pallet_(k,R,gone=(),snap=(),dark=1.0):
    """one pallet, 1.2 by 1.0: seven top boards, three cross boards, nine blocks, three runners. Every board has its own grain and tone"""
    T=lambda s=1:(lambda v,w:k.tex('roughwood',(1.16*v,(1.08+w)*v,(.86+w*1.5)*v)))(s*dark*(1+R.uniform(-.17,.17)),R.uniform(-.03,.05)); j=lambda e=.004:R.uniform(-e,e)
    for y in (-.45,0,.45): T(.9); k.beam((-.60,y+j(),.011),(.60,y+j(),.011),.10,.020)
    for x in (-.53,0,.53):
        for y in (-.45,0,.45): T(.85); k.beam((x+j(),y-.05,.066),(x+j(),y+.05,.066),.130,.090)
        T(.95); k.beam((x,-.50,.121),(x,.50,.121),.10,.020)
    n=7
    for i in range(n):
        y=-.445+.89*i/(n-1); w=.110 if i not in (0,n-1) else .125
        if i in gone: continue
        if i in snap:
            T(); k.beam((-.60,y,.142),(.10,y,.142),w,.020); [k.beam((.09,y+q,.142),(.09+R.uniform(.05,.19),y+q+j(.006),.140-R.uniform(0,.012)),.022,.014) for q in (-.042,-.018,.008,.034)]; continue
        T(); k.beam((-.60+j(.008),y,.142+j(.001)),(.60+j(.008),y+j(.006),.142+j(.001)),w,.020)
        k.set((.10,.07,.05),.6,.5); [k.cyl((x+q,y+j(.01),.1520),(x+q,y+j(.01),.1532),.006,seg=6,caps=True) for x in (-.53,0,.53) for q in (-.025,.025)]
def pallets(id):
    R=random.Random(21); k=K('p')
    for i,(x,y,rz,g,s,d) in enumerate(((0,0,0,(),(),.80),(.02,-.015,3.5,(),(),.92),(-.03,.02,-5,(),(),1.0),(.015,-.01,7,(4,),(2,),1.10))):
        with k.at(x,y,i*.1525,rz=rz): pallet_(k,R,g,s,d)
    with k.at(-.02,-.70,.012,rz=0,rx=0):                                                                        # one more leaning on the pile
        with k.at(0,0,0,rx=66): 
            with k.at(0,.50,0,rz=0): pallet_(k,R,(),(),.95)
    k.tex('roughwood',(1.2,1.0,.75)); k.beam((.42,-1.12,.012),(.78,-.62,.012),.105,.020)                        # the board that came off
    o=k.build(); go(id,[o],tm=7000,sh=512,view=(-.9,-1.4,.75),aod=.18)
def part(name,mats={},**kw):
    """a loose building part; steel ones get paint, so a set of them reads as a set"""
    def extra():
        for m,fn in mats.items(): fn(bpy.data.materials[m])
        return []
    return simple(name,extra=extra if mats else None,**kw)
def square(o,gap=.0106):
    """the kit's bevels are a few millimetres wide on pieces 4 m long: too thin to get a pixel of the picture, they came out as black slits. Square them off."""
    me=o.data; A=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',A); A=A.reshape(-1,3)
    for a in range(3):
        u=np.unique(A[:,a].round(5)); g=np.split(u,np.where(np.diff(u)>gap)[0]+1)
        for i,c in enumerate(g):
            if c[-1]-c[0]>.030: continue                      # not a bevel
            m=(A[:,a]>c[0]-1e-4)&(A[:,a]<c[-1]+1e-4); A[m,a]=c[0] if i==0 else c[-1] if i==len(g)-1 else (c[0]+c[-1])/2
    me.vertices.foreach_set('co',A.ravel()); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0005); bmesh.ops.dissolve_degenerate(bm,edges=bm.edges,dist=.0005); bmesh.ops.dissolve_limit(bm,angle_limit=math.radians(.5),verts=bm.verts,edges=bm.edges); bmesh.ops.triangulate(bm,faces=bm.faces); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); [setattr(f,'smooth',False) for f in bm.faces]; bm.to_mesh(me); bm.free(); act(o)
    if me.has_custom_normals: bpy.ops.mesh.customdata_custom_splitnormals_clear()
def pad(name,view=(-.9,-1.5,.9),**kw):
    def f(id):
        obs=kit(name); [square(o) for o in obs]; print('NOTE squared',id,sum(tris(o) for o in obs)); rk_materials(); finish(id,obs,size=kw.get('size',2048),shelf=512,view=view,ao=.55,ao_dist=.25,tris_max=3000)
    return f
def surf(fn):
    """swap a surface after loading: wipe the node tree and paint again"""
    def g(m): m.use_nodes=True; m.node_tree.nodes.clear(); m.node_tree.nodes.new('ShaderNodeOutputMaterial'); m.node_tree.nodes.new('ShaderNodeBsdfPrincipled'); fn(m)
    return g
def fall(o,tile=1):
    """a flat map for every slope with its long way straight down the fall line, so ribs run the way the rain does"""
    me=o.data
    while me.uv_layers: me.uv_layers.remove(me.uv_layers[0])
    uv=me.uv_layers.new(name='uv')
    for p in me.polygons:
        n=p.normal; h=Vector((0,0,1)).cross(n); h=Vector((1,0,0)) if h.length<.05 else h.normalized(); v=n.cross(h)
        for li in p.loop_indices: c=me.vertices[me.loops[li].vertex_index].co; uv.data[li].uv=(c.dot(h)/tile,c.dot(v)/tile)
class flatmap:
    """while this is on, pictures follow the object's own map instead of being thrown at it from the sides"""
    def __enter__(s):
        s.old=N.pic
        def pic(n,name,tile,tint=(1,1,1)): t=n.new('TexImage'); t.image=bpy.data.images.load(name if ':' in name else TEXDIR+name+'.webp',check_existing=True); u=n.new('UVMap'); u.uv_map='uv'; n.put(t.inputs[0],u.outputs[0]); return n.mix(1,t.outputs[0],tint,'MULTIPLY')
        N.pic=pic
    def __exit__(s,*a): N.pic=s.old
def roofed(name,view=(-1.2,-1.5,.75),**kw):
    """roof pieces: ribbed steel in the hut's red, ribs running down every slope"""
    def f(id):
        obs=kit(name)
        with flatmap(): painted('roof',(.23,.05,.032),.5,wear=.45,rust=.5,streak=.6,grime=0,dust=.35,pic=SRC_+'corr.png',tile=1)
        for o in obs: o.data.materials.clear(); o.data.materials.append(bpy.data.materials['roof']); fall(o,1.3)
        rk_materials(); finish(id,obs,size=kw.get('size',2048),shelf=512,view=view,ao=.55,ao_dist=.3,tris_max=3000)
    return f
def coloured(name,col,mat,rust=.4,**kw):
    def f(id):
        obs=kit(name); painted('own',col,.46,wear=.5,rust=rust,grime=.35,gh=.6,edge=.012,scale=1.4)
        for o in obs:
            for i,m in enumerate(o.data.materials):
                if m.name.split('.')[0]==mat: o.data.materials[i]=bpy.data.materials['own']
        rk_materials(); finish(id,obs,size=1024,shelf=512,ao=.55,ao_dist=.2,tris_max=3000,view=kw.get('view',(-.9,-1.5,.65)))
    return f
def crown(id):
    """the top of a felled white oak, lying on its lower limbs where it was cut off; a model, 1/12 like the mall's other oaks"""
    o=rd('crown',f='trees')[0]; bake_in([o]); q=split_mat(o,['twigs']); q.name='twigs'
    base=[v.co for v in o.data.vertices if v.co.z<.35]; cx,cy=sum(p.x for p in base)/len(base),sum(p.y for p in base)/len(base); r=max(math.hypot(p.x-cx,p.y-cy) for p in base); print('NOTE butt',round(cx,2),round(cy,2),round(r,2))
    k=K('cut'); k.tex('logend',(1.25,1.10,.88)); z=min(p.z for p in base)-.004; n=20; k.poly([(cx+math.cos(i/n*math.tau)*r*.985,cy+math.sin(i/n*math.tau)*r*.985,z) for i in range(n)],uv=[(.5+.47*math.cos(i/n*math.tau),.5+.47*math.sin(i/n*math.tau)) for i in range(n)],toward=(cx,cy,-99)); c=k.build()
    M=Matrix.Rotation(math.radians(-14),4,'Z')@Matrix.Rotation(math.radians(float(os.environ.get('LAY','-80'))),4,'X')@Matrix.Rotation(math.radians(35),4,'Z')
    for ob in (o,q,c): ob.data.transform(M)
    # it settles: the limbs underneath are pressed flat to the ground instead of going through it
    lo=min(v.co.z for v in c.data.vertices); floor_=lo-1.15; R=random.Random(4)
    for ob in (o,q):
        for v in ob.data.vertices:
            d=floor_+.9-v.co.z
            if d>0: v.co.z=floor_+.9*math.exp(-d/.9)+R.uniform(0,.05)
    rk_materials(boost={'oak':(1.62,1.58,1.5),'bark':(1.25,1.2,1.12)}); finish_cards(id,[o,c],{'twigs':[q]},{'twigs':(TW,None,(0,.5,.5,1),(1.15,1.05,1.0))},scale=1/12,view=(-1.0,1.3,.75) if 0 else (-.8,-1.5,.75))
if __name__=='__main__':
    YEL=(.55,.32,.02); GRN=(.075,.17,.185); ORG=(.42,.11,.02)
    run({'rustfall-tyre-stack':tyres,'rustfall-pallets':pallets,'road-cut-crown':crown,
     'modkit-wall-damaged':pad('Wall_Damaged_4m',view=(-.9,-1.5,.65)),'modkit-wall-reinforced':pad('Wall_Reinforced_4m',view=(-.9,-1.5,.65)),'modkit-wall-straight':pad('Wall_Straight_4m',view=(-.9,-1.5,.65)),'modkit-wall-corner':pad('Wall_Corner_4m',view=(1.1,-1.5,.75)),'modkit-wall-half':pad('Wall_Half_2m',view=(-.9,-1.5,.65)),'modkit-railing':coloured('Railing_4m',YEL,'M_Steel'),'modkit-beam':coloured('Beam_4m',ORG,'M_Steel',.55),'modkit-pillar':coloured('Pillar_3m',GRN,'M_Steel'),
     'modkit-parapet':pad('Parapet_4m',view=(-.9,-1.5,.65)),'modkit-floor':pad('Floor_4m'),'modkit-ceiling':pad('Ceiling_4m'),'modkit-pallet':simple('Pallet',view=(-.9,-1.4,.9),sh=384),
     'modkit-roof-flat':pad('Roof_Flat_4m'),'modkit-roof-pitched':roofed('Roof_Pitched_4m'),'modkit-roof-corner':roofed('Roof_Corner_4m'),'modkit-roof-valley':roofed('Roof_Valley_4m',view=(-1.2,-1.5,1.1)),'modkit-roof-ridge':coloured('Roof_Ridge_4m',(.23,.05,.032),'M_PaintedMetal'),'modkit-roof-trim':coloured('Roof_Trim_4m',(.23,.05,.032),'M_PaintedMetal')})
