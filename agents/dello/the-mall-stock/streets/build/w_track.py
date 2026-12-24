# Last Light Garage (track) and Seasons (holiday)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from w_common import *
def only(f,name):
    A=load(S+f+'.glb'); top=[o for o in bpy.context.scene.objects if o.name.split('.')[0]==name][0]; obs=family(top)
    for o in A:
        if o not in obs: bpy.data.objects.remove(o)
    for o in obs:
        for md in list(o.modifiers): o.modifiers.remove(md)
    return flatten(obs)
def team(obs,c1=(.55,.02,.02),c2=(.82,.84,.86)):
    """the game paints these three names at run time: team colour, second colour, and the fixed colours"""
    seen=set()
    for o in obs:
        vc=o.data.color_attributes[0].name if len(o.data.color_attributes) else None
        for m in o.data.materials:
            if m.name in seen: continue
            seen.add(m.name); n=m.name.split('.')[0]; m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); out=nt.nodes.new('ShaderNodeOutputMaterial'); b=nt.nodes.new('ShaderNodeBsdfPrincipled'); nt.links.new(b.outputs[0],out.inputs[0]); b.inputs['Roughness'].default_value=.45
            col={'tint':c1,'tint2':c2,'fixed':(1,1,1)}.get(n,(1,1,1))
            if vc:
                v=nt.nodes.new('ShaderNodeVertexColor'); v.layer_name=vc; x=nt.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; nt.links.new(v.outputs[0],x.inputs[6]); x.inputs[7].default_value=(*col,1); nt.links.new(x.outputs[2],b.inputs['Base Color'])
            else: b.inputs['Base Color'].default_value=(*col,1)
def pit(name,f='people',**kw):
    def g(id):
        obs=only(f,name); team(obs); finish(id,obs,**kw)
    return g
def wheel(id):
    A=load(S+'coupe.glb'); top=bpy.data.objects['wheel_fl']; obs=family(top)
    for o in A:
        if o not in obs: bpy.data.objects.remove(o)
    flatten(obs); finish(id,obs,size=1024,tris_max=4000,view=(-1.6,-.9,.45),ao_dist=.15)
def stack(id):
    """four tyres off the Last Light coupe, stacked"""
    A=load(S+'coupe.glb'); obs=family(bpy.data.objects['wheel_fl']); src=[o for o in obs if o.name.startswith('wheel_fl')]; flatten(obs)
    t=src[0]; names=[m.name.split('.')[0] for m in t.data.materials]; bm=bmesh.new(); bm.from_mesh(t.data)
    bmesh.ops.delete(bm,geom=[f for f in bm.faces if names[f.material_index]!='rubber'],context='FACES'); bm.to_mesh(t.data); bm.free()
    for o in A:
        if o!=t: bpy.data.objects.remove(o)
    t.data.transform(t.matrix_world); t.matrix_world=Matrix.Identity(4)
    P=np.array([v.co[:] for v in t.data.vertices]); t.data.transform(Matrix.Translation(-Vector((P.max(0)+P.min(0))/2))); t.data.transform(Matrix.Rotation(math.radians(90),4,'Y'))
    w=float(P[:,0].max()-P[:,0].min()); out=[t]
    for i,(dx,dy,a) in enumerate(((0,0,0),(.012,-.008,25),(-.01,.01,55),(.006,.004,80))):
        o=t if i==0 else t.copy()
        if i: o.data=t.data; bpy.context.scene.collection.objects.link(o); out.append(o)
        o.location=(dx,dy,w/2+i*(w+.004)); o.rotation_euler.z=math.radians(a)
    bpy.context.view_layer.update(); finish(id,out,size=512,tris_max=4000,view=(-.9,-1.5,.8),ao_dist=.2)
def net(id):
    """the catching net: the same hoop and handle, with the netting drawn as real cords so you can see through it"""
    obs=only('models','net'); o=obs[0]; names=[m.name.split('.')[0] for m in o.data.materials]; bm=bmesh.new(); bm.from_mesh(o.data)
    nf=[f for f in bm.faces if names[f.material_index]=='netting']; P=np.array([tuple(<email>) for f in nf for v in f.verts])
    bmesh.ops.delete(bm,geom=nf,context='FACES'); bm.to_mesh(o.data); bm.free()
    lo,hi=P.min(0),P.max(0); c=(lo+hi)/2; top=hi[2]; dep=hi[2]-lo[2]; rx,ry=(hi[0]-lo[0])/2,(hi[1]-lo[1])/2
    k=K('cords'); k.set((.05,.05,.052),.8); n,m=16,6
    def Q(a,t): r=math.cos(t*math.pi/2*.93); return (c[0]+rx*r*math.cos(a),c[1]+ry*r*math.sin(a),top-dep*math.sin(t*math.pi/2))
    for i in range(n):
        for s in (1,-1): k.tube([Q(i/n*math.tau+s*j/m*1.1,j/m) for j in range(m+1)],.0035,3)
    k.tube([Q(i/n*math.tau,1) for i in range(n+1)],.0035,4)
    t=k.build(); rk_materials(); finish(id,[o,t],size=1024,view=(-1.1,-1.4,.8),ao_dist=.05,ao=.2)
