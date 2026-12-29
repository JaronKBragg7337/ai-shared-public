# The Robot Yard shop's things. bash go.sh <tag> i_robots.py <ids>      (Dello, 12/28)
# The robots come from robo-dinos/site/lab/robo-dino-look/assets/dinos/<who>.glb (ours, CC0): one moment of one move, frozen. The frame inside is thinned, the armour stays as it is.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from l3_common import *; import bpy,bmesh,math,shutil; from mathutils import Vector,Matrix; from mathutils.bvhtree import BVHTree
SH.HALF=('orm','e','n')      # a phone holds five of these at once in the shop
RD='C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/'; DI=RD+'site/lab/robo-dino-look/assets/'
def bring(path,action,t):
    """load a robot and hold it still at one moment of a move; hands back plain mesh objects and where every bone is"""
    bpy.ops.import_scene.gltf(filepath=path); scn=bpy.context.scene; arm=next(o for o in scn.objects if o.type=='ARMATURE'); ms=[o for o in scn.objects if o.type=='MESH' and not o.name.startswith('Icosphere')]
    ac=next(a for a in bpy.data.actions if a.name.split('_')[0].split('.')[0]==action or a.name==action); arm.animation_data_create(); [setattr(x,'mute',True) for x in arm.animation_data.nla_tracks]; arm.animation_data.action=ac
    if getattr(ac,'slots',None): arm.animation_data.action_slot=next((s for s in ac.slots if s.target_id_type=='OBJECT'),ac.slots[0])
    a,b=ac.frame_range; f=a+(b-a)*t; scn.frame_set(int(f),subframe=f-int(f)); dg=bpy.context.evaluated_depsgraph_get(); out=[]
    B={p.name:(<email>,<email>) for p in arm.pose.bones}
    for o in ms:
        e=o.evaluated_get(dg); me=bpy.data.meshes.new_from_object(e,preserve_all_data_layers=True,depsgraph=dg); q=bpy.data.objects.new(o.name+'_',me); q.matrix_world=o.matrix_world.copy(); scn.collection.objects.link(q); g={v.index:v.name for v in o.vertex_groups}; me['g']=0
        w=np.zeros(len(me.vertices),np.int32); names=list(g.values()) or [o.parent_bone or (o.parent.name if o.parent else '')]
        for v in o.data.vertices:
            if v.groups: w[v.index]=max(v.groups,key=lambda k:k.weight).group
        a_=me.attributes.new('bone','INT','POINT'); a_.data.foreach_set('value',w); q['bones']='|'.join(names); out.append(q)
    for o in ms+[arm]: o.hide_render=True; bpy.data.objects.remove(o)
    return out,B
