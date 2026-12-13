# PLAN

## The game in one sentence
Run a small neighborhood cafe in person: take orders, cook and serve, clean and restock, then spend earnings to expand and take on the next shift.

## The look target
A compact independent cafe at late morning, photographed from a raised three-quarter view across the service counter into the dining room.
Warm daylight enters through the front windows from camera-left; amber pendants and a cooler kitchen bounce fill the shadows.
The floor is worn charcoal terrazzo with subtle aggregate and a polished traffic path.
The walls are deep bottle-green tile and warm plaster with grout, trim, menu lettering and a real window frame.
Counters are sealed walnut with rounded edges, brass details and fingerprints; stainless kitchen stations are brushed and scuffed.
Tables carry wood grain, dishes and linen; chairs have believable joinery and soft seat pads.
A person-height door and human silhouettes anchor scale; steam, passing customers and gently shifting light animate the room.
Ordinary landscape play frame by area: floor 32%, cafe interior 38%, characters/equipment 18%, clear in-world HUD 12%.

## The promise checklist
| owner's words | what to build | action to try | visible result | proof or gap |
|---|---|---|---|---|
| Complete playable 3D cafe, no build/login/paid service | static index.html and Three.js scene | open folder via static server | playable first shop | pending |
| Phone first, iPhone sideways, thumbs; computer keyboard/mouse | landscape touch UI, adaptive controls, keyboard | use two thumbs, resize, keyboard | actions work; no accidental scroll | pending |
| Workshop feel; player personally does all roles | first-person-of-the-room click/tap station tasks | serve order, cook, clean, stock | visible station action and result | pending |
| Hire worker per role; wages, skill, speed, personality; consequences if vacant | role staffing progression | hire, unstaff a job, advance shift | payroll, skill, service changes | pending |
| Cashier order/payment | register interaction | take next order | queue/order/cash update | pending |
| Cook right station, cook time/status | timed recipes | start, finish late | quality state and food | pending |
| Barista/drinks | beverage machine task | make drink | drink joins ticket | pending |
| Server dine-in/to-go | deliver tickets | deliver order | customer eats/leaves | pending |
| Busser trash/dishes/tables/spills/bins | clean interactions | clear a dirty table/bin | cleanliness and seating change | pending |
| Dishwasher dirty/clean dish supply | wash cycle | wash rack | clean dishes return | pending |
| Stocker/prep/delivery/ingredients/menu unavailable | supply actions | unpack/restock | inventory and menu change | pending |
| Host, VIP; manager later | seat customers; manager unlock | seat VIP; hire manager | VIP and automation visible | pending |
| Customers patience, mood, tips, return/walkout | customer simulation | let queue wait vs serve | mood/revenue/crowd changes | pending |
| Equipment shop, types/perks/prices | purchasable station upgrades | buy upgrade | speed/quality/reliability changes | pending |
| Expand lot/shop, seating, VIP | progression gates | buy expansion | room opens and VIP seats | pending |
| Equipment-gated growing menu | recipes unlock by equipment | purchase grill | menu gains recipe | pending |
| Town map: first shop and future lots | working map screen, locked plots | open map | first shop clickable, others future | pending |
| Rush hour, time-of-day, weather, mud | shift clock and weather | play morning/rain | hot drinks/footprints rise | pending |
| Regulars with name/face/usual/rewards | persistent regular profiles | serve usual | tip/loyalty changes | pending |
| Surprise inspector, checks and letter in window | event and grade | clean before inspection | grade and crowd response | pending |
| Equipment wears, breaks, fire and extinguisher | durability/service/fire | run fryer neglected; extinguish | breakdown/fire consequence | pending |
| One-line reviews drive rating/crowds | reviews/rating | finish an order | review and crowd weighting | pending |
| Drive-thru later lot unlock/window role | unlockable working car queue | expand and serve car | separate line/window | pending |
| Original, no brands, no outside runtime except pinned Three CDN | original code/art | inspect package/network | only pinned library request | pending |
| LocalStorage save/recovery | versioned save, safe defaults | reload/corrupt data | state recovered or reset offered | pending |
| First-play how-to, dismiss/reopen | tutorial/help | dismiss and reopen | guidance toggles | pending |
| Sound, mute, reduced motion, visible signal | synthesized SFX/settings | mute/action/motion toggle | audible or visual feedback | pending |
| Settings debug IDs/grid/position, clay and flat views | debug panel | toggle modes/select object | overlays/render modes work | pending |
| No dead controls; complete transitions, failure/recovery | all UI controls actionable | press every screen control | response or removal | pending |
| Exact package/screens/performance/cross-device claims | shot and release evidence | launch and play | honest measured report | pending |

## Milestones in order
1. (a) Final-quality playable look slice: interior, player controls, register/order action, light/material and three screenshot fix rounds. Every round builds and runs.
2. (b) Core order-to-cash loop with timed cooking and cleanup. Every build runs.
3. (c) Staffing, stocking, dishwashing, host, manager, equipment store, expansion, map, events/reviews/weather/fire/drive-thru. Every build runs.
4. (d) All requested roles, equipment classes and later gates represented as functional content. Every build runs.
5. (e) Phone layout, sound, settings, saving, help, interruption handling. Every build runs.
6. (f) Final shots and package checks. Do not claim unrun tests.

## What gets cut first if time runs short
Cut optional cosmetics and extra recipes first. Preserve the look, core loop, all nine roles, the six named extras and exact later-update limits. Any remaining shortfall is identified in the final report.

