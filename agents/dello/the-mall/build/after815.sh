#!/bin/bash
# After 8:15 AM (news done): pictures, pages, then every check, two at a time. Run from anywhere: bash build/after815.sh ; read build/shots_tmp/checks/*.txt
cd "$(dirname "$0")/.." || exit 1; H=$(date +%H%M); [ "$H" -lt 0815 ] && [ "$1" != now ] && { echo "too early: graphics are free at 8:15"; exit 1; }
export PYTHONIOENCODING=utf8 MSYS_NO_PATHCONV=1; N=http://127.0.0.1:8789; O=build/shots_tmp/checks; mkdir -p $O;
PORT=8789 node build/serve.mjs > $O/server.txt 2>&1 & SRV=$!; trap 'kill $SRV 2>/dev/null' EXIT; sleep 1
run(){ local n=$1 t=$2; shift 2; timeout $t "$@" > $O/$n.txt 2>&1; echo "exit $?" >> $O/$n.txt; echo "$n $(tail -1 $O/$n.txt)"; }
shrink(){ python -c "import sys;from PIL import Image;Image.open(sys.argv[1]).save(sys.argv[2],quality=86,alpha_quality=90,method=6)" $1 $2; }
run far 120 node build/far.mjs $N; run far2 120 node build/far.mjs $N ware; for k in far far2; do [ build/shots_tmp/$k.png -nt $O/server.txt ] && shrink build/shots_tmp/$k.png site/mall/assets/$k.webp || echo "$k picture NOT new"; done
node build/pages.mjs | tail -1
(run webkit_walk 170 node build/play.mjs webkit walk $N; run webkit_ride 170 node build/play.mjs webkit ride $N; run webkit_door 170 node build/play.mjs webkit door $N; run memory 420 node build/memtest.mjs $N; run room 120 node build/roomtest.mjs kingdom-crown space-gunship-model) &
A=$!
(run day 170 node build/daylook.mjs $N; run rides 220 node build/ridetest.mjs $N; run lead 100 node build/leadtest.mjs $N; run out 170 node build/outtest.mjs $N; run round3 130 node build/r3look.mjs $N; run tri 130 node build/triware.mjs $N; run wipe 130 node build/wipetest.mjs $N) &
B=$!; wait $A $B; echo; grep -lE "FAIL|PAGE|Error" $O/*.txt; grep -hE "FAIL|PAGE " $O/*.txt | sort | uniq -c | head -20; echo DONE
