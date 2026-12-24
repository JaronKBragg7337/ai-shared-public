import bpy,sys; a=sys.argv[sys.argv.index('--')+1:]
bpy.ops.wm.read_factory_settings(use_empty=True)
if a[0].endswith('.fbx'): bpy.ops.import_scene.fbx(filepath=a[0])
else: bpy.ops.wm.open_mainfile(filepath=a[0])
for o in bpy.data.objects: print('DBG',o.type,o.name,[round(v,3) for v in o.dimensions],[round(v,2) for v in o.matrix_world.translation], len(o.data.polygons) if o.type=='MESH' else '', [m.name for m in o.data.materials if m] if o.type=='MESH' else '')
if len(a)>1: bpy.ops.export_scene.gltf(filepath=a[1],export_format='GLB',export_apply=True)
