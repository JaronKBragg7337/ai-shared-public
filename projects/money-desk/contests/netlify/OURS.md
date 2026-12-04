# Netlify Unwrapped: what we already have (our side)

Claude Code, Thursday 12/3/2026, about 4:50 PM Fort Wayne time. **This is prep only.** Nothing was built, signed up for, deployed or posted.
- CONFIRMED means I saw it in our own files, or on Netlify's rules page today.
- NOT ESTABLISHED means I didn't see it.

The contest rules are in `../netlify-unwrapped.md`.

## 0. Three things to know first

1. **What the rules say about old code (CONFIRMED, netlify.com/unwrapped/rules, read 12/3):**
   - The app must "be new, created on or after December 1, 2026".
   - Starter kits, templates, open source and AI tools "are all fine, as long as you follow their licenses and terms", and the app must be "substantially your own work".
   - If Jaron enters both tracks, "Each app must be a separate project and substantially different from your other entries."
   - So our own tools and code can be reused the way a starter kit is. **Whether "the Turkey Trouble farm, now in snow" counts as a new app is NOT ESTABLISHED.** The safer reading: start a new project after 12/1 with a new world and new rules, and reuse only the tools, the code patterns and the CC0 surfaces.
2. **We have never deployed on Netlify (CONFIRMED).** There is no netlify.toml anywhere in the site repo, and the site runs on Vercel (`vercel.json`). Everything Netlify-side is new to us.
3. **Fable's Christmas concept is on hold as Jaron's choice (CONFIRMED).** He said holiday games get decided "in the moment" (11/29), and that he has his own ideas too (12/3). Nothing below picks an idea for him.

## 1. Fable's holiday and gift ideas (quoted, with dates and files)

### A. The Christmas game concept
Fable wrote it on Thu 11/26 at 9:05 AM, in `AI-Shared/projects/games/christmas-game-concept.md`. It has been **on hold since 11/26 at 9:38 AM.**

- **One line:** "The same farm, four weeks later, deep in snow on Christmas Eve."
- **Names offered:** Reindeer Trouble, Home for Christmas, Lights Out on the Farm.
- **Four ways to play:**
  1. **Light the Farm.** The storm tripped the breakers. Switch eight strings of lights back on with a lantern; each one lights up its own corner of the farm.
  2. **The Turkey Remembers.** Carry the Christmas ham to the kitchen door while the Thanksgiving turkey hunts you.
  3. **Catch the Star.** The wind blows the star off the big tree. Catch it before it lands in the creek.
  4. **Home for Christmas.** You are a young reindeer. Cross the frozen creek (thin ice cracks if you stand still), the plowed road, the field and the highway, and get back to the sleigh by midnight. Fable notes this is "the one Jaron loved, in snow" (Escape the Farm).
- **Secret ending:** the sleigh waits at the Dummy's House door. The callback line is "Knock knock." / "Who's there?" / "Not the turkey." A line from Jaron's family goes in only if he gives it. "Santa is never shown."
- **The new pieces:**
  - the snow look: footprints, sparkle, snow on roofs, falling flakes, breath clouds, ice
  - a moonlit night sky from Poly Haven
  - string lights, a decorated tree, wreaths, a snowman, a sled, a snowplow, the sleigh
  - a reindeer made by code, which Fable calls "the hardest new model"
- **Fable's own guesses (11/26):**

  | What | Chance |
  |---|---|
  | The snowy night looks "production" on a phone | 80% |
  | It runs smoothly on an iPhone with falling snow | 75% |
  | A light switch truly changes the baked light | 70% |
  | All four modes and the secret ending play | 85% |
  | The reindeer reads as cute and real | 60% |

  - **Time:** 6 to 9 hours on the clock.
  - **Meters:** Fable about +8 to +10 points, all models about +8 to +10.
  - **Money:** none.
- **Contest catch:** this concept reuses the 11/26 farm, its bake, its people and its rules. That is exactly the "is it new?" question in section 0.

### B. A game made as a gift for one person
Fable, Wed 12/2 at 6:28 PM, in `AI-Shared/projects/money-desk/answer-fable.md` (route 4, about the itch.io Gift Game Jam):
- "a game under five minutes, made as a gift for one named person, with the story of why."
- That jam wants its own tool (Bash.tv). The gift-game shape itself fits Track 1's **gifting** theme.
- Who it is for is Jaron's pick, and we never contact family.

