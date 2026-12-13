# Luna Cafe — build plan

## The game in one sentence
Work the counter and kitchen yourself, serve a lively cafe, then spend the proceeds on better equipment and a bigger, busier shop to earn another day.

## The look target
An intimate independent cafe in a real downtown storefront during late afternoon, warmed by amber pendant lamps and a low sun through the front windows.
The floor is worn terrazzo with dark grout, scuffs and soft reflections; walls are painted plaster with wood wainscot and trim.
The counter is walnut with brass edging; equipment is brushed stainless steel with handles, seams, knobs and labels.
Tables are oiled oak; chairs are bent dark metal and leatherette; glass catches window light.
Warm practical lights contrast with cool daylight fill from the windows, with shadows and contact darkening grounding every fixture.
Coffee steam, a turning ceiling fan, shifting customer poses, queue movement and a softly pulsing neon moon sign bring the still scene to life.
Scale is set by a 2 m entry door, 0.9 m counters and chairs at familiar proportions.
Ordinary frame by area: cafe floor 34%, walls/windows/ceiling 24%, fixtures and people 27%, interface 15%.

## The promise checklist

| owner's words | what to build | action to try | visible result | proof or gap |
|---|---|---|---|---|
| complete, playable 3D cafe game in browser; no build/login/paid services | static index, Three.js pinned CDN, local save | open index on static host and play | 3D cafe and working loop | pending |
| workshop: in cafe, hands-on jobs, see work happen | first person camera and station actions | move to register, grill, drink station, tables | in-world action and progress | pending |
| cashier takes order and payment | serve queue with register | interact at register | ticket and coins | pending |
| cook at correct equipment with cook times; under/done/burnt | grill/fryer timed bar and quality window | cook order, wait/serve at different times | visual food and payout change | pending |
| barista: coffee, tea, shakes at own machines | drink station and recipe | fulfill drink ticket | drink quality/result | pending |
| server carries dine-in/to-go orders | runner task / pickup shelf | complete ticket and deliver | customer gets order | pending |
| busser clears trash/dishes, wipes, bins, mops | hygiene task loop | click dirty table/bin/spill | cleaner cafe and happier next guests | pending |
| dishwasher; clean dishes run out if unwash | dish count/replenish | serve without washing, then wash | shortage and recovery | pending |
| stocker unpacks/stock/prep; stockouts remove menu items | stock, delivery, prep | run supply down, restock | menu availability changes | pending |
| host seats especially VIP | seats/host task | unlock VIP and seat guest | VIP seat occupied | pending |
| manager unlock later: keeps staff moving/covers breaks | staff system/unlock | hire staff, unlock manager | autonomous roles and coverage | pending |
| hires: wages, skill grows, speed, personality; role gaps visible | hire/role simulation | hire / leave role empty | wage, skill, throughput/line consequences | pending |
| customers queue/order/wait/eat/leave, patience & happiness consequences, tips/return | guest state machine | delay service / provide good service | walkout or tips/return | pending |
| equipment store types and perks/prices across listed stations/furnishings | upgrade catalog | buy and use item | price charged, perk alters play | pending |
| expand lot/shop, seats, VIP | expansion progression | buy expansion / VIP | visible new area and access | pending |
| grow menu via equipment and recipes | unlock recipes | buy equipment | recipe appears | pending |
| map with first shop, later lots shown | map mode | enter map | town and first active shop visible | pending |
| iPhone Safari landscape thumb play, keyboard/mouse | responsive landscape HUD and touch/mouse/key inputs | press, drag, resize/rotate | usable controls | pending |
| localStorage save; original, no brands; first-time how-to | versioned save, tutorial | reload and reset/tutorial | progress restored and help | pending |
| playable piece with strong real light/materials, ≥3 visual review rounds and shots | final-look slice and screenshot review | compare opening each round | passes 8 visual checks | pending |
| sound/mute, reduced motion, debug grid/IDs, clay/flat lighting | settings toggles, generated sound | toggle each | changed sound/render/debug labels | pending |
| load/performance/accessibility/recovery checks and exact package review | test on local static server/browser | run main path and inspect requests/errors | honest record of proven/unverified rows | pending |

## Milestones in order

1. **Look slice:** realistic cafe shell, real camera, controls, lighting/materials, one serve action. Runs as static index. Capture r1, then three fix-and-retest passes; preserve shots.
2. **Core loop:** cashier, cooking, drink, delivery, guests, tips, trash and cleaning.
3. **Systems and modes:** stock/dishes, staff, upgrades, expansion, VIP and map; save/settings/tutorial/debug.
4. **Full content:** all requested role and equipment types, outcomes, menu unlocks and displayed later lots.
5. **Phone polish, sound, extras:** landscape touch, mouse/keyboard, mute/reduced motion, responsive UI and feedback.
6. **Release checks:** review every promise, screenshots, load/package/network/errors and recovery; no deployment.

## What gets cut first if time runs short
Cosmetic extras and optional recipes first. Never cut the look slice, the hands-on core loop or any explicit role/system/count in the brief. Gaps will be named honestly.

## Decisions and reasons
- Phone orientation is landscape because the owner explicitly asks for sideways play; camera holds the front counter and action stations in view.
- Runtime is a static folder with one index.html and Three.js r160 from jsDelivr; generated canvas textures and procedural geometry are local code assets; no downloaded external assets or other runtime services.
- Scale: one world unit = one metre; counter 0.9 m, door 2.0 m, tables 0.75 m. Estimates follow ordinary cafe fixtures.
- Target look: photographic late-afternoon independent cafe, not stylized toy geometry; procedural texture maps and assembled details used where external CC0 assets are not sourced.
- Exclusions: no real brand/logo, no login, no paid services, no deployment, no other shops beyond map markers.

## Known failures
None observed before implementation. Required screenshot review, real iPhone speed, and comprehensive role/equipment coverage remain unverified until tested.

## The next concrete step
Implement and run the first playable cafe scene, then take r1 phone-landscape screenshots and iterate.

## Visual review log
No screenshots reviewed yet. Reviewer: self-review only pending.
