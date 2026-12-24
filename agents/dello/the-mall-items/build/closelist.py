import json,math
d=json.load(open('../site/mall/assets/core/mall.json')); TH=lambda k:-90+72*k
def W(th,x,y): t=math.radians(th); return round(x*math.cos(t)-y*math.sin(t),2),round(x*math.sin(t)+y*math.cos(t),2)
side=lambda k,x,y:W(TH(k)-90,x,y); corner=lambda k,x,y:W(TH(k)+36-90,x,y)
L=[]
def add(n,f,g,k,c,l,z,eye=None):
    a=g(k,*c); b=g(k,*l); L.append([n,*a,f,*b,z,eye])
S,C=side,corner
add('rail-up',1,S,0,(6.6,16.6),(5.2,15,),.75); add('rail-post',1,S,0,(5.3,15.7),(4.4,15.0),.5); add('slab-edge',0,S,0,(5.2,12.5),(5.8,15),5.1)
add('column-base',0,C,0,(3.6,16.2),(2.45,17.46),.35); add('column-top',0,C,0,(3.9,15.6),(2.45,17.46),4.6); add('column-roof',1,C,1,(1.2,16.4),(2.45,17.46),4.4)
add('bench-entry',0,C,2,(1.2,29.2),(2.9,30.5),.4); add('main-doors',0,C,2,(0,31.5),(0.6,36),1.5); add('mat',0,C,2,(0,31.8),(0,33.9),0); add('entry-ceiling',0,C,2,(0,33),(0,27),4.3); add('exit-sign',0,C,2,(0,20.5),(0,24.3),4.4)
add('crew-door',0,C,1,(0,22.6),(0,24.85),1.1); add('wall-clock',0,C,1,(-1.9,22.9),(-2.3,24.8),2.1); add('crew-bench',0,C,1,(1.4,23.0),(2.35,24.5),.4)
add('art',1,C,0,(0,21.6),(0,24.8),2.6); add('art3',1,C,3,(0,21.6),(0,24.8),2.6); add('planter-up',1,C,0,(1.0,22.4),(0,24.1),.6)
add('pier-base',0,S,1,(11,20.6),(12,22.1),.4); add('pier-band',0,S,1,(9,18.8),(8,22),4.2); add('store-frame',0,S,1,(6.6,20.7),(5.2,22),1.2); add('threshold',0,S,1,(8,20.6),(8,22.2),0)
add('world-frame',0,S,0,(1.8,20.6),(3.4,22.3),1.0); add('world-door',0,S,2,(0,17.5),(0,23),2.6); add('world-sill',0,S,0,(0,21),(0,22.6),0); add('glass-bridge',1,S,0,(0.5,19.6),(1.5,21),-.2)
add('fountain',0,S,0,(0,5.2),(0,2.8),.5); add('fountain-close',0,S,1,(0.4,4.0),(0,3.0),.45); add('fountain-top',0,S,1,(0.5,4.2),(0,0),2.0); add('floor-close',0,S,2,(2,9),(2,10.4),0); add('floor-inlay',0,S,2,(0,13),(0,15.2),0)
add('light-rings',0,S,1,(0,9),(0,1),9.6); add('roof',1,S,3,(9,18),(2,4),7.5); add('ceiling-up',1,S,1,(3,20),(9,20),4.6); add('under-walk',0,S,1,(3,17),(9,20),4.9)
add('esc-planter',0,S,1,(1.9,10.4),(1.9,12.85),.6); add('esc-side',0,S,1,(3,9.6),(3.2,12),2.4)
for n,f,x,y,lx,ly,z in(('lot-ground',0,38,-12,41,-9,.0),('lot-wide',0,34,-20,46,-10,1.6),('lot-pole',0,36.5,-14,44,-2,4),('lot-building',0,43,-14,30,-10,3)): L.append([n,x,y,f,lx,ly,z,None])
for k,n in((2,'main-street'),(4,'trail')): add(n,0,C,k,(0,37.5),(1.5,46),1.4); add(n+'-back',0,C,k,(0,43),(0,36),2.2); add(n+'-ground',0,C,k,(0,37.6),(0.4,39.4),0)
H=len(L); json.dump(L,open('cl_hall.json','w'))
P=[]; seen={}
for s in d['slots']:
    if s['s']=='hall' or s.get('tag') in('x',): continue
    key=(s['s'],s['on']); seen.setdefault(key,[]).append(s)
for(z,on),Q in seen.items():
    q=Q[len(Q)//2]; a=math.radians(q['h']+180); f=(math.sin(a),-math.cos(a)); up=1 if q['z']>=5 else 0; r=1.25 if on in('shelf','counter','plinth','table') else 2.1
    P.append(['%s-%s'%(z,on),round(q['x']+f[0]*r,2),round(q['y']+f[1]*r,2),up,q['x'],q['y'],round(q['z']-up*5.5+.12,2),None])
for z in d['zones']:
    up=1 if z['z']>2 else 0; s=d['spots'][z['id']]; h=math.radians(s[3]+0); dx,dy=math.cos(h),math.sin(h)
    P.append([z['id']+'-corner',round(s[0]+dx*4+dy*1,2),round(s[1]+dy*4-dx*1,2),up,round(s[0]+dx*12-dy*4,2),round(s[1]+dy*12+dx*4,2),.9,None])
json.dump(P,open('cl_shops.json','w')); print(H,len(P))
