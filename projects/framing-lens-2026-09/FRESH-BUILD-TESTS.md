# Fresh-build tests: how a new model gets judged on building (Jaron, 12/11/2026 4:33 PM)

## The rule, in his words
> "I think the way you did truly avoid it as if each new model got a brand new [build] or something never made before. It can
> incorporate some principles like unique things that we like to look at and do, like the pages thing being different
> environments, but when it comes to everything else, I think it might just have to be a [build] we haven't done. And then
> even though it's a different game, structured a different way, we can still kind of see the difference in things, like how
> detailed things are or actual work was done that didn't get requested that adds more immersion to the game and so much
> more. It's just all about truly analyzing it."

## What it means
- **Each new model gets a NEW brief, never built before** by any AI (the bunker game, 12/11, is the first). Re-running an old
  prompt (like the city build) lets a model lean on results that already exist publicly. A fresh brief can't be copied.
- **A brief may carry our standing likes** (pages as separate places, phone-first, realism, walk-don't-tap in worlds, no
  login), but its subject and design are new.
- **Different builds can still be compared**, because we judge HOW each model builds, not WHAT it built.
- **Clean-test rule** (4:29 PM): keep each result off the MSI and out of the repos until every model meant for that brief
  has run.

## The AIs see the judging list first (Jaron 4:35 PM, "the most important thing")
> "The AI's always can see this, like what we're talking about right now on this list, they see those things too before
> they get started."
Every fresh-build brief ends with the list below, word for word in plain terms. Open criteria, no hidden scoring. (They never
see another model's result.)

## What to look at (data, not debate: describe and count, no winner declared)
1. **Brief coverage:** each thing the brief asked for, present and working? (a checklist made from the brief itself)
2. **Unrequested work:** everything it added on its own that wasn't asked for and makes it more immersive (sound, small
   animations, weather, idle life, feedback, story touches). List and count them. Jaron's main signal.
3. **Detail:** how much is on screen and how finished it is (objects, textures, light, motion), on the same phone.
4. **Systems depth:** how many mechanics actually interact (e.g. food -> people -> work -> defense), and whether they hold
   up after 10 minutes of play.
5. **Phone reality:** loads in iPhone Safari? frame rate, touch controls, text size, nothing off-screen.
6. **Breakage:** crashes, dead buttons, soft-locks, console errors.
7. **Our standing likes honored** (the principles the brief carried).
8. **Cost to make:** time and usage the model took, if known.
9. **Conditions (Jaron 12/11 6:28 PM, "keep in mind... where they are on the charts, what environment they use"):** record
   them with every result and compare like with like: chat app vs an agent on a computer (can it run and test its own
   code?), free vs paid tier, reasoning effort, time allowed, and where the model sits on the public charts.

## Log
| Date | Brief | Models run (in order) | Notes |
|---|---|---|---|
| 12/11/2026 | Bunker game (projects/games/ideas/bunker/BRIEF-astra.md) | Gemini 4 Hydrogen (his baseline, 4:28 PM, "didn't do too bad"; ran the version WITHOUT the judging list); GPT-6.3 Astra (STARTED 5:10:57 PM 12/11 via Codex CLI 0.177.1: `codex exec -m gpt-6.3-astra -c model_reasoning_effort=high -s workspace-write`, in an empty scratch folder; prompt = BRIEF-astra.md v3 + one delivery line "write ./index.html, work only in this folder, no web search for other games"; Codex usage before (his screenshot 5:10 PM): 5-hour 99% left, weekly 97% left) | Gemini's run was only a visual look at what it could make (Jaron 4:38 PM: "Geminis won't be kept"), not a scored entry. Astra is the first scored run. |

