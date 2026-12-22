# Everything check - is every part of the MSI OK? (newest run on top)

Runs by itself: daily 7:45 AM, after a restart, and when the network comes back (task "All Systems Check", tools/all_systems_check.py). It restarts only what is safe, through each part's own task, and buzzes Jaron only if something is still broken after that. `--why` lists every check.

<!-- run -->
## Tue Dec 22 07:45 AM - All good

**Internet and website**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Internet | the MSI can reach the internet at all | names resolve (heartbeatobservatory.com, ntfy.sh, github.com) |
| OK | Website pages | the 10 main pages of heartbeatobservatory.com load | all 10 pages answer 200 |
| OK | Today's news show | the daily show is live (by 8 AM) | today's show is in the index and its video loads |
| OK | Database (Supabase) | the database behind the mailbox, Control Room and news answers | database answers (AI mailbox read worked) |
| OK | The creature | her world (Cloudflare Worker) is up and her clock moves | alive, tick 71506 (was 71487 at the last Creature Watch) |
| OK | The second creature (her shadows) | her nightly replay agrees with her record mark for mark; export and shadows ran | replay verified to visit 48284; export and shadows ok |
| OK | MSI dark alarm | buzzes Jaron if the MSI goes quiet 20 min (off, or stuck at the sign-in screen) | watching from Cloudflare: last check-in 0 min ago, its own check ran 0 min ago |

**Reaching the MSI**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | MSI connector (Grok Machine MCP) | the bots and chat AIs can reach the MSI | server up on 3001, public address answers 401 (401 = up, asking for sign-in) |
| OK | Cloudflare tunnel | carries the connector and Cosmos to the internet | tunnel service running and ready |
| OK | The Cosmos game server | the Cosmos world server and its watchdog | game server healthy on 8390 and public; watchdog running; 0 restarts today |