def can(id):
    """the pit crew's fuel churn, with its corners rounded and a band and cap"""
    obs=only('people','fuel_can'); team(obs)
    for o in obs:
        bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0005); bmesh.ops.bevel(bm,geom=bm.edges[:],offset=.018,segments=3,affect='EDGES',profile=.5,clamp_overlap=True); bm.to_mesh(o.data); bm.free()
        for p in o.data.polygons: p.use_smooth=False
    finish(id,obs,size=512,view=(-1.4,-1.0,.5),ao_dist=.12)
def cone(id):
    k=K('cone'); k.set((.03,.03,.03),.8); k.box(0,0,0,.38,.38,.035,.012)
    def R(z): return .135-(.135-.028)*(z-.035)/.66
    for a,b,white in ((.035,.25,0),(.25,.37,1),(.37,.46,0),(.46,.54,1),(.54,.695,0)):
        k.set((.85,.86,.86) if white else (.95,.17,.008),.3 if white else .45); k.lathe([(R(a),a),(R(b),b)],seg=28)
    k.set((.95,.17,.008),.45); k.lathe([(R(.695),.695),(.022,.71),(.014,.70),(.012,.66)],seg=28)
    o=k.build(); rk_materials(); finish(id,[o],size=512,ao_dist=.1,view=(-.9,-1.5,.6))
def turkey(id):
    obs=load(S+'turkey.glb'); flatten(obs); finish(id,obs,size=1024,shelf=384,tris_max=5000,view=(-1.5,-.95,.4),ao_dist=.08,ao=.35)
def model(name,**kw):
    def g(id):
        obs=only('models',name); finish(id,obs,**kw)
    return g
def bale(id):
    obs=only('models','tractor_wagon'); w=next(o for o in obs if any(m.name.startswith('straw') for m in o.data.materials))
    bm=bmesh.new(); bm.from_mesh(w.data); names=[m.name.split('.')[0] for m in w.data.materials]; straw={i for i,n in enumerate(names) if n in('straw','straw_end','twine','straw_loose')}
    bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.material_index not in straw],context='FACES'); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0005); bm.verts.ensure_lookup_table()
    seen=set(); isl=[]
    for v in bm.verts:
        if v in seen: continue
        st=[v]; seen.add(v); g=[]
        while st:
            a=st.pop(); g.append(a)
            for e in a.link_edges:
                b=e.other_vert(a)
                if b not in seen: seen.add(b); st.append(b)
        P=np.array([tuple(q.co) for q in g]); isl.append((g,P.min(0),P.max(0)))
    big=[i for i in isl if (i[2]-i[1]).max()>.7 and np.sort(i[2]-i[1])[0]>.25]
    print('BALES',len(isl),len(big),[tuple(np.round(i[2]-i[1],2)) for i in big[:6]])
    g,lo,hi=max(big,key=lambda i:(i[2][2],-i[1][0]-i[1][1]))       # one from the top row
    lo,hi=lo-.035,hi+.035; keep=set(g)
    for gg,l,h in isl:
        c=(l+h)/2
        if (c>=lo).all() and (c<=hi).all() and (h-l).max()<1.5: keep|=set(gg)
    bmesh.ops.delete(bm,geom=[v for v in bm.verts if v not in keep],context='VERTS'); bm.to_mesh(w.data); bm.free()
    for o in obs:
        if o!=w: bpy.data.objects.remove(o)
    finish(id,[w],size=1024,view=(-1.2,-1.35,.75),ao_dist=.15)
run({'track-fuel-can':can,
 'track-wheel-gun':pit('prop_gun','crew_rig',size=512,view=(-1.6,-.6,.5),ao_dist=.06),
 'track-tyre-stack':stack,
 'track-jack':pit('jack',size=512,view=(-1.6,-.6,.7),ao_dist=.15),
 'track-pit-cart':pit('pit_cart',size=1024,view=(-1.2,-1.3,.55)),
 'track-wheel':wheel,'track-cone':cone,
 'holiday-turkey':turkey,'holiday-pumpkin':model('pumpkin',size=1024,view=(-.9,-1.5,.7),ao_dist=.1),
 'holiday-hay-bale':bale,'holiday-log':model('log',size=1024,view=(-1.3,-1.1,.7),ao_dist=.2),
 'holiday-turkey-net':net,
 'holiday-farm-dog':model('dog',size=1024,tris_max=4000,view=(-1.5,-.9,.45),ao_dist=.1)})
