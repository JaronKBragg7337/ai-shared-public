# bake the light, one kind at a time.  blender -b --python bake.py -- court[,hall..] sky,a,b,lamp size_factor samples
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode=True; import bpy,math,time,numpy as np; T0=time.time(); A=sys.argv[sys.argv.index('--')+1:]; R_=os.path.dirname(os.path.abspath(__file__))+'/../out/'
bpy.ops.wm.open_mainfile(filepath=R_+'house.blend'); import mats; mats.gpu(); sc=bpy.context.scene; L=mats.Lights(sc); mats.setup(L,False); SZ=dict(court=2048,hall=2048,front=2048,jury=1024); FS=float(A[2]) if len(A)>2 else 1; SP=int(A[3]) if len(A)>3 else 160
sc.cycles.max_bounces=8; sc.cycles.diffuse_bounces=6; sc.cycles.transparent_max_bounces=24; sc.cycles.sample_clamp_indirect=6; sc.cycles.use_adaptive_sampling=False
UN={'glow','glass','view','lay','dark'}
for g in A[0].split(','):
    n=int(SZ[g]*FS); obs=[o for o in sc.objects if o.type=='MESH' and o.get('grp')==g]; [o.select_set(False) for o in sc.objects]
    for o in obs: o.select_set(True)
    bpy.context.view_layer.objects.active=obs[0]; bpy.ops.object.join(); ob=bpy.context.view_layer.objects.active; me=ob.data; im=bpy.data.images.new('b_'+g,n,n,float_buffer=True); own=[]; seen={}
    for i,m in enumerate(me.materials):     # its own copies, so the other rooms keep theirs
        q=seen.get(m.name) or m.copy(); seen[m.name]=q; me.materials[i]=q; nt=q.node_tree; t=nt.nodes.new('ShaderNodeTexImage'); 
        t.image=im if m.name.split('.')[0] not in UN else (bpy.data.images.get('junk') or bpy.data.images.new('junk',8,8)); [setattr(x,'select',False) for x in nt.nodes]; t.select=True; nt.nodes.active=t
        for e in list(L.glow): 
            if e.id_data==m.node_tree: L.glow.append(next(x for x in nt.nodes if x.type=='EMISSION'))
        for e,z in list(L.lay):
            if e.id_data==m.node_tree: L.lay.append((next(x for x in nt.nodes if x.type=='EMISSION'),1))
    me.uv_layers.active=me.uv_layers['lm']
    for w in A[1].split(','):
        L.set(**{'sky':dict(sky=1),'a':dict(a=1),'b':dict(b=1),'lamp':dict(lamp=1)}[w]); sc.cycles.samples=SP if w!='lamp' else int(SP*1.0); sc.cycles.seed=3
        bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},uv_layer='lm',margin=8,margin_type='EXTEND',use_clear=True); a=np.empty(n*n*4,np.float32); im.pixels.foreach_get(a); a=a.reshape(n,n,4)[...,:3]; np.save(R_+'lm_%s_%s.npy'%(g,w),a.astype(np.float16)); print('BAKED',g,w,n,'mean',a.mean((0,1)).round(4),'p50',round(float(np.percentile(a,50)),4),'p99',round(float(np.percentile(a,99)),3),'p99.9',round(float(np.percentile(a,99.9)),3),round(time.time()-T0,1),'s',flush=True)
