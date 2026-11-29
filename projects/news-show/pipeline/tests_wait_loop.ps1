# Simulates the REAL render wait loop from run_rendered_news.ps1 (extracted verbatim) with a fake clock, fake Unreal process,
# fake frame counts and fake kills. Nothing real is started, stopped or written (only a temp plan.json).
param([string]$File = 'C:\Users\lilli\AI-Shared\projects\news-show\pipeline\run_rendered_news.ps1')
$ErrorActionPreference = "Stop"
$src = Get-Content $File -Raw
$m = [regex]::Match($src, '(?s)(  \$planFrames = .*?\r?\n  \})\r?\n  # 10/15')
if (-not $m.Success) { "LOOP NOT FOUND"; exit 1 }
$loop = [scriptblock]::Create($m.Groups[1].Value)
# 11/28: the early zen catch - the REAL Test-ZenWait function and the REAL fast-retry wait loop, also pulled from the file
$fm = [regex]::Match($src, '(?s)(function Test-ZenWait\(\$since\) \{.*?\r?\n\})\r?\ntry \{')
if (-not $fm.Success) { "ZEN FUNCTION NOT FOUND"; exit 1 }
. ([scriptblock]::Create($fm.Groups[1].Value))
$rm = [regex]::Match($src, '(?s)(    \$t1 = Get-Date; \$relaunched = \$false.*?\r?\n    \})\r?\n    # 11/18: if the fast retry')
if (-not $rm.Success) { "RETRY LOOP NOT FOUND"; exit 1 }
$retryLoop = [scriptblock]::Create($rm.Groups[1].Value)

$tmp = Join-Path $env:TEMP "waitloop_$PID"; New-Item -ItemType Directory -Force $tmp | Out-Null
$Out = $tmp; $Frames = Join-Path $tmp "frames"
$UELog = Join-Path $tmp "NecklaceFilm.log"   # fake Unreal log; scenarios write it (or not)
# Fake Unreal log, shaped like the real ones (11/28 stuck: NecklaceFilm-backup-2026.11.28-09.01.09.log; healthy: NecklaceFilm.log)
function Write-UELog($kind, $openedAt) {
    if ($kind -eq 'none') { Remove-Item $UELog -ErrorAction SilentlyContinue; return }
    $h = "Log file open, " + $openedAt.ToString('MM/dd/yy HH:mm:ss', [Globalization.CultureInfo]::InvariantCulture)
    $zen = "[2026.11.28-09.00.59:878][  0]LogZenServiceInstance: Display: Launching executable 'C:/Users/lilli/AppData/Local/UnrealEngine/Common/Zen/Install/zenserver.exe'"
    $body = switch ($kind) {
        'stuck'   { @($zen, "[2026.11.28-09.01.09:892][  0]LogZenServiceInstance: Display: Waiting for ZenServer to be ready...") }
        'healthy' { @($zen, "[2026.11.28-09.15.27:255][  0]LogZenServiceInstance: Display: Unreal Zen Storage Server HTTP service at http://[::1]:8558 status: OK!.", "[2026.11.28-09.15.27:277][  0]LogDerivedDataCache: Display: ZenLocal: Using ZenServer HTTP service at [::1] with namespace ue.ddc. Status: OK!.") }
        'early'   { @("[2026.11.28-09.00.40:000][  0]LogInit: Display: still loading, zen not reached yet") }
    }
    (@($h, "LogWindows: Failed to load 'aqProf.dll' (GetLastError=126)") + $body) | Set-Content $UELog
}

# ---- mocks (functions win over cmdlets) ----
function Get-Date { param($Hour, $Minute, $Second, $Format)
    if ($PSBoundParameters.ContainsKey('Hour')) { return $script:now.Date.AddHours($Hour).AddMinutes($Minute).AddSeconds($Second) }
    return $script:now }
function Get-ChildItem { param($Path, $Filter, $ErrorAction, [switch]$Directory)
    $mins = ($script:now - $script:start).TotalMinutes
    return [pscustomobject]@{ Count = [int](& $script:frameFn $mins) } }
