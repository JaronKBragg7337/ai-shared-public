# Writes shots.py: narration cues (1.25 s apart) and the shot list, with every cut placed on the word timings in audio/words_*.json.
import subprocess
ids = ["n%02d" % i for i in range(1, 17)]
d = {i: float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", "audio/t_%s.wav" % i]).decode()) for i in ids}
cue = {}; t = 1.0
for i in ids: cue[i] = round(t, 2); t += d[i] + 1.25
FPS = 24
def q(x): return round(x * FPS) / FPS
plan = [("s01_voyager", "VOY_A", cue["n01"] + 11.2),      # "It was one light-day from Earth"
 ("diag_line", None, cue["n02"] - .45), ("diag_launch", None, cue["n03"] - .45), ("diag_planets", None, cue["n04"] - .45),
 ("s02_record", "VOY_REC", cue["n04"] + 7.0),              # "It holds greetings"
 ("diag_record", None, cue["n05"] - .45), ("s03_helio", "HELIO_A", cue["n06"] - .45), ("diag_lightday", None, cue["n07"] - .45),
 ("s04_dish", "DISH_A", cue["n07"] + 9.15),                # "Big dishes"
 ("diag_signal", None, cue["n08"] - .45), ("diag_2023", None, cue["n09"] - .45), ("diag_poke", None, cue["n10"] - .45), ("diag_repair", None, cue["n11"] - .45),
 ("s05_bus", "VOY_THR", cue["n11"] + 8.2),                 # "One had narrowed"
 ("diag_thruster", None, cue["n12"] - .45),
 ("s06_rtg", "VOY_RTG", cue["n12"] + 10.6),                # "Over the years"
 ("diag_power", None, cue["n13"] - .45), ("diag_bigbang", None, cue["n14"] - .45), ("diag_oct", None, cue["n15"] - .45),
 ("s07_dish", "DISH_B", cue["n15"] + 15.6),                # "The cause is not known"
 ("diag_nov", None, cue["n16"] - .45), ("s08_end", "VOY_END", cue["n16"] + d["n16"] + 1.4), ("end_card", None, None)]
lines = []; prev = 0.0
for nm, cam, end in plan:
    dur = 14.0 if end is None else q(end) - q(prev)
    lines.append(' dict(name="%s", cam=%s, dur=%.4f),' % (nm, ('"%s"' % cam) if cam else None, dur)); prev = end if end else prev
src = '''# Shot plan shared by build.py (Blender), diagram.py (Pillow) and finish.py (captions, mix). Durations in seconds.
# Written by plan.py: cuts are placed on the narration's word timings (audio/words_*.json) so each picture matches its line.
FPS = 24
SHOTS = [
%s
]
# narration cues (absolute seconds): segment start times, 1.25 s apart after each clip
CUES = [%s]
''' % ("\n".join(lines), ", ".join('(%.2f, "%s")' % (cue[i], i) for i in ids))
open("shots.py", "w").write(src); print(src)
