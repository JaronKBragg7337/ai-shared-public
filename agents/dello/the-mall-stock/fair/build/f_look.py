# list what a glb holds: blender -b --python f_look.py -- file.glb
import bpy,sys
from mathutils import Vector
a=sys.argv[sys.argv.index('--')+1:]
for f in a:
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=f); bpy.context.view_layer.update(); print('FILE',f)
    def rec(o,d):
        s=''
        if o.type=='MESH':
            P=[o.matrix_world@Vector(c) for c in o.bound_box]; lo=Vector(map(min,zip(*P))); hi=Vector(map(max,zip(*P))); s='tris %d size %s at %s mats %s cols %s'%(sum(len(p.vertices)-2 for p in o.data.polygons),[round(v,2) for v in hi-lo],[round(v,2) for v in (lo+hi)/2],[m.name if m else None for m in o.data.materials],[c.name for c in o.data.color_attributes])
        print('  '*d,'-',o.type,o.name,[round(v,2) for v in o.matrix_world.to_translation()],s)
        for c in o.children: rec(c,d+1)
    for o in bpy.context.scene.objects:
        if o.parent is None: rec(o,0)
    for m in bpy.data.materials:
        if not m.node_tree: continue
        b=next((n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None)
        if b: print('  MAT',m.name,[round(v,2) for v in b.inputs['Base Color'].default_value],'r',round(b.inputs['Roughness'].default_value,2),'m',round(b.inputs['Metallic'].default_value,2),'links',[(l.to_socket.name,l.from_node.type,getattr(getattr(l.from_node,'image',None),'name',None)) for l in m.node_tree.links if l.to_node==b],'e',round(b.inputs['Emission Strength'].default_value,2))
