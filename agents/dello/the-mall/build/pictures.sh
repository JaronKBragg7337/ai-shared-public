#!/bin/bash
# after the last bake: share pictures for the upper shops and the front page, and the small far-away pictures of everything on shelves. bash build/pictures.sh ids...
cd "$(dirname "$0")/.."; export MSYS_NO_PATHCONV=1 PYTHONIOENCODING=utf8; Q="bash C:/Users/lilli/AI-Shared/agents/dello/defender/build/heavy.sh"
(cd build && $Q "dello: share pictures" timeout 170 node ogs.mjs "$@" 2>&1 | grep -v "waiting for" | tail -2) & sleep 1
$Q "dello: far pictures" timeout 120 node build/far.mjs http://127.0.0.1:8789 2>&1 | grep -v "waiting for" | tail -1
$Q "dello: far pictures 2" timeout 120 node build/far.mjs http://127.0.0.1:8789 ware 2>&1 | grep -v "waiting for" | tail -1; wait
python -c "
from PIL import Image
for n in ('far','far2'): Image.open('build/shots_tmp/%s.png'%n).save('site/mall/assets/%s.webp'%n,quality=86,alpha_quality=90,method=6)
print('far pictures saved')"
