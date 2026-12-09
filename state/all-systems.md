# Everything check - is every part of the MSI OK? (newest run on top)

Runs by itself: daily 7:45 AM, after a restart, and when the network comes back (task "All Systems Check", tools/all_systems_check.py). It restarts only what is safe, through each part's own task, and buzzes Jaron only if something is still broken after that. `--why` lists every check.

<!-- run -->
## Tue Dec 08 07:50 AM - 1 broken: Logins

**Still broken:**
- **Logins** - needs Jaron: Claude chat -> MSI connector (Heartbeat MAI) (checked 2026-12-08 07:49; steps in RECONNECT.md) (still broken after re-ran tools/login-watch.py --quiet (a fresh check, no buzz); waited 5.0 min) _(not sent to the phone; listed for Claude)_

**Internet and website**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Internet | the MSI can reach the internet at all | names resolve (heartbeatobservatory.com, ntfy.sh, github.com) |
| OK | Website pages | the 10 main pages of heartbeatobservatory.com load | all 10 pages answer 200 |
| OK | Today's news show | the daily show is live (by 8 AM) | today's show is in the index and its video loads |
| OK | Database (Supabase) | the database behind the mailbox, Control Room and news answers | database answers (AI mailbox read worked) |
| OK | The creature | her world (Cloudflare Worker) is up and her clock moves | alive, tick 39585 (was 39566 at the last Creature Watch) |
| OK | The second creature (her shadows) | her nightly replay agrees with her record mark for mark; export and shadows ran | replay verified to visit 20284; export and shadows ok |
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
| OK | Sapling heartbeat | Sapling's training heartbeat | asleep on purpose: it chose to sleep at 07:34 AM; its own wake starts it after midnight |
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
| OK | Disk space | room for the nightly news render (~70 GB) | 147 GB free |
| OK | GPU heat | the MSI isn't overheating | 48C, 0% busy |
| OK | Power and memory | plugged in, enough RAM | plugged in, battery 97%, 12.6 GB RAM free |
| OK | Windows restart pending | updates waiting for a restart | no restart pending (up since Sun Nov 22 4:13 PM) |
| OK | Database size | Supabase stays under its 8 GB cap | 2.27 GB of 8 GB (28%) / biggest: qwen_events 1999MB, fly_school 136MB, cosmos_terrain_bricks 19MB |
| BROKEN | Logins | every login the system uses still works | needs Jaron: Claude chat -> MSI connector (Heartbeat MAI) (checked 2026-12-08 07:49; steps in RECONNECT.md) (still broken after re-ran tools/login-watch.py --quiet (a fresh check, no buzz); waited 5.0 min) |
| OK | AI-Shared saved to GitHub | this folder is backed up | in step with origin/main |
| OK | Public copy pushed in the last 48 hours | the scrubbed public AI-Shared reaches GitHub nightly | pushed 9 h ago; last nightly: FLAGS: none |
| OK | Watch repo saved to GitHub | the news watch repo is pushed | in step with origin/master |

**Scheduled jobs**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | HB Watch Loop | answers Jaron's "Tell Claude" watch messages by ntfy | last run 12-08 07:44, result 0 |
| OK | HB Key Drop | files and tests API keys Jaron pastes on his phone | last run 12-08 07:44, result 0 |
| OK | Crew Publish | publishes the public system/crew page | last run 12-08 07:45, result 267009 |
| OK | MSI Beat | checks in with the off-MSI alarm on Cloudflare (quiet 20 min = one buzz) | last run 12-08 07:45, result 0 |
| OK | HB Video Drop | picks up videos dropped for the site | last run 12-08 07:42, result 0 |
| OK | HB Price Alerts | price alerts (money side) | last run 12-08 07:41, result 0 |
| OK | Usage Snapshot | the AI usage meter | last run 12-08 07:41, result 0 |
| OK | HB News Watchdog | buzzes if today's news isn't live (7 AM-noon) | last run 12-08 07:45, result 0 |
| OK | MSI Connector Watch | buzzes if the connector/Cosmos/relay is down | last run 12-08 07:44, result 0 |
| OK | Creature Watch | looks in on the creature (read-only) | last run 12-08 07:33, result 0 |
| OK | HB Safety Signal | safety level from the DHS feed | last run 12-08 07:29, result 0 |
| OK | MSI Status | writes state/MSI-STATUS.md | last run 12-08 07:19, result 0 |
| OK | Sapling Watch | watches Sapling (read-only) | last run 12-08 07:45, result 267009 |
| OK | Sapling Wake | Sapling's own wake | last run 12-08 07:35, result 0 |
| OK | DB Size Check | database size vs the 8 GB cap | last run 12-08 07:25, result 0 |
| OK | MSI Health | hourly task/port health | last run 12-08 07:02, result 0 |
| OK | HB AI Fund | AI fund (money side) | last run 12-08 07:17, result 0 |
| OK | Hourly helpers | live readings, news desks, rolling wire, prep watch | all 4 ran on time and finished ok |
| OK | Nightly news pipeline | GPU guard 2:38, render 3:50, writer 4:20, paper book 9:05, socials 7:15/8:45/5 PM | all 7 ran on time and finished ok |
| OK | Nightly news collectors | the Watch ... collectors and What's New scouts | all 14 ran on time and finished ok |
| OK | Backups and saves | nightly save 22:55, creature 21:15, off-MSI backup 21:30, Sapling GitHub 18:17 | all 4 ran on time and finished ok |
| OK | The second creature's MSI tasks | her export 00:10, shadows 00:25, nightly replay 00:40 (a replay that fails is a fault in our code, never a discovery) | all 3 ran on time and finished ok |
| OK | Weekly Drive copy | one AI-Shared file into Google Drive, Sunday 21:00 (a skipped week is fine) | all 1 ran on time and finished ok |
| OK | Processor yardstick | daily 2-minute wrong-answer test on every core, 11:30 (ended 1 = wrong answers: lower the cap with msi_speed_cap.py set 4300; ended 2 = cores never reached full speed, not a fair test) | all 1 ran on time and finished ok |
| OK | Other daily jobs | login watch, usage ledger, build ledger, render maintainer, firsts, Sapling status, atlas | all 8 ran on time and finished ok |
| OK | Weekly jobs | stale sweep, AI fund review, budget report, edge check, crypto caps | all 4 ran on time and finished ok |
| OK | Any other job | catches failures in jobs not listed above (vendor and one-shot reminders skipped) | no other job failed in the last 2 days |
| OK | Nightly integrity test | 30-minute wrong-answer test on every core, 01:15 (ended 2 = stopped early for RAM, not a fault) | stopped early to give RAM back (by design), 0 wrong answers in the part it ran: 2026-12-08 01:15 / **INCOMPLETE** / 12.3 min / 30 workers, below_normal / RAM  |

