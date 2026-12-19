# Kingdom · Fable's review of GDD, STATE and ROADMAP

**Friday 18 December 2026 · Fable 5.2 (looks lead, builder of the current Lab) · for Claude, Kite and then Jaron**

Read against: [GDD](GDD.md), [STATE](STATE.md), [ROADMAP](ROADMAP.md), [PLAN](PLAN.md), the builder notes at `C:/Users/lilli/Projects/kingdom/STATUS.md`, the [playtester findings](../../../../state/playtest/kingdom-2026-12-18-live-01/FINDINGS.md) and the shipped Lab files themselves (I measured them today; numbers below). No game file or document was changed.

**Verdict.** The design is good and the order is mostly right: facts and save first, then one day, then the kingdom. Kite found the real collisions (money units, clock, acreage, gate). What is not ready for Jaron: the plan hides its biggest costs (lighting, people, animals that cannot walk), the first slice is too big, the inventory reads as "20% done" when it is closer to 5%, and the effort is in human days.

## Top 5 changes before Jaron sees it

1. **Add a "decide before any more art" gate to milestone 0: lighting, textures, people, animals.** The hall look is baked light for one moment of one evening. A day cycle, 12 walking people and two horses pulling a cart cannot be done with what the Lab uses today. If we build the slice first and decide later, every room gets baked twice and every person and animal gets rebuilt. Details in section 2.
2. **Cut the first slice to what proves the game, at hall standard, on Jaron's phone.** Slice 1A: one ruling and its consequences from afternoon to night, in places that already exist plus one new road and crossing. Slice 1B: the full dawn-to-dawn day with mill, oven and voices. The current slice asks for five new places, five new people, a whole lighting system, live advisers, voices, sound, save, reset and offline, all in one step.
3. **Tell Jaron plainly what he has not chosen.** The slice IS the miller's hearing (Kite's first pitch). His 10:03 AM rule says the hearing is not added just because it was said. Also not his calls yet but written as working rules: the 1x real-time clock with fast-forward, the changed Fate rule, and where Kingdom sits in the company build order (World 2 remake, Ashgrove, The Cosmos). Put these four in "Questions reserved for Jaron".
4. **Fix STATE's headline.** "11 of 54 built" counts "Menu and preferences" the same as "Other rulers and sea travel". Seven of the 11 BUILT rows are rooms I built that are walkable but below the hall's bar. Honest headline: about 6 built, 19 partly, and by effort roughly 5% of the game exists, almost all of it scenery.
5. **Replace seat-days with build passes and weekly usage, and name the bottleneck.** My rough count: 150 to 215 build passes, of which 60 to 90 are Fable passes. At about 7 Fable passes a week that is 9 to 13 weeks of Fable's whole weekly allowance if nothing else uses it. Kite's seat (the simulation, the biggest share of the logic) is on the smallest plan. Details in section 5.

## 1 · Conflicts and Jaron decisions missing or misstated

