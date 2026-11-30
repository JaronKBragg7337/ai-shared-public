# Shared Blender helpers for the drone-truck series set sheets (truck HQ + black box printer).
# Blender 5.1, Cycles. Imported by truck.py and box.py (sys.path set by the caller).
import bpy, bmesh, math, os, datetime
from mathutils import Vector, Matrix

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))       # .../field-trip-series/sets
RENDERS = os.path.join(HERE, "renders")
TEX = os.path.join(HERE, "tex")
HDRI = r"C:\Users\lilli\Projects\hb-render\assets\hdri\qwantani_late_afternoon_puresky_2k.hdr"
os.makedirs(RENDERS, exist_ok=True); os.makedirs(TEX, exist_ok=True)

def hexc(h, a=1.0):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((x / 12.92) if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4) for x in c) + (a,)

# Heartbeat colours (site observatory.css + news/news.css)
PAPER = "#f4f1ea"; CREAM = "#ece6d4"; WARMDARK = "#221b15"; WARMDARK2 = "#2b221a"; TEAL = "#205c54"; WARM = "#b85e4d"
NAVY = "#0b1f4d"; NEWSRED = "#e11d2e"; GOLD = "#f2b400"; AMBER = "#f0c36b"

# ---------------------------------------------------------------- scene
def gpu_time_ok():
    n = datetime.datetime.now(); return not ((n.hour == 0 and n.minute >= 55) or (1 <= n.hour < 8))

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.engine = "CYCLES"
    p = bpy.context.preferences.addons["cycles"].preferences
    p.compute_device_type = "OPTIX"; p.get_devices()
    for d in p.devices: d.use = (d.type == "OPTIX")
    s.cycles.device = "GPU"
    s.cycles.samples = 256; s.cycles.use_denoising = True; s.cycles.denoiser = "OPENIMAGEDENOISE"
    s.cycles.use_adaptive_sampling = True; s.cycles.adaptive_threshold = 0.015
    s.cycles.max_bounces = 10; s.cycles.glossy_bounces = 6; s.cycles.transparent_max_bounces = 16
    s.cycles.caustics_reflective = False; s.cycles.caustics_refractive = False
    s.cycles.blur_glossy = 1.0
    s.render.resolution_x = 1600; s.render.resolution_y = 900; s.render.resolution_percentage = 100
    s.view_settings.view_transform = "AgX"
    try: s.view_settings.look = "AgX - Medium High Contrast"
    except Exception: pass
    s.render.image_settings.file_format = "PNG"
    return s

def world_hdri(strength=1.0, rot=0.0, tint=None):
    w = bpy.data.worlds.new("W"); bpy.context.scene.world = w
    nt = w.node_tree; N = nt.nodes; L = nt.links; N.clear()
    tc = N.new("ShaderNodeTexCoord"); mp = N.new("ShaderNodeMapping"); mp.inputs["Rotation"].default_value[2] = rot
    env = N.new("ShaderNodeTexEnvironment"); env.image = bpy.data.images.load(HDRI)
    bg = N.new("ShaderNodeBackground"); bg.inputs["Strength"].default_value = strength
    out = N.new("ShaderNodeOutputWorld")
    L.new(tc.outputs["Generated"], mp.inputs["Vector"]); L.new(mp.outputs["Vector"], env.inputs["Vector"])
    L.new(env.outputs["Color"], bg.inputs["Color"]); L.new(bg.outputs["Background"], out.inputs["Surface"])
    return w

def world_color(c, strength=1.0):
    w = bpy.data.worlds.new("W"); bpy.context.scene.world = w
    bg = w.node_tree.nodes["Background"]; bg.inputs["Color"].default_value = hexc(c) if isinstance(c, str) else c
    bg.inputs["Strength"].default_value = strength; return w

def sun(rot=(50, 0, 140), energy=3.5, color=(1.0, 0.9, 0.78), angle=1.5):
    d = bpy.data.lights.new("Sun", "SUN"); d.energy = energy; d.color = color; d.angle = math.radians(angle)
    o = bpy.data.objects.new("Sun", d); bpy.context.collection.objects.link(o)
    o.rotation_euler = [math.radians(a) for a in rot]; return o

