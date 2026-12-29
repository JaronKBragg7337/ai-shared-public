#!/bin/bash
# pictures from the real game page (Dello's server on 8807). page.sh <desk|phone> <log> step step ...  -> art/town/test/page/
cd C:/Users/lilli/AI-Shared/agents/dello/trike-battles; Z=$1; L=$2; shift; shift; for i in 1 2 3 4; do OUT=art/town/test/page/ bash C:/Users/lilli/AI-Shared/agents/dello/defender/build/heavy.sh "town: the page" node build/look.mjs $Z practice "$@" > $L 2>&1; grep -q "STILL BUSY" $L || break; done
