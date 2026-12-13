#!/usr/bin/env bash
# Revised 12/12/2026 4:57 PM (Jaron 4:53 PM: Fort Wayne's fort + research first):
# 1) race turn 8 at 5:23:30 PM tonight (back in its slot)
# 2) the episode Sunday 12/13 at 8:16 AM (after the news), ONLY if READY exists (written by Claude once the research is merged)
secs_until() { python -c "import datetime,sys; n=datetime.datetime.now(); d=int(sys.argv[2]); h,m,s=map(int,sys.argv[1].split(':')); t=(n+datetime.timedelta(days=d)).replace(hour=h,minute=m,second=s,microsecond=0); print(max(0,int((t-n).total_seconds())))" "$1" "$2"; }
E=/c/Users/lilli/Projects/astra-touch-episode
R=/c/Users/lilli/AppData/Local/Temp/claude/80c4e6a25ace175e/6cacb0b9-dd02-46b4-88e9-fcea9022ace0/scratchpad/race-team
sleep "$(secs_until 17:23:30 0)"
if [ -f "$R/HOLD-ASTRA" ]; then echo "race turn 8 held by orchestrator"; else
  cd "$R" && date +"%Y-%m-%d %H:%M:%S" > turn8-start.txt
  codex exec resume 01a26a32-973e-78e0-810d-eaa977cd66ea -m gpt-6.3-astra -c model_reasoning_effort="high" -c sandbox_mode="workspace-write" -c sandbox_workspace_write.network_access=true --skip-git-repo-check - < turn8-astra.txt > turn8-astra.log 2>&1
  echo "exit $?" >> turn8-astra.log; date +"%Y-%m-%d %H:%M:%S" > turn8-end.txt
  echo "=== RACE TURN 8 ENDED $(cat turn8-end.txt)"; tail -20 turn8-astra.log
fi
sleep "$(secs_until 08:16:00 1)"
if [ ! -f "$E/READY" ]; then echo "episode NOT started: no READY flag (research not merged)"; exit 0; fi
if [ -f "$E/HOLD" ]; then echo "episode held by orchestrator"; exit 0; fi
cd "$E" && date +"%Y-%m-%d %H:%M:%S" > start.txt
codex exec -m gpt-6.3-astra -c model_reasoning_effort="high" -c sandbox_workspace_write.network_access=true \
  -c 'sandbox_workspace_write.writable_roots=["C:/Users/lilli/AppData/Local/UnrealEngine"]' \
  -s workspace-write --skip-git-repo-check -C "C:/Users/lilli/Projects/astra-touch-episode/work" - < prompt.txt > run.log 2>&1
echo "exit $?" >> run.log; date +"%Y-%m-%d %H:%M:%S" > end.txt
echo "=== EPISODE RUN ENDED $(cat end.txt)"; tail -25 run.log
