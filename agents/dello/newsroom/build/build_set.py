# The studio for the browser: our own Blender set (newsroom.glb) with its light painted in by Cycles, and Vex split into body + head.
import bpy, sys, os, math, json, numpy as np
from mathutils import Vector
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = ROOT + '/site/lab/newsroom-test/assets/'; SRC = 'C:/Users/lilli/Projects/necklace-unreal/'
WHAT = sys.argv[sys.argv.index('--') + 1:]
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
def T(x, y, z): return Vector((x, -z, y))
if 'vex' in WHAT:
    bpy.ops.import_scene.gltf(filepath=SRC + 'SetSource/Vex/vex.glb'); ob = [o for o in sc.objects if o.type == 'MESH']
    for o in ob:
        bpy.context.view_layer.objects.active = o; [x.select_set(False) for x in bpy.context.selected_objects]; o.select_set(True); bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
        z = [v.co.z for v in o.data.vertices]; print('VEXPART', o.name, [round(min(v.co[i] for v in o.data.vertices), 3) for i in range(3)], [round(max(v.co[i] for v in o.data.vertices), 3) for i in range(3)])
    b = max(ob, key=lambda o: len(o.data.vertices)); bpy.context.view_layer.objects.active = b; [x.select_set(False) for x in bpy.context.selected_objects]; b.select_set(True); bpy.ops.object.duplicate(); c = bpy.context.object; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=1e-5); bpy.ops.mesh.separate(type='LOOSE'); bpy.ops.object.mode_set(mode='OBJECT')
    for o in bpy.context.selected_objects: print('LOOSE', o.name, len(o.data.vertices), [round(min(v.co[i] for v in o.data.vertices), 3) for i in range(3)], [round(max(v.co[i] for v in o.data.vertices), 3) for i in range(3)])
    sys.exit()
sc.render.engine = 'CYCLES'; pr = bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type = 'OPTIX'; pr.get_devices()
for d in pr.devices: d.use = d.type != 'CPU'
sc.cycles.device = 'GPU'
bpy.ops.import_scene.gltf(filepath=SRC + 'SetSource/Newsroom/newsroom.glb'); ob = [o for o in sc.objects if o.type == 'MESH']
for o in ob:
    bpy.context.view_layer.objects.active = o; [x.select_set(False) for x in bpy.context.selected_objects]; o.select_set(True); bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    print('SET', o.name, o.material_slots[0].name, [round(min(v.co[i] for v in o.data.vertices), 2) for i in range(3)], [round(max(v.co[i] for v in o.data.vertices), 2) for i in range(3)])
GL = dict(BlueLED=((.18, .49, 1), 8 / 60), DeskLED=((.0, .012, .10), 8 / 60), StripBlue=((.18, .49, 1), 8 / 60), StripRed=((1, .1, .16), 8 / 60))
for m in bpy.data.materials:
    k = m.name.split('.')[0]; b = m.node_tree.nodes.get('Principled BSDF') if m.use_nodes else None
    if not b: continue
    if k in GL: b.inputs['Emission Color'].default_value = (*GL[k][0], 1); b.inputs['Emission Strength'].default_value = GL[k][1]
    if k in ('LEDWall', 'Monitor'):
        t = m.node_tree.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(SRC + 'NewsAudio/2026-12-22/walls/03.png'); m.node_tree.links.new(t.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = 4 / 60
def light(kind, loc, tgt, cd, size=1, size2=1, col=(1, 1, 1), cone=None):
    d = bpy.data.lights.new('l', kind); d.color = col
    if kind == 'AREA': d.shape = 'RECTANGLE'; d.size = size; d.size_y = size2; d.energy = cd * 3.14159 / 60      # candela to watts, set by eye against the show
    else: d.energy = cd * 12.566 / 60; d.spot_size = math.radians(cone * 2); d.spot_blend = .6; d.shadow_soft_size = .05
    o = bpy.data.objects.new('l', d); sc.collection.objects.link(o); o.location = loc; o.rotation_euler = (tgt - loc).to_track_quat('-Z', 'Y').to_euler(); return o
D = T(0, 1.15, -.6)
light('AREA', T(-2.2, 3.4, 3.2), D, 260, 1.4, 1.4, (1, .97, .93)); light('AREA', T(2.4, 3.2, 3.0), D, 120, 1.6, 1.6, (1, .98, .96)); light('AREA', T(0, 3.9, -2.6), D, 220, 1, 1, (.93, .96, 1)); light('AREA', T(-3.2, 2.4, -2.0), D, 90, .6, 1.2, (.92, .95, 1)); light('AREA', T(3.2, 2.4, -2.0), D, 90, .6, 1.2, (.92, .95, 1))
for i in range(9): x = -4 + i; light('SPOT', T(x, 4.1, -2.4), T(x * 1.1, 0, -3.8), 160, col=(.35, .5, 1) if i % 2 else (1, .18, .28), cone=16)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.0010, .0012, .0018, 1); w.node_tree.nodes['Background'].inputs[1].default_value = 1
# one object, light painted on its second set of picture coordinates
[x.select_set(False) for x in bpy.context.selected_objects]
for o in ob:
    if not o.data.uv_layers: o.data.uv_layers.new(name='UVMap')
    o.data.uv_layers[0].name = 'UVMap'; o.select_set(True)
bpy.context.view_layer.objects.active = ob[0]; bpy.ops.object.join(); S = bpy.context.object; S.name = 'set'
L = S.data.uv_layers.new(name='light'); S.data.uv_layers.active = L; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(60), island_margin=.003, area_weight=0); bpy.ops.object.mode_set(mode='OBJECT')
# the floor is 40 m wide: give it a small square of its own so the desk and chairs get the room
sizes = {}
import bmesh
bm = bmesh.new(); bm.from_mesh(S.data); uv = bm.loops.layers.uv['light']; mats = [m.name.split('.')[0] for m in S.data.materials]
small = {'Epoxy', 'Truss', 'Slat'}
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.object.mode_set(mode='OBJECT'); bm.free()
im = bpy.data.images.new('lm', 2048, 2048, float_buffer=True); 
for m in S.data.materials:
    t = m.node_tree.nodes.new('ShaderNodeTexImage'); t.image = im; u = m.node_tree.nodes.new('ShaderNodeUVMap'); u.uv_map = 'light'; m.node_tree.links.new(u.outputs[0], t.inputs[0]); m.node_tree.nodes.active = t
sc.cycles.samples = 512; sc.cycles.use_denoising = True; sc.render.bake.use_pass_direct = True; sc.render.bake.use_pass_indirect = True; sc.render.bake.use_pass_color = False; sc.render.bake.margin = 6
bpy.context.view_layer.objects.active = S; S.select_set(True); bpy.ops.object.bake(type='DIFFUSE', pass_filter={'DIRECT', 'INDIRECT'}); a = np.array(im.pixels[:], 'f4').reshape(2048, 2048, 4)[::-1, :, :3]; np.save(ROOT + '/out/light.npy', a.astype('f2')); print('LIGHT max', a.max(), 'mean', a.mean())
for m in S.data.materials:
    for n in [n for n in m.node_tree.nodes if n.type in ('TEX_IMAGE', 'UVMAP')]: m.node_tree.nodes.remove(n)
S.data.uv_layers.active = S.data.uv_layers['UVMap']; bpy.ops.object.select_all(action='DESELECT'); S.select_set(True); bpy.ops.export_scene.gltf(filepath=OUT + 'set.glb', use_selection=True, export_apply=True, export_materials='EXPORT', export_image_format='NONE'); print('DONE set', os.path.getsize(OUT + 'set.glb'))
