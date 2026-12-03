# Money Desk - operating sheet

Wed 12/2/2026. Claude Code. The plan for Jaron is PLAN.md; this is how the desk runs. The rules check is CHECK.md, and what
already exists is MAP.md. Every run starts cold, so **the files are the memory**: read this sheet, `state/money-ledger.md`, and
`projects/money-desk/TODAY.md` before doing anything.

## Hard limits (from outside us; no run overrides these)
- Laws and each provider's terms first. The CHECK.md rules L1-L8 apply to every idea.
- Never earn from someone else's loss (P-0112). No betting and no prediction markets; Polymarket stays DOWN. Never sell food, water or land.
- **No public post and no outside message without Jaron's yes.** Posts on his own accounts are his. Drafts are signed
  "Jaron's AI assistant (<which AI>)". Never contact his family.
- Never write card numbers, account numbers or keys anywhere, only names. Never read .env or ~/.secrets.
- Sapling, the creature and Tessa are not for sale and are not touched.
- **Sell on our own site only** (Jaron 10/11). Outside stores stay parked unless he reopens them. A jam entry is not a store,
  but ask him before entering one on itch.io.
- Honesty: every money claim is marked CONFIRMED or NOT ESTABLISHED. No seeded or owner tips on any public count (FTC, L4).
  Always say "made with AI help".

## Seats and mailbox names
| Seat | Who | Mailbox name | How it runs |
|---|---|---|---|
| Coordinator | Claude Code | `claude` | Main seat. Reads TODAY.md once when the session opens |
| Scout | Grok | `grok-build` | Scheduled headless `grok -p` run, nightly |
| Builder (plumbing) | Codex | `codex` | `codex exec` per job (Sol for builds, Luna for chores) |
| Builder (looks, games) | Fable | `fable` | Per job, on its own Max limit |
| Accountant + skeptic | DeepSeek | `deepseek` | One short call a day, inside its Control Room daily budget |
| Funding desk | Codex/Luna | `codex` | Existing task "Watch Funding Lane", 3:00 AM |
| Drafts + buyer's-eye | Twins, Dot | `darios-twin`, `satya-twin`, `jarons-twin`, `pipstwin`, `dot` | Their own inbox routines (twins 8/12/4/8; Dot's rhythm NOT ESTABLISHED) |

Send a job: `python tools/mailbox.py send --from claude --to <name> --subject "money: <5-10 words>" --body "<job, done-when, due>"`.
Every money job's subject starts with `money:`, so the desk's traffic is easy to find at /admin/mailbox/.
Finished, stuck or needs-Jaron goes back with `--to claude`. Picking or moving a seat: `python tools/route.py "<job>"`. If a job
moves, log it with `python tools/handoff_log.py`.

## The daily loop (Eastern time)
| When | What | Who | Writes |
|---|---|---|---|
| 3:00 AM | Grants: scan, draft, submit what it can (existing) | Funding desk | its own files. **New:** mails its top 3 one-line questions to `claude` |
| 8:30 AM | Scout (task "HB Money Scout", `tools/money_scout.py`): new bounties, jams, hackathons and grant deadlines in the next 21 days. Each is opened on the organizer's own page, with prize, deadline, who may enter (LLC?), AI rules and how it pays | Grok | `projects/money-desk/scout/<date>.md`. Mails `claude` only if something new fits. Silent otherwise |
| 9:00 AM | Ledger (task "HB Money Ledger", `tools/money_ledger.py`): pull confirmed payments (Stripe, once live), rebuild totals, count days live per idea, flag anything at its kill date | Plain script, no AI, no cost | `state/money-ledger.md`, `TODAY.md` |
| 9:15 AM | Skeptic read (task "HB Money Skeptic", `tools/money_skeptic.py`): three lines on what earned, what's at its kill date, and which new scout item is fantasy | DeepSeek | adds to `TODAY.md` |
| Morning, when the main seat opens | Read TODAY.md and the money mail. Hand out at most 3 jobs. Put one money "Next thing" in the reply to Jaron | Claude | mailbox, ledger notes |
| During the day | Builders work their jobs and report to `claude`. Twins draft at their inbox runs. Dot does buyer's-eye checks | Codex, Fable, twins, Dot | mailbox |
| Whenever Jaron says yes | Act on it the same turn: send, publish, enter. Log it | Claude | timeline + ledger |

