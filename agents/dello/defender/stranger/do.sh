#!/bin/bash
# do.sh: send commands from stdin, wait, print output, and tile the shots taken
cd C:/Users/lilli/AI-Shared/agents/dello/defender/stranger; K=$(cat n.txt 2>/dev/null || echo 0); cat > tmp.cmd; mv tmp.cmd c$K.txt; echo $((K+1)) > n.txt
grep -q READY out.txt || echo NOTREADY; for i in $(seq 1 ${W:-110}); do grep -q "^#done$K$" out.txt 2>/dev/null && break; sed -n "/READY/,\$p" out.txt | grep -q CLOSED && { echo "browser closed"; break; }; sleep 1; done
sed -n "/^## c$K /,/^#done$K$/p" out.txt; S=$(grep -h '^s ' c$K.txt | cut -d' ' -f2); [ -n "$S" ] && python tile.py sheet$K.jpg $S; date +%T