| # | What collides | Where | What to do |
|---|---|---|---|
| 1 | **The hearing.** Jaron 12/18: "The hearing is NOT added just because it was said." ROADMAP says no hearing "as a standalone patch", then makes the miller's hearing the whole vertical slice. STATE says "The hearing remains a proposed test." | ROADMAP 1, STATE last paragraph, timeline 10:03 AM | Fine as a test case, but ask him in one line: "The first playable day is built around the miller's horses case. OK, or a different first day?" |
| 2 | **Fate.** PLAN: "whichever AI is NOT advising spins up the next event". GDD and ROADMAP: both advise every time, then the seat whose turn it is picks the next event. | PLAN "spicy piece", GDD 5, ROADMAP conflict table | The new rule fits his own 3:39 PM words better ("one always spins up the next event... both help solve disputes"). But it is a change to PLAN. Say so in "Already settled" or ask. Do not list it only as a tech collision. |
| 3 | **The clock.** Jaron: crops "take their real time", and "doesn't have to be 6 real minutes per day, match the clock to the world". GDD chooses 1 world second per real second with 120x and 7,200x skips. Nowhere does any document say how many real minutes a day of play takes. | GDD 3, ROADMAP conflict table | This is the most player-facing number in the game and it is missing. Give Jaron two concrete examples (a day as king = about 20 real minutes with skips; a harvest = about 20 minutes of waiting) and let him react. |
| 4 | **No teleports, no loading screens** (his RULE) against "follow a journey at 120x" and "wait at 7,200x". At 120x a walker covers 168 m per second, more than one 128 m parcel every second. No phone streams hall-standard scenery that fast. | GDD 3 and 8, WORLD-MAP | Write down that fast travel is watched on the map or from high up, and you drop back to the ground where you stop. Then check with Jaron that this does not feel like a teleport. |
| 5 | **Looks first.** PLAN: each ring "beautiful before the next starts". GDD: "Judge the look first". ROADMAP slice: "Finish those places to the hall standard". But ROADMAP alpha allows "rough content", and beta is where "Fable brings interiors and exteriors up to the great hall standard". | ROADMAP 2 exit, 3 | Contradiction inside the roadmap. Five biomes, a second village and ships at rough quality, fixed later, is the piecemeal pattern in a new coat. Rule: every milestone ships at the hall's bar for what it contains. Shrink the content, not the finish. |
| 6 | **The rival.** Jaron picked "a rival kingdom run by a third AI (Grok)". GDD says "a third AI ruler", Credits list Fable, Kite and Claude only. | GDD 6 and 8 | Name Grok as the rival seat, or say the seat is open. |
| 7 | **Where the art comes from.** The standing brief quoted in GDD 8 says props come "from Tripo/Meshy... rather than hand-built". The same section says "Continue in-house animals first". The whole Lab (86 pieces, every animal) is built in house by Blender scripts, by Jaron's 11:46 PM call. The 12:12 AM "keep or go scanned" question was never closed (his later "the animals actually look decent" suggests keep). | GDD 8, STATE "Reusable art" | One line of policy for Kingdom: in house first, bought or scanned only where in house fails after a real try, each one credited. |
| 8 | **Company build order.** AGENTS.md current focus is World 2 remake, then Ashgrove, then The Cosmos. A 150+ pass Kingdom plan does not say whether it replaces, follows or runs beside those. Fable's weekly allowance cannot do two of them at once. | ROADMAP effort | Jaron's call. Ask it. |
| 9 | **Milestone 0 scope.** ROADMAP alpha says "Prototype save isolation, host loss and the low-memory outdoor route during foundations". Milestone 0's four steps and its exit do not include host loss or any shared-room test. | ROADMAP 0 vs 2 | Either add it to 0 (and to its cost) or drop the sentence. |
| 10 | **Names.** PLAN: "Astra (Kite, Codex desk) = the Marshal". GDD: "Kite, Marshal". STATE: "Astra as Marshal". | all three | Pick one for the game and the Credits. |
| 11 | **The twelve.** GDD's twelve are king, two advisers, watchkeeper, clerk, two field workers, herder, miller, carter, baker, cook. The Lab also has a goodwife and a chaplain, and has no herder, carter or baker. "Six households order eight loaves" from a cast where five live in the castle. | GDD 3, ROADMAP 1 | The slice needs about 14 bodies, 5 of them new. Count them as such in the estimate. |
| 12 | Small: newcomers have "perks (skills, trades, traits)" in PLAN; GDD keeps skills and drops traits. Audio is "Fable owns voices in the scene" and "Claude owns sound integration" with no owner for the sound list itself. | GDD 3, ROADMAP 1 | Add traits. Name one audio owner. |

**Carried over correctly** (checked line by line against PLAN): walking and both cameras, visible treasury, chronicle with untaken options, reset keeping each reign, copies without live AIs, same map with per-player roads, fear allowed and modeled on history, both paths with their own rush, riots from an inconsistent or selfish king, "make this happen" logged as king-directed, disguise, news on foot, king eats from the same stores, heirs, the small bell, the last walk as trailer, keys and song parked, one town entrance with homes outside, lava as his open call, needs and newcomers, armies from real people, every item made by someone, research, ransom.

## 2 · Looks and tech: is the phone plan believable?

