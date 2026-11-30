# Inventor v2: grow a wild, messy, standing-up head of hair as real strands on the MetaHuman scalp, for an Unreal groom.
#   blender -b --python make_hair.py -- <ID> [preview]
# Reads assets/<id>/SKM_face.fbx (exported by ue_build.py), picks the scalp (head skin above a hairline), grows strand clumps
# (lift + outward spray + curl + frizz + flyaways), keeps them outside the head, exports assets/<id>/hair_wild.abc
# (Blender metres x100 = Unreal cm, default Unreal groom conversion) and a Cycles preview assets/<id>/hair_preview.png.
# Shape knobs per option in options.json "wild_hair" (all optional).
import bpy, bmesh, os, sys, json, math
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else ["B"]
ID = argv[0]; PREVIEW = "preview" in argv
HERE = os.environ.get("INV_HERE", "C:/Users/lilli/AI-Shared/projects/heartbeat-tv/field-trip-series/characters/inventor")   # v4: INV_HERE=characters/woman for Lead_W
AS = "%s/assets/%s" % (HERE, ID)
O = json.load(open(HERE + "/scripts/options.json"))[ID]
W = dict(dict(strands=70000, guides=320, length=0.095, len_top=1.25, len_back=0.6, lift=0.55, spray=0.5, curl=0.006,
              frizz=0.0035, clump=0.55, fly=0.08, droop=0.25, hairline=0.058, temple=0.012, side=0.105, back=0.16,
              seed=11, pts=16, radius=0.000042, melanin=0.42, redness=0.85), **O.get("wild_hair", {}))
def P(*m): print("HAIR", ID, "|", *m, flush=True)
rng = np.random.default_rng(int(W["seed"]))

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=AS + "/SKM_face.fbx", use_anim=False, ignore_leaf_bones=True, automatic_bone_orientation=False)
face = next(o for o in bpy.context.scene.objects if o.type == "MESH"); arm = next(o for o in bpy.context.scene.objects if o.type == "ARMATURE")
bpy.context.view_layer.update()
# head skin, LOD0 only, in world metres
skin_idx = next(i for i, m in enumerate(face.data.materials) if m and "Skin_Baked_LOD0" in m.name)
bm = bmesh.new(); bm.from_mesh(face.data); bm.transform(face.matrix_world)
bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.material_index != skin_idx], context="FACES")
bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context="VERTS")
bm.normal_update(); bm.verts.ensure_lookup_table(); bm.faces.ensure_lookup_table()
head = bpy.data.meshes.new("HeadSkin"); bm.to_mesh(head)
headob = bpy.data.objects.new("HeadSkin", head); bpy.context.scene.collection.objects.link(headob)
bvh = BVHTree.FromBMesh(bm)
V = np.array([v.co[:] for v in bm.verts]); top = V[:, 2].max()
hb = arm.matrix_world @ arm.data.bones["head"].head_local
# head centre: x of the mid-plane, y from the skull (front-most / back-most points near the top), forward = -Y (Blender import of UE +Y)
band = V[V[:, 2] > top - 0.06]; yc = (band[:, 1].min() + band[:, 1].max()) / 2; xc = float(np.median(band[:, 0]))
C = Vector((xc, yc, top - 0.085)); P("top", round(top, 4), "head bone", tuple(round(x, 3) for x in hb), "centre", tuple(round(x, 3) for x in C))

def hmax(f, s):
    """how far below the top the hair goes, by forward f (m, + = face side) and side distance s"""
    front = W["hairline"] - W["temple"] * min(1.0, max(0.0, (s - 0.03) / 0.03))
    # v3: an irregular front edge (no straight "hat brim"): a little wave along the hairline + a slight point in the middle
    ang = math.atan2(s, max(f, 1e-4))
    front += W.get("edge_wave", 0.0) * (0.6 * math.sin(ang * 9.0 + 0.7) + 0.4 * math.sin(ang * 23.0 + 2.1)) + W.get("peak", 0.0) * max(0.0, 1 - s / 0.025)
    if f > 0.04: return front
    if f > -0.02: k = (f + 0.02) / 0.06; return front * k + W["side"] * (1 - k)
    k = min(1.0, (-0.02 - f) / 0.06); return W["side"] * (1 - k) + W["back"] * k
def on_scalp(p):
    f = -(p[1] - C.y); s = abs(p[0] - C.x); h = top - p[2]
    if f > -0.035 and s > 0.062 and h > 0.085: return False      # ears + sideburn zone (the beard covers the cheeks)
    return h < hmax(f, s)
