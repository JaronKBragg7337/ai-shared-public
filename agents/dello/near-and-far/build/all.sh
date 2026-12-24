# everything from the seated people to the small files
bash bl.sh set.py | grep -E "SET|Error|line "; for w in ${WHO:-nora miles}; do bash bl.sh hair.py $w | grep -E "HAIR|Error|line "; done; python skin.py > /dev/null; for w in ${WHO:-nora miles}; do bash bl.sh export.py $w | grep -E "FILE|CUFF|LIPS|Error|line "; done
bash bl.sh bake.py ${BAKE:-room 512 people 768} | grep -E "JOIN|LIGHT|FILLED|PEOPLE|Error|line " | cut -c1-130; [ -z "$NOROOM" ] && python pack_set.py | grep -E "light|bin"; python pack_people.py | grep -E "hair|bin"
