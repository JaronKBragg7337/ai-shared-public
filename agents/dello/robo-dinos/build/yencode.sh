# pictures + sound -> one tall film. yencode.sh <folder in out/> <name>
D=out/$1; python - "$D" <<'P'
import sys,glob,os
D=sys.argv[1]; L=[f for o in open(D+'/order.txt').read().split(',') for f in sorted(glob.glob(D+'/'+o+'_*.jpg'))]
open(D+'/list.txt','w').write(''.join("file '%s'\nduration 0.0333333\n"%os.path.basename(f) for f in L)); print(len(L),'pictures',round(len(L)/30,1),'s')
P
F=$(command -v ffmpeg || ls /c/Users/lilli/scoop/shims/ffmpeg.exe); "$F" -y -loglevel error -f concat -safe 0 -i $D/list.txt -f s16le -ar 44100 -ac 1 -i $D/sound.pcm -r 30 -c:v libx264 -preset slow -crf ${CRF:-21} -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart shots/$2.mp4 && ls -la shots/$2.mp4 && "$F" -hide_banner -i shots/$2.mp4 -af volumedetect -vn -f null - 2>&1 | grep -E "mean_volume|max_volume|Duration"
