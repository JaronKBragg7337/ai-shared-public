# Sets - the truck HQ and the black box printer (drone-truck series), Sun 11/29/2026

Design options only; nothing picked. Our own designs (no borrowed vehicle or prop from another show). Brand colours are
the site's own (heartbeat-observatory repo): cream #ece6d4 / paper #f4f1ea, warm dark #221b15, news navy #0b1f4d,
news red #e11d2e, gold #f2b400, teal #205c54.

## The pictures (local only, not committed)
- `truck-options.png` - all three trucks side by side; `truck-option-A.png`, `-B.png`, `-C.png` - one per truck
  (front 3/4 outside, roof + side hatch from behind, inside the control room looking back at the black box).
- `box-options.png` - all three box looks; `box-option-A.png`, `-B.png`, `-C.png` - closed / done (glowing) / door up
  with a small quad drone on the print bed.
- `scale-inventorB-box.png` - Inventor_B (Unreal MetaHuman, relaxed pose) beside box look A, for scale (if rendered).
- Raw renders in `renders/`, livery/screen textures in `tex/`, box FBX for Unreal in `assets/`.

## The options
Truck HQ
- **A - Cream walk-in.** Old step van kept in its news-day cream, navy Heartbeat News band still on (peeling). Their own:
  teal pinstripe with a heartbeat kick, H badge, top-hinged side hatch with a launch shelf, landing pad at the back of the
  roof, news mast folded down with a small dish.
- **B - Navy news box truck.** Box truck still in the full Heartbeat News look (navy, red and gold sweep, big wordmark).
  Their own: cream "DRONE OPS" panel, food-truck style awning window with counter and battery rack, gold-marked roof pad,
  telescopic mast part-way up with dish and panel antennas.
- **C - Warm-dark field unit.** Step van repainted warm dark with a cream roof cap; Heartbeat News is a smaller sponsor
  mark. Their own: amber chevrons, a metre ruler along the side, slide-out launch drawer, teal pad, lattice antenna mast
  with two yagis, solar panel.

Black box printer (all 1.75-1.85 m tall, roll-up slatted door, nothing to see inside while closed)
- **A - Monolith.** Plain satin-black cabinet, one thin line. Done = amber light-line around the door and across the top.
- **B - Workshop cabinet.** Black powder-coated steel, round corner posts, roll-drum housing on top, feet/casters.
  Done = warm white band on the drum, side vents light up, glow on the floor.
- **C - Smoked kiln.** Deep gloss black, slightly tapered. Done = faint teal veins glow up through the shell like light
  under smoked glass, plus two door seams.

## Picked (Jaron, Sun 11/29 6:52 PM): truck C + box C -> v2 rebuild at real-film realism
- `truck-C-v2.png` - truck C v2 sheet: front 3/4, curb side, rear doors open, two inside views.
- `box-C-v2.png` - box C v2 sheet: closed / done (glow) / door up, the box in the truck at night, a glow close-up.
- Truck v2 (`scripts/truck_c2.py`): no food-truck window (plain hinged crew door: seal, hinges, paddle handle, grab bar,
  fold-down step); hollow body with real apertures, every door its own panel with a 5 mm gap + rubber seal; rounded
  roof edges; glass with a cab behind it; true-size 225/70R19.5 tyres (sidewall lettering, grooves, sipes, flattened
  contact patch), steel disc wheels with hand holes, brake drums, arch liners; road grime rising from the ground and
  spraying behind the wheels, fine tar specks, faint rain streaks, roof dust (no blotches); interior built in place
  (diamond-plate floor, plywood lining, ribs, LED fixtures, control desk + rack + screens, workbench + pegboard,
  shelving with cases and chargers, cable tray and sagging cables, the box bolted down at the back, lived-in clutter).
  `blender -b --python scripts/truck_c2.py -- [front side rear inside desk boxtruck]` (env SAMPLES, RES).
- Box v2 (`scripts/box_c2.py`): light under a clear coat (soft iso-line veins with a core + halo, brighter low, fading
  in and out) instead of the voronoi crackle; tambour door of profiled satin slats in side tracks; two lit seams
  inside the door gaps; door-up chamber in matte ceramic grey with a lit pad, faint mist and a more real quad.
  `blender -b --python scripts/box_c2.py -- [closed glow open]` (env SAMPLES, RES).
- Textures: `python scripts/decals.py C2` (two-sided livery, rear decal, plate, tyre lettering, bin labels, notes,
  whiteboard). Sheets: `python scripts/make_sheets.py C2` (adds a soft lens bloom to the glow shots, sheet only).

## How they were made (all on the MSI, Blender 5.1 Cycles + Unreal 5.8)
- `scripts/common.py` - scene reset, film-look render settings, materials (grime, bevel, AO), palette, GPU-hours guard.
- `scripts/truck.py` - procedural step van / box truck, mast, pad, hatch, interior (screens, workbench, the box at the
  back), parking-lot set. `blender -b --python scripts/truck.py -- [A B C] [front rear inside]`
  (env SAMPLES, RES; default 256 samples, 1600x900).
- `scripts/decals.py` - Pillow livery, roof pad and screen textures into `tex/`.
- `scripts/box.py` - the three box looks in a studio. `blender -b --python scripts/box.py -- [A B C] [closed glow open]`.
- `scripts/run_all.sh` - both of the above at full quality.
- `scripts/make_sheets.py` - Pillow layout of all sheets (`python scripts/make_sheets.py`).
- Scale shot: `blender -b --python scripts/export_box.py -- A` (box FBX), then
  `python scripts/run_ue.py ../characters/inventor/scripts/ue_safe.py INV_SCRIPT=<abs>/sets/scripts/ue_scale.py BOX_STYLE=A`.
  `ue_scale.py` reads the inventor v2 scene script, patches it in memory (box actor, landscape camera, output here) and runs it.
  `run_ue.py` holds `pioneer-episode/UNREAL.lock` (one Unreal at a time), refuses GPU work 00:55-08:00 and releases the lock.
- `_dbg.py`, `_qt_box.py` - quick debug/preview helpers.