function Stop-Process { param([Parameter(ValueFromPipeline = $true)]$InputObject, $Id, [switch]$Force)
    process { $script:kills += [math]::Round(($script:now - $script:start).TotalMinutes); $script:exitAt = $script:now; $script:p.HasExited = $true } }
function Get-Process { param($Name, $ErrorAction) return $null }
function Start-Sleep { param($Seconds) $script:now = $script:now.AddSeconds($Seconds) }
function Say($msg) { $script:said += ("[{0:N0} min] {1}" -f ($script:now - $script:start).TotalMinutes, $msg) }

function Run-Scenario($name, $spatial, $plan, $frameFn, $exitAfterMin, $log = 'none', $logOffsetSec = 20) {
    '{"frames": ' + $plan + '}' | Set-Content "$tmp/plan.json"
    Write-UELog $log ([datetime]"2026-11-24 03:52").AddSeconds($logOffsetSec)
    $env:EP_SPATIAL = $spatial
    $script:start = [datetime]"2026-11-24 03:52"; $script:now = $script:start
    $script:frameFn = $frameFn; $script:kills = @(); $script:said = @()
    $script:exitAt = if ($null -ne $exitAfterMin) { $script:start.AddMinutes($exitAfterMin) } else { $null }
    $script:p = [pscustomobject]@{ Id = 4242; HasExited = $false }
    $script:p | Add-Member -MemberType ScriptMethod -Name WaitForExit -Value {
        param($ms)
        $until = $script:now.AddMilliseconds($ms)
        if ($null -ne $script:exitAt -and $script:exitAt -le $until) { $script:now = $script:exitAt; $this.HasExited = $true; return $true }
        $script:now = $until; return $false }
    $p = $script:p
    . $loop
    $endMin = [math]::Round(($script:now - $script:start).TotalMinutes)
    $n = [int](& $frameFn (($script:now - $script:start).TotalMinutes))
    "{0,-44} loop ended at {1,4} min | frames {2,6} of {3} | killed at: {4} | said: {5}" -f $name, $endMin, $n, $plan,
        ($(if ($script:kills.Count) { ($script:kills -join ',') + ' min' } else { 'never' })), ($script:said -join ' / ')
}

$fastRate = 690   # frames/min (~11.5/s), after 2 min startup
$fullRate = 168   # frames/min (~2.8/s), after 10 min startup
Run-Scenario "S1 FAST healthy, quits at the end" "1" 26975 { param($m) [math]::Min(26975, [math]::Max(0, ($m - 2) * $fastRate)) } (2 + 26975 / $fastRate)
Run-Scenario "S2 FAST hangs at 600 frames, never quits" "1" 26975 { param($m) [math]::Min(600, [math]::Max(0, ($m - 2) * $fastRate)) } $null
Run-Scenario "S3 FAST all frames, never quits" "1" 26975 { param($m) [math]::Min(26975, [math]::Max(0, ($m - 2) * $fastRate)) } $null
Run-Scenario "S4 FAST 0 frames forever (zen hang)" "1" 26975 { param($m) 0 } $null
Run-Scenario "S5 FULL 26,975 frames (pace check)" "2" 26975 { param($m) [math]::Min(26975, [math]::Max(0, ($m - 10) * $fullRate)) } $null
Run-Scenario "S6 FULL 2,000 frames done, never quits" "2" 2000 { param($m) [math]::Min(2000, [math]::Max(0, ($m - 10) * $fullRate)) } $null
Run-Scenario "S7 FAST slow but moving (GPU throttled)" "1" 26975 { param($m) [math]::Min(26975, [math]::Max(0, ($m - 2) * 60)) } (2 + 26975 / 60)
# ---- 11/28 early zen catch, first launch (the fake log decides; frames as above) ----
Run-Scenario "Z1 FAST zen hang, log stuck on the wait" "1" 26975 { param($m) 0 } $null 'stuck'
Run-Scenario "Z2 FULL zen hang, log stuck on the wait" "2" 26975 { param($m) 0 } $null 'stuck'
Run-Scenario "Z3 healthy log (zen OK), frames from 4 min" "1" 26975 { param($m) [math]::Min(26975, [math]::Max(0, ($m - 4) * $fastRate)) } (4 + 26975 / $fastRate) 'healthy'
Run-Scenario "Z4 healthy log, slow start: 0 frames 12 min" "1" 26975 { param($m) [math]::Min(26975, [math]::Max(0, ($m - 12) * $fastRate)) } (12 + 26975 / $fastRate) 'healthy'
Run-Scenario "Z5 OLD launch's stuck log (opened 10 min before)" "1" 26975 { param($m) 0 } $null 'stuck' -600
Run-Scenario "Z6 no Unreal log at all, 0 frames" "1" 26975 { param($m) 0 } $null 'none'
Run-Scenario "Z7 log not at the zen step yet, 0 frames" "1" 26975 { param($m) 0 } $null 'early'
Run-Scenario "Z8 stuck log but frames already writing" "1" 26975 { param($m) [math]::Min(26975, [math]::Max(0, ($m - 2) * $fastRate)) } (2 + 26975 / $fastRate) 'stuck'

