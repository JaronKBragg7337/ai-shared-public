#!/bin/bash
# usage: do.sh <<< "js"
cd C:/Users/lilli/AI-Shared/agents/dello/defender/stranger2
[ -f cmd/ready ] || { echo "NOT RUNNING"; exit 1; }
rm -f cmd/out.txt; cat > cmd/in.tmp; mv cmd/in.tmp cmd/in.js
for i in $(seq 1 2400); do [ -f cmd/out.txt ] && { cat cmd/out.txt; exit 0; }; [ -f cmd/ready ] || { echo "SESSION ENDED"; exit 1; }; sleep 0.1; done; echo TIMEOUT
