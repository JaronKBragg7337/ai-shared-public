# Lead_W (field-trip drone-truck series, his partner's design round 11/29): the bits the MetaHuman wardrobe does not have.
#   blender -b --python make_extras.py -- <W1|W2|W3> [preview]
# Reads woman/assets/<id>/SKM_face.fbx (ue_build.py export, rest A-pose, same frame as the body) and writes:
#   hair_wild.abc   - extra strands that sit ON TOP of the stock MetaHuman groom (kept on, options "keep_stock_hair"):
#                     side-swept bangs (part on her left, sweeping across the forehead to her right brow / outer eye, like
#                     his partner's sketch) + a few loose face-framing strands; "knot": a small messy crown knot for half up / half down
#   head_props.fbx  - thin dark glasses ("glasses": true) + small silver hoops ("earrings": true), static mesh, same frame
#   extras_prev_*.png - Cycles preview on the head skin
# Same export conventions as inventor/scripts/make_hair.py (Blender m x100 = Unreal cm; Alembic copy authored (x,-z,-y); POLY curves;
# widths x100 by hand). Logs "EXTRAS".
import bpy, bmesh, os, sys, json, math
import numpy as np
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else ["W1"]
ID = argv[0]; PREVIEW = "preview" in argv
HERE = "C:/Users/lilli/AI-Shared/projects/heartbeat-tv/field-trip-series/characters/woman"
AS = "%s/assets/%s" % (HERE, ID); O = json.load(open(HERE + "/scripts/options.json"))[ID]
X = dict(dict(bang_n=5200, bang_len=(0.15, 0.21), bang_side=1.0, part=0.032, frame_n=70, knot_n=6000, seed=5, pts=24,
              radius=0.000036, melanin=0.95, redness=0.12, lift=0.007,
              knot_back=0.045, bang_out=0.0, knot_off=0.028, knot_r=0.017, knot_rv=0.008, knot_h=0.012, knot_tuck=0.012), **O.get("extras", {}))
def P(*m): print("EXTRAS", ID, "|", *m, flush=True)
rng = np.random.default_rng(int(X["seed"]))

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=AS + "/SKM_face.fbx", use_anim=False, ignore_leaf_bones=True, automatic_bone_orientation=False)
face = next(o for o in bpy.context.scene.objects if o.type == "MESH"); arm = next(o for o in bpy.context.scene.objects if o.type == "ARMATURE")
bpy.context.view_layer.update()
mats = [m.name if m else "" for m in face.data.materials]; P("face materials", mats)
skin_idx = next(i for i, m in enumerate(mats) if "Skin_Baked_LOD0" in m)
bm = bmesh.new(); bm.from_mesh(face.data); bm.transform(face.matrix_world)
# eyes (LOD0 eye material) for the glasses
eye_idx = [i for i, m in enumerate(mats) if "eye" in m.lower() and "lash" not in m.lower() and ("LOD0" in m or "lod" not in m.lower())]
eyeV = {"l": [], "r": []}
bm.faces.ensure_lookup_table()
for f in bm.faces:
    if f.material_index in eye_idx:
        for v in f.verts: eyeV["l" if v.co.x > 0 else "r"].append(v.co.copy())
EYE = {s: (sum(v, Vector()) / len(v)) if v else None for s, v in eyeV.items()}
P("eye materials", [mats[i] for i in eye_idx], "eye centres", {s: tuple(round(x, 3) for x in c) if c else None for s, c in EYE.items()})
bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.material_index != skin_idx], context="FACES")
bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context="VERTS")
bm.normal_update(); bm.verts.ensure_lookup_table()
head = bpy.data.meshes.new("HeadSkin"); bm.to_mesh(head); headob = bpy.data.objects.new("HeadSkin", head); bpy.context.scene.collection.objects.link(headob)
bvh = BVHTree.FromBMesh(bm)
V = np.array([v.co[:] for v in bm.verts]); top = V[:, 2].max()
band = V[V[:, 2] > top - 0.06]; yc = (band[:, 1].min() + band[:, 1].max()) / 2; xc = float(np.median(band[:, 0]))
C = Vector((xc, yc, top - 0.085)); FRONT_Y = V[:, 1].min()          # forward = -Y
if EYE["l"] is None:   # fallback: eyes ~11.5 cm below the top, 3.2 cm off centre
    for s, sg in (("l", 1), ("r", -1)): EYE[s] = Vector((xc + sg * 0.032, FRONT_Y + 0.03, top - 0.115))
