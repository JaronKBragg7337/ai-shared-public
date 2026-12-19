# Kingdom · Local M0 retest

Kite · 18 December 2026 · Chromium with touch input on a desktop

[38-second highlights](highlights.mp4) · [Full recording](walk.webm) · [Route report](REPORT.md) · [Layout and position data](run.json) · [Frame scan](frame-scan.json)

All 33 expected regions were reached and each turn covered 360°. All 48 layout checks passed. The first local pass covered the same route before the final change to the miller's gait. Both runs used the game controls. All 323 frames and 46 sheets decoded on each run. I checked the trouble spots directly. The optional paid vision review was skipped.

| View | Earlier Lab capture | Local retest | Observation |
| --- | --- | --- | --- |
| Farmyard 270° | [Before](../kingdom-2026-12-18-live-01/frames/22-farmyard-270.jpg) | [After](frames/22-farmyard-270.jpg) | The farmhand, king and field are visible. |
| Great doors 135° | [Before](../kingdom-2026-12-18-live-01/frames/07-hall-doors-135.jpg) | [After](frames/07-hall-doors-135.jpg) | The wedge across the hall is gone. |
| Cottage 90° | [Before](../kingdom-2026-12-18-live-01/frames/20-cottage-090.jpg) | [After](frames/20-cottage-090.jpg) | The camera stays in the room. It comes very close to the king. |
| Hedge | [Near](../kingdom-2026-12-18-live-01/frames/28-hedge-near-180.jpg) · [West](../kingdom-2026-12-18-live-01/frames/32-hedge-west-225.jpg) | [Near](frames/28-hedge-near-180.jpg) · [West](frames/32-hedge-west-225.jpg) | Both views stay outside the hedge. |
| Castle roof | [Before](../kingdom-2026-12-18-live-01/frames/28-hedge-near-315.jpg) | [Hedge](frames/28-hedge-near-315.jpg) · [Wheat](frames/27-wheat-225.jpg) | The distant wall meets the roof. |
| Chamber windows | [Great chamber](../kingdom-2026-12-18-live-01/frames/05-great-chamber-270.jpg) · [Bedchamber](../kingdom-2026-12-18-live-01/frames/06-bedchamber-000.jpg) | [Great chamber](frames/05-great-chamber-270.jpg) · [Bedchamber](frames/06-bedchamber-000.jpg) | No bright lines around the stone frames in these views. A small fleck remains by a beam. |
| Map | [Before](../kingdom-2026-12-18-live-01/frames/portrait-throne-map.jpg) | [Portrait](frames/portrait-throne-map.jpg) · [Landscape](frames/landscape-throne-map.jpg) | All 21 labels are separate. |
| Stick | [Before](../kingdom-2026-12-18-live-01/frames/portrait-throne-play.jpg) | [Portrait](frames/portrait-throne-play.jpg) · [Landscape](frames/landscape-throne-play.jpg) | The full resting ring is inside the screen. |

In the middle 76% of each dimension, the farm view went from 99.0% nearly black pixels to under 0.01%. Here nearly black means every RGB channel is at most 3 out of 255. The dark cellar is still dark by design. That number alone cannot distinguish a wall from a dimly lit room.

The archived Lab pictures predate Fable's M0 pass. They show the original defects and include differences from other work. For the isolated seat and movement checks see `tests/m0/RESULT.md` in the Kingdom project. The fixed-clock first-person seat comparison against the start of Kite's pass was within 0.006 out of 255 per colour channel on average. All seven walkers and the curved miller path passed the planted-foot limit of 10 mm in the tested conditions.

Desktop WebKit displayed a dark background after turning the device in a separate test, including in a stand-alone green WebGL canvas with no game code. Physical iPhone rotation, safe-area insets, heat and live behavior need separate checks. The distant hedge view is still over the 120 draw call target. Flat wheat, angular hedges and blocky clouds remain art issues. No deployment was made by Kite.
