#!/bin/bash
# every scene of the film, one at a time:  bash build/all.sh tall all [quality] [scene scene …]
cd "$(dirname "$0")"; SH=$1; WH=$2; Q=$3; shift 3; S="$@"; [ -z "$S" ] && S="open street giants burn grow lights lost chase trap home square yours end"
for n in $S; do case $n in open|square|yours|end) f=city;; street|grow) f=street_shot;; giants|burn) f=grove;; *) f=desert;; esac
  TAIL=3 bash look.sh $f $n $SH $WH $Q | grep -vE "HIPEW|^T "; echo "   $(date +%H:%M:%S)  $(nvidia-smi --query-gpu=temperature.gpu,power.draw --format=csv,noheader)"; sleep 4; done
