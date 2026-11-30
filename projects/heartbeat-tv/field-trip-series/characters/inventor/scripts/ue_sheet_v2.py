# Inventor v2 sheets: the MetaHuman wearing the SKINNED garments (they follow the skeleton now), posed by Sequencer with the
# Blender pose animations, the wild strand groom attached to the head (B), a drone frame prop for the action pose.
# Env INV_ID = A|B|C, INV_JOBS (default options.json views_v2, e.g. "relaxed:front,relaxed:q34,relaxed:side,relaxed:face,action:q34"),
# INV_IMPORT=1 (re-import assets/<id>/garments.fbx, pose_*.fbx, hair_wild.abc, drone_frame.fbx). Frames ->
# assets/<id>/renders_v2/<pose>_<view>_0000.png.  Logs "INVV2".
import os, json, math, unreal
HERE = os.environ.get("INV_HERE", "C:/Users/lilli/AI-Shared/projects/heartbeat-tv/field-trip-series/characters/inventor")   # v4: INV_HERE=characters/woman for Lead_W
ID = os.environ.get("INV_ID", "B")
L = lambda m: unreal.log_warning("INVV2 %s | %s" % (ID, m))
eal = unreal.EditorAssetLibrary; tools = unreal.AssetToolsHelpers.get_asset_tools(); mel = unreal.MaterialEditingLibrary
les = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem); eas = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
O = json.load(open(HERE + "/scripts/options.json"))[ID]; HP = O["hair_params"]; NAME = O.get("mh_name", "Inventor_" + ID)
JOBS = [j.split(":") for j in os.environ.get("INV_JOBS", O.get("views_v2", "relaxed:front")).split(",")]
SRC = "%s/assets/%s/" % (HERE, ID); OUT = SRC + "renders_v2"; os.makedirs(OUT, exist_ok=True)
DST = "/Game/Inventor/%s/V2" % ID
FIT = json.load(open(SRC + "fit.json")) if os.path.exists(SRC + "fit.json") else {"lift_cm": 0.0}
LIFT = float(FIT.get("lift_cm", 0.0))
body_skm = unreal.load_asset("/Game/MetaHumansSM6/%s/Body/SKM_%s_BodyMesh" % (NAME, NAME)); SKEL = body_skm.skeleton
L("body skeleton %s, lift %.2f cm" % (SKEL.get_name(), LIFT))

def task(fbx, dst, name=None):
    t = unreal.AssetImportTask(); t.filename = fbx; t.destination_path = dst; t.automated = True; t.replace_existing = True; t.save = True
    if name: t.destination_name = name
    return t
def run(t, what):
    tools.import_asset_tasks([t]); L("import %s -> %s" % (what, list(t.imported_object_paths))); return [unreal.load_asset(p) for p in t.imported_object_paths]
def two_sided(m):
    try:
        if isinstance(m, unreal.Material): m.set_editor_property("two_sided", True); mel.recompile_material(m); eal.save_loaded_asset(m)
    except Exception as e: L("two-sided %r" % e)