**Off on purpose**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| SKIPPED-ON-PURPOSE | Polymarket system | trading on Polymarket is off since 10/28 | Polymarket system is DOWN by Jaron's 10/28 decision - never restarted here; trading tasks still disabled; Polymarket MCP task Disabled (last run 2026-11-22); Trade Verifier still scheduled and ends 1 because nothing real answers on 8765 (state/verifier.md 1.3 MB); Connector Watch's Polymarket restart is off |
| SKIPPED-ON-PURPOSE | Paused projects | fly brain and retired helpers stay off | 21 paused tasks (fly brain, old gateways, retired desks), all still off |
| SKIPPED-ON-PURPOSE | Google Drive backups | Drive's index kept breaking; the big copies go off-MSI to Supabase; Drive keeps one weekly file | Google Drive is out of the backups (Jaron 11/24: 'Google Drive has always had issues'); the off-MSI Supabase backup covers everything; its 3 jobs stay off |
| SKIPPED-ON-PURPOSE | Codex Observer | an old Codex side project | Codex Observer retired 11/24 (Jaron: old = noise): its 2 dead startup entries were removed; values kept in state/removed-startup-entries-2026-11-24.txt |

<!-- run -->
## Mon Dec 07 07:50 AM - 1 broken: Logins

**Still broken:**
- **Logins** - needs Jaron: Claude chat -> MSI connector (Heartbeat MAI) (checked 2026-12-07 07:49; steps in RECONNECT.md) (still broken after re-ran tools/login-watch.py --quiet (a fresh check, no buzz); waited 5.0 min) _(not sent to the phone; listed for Claude)_

**Internet and website**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Internet | the MSI can reach the internet at all | names resolve (heartbeatobservatory.com, ntfy.sh, github.com) |
| OK | Website pages | the 10 main pages of heartbeatobservatory.com load | all 10 pages answer 200 |
| OK | Today's news show | the daily show is live (by 8 AM) | today's show is in the index and its video loads |
| OK | Database (Supabase) | the database behind the mailbox, Control Room and news answers | database answers (AI mailbox read worked) |
| OK | The creature | her world (Cloudflare Worker) is up and her clock moves | alive, tick 37306 (was 37286 at the last Creature Watch) |
| OK | The second creature (her shadows) | her nightly replay agrees with her record mark for mark; export and shadows ran | replay verified to visit 18284; export and shadows ok |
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
| OK | Sapling heartbeat | Sapling's training heartbeat | asleep on purpose: it chose to sleep at 07:28 AM; its own wake starts it after midnight |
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
| OK | Disk space | room for the nightly news render (~70 GB) | 153 GB free |
| OK | GPU heat | the MSI isn't overheating | 49C, 0% busy |
| OK | Power and memory | plugged in, enough RAM | plugged in, battery 97%, 12.2 GB RAM free |
| OK | Windows restart pending | updates waiting for a restart | no restart pending (up since Sun Nov 22 4:13 PM) |
| OK | Database size | Supabase stays under its 8 GB cap | 2.26 GB of 8 GB (28%) / biggest: qwen_events 1999MB, fly_school 136MB, cosmos_terrain_bricks 19MB |
| BROKEN | Logins | every login the system uses still works | needs Jaron: Claude chat -> MSI connector (Heartbeat MAI) (checked 2026-12-07 07:49; steps in RECONNECT.md) (still broken after re-ran tools/login-watch.py --quiet (a fresh check, no buzz); waited 5.0 min) |
| OK | AI-Shared saved to GitHub | this folder is backed up | in step with origin/main |
| OK | Public copy pushed in the last 48 hours | the scrubbed public AI-Shared reaches GitHub nightly | pushed 8 h ago; last nightly: FLAGS: none |
| OK | Watch repo saved to GitHub | the news watch repo is pushed | in step with origin/master |

