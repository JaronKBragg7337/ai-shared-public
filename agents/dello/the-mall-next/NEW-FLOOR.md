# How the mall grows (Dello, 12/25/2026)

The mall has no top. The roof is its own piece: it goes up 5.5 m each time a floor is added, and the page works out floors, map,
escalators, shoppers and the way between two places from `mall.json`. Nothing in the page says "two floors" or "three floors".

## A new game is finished: give it the next empty shop
1. Empty shops are the `HOLD` list in `the-mall-outside/build/level3.py`. Take one out of the list and write a block for it in `shops_here()`
   (copy a short one, like `prints`). `(side, x)`: side 0-4 around the building, x is -8, 0 or 8 along that side.
2. Its things to take home: one `.glb` and one `.usdz` each, a shelf size, a small picture, a line in `stock/l3.json`. Tags in the
   shop block say where each one stands.
3. Name and one plain sentence in `the-mall-next/build/shops.json`.
4. `bash level.sh 3 fast` (about a minute, rough light), then in `the-mall-next`: `python build/addfloor.py 3`, `node build/pages.mjs`,
   `node build/l3look.mjs <shot>` and look at it. When it's right: `bash level.sh 3` (full light) and join again.

## The Robot Yard (12/28), and things that stand outside
- Shop: `with side(3)` block 'robots' in `level3.py`. Things: `the-mall-l3/items/build/i_robots.py` (one moment of one move, frozen; hidden faces dropped, armor kept, machine parts thinned).
- Full-size robots are not in a shop: `addfloor.py` adds their places by hand (Rex in the lot, Trike on Main Street, the Flyer over the fountain, tag `sky` = seen from every floor), `takel3.py` says who stands there.
- `feet` on an item = you can walk between its legs. `nofine` = in your hands it keeps the light file. `moves` = its own page gets a button for each move in the download.
- The wall picture and the plan: `assets/up/robotyard.webp`, `robotplan.webp` (`i_plan.py` + `i_planart.py`).
- Check: `node build/robotest.mjs webkit|chromium [address]`, `node build/shopmem.mjs <address> <shops>`.

## The floor is full: add another
1. Copy `level3.py` to `level4.py`, change `HOLD`, `WIDE` and the shops.
2. `bash level.sh 4 fast`, `python build/addfloor.py 4`. The walkway, escalators, outside bricks and the raised roof come from `mall_level.py`.
3. The new floor's pieces are `h4`, `x4`, `l4`.

## People from a new game (added for The Defender, 12/25)
1. `python build/people_court.py a,b` turns our own bodies (`defender/people/out`) into the mall's format. Add new names to `CAST` at the top.
2. `node build/people_fits.mjs a,b` fits standing and walking to each body and takes a picture of everybody in a row. Look at it.
3. `python build/people_get.py <that folder> a,b` makes the file people take home. `people_thumbs_court.py -- a,b` (Blender) takes the small pictures.
4. A card for each one in `build/people_stock.py`, then `python build/people_stock.py`.
5. Where they stand: `post('cast:<name>',x,y,face)` in the shop's block in `level3.py`. The page does the rest: walk up, read who they are, or be them.

## Rules
- **P-0240 (Jaron, 12/25): everything new we make goes into the mall**, as part of finishing the build. If a game uses something the
  mall already has, don't make a second copy: add its id to `build/also.json` under that game's name. Its card and page then say
  "Also used in <game>".
- `bash build/refresh.sh` takes new things in: shelves, warehouse, credits, pages (about ten seconds, no graphics). `refresh.sh join` also joins the floor after a bake.
- Nothing goes on a shelf unless it is ours to give away. Joe and Vex are look-only. The creature, pets and private things never go in.
- A shop shows only finished things. An empty shop says "Room for the next game"; never name a game that isn't out.
- Never rebuild `low`, `up`, `out` or `hall`: they have hand fixes in the finished files.
- Phones: a floor's fine light loads when you head up to it; far floors keep the half-size one. Check memory after adding a floor.

## Checks (all of them take their own turn in the heavy queue)
- `bash build/checks6.sh` runs everything: walking, riding, doors, taking things, the lot and trail, 4,000 random paths, the claw, the map,
  and `uptest.mjs`, which walks from the front door to every upper shop and back down, then plays a film and bangs the gavel.
- `node build/speed.mjs webkit` compares speed and drawing work with the live mall, spot by spot, in the same minute.
- `node build/l3look.mjs <shot>` takes the pictures. Look at every new shop in both engines before it goes out.

## Things that bit us
- **Films in Safari:** the film has to be on the page (hidden behind the mall, full size), and it goes through a drawing first. Straight to
  the graphics chip came out black, and a tiny hidden film came out blurry.
- **Computer screens:** test one plain computer window too, not only phones. On 12/24 a phone-only check missed a tiny stretched picture.
- **Counting shops in a test:** count from `shops.json`, never a written number.
- **join.py** copies page files back from `the-mall-outside`. If you change `yard.js`, `outside.js`, `windows.js` or `ware.js`, change it there too.
- **Posters:** a new poster name also has to be in the short list in `signs.js` (poster words), or its frame comes out blank.
- **Corner shops:** the outside corner walls start at 34.74 m, not 33.4. At 33.4 a strip of brick came through into the room.
- **Every new floor makes the lower ones heavier.** Low things on an upper floor (chairs, tables, floorboards) are left out when the eye is on a lower floor
  (`under()` in `stage.js`; the walkway edge hides them). `node build/same.mjs` proves the picture stays the same, `node build/whatdraws.mjs <address> x,y,z,yaw` lists what is drawn.
- **Pictures and films of a new floor:** `bash build/pictures.sh <shop ids>`, `node build/film_l3.mjs <address> all`, then `python build/cut_l3.py`.
