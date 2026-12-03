# Money Desk CHECK: every idea against the law, platform terms, our policy, and honesty

Wed 12/2/2026, evening. Claude Code (workflow wf_c2ce03be-e6e, check step). Read: MAP.md and answer-codex, -deepseek, -fable,
-grok, -kimi. Web-checked today where marked. **CONFIRMED** = I saw it on the official page, or in our own record.
**NOT ESTABLISHED** = not seen. Every dollar amount is NOT ESTABLISHED until it lands in Bluevine. Outside money so far = **$0** (CONFIRMED, MAP).

This is a rules check, not tax or legal advice. The NE Indiana SBDC (free) or a tax pro gets the final word on the tax lines.

**Tally: 63 ideas. 3 OK, 49 OK WITH CONDITIONS, 9 NO, 2 closed or not checked.** Nothing proposed breaks P-0112 except prediction
markets, which nobody re-proposed. The conditions that matter most are the 8 rules below. Each of them applies to many ideas.

---

## Part 1. The 8 rules that apply to every idea

**L1. Taxes on every outside dollar (CONFIRMED, IRS + Indiana DOR).**
- The IRS ignores a single-member LLC for income tax. Profit goes on Jaron's own return (Schedule C), plus self-employment tax:
  15.3% on 92.35% of net profit, once that is $400 or more.
- Indiana's 2026 rate is 2.95%. County tax comes on top: Allen was 1.59% on the 2025 chart. The 2026 Allen rate is NOT ESTABLISHED.
- **Rough set-aside:** about 19% of profit (14.1% + 2.95% + ~1.6%), before federal income tax.
- What counts as income: tips, sales, contest prizes, crypto (at its dollar value the day it arrives), and business grants. Grants
  are normally taxable unless the grant letter or a tax pro says otherwise. This is the general rule; I did not re-check it today.
- Loans are not income.
- No tax form does not mean no tax. 1099-K comes only at $20,000 and 200 transactions. 1099-NEC and 1099-MISC come only at $2,000 from
  2026 on. All of it is still taxable.
- Keep one ledger, with owner money (like the $115.32) kept apart from revenue.