garm = groom = drone = props = None; anims = {}
if os.environ.get("INV_IMPORT", "1") == "1":
    # skinned garments on the MetaHuman body skeleton
    t = task(SRC + "garments.fbx", DST + "/Garments", "SKM_%s_Garments" % ID)
    op = unreal.FbxImportUI(); op.import_mesh = True; op.import_as_skeletal = True; op.import_materials = True; op.import_textures = True
    op.import_animations = False; op.mesh_type_to_import = unreal.FBXImportType.FBXIT_SKELETAL_MESH; op.skeleton = SKEL
    op.skeletal_mesh_import_data.set_editor_property("import_morph_targets", False)
    try: op.skeletal_mesh_import_data.set_editor_property("use_t0_as_ref_pose", False)
    except Exception: pass
    t.options = op
    for a in run(t, "garments"):
        if isinstance(a, unreal.SkeletalMesh): garm = a
        elif isinstance(a, unreal.Material): two_sided(a)
    # v4: an FBX reimport keeps the old texture assets (a jeans colour change never reached the render) -> reimport the pngs
    for fn in sorted(os.listdir(SRC + "tex")) if os.path.isdir(SRC + "tex") else []:
        if not fn.endswith(".png"): continue
        nm = fn[:-4]
        if not eal.does_asset_exist("%s/Garments/%s" % (DST, nm)): continue
        tt = task(SRC + "tex/" + fn, DST + "/Garments", nm)
        for a in run(tt, "texture " + nm):
            if isinstance(a, unreal.Texture2D) and "normal" in nm:
                a.set_editor_property("compression_settings", unreal.TextureCompressionSettings.TC_NORMALMAP); a.set_editor_property("srgb", False); eal.save_loaded_asset(a)
    # pose animations
    for pose in sorted(set(j[0] for j in JOBS) - {"rest"}):
        t = task(SRC + "pose_%s.fbx" % pose, DST + "/Anim", "AS_%s_%s" % (ID, pose))
        op = unreal.FbxImportUI(); op.import_mesh = False; op.import_animations = True; op.import_materials = False; op.import_textures = False
        op.mesh_type_to_import = unreal.FBXImportType.FBXIT_ANIMATION; op.skeleton = SKEL; op.automated_import_should_detect_type = False
        try: op.anim_sequence_import_data.set_editor_property("animation_length", unreal.FBXAnimationLengthImportType.FBXALIT_EXPORTED_TIME)
        except Exception as e: L("anim len %r" % e)
        t.options = op
        for a in run(t, "pose " + pose):
            if isinstance(a, unreal.AnimSequence):
                anims[pose] = a
                # the pose was made on THIS body: tell the retargeting so (else MetaHuman's scaled translation retargeting grows him ~15%)
                for k in ("retarget_source_asset", "retarget_source"):
                    try: a.set_editor_property(k, body_skm if k == "retarget_source_asset" else unreal.Name("")); L("anim %s set" % k)
                    except Exception as e: L("anim %s %r" % (k, e))
                eal.save_loaded_asset(a)
    if O.get("groom") == "wild" and os.path.exists(SRC + "hair_wild.abc"):
        t = task(SRC + "hair_wild.abc", DST + "/Hair", "GR_%s_HairWild" % ID)
        # the Alembic geometry importer grabs .abc first; ask for the groom (hair strands) factory
        try: t.factory = unreal.HairStrandsFactory()
        except Exception as e: L("groom factory %r" % e)
        try:
            go = unreal.GroomImportOptions(); cs = go.get_editor_property("conversion_settings"); L("groom conversion rot=%s scale=%s" % (cs.get_editor_property("rotation"), cs.get_editor_property("scale"))); t.options = go
        except Exception as e: L("groom options %r" % e)
        for a in run(t, "groom"):
            if isinstance(a, unreal.GroomAsset): groom = a
    if os.path.exists(SRC + "head_props.fbx"):     # v4 Lead_W: glasses / earrings (woman/scripts/make_extras.py), placed like the groom
        t = task(SRC + "head_props.fbx", DST + "/Prop", "SM_HeadProps")
        op = unreal.FbxImportUI(); op.import_mesh = True; op.import_as_skeletal = False; op.mesh_type_to_import = unreal.FBXImportType.FBXIT_STATIC_MESH
        op.import_materials = True; op.static_mesh_import_data.set_editor_property("combine_meshes", True); t.options = op
        for a in run(t, "head props"):
            if isinstance(a, unreal.StaticMesh): props = a
    if os.path.exists(SRC + "drone_frame.fbx") and any(j[0] == "action" for j in JOBS):
        t = task(SRC + "drone_frame.fbx", DST + "/Prop", "SM_DroneFrame")
        op = unreal.FbxImportUI(); op.import_mesh = True; op.import_as_skeletal = False; op.mesh_type_to_import = unreal.FBXImportType.FBXIT_STATIC_MESH
        op.import_materials = True; op.static_mesh_import_data.set_editor_property("combine_meshes", True); t.options = op
        for a in run(t, "drone"):
            if isinstance(a, unreal.StaticMesh): drone = a
else:
    garm = unreal.load_asset("%s/Garments/SKM_%s_Garments" % (DST, ID)); groom = unreal.load_asset("%s/Hair/GR_%s_HairWild" % (DST, ID))
    drone = unreal.load_asset(DST + "/Prop/SM_DroneFrame"); props = unreal.load_asset(DST + "/Prop/SM_HeadProps") if os.path.exists(SRC + "head_props.fbx") else None
    for pose in set(j[0] for j in JOBS): anims[pose] = unreal.load_asset("%s/Anim/AS_%s_%s" % (DST, ID, pose))
