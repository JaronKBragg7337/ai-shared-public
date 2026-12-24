#!/bin/bash
# several steps under one lock. one.sh "bake args|" "shots|" ; steps are separated by words: bake ... -- pics -- shot ...
cd "$(dirname "$0")"; BL="/c/Program Files/Blender Foundation/Blender 5.1/blender"; F="BUILT|SAVED|UNWRAP|WROTE|BAKED|PROBES|light.json|Error|error|Traceback|line [0-9]+|BUSY"
for s in "$@"; do set -- $s; case $1 in
 street) "$BL" -b --factory-startup --python street.py 2>&1 | grep -E "$F" | grep -v HIP;;
 unwrap|bake) "$BL" -b --factory-startup --python bake.py -- "$@" 2>&1 | grep -E "$F" | grep -v HIP;;
 pics) "$BL" -b --factory-startup --python quiet.py -- ../out/lm 2>&1 | grep -c QUIET; python lightpics.py ${2:-80} | tail -${3:-1}; cp ../stage/* ../../site/lab/the-defender-3d/a/canal/ && echo SWAPPED;;
 brk) BREAK="$2" node shot.mjs broken.png "$3";;
 put) L=../../site/lab/the-defender-3d/js; python cutwest.py $L/house.js ../out/house_all.js all && cp ../out/house_all.js $L/house.js && cp ../out/canal.work.js $L/canal.js && echo PUT;;
 real) node real.mjs ${2:-new} 2>&1 | grep -v '^\[\[' | cut -c1-260;;
 shot) shift; a=(); for v in "$@"; do n=$(echo "$v" | sed 's/^v=//;s/[&=,.]/_/g'); a+=("$n.png" "$v"); done; node shot.mjs "${a[@]}";;
esac; done
