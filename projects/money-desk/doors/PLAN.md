# Outside doors: the plan (itch.io, jams, stores)
Wed 12/2/2026, about 7:40 PM Fort Wayne. Claude Code, doors workflow (plan piece). Research only: nothing made, entered or posted.
Built from the 5 finder files in this folder. Key facts re-read live tonight. [S1] etc. = sources at the bottom.
**Checked 12/2 about 7:25 PM (doors/CHECK.md): 72 claims, 55 confirmed, 7 wrong, 10 not established.** The 7 wrong ones are fixed below, marked "(fixed by check)".
**The pick does not change:** Move 1, the Rocket page, still leads. One part of it changes: itch says to do the tax form before the account takes any payment.
So the page goes live on your yes alone with payments off, and tips switch on after your one tax step (fixed by check).

## 1. Is it a lottery?
A lottery means you pay for a ticket, chance picks, and most people lose money. Three different things got mixed together:
- **A jam is a contest.** Entry is free [S1][S5]. Prize odds are low: Slapjam #2 had 213 entries (fixed by check), and #4 pays only 6 cash prizes [S2][S3].
  But judges pick, not chance, so a better game moves the odds. And every entry gets a sure thing: a public page, players, ratings.
- **A store page is a shelf.** Nobody draws. Sales are small, but they repeat. On itch.io a browser game can only take tips [S4].
  Getting found is the lottery part: 2,559 new games went up in one day, 6 in 10 new games carry the AI tag, and players can hide AI with one click [S5].
- **Our own site is home.** It had 105 visitors in 30 days, only 5 from search [S6]. Doors are how strangers find it.
- **You're right about:** betting on a prize, or on being found just by waiting. **You're wrong about:** the page, players and feedback, which come every time with no money at stake.
- **P-0112 doesn't apply to free contests.** Nobody pays to enter, so the prize isn't anyone's lost money. itch.io bans paid jam entries [S5].
  Skip any contest with a fee, plus the gambling-themed jam [S2].

## 2. Doors, not a new home
- Every outside page carries one plain link to heartbeatobservatory.com, the same way YouTube does. No tags on links (AGENTS.md).
- Each game lives on our site first (games README rule). itch.io needs the files on itch, so the itch page holds a copy and its text points home [S5].
  Chroma takes a web link, so that entry points straight at our own page [S1].
- Sales stay home, through our own Stripe once you finish it. Outside pages bring tips, prizes and visitors [S7].
- Each door is scored by where our visitors "came from": `python tools/site_visits.py 7` [S6].

