# Why the first news render hangs on "Waiting for ZenServer" (diagnosis, Thursday 12/3/2026)

Read only. Nothing was launched, edited, killed or changed. This file is the only thing written.
Built from three investigator reports (timeline, logs, config). I re-checked the key facts myself on 12/3 at about 3:40 PM.

**Short version:** zen is not stuck. On the first launch it takes 22 to 30 seconds to start. Unreal has a built-in rule: if zen
takes more than 20 seconds, it opens a Yes/No box, "Wait for ZenServer? ... Keep waiting?", and freezes until someone clicks it. At
4 AM nobody clicks. The box is skipped only when Unreal is started with `-unattended`, and our launch line does not have it.

---

## 1. What happens

The sequence on 12/3. Unreal's log times are UTC, so `09.04` means 4:04 AM local.

1. **03:59:52** the voices are done. **04:03:22** Sapling is asked to stop for the news (it wrote a 0.1 MB stop report at 04:03:18
   and nothing else).
2. **About 04:03:41** the script starts Unreal (line 105 of `pipeline/run_rendered_news.ps1`). The command line has no `-unattended`.
   Unreal's log confirms it: `LogInit: Command Line: -ExecCmds="py C:/Users/lilli/Projects/necklace-unreal/episode_render.py"`.
3. **04:04:21.692** Unreal starts zen:
   `LogZenServiceInstance: No current process using the data dir found, launching a new instance`
4. **04:04:31.703**, 10 seconds later, Unreal logs `Waiting for ZenServer to be ready...`. **This is the last line it ever writes.**
   The hung logs from 11/30, 12/1, 12/2 and 12/3 are all 110,363 or 110,364 bytes, so they all stop at this same line.
5. **About 04:04:41.7**, at the 20-second mark, Unreal's code opens the box. The source is
   `C:\Program Files\Epic Games\UE_5.8\Engine\Source\Developer\Zen\Private\ZenServerInterface.cpp`, lines 2400-2408:
   ```
   else if (!(FApp::IsUnattended() || IsRunningCommandlet() || GIsRunningUnattendedScript) && ZenWaitDuration > 20.0 ...)
       "Wait for ZenServer?"
       "Unreal Zen Storage Server is taking a long time to launch. It may be performing maintenance. Keep waiting?"
       FPlatformMisc::MessageBoxExt(EAppMsgType::YesNo, ...)
   ```
   A Windows message box like this stops Unreal's main thread until someone answers it.
6. Meanwhile zen is fine, just slow. From zen's own log (`%LOCALAPPDATA%\UnrealEngine\Common\Zen\Data\logs\zenserver.1.log`):
   ```
   04:04:22.052  using lock file ...            (no lock clash)
   04:04:22.106  HTTP: Listening on port 8558   (port free)
   04:04:24.155  Server settings summary:       <- then 20.8 seconds with no log lines
   04:04:44.960  Sessions service loaded 462 persisted session(s)
   04:04:47.801  Unreal Zen Storage Server now running
   ```
   Zen was ready 26.1 seconds after launch, about 6 seconds after the box had already opened. It then sat ready and idle. Unreal
   never contacted it, because Unreal was frozen on the box.
7. **04:06:24** the script's early catch sees 0 frames and the zen wait, and ends it:
   `zen hang: Unreal still 'Waiting for ZenServer' with 0 frames 3 min after launch - ending it now for the fast retry (early catch)`
8. **04:06:59** the fast retry starts zen again. This time zen loads its sessions in 0.37 seconds and is ready in about 2.5 seconds:
   `Local ZenServer AutoLaunch initialization completed in 2.580 seconds`. That is far under 20 seconds, so there is no box.
   The render finished at 04:52:14 and the show was published at 05:03:32.

How long zen took to become ready on the first launch: **22.4 s (11/30), 29.4 s (12/1), 29.9 s (12/2), 26.1 s (12/3).** All four are
over 20. The retry was about 2.5 s every night.

