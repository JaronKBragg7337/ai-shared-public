import bpy,sys,numpy as np
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=sys.argv[-1])
for o in bpy.data.objects:
    if o.type!='MESH': continue
    me=o.data; A={}
    for p in me.polygons: n=me.materials[p.material_index].name; a=A.setdefault(n,[0,0]); a[0]+=p.area; a[1]+=1
    u=np.empty(len(me.loops)*2,np.float32); L=me.uv_layers[1].data if len(me.uv_layers)>1 else me.uv_layers[0].data; L.foreach_get('uv',u); u=u.reshape(-1,2); q=0
    for p in me.polygons: t=u[p.loop_start:p.loop_start+p.loop_total]; q+=abs(float(np.sum(t[:,0]*np.roll(t[:,1],-1)-np.roll(t[:,0],-1)*t[:,1])))/2
    print('AREA',o.name,{k:(round(v[0]),v[1]) for k,v in A.items()},'uv',round(q,4))
