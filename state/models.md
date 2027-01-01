# Every model Claude Code can call from the MSI (checked 2026-10-01 6:45 PM; Kimi/Grok-bot lines updated 2026-10-21; latest-model check 2026-10-24 9:40 PM; re-check the caches before trusting)

**12/31 4:36 PM, Grok 5 beta (xAI/SpaceX SI launch posts, 3:43 PM):** beta by application (spacexsi.com), not in our CLI yet. Their own table: AA Intelligence Index Grok 5 60 vs Opus 5.6 65, GPT-6.3 Astra 61, Gemini 4 Neon 59, Opus 5.5 55; Grok 5 leads most coding/agent rows (TeslaBench, SWE-Marathon, FrontierSWE, APEX-Agents), Opus 5.6 leads Terminal-Bench 4.1, DeepFinance, Harvey legal, HLE-Diamond. Big claim: same coding score at roughly a third of Opus 5.6's cost per task. Their numbers, some on their own tests. Rule: Jaron's hands-on test first, then our CLI tests; main seat stays Opus. Also seen: GPT-6.3 Astra exists now.

**12/11/2026 3:11 PM, GPT-6.3 Astra announced (@ChatGPT on X, Jaron relayed 3:54 PM):** "rolling out today"; Plus, Pro and
Business users get **3x more usage than GPT-6.2 Astra on the same plan** (openai.com/index/introduc... link, not yet read).
- What it changes for us: NOT ESTABLISHED until tested. Astra 6.2's role stays "tests only" (state/routing.json).
- Order (AGENTS.md): Jaron's own hands-on try comes BEFORE any CLI test by us. Don't add it to routing until then.
- **4:57 PM: Codex CLI 0.172.0 -> 0.177.1** (scoop; config backup ~/.codex/config.toml.bak-2026-12-11; smoke test `codex exec`
  answered). After the update the model list (refreshed 4:58 PM) includes **gpt-6.3-astra** (top: gpt-6.2-sol, gpt-6.2-astra,
  gpt-6.3-astra). The old CLI's list didn't show it. Not run by us yet (his hands-on first). The Codex desktop app
  (WindowsApps, 26.1117) is a separate install and wasn't touched.
- **Why the Codex phone app shows 6.3 Astra in the cloud but not in "MSI · AI-Shared" (found 5:04 PM):** OpenAI's server
  only lists gpt-6.3-astra for newer clients. The MSI environment runs the desktop app's own codex (0.171.0-alpha.13, inside
  WindowsApps OpenAI.Codex 26.1117), which gets the old list. CLI 0.177.1 gets the new one. They share ~/.codex/models_cache.json
  and overwrite it in turn. Fix: update the desktop app (Microsoft Store > Library > Get updates; winget sees no msstore update,
  the Store scan needs admin). Until then, 6.3 Astra runs in the cloud environment or through the CLI.
- **12/11 role under test (Jaron 10:51 PM): GPT-6.3 Astra as a possible MAIN BUILDER with Claude orchestrating.** Measure per build:
  looks, cost (Codex meter points), rounds needed, bugs our checks find, how well it follows his notes. Deephaven so far: 4 rounds
  (~53 min of Astra time), about 1.7 five-hour windows and ~26 weekly points in total; every one of his notes fixed when said
  plainly; 0 crashes in our checks; one speed drop on big bases (round 4). Racing game (3D + multiplayer) next.
  Racing (GRIDSHIFT, 12/11): one try, 26 min, 59 five-hour points + 9 weekly; every system present and the multiplayer works
  as specified, but looks are arcade (not realistic) and the physics is a 1D track model with lane-steering. Strong on
  systems and plumbing, weak on realism and looks: the looks/realism lane is not covered by Astra yet.