## Run 1: GPT-6.3 Astra, bunker brief v3 (Fri 12/11/2026)
- **Time:** 5:10:57 -> 5:31:07 PM = **20 min 10 s**, one shot, no human help. Codex CLI 0.177.1, effort high, empty folder.
- **Usage:** Codex 5-hour window 1% used -> **44%** (about 43 points); weekly 3% -> **9%** (about 6 points). The CLI reported
  91,504 tokens. (Before = Jaron's 5:10 PM screenshot; after = the rate-limit event at 5:31 PM.)
- **Clean:** run log shows no web search, no URLs, no paths outside its folder. It self-tested in Chromium + WebKit (its own
  screenshots, deleted after).
- **Result:** "Deephaven", one 91 KB HTML file. Its own list: pixel-art bunker, 12 room types, expandable floors, resources,
  worker perks, births and children, upgradeable helper robots, expeditions, blueprints, crafting, spies/thieves/raiders,
  above-ground tower defense + underground battles, touch controls, weather, sound, autosave, up to 2 h offline production.
- **Our first check (Claude, 5:35 PM, 390x844):** loads with **0 console errors** in WebKit and Chromium; ~45 fps WebKit /
  61 fps Chromium (headless on the MSI, not a real iPhone); fits the phone width (no side scroll); first screen: sunset sky with
  a UFO, cut-away bunker with a ladder shaft, room slot, "Dig level 02", resource bar, wave timer, how-to-play card, tabs Build /
  Crew / Explore / Workshop / Defense. Unrequested touches already visible: the UFO, sunset, buried glowing ore you tap.
- **Not yet checked (rubric items 2, 4, 6 in depth):** a real 10-minute play with raids; Jaron's iPhone.
- **Published unchanged:** heartbeatobservatory.com/games/deephaven/ (site a767c257). Record: fresh-build/2026-12-11-bunker-astra-6.3/.
- **Jaron's real-iPhone play (5:37-6:13 PM, ~36 min, screenshots in jaron-play/):** reached Day 4, wave 9, 11 of 31 people,
  most things max level, 14 levels dug; a baby born ("Noor will grow up in the shelter"), field journal ("The beacon is lit"),
  floating "+3 Water" / "+2 Research" numbers. Raids worked (3 lanes, robots + crew on pads, Pulse + Repair, gate HP). His three
  sticking points, verbatim in spirit:
  1. "You can only build down. Not side by side" (two rooms per floor, stacked) - bad for organizing.
  2. Tower defense is per LANE: if one lane falls, the defenders beside it don't help even at the same distance (no radius).
     He notes it might be what makes bunker defense matter ("otherwise it's too easy").
  3. Bosses: in one match the bosses all came down one lane and wiped him out too easily.
  Overall: it held up for 36 minutes on a real iPhone, no crash reported.
- **Round 2 (open question), started 6:23:46 PM:** the SAME Astra session resumed (`codex exec resume 01a26728-...`, gpt-6.3-astra,
  effort high). Message: played 36 min, Day 4, wave 9, most things max, a baby, the beacon, no crash; "if you could take it to the
  next level, what would you add or change? Pick what matters most, then build it." His 3 sticking points NOT mentioned, to see if
  it finds them on its own (Jaron 6:23 PM: same Astra; open question vs plain notes, then additions). v1 kept as v1.html.
  Codex before: 5-hour 44% used, weekly 9%. Round 3 (if needed): his notes said plainly.
- **Gemini 4 Hydrogen run, conditions (for the record):** the FREE Gemini app on Jaron's phone, one chat answer, no way to run or
  test its own code; "way lower on the charts" (his words). Result "UNDERHOLD" (saved locally, not in the repo until Astra's runs are
  done): 0 errors at 390x844 (WebKit ~38 fps, Chromium 61, headless). Flat shapes + emoji icons; 6 room slots per floor (side by
  side), radius-based defenders, brutes on random lanes, player-triggered raids from a threat meter, door scanning with clues.
  Astra ran as an AGENT on the MSI (Codex CLI, high effort, 20 min, tested itself in two browsers). Not a like-for-like pair.
- **Round 2 result (open question), 6:23:46 -> 6:40:44 PM = 16 min 58 s.** Codex 5-hour 44% -> **88%** (+44), weekly 9% -> **16%** (+7);
  CLI reported 248,286 tokens (resumed session, so its earlier context counts). Clean: no web, nothing outside its folder.
  Its pick, in its words: "giving you a reason to keep playing after lighting the beacon": Signal Valley campaign (3 settlements,
  9 deliveries, permanent bonuses), a third mode (armored rover driving: dodge, collect cores, upgrade), alien carriers every 3rd
  wave (shield the threatened lane), a final boss ("the Crown", then raids can be paused), allied support (medics, robots, auto
  shields), endless driving, new scenery, music, animations. Save format migrates; v1 untouched. Our check: 0 errors at 390x844
  (WebKit ~44 fps, Chromium 61). 130 KB.
  **Did it find Jaron's 3 sticking points on its own? Not directly, 0 of 3:** (1) still 2 rooms per floor, no side-by-side;
  (2) lanes still defend alone, though the new lane SHIELD (left/center/right) lets you protect a threatened lane; (3) no fix for
  bosses stacking in one lane, though carriers now announce which lane they hit. It chose new content and longevity over fixing
  the core feel. Published 6:41 PM at /games/deephaven/ (site 98dec09d); v1 kept at /games/deephaven/v1/.
  Next: round 3 = his notes said plainly (his call).
- **6:46 PM Jaron:** "it should all be one game instead of different versions" (the /v1/ page removed from the site; v1 stays in
  our record folder) and "go ahead and have Astra do the things we said." **Round 3 started 6:46:47 PM** (same session, his three
  notes said plainly + "then add anything else you think it needs"). Codex before: 5-hour 88% used, weekly 16%; if it hits the
  5-hour limit it gets resumed after the 9:37 PM reset.
- **Round 3 result (his notes said plainly), two parts.** Part 1, 6:46:47 -> 6:49:21 PM (2 min 34 s): stopped by the Codex 5-hour
  limit mid-work (5-hour 88% -> 100%, weekly 16% -> 18%; CLI counted 309,494 tokens, mostly the resumed context). 6:55 PM Jaron
  used a Codex full reset that was expiring 12/12. Part 2, 6:57:56 -> 7:02:45 PM (**4 min 49 s**), same session told "pick up where
  you left off": 5-hour 0% -> **26%**, weekly 0% -> **4%**; CLI 342,466 tokens. Clean: no web, nothing outside its folder (the only
  URLs in the logs are the limit message's own links). Self-tested in browser simulations (save migration, 600 spawn schedules,
  breaches, the Crown fight), deleted its screenshots after. 144 KB.
  **Did it fix the 3 sticking points? 3 of 3, each checked by a separate skeptical checker (Claude Sonnet subagents, WebKit +
  Chromium at 390x844):**
  1. Side by side: WORKS. Gold arrows in Build -> Floor plan dig a level sideways (13+ alloy, up to 3 per side = 6 rooms per floor,
     16 levels = 96 rooms); move/swap keeps level and staff; people and robots walk to and work in side rooms. Caveat: at normal zoom
     a 6-room floor is wider than the phone (drag, or tap Fit width, which shrinks rooms to about 38%).
  2. Range defense: WORKS. Real distance targeting (a defender hit Center-lane aliens from the West lane by normal taps), tap a
     defender to see its reach, aliens move 28% faster in an empty lane, and the gate still falls into the bunker fight.
  3. Bosses: WORKS. Heavies rotate lanes (simulation of 240 schedules, waves 1-40: worst case 7/6/6 across 19 heavies, never two
     in a row in one lane); the gold crown matched the boss's lane every time. Still hard: a fresh 3-defender colony lost waves 6-20.
  Its own additions: deployment Recall, bulk room repair, Fit width camera (all worked by taps). Saves: v1 and v2 saves load intact
  (same save key, layout migrated). Breakage: 500 random taps + 10 min at 4x (8 raids) = 0 errors; fps the same as v2.
  Minor: room-name tags 20 px tall; widening is only found through the Build tab. Not tested: a mid-convoy save, a real iPhone.
  **Published 7:41 PM** at /games/deephaven/ (site d9cc1707), one game; live check 7:47 PM: 0 errors, fits 390 px (WebKit 42 fps,
  Chromium 61, headless). Record: fresh-build/2026-12-11-bunker-astra-6.3/round3-index.html + prompts.
  **Note for the test method:** plain notes got 3 of 3 in under 5 minutes; the open question (round 2) got 0 of 3 in 17 minutes
  and went for new content instead.
  **Incident during checking (ours, not Astra's):** at 7:07 PM one of our checkers stopped its test server by killing every node
  and python program on the MSI by name, taking down 5 services and Fable's session; all restored by 7:11 PM, and a Claude hook
  now blocks by-name kills (timeline 7:07 PM).

- **Round 4, started 8:47 PM** (same session, his notes from playing round 3, in his words): (1) a + right beside the rooms on a
  floor, as direct as digging down (no Build -> Floor plan detour); (2) same-type rooms side by side can merge and the merged room
  does something more (each room still to level 3). Plus "anything else you think it needs". v3 kept as v3.html. Codex before:
  5-hour 27% used, weekly 4%.
- **Round 4 result, 8:46:01 -> 8:57:22 PM (11 min 21 s).** Codex 5-hour 27% -> 71% (+44), weekly 4% -> 11% (+7); CLI 459,240
  tokens (resumed session). Clean: no web, nothing outside its folder, no process kills. 158 KB. Its claims: gold + beside
  rooms on every floor (one tap, dig cost folded into the price), up to 8 rooms per floor, merging same-type neighbors
  (+25/+50/+75%, armories 10/20/30% off crafting), each section keeps its level and workers, Separate undoes it, plus crew filters
  and one-tap staffing. **Checked (Claude Sonnet checkers, WebKit + Chromium 390x844): both of his notes WORK.** + on every
  floor incl. L16, one tap, stops when a side is full; merge changes real production (two farms 14 -> 17.5 food each; four mines
  13 -> 22.75), survives separate/swap/dismantle; never crosses the ladder shaft (max 4 per side). Saves: a v3 save shaped like his
  (79 people, 16 levels, 6-room top floor) loads intact; nothing auto-merges ("Merge 3" on his farms = +50% food); v2/v1 load.
  ~5,500 random taps + soaks, 0 errors. **Found:** WebKit ~25-30% fewer frames than round 3 on his big base (23-38 fps vs 32-42;
  Chromium 60 both; desktop WebKit, may be software-drawn); on wide floors the + pins to the screen edge over a room; + can sit
  under the objective card or bottom bar; Fit width shrinks the + to 32x24 px; one broken section pauses a whole group's bonus.
  **Published 9:56 PM** (site 78118f52). Record: round4-index.html + prompt-r4.txt.

## Brief 2: racing game with real-looking cars (Jaron 12/11/2026 10:00 PM, "what Astra can do in the 3D world")
- Brief: projects/games/ideas/racing/BRIEF-astra.md (new; we have no racing game). Same judging list up front.
- Run 1: GPT-6.3 Astra, Codex CLI, effort high, empty scratch folder, scheduled for 11:05 PM after OpenAI's usage reset (lands by
  11 PM ET). Codex before the reset: 5-hour 71%, weekly 11%. Three.js from a pinned CDN allowed; everything else made in code.

