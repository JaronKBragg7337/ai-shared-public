#!/bin/bash
# the wide ground pictures, after every world is in place
cd C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/worlds/build
while ! grep -q "ground.jpg" ../test/final_cliffs.log; do sleep 10; done
for w in plain shore snow; do ./b2.sh "$w wide" id=$w do=fW | grep -E "SHOT|rror|DONE"; python post.py $w encode; done
