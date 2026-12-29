# The town: Cinder Creek
A small old town on the dry plain, left behind in a hurry some years ago, that giant robot dinosaurs now walk through. Dust, faded paint, sun-bleached boards, brick with ghost letters, broken neon, good solid old buildings. It should look like somewhere people had a life: the diner still has cups on the counter. The mood is adventure, not horror.
The quality bar is the robot yard (`../../../robo-dinos/RANGE.md`, `worlds/RANGE-LOG.md`, `worlds/build/rg_*.py`) and the Defender's street (`../../../defender/canal/NOTES.md`, `canal/build/street.py`, `behind.py`). Both were made by us; borrow their code freely (copy it). **Same sky, sun, air and light as the yard and the "plain" world**, because the page keeps plain's `pano.jpg`, `light.hdr` and sun: the robots standing in it must match.

## The plan
`../town_plan.json` is fixed: positions, sizes, which way each front faces, streets, square, rail line, where Trikes start. (The game's rules use it already.) Trikes are 13.8 m long, 4.5 m wide and 8 to 11 m tall with their house, so awnings, signs, wires and trees must stay out of the streets (nothing solid or hanging in the 16 m roadway below 12 m; signs may stick out up to 1.5 m from a front). The gaps between buildings stay open for them too. People are 1.75 m.

## The buildings (16): you walk into all of them
- Ground floor only. Real walls with thickness, ceilings at least 3.6 m, aisles at least 1.2 m wide, floor at 0.12 m or lower. The camera follows 2 to 3 m behind a person, so keep the middle of rooms open.
- Every building has a **front that breaks**: the middle 5 to 7 m of its front wall (door, windows, sign board) is a separate piece. Trikes ram or shoot it open. A normal person-size door sits in it and also counts as closed until it is pried open. Broken, it leaves a ragged opening at least 4 m wide and 3.2 m tall.
- Inside: what `inside` says in the plan, 4 to 7 loot spots each (on the floor, a shelf, behind a counter), light through windows plus a few warm lamps or a hole in the roof, so nowhere is black.
- Backs, sides and roofs are finished: players look down on roofs from 6 to 11 m up. Roof vents, tanks, pipes, tar patches, chimneys.
- Do the easiest 6 completely first (hardware, store, diner, bank, garage, clinic), with plain closed shells of the right size for the rest, hand that over, then finish the others.

## Files to hand over in `site/lab/trike-battles/a/town/`
- `ground.jpg` 4096 and `ground_s.jpg` 2048: 320 m from straight above, exactly like the yard's (light and shadows of still things painted on, the things themselves not in it, floors of the buildings left dark is fine). Streets: packed dirt over old asphalt with cracks, wheel and huge three-toed feet tracks, kerbs, boardwalks painted on where flat.
- `pad.jpg` 4096, `pad_s.jpg` 2048: the middle 80 x 80 m (centre 0,0) again, sharper, like the yard's pad.
- `slab.png`: same meaning as the yard's (where the ground is hard, for the sand grain).
- `town.glb` and `town_s.glb`: light already painted on, same encoding as the yard's still.glb (unlit, stored = (min(L,8)/8)^(1/2.4)), draco. Nodes:
  - `b_<id>`: the building's shell and everything fixed inside it. `r_<id>`: its roof and ceiling as a separate node.
  - `f_<id>`: the whole front piece. `f_<id>__0`, `__1` ... 6 to 10 broken pieces that make up the same front (own origin in their middle, place in node.position).
  - `o_*`: everything else, in a handful of chunks by area so they can be skipped when out of sight: boardwalks, awnings, lamp posts, fountain, rails and box cars, fences, water tower, trees and dry bushes, rocks and ridges beyond 140 m that show why you can't go on.
  - One picture per building (2048 in town.glb, 1024 in town_s.glb), at most 4 for the `o_` things. Up to 350,000 triangles in town.glb, 180,000 in town_s.glb. Under 28 MB and 10 MB. Phones hold about 110 MB of pictures for the whole town.
- `town.json` (positions in metres, turns in radians):
  - `solids`: `{k:'box', x, z, hw, hd, a, h, y0, b}` or `{k:'round', x, z, r, h, b}`. `b` = building id for walls and furniture inside or belonging to a building, left out for things in the open. `y0` = bottom if it hangs (default 0). Walls as boxes with real thickness, with gaps where doors and the broken front are. Keep it lean: furniture as a few boxes, about 12 to 25 per building.
  - `fronts`: `{id, x, z, hw, hd, a, h, door:{x, z, a, w}}`, the box that blocks while the front is whole, and the person door in it.
  - `loot`: `{b, x, y, z, a, k}`, k = `crate`, `toolbox`, `cells` or `safe` (safe only in the bank vault, one). y = the surface it stands on. The page draws the things themselves (crate 0.8 x 0.55 x 0.55 m, toolbox 0.55 x 0.3 x 0.3, cells 0.4 x 0.35 x 0.3, safe 0.9 x 1.2 x 0.8), so leave those spots empty.
  - `floors`: `{b, y}`.
  - `props`: `{k, x, z, a, y}` 70 to 110 breakable things in streets and back lots, from the yard's kinds (`crate`, `bigcrate`, `barrel`, `cart`, `fence`, `pole`, `truck`, `tank`; the page draws them from the yard's props.glb). Leave a clear lane at least 7 m wide everywhere a Trike should pass.
  - `lamps`: `{x, y, z, b}` where warm lamps hang, for the page's glow.
- `check.jpg`: your own contact sheet of the finished thing.

## Times
It is about 5 PM. First usable set by about 7:30 PM, the full town by about 11 PM, polish until 1:30 AM. Report what is done and what is weak each time you hand over (short).
