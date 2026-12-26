#!/bin/bash
# every check on the next version, each one its own turn in the heavy queue, so other work can go in between. bash build/checks6.sh [address]
export PYTHONIOENCODING=utf8 MSYS_NO_PATHCONV=1; N=${1:-http://127.0.0.1:8789}; Q="bash ../defender/build/heavy.sh"
go(){ local n=$1 t=$2; shift 2; echo "== $n $(date +%H:%M:%S)"; $Q "dello: check $n" timeout $t node "$@" 2>&1 | grep -E "FAIL|all good|Error|PAGE|a second|\"bad\"|memory|too wide" | cut -c1-420; sleep 3; }
for t in walk ride door take; do go "webkit $t" 170 build/play.mjs webkit $t $N; done
go upstairs-webkit 200 build/uptest.mjs webkit $N
go upstairs-chromium 200 build/uptest.mjs chromium $N
go outside 170 build/outtest.mjs $N
go paths 100 build/leadtest.mjs $N
go rides 220 build/ridetest.mjs
go round3 130 build/r3look.mjs $N
go claw 100 build/clawtest.mjs $N
go map 60 build/mapshot.mjs
echo "DONE $(date +%H:%M:%S)"