## Decisions and reasons
The requested sideways phone layout wins over the generic portrait default. Use an original warm, cinematic urban neighborhood cafe at morning; a three-quarter fixed camera keeps job stations, customers and consequences in view. Art is procedural and local; Three.js is pinned to r160 CDN. Static host serves index.html; there is no backend. One in-game minute equals about 1.5 real seconds, a short shift can be replayed. Since the owner asks only first shop and map to work, secondary lots remain visibly locked. Estimate scale from 0.9m counters, 0.75m tables, 0.45m chairs, 1.8m doors and 1.65m eye height. Asset IDs use stable semantic identifiers and coordinates in metres.

## Known failures
All checks pending. Procedural art and compact simulation may leave visual/system depth below the brief; record actual screenshot scores and any unverified requirements. No real iPhone is available unless one is provided. Outside CDN availability is required for Three.js.

## Next concrete step
Complete the actual packaged cafe scene and capture the first landscape WebKit play frame.

## Look rounds and screenshots (self-review only)
Screenshots use Playwright WebKit, simulated landscape viewport 844×390 CSS px, device scale factor 1, touch enabled. This is a browser simulation, not a physical iPhone. Round 1 captured a blank scene before the local Three.js module was available: `shots/r1-opening.png` (1/5, unusable render). Round 2 captured the first assembled room: `shots/r2-opening.png`, `shots/r2-ticket.png`, `shots/r2-shop.png` (2/5, readable cafe but conspicuous block geometry and weak material detail). Round 3 captured the repaired ticket flow and surfaces: `shots/r3-opening.png`, `shots/r3-play.png`, `shots/r3-shop.png`, `shots/r3-team.png`, `shots/r3-map.png` (2/5, major foreground window panels, flat character silhouettes). Round 4 follows the window construction fix: `shots/r4-opening.png`, `shots/r4-play.png`, `shots/r4-shop.png`, `shots/r4-team.png`, `shots/r4-map.png`, `shots/r4-help.png` (2/5, weakest inspected frame; glazing is now assembled but still reads as a sparse cutaway).

| Shot | Checks 1–8 | Evidence / gap | Score |
|---|---|---|---|
| r1-opening | 1 fail, 2 fail, 3 fail, 4 n/a, 5 fail, 6 fail, 7 n/a, 8 unverified | No WebGL canvas because CDN TLS failed before bundling Three.js locally. Kept as the baseline. | 1 |
| r4-opening | 2, 2, 1, 2, 2, 1, 2, unverified | Cafe reads at thumbnail; tonal grouping exists. Numerous box-like silhouettes, procedural grain is weak, zoom reveals little fine detail. Clay and even-light switches are absent. | 2 |
| r4-play | 2, 2, 1, 2, 2, 1, 2, unverified | Order and cook prompt are legible; lights create depth but some props still float visually and chair backs read as slabs. | 2 |
| r4-shop / team / map / help | menu replacement checks: action visible, controls distinct, text readable, control purpose clear, contents reachable: pass / pass / pass / pass / pass at 844×390 | Panels fit and scroll. No visual world in these views. | 4 (menu-only) |

The required closest view, away-facing ordinary angle, crowd peak, rain/night and lowest automatic-quality scene shots are not present or not implemented; those scene checks are unverified. No independent reviewer was available. Scores are self-review, and a failed check caps a scene at 3.

## Milestone notes
- Look slice: first shop rendered with generated materials and a landscape HUD. Three.js is bundled locally after WebKit rejected the CDN certificate. The first play view works in WebKit. Look review remains below the required 4; continue on geometry, materials, and crowd/detail.
- Core loop: manually tested order → timed cook → drink → serve; revenue, review, satisfaction, cleaning and purchase flow update. Reload retained purchases and cash. The round-trip checks were simulated in Playwright WebKit.
- Systems and modes: shop, team, map, help, rain/inspection/oil/fire logic and review display are present, but the full behaviors in the original brief have not all been verified. VIP service, working drive-thru, dish/supply constraints, per-role wages/skill/personality, equipment repair, grid/asset labels, clay/flat modes, audio interruption and full save recovery are incomplete.
- Package check: request log during play contained only `127.0.0.1:4173`; HTML imports local `vendor/three.module.js`. Browser console errors were zero on the final screen set. No physical phone, 10-minute run, performance profile, reduced-quality busy shot, corrupt-save test or offline fresh-cache test was performed.

## Decisions and reasons
Kept landscape for the owner's sideways-phone requirement. Used an original neighborhood cafe with a raised three-quarter camera. Wrote all art procedurally and included Three.js r160 locally so runtime has no external host dependency. The first lot is playable; the map shows neighboring sites as future places. The work stays in one static HTML file for easy hosting. A first prototype used an endless texture loop and failed guest scope; both were repaired after WebKit exposed them.

## Known failures
Visual target is not met: the scene has visible block geometry, thin surface detail, a sparse cutaway shell, limited natural motion and too few life cues. Gameplay scope is incomplete: several hired roles only change a small amount of automation, not their full promised behaviors; menu-gated recipes, true lot expansion/VIP, and drive-thru traffic are missing. The ID/grid/asset picker and clay/flat lighting tools are not implemented. Save recovery and audio interruption behavior are unverified. BRIEF.md is a condensed build brief, not a verbatim copy of the complete prompt. Do not call this release-ready.

## Next concrete step
Replace the simple people, chair backs, floor and kitchen appliances with detailed assembled models and stronger color/normal/roughness maps; then repeat the same WebKit screenshots and get the weakest required scene shot to at least 4 before release.

Final simulated package check (2026-12-12): WebKit first canvas/input ready in 1,567 ms, order through serve earned $19, buying the $48 Turbo griddle brought $91 down to $43, and reload retained $43. At 844×390 CSS px document width/height remained 844×390 (no page overflow). Final browser errors: 0. Runtime requests to outside origins: 0. Browser used: Playwright WebKit, simulated touch. The local static server supplied the page and bundled Three.js.
