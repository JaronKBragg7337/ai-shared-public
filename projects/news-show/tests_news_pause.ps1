# Tests the 11/28 clean pause in run_news.ps1 end to end, without touching the real site, the real show or runs.log.
# Builds a tiny fake site repo (with a local bare "GitHub" to push to), a fake watch folder, and fake `claude` / `codex`
# commands put first on PATH, then runs the REAL run_news.ps1 against them for the made-up day 2099-01-01.
# Run:  powershell -NoProfile -File tests_news_pause.ps1     (prints one PASS/FAIL line per case)
$ErrorActionPreference = "Stop"
$Script = "C:\Users\lilli\AI-Shared\projects\news-show\run_news.ps1"
$RealSite = "C:\Users\lilli\Projects\heartbeat-observatory"
$Day = "2099-01-01"
$T = Join-Path $env:TEMP "newspause_$PID"; New-Item -ItemType Directory -Force $T | Out-Null
$bin = "$T\bin"; New-Item -ItemType Directory -Force $bin | Out-Null
# fake claude: FAKE_CLAUDE_MODE = auth | limit | bug | write | halfwrite ; fake codex leaves a marker so we know it was asked
@'
import os, sys, json
mode = os.environ.get("FAKE_CLAUDE_MODE", "bug"); day = os.environ["FAKE_DAY"]
if mode == "auth": print('API Error: 401 {"type":"error","error":{"type":"authentication_error","message":"OAuth token has expired."}}'); sys.exit(1)
if mode == "limit": print("You've hit your usage limit - resets 11:59pm (America/Indiana/Indianapolis)"); sys.exit(1)
if mode == "bug": print("Error: something unrelated broke (not usage)"); sys.exit(1)
ep = json.load(open(os.environ["FAKE_EP"], encoding="utf-8")); ep["date"] = day
if mode == "halfwrite": ep = {"date": day}
json.dump(ep, open(f"news/episodes/{day}.json", "w", encoding="utf-8"))
idx = json.load(open("news/episodes/index.json", encoding="utf-8")); idx["latest"] = day; idx["episodes"].insert(0, day)
json.dump(idx, open("news/episodes/index.json", "w", encoding="utf-8"))
if mode == "halfwrite": print("Claude AI usage limit reached|4070908800"); sys.exit(1)
print("wrote it")
'@ | Set-Content "$bin\fake_claude.py"
"@python `"%~dp0fake_claude.py`" %*" | Set-Content "$bin\claude.cmd" -Encoding ASCII
"@echo codex was asked> `"%FAKE_MARK%`"`r`n@echo fake codex wrote nothing`r`n@exit /b 1" | Set-Content "$bin\codex.cmd" -Encoding ASCII

function New-FakeWorld {
  Remove-Item -Recurse -Force "$T\remote.git", "$T\site", "$T\watch", "$T\codex.mark" -ErrorAction SilentlyContinue
  git init -q --bare -b main "$T\remote.git"
  git init -q -b main "$T\site"; Push-Location "$T\site"
  New-Item -ItemType Directory -Force news\episodes, news\tools | Out-Null
  Copy-Item "$RealSite\news\tools\check-episode.mjs" news\tools\
  '{"latest":"2026-11-28","episodes":["2026-11-28"]}' | Set-Content news\episodes\index.json -Encoding ASCII
  git add -A; git -c user.name=test -c user.email=<email> commit -q -m init; git remote add origin "$T\remote.git"; git push -q origin main 2>&1 | Out-Null
  Pop-Location
  New-Item -ItemType Directory -Force "$T\watch\codex" | Out-Null; "fake capture" | Set-Content "$T\watch\codex\$Day.md"
  Remove-Item "$T\runs.log" -ErrorAction SilentlyContinue
}
function Run-Case($name, $mode, [switch]$Force, $want) {
  New-FakeWorld
  $env:FAKE_CLAUDE_MODE = $mode; $env:FAKE_DAY = $Day; $env:FAKE_EP = "$RealSite\news\episodes\2026-11-28.json"; $env:FAKE_MARK = "$T\codex.mark"
  $env:PATH = "$bin;" + $script:oldPath
  $env:GIT_AUTHOR_NAME = "test"; $env:GIT_AUTHOR_EMAIL = "<email>"; $env:GIT_COMMITTER_NAME = "test"; $env:GIT_COMMITTER_EMAIL = "<email>"
  $a = @("-NoProfile", "-File", $Script, "-Day", $Day, "-Repo", "$T\site", "-Watch", "$T\watch", "-Log", "$T\runs.log"); if ($Force) { $a += "-ForcePause" }
  & powershell @a | Out-Null; $code = $LASTEXITCODE
  $env:PATH = $script:oldPath
  $remoteFiles = (git -C "$T\remote.git" ls-tree -r --name-only main) -join ","
  $brk = (cmd /c "git -C `"$T\remote.git`" show main:news/break.json 2>nul") | Out-String
  $got = [ordered]@{
    exit = $code
    breakPushed = [bool]($brk -match "`"date`":\s*`"$Day`"" -and $brk -match "short break - back soon")
    episodePushed = $remoteFiles -match "news/episodes/$Day.json"
    codexAsked = Test-Path "$T\codex.mark"
  }
  $ok = $true; foreach ($k in $want.Keys) { if ("$($got[$k])" -ne "$($want[$k])") { $ok = $false } }
  $logLine = ((Get-Content "$T\runs.log" -ErrorAction SilentlyContinue) | Select-Object -Last 1)
  "{0} {1,-46} {2} | log: {3}" -f $(if ($ok) { "PASS" } else { "FAIL" }), $name, (($got.Keys | ForEach-Object { "$_=$($got[$_])" }) -join " "), $logLine
}
$script:oldPath = $env:PATH
Run-Case "P1 forced pause (-ForcePause)"            "write"     -Force @{ exit = 0; breakPushed = $true;  episodePushed = $false; codexAsked = $false }
Run-Case "P2 Claude login/auth error"               "auth"             @{ exit = 0; breakPushed = $true;  episodePushed = $false; codexAsked = $false }
Run-Case "P3 Claude usage limit (resets too late)"  "limit"            @{ exit = 0; breakPushed = $true;  episodePushed = $false; codexAsked = $false }
Run-Case "P4 Claude half-wrote, then hit the limit" "halfwrite"        @{ exit = 0; breakPushed = $true;  episodePushed = $false; codexAsked = $false }
Run-Case "N1 other bug = as before (Codex asked)"   "bug"              @{ exit = 1; breakPushed = $false; episodePushed = $false; codexAsked = $true }
Run-Case "N2 normal day: Claude writes the show"    "write"            @{ exit = 0; breakPushed = $false; episodePushed = $true;  codexAsked = $false }
$env:NEWS_FORCE_PAUSE = "1"
Run-Case "P5 forced pause (NEWS_FORCE_PAUSE=1)"     "write"            @{ exit = 0; breakPushed = $true;  episodePushed = $false; codexAsked = $false }
Remove-Item Env:NEWS_FORCE_PAUSE
Remove-Item -Recurse -Force $T -ErrorAction SilentlyContinue
