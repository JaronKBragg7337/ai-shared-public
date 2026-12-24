# a quick look at the six stones without the page. blender -b --python build/shot_rocks.py
import bpy,math,sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../../the-mall/build/outside'); import o_layout as OL
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=H+'/../site/mall/assets/core/out.glb'); S=bpy.context.scene
for o in S.objects:
    if o.type=='MESH' and o.name.split('.')[0] not in('out_trail','bank_trail'): o.hide_render=True
S.render.engine='BLENDER_WORKBENCH'; S.display.shading.light='STUDIO'; S.display.shading.color_type='VERTEX'; S.display.shading.show_shadows=True; S.render.resolution_x=S.render.resolution_y=420
cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); S.collection.objects.link(cam); S.camera=cam; cam.data.lens=50
for n,(s,d,r) in enumerate(((47.6,4.3,.62),(48.3,5.3,.38),(53.2,-4.6,.66),(58.8,4.4,.74),(74.0,7.4,.8),(78.8,-3.4,.7))):
    x,y=OL.tpt(s,d); X,Y=OL.world(OL.TRAIL,x,y); C=Vector((X,Y,OL.tground(s,d)-.12+.4*r)); x,y=OL.tpt(s,0); X2,Y2=OL.world(OL.TRAIL,x,y); v=(Vector((X2,Y2,0))-Vector((X,Y,0))).normalized(); cam.location=C+v*r*4.2+Vector((0,0,r*1.9)); cam.rotation_euler=(C-cam.location).to_track_quat('-Z','Y').to_euler(); S.render.filepath=H+'/shots_tmp/rock%d.png'%n; bpy.ops.render.render(write_still=True)
