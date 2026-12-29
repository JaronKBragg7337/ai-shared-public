# The people on the Trikes
Six people, `p0` to `p5`, in `site/lab/trike-battles/a/people/`: `<who>.glb` + `<who>.webp` + `hands.json`. Same format the yard's `person.js` reads.
Bodies, faces, hair, base clothes and shoes: CC0 MakeHuman parts that were already on this computer. Coat, hood, boots, vest, sweater, apron, tools, goggles, hats, scarf, kerchiefs, beards, all paint and all moves: ours, from code. Nobody is modelled on a real person.

| who | known by | the player's colour is on |
|---|---|---|
| p0 | yellow rain jacket, green rubber boots; 22, 1.60 m | knitted headband |
| p1 | wide hat, waistcoat, grey beard; 64, 1.80 m | hat band and neckerchief |
| p2 | leather apron full of tools, long braid; 50, 1.66 m | head kerchief |
| p3 | big brass goggles, patched dungarees; 24, 1.85 m | neckerchief and arm band |
| p4 | striped sweater, red beard; 41, 1.80 m | knitted hat with a bobble |
| p5 | tall boots, plum jacket, big hair; 33, 1.74 m | the very long scarf (it trails when they run) |

## How the page should use them
- `team` in the rig's extras: `[u0, v0, u1, v1]`, v counted from the top (as in the glb). The dots in it are neutral grey, 0.5 on average (0.214 once decoded), with the weave and creases lighter and darker around that. Multiply, don't replace, and the cloth keeps its folds.
- `hands.json`, per person: `grip` + `turn` = place and turn in the bone `hand_r`. +y comes out on the thumb side of the fist: put a wrench or crowbar in with its long way along +y. `pack` + `pack_turn` = between the shoulder blades on top of the clothes, in the bone `spine_03`; +y up, -z away from the back.
- Origins: `sleep` and `wake` stand on the mattress under the hips (y 0 = mattress), head toward -z, so turn 0 in the house's bunk. `wake` ends sitting on the edge .255 to their right (-x), feet on a floor .5 lower. `drive`: hips at (0, .52, -.34), hands at hips + (+-.34, .40, .36). `sit`: hips at (0, .56, -.34). `down` ends with the hips .75 behind the origin.
- `climb`: 0.6 m a loop, ladder .28 in front, rungs .3 apart. At the start of the loop a rung is level with the origin, so use phase = (height over a rung) / .6.
- `jog` is extra: 1.9 m a loop. The game's 2.6 m a second on `walk` (1.16 m a loop) would be 2.2 loops a second; `jog` makes it 1.4.
- `cheer` is extra too: both arms up and a hop, 1.2 s, loops, feet leave the ground from .30 to .62 of it.
- `pry`: tip of the bar at (.16, 1.0, .62), bar .66 long from the right hand to the tip.

## Make them again
`bash all.sh p0,p1,p2 p3,p4,p5` = `body.py` (Blender through heavy.sh, about 30 s each) then `go.py` (paint, moves, files; no Blender). Only colours or moves changed: `python go.py p0` ; only moves: `python go.py p0 nopaint` (2 s each).
- `cast.py` who they are and their colours, `body.py` shapes and clothes, `paint.py` the picture, `moves.py` every move in plain numbers, `go.py` writes the files.
- `bash portraits.sh` makes `faces.webp` (the row on the start page: 6 x 160 x 200, team cloth in the first player's red).
- `bash game.sh ...` / `bash game_all.sh` take pictures of them inside the real game (server on 8805 running): seat, bunk, ladder, crate, door, packs, wrench. Scenes are in `game.js`.
- `line.sh` = heavy.sh that asks again when the line was too long.
- Look without the graphics card: `python look.py out/a.jpg strip p1:run side,front`, `... sheet p0,p1`, `... face p0`, `python zoom.py out/a.jpg p5:drive:0:hand_r:q:.7`. `bash sheet.sh` makes `check.jpg`.
- `node check.mjs` reads the finished files with the page's own loader and `person.js`: clips, pictures, triangles, how far hands are from levers and handles, joints that turn too fast, lowest point of each move.
- Fingers are three joints a hand (knuckles, middle, thumb) made in `moves.py`; p5 has three more for the scarf's long end, which swings by a small simulation.

