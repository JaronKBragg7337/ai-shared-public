#!/bin/bash
# wl.sh <folder> <day|dusk|night> <spots...>
cd /c/Users/lilli/AI-Shared/agents/dello/the-mall-outside; F=$1; T=$2; shift 2
case $T in day) A=2026-12-23T17:00:00Z;; dusk) A=2026-12-22T22:26:00Z;; night) A=2026-12-23T01:30:00Z;; esac
python build/wshots.py "$@" > work/ws_$T.json; INFO=1 AT=$A node build/wlook.mjs work/ws_$T.json work/$F/$T 2>&1 | head -60
python - "$F/$T" "$@" <<'P'
import sys; from PIL import Image
d='work/'+sys.argv[1]; N=sys.argv[2:]; I=[Image.open(f'{d}/{n}.png').convert('RGB').resize((390,844),1) for n in N]; k=min(5,len(I)); W=Image.new('RGB',(k*396,((len(I)-1)//k+1)*850),(255,255,255))
for i,m in enumerate(I): W.paste(m,((i%k)*396,(i//k)*850))
W.save(d+'/sheet.jpg',quality=88)
P
