#!/bin/bash
# quick build of the whole building into work/out1, then into the site
R=C:/Users/lilli/AI-Shared/agents/dello/the-mall-outside; cd $R/build; rm -rf ../work/tmp1; mkdir -p ../work/tmp1 ../work/out1
MALL_TMP=$R/work/tmp1 MALL_OUT=$R/work/out1/ "/c/Program Files/Blender Foundation/Blender 5.1/blender" -b --python mall.py -- ${1:-fast} > ../work/build.log 2>&1
grep -E "BUILT|UNWRAP|SLIVERS|STAND|PART|YARD|PROBES|WROTE|MALL done|Error|Traceback|line [0-9]+|LIGHT out" ../work/build.log | cut -c1-260
