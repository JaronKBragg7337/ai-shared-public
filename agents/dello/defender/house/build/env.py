# round pictures of each room for reflections.  blender -b --python env.py -- court,hall,front,jury
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode=True; import bpy,math,time,numpy as np; from mathutils import Matrix; T0=time.time(); A=sys.argv[sys.argv.index('--')+1:]; R_=os.path.dirname(os.path.abspath(__file__))+'/../out/'
bpy.ops.wm.open_mainfile(filepath=R_+'house.blend'); import mats; mats.gpu(); sc=bpy.context.scene; L=mats.Lights(sc); mats.setup(L,True)
P=dict(court=(0,0,2.0),hall=(0,-13.6,2.0),jury=(10,8,1.6),front=(0,-28.6,.6)); G=dict(front=(1,1,0,0),hall=(5,3,0,1.0),court=(7,4.5,0,1.0),jury=(4,2.2,0,1.1))
c=bpy.data.cameras.new('p'); c.type='PANO'
try: c.panorama_type='EQUIRECTANGULAR'
except Exception: c.cycles.panorama_type='EQUIRECTANGULAR'
o=bpy.data.objects.new('p',c); sc.collection.objects.link(o); sc.camera=o; o.rotation_euler=(math.pi/2,0,-math.pi/2); c.clip_start=.05; c.clip_end=400
sc.render.resolution_x,sc.render.resolution_y=768,384; sc.cycles.samples=220; sc.cycles.use_denoising=True; sc.cycles.denoiser='OPENIMAGEDENOISE'; sc.cycles.max_bounces=8; sc.cycles.diffuse_bounces=5; sc.cycles.sample_clamp_indirect=6; sc.view_settings.view_transform='Raw'; sc.render.image_settings.file_format='OPEN_EXR'; sc.render.image_settings.color_depth='32'
for g in A[0].split(','):
    s,a,b,l=G[g]; o.location=P[g]; L.set(s,a,b,l,(.92,.98,1.06),(1.3,1.2,1.02),(1,1,1),(1,.80,.56)); f=os.path.abspath(R_+'e_'+g+'.exr'); sc.render.filepath=f; bpy.ops.render.render(write_still=True); im=bpy.data.images.load(f); im.colorspace_settings.name='Non-Color'; w,h=im.size; x=np.empty(w*h*4,np.float32); im.pixels.foreach_get(x); x=x.reshape(h,w,4)[::-1,:,:3]; np.save(R_+'e_'+g+'.npy',x.astype(np.float16)); print('ENV',g,x.mean((0,1)).round(3),np.percentile(x,[50,90,99,100]).round(2),round(time.time()-T0,1),'s',flush=True)
