# a contact sheet of finished looks:  python sheet.py <tag> ids...
import sys,glob,os; from PIL import Image,ImageDraw
tag=sys.argv[1]; F=[]
for id in sys.argv[2:]: F+=['../site/mall/assets/thumb/%s.webp'%id]+sorted(glob.glob('../looks/%s_*.jpg'%id))
n=min(3,len(F)); R=640; S=Image.new('RGB',(n*R,((len(F)-1)//n+1)*(R+20)),(38,36,32)); d=ImageDraw.Draw(S)
for i,f in enumerate(F): im=Image.open(f).convert('RGB'); im.thumbnail((R,R),Image.LANCZOS); S.paste(im,(i%n*R,i//n*(R+20))); d.text((i%n*R+6,i//n*(R+20)+R+4),os.path.basename(f),fill=(240,240,230))
S.save('../looks/run_%s.jpg'%tag,quality=90)