BROW = (EYE["l"].z + EYE["r"].z) / 2 + 0.022
P("top", round(top, 4), "centre", tuple(round(x, 3) for x in C), "front y", round(FRONT_Y, 3), "brow z", round(BROW, 3))
UP = Vector((0, 0, 1)); FWD = Vector((0, -1, 0))
def onsurf(p, off):
    loc, nn, _, d = bvh.find_nearest(p)
    if loc is None: return p
    if (p - loc).dot(nn) < off: return loc + nn * off
    return p
def smooth(pts, it=2):
    for _ in range(it): pts = [pts[0]] + [(pts[i - 1] + pts[i] * 2 + pts[i + 1]) / 4 for i in range(1, len(pts) - 1)] + [pts[-1]]
    return pts
def rv(): return Vector(rng.normal(size=3)).normalized()
NP = int(X["pts"]); strands = []; scale = []
def resample(pts, n=NP):
    d = [0.0]
    for i in range(1, len(pts)): d.append(d[-1] + (pts[i] - pts[i - 1]).length)
    out = []; j = 0
    for k in range(n):
        t = d[-1] * k / (n - 1)
        while j < len(d) - 2 and d[j + 1] < t: j += 1
        a = (t - d[j]) / max(d[j + 1] - d[j], 1e-9); out.append(pts[j].lerp(pts[j + 1], a))
    return out
SIDE = float(X["bang_side"])          # +1: part on her left (+X), the fringe sweeps to her right (-X)
# ---- 1. side-swept bangs: roots in a strip behind the front hairline, from the part across; each strand rises a little off
# the scalp, comes forward over the hairline and sweeps down-and-across the forehead, ending at her right brow / outer eye /
# temple (longer the further across), lying on the face surface with a layered offset (outer strands sit further out)
if O.get("bangs"):
    part_x = xc + SIDE * float(X["part"]); far_x = xc - SIDE * 0.068
    hl = top - 0.060                                                # front hairline height (approx)
    for k in range(int(X["bang_n"])):
        u = rng.random() ** 0.85                                    # 0 at the part .. 1 at the far temple
        rx = part_x + (xc - SIDE * 0.045 - part_x) * u + rng.normal() * 0.004
        rz = hl + 0.008 + rng.random() * 0.030; ry = FRONT_Y + 0.02
        r0 = onsurf(Vector((rx, ry - 0.2, rz)), 0.0)                 # project from in front onto the scalp
        loc, nn, _, _ = bvh.find_nearest(Vector((rx, C.y - 0.06, rz))); r0 = loc if loc is not None else r0
        L = X["bang_len"][0] + (X["bang_len"][1] - X["bang_len"][0]) * (0.3 + 0.7 * u) * (0.8 + 0.4 * rng.random())
        # end point: across the forehead on the far side, dropping to the outer brow / upper cheek
        # v2: the ends land along the outer brow and the temple (the fringe brushes the brow, never curtains the eye)
        ex = far_x + SIDE * 0.022 * (1 - u) + rng.normal() * 0.005
        ez = BROW + 0.012 - 0.028 * u ** 1.6 - rng.random() * 0.010
        end = onsurf(Vector((ex, FRONT_Y - 0.1, ez)), 0.0)
        loc, nn2, _, _ = bvh.find_nearest(Vector((ex, FRONT_Y + 0.02, ez))); end = loc if loc is not None else end
        layer = 0.003 + 0.006 * rng.random() ** 1.5 + 0.002 * (1 - u) + float(X.get("bang_out", 0.0))   # v2 W3: bang_out lays the sweep over the stock fringe
        lift = X["lift"] * (0.6 + 0.8 * rng.random())
        mid = r0.lerp(end, 0.35) + FWD * 0.008 + UP * 0.004          # the fringe lifts and rounds over the hairline
        pts = []
        for i in range(40):
            t = i / 39
            p = (r0 * (1 - t) ** 2 + mid * 2 * t * (1 - t) + end * t * t)
            p = onsurf(p, layer + lift * math.sin(math.pi * min(1, t * 1.6)) * (1 - t) + 0.002)
            pts.append(p)
        # clip to the length; frizz + a slight wave
        a1, a2 = rv(), rv(); ph = rng.random() * 6.28
        pts = resample(smooth(pts, 3))
        tot = sum((pts[i] - pts[i - 1]).length for i in range(1, len(pts)))
        if tot > L:
            acc = 0.0; cut = len(pts)
            for i in range(1, len(pts)):
                acc += (pts[i] - pts[i - 1]).length
                if acc > L: cut = i; break
            pts = resample(pts[:max(cut, 3)])
        pts = [onsurf(q + (a1 * math.sin(ph + i * 0.5) + a2 * math.cos(ph + i * 0.8)) * 0.0012 * (i / NP), layer * 0.7) for i, q in enumerate(pts)]
        strands.append(pts); scale.append(0.9)
    # loose face-framing strands: from the temples / in front of the ears, falling to the jaw (the messy part of the updo)
    for k in range(int(X["frame_n"])):
        s = 1 if rng.random() < 0.5 else -1
        r0 = Vector((xc + s * (0.058 + rng.random() * 0.012), C.y - 0.035 - rng.random() * 0.02, hl - 0.02 - rng.random() * 0.03))
        loc, nn, _, _ = bvh.find_nearest(r0); r0 = loc if loc is not None else r0
        L = 0.11 + rng.random() * 0.07; pts = [r0]; p = r0.copy(); d = (Vector((s * 0.25, -0.35, -1.0))).normalized()
        for i in range(NP - 1):
            d = (d + rv() * 0.12 + Vector((0, 0, -0.08))).normalized(); p = onsurf(p + d * L / (NP - 1), 0.006); pts.append(p)
        strands.append(smooth(pts, 2)); scale.append(0.75)
