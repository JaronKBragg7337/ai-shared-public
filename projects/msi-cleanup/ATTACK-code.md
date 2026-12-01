# Attack on the cleanup code (Skeptic 1: code), Mon 11/30/2026

Checked: `tools/daily_cleanup.py` (all 3,042 lines) against `RULES.md`, today's dry run (`last-dry-run.md`, 10:56 AM), and the
real disk (read-only: git, file listings, scheduled tasks, registry, one look at a missing page on the live site).
Nothing was changed, deleted, stopped or started. The script was not changed.

## For Jaron (plain words)

The cleanup is careful in most places, and it already protects the finished news shows file by file. I found 2 holes that can
lose real work and 1 that weakens the news archive:

1. **The "never touch" list only checks the outer folder name, not what is inside the folder.** If an AI writes one wrong
   "finished" note, a folder holding the news shows could be deleted. Today the only thing stopping that is that a new show
   lands every morning.
2. **Tomorrow's run would delete about 56 phone-test screenshots** in two spare copies of the website code (`ho-cargo`,
   `ho-voices`). They exist nowhere else. The cleanup only saves small files (under 1 MB) and skips some files entirely.
3. **Old news days end up with only one copy.** Once the pieces of an old day are cleared, the finished show on the MSI is the
   only copy. The backup skips that folder, and the website drops shows after 14. If that one file gets damaged, the day is gone.

None of this needs you. The fixes are below for the AI that works on the script. Because today's dry run already used up every
rule's "list-only first day", any real run from tomorrow (12/1) on deletes for real. So the three fixes above go in first.

## Before the first `--apply` (12/1 or later)

- `state/cleanup-rules-seen.json` marks all 16 rules as seen on 2026-11-30, so all of them are live tomorrow. No "MSI Daily Sweep" or
  "MSI News Guard" task exists yet (checked `schtasks`), so nothing runs unless someone runs `--apply` by hand.
- Fix C1, C2 and H1 before that run. If they can't land first, remove `R1`, `R5` and `R6` from `cleanup-rules-seen.json` so those
  rules go back to list-only.

## The list