def area(loc, rot, size=(2, 2), energy=500, color=(1, 1, 1), name="Area", shape="RECTANGLE", spread=180):
    d = bpy.data.lights.new(name, "AREA"); d.energy = energy; d.color = color; d.shape = shape
    d.size = size[0]; d.size_y = size[1]; d.spread = math.radians(spread)
    o = bpy.data.objects.new(name, d); bpy.context.collection.objects.link(o)
    o.location = loc; o.rotation_euler = [math.radians(a) for a in rot]; return o

def point(loc, energy=50, color=(1, 1, 1), radius=0.05, name="Pt"):
    d = bpy.data.lights.new(name, "POINT"); d.energy = energy; d.color = color; d.shadow_soft_size = radius
    o = bpy.data.objects.new(name, d); bpy.context.collection.objects.link(o); o.location = loc; return o

def camera(loc, target, lens=35, dof=None, fstop=5.6, name="Cam", shift=(0, 0)):
    c = bpy.data.cameras.new(name); c.lens = lens; c.sensor_width = 36; c.shift_x, c.shift_y = shift
    o = bpy.data.objects.new(name, c); bpy.context.collection.objects.link(o)
    o.location = loc; d = Vector(target) - Vector(loc)
    o.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    if dof:
        c.dof.use_dof = True; c.dof.focus_distance = dof if isinstance(dof, (int, float)) else d.length; c.dof.aperture_fstop = fstop
    bpy.context.scene.camera = o; return o

def render(name, samples=None, res=None):
    s = bpy.context.scene
    if not gpu_time_ok(): print("GPU window closed - skipping", name); return None
    if samples: s.cycles.samples = samples
    if res: s.render.resolution_x, s.render.resolution_y = res
    s.render.filepath = os.path.join(RENDERS, name + ".png")
    bpy.ops.render.render(write_still=True); print("RENDERED", s.render.filepath, flush=True)
    return s.render.filepath

# ---------------------------------------------------------------- mesh helpers
def link(o, col=None):
    (col or bpy.context.collection).objects.link(o); return o

def mesh_from_bm(bm, name, mat=None, smooth=False):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); link(o)
    if mat: me.materials.append(mat)
    if smooth:
        for p in me.polygons: p.use_smooth = True
    return o

def box(name, size, loc=(0, 0, 0), mat=None, bevel=0.0, segs=3, rot=(0, 0, 0), angle=40):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector((v.co.x * size[0], v.co.y * size[1], v.co.z * size[2]))
    o = mesh_from_bm(bm, name, mat); o.location = loc; o.rotation_euler = [math.radians(a) for a in rot]
    if bevel > 0: add_bevel(o, bevel, segs, angle)
    return o

def add_bevel(o, w, segs=3, angle=40):
    m = o.modifiers.new("Bevel", "BEVEL"); m.width = w; m.segments = segs; m.limit_method = "ANGLE"
    m.angle_limit = math.radians(angle); m.harden_normals = False; m.miter_outer = "MITER_ARC"
    for p in o.data.polygons: p.use_smooth = True
    o.modifiers.new("WN", "WEIGHTED_NORMAL").keep_sharp = True
    return m

def cyl(name, r, h, loc=(0, 0, 0), rot=(0, 0, 0), mat=None, verts=48, bevel=0.0, r2=None):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=verts, radius1=r, radius2=r if r2 is None else r2, depth=h)
    o = mesh_from_bm(bm, name, mat); o.location = loc; o.rotation_euler = [math.radians(a) for a in rot]
    if bevel > 0: add_bevel(o, bevel, 2, 50)
    else:
        for p in o.data.polygons: p.use_smooth = True
        o.data.polygons[0].use_smooth = False
        o.modifiers.new("WN", "WEIGHTED_NORMAL").keep_sharp = True
    return o

def sphere(name, r, loc=(0, 0, 0), mat=None, seg=24, scale=(1, 1, 1)):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2, radius=r)
    o = mesh_from_bm(bm, name, mat, smooth=True); o.location = loc; o.scale = scale; return o

