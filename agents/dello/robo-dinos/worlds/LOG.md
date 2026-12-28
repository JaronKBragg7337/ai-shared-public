# Worlds log (newest at the bottom)

Files: `site/lab/robo-dino-look/assets/worlds/<id>/`. Scripts: `worlds/build/` (wl.py core, nat.py natural pieces, w_<id>.py one world, run.py renders, post.py encodes and mocks the page).
Make one again: `build/b.sh "what" id=<id> do=final` then `python build/post.py <id> encode`. Fake page view: `python build/post.py <id> mock az=205`.

**Left and right check (3:59 PM, coloured pillars, test/orient.jpg):** pano centre = Blender -Y (page +Z); right half of the picture = Blender -X (page -X); ground picture up = +Y, right = +X. As asked.

**One extra number in world.json: `dome` (metres).** The panorama has to stop lying on the ground at that distance and stand up as a round wall. With 200 everywhere, walls and tree feet
smear along the floor. With the right number (studio 38) it looks right. So: ray hits the flat ground nearer than `dome` -> look up the panorama toward that ground point; else toward the point where
the ray meets an upright cylinder of radius `dome` (then onward up). Lookup direction is always point minus (0, 5, 0) in page axes.

**Fog:** the panorama already has its fog in it (from 5 m up in the middle). ground.jpg and near.glb have NO fog in them, so the page should fog those and the dinosaur with `haze`.

| world | state 7:55 PM | numbers |
|---|---|---|
| studio | in place | exposure x3.08, grey ball mean 0.220, front 0.268. smooth walls blotch below JPEG quality 94 |
| jungle | in place | exposure x8.00, grey ball mean 0.306, front 0.081. exposure fixed by eye, a sun shaft hits the ball; sun strength cut to the 33% that reaches the robot; colour strength +22% |
| plain | in place | exposure x1.73, grey ball mean 0.205, front 0.301. near.glb redone, dead tree lit |
| cliffs | in place | exposure x1.95, grey ball mean 0.230, front 0.128. far tables and peaks seen over the rim; wall behind |
| shore | in place | exposure x2.81, grey ball mean 0.135, front 0.160. no sun; ball low on purpose, white sky over black sand |
| night | in place | exposure x3.93, grey ball mean 0.070, front 0.047. two warm lamps, glow drawn by the page (lamps in world.json) |
| hangar | in place | exposure x6.61, grey ball mean 0.150, front 0.142. sun only at the door, so page sun = 0 |
| snow | in place | exposure x1.49, grey ball mean 0.200, front 0.220. wood at 57 m, dome 58 |

Done after that: `wide.jpg` for plain (160 m), shore (160 m), snow (116 m); hangar redone with fewer, uneven oil spots; fuller small firs in snow and night; jungle near things trimmed.
Extra fields in world.json: `dome`, `lift` (heights where the wall melts into sky, above the tree tops so trunks don't bend), `near`, `haze.ring` (jungle and night only), `rain` and `lamps` (night), `wide`.

**What still gives each one away**
- studio: very clean; the big light panels have no fabric folds.
- jungle: near trunks and ferns look plainer and flatter than the ones in the picture behind them.
- plain: the bare patches between cracks are smooth close up; hills a little pale.
- cliffs: the far cliffs are straight up-and-down ribbons, too even; two or three needle-thin towers.
- shore: seen from high up, the sea foam is a net of even cells; the grass inland starts on a straight line.
- night: small firs near the clearing are thin; the lamp glow depends on the page drawing it.
- hangar: shelf goods are plain boxes and drums, no labels; a few things past 35 m smear on the floor from high cameras.
- snow: small near firs are thin; the two track lines are a bit too regular.
- all: the panorama is 11 pixels a degree, so on a zoomed phone view the background is softer than the robot.

**Tricks that worked, so nobody has to find them again**
- Fog is added inside every material as light (exact, no noise); sun shafts are a second render of the air alone (`shafts()` in wl.py), added in post.py.
- `haze.color` in world.json is measured from the finished pictures (`ring()` in post.py), so the seam at 22-30 m disappears.
- Clouds are our own drawing program (clouds.py, plain numpy, 40 seconds for a 2048 sky). Blender's cloud volumes took over 5 minutes for a small one.
- In Blender 5.1 the first bake after a render comes out empty. nearbake.py checks and bakes again.
- Black near things had three causes: empty first bake, tubes facing inside out, and the fog's own light missing from the bake. All fixed in nat.py, nearbake.py and wl.py.
- Look small first: `build/look.sh <id>`; full size: `build/final.sh <id> <grain>` (three turns in the queue, about 8 minutes of rendering).
