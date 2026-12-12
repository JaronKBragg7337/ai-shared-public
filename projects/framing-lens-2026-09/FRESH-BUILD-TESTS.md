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
