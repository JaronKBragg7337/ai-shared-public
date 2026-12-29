#!/bin/bash
# rg_make.sh <what>   makes one finished file of the robot yard again, into worlds/test/range_next/. what = masks json ground pad still props detail check
cd C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/worlds/build; export TAIL=40; mkdir -p ../test/range_next ../exr
case "$1" in
  masks)  python rg_text.py; python rg_board.py; python rg_mask.py; python rg_mask.py pad;;                                   # 1 min, no graphics card
  json)   python rg_layout.py; python rg_post.py json;;                                                                      # seconds; also draws test/range_map.png
  detail) python rg_detail.py ../test/range_next;;                                                                           # seconds
  ground) ./rg.sh "yard ground" rg_run.py do=ground w=4096 spp=40; python rg_post.py ground;;                                # 4 min
  pad)    ./rg.sh "yard pad" rg_run.py do=pad w=4096 spp=40; python rg_post.py pad;;                                         # 4 min
  still)  ./rg.sh "yard still 1" rg_run.py do=bake spp=48 only=hall,gear export=0; ./rg.sh "yard still 2" rg_run.py do=bake spp=48 only=yard,rock,plants;;   # 5 + 3 min, two turns in the line
  props)  ./rg.sh "yard props" rg_props.py do=bake qc=82 qo=66 qn=74;;                                                       # 1 min
  check)  ./rg.sh "yard check" rg_check.py v=me,chase,top2,hallst w=960 spp=20; python rg_post.py sheet range_check.jpg 1 c_me c_chase c_top2 c_hallst;;   # 1 min; the picture is test/range_check.jpg
  *) sed -n 2p "$0";;
esac
