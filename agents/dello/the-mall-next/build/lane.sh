#!/bin/bash
# one lane of checks; several lanes can run side by side, each test still waits its turn on the graphics card. bash build/lane.sh a|b|c [address]
cd "$(dirname "$0")/.."; export PYTHONIOENCODING=utf8 MSYS_NO_PATHCONV=1; N=${2:-http://127.0.0.1:8789}; Q="bash ../defender/build/heavy.sh"
go(){ local n=$1 t=$2 r; shift 2; for r in 1 2; do $Q "dello: check $n" timeout $t node "$@" > build/shots_tmp/lane_${n// /-}.txt 2>&1; local c=$?; [ $c = 75 ] || break; done; echo "== $n (exit $c) $(date +%H:%M:%S)"; grep -E "FAIL|BAD|all good|ALL GOOD|Error|PAGE|a second|\"bad\"|memory|too wide|STILL BUSY" build/shots_tmp/lane_${n// /-}.txt | cut -c1-360; }
case $1 in
 a) for t in walk ride door take; do go "webkit $t" 170 build/play.mjs webkit $t $N; done; go outside 170 build/outtest.mjs $N;;
 b) go "up webkit walk" 170 build/uptest.mjs webkit $N walk; go "up webkit do" 170 build/uptest.mjs webkit $N do; go "up chromium walk" 170 build/uptest.mjs chromium $N walk; go "up chromium do" 170 build/uptest.mjs chromium $N do; go "people webkit" 150 build/castlook.mjs webkit $N noshot;;
 c) go paths 100 build/leadtest.mjs $N; go rides 220 build/ridetest.mjs; go round3 130 build/r3look.mjs $N; go claw 100 build/clawtest.mjs $N; go map 60 build/mapshot.mjs;;
esac; echo "LANE $1 DONE $(date +%H:%M:%S)"
