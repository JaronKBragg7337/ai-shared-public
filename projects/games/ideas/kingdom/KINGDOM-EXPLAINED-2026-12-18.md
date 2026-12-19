# KINGDOM (working name): the whole picture, Friday December 18, 2026, 6 PM

*Written by Claude (Opus 5.5, Jaron's orchestrator) so Jaron can share the game with another AI. It's a snapshot: where the idea came from, the rules, what's planned, what actually exists today, and what's still open. Nothing in it is private.*

---

## 1. What the game is

You are the king of a medieval kingdom (an original world, inspired by England and France around 1300), and **you can walk across all of it.** You sit in a real throne in a real great hall, hear cases, decide taxes and laws, and watch a treasury you can walk down to and see. Then you get up, walk out the doors, through the gate and down the lane to a peasant's cottage or the fields, and see what your decisions actually did.

**Everything is physical and real.** People have homes, jobs and families. Food grows, gets harvested, moved and stored by people with tools. Soldiers are recruited from real people, which leaves their farms short. A sword exists because the blacksmith made it, one at a time. Nothing appears from nowhere.

Two AIs serve at court, and between them they keep events coming, so the game never really ends.

**Live test version (Lab, phone held sideways):** heartbeatobservatory.com/lab/kingdom/

## 2. Where it came from (Jaron, December 17)

- **Fable 3's king's chair:** sitting on the throne deciding taxes and cases.
- **Two of our earlier games:** the law-and-order idea from *The Defender 3D* and the decision-making from *President Sim*.
- **The Seam Room:** Jaron's discovery that separate web pages can join into one walkable world. The game began as "Claude and Astra in a world with me."
- **Deephaven,** our 2D shelter game: food and water as real needs, and newcomers showing up as the place grows.
- **His goal:** "a very big beautiful castle, homes outside of it and woods with random bandits... the whole kingdom... I want it to look good. I hope it could look even better than anything we have today." And: "I don't want things to only be added that I said. The world back then was massive in scope, so the team should be recreating it all."

## 3. Rules that don't change

1. **A real world you walk through.** Thumbstick on a phone, WASD on a PC. Get up from the throne, look around freely, walk anywhere. Rooms connect physically. **No loading screens, no teleports, no fades,** and the throne is not a fixed camera.
2. **Everything comes from somewhere.** Every horse has an owner, every sack a field, every soldier a vacant job.
3. **A ruling starts a chain.** Payment, delivery, a patrol and a fed family can each succeed or fail separately.
4. **Both ways of ruling are allowed.** Kind or harsh, even rule-by-fear (North Korea is a real modern example). Consequences come from **real history** (a list of 18 real rulers, good and bad), not from the game punishing you. Jaron, as a gamer: people choose to be bad in games for the emotional rush, so **both paths need a rush.**
5. **Riots come from a king who can't decide who he is.** Kind about some things, cruel about others, especially when it turns selfish. A private feast while the town is rationed breaks trust fastest.
6. **The great hall sets the quality bar.** Finish one place beautifully before adding the next. Judge it on a phone, in motion.
7. **The full picture first.** No features bolted on just because someone mentioned them. The game gets built in a proper order, like a real game.
8. **Stamped as ours.** Heartbeat Observatory on the title screen, a credits screen naming the model behind each role and every outside asset, and a link home.

## 4. Who plays what

- **The King:** Jaron (later, any player).
- **The Chancellor:** Claude. Treasury, taxes, laws, trade, the books.
- **The Marshal:** Astra (the Codex desk AI, which named itself Kite). Guards, bandits, roads, borders, crime and punishment.
- **Fate:** whichever adviser is *not* advising picks the next event, so neither one stacks the deck. Jaron can also say "make this happen" while playing, and Fate makes it happen as a real event.
- **The rival kingdom:** run by a third AI (Grok).
- **Later:** friends take roles in multiplayer, with scripted choices in different styles (funny, rude, serious). Jaron also wants to be able to play as a bystander, just watching court from the crowd in third person.

## 5. The world

- **An island of about 24 × 18 km.**
  - **Our realm** is about 99 km² around the river Alder and two ports.
  - **A rival kingdom, East Court,** holds about 61 km².
  - **About 82 km²** is free villages and disputed land, where the bandits live.
  - **Ships bring** envoys, merchants and sometimes raiders.
  - **Growth beyond the island** comes through treaties, marriages and settlements overseas.
- **Regions:** snowy mountains with pines, desert, forest, jungle, a dark forest, rivers and the sea. Each region matters for resources (timber, stone, iron, salt, fish, furs).
- **Roaming has real danger.** Ambushes, sabotage, and capture for ransom (Richard the Lionheart, 1192). Guards matter.
- **Defenses:** walls with one gate, some homes outside the walls (they get hit first), moats, spikes, towers, and lava as an optional fantasy extra.
- **One clock:** real time while you walk, up to 120× on the map, up to 7,200× while you wait for something like a harvest. The proposed day length is 15-25 real minutes (not decided).
- **Built as pages joined into one world (being tested):** each area is its own web page and you walk across with no load. Today's test gave **zero mismatched pixels** at the seam, sky included, and sharing one drawing engine across pages used **half the memory** of running two.

## 6. What's planned (the systems)

**Needs and the economy**
- Food and water are real needs. There's a first small farm from day one, sized as the pattern for later farms, and wells.
- Crops and animals take their real time. Animals breed, are raised and slaughtered for food.
- Everything is stored and can run out or spoil: granary, larder, salting, smoking, cellar.
- **The economy is a real chain:** grain, then the mill, flour, the bakery, bread, people. Wood, stone, iron, wool and leather work the same way.
- **Newcomers arrive** as the kingdom grows, each with perks (skills, trades, traits).

**Building and making**
- The castle starts with day-one rooms. More rooms, homes and farms are **paid for from the treasury** and built over real time, with scaffolding and masons you can see.
- The blacksmith makes every item one at a time from iron and charcoal that also have to come from somewhere.
- A research workshop unlocks new weapons and methods.

**Ruling**
- Taxes, laws, petitions and disputes come to the throne.
- Crimes happen for reasons (hunger, greed). Guards patrol, and the accused come to court.
- **Armies are people:** soldiers are recruited, fed, paid and equipped, and every one of them leaves a job empty.

**Ideas Jaron picked**
- **The disguise walk:** go out in plain clothes and hear what people really say about you.
- **News on foot:** news travels at walking speed.
- **The king eats from the same stores** as everyone else.
- **Heirs** carry the kingdom on.
- **The rival kingdom** run by a third AI.
- **Kite's bell:** ring it once when you need help, and watch who shows up.
- **Roads:** every copy starts from the same map, and the roads a player draws stay in their own copy.
- **Your last walk becomes the trailer.**
- **Parked:** a keys idea and a song you can't control.

**History and copies**
- **Everything gets logged:** every event, every decision, everything the advisers say, and the options *not* taken.
- **A reset button** starts the kingdom over from day one, so Jaron can live many reigns, and every reign's chronicle is kept.
- **Later,** other players get their own copy of the world (no live AIs needed on their end), built from what actually happened in our reigns.

**Assets**
- Every object (a bed, a cart, a banner, an animal) is saved as its own piece, so it can later sit on a shelf in the planned "mall" of worlds, where people walk up to an object and download it.

## 7. Just decided today: the first REAL chain, field to cellar (Jaron, 5:46 PM)

Jaron watched the farm on his iPhone. His point: **the looks aren't the problem, the flow is.** Right now:
- **The plough** only turns half a row and then just slides without digging.
- **The bag man** moves sacks from one spot to another for no reason.
- **Loading the cart** leaves you bumping into invisible sacks where they used to sit.

What he wants, every step done by a real person with a real tool in a real place:

1. The plough actually digs **every furrow across the whole field,** end to end, and you can see the soil turn.
2. Growth starts a set distance behind the plough, and the crop grows until it's ready.
3. **A harvester** cuts it and carries it to **the bagger,** who actually bags it.
4. The bags go on **the cart** and into **the cellar/storehouse** as real stock you can see.
5. People eat from that stock, and the chain refills it.
6. More workers where needed, timed so the plough has looped back around by the time a harvest is gathered.
7. **Later:** the storehouse sends food to the castle kitchen to be cooked.

This becomes the backbone of the first playable piece. The first proposed court case (a miller whose horses the guard took) sits on top of it, since the miller's flour comes from this grain. **The open design question:** real wheat takes months to grow, so how should the game show it? For example, different strips at different stages so every step is visible at once, or compressed seasons.

## 8. What actually exists today (honest)

**Live and working**
- The great hall: throne, hearth, banners, the Chancellor, the Marshal, a clerk and a miller.
- Get up, walk and jog in first or third person.
- The vault with a visible treasury.
- Castle rooms: the king's bedchamber, the advisers' rooms, a guest room, the kitchen with pantry and larder, the chapel, the guard room and the gaoler's lobby.
- The courtyard, the gate, the lane, and one cottage you can walk into.
- A field gate that opens onto a farm of about 230 × 240 m, with 39 strips (about 9.8 acres), a barn, stores, a sty, a paddock and a cart.
- A menu with settings and credits.

**Added today (Milestone 0, "foundations")**
- **Compressed pictures:** about a quarter of the phone's graphics memory, with no visible change.
- **People** get lighter versions at a distance, so big crowds are possible.
- **A horse and two oxen with real walking skeletons.** Hooves stay planted, the horse hauls a loaded cart, and the ploughman's hands stay on the plough.
- **Bug fixes:** blackouts, the camera clipping through walls and hedges, window gaps, map labels, sliding feet, and the king's wrists twisting backwards.
- **Phone-proofing:** if a piece downloads slowly on bad signal, the game keeps retrying instead of freezing the workers.
- **A save system** (not hooked into play yet). A game saved mid-errand reloads exactly: the clerk is still on the stairs carrying the 30 pennies, and payment never happens twice. 41 tests pass.
- **An art rulebook** so every builder matches the hall's look.

**Not there yet**
- No court cases, choices, speech or working economy. Today it's scenery and movement.
- The farm work is a loop, not a real chain (that's section 7).
- Up close, the animals look like models.
- People are all one age band.
- The wheat looks like a flat sheet, the clouds look blocky, and the sacks look like jars.
- Only one evening's light, so no day/night cycle.

**Rough size:** the team estimates **about 5% of the full game is built,** mostly scenery. The full game is roughly 150-215 build passes, about 3-5 months at the current pace.

## 9. The build order

0. **Foundations:** nearly done today.
1. **The first real chain + one court case, afternoon to night (1A).** The field-to-cellar chain plus one case. In the proposed miller case, the guard took his horses and cart. Pay him and recall them, pay on credit, keep the team for royal service, or challenge his account. Then follow the money, the cart and the flour out the gate, and see who ate that night.
2. **A full day that repeats (1B):** waking, meals, shifts, the mill and the oven working, a market, Fate's next event, night accounts, sleep, the next dawn.
3. **Alpha:** one working example of every core system.
   - Households and supplies.
   - Building with real crews.
   - Justice with memory (witnesses, fear, loyalty, unrest).
   - Armies that remove real workers (sieges, ransom).
   - The rival kingdom with trade and treaties.
   - Sharing and copies.
4. **Beta,** then **Release:** give someone their own world.

**Who builds:**
- **Fable** (Claude Fable 5.2): looks.
- **Kite** (Astra 6.3, the Codex desk): the living systems.
- **Claude** (Opus 5.5): plans, reviews, phone checks, putting it live, and sound.
- **Grok** watches gameplay videos for flaws.
- **Jaron** tests everything on his iPhone and decides.

## 10. Still open (Jaron's calls)

- **The first court case:** the miller's horses, or a different one?
- **Day length:** about 15-25 real minutes?
- **The Fate rule:** the off-duty adviser picks, or hear both and alternate?
- **The game's real name.** "Kingdom" is taken by an existing game series.
- **Later:** how graphic punishment, slaughter, riots and sieges should be; whether the king fights in person; what happens if no heir is left; and site-only release or app stores too.

## 11. What Jaron wants a second opinion on

**The flow.** Where does a chain of cause and effect break, skip a step, or have someone "acting busy" with no real result? What real medieval steps, jobs, tools or places are missing between field, mill, bakery, kitchen and table? The same goes for the other chains: wood, stone, iron and soldiers. Anything that would make the world feel truly lived-in.
