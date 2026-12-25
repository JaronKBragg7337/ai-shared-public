# People for The Defender

35 people, 7.8 MB in all (bodies and pictures), motions 190 KB, thumbnails 58 KB together. One draw call each. 9 kinds of surface share one material.

**`<id>.glb` is not a standard glTF.** It is our own packed layout (gzip, whole-number steps, only the moving points of the face), and only `js/people.js` opens it. The name was kept because the job asked for it. Blender or a glTF viewer will not read it.

## Use

```js
import {People} from './js/people.js';
const P = new People(scene); await P.ready(['judge','j1']);         // moves + these two; others load when first shown
// every frame
P.begin();
P.show('judge','judge',{x,y,z,h,c:'sit_still',seat:.45},time,dt);   // x east, y north, z up, h 0 = east, counter-clockwise; x,y = middle of the seat
P.end();                                                            // whoever was not shown this frame goes away
P.face('judge',{open:.3,wide:.2});      // what you leave out stays as it was
P.head('judge',{yaw:.3,pitch:-.1});     // radians on top of the motion, eased; neck and upper back share it
P.look('judge','j1');                   // or {x,y,z}, or null: eyes go first, the head follows
P.hand('judge','r'); P.both('judge'); P.eyes('judge'); P.facts('judge')   // places in the world; facts: tall, stride, carry, eye, rise, tris, points
```

- Face values are 0..1: open, wide, purse, press (lips meet), bite (upper teeth on the lower lip), blink, smile, frown, browUp, browDown. lookX (+ = their left) and lookY (+ = up) are -1..1.
- Blinking and small head and eye movement run by themselves. Send `blink` once and that person's blinking is yours from then on; leave the key out to keep the automatic one.
- head(): yaw + = their left, pitch + = up, roll + = tips to their right.
- `rise` is sit to stand, 1.6 s, `ph` 0..1; run ph from 1 to 0 to sit down. The person ends `facts(name).rise` metres in front of the chair; add that when you start them walking.
- Seat height: any (`seat`), default .45. Hips press 5 to 24 mm into the cushion, soles stay on the floor. sit_table wants a top at .75; type_steno a machine about .73 high, .42 in front of the seat's middle.
- Soft shade under the feet comes by itself: one dark patch per shoe and a faint one under the body, everyone together in one draw call. It follows the feet, fades as a foot lifts, and lies on the floor height you pass as z. `new People(scene,{feet:false})` turns it off.
- Skin takes its glow from the light that is there: in a dark room a face is dark (looked at with the light at 100, 12 and 0 percent).
- Hair edges are smooth when the renderer has `antialias:true`; `new People(scene,{smooth:false})` gives plain cut edges for weak phones.
- An unknown sitting clip falls back to sit_still, any other to stand.

Motions: stand, stand2, walk, carry, hold, sit, sit_eat, drink, wave, point, type, talk, offer, guard, laugh, cheer, sit_still, sit_write, sit_lean, sit_arms, sit_table, sit_table_talk, sit_hand, sit_talk, sit_whisper, type_steno, rise, stand_talk, stand_quiet, stand_point, oath

## Light that makes the skin right

Hemisphere light #fff4e2 over #a07f5c at 2.0, one sun #ffefd6 at 2.4 from the side and a bit in front (-.55,.75,.62), ACES filmic at exposure 1.0, PCF soft shadows, normalBias .02, bias -.0004.
Keep the ground half of the hemisphere warm: a gray or blue one turns skin gray first. Much more than 2.6 on the sun flattens pale faces; under 1.6 on the hemisphere the darker faces lose their eyes.

## Make them again

