# Inventor v2: two still poses on the MetaHuman body skeleton, exported as one-pose FBX animations for Unreal, plus a small
# drone frame prop for the action pose.   blender -b --python make_poses.py -- <ID>
#   relaxed = arms down, weight on the right leg (pelvis over it, left hip dropped, left knee soft, left foot out), fingers soft
#   action  = holding a small quad frame up at chest height with both hands, looking down at it
# Reads assets/<id>/garments.blend (fit_garments.py: MetaHuman armature "root", body, skinned garments) so the preview shows the
# clothes following the pose. Writes assets/<id>/pose_<name>.fbx, drone_frame.fbx (same frame as the body; action pose only),
# pose_<name>_front|side.png previews. Logs "POSE".
import bpy, bmesh, os, sys, math, json
from mathutils import Vector, Matrix, Quaternion

ID = (sys.argv[sys.argv.index("--") + 1:] or ["B"])[0] if "--" in sys.argv else "B"
HERE = os.environ.get("INV_HERE", "C:/Users/lilli/AI-Shared/projects/heartbeat-tv/field-trip-series/characters/inventor")   # v4: INV_HERE=characters/woman for Lead_W
AS = "%s/assets/%s" % (HERE, ID); O = json.load(open(HERE + "/scripts/options.json"))[ID]
def P(*m): print("POSE", ID, "|", *m, flush=True)
FWD = Vector((0, -1, 0)); UP = Vector((0, 0, 1)); LEFT = Vector((1, 0, 0))     # the character faces -Y, his left is +X

def load():
    bpy.ops.wm.open_mainfile(filepath=AS + "/garments.blend")
    arm = bpy.data.objects["root"]
    for o in bpy.data.objects:
        if o.type == "MESH" and o.name not in ("MH_Body", "Inventor_%s_Garments" % ID): o.hide_render = True; o.hide_set(True)
    return arm
arm = load(); A = arm.matrix_world
def upd(): bpy.context.view_layer.update()
def W(n): return A @ arm.pose.bones[n].head
def rot_about(n, q, pivot=None):
    """rotate pose bone n (and so its children) by world quaternion q about its head (or pivot)"""
    pb = arm.pose.bones[n]; h = pivot if pivot is not None else W(n)
    R = Matrix.Translation(h) @ q.to_matrix().to_4x4() @ Matrix.Translation(-h)
    pb.matrix = A.inverted() @ R @ A @ pb.matrix; upd()
def move(n, dv):
    pb = arm.pose.bones[n]; pb.matrix = A.inverted() @ Matrix.Translation(dv) @ A @ pb.matrix; upd()
def aim(n, child, target_dir):
    cur = (W(child) - W(n)).normalized(); rot_about(n, cur.rotation_difference(target_dir.normalized()))
def qa(axis, deg): return Quaternion(axis.normalized(), math.radians(deg))
def wrot(n): return (A @ arm.pose.bones[n].matrix).to_quaternion()
def two_bone(upper, lower, end, target, pole):
    """place the end joint at target: knee/elbow in the plane toward pole"""
    H = W(upper); L1 = (W(lower) - H).length; L2 = (W(end) - W(lower)).length
    d = target - H; D = min(d.length, (L1 + L2) * 0.999); dn = d.normalized()
    a = (L1 * L1 + D * D - L2 * L2) / (2 * D); h = math.sqrt(max(0.0, L1 * L1 - a * a))
    pv = (pole - H); pv = (pv - dn * pv.dot(dn)).normalized()
    K = H + dn * a + pv * h
    aim(upper, lower, K - H); aim(lower, end, target - W(lower))
def set_world_rot(n, qw):
    """turn bone n so its world rotation becomes qw (about its head)"""
    rot_about(n, qw @ wrot(n).inverted())
SIDES = (("l", 1.0), ("r", -1.0))
FING = ("index", "middle", "ring", "pinky")
def palm_normal(s):
    fd = (W("middle_01_" + s) - W("hand_" + s)).normalized(); sd = (W("index_01_" + s) - W("pinky_01_" + s)).normalized()
    return fd, sd
# palm-normal sign from the rest A-pose (palms face down there)
PSIGN = {}
for s, sg in SIDES:
    fd, sd = palm_normal(s); n = fd.cross(sd); PSIGN[s] = 1.0 if n.dot(-UP) > 0 else -1.0
