# Everything check - is every part of the MSI OK? (newest run on top)

Runs by itself: daily 7:45 AM, after a restart, and when the network comes back (task "All Systems Check", tools/all_systems_check.py). It restarts only what is safe, through each part's own task, and buzzes Jaron only if something is still broken after that. `--why` lists every check.

<!-- run -->
## Fri Jan 01 07:45 AM - All good

**Internet and website**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Internet | the MSI can reach the internet at all | names resolve (heartbeatobservatory.com, ntfy.sh, github.com) |
| OK | Website pages | the 10 main pages of heartbeatobservatory.com load | all 10 pages answer 200 |
| OK | Today's news show | the daily show is live (by 8 AM) | today's show is in the index and its video loads |
| OK | Database (Supabase) | the database behind the mailbox, Control Room and news answers | database answers (AI mailbox read worked) |
| OK | The creature | her world (Cloudflare Worker) is up and her clock moves | alive, tick 94305 (was 94286 at the last Creature Watch) |
| OK | The second creature (her shadows) | her nightly replay agrees with her record mark for mark; export and shadows ran | replay verified to visit 68284; export and shadows ok |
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
| OK | Sapling heartbeat | Sapling's training heartbeat | asleep on purpose: it chose to sleep at 05:39 AM; its own wake starts it after midnight |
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
| OK | Disk space | room to work (80 GB only if Unreal is back on) | 85 GB free |
| OK | GPU heat | the MSI isn't overheating | 48C, 12% busy |
| OK | Power and memory | plugged in, enough RAM | plugged in, battery 93%, 8.5 GB RAM free |
| OK | Windows restart pending | updates waiting for a restart | no restart pending (up since Wed Dec 23 12:04 PM) |
| OK | Database size | Supabase stays under its 8 GB cap | 0.34 GB of 8 GB (4%) / biggest: fly_school 136MB, cosmos_terrain_bricks 19MB, cosmos_action_receipts 10MB |
| OK | Logins | every login the system uses still works | all logins fine (checked 2027-01-01 07:19) |
| OK | AI-Shared saved to GitHub | this folder is backed up | in step with origin/main |
| OK | Public copy pushed in the last 48 hours | the scrubbed public AI-Shared reaches GitHub nightly | pushed 6 h ago; last nightly: FLAGS: none |
| OK | Watch repo saved to GitHub | the news watch repo is pushed | in step with origin/master |

**Scheduled jobs**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | HB Watch Loop | answers Jaron's "Tell Claude" watch messages by ntfy | last run 01-01 07:44, result 0 |
| OK | HB Key Drop | files and tests API keys Jaron pastes on his phone | last run 01-01 07:44, result 0 |
| OK | Crew Publish | publishes the public system/crew page | last run 01-01 07:45, result 267009 |
| OK | MSI Beat | checks in with the off-MSI alarm on Cloudflare (quiet 20 min = one buzz) | last run 01-01 07:45, result 0 |
| OK | HB Video Drop | picks up videos dropped for the site | last run 01-01 07:42, result 0 |
| OK | HB Price Alerts | price alerts (money side) | last run 01-01 07:41, result 0 |
| OK | Usage Snapshot | the AI usage meter | last run 01-01 07:35, result 0 |
| OK | HB News Watchdog | buzzes if today's news isn't live (7 AM-noon) | last run 01-01 07:45, result 0 |
| OK | MSI Connector Watch | buzzes if the connector/Cosmos/relay is down | last run 01-01 07:44, result 0 |
| OK | Creature Watch | looks in on the creature (read-only) | last run 01-01 07:33, result 0 |
| OK | HB Safety Signal | safety level from the DHS feed | last run 01-01 07:29, result 0 |
| OK | MSI Status | writes state/MSI-STATUS.md | last run 01-01 07:19, result 0 |
| OK | Sapling Watch | watches Sapling (read-only) | last run 01-01 07:45, result 0 |
| OK | Sapling Wake | Sapling's own wake | last run 01-01 07:35, result 0 |
| OK | DB Size Check | database size vs the 8 GB cap | last run 01-01 07:25, result 0 |
| OK | MSI Health | hourly task/port health | last run 01-01 07:02, result 0 |
| OK | HB AI Fund | AI fund (money side) | last run 01-01 07:17, result 0 |
| OK | Hourly helpers | live readings, news desks, rolling wire, prep watch | all 4 ran on time and finished ok |
| OK | Nightly news pipeline | GPU guard 2:38, render 3:50, writer 4:20, Near and Far 4:35 (after PUBLISHED), paper book 9:05, socials 7:15/8:45/5 PM | all 8 ran on time and finished ok |
| OK | Nightly news collectors | the Watch ... collectors and What's New scouts | all 14 ran on time and finished ok |
| OK | Backups and saves | nightly save 22:55, creature 21:15, Supabase tables 9:00, Sapling GitHub 18:17 | all 4 ran on time and finished ok |
| OK | The second creature's MSI tasks | her export 00:10, shadows 00:25, nightly replay 00:40 (a replay that fails is a fault in our code, never a discovery) | all 3 ran on time and finished ok |
| OK | Weekly Drive copy | one AI-Shared file into Google Drive, Sunday 21:00 (a skipped week is fine) | all 1 ran on time and finished ok |
| OK | Processor yardstick | daily 2-minute wrong-answer test on every core, 11:30 (ended 1 = wrong answers: lower the cap with msi_speed_cap.py set 4300; ended 2 = cores never reached full speed, not a fair test) | all 1 ran on time and finished ok |
| OK | Other daily jobs | login watch, usage ledger, build ledger, render maintainer, firsts, Sapling status, atlas | all 8 ran on time and finished ok |
| OK | Weekly jobs | stale sweep, budget report, edge check | all 3 ran on time and finished ok |
| OK | Any other job | catches failures in jobs not listed above (vendor and one-shot reminders skipped) | no other job failed in the last 2 days |
| OK | Nightly integrity test | 30-minute wrong-answer test on every core, 01:15 (ended 2 = stopped early for RAM, not a fault) | stopped early to give RAM back (by design), 0 wrong answers in the part it ran: 2027-01-01 01:15 / **INCOMPLETE** / 0.2 min / 30 workers, below_normal / RAM 0 |

