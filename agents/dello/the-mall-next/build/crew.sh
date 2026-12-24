# build crew one after another: bash crew.sh a,b,c
export MALL_TMP="C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/mall_people"; cd /c/Users/lilli/AI-Shared/agents/dello/the-mall/build
for n in ${1//,/ }; do "/c/Program Files/Blender Foundation/Blender 5.1/blender" -b --python people.py -- only=$n > $MALL_TMP/b_$n.log 2>&1; grep -E "PERSON|PAINT|Traceback|Error:|no face|eyes:|line [0-9]+, in" $MALL_TMP/b_$n.log | grep -v HIP; done
