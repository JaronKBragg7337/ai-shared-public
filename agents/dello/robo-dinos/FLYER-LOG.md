# Flyer log (robot pterosaur, `who` = flyer). Newest at the bottom.
- 12/27 4:50 PM: joints, body shapes, wing layout (12 ribs + the finger) in build/flyer.py; pose maths in build/flyer_moves.py (hand planted by a solver, ribs close like a fan,
  `fold0-11` bones push the skin between ribs into pleats, `pro1-3` hold the small skin in front of the elbow). Checked in plain Python without Blender (scratchpad/flyer/prev.py): open, half, folded all read right.
- Files planned: flyer.py, flyer_body.py, flyer_wing.py, flyer_gear.py, flyer_moves.py, flyer_all.py, flyer_paint.py (paint.py + own marks), flyer_look.py, style_flyer.json.
- 5:10 PM: all shapes written (frame about 86k triangles, armour 37k, guns + saddle + lamps 12k; 998 pixels per metre). All 8 moves written and checked by numbers: loops close, takeoff starts on `stand` and ends on
  `flap`, land starts on `glide` and ends on `stand`, planted hands and feet go back at exactly 1.4 m/s, nothing goes under the floor. First painted Blender look is waiting in line.
- Look without Blender: scratchpad/flyer/geo.py (real shapes), strip.py (moves), chk.py (numbers). Look in Blender: `bash b.sh "flyer: look" flyer_look.py -- stand:0:t,glide:0:F lamps 2 big` (views at the bottom of that file).
- 5:20 PM: first painted looks are good at all 3 levels (out/fl_stand_0_t.jpg, fl_stand_0_h_1/3.jpg, fl_glide_0_T.jpg). Lettering on arms and legs was mirrored, fixed in flyer_gear.writing(). Frame alone (armour off) reads as a whole machine.
  Now: checking 6+ moments of every move in Blender, then `build.py -- flyer full` and `lite`, then the three show pictures.
- 5:33 PM: Dello's notes done (info `ride`, `chest`; build with the fixed rig.py at 24 pictures a second; full file with draco). Walk loop is 1.45 s so it lands on whole key steps. Queued in this order: geo, paint 1-3, full draco, lite, show pictures
  (`flyer_look.py -- stand:0:c,glide:.6:E,glide:0:H lamps 2 big`). If cut off: run those again, nothing else is needed.
- 6:12 PM: out/flyer_full.glb written (3.76 MB packed, 123.7k triangles frame + standard armour, 156 bones, 8 clips, lengths right) and checked by reading it back: planted hands/feet 1.4 m/s within 3%, never more than 2 mm off the floor.
  Waiting in line: flyer_lite.glb, then the three show pictures.
- 6:57 PM: DONE except one re-framed picture. out/flyer_full.glb (3.76 MB), out/flyer_lite.glb (3.1 MB, 63.2k triangles), out/flyer_info.json, out/tex/flyer_*.png. Show pictures: out/fl_stand_0_c.jpg, out/fl_glide_.6_E.jpg, out/fl_glide_0_H.jpg, out/fl_glide_0_I.jpg.
- 7:10 PM: all pictures done. Nothing left open. To rebuild after a shape change: `build.py -- flyer geo`, `python flyer_paint.py flyer 4096 1,2,3` (NOT paint.py: that one leaves out the crest, beak and wing marks), `build.py -- flyer full draco`, `build.py -- flyer lite`.
