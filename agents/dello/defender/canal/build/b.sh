#!/bin/bash
# b.sh "what" script.py args...   one Blender job, short output
cd "$(dirname "$0")"; W="$1"; shift; bash ../../build/heavy.sh "canal: $W" "/c/Program Files/Blender Foundation/Blender 5.1/blender" -b --factory-startup --python "$1" -- "${@:2}" 2>&1 | grep -E "BUILT|SAVED|UNWRAP|SLIVERS|WROTE|BAKED|PROBES|light.json|QUIET|Error|error|Traceback|line [0-9]+|waiting|BUSY|PROP"