def tint(obs):
    """the file's painted-in vertex colours really count (Blender loads them but does not use them)"""
    for m in {m for o in obs for m in o.data.materials if m}:
        nt=m.node_tree; b=next((n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'),None)
        if not b or m.get('tinted') or m.get('plain'): continue
        e_=b.inputs['Emission Strength']; k_=e_.default_value; c_=b.inputs['Emission Color'].default_value; print('SEEN glow',m.name,[round(v,2) for v in c_[:3]],round(k_,2)) if k_>0 and max(c_[:3])>0 and 'glow' in m.name.lower() else None; e_.default_value=min(k_,1/max(max(c_[:3]),1e-3)) if k_>0 else 0      # a lamp keeps its colour in the picture instead of burning out to white
        m['tinted']=1; s=b.inputs['Base Color']
        if any(n.type in('VERTEX_COLOR','ATTRIBUTE') for n in nt.nodes): continue
        v=nt.nodes.new('ShaderNodeVertexColor'); v.layer_name='c'; x=nt.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.clamp_result=False; x.inputs[0].default_value=1
        if s.links: nt.links.new(s.links[0].from_socket,x.inputs[6])
        else: x.inputs[6].default_value=s.default_value
        nt.links.new(v.outputs[0],x.inputs[7]); nt.links.new(x.outputs[2],s)
    for o in obs:
        ca=o.data.color_attributes
        if len(ca) and 'c' not in ca: ca[0].name='c'
        if not len(ca): z=ca.new('c','FLOAT_COLOR','CORNER'); z.data.foreach_set('color',np.ones(len(o.data.loops)*4,np.float32))
G2=[Vector((math.sqrt(1-(1-2*(i+.5)/22)**2)*math.cos(i*2.39996),math.sqrt(1-(1-2*(i+.5)/22)**2)*math.sin(i*2.39996),1-2*(i+.5)/22)) for i in range(22)]
def bone_of(o,vi): return o['bones'].split('|')[o.data.attributes['bone'].data[vi].value] if o.get('bones') else ''
def only(obs,keep):
    """keep the faces whose bones pass keep(bone name)"""
    out=[]
    for o in obs:
        N=o['bones'].split('|') if o.get('bones') else ['']; w=np.zeros(len(o.data.vertices),np.int32); o.data.attributes['bone'].data.foreach_get('value',w); ok=np.array([bool(keep(n)) for n in N]+[False])[np.minimum(w,len(N))]
        bm=bmesh.new(); bm.from_mesh(o.data); bm.verts.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[v for v in bm.verts if not ok[v.index]],context='VERTS'); bm.to_mesh(o.data); bm.free()
        if len(o.data.polygons): out.append(o)
    return out
def whole(obs):
    for o in [o for o in obs if not len(o.data.polygons)]: bpy.data.objects.remove(o)
    return [o for o in list(obs) if _alive(o)]
def _alive(o):
    try: o.name; return True
    except ReferenceError: return False
def outside(obs,seen=1):
    """drop every face that nothing can see, over all the pieces together"""
    P=[];F=[];at=[]
    for o in obs:
        b=len(P); m=o.matrix_world; P+=[<email> for v in o.data.vertices]; at.append(len(F)); F+=[tuple(b+i for i in p.vertices) for p in o.data.polygons]
    T=BVHTree.FromPolygons(P,F); n0=len(F); left=0
    for o,a in zip(obs,at):
        dead=[]
        for p in o.data.polygons:
            c=<email>; n=(o.matrix_world.to_3x3()@p.normal).normalized(); k=0
            for d in G2:
                if d.dot(n)>.08 and T.ray_cast(c+n*.002,d)[0] is None:
                    k+=1
                    if k>=seen: break
            if k<seen: dead.append(p.index)
        if dead: bm=bmesh.new(); bm.from_mesh(o.data); bm.faces.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[bm.faces[i] for i in dead],context='FACES'); bm.to_mesh(o.data); bm.free()
        left+=len(o.data.polygons)
    print('SEEN outside',n0,'to',left,flush=True); return whole(obs)
def thin(o,k):
    if tris(o)<40 or k>=1: return
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0004); bm.to_mesh(o.data); bm.free(); bpy.context.view_layer.update(); [q.select_set(False) for q in bpy.context.view_layer.objects if q]; bpy.context.view_layer.objects.active=o; o.select_set(True); d=o.modifiers.new('d','DECIMATE'); d.ratio=k; d.use_collapse_triangulate=True; bpy.ops.object.modifier_apply(modifier='d')
def budget(obs,total,small=520):
    """the armour plates keep every edge; the busy machine parts under them share what is left"""
    A=[o for o in obs if tris(o)<=small]; M=[o for o in obs if tris(o)>small]; a=sum(map(tris,A)); m=sum(map(tris,M)); k=max(.06,min(1,(total-a)/max(m,1))); print('SEEN plates',a,'machine',m,'keeps',round(k,3),flush=True); [thin(o,k) for o in M]; return obs
def turned(obs,mx):
    for o in obs: o.matrix_world=<email>_world
    bpy.context.view_layer.update(); return obs
def bounds(obs): bpy.context.view_layer.update(); P=np.array([tuple(<email>) for o in obs for v in o.data.vertices]); return P.min(0),P.max(0)
def pic(id,view,zoom,aim=(0,0,.5)):
    """the small picture, close enough that the thing fills it"""
    for o in list(bpy.context.scene.objects): o.hide_render=True
    ob=load(SITE+'get/%s.glb'%id); d=json.load(open(META+id+'.json'))['size']; SH.picture(SITE+'assets/thumb/%s.webp'%id,ob,view,640,64,zoom,(aim[0]*d[0],aim[1]*d[1],aim[2]*d[2])); [bpy.data.objects.remove(o) for o in ob]
def own_get(id,src):
    """what people take home is the whole moving robot, not the frozen one"""
    shutil.copy2(src,SITE+'get/%s.glb'%id); f=META+id+'.json'; d=json.load(open(f)); d['get_kb']=round(os.path.getsize(src)/1024); json.dump(d,open(f,'w'))
