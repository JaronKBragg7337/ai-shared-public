# MSI disk map: Temp and caches (Mon 11/30/2026, 9:20-9:33 AM)

Mapped read-only. Nothing was deleted, moved or changed. Sizes are what Windows Explorer shows (1 GB = 1024 MB).
C: had 111.3 GB free at 9:33 AM.

**Short answer: this area holds about 29 GB. About 23.5 GB is working stuff to keep (mostly what makes the news render
fast). About 3 GB is safe noise. About 2 GB is waiting on one question. Nothing here puts tonight's news at risk.**

| # | Path | Size | Last changed | What it is, in plain words | Category | Evidence |
|---|---|---|---|---|---|---|
| 1 | `C:\Users\lilli\AppData\Local\UnrealEngine\Common\Zen` | 8.38 GB | 11/30 4:38 AM | Unreal's saved shader work (the "Zen" cache). It is why the news renders fast. | KEEP | Written during this morning's news render (newest 4:38 AM). If it were deleted, the next render would have to rebuild it all, which is slower and puts the 8 AM deadline at risk. |
| 2 | `C:\Users\lilli\AppData\Local\UnrealEngine\Common\DerivedDataCache` | 7.50 GB | 11/30 4:06 AM | Unreal's second cache of finished work (textures, shaders). | KEEP | Windows reports all 47,683 of its files read in the last 7 days, and 6.5 GB of it was written in the last 7 days, the newest during the 4 AM render. Unreal trims old pieces itself. |
| 3 | `C:\Users\lilli\AppData\Local\Google\DriveFS\112638062265492893293\content_cache` | 3.69 GB | 11/29 9:02 PM | Google Drive's local copies of Drive files. | KEEP | Drive is running and G: is mounted. This cache can hold files that have not uploaded yet, so deleting it by hand can lose them. Drive sizes and trims it itself. |
| 4 | `C:\Users\lilli\AppData\Local\NVIDIA\DXCache` | 1.91 GB | 11/30 4:38 AM | The graphics card's saved shader work. Same job as #1, at the driver level. | KEEP | 1.53 GB of it was written in the last 7 days, the newest during the news render. It would rebuild if deleted, but the render would be slower while it does. The driver keeps it under its own size limit. |
| 5 | `C:\Users\lilli\AppData\Local\Ollama\updates_v2\ef4473fe...\OllamaSetup.exe` | 1.82 GB | 11/30 2:12 AM | An installer for the next version of Ollama (the program that runs the local Qwen model). It downloaded itself at 2:12 AM and is waiting to install. | CLEAN | Only a download. Ollama keeps running on its installed version (from 9/3, running since 11/22). WHEN-IT-BREAKS.md already lists it as safe. **Catch:** it downloads again the next time Ollama checks, so deleting it frees the space for a while, not for good. The lasting fix is to let the update install. |
| 6 | `C:\Users\lilli\AppData\Local\Google\DriveFS\112638062265492893293\` (32 files named `*.corrupt.*` and `*.bad-*`) | 1.75 GB | 10/9 to 11/23 | Broken copies of Google Drive's file list, set aside each time it broke. The biggest are `mirror_metadata_sqlite.db.corrupt.1791579435321` (670 MB, 10/9) and `metadata_sqlite_db.corrupt.1791579434224.bad-20261122-1332` (459 MB, 10/9). | NOT SURE | Drive no longer reads them: it rebuilt a fresh list from the cloud and runs on that. But `tools/all_systems_check.py` (line 595) keeps the `.bad-` ones on purpose as evidence for the MSI data-damage hunt (`state/msi-data-hunt.md`). **What would settle it:** the data-hunt owner (Fable wrote the hunt; the Claude main seat runs the fix) says the evidence is no longer needed. Then all 32 are CLEAN. |
| 7 | `C:\Users\lilli\AppData\Local\Temp\claude\bash-edit-diff\551947672521461603-14442914300100692124-cff33f0916dc2ee5` | 1.65 GB | 11/30 9:26 AM (live) | Claude Code's own record of file changes, so it can show what each command changed. | KEEP | Live: it was written at 9:26 AM while Claude sessions were open. Claude Code builds it itself and would build it again. **But it grows fast:** 1.59 GB of it was written on the evening of 11/29 (6-10 PM), in pieces of 12-14 MB. See note 2. |
| 8 | `C:\Users\lilli\scoop\cache` (2 files: `codex#0.169.0#4783399.gz`, `codex#0.172.0#6bf45b8.gz`) | 0.40 GB | 11/17 and 11/29 | Saved downloads of the Codex program, kept by the scoop installer. | CLEAN | Codex 0.172.0 is installed (`scoop\apps\codex\current` points to 0.172.0). The 0.169 file is an old version. The 0.172 file is only the download it was installed from. Scoop's own command clears them: `scoop cache rm codex`. |
| 9 | `C:\Users\lilli\AppData\Local\Google\DriveFS\lost_and_found\112638062265492893293` | 0.35 GB (131 files) | 11/13 | Files Google Drive could not sync, so it put them aside. The big four: `episode.wav` (164 MB), `youtube.mp4` (91 MB), `vertical.mp4` (64 MB), `model.tflite` (35 MB). | CLEAN (the big four only) | Checked byte for byte (same size and same MD5 fingerprint): `episode.wav` = `C:\Users\lilli\Projects\necklace-unreal\NewsAudio\2026-11-09\episode.wav`, and `youtube.mp4` and `vertical.mp4` = the same files in `NewsAudio\2026-11-08\vertical\`. They are extra copies of finished 11/8 and 11/9 news episodes. `model.tflite` is Chrome's built-in helper model, swept up from a Chrome profile in the old backup. **Leave the small rest** (a few KB): it includes `start_qwen_remote_bridge.ps1` and `start_mcp_service.ps1` from the Polymarket agent, which is kept, not deleted. |
| 10 | `C:\Users\lilli\AppData\Local\Temp\claude\80c4e6a25ace175e\6cacb0b9-dd02-46b4-88e9-fcea9022ace0` | 0.33 GB | 11/30 9:26 AM (live) | The scratch folder of the Claude session running right now (screenshots, working copies). | KEEP | This is the main seat's session today. Delete it only after that session ends. |
| 11a | `C:\Users\lilli\AppData\Local\Google\DriveFS\Logs` (115 log files from before 10/9) | 0.27 GB | 8/17 to 10/8 | Google Drive's old diary files. The biggest is `drive_fs_87.txt` (120 MB, 9/1). | CLEAN | Nothing reads old logs. Drive starts a new one each time it starts. These all date from before Drive's first breakdown (10/9), so they are not data-hunt evidence. |
| 11b | `C:\Users\lilli\AppData\Local\Google\DriveFS\Logs` (119 log files from 10/9 on) | 0.23 GB | 10/9 to 11/30 | Google Drive's diary from the weeks its file list kept breaking. | NOT SURE | The 11/23 finding ("SQLite error 11 in Drive's MergeTask") came from these logs. Same question as #6: CLEAN once the data hunt no longer needs them. Drive's current log stays either way. |
| 12 | `C:\Users\lilli\AppData\Local\pnpm-cache` | 0.21 GB | 7/13 | A saved-download cache for one JavaScript package tool. | CLEAN | Not used since July. pnpm downloads again anything it needs. Small. |

### Small items (under 300 MB, listed so nothing is hidden)
- Rest of `AppData\Local\Temp`: about 0.12 GB. Two Playwright browser profiles, the four daily `2026-11-2x-short.mp4` copies (about 10 MB each), `MSI-*.log` files and `.tmp` files. Only 8 files are older than 30 days.
- `AppData\Local\CrashDumps`: 0.07 GB (10 files). Four ffmpeg crash files are from the 11/24 data-hunt catch test (evidence, tiny). Three are git crashes (11/24, 11/28, 11/29). `ruximih.exe` is a Windows Update helper.
- `AppData\Local\NVIDIA\NvBackend` 0.29 GB, `GLCache` 0.08 GB, `OptixCache` 0.03 GB: the graphics driver's own files. Keep.
- `AppData\Local\UnrealEngine\5.8`, `5.6`, `Editor`: 0.22 GB together. Unreal settings and logs. Keep.
- `C:\Windows\SoftwareDistribution\Download`: about 1.4 MB. Windows Update has already cleared its downloads.
- Recycle Bin for this account (`C:\$Recycle.Bin\S-1-5-21-...-1001`): empty.

### Needs admin rights (this session has none, checked)
- `C:\Windows\Temp`: access denied, so its size is unknown. A person at the MSI clicking Yes on an admin prompt, or Windows' own Disk Cleanup, can measure and clear it.
- The other Recycle Bins (`S-1-5-18`, `...-1000`, `...-500`, which belong to other Windows accounts or the system): access denied.

## Notes

1. **The news is safe from this area.** The things here that matter to the news (#1, #2, #4) are what make the 3:50 AM
   render fast. They are KEEP. Deleting them would not break the news, but tonight's render would have to rebuild them, and it would run slower.
   Nothing in this area grows overnight except #7.

2. **Watch out for one rule in WHEN-IT-BREAKS.md.** It says "items in %LOCALAPPDATA%\Temp older than 2 days" are safe to clear.
   That is true for loose files, but **not inside `Temp\claude\bash-edit-diff`**. That folder is a live store, and 383 of its
   pieces are older than 3 days. Deleting old pieces from inside it would break it. A daily cleanup should skip `Temp\claude`
   completely, or clear it as a whole only when no Claude window is open. It is also the fastest grower in this
   area (about 1.6 GB in one evening), so it is the one to check every day.

3. **A data-hunt sign, for the hunt owner to log (not proof).** The last time Drive marked its file list broken was 11/23 at 9:00 PM.
   That was before the 11/24 4.6 GHz speed cap. The list set aside on 11/29 at 9 PM had been broken since then, and the fresh list
   built at 9 PM is still good at 9:28 AM today (no break marker). `state/msi-data-hunt.md` says a fresh list that holds would be "an independent sign the fix is real".

4. **Already gone:** the `.pch` build files that WHEN-IT-BREAKS.md lists in Drive's lost_and_found are no longer there.

5. **ASK-OWNER-SEAT: none.** Nothing in this area belongs to Sapling (Kimi) or the creatures (Fable).

### Same kind of thing, outside my list (first look only, not checked deeply)
| Path | Size | First look |
|---|---|---|
| `AppData\Local\Docker` | 7.33 GB | NOT SURE. Docker's disk image, which can hold containers and their data. Not opened. |
| `AppData\Local\npm-cache` (`_cacache` 5.71 GB, `_npx` 1.00 GB) | 6.71 GB | Likely CLEAN with npm's own command (`npm cache clean --force`), when no `npx` tool is running. Some connectors may run from `_npx`. Newest 11/29. |
| `AppData\Local\uv\cache` | 6.48 GB | Likely CLEAN with uv's own command (`uv cache prune`). Untouched since 10/21. **The space it frees may be smaller than 6.48 GB:** uv shares files with project environments, so some of the space is counted twice. Measure free space before and after. |
| `AppData\Local\ms-playwright` | 2.55 GB | NOT SURE. Three versions of the test browsers (Chromium 1228/1234/1248, WebKit 2336/2359/2370). The older ones are only needed if a project is pinned to an older Playwright. |
| `AppData\Local\kimi-desktop-updater` | 0.83 GB | Kimi app 3.2.27 is installed. `pending\Kimi-Setup-3.2.28.exe` (424 MB) installs when Kimi quits, so keep it. `installer.exe` (424 MB, 11/12) looks like the leftover from the 3.2.27 install, so likely CLEAN. |
| `AppData\Local\Claude-Data` 4.67 GB, `Codex` 1.46 GB, `Microsoft` 7.26 GB, `Programs` 6.12 GB, `Packages` 2.94 GB, `wsl` 2.92 GB, `Roblox` 1.80 GB | - | Apps' own data. Not checked. |

## Totals for this area
- KEEP: about 23.5 GB (#1, #2, #3, #4, #7, #10)
- CLEAN: about 3.05 GB (#5 Ollama installer 1.82, #8 scoop 0.40, #9 lost_and_found big four 0.35, #11a old Drive logs 0.27, #12 pnpm 0.21). #5 comes back by itself.
- NOT SURE: about 1.98 GB (#6 broken Drive lists 1.75, #11b recent Drive logs 0.23). One question settles both: does the data hunt still need them?
- ASK-OWNER-SEAT: 0
