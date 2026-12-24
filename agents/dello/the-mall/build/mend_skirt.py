# the skirting boards borrow the light of the wall just above them (their own patch of the light picture is one or two dots high and looks blotchy)
# blender -b --python build/mend_skirt.py
import bpy,os; H=os.path.dirname(os.path.abspath(__file__))
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.geometry import barycentric_transform
for NAME,Z0 in(('low',0.),('up',5.5)):
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=H+'/kept/%s.before-1050.glb'%NAME); O=[o for o in bpy.context.scene.objects if o.type=='MESH']; done=miss=split=0
    for o in O:
        me=o.data
        if len(me.uv_layers)<2 or not me.color_attributes: continue
        mw=o.matrix_world; P=[<email> for v in me.vertices]; F=[tuple(p.vertices) for p in me.polygons]; bv=BVHTree.FromPolygons(P,F); uv=me.uv_layers[1].data; ca=me.color_attributes[0]; new={}
        mats=[m.name.split('.')[0] for m in me.materials]
        for p in me.polygons:
            if mats[p.material_index]!='vc': continue
            c=[P[v] for v in p.vertices]; zs=[q.z for q in c]
            if min(zs)<Z0-.03 or max(zs)>Z0+.135 or max(zs)-min(zs)<.1: continue
            n=(c[1]-c[0]).cross(c[2]-c[0]).normalized()
            if abs(n.z)>.1: continue
            L=max((a-b).length for a in c for b in c)
            if L<1.2: continue
            m=sum(c,Vector())/len(c); out=[]
            def at(q,top):
                q=q+(Vector((m.x,m.y,q.z))-q).normalized()*.04; s=Vector((q.x,q.y,Z0+(.34 if top else .22)))
                for d in(n,-n):   # the wall is right behind the board
                    hit=bv.ray_cast(s+d*.10,-d,.16)
                    if hit[0] is None or hit[2]==p.index: continue
                    f=me.polygons[hit[2]]; a=[P[v] for v in f.vertices[:3]]; u=[Vector((*uv[l].uv,0)) for l in list(f.loop_indices)[:3]]; w=barycentric_transform(hit[0],*a,*u); return (w.x,w.y)
            for q,z in zip(c,zs): out.append(at(q,z>Z0+.06))
            if any(k is None for k in out): miss+=1; continue
            mid=at(m,True); mid2=at(m,False); a=np.mean(out,0)
            if mid is None or np.abs(a-(np.array(mid)+np.array(mid2))/2).max()>.004: split+=1; continue
            new[p.index]=out
        for i,out in new.items():
            for l,w in zip(me.polygons[i].loop_indices,out): uv[l].uv=w
        done+=len(new)
    dst=H+'/../site/mall/assets/core/%s.glb'%NAME
    if done: bpy.ops.export_scene.gltf(filepath=dst,export_format='GLB',use_selection=False,export_yup=True,export_extras=True,export_apply=False,export_materials='EXPORT',export_image_format='NONE',export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_animations=False,export_cameras=False,export_lights=False,export_draco_mesh_compression_enable=True,export_draco_mesh_compression_level=6,export_draco_position_quantization=14,export_draco_normal_quantization=9,export_draco_texcoord_quantization=13,export_draco_color_quantization=9)
    print('SKIRT',NAME,'done',done,'no wall behind',miss,'across a seam',split,os.path.getsize(dst),'was',os.path.getsize(H+'/kept/%s.before-1050.glb'%NAME))