def robot(id,who,ac,t,total,path=None,drop=(),small=520):
    p=path or DI+'dinos/%s.glb'%who; obs,B=bring(p,ac,t); obs=[o for o in obs if not o.name.startswith(tuple(drop) or ('~',))]; tint(obs); obs=budget(outside(obs),total,small)
    for n in('foot.L','foot.R','hand.L','hand.R','Foot.L','Foot.R'):
        if n in B: print('SEEN foot',id,n,[round(v,2) for v in B[n][0]],flush=True)
    lo,hi=bounds(obs); print('SEEN centre',id,[round(float(v),3) for v in (lo+hi)/2],'low',round(float(lo[2]),3),flush=True)
    done(id,obs,size=2048,shelf=1024,q=80,normal=True,ao=.5,ao_dist=.9,drop=False,uv_angle=62,thumb=False); pic(id,*PV[id]); own_get(id,p)
PV={'robot-rex':((-1.3,-1.1,.20),1.75,(0,-.06,.52)),'robot-flyer':((-.75,-1.2,.95),1.45),'robot-trike':((-1.15,-1.2,.22),1.5),'robot-chat-rex':((-1.3,-1.1,.20),1.75,(0,-.06,.52))}
def steel(k,c=(.055,.060,.066),r=.42,m=1): k.set(c,r,m)
def head():
    """Rex's own head at real size, on the steel stand it is worked on"""
    obs,B=bring(DI+'dinos/rex.glb','roar',.45); tint(obs); K_=lambda n:n.split('.')[0] in('head','jaw','neck5','neck4') or n.startswith(('pj.','pn2.')); obs=[o for o in obs if not o.name.startswith(('fin','back','collar','neck_a','neck_b','neck_c','throat_a','throat_b','throat_c'))]; obs=only(obs,K_)
    h=B['neck4.L'][0].copy(); h.x=0; e=B['head.L'][0].copy(); e.x=0; lo,hi=bounds(obs); print('SEEN head',lo.round(2),hi.round(2),'neck starts',[round(v,2) for v in h],'head',[round(v,2) for v in e],flush=True)
    n=(e-h).normalized(); T_=Matrix.Translation((0,.55,1.72))@Matrix.Rotation(math.radians(-6),4,'X')@Matrix.Translation(-h); turned(obs,T_); h2=T_@h; n2=(T_.to_3x3()@n).normalized(); obs=budget(outside(obs),30000)
    P=np.array([tuple(<email>) for o in obs for v in o.data.vertices]); q=P[np.abs((P-np.array(h2))@np.array(n2))<.10]; r=float(np.percentile(np.linalg.norm(q-np.array(h2),axis=1),92)) if len(q) else .45; print('SEEN neck ring',round(r,3),len(q),flush=True)
    k=K('stand'); r=min(max(r,.30),.62); Z=Vector((0,0,1)); X=Vector((1,0,0)); U=n2.cross(X).normalized(); c0=h2-n2*.05; ring=lambda R,d:[tuple(c0+n2*d+X*(R*math.cos(a*TAU/32))+U*(R*math.sin(a*TAU/32))) for a in range(32)]
    steel(k,(.62,.36,.05),.45,0)                    # the clamp round the neck, painted hoist yellow
    for (R0,d0),(R1,d1) in zip([(r+.02,-.06),(r+.09,-.06),(r+.09,.07),(r+.02,.07)],[(r+.09,-.06),(r+.09,.07),(r+.02,.07),(r+.02,-.06)]):
        a,b=ring(R0,d0),ring(R1,d1); mid=c0+n2*((d0+d1)/2)
        for i in range(32): j=(i+1)%32; f=[a[i],a[j],b[j],b[i]]; m_=(Vector(f[0])+Vector(f[2]))/2; nn=(Vector(f[1])-Vector(f[0])).cross(Vector(f[3])-Vector(f[0])); rad=(m_-mid); rad-=n2*rad.dot(n2); want=(n2*(1 if d0>0 else -1)) if d0==d1 else rad*(1 if R0>r+.05 else -1); k.poly(f if nn.dot(want)>0 else f[::-1],smooth=False)
    steel(k); k.poly(ring(r+.03,-.05),toward=tuple(c0-n2*9)); steel(k,(.30,.31,.32),.35)
    for i in range(8): a=i*TAU/8+.2; p=c0+X*((r-.09)*math.cos(a))+U*((r-.09)*math.sin(a)); k.cyl(tuple(p-n2*.05),tuple(p-n2*.085),.028,seg=6)
    # the stand: two bent legs down to a wheeled base
    yb=float(c0.y); zb=float(c0.z); steel(k,(.62,.36,.05),.45,0)
    for s_ in(-1,1):
        T0=(s_*(r+.07),yb,zb); k.beam(T0,(s_*.62,yb+.10,.70),.11,.11); k.beam((s_*.62,yb+.10,.74),(s_*.62,yb+.10,.16),.11,.11); k.beam((s_*.62,yb+.62,.21),(s_*.62,yb-1.55,.21),.11,.10); k.beam((s_*.62,yb+.10,.95),(s_*.62,yb+.58,.24),.07,.07); k.beam((s_*.62,yb+.02,.85),(s_*.62,yb-.95,.24),.07,.07)
    k.beam((-.62,yb+.56,.21),(.62,yb+.56,.21),.10,.10); k.beam((-.62,yb-1.05,.21),(.62,yb-1.05,.21),.10,.10); k.beam((-.62,yb+.10,.62),(.62,yb+.10,.62),.08,.08)
    for s_ in(-1,1):
        for y_ in(yb+.50,yb-1.42): k.set((.02,.02,.022),.8); k.cyl((s_*.62-.035,y_,.085),(s_*.62+.035,y_,.085),.085,seg=18); steel(k,(.30,.31,.32),.4); k.box(s_*.62,y_,.10,.13,.10,.08,.006)
    k.cyl((0,yb+.10,.66),(0,yb-.02,zb-r-.05),.035,seg=12); k.set((.62,.36,.05),.45); k.cyl((0,yb+.10,.64),(0,yb+.05,(zb-r)*.55+.28),.055,seg=14)      # the lift under the neck
    st=k.build(); rk_materials(); st=st if isinstance(st,list) else [st]; [setattr(o,'name','stand') for o in st]; tint([]); done('robot-rex-head',obs+st,size=2048,shelf=1024,q=80,normal=True,ao=.55,ao_dist=.5,drop=False,uv_angle=62,thumb=False); pic('robot-rex-head',(-1.1,-1.25,.12),1.45)
