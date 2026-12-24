# Heartbeat News - backup daily writer on the MSI. Registered as Windows task "Heartbeat News Writer", daily 4:20 AM local (moved from 10:20 on 2026-10-15).
# The main writer is a Claude cloud routine at 3:45 AM (trig_01EnWaDLFxBZjQVYZmCNKjCT). This script costs nothing when that one
# already shipped today's episode: it checks origin/main first and only calls Claude Code if the file is missing.
# Written 2026-09-24 by Claude (cloud session) through the Heartbeat MAI connector.
# 11/28 CLEAN PAUSE (Jaron 11/26: the news is Claude's show, NO substitute writer). If Claude can't write because of usage, login,
# plan or limit (e.g. Claude Max lapses), no episode is made and Codex is NOT asked: this script publishes news/break.json for the
# day ("The news is taking a short break - back soon"); the news page shows it and run_rendered_news.ps1 sees it and stops quietly.
# The overnight collectors are separate tasks and keep running. The next morning this script simply tries Claude again (auto-resume).
# A limit that resets before 6:15 AM (the 5-hour window) is waited out and Claude is tried once more first. Any OTHER failure = as before.
# Test without touching the real show:  -Day 2099-01-01 -Repo <a clone> -Watch <fake dir> -Log <file> -ForcePause
# (-ForcePause or $env:NEWS_FORCE_PAUSE=1 skips the Claude call and acts as if Claude answered with a usage-limit error).
param([string]$Day = (Get-Date).ToString("yyyy-MM-dd"), [string]$Repo = "C:\Users\lilli\Projects\heartbeat-observatory",
      [string]$Watch = "C:\Users\lilli\Projects\watch", [string]$Log = "C:\Users\lilli\AI-Shared\projects\news-show\runs.log", [switch]$ForcePause)
$ErrorActionPreference = "Continue"
if ($env:NEWS_FORCE_PAUSE -eq "1") { $ForcePause = $true }
function Note($t) { Add-Content -Path $log -Value ("{0} | {1}" -f (Get-Date -Format "yyyy-MM-dd HH:mm"), $t) }
# Claude's own "can't run" answers (usage / limit / login / plan), not ordinary bugs. Only checked when no good episode came out.
function Test-ClaudeUnavailable($text) {
  return [bool]("$text" -match '(?i)hit your [^\r\n]{0,40}limit|usage limit|limit reached|out of (extra )?usage|credit balance|rate_limit_error|billing_error|authentication_error|permission_error|invalid api key|please run /login|not logged in|oauth token (has )?(expired|revoked|is invalid)|API Error: 40[123]\b|subscription (has )?(expired|ended|lapsed|is inactive|required)|no active subscription|(account|organization) [^\r\n]{0,30}(disabled|suspended)|does not have access to claude')
}
# "You've hit your 5-hour limit - resets 5:10am" -> that time today, or $null
function Get-ClaudeReset($text) {
  $m = [regex]::Match("$text", '(?i)resets\s+(\d{1,2})(?::(\d\d))?\s*(am|pm)')
  if (-not $m.Success) { return $null }
  $h = [int]$m.Groups[1].Value % 12; if ($m.Groups[3].Value -ieq "pm") { $h += 12 }
  $mi = if ($m.Groups[2].Success) { [int]$m.Groups[2].Value } else { 0 }
  return (Get-Date).Date.AddHours($h).AddMinutes($mi)
}
function Publish-Break($why) {
  Set-Location $repo
  git checkout -- news/episodes/index.json 2>&1 | Out-Null   # anything Claude half-changed goes back
  if (Test-Path "news\episodes\$day.json") { Remove-Item -Force "news\episodes\$day.json" }   # never ship a half-written show
  $b = [ordered]@{ date = $day; note = "The news is taking a short break - back soon."; why = "Claude's news writer could not run today (usage, login or plan). The show comes back by itself when Claude can write again."; written = (Get-Date -Format "yyyy-MM-ddTHH:mm:sszzz") }
  [System.IO.File]::WriteAllText((Join-Path $repo "news\break.json"), (($b | ConvertTo-Json) + "`n"), (New-Object System.Text.UTF8Encoding($false)))
  git add news/break.json
  git commit -m "news: short break $day (Claude's writer could not run)" -m "Written by AI-Shared/projects/news-show/run_news.ps1 (clean pause, no substitute writer)." 2>&1 | Out-Null
  $pushed = $false
  foreach ($wait in 2, 4, 8, 16, 0) { git push origin HEAD:main 2>&1 | Out-Null; if ($LASTEXITCODE -eq 0) { $pushed = $true; break }; if ($wait) { Start-Sleep -Seconds $wait; git pull --rebase --autostash origin main 2>&1 | Out-Null } }
  Note ("NEWS PAUSED $day - Claude's writer could not run (" + $why + "); no episode, no substitute writer; break note " + $(if ($pushed) { "pushed to main" } else { "PUSH FAILED" }) + ". Claude is tried again tomorrow.")
  exit 0
}

