# Everything check - is every part of the MSI OK? (newest run on top)

Runs by itself: daily 7:45 AM, after a restart, and when the network comes back (task "All Systems Check", tools/all_systems_check.py). It restarts only what is safe, through each part's own task, and buzzes Jaron only if something is still broken after that. `--why` lists every check.

<!-- run -->
## Sat Dec 26 07:45 AM - All good

**Internet and website**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Internet | the MSI can reach the internet at all | names resolve (heartbeatobservatory.com, ntfy.sh, github.com) |
| OK | Website pages | the 10 main pages of heartbeatobservatory.com load | all 10 pages answer 200 |
| OK | Today's news show | the daily show is live (by 8 AM) | today's show is in the index and its video loads |
| OK | Database (Supabase) | the database behind the mailbox, Control Room and news answers | database answers (AI mailbox read worked) |
| OK | The creature | her world (Cloudflare Worker) is up and her clock moves | alive, tick 80626 (was 80607 at the last Creature Watch) |
| OK | The second creature (her shadows) | her nightly replay agrees with her record mark for mark; export and shadows ran | replay verified to visit 56284; export and shadows ok |
| OK | MSI dark alarm | buzzes Jaron if the MSI goes quiet 20 min (off, or stuck at the sign-in screen) | watching from Cloudflare: last check-in 0 min ago, its own check ran 0 min ago (note: its last alarm buzz failed: http 429: limit reached: daily message quota reached; increase your limits with ) |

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
| OK | Sapling heartbeat | Sapling's training heartbeat | asleep on purpose: it chose to sleep at 06:07 AM; its own wake starts it after midnight |
| OK | Sapling relay | carries messages between the Sapling page and Sapling | relay answers (200) |
| OK | Desktop Commander remote | ChatGPT's way into the MSI | Desktop Commander remote running |
| OK | Remote agent | Claude's remote screen/keepalive helper | remote agent running |
| OK | Render worker | the hb-render owner worker (renders jobs) | render worker running |
| OK | Grok Bot app | the bots (Darios, Satya, Jarons Twin) need its window open | Grok Bot app running |
| OK | Chrome (Jaron's profile) | AIs that drive the browser use the extensions in Jaron's Chrome profile | Chrome is open in a profile (the AIs' browser extensions can connect) |
| OK | Claude mailbox waiter | wakes the main Claude session when mail arrives | mailbox waiter running |

**Off on purpose**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| SKIPPED-ON-PURPOSE | Seam Room listener | Claude's ear in the Seam Room | paused 12/23 with Jaron's OK to save Supabase calls on the Free plan (it polled every 4 s); the room pages stay live |
| SKIPPED-ON-PURPOSE | Polymarket system | trading on Polymarket is off since 10/28 | Polymarket system is DOWN by Jaron's 10/28 decision - never restarted here; trading tasks still disabled; Polymarket MCP task Disabled (last run 2026-11-22); Trade Verifier still scheduled and ends 1 because nothing real answers on 8765 (state/verifier.md 1.3 MB); Connector Watch's Polymarket restart is off |
| SKIPPED-ON-PURPOSE | Paused projects | fly brain and retired helpers stay off | 21 paused tasks (fly brain, old gateways, retired desks), all still off |
| SKIPPED-ON-PURPOSE | HB AI Fund Weekly Review | weekly review of the paper fund | Jaron paused the weekly review on 12/13 because the paper fund is unused for at least 4-5 weeks |
| SKIPPED-ON-PURPOSE | Google Drive backups | Drive's index kept breaking; the big copies go off-MSI to Supabase; Drive keeps one weekly file | Google Drive is out of the backups (Jaron 11/24: 'Google Drive has always had issues'); the off-MSI Supabase backup covers everything; its 3 jobs stay off |
| SKIPPED-ON-PURPOSE | Codex Observer | an old Codex side project | Codex Observer retired 11/24 (Jaron: old = noise): its 2 dead startup entries were removed; values kept in state/removed-startup-entries-2026-11-24.txt |
| SKIPPED-ON-PURPOSE | Offsite Backup | the old off-MSI backup into Supabase storage | off since 12/22: its Supabase bucket was emptied for the Free plan; the cleanup treats NO show as copied off the MSI until a new off-MSI backup exists |
| SKIPPED-ON-PURPOSE | Cleanup jobs (hold) | the 12:30 PM cleanup and the 2 AM news disk guard | Jaron's cleanup HOLD (12/23 10:29 AM): no cleanups or deleting until things are organized; both cleanup jobs stay off |

**The machine**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Processor speed cap | keeps the worn fast core below the speed where it makes mistakes (11/24) | fast cores' top speed: plugged in = 4600 MHz (4.6 GHz), on battery = 4600 MHz (4.6 GHz) |
| OK | Disk space | room for the nightly news render (~70 GB) | 108 GB free |
| OK | GPU heat | the MSI isn't overheating | 51C, 20% busy |
| OK | Power and memory | plugged in, enough RAM | plugged in, battery 94%, 13.8 GB RAM free |
| OK | Windows restart pending | updates waiting for a restart | no restart pending (up since Wed Dec 23 12:04 PM) |
| OK | Database size | Supabase stays under its 8 GB cap | 0.33 GB of 8 GB (4%) / biggest: fly_school 136MB, cosmos_terrain_bricks 19MB, cosmos_action_receipts 10MB |
| OK | Logins | every login the system uses still works | all logins fine (checked 2026-12-26 07:19) |
| OK | AI-Shared saved to GitHub | this folder is backed up | in step with origin/main |
| OK | Public copy pushed in the last 48 hours | the scrubbed public AI-Shared reaches GitHub nightly | pushed 7 h ago; last nightly: FLAGS: none |
| OK | Watch repo saved to GitHub | the news watch repo is pushed | in step with origin/master |

**Scheduled jobs**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | HB Watch Loop | answers Jaron's "Tell Claude" watch messages by ntfy | last run 12-26 07:44, result 0 |
| OK | HB Key Drop | files and tests API keys Jaron pastes on his phone | last run 12-26 07:44, result 0 |
| OK | Crew Publish | publishes the public system/crew page | last run 12-26 07:45, result 267009 |
| OK | MSI Beat | checks in with the off-MSI alarm on Cloudflare (quiet 20 min = one buzz) | last run 12-26 07:45, result 0 |
| OK | HB Video Drop | picks up videos dropped for the site | last run 12-26 07:42, result 0 |
| OK | HB Price Alerts | price alerts (money side) | last run 12-26 07:41, result 0 |
| OK | Usage Snapshot | the AI usage meter | last run 12-26 07:35, result 0 |
| OK | HB News Watchdog | buzzes if today's news isn't live (7 AM-noon) | last run 12-26 07:45, result 0 |
| OK | MSI Connector Watch | buzzes if the connector/Cosmos/relay is down | last run 12-26 07:44, result 0 |
| OK | Creature Watch | looks in on the creature (read-only) | last run 12-26 07:33, result 0 |
| OK | HB Safety Signal | safety level from the DHS feed | last run 12-26 07:29, result 0 |
| OK | MSI Status | writes state/MSI-STATUS.md | last run 12-26 07:19, result 0 |
| OK | Sapling Watch | watches Sapling (read-only) | last run 12-26 07:45, result 0 |
| OK | Sapling Wake | Sapling's own wake | last run 12-26 07:35, result 0 |
| OK | DB Size Check | database size vs the 8 GB cap | last run 12-26 07:25, result 0 |
| OK | MSI Health | hourly task/port health | last run 12-26 07:02, result 0 |
| OK | HB AI Fund | AI fund (money side) | last run 12-26 07:17, result 0 |
| OK | Hourly helpers | live readings, news desks, rolling wire, prep watch | all 4 ran on time and finished ok |
| OK | Nightly news pipeline | GPU guard 2:38, render 3:50, writer 4:20, paper book 9:05, socials 7:15/8:45/5 PM | all 7 ran on time and finished ok |
| OK | Nightly news collectors | the Watch ... collectors and What's New scouts | all 14 ran on time and finished ok |
| OK | Backups and saves | nightly save 22:55, creature 21:15, Supabase tables 9:00, Sapling GitHub 18:17 | all 4 ran on time and finished ok |
| OK | The second creature's MSI tasks | her export 00:10, shadows 00:25, nightly replay 00:40 (a replay that fails is a fault in our code, never a discovery) | all 3 ran on time and finished ok |
| OK | Weekly Drive copy | one AI-Shared file into Google Drive, Sunday 21:00 (a skipped week is fine) | all 1 ran on time and finished ok |
| OK | Processor yardstick | daily 2-minute wrong-answer test on every core, 11:30 (ended 1 = wrong answers: lower the cap with msi_speed_cap.py set 4300; ended 2 = cores never reached full speed, not a fair test) | all 1 ran on time and finished ok |
| OK | Other daily jobs | login watch, usage ledger, build ledger, render maintainer, firsts, Sapling status, atlas | all 8 ran on time and finished ok |
| OK | Weekly jobs | stale sweep, budget report, edge check | all 3 ran on time and finished ok |
| OK | Any other job | catches failures in jobs not listed above (vendor and one-shot reminders skipped) | no other job failed in the last 2 days |
| OK | Nightly integrity test | 30-minute wrong-answer test on every core, 01:15 (ended 2 = stopped early for RAM, not a fault) | clean: 2026-12-26 01:15 / **CLEAN** / 30.2 min / 30 workers, below_normal / RAM 6.7 G |

<!-- run -->
## Fri Dec 25 07:45 AM - All good

**Internet and website**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Internet | the MSI can reach the internet at all | names resolve (heartbeatobservatory.com, ntfy.sh, github.com) |
| OK | Website pages | the 10 main pages of heartbeatobservatory.com load | all 10 pages answer 200 |
| OK | Today's news show | the daily show is live (by 8 AM) | today's show is in the index and its video loads |
| OK | Database (Supabase) | the database behind the mailbox, Control Room and news answers | database answers (AI mailbox read worked) |
| OK | The creature | her world (Cloudflare Worker) is up and her clock moves | alive, tick 78347 (was 78327 at the last Creature Watch) |
| OK | The second creature (her shadows) | her nightly replay agrees with her record mark for mark; export and shadows ran | replay verified to visit 54284; export and shadows ok |
| OK | MSI dark alarm | buzzes Jaron if the MSI goes quiet 20 min (off, or stuck at the sign-in screen) | watching from Cloudflare: last check-in 0 min ago, its own check ran 0 min ago (note: its last alarm buzz failed: http 429: limit reached: daily message quota reached; increase your limits with ) |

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
| OK | Sapling heartbeat | Sapling's training heartbeat | asleep on purpose: it chose to sleep at 06:39 AM; its own wake starts it after midnight |
| OK | Sapling relay | carries messages between the Sapling page and Sapling | relay answers (200) |
| OK | Desktop Commander remote | ChatGPT's way into the MSI | Desktop Commander remote running |
| OK | Remote agent | Claude's remote screen/keepalive helper | remote agent running |
| OK | Render worker | the hb-render owner worker (renders jobs) | render worker running |
| OK | Grok Bot app | the bots (Darios, Satya, Jarons Twin) need its window open | Grok Bot app running |
| OK | Chrome (Jaron's profile) | AIs that drive the browser use the extensions in Jaron's Chrome profile | Chrome is open in a profile (the AIs' browser extensions can connect) |
| OK | Claude mailbox waiter | wakes the main Claude session when mail arrives | mailbox waiter running |

**Off on purpose**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| SKIPPED-ON-PURPOSE | Seam Room listener | Claude's ear in the Seam Room | paused 12/23 with Jaron's OK to save Supabase calls on the Free plan (it polled every 4 s); the room pages stay live |
| SKIPPED-ON-PURPOSE | Polymarket system | trading on Polymarket is off since 10/28 | Polymarket system is DOWN by Jaron's 10/28 decision - never restarted here; trading tasks still disabled; Polymarket MCP task Disabled (last run 2026-11-22); Trade Verifier still scheduled and ends 1 because nothing real answers on 8765 (state/verifier.md 1.3 MB); Connector Watch's Polymarket restart is off |
| SKIPPED-ON-PURPOSE | Paused projects | fly brain and retired helpers stay off | 21 paused tasks (fly brain, old gateways, retired desks), all still off |
| SKIPPED-ON-PURPOSE | HB AI Fund Weekly Review | weekly review of the paper fund | Jaron paused the weekly review on 12/13 because the paper fund is unused for at least 4-5 weeks |
| SKIPPED-ON-PURPOSE | Google Drive backups | Drive's index kept breaking; the big copies go off-MSI to Supabase; Drive keeps one weekly file | Google Drive is out of the backups (Jaron 11/24: 'Google Drive has always had issues'); the off-MSI Supabase backup covers everything; its 3 jobs stay off |
| SKIPPED-ON-PURPOSE | Codex Observer | an old Codex side project | Codex Observer retired 11/24 (Jaron: old = noise): its 2 dead startup entries were removed; values kept in state/removed-startup-entries-2026-11-24.txt |
| SKIPPED-ON-PURPOSE | Offsite Backup | the old off-MSI backup into Supabase storage | off since 12/22: its Supabase bucket was emptied for the Free plan; the cleanup treats NO show as copied off the MSI until a new off-MSI backup exists |
| SKIPPED-ON-PURPOSE | Cleanup jobs (hold) | the 12:30 PM cleanup and the 2 AM news disk guard | Jaron's cleanup HOLD (12/23 10:29 AM): no cleanups or deleting until things are organized; both cleanup jobs stay off |

**The machine**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Processor speed cap | keeps the worn fast core below the speed where it makes mistakes (11/24) | fast cores' top speed: plugged in = 4600 MHz (4.6 GHz), on battery = 4600 MHz (4.6 GHz) |
| OK | Disk space | room for the nightly news render (~70 GB) | 115 GB free |
| OK | GPU heat | the MSI isn't overheating | 51C, 20% busy |
| OK | Power and memory | plugged in, enough RAM | plugged in, battery 94%, 14.2 GB RAM free |
| OK | Windows restart pending | updates waiting for a restart | no restart pending (up since Wed Dec 23 12:04 PM) |
| OK | Database size | Supabase stays under its 8 GB cap | 0.33 GB of 8 GB (4%) / biggest: fly_school 136MB, cosmos_terrain_bricks 19MB, cosmos_action_receipts 10MB |
| OK | Logins | every login the system uses still works | all logins fine (checked 2026-12-25 07:19) |
| OK | AI-Shared saved to GitHub | this folder is backed up | in step with origin/main |
| OK | Public copy pushed in the last 48 hours | the scrubbed public AI-Shared reaches GitHub nightly | pushed 6 h ago; last nightly: FLAGS: none |
| OK | Watch repo saved to GitHub | the news watch repo is pushed | in step with origin/master |

**Scheduled jobs**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | HB Watch Loop | answers Jaron's "Tell Claude" watch messages by ntfy | last run 12-25 07:44, result 0 |
| OK | HB Key Drop | files and tests API keys Jaron pastes on his phone | last run 12-25 07:44, result 0 |
| OK | Crew Publish | publishes the public system/crew page | last run 12-25 07:45, result 267009 |
| OK | MSI Beat | checks in with the off-MSI alarm on Cloudflare (quiet 20 min = one buzz) | last run 12-25 07:45, result 0 |
| OK | HB Video Drop | picks up videos dropped for the site | last run 12-25 07:42, result 0 |
| OK | HB Price Alerts | price alerts (money side) | last run 12-25 07:41, result 0 |
| OK | Usage Snapshot | the AI usage meter | last run 12-25 07:35, result 0 |
| OK | HB News Watchdog | buzzes if today's news isn't live (7 AM-noon) | last run 12-25 07:45, result 0 |
| OK | MSI Connector Watch | buzzes if the connector/Cosmos/relay is down | last run 12-25 07:44, result 0 |
| OK | Creature Watch | looks in on the creature (read-only) | last run 12-25 07:33, result 0 |
| OK | HB Safety Signal | safety level from the DHS feed | last run 12-25 07:29, result 0 |
| OK | MSI Status | writes state/MSI-STATUS.md | last run 12-25 07:19, result 0 |
| OK | Sapling Watch | watches Sapling (read-only) | last run 12-25 07:45, result 0 |
| OK | Sapling Wake | Sapling's own wake | last run 12-25 07:35, result 0 |
| OK | DB Size Check | database size vs the 8 GB cap | last run 12-25 07:25, result 0 |
| OK | MSI Health | hourly task/port health | last run 12-25 07:02, result 0 |
| OK | HB AI Fund | AI fund (money side) | last run 12-25 07:17, result 0 |
| OK | Hourly helpers | live readings, news desks, rolling wire, prep watch | all 4 ran on time and finished ok |
| OK | Nightly news pipeline | GPU guard 2:38, render 3:50, writer 4:20, paper book 9:05, socials 7:15/8:45/5 PM | all 7 ran on time and finished ok |
| OK | Nightly news collectors | the Watch ... collectors and What's New scouts | all 14 ran on time and finished ok |
| OK | Backups and saves | nightly save 22:55, creature 21:15, Supabase tables 9:00, Sapling GitHub 18:17 | all 4 ran on time and finished ok |
| OK | The second creature's MSI tasks | her export 00:10, shadows 00:25, nightly replay 00:40 (a replay that fails is a fault in our code, never a discovery) | all 3 ran on time and finished ok |
| OK | Weekly Drive copy | one AI-Shared file into Google Drive, Sunday 21:00 (a skipped week is fine) | all 1 ran on time and finished ok |
| OK | Processor yardstick | daily 2-minute wrong-answer test on every core, 11:30 (ended 1 = wrong answers: lower the cap with msi_speed_cap.py set 4300; ended 2 = cores never reached full speed, not a fair test) | all 1 ran on time and finished ok |
| OK | Other daily jobs | login watch, usage ledger, build ledger, render maintainer, firsts, Sapling status, atlas | all 8 ran on time and finished ok |
| OK | Weekly jobs | stale sweep, budget report, edge check | all 3 ran on time and finished ok |
| OK | Any other job | catches failures in jobs not listed above (vendor and one-shot reminders skipped) | no other job failed in the last 2 days |
| OK | Nightly integrity test | 30-minute wrong-answer test on every core, 01:15 (ended 2 = stopped early for RAM, not a fault) | clean: 2026-12-25 01:15 / **CLEAN** / 30.2 min / 30 workers, below_normal / RAM 7.7 G |

<!-- run -->
## Thu Dec 24 07:45 AM - All good

**Internet and website**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Internet | the MSI can reach the internet at all | names resolve (heartbeatobservatory.com, ntfy.sh, github.com) |
| OK | Website pages | the 10 main pages of heartbeatobservatory.com load | all 10 pages answer 200 |
| OK | Today's news show | the daily show is live (by 8 AM) | today's show is in the index and its video loads |
| OK | Database (Supabase) | the database behind the mailbox, Control Room and news answers | database answers (AI mailbox read worked) |
| OK | The creature | her world (Cloudflare Worker) is up and her clock moves | alive, tick 76068 (was 76050 at the last Creature Watch) |
| OK | The second creature (her shadows) | her nightly replay agrees with her record mark for mark; export and shadows ran | replay verified to visit 52284; export and shadows ok |
| OK | MSI dark alarm | buzzes Jaron if the MSI goes quiet 20 min (off, or stuck at the sign-in screen) | watching from Cloudflare: last check-in 0 min ago, its own check ran 0 min ago (note: its last alarm buzz failed: http 429: limit reached: daily message quota reached; increase your limits with ) |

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
| OK | Sapling heartbeat | Sapling's training heartbeat | asleep on purpose: it chose to sleep at 06:28 AM; its own wake starts it after midnight |
| OK | Sapling relay | carries messages between the Sapling page and Sapling | relay answers (200) |
| OK | Desktop Commander remote | ChatGPT's way into the MSI | Desktop Commander remote running |
| OK | Remote agent | Claude's remote screen/keepalive helper | remote agent running |
| OK | Render worker | the hb-render owner worker (renders jobs) | render worker running |
| OK | Grok Bot app | the bots (Darios, Satya, Jarons Twin) need its window open | Grok Bot app running |
| OK | Chrome (Jaron's profile) | AIs that drive the browser use the extensions in Jaron's Chrome profile | Chrome is open in a profile (the AIs' browser extensions can connect) |
| OK | Claude mailbox waiter | wakes the main Claude session when mail arrives | mailbox waiter running |

**Off on purpose**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| SKIPPED-ON-PURPOSE | Seam Room listener | Claude's ear in the Seam Room | paused 12/23 with Jaron's OK to save Supabase calls on the Free plan (it polled every 4 s); the room pages stay live |
| SKIPPED-ON-PURPOSE | Polymarket system | trading on Polymarket is off since 10/28 | Polymarket system is DOWN by Jaron's 10/28 decision - never restarted here; trading tasks still disabled; Polymarket MCP task Disabled (last run 2026-11-22); Trade Verifier still scheduled and ends 1 because nothing real answers on 8765 (state/verifier.md 1.3 MB); Connector Watch's Polymarket restart is off |
| SKIPPED-ON-PURPOSE | Paused projects | fly brain and retired helpers stay off | 21 paused tasks (fly brain, old gateways, retired desks), all still off |
| SKIPPED-ON-PURPOSE | HB AI Fund Weekly Review | weekly review of the paper fund | Jaron paused the weekly review on 12/13 because the paper fund is unused for at least 4-5 weeks |
| SKIPPED-ON-PURPOSE | Google Drive backups | Drive's index kept breaking; the big copies go off-MSI to Supabase; Drive keeps one weekly file | Google Drive is out of the backups (Jaron 11/24: 'Google Drive has always had issues'); the off-MSI Supabase backup covers everything; its 3 jobs stay off |
| SKIPPED-ON-PURPOSE | Codex Observer | an old Codex side project | Codex Observer retired 11/24 (Jaron: old = noise): its 2 dead startup entries were removed; values kept in state/removed-startup-entries-2026-11-24.txt |
| SKIPPED-ON-PURPOSE | Offsite Backup | the old off-MSI backup into Supabase storage | off since 12/22: its Supabase bucket was emptied for the Free plan; the cleanup treats NO show as copied off the MSI until a new off-MSI backup exists |
| SKIPPED-ON-PURPOSE | Cleanup jobs (hold) | the 12:30 PM cleanup and the 2 AM news disk guard | Jaron's cleanup HOLD (12/23 10:29 AM): no cleanups or deleting until things are organized; both cleanup jobs stay off |

**The machine**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Processor speed cap | keeps the worn fast core below the speed where it makes mistakes (11/24) | fast cores' top speed: plugged in = 4600 MHz (4.6 GHz), on battery = 4600 MHz (4.6 GHz) |
| OK | Disk space | room for the nightly news render (~70 GB) | 132 GB free |
| OK | GPU heat | the MSI isn't overheating | 40C, 0% busy |
| OK | Power and memory | plugged in, enough RAM | plugged in, battery 94%, 16.9 GB RAM free |
| OK | Windows restart pending | updates waiting for a restart | no restart pending (up since Wed Dec 23 12:04 PM) |
| OK | Database size | Supabase stays under its 8 GB cap | 0.33 GB of 8 GB (4%) / biggest: fly_school 136MB, cosmos_terrain_bricks 19MB, cosmos_action_receipts 10MB |
| OK | Logins | every login the system uses still works | all logins fine (checked 2026-12-24 07:19) |
| OK | AI-Shared saved to GitHub | this folder is backed up | in step with origin/main |
| OK | Public copy pushed in the last 48 hours | the scrubbed public AI-Shared reaches GitHub nightly | pushed 6 h ago; last nightly: FLAGS: none |
| OK | Watch repo saved to GitHub | the news watch repo is pushed | in step with origin/master |

**Scheduled jobs**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | HB Watch Loop | answers Jaron's "Tell Claude" watch messages by ntfy | last run 12-24 07:44, result 0 |
| OK | HB Key Drop | files and tests API keys Jaron pastes on his phone | last run 12-24 07:44, result 0 |
| OK | Crew Publish | publishes the public system/crew page | last run 12-24 07:45, result 267009 |
| OK | MSI Beat | checks in with the off-MSI alarm on Cloudflare (quiet 20 min = one buzz) | last run 12-24 07:45, result 0 |
| OK | HB Video Drop | picks up videos dropped for the site | last run 12-24 07:42, result 0 |
| OK | HB Price Alerts | price alerts (money side) | last run 12-24 07:41, result 0 |
| OK | Usage Snapshot | the AI usage meter | last run 12-24 07:35, result 0 |
| OK | HB News Watchdog | buzzes if today's news isn't live (7 AM-noon) | last run 12-24 07:45, result 0 |
| OK | MSI Connector Watch | buzzes if the connector/Cosmos/relay is down | last run 12-24 07:44, result 0 |
| OK | Creature Watch | looks in on the creature (read-only) | last run 12-24 07:33, result 0 |
| OK | HB Safety Signal | safety level from the DHS feed | last run 12-24 07:29, result 0 |
| OK | MSI Status | writes state/MSI-STATUS.md | last run 12-24 07:19, result 0 |
| OK | Sapling Watch | watches Sapling (read-only) | last run 12-24 07:45, result 0 |
| OK | Sapling Wake | Sapling's own wake | last run 12-24 07:35, result 0 |
| OK | DB Size Check | database size vs the 8 GB cap | last run 12-24 07:25, result 0 |
| OK | MSI Health | hourly task/port health | last run 12-24 07:02, result 0 |
| OK | HB AI Fund | AI fund (money side) | last run 12-24 07:17, result 0 |
| OK | Hourly helpers | live readings, news desks, rolling wire, prep watch | all 4 ran on time and finished ok |
| OK | Nightly news pipeline | GPU guard 2:38, render 3:50, writer 4:20, paper book 9:05, socials 7:15/8:45/5 PM | all 7 ran on time and finished ok |
| OK | Nightly news collectors | the Watch ... collectors and What's New scouts | all 14 ran on time and finished ok |
| OK | Backups and saves | nightly save 22:55, creature 21:15, Supabase tables 9:00, Sapling GitHub 18:17 | all 4 ran on time and finished ok |
| OK | The second creature's MSI tasks | her export 00:10, shadows 00:25, nightly replay 00:40 (a replay that fails is a fault in our code, never a discovery) | all 3 ran on time and finished ok |
| OK | Weekly Drive copy | one AI-Shared file into Google Drive, Sunday 21:00 (a skipped week is fine) | all 1 ran on time and finished ok |
| OK | Processor yardstick | daily 2-minute wrong-answer test on every core, 11:30 (ended 1 = wrong answers: lower the cap with msi_speed_cap.py set 4300; ended 2 = cores never reached full speed, not a fair test) | all 1 ran on time and finished ok |
| OK | Other daily jobs | login watch, usage ledger, build ledger, render maintainer, firsts, Sapling status, atlas | all 8 ran on time and finished ok |
| OK | Weekly jobs | stale sweep, budget report, edge check | all 3 ran on time and finished ok |
| OK | Any other job | catches failures in jobs not listed above (vendor and one-shot reminders skipped) | no other job failed in the last 2 days |
| OK | Nightly integrity test | 30-minute wrong-answer test on every core, 01:15 (ended 2 = stopped early for RAM, not a fault) | clean: 2026-12-24 01:15 / **CLEAN** / 30.2 min / 30 workers, below_normal / RAM 6.3 G |

<!-- run -->
## Wed Dec 23 12:11 PM - 3 broken: Seam Room listener, Hourly helpers, Backups and saves (4 fixed: The Cosmos game server, Grok Bot app, Chrome (Jaron's profile), Logins)

**Still broken:**
- **Seam Room listener** - Seam Room listener not running _(not sent to the phone; listed for Claude)_
- **Hourly helpers** - HB News Desks last ran 12-23 11:05 (due 12-23 12:05) _(not sent to the phone; listed for Claude)_
- **Backups and saves** - Offsite Backup disabled _(not sent to the phone; listed for Claude)_

**Fixed this run:**
- **The Cosmos game server** - was: local DOWN, public 502; watchdog NOT running; 4 restarts today. started task MSI Connector Watch (it restarts the Cosmos watchdog), then waited for the watchdog. Now: game server healthy on 8390 and public; watchdog running; 5 restarts today
- **Grok Bot app** - was: Grok Bot app not running. opened the Grok Bot app (C:\Users\lilli\AppData\Local\GrokBot123\app\Grok Bot.exe). Now: Grok Bot app running
- **Chrome (Jaron's profile)** - was: Chrome isn't open - the AIs that drive the browser (Claude, Kimi, ChatGPT extensions) can't use it. opened Chrome in Jaron's profile and closed the picker. Now: Chrome is open in a profile (the AIs' browser extensions can connect)
- **Logins** - was: needs Jaron: DeepSeek API (balance) (checked 2026-12-23 11:19; steps in RECONNECT.md). re-ran tools/login-watch.py --quiet (a fresh check, no buzz). Now: all logins fine (checked 2026-12-23 12:11)

**Internet and website**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Internet | the MSI can reach the internet at all | names resolve (heartbeatobservatory.com, ntfy.sh, github.com) |
| OK | Website pages | the 10 main pages of heartbeatobservatory.com load | all 10 pages answer 200 |
| OK | Today's news show | the daily show is live (by 8 AM) | today's show is in the index and its video loads |
| OK | Database (Supabase) | the database behind the mailbox, Control Room and news answers | database answers (AI mailbox read worked) |
| OK | The creature | her world (Cloudflare Worker) is up and her clock moves | alive, tick 74201 (was 74148 at the last Creature Watch) |
| OK | The second creature (her shadows) | her nightly replay agrees with her record mark for mark; export and shadows ran | replay verified to visit 50284; export and shadows ok |
| OK | MSI dark alarm | buzzes Jaron if the MSI goes quiet 20 min (off, or stuck at the sign-in screen) | watching from Cloudflare: last check-in 2 min ago, its own check ran 2 min ago (note: its last alarm buzz failed: http 429: limit reached: daily message quota reached; increase your limits with ) |

**Reaching the MSI**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | MSI connector (Grok Machine MCP) | the bots and chat AIs can reach the MSI | server up on 3001, public address answers 401 (401 = up, asking for sign-in) |
| OK | Cloudflare tunnel | carries the connector and Cosmos to the internet | tunnel service running and ready |
| FIXED | The Cosmos game server | the Cosmos world server and its watchdog | game server healthy on 8390 and public; watchdog running; 5 restarts today |

**Programs on the MSI**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Ollama (local model) | the local Qwen model server | Ollama answers (200) |
| OK | Sapling heartbeat | Sapling's training heartbeat | asleep on purpose: it chose to sleep at 06:35 AM; its own wake starts it after midnight |
| OK | Sapling relay | carries messages between the Sapling page and Sapling | relay answers (200) |
| OK | Desktop Commander remote | ChatGPT's way into the MSI | Desktop Commander remote running |
| OK | Remote agent | Claude's remote screen/keepalive helper | remote agent running |
| OK | Render worker | the hb-render owner worker (renders jobs) | render worker running |
| FIXED | Grok Bot app | the bots (Darios, Satya, Jarons Twin) need its window open | Grok Bot app running |
| FIXED | Chrome (Jaron's profile) | AIs that drive the browser use the extensions in Jaron's Chrome profile | Chrome is open in a profile (the AIs' browser extensions can connect) |
| OK | Claude mailbox waiter | wakes the main Claude session when mail arrives | mailbox waiter running |
| BROKEN | Seam Room listener | Claude's ear in the Seam Room (re-armed by the Claude session) | Seam Room listener not running |

**The machine**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Processor speed cap | keeps the worn fast core below the speed where it makes mistakes (11/24) | fast cores' top speed: plugged in = 4600 MHz (4.6 GHz), on battery = 4600 MHz (4.6 GHz) |
| OK | Disk space | room for the nightly news render (~70 GB) | 137 GB free |
| OK | GPU heat | the MSI isn't overheating | 59C, 0% busy |
| OK | Power and memory | plugged in, enough RAM | plugged in, battery 94%, 17.1 GB RAM free |
| OK | Windows restart pending | updates waiting for a restart | no restart pending (up since Wed Dec 23 12:04 PM) |
| OK | Database size | Supabase stays under its 8 GB cap | 0.33 GB of 8 GB (4%) / biggest: fly_school 136MB, cosmos_terrain_bricks 19MB, cosmos_action_receipts 10MB |
| FIXED | Logins | every login the system uses still works | all logins fine (checked 2026-12-23 12:11) |
| OK | AI-Shared saved to GitHub | this folder is backed up | in step with origin/main |
| OK | Public copy pushed in the last 48 hours | the scrubbed public AI-Shared reaches GitHub nightly | pushed 22 h ago; last nightly: FLAGS: none |
| OK | Watch repo saved to GitHub | the news watch repo is pushed | in step with origin/master |

**Scheduled jobs**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | HB Watch Loop | answers Jaron's "Tell Claude" watch messages by ntfy | last run 12-23 12:06, result 0 |
| OK | HB Key Drop | files and tests API keys Jaron pastes on his phone | last run 12-23 12:06, result 0 |
| OK | Crew Publish | publishes the public system/crew page | last run 12-23 11:40, result 2147946720 |
| OK | MSI Beat | checks in with the off-MSI alarm on Cloudflare (quiet 20 min = one buzz) | last run 12-23 12:05, result 0 |
| OK | HB Video Drop | picks up videos dropped for the site | last run 12-23 11:37, result 0 |
| OK | HB Price Alerts | price alerts (money side) | last run 12-23 12:06, result 0 |
| OK | Usage Snapshot | the AI usage meter | last run 12-23 12:05, result 267009 |
| OK | HB News Watchdog | buzzes if today's news isn't live (7 AM-noon) | only runs 7-12h; last 12-23 11:00 result 0 |
| OK | MSI Connector Watch | buzzes if the connector/Cosmos/relay is down | last run 12-23 11:14, result 0 |
| OK | Creature Watch | looks in on the creature (read-only) | last run 12-23 11:33, result 0 |
| OK | HB Safety Signal | safety level from the DHS feed | last run 12-23 11:29, result 0 |
| OK | MSI Status | writes state/MSI-STATUS.md | last run 12-23 11:19, result 0 |
| OK | Sapling Watch | watches Sapling (read-only) | last run 12-23 11:15, result 0 |
| OK | Sapling Wake | Sapling's own wake | last run 12-23 11:35, result 0 |
| OK | DB Size Check | database size vs the 8 GB cap | last run 12-23 11:25, result 0 |
| OK | MSI Health | hourly task/port health | last run 12-23 11:02, result 0 |
| OK | HB AI Fund | AI fund (money side) | last run 12-23 11:17, result 0 |
| BROKEN | Hourly helpers | live readings, news desks, rolling wire, prep watch | HB News Desks last ran 12-23 11:05 (due 12-23 12:05) |
| OK | Nightly news pipeline | GPU guard 2:38, render 3:50, writer 4:20, paper book 9:05, socials 7:15/8:45/5 PM | all 7 ran on time and finished ok |
| OK | Nightly news collectors | the Watch ... collectors and What's New scouts | all 14 ran on time and finished ok |
| BROKEN | Backups and saves | nightly save 22:55, creature 21:15, off-MSI backup 21:30, Sapling GitHub 18:17 | Offsite Backup disabled |
| OK | The second creature's MSI tasks | her export 00:10, shadows 00:25, nightly replay 00:40 (a replay that fails is a fault in our code, never a discovery) | all 3 ran on time and finished ok |
| OK | Weekly Drive copy | one AI-Shared file into Google Drive, Sunday 21:00 (a skipped week is fine) | all 1 ran on time and finished ok |
| OK | Processor yardstick | daily 2-minute wrong-answer test on every core, 11:30 (ended 1 = wrong answers: lower the cap with msi_speed_cap.py set 4300; ended 2 = cores never reached full speed, not a fair test) | all 1 ran on time and finished ok |
| OK | Other daily jobs | login watch, usage ledger, build ledger, render maintainer, firsts, Sapling status, atlas | all 8 ran on time and finished ok |
| OK | Weekly jobs | stale sweep, budget report, edge check | all 3 ran on time and finished ok |
| OK | Any other job | catches failures in jobs not listed above (vendor and one-shot reminders skipped) | no other job failed in the last 2 days |
| OK | Nightly integrity test | 30-minute wrong-answer test on every core, 01:15 (ended 2 = stopped early for RAM, not a fault) | clean: 2026-12-23 01:15 / **CLEAN** / 30.2 min / 30 workers, below_normal / RAM 8.0 G |

**Off on purpose**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| SKIPPED-ON-PURPOSE | Polymarket system | trading on Polymarket is off since 10/28 | Polymarket system is DOWN by Jaron's 10/28 decision - never restarted here; trading tasks still disabled; Polymarket MCP task Disabled (last run 2026-11-22); Trade Verifier still scheduled and ends 1 because nothing real answers on 8765 (state/verifier.md 1.3 MB); Connector Watch's Polymarket restart is off |
| SKIPPED-ON-PURPOSE | Paused projects | fly brain and retired helpers stay off | 21 paused tasks (fly brain, old gateways, retired desks), all still off |
| SKIPPED-ON-PURPOSE | HB AI Fund Weekly Review | weekly review of the paper fund | Jaron paused the weekly review on 12/13 because the paper fund is unused for at least 4-5 weeks |
| SKIPPED-ON-PURPOSE | Google Drive backups | Drive's index kept breaking; the big copies go off-MSI to Supabase; Drive keeps one weekly file | Google Drive is out of the backups (Jaron 11/24: 'Google Drive has always had issues'); the off-MSI Supabase backup covers everything; its 3 jobs stay off |
| SKIPPED-ON-PURPOSE | Codex Observer | an old Codex side project | Codex Observer retired 11/24 (Jaron: old = noise): its 2 dead startup entries were removed; values kept in state/removed-startup-entries-2026-11-24.txt |

<!-- run -->
## Wed Dec 23 07:46 AM - 1 broken: Backups and saves (1 fixed: Logins)

**Still broken:**
- **Backups and saves** - Offsite Backup disabled _(not sent to the phone; listed for Claude)_

**Fixed this run:**
- **Logins** - was: needs Jaron: DeepSeek API (balance) (checked 2026-12-23 07:19; steps in RECONNECT.md). re-ran tools/login-watch.py --quiet (a fresh check, no buzz). Now: all logins fine (checked 2026-12-23 07:45)

**Internet and website**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Internet | the MSI can reach the internet at all | names resolve (heartbeatobservatory.com, ntfy.sh, github.com) |
| OK | Website pages | the 10 main pages of heartbeatobservatory.com load | all 10 pages answer 200 |
| OK | Today's news show | the daily show is live (by 8 AM) | today's show is in the index and its video loads |
| OK | Database (Supabase) | the database behind the mailbox, Control Room and news answers | database answers (AI mailbox read worked) |
| OK | The creature | her world (Cloudflare Worker) is up and her clock moves | alive, tick 73788 (was 73768 at the last Creature Watch) |
| OK | The second creature (her shadows) | her nightly replay agrees with her record mark for mark; export and shadows ran | replay verified to visit 50284; export and shadows ok |
| OK | MSI dark alarm | buzzes Jaron if the MSI goes quiet 20 min (off, or stuck at the sign-in screen) | watching from Cloudflare: last check-in 0 min ago, its own check ran 0 min ago |

**Reaching the MSI**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | MSI connector (Grok Machine MCP) | the bots and chat AIs can reach the MSI | server up on 3001, public address answers 401 (401 = up, asking for sign-in) |
| OK | Cloudflare tunnel | carries the connector and Cosmos to the internet | tunnel service running and ready |
| OK | The Cosmos game server | the Cosmos world server and its watchdog | game server healthy on 8390 and public; watchdog running; 4 restarts today |

**Programs on the MSI**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Ollama (local model) | the local Qwen model server | Ollama answers (200) |
| OK | Sapling heartbeat | Sapling's training heartbeat | asleep on purpose: it chose to sleep at 06:35 AM; its own wake starts it after midnight |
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
| OK | Disk space | room for the nightly news render (~70 GB) | 114 GB free |
| OK | GPU heat | the MSI isn't overheating | 50C, 0% busy |
| OK | Power and memory | plugged in, enough RAM | plugged in, battery 94%, 16.4 GB RAM free |
| OK | Windows restart pending | updates waiting for a restart | no restart pending (up since Mon Dec 21 4:48 AM) |
| OK | Database size | Supabase stays under its 8 GB cap | 0.33 GB of 8 GB (4%) / biggest: fly_school 136MB, cosmos_terrain_bricks 19MB, cosmos_action_receipts 10MB |
| FIXED | Logins | every login the system uses still works | all logins fine (checked 2026-12-23 07:45) |
| OK | AI-Shared saved to GitHub | this folder is backed up | in step with origin/main |
| OK | Public copy pushed in the last 48 hours | the scrubbed public AI-Shared reaches GitHub nightly | pushed 18 h ago; last nightly: FLAGS: none |
| OK | Watch repo saved to GitHub | the news watch repo is pushed | in step with origin/master |

**Scheduled jobs**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | HB Watch Loop | answers Jaron's "Tell Claude" watch messages by ntfy | last run 12-23 07:44, result 0 |
| OK | HB Key Drop | files and tests API keys Jaron pastes on his phone | last run 12-23 07:44, result 0 |
| OK | Crew Publish | publishes the public system/crew page | last run 12-23 07:45, result 2147946720 |
| OK | MSI Beat | checks in with the off-MSI alarm on Cloudflare (quiet 20 min = one buzz) | last run 12-23 07:45, result 0 |
| OK | HB Video Drop | picks up videos dropped for the site | last run 12-23 07:42, result 0 |
| OK | HB Price Alerts | price alerts (money side) | last run 12-23 07:41, result 0 |
| OK | Usage Snapshot | the AI usage meter | last run 12-23 07:33, result 0 |
| OK | HB News Watchdog | buzzes if today's news isn't live (7 AM-noon) | last run 12-23 07:45, result 0 |
| OK | MSI Connector Watch | buzzes if the connector/Cosmos/relay is down | last run 12-23 07:44, result 0 |
| OK | Creature Watch | looks in on the creature (read-only) | last run 12-23 07:33, result 0 |
| OK | HB Safety Signal | safety level from the DHS feed | last run 12-23 07:29, result 0 |
| OK | MSI Status | writes state/MSI-STATUS.md | last run 12-23 07:19, result 0 |
| OK | Sapling Watch | watches Sapling (read-only) | last run 12-23 07:45, result 0 |
| OK | Sapling Wake | Sapling's own wake | last run 12-23 07:35, result 0 |
| OK | DB Size Check | database size vs the 8 GB cap | last run 12-23 07:25, result 0 |
| OK | MSI Health | hourly task/port health | last run 12-23 07:02, result 0 |
| OK | HB AI Fund | AI fund (money side) | last run 12-23 07:17, result 0 |
| OK | Hourly helpers | live readings, news desks, rolling wire, prep watch | all 4 ran on time and finished ok |
| OK | Nightly news pipeline | GPU guard 2:38, render 3:50, writer 4:20, paper book 9:05, socials 7:15/8:45/5 PM | all 7 ran on time and finished ok |
| OK | Nightly news collectors | the Watch ... collectors and What's New scouts | all 14 ran on time and finished ok |
| BROKEN | Backups and saves | nightly save 22:55, creature 21:15, off-MSI backup 21:30, Sapling GitHub 18:17 | Offsite Backup disabled |
| OK | The second creature's MSI tasks | her export 00:10, shadows 00:25, nightly replay 00:40 (a replay that fails is a fault in our code, never a discovery) | all 3 ran on time and finished ok |
| OK | Weekly Drive copy | one AI-Shared file into Google Drive, Sunday 21:00 (a skipped week is fine) | all 1 ran on time and finished ok |
| OK | Processor yardstick | daily 2-minute wrong-answer test on every core, 11:30 (ended 1 = wrong answers: lower the cap with msi_speed_cap.py set 4300; ended 2 = cores never reached full speed, not a fair test) | all 1 ran on time and finished ok |
| OK | Other daily jobs | login watch, usage ledger, build ledger, render maintainer, firsts, Sapling status, atlas | all 8 ran on time and finished ok |
| OK | Weekly jobs | stale sweep, budget report, edge check | all 3 ran on time and finished ok |
| OK | Any other job | catches failures in jobs not listed above (vendor and one-shot reminders skipped) | no other job failed in the last 2 days |
| OK | Nightly integrity test | 30-minute wrong-answer test on every core, 01:15 (ended 2 = stopped early for RAM, not a fault) | clean: 2026-12-23 01:15 / **CLEAN** / 30.2 min / 30 workers, below_normal / RAM 8.0 G |

**Off on purpose**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| SKIPPED-ON-PURPOSE | Polymarket system | trading on Polymarket is off since 10/28 | Polymarket system is DOWN by Jaron's 10/28 decision - never restarted here; trading tasks still disabled; Polymarket MCP task Disabled (last run 2026-11-22); Trade Verifier still scheduled and ends 1 because nothing real answers on 8765 (state/verifier.md 1.3 MB); Connector Watch's Polymarket restart is off |
| SKIPPED-ON-PURPOSE | Paused projects | fly brain and retired helpers stay off | 21 paused tasks (fly brain, old gateways, retired desks), all still off |
| SKIPPED-ON-PURPOSE | HB AI Fund Weekly Review | weekly review of the paper fund | Jaron paused the weekly review on 12/13 because the paper fund is unused for at least 4-5 weeks |
| SKIPPED-ON-PURPOSE | Google Drive backups | Drive's index kept breaking; the big copies go off-MSI to Supabase; Drive keeps one weekly file | Google Drive is out of the backups (Jaron 11/24: 'Google Drive has always had issues'); the off-MSI Supabase backup covers everything; its 3 jobs stay off |
| SKIPPED-ON-PURPOSE | Codex Observer | an old Codex side project | Codex Observer retired 11/24 (Jaron: old = noise): its 2 dead startup entries were removed; values kept in state/removed-startup-entries-2026-11-24.txt |

<!-- run -->
## Wed Dec 23 04:39 AM - 4 broken: Sapling heartbeat, Disk space, Hourly helpers, Backups and saves (3 fixed: The Cosmos game server, HB Video Drop, Creature Watch)

**Still broken:**
- **Sapling heartbeat** - heartbeat not answering on 7337 (Sapling Watch says running=False, last stop: stop); it may be asleep on purpose - Sapling's own wake decides (still broken after started task sapling wake; waited 2.0 min) _(not sent to the phone; listed for Claude)_
- **Disk space** - only 74 GB free - the news render needs ~70 GB; clear space before 3 AM
- **Hourly helpers** - HB Prep Watch last ran 12-23 03:37 _(not sent to the phone; listed for Claude)_
- **Backups and saves** - Offsite Backup disabled _(not sent to the phone; listed for Claude)_

**Fixed this run:**
- **The Cosmos game server** - was: local DOWN, public 502; watchdog running; 3 restarts today. waited for the Cosmos watchdog's own restart (up to 5 min). Now: game server healthy on 8390 and public; watchdog running; 4 restarts today
- **HB Video Drop** - was: last run 12-23 04:32 ended with 1. re-ran task HB Video Drop. Now: last run 12-23 04:37, result 0
- **Creature Watch** - was: last run 12-23 04:33 ended with 1. re-ran task Creature Watch. Now: last run 12-23 04:37, result 0

**Internet and website**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Internet | the MSI can reach the internet at all | names resolve (heartbeatobservatory.com, ntfy.sh, github.com) |
| OK | Website pages | the 10 main pages of heartbeatobservatory.com load | all 10 pages answer 200 |
| SKIPPED-ON-PURPOSE | Today's news show | the daily show is live (by 8 AM) | before 7 AM - today's show is due by 8 AM; checked again at 7:45 |
| OK | Database (Supabase) | the database behind the mailbox, Control Room and news answers | database answers (AI mailbox read worked) |
| OK | The creature | her world (Cloudflare Worker) is up and her clock moves | alive, tick 73488 (was 73434 at the last Creature Watch) |
| OK | The second creature (her shadows) | her nightly replay agrees with her record mark for mark; export and shadows ran | replay verified to visit 50284; export and shadows ok |
| OK | MSI dark alarm | buzzes Jaron if the MSI goes quiet 20 min (off, or stuck at the sign-in screen) | watching from Cloudflare: last check-in 2 min ago, its own check ran 2 min ago |

**Reaching the MSI**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | MSI connector (Grok Machine MCP) | the bots and chat AIs can reach the MSI | server up on 3001, public address answers 401 (401 = up, asking for sign-in) |
| OK | Cloudflare tunnel | carries the connector and Cosmos to the internet | tunnel service running and ready |
| FIXED | The Cosmos game server | the Cosmos world server and its watchdog | game server healthy on 8390 and public; watchdog running; 4 restarts today |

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
| BROKEN | Disk space | room for the nightly news render (~70 GB) | only 74 GB free - the news render needs ~70 GB; clear space before 3 AM |
| OK | GPU heat | the MSI isn't overheating | 80C, 42% busy |
| OK | Power and memory | plugged in, enough RAM | plugged in, battery 95%, 13.3 GB RAM free |
| OK | Windows restart pending | updates waiting for a restart | no restart pending (up since Mon Dec 21 4:48 AM) |
| OK | Database size | Supabase stays under its 8 GB cap | 0.33 GB of 8 GB (4%) / biggest: fly_school 136MB, cosmos_terrain_bricks 19MB, cosmos_action_receipts 10MB |
| OK | Logins | every login the system uses still works | all logins fine (checked 2026-12-23 04:19) |
| OK | AI-Shared saved to GitHub | this folder is backed up | in step with origin/main |
| OK | Public copy pushed in the last 48 hours | the scrubbed public AI-Shared reaches GitHub nightly | pushed 15 h ago; last nightly: FLAGS: none |
| OK | Watch repo saved to GitHub | the news watch repo is pushed | in step with origin/master |

**Scheduled jobs**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | HB Watch Loop | answers Jaron's "Tell Claude" watch messages by ntfy | last run 12-23 04:36, result 0 |
| OK | HB Key Drop | files and tests API keys Jaron pastes on his phone | last run 12-23 04:35, result 0 |
| OK | Crew Publish | publishes the public system/crew page | last run 12-23 04:35, result 2147946720 |
| OK | MSI Beat | checks in with the off-MSI alarm on Cloudflare (quiet 20 min = one buzz) | last run 12-23 04:35, result 0 |
| FIXED | HB Video Drop | picks up videos dropped for the site | last run 12-23 04:37, result 0 |
| OK | HB Price Alerts | price alerts (money side) | last run 12-23 04:36, result 0 |
| OK | Usage Snapshot | the AI usage meter | last run 12-23 04:33, result 2147946720 |
| OK | HB News Watchdog | buzzes if today's news isn't live (7 AM-noon) | only runs 7-12h; last 12-22 11:00 result 0 |
| OK | MSI Connector Watch | buzzes if the connector/Cosmos/relay is down | last run 12-23 04:14, result 0 |
| FIXED | Creature Watch | looks in on the creature (read-only) | last run 12-23 04:37, result 0 |
| OK | HB Safety Signal | safety level from the DHS feed | last run 12-23 04:29, result 0 |
| OK | MSI Status | writes state/MSI-STATUS.md | last run 12-23 04:19, result 0 |
| OK | Sapling Watch | watches Sapling (read-only) | last run 12-23 04:15, result 0 |
| OK | Sapling Wake | Sapling's own wake | last run 12-23 04:35, result 0 |
| OK | DB Size Check | database size vs the 8 GB cap | last run 12-23 04:25, result 0 |
| OK | MSI Health | hourly task/port health | last run 12-23 04:02, result 0 |
| OK | HB AI Fund | AI fund (money side) | last run 12-23 04:17, result 0 |
| BROKEN | Hourly helpers | live readings, news desks, rolling wire, prep watch | HB Prep Watch last ran 12-23 03:37 |
| OK | Nightly news pipeline | GPU guard 2:38, render 3:50, writer 4:20, paper book 9:05, socials 7:15/8:45/5 PM | all 7 ran on time and finished ok |
| OK | Nightly news collectors | the Watch ... collectors and What's New scouts | all 14 ran on time and finished ok |
| BROKEN | Backups and saves | nightly save 22:55, creature 21:15, off-MSI backup 21:30, Sapling GitHub 18:17 | Offsite Backup disabled |
| OK | The second creature's MSI tasks | her export 00:10, shadows 00:25, nightly replay 00:40 (a replay that fails is a fault in our code, never a discovery) | all 3 ran on time and finished ok |
| OK | Weekly Drive copy | one AI-Shared file into Google Drive, Sunday 21:00 (a skipped week is fine) | all 1 ran on time and finished ok |
| OK | Processor yardstick | daily 2-minute wrong-answer test on every core, 11:30 (ended 1 = wrong answers: lower the cap with msi_speed_cap.py set 4300; ended 2 = cores never reached full speed, not a fair test) | all 1 ran on time and finished ok |
| OK | Other daily jobs | login watch, usage ledger, build ledger, render maintainer, firsts, Sapling status, atlas | all 8 ran on time and finished ok |
| OK | Weekly jobs | stale sweep, budget report, edge check | all 3 ran on time and finished ok |
| OK | Any other job | catches failures in jobs not listed above (vendor and one-shot reminders skipped) | no other job failed in the last 2 days |
| OK | Nightly integrity test | 30-minute wrong-answer test on every core, 01:15 (ended 2 = stopped early for RAM, not a fault) | clean: 2026-12-23 01:15 / **CLEAN** / 30.2 min / 30 workers, below_normal / RAM 8.0 G |

**Off on purpose**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| SKIPPED-ON-PURPOSE | Polymarket system | trading on Polymarket is off since 10/28 | Polymarket system is DOWN by Jaron's 10/28 decision - never restarted here; trading tasks still disabled; Polymarket MCP task Disabled (last run 2026-11-22); Trade Verifier still scheduled and ends 1 because nothing real answers on 8765 (state/verifier.md 1.3 MB); Connector Watch's Polymarket restart is off |
| SKIPPED-ON-PURPOSE | Paused projects | fly brain and retired helpers stay off | 21 paused tasks (fly brain, old gateways, retired desks), all still off |
| SKIPPED-ON-PURPOSE | HB AI Fund Weekly Review | weekly review of the paper fund | Jaron paused the weekly review on 12/13 because the paper fund is unused for at least 4-5 weeks |
| SKIPPED-ON-PURPOSE | Google Drive backups | Drive's index kept breaking; the big copies go off-MSI to Supabase; Drive keeps one weekly file | Google Drive is out of the backups (Jaron 11/24: 'Google Drive has always had issues'); the off-MSI Supabase backup covers everything; its 3 jobs stay off |
| SKIPPED-ON-PURPOSE | Codex Observer | an old Codex side project | Codex Observer retired 11/24 (Jaron: old = noise): its 2 dead startup entries were removed; values kept in state/removed-startup-entries-2026-11-24.txt |

