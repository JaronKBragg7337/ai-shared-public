# Cinder Creek: how the town is made
Live files: `site/lab/trike-battles/a/town/`. Everything is drawn by code in this folder, nothing downloaded. Sky, sun, air and encoding are the "plain" world's (`robo-dinos/worlds`, read from there, not changed).

## Make anything again
`./make.sh <what>` (list inside). Blender runs get in the line by themselves. Usual order after a change in `layout.py`: `json`, `masks`, `ground`, `pad`, `bake1` to `bake5`, `export`, `check`, `hand`. Changed only one building? `make.sh bake hardware`, `export`, `check`, `hand`.
Before any run: `python names.py` (finds misspelled names without waiting in the line).

## Where things are decided
- `layout.py`: every place and size. `S` = the inside of each building (front that breaks, door, things, loot, lamps), `YARD` = things standing outside, `props()` = breakable things, lamp posts, trees. town.json, the 3D models and the ground picture all read it, so they can't disagree. `check_json.py` walks through every room with a 0.32 m wide body, tries every loot place and looks for 7 m lanes. `fit.py` compares the finished models with the solids.
- `signs.py`: all words and pictures. `surf.py`: surfaces (brick, boards, tin, plaster, floors). `kit.py`: walls with holes, windows, doors, roofs' small things, lamps, and the fronts that break (`shards`, `cutfront`). `furn.py`: about 60 things that stand in rooms and yards. `bld.py`: the sixteen buildings. `outside.py`, `rocks.py`: streets, rails, box cars, water tower, plants, the rocks round the town. `gmask.py` + `ground.py`: the ground.
- `bake.py` paints the light on (one picture per building). It remembers which faces lay in the dark (`exr/vis_*.npz`) and gives them less room next time, and keeps the places on the picture (`exr/pk_*.npz`) that `export.py` uses. **A thing changed after its bake has no light: bake that building again before exporting.**

## In town.glb
- `b_<id>` shell and furniture, `r_<id>` roof and ceiling, `f_<id>` the front, `d_<id>` the door leaf (origin = hinge, turn about +1.5 opens it inward; of a double door only one leaf opens), `f_<id>__0..` the broken pieces, the last one is the door. The pieces have dark raw edges that only show once they are apart.
- `o_street_*`, `o_rail_*`, `o_cars_e`, `o_tower`, `o_rock_*` (put `detail_rock.jpg` on these), `o_plants_*` (colour on the corners, no picture). `_nw` = page x < 0 and z < 0, and so on.
- Unlit, stored = (min(L,8)/8)^(1/2.4), two-sided, draco, no normals.
- town.json: `h` = height of the top over the ground, `y0` = bottom. `fronts.door.hx, hz` = hinge. `open_loot`, `open_floor` = the box car at x 58 that stands open (it sits on the ground, floor 0.12).
