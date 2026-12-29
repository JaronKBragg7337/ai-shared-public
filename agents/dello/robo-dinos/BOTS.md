# Put a robot in any game
Copy `site/lab/robo-dino-look/drive/example.html`: the shortest page with a robot you can drive (thumbstick, keys, game controller, Bite and Fire). It loads everything from our own site by address, so a game anywhere on heartbeatobservatory.com can use it as is.

```js
const m = await Mech.load('rex', { gltf, scene, base: '/lab/robo-dino-look/assets/dinos/', big: false });   // rex, flyer, trike, or guest with url: '/lab/robo-dino-look/assets/tries/chatrex.glb'
m.put(x, z, facing);
m.tick(dt, { x, z, run, aim, fire, turn, up }, place);   // every frame. x, z = which way to go in the world, length 0 to 1. aim = a point. turn and up steer the flyer in the air
m.act(); m.roar(); m.sweep(); m.takeoff(); m.land();      // bite or peck or ram, roar, tail swing, fly
m.hurt(null, point, .25); m.armor; m.mend(); m.b.setLevel(null, 1); m.b.show('guns', false);
m.on.step / shot / roar / bite / swipe / crash = (m, ...) => {}   // the game decides what each one does
```
- `place` is anything with `bump(m, dt)` (walls), and for the flyer `over(m)`, `turnback(m, dt)`, `room(m)`. Leave it out for an open field. The yard's own is `drive/js/range.js`.
- `big: true` is for computers. Phones get the light version (about 3 MB plus 1.5 MB of pictures each).
- The page needs a sun with shadows and `scene.environment` (metal is black without something to reflect).
- Getting in and out: `m.way(person)` gives the steps, `drive/js/play.js` shows how (`boarding`).
- Guns stay a glowing game look. If a kid's game doesn't want them: `m.b.show('guns', false)`.

# Making another robot dinosaur with the same kit

BRIEF.md = the owner's words. The T. rex (`build/rex*.py`) is the worked example and the quality bar: look at `out/p_stand_0_t.jpg`, `out/p_walk_0_s.jpg`,
`out/p_stand_0_h.jpg`, `out/p_open_5.6_w.jpg`. It is a machine that could really be built, in the shape of the animal: a dark machine frame with drums, forks,
pistons, hoses and hoops that always stays, and curved armour pieces on top that can be taken off one by one.

## The pieces
- `kit.py` Blender space (Z up, faces -Y, metres). `Cage` = a body shape from stations of points (left half, top centre to bottom centre; or `ring=True` for limbs, see `limb()` in rex.py).
  `panel()` cuts armour out of a Cage in its own (along, around) numbers, with panel lines, vents and hatches painted later from `feat`. `lathe, cyl, box, beam, plate, sweep, hose, bolts, drum, fork, piston, rib, rail, decal`.
  Every primitive takes `bone=`. Everything on the left (+X) is made once in a Geo ending `.L` and mirrored. All bones rest with no turn.
- `rex.py` joints `J` + body shapes; `rex_body.py`, `rex_limbs.py`, `rex_gear.py` the parts (`piece(name, bone, group, mirrored)`; `group` = what the visitor swaps or breaks, e.g. 'thighs'); `rig.py` pose maths, leg solver, writing moves to bones;
  `rex_moves.py` the moves (time -> pose); `rex_all.py` = `make()`, the only thing the builder calls.
- `style_<who>.json` three levels of armour: 1 = scrap (bare, rusty, mismatched), 2 = field (painted like an animal, worn), 3 = heavy (dark, brass trim). `paint.py` paints them.
- `build.py -- <who> geo` saves the shapes, `python paint.py <who> 4096 2` paints, `build.py -- <who> full` and `lite` write the .glb files the page loads. `t3.py` shows how to look at poses quickly.
  Blender runs: `bash b.sh "<your name>: what" script.py -- args` (goes in line by itself). paint: `bash C:/Users/lilli/AI-Shared/agents/dello/defender/build/heavy.sh "<name>: paint" python paint.py ...`.

## What you hand over
`build/<who>.py` (one or a few files starting with your robot's name), `build/<who>_moves.py`, `build/<who>_all.py` with `make()` returning `(frame geos [(geo, mirrored?)...], PIECES, J, moves, info)` exactly like
`rex_all.py`, `build/style_<who>.json`, and `out/<who>_full.glb`, `out/<who>_lite.glb`, `out/<who>_info.json`, `out/tex/<who>_*.png`.
Size: frame + standard armour at most 130,000 triangles full, 65,000 lite. All armour on one 4096 sheet (at least 550 pixels per metre).
Moves are in place (the page moves the robot forward at `speed`), feet planted on z=0 must not slide or sink: the foot goes back at exactly `speed` while it is down. Loops must close.

## Rules
- Don't change the shared files (kit, rig, look, paint, build, sheet, rex*). If something in them blocks you, work around it in your own file and tell Dello at the end.
- Everything made by us. No downloads, no installs, no outside models or pictures. Don't copy the look of robot animals from known games or films; make it look like real heavy machinery in the shape of the animal.
- Every heavy run goes through the line (above). One laptop: keep looks small (900 wide, 20 samples) and few. Never stop a program you didn't start. No commits or pushes. Don't delete what you didn't make. Nothing heavy after 2:15 AM.
- Guns are a chunky glowing game look, never real-weapon detail. No real people's names.
- Look at every picture with the Read tool, from the side, front, above and below, and fix what looks wrong (gaps, things floating, parts poking through while moving) before handing over. Check at least 6 moments of each move.
