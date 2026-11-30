# Inventor options: build one MetaHuman (CINEMATIC, SM6) from options.json and export its body mesh for the Blender garment fit.
# Env INV_ID = A|B|C|B4 (INV_HERE=characters/woman for W1-W3).  v4 options: body {constraint: cm}, face_blend {preset, amount}, landmarks, face_tex.
#  Character asset /Game/Characters/Inventor_<id>; build -> /Game/MetaHumansSM6/Inventor_<id>;
# body FBX -> characters/inventor/assets/<id>/SKM_body.fbx.  Pattern from necklace-unreal/build_mateo.py. Logs "INVENTOR".
import os, json, unreal
HERE = os.environ.get("INV_HERE", "C:/Users/lilli/AI-Shared/projects/heartbeat-tv/field-trip-series/characters/inventor")   # v4: INV_HERE=characters/woman for Lead_W
ID = os.environ.get("INV_ID", "A"); O = json.load(open(HERE + "/scripts/options.json"))[ID]
L = lambda m: unreal.log_warning("INVENTOR %s | %s" % (ID, m))
eal = unreal.EditorAssetLibrary
sub = unreal.get_editor_subsystem(unreal.MetaHumanCharacterEditorSubsystem)
NAME = O.get("mh_name", "Inventor_" + ID)
SRC, DST = "/MetaHumanCharacter/Optional/Presets/" + O["preset"], "/Game/Characters/" + NAME
if eal.does_asset_exist(DST) and os.environ.get("INV_FRESH", "1") == "1": eal.delete_asset(DST)
if not eal.does_asset_exist(DST): eal.duplicate_asset(SRC, DST)
ch = unreal.load_asset(DST)
G = "/MetaHumanCharacter/Optional/Grooms/Bindings/"
HP = O["hair_params"]
BROW = dict(HP); BROW["Melanin"] = min(1.0, HP["Melanin"] + 0.05)
PICKS = [("Hair", G + "Hair/" + O["hair"], HP), ("Eyebrows", G + "Eyebrows/" + O["brows"], BROW)]
if O.get("beard"): PICKS.append(("Beard", G + "Beards/" + O["beard"], HP))
if O.get("mustache"): PICKS.append(("Mustache", G + "Mustaches/" + O["mustache"], HP))
# NO outfit: with the default tee + shorts selected, the build cuts the body skin away under them (the body mesh came out
# arms + legs only), and our own garments need the whole body to fit to.
col = ch.internal_collection; inst = col.default_instance; keys = {}
try: L("slot selections before %s" % [str(s) for s in inst.get_editor_property("slot_selections")][:20])
except Exception as e: L("slot list %r" % e)
for slot, path, _ in PICKS:
    wi = unreal.load_asset(path)
    if not wi: L("MISSING %s" % path); continue
    try:
        k = col.try_add_item_from_wardrobe_item(slot, wi)
        try: ok = inst.set_single_slot_selection(slot, k)
        except Exception as e1:
            try: ok = inst.set_single_slot_selection(slot_name=slot, item_key=k)
            except Exception as e2: L("set_single failed %r / %r" % (e1, e2)); ok = inst.try_add_slot_selection(unreal.MetaHumanPipelineSlotSelection(slot_name=slot, selected_item=k))
        keys[slot] = k; L("slot %s -> %s (%s)" % (slot, path.split("/")[-1], ok))
    except Exception as e: L("slot %s FAILED %r" % (slot, e))
try: inst.set_single_slot_selection("Outfits", unreal.MetaHumanPaletteItemKey()); L("Outfits slot cleared")
except Exception as e: L("clear outfit %r" % e)
if not sub.try_add_object_to_edit(ch): raise RuntimeError("open failed")
def shape():
    """v4 (field-trip design round 11/29): body measurements, a face blended toward another preset, sculpted landmarks"""
    shaped = False
    fb = O.get("face_blend")
    if fb:
        tmp = "/Game/Characters/_blend_" + fb["preset"]
        if not eal.does_asset_exist(tmp): eal.duplicate_asset("/MetaHumanCharacter/Optional/Presets/" + fb["preset"], tmp)
        other = unreal.load_asset(tmp); sub.try_add_object_to_edit(other)
        a = list(sub.get_face_model_coefficients(ch)); b = list(sub.get_face_model_coefficients(other)); sub.remove_object_to_edit(other)
        k = float(fb.get("amount", 0.4)); L("face blend %s %.2f (%d coeffs; header %s / %s)" % (fb["preset"], k, len(a), a[:2], b[:2]))
        if len(a) == len(b):
            try: sub.remove_face_rig(ch)
            except Exception as e: L("remove rig %r" % e)
            sub.set_face_model_coefficients(ch, [x * (1 - k) + y * k for x, y in zip(a, b)]); sub.commit_face_state(ch); shaped = True
    lm_moves = O.get("landmarks")
    if lm_moves:
        try: sub.remove_face_rig(ch)
        except Exception as e: L("remove rig %r" % e)
        lm = sub.get_face_landmarks(character=ch); zs = [v.z for v in lm]; z0, z1 = min(zs), max(zs); xc = sum(v.x for v in lm) / len(lm)
        L("landmarks %d z %.1f-%.1f" % (len(lm), z0, z1)); deltas = []
        for v in lm:
            d = unreal.Vector(0, 0, 0); t = (v.z - z0) / max(z1 - z0, 1e-3); s = v.x - xc     # t: 0 chin .. 1 top
            # jaw: narrower + crisper toward the chin (angular), cheekbones a touch wider, chin a little longer
            if t < 0.35: d.x -= s * float(lm_moves.get("jaw_narrow", 0.0)) * (0.35 - t) / 0.35
            if 0.45 < t < 0.65: d.x += s * float(lm_moves.get("cheek_wide", 0.0))
            if t < 0.12 and abs(s) < 2.5: d.z -= float(lm_moves.get("chin_down", 0.0))
            deltas.append(d)
        sub.translate_face_landmarks(character=ch, landmark_indices=list(range(len(lm))), deltas=deltas); sub.commit_face_state(character=ch); shaped = True
    body = O.get("body")
    if body:
        bc = sub.get_body_constraints(ch); hit = []
        bc = list(bc)
        for i, c in enumerate(bc):     # structs come out as copies: write each one back
            n = str(c.get_editor_property("name"))
            if n in body:
                c.set_editor_property("is_active", True); c.set_editor_property("target_measurement", float(body[n])); bc[i] = c; hit.append(n)
        sub.set_body_constraints(ch, bc); sub.commit_body_state(ch)
        L("constraints sent %s" % [(str(c.name), c.is_active, round(c.target_measurement, 2)) for c in bc if c.is_active])
        after = {str(c.name): round(c.target_measurement, 1) for c in sub.get_body_constraints(ch) if str(c.name) in ("Height", "Chest", "Waist", "Hip", "Bicep", "Thigh", "Fat", "Muscularity", "Across Shoulder")}
        L("body set %s -> %s" % (hit, after))
        # the head follows the new body (neck seam)
        if O.get("face_refit"):
            try: L("face refit from body %s" % sub.fit_face_state_from_body_with_eyes_teeth_template(ch, None, None, None, False))
            except Exception as e: L("face refit %r" % e)
        shaped = True
    if shaped:
        rp = unreal.MetaHumanCharacterAutoRiggingRequestParams()
        for k_ in ("blocking", "report_progress"):
            try: rp.set_editor_property(k_, k_ == "blocking")
            except Exception: pass
        try: sub.remove_face_rig(ch)
        except Exception: pass
        sub.request_auto_rigging(ch, rp); L("re-rigged can_build=%s" % sub.can_build_meta_human(ch))
        eal.save_loaded_asset(ch)
