#!/bin/bash
# one job after another, so there is only ever one Blender: lines "script what [ids]" in src/queue.txt; stops at 2:20 in the night
cd "$(dirname "$0")/.."
while true; do
  h=$(date +%H%M); if [ "$h" -ge 0220 ] && [ "$h" -lt 0815 ]; then echo "time is up"; break; fi
  l=$(head -n1 src/queue.txt 2>/dev/null)
  if [ -z "$l" ]; then sleep 4; [ -f src/stop ] && break; continue; fi
  sed -i 1d src/queue.txt; set -- $l; s=$1; w=$2; shift 2; n=$(echo $s|sed 's/^i_//;s/\.py$//')
  echo "$(date +%H:%M:%S) start $l"; bash build/bl.sh $s $w "$@" > src/${w}_$n.log; echo "$(date +%H:%M:%S) end $l | $(grep BAD src/${w}_$n.log)"
done
