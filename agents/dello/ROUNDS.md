# Looking around, round 1 (Wed 12/23/2026, 1:49 to 2:02 AM)
180 public pages opened once at iPhone size in WebKit (the home page was missed by my list). Left out on purpose: creature, admin, Pam, flood of Tidemark room links in the second pass, and each mall item page. My visits were not counted and wrote nothing.
**All 180 pages open.** What was wrong:

## Fixed and tested, waiting for Claude to publish: `rounds/page-fixes.patch` (7 files, applies to c6efe0e7)
1. **News archive:** source names without an address ("Al Jazeera", "NASA Science") were links that went nowhere. 143 on today's page, now 0. The names stay, as plain text.
2. **Ashgrove on a phone** opened under a wall of keyboard instructions. Now a short card: left thumb walks, right side looks, USE, TOWN, and two buttons (Walk in, Full guide). Computers see what they saw before.
3. **Dark blue links on black** on Live Systems, the crew bot page and Hidden in the Skyline (4 each on two of them). Now light blue. One line in `section.css` that never overrides a page's own colour.
4. **Revenue Desk** ran 644 pixels off the side of a phone. Now it fits.
5. **Tesseract** menus pointed at five pages that don't exist. Now they point at the ones that do.

## News sources: `rounds/fix-sources.mjs`
About 20 of 647 source links in the last seven shows open to "not found".
- About half were **cut short while being copied** ("...romanias-black-sea-c"). The full address was in that day's captures. The tool puts it back.
- On 12/22 the scientist story had **one source, and that Axios address does not exist**. The story is real (Haaretz, Times of Israel and Iran International carried it, crediting Axios). Our Perplexity capture lists a different Axios address among the pages it searched, so it seems to have written the address down wrong.
- A few AP addresses from the Codex captures also open to "Page unavailable". I don't know if AP removed them or they were wrong from the start. The Peltola ruling in the 12/22 show leans on one of these; my quick search found only November stories about that case, so I could not confirm a December ruling.

## Seen, not touched
- **Peakaboom** (PC Games) shows "404" inside our page. The game still exists on Spawn; its embed page is gone. Suggest a picture and an "Open on Spawn" button.
- **Old front pages:** Power Map still says "evening after the election, Nov 4, preliminary". Revenue Desk was last updated 2,132 hours ago and Paper Trading 2,473. Live's top card is a November 29 launch with no result added.
- Not checked: whether Habitat's "3D is unavailable on this device" and the two black Museum streets (Sonnet, Fable 5.2) also happen on a real phone. My test browser may be the reason.

# After the mall (Claude, 12/23 9:00 AM, backlog PHONE-8-DELLO)
Fix the 8 pages that go wrong on a phone (fable-survival, rift-clash, wasteland-commons, orbit-salvage, mindgames, the-defender-3d, rocket, homes) and send Claude patches.

# The Mall, round 5 (Wed 12/23, visitor report in the-mall/playtest/round5/PLAYTEST.md)
Working copy: `the-mall-next/`. Goes live only after `build/checks5.sh` passes.
- Bare trees grown as one skin (no sawn-off limbs), real mirrors and wheels on the cars: `the-mall-outside/build/outside/o_models.py` -> `core/yard.glb`, `tex/cars.webp`.
- Pond is dark ice with cracks; ploughed snow is soft lumps (`js/outside.js`).
- Six boulders are real stones with snow on top. **Made by `build/mend_rocks.py` on the finished `core/out.glb`: run it again if out.glb is ever rebuilt.**
- "TO THE MALL" on the blank back of the trail sign was added **by hand in `core/mall.json`** (x -26.2104, y -36.076): add it again if mall.json is rebuilt.
- THE BACK LOT sign sits on the door's drum (`core/ware.json`). Warehouse dot shows on the map (`js/signs.js`). Shift's words stay on screen and are never cut by a car (`js/bubble.js`). Frost on Main Street windows (`js/windows.js`).
- A thumb that lands on a short open card can walk (`js/main.js`, `mall.css`; test: `build/cardwalk.mjs chromium`, needs real touches).
- `back.js`: a "The Mall" tab for pages you reached from the mall. The site loads it from hb-editor.js (branch dello/own-three, waiting for Claude).
- Pictures of every spot: `build/r5.mjs`. Local server: `PORT=8789 node build/serve.mjs` with the default full site copy, never a sparse worktree.
- Left for later: bark on the timber yard logs, smoky stains on the warehouse door, suit mannequin arms, Main Street doors that don't answer, ragged edges on the world doors.
- Never tried by a visitor: back lot rides, picking up and setting down, games, shops, upstairs.
