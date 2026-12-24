import json,math
I=json.load(open('site/mall/assets/core/mall.json')); 
def loc(s,x,y):
    c,k=math.cos(s[4]),math.sin(s[4]); dx,dy=x-s[0],y-s[1]; return dx*c+dy*k,-dx*k+dy*c
seen={}
for r in I['bays']:
    h=math.radians(r['h']); c,s=math.cos(h),math.sin(h)
    for i in range(int(r['w']/.2)):
        for j in range(int(r['d']/.2)):
            u=-r['w']/2+.1+i*.2; v=-r['d']/2+.1+j*.2; x=r['x']+u*c-v*s; y=r['y']+u*s+v*c
            for n,q in enumerate(I['solid']):
                a,b=loc(q,x,y)
                if abs(a)<q[2] and abs(b)<q[3] and q[5]<r['z']+1.8 and q[6]>r['z']+.05:
                    k=(r['s'],r['w'],r['d'],n); e=seen.setdefault(k,[9,-9,9,-9]); e[0]=min(e[0],u);e[1]=max(e[1],u);e[2]=min(e[2],v);e[3]=max(e[3],v)
A=math.radians(162)
for k,e in seen.items():
    q=I['solid'][k[3]]; c,s=math.cos(A),math.sin(A)
    print(k,[round(v,2) for v in e],'solid',q,'ware frame',round(q[0]*s-q[1]*c,2) ,round(q[0]*c+q[1]*s,2))