# ---- 2. the half-up crown knot: strands from the upper back of the head gather to a point at the crown and wind round it
if O.get("knot"):
    K = Vector((xc, C.y + float(X["knot_back"]), top - 0.005))                       # crown, a little behind the top
    loc, nn, _, _ = bvh.find_nearest(K); K = loc + nn * float(X["knot_off"]) if loc is not None else K
    kn = nn if loc is not None else UP
    a1 = (kn.cross(Vector((1, 0, 0)))).normalized(); a2 = kn.cross(a1).normalized()
    for k in range(int(X["knot_n"])):
        # roots: a band from the temples round the upper back (the part that is pulled up)
        ang = (rng.random() - 0.5) * math.radians(230); hz = top - 0.04 - rng.random() * 0.04
        rp = Vector((xc + math.sin(ang) * 0.09, C.y + math.cos(ang) * 0.10, hz))
        loc, nr, _, _ = bvh.find_nearest(rp)
        if loc is None: continue
        r0 = loc; pts = []
        # gather: along the scalp to the knot base, then 1.2-2 turns round the knot (radius 1.6-2.6 cm), tucked in
        g = 14
        for i in range(g):
            t = i / (g - 1); p = r0.lerp(K - kn * 0.02, t ** 0.8); pts.append(onsurf(p, 0.006 + 0.006 * t * t))
        turns = 1.0 + rng.random() * 1.2; R = float(X["knot_r"]) + rng.random() * float(X["knot_rv"]); ph = rng.random() * 6.28; hgt = 0.004 + rng.random() * float(X["knot_h"])
        r2 = 0.004 + rng.random() * 0.011; ph2 = rng.random() * 6.28; tw = 0.5 + rng.random() * 1.5
        for i in range(1, 22):
            t = i / 21; th = ph + t * turns * 6.28
            rad_ = a1 * math.cos(th) + a2 * math.sin(th); phi = ph2 + t * tw * 6.28   # v2: strands wrap a fat, uneven torus (messy, not a neat cylinder)
            q = K + rad_ * R * (1 - 0.25 * t) + (rad_ * math.cos(phi) + kn * math.sin(phi)) * r2 + kn * (hgt * math.sin(t * 3.14) - float(X["knot_tuck"])) + rv() * 0.003
            pts.append(q)
        strands.append(resample(smooth(pts, 2))); scale.append(0.9)
        if rng.random() < 0.05:    # flyaways out of the knot
            q = pts[-1]; d = (kn + rv() * 0.8).normalized(); fl = [q + d * 0.04 * i / (NP - 1) + rv() * 0.002 * i / NP for i in range(NP)]
            strands.append(fl); scale.append(0.6)
