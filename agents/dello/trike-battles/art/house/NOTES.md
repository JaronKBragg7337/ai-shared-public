# The house on the Trike, weapons, upgrades, loot: notes
Everything is made by code in `build/`, nothing from outside. Finished files: `site/lab/trike-battles/a/house/`.

## Files the game loads
| File | What |
|---|---|
| `house.json` | every spot (page axes, metres, Trike origin). Read numbers from here, don't copy them |
| `house.glb`, `house_s.glb` | the house, sharp and light. Same names in both |
| `house_far.glb` | `h1` `h2` `h3` whole houses for Trikes far away, colors on the corners, plus `flag` `flag2` `ladder_L` `ladder_R` |
| `gear.glb` | `thumperN` > `thN_turn` > `thN_tilt`, `ramN@head`, `legN@metaL` ..., `wrench`, `pack1..3` |
| `loot.glb` | boxes closed and open, bag, haul, scrap, part, cell |

## Using them
- `cradle` goes on `hips`, everything else on `cabin`. Two flags: `flag` (his left) and `flag2`, each turning round its own pole. Material `team` is the cloth to color.
- `lid`: rotation.z from 0 to `chest.lid.open` (72 degrees; more and it goes into the wall). `lever_*`: rotation.x. `lamp`: swings round its hook. `ladder_*`: scale.y.
- Show one level: `hN_wall_f/b/l/r` + `hN_roof`. From inside or above hide `_roof` and the near walls.
- Thumpers: put `thumperN` at `levels.hN.thumper`. Barrel level and pointing at the Trike's nose at rest. `thN_turn` rotation.y, `thN_tilt` rotation.x (minus = up). The gunner stands at `levels.hN.gunner`.
- Rams sit in the head's place at rest, tied to the bone after the @. Leg boosters the same: `meta.L/R` (hind), `radius.L/R` (front); in three.js the bones are called metaL and so on.
- Packs: origin between the shoulder blades, bag toward -z, straps toward +z.
- The glow picture (emissive) is lamp light times color, on its own second set of picture numbers (uv1), like the soft dark (aoMap). It goes up to 2 (emissiveStrength), so `emissiveIntensity` is 2 after loading: multiply it, don't set it to 1. More at night, less in full sun.

- The driver's seat stands .2 m in front of the front door (fixed by the plan), so a person cannot squeeze past its back. Let people walk through the seat's back edge, or make only the seat itself solid.

## Sharper lamp light (a shader change for js/house.js)
The glow picture has one dot per centimetre, the wood has five. This multiplies the lamp light with the fine grain, so boards, cloth and letters are sharp in lamp light too. Costs one extra picture read.

1. Put this function in `js/house.js` (or import it from anywhere). Call it AFTER `wire(m)`:
```js
/** lamp light as sharp as the thing it falls on. Only for materials whose glow picture is on the second set of picture numbers (the house) */
export function sharp(m) {
  const f = m.onBeforeCompile; m.onBeforeCompile = (q, R) => { f(q, R); q.fragmentShader = q.fragmentShader.replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
#if defined( USE_MAP ) && defined( USE_EMISSIVEMAP )
vec3 shLo=textureLod(map,vMapUv,2.6).rgb,shHi=texture2D(map,vMapUv).rgb;totalEmissiveRadiance*=clamp(shHi/max(shLo,vec3(.02)),0.,2.5);
#endif`); }; m.customProgramCacheKey = () => 'hz_sharp'; return m;
}
```
2. In `dress(rig)`, before:
```js
if (s.emissiveMap) m.emissiveIntensity = s.emissiveIntensity * .9;
```
after:
```js
if (s.emissiveMap) { m.emissiveIntensity = s.emissiveIntensity * .9; if (s.emissiveMap.channel === 1) sharp(m); }
```
The own cache key matters: `wire` gives every material the key 'hz', and without a new one three.js would reuse the old shader. `check/patch.py` makes exactly these two changes on a copy, and my test pictures are taken with that copy.

## Making it again (`build/`)
1. `python atlas.py` paints the shared sheet (`tex/`), 10 seconds.
2. Shapes: `hk.py` (the kit), `house.py` (deck, room, seat, chest...), `levels.py` (h1, h2, h3), `gear.py`, `far.py`, `plan.py` (all spots, writes house.json), `torso.py` (reads the Trike's body once).
3. `python dry.py out,top show=h1,h2` draws rough pictures without Blender in seconds. Use this first.
4. `bash turn.sh "full" out:1 eye:2` takes ONE turn in the line and does everything: hides what nobody sees, bakes, writes the .glb files, checks them (`verify.py`) and takes the pictures you name. Words: full, lite, far, gear, loot, atlas. `lite:out:2` = a picture with the phone files. Full takes 4 minutes, lite 1.5, the rest half a minute.
5. Pictures come from the real page code (`check/www/.../check.html`, which uses the game's own house.js and rig.js), views are listed in `check/shot.mjs`. `python sheet.py` makes check.jpg.
