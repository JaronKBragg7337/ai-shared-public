# grid look at raw .glb files: blender -b --python s_peek.py -- out.png cols a.glb b.glb ...   (view from front-left; add @90 to a name to turn it)
import bpy,sys,math; from mathutils import Vector,Matrix
a=sys.argv[sys.argv.index('--')+1:]; out=a[0]; C=int(a[1]); F=[q for q in a[2:] if q!='-m']; bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.engine='BLENDER_WORKBENCH'; s.display.shading.light='STUDIO'; s.display.shading.color_type=('MATERIAL' if '-m' in a else 'TEXTURE'); s.display.shading.show_cavity=True; s.view_settings.view_transform='Standard'
R=(len(F)+C-1)//C; s.render.resolution_x=360*C; s.render.resolution_y=360*R
c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=1.25*max(C,R); co=bpy.data.objects.new('c',c); s.collection.objects.link(co); s.camera=co; co.location=(0,0,50); co.rotation_euler=(0,0,0); c.clip_end=200
V=Matrix.Rotation(math.radians(-62),4,'X')@Matrix.Rotation(math.radians(35),4,'Z')
for i,f in enumerate(F):
    f,_,t=f.partition('@'); f,_,nn=f.partition('#'); b=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f); n=[o for o in bpy.data.objects if o not in b and o.type=='MESH' and (not nn or any(nn in p.name for p in [o]+[q for q in (o.parent,o.parent and o.parent.parent,o.parent and o.parent.parent and o.parent.parent.parent) if q]))]; [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o not in b and o not in n and o.type=='MESH']; bpy.context.view_layer.update()
    T=<email>(math.radians(float(t or 0)),4,'Z'); W=[<email>_world for o in n]; P=[w@Vector(q) for o,w in zip(n,W) for q in o.bound_box]; lo=Vector(map(min,zip(*P))); hi=Vector(map(max,zip(*P))); m=(lo+hi)/2; k=1.12/max(hi.x-lo.x,hi.y-lo.y)
    x=(i%C-(C-1)/2)*1.25; y=((R-1)/2-i//C)*1.25
    for o,w in zip(n,W): o.parent=None; o.matrix_world=Matrix.Translation((x,y,0))@Matrix.Scale(k,4)@Matrix.Translation(-m)@w
s.render.filepath=out; bpy.ops.render.render(write_still=True)
