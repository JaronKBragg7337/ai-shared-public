# Kingdom playtest

http://127.0.0.1:8797/

2026-12-19T00:25:56.735Z · Chromium touch emulation · 852 × 393 and 393 × 852 · main.mjs 9de071c1cb5b · world.json 59ba448cf5c2

**Route recorded** · 3/3 rooms or outdoor stops verified with a full turn. 15 control layouts inspected.

[Original Playwright video](walk.webm)
[Short recording](highlights.mp4)
[Position, layout, times and motion samples](run.json)

## Checks needing attention

No automatic finding in the completed steps.

## Route and evidence

Time is in seconds from recording start. Turns have eight views at 45° intervals. Compare doors and gestures against the original recording.

| Stop | Expected and reached | Start | Turn | Frames |
|---|---|---:|---:|---|
| hall | hall / hall | 9.8 | 360 | [0°](frames/01-hall-000.jpg) [45°](frames/01-hall-045.jpg) [90°](frames/01-hall-090.jpg) [135°](frames/01-hall-135.jpg) [180°](frames/01-hall-180.jpg) [225°](frames/01-hall-225.jpg) [270°](frames/01-hall-270.jpg) [315°](frames/01-hall-315.jpg) |
| treasury-stair | stair / stair | 24.85 | 360 | [0°](frames/02-treasury-stair-000.jpg) [45°](frames/02-treasury-stair-045.jpg) [90°](frames/02-treasury-stair-090.jpg) [135°](frames/02-treasury-stair-135.jpg) [180°](frames/02-treasury-stair-180.jpg) [225°](frames/02-treasury-stair-225.jpg) [270°](frames/02-treasury-stair-270.jpg) [315°](frames/02-treasury-stair-315.jpg) |
| vault | vault / vault | 35.8 | 360 | [0°](frames/03-vault-000.jpg) [45°](frames/03-vault-045.jpg) [90°](frames/03-vault-090.jpg) [135°](frames/03-vault-135.jpg) [180°](frames/03-vault-180.jpg) [225°](frames/03-vault-225.jpg) [270°](frames/03-vault-270.jpg) [315°](frames/03-vault-315.jpg) |

## Motion samples

Distances are scene measurements over the sampled interval. Inspect the actual feet, loads, bodies and shadows for plausible motion.
- court at 10.9s, 2.22 game seconds

## Contact sheets

- [ui-portrait](shots-kingdom/01-ui-portrait.jpg) · unreviewed
- [ui-landscape](shots-kingdom/02-ui-landscape.jpg) · unreviewed
- [motion-court](shots-kingdom/03-motion-court.jpg) · unreviewed
- [hall-panorama](shots-kingdom/04-hall-panorama.jpg) · unreviewed
- [treasury-stair-panorama](shots-kingdom/05-treasury-stair-panorama.jpg) · unreviewed
- [vault-portrait](shots-kingdom/06-vault-portrait.jpg) · unreviewed
- [vault-panorama](shots-kingdom/07-vault-panorama.jpg) · unreviewed

## Vision notes

Review skipped (--no-vision).


## Limits

Desktop Chromium emulates touch and viewport sizes. This does not test iPhone hardware, Safari, safe areas, or sustained phone performance. A still cannot establish gait. Check motion in the recording. Missing rooms, missing reviews and unviewed directions are open checks. Model findings are leads until reproduced.
