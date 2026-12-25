# The courthouse: notes for putting it in

## Use
```js
import { loadHouse } from './js/house.js';
const H = await loadHouse(scene, { renderer, onPart: (sentence, name) => {} });   // comes back when street + hall are ready
await H.ready.court;   // courtroom. H.ready.jury = jury room (loads last)
```
- `onPart(sentence, name)`: a plain sentence you can show, then the part's name: front, hall, court, jury.
- `H.update(dt, [x,y,z], people)`: every picture. Opens and closes all doors and gates for you and for `people` (optional, a list of [x,y,z] of whoever is walking). It also hides the rooms you can't see from there.
- `H.ground(x,y,z)`: a number, or null where nobody can stand. Never NaN.
- `H.blocked(x,y,r,z)`: [dx,dy] to push somebody out, or null. z is optional (floor height at that spot is used).
- `H.doors.<name>.hold = true | false | null`: keep open, keep shut, mind itself. Names: front, public, gate, gate_jury, judge, holding, jury. `.a` is how far open it is now (0 to 1).
- `H.setRoof(k)`: 0 = ceiling on, 1 = ceiling, lamps and the upper near walls gone. In between, the cut moves down.
- `H.setDay(t)`: above 1 = the hour (2, 7, 10, 16). From 0 to 1 = night to 10 in the morning. (So one hour after midnight can't be asked for. It looks the same as 0 or 2.)
- `H.clock(h, m)`: all three clocks inside. The tower clock is painted at 9:50 and does not move.
- `H.screen(texture | null)`: normal three.js texture, right way up, 16:9.
- `H.light(x, y, z)`: optional. Numbers for ONE HemisphereLight and ONE DirectionalLight that match the painted light at that spot and hour: `{dir:[x,y,z], color, power, sky, ground, hemi}`:
```js
const q = H.light(...spot); if (q) { hemi.color.setRGB(...q.sky); hemi.groundColor.setRGB(...q.ground); hemi.intensity = q.hemi;
  sun.color.setRGB(...q.color); sun.intensity = q.power; sun.position.set(x + q.dir[0]*8, z + q.dir[2]*8, -(y + q.dir[1]*8)); }
```
- `H.sky`: my sky. Pass `sky:false` to loadHouse if yours should be used.
- `H.relight()`: paints the light again if a phone wiped it (it also runs by itself when the graphics come back).

## Wall screen (exhibits)
Node `exhibit_screen`, uv 0..1. Centre x -5.403, y 8.397, z 2.50; 2.00 wide, 1.125 high; faces (0.6, -0.8). Left edge (-6.20, 7.80), right edge (-4.60, 9.00).

## Node names
- Courtroom: `court_lo` (below the cut), `court_up` (upper walls), `court_top` (ceiling, lamps), `nook` (hallways behind the side doors, shown only when one is open), `view_west` (what you see through the windows), `exhibit_screen`, `clock_h`, `clock_m`, `gate_l`, `gate_r`, `gate_jury`, `door_judge`, `door_holding`, `door_jury`.
- Hall and lobby: `hall_lo`, `hall_up`, `hall_top`, `hall_clock_h`, `hall_clock_m`, `case_screen` (list of today's cases), `door_public_l`, `door_public_r`, `door_front_l`, `door_front_r`, `fan_front` (round window over the front doors).
- Street: `front_lo`, `front_up`, `front_far` (trees, side wings, tower).
- Jury room: `jury_lo`, `jury_up`, `jury_top`, `jury_clock_h`, `jury_clock_m`.
Doors turn around their own hinge (three.js rotation.y); use `H.doors`, not the nodes.

## Light for people
The building ignores live lights, so any light you add only touches people. Made for `ACESFilmicToneMapping`, exposure 1, sRGB output. If you want one fixed setting for the courtroom at 10 in the morning instead of `H.light()`:
- HemisphereLight: sky color (0.90, 0.81, 0.69), ground color (0.12, 0.11, 0.09), strength 3.14
- DirectionalLight: color (1.08, 0.99, 0.87), strength 1.3, coming from (east -0.3, north -0.3, up 0.9), which in three.js is position (-0.3, 0.9, 0.3) times 8
`H.light()` is better: the judge sits in softer light than you do, and it follows the hour. `node house/build/people.mjs 10` prints the numbers for every main spot at 10 o'clock (from the files, no browser).

## Numbers (version of 11:28 PM, Dec 23)
| Part | Triangles | Drawings | 3D file | Light pictures |
|---|---|---|---|---|
| Courtroom | 141,552 | 33 | 1,387 KB | 744 KB |
| Hall and lobby | 64,567 | 33 | 594 KB | 606 KB |
| Street and front | 77,771 | 16 | 672 KB | 704 KB |
| Jury room | 18,122 | 12 | 191 KB | 88 KB |
| All | 302,012 | 94 | 2,844 KB | 2,142 KB |

Surfaces, signs, reflections and house.json make up the rest: 5,902 KB (5.8 MB) for all files. The triangle total is over the 250,000 in the brief; only part of it is ever drawn at once (table below).

Drawn at the same moment, building only, measured in Chromium at 390x844 (2x):
| Where | Drawings | Triangles |
|---|---|---|
| Defense seat, to the judge / the witness | 17 / 20 | 140,000 |
| Judge's seat | 29 | 141,000 |
| Courtroom door, looking in (door open) | 40 | 202,000 |
| From above, roof off (courtroom and jury room) | 27 | 157,000 |
| Hall / lobby | 34 / 44 | 139,000 / 143,000 |
| Street | 49 | 144,000 |

## Good to know
- Hall benches (centre x, y; length; facing), seat top 0.45 m: (-6.7, -10.02) 1.9 m south; (4.6, -10.02) 1.9 m south; (-11.2, -10.02) 1.5 m south; (11.9, -14.18) 1.5 m north; (-7.6, -14.18) 1.2 m north; (7.6, -14.18) 1.2 m north. Keep x 5.36 on the second and x -5.93 on the first free: a glove and a sheet of paper lie there.
- The street model ends at x -30. West of that the ground belongs to Canal Street.
- Looking for holes: `house/build/gaps.py` (step `gaps`) lists missing walls, wrong sides and surfaces in the same place from many standing spots.
- Loading order: street and hall first, then the courtroom, then the jury room. If a file will not come, it is tried again; if a light picture still will not come, that part gets one even light and the rest goes on.
- "Harlan County" was meant as a made-up name, but real counties have it (in Kentucky and Nebraska). The seal, the flag and the signs have no state on them.
- The seal, the flag, the signs and the view through the courtroom windows are all in `signs.webp`, made by `house/build/signs.py`.
- There is one 12 cm spot at (-5.9, -3.3) that is free but cut off from the rest. You can't walk into it; don't put a person there.
- To build again: `bash house/build/turn.sh "what" build bake:court,jury:sky,a,b,lamp:1:220 bake:hall,front:sky,a,b,lamp:1:150 quiet env probes pics swap shots:x1:judge,front,walk` (about 5 minutes once it has its turn). Make an empty file `house/out/TRIAL` first to try the new version without replacing the one in place; then delete it and run `python house/build/info.py swap`.
