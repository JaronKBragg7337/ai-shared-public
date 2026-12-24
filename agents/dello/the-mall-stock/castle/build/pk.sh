bash pe.sh c4_people.py peep "$@" | grep -v "INFO\|CUT\|PARTS\|TALL\|HIPEW"; cd $TEMP/claude/s/317588541935/scratchpad/ware_castle/look; python -c "
import sys
from PIL import Image
W=sys.argv[1:]; S=Image.new('RGB',(len(W)*560,1120))
for k,w in enumerate(W): S.paste(Image.open('raw_%s_1.jpg'%w),(k*560,0)); S.paste(Image.open('raw_%s_0.jpg'%w),(k*560,560))
S.save('close.jpg',quality=92)" "$@"
