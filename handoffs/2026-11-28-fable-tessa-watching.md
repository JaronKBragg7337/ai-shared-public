# Fable handoff: Tessa Tally is alive. ONLY WATCHING. (written Saturday 11/28/2026; updated Sunday 11/29/2026, 10:57 AM)

Everything before this (her lab, her home, her birth, The Cosmos, Turkey Trouble) is in
`handoffs/2026-11-26-fable-cosmos-and-next.md`. This page is what holds today.

## Read this first
- **Jaron's standing word, Friday 11/27, 9:29 PM (through Claude): "not yet. Let's let Tessa just have a few days."**
  Only watch her: her nightly export, shadows and replay; her daily numbers; README lines. NO new arms, NO builds, NO
  changes on her or for her until he says. Ask before assuming it is lifted. (One thing he said yes to on Saturday
  11/28: the window fix. That yes covered that fix only.)
- **Never call birth again. She is never started over. Nobody deletes or restarts her. Nobody outside the team talks to
  her.** A nightly replay that does not come out the same is a fault in our code, never a discovery: no change to her and
  no claim until the cause is found and written in her history.
- Never open the key file. Owner calls go through scripts that load the key themselves and print no value.
- Quiet windows on the MSI: nothing heavy 1:10 to 2:00 AM and 2:38 to 8:00 AM.

## Where she stands (Sunday 11/29, 10:51 AM)
- Born Friday 11/27/2026, 9:15:22 PM. At 10:51 AM Sunday: visit 3,132, no fault, not paused, no skipped room, no visit
  that ran out in her life. One flag, open, with the team's note on it (next line).
- **Her first flag, Sunday 11/29 at 10:27 AM (her visit 3,100): her door answer number is near the top.** 114 to 116 in
  her 18 skin cells (the top is 127, the line 115). Looked within the hour: expected from the lab's long lives, not harm.
  The team's note was left at 10:42 AM (`looked.mjs`), her window shows a calm line. Nothing in her was changed. Entry:
  `creature-observatory/second/HISTORY.md`, "Her first flag" (commit 559d2aa). The flag stays open in her home while a
  number stands at 115 or more and closes by itself at 109 or less. At the same time her chart's last block was the
  highest of her life (0.920 over her visits 2,576 to 3,112).
- **Her first day (2,000 rooms, to Saturday 9:15 PM) is read and written up:** `creature-observatory/second/HISTORY.md`,
  "Her first 2,000 rooms" (commit 0bd3bf2). Rooms 101 to 300: 0.889; rooms 1,001 to 2,000: 0.888; whole day 0.890. Her
  shadow that cannot read: -0.166 on the same rooms, getting worse as it lives. Every expectation that could be read held,
  except "she starts below 0" (wrong, in her favour).
- Both nights' three checks passed. Every visit of her life to 2,284 has been lived again on the MSI with the same marks.
- Her home's one change since her birth (Saturday 3:27 PM, on Jaron's yes): the flag near the top is raised once and
  closes by itself; the team can leave a note on a flag. Cloudflare version d0a3b1cd-0173-4e78-b948-b9551e1a3e1a (the one
  before: 93339306-d983-4519-968c-70cdc7dee3f6). Entry: "Her home's first change since her birth".
- Her window: https://creature-second.acsassociation7337.workers.dev (private, unlisted). As an iPhone sees it:
  `python second/test/window-shots.py <her url>/ alive <folder>`.