**The only difference between the two launches is how "cold" the computer is.** The command line is word for word the same, and fast
mode is only two settings that the Python script reads much later. On the first launch everything is about 5 times slower, not just
zen:

| Step | First launch | Retry 3 min later |
|---|---|---|
| Unreal start to zen launch | 36-41 s | 7-8 s |
| Zen loading its old sessions | 16-27 s | 0.4 s |
| Zen ready after launch | 22-30 s | about 2.5 s |

## 2. When it started and what changed

**The first hang was 11/1, not 11/24.** Timeline line 1367 (11/1, 5:18 AM): "Unreal sat at 'Waiting for ZenServer to be ready'
(0 frames)". It sat like that for about 80 minutes. A frozen box waits forever; a merely slow zen would not take 80 minutes.

The log only names zen from 11/24 (the 05:16 line), and the "zen hang" early catch only exists since 11/28. Before that, the same
hang showed up as "stall: 0 frames after 15 min".

- **Before 11/1:** from 10/20 to 10/31 every first launch made 500 to 1,300 frames.
- **11/1 to 11/21, on and off:**
  - First launches with 0 frames: 11/1, 11/10, 11/11, 11/12, 11/15, 11/17. On 11/13 it was a different pop-up, "InternalPromptForCheckoutAndSave".
  - First launches that made frames: 11/14, 11/16, 11/18, 11/19, 11/20, 11/21.
- **Last good night: 11/21.** The first launch made 608 frames by 04:17:15.
- **Every night since 11/22.** The log line was "2026-11-22 04:17:09 ... stall: 0 frames after 15 min".

**What changed between the good night (11/21, about 4:07 AM) and the bad one (11/22, about 4:02 AM):**
- Nothing in the render script, Unreal, zen or the graphics driver. No script commit between 11/18 07:50 and 11/22 05:26. UE 5.8.3
  files are dated 9/27 and the zen install 6/18.
- 11/21 18:35: a Sapling tick speed fix. 11/21 19:35: Sapling crashed, so on 11/22 it was not running at news time.
- 11/21 22:05: the Creature Watch task was added (every 30 minutes).
- The zen sessions folder grew from about 341 sessions (11/21) to 343 (11/22). It only ever grows: about 273 on 11/1, 464 now.

**Things that changed after the hang was already every night** (these can make it worse but did not start it):
- 11/22 afternoon: a Windows update and restart (build 26200 to 26300).
- 11/23 on: Integrity Test Nightly at 1:15 AM writes and reads back 22.5 GB.
- 11/23 on: Offsite Backup from 9:30 PM to 2:45 AM. The first night it read 49 GB.
- 11/24: the script keeps itself off cores 10 and 11, and fast cores are capped at 4.6 GHz.

**One correction to the question:** the hang is not why every show is the fast version. Full quality has not finished a show since
10/18, before any zen hang. From 11/14 to 11/21 the pace check stopped full quality every night, projecting finishes between 11:27 AM
and 8:32 PM. On 11/24 and 11/25 the script skipped full quality from the start.

## 3. Ranked causes

**1. Unreal's 20-second "Wait for ZenServer?" box, shown because the launch has no `-unattended`. This is the freeze itself.
Confidence: high (about 85%).**
- For:
  - The engine source shows the box and the 20-second rule.
  - All four hung logs end on the same line, 10 seconds after zen was launched.
  - Zen was healthy and ready at 22-30 s every night, then sat idle while Unreal never contacted it. On the retry, Unreal said
    "status: OK" 0.05 s after zen was ready.
  - On 11/29 at 22:04 zen took 16.5 s, just under 20, and Unreal connected fine.
  - 11/1 hung for 80 minutes.
  - There is a precedent: a save pop-up stalled the 9/28 run, which is why `episode_render.py` line 18 now saves without asking.
- Against: nobody has seen the box on screen, and there is no screenshot. It is proven from the code and the timing, not by eye.