Set-Location $repo
git checkout main 2>&1 | Out-Null
git pull --rebase --autostash origin main 2>&1 | Out-Null
# 11/6: the pull above used to fail silently when other builders had uncommitted files (no --autostash), so the cloud
# writer's episode never arrived, this script wrote a second one, and its push failed (11/1, 11/2, 11/3, 11/5, 11/6).
# Belt and braces: also ask GitHub directly whether today's episode is already on main.
git fetch origin main 2>&1 | Out-Null
git cat-file -e "origin/main:news/episodes/$day.json" 2>$null
if ($LASTEXITCODE -eq 0) { git checkout origin/main -- "news/episodes/$day.json" "news/episodes/index.json" 2>&1 | Out-Null; Note "episode $day already on origin/main (cloud routine wrote it); copied it locally for the render"; exit 0 }
if (Test-Path "news\episodes\$day.json") { Note "episode $day already on main (cloud routine wrote it); nothing to do"; exit 0 }

Set-Location $watch
git pull --rebase --autostash 2>&1 | Out-Null
$caps = @("codex", "deepseek", "claude", "msi", "perplexity", "kimi", "grok", "wire") | Where-Object { Test-Path "$watch\$_\$day.md" }
if (-not $caps) { Note "no watch captures for $day yet; the page keeps looping the last show"; exit 0 }

Set-Location $repo
$prompt = @"
Write today's Heartbeat News episode. Today is $day (America/Indiana/Indianapolis).
Read news/WRITER.md in this repository and follow it. The watch repo is already on this machine at $watch, so read the captures
there instead of cloning: $(($caps | ForEach-Object { "$watch\$_\$day.md" }) -join ", ").
Also read watch/msi/$day.md (headlines fetched from the MSI) as an extra source; cite its links.
FIRST read $watch\wire\$day-top.md if it exists: it is the MUST-COVER list (stories carried by 3+ outlets or matching a safety word). Every MUST AIR story in it must be covered in the show, briefly if it is small; a bigger news day means a longer show. Keep the honesty rules in WRITER.md: label claims, invent nothing.
Also read $watch\grok\$day-gaps.md if it exists, and the rolling wire: wire\$day.md plus yesterday's wire\ file (only items first seen after 06:00 yesterday). The wire is hourly and deduplicated, so it covers a night when desks failed to write.
Write news/episodes/$day.json and update news/episodes/index.json, then run: node news/tools/check-episode.mjs news/episodes/$day.json
and fix every ERROR. Do not commit or push; the script that called you does that. Set writer to "Claude, daily news job (MSI backup)".
"@
$out = Join-Path $env:TEMP "heartbeat-news-run.log"
# Use the saved 1-year Claude token (keys.env) so an expired desktop login never stops the news (10/28).
$tokLine = Get-Content "$HOME\.secrets\keys.env" | Where-Object { $_ -match "^CLAUDE_CODE_OAUTH_TOKEN=" } | Select-Object -First 1
if ($tokLine) { $env:CLAUDE_CODE_OAUTH_TOKEN = ($tokLine -split "=",2)[1].Trim().Trim([char]34) }
function Invoke-ClaudeWriter {
  if ($ForcePause) { "FORCED PAUSE TEST (-ForcePause / NEWS_FORCE_PAUSE=1): Claude AI usage limit reached" | Set-Content $out; return }
  # 12/23 (Jaron): Sonnet 5.6 writes the show; if the CLI refuses that model name, the same run falls back to Sonnet 5.5.
  & claude -p $prompt --model claude-sonnet-5-6 --permission-mode acceptEdits --add-dir $watch --allowedTools "Read,Write,Edit,Glob,Grep,Bash(node news/tools/check-episode.mjs:*)" > $out 2>&1
  if (-not (Test-Path "news\episodes\$day.json") -and ((Get-Content $out -Raw) -match '(?i)model.{0,80}(not.found|not.available|invalid|unknown|does not exist|not supported)')) {
    Note "Sonnet 5.6 refused by the CLI; writing with Sonnet 5.5 instead"
    & claude -p $prompt --model claude-sonnet-5-5 --permission-mode acceptEdits --add-dir $watch --allowedTools "Read,Write,Edit,Glob,Grep,Bash(node news/tools/check-episode.mjs:*)" > $out 2>&1
  }
}
Invoke-ClaudeWriter
# Claude hit a limit that resets soon (e.g. the 5-hour window): wait it out once if the show can still make 8 AM, then try again
if (-not (Test-Path "news\episodes\$day.json") -and -not $ForcePause -and (Test-ClaudeUnavailable (Get-Content $out -Raw))) {
  $reset = Get-ClaudeReset (Get-Content $out -Raw)
  if ($reset -and $reset -gt (Get-Date) -and $reset -le (Get-Date).Date.AddHours(6).AddMinutes(15)) {
    Note ("claude CLI can't run now (" + ((Get-Content $out -Tail 1) -join " ") + "); waiting for the reset at " + $reset.ToString("h:mm tt") + ", then trying Claude once more")
    Start-Sleep -Seconds ([int]($reset - (Get-Date)).TotalSeconds + 180)
    Invoke-ClaudeWriter
  }
}
# 11/28 clean pause: Claude can't run (usage / login / plan) = the news takes a short break today; no Codex stand-in
if (-not (Test-Path "news\episodes\$day.json") -and (Test-ClaudeUnavailable (Get-Content $out -Raw))) { Publish-Break ((Get-Content $out -Tail 1) -join " ") }

