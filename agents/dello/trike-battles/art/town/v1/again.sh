#!/bin/bash
# keeps a job in the line until it has had its turn (heavy.sh gives up after 13 minutes of waiting). again.sh <log> <tn.sh arguments>
L=$1; shift; cd C:/Users/lilli/AI-Shared/agents/dello/trike-battles/art/town; for i in 1 2 3 4 5 6; do ./tn.sh "$@" > $L 2>&1; grep -q "STILL BUSY" $L || break; done
