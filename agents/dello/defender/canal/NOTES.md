# Canal Street and the evidence: notes for whoever puts it in the game

Files: `site/lab/the-defender-3d/js/canal.js`, `a/canal/`, `a/exhibits/`. Test page: `try-canal.html?v=window` (list at the bottom).

## Using it
```js
const c = await loadCanal(scene, { renderer });   // also: lights:false (you light the people yourself), onPart: text => ...
c.setDay(21); c.setLamp(1); c.update(dt, [x, y, z]); c.stand([[x, y, z], ...]);
```
- `setDay(t)`: hours, 0 to 24. For convenience 0..1 also works: 0 = the evening before, .5 = first light, 1 = trial morning.
- `setLamp(k)`: lamp 114-C, 1 on, 0 out, at once. At night with the lamp out, her room goes nearly dark too (she was in bed).
- `ground(x, y, z)`: the floor nearest to z (sidewalk -0.96, road -1.11, stair, landing and room 2.7), or null.
- `blocked(x, y, r, z)`: `[dx, dy]` to step back, or null. **Pass z**: from the stairs up, it keeps a person on the stairs, the landing or in her room, whatever pushes them. Closed doors block; they open by themselves within 1.75 m. Her street door also stands open on the evening before, while lamp 114-C is on.
- `ground` never drops a person more than 0.6 m from anywhere upstairs.
- `spots.X`: x, y, z = the thing itself, to look at. `stand` = where to put your feet. `h` = which way to face. `light(k)` = the light there.
  window (x, y, z = eye, 1.6 m over her floor; `fov` 13 = a close look; `look` = where the person stands), door (where a person at the shop door stands), shopDoor, streetDoor, lampTag, hook (the empty one), keypad, tray, calendar (shop), roomCalendar, glasses, court (east end of the walk).
- `spots.door.light(k)` returns `{color, strength, dir, fill, fillStrength, sides}`: use `color` and `strength` for a DirectionalLight coming from `dir` (plan axes), `fill` for the soft rest. `sides` = six colors (+x, -x, +y, -y, up, down).
- `lightAt(x, y, z)`: the same for any place on the street, in the room or in the shop.
- `stand(list)`: soft shadows under people, up to about 12. Call it every picture; `stand([])` clears them.
- **Whose ground:** west of x=-30 all of it is mine and always shows; east of it the courthouse's. `js/house.js` has `cutWest`, which cuts the courthouse's ground off at x=-30 when its front loads.
- `front(true)`: hides my plain stand-in for the ground east of x=-30 (node `south`). Call it when the courthouse front is showing.
- **Ground color where the two meet:** while `front(true)` is on, `SEAM` in canal.js (27 times of day) turns the color of my ground into the courthouse's over the last 17 m before x=-30 (6.5 m at night). If either side's ground or daylight changes, run `seam.mjs out.json ones`, then `seamtable.py out.json canal.js`, then `seam.mjs` again: every number should be x1.00 from hour 30.5 on.
- `setRoom(k)`, `setShop(k)`, `autoShop()`: her lamps; the shop's lights (by themselves they come on as somebody comes to the door).
- `lockDoor('shop'|'street'|'room', true)`, `openDoor(name, 0..1)`, `wet(0..1)`, `show(on)`.

## Light for people
canal.js puts seven real lights in the scene, only for people and loose things: the shop lamp, the nearest other street lamp, her lamp, the shop's lamp, sky, sun, and `lights.coat`.
`lights.coat` works only at night with lamp 114-C out: low light from the far lamp, along the sidewalk, that stops 1.48 m above it. It shows a person's coat at the shop door and never the face. It covers the door spot and about a metre around it. Someone much shorter than 1.7 m would get light on the chin. The street ignores them (its light is baked).
**Anything else that lights people must be off on the street at night**, or a face shows with the lamp out and the case falls apart.
At night with the lamp out, people get flat, weak moonlight on purpose: a shape and the color of a coat.

Settings used at night: lamp color and strength come from the baked light, so the street and the people agree. If you light people yourself (`lights: false`), at the shop door use `spots.door.light(1)` (strength about 10) and `spots.door.light(0)` (about 1.3), and keep tone mapping at ACES, exposure 1.

## Street lamps and her window
A lamp is a dark metal hood (white inside, rolled rim) over a round frosted bowl. The bowl is a small shader (`BOWL` in canal.js, materials `glowA` and `glowB`): the bulb inside shifts as you walk past; with no power it only shows sky and ground light. Lamp 114-C uses `glowA`, so it goes dark by itself with `setLamp(0)`.
`spots.window` is a step back from the glass (-60.78, .46): the middle rail, a strip of curtain and a faint reflection of her ceiling lamp (`canal_pane`) are in the picture, the shop door stays clear above the rail. A person can walk to x = -60.86.