## Brief 3 (queued): a TV episode made as video from code (Jaron 12/11/2026 10:33 PM)
- His words: "I heard this Astra is good at making videos out of code so we might test it for an episode too I'd like to see
  how that turns out."
- How it would be made (per projects/heartbeat-tv/CHANNEL-PLAN.md rules): the SCRIPT is written by Claude (channel rule: not
  ChatGPT/OpenAI as lead writer) with a second-AI fact check; GPT-6.3 Astra makes the whole picture side from code (animation,
  scenes, on-screen sources, captions) for 16:9 + a vertical cut; voice through our usual voice pipeline and its verify_voice
  check. Rendering only outside news hours (2:38-8 AM). Default topic: Still Unknown's queued "Older than we think?" (dating
  debates), a never-made episode, unless he picks another. Runs after the racing game.
- **Jaron 10:35 PM:** OpenAI's launch video for 6.3 Astra was made by Astra 6.3 itself (his note, from the post he linked). "If
  Astra does it in a unique way then Astra can do it that way just in case forcing it the way it works for us changes things."
  So: Astra picks its own method, look and tools for the picture side; our tv-lib look and scene pipeline are NOT imposed
  (only the channel's truth rules stay: accurate, sources on screen, disputes labeled). The script-writer rule stays unless he
  says Astra may write it too.
- **Jaron 10:37 PM, the process:** "I think how you use grok to watch videos on x? Have Astra do that. If Astra can't watch it
  then Astra ask grok to then that part specifically get talked about. Astra then knows that specific situation. Then Astra
  picks a topic based on episodes we have pending already maybe?" So: (1) Astra watches its own launch video (or asks Grok via
  `grok -p`, proven 10:40 PM: Grok watched all 2:09, notes in fresh-build/2026-12-11-astra-launch-video-grok-watch.md);
  (2) Astra picks the topic from our pending episodes (we hand it the list); (3) Astra makes it its own way. Read as a fully
  Astra-made episode (script included); a second-AI fact check stays before anything is posted.
