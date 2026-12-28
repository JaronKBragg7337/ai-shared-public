#!/bin/bash
# look.sh <id> [extra run args]  small look at the check view and the pano
[ -e C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/worlds/test/skip_$1 ] && { echo "ex skipped"; exit; }
cd C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/worlds/build; I=$1; shift
./b.sh "$I look" id=$I do=${DO:-look+pano+measure} w=${W:-1024} spp=${S:-48} "$@" | grep -vE "HIP|ball|plate|waiting"; for t in pano check; do python post.py $I show t=$t auto=0; done