## 3. The test (next 7 days: Wed 12/2 to Wed 12/9)
**Move 1: one free itch.io page for Rocket.** Live first with payments off; set to "$0 or donate" with $2 suggested once your tax form is done (fixed by check). Mobile Friendly on, AI tag yes, a link home and one devlog post.
- AI time: 1-2 hours [S8]. Rocket worked on your iPhone 11/1 [S8]. How itch's player behaves on today's iPhone is not established [S5], so we check it inside the itch page in WebKit (Safari's engine).
- Could earn: tips only. My honest guess is $0-2 this week (a guess, no data). Any tip waits for $5 and a tax form, then about 3 weeks [S4].
- Name-out: a page on a site with 1.87 million games. Devlogs go out in itch's email digests [S5]. The same account opens the door to
  AI Browser Game Jam 6 (Fri 12/18 11 PM to Sun 1/3; 317 entries last round) and Slapjam #4 (Tue 12/29 10 AM to Thu 12/31 10 AM; $500 cash in all, the $125 theme prize included (fixed by check); "autonomous AIs are fully allowed!") [S2][S3].
- Deadline: page live by Sun 12/6, scored Wed 12/9.
- Needs you: your yes for the page. The account is free [S9], and an AI makes it with the business email. If itch's sign-up shows a "not a robot" check, that one click is yours (not established; added by check).
  Tips need the tax form first: itch says "Before your account can collect any payments you should complete the tax interview" (fixed by check). That is the LLC's EIN, typed on itch's own page, plus a one-time $3 ID-check fee [S4].
- Worked if: a new idea-board row **B2-rocket** (to add when the page goes live; the board in state/money-ledger.md is empty today) (fixed by check) shows 1+ visitor "from itch.io" by 12/9. Today it is 0 [S6].

**Move 2: send one finished game to the Chroma Awards.** Game division, $20,500 total. Old games are OK, and entry is free [S1][S2].
- AI time: 1-2 hours for the write-up, thumbnail and zip [S2].
- Could earn: most likely $0. Five of the six game categories pay $3,500 each; Meshy Game of the Year says "See Details" (chromaawards.com/prizes) (fixed by check). Winners are named about Thu 2/11/2027 [S1].
- Name-out: a public gallery run by ElevenLabs, and our link goes straight home [S2].
- Deadline: closes Fri 1/8, 2:45 AM Fort Wayne time [S1]. Aim to send it by 12/9.
- Needs you: you must be the entrant, "in your individual capacity", not the LLC, age 18+ [S10]. The terms make you "indemnify and hold ... harmless" the hosts.
  You would also give them a lasting license that includes your name and likeness, with New York courts [S10]. Our funding notes skip terms like these (the "no-lawsuit rule").
  Where that rule came from is not established; it is not in AGENTS.md [S2]. Whether it is your rule is your call.
- Worked if: a new row **E15-chroma** shows the entry live in the gallery by 12/9, then visitors "from chromaawards.com".

Not this week: Dot's $5 picture pack. It sells from home first through Stripe (your ID + Bluevine, about 20-30 min), then goes on Payhip after $10 in sales [S7].

## 4. Watch-outs
- **AI rules:** itch.io pages must carry the AI tag or may be delisted, and mass-made near-copies count as spam [S5].
  So "repeat the pattern" means repeating the steps with different real games, never copies. Most big jams ban AI, and since 9/14/2026 any itch jam host can [S2][S5]. (The host option is real; the 9/14 date is not established, its source post is gone. Added by check.)
- **Jams for name-out only:** itch says an entry sent "merely to increase exposure" can cost the account its jam rights [S5]. Enter only jams we really build for.
- **Licenses:** Rift Clash (League of Legends names) and President Sim (real CEOs; Indiana Code 32-36-1) stay home [S8].
  Remove Rocket's six site-only links before uploading: 2 scripts, 3 /brand/ icons and the manifest. three.js and Google Fonts load from outside sites (fixed by check). The creature, Tessa and Sapling are never listed.
- **Crowded:** itch itself says "Recently released is a very bad place to launch your project!" Pages rise from outside visits, devlogs and real jam entries [S5].
- **Slow money:** itch pays about 3 weeks after a sale [S4]. Gumroad holds money until $100 [S7]. Chroma pays "within 60 days of the receipt of the completed Required Forms" (chromaawards.com/terms), so about mid-April 2027 at the latest (fixed by check). December cash from doors is unlikely.
- **Time:** the build order stays World 2 remake, then Ashgrove, then The Cosmos (AGENTS.md). Doors get about 4 AI hours this week, and jam builds are side builds.

## 5. My pick (your call)
Move 1, the Rocket page on itch.io this week. It tests the exact door you reopened, costs 1-2 AI hours and needs only your yes for the page; tips also need your one tax step (fixed by check).
It also opens two AI-friendly jams this month. Chroma can wait for your answer on who enters and the terms: it is open until 1/8.

## Sources (all read 12/2/2026)
- [S1] chromaawards.com/faq, re-read tonight: "There is no entry fee"; older projects "are accepted"; closes "January 7th, 2027 (11:45pm Pacific Time)"; winners "on or around Thursday, February 11th, 2027".
- [S2] doors/jams.md: Chroma prize total, AI Browser Game Jam 6, Slapjam #2 count, the AI bans, the gambling jam skip, the "no-lawsuit rule" from PROSPECTS.md.
- [S3] itch.io/jam/slapjam-ai-4, re-read tonight: open 12/29 15:00 to 12/31 15:00 UTC; "$500 USD cash prize pool" (the $125 theme prize is inside the $500: the 5 places add to $375) (fixed by check); "autonomous AIs are fully allowed!"
- [S4] itch.io/docs/creators/html5, re-read tonight: "only take payments as donations". Payouts ($5 minimum, 7-day hold, 10-14 day review, tax ID): itch.io/docs/creators/payments, via doors/facts-itch.md.
- [S5] doors/facts-itch.md: itch.io/games/last-day + last-7-days counts, quality-guidelines, getting-indexed, the jam rules, itch.io/t/6943956, the iPhone note.
- [S6] doors/BASELINE.md (our Vercel visits, tools/site_visits.py). [S7] doors/facts-stores.md (Stripe, Gumroad, Payhip pages). [S8] doors/ready-to-list.md.
- [S9] itch.io/docs/creators/getting-started, read tonight: "All you need to create a page ... is a free itch.io account." Whether sign-up asks more than an email: not established.
- [S10] chromaawards.com/terms, read tonight: "in your individual capacity"; "may not make Submissions on behalf of any company"; the indemnify line; a perpetual license that includes name and likeness; New York courts.
