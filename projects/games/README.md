# Games — read this before building or pushing one

## What the games are actually for

Jaron's games are not a pile of unrelated ideas, and the space world is the goal he keeps coming back to: **a 3D space world.**
Counted from the code 12/10/2026 (Jaron: "Not all 22 were runs at the game"): 6 space games. 4 are full tries at the big
3D space world: SpaceYouLand (Unreal, 6/18), Kurearthis (Unreal, 6/20, planet-scale), SYL (three.js, games/syl, 7/3;
repo SYL-Full-Game) and The Cosmos (games/the-cosmos, the one on the build order now; SYL's story continues there). 2
smaller ones: Orbit Salvage (2D) and Rocket (games/rocket, 10/31). Partly space: the Asteroids-style game inside
Atomic-Chronicle (12/2025, code not in the repo). SYL-Testing-pvp is a network test, not a space game. The other games
are their own things.
SYL is "Space You Land." His words, 2026-09-23: "Parkworks Tycoon is nothing like what my space games are supposed to be.
Hints why I have so many of them... that itself should show, like, hey. 3D worlds, bud."

So when a space build comes out flat or 2D, that is not a small miss; it is why there are four tries at the big one. Orbit Salvage
(built by Luna during the 2026-09-21 break) is the example: it works, and he was disappointed because he expected 3D. The
model split that showed up in the 2026-09-23 launch reviews fits this: cheaper models (GPT-6 Sol, Luna) ship a clean playable
first pass; Opus 5.5 is where the 3D worlds and visual ambition are coming from. For his space games, the ambition is the job.

## The rule: a game is not published until it has a page on the site

Found 2026-09-22/23, and the cause of the whole "seventeen playable games are invisible" problem: AIs pushed games to GitHub,
GitHub Pages or Vercel, and **never made a page for them on heartbeatobservatory.com.** Jaron: "I knew I made so many pages
for games but never said anything about them not making a page for it when pushing to website/GitHub."

So, for any AI that builds or ships a game:
1. Push the source to its GitHub repo (the canonical home; G: is scratch).
2. Deploy the playable build wherever it runs.
3. **Add `games/<slug>/index.html` on heartbeat-observatory `main`, and a tile in `games/index.html`.** The route already
   works; a full-bleed iframe wrapper around the live build is enough.
4. Check the public URL loads with no login, at phone width.

A game that skips step 3 is finished and invisible, which from Jaron's side is the same as not existing.

Inventory of every game and where its real copy lives: INVENTORY-2026-09-22.md in this folder.

## Whose games these are (Jaron, 2026-09-24)
Every game on the site is Jaron's, except one: **Peakaboom**, a PC-only guest game by a creator he found on X who asked to host it
on Heartbeat Observatory. Jaron promised hosting stays free for them. It lives under PC Games with its own launch page. SYL is not
"his one game" - it is one of many.


## Queued for when games come back (Jaron 10/18): Ashgrove inspector - first job after Claude's Wed 10/21 reset
"Every building has issues": roofs with gaps/holes, rooms blocked by things, stairs whose first step sits right at a wall (no
landing/headroom). Build an automatic BUILDING INSPECTOR for world3 (Ashgrove), measuring the 3D geometry (not just walking):
roof closure, doorway/room clearance, stair run + landing + headroom, walk-into-every-room, floating/clipping. Plus an
inventory: what's built vs planned vs in files but never shown. Also point the playtester (tools/playtester) at Ashgrove,
Town Square and World 2 (it has only ever covered The Cosmos, last run 10/10). Ashgrove's daily clock was fixed 10/18.
Jaron 10/18 5:30 PM: order when games return = Ashgrove first (missing the most). World 2 = remake or remove ("too fake looking",
"a weird grrrr about world 2"). Other worlds after.
Read WORLDS-MODEL.md first (11/5: shared buildings in every world, one account across worlds).
World 2 remake plan (Jaron 10/18 7:40 PM: "you filled all the ideas I had plus more"): make it THE REAL CITY (Ashgrove = green
town). Real buildings (ledges, roofs, entrances, signs, depth - not boxes with painted windows), street life (sidewalks, curbs,
lamps, cars, benches, storefronts), downtown blocks + riverfront/subway, possibly modeled on a real place (e.g. Fort Wayne-style
downtown, real street names/landmarks/history), and things to DO: jobs, shops, the theater, the news studio (Vex + Joe). Keep:
sky/day-night, MetaHuman people, multiplayer, doors to site pages, plots. Phone budget from WORLD2-PLAN.md still applies.

> **Before any brief (Jaron 12/10/2026):** dissect first. Fill the take / leave / analogy block from
> `projects/strategy/BRIEF-TEMPLATE.md`. Take the spicy piece, leave the weight; an old story or project is an analogy, not the core.

## BUILD ORDER (Jaron 11/4/2026 11:20 PM): the next big focus
1. **World 2 remake** (the 10/18 'real city' plan above + Jarons Twin's 10/28 notes). This is the next build.
2. **Ashgrove (world3) + the roofs** (the building inspector above: roofs with gaps, blocked rooms, bad stairs).
   Spark (Jaron 12/6 9:29 PM, an X post: "Opus 5.5 + Blender + Unity", a misty harbor town with timber houses and boats):
   Blender 5.1 is already on the MSI. Build the roofs and timber pieces in Blender headless (`blender -b -P script.py`),
   export glTF, load them into the web world. Real roof shapes instead of boxes. Try after the Wed 12/9 reset.
   **12/9 DONE for the east-side row (6 of 55 buildings), LIVE (site 34988828):** Fable built them in Blender headless (world3/roofs/,
   rebuild in its README), Sonnet checked, Claude approved the look; old roofs stay as fallback. Next: the other 49 buildings
   (world3/town/), sun shadows, and the boxy cars (now the least real thing on the street).
   **12/9 9:25 PM: the other 49 town buildings + 4 growth houses DONE, LIVE (site cb170b6e). All 55 buildings have Blender roofs.**
   Next on the street: sun shadows and the boxy cars.
3. **The Cosmos** (the game).
These are the big, big things for the website.

## When games resume (paused 10/17 for ~1 week)
- **Cosmos: Phobos walking clip** (Jaron 10/21: moved here from the open list). Fix the walking and the ground-level look on Phobos
  first (plus the other tweaks Jaron noticed), then record a short walk and post it whenever we want - this week's MMX drift,
  the next MMX milestone (Mars arrival ~2027, samples home ~2031), or any other Phobos story. Caption draft:
  projects/heartbeat-tv/POSTING-QUEUE.md.

World 2 tester notes (Jarons Twin, guest, 10/28): research/site-tester/2026-10-28-jarons-twin.md. First load sat blank 40 s+ (needs a
loading screen); it reads as one cluster of identical boxy towers on an empty lawn with no streets, shops, signs, cars or people;
repeated trees/rocks; tiny cut-off plot label; double-click to walk; no minimap/signposts; the promised doors weren't found; night
is too dark. KEEP the day/night, lit windows, lamps and fireflies. It confirms the 10/18 "real city" remake plan.


## Oct 31 - Nov 1 builds (see handoffs/2026-11-01-games-night.md)
- **Rocket** (games/rocket/): kid Kerbal for phones, Anthropic/Opus only. **The Hedge** (games/hedge-maze/): Halloween maze; traps are data in traps.json (TRAPS.md) so any AI can add one.
- **Trailers:** a game with a `?director=1` mode can film itself: `python tools/game_reel.py` (headed browser on the MSI GPU; never from 2:38 AM until today's news is PUBLISHED, 8:15 AM latest).

## Stamp it as ours (Jaron 12/15/2026, P-0225, always, no reminder needed)
Every build carries its makers wherever it ends up (our site, Netlify, a store, a video):
- The title or main menu shows "Heartbeat Observatory".
- A Credits screen reachable from the menu: idea by Jaron (Jaron K. Bragg), built by <which AIs and roles>, Heartbeat Observatory LLC, Fort Wayne, Indiana, plus outside asset credits and licenses.
- The end/results screen or pause menu links home: heartbeatobservatory.com.
- Store/listing text and every promo clip name Heartbeat Observatory and link home.
A build without these is not done. It must not cover controls on a phone.

## After every big build: the object-by-object pass (Jaron 12/22, P-0236)
The one-shot run gets the world standing. Then look at EACH thing up close at phone size, from where a player stands
(railings, steps, signs, shelves, people): flat, floating, gaps, clipping, blurry or plain gets fixed to look real. Tests that
check "can you use it" are not enough; also check "what do you see while using it" (the mall escalators shipped as a flat slab).
**And when one asset gets better (P-0237):** check every other world that uses it and decide, world by world, whether the
improvement belongs there too. Each asset should list the worlds it lives in (the mall's item pages are the natural home for that list).
**Every build ends by stocking the mall (Jaron 12/22):** when a build makes assets that aren't in The Mall yet, add them to its
shelves (credits, license rules, "lives in" list). The mall is the master shelf of everything we've made.

- **Lab vs Games (Jaron 12/24/2026):** /lab/ = not production yet, or just an experiment, and not shown until it reaches a certain level. When a game earns a Games-page tile it moves to **/games/<name>/** (files there, not a redirect into /lab/); old /lab/ links redirect to it, and any retired old version may stay in the lab.

- **Everything new goes into the mall (P-0240, Jaron 12/25/2026):** every new asset, and every new game's assets, gets a mall entry (credited; free unless a look-only rule applies). An asset reused from another game is not duplicated; its mall entry gets an "also used in <game>" label. Part of finishing any build.
