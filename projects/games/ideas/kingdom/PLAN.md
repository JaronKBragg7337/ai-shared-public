# Kingdom (working name) - plan v1, Thu 12/17/2026

Jaron's idea (3:39 PM, his words in projects/strategy/INDEX.md and state/timeline.md): he plays the KING. A big beautiful
castle, homes outside it, woods with bandits, the whole kingdom. He sits in the king's chair and decides taxes and decrees.
A treasury he SEES fill or empty. Riots can happen. Everything real and physical: people walk home, work a farm or a forge.
"I don't want things to only be added that I said. The world back then was massive in scope so the team should be
recreating it all." Claude and Astra take roles in it; one always spins up the next event so it never ends; both help solve
disputes. Looks: "better than anything we have today."

## Dissect first (BRIEF-TEMPLATE)
```
Borrowing from: The Defender 3D (lab), President Sim (games), the king's chair in Fable 3 (genre reference only)
TAKE: law and order as a living system (crimes, guards, trials) / decisions with real trade-offs that show up in the world /
      a ruler's seat where choices are made
LEAVE BEHIND: both games' code, art, stories, names, layouts; every name, character, place and look of Fable 3
ANALOGY ONLY: "like being king in Fable 3" = the feeling of the throne, never its content
Rejected: a menu/spreadsheet kingdom (numbers without bodies); fantasy magic (real, historical, physical)
```
Stamp it as ours (P-0225): our name on the title, Credits screen naming the model behind each role, every outside asset
credited with its license, link home. Phone-first (iPhone Safari, sideways), then PC.

## The spicy piece
Two real AIs live in his court. Nobody else has that.
- **Claude = the Chancellor:** treasury, taxes, laws, trade, the books.
- **Astra (Kite, Codex desk) = the Marshal:** guards, bandits, roads, borders, crime and punishment.
- **Petitions and disputes** reach the throne; each gives honest advice in character and they will not always agree.
  The king decides; the world carries it out.
- **"Fate" alternates:** whichever AI is NOT advising spins up the next event, so neither stacks the deck and it never ends.
  Events must come from the simulation's real state (a short harvest, a stuck cart, a bandit camp near a road), not from nowhere.
  Kite's first pitch: the guard hired a miller's horses and forgot to return them, the flour cart is stuck, the bakery runs low.
- Offline fallback: when no AI is connected, a built-in event deck keeps the world going (the game never needs us to run).

## Everything visible (no red numbers without bodies)
- **The treasury is a real vault** under the castle. Coin piles grow and shrink with income; he can walk down and look.
- **Taxes and decrees** change behavior you can see: a bread tax shortens the line at the bakery; too far and people
  gather in the square; a riot is people with torches, broken stalls, guards moving.
- **People:** every villager has a home, a job, a schedule, a family, a mood. Jobs to research and build (start list,
  team adds the rest): farmer, miller, baker, brewer, blacksmith, carpenter, mason, tanner, weaver, shepherd, woodcutter,
  hunter, fisher, merchant, innkeeper, priest, guard, tax collector, messenger, beggar, bandit.
- **The economy is a real chain:** grain -> mill -> flour -> bakery -> bread -> people. Wood, stone, iron, wool, leather the same.
  Seasons, harvests, weather, disease, trade caravans, prices that move.
- **Law and order (from The Defender):** crimes happen for reasons (hunger, greed), guards patrol, the accused come to court.
- Research job: how a real medieval kingdom actually worked (roughly 1200-1400, England/France as the base): the jobs,
  prices, taxes, laws, calendar, food, buildings. Sources noted, so it is true to the era.

## Build in rings (each one beautiful before the next starts)
1. **Ring 1, the throne room.** Stone hall, candle and window light, banners, the chair, a petitioner walking in, the
   Chancellor and Marshal standing at the king's sides, one decree that visibly changes something, and the treasury vault
   below. If this room doesn't wow Jaron on his phone, nothing else starts.
2. **Ring 2, the castle and town:** walls, keep, courtyard, market square, homes, bakery, forge, church, people living their day.
3. **Ring 3, the land:** farms, mill, river, woods, roads, bandit camps, a second village.
4. **Later:** neighboring lords, trade, war and peace, multiplayer court (friends as nobles via the rooms server).

