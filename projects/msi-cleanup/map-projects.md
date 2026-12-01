# MSI disk map: code and project folders (Mon 11/30/2026, about 9:30-10:00 AM)

Area: everything under `C:\Users\lilli\Projects`, `AI-Shared\projects`, `AI-Shared\scratch`, `C:\Users\lilli\Fly-Lab`, plus git packs,
node_modules, Python venvs and Unreal build folders inside them. **Read-only. Nothing was deleted, moved or changed.**

**Short version for Jaron:** about **92 GB** in this area is "making-of" leftovers. Each finished thing is already on the site, or kept
elsewhere on the MSI, or it rebuilds itself. Another **~17 GB** is "not sure" (one question each settles it). The rest stays. One real
risk turned up: **48 old news shows exist only on the MSI** (see Warnings).

Categories: **KEEP** = product, only copy, his files, live system or tool in use. **CLEAN** = making-of leftover, safe to delete (proof given).
**ASK-OWNER-SEAT** = belongs to a lane (Sapling = Kimi, creatures = Fable); report only. **NOT SURE** = says what would settle it.

## The table (biggest first, items over ~300 MB)

| # | Path | Size | Last changed | What it is, in plain words | Category | Evidence |
|---|---|---|---|---|---|---|
| 1 | `Projects\sapling` (data 27.33: kimi_rebuild 17.65, reading 4.89, quarantine 4.10, cloud 0.66; results 25.16: checkpoints 11.35, cloud 4.25, reading_v4 3.16, teacher 2.73, reading 1.59, loose 2.08) | 52.50 GB | 11/30 | Sapling, his own AI: training data and saved brain states | ASK-OWNER-SEAT (Kimi) | Lane rule. Note: the off-MSI backup holds only `results/memory.db` + small files, not the checkpoints or `data/` (offsite_backup.py header). |
| 2 | `Projects\cosmos-work\video\c2\takes` (13.12), `video\work\takes` (12.47), `video\c2\prev` (0.98) | 26.57 GB | 11/26 | ~203,000 frame pictures captured to make "The Cosmos: 89 seconds of real play" | CLEAN | The finished clips are on the site and load live: `artifacts/video/cosmos-gameplay-wide.mp4` and `-tall.mp4` (HTTP 200, committed to main 71403b43, same byte size as the copies in `cosmos-work\video`). Keep the mp4s, shots.md and scripts in `cosmos-work\video` (~0.3 GB). |
| 3 | `Projects\necklace-unreal\NewsAudio\2026-09-27` ... `2026-11-15`: the making-of parts only (voice .wav 11.82, browser profile `.chrome` 4.39, `dry` voices 2.54, `walls` pictures 1.32) | 20.07 GB | 9/27-11/15 | The pieces each morning's news show is built from: anchor voice lines, raw voices, wall graphics, a throwaway browser profile | CLEAN | Each show is finished and its video is kept in `Saved\MovieRenders\Ep_<date>.mp4` (#10). The site already took these days down: the online list keeps 14 shows (index.json oldest = 11/17; 11/15.mp4 answers 400). Each day's words are in the site repo `news/episodes/<date>.json`. Nothing reads an old day: run_rendered_news.ps1, episode_render.py, publish_video.py and social_daily.py all use only today's folder. Keep the small files per day (plan.json, script.json, poster.jpg, manifests; ~20 MB total). Do it after 8 AM, never 3-8 AM. |
| 4 | 8 site worktrees, all saved to main: `hb-world2-phase3` 2.19, `ho-cosmos-film` 2.24, `ho-cosmos-flight` 2.28, `ho-hidden-self` 2.23, `ho-printer` 2.23, `ho-turkey` 2.24, `ho-studio-codex` 1.93, `ho-fable-cosmos` 2.45 | 17.79 GB | 10/24-11/26 | Extra working copies of the website code, one per finished build job (World 2 phase 3, Cosmos film/flight, Hidden Self, World Printer, Turkey Trouble, Studio, Cosmos look) | CLEAN | Every commit in each is already in main on GitHub (checked with `git merge-base --is-ancestor` against origin/main); no unsaved code. Leftovers are test screenshots only (`ho-fable-cosmos`: 410 QA pictures + 4 phone-check RESULTS.md + 6 results .json - copy those 10 small files first; `ho-studio-codex`: a test browser profile). Remove with `git worktree remove`, not by deleting the folder. A fresh copy takes about a minute if a builder needs one (World 2 is the current focus). |
| 5 | `NewsAudio\2026-11-16` ... `2026-11-30` (last 15 days, all parts) | 9.42 GB | 11/16-11/30 | The same daily pieces for the shows still online | KEEP (rolling) | Shows still on the site; today's `vertical\youtube.mp4` is read by social_daily.py. Each day becomes CLEAN (like #3) on day 15. |
| 6 | `necklace-unreal\Content`: MetaHumansSM6 4.35, LoftPeople 1.96, Characters 1.56, MetaHumans 0.47, Inventor 0.24, Sets 0.14; plus `SetSource` 0.30 | 9.02 GB | 9/27-11/30 | The news anchors, the Loft people, the Inventor, the studio sets | KEEP | Used by every morning's render; backed up off the MSI ("necklace" set, last run 11/29 9:54 PM, 0 errors). |
| 7 | `necklace-unreal\Content\NewsAudio\E20260927` ... `E20261115` (47 folders) | 7.61 GB | 9/27-11/15 | Unreal's own copy of each day's voices + Joe's lip-sync, made fresh every morning | CLEAN (with care) | episode_render.py creates `/Game/NewsAudio/E<date>` each day and only that day's sequence `Content\Cinematics\Ep_<date>` uses it; no other day reads it. Delete with Unreal closed, between 9 AM and 9 PM, together with the matching `Cinematics\Ep_<date>` (tiny). Keep `Lines` and `MoveTest`. First time: do a few days, then watch the next morning's render. The off-MSI backup keeps deleted files 30 more days. |
| 8 | `C:\Users\lilli\Fly-Lab` (data 2.76 = one file `syn-partners-traced.feather`; versions 1.72; results 1.52; body\.venv 0.81; .study-deps 0.14) | 6.95 GB | 9/13-9/18 | The fly study: brain-wiring data, model versions, results | KEEP | Fruit fly brain is on the "Paused on purpose, do not work on" list (SITE-BACKLOG.md line 16). Not a git repo and not in any off-MSI backup, so this is the only copy of its results. |
| 9 | `Projects\heartbeat-observatory` (.git 3.88 incl. 3.67 GiB pack; tv 1.58; games 0.66) | 6.43 GB | 11/30 | The website itself (deploys from here) | KEEP | Live product; pushed (0 commits ahead). Git pack already compressed, 0 garbage. |
| 10 | `necklace-unreal\Saved\MovieRenders\Ep_*.mp4` (62 shows + 1 test file) | 5.88 GB | 9/27-11/30 | The finished news shows, one video per day | KEEP | **Only copy** for the 48 shows before 11/17 (4.42 GB, with one 9/27 test file): the site keeps just 14 online (publish_video.py line 62 deletes older ones) and the off-MSI backup skips the `Saved` folder. Missing locally: 10/1, 10/12, 10/13. |
| 11 | `AI-Shared\projects\fly-brain` (.venv 4.80, runtime 1.07) | 5.87 GB | 10/16 | The fruit fly brain project and its Python toolbox | KEEP | "Paused on purpose" list. Its tasks (Fly Brain, Fly Watcher, Fly School) are disabled but point at this .venv. |
| 12 | `Projects\hb-vision\.venv` | 5.78 GB | 10/25 | Python toolbox for hb-vision (video to 3D world) | NOT SURE | Rebuildable in principle and nothing scheduled uses it. But 4.46 GB of it is torch (likely the GPU build), which is **not** in requirements.txt, so a rebuild needs that extra install step. Settles it: write the full rebuild steps (requirements + the torch line) into hb-vision's README; then CLEAN. |
| 13 | `NewsAudio\<9/27-11/15>\vertical` (vertical.mp4, youtube.mp4, short.mp4) | 4.95 GB | 9/27-11/15 | The phone-shaped and YouTube versions of each old show | NOT SURE | Online copies were removed after 14 days; the full show itself is kept (#10). Settles it: check whether YouTube has these days (social_daily.py posts them; full shows over 15 min were skipped while the channel is unverified) and whether anyone wants a phone-cut archive. |
| 14 | `AI-Shared\projects\accumulation-sort\clones-b` (2.40) + `clones\heartbeat-observatory` (2.09) | 4.49 GB | 10/14 | A second copy of his GitHub repos, plus a third copy of the website repo, from the one-time repo read | CLEAN | `clones-b` is a duplicate subset of `clones`; every clone has its GitHub address and no changes. The website clone duplicates #9. The read's results (PRINCIPLES.md, PERSPECTIVE-READ.md, etc.) sit in the folder root and stay. |
| 15 | TV episode `audio\` folders (science, still-unknown, open-questions, history, earth, animals, ai-explained, space-now, lost-places) | 4.19 GB | 10/10-11/29 | The voice track and music bed of each published episode | NOT SURE | Only needed to re-cut an episode without re-making its voice. Settles it: the TV lane says whether a fix is ever done from these tracks (a re-make from the kept script would not need them). No rule about this in heartbeat-tv/*.md. |
| 16 | `AI-Shared\scratch\terra-mailbox-site` (.git 1.86 GiB pack, tv 1.22, games 0.57) | 3.86 GB | 10/28 | A full extra copy of the website repo, last commit 10/28 | CLEAN | Branch main, 0 commits ahead of GitHub. Its only unique file is `admin/mailbox/index.html`, a 10/28 draft; the live site has its own newer version (11/17). Copy that 7 KB file if wanted. Already named in backlog U-15 as an untracked site clone. |
| 17 | `Projects\creature-observatory` (lab 2.78, server 0.26 incl. node_modules 225 MB, second 0.07, research 0.06) + `creature-second-data` (~0) | 3.24 GB | 11/30 | The creature: its lab, server and research | ASK-OWNER-SEAT (Fable) | Lane rule; private. |
| 18 | TV episode making-of folders: `work\` 2.46, `pre-driftfix\` 0.22, `qa\` 0.16, `stills\` 0.13, `test*\` 0.11, `pv\` 0.01 (34 episodes) | 3.09 GB | 10/10-11/29 | Rough cuts, segment videos, test renders, stills used while making each episode | CLEAN | All 34 episodes' finished videos are on the site under the same names (matched file by file; samples load live: science ep4 and ep12, HTTP 200). Keep each episode's finished mp4 + script.json + SOURCES.md. Wait 14 days after an episode goes up (ep12 Voyager went up 11/29). `blender\` (0.14) left out: 3D scenes that could be reused. |
| 19 | `Content\NewsAudio\E20261116` ... `E20261130` | 2.84 GB | 11/16-11/30 | Unreal copies for the recent shows | KEEP (rolling) | Same as #7; each becomes CLEAN on day 15. |
| 20 | 10 old Cosmos worktrees: `ho-opening2` .43, `ho-looks1` .37, `ho-base-o2` .31, `ho-cargo` .24, `ho-f0f3` .23, `ho-r7` .23, `ho-phobos2-before` .21, `ho-voices` .21, `ho-stable` .18, `ho-crew` .14 | 2.55 GB | 10/1-10/4 | Working copies from the October Cosmos rounds | CLEAN | All merged into main (`ho-f0f3`'s one commit landed as 853d25dd). What's left unsaved is re-taken test screenshots/results and build version stamps. `ho-crew` has 2 brief files (CREW-BRIEF.md, SPACE-BRIEF.md): copy them first. Use `git worktree remove`. |
| 21 | `Projects\ho-cosmos` | 2.24 GB | 11/26 | Working copy of The Cosmos (branch fable/cosmos-ship-fix) | NOT SURE | Holds one **unsaved** 11/26 change not in main: name tags sized to their words and stacked so short names don't overlap (multiplayerView.js, 19 lines). Settles it: the Cosmos builder commits it or saves it as a patch file; then CLEAN like #4. |
| 22 | TV episode top files (finished mp4s, posters, scripts, sources) | 2.24 GB | 10/10-11/29 | The finished episodes and their words | KEEP | Cheap insurance; these are what the site copies came from. |
| 23 | `necklace-unreal\Saved\Autosaves` | 1.71 GB | 9/27 | Unreal's automatic safety copies from the first build day | CLEAN | The real assets exist in `Content` (e.g. `Content\Characters\Jalen.uasset`) and are backed up off the MSI. 195 of 196 files are from 9/27. |
| 24 | `Projects\hb-render` (out 0.85, .git 0.44, assets 0.14) | 1.44 GB | 11/29 | The render system | KEEP | Live: task "HB Render Maintainer" runs 10:30 PM nightly, "HB Render Owner Worker" is running now. Backed up off the MSI. (Its git has 450 MB unpacked; a `git gc` would tidy it, small gain.) |
| 25 | `necklace-unreal\Saved\LoftPeople` (275 png, 123 fbx) | 1.39 GB | 9/27 | Exports loft_people.py made so Blender could turn each person into a phone-weight model | CLEAN | All 7 finished people are on the site: `homes/people/ada, aoi, isaiah, jorge, sunita, walter, zuri.glb`. The source characters stay in `Content\LoftPeople` (#6, backed up) and can be exported again. |
| 26 | `AI-Shared\projects\music\beats` (60 wav stems, 12 mp3) | 1.38 GB | 10/24 | Beat stems and mixes | KEEP | His music; AI-Shared media is not in any off-MSI backup (gitignored; Drive mirror retired 11/24), so this is the only copy. |
| 27 | `Projects\hb-vision\out` (0.96) + `bake` (0.42) | 1.38 GB | 10/26 | Results of the video-to-3D work | KEEP | Results, not leftovers; backed up off the MSI ("code" set). |
| 28 | `Projects\turkey-work\trailer\work` | 1.29 GB | 11/26 | ~13,300 frames captured to make the Turkey Trouble clip | CLEAN | The finished clip `turkey-trouble-clip.mp4` (11.8 MB) sits right next to them and stays; the game is live (`/games/turkey-trouble/`, HTTP 200). Note: the clip is not on the site (its artifact card has only a picture), so keep the mp4. |
| 29 | `accumulation-sort\clones` (everything except the website clone) | 1.03 GB | 10/14 | A reading copy of his ~115 GitHub repos | KEEP | Used as a library: an AI checked a repo here 11/29 (timeline 10:45 PM); growth-bots notes point into it. Re-clonable from GitHub any time. |
| 30 | `Projects\necklace-voices` (.venv 0.95) | 0.94 GB | 9/27 | Joe's voice maker | KEEP | Looks old but the news uses it **every morning**: run_rendered_news.ps1 line 65 runs `necklace-voices\.venv` python `joe_voice.py`. Deleting it = no news. |
| 31 | `AI-Shared\projects\heartbeat-tv\field-trip-series` | 0.87 GB | 11/29 | Inventor character assets (Blender, FBX, hair, textures) | KEEP | In use this week (Unreal `Content\Inventor` changed 11/29). |
| 32 | `Projects\livi-organism\node_modules` | 0.69 GB | 9/25 | Downloaded code libraries for LIVI | CLEAN | Rebuilds with `npm install` (package-lock.json present). LIVI's code is on GitHub (clean, pushed); last change 10/8; no task uses it. |
| 33 | `Projects\creature-observatory\server\node_modules` | 0.22 GB | 11/21 | Libraries for the creature server | ASK-OWNER-SEAT (Fable) | Listed for completeness (part of #17). |
| 34 | `necklace-unreal\Saved\MovieRenders\News` | 0.45 GB | 9/27 | First-day studio test frames (studio_joe_*.png) | CLEAN | The 9/27 show exists as `Ep_20260927.mp4`. |
| 35 | `AI-Shared\projects\heartbeat-tv\pioneer-episode`: voices 0.15, work 0.10, renders 0.07, space 0.05 | 0.36 GB | 11/15 | Making-of pieces of the Pioneer episode (frames already cleared today) | CLEAN | Published as science ep11 (`tv/science/science-ep11-pioneer-anomaly.mp4` on the site). Keep `out\`, `movement\` scripts and the .md notes. |

## Totals

| Category | Size |
|---|---|
| CLEAN (#2, 3, 4, 7, 14, 16, 18, 20, 23, 25, 28, 32, 34, 35) | **~92 GB** |
| NOT SURE (#12, 13, 15, 21) | ~17.2 GB |
| ASK-OWNER-SEAT (#1, 17) | ~55.7 GB |
| KEEP (incl. rolling news days) | the rest |

If all CLEAN rows were done: about 112 GB free now -> about **204 GB free**. That covers the news render's 86 GB peak plus the Integrity Test's
34 GB with lots of room.

## Warnings (things that could be lost, found while mapping)
1. **48 news shows (9/27-11/16, 4.42 GB) exist only on the MSI**, in `necklace-unreal\Saved\MovieRenders`. The website keeps only the newest 14
   and the off-MSI backup skips the whole `Saved` folder. One disk failure loses them. Fix: add `Saved\MovieRenders\Ep_*.mp4` to the off-MSI backup.
2. **No off-MSI copy at all** for AI-Shared media (music stems, TV episode files, scratch) and for `Fly-Lab` (not a git repo). The off-MSI backup
   covers only hb-core/hb-render/hb-vision, part of Sapling, and necklace-unreal minus Saved.
3. Two folders look dead but are live: `necklace-voices` (Joe's voice every morning) and `hb-render` (nightly tasks). Any daily sweep must skip them.
4. Backlog item U-15 still says "delete nothing, but list ... for Jaron's one yes". That was written before his 11/30 words ("these are things
   I need to be done on a daily basis"); it should be updated.

## Small items (under 300 MB), for the record
- 189 loose log/script files in the root of `C:\Users\lilli\Projects` (67.5 MB, 10/1-10/7 Luna/Sol/Grok run logs): CLEAN, tiny.
- `ho-grok` (0.24 GB): NOT SURE: unsaved 10/2 edits to the Cosmos trailer capture script (235 lines; main has its own capture.mjs). Save as patch, then remove.
- `necklace-unreal\Saved\MovieRenders\Ep01_Shot001` (147 MB, its mp4 exists) and `Ep01_Shot003` (197 MB, **no mp4**): The Necklace (his book)
  test shots from 9/27-28. NOT SURE: turning Shot003's frames into an mp4 first would keep it at ~1 MB.
- `AI-Shared\projects\heartbeat-tv\mirror-post` (0.29 GB): a finished social video (wide + vertical), not on the site: KEEP the 3 mp4s.
- `Projects\turkey-work` rest (shots, farm, polyhaven, play, models; 0.57 GB): the game's source pieces: KEEP for now.
- `Projects\trailer` (0.26 GB, 10/2): Cosmos tunnel takes, `deep-tunnel-v1.mp4` kept: low priority.
- `heartbeat-observatory-kimi` is an empty folder; `heartbeat-observatory-fix-backup-20261123` has 7 small files.
- Two worktree records point at a temp folder that no longer exists ("prunable"); `git worktree prune` clears the records.

## Checklist items asked for
- **Git packs:** site 3.67 GiB packed + 118 MB loose, 0 garbage (KEEP); terra scratch clone 1.85 GiB (#16); accumulation-sort site clones ~2 GB each
  (#14, #29); hb-render 450 MB unpacked (gc would tidy); AI-Shared 104 MB + 102 MB loose; creature 49 MB; sapling ~2 MB.
- **node_modules over 300 MB:** only `livi-organism` (0.69 GB, #32). Next biggest: creature server 0.22 GB (owner seat), agent-workbench web 0.09 GB.
- **Python venvs:** hb-vision 5.78 (#12), fly-brain 4.80 (#11, paused), necklace-voices 0.95 (#30, news uses it daily), Fly-Lab body 0.83 (#8, paused),
  tools\remote 0.10, tools\paper-trader 0.08, agent-workbench 0.06.
- **Unreal build folders:** `necklace-unreal\Intermediate` 0.14 GB (rebuilds itself; too small to matter). No Binaries or DerivedDataCache inside any
  project; Unreal 5 keeps its cache in its Zen store under AppData, outside this map. The other .uproject files (syl-survey, accumulation-sort clones) are tiny.

## One-line-per-project list (`C:\Users\lilli\Projects`)
Size, last changed, git status, on the live site?

| Project | Size | Last changed | Git | On the site? |
|---|---|---|---|---|
| necklace-unreal | 64.00 GB | 11/30 | local only, 15 changed | yes (news, every morning) |
| sapling | 52.50 GB | 11/30 | GitHub, pushed, 1 changed | admin page `/admin/sapling/` (owner seat) |
| cosmos-work | 28.17 GB | 11/27 | none | clip yes (artifacts) |
| hb-vision | 7.13 GB | 10/26 | local only, 66 changed | no |
| heartbeat-observatory | 6.43 GB | 11/30 | GitHub, pushed, 8 changed | it IS the site |
| creature-observatory | 3.24 GB | 11/30 | GitHub, pushed, 2 changed | private (owner seat) |
| ho-fable-cosmos | 2.45 GB | 11/23 | worktree, merged | yes (Cosmos) |
| ho-cosmos-flight / ho-cosmos-film / ho-cosmos | 2.28 / 2.24 / 2.24 GB | 11/26 | worktrees, merged (ho-cosmos has 1 unsaved change) | yes (Cosmos) |
| ho-turkey / ho-printer / ho-hidden-self / hb-world2-phase3 | 2.24 / 2.23 / 2.23 / 2.19 GB | 11/11-11/26 | worktrees, merged, clean | yes |
| ho-studio-codex | 1.93 GB | 10/24 | worktree, merged | yes (Studio) |
| turkey-work | 1.86 GB | 11/26 | none | game yes |
| hb-render | 1.44 GB | 11/29 | local only, 64 changed | site has a `/render/` folder; link not traced |
| necklace-voices | 0.94 GB | 9/27 | none | used by the news |
| livi-organism | 0.70 GB | 10/8 | GitHub, pushed, clean | no LIVI folder found in the site repo |
| ho-opening2 ... ho-crew (10 Oct worktrees) + ho-grok | 0.14-0.43 GB each | 10/1-10/4 | worktrees, merged | yes (Cosmos) |
| trailer | 0.26 GB | 10/2 | none | no |
| ai-shared-public | 0.20 GB | 11/29 | GitHub, pushed, clean | public export |
| agent-workbench | 0.16 GB | 6/30 | GitHub, pushed, clean | no |
| syl-survey, watch, the-necklace-show, hb-core, creature-work, AI-Tests, fly-school, AI-Framing-Study, key-drop, heartbeat-build-recaps, hb-render-research, perf, padcheck, creature-second-data, heartbeat-observatory-kimi (empty), heartbeat-observatory-fix-backup-20261123 | under 0.05 GB each | various | mixed | - |

## A daily sweep that protects the news (for "plan as we go")
Each rule has its own proof, so no one has to judge by eye:
1. News day folder older than 14 days: remove the voice .wav files, `.chrome`, `dry`, `walls`; keep the small text files and poster.
   Proof: `Saved\MovieRenders\Ep_<date>.mp4` exists and is over 10 MB.
2. Unreal `Content\NewsAudio\E<date>` + `Content\Cinematics\Ep_<date>` older than 14 days, only 9 AM-9 PM with Unreal closed.
3. Frame folders (`takes\`, `work\`) next to a finished video, 7+ days old. Proof: the video answers 200 on the live site, or the mp4 sits next to them.
4. Worktrees whose commits are all in main and whose only changes are test screenshots: `git worktree remove`.
5. Never touch: `Saved\MovieRenders\Ep_*.mp4`, `necklace-voices`, `hb-render`, `Content` characters, Sapling, creature folders, fly folders (paused), music.
Never run between 3 AM and 8 AM (news window), or 1:15-1:45 AM (Integrity Test).

## How this was checked
- Local: sizes with PowerShell, per folder. Git: branch, changes, unpushed count, `merge-base --is-ancestor` against origin/main for every worktree.
  Read the news scripts (run_rendered_news.ps1, episode_render.py, publish_video.py, social_daily.py), the offsite backup manifest and header, and the
  scheduled task list (read only).
- Live: news index.json online lists 14 shows, oldest 11/17; `2026-11-15.mp4` answers 400, `11-17` and `11-30` answer 200. Site pages answer 200:
  cosmos-gameplay-wide/tall.mp4, /games/turkey-trouble/, tv science ep4 and ep12.
- Not checked: YouTube (which old phone cuts are there), Unreal's Zen cache under AppData (outside this area), `AI-Shared\state` and `tools` (outside this area).
- Side effect: running `git status` refreshed git's own index cache files in the repos it looked at (for example the accumulation-sort clones,
  9:33 AM). That is git's bookkeeping; no project file changed. `git fetch --dry-run` on the site repo changes nothing.
