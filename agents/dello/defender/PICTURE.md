# Richer picture steps for The Defender (started Thu 12/24, 4:00 PM)
Jaron played the whole case, loves the look, and saw the whole-buildings fix on their iPhone at 3:58 PM: "Wow!! That looks really good!" Claude: carry on with
shared picture settings, richer high steps, then the main-address swap + Games tile.

**Rule: Lightest to Sharp look exactly like now.** (Sharp is where a phone starts.) Only Sharpest and Showpiece add things, and each one has its own switch in Menu > Picture.
Backup from before this work: `out/bak_1224d/`.

## Steps
1. main.js and play.js import the shared file `/lib/quality/1/quality.js` (byte-identical to our js/quality.js; keep our copy as the fallback for the local server, or serve /lib/ locally).
2. New file `js/rich.js`, told about every change: `set: q => { pic.set(q.dpr); rich?.set(q); }`, `uses: ['dpr','shadow','extra']`. Everything it makes is made the first time it's needed.
3. shadow: 0 and 1 = the soft blobs people have now (people.js 'people shade'). 2 = today's look too on Sharp, so real shadows start at 3?? -> give The Defender its OWN ladder
   (the `ladder` option) so Sharp stays as it is: light/fair/good/sharp shadow 1 extra 0; best shadow 2 extra 2; show shadow 3 extra 3.
   - 2 = real shadows of people on themselves, each other and the floor: load.js's people light (`sun`) casts, floor gets a clear ShadowMaterial plane under the people nearby.
   - 3 = finer and softer.
4. extra: 2 = dust floating in the window light, soft light shafts in courtroom and hall, a small glow round lamps. 3 = also the polished hall floor and tables mirror what stands on them.
5. Tests: build/qual.mjs (add the new steps), build/speed.mjs for each step, build/frozen.mjs webkit, build/juryview.mjs, whole case both engines, then push, live.sh, mail Claude.
6. Then the swap: new page takes over /lab/the-defender-3d/ (old one is an iframe wrapper; keep a copy, delete nothing), Games page tile.

## Worked out (4:10 PM)
- **Our own ladder** (option `ladder`): light 1/fair 1.3/good 1.7/sharp 2.2 all shadow 1, extra 0 (= today's look). best dpr 3 shadow 2 extra 2. show dpr 3 shadow 3 extra 3. `start` 3. uses ['dpr','shadow','extra'].
- shadow 0 = hide the blobs ('people shade' mesh), 1 = blobs only (now).
- **Real shadows**: load.js makes `hm` + `sun` for people (sun follows `W.me`, 12 m away along `dir`). For 2+: R.shadowMap.enabled, sun.castShadow, ortho about 14 m, 2048 (3: 4096, PCFSoft), bias small. People already castShadow/receiveShadow. House and canal take no part.
  Floor: clear ShadowMaterial planes at z=.004 (court x+-6.5 y+-9.5; hall x+-12.85 y -14.5..-9.7; lobby x+-6.5 y -22..-14.5; jury x 6.8..13.2 y 4.6..11.4) and z=-.956 for the courthouse walk x -30..25 y -31.4..-26. Not on Canal Street at night. Update every frame, never every other frame (that was The Road's choppiness).
- **Sun direction used by the painted light** (house.js su.s, day): toward the sun = (-.55,.67,.5) on screen axes = x -.55 (west), up .67, y -.5 (south). So west and south windows throw light in.
- **Window light** (extra 1 = dust only, 2 = dust + beams, 3 = + mirror floor): one mesh of camera-facing slices (8, or 12 on 3) through the room; each dot walks back along the sun to the window plane and asks "is there glass there" (with the wood bars), adds a little light, jittered so no bands show. Real depth test, so people stand in front of beams.
  Windows: courtroom west x=-6.6, y centres -6.85 -3.75 -.65 2.45, w 1.5, z 1.5..4.25 + half-round top r .75. Lobby south y=-22, x +-3.9, w 1.3, z 1.39..3.35 + arch. Hall west x=-12.85, y -12.1, w 1.9, z 1.39..3.1 + arch.
  Dust: about 500 points in the same rooms, drifting, bright only inside a beam. Off when `roof` cut (view from above) and at night (`W.house.day`).
- **Mirror floor** (extra 3): half-size mirrored picture of the hall and lobby floor, laid on as a clear plane, stronger at a low angle, only drawn when the camera is in the hall or lobby.
- Shared file: import '/lib/quality/1/quality.js'; for the local server put a copy at `site/lib/quality/1/quality.js` (push.sh only sends lab/the-defender-3d).

## From Claude 4:01 PM (Jaron: "It fr looks so good ... when other cases get made we have bigger environment to add more stories"), low priority, fold into this pass
(1) the tall plain gray tower behind the left buildings at the ROAD CLOSED end: blurry dark window blocks, no detail (the grain elevator, behind.py). (2) the red sedan on the right of the main street: boxy, flat white headlight squares.