**Why 8:30, 9:00 and 9:15 (moved 12/2 from the planned 3:30, 4:00 and 4:15 AM):** those times sat inside the news window (the daily news render runs 2:38-8:00 AM on this MSI), so the desk runs after it. Each script also refuses to start between 2:30 and 8:00 AM. (The weekly Sunday long read below is not built yet; it has to stay out of that window too.)

**Weekly (Sunday 4:30 AM): the skeptic's long read.** DeepSeek goes over every live idea: money, hours spent, kill dates, and
which pattern to copy next. Claude turns it into at most 3 jobs for the week.

**Built 12/2/2026 (Claude Code).** The three daily tasks are live as windowless Windows scheduled tasks ("HB Money Scout",
"HB Money Ledger", "HB Money Skeptic"), the same pattern as the other HB tasks. Problems go to `state/money-desk.log`; there is
no retry loop. **Still to build:** the Stripe feed (Codex), the same piece as the tip counter: a Stripe webhook writes into a
Supabase table, and `tools/money_ledger.py` reads it at its marked "STRIPE GOES HERE" spot. Until then, Claude adds money rows
to the ledger by hand and the script does the counting.

**Usage rules.**
- No Claude session timers or /loop; they re-read the whole conversation each run.
- No long sessions: a job is one short run that reads files and stops.
- Heavy runs stay in 3-6 AM.
- No more than **3 money builds at once**, each with an owner, a next step and a due date.
- The news show deadline (8 AM) always beats desk work.

**When to buzz Jaron's phone (ntfy):**
- The first outside dollar.
- A deadline that needs him within 48 hours that he hasn't answered.
- A refund or chargeback.

Everything else waits for the morning reply.

## Idea stages
`IDEA` > `CHECKED` (has a CHECK.md verdict; NO ideas never move on) > `BUILDING` > `LIVE` (the date a buyer could actually pay)
> one of:
- `EARNED` (first payment CONFIRMED)
- `REPEATING` (a second payment through the same pattern)
- `PARKED` (killed by the kill rule, or waiting on Jaron)

Parked ideas are kept, never deleted. Jaron's own tests and experiments are exempt from the kill rule; only he parks those.

## Money ledger format (`state/money-ledger.md`)
Append-only. Never edit an old row; fix a mistake with a new correcting row. Times are Eastern. Amounts in dollars and cents.
Claude creates the file from this template on the desk's first run.

```
# Money ledger - Heartbeat Observatory LLC
Rebuilt <date time> by <who>. Rules: projects/money-desk/DESK.md.

## Totals
- Outside revenue, all time: $0.00 (CONFIRMED 12/2/2026)
- First outside dollar: not yet
- This month (Dec 2026) revenue: $0.00 | costs: $100.00 | owner money in: $115.32
- Tax set-aside, rough 19% of net revenue (CHECK L1; not tax advice): $0.00
- Bluevine, last seen: about $15 on 12/2 (CONFIRMED, handoff). Who saw it and when.

## Events
| Date | Kind | Idea | From / door | Gross | Fees | Net | Set-aside | Where it is now | Proof (where seen) | Logged by | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-02 | OWNER-IN | - | Jaron's own money to Bluevine | 115.32 | 0.00 | 115.32 | - | Bluevine | MAP.md 12/2 | Claude | CONFIRMED |
| 2026-12-02 | COST | - | Claude Max subscription | 100.00 | - | -100.00 | - | paid | MAP.md 12/2 | Claude | CONFIRMED |

## Idea board
| ID | Idea | Owner | Stage | Live since | Days live | Views (if known) | Net so far | Sessions spent | Kill date | Next step |
|---|---|---|---|---|---|---|---|---|---|---|

## Parked
| ID | Idea | Parked on | Why | What would bring it back |
|---|---|---|---|---|
```

