# shared bits for the "ships" aisle
import sys,os,time,math,json; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
os.environ.setdefault('MALL_TMP','C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/ware_ships')
from shelf import *; from shelf import _py; from w_common import flatten,join,centre_of,run
from mathutils.bvhtree import BVHTree
SRC=os.path.dirname(HERE)+'/src/'; FONT=os.path.join(bpy.utils.resource_path('LOCAL'),'datafiles','fonts','Inter.woff2')
def mat(name,color,rough=.5,metal=0,glow=0,img=None):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*color,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if glow: b.inputs['Emission Color'].default_value=(*color,1); b.inputs['Emission Strength'].default_value=glow
    if img: t=m.node_tree.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(img,check_existing=True) if isinstance(img,str) else img; m.node_tree.links.new(t.outputs[0],b.inputs['Base Color'])
    return m
def bounds(obs):
    bpy.context.view_layer.update(); P=np.concatenate([np.array([tuple(<email>) for v in o.data.vertices]) for o in obs if len(o.data.vertices)]); return Vector(P.min(0)),Vector(P.max(0))
def prin(m): return next((n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None) if m and m.node_tree else None
def setm(m,color=None,rough=None,metal=None,glow=None,cut=True):
    b=prin(m); 
    for k,v in (('Base Color',color and (*color,1)),('Roughness',rough),('Metallic',metal),('Emission Strength',glow)):
        if v is None: continue
        if cut: [m.node_tree.links.remove(l) for l in list(b.inputs[k].links)]
        b.inputs[k].default_value=v
def seethrough(m): b=prin(m); return b is not None and not b.inputs['Alpha'].links and b.inputs['Alpha'].default_value<.97
def bring(name,turn=180,glass=(.018,.026,.034),drop=(),path=None,weld=2e-4,flip=True):
    """a grabbed .glb: glass made dark and solid, flames dropped, pieces welded, turned so its front looks to -Y"""
    A=load(path or SRC+name+'.glb'); flatten(A,Matrix.Rotation(math.radians(turn),4,'Z')); out=[]
    for o in A:
        o.data=o.data.copy() if o.data.users>1 else o.data; o.data.transform(o.matrix_world); o.matrix_world=Matrix.Identity(4); ms=[m for m in o.data.materials if m]
        if any(d in o.name for d in drop): bpy.data.objects.remove(o); continue
        for m in ms:
            if seethrough(m): setm(m,glass,.07,.35,0); prin(m).inputs['Alpha'].default_value=1
        bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=weld); bmesh.ops.dissolve_degenerate(bm,edges=bm.edges,dist=1e-6); bm.to_mesh(o.data); bm.free()
        soft(o); out.append(o)
    bpy.context.view_layer.update(); return out
def soft(o,deg=38):
    me=o.data
    if me.has_custom_normals: act(o); bpy.ops.mesh.customdata_custom_splitnormals_clear()
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.set_sharp_from_angle(angle=math.radians(deg)); me.update()
def move(obs,M):
    for o in obs: o.data.transform(M); o.data.update()
def size_to(obs,k):
    lo,hi=bounds(obs); c=(lo+hi)/2; move(obs,Matrix.Scale(k,4)@Matrix.Translation((-c.x,-c.y,-lo.z))); return bounds(obs)
