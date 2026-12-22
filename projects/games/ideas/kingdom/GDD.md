# Kingdom · Game design

**Working title · 18 December 2026 · Kite for Heartbeat Observatory · Revised after [Fable’s review](REVIEW-FABLE.md)**

[What exists](STATE.md) · [Build order and questions for Jaron](ROADMAP.md) · [Original decisions](PLAN.md) · [Lab](https://heartbeatobservatory.com/lab/kingdom/)

**You rule a kingdom you can walk across.** Order the guard to give a miller his horses back. See him leave with his pay. Walk to the crossing and find the team still on the wrong bank. Return after dark in plain clothes and hear how the families who missed supper describe their king.

### Four design pillars

1. **Walk to the truth.** Leave the chair. Find the witness, open the chest or follow the cart.
2. **A ruling starts a chain.** Payment, delivery, a safe patrol and a fed household can each succeed or fail.
3. **Everything comes from somewhere.** A horse has an owner, a sword has a maker and a new soldier leaves a job vacant.
4. **The great hall sets the standard.** Finish a smaller place beautifully before adding another. Judge it on the phone, in motion.

An original, physical world inspired by England and France around 1300. Borrow the feeling of judging cases, making difficult choices and running a household. Create our own people, places, stories, crest and art. Keep the walk continuous. No fixed throne view, teleport or loading screen between places.

**Decision boundary.** Jaron chose the walkable kingdom, real work and needs, two advisers, ongoing events, both ways of ruling, a shared opening map with personal roads, heirs, a rival and independent copies. Jaron chose the field-to-cellar chain underneath the miller’s case. He chose the same farmer ploughing and then sowing, with the crop growing over time. The base clock was settled on 19 December. Revised Fate rotation and project priority remain open. Names, quantities, durations and outcomes below are test values. See [State](STATE.md) for the boundary between the Lab and the local simulation.

## 1 · What playing feels like

| Scale | Play | Come back to see |
|---|---|---|
| Minute | Stand, follow a runner, question a witness, inspect a sack, decide or walk away. | Someone leaves, refuses, needs help or returns empty-handed. |
| Day | Wake, eat, hear cases, visit works, go beyond the gate, return or camp. | At night the clerk names who ate, which promises were kept and what is due at dawn. |
| Season | Budget seed, wages, harvest, buildings, patrols and winter feed. | First market prices, empty benches, newcomers and the condition of stores. |
| Reign | Keep or break promises, hold power, survive captivity, expand, make peace or raise an heir. | A different town, families who remember, inherited debts and another generation. No fixed ending or single virtue score. |

### The first five minutes

| Time | What teaches the player |
|---|---|
| 0–1 min | Afternoon in the hall. The miller waits by the hearth. The clerk holds a receipt. A short prompt offers **Hear him** or **Stand up**. Standing reveals a thumb hint and a sight line to the vault stair. Looking back shows the empty chair. |
| 1–2 | Ask what is owed. The Chancellor shows a paid day. Kite points out the last report of the missing team. A captioned question lets you ask for the witness. The chest is there to inspect. |
| 2–3 | Read four choices, the known cost and the next deadline. Rule, request evidence or leave. The clerk seals an order only if one was issued. |
| 3–4 | The cashier lifts the money or closes the chest. The runner heads out. Follow either one. No forced camera cut. |
| 4–5 | Walk through the gate or keep the court in view. See the first reaction. The journal shows the next destination and who holds the team. The crossing can still be ahead. |

These are pacing targets. The player may linger. In the complete day, introduce standing and walking at the bed, then follow breakfast and the summons to court. Let returning players skip hints.

### One decision, two kinds of power

The [miller’s case](SYSTEMS.md) opens the game. Witness a command, a separate handover and a consequence elsewhere. Four completed days at 10d for a two-horse cart, one day paid, leave 30d owed. The vault holds 40d. The miller owns both animals and the cart. The guard holds them.

| Ruling | Reward now | A later problem |
|---|---|---|
| Pay and recall | The miller counts his coins, looks up and thanks you. The returned team can carry the coming harvest. Walter can take today’s flour on foot. People at the cottage pass a warm loaf down the table. | Only 10d remains. A patrol loses transport. |
| Return on credit | The driver can leave and the treasury can meet payroll. | The miller has a dated 30d claim. Breaking the promise gives him evidence. |
| Keep the team on royal service | The guard obeys immediately. The yard falls silent as the patrol rides out under your banner. | The next chargeable day can add 10d. Hire another carrier or risk supper. |
| Challenge the account or defer | See a disputed receipt brought into the light. | Hire and oven deadlines continue. Set a review time. A corrected claim changes the options. |

The cashier carrying 30d leaves 10d in the vault. The debt clears at handover. Return requires both horses, the cart and an actual receiver. A closed bridge can separate a paid claim from an undelivered team. In a test of eight bread orders across six households, flour covers three. Supply five more before the oven closes and all eight can be filled. Track the buyers. Missing a purchase alone does not establish hunger. A resolved obligation can prevent the whole case.

**Daybook on 20 December.** The first payment from 1A is now in the local build. Tap the date and choose **Pay Gilbert 30d**. The order is valid before or after a return on credit. Martin leaves during his 14:00–15:00 cashier shift when he has time for the whole trip. Otherwise the order waits for his next shift. The treasury and Bag show 10d when he leaves. Only Gilbert taking the coins clears the claim and creates a dated receipt. The choice to release the team stays separate.

Tap the date, then **Return the cart and horses** under **On the farm**. The guard returns the miller’s team on credit. The crown still owes 30d for cart hire. The team takes ten game minutes to come back and must reach the farm by 06:00 to carry grain that morning. The miller needs grain at the mill. The baker needs flour at the oven. Report missing bread at each supper separately from opening orders. Only credit another food when someone actually eats it. The full hearing and payment choices above belong to [1A](ROADMAP.md#1a--hear-the-miller).

## 2 · One clock and a world that remembers

**Clock B · 19 December, Jaron’s choice.** A kingdom day lasts 20 real minutes. One real hour gives three days and eight hours give 24 days, whether the king is present or away. On return, advance only to the earlier of the elapsed time and one 90-day season. After 30 real hours the Chancellor and Marshal keep daily life steady. No new war, runaway shortage or major decision during the hold. The clerk reports harvest, meals, arrivals and any hold. Save the full real return time so the same absence cannot count twice. Only the king starts a new reign.

| Clock mode | Effect |
|---|---|
| Play and away, 72× | One real second advances 72 kingdom seconds. Keep the king’s controls and camera at human speed. A day takes 20 real minutes. |
| Follow on the map or from high above, up to 120× | A visible marker follows the real route. An eight-hour shift takes four minutes. A 22.15 km road takes about 132 seconds on foot or 46 mounted. A full day takes 12 minutes. |
| Wait, up to 7,200× | A full day takes 12 seconds. Waiting 90 days to harvest takes 18 minutes uninterrupted. Four such seasons make a 72-minute year. Ten years would take 12 hours even at that speed. A reign has no prescribed length. Test longer waits before promising generations. |

At 120× a walker covers 168 m each second. Follow the route on the map. Slow near a danger, hearing, essential blockage or requested birth. Show the party’s continuous progress. Prepare the ground at the actual stopping point before returning to eye level. Hidden play returns to the ordinary day rate and season limit. A shared host controls one clock, with active players ready before speeding up. Work, weather, growth, encounters, news and payments keep identical order at every speed.

### People and goods

Each person has a home, age, family, health, duties, skills, traits, mood, purse, knowledge and route. Schedule waking, work, travel, meals, market, worship and sleep. At a distance keep their real progress and loads. On approach show the same person in the same place. A sick worker needs a qualified substitute or the job waits.

Keep the twelve-person [food calculation](FOOD.md) as a small test. **Budget about 14 visible roles for 1B, roughly five new or distinct character builds.** King, Chancellor, Marshal, watchkeeper, clerk, two field workers, herder, miller, carter, baker, cook, cottage resident and chaplain. Assign homes, relief for the watch and separate cashier duty. Match the six ordering households to actual people. Recalculate rations and water for the playable cast. Shared models do not imply shared identities.

A newcomer arrives by a real road with skills, dependants, traits and possessions. Show beds, wages, food days, water trips and vacancies. Offer work, lodging, hospitality or passage. A guest eats that night. Someone can change trades, leave, die or pass tools and obligations to kin.

**A better offer from East Court · Jaron’s idea, 20 December.** A tradesman who keeps waiting for payment might take work in Grok’s kingdom. Give the king a chance to settle the claim before the tradesman leaves. A real offer, safe road and household ties all matter. If he goes, the home village loses a skilled hand, East Court gains one when he arrives, and any unpaid debt follows him. A returned cart alone cannot grind grain. Explore this once rival hiring and travel work in Alpha 2E.

Use stable identities for people, routes, places, lots, equipment, duties and orders. Save owner, holder, quantity, location, deadline and delivery proof. Reserve inputs, hands and capacity. Consume once, release unused reservations on cancellation and record losses. Track distant events by due time and stable order. Unloading scenery cannot restore a tree or duplicate a cart.

## 3 · Eating, trading and building

### A field feeds a household in five jobs

Follow a strip of dark earth back from the share. Come back after Hugh has finished ploughing. He is walking the ground with a seed bag now. Stand there and use Wait to watch the same plants grow, or cross to an older strip where Alice is already cutting. The sack she fills can still be waiting at the barn when the king orders the miller paid.

| Job | What it needs | What its completion changes |
|---|---|---|
| 1. Farmer · Hugh | Rested ground, two oxen, a sound plough, then seed and harrow. | First he breaks the soil. A later pass prepares a seedbed. In season he finishes every furrow before sowing in the opposite direction. Each patch gets a date. A bare field stays bare without seed. |
| 2. Harvester · Alice | Ripe crop, sickle, time to dry, a delivery to the barn, flail, basket, measure and cloth. | Cut stems leave stubble. Dry sheaves reach the barn. Alice threshes, winnows and bags them. The parish and next year’s seed come out automatically once. The remaining sacks have a known owner and weight of grain expressed in local measures. |
| 3. Miller · Gilbert | Delivered wheat or rye, or grain held at the mill. Stones, power and time. | The measured grain becomes flour. Follow the original lot even if a grinding crosses the end of a sack. |
| 4. Baker · Agnes | Flour that reached her oven, water, fuel and an oven slot. | Kneading and baking turn actual portions into loaves. A flour delivery after baking cannot change the earlier batch. |
| 5. Household | Bread on hand or a named person to collect it and bring it home. | Eating reduces food and meets each person’s need. Keep unfilled orders distinct from missed meals. |

**Five shared systems.** Every industry draws on these. Threshing, separating chaff, saving seed, sharpening and kneading stay inside the relevant work. A new animation alone never creates a new job.

- **Transportation.** Walter is a carter from the same population. Check his time, the cart, both horses, destination space and road before dispatch. The load belongs in one place through pickup, travel and receipt. The empty trip home keeps the carrier booked. A road closure can strand a farm load. A short mill trip already dispatched finishes before the closure prevents another departure.
- **Storage.** Label crop, amount, age and holder. Use dry bins over the cellar for grain and the cool room below for roots and ale. A full bin leaves sacks in the barn. Keep stores at the mill, oven and homes. Prefer the oldest suitable stock and record spoilage. Test limits of 450 days for dry grain, 14 for flour and two for bread.
- **Employment.** One population supplies every job. Alice works in the barn before cutting and can repair tools later. A booked hand cannot work elsewhere. Keep the opening fourteen people. Moving a resident onto watch or a later muster must leave a vacancy.
- **Maintenance.** Journeys wear the cart. Field work wears tools. Reserve a worker and time for repair. Keep a broken cart parked until the repair finishes. Later, a shortage of wood or iron can delay it.
- **Consumption.** Draw from local reserves when a delivery fails. Record who ate and who went without, including the king. Later animal feed and soldier rations use the same accounting.

**History on request.** Inspect a sack for its origin, crop, owner, harvester, thresher, current holder, amount, destination and delivery. At a split show where the remaining grain is and which portions moved on. Keep this out of the normal view. Each completed job needs evidence in the world. A pose, timestamp or entry in a log alone proves nothing.

**Fate reads the facts.** A broken wheel can delay grain. A mill with spare grain can keep grinding. Only tell the court of a shortage after checking the mill, oven, homes, outstanding loads and missed meals. Later, a witness can carry the news, and competing work at a forge can explain the delay. A particular theft or arrest is never guaranteed.

### Faster meals during One living world

The measured wheat and rye stretch to about 82 days of bread for fourteen people. Keep the five jobs. The goodwife and households use their existing tending, gathering and cooking time for the following foods.

- Harvest staggered cottage beds of peas, beans, onions, leeks and cabbage every few weeks. Pick ripe beds only and give them a new due date.
- Gather the hens’ eggs daily. Milk a cow or goats. Use fresh milk now or spend that milk once to make cheese that keeps longer.
- Count a meal only when its food reaches someone. Keep a missed bread order distinct from an empty plate. Account for household stock, feed, failed care, spoilage and saved seed. A growing population needs more gardens, animals and fields.
- After those additions, bring spring-sown barley, oats and peas from the existing open-field rotation into the meal calculation. Brook fishing comes later. No extra production chain.

**20 December trial.** Maud’s existing housekeeping shift covers 14:01–15:58 outdoors. A free member collects each household’s share from 17:10 to 17:20 after the bread run. Supper settles at 18:00. The daybook distinguishes an empty plate, food alongside bread and food instead of bread. Preserve the date of the first cottage round on old saves. See [the measured trial](STATE.md#20-december--cottage-garden-hens-and-dairy).

### Clock, land and quantities

[Food research](FOOD.md) describes the real seasonal order and the evidence for medieval grain rates. The following distances, dates, work speeds and spoiling rules are game settings. Preserve one 360-day calendar. The calendar runs at 72× in ordinary play. A 120× follow turns a six-minute cut into three seconds. At 7,200×, one day takes 12 seconds, 90 days take 18 minutes and 270 days take 54 minutes. All other jobs and deadlines move during Wait.

- Use the 39 surveyed strips in `land.mjs`. Together they cover 39,780 m² or 9.83 acres. Winter grows ten strips of wheat and three of rye. Spring grows five barley, five oats and three peas. Thirteen rest. Stagger prior sowings so the July opening shows green cover, pods, grain turning gold, ripe grain and resting ground. The first ripe grain can be cut at the next morning shift. Winter grain takes 270 days, peas 120, barley and oats 135. The example of a 15-day season stays outside this trial.
- Hugh ploughs seven 70 cm lanes on 4.90 × 200 m of crop ground. The full-width summer preparation covers 5.50 m on wide fallow strips. Leave 30 cm margins on each side when those rotate into crops. A pass takes 360 seconds per lane and 50 seconds per raised turn. Seven lanes take 47 minutes. Change tools, then sow back across all seven, finishing in 94 minutes 50 seconds total. Never run the share over standing crops. Check clear turns against the hedge 3.4 m away and the brook. Mask the existing static crop and soil inside the worked patch.
- Alice can thresh at 08:00, winnow at 08:20 and measure at 08:30. She cuts a ripe strip from 09:00, ten minutes per lane. Hugh can turn and return before she finishes one lane. Let the sheaves dry for a full day. Walter carries dry bundles from 10:20. His earlier 09:00 sack round needs two minutes to load each sack, ten minutes to travel, two minutes to hoist each sack and ten minutes home empty. Keep the early mill route free.
- Per acre, gross and seed rates in bushels are wheat 10.20 and 2.40, rye 11.69 and 2.50, barley 15.73 and 4, oats 13.79 and 5.10, peas 8.76 and 2.40. One bushel is 5,400 measures, a sack 2,700, a portion 100. Use eight sacks per cart and a 360-bushel dry store. One wheat strip gives 13,338 measures. Set aside 1,334 for the parish and 3,138 for seed. Three full sacks and a short 766 go into use. Apply the 5% loss estimate only to forecasts.
- Start at 14:00 on 1 July. Of 1,260 bread equivalents at dawn, seven fed breakfast. Last year’s grain already provided three flour portions at the oven and five in the miller’s sack for the eight opening orders. Of the remaining 1,245, keep 1,189 in dry grain at the store, 28 at the mill, 14 as reserved flour and 14 as household bread for tomorrow. A delivery failure first changes those balances. A 200-second hand delivery can still fill the extra five orders before 16:00 if both parties complete the handover.

### Other industries in later milestones

Use the same five services for horses in 2A (breeder, stable worker, owner), wood in 2B (woodcutter, sawyer, carpenter), stone in 2B (quarry worker, mason, builder) and iron in 2B (miner and charcoal burner supplying smelter, then blacksmith). In 2D recruit, train, equip and assign soldiers. Each consumes food and pay every day. See [Roadmap](ROADMAP.md) for the first connection each must prove.

### The rest of the household

| System | Visible chain and consequence |
|---|---|
| Farm and seasons | Open on a proposed 1 July with previous sowings and 90 days of counted staples. Winter, spring and fallow fields rotate. Use the measured plots above. Survey meadow, commons and garden separately. Track seed, parish share, weather, disease, harvest, drying, threshing, hay and spoilage. |
| Water and stores | Start with one well. A carrier, rope, two buckets, vessels and a route supply people, animals, brewing and washing. Thirst interrupts work. Track capacity, losses and spillage. Granary, pantry, buttery, larder, cellar, smoke and salt all have keep times. Split greens between fresh supplies and later harvest. Count malt, ale, flour and ready food once. |
| Bread and meals | Sack → carter → powered mill → flour and bran → water, fuel and oven → measured loaves → household. An idle wheel can lead to hand grinding, imports or a claim. The king eats from these same stores. A feast has a visible cost. |
| Livestock | Two oxen, two cart horses, two ewes and a sow need care, feed and water. Find a mate, allow time for birth, weaning and raising. Book a butcher, retire the animal once and move meat, fat and hide. A missing butcher leaves a live mouth to feed. |
| Market and tax | Households produce, barter, buy or earn goods. Merchants and caravans move actual loads. Date prices by grade and last sale. Distinguish lawful loaf resizing from short weight. Rent, tolls and taxes need authority, notice, collection and delivery. Show who leaves the bread queue after a levy. Track public, manor and household purses separately in whole farthings. Four make a penny and 240 pennies a pound. |
| Craft | Woodcutters, charcoal burners, miners, carters and smiths supply fittings, shoes, tools, arrowheads and blades one at a time. Bowyers and fletchers finish bows and arrows. Weavers, tanners, carpenters and masons supply clothing, harness, beams and stone. Track makers, imports, wear, repair and salvage. |
| Research | Staff a workshop. Reserve a trial, record failed samples and test a new method. Train a maker and provide the right shop, tools and materials before producing the new item. |

**Capacity tests.** Twelve people need 4,320 annual bread portions. Fourteen need 5,040. The measured wheat and rye forecast provides 1,141.21 portions, about 81.52 days. The 4,713 estimate belongs only to the separate 39-acre paper model. Add land, imports or other meals. In the twelve-person water test, start with 240 L and draw 240 daily. Uses of 256, 232 and 232 L leave 224, 232 and 240 L. Break the rope and postpone brewing on day one to leave 8 L. See [FOOD](FOOD.md), [CRAFT](CRAFT.md) and [historical notes](WORLD-RESEARCH.md).

### Castle and town

The hall joins the vault, lobby, Chancellor’s room, great chamber and bedchamber. Keep the ground-floor guest room beside the chapel. The kitchen serves the pantry, buttery and larder. The gate tower joins watch room, Marshal’s chamber and cell. Finish wardrobe, garderobes, chancery, galleries, bakehouse, brewhouse, granary, stables, armoury, smithy, barracks and gate works with their staff and service routes.

Through the castle arch find homes, market, inn, church, workshops and a road onward. The outer town has **one public entrance**. The castle arch and field gate serve other boundaries. Keep the through road outside. Closing the town gate can strand outer families. Sound the alarm, evacuate or hold the gate. A cart must clear the opening. Progress from timber to ditch, water moat, stakes, walls, towers and protected walks. Pay for watch, repairs and supplies. Outer homes face attack first.

Trace a road, walk its stakes and meet the affected landholder. For every new road, home, well, farm, shop, defence or wing, check rights and ground, reserve money, appoint a crew and physically carry materials. Show work stages, delays, debts, salvage and inspection. Only finished sections open. A new farm needs seed and a season. Every copy starts on the same map. Its roads belong to its history. See [CASTLE](CASTLE.md).

## 4 · Ruling and being ruled

**Hear, decide, follow up.** Witnesses report hunger, theft, greed, broken hire or an abusive collector. Link related complaints. Distinguish known facts from rumours. A village court can settle local matters. Summon people for royal cases and appeals, inspect a receipt, ask for contrary evidence or defer. Issue a dated law or a specific remedy with an officer, reason, cost and deadline. Restitution, fines, mercy, release, custody, punishment and refusal all have consequences. A prisoner needs food, space and a guard. At night review receipts, failed orders, appeals and promises.

**Claude is the Chancellor.** He knows books, taxes, laws, trade and received evidence. **Kite is the Marshal.** He knows guards, patrols, crime, roads, borders and custody reports. Each can disagree, explain risk or admit uncertainty. Only the king decides.

**Fate remains open.** [PLAN](PLAN.md) gives the next event to the seat currently off advice duty. We propose hearing both independent replies first, locking them, then alternating which seat selects the next eligible event. Both versions require actual causes, dated knowledge and an event log. Quiet days are valid. Emergencies can interrupt.

**Live connection proposed for 1B.** Claude’s game service sends each seat its role, case ID, version and known facts. Show the clerk waiting, let the player inspect evidence or continue immediately. Try prepared dialogue after eight seconds without a valid reply. Display who spoke. Save the words and source. Ignore late, stale or duplicate advice. The simulation alone checks authority and costs and applies an accepted order once. Live seats cannot alter balances. Offline, use the same facts, prepared voices and oldest eligible urgent event.

**“Make this happen.”** Say or type a request to Fate while playing or watching your own reign. Summon the actual miller. If the bridge is out show the delay. A call for a riot can bring a plausible grievance forward. The crowd decides whether to gather. Show missing conditions and allow withdrawal. Save the exact game request, attempts and outcome as king-directed, separate from spontaneous events.

**Consequences.** Fear can hold power. Generosity can win loyalty. Give each path an immediate emotional reward and lasting costs. Track the ruler, households and realm separately. Compare like rulings, reasons, who sacrificed and who benefited. A predictable harsh tax can hurt. An unexplained favour adds unfairness. A private feast during rationing can break trust fastest. Test all three without a universal revolt score. [RULERS](RULERS.md) gives contrasting cases.

News travels with clergy, collectors, guards, traders, relatives, messengers and returning workers. A rumour changes on the road. Only informed people react. Walk in disguise and risk recognition by face or escort. Ring a single bell for volunteers and watch who can spare the time. Some people flee, petition, stand by or gather. A riot needs a real crowd and confrontation. Remember who broke a stall, sheltered a neighbour or restored order.

### Several ways to solve the same problem

**Jaron’s idea, 20 December · design for later.** Start each case with a need, a place and a deadline. Let the king use the people, goods and authority he has. Show what each choice would take, what work it would delay and who might refuse. A missing tool or absent worker is a reason to try another route. Keep the result open until the work is done.

**First case.** The bakery needs flour before the oven fires. The guard holds Gilbert’s cart and horses at the crossing. The granary has grain. The king could carry one load tonight and arrange a permanent solution for the next harvest. Paying Gilbert, releasing his team and feeding a family are three different outcomes. Gilbert keeps his 30d claim until settlement. Add further hire only for days actually chargeable under the agreement.

| What the king tries | What must actually happen | What people see and what it costs | [Roadmap](ROADMAP.md) |
|---|---|---|---|
| Make and give a cart | Secure timber and fittings. Work with the carpenter or build it personally after learning the craft. Move the finished cart and transfer ownership to a named household. Find a free team, harness and driver. | A village can stop renting for future runs it can now make itself. A family waiting for that timber can point to its unfinished roof. The gift creates no horses and settles no past debt. | 2A horses and feed, 2B wood, iron, skills and construction |
| Shoulder a sack | Walk to the store, take a load within the king’s carrying limit and get it to the mill. Or ask a household member who can spare the time. Follow the flour to the oven and the loaf home. | The miller can see the king work. Someone waiting in court sees an empty chair. A household helper misses a shift. A late sack can still miss supper. | 1A handover, 1B carrying, shifts, baking and witnesses |
| Send guards to demand the work | A named guard leaves a post to deliver the order. Gilbert may comply, refuse or appeal. A guard who still holds the team must release it or provide another way to move the grain. | The oven may fill today. The family remembers the threat, the watch has a gap, and next time the miller may ask for payment in advance. | 2C law, enforcement, witnesses and fear, 2D patrol staffing |
| Hire a cheaper carrier | Find a willing worker, agree a price and supply a usable cart and team or a smaller hand load. Track the trip, pay and the shift they left. | A household gains a wage. Another loses a job or a worker. A low offer can draw no takers. A replacement carrier still needs a working mill. | 2A markets and workers, 2D hiring, travel and payroll |

**Who tells the story.** Keep a record of who saw the order, the work, the reward and the loss. A baker might say the bread arrived. A carpenter knows whose roof had to wait. A guard can tell a neighbour what Gilbert was threatened with. Let each listener compare the report with earlier promises and similar cases. A missed payment matters more to a tradesman who saw a favourite paid first. Let the player hear the difference in a conversation, a price, a petition or a refusal. Only in 2E can East Court make a real competing offer.

**Replay check.** Start with the same grain and households. Get exactly the same number of loaves home once by carrying a sack and once by coercion. Ask for volunteers the next morning. Check that the two witnesses can give different reasons for helping or refusing, that an uninformed neighbour knows only about supper, and that a later report can change their mind. Reload before the report arrives. Close the road and check that news waits too.

## 5 · Beyond the gate

**Hand-finish places, generate the land between them.** Give the castle, lived-in homes, farms, mill, crossing, second village, ports and rival hall the great hall’s finish. Use a common terrain surface for travel, rivers, tree lines and distant hills. Walk off-road where terrain allows. Offer map travel for long distances. No painted horizon. The proposed [24 × 18 km island chart](WORLD-MAP.md) includes ocean, snowy mountains, pines, rivers, woodland, a dry lee side and jungle ravines. A separate dark forest is open.

| Authority | Rights and limits |
|---|---|
| Your kingdom, about 99 km² | The crown holds castle, treasury, gate, bridge, estate and royal quay. Governing two ports does not transfer the miller’s team or villagers’ strips to the king. |
| East Court, about 61 km² | **Grok** plays the rival ruler with its own people, treasury, ore and harbour. Use a local rival with the same information and limits offline. |
| Independent or disputed country, about 82 km² | Local communities have rights to timber, ferry and grazing. Distinguish claims, recognition, occupation and enforcement. |

Trade, marry, settle, negotiate alliances, go to war or make peace. Envoys travel and must return with terms. Ships bring merchants, envoys and sometimes raiders from other courts. Each voyage needs a crew, cargo, berth, weather and time, even before direct sailing. Version new coastlines and overseas holdings without changing old starts.

Recruit actual residents into watch, levy, escort or paid service. Record relief, training, kit, food, pay, return and loss. Three trained people away for six days remove 18 person-days and earn 36d at 2d each. With 10d available, 26d remains owed. Issue rations once. Give orders to escort, patrol, warn, besiege, defend, negotiate or retreat. Terrain, supply, morale and movement affect surrender and losses.

An unescorted king risks bandits, sabotage and capture. Distinguish local outlaws from rival forces and raiders. A rumour can start an inquiry. Actual custody needs a captor. In captivity remain the king, send letters, bargain or refuse. A previously authorised regent has limited powers. Verify a ransom demand. Record promises, payments, release and travel home separately. Debts survive release.

## 6 · Histories and copies

- **Chronicle.** Save the opening world and ordered changes, actor, role, time, cause, affected records, random draws, offers in order, the options left untaken, both advisers’ words and actions, Fate, the ruling and result. Save enough to recover each moment. Append corrections. Defer simulation of unchosen paths.
- **Succession.** An heir continues the existing world with its roads, laws, debts, friendships and grievances. A ruler’s tenure is separate from a day-one start.
- **Last walk and reset.** Preserve the ending and record the walk for a trailer. Hold or tap a doorstep to compare occupants. Create a fresh identity from the untouched start while keeping previous histories and preferences. Reject old orders. A failed save leaves the current world active.
- **Save version.** Tag format, rules, map, world, ruler and last event. Commit a checkpoint and subsequent changes together. Keep the last valid copy. Upgrade a duplicate, verify totals and restore the original on failure. Offer file export and import from 1A. Explore optional private backup without login. A browser-only copy can disappear. See [storage tests](ROADMAP.md).
- **Friends.** One room, one king, one clock. Friends can fill adviser, noble and petitioner roles with funny, rude or serious scripts within their authority. Restore role and knowledge on return. A missing adviser falls back locally. Pause a missing king’s decisions unless already delegated. A bystander can watch in third person from the gallery, follow a public participant or stay in town. No orders, time control, private information or blocking movement.
- **Ship copies.** Once the complete game passes its launch checks, package a common map, versioned rules, local advisers and rival, credited assets, recorded examples and case conditions. Show lived outcomes separately from new play. Strip private history and service access. Prove two copies diverge offline with different roads, choices and saves. Keep our original intact.

## 7 · The player’s view

**Controls.** Landscape iPhone Safari first, usable portrait, then PC. Left thumb brings up the stick. Push farther to jog. Drag elsewhere to look simultaneously. Walk out of court whenever free. On PC use WASD or arrows, Shift, mouse drag, C for view and E for action. Keep both shoulder and first-person views. Pull in at walls without losing the exchange, footing or faces.

**Screen.** Menu holds Resume, Settings, Credits and Home. Keep Map and Bag separate. Show floor, route, known closures, stale reports, travel time and readable labels. Distinguish personal belongings, held goods, vault stock, change in transit and spendable funds. Give journal entries a destination and next due action. Keep captions, controls and prompts clear of phone edges.

**Access.** Default captions with speaker, repeat and history. Give every significant sound a visible cue with direction and urgency, including bell, alarm, calls and approaching riders. Test muted play. Offer larger reflowing text, contrast, icons plus words or patterns, reduced motion, adjustable look and inversion. Offer one-thumb play with tap-to-walk along a real path, drag to look, stop on tap and tap alternatives to holds.

**Audio owner — Claude.** Maintain the cue list, sources, permissions, file sizes, triggers, captions and mix. Start 1A with one sound layer for boots, coins, door, cart and bell. Target under 1 MB initially. In 1B add well, wind, animals, oven, mill, crowd, alarms and distinct recorded or generated adviser voices matched to captions. Preload only the next exchange, target under 2 MB of speech per encounter. Fall back to captioned prepared lines offline. Test distance, wall muffling, separate effects, speech and music levels.

### Art bible · starting rules for Fable

| Element | Rule to prove in milestone 0 |
|---|---|
| Reference and colour | Match [the evening hall](../../../../state/playtest/kingdom-2026-12-18-live-01/frames/landscape-throne-play.jpg) against the original seat view. Warm limestone, dark oak, worn iron, linen, wool, oxblood and deep blue, gold star and heartbeat banner. Preserve readable faces in shadow. |
| Scale and surface | Measured people, doors and tools. Try 256 texture pixels per metre on large surfaces and 512 on hand props. Compare at arm’s length. Real joints, tool wear, varied grain, no repeated square patches. |
| People and animals | Shared human skeleton, believable proportions, varied ages, faces, skin, hair, work clothes and layered rank dress. Test fabric seams, fingers, stairs and loaded gait. Articulated animals need planted hooves and believable turns. |
| Light and movement | Cool dawn, moving daylight, amber dusk and local fire at night. Preserve the hall’s window shafts. Match shadow, load and footfall. Show the plough cutting soil and grain parting. No flat crops, toy silhouettes or props floating in hands. |

Kingdom uses **in-house first** for models and animals. Consider scanned or purchased replacements only after a real attempt falls short, with source and reuse rights checked individually. Free measured assets and local CC0 textures and skies are welcome. This project-specific sourcing order takes precedence over the general prop suggestion below. Keep reusable assets separate with IDs, grid coordinates and credits. The [standing fidelity brief](../../../../decisions/3D-STANDARDS.md) for builders follows.

> ‼️‼️ Increase geometric fidelity. Improve silhouette readability. Add secondary and tertiary
> construction details. Ensure every component appears mechanically or architecturally assembled
> rather than booleaned together. Calibrate PBR materials with realistic roughness variation, edge
> wear, decals, and anti-tiling. Validate real-world proportions and maintain consistent texel
> density ‼️‼️

> **CC0 textures** only, wrapped in the colours the object actually has.
>
> Detail to the micro level. Props from Tripo/Meshy (rigged, game-ready) rather than hand-built
> primitives; primitives are placeholders and must be labelled as such.

Use the [master brief](../../../strategy/master-build-prompt/MASTER-PROMPT.md) and [technical gate](ROADMAP.md) before expanding art. Close every playable place at the hall standard in every milestone.

**Stamp.** Heartbeat Observatory on the title or menu. Reach Credits from there. Name Jaron K. Bragg for the idea, Heartbeat Observatory LLC of Fort Wayne, Indiana, and every actual model and contribution. Fable owns the look, Claude the Chancellor and direction, Kite (Astra, Codex desk) the Marshal and systems, Grok the rival. Credit live performances only when present. Keep notices for original art, MakeHuman, Poly Haven, Three.js and all outside assets. Link [home](https://heartbeatobservatory.com/) from pause or results, the listing and trailer.