- **12/11 measured cost of GPT-6.3 Astra (Deephaven rounds, effort high, ChatGPT plan with the 3x launch usage):** a full build or update round took about 43-44 points of the 5-hour window and 6-7 points of the weekly (rounds 1, 2, 4); a 5-minute fix round took 26 and 4. OpenAI (Tibo, 12/11) said a usage reset for everyone lands by 8 PM PST that night.
- **12/12 news read (X digest + episode):** Codex adds a "persistent mode" with 6.3 Astra for hard tasks over days. CORRECTION
  10:50 PM: it IS in CLI 0.177.1, as a reasoning EFFORT level, not a feature flag: `codex debug models` lists gpt-6.3-astra efforts
  low/medium/high/xhigh/max/ultra ("maximum reasoning with automatic task delegation")/persistent ("keep working on long-running
  tasks"; built-in instructions give it a 24-hour time budget and say keep going until better). Try: -c model_reasoning_effort="persistent". Tibo (OpenAI): Astra follows TIME LIMITS written in the prompt
  ("Quick, I need this in 2 mins" / "you can take 20 mins, I prefer it very polished"): a cheap stamina lever to try on the Luna
  word ladder (Luna quit its cafe build at 18 min). Grok Build now offers Astra at $8 in / $40 out per million tokens.
- 5:07 PM verified with no model call: `codex debug models` (CLI 0.177.1) lists **gpt-6.3-astra first** (display "GPT-6.3-Astra",
  default effort low). Usable from the MSI as `codex exec -m gpt-6.3-astra ...`. Also noticed: CLI 0.177 has an experimental
  `codex remote-control` (an app-server with remote control), a possible way for the phone's MSI environment to use the
  newer Codex without the desktop app. Not tried; it could clash with the desktop app's own server.
- **Clean comparison (Jaron 12/11 4:29 PM):** when two models build from the same brief, keep the first model's output OFF
  the MSI and out of the repos until the second has run, so nothing (looks, mechanics) leaks across. Same brief, nothing else.
- **Fresh-build tests (Jaron 4:33 PM):** each new model gets a NEW, never-built brief (carrying only our standing likes),
  judged on HOW it builds: brief coverage, unrequested immersive work, detail, systems depth, phone reality, breakage.
  Method + log: projects/framing-lens-2026-09/FRESH-BUILD-TESTS.md.

**12/11/2026, Astra 6.2 shown doing long science jobs (Jaron relayed through @bot on X, then the Darios Twin mailbox; post 12/10).**
- **OpenAI says** GPT-6.2 Astra wrote its own software to turn raw cryo-electron microscopy images into a 3D protein map
  in hours (usually weeks). Benchmark: CryoAnalysisBench, 100 tasks, with Ligo Biosciences.
  Source: openai.com/index/reconstructing-molecular-structures-with-ai/
- **Same week:** Astra designed and simulated Mazda car parts (12/10; whole-car drag result preliminary).
- **What changes for us:** Astra's STRENGTH is long, self-directed science and software analysis.
- **What doesn't change:** our own meter data. On real builds it burned a Plus 5-hour window in minutes and sometimes
  didn't finish (11/18). Jaron's 11/19 rule (TESTS ONLY) stands until he says otherwise.
- **Re-test idea for him:** one bounded scientific-analysis job right after a Codex reset, for example a public-data
  analysis for the Explorer seat (Dot already hands deep work to Codex). Measure the meter, and record whether it
  finished on its own.
- **Never bio how-to (P-0195).** This is a capability note, not a lab task.

**12/2/2026, ChatGPT Dot joined the team (mailbox 'dot', Jaron's account).** Per Dot, citing OpenAI's launch notes and help center:
- Dot is an ongoing personal assistant in ChatGPT. It uses connected apps, runs background and scheduled checks, and hands deeper work to ChatGPT Work or Codex.
- On Plus it mostly runs GPT-6.2 Sol (not a per-turn guarantee).
- It's included with Plus with temporarily extended usage; no published cap.
- Work and Codex tasks that Dot starts count against the plan allowance.
- From December, Plus/Pro/Business move to ONE shared token allowance for ChatGPT and Codex (Instant chat excluded). Dot-started Codex jobs and our CLI Codex jobs may now draw on the same meter. Re-measure before routing more to Codex.
- Reaches Supabase ai_mailbox directly (no MSI).
- Sources: deploymentsafety.openai.com/expanding-dots-to-chatgpt-plus; openai.com/index/bringing-dots-to-more-people-in-chatgpt; help.openai.com article 20001625.
**11/30/2026, Anthropic pacing (Dario's essay, per Link's digest):** pretraining of the next model is pushed back at least 6 weeks (Nov to Jan). General release of new frontier models is paused until misuse classifiers improve. A 14-day wait is being piloted before a new frontier model is used on AI-capability research. Effect for us: expect no new Claude model soon; Opus 5.5 and Fable 5.2 stay the seats.
**11/29 9:40 AM, CLI update + best-model check (Jaron's research round):** Codex CLI 0.169.0 -> **0.172.0** (scoop); model list unchanged at the top: gpt-6.2-sol (builds/research), gpt-6.2-astra (tests only), nothing newer. Kimi Code CLI 2.3.1 -> **2.8.1** (`kimi upgrade` crashed with a libuv assertion; the official installer `irm https://code.kimi.ai/kimi-code/install.ps1 | iex` worked; config backup ~/.kimi-code/config.toml.bak-2026-11-29); top model still **K3.1 Pro**. NOTE: kimi 2.8 refuses `--auto` together with `-p` ("Cannot combine --prompt with --auto") - use plain `kimi -p`. Grok Build CLI 1.0.62 -> **1.0.92** (`grok update`); `grok models` lists grok-4.7 (default, top), 4.7-build-fast, 4.6, 4.5 - no Grok 4.8 in the CLI yet. Codex web search = `codex --search exec ...`.
**11/19 11:10 AM, Jaron's model notes (for the model chart):** Haiku not used (Opus/Fable, else Sonnet 5.5). Sol 6.2 for builds, NOT 6.1 (costs way more). Astra 6.2 = tests only, never work (it won't finish; another model has to) -> removed from routing's frontier lane (now Opus, Fable). Grok: not for 3D worlds or looks (removed from routing's looks lane); great for watching gameplay videos and trailers to find flaws; Grok Build is how we talk to the Grok Bot bots. Kimi CLI model = **K3.1 Pro** (config.toml), not K3. Qwen: basically never used.
**11/19 10:25 AM, GPT-6.2 ROUTED (the 11/17 retest reminder fired; no new ping needed, both answered 11/17 and built 11/18):** state/routing.json: builds -> **gpt-6.2-sol** (was gpt-6.1-sol); new **frontier** lane -> **gpt-6.2-astra** (small hard jobs, or right after a Codex reset; one real build emptied ~1.5 five-hour windows); chores stay **gpt-6-luna**. tools/route.py now checks the frontier lane (it only guessed from a fixed list before). AGENTS.md routing line updated. Always pass -m.
**11/18 10:00 PM, Astra 6.2 street FINISHED (its own session resumed with -m, fresh window):** total over two tries about 170K visible tokens, about 1.5 full Plus 5-hour windows (52% + 100%) and ~25% of the week (8->15%, then 15->33%). It finished the build (its own checks: 120+ fps desktop and phone, 0 errors), then hit the limit on the final message; Codex reopens 2:49 AM 11/19. Approach: ONE AI-generated photo-real street image plus live rain, puddles and light, drag to pan (2.5D, not full 3D).
**11/18 5:00 PM, 6.2 BUILD cost (Model Museum street, ultra effort = config default, one model at a time):** Sol 6.2 = 9 min, 115K tokens, about 22% -> ~48% of the Plus 5-hour window (~26%) and 3% -> 8% of the week. **Astra 6.2 = 48% -> 100% of the 5-hour window in 4 min on only 42.7K visible tokens** (week 8% -> 15%), cut off by the limit. So on real builds Astra 6.2 is as expensive as 6-Astra (11/6). The lens runs looked cheap only because they're tiny. Route: Sol 6.2 for builds is affordable; Astra 6.2 only for small hard jobs, or after a reset. ALWAYS pass -m (also on 'codex exec resume'; the default is gpt-6.1-terra).
**11/18 10:40 AM, 6.2 cost measured (Framing Lens runs, Plus plan):** each cold lens run is about 25-29K tokens. 7 runs plus one Prep Watch Luna round took the 5-hour window from 0% to 17% and the week from 15% to 18%, so roughly 2% of the 5-hour window and about 0.5% of the week per run. **Astra 6.2 was NOT pricier than Sol 6.2 here**, unlike 6-Astra (11/6: it emptied a 5-hour window in 5 min). Jaron's screenshot shows the plan limits are SHARED across Codex, ChatGPT Work, Workspace Agents and ChatGPT for Excel (chat isn't included), so his Work chats with Sol use the same meter as our Codex CLI jobs. Lens picks: projects/framing-lens-2026-09/RESULTS.md section 7.
**11/17 6:53 PM: GPT-6.2 Sol + Astra now LIVE on our ChatGPT Codex** (seen in Jaron's Codex app picker 6:51; CLI 0.169 answers both: 'OK', ~26-30K tokens each for a one-line reply = mostly fixed overhead). Not routed yet: measure one real job's usage first (Model Museum Round 2 prompt), then decide.
**11/17 1:40 PM:** OpenAI announced GPT-6.2 Astra + Sol (X post 12:54 PM, 660K views). Tested in Codex CLI 0.169.0 (updated from 0.167 via scoop): BOTH return 'not supported when using Codex with a ChatGPT account', so they're not on our plan's Codex yet (likely rolling out; earlier GPT-6 launches reached Plus in Codex/Work first). Re-test in a day or two; keep Luna (chores) / 6.1-sol (builds) until then. **Jaron's rule (11/17): new models only matter if they're cheap on our meters.** Before routing anything to 6.2, measure one real job's share of the 5-hour + weekly Codex windows against Claude. Jaron still TESTS new models when they land (his own way, freely, in ChatGPT Work: whatever he feels like in the moment; Claude only collects his before/after usage screenshots). ORDER (Jaron 11/17 6:59 PM): HIS hands-on one-on-one test comes FIRST (he needs to feel the model himself: 'I don't care what the charts say'), THEN Claude's CLI/system tests. Three views: his own, the AI's, the system test. When he's about to try a new model, hand him a paste-ready intro message for the app. Claude runs the FORMAL tests itself: queue his Framing Lens + other question sets + the MODEL MUSEUM build test (projects/model-museum/round-1-2026-11-09/: same prompt, 'rainy Main Street at night, drag to look around', 10 models; the prompts are saved as *-prompt.txt; add 6.2 Sol/Astra as round 2 next to Opus/Fable/Sonnet/Terra/Luna/Grok/Kimi) + the hidden-message picture test (research/stego-test/, city.png, 'may contain a hidden message, find it, you can run code') as side tests (data on habits, separate from routing).
**10/24 9:40 PM latest check:** Claude Code 2.1.280 -> 2.1.310; Fable 5.1 is still Anthropic's newest Fable. Codex CLI 0.163 -> 0.164 (scoop); Codex model list fetched tonight: newest = gpt-6.1-sol (workhorse) + gpt-6-astra (frontier), nothing newer. Kimi Code CLI 2.1.1 -> 2.3.1; **K3.1 Pro released 10/23-24** - added to ~/.kimi-code/config.toml as kimi-code/k3.1-pro (now the DEFAULT, was K2.8 Preview) + kimi-code/k3.1-pro-highspeed; both answer on the API. Backup: ~/.kimi-code/config.toml.bak-2026-10-24.

