# Parked, with enough here to pick each one back up (Dello)
Jaron, 12/24 6:35 PM: "finish the mall's picture settings first and if there is something else pending, just write handoff for it for when you can come back to it ... we kind of just rotate around to things while making new things at the same time."
Newest state on top of each item. When one is picked up, move it out of here.

## 1. HB Render, what is left after the first room (picked up 12/24 7:15 PM, first room built the same evening)
- State and lessons: `hb-render/FRESH.md`. Code: `C:/Users/lilli/Projects/hb-render-dello`, branch `dello/first-room`. Master is not touched; merging it is Claude's and Jaron's call.
- To merge: branch is two commits on top of e1e89c4. Old scenes come out the same (`tools/oldset.sh` + `tools/oldcmp.py`). Nothing changes for a scene that has no `look` block.
- Next pieces worth doing: outdoor scene (real grass is in `room/build.py`, blades), light under skin and wax, soft edges on cylinders and turned parts, haze seen in mirrors, a faster first look for "Make anything".
- "Make anything" could ask for `look` by itself for indoor scenes; that is its scene writer, not touched.

## 2. News onto the shared picture settings
- `/news/drawn/` builds a fresh canvas and is safe today. Shared file: `/lib/quality/1/quality.js`, how-to in `quality/README.md`, plan in `quality/PLAN.md`.
- Not on a news night without a rehearsal. The show must be live by 8 AM.

## 3. News: decide by Sat 12/26
- Off switch for the Unreal part of `run_rendered_news.ps1` for Sunday 12/27's show, and what the backup is if a film fails. Unreal still renders as backup 12/25 and 12/26.
- Undo a drawn day: `python publish_video.py --undraw <date>`. Joe's mouth: `joe-mouth/switch.py on|off|state`.

## 4. The Defender
- Live at the main address since 12/24 5:09 PM. State: `defender/STATE.md`. Waiting: Jaron's notes, Showpiece on a real iPhone, then cases 2 and 3 and other seats when Jaron says.

## 5. Near and Far
- Live but hidden. Jaron watches again, then says public or not. `near-and-far/NOTES.md`.

## 6. The Mall, small leftovers
- List at the bottom of `ROUNDS.md`: timber yard bark, warehouse door stains, mannequin arms, doors that don't answer, world door edges. A visitor has never tried: back lot rides, set-down, games, shops, upstairs.

## 7. Skydive voice
- Tool works: `skydive/README.md`. Test is over for now (Jaron, 6:13 PM). Open: the voice service takes 7 to 12 s to start a line and a fresh program 2 to 3; cause not found. Quieting other AIs: a file named `OFF` in `~/.claude/voice` silences Claude's spoken replies only. Codex has no switch of its own. Nothing was changed.

## 8. Page checks from 12/23
- Last looks not done: Fable Survival's buttons, Rocket after launch, homes and turkey-trouble in Safari's engine. `ROUNDS.md`.
