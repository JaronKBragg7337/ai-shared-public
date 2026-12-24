import json,math
J=json.load(open('site/mall/assets/core/mall.json')); S=[]
for i,e in enumerate(J['esc'][:2]):
    (ax,ay),(bx,by)=e['a'],e['b']; L=math.hypot(bx-ax,by-ay); d=((bx-ax)/L,(by-ay)/L); r=(d[1],-d[0])
    p=lambda t,s,z:(ax+d[0]*t+r[0]*s,ay+d[1]*t+r[1]*s,z)
    for n,a,b in((f'esc{i}_foot',p(-2.9,1.0,1.5),p(-1.0,.1,.6)),(f'esc{i}_near',p(-1.6,1.75-2.42*i,1.2),p(-1.05,.67-1.34*i,.6)),(f'esc{i}_top',p(L+2.9,-1.0,7.0),p(L+1.0,-.1,6.0))): S.append([n,*[round(q,2) for q in a+b]])
S.append(['rail_up',14.6,2,7.1,10,8,5.9]); S.append(['rail_up2',0,18.6,7.1,4,12,5.6]); S.append(['hall',0,-14,1.6,0,10,3])
json.dump(S,open('work/small.json','w'))
from PIL import Image
im=[Image.open(f'ref/{n}.jpg') for n in('227a','258a','242a','244d','314b','315d')]; W=Image.new('RGB',(sum(int(q.width*600/q.height)+6 for q in im),600)); x=0
for q in im: q=q.resize((int(q.width*600/q.height),600)); W.paste(q,(x,0)); x+=q.width+6
W.save('work/refs.jpg')
