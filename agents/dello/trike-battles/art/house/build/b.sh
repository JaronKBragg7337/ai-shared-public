#!/bin/bash
# one Blender run in the line, only the useful lines shown: bash b.sh "house: what" script.py [-- args]
bash C:/Users/lilli/AI-Shared/agents/dello/defender/build/heavy.sh "$1" "/c/Program Files/Blender Foundation/Blender 5.1/blender.exe" -b --factory-startup --python "${@:2}" 2>&1 | grep --line-buffered -v "waiting for" | grep --line-buffered -E "Error|error|line [0-9]|SAY|NOT NOW|BUSY" | head -50
