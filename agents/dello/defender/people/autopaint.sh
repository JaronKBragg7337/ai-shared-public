#!/bin/bash
# bash autopaint.sh out/log_xxx.txt ids   : paints every body as soon as the Blender log says it is built (one at a time)
cd "$(dirname "$0")"; L="$1"; todo=",$2,"; t0=$(date +%s)
while [ "$todo" != "," ] && [ $(( $(date +%s)-t0 )) -lt 1500 ]; do
 for i in ${todo//,/ }; do
  if [ -f "$L" ] && [ "$L" -nt out/_start_$3 ] && grep -aq "BUILT $i " "$L"; then sleep 1; python -u skin.py $i | cut -c1-210; todo="${todo/,$i,/,}"; elif [ -f "$L" ] && [ "$L" -nt out/_start_$3 ] && grep -aq "FAILED $i" "$L"; then echo "body failed $i"; todo="${todo/,$i,/,}"; fi
 done; sleep 3
done; echo "painted all but: $todo"
