# Pyramid Globe
**Two separate pages (Jaron, 12/26):** version 1 at `/lab/pyramids/` is locked, bug fixes only. New things go in the second copy at `/lab/pyramids/explore/`. See "The second copy" at the bottom.

Live in the lab since Sat 12/26/2026, about 6:18 PM: https://heartbeatobservatory.com/lab/pyramids/ (noindex). When Jaron says it's ready it moves to `/pyramids/` with a forward from the lab address.

**Asked by Jaron 5:33 PM:** "Now I feel like I need a map of all the pyramids around the world. Google earth style lol". **5:41 PM (through Claude):** line patterns (closest, spiderweb, shapes, others of my own) and other ancient sites like Göbekli Tepe.

## What it is
- 309 pyramids + 8 natural or argued ones + 79 other ancient places, on an Earth you can zoom to the ground. Real positions, real ground, 206 true outlines.
- Fly there, stand there and walk (you can climb them), see it when it was new, a time slider, nine line patterns, a chance test.
- `site/lab/pyramids/js/`: `globe.js` satellite squares and heights, `models.js` every pyramid from its numbers, `trees.js`, `marks.js` dots and names, `view.js` camera, `patterns.js` only math, `arcs.js` lines, `main.js` the page.

## Change it
- Words, sizes, dates: `build/table.py` (pyramids) and `build/old.py` (other places), then `python build/data.py`.
- See it: `node build/serve.mjs` (port 8803). Test: `node build/test.mjs chromium|webkit <address>` through `heavy.sh`. Pictures: `build/look.mjs`, `build/many.mjs`. Live: `bash build/push.sh "what changed"`.

## Sources (all free, all in the page's credits)
NASA Blue Marble (public domain), Sentinel-2 cloudless 2016 by EOX (CC BY 4.0; only the 2016 one allows business use), Terrain Tiles on AWS, REMA (CC BY 4.0), OpenStreetMap (ODbL, so `data.json` is not CC0), Wikidata (CC0), facts checked against Wikipedia. The satellite squares and heights load from those places while you look. If one is down, the plain Earth still shows.

## The ring from the X post (`build/ring_facts.mjs`)
Measured on the Earth's real shape: Great Pyramid 13,708 km, Yonaguni 13,711, Mount Shasta 13,703. True. "Azores Plateau" is an area: a pin in its middle is about 145 km off. From 20,000 random middles with our 270 places, 1 in 12 has a ring through 4 or more places that are at least 500 km apart. With pyramids and natural ones only (194), 1 in 50. Nothing famous on our list sits on it in India; Sanchi is closest, 64 km off.

## Not there yet
- Not tried on a real iPhone. No sound.
- Close to the ground the satellite picture is soft (10 metres per dot). Trees are ours, placed where the picture is green.
- Steps, stairs and temples are our drawing of each kind, not surveys.
- The pyramids go into the mall (P-0240) when it leaves the lab.
- Ideas: go inside the Great Pyramid (Jaron 10/6: wants to see the bottom himself), the Sphinx, more of Sudan, other people's lists.

## The second copy: Pyramid Globe 2
https://heartbeatobservatory.com/lab/pyramids/explore/ (noindex). Jaron, 12/26, in their ChatGPT chat: "I'm still trying to understand it so if other things were to be added, I wanna keep this version make a second copy and then experiment more additions with that and then have basically two separate things."

**Rules for it:** everything starts off, one experiment at a time, each says in a sentence or two what you're looking at, and closing it puts the Earth back exactly.

- **Inside the Great Pyramid** (`js/inside.js`): Petrie's 1880s measurements in inches. See it through the stone, or walk in by the old doorway or the tunnel visitors use. "Walk me to" takes the shortest way through the passages. No loading, nothing to download: all shapes. Its light is worked out once when it's built.
- **The ice age**: ice outlines every 2,500 years (Gowan 2021), smoothed between steps into one small picture (`img/ice.png`: red = how many hundreds of years ago the ice left, green = low land that isn't ocean). Sea level rounded from Lambeck 2014.
- **Drain the ocean**: sea floor heights from the same free tiles (ETOPO1). At real height; the shadows are stretched. The tiles stop at 85 degrees, so `js/pole.js` puts a round lid on each pole: real sea floor in the north (`img/pole.png`, made by `build/explore/pole.py` from NOAA CoastWatch's ETOPO1 copy), solid ground in the south.
- **Rewind the continents** (`js/drift.js`): 210 pieces of land moved along the paths from Mueller 2019, checked against GPlates (Giza at 100 million years: 2.24, 19.73, same as theirs).
- **Has moved** on each card: how far the ground carried a place since it was built (ITRF2020 and NNR-MORVEL56). Great Pyramid: about 430 feet northeast.

**Change it:** pages and code are in `site/lab/pyramids/explore/`. It reads version 1's `data.json` and pictures but has its own code. Data was made by `build/explore/` (margins.py, ice.py, plates.py, extra.py, run in one scratch folder; they fetch what they need). Test: `node build/test2.mjs chromium|webkit <address>` (45 checks), `node build/test.mjs` (the first globe's 33 also pass on it), `node build/walks.mjs <address>` (rides every route inside). Pictures: `build/inlook.sh`, `build/og2.mjs`. Live: `bash build/push2.sh "what changed"`; it stops if version 1 would change.

**Tried on Jaron's real iPhone 12/26, 11:17 PM:** rewind, ice age and drain all work ("Okay that's lowkey kinda crazy"). The inside of the pyramid hasn't been reported yet.

**Not there yet:** no sound. The rubble, rough tunnel and lamps are our drawing. The big empty space is a rough guess at shape and spot. Sea level is one number for the whole Earth, so coasts near the old ice are off. Rewinding is a best guess that gets looser the further back you go.

**Ideas waiting:** write down a guess before adding places, then test it (Vex); when were chosen places most lined up (they drift about an inch a year, so 5 miles takes hundreds of thousands of years); a trip planner; old rivers; the Sphinx.

## The robot ride (12/27, Jaron: "Only add what's confirmed")
- `explore/js/finds.js`: the south shaft of the Queen's Chamber at its measured size (1.96 m level, then 39.6078 degrees, 63.6 m to the stone, stone 60 mm, space 190 x 230 x 230 mm), the drilled hole, two copper pins, red floor marks, and the ride. The shaft is part of the walkable inside, so you can also peek into it from the room.
- Start it from Explore > Inside the Great Pyramid > The little door > Ride up with the robot, or stand in the Queen's Chamber and tap Ride with the robot.
- Honest labels: the shapes of the red signs and the upper north shaft are our drawing (it says so on the page). The 2025 radar claim under Khafre's pyramid is NOT in, on Jaron's word.
- `node build/ride.mjs <address> [chromium|webkit] [wide]` rides it and takes pictures; `python build/ridesheet.py [w]` puts them on one sheet.