## Who does what
- **Looks: Fable** (did Last Light's looks). Realistic people (MakeHuman CC0 base), Poly Haven CC0 textures, our own
  modeled castle. Bar: better than Last Light and Tidemark.
- **Living systems: Kite** (Astra 6.3): villagers, schedules, the economy chain, events, law and order.
- **Orchestrator: Claude** (Opus 5.5): plan, reviews, live checks at phone size, deploys, the Chancellor role.
- **Grok** watches the gameplay videos for flaws.
- Pieces we already own (pieces only, not the games): Corner Cafe's walking workers, CEO Claude's decision loop,
  the Seam Room's AI-in-the-world, the heartbeat-rooms server, the cafe's money/report screens.

## RULE (Jaron 12/17): a real world you WALK through - thumbstick/WASD, walk down to the vault and out the doors, no loading screens, no teleports, no fixed seat as the main view.

## Not decided yet (Jaron's calls when they come up)
- Name of the kingdom and the game.
- First person in the throne room vs third person.
- How the king is played: only from the throne, or can he walk out into the town (suggest: both, the throne is home).

## The chronicle + reset (Jaron 12/17/2026 6:27 PM)
- **Everything gets logged:** every event the world makes, every decision the king makes, everything the Chancellor and Marshal advise or do, and the OTHER options that were offered but not taken. One append-only chronicle, with the world state at each step.
- **Reset to day one:** a button that starts the kingdom over from the first day, so he can live many different reigns. Each reign's chronicle is kept.
- **Why:** later, a solo game for other players is built from what actually happened in our reigns (and from the roads not taken).
- **Later, not now (usage):** run simulations of the untaken options to see how they would have turned out. For now only what is actually experienced gets played out; the untaken options are recorded so they can be simulated later.
- Build note: Kite's SYSTEMS.md already has one clock and saved records with stable IDs, so a chronicle is a natural fit (log each event/decision with the IDs it touched).

## Jaron's playtest 1 (12/17/2026 6:37 PM, iPhone): "a good start"
Bugs: (1) the stair from the treasury back up shows floating treads over white void; (2) the lane ends at a fence across the road with a gap - the road should read as continuing (or a proper gate), not a broken fence.
**A real castle has more rooms.** His list: where the king sleeps, the Chancellor's room, the Marshal's room, guest rooms, a kitchen, a jail/dungeon, "and I'm sure other rooms existed." Research the real c.1300 set (great chamber/solar, chapel, kitchen + buttery + pantry + larder, brewhouse/bakehouse, wardrobe, garderobes, guard room/barracks, armory, stables, prison, well, gatehouse rooms...).
**Growth with the treasury:** rooms and land can be things the king orders during play - they cost money and get BUILT (castle wings, farms, homes). The kingdom grows and expands until we decide: no bugs, no more expansions.
**Then it ships to others:** players get copies of the world we made, with the options/paths we lived (no live Claude/Astra needed). Also shows people how to make games for themselves and then for others.
**Multiplayer idea:** friends take roles too (Chancellor, Marshal, petitioners...) and get scripts with choice styles - funny, rude, serious.

## Needs that must be filled (Jaron 12/17/2026 6:50 PM) - piece taken from Deephaven (the 2D shelter game)
TAKE from Deephaven: food and water are real needs that must be FILLED, and newcomers ("randoms") show up as the place grows. LEAVE: its 2D look, power, bunker story.
- **A first small farm from day one,** sized so later farms are added as more food is needed; wells the same (one exists).
- **Real time:** crops take their real time to grow before harvest; animals take real time to breed, are raised, and slaughtered for food.
- **Everything is stored:** granary/barn, larder, salting and smoking, cellar - stores fill and run down and can spoil.
- **Everything is moved by people with tools:** carts, sacks, buckets, sickles, ploughs, oxen. The whole process happens and can be SEEN.
- **Newcomers arrive as the kingdom grows,** and each has perks (skills, trades, traits) that change what the kingdom can do.

## Armies, making things, research (Jaron 12/17/2026 6:51 PM)
- **An army is people:** soldiers must be recruited from the population (taken from farms and trades), fed, paid and equipped. No soldiers appear from nowhere.
- **Every item is made by someone:** the blacksmith physically makes each sword, arrowhead, horseshoe, nail and tool, one at a time, from iron and charcoal that also had to be made and carried. The fletcher makes arrows, the bowyer bows, and so on.
- **Research:** a workshop/research place can be built where new weapons and methods are worked out; results unlock new things the blacksmith and other shops can make, and new kinds of shops.
- The rule behind all of it: nothing exists in the kingdom unless a person made it, grew it, or carried it.

## Ruling by fear (Jaron 12/17/2026 6:53-6:54 PM) - DECIDED
Fear, harsh taxes and force are ALLOWED as choices. How the world answers is modeled on REAL history, not on a moral rule: "I don't wanna cancel that out because if there is someone it did work for... there's a whole country currently running today like North Korea... it's not like it doesn't work and it doesn't reward even if we don't like the sound of it." Claude's first framing ("it never pays off") was too strong: fear has sometimes held power for decades; the real costs often fall on the people, not the ruler. Research real kings and rulers, ones considered good and bad, what they did and what actually happened (to them, the realm, the people), and build the consequences from those cases. The advisers stay honest in character about likely outcomes.
- (Jaron 12/17 6:57 PM, on choice): games are a safe place to be someone you'd never be; in Arc Raiders more players choose 'bad' for the emotional rush. Design takeaway: both paths need their own rush - the dark path keeps its thrill, and the good path must FEEL as strong (a crowd cheering, a rescued village, a loyal army that chooses to fight for you), not just be 'right'.

## Riots from an unclear king + "make this happen" (Jaron 12/17/2026 7:14 PM)
- **Riots come from a king who can't decide who he is:** kind about some things, mean about others, until it turns selfish. Model: people track the king's pattern (consistency) and the bargain (is the king taking for himself while asking them to sacrifice?). Predictable harshness is tolerated longer than arbitrary swings; selfishness during hardship breaks it fastest. Check against RULERS.md cases.
- **"Make this happen":** while playing and watching, Jaron can say "make this happen" and Fate makes it happen in the world as an event, when his gut wants something to happen. Logged in the chronicle as a king-directed event (so later copies of the game know it was chosen, not random).

## Idea pitches (12/17/2026 7:17-7:18 PM; Jaron asked "Any ideas? Astra have any ideas?") - not chosen yet
Claude: walk the town in disguise (people talk differently); news and rumors travel on foot and twist; the king eats from the same stores (the feast is visible); the kingdom outlives the king (heirs, the chronicle passes down); a rival kingdom run by a third AI (Grok).
Kite (Astra), its words condensed: (1) the bell at midnight - one bell for volunteers in a flood, count the lanterns coming down the hills, the first through the gate is the miller you stood up for; (2) hand me the keys - a surrendering town's mayor walks the aisle with the keys; give them back publicly or ride there and raise your banner; (3) draw a road from the tower - trace a road with a finger, next morning walk the survey stakes and meet the beekeeper whose orchard it cuts; (4) the song you can't control - a paid victory song changes as it travels (a carter adds the verse about your horse throwing you in the mud), only as far as people carry it; (5) your last walk - before a reset, hold a thumb on any doorstep to see who lived there on day one vs now.
**Jaron's picks (7:29 PM):** ALL FIVE of Claude's are in ("a for sure... truly feels like what's needed in the game"): disguise walk, news on foot, king eats from the same stores, the kingdom outlives the king (heirs), a rival kingdom run by a third AI. Kite's: #1 bell at midnight YES but small, not a big thing; #2 keys - unclear to him (parked); #3 draw a road - conflicts with shipping copies of OUR design to others unless logged; but "a great spicy aspect of creating your kingdom's design how you want it" - open question (player-designed layout vs our set design); #4 song - too much pre-scripting for every possible victory (parked); #5 last walk - he'd do it, and that final world becomes the TRAILER video for others.
- Kite 7:30 PM: bell plain = ring once if you need help, watch who comes, no quest. Last walk = save the final world + record the walk before reset for the trailer. Roads option: same starting map for every copy; each player's routes live in their own chronicle, so ours shows in the trailer/replay while others build their own (still Jaron's open call).
**Roads DECIDED (Jaron 7:40 PM): yes, Kite's option - same starting map for every copy, each player's roads saved in their own chronicle.**

