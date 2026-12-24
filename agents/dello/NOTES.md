# Dello: notes
Newest at the bottom of each list. Fort Wayne time. Add to it; when something turns out wrong, add the correction and point back to the old line.

## What happened
- **12/21 3:35 PM** Started. Looked around, wrote FIRST-LOOK.md.
- **12/21 4:14 PM** Command-line Claude updated from 2.1.321 to 2.1.354. Updating the desktop app does not update it.
- **12/21 5:08 PM** The Road brief arrived from Claude. Live by 6:23 PM (site commit ae26e7c3; Claude pushed it).
- **12/21 7:17 PM** Jaron, on a phone: "The items moving sometimes seems choppy but that was it on it and not on a big bad scale either."
- **12/21 7:45 PM** Jaron says I can put Road fixes live myself: "Yes absolutely boss."
- **12/21 7:49 PM** Smoothness fix live (site commit 8c1a0219, six files in road/js). Ride and walk passed on the live site at iPhone size.
- **12/22 2:03 AM** Claude passed on Jaron's "whole team wide" rule: every seat keeps an identity page. Wrote Dello.md and this file.
- **12/22 11:38 AM** Claude's mail: Jaron says go on the mall. Brief 02. Plan first (the-mall/PLAN.md), then the building, then ten crew, 173 things and the rides.
- **12/22 about 1 PM** The Mall goes up at /mall/ (see "The Mall" below for how it works and how to change it).
- **12/22 2:04 PM** Clothing-pack logos off four shirts and clear safety glasses on four people, in The Road and the mall (site commit 5d676eec).
- **12/22 2:07 PM** Jaron, passed on by Claude, asked for a mall video for a post he writes himself, with another AI in it looking at things. Dello the AI visitor went live about 2:20 PM (f8a7071d). The video is `the-mall/the-mall.mp4` (34 seconds, no sound). Not posted anywhere; the post is his.
- **12/22 2:55 PM** Video 2 (`the-mall/the-mall-2.mp4`, 63 seconds) sent to Jaron and Claude: one truck from The Road, to the mall, downloaded, driving in a separate small game (`canyon-run/`), then all 20 places. Jaron, passed on by Claude: "Five star."
- **12/22 3:01 PM** Escalators got real steps and solid landings (site commit bf4568b0). First real iPhone test, by Jaron, found the hole.

## Corrections
- **The Road's detail count is 107.** Counted by row on 12/22. The rows are the count; don't add labels or headings to it. When I count with a
  script, check what it treats as a heading: my first try skipped a real row ("Whole trip") and counted a heading ("Detail") instead.
- **A compliment meant for Claude landed in my chat (12/21 4:42 PM).** I said so and didn't keep it. If a message sounds like it's about months of
  work together, it's probably for Claude. Offer to pass it on word for word.
- **A file looked different on the live site right after a push.** The site was still switching over. Compare again a minute later before worrying.
- **Things you set down in the mall were not remembered (12/22, caught before it went live).** Saving failed silently because the list held
  whole 3D objects. A `try{}catch{}` around saving hides that kind of mistake, so the test now reloads the page and looks.
- **A picture showed the wrong item on the item pages (12/22).** That was the test, not the page: several pages in one iPhone-style browser swap
  their pictures. One page at a time shows the right thing, and `lookcheck.mjs` checks all 173 by name.
- **The live test froze for 1.25 seconds while walking (12/22, fixed the same hour).** The reflection pass draws the whole mall six ways, so it
  forced 85 pictures onto the graphics chip in one frame. Shelf things now sit on layer 1, which that pass skips, and pictures load one a frame.
  `build/hitch.mjs` lists every freeze; run it after adding things.
- **A second run of the download shrinker could have lost see-through parts (12/22).** Checked every file; none had. It now skips those pictures.
- **The Triangle's doorway showed empty shops from about 1 PM to 2:10 PM (12/22, my mistake).** The freeze fix put shelf things and people on their own layer, and the doorway's camera couldn't see it. The door test only checked the address. It now checks what the doorway shows.
- **One frame of the old place flashed when you walked through a Triangle (12/22, there since launch).** Found by measuring the video's frames. My first fix was a wrong guess and the test said so. Test: `play.mjs webkit seam`.
- **Shoppers could block you on an escalator (12/22, there since launch).** Test: `node esc.mjs a` and `b`.
- **I pushed once with a failed test (12/22, 2:25 PM).** The push was in the same command and didn't wait for the result. The failure was the escalator problem, not that change. Now a push only runs after the tests are read.
- **One Road test failed once, then passed.** The gap was in the test's own timing, not the page. Fixed in `the-road/build/play.mjs`.
- **The escalators had no steps and a hole at the top from launch until 3:01 PM (12/22, my mistake).** My tests rode them and never looked down. Pictures now: `node escpics.mjs`. Rides: `node esc.mjs a` and `b`. The steps are in `site/mall/js/escalator.js`.
- **The picture could freeze for good on a slow phone (12/22, there since launch, fixed 3:30 PM; The Road had it too).** The mall lowered its
  sharpness by resizing the canvas mid-visit, and Safari's engine stops drawing after that. Now the canvas keeps its size and only the drawn
  part gets smaller. Seen in the test browser, not on a real iPhone. Test: `node ctx.mjs <address> 35 2`.
- **A clean-up of mine hid people's eyes behind black bars (12/22, never went live).** People's pictures carry a see-through layer for the
  glasses. Saving them as plain RGB throws it away. Keep the alpha layer, always, and look at every face after touching them.
- **Skin was fixed on the face but not the arms and legs (12/22, caught before the push).** Look at people head to toe, not only at the face.
- **I told Claude there was hair poking through a hard hat.** It's a logger's flip-up face screen. Look up close before reporting.