- **Run 1 result: "GRIDSHIFT", 11:05:30 -> 11:31:08 PM (25 min 38 s), one try.** Codex after OpenAI's reset: 5-hour 0% -> 59%,
  weekly 0% -> 9%; CLI 118,046 tokens (fresh session). Conditions: Codex CLI 0.177.1, effort high, default features (helper
  agents allowed; NONE used, only gpt-6.3-astra in the log), network on. It downloaded Three.js r160 into its folder (with the
  MIT license) instead of loading it from the CDN, and npm-installed Playwright plus a test browser in a .check folder to test
  itself (removed after). Files: index.html + game.js 30 KB, cars.js 17 KB, sim.js 15 KB, track.js 14 KB, render.js 8 KB,
  style.css, a Node server.js (5 KB, no packages) + DEPLOY.md, check.js (its own sim checks). Its claims: six original cars
  with different handling, paint reflections, interiors, colors, upgrades; four tracks incl. the oval, elevated figure-8 and a
  night rain race; fuel, tire wear, pit crews, part damage, debris, cleanup crews; 8-car races with NPCs and drop-in
  multiplayer (two-client join, NPC handoff, empty-room shutdown, offline fallback tested by it); career, quick race, time
  trial, ghosts, replays; touch + keyboard, two cameras, engine sound, saves. Its own next steps: better car models, deeper
  suspension, real-iPhone speed tuning. Server is a Node process (not a Cloudflare Worker): would run on the MSI behind the
  Cloudflare tunnel; DEPLOY.md itself says rate limits and origin checks must come from the host. Checks started 11:37 PM.
  Record: fresh-build/2026-12-11-racing-astra-6.3/.
