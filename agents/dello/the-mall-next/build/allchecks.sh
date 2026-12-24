#!/bin/bash
# every check on the joined copy, one after another. bash build/allchecks.sh > build/shots_tmp/checks.txt
export PYTHONIOENCODING=utf8 MSYS_NO_PATHCONV=1; N=http://127.0.0.1:8789
timeout 100 node build/far.mjs $N ware 2>&1 | tail -1; python -c "
from PIL import Image
Image.open('build/shots_tmp/far2.png').save('site/mall/assets/far2.webp',quality=86,alpha_quality=90,method=6)"
echo "== day"; timeout 170 node build/daylook.mjs 2>&1 | tail -12
echo "== rides"; timeout 220 node build/ridetest.mjs 2>&1 | grep -E "FAIL|all good|Error|PAGE"
echo "== lead"; timeout 100 node build/leadtest.mjs $N 2>&1 | tail -1 | cut -c1-500
echo "== out"; timeout 170 node build/outtest.mjs $N 2>&1 | grep -E "FAIL|all good|Error" 
echo "== round3"; timeout 130 node build/r3look.mjs $N 2>&1 | grep -E "FAIL|all good|Error"
echo "== webkit"; for t in walk ride door; do timeout 170 node build/play.mjs webkit $t $N 2>&1 | grep -E "FAIL|all good|Error|a second" | sed "s/^/$t: /"; done
echo DONE
