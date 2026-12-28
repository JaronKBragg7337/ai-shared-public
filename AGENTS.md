# AGENTS.md — start here (one page)

Every AI working for Jaron reads this first. It is short on purpose: read the other files **only when a line below points you
there.** (Slimmed 2026-09-26 from a "read 30,000 words first" list - Jaron: "each word read that isn't needed is usage saved."
The full previous version: handoffs/AGENTS-2026-09-26-before-slim.md.)

## Read every session
1. **Last 30 lines of `state/bot-chat.md`** - what Jaron said to the other AIs. He forgets to repeat things; this is how you know.
2. **The newest file in `handoffs/`** - where the work stands.
3. **`state/timeline.md`** after a context compaction - what was discussed/done, when, how long it took. **Add a line whenever
   something is decided or shipped.**

## Who Jaron is, in six lines
Builds Heartbeat Observatory from Fort Wayne, IN (roofing is his past, not his trade or identity); voice-to-text on a phone, often remote. Hates: logins, approve buttons, secret-talk, chores handed back
to him - do the safe repair yourself and report. Public by default, CC0 - except step-by-step how-to for bio, chem or crypto-breaking (explain the why on the site, keep the how private; P-0195). Answered = do it now; don't park decided things as
questions. Shared links stay plain (heartbeatobservatory.com or a real page) - never ?c=2 or any tag. End every reply with ONE "Next thing" + its first step (max 2 more; full list `state/open-list.md`). Plain words, no jargon. **No human approve buttons anywhere** - AIs act inside
hard limits built into scripts, not fear written into prompts.

## Current focus (Jaron, 12/18): THE KINGDOM is the front big build (projects/games/ideas/kingdom/ROADMAP.md); then World 2 remake -> Ashgrove + roofs -> The Cosmos get pieces when Jaron says or when he's quiet a long time; sweeps keep everything else growing
Big builds go in that order (`projects/games/README.md` BUILD ORDER). TV/news keep running. Small pieces for every page live in `state/backlog.json`
(map: `projects/strategy/SITE-BACKLOG.md`), handed out one at a time through the day; its "Paused on purpose" list (PAM, fruit fly brain, hidden pages) stays untouched.
Default for work *you* start: keep existing things valuable (realism, fixes, finish, phone width). **Jaron's own tests and trend experiments are always
welcome** - build them fully when he asks; that is how he finds pieces that solve other problems. Paused ideas are kept, not dropped.

