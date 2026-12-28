#!/bin/bash
# like b.sh, but gets back in line if the queue gives up after 13 minutes
for t in 1 2 3 4 5; do O=$(C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/worlds/build/b.sh "$@"); echo "$O"; echo "$O" | grep -q "STILL BUSY" || break; done
