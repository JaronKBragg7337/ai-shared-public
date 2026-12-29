#!/bin/bash
# bodies through the line:  bash b.sh p0,p1
H=C:/Users/lilli/AI-Shared/agents/dello/trike-battles/art/people
bash /c/Users/lilli/AI-Shared/agents/dello/defender/build/heavy.sh "people: ${1}" "/c/Program Files/Blender Foundation/Blender 5.1/blender.exe" -b --python "$H/body.py" -- "$@" > "$H/out/b_${1//,/_}.log" 2>&1
grep -E "SAY|Error|error:|line [0-9]+, in|NOT NOW|BUSY" "$H/out/b_${1//,/_}.log" | grep -v HIP | cut -c1-1500 | head -${LINES_:-40}
