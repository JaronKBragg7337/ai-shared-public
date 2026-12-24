# leaf sprays painted in code: python f_leafpic.py -> beech.png (two sprays side by side), shrub.png
from PIL import Image,ImageDraw,ImageFilter
import math,random
T='C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/ware_fair/'
def leaf(L,W,col,vein,r):
    im=Image.new('RGBA',(int(L)+8,int(W)+8),(*col,0)); d=ImageDraw.Draw(im); cy=(W+8)/2; up=[];dn=[]
    for i in range(31): t=i/30; w=W/2*math.sin(math.pi*t**.85)**.8*(1+.05*math.sin(t*40)); up.append((4+t*L,cy-w)); dn.append((4+t*L,cy+w))
    d.polygon(up+dn[::-1],fill=(*col,255)); lo=tuple(int(q*.80) for q in col); d.polygon([(4,cy)]+dn+[(4+L,cy)],fill=(*lo,255))
    for i in range(1,8): t=i/8.5; w=W/2*math.sin(math.pi*t**.85)**.8*.86; d.line((4+t*L,cy,4+(t+.09)*L,cy-w),fill=(*vein,170),width=2); d.line((4+t*L,cy,4+(t+.09)*L,cy+w),fill=(*vein,130),width=2)
    d.line((4,cy,4+L,cy),fill=(*vein,255),width=4); return im
def spray(w,h,cols,r,n,size,stem=(74,54,36)):
    S=Image.new('RGBA',(w,h),(*cols[0],0)); d=ImageDraw.Draw(S); P=[(w/2,h-6)]
    tw=[]                                  # the twig and its side twigs
    def twig(x,y,a,L,wd,dep):
        st=9; 
        for i in range(st):
            nx,ny=x+math.sin(a)*L/st,y-math.cos(a)*L/st; d.line((x,y,nx,ny),fill=(*stem,255),width=max(2,int(wd*(1-i/st*.6)))); x,y=nx,ny; a+=r.gauss(0,.05); tw.append((x,y,a,i/st))
            if dep and i in(1,3,5,7): twig(x,y,a+(.80 if (i//2)%2 else -.80)*r.uniform(.8,1.1),L*(.56-.05*i),wd*.6,dep-1)
    twig(w/2,h-6,0,h*.74,14,1); r.shuffle(tw)
    for k in range(n):
        x,y,a,t=tw[k%len(tw)]; s=r.uniform(.75,1.12)*size; c=r.choice(cols); c=tuple(max(0,min(255,int(q*r.uniform(.86,1.14)))) for q in c); L=leaf(s,s*.60,c,tuple(int(q*1.28) if q*1.28<255 else 255 for q in c),r); ang=90-math.degrees(a)+r.choice((-1,1))*r.uniform(28,62); L=L.rotate(ang,expand=True,resample=Image.BICUBIC); ca=math.radians(ang); cx,cy=x+math.cos(ca)*s*.5,y-math.sin(ca)*s*.5
        if cx-L.width/2<2 or cx+L.width/2>w-2 or cy-L.height/2<2 or cy+L.height/2>h-2: continue
        sh=Image.new('RGBA',L.size,(14,20,8,0)); sh.putalpha(L.split()[3].point(lambda q:int(q*.30))); S.alpha_composite(sh,(max(0,int(cx-L.width/2)+3),max(0,int(cy-L.height/2)+6))) if S.getpixel((int(min(w-1,max(0,cx))),int(min(h-1,max(0,cy)))))[3]>100 else None; S.alpha_composite(L,(int(cx-L.width/2),int(cy-L.height/2)))
    return S
r=random.Random(4); G=[(78,110,44),(92,124,50),(66,96,40),(108,134,58)]
A=Image.new('RGBA',(2048,1664),(80,110,46,0)); A.paste(spray(1024,1664,G,r,120,235),(0,0)); A.paste(spray(1024,1664,G,r,150,205),(1024,0)); A.save(T+'beech.png')
G=[(58,98,46),(72,116,52),(50,84,40)]; A=Image.new('RGBA',(2048,1664),(60,100,46,0)); A.paste(spray(1024,1664,G,r,170,170),(0,0)); A.paste(spray(1024,1664,G,r,190,150),(1024,0)); A.save(T+'shrub.png')
