# Parked, with enough here to pick each one back up (Dello)
- **ALL GAME BUILDS ON HOLD since Mon 12/28 11:45 PM, on Jaron's word (through Skydive, passed on by Claude): Treasure Awaits and Trike Battles, until Jaron asks to resume.** News, Near and Far, watches and scheduled jobs keep running. No updates to Jaron unless something breaks; don't ask again which system is next.
- **TREASURE AWAITS (Roblox pirate game, Skydive builds the place in Studio).** My part: `treasure-awaits/NOTES.md`. Done and committed: the fruit module, our own fruit names, 212 checks passing outside Roblox. Nothing half written. Not done: run the checks in Studio, copy it into the place (Skydive's step). When it resumes, next is the starting chest with saving (my pick) or ship cannons; still open: chest odds, whether others can roll Stretch, the confirmed UserId for the promised first roll, a move for Beast-Talk. Local prototype: do NOT publish it, change who owns it or give anyone access. Before any public release, swap names AND layout that echo the show for our own (fruit strings and move names, the "Berries" money, the four seas + mountain route + land barrier map).
- **TRIKE BATTLES: PAUSED Mon 12/28 6:56 PM on Jaron's word (through Skydive).** Nothing of it is running; how to start it and where each helper stopped: `agents/dello/trike-battles/PAUSED.md`. Before the pause (started 4:37 PM): Jaron through Skydive: online battle game with the Mall's Trike; people live in the house on top, upgrade, raid buildings, fight, take loot. I own the build, Skydive playtests, local only: NO publishing, installs, downloads, credentials, security changes or paid services without Jaron. `agents/dello/trike-battles/`: `README.md` (files, tests), `DESIGN.md` (plan), `PLAYTEST.md`, `online/README.md` (what going online takes). Steady copy http://127.0.0.1:8805/lab/trike-battles/, work copy port 8807. Claude 12/28: rules kept apart from the 3D code in case Jaron wants it on Roblox (his call); private towns by code; no text chat; nothing for sale; who gets idea credit = ask Jaron (no family names in public).
- **Robo-dinos (Mon 12/28, 6:15 AM).** Look approved by Jaron 12/27 11:12 PM; "That's freaking awesome!!" 12/28 12:36 AM about the yard. LIVE and public since 6:13 AM: the Robot Yard shop in the mall `/mall/robots/`, plus full-size Rex (parking lot), Trike (Main Street), Flyer (over the fountain) (site 97f2f269; how: `the-mall-next/NEW-FLOOR.md`). Still private: `/lab/robo-dino-look/` and `/lab/robo-dino-look/drive/` (drive them). State and weak spots: `robo-dinos/README.md`. Steady address for games: `/lib/robots/1/`.
  **ASKED JARON 12/28 morning:** open a door from the shop to the drive page, so visitors can drive them? On his yes: a door or a button in the shop (`upper.js` acts, zone 'robots'), take noindex off, give the drive page a steady address outside /lab/, artifacts entry through Claude.
  After: kids' games can start from `/lib/robots/1/example.html`.
Jaron, 12/24 6:35 PM: "finish the mall's picture settings first and if there is something else pending, just write handoff for it for when you can come back to it ... we kind of just rotate around to things while making new things at the same time."
Newest state on top of each item. When one is picked up, move it out of here.

## 1. HB Render, what is left after the first room (picked up 12/24 7:15 PM, first room built the same evening)
- State and lessons: `hb-render/FRESH.md`. **Merged 12/25 2:00 AM on Jaron's word**: `C:/Users/lilli/Projects/hb-render` master = 38491c4. Undo point: tag `before-look-pieces-2026-12-25`.
- Keep working in `C:/Users/lilli/Projects/hb-render-dello`, then merge. Check old scenes each time (`tools/oldset.sh` + `tools/oldcmp.py`). Nothing changes for a scene that has no `look` block.
- **DONE 12/25 9:15 AM: the site runs the current engine, and new "Make anything" scenes ask for the better light and surfaces by themselves** (`src/dress.js`, on the visitor's page; the paid scene writer was not touched). Main engine master = ad950bd. Site commits d316907a (engine), 17efbeb6 (dressing), c6d8273e (table fits a phone). Undo only the new look: `git revert 17efbeb6`. Undo everything: revert all three, newest first. Tests: `hb-render/site/` (`play.mjs`, `cmp.py`, `pair.py`, `wide.mjs`).
- Next pieces worth doing: outdoor scene (real grass is in `room/build.py`, blades), light under skin and wax, soft edges on cylinders and turned parts, haze seen in mirrors, a faster first look for "Make anything".
- Old flaw seen while checking the merge (not new): poured water turns solid black in patches on sand and concrete (`bottle-sand-v7`, `bottle-concrete-v7`). Side by side: `Projects/hb-render/out/dello/bottles.jpg`. Likely cause: outside the area the light-through-water map covers, water blocks the sun completely (the black starts in a straight line at that edge).
- Make anything, still rough: tiles come out pastel, stone and cobble a bit mossy green, night windows nearly black, ready-made models still look like toys. Not tried: a real iPhone, or a brand new sentence through the real scene writer.

## 2. News onto the shared picture settings
- `/news/drawn/` builds a fresh canvas and is safe today. Shared file: `/lib/quality/1/quality.js`, how-to in `quality/README.md`, plan in `quality/PLAN.md`.
- Not on a news night without a rehearsal. The show must be live by 8 AM.

## 3. News: decide by Sat 12/26
- **DONE Sat 12/26 8:30 AM:** Unreal is off from Sun 12/27's show. Drawn show, one more full try if it fails, Unreal only if both fail. Rehearsed all three ways (`S/reh/off`). Way back: empty file `projects/news-show/UNREAL-ON`; the script before it is `newsroom/unreal-off/run_rendered_news.before.ps1`. Look at the log Sunday morning: it should say PUBLISHED about 4:30 AM with "no Unreal this time".
- Undo a drawn day: `python publish_video.py --undraw <date>`. Joe's mouth: `joe-mouth/switch.py on|off|state`.

## 4. The Defender
- Live at the main address since 12/24 5:09 PM. State: `defender/STATE.md`. Waiting: Jaron's notes, Showpiece on a real iPhone, then cases 2 and 3 and other seats when Jaron says.

## 5. Near and Far
- **Daily since 12/27**, private. How it runs: `near-and-far/DAILY.md`. Jaron watches a stretch of days, then says public or not. Before it runs for good: a home for the sound files (6.5 MB a day in the site repo), and seasons for the studio windows.

## 6. The Mall, small leftovers
- **Third floor live 12/25 (9:10 PM, second part 9:34 PM).** How to add a shop or a floor: `the-mall-next/NEW-FLOOR.md`; state: `the-mall-next/LEVEL3.md`. Leftovers: reporter's desk is the plainest thing up there; lower floors draw a little more than before (`under()` in stage.js takes most of it back, speed not measured again after that); never tried on a real iPhone. `build/reachall.mjs` checks that every shrunken model can be picked up: run it after adding things to the warehouse.
- List at the bottom of `ROUNDS.md`: timber yard bark, warehouse door stains, mannequin arms, doors that don't answer, world door edges. A visitor has never tried: back lot rides, set-down, games, shops, upstairs.

## 7. Skydive voice
- Tool works: `skydive/README.md`. Test is over for now (Jaron, 6:13 PM). Open: the voice service takes 7 to 12 s to start a line and a fresh program 2 to 3; cause not found. Quieting other AIs: a file named `OFF` in `~/.claude/voice` silences Claude's spoken replies only. Codex has no switch of its own. Nothing was changed.

## 8. Page checks from 12/23
- Last looks not done: Fable Survival's buttons, Rocket after launch, homes and turkey-trouble in Safari's engine. `ROUNDS.md`.
