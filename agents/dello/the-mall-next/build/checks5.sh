#!/bin/bash
# every check on the next version, one at a time with a breather between, so the computer never does two heavy things at once
export PYTHONIOENCODING=utf8 MSYS_NO_PATHCONV=1; N=${1:-http://127.0.0.1:8789}; r(){ sleep 4; }
for t in walk ride door take; do echo "== webkit $t $(date +%H:%M:%S)"; timeout 170 node build/play.mjs webkit $t $N 2>&1 | grep -E "FAIL|all good|Error|a second|PAGE"; r; done
echo "== out $(date +%H:%M:%S)"; timeout 170 node build/outtest.mjs $N 2>&1 | grep -E "FAIL|all good|Error"; r
echo "== lead"; timeout 100 node build/leadtest.mjs $N 2>&1 | tail -1 | cut -c1-500; r
echo "== rides $(date +%H:%M:%S)"; timeout 220 node build/ridetest.mjs 2>&1 | grep -E "FAIL|all good|Error|PAGE"; r
echo "== round3"; timeout 130 node build/r3look.mjs $N 2>&1 | grep -E "FAIL|all good|Error"; r
echo "== claw"; timeout 100 node build/clawtest.mjs $N 2>&1 | grep -E "FAIL|all good|Error"; r
echo "== day $(date +%H:%M:%S)"; timeout 170 node build/daylook.mjs 2>&1 | tail -12
echo "DONE $(date +%H:%M:%S)"
