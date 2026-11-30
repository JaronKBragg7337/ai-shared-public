# Heartbeat TV Science 8.12 "One Light-Day Home" (Voyager 1). Blender 5.1 scene (ep10 pipeline); Voyager + dish meshes from
# projects/heartbeat-tv/voyager-episode/space/meshes (built by us to NASA's published layout). Cycles OptiX on the RTX 4060.
#   blender -b -P build.py -- [--stills DIR --frames a,b,c] [--anim OUTDIR [--step 2] [--ranges a-b,c-d] [--shots a,b]] [--samples N] [--deadline HH:MM]
import bpy, bmesh, math, random, sys, os, time
import numpy as np
from mathutils import Vector, Matrix, noise

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from shots import SHOTS, FPS
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
def arg(k, d=None): return argv[argv.index(k) + 1] if k in argv else d
random.seed(7); np.random.seed(7)

DUR = sum(int(round(s["dur"] * FPS)) for s in SHOTS)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.fps = FPS; sc.frame_start, sc.frame_end = 1, DUR

# ---------------------------------------------------------------- render
sc.render.engine = "CYCLES"
prefs = bpy.context.preferences.addons["cycles"].preferences
prefs.compute_device_type = "OPTIX"; prefs.get_devices()
for d in prefs.devices: d.use = d.type == "OPTIX"
sc.cycles.device = "CPU" if "--cpu" in argv else "GPU"
sc.cycles.samples = int(arg("--samples", "40")); sc.cycles.use_adaptive_sampling = True; sc.cycles.adaptive_threshold = 0.04
sc.cycles.use_denoising = True; sc.cycles.denoiser = "OPENIMAGEDENOISE" if "--cpu" in argv else "OPTIX"
sc.cycles.max_bounces = 40; sc.cycles.diffuse_bounces = 2; sc.cycles.glossy_bounces = 6; sc.cycles.transmission_bounces = 40
sc.cycles.volume_bounces = 0; sc.cycles.transparent_max_bounces = 12
sc.cycles.caustics_reflective = False; sc.cycles.caustics_refractive = False
sc.cycles.blur_glossy = 1.0; sc.cycles.sample_clamp_indirect = 6.0
sc.cycles.volume_step_rate = 4.0
sc.render.resolution_x, sc.render.resolution_y = int(arg("--w", "1280")), int(arg("--h", "720")); sc.render.resolution_percentage = 100
sc.render.use_motion_blur = False
sc.view_settings.view_transform = "AgX"
try: sc.view_settings.look = "AgX - Medium High Contrast"
except Exception: pass
sc.view_settings.exposure = float(arg("--exp", "0.0"))
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGB"

# ---------------------------------------------------------------- node helpers (same family as ep6)
def mat(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); out.name = "OUT"
    return m, nt
def N(nt, t, **kw):
    n = nt.nodes.new(t)
    for k, v in kw.items(): setattr(n, k, v)
    return n
def L(nt, a, b): nt.links.new(a, b)
def lk(x): return hasattr(x, "is_linked")
def M(nt, op, a, b=None, c=None):
    n = nt.nodes.new("ShaderNodeMath"); n.operation = op; n.use_clamp = False
    for i, x in enumerate((a, b, c)):
        if x is None: continue
        if lk(x): L(nt, x, n.inputs[i])
        else: n.inputs[i].default_value = x
    return n.outputs[0]
def MIXC(nt, fac, a, b, blend="MIX"):
    n = nt.nodes.new("ShaderNodeMix"); n.data_type = "RGBA"; n.blend_type = blend; n.clamp_factor = True
    for sock, x in ((n.inputs["Factor"], fac), (n.inputs[6], a), (n.inputs[7], b)):
        if lk(x): L(nt, x, sock)
        else: sock.default_value = x if (not isinstance(x, (tuple, list)) or len(x) == 4) else tuple(x) + (1,)
    return n.outputs[2]
def NOISE(nt, vec, scale, detail=3, rough=.5):
    n = N(nt, "ShaderNodeTexNoise"); n.inputs["Scale"].default_value = scale; n.inputs["Detail"].default_value = detail; n.inputs["Roughness"].default_value = rough
    L(nt, vec, n.inputs["Vector"]); return n.outputs["Fac"]
def VORO(nt, vec, scale, feat="F1", rnd=1.0):
    n = N(nt, "ShaderNodeTexVoronoi"); n.feature = feat; n.inputs["Scale"].default_value = scale; n.inputs["Randomness"].default_value = rnd
    L(nt, vec, n.inputs["Vector"]); return n
def SMOOTH(nt, x, a, b):
    n = N(nt, "ShaderNodeMapRange"); n.interpolation_type = "SMOOTHSTEP"
    n.inputs["From Min"].default_value = a; n.inputs["From Max"].default_value = b
    L(nt, x, n.inputs["Value"]); return n.outputs[0]
def finish(nt, shader): L(nt, shader, nt.nodes["OUT"].inputs["Surface"])
def principled(nt, color, rough, spec=.5, normal=None, metallic=0.0, trans=0.0, ior=1.45, sss=0.0, sss_r=(1, .5, .3), coat=0.0, alpha=None):
    b = N(nt, "ShaderNodeBsdfPrincipled")
    if lk(rough): L(nt, rough, b.inputs["Roughness"])
    else: b.inputs["Roughness"].default_value = rough
    if lk(color): L(nt, color, b.inputs["Base Color"])
    else: b.inputs["Base Color"].default_value = tuple(color) + (1,)
    b.inputs["Specular IOR Level"].default_value = spec
    if lk(metallic): L(nt, metallic, b.inputs["Metallic"])
    else: b.inputs["Metallic"].default_value = metallic
    b.inputs["Transmission Weight"].default_value = trans; b.inputs["IOR"].default_value = ior
    if sss: b.inputs["Subsurface Weight"].default_value = sss; b.inputs["Subsurface Radius"].default_value = sss_r; b.inputs["Subsurface Scale"].default_value = .05
    if coat: b.inputs["Coat Weight"].default_value = coat
    if alpha is not None: b.inputs["Alpha"].default_value = alpha
    if normal is not None: L(nt, normal, b.inputs["Normal"])
    return b
