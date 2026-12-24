#!/bin/bash
# bash run.sh judge,pell   : one batch of bodies, one heavy job at a time (gets back in line when the line was too long)
cd "$(dirname "$0")"; r=75; k=0; while [ $r = 75 ] && [ $k -lt 4 ]; do k=$((k+1)); bash ../build/heavy.sh "people: bodies $1" "/c/Program Files/Blender Foundation/Blender 5.1/blender.exe" -b --python geo.py -- "$1" > "out/log_${1:0:20}.txt" 2>&1; r=$?; done; echo "exit $r"; grep -a "BUILT\|FAILED\|Error\|error\|LIPS\|TRIS\|ATLAS\|OWN\|NO FACE\|waiting\|line \|AO \|HAND" "out/log_${1:0:20}.txt" | grep -v "INFO" | cut -c1-420
