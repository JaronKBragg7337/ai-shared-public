#!/bin/bash
# tn.sh "<what>" script.py args...   one Blender run for the town through the line
W="$1"; S="$2"; shift; shift; export PYTHONIOENCODING=utf8
bash C:/Users/lilli/AI-Shared/agents/dello/defender/build/heavy.sh "town: $W" "C:/Program Files/Blender Foundation/Blender 5.1/blender.exe" -b --factory-startup --python C:/Users/lilli/AI-Shared/agents/dello/trike-battles/art/town/${D:-}$S -- "$@" 2>&1 | grep -E "SHOT|BUILT|DONE|Error|error|Trace|File \"C:|waiting|NOT NOW|NOTE|BAKE|MATS|line [0-9]|STILL" | grep -v HIP | grep -v "sky horizon" | tail -${TAIL:-40}
