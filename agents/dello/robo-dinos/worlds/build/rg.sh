#!/bin/bash
# rg.sh "<what>" script.py args...   one Blender run of the robot yard through the line
W="$1"; S="$2"; shift; shift; export PYTHONIOENCODING=utf8
bash C:/Users/lilli/AI-Shared/agents/dello/defender/build/heavy.sh "range: $W" "C:/Program Files/Blender Foundation/Blender 5.1/blender.exe" -b --factory-startup --python C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/worlds/build/$S -- "$@" 2>&1 | grep -E "SHOT|BUILT|DONE|Error|error|Trace|File \"C:/Users|NEAR|waiting|STILL|NOT NOW|NOTE|BAKE|line [0-9]" | grep -v HIP | tail -${TAIL:-40}
