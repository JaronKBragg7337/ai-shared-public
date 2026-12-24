# quick sheet of raw model files: run.sh raw.py out.jpg cols file[#node] ...   (workbench, two views each: front-left, back-right)
import sys,os,math; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from w_common import *
a=sys.argv[sys.argv.index('--')+1:]; out,c,F=a[0],int(a[1]),a[2:]; T=os.environ['MALL_TMP']+'/look/'; L=[]; N_=[]
for i,f in enumerate(F):
    f,_,node=f.partition('#'); bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.engine='BLENDER_WORKBENCH'; s.display.shading.light='STUDIO'; s.display.shading.color_type='TEXTURE' if not os.environ.get('MATC') else 'MATERIAL'; s.display.shading.show_cavity=True; s.render.resolution_x=s.render.resolution_y=300; s.render.image_settings.file_format='PNG'
    if f.endswith('.obj'): b=set(bpy.data.objects); bpy.ops.wm.obj_import(filepath=f); n=[o for o in bpy.data.objects if o not in b and o.type=='MESH']
    elif f.endswith('.blend'): bpy.ops.wm.open_mainfile(filepath=f); n=[o for o in bpy.data.objects if o.type=='MESH']; s=bpy.context.scene
    else: n=load(f)
    if node: keep=family(bpy.data.objects[node]); [bpy.data.objects.remove(o) for o in n if o not in keep]; n=keep
    bpy.context.view_layer.update(); P=[o.matrix_world@Vector(q) for o in n for q in o.bound_box]; lo=Vector(map(min,zip(*P))); hi=Vector(map(max,zip(*P))); m=(lo+hi)/2; r=(hi-lo).length/2
    cd=bpy.data.cameras.new('c'); cd.lens=60; o=bpy.data.objects.new('c',cd); s.collection.objects.link(o); s.camera=o; cd.clip_end=r*50; cd.clip_start=r*.01
    for v in ((-.9,-1.5,.7),(1.1,1.3,.7)):
        v=Vector(v).normalized(); o.location=m+v*r*3.2; o.rotation_euler=(m-o.location).to_track_quat('-Z','Y').to_euler(); s.render.filepath=T+'raw_%d.png'%len(L); bpy.ops.render.render(write_still=True); L.append(s.render.filepath)
    N_.append((os.path.basename(f)+(' '+node if node else ''))[:30]+' %s'%[round(v,1) for v in hi-lo]+' t%d'%sum(tris(q) for q in n))
subprocess.run(['python','-c',"""
import sys,json; from PIL import Image,ImageDraw
out,c,N,*L=sys.argv[1:]; c=int(c); N=json.loads(N); n=len(N); s=190; r=(n+c-1)//c; S=Image.new('RGB',(c*(2*s+4),r*(s+16)),(30,28,26)); D=ImageDraw.Draw(S)
for i in range(n):
    for k in range(2): S.paste(Image.open(L[i*2+k]).convert('RGB').resize((s,s)),(i%c*(2*s+4)+k*s,i//c*(s+16)))
    D.text((i%c*(2*s+4)+3,i//c*(s+16)+s+2),N[i],fill=(255,240,220))
S.save(out,quality=88)
""",T+out,str(c),json.dumps(N_),*L],check=True)