def pn(s): fd, sd = palm_normal(s); return (fd.cross(sd) * PSIGN[s]).normalized()
def curl(s, a1, a2, a3, thumb=10.0):
    for f in FING:
        for k, ang in ((1, a1), (2, a2), (3, a3)):
            b = "%s_0%d_%s" % (f, k, s); c = "%s_0%d_%s" % (f, k + 1, s) if k < 3 else None
            fd = ((W(c) - W(b)) if c else (W(b) - W("%s_0%d_%s" % (f, k - 1, s)))).normalized()
            ax = fd.cross(pn(s)); rot_about(b, qa(ax, ang * (1.0 if f != "pinky" else 1.15)))
    fd = (W("thumb_02_" + s) - W("thumb_01_" + s)).normalized(); ax = fd.cross(pn(s))
    for k in (1, 2, 3): rot_about("thumb_0%d_%s" % (k, s), qa(ax, thumb * (0.6 if k == 1 else 1.0)))
REST = {n: (W(n), wrot(n)) for n in ("foot_l", "foot_r", "hand_l", "hand_r", "neck_02")}
def plant_foot(s, target, yaw_deg=0.0):
    pole = W("calf_" + s) + FWD * 0.5
    two_bone("thigh_" + s, "calf_" + s, "foot_" + s, target, pole)
    set_world_rot("foot_" + s, qa(UP, yaw_deg) @ REST["foot_" + s][1])

def pose_relaxed():
    sh = float(O.get("weight_shift", 0.028))
    move("pelvis", Vector((-sh, 0.0, -0.012)))                     # hips over the right (standing) leg
    rot_about("pelvis", qa(Vector((0, 1, 0)), 3.0))                # left hip drops
    rot_about("spine_02", qa(Vector((0, 1, 0)), -1.8)); rot_about("spine_04", qa(Vector((0, 1, 0)), -2.6))   # shoulders tilt back the other way
    rot_about("spine_03", qa(UP, -3.0))
    plant_foot("r", REST["foot_r"][0] + Vector((0.018, 0.0, 0.0)), -4.0)
    plant_foot("l", REST["foot_l"][0] + Vector((0.035, -0.07, 0.0)), 13.0)
    for s, sg in SIDES:
        aim("upperarm_" + s, "lowerarm_" + s, Vector((float(O.get("arm_out", 0.16)) * sg, 0.03, -1.0)))   # v4b: wider on a round body (hand was in the hip)
        aim("lowerarm_" + s, "hand_" + s, Vector((float(O.get("forearm_out", 0.07)) * sg, -0.22, -1.0)))
        # palms toward the thighs, a soft wrist
        fd, sd = palm_normal(s); want = Vector((-sg, 0.15, 0)).normalized(); cur = pn(s)
        cur_p = (cur - fd * cur.dot(fd)).normalized(); want_p = (want - fd * want.dot(fd)).normalized()
        ang = math.degrees(cur_p.angle(want_p)); sgn = 1 if fd.dot(cur_p.cross(want_p)) > 0 else -1
        rot_about("lowerarm_" + s, qa(fd, sgn * ang * 0.5)); rot_about("hand_" + s, qa((W("middle_01_" + s) - W("hand_" + s)).normalized(), sgn * ang * 0.5))
        rot_about("hand_" + s, qa(Vector((0, 1, 0)).cross(Vector((sg, 0, 0))) * 1.0 + Vector((0, 0, 0.001)), 0.0))
        curl(s, 18, 26, 18, 8)
    rot_about("neck_01", qa(Vector((0, 1, 0)), 2.0)); rot_about("neck_02", qa(Vector((0, 1, 0)), 3.0)); rot_about("neck_02", qa(UP, -4.0))