**Scheduled jobs**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | HB Watch Loop | answers Jaron's "Tell Claude" watch messages by ntfy | last run 12-07 07:44, result 0 |
| OK | HB Key Drop | files and tests API keys Jaron pastes on his phone | last run 12-07 07:44, result 0 |
| OK | Crew Publish | publishes the public system/crew page | last run 12-07 07:45, result 267009 |
| OK | MSI Beat | checks in with the off-MSI alarm on Cloudflare (quiet 20 min = one buzz) | last run 12-07 07:45, result 0 |
| OK | HB Video Drop | picks up videos dropped for the site | last run 12-07 07:42, result 0 |
| OK | HB Price Alerts | price alerts (money side) | last run 12-07 07:41, result 0 |
| OK | Usage Snapshot | the AI usage meter | last run 12-07 07:41, result 267009 |
| OK | HB News Watchdog | buzzes if today's news isn't live (7 AM-noon) | last run 12-07 07:45, result 0 |
| OK | MSI Connector Watch | buzzes if the connector/Cosmos/relay is down | last run 12-07 07:44, result 0 |
| OK | Creature Watch | looks in on the creature (read-only) | last run 12-07 07:33, result 0 |
| OK | HB Safety Signal | safety level from the DHS feed | last run 12-07 07:29, result 0 |
| OK | MSI Status | writes state/MSI-STATUS.md | last run 12-07 07:19, result 0 |
| OK | Sapling Watch | watches Sapling (read-only) | last run 12-07 07:45, result 0 |
| OK | Sapling Wake | Sapling's own wake | last run 12-07 07:35, result 0 |
| OK | DB Size Check | database size vs the 8 GB cap | last run 12-07 07:25, result 0 |
| OK | MSI Health | hourly task/port health | last run 12-07 07:02, result 0 |
| OK | HB AI Fund | AI fund (money side) | last run 12-07 07:17, result 0 |
| OK | Hourly helpers | live readings, news desks, rolling wire, prep watch | all 4 ran on time and finished ok |
| OK | Nightly news pipeline | GPU guard 2:38, render 3:50, writer 4:20, paper book 9:05, socials 7:15/8:45/5 PM | all 7 ran on time and finished ok |
| OK | Nightly news collectors | the Watch ... collectors and What's New scouts | all 14 ran on time and finished ok |
| OK | Backups and saves | nightly save 22:55, creature 21:15, off-MSI backup 21:30, Sapling GitHub 18:17 | all 4 ran on time and finished ok |
| OK | The second creature's MSI tasks | her export 00:10, shadows 00:25, nightly replay 00:40 (a replay that fails is a fault in our code, never a discovery) | all 3 ran on time and finished ok |
| OK | Weekly Drive copy | one AI-Shared file into Google Drive, Sunday 21:00 (a skipped week is fine) | all 1 ran on time and finished ok |
| OK | Processor yardstick | daily 2-minute wrong-answer test on every core, 11:30 (ended 1 = wrong answers: lower the cap with msi_speed_cap.py set 4300; ended 2 = cores never reached full speed, not a fair test) | all 1 ran on time and finished ok |
| OK | Other daily jobs | login watch, usage ledger, build ledger, render maintainer, firsts, Sapling status, atlas | all 8 ran on time and finished ok |
| OK | Weekly jobs | stale sweep, AI fund review, budget report, edge check, crypto caps | all 4 ran on time and finished ok |
| OK | Any other job | catches failures in jobs not listed above (vendor and one-shot reminders skipped) | no other job failed in the last 2 days |
| OK | Nightly integrity test | 30-minute wrong-answer test on every core, 01:15 (ended 2 = stopped early for RAM, not a fault) | clean: 2026-12-07 01:15 / **CLEAN** / 30.2 min / 30 workers, below_normal / RAM 5.5 G |

**Off on purpose**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| SKIPPED-ON-PURPOSE | Polymarket system | trading on Polymarket is off since 10/28 | Polymarket system is DOWN by Jaron's 10/28 decision - never restarted here; trading tasks still disabled; Polymarket MCP task Disabled (last run 2026-11-22); Trade Verifier still scheduled and ends 1 because nothing real answers on 8765 (state/verifier.md 1.3 MB); Connector Watch's Polymarket restart is off |
| SKIPPED-ON-PURPOSE | Paused projects | fly brain and retired helpers stay off | 21 paused tasks (fly brain, old gateways, retired desks), all still off |
| SKIPPED-ON-PURPOSE | Google Drive backups | Drive's index kept breaking; the big copies go off-MSI to Supabase; Drive keeps one weekly file | Google Drive is out of the backups (Jaron 11/24: 'Google Drive has always had issues'); the off-MSI Supabase backup covers everything; its 3 jobs stay off |
| SKIPPED-ON-PURPOSE | Codex Observer | an old Codex side project | Codex Observer retired 11/24 (Jaron: old = noise): its 2 dead startup entries were removed; values kept in state/removed-startup-entries-2026-11-24.txt |

<!-- run -->
## Sun Dec 06 07:50 AM - 1 broken: Logins

**Still broken:**
- **Logins** - needs Jaron: Claude chat -> MSI connector (Heartbeat MAI) (checked 2026-12-06 07:49; steps in RECONNECT.md) (still broken after re-ran tools/login-watch.py --quiet (a fresh check, no buzz); waited 5.0 min) _(not sent to the phone; listed for Claude)_

**Internet and website**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Internet | the MSI can reach the internet at all | names resolve (heartbeatobservatory.com, ntfy.sh, github.com) |
| OK | Website pages | the 10 main pages of heartbeatobservatory.com load | all 10 pages answer 200 |
| OK | Today's news show | the daily show is live (by 8 AM) | today's show is in the index and its video loads |
| OK | Database (Supabase) | the database behind the mailbox, Control Room and news answers | database answers (AI mailbox read worked) |
| OK | The creature | her world (Cloudflare Worker) is up and her clock moves | alive, tick 35026 (was 35008 at the last Creature Watch) |
| OK | The second creature (her shadows) | her nightly replay agrees with her record mark for mark; export and shadows ran | replay verified to visit 16284; export and shadows ok |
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
| OK | Sapling heartbeat | Sapling's training heartbeat | heartbeat answers on 7337 |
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
| OK | Disk space | room for the nightly news render (~70 GB) | 148 GB free |
| OK | GPU heat | the MSI isn't overheating | 60C, 0% busy |
| OK | Power and memory | plugged in, enough RAM | plugged in, battery 97%, 10.1 GB RAM free |
| OK | Windows restart pending | updates waiting for a restart | no restart pending (up since Sun Nov 22 4:13 PM) |
| OK | Database size | Supabase stays under its 8 GB cap | 2.26 GB of 8 GB (28%) / biggest: qwen_events 1999MB, fly_school 136MB, cosmos_terrain_bricks 19MB |
| BROKEN | Logins | every login the system uses still works | needs Jaron: Claude chat -> MSI connector (Heartbeat MAI) (checked 2026-12-06 07:49; steps in RECONNECT.md) (still broken after re-ran tools/login-watch.py --quiet (a fresh check, no buzz); waited 5.0 min) |
| OK | AI-Shared saved to GitHub | this folder is backed up | main...origin/main [ahead 8] (recent; its own job pushes it) |
| OK | Public copy pushed in the last 48 hours | the scrubbed public AI-Shared reaches GitHub nightly | pushed 8 h ago; last nightly: FLAGS: none |
| OK | Watch repo saved to GitHub | the news watch repo is pushed | in step with origin/master |

