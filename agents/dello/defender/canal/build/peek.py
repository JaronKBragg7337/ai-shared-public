import bpy,sys,os,json
S=os.path.dirname(os.path.abspath(__file__))+'/../../../the-mall/site/mall/assets/shelf/'
for n in 'city-sedan city-suv ashgrove-family-car fire-hydrant old-cash-register chest-of-drawers nightstand-lamp ashgrove-bed white-oak-chair street-litter-bin museum-parking-meter park-bench-iron desk-lamp wall-clock mid-century-lounge-chair fiddle-leaf-tree museum-rain-sedan'.split():
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=S+n+'.glb'); bpy.context.view_layer.update(); V=[<email> for o in bpy.data.objects if o.type=='MESH' for v in o.data.vertices]; t=sum(len(p.vertices)-2 for o in bpy.data.objects if o.type=='MESH' for p in o.data.polygons)
    print('PEEK',n,t,[(round(min(v[i] for v in V),2),round(max(v[i] for v in V),2)) for i in range(3)],[(o.name,[round(c,2) for c in o.matrix_world.translation]) for o in bpy.data.objects][:9],[i.name for i in bpy.data.images])