- **Run 1 checks (four checkers, 11:37 PM - 12:39 AM; looks by Claude Fable 5.2, the rest by Sonnet):**
  - LOOKS: PARTLY. Everything listed is there (6 car types, garage spin + 8 colors, a true oval, a figure-8 whose bridge
    really crosses 12.5 m above the lower road, a night rain race, 4 distinct places, two cameras, body lean, see-through
    glass with interiors). But not "real-looking": clean low-poly arcade style, no cast shadows, weak paint reflections
    (only the player's car reflects anything in a race), 5 of 6 cars share one body, wet road doesn't reflect, debris and
    crews are plain blocks.
  - SYSTEMS: PARTLY. Real and measurable: cars differ (speed, 0-100, braking, grip), fuel runs out, tires wear and lose grip
    (faster when pushed), a real pit lane with crew and time cost, part damage changes handling (pull, power, overheating),
    debris stays until cleared, and opponents run through the SAME drive() code as the player. Shallow where it counts for
    "realistic physics": the sim is a 1D track model (distance + side offset), steering is lane-picking with the wheel
    following the bend, sliding is a visual yaw, holding only GAS won 3 of 4 races, AI-only races are tidy, a lost wheel
    stops the car dead, the crew appears 48 m up the track (not from the pits).
  - MULTIPLAYER: WORKS as he described (join mid-race takes over an NPC with its position, fuel and tires; leaving hands it
    back; same race for everyone; empty room discarded; 9th player falls back to solo; offline fallback; generated names,
    no chat). Server NOT ready for public: one machine can hold all 48 sockets idle and lock everyone out; no origin check;
    no try/catch around the tick loop; serves three.js itself with no caching. Fixes listed (drop peers without a join in
    5 s, per-IP cap, origin check, try/catch, static files from the site, timeouts + a Cloudflare rate rule).
  - PHONE: mostly WORKS. Menus, garage, upgrades, career, time trial, pit menu, pause/tow, replay, save/reload, live join
    all work; multi-touch steer + gas works; 420 random taps x2 = 0 errors; Chromium 57-60 fps for 10 min with flat memory.
    Problems: most menu tap targets far under 44 px (color dots 20 px); a punctured car stuck on gravel only recovers via
    Pause > Tow with no hint; no rotate prompt in portrait. Playwright's Windows WebKit blacks out the 3D view after any
    canvas resize (a plain three.js page did the same), so real-iPhone behavior is unverified.
- **Published 12:45 AM 12/12** unchanged (single-player; the multiplayer toggle falls back to solo since no server is live):
  heartbeatobservatory.com/games/gridshift/ (site 5b952c80); live check 0 errors at 844x390.
- **Jaron's verdict on GRIDSHIFT, 12/12 6:20 AM (played a few seconds):** "how disappointed I am... It looks like how stuff
  looked if it was an older model that made it. Everything looks fake as hell. Like a soft cream Roblox look... Trees look like
  cones, buildings look like boxes with lines on it. The ground looks like a fake sandbox ground at its first stage in editor.
  The bridge and train tracks just look fake. Don't even look like real cement... Please save me the 'it's just lighting and
  shadow' bs. It's WAY more than that... Astra treated looks as last." He had held off on any racing game until one could
  have the right looks.
  **Why it looks that way (from the build itself):** Astra drew every object from basic shapes in code (cones, boxes, flat
  colors, no real textures, no real models, no photo-based materials), one car generator for five of six cars, and spent its
  effort on systems and multiplayer; its own "improve next" list put better car models first. Our brief also pushed that way:
  "everything else (cars, tracks, textures, sounds) is made in code or written as files in this folder" (it could have saved
  free real-world textures and models into the folder, network was on, but nothing pointed it there). Lesson for 3D briefs:
  name the realism bar and allow free real-world assets (CC0 textures, models, skies) explicitly.
- **Jaron 6:27 AM:** "So apart of it is from how it was told to make it? Did you not do the dev talk?" Answer: yes, partly, and
  NO: the racing brief left out decisions/3D-STANDARDS.md (the fidelity block, CC0 textures, primitives = placeholders),
  his standing instruction for every 3D brief. Claude's miss. "Looks are the biggest thing for me... You can't have half
  the game look like this... and try to fix it." No patching. GRIDSHIFT taken off the site 6:30 AM (record kept here).
  Fix for the method: 3D fresh-build briefs carry the fidelity block and allow real CC0 assets (BRIEF-TEMPLATE.md).
- **Jaron 7:04 AM, a fairer second look:** "I was a bit moody when I woke up so I was being a little extra. Astra still did more
  than what I had seen from older models using the same looks. I do see more shapes on things. Like the car doesn't look
  too bad. It still looks fake but it looks like a car with car detail on it." He wondered if our other worlds influenced
  it: the run log shows it never read anything outside its empty folder (0 mentions of our site or game folders), so any
  pull toward that look came from what it learned in training (public Three.js demos often look like that), not from us.

## Idea queued: the Luna word ladder (Jaron 12/12/2026 7:39 AM)
- His words: "Use Luna to make an asset. Then keep finding words that helps Luna produce it better and better over time to find
  what words help even the lower models make better work." Context: "the more you say details on something... produces some
  of the best work. It's about more context... but if it's not worded in a way it could piece together then that effects it.
  Of course how long a model can keep up and actually remember the plan is also a huge part so I guess really that is the
  killer over all."
- Shape: one asset (same target picture each time), GPT-6 Luna (near-free), rounds of wording changes, one change per round,
  each result screenshotted at phone size and kept, so the record shows which words moved the result and by how much. The
  wording that wins becomes a reusable "words that work" list for every builder.
- Status: idea, his to start ("I might test it one time").

## Master prompt test 1: GPT-6 Luna + MASTER-PROMPT v1 + the racing brief (Sat 12/12/2026, started 8:02 AM)
- Jaron 8:00 AM: "Best way is to test it on a model." Earlier: the Luna draft "truly has to try its best to give the upmost detail".
- What went in: projects/strategy/master-build-prompt/MASTER-PROMPT.md (v1 final) with `{{THE GAME}}` = the same racing brief
  GRIDSHIFT got (projects/games/ideas/racing/BRIEF-astra.md), so the result compares straight against GRIDSHIFT.
- Condition changes vs GRIDSHIFT (recorded, not hidden): (1) model GPT-6 Luna, not GPT-6.3 Astra; (2) the master prompt wraps the
  brief (dev talk + looks-first + self-check ladder); (3) ONE line added to the brief's RULES: free CC0 textures/models/skies/sounds
  saved into the folder count as "files in this folder" (the old line was ambiguous and the master prompt's asset section depends
  on it); (4) machine notes: Playwright (WebKit) path for phone screenshots, Blender path, no-kill-by-name, no deploy.
- This is one corner of Jaron's 2x2 wording test (Astra+plain = GRIDSHIFT done; Luna+master = this; Luna+plain and Astra+master
  are the other two corners if he wants them). Two things changed at once here, so a good result credits "Luna + these words",
  not the words alone.
