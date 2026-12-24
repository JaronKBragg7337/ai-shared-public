#!/bin/bash
# go.sh script.py ids...   runs one Blender and shows only what matters
export MALL_TMP="C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/ware_castle"
s=$1; shift; "/c/Program Files/Blender Foundation/Blender 5.1/blender" -b --python "$s" -- "$@" 2>&1 | grep -E "^SHELF|^TOOK|FAILED|Error|Traceback|line [0-9]+, in|^USDZ|^NOTE" 
