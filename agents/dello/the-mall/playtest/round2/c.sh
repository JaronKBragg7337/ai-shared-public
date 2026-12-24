#!/bin/bash
# usage: c.sh <session> <<'X' js X
cd /c/Users/lilli/AI-Shared/agents/dello/the-mall/playtest/round2
s=$1; n=$(date +%s%N | cut -c1-14); cat > run_$s/$n.part; mv run_$s/$n.part run_$s/$n.js
for i in $(seq 1 800); do [ -f run_$s/$n.txt ] && { cat run_$s/$n.txt; rm -f run_$s/$n.txt; exit; }; sleep .2; done; echo "no answer"
