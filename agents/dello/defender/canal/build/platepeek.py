import bpy,sys,os,numpy as np
S=os.path.dirname(os.path.abspath(__file__))+'/../../../the-mall/site/mall/assets/shelf/'
bpy.ops.import_scene.gltf(filepath=S+'ashgrove-family-car.glb'); bpy.context.view_layer.update()
im={i.name.split('_')[-2]:np.array(i.pixels[:],np.float32).reshape(i.size[1],i.size[0],-1) for i in bpy.data.images if i.name.endswith('_s')}
for o in bpy.data.objects:
    if o.type=='MESH' and len(o.data.vertices)<=8:
        me=o.data; u=me.uv_layers[0].data
        for p in me.polygons: q=sum((np.array(u[l].uv) for l in p.loop_indices))/p.loop_total; f=lambda a:a[int(q[1]*a.shape[0]),int(q[0]*a.shape[1]),:3].round(2); print('PL',o.name,[tuple(round(c,3) for c in <email>[v].co) for v in p.vertices],q.round(3),f(im['c']),f(im['orm']))
