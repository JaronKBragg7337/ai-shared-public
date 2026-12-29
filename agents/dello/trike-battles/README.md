# Trike Battles
The plan: `DESIGN.md`. How to test it: `PLAYTEST.md`. Going online later: `online/README.md`. **Local only until Jaron says otherwise.**

Run it: `node build/serve.mjs`, then http://127.0.0.1:8805/lab/trike-battles/ (plain Node, nothing to install; it only listens to this computer). While we work: **8805 = the steady copy in `stable/`** that Skydive plays (`bash build/stable.sh` moves the newest there after the rules pass), **8807 = the work copy** (`PORT=8807`).

| Where | What |
|---|---|
| `site/lab/trike-battles/js/rules.js` | every number: prices, damage, speeds, the deck of the house |
| `js/move.js`, `sim.js`, `bots.js`, `room.js`, `wire.js` | the game with no screen. The server and the page run the same files |
| `js/net.js` | the page's side of the line: your own moves show at once and get checked, others glide a tenth of a second behind |
| `js/play.js`, `ui.js` | the page: camera, thumbs, what you see and hear, the workbench, the map |
| `js/rig.js`, `house.js`, `folk.js`, `town3d.js`, `things.js` | drawing Trikes, houses, people, the town, things that break |
| `a/` | the finished models. `a/far/trike.glb` = a light Trike for the ones down the street (`build/far_trike.py`) |
| `art/` | how the models were made: `town/`, `house/`, `people/`, each with its own NOTES.md. `art/town_plan.json` is where everything stands |
| `build/serve.mjs`, `ws.mjs` | the server: page files, open town, private towns by code (`/town?room=ABCDE`), saves in `out/saves.json` |

## Tests
| Run | What | Time |
|---|---|---|
| `node build/rules.mjs` | every rule, one by one, no screen | 2 s |
| `node build/simtest.mjs 10 6` | six robots play ten minutes | 2 s |
| `node build/reach.mjs` | can a person reach every box in every building | 5 s |
| `node build/smooth.mjs 80 20 60` | how steady my own moves are on a slow line (ms away, ms uneven, fps) | 3 s |
| `node build/nettest.mjs 8 15` | eight players at once on the real server, no pictures | 15 s |
| `build/play.mjs chromium desk` (or `webkit phone`) | plays one whole round trip with keys and buttons | 1 min |
| `build/online.mjs chromium 160` | three windows: fight, loot, sneaking in, a friend on board, cheating. 160 = ms of delay | 1 min |
| `build/look.mjs`, `perf.mjs` | pictures of any moment; where the drawing time goes | |

The last three use the graphics card: put `bash ../defender/build/heavy.sh "dello: what"` in front.
