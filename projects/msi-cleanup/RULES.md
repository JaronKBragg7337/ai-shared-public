# MSI daily cleanup: the rulebook (Mon 11/30/2026)

Why this exists: Jaron, 11/30 9:22 AM: cleanup has to happen **every day**, because we build every day. Keep what matters. Clear what
"was just the process of making it and it's just noise", and only when deleting it "doesn't actually do anything". Protect the news.
And: "wouldn't it be easier to just plan as we go?" Yes. See the last section.

Built from the five maps in this folder (`map-renders.md`, `map-temp.md`, `map-projects.md`, `map-aitools.md`, `map-personal.md`) and
checks made today (offsite backup log, scheduled task list, `run_rendered_news.ps1`, `social_daily.py` line 386, `integrity_test.py`,
sizes of the root system files and of `C:\Users\lilli\Renders` and `scoop`).

**Status: built (11/30).** The program is `tools/daily_cleanup.py` (dry run by default, `--apply` deletes only proven items,
`--test` proves the safety rules on a fake folder tree). Tasks: **"HB Daily Cleanup"** 12:30 PM (`--apply`, first run 12/1) and
**"HB News Disk Guard"** 2:00 AM (`--apply --news-guard`). Both run windowless (`pythonw`). Fixed after two skeptic passes
(`ATTACK-code.md`, `ATTACK-candidates.md`, 11/30): every NOT SAFE item there is no longer a candidate.
R17 (exact duplicates, Jaron 11/30 12:50 PM) added the same day: its first run was the 11/30 dry run, so it goes live 12/1.

## How the sweep decides (read this first)

1. **Allowlist.** Only an item that matches one rule below AND passes that rule's proof is ever deleted. Everything else is kept.
   Unknown = keep. A proof step that errors, times out or can't read something = keep (log "kept: could not prove").