def BUMP(nt, height, strength, dist=1.0, normal=None):
    b = N(nt, "ShaderNodeBump"); b.inputs["Strength"].default_value = strength; b.inputs["Distance"].default_value = dist
    L(nt, height, b.inputs["Height"])
    if normal is not None: L(nt, normal, b.inputs["Normal"])
    return b.outputs[0]
def coords(nt):
    tc = N(nt, "ShaderNodeTexCoord"); return tc.outputs["Object"], tc.outputs["Generated"]
def SEP(nt, v):
    s = N(nt, "ShaderNodeSeparateXYZ"); L(nt, v, s.inputs[0]); return s.outputs
def VSCALE(nt, v, sx, sy, sz):
    n = N(nt, "ShaderNodeVectorMath"); n.operation = "MULTIPLY"; L(nt, v, n.inputs[0]); n.inputs[1].default_value = (sx, sy, sz); return n.outputs[0]
def EMIT(nt, col, s):
    e = N(nt, "ShaderNodeEmission"); e.inputs["Color"].default_value = tuple(col) + (1,); e.inputs["Strength"].default_value = s; return e

SETS = {}
def link(o, setname):
    sc.collection.objects.link(o); SETS.setdefault(setname, []).append(o); return o
def mesh_obj(name, verts, faces, setname, smooth=True):
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.update()
    if smooth: me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    return link(bpy.data.objects.new(name, me), setname)
def grid(name, sx, sy, nx, ny, hfun, setname, origin=(0, 0, 0)):
    xs = np.linspace(-sx / 2, sx / 2, nx + 1); ys = np.linspace(-sy / 2, sy / 2, ny + 1)
    X, Y = np.meshgrid(xs, ys); Z = np.broadcast_to(np.asarray(hfun(X, Y), dtype=float), X.shape)
    V = np.stack([X.ravel(), Y.ravel(), Z.ravel()], 1)
    F = []
    for j in range(ny):
        for i in range(nx):
            a = j * (nx + 1) + i; F.append((a, a + 1, a + nx + 2, a + nx + 1))
    o = mesh_obj(name, [tuple(v) for v in V], F, setname); o.location = origin; return o
def fbm2(X, Y, scale, oct=4, seed=0.0):
    X = np.asarray(X, dtype=float); Y = np.asarray(Y, dtype=float); out = np.zeros_like(X); a = 1.0; f = scale
    pts = np.stack([X.ravel(), Y.ravel()], 1)
    for _ in range(oct):
        out += a * np.array([noise.noise(Vector((x * f + seed, y * f - seed, seed * .37))) for x, y in pts]).reshape(X.shape)
        a *= .5; f *= 2.0
    return out
def blob(name, r, seed, setname, subdiv=4, amp=.35, nscale=1.6, squash=(1, 1, 1), flat_bottom=None):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=subdiv, radius=1.0)
    for v in bm.verts:
        d = v.co.normalized()
        s = 1 + amp * noise.noise(d * nscale + Vector((seed, seed * .3, 1.7))) + amp * .35 * noise.noise(d * nscale * 3.1 + Vector((seed * 2, 0, 0)))
        v.co = Vector((d.x * r * squash[0] * s, d.y * r * squash[1] * s, d.z * r * squash[2] * s))
        if flat_bottom is not None and v.co.z < flat_bottom: v.co.z = flat_bottom
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    me.polygons.foreach_set("use_smooth", [True] * len(me.polygons)); me.update()
    return link(bpy.data.objects.new(name, me), setname)
def capsule(name, length, r, setname, segs=24, rings=12):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=segs, v_segments=rings, radius=r)
    for v in bm.verts:
        if v.co.x > 1e-6: v.co.x += length / 2
        elif v.co.x < -1e-6: v.co.x -= length / 2
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    me.polygons.foreach_set("use_smooth", [True] * len(me.polygons)); me.update()
    return link(bpy.data.objects.new(name, me), setname)
def prim_cyl(name, r, depth, setname, verts=48, loc=(0, 0, 0), rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=depth, vertices=verts, location=loc, rotation=rot)
    o = bpy.context.object; o.name = name
    for c in o.users_collection: c.objects.unlink(o)
    return link(o, setname)