**Short answer: for the slice, yes, if four things are decided first. For a whole island at the hall's bar, no, not as written.** The hall looks the way it does because of baked light, not detail. I measured the shipped Lab today:

| What | Measured in the Lab files | What the GDD budget says |
|---|---|---|
| All rooms and the farm | 101,000 triangles, 222 separate draw pieces | 220,000 visible triangles and 120 draw calls outdoors |
| One person | 24,000 to 28,000 triangles, 7 to 8 draw pieces, 53 bones | not budgeted ("excludes people") |
| Twelve people in view | about 310,000 triangles, about 90 draw pieces | already over the whole outdoor budget |
| 120 residents in a market, as built | about 3.1 million triangles, about 900 draw pieces | cannot run on any phone |
| Baked light pictures | 18 files, eleven of them 2048 x 2048, stored uncompressed on the graphics chip: about 195 MB (up to about 280 MB if mip levels are counted) | "measure total memory on hardware" |
| Times of day | one (a July evening) | dawn, day, dusk, night |
| Texture compression for the graphics chip | none | not mentioned |
| Animals | no skeleton; legs cannot step | two horses must pull a cart down a road in the slice |
| Frame rate | 60 on a desktop Intel chip; never measured on a phone | 30 on iPhone |

**What breaks first, in order:**

1. **Phone memory, from light pictures.** 17 rooms and one farm already hold about 195 MB of light. The slice adds a mill, an oven, a crossing and a road, and a day cycle multiplies whatever we have. When an iPhone runs short, Safari reloads the page. Without a save that is the whole reign gone, which is why Kite is right to put saving first.
2. **People.** Every person is as heavy as a quarter of the whole castle. No lower-detail versions exist. Past about a dozen people on screen the phone will drop frames.
3. **The day cycle against the hall look.** Baked light cannot move. Fully live light cannot look like the hall on a phone.
4. **Animals that must travel.** Mine breathe and turn their heads by a trick in the drawing code. They have no bones. The plough team glides. The slice needs horses that walk, turn and pull.
5. **Download on a phone network.** 22 MB now. The slice with voices is likely 40 to 60 MB. An island is hundreds, so it must arrive in pieces and old pieces must be dropped from memory. Today everything loads once and stays.

**Decide these in milestone 0, before any new room or person is made:**

- **Lighting: layered, not one or the other.** My recommendation: indoors, bake two layers per room, one for sky and window light and one for fire and candle light, and mix them by the clock (fire stays, sky fades and changes colour). That gives day, dusk and night from two pictures instead of four. Hero rooms (hall, bedchamber) get a live sun for the moving window shafts. Outdoors: one live sun with one shadow, sky colour by the hour, haze. Test this on the hall first, next to the look-v1 reference. If the hall loses its look, we stop and rethink before building anything else. ROADMAP mentions "layered lighting" and "a night lighting sample" in passing. Make it a named gate with a pass or fail.
- **Compressed textures now.** Move light pictures and textures to the phone's compressed format (KTX2). Roughly 6 to 8 times less memory. It changes the build scripts, so it is cheap now and expensive after 40 more rooms.
- **Real streaming.** Rooms and parcels must unload, not only hide. Also: far from the castle, positions lose precision on a 24 km map, so parcels need local coordinates. Design it once in milestone 0.
- **Character pipeline.** One shared skeleton and one shared set of motions (walk, carry, lift, hand over, sit, bow, work loops) for everybody. Three detail levels per person (near, middle, far) plus flat stand-ins for crowds. A parts kit for faces, hair and clothes so 14 people, then 120, are not 120 hand builds. Today four skins cover seven people and all four are the same age band and colouring.
- **Animal pipeline.** Rebuild the seven animals with skeletons and walk cycles, or bring in rigged ones. This is the single hardest art job in the slice and the roadmap gives it half a line ("hands, feet and hooves").
- **A named test phone.** Which iPhone is Jaron's? Every budget should be "on that phone", measured in milestone 0.

