#!/bin/bash
# all the light again, one turn in the line after the other
cd C:/Users/lilli/AI-Shared/agents/dello/trike-battles/art/town; export TAIL=80; S=${1:-64}
[ "$2" = novis ] || ./again.sh test/vis.log "vis" bake.py b=all size=1024 spp=12 visonly=1
n=1; for g in hardware,store,diner,bank garage,clinic,hotel,power feed,cinema,press,shop mill,depot,saw,water o_street,o_rail,o_rock,plants; do ./again.sh test/bake$n.log "bake $n" bake.py b=$g spp=$S; n=$((n+1)); done
echo done > test/chain.done