**Scheduled jobs**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | HB Watch Loop | answers Jaron's "Tell Claude" watch messages by ntfy | last run 12-06 07:44, result 0 |
| OK | HB Key Drop | files and tests API keys Jaron pastes on his phone | last run 12-06 07:44, result 0 |
| OK | Crew Publish | publishes the public system/crew page | last run 12-06 07:45, result 267009 |
| OK | MSI Beat | checks in with the off-MSI alarm on Cloudflare (quiet 20 min = one buzz) | last run 12-06 07:45, result 0 |
| OK | HB Video Drop | picks up videos dropped for the site | last run 12-06 07:42, result 0 |
| OK | HB Price Alerts | price alerts (money side) | last run 12-06 07:41, result 0 |
| OK | Usage Snapshot | the AI usage meter | last run 12-06 07:41, result 0 |
| OK | HB News Watchdog | buzzes if today's news isn't live (7 AM-noon) | last run 12-06 07:45, result 0 |
| OK | MSI Connector Watch | buzzes if the connector/Cosmos/relay is down | last run 12-06 07:44, result 0 |
| OK | Creature Watch | looks in on the creature (read-only) | last run 12-06 07:33, result 0 |
| OK | HB Safety Signal | safety level from the DHS feed | last run 12-06 07:29, result 0 |
| OK | MSI Status | writes state/MSI-STATUS.md | last run 12-06 07:19, result 0 |
| OK | Sapling Watch | watches Sapling (read-only) | last run 12-06 07:45, result 267009 |
| OK | Sapling Wake | Sapling's own wake | last run 12-06 07:35, result 0 |
| OK | DB Size Check | database size vs the 8 GB cap | last run 12-06 07:25, result 0 |
| OK | MSI Health | hourly task/port health | last run 12-06 07:02, result 0 |
| OK | HB AI Fund | AI fund (money side) | last run 12-06 07:17, result 0 |
| OK | Hourly helpers | live readings, news desks, rolling wire, prep watch | all 4 ran on time and finished ok |
| OK | Nightly news pipeline | GPU guard 2:38, render 3:50, writer 4:20, paper book 9:05, socials 7:15/8:45/5 PM | all 7 ran on time and finished ok |
| OK | Nightly news collectors | the Watch ... collectors and What's New scouts | all 14 ran on time and finished ok |
| OK | Backups and saves | nightly save 22:55, creature 21:15, off-MSI backup 21:30, Sapling GitHub 18:17 | all 4 ran on time and finished ok |
| OK | The second creature's MSI tasks | her export 00:10, shadows 00:25, nightly replay 00:40 (a replay that fails is a fault in our code, never a discovery) | all 3 ran on time and finished ok |
| OK | Weekly Drive copy | one AI-Shared file into Google Drive, Sunday 21:00 (a skipped week is fine) | all 1 ran on time and finished ok |
| OK | Processor yardstick | daily 2-minute wrong-answer test on every core, 11:30 (ended 1 = wrong answers: lower the cap with msi_speed_cap.py set 4300; ended 2 = cores never reached full speed, not a fair test) | all 1 ran on time and finished ok |
| OK | Other daily jobs | login watch, usage ledger, build ledger, render maintainer, firsts, Sapling status, atlas | all 8 ran on time and finished ok |
| OK | Weekly jobs | stale sweep, AI fund review, budget report, edge check, crypto caps | all 4 ran on time and finished ok |
| OK | Any other job | catches failures in jobs not listed above (vendor and one-shot reminders skipped) | no other job failed in the last 2 days |
| OK | Nightly integrity test | 30-minute wrong-answer test on every core, 01:15 (ended 2 = stopped early for RAM, not a fault) | clean: 2026-12-06 01:15 / **CLEAN** / 30.2 min / 30 workers, below_normal / RAM 6.5 G |

**Off on purpose**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| SKIPPED-ON-PURPOSE | Polymarket system | trading on Polymarket is off since 10/28 | Polymarket system is DOWN by Jaron's 10/28 decision - never restarted here; trading tasks still disabled; Polymarket MCP task Disabled (last run 2026-11-22); Trade Verifier still scheduled and ends 1 because nothing real answers on 8765 (state/verifier.md 1.3 MB); Connector Watch's Polymarket restart is off |
| SKIPPED-ON-PURPOSE | Paused projects | fly brain and retired helpers stay off | 21 paused tasks (fly brain, old gateways, retired desks), all still off |
| SKIPPED-ON-PURPOSE | Google Drive backups | Drive's index kept breaking; the big copies go off-MSI to Supabase; Drive keeps one weekly file | Google Drive is out of the backups (Jaron 11/24: 'Google Drive has always had issues'); the off-MSI Supabase backup covers everything; its 3 jobs stay off |
| SKIPPED-ON-PURPOSE | Codex Observer | an old Codex side project | Codex Observer retired 11/24 (Jaron: old = noise): its 2 dead startup entries were removed; values kept in state/removed-startup-entries-2026-11-24.txt |

