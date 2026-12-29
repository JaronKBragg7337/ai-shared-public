# blender -b --python gear_bake.py -- gear|loot : soft dark in the corners for the loose things, kept in their colours. Each thing is baked alone
import sys, os, time, math; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.dont_write_bytecode=True
import bpy, numpy as np; arg=sys.argv[sys.argv.index('--')+1:]; t0=time.time(); OUT=HERE+'/../out/'; bpy.ops.wm.read_factory_settings(use_empty=True)
import gear, far; from flat import *
s=bpy.context.scene; s.render.engine='CYCLES'; p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='OPTIX'; p.get_devices(); [setattr(d,'use',d.type=='OPTIX') for d in p.devices]; s.cycles.device='GPU'; s.world=bpy.data.worlds.new('w'); s.cycles.samples=64; s.render.bake.target='VERTEX_COLORS'
for what in arg:
    G=gear.gear_all() if what=='gear' else far.far_all() if what=='far' else gear.loot_all(); M=flatten(G); ao=np.ones((len(M.P),3),np.float32); grp={n:(n[:3].replace('th1','A1').replace('th2','A2').replace('th3','A3') if n.startswith('th') and '_' in n else 'A'+n[-1] if n.startswith('thumper') else n) for n in M.names}; OB={}
    for oi,n in enumerate(M.names):
        q=np.nonzero(M.ob==oi)[0]; me=bpy.data.meshes.new(n); me.from_pydata(M.P[q].reshape(-1,3).tolist(),[],[(3*i,3*i+1,3*i+2) for i in range(len(q))]); me.materials.append(bpy.data.materials.new(n)); me.polygons.foreach_set('use_smooth',[True]*len(q)); me.normals_split_custom_set(M.N[q].reshape(-1,3).tolist()); a=me.color_attributes.new('ao','FLOAT_COLOR','CORNER'); me.color_attributes.active_color=a; o=bpy.data.objects.new(n,me); s.collection.objects.link(o); OB[n]=(o,q)
    for g in sorted(set(grp.values())):
        sz=0
        for n,(o,q) in OB.items(): on=grp[n]==g; o.hide_render=not on; o.select_set(on); sz=max(sz,float(np.ptp(M.P[q].reshape(-1,3),0).max())) if on else sz
        bpy.context.view_layer.objects.active=next(o for n,(o,q) in OB.items() if grp[n]==g); s.world.light_settings.distance=min(.6,sz*.45); bpy.ops.object.bake(type='AO')
    for n,(o,q) in OB.items(): a=np.empty(len(q)*12,np.float32); o.data.color_attributes['ao'].data.foreach_get('color',a); ao[q]=a.reshape(-1,3,4)[...,0]; bpy.data.objects.remove(o)
    M.U1=M.Um; save(M,OUT+'geo_%s.npz'%what); np.save(OUT+'ao_%s.npy'%what,ao); print('SAY baked',what,len(M.P),'triangles',round(time.time()-t0),'s')