2. **The NEVER list wins.** If a path is on the NEVER list, no rule applies to it, even if it seems to match.
3. **Shared checks** (used by every rule):
   - *In use:* no running process has the path in its command line or program path (`Win32_Process`). For a folder, rename it
     first (Windows refuses the rename if anything inside is open); only a folder that renamed cleanly is deleted.
   - *Quiet:* the age in each rule means "the newest file inside has not changed for that long".
   - *Product check:* a local file exists and is over 0 bytes (a video is over 1 MB and `ffprobe` reads a length over 0); a URL
     answers 200 on the live site; "in git" means the file is tracked in that repo and the repo is not ahead of GitHub.
   - *No hidden users:* no script in `AI-Shared` (code and `projects/**/*.md`, not `transcripts/` or `state/` logs) or in
     `C:\Users\lilli\Projects` names the path, written out (`cosmos-work/video/c2/takes`) or in pieces (`"accumulation-sort" / "work"`).
     Without a builder's DONE line, a script in the item's own project that names it from inside (`work/tiers.json`, `"pil"`) keeps it
     too, and so does any bigger folder holding it. (This is what caught `.codex\runtime\unfinished-island`, which 138 scripts load.)
   - *The NEVER list looks inside:* every file and folder inside a candidate is checked against the NEVER list, the never-touched
     words (sapling, creature, tessa, OneDrive, .secrets, .claude memory; not for git copies, whose tracked files are on GitHub) and every
     DONE product. One hit = the whole candidate is refused.
   - *Real names only:* a short (8.3) name (`NECKLA~1`), a name ending in a dot or space, or any path whose real name differs is refused.
   - *Arrival counts as a change:* "quiet" uses the newer of a file's change time and the time it arrived here, so a copy or unzip
     with old dates is new. Right before deleting, the folder (renamed so nothing can reach it) is measured again; changed or grown = renamed back and kept.
   - *One day on the list:* an item is deleted only if an earlier run listed it at least 20 hours before, at a size within 10%
     (`state/cleanup-listed.json`). Exceptions: a tool's own clear command (R9, `scoop cleanup`), Integrity Test leftovers, the news
     voice maker's `.chrome` browser, and (news guard only) frames of a news show that played through.
   - *The news first:* the daily run waits while any news script or Unreal runs (or, before noon, while today's show is missing), up to
     90 minutes, then runs as a dry run. R1/R2/R3 never touch a news day while the news is running.
   - *One run at a time* (`state/cleanup.lock`). A clock more than an hour off the website's clock, or earlier than the last run = dry run.
   - *Save the small notes:* before a folder goes, its small notes and code (`.md .txt .json .py .mjs .js .ps1`, under 1 MB each,
     up to 20 MB per folder) are copied to `C:\Users\lilli\AI-Shared\projects\msi-cleanup\saved\<date>\<folder name>\`
     (kept on the MSI, not pushed).
4. **Build areas** (the only places rules R3-R8 look): `C:\Users\lilli\Projects\*`, `C:\Users\lilli\Renders\*`,
   `C:\Users\lilli\AI-Shared\projects\*`, `C:\Users\lilli\AI-Shared\scratch\*`, `C:\Users\lilli\.codex\local-builds\*`.
   R17 (exact duplicates) has its own list of places, the only rule that may look in personal folders.
5. **How things are deleted:** permanently (the Recycle Bin frees nothing), except where the owning tool has its own command:
   `git worktree remove`, `npm cache clean`, `uv cache prune`, `scoop cleanup`, Unreal's own asset delete.
6. **Hard limits built into the script** (no human approval step):
   - one run frees at most 150 GB; the rest waits for the next run
   - a single item over 40 GB is skipped and listed for the main seat
   - a new rule's first run is a dry run (list only); it goes live the next day; every new item waits one day on the list
   - background priority; 5 minutes per step, 45 minutes per run
   - the sweep never stops or starts a program or a scheduled task
7. **Logs:** every deletion goes to `state/cleanup-log.md` (time, path, size, rule, proof); errors and skipped runs too. Each run writes
   `state/disk-plan.md` (freed, free now, waiting items, report-only list); dry runs also write `projects/msi-cleanup/last-dry-run.md`.
   A run that frees over 10 GB adds one line to `state/timeline.md`. Saved notes: `projects/msi-cleanup/saved/<date>/<rule>-<id>-<name>/`.

## When it runs

| Run | Time | What |
|---|---|---|
| Daily sweep (task "HB Daily Cleanup") | 12:30 PM | Every rule at its normal age. The news has to be live by noon; the sweep waits while any news script still runs. |
| News guard (task "HB News Disk Guard") | 2:00 AM, done by 3:30 AM | Free-space check before the 3:50 AM render (see NEWS GUARD). It first waits for the Integrity Test and the off-MSI backup to finish. |
| Never | 9:30 PM-1:50 AM | The off-MSI backup is reading files (it usually ends within the hour; it stops itself by 2:40); Integrity Test 1:15-1:45 AM writes ~34 GB. |
| Never | 3:30-9:00 AM | News render (3:50), publishing, posts at 7:15 and 8:45. Only the news guard's own steps, and only before 3:30 (Unreal files before 3:15). |

Rules that touch Unreal files (R2, R15) also need: no `UnrealEditor*.exe` running.

## The rules

### R1. Old news-day pieces
- **Path:** `C:\Users\lilli\Projects\necklace-unreal\NewsAudio\<YYYY-MM-DD>\`, only: the `*.wav` files in the day folder itself,
  and the subfolders `dry\`, `walls\`, `vertical\`, `.chrome\`.
- **Keep in every day folder:** `script.json`, `plan.json`, `manifest_*.json`, `settings.json`, `poster.jpg`, logs, any other small file (~0.3 MB a day).
- **Proof:** (1) the folder date is older than 14 days; (2) `necklace-unreal\Saved\MovieRenders\Ep_<YYYYMMDD>.mp4` exists, is over
  10 MB, and `ffprobe` reads a length of at least 90% of `plan.json` frames / 24 seconds; (3) `script.json` and `plan.json` are in the folder;
  (4) the show **plays through** with no error (`ffmpeg -xerror ... -f null`, about 15 s a show, cached in `state/cleanup-show-checks.json`),
  because the length in a file's index survives damage later in the file; (5) no news script is running.
  No show file = proof fails = the day is kept (today: 10/1, 10/12, 10/13 have no show file and stay).
- **Until the show has a copy off the MSI** (the off-MSI backup's manifest lists `Ep_<date>.mp4` at the same size and time): only `dry\`
  goes (voices made again from `script.json`). The voices, `walls\` and `vertical\` stay, so the day can be filmed again if the one show
  file is ever damaged. Once the backup covers the shows, R1 clears them by itself.
- **Special, `.chrome\` only:** any day except today, 1 day old, and no `chrome.exe` command line contains `NewsAudio`.
- **Age:** 14 days (`.chrome`: 1 day). **Deep (news guard):** also 14 days (NEVER #3: the last 14 news days are never touched).
- **Why safe:** the finished show already holds the sound and the wall pictures. Only today's folder is read by any script
  (`run_rendered_news.ps1`, `episode_render.py`, `publish_video.py`, `social_daily.py` line 386 reads only `{today}\vertical\youtube.mp4`).
  The voices can be made again from `script.json`; the phone and YouTube cuts again by `make_vertical.py` from the show + `plan.json` + `script.json`.
  The website keeps 14 days of shows (`publish_video.py` line 62), so 14 days matches it. The off-MSI backup ("necklace" set, nightly, last
  11/29 9:54 PM, 0 errors) keeps deleted files 30 more days. About 27 GB on the first pass, then ~0.5 GB a day.

### R2. Unreal's per-day copy of old news days
- **Path:** the pair `necklace-unreal\Content\NewsAudio\E<YYYYMMDD>\` + `necklace-unreal\Content\Cinematics\Ep_<YYYYMMDD>.uasset`,
  always together. Only folders named `E` + 8 digits. Never `Lines`, `MoveTest` (Pioneer's walking test uses `/Game/NewsAudio/MoveTest`) or anything else.
- **Proof:** the same show-file check as R1 (play-through included) AND the show has a copy off the MSI (with the Unreal copy gone, the
  day can only be made again from nothing); date older than 14 days; no Unreal editor and no news script running; 9 AM-9 PM or inside the news guard (before 3:15 AM).
  **First time:** delete one day only, then go on only after the next morning's render made its show (`Ep_<next date>.mp4` over 10 MB)
  and its log has no missing-asset lines.
- **Better, when the news script is next edited:** `episode_render.py` deletes old days with Unreal's own asset tools at the start of a run
  (keeps Unreal's records straight). Then R2 is just the backup.
- **Age:** 14 days. **Deep:** 7 days.
- **Why safe:** `episode_render.py` rebuilds that day's folder fresh every night and only that day's sequence points at it. In the off-MSI
  backup for 30 more days. About 8 GB now, then ~0.15 GB a day.

### R3. Picture-frame folders of a finished video
- **Path:** in a build area or `necklace-unreal\Saved\MovieRenders\`, a folder where at least 300 files and at least 90% of its files
  are numbered pictures (`.png .jpg .exr .tga`, name ends in a number).
- **Only plain frame folders:** no subfolders and no non-picture file over 1 MB inside (the whole tree would go). JPEG folders (they could
  be phone photos) only with a DONE line.
- **Proof, news frames** (`Saved\MovieRenders\Ep_<YYYYMMDD>\`): R1's show check passes (length matches the plan and it plays through).
  A show file that is there but fails keeps its frames (a half-finished encode).
- **Proof, news frames with no show file:** the date is in the past and that day's pieces still exist to film it again
  (`NewsAudio\<date>\episode.wav`, `plan.json`, `script.json` and `Content\NewsAudio\E<date>`).
- **Proof, everything else:** a DONE line names this folder (or its parent) and its product passes the product check (R5), OR the
  finished video in the same project has an identical copy (same size and SHA-256) tracked and pushed in the website repo AND the number
  of pictures is within 5% of that video's length x 24 (25, 30 or 60) fps. A DONE line counts only if its scratch passes R5's rules.
  (Cosmos: `artifacts/video/cosmos-gameplay-wide.mp4` and `-tall.mp4`.)
- **Age:** 7 days (news: 1 day, never today's; no-show-file news frames: 2 days). **Deep:** 2 days (no-show-file news frames: 1 day).
- **Why safe:** the pictures are the raw film; the finished video holds them, and capture or render scripts can make them again.
  About 27 GB on the first pass (Cosmos takes), ~25 GB more once old projects have DONE lines (`C:\Users\lilli\Renders\*\frames` 23.9 GB, Turkey trailer 1.3 GB).

### R4. TV episode making-of folders
- **Path:** in `C:\Users\lilli\AI-Shared\projects\*-channel\<episode>\` and `...\heartbeat-tv\<episode>\`, only the subfolders
  `work\`, `pre-driftfix\`, `stills\`, `test*\`, `pv\`. **Not `renders\`** (11/30 fix): those are clean scene videos `finish.py`
  builds the show from (Pioneer's are the last copy); they need a DONE-OLD line like every other old project.
- **Keep:** every top-level file, `out\`, `qa\`, `blender\`, `audio\` and `voices\` (wait for the TV lane, see report-only), `script.json`,
  `SOURCES.md`, all code and notes.
- **Proof:** the episode's main video (the biggest mp4 at the top level or in `out\` that is not a short, vertical or teaser cut) is
  tracked and pushed in `heartbeat-observatory\tv\` **byte for byte** (same size and git id, not just the same name); its live URL
  answers 200; that site file was first committed at least 14 days ago.
- **Waits for the TV lane:** a making-of folder holding a video bigger than the kept final and at least 90% as long (a better master,
  e.g. ep4/ep5/ep7 `work\full*.mp4`) is not cleared; it is listed under "Waiting".
- **Age:** 14 days after it went live, and folder quiet 14 days. **Deep:** 7 days.
- **Why safe:** the finished episode is on the site and in git, and the master copy stays here. About 3 GB now.

### R5. DONE scratch (the plan-as-we-go rule)
- **Path:** a folder named `_scratch` in a build area, or a folder named in a DONE line's `scratch:` field that is inside a build area.
- **DONE line** (in `DONE.md` in the project folder, or in `projects\msi-cleanup\DONE-OLD.md` for old projects):
  `DONE <YYYY-MM-DD> | product: <path and/or live URL> | scratch: <folder> | by: <AI>`
- **Proof:** the product passes the product check (every check the line names); the product is not inside the scratch folder; nothing
  in the scratch folder changed after the DONE date; the scratch folder has no `.git` inside; it is not on the NEVER list (nor anything inside it).
- **What counts as a DONE line (11/30 fixes):** in a project's `DONE.md` the scratch must be a folder named `_scratch...` inside that same
  project folder (`scratch: .` or any other folder = listed for its lane, never cleared). `DONE-OLD.md` (main seat) may name other folders.
  Lines inside code fences, lines with `<` or `>` (templates), lines with an empty `by:`, and DONE.md files of cloned repos never count.
  A folder product must hold a finished file (video, picture, .glb, .html) outside the scratch.
- **Age:** 3 days after the DONE date. **Deep:** 1 day.
- **Why safe:** the builder said where the finished thing lives, and the sweep proves it is there before touching anything.
- **Old projects (catch-up):** the main seat writes DONE-OLD lines after checking each product live. From the maps: `Renders\<episode>\frames`
  (each episode on the site), `necklace-unreal\Saved\LoftPeople` (`homes/people/*.glb` live), `Saved\MovieRenders\News`
  (`joe_lipsync_test.mp4`, `vex_talk_test.mp4`), `Saved\MovieRenders\Ep01_Shot001` (`tv/drafts/necklace-ep1-shot001.mp4`; Shot003 has no mp4:
  make it first), `turkey-work\trailer\work` (`turkey-trouble-clip.mp4`, kept next to it), Pioneer `voices/work/renders/space`
  (science ep11), Voyager pieces (science ep12, from 12/13), `mirror-post\build` (its 3 mp4s).

### R6. Finished extra working copies of the website code (git worktrees)
- **Path:** every extra entry in `git worktree list` of `C:\Users\lilli\Projects\heartbeat-observatory` (and of any other repo in `Projects`).
  Never the main copy.
- **Proof:** `git fetch origin` worked; no changed tracked files (`git status --porcelain --untracked-files=no` is empty);
  `git merge-base --is-ancestor HEAD origin/main` is true; no running process uses the path; no link inside.
- **Files git does not track (untracked AND ignored, 11/30 fix):** outside rebuildable folders (`node_modules`, `dist`, `.next`, `target`,
  `.venv`, ...) and throwaway browser profiles, any picture, video, sound, 3D file or PDF, or any file over 1 MB = the worktree is kept
  (they are results, often the only copy: the 10/3 phone checks in `ho-cargo`/`ho-voices`, the crew QA photos in `ho-crew`). Small notes
  (under 1 MB, 20 MB in all) are saved first; a failed save keeps it.
- **How:** `git worktree remove --force <path>`, then `git worktree prune`. Never by deleting the folder.
- **Age:** 14 days. **Deep:** 3 days.
- **Why safe:** every line of code in it is already in main on GitHub; a fresh copy takes about a minute. ~20 GB now
  (`ho-cosmos` and `ho-grok` stay: they hold unsaved changes).

### R7. Second copies of a GitHub repo
- **Path:** a full clone in a build area whose `origin` address matches a main copy that stays: `Projects\heartbeat-observatory` for the
  website; `AI-Shared\projects\accumulation-sort\clones\<repo>` for his other repos (the reading library). **Nothing directly in
  `clones\` is ever a candidate** (the library's scripts read every folder there).
- **Proof:** every commit on any branch, tag or HEAD is on GitHub **now** (compared with `git ls-remote`, so a branch deleted on GitHub
  does not count); no changed tracked files; no stashes; R6's rule for files git does not track; no script in its project names it
  (`accumulation-sort\work` stays: `digest.py` and `tools/sort-review-page.py` read `work\tiers.json`).
- **Age:** 30 days. **Deep:** 14 days.
- **Why safe:** the same history is on GitHub and in the main copy. Today: `accumulation-sort\clones-b`, `accumulation-sort\clones\heartbeat-observatory`,
  `AI-Shared\scratch\terra-mailbox-site` (~8.4 GB; terra's one unique draft `admin/mailbox/index.html` gets saved first).

### R8. Downloaded helper code that one command rebuilds
- **Path:** in a build area: `<project>\node_modules` where the project has `package.json` and a lockfile; Rust `target\` where the project
  has `Cargo.toml` + `Cargo.lock` (always keep `target\release\bundle`, the finished installers); Python `.venv` only if the project has
  `requirements.txt` or `pyproject.toml` AND every package folder over 100 MB inside the `.venv` is named there or in a "Rebuild" section of its README.
- **Proof:** no file in the project outside these folders changed in the age window; no scheduled task, running process or script names
  the path; the project is not on the NEVER list.
- **Age:** node_modules and target 30 days, `.venv` 60 days. **Deep:** node_modules and target 14 days; `.venv` never in deep mode.
- **Why safe:** `npm install`, `cargo build` or `pip install -r` puts the same thing back. Today: `livi-organism\node_modules` 0.69 GB,
  the Zeus build leftovers 2.2 GB. `hb-vision\.venv` fails the proof until its README has the torch line.

### R9. Download copies the tools keep (cleared by their own command)
- **What:** `npm cache clean --force` (only `_cacache`, never `_npx`), `uv cache prune`, `pnpm store prune`, `pip cache purge`, `scoop cache rm *`.
- **Proof:** the tool's own command does the work; no `npm`/`npx`/`wrangler` process, `uv`, `pip`, `pnpm` or `scoop` running at that moment.
- **When:** Sunday's 11 AM sweep, or any day that cache is over 5 GB, and in deep mode.
- **Why safe:** these are copies of downloads; the tool downloads again whatever it needs. ~13 GB now (npm 5.7, uv up to 6.5:
  uv shares files with project folders, so measure before and after).

### R10. Installers for programs that are already installed
- **Path:** top level of `C:\Users\lilli\Downloads\` (`.exe .msi .msix` only); `AppData\Local\kimi-desktop-updater\installer.exe`
  (never `pending\`). Deep mode only: `AppData\Local\Ollama\updates_v2\*\OllamaSetup.exe` (it downloads itself again).
- **Proof:** the same program is in Windows' installed-apps list at the same or a newer version than the installer's own version number.
  Version unreadable = keep. The newest installer of each program stays if it is newer than what is installed (today `Grok_Bot_1.2.3_Setup.exe`).
- **Age:** 14 days in Downloads.
- **Why safe:** the program is installed and the maker offers the installer again. ~4.5 GB now. Zips, documents and class files are never touched.

### R11. Old program versions left after an update
- **What:** `scoop cleanup *` (scoop removes old versions, keeps the current; `scoop\apps\codex` holds 10 versions, 4.5 GB);
  files in `.grok\downloads\` that match (SHA-256) the installed `grok.exe` or `grok.exe.old`, or are older versions; `.grok\bin\*.old`;
  `.codex\.sandbox-bin\codex-command-runner-*.exe` except the newest two; `.cache\codex-runtimes\*.previous-*`.
- **Proof:** the current version runs (`--version` answers, only for command-line tools like codex, git, node, python; a program with
  a window is never started: its current folder must hold its program files); the file is not in use.
- **Age:** 7 days after the newer version arrived.
- **Why safe:** the working version stays; old ones are only kept "just in case" by the installer. ~5 GB now.

### R12. One-off AI model downloads no script uses
- **Path:** `C:\Users\lilli\.cache\huggingface\hub\models--<org>--<name>\`.
- **Proof:** no script or project note names `<org>/<name>` (shared check); last opened over the age; not on the NEVER list.
- **Age:** 30 days since last opened. **Deep:** 14 days.
- **Why safe:** a model downloads itself again the first time a script asks. Today: `faster-whisper-large-v3` (2.88 GB, used once 11/5) qualifies
  from 12/5. Hunyuan3D stays (named in `FOURTH-PIECE.md`).

### R13. Old test browsers nothing asks for
- **Path:** `AppData\Local\ms-playwright\<browser>-<revision>\`.
- **Proof:** no Playwright install that ran in the last 90 days asks for that revision (its `playwright-core\browsers.json`); last opened
  over 60 days ago; never the newest revision of each browser.
- **Why safe:** `npx playwright install` brings any of them back. Today `chromium-1228` (0.67 GB) qualifies only if its two old askers stay idle.

### R14. Windows' throwaway files and the Integrity Test's leftovers
- **Path:** top-level items in `C:\Users\lilli\AppData\Local\Temp\`. **Skip `Temp\claude\` completely** (a live store; deleting old pieces
  inside it breaks it). `Temp\hb-integrity\run-*` only when no `integrity_test.py` process runs (a crashed test's leftovers, any age).
- **Proof:** quiet for the age; not in use (a file held open is not even listed; folders: rename check).
- **Age:** 2 days. **Deep:** 1 day.
- **Why safe:** programs make these and do not need them later. (WHEN-IT-BREAKS.md's "Temp older than 2 days" line needs "except Temp\claude".)

### R15. Unreal's old crash backups and logs
- **Path:** `necklace-unreal\Saved\Autosaves\**`, `Saved\Crashes\*`, `Saved\Logs\*.log` (keep the newest 10), and the same in
  `Documents\Unreal Projects\*\Saved\`.
- **Proof:** no Unreal editor running.
- **Age:** 30 days.
- **Why safe:** Unreal only offers an autosave right after a crash in that same sitting; the real assets are saved in `Content` (and backed up). 1.7 GB now.

### R16. Google Drive's set-aside copies
- **Path:** files over 10 MB in `AppData\Local\Google\DriveFS\lost_and_found\<id>\`; `DriveFS\Logs\*.txt`.
- **Proof:** lost_and_found: the same size and SHA-256 exists in a kept place on C: (not lost_and_found, not Temp). Logs: older than 60 days,
  never the newest 5, and while the MSI data hunt is open (`state/msi-data-hunt.md`; open unless it has a line `Status: closed`;
  unreadable = open) every log from 10/9/2026 on stays.
- **Why safe:** an exact copy stays elsewhere; old logs are not read by Drive. ~0.6 GB now. The small rest of lost_and_found stays.

### R17. Exact duplicates (one copy always stays)
Jaron, Mon 11/30/2026 12:50 PM: "any doubles can always have this done." (Asked about the two screen recordings saved twice.)
- **What:** two or more files with byte-identical content. One copy stays; the rest can go.
- **Where it looks:** `C:\Users\lilli\Videos`, `Downloads`, `Documents`, `Music`; `Pictures` only if Windows keeps Pictures at exactly
  `C:\Users\lilli\Pictures` and OneDrive does not back it up (today it is `OneDrive\Pictures`, so Pictures is not looked in; unreadable =
  not looked in); `C:\Users\lilli\AI-Shared\scratch`. Only files of **50 MB or more**.
- **Where it never looks:** anything under OneDrive (a delete there also deletes from the cloud) or with "onedrive" in its path; Google
  Drive's `G:` drive and any other drive; cloud placeholder files (never even read); `.claude`, `.secrets`, any path with `.env` in it;
  sapling, creature-observatory or Tessa data; git folders (a folder holding `.git` is not entered, and files the AI-Shared repo tracks in
  `scratch` are skipped); a program's project folder below the top (a `.uproject`, `.sln`, `package.json`, Unity `Assets`+`ProjectSettings`,
  Maya `workspace.mel` ...: a copy there is a working part of the project); rebuildable folders (`node_modules`, `.venv`, `target` ...);
  hard links (two names for one file free nothing); links; everything else on the NEVER list (only NEVER #9's personal folders are opened
  to this rule, and only these ones).
- **Proof:** every copy has the same size AND the same full SHA-256. Only files whose size matches another file are read, so the run stays
  cheap. Right before deleting, both the copy and the one that stays are read again in full; any change = kept. The copy that stays must
  still exist, pass this rule's never list, and not be cleared by another rule in the same run (R17 runs last).
- **Which copy stays,** in order: (1) the copy in the canonical folder, where Windows' own tools save (`Videos\Screen Recordings`,
  `Videos\Captures`, `Pictures\Screenshots`, `Pictures\Camera Roll`), then a copy filed in a personal folder, then Downloads, then scratch;
  (2) the oldest created time; (3) the shortest path. A copy inside a `_scratch` folder or a DONE line's scratch is never the one that stays;
  if every copy is there, all are kept and that rule decides. Every log line names the copy that stays and why.
- **Same safety as the other rules:** dry run by default; the rule's first day is list-only; each copy waits one day on the list; nothing
  while the news runs (the daily wait, plus a check in the proof); a file open in another program is kept; no script may name the copy
  (a script naming it keeps it); every deletion is a line in `state/cleanup-log.md`.
- **Runs:** in the 12:30 PM daily sweep only (last step). Not in the news guard: personal folders are never touched at night.
- **Age:** none beyond the shared checks (changed in the last day = kept; one day on the list).
- **Why safe:** the same bytes stay in one place, and the copy that stays is checked again at the moment of deleting. On 11/30 the main seat
  cleared the two screen-recording doubles by hand after a SHA-256 match (0.72 GB, `state/cleanup-log.md`); R17 makes it a standing rule.

## NEVER (no rule ever deletes these, the news guard included)

1. **The finished news shows:** `necklace-unreal\Saved\MovieRenders\Ep_*.mp4`. The MSI holds the only copy of 9/27-10/16 (and 10/18, 10/27,
   11/1, 11/12) and the only full-quality copy of everything before 11/17. The off-MSI backup skips `Saved`. Not a rule, ever. Only if one day
   the same SHA-256 is proven in an off-MSI copy and a test restore of it passed could the main seat decide otherwise. They grow only ~2.5 GB a month.
2. **Other finished things:** any file named as a product in a DONE line; episode top-level files, `out\` folders, posters, `script.json`, `plan.json`;
   the 3 `tv/shows/keepers-light-ep1/2/3-social-vertical.mp4` not in git; `turkey-trouble-clip.mp4`; the `mirror-post` mp4s; the Zeus installers in `target\release\bundle`.
3. **The news machine:** `C:\Program Files\Epic Games\UE_5.8`; `necklace-unreal` project file, `Config` and all of `Content` except R2's exact
   per-day pairs (Joe, Vex, sets, maps, MetaHumans, Characters, LoftPeople, Inventor, `Lines`, `MoveTest`); `SetSource`; `Projects\necklace-voices`
   with its `.venv` (Joe's voice every morning); `projects\news-show`; today's `NewsAudio` folder and the last 14 days (only their throwaway
   `.chrome` browser may go); the kept small files of every day. The folders `necklace-unreal`, `Saved`, `Saved\MovieRenders`, `NewsAudio`,
   `Content\NewsAudio`, `Content\Cinematics`, `turkey-work`, `turkey-work\trailer` and every whole project folder (`Projects\<x>`,
   `Renders\<x>`; R6 worktrees excepted) are never a candidate themselves.
4. **Speed-up files for the render:** `AppData\Local\UnrealEngine\Common\Zen`, `...\DerivedDataCache`, `AppData\Local\NVIDIA\DXCache`, `GLCache`,
   `OptixCache`. Deleting them makes the next render slow and risks 8 AM. They trim themselves.
5. **Voices and models in use:** `models--hexgrad--Kokoro-82M` (Joe), `models--ResembleAI--chatterbox` (the Necklace cast is locked on it),
   `faster-whisper-small.en` and `-base.en` (TV voice checks), every Ollama model (`qwen3.5:9b` writes the news paper book). The sweep never runs `ollama rm`.
6. **Sapling:** `C:\Users\lilli\Projects\sapling` (Kimi's lane; most of it has no off-MSI copy).
7. **The creatures and Tessa:** `Projects\creature-observatory`, `creature-second-data`, `creature-work`, Fable's folders (Fable's lane, private).
8. **Paused on purpose:** `AI-Shared\projects\fly-brain`, `C:\Users\lilli\Fly-Lab` (only copy of its results), and the other paused items in SITE-BACKLOG.md.
9. **Personal files (Jaron's and his partner's):** Documents, Desktop, Pictures, Videos, Music, Downloads (except R10 installers and R17's exact
   duplicates, where one copy always stays), `OneDrive` (deleting there deletes it from the cloud; never, R17 included), `iCloudDrive`,
   `.claude\uploads` (everything he sent from his phone), `AI-Shared\projects\music`, class files and textures, `syl\data.db`.
10. **Every AI's memory:** all of `.claude\projects` (every chat and helper record, "(fork)" copies included), `.codex\sessions` and
    `thread_history_*.sqlite`, `.grok\sessions`, `.kimi*`, `AI-Shared\transcripts`, `.claude\voice`.
11. **Live tools:** `hb-render`, `hb-core`, `hb-vision\out` and `bake`, `Projects\heartbeat-observatory` (the site deploys from it), `AI-Shared`
    itself (tools, state, the repo) outside R4/R5 paths, `.codex\runtime\unfinished-island` (138 scripts load Playwright from it), `.cache\puppeteer`
    (Desktop Commander), the current versions of every program, `source\zeus-ai` (one unpushed change), `scoop\persist`, `scoop\apps\*\current`, `.venvs`.
12. **Storage that apps manage themselves:** `Claude-Data` (use the app's Storage setting), Google Drive's `content_cache` and database files (and the
    `*.corrupt*` / `*.bad-*` copies while the data hunt is open), Docker's and WSL's disk files (`*.vhdx`), `kimi-desktop-updater\pending`,
    Epic's update files, Visual Studio's Package Cache.
13. **Windows:** `pagefile.sys` (63 GB, Windows-managed), `hiberfil.sys`, `swapfile.sys`, `C:\Windows`, `System Volume Information`, `Recovery`, every
    Recycle Bin (emptying it is permanent: the owner's choice), `Program Files`, `Program Files (x86)`, `ProgramData` (programs only come off through
    their own uninstaller, never through the sweep).
14. **Secrets:** `.env` files, `~/.secrets`, key files. Never read, never deleted.
15. **Anything in use or new:** held open, named in a running program's command line, changed in the last 24 hours (except R1 `.chrome` and R14 test
    leftovers), or inside a run window.
16. **Any git folder with work not on GitHub:** changed tracked files, unpushed commits, stashes (today `ho-cosmos`, `ho-grok`, `zeus-ai`).
17. **Anything that matches no rule.**

## NEWS GUARD (task "HB News Disk Guard", 2:00 AM, finished by 3:30 AM)

The render (3:50 AM) needs about 86 GB at its peak. The guard makes sure **at least 100 GB is free by 3:30 AM** (as Windows shows it).
Why 2:00: the Integrity Test (1:15-1:45 AM, ~34 GB of its own temp files) is over and the 2:38 GPU guard has not started yet. A guard
that starts at or after 3:30 (missed, or the MSI was asleep) writes one log line and does nothing (no buzz).

1. If `integrity_test.py` is still running, wait (up to 3:10); if `offsite_backup.py` is still running, wait (up to 2:45). Then measure
   free space on C:. If the Integrity Test still runs, its temp folder counts as free (it gives it back by itself).
2. **100 GB or more:** log one line in `state/cleanup-log.md`. Done.
3. **Under 100 GB:** apply the rules more deeply (still allowlist, still the NEVER list, still every proof). After each step, measure again
   and stop as soon as free space is 100 GB or more:
   1. R14: Integrity Test leftovers, then Temp at 1 day
   2. R3: news frame folders (show file exists, or the day can be filmed again and is 1 day old)
   3. R1: `.chrome` folders of every day except today
   4. R5: DONE scratch at 1 day
   5. R9: tool download copies (npm, uv, pnpm, pip, scoop)
   6. R10: the pending Ollama installer
   7. R1: news-day pieces older than 14 days (no deeper: NEVER #3)
   8. R6, R8: worktrees at 3 days, node_modules and target at 14 days
   9. R2: Unreal per-day copies older than 7 days (only with no Unreal editor running, before 3:15 AM)
   10. R3, R4, R7, R12 at their deep ages
4. **Still under 100 GB at 3:30 AM:** buzz Jaron's phone once (ntfy, one plain line), and send the numbers and the biggest growth since yesterday
   to the main seat (`python tools/mailbox.py send --from msi-sweep --to claude ...`). The line:
   `MSI disk: 84 GB free before tonight's news, it needs 100. The cleanup cleared everything it safely could. The news will still try, and an AI will clear more after 9 AM. Nothing for you to do.`
   (numbers filled in). Never more than one buzz a night.
5. The guard never deletes the finished shows, the speed-up files, today's news folder, or anything on the NEVER list to make room.

## Report only (listed daily in `state/disk-plan.md`, never deleted by the sweep)

- **New "(fork)" chat copies:** any `.jsonl` over 500 MB in `.claude\projects\C--Users-lilli-AI-Shared\` that is not the main chat (6cacb0b9) or
  Fable's (92210a7d). One appeared after the 11/22 Windows-update restart. The main seat checks it byte for byte and removes it through the
  Claude app's own delete (today: 87aff448 3.81 GB and 240445df 1.29 GB, already proven exact copies in `map-aitools.md` rows 4 and 17).
- `Temp\claude` over 5 GB (it grew 1.6 GB in one evening on 11/29).
- Any folder that grew over 5 GB since yesterday and matches no rule.
- The finished news shows with no off-MSI copy (count and GB), until the backup covers them.
- Free space now, the lowest point in the last 24 hours (the render peak), and days left until under 100 GB at the current pace.
- Items kept because their proof failed (for example "10/1: no show file, pieces kept").
- Waiting on a lane's answer (from the maps; each becomes a rule or a DONE-OLD line once answered): TV `audio\` and `voices\` folders (TV lane);
  Hunyuan3D and `.rembg` models (Fourth Piece owner); `hb-vision\.venv` (torch line in README); drone-truck looks not picked (~2.6 GB, after Jaron picks);
  `Content\LoftPeople` and the old Jalen copies (Unreal Reference Viewer check, then delete in the editor); Drive's broken copies and recent logs (data hunt);
  `.venvs\nvidia-ai` 5.2 GB (6/4, not mapped yet).

## Not the sweep's job (bigger one-time choices; an AI seat does each after one check, through the program's own uninstaller)

Unreal 5.6 (25.8 GB; the Tessera owner says 5.8 is fine), old Unity 6000.4.9f1 (11.6 GB; games lead), Docker (11.1 GB; look inside once first),
WSL Ubuntu (2.9 GB; look inside once first), BlueStacks (0.5 GB), Epic's update files (open the launcher once). Jaron answered the three owner
questions on 11/30 at 12:55 PM (`state/timeline.md`): the "My Laptop" zips in Downloads stay (the original is in Google Drive; kept as the spare);
the two screen recordings saved twice were cleared after a SHA-256 match and doubles are now rule R17; his partner doesn't need Photoshop, so 2025 and
2026 come off through Creative Cloud (an AI job, not done yet).

## Plan as we go (every build follows this)

1. **One scratch place per job.** Everything made only to make the thing (frames, test renders, rough cuts, exports, one-off downloads) goes in
   `_scratch\` inside the project. Unreal renders go in `Saved\MovieRenders\<job>\`. The finished thing never goes in `_scratch`.
2. **Finished things go home:** onto the site (pushed) or the project's `out\` folder.
3. **One DONE line when finished,** in `DONE.md` in the project folder:
   `DONE 2026-11-30 | product: heartbeat-observatory/tv/science/science-ep12-voyager-one-light-day.mp4 (live URL) | scratch: _scratch | by: <AI>`
4. **The sweep does the rest:** 3 days later it checks the product is really there and clears the scratch. No DONE line = nothing is cleared;
   after 30 quiet days it is listed as "unfinished?" for that lane (not for Jaron).
5. **The news cleans up after itself** (built into its scripts, the sweep is only the backup): frames go once the show is made (already built),
   `.chrome` goes right after the voices, old days follow R1/R2.

## Follow-ups

- (Done 11/30) `tools/daily_cleanup.py` and the two tasks "HB Daily Cleanup" (12:30 PM) and "HB News Disk Guard" (2:00 AM).
- (Done 11/30) R17 exact duplicates in `tools/daily_cleanup.py`, with `--test` cases (identical = one goes, one stays; same size but different = both
  stay; a OneDrive copy is refused).
- **Main seat:** add `necklace-unreal\Saved\MovieRenders\Ep_*.mp4` to the off-MSI backup (5.9 GB, ~2.5 GB a month): it is the one real loss
  risk found, and until it is done R1 keeps every old day's voices, wall pictures and phone cuts (about 23 GB) and R2 keeps Unreal's day copies.
  (The studio itself is already backed up nightly; only `Saved` is skipped. `map-renders.md` note D said otherwise; the backup log shows it.)
  The data hunt (the MSI damages data now and then) is one more reason.
- In the news scripts: delete the day's `.chrome` after the voices; R2 with Unreal's own asset delete at the start of `episode_render.py`.
- WHEN-IT-BREAKS.md: the Temp line gets "except Temp\claude". (Done: it points at the cleanup and its log.)
- The retired `tools/drive_backup.py` uses `robocopy /MIR`: if "AI-Shared Mirror" or "Necklace Unreal Backup" is ever turned back on,
  every cleanup deletion becomes a Google Drive deletion. Check that before turning either on.
- News lane: `run_rendered_news.ps1` line 81 trusts any show file over 10 MB before it deletes the frames; it could use the same
  play-through check (`ffmpeg -v error -xerror -i <mp4> -map 0 -f null -`).
- Backlog U-15 ("delete nothing, list for Jaron's one yes") is replaced by this rulebook (Jaron's 11/30 words).
- Put the `_scratch` + DONE line rule into the builder briefs.
- The main seat writes `projects\msi-cleanup\DONE-OLD.md` for the old projects listed under R5.

First pass by the general rules: about 110 GB (112 GB free now to about 220 GB). About 8 GB more after R2's one-day test, and about 30 GB
more once the old projects have DONE lines.
