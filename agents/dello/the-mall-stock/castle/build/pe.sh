export MALL_TMP="C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/ware_castle"
s=$1; shift; "/c/Program Files/Blender Foundation/Blender 5.1/blender" -b --python $s -- "$@" 2>&1 | grep -E "^INFO|PARTS|TALL|CUT|SHELF|TOOK|FAILED|Error|line [0-9]+, in|^NOTE|^-- " | grep -v "INFO:" | cut -c1-1000