P("strands", len(strands))
if strands:
    pos = np.array([[q[:] for q in resample(s)] for s in strands], np.float32).reshape(-1, 3); P("pos", pos.shape)
    ok = np.isfinite(pos.reshape(len(strands), NP, 3)).all(axis=(1, 2)); P("finite strands", int(ok.sum()), "of", len(strands))
    strands = [s_ for s_, k_ in zip(strands, ok) if k_]; scale = [s_ for s_, k_ in zip(scale, ok) if k_]; pos = pos.reshape(-1, NP, 3)[ok].reshape(-1, 3)
    pos = np.ascontiguousarray(pos, dtype=np.float32)
    cv = bpy.data.hair_curves.new("HairPrev"); P("cv new"); cv.add_curves([NP] * len(strands)); P("curves added", len(cv.curves), len(cv.points))
    cv.attributes["position"].data.foreach_set("vector", pos.ravel()); P("positions set")
    taper = (np.tile(np.linspace(1.0, 0.3, NP), len(strands)) * np.repeat(np.array(scale, np.float32), NP)).astype(np.float32) * X["radius"]
    rad = cv.attributes.get("radius") or cv.attributes.new("radius", "FLOAT", "POINT"); rad.data.foreach_set("value", taper); P("radius set")
    hair = bpy.data.objects.new("HairPrev", cv); bpy.context.scene.collection.objects.link(hair); P("linked")
    cv2 = bpy.data.hair_curves.new("HairWildUE"); cv2.add_curves([NP] * len(strands))
    ct = cv2.attributes.get("curve_type")
    if ct is None: ct = cv2.attributes.new("curve_type", "INT8", "CURVE")
    ct.data.foreach_set("value", np.ones(len(strands), np.int8)); P("cv2 poly")
    pe = np.ascontiguousarray(pos.copy()); pe[:, 1] = -pos[:, 2]; pe[:, 2] = -pos[:, 1]
    cv2.attributes["position"].data.foreach_set("vector", pe.ravel()); P("cv2 positions")
    r2 = cv2.attributes.get("radius") or cv2.attributes.new("radius", "FLOAT", "POINT"); r2.data.foreach_set("value", taper * 100.0)
    hx = bpy.data.objects.new("HairWild", cv2); bpy.context.scene.collection.objects.link(hx)
    bpy.ops.object.select_all(action="DESELECT"); hx.select_set(True); bpy.context.view_layer.objects.active = hx
    bpy.ops.wm.alembic_export(filepath=AS + "/hair_wild.abc", selected=True, start=1, end=1, global_scale=100.0, export_hair=False, export_particles=False, uvs=False, normals=False)
    bpy.data.objects.remove(hx, do_unlink=True)
    P("exported hair_wild.abc", os.path.getsize(AS + "/hair_wild.abc") // 1024, "KB")
elif os.path.exists(AS + "/hair_wild.abc"): os.remove(AS + "/hair_wild.abc")

# ---- 3. head props: glasses + earrings (one static mesh, two materials)
props = []
def tube(path, r, name, closed=False, seg=8):
    cu = bpy.data.curves.new(name, "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = r; cu.bevel_resolution = 2; cu.resolution_u = 4
    sp = cu.splines.new("POLY"); sp.points.add(len(path) - 1)
    for i, p in enumerate(path): sp.points[i].co = (p.x, p.y, p.z, 1)
    sp.use_cyclic_u = closed
    ob = bpy.data.objects.new(name, cu); bpy.context.scene.collection.objects.link(ob); return ob
if O.get("glasses"):
    gl = []
    ez = (EYE["l"].z + EYE["r"].z) / 2; ipd = (EYE["l"] - EYE["r"]).length
    front = min(EYE["l"].y, EYE["r"].y) - 0.021                    # lens plane ~2 cm in front of the eyeball centres (clears the lashes)
    w, h = 0.0255, 0.0185                                           # half-width / half-height of each rim (soft rectangle)
    for s in ("l", "r"):
        c = Vector((EYE[s].x + (0.003 if s == "l" else -0.003), front, ez + 0.002)); path = []
        for i in range(48):
            th = i / 48 * 6.283; cx, cz = math.cos(th), math.sin(th)
            ex_ = 3.2; rx = w * abs(cx) ** (2 / ex_) * (1 if cx >= 0 else -1); rz = h * abs(cz) ** (2 / ex_) * (1 if cz >= 0 else -1)
            if cz < 0: rx *= 0.93 + 0.07 * (1 - abs(cz))             # slightly narrower at the bottom
            path.append(c + Vector((rx, 0.002 * (rx / w) ** 2 * (1 if s == "l" else 1), rz)))
        gl.append(tube(path, 0.0011, "Rim_" + s, closed=True))
        # temple arm: from the outer rim corner straight back to above the ear, then a small bend down
        sg = 1 if s == "l" else -1; o = c + Vector((sg * w, 0, h * 0.45))
        ear = Vector((xc + sg * 0.074, C.y + 0.01, ez + 0.003))
        loc, nn, _, _ = bvh.find_nearest(ear); ear_ = loc + nn * 0.004 if loc is not None else ear
        tp = [o, o + Vector((sg * 0.006, 0.01, 0)), Vector((ear_.x, (o.y + ear_.y) / 2, o.z)), Vector((ear_.x, ear_.y, o.z - 0.002)), Vector((ear_.x - sg * 0.002, ear_.y + 0.012, o.z - 0.016))]
        tp = [onsurf(q, 0.0035) if i >= 2 else q for i, q in enumerate(tp)]
        gl.append(tube(tp, 0.0009, "Temple_" + s))
    cl_, cr_ = Vector((EYE["l"].x - w + 0.003, front, ez + 0.006)), Vector((EYE["r"].x + w - 0.003, front, ez + 0.006))
    gl.append(tube([cr_, (cr_ + cl_) / 2 + Vector((0, -0.002, 0.003)), cl_], 0.0010, "Bridge"))
    m = bpy.data.materials.new("M_Glasses"); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (0.02, 0.018, 0.018, 1); b.inputs["Roughness"].default_value = 0.3
    for o in gl: o.data.materials.append(m)
    props += gl; P("glasses ipd %.3f lens plane y %.3f" % (ipd, front))
if O.get("earrings"):
    # earlobe = the lowest head-skin point on each side of the ear zone
    for sg in (1, -1):
        zone = V[(np.abs(V[:, 0] - xc) > 0.062) * ((V[:, 0] - xc) * sg > 0) * (np.abs(V[:, 1] - (C.y + 0.005)) < 0.03) * (V[:, 2] > top - 0.17) * (V[:, 2] < top - 0.11)]
        if not len(zone): P("no earlobe zone", sg); continue
        lob = Vector(zone[np.argmin(zone[:, 2])].tolist()) + Vector((0, 0, 0.004)); P("earlobe", sg, tuple(round(x, 3) for x in lob))
        R = 0.0075; path = [lob + Vector((sg * 0.0025, 0, 0)) + Vector((0, math.sin(t) * R, -R + math.cos(t) * R)) * 1.0 for t in np.linspace(0, 6.283, 28, endpoint=False)]
        o = tube(path, 0.0006, "Hoop_%d" % sg, closed=True)
        m = bpy.data.materials.get("M_Silver") or bpy.data.materials.new("M_Silver"); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
        b.inputs["Base Color"].default_value = (0.75, 0.75, 0.77, 1); b.inputs["Metallic"].default_value = 1.0; b.inputs["Roughness"].default_value = 0.25
        o.data.materials.append(m); props.append(o)
pf = AS + "/head_props.fbx"
if props:
    bpy.ops.object.select_all(action="DESELECT")
    for o in props: o.select_set(True)
    bpy.context.view_layer.objects.active = props[0]
    bpy.ops.object.convert(target="MESH")
    props = [o for o in bpy.context.selected_objects]
    bpy.ops.object.join(); po = bpy.context.view_layer.objects.active; po.name = "HeadProps"
    for f in po.data.polygons: f.use_smooth = True
    bpy.ops.object.select_all(action="DESELECT"); po.select_set(True)
    # Unreal cm, same frame as the body/face FBX import (as make_poses.py drone_frame.fbx)
    bpy.ops.export_scene.fbx(filepath=pf, use_selection=True, object_types={"MESH"}, mesh_smooth_type="FACE")   # same as make_poses.py drone_frame.fbx
    P("exported head_props.fbx", len(po.data.vertices), "verts")
elif os.path.exists(pf): os.remove(pf)
json.dump({"top": float(top), "centre": list(C[:]), "eyes": {s: list(EYE[s][:]) for s in EYE}, "brow": BROW, "strands": len(strands)}, open(AS + "/extras.json", "w"), indent=1)

# ---- preview
sc = bpy.context.scene; sc.render.engine = "CYCLES"; sc.cycles.samples = 24; sc.cycles.device = "GPU"
try:
    pr = bpy.context.preferences.addons["cycles"].preferences; pr.compute_device_type = "OPTIX"; pr.get_devices()
    for d in pr.devices: d.use = True
except Exception as e: P("gpu", e)
sc.render.resolution_x = 520; sc.render.resolution_y = 620
if strands:
    mh = bpy.data.materials.new("Hair"); mh.use_nodes = True; nt = mh.node_tree; [nt.nodes.remove(n) for n in list(nt.nodes) if n.type != "OUTPUT_MATERIAL"]
    hb_ = nt.nodes.new("ShaderNodeBsdfHairPrincipled"); hb_.parametrization = "MELANIN"; hb_.inputs["Melanin"].default_value = X["melanin"]; hb_.inputs["Melanin Redness"].default_value = X["redness"]
    nt.links.new(hb_.outputs[0], nt.nodes["Material Output"].inputs["Surface"]); cv.materials.append(mh)
ms = bpy.data.materials.new("Skin"); ms.use_nodes = True; ms.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.75, 0.55, 0.45, 1); head.materials.append(ms)
face.hide_render = True
w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[1].default_value = 0.35
for nm, loc, e in (("K", (-1.5, -2.0, 2.6), 160), ("F", (1.6, -1.5, 1.9), 60), ("R", (0.5, 1.8, 2.4), 120)):
    l = bpy.data.objects.new(nm, bpy.data.lights.new(nm, "AREA")); l.data.energy = e; l.data.size = 1.2; l.location = loc
    l.rotation_euler = (Vector((C.x, C.y, C.z)) - Vector(loc)).to_track_quat("-Z", "Y").to_euler(); sc.collection.objects.link(l)
cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam")); sc.collection.objects.link(cam); sc.camera = cam; cam.data.lens = 85
frames = []
for name, ang in (("front", 0), ("q34", -40), ("side", 90), ("back", 180)):
    a = math.radians(ang); dist = 1.0; loc = Vector((C.x + math.sin(a) * dist, C.y - math.cos(a) * dist, C.z - 0.01))
    cam.location = loc; cam.rotation_euler = (Vector((C.x, C.y, C.z - 0.02)) - loc).to_track_quat("-Z", "Y").to_euler()
    sc.render.filepath = AS + "/extras_prev_%s.png" % name; bpy.ops.render.render(write_still=True); frames.append(sc.render.filepath)
try:
    from PIL import Image
    ims = [Image.open(f) for f in frames]; out = Image.new("RGB", (sum(i.width for i in ims), ims[0].height)); x = 0
    for i in ims: out.paste(i.convert("RGB"), (x, 0)); x += i.width
    out.save(AS + "/extras_preview.png"); P("preview", AS + "/extras_preview.png")
except Exception as e: P("preview join (run inventor/scripts/join_prev.py)", e)
