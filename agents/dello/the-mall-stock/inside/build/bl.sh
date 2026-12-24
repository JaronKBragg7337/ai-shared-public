#!/bin/bash
# bl.sh script.py args...   (or a .mjs of src/: pulled with pull.mjs)
export MSYS_NO_PATHCONV=1 MALL_TMP="C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/ware_inside"
if [[ "$1" == *.mjs ]]; then j=$1; shift 2; node build/pull.mjs src/$j "$@" 2>&1; echo "BAD []"; exit; fi
s="C:/Users/lilli/AI-Shared/agents/dello/the-mall-stock/inside/build/$1"; shift
"/c/Program Files/Blender Foundation/Blender 5.1/blender" -b --python "$s" -- "$@" 2>&1 | grep --line-buffered -E "^SHELF|^TOOK|^BAD|^LOOK|Error|error|Traceback|File \"|FAILED|^NOTE|^  [a-z]|^PRINT" | grep --line-buffered -v "HIP"
