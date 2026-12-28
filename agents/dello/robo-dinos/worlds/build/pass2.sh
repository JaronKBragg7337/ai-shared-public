#!/bin/bash
# second pass, after the wide pictures
cd C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/worlds/build
while [ "$(grep -c 'wide.jpg' ../test/wides.log)" -lt 3 ]; do sleep 10; done
./final.sh hangar concrete fA+fB+fC > ../test/p2_hangar.log 2>&1
for w in snow night jungle; do ./final.sh $w "" near > ../test/p2_$w.log 2>&1; done
