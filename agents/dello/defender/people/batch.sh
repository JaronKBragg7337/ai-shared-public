#!/bin/bash
# bash batch.sh "judge,clerk bailiff,guard"  : several batches, bodies through the queue, pictures after each. Log in out/batch.log
cd "$(dirname "$0")"; for b in $1; do for t in 1 2 3; do bash run.sh "$b" > out/_r.txt; cat out/_r.txt; grep -q "exit 75" out/_r.txt || break; done; python skin.py "$b" | cut -c1-230; done