def foot():
    """Rex's left foot at real size, on a low steel plate"""
    obs,B=bring(DI+'dinos/rex.glb','stand',0); tint(obs); obs=only([o for o in obs if o.name.split('_')[0] in('toe','ankle','rex')],lambda n:n.split('.')[0] in('foot','toe1','toe2','toe3','nail1','nail2','nail3','meta') and n.endswith('.L')); c=B['foot.L'][0]; lo,hi=bounds(obs); print('SEEN foot',lo.round(2),hi.round(2),flush=True)
    top=1.02; 
    for o in obs: bm=bmesh.new(); bm.from_mesh(o.data); inv=o.matrix_world.inverted(); bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=inv@Vector((0,0,top)),plane_no=(inv.to_3x3()@Vector((0,0,1))).normalized(),clear_outer=True); bm.to_mesh(o.data); bm.free()
    turned(obs,Matrix.Translation((-(lo[0]+hi[0])/2,-(lo[1]+hi[1])/2,.11))); obs=budget(outside([o for o in obs if len(o.data.polygons)]),16000,300); lo,hi=bounds(obs); w,d=float(hi[0]-lo[0])+.34,float(hi[1]-lo[1])+.34
    k=K('plate'); k.set((.055,.060,.066),.45,1); k.box(0,0,.02,w,d,.085,.012); k.set((.62,.36,.05),.45); [k.box(0,s_*(d/2-.05),.1055,w-.06,.05,.004) for s_ in(-1,1)]; k.set((.30,.31,.32),.35,1); [k.cyl((sx*(w/2-.07),sy*(d/2-.13),.10),(sx*(w/2-.07),sy*(d/2-.13),.128),.026,seg=6) for sx in(-1,1) for sy in(-1,1)]; st=k.build(); rk_materials(); st=st if isinstance(st,list) else [st]
    done('robot-rex-foot',obs+st,size=1024,shelf=512,q=80,normal=True,ao=.55,ao_dist=.35,drop=False,thumb=False); pic('robot-rex-foot',(-1.,-1.3,.55),1.5)