L("assets garm=%s groom=%s drone=%s anims=%s" % (garm, groom, drone, {k: (v.get_name() if v else None) for k, v in anims.items()}))
if garm:
    try: garm.set_editor_property("post_process_anim_blueprint", body_skm.get_editor_property("post_process_anim_blueprint")); eal.save_loaded_asset(garm)
    except Exception as e: L("garm pp abp %r" % e)
    try: L("garm bounds %s" % garm.get_bounds())
    except Exception: pass
    for sm in garm.get_editor_property("materials"):
        mi = sm.get_editor_property("material_interface"); L("garm material %s" % (mi.get_name() if mi else None)); two_sided(mi)

# ---- scenes
def flat_material(name, rgb, rough=0.9):
    path = "/Game/Inventor/Mats/" + name
    if eal.does_asset_exist(path): return unreal.load_asset(path)
    m = tools.create_asset(name, "/Game/Inventor/Mats", unreal.Material, unreal.MaterialFactoryNew())
    c = mel.create_material_expression(m, unreal.MaterialExpressionConstant3Vector, -500, -200); c.set_editor_property("constant", unreal.LinearColor(rgb[0], rgb[1], rgb[2], 1))
    mel.connect_material_property(c, "", unreal.MaterialProperty.MP_BASE_COLOR); mel.recompile_material(m); eal.save_loaded_asset(m); return m
BG = flat_material("M_InvBackdrop2", (0.55, 0.52, 0.48), 0.95)
bp = unreal.load_asset("/Game/MetaHumansSM6/%s/BP_%s" % (NAME, NAME))
YAW = {"front": 0.0, "q34": float(os.environ.get("INV_Q34", "-40")), "side": -90.0, "face": float(os.environ.get("INV_FACEYAW", "-15"))}
KR = unreal.AttachmentRule.KEEP_WORLD
def spawn(cls, loc, rot, label):
    a = eas.spawn_actor_from_class(cls, unreal.Vector(*loc), unreal.Rotator(*rot)); a.set_actor_label(label); return a
def rect(label, loc, target, w, h, cd, temp):
    d = unreal.Vector(target[0] - loc[0], target[1] - loc[1], target[2] - loc[2]); rot = unreal.MathLibrary.make_rot_from_x(d)
    a = spawn(unreal.RectLight, loc, (0, 0, 0), label); a.set_actor_rotation(rot, False); c = a.get_component_by_class(unreal.RectLightComponent)
    c.set_editor_property("intensity_units", unreal.LightUnits.CANDELAS); c.set_editor_property("intensity", float(cd))
    c.set_editor_property("source_width", float(w)); c.set_editor_property("source_height", float(h)); c.set_editor_property("attenuation_radius", 3000.0)
    c.set_editor_property("temperature", float(temp)); c.set_editor_property("use_temperature", True); return a
def hair_mi(comp_name, i, src_mat):
    path = "/Game/Inventor/%s/V2/MI_%s_%d" % (ID, comp_name, i)
    if eal.does_asset_exist(path): return unreal.load_asset(path)
    mic = tools.create_asset("MI_%s_%d" % (comp_name, i), "/Game/Inventor/%s/V2" % ID, unreal.MaterialInstanceConstant, unreal.MaterialInstanceConstantFactoryNew())
    mel.set_material_instance_parent(mic, src_mat)
    for pn, val in (("hairMelanin", HP.get("Melanin", 0.5)), ("hairRedness", HP.get("Redness", 0.2)), ("WhiteAmount", HP.get("Whiteness", 0.0))):
        try: mel.set_material_instance_scalar_parameter_value(mic, pn, float(val))
        except Exception as e: L("param %s %r" % (pn, e))
    eal.save_loaded_asset(mic); return mic