def pose_action():
    move("pelvis", Vector((0, 0.025, -0.02)))
    for b, ang in (("spine_02", 3.0), ("spine_03", 4.0), ("spine_04", 4.0), ("spine_05", 3.0)): rot_about(b, qa(LEFT, ang))   # lean in (+ about +X tips the top toward -Y = forward)
    plant_foot("r", REST["foot_r"][0] + Vector((-0.01, 0.03, 0.0)), -6.0)
    plant_foot("l", REST["foot_l"][0] + Vector((0.01, -0.05, 0.0)), 8.0)
    rot_about("neck_01", qa(LEFT, 9.0)); rot_about("neck_02", qa(LEFT, 16.0))
    # the drone: in front of the chest, its arms reaching to the hands, tipped toward his face
    c = Vector((0.0, float(O.get("drone_y", -0.40)), float(O.get("drone_z", 1.16))))
    grip = {}
    for s, sg in SIDES:
        g = c + Vector((0.115 * sg, 0.03, 0.0)); grip[s] = g
        hd = Vector((-0.35 * sg, -0.92, -0.10)).normalized()          # hand pointing forward + in
        wrist = g - hd * 0.075 - Vector((0, 0, 0.012))
        two_bone("upperarm_" + s, "lowerarm_" + s, "hand_" + s, wrist, W("lowerarm_" + s) + Vector((0.35 * sg, 0.35, -0.45)))
        aim("hand_" + s, "middle_01_" + s, hd)
        # palm faces the other hand (and a little up)
        fd = (W("middle_01_" + s) - W("hand_" + s)).normalized(); want = Vector((-sg, 0, 0.35)).normalized(); cur = pn(s)
        cur_p = (cur - fd * cur.dot(fd)).normalized(); want_p = (want - fd * want.dot(fd)).normalized()
        ang = math.degrees(cur_p.angle(want_p)); sgn = 1 if fd.dot(cur_p.cross(want_p)) > 0 else -1
        rot_about("hand_" + s, qa(fd, sgn * ang))
        curl(s, 38, 52, 32, 22)
    return c

def drone(c):
    """a small 5-inch-class quad frame: X carbon arms, top + bottom plates, 4 motors, 2-blade props; ~0.22 m motor to motor"""
    bm = bmesh.new()
    def box(cx, cy, cz, sx, sy, sz, rz=0.0):
        r = bmesh.ops.create_cube(bm, size=1.0); vs = r["verts"]
        bmesh.ops.scale(bm, vec=(sx, sy, sz), verts=vs); bmesh.ops.rotate(bm, cent=(0, 0, 0), matrix=Matrix.Rotation(rz, 3, "Z"), verts=vs)
        bmesh.ops.translate(bm, vec=(cx, cy, cz), verts=vs)
    def cyl(cx, cy, cz, r_, h, n=20):
        res = bmesh.ops.create_cone(bm, cap_ends=True, segments=n, radius1=r_, radius2=r_, depth=h); bmesh.ops.translate(bm, vec=(cx, cy, cz), verts=res["verts"])
    R = 0.11
    for k in range(4):
        a = math.radians(45 + 90 * k); box(math.cos(a) * R / 2, math.sin(a) * R / 2, 0, R, 0.016, 0.005, a)
    box(0, 0, 0.004, 0.075, 0.045, 0.0025); box(0, 0, 0.026, 0.07, 0.04, 0.002)
    for k in range(4):
        a = math.radians(45 + 90 * k); x, y = math.cos(a) * R, math.sin(a) * R
        cyl(x, y, 0.012, 0.0115, 0.016); cyl(x, y, 0.024, 0.002, 0.012, 8)
        box(x, y, 0.029, 0.125, 0.011, 0.0015, a + 0.7)
    for k in range(4): a = math.radians(90 * k); box(math.cos(a) * 0.03, math.sin(a) * 0.03, 0.015, 0.004, 0.004, 0.022)   # standoffs
    me = bpy.data.meshes.new("DroneFrame"); bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new("DroneFrame", me); bpy.context.scene.collection.objects.link(ob)
    mat = bpy.data.materials.new("M_DroneFrame"); mat.use_nodes = True; b = mat.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (0.03, 0.03, 0.035, 1); b.inputs["Roughness"].default_value = 0.45; me.materials.append(mat)
    # tipped toward his face; arms toward the hands (two arms point left/right after the 45 deg layout -> turn 45 so an arm sits in each hand)
    ob.matrix_world = Matrix.Translation(c) @ Matrix.Rotation(math.radians(float(O.get("drone_tilt", 40))), 4, "X") @ Matrix.Rotation(math.radians(0), 4, "Z")
    return ob

