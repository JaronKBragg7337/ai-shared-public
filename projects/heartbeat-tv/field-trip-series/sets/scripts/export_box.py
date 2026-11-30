# Export one black-box style (closed) as a single static FBX for the Unreal scale shot.
#   blender -b --python export_box.py -- A      -> sets/assets/box_A.fbx
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import box as BX
st = (sys.argv[sys.argv.index("--") + 1:] + ["A"])[0] if "--" in sys.argv else "A"
reset(); BX.build_box(st, "closed")
dg = bpy.context.evaluated_depsgraph_get(); keep = []
for o in list(bpy.data.objects):
    if o.type != "MESH": continue
    me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); me.transform(o.matrix_world)
    n = bpy.data.objects.new(o.name + "_x", me); bpy.context.collection.objects.link(n); keep.append(n)
for o in list(bpy.data.objects):
    if o not in keep: bpy.data.objects.remove(o)
bpy.ops.object.select_all(action="DESELECT")
for o in keep: o.select_set(True)
bpy.context.view_layer.objects.active = keep[0]; bpy.ops.object.join(); keep[0].name = "SM_BlackBox_" + st
out = os.path.join(HERE, "assets"); os.makedirs(out, exist_ok=True)
bpy.ops.export_scene.fbx(filepath=os.path.join(out, "box_%s.fbx" % st), use_selection=True, object_types={"MESH"}, apply_unit_scale=True,
                         apply_scale_options="FBX_SCALE_ALL", mesh_smooth_type="FACE", use_mesh_modifiers=True)
print("EXPORTED", os.path.join(out, "box_%s.fbx" % st))
