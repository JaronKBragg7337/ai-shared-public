# a light Trike for the ones far away: same joints, same parts, about a seventh of the triangles.  blender -b --python far_trike.py -- <ratio> <out>
import bpy,sys; r=float(sys.argv[-2]); out=sys.argv[-1]; SRC='C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/site/lab/robo-dino-look/assets/dinos/trike_lite.glb'
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=SRC); n0=n1=0; drop=('carr','spring','cabin','cargo','saddle')
for o in [o for o in bpy.data.objects if o.type=='EMPTY' or o.type=='MESH']:
    pass
def root(o):
    while o.parent and o.parent.type in('MESH','EMPTY') : o=o.parent
    return o
for o in [o for o in bpy.data.objects if o.type=='MESH']:
    t=sum(len(p.vertices)-2 for p in o.data.polygons); n0+=t; mats=[m.name for m in o.data.materials if m]
    k=r*(1.5 if t>4000 else 1); k=min(1,max(k,14/max(t,1))); bpy.context.view_layer.objects.active=o; m=o.modifiers.new('d','DECIMATE'); m.ratio=k
    if o.modifiers.find('d')>0: bpy.ops.object.modifier_move_to_index(modifier='d',index=0)
    bpy.ops.object.modifier_apply(modifier='d'); n1+=sum(len(p.vertices)-2 for p in o.data.polygons)
print('TRIS',n0,'->',n1); bpy.ops.export_scene.gltf(filepath=out,export_format='GLB',export_draco_mesh_compression_enable=True,export_draco_position_quantization=13,export_animations=True,export_animation_mode='ACTIONS',export_extras=True,export_vertex_color='ACTIVE',export_all_vertex_colors=True)
