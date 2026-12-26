# joins the film of the third floor.  python cut_l3.py [folder]     writes the-mall-3.mp4 (sharp) and the-mall-3-phone.mp4 (small), and a sheet to look at
import glob,subprocess,os,sys
import numpy as np
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../looks')); D0=sys.argv[1] if len(sys.argv)>1 else 'film_l3'
F=[(f.replace('\\','/'),s) for s in 'udcvmn' for f in sorted(glob.glob(D0+'/'+s+'[0-9]*.jpg'))]; F=[(f,s) for f,s in F if not(s=='u' and int(f[-8:-4])>90) and not(s=='m' and int(f[-8:-4])<28) and not f.endswith('n0000.jpg')]  # a title over a shop sign, and one frame before the shop was there
print(len(F),'frames',round(len(F)/30,1),'seconds',{s:sum(q==s for _,q in F) for s in 'udcvmn'})
open('cut3.txt','w').write(''.join("file '%s'\nduration 0.0333333\n"%f for f,_ in F))
E=['-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart']
inp=['ffmpeg','-y','-loglevel','error','-r','30','-f','concat','-safe','0','-i','cut3.txt','-vf','scale=out_color_matrix=bt709,format=yuv420p','-r','30','-c:v','libx264']
P=[subprocess.Popen(inp+['-preset','medium','-crf','18','-maxrate','12M','-bufsize','20M']+E+['../the-mall-3.mp4']),subprocess.Popen(inp+['-preset','medium','-b:v','3600k','-maxrate','6M','-bufsize','9M']+E+['../the-mall-3-phone.mp4'])]
def g(f): im=Image.open(f); im.draft('L',(270,480)); return np.asarray(im.convert('L').resize((135,240)),float)[44:200]
with ThreadPoolExecutor(6) as ex: A=list(ex.map(g,[f for f,_ in F]))
D=[np.abs(b-a).mean() for a,b in zip(A,A[1:])]; out=[]
for i in range(1,len(D)-1):
    if F[i][1]==F[i+1][1]:
        near=max(D[i-1] if F[i-1][1]==F[i][1] else 0,D[i+1] if F[i+2][1]==F[i][1] else 0,2)
        if D[i]>near*1.9 and D[i]>6: out.append((F[i+1][0],round(float(D[i]),1),round(float(near),1)))
print('jumps inside a shot:',out)
for p in P: p.wait(); print('encoded',p.returncode)
S=Image.new('RGB',(12*152,5*268))
for n in range(60): S.paste(Image.open(F[round(n*(len(F)-1)/59)][0]).resize((150,266)),((n%12)*152,(n//12)*268))
S.save('cut3_sheet.jpg',quality=90)
for f in('../the-mall-3.mp4','../the-mall-3-phone.mp4'): print(f,round(os.path.getsize(f)/1048576,1),'MB')
