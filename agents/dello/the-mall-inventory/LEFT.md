# What is still left for the Mall

Checked December 23, 2026, about 2:30 AM, by reading files only. Nothing was looked at in 3D. "Covered" means a named piece stands in the **next** version (`the-mall-next`), not that it is live yet. Every row with its piece names: `LEFT.json`.

| | Covered | Partly | Missing | Held | All |
|---|---|---|---|---|---|
| Things without a matching id | 103 | 39 | 2 | 12 | 156 |
| Made pieces kept out for bad surfaces | 0 | 0 | 0 | 16 | 16 |
| Worlds | 34 | 5 | 11 | 1 | 51 |
| **Total** | **137** | **44** | **13** | **29** | **223** |

The other 204 things match a shelf piece by exact id. They were not judged one by one; leftovers I noticed inside them are near the end.

## Ten to do first

1. **The 15 Ashgrove buildings and the record bin.** They are made. They only need clean surfaces (see Held).
2. **More full shop shelves** from World 2: books, records, cups and plates, folded clothes.
3. **Dollhouse kitchen, kids' room and hallway.**
4. **Seven more outfits** for the clothes shop.
5. **Seam Room workbench, saw horse, stool and steel fridge.** The shapes are taken out already.
6. **Doors to Fable Survival and The Loft.** Both pages are live.
7. **Christmas pieces, in season now:** sledding start gate and snowy log, pictures of the skating park and the snow town.
8. **Pit crew** standing and leaning, then one that really moves.
9. **The inside of the news truck** with its three monitors.
10. **The Callisto listening dishes** and mast.

Fastest win: the turkey log and the turkey net are finished files already. They stand nowhere because `the-mall-next/build/pins.json` has both on its "drop" line. I found no written reason, so check that before taking them off.

## What to build, by job

Best known things first in each group. Paths start in `C:/Users/lilli/Projects/heartbeat-observatory/` unless they begin with `clones/` (`C:/Users/lilli/AI-Shared/projects/accumulation-sort/clones/`), `AI-Shared/` (`C:/Users/lilli/AI-Shared/`), or `kingdom/`, `race-team/`, `netlify-unwrapped/`, `necklace-unreal/`, `astra-touch-episode/` (all in `C:/Users/lilli/Projects/`).

### Streets (Town Square, World 2, Ashgrove): 9

- **partly**, medium: More full shop shelves: books, records, cups, plates, folded clothes, jars and bottles, cans, boxes, bags, guitars. `world2/shops.js`, shelfUnit (line 300). (`world2-shop-goods`)
- **partly**, small: The TV house's big screen that flips channels. `world2/city.js`, around line 1411. (`world2-animated-signs`)
- **partly**, small: Ashgrove's tall street lamp with an arm. `world3/town/render/props.js`, P.lamp (line 217). (`ashgrove-street-bin`)
- **partly**, small: Only the record bin, which is made and held back (see Held). (`world2-barber-chair`)
- **partly**, medium: A tray of the loose house parts: walls, doors, windows, stairs, railings, roof panels. `clones/tessera-worldkit/build/meshes/*.glb`. (`tessera-house-kit`)
- **partly**, small: The sliding door. `clones/vibecoding-training-grounds-/src/world/entityVisuals.ts`, doorVisual (line 282). (`training-gadgets`)
- **missing**, small: The Town Square arcade cabinet. Low value, two nicer cabinets already stand there. `engine/hub/main.js`, addArcadeCabinet. (`town-arcade-cabinet`)
- **partly**, small: The same printer in its small and its largest frame. Low value. `clones/World-Printer-Lab-For-3D-Worlds/src/main-v2e.js`, line 430. (`worldprinter-machines`)
- **partly**, small: Arena walls, cover blocks, flood lamps: plain boxes, low value. `engine/hub/main.js`, buildArena. (`town-arena-targets`)

### Inside (cafe, Seam Room, museum, printer): 8

- **partly**, medium: The workshop side of the Seam Room: maple bench with vise, shelf, stool, saw horse, and the floor lamp. Shapes were taken out already, not finished. `lab/seam-room/room.js`, buildSideB (line 645). (`seam-main-room`)
- **partly**, small: The steel French-door fridge and the shelf with plates. Shapes taken out, not finished. `lab/seam-room/kitchen.js`, lines 374 and 472. (`seam-kitchen-set`)
- **partly**, small: Printed curved wall, gable, round wall, plain wall, slab, path strip, block. `3DPrinterAsset/flow.js`, lines 80 to 161. (`printer-parts`)
- **partly**, small: Printed wheel, car frame, thruster and wing. `3DPrinterAsset/classic/main.js`, lines 588 to 633. (`printer-energy`)
- **partly**, medium: The rainy-street cars by Fable 5.2 and Astra. `museum/round-1/fable52.html` makeCar (line 532), `astra.html` car (line 120). (`museum-rain-cars`)
- **partly**, small: The street lamps by Sonnet and Grok. `museum/round-1/sonnet.html` (line 693), `grok.html` (line 1064). (`museum-street-lamps`)
- **partly**, medium: The theater fronts by Opus and Grok. Low value, one stands already. `museum/round-1/opus.html` (marquee from line 549), `grok.html` (line 996). (`museum-theater-front`)
- **partly**, small: The cafe's own milkshake; the mall already has a nicer one. `games/corner-cafe/js/models.js`, buildFood (line 188). (`cafe-house-versions`)

