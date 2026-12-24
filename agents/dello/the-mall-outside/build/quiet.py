# takes the grain out of the baked light with Blender's own denoiser. blender -b --python quiet.py -- <folder with lm_*.npy>
import bpy,sys,os,glob,time,numpy as np
T=sys.argv[sys.argv.index('--')+1]; t0=time.time(); sc=bpy.context.scene
ng=bpy.data.node_groups.new('q','CompositorNodeTree'); sc.compositing_node_group=ng; ng.interface.new_socket('Image',in_out='OUTPUT',socket_type='NodeSocketColor'); I=ng.nodes.new('CompositorNodeImage'); D=ng.nodes.new('CompositorNodeDenoise'); O=ng.nodes.new('NodeGroupOutput'); ng.links.new(I.outputs[0],D.inputs[0]); ng.links.new(D.outputs[0],O.inputs[0])
for i in D.inputs: print('IN',i.name,getattr(i,'default_value',None))
for i in D.inputs:
    if i.name=='HDR': i.default_value=True
sc.render.use_compositing=True; sc.render.image_settings.file_format='OPEN_EXR'; sc.render.image_settings.color_depth='32'; sc.view_settings.view_transform='Raw'; sc.render.resolution_percentage=100; sc.render.engine='CYCLES'; sc.cycles.samples=1
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera=cam
for f in sorted(glob.glob(T+'/lm_*.npy')):
    if f.endswith('_q.npy'): continue
    a=np.load(f).astype(np.float32); n=a.shape[0]; im=bpy.data.images.new('i',n,n,float_buffer=True); im.colorspace_settings.name='Non-Color' if 'Non-Color' in [q.identifier for q in bpy.types.ColorManagedInputColorspaceSettings.bl_rna.properties['name'].enum_items] else im.colorspace_settings.name; im.pixels.foreach_set(np.concatenate([a,np.ones((n,n,1),np.float32)],2).ravel()); im.update(); I.image=im; sc.render.resolution_x=sc.render.resolution_y=n; sc.render.filepath=T+'/q.exr'; bpy.ops.render.render(write_still=True)
    r=bpy.data.images.load(T+'/q.exr',check_existing=False); r.colorspace_settings.name=im.colorspace_settings.name; b=np.empty(n*n*4,np.float32); r.pixels.foreach_get(b); b=b.reshape(n,n,4)[...,:3]; print('QUIET',os.path.basename(f),n,'mean',a.mean().round(4),b.mean().round(4),'diff',np.abs(a-b).mean().round(4),round(time.time()-t0,1),'s',flush=True); np.save(f[:-4]+'_q.npy',b.astype(np.float16)); bpy.data.images.remove(im); bpy.data.images.remove(r)