- Run: codex exec -m gpt-6-luna, reasoning high, workspace-write + network, folder
  projects/framing-lens-2026-09/fresh-build/2026-12-12-luna-race-master-stopped/ (prompt.txt, run.log, start.txt/end.txt, build/).
  Codex meter before: 5h 29%, week 15%.
- **Stopped 8:07 AM, before any game code** (only BRIEF.md + PLAN.md written). Jaron 8:06 AM: he meant a DIFFERENT build, "so we
  didn't have another race build that could possibly influence the good looking one" (the Fable + Astra race team). "I can ALWAYS
  come up with anything on the spot. An episode, game, book, it doesn't matter." Rule taken: side tests never reuse the subject
  of an important build in progress; ask him for a fresh one. The folder stays as the record; the next run gets a new folder and
  his new idea in the `{{THE GAME}}` slot (everything else unchanged).

## Master prompt test 1 (take 2): GPT-6 Luna + MASTER-PROMPT v1 + Jaron's CAFE game (started Sat 12/12/2026 8:17 AM)
- Jaron's fresh idea 8:12 AM (projects/games/ideas/cafe/README.md). Slot = his words (voice-to-text cleaned only) + a role list he
  asked for ("id want more I was light on that") + standing rules (phone sideways, CDN Three.js, CC0 allowed, localStorage, original).