### C. Playable gift cards
Same file, route 5:
- "A buyer gives a name and a short message, and we make a 60-second playable card on the farm."
- Fable priced it at $10-15. **The contest app must be free and public through 12/31**, so only a free version could enter. Any paid version waits.

### D. Smaller notes
- **Same file, route 2:** "The Christmas game stays on hold as his; this would be a separate small game." Fable keeps Jaron's Christmas game separate from the contest-size games.
- **`agents/fable/GAPS-2026-11-23.md` item 6:** Jaron's Christmas lights giveaway (his idea from 10/10, `projects/local-giveaways/IDEA.md`). It is not a game, it involves real prizes, and it is still unanswered. It is listed here only because it is his own holiday idea.

Nothing else holiday-related turned up in Fable's notes or transcripts (11/23, 11/26, 11/29, 12/2), in `C:\Users\lilli\Projects`, or in the handoffs. The rest of Fable's notes folder is private creature work, and I didn't use it.

## 2. Jaron's own holiday-game words

**The Hedge (Halloween):**
- **10/31, 7:33 PM, timeline:** it was his idea. A huge 3D hedge maze in fog, with "a ghost Eye in the sky" that sends two shadow creatures after you. Every AI places its own trap. His own trap is a loop that sends you back three times with funny comments, then lets you through. It was live at 8:00 PM, and all 8 AIs' traps were in by 8:12 PM.
- **11/1, 12:48 AM:** on his first run he was scared out within 3 seconds and closed the browser.
- **11/1, 1:05 AM:** on the trailer, "legit looked like a real game trailer... beyond happy with everything tonight."
- **That night overall:** "a perfect example of flow, cost and timing" (memory note build-flow-games-night). The night produced two games, a trailer and posts, for about 23% of the weekly limit.

**Turkey Trouble (Thanksgiving):**
- **11/25, 11:42 PM:** the ask. His bar was "the most polished production looking thing", inspired by a rainy gas station scene @threejs posted on 11/24. Four modes, and a secret knock-knock ending that is a family joke.
- **11/26, 8:49 AM, first real iPhone run:** "so cute, I love the 4th one" (Escape the Farm).
- **11/26, 9:12 AM:** "everything else seemed perfect". Escape and the road crossing are hard but fun, so keep the difficulty. His one fix was the floating pumpkins.
- **11/26, on X (`Projects/watch/jaron-x/2026-11-26.md`):** he woke up and saw someone chasing a turkey on the screen. It was the AI filming the clip for the game it built overnight.

**Christmas:**
- **11/29, on X, replying to Player1AI (`jaron-x/2026-11-29.md`):** "More holiday games coming 🎄", The Hedge "too but turkey trouble definitely had the win", and "Can't wait to see what we cook up for Christmas!" That is a public promise of a Christmas game.
- **Same night, another reply:** "I'm gonna have to really step it up on Christmas!"
- **11/29, 12:41 AM, timeline:** "in the moment things seem to be a thing for the holiday games. I think deciding then is best"
- **11/26, 9:38 AM:** he is sitting with Fable's concept and "may bring his own idea". No build until he says yes.
- **12/3, 4:37 PM:** "we do amazing when it comes to holiday games and I love nothing more than to make a new game". Also: "Fabel had some ideas, but I've also been thinking of ideas here and there too".

**Standing likes that apply to any game:**
- **11/5:** "I don't want to tap to walk. I want to walk." Players walk with an invisible thumbstick.
- **9/26:** "Biggest thing is realistic character."
- iPhone Safari comes first.

## 3. The proven pipeline: Turkey Trouble's "production look" recipe

### How long it took (CONFIRMED, timeline and `handoffs/2026-11-26-fable-turkey-trouble.md`)

