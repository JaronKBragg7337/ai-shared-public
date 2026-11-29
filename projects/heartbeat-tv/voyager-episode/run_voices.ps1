# Voyager episode: voice every line with the SAME chains as the Pioneer episode (and the daily news):
#   Vex = the show's eSpeak VoiceBox chain (render-voices.mjs), Joe = Kokoro am_onyx (joe_voice.py, CPU) -> the show's studio chain.
# Voice settings are pinned to the ones Pioneer was voiced with (voices/pioneer-settings.json), so both episodes sound the same.
# Input: voices/script.json (written by make_script.py; text = the "say" wording). Output: voices/NN_LL_<who>.wav + manifests.
# CPU only: CUDA is hidden from Kokoro so the GPU stays off.
$ErrorActionPreference = "Stop"
$Ep = $PSScriptRoot; $Out = Join-Path $Ep "voices"; $Set = Join-Path $Out "pioneer-settings.json"
$Site = "C:\Users\lilli\Projects\heartbeat-observatory"
$env:CUDA_VISIBLE_DEVICES = ""
Push-Location $Site
node news/tools/render-voices.mjs --who vex --script "$Out\script.json" --settings $Set --out $Out
for ($vr = 1; $LASTEXITCODE -and $vr -le 4; $vr++) { Start-Sleep 5; node news/tools/render-voices.mjs --who vex --script "$Out\script.json" --settings $Set --out $Out }
if ($LASTEXITCODE) { throw "vex voices failed" }
& "C:\Users\lilli\Projects\necklace-voices\.venv\Scripts\python.exe" "C:\Users\lilli\Projects\necklace-voices\joe_voice.py" voyager $Out; if ($LASTEXITCODE) { throw "joe voices failed" }
node news/tools/render-voices.mjs --who joe --script "$Out\script.json" --settings $Set --input "$Out\dry" --out $Out; if ($LASTEXITCODE) { throw "joe chain failed" }
Pop-Location
python (Join-Path $Ep "timeline.py")
