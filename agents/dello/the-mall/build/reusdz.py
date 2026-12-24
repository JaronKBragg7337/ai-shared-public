# makes the iPhone "see it in your room" file again from the download. blender -b --python reusdz.py -- a.glb ...
import bpy,sys,os
for f in sys.argv[sys.argv.index('--')+1:]:
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=f); bpy.ops.object.select_all(action='SELECT'); o=f[:-4]+'.usdz'; s=os.path.getsize(o) if os.path.exists(o) else 0
    bpy.ops.wm.usd_export(filepath=o,selected_objects_only=True,export_materials=True,generate_preview_surface=True,generate_materialx_network=False,export_textures_mode='NEW',overwrite_textures=True,export_animation=False,convert_orientation=True,export_global_forward_selection='NEGATIVE_Z',export_global_up_selection='Y'); print('USDZ',os.path.basename(o),s//1024,'>',os.path.getsize(o)//1024,'KB')
