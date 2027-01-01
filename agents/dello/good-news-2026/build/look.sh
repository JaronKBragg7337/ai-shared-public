#!/bin/bash
# bash build/look.sh <file> <what> tall 0,1,2 [q]   file=script, what=shot name inside it
cd "$(dirname "$0")"; mkdir -p ../out/logs; L=../out/logs/$2_$3.txt; F=$1; N=$2; shift 2
bash /c/Users/lilli/AI-Shared/agents/dello/defender/build/heavy.sh "dello: good news film, $N $1" "/c/Program Files/Blender Foundation/Blender 5.1/blender" -b --factory-startup --python "$F.py" -- "$@" $N > $L 2>&1
grep -E "Error|error:|Traceback|line [0-9]+|LOOK|SHOT|!!|^T |NOT NOW|BUSY" $L | tail -${TAIL:-14} | cut -c1-300