### Motors (toys, clothes, race track, Rustfall): 14

- **partly**, medium: Three more dollhouse rooms: kitchen with dining table, kids' room with bunk bed, hallway with stairs. `render/assets/kenney/furniture-kit/`. (`kenney-toy-dollhouse`)
- **partly**, medium: Seven more outfits: women's casual 01 and 02, women's sports 01, men's casual 02, 03, 04, 06, plus the tilted fedora. `race-team/game/assets/src/makehuman/pack/clothes/`. (`raceteam-wardrobe`)
- **partly**, small: Pit crew standing and leaning. `games/last-light/assets/props/people.glb`, crew_stand and crew_lean. (`lastlight-pit-crew`)
- **partly**, medium: One crew member that really moves (walk, kneel, fuel, bend). `games/last-light/assets/props/crew_rig.glb`, animation "poses". (`lastlight-crew-rig`)
- **partly**, small: Five more toy cars: truck, police tractor, sports sedan, luxury SUV, delivery flatbed. `render/assets/kenney/car-kit/`. (`kenney-toy-vehicles`)
- **partly**, small: The four short haircuts. `race-team/game/assets/src/makehuman/pack/hair/short01` to `short04`. (`raceteam-hair`)
- **partly**, small: A second toy street from the twelve unused houses and the fences. `render/assets/kenney/city-kit-suburban/`. (`kenney-toy-houses`)
- **partly**, small: A second toy city block from buildings f to m, with the parasols. `render/assets/kenney/city-kit-commercial/`. (`kenney-toy-city-buildings`)
- **partly**, small: Rustfall tyre stack and pallet pile. `clones/rustfall/src/game/site_industrial.ts`, lines 756 and 764. (`rustfall-yard-clutter`)
- **partly**, small: The plain ModKit parts: straight wall, corner, half wall, railing, beam, roof pieces. `clones/asset-pack-ue-threejs-blender-unity/exports/GLTF/`. (`modkit-walls`)
- **partly**, small: The cut tree top. `road/assets/props/trees.glb`, node crown. (`road-stump-brush`)
- **partly**, small: More toy road pieces: power lines, highway signs, double lamps. Low value. `render/assets/kenney/city-kit-roads/`. (`kenney-toy-road-set`)
- **partly**, small: Toy street trees and the open dumpster. Low value. `render/assets/kenney/retro-urban-kit/`. (`kenney-toy-park`)
- **missing**, small: Rifle and shotgun. Decide first if the mall wants toy guns. `clones/rustfall/src/game/weapons.ts`, makeRifleProp (line 80). (`rustfall-toy-guns`)

### Fair (parks, arena, Christmas hill): 4

- **partly**, medium: Sledding hill start gate, snowy fallen log, snow ramp, snowy rocks. In season now. `netlify-unwrapped/tree/build/sled.py`, features(); the .glb is one joined piece. (`tree-sled-set`)
- **partly**, small: The wooden ramp and low wooden wall. `lab/arena/scene.js`, lines 205 and 217. (`arena-cover`)
- **partly**, small: The herald, the two camp beasts, the super minion and the ward. `clones/rift-clash/client/src/render/models.ts`, lines 268 to 480. (`rift-towers`)
- **partly**, medium: The observatory deck, look only until the licence is settled. `clones/Frontier-Empires/src/rendering/FrontierScene.ts`, buildObservatoryDeck (line 123). (`frontier-observatory`)

### Ships (space, TV): 3

- **partly**, medium: The two listening dishes and the comms mast of Valhalla Camp, as a small model; then the hall. `games/the-cosmos/src/worlds/callisto/camp.js`, lines 90 to 175. (`cosmos-callisto-camp`)
- **partly**, medium: The inside of the news truck: seat, dash and three monitors. `AI-Shared/projects/heartbeat-tv/pioneer-episode/space/meshes/cab.glb`. (`tv-episode-props`)
- **partly**, large: Watchtower, build crane, gate, floodlight, crate, fuel drum. Last: needs Unreal to export and the licence is not settled. `clones/SpaceYouLand/Content/Curtis/Meshes/`. (`syl-unreal-base`)

### Castle (Kingdom): 3

- **partly**, small: The standing ale cask. `kingdom/pieces/cask.glb`. (`kingdom-cask`)
- **partly**, small: The chamber fireplace. `kingdom/pieces/fireplace_chamber.glb`. (`kingdom-fireplace`)
- **partly**, small: The cup shelf and the small shelf. `kingdom/pieces/shelves_cups.glb`, `shelves_small.glb`. (`kingdom-shelves`)

### Worlds (doors, pictures, models): 16

