#!/bin/bash
D=C:/Users/lilli/AI-Shared/agents/dello/defender; T="bash $D/house/build/turn.sh"
$T "light 1 of 2 (3 min)" build bake:court,jury:sky,a,b,lamp:1:240 && $T "light 2 of 2 (4 min)" bake:hall,front:sky,a,b,lamp:1:180 quiet env probes pics swap shots:$1:$2
