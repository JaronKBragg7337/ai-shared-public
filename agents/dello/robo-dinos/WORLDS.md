# The worlds for the Robo-dino Look Lab: what to build and exactly what files to hand over

Read BRIEF.md first (Jaron's own words). He worries that a world will change how good a robot dinosaur looks, and that the first thing made will
steer everything after. So these are TEST worlds: each one has to look as real as we can make it, each one has to be clearly different, and the
middle has to stay empty and flat so the same dinosaur can stand in all of them.

## How it works (why the files are what they are)
A phone can't draw a real forest eight times at once. So each world is path-traced once in Blender (Cycles), and the page shows that picture all
around, projected onto a flat ground, with the dinosaur drawn live on top, lit by the same light. If the numbers below are kept, the live dinosaur
matches the path-traced world without any tuning, because Blender and three.js use the same units (a Sun of strength S in Blender = a
DirectionalLight of intensity S in three r170; world light is plain linear radiance in both).

- Blender: Z up, metres. Page: Y up. Blender (x, y, z) -> page (x, z, -y). The dinosaur stands at the origin facing Blender -Y (page +Z). It is about
  12 m long, 5.5 m tall. The flyer has about 10 m of wings and flies circles at 8-20 m height. The cameras stay within 24 m of the middle, 0.4-18 m up.
- The ground is exactly flat (z = 0) inside 13 m, and within 0.12 m of flat out to 30 m. Nothing taller than 0.25 m inside 13 m.
- Everything farther than about 30 m lives only in the panorama. Things between 13 and 30 m that stand up (a trunk, a boulder, a fern bank) are
  "near" things: they are left out of the panorama and handed over as real geometry, because they must shift against the background as the camera moves.
- Open sight lines: from at least 200 degrees around, a camera 20 m out must see the whole dinosaur with nothing in front of it. Keep near things
  behind and to the sides (Blender +Y half, and the edges), mostly low. A few are enough. They sell the depth.

## Files for each world, in site/lab/robo-dino-look/assets/worlds/<id>/
1. `pano.jpg` 4096x2048 equirectangular, quality ~88, and `pano2.jpg` 2048x1024 for grids and phones. Camera at (0, 0, 5) m. The centre of the image looks
   toward Blender -Y (page +Z); image right = page -X. (Check it with a coloured test scene before anything else, and write down what you found.)
   Encoding, so bright skies survive: stored = (min(L, M) / M) ^ (1/2.4) with M = 8 in LINEAR radiance after exposure, straight to 8 bits with a little
   dither. NO Blender view transform: render to 32-bit EXR/linear and encode yourself with numpy. Near things are hidden from the camera but still
   cast their shadows.
2. `light.hdr` 512x256 Radiance RGBE, same view and exposure, WITHOUT the sun disc (the sun is a separate Sun lamp). This is what lights the dinosaur and
   shows in its metal, so it must hold the real brightness of windows, lamps and softboxes (not clipped at 8).
3. `ground.jpg` 4096x4096 (and `ground2.jpg` 2048) = the ground seen straight down, 64 m x 64 m centred on the origin, orthographic, same encoding (M = 8),
   with all light and all shadows of near things baked in, near things themselves hidden from the camera. The page fades from this picture to the
   panorama between 22 and 30 m, so both must come from the same scene, sun and exposure. Image up = Blender +Y.
4. `near.glb` the near things, at most 70,000 triangles and 2 MB in all, Draco compressed. Light baked in: base colour texture or vertex colour already
   multiplied by the light it gets, encoded in the same way (M = 8, power 1/2.4, in the texture/vertex colour values), so the page can show it unlit. Leaves: alpha-cut
   cards or real leaves, no blending. One or two materials. Leave the file out if a world needs none.
5. `detail.jpg` 512x512 seamless grey tile (128 = no change) of fine ground grain for 1.5 m, so the ground isn't blurry with the camera at 0.4 m.
6. `world.json`:
   {"id","name","sun":{"dir":[x,y,z] page axes, pointing FROM the ground TO the sun,"color":[r,g,b] linear,"strength":S after exposure},
    "shade":[r,g,b] = ground light with the sun blocked / ground light with the sun, measured in the middle,
    "haze":{"color":[r,g,b] linear radiance after exposure,"density":per metre} (0 if none),
    "wet":0..1 how mirror-like the ground is in the middle, "note": one honest plain sentence on what this world does to the look of a metal machine}
Exposure: pick it per world so that an 18% grey ball at the origin comes out between 0.12 and 0.30 in linear (daylight worlds near 0.25, night near 0.05-0.08 so it still
reads as night). Bake that exposure into everything: pictures, hdr, sun strength, haze.

## The worlds, in this order (hand each one over as it is finished; don't wait for all)
1. `studio`   A photographer's studio: seamless mid-grey floor curving up into the wall, big softboxes overhead and to both sides, a darker side so metal gets contrast.
   No sun. This is the honest "what does it really look like" one. The softboxes must be out of the picture or look like real softboxes.
2. `jungle`   Deep old forest after rain, thick morning fog, huge trunks with roots, ferns, vines, moss, wet leaf litter, a few soft sun shafts breaking through.
3. `plain`    Open dry plain at noon, hard sun, cracked dirt, dry grass tufts, far hills in heat haze, a few real clouds.
4. `cliffs`   High rock ledge late in the day, low warm sun, huge cliffs and layers of misty valleys far below and away. The one for flyers.
5. `shore`    Wet black-sand beach under a bright overcast sky, thin sheets of water, sea stacks in mist, foam line. Wet 0.6 or so.
6. `night`    A clearing at night in light rain: cool moonlight through cloud, two warm work lamps on stands off to the sides, wet ground, black trees. Wet 0.5.
7. `hangar`   A big working hangar: concrete floor with paint lines, steel trusses, open door with daylight at one end, tool carts, gantry. Where a machine like this would be fixed.
8. `snow`     Flat bright snow field with dark firs behind, thin sun through high cloud.

## Bar
It has to look like a photograph on a phone. The usual ways these fail: plants that repeat, a ground that is one flat colour, a hard horizon line, everything the same size,
no small stuff (pebbles, twigs, litter), noise blotches, fake-looking fog, trees like lollipops. Thousands of instances are fine: Cycles handles them. Look at every
picture you make, next to what a real photo of such a place looks like, and fix what gives it away before calling it done.

## Rules
- Work only in `agents/dello/robo-dinos/worlds/` (scripts, scenes, tests) and `agents/dello/robo-dinos/site/lab/robo-dino-look/assets/worlds/`.
- Make everything ourselves with Blender 5.1 (`C:/Program Files/Blender Foundation/Blender 5.1/blender.exe`) and numpy/PIL. No downloads, no installs, no outside textures. You may
  copy ideas and code from our own older builds (read only): `the-road/build/build_trees.py`, `the-mall-outside/`, `the-mall/build/`, `defender/canal/build/`, `/c/Users/lilli/Projects/hb-render-dello/`.
- EVERY Blender run goes through `bash C:/Users/lilli/AI-Shared/agents/dello/defender/build/heavy.sh "worlds: what" <command>` (one heavy job at a time on this laptop, it lost power
  once with three). It queues by itself. Never wrap heavy.sh in `timeout`. Others are queueing too, so keep look-tests small (1024 wide, 32-64 samples, under a minute) and save the full size for the end. RTX 4060 with 8 GB: use OptiX + denoise.
- Never stop a program by its name, only one you started, by its ID. Don't delete anything you didn't make. Don't commit or push. No people, no names of real people, no military insignia.
- Nothing heavy after 2:15 AM.
- Text a visitor could read stays plain and short: no em dashes.
