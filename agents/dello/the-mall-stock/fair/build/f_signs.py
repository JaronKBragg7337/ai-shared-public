# painted pictures for the rides (plain Python): python f_signs.py
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import random,math
T='C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/ware_fair/'; F='C:/Windows/Fonts/'; f=lambda n,s:ImageFont.truetype(F+n,s)
CR=(247,232,200);GO=(222,174,84);TE=(24,84,92);NI=(18,40,66);RE=(168,44,40)
def frame(d,w,h,c=GO): d.rounded_rectangle((8,8,w-9,h-9),22,outline=c,width=7); d.rounded_rectangle((22,22,w-23,h-23),14,outline=c,width=2)
def centre(d,t,y,ft,c,w): b=d.textbbox((0,0),t,font=ft); d.text(((w-b[2]+b[0])/2-b[0],y),t,font=ft,fill=c)
def star(d,x,y,r,c,n=8,k=.32): d.polygon([(x+math.sin(i*math.pi/n)*(r if i%2==0 else r*k),y-math.cos(i*math.pi/n)*(r if i%2==0 else r*k)) for i in range(2*n)],fill=c)
W,H=768,224; S=Image.new('RGB',(W,H*4))
p=Image.new('RGB',(W,H),RE); d=ImageDraw.Draw(p); frame(d,W,H); centre(d,'CONSTELLATION',36,f('georgiab.ttf',74),CR,W); centre(d,'C A R O U S E L',128,f('georgiab.ttf',48),GO,W); star(d,62,154,24,GO); star(d,W-62,154,24,GO); S.paste(p,(0,0))
C=[[(120,150),(210,96),(300,120),(380,70),(470,110),(560,64),(650,120)],[(150,70),(240,140),(330,150),(420,110),(430,60),(560,150),(640,90)],[(130,110),(230,60),(320,110),(250,160),(450,70),(560,110),(640,160)]]
L=[[(0,1),(1,2),(2,3),(3,4),(4,5),(5,6)],[(0,1),(1,2),(2,3),(3,4),(3,5),(5,6)],[(0,1),(1,2),(2,3),(3,0),(2,4),(4,5),(5,6)]]
for i in range(3):
    r=random.Random(i+3); p=Image.new('RGB',(W,H),(NI,TE,NI)[i]); d=ImageDraw.Draw(p)
    for _ in range(90): x,y=r.randrange(30,W-30),r.randrange(28,H-28); q=r.choice((1,1,2)); d.ellipse((x-q,y-q,x+q,y+q),fill=(214,222,214))
    for a,b in L[i]: d.line((*C[i][a],*C[i][b]),fill=GO,width=3)
    for j,(x,y) in enumerate(C[i]): star(d,x,y,20 if j%3==0 else 14,CR)
    frame(d,W,H); S.paste(p,(0,H*(i+1)))
