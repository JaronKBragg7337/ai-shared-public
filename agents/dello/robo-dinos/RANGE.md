# The robot yard: the first place you can really drive the robots

Jaron, 12/27 11:12 PM, about the three robots in the Look Lab: "That's amazing!! I think once full controls are added it will be OP!"
So the lab gets a drive page: `site/lab/robo-dino-look/drive/`. You walk up to a robot, climb in and drive it with a thumbstick. Dello writes the page and the controls. This file is the place they drive in.
It is a test yard, not the game world. It has to look as real as the "Dry plain" world, because it reuses that world's sky, sun, light and hills.

## What it is
A robot workshop's test yard on the dry plain, late in its life: worn concrete pad in the middle, dust, oil, tyre and claw marks, faded paint. A workshop people built, not an army base (nothing military, no flags, no real brands, no writing except plain numbers or "HEARTBEAT ROBOT YARD").
Everything is on flat ground (the page keeps feet at y = 0, so no hills or ramps inside the drivable area; the plain's own +-14 cm bumps must be flattened to under 3 cm inside 110 m).

Drivable circle: 100 m from the middle. Sizes: the T. rex is 12.6 m long, 5.8 m tall, 3 m wide. Lanes at least 9 m wide. The flyer is 10.6 m across and flies up to 40 m over it, so it must look good from above too.
1. Middle: concrete pad about 60 x 44 m, slabs with joints, a big faded ring in the centre, three numbered parking bays on its north side.
2. One open-fronted workshop hall (door opening at least 9 m wide and 9 m tall, about 24 deep, 18 wide) that a robot can walk into: steel frame, corrugated sheet, roof lights, workbenches, a gantry crane up high, stacked robot spares along the walls.
3. A target range to one side: earth banks (berms) 3 to 4 m high behind it.
4. Stacked shipping containers and concrete blocks making two or three lanes and corners to weave through.
5. A water tower, a couple of light poles, a loading ramp platform, old truck bodies, tyre stacks, pipes.
6. Edge of the yard: broken rock ridges, big boulders, a few flat trees and dry bushes between 100 and 135 m, thick enough that you see why you can't go on, low enough that the far hills still show over them.

## The files to hand over, in `site/lab/robo-dino-look/assets/range/`
Page axes: x right, y up, z toward the viewer; Blender (x, y, z) = page (x, z, -y). Same as the other worlds.
- `ground.jpg` 4096 x 4096 and `ground_s.jpg` 2048: the ground seen from straight above, 320 m across, centred on 0,0, up = Blender +Y, right = +X, same encoding as `wide.jpg` (post.py). It has the sunlight and the shadows of every STILL thing on it, but the still things themselves must not be in it (invisible to the camera, still casting shadows and bounce). Breakable things leave no shadow in it. No fog in it.
- `still.glb`: everything that can't move, with its light already painted on (like `near.glb` from nearbake.py: unlit, same encoding), up to 140,000 triangles, draco not needed, at most four 2048 pictures (put more sharpness on what is near the pad). `still_s.glb`: the same with 1024 pictures. Under 6 MB and 2.5 MB.
- `props.glb`: the breakable things, one node per kind, standing on y = 0 at the origin, normal PBR materials (colour, normal, rough/metal; one shared 2048 sheet, webp or jpg), NOT baked with sunlight, a little baked crevice dark is fine. Each kind also gets 3 to 7 chunk nodes named `<kind>__0`, `<kind>__1`... that together make up the whole thing, for when it breaks. Kinds: `crate`, `bigcrate`, `barrel`, `target` (a tall steel plate on a stand with painted rings), `drone` (a round floating target with a glowing ring, about 1.2 m), `pole` (light pole), `block` (concrete block), `cart`, `fence` (3 m panel), `truck` (an old rusty flatbed truck), `tank` (a small water tank on legs). Under 40,000 triangles together, chunks included, under 3 MB.
- `range.json`: `{ size: 320, radius: 100, solids: [...], props: [...], spots: {...} }`.
  - `solids`: what robots bump into: `{ k:'box', x, z, hw, hd, a, h }` (half width, half depth, turn in radians round y, height) or `{ k:'round', x, z, r, h }`.
  - `props`: `{ k: kind, x, z, a }`, 60 to 110 of them, arranged like a person would (stacks, rows, a wall of crates to run through).  A stacked one has `y`.
  - `spots`: `me` (where the visitor starts on foot, about 14 m in front of bay 1, looking at it), `rex`, `trike`, `flyer`, `guest` (four parking spots with `x, z, a`, `a` = which way they face, 0 = +z), `foe` (where a second robot waits on the far side), `drones` (about 8 places with y between 4 and 14).

## How to make it
The kit is in `worlds/build/`: read `worlds/LOG.md`, `../WORLDS.md`, `w_plain.py` (this yard's sky, sun, dirt and trees), `w_hangar.py` (steel hall, shelves), `nat.py` (rocks, trees, tufts), `nearbake.py`, `post.py`. Write `worlds/build/w_range.py` plus small helpers of your own; don't change shared files. `sky`, `sun` and `haze` stay exactly the plain's, so the page can keep using plain's `pano.jpg` and `light.hdr`.
Look small first, from: standing on the pad (1.7 m), behind a robot (6 m up, 16 m back), 35 m up looking down, inside the hall. Fix what looks fake (too clean, too regular, floating, straight lines in the dirt) before the final bake.
All of it made by us. No downloads, no installs.

## Rules
One laptop, one heavy job at a time: every Blender or GPU run goes through the line: `bash C:/Users/lilli/AI-Shared/agents/dello/defender/build/heavy.sh "range: what" <command>`. Keep single runs under 9 minutes, never wrap heavy.sh in `timeout`, never stop a program you didn't start.
**Everything has to be finished by 2:00 AM; nothing heavy after 2:15.** Hand over a first usable version by about 12:45 AM (rough bake is fine, all the files in place, right names), then make it better.
No commits, no pushes, no deleting of things you didn't make. Write only in `worlds/` and `site/lab/robo-dino-look/assets/range/`. Notes go in `worlds/RANGE-LOG.md`.
