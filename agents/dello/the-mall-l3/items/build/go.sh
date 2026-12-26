#!/bin/bash
# go.sh <tag> <script.py> <ids...>   one short run through the shared queue
export MALL_TMP="C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/mall_l3" TAG="$1" PYTHONDONTWRITEBYTECODE=1; S="$2"; T="$1"; shift 2; D=C:/Users/lilli/AI-Shared/agents/dello/the-mall-l3/items/build
for i in 1 2 3; do bash C:/Users/lilli/AI-Shared/agents/dello/defender/build/heavy.sh "l3 items: $T" "/c/Program Files/Blender Foundation/Blender 5.1/blender" -b --python-exit-code 3 --python $D/$S -- "$@" > "$MALL_TMP/log_$T.txt" 2>&1; r=$?; [ $r = 75 ] || break; done
grep -E "SHELF|FAILED|Error|TOOK|SEEN|ISLANDS|GAVEL|line [0-9]+|STILL" "$MALL_TMP/log_$T.txt" | grep -v "waiting for" | cut -c1-260; echo "exit $r at $(date +%H:%M:%S)"
