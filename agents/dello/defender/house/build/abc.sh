#!/bin/bash
# three turns in line at once: look, light 1, light 2.  abc.sh <prefix> <views for the page>
D=C:/Users/lilli/AI-Shared/agents/dello/defender; cd $D/house/out; T="bash $D/house/build/turn.sh"
$T "build and look (1 min)" build "view:v4:front,porch,far,witness,lobby2" > a.log 2>&1 &
sleep 2; $T "light 1 of 2 (3 min)" bake:court,jury:sky,a,b,lamp:1:240 > b.log 2>&1 &
sleep 2; $T "light 2 of 2 (4 min)" bake:hall,front:sky,a,b,lamp:1:180 quiet env probes pics swap shots:$1:$2 > c.log 2>&1 &
wait