def armor(id,lv):
    """the three thigh plates in one of the three kinds of armour, on a rack"""
    obs,B=bring(DI+'dinos/rex.glb','stand',0); obs=[o for o in obs if o.name.startswith(('thigh_a.L','thigh_b.L','thigh_c.L'))]; tint(obs)
    for m in {m for o in obs for m in o.data.materials}:
        if m.name.split('.')[0]!='armour' or m.get('lv'): continue
        m['lv']=lv; b=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
        def src(sock):
            s=b.inputs[sock]; n=s.links[0].from_node
            while n.type!='TEX_IMAGE': n=next(i.links[0].from_node for i in n.inputs if i.links and i.links[0].from_node.type!='VERTEX_COLOR')
            return n
        for sock,f,cs in(('Base Color','a','sRGB'),('Roughness','o','Non-Color')): n=src(sock); n.image=bpy.data.images.load(DI+'dinos/rex_%s%d.webp'%(f,lv),check_existing=True); n.image.colorspace_settings.name=cs
    lo,hi=bounds(obs); print('SEEN plates',lo.round(2),hi.round(2),flush=True); c=(lo+hi)/2; turned(obs,Matrix.Translation((0,0,1.30))@Matrix.Rotation(math.radians(-90),4,'Z')@Matrix.Translation((-c[0],-c[1],-c[2]))); lo,hi=bounds(obs); w=float(hi[0]-lo[0])
    k=K('rack'); k.set((.055,.060,.066),.45,1); y=float(hi[1])+.05
    [k.beam((s_*w*.30,y,.05),(s_*w*.30,y,float(hi[2])-(.12 if s_>0 else .46)),.055,.055) for s_ in(-1,1)]; [k.beam((s_*w*.30,y+.30,.03),(s_*w*.30,y-.45,.03),.06,.06) for s_ in(-1,1)]; [k.beam((-w*.30,y,z),(w*.30,y,z),.045,.045) for z in(.42,1.05,1.55)]; [k.beam((s_*w*.30,y,.60),(s_*w*.30,y+.28,.05),.035,.035) for s_ in(-1,1)]
    k.set((.62,.36,.05),.45); [k.cyl((s_*w*.18,y,z),(s_*w*.18,y-.22,z),.018,seg=8) for s_ in(-1,1) for z in(1.05,1.55)]; st=k.build(); rk_materials(); st=st if isinstance(st,list) else [st]
    done(id,obs+st,size=1024,shelf=512,q=82,normal=True,ao=.5,ao_dist=.3,drop=False,thumb=False); pic(id,(-.8,-1.5,.25),1.5)
def prop(id,name,yaw=0,size=1024,shelf=512,view=(-.9,-1.5,.6)):
    b=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=DI+'range/props.glb'); bpy.context.view_layer.update(); obs=[o for o in bpy.data.objects if o not in b and o.type=='MESH' and (o.name==name or (o.parent and o.parent.name==name))]; print('SEEN prop',name,[o.name for o in obs],flush=True)
    for o in obs: m=o.matrix_world.copy(); o.parent=None; o.matrix_world=Matrix.Rotation(math.radians(yaw),4,'Z')@m
    [setattr(o,'hide_render',True) for o in bpy.data.objects if o not in obs]; tint(obs); done(id,obs,size=size,shelf=shelf,normal=True,ao=.4,ao_dist=.3,drop=False,thumb=False); pic(id,view,1.45)
JOB={'robot-rex':lambda:robot('robot-rex','rex','roar',.45,38000),'robot-flyer':lambda:robot('robot-flyer','flyer','glide',.2,38000),'robot-trike':lambda:robot('robot-trike','trike','walk',0,42000),'robot-chat-rex':lambda:robot('robot-chat-rex','chatrex','Roar',.45,36000,DI+'tries/chatrex.glb',small=0),
 'robot-rex-head':head,'robot-rex-foot':foot,'robot-armor-scrap':lambda:armor('robot-armor-scrap',1),'robot-armor-field':lambda:armor('robot-armor-field',2),'robot-armor-heavy':lambda:armor('robot-armor-heavy',3),
 'yard-barrel':lambda:prop('yard-barrel','barrel'),'yard-crate':lambda:prop('yard-crate','crate',20),'yard-target':lambda:prop('yard-target','target'),'yard-drone':lambda:prop('yard-drone','drone',30)}
if __name__=='__main__' and '--' in sys.argv:
    ids=sys.argv[sys.argv.index('--')+1:]
    if ids[0]=='probe':      # who:move:moment ...  a quick picture of each
        for w in ids[1:]:
            who,ac,t=w.split(':'); reset(); obs,B=bring(DI+('dinos/%s.glb'%who if who!='chatrex' else 'tries/chatrex.glb'),ac,float(t)); tint(obs); P=np.array([tuple(<email>) for o in obs for v in list(o.data.vertices)[::3]]); print('SEEN',w,len(obs),sum(tris(o) for o in obs),'box',P.min(0).round(2),P.max(0).round(2),{tuple(c.name for c in o.data.color_attributes) for o in obs},{a.name:tuple(a.frame_range) for a in bpy.data.actions},flush=True)
            gpu(); SH.picture(LOOK+'rb_%s_%s_%s.jpg'%(who,ac,t),obs,(-1.1,-1.3,.35),560,20)
    else:
        for id in ids:
            t0=time.time(); reset(); JOB[id](); print('TOOK',id,round(time.time()-t0),'s',flush=True)
