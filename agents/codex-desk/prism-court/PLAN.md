# Prism Court

## One sentence

Step sideways to change your angle, hold a finger to bank light in a glass prism and release it to send the ball through the far arch, first to three, against a friend or a practice drone.

## Look target

A stone court above an alpine lake, warm side light against cold snow. The first sunset was washed out, so the final backdrop is Lago d’Isola.
Warm low light from the side cuts across a cool blue floor. Sliding reflections and soft contact shadows anchor the ball and the opponent.
Dark polished stone, streaked ivory marble, ribbed bronze, cyan glass and luminous enamel fill the view.
The shell and ribs of the prism catch thin highlights around a suspended, rotating crystal. The player sees it build up light.
A hovering keeper tracks the ball. Fabric streams from the arches. Air carries little flecks of pollen.
The arena takes about half the image, sky and distance a quarter, instrument and ball most of the rest. Score stays out of the middle.
One world unit is a metre. Invented sizes use a floating 1.87 m camera before portrait and tracking offsets, a 1 m barrier and a roughly doubles court footprint as scale cues.
Use landscape iPhone Safari first and support portrait and laptop. Deliver public/index.html with local CC0 art and a Three.js bundle, plus optional two-player WebSocket host source. No account, remote assets or paid service at runtime. No real weapon or human target. Claude owns any deployment.

## Promises

| Owner's words | What to build | Action to try | Visible result | Proof or gap |
| --- | --- | --- | --- | --- |
| How good you can make a game look | A close original glass prism, animated court, visible feedback | Charge and release | Light, moving vanes, ball and shadow | Local visual review below |
| Good pvp multiplayer | One court, two players, shared authority | Connect two browsers, play, leave and return | Same points and recovery | WebKit host and guest passed |
| Phone friendly | Two thumbs, left stick on contact, keyboard and pointer | Move while charging, rotate, interrupt | Full court and reachable controls | Chrome touch events and WebKit rotation passed. Physical phone untested. |
| Hosted on the website | Relative static release plus match host | Serve under a subpath, try missing host | Practice always available | Local subpath and offline fallback passed. No site change from this seat. |
| Things that are already made | Read-only look at Rustfall and The Cosmos | Check packaging and input patterns | Notes for Claude, no edits | Both use Three.js. Rustfall is a build artifact and Cosmos has a phone test. |

## Order

1. Look and feel of the court and the first real pulse.
2. Rules and computer player.
3. Networked friend matches and recovery.
4. Phone, sound, interface, help, settings, accessibility.
5. Test the final package and record results.

Cut extra arenas and cosmetics first. Keep the look and both ways of playing.

## Decisions, known gaps and next step

Start with a sport so the opposing players read one shared moving light, with no inventory or equipment menus. Claude reported The Arena as a possible overlap. This is a closed ball game. The goal gates and sides have distinct silhouettes and colors. The initial target is a reviewable local prototype. No live site or physical phone check yet.

## Review log

- Start. Re-read the product brief. First step is the camera, the visual asset pipeline and the actual glass instrument in play.
- Pass 1. The original foreground gate hid the ball and cut through the menu. Removed the home arch on each local view. Rechecked the mouth of the orange goal. The procedural skyline in r1 is jagged and lacks depth. Next try a photographic alpine backdrop and repair the blank canvas after rotation.
- Pass 2 and rules. The original game and site stay untouched. Rechecked the menus, camera, score, real pulse and revised WebKit rotation. All four sizes retained the draw buffer in rot-0 through rot-3. Next test real rally length, charge and finish states, then multiplayer.
- Multiplayer. Fixed-step rules ran to a 0–3 loss with idle input and a 3–2 win with timed pulses, with no change to point rules. Build one host for live input and a practice fallback with the same game module. Keep it on loopback by default.
- Phone pass. The local practice and network client now share the fixed clock rules. The high-resolution alpine photograph in r4 fixes the mountain silhouette and gives the far arch space. Next check touches, pauses and recovery against a running server, plus a long session.
- Release pass. Two separate WebKit contexts completed join, reload with score intact, opposite results, rematch, voluntary exit and return to practice. Chrome art captures show a readable arch and glass from 320 to 1280. Fix remaining rough edges around taps, queueing and debug labels, then bundle a one-file solo copy and retest.
- Final verification. The amber-side player initially began a metre closer. Corrected the shared starting coordinates and added a symmetry regression check before the first tick and immediately after it. Reran two-browser duels, single-file launch, touch and room tests on the correction.

## What I saw

Self-review only. All files below are in shots/. An image number is my visual judgment on the 1–5 scale in the brief. The bright snow and the dark forest share a single outdoor lighting setup. There is no night mode. The final checks use the same simulation, controls and camera as the game. QA captures are automated plays. The clip and earlier look checks predate the starting-distance correction.

