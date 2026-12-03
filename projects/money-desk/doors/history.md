# What "we went down that path" meant (itch.io, Gumroad, Ko-fi before 10/11/2026)

Wed 12/2/2026, about 7 PM Fort Wayne time. Claude Code (workflow wf_b3cba68a-ac6, "history" piece).
Research only: read our own files and old chats. Nothing was signed up for, posted or submitted.
Times below are Fort Wayne time. (The chat files store UTC; Sept-Oct times are UTC minus 4.)

---

## The short answer

- **Nothing was ever listed on itch.io, Gumroad or Ko-fi, and nothing ever earned there.** No account for any of the
  three is on our lists. No page of ours exists on them.
- **"The path" was September's paperwork, not a store test.** The AIs scanned 612 itch.io game jams, drafted two
  itch.io pages and ranked "sell on itch / Ko-fi" high. Every step waited on Jaron: approve taps, a payment account,
  and his ID, which was lost then. It all sat at $0.
- **His no was about effort and low payoff.** His word was "pointless", plus "things that we needed to do". Two
  days later he said "complications" and "flooded" (a crowded store). "Site is home" was the new idea he gave in the
  same message. It was not the reason for the no.
- **The word "lottery" first shows up tonight (12/2).** It is not in his October messages.

---

## His exact words, in order

**Wed 9/9/2026, 4:51 PM.** He pasted back a Claude message saying game jams were "the best lane" but "the least
actionable" (itch.io hides jam prize amounts, so no scanner could read them). His note inside it:
> "[i read this like 3 times and I'm so lost on what it means. -JB]"

**Fri 9/11/2026, 1:35 AM.** About the payment account for AI paid work (bounties and "the other thing"):
> "that was only needed if you and Codex were gonna do the bounties and the other thing and we discussed it that might
> not be a thing cause there's a lot of complications with it."

**Sun 10/11/2026, 12:48 PM.** Claude passed on a Grok money scan. Its #1 "fastest first dollar" was: "Sell a finished
thing now: one of our games on itch.io, or a sourced teaching pack on Ko-fi or Gumroad." Claude also offered to put one
game on itch.io that week.

**Sun 10/11/2026, 1:11 PM** (23 minutes later). The no:
> "Also the [Sell a finished thing now: one of our games on itch.io, or a sourced teaching pack on Ko-fi or Gumroad.]
> drop it. We went down that path and it was things that we needed to do or was pointless. Not happening."
>
> "Instead I'm thinking something else. Heartbeat observatory can take tips on videos. The website is basically all
> these other platforms in one. ... We need a reason for them to come to the website."

Claude logged it at 1:12 PM ("Itch.io and the teaching packs are dropped"). The home for it is
`projects/strategy/REVENUE-STREAMS.md` line 8 and `state/timeline.md` line 599.

**Tue 10/13/2026, 7:48 AM.** He retold being asked in person whether he used itch.io for his games:
> "I said no there was just complications with it and stuff being flooded so I just decided to resort to other things."

**Wed 12/2/2026, 6:46 PM.** He reopened it:
> "Maybe that was a bias that was preventing it. I said no because I just seen it as playing the lottery but if it
> gives us a chance and also gets our name out then it's still progress and a chance."

Side note: on Sat 10/10 he called lottery-style hope the reason people keep watching giveaway videos. So to him,
"lottery" can also mean a pull that draws people in.

---

## What was actually tried, and what happened

**1. The Revenue Desk (Tue 9/8 to about Thu 9/24). Built by Claude.**
- A daily scanner read the itch.io game-jam list and GitHub bounties into one ledger.
- Result: 612 itch.io jam rows. **All still say "found". Not one was entered. $0 received.** The ledger has not
  changed since 9/25. (`projects/revenue-desk/ledger/opportunities.json`)
- itch.io hides jam prize amounts behind page scripts, so the scanner could never tell which jams paid.
  (`OPERATING-MAP.md`, "Two known gaps")
- Rules check on 9/9: itch.io allowed AI-made work only with the AI tag ticked. (`projects/revenue-desk/TOS-LOG.md`.
  That was the rule then. Today's rules are in `facts-itch.md`.)
- Ranking (`OPERATING-MAP.md`, Lane 2): #1 game jams, #2 "already-published games: itch.io pages, GitHub Sponsors,
  Ko-fi", #3 asset packs.
- Every step needed Jaron's approve tap, plus a PayPal or Stripe account (Q-006). His lost ID blocked Stripe.
- Turned off around 9/24-9/25 (Q-025 and the 9/24 handoff: "cut ... Revenue Desk Daily"). It became the grants
  lane ("Watch Funding Lane").

**2. The "Empire" offers (Sat 9/19). Built by the Grok Bot twins (Elons Twin, and Sams Twin, then called Bridge).**
- Elons Twin ranked 8 things to sell. #3 was **Rift Clash on itch.io, free or pay-what-you-want**. #4 was **SYL on
  itch.io, pay-what-you-want plus cosmetics**. #7 was a GitHub Sponsors tip jar.
- Bridge wrote a full itch.io page draft for Rift Clash. It says "draft only" and "Confirm license/pricing with Jaron
  before publish". (`C:\Users\lilli\Projects\watch\offers\rift-clash\rift-clash-itch-listing.md`; copy in
  `empire-hq/drafts/rift-clash/`)