| ID | Severity | Status | One line |
|---|---|---|---|
| C1 | CRITICAL | latent, real path | The NEVER list checks only the candidate's own path, never what is inside it. A folder holding the news shows, the turkey clip or a DONE product can be deleted whole |
| C2 | HIGH | **confirmed on disk** | R6 removes worktrees with `--force` but only checks tracked files. 56 untracked screenshots in `ho-cargo` + `ho-voices` would be lost tomorrow |
| H1 | HIGH | confirmed facts | R1 leaves the MSI's `Ep_*.mp4` as the only copy of each old news day, and the length check passes on a damaged show |
| M1 | MEDIUM-HIGH | **confirmed on disk** | 8.3 short names (`NECKLA~1`, `CREATU~1`, `NECKLA~2`, `HEARTB~1` exist on C:) slip past the NEVER list and the "never touched" words |
| M2 | MEDIUM | confirmed in Python | `os.path.abspath` drops trailing dots and spaces, so an entry `X.` becomes a candidate for a different, real `X` |
| M3 | MEDIUM | latent | Any unexpected error stops the whole run. In the news guard that means no phone buzz, and a renamed folder can be left behind forever |
| M4 | MEDIUM | latent | The "changed recently" and "quiet" checks are not repeated at delete time. "Quiet" uses modified time only, which copies and unzips carry over |
| M5 | MEDIUM | latent | The 11 AM sweep never checks whether the news is still running (it may run until noon, or an old day may be re-rendered) |
| M6 | MEDIUM | latent | R3 checks only the top level of a frame folder but deletes the whole tree. "Any video of the project" counts as proof, and phone photos look like frames |
| M7 | MEDIUM | latent | R3's news-frames proof is "mp4 over 10 MB" with no length check. A half-finished encode (from a full disk) passes |
| M8 | MEDIUM | latent | DONE-line holes: `scratch: .` is the whole project; a folder "product" passes because the scratch sits inside it; example lines and clone DONE.md files count |
| M9 | MEDIUM | spec conflict | RULES NEVER #3 protects the last 14 news days "the news guard included", but the guard's R1 deep mode clears them at 7 days |
| M10 | MEDIUM-LOW | **confirmed on disk** (c) | R4 matches the episode by file name only; a live short or vertical can stand in for the main episode; it deletes higher-quality masters in `work\` |
| M11 | MEDIUM-LOW | latent | R7 judges "pushed" from stale local refs (no fetch), and it misses commits on a detached HEAD, tags and ignored files |
| M12 | MEDIUM-LOW | latent | If the system clock jumps forward, every age gate opens and "today's news folder" stops being protected |
| L1 | LOW | latent | The guard over-cleans when the Integrity Test runs past 3:10, and a guard that starts after 3:30 still buzzes Jaron |
| L2 | LOW | latent | R16 counts the data hunt as closed if `msi-data-hunt.md` can't be read or contains "hunt is closed" anywhere in its first 4,000 characters |
| L3 | LOW | latent | An entry whose status can't be read is treated as a link: `scan` skips it without counting an error, then `remove_tree` unlinks it |
| L4 | LOW | checked: none today | `has_link` is recorded but never refuses. R6 relies on git not following a junction inside a worktree |
| L5 | LOW | confirmed, no loss today | Saved notes go to `saved/<date>/<basename>`. 60 R4 targets share 17 names, and the two library clones share one, so same-named files overwrite each other |
| L6 | LOW | latent | No single-run lock |
| L7 | LOW | latent | R11 runs `<app> --version` through scoop shims, which can open program windows and proves nothing for GUI apps |
| N1-N5 | NIT | | Rules that can never fire, dead stash check, stale RULES.md, robocopy /MIR coupling, node_modules test keys blocking R8 |

---

## C1. CRITICAL: the NEVER list never looks inside a folder

**Where:** `refuse()` lines 536-560, `never_reason()` lines 981-1050, `evaluate()` 801-825.

**What goes wrong:** `refuse()` runs `never_reason()` on the candidate's own path only. Many NEVER items are files or subfolders
(`Saved\MovieRenders\Ep_*.mp4`, `.uproject`, `turkey-trouble-clip.mp4`, `mirror-post\*.mp4`, `release\bundle`, episode `out\`, any
DONE product). A folder that *contains* one of them is not refused. These container folders are not on the NEVER list:
`Projects\necklace-unreal\Saved`, `...\Saved\MovieRenders`, `Projects\turkey-work`, `...\turkey-work\trailer`, and every top
folder in `Projects\` (`refuse` only blocks depth 0). 12 of the 49 folders in `Projects\` have no `.git` (cosmos-work,
turkey-work, trailer, hb-render-research, syl-survey, padcheck, perf, ...), so the `has_git` refusal doesn't help there.
`done_products()` is an exact-path match too, and it is empty until R3 loads the DONE lines. R14 and the guard's first steps run
before that.

**Concrete path to losing the news archive:** an AI finishing a TV render writes in its DONE.md
`DONE 2026-12-05 | product: https://heartbeatobservatory.com/tv/x.mp4 | scratch: ..\necklace-unreal\Saved\MovieRenders | by: x`.
`resolve_rel` turns that into `Projects\necklace-unreal\Saved\MovieRenders` (inside the Projects build area, no NEVER prefix, no
`.git` inside). The only thing that keeps it today is "changed in the last day" / "changed after the DONE date", because a new
`Ep_<today>.mp4` lands every morning. If the news stops writing there for 4+ days (paused, broken, or moved to the cloud GPU), R5
deletes all ~65 shows, the only copies (the backup skips `Saved`).

**Exact fix (three layers, all small):**
1. Apply the NEVER list to the contents. Give `scan()` a `guard` callback, called for every file and folder it visits with
   `rel = norm(e.path)[len(norm(cfg.home)) + 1:]`. The callback returns `never_reason(rel, rule, run)` or a REFUSED_WORDS hit or
   `norm(path) in done_products()`. The first hit sets `r.never = reason`, and `evaluate()` refuses with "it holds something on the
   NEVER list: <reason>". (Change R2's allowance regex to `.../e\d{8}(/.*)?` so R2's own folder contents pass.) Run
   `run.done_lines()` once at the start of every run, before any step, so `done_products()` is never empty.
