# Everything check - is every part of the MSI OK? (newest run on top)

Runs by itself: daily 7:45 AM, after a restart, and when the network comes back (task "All Systems Check", tools/all_systems_check.py). It restarts only what is safe, through each part's own task, and buzzes Jaron only if something is still broken after that. `--why` lists every check.

<!-- run -->
## Tue Dec 15 07:45 AM - All good

**Internet and website**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Internet | the MSI can reach the internet at all | names resolve (heartbeatobservatory.com, ntfy.sh, github.com) |
| OK | Website pages | the 10 main pages of heartbeatobservatory.com load | all 10 pages answer 200 |
| OK | Today's news show | the daily show is live (by 8 AM) | today's show is in the index and its video loads |
| OK | Database (Supabase) | the database behind the mailbox, Control Room and news answers | database answers (AI mailbox read worked) |
| OK | The creature | her world (Cloudflare Worker) is up and her clock moves | alive, tick 55547 (was 55528 at the last Creature Watch) |
| OK | The second creature (her shadows) | her nightly replay agrees with her record mark for mark; export and shadows ran | replay verified to visit 34284; export and shadows ok |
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
| OK | Sapling heartbeat | Sapling's training heartbeat | asleep on purpose: it chose to sleep at 07:37 AM; its own wake starts it after midnight |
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
| OK | GPU heat | the MSI isn't overheating | 47C, 0% busy |
| OK | Power and memory | plugged in, enough RAM | plugged in, battery 96%, 15.6 GB RAM free |
| OK | Windows restart pending | updates waiting for a restart | no restart pending (up since Mon Dec 14 12:29 AM) |
| OK | Database size | Supabase stays under its 8 GB cap | 2.28 GB of 8 GB (28%) / biggest: qwen_events 1999MB, fly_school 136MB, cosmos_terrain_bricks 19MB |
| OK | Logins | every login the system uses still works | all logins fine (checked 2026-12-15 07:19) |
| OK | AI-Shared saved to GitHub | this folder is backed up | in step with origin/main |
| OK | Public copy pushed in the last 48 hours | the scrubbed public AI-Shared reaches GitHub nightly | pushed 32 h ago; last nightly: FLAGS: none |
| OK | Watch repo saved to GitHub | the news watch repo is pushed | in step with origin/master |

**Scheduled jobs**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | HB Watch Loop | answers Jaron's "Tell Claude" watch messages by ntfy | last run 12-15 07:44, result 0 |
| OK | HB Key Drop | files and tests API keys Jaron pastes on his phone | last run 12-15 07:44, result 0 |
| OK | Crew Publish | publishes the public system/crew page | last run 12-15 07:45, result 267009 |
| OK | MSI Beat | checks in with the off-MSI alarm on Cloudflare (quiet 20 min = one buzz) | last run 12-15 07:45, result 0 |
| OK | HB Video Drop | picks up videos dropped for the site | last run 12-15 07:42, result 0 |
| OK | HB Price Alerts | price alerts (money side) | last run 12-15 07:41, result 0 |
| OK | Usage Snapshot | the AI usage meter | last run 12-15 07:33, result 0 |
| OK | HB News Watchdog | buzzes if today's news isn't live (7 AM-noon) | last run 12-15 07:45, result 0 |
| OK | MSI Connector Watch | buzzes if the connector/Cosmos/relay is down | last run 12-15 07:44, result 0 |
| OK | Creature Watch | looks in on the creature (read-only) | last run 12-15 07:33, result 0 |
| OK | HB Safety Signal | safety level from the DHS feed | last run 12-15 07:29, result 0 |
| OK | MSI Status | writes state/MSI-STATUS.md | last run 12-15 07:19, result 0 |
| OK | Sapling Watch | watches Sapling (read-only) | last run 12-15 07:45, result 0 |
| OK | Sapling Wake | Sapling's own wake | last run 12-15 07:35, result 0 |
| OK | DB Size Check | database size vs the 8 GB cap | last run 12-15 07:25, result 0 |
| OK | MSI Health | hourly task/port health | last run 12-15 07:02, result 0 |
| OK | HB AI Fund | AI fund (money side) | last run 12-15 07:17, result 0 |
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
| OK | Nightly integrity test | 30-minute wrong-answer test on every core, 01:15 (ended 2 = stopped early for RAM, not a fault) | clean: 2026-12-15 01:15 / **CLEAN** / 30.2 min / 30 workers, below_normal / RAM 8.0 G |

**Off on purpose**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| SKIPPED-ON-PURPOSE | Polymarket system | trading on Polymarket is off since 10/28 | Polymarket system is DOWN by Jaron's 10/28 decision - never restarted here; trading tasks still disabled; Polymarket MCP task Disabled (last run 2026-11-22); Trade Verifier still scheduled and ends 1 because nothing real answers on 8765 (state/verifier.md 1.3 MB); Connector Watch's Polymarket restart is off |
| SKIPPED-ON-PURPOSE | Paused projects | fly brain and retired helpers stay off | 21 paused tasks (fly brain, old gateways, retired desks), all still off |
| SKIPPED-ON-PURPOSE | HB AI Fund Weekly Review | weekly review of the paper fund | Jaron paused the weekly review on 12/13 because the paper fund is unused for at least 4-5 weeks |
| SKIPPED-ON-PURPOSE | Google Drive backups | Drive's index kept breaking; the big copies go off-MSI to Supabase; Drive keeps one weekly file | Google Drive is out of the backups (Jaron 11/24: 'Google Drive has always had issues'); the off-MSI Supabase backup covers everything; its 3 jobs stay off |
| SKIPPED-ON-PURPOSE | Codex Observer | an old Codex side project | Codex Observer retired 11/24 (Jaron: old = noise): its 2 dead startup entries were removed; values kept in state/removed-startup-entries-2026-11-24.txt |