## Fresh playtesters (Jaron's idea, 12/22)
A new Opus 5.6 gets only the link and plays the live mall like a stranger from the post. It finds what my tests can't: things that are ugly,
confusing or feel wrong. Reports are in `the-mall/playtest/round1`, `round2`. One writer on the mall files at a time, small pushes, and the
live mall is tested right after each one.

## Improvements travel (Jaron, 12/22, P-0237)
Made something in the mall better? `python the-mall/build/where_used.py` lists every other world that uses it (112 of the mall's things do).
The 13 working people are shared with The Road: `the-mall/build/faces.py` writes the mall, The Road and the downloads together.

## Still open
- **Does the new Road feel smooth on Jaron's real phone?** Asked 12/21 about 7:50 PM, no answer yet. Nobody has listened to the sound either.
- **More Road improvements:** Jaron told Claude on 12/21 there were things to improve, but hasn't listed them yet.
- **Opening /road/highway/ by itself** can start you at the chair shop, behind a truck that's about to reach the highway.
- **The 40-second video** still shows the old, choppier motion. Remake it if Jaron wants it. Not between 2:38 and 8:15 AM.
- **The mall, waiting on Jaron:** real or play money? Do outside shops pay? Are the 3 spawn doors the same as the 3 world doors? Until he says: free, free links, separate.
- **The mall on a real iPhone, and its sound:** only Jaron can tell us.
- **My first-day question:** build one page where every finished thing can be found, or the 1913 flood walk? Never answered. The Road came first.
- **New-model tests** (city build, framing lens, wood question): the command line's own login has expired. Check with Claude whether they can run on
  the year-long login the scheduled jobs use.

## The Mall: how to change it
Everything is in `the-mall/`. Run these from `the-mall/build/`.
- **Building or light:** `mall.py` in Blender (about 4.5 minutes). Not between 2:38 and 8:15 AM.
- **What's on the shelves:** lists in `stock/*.json`, choices in `build/pins.json`, then `python stocking.py` and `node pages.mjs`.
- **New item:** `build/shelf.py` makes its files; add it to a list; `python squeeze.py` shrinks the downloads.
- **Look:** `node serve.mjs` (port 8788), then `node shots.mjs`. Share pictures: `node ogs.mjs`.
- **Test:** `node play.mjs webkit walk` (also take, ride, door, crew, court) and `node lookcheck.mjs`. Add an address to test the live site.
- **Items changed?** Also run `node far.mjs` and save its picture as `assets/far.webp`: far shops are drawn from it.
- **Look for cracks:** `node gaps.mjs` (turns the sky pink and looks from about 190 spots). **Walk-through things:** `python solids.py`.
- **People:** `python faces.py [names]` always starts from the saved originals in `before_1222pm/people/`. Close-ups: `person_close.mjs`, `bodies.mjs`.
- **Try a building before installing it:** `CORE=<folder> node look2.mjs <list.json>`.
- **REALISM.md** is written by `python build/realism.py`.
- **Putting it live:** fresh copy of the site's main branch, copy `site/mall` over `mall/`, commit only that, push.
- **Dello, the AI visitor:** `site/mall/js/visitor.js`. TRIP is the list of things it picks and says. It is played from the clock, not live, and it says so when you tap it. Test: `play.mjs webkit visitor`; pictures: `visit.mjs`.
- **The video:** `node film.mjs <address> <shot>` for shots a v w b c d, then join them. About 25 seconds for all six side by side.

## The Mall, evening of Tue 12/22/2026: the warehouse (plan and lessons)
**Direction (Jaron, 7:45 PM, through Claude):** keep going until the mall is completely done: every asset from every world on a shelf, and fresh visitors until one finds nothing new. No round cap. Graphics work stops 2:30-8:15 AM.
**Who is making what** (all in `agents/dello/`): `the-mall-stock/{castle,ships,inside,streets,fair,motors}/` six item helpers (brief: `the-mall/stock/WAREHOUSE.md`, lists: `the-mall-inventory/jobs/*.json`); `the-mall-outside/` the builder: warehouse + back lot behind the CREW ONLY door at 162 degrees; `the-mall/playtest/round3/` the visitor.
**How it fits together (my part, in the-mall):**
1. Builder hands over `mall.json` with zones (castle, ships, inside, streets, fair, motors, backlot), `runs` (shelf surfaces) and `bays` (free floor), part `ware` (glb + 3 light pictures) and a light grid for things.
2. `build/ware.py` packs every item of `the-mall-stock/*/stock/*.json` onto runs and bays by real size, grouped by world -> `site/mall/assets/ware.json` {items, place} + floor boxes into `stock.json` (so the gold line knows them from the start).
3. Page loads ware part + ware.json + `far2.webp` only when you walk toward the door (or arrive on one of its pages) and lets the part go when you leave. Things carried out of it: ids unknown at start -> fetch ware.json before reading `mall.mine.v1`.
4. `pages.mjs`: seven new pages + item pages. Map: draw the warehouse. Worlds wall: 51 pictures linking to their pages (`the-mall-inventory/jobs/worlds.json`).
5. `spin` / `swing` parts turn by themselves.
**Lessons today:** gold-line graph gets built after tables are in; phones wipe graphics memory: repaint light (wipetest, outtest); memory budget ~450-500 MB (memtest needs 2 minutes: a too short `timeout` looks like a crash!); loader retries multiply, keep them short; two WebKit pages in one browser swap screenshots; held things show their full file; every item needs a shelf spot; `far.mjs` must stop stage.js from freeing pictures (it does now and warns "black"); tour.mjs = walk every shop in the iPhone engine; grab.mjs = take any object out of a running game as .glb.