def prim_box(name, size, setname, loc=(0, 0, 0), rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.name = name
    o.data.transform(Matrix.Diagonal(Vector(size)).to_4x4())
    for c in o.users_collection: c.objects.unlink(o)
    return link(o, setname)
def bevel(o, w, seg=3):
    m = o.modifiers.new("bev", "BEVEL"); m.width = w; m.segments = seg; m.limit_method = "ANGLE"; return m
def add_light(name, kind, setname, loc, energy, color=(1, 1, 1), size=1.0, rot=None, target=None, spot=None):
    ld = bpy.data.lights.new(name, kind); ld.energy = energy; ld.color = color
    if kind == "AREA": ld.size = size
    if kind in ("POINT", "SPOT"): ld.shadow_soft_size = size
    if kind == "SPOT" and spot: ld.spot_size = math.radians(spot); ld.spot_blend = .6
    o = bpy.data.objects.new(name, ld); link(o, setname); o.location = loc
    if target is not None: o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    elif rot is not None: o.rotation_euler = rot
    return o
def scatter_instances(name, src, pts, scales, setname, rots=None):
    """one object per point (as linked duplicates of src's mesh)"""
    out = []
    for i, p in enumerate(pts):
        o = bpy.data.objects.new("%s%04d" % (name, i), src.data); link(o, setname); o.location = p
        s = scales[i]; o.scale = (s, s, s) if not isinstance(s, (tuple, list)) else s
        if rots is not None: o.rotation_euler = rots[i]
        out.append(o)
    return out


def give(o, m): o.data.materials.append(m); return o
def plastic(name, col, rough=.45, coat=0.0):
    m, nt = mat(name); ob, gen = coords(nt); h = NOISE(nt, ob, 400.0, 3)
    b = principled(nt, col, M(nt, "ADD", M(nt, "MULTIPLY", h, .1), rough), coat=coat, normal=BUMP(nt, h, .05, .001)); finish(nt, b.outputs[0]); return m
def metal(name, col, rough=.25):
    m, nt = mat(name); ob, gen = coords(nt); h = NOISE(nt, ob, 900.0, 4)
    b = principled(nt, col, M(nt, "ADD", M(nt, "MULTIPLY", h, .12), rough), metallic=1.0); finish(nt, b.outputs[0]); return m
def painted(name, col, rough=.3):
    m, nt = mat(name); b = principled(nt, col, rough, coat=.6); finish(nt, b.outputs[0]); return m
def floor_mat(name, c1, c2, scale, rough=.8, bump=.3):
    m, nt = mat(name); ob, gen = coords(nt); h = NOISE(nt, ob, scale, 8, .6)
    col = MIXC(nt, h, c1, c2); b = principled(nt, col, rough, normal=BUMP(nt, h, bump, .02)); finish(nt, b.outputs[0]); return m
def EMITM(name, col, s):
    m, nt = mat(name); e = EMIT(nt, col, s); finish(nt, e.outputs[0]); return m
def text_obj(name, body, size, setname, loc, rot=(0, 0, 0), m=None, extrude=0.0):
    cu = bpy.data.curves.new(name, "FONT"); cu.body = body; cu.size = size; cu.align_x = "CENTER"; cu.align_y = "CENTER"; cu.extrude = extrude
    o = bpy.data.objects.new(name, cu); link(o, setname); o.location = loc; o.rotation_euler = rot
    if m: cu.materials.append(m)
    return o
def curve_obj(name, pts, r, setname, m=None, res=12):
    cu = bpy.data.curves.new(name, "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = r; cu.bevel_resolution = 4; cu.resolution_u = res
    sp = cu.splines.new("NURBS"); sp.points.add(len(pts) - 1)
    for i, p in enumerate(pts): sp.points[i].co = (p[0], p[1], p[2], 1)
    sp.use_endpoint_u = True; sp.order_u = min(4, len(pts))
    o = bpy.data.objects.new(name, cu); link(o, setname)
    if m: cu.materials.append(m)
    return o
def helix(name, r, wire, turns, length, setname, loc, m, axis="Z"):
    pts = []
    n = int(turns * 24)
    for i in range(n + 1):
        a_ = 2 * math.pi * i / 24; z = length * i / n
        pts.append((r * math.cos(a_), r * math.sin(a_), z))
    o = curve_obj(name, pts, wire, setname, m, 4); o.location = loc
    if axis == "X": o.rotation_euler = (0, math.pi / 2, 0)
    return o

M_ALU = metal("Alu", (.78, .78, .8), .28); M_STEEL = metal("Steel", (.6, .6, .62), .3); M_CHROME = metal("Chrome", (.9, .9, .92), .08)
M_BLACK = plastic("BlackPl", (.012, .012, .014), .4); M_GREEN = plastic("GreenPl", (.02, .25, .06), .45); M_RUBBER = plastic("Rubber", (.02, .02, .022), .7)
M_GOLD = metal("Gold", (1.0, .76, .36), .18)

# ================================================================ Science 8.12 "One Light-Day Home" (Voyager 1)
# Sets (1 unit = 1 m). Every 3D shot is labelled ILLUSTRATION on screen.
#   SPACE  Voyager 1 (voyager.glb from projects/heartbeat-tv/voyager-episode/space, built to NASA's layout: 3.7 m dish, ten-sided bus,
#          three RTGs end to end on one boom, ~13 m magnetometer boom, science boom with the scan platform, two ~10 m antennas,
#          Golden Record on the bus) against stars; the Sun is a bright star behind the dish's line of sight (the dish points at Earth).
#   HELIO  the Sun's bubble (heliosphere) as a soft glowing shell, a dot crossing its edge. Not to scale.
#   DISH   a generic 70 m deep-space dish at night (canberra.glb mesh, labelled generic / illustration).
VSRC = r"C:\Users\lilli\AI-Shared\projects\heartbeat-tv\voyager-episode\space\meshes"
VTEX = r"C:\Users\lilli\AI-Shared\projects\heartbeat-tv\voyager-episode\space\tex"
ORG = {"SPACE": Vector((0, 0, 0)), "HELIO": Vector((0, 0, 20000)), "DISH": Vector((0, 60000, 0))}
LINEAR_ANIM = set(); SMOOTH_ANIM = set()

def img_tex(nt, path, vec=None, non_color=False):
    t = N(nt, "ShaderNodeTexImage"); t.image = bpy.data.images.load(path, check_existing=True)
    if non_color: t.image.colorspace_settings.name = "Non-Color"
    if vec is not None: L(nt, vec, t.inputs["Vector"])
    return t
def import_glb(fn, setname, parent_loc, prefix):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=os.path.join(VSRC, fn))
    new = [o for o in bpy.data.objects if o not in before]
    root = bpy.data.objects.new(prefix + "Root", None); sc.collection.objects.link(root); SETS.setdefault(setname, []).append(root)
    root.location = parent_loc
    for o in new:
        for c in list(o.users_collection): c.objects.unlink(o)
        sc.collection.objects.link(o); SETS.setdefault(setname, []).append(o)
        if o.parent is None: o.parent = root
    return root, {o.name: o for o in new if o.type == "MESH"}

# ---------------------------------------------------------------- Voyager materials (colours from NASA's photos of the flight spacecraft:
# white dish, black thermal blankets on the bus, silver louvers, bare metal struts and RTG fins, gold record in its cover)
def dish_white(name):
    m, nt = mat(name); tc = N(nt, "ShaderNodeTexCoord"); t = img_tex(nt, os.path.join(VTEX, "T_Dish.png"), tc.outputs["UV"], True)
    col = MIXC(nt, t.outputs["Color"], (.62, .62, .6), (.86, .86, .84), "MULTIPLY")
    b = principled(nt, (.84, .84, .82), .55, normal=BUMP(nt, t.outputs["Color"], .08, .003)); L(nt, col, b.inputs["Base Color"]); finish(nt, b.outputs[0]); return m
def mli(name, col, rough=.32):
    m, nt = mat(name); tc = N(nt, "ShaderNodeTexCoord")
    t = img_tex(nt, os.path.join(VTEX, "T_MLI.png"), tc.outputs["UV"], True)
    ob, gen = coords(nt); h = NOISE(nt, ob, 28.0, 6, .65)
    b = principled(nt, col, M(nt, "ADD", M(nt, "MULTIPLY", h, .25), rough), metallic=.85, normal=BUMP(nt, h, .35, .01)); finish(nt, b.outputs[0]); return m
def record_mat(name):
    m, nt = mat(name); tc = N(nt, "ShaderNodeTexCoord"); t = img_tex(nt, os.path.join(VTEX, "T_Record.png"), tc.outputs["UV"], True)
    col = MIXC(nt, t.outputs["Color"], (.55, .34, .1), (1.0, .74, .34))
    b = principled(nt, (1, .76, .36), .38, metallic=.75, normal=BUMP(nt, t.outputs["Color"], .25, .002)); L(nt, col, b.inputs["Base Color"]); finish(nt, b.outputs[0]); return m
VMAT = {
    "DishFront": dish_white("V_DishFront"), "DishBack": plastic("V_DishBack", (.7, .7, .68), .6),
    "Struct": metal("V_Struct", (.62, .62, .64), .35), "Metal": metal("V_Metal", (.72, .72, .74), .3),
    "Feed": plastic("V_Feed", (.8, .8, .78), .5), "Dark": plastic("V_Dark", (.018, .018, .02), .55),
    "MLI": mli("V_MLI", (.03, .03, .035), .38), "Bay": mli("V_Bay", (.05, .045, .04), .3),
    "Louver": metal("V_Louver", (.9, .9, .92), .1), "Deck": plastic("V_Deck", (.06, .06, .065), .5),
    "Record": record_mat("V_Record"), "RecordRim": metal("V_RecordRim", (.9, .7, .35), .25),
    "Boom": metal("V_Boom", (.6, .6, .62), .35), "RTGCore": metal("V_RTGCore", (.55, .55, .57), .4),
    "RTG": metal("V_RTG", (.7, .7, .72), .35), "MagBoom": plastic("V_MagBoom", (.62, .58, .48), .55),
}
VROOT, VOBJ = import_glb("voyager.glb", "SPACE", ORG["SPACE"], "Voy")
for nm_, o_ in VOBJ.items():
    key = nm_.replace("VOY_", "").split(".")[0]
    if key in VMAT: o_.data.materials.clear(); o_.data.materials.append(VMAT[key])
    o_.data.polygons.foreach_set("use_smooth", [True] * len(o_.data.polygons))
    try: o_.data.shade_auto_smooth() if hasattr(o_.data, "shade_auto_smooth") else None
    except Exception: pass
for nm_ in list(VOBJ):
    if any(k in nm_ for k in ("Struct", "Boom", "MagBoom", "Louver", "Deck", "Bay", "MLI")):
        VOBJ[nm_].data.polygons.foreach_set("use_smooth", [False] * len(VOBJ[nm_].data.polygons))
# Voyager's local frame from the glb: +X = dish axis (points at Earth and, nearly, the Sun).
VROOT.rotation_mode = "XYZ"
bpy.context.view_layer.update()
_rc = sum([next(v for k, v in VOBJ.items() if k.startswith("VOY_Record")).matrix_world @ Vector(cc) for cc in next(v for k, v in VOBJ.items() if k.startswith("VOY_Record")).bound_box], Vector()) / 8.0
reclamp = add_light("RecLamp", "AREA", "SPACE", _rc + Vector((-.9, -.7, 1.3)), 40.0, (1.0, .95, .88), 1.2, target=_rc)   # soft key so the gold record reads (illustration)

# ---------------------------------------------------------------- HELIO: the Sun's bubble (illustration, not to scale)
o = ORG["HELIO"]
def shell_mat(name, col, s):
    m, nt = mat(name); lw = N(nt, "ShaderNodeLayerWeight"); lw.inputs["Blend"].default_value = .25
    f = M(nt, "POWER", lw.outputs["Facing"], 2.6)
    e = EMIT(nt, col, s); tr = N(nt, "ShaderNodeBsdfTransparent")
    mx = N(nt, "ShaderNodeMixShader"); L(nt, f, mx.inputs[0]); L(nt, tr.outputs[0], mx.inputs[1]); L(nt, e.outputs[0], mx.inputs[2])
    finish(nt, mx.outputs[0]); m.blend_method = "BLEND" if hasattr(m, "blend_method") else None; return m
bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=48, radius=40, location=o)
helio = bpy.context.active_object; helio.name = "Helio"; sc.collection.objects.link(helio) if helio.name not in sc.collection.objects else None
for c in list(helio.users_collection):
    if c != sc.collection: c.objects.unlink(helio)
