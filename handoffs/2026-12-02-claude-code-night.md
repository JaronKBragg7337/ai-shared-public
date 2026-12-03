# Handoff: Claude Code main seat, Wed 12/2/2026, ~9:15 PM (after the 6:20 PM evening handoff)

**Sealed items: none open.** Read the 6:20 PM file (2026-12-02-claude-code-evening.md) first. This one adds what happened from 6:20 PM to 9:15 PM.

## Kimi LAPSED (7:01 PM): the main open item
- Jaron's phone: "Membership Expired ... Renew within 7 days" (so by about Wed 12/9) "to keep your Kimi Claw and cloud service benefits."
- The MSI's Kimi CLI confirms it: 403, "subscription does not have access to Kimi Code."
- The Apple month (11/2 to 12/2, canceled 11/6) ended. The 11/13 "web re-subscribe" is not on the account the MSI uses.
- **Open for Jaron:**
  1. Look in X Money for a Kimi or Moonshot charge in November. If there is one, it went to another Kimi login: on 11/26 there was a Kimi "Sign in with Google" using the ACS Gmail. Re-login the CLI to that account; don't pay twice.
  2. If there is no charge: Kimi **Plus is $19/mo** (kimi.com/code, read 12/2). "K3 available on Plus plans and above." We used 8.43% of the $39 plan.
- Bluevine has $15.32.
- Logged in projects/life/BILLS.md.
- **What Kimi does and what's affected:**
  - First Light 3 AM news desk: covered by the stand-in below.
  - Sapling's trainer: Kimi only, so training waits.
  - Prep Watch Kimi rounds: they fail and mail Claude only.

## Jaron's rule tonight (7:23 PM, saved to memory jaron-many-perspectives)
"Grok can't just cover Kimi. Kimi has sources grok or any American AI doesn't have." Seats are not swappable. A stand-in comes from the closest vantage point, is labeled, and is never the fix. First Light adds 28-47 links a day that no other desk has.

## The news when Kimi is out (all live, verified)
1. **Stand-in order in Projects/watch/collectors/run_kimi.ps1:** DeepSeek first (collectors/first_light_deepseek.py v2), Grok Build only if DeepSeek fails. It turns itself off once Kimi runs again.
   - v1 (one long call) invented links: 33 of 58 dead, placeholders like abc123.
   - v2 (wf_44a3a8ff-c8f) makes 5 regional calls and applies two rules:
     - **Real-source rule:** keep only links DeepSeek's search tool actually returned.
     - **Current rule:** the date must be in the link, the published tag, or the page.
   - **Verified run:** 70 kept, 0 dead, 0 placeholders, 0 old. 57 of its 59 sites are in no other desk.
   - **Not Kimi:** it gets about 40% of Kimi's stories and none of Kimi's unique sites, and domains 09/10/11 are empty.
   - Each run takes about 5 min and costs about $0.2-0.3. DeepSeek API balance: $13.06.
2. **Warning under the video** (news/show.js, site 7ef787a0):
   - **Level "out"** opens on its own: "Current error: part of the world is missing ... built from sources found by our American AIs."
   - **Level "standin"** is a closed Heads up note.
   - The data file is news-video/sources-<date>.json in Supabase Storage. Task "Watch Sources Notice" writes it at 3:45 AM (watch collectors/sources_notice.py).
   - Tested both levels on localhost at phone width. 12/2 is reset to "none". Live page verified: no note shows tonight.
   - Preview: projects/news-show/previews/kimi-out-warning-phone.jpg (gitignored).
3. **Rolling Wire now has 68 Eastern Hemisphere feeds** (wf_042e32e9-48e, run_wire.py):
   - They sit under `## East - <region>`, cap 25 East items per run, with a --dry-run flag.
   - story_cluster.py went from 94 s to 8 s.
   - First real run, 8:28 PM: 25 East items.
   - The wire day file is about 70% bigger, and MUST AIR went from about 88 to about 108 (the show may run longer). The dial is EAST_RUN_CAP.
   - WRITER.md updated (site 8c6fe4e4).
- **Check tomorrow morning:**
  - collectors/kimi_runs.log: which writer wrote First Light?
  - collectors/sources_notice.log: which level?
  - The show's length and publish time with the bigger wire.

## Money (December focus)
- **Jaron reopened outside doors** (6:52 PM, principle P-0201): itch.io, Gumroad, Ko-fi, jams and contests are doors that point home. "Things on our own website only matters when people are going to it." Revenue is the goal; networking counts.
  - Updated: REVENUE-STREAMS.md, strategy INDEX, money-desk PLAN, memory site-is-home-platforms-are-door.
- **Site baseline** (projects/money-desk/doors/BASELINE.md): 105 visitors in 30 days, 5 from search. Score each door by referrer, never by link tags.
- **Doors check** (projects/money-desk/doors/PLAN.md + CHECK.md, wf_b3cba68a-ac6). Pick:
  - A Rocket page on itch.io this week (tips only, since itch HTML5 games take donations only).
  - Slapjam #4 (12/29-31, AI allowed, $500 pool) and AI Browser Game Jam 6.
  - Chroma ($20.5K) needs Jaron entering as himself. Its terms include indemnity, so read them first.
  - Do not list Rift Clash (uses League of Legends names) or President Sim (real people's names). The HB-X1 sheets are not ready.
- **Money desk machinery LIVE** (wf_76287b7e-912):
  - state/money-ledger.md (outside revenue $0).
  - Tasks: HB Money Scout 8:30 AM, Ledger 9:00, Skeptic 9:15 (all refuse to run 2:30-8:00 AM).
  - Control Room row money_skeptic_on = 1.
- **My two checks:** Shieldz crypto jar = $0 since 9/21 (public Base chain). Fort Wayne replies: none seen.
- **Mailbox money ideas:** Dot, Satya and all 4 twins are in (projects/money-desk/mailbox-replies.md). All twins picked the same 3: the Fort Wayne follow-up, a tip line on our own pages, and $2-5 render packs. Gemini has not replied.
- **Jaron's spark:** "AI plays our games" clips. He noted trailers already exist; added to PLAN as a note only.

## Other
- Jaron's Xbox is broken (day log).
- X Premium notification: no email reached the company inbox today. The company plan renews 12/17. Most likely his personal one, through Apple.
- Satya: safety signal held at 4. The chemical item was the Ghouta war-crimes extradition.

## Open for Jaron (one at a time)
1. Kimi: X Money check, then re-login or Plus $19, by about 12/9.
2. Verizon courses by Mon 12/7 (https://digitalready.verizonwireless.com).
3. Stripe as the LLC (opens tips and packs).
4. Doors: yes to a Rocket itch.io page; who enters Chroma.
5. From before: the Heartbeat MAI connector, X sign-in, series name and episode, Ground yes/hold.

## Running
- Mailbox waiter: re-arm after each wake.
- Seam Room listener: b9v7ee92n.
- Fable's Tessa watch until 12:45 AM Thursday.
