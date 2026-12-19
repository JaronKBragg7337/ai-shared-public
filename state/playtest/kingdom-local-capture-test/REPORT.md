# Kingdom playtest

http://127.0.0.1:19391/

2026-12-18T15:02:13.067Z · Chromium touch emulation · 852 × 393 and 393 × 852 · main.mjs 2779397160a7 · world.json 59ba448cf5c2

**Incomplete run** · 1/33 rooms or outdoor stops verified with a full turn. 13 control layouts inspected.

[Original Playwright video](walk.webm)
[Short recording](highlights.mp4)
[Position, layout, times and motion samples](run.json)

## Checks needing attention

- Walk interrupted during treasury-stair. Walk budget exhausted during treasury-stair
- portrait-throne-play — stick extends outside the viewport
- landscape-throne-play — stick extends outside the viewport
- standing — stick extends outside the viewport
- hall landscape — stick extends outside the viewport
- treasury-stair landscape — stick extends outside the viewport

## Route and evidence

Time is in seconds from recording start. Turns have eight views at 45° intervals. Compare doors and gestures against the original recording.

| Stop | Expected and reached | Start | Turn | Frames |
|---|---|---:|---:|---|
| hall | hall / hall | 10.91 | 360 | [0°](frames/01-hall-000.jpg) [45°](frames/01-hall-045.jpg) [90°](frames/01-hall-090.jpg) [135°](frames/01-hall-135.jpg) [180°](frames/01-hall-180.jpg) [225°](frames/01-hall-225.jpg) [270°](frames/01-hall-270.jpg) [315°](frames/01-hall-315.jpg) |
| treasury-stair | stair / stair | 25.3 | — | [0°](frames/02-treasury-stair-000.jpg) [45°](frames/02-treasury-stair-045.jpg) |

## Motion samples

Distances are scene measurements over the sampled interval. Inspect the actual feet, loads, bodies and shadows for plausible motion.
- court at 11.39s, 2.39 game seconds

## Contact sheets

- [ui-portrait](shots-kingdom/01-ui-portrait.jpg) · unreviewed
- [ui-landscape](shots-kingdom/02-ui-landscape.jpg) · unreviewed
- [motion-court](shots-kingdom/03-motion-court.jpg) · unreviewed
- [hall-panorama](shots-kingdom/04-hall-panorama.jpg) · unreviewed

## Vision notes

Review skipped (--no-vision).


## Limits

Desktop Chromium emulates touch and viewport sizes. This does not test iPhone hardware, Safari, safe areas, or sustained phone performance. A still cannot establish gait. Check motion in the recording. Missing rooms, missing reviews and unviewed directions are open checks. Model findings are leads until reproduced.
