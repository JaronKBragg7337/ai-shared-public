#!/bin/bash
# q.sh "what" steps...   waits its turn, tries again when the line is long
cd "$(dirname "$0")"; W="$1"; shift; for i in 1 2 3 4; do bash ../../build/heavy.sh "canal: $W" bash one.sh "$@"; r=$?; [ $r = 75 ] || break; done; date; exit $r
