#!/bin/bash
cd /c/Users/lilli/AI-Shared/agents/dello/trike-battles/art/people
bash game.sh drive_a 0 "SC.drive()" 0.9 1.5 2.3 .85  drive_b - "" 1.57 1.3 2.2 .85  drive_c - "" 2.6 2.0 2.4 .8 \
 sleep_a 5 "SC.sleep()" -1.5 1.3 1.9 .15  wake_a - "SC.wake(.35)" -1.3 1.3 2.0 .4  wake_b - "SC.wake(1)" -1.2 1.0 2.0 .4 \
 ladder_a 4 "SC.ladder(4.2)" 1.57 1.2 2.6 1.0  ladder_b - "SC.ladder(4.2)" 3.6 1.4 2.6 1.0 \
 roof_a 1 "SC.roof()" 1.3 1.5 2.6 1.0  roof_b - "" 2.7 1.8 2.8 1.0 \
 crate_a 3 "SC.crate(.9)" 1.4 1.1 2.0 .45  crate_b - "" 2.4 1.4 2.1 .45 \
 door_a 2 "SC.door(.75)" 1.5 1.3 2.3 .95  door_b - "" 2.7 1.6 2.4 .95 \
 pack1 0 "SC.street(8)" 1.7 1.3 2.3 1.0  pack3 1 "SC.street(30)" 2.5 1.5 2.4 1.0  pack3s - "" 1.57 1.3 2.4 1.0  pack2 5 "SC.street(16)" 2.5 1.5 2.4 1.0 \
 wrench_a 2 "SC.swing(.33)" .6 1.3 2.4 1.1  wrench_b - "SC.swing(.5)" .6 1.3 2.4 1.0  wrench_c - "" 1.57 1.3 2.4 1.0 \
 run_a 5 "SC.street(0);SC.go('KeyW');SC.go('ShiftLeft')" 1.57 1.2 3.0 .9 \
 > out/game.txt 2>&1; grep -v "waiting for" out/game.txt | tail -20; date