# area-weighted root sampling on scalp triangles
tris = []; areas = []
for f in bm.faces:
    c = f.calc_center_median()
    if on_scalp(c):
        vs = [v.co.copy() for v in f.verts]
        for i in range(1, len(vs) - 1): tris.append((vs[0], vs[i], vs[i + 1], f.normal.copy())); areas.append(((vs[i] - vs[0]).cross(vs[i + 1] - vs[0])).length / 2)
areas = np.array(areas); P("scalp tris", len(tris), "area cm2", round(areas.sum() * 1e4, 1))
def sample(n):
    ti = rng.choice(len(tris), n, p=areas / areas.sum()); u = rng.random((n, 2)); m = u.sum(1) > 1; u[m] = 1 - u[m]
    out = []; nrm = []
    for k, i in enumerate(ti):
        a, b, c, nn = tris[i]; out.append(a + (b - a) * u[k, 0] + (c - a) * u[k, 1]); nrm.append(nn)
    return out, nrm
UP = Vector((0, 0, 1))
def rvec(): v = Vector(rng.normal(size=3)); return v.normalized()
def grow(root, n, length, lift, spray, curl, droop, seed_dir=None):
    """one strand/guide polyline: starts along the skin normal, bends toward its own wild direction, curls, droops a little"""
    f = -(root.y - C.y); outward = Vector((root.x - C.x, root.y - C.y, 0)); outward = outward.normalized() if outward.length > 1e-6 else Vector((0, -1, 0))
    d_end = seed_dir if seed_dir is not None else (n * 0.6 + UP * lift + outward * 0.25 + rvec() * spray + (Vector((0, 0.35, 0.25)) if f > 0.03 else Vector())).normalized()
    a1, a2 = rvec(), rvec(); ph = rng.random() * 6.28; fr = 1.0 + rng.random() * 1.8
    pts = [root.copy()]; p = root.copy(); seg = length / (W["pts"] - 1)
    for i in range(1, int(W["pts"])):
        t = i / (W["pts"] - 1)
        d = (n * (1 - min(1, t * 2.2)) + d_end * min(1, t * 2.2)).normalized()
        d = (d - UP * droop * t * t).normalized()
        p = p + d * seg
        w = curl * t * (math.sin(ph + t * fr * 6.28) * a1 + math.cos(ph * 1.3 + t * fr * 5.0) * a2)
        pts.append(p + w)
    return pts, d_end
def push_out(pts, root_n):
    out = [pts[0]]
    for q in pts[1:]:
        loc, nn, _, dist = bvh.find_nearest(q)
        if loc is not None and (q - loc).dot(nn) < 0.003: q = loc + nn * 0.003
        out.append(q)
    return out
def len_at(root):
    f = -(root.y - C.y); h = top - root.z
    k_top = max(0.0, 1 - h / 0.07); k_back = min(1.0, max(0.0, (h - 0.08) / 0.07)) if f < 0 else 0.0
    return W["length"] * (1 + (W["len_top"] - 1) * k_top) * (1 - (1 - W["len_back"]) * k_back) * (0.7 if f > 0.05 and h > W["hairline"] - 0.015 else 1.0)
# guides (clump centres)
G, GN = sample(int(W["guides"])); guides = []
for r, nn in zip(G, GN):
    pts, d = grow(r, nn, len_at(r) * (0.8 + 0.45 * rng.random()), W["lift"], W["spray"], W["curl"] * 1.5, W["droop"])
    guides.append((r, push_out(pts, nn)))
from mathutils import kdtree
kd = kdtree.KDTree(len(guides))
for i, (r, _) in enumerate(guides): kd.insert(r, i)
kd.balance()
R, RN = sample(int(W["strands"])); strands = []; scale = []
def edge_dist(p):
    """how far inside the hairline a root is (m, along the scalp, rough): distance in h below the allowed limit"""
    f = -(p[1] - C.y); s = abs(p[0] - C.x); h = top - p[2]
    return hmax(f, s) - h