def lathe(name, prof, loc=(0, 0, 0), rot=(0, 0, 0), mat=None, steps=64):
    """prof = [(radius, z)...] spun around local Z."""
    bm = bmesh.new(); vs = [bm.verts.new((r, 0, z)) for r, z in prof]
    es = [bm.edges.new((vs[i], vs[i + 1])) for i in range(len(vs) - 1)]
    bmesh.ops.spin(bm, geom=vs + es, cent=(0, 0, 0), axis=(0, 0, 1), steps=steps, angle=2 * math.pi, use_duplicate=False)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    o = mesh_from_bm(bm, name, mat, smooth=True); o.location = loc; o.rotation_euler = [math.radians(a) for a in rot]
    return o

def extrude_profile(name, pts, width, mat=None, axis="Y"):
    """pts = [(x, z)] closed side profile, extruded symmetric along Y by width."""
    bm = bmesh.new(); vs = [bm.verts.new((x, -width / 2, z)) for x, z in pts]
    f = bm.faces.new(vs); r = bmesh.ops.extrude_face_region(bm, geom=[f])
    nv = [g for g in r["geom"] if isinstance(g, bmesh.types.BMVert)]
    bmesh.ops.translate(bm, verts=nv, vec=(0, width, 0)); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return mesh_from_bm(bm, name, mat)

def boolean(o, cutter, op="DIFFERENCE", apply=True, hide=True):
    m = o.modifiers.new("Bool", "BOOLEAN"); m.object = cutter; m.operation = op; m.solver = "EXACT"
    if apply:
        bpy.context.view_layer.objects.active = o
        o.modifiers.move_to_index("Bool", 0) if len(o.modifiers) > 1 else None
        bpy.ops.object.modifier_apply(modifier="Bool")
    if hide: bpy.data.objects.remove(cutter)
    return o

def array_lin(o, count, offset):
    m = o.modifiers.new("Arr", "ARRAY"); m.count = count; m.use_relative_offset = False
    m.use_constant_offset = True; m.constant_offset_displace = offset; return m

def parent(children, p):
    for c in children: c.parent = p
    return p

def empty(name, loc=(0, 0, 0)):
    o = bpy.data.objects.new(name, None); link(o); o.location = loc; return o