def render(name, objs_extra=()):
    sc = bpy.context.scene; sc.render.engine = "BLENDER_WORKBENCH"; sc.render.resolution_x = 560; sc.render.resolution_y = 1000
    sc.display.shading.light = "STUDIO"; sc.display.shading.color_type = "OBJECT"
    bpy.data.objects["MH_Body"].color = (0.85, 0.62, 0.52, 1); bpy.data.objects["Inventor_%s_Garments" % ID].color = (0.35, 0.45, 0.75, 1)
    cam = bpy.data.objects.get("PoseCam") or bpy.data.objects.new("PoseCam", bpy.data.cameras.new("PoseCam"))
    if cam.name not in sc.collection.objects: sc.collection.objects.link(cam)
    sc.camera = cam; cam.data.lens = 50
    for v, loc in (("front", (0.0, -4.4, 0.95)), ("side", (4.4, -0.2, 0.95)), ("q34", (2.8, -3.4, 1.0)), ("q34r", (-2.8, -3.4, 1.0))):
        cam.location = loc; cam.rotation_euler = (Vector((0, -0.05, 0.92)) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
        sc.render.filepath = AS + "/pose_%s_%s.png" % (name, v); bpy.ops.render.render(write_still=True)

def export(name):
    act = bpy.data.actions.new("Pose_" + name); arm.animation_data_create(); arm.animation_data.action = act
    for f in (0, 1):
        for pb in arm.pose.bones:
            pb.keyframe_insert("location", frame=f); pb.keyframe_insert("rotation_quaternion", frame=f); pb.keyframe_insert("scale", frame=f)
    bpy.context.scene.frame_start = 0; bpy.context.scene.frame_end = 1
    bpy.ops.object.select_all(action="DESELECT"); arm.hide_set(False); arm.select_set(True); bpy.context.view_layer.objects.active = arm
    bpy.ops.export_scene.fbx(filepath=AS + "/pose_%s.fbx" % name, use_selection=True, object_types={"ARMATURE"}, add_leaf_bones=False,
                             bake_anim=True, bake_anim_use_all_actions=False, bake_anim_use_nla_strips=False, bake_anim_force_startend_keying=True,
                             bake_anim_simplify_factor=0.0, apply_scale_options="FBX_SCALE_ALL", use_armature_deform_only=False)
    P("exported pose", name)

for pb in arm.pose.bones: pb.rotation_mode = "QUATERNION"
for name in (os.environ.get("POSES", "relaxed,action").split(",")):
    arm = load(); A = arm.matrix_world
    for pb in arm.pose.bones: pb.rotation_mode = "QUATERNION"
    REST = {n: (W(n), wrot(n)) for n in ("foot_l", "foot_r", "hand_l", "hand_r", "neck_02")}
    if name == "relaxed": pose_relaxed()
    else:
        c = pose_action(); d = drone(c)
        d.data.transform(d.matrix_world); d.matrix_world = Matrix.Identity(4)    # bake the placement into the vertices (body frame)
        bpy.ops.object.select_all(action="DESELECT"); d.select_set(True); bpy.context.view_layer.objects.active = d
        bpy.ops.export_scene.fbx(filepath=AS + "/drone_frame.fbx", use_selection=True, object_types={"MESH"}, mesh_smooth_type="FACE")
        d.color = (0.1, 0.1, 0.1, 1); P("drone at", tuple(round(x, 3) for x in c))
    for s, sg in SIDES: P(name, "hand", s, tuple(round(x, 3) for x in W("hand_" + s)), "foot", tuple(round(x, 3) for x in W("foot_" + s)))
    # head pose delta (world, rest -> posed) for the separate hair groom, in Unreal component space (cm, Y flipped)
    Mr = A @ arm.data.bones["neck_02"].matrix_local; Mp = A @ arm.pose.bones["neck_02"].matrix
    D = Mp @ Mr.inverted(); t = D.to_translation(); q = D.to_quaternion()
    json.dump({"head_delta_blender": {"t": list(t), "q": [q.w, q.x, q.y, q.z]},
               "head_delta_ue": {"t": [t.x * 100, -t.y * 100, t.z * 100], "q": [-q.x, q.y, -q.z, q.w]}}, open(AS + "/pose_%s.json" % name, "w"), indent=1)
    render(name); export(name)
