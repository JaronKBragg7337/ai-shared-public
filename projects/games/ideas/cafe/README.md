# Cafe game (Jaron's idea, Sat 12/12/2026 8:12 AM)

His words: "I'd like to see a cooking game. Like how the Christmas game had the workshop? But only a cafe kind of deal.
Customers come in. They order. You are cashier, cook basically all the roles (id want more I was light on that) they leave trash
as tables. It needs cleaned up. You can hire people to do each role too. A store with different types of fryers, grills, stoves,
counters, cash registers, tables, props, trash cans etc. for cooking supplies or well kitchen supplies and equipment has different
perks and cook times. VIP spots can be unlocked as you expand your lot and size of shop. Other shops can be opened up cause you can
go to a map view (it will be a later update so only the first shop and map matters). That was a quick shot so if you have any
ideas too I'd love to hear them!"

- Why it exists: the subject for master prompt test 1 (a fresh idea, so no second racing game can sway the race team's build).
- Round 1: GPT-6 Luna + MASTER-PROMPT v1, brief = BRIEF-luna-master.md (his words + the role list he asked for, filled in by
  Claude: cashier, cook, barista, server/runner, busser/cleaner, dishwasher, stocker/prep, host, manager).
- Build folder: projects/framing-lens-2026-09/fresh-build/2026-12-12-luna-cafe-master/ (not on the site until checked).
- Claude's six extra ideas (rush hours + weather, regulars, surprise inspector, equipment wear + grease fire, reviews, drive-thru):
  Jaron 8:16 AM picked ALL of them for the first build: "All of your ideas are perfect!!" They are in BRIEF-luna-master.md.

## Status (Sat 12/12/2026 9:06 AM): PARKED for another model
- Luna's round 1 ("Daybreak", 18 min) was scrapped by Jaron after playing it: no character to move, "more of a picture than a
  game". Lab page taken down; the run record is in projects/framing-lens-2026-09/fresh-build/2026-12-12-luna-cafe-master/.
- The idea and the full brief (his words + 9 roles + all six extras he picked) stay here for the next model.
- Add before the next try (from what Luna missed): "You walk your own character around the cafe (thumbstick on phone, WASD on
  computer) and do each job by going to its station; customers and workers visibly walk, carry, cook, wipe and mop."

## Jaron, Sat 12/12/2026 11:28 PM: he wants a very good full game (his "Luna" here was voice-to-text for SONNET, see below)
> "Let's see Luna do the cafe build? With the new build prompt? Not gonna lie, don't even want to try with the Luna one. Hopefully
> it doesn't give an influence on the other one but I truly would like a very good full game like a cafe cooking game lol"
- So: the cafe is now an IMPORTANT build (a real game), not a test subject. The Luna word ladder uses some other throwaway subject
  (memory: test subjects never reuse an important build's subject).
- Builder: a strong team after the resets (Claude Wed 12/16 3 PM, OpenAI Fri 12/18 11:05 PM), likely after the race game, with
  MASTER-PROMPT v1 + BRIEF-luna-master.md + the walk-your-own-character line. Keep Luna's Daybreak out of the builder's sight (clean
  build: the next builder sees only the brief, never the scrapped version).

## Correction 11:28 PM: "NOT Luna. Sonnet" (voice-to-text)
Jaron meant Sonnet: "Let's see Sonnet do the cafe build? With the new build prompt?" Started 11:29 PM: Claude Sonnet 5.5 (Claude
subagent), MASTER-PROMPT v1 + BRIEF-luna-master.md + a "YOU ARE IN THE CAFE" line (walk your own character, do each job at its
station). Fresh folder C:/Users/lilli/Projects/cafe-sonnet/build; told not to open other builds (clean: it never sees Daybreak).
No heavy GPU 2:38-8 AM. Prompt copy: prompt-sonnet-2026-12-12.txt. Claude usage at start: week 63% (Fable 72%), reset Wed 3 PM.
- 11:35 PM (Jaron: "We might already have assets sonnet can use too don't we?"): sent Sonnet an allowed-asset list mid-build:
  Poly Haven CC0 textures/HDRIs/scanned furniture (hb-render/assets), CC0 photo textures from the race game (tex/ only), and the
  MakeHuman CC0 people pack (customers + staff). Kenney furniture kit flagged as low-poly toy style (fights the realism bar):
  placeholders only.

## Sonnet 5.5 build: "Corner Cafe" (finished Sun 12/13 12:51 AM)
- **Run:** started 11:29 PM Sat, about 83 minutes, 231 tool uses, ~736K tokens; Claude weekly (all models) went 63% -> 66%.
- **Built:** you walk your own character (thumbstick / WASD) and one gold button does the job at the station you stand at:
  register, grill, fryer, stove, oven, coffee/blender, serving, clearing/wiping, trash to the dumpster, mopping, dishes,
  unpacking, prep, greeting, drive-thru window. Raw/done/burnt food. 10 hireable roles (wage, growing skill, trait) using the
  same actions as the player. Reviews + tips + trash, supplies that run out, 8 named regulars, rush hours + rain/mud,
  surprise inspector with an A-D card in the window, equipment wear + fryer fires, shop, lot expansion (VIP lounge,
  drive-thru), town map, save with backup. 17 MB of CC0 textures/props/MakeHuman people, no outside requests.
- **Sonnet's own look verdict:** NOT signed off; weakest shots score 3 of 5 (street outside, the busy lunch crowd, the map,
  the fire). Real-looking: parquet, brick, tile, steel, people walking/carrying/sitting/wiping, night-rain light. Still fake:
  plain slab counters, bare street, toy car, glow-sprite flames, flat map, name tags clutter with 20+ guests.