LOST=[]     # faces the first, coarser test would have thrown away by mistake: (share of the thing's size, part, where)
def cull(obs,rays=72,keep=()):
    """throw away faces nobody can ever see from outside (inside of the hull, sunk box sides)"""
    bpy.context.view_layer.update(); V=[]; F=[]; own=[]
    for i,o in enumerate(obs):
        b=len(V); V+=[tuple(<email>) for v in o.data.vertices]
        for p in o.data.polygons: F.append([b+v for v in p.vertices]); own.append((i,p.index))
    T=BVHTree.FromPolygons(V,F); lo=np.array(V).min(0); hi=np.array(V).max(0); R=float(np.linalg.norm(hi-lo)); g=(1+5**.5)/2; D=[]
    for k in range(rays*2): z=1-(2*k+1)/(rays*2); r=math.sqrt(1-z*z); a=math.tau*k/g; D.append(Vector((r*math.cos(a),r*math.sin(a),z)))
    dead=[set() for _ in obs]; turn=[set() for _ in obs]; e=R*2e-5; n0=len(F)
    for (i,pi),f in zip(own,F):
        if obs[i].name in keep: continue
        P=[Vector(V[v]) for v in f]; c=sum(P,Vector())/len(P); n=sum(((P[j]-P[0]).cross(P[j+1]-P[0]) for j in range(1,len(P)-1)),Vector())
        if n.length<1e-14: dead[i].add(pi); continue
        n.normalize(); seen=False
        a=sum(1 for d in D if d.dot(n)>=.08 and T.ray_cast(c+n*e,d,R*2)[0] is None); b=sum(1 for d in D if d.dot(n)<=-.08 and T.ray_cast(c-n*e,d,R*2)[0] is None)   # some pieces were built inside out: look from both sides
        if b>2*a: turn[i].add(pi)
        if a or b: continue
        old=False
        for h,q in enumerate([c]+[c.lerp(p,.8) for p in P]+[c.lerp(p,t) for t in(.3,.55,.95) for p in P]+[c.lerp((p+r)/2,t) for t in(.9,.45) for p,r in zip(P,P[1:]+P[:1])]):   # many spots: a strap may cover the middle of a long face
            for d in D:
                if abs(d.dot(n))<.08: continue
                if T.ray_cast(q+n*(e if d.dot(n)>0 else -e),d,R*2)[0] is None: seen=True; break
            if seen: break
        if seen and h>len(P): ar=n.dot(sum(((P[j]-P[0]).cross(P[j+1]-P[0]) for j in range(1,len(P)-1)),Vector()))/2; LOST.append((round(ar/R/R*1e4,2),obs[i].name,[round(v,3) for v in c]))
        if not seen: dead[i].add(pi)
    k=0
    for o,x,t in zip(obs,dead,turn):
        if x or t: bm=bmesh.new(); bm.from_mesh(o.data); bm.faces.ensure_lookup_table(); [bm.faces[i].normal_flip() for i in t if i not in x]; bmesh.ops.delete(bm,geom=[bm.faces[i] for i in x],context='FACES'); bm.to_mesh(o.data); bm.free(); k+=len(x)
    print('CULL',n0,'faces, hidden',k,'turned',sum(map(len,turn)),'left tris',sum(tris(o) for o in obs)); return [o for o in obs if len(o.data.polygons)]
def lean(obs,to,ang=.02):
    """flatten split faces lying in one plane, then thin out evenly if still too heavy"""
    n=sum(tris(o) for o in obs)
    if n<=to: return obs
    for o in obs:
        bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.dissolve_limit(bm,angle_limit=ang,verts=bm.verts,edges=bm.edges,delimit={'MATERIAL','UV','SHARP'}); bm.to_mesh(o.data); bm.free()
    m=sum(tris(o) for o in obs); print('LEAN flat',n,'->',m)
    if m>to:
        for o in obs:
            if tris(o)<60: continue
            act(o); d=o.modifiers.new('d','DECIMATE'); d.ratio=max(.3,to/m); bpy.ops.object.modifier_apply(modifier='d')
        print('LEAN thin ->',sum(tris(o) for o in obs))
    [soft(o) for o in obs]; return obs