# ---------------------------------------------------------------- material node builder
class M:
    """tiny node builder: m = M('name'); b = m.bsdf; m.n('ShaderNodeTexNoise', Scale=5) ..."""
    def __init__(self, name):
        self.mat = bpy.data.materials.new(name); self.mat.use_nodes = True
        self.nt = self.mat.node_tree; self.N = self.nt.nodes; self.L = self.nt.links
        self.bsdf = self.N.get("Principled BSDF"); self.out = self.N.get("Material Output")
    def n(self, t, **kw):
        nd = self.N.new(t)
        for k, v in kw.items():
            if k.startswith("_"): setattr(nd, k[1:], v); continue
            self.set(nd, k.replace("__", " "), v)
        return nd
    def set(self, nd, name, v):
        for s in nd.inputs:
            if s.name == name and s.enabled:
                if isinstance(v, bpy.types.NodeSocket): self.L.new(v, s)
                else: s.default_value = v
                return s
        for s in nd.inputs:
            if s.name == name:
                if isinstance(v, bpy.types.NodeSocket): self.L.new(v, s)
                else: s.default_value = v
                return s
        raise KeyError(name)
    def link(self, a, b): self.L.new(a, b)
    def mix(self, fac, a, b, kind="RGBA", blend="MIX"):
        nd = self.N.new("ShaderNodeMix"); nd.data_type = kind; nd.blend_type = blend; nd.clamp_factor = True
        fi = [s for s in nd.inputs if s.name == "Factor" and s.type == "VALUE"][0]
        ai = [s for s in nd.inputs if s.name == "A" and s.type == ("RGBA" if kind == "RGBA" else "VALUE")][0]
        bi = [s for s in nd.inputs if s.name == "B" and s.type == ("RGBA" if kind == "RGBA" else "VALUE")][0]
        for sock, v in ((fi, fac), (ai, a), (bi, b)):
            if isinstance(v, bpy.types.NodeSocket): self.L.new(v, sock)
            else: sock.default_value = v
        return [s for s in nd.outputs if s.name == "Result" and s.type == ("RGBA" if kind == "RGBA" else "VALUE")][0]
    def math(self, op, a, b=0.0, clamp=False):
        nd = self.N.new("ShaderNodeMath"); nd.operation = op; nd.use_clamp = clamp
        for sock, v in ((nd.inputs[0], a), (nd.inputs[1], b)):
            if isinstance(v, bpy.types.NodeSocket): self.L.new(v, sock)
            else: sock.default_value = v
        return nd.outputs[0]
    def ramp(self, fac, stops):
        nd = self.N.new("ShaderNodeValToRGB"); self.L.new(fac, nd.inputs[0]); el = nd.color_ramp.elements
        el[0].position, el[0].color = stops[0][0], stops[0][1] if len(stops[0][1]) == 4 else stops[0][1] + (1,)
        el[1].position, el[1].color = stops[-1][0], stops[-1][1] if len(stops[-1][1]) == 4 else stops[-1][1] + (1,)
        for p, c in stops[1:-1]:
            e = el.new(p); e.color = c if len(c) == 4 else c + (1,)
        return nd.outputs[0]
    def mrange(self, v, a, b, c=0.0, d=1.0):
        return self.n("ShaderNodeMapRange", Value=v, **{"From Min": a, "From Max": b, "To Min": c, "To Max": d}).outputs["Result"]
    def coords(self, kind="Object"): return self.n("ShaderNodeTexCoord").outputs[kind]
    def noise(self, vec=None, scale=5, detail=6, rough=0.55, dist=0.0, out="Factor", dims=None):
        nd = self.n("ShaderNodeTexNoise", Scale=scale, Detail=detail, Roughness=rough, Distortion=dist)
        if dims: nd.noise_dimensions = dims
        if vec is not None: self.L.new(vec, nd.inputs["Vector"])
        return nd.outputs[out]
    def scale_vec(self, vec, s):
        nd = self.n("ShaderNodeMapping"); self.L.new(vec, nd.inputs["Vector"]); nd.inputs["Scale"].default_value = s
        return nd.outputs["Vector"]
    def bump(self, h, strength=0.3, dist=0.01, normal=None):
        nd = self.n("ShaderNodeBump", Strength=strength, Distance=dist); self.L.new(h, nd.inputs["Height"])
        if normal is not None: self.L.new(normal, nd.inputs["Normal"])
        return nd.outputs["Normal"]
    def image(self, path, vec=None, ext="CLIP", interp="Cubic", noncolor=False):
        nd = self.n("ShaderNodeTexImage"); nd.image = bpy.data.images.load(path, check_existing=True)
        nd.extension = ext; nd.interpolation = interp
        if noncolor: nd.image.colorspace_settings.name = "Non-Color"
        if vec is not None: self.L.new(vec, nd.inputs["Vector"])
        return nd
    def emission_out(self, color, strength):
        e = self.n("ShaderNodeEmission", Color=color, Strength=strength); self.L.new(e.outputs[0], self.out.inputs["Surface"]); return e

def simple(name, color, rough=0.5, metal=0.0, coat=0.0, emit=None, emit_s=0.0, trans=0.0, ior=1.45, alpha=1.0, spec=0.5):
    m = M(name); b = m.bsdf
    b.inputs["Base Color"].default_value = hexc(color) if isinstance(color, str) else color
    b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    b.inputs["Coat Weight"].default_value = coat; b.inputs["Transmission Weight"].default_value = trans
    b.inputs["IOR"].default_value = ior; b.inputs["Alpha"].default_value = alpha; b.inputs["Specular IOR Level"].default_value = spec
    if emit:
        b.inputs["Emission Color"].default_value = hexc(emit) if isinstance(emit, str) else emit
        b.inputs["Emission Strength"].default_value = emit_s
    return m.mat