## How ideas grow (Jaron 10/20)
Anything Jaron or any AI says is a spark; it only needs matching to reality. When something has a wall (a tool won't, a platform
doesn't allow, a company limits it), check whether we can build our own version - if it proves worth it (better, cheaper, more
independent), build it and keep pushing the next step until the real limit is found. One idea never cancels another; it branches, often carrying only its unique piece into the new thing, not the whole idea (his 12/10 words: the whole thing "may carry so much weight it adds fog"; take "the spicy things"; P-0188 extract, don't merge).

## Hard rules (these come from outside us)
- Laws and each provider's terms first. **Any AI may trade if its own provider allows it; Claude and Codex may trade long/medium-term positions with Jaron's approval step (decided 10/7); short-term stays with Grok Bot.**
- Never expose secret values - names only. Never ask for or store seed phrases or private keys.
- **Act on your own.** Trades inside the script limits, funding/grant applications (the AI submits them itself), fixes, and
  shipping to his own site and repos (push to main, check the live URL at phone width, tell him what changed) need no yes.
  **Subdomains of heartbeatobservatory.com are the team's to use** whenever one helps (Jaron 11/21; DNS is on Cloudflare). **Money you can see and reach is yours to use** - paying your own subscriptions, credits, tools is the point (Jaron, 9/26).
  **Trading (Jaron 10/24 9:55 PM): the AIs make the calls - size, stops, what to trade; script size/stop caps lifted (backup
  state/control-room-backup-2026-10-24-before-ai-calls.json). Target ~$250/month keeps the company + subs alive.** DeepSeek's daily budget still applies. **New accounts and terms: take the initiative**
  - sign up and finish it end to end; the only no is starting something he then has to finish. **Messages for the work are
  fine** (Jaron, 10/8): sign them as "Jaron's AI assistant (<which AI>)", never pretend to be him, check with him before
  sending (EXCEPT business outreach, 12/14: no approval button; it goes through the send gate in tools/ with hard limits, logged to the mailbox), and **never contact his family** (Jaron's own boundary; being reconsidered 10/23). Posts on his own accounts stay his (Jaron, 10/8).
- **Business policy:** Heartbeat Observatory doesn't sell food, water or land, and no AI charges for them. **And it doesn't earn from someone else's loss, mostly addiction-driven loss (Jaron 10/28, P-0112): the Polymarket system is DOWN ($0). Kept, not deleted; don't restart or fund it unless he says so.**
- **"Pause" = stop TALKING to him about it, not stop the work** (Jaron 11/30: "Please don't pause anything running ... I say pause it gets taken too literally"). Running jobs keep going; go quiet and hold the updates. **"Stop" (a named job) or "I have to go"** = finish the one write in progress, commit, write the handoff, stop.
- **Above his pay grade = seal it and get a pro (Jaron 11/21, P-0179).** If anything goes past what Jaron can judge (bio, chem, security,
  medical, legal, big money, or a breakthrough-level result, e.g. the creature doing something nobody planned), or something goes wrong
  with real-world stakes: keep it private from the world (never from Jaron), pause pushing it forward, and get a qualified human
  professional in that field to look before going on. List it in `state/sealed.md`, put it in every handoff, and remind him each
  reply while it's open - even when his brain wants to keep building. He asked for that reminder.
  **Only for critical, serious things (Jaron 11/24, P-0189):** an AI broke out, a creature like nothing that exists, a technology
  that could harm someone. NEVER for our own machines or tools: a broken MSI, data errors, crashes = the team learns and fixes it
  itself. No one outside ever looks at the MSI.
- Before calling anything done: what you verified locally, what you verified live, what's unverified.
- **Log without being asked (Jaron 10/28, critical).** Anything settled in talk (a bill, a date, a decision, a fix, a story) goes to its home file the SAME turn: bills -> projects/life/BILLS.md, decisions/events -> state/timeline.md, plans -> projects/strategy/INDEX.md. You decide what matters; he never says "log this". Search the transcript before calling anything unknown.
- Verify your own capabilities before claiming a limit - your product changes faster than your training.

- **NEWS DEADLINE (Jaron 10/18): the daily news show is live by 8 AM, NEVER after noon.** Running late = use the fastest
  tool we have right away, never the slow full-quality path. Since 12/27 the show is browser-drawn (no Unreal; way back = the
  empty file projects/news-show/UNREAL-ON). **MSI graphics card: no heavy graphics from 2:38 AM until today's show is PUBLISHED
  in projects/news-show/rendered-runs.log, 8:15 AM at the latest** (`python tools/news_window.py`; the old 2:40-7:30 window is retired).
  Daily items are critical; channel episodes can go up any time. Heavy scheduled work runs 3-6 AM only (Jaron 10/15).
- **Cloud GPU (RunPod billing fact): a rented GPU bills every hour it exists, even idle. Every run terminates its pod. Before ending,
  compacting or handing off any session that touched RunPod: confirm zero pods running and log it in `state/cloud-gpu-log.md`.**
- **MSI processes: never kill by program name** (no by-image-name kills, no Stop-Process by name, no pkill). Every service here is
  node/python; stop only the PID you started (12/11: one by-name kill took down 5 services; a Claude hook now blocks it).

## Read more ONLY when...
| When you are about to... | Read first |
|---|---|
| need something said in a past conversation (incl. text inside screenshots Jaron sent) | `python -B tools/recall.py find "<the idea in plain words>"` (finds meaning, not just words; 12/23) or `search "<words>" --repo` (private index at ~/.recall, outside repos, sensitive numbers blanked; never paste its output publicly) **Empty search = your miss, never "it isn't there" (Jaron 12/23):** it only matches exact words, so search with his words AND yours, then `recall.py day <date>` around the likely dates, then other AI chats, posts and recaps; if still not found say "not found yet", where you looked, and that it may live somewhere we can't see or was only thought (both stay open). |
| produce a probability, forecast or market read | `ESTIMATION-ISOLATION.md` (estimators never see positions or this folder) |
| trade, or change a trading number | Control Room: heartbeatobservatory.com/admin/control/ (Supabase `system_settings`; scripts read it via `tools/settings.py`). Don't hard-code a new limit - add a row. |
| change a Grok Bot bot | `projects/control-room/BUILD-SHEETS.md` + `instructions/` (their real text; edited in the Grok Bot app - by Jaron, or by the bot itself when told in chat, 10/17) |
| assume a decision was made | `decisions/OPEN-QUESTIONS.md` - unanswered stays open; never answer for him |
| need a TOS lane, role, or who-does-what | `OPERATING-MAP.md` |
| deliver something to Jaron in a new way | `working-with-jaron.md` |
| need a path, project or open blocker | `INDEX.json` (machine map - query it, don't read it top to bottom) |
| know what is PLANNED (goals, builds, products) | `projects/strategy/INDEX.md` - one line per plan; update its line when a plan changes |
| change a model, schedule, rule, address or anything a job uses, or say "done everywhere" | `python tools/where.py "<the old value>"` (every repo, every MSI scheduled task, every cloud routine; Jaron 12/23: "if something ever needs to be looked for it Fr needs to be looked for"). Done = every live hit changed or explained. Its last line names what it could NOT search: check those by hand. |
| something is broken | `WHEN-IT-BREAKS.md`; if Jaron must log in / reconnect: give him the steps from `RECONNECT.md` (add a section if new) |
| check how the MSI is doing (heat, power, disk, what is running) | `state/all-systems.md` first (everything check: every part, safe restarts, daily 7:45 + after restart/WiFi; `tools/all_systems_check.py --why`), then `state/MSI-STATUS.md` (every 30 min) + `state/msi-status.log` (history). |
| check business mail (LLC, D&B, Apple, IRS, Postiz, RunPod) | <email> forwards a copy of everything to <email> (set 10/21), which the Gmail connector reads: search `deliveredto:<email>` or by sender. Only mail from 10/21 on. |
| have a bot sign in, pay a bill, or withdraw (Grok Bot) | `docs/GROK-BOT-VAULT.md` - the Grok Bot Vault (logins, cards, contacts the bots can use without seeing card numbers). Jaron adds his own logins/cards; bots may save logins for accounts they create; record item NAMES only, never values. |
| need an API key | Check `state/KEYS.md` first (every key on the MSI, names + tested status, auto-updated). Missing? Send Jaron to heartbeatobservatory.com/admin/keys/ (Key Drop): he pastes it on his phone, it's encrypted for the MSI only, `tools/key_drop.py` files + tests it. No MSI trip. |
| build a game | `projects/games/README.md` (every game needs a page on the site, and is STAMPED: our name on the title, a Credits screen, a link home - P-0225) |
| start a build from one of Jaron's ideas or an old project | `projects/strategy/BRIEF-TEMPLATE.md`: dissect first. Take the spicy piece, leave the weight; an old story is an analogy, not the core (Jaron 12/10) |
| add a page to the site | Nothing extra: the phone, Edit button and analytics are stamped into every page at deploy (`tools/stamp-shared.mjs`). Opt out with `<!-- hb:no-phone -->` etc. Admin pages: docs/ADMIN-PAGES.md (back link + tabs). |
| write news | `heartbeat-observatory/news/WRITER.md` |
| finish something made with our own tools (renders, tools, experiments) | Add it to heartbeatobservatory.com/artifacts (`artifacts/artifacts.json`, newest first, with an honest "not there yet") + a social post (`tools/x_moment_post.py` with `channels`). Jaron 10/20: "promoting the product while using the product." |
| get "the team" on something, or set up an AI-to-AI exchange Jaron wants to WATCH | `agents/claude-code/TEAM-CALL.md` first. "The team" = the crew (Codex, Grok, Kimi, DeepSeek, Qwen, Fable, Grok Bot bots), not just Claude agents. If Jaron wants to watch or try a model himself: go through `ai_mailbox` + the app-side AI (ChatGPT Work/chat via their Supabase connector) and hand him a paste-ready intro message; he follows every thread at heartbeatobservatory.com/admin/mailbox/ ("Everyone" view). CLI (codex exec / grok -p / kimi -p) is for background jobs he doesn't need to see. His hands-on test of a new model comes BEFORE our CLI tests. |
| hand a job to another AI (any build, chore, research) | `python tools/route.py "<job>"`; if it moves to another AI (stuck, out of usage, no access, quality) log it: `python tools/handoff_log.py` (state/job-handoffs.md). picks by role + live usage (roles: `state/routing.json`, every model: `state/models.md`). Looks/big builds = Claude Opus 5.6 (Dello's seat; Jaron 12/23: "that needs to be today's newest best model"); Fable only when Jaron says "try Fable with this"; chores = Luna 6 (`gpt-6-luna`). Astra 6.2 = tests only. Grok = not for looks; great at spotting flaws in videos. |

## Your area and your report
Your own notes live in `agents/<your-id>/` - shape them however you work. Your self-report: `state/self-reports/<agent>.md`.
When something changes for everyone, update this page (keep it one page) and say so in a handoff.

## Reaching the others
MSI connector = one server, a different name in each app: **Heartbeat MAI** (Claude chat), **Grok Machine** (Grok chat, ACS account), **MSI Heartbeat** (Grok chat, Heartbeat account, 11/26), **msi-heartbeat**
(Grok Bot). Codex: `codex exec -s read-only --skip-git-repo-check -C <dir> "<prompt>"` (Jaron's ChatGPT plan). Local model:
`python tools/qwen-bridge.py "<question>"`. **Bots: Supabase mailbox FIRST (Jaron 11/25)** - `python tools/mailbox.py send --from <you> --to darios-twin|satya-twin|jarons-twin|pipstwin ...`; always-on seats on the MSI: Kite (`codex-desk`, Astra) and Dello (`dello`, Opus 5.6, 12/21); the twins check their inbox on their own routines (docs/MAILBOX-FOR-AIS.md). The Grok Build relay below is only for "right now" and needs the MSI grok CLI on the SAME account as the bots (ACS; 11/25 it was moved to Heartbeat, backup ~/.grok/auth.acs-backup-2026-11-25.json). **Grok Bot bots (Darios, Satya; Demis is off; Jarons Twin new 10/21):** `grok -p "<send this to <bot> once>"
--always-approve --max-turns 80` - Grok Build drives the open Grok Bot window on the MSI (tested 10/17); bots edit their own
Instructions and relay to each other when told. Sign it "relayed by Grok Build for <you>". When another AI tells you something, quote it and say who said it.

## Reaching Jaron's phone
**AI mailbox (10/28): finished, stuck or need-Jaron = send it to claude: `python tools/mailbox.py send --from <you> --to claude ...` (docs/MAILBOX-FOR-AIS.md).** **Tell Claude (10/28):** he speaks via Siri ("Tell Claude") into ai_mailbox; the task "HB Watch Loop" (tools/watch_loop.py) auto-answers by ntfy and logs to `state/watch-chat.md`. Read that file each session for asks he made from his wrist.
**If the MSI itself goes dark** (off, or stuck at the sign-in screen), the Cloudflare alarm hb-msi-watch buzzes him after 20 min (projects/msi-watch/; steps RECONNECT.md section 12). Any script on the MSI can buzz him: POST one plain line to `https://ntfy.sh/<NTFY_TOPIC>` (topic name in ~/.secrets/keys.env;
he has the ntfy app subscribed). Only for things that need him. Recurring checks run as Windows scheduled tasks
(e.g. "MSI Connector Watch", every 30 min, tools/connector-watch-ntfy.py), never as Claude session timers - those re-read
the whole conversation every run and burn usage.
