#!/bin/bash
# start.sh "what": truncate the log, launch the browser through the gate, wait until ready
cd C:/Users/lilli/AI-Shared/agents/dello/defender/stranger; cat out.txt >> all.txt; : > out.txt; cp n.txt k.txt
(bash ../build/heavy.sh "dello-stranger: $1" node drv.mjs ${2:-230} > gate.txt 2>&1 &)
for i in $(seq 1 190); do grep -q READY out.txt && break; sleep 3; done; cat gate.txt out.txt; date +%T
