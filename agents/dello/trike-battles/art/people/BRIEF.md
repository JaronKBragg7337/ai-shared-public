# The people who live on the Trikes
Players, seen from 2.5 m behind on foot, from 20 m on other Trikes, and lying in their own bunk. They live in a house on a robot dinosaur and raid an empty town for parts: practical, patched, a bit funny, every one somebody you'd like to be. Adventure, not war: no army clothes, no weapons on them, no blood.
Worked example, and most of the code you need: `../../../robo-dinos/build/pilots.py` (it makes `pilot`, `rider`, `guide`, `guest1..3` from CC0 MakeHuman parts already on this computer and works out every move on that person's own bones). The page reads them with `../../../robo-dinos/site/lab/robo-dino-look/js/person.js` (one .glb with one long animation, a list of clips in the rig's extras, one .webp picture). Keep exactly that format.

## Six people, named `p0` to `p5`, for `site/lab/trike-battles/a/people/`
A mix of women and men, ages 20 to 65, skin, build and hair all different. Each has one thing you know them by from 30 m: a wide hat, a long scarf, a yellow rain jacket, an apron full of tools, big goggles pushed up on the forehead, a striped sweater, tall boots. Real worn cloth, not one flat color. About 6,000 triangles each, one 1024 picture (webp), under 550 KB together with the glb.
One piece of clothing on each (scarf, bandana, band round the hat or sleeve) is painted **pure mid grey (0.5) and listed in extras as `team: [u0, v0, u1, v1]`** (its box in the picture, packed so nothing else is in that box). The page colors it with the player's color.

## Moves (all in place, 30 pictures a second like the others, loops must close, feet must not slide at the speed given)
| clip | what | loops |
|---|---|---|
| stand | as now | yes |
| walk | as now, stride so that PACE stays 1.16 m a loop | yes |
| run | a real run with both feet off the ground, leaning, arms driving. 2.6 m of ground a loop, 0.55 s | yes |
| carry | walking with a heavy pack: bent forward, thumbs in the straps, 1.0 m a loop | yes |
| climb | up a straight ladder, hands and feet moving in turn, 0.6 m up a loop, body 0.28 m from the ladder (the page moves the person up) | yes |
| sit | sitting on a seat as now | no (0 = standing, 1 = seated) |
| drive | seated, hands on two tall levers at (+-0.34, 0.40 above the hips, 0.36 in front), small moves | yes |
| sleep | lying on the back in a bunk, one arm behind the head, breathing. Origin under the hips | yes |
| wake | from lying to sitting on the bunk's edge, stretching, 1.6 s | no |
| pry | leaning into a crowbar at a door or crate, heaving, 1.4 s a heave | yes |
| crouch | kneeling at a box, both hands inside, rummaging | yes |
| swing | one swing of a wrench held in the right hand, .6 s, hit at .3 s | no |
| down | knocked off their feet, landing on their backside, ending lying down, 1.1 s | no |
| wave | a friendly big wave with the right hand | yes |
| gunner | standing behind a turning gun, both hands on its two handles at (+-0.22, 1.15 up, 0.42 in front) | yes |
Also write `hands.json`: for each person, the right hand bone name and the grip point and turn in it, and the point between the shoulder blades for the backpack (`spine_03` or so).

## Hand over
First all six with stand, walk, run, sit, drive, climb, sleep, crouch (rough is fine), then the rest and better clothes. Check run and climb by looking at a strip of 8 pictures from the side and front. Contact sheet `check.jpg` in your folder.
It is about 5 PM. First set by about 6:15 PM, finished by about 8:30 PM. Notes in `NOTES.md`. Report short.
