#!/bin/bash
# the pieces that were smeared a little, baked again with the fixed shelf.py. Runs in the shared queue, one after the other. bash build/smear.sh
cd "$(dirname "$0")"; ST=/c/Users/lilli/AI-Shared/agents/dello/the-mall-stock; B="/c/Program Files/Blender Foundation/Blender 5.1/blender"; T=C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/smear; mkdir -p $T; export MSYS_NO_PATHCONV=1 MALL_TMP=$T
go(){ local d=$1 s=$2; shift 2; (cd $d && PYTHONPATH="$(cygpath -m "$PWD")" bash $ST/slot.sh blender "$B" -b --python-use-system-env --python $s -- "$@" > $T/$s.log 2>&1); echo "$s $* : $(grep -cE '^SHELF' $T/$s.log) made"; grep -E "Error|FAILED" $T/$s.log | head -4 | cut -c1-240; }
go "$PWD" r_court.py make pool-balls air-hockey-table
go "$PWD" w_space.py space-moon-globe space-jupiter-globe space-callisto-globe
go $ST/castle/build w_kingdom.py kingdom-banner
go $ST/castle/build c3_rooms.py kingdom-shield
go $ST/inside/build i_seam.py make seam-scoreboard
go $ST/inside/build i_print.py make printed-dome printed-door-arch printed-ribbon-fence printed-stairs printed-vault printed-window-wall
go $ST/streets/build s_10.py town-planter
go $ST/ships/build s_news.py news-mug
date +%H:%M