def words(text,size,M,material,name='letters',align='CENTER',res=2,bold=True,wide=None,dot=None):
    """flat letters as real shapes: they stay sharp however small the picture is. In their own space: x right, y up, facing +z; M places them"""
    c=bpy.data.curves.new('t','FONT'); c.body=text; c.size=size; c.align_x=align; c.align_y='CENTER'; c.resolution_u=res; c.space_line=1.05
    try: c.font=bpy.data.fonts.load(FONT,check_existing=True)
    except Exception as e: print('font',e)
    if bold: c.offset=size*.012
    o=bpy.data.objects.new('t',c); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o)
    if wide:
        x=[v.co.x for v in me.vertices]; w=max(x)-min(x)
        if w>wide: me.transform(Matrix.Scale(wide/w,4))
    # first face = the patch every letter takes its colour from; it lies hidden just behind the first letter's middle, or shows as a dot
    X=[v.co.x for v in me.vertices]; Y=[v.co.y for v in me.vertices]; h=size*.7; bm=bmesh.new(); d=dot or (min(X)-size*.62 if align!='RIGHT' else max(X)+size*.30); vs=[bm.verts.new((d+a*size*.36,-size*.18+b*size*.36,0)) for a,b in((0,0),(1,0),(1,1),(0,1))]; bm.faces.new(vs); bm.from_mesh(me); me2=bpy.data.meshes.new('t'); bm.to_mesh(me2); bm.free(); me=me2
    me.transform(M); q=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(q); me.materials.clear(); me.materials.append(material); me.uv_layers.new(name='uv') if not me.uv_layers else None; bpy.context.view_layer.update(); return q
def side(x,y,z,face):
    """place words on an upright side: face '-y','+y','-x','+x'"""
    return Matrix.Translation((x,y,z))@{'-y':Matrix.Identity(4),'+y':Matrix.Rotation(math.pi,4,'Z'),'-x':Matrix.Rotation(-math.pi/2,4,'Z'),'+x':Matrix.Rotation(math.pi/2,4,'Z')}[face]@Matrix.Rotation(math.pi/2,4,'X')
def stand(obs,title,sub,lift=.16,posts=(-.24,.24),foot=(.6,.42),h=.085,edge=True):
    """walnut foot, two brushed posts up to the belly, the name in brass letters on both long sides. Moves obs up; returns the stand's pieces"""
    lo,hi=bounds(obs); L=hi.y-lo.y; W=hi.x-lo.x; fl=L*foot[0]; fw=max(.16,min(W*foot[1],.52)); base=h+lift; move(obs,Matrix.Translation((0,0,base-lo.z))); k=K('stand')
    k.tex('oak',(.30,.19,.125)); k.box(0,0,0,fw,fl,h,.009); k.set((.045,.043,.04),.45); k.box(0,0,h-.002,fw*.86,fl*.95,.006,.002)
    bpy.context.view_layer.update(); V=[];F=[]
    for o in obs: b=len(V); V+=[tuple(<email>) for v in o.data.vertices]; F+=[[b+i for i in p.vertices] for p in o.data.polygons]
    T=BVHTree.FromPolygons(V,F); k.set((.60,.61,.63),.27,1)
    for p in posts:
        y=p*L; hit=min((T.ray_cast(Vector((dx,y+dy,h)),Vector((0,0,1)))[0] or Vector((0,0,9))).z for dx in(0,) for dy in(0,)); z=hit if hit<8 else base+.05; r=.011+.002*L; k.cyl((0,y,h),(0,y,z+.012),r,seg=14); k.cyl((0,y,h+.004),(0,y,h+.016),r*2.1,r*1.7,seg=18)
    o=k.build(); rk_materials(); br=mat('brass',(.80,.58,.22),.26,1); sm=mat('pale',(.72,.63,.50),.5); out=[o]; s=h*.88
    for f,x in(('-x',-fw/2-.0012),('+x',fw/2+.0012)): 
        d=1 if f=='+x' else -1; out.append(words(title,s,side(x,-d*(fl*.47-s*.62),h*.5,f),br,'letters','LEFT',wide=fl*.5))
        out.append(words(sub,s*.55,side(x,d*(fl*.47-s*.36),h*.5,f),sm,'letters','RIGHT',res=1,bold=False,wide=fl*.42))
    return out
