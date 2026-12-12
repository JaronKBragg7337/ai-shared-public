# Idle-time improvements (Jaron, Thu 12/10/2026 6:14 PM)

> "Say you check the mail, I don't reply and it's been a few hours and it's not night time schedules for the mail or a build
> is happening then a random bug fix would be good. I'd attempt it always with sonnet 5.5. If that fails. Then us coming
> together to see if we need to plan it. That's when we might need an opus or fable model to take a look in that case
> usage might get costly so it might matter on if I have any pending brain ideas... having something where things like
> this get touched on and then just updates when it's done."

## When (all must be true)
- Claude's hourly mailbox check comes back, AND
- Jaron hasn't replied for about 3 hours or more, AND
- it's daytime: 9 AM-10 PM Fort Wayne. Never during the news window (2:38-8 AM) or the night mail schedule, AND
- no build or workflow is running.

## What
- One bug fix or improvement on OUR OWN projects. These are touch-ups: bugs and improvements, NOT trend plays.
- Sources, in this order:
  - known bugs logged in state/timeline.md and handoffs (e.g. HB Render's overlay mismatch: web/index.html says 1 in 10
    traced, the recorder traces 1 in 25)
  - state/backlog.json items marked as fixes
  - the side-job menu (projects/strategy/engagement-2026-12-10/MENU.md)
- Pick something small: one bug, one page, one engine detail.
- Leave these alone: "Paused on purpose" items, The Tree (frozen until 12/18), the creature/Tessa (private), and anything
  that needs spending.

## How
1. **Sonnet 5.5 first, always.** One brief, written with the take / leave / analogy block
   (projects/strategy/BRIEF-TEMPLATE.md), then a Sonnet checker that tries to break the fix.
2. **If it passes:** ship it (push, check live at phone width if it's on the site) and post ONE plain update line. No
   question, no approval button.
3. **If Sonnet fails:** stop. Bring it to Jaron as "this one needs planning". Opus or Fable only after he and Claude look
   at it together, since that usage is costly and may compete with his pending ideas.
4. **Log it:** state/timeline.md, plus the item's own home (backlog status, project README).
5. **Live repos (lesson 12/11):** the watch repo IS the running wire. A builder that switches its checkout to a branch makes
   the hourly wire run on that branch. Use a separate git worktree for builds in live repos, or merge back and check out
   the base branch before the next scheduled run.

## Not this
- It never replaces the focus. Right now the focus is keeping the Dot + Duet discovery system running.
- It never runs alongside a build or at night.