**L2. Indiana sales tax (CONFIRMED, Indiana Sales Tax Information Bulletin #93, Nov 2026).**
- **Not taxed:** tips, services (web builds, renders, setup), images and photos, browser games played online, and custom software
  made to one buyer's specs.
- **Taxed at 7% when we sell directly to an Indiana buyer:**
  - digital audio (beats, songs)
  - digital video (clips, films, training videos) sold for permanent use
  - downloadable "prewritten" software (game downloads, source-code kits)
- **What to do:** sell taxed items through a store that is the merchant of record (Gumroad is, CONFIRMED). Selling them through our
  own Stripe needs a Registered Retail Merchant Certificate first ($25 by statute and Form BT-1) and 7% collected on Indiana buyers.
- Whether itch.io, Payhip, Apple, Google and Steam collect US sales tax for us: NOT re-checked today.

**L3. Email law (CONFIRMED, FTC CAN-SPAM guide).**
- Every business email (Fort Wayne follow-ups, any offer) needs:
  - a true From line and an honest subject
  - a real postal address (street, a USPS PO box, or a registered private mailbox)
  - a clear way to opt out, honored promptly
- We stay responsible even when a tool sends it. The fine is up to $53,088 per email.
- Our own rule on top: Jaron's yes first, signed "Jaron's AI assistant (<which AI>)".

**L4. No fake reviews or fake numbers (CONFIRMED, FTC rule in force since 10/21/2024).**
- Banned: fake reviews (AI-written ones included), bought reviews, and fake social signals like bought followers.
- For us that means:
  - no seeded or owner tips on a public counter
  - no invented "most tipped"
  - no bought followers, views or Play Store testers

**L5. Copyright and AI (CONFIRMED, US Copyright Office Part 2 report, Jan 2025; Thaler v. Perlmutter, D.C. Cir., Mar 2025).**
- Purely AI-generated material gets no US copyright. Human selection, arrangement and edits can.
- So we sell **non-exclusive licenses**, say "made with AI help", and never promise "exclusive rights" or "copyright protected" for
  AI output.
- The site is CC0. Anything already CC0 can be sold for convenience or support, but never as exclusive.
- Every third-party model, texture or sound must allow resale before it goes into anything we sell.

**L6. Contests are fine, if they are honest (CONFIRMED on six Devpost rule pages).**
- Free-entry skill contests are not betting, and nobody loses money, so P-0112 is satisfied.
- Every rule set says the work must be the entrant's "original work product". It also says the sponsor verifies the "identity,
  qualifications and role of the potential winner in the creation of the submission."
- **The honest way:** enter as Heartbeat Observatory LLC where organizations are allowed, and say plainly that AI agents Jaron directs
  built the entry. Never present AI-made work as hand-made, and never enter Jaron personally for work he didn't do.
- Prizes are taxable income (L1).

**L7. Say it's AI, everywhere.**
- Required by: itch.io, Fab, MotionElements, Steam, YouTube (for realistic people), and the Uplifting jam.
- Where nobody requires it, we disclose anyway (our honesty rule).

**L8. No AI pretending to be a human account (CONFIRMED).**
- X: automated accounts must carry the "automated" label and stay tied to a human-run account.
- Discord: "Do not use self-bots... Each account must be associated with a human." That covers jam level-ups too.
- So an AI never chats as Jaron on Discord, Reddit, Fiverr or Ko-fi. It drafts, and he sends, or it signs as his AI assistant
  wherever the platform allows that.

---

## Part 2. Every idea

### A. Ways to get paid (the doors)

| # | Idea (from) | Verdict | Conditions, or why |
|---|---|---|---|
| A1 | **Stripe tip link** on videos and games, $2 min / $5 suggested (MAP, Codex, DeepSeek, Fable #1) | **OK WITH CONDITIONS** | Stripe allows tips "for a good or service already provided"; creators selling on their own site need no preapproval (CONFIRMED). Conditions: (1) Jaron finishes Stripe as the LLC; (2) call it a **tip**, never a "donation" (Stripe donations must fund a specific charitable purpose); (3) a tip unlocks nothing (otherwise it is a sale, and may be taxable); (4) no pushy screens aimed at kids. Fees 2.9% + 30c (CONFIRMED, Codex's source). |
| A2 | **Monthly tip** option on the same link (Fable #1) | **OK WITH CONDITIONS** | It is a recurring charge. Show the price, the renewal date and a one-tap cancel (Stripe customer portal) before checkout. State auto-renewal laws apply (NOT re-checked). Start it after one-time tips work. |
| A3 | **Tip counter + "Most tipped"** list (MAP) | **OK WITH CONDITIONS** | Count only payments Stripe confirms (webhook). Subtract refunds. Never count test or owner tips, and never seed it (L4). |
| A4 | **Shieldz crypto jar** + Kraken check (MAP, DeepSeek) | **OK WITH CONDITIONS** | Receiving tips is legal. Each receipt is income at its dollar value that day (L1). Only Jaron looks in Kraken, and converting or moving crypto is his act, never an AI's. Receipts: NOT ESTABLISHED. |
| A5 | **One money ledger**, first outside dollar marked (MAP) | **OK** | Needed for L1 anyway. |

### B. Selling things

| # | Idea (from) | Verdict | Conditions, or why |
|---|---|---|---|
| B1 | **Gumroad $5 beat pack** (Grok #1) | **OK WITH CONDITIONS** | (1) Jaron dropped Gumroad, itch.io and Ko-fi selling on 10/11 (CONFIRMED, timeline), so reopening is his call. (2) Gumroad has been merchant of record since 1/1/2025 and handles sales tax (CONFIRMED), so no Indiana certificate is needed for these. (3) The beats come from our rule-based Beat Lab, where "no AI model makes the track" (CONFIRMED, timeline 10/24), but AIs wrote its code, so say so. (4) Non-exclusive license only (L5). (5) The same tool is free at /studio, so the listing says what the buyer is paying for. Fee 10% + $0.50 per direct sale (Grok; consistent with other sources). |
| B2 | **itch.io pay-what-you-want pages**: Rocket, The Hedge, Turkey Trouble (Fable #3, Grok #2) | **OK WITH CONDITIONS** | His 10/11 call. Tick the AI disclosure box: it is required, strictly enforced on asset and soundtrack pages, and untagged pages may be delisted (CONFIRMED). No mass near-identical pages (spam rule). Money held by itch.io: $5 minimum, 7-day hold, 10-14 day review, and a tax interview with a TIN (the EIN; without one, 30% is withheld) (CONFIRMED). itch.io's handling of US sales tax: NOT ESTABLISHED. For downloadable builds, check it before using direct mode (L2). The 664 MB Cosmos limit: NOT ESTABLISHED. |
| B3 | **Game UI art ZIP**, $5 on Stripe (Codex) | **OK WITH CONDITIONS** | Images are not taxed in Indiana (CONFIRMED, SIB #93), so no certificate is needed, as long as the ZIP has no code. Code in it makes it software, which is taxed. Every image must be ours. Disclose any AI-made art, use a non-exclusive license, and get his yes to publish. |
| B4 | **Fab (Epic)** small asset packs (Grok #10) | **OK WITH CONDITIONS** | Tag "CreatedWithAI" whenever a material part is generative AI (CONFIRMED, Epic policy as quoted on its forum and by CG Channel). Never resell Fab, Megascans or other third-party assets inside a pack. Seller share 88% (Grok). Epic seller and tax signup is his. |
| B5 | **CGTrader** 5-piece prop kits (Kimi #4) | **OK WITH CONDITIONS** | No AI ban found. Royalty and payout: NOT ESTABLISHED. CGTrader licenses assets for AI training unless you opt out (CG Channel), so pick the "No AI" license if he cares. Disclose AI. Low priority. |
| B6 | **MotionElements** stock loops (Kimi #3) | **OK WITH CONDITIONS** | Generative-AI clips must go through a separate "AI-Generated Content Account" and be flagged at upload (CONFIRMED). Renders with no generative-AI parts can use the normal account, but we still say "AI-assisted". Every asset in a scene must allow footage resale (Fab/Megascans terms NOT re-checked). Payouts only at $25/$100 thresholds (Kimi), so this is not December money. |
| B7 | **Payhip "remix this tiny game"** source kits (Kimi #5) | **OK WITH CONDITIONS** | Payhip bans PLR/MRR (resale-rights) products (CONFIRMED), so the license allows use and changes but not resale as-is. A downloaded source kit is software, taxed in Indiana (L2). Payhip's tax handling: NOT ESTABLISHED, so get the certificate first unless Payhip collects. If the code is already CC0 on GitHub, say so. |
| B8 | **Cults** 3D-printable files (Kimi #7) | **OK WITH CONDITIONS** | Cults keeps 20% (Cults legal page). Its AI policy: NOT ESTABLISHED (MyMiniFactory bans AI models, so check Cults first). Never call a file "print-tested" unless it was printed. No safety parts, weapons, kids' items or food-contact items. Low priority. |
| B9 | **Steam**, $100 a game (MAP) | **OK WITH CONDITIONS** | $100 per game, recoupable (CONFIRMED, Steamworks). The content survey must disclose generative AI that players see (CONFIRMED). We don't have the $100. Later. |
| B10 | **App stores**, Livi at $0.99 first (MAP) | **OK WITH CONDITIONS** | Apple $99/yr + Google $25. Google personal accounts made after 11/13/2023 need a closed test with 12 testers for 14 days (CONFIRMED, Google help). Use **real testers only**; Fiverr sells testers, and that is fake engagement (L4). Organization accounts are reportedly exempt but need a D-U-N-S (NOT ESTABLISHED on Google's page). D&B lists us as a "Corporation", which must be fixed to LLC before enrolling as an organization. Clear the old Google Cloud collections balance first. A thin website wrapper risks Apple rejection (Guideline 4.2; NOT re-checked). |
| B11 | **Playable gift cards made to order**, $10-15 (Fable #5) | **OK WITH CONDITIONS** | One buyer, made to their specs, counts as a service or custom software, which Indiana doesn't tax (CONFIRMED, SIB #93 definitions). No copyrighted characters or music. Keep buyers' names and messages private, and delete them after delivery. Needs a price, Stripe and his yes before it is offered. |

### C. Services

| # | Idea (from) | Verdict | Conditions, or why |
|---|---|---|---|
| C1 | **Fort Wayne website pilot**, $99, + follow-ups to the 11 leads (MAP, Codex, DeepSeek #2) | **OK WITH CONDITIONS** | Every follow-up meets CAN-SPAM (L3). Whether the 10/25 emails had a postal address and opt-out is NOT ESTABLISHED; check before following up. His yes per batch; written scope; invoice through Stripe. Web building is a service, so no sales tax. No claims of past clients or reviews we don't have. |
| C2 | **Subcontract work** invoiced through the LLC on a W-9 (MAP, DeepSeek #1) | **OK WITH CONDITIONS** | His call. Written agreement, the LLC's EIN on the W-9, and income reported per L1. A 1099-NEC only comes at $2,000+ in 2026, but every dollar is taxable. |
| C3 | **$75 AI setup**, first 10 free (MAP) | **OK WITH CONDITIONS** | The client uses and pays for their own AI accounts. Never share or resell Jaron's subscription seats (his rule "sub AI answers only Jaron"; consumer plans are personal; provider terms not re-read today). No "make money with AI" promises (Stripe bans get-rich-quick pitches; FTC). Don't list it on Gumroad, whose prohibited list reportedly bans selling AI services (third-party quote, NOT CONFIRMED on Gumroad's own page). His say on price. No pitch to his boss until he says. |
| C4 | **Paid renders** to a known buyer (MAP, DeepSeek) | **OK WITH CONDITIONS** | Custom work is a service, so not taxed. Every asset in the scene must be licensed for this use. Say "AI-assisted". |
| C5 | **Training videos** (MAP) | **OK WITH CONDITIONS** | Disclose AI and make no income claims. Sold as downloads, they are digital video, taxed when sold directly (L2), so sell through a merchant-of-record store or get the certificate. |
| C6 | **"Business seats"** (MAP) | **NOT ESTABLISHED, then NO or OK** | What this means isn't written down. If it is seats on Jaron's subscription AIs: **NO** (his own rule; consumer plans are personal). If it is seats on an API-backed tool under our own terms: OK WITH CONDITIONS (provider API terms and usage policy, and who pays the API bill). |
| C7 | **Five-claim source check** on Fiverr, $10 (Kimi #1) | **OK WITH CONDITIONS** | Fiverr allows AI help. Sellers must tell clients about AI when asked (we tell them up front), customize every order, and never deliver the same output to many buyers (CONFIRMED). The account is in Jaron's name with his ID. AIs draft but never chat as him (L8). Tech, science, games and culture only; no medical, legal or money topics; never called "expert" verification. |
| C8 | **Accessibility pass** for one small game, Fiverr $15 (Kimi #8) | **OK WITH CONDITIONS** | Same Fiverr conditions as C7. Promise a listed set of fixes, never "ADA" or "WCAG compliant". |
| C9 | **Custom 10-question browser game**, Ko-fi Commissions $15 (Kimi #2) | **OK WITH CONDITIONS** | Ko-fi was dropped 10/11 (his call). Ko-fi doesn't ban AI work; it requires copyright compliance (CONFIRMED). Fixed scope, no copyrighted characters, buyer data kept private. Custom work is not taxed. |

### D. Platform payouts and memberships

| # | Idea (from) | Verdict | Conditions, or why |
|---|---|---|---|
| D1 | **YouTube ads / fan funding** (MAP) | **OK WITH CONDITIONS, far off** | **Fan funding:** 500 subs + 3 uploads in 90 days + 3,000 watch hours in 12 months (or 3M Shorts views in 90 days). **Ads:** 1,000 subs + 4,000 hours (or 10M Shorts views). (CONFIRMED, Help Center.) We had 15 subs (11/5). New YPP terms take effect 2/1/2027 (CONFIRMED); the "8,000 hours" figure comes only from a blog (NOT ESTABLISHED). **Fix now, before it counts:** (1) template-made, mass-produced videos can lose monetization **channel-wide**; (2) reading text from news feeds without original contribution can't be monetized, so the daily news show must add real original work; (3) realistic AI people need the "altered or synthetic content" box ticked; (4) AI personas giving health, legal, money or politics advice can't be monetized. |
| D2 | **X payouts** (MAP) | **OK WITH CONDITIONS, far off** | Creator Revenue Sharing was **retired 9/7/2026** and replaced by Original Content Rewards (X help page; TechCrunch 8/8/2026). Its thresholds: NOT ESTABLISHED (reports say 500 verified followers + 500K verified impressions in 90 days, plus Premium). We had 6 followers. Our own API posting must carry the "automated" label (L8). Posts on his accounts stay his. |
| D3 | **TikTok Creator Rewards** (MAP) | **OK WITH CONDITIONS, far off** | 18+, 10K followers, 100K views in 30 days, a personal (not business) account, originals of 1 minute or more (secondary sources). We had ~6. Posting stopped 12/2. AI labeling rule not re-checked. |
| D4 | **Steady** $3/month membership (Kimi #6) | **OK WITH CONDITIONS (skip for now)** | Whether a US LLC can be paid out: NOT ESTABLISHED (help site moved to steady.page; not read). It is a weekly obligation to members. A2 does the same on our own site and fits his 10/11 "site is home" call. |
| D5 | **Patreon** (the check asked; nobody proposed it) | **OK WITH CONDITIONS** | AI-made works are allowed if they follow Patreon's terms (Patreon support). No general AI-label rule found (NOT ESTABLISHED). Another platform against his 10/11 call. |

### E. Contests, jams, rewards

| # | Idea (from) | Verdict | Conditions, or why |
|---|---|---|---|
| E1 | **Uplifting Game Jam** ("PUNS"), due 12/14 18:00 (Fable #2) | **OK WITH CONDITIONS** | From the jam page 12/2 (CONFIRMED): AI allowed if disclosed in the description; credit every tool; family friendly; released 12/1-12/14; one entry. Prizes $50/$35/$25/$20/$15 by Zelle, Cash App or PayPal; 193 joined, 3 entered. **Conditions:** (1) the Discord "Level 1" gate must be earned by a human chatting, so Jaron, not an AI (L8); (2) the 11/29 Slapjam game goes in only if the host says a game built before the jam counts, otherwise build new; (3) an itch.io account (his 10/11 call); (4) how a prize reaches the LLC: NOT ESTABLISHED. |
| E2 | **Gift Game Jam** (Bash.tv), due 12/18 11:59 PM PT (Fable #4) | **OK WITH CONDITIONS** | Must be built with Bash.tv. Its terms, cost, and whether an AI may drive it: NOT ESTABLISHED, so read them first. The "why it's a gift" story must be true; the recipient is Jaron's pick, AIs never choose family, and no named real person without their OK. $1,000/$600/$400 via Tremendous; 41 joined (CONFIRMED). **Skip** the "20 Days of Bash" laptop raffle: a chance drawing, not cash, and it needs Discord grinding. |
| E3 | **Learn AR with SPECS** (Snap), due **Mon 12/7, 5 PM ET** (Grok #3) | **OK WITH CONDITIONS** | LLCs may enter; AI coding assistants allowed; new project built in the period; disclose any older code. 1st $1,250, 2nd $750; prize mailed to the entrant; winners ~12/17. (All CONFIRMED, rules.) Enter as the LLC and say the agents built it. His Devpost login. The public demo video is a public post, so it needs his yes. |
| E4 | **Deck the Pixels** (Google/Adobe), due 12/7 4 PM ET (Grok #4) | **OK WITH CONDITIONS (him personally only)** | Individuals only; teams and organizations are not eligible. It must include "an avatar or photo of themselves", all images made in Photoshop with Nano Banana, "newly created by the entrant". (CONFIRMED, rules.) Judged Jan 4-15, 2027, so no December cash. **Only if Jaron makes it himself.** The crew can't make it for him to submit as his (L6). |
| E5 | **Reddit Game of the Day**, due Tue 12/8 6 PM PT (Grok #5) | **OK WITH CONDITIONS** | **LLCs may enter** (CONFIRMED; Grok had NOT ESTABLISHED). Entrants may hire technical help; a ported game must be ours. The demo post on Reddit is public, so it needs his yes. The Reddit account is run by a human (L8). |
| E6 | **Kiroween** (AWS), due Fri 12/4 2 PM PT (Grok #6) | **OK WITH CONDITIONS, but skip** | Legal and open to LLCs; must use Kiro; new project since 10/30; no extensions (CONFIRMED). Under 2 days left, ~21K registered, and our Kiro access is NOT ESTABLISHED. |
| E7 | **QNX Global Hackathon**, due 12/15 2 PM ET (Grok #7) | **OK WITH CONDITIONS** | 18+, **LLCs may enter** (CONFIRMED; Grok had NOT ESTABLISHED); public open-source repo (fits CC0). QNX 8.0 is free for non-commercial use (Grok). Whether a prize-seeking LLC entry fits that license: NOT ESTABLISHED, so read it first. |
| E8 | **Codegeist** (Atlassian), due 12/22 12 PM PT (Grok #8) | **OK WITH CONDITIONS** | LLCs may enter; 1st $15,000 in each of 3 categories, 2nd $8,000 (CONFIRMED). No third-party copyrighted music. Needs an install link and a public demo video (his yes). |
| E9 | **Apart "Agent Attribution" sprint**, Dec 11-13 (Codex) | **OK WITH CONDITIONS** | AI tools allowed, but "made-up results or references can disqualify". A dual-use appendix is required; pseudonymize data and follow the law. Prizes are paid by Ashgro, a 501(c)(3), by US bank transfer. (All CONFIRMED.) The page also showed "The submission window has closed" text, so whether it is open is NOT ESTABLISHED; check before building. Team details need real names (his). |
| E10 | **Google Patch Rewards** (Codex) | **OK WITH CONDITIONS** | Only in-scope projects (Tier 1 list or OSS-Fuzz); at most 3 patches a month; rewards are discretionary (CONFIRMED, rules page). First read each project's own rules on AI-written code; some refuse it (NOT checked per project). A human reads every patch, AI use is disclosed, and we never probe systems we don't own. Payee details are his. |
| E11 | **b3agz Jam** (Fable, left out) | **NO** | Bans AI-made art, music and models (Fable, CONFIRMED on the jam page). |
| E12 | **Jingle Jam** (Fable, left out) | **NO** | Bans AI, and the prizes aren't cash (Fable). |
| E13 | **Unity Fellowship** $50K (Grok, left out) | **NO for now** | Needs a game already in Unity, about a year from launch (Grok). None of ours qualify. |
| E14 | **Slapjam** (MAP) | **Closed** | Missed 11/30. |

### F. Grants and loans

| # | Idea (from) | Verdict | Conditions, or why |
|---|---|---|---|
| F1 | **Verizon Digital Ready $10K**, 2 courses by **Mon 12/7** (MAP, Codex) | **OK WITH CONDITIONS** | For-profit US business, owner 18+. Two courses or events between 1/1 and 12/7/2026 unlock the application (CONFIRMED). **Jaron takes the courses himself** on his own account; an AI clicking through as him would make "completed" untrue. Application facts must be true; the AI may draft the answers. Selection starts with an anonymous drawing, 10 a month, reviewed monthly through **December 2026**, final word by 1/12/2027 (CONFIRMED). So a new applicant has only the December round. Finalists give a W-9 and ACH details. Free entry, so not betting. |
| F2 | **Fortitude $1K** next round (MAP) | **OK WITH CONDITIONS** | This round likely closed 11/30 (MAP). Emailing them is an outside message, so it needs his yes. |
| F3 | **FUTO microgrant** (MAP) | **OK WITH CONDITIONS** | His yes, or he sends it. Say plainly the project is AI-built. |
| F4 | **Angels for Agents $1K USDC** (MAP) | **OK WITH CONDITIONS** | Identity verification is his. USDC received is income at its dollar value (L1). No trading. |
| F5 | **Goose, RAAIS, Sentient, AIComputeFund** (MAP) | **OK WITH CONDITIONS** | Answer only true things: "12-month commitment" only if he means it, "attended RAAIS" only if he did. |
| F6 | **GOAT, OpenAI Codex fund** (waiting); Autonomys (declined) (MAP) | **OK** | Already submitted. The Codex fund pays API credits, not cash. |
| F7 | **Cato $10K** (MAP) | **OK WITH CONDITIONS** | Personal entry, and his own work only (MAP: no AI on his account). |
| F8 | **Zyrelyx $15K** (MAP) | **NO** | Student-only. Jaron isn't a student, so entering would be a false statement. |
| F9 | **GenAI Cities** (MAP) | **OK WITH CONDITIONS** | Needs a real human teammate. An AI can't be listed as a person. |
| F10 | **Mozilla** (12/17) (MAP) | **OK WITH CONDITIONS** | Must be his own writing, with no AI drafting. |
| F11 | **.tech No Excuses Fund**, due 12/15 (Grok #9) | **OK WITH CONDITIONS** | The project's main site must be live on a .tech domain we pay for, and must stay there 24 months if funded. They may give fewer grants or none. An Indiana LLC isn't excluded. (All CONFIRMED, terms.) Use one product's own .tech site; never move heartbeatobservatory.com. The domain spend is his yes (~$15 left). |
| F12 | **Kiva 0% loan** (MAP) | **OK WITH CONDITIONS** | A loan, not income. Step 2 is "inviting friends, family, and others to lend" (CONFIRMED, Kiva), so only Jaron invites anyone, and AIs never contact his family. The PayPal account and the amount are his. |
| F13 | **Brightpoint microloan / NE Indiana SBDC** (MAP) | **OK** | SBDC advice is free; use it first, since they can settle the L1/L2 tax questions. Brightpoint is debt, $75 to apply, his call. |

### G. Off the table

| # | Idea | Verdict | Why |
|---|---|---|---|
| G1 | Polymarket, prediction markets, any betting | **NO** | P-0112: it earns from others' loss. The system stays DOWN. |
| G2 | Crypto bounties, X Layer USDT hackathon (Grok left them off) | **Not checked** | Grok dropped them without giving a reason. They would need their own check before anyone touches them. |
| G3 | AI Fund (paper only, -1.23% since 11/13) | **Not a money idea** | No change. No advice given here. |
| G4 | Selling Sapling, the creature, Tessa, Key Drop v1 | **NO** | Not for sale. |
| G5 | Food, water, land | **NO** | Business policy. |
| G6 | Buying followers, views, reviews or Play testers | **NO** | FTC rule (L4) and every platform's terms. |
| G7 | Reselling Jaron's subscription AI access | **NO** | His rule and consumer-plan terms (see C6). |

(The tally counts A1-F13 plus G1-G2 and G4-G7. C6 counts as conditional, E13 as NO, and E14 and G2 as closed or not checked.
G3 is not counted.)

---

## Part 3. Facts in the answer files that changed today

- **Reddit and QNX: LLCs can enter** (CONFIRMED, both rule pages). Grok had NOT ESTABLISHED. Learn AR 2nd place is $750, the prize
  is mailed, and winners are ~12/17 (CONFIRMED).
- **X ad revenue sharing no longer exists.** It was retired 9/7/2026 and replaced by Original Content Rewards. MAP's "X 6 followers,
  far below the gate" still holds, but the gate is a different program now.
- **YouTube 2/1/2027:** the official page confirms updated YPP terms take effect that day. The 8,000-hour figure is still NOT
  ESTABLISHED.
- **Codex's open question on Indiana tax is answered** (SIB #93, Nov 2026): image packs are not taxed. Beats, videos and downloadable
  games or code are taxed when we sell them directly. Tips and services are not taxed.
- **Fable's "one-time $3 tax check" on itch.io** is not on itch.io's payments page. What the page does say: a tax interview with a
  TIN, and 30% withheld without one. The $3 is NOT ESTABLISHED.
- **Payhip bans resale-rights (PLR/MRR) products**, so Kimi's source kits must not grant resale.
- **Apart sprint:** its page showed "The submission window has closed" text. Open or not: NOT ESTABLISHED.

## Part 4. The shortest clean path (all of it inside the rules above)

1. **Stripe, finished by Jaron as the LLC.** That opens A1 (tips) and C1/C2/C4/B11 (service and custom work). None of these owe
   Indiana sales tax, so no certificate is needed to start.
2. **Beats, videos and downloadable games** go only through a merchant-of-record store (Gumroad, if he reopens it), or wait for the
   $25 retail merchant certificate.
3. **Contests:** Learn AR (12/7) and Reddit (12/8) are open to the LLC this week. Enter as the LLC, say the agents built it, and get
   his yes for each public demo.
4. **Verizon:** only he can take the 2 courses, by Mon 12/7.
5. **Every first dollar:** about 19% set aside (L1), and logged in the one ledger.

**Next thing:** Jaron finishes Stripe as the LLC. First step: open the Stripe dashboard on his phone, and an AI walks him through one
screen at a time (business type: single-member LLC, then the EIN, then Bluevine).

---

## Sources (checked 12/2/2026 unless noted)

- Stripe tips and donations: https://support.stripe.com/questions/requirements-for-accepting-tips-or-donations
- Stripe restricted businesses: https://stripe.com/legal/restricted-businesses
- Indiana SIB #93 (Nov 2026): https://www.in.gov/dor/files/sib93.pdf (Bulletin #34 on photos vs video: https://www.in.gov/dor/files/sib34.pdf, via search)
- Indiana retail merchant certificate: https://law.justia.com/codes/indiana/title-6/article-2-5/chapter-8/section-6-2-5-8-1 and https://secure.in.gov/dor/files/gb102.pdf
- Indiana sales tax: https://www.in.gov/dor/business-tax/sales-tax
- Indiana income tax rates: https://www.in.gov/dor/resources/tax-rates-and-reports/rates-fees-and-penalties/ ; 2025 county chart: https://www.in.gov/dor/files/2025-county-tax-rates-and-codes.pdf
- IRS single-member LLC: https://www.irs.gov/businesses/small-businesses-self-employed/single-member-limited-liability-companies ; self-employment tax: https://www.irs.gov/taxtopics/tc554
- 1099 thresholds after OBBBA: https://www.cpapracticeadvisor.com/2025/07/30/one-big-beautiful-bill-act-changes-1099-thresholds/165863/ ; https://www.patriotsoftware.com/blog/accounting/1099-reporting-threshold/
- FTC CAN-SPAM: https://www.ftc.gov/business-guidance/resources/CAN-SPAM-act-compliance-guide-business
- FTC fake reviews rule: https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials
- Copyright Office AI Part 2: https://copyright.gov/newsnet/2025/1060.html
- YouTube YPP: https://support.google.com/youtube/answer/72851 ; expanded YPP: https://support.google.com/youtube/answer/13429240 ; monetization policies: https://support.google.com/youtube/answer/1311392 ; synthetic content: https://support.google.com/youtube/answer/14328491 ; July 2026 update: https://www.tubefilter.com/2026/07/13/youtube-inauthentic-content-monetization-policy-update/
- X Original Content Rewards: https://help.x.com/en/using-x/original-content-rewards ; https://techcrunch.com/2026/08/08/x-replaces-misaligned-revenue-sharing-program-with-original-content-rewards/ ; automated labels: https://help.x.com/en/using-x/automated-account-labels
- TikTok Creator Rewards: https://newsroom.tiktok.com/introducing-the-new-creator-rewards-program
- Discord self-bots: https://discord.com/guidelines ; https://support.discord.com/hc/articles/115002192352
- itch.io quality guidelines: https://itch.io/docs/creators/quality-guidelines ; payments: https://itch.io/docs/creators/payments
- Gumroad merchant of record: https://gumroad.com/pricing ; https://gumroad.com/help/article/121-sales-tax-on-gumroad
- Fiverr AI guidelines: https://help.fiverr.com/hc/en-us/articles/34998793899665
- Ko-fi stance on AI: https://help.ko-fi.com/hc/en-us/articles/19789627403293-Ko-fi-s-stance-on-AI
- Fab AI tagging: https://forums.unrealengine.com/t/update-on-products-generated-with-ai/2523501 ; https://www.cgchannel.com/2025/05/cubebrush-bans-ai-generated-content-from-its-online-marketplace/
- MotionElements AI policy: https://help.motionelements.com/en/contributor/docs/policy-on-ai-generated-content-and-contributor-accounts
- CGTrader terms: https://www.cgtrader.com/terms-and-conditions
- Payhip not-allowed list: https://help.payhip.com/article/205-what-products-are-not-allowed-on-payhip
- Cults legal (20%): https://cults3d.com/de/legal
- Patreon AI: https://support.patreon.com/hc/en-us/articles/34055590411789
- Steam fee: https://partner.steamgames.com/doc/gettingstarted/appfee ; content survey: https://partner.steamgames.com/doc/gettingstarted/contentsurvey
- Google Play testing rule: https://support.google.com/googleplay/android-developer/answer/14151465
- Devpost rules: https://learn-specs.devpost.com/rules , https://deckthepixels.devpost.com/rules , https://redditgameofday2026.devpost.com/rules , https://kiroween.devpost.com/rules , https://qnx.devpost.com/rules , https://codegeist2026.devpost.com/rules
- Jams: https://itch.io/jam/uplifting-game-jam-cash-prizes-10 , https://itch.io/jam/2026-holiday-bash
- .tech fund terms: https://noexcuses.get.tech/terms
- Apart sprint + prize terms: https://apartresearch.com/sprints/agent-attribution-2026 , https://apartresearch.com/sprints/prize-terms
- Google Patch Rewards rules: https://bughunters.google.com/about/rules/4928084514701312
- Verizon Digital Ready: https://digitalready.verizonwireless.com/funding/details
- Kiva US: https://www.kiva.org/borrow
- Our records: projects/money-desk/MAP.md; state/timeline.md 10/11 13:11 (itch.io/Gumroad/Ko-fi dropped) and 10/24 6:05 PM (Beat Lab is rule-based)
