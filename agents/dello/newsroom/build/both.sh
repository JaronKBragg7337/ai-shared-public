cd /c/Users/lilli/AI-Shared/agents/dello/newsroom; B="/c/Program Files/Blender Foundation/Blender 5.1/blender.exe"
for w in "$@"; do (timeout 200 "$B" -b --python build/build_joe.py -- $w > out/$w.log 2>&1; grep -E "DONE|NO TARGET|Error|line [0-9]" out/$w.log | grep -v HIPEW; python build/skin.py $w > /dev/null) & done; wait; python build/pack.py | grep -E "dat|TOTAL"