def crop(name,x0,x1,z0,z1,y0=-9e9,y1=9e9,turn=0,path=None,weld=2e-4,drop=(),lift=0):
    """cut one thing out of a big grabbed place: whole welded islands whose middle lies in the box (the game's own x, z on the ground, y up). Then centred and turned."""
    A=bring(name,0,path=path,weld=weld,drop=drop); out=[]
    for o in A:
        bm=bmesh.new(); bm.from_mesh(o.data); seen=set(); bad=[]
        for f in bm.faces:
            if f.index in seen: continue
            st=[f]; seen.add(f.index); I=[]
            while st:
                q=st.pop(); I.append(q)
                for e in q.edges:
                    for g in e.link_faces:
                        if g.index not in seen: seen.add(g.index); st.append(g)
            P=[v.co for q in I for v in q.verts]; c=[(min(p[i] for p in P)+max(p[i] for p in P))/2 for i in range(3)]
            if not(x0<=c[0]<=x1 and z0<=-c[1]<=z1 and y0<=c[2]<=y1): bad+=I
        bmesh.ops.delete(bm,geom=bad,context='FACES'); bm.to_mesh(o.data); bm.free()
        if len(o.data.polygons): out.append(o)
        else: bpy.data.objects.remove(o)
    lo,hi=bounds(out); M=Matrix.Rotation(math.radians(turn),4,'Z')@Matrix.Translation((-(lo.x+hi.x)/2,-(lo.y+hi.y)/2,-lo.z)); move(out,M); print('DBG crop',name,[round(v,2) for v in hi-lo],'tris',sum(tris(o) for o in out),'z0 %.2f'%lo.z); return out
def cut_below(obs,z=0.0,above=False):
    for o in obs:
        bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,z),plane_no=(0,0,1),clear_inner=not above,clear_outer=above); bm.to_mesh(o.data); bm.free()
    return [o for o in obs if len(o.data.polygons)]
def isles(o):
    """welded islands of a mesh as lists of face indices with their boxes"""
    bm=bmesh.new(); bm.from_mesh(o.data); bm.faces.ensure_lookup_table(); seen=set(); out=[]
    for f in bm.faces:
        if f.index in seen: continue
        st=[f]; seen.add(f.index); I=[]
        while st:
            q=st.pop(); I.append(q)
            for e in q.edges:
                for g in e.link_faces:
                    if g.index not in seen: seen.add(g.index); st.append(g)
        P=np.array([v.co[:] for q in I for v in q.verts]); out.append(([q.index for q in I],P.min(0),P.max(0)))
    bm.free(); return out
def prune(obs,test):
    """drop whole islands: test(lo,hi,object) true = goes"""
    for o in obs:
        bad=[i for I,a,b in isles(o) if test(a,b,o) for i in I]
        if bad: bm=bmesh.new(); bm.from_mesh(o.data); bm.faces.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[bm.faces[i] for i in bad],context='FACES'); bm.to_mesh(o.data); bm.free()
    return [o for o in obs if len(o.data.polygons)]
def hide_dot(o):
    """the colour patch of flat letters goes right onto the first letter, a hair in front, so nobody sees it"""
    me=o.data; bm=bmesh.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table(); f0=bm.faces[0]; best=max(bm.faces[1:],key=lambda f:f.calc_area()/max(f.calc_perimeter(),1e-9)); n=best.normal.copy(); c=best.calc_center_median(); e=f0.edges[0].calc_length(); u=(f0.verts[1].co-f0.verts[0].co).normalized(); v=n.cross(u).normalized(); r=min(best.calc_area()/max(best.calc_perimeter(),1e-9)*.8,e*.4)
    for q,(a,b) in zip(list(f0.verts),((-1,-1),(1,-1),(1,1),(-1,1))): q.co=c+n*e*.004+u*a*r+v*b*r
    f0.normal_update()
    if f0.normal.dot(n)<0: f0.normal_flip()
    bm.to_mesh(me); bm.free(); return o
