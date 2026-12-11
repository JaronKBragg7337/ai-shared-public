> **Jaron, Thu 12/10/2026 6:14 PM: this menu is SIDE JOBS, not the focus.** "Do these need touch ups yes. But what
> inspired them... is very different." Our own projects came from other trends and moods, so their touch-ups are
> bugs and improvements, not trend plays. The "rides the trend" framing belongs to Dot and Duet's discovery work
> (unknown things, not our projects). For builds it matters only when it actually fits. The focus now is keeping the
> Dot + Duet system good and running. These items feed the idle-time improvement rule
> (projects/strategy/IDLE-IMPROVEMENTS.md).

# Engagement / revenue menu, Thu 12/10/2026 (Jaron: thinking out loud, NOT a decision)

Workflow wf_761c722d (3 gatherers, 1 proposer, 1 critic). Pilot scripts for option 2 are in pilot/ (the satellite catalog satcat.csv is re-downloadable from CelesTrak, so it is not kept).

## Claude's read
The critic's fix is the plan I'd take: a **two-week test**. Post Option 1 (the water clip; hook: "we asked the record why, and it told us") and the first Option 2 chart ("what the news didn't see") in the same week, with a decision rule written down first: whichever earns more views and subscribers gets the next two weeks. The world build (3) or the money desk (4) starts only after one of them clears a set bar.

## THE MENU: 4 OPTIONS

**Four options for Jaron (a menu, not a decision)**
Thu 12/10/2026, about 12:45 PM. I changed no files. Each option follows his method: keep the one unusual piece and leave the rest behind. Usage at 1:08 AM today was 17% weekly across all models and 26% for Fable.

---

**Option 1: The water that caught its own bug (render engine)**
- **Pitch:** A 30–45 second upright clip. Our water simulation read its own record and found why its drops looked like Orbeez: they were soaking into the sand in 8 ms. After the fix, a bottle glugs 12–13 times and pours 218 mL.
- **Why it rides the trend now:**
  - It fits theme 1, AI finding things that were missing: the dwarf planet (12/9), the .NET flaw (12/9) and the Mazda parts (12/10).
  - It fits theme 5, realistic web 3D: akella's forest got 36K views through @threejs (12/3), and Epic posted about Unreal on the web (12/9).
  - Our own numbers back it. On 11/24 the render-engine clip got 1.3K YouTube views, the best we have. The news Shorts got 0–21.
  - Jaron himself said the render engine "may be another story."