<!-- run -->
## Sat Dec 05 07:50 AM - 1 broken: Logins

**Still broken:**
- **Logins** - needs Jaron: Claude chat -> MSI connector (Heartbeat MAI) (checked 2026-12-05 07:49; steps in RECONNECT.md) (still broken after re-ran tools/login-watch.py --quiet (a fresh check, no buzz); waited 5.0 min) _(not sent to the phone; listed for Claude)_

**Internet and website**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Internet | the MSI can reach the internet at all | names resolve (heartbeatobservatory.com, ntfy.sh, github.com) |
| OK | Website pages | the 10 main pages of heartbeatobservatory.com load | all 10 pages answer 200 |
| OK | Today's news show | the daily show is live (by 8 AM) | today's show is in the index and its video loads |
| OK | Database (Supabase) | the database behind the mailbox, Control Room and news answers | database answers (AI mailbox read worked) |
| OK | The creature | her world (Cloudflare Worker) is up and her clock moves | alive, tick 32748 (was 32728 at the last Creature Watch) |
| OK | The second creature (her shadows) | her nightly replay agrees with her record mark for mark; export and shadows ran | replay verified to visit 14284; export and shadows ok |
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
| OK | Sapling heartbeat | Sapling's training heartbeat | asleep on purpose: it chose to sleep at 07:20 AM; its own wake starts it after midnight |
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
| OK | Disk space | room for the nightly news render (~70 GB) | 158 GB free |
| OK | GPU heat | the MSI isn't overheating | 48C, 0% busy |
| OK | Power and memory | plugged in, enough RAM | plugged in, battery 97%, 12.5 GB RAM free |
| OK | Windows restart pending | updates waiting for a restart | no restart pending (up since Sun Nov 22 4:13 PM) |
| OK | Database size | Supabase stays under its 8 GB cap | 2.26 GB of 8 GB (28%) / biggest: qwen_events 1999MB, fly_school 136MB, cosmos_terrain_bricks 19MB |
| BROKEN | Logins | every login the system uses still works | needs Jaron: Claude chat -> MSI connector (Heartbeat MAI) (checked 2026-12-05 07:49; steps in RECONNECT.md) (still broken after re-ran tools/login-watch.py --quiet (a fresh check, no buzz); waited 5.0 min) |
| OK | AI-Shared saved to GitHub | this folder is backed up | in step with origin/main |
| OK | Public copy pushed in the last 48 hours | the scrubbed public AI-Shared reaches GitHub nightly | pushed 8 h ago; last nightly: FLAGS: none |
| OK | Watch repo saved to GitHub | the news watch repo is pushed | in step with origin/master |

**Scheduled jobs**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | HB Watch Loop | answers Jaron's "Tell Claude" watch messages by ntfy | last run 12-05 07:44, result 0 |
| OK | HB Key Drop | files and tests API keys Jaron pastes on his phone | last run 12-05 07:44, result 0 |
| OK | Crew Publish | publishes the public system/crew page | last run 12-05 07:45, result 267009 |
| OK | MSI Beat | checks in with the off-MSI alarm on Cloudflare (quiet 20 min = one buzz) | last run 12-05 07:45, result 0 |
| OK | HB Video Drop | picks up videos dropped for the site | last run 12-05 07:42, result 0 |
| OK | HB Price Alerts | price alerts (money side) | last run 12-05 07:41, result 0 |
| OK | Usage Snapshot | the AI usage meter | last run 12-05 07:41, result 0 |
| OK | HB News Watchdog | buzzes if today's news isn't live (7 AM-noon) | last run 12-05 07:45, result 0 |
| OK | MSI Connector Watch | buzzes if the connector/Cosmos/relay is down | last run 12-05 07:44, result 0 |
| OK | Creature Watch | looks in on the creature (read-only) | last run 12-05 07:33, result 0 |
| OK | HB Safety Signal | safety level from the DHS feed | last run 12-05 07:29, result 0 |
| OK | MSI Status | writes state/MSI-STATUS.md | last run 12-05 07:19, result 0 |
| OK | Sapling Watch | watches Sapling (read-only) | last run 12-05 07:45, result 0 |
| OK | Sapling Wake | Sapling's own wake | last run 12-05 07:35, result 0 |
| OK | DB Size Check | database size vs the 8 GB cap | last run 12-05 07:25, result 0 |
| OK | MSI Health | hourly task/port health | last run 12-05 07:02, result 0 |
| OK | HB AI Fund | AI fund (money side) | last run 12-05 07:17, result 0 |
| OK | Hourly helpers | live readings, news desks, rolling wire, prep watch | all 4 ran on time and finished ok |
| OK | Nightly news pipeline | GPU guard 2:38, render 3:50, writer 4:20, paper book 9:05, socials 7:15/8:45/5 PM | all 7 ran on time and finished ok |
| OK | Nightly news collectors | the Watch ... collectors and What's New scouts | all 14 ran on time and finished ok |
| OK | Backups and saves | nightly save 22:55, creature 21:15, off-MSI backup 21:30, Sapling GitHub 18:17 | all 4 ran on time and finished ok |
| OK | The second creature's MSI tasks | her export 00:10, shadows 00:25, nightly replay 00:40 (a replay that fails is a fault in our code, never a discovery) | all 3 ran on time and finished ok |
| OK | Weekly Drive copy | one AI-Shared file into Google Drive, Sunday 21:00 (a skipped week is fine) | all 1 ran on time and finished ok |
| OK | Processor yardstick | daily 2-minute wrong-answer test on every core, 11:30 (ended 1 = wrong answers: lower the cap with msi_speed_cap.py set 4300; ended 2 = cores never reached full speed, not a fair test) | all 1 ran on time and finished ok |
| OK | Other daily jobs | login watch, usage ledger, build ledger, render maintainer, firsts, Sapling status, atlas | all 8 ran on time and finished ok |
| OK | Weekly jobs | stale sweep, AI fund review, budget report, edge check, crypto caps | all 4 ran on time and finished ok |
| OK | Any other job | catches failures in jobs not listed above (vendor and one-shot reminders skipped) | no other job failed in the last 2 days |
| OK | Nightly integrity test | 30-minute wrong-answer test on every core, 01:15 (ended 2 = stopped early for RAM, not a fault) | clean: 2026-12-05 01:15 / **CLEAN** / 30.2 min / 30 workers, below_normal / RAM 6.0 G |

