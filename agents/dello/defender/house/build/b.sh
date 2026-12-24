#!/bin/bash
# bash house/build/b.sh "what" script.py args...
D=C:/Users/lilli/AI-Shared/agents/dello/defender; W="$1"; S="$2"; shift 2
bash $D/build/heavy.sh "house: $W" "/c/Program Files/Blender Foundation/Blender 5.1/blender.exe" -b --factory-startup --python $D/house/build/$S -- "$@" 2>&1 | grep -v -E "^(Blender |Read |Fra:|$)" | cut -c1-900
