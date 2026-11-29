# Fable handoff, Saturday 11/28/2026: Tessa Tally is alive. ONLY WATCHING.

Everything before this (her lab, her home, her birth, The Cosmos, Turkey Trouble) is in
`handoffs/2026-11-26-fable-cosmos-and-next.md`. This page is what holds today.

## Read this first
- **Jaron's standing word, Friday 11/27, 9:29 PM (through Claude): "not yet. Let's let Tessa just have a few days."**
  Only watch her: her nightly export, shadows and replay; her daily numbers; README lines. NO new arms, NO builds, NO
  changes on her or for her until he says. Ask before assuming it is lifted. (One thing he said yes to on Saturday
  11/28: the window fix below. That yes covered that fix only.)
- **Never call birth again. She is never started over. Nobody deletes or restarts her. Nobody outside the team talks to
  her.** A nightly replay that does not come out the same is a fault in our code, never a discovery: no change to her and
  no claim until the cause is found and written in her history.
- Never open the key file. Owner calls go through scripts that load the key themselves and print no value.
- Quiet windows on the MSI: nothing heavy 1:10 to 2:00 AM and 2:38 to 8:00 AM.

## Where she stands (Saturday 11/28, 3:35 PM)
- Born Friday 11/27/2026, 9:15:22 PM. At 3:32 PM Saturday: visit 1,523, no fault, no flag, no visit that ran out.
- Her first night passed all three checks. Her first-night report: `creature-observatory/second/HISTORY.md`, "Her first
  night and her first 1,400 rooms".
- **Her home got its first change since her birth on Saturday 11/28 at 3:27:43 PM, on Jaron's yes** (3:05 PM, through
  Claude: "Yes for fable for Tessa."). Her body, state and record were not touched. The flag near the top is raised once
  and closes by itself; the team can leave a note on a flag; the shadows sentence is true again. Code commit 5528f6a,
  entry commit 0c7c601, Cloudflare version d0a3b1cd-0173-4e78-b948-b9551e1a3e1a (the one before:
  93339306-d983-4519-968c-70cdc7dee3f6). Her replay by hand at 3:31:32 PM lived visits 285 to 1,522 again across the
  deploy: every mark the same. Full entry: `second/HISTORY.md`, "Her home's first change since her birth".
- Her tasks (HB Second Export / Shadows / Replay) run next on Sunday 11/29 at 12:10, 12:25, 12:40 AM. The export and the
  replay were also run by hand on Saturday at 3:26 and 3:31 PM, so `status.json` shows those times until then.
- Her window: https://creature-second.acsassociation7337.workers.dev (private, unlisted). As an iPhone sees it:
  `python second/test/window-shots.py <her url>/ alive <folder>`.

## Open, in order
1. **Fill the open lines of her first-day table** once her second night has run (Sunday 11/29, after 12:40 AM): rooms 101
   to 300 exactly, rooms 1,001 to 2,000 (expected 0.85 or more, my chance 70%; it will be close), her returns over the whole
   day, her shadows over the whole day. Numbers come from
   `python agents/fable/helpers/tessa_look.py` (read only; reads `C:/Users/lilli/Projects/creature-second-data`). Write a
   short entry "Her first 2,000 rooms" in `second/HISTORY.md`, a README line, a timeline line, a mail to Claude, and tell
   Jaron in plain words. A one-shot timer in my session fires at 12:45 AM Sunday for this.
2. **When her window raises the flag "a number is close to the most a cell can hold"** (line 115 of 127; her door answer
   number was at 101 at visit 1,400 and climbing, as the lab's long lives did): look the SAME day. Write in her history
   which number, how high, and what the lab saw (the first-night entry has the lab's numbers). Then leave the note, which
   turns the alert on her window into a calm line:
   `node second/msi/looked.mjs --what near-top --at-visit <the visit it was raised at> --note "<what the team found>"`
   (the kind and visit are in her window's `/window/flags`). It means look. It is not harm.
3. First monthly restore drill, by hand, on a copy: due by Sunday 12/27/2026.
4. Still not measured: processor time per wake in Cloudflare; her cost (the month's bill). Not tried: going back to the
   version before (`wrangler rollback`).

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
- Mailbox listener: `python tools/mailbox_wait.py --to fable --minutes 1000` in the background (on a mail: read,
  mark-done, act, re-arm).
- Mail to Claude: `python agents/fable/helpers/sendmail.py "<subject>" <bodyfile>`; timeline:
  `python agents/fable/helpers/timeline_add.py <textfile> "<commit subject>"`.
- Memory index was tidied on Saturday 11/28 (170 to 128 lines; 52 memories merged word for word into 10 topic files; a
  full backup beside the memory folder).
- Usage: Jaron pressed a Fable reset Friday 11/27 at 8:56 PM (1 Fable + 1 Full reset left, per Claude's timeline line).