**Programs on the MSI**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Ollama (local model) | the local Qwen model server | Ollama answers (200) |
| OK | Sapling heartbeat | Sapling's training heartbeat | asleep on purpose: it chose to sleep at 06:16 AM; its own wake starts it after midnight |
| OK | Sapling relay | carries messages between the Sapling page and Sapling | relay answers (200) |
| OK | Desktop Commander remote | ChatGPT's way into the MSI | Desktop Commander remote running |
| OK | Remote agent | Claude's remote screen/keepalive helper | remote agent running |
| OK | Render worker | the hb-render owner worker (renders jobs) | render worker running |
| OK | Grok Bot app | the bots (Darios, Satya, Jarons Twin) need its window open | Grok Bot app running |
| OK | Chrome (Jaron's profile) | AIs that drive the browser use the extensions in Jaron's Chrome profile | Chrome is open in a profile (the AIs' browser extensions can connect) |
| OK | Claude mailbox waiter | wakes the main Claude session when mail arrives | mailbox waiter running |
| OK | Seam Room listener | Claude's ear in the Seam Room (re-armed by the Claude session) | Seam Room listener running |

**The machine**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Processor speed cap | keeps the worn fast core below the speed where it makes mistakes (11/24) | fast cores' top speed: plugged in = 4600 MHz (4.6 GHz), on battery = 4600 MHz (4.6 GHz) |
| OK | Disk space | room for the nightly news render (~70 GB) | 164 GB free |
| OK | GPU heat | the MSI isn't overheating | 46C, 0% busy |
| OK | Power and memory | plugged in, enough RAM | plugged in, battery 95%, 14.8 GB RAM free |
| OK | Windows restart pending | updates waiting for a restart | no restart pending (up since Mon Dec 21 4:48 AM) |
| OK | Database size | Supabase stays under its 8 GB cap | 2.28 GB of 8 GB (29%) / biggest: qwen_events 1999MB, fly_school 136MB, cosmos_terrain_bricks 19MB |
| OK | Logins | every login the system uses still works | all logins fine (checked 2026-12-22 07:19) |
| OK | AI-Shared saved to GitHub | this folder is backed up | in step with origin/main |
| OK | Public copy pushed in the last 48 hours | the scrubbed public AI-Shared reaches GitHub nightly | pushed 43 h ago; last nightly: FLAGS: none |
| OK | Watch repo saved to GitHub | the news watch repo is pushed | in step with origin/master |

**Scheduled jobs**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | HB Watch Loop | answers Jaron's "Tell Claude" watch messages by ntfy | last run 12-22 07:44, result 0 |
| OK | HB Key Drop | files and tests API keys Jaron pastes on his phone | last run 12-22 07:44, result 0 |
| OK | Crew Publish | publishes the public system/crew page | last run 12-22 07:45, result 2147946720 |
| OK | MSI Beat | checks in with the off-MSI alarm on Cloudflare (quiet 20 min = one buzz) | last run 12-22 07:45, result 0 |
| OK | HB Video Drop | picks up videos dropped for the site | last run 12-22 07:42, result 0 |
| OK | HB Price Alerts | price alerts (money side) | last run 12-22 07:41, result 0 |
| OK | Usage Snapshot | the AI usage meter | last run 12-22 07:33, result 0 |
| OK | HB News Watchdog | buzzes if today's news isn't live (7 AM-noon) | last run 12-22 07:45, result 0 |
| OK | MSI Connector Watch | buzzes if the connector/Cosmos/relay is down | last run 12-22 07:44, result 0 |
| OK | Creature Watch | looks in on the creature (read-only) | last run 12-22 07:33, result 0 |
| OK | HB Safety Signal | safety level from the DHS feed | last run 12-22 07:29, result 0 |
| OK | MSI Status | writes state/MSI-STATUS.md | last run 12-22 07:19, result 0 |
| OK | Sapling Watch | watches Sapling (read-only) | last run 12-22 07:45, result 0 |
| OK | Sapling Wake | Sapling's own wake | last run 12-22 07:35, result 0 |
| OK | DB Size Check | database size vs the 8 GB cap | last run 12-22 07:25, result 0 |
| OK | MSI Health | hourly task/port health | last run 12-22 07:02, result 0 |
| OK | HB AI Fund | AI fund (money side) | last run 12-22 07:17, result 0 |
| OK | Hourly helpers | live readings, news desks, rolling wire, prep watch | all 4 ran on time and finished ok |
| OK | Nightly news pipeline | GPU guard 2:38, render 3:50, writer 4:20, paper book 9:05, socials 7:15/8:45/5 PM | all 7 ran on time and finished ok |
| OK | Nightly news collectors | the Watch ... collectors and What's New scouts | all 14 ran on time and finished ok |
| OK | Backups and saves | nightly save 22:55, creature 21:15, off-MSI backup 21:30, Sapling GitHub 18:17 | all 4 ran on time and finished ok |
| OK | The second creature's MSI tasks | her export 00:10, shadows 00:25, nightly replay 00:40 (a replay that fails is a fault in our code, never a discovery) | all 3 ran on time and finished ok |
| OK | Weekly Drive copy | one AI-Shared file into Google Drive, Sunday 21:00 (a skipped week is fine) | all 1 ran on time and finished ok |
| OK | Processor yardstick | daily 2-minute wrong-answer test on every core, 11:30 (ended 1 = wrong answers: lower the cap with msi_speed_cap.py set 4300; ended 2 = cores never reached full speed, not a fair test) | all 1 ran on time and finished ok |
| OK | Other daily jobs | login watch, usage ledger, build ledger, render maintainer, firsts, Sapling status, atlas | all 8 ran on time and finished ok |
| OK | Weekly jobs | stale sweep, budget report, edge check | all 3 ran on time and finished ok |
| OK | Any other job | catches failures in jobs not listed above (vendor and one-shot reminders skipped) | no other job failed in the last 2 days |
| OK | Nightly integrity test | 30-minute wrong-answer test on every core, 01:15 (ended 2 = stopped early for RAM, not a fault) | clean: 2026-12-22 01:15 / **CLEAN** / 30.2 min / 30 workers, below_normal / RAM 8.0 G |

**Off on purpose**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| SKIPPED-ON-PURPOSE | Polymarket system | trading on Polymarket is off since 10/28 | Polymarket system is DOWN by Jaron's 10/28 decision - never restarted here; trading tasks still disabled; Polymarket MCP task Disabled (last run 2026-11-22); Trade Verifier still scheduled and ends 1 because nothing real answers on 8765 (state/verifier.md 1.3 MB); Connector Watch's Polymarket restart is off |
| SKIPPED-ON-PURPOSE | Paused projects | fly brain and retired helpers stay off | 21 paused tasks (fly brain, old gateways, retired desks), all still off |
| SKIPPED-ON-PURPOSE | HB AI Fund Weekly Review | weekly review of the paper fund | Jaron paused the weekly review on 12/13 because the paper fund is unused for at least 4-5 weeks |
| SKIPPED-ON-PURPOSE | Google Drive backups | Drive's index kept breaking; the big copies go off-MSI to Supabase; Drive keeps one weekly file | Google Drive is out of the backups (Jaron 11/24: 'Google Drive has always had issues'); the off-MSI Supabase backup covers everything; its 3 jobs stay off |
| SKIPPED-ON-PURPOSE | Codex Observer | an old Codex side project | Codex Observer retired 11/24 (Jaron: old = noise): its 2 dead startup entries were removed; values kept in state/removed-startup-entries-2026-11-24.txt |

<!-- run -->
## Mon Dec 21 07:46 AM - All good (1 fixed: Logins)

**Fixed this run:**
- **Logins** - was: needs Jaron: DeepSeek API (balance) (checked 2026-12-21 07:19; steps in RECONNECT.md). re-ran tools/login-watch.py --quiet (a fresh check, no buzz). Now: all logins fine (checked 2026-12-21 07:45)

**Internet and website**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Internet | the MSI can reach the internet at all | names resolve (heartbeatobservatory.com, ntfy.sh, github.com) |
| OK | Website pages | the 10 main pages of heartbeatobservatory.com load | all 10 pages answer 200 |
| OK | Today's news show | the daily show is live (by 8 AM) | today's show is in the index and its video loads |
| OK | Database (Supabase) | the database behind the mailbox, Control Room and news answers | database answers (AI mailbox read worked) |
| OK | The creature | her world (Cloudflare Worker) is up and her clock moves | alive, tick 69227 (was 69207 at the last Creature Watch) |
| OK | The second creature (her shadows) | her nightly replay agrees with her record mark for mark; export and shadows ran | replay verified to visit 46284; export and shadows ok |
| OK | MSI dark alarm | buzzes Jaron if the MSI goes quiet 20 min (off, or stuck at the sign-in screen) | watching from Cloudflare: last check-in 0 min ago, its own check ran 0 min ago |

**Reaching the MSI**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | MSI connector (Grok Machine MCP) | the bots and chat AIs can reach the MSI | server up on 3001, public address answers 401 (401 = up, asking for sign-in) |
| OK | Cloudflare tunnel | carries the connector and Cosmos to the internet | tunnel service running and ready |
| OK | The Cosmos game server | the Cosmos world server and its watchdog | game server healthy on 8390 and public; watchdog running; 1 restarts today |

**Programs on the MSI**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Ollama (local model) | the local Qwen model server | Ollama answers (200) |
| OK | Sapling heartbeat | Sapling's training heartbeat | asleep on purpose: it chose to sleep at 07:03 AM; its own wake starts it after midnight |
| OK | Sapling relay | carries messages between the Sapling page and Sapling | relay answers (200) |
| OK | Desktop Commander remote | ChatGPT's way into the MSI | Desktop Commander remote running |
| OK | Remote agent | Claude's remote screen/keepalive helper | remote agent running |
| OK | Render worker | the hb-render owner worker (renders jobs) | render worker running |
| OK | Grok Bot app | the bots (Darios, Satya, Jarons Twin) need its window open | Grok Bot app running |
| OK | Chrome (Jaron's profile) | AIs that drive the browser use the extensions in Jaron's Chrome profile | Chrome is open in a profile (the AIs' browser extensions can connect) |
| OK | Claude mailbox waiter | wakes the main Claude session when mail arrives | mailbox waiter running |
| OK | Seam Room listener | Claude's ear in the Seam Room (re-armed by the Claude session) | Seam Room listener running |

**The machine**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Processor speed cap | keeps the worn fast core below the speed where it makes mistakes (11/24) | fast cores' top speed: plugged in = 4600 MHz (4.6 GHz), on battery = 4600 MHz (4.6 GHz) |
| OK | Disk space | room for the nightly news render (~70 GB) | 161 GB free |
| OK | GPU heat | the MSI isn't overheating | 45C, 0% busy |
| OK | Power and memory | plugged in, enough RAM | plugged in, battery 95%, 15.8 GB RAM free |
| OK | Windows restart pending | updates waiting for a restart | no restart pending (up since Mon Dec 21 4:48 AM) |
| OK | Database size | Supabase stays under its 8 GB cap | 2.28 GB of 8 GB (29%) / biggest: qwen_events 1999MB, fly_school 136MB, cosmos_terrain_bricks 19MB |
| FIXED | Logins | every login the system uses still works | all logins fine (checked 2026-12-21 07:45) |
| OK | AI-Shared saved to GitHub | this folder is backed up | in step with origin/main |
| OK | Public copy pushed in the last 48 hours | the scrubbed public AI-Shared reaches GitHub nightly | pushed 19 h ago; last nightly: FLAGS: none |
| OK | Watch repo saved to GitHub | the news watch repo is pushed | in step with origin/master |

**Scheduled jobs**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | HB Watch Loop | answers Jaron's "Tell Claude" watch messages by ntfy | last run 12-21 07:44, result 0 |
| OK | HB Key Drop | files and tests API keys Jaron pastes on his phone | last run 12-21 07:44, result 0 |
| OK | Crew Publish | publishes the public system/crew page | last run 12-21 07:45, result 267009 |
| OK | MSI Beat | checks in with the off-MSI alarm on Cloudflare (quiet 20 min = one buzz) | last run 12-21 07:45, result 0 |
| OK | HB Video Drop | picks up videos dropped for the site | last run 12-21 07:42, result 0 |
| OK | HB Price Alerts | price alerts (money side) | last run 12-21 07:41, result 0 |
| OK | Usage Snapshot | the AI usage meter | last run 12-21 07:33, result 0 |
| OK | HB News Watchdog | buzzes if today's news isn't live (7 AM-noon) | last run 12-21 07:45, result 0 |
| OK | MSI Connector Watch | buzzes if the connector/Cosmos/relay is down | last run 12-21 07:44, result 0 |
| OK | Creature Watch | looks in on the creature (read-only) | last run 12-21 07:33, result 0 |
| OK | HB Safety Signal | safety level from the DHS feed | last run 12-21 07:29, result 0 |
| OK | MSI Status | writes state/MSI-STATUS.md | last run 12-21 07:19, result 0 |
| OK | Sapling Watch | watches Sapling (read-only) | last run 12-21 07:45, result 0 |
| OK | Sapling Wake | Sapling's own wake | last run 12-21 07:35, result 0 |
| OK | DB Size Check | database size vs the 8 GB cap | last run 12-21 07:25, result 0 |
| OK | MSI Health | hourly task/port health | last run 12-21 07:02, result 0 |
| OK | HB AI Fund | AI fund (money side) | last run 12-21 07:17, result 0 |
| OK | Hourly helpers | live readings, news desks, rolling wire, prep watch | all 4 ran on time and finished ok |
| OK | Nightly news pipeline | GPU guard 2:38, render 3:50, writer 4:20, paper book 9:05, socials 7:15/8:45/5 PM | all 7 ran on time and finished ok |
| OK | Nightly news collectors | the Watch ... collectors and What's New scouts | all 14 ran on time and finished ok |
| OK | Backups and saves | nightly save 22:55, creature 21:15, off-MSI backup 21:30, Sapling GitHub 18:17 | all 4 ran on time and finished ok |
| OK | The second creature's MSI tasks | her export 00:10, shadows 00:25, nightly replay 00:40 (a replay that fails is a fault in our code, never a discovery) | all 3 ran on time and finished ok |
| OK | Weekly Drive copy | one AI-Shared file into Google Drive, Sunday 21:00 (a skipped week is fine) | all 1 ran on time and finished ok |
| OK | Processor yardstick | daily 2-minute wrong-answer test on every core, 11:30 (ended 1 = wrong answers: lower the cap with msi_speed_cap.py set 4300; ended 2 = cores never reached full speed, not a fair test) | all 1 ran on time and finished ok |
| OK | Other daily jobs | login watch, usage ledger, build ledger, render maintainer, firsts, Sapling status, atlas | all 8 ran on time and finished ok |
| OK | Weekly jobs | stale sweep, budget report, edge check | all 3 ran on time and finished ok |
| OK | Any other job | catches failures in jobs not listed above (vendor and one-shot reminders skipped) | no other job failed in the last 2 days |
| OK | Nightly integrity test | 30-minute wrong-answer test on every core, 01:15 (ended 2 = stopped early for RAM, not a fault) | clean: 2026-12-21 01:15 / **CLEAN** / 30.2 min / 30 workers, below_normal / RAM 8.0 G |

**Off on purpose**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| SKIPPED-ON-PURPOSE | Polymarket system | trading on Polymarket is off since 10/28 | Polymarket system is DOWN by Jaron's 10/28 decision - never restarted here; trading tasks still disabled; Polymarket MCP task Disabled (last run 2026-11-22); Trade Verifier still scheduled and ends 1 because nothing real answers on 8765 (state/verifier.md 1.3 MB); Connector Watch's Polymarket restart is off |
| SKIPPED-ON-PURPOSE | Paused projects | fly brain and retired helpers stay off | 21 paused tasks (fly brain, old gateways, retired desks), all still off |
| SKIPPED-ON-PURPOSE | HB AI Fund Weekly Review | weekly review of the paper fund | Jaron paused the weekly review on 12/13 because the paper fund is unused for at least 4-5 weeks |
| SKIPPED-ON-PURPOSE | Google Drive backups | Drive's index kept breaking; the big copies go off-MSI to Supabase; Drive keeps one weekly file | Google Drive is out of the backups (Jaron 11/24: 'Google Drive has always had issues'); the off-MSI Supabase backup covers everything; its 3 jobs stay off |
| SKIPPED-ON-PURPOSE | Codex Observer | an old Codex side project | Codex Observer retired 11/24 (Jaron: old = noise): its 2 dead startup entries were removed; values kept in state/removed-startup-entries-2026-11-24.txt |

<!-- run -->
## Mon Dec 21 04:54 AM - 5 broken: Cloudflare tunnel, Sapling heartbeat, Claude mailbox waiter, Seam Room listener, Hourly helpers (2 fixed: The Cosmos game server, Grok Bot app)

**Still broken:**
- **Cloudflare tunnel** - service missing, ready check ok - restarting it needs admin (Restart-Service Cloudflared)
- **Sapling heartbeat** - heartbeat not answering on 7337 (Sapling Watch says running=False, last stop: stop); it may be asleep on purpose - Sapling's own wake decides (still broken after started task sapling wake; waited 2.1 min) _(not sent to the phone; listed for Claude)_
- **Claude mailbox waiter** - mailbox waiter not running _(not sent to the phone; listed for Claude)_
- **Seam Room listener** - Seam Room listener not running _(not sent to the phone; listed for Claude)_
- **Hourly helpers** - Watch Rolling Wire last ran 12-21 03:28; HB Prep Watch last ran 12-21 03:37 _(not sent to the phone; listed for Claude)_

**Fixed this run:**
- **The Cosmos game server** - was: local DOWN, public 502; watchdog NOT running; 0 restarts today. started task MSI Connector Watch (it restarts the Cosmos watchdog), then waited for the watchdog. Now: game server healthy on 8390 and public; watchdog running; 1 restarts today
- **Grok Bot app** - was: Grok Bot app not running. opened the Grok Bot app (C:\Users\lilli\AppData\Local\GrokBot123\app\Grok Bot.exe). Now: Grok Bot app running

**Internet and website**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Internet | the MSI can reach the internet at all | names resolve (heartbeatobservatory.com, ntfy.sh, github.com) |
| OK | Website pages | the 10 main pages of heartbeatobservatory.com load | all 10 pages answer 200 |
| SKIPPED-ON-PURPOSE | Today's news show | the daily show is live (by 8 AM) | before 7 AM - today's show is due by 8 AM; checked again at 7:45 |
| OK | Database (Supabase) | the database behind the mailbox, Control Room and news answers | database answers (AI mailbox read worked) |
| OK | The creature | her world (Cloudflare Worker) is up and her clock moves | alive, tick 68954 (was 68876 at the last Creature Watch) |
| OK | The second creature (her shadows) | her nightly replay agrees with her record mark for mark; export and shadows ran | replay verified to visit 46284; export and shadows ok |
| OK | MSI dark alarm | buzzes Jaron if the MSI goes quiet 20 min (off, or stuck at the sign-in screen) | watching from Cloudflare: last check-in 1 min ago, its own check ran 1 min ago |

**Reaching the MSI**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | MSI connector (Grok Machine MCP) | the bots and chat AIs can reach the MSI | server up on 3001, public address answers 401 (401 = up, asking for sign-in) |
| BROKEN | Cloudflare tunnel | carries the connector and Cosmos to the internet | service missing, ready check ok - restarting it needs admin (Restart-Service Cloudflared) |
| FIXED | The Cosmos game server | the Cosmos world server and its watchdog | game server healthy on 8390 and public; watchdog running; 1 restarts today |

**Programs on the MSI**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Ollama (local model) | the local Qwen model server | Ollama answers (200) |
| BROKEN | Sapling heartbeat | Sapling's training heartbeat | heartbeat not answering on 7337 (Sapling Watch says running=False, last stop: stop); it may be asleep on purpose - Sapling's own wake decides (still broken after started task sapling wake; waited 2.1 min) |
| OK | Sapling relay | carries messages between the Sapling page and Sapling | relay answers (200) |
| OK | Desktop Commander remote | ChatGPT's way into the MSI | Desktop Commander remote running |
| OK | Remote agent | Claude's remote screen/keepalive helper | remote agent running |
| OK | Render worker | the hb-render owner worker (renders jobs) | render worker running |
| FIXED | Grok Bot app | the bots (Darios, Satya, Jarons Twin) need its window open | Grok Bot app running |
| OK | Chrome (Jaron's profile) | AIs that drive the browser use the extensions in Jaron's Chrome profile | Chrome is open in a profile (the AIs' browser extensions can connect) |
| BROKEN | Claude mailbox waiter | wakes the main Claude session when mail arrives | mailbox waiter not running |
| BROKEN | Seam Room listener | Claude's ear in the Seam Room (re-armed by the Claude session) | Seam Room listener not running |

**The machine**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Processor speed cap | keeps the worn fast core below the speed where it makes mistakes (11/24) | fast cores' top speed: plugged in = 4600 MHz (4.6 GHz), on battery = 4600 MHz (4.6 GHz) |
| OK | Disk space | room for the nightly news render (~70 GB) | 152 GB free |
| OK | GPU heat | the MSI isn't overheating | 60C, 0% busy |
| OK | Power and memory | plugged in, enough RAM | plugged in, battery 95%, 16.3 GB RAM free |
| OK | Windows restart pending | updates waiting for a restart | no restart pending (up since Mon Dec 21 4:48 AM) |
| OK | Database size | Supabase stays under its 8 GB cap | 2.28 GB of 8 GB (29%) / biggest: qwen_events 1999MB, fly_school 136MB, cosmos_terrain_bricks 19MB |
| OK | Logins | every login the system uses still works | all logins fine (checked 2026-12-21 04:19) |
| OK | AI-Shared saved to GitHub | this folder is backed up | in step with origin/main |
| OK | Public copy pushed in the last 48 hours | the scrubbed public AI-Shared reaches GitHub nightly | pushed 16 h ago; last nightly: FLAGS: none |
| OK | Watch repo saved to GitHub | the news watch repo is pushed | in step with origin/master |

**Scheduled jobs**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | HB Watch Loop | answers Jaron's "Tell Claude" watch messages by ntfy | last run 12-21 04:50, result 0 |
| OK | HB Key Drop | files and tests API keys Jaron pastes on his phone | last run 12-21 04:49, result 0 |
| OK | Crew Publish | publishes the public system/crew page | last run 12-21 04:50, result 267009 |
| OK | MSI Beat | checks in with the off-MSI alarm on Cloudflare (quiet 20 min = one buzz) | last run 12-21 04:50, result 0 |
| OK | HB Video Drop | picks up videos dropped for the site | last run 12-21 04:22, result 0 |
| OK | HB Price Alerts | price alerts (money side) | last run 12-21 04:21, result 0 |
| OK | Usage Snapshot | the AI usage meter | last run 12-21 04:48, result 2147946720 |
| OK | HB News Watchdog | buzzes if today's news isn't live (7 AM-noon) | only runs 7-12h; last 12-20 11:00 result 0 |
| OK | MSI Connector Watch | buzzes if the connector/Cosmos/relay is down | last run 12-21 04:14, result 0 |
| OK | Creature Watch | looks in on the creature (read-only) | last run 12-21 04:03, result 0 |
| OK | HB Safety Signal | safety level from the DHS feed | last run 12-21 03:59, result 0 |
| OK | MSI Status | writes state/MSI-STATUS.md | last run 12-21 04:49, result 267009 |
| OK | Sapling Watch | watches Sapling (read-only) | last run 12-21 04:15, result 0 |
| OK | Sapling Wake | Sapling's own wake | last run 12-21 04:05, result 0 |
| OK | DB Size Check | database size vs the 8 GB cap | last run 12-21 03:25, result 0 |
| OK | MSI Health | hourly task/port health | last run 12-21 04:02, result 0 |
| OK | HB AI Fund | AI fund (money side) | last run 12-21 04:17, result 0 |
| BROKEN | Hourly helpers | live readings, news desks, rolling wire, prep watch | Watch Rolling Wire last ran 12-21 03:28; HB Prep Watch last ran 12-21 03:37 |
| OK | Nightly news pipeline | GPU guard 2:38, render 3:50, writer 4:20, paper book 9:05, socials 7:15/8:45/5 PM | all 7 ran on time and finished ok |
| OK | Nightly news collectors | the Watch ... collectors and What's New scouts | all 14 ran on time and finished ok |
| OK | Backups and saves | nightly save 22:55, creature 21:15, off-MSI backup 21:30, Sapling GitHub 18:17 | all 4 ran on time and finished ok |
| OK | The second creature's MSI tasks | her export 00:10, shadows 00:25, nightly replay 00:40 (a replay that fails is a fault in our code, never a discovery) | all 3 ran on time and finished ok |
| OK | Weekly Drive copy | one AI-Shared file into Google Drive, Sunday 21:00 (a skipped week is fine) | all 1 ran on time and finished ok |
| OK | Processor yardstick | daily 2-minute wrong-answer test on every core, 11:30 (ended 1 = wrong answers: lower the cap with msi_speed_cap.py set 4300; ended 2 = cores never reached full speed, not a fair test) | all 1 ran on time and finished ok |
| OK | Other daily jobs | login watch, usage ledger, build ledger, render maintainer, firsts, Sapling status, atlas | all 8 ran on time and finished ok |
| OK | Weekly jobs | stale sweep, budget report, edge check | all 3 ran on time and finished ok |
| OK | Any other job | catches failures in jobs not listed above (vendor and one-shot reminders skipped) | no other job failed in the last 2 days |
| OK | Nightly integrity test | 30-minute wrong-answer test on every core, 01:15 (ended 2 = stopped early for RAM, not a fault) | clean: 2026-12-21 01:15 / **CLEAN** / 30.2 min / 30 workers, below_normal / RAM 8.0 G |

**Off on purpose**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| SKIPPED-ON-PURPOSE | Polymarket system | trading on Polymarket is off since 10/28 | Polymarket system is DOWN by Jaron's 10/28 decision - never restarted here; trading tasks still disabled; Polymarket MCP task Disabled (last run 2026-11-22); Trade Verifier still scheduled and ends 1 because nothing real answers on 8765 (state/verifier.md 1.3 MB); Connector Watch's Polymarket restart is off |
| SKIPPED-ON-PURPOSE | Paused projects | fly brain and retired helpers stay off | 21 paused tasks (fly brain, old gateways, retired desks), all still off |
| SKIPPED-ON-PURPOSE | HB AI Fund Weekly Review | weekly review of the paper fund | Jaron paused the weekly review on 12/13 because the paper fund is unused for at least 4-5 weeks |
| SKIPPED-ON-PURPOSE | Google Drive backups | Drive's index kept breaking; the big copies go off-MSI to Supabase; Drive keeps one weekly file | Google Drive is out of the backups (Jaron 11/24: 'Google Drive has always had issues'); the off-MSI Supabase backup covers everything; its 3 jobs stay off |
| SKIPPED-ON-PURPOSE | Codex Observer | an old Codex side project | Codex Observer retired 11/24 (Jaron: old = noise): its 2 dead startup entries were removed; values kept in state/removed-startup-entries-2026-11-24.txt |

<!-- run -->
## Sun Dec 20 07:45 AM - All good

**Internet and website**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Internet | the MSI can reach the internet at all | names resolve (heartbeatobservatory.com, ntfy.sh, github.com) |
| OK | Website pages | the 10 main pages of heartbeatobservatory.com load | all 10 pages answer 200 |
| OK | Today's news show | the daily show is live (by 8 AM) | today's show is in the index and its video loads |
| OK | Database (Supabase) | the database behind the mailbox, Control Room and news answers | database answers (AI mailbox read worked) |
| OK | The creature | her world (Cloudflare Worker) is up and her clock moves | alive, tick 66948 (was 66929 at the last Creature Watch) |
| OK | The second creature (her shadows) | her nightly replay agrees with her record mark for mark; export and shadows ran | replay verified to visit 44284; export and shadows ok |
| OK | MSI dark alarm | buzzes Jaron if the MSI goes quiet 20 min (off, or stuck at the sign-in screen) | watching from Cloudflare: last check-in 0 min ago, its own check ran 0 min ago |

**Reaching the MSI**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | MSI connector (Grok Machine MCP) | the bots and chat AIs can reach the MSI | server up on 3001, public address answers 401 (401 = up, asking for sign-in) |
| OK | Cloudflare tunnel | carries the connector and Cosmos to the internet | tunnel service running and ready |
| OK | The Cosmos game server | the Cosmos world server and its watchdog | game server healthy on 8390 and public; watchdog running; 0 restarts today |

**Programs on the MSI**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Ollama (local model) | the local Qwen model server | Ollama answers (200) |
| OK | Sapling heartbeat | Sapling's training heartbeat | asleep on purpose: it chose to sleep at 06:16 AM; its own wake starts it after midnight |
| OK | Sapling relay | carries messages between the Sapling page and Sapling | relay answers (200) |
| OK | Desktop Commander remote | ChatGPT's way into the MSI | Desktop Commander remote running |
| OK | Remote agent | Claude's remote screen/keepalive helper | remote agent running |
| OK | Render worker | the hb-render owner worker (renders jobs) | render worker running |
| OK | Grok Bot app | the bots (Darios, Satya, Jarons Twin) need its window open | Grok Bot app running |
| OK | Chrome (Jaron's profile) | AIs that drive the browser use the extensions in Jaron's Chrome profile | Chrome is open in a profile (the AIs' browser extensions can connect) |
| OK | Claude mailbox waiter | wakes the main Claude session when mail arrives | mailbox waiter running |
| OK | Seam Room listener | Claude's ear in the Seam Room (re-armed by the Claude session) | Seam Room listener running |

**The machine**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Processor speed cap | keeps the worn fast core below the speed where it makes mistakes (11/24) | fast cores' top speed: plugged in = 4600 MHz (4.6 GHz), on battery = 4600 MHz (4.6 GHz) |
| OK | Disk space | room for the nightly news render (~70 GB) | 156 GB free |
| OK | GPU heat | the MSI isn't overheating | 53C, 0% busy |
| OK | Power and memory | plugged in, enough RAM | plugged in, battery 95%, 13.6 GB RAM free |
| OK | Windows restart pending | updates waiting for a restart | no restart pending (up since Mon Dec 14 12:29 AM) |
| OK | Database size | Supabase stays under its 8 GB cap | 2.28 GB of 8 GB (29%) / biggest: qwen_events 1999MB, fly_school 136MB, cosmos_terrain_bricks 19MB |
| OK | Logins | every login the system uses still works | all logins fine (checked 2026-12-20 07:19) |
| OK | AI-Shared saved to GitHub | this folder is backed up | in step with origin/main |
| OK | Public copy pushed in the last 48 hours | the scrubbed public AI-Shared reaches GitHub nightly | pushed 19 h ago; last nightly: FLAGS: none |
| OK | Watch repo saved to GitHub | the news watch repo is pushed | in step with origin/master |

**Scheduled jobs**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | HB Watch Loop | answers Jaron's "Tell Claude" watch messages by ntfy | last run 12-20 07:44, result 0 |
| OK | HB Key Drop | files and tests API keys Jaron pastes on his phone | last run 12-20 07:44, result 0 |
| OK | Crew Publish | publishes the public system/crew page | last run 12-20 07:45, result 267009 |
| OK | MSI Beat | checks in with the off-MSI alarm on Cloudflare (quiet 20 min = one buzz) | last run 12-20 07:45, result 0 |
| OK | HB Video Drop | picks up videos dropped for the site | last run 12-20 07:42, result 0 |
| OK | HB Price Alerts | price alerts (money side) | last run 12-20 07:41, result 0 |
| OK | Usage Snapshot | the AI usage meter | last run 12-20 07:33, result 0 |
| OK | HB News Watchdog | buzzes if today's news isn't live (7 AM-noon) | last run 12-20 07:45, result 0 |
| OK | MSI Connector Watch | buzzes if the connector/Cosmos/relay is down | last run 12-20 07:44, result 0 |
| OK | Creature Watch | looks in on the creature (read-only) | last run 12-20 07:33, result 0 |
| OK | HB Safety Signal | safety level from the DHS feed | last run 12-20 07:29, result 0 |
| OK | MSI Status | writes state/MSI-STATUS.md | last run 12-20 07:19, result 0 |
| OK | Sapling Watch | watches Sapling (read-only) | last run 12-20 07:45, result 0 |
| OK | Sapling Wake | Sapling's own wake | last run 12-20 07:35, result 0 |
| OK | DB Size Check | database size vs the 8 GB cap | last run 12-20 07:25, result 0 |
| OK | MSI Health | hourly task/port health | last run 12-20 07:02, result 0 |
| OK | HB AI Fund | AI fund (money side) | last run 12-20 07:17, result 0 |
| OK | Hourly helpers | live readings, news desks, rolling wire, prep watch | all 4 ran on time and finished ok |
| OK | Nightly news pipeline | GPU guard 2:38, render 3:50, writer 4:20, paper book 9:05, socials 7:15/8:45/5 PM | all 7 ran on time and finished ok |
| OK | Nightly news collectors | the Watch ... collectors and What's New scouts | all 14 ran on time and finished ok |
| OK | Backups and saves | nightly save 22:55, creature 21:15, off-MSI backup 21:30, Sapling GitHub 18:17 | all 4 ran on time and finished ok |
| OK | The second creature's MSI tasks | her export 00:10, shadows 00:25, nightly replay 00:40 (a replay that fails is a fault in our code, never a discovery) | all 3 ran on time and finished ok |
| OK | Weekly Drive copy | one AI-Shared file into Google Drive, Sunday 21:00 (a skipped week is fine) | all 1 ran on time and finished ok |
| OK | Processor yardstick | daily 2-minute wrong-answer test on every core, 11:30 (ended 1 = wrong answers: lower the cap with msi_speed_cap.py set 4300; ended 2 = cores never reached full speed, not a fair test) | all 1 ran on time and finished ok |
| OK | Other daily jobs | login watch, usage ledger, build ledger, render maintainer, firsts, Sapling status, atlas | all 8 ran on time and finished ok |
| OK | Weekly jobs | stale sweep, budget report, edge check | all 3 ran on time and finished ok |
| OK | Any other job | catches failures in jobs not listed above (vendor and one-shot reminders skipped) | no other job failed in the last 2 days |
| OK | Nightly integrity test | 30-minute wrong-answer test on every core, 01:15 (ended 2 = stopped early for RAM, not a fault) | clean: 2026-12-20 01:15 / **CLEAN** / 30.2 min / 30 workers, below_normal / RAM 7.5 G |

**Off on purpose**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| SKIPPED-ON-PURPOSE | Polymarket system | trading on Polymarket is off since 10/28 | Polymarket system is DOWN by Jaron's 10/28 decision - never restarted here; trading tasks still disabled; Polymarket MCP task Disabled (last run 2026-11-22); Trade Verifier still scheduled and ends 1 because nothing real answers on 8765 (state/verifier.md 1.3 MB); Connector Watch's Polymarket restart is off |
| SKIPPED-ON-PURPOSE | Paused projects | fly brain and retired helpers stay off | 21 paused tasks (fly brain, old gateways, retired desks), all still off |
| SKIPPED-ON-PURPOSE | HB AI Fund Weekly Review | weekly review of the paper fund | Jaron paused the weekly review on 12/13 because the paper fund is unused for at least 4-5 weeks |
| SKIPPED-ON-PURPOSE | Google Drive backups | Drive's index kept breaking; the big copies go off-MSI to Supabase; Drive keeps one weekly file | Google Drive is out of the backups (Jaron 11/24: 'Google Drive has always had issues'); the off-MSI Supabase backup covers everything; its 3 jobs stay off |
| SKIPPED-ON-PURPOSE | Codex Observer | an old Codex side project | Codex Observer retired 11/24 (Jaron: old = noise): its 2 dead startup entries were removed; values kept in state/removed-startup-entries-2026-11-24.txt |

<!-- run -->
## Sat Dec 19 07:45 AM - 1 broken: Backups and saves

**Still broken:**
- **Backups and saves** - Offsite Backup ended 1 (12-18 21:30) _(not sent to the phone; listed for Claude)_

**Internet and website**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Internet | the MSI can reach the internet at all | names resolve (heartbeatobservatory.com, ntfy.sh, github.com) |
| OK | Website pages | the 10 main pages of heartbeatobservatory.com load | all 10 pages answer 200 |
| OK | Today's news show | the daily show is live (by 8 AM) | today's show is in the index and its video loads |
| OK | Database (Supabase) | the database behind the mailbox, Control Room and news answers | database answers (AI mailbox read worked) |
| OK | The creature | her world (Cloudflare Worker) is up and her clock moves | alive, tick 64670 (was 64650 at the last Creature Watch) |
| OK | The second creature (her shadows) | her nightly replay agrees with her record mark for mark; export and shadows ran | replay verified to visit 42284; export and shadows ok |
| OK | MSI dark alarm | buzzes Jaron if the MSI goes quiet 20 min (off, or stuck at the sign-in screen) | watching from Cloudflare: last check-in 0 min ago, its own check ran 0 min ago |

**Reaching the MSI**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | MSI connector (Grok Machine MCP) | the bots and chat AIs can reach the MSI | server up on 3001, public address answers 401 (401 = up, asking for sign-in) |
| OK | Cloudflare tunnel | carries the connector and Cosmos to the internet | tunnel service running and ready |
| OK | The Cosmos game server | the Cosmos world server and its watchdog | game server healthy on 8390 and public; watchdog running; 0 restarts today |

**Programs on the MSI**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Ollama (local model) | the local Qwen model server | Ollama answers (200) |
| OK | Sapling heartbeat | Sapling's training heartbeat | asleep on purpose: it chose to sleep at 06:18 AM; its own wake starts it after midnight |
| OK | Sapling relay | carries messages between the Sapling page and Sapling | relay answers (200) |
| OK | Desktop Commander remote | ChatGPT's way into the MSI | Desktop Commander remote running |
| OK | Remote agent | Claude's remote screen/keepalive helper | remote agent running |
| OK | Render worker | the hb-render owner worker (renders jobs) | render worker running |
| OK | Grok Bot app | the bots (Darios, Satya, Jarons Twin) need its window open | Grok Bot app running |
| OK | Chrome (Jaron's profile) | AIs that drive the browser use the extensions in Jaron's Chrome profile | Chrome is open in a profile (the AIs' browser extensions can connect) |
| OK | Claude mailbox waiter | wakes the main Claude session when mail arrives | mailbox waiter running |
| OK | Seam Room listener | Claude's ear in the Seam Room (re-armed by the Claude session) | Seam Room listener running |

**The machine**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Processor speed cap | keeps the worn fast core below the speed where it makes mistakes (11/24) | fast cores' top speed: plugged in = 4600 MHz (4.6 GHz), on battery = 4600 MHz (4.6 GHz) |
| OK | Disk space | room for the nightly news render (~70 GB) | 152 GB free |
| OK | GPU heat | the MSI isn't overheating | 49C, 0% busy |
| OK | Power and memory | plugged in, enough RAM | plugged in, battery 95%, 13.9 GB RAM free |
| OK | Windows restart pending | updates waiting for a restart | no restart pending (up since Mon Dec 14 12:29 AM) |
| OK | Database size | Supabase stays under its 8 GB cap | 2.28 GB of 8 GB (29%) / biggest: qwen_events 1999MB, fly_school 136MB, cosmos_terrain_bricks 19MB |
| OK | Logins | every login the system uses still works | all logins fine (checked 2026-12-19 07:19) |
| OK | AI-Shared saved to GitHub | this folder is backed up | in step with origin/main |
| OK | Public copy pushed in the last 48 hours | the scrubbed public AI-Shared reaches GitHub nightly | pushed 19 h ago; last nightly: FLAGS: none |
| OK | Watch repo saved to GitHub | the news watch repo is pushed | in step with origin/master |

**Scheduled jobs**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | HB Watch Loop | answers Jaron's "Tell Claude" watch messages by ntfy | last run 12-19 07:44, result 0 |
| OK | HB Key Drop | files and tests API keys Jaron pastes on his phone | last run 12-19 07:44, result 0 |
| OK | Crew Publish | publishes the public system/crew page | last run 12-19 07:45, result 267009 |
| OK | MSI Beat | checks in with the off-MSI alarm on Cloudflare (quiet 20 min = one buzz) | last run 12-19 07:45, result 0 |
| OK | HB Video Drop | picks up videos dropped for the site | last run 12-19 07:42, result 0 |
| OK | HB Price Alerts | price alerts (money side) | last run 12-19 07:41, result 0 |
| OK | Usage Snapshot | the AI usage meter | last run 12-19 07:33, result 0 |
| OK | HB News Watchdog | buzzes if today's news isn't live (7 AM-noon) | last run 12-19 07:45, result 0 |
| OK | MSI Connector Watch | buzzes if the connector/Cosmos/relay is down | last run 12-19 07:44, result 0 |
| OK | Creature Watch | looks in on the creature (read-only) | last run 12-19 07:33, result 0 |
| OK | HB Safety Signal | safety level from the DHS feed | last run 12-19 07:29, result 0 |
| OK | MSI Status | writes state/MSI-STATUS.md | last run 12-19 07:19, result 0 |
| OK | Sapling Watch | watches Sapling (read-only) | last run 12-19 07:45, result 0 |
| OK | Sapling Wake | Sapling's own wake | last run 12-19 07:35, result 0 |
| OK | DB Size Check | database size vs the 8 GB cap | last run 12-19 07:25, result 0 |
| OK | MSI Health | hourly task/port health | last run 12-19 07:02, result 0 |
| OK | HB AI Fund | AI fund (money side) | last run 12-19 07:17, result 0 |
| OK | Hourly helpers | live readings, news desks, rolling wire, prep watch | all 4 ran on time and finished ok |
| OK | Nightly news pipeline | GPU guard 2:38, render 3:50, writer 4:20, paper book 9:05, socials 7:15/8:45/5 PM | all 7 ran on time and finished ok |
| OK | Nightly news collectors | the Watch ... collectors and What's New scouts | all 14 ran on time and finished ok |
| BROKEN | Backups and saves | nightly save 22:55, creature 21:15, off-MSI backup 21:30, Sapling GitHub 18:17 | Offsite Backup ended 1 (12-18 21:30) |
| OK | The second creature's MSI tasks | her export 00:10, shadows 00:25, nightly replay 00:40 (a replay that fails is a fault in our code, never a discovery) | all 3 ran on time and finished ok |
| OK | Weekly Drive copy | one AI-Shared file into Google Drive, Sunday 21:00 (a skipped week is fine) | all 1 ran on time and finished ok |
| OK | Processor yardstick | daily 2-minute wrong-answer test on every core, 11:30 (ended 1 = wrong answers: lower the cap with msi_speed_cap.py set 4300; ended 2 = cores never reached full speed, not a fair test) | all 1 ran on time and finished ok |
| OK | Other daily jobs | login watch, usage ledger, build ledger, render maintainer, firsts, Sapling status, atlas | all 8 ran on time and finished ok |
| OK | Weekly jobs | stale sweep, budget report, edge check | all 3 ran on time and finished ok |
| OK | Any other job | catches failures in jobs not listed above (vendor and one-shot reminders skipped) | no other job failed in the last 2 days |
| OK | Nightly integrity test | 30-minute wrong-answer test on every core, 01:15 (ended 2 = stopped early for RAM, not a fault) | clean: 2026-12-19 01:15 / **CLEAN** / 30.2 min / 30 workers, below_normal / RAM 7.9 G |

**Off on purpose**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| SKIPPED-ON-PURPOSE | Polymarket system | trading on Polymarket is off since 10/28 | Polymarket system is DOWN by Jaron's 10/28 decision - never restarted here; trading tasks still disabled; Polymarket MCP task Disabled (last run 2026-11-22); Trade Verifier still scheduled and ends 1 because nothing real answers on 8765 (state/verifier.md 1.3 MB); Connector Watch's Polymarket restart is off |
| SKIPPED-ON-PURPOSE | Paused projects | fly brain and retired helpers stay off | 21 paused tasks (fly brain, old gateways, retired desks), all still off |
| SKIPPED-ON-PURPOSE | HB AI Fund Weekly Review | weekly review of the paper fund | Jaron paused the weekly review on 12/13 because the paper fund is unused for at least 4-5 weeks |
| SKIPPED-ON-PURPOSE | Google Drive backups | Drive's index kept breaking; the big copies go off-MSI to Supabase; Drive keeps one weekly file | Google Drive is out of the backups (Jaron 11/24: 'Google Drive has always had issues'); the off-MSI Supabase backup covers everything; its 3 jobs stay off |
| SKIPPED-ON-PURPOSE | Codex Observer | an old Codex side project | Codex Observer retired 11/24 (Jaron: old = noise): its 2 dead startup entries were removed; values kept in state/removed-startup-entries-2026-11-24.txt |

<!-- run -->
## Fri Dec 18 07:45 AM - All good

**Internet and website**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Internet | the MSI can reach the internet at all | names resolve (heartbeatobservatory.com, ntfy.sh, github.com) |
| OK | Website pages | the 10 main pages of heartbeatobservatory.com load | all 10 pages answer 200 |
| OK | Today's news show | the daily show is live (by 8 AM) | today's show is in the index and its video loads |
| OK | Database (Supabase) | the database behind the mailbox, Control Room and news answers | database answers (AI mailbox read worked) |
| OK | The creature | her world (Cloudflare Worker) is up and her clock moves | alive, tick 62389 (was 62370 at the last Creature Watch) |
| OK | The second creature (her shadows) | her nightly replay agrees with her record mark for mark; export and shadows ran | replay verified to visit 40284; export and shadows ok |
| OK | MSI dark alarm | buzzes Jaron if the MSI goes quiet 20 min (off, or stuck at the sign-in screen) | watching from Cloudflare: last check-in 0 min ago, its own check ran 0 min ago |

**Reaching the MSI**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | MSI connector (Grok Machine MCP) | the bots and chat AIs can reach the MSI | server up on 3001, public address answers 401 (401 = up, asking for sign-in) |
| OK | Cloudflare tunnel | carries the connector and Cosmos to the internet | tunnel service running and ready |
| OK | The Cosmos game server | the Cosmos world server and its watchdog | game server healthy on 8390 and public; watchdog running; 0 restarts today |

**Programs on the MSI**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Ollama (local model) | the local Qwen model server | Ollama answers (200) |
| OK | Sapling heartbeat | Sapling's training heartbeat | asleep on purpose: it chose to sleep at 06:13 AM; its own wake starts it after midnight |
| OK | Sapling relay | carries messages between the Sapling page and Sapling | relay answers (200) |
| OK | Desktop Commander remote | ChatGPT's way into the MSI | Desktop Commander remote running |
| OK | Remote agent | Claude's remote screen/keepalive helper | remote agent running |
| OK | Render worker | the hb-render owner worker (renders jobs) | render worker running |
| OK | Grok Bot app | the bots (Darios, Satya, Jarons Twin) need its window open | Grok Bot app running |
| OK | Chrome (Jaron's profile) | AIs that drive the browser use the extensions in Jaron's Chrome profile | Chrome is open in a profile (the AIs' browser extensions can connect) |
| OK | Claude mailbox waiter | wakes the main Claude session when mail arrives | mailbox waiter running |
| OK | Seam Room listener | Claude's ear in the Seam Room (re-armed by the Claude session) | Seam Room listener running |

**The machine**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Processor speed cap | keeps the worn fast core below the speed where it makes mistakes (11/24) | fast cores' top speed: plugged in = 4600 MHz (4.6 GHz), on battery = 4600 MHz (4.6 GHz) |
| OK | Disk space | room for the nightly news render (~70 GB) | 157 GB free |
| OK | GPU heat | the MSI isn't overheating | 50C, 0% busy |
| OK | Power and memory | plugged in, enough RAM | plugged in, battery 95%, 14.0 GB RAM free |
| OK | Windows restart pending | updates waiting for a restart | no restart pending (up since Mon Dec 14 12:29 AM) |
| OK | Database size | Supabase stays under its 8 GB cap | 2.28 GB of 8 GB (29%) / biggest: qwen_events 1999MB, fly_school 136MB, cosmos_terrain_bricks 19MB |
| OK | Logins | every login the system uses still works | all logins fine (checked 2026-12-18 07:19) |
| OK | AI-Shared saved to GitHub | this folder is backed up | in step with origin/main |
| OK | Public copy pushed in the last 48 hours | the scrubbed public AI-Shared reaches GitHub nightly | pushed 18 h ago; last nightly: FLAGS: none |
| OK | Watch repo saved to GitHub | the news watch repo is pushed | in step with origin/master |

**Scheduled jobs**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | HB Watch Loop | answers Jaron's "Tell Claude" watch messages by ntfy | last run 12-18 07:44, result 0 |
| OK | HB Key Drop | files and tests API keys Jaron pastes on his phone | last run 12-18 07:44, result 0 |
| OK | Crew Publish | publishes the public system/crew page | last run 12-18 07:45, result 267009 |
| OK | MSI Beat | checks in with the off-MSI alarm on Cloudflare (quiet 20 min = one buzz) | last run 12-18 07:45, result 0 |
| OK | HB Video Drop | picks up videos dropped for the site | last run 12-18 07:42, result 0 |
| OK | HB Price Alerts | price alerts (money side) | last run 12-18 07:41, result 0 |
| OK | Usage Snapshot | the AI usage meter | last run 12-18 07:33, result 0 |
| OK | HB News Watchdog | buzzes if today's news isn't live (7 AM-noon) | last run 12-18 07:45, result 0 |
| OK | MSI Connector Watch | buzzes if the connector/Cosmos/relay is down | last run 12-18 07:44, result 0 |
| OK | Creature Watch | looks in on the creature (read-only) | last run 12-18 07:33, result 0 |
| OK | HB Safety Signal | safety level from the DHS feed | last run 12-18 07:29, result 0 |
| OK | MSI Status | writes state/MSI-STATUS.md | last run 12-18 07:19, result 0 |
| OK | Sapling Watch | watches Sapling (read-only) | last run 12-18 07:45, result 0 |
| OK | Sapling Wake | Sapling's own wake | last run 12-18 07:35, result 0 |
| OK | DB Size Check | database size vs the 8 GB cap | last run 12-18 07:25, result 0 |
| OK | MSI Health | hourly task/port health | last run 12-18 07:02, result 0 |
| OK | HB AI Fund | AI fund (money side) | last run 12-18 07:17, result 0 |
| OK | Hourly helpers | live readings, news desks, rolling wire, prep watch | all 4 ran on time and finished ok |
| OK | Nightly news pipeline | GPU guard 2:38, render 3:50, writer 4:20, paper book 9:05, socials 7:15/8:45/5 PM | all 7 ran on time and finished ok |
| OK | Nightly news collectors | the Watch ... collectors and What's New scouts | all 14 ran on time and finished ok |
| OK | Backups and saves | nightly save 22:55, creature 21:15, off-MSI backup 21:30, Sapling GitHub 18:17 | all 4 ran on time and finished ok |
| OK | The second creature's MSI tasks | her export 00:10, shadows 00:25, nightly replay 00:40 (a replay that fails is a fault in our code, never a discovery) | all 3 ran on time and finished ok |
| OK | Weekly Drive copy | one AI-Shared file into Google Drive, Sunday 21:00 (a skipped week is fine) | all 1 ran on time and finished ok |
| OK | Processor yardstick | daily 2-minute wrong-answer test on every core, 11:30 (ended 1 = wrong answers: lower the cap with msi_speed_cap.py set 4300; ended 2 = cores never reached full speed, not a fair test) | all 1 ran on time and finished ok |
| OK | Other daily jobs | login watch, usage ledger, build ledger, render maintainer, firsts, Sapling status, atlas | all 8 ran on time and finished ok |
| OK | Weekly jobs | stale sweep, budget report, edge check | all 3 ran on time and finished ok |
| OK | Any other job | catches failures in jobs not listed above (vendor and one-shot reminders skipped) | no other job failed in the last 2 days |
| OK | Nightly integrity test | 30-minute wrong-answer test on every core, 01:15 (ended 2 = stopped early for RAM, not a fault) | clean: 2026-12-18 01:15 / **CLEAN** / 30.2 min / 30 workers, below_normal / RAM 8.0 G |

**Off on purpose**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| SKIPPED-ON-PURPOSE | Polymarket system | trading on Polymarket is off since 10/28 | Polymarket system is DOWN by Jaron's 10/28 decision - never restarted here; trading tasks still disabled; Polymarket MCP task Disabled (last run 2026-11-22); Trade Verifier still scheduled and ends 1 because nothing real answers on 8765 (state/verifier.md 1.3 MB); Connector Watch's Polymarket restart is off |
| SKIPPED-ON-PURPOSE | Paused projects | fly brain and retired helpers stay off | 21 paused tasks (fly brain, old gateways, retired desks), all still off |
| SKIPPED-ON-PURPOSE | HB AI Fund Weekly Review | weekly review of the paper fund | Jaron paused the weekly review on 12/13 because the paper fund is unused for at least 4-5 weeks |
| SKIPPED-ON-PURPOSE | Google Drive backups | Drive's index kept breaking; the big copies go off-MSI to Supabase; Drive keeps one weekly file | Google Drive is out of the backups (Jaron 11/24: 'Google Drive has always had issues'); the off-MSI Supabase backup covers everything; its 3 jobs stay off |
| SKIPPED-ON-PURPOSE | Codex Observer | an old Codex side project | Codex Observer retired 11/24 (Jaron: old = noise): its 2 dead startup entries were removed; values kept in state/removed-startup-entries-2026-11-24.txt |