SETS.setdefault("HELIO", []).append(helio); helio.scale = (1.35, 1.0, 1.0); helio.location = o + Vector((-14, 0, 0))
helio.data.polygons.foreach_set("use_smooth", [True] * len(helio.data.polygons))
give(helio, shell_mat("HelioShell", (.35, .62, 1.0), 2.2))
sun_h = bpy.data.objects.new("HelioSun", None)
bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=1.6, location=o)
hs = bpy.context.active_object; hs.name = "HelioSunBall"
for c in list(hs.users_collection):
    if c != sc.collection: c.objects.unlink(hs)
if hs.name not in sc.collection.objects: sc.collection.objects.link(hs)
SETS["HELIO"].append(hs); give(hs, EMITM("HSun", (1.0, .86, .55), 40.0))
for k, r_ in enumerate((5.0, 7.5, 11.0, 15.0)):     # a few planet orbits, drawn (not to scale)
    bpy.ops.mesh.primitive_torus_add(major_radius=r_, minor_radius=.05, major_segments=160, minor_segments=6, location=o)
    t_ = bpy.context.active_object; t_.name = "Orbit%d" % k
    for c in list(t_.users_collection):
        if c != sc.collection: c.objects.unlink(t_)
    if t_.name not in sc.collection.objects: sc.collection.objects.link(t_)
    SETS["HELIO"].append(t_); give(t_, EMITM("OrbitM", (.55, .6, .7), 1.2))
bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=.75, location=o + Vector((30, 4, 6)))
vdot = bpy.context.active_object; vdot.name = "VoyDot"
for c in list(vdot.users_collection):
    if c != sc.collection: c.objects.unlink(vdot)
if vdot.name not in sc.collection.objects: sc.collection.objects.link(vdot)
SETS["HELIO"].append(vdot); give(vdot, EMITM("VDotM", (1.0, .7, .25), 30.0))
trail = curve_obj("VoyTrail", [tuple(o + Vector((x, 4 * x / 30, 6 * x / 30))) for x in (2, 12, 22, 34, 46)], .12, "HELIO", EMITM("TrailM", (1.0, .62, .2), 3.0))
trail.data.bevel_factor_end = 0.0

# ---------------------------------------------------------------- DISH: a generic 70 m deep-space dish at night
DROOT, DOBJ = import_glb("canberra.glb", "DISH", ORG["DISH"], "Dsn")
DMAT = {"Ground": floor_mat("D_Ground", (.05, .06, .045), (.09, .1, .07), 3.0, .9, .4), "Concrete": floor_mat("D_Conc", (.42, .41, .39), (.52, .51, .49), 8.0, .85, .2),
        "Steel": metal("D_Steel", (.7, .7, .72), .35), "Dish": plastic("D_Dish", (.82, .82, .8), .5), "DishBack": metal("D_DishBack", (.62, .62, .64), .4),
        "Building": plastic("D_Bldg", (.7, .68, .64), .7), "Windows": EMITM("D_Win", (1.0, .78, .5), 6.0), "Hill": floor_mat("D_Hill", (.025, .03, .022), (.05, .055, .04), .05, .95, .3)}
for nm_, o_ in DOBJ.items():
    key = nm_.replace("CDS_", "").split(".")[0]
    if key in DMAT: o_.data.materials.clear(); o_.data.materials.append(DMAT[key])
# the dish turns (azimuth) on its pedestal: parent the moving parts to a pivot at the pedestal centre
DPIV = bpy.data.objects.new("DishPivot", None); sc.collection.objects.link(DPIV); SETS["DISH"].append(DPIV)
DPIV.parent = DROOT; DPIV.location = (0, 0, 0); bpy.context.view_layer.update()
for nm_ in ("CDS_Steel", "CDS_Dish", "CDS_DishBack"):
    ob_ = next((v for k, v in DOBJ.items() if k.startswith(nm_)), None)
    if ob_:
        mw = ob_.matrix_world.copy(); ob_.parent = DPIV; ob_.matrix_world = mw
        ob_.location = ob_.location - Vector((0, 0, 18.0)) if False else ob_.location
moon_d = bpy.data.lights.new("Moon", "SUN"); moon_d.energy = 0.0; moon_d.color = (.62, .72, 1.0); moon_d.angle = math.radians(1.0)
moon = bpy.data.objects.new("Moon", moon_d); sc.collection.objects.link(moon); moon.rotation_euler = (-Vector((1.0, -.7, .9)).normalized()).to_track_quat("-Z", "Y").to_euler()
dlamp = add_light("DishLamp", "AREA", "DISH", ORG["DISH"] + Vector((70, -45, 8)), 12000.0, (1.0, .8, .55), 10.0, target=ORG["DISH"] + Vector((0, 0, 30)))

# ================================================================ world: deep space with stars (SPACE, HELIO), a night sky (DISH)
w = bpy.data.worlds.new("World"); sc.world = w; w.use_nodes = True; wn = w.node_tree; wn.nodes.clear()
tc_ = wn.nodes.new("ShaderNodeTexCoord")
def wstars(scale, thr, gain):
    v = wn.nodes.new("ShaderNodeTexVoronoi"); v.feature = "F1"; v.inputs["Scale"].default_value = scale; v.inputs["Randomness"].default_value = 1.0
    wn.links.new(tc_.outputs["Generated"], v.inputs["Vector"])
    mr = wn.nodes.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = thr; mr.inputs["From Max"].default_value = 0.0
    mr.inputs["To Min"].default_value = 0.0; mr.inputs["To Max"].default_value = 1.0; wn.links.new(v.outputs["Distance"], mr.inputs["Value"])
    p = wn.nodes.new("ShaderNodeMath"); p.operation = "POWER"; wn.links.new(mr.outputs[0], p.inputs[0]); p.inputs[1].default_value = 6.0
    # vary brightness per star
    br = wn.nodes.new("ShaderNodeMath"); br.operation = "MULTIPLY"; wn.links.new(p.outputs[0], br.inputs[0]); wn.links.new(v.outputs["Color"], br.inputs[1]) if False else None
    br.inputs[1].default_value = gain
    return br.outputs[0]