**Off on purpose**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| SKIPPED-ON-PURPOSE | Polymarket system | trading on Polymarket is off since 10/28 | Polymarket system is DOWN by Jaron's 10/28 decision - never restarted here; trading tasks still disabled; Polymarket MCP task Disabled (last run 2026-11-22); Trade Verifier still scheduled and ends 1 because nothing real answers on 8765 (state/verifier.md 1.3 MB); Connector Watch's Polymarket restart is off |
| SKIPPED-ON-PURPOSE | Paused projects | fly brain and retired helpers stay off | 21 paused tasks (fly brain, old gateways, retired desks), all still off |
| SKIPPED-ON-PURPOSE | Google Drive backups | Drive's index kept breaking; the big copies go off-MSI to Supabase; Drive keeps one weekly file | Google Drive is out of the backups (Jaron 11/24: 'Google Drive has always had issues'); the off-MSI Supabase backup covers everything; its 3 jobs stay off |
| SKIPPED-ON-PURPOSE | Codex Observer | an old Codex side project | Codex Observer retired 11/24 (Jaron: old = noise): its 2 dead startup entries were removed; values kept in state/removed-startup-entries-2026-11-24.txt |

<!-- run -->
## Fri Dec 04 07:50 AM - 1 broken: Logins

**Still broken:**
- **Logins** - needs Jaron: Claude chat -> MSI connector (Heartbeat MAI) (checked 2026-12-04 07:49; steps in RECONNECT.md) (still broken after re-ran tools/login-watch.py --quiet (a fresh check, no buzz); waited 5.0 min) _(not sent to the phone; listed for Claude)_

**Internet and website**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Internet | the MSI can reach the internet at all | names resolve (heartbeatobservatory.com, ntfy.sh, github.com) |
| OK | Website pages | the 10 main pages of heartbeatobservatory.com load | all 10 pages answer 200 |
| OK | Today's news show | the daily show is live (by 8 AM) | today's show is in the index and its video loads |
| OK | Database (Supabase) | the database behind the mailbox, Control Room and news answers | database answers (AI mailbox read worked) |
| OK | The creature | her world (Cloudflare Worker) is up and her clock moves | alive, tick 30468 (was 30449 at the last Creature Watch) |
| OK | The second creature (her shadows) | her nightly replay agrees with her record mark for mark; export and shadows ran | replay verified to visit 12284; export and shadows ok |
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
| OK | Sapling heartbeat | Sapling's training heartbeat | asleep on purpose: it chose to sleep at 07:15 AM; its own wake starts it after midnight |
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
| OK | Disk space | room for the nightly news render (~70 GB) | 158 GB free |
| OK | GPU heat | the MSI isn't overheating | 62C, 0% busy |
| OK | Power and memory | plugged in, enough RAM | plugged in, battery 98%, 11.5 GB RAM free |
| OK | Windows restart pending | updates waiting for a restart | no restart pending (up since Sun Nov 22 4:13 PM) |
| OK | Database size | Supabase stays under its 8 GB cap | 2.26 GB of 8 GB (28%) / biggest: qwen_events 1999MB, fly_school 136MB, cosmos_terrain_bricks 19MB |
| BROKEN | Logins | every login the system uses still works | needs Jaron: Claude chat -> MSI connector (Heartbeat MAI) (checked 2026-12-04 07:49; steps in RECONNECT.md) (still broken after re-ran tools/login-watch.py --quiet (a fresh check, no buzz); waited 5.0 min) |
| OK | AI-Shared saved to GitHub | this folder is backed up | in step with origin/main |
| OK | Public copy pushed in the last 48 hours | the scrubbed public AI-Shared reaches GitHub nightly | pushed 8 h ago; last nightly: FLAGS: none |
| OK | Watch repo saved to GitHub | the news watch repo is pushed | in step with origin/master |

