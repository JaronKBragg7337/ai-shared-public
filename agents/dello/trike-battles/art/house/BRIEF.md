# The house on the Trike, and the things you carry and bolt on
In this game your home is a house on a robot Triceratops's back. You wake up in its bunk, walk to the front seat and drive, and everything you own is in its chest. People will spend half the game looking at it from outside (on other Trikes) and the other half living in it. It has to be the thing people remember: a real little home, built by somebody who loves it, on a machine that walks.
The Trike is ours: `../../../robo-dinos/TRIKE-LOG.md`, `BOTS.md`, `build/kit.py`, `trike*.py` (its old travelling cabin is in `trike_gear.py`), pictures in `../../../the-mall-next/assets` and `site/lab/robo-dino-look/assets/dinos/trike_thumb.jpg`. Match its material language: riveted steel, brass, worn paint, canvas, wood.

## Sizes: read this twice
The game draws the Trike 1.5 times its built size. **You model in real metres at that final size**: people are 1.75 m, the Trike under you is 13.8 m long. Put `trike_full.glb` or `trike_lite.glb` (in `../../../robo-dinos/site/lab/robo-dino-look/assets/dinos/`) in your scene scaled 1.5 to build against, with its `carriage`, `cargo` and `saddle` pieces hidden (see `trike_info.json`, pieces by group). Its origin (ground under it, x = 0) is your origin. Blender: it faces -y, its left is +x.
At 1.5 scale: back top about 4.8 m up. Head frill top about 5.0 m, 3.4 m in front of the origin, and it tips back when the Trike roars or looks up. The two cannons stand on the shoulders at x +-1.5, 1.9 m in front, 5 m up: they swing 70 degrees each way, keep them clear. Hind legs and thighs stay under 4.2 m. The tail sweeps sideways at up to 4.4 m: keep below 4.6 m free behind y = +3.4 (Blender) except the ladders at the corners.
**Deck** (Blender numbers): top at z = 5.20, x from -2.4 to 2.4, y from -0.9 (front) to 4.3 (back). This is fixed, the game walks on it.
- Front balcony y -0.9 to 0.2: the driver's seat in the middle at (0, -0.25), hips at z 5.72, facing forward, with two levers and a couple of dials. Railing.
- Room y 0.2 to 3.2, x -1.95 to 1.95 inside clear: walls, windows, ceiling 2.35 m over the deck. Doorway 0.95 m wide in the middle of the front wall and one in the back wall (open doorways with a curtain or a half door swung open; nothing in the way).
- Side walkways between room and railing about 0.3 m: too thin to walk, for boxes, planters, washing line.
- Back porch y 3.2 to 4.3, with the two ladders at its corners (x +-2.05, y 4.3), railing between them.
- In the room (keep a 1.0 m wide path from front door to back door): two bunks one over the other along the left wall (+x), lower bunk's lying spot at (1.5, 1.3); a small stove with a pipe through the roof, kettle, shelf, cups; the **workbench** on the right wall (-x) at (-1.6, 0.95) facing the room, tools, vice, lamp; the **chest** at the right back corner (-1.45, 2.7): big, iron-bound, lid that opens; a shelf over the bench with empty places for trophies; rug, curtains, photos of nobody in particular, a plant, boots, a hanging lamp.
- The Trike walks, so things are strapped, hooked and railed in.

## Nodes in `house.glb` (and `house_s.glb`, lighter, for phones)
- `cradle`: the straps, hoops and springs that hold the deck, down to the back. Fixed to the Trike's `hips` bone. Everything else rides on its `cabin` bone.
- `deck`, `room` (floor things, furniture, inner walls), `seat`, `lever_L`, `lever_R`, `lid` (chest lid, origin on its hinge), `chest`, `lamp` (origin at its hook, it swings).
- `ladder_L`, `ladder_R`: rope-and-steel ladders from the deck to z = 0.15, origin at the top edge, hanging straight down, so the page can roll them up by scaling.
- The outside comes in three levels, only one shown at a time, same floor plan: `h1` scrap shack (mismatched boards, corrugated tin, tarp, patched, crooked but loved), `h2` proper little cabin (painted planks, tin roof, window boxes, string of lamps, awning over the driver), `h3` the proud one (deep color with brass trim, second little roof with a crow's nest, chimney with a cap, lanterns, round window). Each level = its outer walls and roof as `h1_wall`, `h1_roof` and so on. **The page hides the roof and the near wall while you are inside**, so the inside must look finished from above and from every side: give the walls a proper inner face, and put `_wall` in four nodes (`h1_wall_f`, `_b`, `_l`, `_r`).
- Two flags or streamers `flag` (white cloth, one material named `team`): the page colors it for each player.
Lit live by the page (three.js MeshStandardMaterial: one shared 2048 color sheet, one normal, one occlusion-roughness-metal; 1024 for phones). Bake the soft dark of corners into the occlusion channel, and bake the warm light of the hanging lamp and the stove onto everything inside as an **emissive picture** (`emissiveMap`, warm light times surface color), so the room glows warm in any daylight. That picture is what will make it feel like a home: take care with it.
Size: about 45,000 triangles with one level showing in house.glb, 18,000 in house_s.glb. Under 6 MB and 2.5 MB. Also `house_far.glb`: 1,500 triangles per level, for Trikes far away (`h1`, `h2`, `h3`, vertex colors only).

## `gear.glb` (same sheet or its own, 1024)
- `thumper1`, `thumper2`, `thumper3`: a stubby lobber on a turning ring for the roof ridge or crow's nest: node `thumperN` with children `thN_turn` (turns round up), `thN_tilt` (tips), glowing coil. Origin at its ring's middle. Say in NOTES where it stands on each house level.
- `ram1`, `ram2`, `ram3`: steel nose and horn caps for the Trike's head, each heavier (worn scrap, forged, brass-edged). Modelled in the head's place at rest at final size; tied to the `head` bone.
- `leg1`, `leg2`: ankle and knee boosters (pistons with a glow) for the four feet: say which bone each belongs to in the node name (`leg1@footL`). Look in `trike.py` for bone names.
- `wrench` (0.6 m, origin at the grip), `pack1`, `pack2`, `pack3`: backpack nearly empty, half, bulging with scrap (origin between the shoulder blades, back side toward -z on the page).
## `loot.glb`
- `crate` 0.8 x 0.55 x 0.55 m, `toolbox` .55 x .3 x .3, `cells` .4 x .35 x .3 (glowing), `safe` .9 x 1.2 x .8: closed, each with `crate_open` and so on (lid off, empty, straw or cloth inside), origin at the bottom middle, front toward +z on the page.
- `bag`: a dropped canvas bag of loot, `haul`: a bigger split-open strongbox with things spilling out (what a beaten Trike drops), `scrap`, `part`, `cell`: single small things that fly to you when you pick up.
Under 12,000 triangles all together.

## Also hand over
`house.json`: every spot in page axes, metres, Trike origin: seat, bunk, bench, chest, ladder tops, thumper places per level, camera hint. `check.jpg`: your own contact sheet: from outside at 12 m (all three levels on the Trike), from another Trike's seat, from above with the roof off, and standing inside at eye height.

## Times
It is about 5 PM. First usable set (h1 complete, simple h2 and h3, all nodes there, gear and loot simple) by about 7 PM. Everything finished by about 10:30 PM, polish until 1 AM. Report short each time: what is done, what is weak.