`bash run.sh judge,j1` (Blender through heavy.sh, 10 to 14 s a body) then `python skin.py judge,j1` (paint and pack, 10 to 18 s each). `python moves.py` motions, `python thumbs.py` portraits, `python notes.py` this page.
Look without the graphics card: `python prev.py out/p.png judge,j1 half,face,side,close,mouth 6 '[{"open":1}]'`, `python poses.py out/q.png j1 sit_still,sit_write`, `python seat.py sit_still judge,j1`. In the browser: `site/lab/the-defender-3d/try-people.html`.
In the real courtroom with its own light: `node court.mjs out/c.png 480 440 4 @shots.json` (through heavy.sh), and `python views.py` for the packed files without a browser.
Who everybody is: `cast.py`. Useful switches there: `style='part', part=.034` (side parting, metres from the middle), `weave=` (second yarn of a jacket), `folds=` (painted creases and seams), `gear=['watch']`, `sleeve=` (metres the sleeves are drawn up).
`sit_hand` (3 s, loops): right hand up, left forearm on a 0.75 table; the raised hand is measured from each person's own shoulders (`side` in moves.json, read by js/people.js), fingertips near 1.5 m with a 0.45 seat. `tail=1` on a hair line gathers long hair low at their left and lays it over the shoulder (tail.py; -1 = the right). `gear=['drops']` = small gold earrings.
Known small flaws: shirt collar tips on j1 and j7 are nicked beside the wool; j3 and j13 sit with their knees apart in skirts (behind the rail in the box); hair along the edge is a little speckled within arm's length. Bodies: `geo.py`. Clothes of our own: `gear.py`. Outside pieces: `CREDITS.txt`.

## Sizes (KB on disk)

| id | name | tall m | triangles | body | picture | both |
|---|---|---|---|---|---|---|
| judge | Hon. Marian Ellery | 1.67 | 15847 | 128 | 153 | 281 |
| prosecutor | Conrad Pell | 1.88 | 15847 | 142 | 153 | 294 |
| partner | Ines Duarte | 1.62 | 15849 | 146 | 104 | 250 |
| client | Eli Navarro | 1.79 | 15848 | 136 | 116 | 252 |
| clerk | Abel Foss | 1.73 | 15949 | 135 | 147 | 282 |
| bailiff | Deputy Tom Brandt | 1.81 | 15848 | 136 | 145 | 281 |
| guard | Deputy Alicia Reyes | 1.63 | 15949 | 143 | 147 | 290 |
| reporter | Joan Kim | 1.49 | 15849 | 144 | 264 | 408 |
| helper | Wendy Hsu | 1.51 | 15849 | 144 | 94 | 239 |
| pruitt | Officer Dale Pruitt | 1.89 | 15847 | 137 | 112 | 249 |
| walter | Walter Harlow | 1.75 | 15849 | 136 | 216 | 352 |
| dolores | Dolores Whitcomb | 1.55 | 15950 | 134 | 177 | 311 |
| voss | Detective Carol Voss | 1.64 | 15849 | 146 | 118 | 264 |
| farrow | Neil Farrow | 1.80 | 15847 | 149 | 187 | 336 |
| grant | Grant Harlow | 1.83 | 15948 | 136 | 121 | 257 |
| okoro | Sam Okoro | 1.87 | 15848 | 148 | 165 | 313 |
| j1 | Marcy Dunn | 1.62 | 8950 | 88 | 94 | 182 |
| j2 | Ray Kubiak | 1.74 | 7965 | 76 | 87 | 163 |
| j3 | Priya Raman | 1.59 | 8166 | 82 | 64 | 146 |
| j4 | Otis Bell | 1.85 | 8482 | 87 | 97 | 184 |
| j5 | Hannah Voigt | 1.63 | 8163 | 81 | 85 | 166 |
| j6 | Luis Montero | 1.76 | 8485 | 85 | 94 | 179 |
| j7 | Beth Lindgren | 1.63 | 8949 | 84 | 85 | 169 |
| j8 | Darnell Hayes | 1.91 | 8576 | 85 | 83 | 168 |
| j9 | Evelyn Sato | 1.44 | 8053 | 80 | 76 | 156 |
| j10 | Kevin Tran | 1.67 | 8543 | 77 | 73 | 150 |
| j11 | Gloria Reed | 1.66 | 8248 | 82 | 77 | 159 |
| j12 | Tom Hadley | 1.79 | 8683 | 86 | 121 | 207 |
| j13 | Nadia Kessler | 1.65 | 8948 | 89 | 114 | 203 |
| j14 | Frank Dolan | 1.81 | 7963 | 78 | 92 | 170 |
| j15 | Simone Avery | 1.74 | 7964 | 78 | 94 | 172 |
| j16 | Carl Jensen | 1.82 | 7965 | 76 | 105 | 181 |
| you_a | You | 1.62 | 8164 | 84 | 66 | 150 |
| you_b | You | 1.83 | 8164 | 79 | 69 | 148 |
| grant_j | Grant Harlow, shop jacket | 1.83 | 15847 | 133 | 109 | 242 |
