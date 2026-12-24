#!/bin/bash
# bash bl.sh s_1.py [ids...]   runs one script in Blender and shows only what matters
export MALL_TMP="C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/ware_streets"; cd "$(dirname "$0")"; s=$1; shift
"/c/Program Files/Blender Foundation/Blender 5.1/blender" -b --python build/$s -- "$@" > $MALL_TMP/$s.log 2>&1; grep -E "^SHELF|TOOK|FAILED|Error:|CULL|CARDS|  File|USDZ" $MALL_TMP/$s.log | cut -c1-260; date +%H:%M
