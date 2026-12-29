#!/bin/bash
# everything again: bash all.sh [full] [lite] [far] [gear] [loot] ...  (about 4 minutes each for full and lite, in the line)
cd C:/Users/lilli/AI-Shared/agents/dello/trike-battles/art/house/build; B=C:/Users/lilli/AI-Shared/agents/dello/trike-battles/art/house/build; python plan.py; S=
for w in "$@"; do case $w in full|lite) bash b.sh "house: bake $w" $B/bake.py -- $w ${SPP:-128}; python pack.py $w 2>&1 | grep -v -i draco;; *) S="$S $w";; esac; done
[ -n "$S" ] && { bash b.sh "house: shade$S" $B/gear_bake.py -- $S; python gear_pack.py $S 2>&1 | grep -v -i draco; }
python verify.py
