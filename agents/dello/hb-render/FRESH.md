# HB Render, looked at fresh (Dello, Thu 12/24/2026, before re-reading the 12/11 list)
What I read: the whole light tracer, the finishing step, the render tool, and what is on this PC now.

## What the engine lacks that a camera has (from the code)
1. Finishing: one fixed curve (ACES, per colour), which pushes bright colours too strong and shifts their hue. Others have moved to AgX (Autodesk VRED made it the default over ACES). No glow, no lens falloff, no grain, no colour mood.
2. Air: light travels through nothing. No haze, so no sun shafts and no depth.
3. Rough shiny things lose light (single bounce GGX, no energy put back), so rough metal goes too dark. The underside of a varnish doesn't darken either.
4. Picks lights evenly, not by how much each matters: rooms with several lamps stay noisy.
5. No light through thin things (curtain, lampshade, leaves) or under skin, wax, marble.
6. No bevel: every hard edge is a perfect knife edge. Real edges catch a thin line of light. This may be the biggest "computer" tell.
7. Surfaces repeat one picture. No wear on edges, no dirt in corners, no large-scale change of tone.
8. Every picture is fitted to one size (2048), and detail level is guessed from that.

## What we own now that we did not have on 12/11
- About 1,140 of our own finished models in the mall (chairs, tables, lamps, shelves of books and records, fireplaces, plants). They were slimmed for phones: 2,500 to 9,000 triangles.
- The Defender's surface makers (oak, stone, plaster, carpet) and its window-light notes.
- Real surface scans on disk, never used here: turkey-work/polyhaven, the-necklace-show/assets/textures/cc0/polyhaven (leather, plaster, stone tile, planks), race-team/game/assets/src/tex. All CC0.

## Compared with the 12/11 list (`projects/strategy/2026-12-11-hbrender-step-up/GAPS.md`), after writing the above
- Both have: clean pictures, glow and colour mood, haze, better surfaces, real furniture, dust, object numbers.
- **Not on the old list, new from reading the code:** soft edges on everything (6), light through curtains, shades and leaves (5), the light rough metal loses (3), choosing lights by how much they matter (4), wear on edges and dirt in corners (7).
- The old list's furniture plan needed downloads. We now own chairs, tables, lamps, shelves and plants of our own, plus CC0 scans on disk, so the room can be built with no downloads.
- The bar Jaron named on 12/12: real blades of grass, "objects look like it's a real real" thing.

## My copy
`C:/Users/lilli/Projects/hb-render-dello`, branch `dello/first-room`, from master e1e89c4. **Merged into the main copy (`C:/Users/lilli/Projects/hb-render`, master 38491c4) Fri 12/25/2026 2:00 AM; Jaron: "Go ahead and put them in."** Undo point: tag `before-look-pieces-2026-12-25`. The room scripts still write into my copy; copy `room.glb` across after a rebuild. The website's `render/` has its own older version of the engine and was not changed.

## Order I would build in
1. Before pictures: the six old scenes as they are now.
2. The room itself, with today's engine. That shows what is really missing instead of guessing.
3. Then one engine piece at a time, off by default, each with a before and after: finishing, soft edges, haze, thin things, light choice, rough metal, wear.
4. Old scenes again after every piece. A scene that got worse stops that piece.

## What got built (Thu 12/24, evening)
A violin maker's workshop, 2.35 million triangles (after the garden was regrown), all our own shapes. Scripts in `room/`: `shapes.py` (wood parts with rounded edges, turned parts, sheets, tubes, leaves; writes wear, openness and piece numbers into each corner), `violin.py` (a violin built from its real measurements), `tex.py` (grain, linen, worn metal, the maker's drawing), `build.py` (the whole room, about 45 s on the CPU), `scene.py` (cameras, light, materials; `new=` turns engine pieces on by name), `shot.sh`.
No downloads. Wood grain partly from a CC0 scan already on disk.

Engine pieces, all off until a scene asks (how to use: README "The look pieces"):
light choice, air with sunbeams, developing (curve, glow, corners, grain), noise-aware clean-up, light through thin things, coloured varnish, wear/dirt/dust/variation, rough metal, boxes with rounded edges at true picture size.

Proof they are not tied to the workshop: old bedroom, Vex's dusk room and the canoe with only a `look` block added (`scenes/*-look.json`), same samples. The bedroom gained the most.

Old scenes with nothing turned on: the same picture as before the work. Bedroom 0.010% of pixels differ by at most 2 out of 255, Vex's room and canoe 0. The three water scenes simulate a little differently on every run even with the untouched engine, so they were compared with the water held still: 0 differences.

## Learned
- The biggest single gain was choosing the right light. Old indoor scenes were dark and speckled because sky light was guessed at instead of sampled through the window.
- A plain box stretches one picture over each face whatever its size. That is the "one stretched picture" look of the old walls. `bevel` boxes use true size.
- Dust floating in shade reads as dirt on the picture. Only put it where the sun is.
- Sun almost behind the window gives a grey veil, sun from the side gives beams. `beams` over 1 is a stage trick, not real life.
- Never start a render while `build.py` is still writing the room: it silently uses the old one.
- The first "after" picture was cleaner but flatter than the old engine's. The old one's deep darks were a good thing, so they were put back (contrast 1.6, thinner air) before calling it done. Always lay the new picture beside the old engine's picture of the same room.
- Cost: the new pieces take about 1.5 times as long on the workshop (351 s against 234 s at 1600x900, 400 samples) and about 2 times on the bedroom (34 s against 18 s).
- Pictures: `pictures/`.
- Leaves (Claude's catch, 9:09 PM): scattering leaves at random around a branch end looks like confetti. `foliage()` in `room/build.py` hangs each leaf on a twig by its stem; `tree()` grows trunk, limbs, branches, twigs, then leaves. A hedge is leaves on the outside of a box, facing out. Keepers: `final-wide3.png`, `final-bench3.png`.

## Make anything gets the new look (12/25)
- The ugly rooms were mostly wrong pictures, not weak light: `pickTexture` takes the first name that matches, so "plaster" was mossy sewer brick, "grass" was pavement, "metal" a rusty grate. `src/dress.js` has one hand-picked surface per word, colour matched to what was asked.
- Exposure: rooms 0.24, outdoors 0.34, with a cap so the sky keeps its colour (`autoExposure(target, {bright, sky})`).
- Box unticked = the same picture as before, 0.00% of pixels different on all 7 test scenes. If the new light fails on a device, the page draws the plain version instead (tested by breaking a shader on purpose).
- Cost on the MSI: room about 9 s instead of 5.6 at the same samples, misty lake 8 to 10 instead of 4.4.
- A page check against `innerWidth` misses a page that is too wide on a phone, because the phone zooms out. Compare with `screen.width`.
