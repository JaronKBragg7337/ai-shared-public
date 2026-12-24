#!/bin/bash
# bl.sh script.py ids...   runs Blender on one of my scripts and shows only the useful lines
export MALL_TMP="C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/ware_ships"; cd /c/Users/lilli/AI-Shared/agents/dello/the-mall-stock/ships; f=$1; shift
"/c/Program Files/Blender Foundation/Blender 5.1/blender" -b --python build/$f -- "$@" 2>&1 | grep --line-buffered -vE "DeprecationWarning" | grep --line-buffered -E "SHELF|TOOK|CULL|LEAN|LOOK|Error|error:|FAILED|File \"|DBG|USDZ" | stdbuf -oL cut -c1-330
