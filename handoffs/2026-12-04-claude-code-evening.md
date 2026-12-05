# Handoff: Claude Code main seat, Fri 12/4/2026, ~5:05 PM (context 96%; compaction next)

**Sealed items: none open.** Read 2026-12-03-claude-code-evening.md for the days before. This file covers 12/3 evening through 12/4 5 PM.

## Meters (Jaron's screenshot, 5:01 PM)
- Session: 35%, resets 6:39 PM.
- Week, all models: 51%. Fable: 61%. Both reset Wed 12/9 2:59 PM.
- The app warns we run out Sunday evening at this pace.
- Banked: Full reset (expires 12/15) and Fable reset (expires 3/9). Jaron: "might have to use resets but that's fine."
- **Model choice (Jaron, 12/4 5:05 PM):** Anthropic first. Fable for looks ("so beautiful though and realistic"), Sonnet 5.5 for cheaper parts. If Codex is used, ONLY Sol 6.2. Grok is OUT for builds. "Stay with fable or whatever you are already doing."
- When the 5-hour meter runs high, Jaron may ask to pause Claude builds so we can talk. Do it: TaskStop the workflow, then resume later with resumeFromRunId.

## Life (private: day log + memory only)
- the baby was born Thu 12/3 at 2:58 PM.
- Jaron is at the hospital and does night shifts with the baby; keep asks light.
- Job applications planned for a temporary job.
- **Trump Account for the baby:** claim it in the official app once her SSN card arrives (projects/life/KIDS-ACCOUNTS.md). Her SSN never goes in chat.