**2. Why zen is slow on the first start. This is the trigger, not the freeze. Confidence: medium.**
- The first launch reads its files cold from disk; the retry finds them still in memory. The slow step is zen's 20-second gap before
  "Sessions service loaded" (about 930 small files, 19 MB).
- Possible contributors, none proven:
  - The sessions folder grows by about 2 a night.
  - Big nightly disk jobs push zen's and Unreal's files out of memory before 4 AM (the integrity test and the offsite backup, since 11/23).
  - Windows Defender scans each file the first time it is opened. Real-time protection is on, and the signatures updated 12/3 at 6:10 AM.
- Against a purely "cold" story: on 11/29 at 22:04 zen took 16 s even though launches 1.5 minutes before and after took 2.5 s. So
  something else can slow it too.

**3. Sapling releasing the graphics card. Confidence that it is the cause: low.**
- The zen wait happens before any graphics work.
- It hung on 11/22 and 11/13 with Sapling not running.
- On 12/3 Sapling's stop wrote only a 0.1 MB report and no big file. At most it adds a little load.

**4. Full-quality settings. Ruled out.**
- Both launches use the same command line, and quality is read later by the Python script.
- The first launch was fast from the start on 11/24 and 11/25 and still hung.

**5. Disk cleanup (`tools/daily_cleanup.py`). Ruled out.**
- It started 11/30, after the hangs.
- It protects the zen folder (line 1497; `projects/msi-cleanup/RULES.md` line 291).
- `state/cleanup-log.md` shows no zen or cache deletions.

**6. A leftover zen server. Ruled out.**
- The 12/1 pre-kill found none.
- Zen's logs show the port free, its own lock file, matching versions (5.8.13) and no crash.

## 4. The fix I'd make (NOT applied)

**Add `-unattended` to the FIRST Unreal launch only (line 105).** The fast retry lines (153, 164, 171, 189) stay exactly as they are
today, so the retry that has worked every night stays the safety net.

Before editing, back up the script:
`run_rendered_news.ps1.bak-<date>-before-unattended` in the same folder.

