#!/bin/bash
# four phone pictures side by side, 844 high: four.sh out prefix a b c d
cd C:/Users/lilli/AI-Shared/agents/dello/defender/house/out; o=$1; p=$2; shift 2; L=(); for v in "$@"; do L+=("${p}_$v.png"); done; python ../build/join.py $o.png "${L[@]}"; python -c "
from PIL import Image; i=Image.open('$o.png').convert('RGB'); i.resize((i.width*1100//i.height,1100),Image.LANCZOS).save('$o.png')"
