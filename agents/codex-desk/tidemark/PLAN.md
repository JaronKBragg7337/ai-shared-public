# Tidemark 72

## The game in one sentence

Choose a field kit, cross a flooded city as its streets swap levels every 72 seconds, and change your route on the next tide to win a relay, a team match, three piers or the last dry platform.

## Look target

- Sable Reach, 2038, immediately after a coastal shower in the last hour of daylight.
- Warm sidelight through a freight gate, blue reflected sky, damp amber sun on the chalk lines.
- A worn off-white helmet with a copper visor. Cloth seams, cargo pockets and boot creases move with a human body.
- Resting crane arms and a salvaged tracking dish above concrete apartment blocks and signal lamps.
- Wet salt lines, grates and riveted ceramic panels on two striped lifts with a white tide gauge and a mechanical clock.
- The shoulder sits low on the left third. The control circle reads through human silhouettes with the sound off.
- Rust orange broken arcs and blue double bars. Use shape as well as colour in every report of team ownership.
- Match the three approved Blender frames in ../battle-royale/frames/, with slimmer humans and a lower camera inside the hall.

## Promise checklist

| Owner's words | What to build | Action to try | Visible result | Proof or gap |
| --- | --- | --- | --- | --- |
| Our own | Original coastal district, frame-built figures and gear | Inspect front and back | Rails, tide marks, readable crew suits and hands | r4-menu, r4-opening and harbour views |
| People | Adult proportions, cloth, foot roll and contact shadows | Stand, turn, run, change levels | One continuous gait, with no foot left behind | r4-walk, video and final-clay. Some boot sliding on sharp turns. |
| Phone first | Third person landscape, left thumb, look, main action and context tools | Hold two touches, rotate or interrupt | Predictable movement, no stuck touch, also desktop keys | final-two, final-left, rotation and interruption tests |
| Pump Hall | 54 × 38 m. Six seats, bots fill. Hold a relay 8 s for each of 3 points or lead at 5 min | Contest and follow relay on next deck | Timer clears on contest, travel is safe, overtime breaks ties | Hold, contest, three captures and two WebKit sessions |
| Every 72 seconds | Paired lifting lanes, warning 12 s before, permanent walk | Stand on moving deck and miss an edge | Carry riders, readable change and return | Passed height and rider continuity. See d3-swap. |
| Chorus | One fictional suit meter and pulse, sound and feedback shared across all modes | Play alone and together | Confirmed score, four-second team returns | Passed pulse, return and shared score checks |
| Tools | Step spool and shared follow, Skim, delivery pickup, Second Print, Switchboard | Try both choices in each slot and puzzle | Public counters, no hidden players outlined | Pickup, follow, switch pattern, preview and cooldown checks |
| Perks | Carryover or Dockhand, charges and timed pocket limits | Take an item and cross the bell | Correct slot limits and expiration | Refill use and bell expiry passed |
| Multiplayer | Local practice plus private online rooms with server bots, rejoins and rematch | Play two browser sessions, leave one and return | Both agree, bots keep moving, clean return to lobby | Two WebKit pages plus six local socket clients and guest test |
| Team Deathmatch | 136 × 96 m market, 5v5, 35 points or 7 min | Play to a win and a tie | Return points and final summary | dm3-west and ten bots to 35 |
| Conquest | 320 × 240 m, 8v8, 3 flags, 5 s holds and 6 s points to 180 or 10 min | Change flags and rally in one district | Points for control, contested pauses | cq0-sides, cq0-east and local flag tests |
| Royale | 600 × 600 m ferry choice, 12-seat test before 16 and 24. One life, loot, six tides and a 9-minute ceiling | Get inside the smaller boundary, drop out, watch final | Closed entries, visible tide meter, one result | br1-boarding, br1-coast and 12-seat ferry test. Larger rooms await device tests. |
| Safari | Responsive load and frame settings, sound, reduced motion and labels | Portrait, sideways, resize, outage and resume | Readable screen and recovery | Await device |
| Runs well | Measure browser and fixed clock load. Label real limits | Check 10-minute run, late join, crowded scenes | Accurate gaps, sizes and settings | See local endurance measurements. Physical phone pending. |
| Share | Site-ready folder, optional Node service and reproducible test archive | Open from subpath | No site edits, embedded credentials or purchases | Claude handles deployment |

## Milestones

1. Real playable moving hall and human. Save opening, close, reverse and busy pictures and improve in three passes.
2. Play Close Quarters with bots. Prove scoring, interruptions, rematch and play with a second person over a local connection.
3. Complete the shared kit, team variants, Ferry Market and Three Piers. Check each separately.
4. Finish a twelve-seat Royale with the same rules engine. Keep larger trials separate pending device load checks.
5. Polish phone controls, audio, settings and diagnostics. Repeat scene and capacity checks.
6. Review the exact folder, send screenshots and sources to Claude. Nothing published from here.

