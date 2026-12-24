U=https://heartbeatobservatory.com/mall
visit(){ ENG=chrome timeout 100 node run.mjs v_$1 $U/$1/ txt:200 ui s:front in:go wait:1500 s:0 txt:300 look:-130:0 s:1 look:260:0 s:2 look:-130:0 joy:0:-50:1500 s:3 joy:0:-50:1500 s:4 url > v_$1.log 2>&1; }
for g in "$@"; do for s in $(echo $g|tr , ' '); do visit $s & done; wait; done
