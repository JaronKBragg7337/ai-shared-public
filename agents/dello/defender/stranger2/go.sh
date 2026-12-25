#!/bin/bash
cd C:/Users/lilli/AI-Shared/agents/dello/defender/stranger2; rm -f cmd/quit
for i in 1 2 3 4 5 6; do bash C:/Users/lilli/AI-Shared/agents/dello/defender/build/heavy.sh "dello-stranger2: $1" node play.mjs ${2:-290}; c=$?; [ $c = 75 ] || exit $c; echo "busy, again"; sleep 5; done; exit 75
