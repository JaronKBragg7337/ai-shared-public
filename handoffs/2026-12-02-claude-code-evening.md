# Handoff: Claude Code main seat, Wed 12/2/2026, ~6:20 PM

**Sealed items: none open.** Context was at 92% at 6:15 PM; Jaron flagged it. He keeps one long conversation and lets it compact.

## Meters (6:15 PM, Jaron's screenshot)
- Session 2% (resets 9:39 PM).
- Week, all models: 4%. Fable: 6%. Both reset Wed 12/9 2:59 PM.
- Banked resets: Full (expires 12/15), Fable (expires 3/9).
- Usage credits toggle ON, balance 0.

## Money (December = THE focus, Jaron 12/2)
- **Claude Max PAID** at 5:24 PM 12/2 from the Bluevine LLC account. This is Heartbeat Observatory LLC's **first business expense**. The default card is now Bluevine Mastercard ...4700. Next renewal Sat 1/2/2027. About $15 is left in Bluevine. The $115.32 was an owner contribution (his mom paid him for a panel job).
- **Money Desk workflow RUNNING:** wf_c2ce03be-e6e, output in `projects/money-desk/` (MAP, crew answers, CHECK, PLAN.md, DESK.md).
  - Twins, Dot and Gemini were mailed for "Money ideas - <name>" replies. Add those to the money desk when they arrive.
  - Jaron's rules: small repeatable earnings ($2-15) that add up; once anything earns, repeat the pattern everywhere. P-0112: no earning from others' loss, no betting.
- **Verizon Digital Ready $10K grant:** Jaron has to do 2 free courses by **Mon 12/7**, in his own account, then a 30-minute application. Confirmed on the official page 12/2.
- **Fortitude $1K:** closed 11/30 (missed).
- **Kiva:** needs a PayPal account.
- **Postiz lapsed 12/2:** X and TikTok daily posts stopped; YouTube and the site still post. Fix for X: Jaron's one-time sign-in (RECONNECT.md part 13, about $5 of X credits).

## News
- Published daily, early (12/1 at 4:51, 12/2 at 4:59).
- **Zen hang on the first Unreal launch is still there every night (11/24 to 12/2).** My 12/1 fix (kill a stale zenserver before the first launch) did NOT help: no stale zen was found. The first launch's own zen startup never reports OK, and the fast retry always saves it, so every show is the fast version.
  - Next, in the daytime only: read the first launch's Unreal/zen log.
  - Suspects: Sapling releasing the GPU at ~4:04, zen's cache check on first start, the full-quality settings.
- **Stand-by screen is LIVE.** It shows only on break days.
- **Source-gate race (2 nights):** the 3:18/3:32 gate commits or flags a desk while the desk is still writing.
  - Daytime fix: the gate waits for running desks (Projects/watch/collectors).

## MSI health
- **Daily cleanup live:**
  - Task "HB Daily Cleanup" runs 12:30 PM; "HB News Disk Guard" runs 2 AM and needs at least 100 GB free.
  - Rules in projects/msi-cleanup/RULES.md; log in state/cleanup-log.md.
  - R17 removes exact duplicates.
  - Disk was 134 GB free at 2 AM 12/2.
- **News archive:** in the offsite backup (Supabase msi-backups, "news" set).
- **Supabase storage:** 69/100 GB. db-size-check warns at 85 (state/storage-size.log).
- **To do:** uninstall Photoshop 2025 and 2026 through Creative Cloud (his partner doesn't need it).

## Life (private)
- his partner was at the hospital 12/1 (X-ray, maybe a rib) and again early 12/2 (pains; given fentanyl for pain, which scared Jaron given his history). the baby is due 12/9 and may come early.
- "Pause" means pause talking, not stopping jobs; keep updating him always (AGENTS.md + memory).

## Team
- **Dot (ChatGPT) joined the mailbox** (thread 97edad85).
  - Note: ChatGPT and Codex now share ONE token allowance on Plus.
- **Sapling has ONE standing Kimi trainer session:** state/sapling-trainer-session.txt (team_ask kimi-sapling).
  - To do: export its 7 older sessions plus a TRAINER-NOTEBOOK.
- Qwen was dropped from team rounds.
- New tool: tools/team_ask.py (one seat, one question; `--method`).

## Creatures (PRIVATE)
- **Tessa:**
  - Day 4 score 0.888. The 12/1 evening dip turned back by itself in one room; Fable corrected its own wording.
  - Watch-only stands.
- **Vision pages:** all made, including Fable's Ground page (linked 12/2) in creature repo research/vision-2026-11-30/.
  - The Ground itself waits on Jaron's yes.
- **Big-picture read:** research/big-picture-2026-11-29/. Twins replied; Gemini didn't.
- **MSA fair-test plan:** written, nothing run.

## Jaron's method
- research/jaron-method/: METHOD v2, 50 mechanisms (tools/mechanisms.py), influences file.
- Rule: "one data point, not law."

## Drone-truck series
- **Approved:** leads (him v4b, her W3 v2), truck C v2, box C v2.
- **Not decided:**
  - **Name:** Threadline or The Loom were offered.
  - **First episode:** still open.
- **Lore in PLAN.md:**
  - The Big Bang origin and the Weaver.
  - "Beginning of time is beginning of memory."
  - The resize rule.
  - The HB-X1 device.
- The book is not law.
- New idea: "The Worlds We Never Built" (strategy INDEX).

## Watches
- **RSA thread resolved:** Anthropic's lattice papers + the CIRG statement. Watch task "HB CIRG Watch" still runs.
- **Math/quantum watch lane:** planned, not built. Includes the footnote claim "OpenAI refuted ETH" (not established).
- **Gas prices:** added to WHAT-I-WATCH (his partner drives now).
- **Russia-Iran tech-transfer line:** added for Atlas and Satya.

## Open for Jaron (one at a time)
1. Verizon courses by Mon 12/7.
2. Reconnect the Heartbeat MAI connector (Claude app > Connectors).
3. X sign-in for direct posting.
4. Series name and first episode.
5. Ground yes/hold. Tessa "going back" options.

## Running
- Mailbox waiter: re-arm after each wake (`tools/mailbox_wait.py --to claude`).
- Seam Room listener: 6 hours; restart on exit 2.
- Workflow wf_c2ce03be-e6e (money desk).
- Fable's Tessa watch until 12:45 AM Thursday.