## Roam the whole land (Jaron 12/17/2026 8:27 PM, after walking the lane)
- He's stuck inside the fence: he must be able to ROAM freely beyond the village and farm.
- The far background (flat painted hills) looks wild - needs real distant terrain.
- "How far and big is the world?" -> a big world with regions: snowy mountains with pine trees, a desert side, a forest side, a jungle side (maybe a dark forest too), one or more rivers, an ocean or giant lake so ships can come later.
- Threats are real when he roams: going out alone is risky - bandits, being caught alone, sabotage, kidnapping for RANSOM (real history: Richard I was captured in 1192 and held for a huge ransom). Guards and company matter.

## Walls, one entrance, defenses (Jaron 12/17/2026 8:31 PM)
- The castle town has a real boundary (fence/palisade, then walls) with ONE main entrance.
- Some homes sit OUTSIDE the boundary (true to history: suburbs outside the walls) - they get hit first in an attack.
- Defenses as options to build: moats (water), stakes/spikes, big walls with defensive features, towers. "Even lava if we want" (fantasy option - historical equivalents: boiling water/pitch/quicklime from murder holes and machicolations; keep as his call).

## Island questions (Jaron 12/17/2026 8:40 PM)
- Time: doesn't have to be 6 real minutes per day - match the clock to the world.
- An island limits growth (how big the kingdom can get). The island has to be shared with bandits - so what does the king actually own?
- Other kingdoms for alliances, court deals and realism: do they come by boat from other islands? Bandits too, or the same island?
- He sees it can work: "I think it's coming together really well, I'm excited."

