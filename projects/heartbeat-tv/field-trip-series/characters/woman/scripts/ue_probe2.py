# Probe 2: per preset - fixed body?, skin texture indices, body constraints (name, range, current), face coefficient count.
import unreal, os
OUT = "C:/Users/lilli/AI-Shared/projects/heartbeat-tv/field-trip-series/characters/woman/assets/"
f = open(OUT + "probe2.txt", "w", encoding="utf-8")
sub = unreal.get_editor_subsystem(unreal.MetaHumanCharacterEditorSubsystem); eal = unreal.EditorAssetLibrary
for n in ["Bruce", "Orlando", "Kelvin", "Bo", "Jorge", "Mateo", "Victor", "Jelena", "Etta", "Sunita", "Vivian", "Celeste", "Aera"]:
    dst = "/Game/Characters/Probe_" + n
    if eal.does_asset_exist(dst): eal.delete_asset(dst)
    eal.duplicate_asset("/MetaHumanCharacter/Optional/Presets/" + n, dst); ch = unreal.load_asset(dst)
    try:
        sk = ch.get_editor_property("skin_settings").skin
        f.write("\n## %s fixed=%s face_tex=%s body_tex=%s u=%.2f v=%.2f rough=%.2f\n" % (n, ch.get_editor_property("fixed_body_type"), sk.face_texture_index, sk.body_texture_index, sk.u, sk.v, sk.roughness))
        fe = ch.get_editor_property("face_evaluation_settings"); f.write("face eval global=%s hf=%s head_scale=%s\n" % (fe.global_delta, fe.high_frequency_delta, fe.head_scale))
        if not sub.try_add_object_to_edit(ch): f.write("open failed\n"); continue
        bc = sub.get_body_constraints(ch)
        for c in bc: f.write("  %s active=%s target=%.2f range=[%.2f, %.2f]\n" % (c.name, c.is_active, c.target_measurement, c.min_measurement, c.max_measurement))
        co = sub.get_face_model_coefficients(ch); f.write("  face coeffs %d first %s\n" % (len(co), [round(x, 3) for x in list(co)[:6]]))
        sub.remove_object_to_edit(ch)
    except Exception as e: f.write("ERR %r\n" % e)
    f.flush()
f.close(); unreal.log_warning("PROBE2 DONE"); unreal.SystemLibrary.quit_editor()
