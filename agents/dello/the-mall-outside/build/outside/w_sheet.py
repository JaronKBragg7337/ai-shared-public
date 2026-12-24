# lays the photographs of the shop rooms out on one sheet and grows the colours past every edge, so a light shape that is a hair bigger than the fine one shows no gap
#   python w_sheet.py <folder with shots.json> <out folder>      env WIN_SHEET=4096x2048
import sys,json,os,numpy as np; from PIL import Image
T,O=sys.argv[1:3]; J=json.load(open(T+'/shots.json')); RC=J['rects']; W,H=[int(v) for v in os.environ.get('WIN_SHEET','4096x2048').split('x')]; G=3
def grow(a):
    """push and pull: every empty dot takes the colour of the nearest full ones"""
    c=a[...,:3]*a[...,3:]; w=a[...,3:].copy(); P=[(c,w)]
    while min(c.shape[:2])>1:
        h,k=c.shape[0]//2*2,c.shape[1]//2*2; h=max(h,2); k=max(k,2); f=lambda q:(q[:h:2,:k:2]+q[1:h:2,:k:2]+q[:h:2,1:k:2]+q[1:h:2,1:k:2])/4; c,w=f(c),f(w); P.append((c,w))
    s=P[-1][0]/np.maximum(P[-1][1],1e-6)
    for c,w in P[-2::-1]: y=np.minimum(np.arange(c.shape[0])//2,s.shape[0]-1); x=np.minimum(np.arange(c.shape[1])//2,s.shape[1]-1); u=s[y][:,x]; v=np.clip(w*1.0,0,1); s=np.where(w>1e-3,c/np.maximum(w,1e-6),u); s=s*np.minimum(1,v*3)+u*(1-np.minimum(1,v*3))
    return s
def place(sc):
    x=y=h=0; out=[]
    for r in sorted(RC,key=lambda r:-round(r['px'][1]*sc)):
        w,q=round(r['px'][0]*sc)+2*G,round(r['px'][1]*sc)+2*G
        if x+w>W: x=0; y+=h; h=0
        if y+q>H or w>W: return None
        out.append((r,x,y,w,q)); x+=w; h=max(h,q)
    return out
sc=1.6; B=[[0,0,0,0]]*32
while not(L:=place(sc)): sc*=.985
S=np.zeros((H,W,3),np.float32); R=[None]*32
for r,x,y,w,h in L:
    im=Image.open(T+'/'+r['f']); a=np.asarray(im).astype(np.float32); a/=65535. if a.max()>255 else 255.
    s=grow(a); q=np.stack([np.asarray(Image.fromarray(s[...,k].astype(np.float32)).resize((w-2*G,h-2*G),Image.LANCZOS)) for k in range(3)],2); q=np.pad(q,((G,G),(G,G),(0,0)),'edge'); S[y:y+h,x:x+w]=q
    b=r['box']; ux=(w-2*G)/W/(b[2]-b[0]); vy=(h-2*G)/H/(b[3]-b[1]); R[r['shop']*4+r['lay']]=[round(v,6) for v in(ux,(x+G)/W-b[0]*ux,vy,1-(y+h-G)/H-b[1]*vy)]      # u = x*ux+.., v from the bottom
    B[r['shop']*4+r['lay']]=[round(v,5) for v in((x+1.5)/W,1-(y+h-1.5)/H,(x+w-1.5)/W,1-(y+1.5)/H)]
Image.fromarray((np.clip(S,0,1)*255+.5).astype(np.uint8)).save(O+'/windows.webp',quality=int(os.environ.get('WIN_Q','84')),method=6)
json.dump(dict(eye=[[round(v,3) for v in e] for e in J['eye']],glass=J['glass'],r=[q or [0,0,0,0] for q in R],b=B),open(O+'/windows.json','w'),separators=(',',':')); print('SHEET scale',round(sc,3),os.path.getsize(O+'/windows.webp')//1024,'KB used',round(sum(w*h for _,_,_,w,h in L)/W/H,2))
