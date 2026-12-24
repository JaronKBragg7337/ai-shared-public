# a quick look at a piece BEFORE baking it: blender -b --python s_try.py -- out.jpg cols s_15:shelf-of-books@az,eh,zoom[,targetz[,targetx]] ...   (several looks at one id are built once)
import sys,os; HERE_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE_)
A=sys.argv[sys.argv.index('--')+1:]; sys.argv=[*sys.argv[:sys.argv.index('--')],'--','none']
import bpy,math,importlib,subprocess,traceback; from mathutils import Vector,Matrix; import shelf,s_lib
out,C=A[0],int(A[1]); J={}
for n,q in enumerate(A[2:]): a,p=q.split('@'); J.setdefault(a,[]).append((n,[float(v) for v in p.split(',')]))
R={}
def look(id,obs,views):
    s=bpy.context.scene; s.world=s.world or bpy.data.worlds.new('w'); w=s.world; w.use_nodes=True; bg=next((n for n in w.node_tree.nodes if n.type=='BACKGROUND'),None) or w.node_tree.nodes.new('ShaderNodeBackground'); ot=next((n for n in w.node_tree.nodes if n.type=='OUTPUT_WORLD'),None) or w.node_tree.nodes.new('ShaderNodeOutputWorld'); w.node_tree.links.new(bg.outputs[0],ot.inputs[0]); bg.inputs[0].default_value=(.75,.80,.88,1); bg.inputs[1].default_value=.55; shelf.gpu(); bpy.context.view_layer.update(); print('TRIS',id,sum(shelf.tris(o) for o in obs))
    P=[o.matrix_world@Vector(c) for o in obs for c in o.bound_box]; lo=Vector([min(v[i] for v in P) for i in range(3)]); hi=Vector([max(v[i] for v in P) for i in range(3)]); d=hi-lo; r=d.length/2; print('SIZE',id,[round(v,3) for v in d]); [setattr(o,'hide_render',o not in obs) for o in s.objects]
    L=bpy.data.objects.new('l',bpy.data.lights.new('l','SUN')); L.data.energy=3.2; L.data.angle=.05; L.data.color=(1,.95,.87); L.rotation_euler=(math.radians(48),0,math.radians(-38)); s.collection.objects.link(L); bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,lo.z-.002)); g=bpy.context.object; m=bpy.data.materials.new('g'); m.use_nodes=True; m.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.42,.40,.37,1); g.data.materials.append(m)
    for n,p in views:
        az,eh,zm=p[:3]; c=(lo+hi)/2
        if len(p)>3: c.z=lo.z+d.z*p[3]
        if len(p)>4: c.x=lo.x+d.x*p[4]
        if len(p)>5: c.y=lo.y+d.y*p[5]
        cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); s.collection.objects.link(cam); s.camera=cam; cam.data.lens=50; D=r/zm*3.0; e=math.radians(az); pos=Vector((c.x+math.sin(e)*-D,c.y-math.cos(e)*D,lo.z+d.z*eh)); cam.location=pos; cam.rotation_euler=(c-pos).to_track_quat('-Z','Y').to_euler(); cam.data.clip_start=.01
        s.render.engine='CYCLES'; s.cycles.samples=24; s.cycles.use_denoising=True; s.view_settings.view_transform='AgX'; s.view_settings.exposure=0; s.render.resolution_x=s.render.resolution_y=640; s.render.image_settings.file_format='PNG'; f=out+'.%d.png'%n; s.render.filepath=f; bpy.ops.render.render(write_still=True); R[n]=f
for a,views in J.items():
    sc,id=a.split(':')
    try:
        s_lib.reset()
        shelf.finish=lambda id_,obs,**k:look(id_,[o for o in obs if o.type=='MESH' and len(o.data.polygons)],views); m=importlib.import_module(sc); m.finish=s_lib.finish if not hasattr(m,'finish') else m.finish; m.IT[id](id)
    except Exception: print('FAILED',a); traceback.print_exc()
if R: subprocess.run(['python','-c','''
import sys; from PIL import Image
o,c=sys.argv[1],int(sys.argv[2]); F=sys.argv[3:]; r=(len(F)+c-1)//c; S=Image.new("RGB",(c*640,r*640))
for i,f in enumerate(F): S.paste(Image.open(f).convert("RGB"),(i%c*640,i//c*640))
S.save(o,quality=88)''',out,str(C),*[R[n] for n in sorted(R)]]); [os.remove(f) for f in R.values()]; print('VIEW',out)
