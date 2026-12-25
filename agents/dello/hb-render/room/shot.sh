#!/bin/bash
# bash shot.sh <scene> <out> <w> <h> <samples>   one picture through the queue
cd /c/Users/lilli/Projects/hb-render-dello; bash /c/Users/lilli/AI-Shared/agents/dello/defender/build/heavy.sh "dello: $2" node tools/render.mjs scenes/$1.json --out out/dello/$2.png --width $3 --height $4 --samples $5 2>&1 | grep -v "waiting for" | grep -E "error|Error|FAILED|wgsl|wrote|curfew" | grep -v 404 | cut -c1-300
