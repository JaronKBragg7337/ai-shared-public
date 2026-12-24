#!/bin/bash
# wait for a turn as long as it takes, then run round.sh steps:  bash turn.sh "what" step step ...
D=C:/Users/lilli/AI-Shared/agents/dello/defender; cd $D; W="$1"; shift
while true; do bash $D/build/heavy.sh "house: $W" bash house/build/round.sh "$@"; r=$?; [ $r = 75 ] || exit $r; done