<!-- run -->
## Thu Dec 31 07:45 AM - 2 broken: Backups and saves, Nightly integrity test

**Still broken:**
- **Backups and saves** - HB Supabase Nightly Tables ended 1 (12-30 09:00) _(not sent to the phone; listed for Claude)_
- **Nightly integrity test** - WRONG ANSWERS in the nightly test: - 2026-12-31 01:15 | **WRONG ANSWERS** | 0.2 min | 30 workers, below_normal | RAM 0.5 GB, 11 passes (1 GB checked) | 0 CPU answers | disk 0.0 GB written+read (n _(not sent to the phone; listed for Claude)_

**Internet and website**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Internet | the MSI can reach the internet at all | names resolve (heartbeatobservatory.com, ntfy.sh, github.com) |
| OK | Website pages | the 10 main pages of heartbeatobservatory.com load | all 10 pages answer 200 |
| OK | Today's news show | the daily show is live (by 8 AM) | today's show is in the index and its video loads |
| OK | Database (Supabase) | the database behind the mailbox, Control Room and news answers | database answers (AI mailbox read worked) |
| OK | The creature | her world (Cloudflare Worker) is up and her clock moves | alive, tick 92025 (was 92005 at the last Creature Watch) |
| OK | The second creature (her shadows) | her nightly replay agrees with her record mark for mark; export and shadows ran | replay verified to visit 66284; export and shadows ok |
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
| OK | Sapling heartbeat | Sapling's training heartbeat | asleep on purpose: it chose to sleep at 05:32 AM; its own wake starts it after midnight |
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
| OK | Disk space | room to work (80 GB only if Unreal is back on) | 85 GB free |
| OK | GPU heat | the MSI isn't overheating | 53C, 20% busy |
| OK | Power and memory | plugged in, enough RAM | plugged in, battery 93%, 5.0 GB RAM free |
| OK | Windows restart pending | updates waiting for a restart | no restart pending (up since Wed Dec 23 12:04 PM) |
| OK | Database size | Supabase stays under its 8 GB cap | 0.34 GB of 8 GB (4%) / biggest: fly_school 136MB, cosmos_terrain_bricks 19MB, cosmos_action_receipts 10MB |
| OK | Logins | every login the system uses still works | all logins fine (checked 2026-12-31 07:19) |
| OK | AI-Shared saved to GitHub | this folder is backed up | in step with origin/main |
| OK | Public copy pushed in the last 48 hours | the scrubbed public AI-Shared reaches GitHub nightly | pushed 6 h ago; last nightly: FLAGS: none |
| OK | Watch repo saved to GitHub | the news watch repo is pushed | in step with origin/master |

**Scheduled jobs**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | HB Watch Loop | answers Jaron's "Tell Claude" watch messages by ntfy | last run 12-31 07:44, result 0 |
| OK | HB Key Drop | files and tests API keys Jaron pastes on his phone | last run 12-31 07:44, result 0 |
| OK | Crew Publish | publishes the public system/crew page | last run 12-31 07:45, result 267009 |
| OK | MSI Beat | checks in with the off-MSI alarm on Cloudflare (quiet 20 min = one buzz) | last run 12-31 07:45, result 0 |
| OK | HB Video Drop | picks up videos dropped for the site | last run 12-31 07:42, result 0 |
| OK | HB Price Alerts | price alerts (money side) | last run 12-31 07:41, result 0 |
| OK | Usage Snapshot | the AI usage meter | last run 12-31 07:35, result 0 |
| OK | HB News Watchdog | buzzes if today's news isn't live (7 AM-noon) | last run 12-31 07:45, result 0 |
| OK | MSI Connector Watch | buzzes if the connector/Cosmos/relay is down | last run 12-31 07:44, result 0 |
| OK | Creature Watch | looks in on the creature (read-only) | last run 12-31 07:33, result 0 |
| OK | HB Safety Signal | safety level from the DHS feed | last run 12-31 07:29, result 0 |
| OK | MSI Status | writes state/MSI-STATUS.md | last run 12-31 07:19, result 0 |
| OK | Sapling Watch | watches Sapling (read-only) | last run 12-31 07:45, result 0 |
| OK | Sapling Wake | Sapling's own wake | last run 12-31 07:35, result 0 |
| OK | DB Size Check | database size vs the 8 GB cap | last run 12-31 07:25, result 0 |
| OK | MSI Health | hourly task/port health | last run 12-31 07:02, result 0 |
| OK | HB AI Fund | AI fund (money side) | last run 12-31 07:17, result 0 |
| OK | Hourly helpers | live readings, news desks, rolling wire, prep watch | all 4 ran on time and finished ok |
| OK | Nightly news pipeline | GPU guard 2:38, render 3:50, writer 4:20, Near and Far 4:35 (after PUBLISHED), paper book 9:05, socials 7:15/8:45/5 PM | all 8 ran on time and finished ok |
| OK | Nightly news collectors | the Watch ... collectors and What's New scouts | all 14 ran on time and finished ok |
| BROKEN | Backups and saves | nightly save 22:55, creature 21:15, Supabase tables 9:00, Sapling GitHub 18:17 | HB Supabase Nightly Tables ended 1 (12-30 09:00) |
| OK | The second creature's MSI tasks | her export 00:10, shadows 00:25, nightly replay 00:40 (a replay that fails is a fault in our code, never a discovery) | all 3 ran on time and finished ok |
| OK | Weekly Drive copy | one AI-Shared file into Google Drive, Sunday 21:00 (a skipped week is fine) | all 1 ran on time and finished ok |
| OK | Processor yardstick | daily 2-minute wrong-answer test on every core, 11:30 (ended 1 = wrong answers: lower the cap with msi_speed_cap.py set 4300; ended 2 = cores never reached full speed, not a fair test) | all 1 ran on time and finished ok |
| OK | Other daily jobs | login watch, usage ledger, build ledger, render maintainer, firsts, Sapling status, atlas | all 8 ran on time and finished ok |
| OK | Weekly jobs | stale sweep, budget report, edge check | all 3 ran on time and finished ok |
| OK | Any other job | catches failures in jobs not listed above (vendor and one-shot reminders skipped) | no other job failed in the last 2 days |
| BROKEN | Nightly integrity test | 30-minute wrong-answer test on every core, 01:15 (ended 2 = stopped early for RAM, not a fault) | WRONG ANSWERS in the nightly test: - 2026-12-31 01:15 / **WRONG ANSWERS** / 0.2 min / 30 workers, below_normal / RAM 0.5 GB, 11 passes (1 GB checked) / 0 CPU answers / disk 0.0 GB written+read (n |

<!-- run -->
## Wed Dec 30 07:45 AM - 1 broken: Nightly integrity test

**Still broken:**
- **Nightly integrity test** - WRONG ANSWERS in the nightly test: - 2026-12-30 01:15 | **WRONG ANSWERS** | 0.3 min | 30 workers, below_normal | RAM 0.5 GB, 17 passes (2 GB checked) | 32 CPU answers | disk 0.0 GB written+read ( _(not sent to the phone; listed for Claude)_

**Internet and website**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Internet | the MSI can reach the internet at all | names resolve (heartbeatobservatory.com, ntfy.sh, github.com) |
| OK | Website pages | the 10 main pages of heartbeatobservatory.com load | all 10 pages answer 200 |
| OK | Today's news show | the daily show is live (by 8 AM) | today's show is in the index and its video loads |
| OK | Database (Supabase) | the database behind the mailbox, Control Room and news answers | database answers (AI mailbox read worked) |
| OK | The creature | her world (Cloudflare Worker) is up and her clock moves | alive, tick 89745 (was 89727 at the last Creature Watch) |
| OK | The second creature (her shadows) | her nightly replay agrees with her record mark for mark; export and shadows ran | replay verified to visit 64284; export and shadows ok |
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
| OK | Sapling heartbeat | Sapling's training heartbeat | asleep on purpose: it chose to sleep at 05:37 AM; its own wake starts it after midnight |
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
| OK | Disk space | room to work (80 GB only if Unreal is back on) | 81 GB free |
| OK | GPU heat | the MSI isn't overheating | 51C, 21% busy |
| OK | Power and memory | plugged in, enough RAM | plugged in, battery 93%, 5.2 GB RAM free |
| OK | Windows restart pending | updates waiting for a restart | no restart pending (up since Wed Dec 23 12:04 PM) |
| OK | Database size | Supabase stays under its 8 GB cap | 0.34 GB of 8 GB (4%) / biggest: fly_school 136MB, cosmos_terrain_bricks 19MB, cosmos_action_receipts 10MB |
| OK | Logins | every login the system uses still works | all logins fine (checked 2026-12-30 07:19) |
| OK | AI-Shared saved to GitHub | this folder is backed up | in step with origin/main |
| OK | Public copy pushed in the last 48 hours | the scrubbed public AI-Shared reaches GitHub nightly | pushed 6 h ago; last nightly: FLAGS: none |
| OK | Watch repo saved to GitHub | the news watch repo is pushed | in step with origin/master |

**Scheduled jobs**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | HB Watch Loop | answers Jaron's "Tell Claude" watch messages by ntfy | last run 12-30 07:44, result 0 |
| OK | HB Key Drop | files and tests API keys Jaron pastes on his phone | last run 12-30 07:44, result 0 |
| OK | Crew Publish | publishes the public system/crew page | last run 12-30 07:45, result 267009 |
| OK | MSI Beat | checks in with the off-MSI alarm on Cloudflare (quiet 20 min = one buzz) | last run 12-30 07:45, result 0 |
| OK | HB Video Drop | picks up videos dropped for the site | last run 12-30 07:42, result 0 |
| OK | HB Price Alerts | price alerts (money side) | last run 12-30 07:41, result 0 |
| OK | Usage Snapshot | the AI usage meter | last run 12-30 07:35, result 267014 |
| OK | HB News Watchdog | buzzes if today's news isn't live (7 AM-noon) | last run 12-30 07:45, result 0 |
| OK | MSI Connector Watch | buzzes if the connector/Cosmos/relay is down | last run 12-30 07:44, result 0 |
| OK | Creature Watch | looks in on the creature (read-only) | last run 12-30 07:33, result 0 |
| OK | HB Safety Signal | safety level from the DHS feed | last run 12-30 07:29, result 0 |
| OK | MSI Status | writes state/MSI-STATUS.md | last run 12-30 07:19, result 0 |
| OK | Sapling Watch | watches Sapling (read-only) | last run 12-30 07:45, result 0 |
| OK | Sapling Wake | Sapling's own wake | last run 12-30 07:35, result 0 |
| OK | DB Size Check | database size vs the 8 GB cap | last run 12-30 07:25, result 0 |
| OK | MSI Health | hourly task/port health | last run 12-30 07:02, result 0 |
| OK | HB AI Fund | AI fund (money side) | last run 12-30 07:17, result 0 |
| OK | Hourly helpers | live readings, news desks, rolling wire, prep watch | all 4 ran on time and finished ok |
| OK | Nightly news pipeline | GPU guard 2:38, render 3:50, writer 4:20, Near and Far 4:35 (after PUBLISHED), paper book 9:05, socials 7:15/8:45/5 PM | all 8 ran on time and finished ok |
| OK | Nightly news collectors | the Watch ... collectors and What's New scouts | all 14 ran on time and finished ok |
| OK | Backups and saves | nightly save 22:55, creature 21:15, Supabase tables 9:00, Sapling GitHub 18:17 | all 4 ran on time and finished ok |
| OK | The second creature's MSI tasks | her export 00:10, shadows 00:25, nightly replay 00:40 (a replay that fails is a fault in our code, never a discovery) | all 3 ran on time and finished ok |
| OK | Weekly Drive copy | one AI-Shared file into Google Drive, Sunday 21:00 (a skipped week is fine) | all 1 ran on time and finished ok |
| OK | Processor yardstick | daily 2-minute wrong-answer test on every core, 11:30 (ended 1 = wrong answers: lower the cap with msi_speed_cap.py set 4300; ended 2 = cores never reached full speed, not a fair test) | all 1 ran on time and finished ok |
| OK | Other daily jobs | login watch, usage ledger, build ledger, render maintainer, firsts, Sapling status, atlas | all 8 ran on time and finished ok |
| OK | Weekly jobs | stale sweep, budget report, edge check | all 3 ran on time and finished ok |
| OK | Any other job | catches failures in jobs not listed above (vendor and one-shot reminders skipped) | no other job failed in the last 2 days |
| BROKEN | Nightly integrity test | 30-minute wrong-answer test on every core, 01:15 (ended 2 = stopped early for RAM, not a fault) | WRONG ANSWERS in the nightly test: - 2026-12-30 01:15 / **WRONG ANSWERS** / 0.3 min / 30 workers, below_normal / RAM 0.5 GB, 17 passes (2 GB checked) / 32 CPU answers / disk 0.0 GB written+read ( |

<!-- run -->
## Tue Dec 29 07:45 AM - 2 broken: Backups and saves, Nightly integrity test

**Still broken:**
- **Backups and saves** - HB Supabase Nightly Tables ended 1 (12-28 09:00) _(not sent to the phone; listed for Claude)_
- **Nightly integrity test** - WRONG ANSWERS in the nightly test: - 2026-12-29 01:15 | **WRONG ANSWERS** | 30.1 min | 30 workers, below_normal | RAM 2.8 GB, 1340 passes (126 GB checked) | 19920 CPU answers | disk 6.8 GB writte _(not sent to the phone; listed for Claude)_

**Internet and website**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Internet | the MSI can reach the internet at all | names resolve (heartbeatobservatory.com, ntfy.sh, github.com) |
| OK | Website pages | the 10 main pages of heartbeatobservatory.com load | all 10 pages answer 200 |
| OK | Today's news show | the daily show is live (by 8 AM) | today's show is in the index and its video loads |
| OK | Database (Supabase) | the database behind the mailbox, Control Room and news answers | database answers (AI mailbox read worked) |
| OK | The creature | her world (Cloudflare Worker) is up and her clock moves | alive, tick 87466 (was 87447 at the last Creature Watch) |
| OK | The second creature (her shadows) | her nightly replay agrees with her record mark for mark; export and shadows ran | replay verified to visit 62284; export and shadows ok |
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
| OK | Sapling heartbeat | Sapling's training heartbeat | asleep on purpose: it chose to sleep at 05:15 AM; its own wake starts it after midnight |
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
| OK | Disk space | room to work (80 GB only if Unreal is back on) | 82 GB free |
| OK | GPU heat | the MSI isn't overheating | 50C, 23% busy |
| OK | Power and memory | plugged in, enough RAM | plugged in, battery 93%, 6.6 GB RAM free |
| OK | Windows restart pending | updates waiting for a restart | no restart pending (up since Wed Dec 23 12:04 PM) |
| OK | Database size | Supabase stays under its 8 GB cap | 0.34 GB of 8 GB (4%) / biggest: fly_school 136MB, cosmos_terrain_bricks 19MB, cosmos_action_receipts 10MB |
| OK | Logins | every login the system uses still works | all logins fine (checked 2026-12-29 07:19) |
| OK | AI-Shared saved to GitHub | this folder is backed up | in step with origin/main |
| OK | Public copy pushed in the last 48 hours | the scrubbed public AI-Shared reaches GitHub nightly | pushed 7 h ago; last nightly: FLAGS: none |
| OK | Watch repo saved to GitHub | the news watch repo is pushed | in step with origin/master |

**Scheduled jobs**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | HB Watch Loop | answers Jaron's "Tell Claude" watch messages by ntfy | last run 12-29 07:44, result 0 |
| OK | HB Key Drop | files and tests API keys Jaron pastes on his phone | last run 12-29 07:44, result 0 |
| OK | Crew Publish | publishes the public system/crew page | last run 12-29 07:45, result 267009 |
| OK | MSI Beat | checks in with the off-MSI alarm on Cloudflare (quiet 20 min = one buzz) | last run 12-29 07:45, result 0 |
| OK | HB Video Drop | picks up videos dropped for the site | last run 12-29 07:42, result 0 |
| OK | HB Price Alerts | price alerts (money side) | last run 12-29 07:41, result 0 |
| OK | Usage Snapshot | the AI usage meter | last run 12-29 07:35, result 0 |
| OK | HB News Watchdog | buzzes if today's news isn't live (7 AM-noon) | last run 12-29 07:45, result 0 |
| OK | MSI Connector Watch | buzzes if the connector/Cosmos/relay is down | last run 12-29 07:44, result 0 |
| OK | Creature Watch | looks in on the creature (read-only) | last run 12-29 07:33, result 0 |
| OK | HB Safety Signal | safety level from the DHS feed | last run 12-29 07:29, result 0 |
| OK | MSI Status | writes state/MSI-STATUS.md | last run 12-29 07:19, result 0 |
| OK | Sapling Watch | watches Sapling (read-only) | last run 12-29 07:45, result 0 |
| OK | Sapling Wake | Sapling's own wake | last run 12-29 07:35, result 0 |
| OK | DB Size Check | database size vs the 8 GB cap | last run 12-29 07:25, result 0 |
| OK | MSI Health | hourly task/port health | last run 12-29 07:02, result 0 |
| OK | HB AI Fund | AI fund (money side) | last run 12-29 07:17, result 0 |
| OK | Hourly helpers | live readings, news desks, rolling wire, prep watch | all 4 ran on time and finished ok |
| OK | Nightly news pipeline | GPU guard 2:38, render 3:50, writer 4:20, Near and Far 4:35 (after PUBLISHED), paper book 9:05, socials 7:15/8:45/5 PM | all 8 ran on time and finished ok |
| OK | Nightly news collectors | the Watch ... collectors and What's New scouts | all 14 ran on time and finished ok |
| BROKEN | Backups and saves | nightly save 22:55, creature 21:15, Supabase tables 9:00, Sapling GitHub 18:17 | HB Supabase Nightly Tables ended 1 (12-28 09:00) |
| OK | The second creature's MSI tasks | her export 00:10, shadows 00:25, nightly replay 00:40 (a replay that fails is a fault in our code, never a discovery) | all 3 ran on time and finished ok |
| OK | Weekly Drive copy | one AI-Shared file into Google Drive, Sunday 21:00 (a skipped week is fine) | all 1 ran on time and finished ok |
| OK | Processor yardstick | daily 2-minute wrong-answer test on every core, 11:30 (ended 1 = wrong answers: lower the cap with msi_speed_cap.py set 4300; ended 2 = cores never reached full speed, not a fair test) | all 1 ran on time and finished ok |
| OK | Other daily jobs | login watch, usage ledger, build ledger, render maintainer, firsts, Sapling status, atlas | all 8 ran on time and finished ok |
| OK | Weekly jobs | stale sweep, budget report, edge check | all 3 ran on time and finished ok |
| OK | Any other job | catches failures in jobs not listed above (vendor and one-shot reminders skipped) | no other job failed in the last 2 days |
| BROKEN | Nightly integrity test | 30-minute wrong-answer test on every core, 01:15 (ended 2 = stopped early for RAM, not a fault) | WRONG ANSWERS in the nightly test: - 2026-12-29 01:15 / **WRONG ANSWERS** / 30.1 min / 30 workers, below_normal / RAM 2.8 GB, 1340 passes (126 GB checked) / 19920 CPU answers / disk 6.8 GB writte |

<!-- run -->
## Mon Dec 28 07:45 AM - All good

**Internet and website**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Internet | the MSI can reach the internet at all | names resolve (heartbeatobservatory.com, ntfy.sh, github.com) |
| OK | Website pages | the 10 main pages of heartbeatobservatory.com load | all 10 pages answer 200 |
| OK | Today's news show | the daily show is live (by 8 AM) | today's show is in the index and its video loads |
| OK | Database (Supabase) | the database behind the mailbox, Control Room and news answers | database answers (AI mailbox read worked) |
| OK | The creature | her world (Cloudflare Worker) is up and her clock moves | alive, tick 85187 (was 85169 at the last Creature Watch) |
| OK | The second creature (her shadows) | her nightly replay agrees with her record mark for mark; export and shadows ran | replay verified to visit 60284; export and shadows ok |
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
| OK | Sapling heartbeat | Sapling's training heartbeat | heartbeat answers on 7337 |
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
| OK | Disk space | room for the nightly news render (~70 GB) | 83 GB free |
| OK | GPU heat | the MSI isn't overheating | 53C, 20% busy |
| OK | Power and memory | plugged in, enough RAM | plugged in, battery 94%, 9.5 GB RAM free |
| OK | Windows restart pending | updates waiting for a restart | no restart pending (up since Wed Dec 23 12:04 PM) |
| OK | Database size | Supabase stays under its 8 GB cap | 0.34 GB of 8 GB (4%) / biggest: fly_school 136MB, cosmos_terrain_bricks 19MB, cosmos_action_receipts 10MB |
| OK | Logins | every login the system uses still works | all logins fine (checked 2026-12-28 07:19) |
| OK | AI-Shared saved to GitHub | this folder is backed up | in step with origin/main |
| OK | Public copy pushed in the last 48 hours | the scrubbed public AI-Shared reaches GitHub nightly | pushed 7 h ago; last nightly: FLAGS: none |
| OK | Watch repo saved to GitHub | the news watch repo is pushed | in step with origin/master |

**Scheduled jobs**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | HB Watch Loop | answers Jaron's "Tell Claude" watch messages by ntfy | last run 12-28 07:44, result 0 |
| OK | HB Key Drop | files and tests API keys Jaron pastes on his phone | last run 12-28 07:44, result 0 |
| OK | Crew Publish | publishes the public system/crew page | last run 12-28 07:45, result 267009 |
| OK | MSI Beat | checks in with the off-MSI alarm on Cloudflare (quiet 20 min = one buzz) | last run 12-28 07:45, result 0 |
| OK | HB Video Drop | picks up videos dropped for the site | last run 12-28 07:42, result 0 |
| OK | HB Price Alerts | price alerts (money side) | last run 12-28 07:41, result 0 |
| OK | Usage Snapshot | the AI usage meter | last run 12-28 07:35, result 0 |
| OK | HB News Watchdog | buzzes if today's news isn't live (7 AM-noon) | last run 12-28 07:45, result 0 |
| OK | MSI Connector Watch | buzzes if the connector/Cosmos/relay is down | last run 12-28 07:44, result 0 |
| OK | Creature Watch | looks in on the creature (read-only) | last run 12-28 07:33, result 0 |
| OK | HB Safety Signal | safety level from the DHS feed | last run 12-28 07:29, result 0 |
| OK | MSI Status | writes state/MSI-STATUS.md | last run 12-28 07:19, result 0 |
| OK | Sapling Watch | watches Sapling (read-only) | last run 12-28 07:45, result 0 |
| OK | Sapling Wake | Sapling's own wake | last run 12-28 07:35, result 0 |
| OK | DB Size Check | database size vs the 8 GB cap | last run 12-28 07:25, result 0 |
| OK | MSI Health | hourly task/port health | last run 12-28 07:02, result 0 |
| OK | HB AI Fund | AI fund (money side) | last run 12-28 07:17, result 0 |
| OK | Hourly helpers | live readings, news desks, rolling wire, prep watch | all 4 ran on time and finished ok |
| OK | Nightly news pipeline | GPU guard 2:38, render 3:50, writer 4:20, Near and Far 4:35 (after PUBLISHED), paper book 9:05, socials 7:15/8:45/5 PM | all 8 ran on time and finished ok |
| OK | Nightly news collectors | the Watch ... collectors and What's New scouts | all 14 ran on time and finished ok |
| OK | Backups and saves | nightly save 22:55, creature 21:15, Supabase tables 9:00, Sapling GitHub 18:17 | all 4 ran on time and finished ok |
| OK | The second creature's MSI tasks | her export 00:10, shadows 00:25, nightly replay 00:40 (a replay that fails is a fault in our code, never a discovery) | all 3 ran on time and finished ok |
| OK | Weekly Drive copy | one AI-Shared file into Google Drive, Sunday 21:00 (a skipped week is fine) | all 1 ran on time and finished ok |
| OK | Processor yardstick | daily 2-minute wrong-answer test on every core, 11:30 (ended 1 = wrong answers: lower the cap with msi_speed_cap.py set 4300; ended 2 = cores never reached full speed, not a fair test) | all 1 ran on time and finished ok |
| OK | Other daily jobs | login watch, usage ledger, build ledger, render maintainer, firsts, Sapling status, atlas | all 8 ran on time and finished ok |
| OK | Weekly jobs | stale sweep, budget report, edge check | all 3 ran on time and finished ok |
| OK | Any other job | catches failures in jobs not listed above (vendor and one-shot reminders skipped) | no other job failed in the last 2 days |
| OK | Nightly integrity test | 30-minute wrong-answer test on every core, 01:15 (ended 2 = stopped early for RAM, not a fault) | stopped early to give RAM back (by design), 0 wrong answers in the part it ran: 2026-12-28 01:15 / **INCOMPLETE** / 0.5 min / 30 workers, below_normal / RAM 3 |

<!-- run -->
## Sun Dec 27 07:45 AM - 1 broken: AI-Shared saved to GitHub

**Still broken:**
- **AI-Shared saved to GitHub** - main...origin/main [ahead 2] - oldest unpushed commit 3 h old _(not sent to the phone; listed for Claude)_

**Internet and website**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | Internet | the MSI can reach the internet at all | names resolve (heartbeatobservatory.com, ntfy.sh, github.com) |
| OK | Website pages | the 10 main pages of heartbeatobservatory.com load | all 10 pages answer 200 |
| OK | Today's news show | the daily show is live (by 8 AM) | today's show is in the index and its video loads |
| OK | Database (Supabase) | the database behind the mailbox, Control Room and news answers | database answers (AI mailbox read worked) |
| OK | The creature | her world (Cloudflare Worker) is up and her clock moves | alive, tick 82906 (was 82886 at the last Creature Watch) |
| OK | The second creature (her shadows) | her nightly replay agrees with her record mark for mark; export and shadows ran | replay verified to visit 58284; export and shadows ok |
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
| OK | Sapling heartbeat | Sapling's training heartbeat | asleep on purpose: it chose to sleep at 05:24 AM; its own wake starts it after midnight |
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
| OK | Disk space | room for the nightly news render (~70 GB) | 110 GB free |
| OK | GPU heat | the MSI isn't overheating | 52C, 20% busy |
| OK | Power and memory | plugged in, enough RAM | plugged in, battery 94%, 11.0 GB RAM free |
| OK | Windows restart pending | updates waiting for a restart | no restart pending (up since Wed Dec 23 12:04 PM) |
| OK | Database size | Supabase stays under its 8 GB cap | 0.33 GB of 8 GB (4%) / biggest: fly_school 136MB, cosmos_terrain_bricks 19MB, cosmos_action_receipts 10MB |
| OK | Logins | every login the system uses still works | all logins fine (checked 2026-12-27 07:19) |
| BROKEN | AI-Shared saved to GitHub | this folder is backed up | main...origin/main [ahead 2] - oldest unpushed commit 3 h old |
| OK | Public copy pushed in the last 48 hours | the scrubbed public AI-Shared reaches GitHub nightly | pushed 6 h ago; last nightly: FLAGS: none |
| OK | Watch repo saved to GitHub | the news watch repo is pushed | in step with origin/master |

**Scheduled jobs**

| Result | Part | What it's for | Detail |
|---|---|---|---|
| OK | HB Watch Loop | answers Jaron's "Tell Claude" watch messages by ntfy | last run 12-27 07:44, result 0 |
| OK | HB Key Drop | files and tests API keys Jaron pastes on his phone | last run 12-27 07:44, result 0 |
| OK | Crew Publish | publishes the public system/crew page | last run 12-27 07:45, result 267009 |
| OK | MSI Beat | checks in with the off-MSI alarm on Cloudflare (quiet 20 min = one buzz) | last run 12-27 07:45, result 0 |
| OK | HB Video Drop | picks up videos dropped for the site | last run 12-27 07:42, result 0 |
| OK | HB Price Alerts | price alerts (money side) | last run 12-27 07:41, result 0 |
| OK | Usage Snapshot | the AI usage meter | last run 12-27 07:35, result 0 |
| OK | HB News Watchdog | buzzes if today's news isn't live (7 AM-noon) | last run 12-27 07:45, result 0 |
| OK | MSI Connector Watch | buzzes if the connector/Cosmos/relay is down | last run 12-27 07:44, result 0 |
| OK | Creature Watch | looks in on the creature (read-only) | last run 12-27 07:33, result 0 |
| OK | HB Safety Signal | safety level from the DHS feed | last run 12-27 07:29, result 0 |
| OK | MSI Status | writes state/MSI-STATUS.md | last run 12-27 07:19, result 0 |
| OK | Sapling Watch | watches Sapling (read-only) | last run 12-27 07:45, result 0 |
| OK | Sapling Wake | Sapling's own wake | last run 12-27 07:35, result 0 |
| OK | DB Size Check | database size vs the 8 GB cap | last run 12-27 07:25, result 0 |
| OK | MSI Health | hourly task/port health | last run 12-27 07:02, result 0 |
| OK | HB AI Fund | AI fund (money side) | last run 12-27 07:17, result 0 |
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
| OK | Nightly integrity test | 30-minute wrong-answer test on every core, 01:15 (ended 2 = stopped early for RAM, not a fault) | clean: 2026-12-27 01:15 / **CLEAN** / 30.2 min / 30 workers, below_normal / RAM 6.6 G |

