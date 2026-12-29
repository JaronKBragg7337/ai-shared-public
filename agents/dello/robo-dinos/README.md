# Robo-dino Look Lab
Page: https://heartbeatobservatory.com/lab/robo-dino-look/ (private lab page: not linked, not in search). Jaron's words: `BRIEF.md`.
Three robot dinosaurs of our own (Rex: walk in and drive; Flyer: ride on top; Trike: carriage on its back) in eight path-traced test worlds, side by side.

| Where | What |
|---|---|
| `build/kit.py`, `rig.py`, `look.py` | the robot kit: curved armour cut from a body shape, machine parts, joints, pistons, moves. How to make another robot: `BOTS.md` |
| `build/rex*.py`, `flyer*.py`, `trike*.py`, `style_*.json` | the three robots and their paint (level 1 scrap, 2 field, 3 heavy) |
| `build/build.py`, `paint.py`, `pack.py`, `asset.py` | shapes -> paint -> files the page loads -> one clean .glb to take home (`assets/dinos/<who>.glb`) |
| `build/pilots.py` | the people |
| `worlds/` | the eight worlds: `WORLDS.md` (what the files are), `worlds/LOG.md` (how they were made) |
| `site/lab/robo-dino-look/js/` | `world.js` draws a world round the robot, `bot.js` parts + armour + damage + falling pieces, `actor.js` what it does, `drop.js` other people's tries, `main.js` the page |
| `build/serve.mjs` (8804), `shot.mjs`, `check.mjs`, `measure.mjs` | try it, picture it, test everything, measure what each world does to the look |

| `site/lab/robo-dino-look/drive/` | **the Robot Yard: drive them** (12/28). `js/mech.js` = a robot you can drive (steps, turns, aim, bite, tail, flight, seats), `range.js` = walls, breakable things, falling pieces, `pad.js` = thumbs, keys, controller, `sound.js` = every sound made from plain waves, `play.js` = the page. `example.html` = the shortest page with a drivable robot, to start a game from (`BOTS.md`, top) |
| `assets/range/`, `RANGE.md`, `worlds/build/w_range.py`, `worlds/RANGE-LOG.md` | the yard itself: what it is, what the files are, how it was made |
| `assets/tries/chatrex.glb` | Claude chat's T. rex (Jaron sent the zip 12/27 11:12 PM), made smaller with `build/shrink.py`. It is in the lab and in the yard; one solid model, so its parts can't break off |
| `worlds/RANGE-LOG.md`, `worlds/build/rg_make.sh` | one command for each yard file (most of them not yet run from that script) |
| `build/dcheck.mjs [chromium/webkit] [phone/wide/desk] [host]`, `dshot.mjs`, `ears.mjs` | play the yard through, picture it, measure the sounds |

Make a robot again: `b.sh "x" build.py -- rex geo`, `paint.py rex 4096 1,2,3`, `build.py -- rex full`, `build.py -- rex lite`, `pack.py`, `asset.py rex`. Everything heavy goes through `defender/build/heavy.sh`.
`out/` and the big world renders stay on the MSI only.

## Where it stands (Mon Dec 28, after midnight)
- Jaron, 12/27 11:12 PM: "That's amazing!! I think once full controls are added it will be OP! ... I can see these being so good he carries them to all the games he has me make for him ... Seriously though they look spectacular wow". **So this is the look.** Look rules, from what got the yes: a machine that could be built, in the shape of the animal; dark frame that always stays, curved armor on top that comes off; animal paint (tiger, bird, bone) worn by use; real light and one real sun; scorch and bare metal where it was hit.
- **Robot Yard** (`/lab/robo-dino-look/drive/`): drive all four, on foot or straight into the seat. Bite, ram, tail, roar, cannons, flight with take off and landing, getting in and out, parts and armor, sparring with another robot, breakable yard, sound. Thumbs, keys and mouse, or a game controller.
- Tests: `dcheck.mjs` 48 checks, `check.mjs` 86 checks for the lab page.
- Weak spots we know: not tried on a real iPhone, nobody has listened to the sound yet; Claude chat's T. rex is heavy (256,000 triangles) and is one piece, so nothing breaks off it; the sparring robot is simple (circles, shoots, bites when close; `build/fights.sh` times seven fights: stand still = you lose in 35 s, shoot half the time = you win in about 25 s with half your armor); robots stand on flat ground only; wing skin has one look for all armor levels.
- **In the mall (12/28, morning):** shop `/mall/robots/` on the third floor (Rex's head on its stand, his foot, three kinds of armor, models, barrel, crate, drone), and full size: Rex in the parking lot (walk between his feet, make him roar), Trike on Main Street, the Flyer over the fountain. 12 things to take home; the four robots come with their moves, and their own pages play them. How: `the-mall-next/NEW-FLOOR.md`, things made by `the-mall-l3/items/build/i_robots.py`. The shop does NOT link to the lab or the yard: those stay private until Jaron says.
- Next: the first game that uses them.
- The site repo is about 4.9 GB packed, close to GitHub's 5 GB advice. Batch big files.