- **missing**, small: Door to Fable Survival, page is live at /games/fable-survival/. (`fable-world`)
- **partly**, small: Door to The Loft at /homes/ (not /homes/loft/, that folder has no page); its furniture already stands in the mall. (`loft-world`)
- **missing**, small: Picture of the skating park at night. In season now. `netlify-unwrapped/tree/public/park/park.glb`. (`tree-park-world`)
- **missing**, small: Picture of the snow town under the sleigh. In season now. `netlify-unwrapped/tree/public/santa/town.glb`. (`tree-snow-town-world`)
- **partly**, small: Picture of Valhalla Camp on Callisto. `games/the-cosmos/src/worlds/callisto/camp.js`. (`cosmos-callisto-world`)
- **missing**, small: Picture of the Phobos outposts. `games/the-cosmos/src/worlds/phobos/outpostKit.js`. (`cosmos-phobos-world`)
- **partly**, small: Picture of the figure-eight track for the Last Light door. `games/last-light/assets/tracks/eight.glb`. (`lastlight-eight-world`)
- **missing**, large: The Rusty Anchor bar as a picture or small model, then its bottles and stools as pieces. `necklace-unreal/SetSource/RustyAnchor/rusty_anchor.glb` (147 MB, joined into nine pieces). (`tv-rusty-anchor-world`)
- **missing**, medium: The wrecked passenger cabin as a cut-open model. `games/the-cosmos/src/opening/art.js`, passengerCabin (line 8). (`cosmos-crash-cabin`)
- **partly**, medium: The whole outpost as a small model. `clones/asset-pack-ue-threejs-blender-unity/examples/industrial_outpost/ModKit_Industrial_Outpost.glb`. (`modkit-outpost-world`)
- **partly**, medium: One or two of the seven Touch film scenes as pictures. `astra-touch-episode/work/scene/barn.blend`. (`touch-scenes-world`)
- **missing**, small: Door to the rainy ruin courtyard; its README gives a GitHub page. `clones/aetherforge-threejs-mod-studio/`. (`aetherforge-courtyard-world`)
- **missing**, small: Door to the showcase city blocks; its README gives a GitHub page. `clones/showcase-world/`. (`showcase-city-world`)
- **missing**, small: Door to the bedroom built from a video, /lab/bedroom/. Settle the licence of the source video first. (`bedroom-world`)
- **missing**, medium: Practice arena with paint marker. No page, no licence yet. `clones/SYL-Testing-pvp/`. (`syl-pvp-arena-world`)
- **missing**, medium: The shifting maze. No page, no licence yet. `clones/THE-SHIFTING/src/`. (`shifting-maze-world`)

## Held: 29

- **Made, surfaces are streaky (16 pieces).** Ashgrove Arcade, Gazette, TV, Studio, Sparks and Projects houses (`world3/roofs/ashgrove_roofs.glb`); Town Hall, Fire Station, Diner, Chapel, Barn, Tudor, Farmhouse, A-Frame, Victorian (`world3/roofs/ashgrove_town_roofs.glb`); the record bin (`world2/shops.js`). Build script for the houses: `the-mall-stock/streets/build/s_2.py`.
- **The two list entries behind those houses** (`ashgrove-roofs`, `ashgrove-town-roofs`). 44 of the 53 town buildings were never made. Most are repeats of the same house types; the five one-of-a-kind ones are the Library, Clinic, Schoolhouse, General Store and Post Office.
- **Made, on the "drop" line (2).** Turkey log and turkey net.
- **Kept out by our own rules (8).** Sol's house, Sol's cars, Sol's citizens and gallery piece (the rule names only the house and cars; the citizens and gallery are my reading of it), three sets of MetaHuman people (housemates, Meridian crew, inventors), and the black box until its episode is out.
- **Wrong entry (1).** `rocket-billboards` is the smoke at launch, not signs. Strike it.

## Small leftovers inside pieces that already match

- Cafe: twin-basket fryer, second espresso machine, better prep station. Shapes were taken out, never finished.
- Kingdom: small barrel, chancellor's bed, report table, watch table, small trough.
- The Road: the third white oak shape (`tree2` in `road/assets/props/trees.glb`). Ceres: the ore belt.

## Looked wrong in the lists

- `rocket-billboards`: smoke, not signs.
- `turkey-log` and `turkey-net`: listed as missing, but both were made hours before the list was written.
- `loft-world` gives /homes/loft/ as its page; the page is /homes/.
- `kingdom-harvest-gear` says scythe; the code makes a sickle. The scythe is on `kingdom-field-tools`.
- `tv-black-box` lists three designs; only `box_A.fbx` is in that folder.
- `worldprinter-machines` points at the old `main.js`; the three sizes are in `main-v2e.js`.
- These site pages have no door and are not among the 51 worlds: /games/rocket/, /games/wasteland-commons/, /games/deephaven/, /lab/rift-clash/, /lab/mindgames/, /lab/orbit-salvage/, /lab/the-defender-3d/, /lab/fort-wayne-1913/. I saw the folders and did not open the pages, so check which ones deserve a door.
- The stock list was rewritten at 2:08 AM while I was reading. I checked every piece name again after that.

Left out on purpose: the private and paused things named in the brief.
