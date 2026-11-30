# Probe the MetaHuman Character editor API (body + face controls, presets, grooms) -> woman/assets/probe.txt
import unreal, os
OUT = "C:/Users/lilli/AI-Shared/projects/heartbeat-tv/field-trip-series/characters/woman/assets/"
os.makedirs(OUT, exist_ok=True); f = open(OUT + "probe.txt", "w", encoding="utf-8")
sub = unreal.get_editor_subsystem(unreal.MetaHumanCharacterEditorSubsystem)
f.write("== subsystem\n")
for n in dir(sub):
    if n.startswith("_"): continue
    try: doc = (getattr(type(sub), n).__doc__ or "").strip().replace("\n", " ")[:600]
    except Exception: doc = ""
    f.write("%s :: %s\n" % (n, doc))
f.write("\n== classes\n")
for n in dir(unreal):
    if "MetaHuman" in n and ("Body" in n or "Face" in n or "Skin" in n or "Head" in n or "Constraint" in n or "Blend" in n or "Preset" in n):
        o = getattr(unreal, n)
        f.write("\n# %s\n%s\n" % (n, (o.__doc__ or "").strip()[:2500]))
f.write("\n== character props\n")
ch = unreal.load_asset("/Game/Characters/Inventor_B")
f.write((type(ch).__doc__ or "")[:4000] + "\n")
eal = unreal.EditorAssetLibrary
f.write("\n== presets\n")
for p in eal.list_assets("/MetaHumanCharacter/Optional/Presets", recursive=False): f.write(p + "\n")
f.write("\n== grooms\n")
for p in eal.list_assets("/MetaHumanCharacter/Optional/Grooms/Bindings", recursive=True):
    if p.split("/")[-1].startswith("WI_"): f.write(p + "\n")
f.write("\n== clothing\n")
for p in eal.list_assets("/MetaHumanCharacter/Optional/Clothing", recursive=True):
    if p.split("/")[-1].startswith("WI_"): f.write(p + "\n")
f.close(); unreal.log_warning("PROBE DONE"); unreal.SystemLibrary.quit_editor()