```diff
--- projects/news-show/pipeline/run_rendered_news.ps1   (now)
+++ projects/news-show/pipeline/run_rendered_news.ps1   (proposed - NOT applied)
@@ -103,3 +103,6 @@
   $staleZen = @(Get-Process zenserver -ErrorAction SilentlyContinue)
   if ($staleZen.Count -gt 0) { $staleZen | Stop-Process -Force -ErrorAction SilentlyContinue; Start-Sleep -Seconds 5; Say "cleared a stale zen server before the first launch ($($staleZen.Count))" }
-  $p = Start-Process $UE -ArgumentList "`"C:\Users\lilli\Projects\necklace-unreal\NecklaceFilm.uproject`" -ExecCmds=`"py C:/Users/lilli/Projects/necklace-unreal/episode_render.py`"" -PassThru
+  # 12/3 zen-hang diagnosis (projects/news-show/ZEN-HANG-DIAGNOSIS-2026-12-03.md): when zen needs over 20 s to start, Unreal opens a
+  # "Wait for ZenServer? Keep waiting?" Yes/No box and freezes until someone clicks; at 4 AM nobody does. -unattended turns that box
+  # off (Unreal just keeps waiting for zen). FIRST launch only: the fast retry below is left exactly as it was, as the safety net.
+  $p = Start-Process $UE -ArgumentList "`"C:\Users\lilli\Projects\necklace-unreal\NecklaceFilm.uproject`" -unattended -ExecCmds=`"py C:/Users/lilli/Projects/necklace-unreal/episode_render.py`"" -PassThru
```

**Why this is safe for the news.** Every way the new first launch could fail ends in today's retry:
- If Unreal quits right away, the frames are short, so the fast retry runs.
- If it hangs with 0 frames, the 3-minute early catch or the 15-minute stall rule ends it, then the fast retry runs.
- If it renders but stops adding frames, the 10-minute no-new-frames rule ends it.

The early catch also still works with the flag. If zen is slow, Unreal now logs "status: OK" a few seconds later, so the catch
correctly leaves a healthy launch alone. If zen truly never answers, the catch still fires at 3 minutes.

**What `-unattended` also does** (read from the engine source, `Runtime/Core/Private/Misc/MessageDialog.cpp`):
- Any other Unreal pop-up is answered with its default (usually No or Cancel) and written to the log as "Message dialog closed, result: ...".
- The crash report window does not open.
- It skips the "plugins out of date, rebuild?" check.

That is what we want at 4 AM. It also means the 11/13 save pop-up would now be answered automatically instead of hanging. One small
risk: a pop-up whose default answer changes the scene. Its "Message dialog closed" line would show in the Unreal log.

**What this fix will NOT do: it will not bring back full-quality shows by itself.**
- Shows are now about 30,000 frames. Full quality needs about 3 hours from 4 AM, and the 7:15 pace check will still switch to fast on
  most nights.
- With the fix, the first launch will render full quality for 10-15 minutes, then hand over to fast. The show will be ready about
  10-15 minutes later than now: about 5:05-5:15 AM instead of 4:52-5:03 AM. That is still almost 3 hours before 8 AM.
- The gain:
  - A hidden freeze is gone. It cost 80 minutes on 11/1 and 55 minutes on the 11/24 retry.
  - The failure becomes readable in the log.
  - Shorter shows can finish at full quality.
- Making full quality fast enough for long shows is a separate question, not a zen one.

**How the next night proves it** (no new tools needed):
- `rendered-runs.log` has no "zen hang" or "stall: 0 frames" line for the first launch.
- In the first launch's Unreal log, the command line includes `-unattended`.
- If zen was slow again, the log shows `Waiting for ZenServer to be ready...` and then `status: OK!` with
  `AutoLaunch initialization completed in NN seconds`, where NN is over 20. That pair is direct proof of cause 1: zen was slow, and
  Unreal no longer froze.
- The first launch's log is renamed to `NecklaceFilm-backup-<UTC time>.log` when a later launch starts.

**Backup plan, in order:**
1. **Any trouble from the flag:** put line 105 back from the backup (or `git revert` the commit). The night is then exactly like
   today: hang, then the fast retry.
2. **Flag works, and after 3 good nights:** add `-unattended` to the retry lines too (153, 164, 171, 189). The 11/24 retry hung for 55
   minutes on this same wait. The early catch relaunches cover that today, so it is not urgent.
3. **If the first start still stalls** for some other reason: warm zen's files before the first launch. This only reads 19 MB and
   changes nothing. It is untested, and the 11/29 22:04 slow start shows warm files are not a guarantee. Put it just before line 105:
   ```powershell
   try { Get-ChildItem "$env:LOCALAPPDATA\UnrealEngine\Common\Zen\Data\sessions" -Recurse -File | ForEach-Object { [void][IO.File]::ReadAllBytes($_.FullName) } } catch {}
   ```
4. **Last:** thin out the 464 old zen sessions (going back to 6/18). Move them, do not delete them, and test in the daytime first.
   Epic does not document whether zen minds this.
5. **Not advised:** turning off zen's LimitProcessLifetime, or starting zen ourselves. The script's zen kills would fight it, and it
   adds moving parts.

## 5. A daytime test

**Rules for every test:**
- Start between 9:00 AM and 8:30 PM, so it is over by 9 PM.
- Never run Unreal after 9 PM, and never touch the 2:38-8:00 AM news window.
- Hard limit: 10 minutes per launch.

### Test A: is `-unattended` safe at startup? (can run today, 12/3)
This proves the flag does not stop Unreal from starting or running our Python. On a warm computer zen starts in about 2.5 s, so this
test **cannot** show the box. It proves the fix is safe, not the cause.

1. **Check first:**
   - The clock is between 9:00 AM and 8:30 PM.
   - `Get-Process UnrealEditor` shows nothing, and no other AI is building in Unreal (check the newest handoff and the end of `state/bot-chat.md`).
2. **Pause Sapling** the same way the news does:
   `C:\Users\lilli\scoop\apps\python312\current\python.exe C:\Users\lilli\Projects\sapling\tools\gpu_yield.py stop "zen daytime test"`
3. **Write a one-line test script** in the session scratch folder (not in the project), named `zen_test_quit.py`:
   `import unreal; unreal.log_warning("ZENTEST | python reached"); unreal.SystemLibrary.quit_editor()`
4. **Launch it** like line 105, with the flag and the test script, and keep the PID:
   `$p = Start-Process "C:\Program Files\Epic Games\UE_5.8\Engine\Binaries\Win64\UnrealEditor.exe" -ArgumentList '"C:\Users\lilli\Projects\necklace-unreal\NecklaceFilm.uproject" -unattended -ExecCmds="py <scratch>/zen_test_quit.py"' -PassThru`
5. **Watch for up to 10 minutes:**
   - Every 5 seconds, list the open window titles.
   - Read `C:\Users\lilli\Projects\necklace-unreal\Saved\Logs\NecklaceFilm.log`.
6. **Pass:** all of these within 10 minutes:
   - The log shows `-unattended` in "Command Line".
   - It shows "status: OK".
   - It shows "ZENTEST | python reached".
   - Unreal exits on its own, with no pop-up window.
7. **Fail:** a pop-up, an error, or no exit by 10 minutes. Then:
   - Stop only the Unreal PID from step 4, then any zenserver.
   - Do not apply the fix.
   - Write down what showed.
8. **Undo, always:**
   - Restart Sapling:
     `C:\Users\lilli\scoop\apps\python312\current\python.exe C:\Users\lilli\Projects\sapling\tools\gpu_yield.py start "zen daytime test done" --if-ours`
   - Delete the scratch script.
   - Nothing in the project changes. Unreal only writes its own log and config files, as on any launch.

### Test B: see the box with our own eyes (optional, not today)
This needs a truly cold start, and the only clean way is the first Unreal launch after a restart. A restart can leave the MSI at the
sign-in screen (RECONNECT.md section 12), and RAMMap, the other way to empty memory, is not installed. So do this only on a day when
Jaron or his partner is at the MSI.

1. Restart, sign in, and wait 5 minutes.
2. Do steps 1-3 of Test A.
3. Launch **without** `-unattended`, using the quit-only script.
4. Watch the screen.
5. **Proof:** a "Wait for ZenServer?" box about 20 seconds after zen launches, with Unreal frozen. Clicking **Yes** makes the log say
   "status: OK" right away, and Unreal goes on.
6. Undo as in Test A step 8.

Test B is a nice-to-have. The first night with the fix gives the same proof through the log lines listed in section 4.

## 6. What is still unknown

- **Nobody has seen the box on screen.** It is proven from Unreal's code and the timing, not by eye.
- **Exactly why the first zen start is slow.** It could be cold files, Defender scanning on first open, or other disk load around
  4 AM. The 11/29 22:04 slow start between two fast ones means it is not only cold files.
- **Whether the 20.8 s gap really is zen reading its session files.** Zen logs nothing between "Server settings summary" and
  "Sessions service loaded", so the time could be something else zen does first.
- **Why it began crossing 20 seconds on 11/1, and every night from 11/22.** The growing sessions folder is one guess. Nothing in the
  record changed between the 11/21 good night and the 11/22 bad one except Sapling not running and the new Creature Watch task.
- **Whether the 11/10-11/28 stalls were this same box.** Unreal and zen logs from before 11/29 have rotated away. They match the
  pattern, but that is an assumption.
- **Whether `-unattended` changes anything in a real render.** Test A covers startup only. The first real render with it will be the
  night itself, with the untouched fast retry behind it.
- **Whether Defender excludes the zen folder.** Reading the exclusions needs admin.

---

**Next thing:** run Test A today before 8:30 PM. First step: check that no Unreal is open (`Get-Process UnrealEditor`), then pause
Sapling with `gpu_yield.py stop`.
