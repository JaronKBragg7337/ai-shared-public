**LIVE since Fri 12/25/2026, about 9:10 PM.** (site 6b106508) How to add the next shop or floor: NEW-FLOOR.md. Below is the plan as it was.
Second part live 9:34 PM the same night: canal-bank, canal-shop-row, canal-grain-elevator, canal-street-tree, eleven better-looking things, and a fix so every shrunken model on a shelf can be picked up (stock.js measured the full-size height). Film: the-mall-3.mp4 / the-mall-3-phone.mp4 (`build/film_l3.mjs` then `build/cut_l3.py`).

# The Mall: a third floor, and room to keep growing (started Fri 12/25, 5:30 PM)

Jaron, 12/25 5:19 PM: "is there any new assets and shops that should be added to the mall and is the mall even able to be
expanded like can I get like more than one story and two stories ... there's definitely going to be so many more games with
assets. We don't have yet which is gonna be more shops."

## How it grows
- `roof` is its own piece. It goes up 5.5 m for every level added. A new piece slips in under it.
- New piece `top` = level 3. Floor z = 11.0, underside 10.25, new ceiling 15.75. All five sides, 15 bays of 8 m. A shop takes 1, 2 or 3 bays.
- Level 2's ceiling and its lamps belong to the old roof piece, so `top` brings its own underside and lamps for level 2.
- World doors on sides 0, 2, 3 stop at about 10.28: check they clear the new floor.
- Escalators 2 -> 3 on sides 1 and 4, standing on the level 2 walkway (y 15.35 to 18.3), bottom near x = +4.5, up to x = -5.
  Hole in the level 3 floor x -5..+0.8, y 15..18.4, with a railing. Leaves about 3.6 m to walk past the shops.
  Checked: the only things on the level 2 walkway there are columns at x +-8.28 and planters past x +-13.5. Clear.
- Bake ONLY `top` and `roof`. Everything else stands around them as surroundings.
- Do NOT regenerate hall, low, up or out: they carry hand mends that live only in the finished files.
- The new floor loads when you head up there, so phones do not run out of memory.

## Code that assumes two floors (all must become "which floor", any number)
place.js (zone, near, graph, upper, onEsc), stock.js (up: z>4, me.z>2.6), stage.js (Probes z>4, marks y0>4), main.js (step fall
check, want(), cards "Upstairs", map list), crew.js 32, doors.js 28, play.js 118/120, tri.js 32, yard.js 61, silver.js 16,
signs.js (map picture), escalator.js (UP from 0).

## New shops (from builds made since 12/22)
1. The Defender: a walk-in courtroom, 3 bays. Bench, witness stand, jury box, clerk, lectern, tables, gallery bench, gavel, exhibits.
   Source: defender/house/build/court.py + parts.py, defender/canal/build/exhibits.py. Credits: house/CREDITS.txt, canal/CREDITS.txt (CC0).
   Nothing from any real court matter.
2. The violin maker: 1 bay. Violin, bow, bench, planes, gouges, jars, glue pot, lamp, stool, cabinet.
   Source: hb-render/room/{build,shapes,violin,tex}.py. All our own.
3. The news studio: 1 or 2 bays. Desk, wall, screens. Source: newsroom/build/build_set.py. Joe and Vex are look-only: NEVER downloads, never their voices.
4. Units left as "waiting for a game". Near and Far stays out until Jaron makes it public.

## Order
top + roof in Blender (no light, quick look) -> page code -> walk it -> shops and shelf items -> bake -> join, lean, stocking, stamp,
pages, far pictures -> checks -> golive.py --go -> push.sh.
No heavy graphics 2:38 to 8:15 AM. One heavy job at a time through heavy.sh. Nothing gets deleted.
