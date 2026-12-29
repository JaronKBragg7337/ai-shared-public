#!/bin/bash
# make.sh <what>   makes one part of the town again. Finished files land in next/, hand.sh puts them where the game reads them.
#   signs masks json | ground pad | bake1 bake2 bake3 bake4 (one turn in the line each) or: bake <names,with,commas> [samples] | export | fit | check [views] | hand
cd C:/Users/lilli/AI-Shared/agents/dello/trike-battles/art/town; export TAIL=80; S=${SPP:-96}
case "$1" in
  signs)  python signs.py;;                      # letters, posters, labels -> exr/signs.png
  masks)  python gmask.py; python gmask.py pad;; # streets, tracks, dust -> exr/g_*.png, 3 min, no graphics card
  json)   python layout.py; python check_json.py;;  # town.json and its check; pictures test/map.png, test/rooms.png
  ground) ./tn.sh "ground" gshot.py do=ground w=4096 spp=${SPP:-48}; python gpost.py ground;;
  pad)    ./tn.sh "pad" gshot.py do=pad w=4096 spp=${SPP:-48}; python gpost.py pad;;
  vis)    ./tn.sh "vis" bake.py b=all size=1024 spp=12 visonly=1;;   # which faces lie in the dark; then every picture must be baked again
  bake1)  ./tn.sh "bake 1" bake.py b=hardware,store,diner,bank spp=$S;;
  bake2)  ./tn.sh "bake 2" bake.py b=garage,clinic,hotel,power spp=$S;;
  bake3)  ./tn.sh "bake 3" bake.py b=feed,cinema,press,shop spp=$S;;
  bake4)  ./tn.sh "bake 4" bake.py b=mill,depot,saw,water spp=$S;;
  bake5)  ./tn.sh "bake 5" bake.py b=o_street,o_rail,o_rock,plants spp=$S;;
  bake)   ./tn.sh "bake $2" bake.py b=$2 spp=${3:-$S};;
  export) ./tn.sh "export" export.py; python fit.py;;
  fit)    python fit.py;;
  check)  ./tn.sh "check" check.py v=${2:-over,main,sq,foot} w=1000; python sheet.py check.jpg 2 $(for v in $(echo ${2:-over,main,sq,foot} | tr ',:' ' _'); do echo c_$v; done);;
  hand)   O=../../site/lab/trike-battles/a/town; mkdir -p $O; python layout.py; for f in ground.jpg ground_s.jpg pad.jpg pad_s.jpg slab.png town.glb town_s.glb detail_rock.jpg detail_town.jpg; do [ -f next/$f ] && cp next/$f $O/$f; done; ls -la $O;;
  *) sed -n 2,4p "$0";;
esac
