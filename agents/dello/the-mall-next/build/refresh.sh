#!/bin/bash
# after new things arrive for level 3: take them, make the downloads light, put them on shelves, stamp the credits, write the pages. About half a minute, no graphics.
#   bash build/refresh.sh [join]      join = also join the floor again after a bake
cd "$(dirname "$0")/.."; export PYTHONIOENCODING=utf8 MSYS_NO_PATHCONV=1
[ "$1" = join ] && python build/addfloor.py 3 | tail -1
python build/takel3.py | tail -1 | cut -c1-300
# slim every download that was just taken fresh (a slimmed one is newer than the helper's file, a fresh copy has the same time)
I=$(python -c "
import json,os
S='../the-mall-l3/items/site/mall/get/%s.glb'
print(' '.join(q['id'] for q in json.load(open('stock/l3.json',encoding='utf8')) if q.get('share') and os.path.exists(S%q['id']) and abs(os.path.getmtime(S%q['id'])-os.path.getmtime('site/mall/get/%s.glb'%q['id']))<1.5))"); [ -n "$I" ] && python build/lean.py $I | head -1
python build/stocking.py | tail -1 | cut -c1-300; python build/ware.py | grep -E "OVERLAP|placed|NO ROOM|no model|KB|streets"; python build/stamp.py | tail -1; node build/pages.mjs | tail -1
