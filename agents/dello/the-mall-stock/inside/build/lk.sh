#!/bin/bash
# lk.sh out.jpg [-v x,y,z] ids...   pictures of raw pulls
export MSYS_NO_PATHCONV=1; W=C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/ware_inside; o=$1; shift; a=(); while [ $# -gt 0 ]; do if [ "$1" = -v ]; then a+=(-v "$2"); shift 2; else a+=("$W/raw/$1.glb"); shift; fi; done
"/c/Program Files/Blender Foundation/Blender 5.1/blender" -b --python C:/Users/lilli/AI-Shared/agents/dello/the-mall-stock/inside/build/look.py -- $W/$o "${a[@]}" 2>&1 | grep -E "Error|error|LOOK" 
