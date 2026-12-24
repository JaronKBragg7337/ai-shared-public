#!/bin/bash
# wait until the hour given (HHMM, tonight), then one full round on the side; never starts between 03:10 and noon (the news needs the machine):  bash after.sh 2321 "what" step step ...
D=C:/Users/lilli/AI-Shared/agents/dello/defender; cd $D; H=$1; W="$2"; shift 2
while n=$((10#$(date +%H%M))); [ $n -ge 1200 ] && [ $n -lt $H ]; do sleep 20; done
while true; do n=$((10#$(date +%H%M))); [ $n -ge 310 ] && [ $n -lt 1200 ] && { echo "TOO LATE, not started"; exit 1; }; bash $D/build/heavy.sh "house: $W" bash house/build/round.sh "$@"; r=$?; [ $r = 75 ] || exit $r; done
