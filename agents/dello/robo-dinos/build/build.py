# Builds one robot: shapes, joints, moves, soft shadows baked into the colours, and the files the page loads. blender -b --python build.py -- rex geo|full|lite
import sys, json, time; HERE='C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/'; sys.path.insert(0,HERE+'build')
import bpy; bpy.ops.wm.read_factory_settings(use_empty=True); arg=sys.argv[sys.argv.index('--')+1:]; who,what=arg[0],arg[1]; O=HERE+'out/'
import kit; kit.CELLS.update({k:v for k,v in json.load(open(O+'tex/cells.json')).items()}); kit.DET=.5 if what=='lite' else 1.
import importlib; mod=importlib.import_module(who+'_all'); from kit import *; import rig as RG
from mathutils import Matrix
FR,PIECES,J,MOVES,INFO=mod.make(); mirror_pist(); pk=pack(4096); assert pk,'no room on the sheet'
print('SAY',who,what,'pieces',len(PIECES),'islands',len(ISL),'pixels per metre',round(pk[0]))
if what=='geo':
    for i in ISL: i['_p']=i.pop('pos'); i['_n']=i.pop('nor')
    np.savez(O+who+'_isl.npz',isl=json.dumps([{k:v for k,v in i.items() if k[0]!='_'} for i in ISL]),k=pk[0],at=json.dumps(pk[1]),pos=np.array([i['_p'] for i in ISL],np.float32),nor=np.array([i['_n'] for i in ISL],np.float32)); print('SAY saved shapes'); sys.exit()
R=RG.Rig(J,kit.PIST); ob=RG.armature(R,who); objs=[]
def bind(g,sk,grp='frame'):
    o=to_obj(g,None if sk else R.pos[g.bone],pk); objs.append((o,g,grp))
    if sk:
        vg={}
        for i,w in enumerate(g.w):
            for b,x in w: vg.setdefault((b,round(x,3)),[]).append(i)
        for (b,x),l in vg.items(): (o.vertex_groups.get(b) or o.vertex_groups.new(name=b)).add(l,x,'REPLACE')
        o.parent=ob; m=o.modifiers.new('a','ARMATURE'); m.object=ob
    else: o.parent=ob; o.parent_type='BONE'; o.parent_bone=g.bone; o.matrix_parent_inverse=Matrix.Translation((0,-.12,0))
    return o
def joined(gs,name):
    t=Geo(name); 
    for g in gs: o=t.n; t.v+=g.v; t.nn+=g.nn; t.w+=g.w; t.f+=[(tuple(i+o for i in f),*r) for f,*r in g.f]; t.n+=g.n
    return t
bind(joined([x for g,m in FR for x in ([g,mirror(g)] if m else [g])],who+'_frame'),True)
META={}
for g,b,gr,m in PIECES:
    for h in ([g,mirror(g)] if m else [g]): o=bind(h,False,gr); V=np.concatenate(h.v); META[h.name]=dict(group=gr,bone=h.bone,c=[round(float(x),3) for x in (V.min(0)+V.max(0))/2],s=[round(float(x),3) for x in V.max(0)-V.min(0)])
tr=lambda o: sum(len(p.vertices)-2 for p in o.data.polygons); print('SAY tris: frame',tr(objs[0][0]),'armour',sum(tr(o) for o,g,r in objs[1:] if r not in INFO['extras']),'extras',{e:sum(tr(o) for o,g,r in objs if r==e) for e in INFO['extras']})
# --- soft shadow, baked into the colour of every corner (and a picture for the armour, left side) ---
bpy.context.view_layer.update(); s=bpy.context.scene; s.render.engine='CYCLES'; p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='OPTIX'; p.get_devices(); [setattr(d,'use',d.type=='OPTIX') for d in p.devices]; s.cycles.device='GPU'; s.world=bpy.data.worlds.new('w'); s.world.light_settings.distance=1.1
def setact(o): bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o
base=[(o,g,r) for o,g,r in objs if r not in INFO['extras'] or r in INFO['with']]; ex=[(o,g,r) for o,g,r in objs if not(r not in INFO['extras'] or r in INFO['with'])]
def ao(L,nm='ao',spp=64):
    bpy.ops.object.select_all(action='DESELECT')
    for o in L: a=o.data.color_attributes.new(nm,'FLOAT_COLOR','CORNER'); o.data.color_attributes.active_color=a; o.select_set(True)
    bpy.context.view_layer.objects.active=L[0]; s.cycles.samples=spp; s.render.bake.target='VERTEX_COLORS'; bpy.ops.object.bake(type='AO')