S.save(T+'sg_carousel.png')
N=Image.new('RGB',(768,512),(20,20,22)); COL=[(168,44,40),(216,160,48),(36,110,112),(168,44,40),(216,160,48),(36,110,112)]
for i in range(6):
    p=Image.new('RGB',(256,256),COL[i]); d=ImageDraw.Draw(p); d.ellipse((10,10,246,246),fill=(24,24,28)); d.ellipse((18,18,238,238),fill=CR); d.ellipse((30,30,226,226),outline=(24,24,28),width=4); t=str(i+1); g=f('georgiab.ttf',150); b=d.textbbox((0,0),t,font=g); d.text((128-(b[0]+b[2])/2,128-(b[1]+b[3])/2),t,font=g,fill=(24,24,28)); N.paste(p,(i%3*256,i//3*256))
N.save(T+'sg_num.png')
G=Image.new('RGB',(1024,512),(150,40,30)); d=ImageDraw.Draw(G); d.rectangle((0,0,1024,256),fill=(214,198,160)); centre(d,'LAST  STOP  GAS',52,f('impact.ttf',132),(140,34,26),1024); d.rectangle((0,256,410,512),fill=(222,210,178)); d.rectangle((30,280,380,350),fill=(28,30,32)); d.text((52,284),'0 0 0.0 0',font=f('consolab.ttf',56),fill=(228,226,210)); d.rectangle((30,364,380,420),fill=(28,30,32)); d.text((52,364),'0 0.0',font=f('consolab.ttf',50),fill=(228,226,210)); d.text((110,430),'REGULAR',font=f('impact.ttf',52),fill=(140,34,26)); d.ellipse((520,260,1016,508),fill=(222,210,178)); d.ellipse((540,270,996,498),fill=(150,36,28)); b=d.textbbox((0,0),'GAS',font=f('impact.ttf',140)); d.text((768-(b[0]+b[2])/2,384-(b[1]+b[3])/2),'GAS',font=f('impact.ttf',140),fill=(240,228,196))
r=random.Random(7)
for _ in range(900): x,y=r.randrange(1024),r.randrange(512); q=r.choice((1,2,2,4,7)); d.ellipse((x-q,y-q*.7,x+q,y+q*.7),fill=(96+r.randrange(30),62,40))
G.filter(ImageFilter.GaussianBlur(.7)).save(T+'sg_gas.png')
B=Image.new('RGB',(1024,512),(200,170,120)); L=[('A',(168,40,36)),('N',(36,96,150)),('T',(214,150,40)),('P',(44,120,70)),('star',(168,40,36)),('tree',(44,120,70)),('bell',(214,150,40)),('S',(36,96,150))]; r=random.Random(9)
for i,(t,c) in enumerate(L):
    p=Image.new('RGB',(256,256),(214,184,136)); d=ImageDraw.Draw(p)
    for y in range(0,256,3): q=r.randrange(-10,8); d.line((0,y,256,y+r.randrange(-3,3)),fill=(214+q,184+q,136+q),width=2)
    d.rounded_rectangle((14,14,242,242),20,outline=c,width=12)
    if t=='star': star(d,128,132,86,c,5,.42)
    elif t=='tree': [d.polygon([(128,40+k*42),(128-46-k*14,104+k*44),(128+46+k*14,104+k*44)],fill=c) for k in range(3)]; d.rectangle((116,190,140,218),fill=(110,70,40))
    elif t=='bell': d.pieslice((72,52,184,170),180,360,fill=c); d.rectangle((72,110,184,168),fill=c); d.rounded_rectangle((54,160,202,184),10,fill=c); d.ellipse((112,176,144,208),fill=c); d.ellipse((116,38,140,62),fill=c)
    else: g=f('georgiab.ttf',178); b=d.textbbox((0,0),t,font=g); d.text((128-(b[0]+b[2])/2,128-(b[1]+b[3])/2),t,font=g,fill=c)
    B.paste(p,(i%4*256,i//4*256))
B.save(T+'sg_blocks.png')
D=Image.new('RGB',(512,512),(238,196,168)); d=ImageDraw.Draw(D)      # the doll's face, flat, front view
for s in(1,-1):
    x=256+s*84; d.ellipse((x-25,214,x+25,276),fill=(38,26,22)); d.ellipse((x-13,224,x+5,244),fill=(250,250,250)); d.arc((x-34,196,x+34,270),200,340,fill=(38,26,22),width=7); d.ellipse((256+s*142-38,290,256+s*142+38,346),fill=(234,150,136))
d.arc((196,258,316,356),25,155,fill=(150,50,46),width=9); d.ellipse((246,284,266,300),fill=(222,160,136)); D.filter(ImageFilter.GaussianBlur(2)).save(T+'doll_face.png')
def band(col,dk,ch,w=1024,h=1024):
    p=Image.new('RGB',(w,h),col); d=ImageDraw.Draw(p); d.rectangle((0,int(h*.42),w,int(h*.62)),fill=(244,244,238)); g=f('ariblk.ttf',150); 
    for x in range(128,w,256): b=d.textbbox((0,0),ch,font=g); d.text((x-(b[0]+b[2])/2,h*.52-(b[1]+b[3])/2),ch,font=g,fill=dk)
    for y in(.12,.42,.62,.88):
        for x in range(0,w,16): d.line((x,h*y+5,x+9,h*y+5),fill=tuple(int(q*.6) for q in col),width=3)
    return p
band((240,122,43),(168,72,26),'A').save(T+'bk_a.png'); band((31,155,214),(20,96,138),'B').save(T+'bk_b.png')
m=Image.new('RGB',(1024,196),(24,40,56)); d=ImageDraw.Draw(m); d.rounded_rectangle((8,8,1015,187),16,outline=(240,190,80),width=6); g=f('impact.ttf',112); b=d.textbbox((0,0),'METEOR CHASE',font=g); d.text((560-(b[0]+b[2])/2,82-(b[1]+b[3])/2),'METEOR CHASE',font=g,fill=(255,211,82)); g=f('arialbd.ttf',26); t='CHAIN LIFT   9 METRE DROP'; b=d.textbbox((0,0),t,font=g); d.text((560-b[2]/2,150),t,font=g,fill=(200,220,232))
for k in range(26): q=k/26; d.ellipse((30+q*120-14*q,40+q*66-14*q,30+q*120+14*q,40+q*66+14*q),fill=(int(90+160*q),int(50+120*q),int(40+20*q)))
star(d,152,108,34,(255,226,130),8,.5); m.save(T+'sg_meteor.png')
s=Image.new('RGB',(1024,196),(139,52,35)); d=ImageDraw.Draw(s); d.rectangle((10,10,1013,185),outline=(255,241,185),width=6); g=f('impact.ttf',92); t='F E R R Y   M A R K E T'; b=d.textbbox((0,0),t,font=g); d.text((512-(b[0]+b[2])/2,76-(b[1]+b[3])/2),t,font=g,fill=(255,241,185)); g=f('arialbd.ttf',30); t='1 2   /   A R R I V A L S'; b=d.textbbox((0,0),t,font=g); d.text((512-b[2]/2,138),t,font=g,fill=(255,241,185)); s.save(T+'sg_market.png')
