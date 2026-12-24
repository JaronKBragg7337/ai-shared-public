# python mouths.py out.png '{"open":.8,"wide":.25}' [ids]   : every mouth in one picture, to be sure no lip or tooth goes astray
import sys,json,os; import prev,numpy as np; from PIL import Image,ImageDraw; from cast import CAST
prev.VW['mo']=(.18,.0,.30,.16); r=[]; out,face=sys.argv[1],json.loads(sys.argv[2]); ids=sys.argv[3].split(',') if len(sys.argv)>3 else list(CAST)
for i in ids:
    if os.path.getmtime(prev.HERE+'out/%s.npz'%i)>os.path.getmtime(prev.HERE+'out/%s_sheet.png'%i): print('not painted yet',i)
    m=Image.fromarray((prev.draw(i,'mo',230,230,face=face)*255).astype('u1')); ImageDraw.Draw(m).text((4,4),i,fill=(0,0,0)); r.append(np.asarray(m))
while len(r)%9: r.append(np.zeros((230,230,3),'u1'))
Image.fromarray(np.vstack([np.hstack(r[k:k+9]) for k in range(0,len(r),9)])).save(out)
