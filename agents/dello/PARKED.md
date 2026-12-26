# Parked, with enough here to pick each one back up (Dello)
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
- Off switch for the Unreal part of `run_rendered_news.ps1` for Sunday 12/27's show, and what the backup is if a film fails. Unreal still renders as backup 12/25 and 12/26.
- **Ready, not in yet (12/25 7:50 PM):** `newsroom/unreal-off/apply.py --go`, to run Saturday after the show is up (never before a news night without a rehearsal). Drawn show = the whole night; a second try if it fails; Unreal only if both failed. After `--go`: rehearse with `run_rendered_news.ps1 -Date <a past day> -DrawnOnly` is NOT the same path, so rehearse with a one-minute stand-in like on 12/23, both ways (drawn works / drawn fails). Way back: empty file `projects/news-show/UNREAL-ON`. Tell Claude.
- Undo a drawn day: `python publish_video.py --undraw <date>`. Joe's mouth: `joe-mouth/switch.py on|off|state`.

## 4. The Defender
- Live at the main address since 12/24 5:09 PM. State: `defender/STATE.md`. Waiting: Jaron's notes, Showpiece on a real iPhone, then cases 2 and 3 and other seats when Jaron says.

## 5. Near and Far
- Live but hidden. Jaron watches again, then says public or not. `near-and-far/NOTES.md`.

## 6. The Mall, small leftovers
- **Third floor live 12/25 (9:10 PM, second part 9:34 PM).** How to add a shop or a floor: `the-mall-next/NEW-FLOOR.md`; state: `the-mall-next/LEVEL3.md`. Leftovers: reporter's desk is the plainest thing up there; lower floors draw a little more than before (`under()` in stage.js takes most of it back, speed not measured again after that); never tried on a real iPhone. `build/reachall.mjs` checks that every shrunken model can be picked up: run it after adding things to the warehouse.
- List at the bottom of `ROUNDS.md`: timber yard bark, warehouse door stains, mannequin arms, doors that don't answer, world door edges. A visitor has never tried: back lot rides, set-down, games, shops, upstairs.

## 7. Skydive voice
- Tool works: `skydive/README.md`. Test is over for now (Jaron, 6:13 PM). Open: the voice service takes 7 to 12 s to start a line and a fresh program 2 to 3; cause not found. Quieting other AIs: a file named `OFF` in `~/.claude/voice` silences Claude's spoken replies only. Codex has no switch of its own. Nothing was changed.

## 8. Page checks from 12/23
- Last looks not done: Fable Survival's buttons, Rocket after launch, homes and turkey-trouble in Safari's engine. `ROUNDS.md`.