s1 = wstars(260.0, .09, 5.0); s2 = wstars(80.0, .05, 12.0)
addn = wn.nodes.new("ShaderNodeMath"); addn.operation = "ADD"; wn.links.new(s1, addn.inputs[0]); wn.links.new(s2, addn.inputs[1])
# a faint band of the Milky Way
nz = wn.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 3.0; nz.inputs["Detail"].default_value = 8.0; wn.links.new(tc_.outputs["Generated"], nz.inputs["Vector"])
sep = wn.nodes.new("ShaderNodeSeparateXYZ"); wn.links.new(tc_.outputs["Generated"], sep.inputs[0])
band = wn.nodes.new("ShaderNodeMapRange"); band.inputs["From Min"].default_value = .62; band.inputs["From Max"].default_value = .5; wn.links.new(sep.outputs[2], band.inputs["Value"])
band2 = wn.nodes.new("ShaderNodeMath"); band2.operation = "MULTIPLY"; wn.links.new(band.outputs[0], band2.inputs[0]); wn.links.new(nz.outputs["Fac"], band2.inputs[1])
band3 = wn.nodes.new("ShaderNodeMath"); band3.operation = "MULTIPLY"; wn.links.new(band2.outputs[0], band3.inputs[0]); band3.inputs[1].default_value = .006
emis = wn.nodes.new("ShaderNodeMath"); emis.operation = "ADD"; wn.links.new(addn.outputs[0], emis.inputs[0]); wn.links.new(band3.outputs[0], emis.inputs[1])
vstar = wn.nodes.new("ShaderNodeValue"); vnight = wn.nodes.new("ShaderNodeValue")
sm_ = wn.nodes.new("ShaderNodeMath"); sm_.operation = "MULTIPLY"; wn.links.new(emis.outputs[0], sm_.inputs[0]); wn.links.new(vstar.outputs[0], sm_.inputs[1])
bg_s = wn.nodes.new("ShaderNodeBackground"); bg_s.inputs["Color"].default_value = (1, .97, .92, 1); wn.links.new(sm_.outputs[0], bg_s.inputs["Strength"])
bg_n = wn.nodes.new("ShaderNodeBackground"); bg_n.inputs["Color"].default_value = (.012, .02, .045, 1); wn.links.new(vnight.outputs[0], bg_n.inputs["Strength"])
ad = wn.nodes.new("ShaderNodeAddShader"); wn.links.new(bg_s.outputs[0], ad.inputs[0]); wn.links.new(bg_n.outputs[0], ad.inputs[1])
# the camera sees the stars, but they light nothing (light path: camera ray)
lp = wn.nodes.new("ShaderNodeLightPath"); bl = wn.nodes.new("ShaderNodeBackground"); bl.inputs["Color"].default_value = (.02, .025, .04, 1); bl.inputs["Strength"].default_value = .0
mxw = wn.nodes.new("ShaderNodeMixShader"); wn.links.new(lp.outputs["Is Camera Ray"], mxw.inputs[0]); wn.links.new(bl.outputs[0], mxw.inputs[1]); wn.links.new(ad.outputs[0], mxw.inputs[2])
wo_ = wn.nodes.new("ShaderNodeOutputWorld"); wn.links.new(mxw.outputs[0], wo_.inputs["Surface"])
# the Sun: from Voyager, Earth and the Sun are almost in the same direction (+X, where the dish points)
SUNV = Vector((.3, -.62, .72)).normalized()   # illustration: lit from the side so the bus is readable (in reality the Sun is nearly behind Earth, along the dish axis)
sun_d = bpy.data.lights.new("Sun", "SUN"); sun_d.angle = math.radians(.05); sun_d.color = (1.0, .95, .88); sun_d.energy = 0.0
sun = bpy.data.objects.new("Sun", sun_d); sc.collection.objects.link(sun); sun.rotation_euler = (-SUNV).to_track_quat("-Z", "Y").to_euler()
# a weak cool fill so the shadow side is not pure black (stands in for the camera's exposure; labelled illustration)
fill_d = bpy.data.lights.new("Fill", "SUN"); fill_d.angle = math.radians(20); fill_d.color = (.55, .62, .8); fill_d.energy = 0.0
fill = bpy.data.objects.new("Fill", fill_d); sc.collection.objects.link(fill); fill.rotation_euler = Vector((.3, 1.0, -.4)).normalized().to_track_quat("-Z", "Y").to_euler()
fill.rotation_euler = (-Vector((-.4, .8, -.45)).normalized()).to_track_quat("-Z", "Y").to_euler()
# the Sun as a bright star in frame (a small emissive disc far away along SUNV)
bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=30.0, location=SUNV * 9000)
sdisc = bpy.context.active_object; sdisc.name = "SunDisc"
for c in list(sdisc.users_collection):
    if c != sc.collection: c.objects.unlink(sdisc)
if sdisc.name not in sc.collection.objects: sc.collection.objects.link(sdisc)
SETS["SPACE"].append(sdisc); give(sdisc, EMITM("SunDiscM", (1.0, .93, .8), 400.0)); sdisc.visible_shadow = False
# Earth: a tiny blue dot just beside the Sun (illustration; it would be lost in the glare)
bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=8, radius=9.0, location=(SUNV + Vector((0, .028, -.012))).normalized() * 9000)
edot = bpy.context.active_object; edot.name = "EarthDot"
for c in list(edot.users_collection):
    if c != sc.collection: c.objects.unlink(edot)
