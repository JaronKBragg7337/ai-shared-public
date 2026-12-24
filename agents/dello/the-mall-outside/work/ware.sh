#!/bin/bash
# ware.sh <plan|fast|full> [parts]   plan = no light, only shapes and lists
R=C:/Users/lilli/AI-Shared/agents/dello/the-mall-outside; cd $R/build; O=$R/work/w_$1; rm -rf $R/work/wt_$1; mkdir -p $R/work/wt_$1 $O
A=$1; [ $1 = plan ] && A="fast nobake"; [ $1 = full ] && A=final
MALL_ONLY=$2 MALL_TMP=$R/work/wt_$1 MALL_OUT=$O/ "/c/Program Files/Blender Foundation/Blender 5.1/blender" -b --python mall.py -- $A > ../work/ware_$1.log 2>&1
grep -E "BUILT|UNWRAP|SLIVERS|STAND|PART|YARD|PROBES|WROTE|BAKED|MALL done|Error|Traceback|line [0-9]+|LIGHT" ../work/ware_$1.log | cut -c1-260