- All of it was locked behind "Stripe/PayPal" (`Projects\watch\offers\README.md`). The bot itself judged trading
  "the realistic money lane right now". **Never published.**

**3. A crypto tip jar instead of Ko-fi (Mon 9/21). Built by Elons Twin.**
- A Shieldz tip page, paid in crypto (USDC). It is live. **No verified tip is recorded** (the `receipts/` folder in
  `Projects\watch\offers\agent-funding\` is empty).

**After the no (for completeness):**
- 11/23: Fable's after-ID list mentions itch.io pay-what-you-want and notes his 10/11 no.
- Sat 11/28 to Mon 11/30: Codex built a small One Button game and itch.io page text for the Slapjam #3 AI game jam.
  **Not submitted.** No itch.io account existed, and the browser tool was down. The jam closed Mon 11/30, 10 AM.
  (`Projects\watch\offers\agent-funding\outreach\P185-SLAPJAM-ONE-BUTTON-2026-11-29\`)
- 12/2, 6:40 PM: Claude suggested itch.io or Gumroad for one of Dot's ideas by mistake, then corrected it.

**The only way we have used itch.io:** downloading free art packs from other makers (Quaternius, Kay Lousberg) for our
games. That is buying-side, not selling.

---

## The three questions

**1. Why the no: lottery odds, site is home, a failure, effort, or something else?**
- **Mostly effort, then low payoff.** "Things that we needed to do" means the chores that fell on him: accounts,
  payment setup, approve taps, and the ID he didn't have. "Pointless" means none of it had paid anything.
- **Crowded odds:** that was his 10/13 reason ("flooded", "complications"). It is the closest October match to
  tonight's "lottery".
- **Site is home:** this was the plan he put in its place in the same message. It was not why he said no.
- **Not a failure:** nothing was ever listed, so nothing failed. **No sales test is behind the no.**

**2. Did anything ever get listed, or earn money?**
- **No.** There is no itch.io, Gumroad or Ko-fi account in `state/logins.md`, `state/KEYS.md`,
  `docs/GROK-BOT-VAULT.md` or `RECONNECT.md`, and no page of ours on those sites anywhere in our files.
- The ledger shows $0 received. The tip-jar receipts folder is empty.
- Before 9/8/2026 (before our records start): **not established.** His 10/13 words hint he had looked at itch.io
  himself, but nothing shows an account or a listing.

**3. What did the AIs propose, and was any of it built?**

| When | Who | Proposed | Built? |
|---|---|---|---|
| 9/8-9/9 | Claude | Scan itch.io jams + bounties; rank jams #1, itch/Ko-fi pages #2 | Yes: scanner, ledger, phone approval page, rules log. Entered nothing. Off by 9/25. |
| 9/19 | Elons Twin | 8-item launch list: Rift Clash itch (free/PWYW), SYL itch PWYW, GitHub Sponsors | Drafts only (Rift Clash itch page + server cost note). Never published. |
| 9/21 | Elons Twin | Crypto tip jar (Shieldz) | Yes, live. No verified tips. |
| 10/11 | Grok scan, via Claude | Sell a game on itch.io, or a $9-29 pack on Gumroad/Ko-fi | No. Dropped 23 minutes later. |
| 11/29 (after the no) | Codex | Slapjam AI jam entry on itch.io | Game + page text built. Never submitted. |

---

## What is different now (for his decision; not checked live here)

- The approve-button chore is gone. He retired it on 9/24 ("I don't even wanna have things that I press approve ever
  again"), and the AIs now act on their own.
- Per our notes, his ID came back 11/23 and the LLC bank is open. Stripe itself is still unfinished (see
  `facts-stores.md`).
- The "flooded" worry was never measured. Today's store numbers and rules are in `facts-itch.md` and `facts-stores.md`.

## Where this came from

- Old chats: session transcripts `240445df` and `6cacb0b9`. The 10/11 messages are at lines 72253, 72263 and 72284
  of `6cacb0b9-dd02-46b4-88e9-fcea9022ace0.jsonl`. Raw times were checked in the file (10/11 1:11 PM = 17:11 UTC).
- `projects/strategy/REVENUE-STREAMS.md`, `state/timeline.md` (lines 598, 599, 2413, 2414), `OPERATING-MAP.md`,
  `decisions/OPEN-QUESTIONS.md` (Q-006, Q-023, Q-025), `projects/revenue-desk/TOS-LOG.md` and its ledger,
  `handoffs/2026-09-24-claude-code-continuity.md`, `agents/fable/AFTER-ID-AND-BANK-2026-11-23.md`,
  `projects/strategy/revenue-research/x-and-youtube-scan.md`, `C:\Users\lilli\Projects\watch\offers\` (README,
  rift-clash, agent-funding).
- `state/bot-chat.md` never names itch.io, Gumroad or Ko-fi.
