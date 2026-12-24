#!/bin/bash
# bash bl2.sh s_try.py|s_view.py <args...>   like bl.sh, for the looking tools
export MALL_TMP="C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/ware_streets"; cd "$(dirname "$0")"; s=$1; shift
"/c/Program Files/Blender Foundation/Blender 5.1/blender" -b --python build/$s -- "$@" > $MALL_TMP/$s.log 2>&1; grep -aE "TRIS|SIZE|FAILED|Error|File .*s_1|VIEW" $MALL_TMP/$s.log | cut -c1-260; date +%H:%M