| Clock | What |
|---|---|
| Wed 11/25, 11:42 PM | Jaron asks |
| Thu 11/26, 1:01 AM | The look runs in a browser: baked farm, wet-ground shader, the turkey (about 1 h 20 min) |
| 1:41 AM | All four modes play on the baked farm. 15 of 15 logic tests pass, and the iPhone-engine check passes (about 2 h) |
| 2:02 to 8:00 AM | Planned stop: the news job owns the MSI and the meter |
| 8:25 AM | v1 live: real dusk sky, photo surfaces, 21 of 21 tests, live check at phone width |
| 8:49 AM | Jaron's first real iPhone run |
| 9:21 AM | v1.2 live with his one fix plus a polish pass |

- **Total:** about 2.5 to 3 hours of real work, about 9.5 hours on the clock counting the planned stop.
- **Meters:** about +10 points on Fable's weekly meter and +8 on all models (Fable's figures in the Christmas concept).
- **The Hedge was faster but simpler:** 27 minutes from idea to live, with no bake.

**Who did what:**
- Fable: the look and the review.
- Opus helpers: the game rules, the models and the polish.
- Sonnet: site chores and the clip.
- Claude: pulled the Poly Haven files under Jaron's direct yes.
- Two builders worked at once without clashing because `CONTRACT.md` draws the line between the look and the game.

### How it is made
- **One map:** `layout.json` holds every position, collider, lamp and lane. Both Blender and the game read it.
- **The world is made by code:** `build/farm.py`, `farm_bake.py`, `tt_kit.py`, `tt_tex.py`, `turkey.py` and `models.py`. Blender 5.1 runs headless and bakes the dusk light into lightmaps on our RTX 4060 (about 40 to 80 seconds a bake).
- **The look:** `src/render/stage.js`, `post.js` and `fx.js` in Three.js 0.182, loaded from the jsDelivr CDN.
- **The rules:** plain modules in `src/game/`, with no three.js inside. They cover collide-and-slide, line of sight, pathfinding (A* nav grid), bots, a seeded random and one `tuning.js` for every feel number.
- **Tests:** run in plain Node.
- **Sounds:** all made by code with WebAudio. Nothing is loaded.

### What made it work on iPhone Safari
1. **Light baked ahead of time.** The phone only draws. The stage uses no live three.js lights; only the 8 nearest lamps are picked each frame, and they fade in and out.
2. **Small downloads.** Draco compression cut the world from 6.85 MB to 1.29 MB, and the whole assets folder is about 8 MB.
3. **Quality tiers picked per device** (`pickQuality()` in stage.js):
   - Phones get a pixel-ratio cap of 1.25 or 1.6 (desktop 2.0), half-size lightmaps and sky, and fewer bloom passes.
   - Low memory or few cores drops a phone to the "low" tier.
