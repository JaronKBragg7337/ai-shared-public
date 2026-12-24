# Kingdom · Production roadmap

**19 December 2026 · Kite for Heartbeat Observatory · Revised after [Fable’s review](REVIEW-FABLE.md)**

[Game design](GDD.md) · [Current inventory](STATE.md) · [Decisions](PLAN.md) · [Lab evidence](../../../../state/playtest/kingdom-2026-12-18-live-01/FINDINGS.md)

**Clock B · decided 19 December.** One kingdom day takes 20 real minutes, whether the king is here or away. After 90 days away (30 real hours), the Chancellor and Marshal hold the kingdom steady. Major decisions wait for the king. The clerk reports the season and the hold.

## Next · One living world · 19 December

Before another resident or room, close [the gap Jaron found](PLAN.md#gap-found-the-world-must-keep-living-when-jaron-is-away-jaron-12192026-954-pm).

1. **One saved reign per browser on this device.** A free solo clock settles the elapsed time on return, including a hidden tab. This replaces the earlier freeze rule. Keep the dated fields, people, jobs, food, orders and time together. Only **New reign** starts over. Keep earlier records and flag failed saves.
2. **One farm to see and touch.** Show each strip at its actual age, Hugh, Alice and Walter on their current jobs, and what’s really in store. The clerk compares departure with return for “While you were away” and reports harvest, food eaten and arrivals. Test a return mid-job, overnight, after a meal and after a failed write against uninterrupted play.
3. **Fast food through existing jobs.** The [20 December local trial](STATE.md#20-december--cottage-garden-hens-and-dairy) adds staggered peas, beans, onions, leeks and cabbage, hens, eggs, goat milk and cheese. One night and one season passed with the team held and with the team returned. Check the phone in person. Keep stock, spoilage, actual plates and saved seed on the same clock. Next use the spring barley, oats and peas already in the rotation for meals. Expand gardens, livestock and fields as households grow. Brook fishing comes later.
4. **One clock owner.** The scene reads a snapshot and sends orders. Later, before multiplayer or live advisers, a Durable Object like heartbeat-rooms will own the clock and orders. Clients will resume from its revision without applying local catch-up again.

**Then** finish the food chain, 1A and 1B on that same clock. Alpha A brings newcomers along roads. B adds the next village. C collects its taxes. D puts hired people on the road. E opens forest and enemy territory and connects rival villages to their own treasury. Each depends on the previous step and keeps its saved people and goods.

## Decided on 18 December · five jobs and one shared village

**Farmer → Harvester → Miller → Baker → Household.** Jaron chose [the reduced proposal](VEX-FLOW-REVIEW-2026-12-18.md) and [option A](PLAN.md). The farmer finishes ploughing, then sows. Wait advances the same clock for everyone. Already planted strips show different stages side by side. [P-0226](../../../strategy/master-build-prompt/MASTER-PROMPT.md) keeps each chain to three to five jobs. Smaller actions belong to one of those jobs. The farm comes first, then the miller’s hearing in 1A, then a full day in 1B.

**Decisions saved for later.** Keep the company build order open alongside World 2, Ashgrove and The Cosmos. Test travel at up to 120×, waiting at up to 7,200× and an exact return to the walk. Before Fate, settle whether both advisers speak before alternating or one sits out. Later choose world scale and defences, sitting view, combat and succession, audience and content controls, release channels and the title. Kingdom remains a working name given the [existing series](https://kingdomthegame.com/). Keep a mute and exit option and avoid personal abuse.

**Keep settled decisions settled.** A walkable king, two camera views, the visible treasury, harsh and generous rule, a common start with personal roads, heirs, disguise, news on foot, shared stores, the small bell, Grok as rival, the last walk and independent copies stay in the [design](GDD.md). The surrender keys and travelling song remain parked.

## 0 · Decide before more art

**Gate.** Test on the existing hall, people and farm before making another production room or resident. Fable owns the art tests. Kite owns time, state and data. Claude owns integration, the device log, sound and QA. If a row fails, change the approach here and repeat. Keep the original hall as the side-by-side reference.

| Decision | Evidence required to proceed |
|---|---|
| Light through a day | Fable counted 18 light images across the Lab, about 195 MB uncompressed for one evening, possibly 280 MB with smaller image levels. On the hall, blend separate window and fire layers. Try a moving sun shaft in key rooms and one outdoor sun and shadow. Compare dawn, afternoon, dusk and night at the same camera. Keep faces readable, fire warm and the original hall recognisable. |
| Texture memory | Compare current files with KTX2 textures that unpack into a supported compressed phone format. Record actual memory, load, colour, seams and fallback on both phones. A six- to eightfold reduction is Fable’s estimate to test. Reject visible damage or a fallback that reloads the page. |
| People | Today each person costs 24–28 thousand triangles and 7–8 drawing parts. Twelve close figures alone exceed the proposed 220 thousand outdoor triangles. Build one shared skeleton with walking, carrying, handing over, sitting and bowing. Test near, middle and far versions and distant crowd stand-ins. Budget about 14 distinct roles for 1B, roughly five new builds. Keep foreground identity, grip and feet as detail changes. |
| Animals | The seven current animals have no walking skeletons. Prove a horse walking under harness, turning and hauling a loaded cart. Test an ox with planted feet and a moving plough. Adopt articulated bodies for all seven with species-specific movement. In-house first. No cart scene until the team can actually pull it. |
| World on a phone | Start from 128 m parcels with local coordinates. Keep one ground surface, a solid exterior and stable global records. Load ahead, then release old rooms, geometry and textures from memory. Walk out and back repeatedly, turn quickly and check memory settles. Revisit a moved sack and confirm it stays moved. |

Fable makes one short art bible pass here. Lock reference frames, metre scale, surface samples, tested texture density, colour, clothes, people proportions, light by hour and examples to copy or avoid. Start with the [GDD art rules](GDD.md). Record the working rendering choices, peak memory and rejected variants with the candidate.

### Device and storage checks

- **Primary** — Jaron’s actual iPhone in Safari. Record model, iOS and browser version on the first measured run. Its exact model is unconfirmed. **Comparison targets** — physical iPhone 13 Safari, iPhone SE (3rd generation) for a narrow screen, and the MSI in desktop Chrome. These are proposed checks, with availability to verify. Emulation can catch layout bugs but cannot measure phone heat, memory or touch feel.
- Target cached play under three seconds, sustained 30 fps and simulation below 2 ms on 95% of frames. Measure cold bytes, weak-network waits, repeated circuits, temperature effects and page restarts. Try 120 outdoor draw calls, 220 thousand visible triangles including people and 80 MiB for terrain, vegetation and selected textures. Measure the full cost as well. The Lab’s 22.3 MB transfer and desktop 60 fps are reference numbers only.
- **Kite** designs versioned saves, atomic checkpoints, file export and import. Start an isolated retention test on the current iOS build at milestone 0. Test separate saves in Safari and an installed Home Screen app. Check after more than seven days of Safari use with no visit, then after simulated removal, interrupted writing, no space and an update from an older save. Never delete a personal reign.
- [WebKit’s tracking prevention rules](https://webkit.org/tracking-prevention/) describe the seven-day inactivity cap and the Home Screen exception. [WebKit’s storage policy](https://webkit.org/blog/14403/updates-to-storage-policy/) also describes eviction under storage pressure. Do not promise permanent browser storage. Require a restorable exported copy in 1A. Test optional private backup without a login before offering it.

### Conflicts to resolve alongside the phone tests

| Conflict | Owner and test |
|---|---|
| Money and real possession | Kite separates Lab’s 20,800d display from the 40d test vault. Store whole farthings, change, overflow and debts. A 480d cottage needs future **collected** funds. Test one person carrying money across a boundary, quitting and returning. |
| Plots, clock and gate | Use the 39 measured strips, 9.83 acres, for crop and road costs. Fable and Kite still need to clear turning space and survey each road. Map one public town gate, distinct castle and field gates, outer homes and a through road. Compare real route time with the map. |
| Twelve test residents and overlapping jobs | Kite keeps twelve for the original food test. Name about fourteen roles for 1B, assign six actual households, reschedule duties and recompute meals and water. No invisible second clerk or endless supplies. |
| Authoring and ownership | Kite drafts data tables for people, cases, laws and recipes with stable IDs, conditions, quantities and results. In 1A prove a checker rejects missing references, repeated IDs, impossible costs and invalid outcomes. Claude checks version compatibility. |
| Shared authority and lost hosts | Claude and Kite test two isolated worlds, duplicate orders and a host dropping during handover with a small local mock. A returning participant sees one result. Real shared rooms come later. |

**Exit.** Restore one loaded journey with the same worker, cargo, money and destination. Resolve the farmyard blackout, black doorway wedge, camera entering hedges, robe gap, detached-looking roof, window seams, grip and gait, flat crops, clouds, hair, map labels and stick on the candidate route. Run the common gate below. Jaron walks on his iPhone, compares the hall under changing light and reports whether the walk and people feel convincing. Record any untested hardware or pending retention result openly.

## First · make the field feed a household

| Build order | Kite proves in the shared simulation | Smallest visible pass |
|---|---|---|
| 1. Farmer | One pass cuts every lane in both directions. The same worker returns with reserved seed after ploughing. Wait reaches shoots and ripe grain on dated strips. | Kite starts with one dark furrow under the moving share, a raised turn and the adjacent return. Later show the seed bag, a casting hand and covered earth. Fable takes the dated crop stages, harvesting and cloth as usage allows. |
| 2. Harvester | One person cuts, binds, lets the crop dry, then threshes, separates, measures and bags it in the barn. Hold back seed automatically. | Show a sickle cutting into stubble, the tied bundle, a flail contacting straw and grain falling into cloth. One person can do all poses. |
| 3. Connect the buildings | Transport, storage, employment, maintenance and consumption each have one implementation. A loaded trip ends with a real empty return. Block a road, break a cart and consume reserves. | Show a partial and full sack folding in the grip, a loaded bed, a hoist over dry bins and the empty cart on its way back. Reuse the existing collision repair. |
| 4. Miller → Baker → Household | Follow one named sack into the mill, see flour carried to the oven and a household collect and eat bread. Trace it after a reload. No new supplies from an animation. | Millstone, flour sack, kneading, oven, a homeward walk and a missing or shared loaf. Keep offstage stations timed until the rooms open. |

**Gate.** Prove a second sowing uses seed kept from the first harvest. A broken cart costs time before it costs meals. The first missed serving must be traceable to real stock or a blocked job. Flag a completed job with no change in soil, goods, equipment, position or need. Time, pose and a bigger task counter cannot pass this test.

## 1A · Hear the miller

**One payment brought forward on 20 December.** The daybook can pay Gilbert from the same 40d treasury that the Bag and vault show. Keep this release independent of household food. Preserve older saves, payment orders outside the cashier shift, trips across sleep or reload, one receipt and a separately ordered cart. The full hearing, four choices and visible handover remain here in 1A.

**Already playable on 20 December.** The king can recall the team on credit through the date and daybook. Preserve that choice when the Chancellor presents the four offers. The 30d claim covers hire of the miller’s team. Record custody separately from the bill. Test a return at 06:00, one at 06:01, and a day when the mill has too little grain even with the cart back. Let the clerk explain each difference from that day’s supply record.

The guard can return the team while the debt remains. Payment alone leaves the miller without transport. Compare a hand delivery from last year’s flour with a load stranded at the barn. Record the day’s orders separately from the bread protected in homes.

Use the existing hall, vault, yard, gate, lane, cottage and farm. Add the crossing 200 m beyond the gate and the working store. Keep mill and bakehouse as timed, staffed records with real stock and deliveries at the visible boundary in 1A.

- **Kite** builds a real obligation, evidence, four offers, custody, coins, named driver and horses, timed flour and bread deliveries, household outcomes and a night report. Save, export and reload mid-journey. Test an empty purse, a blocked crossing, a substitute delivery and a repeated order.
- **Fable** delivers the full-quality route, two lighting states with a transition, the moving team, handover, yard reaction and family meal. Make costs readable in a person’s response.
- **Claude** stages prepared advice with captions and one sound layer, tests the first minute and specifies the live connection. Defer live calls, speech, dawn, walk-in mill and oven, Fate selecting another event and day-one reset to 1B.

**Exit.** A cashier holding 30d leaves 10d in the vault and 30d still owed. Reload and pay once. A paid miller can still lack horses. Three of eight test orders or all eight can be filled, depending on the delivery. Run the common gate. Jaron plays on his iPhone unaided. Can he stand, follow the result and tell who paid the cost? Does the miller’s gratitude feel as powerful as the yard going silent under a hard order? Does he want another day? Capture his words and revise the weaker moment.

## 1B · A day that can repeat

**Before expanding the map.** Show a full cycle, a working store, mill and bakery, a household eating, a court decision with consequences, a failed trip that still matters tomorrow, a real replacement for an absent worker, a rumour passed by a witness and a reload preserving all of it. Fate must trace an actual shortage before proposing a case. Check all ten in the game before moving on.

**Repeat the chain first.** See grain leave the dry bin, go through the mill, feed people and run short. Follow a second sowing paid for from the first harvest. Test all 39 strips across seasons, including the year with no replacement seed. Before adding labour, give each new person a bed, shift, wage and ration. Put the walk into the mill and oven on the same saved route. The castle kitchen and cooking come later, after reliable replenishment.

**Kite** connects waking, shifts, shared food, water, operating mill and oven, market, meals, deadlines, Fate under the chosen rule, night accounts, sleep, reset and the next day. **Fable** finishes the missing places, household doors, people, working tools and dawn-to-dawn light. **Claude** owns every sound, caption and voice. Add live Claude and Kite only in the last pass, through the service in [GDD](GDD.md). Test disconnection, eight-second fallback, duplicates and late answers.

**Exit.** Play from bed to the following dawn, repeat offline and compare stocks and obligations. Reset with payment in transit, keep the prior history and refuse late replies. Run the common gate. Jaron tries the first five minutes and a full day on his phone. Record real play length, whether fast travel felt continuous, which consequence he went to inspect and whether he wanted to wake up again. Only smoke-test PC through 1B. Save the 120-resident test for alpha.

### Different solutions to one need

Design goal from 20 December. Use the [miller’s case and its alternatives](GDD.md#several-ways-to-solve-the-same-problem) as each system comes online. Keep the first hearing small. These are planned tests for the named milestones.

| When | What to try |
|---|---|
| 1A → 1B | Compare paying and releasing the team with the king or a household member carrying a sack. Check carrying limits, a missed duty, tonight’s bread and the outstanding bill separately. |
| 2A → 2B | Build and gift a cart. Trace timber, fittings, labour and the delayed roof. With no spare horses the cart must stay put. Once equipped, show which future hire it saves. |
| 2C | Compare a guard’s threat with voluntary help that delivers the same bread. Follow a witness, a delayed rumour, an appeal and the next request for help. Compare how the king handled similar claims. |
| 2D | Offer a lower wage to another carrier. Test refusal, travel, a vacancy, payroll and an uncovered guard post. |
| 2E | Let an unpaid tradesman weigh a real offer from East Court. Follow the vacancy and the debt if he leaves. |

## 2 · Alpha — connect a campaign

**Later chains, planned only.** Use the existing population, transport, stores, upkeep and consumption. Start each only at its milestone.

| When | Jobs | Connection to prove |
|---|---|---|
| 2A · Horses | Breeder → Stable worker → Owner | Feed comes from stores. A working horse can pull a cart or serve a rider. |
| 2B · Wood | Woodcutter → Sawyer → Carpenter | One timber load can repair a cart or frame a roof. |
| 2B · Stone | Quarry worker → Mason → Builder | Dressed stone still occupies a cart and must reach the site. |
| 2B · Iron | Miner and Charcoal burner → Smelter → Blacksmith | Ore and charcoal meet at the furnace. A repair competes with furnishing the castle. |
| 2D · Soldiers | Recruit → Train → Equip → Assign | Remove a real person from work, issue existing equipment, feed and pay that person daily. |

Finish one working example of every core system in this order. Keep fewer examples if needed. Every place presented to the player must meet the same finish as the hall. Restore the previous route and add the following checks after each group.

| Group and dependency | Kite builds | Fable builds | Claude proves |
|---|---|---|---|
| A · Households need supplies | Seasons, weather, illness, harvest, herds, storage, newcomers travelling by road to a real home or job, shifts, markets and changing prices | Working farm, housing, trades, seasonal land and crowded square | Broken rope, wet year, feed shortage, guest, absent worker and 120 residents after detail levels pass |
| B · Construction needs people and goods | Rights, paid crews, roads, individual crafts, repairs and trials | Worksites, castle services, new homes, workshops and second village | Interrupt wages, resume a build, save separate roads and learn a method without a maker |
| C · Justice needs memory | Village taxes carried to the king’s treasury, laws, witnesses, guard action, news, disguise, fear, loyalty, unrest, bell and king-directed requests | Notices, volunteers, crowd, damage, repair and custody | Compare a fair exemption, arbitrary favour and feast in a shortage. Test silence, relief and confrontation |
| D · Service removes real workers | Hire named residents who leave their jobs and travel to duty, muster, payroll, patrol, sabotage, raids, siege, captivity, ransom and regency | Outer homes, single gate, moat, walls, towers, camps, escorts and prisoners | Shut the gate beside a cart, lose 18 person-days to service and pay a ransom before release |
| E · Rivals need their own resources | Grok and local rival, claims, treaties, travel, ships, trade, heirs and debt | Walkable forest and enemy lands, villages paying their own ruler, island with varied climates, detailed ports, rival court and overseas destination | Break a voyage, lose the live rival, deliver a late treaty and change rulers during a debt |
| F · Sharing needs one authority | Role knowledge, reconnect, local copies, recorded examples and history | Gallery, third-person bystander, roles and last-walk views | Drop the host, lose an adviser and send a spectator an order they cannot execute. Diverge two copies |

**Exit.** Play a full year, a succession and a lost connection. Trace who holds the goods, claims and debts. Run the common gate. Jaron revisits an earlier decision on his iPhone and tells us what changed without a guided tour. Confirm he can find the cause and cares about its effect.

## 3 · Beta — finish the launch set

Freeze the launch map, expansion list, roles, stories, voices, trade goods and endings. Fable checks continuity across all finished places, weather and quality settings. Kite tests two years of identical decisions across save versions, taxes, recovery, succession and distant activity. Claude owns device, audio, accessibility, network, room and package comparisons. Add full PC checks. Record peak scenes, long saves and real performance.

**Exit.** Complete an unguided campaign, a muted playthrough and two independent offline restores. No lost progress, repeated payment, blocked route, recurring blackout, unreadable decision, unfinished place or unresolved critical defect. Run the common gate. Jaron starts a clean copy on his iPhone, plays without instructions and returns to a saved day. Record every point where the team had to explain.

## 4 · Release — give someone their own world

Kite validates the common start, archived paths, offline advice, independent saves and recovery. Remove private history and service access from copies. Fable checks asset identities, licences and the last-walk trailer against the lived ending. Claude checks the company stamp, credits, link home, no-login site, downloadable package, known-good rollback and actual deployed version. Claude alone owns deployment.

**Exit.** Freeze expansion for launch, close known launch defects and repeat the common gate on the exact candidate and live page. Test a fresh copy, a returning save, a disconnected copy and phone and PC controls. Jaron takes the last walk on his iPhone and recognises the history shown in the trailer. Keep original saves and release evidence. Reopen a defect if a later build fails.

## Common gate at 0, 1A, 1B, alpha, beta and release

1. Record candidate version, device, save and route. Run the [Kingdom playtester](../../../../tools/playtester/PRACTICES.md) against the candidate. The live Lab command is `node tools/playtester/play.mjs --target kingdom`. Use isolated test saves.
2. Apply [Jaron’s eye](../../../../tools/playtester/JARONS-EYE.md). Walk all floors with the stick, turn 360° at every stop, inspect doors from both sides, camera clearance, hedge joins, light, scale, controls and both orientations. Watch a full work cycle in video. Check feet, hands and the load against the ground and the saved result. A still cannot certify movement.
3. Extend the route as places open. Compare day and night. Recheck interruptions, offline play and replay when available. Save raw evidence, confirmed defects, unreviewed angles, an owner and a repeat test. Run short focused checks between candidates. Reserve the complete vision run for milestone candidates.
4. Record Jaron’s actual iPhone play and his reaction at each exit. Keep missing observations open. A completed script or a correct balance cannot tell us whether ruling was worth doing.

## Effort and weekly usage

**Re-estimate after one working row and one real sack.** The estimates below predate the field decision. Price the new terrain, crop stages, harvest and handling separately before quoting dates. [Fable’s estimate from six runs](REVIEW-FABLE.md) suggests roughly 60–90 art passes. At about seven passes per week that consumes **9–13 weeks of Fable capacity** if available exclusively. Fable puts elapsed time near **three to five months** if this is the sole big build. Shared usage, fixes and other games can extend that. This estimates the full proposed scope, with generated terrain between finished places.

One build pass is a focused brief, roughly one to two hours of work and a test. Allow a further 30–45 minute fix pass for each. The table counts builds only. A focused check ends each pass. Full runs close milestones.

| Stage | Fable | Kite | Claude | Fable weekly usage estimated by Fable |
|---|---:|---:|---:|---|
| 0 | 3–4 | 3–4 | 2 | 30–45% |
| 1A | 4–5 | 3–4 | 2–3 | 40–60% |
| 1B | 4–6 | 3–4 | 3–4 | 45–70% |
| 2 | 30–45 | 30–40 | 15–20 | 4–6 weeks |
| 3 | 15–25 | 10–15 | 10–15 | 2–4 weeks |
| 4 | 2–3 | 2–3 | 3–4 | Under half a week |
| Totals from rows | 58–88 | 51–70 | 35–48 | Re-estimate after 0 |

The rows sum to 144–206 builds. Fable’s broader planning range is about 150–215. Do not add the weekly percentages to the seven-pass scenario. Each is a rough way to estimate the same work.

- **Fable** reported roughly 7% of a week and 25–40% of the shared five-hour window per building hour. At that rate a build and its fix could use 10.5–19.25% of a week. Seven passes may be optimistic at the 70% check-in. Log actuals before scheduling. A full light bake takes about 25 minutes of machine time outside the news window.
- **Kite** shares Codex usage with Dot and command-line work. No isolated weekly percentage per build has been measured. Read the guard before and after each pass and record the percentage-point change, resets and concurrent work. Mark mixed samples as shared. Use a short brief and targeted tests. Recalculate passes per available week after the first three clean samples. This short document revision on 18 December moved the shared weekly reading from 33% to 34%. That one-point change cannot be assigned to a game build.
- **Claude** works from Fable’s estimate of 1–2% of the all-models week per review turn. Measure full orchestration separately. Preserve the daily news reserve. At each pass log seat, build or fix, duration, weekly readings, shared window, other jobs, test evidence and remaining work. No live adviser testing until late 1B.

## Risks and fallback

| Risk | Owner | If it happens |
|---|---|---|
| Phone reloads or lost saves | Kite and Fable | Restore a verified copy. Reduce resident textures, reflections, shadow range, distant foliage and pixel count. Keep records, contacts and collision. |
| Limits or rebaking consume the week | Claude | Protect news, follow each guard, finish fewer locations, reuse validated art. Reassign self-contained logic only through team routing. |
| Late advice or service failure | Claude | Offer local lines immediately. Discard stale responses. Continue the same case offline. |
| Shared rooms lose authority | Kite | Pause royal decisions, restore the last confirmed sequence, keep solo copies playable. |
| Scope outgrows the island budget | Fable | Keep key settlements complete and countryside generated. Re-estimate before making every kilometre by hand. |

**Cut order if capacity falls.** First defer playable overseas land but retain scheduled voyages. Then defer detailed jungle and desert destinations, deeper research branches and finally shared court. Keep those in the full design. A cut changes the launch list explicitly and needs a recorded scope decision before it removes an exit test. Never cut reliable saving, the ability to follow a consequence, visible and captioned information, offline solo play or the finish of places retained.

**Next production step.** Bring the four early choices to Jaron. In milestone 0, compare the two lighting layers on the existing hall and reload a single transfer in progress. Use those results to reset the art and usage budgets before committing to 1A.

- Vex idea 12/23 (untested, from Jaron's 'Understanding Supabase' chat): clone the Kingdom at day 37 (a database branch), change only the taxes, run both 100 days, compare what happens. A what-if machine for the town.
