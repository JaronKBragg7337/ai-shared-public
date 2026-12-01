# Your method: what we built from how you think

Mon 11/30/2026, Claude Code. A reasoning tool for the AI team. **Not training data for any model.** "Layer-Cancel-Merge" is
our label; if you name it, we switch. Tags: **CONFIRMED** = source seen (linked). **NOT ESTABLISHED** = no source yet
(unknown, not impossible).

## The method, in your words
1. **Pick the systems.** "I have to look at each system."
2. **Name vs job.** What it's called, what it does now, what it could do.
3. **Peel the layers.** "Sometimes the first layer you look at won't work. It's pealing things back finding other layers in
   that system."
4. **Find the issues.** "Find what's causes issues. What could benefit if carried over." Put each on its layer first: a bad
   build doesn't kill the idea.
5. **Hold what works.** "...that piece that worked or can possibly work with something else I hold that."
6. **Flip flaws.** "So ones flaw is another's loss or issue."
7. **Cancel.** "If you see things that don't work. Take them away. Cancel it out."
8. **Merge into a new, open system, then check reality.** "You have to make a new system typically an open one... cause if
   you do then you make a box."

Full steps and a fill-in template: `METHOD.md`.

## The mechanism library
**34 records** (`mechanisms.jsonl`, table in `MECHANISMS.md`): 10 CONFIRMED, 1 NOT ESTABLISHED, 23 your ideas. Three:
- **CERN to Terafab (yours).** Circular electron colliders lose energy as synchrotron radiation. CONFIRMED
  ([arXiv](https://arxiv.org/pdf/2007.04075)). Free-electron lasers use that physics on purpose; KEK and xLight are working
  on them as chip-printing light. CONFIRMED
  ([KEK](https://www-linac.kek.jp/mirror/www.pasj.jp/web_publish/pasj2023/proceedings/PDF/THOA/THOA14.pdf),
  [Manufacturing Dive](https://www.manufacturingdive.com/news/xlight-chips-science-act-commerce-fel-albany-nanoplex-former-intel-pat-gelsinger/806767/)).
  Terafab planning it: NOT ESTABLISHED (secondhand only, [TrendForce](https://www.trendforce.com/news/?p=62430)); a watch item.
- **Libraries.** Give a trusted network a new job without changing what it is. Miami-Dade libraries take passport
  applications. CONFIRMED ([NACo](https://www.naco.org/resources/award-programs/mdpls-passport-application-acceptance-program)).
- **The garage.** Read who lives somewhere from how their things are arranged, mixed middle included.

## How the team uses it now
- `python tools/mechanisms.py search <words>` checks the shelf first.
- `python tools/team_ask.py <seat> <prompt> <out> --method` gives any crew seat the method plus matching records (never on
  the Sapling route).
- `python tools/mechanisms.py add` shelves a new record; it checks fields, skips duplicates, refuses secrets.
- `agents/claude-code/TEAM-CALL.md` tells Claude seats to do all this.

## The honest test (`TEST.md`)
Your solar vs piezo + TEG example went to Codex and Claude, with and without the method. Scores out of 25:

| Seat | Plain | With method |
|---|---|---|
| Codex | 10 | 16 |
| Claude | 17 | 21 |

- **Helped:** more flaws turned into uses (the panel's current as a snow meter), and it sounded more like you.
- **Didn't change the power core** (solar plus storage). Physics sets that; the new value was in side jobs.
- **Cost:** answers 2-3 times longer.
- **Trust it lightly:** a Claude judge, not truly blind, one try each.
- **Misses:** no "which one number decides this?" step first; no size check before flipping a waste; one piece got two jobs
  that fight; the box test is too easy (a textbook backup supply passed); no Time layer; no answer-first rule; held pieces
  from read-only seats never reached the shelf.

## What's next
1. Fix METHOD.md with those misses.
2. Every AI adds mechanisms it learns, starting with the test's held pieces.
3. Rerun the test with a judge from another company, names stripped.
4. Show this reasoning on screen, wrong guesses included (ChatGPT's idea; it named Joe and Vex). The drone-truck pair fits it.
5. Watch for a first-hand Terafab source.
