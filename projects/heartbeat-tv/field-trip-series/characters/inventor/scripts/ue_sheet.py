# Inventor options: render the design-sheet views of one built MetaHuman on a plain studio backdrop through Movie Render Queue.
# Env INV_ID = A|B|C, INV_VIEWS (front,q34,side,face), INV_GARMENT=1 to import + dress assets/<id>/garments.fbx, INV_SPATIAL (samples).
# Frames -> characters/inventor/assets/<id>/renders/<view>_0000.png.  Logs "INVSHEET".
import os, json, math, unreal
HERE = "C:/Users/lilli/AI-Shared/projects/heartbeat-tv/field-trip-series/characters/inventor"
ID = os.environ.get("INV_ID", "A"); NAME = "Inventor_" + ID
L = lambda m: unreal.log_warning("INVSHEET %s | %s" % (ID, m))
eal = unreal.EditorAssetLibrary; tools = unreal.AssetToolsHelpers.get_asset_tools(); mel = unreal.MaterialEditingLibrary
les = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem); eas = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
VIEWS = os.environ.get("INV_VIEWS", "front,q34,side,face").split(",")
OUT = "%s/assets/%s/renders" % (HERE, ID); os.makedirs(OUT, exist_ok=True)


def flat_material(name, rgb, rough=0.9):
    path = "/Game/Inventor/Mats/" + name
    if eal.does_asset_exist(path): return unreal.load_asset(path)
    m = tools.create_asset(name, "/Game/Inventor/Mats", unreal.Material, unreal.MaterialFactoryNew())
    c = mel.create_material_expression(m, unreal.MaterialExpressionConstant3Vector, -500, -200); c.set_editor_property("constant", unreal.LinearColor(rgb[0], rgb[1], rgb[2], 1))
    mel.connect_material_property(c, "", unreal.MaterialProperty.MP_BASE_COLOR)
    k = mel.create_material_expression(m, unreal.MaterialExpressionConstant, -500, 0); k.set_editor_property("r", rough); mel.connect_material_property(k, "", unreal.MaterialProperty.MP_ROUGHNESS)
    mel.recompile_material(m); eal.save_loaded_asset(m); return m


# ---- garments (Blender fit, see fit_garments.py). Two imports: skeletal on the MetaHuman body skeleton (for the episode:
# follows animation via leader pose) and static (same rest-pose shape, the safe path for these A-pose stills).
garment_mesh = None; garment_static = None
def fbx_import(fbx, dst, skeletal):
    t = unreal.AssetImportTask(); t.filename = fbx; t.destination_path = dst; t.automated = True; t.replace_existing = True; t.save = True
    op = unreal.FbxImportUI(); op.import_mesh = True; op.import_materials = True; op.import_textures = True; op.import_as_skeletal = skeletal
    op.mesh_type_to_import = unreal.FBXImportType.FBXIT_SKELETAL_MESH if skeletal else unreal.FBXImportType.FBXIT_STATIC_MESH
    if skeletal:
        body_skm = unreal.load_asset("/Game/MetaHumansSM6/%s/Body/SKM_%s_BodyMesh" % (NAME, NAME))
        try: op.skeleton = body_skm.skeleton; L("skeleton %s" % body_skm.skeleton.get_name())
        except Exception as e: L("skeleton %r" % e)
        op.skeletal_mesh_import_data.set_editor_property("import_morph_targets", False)
    else:
        op.static_mesh_import_data.set_editor_property("combine_meshes", True)
        try: op.static_mesh_import_data.set_editor_property("generate_lightmap_u_vs", False)
        except Exception: pass
    t.options = op; tools.import_asset_tasks([t]); L("import %s -> %s" % (os.path.basename(fbx), list(t.imported_object_paths)))
    return [unreal.load_asset(p) for p in t.imported_object_paths]
