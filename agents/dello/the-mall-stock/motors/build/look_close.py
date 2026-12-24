# close-ups of the finished files:  run.sh build/look_close.py out.jpg id@vx,vy,vz@zoom@fx,fy,fz ...    v = where the camera sits, zoom 1 = whole thing, f = what it looks at (0..1 of the box)   (LOOK=get reads the download files)
import sys,os,math,subprocess; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from shelf import *
out,*sh=sys.argv[sys.argv.index('--')+1:]; T=os.environ['MALL_TMP']+'/look/'; L=[]
for n,q in enumerate(sh):
    id,v,z,f=(q.split('@')+['1','.5,.5,.5'][q.count('@')-1:])[:4]; reset(); gpu(); s=bpy.context.scene; s.cycles.samples=32; s.cycles.use_denoising=True; s.cycles.transparent_max_bounces=96; s.render.resolution_x=s.render.resolution_y=640; s.view_settings.view_transform='AgX'; s.view_settings.exposure=.9; s.render.image_settings.file_format='PNG'
    p=SITE+('get/' if os.environ.get('LOOK','get')=='get' else 'assets/shelf/')+id+'.glb'
    if not os.path.exists(p): print('NOTE missing',id); continue
    obs=load(p); P=np.array([tuple(o.matrix_world@Vector(c)) for o in obs for c in o.bound_box]); lo,hi=P.min(0),P.max(0); R=float(np.linalg.norm(hi-lo))/2; c=Vector([lo[i]+(hi[i]-lo[i])*float(t) for i,t in enumerate(f.split(','))])
    s.world=s.world or bpy.data.worlds.new('w'); w=s.world; w.use_nodes=True; bg=next((k for k in w.node_tree.nodes if k.type=='BACKGROUND'),None) or w.node_tree.nodes.new('ShaderNodeBackground'); wo=next((k for k in w.node_tree.nodes if k.type=='OUTPUT_WORLD'),None) or w.node_tree.nodes.new('ShaderNodeOutputWorld'); w.node_tree.links.new(bg.outputs[0],wo.inputs[0]); bg.inputs[0].default_value=(.80,.80,.80,1); bg.inputs[1].default_value=.9
    l=bpy.data.lights.new('l','SUN'); l.energy=2.2; l.angle=.2; lo_=bpy.data.objects.new('l',l); lo_.rotation_euler=(.7,-.35,.2); s.collection.objects.link(lo_)
    cd=bpy.data.cameras.new('c'); cd.lens=70; co=bpy.data.objects.new('c',cd); s.collection.objects.link(co); s.camera=co; cd.clip_end=R*60; cd.clip_start=R*.003; d=Vector([float(t) for t in v.split(',')]).normalized(); co.location=c+d*R*3.4/float(z); co.rotation_euler=(c-co.location).to_track_quat('-Z','Y').to_euler(); s.render.filepath=T+'c_%s_%d.png'%(out[:-4],n); bpy.ops.render.render(write_still=True); L.append(s.render.filepath)
subprocess.run(['python','-c',"""import sys,math
from PIL import Image
o,*L=sys.argv[1:]; n=len(L); w=min(4,max(2,math.ceil(math.sqrt(n)))) if n>1 else 1; S=Image.new('RGB',(w*640,math.ceil(n/w)*640),(40,38,36))
for i,f in enumerate(L): S.paste(Image.open(f).convert('RGB'),(i%w*640,i//w*640))
S.save(o,quality=88)""",T+out,*L],check=True); print('NOTE wrote',T+out)
