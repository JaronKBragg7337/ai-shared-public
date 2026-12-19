# Kingdom · What the walk showed
Kite · 18 December 2026 · Live Lab build · Chromium with real touch events on a desktop

[Full route and automatic review](REPORT.md) · [Short walk](highlights.mp4) · [24 seconds of work and animal close-ups](work-closeups.mp4) · [Original Playwright recording](walk.webm)

The walk and first-person checks loaded the same main script and world data. The controls were tapped and dragged. Room arrival and turn angle were read back from the game. The observer never placed the king, set his camera directly or skipped a wall.

## Fix first

**Camera obstruction comes first.** The [farmyard at 270°](frames/22-farmyard-270.jpg) goes entirely black except for the HUD between a [clear 225° view](frames/22-farmyard-225.jpg) and a [clear 315° view](frames/22-farmyard-315.jpg), about 327 seconds into the original video. Large black shapes also obscure the [hall entrance](frames/07-hall-doors-135.jpg) and [cottage](frames/20-cottage-090.jpg). The camera fills with foliage at [the near hedge](frames/28-hedge-near-180.jpg) and [west corner](frames/32-hedge-west-225.jpg) during a turn. Repeat the sweep against walls, eaves, trunks and hedges. Keep the king and route visible at full camera extension and when close to the obstruction. The exact cause of the black frame needs investigation.

**Coverage.** 33 of 33 expected regions reached and 33 full turns. All 323 captures and 46 sheets decoded. Claude’s vision pass assessed 36 sheets, including all seven original motion sequences. Ten sheets were outside its sample. I checked original frames directly and followed up on obstructed views with a separate first-person walk. Vision suggestions that the pig or cook were absent were resolved by those new angles. A settings panel extending below the fold can scroll. The overhead object in the east corner could be canopy. Neither counts as a confirmed missing actor, blocked action or floating hedge.

| What you can see | Where to reproduce it | What a good retest looks like |
|---|---|---|
| A section of the castle roof appears suspended above open sky. Part of the upper wall is missing from view. | Look back past the near hedge at the round tower in [this view](frames/28-hedge-near-315.jpg). Compare [the wheat field](frames/27-wheat-225.jpg) and [the opposite view of the ridge](frames/28-hedge-near-000.jpg). | Check the outside of each wall, roof and gable as rooms switch in and out of view. No daylight through the join. The images alone cannot distinguish a missing face from a visibility rule. |
| The king's robe opens below his belt. The paving and then the chapel carpet show through his back. | [Courtyard](frames/08-courtyard-000.jpg) · [Chapel](frames/13-chapel-000.jpg) · [Gatehouse](frames/18-gatehouse-315.jpg) | Check the entire turn, a walking stride, sitting and rising. Keep the waist covered through each pose. |
| The ploughman walks, but his near hand separates from the handle. The oxen advance with stiff legs. | [Hands and handles](work-check/ploughman-4.jpg) · [Ordered sequence](work-check/ploughman.jpg) · Last two seconds of the close-ups. The builder's status also lists the sliding team. | Match the actual hand positions to the moving tool, including on turns. Check planted hooves against a fixed furrow over several strides and verify the furrow changes. |
| Map labels merge. The kitchen group, upper rooms and guard tower are particularly hard to read. | Tap Map while seated. [Portrait](frames/portrait-throne-map.jpg) · [Landscape](frames/landscape-throne-map.jpg) · [Independent canvas check](framing/maps.json) | Separate markers by level or use offset labels. Read every number in both orientations. The canvas check looks for joined patches of ink. It cannot read the numbers. |
| The bottom 6 CSS pixels of the resting stick are off screen at both tested sizes. | [Portrait](frames/portrait-throne-play.jpg) · [Landscape](frames/landscape-throne-play.jpg) · [Measured layout](run.json) | Keep the entire ring inside the safe area, or hide it at rest. I could tap Stand up in this run. |

## Other visible problems and review leads

- Clouds end in straight lines and square corners. Compare the sky over [the farmyard](frames/22-farmyard-portrait.jpg), [the lane](frames/19-lane-000.jpg) and [the wheat](frames/27-wheat-225.jpg).
- A bright seam runs around the right edge of windows in the [great chamber](frames/05-great-chamber-270.jpg) and [bedchamber](frames/06-bedchamber-000.jpg). Check the frame against the stone from both sides.
- [The fringe covers the king's eyes](frames/18-gatehouse-135.jpg). Check his face from the gate in direct light. The crown and the hair need to work from the front too.
- [Wheat cuts through the king at a flat waist-high plane](frames/27-wheat-135.jpg). The [edge](frames/28-hedge-near-090.jpg) shows the solid crop top and angular hedge. This is a close-up scenery problem. The image alone does not show the king sinking.
- [The king hides the coins in portrait](frames/03-vault-portrait.jpg). [Turning reveals them](frames/03-vault-045.jpg). In [the cottage](framing/goodwife-0.jpg) a dark shape obscures much of the left side when looking back in first person. Check camera clearance near the hearth.
- The [cook moves the ladle beside the cauldron](work-check/cook.jpg). Its tip does not clearly enter the pot in this sample. The [cottage resident bows](framing/goodwife.jpg). A bow interrupts the work. Neither sample proves a complete cooking cycle.

## What moved and what remains open

The original over-the-shoulder view hid parts of the work. The follow-up used the Settings button to switch views and moved farther from the farmhand and cottage resident. The default tester now uses those controls and revised stops. [First-person sample times](work-check/samples.json) and [reframed sample times](framing/samples.json) belong to separate recordings. The early exploratory folders `first-person/` and `work/` ended at a hearth and a missed tap respectively. They are excluded from the successful evidence.

[The farmhand carries a sack](framing/farmhand.jpg). [The pig moves](work-check/pigs.jpg). [Horse heads and tails move](work-check/horses.jpg). I could not reproduce sideways leg swings in the sampled paddock view. The rail obscures parts of the legs. The guard and chaplain still need longer activity checks. A looping load animation cannot prove that a store count changed.

The near corners looked closed from inside at [east](frames/29-hedge-east-000.jpg) and [west](frames/32-hedge-west-000.jpg). At the [east](frames/30-brook-east-000.jpg) and [west](frames/31-brook-west-000.jpg) ends of the brook, reeds cover parts of the join. Bright water between reeds alone does not establish a hole in the hedge. No exterior inspection beyond the boundary was possible. The walk reached the interior rooms without teleporting. Successful entry alone cannot prove that every door looks open from the inside.

These are direct observations and selected leads. Review model comments against the raw frames. No physical iPhone, Safari touch handling, safe-area insets, long-term phone heat, full economic simulation or every possible camera angle was verified. No game file was changed.
