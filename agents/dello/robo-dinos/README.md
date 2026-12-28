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

Make a robot again: `b.sh "x" build.py -- rex geo`, `paint.py rex 4096 1,2,3`, `build.py -- rex full`, `build.py -- rex lite`, `pack.py`, `asset.py rex`. Everything heavy goes through `defender/build/heavy.sh`.
`out/` and the big world renders stay on the MSI only.

## Where it stands (Sun Dec 27, 9 PM)
- Live and tested on the real site: 77 of 77 checks in Chrome (phone and computer size), 76 of 77 in Safari's engine (the one miss was keeping an added file for next time; changed since, not rechecked there). Not tried on a real iPhone.
- The take-home files (`assets/dinos/rex.glb`, `flyer.glb`, `trike.glb`, 14-16 MB each) open in Blender with every joint, piece and move.
- Weak spots we know: wing skin has one look for all armour levels; backgrounds are pictures, so you can't walk into them; far cliffs are too straight; robots don't bump into trees; no sound; one pilot for every robot.
- Waiting on Jaron: which look and which world feel right; Grok's clips and Claude chat's code version can be added with Dinosaur > Add a try.
- The site repo is about 4.9 GB packed, close to GitHub's 5 GB advice. Each world picture that changes adds a few MB, so batch the changes.