## What is in `a/canal/`
157,191 triangles in five models. Her window with one person: 167,431 triangles and 45 draw calls (the other views were not counted again after the Dec 24 rebuild). File: triangles.
- canal.glb: 68,810. Nodes `canal`, `door_street`. The street and both sides of it.
- near.glb: 6,526. Nodes `near`, `lamp_tag`. The shop front, sidewalk and curb around the shop door, with a finer light picture (0.9 cm a dot).
- town.glb: 42,061. Nodes `town`, `south` (east of x=-30 only). The walk to the courthouse.
- room.glb: 13,822. Nodes `room`, `door_room`, `cal_room`, `glasses_case`. Hall, stair and her room.
- shop.glb: 25,972. Nodes `shop`, `door_shop`, `cal_shop`.
- Light pictures `<part>_<layer>.webp`: sky, sun, A (lamp 114-C), B (all other lamps), R (her lamps), S (the shop's lamps). canal 2048, the rest 1536.
- `light.json`: the light measured at 229 places, for people. `canal.json`: walls, floors, hinges, spots.
- Every part starts with a plain light and gets its light pictures when they come. A failed file is asked for 5 more times (12 s in all). Pictures still missing after 25 s don't hold up the game: the part keeps the plain light and they go in when they come. If town, room or shop is missing, the rest still loads. Only canal.glb and canal.json must be there.

## Exhibits (`a/exhibits/`)
Real size in metres, front toward +z, top toward +y, origin at the center. Triangles / nodes:
- jacket 3,248: `jacket`, `buttons`. coin 1,424: `coin`, `coin_card`, `coin_label`, `coin_bag`. key 2,534: `key`, `key_ring`, `key_tag`.
- tray 2,420: `tray`, `tray_plate`. alarm 3,486: `alarm`, `alarm_screen`. phone 2,216: `phone`, `phone_screen` (0..1 UVs).
- lineup 520: `lineup_sheet` (0..1 UVs), `lineup_back`. tag 1,248: `tag`, `tag_wire`. folder 214: `folder`, `folder_label`.
- The six blank frames on the lineup, as u0, v0, u1, v1 from the top left (also stored in the glb as `frames`):
  1 .0787 .1593 .3289 .417 | 2 .3752 .1593 .6253 .417 | 3 .6716 .1593 .9217 .417 | 4 .0787 .4921 .3289 .7498 | 5 .3752 .4921 .6253 .7498 | 6 .6716 .4921 .9217 .7498

## Words I made up (change them if the case needs others)
Key tag "114 Canal". Keypad "READY / FRONT DOOR CLOSED", foot "HARLOW COINS 114 CANAL ST". Bag label "EVIDENCE / HARLAN COUNTY / ITEM Coin in a card holder / FOUND / SEALED BY". Lineup "HARLAN COUNTY SHERIFF / PHOTO LINEUP". Shops: Canal Street Barber, Canal Hardware & Paint, The Lunch Counter, Corner Drugs, Shoe Repair, Alterations, Pianos & Music, Furniture, Books & Paper, Florist, Harlan County Savings. Shop hours: 114, Tue to Sat, 10 to 5. Her street door: 113, and in her hall a sign "STAIRS" with an arrow. Both wall calendars show a November that starts on a Sunday, so the 3rd, 10th, 17th and 24th are Tuesdays.

## Test page
The picture tool (`canal/build/shot.mjs`) needs the site served on port 8811: `PORT=8811 node build/serve.mjs`.
`try-canal.html?v=` window, dark, look, lookdark, street, street2, street3, shop, shop2, hooks, tray, pad, cal, room, room2, bed, night, glass, stairs, up, town, town2, town8, door, pole, her, exhibits. Add `&live` to walk around, `&a=0` lamp out, `&t=7` hour, `&nobody` without the person.

## Building it again
`canal/build/`: `tiles.py` (pictures and signs), then `bash q.sh "why" "street" "unwrap" "bake canal:all near:all town:all room:all shop:all probes256 256" "pics 64 24"` (about 2 minutes, waits its turn). It builds in `canal/stage/` and copies into the game folder only at the end.
`real.mjs` takes pictures in the real game at any place (`AT`), names the ground every 5 m to the courthouse (`DOWN=1`), and can drop or slow files (`FAIL`, `SLOW`). `STAGE=1 CANALJS=file` tries the new model and code in the real game before anything is copied, `HIDE=1` leaves out the words on the screen. `walktest.mjs` checks the walking with numbers only.

## The town behind the fronts (Dello, Thu 12/24, after Jaron's first full play)
Jaron: "you can just see that it's not a full building and there's just other spots like that too". Every building was only a front, and the ground stopped behind the courthouse.
- `build/behind.py` (read by street.py) makes the part `back`: sides, backs and roofs for every building, the back lots, the town square with its bandstand, the streets round it with their own buildings, the back of the courthouse, church, water tower, elevator, old mill, fields and three lines of woods. About 44,000 triangles, one extra light picture (1536).
- `build/more_tiles.py` makes `grass.webp` and `more.webp` (tree pictures, painted signs).
- New materials in canal.js: `flora` (tree pictures), `ghost` (faded paint on brick), `land`, `vn` (thin things). The last three carry no painted light. Part `back` fades into the sky with distance (`FAR`).
- `cn.show('land')` shows only `back` (the jury room's windows use it).
- `build/courtview.mjs` then `build/courtview.py` photograph the town for the courtroom's west windows -> `a/house/view.webp`. Run both again if anything west of the courthouse changes.
- Players can only stand where there is ground (`W.under` in main.js). The street is closed with barriers at x 26 and x -96.
- The judge's door and the holding room door open only for staff.
- Checks: `build/reach.mjs` (every spot a player can stand) and `build/holes.mjs` (looks from all of them, eight ways and from above, and counts bare backs and missing ground).
