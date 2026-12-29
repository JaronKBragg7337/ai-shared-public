#!/bin/bash
# the people inside the real game (page server on 8805 must run):  bash game.sh name skin "scene js" yaw height distance lookheight [next seven ...]   -> out/g_<name>.jpg
cd /c/Users/lilli/AI-Shared/agents/dello/trike-battles; S=("js:$(cat art/people/game.js)"); K=-1
while [ $# -gt 0 ]; do [ "$2" != "$K" ] && [ "$2" != "-" ] && S+=("js:SK($2);0" "w:1.2") && K=$2; [ -n "$3" ] && S+=("js:$3;0"); S+=("js:LK($4,$5,$6,$7);0" "w:${WAIT_:-1.3}" "g_$1"); shift 7; done
OUT=art/people/out/ bash art/people/line.sh "people: in the game" node build/look.mjs desk practice w:1 "${S[@]}"