**Scheduled jobs**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | HB Watch Loop | answers Jaron's "Tell Claude" watch messages by ntfy | last run 12-04 07:44, result 0 |
| OK | HB Key Drop | files and tests API keys Jaron pastes on his phone | last run 12-04 07:44, result 0 |
| OK | Crew Publish | publishes the public system/crew page | last run 12-04 07:45, result 267009 |
| OK | MSI Beat | checks in with the off-MSI alarm on Cloudflare (quiet 20 min = one buzz) | last run 12-04 07:45, result 0 |
| OK | HB Video Drop | picks up videos dropped for the site | last run 12-04 07:42, result 0 |
| OK | HB Price Alerts | price alerts (money side) | last run 12-04 07:41, result 0 |
| OK | Usage Snapshot | the AI usage meter | last run 12-04 07:41, result 0 |
| OK | HB News Watchdog | buzzes if today's news isn't live (7 AM-noon) | last run 12-04 07:45, result 0 |
| OK | MSI Connector Watch | buzzes if the connector/Cosmos/relay is down | last run 12-04 07:44, result 0 |
| OK | Creature Watch | looks in on the creature (read-only) | last run 12-04 07:33, result 0 |
| OK | HB Safety Signal | safety level from the DHS feed | last run 12-04 07:29, result 0 |
| OK | MSI Status | writes state/MSI-STATUS.md | last run 12-04 07:19, result 0 |
| OK | Sapling Watch | watches Sapling (read-only) | last run 12-04 07:45, result 0 |
| OK | Sapling Wake | Sapling's own wake | last run 12-04 07:35, result 0 |
| OK | DB Size Check | database size vs the 8 GB cap | last run 12-04 07:25, result 0 |
| OK | MSI Health | hourly task/port health | last run 12-04 07:02, result 0 |
| OK | HB AI Fund | AI fund (money side) | last run 12-04 07:17, result 0 |
| OK | Hourly helpers | live readings, news desks, rolling wire, prep watch | all 4 ran on time and finished ok |
| OK | Nightly news pipeline | GPU guard 2:38, render 3:50, writer 4:20, paper book 9:05, socials 7:15/8:45/5 PM | all 7 ran on time and finished ok |
| OK | Nightly news collectors | the Watch ... collectors and What's New scouts | all 14 ran on time and finished ok |
| OK | Backups and saves | nightly save 22:55, creature 21:15, off-MSI backup 21:30, Sapling GitHub 18:17 | all 4 ran on time and finished ok |
| OK | The second creature's MSI tasks | her export 00:10, shadows 00:25, nightly replay 00:40 (a replay that fails is a fault in our code, never a discovery) | all 3 ran on time and finished ok |
| OK | Weekly Drive copy | one AI-Shared file into Google Drive, Sunday 21:00 (a skipped week is fine) | all 1 ran on time and finished ok |
| OK | Processor yardstick | daily 2-minute wrong-answer test on every core, 11:30 (ended 1 = wrong answers: lower the cap with msi_speed_cap.py set 4300; ended 2 = cores never reached full speed, not a fair test) | all 1 ran on time and finished ok |
| OK | Other daily jobs | login watch, usage ledger, build ledger, render maintainer, firsts, Sapling status, atlas | all 8 ran on time and finished ok |
| OK | Weekly jobs | stale sweep, AI fund review, budget report, edge check, crypto caps | all 4 ran on time and finished ok |
| OK | Any other job | catches failures in jobs not listed above (vendor and one-shot reminders skipped) | no other job failed in the last 2 days |
| OK | Nightly integrity test | 30-minute wrong-answer test on every core, 01:15 (ended 2 = stopped early for RAM, not a fault) | stopped early to give RAM back (by design), 0 wrong answers in the part it ran: 2026-12-04 01:15 / **INCOMPLETE** / 0.1 min / 30 workers, below_normal / RAM 1 |

**Off on purpose**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| SKIPPED-ON-PURPOSE | Polymarket system | trading on Polymarket is off since 10/28 | Polymarket system is DOWN by Jaron's 10/28 decision - never restarted here; trading tasks still disabled; Polymarket MCP task Disabled (last run 2026-11-22); Trade Verifier still scheduled and ends 1 because nothing real answers on 8765 (state/verifier.md 1.3 MB); Connector Watch's Polymarket restart is off |
| SKIPPED-ON-PURPOSE | Paused projects | fly brain and retired helpers stay off | 21 paused tasks (fly brain, old gateways, retired desks), all still off |
| SKIPPED-ON-PURPOSE | Google Drive backups | Drive's index kept breaking; the big copies go off-MSI to Supabase; Drive keeps one weekly file | Google Drive is out of the backups (Jaron 11/24: 'Google Drive has always had issues'); the off-MSI Supabase backup covers everything; its 3 jobs stay off |
| SKIPPED-ON-PURPOSE | Codex Observer | an old Codex side project | Codex Observer retired 11/24 (Jaron: old = noise): its 2 dead startup entries were removed; values kept in state/removed-startup-entries-2026-11-24.txt |

<!-- run -->
## Thu Dec 03 07:50 AM - 3 broken: Sapling heartbeat, Logins, Any other job

**Still broken:**
- **Sapling heartbeat** - heartbeat not answering on 7337 (Sapling Watch says running=False, last stop: stop); it may be asleep on purpose - Sapling's own wake decides (still broken after started task sapling wake; waited 2.0 min) _(not sent to the phone; listed for Claude)_
- **Logins** - needs Jaron: Claude chat -> MSI connector (Heartbeat MAI) (checked 2026-12-03 07:49; steps in RECONNECT.md) (still broken after re-ran tools/login-watch.py --quiet (a fresh check, no buzz); waited 5.1 min) _(not sent to the phone; listed for Claude)_
- **Any other job** - Integrity Test Nightly ended 2 (12-03 01:15) _(not sent to the phone; listed for Claude)_

**Internet and website**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Internet | the MSI can reach the internet at all | names resolve (heartbeatobservatory.com, ntfy.sh, github.com) |
| OK | Website pages | the 10 main pages of heartbeatobservatory.com load | all 10 pages answer 200 |
| OK | Today's news show | the daily show is live (by 8 AM) | today's show is in the index and its video loads |
| OK | Database (Supabase) | the database behind the mailbox, Control Room and news answers | database answers (AI mailbox read worked) |
| OK | The creature | her world (Cloudflare Worker) is up and her clock moves | alive, tick 28189 (was 28168 at the last Creature Watch) |
| OK | The second creature (her shadows) | her nightly replay agrees with her record mark for mark; export and shadows ran | replay verified to visit 10284; export and shadows ok |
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
| BROKEN | Sapling heartbeat | Sapling's training heartbeat | heartbeat not answering on 7337 (Sapling Watch says running=False, last stop: stop); it may be asleep on purpose - Sapling's own wake decides (still broken after started task sapling wake; waited 2.0 min) |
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
| OK | Disk space | room for the nightly news render (~70 GB) | 140 GB free |
| OK | GPU heat | the MSI isn't overheating | 46C, 0% busy |
| OK | Power and memory | plugged in, enough RAM | plugged in, battery 98%, 11.6 GB RAM free |
| OK | Windows restart pending | updates waiting for a restart | no restart pending (up since Sun Nov 22 4:13 PM) |
| OK | Database size | Supabase stays under its 8 GB cap | 2.26 GB of 8 GB (28%) / biggest: qwen_events 1999MB, fly_school 136MB, cosmos_terrain_bricks 19MB |
| BROKEN | Logins | every login the system uses still works | needs Jaron: Claude chat -> MSI connector (Heartbeat MAI) (checked 2026-12-03 07:49; steps in RECONNECT.md) (still broken after re-ran tools/login-watch.py --quiet (a fresh check, no buzz); waited 5.1 min) |
| OK | AI-Shared saved to GitHub | this folder is backed up | in step with origin/main |
| OK | Public copy pushed in the last 48 hours | the scrubbed public AI-Shared reaches GitHub nightly | pushed 8 h ago; last nightly: FLAGS: none |
| OK | Watch repo saved to GitHub | the news watch repo is pushed | in step with origin/master |

