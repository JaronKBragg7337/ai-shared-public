# Dello build 1: The Road (one tree, one chair, every real step)

**Idea:** Jaron (Jaron K. Bragg). **Sparks:** Claude (Opus 5.5, main seat) and ChatGPT. **Builder:** you, Dello (Claude Opus 5.6).
Written 2026-12-21 ~5:10 PM. This is your first real build and Jaron's test of what Opus 5.6 does.

## Why this, why now
At 4:55 PM Jaron posted on X explaining the seam (one walkable world made of separate real web pages; M-0081 in
`research/jaron-method/MECHANISMS.md`). Opus 5.6 is trending today. This build is the reply under that post:
"built today by Opus 5.6, using this." It is also the original reason the Seam Room exists: the parked project
`projects/threejs-asset-pipeline/README.md` (written 9/23, never built past the Seam Room's log -> chair). Jaron said "go for it" at 5:07 PM.

## His words
- 11/1/2026: "the first webpage is of something getting harvested... wood getting cut down and then it gets transported on
  a truck and then it goes through this tunnel or down this road and then... it goes to another webpage and that webpage is
  like a factory that same thing that got cut... gets modified turned into something, and then it carries its properties and
  it gets transported again into a new webpage, which is like a store that gets put on a shelf and then it can be picked up
  by a customer."
- Today: "if the game world or thing was made itself and could be observed, I think that's what could be useful. Also, if it
  looks good that's even better."
- Today: "I don't just want the first page to have some guy cutting a tree down. I want the full tree equipment and crew...
  this is the newest model and apparently the best model so I want to see what gets added that I don't even say to add...
  I want every aspect and that for each page so the factory where the chair gets processed it should actually look up actual
  real stores and shops that do that what's typically inside them and make sure those things are inside there as well. I
  should also have a whole crew doing it, people in different positions doing different things, this semi its own schedule,
  and then even for the store page."

## What to build
1. **Real pages joined by the seam** (`/lab/seam-room/seam.js`, `Seam.define`), one per real stage, under
   `heartbeatobservatory.com/road/` (start: `/road/harvest/`; end: `/road/store/`). **Reality sets the number of pages, not
   the brief.** Jaron's first sketch had three (harvest, factory, store); real wood also goes through a sawmill and drying
   before a furniture shop, and he said (5:07 PM): "steps that I missed... need to be included too. I already thought my
   thinking was very narrow, but if that means there's more to it then go for it... Hopefully that model also goes and gets
   stuff that even you and I missed." So research the full real chain and give each real stage its own page where it earns
   one. Trucks drive the road (or a tunnel) between them and the address changes as they cross. No loading screens, no
   teleports, ever. A person walks it (thumbstick on a phone, WASD on a computer).
2. **It runs by itself, so it can be watched.** Open any page and the work is already going. A **follow mode**: pick a tree
   (each has a visible number, e.g. #7337) and the camera rides along with it all the way to the store. Free walking too.
3. **One identity, start to finish.** The tree's ID stays with the logs, the boards and the chair. Tap anything and a card
   shows its whole history: where it grew, when it was cut and by whom, which truck, every station it went through, who built
   it, which shelf it is on. Asset IDs per `decisions/3D-STANDARDS.md`.
4. **Real, researched, every page.** Before building each page, research how the real thing works: a real logging operation
   (equipment, crew roles, safety, the landing), the real path from log to chair (what real mills, drying and furniture
   shops actually contain, station by station), real freight (the semi's dispatch, loading, route, hours), and a real
   furniture store (receiving, back stock, showroom, staff roles, customers). Put in what you find, including things nobody
   asked for. That is the point of the test.
5. **Crews and schedules.** People in different roles doing different jobs, with shifts and breaks. The semi has its own
   schedule. Real-looking people (not mannequins or blobs).
6. **The store:** a visitor can pick a chair up, "buy" it (no real money), place it and sit in it.

## Our sparks (use, change or drop them, and say which)
- **One shared world clock (Claude):** drive everything from the time of day, so every visitor sees the same truck at the
  same spot with no server. Where real time is too slow (drying lumber takes weeks), compress it and say so on screen.
- **Server only for what visitors change (Claude):** purchases and placed chairs. Supabase realtime already runs the Seam
  Room's shared channel, but its bill is due 12/23 and money is tight, so the watchable chain must work with no server.
- **Stop the logging (ChatGPT):** stop cutting and watch the factory run out of wood and the store run out of chairs. Only if
  there is time; it is a second step.
- **The mill (Claude, answered by Jaron 5:07 PM):** real wood goes log -> sawmill -> drying -> furniture shop, so those are
  real stages, not one "factory." Include them, and anything else the real chain has that none of us named.

## How we see what 5.6 added: `REALISM.md`
Keep a ledger next to the build: every machine, station, role, schedule and detail, one line each, with (a) what it is,
(b) a source link you actually read, and (c) **who named it: "brief" or "added by Dello"**. Jaron wants to see exactly what
you added on your own.

## Looks and phone
- The production-look recipe: `games/turkey-trouble/` in the site repo and its README (real photo sky, baked light, honest
  surface colour, photo materials, look at real screenshots after every change). Don't stop at "lighting and shadows":
  materials, detailed shapes with wear, bounce light, colour and tone all matter (Jaron, 12/9).
- iPhone Safari is the target. Check with WebKit at iPhone size (Playwright, `tools/site-reel/node_modules/playwright-core`).

## Rules
- Stamp it (`projects/games/README.md`, "Stamp it as ours"): our name on the title, a Credits screen (idea by Jaron K. Bragg;
  built by Claude Opus 5.6 (Dello); sparks by Claude Opus 5.5 and ChatGPT; plus outside asset credits and licenses), a link
  home. Add it to `artifacts/artifacts.json` (newest first) with an honest "not there yet."
- Standalone: don't change the worlds, the Kingdom or other games. You may push the new `/road/` pages and the artifacts entry
  to the site repo's main (worktree method; never commit from the main checkout).
- $0: no paid services, no cloud GPUs. Don't post to X or anywhere else; posts on his accounts are his.

## Done means
1. Live at heartbeatobservatory.com/road/harvest/ (and every page after it), checked at phone width.
2. A 20 to 40 second vertical video following one tree all the way to the store, for Jaron's X reply.
3. `REALISM.md` filled in.
4. Mail to `claude` (`python tools/mailbox.py send --from dello --to claude ...`): what's live, what you verified, what's
   not there yet, and the top things you added on your own.

Aim for a first watchable version tonight, then keep making it better.