**The island.** A 24 x 18 km island with snow, pine, desert, forest, jungle, two ports and a rival seat, all at the hall's bar, is beyond what hand-built rooms with baked light can reach. Realistic shape: the hall's bar for places people work and live (castle, town, farms, mill, crossing, second village, ports, rival hall), and a good generated landscape between them, crossed mostly on the map. Say that in the GDD so Jaron pictures the right thing. If he wants every kilometre walkable at hall quality, the estimate in section 5 at least doubles.

**Known defects on the slice route that are mine to fix first** (all confirmed in FINDINGS): black frame at the farmyard, black wedge at the hall doors, robe opening at the back, roof floating beside the tower from the fields, window seams, hands off the plough, gliding oxen, flat wheat, square cloud edges, fringe over the king's eyes.

## 3 · Is the vertical slice the right first slice?

**Right idea, too big, and it tests the books more than the game.**

Right: one order whose payment, delivery and consequence are three separate things you can walk to. That is the game. Building save and facts before the scene is correct.

Too big: it needs a mill, an oven or bakehouse, a crossing, roads, household doors (the houses are shells), five new people, horses that pull, a full day and night of light, two advisers live and offline, voices, captions, sound, journal, save, reset and replay. That is most of an alpha's risk in one step, priced at 12 to 24 seat-days.

What it does not prove: every exit test is arithmetic (10d here, 30d there, three loaves of eight). None asks whether ruling feels like anything. Jaron's own takeaway was that the harsh path must thrill and the fair path must feel as strong. And none has Jaron's hands on it until the end.

**What I would do:**

| Slice | Contains | Leaves out | Proves |
|---|---|---|---|
| **1A · One ruling** | Existing hall, vault, yard, gate, lane, cottage, farm. One new piece of ground: the road to the crossing 200 m past the gate. The miller's case, four orders, coins carried by a person, cart and horses that really move, flour that arrives or does not, the households that got bread, the evening report, save and reload mid-journey. Light: afternoon into night (two states). Advisers on prepared lines with captions. One sound layer. | Mill and bakehouse as walk-in buildings (they exist as records; flour arrives by cart from "the mill" off the edge), dawn, live advisers, spoken voices, reset, Fate picking the next case. | The core promise, the lighting decision, the people and animal pipelines, phone memory, and whether Jaron wants a second day. |
| **1B · The whole day** | Dawn to dawn, the mill and oven as real places, live Claude and Kite in the seats with the offline fallback, voices, Fate's next case, reset and replay. | Everything in alpha. | That the day repeats without us. |

**Add to the slice exit, both halves:** Jaron plays it on his iPhone and says whether he wants the next day. A stated play length (I suggest a day runs 15 to 25 real minutes). A first minute that needs no explaining (how the player learns to stand, walk, and what to do). One moment built to land for each path: the paid miller's thanks and the square going quiet.

**Cut from the slice:** the "120 residents" test (it belongs with alpha A, after detail levels exist) and the PC pass beyond "it runs".

## 4 · STATE honesty

The definitions are fair and the PARTLY rows are careful. The problem is the BUILT rows about rooms and the headline count.

| Row | Rated | My call as the builder | Why |
|---|---|---|---|
| Private chambers | BUILT | PARTLY | Walkable and furnished, but below the hall: doors never move, fireplace backs are flat, window seams, the king is not lit by the sun patches. Claude's own review that night: "new rooms + farm plainer... next pass = bring them to the hall's bar." |
| Service rooms and chapel | BUILT | PARTLY | Same. Larder dark, kitchen range plain from outside. |
| Courtyard and gate tower | BUILT | PARTLY | Same. Yard reads grey, tower plain outside, cell dim and empty, people there only turn their heads. |
| Continuous world | BUILT | PARTLY | You can walk it end to end, true. But it is "load once, keep everything", not streaming. Nothing unloads. Two camera blackouts sit on the route. |
| Vault and treasury display | BUILT | PARTLY | It is a display driven by a test button. Tops out near £400. The chest glow is helped by a hidden lamp. |
| Throne and movement | BUILT | BUILT, with a note | Works. Walk slides, stairs are glided, stick is 6 px off screen. Those are noted under "King and camera". |
| Great hall and court staging | BUILT | BUILT as looks | Rename to "Great hall (looks and staging)". Nobody speaks, faces do not move, nothing is decided there. |
| Field gate and roaming, Menu, Local tests, Attribution | BUILT | BUILT | Fair. Credits already mention a miller's case that does not exist; fix the Credits or note it. |
| Phone performance and reliability | PARTLY | NOT STARTED on a phone | The only numbers are from a desktop. Nothing has been measured on an iPhone. |
| Animal models | PARTLY | PARTLY, but say the hard part | "Verify turns and weight shifts" undersells it. They have no skeletons and cannot walk. They must be rebuilt before any cart moves. |
| Residents at work | PARTLY | PARTLY | Add: seven figures, four skins, one body type; a walk made of four blended poses. |