2. Add exact-folder NEVER entries (refuse only when `rel == entry`, so R1/R3/R15 subfolders still work):
   `projects/necklace-unreal`, `projects/necklace-unreal/saved`, `projects/necklace-unreal/saved/movierenders`,
   `projects/necklace-unreal/newsaudio`, `projects/turkey-work/trailer`, and every `<build area>/<top folder>` (depth 1 below
   Projects, Renders and .codex/local-builds).
3. R5: accept only a scratch folder named `_scratch` (or starting with `_scratch`) that sits inside the DONE.md's own folder.
   Any other `scratch:` value goes to the "Waiting" list as "DONE line names a folder that is not a _scratch: for its lane".
   DONE-OLD.md (written by the main seat) may name other folders, but layer 1 still applies.

## C2. HIGH (confirmed): R6 destroys untracked and ignored files in worktrees

**Where:** `find_r6` prove lines 1963-1975, `_delete_worktree` 925-947, `save_untracked` 1159-1182.

**What goes wrong:** the proof uses `git status --porcelain --untracked-files=no`. Untracked files are never checked.
`save_untracked` copies only untracked files under 1 MB (`--exclude-standard` also skips every ignored file), and then
`git worktree remove --force` deletes everything.

**Evidence (today's WOULD CLEAR list, rows 47-48):**
- `C:\Users\lilli\Projects\ho-cargo`: 34 untracked + 22 ignored files. The untracked ones are
  `games/the-cosmos/docs/qa/phone-check/2026-10-03/live-*.png`, and 6+ of them are 1.2-3.0 MB.
- `C:\Users\lilli\Projects\ho-voices`: 22 untracked of its own (different sizes from ho-cargo's, so a different capture).
- Neither the main copy (`Projects\heartbeat-observatory`, 0 `live-*` files) nor `origin/main` (0) has them. They are the only
  copies of the 10/3 live phone checks. RULES R6 says "small notes and results saved first", but the big results are not saved.

**Exact fix:** in R6's prove, after the status check, add:
```python
rc, out, _ = git(wt, 'ls-files', '--others', '-z', timeout=120)          # untracked AND ignored
if rc != 0: return False, 'could not list its untracked files'
REBUILD = ('node_modules/', 'dist/', '.next/', 'target/', '__pycache__/', '.venv/', '.cache/')
for rel in [x for x in out.split('\0') if x]:
    if any(('/' + rel.lower()).find('/' + r) >= 0 for r in REBUILD): continue
    try:
        if os.lstat(xp(os.path.join(wt, rel))).st_size >= MB:
            return False, f'it holds a file over 1 MB that is not in git ({rel[:80]})'
    except OSError: pass
```
Make the same change in `save_untracked` (drop `--exclude-standard`, skip the REBUILD folders) and in R7's prove (lines 2030-2038).

## H1. HIGH: R1 leaves one copy of each old news day, and the length check passes on a damaged show

**Where:** `find_r1` 1557-1612, `show_check` 617-652.

**Facts checked:** the offsite backup's "necklace" set skips `Saved` (`tools/offsite_backup.py` lines 51-52). The site keeps the
newest 14 episodes and deletes the rest (`publish_video.py` lines 62-63). The full show is not on YouTube when it runs over 15
minutes (`social_daily.py` around line 389; shows are 20-48 min). The wall pictures can't be captured again later. After R1,
the offsite backup keeps the deleted pieces only 30 more days (`KEEP_DAYS = 30`, then `prune`). From then on, `Ep_<date>.mp4`
on the MSI is the only copy, on the machine the data hunt says damages data now and then. Also, the show is encoded with
`-movflags +faststart` (`run_rendered_news.ps1` line 208), so its index sits at the front. A file that is truncated or damaged
later still reports the full planned length to `ffprobe -show_entries format=duration`, and `show_check` passes.

**Exact fix:**
1. Make the RULES follow-up a precondition instead of a follow-up. Add `necklace-unreal\Saved\MovieRenders\Ep_*.mp4` to an
   offsite set (5.9 GB now, about 2.5 GB a month). Then `show_check` also requires that the offsite manifest lists `Ep_<tag>.mp4` with
   the same size and SHA-256. Until that exists, R1 clears only `.chrome\` and `dry\` (voices made again from `script.json`)
   and keeps `walls\`, the day `.wav` files and `vertical\`. Apply the same gate to R2.
2. Add a decode check to `show_check`: `ffmpeg -v error -xerror -i <mp4> -map 0 -f null -`. It passes only if rc is 0 and stderr is
   empty. Cache the result in `state/cleanup-show-checks.json` keyed by `(size, mtime)`, so each show is decoded once (a minute
   or two each). Spread the first pass over several runs (for example 10 shows per run).

## M1. MEDIUM-HIGH (confirmed): 8.3 short names bypass the NEVER list

**Evidence:** `dir /x C:\Users\lilli\Projects` shows `CREATU~1` = creature-observatory, `CREATU~3` = creature-second-data,
`NECKLA~1` = necklace-unreal, `NECKLA~2` = necklace-voices, `HEARTB~1` = heartbeat-observatory, `NEWSAU~1` = NewsAudio.
`never_reason` and REFUSED_WORDS compare text. A DONE path like `C:\Users\lilli\Projects\NECKLA~2` (Joe's voice maker) or
`Projects\NECKLA~1\Saved\MovieRenders` matches no NEVER prefix and no word, and it is still inside the Projects build area, so
`refuse()` lets it through. (`creature-observatory` is saved by its `.git`; `creature-second-data` only by being written to
daily.)

**Exact fix:** at the top of `refuse()`:
```python
real = os.path.realpath(a)            # tested here: resolves ...\NECKLA~1\Saved -> ...\necklace-unreal\Saved
if norm(real) != norm(a):
    return 'the path is written differently from its real name (short name, link or trailing dot): never followed'
```
Then run every later check on `real`. In `resolve_rel()`, reject any token where a part matches `~\d`.

## M2. MEDIUM (confirmed): trailing dots and spaces point a candidate at a different file

**Evidence:** on this MSI, `os.path.abspath(r'...\Temp\claude.')` and `(r'...\Temp\claude ')` both return `...\Temp\claude`.
`Cand.__init__` (line 371) runs `abspath` on every path, including names read with `\\?\` by `scandir`. R14's `claude` skip
compares the raw name (`claude.` is not `claude`), so only the NEVER prefix saves the live Claude store. Any other live `X` with a
stray `X.` or `X ` next to it has no backstop. (WSL, Git Bash and some tools can create such names.)
**Exact fix:** the M1 check catches it, because `realpath` of the raw `\\?\` path differs. Also skip, in every finder, any
`listdir`/`scandir` name ending in `.` or ` ` (list it as "odd name: kept").

## M3. MEDIUM: one unexpected error stops the run (and the guard's buzz)

**Where:** `step()` 737-745 catches only `StepTimeout` around the finders. `self.delete(c)` (line 787) is not wrapped.
`delete()` re-runs the proof without a try (line 845). `save_notes` calls `os.makedirs` outside its try (line 1149).
**Ways it raises:** `sorted(..., key=os.path.getmtime)` in R15 (line 2505), R16 (2552) and R11 (2294-2295) when Google Drive
or Unreal rotates a log between `listdir` and `getmtime` (Drive is running all day). `dt.date(...)` on a folder named
`2026-11-31` (R1 line 1569, R2 1629). `file_hashes` in a delete-time proof on a twin that just vanished (R16, R3).
**Effect:** the rest of the run is skipped and no report is written. If it happens inside `_delete_paths` after the rename, the
folder stays as `<name>.hb-cleanup-HHMMSS` (half deleted or not at all), and every later run skips that name forever. In
`--news-guard`, `buzz_once` comes after the steps, so the one night it matters there is no buzz.
**Exact fix:** wrap the finder loop and the `self.delete(c)` call in `try/except Exception as e: c.set('keep', f'error:
{type(e).__name__}: {e}')`. In `_delete_paths`, put everything after the first rename inside `try/except` that renames every
`renamed` folder back before keeping. In `news_guard`, put the steps in `try/finally` so the free-space check, the log line and
`buzz_once` always run. Write one `log_line` for each error.

## M4. MEDIUM: freshness is not checked again at delete time; "quiet" uses modified time only

**Where:** `evaluate()` 817-820 (once per step); `delete()` 844-871 re-runs only the proof. R5's proof reuses the scan `s` from
find time (default argument, line 1909). `scan()` reads `st_mtime` only (311).
**What goes wrong:** between evaluate and delete there can be the whole "does any script use it" search (up to 5 min) plus other
deletions. A file written and closed in that window isn't seen (the rename test only catches files that are open). Files that
arrive by `shutil.copy2`, robocopy or unzip keep their old modified times and look weeks old the minute they land (Temp, frames
copied in, a scratch restored).
**Exact fix:** in `_delete_paths`, right after a folder is renamed (no one can reach it by name now), re-scan the renamed folder.
If its newest change is inside the rule's quiet time or the 24 hours, or its size grew by more than 1%, rename it back and keep it
("changed while being checked"). In `scan()`, use `max(s.st_mtime, getattr(s, 'st_birthtime', 0))` for "newest". On Windows the
birth time is when the file arrived in this place.

## M5. MEDIUM: the daily sweep doesn't check whether the news is done

**Facts:** the render retries until noon (`run_rendered_news.ps1` lines 143 and 179: `(Get-Date).Hour -lt 12`). The script
takes `-Date` and `-RenderOnly` (line 5), so an AI can re-render an old day using its existing `episode.wav` and walls, and nothing
changes their dates.
**What goes wrong at 11 AM on a bad day:** (a) on a Sunday R9 runs `npm cache clean --force` while publishing may be inside
`npx` (blockers look for `npm-cli.js`, not `npx-cli.js`; line 2130). (b) For a re-render of a day 15+ days old, R1 deletes that
day's `episode.wav`/walls in the middle of the render, because the old show still passes the proof and no program holds the wavs
open between steps. ffmpeg's `-i "$Out/episode.wav"` then fails. (c) Disk competition while the render races noon.
**Exact fix:** at the start of `daily()` with `--apply`: if `Saved\MovieRenders\Ep_<today>.mp4` is not over 10 MB yet, or any
process command line contains `run_rendered_news.ps1`, `episode_render.py`, `make_vertical.py`, `publish_video.py`,
`social_daily.py`, `run_news.ps1` or `unrealeditor`, check again every 5 minutes for up to 2 hours. Then, if still busy, run as
a dry run and write "news still running: nothing deleted today" in disk-plan.md. Add `'npx-cli.js'` and `'wrangler'` to R9's npm
blockers.

## M6. MEDIUM: R3 classifies the top level but deletes the whole tree

**Where:** `count_pics` 1798-1812 (top-level files only), the prove at 1770-1793, `scan`/`remove_tree` (recursive).
**What goes wrong:** (a) subfolders of a frame folder are never classified but are deleted (a `final\master.mov` under
`frames\` goes too); (b) up to 10% of the top files may be anything, for example the finished mp4 sitting next to its frames,
and the proof skips videos inside frame folders; (c) "any video of the same project is on the site byte for byte" proves all of
the project's frame folders, including takes that never became that video (today's single R3 item, `ep6-phobos\work\pil`, 888
pictures, is proven by the *vertical* cut); (d) a folder of 300+ phone photos (`IMG_0001.JPG`..., for example video-to-3D input)
looks the same as rendered frames.
**Exact fix:** R3 only for folders with no subfolders and no non-picture file over 1 MB. The picture count must be within 5% of
`seconds x 24` (or the plan's fps) of the video used as proof. Skip `.jpg/.jpeg` folders unless a DONE line names them (phone
photos are JPEGs; the renders here are PNG).

## M7. MEDIUM: R3's news-frames proof has no length check

**Where:** `find_r3` 1733 and 1736: `os.path.getsize(mp4) > cfg.show_min` only.
**What goes wrong:** the guard exists for nights when the disk runs low. A past day whose encode died part-way leaves a
multi-GB broken `Ep_<date>.mp4`, and R3 deletes its frames. The news script has the same weak check at
`run_rendered_news.ps1` line 81, but that file belongs to the news lane.
**Exact fix:** replace both size tests with `run.show_check(d)[0]` (ffprobe plus 90% of the planned length), plus H1's decode check.
Tell the news lane the same one-line fix for line 81.

## M8. MEDIUM: other DONE-line holes (R5 and R3)

**Where:** `parse_done` 1441-1468, `resolve_rel` 1471-1479, `done_check` 1482-1495, `product_check` 1238-1266, BuildWalk 1375.
1. `scratch: .` resolves to the DONE.md's own folder, which is the whole project (`refuse` allows depth 1 in Projects). A URL-only
   product passes, and DONE.md itself is not newer than the DONE day, so the whole project is deleted 3 days later.
2. A folder product passes `product_check` when it is merely not empty, even if the only thing in it is the scratch
   (`product: Renders\ep5 | scratch: Renders\ep5\frames`). `done_check` tests product-inside-scratch, not scratch-inside-product.
3. Every line that starts with `DONE <date> |` counts, including lines inside ``` code fences and examples. The RULES.md example
   line names a real live file, so a pasted template proves a product that has nothing to do with that scratch. DONE.md files of
   clones in `accumulation-sort` (depth 3) count too, so third-party text can steer deletions.
**Exact fix:** refuse when the scratch equals or contains the DONE.md's folder. For a folder product, measure its size without the
scratch and require one finished file (video, image, .glb, .html) outside the scratch. Skip lines inside code fences and lines
containing `<` or `>`. Skip DONE.md under `accumulation-sort`. Require a non-empty `by:`. (C1 layer 3 makes most of this moot.)

## M9. MEDIUM: rulebook conflict on the last 14 news days

RULES NEVER #3 says "today's NewsAudio folder and the last 14 days" are never touched, and "no rule ever deletes these, the news
guard included". The script's `never_reason` protects only today (line 1034), and `find_r1` uses 7 days in deep mode (line 1564),
which RULES R1 and the guard step 3.7 also say. **Exact fix:** pick one and make both match. Suggested: keep 14 (it matches the
site's 14 episodes). In `never_reason`, refuse any `newsaudio/<date>` within 14 days for every rule, and set R1's deep age to 14.
If 7 is wanted, change NEVER #3 to say 7.

## M10. MEDIUM-LOW: R4 proof matches by name, and it deletes the better masters

**Where:** `find_r4` prove 1856-1885.
(a) `si.tv_by_name` maps a bare file name to any path under `tv/`, so a different episode with the same name proves this one.
No duplicate names under `tv/` today. (b) The loop returns on the first mp4 that has a site name, so a live `-short.mp4` or
`-vertical.mp4` proves an episode whose main video is not up. (c) **Confirmed:** the targets hold masters at a higher quality than
the kept finals. ep4 `work\full.mp4` is 148 MB and `work\full_rt.mp4` 149 MB, against a 59 MB kept final. ep7 `work\full.mp4` is
96 MB against 44 MB. ep5 `work\full_rt.mp4` is 51 MB against 27 MB. These are the only copies at that quality. That fits "making-of"
by the rule, but it is the same kind of call the rulebook already parks for the TV lane (`audio\`, `voices\`).
**Exact fix:** (a) match by size and blob id (`si.files[rel] == (file_hashes(local)[1], size)`), as R3 does. (b) Require the largest
top-level/`out\` mp4 (the main episode) to be on the site and live. (c) Keep any video in a target that is bigger than the kept
final and at least 90% of its length, and list it under "Waiting: TV lane".

## M11. MEDIUM-LOW: R7 judges "pushed" from stale refs

**Where:** `find_r7` prove 2018-2039. No `git fetch`. `git log --branches --not --remotes` trusts the local copies of GitHub's
branches, so a branch deleted on GitHub (unmerged) still looks pushed. Commits on a detached HEAD and on tags are not counted.
Ignored files are skipped (see C2).
**Exact fix:** `git fetch --prune origin` first (keep if it fails), then
`git log --branches --tags HEAD --not --remotes --oneline` must be empty, plus C2's untracked-and-ignored check.

## M12. MEDIUM-LOW: a wrong system clock opens every gate

All ages compare against the MSI's clock (`now_ts()`, `dt.date.today()` at `Run.__init__`). If the clock jumps forward (a
time-sync or CMOS glitch, which is plausible on this MSI), every quiet and age gate passes. `run.today` then names the wrong day,
so the real today's NewsAudio folder and frames lose their "today" protection (lines 1034, 1570, 1725).
**Exact fix:** at start, compare `now` with the newest `t` in `state/disk-history.json` (it must not be earlier) and with the
`Date` header of one HTTPS answer from heartbeatobservatory.com (already fetched by `url_ok`). If they are more than 1 hour apart,
run dry only and say why. Also never treat a date folder as "old" when it is newer than the newest `Ep_*.mp4`.

## L1. LOW: guard edge cases

- If `integrity_test.py` still runs at 3:10, the guard measures free space while the test still holds about 34 GB, and it cleans to
  deep ages for space that would come back by itself (lines 2731-2736). Fix: add the size of `Temp\hb-integrity` to the free number.
- If the guard task starts late (a missed start, or the MSI was asleep) at or after 3:30, it skips every step but still buzzes
  "before tonight's news" while the render is simply using the disk (2746, 2756-2760). Fix: started at or after 3:30, write one log
  line and exit without a buzz.
- The 3:30 stop is checked per item (`clock_ok`). One deletion already running can finish a few minutes later. That's fine with
  the 3:50 start, but keep R2 to before 3:15 so Unreal never opens on a half-deleted `Content` folder.

## L2. LOW: R16 data hunt defaults to "closed"

Lines 2515-2520: an unreadable `state/msi-data-hunt.md` sets `hunt_open = False`. Any sentence matching `hunt (is )?closed` in the
first 4,000 characters (for example "once the hunt is closed ...") also closes it. Either way the 10/9+ Drive logs (evidence)
become deletable. Fix: default `True`, and only a line `^Status:\s*closed` closes it.

## L3. LOW: "can't tell" is treated as a link

`entry_is_link` (198-205) returns True on `OSError`. In `scan()` (293-295) that entry is skipped: no size, no date, not counted in
`errors`, and its name is not checked for secrets. `remove_tree` (1107-1114) then unlinks it. That breaks "unreadable = keep".
Fix: return a third value, and in `scan()` add it to `r.errors` so the candidate is kept.

## L4. LOW: links inside a worktree are left to git

`evaluate()` never refuses on `s.has_link`. R6 hands the folder to `git worktree remove --force` (Git 2.54 here), not to the
script's own link-safe `remove_tree`. No links exist in today's worktrees (checked to depth 4). Fix: for R6/R7 refuse when
`s.has_link`, or `os.rmdir` each link first.

## L5. LOW: saved notes overwrite each other

`save_notes`/`save_untracked` use `saved/<date>/<basename>`. Today's 60 R4 targets collapse into 17 names (`stills` x19, `work` x8,
`pre-driftfix` x5, ...), and `clones\heartbeat-observatory` + `clones-b\heartbeat-observatory` share one, so `copy2` overwrites
files with the same names. (No note files are in today's targets and the clones have no untracked files, so nothing would be lost
today.) Fix: `saved/<date>/<rule>-<sha1(full path)[:8]>-<basename>/`, and never overwrite.

## L6. LOW: no single-run lock

The scheduled task and an AI's manual `--apply` can run at the same time. Both work the same items and both write
`cleanup-r2-trial.json` and `cleanup-rules-seen.json`. Fix: at start, open `state/cleanup.lock` with no sharing (`file_in_use`
style). If it is taken, exit with "another cleanup is running".

## L7. LOW: R11 starts programs to "prove" them

Lines 2239-2245 run `cmd /c <shim> --version` for every scoop app with old versions. A GUI shim (for example `msys2.cmd`) opens a
window, and the 30-second timeout kills only `cmd.exe`, not the window. A GUI app returns 0 without proving anything. Today only
`codex` has old versions. Fix: run `--version` only for an allowlist (codex, python312, git, node, ...). Otherwise check that
`current` points at an existing folder that holds the app's main exe.

## Nits

- N1. Rules that can never fire: the word `desktop` blocks R10's `kimi-desktop-updater\installer.exe`, and `downloads` blocks
  R11's `.grok\downloads`. That is safe, but the guard has less to clear than RULES expects.
- N2. R6 runs `git stash list` and ignores the answer (line 1974). Harmless, because stashes live in the main repo, but it reads
  like a check. Delete it or use it.
- N3. RULES.md is stale: it says "rulebook only, program not built yet (`tools/msi_sweep.py`)", names logs
  `state/msi-sweep.log/.md` and tasks "MSI Daily Sweep"/"MSI News Guard". The script writes `state/cleanup-log.md` and
  `state/disk-plan.md`. The next AI will look in the wrong place.
- N4. The retired `tools/drive_backup.py` uses `robocopy /MIR`. If "AI-Shared Mirror" or "Necklace Unreal Backup" is ever
  turned back on, every cleanup deletion becomes a Google Drive deletion. Add a comment on both tasks.
- N5. `is_secret_name` matches test files inside `node_modules` (`.env.example`, `*key*.pem`), so most R8 node_modules
  candidates will be refused. That is safe, but R8 will free less than planned.

## One structural fix that closes many races at once

**Per-item list-only day.** Today "first run is a dry run" is per rule, and it is already used up for all 16. Instead, delete an
item only if an earlier run listed the same path as WOULD CLEAR at least 20 hours before, at a size within 10% of now. Keep this in
`state/cleanup-listed.json` (path -> first listed, size). Things that just appeared (today's frames, a folder copied in with old
dates, a scratch named by a DONE line written an hour ago) then always get one full day on the list before anything happens.

## Checked and found OK

- **The finished shows as files:** `Saved\MovieRenders\Ep_*.mp4` can never be a candidate (`fnmatch` NEVER rule, which also
  covers `Ep_20260927_test.mp4`). The render writes `.mp4` only.
- **Today's news:** R1, R3 and R2 skip today and future dates. Today's NewsAudio folder is on the NEVER list. Non-news frame folders
  need 7 quiet days. The guard window (2:45-3:30) ends before the 3:50 render, and `clock_ok` stops new deletions at 3:30.
- **Integrity Test:** its task runs `pythonw ...\integrity_test.py`, so the name check sees it. Its own code always clears its temp
  folder, and mismatch evidence goes to its results, not Temp. So clearing leftover `run-*` folders loses nothing.
- **OneDrive:** Desktop, Documents and Pictures are redirected into `C:\Users\lilli\OneDrive` (registry). The words `onedrive`,
  `desktop` and `documents`, plus the build-area root check, keep every rule out. No build area is inside OneDrive.
- **Missing URLs:** heartbeatobservatory.com answers 404 for a missing file or page (after one redirect to www), so `url_ok`
  can't be fooled by a catch-all page today.
- **Long paths:** `LongPathsEnabled = 1`, so long `saved\` copies won't fail.
- **Python venvs and scoop cleanup:** every venv found points at `python312\current`, so `scoop cleanup` can't break them.
- **Junctions:** the script's own `remove_tree` removes links as links. No links were found inside today's worktrees.
- **Time zones:** every date and age uses local time consistently. No UTC mixing found. The one real risk is a wrong clock (M12).
