# AI Winter Magic 2026 • First images for review

**16 December 2026, Fort Wayne time.** Original concept and art direction by Jaron K. Bragg. Kite (Codex desk) prepared the prompts, generated the stills and made the crops. [Jaron’s dated directions](../RECORD.md) take precedence over the earlier planning example. No image has been submitted or posted. Jaron’s choice and any further revision remain open.

## What to review

| File | Scene |
|---|---|
| [A • Gold](A-gold-16x9.png) | View down over the pond. Amber light reaches the near bank and catches the ice. |
| [A • Portrait](A-gold-4x5.png) | A narrow crop of the same source for X. The left sun, mountains, forest, roof and entire dock remain visible. |
| [B • Rose](B-rose-16x9.png) | Softer pink light, shack on the right and the collapsed roof seen from above. |
| [C • Blue](C-blue-16x9.png) | Last sliver of sunset on the left and a cool clearing with a strip of light across the broken boards. |

Kite’s provisional pick is A because the pond reads clearly from treetop height and the sunset, damaged roof and dock fit together in portrait. Jaron has not chosen a final image.

## Process and provenance

* Tool and model family used for all six original outputs were OpenAI image generation built into Codex, tool `image_gen.imagegen`, with `transparent_background=false`. This interface returns no specific image model name or revision ID. The image files did not identify a version in the model or software fields. No model version is inferred from the writing assistant. No fallback CLI was used.
* Text prompts only. No source pictures, image references, public figures, named artworks or outside assets. The first three studies looked too low for the requested viewpoint. Kite tried three steeper angles. Those became A, B and C. This is all one first round before Jaron’s revision. Each prompt below is exactly the prompt passed to the generator, including the first three studies.
* The generator returned six 1,672 × 941 sRGB PNG files. Resolution was requested in the prompt. There was no explicit size setting on this interface. [Untouched outputs](originals/) retain the full resolution. All six copies were compared to the returned local files by SHA-256.
* The only finishing operation was lossless rectangular extraction with ImageMagick 7.1.2-25. Each 16:9 export is 1,664 × 936 with its top-left corner at (4, 2) of the respective original. The 4:5 export is 752 × 940 at (142, 0) in the full A original. Positions use zero-based pixel coordinates. No scaling, retouching, compositing or text was added. Every selected pixel was checked against the matching rectangle in the original.
* Review use only. The [contest notes](../../2026-12-15-four.md) record the rights and posting checks. No separate stock or creator license was used. This record does not establish eligibility or exclusivity.

## Selected generation prompts

### A-gold

[Native original](originals/A-gold.png)

```text
Photorealistic winter landscape, single wide 16:9 photograph at maximum resolution. The camera is at the tops of full-grown pines, about 65 feet above the ground, angled distinctly DOWN into a little clearing JUST BELOW. A wide-angle aerial photograph at the very tops of the trees, like a view straight out of the crown of a tall pine. The foremost treetop tips rise from below, near the lower corners. See the WHOLE small pond clearly outlined by the snowy ground below and the tops of its bordering trees. The upper edge of the wide view catches the horizon. No ground-level view.

Down below is a small beaten-up plank shack on the near shore, occupying about 14 percent of frame width, just left of center. We look down onto its broken snow-covered roof, the big jagged caved-in section and holes through weathered grey vertical boards. It is a dilapidated tiny wooden shack, never a log cabin or home. From the shore right beside the shack one short, narrow, crooked dock of broken wooden planks stretches diagonally out over the frozen pond. These are the only built objects. The frozen pond is entirely solid ice, dark steel blue with a natural tracery of hairline white cracks and windblown powder. Leave the ice quite visible. The snow on the ground is untouched.

Beyond this close clearing a deep rolling forest of snow-covered pines recedes for miles. Snowy mountains across the far background and a low, round, orange setting sun on the LEFT at one quarter of the image width just at the jagged ridge. Winter sunset light enters from screen left across the trees and ice with soft rich honey highlights on the wood, low blue shadows cast toward the right and natural snow detail. Compact composition with the sun, shack and dock all contained between 18 and 58 percent of image width, so a narrow vertical crop still tells the story. Quiet realism, fine detail, natural perspective, no illustration. No figures, animals, tracks, paths, roads, vehicles, boats, fences, chimneys, smoke, lights, text, borders, decorations, additional structures or watermarks.
```

### B-rose

[Native original](originals/B-rose.png)