for r, nn in zip(R, RN):
    ed = edge_dist(r)
    es = W.get("edge_soft", 0.012); fr_ = -(r.y - C.y); side_ = abs(r.x - C.x)
    if ed < es and rng.random() > 0.08 + 0.92 * (max(0.0, ed) / es) ** 1.5: continue   # sparse, then fuller, toward the hairline
    if ed < W.get("edge_fine", 0.02) and (fr_ > 0.02 or side_ > 0.05):
        # fine, thin front / temple hairs: short, lying forward-and-up over the edge (they hide the line instead of walling it)
        fwd_ = Vector((0, -1, 0)); outw = Vector((r.x - C.x, 0, 0)).normalized() if side_ > 1e-4 else Vector()
        dd = (nn * 0.5 + fwd_ * 0.35 + UP * 0.45 + outw * 0.2 + rvec() * 0.45).normalized()
        pts, _ = grow(r, nn, W["length"] * (0.3 + 0.55 * rng.random()), 0, 0, W["curl"] * 0.8, W["droop"] * 0.8, seed_dir=dd)
        strands.append(push_out(pts, nn)); scale.append(W.get("fine_scale", 0.55)); continue
    if ed < W.get("edge_fine", 0.02) * 2.2 and fr_ > 0.0 and rng.random() < 0.5:
        # the next band in: medium strands that tip forward so the mass overhangs the forehead a little
        fwd_ = Vector((0, -1, 0)); dd = (nn * 0.4 + fwd_ * 0.45 + UP * 0.55 + rvec() * W["spray"]).normalized()
        pts, _ = grow(r, nn, len_at(r) * (0.6 + 0.4 * rng.random()), 0, 0, W["curl"], W["droop"], seed_dir=dd)
        strands.append(push_out(pts, nn)); scale.append(0.8); continue
    if rng.random() < W["fly"]:
        pts, _ = grow(r, nn, len_at(r) * (1.0 + 0.5 * rng.random()), W["lift"], W["spray"] * 1.8, W["curl"] * 2, W["droop"] * 0.5)
    else:
        gr, gp = guides[kd.find(r)[1]]
        own, _ = grow(r, nn, len_at(r) * (0.75 + 0.4 * rng.random()), W["lift"], W["spray"] * 0.6, W["curl"], W["droop"])
        cl = W["clump"] * (0.6 + 0.8 * rng.random()); pts = []
        for i, (q, g) in enumerate(zip(own, gp)):
            t = i / (len(own) - 1); pts.append(q.lerp(g + (r - gr) * (1 - t), cl * t ** 1.3))
    # frizz: small smooth wander growing toward the tip + per-point jitter
    a1 = rvec(); a2 = rvec(); ph = rng.random() * 6.28
    pts = [q + (a1 * math.sin(ph + i * 0.9) + a2 * math.cos(ph + i * 1.7)) * W["frizz"] * (i / len(pts)) ** 1.2
             + Vector(rng.normal(size=3)) * W["frizz"] * 0.12 * (i / len(pts)) for i, q in enumerate(pts)]
    strands.append(push_out(pts, nn)); scale.append(1.0)
P("strands", len(strands), "guides", len(guides))
NP = int(W["pts"]); pos = np.array([[q[:] for q in s] for s in strands], np.float32).reshape(-1, 3)
cv = bpy.data.hair_curves.new("HairWild"); cv.add_curves([NP] * len(strands))
cv.attributes["position"].data.foreach_set("vector", pos.ravel())
rad = cv.attributes.get("radius") or cv.attributes.new("radius", "FLOAT", "POINT")
taper = (np.tile(np.linspace(1.0, 0.35, NP), len(strands)) * np.repeat(np.array(scale, np.float32), NP)).astype(np.float32) * W["radius"]; rad.data.foreach_set("value", taper)
hair = bpy.data.objects.new("HairWild", cv); bpy.context.scene.collection.objects.link(hair)
# export copy in the axes Unreal's groom import reads straight (identity conversion): file = (x, -y, z) Unreal-style, and
# Blender writes (x, z, -y) of the object coords -> author the copy as (x, -z, -y)
cv2 = bpy.data.hair_curves.new("HairWildUE"); cv2.add_curves([NP] * len(strands))
pe = pos.copy(); pe[:, 1] = -pos[:, 2]; pe[:, 2] = -pos[:, 1]
cv2.attributes["position"].data.foreach_set("vector", pe.ravel())
ct = cv2.attributes.get("curve_type") or cv2.attributes.new("curve_type", "INT8", "CURVE")
ct.data.foreach_set("value", np.ones(len(strands), np.int8))     # POLY: Unreal's groom reader rejects the cubic knots
r2 = cv2.attributes.get("radius") or cv2.attributes.new("radius", "FLOAT", "POINT"); r2.data.foreach_set("value", taper * 100.0)   # Alembic global_scale does not scale widths
hx = bpy.data.objects.new("HairWild", cv2); bpy.context.scene.collection.objects.link(hx); hair.name = "HairWildPreview"
bpy.ops.object.select_all(action="DESELECT"); hx.select_set(True); bpy.context.view_layer.objects.active = hx
bpy.ops.wm.alembic_export(filepath=AS + "/hair_wild.abc", selected=True, start=1, end=1, global_scale=100.0, export_hair=False, export_particles=False, uvs=False, normals=False)
json.dump({"top": float(top), "centre": list(C[:]), "head_bone": list(hb[:]), "strands": len(strands), "bbox_min": pos.min(0).tolist(), "bbox_max": pos.max(0).tolist(),
           "ue_bbox_cm": [[float(pos[:, 0].min() * 100), float(-pos[:, 1].max() * 100), float(pos[:, 2].min() * 100)], [float(pos[:, 0].max() * 100), float(-pos[:, 1].min() * 100), float(pos[:, 2].max() * 100)]]},
          open(AS + "/hair_wild.json", "w"), indent=1)
