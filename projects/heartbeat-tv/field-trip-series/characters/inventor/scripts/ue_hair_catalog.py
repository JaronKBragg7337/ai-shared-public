# Hair catalog: render candidate MetaHuman hair grooms side by side (no head) so the "wild hair" pick is made by eye.
# Output: characters/inventor/assets/hair_catalog_0000.png. Logs "INVHAIR".
import os, unreal
HERE = "C:/Users/lilli/AI-Shared/projects/heartbeat-tv/field-trip-series/characters/inventor"
L = lambda m: unreal.log_warning("INVHAIR | " + str(m))
eal = unreal.EditorAssetLibrary; tools = unreal.AssetToolsHelpers.get_asset_tools()
les = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem); eas = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
NAMES = os.environ.get("INV_HAIRS", "L_MessyClumps,M_BobMessy,M_BobCurly,L_AfroCurly,S_Messy,S_SweptUp,M_Layered,S_RecedeMessy,M_FauxMohawk,S_Coil").split(",")
MAP = "/Game/Inventor/Maps/HairCatalog"
if eal.does_asset_exist(MAP):
    les.load_level(MAP)
    for a in eas.get_all_level_actors():
        try: eas.destroy_actor(a)
        except Exception: pass
else: les.new_level(MAP)
GA = "/MetaHumanCharacter/Optional/Grooms/GroomAssets/Hair/"
for k, n in enumerate(NAMES):
    path = GA + "Hair_" + n + "/Hair_" + n
    g = unreal.load_asset(path)
    if not g:
        cands = [p for p in eal.list_assets(GA + "Hair_" + n, recursive=False) if p.split(".")[-1] == "Hair_" + n]
        g = unreal.load_asset(cands[0]) if cands else None
    if not g: L("missing %s" % n); continue
    x = (k - (len(NAMES) - 1) / 2.0) * 34.0
    a = eas.spawn_actor_from_class(unreal.GroomActor, unreal.Vector(x, 0, 0), unreal.Rotator(0, 0, -20)); a.set_actor_label("H_" + n)
    c = a.get_component_by_class(unreal.GroomComponent); c.set_groom_asset(g)
    try: c.set_editor_property("simulation_settings", c.get_editor_property("simulation_settings"))
    except Exception: pass
    L("placed %s at %.0f" % (n, x))
def spawn(cls, loc, label):
    a = eas.spawn_actor_from_class(cls, unreal.Vector(*loc), unreal.Rotator(0, 0, 0)); a.set_actor_label(label); return a
k = spawn(unreal.RectLight, (-100, 400, 300), "Key"); k.set_actor_rotation(unreal.MathLibrary.make_rot_from_x(unreal.Vector(100, -400, -140)), False)
kc = k.get_component_by_class(unreal.RectLightComponent); kc.set_editor_property("intensity_units", unreal.LightUnits.CANDELAS); kc.set_editor_property("intensity", 1500.0)
kc.set_editor_property("source_width", 300.0); kc.set_editor_property("source_height", 200.0)
sky = spawn(unreal.SkyLight, (0, 0, 300), "Sky"); sc = sky.get_component_by_class(unreal.SkyLightComponent)
sc.set_editor_property("source_type", unreal.SkyLightSourceType.SLS_SPECIFIED_CUBEMAP)
sc.set_editor_property("cubemap", unreal.load_asset("/Engine/MapTemplates/Sky/SunsetAmbientCubemap")); sc.set_intensity(1.0)
ppv = spawn(unreal.PostProcessVolume, (0, 0, 0), "PP"); ppv.set_editor_property("unbound", True); s = ppv.get_editor_property("settings")
for kk, v in (("override_auto_exposure_method", True), ("auto_exposure_method", unreal.AutoExposureMethod.AEM_MANUAL), ("override_auto_exposure_bias", True), ("auto_exposure_bias", -4.0),
              ("override_auto_exposure_apply_physical_camera_exposure", True), ("auto_exposure_apply_physical_camera_exposure", False)):
    s.set_editor_property(kk, v)
ppv.set_editor_property("settings", s)
# hair grooms sit around head height (~165 cm) in their own space
cam = spawn(unreal.CineCameraActor, (0, 600, 160), "Cam"); cam.set_actor_rotation(unreal.MathLibrary.make_rot_from_x(unreal.Vector(0, -600, 0)), False)
cc = cam.get_cine_camera_component(); fb = cc.get_editor_property("filmback"); fb.set_editor_property("sensor_width", 36.0); fb.set_editor_property("sensor_height", 12.0); cc.set_editor_property("filmback", fb)
cc.set_editor_property("current_focal_length", 58.0); cc.set_editor_property("current_aperture", 11.0)
fs = cc.get_editor_property("focus_settings"); fs.set_editor_property("focus_method", unreal.CameraFocusMethod.MANUAL); fs.set_editor_property("manual_focus_distance", 600.0); cc.set_editor_property("focus_settings", fs)
SEQ = "/Game/Inventor/Seq/HairCatalog"
if eal.does_asset_exist(SEQ): eal.delete_asset(SEQ)
seq = tools.create_asset("HairCatalog", "/Game/Inventor/Seq", unreal.LevelSequence, unreal.LevelSequenceFactoryNew()); seq.set_playback_start(0); seq.set_playback_end(1)
b = seq.add_possessable(cam); cut = seq.add_track(unreal.MovieSceneCameraCutTrack); sec = cut.add_section(); sec.set_range(0, 2); sec.set_camera_binding_id(seq.get_binding_id(b))
eal.save_loaded_asset(seq); les.save_current_level()
qs = unreal.get_editor_subsystem(unreal.MoviePipelineQueueSubsystem); q = qs.get_queue()
for j in list(q.get_jobs()): q.delete_job(j)
job = q.allocate_new_job(unreal.MoviePipelineExecutorJob); job.sequence = unreal.SoftObjectPath(SEQ); job.map = unreal.SoftObjectPath(MAP)
cfg = job.get_configuration(); out = cfg.find_or_add_setting_by_class(unreal.MoviePipelineOutputSetting)
out.output_resolution = unreal.IntPoint(2400, 800); out.output_directory = unreal.DirectoryPath(HERE + "/assets"); out.file_name_format = "hair_catalog_{frame_number}"
cfg.find_or_add_setting_by_class(unreal.MoviePipelineDeferredPassBase); cfg.find_or_add_setting_by_class(unreal.MoviePipelineImageSequenceOutput_PNG)
aa = cfg.find_or_add_setting_by_class(unreal.MoviePipelineAntiAliasingSetting); aa.spatial_sample_count = 2; aa.temporal_sample_count = 2; aa.override_anti_aliasing = True; aa.engine_warm_up_count = 60; aa.render_warm_up_frames = True
ex = qs.render_queue_with_executor(unreal.MoviePipelineNewProcessExecutor)
def done(e, ok): L("done %s" % ok); unreal.SystemLibrary.quit_editor()
ex.on_executor_finished_delegate.add_callable_unique(done); L("render started")
