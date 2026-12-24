# quick look at raw .glb files: blender -b --python peek.py -- out.png a.glb b.glb ...
import bpy,sys,math; from mathutils import Vector
a=sys.argv[sys.argv.index('--')+1:]; bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.engine='BLENDER_WORKBENCH'; s.display.shading.light='STUDIO'; s.display.shading.color_type='TEXTURE'; s.display.shading.show_cavity=True
s.render.resolution_x=420*len(a[1:]); s.render.resolution_y=420; s.render.film_transparent=False; X=0
for i,f in enumerate(a[1:]):
    b=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f); n=[o for o in bpy.data.objects if o not in b and o.type=='MESH']; bpy.context.view_layer.update(); P=[o.matrix_world@Vector(c) for o in n for c in o.bound_box]; lo=Vector(map(min,zip(*P))); hi=Vector(map(max,zip(*P))); c=(lo+hi)/2; k=1/max(hi-lo)
    e=bpy.data.objects.new('e',None); s.collection.objects.link(e)
    for o in [q for q in bpy.data.objects if q not in b and q.parent is None and q!=e]: o.parent=e
    e.scale=(k,)*3; e.location=Vector((i*1.15*0.7071*1.0,i*1.15*-0.7071*-1.0,0))-c*k
c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=1.15*len(a[1:]); o=bpy.data.objects.new('c',c); s.collection.objects.link(o); s.camera=o; n=len(a[1:])-1; m=Vector((n*1.15*.7071/2,n*1.15*.7071/2,0)); o.location=m+Vector((3,-3,1.7)); o.rotation_euler=(m-o.location).to_track_quat('-Z','Y').to_euler(); s.render.filepath=a[0]; bpy.ops.render.render(write_still=True)