def onboard(obs,title,sub,h=.085,pad=.07,gap=0,line=None):
    """a model of a building or a machine on a walnut board with its name in brass on the front and back edge"""
    lo,hi=bounds(obs); W=hi.x-lo.x+2*pad; D=hi.y-lo.y+2*pad; c=(lo+hi)/2; move(obs,Matrix.Translation((-c.x,-c.y,h+gap-lo.z))); k=K('stand'); k.tex('oak',(.30,.19,.125)); k.box(0,0,0,W,D,h,.009); k.set((.045,.043,.04),.45); k.box(0,0,h-.002,W-.05,D-.05,.004,.001); o=k.build(); rk_materials()
    br=mat('brass',(.80,.58,.22),.26,1); sm=mat('pale',(.72,.63,.50),.5); s=min(h*.86,W*.085); out=[o]
    for f,y,d in(('-y',-D/2-.0012,1),('+y',D/2+.0012,-1)): out+=[hide_dot(words(title,s,side(-d*(W/2-.05),y,h*.5,f),br,'letters','LEFT',wide=W*.46)),hide_dot(words(sub,s*.62,side(d*(W/2-.05),y,h*.5,f),sm,'letters','RIGHT',res=1,bold=False,wide=W*.38))]
    return out
def recolor(obs,frm,to,tol=.06):
    """vertex-coloured or plain materials close to one colour get another"""
    for o in obs:
        for m in o.data.materials:
            b=prin(m)
            if b and not b.inputs['Base Color'].links and max(abs(a-c) for a,c in zip(b.inputs['Base Color'].default_value[:3],frm))<tol: b.inputs['Base Color'].default_value=(*to,1)
def grid(M,w,d,nx,ny,t,m,name='letters'):
    """thin flat lines on a plate (solar cells): x right, y up, facing +z"""
    k=K(name); k.set((.6,.65,.7),.4)
    for i in range(nx+1): x=-w/2+w*i/nx; k.poly([(x-t,-d/2,0),(x+t,-d/2,0),(x+t,d/2,0),(x-t,d/2,0)],toward=(x,0,9))
    for i in range(ny+1): y=-d/2+d*i/ny; k.poly([(-w/2,y-t,0),(w/2,y-t,0),(w/2,y+t,0),(-w/2,y+t,0)],toward=(0,y,9))
    o=k.build(); o.data.transform(M); o.data.materials.clear(); o.data.materials.append(m); return o
def bevel(obs,w,seg=2,ang=50):
    """softens the hard corners of plain game boxes"""
    bpy.context.view_layer.update()
    for o in obs:
        act(o); m=o.modifiers.new('b','BEVEL'); m.width=w; m.segments=seg; m.limit_method='ANGLE'; m.angle_limit=math.radians(ang); m.use_clamp_overlap=True; m.harden_normals=False; bpy.ops.object.modifier_apply(modifier='b'); soft(o)
    return obs
def shift(obs,x=0,y=0,z=0): move(obs,Matrix.Translation((x,y,z))); return obs
def spin_(obs,deg): move(obs,Matrix.Rotation(math.radians(deg),4,'Z')); return obs
def merged(obs,name):
    bpy.context.view_layer.update(); act(obs[0]); [o.select_set(True) for o in obs]; bpy.ops.object.join(); o=bpy.context.view_layer.objects.active; o.name=name; return o
def lit(fn,m,name='lamps'):
    """small shapes that glow: fn draws them on a kit, m is their material"""
    k=K(name); fn(k); o=k.build(); o.data.materials.clear(); o.data.materials.append(m); [setattr(p,'material_index',0) for p in o.data.polygons]; return o

if os.environ.get('DRY'):
    def finish(id,*a,**k): L=sorted(LOST,reverse=True); print('DBG DRY',id,'lost',len(L),'sum',round(sum(q[0] for q in L),1),L[:3]); LOST.clear()
