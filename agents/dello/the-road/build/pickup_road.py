# the mall's new pickup, made ready for The Road: x forward, front axle where the old truck's was, one shape + two paint pictures
import bpy,sys,math,os,io,json,struct
from mathutils import Matrix
S='C:/Users/lilli/AI-Shared/agents/dello/the-mall/build/pickup_out/road/'; O='C:/Users/lilli/AI-Shared/agents/dello/the-road/site/road/assets/props/'
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=S+'pickup.glb')
M=Matrix.Translation((-.258,0,0))@Matrix.Rotation(math.pi/2,4,'Z')
ob={o.name:o for o in bpy.data.objects if o.type=='MESH'}; mat=bpy.data.materials.new('pickup'); print('OBJ',list(ob))
for o in ob.values():
    w=<email>_world; o.parent=None; c=w.translation.copy() if o.name.startswith('wheel') else w.translation*0
    o.data.transform(Matrix.Translation(-c)@w); o.matrix_world=Matrix.Translation(c); o.data.materials.clear(); o.data.materials.append(mat)
b=ob['body']; b.name='pickup'
for o in ob.values():
    if o is not b: o.parent=b; o['spin']=.416
bpy.ops.export_scene.gltf(filepath=O+'pickup.glb',export_format='GLB',export_extras=True,export_yup=True,export_draco_mesh_compression_enable=True,export_draco_mesh_compression_level=7,export_draco_position_quantization=13,export_draco_normal_quantization=9,export_draco_texcoord_quantization=12,export_animations=False)
print('GLB',os.path.getsize(O+'pickup.glb'))