jobs = []
for pose, view in JOBS:
    MAP = "/Game/Inventor/Maps/V2_%s_%s_%s" % (ID, pose, view)
    if eal.does_asset_exist(MAP):
        les.load_level(MAP)
        for a in eas.get_all_level_actors():
            try: eas.destroy_actor(a)
            except Exception: pass
    else: les.new_level(MAP)
    yaw = YAW[view]; Z = LIFT
    actor = eas.spawn_actor_from_object(bp, unreal.Vector(0, 0, Z), unreal.Rotator(0, 0, yaw)); actor.set_actor_label("BP_" + NAME)
    actor.set_actor_rotation(unreal.Rotator(0, 0, yaw), False)
    body = face = None
    for c in actor.get_components_by_class(unreal.SkinnedMeshComponent):
        n = c.get_name()
        try: smn = c.get_skinned_asset().get_name()
        except Exception: smn = ""
        if n == "Body" or "BodyMesh" in smn: body = c
        if n == "Face" or "FaceMesh" in smn: face = c
        if any(k in (n + smn).lower() for k in ("outfit", "garment", "cloth")): c.set_visibility(False, True)
        try: c.set_forced_lod(1)
        except Exception: pass
    # stock grooms keep their per-option colour (as v1); B's scalp groom is replaced by the wild strands
    hair_src_mat = None
    for c in actor.get_components_by_class(unreal.GroomComponent):
        n = c.get_name()
        if "lash" in n.lower() or "fuzz" in n.lower(): continue
        for i in range(c.get_num_materials()):
            m = c.get_material(i)
            if m: c.set_material(i, hair_mi(n, i, m))
            if n == "Hair" and m and hair_src_mat is None: hair_src_mat = m
        if n == "Hair" and groom is not None and not O.get("keep_stock_hair"): c.set_visibility(False, True); L("stock hair hidden")
    if groom is not None and face is not None:
        g = eas.spawn_actor_from_class(unreal.GroomActor, unreal.Vector(0, 0, Z), unreal.Rotator(0, 0, yaw)); g.set_actor_label("INV_HairWild")
        gc = g.get_component_by_class(unreal.GroomComponent); gc.set_groom_asset(groom)
        hm = None
        for c in actor.get_components_by_class(unreal.GroomComponent):
            if c.get_name() != "Hair": continue
            try:
                for gm_ in c.get_editor_property("groom_asset").get_editor_property("hair_groups_materials"):
                    mi_ = gm_.get_editor_property("material"); L("stock hair slot %s -> %s" % (gm_.get_editor_property("slot_name"), mi_.get_path_name() if mi_ else None))
                    if mi_ and hm is None: hm = mi_
            except Exception as e: L("stock hair mats %r" % e)
        if hm is not None and os.environ.get("INV_HAIRMAT", "1") == "1":
            mic = hair_mi("HairWildStrands", 0, hm)
            try:
                mats = groom.get_editor_property("hair_groups_materials")
                if mats:
                    for gm_ in mats: gm_.set_editor_property("material", mic)
                    groom.set_editor_property("hair_groups_materials", mats)
                else:
                    gmn = unreal.HairGroupsMaterial(); gmn.set_editor_property("material", mic); gmn.set_editor_property("slot_name", "Strands"); groom.set_editor_property("hair_groups_materials", [gmn])
                rd = groom.get_editor_property("hair_groups_rendering")
                for r_ in rd:
                    L("rendering props %s" % [x for x in dir(r_) if not x.startswith("_")][:40])
                    try:
                        gs = r_.get_editor_property("geometry_settings"); L("geometry %s" % [x for x in dir(gs) if not x.startswith("_")][:40])
                        for k, v in (("hair_width_override", True), ("hair_width", float(O.get("hair_width_cm", 0.009))), ("hair_root_scale", 1.25), ("hair_tip_scale", 0.45)):
                            try: gs.set_editor_property(k, v)
                            except Exception as e: L("gs %s %r" % (k, e))
                        r_.set_editor_property("geometry_settings", gs)
                    except Exception as e: L("geometry %r" % e)
                    for k in ("material_slot_name",):
                        try: r_.set_editor_property(k, mats[0].get_editor_property("slot_name") if mats else "Strands")
                        except Exception: pass
                groom.set_editor_property("hair_groups_rendering", rd)
                try: L("groom info %s" % [str(x) for x in groom.get_editor_property("hair_groups_info")])
                except Exception as e: L("info %r" % e)
                eal.save_loaded_asset(groom); L("wild groom material -> %s" % mic.get_name())   # v4: always saved (a dirty groom stops MRQ at a Save Content dialog)
            except Exception as e: L("groom mat %r" % e)
        if os.environ.get("INV_HAIR_ATTACH", "actor") == "head": g.attach_to_component(face, "head", KR, KR, KR, False)
        else:
            # pose delta of the head (Blender, make_poses.py -> pose_<name>.json): place the groom where the posed head is
            pj = SRC + "pose_%s.json" % pose
            if pose != "rest" and os.path.exists(pj):
                dl = json.load(open(pj))["head_delta_ue"]; dq = unreal.Quat(*dl["q"]); dt = unreal.Vector(*dl["t"])
                at = actor.get_actor_transform(); rel = unreal.Transform(dt, dq.rotator(), unreal.Vector(1, 1, 1))
                g.set_actor_transform(unreal.MathLibrary.compose_transforms(rel, at), False, False); L("hair placed by pose delta %s" % dl)
            g.attach_to_actor(actor, "", KR, KR, KR, False)
        go, ge = g.get_actor_bounds(False); fo, fe = actor.get_actor_bounds(False); L("%s: wild hair bounds o=%s e=%s | actor o=%s e=%s" % (view, go, ge, fo, fe))
    if props is not None:
        pa = eas.spawn_actor_from_object(props, unreal.Vector(0, 0, Z), unreal.Rotator(0, 0, yaw)); pa.set_actor_label("INV_HeadProps")
        pj = SRC + "pose_%s.json" % pose
        if pose != "rest" and os.path.exists(pj):
            dl = json.load(open(pj))["head_delta_ue"]; rel = unreal.Transform(unreal.Vector(*dl["t"]), unreal.Quat(*dl["q"]).rotator(), unreal.Vector(1, 1, 1))
            pa.set_actor_transform(unreal.MathLibrary.compose_transforms(rel, actor.get_actor_transform()), False, False)
        pa.attach_to_actor(actor, "", KR, KR, KR, False); L("head props placed")
    gm = None
    if garm is not None and body is not None:
        gm = eas.spawn_actor_from_class(unreal.SkeletalMeshActor, unreal.Vector(0, 0, Z), unreal.Rotator(0, 0, yaw)); gm.set_actor_label("INV_Garments")
        smc = gm.get_component_by_class(unreal.SkeletalMeshComponent); smc.set_skinned_asset_and_update(garm) if hasattr(smc, "set_skinned_asset_and_update") else smc.set_skeletal_mesh(garm)
        gm.attach_to_component(body, "", KR, KR, KR, False)
    if pose == "action" and drone is not None:
        d = eas.spawn_actor_from_object(drone, unreal.Vector(0, 0, Z), unreal.Rotator(0, 0, yaw)); d.set_actor_label("INV_Drone")
        d.attach_to_actor(actor, "", KR, KR, KR, False)
    # backdrop + lights (as v1)
    floor = eas.spawn_actor_from_object(unreal.load_asset("/Engine/BasicShapes/Plane"), unreal.Vector(0, 0, 0), unreal.Rotator(0, 0, 0)); floor.set_actor_scale3d(unreal.Vector(80, 80, 1)); floor.static_mesh_component.set_material(0, BG)
    wall = eas.spawn_actor_from_object(unreal.load_asset("/Engine/BasicShapes/Plane"), unreal.Vector(0, -350, 0), unreal.Rotator(0, 0, 0))
    wall.set_actor_rotation(unreal.MathLibrary.make_rot_from_zx(unreal.Vector(0, 1, 0), unreal.Vector(1, 0, 0)), False); wall.set_actor_scale3d(unreal.Vector(80, 80, 1)); wall.static_mesh_component.set_material(0, BG)
    rect("INV_Key", (-230, 300, 250), (0, 0, 130), 200, 200, float(os.environ.get("INV_KEY", "1100")), 5200)
    rect("INV_Fill", (260, 280, 150), (0, 0, 120), 240, 240, 330, 6000)
    rect("INV_Rim", (170, -200, 250), (0, 0, 150), 120, 220, 650, 6500)
    rect("INV_Rim2", (-170, -200, 230), (0, 0, 140), 120, 220, 450, 6500)
    rect("INV_Wash", (0, 200, 420), (0, -350, 100), 400, 300, float(os.environ.get("INV_WASH", "500")), 5600)
    sky = spawn(unreal.SkyLight, (0, 0, 400), (0, 0, 0), "INV_Sky"); sc = sky.get_component_by_class(unreal.SkyLightComponent)
    sc.set_editor_property("source_type", unreal.SkyLightSourceType.SLS_SPECIFIED_CUBEMAP)
    try: sc.set_editor_property("cubemap", unreal.load_asset("/Engine/MapTemplates/Sky/SunsetAmbientCubemap"))
    except Exception as e: L("cubemap %r" % e)
    sc.set_intensity(float(os.environ.get("INV_SKY", "0.6")))
    ppv = spawn(unreal.PostProcessVolume, (0, 0, 0), (0, 0, 0), "INV_PP"); ppv.set_editor_property("unbound", True); s = ppv.get_editor_property("settings")
    for k, v in (("override_auto_exposure_method", True), ("auto_exposure_method", unreal.AutoExposureMethod.AEM_MANUAL),
                 ("override_auto_exposure_bias", True), ("auto_exposure_bias", float(os.environ.get("INV_EV", "-4.5"))),
                 ("override_auto_exposure_apply_physical_camera_exposure", True), ("auto_exposure_apply_physical_camera_exposure", False),
                 ("override_vignette_intensity", True), ("vignette_intensity", 0.1), ("override_bloom_intensity", True), ("bloom_intensity", 0.05)):
        try: s.set_editor_property(k, v)
        except Exception as e: L("pp %s %r" % (k, e))
    ppv.set_editor_property("settings", s)
    hz = face.get_socket_location("head").z if face else 175.0; Hm = hz + 19.5 - (2.0 if pose == "relaxed" else 7.0 if pose == "action" else 0.0)
    if os.environ.get("INV_CAM_H") and view != "face": Hm = float(os.environ["INV_CAM_H"])   # v4 pair sheet: one fixed camera for both leads
    L("%s_%s: head bone z %.1f -> head top ~%.1f" % (pose, view, hz, Hm))
    if view == "face": dist, z, tz, fl = 200.0, Hm - 13, Hm - 14, 100.0
    elif pose == "action" and os.environ.get("INV_ACTION_CLOSE", "0") == "1": dist, z, tz, fl = 330.0, 0.62 * Hm, 0.6 * Hm, 75.0
    else: dist, z, tz, fl = 640.0, 0.5 * Hm, 0.5 * Hm, 75.0
    cam = spawn(unreal.CineCameraActor, (0, dist, z), (0, 0, 0), "INV_Cam")
    cam.set_actor_rotation(unreal.MathLibrary.make_rot_from_x(unreal.Vector(0, -dist, tz - z)), False)
    cc = cam.get_cine_camera_component(); fb = cc.get_editor_property("filmback")
    if view == "face": fb.set_editor_property("sensor_width", 24.0); fb.set_editor_property("sensor_height", 24.0)
    else: fb.set_editor_property("sensor_width", 20.25); fb.set_editor_property("sensor_height", 36.0)
    cc.set_editor_property("filmback", fb); cc.set_editor_property("current_focal_length", fl); cc.set_editor_property("current_aperture", 5.6 if view == "face" else 8.0)
    fs = cc.get_editor_property("focus_settings"); fs.set_editor_property("focus_method", unreal.CameraFocusMethod.MANUAL); fs.set_editor_property("manual_focus_distance", dist - (10 if view == "face" else 0)); cc.set_editor_property("focus_settings", fs)
    # sequence: camera cut + the pose on the body (the face copies the neck/head from it) + the same pose on the garments
    SEQ = "/Game/Inventor/Seq/V2_%s_%s_%s" % (ID, pose, view)
    if eal.does_asset_exist(SEQ): eal.delete_asset(SEQ)
    seq = tools.create_asset("V2_%s_%s_%s" % (ID, pose, view), "/Game/Inventor/Seq", unreal.LevelSequence, unreal.LevelSequenceFactoryNew())
    seq.set_display_rate(unreal.FrameRate(24, 1)); seq.set_playback_start(0); seq.set_playback_end(2)
    bid = lambda b: seq.get_binding_id(b) if hasattr(seq, "get_binding_id") else b.get_binding_id()
    cb = seq.add_possessable(cam); cut = seq.add_track(unreal.MovieSceneCameraCutTrack); sec = cut.add_section(); sec.set_range(0, 3); sec.set_camera_binding_id(bid(cb))
    an = anims.get(pose) if pose != "rest" else None
    def anim_track(binding):
        tr = binding.add_track(unreal.MovieSceneSkeletalAnimationTrack); s_ = tr.add_section(); s_.set_range(0, 3)
        p_ = s_.get_editor_property("params"); p_.set_editor_property("animation", an); s_.set_editor_property("params", p_)
    if an is not None and body is not None:
        ab = seq.add_possessable(actor); bb = seq.add_possessable(body)
        try: bb.set_parent(ab)
        except Exception: pass
        anim_track(bb)
        if gm is not None: anim_track(seq.add_possessable(gm))
    else: L("NO anim for %s" % pose)
    eal.save_loaded_asset(seq); les.save_current_level(); jobs.append((os.environ.get("INV_PREFIX", "") + "%s_%s" % (pose, view), SEQ, view == "face", MAP))
    L("scene %s_%s ready" % (pose, view))