t0=time.time(); mv=MOVES(R)
for o,_,r in ex: o.hide_render=True
ao([o for o,_,r in base])
if 'open' in mv: # the seat bay is only seen when it is open, so its shadows are measured open too
    RG.apply(R,ob,mv['open'][0](mv['open'][1])); bpy.context.view_layer.update(); ao([objs[0][0]],'ao2'); RG.apply(R,ob,R.world({})); bpy.context.view_layer.update()
for e in sorted({r for _,_,r in ex}):
    for q,_,r2 in ex: q.hide_render=r2!=e
    ao([o for o,_,r in ex if r==e])
print('SAY soft shadows',round(time.time()-t0),'s')
if what=='full':
    for o,_,r in ex: o.hide_render=True
    im=bpy.data.images.new('aoim',2048,2048,float_buffer=False); im.colorspace_settings.name='Non-Color'; im.generated_color=(1,1,1,1); m=kit.material('skin'); n=m.node_tree.nodes.new('ShaderNodeTexImage'); n.image=im; m.node_tree.nodes.active=n; s.render.bake.target='IMAGE_TEXTURES'; s.cycles.samples=96; s.render.bake.margin=6; first=True
    dummy=bpy.data.images.new('dum',8,8)
    for mm in bpy.data.materials:
        if mm.name!='skin': q=mm.node_tree.nodes.new('ShaderNodeTexImage'); q.image=dummy; mm.node_tree.nodes.active=q
    L=[o for o,g,r in objs[1:] if (not o.name.endswith('.R')) and any(sl.material and sl.material.name=='skin' for sl in o.material_slots)]; bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in L]; bpy.context.view_layer.objects.active=L[0]; 
    for o in L: o.hide_render=False
    bpy.ops.object.bake(type='AO',use_clear=True); im.filepath_raw=O+'tex/%s_ao.png'%who; im.file_format='PNG'; im.save(); print('SAY armour shadow picture',round(time.time()-t0),'s')
for o,g,r in objs:
    me=o.data; n=len(me.loops); a=np.empty(n*4,np.float32); me.color_attributes['ao'].data.foreach_get('color',a); c=np.empty(n*4,np.float32); me.color_attributes['Color'].data.foreach_get('color',c); a=a.reshape(-1,4)[:,:1]
    if 'ao2' in me.color_attributes: a2=np.empty(n*4,np.float32); me.color_attributes['ao2'].data.foreach_get('color',a2); a=np.maximum(a,a2.reshape(-1,4)[:,:1]*.92); me.color_attributes.remove(me.color_attributes['ao2'])
    c=c.reshape(-1,4); c[:,:3]=np.clip(c[:,:3],0,1); sk=np.zeros(n,bool); ls=0
    for f in g.f: k=len(f[0]); sk[ls:ls+k]=f[4]>=0; ls+=k
    a=np.where(sk[:,None],1.,np.clip(.10+.90*a**.9,0,1)); c[:,:3]*=a; c[:,3]=1; me.color_attributes.remove(me.color_attributes['ao']); q=me.color_attributes['Color']; q.data.foreach_set('color',c.astype(np.float32).ravel()); me.color_attributes.active_color=q; o.hide_render=False
# --- moves ---
bpy.context.scene.render.fps=24
clips={}
for n,(fn,dur,loop,v) in mv.items(): act,u=RG.bake(R,ob,n,fn,dur,48 if n in('run','charge') else 24 if n=='hurt' else 20,loop); clips[n]=dict(dur=dur,loop=bool(loop),speed=v)
ob.animation_data.action=None
for b in ob.pose.bones: b.rotation_quaternion=(1,0,0,0); b.location=(0,0,0)
INFO.update(clips=clips,pieces=META,made='Heartbeat Observatory, Fort Wayne, Indiana',license='CC0'); 
json.dump(INFO,open(O+who+'_info.json','w'))
import os
def out(f,draco):
    bpy.ops.export_scene.gltf(filepath=f,export_format='GLB',export_apply=False,export_yup=True,export_texcoords=True,export_normals=True,export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_materials='EXPORT',export_skins=True,export_def_bones=False,export_animations=True,export_animation_mode='ACTIONS',export_force_sampling=False,export_optimize_animation_size=False,export_frame_range=False,export_current_frame=False,export_rest_position_armature=True,export_draco_mesh_compression_enable=draco,export_draco_mesh_compression_level=6,export_draco_position_quantization=14,export_draco_normal_quantization=10,export_draco_texcoord_quantization=13,export_draco_color_quantization=8,export_draco_generic_quantization=12,export_extras=True); print('SAY wrote',f,round(os.path.getsize(f)/1e6,2),'MB')
out(O+who+('_lite' if what=='lite' else '_full')+'.glb',True)
if what=='full': out(O+who+'_raw.glb',False)   # uncompressed, for the file people take home (asset.py)