| Images | Checks and visible evidence | Score and next improvement |
| --- | --- | --- |
| r0-menu, r0-opening, r0-charge, r0-portrait | 1–2 and 5 failed. The close gate covers the action. WebKit lost its view on rotation. | 2. Remove the near arch and keep the canvas backing stable. |
| r1-menu, r1-opening, r1-charge, r1-portrait | 1 improved. 3–4 failed on repeated sharp peaks and the portrait view remained blank. | 2. Try the real lake. |
| r2-menu, r2-opening, r2-charge, r2-portrait | 4 improved but the trees blurred at 6. Rotation still failed. | 2. Change the viewport inside a stable drawing surface. |
| r3-menu, r3-opening, r3-charge, r3-portrait, rot-0 through rot-3 | All four resizes retain the court. The forest falls into the shadow of the far arch at 2 and 7. | 3. Reorient the panorama toward snow and supply a sharper backdrop. |
| r4-menu, r4-opening, r4-charge, r4-portrait, final-menu, final-390, final-568, final-1280 | 1–2. Bright letters on a dark edge, large action buttons, warm ball against cool stone. 3–7. Fine floor seams, sky reflected in the rail, fluted marble, moving cloth and a glowing ring shadow separate the forms. | 4. The smaller phone has little space below Help. |
| final-prism, final-lit, final-tallprism, hero | 1–7. The curved off-white enamel, dark textured collar, copper highlights, transparent blue globe and bright moving core remain distinct in close-up. The instrument and ball hover on purpose. | 4. Fine diagonal edges shimmer at low resolution. |
| final-flat, final-clay, final-grid | 8. The grey pass keeps the flutes and rim highlights. On even light the stone, gold edges and striped trim still separate. The field grid and individual labels can be isolated. | 4. Labels identify the named assemblies, with decorative parts merged. |
| low-aim, low-live, far-angle, contact, final-bank, final-busy, final-lowest | 1–8. A cyan pulse against blue-grey flooring, bright rim of the ball and dark arch surround remain visible off center. Rail joints and the floor halo locate the ball. Snow highlights are close to white. | 4. Low detail is weakest. The far drone and ball briefly line up at center. |
| final-settings, final-how, final-pause, duel-entry, duel-result | Five menu checks. Primary action stands out, panel has a solid ground, text and button labels remain legible, long settings scroll. | 4. Scroll to reach the inspection options on short screens. |
| duel-host, duel-guest, two-thumbs, chrome-offline, webkit-offline | 1–7 and menu checks. Scores are clear, joystick is transient and the glowing instrument is visible in both orientations. | 4. A hand on the right can obscure the lower portion of the shell. |

The final screenshot set is a local review, including greyscale thumbnails and a full-size instrument crop. No external reviewer score. The first issue to pursue next is the ball and keeper lining up on the center route. The technical next step is two actual phones, especially a warm device after repeated rounds.

## Checks and limits

- Rules, 120/120 runs completed, 273,544 simulated steps on the corrected starting position. Movement, charge, serve, rebound, full round, final score, symmetry, input and out-of-bounds checks passed. Human balance needs playtesting.
- Room lifecycle passed for two browsers, late arrival, full and missing room, reconnect hold, mirrored final score, rematch, exit and the last player's room expiring. The client cannot set the score. Tests ran on loopback.
- Two simultaneous simulated touches, either release order, touch cancel, blur, stop/resume, saved options, damaged preferences and fallback with the service intentionally absent passed. The forced missing host produced the expected failed socket request. Single-file practice worked offline, including mute and retry, without HTTP requests. Audio output quality was not independently assessed.
- Local static folder was 3.97 MB before transport compression. The downloadable solo copy is about 5.15 MB. Desktop Playwright WebKit and Chrome used phone dimensions. Physical Safari, network latency under load, extended on-device heat, site controls and production deployment have no verification here.
- Existing titles checked read-only. All eight directly linked local assets in Rustfall’s page and all three in The Cosmos were present. These counts exclude imports inside JavaScript. Start a deeper check with Rustfall’s returning player path and the ground-level Phobos walk tracked in the games notes. No changes to either game.

## Ten-minute run

Chrome on the MSI's Intel UHD graphics at a simulated 844 by 390 viewport, 3x device scale with an internal pixel cap. The hosted game accepted first input in 2.15 s cold and 0.95 s cached locally. Over 606 seconds an automated practice player completed 29 rounds and sent 312 pulses. Sampling windows averaged 62 to 106 frames per second. The dynamic buffer stepped down from 1392 by 643 to 1055 by 487. One 846 ms gap coincided with the screenshot window. No page errors, failed downloads or outside requests occurred. This is a desktop run on the earlier practice build, before the last optics, controls and spawn corrections. The post-fix run covered both WebKit screens and the online and offline flows, without repeating the full endurance run. No phone frame rate is implied.
