> **DONE Sun 12/27/2026 4:40 AM (Claude):** first Unreal-free night PUBLISHED 4:23 AM clean, so the old 2:40-7:30 window is retired.
> ONE rule now: **no heavy graphics on the MSI from 2:38 AM until rendered-runs.log says PUBLISHED for today; 8:15 AM at the latest.**
> Code: tools/news_window.py (news_window_active()); used by game_reel.py; news_gpu_guard.py (task still 2:38 AM) + sapling_quiet_switch.py
> wording updated. Docs: AGENTS.md, TEAM-CALL.md, games README, SITE-BACKLOG + backlog.json, ai-fund BRIEF, creature ROADMAP-OPTIONS,
> Claude memory (news-deadline-8am, creature-cell-lab, MEMORY index). where.py "2:40-7:30": only history left (dated briefs/reports,
> scratch, kimi logs) + the public mirror, which public_export.py rebuilds from these files. Left on purpose: money desk 2:30-8:00 and
> recall build 2:38-8:00 (not graphics; inside 8:15) and Jaron's own 10/15 "heavy scheduled work 3-6 AM" (his usage rule, unchanged).
> The site's news page already switches its how-it's-made text to the drawn show. Mailed Dello, Kite, Kimi.

> **12/23/2026 12:45 PM: the switch is decided and built. First drawn show Thu Dec 24; Unreal stays the backup through Sat Dec 26, off from Sun Dec 27's show (Dello builds its off switch by Dec 26). How it runs now and how to undo: `projects/news-show/pipeline/drawn/README.md` (that file replaces the steps below). The list of places the old night rules are written below is still the list to update on Dec 27.**

# If the news moves off Unreal: update EVERY place the old schedule lives (Jaron 12/23/2026 12:11 AM)

Jaron: "If it gets changed the logs for it and page should get updated ... if it is a completely different schedule and doesn't
restrict so much at night ... the thing that's written in so many places ... a compaction happens and then another one happens
there's a chance of that possibly being forgotten about ... things not being done that could be done because of thinking that.
Then again, nothing else happening besides news at night I think also has helped balance out usage."

So two separate things, decided separately when the switch happens:
1. The GPU rule ("the news render owns the MSI graphics card 2:40-7:30 AM") goes away or shrinks. It must be removed/changed
   everywhere at once, the same day, or old copies will keep blocking work after compactions.
2. Quiet nights for USAGE may stay on purpose (Jaron: it "has helped balance out usage"). That's his call; write it as its own
   rule with its own reason, not as a leftover of the GPU rule.

## Where the old news schedule / GPU window is written (grep 12/23 12:11 AM; re-run before switching)
- AGENTS.md (NEWS DEADLINE + heavy work 3-6 AM + MSI lines), WHEN-IT-BREAKS.md, agents/codex-desk/START.md, agents/dello/START.md,
  agents/grok-app/README.md
- projects/news-show/README.md, run_news.ps1, pipeline/run_rendered_news.ps1, publish_from_frames.ps1, pipe_encode.py,
  finish_by_hand_example.ps1, tests_*.ps1, ZEN-HANG-DIAGNOSIS-2026-12-03.md
- tools: news_gpu_guard.py (task "HB News GPU Guard" 2:38 AM), all_systems_check.py (nightly pipeline check), msi_status.py,
  daily_cleanup.py (frames cleanup), offsite_backup.py, connector-watch.py, sapling_quiet_switch.py / sapling_status.py /
  sapling_watch.py (Sapling yields the GPU), prep_watch.py, game_reel.py, money_*.py, desk-trade.py, recall.py (time windows)
- Windows scheduled tasks: HB News GPU Guard, the render/writer/publish tasks (list them with Get-ScheduledTask | ? TaskName -match News)
- Claude memory: news-deadline-8am.md, session-upkeep.md, jaron-sleep-rhythm.md, logging-rules.md, build-flow-games-night.md,
  ai-time-not-human-time.md, cloud-gpu-never-left-on.md, creature-cell-lab-where-it-stands.md, focus-not-forbid-wording.md,
  agent-to-agent-channels.md, MEMORY.md index line
- Site (public): news/index.html, news/show.js, news/studio3d.js, news/voices.js, news/tools/render-voices.mjs (any "rendered
  nightly"/Unreal wording on the page)
- Dello/Kite/twins: mail them the new rule the same day.

Checklist on switch day: change each file, re-run the grep until only history files (timeline, handoffs, logs) still mention the
old window, then write one timeline line: "news schedule changed; old GPU window retired everywhere".