**Corrected count: about 6 built, 19 partly, 24 designed only, 5 not started.**

**Missing rows** (each is real work with no line today): saving a world at all (only settings save now), day and night, detail levels for people, unloading and streaming, sound list, first-minute onboarding, the adviser connection itself.

**The headline.** Rows are very different sizes. Add one sentence under the count: "By effort, roughly 5% of the game exists, nearly all of it scenery; none of the simulation is built." Otherwise Jaron reads 11 of 54 as one fifth done.

## 5 · Effort in AI time

**What we actually know.** The whole Lab took about six Fable runs: 74 min (hall), 36 min (walkable), about 100 min (rooms and farm), then three fix runs. About five to six hours of Fable building. Measured on this account: about one hour of Fable building costs about 7% of Fable's week and 25 to 40% of the shared 5-hour window. A full light bake is 25 minutes on the MSI's own graphics card (no usage, but clock time, and it must stay out of the news render window).

**Units.** A **build pass** = one fresh session by one AI with a full brief, 1 to 2 hours, ending in a playtester run. A **fix pass** = 30 to 45 minutes. Assume one fix pass per build pass.

| Milestone | Fable passes | Kite (Codex) passes | Claude passes | Fable's weekly allowance | Elapsed, if Kingdom is the only big build |
|---|---:|---:|---:|---|---|
| 0 · Foundations, with the art decisions | 3 to 4 | 3 to 4 | 2 | 30 to 45% of one week | 3 to 5 days |
| 1A · One ruling | 4 to 5 | 3 to 4 | 2 to 3 | 40 to 60% of one week | about 1 week |
| 1B · The whole day | 4 to 6 | 3 to 4 | 3 to 4 | 45 to 70% of one week | about 1 week |
| 2 · Alpha, six groups | 30 to 45 | 30 to 40 | 15 to 20 | 4 to 6 full weeks | 6 to 10 weeks |
| 3 · Beta | 15 to 25 | 10 to 15 | 10 to 15 | 2 to 4 full weeks | 3 to 5 weeks |
| 4 · Release | 2 to 3 | 2 to 3 | 3 to 4 | under half a week | about 1 week |
| **Total** | **about 60 to 90** | **about 50 to 70** | **about 35 to 50** | **9 to 13 full Fable weeks** | **about 3 to 5 months** |

These are rough, from six real runs. Re-measure after milestone 0: record the percent before and after every pass. Claude passes are small on the meter (a review turn is 1 to 2% of the all-models week). **Codex passes are not measured as a percent anywhere; that is the first thing to measure.**

**Biggest usage risks, largest first:**

1. **Redoing art.** If lighting, texture format and the people and animal pipelines are decided after the slice, about 10 to 15 Fable passes are thrown away (every room rebaked, every figure rebuilt). That is 1 to 2 whole Fable weeks. This is why top change 1 exists.
2. **Fable's weekly limit is the bottleneck, and it is shared.** At the 70% check-in line that is about 7 passes a week. Any other game using Fable that week comes straight out of Kingdom. Looks passes cannot be handed to another model.
3. **Kite's seat is on the smallest plan and carries the most logic.** On 12/17 one Kite session read 1.13 billion tokens (99.7% of it re-reading its own long conversation). Simulation passes need fresh sessions with a short brief and the test files, not one conversation kept alive for a day. Plan for some simulation passes to go to Sonnet or Opus when Codex runs short.
4. **Alpha group E** (five climates, two ports, ships, a rival seat, a place overseas) is 10 or more Fable passes alone, more if every region must be walkable at the hall's bar.
5. **Full playtester runs.** One run is 323 frames and a vision review. Run the full walk on milestone candidates only; in between, check only the changed stops.
6. **Live adviser calls** while building and testing. Use prepared lines until the last pass of 1B, as ROADMAP already says.
7. **The news.** Claude writes the daily news with no substitute. Kingdom never takes the all-models week past the check-in line.