qs = unreal.get_editor_subsystem(unreal.MoviePipelineQueueSubsystem); q = qs.get_queue()
for j in list(q.get_jobs()): q.delete_job(j)
for v, SEQ, isface, MAP in jobs:
    job = q.allocate_new_job(unreal.MoviePipelineExecutorJob); job.sequence = unreal.SoftObjectPath(SEQ); job.map = unreal.SoftObjectPath(MAP); job.job_name = v
    cfg = job.get_configuration(); out = cfg.find_or_add_setting_by_class(unreal.MoviePipelineOutputSetting)
    out.output_resolution = unreal.IntPoint(1440, 1440) if isface else unreal.IntPoint(1080, 1920)
    out.output_directory = unreal.DirectoryPath(OUT); out.file_name_format = v + "_{frame_number}"
    try: out.override_existing_output = True
    except Exception: pass
    try: out.custom_start_frame = 1; out.custom_end_frame = 2; out.use_custom_playback_range = True
    except Exception as e: L("range %r" % e)
    cfg.find_or_add_setting_by_class(unreal.MoviePipelineDeferredPassBase); cfg.find_or_add_setting_by_class(unreal.MoviePipelineImageSequenceOutput_PNG)
    aa = cfg.find_or_add_setting_by_class(unreal.MoviePipelineAntiAliasingSetting)
    aa.spatial_sample_count = int(os.environ.get("INV_SPATIAL", "4")); aa.temporal_sample_count = int(os.environ.get("INV_TEMPORAL", "4")); aa.override_anti_aliasing = True
    aa.engine_warm_up_count = 120; aa.render_warm_up_frames = True
    go = cfg.find_or_add_setting_by_class(unreal.MoviePipelineGameOverrideSetting)
    for k in ("flush_shader_compiler", "flush_asset_compiler", "flush_level_streaming", "flush_streaming_managers"):
        try: go.set_editor_property(k, True)
        except Exception: pass
    cv = cfg.find_or_add_setting_by_class(unreal.MoviePipelineConsoleVariableSetting)
    for k, val in (("r.Streaming.FullyLoadUsedTextures", 1), ("r.Streaming.PoolSize", 3000), ("r.SkeletalMeshLODBias", -5)):
        try: cv.add_or_update_console_variable(k, val)
        except Exception as e: L("cvar %s %r" % (k, e))
try: unreal.EditorLoadingAndSavingUtils.save_dirty_packages(True, True); L("dirty packages saved")
except Exception as e: L("save dirty %r" % e)
if os.environ.get("INV_RENDER", "1") == "1":
    ex = qs.render_queue_with_executor(unreal.MoviePipelineNewProcessExecutor)
    def done(executor, success): L("render finished success=%s" % success); unreal.SystemLibrary.quit_editor()
    ex.on_executor_finished_delegate.add_callable_unique(done); L("render started %s" % [j[0] for j in jobs])
else: L("no render (INV_RENDER=0)"); unreal.SystemLibrary.quit_editor()
