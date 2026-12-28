#!/bin/bash
# b.sh "<what>" id=.. do=.. ...   one Blender run through the queue
W="$1"; shift; export PYTHONIOENCODING=utf8
bash C:/Users/lilli/AI-Shared/agents/dello/defender/build/heavy.sh "worlds: $W" "C:/Program Files/Blender Foundation/Blender 5.1/blender.exe" -b --factory-startup --python C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/worlds/build/run.py -- "$@" 2>&1 | grep -vE "^(Fra:|Saved|Time:|\s*$|.*DeprecationWarning|\s+w\.use_nodes|\s+m\.use_nodes)" | grep -E "SHOT|BUILT|STATE|BALL|DONE|Error|error|Trace|File|NEAR|waiting|STILL|NOT NOW|NOTE|line [0-9]|^\S*Exception" | tail -${TAIL:-40}