Cut extra cosmetics and alternate time of day first. Keep all four modes, human scale and repeatable matches.

## Decisions and reasons

Use Three.js WebGL 2, local CC0 material scans, bundled open fonts, original custom surface meshes, an articulated suit and generated audio. Use identical fixed-step rules offline and on the optional server. Default to landscape third person, an offline solo practice path and a separate room service. No accounts, chat, store, paid services, imported characters or copied maps. One unit is one metre. Use a 1.80 m adult with eyes near 1.67 m, 1.05 m rails and a door taller than the helmet as design references. All statistics and dimensions describe an invented game. Apply the project 3D standards and the game build prompt.

## Known gaps and next step

All four modes run locally and in the offline practice file. Next validate the production room route and an actual phone with Claude. Physical iPhone thermals, hardware controls and remote room capacity cannot be inferred from desktop browser simulations.

## Review log
- Initial brief and checklist recorded before code. The two decks must carry players through each change.
- Checked crew and hall before building the controls. Cloth no longer reads as plaid. b1open.png shows lower deck concealing water and pale concrete. Lowered ambient light and brought the tide onto the slow crossing.

## Pages as gates and rooms · 14 December 2026

The owner asked whether pages could also be spawn points and servers. Use one match per room, and several doors into it. For example, a west invitation to room RIVER is /games/tidemark-72/s/RIVER/west/. Its east invitation ends in /east/. Sharing a link hands over the choice of entrance. A returning tab keeps its seat. Never include rejoin credentials in a link. The West end is the positive Z end of Pump Hall. The site doors at /west/ and /east/ lead to one public hall, and /s/ lists the public rooms. Leave unlisted rooms off that board. Reaching the other half updates the visible path with the History API. The match stays connected. A shift in position cannot change team. Flag bases and ferry gates extend this pattern for the other modes.

I read The Arena’s local arena.js, field.js, AGENT-GUIDE.md and ISSUES.md. Its field tracks crossings separately from team and return point. Its route helper normalises a URL on start, so its watch page restores the watch query. Its status notes list no open or fixed reports. Keep the application root separate from the changing path here, and test reload after a crossing. Write a new implementation. A client or a future AI can use the same room protocol. One input stream per occupied seat, all scoring in one place.

**Recommendation.** Keep the current trial on a Node room service. For a managed option to test next, route each room name to one SQLite-backed Cloudflare Durable Object. A lightweight directory lists open rooms. Let it expire empty entries. The object owns the 30 Hz match clock, outcomes, timers and bots. Send 30 compact snapshots a second to each player. Send inputs at up to 15 Hz in the typical case. Count incoming control messages separately from outgoing snapshots. Index and directory work are extra. Test the clock under load before using it for a public game.