# ---- 11/28 early zen catch in the FAST RETRY loop: each launch gets its own fake log; $launches = what each launch does ----
function Start-Process { param($FilePath, $ArgumentList, [switch]$PassThru)
    $script:launchNo++; $L = $script:launches[[math]::Min($script:launchNo, $script:launches.Count) - 1]
    Write-UELog $L.log $script:now.AddSeconds(20)
    if ($L.log -eq 'healthy') { $script:framesFrom = $script:now.AddMinutes(2) } else { $script:framesFrom = $null }
    $script:exitAt = if ($L.log -eq 'healthy') { $script:now.AddMinutes(2 + 26975 / $fastRate) } else { $null }
    return (New-FakeProc) }
function New-FakeProc {
    $q = [pscustomobject]@{ Id = 4242 + $script:launchNo; HasExited = $false }
    $q | Add-Member -MemberType ScriptMethod -Name WaitForExit -Value {
        param($ms)
        $until = $script:now.AddMilliseconds($ms)
        if ($null -ne $script:exitAt -and $script:exitAt -le $until) { $script:now = $script:exitAt; $this.HasExited = $true; return $true }
        $script:now = $until; return $false }
    return $q }
function Run-Retry($name, $launches) {
    $script:start = [datetime]"2026-11-24 04:05"; $script:now = $script:start
    $script:kills = @(); $script:said = @(); $script:launchNo = 0; $script:launches = $launches
    $script:frameFn = { param($m) if ($null -eq $script:framesFrom -or $script:now -lt $script:framesFrom) { 0 } else { [math]::Min(26975, ($script:now - $script:framesFrom).TotalMinutes * $fastRate) } }
    $UE = "fake"; $p = Start-Process $UE -PassThru
    . $retryLoop
    $endMin = [math]::Round(($script:now - $script:start).TotalMinutes)
    "{0,-44} loop ended at {1,4} min | launches {2} | frames {3,6} | killed at: {4} | said: {5}" -f $name, $endMin, $script:launchNo, [int](& $script:frameFn 0),
        ($(if ($script:kills.Count) { ($script:kills -join ',') + ' min' } else { 'never' })), ($script:said -join ' / ')
}
Run-Retry "R1 retry healthy" @(@{log='healthy'})
Run-Retry "R2 retry zen hang once, then healthy" @(@{log='stuck'}, @{log='healthy'})
Run-Retry "R3 retry zen hang twice, then healthy" @(@{log='stuck'}, @{log='stuck'}, @{log='healthy'})
Run-Retry "R4 retry zen hang every launch (backstop)" @(@{log='stuck'})
Run-Retry "R5 retry 0 frames, no zen sign (15-min rule)" @(@{log='early'})
Remove-Item -Recurse -Force $tmp
