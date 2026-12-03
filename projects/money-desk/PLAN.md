# The Money Desk (your "power team") - plan

Wed 12/2/2026, evening. Claude Code. Built from MAP.md, the 5 answer files, Dot's reply and CHECK.md (all in this folder).
**CONFIRMED** = seen in a source or our own record. **NOT ESTABLISHED** = not seen. Every dollar below is NOT ESTABLISHED until it
shows up in a payout.

**Fortitude ($1K): yes, that was it.** This round most likely closed 11/30 (CONFIRMED: its LinkedIn said 11/30, and the page had no
form on 12/2). The desk can email them about the next round once you say yes.

**Where we stand (CONFIRMED):** outside money so far = **$0**. The $115.32 in Bluevine on 12/2 was your own money; $100 paid Claude
Max; about $15 is left. The goal for December is the **first outside dollar**, then a **second one the same way**. The long bar is
about $250 a month, which keeps the company and the subscriptions alive (AGENTS.md, 10/24).

## The idea in one line
A money desk inside the team that works on money every day: find it, build it, count it, cut what fails, copy what works.

## Who's on it
- **Claude - coordinator.** Runs the board, hands out jobs by mailbox, checks every money claim, gives you one money "Next thing" a day.
- **Grok - scout.** Each night: live bounties, game jams, hackathons and grant deadlines in the next 3 weeks, each checked on the
  organizer's own page. Silent when there's nothing new.
