#!/bin/bash
# still to do: bake again what the dry run (dry.log) says lost faces, then the drill rig with its new parts. Fallback copies of the old files: ware_ships/before
cd /c/Users/lilli/AI-Shared/agents/dello/the-mall-stock/ships; unset DRY
bash build/bl.sh s_cosmos.py cosmos-drill-rig
for f in s_ships s_space s_news s_origin s_suit s_tv; do ids=$(awk -v F="== $f" '/^== /{on=($0==F)} on&&/DBG DRY/{for(i=1;i<=NF;i++) if($i=="sum"&&$(i+1)>20) print $3}' build/dry.log); [ -n "$ids" ] && bash build/bl.sh $f.py $ids; done