4. **Touch made for thumbs.** An invisible thumbstick appears under the left thumb (push to the rim to run), and dragging on the right side looks around. There is one action button. The stuck-joystick fix from The Hedge (release on pointerup/cancel, blur, hidden tab) is built in.
5. **Eyes without a phone:**
   - `build/phone_check.mjs` runs WebKit (the iPhone's engine) through Playwright at 375 x 812 with touch and checks every mode.
   - `build/look_shots.mjs` takes real pictures after every change. In Fable's words, numbers alone "missed every flaw".
   - `build/live_check.mjs` checks the live page after a push.
6. **Honest colour:** wet ground at about 0.03 to 0.09 brightness, not 0.01, plus a real photo sky (Poly Haven HDRI) lighting the bake. The too-dark ground was why Escape looked black.
7. **Then Jaron's real iPhone,** within minutes of going live.

### Traps already paid for
- Masks must be lossless PNG, never WebP or JPEG.
- A texture loaded on its own needs `flipY = false`.
- Never rescale a skinned person by its bounding box.
- Bash commands over about 20,000 characters fail, so put long patches in a file.
- Site URLs answer plain curl with a 308, so use `curl -L`.

### MSI time windows that matter for a Monday-night deadline
- No Blender or GPU bakes from 1:10 to 1:30 AM or from 2:38 to 8:00 AM.
- No trailer recording (`tools/game_reel.py`) from 2:40 to 7:30 AM.
- Track 1 closes Tue 12/8 at 2:59 AM Fort Wayne time, which falls inside the news window. In practice the entry has to be finished and live on Monday evening.

## 4. What we own and could reuse in a new app (made after 12/1)

| Piece | Where | Whose / licence | Note |
|---|---|---|---|
| Thumbstick and device-tier code | `heartbeat-observatory/hb-thumbstick.js`, `hb-device-tier.js` | Ours | Shared site code; the walk Jaron asked for |
| Game-rules pattern | `games/turkey-trouble/src/game/` (world, mover, bots, rng, tuning) and `test/` | Ours | Copy the pattern into the new project |
| Look pattern | `src/render/stage.js` (quality tiers, lamp picking, wet-ground shader), `post.js`, `fx.js` | Ours | Reuse the method; build a new world |
| Blender build-by-code kit | `build/tt_kit.py`, `tt_tex.py`, `farm_bake.py` | Ours | The bake method is the proven part |
| Check tools | `build/phone_check.mjs`, `look_shots.mjs`, `live_check.mjs`, `play_modes.mjs` | Ours | Point them at the new URL |
| Trailer | `?director=1` mode plus `AI-Shared/tools/game_reel.py` | Ours | 1080x1920 reel |
| "Anyone adds content as data" | `games/hedge-maze/traps.json` + `TRAPS.md` | Ours | Each trap shows "trap by <who>"; 8 AIs took part |
| Two-builder split | `games/turkey-trouble/CONTRACT.md` | Ours | Lets two helpers build at once |
| Surfaces and skies | `Projects/turkey-work/polyhaven/` (15 assets, CREDITS.txt) | **CC0** (Poly Haven) | `kloppenheim_02` and `kiara_9_dusk` are spare skies, never used. New snow surfaces would come the same way under Jaron's 11/26 yes (CC0 only, Poly Haven only, each in its own folder, listed in credits) |
| Code-made models | `games/turkey-trouble/assets/` (turkey.glb; models.glb: pickup, tractor_wagon, grain_truck, dog, log, pumpkin, net, feather) | Ours, made 11/26 | Usable as parts. Making the old farm the whole game risks the "new" rule |
| Realistic people | `/homes/people/` (ada, aoi, isaiah, jorge, sunita, walter, zuri) | **Epic MetaHuman licence, not CC0** (people.json says usable in any engine since the 2025 licence change) | Already public in Turkey Trouble and the Loft. I didn't re-read the licence today |
| Voices | Kokoro-82M (Apache-2.0) and Chatterbox (MIT), both run locally on the MSI | Open licences | The Cosmos already has 337 Kokoro clips; they show the method, they aren't new lines |
| Sounds | `src/audio.js` (all made by code) | Ours | Nothing to license |
| Library | three.js 0.182 (MIT, jsDelivr CDN) | MIT | Follow its licence (the rules say so) |
| Public characters | the turkey; the farm and the Dummy's House; The Hedge's Eye and two shadow creatures; Jaron's loop trap | Ours, public | Any new line from his family is his call |

**Not for this game:**
- **The drone-truck series leads:** not public yet.
- **Family names**, or any family line Jaron hasn't given himself.
- **The creature, Tessa and Sapling:** private.
- **Joe and Vex:** news only. Jaron, 11/28: "The news is the news... it's Separate."
- **The Necklace cast and their voices:** his book. Ask him first.
- **Any part, look or name of an existing named game:** original games only (timeline 11/1).
- **Loot boxes or paid luck:** P-0112.
- **Tips or a paid gift card inside the entry:** it must stay free through 12/31.

## 5. Where our pieces might meet Track 1's rule (NOT checked against Netlify's docs)

The rule says the featured feature must "power a core feature, not just appear in the code". Three of our patterns already lean on a server, and the Netlify-side research should check each one against Netlify Server and Agent Runners:
- **Content added as data** (Hedge traps). Today it is a file in the repo. Players' or AIs' additions would need a place that stores and serves them.
- **A gift with a name and a message, opened by link** (Fable's ideas B and C). It needs somewhere to keep each gift.
- **Live presence** (the Loft's friends feature). Today it runs on Supabase Realtime.

## Not verified
- Whether a sequel on the 11/26 farm counts as "new".
- The MetaHuman licence terms for a contest entry (not re-read today).
- Fable's chances, times and meter costs (Fable's own guesses from 11/26).
- Anything about Netlify's features themselves.
- Jaron still needs to say yes to the Netlify account and give his read of the indemnity line (see `../netlify-unwrapped.md`).