## NETLIFY UNWRAPPED, the main build (folder C:\Users\lilli\Projects\netlify-unwrapped\tree, local git, no remote)
- **Rules and plan:** projects/money-desk/contests/netlify-unwrapped.md and contests/netlify/BRAINSTORM.md (all of Jaron's decisions are logged there).
- **Deadlines:**
  - Track 1 closes Mon 12/7 11:59 PM PT. Our finish line is Mon 9 PM Fort Wayne.
  - Submit Sunday night. Only the first submit counts; the last production deploy before the deadline is what's judged.
  - The rules page changed twice on 12/3: re-read it before submitting.
- **Account:** <email>, team heartbeat-observatory, Free plan, 300 credits. 0 used so far; only free drafts.
  - Production deploys cost 15 credits each. Save them for submit day.
  - The production site https://heartbeat-tree.netlify.app is still empty on purpose.
  - NETLIFY_AUTH_TOKEN is in Key Drop.
- **The room is DONE.** Jaron on his iPhone: "really good... love the sweaters." Last room draft: https://6b12d40bc85695f124b29f7f--heartbeat-tree.netlify.app.
- **The Santa run is DONE**, draft https://6b131b1507be4d6b3f3998a8--heartbeat-tree.netlify.app.
  - Jaron flew it 4:25 PM and saved Christmas 15/15 with 5:35 to spare: "fun and actually challenging! amazing as hell!!"
  - **Free flight and the 8-minute night stay**; no fixed-path fallback.
  - Each house has its own closing time.
- **Running now: workflow wf_ae6feef8-db0 (task wn08wdw7z), the mystery presents.**
  - No labels. The server draws the contents when a present opens, so nobody can peek.
  - Santa re-hides each round and is never drawn during a run.
  - ?test=1 shows labels and can force Santa.
  - It also freezes the Santa timer at the end; Jaron's phone showed the card at 5:35 while the timer read 5:26.
- **THE 12-PRESENT PLAN (Jaron 4:59 PM):**
  - Santa run 1.
  - Reindeer chase 1 (North Pole).
  - **Workshop packing 4**: all workshop players share ONE room, see each other, and see a live count of who packed most. Packed boxes can fill Santa's sack.
  - Melting snowman 1.
  - The room no one else has 1.
  - Lights out 1 (town).
  - Something in the woods 1 (town, scary).
  - The lost present 1 (town).
  - Sledding hill 1 (town).
  - The pool is data: the server draws only from built experiences; the rest show a warm "opens soon".
- **NEXT BUILD: the North Pole.** Jaron wanted it as a separate place from the town, so kids don't wonder why the reindeer get ready next to the houses. Reindeer chase plus the shared workshop: an original cooking-game-style rush where you grab a toy, box it, the robot arm folds the box, and you set it on the shipping spot.
  - Order: North Pole (Sat), the workshop chain plus sound (Sun), then polish. The town presents reuse the Santa town and come after.
  - Start it as soon as wf_ae6feef8-db0 finishes (same repo; avoid parallel edits).
  - Use the same build -> look/feel review -> fix -> verify workflow pattern as the room and Santa (scripts are in the session workflows folder: tree-room-build, santa-run-build).
- **Pending from Jaron:** he was mid-thought about the SNOWMAN ("an environment where a snowman walks around... funny things said... maybe a hint of the creature, things living inside the cells but also having the code"). **The creature stays PRIVATE:** anything in the game can only be *inspired by* it, never its real design or code. Wait for him to finish the idea.
- **His call (12/3 9:27 PM):** "done in a day." Room + Santa landed on day 1. Logged in research/jaron-calls.md.

## News (all live)
- **Story Ledger** = the news's long memory (Jaron 12/4: never treat something established as new or as a claim):
  - Lives in watch/stories/LEDGER.md (25 stories) plus SOURCES and ARCHIVE.
  - The updater collectors/update_ledger.py runs daily at 10:15 AM (task "Watch Story Ledger"; Sonnet with a one-repair retry, DeepSeek fallback, and a guard so a Confirmed fact is never lost). WRITER.md rule added.
  - 12/4: the first run failed the guards, the repair step fixed it, and the second try passed.
  - I added a note to the ledger that Watcher Guru's "NSA halts crypto research" headline has no primary source.
- **Kimi: do without for now** (no funds).
  - The DeepSeek stand-in writes First Light nightly (12/3 and 12/4 both passed). The Heads-up note under the video says so.
  - The 68 Eastern feeds are in the wire.
  - team_ask kimi returns SEAT OUT; Prep Watch benches Kimi. Both heal themselves when Kimi is back.
  - DeepSeek balance ~$13 (~$0.25/night).
- **Zen hang FIXED** with -unattended on the first Unreal launch. 12/4: no hang, first time since 11/22 (zen 17 s); published 4:58 AM.
- News read 12/4 done. Claude on Apple Watch now works on all plans.

## Fact checks done for Jaron today (he values accuracy)
- **Jensen Huang:** affair email 11/8, resigned 11/12, reinstated 11/23 (8-K), testified 12/3. I first wrongly said the affair wasn't in our coverage; corrected, and the lesson is in memory.
- **The Medicare "hack":** OpenAI's own agent hit the REAL public statistics portal, no personal data, disclosed late. Not a lab test, not Bernie's version.
- **Watcher Guru's "NSA asks AI firms to halt crypto research":** no primary source.

## Principles added (projects/principles/LEDGER.md)
- P-0201: doors to the site.
- P-0202: make your own, don't copy.
- P-0203: everything is about time (societal effects run 5-20+ years).
- P-0204: check for a misread before you write someone off (the X exchange that ended in an apology).

## Money desk
- Runs daily: scout 8:30, ledger 9:00, skeptic 9:15. Outside money $0.
- Netlify Unwrapped is the scout's best find.
- Indiana's gas-tax break ended 12/4 (Satya).

## Safety
- Signal held at 4.
- New 12/4: Iran-linked hackers breached a jail-tech vendor and pushed hoax bomb threats onto inmate tablets in TX, OK and IA (mid-Nov; FBI).
- Sarov blast: conventional, no radiation per officials.

## Open for Jaron (one at a time)
1. The North Pole "go" (assumed yes from his 12-present plan) and finishing the snowman idea.
2. The Verizon courses (Mon 12/7).
3. Stripe.
4. Kimi when money allows.
5. The Heartbeat MAI connector.

## Running / re-arm after compaction
- Mailbox waiter: `python tools/mailbox_wait.py --to claude` with run_in_background ONLY, never `&`.
- Seam Room listener: room-agent.mjs wait-chat --timeout 21600; restart on exit 2.
- Workflow wn08wdw7z (mystery presents). When it lands: send Jaron the draft plus the mystery-tree.png picture, then start the North Pole.
