#!/bin/bash
# one Blender job through the one-at-a-time line:  bash build/bl.sh street tall 0,2,3.5 [quality]
cd "$(dirname "$0")"; mkdir -p ../out/logs; L=../out/logs/$1_$2.txt
bash /c/Users/lilli/AI-Shared/agents/dello/defender/build/heavy.sh "dello: good news film, $1 $2" "/c/Program Files/Blender Foundation/Blender 5.1/blender" -b --factory-startup --python "$(ls $1.py ${1}_shot.py 2>/dev/null | tail -1)" -- "${@:2}" > $L 2>&1
grep -E "Error|error:|Traceback|File \"|LOOK|SHOT|!!|NOT NOW|BUSY" $L | grep -v HIPEW | tail -${TAIL:-14} | cut -c1-300