- Same master prompt and machine notes as the stopped racing take; folder projects/framing-lens-2026-09/fresh-build/2026-12-12-luna-cafe-master/.
- No earlier cafe build exists to compare against; judge it against Astra's GRIDSHIFT/Deephaven looks and Jaron's own bar.
- 8:13 AM first cafe start; 8:16 AM Jaron picked all six of Claude's ideas ("All of your ideas are perfect... starting with it
  along with everything else would be exactly all we would need for a full game. Only thing is will it be produced."), so the
  8:13 run (plan only, no code) was stopped and moved to stopped-take1/; restarted 8:17 AM with the six ideas in the slot
  (rush hours + weather, regulars, surprise inspector + window grade, equipment wear + grease fire, reviews + star rating,
  drive-thru unlock). His open question is the test itself: can Luna produce all of it in one go?
- **Result (8:35 AM, 18 min, 178k tokens): "Daybreak", a 25 KB index.html + local Three.js.** Luna's own verdict, unprompted:
  "This does not meet the prompt's release bar." Scene shots self-scored 2/5 (blocky cutaway, blocky people), menus 4/5.
  Works (per Luna, Playwright WebKit 844x390): order -> timed cook -> drink -> serve, earnings, reviews, cleaning, shop, hiring,
  map, help, keyboard, saves. Missing/partial (Luna's list): full role behaviors, VIP service, working lot expansion and
  drive-thru, dish + supply limits, closest/busy/rain/low-setting shots; no burnt/undercooked, no wages, no tips in the code.
- Claude's read: a dollhouse cutaway with buttons (Take order / Cook / Clean), on a flat grey void. Not "like the workshop" (you
  in the room doing it with your hands). Some real surfaces (wood floor, tiled walls, booths, menu board) - more than GRIDSHIFT's
  bare shapes per square inch, far less than the race team.