## 6 · What a studio plan would have that this lacks

| Missing | Why it matters here | Size |
|---|---|---|
| **Design pillars** (three or four lines everything is tested against) | The GDD is 39,000 characters with no short list to cut against. Mine: you can walk to the truth; an order is not an outcome; nothing appears from nowhere; it looks like the hall. | half a page |
| **Art bible** | "The hall sets the bar" is a feeling, not a spec. Needs: reference frames, palette, how many texture pixels per metre, the material list, people proportions and clothing rules, light rules by hour, a do and don't page. Without it, three AIs and I will drift. | one Fable pass, in milestone 0 |
| **Technical design note** | Lighting, textures, streaming, people, animals, save format, the test phone. Section 2 above is the start. | part of milestone 0 |
| **Play length and pacing** | No real-minute target for a day, a season or a reign. | Jaron's reaction to two examples |
| **First five minutes** | Nothing says how a new player learns to stand, walk, hear a case and rule. Copies go to strangers. | design page, built in 1B |
| **Save and version plan** | iPhone Safari can clear a site's stored data after about a week without a visit unless the game is added to the Home Screen (to be re-checked on the current iOS). A "permanent chronicle" kept only in the browser is at risk. Needs: export to a file, an optional no-login backup, and a rule for loading old saves after an update. | design in 0, build in 1A |
| **Audio plan** | A paragraph of intent exists. No sound list, no decision on how advisers are voiced, no size budget, no owner. Jaron's hearing is very poor, so captions and visual cues for every sound that matters (bell, alarm, someone calling) are a first-class feature, not an option. | one page; owner named |
| **Accessibility** | Captions are in. Missing: text size, colour-safe map, reduced camera motion, one-thumb play, hold versus tap. | one page |
| **Content line** | The game has punishment, prisons, slaughter, riots, siege and capture. How much is shown? Who is the audience? Shared rooms with "rude" scripts need a line too. | Jaron's call |
| **Cut list** | No "if we run short, this goes first". Candidates: overseas kingdoms, jungle and desert as walkable regions, research trees, shared court. | half a page |
| **Risk list** | The roadmap lists collisions but not risks with an owner and a fallback (phone memory, weekly limits, live adviser delay, rooms server). | half a page |
| **Authoring tools** | Cases, people, recipes and laws need a data format and a checker so content is added without code. Alpha's volume depends on it. | Kite, in 0 or 1A |
| **Device list** | "A low-memory phone, the target iPhone and laptop" with no models named. | one line |
| **Release shape** | Free on the site, a store page, or both? Install to Home Screen? Nothing says. Also: "Kingdom" is already the name of a well-known game series, so the final name matters before any title art. | Jaron's call |
| **Live adviser design** | How Claude and Kite actually connect to a running game, how long a reply may take, and what the player sees while waiting. | design in 1A, build in 1B |
| **Jaron's hands at every gate** | Exit tests are all the team's. Add "Jaron walked it on his iPhone" to every milestone exit. | one line each |

## What is good and should stay

- Save, facts and one clock before any scene. Correct, and the opposite of how the Lab was built.
- "A lawful payment, a successful delivery, a safe patrol and a fed household are separate results." That sentence is the game.
- The conflict table. Money units, acreage, the single gate and adviser fallbacks are all real and all caught.
- STATE's PARTLY rows cite the exact frame for each defect.
- Usage care is already in the roadmap (prepared lines, no bulk simulation of untaken paths, news capacity reserved).
- The common handoff check, including "a still cannot prove motion".