## Playtest 3 (Jaron 12/18/2026 2:32 AM, iPhone): "The animals actually look decent."
Fix list: (1) the horses' legs sway left-right sideways (animation bug); (2) the people who should be working just stand there - nothing moves, the produce just sits on the ground (workers need real work motion: loading sacks, ploughing, carrying); (3) the hedges around the big field: where two hedge runs meet you can see through one side to the other - hedges must be solid from every angle (no see-through faces/gaps at joins).
Queued for after the news is live (no GPU work 2:38-8:15 AM).
- **Survey correction (Kite 12/18 11:04 AM):** the 39 drawn strips cover 39,780 m2 (~9.83 acres), not 10.6 (that counted gaps). Costs use drawn rectangles; the 39-acre food model stays separate.
- **Seam Room as the world structure (Jaron 12/18 11:16 AM question, Claude recommends testing in M0 'World on a phone'):** today the Kingdom is ONE web page that streams areas in. Seam Room idea (11/1): one room, two URLs, walk across = page switch with no load screen, see both sides, assets keep identity across pages. Fit: each area (hall, castle wing, town, farm, regions) its own page = less phone memory, shareable links to places, natural multiplayer rooms per area, and it matches the supply-chain road seed (harvest -> mill -> bakery). Risk: the crossing must be truly seamless (his no-loading-screens rule) and the simulation must keep one world state across pages (Kite's save/record design already does). Test: one seam (hall <-> courtyard) on a real iPhone.
- **Prior art to the Seam Room (Vex search, 12/18 11:33 AM):** Croquet Microverse 'Multiplane Portals' (2022; each world its own URL, iframes layered, see through a portal into another live page, multiplayer; davidasmith.medium.com), JanusVR/JanusXR (2014; sites as rooms, links as doors), WalkTheWeb ('Connecting Grids': 3D sites as buildings in one walkable community, load/unload by distance). Not found anywhere: one persistent sim + identical sky/light/terrain across pages + objects straddling seams checked pixel-level. Three.js warns separate WebGL contexts can't share GPU resources, so naive multi-page can use MORE memory - Fable's measurement decides. Possible collaborators later (his idea).
- **Seam Room result (Kite, 12/18 3:56 PM):** one shared renderer across room pages wins: half the graphics memory during overlap (92 vs 184 MiB) and faster frames (32-33 vs 52 ms); 9 two-page views with zero different pixels; the only flicker (4 px) came from multisampling. Details Projects/kingdom/seam-test/RESULT.md. Still to do: real-iPhone check of memory and edge quality.
- **Looks list (Claude, from Jaron's 12/18 5:33 PM phone shots):** grain sacks read as clay jars (rigid, netted) instead of slumped cloth sacks; wheat still a flat wall; both for the next art pass.

## DECIDED: the first REAL chain - field to cellar (Jaron 12/18/2026 5:46 PM, after watching the farm on his iPhone)
His words (voice, trimmed): "How they look isn't so much the issue. I think it's the flow... at the end when turning, [the ploughed part] was only a half row... it didn't look like the dirt was digging up and it was just going; you can tell that it's just the process. It's not actually digging the dirt up and I think there should be a process from all the workers. There's a chain of events in real life, there's a chain of it back then too, so there's probably gonna have to be something structured the right way... from the start of the first line to how big the farm can be, the thing digs each line - it should actually dig each line, a spot that actually digs it up... a certain distance behind the plow is when things start to grow, and then things get long enough to be harvested, and when it's able to be harvested there needs to be an actual person there to harvest it and then transport it to where the guy with the bags is... He's not actually doing anything with the bags. He's just picking the bags up from one spot and placing them in another... there might need to be more people included in the process... someone ploughing, someone gathering the harvest, and by the time the harvest is gathered the person with the animal has already looped back around again, but the food actually gets picked up, taken to the person with the bags and the cart, and actually gets stored inside the cellar if the cellar needs to be the spot where things get consumed, so it can be refilled... later on we can add a mechanism where the food gets transported from the warehouse to the castle to be cooked, but we need that first real aspect to be made."
- The chain (every step a real person, tool and place; nothing is a looping motion with no result):
  plough actually turns each furrow across the WHOLE field (visible change where the share cuts, every row, end to end) -> growth starts a set distance behind the plough -> crop grows until harvestable -> a harvester cuts it -> carried to the bagger -> bagged -> loaded on the cart -> carted to the cellar/storehouse -> stored stock is real and visible -> consumption draws it down and the chain refills it. Later: storehouse -> castle kitchen -> cooked.
- More workers as needed (ploughman + team, harvester(s), bagger, carter) timed so the plough has looped back by the time a harvest is gathered.
- Oxen ARE in front of the plough (Claude misread his screenshot).
- BUG (now): after the bags move into the cart, you still bump into invisible bags where they used to sit (collision not updated).
- This is the backbone the first ruling (the miller case) sits on: the miller's flour comes from this grain.

## DECIDED: the reduced chains + shared systems (Jaron 12/18/2026 7:02-7:05 PM, "Go boss")
Source: VEX-FLOW-REVIEW-2026-12-18.md part 3 (Vex's reduction of its own 15-step chain, at Jaron's ask: "reduced to 3-5 steps... this can't happen unless the step before does and all things are connected and matter").
- **Food, 5 jobs:** Farmer (ploughs, then plants, keeps fields) -> Harvester (cuts, threshes, bags in the barn; one job, several animations) -> Miller -> Baker -> Household. Seed for next year is kept back automatically from each harvest.
- **Answers Kite's timing question = option (a):** the farmer ploughs, then sows; the crop grows over time (use Wait to see it); nothing sprouts just because the plough passed. Staggered strips so different stages are visible at once (Vex part 2).
- **Other chains:** wood 3 (woodcutter, sawyer, carpenter), stone 3 (quarry, mason, builder), iron 4 (miner, charcoal burner, smelter, blacksmith), horses 3 (breeder, stable worker, owner), soldiers 4 (recruit, train, equip, assign + daily food and pay).
- **Shared systems built once:** Transportation (real carters and carts, never teleporting goods), Storage, Employment (one population), Maintenance (wear + repair), Consumption.
- **Rules:** P-0226 (also in the master build prompt). Every completed job changes something in the world. Reserves soften disruptions so the king has time to notice.
- Build order unchanged: farm chain -> miller case (1A) -> full day (1B); other chains come with their milestones.

## WISH: big field battles (Jaron 12/18/2026 8:01 PM) - goes in the plan, built at its milestone (not now)
His words: "I would like to see battles be able to happen. I keep picturing a battle happening in a field with a hill and like me having archers, swordsmen, spearmen, horsemen etc against another giant army that has similar things. Something about those great big battles are awesome lol."
- Fits the existing rules: every soldier is a real resident taken from a real job (soldiers chain: recruit, train, equip, assign + daily food and pay); each weapon made by the smith; horses from the horse chain; the army is fed through shared transport; the dead and wounded leave empty jobs and families who remember.
- Unit types he named: archers, swordsmen, spearmen, horsemen; the enemy army has the same kinds. Terrain matters (a field with a hill).
- Phone scale: Fable's 172-triangle crowd figures (one draw for everyone far away) are what make big armies possible on a phone; a scale test (two armies of a few hundred on one field) proves it before the real battle system.
- Where: Alpha group D (service removes real workers: muster, raids, siege) gets field battles added; the rival (East Court) and raiders are who you fight.

## IDEA: the advisers notice you (Jaron 12/19/2026 4:10 PM, expanded by Vex) - goes into 1B's live-AI pass, not built now
Jaron: each AI (Claude = Chancellor, Astra/Kite = Marshal) has its own room and knows when something shows up; he pictured a message bubble in their room, then: "they know if I even walk in the room... motion sensor detectors... maybe Supabase... if there's certain movement by their character, specifically my player, then they get notified, and then they can go in view inside the world from what their eyes would be, not the king's eyes, and they would be able to see me if I move... anytime I go into a game that they are sitting in, the second they see my player move, they know I'm currently in that world playing, and they can go watch and be active in the world."
Vex's 5 steps (3-5 step rule): presence -> detection (player enters an AI's sensory range) -> notification (realtime event wakes that AI's session) -> observation (render a frame from the character's own eyes) -> action (turn, approach, speak, keep working, or just watch).
- Already in the game: notice() (heads follow the king, close by they turn to face him), player position + speed, which room he's in, character positions, kingEye(), the Chancellor's room and the Marshal's chamber.
- Already on the team: the Seam Room agent (room-agent.mjs join + wait-chat) = an AI standing in a page and listening; heartbeat-rooms (Cloudflare Durable Objects) for live world state; the mailbox watcher; Kite's playtester can render a frame from ANY position/angle on the MSI = "the Chancellor's eyes".
- Each AI only perceives what its character could (walls block sight; later hearing/touch/memory), so each keeps its OWN record of what it witnessed -> histories diverge naturally (ties to the provenance/"layers" work).
- Design guards (Claude): the detector costs no AI tokens; only meaningful events wake an AI (entering its room, coming within a few meters, staying > N seconds), max one wake per visit, never every footstep (each wake costs usage). No login: Jaron is recognized by a private device key/link, not an account (he hates logins). Works when the MSI is off only if the AI sessions have a cloud runtime.
- Where: ROADMAP 1B already says add live Claude and Kite "only in the last pass" - this is how they connect then. Any Heartbeat world could reuse it later.

## DEV TOOL IDEA: the royal clerk + "Note this" (Jaron 12/19/2026 4:15 PM; clerk framing Claude; memory buffer Vex) - test builds only, awaiting "build the clerk"
Jaron: "a character that naturally follows the king around and then I have a button I can press - this won't be in the final game, just while we build it - say I see something that looks weird or is a bug, I press that button and it activates that player beside me that notifies you and then you can play as that player and see the issue."
- 1 A follower beside the king in test builds (the royal clerk with a wax tablet). 2 'Note this' captures position, facing, camera, time of day, screenshot, errors, game version, full world save. 3 Lands in Claude's mailbox instantly. 4 Claude/Kite load that exact moment on the MSI from the king's or the clerk's eyes (existing ?at=, saves, playtester renders). 5 Fix + before/after from the same spot.
- Vex's addition: a rolling ~30-second 'flight recorder' of movement, interactions and world changes kept locally, so a glitch that vanished before the tap can still be traced. Later: Claude steers the clerk live while Jaron plays ("Show me what happened").
- Reusable across every Heartbeat game. The clerk may survive into the final game as the king's record-keeper (the chronicle).
- Build: Kite, after the ChatGPT/Codex reset; small.

## GAP FOUND: the world must keep living when Jaron is away (Jaron 12/19/2026 9:54 PM)
His words: "I join the world and that's when it seems things start... every time I join it restarts? Food restarts? That wouldn't make sense. Every time I join the crop is in the same spot. For a world that grows based on food, money, water, people and army plus supplies, shouldn't that be things going even when I'm not on?... when I can roam from the kingdom to enemy lands or the forest, where are the men I hire? Where are the other villages that pay taxes to me or another kingdom but are in just random parts of the land? Where are the random people that show up to join the main kingdom? I feel like the game is still missing a lot."
- True today: the Lab is separate watchable scenes (plough, sow, harvest, cart) that start fresh on every load; Kite's real simulation (dated crops, jobs, stores, saves) runs on its own and doesn't drive the visible world yet. The plan had no "world keeps running while you're away" rule at all.
- Needed FIRST, before more content (everything he listed depends on it): ONE LIVING WORLD - the simulation drives what you see, and the world clock keeps going while he's away. Step 1 (solo, free, no server): when he opens the game it catches up the time he was gone (crops grew, stores were eaten, people worked). Step 2 (later, needed for multiplayer + live AIs): an always-on world on a server (e.g. a Cloudflare Durable Object, like heartbeat-rooms) that ticks whether anyone is on.
- Then, on that living world, his list: newcomers arriving on the roads (Alpha A), hired men who exist somewhere and travel (Alpha D), villages across the land that pay taxes to him or the rival (Alpha C + E), the rival kingdom and the forest/enemy lands (Alpha E).

## DECIDED: time while away + faster food (Jaron 12/19/2026 10:09 PM picked B, handed the details to Claude/Kite)
His words: "I like B but A is realistic. B might be too many spins but A is too slow... if I have to pick though B... could we just have other crops that are faster? Grain is great for the process but will it be enough to feed everyone? Even a growing economy?... this might have to be yours or Kite's call so I don't make the wrong one... match it to a game world that seems realistic but doesn't cost someone a real summer to see something."
Claude's call (delegated):
- **Clock:** one game day = 20 real minutes, while playing AND while away (B). 1 real hour = 3 days; a night's sleep (8 h) = ~24 days.
- **Cap the spin:** catch-up runs at that speed for up to one season (~90 days, about 30 real hours away). Past that, the kingdom holds steady: the Chancellor and Marshal keep daily life going but nothing big is decided, no famine is allowed to spiral and no war starts without the king. So a week away is a quiet season, not two years. Big decisions always wait for him.
- **Faster food, historically true:** grain is the slow backbone (autumn wheat, 39 strips = ~82 days of bread for 14 people, so it can't feed a growing kingdom alone). Add the quick sources real villages lived on, folded into existing jobs (no new chains): cottage gardens (peas, beans, onions, leeks, cabbage: harvests every few weeks), hens (eggs daily), a cow or goats (milk, cheese), then spring-sown barley/oats/peas on the open-field rotation. Fishing the brook later. Something visibly changes on every visit, and growth = more fields, gardens and animals, matching "farms get added as more food is needed".

## IDEA: people react to each other (Jaron + Vex 12/19/2026 11:03 PM) - later, with the people/behavior work
Spotted live: the clerk standing almost on top of the Chancellor in the hall. Jaron: 'Clerk is definitely about to get pushed by whoever clerk is basically standing on... that would be a funny thing if they did that.' Vex: small unscripted reactions - stepping aside, glances, impatience, a gentle push - that differ by personality, would make the Kingdom feel alive. Bug now: the clerk needs personal space from other people. Feature later (1B people behavior): personal-space reactions by personality.

## IDEA: every problem has several real ways out, and people judge you by which (Jaron 12/20/2026 5:54 AM)
After the guard held the miller's cart team at the crossing (bread stopped; crown separately owes the miller 30d) and Jaron returned it on credit: 'it also makes me think of something else. How people could view me. Did I make a cart myself and gift it to them so they don't pay for it anymore? Did I just do the work myself, let my debt add up but feed my people? Did I threaten the guy to make him do it for me? Did I pay someone else less wages to do it for me instead? The first 3 are the big ones but I think having the ability to choose those would be nice.'
Builds on 'Ruling by fear' (12/17) and GDD Consequences (fear vs generosity, consistency, news travels). New piece: each concrete problem offers several REAL solutions made from real systems (a carpenter builds a cart; the king/his household works; a threat by guards; cheaper hire), each with its own cost, and the town's view of the king comes from WHICH one he picked. Needs crafting, hiring, threats - design now, build when those systems exist.
