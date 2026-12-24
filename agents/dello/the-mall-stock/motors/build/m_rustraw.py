# quick look at every Rustfall shape (workbench)
from m_rust import *
import subprocess
A=load(RAW); G={}
for o in A: G.setdefault(o.name.split('|')[0],[]).append(o)
s=bpy.context.scene; s.render.engine='BLENDER_WORKBENCH'; s.display.shading.light='STUDIO'; s.display.shading.color_type='MATERIAL'; s.display.shading.show_cavity=True; s.render.resolution_x=s.render.resolution_y=300; s.render.image_settings.file_format='PNG'
import colorsys
for i,m in enumerate(bpy.data.materials):
    if m.name.startswith('S_'): m.diffuse_color=(*colorsys.hsv_to_rgb((i*.37)%1,.35,.7),1)
    elif m.use_nodes:
        b=next((q for q in m.node_tree.nodes if q.type=='BSDF_PRINCIPLED'),None)
        if b: m.diffuse_color=b.inputs['Base Color'].default_value
cd=bpy.data.cameras.new('c'); cd.lens=60; c=bpy.data.objects.new('c',cd); s.collection.objects.link(c); s.camera=c; L=[];N_=[]
for k,obs in G.items():
    for o in A: o.hide_render=o not in obs
    lo,hi=bounds(obs); lo,hi=Vector(lo),Vector(hi); m=(lo+hi)/2; r=(hi-lo).length/2; cd.clip_end=r*50; cd.clip_start=r*.01; mm=sorted({q.name.split('.')[0] for o in obs for q in o.data.materials}); print('NOTE',k,[round(v,1) for v in hi-lo],[round(v,1) for v in lo],total(obs),' '.join(q for q in mm if q.startswith('S_')))
    for v in ((-.9,-1.5,.7),(1.1,1.3,.7)):
        v=Vector(v).normalized(); c.location=m+v*r*3.2; c.rotation_euler=(m-c.location).to_track_quat('-Z','Y').to_euler(); s.render.filepath=os.environ['MALL_TMP']+'/look/rr_%d.png'%len(L); bpy.ops.render.render(write_still=True); L.append(s.render.filepath)
    N_.append(k+' %s t%d'%([round(v,1) for v in hi-lo],total(obs)))
subprocess.run(['python','-c',"""
import sys,json; from PIL import Image,ImageDraw
out,c,N,*L=sys.argv[1:]; c=int(c); N=json.loads(N); n=len(N); s=230; r=(n+c-1)//c; S=Image.new('RGB',(c*(2*s+4),r*(s+16)),(30,28,26)); D=ImageDraw.Draw(S)
for i in range(n):
    for k in range(2): S.paste(Image.open(L[i*2+k]).convert('RGB').resize((s,s)),(i%c*(2*s+4)+k*s,i//c*(s+16)))
    D.text((i%c*(2*s+4)+3,i//c*(s+16)+s+2),N[i],fill=(255,240,220))
S.save(out,quality=88)
""",os.environ['MALL_TMP']+'/look/rustraw.jpg','4',json.dumps(N_),*L],check=True)