if os.environ.get("INV_GARMENT", "1") == "1":
    base = "%s/assets/%s/" % (HERE, ID)
    if os.path.exists(base + "garments_static.fbx"):
        for a in fbx_import(base + "garments_static.fbx", "/Game/Inventor/%s/GarmentsStatic_%d" % (ID, int(os.path.getmtime(base + "garments_static.fbx"))), False):
            if isinstance(a, unreal.StaticMesh): garment_static = a
            if isinstance(a, unreal.Material):
                a.set_editor_property("two_sided", True); mel.recompile_material(a); eal.save_loaded_asset(a); L("two-sided %s" % a.get_name())
    if garment_static is not None:
        for sm_ in garment_static.get_editor_property("static_materials"):
            mi = sm_.get_editor_property("material_interface")
            L("garment slot material %s (%s)" % (mi.get_name() if mi else None, mi.get_class().get_name() if mi else ""))
            try:
                if isinstance(mi, unreal.Material):
                    mi.set_editor_property("two_sided", True); mel.recompile_material(mi)
                elif isinstance(mi, unreal.MaterialInstanceConstant):
                    bo = mi.get_editor_property("base_property_overrides"); bo.set_editor_property("override_two_sided", True); bo.set_editor_property("two_sided", True)
                    mi.set_editor_property("base_property_overrides", bo); mel.update_material_instance(mi)
                eal.save_loaded_asset(mi); L("  two-sided on")
            except Exception as e: L("  two-sided %r" % e)
    if os.path.exists(base + "garments.fbx") and os.environ.get("INV_SKEL", "1") == "1":
        try:
            for a in fbx_import(base + "garments.fbx", "/Game/Inventor/%s/Garments" % ID, True):
                if isinstance(a, unreal.SkeletalMesh): garment_mesh = a
        except Exception as e: L("skeletal import failed %r" % e)

YAW = {"front": 0.0, "q34": float(os.environ.get("INV_Q34", "-40")), "side": -90.0, "face": float(os.environ.get("INV_FACEYAW", "-15"))}
qs = unreal.get_editor_subsystem(unreal.MoviePipelineQueueSubsystem); q = qs.get_queue()
for j in list(q.get_jobs()): q.delete_job(j)
jobs = []


def spawn(cls, loc, rot, label):
    a = eas.spawn_actor_from_class(cls, unreal.Vector(*loc), unreal.Rotator(*rot)); a.set_actor_label(label); return a


def rect(label, loc, target, w, h, cd, temp):
    d = unreal.Vector(target[0] - loc[0], target[1] - loc[1], target[2] - loc[2]); rot = unreal.MathLibrary.make_rot_from_x(d)
    a = spawn(unreal.RectLight, loc, (0, 0, 0), label); a.set_actor_rotation(rot, False); c = a.get_component_by_class(unreal.RectLightComponent)
    c.set_editor_property("intensity_units", unreal.LightUnits.CANDELAS); c.set_editor_property("intensity", float(cd) * float(os.environ.get("INV_LIGHT", "1")))
    c.set_editor_property("source_width", float(w)); c.set_editor_property("source_height", float(h)); c.set_editor_property("attenuation_radius", 3000.0)
    c.set_editor_property("temperature", float(temp)); c.set_editor_property("use_temperature", True); return a


HIDE = os.environ.get("INV_HIDE_DEFAULT", "1") == "1"
O = json.load(open(HERE + "/scripts/options.json"))[ID]; HP = O["hair_params"]
BG = flat_material("M_InvBackdrop2", (0.55, 0.52, 0.48), 0.95)
bp = unreal.load_asset("/Game/MetaHumansSM6/%s/BP_%s" % (NAME, NAME)); L("bp %s" % bp)