def glass(name="Glass", tint="#2a3238", rough=0.02, dark=0.0):
    m = M(name); b = m.bsdf
    b.inputs["Base Color"].default_value = hexc(tint); b.inputs["Transmission Weight"].default_value = 1.0 - dark
    b.inputs["Roughness"].default_value = rough; b.inputs["IOR"].default_value = 1.5
    if dark: b.inputs["Metallic"].default_value = 0.0
    return m.mat

def grungy(name, color, rough=0.45, coat=0.6, dirt="#5a4c3c", dirt_amt=0.55, chips=0.5, rust=0.25, scratch=0.4,
           livery=None, primer="#8a8378", ground_z=0.0, height=3.0, streaks=0.4, metal_under=True):
    """Worn vehicle paint. livery = (image_path, xmin, xmax, zmin, zmax) mapped on +/-Y faces in object space."""
    m = M(name); b = m.bsdf; oc = m.coords("Object")
    base = hexc(color) if isinstance(color, str) else color
    col = base
    if livery:
        path, x0, x1, z0, z1 = livery
        sep = m.n("ShaderNodeSeparateXYZ"); m.link(oc, sep.inputs[0])
        geo = m.n("ShaderNodeNewGeometry"); ns = m.n("ShaderNodeSeparateXYZ"); m.link(geo.outputs["Normal"], ns.inputs[0])
        # world normal -> but object is not rotated in our builds, fine
        u = m.mrange(sep.outputs["X"], x0, x1)
        side_pos = m.math("GREATER_THAN", ns.outputs["Y"], 0.0)
        u2 = m.mix(side_pos, u, m.math("SUBTRACT", 1.0, u), kind="FLOAT")
        v = m.mrange(sep.outputs["Z"], z0, z1)
        cv = m.n("ShaderNodeCombineXYZ"); m.link(u2, cv.inputs[0]); m.link(v, cv.inputs[1])
        img = m.image(path, cv.outputs[0])
        side = m.math("GREATER_THAN", m.math("ABSOLUTE", ns.outputs["Y"]), 0.6)
        a = m.math("MULTIPLY", img.outputs["Alpha"], side)
        col = m.mix(a, base, img.outputs["Color"])
    # fading / uneven paint
    fade = m.noise(m.scale_vec(oc, (1, 1, 1)), scale=1.6, detail=4)
    col = m.mix(m.mrange(fade, 0.35, 0.75, 0.0, 0.18), col, hexc("#d8d0c0"), blend="SCREEN")
    # streaks (stretched noise running down)
    st = m.noise(m.scale_vec(oc, (14, 14, 0.6)), scale=3.0, detail=3)
    stm = m.math("MULTIPLY", m.mrange(st, 0.55, 0.8), streaks)
    # bottom grime gradient
    sep2 = m.n("ShaderNodeSeparateXYZ"); m.link(m.coords("Object"), sep2.inputs[0])
    low = m.mrange(sep2.outputs["Z"], ground_z + 1.1, ground_z + 0.15)
    nz = m.noise(oc, scale=6, detail=8, rough=0.65)
    lowm = m.math("MULTIPLY", low, m.mrange(nz, 0.3, 0.7, 0.4, 1.2))
    ao = m.n("ShaderNodeAmbientOcclusion", Distance=0.12); ao.samples = 8; ao.only_local = True
    crev = m.mrange(ao.outputs["AO"], 0.9, 0.4)
    dmask = m.math("MAXIMUM", m.math("MAXIMUM", lowm, stm), crev)
    dmask = m.math("MULTIPLY", dmask, dirt_amt, clamp=True)
    col = m.mix(dmask, col, hexc(dirt))
    # edge chips via bevel normal difference
    bev = m.n("ShaderNodeBevel", Radius=0.015); bev.samples = 8
    geo2 = m.n("ShaderNodeNewGeometry")
    dot = m.n("ShaderNodeVectorMath"); dot.operation = "DOT_PRODUCT"; m.link(bev.outputs[0], dot.inputs[0]); m.link(geo2.outputs["Normal"], dot.inputs[1])
    edge = m.mrange(dot.outputs["Value"], 0.995, 0.93)
    cn = m.noise(oc, scale=22, detail=10, rough=0.7)
    chipm = m.math("MULTIPLY", m.math("MULTIPLY", edge, m.mrange(cn, 0.45, 0.6)), chips, clamp=True)
    # scattered chips + scratches on faces
    sc = m.n("ShaderNodeTexVoronoi", Scale=9.0, Randomness=1.0); sc.feature = "DISTANCE_TO_EDGE"; m.link(m.scale_vec(oc, (1, 6, 1)), sc.inputs["Vector"])
    scr = m.math("MULTIPLY", m.mrange(sc.outputs["Distance"], 0.004, 0.0), m.mrange(m.noise(oc, scale=3, detail=2), 0.55, 0.65))
    scr = m.math("MULTIPLY", scr, scratch, clamp=True)
    chip_all = m.math("MAXIMUM", chipm, scr)
    under = m.mix(m.mrange(cn, 0.5, 0.62), hexc(primer), hexc("#6d6a66") if metal_under else hexc(primer))
    col = m.mix(chip_all, col, under)
    # rust near the bottom and on chips
    rn = m.noise(oc, scale=9, detail=10, rough=0.7)
    rmask = m.math("MULTIPLY", m.math("MULTIPLY", m.mrange(rn, 0.58, 0.7), m.math("MAXIMUM", low, chip_all)), rust, clamp=True)
    rcol = m.mix(m.noise(oc, scale=40, detail=4), hexc("#5a2c14"), hexc("#8a4a22"))
    col = m.mix(rmask, col, rcol)
    m.link(col, b.inputs["Base Color"])
    rgh = m.mix(dmask, rough, 0.85, kind="FLOAT"); rgh = m.mix(m.math("MAXIMUM", chip_all, rmask), rgh, 0.7, kind="FLOAT")
    m.link(rgh, b.inputs["Roughness"])
    cw = m.math("MULTIPLY", m.math("SUBTRACT", 1.0, m.math("MAXIMUM", dmask, m.math("MAXIMUM", chip_all, rmask))), coat)
    m.link(cw, b.inputs["Coat Weight"]); b.inputs["Coat Roughness"].default_value = 0.12
    # orange peel + dents bump
    op = m.noise(oc, scale=180, detail=2)
    dn = m.noise(oc, scale=1.4, detail=2)
    h = m.math("ADD", m.math("MULTIPLY", op, 0.15), m.math("MULTIPLY", dn, 1.0))
    h = m.math("ADD", h, m.math("MULTIPLY", rmask, 1.5))
    nrm = m.bump(h, strength=0.08, dist=0.02)
    m.link(nrm, b.inputs["Normal"]); m.link(nrm, b.inputs["Coat Normal"])
    return m.mat