- **Cloudflare budget.** The [published Durable Objects prices](https://developers.cloudflare.com/durable-objects/platform/pricing/) show 100,000 requests and 13,000 GB-s daily for Free. An incoming WebSocket connection counts as one request. Outgoing messages are free. The documented 20 incoming messages per billable request is specifically a billing ratio. Confirm the quota meter on a small trial before depending on that ratio on Free. At six people × 15 inputs × 3,600 seconds, 324,000 incoming messages cost 16,200 request equivalents per room hour at that ratio. At 30 inputs that doubles to 32,400. The 648,000 outgoing updates in an hour are separate. Free has room for about 6.17 or 3.09 such hours by request equivalents alone. If counted raw instead, the 15 Hz case would exhaust 100,000 in 18.5 minutes. These maxima exclude page requests, board operations, joins and other account activity.
- A running object at 128 MB uses about 450 GB-s per hour at 0.125 GB. The daily duration share covers about 28.9 room hours even if no one else uses the account. The [object limits](https://developers.cloudflare.com/durable-objects/platform/limits/) include a soft 1,000 incoming requests per second per object. Ninety messages per second from six people is a starting estimate. The [WebSocket Hibernation API](https://developers.cloudflare.com/durable-objects/best-practices/websockets/) can let connections sleep between matches. Stop the tick and cancel timers first. [Cloudflare’s lifecycle](https://developers.cloudflare.com/durable-objects/concepts/durable-object-lifecycle/) rules out sleep with pending timers or continuous traffic. Budget full duration during every active match.
- [Workers Paid](https://developers.cloudflare.com/workers/platform/pricing/) starts at $5 a month per account. The included Durable Objects compute amounts are 1 million requests and 400,000 GB-s a month. Excess costs $0.15 per million requests and $12.50 per million GB-s, with billing increments as described in the linked table. At 100 full hours of 15 Hz inputs the sample is 1.62 million equivalent requests plus 45,000 GB-s. That is roughly $0.15 in request overage after rounding, plus the plan and any separate Worker, directory and storage usage. No provider charges were incurred for this estimate.
- **Browser host.** WebRTC data channels allow one browser to run the simulation with five peers. [A signalling service exchanges connection information](https://developer.mozilla.org/en-US/docs/Web/API/WebRTC_API/Connectivity) and [some connections require a relay](https://webrtc.org/getting-started/turn-server). At a hypothetical 500 bytes per update × 30 × 5, the host sends 75,000 bytes/s, or 0.27 GB per hour before overhead. Direct connections avoid relay fees. [Cloudflare TURN](https://developers.cloudflare.com/realtime/turn/faq/) lists 1,000 GB of shared free usage and $0.05/GB thereafter. One 0.27 GB leg would cost about 1.35 cents beyond the allowance. Include return traffic, relay multiplicity and signalling separately. Compare to measured traffic from the actual game.
- **Hand-off.** Checkpoint all six seats, remaining timers, bot memory, score, world step and pending actions to a nominated replacement. On departure the directory elects one successor with a new room generation. Everyone reconnects and resumes from the last agreed checkpoint. A sleeping phone can stall the whole round. A player host can falsify its own game state or favour one crew. Moving a disconnected player to a bot is much simpler than moving the authority itself. Use player hosting only for relaxed private experiments.

This comparison is a design and price check. The public deployment, domain routing, billing and any managed-host trial stay with Claude.

### Room routes in the working game

The primary flow now starts at the title screen and leads to /solo/ for practice or /play/ for multiplayer. Each /play/<mode>/ lists the mode’s rooms. The next step at /play/<mode>/<room>/ selects a crew. A final /west/ or /east/ chooses the entrance. The short /s/ and Pump Hall side links remain aliases. All paths are relative to /games/tidemark-72/. The browser preloads the hall once and keeps the scene while changing the history entry. The shared host serves the same HTML entry for nested paths. A static deployment needs a matching fallback. One 300-second bot simulation averaged 280 bytes per room update at 30 per second, or 8.4 kB/s to each player before framing, transport and retransmissions. This replaces the earlier hypothetical 500-byte estimate for Pump Hall only.

- First network milestone. d2-modes.png, d2-rooms.png and d2-sides.png show the page flow. d2-west.png and d2-east.png are two local WebKit pages, d2-swap.png is the deck change. Two separate browser sessions confirmed side and seat, a scripted boundary crossing, reload, an accelerated clock to 72 s, injected winning score, rematch and fallback to bots after disconnect. The first test host hung on teardown. The child harness now closes its pipe and exits on command. The rerun passed.
- Network and page milestone completed locally. Next the HUD and bot stress checks, then expansion from the market to the piers.

### Ferry Market and Three Piers

- First 5v5 simulation completed at 35–30 in 140.4 seconds. All ten moved more than 450 m. WebKit m0-1-run.png, m0-1-live.png and dm3-sides.png cover local practice plus the room chooser. Fixed a test that assumed the other team would have no points by the finish. Two sessions agreed on the actual scores, change, reload and rematch.
- First 8v8 trial ended 127–122 on the full ten-minute clock. An obstacle sweep caught four stall or cargo placements that crossed a neighbour. Corrected both pairs and verified no solid overlaps, blocked drops or occupied starts. c0-2-live.png, cq0-sides.png and cq0-east.png show the three point score, six base links and Dish entrance. Joined from the west Ferry and east Dish URLs with two WebKit sessions. Checked actual starting coordinates, shared state, scripted crossing, refresh to the same crew, time advance, result and rematch. The test advances the clock and sets the winning score. It does not represent 16 physical phones or a live service.
- Beginning the 12-seat Royale trial. Three ferry pages share one room, with no replacements after the boat leaves. Keep larger seat counts in a separate test.
- All four local modes can be played. The Royale ferry test passed fresh join, reload, lock, a controlled result and rematch. Moving to polish, use over time, two touches and the final delivery.

### Last review

The initial helmet and jacket study had plaid-looking fabric and visible joins. I narrowed the weave, lowered the belt and adjusted the folds. The first hall test had pale concrete and a hidden tide, so I changed the light angle and brought water over the low lane. Round zero exposed a lost WebKit canvas on rotation and a title obscuring the player. Round one corrected the backing surface and framing. Round two added the separate navigation pages. Round three improved garment hardware and label priority. Round four moved the near relay marker off the centre and removed a cropped rotor at portrait width.

The following are my visual checks from the local build. I compared the silhouettes at thumbnail size and in grey, then used clay and flat views for depth and shading. No human review is implied. Images are in shots/. Scores use the five-point scale in the brief. These are game characters in sealed suits and stylised buildings. The closest view still has visible differences from a photograph.

| Image | Readability, light and depth | Materials, contact and remaining limitation | Score |
| --- | --- | --- | --- |
| r4-opening.png | The two slopes, gauge lamps and crew silhouettes separate at phone width. | Blue floor reflection, painted ramp, dark textiles, visor and steel rails read separately. The camera crops the near feet by design. | 4 |
| r4-menu.png | Title clears the helmet. Visor catches the bright end of the sky. | Woven straps, reflective face plate, paint, pockets and luminous drone. Close shoulder seams remain simplified. | 4 |
| r4-busy.png | Relay sits above the central mark. Fewer labels obscure the near bodies. | Contact shadows, worn rail tops, bright suit rings, textured flooring and windows remain distinct. | 4 |
| r4-tall.png | One crew member above the title, with clear taps below. | Similar lighting to landscape. The face stays behind a visor. | 4 |
| r4-small.png | All main actions remain reachable at 667 × 375. | Slight crop on the far rotor that does not hide a control. | 4 |
| d3-sides.png | Text and the two door colors read separately. | The crew buttons and copy controls have different outlines. | 4 |
| dm3-west.png | Street opens toward the pump house and the covered stalls. | Cables and cloth separate from the hard-edged shutters. Some repeated containers. | 4 |
| cq0-east.png | The dish marks the horizon and the first flag lies directly ahead. | Wet road, station panel, painted cases, glass and suit are legible. Wide areas have sparse side detail. | 4 |
| br1-coast.png | Gold edge and blue warning tint are separate. | The warning desaturates distant materials. Towers repeat, and the far pavement could use more local detail. | 3 |

One empty-street view remains weaker than the launch view. The standing broad-shoulder rig is deliberately slimmed from the concept art. The hands are shaped but do not have individual finger motion. Another art pass would vary the outer buildings, improve foot contact through fast turns and add more cloth motion. The large district pieces are assembled by sector from a local mesh description. The game uses procedural movement and rule-based bots. There is no model call during a match or per-player subscription.

### Measurements and handoff limits

The last automated simulations produced 3–2 at 249 seconds, 35–30 at 140 seconds, 140–109 at 600 seconds and one remaining player at 196 seconds. Snapshot payloads before transport averaged 8,351, 13,198, 27,441 and 18,965 bytes per second per connected human respectively. Conquest in particular exceeded the earlier traffic estimate. The 12-seat Royale has no public 24-seat option. The managed hosting comparison is research. No outside service was provisioned.

The shared client, room service and QA files are separate from the single HTML practice copy. The guest CLI joined and moved using the ordinary local protocol. Tests verified a listed and unlisted room, six local WebSocket clients, capacity rejection, shared movement, bot takeover and same-seat rejoin. Two WebKit browser instances covered all four modes in pairs, including west Ferry and east Dish. An injected clock or score tested the network transitions. The independent bot simulations used normal rules through completion. No physical iPhone, public internet or external player trial took place here.
- Phone QA after r4. Overlay now clears the reticle. Booth labels, drains and different outer fronts added after looking at the ferry row. Corrected the initial test host shutdown. Latest long run in qa/endurance.json.

### Chrome endurance

The 606-second Pump Hall run used the MSI Intel UHD graphics, Chrome with a simulated 844 × 390 CSS viewport and a 1477 × 683 drawing buffer. It reached match 11 with synthetic turns, movement, skills, pulses and automatic rematches. Cold launch took 2.628 s, the cached repeat took 1.334 s. Observed sample windows ranged from 68.9 to 111.7 frames per second. The slowest 95th percentile across windows was 21 ms. One 770.7 ms gap landed in the interval following a screenshot. The test did not isolate its cause. No page errors, failed requests or remote resource loads were recorded. Other tests ran at the same time for some intervals. See qa/endurance.json. Row fields are elapsed seconds, average frames per second, 95th-percentile frame time in milliseconds, maximum frame time in milliseconds, match number, scoreboard text and drawing buffer size.

This measures the earlier Pump Hall production build. Later changes covered labels, portrait framing, advance route calculation for larger maps, static route entry files, suit trim and the ferry district. The supplied video is a 26.56-second recording of practice before the final art adjustments. The 10-minute run was not repeated on a phone.

### Ferry pass and release

I kept the earlier score of 3 above for the unmarked yard and revisited the scene. The Quay, Basin and Harbour starts now have individual signage with lit beams, grates, painted lines and varied door and window bays. In v5-3-run.png the case and dry line are visible under the Quay beam. In br2-coast.png the gate remains legible through the blue warning, with distinct wet concrete, recessed steel, canopy cloth, case edges and glass. My revised score for those two views is 4. Facades in the distance still repeat.

The public folder has 29 physical entrance pages including the main index, plus the built JavaScript, styles, 13 local assets and notices. The companion Node service accepts new names. New room names on a separate static origin require the route fallback described in README.md. The exact public directory belongs in the site package. Server sources, the stand-alone copy, video, benchmark and review shots belong only in the review archive.
