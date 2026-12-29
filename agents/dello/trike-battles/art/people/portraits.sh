#!/bin/bash
# the row of faces on the start page:  bash portraits.sh      (poses, Blender and joining in one turn in the line, about 40 s)
cd /c/Users/lilli/AI-Shared/agents/dello/trike-battles/art/people; H=C:/Users/lilli/AI-Shared/agents/dello/trike-battles/art/people
if [ "$1" = in ]; then python portraits.py pose; "/c/Program Files/Blender Foundation/Blender 5.1/blender.exe" -b --python "$H/portraits.py"; python portraits.py join; exit; fi
bash line.sh "people: portraits" bash "$H/portraits.sh" in > out/po.log 2>&1; grep -E "SAY|Error|NOT NOW|BUSY|faces" out/po.log; date