def rubber(name="Rubber", color="#141312", rough=0.75):
    m = M(name); b = m.bsdf; oc = m.coords("Object")
    b.inputs["Base Color"].default_value = hexc(color); b.inputs["Roughness"].default_value = rough
    dust = m.mrange(m.noise(oc, scale=8, detail=6), 0.45, 0.75, 0, 0.6)
    m.link(m.mix(dust, hexc(color), hexc("#5b5247")), b.inputs["Base Color"])
    m.link(m.bump(m.noise(oc, scale=300, detail=2), 0.1, 0.002), b.inputs["Normal"])
    return m.mat

def brushed(name="Alu", color="#b8b6b0", rough=0.3, dirt=0.3):
    m = M(name); b = m.bsdf; oc = m.coords("Object")
    b.inputs["Metallic"].default_value = 1.0
    n = m.noise(m.scale_vec(oc, (1, 1, 60)), scale=40, detail=4)
    m.link(m.mix(m.mrange(n, 0.3, 0.7, 0, 1), rough * 0.7, rough * 1.3, kind="FLOAT"), b.inputs["Roughness"])
    d = m.mrange(m.noise(oc, scale=5, detail=6), 0.5, 0.75, 0, dirt)
    m.link(m.mix(d, hexc(color), hexc("#4a4238")), b.inputs["Base Color"])
    return m.mat

