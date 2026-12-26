#!/bin/bash
# builds a floor: bash level.sh 3 [fast] [nobake]
cd "$(dirname "$0")"; export MSYS_NO_PATHCONV=1 MALL_TMP="${MALL_TMP:-C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/mall_l3}" MALL_OUT="${MALL_OUT:-C:/Users/lilli/AI-Shared/agents/dello/the-mall-l3/building/}"; mkdir -p "$MALL_TMP" "$MALL_OUT"
bash C:/Users/lilli/AI-Shared/agents/dello/defender/build/heavy.sh "dello: mall level $*" "/c/Program Files/Blender Foundation/Blender 5.1/blender.exe" -b --python mall_level.py -- "$@" 2>&1 | grep -v "waiting for" | grep -E "Error|error|line [0-9]|BUILT|UNWRAP|BAKED|PROBES|LIGHT|WROTE|LEVEL|cleaned|assert" | cut -c1-260
