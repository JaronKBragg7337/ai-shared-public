#!/bin/bash
# several short steps in one turn of the heavy-job slot:  bash heavy.sh "house: round" bash round.sh step step ...     steps: build env probes bake:<parts>:<layers>:<size>:<samples> quiet pics info shots:<prefix>:<views>:<query>
D=C:/Users/lilli/AI-Shared/agents/dello/defender; B="/c/Program Files/Blender Foundation/Blender 5.1/blender.exe"; F='BAKED|QUIET|ENV|PROBE|WROTE|TRIANG|Error|error|assert|LIGHT|TOTAL|PACK|COVERED|SPOT|GAP'
bl(){ "$B" -b --factory-startup --python $D/house/build/$1 -- "${@:2}" 2>&1 | grep -E "$F" | cut -c1-700; }
[ -f $D/house/out/alt.steps ] && { set -- $(cat $D/house/out/alt.steps); rm -f $D/house/out/alt.steps; }
for s in "$@"; do IFS=: read -r a b c d e <<< "$s"; echo "== $s $(date +%H:%M:%S)"; case $a in
 build) bl build.py court,hall,front,jury;; env) bl env.py ${b:-court,hall,front,jury};; probes) bl probes.py;; bake) bl bake.py $b $c ${d:-1} ${e:-200};; quiet) bl quiet.py $D/house/out;;
 gaps) bl gaps.py $b;; view) bl view.py $b $c;; pics) python $D/house/build/pics.py $b;; info) python $D/house/build/info.py | tail -1;; swap) python $D/house/build/info.py swap | grep -E 'TOTAL|NOT';; shots) timeout 150 node $D/house/build/shots.mjs $b $c "$d" $e;; esac; done; echo "== end $(date +%H:%M:%S)"