try:
    shape()
    ss = ch.get_editor_property("skin_settings"); sp = ss.skin
    sp.u = float(O["skin_u"]); sp.v = float(O["skin_v"]); sp.show_top_underwear = False
    if "face_tex" in O: sp.face_texture_index = int(O["face_tex"])
    if "skin_rough" in O: sp.roughness = float(O["skin_rough"])
    ss.skin = sp; sub.commit_skin_settings(ch, ss); L("skin u=%.2f v=%.2f" % (sp.u, sp.v))
    sub.assemble_for_preview(character=ch)
    for slot, path, params in PICKS:
        if slot not in keys or not params: continue
        ps = inst.get_instance_parameters(item_path=unreal.MetaHumanPaletteItemPath(item_key=keys[slot]))
        L("%s params %s" % (slot, [str(p.name) for p in ps][:30]))
        for p in ps:
            n = str(p.name)
            if n in params:
                try: p.set_float(value=params[n]); L("  %s.%s = %s" % (slot, n, params[n]))
                except Exception as e: L("  %s.%s %r" % (slot, n, e))
    if not sub.can_build_meta_human(ch):
        rp = unreal.MetaHumanCharacterAutoRiggingRequestParams()
        for k_ in ("blocking", "report_progress"):
            try: rp.set_editor_property(k_, True)
            except Exception: pass
        sub.request_auto_rigging(ch, rp); L("auto-rig can_build=%s" % sub.can_build_meta_human(ch))
    tp = unreal.MetaHumanCharacterTextureRequestParams(); tp.blocking = True; tp.report_progress = False
    sub.request_texture_sources(ch, tp); eal.save_loaded_asset(ch)
    bp = unreal.MetaHumanCharacterEditorBuildParameters()
    bp.pipeline_type = unreal.MetaHumanDefaultPipelineType.CINEMATIC; bp.pipeline_quality = unreal.MetaHumanQualityLevel.CINEMATIC
    bp.absolute_build_path = "/Game/MetaHumansSM6"; bp.enable_wardrobe_item_validation = False
    sub.build_meta_human(character=ch, params=bp); L("built")
finally:
    if sub.is_object_added_for_editing(ch): sub.remove_object_to_edit(ch)
eal.save_directory("/Game/MetaHumansSM6/" + NAME, only_if_is_dirty=False, recursive=True)
L("BP exists %s" % eal.does_asset_exist("/Game/MetaHumansSM6/%s/BP_%s" % (NAME, NAME)))
# export the body (and face, for the neckline) for Blender
out = "%s/assets/%s/" % (HERE, ID); os.makedirs(out, exist_ok=True)
for p in eal.list_assets("/Game/MetaHumansSM6/" + NAME, recursive=True):
    n = p.split(".")[-1]
    if n in ("SKM_%s_BodyMesh" % NAME, "SKM_%s_FaceMesh" % NAME):
        t = unreal.AssetExportTask(); t.object = unreal.load_asset(p); t.filename = out + ("SKM_body.fbx" if "Body" in n else "SKM_face.fbx")
        t.automated = True; t.prompt = False; t.replace_identical = True
        o = unreal.FbxExportOption(); o.level_of_detail = False; o.collision = False; o.export_morph_targets = False; o.vertex_color = False
        o.fbx_export_compatibility = unreal.FbxExportCompatibility.FBX_2020; t.options = o
        L("export %s -> %s" % (n, unreal.Exporter.run_asset_export_task(t)))
L("assets %s" % [p.split(".")[-1] for p in eal.list_assets("/Game/MetaHumansSM6/" + NAME, recursive=False)])
L("DONE")
unreal.SystemLibrary.quit_editor()
