# near pictures of the shelf files: args  id:tx,ty,tz:dx,dy,dz:dist  (target, direction from it, metres)
from f_common import *
from shelf import _py
DONE=set()
for a in sys.argv[sys.argv.index('--')+1:]:
    n=a.split(':'); id=n[0]; t=Vector([float(q) for q in n[1].split(',')]); d=Vector([float(q) for q in n[2].split(',')]).normalized(); D=float(n[3]); reset(); o=load(SITE+'assets/shelf/%s.glb'%id); scn=bpy.context.scene; gpu(); w=scn.world; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes.get('Background') or nt.nodes.new('ShaderNodeBackground'); out=next((q for q in nt.nodes if q.type=='OUTPUT_WORLD'),None) or nt.nodes.new('ShaderNodeOutputWorld'); nt.links.new(bg.outputs[0],out.inputs[0]); bg.inputs[0].default_value=(.85,.85,.9,1); bg.inputs[1].default_value=.8
    l=bpy.data.lights.new('s','SUN'); l.energy=3; l.angle=.1; q=bpy.data.objects.new('s',l); q.rotation_euler=(math.radians(50),0,math.radians(-35)); scn.collection.objects.link(q)
    k=K('fl'); k.set((.42,.38,.34),.8); k.poly([(-60,-60,0),(60,-60,0),(60,60,0),(-60,60,0)],toward=(0,0,9)); k.build(); rk_materials()
    c=bpy.data.cameras.new('c'); c.lens=35; co=bpy.data.objects.new('c',c); co.location=t+d*D; co.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler(); c.clip_start=.01; c.clip_end=400; scn.collection.objects.link(co); scn.camera=co; scn.render.resolution_x=scn.render.resolution_y=640; scn.cycles.samples=32; scn.cycles.use_denoising=True; scn.cycles.transparent_max_bounces=64; scn.view_settings.view_transform='AgX'; scn.view_settings.exposure=.3; f=TMP+'/cl_%s.png'%id; i=2
    while os.path.exists(TMP+'/raw_%s.webp'%('cl_'+id if i==2 else 'cl%d_%s'%(i,id))) and ('cl_'+id if i==2 else 'cl%d_%s'%(i,id)) in DONE: i+=1
    nm='cl_'+id if i==2 else 'cl%d_%s'%(i,id); DONE.add(nm); scn.render.filepath=f; scn.render.image_settings.file_format='PNG'; bpy.ops.render.render(write_still=True); _py("import sys; from PIL import Image; Image.open(sys.argv[1]).convert('RGB').save(sys.argv[2],quality=88)",f,TMP+'/raw_%s.webp'%nm)