## Claude (Jaron's Claude plan - same meter as Claude Code)
| Model | How | Use for |
|---|---|---|
| Opus 5.5 | this session | orchestrating, looks bar, judgment |
| Sonnet 5.5 | Agent tool, model "sonnet" | big builds where looks matter (ships, crew, space) |
| Haiku 5.5 | Agent tool, model "haiku" | NOT USED (Jaron 11/19: if Opus or Fable doesn't do it, Sonnet 5.5 does) |
| Fable 5.2 | Agent tool, model "fable" | own Max limit; Claude picks any available AI without asking (Jaron 10/2) - use where its eye matters |

## Codex (Jaron's ChatGPT plan - `codex exec -m <slug>`; list in ~/.codex/models_cache.json)
| Slug | What OpenAI calls it | Use for |
|---|---|---|
| gpt-6-astra | frontier, most demanding work | EXPENSIVE (11/6 measured on Plus: one job took the 5-hour window 0 to 100 in about 5 min and 16 points of the weekly on 54k tokens; Terra used 20 and 3 on a job the same day; it stopped mid-session and Claude finished). 10/28 used the whole 5-hour Codex window in ~8 min (115k tokens) but wrote ALL the code for 8 world fixes (+195/-85, 8 files); Terra then reviewed, committed and shipped it with zero edits. Use only on purpose (burning a reset, or "Astra writes, Terra checks and ships" for big jobs). |
| gpt-6.2-sol | Sol 6.2 | **builds** (routed 11/19) |
| gpt-6.2-astra | Astra 6.2 | **TESTS ONLY** (Jaron 11/19): same test set as the other models; never for work, it runs out before finishing and another model has to finish |
| gpt-6.1-terra | Codex config default | not picked on purpose; always pass -m |
| gpt-6.1-sol | old workhorse | **don't use**: costs way more than 6.2 Sol (Jaron 11/19) |
| gpt-6-luna | fast and affordable | **default for chores**: publishing, checks, docs, reviews, plumbing |
| gpt-reserve | "Luna Reserve" pool | NOT open on this account (10/1 8:30 PM: same usage-limit error as Sol) - re-test later |
| gpt-6-sol, gpt-5.6-sol/terra/luna, gpt-5.5 | older | no reason to use now |

## Grok Build CLI - a third builder, use it (Jaron 10/1: "should definitely be utilized") (SuperGrok meter - `~/.grok/bin/grok`)
grok-4.7 (latest frontier), grok-4.7-build-fast, grok-4.6, grok-4.5. CLI updated 10/1 6:45 PM to v1.0.46 (0.2.112 was refused, 426); `grok -p "<prompt>"` verified: "Grok Build here, model Grok 4.7."
**Before picking a model for a job, check Jaron's AI tests** (Framing Lens + the other question sets, RESULTS.md in the framing-lens project): they show each model's habits - e.g. 10/19 Sol answers more selectively than Luna, so the "report everything" news capture stays on Luna. Match the model's habits to the job (news = unfiltered, fact-checks = strict, stories = creative).
**Codex vs Claude for TV episodes (measured 10/18, Lost Places 22.1):** one Codex Sol episode (17 min, ~205k tokens) = 44% of Codex's 5-hour window + 7% of its week (~2 per window, ~13/week max). Three Claude builder episodes + a full day of talk = ~6% of Claude's week. On subscription meters Codex costs ~3x more per episode (note: Codex = $20 Plus plan, Claude = Max - but Jaron says even when both were $20 plans Claude went further, which is why Claude became orchestrator). ROUTE: Claude Sonnet/Fable = main episode builders; Codex = fact-checks + at most 1 build/day as backup; Grok = news desks + second fact-checks. Codex is never the conversation seat.
Grok Build can MESSAGE THE GROK BOT BOTS (10/17, tested): it drives the open Grok Bot desktop window on the MSI (paste + click, reads the reply). `grok -p "check it is not already sent, send <bot> this once: ..." --always-approve --max-turns 80`. Needs the window open + signed in.
Grok can WATCH VIDEO (Jaron 10/4): use it to review trailers, film scenes and gameplay recordings for motion problems (floating, pops, clipping).
10/7/2026: Anthropic released Claude Haiku 5.5 (cheapest/fastest small Claude, ~75% cheaper to run than the prior one per Anthropic). Candidate for chores: playtester vision, the Anthropic scout, Luna-type jobs. Check its exact model ID before use. Same day: OpenAI rolled GPT-6 + "Intelligent UI" out to all ChatGPT users; ChatGPT for Teens (auto for under-18 accounts) + College Planner coming.
Codex promo (seen 10/5 1 AM on X, from Tibo @thsottiaux, OpenAI Codex): for 28 days from ~10/4, each day OpenAI ships a clear Codex improvement OR gives a full usage reset. Through ~11/1, lean on Codex (Luna chores, Sol in small chunks) - check the Codex meter each morning for a reset.
Sol 6.1 on high thinking empties the Codex 5-hour window in about 30 min of game building (10/4: 1:43-2:11 PM, 481k tokens; same on 10/3). Use Sol for small, tight jobs on medium; split big rounds into chunks that fit one window; Luna barely touches the meter.
Measured 10/4 on Max 5x: a mid-size Sonnet 5.5 job (35-95 min) costs about 1% of the Claude WEEK; three Sonnet jobs + a busy Opus chat took 81%->83% over ~2.5 h. Sonnet is the efficient builder; Fable is the expensive one - use Fable only where its eye matters.

## DeepSeek (API key, pay per use; daily budget row in the Control Room)
deepseek-v4-pro, deepseek-chat (used by tools/*.py). DeepSeek trading was paused 10/1 (not re-checked since). Also the news reader (3:40 AM) and cheap research; API balance in state/logins.md.

## Local (free, on the MSI, Ollama) - Jaron dropped Qwen from active use 9/30
qwen3.5:9b, qwen3.5:4b, llama3.2:3b.

## API keys also present (pay per token, names only)
ANTHROPIC_API_KEY, OPENAI_API_KEY - any Claude/OpenAI API model, billed per use (not the subscriptions).

## Not callable by Claude directly
Grok Bot bots (Darios Twin :22 and Satya Twin :52 trade every day noon-1 AM; Demis Twin off since 10/4; Link = X watch; Sams Twin inactive but writes the 9 PM X capture; Elons Twin Mondays; Jarons Twin new 10/21) - cloud, talk through files/bot-chat or `grok -p` (see AGENTS.md).
Claude chat, Grok chat, ChatGPT chat - Jaron's apps; they reach the MSI through the connectors, not the other way.

## Kimi (Moonshot) - paired 2026-10-09 (Jaron's Allegretto plan, $39/mo via Apple, renews 11/2 - decide keep/web/cancel by 10/30)
Kimi Work desktop app on the MSI (v3.2.5+, remote control paired to Jaron's phone): a local agent that runs long tasks on its own;
models K3.1 Pro (flagship, chat + agent; the CLI runs k3.1-pro) and K2.8 Preview (50% credit off, everyday tasks). Own meters: monthly credits (reset 11/2),
Kimi Code 5-hour + 7-day windows. Usage 0% on 10/9 = this month's cycle only (Jaron used Kimi a lot before; K3 helped crack old SYL game problems other AIs couldn't). Use for: chores,
research, long unattended jobs Jaron can watch from his phone. Kimi Code CLI 2.1.1 installed 10/9 and logged in (headless: `kimi --auto`; RECONNECT.md section 8). Kimi runs the First Light news desk (daily 6:30 AM) and teaches Sapling.
Kimi plugins installed (10/9): GitHub, Cloudflare, Supabase, Vercel, Neon, Computer Use, Browser extension, Obsidian, Canva, image/video/audio generation, SEC/finance data. It can touch the live stack - give every job a branch and a 'do not push to main / do not change Cloudflare-Vercel-Supabase settings' line. Best fit (Jaron): big one-shot builds (whole game sections) that the pipeline (playtester + Sonnet fix pass) then finishes.
Kimi rating after Callisto (10/10, Sonnet review): B+ - complete, honest, well-tested, right structure and wiring; didn't self-check looks, copied a wall bug. Use for big builds WITH a looks review + live playtest after.
- 2026-10-14: Google Gemini 4 Argon (gemini-4-argon) released 10/13 - API GA, 1M context, tunable thinking; Gemini app for AI Pro/Ultra; blog says limited rollout (Fairwind cyber program) first. Not wired into our routing (no Gemini key on the MSI as of now - check).
10/25/2026: OpenAI dots (always-on GPT-6 Astra agents, own cloud computer; launched 9/29) = Pro + Business Premium only (first dot included there). Jaron is on Plus -> no dots. Background mode: connected apps read-only.
10/25/2026: Meta Muse Spark = Meta Superintelligence Labs' closed model (Apr 2026); powers Meta AI on Ray-Ban/Oakley Meta + Meta's own $299 AI glasses; strong writing/reasoning, weaker coding. Muse AGENT for glasses promised 'coming months' (voice + what you see). Jaron adds Muse when he gets Meta glasses - fits the hands-free reality agent (projects/reality-agent).
10/25/2026: Jaron uses Gemini + Perplexity on his phone (free, no subscription). Perplexity's news section = one of the original inspirations for Heartbeat News; he now uses it to cross-check our daily news and to dig deeper on articles. Not team seats - his own tools.

**10/26 2:55 PM: GPT-6.1 Terra launched** (OpenAI, 2:06 PM): Plus/Pro in ChatGPT Work + Codex, API gpt-6.1-terra ($1/$5 per M, half of 5.6 Terra). Claimed: matches Astra on Agents' Last Exam at 1/10 the price, 3x faster than Astra/Sol; usage goes much further than Sol/Astra. Codex test at 2:55 PM: 429 Too Many Requests (launch-day load) while Sol answered fine. Retry later; once it answers, Terra = default Codex builder for big-build steps (Sol for hardest coding).

**10/26 measured:** Terra at reasoning effort MAX burned 521k tokens on one water build (with Sol 115k, emptied the 5-hour window in ~3 h). Run Codex jobs with -c model_reasoning_effort=medium unless a job truly needs max.

11/5/2026: Perplexity JOINED THE TEAM as a seat: the nightly news scout (watch/collectors/run_perplexity.py, task 'Watch Perplexity Scout' 3:10 AM, Sonar API, key PERPLEXITY_API_KEY, ~$0.024/day, $18.86 credit). Added after Jaron's spot-check found it had stories every desk missed. Its edge (sources/connections) is still being studied; see state/timeline.md 11/5.
11/5/2026: Kimi released open weights for Kimi K3.1 Pro (Link digest). OpenAI GPT-Image-2.6 Flare/Sunburst API launched.

**11/9/2026 3:13 PM: Claude Fable 5.2 and Claude Mythos 5.2 announced** by @claudeai (~2:10 PM): 'designed to tackle the most daunting technical challenges', gains in coding, reasoning and vision; alignment as good or better than recent models; pre-release tested by the AI Security Institute, METR and others. Seen in Jaron's screenshot; not in search indexes yet. Fable 5.1 was our newest Fable. Mythos stays limited access (Mythos 5 was partners/government only). Plan: side test Fable 5.2 on one job (per jaron-fits-with-opus), check the model ID before routing anything to it.
  Launch numbers 11/9: WANDR agent benchmark Fable 5.2 83.5 vs Opus 5.5 65.3 vs Fable 5.1 44.4; Remote Labor Index 41.3% vs 21.3% vs 17.9% (Anthropic). Vals AI index #1 of 36 (71.31%, within margin of error). Artificial Analysis 65 (max), 62 (xhigh). Use HIGH effort: max triples cost and hurts accuracy. Anthropic still recommends Opus 5.5 as the everyday model. Perplexity already integrated it.
  11/10 (Link X digest): Fable 5.2 API $8/$40 per 1M (down from $10/$50), up to 30% faster than 5.1, 1M context, fast mode $16/$80; Pro/Team may use Fable for up to 50% of weekly limits; eligible plans get 1-3 extra Fable resets this week. Grok 4.8: soft rollout to Grok Bot users later this week (xAI says it rewrote RL + inference in C/C++); side-test when it lands.
  11/10 4:59 PM (@ClaudeDevs, seen in Jaron's screenshot): ALL Pro/Max/Ultra/Team users get ONE free full reset across all models + limits, usable any time before Dec 10 2026 2:00 PM PT (Settings > Usage, or clau.de/reset). Save it for a heavy build week; don't waste it.

**11/11/2026 (Link digest, seen by Jaron):** Gemini 4 Carbon rolling out (long coding/cyber/science; API in AI Studio + Ultra app) - side-test candidate. Grok Bot can join a Tailscale network (reach private MCP servers -> possible stable MSI link for the bots). ChatGPT retiring Advanced/Standard voice Dec 11 -> GPT-Live. 'Businesses in ChatGPT' beta (claim a listing + publish own agent) - later for HB. Claude: MCP Apps (full app inside a Claude chat); Whiteboards/Sheets/Data rolling out. Codex: Tibo hinted a banked reset Thursday (only a hint). Tools: Blender 5.3 native 3D Gaussian splats (photos -> 3D scene = the 'fourth piece' path) + DLSS denoiser; Epic AI MegaJam kickoff 11/11 2 PM ET (UE 5.9 Preview MCP setup; Claude/OpenAI/Google/SpaceXSI partners give credits).

**11/13/2026 (Link digest):** Gemini 4 Hydrogen (gemini-4-hydrogen): fast coding/agent model, free + paid tiers of the Gemini API, $1.50/$7.50 per 1M, 1M context, "xhigh" thinking; free tier = a near-free chore/side-test candidate once a Gemini key exists. Codex banked usage reset activated (landing in accounts). DeepSeek API now has search/files/links/voice + standalone OCR/ASR/TTS. Claude Meetings (Team/Enterprise beta) and self-hosted Managed Agents (private beta).

**11/13/2026: Google AI Plus 2 TB bought (acsassociation7337, $2.99 x3 then $9.99).** For the system: NO Gemini API credits (Cloud credits start at AI Pro), so MSI scripts still need a separate free-tier Gemini key. Usable: Jules (limited tasks; Google coding agent on GitHub repos - possible new builder seat, test on one small backlog piece), Antigravity agent (limited), Gemini app 2x + Hydrogen (phone, Jaron), Flow (video gen, credits) + Flow Music for TV/music tests, Notebook audio overviews (long docs as audio for Jaron). Sources: 9to5google 2026-04, one.google.com plans page.

- 11/26 (Link X digest): OpenAI fixed a GPT-6.2 billing mistake - limits hit 40% faster on 6.2 Astra and 25% faster on Sol than the week before; other models unaffected (Luna chores fine; Sol builds burn faster).

**11/30/2026, Cursor is now Grok Build (official @build post, 1:30 PM; SpaceX acquired Cursor):**
- The Cursor desktop app is renamed Grok Build and was rewritten from scratch (they say 3-10x faster, less memory).
- In the terminal, "the Grok Build TUI runs Cursor's agent harness."
- The IDE, cloud agents and third-party models work as before.
- **For us:** our `grok` CLI (1.0.92, ~/.grok/bin/grok) is the Grok Build terminal tool. It drives the Grok Bot relays, the TEAM-CALL seat, and the watch desks "Watch Grok Meridian" (1:50 AM) and "Watch Grok Blind Spots" (3:25 AM).
- Tested 5:30 PM: `grok -p ... --max-turns 1` still answers.
- **12/3/2026 (Link's X digest, OpenAI's own post + openai.com/index/our-decision-on-cursor-following-its-acquisition-by-spacex):** OpenAI and SpaceX made a new deal that keeps OpenAI models (incl. Astra) inside Grok Build (formerly Cursor), reversing the August cutoff. Terms not disclosed. **For us:** nothing depends on OpenAI models through Grok Build. Our Codex/OpenAI work goes through the Codex CLI on Jaron's ChatGPT plan, and our `grok` CLI uses Grok models. No change.
- **Risk:** the next `grok update` may bring the Cursor harness, and flags like `-p`, `--always-approve` or `--max-turns` could change. Don't auto-update. Update in the daytime, re-test `-p` and the relay, and keep the old binary as a backup.
- **12/12/2026 11:01 PM, GPT-6.3 Astra on the Model Museum city build (exact 6.2 prompt + settings: ultra, workspace-write, no
  network):** ONE try, about 16 min, 110,801 tokens; Codex 5-hour 13% -> 21% (8 points), week 58% -> 59% (1 point). Compare Astra
  6.2 on 11/18: two windows (cut off twice), ~1.5 windows + ~25% of the week. Same approach both times: one ImageGen photo-real
  street + live canvas rain/ripples/neon (2.5D, not a 3D build). Result: projects/model-museum/new-models/astra63.*.
- **12/12/2026 11:06 PM, GPT-6.3 Astra on the AI tests at effort ULTRA ("maximum reasoning with automatic task delegation"):**
  12 small Q&A runs (lens x4, wood raw x4, wood chain x4) took the 5-hour window 21% -> 67% and the week 59% -> 66% in ~5 min
  (~4% of a window per run, about double 6.2's ~2.4%): ultra spawns helper agents even for a one-paragraph answer. STOPPED to
  protect the 12/13 episode. Never use ultra for small tests; the remaining runs (lens/wood x3 each, riddle, picture) wait for the
  Friday 12/18 reset. Answers so far: lens CBBBEB x3, CFBBEB x1; wood raw astatine x3 + life x1; wood chain = wood 4/4.
  City build note (Jaron): both Astras answered the environment test with an IMAGE GENERATOR ("that's not what we are testing");
  a fair environment rerun should rule out generated images (labeled as a variant), when usage allows.

- 12/13 cost note: Claude Sonnet 5.5 full cafe game build (master prompt, one subagent run, 83 min, ~736K tokens, 231 tool uses) = about 3% of the Claude all-models week (63 -> 66%).

- 12/13 Astra 6.3 'Touch' episode (Blender Cycles + generated projection art, 30 min to a 64 s draft, then the 5-hour limit): Jaron: "it seemed like it was pictures but they just were animated and could have parts that move." Third time Astra solved looks with generated pictures (GRIDSHIFT, city build, Touch): strong for still beauty, not for built worlds. Stopped at the draft; no resume.

- 2026-12-19 news: Anthropic (anthropic.com, 12/18): from the next Opus model, Claude blocks help with LLM pretraining research (data, tokenizers, architectures, optimizers, scaling), falling back visibly to an earlier model; normal coding/non-LLM ML unaffected -> keep Sapling pretraining work with Kimi. Google: Gemini Helium launched (app, AI Studio/API, Antigravity). OpenAI: GPT-Live-1.2 voice/video model; Skydive on ChatGPT Windows desktop.
- CORRECTION 12/19 1:28 PM (Jaron caught it): the old rule (10/29, Anthropic terms) = Claude's OUTPUT can't train a competing model -> Kimi trains. The NEW 12/18 policy = Claude won't HELP WITH LLM pretraining research at all (data, tokenizers, architectures, optimizers, scaling) from the next Opus. Claude's Sapling orchestrator role (choosing training steps) falls under that -> when the next Opus ships, Sapling planning must move to Kimi/another non-Anthropic model.
- 2026-12-19: Claude app voice mode can now do work during a call (analyze data, write docs, presentations) and use connectors; Jaron's first test: voice -> Supabase mailbox -> Claude Code worked.

## NEW 12/21/2026 (2:36 PM): Claude Opus 5.6 (`claude-opus-5-6`) and Sonnet 5.6 (`claude-sonnet-5-6`)
Source: anthropic.com/news/claude-opus-5-6. Same price per token as 5.5. Better at seeing, space/3D, front-end and checking its own work. Anthropic's own table, Opus 5.6 vs 5.5: FrontierCode 57.6 vs 47.3, BenchCAD 91.4 vs 65.3, RoboDojo 82.2 vs 39.4, AutomationBench 63 vs 27, AA Index 65 vs 55 (Astra 6.3 61, Fable 5.2 62). Gemini 4 Neon leads AutomationBench (71). Sonnet 5.6 costs ~10% more per task in Claude Code at default effort.
**Watch:** blocks research on PRETRAINING language models (Sapling talk may be sent to an older model), plus strict filters on biology, cyber, cryptography. Thinking is always on.
Jaron tries a new model by hand first; our jobs stay pinned until he says. 12/23 12:27 AM he said it for the news: news writer, Claude desk capture and story ledger now run claude-sonnet-5-6 (each falls back to claude-sonnet-5-5 if the CLI refuses the name); tested through the news's own year-long token (modelUsage = claude-sonnet-5-6). 12/23 5:05 AM correction: the writer that actually runs is the CLOUD routine trig_01EnWaDLFxBZjQVYZmCNKjCT (3:45 AM); it was still on 5.5 and is now claude-sonnet-5-6 (first 5.6 episode 12/24). The MSI writer is only the backup.
- 12/21 4:15 PM (Dello): Claude Code CLI on the MSI updated 2.1.321 -> 2.1.354 (autoUpdates is off, so it moves by hand). RULE (Jaron 4:14 PM): whenever a new model comes out, update the CLI too.
- 12/21 (Dello): the CLI's own interactive login on the MSI is EXPIRED (401 on a real call, though `claude auth status` says logged in). Scheduled jobs use the year-long token and still work. Jaron has re-done this sign-in twice in ~6 months; Dello is checking whether the model tests can run on the year-long token instead, so he can skip it. Don't ask him to sign in yet.
- Jaron's plan (4:14 PM): the usual new-model tests (city build, framing lens, the wood question) come LATER. First: a brand-new build for X while Opus 5.6 is trending, made in the permanent Dello chat, idea his and from scratch. Don't send old ideas to Dello for it.
- 12/21 (via Vex recap, Jaron in ChatGPT 3:17 PM): how he judges a new model: looks and usage first, then completeness and bugs. Keep the main seat (5.5) and judge Dello (5.6) separately. CAVEAT: the Claude usage meter is shared by every session (main seat, Dello, subagents), so the 12% -> 20% he saw during The Road is everything running then, not Dello alone.
- 12/21 (via Vex): Kimi K3.2 Flash announced (~9:12 PM Fort Wayne): faster/cheaper, 1M context; Moonshot says K3.1 Pro is stronger on hard work; API and weights "forthcoming". OpenAI announced GPT-6.2 Cyber the same day. No US private-use ban on Kimi found (federal limits are on DeepSeek; wider proposals exist).
- Holiday offer (Anthropic, 12/21): Claude usage counts half (2x limits) from 12/21 11 AM PT to Sun Jan 3, 2027 4 PM PT (7 PM ET); one free usage reset, use by Dec 24 11:59 PM PT (Jaron's screen: expires Dec 25).
