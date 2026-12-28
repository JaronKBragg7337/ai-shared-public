#!/bin/bash
# one turn in the line: shapes -> paint -> looks.   bash trike_go.sh "<levels or ->" [looks for trike_t.py and options] ...   (more looks after a -- are a second run)
if [ "$1" = "--inside" ]; then shift; cd C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/build; B="/c/Program Files/Blender Foundation/Blender 5.1/blender.exe"; F="Error|error|line [0-9]|tris|PACK|Saved|SAY|PAINTED|changed"
  LV="$1"; shift; if [ "$LV" != "-" ]; then "$B" -b --factory-startup --python build.py -- trike geo 2>&1 | grep -E "$F" | grep -v HIP; python trike_paint.py 4096 $LV 2>&1 | grep -E "$F"; fi
  while [ $# -gt 0 ]; do A=(); while [ $# -gt 0 ] && [ "$1" != "--" ]; do A+=("$1"); shift; done; shift; "$B" -b --factory-startup --python trike_t.py -- "${A[@]}" 2>&1 | grep -E "$F" | grep -v HIP; done; exit 0; fi
bash C:/Users/lilli/AI-Shared/agents/dello/defender/build/heavy.sh "trike helper: paint and look" bash C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/build/trike_go.sh --inside "$@" | grep -v "waiting for"
