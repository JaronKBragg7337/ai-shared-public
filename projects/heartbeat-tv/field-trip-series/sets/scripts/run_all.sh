#!/bin/sh
# full-quality renders for the set sheets (Blender Cycles). Stops itself at 00:55 (common.gpu_time_ok).
B="/c/Program Files/Blender Foundation/Blender 5.1/blender.exe"
cd "$(dirname "$0")/.."
"$B" -b --python scripts/box.py -- A B C 2>&1 | grep -E "RENDERED|Error|Traceback|skipping"
"$B" -b --python scripts/truck.py -- A B C 2>&1 | grep -E "RENDERED|Error|Traceback|skipping"
echo ALLDONE