bpy.data.objects.remove(hx, do_unlink=True)
P("exported", AS + "/hair_wild.abc", os.path.getsize(AS + "/hair_wild.abc") // 1024, "KB", "bbox", pos.min(0).round(3), pos.max(0).round(3))

# ---- preview (Cycles): the head skin + the strands, front / 3/4 / side
sc = bpy.context.scene; sc.render.engine = "CYCLES"; sc.cycles.samples = 24; sc.cycles.device = "GPU"
try:
    pr = bpy.context.preferences.addons["cycles"].preferences; pr.compute_device_type = "OPTIX"; pr.get_devices()
    for d in pr.devices: d.use = True
except Exception as e: P("gpu", e)
sc.render.resolution_x = 520; sc.render.resolution_y = 620
mh = bpy.data.materials.new("Hair"); mh.use_nodes = True; nt = mh.node_tree; [nt.nodes.remove(n) for n in list(nt.nodes) if n.type != "OUTPUT_MATERIAL"]
hb_ = nt.nodes.new("ShaderNodeBsdfHairPrincipled"); hb_.parametrization = "MELANIN"
hb_.inputs["Melanin"].default_value = W["melanin"]; hb_.inputs["Melanin Redness"].default_value = W["redness"]; hb_.inputs["Roughness"].default_value = 0.35
nt.links.new(hb_.outputs[0], nt.nodes["Material Output"].inputs["Surface"]); cv.materials.append(mh)
ms = bpy.data.materials.new("Skin"); ms.use_nodes = True; ms.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.75, 0.52, 0.42, 1); head.materials.append(ms)
w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[1].default_value = 0.25
for nm, loc, e in (("K", (-1.5, -2.0, 2.6), 160), ("F", (1.6, -1.5, 1.9), 60), ("R", (0.5, 1.8, 2.4), 120)):
    l = bpy.data.objects.new(nm, bpy.data.lights.new(nm, "AREA")); l.data.energy = e; l.data.size = 1.2; l.location = loc
    l.rotation_euler = (Vector((C.x, C.y, C.z)) - Vector(loc)).to_track_quat("-Z", "Y").to_euler(); sc.collection.objects.link(l)
cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam")); sc.collection.objects.link(cam); sc.camera = cam; cam.data.lens = 85
frames = []
for name, ang in (("front", 0), ("q34", -40), ("side", -90), ("back", 180)):
    a = math.radians(ang); dist = 1.05; loc = Vector((C.x + math.sin(a) * dist, C.y - math.cos(a) * dist, C.z + 0.01))
    cam.location = loc; cam.rotation_euler = (Vector((C.x, C.y, C.z - 0.005)) - loc).to_track_quat("-Z", "Y").to_euler()
    sc.render.filepath = AS + "/hair_prev_%s.png" % name; bpy.ops.render.render(write_still=True); frames.append(sc.render.filepath)
try:
    from PIL import Image
    ims = [Image.open(f) for f in frames]; out = Image.new("RGB", (sum(i.width for i in ims), ims[0].height))
    x = 0
    for i in ims: out.paste(i.convert("RGB"), (x, 0)); x += i.width
    out.save(AS + "/hair_preview.png"); P("preview", AS + "/hair_preview.png")
except Exception as e: P("preview join", e)
