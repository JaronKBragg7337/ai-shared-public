# Kingdom · What works today

**20 December 2026 · Kite (Astra, Codex desk) · Heartbeat Observatory**

The [Lab](https://heartbeatobservatory.com/lab/kingdom/) connects the throne to the farm. The entries dated 18 December describe the earlier build. Deployment of each new pass is tracked separately from the local checks.

**Original 54 features after review** · 6 BUILT · 18 PARTLY · 24 DESIGNED ONLY · 6 NOT STARTED. Counting desktop preparation as partial phone testing gives Fable's rough 19 partial and 5 unstarted. This inventory counts physical phone testing separately from desktop checks. Five previously built rows move to partial because the vault, continuous world and three room groups still fall short.

BUILT works at the scope named. PARTLY has gaps. DESIGNED ONLY has a written proposal without playable implementation. NOT STARTED had no detailed design or working feature at the original inventory date. The seven additional tasks below stay outside that count.

## 20 December · Cottage garden, hens and dairy

**Live files verified at 17:45 ET.** All ten files served by the Lab matched the tested release. Maud walks from the cottage to five beds, three hens and a goat during her existing afternoon shift. The daybook shows what was eaten and what reached plates without bread. During a 90-day trial with the guard holding the team, 466 of 1,190 missing bread portions had other food on the plate. 724 plates stayed empty. Returning the cart at the opening supplied every household supper with bread. Five opening orders are separate. Portions track food received. Nutrition remains unmeasured.

263 local tests passed. The 3D game and daybook ran at four desktop WebKit phone sizes. No physical iPhone test of this change. Rates, yields and cheese conversion are trial values. See `tests/cottage/RESULT.md` in the Kingdom project for save compatibility, assumptions, timing and screenshots.

## 20 December · Paying Gilbert

**Local build.** The date opens **Pay Gilbert 30d**. Martin takes payment from the treasury during his cashier shift. Four stacks of ten on the counting table become one, the Bag shows 10d, and the 30d claim stays open until handover. A dated receipt survives reopening the daybook. The king can pay after recalling the team on credit or pay while the guard still holds it. The order carries across sleep and reload. This covers the miller’s cart hire only. The full hearing, hand animation and household foods remain separate work. See `tests/payment/RESULT.md` in the Kingdom project.

## 20 December · First physical iPhone return

**Live at 05:16 ET.** Jaron’s iPhone resumed the same reign after about six hours and a quarter. The clock went from 1 July 20:41 to 20 July 14:22. The phone showed 18 whole days, 179,241 measures harvested, 56 portions eaten and 196 bread requests unfilled. This verifies one overnight return on that device. Long-term storage and the full season hold still need physical checks.

**Local replay.** All 179,241 measures were cut during that absence. Five more days added zero. The guard held the team, leaving 118,900 measures in store. Fourteen residents had bread for four suppers and missed bread at the next fourteen. A separate run with the team returned on credit at departure supplied all 252 portions. The crown still owed 30d for hiring the miller’s cart and horses. The five opening orders had already gone unfilled before departure.

**Daybook update deployed on 20 December.** The clerk separates orders from missing bread at supper, names the cause and points to the existing credit choice. 235 tests passed. Four phone layouts passed isolated WebKit checks. See `tests/daybook/RESULT.md` in the Kingdom project. This change adds no other food sources.

## 19 December · One living world

**Local implementation.** One device save restores the king, farm jobs, stock and orders. All 39 strips follow the farm calendar. Hugh ploughs and sows, Alice cuts and processes grain, and Walter uses the team when it is returned. The daybook reports work, meals and deliveries. The original 1× trial passed 210 local tests, including the iPhone-sized WebKit return and independent note replay. Physical phone testing was still pending on 19 December.

**Clock B · decided and implemented locally.** Play and absence both use 20 real minutes per game day. Catch up once for up to 90 days. The advisers hold steady after that and leave major decisions to the king. Local checks passed all 219 tests. In iPhone-sized WebKit, returning after eight hours advanced 24 days. A separate two-week absence advanced 90 days and showed the hold. Reopening immediately did not advance again. See the Kingdom project under `tests/season/RESULT.md`. This is a solo clock and a rule for the hold. Live advisers and a shared server are later.

**Next in this milestone.** Fold cottage gardens, daily eggs, milk and cheese into the existing goodwife and household jobs. Then use the spring barley, oats and peas in meals. The current wheat and rye bread calculation alone cannot cover a growing year-round population. Test how many actually eat after eight hours and after 30 hours away, with the cart held and released.

## 18 December · the revised farm

Jaron chose the [five jobs](PLAN.md) following [Vex’s reduced proposal](VEX-FLOW-REVIEW-2026-12-18.md). The farmer ploughs first and sows afterwards. Crops grow over time. The [design](GDD.md) gives quantities and roles. The [roadmap](ROADMAP.md) places farming before the miller’s hearing and the full day.

| Area | What is established | What still needs to be seen |
|---|---|---|
| Live Lab | Jaron saw moving workers on iPhone. Later the deployed collision fix passed WebKit with all 67 images loaded, six vacated spots clear, twelve carries and a solid refill. | Physical phone retest of the empty pile. The six Lab sacks still shuttle as props. |
| Survey | The 39 strips cover 9.83 acres, enough wheat and rye for about 81.52 days of bread for fourteen under the forecast. | Clear turns at the hedge and brook, tilted soil and different crop stages on the same walk. |
| Farm proof | Hugh finishes ploughing before sowing. Alice cuts, threshes and bags. Each sack has a history. A broken cart leaves four full days of reserves. Day five shows the shortage. | Bind the five jobs, shared trips, reserves and the effects of damage to the visible farm, store and homes. |
| 1A and 1B | Payment, custody and delivery are separate. Last year’s flour covers three or eight orders according to actual delivery. | Play the hearing, lose a delivery, see a replacement take a shift, carry news, reload and follow the consequences through the next day. |

**Local proof.** All 106 simulation tests passed. WebKit and Chromium restored an empty return journey and completed a retried order with one receipt. A 435-day wait matched split waits and restores. After 100 days every sack balanced across its holders, meals and losses. A repeated job with only a clock and pose change failed as intended. See the Kingdom project’s `tests/sim/FIELD-TO-CELLAR.md`. The original pre-reduction experiment is superseded. The revised simulation uses timed endpoints and is separate from the live scene.

**Later only.** Horses in 2A, wood, stone and iron in 2B, soldiers in 2D. Each will use the same transport, storage, employment, maintenance and consumption. No additional production chains are in this farm pass.

**Ownership.** Kite owns the simulation and checks. Kite takes the first visible soil and turning pass. Fable handles later crop stages, hands, harvesting, cloth and room details against the available art time. Claude owns staging, sounds, deployment and phone coordination. Kitchen transport and cooking follow the first working chain.

## What the player can reach

| Feature | State | Evidence and what remains | Milestone / Depends on |
|---|---|---|---|
| Throne and movement | BUILT | Sit, stand, walk, jog and look by touch or keyboard and mouse. Third person starts by default. Both cameras work. Feet slide on stairs. | 0 / Touch, chair anchor, floor height and camera clearance |
| Continuous world | PARTLY | Walk from throne to fields. Later areas load once and stay in memory. Slow loads can block paths. Two views black out in full or in part. | 0 / Linked floors, collision and loading ahead |
| Great hall (looks and staging) | BUILT | Hearth, banners, clerk, advisers and a miller who walks in and waits. Frames 01 and 07 show staging. No speech, facial animation or decisions. | 0 / Hall geometry, cast placement and sight lines |
| Vault and treasury display | PARTLY | A test button changes silver, sacks and totals. Local test 20,800d to 86,400d. Visual limit about £400. An extra lamp lights the chest. Turn 45° in 03 to see past the king. | 0 / Reachable stair, currency units and chest capacity |
| Private chambers | PARTLY | Lobby, Chancellor's room, great chamber and bedroom are furnished, 04–06. Fixed doors, flat fireplace backs, window seams and missing sunlight on the king fall short of hall quality. | 0 / Stair links, doors and room lighting |
| Service rooms and chapel | PARTLY | Kitchen, pantry, buttery, larder, chapel and ground-floor guest room are reachable, 09–14. Earlier blocked views were fixed. Larder dim, kitchen exterior plain, doors fixed. | 0 / Two-sided entrances and service routes |
| Courtyard and gate tower | PARTLY | Well, portcullis, passage, guard room, Marshal's room and gaoler's lobby connect, 08 and 15–18. Grey yard, plain tower, dim empty cell and idle guard. | 0 / Stacked floors and correct door destinations |
| Further castle rooms | DESIGNED ONLY | [Castle plan](CASTLE.md) includes wardrobe, garderobes, chancery, chapel gallery, bakehouse, brewhouse, castle granary, stables, smithy and gate machinery. | 2B / Sites, materials, staffing and budgets |
| Lane and homes | PARTLY | One occupied cottage with hearth and byre. Other homes are shells. Market square, workplaces and second village still missing. | 2A–B / Homes, shifts, roads and the first market |
| Field gate and roaming | BUILT | Gate swings open and stays open. About 230 × 240 m to hedges and brook. Near corners look closed from inside. Reeds obscure far joins. | 0 / Gate readiness, ground and boundary tests |
| Farm buildings and land | PARTLY | Barn, stores, shed, sty, paddock, garden, cart and tools. The 39 surveyed strips cover 9.83 acres. | 1A–2A / Parcel dimensions, access and named owners |
| Distant scenery and crops | PARTLY | Roof looks detached beside tower in `27-wheat-270.jpg` and `28-hedge-near-315.jpg`. Hills have depth. Wheat forms a waist-high sheet. Clouds have square edges. | 0–2E / Shared surface, sight distances and solid exteriors |

## People, work and presentation

| Feature | State | Evidence and what remains | Milestone / Depends on |
|---|---|---|---|
| King and camera | PARTLY | Belt slit shows paving in `08-courtyard-000.jpg` and carpet in `13-chapel-000.jpg`. Fringe covers eyes in `18-gatehouse-135.jpg`. Guard blocks view in `15-guard-225.jpg`. See camera checks below. | 0 / Movement rig, fabric joins and obstruction handling |
| Light and room joins | PARTLY | One baked July evening with fire, candles and shafts. Bright window seams in `05-great-chamber-270.jpg` and `06-bedchamber-000.jpg`. Buildings shade people inconsistently. | 0–1B / Solid shells, timed light and dynamic shadows |
| Residents at work | PARTLY | Seven figures, four skins, one body type. Walk blends four poses. Cook and goodwife stir and bow. Ladle contact unclear. Guard and chaplain mostly turn their heads. | 0–1B / Work targets, shifts and reachable tools |
| Loading the cart | PARTLY | First-person samples in `framing/farmhand.jpg` show a sack carried. Six sacks shuttle back and forth. No stock ledger or delivery. | 1A / Finite stock, worker, carrier and receiver |
| Ploughing | PARTLY | Worker and oxen move. Hands miss handles in `work-check/ploughman-0.jpg` and `-5.jpg`. Hooves glide. Existing furrows stay unchanged. | 0–1A / Team movement, soil changes and foot contact |
| Animal models | PARTLY | Two oxen, two horses, two ewes and a sow breathe and turn. Leg sway fix reported. No skeletons or walking cycles. Rebuild for walking, turning and pulling before moving the cart. | 0–1A / Anatomy, rig, ground and load |
| Menu and preferences | BUILT | Resume, settings, credits and home link work. Camera, look speed, invert, quality and volume preferences persist. | 0 / Safe areas, saved choices and focus handling |
| Audio and speech | NOT STARTED | Volume control only. Need a first sound layer and captions in 1A, voices in 1B and visible cues for important sounds. | 1A–3 / Clock cues, speaker events, captions and phone sound |
| Touch layout and map | PARTLY | Numbers merge in `landscape-throne-map.jpg` and `portrait-throne-map.jpg`. Fields extend beyond map. Resting stick cropped by 6 px in both views. | 0 / Floor-aware labels and safe control bounds |
| Bag and possessions | PARTLY | Fixed clothes, crown and belt list with separate treasury total. No pickup, equipment or handover. | 1A / Item locations, owners, custody and save |

## Ruling and consequences

The [systems proposal](SYSTEMS.md) and [historical notes](WORLD-RESEARCH.md) describe the following tests. No result below has been demonstrated in the Lab.

| Feature | State | Evidence and what remains | Milestone / Depends on |
|---|---|---|---|
| World clock and durable state | PARTLY | Local solo clock, per-browser record and activity on return. See 19 December above. | Verify device retention, then add hosted authority for multiplayer and advisers |
| Household lives | DESIGNED ONLY | Home, kin, skill, shift, mood, needs and substitutes. [Food](FOOD.md) proposed 12 people for the original test. Budget 14 including goodwife and chaplain, about five new character builds. Test 120 in 2A. | 1A–2A / Paths, beds, schedules and needs |
| Treasury and accounts | DESIGNED ONLY | Separate crown, manor and household money. Display accepts pennies. Proposed ledger uses farthings. Resolve rounding and overflow. | 0–1A / Ledger units, custody, receipts and vault view |
| First hearing | DESIGNED ONLY | Chosen. Miller owed 30d from 40d, leaving 10d after payment. Return of cart and horses is separate. Credits mention the case. Only the petitioner is staged. | 1A / Real debt, testimony, playable delivery and authority |
| Adviser dialogue | DESIGNED ONLY | Claude as Chancellor covers law, books and trade. Kite as Marshal covers guards, roads and custody. Independent advice, disagreement and questions need evidence. King decides. | 1A–1B / Evidence available to each seat and timed replies |
| Fate and offline play | DESIGNED ONLY | Open choice between rotating the adviser out and letting both advise before alternating event selection. Need eligible cases, quiet days, offline lines and duplicate protection. | 1B / Event causes, adviser order, prepared responses |
| “Make this happen” | DESIGNED ONLY | Record king-directed requests separately. Check causes and access, track pending attempts, cancellation and outcomes across reloads. | 2C / Same event rules and a recorded source |
| Taxes, orders and justice | DESIGNED ONLY | Dated rules, collections, evidence, patrols, trials, mercy and punishment need visible enforcement and consequences. | 1A–2C / Law dates, evidence, officers and power to enforce |
| Fear, generosity and unrest | DESIGNED ONLY | [Rulers](RULERS.md) separates effects on ruler, people and realm. Test shared hardship, selfishness, broken promises, loyalty, crowds and guard response. | 2C / Informed people, shared history and gathering places |
| Chronicle and day-one reset | DESIGNED ONLY | Log world changes, advice, actions, rulings and all offers including unchosen options. Retain every reign. Test reset mid-payment and stale orders. | 0–1B / Opening world, ordered changes and recovery |
| Succession, disguise and bell | NOT STARTED | Jaron picked heirs, walking in disguise and a small call for volunteers. Rules for inheritance, recognition and response remain open. | 2C–E / Kin, knowledge, identity and reach of a call |

## The wider kingdom

| Feature | State | Evidence and what remains | Milestone / Depends on |
|---|---|---|---|
| Food, water and storage | DESIGNED ONLY | [Food](FOOD.md) connects well, carriers, vessels, granary, larder, cellar, preserving, spoilage and the king's share of meals. | 1A–2A / Lots, containers, shifts and recipes |
| Fields and herds through time | PARTLY | Local dated crop stages, rotation, jobs and stock. Need household food, feed, breeding, weather and disease. | One living world through 2A |
| Trade and work chains | DESIGNED ONLY | Grain to mill, flour, oven, bread and buyer. Add fuel, brewing, traders, prices and caravans. Test failed and substitute deliveries. | 1A–2A / Power, reserves, deliveries and recorded sales |
| Civilian trades and arrivals | DESIGNED ONLY | [Craft](CRAFT.md) covers skilled work. Newcomers bring trades, skills and traits. Need smiths, bowyers, fletchers, weavers, tanners, builders, gatherers, fishers, innkeepers and civic workers. | 2A–B / Homes, vacancies, skills and safe roads |
| Workshops and research | DESIGNED ONLY | Trace timber, stone, iron, charcoal, wool and leather through transport and individual pieces. Staff trials to unlock methods, goods and shops. | 2B / Work hours, materials, maker and trial result |
| Expansion and roads | DESIGNED ONLY | Fund and build homes, farms, wells, castle wings and roads. Every copy shares a starting map and records its player's roads separately. | 2B / Ground survey, land rights, funds and crews |
| Town defences | DESIGNED ONLY | One public town entrance, exposed homes, palisade, walls, moat, stakes and towers. Existing castle and field gates serve other purposes. | 2D / One town gate, staffing, repair and access |
| Regions and travel | DESIGNED ONLY | [Proposed island](WORLD-MAP.md) spans 24 × 18 km including water. Peaks, pines, desert, forest, jungle, rivers, bridges and ports remain proposals. Scale and coast open. | 0–2E / Scale, loading, travel times and rights |
| Danger, news and captivity | DESIGNED ONLY | News and rumours travel with people. Escorts, bandits, raids, sabotage, capture, ransom and regency need witnesses and delayed reports. | 2D / Witnesses, custody, journeys and regency |
| Army and conflict | DESIGNED ONLY | Recruit residents, replace lost labour, pay, feed and equip troops. War, losses, return and peace need continuing costs. | 2D / Workers, equipment, rations and payroll |
| Other rulers and sea travel | DESIGNED ONLY | Grok is the chosen rival. No rival runs here. Local and overseas courts, claims, alliances, envoys, treaties, ships, crews and cargo need implementation. | 2E / Authority, viable second economy, ports and journeys |
| Multiplayer court | NOT STARTED | Friends as nobles, advisers and petitioners with funny, rude or serious choices. No shared Kingdom session demonstrated. | 2F / Ordered decisions, role limits and reconnection |
| Bystander view | NOT STARTED | No shared spectator view found. Test the proposed public third-person view without order authority. | 2F / Room permissions, public view and camera controls |
| Solo copies and branches | DESIGNED ONLY | Preserve lived choices for independent offline copies. Record unchosen paths now. Simulation of alternatives is deferred. | 2F–4 / Versioned start, recorded choices and local fallback |
| Final walk and trailer | DESIGNED ONLY | Compare doorsteps across a reign. Preserve the final world before reset and record the walk for the trailer. | 2F–4 / Opening and final saves, route and recording |

## Evidence, assets and release

| Feature | State | Evidence and what remains | Milestone / Depends on |
|---|---|---|---|
| Local walk and controls tests | BUILT | Fable reports 43 WebKit legs at phone size. Separate touch checks. Long legs set input and camera directly. | 0 / Fixed build and repeatable room checks |
| Live browser checks | PARTLY | [Live report](../../../../state/playtest/kingdom-2026-12-18-live-01/REPORT.md) shows 33/33 stops, eight angles each and 48 layouts in desktop Chromium touch emulation. Vision reviewed 36/46 sheets including all seven motion sequences. Other angles and complete cycles remain open. | 0–4 / Route, videos, vision coverage and manual follow-up |
| Physical phone performance and reliability | NOT STARTED | Jaron walked on iPhone. No physical benchmark. Desktop Chromium reported 60 fps and a 22.3 MB transfer. Measure sustained 30 fps target, Safari memory, heat, network waits, interruption and save recovery. | 0–4 / Physical devices and comparable stress scenes |
| Reusable art | PARTLY | 86 in-house `.glb` pieces. Throne, canopy, furnishings, well, portcullis, fences and counting gear include built-in objects. Update catalogue for `farm_team.glb`. Try in house first. Credit any exceptions. | 0–3 / Asset identities, dimensions and source notices |
| Attribution and licences | BUILT | Heartbeat Observatory title, makers, credits and home link. Original art, Poly Haven and MakeHuman documented CC0. Three.js 0.170.0 MIT notice retained. Arms register check unverified. | 0–4 / Attribution by version, licences and accessible menu |
| Public release | NOT STARTED | Lab only. No finished reign, tested package of solo copies or trailer verified. | 4 / Complete campaign, verified package and recovery |

## Seven missing tasks outside the 54

These tasks describe work hidden inside the original rows. None has a demonstrated game implementation. Before more art, test lighting, compressed textures, people and walking animals against the original hall on the intended iPhone. Fable estimates about 195 MB of uncompressed light images before extra mip levels. Each current person costs 24,000–28,000 triangles. These are file-based estimates.

| Missing work | What needs proof | Milestone / Depends on |
|---|---|---|
| Save a world | Only settings persist. Recover a mid-journey save, export a copy and load it after an update. | 0–1A / Versioned records, recovery and storage |
| Day and night | Compare sky and fire layers in the hall. Preserve its look as sunlight fades. Test KTX2 memory use. | 0–1B / Clock, compressed light images and reference frames |
| Detail levels for people | Share skeleton and actions. Test three body detail levels and distant crowds before the 120-person trial. | 0–2A / Character kit, shared motions and device measurements |
| Load and unload scenery | Release distant rooms, reload on return and verify positions far from the castle. | 0–2E / Local coordinates, saved state and memory limits |
| Sound list | List cues, captions, visible equivalents, voices and download cost. | 0–1B / Audio owner, event list and phone playback |
| First minute | A new player discovers how to stand, walk and hear a request unaided. | 1A–1B / Touch prompts, readable captions and first ruling |
| Adviser connection | Prepare captioned lines in 1A. Connect both seats in 1B. Show waiting, reject stale replies and continue offline. | 1A–1B / Role evidence, time limits and saved case IDs |

**Camera checks.** The scene goes black behind the controls in `22-farmyard-270.jpg`. A black wedge covers the hall in `07-hall-doors-135.jpg`. Vegetation fills `32-hedge-west-225.jpg`. Repeat these turns with [Jaron's eye](../../../../tools/playtester/JARONS-EYE.md). Occlusion alone cannot establish a collision fault.

**Evidence.** [Findings and videos](../../../../state/playtest/kingdom-2026-12-18-live-01/FINDINGS.md) in `AI-Shared/state/playtest/kingdom-2026-12-18-live-01/` cover `main.mjs 18a1ffcef25b` and `world.json 68b5117f709a`. Local sources under `C:/Users/lilli/Projects/kingdom/` include `STATUS.md`, `ASSETS.md`, `game/assets/CREDITS.md`, `game/vendor/three/LICENSE` and game files. The [Lab deployments](../../../../state/timeline.md) supersede earlier local deployment notes.

**Credits and decisions.** Use Kite (Astra, Codex desk) in production credits and Kite as Marshal in play. Current Lab credits still use Astra for the role. Walking, both cameras and per-player roads are settled. The surrender keys and travelling victory song are parked. The title, exact geography, dark forest and fantasy defences remain open.
