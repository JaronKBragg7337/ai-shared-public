# Kingdom playtest

http://127.0.0.1:8797/

2026-12-19T01:47:07.935Z · Chromium touch emulation · 852 × 393 and 393 × 852 · main.mjs 56947e269848 · world.json 59ba448cf5c2

**Route recorded** · 7/7 rooms or outdoor stops verified with a full turn. 20 control layouts inspected.

[Original Playwright video](walk.webm)
[Short recording](highlights.mp4)
[Position, layout, times and motion samples](run.json)

## Checks needing attention

No automatic finding in the completed steps.

## Route and evidence

Time is in seconds from recording start. Turns have eight views at 45° intervals. Compare doors and gestures against the original recording.

| Stop | Expected and reached | Start | Turn | Frames |
|---|---|---:|---:|---|
| field-gate | lane / lane | 33.3 | 360 | [0°](frames/01-field-gate-000.jpg) [45°](frames/01-field-gate-045.jpg) [90°](frames/01-field-gate-090.jpg) [135°](frames/01-field-gate-135.jpg) [180°](frames/01-field-gate-180.jpg) [225°](frames/01-field-gate-225.jpg) [270°](frames/01-field-gate-270.jpg) [315°](frames/01-field-gate-315.jpg) |
| farmyard | fyard / fyard | 51.85 | 360 | [0°](frames/02-farmyard-000.jpg) [45°](frames/02-farmyard-045.jpg) [90°](frames/02-farmyard-090.jpg) [135°](frames/02-farmyard-135.jpg) [180°](frames/02-farmyard-180.jpg) [225°](frames/02-farmyard-225.jpg) [270°](frames/02-farmyard-270.jpg) [315°](frames/02-farmyard-315.jpg) |
| barn | barn / barn | 77.31 | 360 | [0°](frames/03-barn-000.jpg) [45°](frames/03-barn-045.jpg) [90°](frames/03-barn-090.jpg) [135°](frames/03-barn-135.jpg) [180°](frames/03-barn-180.jpg) [225°](frames/03-barn-225.jpg) [270°](frames/03-barn-270.jpg) [315°](frames/03-barn-315.jpg) |
| paddock | fyard / fyard | 89.41 | 360 | [0°](frames/04-paddock-000.jpg) [45°](frames/04-paddock-045.jpg) [90°](frames/04-paddock-090.jpg) [135°](frames/04-paddock-135.jpg) [180°](frames/04-paddock-180.jpg) [225°](frames/04-paddock-225.jpg) [270°](frames/04-paddock-270.jpg) [315°](frames/04-paddock-315.jpg) |
| sty | fyard / fyard | 101.72 | 360 | [0°](frames/05-sty-000.jpg) [45°](frames/05-sty-045.jpg) [90°](frames/05-sty-090.jpg) [135°](frames/05-sty-135.jpg) [180°](frames/05-sty-180.jpg) [225°](frames/05-sty-225.jpg) [270°](frames/05-sty-270.jpg) [315°](frames/05-sty-315.jpg) |
| plough | fallow / fallow | 125.29 | 360 | [0°](frames/06-plough-000.jpg) [45°](frames/06-plough-045.jpg) [90°](frames/06-plough-090.jpg) [135°](frames/06-plough-135.jpg) [180°](frames/06-plough-180.jpg) [225°](frames/06-plough-225.jpg) [270°](frames/06-plough-270.jpg) [315°](frames/06-plough-315.jpg) |
| wheat | roam / roam | 150.55 | 360 | [0°](frames/07-wheat-000.jpg) [45°](frames/07-wheat-045.jpg) [90°](frames/07-wheat-090.jpg) [135°](frames/07-wheat-135.jpg) [180°](frames/07-wheat-180.jpg) [225°](frames/07-wheat-225.jpg) [270°](frames/07-wheat-270.jpg) [315°](frames/07-wheat-315.jpg) |

## Motion samples

Distances are scene measurements over the sampled interval. Inspect the actual feet, loads, bodies and shadows for plausible motion.
- farmhand at 54.27s, 10.71 game seconds, worker displacement up to 8.47 m, sack 8.47 m
- horses at 90.45s, 2.22 game seconds
- pigs at 102.74s, 2.21 game seconds
- ploughman at 126.24s, 1.78 game seconds, worker displacement up to 0.99 m, ox 0.99 m

## Contact sheets

- [ui-portrait](shots-kingdom/01-ui-portrait.jpg) · unreviewed
- [ui-landscape](shots-kingdom/02-ui-landscape.jpg) · unreviewed
- [field-gate-portrait](shots-kingdom/03-field-gate-portrait.jpg) · unreviewed
- [field-gate-panorama](shots-kingdom/04-field-gate-panorama.jpg) · unreviewed
- [farmyard-portrait](shots-kingdom/05-farmyard-portrait.jpg) · unreviewed
- [motion-farmhand](shots-kingdom/06-motion-farmhand.jpg) · unreviewed
- [farmyard-panorama](shots-kingdom/07-farmyard-panorama.jpg) · unreviewed
- [barn-panorama](shots-kingdom/08-barn-panorama.jpg) · unreviewed
- [motion-horses](shots-kingdom/09-motion-horses.jpg) · unreviewed
- [paddock-panorama](shots-kingdom/10-paddock-panorama.jpg) · unreviewed
- [motion-pigs](shots-kingdom/11-motion-pigs.jpg) · unreviewed
- [sty-panorama](shots-kingdom/12-sty-panorama.jpg) · unreviewed
- [motion-ploughman](shots-kingdom/13-motion-ploughman.jpg) · unreviewed
- [plough-panorama](shots-kingdom/14-plough-panorama.jpg) · unreviewed
- [wheat-panorama](shots-kingdom/15-wheat-panorama.jpg) · unreviewed

## Vision notes

Review skipped (--no-vision).


## Limits

Desktop Chromium emulates touch and viewport sizes. This does not test iPhone hardware, Safari, safe areas, or sustained phone performance. A still cannot establish gait. Check motion in the recording. Missing rooms, missing reviews and unviewed directions are open checks. Model findings are leads until reproduced.
