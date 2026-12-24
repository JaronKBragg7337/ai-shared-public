#!/bin/bash
# bake.sh <fast|full> [only=..]   writes windows.glb + windows.webp into work/win/<mode>/
R=C:/Users/lilli/AI-Shared/agents/dello/the-mall-outside; mkdir -p $R/work/win/$1 $R/work/win/tmp_$1; cd $R/build && WIN_TMP=$R/work/win/tmp_$1 WIN_OUT=$R/work/win/$1/ "/c/Program Files/Blender Foundation/Blender 5.1/blender" -b --python mall_windows.py -- $1 "$2" > ../work/win/$1.log 2>&1; grep -E "Error|line [0-9]|SHAPES|SEEN|PHOTO|SHEET|ROOMS|WROTE|WIN done" ../work/win/$1.log | tail -24
