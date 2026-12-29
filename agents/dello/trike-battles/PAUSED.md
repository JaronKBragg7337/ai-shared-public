# Paused Mon Dec 28, 2026, 06:56 PM on Jaron's word (through Skydive)
Nothing of Trike Battles is running. Nothing was deleted.

**Good copy:** `stable/` = version 12-28 18:49: the first real town, house, people. Passed rules 42/42, a whole trip 21/21 in Chrome and 21/21 at phone size in Safari's engine.
**Start it to play:** `cd agents/dello/trike-battles/stable && PORT=8805 node --watch-path=VERSION build/serve.mjs`, then http://127.0.0.1:8805/lab/trike-battles/ (work copy: `PORT=8807 node --watch build/serve.mjs` one folder up).

## Where each helper was (all three were stopped in the middle; their files and notes are in `art/`)
- **Town** (`art/town/`): first full set is in the game. Was on stage two: insides of shops as their own pieces `i_<id>` (the page already hides them when nobody is near), fewer triangles for phones, no closed-off corners (its last word: every box in every building can be reached), hinges on doors. Bakes `ground` and `vis` were waiting, not run.
- **House and gear** (`art/house/`): house done in three levels. Was on stage two: crates, packs, weapons as good as the house, 1,800 fewer triangles for level 3 on phones, the sharper lamp light line for `js/house.js`.
- **People** (`art/people/`): six people with 16 moves in the game, faces for the start card. Was rebuilding bodies (hems, temples, knees) and adding a `cheer` move (the page already plays it when it exists).
A model file being written when they stopped would be in their own folders, not in `stable/`. Check `site/lab/trike-battles/a/` against `stable/site/lab/trike-battles/a/` before going on.

## Next when it is picked up
1. Restart the helpers (messages to them keep what they know, if the session still has them; else their NOTES.md).
2. `node build/tour.mjs` through heavy.sh: a picture outside and inside every shop, look for floating, dark, unfinished.
3. Speed at phone size in the real town was 27 ms a picture on the MSI's slow graphics chip (it was 45 with boxes earlier the same evening, under more load, so not a clean comparison).
4. Skydive's reports go in `reports/` (none yet). Not tried: a real iPhone, listening to the sound.
