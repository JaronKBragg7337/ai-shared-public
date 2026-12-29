#!/bin/bash
# second look: waking under the upper bunk, the thumper on the roof, a crate, coat and apron
cd /c/Users/lilli/AI-Shared/agents/dello/trike-battles/art/people
WAIT_=1.0 bash game.sh wk1 0 "SC.wake(.3)" -1.3 1.0 2.0 .45  wk2 - "SC.wake(.45)" -1.3 1.0 2.0 .45  wk3 - "SC.wake(.72)" -1.3 1.0 2.0 .45  wk4 - "SC.wake(1)" -1.3 1.0 2.0 .45  wk5 5 "SC.wake(.3)" -1.3 1.0 2.0 .45  wk6 - "SC.wake(.72)" -1.3 1.0 2.0 .45 \
 dr2 2 "SC.drive()" 1.2 1.3 2.2 .8  dr0 0 "SC.drive()" 1.57 1.2 2.0 .75  dr5 5 "SC.drive()" 2.4 1.7 2.2 .8 \
 ro1 1 "globalThis.OUTSIDE=1;SC.roof()" 1.2 1.6 2.8 1.0  ro2 - "" 2.6 1.9 2.8 1.0 \
 cr1 2 "globalThis.OUTSIDE=0;SC.crate(.8)" 1.2 1.1 2.0 .45  cr2 4 "SC.crate(.8)" 2.3 1.4 2.1 .45  st4 4 "SC.street(0)" .5 1.3 2.3 1.0  st2 2 "SC.street(0)" .5 1.3 2.3 1.0  st3 3 "SC.street(0)" .5 1.3 2.3 1.0 \
 > out/game2.txt 2>&1; grep -v "waiting for" out/game2.txt | tail -20; date