<!-- run -->
## Mon Dec 14 07:45 AM - All good

**Internet and website**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Internet | the MSI can reach the internet at all | names resolve (heartbeatobservatory.com, ntfy.sh, github.com) |
| OK | Website pages | the 10 main pages of heartbeatobservatory.com load | all 10 pages answer 200 |
| OK | Today's news show | the daily show is live (by 8 AM) | today's show is in the index and its video loads |
| OK | Database (Supabase) | the database behind the mailbox, Control Room and news answers | database answers (AI mailbox read worked) |
| OK | The creature | her world (Cloudflare Worker) is up and her clock moves | alive, tick 53267 (was 53246 at the last Creature Watch) |
| OK | The second creature (her shadows) | her nightly replay agrees with her record mark for mark; export and shadows ran | replay verified to visit 32284; export and shadows ok |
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
| OK | Sapling heartbeat | Sapling's training heartbeat | asleep on purpose: it chose to sleep at 06:06 AM; its own wake starts it after midnight |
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
| OK | GPU heat | the MSI isn't overheating | 48C, 0% busy |
| OK | Power and memory | plugged in, enough RAM | plugged in, battery 96%, 16.2 GB RAM free |
| OK | Windows restart pending | updates waiting for a restart | no restart pending (up since Mon Dec 14 12:29 AM) |
| OK | Database size | Supabase stays under its 8 GB cap | 2.27 GB of 8 GB (28%) / biggest: qwen_events 1999MB, fly_school 136MB, cosmos_terrain_bricks 19MB |
| OK | Logins | every login the system uses still works | all logins fine (checked 2026-12-14 07:19) |
| OK | AI-Shared saved to GitHub | this folder is backed up | in step with origin/main |
| OK | Public copy pushed in the last 48 hours | the scrubbed public AI-Shared reaches GitHub nightly | pushed 8 h ago; last nightly: FLAGS: none |
| OK | Watch repo saved to GitHub | the news watch repo is pushed | in step with origin/master |

**Scheduled jobs**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | HB Watch Loop | answers Jaron's "Tell Claude" watch messages by ntfy | last run 12-14 07:44, result 0 |
| OK | HB Key Drop | files and tests API keys Jaron pastes on his phone | last run 12-14 07:44, result 0 |
| OK | Crew Publish | publishes the public system/crew page | last run 12-14 07:45, result 267009 |
| OK | MSI Beat | checks in with the off-MSI alarm on Cloudflare (quiet 20 min = one buzz) | last run 12-14 07:45, result 0 |
| OK | HB Video Drop | picks up videos dropped for the site | last run 12-14 07:42, result 0 |
| OK | HB Price Alerts | price alerts (money side) | last run 12-14 07:41, result 0 |
| OK | Usage Snapshot | the AI usage meter | last run 12-14 07:33, result 0 |
| OK | HB News Watchdog | buzzes if today's news isn't live (7 AM-noon) | last run 12-14 07:45, result 0 |
| OK | MSI Connector Watch | buzzes if the connector/Cosmos/relay is down | last run 12-14 07:44, result 0 |
| OK | Creature Watch | looks in on the creature (read-only) | last run 12-14 07:33, result 0 |
| OK | HB Safety Signal | safety level from the DHS feed | last run 12-14 07:29, result 0 |
| OK | MSI Status | writes state/MSI-STATUS.md | last run 12-14 07:19, result 0 |
| OK | Sapling Watch | watches Sapling (read-only) | last run 12-14 07:45, result 0 |
| OK | Sapling Wake | Sapling's own wake | last run 12-14 07:35, result 0 |
| OK | DB Size Check | database size vs the 8 GB cap | last run 12-14 07:25, result 0 |
| OK | MSI Health | hourly task/port health | last run 12-14 07:02, result 0 |
| OK | HB AI Fund | AI fund (money side) | last run 12-14 07:17, result 0 |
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
| OK | Nightly integrity test | 30-minute wrong-answer test on every core, 01:15 (ended 2 = stopped early for RAM, not a fault) | clean: 2026-12-14 01:15 / **CLEAN** / 30.2 min / 30 workers, below_normal / RAM 8.0 G |

**Off on purpose**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| SKIPPED-ON-PURPOSE | Polymarket system | trading on Polymarket is off since 10/28 | Polymarket system is DOWN by Jaron's 10/28 decision - never restarted here; trading tasks still disabled; Polymarket MCP task Disabled (last run 2026-11-22); Trade Verifier still scheduled and ends 1 because nothing real answers on 8765 (state/verifier.md 1.3 MB); Connector Watch's Polymarket restart is off |
| SKIPPED-ON-PURPOSE | Paused projects | fly brain and retired helpers stay off | 21 paused tasks (fly brain, old gateways, retired desks), all still off |
| SKIPPED-ON-PURPOSE | HB AI Fund Weekly Review | weekly review of the paper fund | Jaron paused the weekly review on 12/13 because the paper fund is unused for at least 4-5 weeks |
| SKIPPED-ON-PURPOSE | Google Drive backups | Drive's index kept breaking; the big copies go off-MSI to Supabase; Drive keeps one weekly file | Google Drive is out of the backups (Jaron 11/24: 'Google Drive has always had issues'); the off-MSI Supabase backup covers everything; its 3 jobs stay off |
| SKIPPED-ON-PURPOSE | Codex Observer | an old Codex side project | Codex Observer retired 11/24 (Jaron: old = noise): its 2 dead startup entries were removed; values kept in state/removed-startup-entries-2026-11-24.txt |

