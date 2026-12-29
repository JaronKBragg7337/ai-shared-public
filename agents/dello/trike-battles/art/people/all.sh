#!/bin/bash
# everything again in one turn in the line (about 4 to 5 minutes): bodies, paint, moves, files, faces.webp:   bash all.sh p0,p1,p2,p3,p4,p5
cd /c/Users/lilli/AI-Shared/agents/dello/trike-battles/art/people; H=C:/Users/lilli/AI-Shared/agents/dello/trike-battles/art/people; g=$2
if [ "$1" = in ]; then "/c/Program Files/Blender Foundation/Blender 5.1/blender.exe" -b --python "$H/body.py" -- $g; python go.py $g; bash portraits.sh in; exit; fi
bash line.sh "people: bodies and faces" bash "$H/all.sh" in $1 > out/all.log 2>&1; grep -E "SAY|Error|error:|line [0-9]+, in|NOT NOW|BUSY|KB" out/all.log | grep -vE "HIP|WROTE" | cut -c1-600; date