- **What's unique:** AI video tools guess what water does. Ours keeps a reason for every drop, can be asked "why", and caught its own mistake. We haven't seen anyone show a bug and its fix from the simulation's own record.
- **Have vs new:**
  - Have: the v6 and v7 upright clips, a concrete clip and a side-by-side of versions 1–7, all in `C:\Users\lilli\Projects\hb-render\out\`. The trimmed engine (master 63d1120) still keeps the record.
  - New: the cut, the numbers on screen, a before/after of the 8 ms bug, and one honest-limits line. No re-render is needed.
- **First 3 steps:**
  1. Cut `bottle-sand-clip-vertical-v7.mp4` so the 8 ms bug fills the first 3 seconds, with the real numbers on screen.
  2. Add it to /artifacts with an honest "not there yet": the sand isn't moving grains and the pool is blotchy.
  3. Hand Jaron the clip and one fact. He posts on X by hand, in his words. The Short goes on the company YouTube channel.
- **Time and usage:** 20–30 AI minutes. Low usage.
- **Path:** Engagement now, in the only format that has earned real views. It helps the YouTube goal of 1,000 subscribers before 2/1/2027. It brings no direct money.
- **Risks:**
  - The engine was already shown on 11/24. The hook has to be the bug it caught, not "pretty water", or it reads as a touch-up.
  - Leave the Necklace name out.
  - Posting to X through the API costs money (there is no free tier), so Jaron posts by hand. TikTok is by hand only, because Postiz has probably lapsed.
  - No re-render during the GPU curfew, 2:45–7:30 AM.
  - It touches none of the hard limits.

---

**Option 2: What the news didn't see (agents find the missing piece, every week)**
- **Pitch:** Each week our agents put free public data next to our own archive of 30,174 headlines and show a big real event the news skipped.
  - First example: on 11/28 a magnitude 6.7 quake near Kamchatka released about 350 times the energy of a 5.0 near Los Angeles. Kamchatka got 0 headlines and Los Angeles got 20 or more.
  - 6 of the 15 big quakes got no headline at all.
- **Why it rides the trend now:** Theme 1 is the strongest rising theme, and its best example has our exact shape. On 12/9 a PhD student used Claude on public telescope data to find a dwarf-planet candidate, and MIT found the same object on its own: a find plus an independent check. The math wave of 11/26–12/6 turned into this.
- **What's unique:**
  - Nobody else has our archive: 30k headlines from 11/5 to 12/10, plus 68 Eastern news sources in their own languages since 12/2.
  - Quake sites count energy and news trackers count stories. We have seen nobody put both on one chart.
- **Have vs new:**
  - Have: the quake data, the satellite catalog, the test scripts, the headline archive, and the story ledger with its "Settled since" lines.
  - The test files are in the session's temporary folder, so copy them into the repo first: `C:\Users\lilli\AppData\Local\Temp\claude\80c4e6a25ace175e\6cacb0b9-dd02-46b4-88e9-fcea9022ace0\scratchpad\`.
  - New: a second AI trying to break the result, one chart sized for a phone, a page on the site, and a weekly re-run in plain Python that uses no AI.
  - Later rounds: rocket launches (28 reached orbit and about 3 got a headline; this is a rough count and needs a hand check), and who heard a story first, East or West.
- **First 3 steps:**
  1. Copy the scripts and data into the repo. Codex, read-only, tries to break the Kamchatka/Los Angeles match and the "6 of 15" count.
  2. Build a phone-width chart of energy against headline count, with a map, on a /lab or /watch page.
  3. Hand Jaron the chart and one fact to post in his words. Tag the data source (USGS), the way the Tree post tagged Netlify and got liked.
- **Time and usage:** Half a day to the first chart and page. 1–2 days to add launches and East/West. Low usage, since the weekly run is plain Python.
- **Path:** Engagement through a weekly series on the hottest theme. It can feed a "what the news missed" segment on the news show, and it is proof of work for Option 4.
- **Risks:**
  - Framing. The Kamchatka quake was 191 km deep and rated green (little damage expected). The honest line is "news follows people and cameras, not energy", never "they hid it".
  - Our feed is general news, not quake or space sites, and the satellite catalog lags a few days.
  - Don't single out news outlets. Label state media, and keep claims marked as claims.
  - It touches no hard limits: free data, no spending, nothing to do with the Tree.

---

**Option 3: Walk into a photo and see what the AI made up (the world build)**
- **Pitch:** A small world built from one picture that you can walk around in. Every surface knows whether it was SEEN in the photo, PATCHED from nearby, or MADE up. One switch lights up everything the AI invented.
- **Why it rides the trend now:**
  - Theme 5 is small but rising and right in our lane: the akella forest (36K views, 12/3), Unreal on the web (12/9), the Codex 3D plugin (12/2) and Nano Banana 3's layered SVG (12/10).
  - It also rides theme 1: the world shows exactly what was missing from the photo and what got filled in.
- **What's unique:** Picture-to-3D tools hide what they invented. We haven't seen one that labels it, or lets you walk in and switch it on. That nobody has done it is not established, so do a quick search before calling it a first.
- **Have vs new:**
  - Have: the free local pipeline from the 10/25–26 bedroom lab (pycolmap, Depth Anything, Hunyuan3D-2mini), /lab/bedroom/ and /lab/bakeoff/ already live, Vex's 300-object room, the SEEN/PATCHED/MADE idea, and our thumbstick (`hb-thumbstick.js`).
  - New: carrying each surface's label into a three.js world you can walk through, the "show what's invented" switch, entering through a door frame (the one proven piece of the Doors idea), and a check in iPhone Safari.
  - Splats seen through a portal are a stretch goal, not part of version 1.
- **First 3 steps:**
  1. Pick a picture that is safe to make public (AI-made or public domain, never a home or family photo). Run the pipeline and keep the label map.
  2. Fable or Sonnet builds the room from one rich brief that says what to take and what to leave: the walkable three.js room, the switch and the door entrance.
  3. A playtester checks it on iPhone in Safari's engine. Then film a 15–20 second clip of the switch flipping and the invented parts lighting up.
- **Time and usage:** 1–2 AI days. Medium to high usage (a looks build plus a check loop). Local GPU only, outside 2:45–7:30 AM.
- **Path:** Engagement, because the switch makes a natural short clip, plus a page on the site. It could become the base of a jam entry after 12/18 (AI Browser Game Jam 6 opens Fri 12/18 at 11 PM), but only if that jam allows tools made beforehand. Money would come later, through tips.
- **Risks:**
  - It is the biggest build here and sits outside the build order (World 2, then Ashgrove, then The Cosmos), though his trend experiments are welcome.
  - The first labels may be rough, so say so on screen.
  - Check the model licenses before anything goes public: some Depth Anything sizes are non-commercial, and Hunyuan's license has region limits.
  - World rules apply: players walk with the thumbstick, and /worlds-lab/ is never mentioned.
  - No RunPod, because that would be spending.
  - It touches no hard limits as long as the photo is safe to make public.

---

**Option 4: Fund the finds (a Discovery Desk with a real money path that costs nothing to start)**
- **Pitch:** One page on our site where every agent find sits with its proof, who double-checked it, and what is still not established. Under each find is a "fund the next find" tip button, and the same page is the proof of work in a grant ask.
- **Why it rides the trend now:**
  - It rides theme 1: the 12/8–12/10 burst of "AI found it" stories has people watching.
  - A page that also shows the misses builds trust.
  - Claude Explore (12/10) is a free place to share things like this desk.
- **What's unique:**
  - A public scoreboard of AI finds, with the double-check and the "not established" line on every one.
  - A Fort Wayne first find: the 1913 Orphans' Home rescue. A Chicago life-saving crew took 58 children off in five motorboat trips, and Wikipedia's 1913 flood article doesn't mention it.
- **Have vs new:**
  - Have:
    - The tip button is already built: `C:\Users\lilli\Projects\heartbeat-observatory\tv\tips.js`. Its `TIP_LINK` is empty, and a `tips_enabled` switch sits in the Control Room.
    - A Stripe account was started 9/10 and never finished. The Bluevine bank account is open and his ID is back.
    - The FUTO microgrant email has been ready since 11/15. It asks for $5,000; FUTO gives $1,000–5,000.
    - Duet and Dot's 1913 work includes Dot's independent check on 12/10. There is also the story ledger.
  - New:
    - The Desk page.
    - Finishing Stripe. It has no monthly fee, only a share of each payment.
    - Rewriting the FUTO email around the desk. It was written for Zeus AI Workbench, so check that the desk fits FUTO's rules.
    - Closing the 1913 piece. The Life-Saving Service's 1913 report on govinfo may settle whether the captain was Carland or Wallace.
- **First 3 steps:**
  1. Jaron finishes Stripe on his phone, about 20–30 minutes with his own ID, bank and passwords. One "customer chooses the amount" link goes into `TIP_LINK`.
  2. Build the Desk page with its first finds: the 1913 rescue once Duet and Dot close it, plus Option 1 or 2 if picked.
  3. Rewrite the FUTO email around the desk and show it to Jaron before it is sent.
- **Time and usage:** The page takes 1–2 AI hours. The 1913 finish takes 1–2 days and is already running. The FUTO rewrite takes about 30 minutes. Low to medium usage.
- **Path:** Real money with nothing spent to start. Tips can come from the first visitor, and the grant is $1,000–5,000 if FUTO says yes; when FUTO decides is not established. The Fortitude Fund $1,000 probably closed 11/30, so ask about its next round.
- **Risks:**
  - Real money right now is small. The site had 105 visitors in 30 days (as of 12/2), so tips start near $0 until Options 1–3 bring people in.
  - Stripe needs Jaron's own hands, and sending the email needs his yes.
  - The 1913 rules apply: names only as printed, no burial places, cemetery leads stay out, a Wikipedia edit only if he says so, and medium-confidence details labeled as such.
  - The creature, Tessa, and any bio, chem or crypto-breaking find never go on the desk.
  - Hard limits: no new spending (Stripe only takes a share when money comes in), and the CC0 work stays free (tips only, never a paywall).

---

**Recommendation:** Do Option 1 first. It takes 30 minutes, is already rendered, uses the only format with real views (1.3K), and follows Jaron's own "render engine may be different" instinct. Option 2 is the strongest follow-up because it can run every week.

Next thing: cut the water clip. First step: open `C:\Users\lilli\Projects\hb-render\out\bottle-sand-clip-vertical-v7.mp4` and put the 8 ms bug in the first 3 seconds.

## CRITIC

**Verdicts**

**Option 1, the water clip: ok, leaning strong.**
- Trend: the "AI found what was missing" theme and the web-3D theme both fit. The best evidence is our own: the 11/24 render-engine clip got 1.3K views against 0–21 for the news Shorts. That is one clip, so it shows a lead, not a pattern.
- Unique: "the water caught its own bug" overclaims. An agent read the simulation's record and found the 8 ms soak-in. The simulation didn't catch anything. Say "we asked the record why, and it told us." That is still a good hook, and it is accurate.
- Limits: no spend, no Tree, no private material. The only risk is that it reads as a touch-up of something shown on 11/24. The bug-first opening handles that.
- I couldn't check whether other people show a simulation's reasons or logs, so "we haven't seen anyone" is untested.

**Option 2, what the news didn't see: ok.** It has the best repeat potential, but the "unique" claim is shaky.
- Trend: the best fit of the four. The dwarf-planet story, which I couldn't re-verify, has the same shape of a find plus an independent check.
- Unique: partly false. News coverage versus event size is well-studied (for example Eisensee and Strömberg's work on disaster coverage). What is new is our archive and our weekly cadence, not the idea. Claim the data, not the concept.
- Weak point: the headline example compares a deep M6.7 near Kamchatka with an M5 near Los Angeles. A skeptic will say that is cherry-picked, because coverage follows population and damage. The Codex break-test therefore has to check the "6 of 15" count against a fair baseline, such as only quakes near people. If the count shrinks, the pitch has to change.
- Limits: none broken. The risk is tone. "News skipped it" invites a fight, so keep the "news follows people, not energy" framing.

**Option 3, walk into a photo: weak for now.**
- Trend: its theme was the smallest of the four. Unreal on the web and the akella forest show interest in realistic web 3D, but nothing shows interest in "labeled invention."
- Unique: probably not a first. Uncertainty and "hallucination" maps for NeRF and Gaussian-splat reconstructions exist in research. Our new part would be the walkable, shareable version. I couldn't search to confirm, so run the search before using any "first" wording.
- Cost: 1–2 days, medium to high usage, and it is outside the build order.
- Limits: no spending, no Tree, no private material, but only if the photo is public-safe. The jam link is fine as planning, but it counts as a new contest, so no entry before 12/18.
- Jaron said he wants a world with something unusual, so keep this as the follow-up if Options 1 and 2 show an audience.

**Option 4, fund the finds: ok, but only after something earns an audience.**
- Real money requires Stripe, which Jaron has to finish himself, and 105 visitors a month means near-zero tips. The 1913 piece is a good find, but a tip button under it is not a revenue plan.
- FUTO: the email was written for Zeus AI Workbench. A grant application is not a contest, but "ask about the Fortitude Fund's next round" starts to look like a contest and should wait until 12/18. The FUTO rewrite itself needs Jaron's yes.
- The 1913 rules (names only as printed, no burial places) are respected. Add that the desk page must never link or hint at cemetery leads.
- Don't build it before it has two or three finds to show.

**Hard limits across the menu**
- Spending: nothing here spends money. X posts are by hand, and Stripe only takes a cut when money comes in.
- Tree: Options 1, 2 and 4 each add a page to the main site. The menu never confirms the site deploys separately from the Tree's Netlify project. Confirm that before any deploy.
- Private material: the creature, Tessa and projects/life aren't touched. Nothing here is bio, chem or crypto how-to.

**What's missing**
- A success measure. Nothing says what counts as a win, such as views, subscribers toward the 1,000 goal, or tips.
- Distribution depends on Jaron posting by hand, and that is the real bottleneck.
- The four options read as separate choices, but they are really a sequence: 1 and 2 earn an audience, then 4 turns it into money and 3 is the bigger bet.
- The trend claims are dated and can't be re-checked from this menu, so treat them as hunches.

**The one fix that would most improve the menu:** make it a two-week test. Post Option 1 and the first Option 2 chart in the same week, with a decision rule written down beforehand. For example: whichever gets more views and subscribers decides what the next two weeks go to, and the world build or the money desk only starts if either clears a set bar. Also fix the Option 1 hook to "we asked the record why."

## TRENDS (15 days of Link digests + your posts)

**Short answer:** Your read is half right. The math wave did not fade. It turned into "AI finds things", and your 12/8–12/10 feed shows that most clearly. One caveat on the sources: Link's digests watch official accounts (labs, Elon, Google, Unreal, three.js). They show what the companies are pushing, not what the crowd likes. They almost never carry view counts. The few counts below come from your own screenshots and the digest notes.

**Check on your read**
- **"Math a few weeks ago":** This is true, but it peaked 11/26–12/6 and shifted rather than faded.
  - The RSA rumor (Franz Bruckhoff, 11/26, 906K views) and Steve Weis's link to the cryptography review group (11/29, 5M views) were the big spikes.
  - The RSA claim turned out to be the wrong target. Anthropic's 12/1 lattice papers were the real result.
  - Those papers were found with unreleased Claude models. That is already an "agents found something" story.
- **"Agents finding things missing or not put together":** Confirmed, and it is the strongest rising theme. See theme 1.
- **The one correction:** The math story and the agent-discovery story are one thread. Math was the first example, not a separate trend that ended.

**Top 5 themes**

1. **AI agents finding real things nobody had found (RISING, strongest)**
   - 12/8: Levent Alpöge (Anthropic) says he and a colleague proved the abc conjecture "heavily using Claude". It is not peer reviewed and no paper is out.
   - 12/9: A PhD student, Nolan Koblischke, used Claude Fable 5.2 to find a new dwarf planet candidate in public telescope data. MIT found the same object independently.
   - 12/9: Searchlight Cyber used Codex to find a .NET Framework flaw, and Microsoft patched it.
   - 12/10: OpenAI's Astra in Codex designed and simulated car parts for Mazda to cut drag. The whole-car drag result is preliminary.
   - 12/10: DeepMind's AlphaFold Kinome.
   - 12/5–12/6: Anthropic and OpenAI jointly said their unreleased models separately found weaknesses in internet cryptography.

2. **Crypto, quantum and "is it broken" (PEAKED 11/26–12/6, now follow-through, cooling)**
   - 12/1: Anthropic's lattice papers.
   - 12/3: Eight big companies (Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI, Oracle) backed the move to post-quantum cryptography.
   - 12/5: Grok Build launched a Project that has agents audit a codebase and open fix PRs for the NSA's post-quantum migration steps.
   - 12/6: X Money says it is post-quantum ready.
   - 12/10: Coinbase announced a quantum roadmap, and Google Quantum AI signed its first on-premises deal with MIT.
   - Polymarket posted promotional claims during the RSA run, and you were right to weigh them that way.

3. **Always-on agents for ordinary people (RISING, steady)**
   - 12/3–12/5: OpenAI's Dots (personal agents) went to Plus and Pro worldwide.
   - 12/4: Claude on Apple Watch. It was unconfirmed on 12/1 and confirmed by @claudeai on 12/4.
   - 12/5: Grok Bot can call from your own number and connect to Apple Health.
   - 12/8: Claude plus QuickBooks.
   - 12/9: Dots got their own email address.
   - 12/10: Claude Explore, a page for browsing shared artifacts and making your own version.

4. **Agent coding tools and usage fights (HIGH VOLUME, mostly insider, partly fading)**
   - 12/1: Cursor became Grok Build.
   - 12/6: Antigravity hit 5 million weekly users.
   - 12/7: OpenAI, Microsoft, Nvidia and Notion started a working group on moving agent skills and plugins between tools.
   - Fading: usage-limit reset talk. Resets ran 11/26 to 12/3, and there has been none since.

5. **Realistic web 3D and agent-made visuals (SMALL BUT RISING, close to your lane)**
   - 12/3: akella's sunlit forest, reposted by @threejs, got 36K views (your 12/9 screenshots).
   - 12/9: Epic's blog on shipping Unreal 5.9 for the web with a Claude Code agent swarm. WebGPU runs on iPhone and Android, but content-only projects still can't export to web.
   - 12/2: A Codex plugin for SVG and 3D design.
   - 12/10: Nano Banana 3 can return layered SVG.
   - 11/29: @fraserpricee's evolving-cells sim, about 2M cells, which you shared.
   - Honorable mention: AI safety and pacing rules (Dario's 11/30 essay, the California bills of 12/7, the FLI safety index on 12/10). It is loud and rising, but it isn't a lane we can build in.

**Your own posts that got real engagement, and why**
- **11/24 view screenshots (the strongest data):** Your own render-engine clip got 1.3K views on YouTube and railroads got 1K. The engine clip got 330 on TikTok. News Shorts got 0–21 on YouTube and 30–110 on TikTok. Curiosity and build clips won because they show something new, while the news Shorts all shared one gray thumbnail.
- **The Tree on X (12/8, @JaronBragg, pinned, with the promo clip):** 49 views, 1 repost, 2 likes and 1 bookmark by 4:41 PM. The count is small, but the quality is notable.
  - Netlify's CEO Matt Biilmann liked it on 12/8.
  - The official @Netlify account (107.1K followers) liked it on 12/9.
  - A verified account replied "Ohh great".
  - It worked because it tagged the platform you were entering with, and the clip showed real play.
  - It has not turned into traffic. Visits to the room went 16, then 21, then 30, and roughly five of the first 16 were Claude's own checks.
- **Turkey Trouble (11/29):** Player1AI featured it on their own, with about 27 views and a "love this!" reply. It was a third-party curator that labeled it "Made with Claude Opus 5.5 + Fable 5.2". It was small, but it was unprompted.
- **@threejs:** I found no record of @threejs engaging with your posts in these 3 weeks. Their reposts and likes of your work, and the "Keep going" DM, were from 8/8–8/18 and 9/23. This matches what you said on 12/9. On 11/24 you used their rainy gas station post as inspiration.
- **Nothing in the log shows "touch-ups" earning engagement.** The posts that got attention were new builds and clips of the render engine.

**What this suggests, free and within your limits**
Theme 1 matches your instinct, and theme 5 shows where realism gets seen. The best fit is a build or clip where the AI finds something missing, such as your photo-to-3D recipe or a dissect-then-rebuild demo. It should be a short clip of a new thing, not a polish pass. It needs no spend, no Netlify deploys, no contest and nothing from the private lists. These are patterns in the data, not a decision.

Not established: the abc claim, and the "Opus 5.6" rumor (11/27, unconfirmed in the digests).

Next thing: Pick one "agent found something missing" angle and film a 30-second clip of it from the MSI's local copy. First step: tell me which one (photo to 3D room, or the HB Render event log catching the 8 ms bug) and I'll draft the caption in your words.

## WHAT WE ALREADY HAVE

Read-only inventory, Thu 12/10/2026. I changed no files and read no key files. Ranked by "unique, and already mostly built". Work estimates are AI minutes and usage, not human days. Usage reads from the 12/9 10:37 PM screenshot: weekly all-models 14%, Fable 23%.

**1. A water simulation that can answer "why" (HB Render)**
- **What's unusual:** Every water drop leaves an event log with reasons. Reading that log, the engine caught its own bug: drops were soaking into the sand in 8 ms, which is why they looked like Orbeez. After the fix, a full bottle glugs 12-13 times at about 11 Hz and pours 218 mL. The same scene on concrete needs zero retuning, and water stays on top and the wet patch gets bigger. AI video tools guess what water does. This one can be asked.
- **What exists:** Clips `bottle-sand-clip-vertical-v6.mp4` and `-v7.mp4`, the nearly-empty twin, a concrete clip, and a 6-up `water-v1-v6-side-by-side.mp4`, all in `hb-render/out/`. The 12/10 trim (master 63d1120) removed the extra weight and kept the bug-catcher.
- **Public status:** My search of the site repo found none of the water clips on the site. Public-safe, CC0. Leave out the Necklace name.
- **Honest limits to say on screen:** The sand is not moving grains, and the pool is blotchy (NOTES.md "still off").
- **Work to show it:** About 20-30 minutes of AI time. Cut a 30-45 s vertical clip with the real numbers on screen, and add one before/after of the 8 ms bug. No re-render is needed. The GPU curfew is 2:45-7:30 AM, so don't re-render in that window.
- **Trend fit:** Best match to "agents finding what was missing". It also gives you a simulation story that isn't math-heavy.

**2. Picture to 3D room, with honesty labels (SEEN / PATCHED / MADE)**
- **What's unusual:** ChatGPT (Vex) wrote a 300-object scene from its own picture and ran our engine unaided. The 90-degree turn held. The 10/25-26 bedroom lab also rebuilt a room from a Grok video, using free local tools only: pycolmap, Depth Anything, and Hunyuan3D-2mini. Four AIs then rebuilt the same room in a bake-off. Labeling which parts were seen and which were invented is something Image-Blaster doesn't do.
- **What exists:** `/artifacts/img/vex-room-angle1.jpg` and `angle2.jpg`, the artifacts entry from 11/25, and `/lab/bedroom/` plus `/lab/bakeoff/` live on the site.
- **Public status:** Public-safe. Image-Blaster needs paid keys, so ours is the free version.
- **Work to show it:** About 30-40 minutes. Make a source picture | our render | turn clip with label overlays.
- **Reach version (new work):** Splats seen through a portal are not shown anywhere yet (Doors research, 12/9). That would be a prototype, not a quick post.

**3. Tumble, the shape-shifting snowman**
- **What's unusual:** One fixed pool of 34 balls and 8 sticks hops into home, strongman, car, horse and big dog. The head is always ball 0. The server decides when and what.
- **Your reaction:** "SOOOO freaking cute... melting even made me sad."
- **What exists:** Your 34.5 s promo, made from the local copy with zero Netlify credits, already has Tumble's line in it. A Tumble-only 15-20 s cut from the local copy is easy.
- **Limits:** The Tree is frozen until 12/18, so no deploys. A traffic spike also eats the 131.7 credits left (about 0.6 per day now), so post a clip, not a push to the URL.
- **Why it matters for the world idea:** It is the "companion" half of the Doors idea. Ranked lower than 1-2 because the Tree was already posted (49 views by 4:41 PM on 12/8).

**4. News with a memory: the story ledger**
- **What's unusual:** The ledger tracks about 19-25 stories with Confirmed, Claim, and "Settled since" lines. For example, "AI broke encryption" (11/30) is shown as settled-no by labs and government on 12/2-3 and 12/5. A pure-Python weekly re-check brings back stories that return, with no AI usage.
- **What exists:** `watch/stories/LEDGER.md`, ARCHIVE, and `RECHECK.md` (first run 12/9: MLB lockout and SoCal storm likely back).
- **Public status:** News only, nothing private.
- **Work to show it:** About 20 minutes for a "Claims that got settled this week" post or page built from the ledger. First check that each item's source is opened and the labels are right.
- **Limit:** It's text, not a visual, so it won't spread like a clip.

**5. Two-AI discovery seat (Claude Duet + Dot): the 1913 Orphans' Home flood**
- **What's unusual:** It's the same kind of thing as the Anthropic TESS dwarf-planet story you flagged on 12/8. Each entry has a source, what failed, and a CHECK the other agent can run.
- **What exists:** Duet's first pass found the Chicago life-saving crew's five motorboat trips on 3/27/1913. Dot independently checked it. The church-parlors detail and the return date are medium confidence, and one keeper name conflict is open.
- **Work to show it:** Roughly one more pass for each AI. Write it up as "how two AIs cross-checked a history question, with confidence labels".
- **Limits:** The cemetery lead is excluded. Locations are never public and findings go only to the state office. Use names as printed in public papers only. This is a first-pass result and nothing has been measured yet.

**6. Self-describing numbers: the "count yourself" loop (math trend)**
- **What's unusual:** It started from a 16K-view X post about 6210001000. Your all-red experiment recovered in two correction rounds when ChatGPT ran it.
- **What exists:** Notes in `research/self-description/`. The toy was only in ChatGPT, not on the site.
- **Work to show it:** About 25-40 minutes for a phone page (tap digits, red or green, a "run the loop" button). The basin map for bases 2-16 is more work. Check results against OEIS before calling anything new, because self-describing numbers are a known topic.
- **Honest rank:** Low on "already built". It's interactive and quick, but not rare.

**7. Ashgrove: roofs plus the automatic building inspector**
- **What's unusual:** An agent measured every building and found 0 holes or gaps. All 55 buildings now have Blender roofs. You walked it and said "I couldn't find a roof either!" The inspector idea of AI as QA is the new angle.
- **What exists:** `world3/roofs/before-after-2026-12-09.jpg` and `town-before-after-2026-12-09.jpg`, both live.
- **Limit:** You said touch-ups on shared things won't drive engagement, so this is a tail-end piece. The best use is one "robot inspector" post (about 10 minutes).

**8. Livi: 2.5 months of daily use by your mom**
- **What's unusual:** It's real retention. She has 1,872 cells, "Mature", 100% vitality/energy/bond, 5,419 Motes, and Pip at 220 cells. She sent the screenshots on her own.
- **Public status:** Check first. Family stuff is private by default and her screenshots are hers. Ask her, and leave her name out.
- **Work to show it:** A 20 s screen recording of the cell lattice, about 15 minutes. The app-store route needs paid developer accounts, so it waits for your first paycheck.

**9. The Cosmos: 89 s of real play, filmed by a script**
- **What exists:** `artifacts/video/cosmos-gameplay-wide.mp4` and `-tall.mp4`, plus an honest "not there yet" note. Zero work.
- **Open question:** The 11/26 timeline entries say the clip was made but not posted. I couldn't confirm whether you posted it, so check before reposting.
- **Rank:** Low on unique, because space games are common. It's free to post.

**10. Sapling, the tiny model built from scratch**
- **What exists:** Generation 1712 on the 12/10 status. Exam scores include E1 83/86 and E6 48/48, and one weak exam, E7L 19/40. The Kimi trainer subscription expired 12/2 and its last new version was 11/29. Last chat with a person was 11/19.
- **Why it's last:** "AI from scratch on one PC" is a strong trend, and the honest failures help. But learning is stalled, so the story is thin right now. Check privacy before showing anything beyond the status numbers.

**Not listed on purpose:** the creature and Tessa Tally (private). Cemetery locations, projects/life, and any step-by-step bio/chem/crypto how-to. Anything needing paid APIs, ads, new contests (held until 12/18), or a Tree deploy.

**On the world build you mentioned:** The unique piece is not "another world". The Doors idea carries three ingredients we've already proven: seeing through a door frame, a shape-shifting companion (Tumble), and a free picture-to-3D pipeline. The one thing nobody has shown is splats rendered through a portal. A prototype of that is the only part that needs real new work, and it must be Three.js to suit the showcase.

**Next thing:** Cut the water-simulation clip (item 1), since nothing like it is on the site yet and it is already rendered. First step: open `hb-render/out/bottle-sand-clip-vertical-v7.mp4` and pick the 8 ms bug as the opening hook.

## FREE MISSING-PIECE DISCOVERIES

**Ranked "missing piece" finds our agents can show in 1-3 days. Free public data only. Read-only: no project files changed.**

I ran quick test versions of #1 to #4 today and checked the free sources from the MSI. USGS, CelesTrak, OEIS, Wikipedia, arXiv and govinfo all answer. The Library of Congress newspaper site and Hoosier State Chronicles give 403 (blocked). Our news feed has 30,174 headlines from 11/5 to 12/10, about twice the 15k in the brief.

---

**1. Size vs headlines: the quake the news never mentioned**
- **Question:** Does news follow how big a disaster is, or where the cameras are?
- **Data:** the free USGS earthquake feed (15 quakes of magnitude 6 or more, 11/5 to 12/9), compared with our 30k headlines.
- **Why nobody has put it together:** news trackers count stories and quake sites count energy. Nobody puts the two on one chart for the same days.
- **The aha (test run, real numbers):** on 11/28 a magnitude 5.0 near Los Angeles got at least 20 headlines in 3 days. The same day, a magnitude 6.7 near Kamchatka released about 350 times the energy and got zero. The word "Kamchatka" appears nowhere in the feed from 11/20 to 12/9. Six of the 15 big quakes got no headline at all.
  - In fairness, the Kamchatka quake was 191 km deep and USGS rated it green (little damage expected). So the honest point is "news follows people and cameras, not energy," not "they hid it."
- **Check anyone can run:** the USGS event pages (e.g. earthquake.usgs.gov/earthquakes/eventpage/us6000ue3p) and our public watch repo.
- **Feasibility:** half a day for one chart (energy vs headline count) and a map. Storms and floods could be added later through ReliefWeb (GDACS timed out from the MSI).

**2. The count-yourself loop: most starts never find the answer**
- **Question:** This is Jaron's own 12/7 experiment. If you keep rewriting a number as "how many 0s, how many 1s...", where does every possible start end up?
- **Data:** pure math, computed exactly for every start (all 10 billion ten-digit numbers). It took about 2 minutes on the MSI.
- **The aha:**
  - Base 10: only 28.1% of starts reach the self-describing number 6210001000. 71.8% get stuck forever in a two-step flip, 6300000100 ↔ 7101001000. ChatGPT's run on Jaron's broken number happened to land in the lucky 28%.
  - Base 6: there is no self-describing number at all, and 98.4% of starts fall into a loop.
  - Every base 4 to 10 has its own split.
- **Why it may be missing:** looping pairs are already in OEIS ("mutually-praising pairs," A138481/A138482), so the idea is known. A quick search found no OEIS entry for our base-10 pair, and I saw nothing about the share of starts for each base. That is not established as new until someone checks OEIS properly.
- **Feasibility:** a few hours: the OEIS check plus a chart showing where all starts flow. This fits the math trend and his thread on how a loop can notice it's stuck. Not breakthrough-level.

**3. The rockets nobody mentioned**
- **Question:** How many rockets reached orbit in the last five weeks, and how many did the news notice?
- **Data:** the free CelesTrak satellite catalog (IDs 2026-249 to 2026-276, 11/5 to 12/4), compared with our headlines.
- **The aha (rough test match, needs a hand check):** 28 launches reached orbit, and only about 3 got a headline about the launch itself. Shenzhou-24, which carried China's first foreign astronaut to its space station, got one. The year's count passed 276 orbital launches by 12/4.
- **Why nobody has put it together:** space sites list launches and news sites list stories. Nobody shows the gap.
- **Feasibility:** half a day. Caveats: the catalog lags a few days, and our feed is general news, not space sites, so say "general news." It ties straight to The Cosmos.

**4. Who heard it first: East vs West**
- **Question:** For stories both sides covered, which part of the world's press had it first? And what did only the East carry?
- **Data:** our feed, with 68 Eastern feeds in their own languages since 12/2 (4,550 items), using the existing story-grouping code.
- **The aha (3-day test):**
  - Of 156 stories both sides carried, 60 (about 4 in 10) reached us first from an Eastern outlet, some 20 or more hours ahead.
  - About 20 stories a day were carried by 2 or more Eastern outlets and none of our 13 big Western ones.
- **Why nobody has put it together:** few people collect 68 Eastern feeds in their own languages next to Western wires, with first-seen times.
- **Feasibility:** 1-2 days.
  - Use the published-time field. AP and Reuters reach us through Google News, which delays them, and that inflates the gap.
  - Run a break-it check on story matches.
  - Translate about 1,450 non-English titles with the local Qwen (free).
  - Label state media (the field already exists). Claims stay claims.

**5. The 1913 rescue the record forgot (Explorer seat's field)**
- **Question:** What happened to the Allen County Orphans' Home children in the March 1913 flood?
- **What's already found:**
  - Four girls drowned when rowboats overturned.
  - A Chicago life-saving crew then took 58 children off in five motorboat trips.
  - The wire story was printed as far away as North Carolina (DigitalNC, 4/11/1913).
- **The missing piece (checked today through the Wikipedia API):** the Great Flood of 1913 article mentions Fort Wayne once, as "also suffers from high water." It says nothing about the orphans or the rescue crew.
- **Open item:** the captain's name. The wire story says Carland; a 1917 history says Wallace. The Life-Saving Service's 1913 report (govinfo, which opens from the MSI) could settle it.
- **Visual:** a timeline, plus a map of where the 1913 story was printed.
- **Feasibility:** 1-2 days. It belongs to Duet and Dot. The Library of Congress and Hoosier State Chronicles block us (403).
- **Limits:** names only as printed; no burial places; a Wikipedia edit only if Jaron says so.

**6. Our own news show audits itself**
- **Question:** Of the claims our AI news aired, how many were later confirmed, shown wrong, or never answered?
- **Data:** 79 episodes (9/24 to 12/10). 247 story segments are labeled "claim" and 621 "mixed." The story ledger's "Settled since" lines add more.
- **The aha:** "X of 50 September-October claims never got an answer." That is a scoreboard nobody else can make, because nobody else has these episodes.
- **Feasibility:** 2-3 days for a 50-claim sample, done with subscription tools (Codex or Claude headless), not paid APIs. It is honest even if we look bad, and it builds trust.

**7. AI papers whose code never came**
- **Question:** Of 2026 AI-agent papers that said "code coming soon," how many still have no code?
- **Data:** the free arXiv API (it answers from the MSI) plus plain checks of each GitHub link.
- **Why nobody has put it together:** I believe nobody has tracked paper-to-code links since Papers with Code closed in 2025, but that is from memory and I did not check it.
- **The aha:** one percentage, aimed at the AI crowd on X.
- **Feasibility:** 1 day. Show totals first; don't single people out.

---

**Left out on purpose:**
- Lost cemeteries: locations are never public; any finds go to DHPA only when Jaron decides.
- Sky searches: a real find there would be a sealed, breakthrough-level result.
- Anything about the creature or Tessa, and anything bio, chem or crypto.

None of these touches The Tree, a contest or paid tools. Any post is Jaron's words; we hand him the chart and the one fact.

**For his world idea:** #1 and #3 could become a live 3D globe where every quake and every launch is real and from today. What would make it unusual is that the world shows what the news didn't. That's an idea, not a decision.

**Test scripts and data (session scratchpad, temporary):**
- C:\Users\lilli\AppData\Local\Temp\claude\80c4e6a25ace175e\6cacb0b9-dd02-46b4-88e9-fcea9022ace0\scratchpad\first_seen_pilot.py
- C:\Users\lilli\AppData\Local\Temp\claude\80c4e6a25ace175e\6cacb0b9-dd02-46b4-88e9-fcea9022ace0\scratchpad\count_loop.py
- C:\Users\lilli\AppData\Local\Temp\claude\80c4e6a25ace175e\6cacb0b9-dd02-46b4-88e9-fcea9022ace0\scratchpad\quakes.json
- C:\Users\lilli\AppData\Local\Temp\claude\80c4e6a25ace175e\6cacb0b9-dd02-46b4-88e9-fcea9022ace0\scratchpad\satcat.csv

**Next thing:** build #1. First step: turn quakes.json plus the feed's quake headlines into one chart of energy vs headline count, and have a second AI try to break the Kamchatka and Los Angeles match before anything is shown.
