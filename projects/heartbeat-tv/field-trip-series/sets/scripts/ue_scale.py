# Unreal: Inventor_B (relaxed pose, wild hair, fitted clothes) standing beside the black box, for scale.
# Re-uses the inventor v2 scene script (characters/inventor/scripts/ue_sheet_v2.py) unchanged on disk: it is read,
# patched in memory (own map/sequence names "relaxed_scale", box actor added, landscape camera, output to sets/renders),
# then run.  Run through run_ue.py (holds UNREAL.lock):
#   python run_ue.py ue_safe_path ... see sets/README.md
import os, unreal
V2 = "C:/Users/lilli/AI-Shared/projects/heartbeat-tv/field-trip-series/characters/inventor/scripts/ue_sheet_v2.py"
SETS = "C:/Users/lilli/AI-Shared/projects/heartbeat-tv/field-trip-series/sets"
BOX = os.environ.get("BOX_STYLE", "A")
os.environ.setdefault("INV_ID", "B"); os.environ["INV_JOBS"] = "relaxed:scale"; os.environ.setdefault("INV_IMPORT", "0")
src = open(V2).read()
def patch(a, b):
    global src
    assert a in src, a[:60]; src = src.replace(a, b, 1)
patch('OUT = SRC + "renders_v2"', 'OUT = "%s/renders"' % SETS)
patch('YAW = {"front": 0.0,', 'YAW = {"scale": float(os.environ.get("INV_SCALEYAW", "-20")), "front": 0.0,')
patch('    # sequence: camera cut', '''    # ---- the black box beside him (FBX from sets/scripts/export_box.py), satin black material
    bx_path = "/Game/DroneHQ/Box/SM_BlackBox_%s" % BOX
    if not eal.does_asset_exist(bx_path):
        tb = task("%s/assets/box_%s.fbx" % (SETS, BOX), "/Game/DroneHQ/Box", "SM_BlackBox_%s" % BOX)
        ob = unreal.FbxImportUI(); ob.import_mesh = True; ob.import_as_skeletal = False; ob.mesh_type_to_import = unreal.FBXImportType.FBXIT_STATIC_MESH
        ob.import_materials = True; ob.static_mesh_import_data.set_editor_property("combine_meshes", True); tb.options = ob; run(tb, "box")
    bxm = unreal.load_asset(bx_path)
    new_blk = not eal.does_asset_exist("/Game/Inventor/Mats/M_BoxSatinBlack2")
    blk = flat_material("M_BoxSatinBlack2", (0.003, 0.003, 0.0035), 0.62)
    if new_blk:   # satin: rough 0.62, low specular (flat_material sets colour only)
        r = mel.create_material_expression(blk, unreal.MaterialExpressionConstant, -500, 0); r.set_editor_property("r", 0.62)
        mel.connect_material_property(r, "", unreal.MaterialProperty.MP_ROUGHNESS)
        sp = mel.create_material_expression(blk, unreal.MaterialExpressionConstant, -500, 100); sp.set_editor_property("r", 0.25)
        mel.connect_material_property(sp, "", unreal.MaterialProperty.MP_SPECULAR); mel.recompile_material(blk); eal.save_loaded_asset(blk)
    bxa = eas.spawn_actor_from_object(bxm, unreal.Vector(float(os.environ.get("BOX_X", "-115")), float(os.environ.get("BOX_Y", "-25")), 0), unreal.Rotator(0, 0, float(os.environ.get("BOX_YAW", "0"))))
    bxa.set_actor_label("HQ_BlackBox")
    for i in range(bxm.get_num_sections(0) if hasattr(bxm, "get_num_sections") else 8):
        try: bxa.static_mesh_component.set_material(i, blk)
        except Exception: pass
    bo, be = bxa.get_actor_bounds(False); L("box bounds o=%s e=%s" % (bo, be))
    # landscape camera that holds both
    cam.set_actor_location(unreal.Vector(-45, 560, 105), False, False)
    cam.set_actor_rotation(unreal.MathLibrary.make_rot_from_x(unreal.Vector(-10, -560, -10)), False)
    fb.set_editor_property("sensor_width", 36.0); fb.set_editor_property("sensor_height", 20.25); cc.set_editor_property("filmback", fb)
    cc.set_editor_property("current_focal_length", 50.0); cc.set_editor_property("current_aperture", 8.0)
    fs.set_editor_property("manual_focus_distance", 560.0); cc.set_editor_property("focus_settings", fs)
    # sequence: camera cut''')
patch('out.output_resolution = unreal.IntPoint(1440, 1440) if isface else unreal.IntPoint(1080, 1920)', 'out.output_resolution = unreal.IntPoint(1920, 1080)')
patch('out.file_name_format = v + "_{frame_number}"', 'out.file_name_format = "scale_inventorB_box%s_{frame_number}" % BOX')
exec(compile(src, V2 + " (patched by sets/scripts/ue_scale.py)", "exec"), {"__name__": "__main__", "BOX": BOX, "SETS": SETS})