def scene(view):
    MAP = "/Game/Inventor/Maps/Sheet_%s_%s" % (ID, view)
    if eal.does_asset_exist(MAP):
        les.load_level(MAP)
        for a in eas.get_all_level_actors():
            try: eas.destroy_actor(a)
            except Exception: pass
    else: les.new_level(MAP)
    yaw = YAW[view]
    actor = eas.spawn_actor_from_object(bp, unreal.Vector(0, 0, 0), unreal.Rotator(0, 0, yaw)); actor.set_actor_label("BP_" + NAME)
    actor.set_actor_rotation(unreal.Rotator(0, 0, yaw), False)
    body = None
    for c in actor.get_components_by_class(unreal.SceneComponent):
        n = c.get_name(); smn = ""
        if isinstance(c, unreal.SkinnedMeshComponent):
            try: sm = c.get_skinned_asset(); smn = sm.get_name() if sm else "None"
            except Exception: smn = "?"
            try: c.set_forced_lod(1)
            except Exception: pass
        if "BodyMesh" in smn or n == "Body": body = c
        if HIDE and any(k in (n + smn).lower() for k in ("outfit", "garment", "cloth")):
            c.set_visibility(False, True)
    for c in actor.get_components_by_class(unreal.GroomComponent):
        n = c.get_name()
        if "lash" in n.lower() or "fuzz" in n.lower(): continue
        for i in range(c.get_num_materials()):
            path = "/Game/Inventor/%s/MI_%s_%d" % (ID, n, i)
            if view == VIEWS[0] or not eal.does_asset_exist(path):
                m = c.get_material(i)
                if not m: continue
                if eal.does_asset_exist(path): eal.delete_asset(path)
                mic = tools.create_asset("MI_%s_%d" % (n, i), "/Game/Inventor/%s" % ID, unreal.MaterialInstanceConstant, unreal.MaterialInstanceConstantFactoryNew())
                mel.set_material_instance_parent(mic, m)
                for pn, val in (("hairMelanin", HP.get("Melanin", 0.5)), ("hairRedness", HP.get("Redness", 0.2)), ("WhiteAmount", HP.get("Whiteness", 0.0)), ("LightAmount", HP.get("Lightness", 0.0))):
                    try: mel.set_material_instance_scalar_parameter_value(mic, pn, float(val))
                    except Exception as e: L("param %s %r" % (pn, e))
                eal.save_loaded_asset(mic)
            c.set_material(i, unreal.load_asset(path))
    try:
        lod = actor.get_component_by_class(unreal.LODSyncComponent)
        if lod: lod.set_editor_property("forced_lod", 0)
    except Exception as e: L("lodsync %r" % e)
    ob, ext = actor.get_actor_bounds(False)
    if garment_static is not None and body:
        # same transform as the body component (the attach alone did not carry the turn into the render)
        bt = body.get_world_transform(); L("body world rot %s loc %s" % (bt.rotation.rotator(), bt.translation))
        g = eas.spawn_actor_from_object(garment_static, unreal.Vector(0, 0, 0), unreal.Rotator(0, 0, yaw)); g.set_actor_label("INV_Garments")
        g.set_actor_rotation(unreal.Rotator(0, 0, yaw), False); L("garment rot %s" % g.get_actor_rotation())
    # plain backdrop: floor + wall behind (camera on +Y looking toward -Y), warm light grey
    floor = eas.spawn_actor_from_object(unreal.load_asset("/Engine/BasicShapes/Plane"), unreal.Vector(0, 0, 0), unreal.Rotator(0, 0, 0)); floor.set_actor_scale3d(unreal.Vector(80, 80, 1)); floor.set_actor_label("INV_Floor")
    floor.static_mesh_component.set_material(0, BG)
    wall = eas.spawn_actor_from_object(unreal.load_asset("/Engine/BasicShapes/Plane"), unreal.Vector(0, -350, 0), unreal.Rotator(0, 0, 0)); wall.set_actor_label("INV_Wall")
    wall.set_actor_rotation(unreal.MathLibrary.make_rot_from_zx(unreal.Vector(0, 1, 0), unreal.Vector(1, 0, 0)), False)
    wall.set_actor_scale3d(unreal.Vector(80, 80, 1)); wall.static_mesh_component.set_material(0, BG)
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
    ppv = spawn(unreal.PostProcessVolume, (0, 0, 0), (0, 0, 0), "INV_PP"); ppv.set_editor_property("unbound", True)
    s = ppv.get_editor_property("settings")
    for k, v in (("override_auto_exposure_method", True), ("auto_exposure_method", unreal.AutoExposureMethod.AEM_MANUAL),
                 ("override_auto_exposure_bias", True), ("auto_exposure_bias", float(os.environ.get("INV_EV", "-4.5"))),
                 ("override_auto_exposure_apply_physical_camera_exposure", True), ("auto_exposure_apply_physical_camera_exposure", False),
                 ("override_vignette_intensity", True), ("vignette_intensity", 0.1), ("override_bloom_intensity", True), ("bloom_intensity", 0.05)):
        try: s.set_editor_property(k, v)
        except Exception as e: L("pp %s %r" % (k, e))
    ppv.set_editor_property("settings", s)
    top = ob.z + ext.z; Hm = top; L("%s: height %.1f cm yaw %.0f" % (view, Hm, yaw))
    isface = view == "face"
    if isface: dist, z, tz, fl = 150.0, top - 14, top - 15, 100.0
    else: dist, z, tz, fl = 640.0, 0.5 * Hm, 0.5 * Hm, 75.0
    cam = spawn(unreal.CineCameraActor, (0, dist, z), (0, 0, 0), "INV_Cam_" + view)
    cam.set_actor_rotation(unreal.MathLibrary.make_rot_from_x(unreal.Vector(0, -dist, tz - z)), False)
    cc = cam.get_cine_camera_component(); fb = cc.get_editor_property("filmback")
    if isface: fb.set_editor_property("sensor_width", 24.0); fb.set_editor_property("sensor_height", 24.0)
    else: fb.set_editor_property("sensor_width", 20.25); fb.set_editor_property("sensor_height", 36.0)
    cc.set_editor_property("filmback", fb); cc.set_editor_property("current_focal_length", fl); cc.set_editor_property("current_aperture", 8.0 if not isface else 5.6)
    fs = cc.get_editor_property("focus_settings"); fs.set_editor_property("focus_method", unreal.CameraFocusMethod.MANUAL); fs.set_editor_property("manual_focus_distance", float(dist) - (10 if isface else 0)); cc.set_editor_property("focus_settings", fs)
    SEQ = "/Game/Inventor/Seq/%s_%s" % (NAME, view)
    if eal.does_asset_exist(SEQ): eal.delete_asset(SEQ)
    seq = tools.create_asset("%s_%s" % (NAME, view), "/Game/Inventor/Seq", unreal.LevelSequence, unreal.LevelSequenceFactoryNew())
    seq.set_playback_start(0); seq.set_playback_end(1)
    b = seq.add_possessable(cam); cut = seq.add_track(unreal.MovieSceneCameraCutTrack); sec = cut.add_section(); sec.set_range(0, 2)
    sec.set_camera_binding_id(seq.get_binding_id(b) if hasattr(seq, "get_binding_id") else b.get_binding_id())
    eal.save_loaded_asset(seq); les.save_current_level(); jobs.append((view, SEQ, isface, MAP))


for v in VIEWS: scene(v)
for v, SEQ, isface, MAP in jobs:
    job = q.allocate_new_job(unreal.MoviePipelineExecutorJob); job.sequence = unreal.SoftObjectPath(SEQ); job.map = unreal.SoftObjectPath(MAP); job.job_name = v
    cfg = job.get_configuration()
    out = cfg.find_or_add_setting_by_class(unreal.MoviePipelineOutputSetting)
    out.output_resolution = unreal.IntPoint(1440, 1440) if isface else unreal.IntPoint(1080, 1920)
    out.output_directory = unreal.DirectoryPath(OUT); out.file_name_format = v + "_{frame_number}"
    try: out.override_existing_output = True
    except Exception: pass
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
ex = qs.render_queue_with_executor(unreal.MoviePipelineNewProcessExecutor)


def done(executor, success):
    L("render finished success=%s" % success); unreal.SystemLibrary.quit_editor()


ex.on_executor_finished_delegate.add_callable_unique(done)
L("render started %s" % VIEWS)