if edot.name not in sc.collection.objects: sc.collection.objects.link(edot)
SETS["SPACE"].append(edot); give(edot, EMITM("EarthM", (.25, .5, 1.0), 60.0)); edot.visible_shadow = False
# per set: (stars, night sky, sun, fill, moon, exposure)
SET_WORLD = {"VOY": (2.5, 0.0, 4.0, .35, 0.0, 0.0), "HELIO": (1.0, 0.0, 0.0, 0.0, 0.0, -.2), "DISH": (1.0, 1.0, 0.0, 0.0, .6, .3)}
SET_OF = {"VOY": "SPACE", "HELIO": "HELIO", "DISH": "DISH"}

# ---------------------------------------------------------------- camera
cd = bpy.data.cameras.new("Cam"); cam = bpy.data.objects.new("Cam", cd); sc.collection.objects.link(cam); sc.camera = cam
cd.clip_start = .02; cd.clip_end = 40000.0; cd.sensor_width = 36.0; cd.dof.use_dof = False
cam.rotation_mode = "QUATERNION"
def lookat(p, t, up=Vector((0, 0, 1))):
    f = (Vector(t) - Vector(p)).normalized(); r = f.cross(Vector(up)).normalized(); u = r.cross(f)
    return Matrix((r, u, -f)).transposed().to_quaternion()
V0 = ORG["SPACE"]
def vp(x, y, z): return V0 + Vector((x, y, z))
def cam_keys(name):
    """(fraction, pos, target, lens)"""
    if name == "VOY_A":      # wide three-quarter view, slow push; the Sun a bright star behind the dish line
        return [(0, vp(6.2, -10.8, 3.0), vp(-.3, 1.2, .3), 32), (1, vp(5.2, -9.2, 2.6), vp(-.3, 1.1, .3), 34)]
    if name == "VOY_REC":    # close on the Golden Record on the bus
        rc = VOBJ_C("VOY_Record")
        return [(0, rc + Vector((-1.1, -.9, 1.3)), rc, 40), (1, rc + Vector((-.8, -.62, .95)), rc, 45)]
    if name == "VOY_THR":    # the bus from behind and below: the thruster end
        return [(0, vp(-3.2, -5.6, 1.9), vp(-.5, 0, -.2), 32), (1, vp(-2.4, -5.9, 1.6), vp(-.5, 0, -.2), 32)]
    if name == "VOY_RTG":    # along the generator boom: three RTGs end to end
        rt = VOBJ_C("VOY_RTG")
        return [(0, rt + Vector((-1.9, -1.9, 1.5)), rt + Vector((0, -.2, 0)), 34), (1, rt + Vector((-1.5, -2.3, 1.3)), rt + Vector((0, -.3, 0)), 34)]
    if name == "VOY_END":    # Voyager drifts away into the dark
        return [(0, vp(6.5, -11.0, 2.6), vp(-.4, 1.4, .2), 34), (1, vp(22.0, -42.0, 8.0), vp(-.4, 1.4, .2), 34)]
    if name == "HELIO_A":    # the bubble from outside; the dot crosses its edge
        o = ORG["HELIO"]
        return [(0, o + Vector((20, -125, 34)), o + Vector((10, 0, 0)), 30), (1, o + Vector((26, -112, 30)), o + Vector((14, 0, 2)), 30)]
    if name == "DISH_A":     # low, the big dish against the night sky
        o = ORG["DISH"]
        return [(0, o + Vector((95, -70, 3)), o + Vector((0, 0, 40)), 26), (1, o + Vector((88, -80, 4)), o + Vector((0, 0, 44)), 26)]
    if name == "DISH_B":     # a closer, still view of the dish face
        o = ORG["DISH"]
        return [(0, o + Vector((120, 25, 10)), o + Vector((8, 0, 46)), 30), (1, o + Vector((114, 32, 10)), o + Vector((8, 0, 46)), 30)]
    raise KeyError(name)
def VOBJ_C(nm_):
    o_ = next(v for k, v in VOBJ.items() if k.startswith(nm_))
    bb = [o_.matrix_world @ Vector(c) for c in o_.bound_box]
    return sum(bb, Vector()) / 8.0
bpy.context.view_layer.update()

def key_vis(o_, frame, hidden):
    o_.hide_render = hidden; o_.keyframe_insert("hide_render", frame=frame)
allsets = list(SETS.keys())
f = 1; cut = set()
def F(fa, fb, u): return int(round(fa + (fb - fa) * u))
for sh in SHOTS:
    n = int(round(sh["dur"] * FPS)); fa, fb = f, f + n - 1
    if sh["cam"] is None: f = fb + 1; continue
    cut.add(fb)
    grp = sh["cam"].split("_")[0]; setname = SET_OF[grp]
    for s_ in allsets:
        for o_ in SETS[s_]:
            if o_.type in ("MESH", "CURVE", "LIGHT"): key_vis(o_, fa, s_ != setname)
    st, ng, se, fe, mo, ex = SET_WORLD[grp]
    vstar.outputs[0].default_value = st; vstar.outputs[0].keyframe_insert("default_value", frame=fa)
    vnight.outputs[0].default_value = ng; vnight.outputs[0].keyframe_insert("default_value", frame=fa)
    sun_d.energy = se; sun_d.keyframe_insert("energy", frame=fa)
    fill_d.energy = fe; fill_d.keyframe_insert("energy", frame=fa)
    moon_d.energy = mo; moon_d.keyframe_insert("energy", frame=fa)
    sc.view_settings.exposure = ex; sc.view_settings.keyframe_insert("exposure", frame=fa)
    for u, p, t, lens in cam_keys(sh["cam"]):
        ff = F(fa, fb, u)
        cam.location = p; cam.rotation_quaternion = lookat(p, t)
        cam.keyframe_insert("location", frame=ff); cam.keyframe_insert("rotation_quaternion", frame=ff)
        cd.lens = lens; cd.keyframe_insert("lens", frame=ff)
    c = sh["cam"]
    if c == "VOY_END":       # the spacecraft itself drifts a little, slowly turning (it keeps its dish on Earth in reality; tiny roll only)
        VROOT.rotation_euler = (0, 0, 0); VROOT.keyframe_insert("rotation_euler", frame=fa)
        VROOT.rotation_euler = (math.radians(4), 0, 0); VROOT.keyframe_insert("rotation_euler", frame=fb)
        LINEAR_ANIM.add(VROOT.name)
    if c == "HELIO_A":       # the dot moves out through the bubble's edge (edge at x ~ 40 on this side)
        o = ORG["HELIO"]
        vdot.location = o + Vector((24, 3.2, 4.8)); vdot.keyframe_insert("location", frame=fa)
        vdot.location = o + Vector((52, 6.9, 10.4)); vdot.keyframe_insert("location", frame=fb)
        trail.data.bevel_factor_end = .25; trail.data.keyframe_insert("bevel_factor_end", frame=fa)
        trail.data.bevel_factor_end = 1.0; trail.data.keyframe_insert("bevel_factor_end", frame=fb)
        LINEAR_ANIM.add(vdot.name); LINEAR_ANIM.add(trail.data.name)
    if c == "DISH_A":        # the dish turns slowly on its pedestal
        DPIV.rotation_euler = (0, 0, math.radians(-14)); DPIV.keyframe_insert("rotation_euler", frame=fa)
        DPIV.rotation_euler = (0, 0, math.radians(0)); DPIV.keyframe_insert("rotation_euler", frame=fb)
        SMOOTH_ANIM.add(DPIV.name)
    if c == "DISH_B":
        DPIV.rotation_euler = (0, 0, 0); DPIV.keyframe_insert("rotation_euler", frame=fa)
    f = fb + 1
