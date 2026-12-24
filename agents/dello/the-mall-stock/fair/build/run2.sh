#!/bin/bash
# run.sh script.py [ids...]  : one Blender run, only the lines that matter
export PYTHONPATH="C:/Users/lilli/AI-Shared/agents/dello/the-mall-stock/fair/build" MALL_TMP="C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/ware_fair" MSYS_NO_PATHCONV=1
s=$1; shift
"/c/Program Files/Blender Foundation/Blender 5.1/blender" -b --python-use-system-env --python "$s" -- "$@" > "$MALL_TMP/last_$(basename $s .py)_$$.log" 2>&1
grep -E "^SHELF|^TOOK|^FAILED|^NOTE|^N |Error|Traceback|File \"C:.Users.lilli.AI" "$MALL_TMP/last_$(basename $s .py)_$$.log" | cut -c1-400
