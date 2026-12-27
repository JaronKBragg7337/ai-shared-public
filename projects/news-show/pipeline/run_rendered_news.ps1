# Heartbeat News - the rendered (Unreal) show, every morning, start to finish on the MSI. No human steps.
# Waits for today's episode JSON (the writer publishes ~3:45 AM; task starts 3:50 AM), then: voices (Vex eSpeak chain, Joe Kokoro Onyx + Studio knobs)
# -> plan (timing, cameras, wall graphics, soundtrack) -> Unreal render (lip-sync, cuts, Vex mouth, walls) -> mp4 -> Supabase Storage.
# Log: projects/news-show/rendered-runs.log. Run by hand:  powershell -File run_rendered_news.ps1 [-Date 2026-09-27]
param([string]$Date = (Get-Date -Format "yyyy-MM-dd"), [switch]$RenderOnly, [switch]$Fast, [switch]$DrawnOnly)   # -DrawnOnly: voices + plan already made, just the drawn show
# 11/24 (Fable's hunt, state/msi-data-hunt.md): one fast core (logical 10+11 of the i9-14900HX) gives wrong answers at top speed -
# bad PNG reads, silent video damage. Keep this script and everything it starts (Unreal, ffmpeg, Python) off those two.
try { (Get-Process -Id $PID).ProcessorAffinity = [IntPtr]4294964223 } catch {}   # FFFFF3FF = all 32 except 10 and 11
# NEWS DEADLINE RULE (Jaron 10/18): the day's show must be live by 8 AM, never after noon. Running late = use the FASTEST way
# we have (-Fast = fewer render samples, ~several x quicker), never the slow full-quality path. Fast is automatic after 5:15 AM.   # -RenderOnly: voices + plan already made, just render + publish
$ErrorActionPreference = "Stop"
$Log = if ($env:NEWS_RENDER_LOG) { $env:NEWS_RENDER_LOG } else { "C:\Users\lilli\AI-Shared\projects\news-show\rendered-runs.log" }   # override = tests only
$SiteUrl = if ($env:NEWS_SITE_URL) { $env:NEWS_SITE_URL } else { "https://www.heartbeatobservatory.com" }   # override = tests only
# 11/25: the 3:50 AM run died silently at 3:52: a log line failed to write (file briefly held by a reader), the error handler's
# own log line failed too, and the show never rendered. Logging can never stop the show now: retry, then give up quietly.
function Say($m) {
  $line = "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') $Date $m"
  for ($i = 0; $i -lt 10; $i++) {
    try { $fs = [System.IO.File]::Open($Log, 'Append', 'Write', 'ReadWrite'); $b = [System.Text.Encoding]::UTF8.GetBytes($line + "`r`n"); $fs.Write($b, 0, $b.Length); $fs.Close(); break }
    catch { Start-Sleep -Milliseconds 300 }
  }
  try { Write-Host $line } catch {}
}
$Out = "C:/Users/lilli/Projects/necklace-unreal/NewsAudio/$Date"
$Site = "C:\Users\lilli\Projects\heartbeat-observatory"
$Pipe = "C:\Users\lilli\AI-Shared\projects\news-show\pipeline"
# 12/23 THE DRAWN SHOW (Jaron 12/23: the news is drawn in the browser from Thu Dec 24; Dello built it; pipeline\drawn\README.md).
# After the plan is made: the day folder (~1 min) -> its film (~4 min) -> published, so the show is up about 10 minutes after the voices.
# THEN Unreal renders exactly as before, as the backup, and only publishes its video if the drawn show did not make it.
# Nothing in here can stop the Unreal show: every step has a time limit and a failure is only logged.
# Turn it off: create the file projects\news-show\DRAWN-OFF (the night is then the old one, word for word).
$DrawnOff = "C:\Users\lilli\AI-Shared\projects\news-show\DRAWN-OFF"
$DrawnDir = "$Out/drawn"; $DrawnFilm = "$DrawnDir/show.mp4"; $DrawnLive = $false; $DrawnArgs = @()
$VoicePy = "C:\Users\lilli\Projects\necklace-voices\.venv\Scripts\python.exe"
# Runs one program with a time limit; its words go to a log file. Gives back its exit code, or 999 if it ran out of time (then it
# and what it started are ended, by its own process number only).
function Invoke-Limited($exe, [string[]]$with, $logFile, [double]$minutes) {
  $line = ($with | ForEach-Object { if ($_ -match '[\s"]') { '"' + ($_ -replace '"', '\"') + '"' } else { $_ } }) -join " "
  $p = Start-Process $exe -ArgumentList $line -PassThru -WindowStyle Hidden -RedirectStandardOutput $logFile -RedirectStandardError "$logFile.err"
  $null = $p.Handle   # without this Windows PowerShell forgets the exit code
  if (-not $p.WaitForExit([int]($minutes * 60000))) { cmd /c "taskkill /PID $($p.Id) /T /F >nul 2>&1"; return 999 }
  $p.WaitForExit(); return $p.ExitCode
}
# 12/21 4:48 AM and 12/23 11:41 AM the MSI lost power with no error code, both times while the NVIDIA card was working hard.
# So the heavy steps never touch each other: a short rest lets the card and the processor cool down in between.
function Rest([int]$seconds) { Start-Sleep -Seconds $seconds }
function Get-LastWords($logFile) { try { $w = @(Get-Content $logFile, "$logFile.err" -ErrorAction SilentlyContinue | Where-Object { "$_".Trim() -and "$_" -notmatch "^Node\.js v" }); if ($w.Count) { "$($w[-1])".Trim() } else { "no words" } } catch { "no words" } }
function Publish-Drawn {
  if (Test-Path $DrawnOff) { Say "drawn show: turned off (DRAWN-OFF file)"; return }
  $t = Get-Date
  try {
    New-Item -ItemType Directory -Force $DrawnDir | Out-Null
    $c = Invoke-Limited $VoicePy @("-B", "$Pipe\drawn\day.py", $Out, "$DrawnDir/day") "$DrawnDir/day.log" 10
    if ($c) { Say "drawn show: day folder attempt ended with $c ($(Get-LastWords "$DrawnDir/day.log")) - once more without the graphics card"
      $c = Invoke-Limited $VoicePy @("-B", "$Pipe\drawn\day.py", $Out, "$DrawnDir/day", "--cpu") "$DrawnDir/day.log" 12 }
    if ($c) { throw "day folder: $c, $(Get-LastWords "$DrawnDir/day.log")" }
    $script:DrawnArgs = @("--drawn", "$DrawnDir/day")   # from here on the page can draw the day, whichever video ends up beside it
    Say "drawn show: day folder ready"; Rest 20
    $c = Invoke-Limited "node" @("$Pipe\drawn\film.mjs", "$DrawnDir/day", "$Out/episode.wav", $DrawnFilm) "$DrawnDir/film.log" 25
    if ($c -and $c -ne 999) { Say "drawn show: film attempt ended with $c ($(Get-LastWords "$DrawnDir/film.log")) - once more"; $c = Invoke-Limited "node" @("$Pipe\drawn\film.mjs", "$DrawnDir/day", "$Out/episode.wav", $DrawnFilm) "$DrawnDir/film.log" 15 }
    if ($c) { throw "film: $c, $(Get-LastWords "$DrawnDir/film.log")" }
    Say "drawn show: film ready ($([math]::Round((Get-Item $DrawnFilm).Length / 1MB, 1)) MB; $((Select-String -Path "$DrawnDir/film.log" -Pattern "hottest.*" | Select-Object -Last 1).Matches.Value))"; Rest 45
    $c = Invoke-Limited "ffmpeg" @("-y", "-loglevel", "error", "-ss", "0.5", "-i", $DrawnFilm, "-frames:v", "1", "-vf", "scale=1280:-1", "-q:v", "3", "$DrawnDir/poster.jpg") "$DrawnDir/poster.log" 2
    if ($c -or -not (Test-Path "$DrawnDir/poster.jpg")) { throw "poster: $c, $(Get-LastWords "$DrawnDir/poster.log")" }
    $v = "$Out/vertical"; $c = Invoke-Limited "python" @("$Pipe\make_vertical.py", $DrawnFilm, $Out, $v, "--short-only") "$DrawnDir/short.log" 10
    if ($c) { Say "drawn show: short cut failed ($(Get-LastWords "$DrawnDir/short.log")) - the show still goes up"; $v = $null }
    $with = @("$Pipe\publish_video.py", $Date, $DrawnFilm, "$DrawnDir/poster.jpg", "$Out/plan.json"); if ($v) { $with += $v }
    $c = Invoke-Limited "python" ($with + $DrawnArgs) "$DrawnDir/publish.log" 25
    Get-Content "$DrawnDir/publish.log" -ErrorAction SilentlyContinue | Where-Object { $_ -match "retry|NOT UP|site copy|latest" } | Select-Object -Last 6 | ForEach-Object { Say "drawn show: $_" }
    if ($c) { throw "publish: $c, $(Get-LastWords "$DrawnDir/publish.log")" }
    $script:DrawnLive = $true
    # NOT the word PUBLISHED here: tools/prep_watch.py waits for that word before it uses the graphics card, and Unreal needs it next.
    Say "drawn show is LIVE, $([math]::Round(((Get-Date) - $t).TotalMinutes, 1)) min after the plan"; Rest 60   # then Unreal
  } catch { Say "drawn show FAILED: $_ - Unreal makes today's video as before" }
}
# The long phone cut and the YouTube file from the drawn film. After Unreal, because it keeps every core busy for ~18 minutes.
function Publish-DrawnExtras {
  try {
    Rest 60
    $c = Invoke-Limited "python" @("-u", "$Pipe\make_vertical.py", $DrawnFilm, $Out, "$Out/vertical") "$Out/vertical-long.log" 75
    if ($c) { Say "drawn show: long vertical/youtube cuts FAILED: $c (show already live) - see $Out/vertical-long.log"; return }
    $c = Invoke-Limited "python" (@("$Pipe\publish_video.py", $Date, $DrawnFilm, "$DrawnDir/poster.jpg", "$Out/plan.json", "$Out/vertical") + $DrawnArgs) "$DrawnDir/publish-extras.log" 25
    Say "drawn show extras: $c, $(Get-LastWords "$DrawnDir/publish-extras.log")"
  } catch { Say "drawn show extras FAILED (show already live): $_" }
}
$UE = "C:\Program Files\Epic Games\UE_5.8\Engine\Binaries\Win64\UnrealEditor.exe"
# 11/28 EARLY ZEN CATCH: 11/24-11/28 (5 nights) the FIRST Unreal launch sat at 'Waiting for ZenServer to be ready...' with 0 frames
# until the 15-min stall rule ended it; the fast retry then got 'status: OK' in ~3 s. A healthy start logs that OK ~1 min in.
# Test-ZenWait is true ONLY on a positive stuck sign: THIS launch's Unreal log (its 'Log file open' time is after the launch)
# says it is waiting for ZenServer and has never said 'status: OK'. Missing/old/unreadable log = false (the 15-min rule stays).
$UELog = "C:\Users\lilli\Projects\necklace-unreal\Saved\Logs\NecklaceFilm.log"
function Test-ZenWait($since) {
  try {
    $fs = [System.IO.File]::Open($UELog, 'Open', 'Read', 'ReadWrite, Delete'); $sr = New-Object System.IO.StreamReader($fs); $txt = $sr.ReadToEnd(); $sr.Close()
    $m = [regex]::Match($txt, 'Log file open, (\d\d/\d\d/\d\d \d\d:\d\d:\d\d)')
    if (-not $m.Success) { return $false }
    $opened = [datetime]::ParseExact($m.Groups[1].Value, 'MM/dd/yy HH:mm:ss', [Globalization.CultureInfo]::InvariantCulture)
    if ($opened -lt $since.AddSeconds(-30)) { return $false }   # an earlier launch's log (the new Unreal hasn't opened its own yet)
    return [bool](($txt -match 'Waiting for ZenServer to be ready') -and ($txt -notmatch 'ZenServer[^\r\n]*status: OK|Zen Storage Server[^\r\n]*status: OK'))
  } catch { return $false }
}
try {
  if (-not $RenderOnly -and -not $DrawnOnly) {
  # 1. wait for the day's episode (up to 3 h)
  $deadline = (Get-Date).AddHours(3)
  while ($true) {
    try { $r = Invoke-WebRequest "$SiteUrl/news/episodes/$Date.json" -UseBasicParsing -TimeoutSec 20; if ($r.StatusCode -eq 200) { break } } catch {}
    # 11/28 clean pause: Claude's writer couldn't run (run_news.ps1 published news/break.json for today) = nothing to film today
    try { $br = Invoke-WebRequest "$SiteUrl/news/break.json" -UseBasicParsing -TimeoutSec 20; if ("$((($br.Content | ConvertFrom-Json)).date)" -eq $Date) { Say "news is on a short break today (Claude's writer could not run) - nothing to render"; exit 0 } } catch {}
    if ((Get-Date) -gt $deadline) { Say "no episode published - stopping"; exit 1 }
    Start-Sleep -Seconds 120
  }
  Say "episode found"
  if (Get-Process UnrealEditor -ErrorAction SilentlyContinue) { Say "Unreal already open - waiting up to 1 h"; $w = (Get-Date).AddHours(1); while ((Get-Process UnrealEditor -ErrorAction SilentlyContinue) -and (Get-Date) -lt $w) { Start-Sleep 60 } }
  New-Item -ItemType Directory -Force $Out | Out-Null
  # 2. the full running order: stories + the house commercials + the wires, laid out the way the page does it
  python "$Pipe\episode_script.py" $Date $Out; if ($LASTEXITCODE) { throw "script failed" }
  # 3. voices
  Push-Location $Site
  node news/tools/render-voices.mjs --episode $Date --who vex --out $Out
  # 11/13: the voice page dies at a random line; a fresh Chrome resumes from the lines already made. Up to 4 fresh restarts.
  for ($vr = 1; $LASTEXITCODE -and $vr -le 4; $vr++) { Say "vex voices stopped - fresh restart $vr (resume)"; Start-Sleep 5; node news/tools/render-voices.mjs --episode $Date --who vex --out $Out }
  if ($LASTEXITCODE) { throw "vex voices failed" }
  & "C:\Users\lilli\Projects\necklace-voices\.venv\Scripts\python.exe" "C:\Users\lilli\Projects\necklace-voices\joe_voice.py" $Date $Out; if ($LASTEXITCODE) { throw "joe voices failed" }
  node news/tools/render-voices.mjs --episode $Date --who joe --input "$Out/dry" --out $Out; if ($LASTEXITCODE) { throw "joe chain failed" }
  Pop-Location
  Say "voices done"
  # 4. plan (timing, cameras, wall graphics, soundtrack)
  python "$Pipe\episode_plan.py" $Date $Out; if ($LASTEXITCODE) { throw "plan failed" }
  }
  # 4b. Sapling gives the GPU to the render (Jaron 10/15: heartbeat + Unreal on one 8 GB card froze both); restarted after
  $Sap = "C:\Users\lilli\Projects\sapling"; $Py = "C:\Users\lilli\scoop\apps\python312\current\python.exe"
  $sapOut = & $Py "$Sap\tools\gpu_yield.py" stop "news render (run_rendered_news.ps1)" 2>&1; Say "sapling: $sapOut"
  # 4c. the drawn show first: it is quick, and it is the day's show. Unreal waits for it, so the two never share the card.
  Publish-Drawn
  # UNREAL OFF from Sunday Dec 27, 2026 (Jaron 12/23). The drawn show is the whole night: a second try if the first one fails, and Unreal
  # only if both did. Every night with Unreal again: make an empty file projects\news-show\UNREAL-ON.
  $UnrealOff = ($Date -ge "2026-12-27") -and -not $RenderOnly -and -not (Test-Path $DrawnOff) -and -not (Test-Path "C:\Users\lilli\AI-Shared\projects\news-show\UNREAL-ON")
  if ($UnrealOff -and -not $DrawnLive) { Say "drawn show did not make it - one more try before Unreal"; Rest 60; Publish-Drawn }
  # the off-PC backup and the daily clean-up know a finished show by this name, so the drawn film stands there too
  if ($UnrealOff -and $DrawnLive) { try { Copy-Item $DrawnFilm ("C:\Users\lilli\Projects\necklace-unreal\Saved\MovieRenders\Ep_" + ($Date -replace "-", "") + ".mp4") -Force } catch { Say "backup copy of the film failed (show is live): $_" } }
  if ($DrawnOnly -or ($UnrealOff -and $DrawnLive)) { & $Py "$Sap\tools\gpu_yield.py" start "drawn news finished (run_rendered_news.ps1)" --if-ours | Out-Null; if ($DrawnLive) { Publish-DrawnExtras; Say "PUBLISHED the drawn show (no Unreal this time)"; exit 0 }; exit 1 }
  # 5. render in Unreal (the editor quits itself when Movie Render Queue finishes)
  $tag = $Date -replace "-", ""; $Frames = "C:\Users\lilli\Projects\necklace-unreal\Saved\MovieRenders\Ep_$tag"
  # 11/4: a crashed or failed run leaves its 50-60 GB of frames behind (10/31's sat there for 4 days and filled the disk,
  # so the health alert kept repeating). Before rendering, clear any OLD Ep_* frame folder whose finished mp4 exists.
  Get-ChildItem "C:\Users\lilli\Projects\necklace-unreal\Saved\MovieRenders" -Directory -Filter "Ep_2*" | Where-Object { $_.Name -ne "Ep_$tag" } | ForEach-Object {
    $done = "$($_.FullName).mp4"
    if ((Test-Path $done) -and (Get-Item $done).Length -gt 10MB) { Remove-Item -Recurse -Force $_.FullName; Say "cleared leftover frames $($_.Name) (its mp4 exists)" }
  }
  if (Test-Path $Frames) { Remove-Item -Recurse -Force $Frames }
  # 11/23 (Claude, reviewed by two agents): full quality has not finished a show since 10/18 - 37 nights it stalled (Unreal hung,
  # 0 frames after 15 min) or the pace check stopped it, and the fast retry made the show. Full quality's best measured speed is
  # ~2.8 frames/s (10/16-10/19 full runs, 165-174 frames/min incl. startup; fast is ~11/s). If the plan can't finish by 7:15 even at
  # that speed (+10 min startup), the full attempt is certain to be stopped, so start FAST right away and treat the run exactly
  # like -Fast. Shorter shows still try full quality as before. $env:NEWS_FULL_FPS overrides 2.8.
  if (-not $Fast) {
    try {
      $pf = [double](Get-Content "$Out/plan.json" -Raw | ConvertFrom-Json).frames
      $fps = if ($env:NEWS_FULL_FPS) { [double]$env:NEWS_FULL_FPS } else { 2.8 }
      $fullEnd = (Get-Date).AddMinutes(10 + $pf / $fps / 60)   # ~10 min for Unreal to load and start writing frames
      if ($pf -gt 0 -and $fullEnd -gt (Get-Date -Hour 7 -Minute 15 -Second 0)) {
        Say "full quality would need ~$([math]::Round($pf / $fps / 3600, 1)) h for $([int]$pf) frames (ends ~$($fullEnd.ToString('ddd HH:mm'))) - FAST from the start (deadline rule)"
        $Fast = $true
      }
    } catch { Say "full-quality time check skipped: $($_.Exception.Message)" }
  }
  $env:EP_DIR = $Out; if ($Fast -or (Get-Date).Hour -ge 6 -or ((Get-Date).Hour -eq 5 -and (Get-Date).Minute -ge 15)) { $env:EP_SPATIAL = "1"; $env:EP_TEMPORAL = "1"; Say "FAST render (deadline rule)" } else { $env:EP_SPATIAL = "2"; $env:EP_TEMPORAL = "4" }; $env:NEWS_REIMPORT = "0"; $env:NEWS_VEX_LEVELS = ""
  # 12/1: clear a stale zen server before the FIRST launch too. The retry always did this (line ~148) and always worked, while
  # the first launch hung on 'Waiting for ZenServer' every night 11/24-12/1, so every show was the fast re-render.
  $staleZen = @(Get-Process zenserver -ErrorAction SilentlyContinue)
  if ($staleZen.Count -gt 0) { $staleZen | Stop-Process -Force -ErrorAction SilentlyContinue; Start-Sleep -Seconds 5; Say "cleared a stale zen server before the first launch ($($staleZen.Count))" }
  # 12/3 zen-hang cause (projects/news-show/ZEN-HANG-DIAGNOSIS-2026-12-03.md): on a cold start zen needs 22-30 s, and past 20 s Unreal
  # opens a "Keep waiting?" Yes/No box and freezes until someone clicks; at 4 AM nobody does. -unattended turns that box off (Unreal
  # just keeps waiting). FIRST launch only: the fast retry below is unchanged, as the safety net. Daytime test 12/3 3:43 PM: passed.
  $p = Start-Process $UE -ArgumentList "`"C:\Users\lilli\Projects\necklace-unreal\NecklaceFilm.uproject`" -unattended -ExecCmds=`"py C:/Users/lilli/Projects/necklace-unreal/episode_render.py`"" -PassThru
  # deadline rule by PACE (10/19: a 29-min show at full quality from 4:03 was heading for ~8:15). Every 5 min project the finish;
  # if the full-quality render would end after 7:15 AM, stop it - the fast retry below re-films it (~5x quicker).
  $planFrames = (Get-Content "$Out/plan.json" | ConvertFrom-Json).frames; $t0 = Get-Date; $lastDone = -1; $stuck = 0
  # 11/28 early zen catch (see Test-ZenWait): for the first 5 min look every 30 s; from 3 min on, 0 frames + the log stuck on the
  # ZenServer wait = end this launch now (Unreal + zen) so the fast retry below starts ~12 min sooner. After 5 min the loop below
  # runs exactly as before (its 5-min checks stay at 10, 15, 20 min), so the 15-min 0-frame rule is still the backstop.
  while (((Get-Date) - $t0).TotalMinutes -lt 5 -and -not $p.WaitForExit(30000)) {
    $zm = ((Get-Date) - $t0).TotalMinutes
    if ($zm -ge 3 -and (Get-ChildItem $Frames -Filter "f_*.png" -ErrorAction SilentlyContinue).Count -eq 0 -and (Test-ZenWait $t0)) {
      Say "zen hang: Unreal still 'Waiting for ZenServer' with 0 frames $([math]::Round($zm, 1)) min after launch - ending it now for the fast retry (early catch)"
      Stop-Process -Id $p.Id -Force -ErrorAction SilentlyContinue; Get-Process zenserver -ErrorAction SilentlyContinue | Stop-Process -Force -ErrorAction SilentlyContinue; Start-Sleep -Seconds 10; break
    }
  }
  $lastDone = (Get-ChildItem $Frames -Filter "f_*.png" -ErrorAction SilentlyContinue).Count   # = what the loop's old 5-min check did
  while (-not $p.WaitForExit(300000)) {
    $done = (Get-ChildItem $Frames -Filter "f_*.png" -ErrorAction SilentlyContinue).Count
    $mins = ((Get-Date) - $t0).TotalMinutes
    # 11/1 stall rule: Unreal hung 80 min on 'Waiting for ZenServer to be ready' with 0 frames. No frames after 15 min = stuck:
    # kill it and the zen cache server so the fast retry below starts fresh.
    if ($done -eq 0 -and $mins -gt 15) { Say "stall: 0 frames after $([int]$mins) min - restarting Unreal (deadline rule)"; Stop-Process -Id $p.Id -Force; Get-Process zenserver -ErrorAction SilentlyContinue | Stop-Process -Force; break }
    # 11/23 review: in FAST mode this loop had no way out except Unreal quitting or the 0-frame stall above, so a mid-render hang
    # (or Unreal never quitting after the last frame) would wait forever: no show, and IgnoreNew skips the next nights. Full quality
    # only got out at 7:15 via the pace check. A healthy render adds ~840 (full) to ~3,300 (fast) frames per 5-min check, so no new
    # frames for two checks (10 min) = stuck: end it; the retry / tail render / encode below take over from the frames on disk.
    if ($done -gt 0 -and $done -eq $lastDone) { $stuck++ } else { $stuck = 0 }
    $lastDone = $done
    if ($stuck -ge 2) { Say "render made no new frames for 10 min (at $done of $planFrames) - ending it (deadline rule)"; Stop-Process -Id $p.Id -Force; Get-Process zenserver -ErrorAction SilentlyContinue | Stop-Process -Force; Start-Sleep -Seconds 10; break }
    if ($env:EP_SPATIAL -eq "1") { continue }
    if ($done -gt 500 -and $mins -gt 10) {
      $eta = (Get-Date).AddMinutes(($planFrames - $done) / ($done / $mins))
      if ($eta -gt (Get-Date -Hour 7 -Minute 15 -Second 0)) { Say "pace check: full quality would finish $($eta.ToString('HH:mm')) - switching to FAST (deadline rule)"; Stop-Process -Id $p.Id -Force; break }
    }
    if ($mins -gt 240) { Say "full-quality render still running after 4 h - ending it (deadline rule)"; Stop-Process -Id $p.Id -Force; Start-Sleep -Seconds 10; break }   # 11/23 review: end it first, or the retry starts a 2nd Unreal beside it
  }
  # 10/15 (Grok Build review): always ask for the restart; --if-ours arms the parole only if the heartbeat is down because a
  # GPU job stopped it (this render, or a training run that had it stopped) - a self-stop stays the owner's parole (D6).
  # 11/18: Sapling is restarted ONCE, after the last render attempt (below), not between attempts. On 11/18 the parole
  # restarted it at 5:25:43, 4 s before the fast retry asked it to stop (a race), and it shared the GPU with the fast render.
  $plan = Get-Content "$Out/plan.json" | ConvertFrom-Json
  $n = (Get-ChildItem $Frames -Filter "f_*.png" -ErrorAction SilentlyContinue).Count
  # deadline rule (Jaron 10/18): an incomplete render is retried ONCE right away in fast mode, Sapling kept paused for it
  if ($n -lt $plan.frames -and ((-not $Fast) -or $n -lt 500) -and (Get-Date).Hour -lt 12) {   # 11/13: a 0-frame stall retries once even in -Fast; 11/23: so does any run under 500 frames (too few for the tail render below)
    Say "render incomplete ($n of $($plan.frames)) - retrying in FAST mode (deadline rule)"
    & $Py "$Sap\tools\gpu_yield.py" stop "news fast retry (run_rendered_news.ps1)" | Out-Null
    if (Test-Path $Frames) { Remove-Item -Recurse -Force $Frames }
    $env:EP_SPATIAL = "1"; $env:EP_TEMPORAL = "1"
    Get-Process zenserver -ErrorAction SilentlyContinue | Stop-Process -Force   # 11/1: a stale zen server can hang Unreal at startup
    $p = Start-Process $UE -ArgumentList "`"C:\Users\lilli\Projects\necklace-unreal\NecklaceFilm.uproject`" -ExecCmds=`"py C:/Users/lilli/Projects/necklace-unreal/episode_render.py`"" -PassThru
    # 11/24: the retry itself hung 55 min at 'Waiting for ZenServer' with 0 frames (it only had the 2 h cap). Same stall rule
    # as the first attempt: 0 frames after 15 min = restart Unreal + zen ONCE; 0 again = give up so the failure is reported early.
    $t1 = Get-Date; $relaunched = $false; $zenRelaunch = 0
    while (-not $p.WaitForExit(60000)) {
      $rm = ((Get-Date) - $t1).TotalMinutes; $rc = (Get-ChildItem $Frames -Filter "f_*.png" -ErrorAction SilentlyContinue).Count
      # 11/28 early zen catch here too: stuck on the ZenServer wait 3+ min after launch = relaunch now (up to 2 times; own count,
      # so the 15-min rule below still gets its one restart as the backstop)
      if ($rc -eq 0 -and $rm -ge 3 -and $zenRelaunch -lt 2 -and (Test-ZenWait $t1)) {
        Stop-Process -Id $p.Id -Force -ErrorAction SilentlyContinue; Get-Process zenserver -ErrorAction SilentlyContinue | Stop-Process -Force -ErrorAction SilentlyContinue; Start-Sleep -Seconds 10
        $zenRelaunch++; Say "fast retry: zen hang ($([math]::Round($rm, 1)) min, 0 frames) - relaunching Unreal (early catch $zenRelaunch of 2)"
        $p = Start-Process $UE -ArgumentList "`"C:\Users\lilli\Projects\necklace-unreal\NecklaceFilm.uproject`" -ExecCmds=`"py C:/Users/lilli/Projects/necklace-unreal/episode_render.py`"" -PassThru
        $t1 = Get-Date; continue
      }
      if ($rc -eq 0 -and $rm -gt 15) {
        Stop-Process -Id $p.Id -Force; Get-Process zenserver -ErrorAction SilentlyContinue | Stop-Process -Force; Start-Sleep -Seconds 10
        if ($relaunched) { Say "fast retry: 0 frames again after 15 min - giving up"; break }
        Say "fast retry: 0 frames after 15 min (stall) - restarting Unreal once"
        $p = Start-Process $UE -ArgumentList "`"C:\Users\lilli\Projects\necklace-unreal\NecklaceFilm.uproject`" -ExecCmds=`"py C:/Users/lilli/Projects/necklace-unreal/episode_render.py`"" -PassThru
        $t1 = Get-Date; $relaunched = $true; continue
      }
      if ($rm -gt 120) { break }
    }
    # 11/18: if the fast retry is still running after 2 h, end it (by PID) so the auto-resume below never starts a SECOND
    # Unreal next to it on the 8 GB card (it also kills zenserver). The frames on disk are kept; the tail render resumes from them.
    if (-not $p.HasExited) { Say "fast retry still running after 2 h - ending it so the tail render can resume"; Stop-Process -Id $p.Id -Force; Start-Sleep -Seconds 10 }
    $n = (Get-ChildItem $Frames -Filter "f_*.png" -ErrorAction SilentlyContinue).Count
  }
  # 11/14 auto-resume: on 11/13 and 11/14 Unreal quit partway (63,453/69,320 and 56,759/64,534) and Claude rendered the
  # tail by hand with EP_START. Now the pipeline does it: render only the missing frames, up to 3 tries, stop if no progress.
  for ($tr = 1; $n -lt $plan.frames -and $n -ge 500 -and $tr -le 3 -and (Get-Date).Hour -lt 12; $tr++) {
    $before = $n
    Say "render stopped at $n of $($plan.frames) - rendering the tail from frame $n (auto-resume $tr)"
    & $Py "$Sap\tools\gpu_yield.py" stop "news tail render (run_rendered_news.ps1)" | Out-Null
    $env:EP_SPATIAL = "1"; $env:EP_TEMPORAL = "1"; $env:EP_START = "$n"
    Get-Process zenserver -ErrorAction SilentlyContinue | Stop-Process -Force
    $p = Start-Process $UE -ArgumentList "`"C:\Users\lilli\Projects\necklace-unreal\NecklaceFilm.uproject`" -ExecCmds=`"py C:/Users/lilli/Projects/necklace-unreal/episode_render.py`"" -PassThru
    # 11/24: a tail render that adds no frames in 15 min is stuck (zen hang) - end it instead of waiting the full 90 min
    $t1 = Get-Date
    while (-not $p.WaitForExit(60000)) {
      $tm = ((Get-Date) - $t1).TotalMinutes
      if ($tm -gt 90 -or ($tm -gt 15 -and (Get-ChildItem $Frames -Filter "f_*.png" -ErrorAction SilentlyContinue).Count -le $before)) { break }
    }
    if (-not $p.HasExited) { Stop-Process -Id $p.Id -Force }
    Remove-Item Env:EP_START -ErrorAction SilentlyContinue
    $n = (Get-ChildItem $Frames -Filter "f_*.png" -ErrorAction SilentlyContinue).Count
    if ($n -le $before) { Say "tail render made no progress ($n) - stopping auto-resume"; break }
  }
  # all render attempts are over: now Sapling may have the GPU back (the parole waits for Unreal to exit first)
  & $Py "$Sap\tools\gpu_yield.py" start "news render finished (run_rendered_news.ps1)" --if-ours | Out-Null
  # 11/4: the fast retry ended 433 frames (18 s) short and the whole show failed. If under 2% is missing at the END,
  # hold the last good frame for the rest instead of failing (the audio still plays to the end).
  $hold = 0
  if ($n -lt $plan.frames -and $n -ge [math]::Floor($plan.frames * 0.98)) { $hold = $plan.frames - $n; Say "render $n of $($plan.frames): holding the last frame for $hold frames" }
  elseif ($n -lt $plan.frames) { throw "render incomplete: $n of $($plan.frames) frames" }
  Say "render done ($n frames)"
  # 6. encode + poster + publish
  $mp4 = "C:\Users\lilli\Projects\necklace-unreal\Saved\MovieRenders\Ep_$tag.mp4"
  $vf = @(); if ($hold -gt 0) { $vf = @("-vf", "tpad=stop_mode=clone:stop=$hold") }
  ffmpeg -y -loglevel error -framerate 24 -start_number 0 -i "$Frames\f_%04d.png" -i "$Out/episode.wav" @vf -c:v libx264 -preset veryfast -crf 21 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart $mp4  # 10/31: was -preset slow; the long all-core encode right after the Unreal render froze the MSI (CLOCK_WATCHDOG_TIMEOUT 5:14 AM). veryfast = ~3.5 min
  # 11/22: ffmpeg's PNG reader failed on the frames (inflate error -3, then a crash) though every frame decoded in PIL.
  # Fall back to reading them with PIL and piping raw frames into the same x264 settings (pipe_encode.py) so the show publishes.
  if ($LASTEXITCODE) { Say "encode failed - retrying through the PIL pipe (pipe_encode.py)"; & $Py "$Pipe\pipe_encode.py" $Frames "$Out/episode.wav" $mp4 $hold; if ($LASTEXITCODE) { throw "encode failed" } }
  if ($DrawnLive) {   # 12/23: today's show is already up, drawn. Unreal's video stays here as the backup; the frames go as always.
    if ((Test-Path $mp4) -and (Get-Item $mp4).Length -gt 10MB) { Remove-Item -Recurse -Force $Frames; Say "frames removed" }
    Say "PUBLISHED the drawn show; Unreal's video is ready as the backup ($([math]::Round((Get-Item $mp4).Length / 1MB, 1)) MB, not sent)"
    Publish-DrawnExtras; exit 0
  }
  ffmpeg -y -loglevel error -i "$Frames\f_0012.png" -vf scale=1280:-1 -q:v 3 "$Out/poster.jpg"
  if ($LASTEXITCODE -or -not (Test-Path "$Out/poster.jpg")) { & $Py -c "from PIL import Image; im=Image.open(r'$Frames\f_0012.png').convert('RGB'); w,h=im.size; im.resize((1280,round(h*1280/w))).save(r'$Out/poster.jpg',quality=88)" }
  # 6b. the 9:16 cuts for phones + social (Jaron 10/17); a failure here never stops the main show from publishing
  # 10/19: the full 9:16 + YouTube cuts of a 29-min show took 40+ min and held the publish past 7:10. Now: short only (~1 min),
  # publish, THEN the long cuts, then publish again to add them (deadline rule: the show never waits on extras).
  $Vert = "$Out/vertical"; python "$Pipe\make_vertical.py" $mp4 $Out $Vert --short-only; if ($LASTEXITCODE) { Say "short cut FAILED (main show still publishes)"; $Vert = "" }
  # 10/18: the frames (50-60 GB a day) go as soon as the mp4 is encoded - a later failure must not leave them behind (the
  # disk filled on 10/18 from 5 days of leftovers). The mp4 + plan + voices can always rebuild anything.
  if ((Test-Path $mp4) -and (Get-Item $mp4).Length -gt 10MB) { Remove-Item -Recurse -Force $Frames; Say "frames removed" }
  $pub = python "$Pipe\publish_video.py" $Date $mp4 "$Out/poster.jpg" "$Out/plan.json" $Vert @DrawnArgs 2>&1; $pubExit = $LASTEXITCODE
  $pub | Select-Object -Last 4 | ForEach-Object { Say "publish: $_" }
  if ($pubExit) { throw "publish failed" }
  Say "PUBLISHED $([math]::Round((Get-Item $mp4).Length / 1MB, 1)) MB"
  # 6c. the long extras after the show is live: full 9:16 cut + YouTube version, then re-publish to add the vertical
  $env:PYTHONUNBUFFERED = "1"; cmd /c "python `"$Pipe\make_vertical.py`" `"$mp4`" `"$Out`" `"$Out/vertical`" > `"$Out/vertical-long.log`" 2>&1"   # 11/17: via cmd so stderr can never trip ErrorActionPreference=Stop (the 11/17 *> version did); the log keeps the real error
  if ($LASTEXITCODE) { Say "long vertical/youtube cuts FAILED (show already live) - see $Out/vertical-long.log" } else {
    python "$Pipe\publish_video.py" $Date $mp4 "$Out/poster.jpg" "$Out/plan.json" "$Out/vertical" @DrawnArgs 2>&1 | Select-Object -Last 1 | ForEach-Object { Say "publish extras: $_" } }
} catch {
  if ($DrawnLive) { Say "PUBLISHED the drawn show; the Unreal backup FAILED: $_"; Publish-DrawnExtras; exit 0 }
  Say "FAILED: $_"
  exit 1
}
