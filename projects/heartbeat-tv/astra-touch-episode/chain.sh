#!/usr/bin/env bash
# Tonight's Astra chain (written by Claude Code 12/12/2026 4:55 PM):
# 1) at 5:23:30 PM (after OpenAI's 5-hour reset) the touch-episode run (fresh Codex session)
# 2) then race turn 8 at 10:26:30 PM or later (next 5-hour window), only if it is before 1:30 AM (news window guard)
secs_until() { python -c "import datetime,sys; n=datetime.datetime.now(); h,m,s=map(int,sys.argv[1].split(':')); t=n.replace(hour=h,minute=m,second=s,microsecond=0); print(max(0,int((t-n).total_seconds())))" "$1"; }
E=/c/Users/lilli/Projects/astra-touch-episode
R=/c/Users/lilli/AppData/Local/Temp/claude/80c4e6a25ace175e/6cacb0b9-dd02-46b4-88e9-fcea9022ace0/scratchpad/race-team
sleep "$(secs_until 17:23:30)"
if [ -f "$E/HOLD" ]; then echo "episode held by orchestrator"; else
  cd "$E" && date +"%Y-%m-%d %H:%M:%S" > start.txt
  codex exec -m gpt-6.3-astra -c model_reasoning_effort="high" -c sandbox_workspace_write.network_access=true \
    -c 'sandbox_workspace_write.writable_roots=["C:/Users/lilli/AppData/Local/UnrealEngine"]' \
    -s workspace-write --skip-git-repo-check -C "C:/Users/lilli/Projects/astra-touch-episode/work" - < prompt.txt > run.log 2>&1
  echo "exit $?" >> run.log; date +"%Y-%m-%d %H:%M:%S" > end.txt
  echo "=== EPISODE RUN ENDED $(cat end.txt)"; tail -25 run.log
fi
sleep "$(secs_until 22:26:30)"
H=$(date +%H%M)
if [ "$H" -ge 0130 ] && [ "$H" -lt 0815 ]; then echo "race turn 8 skipped: too close to the news window ($H)"; exit 0; fi
if [ -f "$R/HOLD-ASTRA" ]; then echo "race turn 8 held by orchestrator"; exit 0; fi
cd "$R" && date +"%Y-%m-%d %H:%M:%S" > turn8-start.txt
codex exec resume 01a26a32-973e-78e0-810d-eaa977cd66ea -m gpt-6.3-astra -c model_reasoning_effort="high" -c sandbox_mode="workspace-write" -c sandbox_workspace_write.network_access=true --skip-git-repo-check - < turn8-astra.txt > turn8-astra.log 2>&1
echo "exit $?" >> turn8-astra.log; date +"%Y-%m-%d %H:%M:%S" > turn8-end.txt
echo "=== RACE TURN 8 ENDED $(cat turn8-end.txt)"; tail -25 turn8-astra.log
