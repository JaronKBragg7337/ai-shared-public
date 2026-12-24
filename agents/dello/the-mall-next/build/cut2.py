# joins version 2: the best of the first film, then the truck, then all 20 places.  python cut2.py
import glob,subprocess,os,re,sys
import numpy as np
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../looks'))
F=[]
for s,a,b in(('a',0,94),('v',40,146),('w',76,156),('b',46,146),('c',8,164)): F+=[('final/%s%04d.jpg'%(s,i),s) for i in range(a,b)]
F+=[(f.replace('\\','/'),re.search(r'_(\w+)\.jpg',f).group(1)) for f in sorted(glob.glob('cut2/m*.jpg'))]
miss=[f for f,_ in F if not os.path.exists(f)]; print(len(F),'frames',round(len(F)/30,1),'seconds','missing',len(miss))
open('cut2.txt','w').write(''.join("file '%s'\nduration 0.0333333\n"%f for f,_ in F))
E=['-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart']
inp=['ffmpeg','-y','-loglevel','error','-r','30','-f','concat','-safe','0','-i','cut2.txt','-vf','scale=out_color_matrix=bt709,format=yuv420p','-r','30','-c:v','libx264']
P=[subprocess.Popen(inp+['-preset','medium','-crf','18','-maxrate','12M','-bufsize','20M']+E+['../the-mall-2.mp4']),subprocess.Popen(inp+['-preset','medium','-b:v','2900k','-maxrate','5M','-bufsize','8M']+E+['../the-mall-2-phone.mp4'])]
def g(f):
    im=Image.open(f); im.draft('L',(270,480)); return np.asarray(im.convert('L').resize((135,240)),float)[44:200]
with ThreadPoolExecutor(6) as ex: A=list(ex.map(g,[f for f,_ in F]))
D=np.array([np.abs(b-a).mean() for a,b in zip(A,A[1:])]); out=[]
for i in range(1,len(D)-1):
    if F[i][1]==F[i+1][1]:
        near=max(D[i-1] if F[i-1][1]==F[i][1] else 0,D[i+1] if F[i+2][1]==F[i][1] else 0,2); 
        if D[i]>near*1.9 and D[i]>6: out.append((F[i+1][0],round(float(D[i]),1),round(float(near),1)))
print('jumps inside a shot:',out)
for p in P: p.wait(); print('encoded',p.returncode)
S=Image.new('RGB',(20*98,5*174))
for n in range(100): S.paste(Image.open(F[round(n*(len(F)-1)/99)][0]).resize((96,171)),((n%20)*98,(n//20)*174))
S.save('cut2_sheet.jpg',quality=92)
