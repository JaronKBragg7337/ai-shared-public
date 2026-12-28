#!/bin/bash
# final.sh <id> <detail kind> [parts, default "fA fB fC"]   full size in separate turns so others can get in between
cd C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/worlds/build; I=$1; K=$2; P=${3:-fA+fB fC}
for p in $P; do ./b2.sh "$I $p" id=$I do=$p | grep -E "SHOT|STATE|NEAR|DONE|rror|line|NOTE|STILL|NOT NOW" | grep -vE "HIP|ball|plate"; done
python post.py $I encode; [ -n "$K" ] && python detail.py $K ../../site/lab/robo-dino-look/assets/worlds/$I/detail.jpg
[ -f ../../site/lab/robo-dino-look/assets/worlds/$I/near.glb ] && bash C:/Users/lilli/AI-Shared/agents/dello/defender/build/heavy.sh "worlds: $I near check" "C:/Program Files/Blender Foundation/Blender 5.1/blender.exe" -b --factory-startup --python C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/worlds/build/nearcheck.py -- id=$I 2>&1 | grep -E "NOTE|rror" | grep -v HIP
for a in 205 160 25 300; do python post.py $I mock az=$a n=$a; done; python post.py $I mock az=235 dist=20 z=10 look=1.5 n=hi; python post.py $I mock az=190 dist=15 z=0.5 look=3 n=lo
python sheet.py ../test/m_$I.jpg 800 2 ../test/mock_${I}_205.jpg ../test/mock_${I}_160.jpg ../test/mock_${I}_25.jpg ../test/mock_${I}_300.jpg ../test/mock_${I}_hi.jpg ../test/mock_${I}_lo.jpg