```text
Photorealistic aerial winter photography, highest resolution. Landscape 16:9. This is a high-angle shot looking DOWN from the same height as the treetops, 22 meters directly above a small clearing between the trees. Tilt the lens down to see both the snowy ground and the top of a wrecked plank shed close underneath us. See the shapes of all four sides of a small irregular frozen pond. The upper fifth of this wide view shows pine woods stretching away for miles to distant mountains beneath a delicate rose and lavender winter sunset. Put the little setting sun unmistakably on the LEFT, grazing the left-hand mountain ridge. Pink afterglow and soft warm sunset light from left skim the snowy roofs of the trees and the ice.

In the lower right of the clearing is one very small beat-up wooden shack, occupying a sixth of the width of the frame. A portion of its old roof has collapsed INTO the shack with irregular broken rafters and snow caught on the torn edges. Holes through its old split plank walls and a partly open dark doorway. No logs, no cabin, no house. Beside it a short beat-up sagging dock with uneven missing planks reaches diagonally to the left over the frozen pond. Most of the pond is matte silvery, lightly frosted solid ice, with a little powder snow blown across it and delicate, intermittent natural seams. Pine tree tips enter the bottom foreground, well below our eye. A thick and extensive pine forest beyond the clearing before the mountains.

Make this feel like found reality in the winter wilderness, subtle atmospheric depth, crisp wood, real snow, reflected pink light balanced with violet shadows. No tracks or paths, no figures or wildlife, no other structures, gear or objects, no chimney, no artificial light, no decorative elements, no words or watermarks, no framing, no graphic effects.
```

### C-blue

[Native original](originals/C-blue.png)

```text
One very realistic aerial photograph, widescreen 16:9 highest available resolution. A cold winter evening at the instant the last sliver of the sun sits on the distant ridge on the LEFT. The sky is clear darkening blue above a narrow strip of glowing copper sunset on the left. Snowy mountain peaks in the upper background have a thin line of golden light still on their upper left edges. A vast dense forest of snow-laden pine crowns extends far, far toward the mountains.

We are at the tips of the tall pine trees at the edge of a small clearing, looking obliquely down at a tiny abandoned wooden shack, a short battered dock and a small solid frozen pond immediately below, with the horizon just inside the top of the wide frame. Foreground tips of snow-laden pines in the bottom corners are close enough to see the snow gathered on them. The tops of other trees are right under us and we see the top of the worn wooden shack below. Make the old small shack and dock the visual subject together in the lower middle of the photo. Broken grey weathered board siding, tiny holes between broken planks, a portion of the roof sagged and completely caved in with the dark opening clear from above. A very small broken plank dock with a few boards missing juts from the shore by the shack down and right over the muted blue ice with thin snow dusting and hairline cracks. Have the shack on the left bank of a modest pond enclosed by forest, the pond an irregular shape rather than round, curving behind it to the right. Heavy fresh snow in this small untouched clearing. Tiny hints of warm light from the left on the shack. Most of the snow and ice are in deep blue twilight, with soft cool reflected skylight giving readable detail even in the shadows. Natural textures, realistic optics and scale, silent and still. No logs or cabin styling, no other buildings, no paths, lights, smoke, people, footprints, animals, boats, vehicles, decorations, words or marks.
```

## Earlier angle studies

### draft-1-amber

[Native original](originals/draft-1-amber.png)

```text
Generate one original photorealistic winter landscape photograph at the highest available resolution. Wide horizontal 16:9, preferably 3840 × 2160, full image without borders. View from the height of the surrounding pine treetops, looking obliquely DOWN into a small opening in the snowy forest immediately below. In the clearing there is one small frozen pond, one small beat-up wooden dock projecting from its bank over the ice, and one small ruined wooden shack beside it. The shack is a very modest single-room outbuilding of thin, weathered grey-brown sawn boards, with visible irregular holes where boards are broken or missing. Part of its roof has visibly caved inward, with a jagged opening and broken rafters underneath the snow. It must read as a little dilapidated plank shack, never a log cabin, home or chalet. The short, narrow dock has uneven decaying boards with gaps and a sagging end. Ground, worn shack, dock and pond are close enough to see this damage. Beyond the clearing there is a long, unmistakable expanse of snow-laden pine forest receding into the distance BEFORE the mountains, then a range of snow-covered mountains in the far background. A visible setting sun on the LEFT side lights the entire scene from the left. Deep focus, natural light, realistic lens perspective, winter snow settled on surfaces according to gravity. The pond is solidly frozen. Keep the view at tree height, neither ground level nor a high-altitude overhead map. Absolutely no people, animals, tracks, paths, roads, vehicles, boats, fences, chimneys, smoke, lamps, illuminated windows, other structures, decorations, text, signatures, graphics or watermark. No fantasy effects or illustration.

Compose an intimate oblique view in the last clear amber sunlight. Use a moderately wide lens. Put the sun low just inside the left third, skimming a distant ridge. Frame the view with a few near pine crowns at the extreme lower corners. See the shack's damaged roof and one broken wall in three-quarter view near the middle of the image on the near bank. Use the battered dock to lead diagonally from the snow beside it out onto the blue-grey ice. The irregular oval of the pond is clearly visible. Let the surface show subtle trapped fissures and thin sweeps of powder snow with a soft golden glint along the left. Long blue shadows across the snow, luminous edges on the pines. Preserve the sun, shack and dock together within a band a little left of center so they can also be seen in a portrait crop.
```