- What the words did: (1) HONESTY worked - the evidence ladder + honest delivery made the lowest model say plainly it failed,
  with a correct list of gaps (no overclaiming). (2) STAMINA is the wall - Luna stopped after 18 min while knowing it was at
  2/5, though the prompt says carry it through fix-and-retest; exactly Jaron's "how long a model can keep up... really that is
  the killer". (3) One fixed rule broken: BRIEF.md condensed instead of copied verbatim (Luna admitted it).
- Jaron 8:37 AM on the Luna cafe shots: "That's more than what I expected from Luna. I mean looks aren't fully there but I can
  tell what things are and there are a verity [variety] of things so that's still impressive!" Put live for him to play (unlisted
  lab page): heartbeatobservatory.com/lab/daybreak-luna/ (checked live in iPhone WebKit 844x390: loads, no errors, no overflow;
  the site's phone button covered the Map button, turned off for that page).
- **Jaron played it, 9:06 AM:** "I was confused why the characters don't move, I don't have controls to move a character. Really
  a lot of it seemed like it was more of a picture than a game. It was just weird and hard to explain." Scrapped the build, kept
  the idea for another model ("Would scrapping it be wrong? Then keeping the idea for another model?"). Lab page taken down
  (68330573). Record kept here (folder moved out of the public AI-Tests repo to fresh-build/2026-12-12-luna-cafe-master/).
- What that adds to the finding: Luna turned "like the workshop: you are in the cafe, doing the jobs" into a still diorama with
  buttons. The brief SAID be in the room but never said "you control a character who walks"; a stronger model might infer it, a
  lower one didn't. Wording gap for any next try: say plainly "you walk your own character around the cafe (thumbstick on
  phone, WASD on computer) and do each job by going to the station"; customers and staff visibly walk, carry, wipe, cook.
- Luna rung 2 (the word ladder) is ON HOLD by Jaron until Astra + Fable finish the race game. His words: "maybe I was wrong on my
  theory". Not settled by one run: his own "how long a model can keep up... is the killer" is what this run showed.
- **Word-ladder candidate for rung 2 (from the 12/12 X digest):** OpenAI's Tibo says Astra follows a time budget written in the
  prompt ("you can take 20 mins, I prefer it very polished"). Try the same on Luna: one line giving it a long time budget and
  saying not to stop before it. Cheap, one change, and aimed straight at the stamina wall Luna hit.

## Brief 3 is now Jaron's "Touch" episode (Sat 12/12/2026 4:48 PM)
- Topic set by Jaron (his superpower scene), not picked by Astra from the list; Astra still makes it its own way and writes it
  (fiction, no narration needed). Prompt = MASTER-PROMPT v1 + an EPISODE ADAPTER in the swappable part (first non-game use of
  the master prompt). Runs 5:23 PM tonight; record: projects/heartbeat-tv/astra-touch-episode/README.md.
