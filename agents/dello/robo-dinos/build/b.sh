#!/bin/bash
# one Blender run in line with everyone else, only the useful lines shown
bash /c/Users/lilli/AI-Shared/agents/dello/defender/build/heavy.sh "$1" "/c/Program Files/Blender Foundation/Blender 5.1/blender.exe" -b --factory-startup --python "${@:2}" 2>&1 | grep -v "waiting for" | grep -E "Error|error|line [0-9]|tris|PIXELS|PACK|Saved|SAY|NOT NOW|BUSY" | grep -v HIP | head -40