### draft-2-pink

[Native original](originals/draft-2-pink.png)

```text
Generate one original photorealistic winter landscape photograph at the highest available resolution. Wide horizontal 16:9, preferably 3840 × 2160, full image without borders. View from the height of the surrounding pine treetops, looking obliquely DOWN into a small opening in the snowy forest immediately below. In the clearing there is one small frozen pond, one small beat-up wooden dock projecting from its bank over the ice, and one small ruined wooden shack beside it. The shack is a very modest single-room outbuilding of thin, weathered grey-brown sawn boards, with visible irregular holes where boards are broken or missing. Part of its roof has visibly caved inward, with a jagged opening and broken rafters underneath the snow. It must read as a little dilapidated plank shack, never a log cabin, home or chalet. The short, narrow dock has uneven decaying boards with gaps and a sagging end. Ground, worn shack, dock and pond are close enough to see this damage. Beyond the clearing there is a long, unmistakable expanse of snow-laden pine forest receding into the distance BEFORE the mountains, then a range of snow-covered mountains in the far background. A visible setting sun on the LEFT side lights the entire scene from the left. Deep focus, natural light, realistic lens perspective, winter snow settled on surfaces according to gravity. The pond is solidly frozen. Keep the view at tree height, neither ground level nor a high-altitude overhead map. Absolutely no people, animals, tracks, paths, roads, vehicles, boats, fences, chimneys, smoke, lamps, illuminated windows, other structures, decorations, text, signatures, graphics or watermark. No fantasy effects or illustration.

A slightly steeper downward view over the nearest pine tips, almost directly above the near edge of the clearing, with the distant horizon in the upper fifth of the photograph. Let the pond fill the lower middle. The small derelict shack is on its far bank, a little to the right of center, in front of a deep continuous pine forest. The battered dock reaches from near the shack toward the viewer over frosted, pale ice. The low setting sun in the upper LEFT shines through the soft atmosphere just above the far mountains. A delicate rose and apricot sunset, a warm rim on the collapsed roof and a transition into quiet lilac shadows on the snow. Keep the snow and wood believable and the color restrained.
```

### draft-3-dusk

[Native original](originals/draft-3-dusk.png)

```text
Generate one original photorealistic winter landscape photograph at the highest available resolution. Wide horizontal 16:9, preferably 3840 × 2160, full image without borders. View from the height of the surrounding pine treetops, looking obliquely DOWN into a small opening in the snowy forest immediately below. In the clearing there is one small frozen pond, one small beat-up wooden dock projecting from its bank over the ice, and one small ruined wooden shack beside it. The shack is a very modest single-room outbuilding of thin, weathered grey-brown sawn boards, with visible irregular holes where boards are broken or missing. Part of its roof has visibly caved inward, with a jagged opening and broken rafters underneath the snow. It must read as a little dilapidated plank shack, never a log cabin, home or chalet. The short, narrow dock has uneven decaying boards with gaps and a sagging end. Ground, worn shack, dock and pond are close enough to see this damage. Beyond the clearing there is a long, unmistakable expanse of snow-laden pine forest receding into the distance BEFORE the mountains, then a range of snow-covered mountains in the far background. A visible setting sun on the LEFT side lights the entire scene from the left. Deep focus, natural light, realistic lens perspective, winter snow settled on surfaces according to gravity. The pond is solidly frozen. Keep the view at tree height, neither ground level nor a high-altitude overhead map. Absolutely no people, animals, tracks, paths, roads, vehicles, boats, fences, chimneys, smoke, lamps, illuminated windows, other structures, decorations, text, signatures, graphics or watermark. No fantasy effects or illustration.

A broad, layered mountain view with the eye level even with the crowns of tall pines and the lens tilted down enough to see into the broken roof. Near snow-covered pine boughs at the far sides frame a view through a gap. Place the tiny battered shack just left of center in the lower third on the left bank and the short broken dock just below it, reaching right into the frozen pond. Make the expanse of pine forest beyond the pond especially clear, ridge after ridge, with sharply defined mountains on the far horizon. The sun is half set behind the mountains on the LEFT. A narrow copper glow grazes the snow, the ice and the rough boards from the left while most of the clearing is now in cool blue evening shade. Distinguish all the dark timbers in this shade. Naturalistic contrast, subtle gradations in the snow and sky.
```
