#!/bin/bash
# several steps in ONE turn of the line: bash turn.sh "full far gear loot" [views...]   (bake, pack, check, pictures, contact sheet)
if [ "$IN_TURN" != 1 ]; then IN_TURN=1 exec bash C:/Users/lilli/AI-Shared/agents/dello/defender/build/heavy.sh "house: ${1:-pictures}" bash "$0" "$@"; fi
B=C:/Users/lilli/AI-Shared/agents/dello/trike-battles/art/house/build; BL="/c/Program Files/Blender Foundation/Blender 5.1/blender.exe"; cd $B; W=$1; shift; S=; python plan.py
for w in $W; do case $w in full|lite) "$BL" -b --factory-startup --python $B/bake.py -- $w ${SPP:-160} 2>&1 | grep -E "Error|error|line [0-9]|SAY" | grep -v HIP; python pack.py $w 2>&1 | grep -v -i "draco\|triangle order";; atlas) python atlas.py;; *) S="$S $w";; esac; done
[ -n "$S" ] && { "$BL" -b --factory-startup --python $B/gear_bake.py -- $S 2>&1 | grep -E "Error|error|line [0-9]|SAY" | grep -v HIP; python gear_pack.py $S 2>&1 | grep -v -i "draco\|triangle order"; }
[ -n "$W" ] && python verify.py
L=; F=; for v in "$@"; do case $v in lite:*) L="$L ${v#lite:}";; *) F=1;; esac; done
[ -n "$F" ] && { A=(); for v in "$@"; do case $v in lite:*) ;; *) A+=("$v");; esac; done; node ../check/shot.mjs "${A[@]}"; }
[ -n "$L" ] && node ../check/shot.mjs lite $L
python sheet.py