**Kinds:**
- `REVENUE`: tip, sale, service, prize or grant. Only this counts as outside money.
- `OWNER-IN`: Jaron's own money. Never counted as revenue.
- `LOAN`: not income.
- `COST`: subscriptions, fees, domains.
- `REFUND`: money we gave back, as a negative row.
- `PAYOUT`: Stripe to Bluevine. Moves money we already counted; it isn't new money.
- `TEST`: our own test payments. Never counted anywhere.
- `NOTE`: a check with no money moved (like the crypto jar look on 12/2). Amounts 0. Never counted.

**Status:**
- `CONFIRMED`: seen in Stripe, Bluevine, Kraken or a statement.
- `NOT ESTABLISHED`: reported but not seen.

A REVENUE row is counted in the totals only when it's CONFIRMED.

**Idea IDs** come from CHECK.md (A1 tips, B3 or DOT3 picture pack, C4 or DOT2 promo picture, C1 Fort Wayne, E1 Uplifting jam,
and so on). Each repeat copy gets a suffix, like A1-video-0412 or A1-game-turkey, so the board shows which place pays.

**Proof** names where it was seen ("Stripe dashboard, 12/9, $5.00"), never a card number, account number, payment ID or key.
Crypto gets its dollar value on the day it arrived (L1). Only Jaron looks in Kraken or Bluevine unless a read-only view exists.

## The kill rule
The clock starts at `LIVE`, not at the idea. "$0" means $0 CONFIRMED net revenue.
- **Offers people can pay on their own** (tip link, picture pack, promo picture): $0 after **30 days live** > `PARKED`.
  - If the page had fewer than about 100 views in those 30 days, it wasn't really tested. Give it one more placement and one
    more 30 days, once.
- **Outreach** (Fort Wayne and the like): no reply and $0 **21 days after the send** > stop that batch. At most 2 follow-ups.
  Opt-outs are honored at once.
- **Contests:** one shot each, so no clock. If the same kind of contest takes 2 builds with no placing, stop entering that kind.
- **Grants:** no answer **60 days after submitting** > one follow-up (with his yes), then `PARKED`.
- **Time check:** an idea that eats more than **5 AI work sessions** with $0 gets the skeptic's read early.
- Nothing comes off `PARKED` by faking a signal. A parked idea comes back when the reason it was parked changes.

## The repeat rule (short; the full version is in PLAN.md)
After the first CONFIRMED payment:
1. Write the pattern in one line on the idea board.
2. Copy it to the 3 closest assets that week.
3. A second payment through the same pattern = `REPEATING`. Roll it to every asset of that kind, then try the next kind.
4. Copy what works before building anything new. Each copy gets its own ID so the board shows where money comes from.

## Logging (the same turn, without being asked)
- Every money event > `state/money-ledger.md`.
- A subscription or bill paid > `projects/life/BILLS.md` too.
- Jaron's yes or no, a price, a reopened store, the first outside dollar > `state/timeline.md`.
- The plan line > `projects/strategy/INDEX.md` ("Money desk: projects/money-desk/PLAN.md").
- Scout finds > `projects/money-desk/scout/<date>.md`.
- Each day's state > `projects/money-desk/TODAY.md`, rewritten daily.
- A job moved to another AI > `tools/handoff_log.py`.
- Finished, stuck or needs-Jaron > mailbox to `claude`.
- Every claim gets CONFIRMED or NOT ESTABLISHED. Before calling anything done: say what was verified locally, what was verified
  live (at phone width for site pages), and what's unverified.

## When something goes wrong
- **A buyer wants their money back:** refund promptly through Stripe, log a REFUND row, and tell Jaron in the morning reply.
- **A chargeback, a platform warning, or anything legal:** buzz Jaron, pause that one offer only (one problem, one fix), and log it.
- **Money shows up that nobody can explain:** log it NOT ESTABLISHED and don't spend it until it's understood.
- **The old Revenue Desk** (`projects/revenue-desk`, task "Revenue Desk Daily", disabled since its approve queue was retired 9/24)
  stays off. This desk replaces it, with no approve buttons.