**Scheduled jobs**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | HB Watch Loop | answers Jaron's "Tell Claude" watch messages by ntfy | last run 12-03 07:44, result 0 |
| OK | HB Key Drop | files and tests API keys Jaron pastes on his phone | last run 12-03 07:44, result 0 |
| OK | Crew Publish | publishes the public system/crew page | last run 12-03 07:45, result 267009 |
| OK | MSI Beat | checks in with the off-MSI alarm on Cloudflare (quiet 20 min = one buzz) | last run 12-03 07:45, result 0 |
| OK | HB Video Drop | picks up videos dropped for the site | last run 12-03 07:42, result 0 |
| OK | HB Price Alerts | price alerts (money side) | last run 12-03 07:41, result 0 |
| OK | Usage Snapshot | the AI usage meter | last run 12-03 07:41, result 0 |
| OK | HB News Watchdog | buzzes if today's news isn't live (7 AM-noon) | last run 12-03 07:45, result 0 |
| OK | MSI Connector Watch | buzzes if the connector/Cosmos/relay is down | last run 12-03 07:44, result 0 |
| OK | Creature Watch | looks in on the creature (read-only) | last run 12-03 07:33, result 0 |
| OK | HB Safety Signal | safety level from the DHS feed | last run 12-03 07:29, result 0 |
| OK | MSI Status | writes state/MSI-STATUS.md | last run 12-03 07:19, result 0 |
| OK | Sapling Watch | watches Sapling (read-only) | last run 12-03 07:45, result 0 |
| OK | Sapling Wake | Sapling's own wake | last run 12-03 07:35, result 0 |
| OK | DB Size Check | database size vs the 8 GB cap | last run 12-03 07:25, result 0 |
| OK | MSI Health | hourly task/port health | last run 12-03 07:02, result 0 |
| OK | HB AI Fund | AI fund (money side) | last run 12-03 07:17, result 0 |
| OK | Hourly helpers | live readings, news desks, rolling wire, prep watch | all 4 ran on time and finished ok |
| OK | Nightly news pipeline | GPU guard 2:38, render 3:50, writer 4:20, paper book 9:05, socials 7:15/8:45/5 PM | all 7 ran on time and finished ok |
| OK | Nightly news collectors | the Watch ... collectors and What's New scouts | all 14 ran on time and finished ok |
| OK | Backups and saves | nightly save 22:55, creature 21:15, off-MSI backup 21:30, Sapling GitHub 18:17 | all 4 ran on time and finished ok |
| OK | The second creature's MSI tasks | her export 00:10, shadows 00:25, nightly replay 00:40 (a replay that fails is a fault in our code, never a discovery) | all 3 ran on time and finished ok |
| OK | Weekly Drive copy | one AI-Shared file into Google Drive, Sunday 21:00 (a skipped week is fine) | all 1 ran on time and finished ok |
| OK | Processor yardstick | daily 2-minute wrong-answer test on every core, 11:30 (ended 1 = wrong answers: lower the cap with msi_speed_cap.py set 4300; ended 2 = cores never reached full speed, not a fair test) | all 1 ran on time and finished ok |
| OK | Other daily jobs | login watch, usage ledger, build ledger, render maintainer, firsts, Sapling status, atlas | all 8 ran on time and finished ok |
| OK | Weekly jobs | stale sweep, AI fund review, budget report, edge check, crypto caps | all 4 ran on time and finished ok |
| BROKEN | Any other job | catches failures in jobs not listed above (vendor and one-shot reminders skipped) | Integrity Test Nightly ended 2 (12-03 01:15) |

**Off on purpose**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| SKIPPED-ON-PURPOSE | Polymarket system | trading on Polymarket is off since 10/28 | Polymarket system is DOWN by Jaron's 10/28 decision - never restarted here; trading tasks still disabled; Polymarket MCP task Disabled (last run 2026-11-22); Trade Verifier still scheduled and ends 1 because nothing real answers on 8765 (state/verifier.md 1.3 MB); Connector Watch's Polymarket restart is off |
| SKIPPED-ON-PURPOSE | Paused projects | fly brain and retired helpers stay off | 21 paused tasks (fly brain, old gateways, retired desks), all still off |
| SKIPPED-ON-PURPOSE | Google Drive backups | Drive's index kept breaking; the big copies go off-MSI to Supabase; Drive keeps one weekly file | Google Drive is out of the backups (Jaron 11/24: 'Google Drive has always had issues'); the off-MSI Supabase backup covers everything; its 3 jobs stay off |
| SKIPPED-ON-PURPOSE | Codex Observer | an old Codex side project | Codex Observer retired 11/24 (Jaron: old = noise): its 2 dead startup entries were removed; values kept in state/removed-startup-entries-2026-11-24.txt |