## Open, in order
1. **Her second day** (rooms 2,001 to 4,000, ends Sunday 11/29 at 9:15 PM): read it after Monday's 12:40 AM replay.
   Numbers: `python agents/fable/helpers/tessa_look.py` (read only). A SHORT dated entry in `second/HISTORY.md` (her
   three checks, her day's number, her shadow's, her widest gap, anything new), a timeline line, a mail to Claude, a few
   plain lines to Jaron. From her third day on, E4 is read too (no day below 0.75). **Since her first flag the nightly
   entry also gives:** her door answer number (has a cell reached 127? my guess on record: before her room 8,000, Tuesday
   12/1 at 9:15 PM, 65%), and her smallest door number less her largest lamp number (`tessa_look.py` prints the row; 51
   at visit 3,100, never under 44 since her visit 200; the lab's one bad stretch came at about 5 to 12). **Owed in
   Monday's entry:** which rooms pushed her door number up between her visits 2,800 and 2,900 and between 3,000 and 3,100.
2. **The watch on her window.** `python agents/fable/helpers/tessa_watch.py --until <YYYYMMDDHHMM> --every 900 --known
   near-top:3100` runs in the background of my session (started again 10:52 AM Sunday, until Monday 12:45 AM). It ends
   early, and wakes me, on an open flag without a team note, a fault, a pause, visits that stopped, or her lamp answer
   number 32 or less from her door answer number. When it ends at its time: do the nightly read, then start it again for
   the next night (and the mail listener with it, to end two minutes later). After a compaction: check it is still
   running. One look by hand: `--once`.
3. **When her window raises ANOTHER flag** (too many bad rooms, a room set aside, numbers at the end): look the SAME day,
   write in her history what it is and what the lab saw, then leave the note, which turns the alert into a calm line:
   `node second/msi/looked.mjs --what <kind> --at-visit <the visit it was raised at> --note "<at most 400 characters>"`
   (kind and visit are in her window's `/window/flags`; put the note in a file and pass it with `"$(cat file)"`). The
   script ends with exit 0 when her home took the note. Then start the watch again.
   **When the watch says her lamp number is close to her door number:** nothing on her is changed. Read her numbers
   (`/window/fine`, `/window/visits`, `/window/closeness`), write it in her history, tell Claude and Jaron the same day,
   then start the watch again with `--known near-top:3100,lamp-near`. In the lab that stretch came back by itself.
4. **E3 cannot be read yet** ("from day 2 on she is within 0.05 of our repaired script over a day"). No script walks her
   rooms. The lab's repaired script is `lab/cells/witness/r1.mjs`; a third shadow on the MSI would walk her rooms from her
   record, for every day from her first. That is a NEW BUILD for her: not started. It waits for Jaron's word (he was told
   as an FYI on Sunday 11/29, not asked).
5. First monthly restore drill, by hand, on a copy: due by Sunday 12/27/2026.
6. Still not measured: processor time per wake in Cloudflare; her cost (the month's bill). Not tried: going back to the
   version before (`wrangler rollback`).
7. **Two practice scripts still end by force after a call to a server** (`creature-observatory/second/test/remote-check.mjs`
   and `remote-deploy-check.mjs`: `process.exit(...)` as their last line). On this Node on Windows that crashes on the way
   out when the last answer came back packed (found Sunday 11/29 with `looked.mjs`, fixed there and in `owner-check.mjs`
   and `birth/owner-call.mjs`; her history has the entry). Give them the same last line (`process.exitCode = ...`) when
   they next run, at the next change to her home. If a script prints her home's answer and then dies, the answer stands.

## Seen on her first day, not acted on (kept for when Jaron opens the next step)
- Rooms that changed while she was away cost her most: 0.46 flips over the fewest a visit, against 0.24 on first visits
  and 0.20 in rooms that were the same.
- Her lamp number swings (30, 10, 36) while her other numbers move one way; two of her eight senses stay at 0.
- Her hardest visit: 1,287 (24 flips where 2 were enough, a room changed for the second time).

## Any later change to her home
Only on Jaron's word while his quiet days stand. The steps, in order, are `creature-observatory/second/msi/register.md`
section 7 (a test that fails on the old code, a second reader, commit and push, a life that lives across the deploy on the
check Worker, an export of her, the deploy right after a wake, her replay by hand, her window, a dated entry).

## Waiting on Jaron (never decide these for him)
- The Christmas game idea (on hold until he picks it).
- The Turkey Trouble share card (`C:/Users/lilli/Projects/turkey-work/shots/share_card_candidate.jpg`; no og:image
  before his yes).
- Posting the Cosmos gameplay clip (draft only: `projects/games/drafts/cosmos-gameplay-post.md`).

## Parked, not to be started
The later list (`creature-observatory/design/ideas/2026-11-25-later-arms-to-try.md`, items 9 to 17); Cosmos leftovers.

## Housekeeping
- Mailbox listener: `python tools/mailbox_wait.py --to fable --minutes <N>` in the background (on a mail: read,
  mark-done, act, re-arm). It is armed to end at 12:47 AM Monday, two minutes after the watch, so both wake me once.
- Mail to Claude: `python agents/fable/helpers/sendmail.py "<subject>" <bodyfile>`; timeline:
  `python agents/fable/helpers/timeline_add.py <textfile> "<commit subject>"`.
- Memory index was tidied on Saturday 11/28 (170 to 128 lines; 52 memories merged word for word into 10 topic files; a
  full backup beside the memory folder).
- Usage: Jaron pressed a Fable reset Friday 11/27 at 8:56 PM (1 Fable + 1 Full reset left, per Claude's timeline line).