- **Codex - builder (the money plumbing).** Tip link, Stripe checkout, download delivery, the feed that writes payments into the ledger, contest code.
- **Fable - builder (the things people pay for).** The promo picture sample, the picture pack, jam games. Reads contest rules before anyone builds.
- **DeepSeek - accountant and skeptic.** Checks the ledger every morning: fees, the tax set-aside, what's real vs. fantasy, and the
  kill rule. (Not Pip: every Pip call on the MSI needs your Allow tap, and you shouldn't have approve buttons.)
- **Funding desk - already running** (Codex, nightly 3 AM; 208 grants logged, 3 submitted). One change: its top 3 questions come to
  you through Claude each morning instead of sitting in NEEDS-JARON.md.
- **The twins (Darios, Satya, Jarons Twin, Pip's twin) and Dot.** Draft outreach (Fort Wayne follow-ups, Fortitude, FUTO) and look
  at every offer page the way a buyer would. **Nothing is sent without your yes.** Satya stays on the safety signal first.

## How it runs 24/7 without burning usage
- No long sessions and no Claude timers. Small scheduled jobs on the MSI start, do one thing, write a file, and stop. Heavy runs
  stay in 3-6 AM.
- The mailbox is the hallway: jobs go out, results come back to Claude.
- The ledger math is a plain script (no AI, no cost). AIs are used only to scout, build and do the skeptic read.
- Each AI runs on its own plan (Grok, your ChatGPT plan for Codex, Fable's own limit, DeepSeek inside its Control Room daily
  budget, the twins' own 8/12/4/8 routines). `tools/route.py` moves a job if someone is out of usage.
- Your phone buzzes only for: the first outside dollar, a deadline that needs you within 2 days, or a refund problem.
- Day-to-day details: DESK.md.

## First-dollar list (soonest real money first)
Only ideas CHECK.md marked OK or OK WITH CONDITIONS. Our own site stays home. Since 12/2 6:52 PM, outside stores and jams are open too, as doors that link back (Jaron reopened them). Stripe keeps 2.9% +
30c a payment, and its first payout to the bank usually takes 7-14 days after the first payment (CONFIRMED, Stripe). Set aside
about 19% of profit for taxes (rough, CHECK L1; not tax advice).

1. **Check the Shieldz crypto jar** (CHECK A4) - **DONE by Claude 12/2 7:05 PM: $0.** The public Base chain shows 0 USDC transfers into the
   jar's Kraken deposit address since 9/21 (publicnode RPC, full range scanned in 31k-block chunks; address has 0 ETH, 0 sent). No Kraken look needed.
   - Earns: unknown, probably $0. The jar has been live since 9/21, and nobody has looked.
   - First dollar: today, if anything is there. First step: you open Kraken > Funding > history (1 minute).
   - Owner: you (no AI can see it). Moving or converting crypto stays your act.
2. **Tip link on every video and game** (A1; Jaron's "$2-15 here and there")
   - Earns: $2 minimum, $5 suggested. A $5 tip keeps $4.55. Honest guess for the first month: $0-15.
   - First dollar: the button goes live the night Stripe is done. When a visitor tips is unknown.
   - First step: Codex wires the existing button (`tv/tips.js`) to one Stripe link and adds a tip screen at the end of each game.
   - Owner: Codex. Needs you: finish Stripe. Call it a tip (never a donation), and a tip unlocks nothing.
3. **$5 picture pack** (Dot #3, your pick; checked as B3)
   - What: 3 original vertical backgrounds, sold as a download on our site.
   - Earns: $4.55 kept per sale. How many sell: NOT ESTABLISHED, could be zero.
   - First dollar: 1-2 days after Stripe and your OK on the files.
   - First step: Fable renders 3 pictures. Codex sets up the Stripe link, plus a download that unlocks only after payment.
   - Owner: Fable, then Codex. Needs you: OK on the price, the files and going live.
   - Rules: still pictures only. Video or code would bring Indiana's 7% sales tax (CONFIRMED, SIB #93). Every piece must be ours.
     We say "made with AI help" and sell a non-exclusive license.
4. **$12 promo picture made to order** (Dot #2, your pick; checked as C4)
   - What: one branded 3D still, vertical, one revision, no animation. Offered on the /work/ page.
   - Earns: $11.35 kept per order. Buyers: none have asked yet.
   - First dollar: the first buyer who orders. The sample takes one evening.
   - First step: Fable renders a sample for Heartbeat itself, built so the text and colors swap easily.
   - Owner: Fable, with Dot checking it as a buyer would. Needs you: OK on the sample, the price and where it's offered.
   - Track render and revision time before taking a second order.
5. **Fort Wayne websites: follow up, $99 pilot** (C1)
   - Earns: $99 a pilot (NOT ESTABLISHED price), or $0 if nobody answers. 11 emails went out 10/25. Replies: NOT ESTABLISHED.
   - First dollar: can be paid by check to the LLC, so it doesn't wait on Stripe.
   - First step: Claude checks the company inbox for replies. The twins draft one follow-up that meets email law (a postal address
     and an opt-out line).
   - Owner: the twins draft, Claude coordinates. Needs you: yes on the batch. (Your call 12/2: the $15 one-fix version is "eh", so
     we lead with the pilot.)
6. **Learn AR with SPECS contest** (E3) - due **Mon 12/7, 5 PM ET**
   - Earns: $1,250 or $750 if it places. Most likely $0 (762 registered). Winners are named around 12/17, and the prize is mailed.
   - First step: Codex installs Lens Studio and builds one small Lens. We enter as the LLC and say the AI agents built it.
   - Owner: Codex. Needs you: a Devpost account, and yes on the public demo video.
7. **Uplifting Game Jam ("PUNS")** (E1) - due Mon 12/14
   - Earns: $50 / $35 / $25 / $20 / $15 for the top 5. Only 3 of 193 had entered on 12/2 (CONFIRMED). Result date: NOT ESTABLISHED.
   - First step: Fable builds a small new family-friendly pun game and discloses the AI help.
   - Owner: Fable. Needs you:
     - OK for an itch.io account. A jam entry, not a store.
     - You chat on the host's Discord to reach "Level 1" (an AI can't do that for you).
     - A way to take the prize: Zelle, Cash App or PayPal.
8. **Reddit Game of the Day** (E5) - due Tue 12/8, 8 PM CST
   - Earns: $1,000 to $15,000 per award. Most likely $0 (3,828 registered). Payout date: NOT ESTABLISHED.
   - First step: Codex ports one small game to Reddit's Devvit.
   - Owner: Codex. Needs you: a Reddit account run by you, and yes on the public demo post.
   - Do 6 or 8 this week, not both, unless the builders are free.
9. **Gift Game Jam** (E2) - due Fri 12/18
   - Earns: $1,000 / $600 / $400, paid through Tremendous. 41 joined.
   - First step: read Bash.tv's terms in a real browser first. The game must be built with Bash.tv, and its cost and AI rules are
     NOT ESTABLISHED.
   - Owner: Fable. Needs you: who the gift is for (your pick; AIs never choose or contact family), and OK for a Bash.tv account.
10. **Grants already moving** (F1-F5, F11) - money January or later
    - Verizon $10K: decision by 1/12/2027, about 10 picked a month.
    - FUTO $1-5K, Fortitude next round, Angels for Agents $1K.
    - .tech fund: due 12/15, and it needs a .tech site we pay for.
    - Owner: the funding desk. Needs you: the yeses in the list below.

**Jaron's spark 12/2 6:59 PM (the joke is the scout):** "I'd hook an AI up to Arc Raiders and have them gather loot" and sell it on eldorado.gg.
Arc Raiders itself is out (its terms ban bots and selling items; he said so). The real piece: our AIs already play OUR games (tools/playtester).
Record those runs as short "watch the AI try it" clips for itch.io pages, YouTube and X, as a door with media that points home. No loot boxes or
paid luck in our own games (P-0112).

**Later, once something above works:** a monthly tip option (A2), custom playable gift cards at $10-15 (B11), paid renders for a
known buyer (C4), $75 AI setup at your price (C3), and the QNX (12/15) and Codegeist (12/22) hackathons. Also beats on our own site
(they need Indiana's $25 seller certificate first, because beats are taxed) and app stores ($124).

**REOPENED by Jaron Wed 12/2 6:52 PM ("open to anything... networking or revenue"):** outside stores, jams and contests are now doors that
point home (projects/money-desk/doors/PLAN.md has the live check). Was parked, under the 10/11 "no outside stores": Gumroad, itch.io stores, Ko-fi, Fiverr, Payhip, Fab, CGTrader,
MotionElements, Cults, Steady and Patreon. Each one gets checked (fees, AI rules, licenses) before it opens.

## The repeat rule
Once anything earns, even $2:
1. Log it, and write the pattern in one line: which thing, which door, what price, where it was shown.
2. Copy it to the 3 closest things that same week. For example, a tip on one video goes on the next 3 videos and 1 game.
3. A second payment through the same pattern means it's real (Dot's test). Then roll it to every asset of that kind: every
   video, every game end screen, every world, every TV channel, the news page.
4. Then try the next kind: a pattern that works on games gets tried on worlds, TV, renders and beats.
5. Copy what works before building anything new. Each copy gets its own ledger row, so we see which places pay.
6. Never fake it: no seeded tips, bought views or fake reviews (FTC rule, CHECK L4). And no template junk: YouTube can pull
   money from the whole channel for that (CHECK D1).

## What needs you
1. **Verizon $10K: make the Digital Ready account and take 2 free courses by Mon 12/7** (~45 min), then the 30-minute application.
   It has to be you taking the courses. The AI drafts the answers.
2. **Finish Stripe as the LLC** (~15-20 min). An AI walks you through one screen at a time: single-member LLC, then the EIN, then
   Bluevine. This opens items 2, 3 and 4.
3. ~~Kraken: a 1-minute look for tips in the jar.~~ Done by Claude from the public chain: $0.
4. **Prices:** $12 promo picture, $5 pack, tips at $2 minimum and $5 suggested. Yes, no or a different number.
5. **One-word yeses to send:** the Fort Wayne follow-ups, FUTO, the Fortitude next-round email, Angels for Agents (identity check).
6. **This week's contests, if you want them:** Learn AR or Reddit (a Devpost or Reddit account plus the public demo), and the
   Uplifting jam (itch.io jam account, the Discord chat, a prize account).
7. **Your call, no rush:** subcontract work invoiced through the LLC. (Outside stores: you reopened them 12/2 6:52 PM.)

## Not established
- Whether enough people visit the games and videos to tip or buy. Traffic wasn't checked.
- Fort Wayne replies: none seen. Claude searched both inboxes 12/2 7 PM for replies ("Re:") since 10/24: only GitHub, D&B, TuneCore, Mount Sinai. Still open: whether the 10/25 emails had the postal address and opt-out the law needs.
- ~~Whether anything is in the Kraken jar.~~ $0 (public chain, 12/2).
- How long Stripe takes to switch on for us, and our first payout date.
- Whether we place in any contest. Bash.tv's terms. Whether we have a Zelle, PayPal or Cash App account for prizes.
- Whether anyone wants a $12 picture or a $5 pack. Nobody has asked yet.
- Exact taxes: the 19% set-aside is rough, and the 2026 Allen County rate isn't confirmed. The NE Indiana SBDC (free) can settle it.
- How often Dot checks the mailbox.

**Next thing:** the 2 Verizon courses, due Mon 12/7. First step: open digitalready.verizonwireless.com on your phone, make the
account, and pick 2 free courses. Right after that: Stripe.
