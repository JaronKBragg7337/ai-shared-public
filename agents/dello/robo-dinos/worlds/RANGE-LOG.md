# Robot yard log

The yard robots drive in. Job sheet: `../RANGE.md`. Live files: `site/lab/robo-dino-look/assets/range/`. Scripts: `worlds/build/rg_*.py` and `w_range.py`.
Working copies land in `worlds/test/range_next/`; whole finished sets are kept in `worlds/test/set1`, `set3`, `set4` (set 4 is the last and best, 1:11 AM on 12/28).

## Make any file again, one command each
All from `worlds/build/`. Everything lands in `worlds/test/range_next/`, nothing goes live by itself. Runs that need the graphics card get in the line on their own.

| file | command | time |
|---|---|---|
| `ground.jpg`, `ground_s.jpg` | `./rg_make.sh ground` | 4 min |
| `pad.jpg`, `pad_s.jpg` | `./rg_make.sh pad` | 4 min |
| `still.glb`, `still_s.glb` | `./rg_make.sh still` | 5 + 3 min, two turns |
| `props.glb` | `./rg_make.sh props` | 1 min |
| `range.json` | `./rg_make.sh json` | seconds, also draws `test/range_map.png` and says if anything stands in anything |
| `detail_rock.jpg` | `./rg_make.sh detail` | seconds |
| the painted ground masks, letters, workshop drawing | `./rg_make.sh masks` | 1 min, only after changing `rg_mask.py`, `rg_text.py`, `rg_board.py` or a place in `rg_layout.py` |
| a picture of the finished files, drawn the way the page does | `./rg_make.sh check` | 1 min, `test/range_check.jpg` |
| put the set live | `./rg_hand.sh` | copies `range_next` to `assets/range/` in one go |

Moved something in `rg_layout.py`? Then: masks, json, ground, pad, still, check. Changed only a surface? Only the file that shows it.
Quick look before a long run: `./rg.sh "look" rg_run.py do=look lite=1 v=edge2,bank w=960 spp=20`, then `python rg_post.py sheet out.jpg 1.728 v_edge2 v_bank` (places to stand: `rg_run_views.py`).

## Where things are decided
- `rg_layout.py`: where everything stands. Solids, props, spots and the 3D scene all read the same numbers.
- `rg_mask.py`: concrete, dust, paint, wheels, feet, oil, burnt rings. The whole 320 m, and the middle 80 m again four times as sharp.
- `w_range.py`: ground surface, and the plain's own sky, sun, air, tufts (same seeds, so the plain's round picture fits behind). Exposure 1.728 is the plain's.
- `rg_still.py` hall, gear, containers, tower, trucks, bank, rocks, plants. `rg_more.py` blown sand and the flat litter. `rg_truck.py` the truck, used whole and as two dead ones.
- `rg_k.py`: builds hard things from flat charts in metres and packs them itself. `rg_bake.py`: light onto pictures. `rg_dn.py`: grain out. `rg_props.py`: the breakable things.

## Axes, scale, encoding
- Blender (x, y, z) = page (x, z, -y), metres, turn `a` is the same number in both. a = 0: a robot spot and a target look to +z, the truck's nose is at +x.
- `ground`, `pad`, all still pictures and the plants' corner colours: stored = (min(L, 8) / 8) ^ (1 / 2.4), L = light after exposure, no fog in them.
- `ground.jpg` 320 m centred on 0,0. `pad.jpg` 80 m centred on page x 0, z -14; uv = (x/80 + .5, (-z - 14)/80 + .5). Up in the picture = -z.
- `still.glb`: meshes hall, gear, yard, rock (one 2048 picture each) and plants (corner colours). Draco, no normals, draw unlit and double sided.
- `props.glb`: whole things stand on y = 0 at the origin. Chunks `<kind>__0..` have their own middle as origin, their place is in node.position.
- `detail_rock.jpg`: grey tile for 3 m, 128 = no change, laid on from three sides (world place / 3) on the `rock` mesh, full at 14 m, gone at 45 m. Multiply the decoded light by tile x 2.

## Found out on the way
- A beam's own axes were mirrored, so its faces looked inward and baked pure black. A render hides that, a bake shows it.
- The ground picture was black under the sand round the rocks. Sand, blown drifts and the bank now show in the ground picture and wear the ground's own surface, so their edges melt.
- Dark lines round stones: the grain remover smeared the black of covered places outward. Covered places now get their neighbours' colour first, and again before the picture is saved (that also stops dark seams far away).
- 4:2:0 jpg leaves green and purple blotches in shaded stone. All pictures are 4:4:4 now.
- Draco at 13 bits rounds a 270 m wide thing to 3 cm. 16 bits here.
- Rocks in rows at one distance look like a stone circle from the air. Knots of 2 to 4 with their own lie and a wandering distance look like land.
- Numbers on containers are painted by the wall's own surface. As separate little plates they had dark frames.
- Filling dark places before the grain remover is right for rocks and wrong inside the hall: there it made the wood look like camouflage. Only the rock picture gets it (`rg_bake.py`).

## Sets
| set | when | what |
|---|---|---|
| 1 | 11:55 PM, 12/27 | first full set |
| 2 | 12:16 AM | steel frame lit, no black patch, new rocks and bank (not kept as its own folder) |
| 3 | 12:41 AM | knots of rock, blown sand, litter, paths, burnt spots, `pad.jpg` |
| 4 | 1:11 AM | cleaner hall, sharper near rocks and bank, rusty tank without a seam, robot drawing moved clear of the post, `detail_rock.jpg`. Ground and pad are set 3's |

## What still looks weak
- Rocks are 6 to 17 pixels a metre, so close up they need `detail_rock.jpg` laid on or they look soft.
- A thin line shows in places where the bank or the sand sheet meets the flat ground, seen from close and low.
- Dirt outside the pad is 13 pixels a metre: tracks and cracks are soft from on foot.
- From 35 m up the dirt between the paths is a bit even.
- Both dead trucks share the live truck's shape. Trees have few, big leaves.
- Things that can break throw no shadow in the ground picture, so the page has to draw theirs.
