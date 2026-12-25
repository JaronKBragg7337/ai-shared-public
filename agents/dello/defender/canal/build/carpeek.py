import bpy,sys,os,numpy as np
S=os.path.dirname(os.path.abspath(__file__))+'/../../../the-mall/site/mall/assets/shelf/'
for n in ('ashgrove-family-car','city-sedan','city-suv'):
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=S+n+'.glb'); im={}
    for i in bpy.data.images: w,h=i.size; im[i.name]=np.array(i.pixels[:],np.float32).reshape(h,w,-1)[...,:3]; print('IMG',n,i.name,w,h,i.colorspace_settings.name)
    for o in bpy.data.objects:
        if o.type!='MESH': continue
        me=o.data; print('OBJ',o.name,len(me.polygons),[m.name for m in me.materials]); u=np.empty(len(me.loops)*2,np.float32); me.uv_layers[0].data.foreach_get('uv',u); u=u.reshape(-1,2); c=next(v for k,v in im.items() if '_c' in k); orm=next((v for k,v in im.items() if 'orm' in k),None); D={}
        for p in me.polygons:
            q=u[p.loop_start:p.loop_start+p.loop_total].mean(0); f=lambda a:a[int(q[1]%1*a.shape[0])%a.shape[0],int(q[0]%1*a.shape[1])%a.shape[1]]; k=tuple(np.round(f(c)*10).astype(int))+((tuple(np.round(f(orm)[1:]*5).astype(int))) if orm is not None else ()); e=D.setdefault(k,[0,0,[]]); e[0]+=1; e[1]+=p.area; e[2].append(tuple(<email>))
        for k,(a,b,l) in sorted(D.items(),key=lambda t:-t[1][1])[:16]: l=np.array(l); print('  ',k,a,round(b,3),'lo',l.min(0).round(2),'hi',l.max(0).round(2))