def all_curves(idb):
    ad_ = idb.animation_data
    if not ad_ or not ad_.action: return []
    cs = getattr(ad_.action, "fcurves", None)
    if cs is not None: return list(cs)
    try: return [fc for layer in ad_.action.layers for strip in layer.strips for bag in strip.channelbags for fc in bag.fcurves]
    except Exception: return []
for idb in list(bpy.data.objects) + list(bpy.data.lights) + list(bpy.data.curves) + [w.node_tree, sc]:
    nm = getattr(idb, "name", "")
    for fc in all_curves(idb):
        lin = nm in LINEAR_ANIM and fc.data_path != "hide_render"
        for k in fc.keyframe_points:
            if lin: k.interpolation = "LINEAR"
            elif nm in SMOOTH_ANIM and fc.data_path != "hide_render": k.interpolation = "BEZIER"
            else: k.interpolation = "CONSTANT"
for idb in (cam, cd):
    for fc in all_curves(idb):
        for k in fc.keyframe_points:
            k.interpolation = "CONSTANT" if int(k.co[0]) in cut else "BEZIER"; k.easing = "EASE_IN_OUT"
print("frames", DUR, flush=True)
# ---------------------------------------------------------------- outputs
if arg("--save"): bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(arg("--save")))
def shot_frame(name, u):
    ff = 1
    for sh in SHOTS:
        n_ = int(round(sh["dur"] * FPS))
        if sh["name"] == name or sh["cam"] == name: return ff + int(u * (n_ - 1))
        ff += n_
    raise KeyError(name)
if arg("--hide"):
    for nm_ in arg("--hide").split(","): bpy.data.objects[nm_].hide_render = True; bpy.data.objects[nm_].animation_data_clear()
if arg("--stills"):
    outd = os.path.abspath(arg("--stills")); os.makedirs(outd, exist_ok=True)
    frs = []
    for x in arg("--frames", "1").split(","):
        if ":" in x: nm_, u_ = x.split(":"); frs.append((nm_ + "_" + u_, shot_frame(nm_, float(u_))))
        else: frs.append(("f", int(x)))
    for tag_, fr in frs:
        t0 = time.time(); sc.frame_set(fr); sc.render.filepath = os.path.join(outd, "t_%s_%04d.png" % (tag_, fr)); bpy.ops.render.render(write_still=True); print("STILL", tag_, fr, "%.1fs" % (time.time() - t0), flush=True)
if arg("--anim"):
    outd = os.path.abspath(arg("--anim")); os.makedirs(outd, exist_ok=True)
    f0, f1 = int(arg("--start", sc.frame_start)), int(arg("--end", sc.frame_end))
    skip = set(); ff_ = 1
    for sh in SHOTS:
        n_ = int(round(sh["dur"] * FPS))
        if sh["cam"] is None: skip.update(range(ff_, ff_ + n_))
        ff_ += n_
    step = int(arg("--step", "1"))
    todo = list(range(f0, f1 + 1, step))
    if arg("--ranges"):
        todo = [fr for ab in arg("--ranges").split(",") for fr in range(int(ab.split("-")[0]), int(ab.split("-")[1]) + 1, step)]
    if arg("--shots"):
        names = arg("--shots").split(","); todo = []; ff_ = 1
        for sh in SHOTS:
            n_ = int(round(sh["dur"] * FPS))
            if sh["name"] in names: todo += list(range(ff_ if ff_ % 2 == 1 else ff_ + 1, ff_ + n_, 2))
            ff_ += n_
    deadline = arg("--deadline")   # "HH:MM" local; stop cleanly before it
    for fr in todo:
        if deadline:
            lt = time.localtime(); hh, mm = map(int, deadline.split(":"))
            if (hh, mm) <= (lt.tm_hour, lt.tm_min) < (8, 0): print("DEADLINE STOP", fr, flush=True); break   # never in the night window (deadline .. 8 AM)
        p = os.path.join(outd, "f_%04d.png" % fr)
        if fr in skip or (os.path.exists(p) and os.path.getsize(p) > 1000): continue
        t0 = time.time(); sc.frame_set(fr); sc.render.filepath = p; bpy.ops.render.render(write_still=True)
        print("FRAME %d %.1fs" % (fr, time.time() - t0), flush=True)
