# looks at finished things up close: blender -b --python s_view.py -- out.jpg cols  id@azimuth,height,zoom[,targetz[,targetx[,targety]]] ...   (azimuth 0 = from the front, height = eye height as a share of the thing's height, zoom 1 = whole thing)
import bpy,sys,math,os; from mathutils import Vector
a=sys.argv[sys.argv.index('--')+1:]; out=a[0]; C=int(a[1]); J=a[2:]; S='C:/Users/lilli/AI-Shared/agents/dello/the-mall-stock/streets/site/mall/'; R=[]
for n,q in enumerate(J):
    id,p=q.split('@'); p=[float(v) for v in p.split(',')]; az,eh,zm=p[:3]; bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; bpy.ops.import_scene.gltf(filepath=S+'get/%s.glb'%id); P=[o.matrix_world@Vector(c) for o in bpy.data.objects if o.type=='MESH' for c in o.bound_box]; lo=Vector([min(v[i] for v in P) for i in range(3)]); hi=Vector([max(v[i] for v in P) for i in range(3)]); c=(lo+hi)/2; d=hi-lo; r=d.length/2
    if len(p)>3: c.z=lo.z+d.z*p[3]
    if len(p)>4: c.x=lo.x+d.x*p[4]
    if len(p)>5: c.y=lo.y+d.y*p[5]
    w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.75,.80,.88,1); w.node_tree.nodes['Background'].inputs[1].default_value=.55
    L=bpy.data.objects.new('l',bpy.data.lights.new('l','SUN')); L.data.energy=3.2; L.data.angle=.05; L.data.color=(1,.95,.87); L.rotation_euler=(math.radians(48),0,math.radians(-38)); s.collection.objects.link(L); bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,lo.z-.002)); g=bpy.context.object; m=bpy.data.materials.new('g'); m.use_nodes=True; m.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.42,.40,.37,1); g.data.materials.append(m)
    cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); s.collection.objects.link(cam); s.camera=cam; cam.data.lens=50; D=r/zm*3.0; e=math.radians(az); z=lo.z+d.z*eh; pos=Vector((c.x+math.sin(e)*-D,c.y-math.cos(e)*D,z)); cam.location=pos; cam.rotation_euler=(c-pos).to_track_quat('-Z','Y').to_euler()
    s.render.engine='CYCLES'; s.cycles.samples=24; s.cycles.use_denoising=True; pr=bpy.context.preferences.addons['cycles'].preferences
    try: pr.compute_device_type='OPTIX'; pr.get_devices(); [setattr(v,'use',True) for v in pr.devices]; s.cycles.device='GPU'
    except Exception as x: print(x)
    s.view_settings.view_transform='AgX'; s.render.resolution_x=s.render.resolution_y=640; s.render.image_settings.file_format='PNG'; f=out+'.%d.png'%n; s.render.filepath=f; bpy.ops.render.render(write_still=True); R.append(f)
import subprocess; subprocess.run(['python','-c','''
import sys; from PIL import Image
o,c=sys.argv[1],int(sys.argv[2]); F=sys.argv[3:]; r=(len(F)+c-1)//c; S=Image.new("RGB",(c*640,r*640))
for i,f in enumerate(F): S.paste(Image.open(f).convert("RGB"),(i%c*640,i//c*640))
S.save(o,quality=88)''',out,str(C),*R]); [os.remove(f) for f in R if os.path.exists(f)]; print('VIEW',out)
