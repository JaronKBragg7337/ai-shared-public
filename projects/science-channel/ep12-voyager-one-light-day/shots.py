# Shot plan shared by build.py (Blender), diagram.py (Pillow) and finish.py (captions, mix). Durations in seconds.
# Written by plan.py: cuts are placed on the narration's word timings (audio/words_*.json) so each picture matches its line.
FPS = 24
SHOTS = [
 dict(name="s01_voyager", cam="VOY_A", dur=12.2083),
 dict(name="diag_line", cam=None, dur=17.8333),
 dict(name="diag_launch", cam=None, dur=27.8750),
 dict(name="diag_planets", cam=None, dur=20.2500),
 dict(name="s02_record", cam="VOY_REC", dur=7.4583),
 dict(name="diag_record", cam=None, dur=14.1667),
 dict(name="s03_helio", cam="HELIO_A", dur=14.2083),
 dict(name="diag_lightday", cam=None, dur=38.2083),
 dict(name="s04_dish", cam="DISH_A", dur=9.5833),
 dict(name="diag_signal", cam=None, dur=12.0833),
 dict(name="diag_2023", cam=None, dur=29.6667),
 dict(name="diag_poke", cam=None, dur=23.5417),
 dict(name="diag_repair", cam=None, dur=36.2917),
 dict(name="s05_bus", cam="VOY_THR", dur=8.6667),
 dict(name="diag_thruster", cam=None, dur=21.6667),
 dict(name="s06_rtg", cam="VOY_RTG", dur=11.0417),
 dict(name="diag_power", cam=None, dur=34.0833),
 dict(name="diag_bigbang", cam=None, dur=36.3750),
 dict(name="diag_oct", cam=None, dur=26.8333),
 dict(name="s07_dish", cam="DISH_B", dur=16.0417),
 dict(name="diag_nov", cam=None, dur=28.1667),
 dict(name="s08_end", cam="VOY_END", dur=31.5833),
 dict(name="end_card", cam=None, dur=14.0000),
]
# narration cues (absolute seconds): segment start times, 1.25 s apart after each clip
CUES = [(1.00, "n01"), (30.50, "n02"), (58.36, "n03"), (78.62, "n04"), (100.25, "n05"), (114.45, "n06"), (152.66, "n07"), (174.32, "n08"), (203.98, "n09"), (227.53, "n10"), (263.84, "n11"), (294.14, "n12"), (339.30, "n13"), (375.65, "n14"), (402.48, "n15"), (446.72, "n16")]