# Second writer (added 2026-09-25 after the claude CLI login expired and nothing ran): Codex on Jaron's ChatGPT plan, no login
# to keep alive. Only runs if Claude did not write the file. 11/28: never for a usage/login/plan failure (that is the pause above).
if (-not (Test-Path "news\episodes\$day.json")) {
  Note ("claude CLI wrote nothing (" + ((Get-Content $out -Tail 1) -join " ") + "); trying Codex")
  $cprompt = $prompt -replace 'Set writer to "Claude, daily news job \(MSI backup\)"', 'Set writer to "Codex (GPT-6 Luna), daily news job (MSI backup)"'
  $cprompt | & codex exec -m gpt-6-luna -c model_reasoning_effort=high -s workspace-write --skip-git-repo-check -C $repo --add-dir $watch - > "$out.codex" 2>&1
}

if (-not (Test-Path "news\episodes\$day.json")) { Note ("NO EPISODE written by Claude or Codex; last line: " + ((Get-Content "$out.codex" -Tail 1) -join " ")); exit 1 }
# 12/23 (Dello's script): put back source links that were cut short while copying. Lists the rest. Never holds up the show.
try { & node "C:\Users\lilli\AI-Shared\projects\news-show\pipeline\fix-sources.mjs" "news/episodes/$day.json" $watch --write > "$out.sources" 2>&1; Note ("sources: " + ((Get-Content "$out.sources" -Tail 1) -join " ")) } catch { Note "source check skipped: $_" }
node news/tools/check-episode.mjs "news/episodes/$day.json" > "$out.check" 2>&1
# Claude stopped mid-write on a limit and left a broken episode: no broken show, take the short break instead
if ($LASTEXITCODE -ne 0 -and (Test-ClaudeUnavailable (Get-Content $out -Raw))) { Publish-Break ("half-written episode failed the check; " + ((Get-Content $out -Tail 1) -join " ")) }
if ($LASTEXITCODE -ne 0) { Note ("episode $day FAILED the check, not pushed: " + ((Get-Content "$out.check" | Select-String ERROR | Select-Object -First 2) -join " / ")); git checkout -- news/episodes/index.json 2>&1 | Out-Null; exit 1 }
git add "news/episodes/$day.json" news/episodes/index.json
git commit -m "news: episode $day" -m "Written by the MSI backup writer (AI-Shared/projects/news-show/run_news.ps1)." 2>&1 | Out-Null
$pushed = $false
foreach ($wait in 2, 4, 8, 16, 0) { git push origin HEAD:main 2>&1 | Out-Null; if ($LASTEXITCODE -eq 0) { $pushed = $true; break }; if ($wait) { Start-Sleep -Seconds $wait; git pull --rebase --autostash origin main 2>&1 | Out-Null } }
Note ("episode $day written from " + ($caps -join "+") + $(if ($pushed) { "; pushed to main" } else { "; PUSH FAILED" }))