- **Live test page (unlisted, noindex, full-screen home-screen app):** heartbeatobservatory.com/lab/corner-cafe-test/
  (commit efbdaf6e). Live check in iPhone-sideways WebKit: loads in ~10 s, 0 errors, 0 failed files, no sideways spill,
  How-to card -> Open the cafe -> walking all work. Real iPhone not tested yet (Jaron is the real-device check).
- **Test-browser trap found:** our Playwright WebKit on Windows blanks ANY WebGL canvas after a resize (a bare red test canvas
  too), so the cafe's automatic quality step looked like a black screen there. Not a game bug; WebKit shots use ?quality=high.
- **Jaron's first iPhone play (Sun 12/13 1:17 AM):** the turn-sideways prompt works; sideways in Safari, the top bar hid the tops
  of the kitchen appliances. His ask: "Can it be zoomed out a bit?" **Fix (Claude Opus, labeled as a change after Sonnet's run):**
  sideways camera span 14.8 -> 16.4 (view.js) plus a lens shift of ~60% of the top bar's height (main.js fitView), so the stove,
  fryer, prep table, coffee machine and sink show below the bar; portrait unchanged. Checked locally at 852x368 / 844x390 /
  390x760 and live at 852x368 (0 errors). Site commit 55f1246a; same edit in Projects/cafe-sonnet/build/js.
- **Jaron (1:39 AM):** "Sonnet did an amazing job!! ... beyond impressed." Bugs he saw: guests suddenly coming too fast; boxes
  floating wild. A 4-agent Sonnet playtest started at 1:42 was stopped at 1:48 at his word ("Maybe just the known things I said
  for now"; he may fall asleep, news soon, no night builds). The full playtest (first-timer / owner / breaker + verifier) is saved
  as a workflow script and can rerun by day.
- **Fix (Claude Sonnet 5.5, 1:48-1:52 AM, 123K tokens):** (1) guest flood = the rush curve ramped 0.4x -> 2.0x in ~1.5 game hours
  and the crowd multiplier jumped instantly on star/weather/lot changes; now wider, lower rush bumps (same daily total, ramps over
  ~3 game hours) and an eased multiplier (sim.js). 5-star test day per hour: before 2,7,4,2,3,7,... after 3,5,4,3,4,5,...
  (2) floating crates = rows stacked 0.5 apart but a crate is ~0.345 tall, with odd rotations; now stacked at the crate's real
  height, square-on (view.js:134). Scenario tests, sim test and world validator pass. Live 1:55 AM (site 38eddbc4), checked at
  852x368 with 0 errors. Real-iPhone feel not yet checked (Jaron).
- **Jaron's long play (Sun 12/13 2:36-2:52 AM, iPhone, UPRIGHT via "Play anyway"):** reached Day 4 with 5 hires (Hana, Leo,
  Lucia, Ines, Felix); Day 2: 17 served, 1 walkout, 4.4 stars, cash $171; Day 3: 12 served, 2 walkouts, 4.0 stars, cash $213.
  **Next fix-pass list (from his screenshots, not fixed yet; he said no night builds):**
  0. **Jaron's own catch (3:07 AM), first priority:** "people getting stuck on each other which made them not go where they
     needed to in time." Staff and guests block each other in narrow spots (counter gap, kitchen aisle) and arrive late;
     likely feeds the walkouts too. Sonnet's own build report already listed "proper avoidance steering so people stop
     overlapping" as a next step: people should yield or step aside, and reroute when blocked.
     **Jaron's addition (3:09 AM):** "the place almost seems like it should be slightly wider so it doesn't happen but that
     means the expansions get a boost to if so." So: widen the starting cafe a bit (wider counter gap and kitchen aisle) AND
     scale every lot expansion up to match, so each upgrade still feels like a step up. Keep the world validator passing and
     re-check that the camera still fits the wider room at 852x368.
  1. **Plates leak:** 14 clean at start -> 7 (end Day 2) -> 2+1 dirty (end Day 3) -> 3 (Day 4); likely why guests "never got
     my food" / walked out. Leads: doServe (actions.js:151) takes a plate for every non-drive-thru order, so TO-GO orders may
     leave with plates; replacing a table in the shop wipes its dishes (sim.js:152); dishes carried at closing time may vanish.
  2. **End-of-day money doesn't add up:** Day 3 lists sales $331 + tips $36 - wages $157 - rent $25 = +$185, but cash rose only
     $42. Supplies/crates (auto-order) and shop buys aren't shown; add them so the summary balances.
  3. **Upright framing:** the cafe sits in the top half; the bottom third is empty street; the right side is cut off.
  4. Minor: the same review line twice in one day ("Perfect cup, perfect seat. See you tomorrow.").
- **Fix pass 2 (Sonnet 5.5, 8:05-8:46 AM, ~352K tokens), live 8:5x (site 6c0316ca), checked live sideways + upright (0 errors,
  plates 14, validator ok):** (0) jams: walkers sidestep, keep right, re-plan around standing people; own idle/to-go/greet spots;
  room x stretched 15% (start 12.6 m wide, Bigger Shop 19.6 m; counter gap 1.8 m, aisle 1.3 m); busy lunch stuck-time 29.4% ->
  1.7%, average wait 22.2 -> 18.3 s, walkouts per day down; also fixed a stuck "on break" flag that stopped auto-ordering.
  (1) plates: leaks were walkouts mid-meal, day end on seated guests, table swaps, a busser's tub across the day change, saves
  (not to-go); now 14 held across 3 days. (2) day summary lists every spend and balances. (3) upright camera steeper + fills
  the strip (on a 390-wide phone the zoom limit still leaves a band at the top; Jaron to judge). (4) no repeated reviews.
  **Open (not fixed):** with all roles hired, burnt food rose (~14.5 vs 9.7/day at lot 0: the kitchen is now the bottleneck);
  Sonnet flags dine-in guests may never pass finishOrder (sim.js:402), so only to-go/drive-thru may tip/review/count.
- **Dine-in tips bug FIXED (Sun 12/13 ~8 PM):** GPT-6.3 Astra (read-only check, ~1% of OpenAI's week) confirmed Sonnet's flag:
  finishEating (sim.js ~429) never called finishOrder, so dine-in guests paid but never tipped, reviewed or counted as served
  (the shared review lines made screens look normal). Claude Opus added the one call. Same scenario (scen.mjs): served 10 -> 37,
  tips 10 -> 37, reviews 17 -> 42, stars 3.28 -> 4.16. scen.mjs / scen2.mjs pass. Live on /games/corner-cafe/.
- **Prices up ~25% (Sun 12/13 8:10 PM, Jaron: "what customers pay should be a bit more"):** coffee/tea 4->5, latte 6->7.50,
  shake/smoothie 7->9, fries 5->6, chicken/burger 11->14, pancakes 9->11, soup 8->10, pasta 12->15, muffin 5->6, cake 8->10, pizza 15->19.
  Tips scale with price. Tests pass. Live. Save already keeps day, money, stars, grade, stock, equipment, every hired worker (name,
  look, trait, level, wage) and regulars' loyalty/visits, in the browser on that device.
- **Jaron's play after fixes (Sun 12/13 8:19-8:30 PM, iPhone upright):** "I'm lowkey actually REALLY enjoying this game." Day 1: 27 served,
  0 walkouts, sales $337 + tips $93 (dine-in tips working), hires $260 -> cash $137; Day 2: 26 served, 0 walkouts, 0 burnt, +$131,
  inspection 92 = Grade A, 4.8 stars. Small things for the next pass: the same review twice in a day again ("Friendly staff and a
  great latte"); two workers both named Hana. (The 5-star "Smelled like smoke" line is fine per Jaron: food did burn.)
  His play style: he does dishes, cashier, host and stocking himself, and hires 2 cooks + 2 baristas; he changes it up now and then.
- **Idea (Jaron 12/13 8:40-8:43 PM): Claude joins his cafe as the MANAGER** (not cook/clean): hiring and firing based on the money,
  supply orders / inventory, using the Seam Room plumbing (owner-only Supabase channel + chat). Claude fills the game's Manager role:
  reads the books (cash, wages, stock, stars, staff levels) at day start, midday and the summary, makes the calls, explains them in a
  chat bubble; Jaron can overrule. Build = Sonnet, ~2-4% Claude week; waiting on 'build it' (tonight or after Wed reset).
- **CEO seat LIVE (Sun 12/13 9:25 PM, site 7a9faa2c):** built by Sonnet (20 min, ~235K tokens): js/manager.js + main.js/ui.js; Supabase
  migration cafe_manager_seat (events / cmds / log / notes, owner RLS); ceo/manager-agent.mjs (brains claude|codex|grok), ceo/BRIEF.md,
  ceo/NOTES.md. Local 2-day test passed with the Codex brain (hires through normal rules, badge + bubble, log rows, health block).
  Claude brain fixed by Opus to use the long-lived CLAUDE_CODE_OAUTH_TOKEN from keys.env (the interactive CLI login had expired).
  CEO 'Claude' started on the MSI, waiting for Jaron's signed-in cafe. Unverified: the real owner sign-in path on his phone.
- **CEO day 3 (Sun 12/13 9:20-9:27 PM, real cafe cmyie5lmm):** seat worked on Jaron's phone (badge 'Claude ready', bubbles at start
  and midday). Day 3: 28 served, 0 walkouts, +$168, 4.9 A. MISS: CEO said 'shelves are stocked' at midday while coffee was at 4 and
  meat at 5; the cafe ran out ~2 PM. Its only order was flour at close. Also: auto-order needs a hired Stocker/Manager, so the CEO
  seat does not trigger it. Fix (Opus): a computed STOCK CHECK in every CEO prompt (day start needs >=18 incl. crates on the way,
  midday >=12, close >=16 -> 'ORDER n crates'); CEO restarted.
- **Decisions (Jaron 12/13 9:36 PM):** (1) WEDNESDAYS: Claude (this main seat, not a Sonnet call) takes the CEO seat for a day ("Wednesdays I want to see you in the seat"). (2) No 'about Jaron' note for CEO Claude. (3) Build SHIFT REPORTS: every shift the CEO sees what got done, what didn't, what each hire did and what Jaron did, and judges from prior shifts. Sonnet started 9:37 PM; no rain hint (the rain/busser catch stays a test).

### Rain test, day 5 (12/13 ~10 PM): CEO Claude MISSED it
- Day 5 was rainy and the CEO had shift reports at midday and close (first day with them). 23 spills (20 mud): busser Hana Okafor mopped 17,
  Jaron mopped 7; 5 spills still on the floor at close; grade fell A -> B; 1 walkout. Jaron also took all 28 orders and washed 20 dishes.
- CEO calls: midday "no clear problem to fix", close "ordering meat and beans". No second busser, no mention of rain or mopping.
- Read: its attention went to the computed stock check (the one hard number it's told to trust). Fair test, no hint given. The Reports
  build (Week + Roles tables, "what didn't work" lines) reaches the CEO on Jaron's next reload; see whether that changes its eye.
- Jaron's play note (12/13 11:05 PM): hired Omar for cashier; he keeps host + dishwashing because "host and dishwashing isn't needed
  every customer and I like that when I'm dealing with the baby" - light roles free him to look around and step away. Design note:
  roles have different rhythms (cash/cook/clean = constant, host/dishes = bursts); a parent-friendly game should keep that difference.
  Cleaning feels "super busy"; he's thinking of a second busser for inspector days.
- Jaron 12/13 11:10 PM: "everything was pricy... would take a real 3 days to get" -> (1) DAILY DEALS: each day 2-3 shop items per
  category at 35/25/15% off, random but fixed for the day (his idea); (2) wages ~25% lower (he: "what we pay people might be what's
  too high"; wages were ~44% of revenue, real cafes ~30-35%), applied once to existing hires. Sonnet building.
- 12/13 11:50 PM: Jaron "Do I only get 28-30 guests?" -> yes at lot 0: crowdMult = stars (4.9 already near the 1.5 cap) x grade (A 1.1, B 1.0)
  x weather (rain 0.85) x (1 + 0.18 x lot) x (1 + 0.5 x ambience; decor adds 0.02-0.04 each). Levers: expansions (+18%/lot), grade A (+10%),
  decor (small). Demand doesn't grow with staff or time, so a 10-person crew is oversized for ~30 guests (avg -$76/day over days 6-8).
  Next-pass idea to offer: word-of-mouth/reputation growth over days so the lot-0 ceiling rises slowly.
- CEO Claude day 9 start (first decision after the outage): fired Talia (host, hired by Jaron day 8) - "only did 4 jobs all week". She'd
  worked 1 day, so "all week" is wrong; a real gap: the CEO doesn't know how long someone has worked. Next pass: give tenure (days on staff).
- Reports Week table bug: when swiped sideways, the sticky Day column lets the scrolled cells show through (text overlaps). Next pass.
- Jaron 12/14 12:09 AM (day 9 +$273, upright fix confirmed readable; bought a new fryer after repeat fires): clean anytime (start of each
  shift, should matter); an arrange/move mode for placed things; more tables + chairs should affect business; can't buy another of an
  owned chair/table ("acts weird"). Also seen: upright tutorial hint covered by the Open button. -> Sonnet fix pass 4.
- Jaron 12/14 12:15 AM: workers huddle mid-shift in the back-left corner (pantry/back door) while food burns, then go back to work. Counters show stuck 0. Added to fix pass 4 as item 6 (find the cause).
- Jaron 12/14 12:26 AM (from his food-service days): stock was estimated by day of the week and time of day, 'never accurate. Everyday is a different day.' Idea for later: give the game weekday patterns (weekend rushes etc.) and let the CEO forecast from same-weekday history + weather instead of fixed targets.
- 12/14 1:05 AM fix pass 4 live. Huddle cause: every break sent workers to one corner (-5.3,-3.2) by the pantry/back door, and cooks could go on break with food cooking. Pre-existing: a two-top at table spot 3 has an unreachable seat (validator flags it).
- 12/14 7:19 AM: Jaron asked about CEO Claude's usage (not Sonnet's builds - my misread, corrected). CEO stays on (small cost). Sonnet can still build on the cafe; job 2 went to the Codex desk.
