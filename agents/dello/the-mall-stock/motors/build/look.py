# contact sheet of the SHELF files (what the mall shows), three sides each:  run.sh look.py out.jpg id id ...   (LOOK=get reads the download files)
import sys,os,math,subprocess; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from shelf import *
out,*ids=sys.argv[sys.argv.index('--')+1:]; T=os.environ['MALL_TMP']+'/look/'; V=[(-.9,-1.5,.6),(1.2,1.2,.7),(0,-1,.12)]; L=[]
for id in ids:
    reset(); gpu(); s=bpy.context.scene; s.cycles.samples=20; s.cycles.use_denoising=True; s.cycles.transparent_max_bounces=96; s.render.resolution_x=s.render.resolution_y=360; s.view_settings.view_transform='AgX'; s.view_settings.exposure=.9; s.render.image_settings.file_format='PNG'
    f=SITE+('get/' if os.environ.get('LOOK')=='get' else 'assets/shelf/')+id+'.glb'
    if not os.path.exists(f): print('NOTE missing',id); continue
    obs=load(f); P=np.array([tuple(o.matrix_world@Vector(c)) for o in obs for c in o.bound_box]); lo,hi=P.min(0),P.max(0); c=Vector((lo+hi)/2); R=float(np.linalg.norm(hi-lo))/2
    w=s.world; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes.get('Background') or nt.nodes.new('ShaderNodeBackground'); g=nt.nodes.new('ShaderNodeTexGradient'); tc=nt.nodes.new('ShaderNodeTexCoord'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); mr=nt.nodes.new('ShaderNodeMapRange'); nt.links.new(tc.outputs[0],sp.inputs[0]); nt.links.new(sp.outputs[2],mr.inputs[0]); mr.inputs[1].default_value=-.3; mr.inputs[2].default_value=1; mr.inputs[3].default_value=.18; mr.inputs[4].default_value=1.1; nt.links.new(mr.outputs[0],bg.inputs[1]); bg.inputs[0].default_value=(1,.96,.9,1); wo=nt.nodes.get('World Output') or nt.nodes.new('ShaderNodeOutputWorld'); nt.links.new(bg.outputs[0],wo.inputs[0])
    l=bpy.data.lights.new('l','SUN'); l.energy=2.2; l.angle=.2; lo_=bpy.data.objects.new('l',l); lo_.rotation_euler=(.7,-.35,.2); s.collection.objects.link(lo_)
    cd=bpy.data.cameras.new('c'); cd.lens=70; co=bpy.data.objects.new('c',cd); s.collection.objects.link(co); s.camera=co; cd.clip_end=R*60; cd.clip_start=R*.01
    for i,v in enumerate(V):
        v=Vector(v).normalized(); co.location=c+v*R*3.4; co.rotation_euler=(c-co.location).to_track_quat('-Z','Y').to_euler(); s.render.filepath=T+'v_%s_%d.png'%(id,i); bpy.ops.render.render(write_still=True); L.append(s.render.filepath)
subprocess.run(['python',HERE+'/look2.py',T+out,*L],check=True)