def asphalt(name="Asphalt", lines=None):
    m = M(name); b = m.bsdf; oc = m.coords("Object")
    agg = m.n("ShaderNodeTexVoronoi", Scale=180.0); m.link(oc, agg.inputs["Vector"])
    big = m.noise(oc, scale=0.35, detail=6)
    c = m.ramp(m.math("ADD", m.math("MULTIPLY", agg.outputs["Distance"], 0.5), m.math("MULTIPLY", big, 0.6)),
               [(0.2, hexc("#1d1c1b")), (0.5, hexc("#3a3836")), (0.8, hexc("#5b5852"))])
    stain = m.mrange(m.noise(oc, scale=0.8, detail=5), 0.62, 0.75)
    c = m.mix(m.math("MULTIPLY", stain, 0.8), c, hexc("#0f0e0d"))
    cr = m.n("ShaderNodeTexVoronoi", Scale=0.6, Randomness=1.0); cr.feature = "DISTANCE_TO_EDGE"
    m.link(m.n("ShaderNodeMapping", Vector=m.coords("Object")).outputs[0], cr.inputs["Vector"])
    crack = m.math("MULTIPLY", m.mrange(cr.outputs["Distance"], 0.012, 0.0), m.mrange(m.noise(oc, scale=2, detail=3), 0.5, 0.6))
    c = m.mix(crack, c, hexc("#0a0a0a"))
    if lines:  # painted parking lines: list of (x0, x1, y0, y1)
        sep = m.n("ShaderNodeSeparateXYZ"); m.link(oc, sep.inputs[0]); tot = None
        for x0, x1, y0, y1 in lines:
            a = m.math("MULTIPLY", m.math("MULTIPLY", m.math("GREATER_THAN", sep.outputs["X"], x0), m.math("LESS_THAN", sep.outputs["X"], x1)),
                       m.math("MULTIPLY", m.math("GREATER_THAN", sep.outputs["Y"], y0), m.math("LESS_THAN", sep.outputs["Y"], y1)))
            tot = a if tot is None else m.math("MAXIMUM", tot, a)
        worn = m.math("MULTIPLY", tot, m.mrange(m.noise(oc, scale=12, detail=8), 0.35, 0.6), clamp=True)
        c = m.mix(worn, c, hexc("#d9cfa9"))
    m.link(c, b.inputs["Base Color"])
    m.link(m.mrange(agg.outputs["Distance"], 0, 1, 0.75, 0.95), b.inputs["Roughness"])
    m.link(m.bump(m.math("ADD", agg.outputs["Distance"], m.math("MULTIPLY", crack, -2)), 0.35, 0.01), b.inputs["Normal"])
    return m.mat

def brick(name="Brick", color="#7a3f2c", mortar="#a59a8a"):
    m = M(name); b = m.bsdf; oc = m.coords("Object")
    sep = m.n("ShaderNodeSeparateXYZ"); m.link(oc, sep.inputs[0])
    cv = m.n("ShaderNodeCombineXYZ"); m.link(sep.outputs["X"], cv.inputs[0]); m.link(sep.outputs["Z"], cv.inputs[1])
    br = m.n("ShaderNodeTexBrick", Scale=1.0, **{"Mortar Size": 0.012, "Brick Width": 0.215, "Row Height": 0.075})
    br.offset = 0.5; m.link(cv.outputs[0], br.inputs["Vector"])
    vn = m.noise(oc, scale=30, detail=6)
    br.inputs["Color1"].default_value = hexc(color); br.inputs["Color2"].default_value = hexc("#5e3022")
    br.inputs["Mortar"].default_value = hexc(mortar)
    c = m.mix(m.mrange(vn, 0.4, 0.7, 0, 0.35), br.outputs["Color"], hexc("#3b2a22"))
    soot = m.mrange(sep.outputs["Z"], 0.0, 1.2, 0.5, 0.0)
    c = m.mix(soot, c, hexc("#2a2420"))
    m.link(c, b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.85
    m.link(m.bump(m.math("ADD", m.math("MULTIPLY", br.outputs["Factor"], -1.0), m.math("MULTIPLY", vn, 0.3)), 0.5, 0.01), b.inputs["Normal"])
    return m.mat