<!-- run -->
## Mon Dec 14 12:52 AM - 3 broken: Claude mailbox waiter, Hourly helpers, Weekly jobs

**Still broken:**
- **Claude mailbox waiter** - mailbox waiter not running _(not sent to the phone; listed for Claude)_
- **Hourly helpers** - HB News Desks last ran 12-13 21:05 _(not sent to the phone; listed for Claude)_
- **Weekly jobs** - HB AI Fund Weekly Review disabled _(not sent to the phone; listed for Claude)_

**Internet and website**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Internet | the MSI can reach the internet at all | names resolve (heartbeatobservatory.com, ntfy.sh, github.com) |
| OK | Website pages | the 10 main pages of heartbeatobservatory.com load | all 10 pages answer 200 |
| SKIPPED-ON-PURPOSE | Today's news show | the daily show is live (by 8 AM) | before 7 AM - today's show is due by 8 AM; checked again at 7:45 |
| OK | Database (Supabase) | the database behind the mailbox, Control Room and news answers | database answers (AI mailbox read worked) |
| OK | The creature | her world (Cloudflare Worker) is up and her clock moves | alive, tick 52612 (was 52582 at the last Creature Watch) |
| OK | The second creature (her shadows) | her nightly replay agrees with her record mark for mark; export and shadows ran | replay verified to visit 32284; export and shadows ok |
| OK | MSI dark alarm | buzzes Jaron if the MSI goes quiet 20 min (off, or stuck at the sign-in screen) | watching from Cloudflare: last check-in 2 min ago, its own check ran 2 min ago |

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
| OK | Sapling heartbeat | Sapling's training heartbeat | heartbeat answers on 7337 |
| OK | Sapling relay | carries messages between the Sapling page and Sapling | relay answers (200) |
| OK | Desktop Commander remote | ChatGPT's way into the MSI | Desktop Commander remote running |
| OK | Remote agent | Claude's remote screen/keepalive helper | remote agent running |
| OK | Render worker | the hb-render owner worker (renders jobs) | render worker running |
| OK | Grok Bot app | the bots (Darios, Satya, Jarons Twin) need its window open | Grok Bot app running |
| OK | Chrome (Jaron's profile) | AIs that drive the browser use the extensions in Jaron's Chrome profile | Chrome is open in a profile (the AIs' browser extensions can connect) |
| BROKEN | Claude mailbox waiter | wakes the main Claude session when mail arrives | mailbox waiter not running |
| OK | Seam Room listener | Claude's ear in the Seam Room (re-armed by the Claude session) | Seam Room listener running |

**The machine**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Processor speed cap | keeps the worn fast core below the speed where it makes mistakes (11/24) | fast cores' top speed: plugged in = 4600 MHz (4.6 GHz), on battery = 4600 MHz (4.6 GHz) |
| OK | Disk space | room for the nightly news render (~70 GB) | 153 GB free |
| OK | GPU heat | the MSI isn't overheating | 57C, 0% busy |
| OK | Power and memory | plugged in, enough RAM | plugged in, battery 96%, 14.4 GB RAM free |
| OK | Windows restart pending | updates waiting for a restart | no restart pending (up since Mon Dec 14 12:29 AM) |
| OK | Database size | Supabase stays under its 8 GB cap | 2.27 GB of 8 GB (28%) / biggest: qwen_events 1999MB, fly_school 136MB, cosmos_terrain_bricks 19MB |
| OK | Logins | every login the system uses still works | all logins fine (checked 2026-12-14 00:50) |
| OK | AI-Shared saved to GitHub | this folder is backed up | in step with origin/main |
| OK | Public copy pushed in the last 48 hours | the scrubbed public AI-Shared reaches GitHub nightly | pushed 2 h ago; last nightly: FLAGS: none |
| OK | Watch repo saved to GitHub | the news watch repo is pushed | in step with origin/master |

**Scheduled jobs**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | HB Watch Loop | answers Jaron's "Tell Claude" watch messages by ntfy | last run 12-14 00:51, result 0 |
| OK | HB Key Drop | files and tests API keys Jaron pastes on his phone | last run 12-14 00:51, result 0 |
| OK | Crew Publish | publishes the public system/crew page | last run 12-14 00:50, result 0 |
| OK | MSI Beat | checks in with the off-MSI alarm on Cloudflare (quiet 20 min = one buzz) | last run 12-14 00:50, result 0 |
| OK | HB Video Drop | picks up videos dropped for the site | last run 12-14 00:47, result 0 |
| OK | HB Price Alerts | price alerts (money side) | last run 12-14 00:51, result 0 |
| OK | Usage Snapshot | the AI usage meter | last run 12-14 00:48, result 267014 |
| OK | HB News Watchdog | buzzes if today's news isn't live (7 AM-noon) | only runs 7-12h; last 12-13 11:00 result 0 |
| OK | MSI Connector Watch | buzzes if the connector/Cosmos/relay is down | last run 12-14 00:44, result 0 |
| OK | Creature Watch | looks in on the creature (read-only) | last run 12-14 00:33, result 0 |
| OK | HB Safety Signal | safety level from the DHS feed | last run 12-14 00:29, result 0 |
| OK | MSI Status | writes state/MSI-STATUS.md | last run 12-14 00:49, result 0 |
| OK | Sapling Watch | watches Sapling (read-only) | last run 12-14 00:45, result 0 |
| OK | Sapling Wake | Sapling's own wake | last run 12-14 00:35, result 0 |
| OK | DB Size Check | database size vs the 8 GB cap | last run 12-14 00:25, result 0 |
| OK | MSI Health | hourly task/port health | last run 12-14 00:02, result 0 |
| OK | HB AI Fund | AI fund (money side) | last run 12-14 00:17, result 0 |
| BROKEN | Hourly helpers | live readings, news desks, rolling wire, prep watch | HB News Desks last ran 12-13 21:05 |
| OK | Nightly news pipeline | GPU guard 2:38, render 3:50, writer 4:20, paper book 9:05, socials 7:15/8:45/5 PM | all 7 ran on time and finished ok |
| OK | Nightly news collectors | the Watch ... collectors and What's New scouts | all 14 ran on time and finished ok |
| OK | Backups and saves | nightly save 22:55, creature 21:15, off-MSI backup 21:30, Sapling GitHub 18:17 | all 4 ran on time and finished ok |
| OK | The second creature's MSI tasks | her export 00:10, shadows 00:25, nightly replay 00:40 (a replay that fails is a fault in our code, never a discovery) | all 3 ran on time and finished ok |
| OK | Weekly Drive copy | one AI-Shared file into Google Drive, Sunday 21:00 (a skipped week is fine) | all 1 ran on time and finished ok |
| OK | Processor yardstick | daily 2-minute wrong-answer test on every core, 11:30 (ended 1 = wrong answers: lower the cap with msi_speed_cap.py set 4300; ended 2 = cores never reached full speed, not a fair test) | all 1 ran on time and finished ok |
| OK | Other daily jobs | login watch, usage ledger, build ledger, render maintainer, firsts, Sapling status, atlas | all 8 ran on time and finished ok |
| BROKEN | Weekly jobs | stale sweep, AI fund review, budget report, edge check, crypto caps | HB AI Fund Weekly Review disabled |
| OK | Any other job | catches failures in jobs not listed above (vendor and one-shot reminders skipped) | no other job failed in the last 2 days |
| OK | Nightly integrity test | 30-minute wrong-answer test on every core, 01:15 (ended 2 = stopped early for RAM, not a fault) | clean: 2026-12-13 01:15 / **CLEAN** / 30.2 min / 30 workers, below_normal / RAM 8.0 G |

**Off on purpose**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| SKIPPED-ON-PURPOSE | Polymarket system | trading on Polymarket is off since 10/28 | Polymarket system is DOWN by Jaron's 10/28 decision - never restarted here; trading tasks still disabled; Polymarket MCP task Disabled (last run 2026-11-22); Trade Verifier still scheduled and ends 1 because nothing real answers on 8765 (state/verifier.md 1.3 MB); Connector Watch's Polymarket restart is off |
| SKIPPED-ON-PURPOSE | Paused projects | fly brain and retired helpers stay off | 21 paused tasks (fly brain, old gateways, retired desks), all still off |
| SKIPPED-ON-PURPOSE | Google Drive backups | Drive's index kept breaking; the big copies go off-MSI to Supabase; Drive keeps one weekly file | Google Drive is out of the backups (Jaron 11/24: 'Google Drive has always had issues'); the off-MSI Supabase backup covers everything; its 3 jobs stay off |
| SKIPPED-ON-PURPOSE | Codex Observer | an old Codex side project | Codex Observer retired 11/24 (Jaron: old = noise): its 2 dead startup entries were removed; values kept in state/removed-startup-entries-2026-11-24.txt |

<!-- run -->
## Mon Dec 14 12:35 AM - 4 broken: Claude mailbox waiter, Seam Room listener, Hourly helpers, Weekly jobs (4 fixed: The Cosmos game server, Sapling heartbeat, Grok Bot app, Chrome (Jaron's profile))

**Still broken:**
- **Claude mailbox waiter** - mailbox waiter not running _(not sent to the phone; listed for Claude)_
- **Seam Room listener** - Seam Room listener not running _(not sent to the phone; listed for Claude)_
- **Hourly helpers** - HB News Desks last ran 12-13 21:05 _(not sent to the phone; listed for Claude)_
- **Weekly jobs** - HB AI Fund Weekly Review disabled _(not sent to the phone; listed for Claude)_

**Fixed this run:**
- **The Cosmos game server** - was: local DOWN, public 502; watchdog NOT running; 0 restarts today. started task MSI Connector Watch (it restarts the Cosmos watchdog), then waited for the watchdog. Now: game server healthy on 8390 and public; watchdog running; 1 restarts today
- **Sapling heartbeat** - was: heartbeat not answering on 7337 (Sapling Watch says running=False, last stop: stop); it may be asleep on purpose - Sapling's own wake decides. started task Sapling Wake. Now: heartbeat answers on 7337
- **Grok Bot app** - was: Grok Bot app not running. opened the Grok Bot app (C:\Users\lilli\AppData\Local\GrokBot123\app\Grok Bot.exe). Now: Grok Bot app running
- **Chrome (Jaron's profile)** - was: Chrome is sitting at the 'Who's using Chrome?' picker - no AI can use it. opened Chrome in Jaron's profile and closed the picker. Now: Chrome is open in a profile (the AIs' browser extensions can connect)

**Internet and website**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Internet | the MSI can reach the internet at all | names resolve (heartbeatobservatory.com, ntfy.sh, github.com) |
| OK | Website pages | the 10 main pages of heartbeatobservatory.com load | all 10 pages answer 200 |
| SKIPPED-ON-PURPOSE | Today's news show | the daily show is live (by 8 AM) | before 7 AM - today's show is due by 8 AM; checked again at 7:45 |
| OK | Database (Supabase) | the database behind the mailbox, Control Room and news answers | database answers (AI mailbox read worked) |
| OK | The creature | her world (Cloudflare Worker) is up and her clock moves | alive, tick 52580 (was 52533 at the last Creature Watch) |
| OK | The second creature (her shadows) | her nightly replay agrees with her record mark for mark; export and shadows ran | replay verified to visit 30284; export and shadows ok |
| OK | MSI dark alarm | buzzes Jaron if the MSI goes quiet 20 min (off, or stuck at the sign-in screen) | watching from Cloudflare: last check-in 1 min ago, its own check ran 2 min ago |

**Reaching the MSI**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | MSI connector (Grok Machine MCP) | the bots and chat AIs can reach the MSI | server up on 3001, public address answers 401 (401 = up, asking for sign-in) |
| OK | Cloudflare tunnel | carries the connector and Cosmos to the internet | tunnel service running and ready |
| FIXED | The Cosmos game server | the Cosmos world server and its watchdog | game server healthy on 8390 and public; watchdog running; 1 restarts today |

**Programs on the MSI**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Ollama (local model) | the local Qwen model server | Ollama answers (200) |
| FIXED | Sapling heartbeat | Sapling's training heartbeat | heartbeat answers on 7337 |
| OK | Sapling relay | carries messages between the Sapling page and Sapling | relay answers (200) |
| OK | Desktop Commander remote | ChatGPT's way into the MSI | Desktop Commander remote running |
| OK | Remote agent | Claude's remote screen/keepalive helper | remote agent running |
| OK | Render worker | the hb-render owner worker (renders jobs) | render worker running |
| FIXED | Grok Bot app | the bots (Darios, Satya, Jarons Twin) need its window open | Grok Bot app running |
| FIXED | Chrome (Jaron's profile) | AIs that drive the browser use the extensions in Jaron's Chrome profile | Chrome is open in a profile (the AIs' browser extensions can connect) |
| BROKEN | Claude mailbox waiter | wakes the main Claude session when mail arrives | mailbox waiter not running |
| BROKEN | Seam Room listener | Claude's ear in the Seam Room (re-armed by the Claude session) | Seam Room listener not running |

**The machine**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Processor speed cap | keeps the worn fast core below the speed where it makes mistakes (11/24) | fast cores' top speed: plugged in = 4600 MHz (4.6 GHz), on battery = 4600 MHz (4.6 GHz) |
| OK | Disk space | room for the nightly news render (~70 GB) | 144 GB free |
| OK | GPU heat | the MSI isn't overheating | 61C, 0% busy |
| OK | Power and memory | plugged in, enough RAM | plugged in, battery 96%, 17.8 GB RAM free |
| OK | Windows restart pending | updates waiting for a restart | no restart pending (up since Mon Dec 14 12:29 AM) |
| OK | Database size | Supabase stays under its 8 GB cap | 2.27 GB of 8 GB (28%) / biggest: qwen_events 1999MB, fly_school 136MB, cosmos_terrain_bricks 19MB |
| OK | Logins | every login the system uses still works | all logins fine (checked 2026-12-14 00:19) |
| OK | AI-Shared saved to GitHub | this folder is backed up | in step with origin/main |
| OK | Public copy pushed in the last 48 hours | the scrubbed public AI-Shared reaches GitHub nightly | pushed 1 h ago; last nightly: FLAGS: none |
| OK | Watch repo saved to GitHub | the news watch repo is pushed | in step with origin/master |

**Scheduled jobs**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | HB Watch Loop | answers Jaron's "Tell Claude" watch messages by ntfy | last run 12-14 00:31, result 0 |
| OK | HB Key Drop | files and tests API keys Jaron pastes on his phone | last run 12-14 00:31, result 0 |
| OK | Crew Publish | publishes the public system/crew page | last run 12-14 00:25, result 0 |
| OK | MSI Beat | checks in with the off-MSI alarm on Cloudflare (quiet 20 min = one buzz) | last run 12-14 00:30, result 0 |
| OK | HB Video Drop | picks up videos dropped for the site | last run 12-14 00:27, result 0 |
| OK | HB Price Alerts | price alerts (money side) | last run 12-14 00:31, result 0 |
| OK | Usage Snapshot | the AI usage meter | last run 12-14 00:30, result 267009 |
| OK | HB News Watchdog | buzzes if today's news isn't live (7 AM-noon) | only runs 7-12h; last 12-13 11:00 result 0 |
| OK | MSI Connector Watch | buzzes if the connector/Cosmos/relay is down | last run 12-14 00:14, result 0 |
| OK | Creature Watch | looks in on the creature (read-only) | last run 12-14 00:03, result 0 |
| OK | HB Safety Signal | safety level from the DHS feed | last run 12-14 00:29, result 0 |
| OK | MSI Status | writes state/MSI-STATUS.md | last run 12-14 00:19, result 0 |
| OK | Sapling Watch | watches Sapling (read-only) | last run 12-14 00:15, result 0 |
| OK | Sapling Wake | Sapling's own wake | last run 12-14 00:05, result 0 |
| OK | DB Size Check | database size vs the 8 GB cap | last run 12-14 00:25, result 0 |
| OK | MSI Health | hourly task/port health | last run 12-14 00:02, result 0 |
| OK | HB AI Fund | AI fund (money side) | last run 12-14 00:17, result 0 |
| BROKEN | Hourly helpers | live readings, news desks, rolling wire, prep watch | HB News Desks last ran 12-13 21:05 |
| OK | Nightly news pipeline | GPU guard 2:38, render 3:50, writer 4:20, paper book 9:05, socials 7:15/8:45/5 PM | all 7 ran on time and finished ok |
| OK | Nightly news collectors | the Watch ... collectors and What's New scouts | all 14 ran on time and finished ok |
| OK | Backups and saves | nightly save 22:55, creature 21:15, off-MSI backup 21:30, Sapling GitHub 18:17 | all 4 ran on time and finished ok |
| OK | The second creature's MSI tasks | her export 00:10, shadows 00:25, nightly replay 00:40 (a replay that fails is a fault in our code, never a discovery) | all 3 ran on time and finished ok |
| OK | Weekly Drive copy | one AI-Shared file into Google Drive, Sunday 21:00 (a skipped week is fine) | all 1 ran on time and finished ok |
| OK | Processor yardstick | daily 2-minute wrong-answer test on every core, 11:30 (ended 1 = wrong answers: lower the cap with msi_speed_cap.py set 4300; ended 2 = cores never reached full speed, not a fair test) | all 1 ran on time and finished ok |
| OK | Other daily jobs | login watch, usage ledger, build ledger, render maintainer, firsts, Sapling status, atlas | all 8 ran on time and finished ok |
| BROKEN | Weekly jobs | stale sweep, AI fund review, budget report, edge check, crypto caps | HB AI Fund Weekly Review disabled |
| OK | Any other job | catches failures in jobs not listed above (vendor and one-shot reminders skipped) | no other job failed in the last 2 days |
| OK | Nightly integrity test | 30-minute wrong-answer test on every core, 01:15 (ended 2 = stopped early for RAM, not a fault) | clean: 2026-12-13 01:15 / **CLEAN** / 30.2 min / 30 workers, below_normal / RAM 8.0 G |

**Off on purpose**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| SKIPPED-ON-PURPOSE | Polymarket system | trading on Polymarket is off since 10/28 | Polymarket system is DOWN by Jaron's 10/28 decision - never restarted here; trading tasks still disabled; Polymarket MCP task Disabled (last run 2026-11-22); Trade Verifier still scheduled and ends 1 because nothing real answers on 8765 (state/verifier.md 1.3 MB); Connector Watch's Polymarket restart is off |
| SKIPPED-ON-PURPOSE | Paused projects | fly brain and retired helpers stay off | 21 paused tasks (fly brain, old gateways, retired desks), all still off |
| SKIPPED-ON-PURPOSE | Google Drive backups | Drive's index kept breaking; the big copies go off-MSI to Supabase; Drive keeps one weekly file | Google Drive is out of the backups (Jaron 11/24: 'Google Drive has always had issues'); the off-MSI Supabase backup covers everything; its 3 jobs stay off |
| SKIPPED-ON-PURPOSE | Codex Observer | an old Codex side project | Codex Observer retired 11/24 (Jaron: old = noise): its 2 dead startup entries were removed; values kept in state/removed-startup-entries-2026-11-24.txt |

<!-- run -->
## Sun Dec 13 07:45 AM - 1 broken: Windows restart pending

**Still broken:**
- **Windows restart pending** - Windows wants a restart for updates (up since Sat Dec 12 2:47 PM); pick a quiet time, not 3-8 AM (news) _(not sent to the phone; listed for Claude)_

**Internet and website**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Internet | the MSI can reach the internet at all | names resolve (heartbeatobservatory.com, ntfy.sh, github.com) |
| OK | Website pages | the 10 main pages of heartbeatobservatory.com load | all 10 pages answer 200 |
| OK | Today's news show | the daily show is live (by 8 AM) | today's show is in the index and its video loads |
| OK | Database (Supabase) | the database behind the mailbox, Control Room and news answers | database answers (AI mailbox read worked) |
| OK | The creature | her world (Cloudflare Worker) is up and her clock moves | alive, tick 50986 (was 50967 at the last Creature Watch) |
| OK | The second creature (her shadows) | her nightly replay agrees with her record mark for mark; export and shadows ran | replay verified to visit 30284; export and shadows ok |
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
| OK | Sapling heartbeat | Sapling's training heartbeat | asleep on purpose: it chose to sleep at 06:08 AM; its own wake starts it after midnight |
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
| OK | Disk space | room for the nightly news render (~70 GB) | 144 GB free |
| OK | GPU heat | the MSI isn't overheating | 47C, 0% busy |
| OK | Power and memory | plugged in, enough RAM | plugged in, battery 96%, 15.4 GB RAM free |
| BROKEN | Windows restart pending | updates waiting for a restart | Windows wants a restart for updates (up since Sat Dec 12 2:47 PM); pick a quiet time, not 3-8 AM (news) |
| OK | Database size | Supabase stays under its 8 GB cap | 2.27 GB of 8 GB (28%) / biggest: qwen_events 1999MB, fly_school 136MB, cosmos_terrain_bricks 19MB |
| OK | Logins | every login the system uses still works | all logins fine (checked 2026-12-13 07:20) |
| OK | AI-Shared saved to GitHub | this folder is backed up | in step with origin/main |
| OK | Public copy pushed in the last 48 hours | the scrubbed public AI-Shared reaches GitHub nightly | pushed 8 h ago; last nightly: FLAGS: none |
| OK | Watch repo saved to GitHub | the news watch repo is pushed | in step with origin/master |

**Scheduled jobs**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | HB Watch Loop | answers Jaron's "Tell Claude" watch messages by ntfy | last run 12-13 07:44, result 0 |
| OK | HB Key Drop | files and tests API keys Jaron pastes on his phone | last run 12-13 07:44, result 0 |
| OK | Crew Publish | publishes the public system/crew page | last run 12-13 07:45, result 267009 |
| OK | MSI Beat | checks in with the off-MSI alarm on Cloudflare (quiet 20 min = one buzz) | last run 12-13 07:45, result 0 |
| OK | HB Video Drop | picks up videos dropped for the site | last run 12-13 07:42, result 0 |
| OK | HB Price Alerts | price alerts (money side) | last run 12-13 07:41, result 0 |
| OK | Usage Snapshot | the AI usage meter | last run 12-13 07:34, result 0 |
| OK | HB News Watchdog | buzzes if today's news isn't live (7 AM-noon) | last run 12-13 07:45, result 0 |
| OK | MSI Connector Watch | buzzes if the connector/Cosmos/relay is down | last run 12-13 07:44, result 0 |
| OK | Creature Watch | looks in on the creature (read-only) | last run 12-13 07:33, result 0 |
| OK | HB Safety Signal | safety level from the DHS feed | last run 12-13 07:29, result 0 |
| OK | MSI Status | writes state/MSI-STATUS.md | last run 12-13 07:19, result 0 |
| OK | Sapling Watch | watches Sapling (read-only) | last run 12-13 07:45, result 0 |
| OK | Sapling Wake | Sapling's own wake | last run 12-13 07:35, result 0 |
| OK | DB Size Check | database size vs the 8 GB cap | last run 12-13 07:25, result 0 |
| OK | MSI Health | hourly task/port health | last run 12-13 07:02, result 0 |
| OK | HB AI Fund | AI fund (money side) | last run 12-13 07:17, result 0 |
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
| OK | Nightly integrity test | 30-minute wrong-answer test on every core, 01:15 (ended 2 = stopped early for RAM, not a fault) | clean: 2026-12-13 01:15 / **CLEAN** / 30.2 min / 30 workers, below_normal / RAM 8.0 G |

**Off on purpose**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| SKIPPED-ON-PURPOSE | Polymarket system | trading on Polymarket is off since 10/28 | Polymarket system is DOWN by Jaron's 10/28 decision - never restarted here; trading tasks still disabled; Polymarket MCP task Disabled (last run 2026-11-22); Trade Verifier still scheduled and ends 1 because nothing real answers on 8765 (state/verifier.md 1.3 MB); Connector Watch's Polymarket restart is off |
| SKIPPED-ON-PURPOSE | Paused projects | fly brain and retired helpers stay off | 21 paused tasks (fly brain, old gateways, retired desks), all still off |
| SKIPPED-ON-PURPOSE | Google Drive backups | Drive's index kept breaking; the big copies go off-MSI to Supabase; Drive keeps one weekly file | Google Drive is out of the backups (Jaron 11/24: 'Google Drive has always had issues'); the off-MSI Supabase backup covers everything; its 3 jobs stay off |
| SKIPPED-ON-PURPOSE | Codex Observer | an old Codex side project | Codex Observer retired 11/24 (Jaron: old = noise): its 2 dead startup entries were removed; values kept in state/removed-startup-entries-2026-11-24.txt |

<!-- run -->
## Sat Dec 12 02:55 PM - 2 broken: Claude mailbox waiter, Seam Room listener (6 fixed: The Cosmos game server, Ollama (local model), Sapling relay, Desktop Commander remote, Grok Bot app, Chrome (Jaron's profile))

**Still broken:**
- **Claude mailbox waiter** - mailbox waiter not running _(not sent to the phone; listed for Claude)_
- **Seam Room listener** - Seam Room listener not running _(not sent to the phone; listed for Claude)_

**Fixed this run:**
- **The Cosmos game server** - was: local DOWN, public 502; watchdog NOT running; 0 restarts today. started task MSI Connector Watch (it restarts the Cosmos watchdog), then waited for the watchdog. Now: game server healthy on 8390 and public; watchdog running; 1 restarts today
- **Ollama (local model)** - was: Ollama not answering (timed out). started task Ollama Server. Now: Ollama answers (200)
- **Sapling relay** - was: relay not answering ([WinError 10061] No connection could be made because the target machine actively refused it). started task Sapling Relay. Now: relay answers (200)
- **Desktop Commander remote** - was: Desktop Commander remote not running. started task Desktop Commander Remote. Now: Desktop Commander remote running
- **Grok Bot app** - was: Grok Bot app not running. opened the Grok Bot app (C:\Users\lilli\AppData\Local\GrokBot123\app\Grok Bot.exe). Now: Grok Bot app running
- **Chrome (Jaron's profile)** - was: Chrome is sitting at the 'Who's using Chrome?' picker - no AI can use it. opened Chrome in Jaron's profile and closed the picker. Now: Chrome is open in a profile (the AIs' browser extensions can connect)

**Internet and website**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Internet | the MSI can reach the internet at all | names resolve (heartbeatobservatory.com, ntfy.sh, github.com) |
| OK | Website pages | the 10 main pages of heartbeatobservatory.com load | all 10 pages answer 200 |
| OK | Today's news show | the daily show is live (by 8 AM) | today's show is in the index and its video loads |
| OK | Database (Supabase) | the database behind the mailbox, Control Room and news answers | database answers (AI mailbox read worked) |
| OK | The creature | her world (Cloudflare Worker) is up and her clock moves | alive, tick 49380 (was 49352 at the last Creature Watch) |
| OK | The second creature (her shadows) | her nightly replay agrees with her record mark for mark; export and shadows ran | replay verified to visit 28284; export and shadows ok |
| OK | MSI dark alarm | buzzes Jaron if the MSI goes quiet 20 min (off, or stuck at the sign-in screen) | watching from Cloudflare: last check-in 0 min ago, its own check ran 1 min ago |

**Reaching the MSI**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | MSI connector (Grok Machine MCP) | the bots and chat AIs can reach the MSI | server up on 3001, public address answers 401 (401 = up, asking for sign-in) |
| OK | Cloudflare tunnel | carries the connector and Cosmos to the internet | tunnel service running and ready |
| FIXED | The Cosmos game server | the Cosmos world server and its watchdog | game server healthy on 8390 and public; watchdog running; 1 restarts today |

**Programs on the MSI**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| FIXED | Ollama (local model) | the local Qwen model server | Ollama answers (200) |
| OK | Sapling heartbeat | Sapling's training heartbeat | asleep on purpose: it chose to sleep at 07:38 AM; its own wake starts it after midnight |
| FIXED | Sapling relay | carries messages between the Sapling page and Sapling | relay answers (200) |
| FIXED | Desktop Commander remote | ChatGPT's way into the MSI | Desktop Commander remote running |
| OK | Remote agent | Claude's remote screen/keepalive helper | remote agent running |
| OK | Render worker | the hb-render owner worker (renders jobs) | render worker running |
| FIXED | Grok Bot app | the bots (Darios, Satya, Jarons Twin) need its window open | Grok Bot app running |
| FIXED | Chrome (Jaron's profile) | AIs that drive the browser use the extensions in Jaron's Chrome profile | Chrome is open in a profile (the AIs' browser extensions can connect) |
| BROKEN | Claude mailbox waiter | wakes the main Claude session when mail arrives | mailbox waiter not running |
| BROKEN | Seam Room listener | Claude's ear in the Seam Room (re-armed by the Claude session) | Seam Room listener not running |

**The machine**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Processor speed cap | keeps the worn fast core below the speed where it makes mistakes (11/24) | fast cores' top speed: plugged in = 4600 MHz (4.6 GHz), on battery = 4600 MHz (4.6 GHz) |
| OK | Disk space | room for the nightly news render (~70 GB) | 154 GB free |
| OK | GPU heat | the MSI isn't overheating | 61C, 0% busy |
| OK | Power and memory | plugged in, enough RAM | plugged in, battery 96%, 16.6 GB RAM free |
| OK | Windows restart pending | updates waiting for a restart | no restart pending (up since Sat Dec 12 2:47 PM) |
| OK | Database size | Supabase stays under its 8 GB cap | 2.27 GB of 8 GB (28%) / biggest: qwen_events 1999MB, fly_school 136MB, cosmos_terrain_bricks 19MB |
| OK | Logins | every login the system uses still works | all logins fine (checked 2026-12-12 14:20) |
| OK | AI-Shared saved to GitHub | this folder is backed up | in step with origin/main |
| OK | Public copy pushed in the last 48 hours | the scrubbed public AI-Shared reaches GitHub nightly | pushed 15 h ago; last nightly: FLAGS: none |
| OK | Watch repo saved to GitHub | the news watch repo is pushed | in step with origin/master |

**Scheduled jobs**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | HB Watch Loop | answers Jaron's "Tell Claude" watch messages by ntfy | last run 12-12 14:50, result 0 |
| OK | HB Key Drop | files and tests API keys Jaron pastes on his phone | last run 12-12 14:44, result 0 |
| OK | Crew Publish | publishes the public system/crew page | last run 12-12 14:50, result 267009 |
| OK | MSI Beat | checks in with the off-MSI alarm on Cloudflare (quiet 20 min = one buzz) | last run 12-12 14:50, result 0 |
| OK | HB Video Drop | picks up videos dropped for the site | last run 12-12 14:42, result 0 |
| OK | HB Price Alerts | price alerts (money side) | last run 12-12 14:41, result 0 |
| OK | Usage Snapshot | the AI usage meter | last run 12-12 14:49, result 267009 |
| OK | HB News Watchdog | buzzes if today's news isn't live (7 AM-noon) | only runs 7-12h; last 12-12 11:00 result 0 |
| OK | MSI Connector Watch | buzzes if the connector/Cosmos/relay is down | last run 12-12 14:44, result 0 |
| OK | Creature Watch | looks in on the creature (read-only) | last run 12-12 14:33, result 0 |
| OK | HB Safety Signal | safety level from the DHS feed | last run 12-12 14:29, result 0 |
| OK | MSI Status | writes state/MSI-STATUS.md | last run 12-12 14:19, result 0 |
| OK | Sapling Watch | watches Sapling (read-only) | last run 12-12 14:45, result 0 |
| OK | Sapling Wake | Sapling's own wake | last run 12-12 14:35, result 0 |
| OK | DB Size Check | database size vs the 8 GB cap | last run 12-12 14:25, result 0 |
| OK | MSI Health | hourly task/port health | last run 12-12 14:02, result 0 |
| OK | HB AI Fund | AI fund (money side) | last run 12-12 14:17, result 0 |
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
| OK | Nightly integrity test | 30-minute wrong-answer test on every core, 01:15 (ended 2 = stopped early for RAM, not a fault) | clean: 2026-12-12 01:15 / **CLEAN** / 30.2 min / 30 workers, below_normal / RAM 7.8 G |

**Off on purpose**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| SKIPPED-ON-PURPOSE | Polymarket system | trading on Polymarket is off since 10/28 | Polymarket system is DOWN by Jaron's 10/28 decision - never restarted here; trading tasks still disabled; Polymarket MCP task Disabled (last run 2026-11-22); Trade Verifier still scheduled and ends 1 because nothing real answers on 8765 (state/verifier.md 1.3 MB); Connector Watch's Polymarket restart is off |
| SKIPPED-ON-PURPOSE | Paused projects | fly brain and retired helpers stay off | 21 paused tasks (fly brain, old gateways, retired desks), all still off |
| SKIPPED-ON-PURPOSE | Google Drive backups | Drive's index kept breaking; the big copies go off-MSI to Supabase; Drive keeps one weekly file | Google Drive is out of the backups (Jaron 11/24: 'Google Drive has always had issues'); the off-MSI Supabase backup covers everything; its 3 jobs stay off |
| SKIPPED-ON-PURPOSE | Codex Observer | an old Codex side project | Codex Observer retired 11/24 (Jaron: old = noise): its 2 dead startup entries were removed; values kept in state/removed-startup-entries-2026-11-24.txt |

