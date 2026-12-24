# the printed things on the park stands, drawn here (our own words and drawings). python f_prints.py outdir
import sys,math,random; from PIL import Image,ImageDraw,ImageFont,ImageFilter
OUT=sys.argv[1]+'/dr_'; F='C:/Windows/Fonts/'
def f(n,s,w=None):
    q=ImageFont.truetype(F+n,s)
    if w and 'bahn' in n: q.set_variation_by_axes([w,100])
    return q
CR=(243,230,200); TE=(20,92,88); RD=(178,44,30); DK=(34,38,40); YE=(236,178,58)
def new(w,h,c): i=Image.new('RGB',(w,h),c); return i,ImageDraw.Draw(i)
def ct(d,x,y,t,ft,c,a='mm'): d.text((x,y),t,font=ft,fill=c,anchor=a)
def frame(d,w,h,c,m=14,t=5): d.rounded_rectangle((m,m,w-m,h-m),18,outline=c,width=t)
B='bahnschrift.ttf'; P='segoeprb.ttf'
# burger menu
i,d=new(1520,336,DK); frame(d,1520,336,(196,120,60)); ct(d,52,70,'TODAY ON THE GRILL',f(B,46,700),YE,'lm')
for k,(a,b) in enumerate((('COPPER BUN','beef, cheddar, lettuce, tomato'),('GARDEN BUN','mushroom, onion, green sauce'),('LITTLE BUN','one patty, extra pickles'),('FRIES','thin, hot, sea salt'))): x=52+(k%2)*750; y=142+(k//2)*102; ct(d,x,y-6,a,f(B,54,700),CR,'lm'); ct(d,x,y+38,b,f(B,37,500),(224,214,190),'lm')
i.save(OUT+'burger.png')
# lemonade
i,d=new(1500,300,TE); frame(d,1500,300,YE); ct(d,750,120,'LEMONADE',f(B,150,700),CR); ct(d,750,232,'SQUEEZED WHILE YOU WAIT',f(B,50,500),YE)
def slice_(d,x,y,r):
    d.ellipse((x-r,y-r,x+r,y+r),fill=(238,186,44)); q=r*.90; d.ellipse((x-q,y-q,x+q,y+q),fill=(250,240,206))
    for k in range(9):
        a=k/9*math.tau; b=a+math.tau/9; m=(a+b)/2; pts=[(x+math.cos(m)*r*.10,y+math.sin(m)*r*.10)]+[(x+math.cos(a+.07+(b-a-.14)*t/6)*r*.80,y+math.sin(a+.07+(b-a-.14)*t/6)*r*.80) for t in range(7)]; d.polygon(pts,fill=(232,160,22))
for x in(150,1350): slice_(d,x,150,92)
i.save(OUT+'lemonade.png'); i,d=new(256,256,(238,186,44)); slice_(d,128,128,128); i.save(OUT+'slice.png')
# ice cream flavours
i,d=new(1500,520,CR); frame(d,1500,520,TE); ct(d,750,84,'PICK A SCOOP',f(B,84,700),TE)
for k,(n,c) in enumerate((('VANILLA',(247,232,188)),('STRAWBERRY',(238,150,168)),('MINT',(158,214,184)),('CHOCOLATE',(104,62,40)),('LEMON',(248,216,96)),('BLUEBERRY',(122,112,176)),('CARAMEL',(206,140,68)),('PISTACHIO',(172,190,110)))):
    x=200+(k%4)*366; y=225+(k//4)*170; d.ellipse((x-52,y-62,x+52,y+42),fill=c,outline=(120,90,60),width=3); d.polygon([(x-40,y+22),(x+40,y+22),(x,y+70)],fill=(204,146,78)); ct(d,x,y+92,n,f(B,34,600),DK)
i.save(OUT+'ice.png')
# pizza chalk board
i,d=new(840,900,(38,44,42)); r=random.Random(4)
for _ in range(60): x,y=r.randrange(840),r.randrange(900); d.line((x,y,x+r.randrange(60,260),y+r.randrange(-20,20)),fill=(48,55,52),width=r.randrange(8,30))
i=i.filter(ImageFilter.GaussianBlur(9)); d=ImageDraw.Draw(i); W=(232,228,214); ct(d,420,92,'From the oven',f(P,80),YE); d.line((120,160,720,152),fill=W,width=5)
for k,(a,b) in enumerate((('Margherita','tomato, basil, mozzarella'),('Mushroom','thyme and garlic oil'),('Four cheese','for cheese people'),('Garden','peppers, olives, onion'))): ct(d,70,228+k*140,a,f(P,58),W,'lm'); ct(d,70,290+k*140,b,f('segoepr.ttf',36),(176,186,176),'lm')
ct(d,420,832,'wood fire, about two minutes',f('segoepr.ttf',38),YE); i.save(OUT+'pizza.png')
# restroom figures
def person(d,x,y,s,c,skirt=0):
    d.ellipse((x-13*s,y,x+13*s,y+26*s),fill=c)
    if skirt: d.polygon([(x-14*s,y+32*s),(x+14*s,y+32*s),(x+34*s,y+98*s),(x-34*s,y+98*s)],fill=c); d.line((x-15*s,y+38*s,x-34*s,y+80*s),fill=c,width=int(9*s)); d.line((x+15*s,y+38*s,x+34*s,y+80*s),fill=c,width=int(9*s))
    else: d.rounded_rectangle((x-22*s,y+32*s,x+22*s,y+94*s),10*s,fill=c); d.rounded_rectangle((x-34*s,y+34*s,x-24*s,y+88*s),5*s,fill=c); d.rounded_rectangle((x+24*s,y+34*s,x+34*s,y+88*s),5*s,fill=c)
    for q in(-1,1): d.rounded_rectangle((x+q*11*s-8*s,y+90*s,x+q*11*s+8*s,y+160*s),6*s,fill=c)
def chair(d,x,y,s,c):
    d.ellipse((x-12*s,y,x+12*s,y+24*s),fill=c); d.line((x,y+30*s,x+3*s,y+82*s),fill=c,width=int(15*s)); d.line((x,y+52*s,x+34*s,y+52*s),fill=c,width=int(9*s)); d.line((x+2*s,y+84*s,x+40*s,y+84*s),fill=c,width=int(13*s)); d.line((x+38*s,y+84*s,x+54*s,y+132*s),fill=c,width=int(12*s)); d.line((x+50*s,y+134*s,x+68*s,y+130*s),fill=c,width=int(9*s)); d.arc((x-46*s,y+58*s,x+42*s,y+146*s),20,265,fill=c,width=int(9*s))
for n,sk in(('wc_a',1),('wc_b',0)):
    i,d=new(520,420,CR); frame(d,520,420,TE,12,8); person(d,170,96,1.45,TE,sk); chair(d,350,104,1.4,TE); i.save(OUT+n+'.png')
# first aid door notice
i,d=new(720,460,(246,246,240)); frame(d,720,460,(20,110,66)); ct(d,360,116,'COME RIGHT IN',f(B,82,700),(20,110,66)); d.line((110,180,610,180),fill=(20,110,66),width=5)
for k,t in enumerate(('Bandages and ice packs','Water and shade','A quiet place to sit')): ct(d,360,238+k*62,t,f(B,46,450),DK)
i.save(OUT+'aid.png')
# park map
S=2; i,d=new(1240*S,800*S,(196,214,160)); r=random.Random(8); Z=lambda *a:[v*S for v in a]
for _ in range(260): x,y=r.randrange(1240),r.randrange(800); q=r.randrange(5,11); d.ellipse(Z(x-q,y-q,x+q,y+q),fill=r.choice(((160,190,120),(150,182,112),(172,198,130))))
def path(p,w):
    n=len(p); Q=[]
    for k in range(n-1):
        a,b,c,e=(p[max(0,min(n-1,k+j))] for j in(-1,0,1,2))
        for t in [v/14 for v in range(14)]: Q.append(tuple(.5*((2*b[m])+(c[m]-a[m])*t+(2*a[m]-5*b[m]+4*c[m]-e[m])*t*t+(3*b[m]-a[m]-3*c[m]+e[m])*t**3) for m in(0,1)))
    Q.append(p[-1])
    for col,ww in(((206,184,140),w+8),((244,228,190),w)):
        for x,y in Q: d.ellipse(Z(x-ww/2,y-ww/2,x+ww/2,y+ww/2),fill=col)
d.ellipse(Z(520,300,800,480),fill=(108,176,196)); d.ellipse(Z(536,312,784,468),fill=(126,192,210)); d.ellipse(Z(630,372,690,406),fill=(196,214,160))
path([(620,770),(620,620),(500,540),(400,390),(470,240),(660,200),(860,250),(920,420),(820,560),(620,620)],34); path([(400,390),(250,400),(170,300)],26); path([(920,420),(1060,400),(1120,280)],26); path([(470,240),(400,130)],24); path([(860,250),(940,130)],24); path([(820,560),(1040,632)],24); path([(500,540),(300,620)],24)
def spot(n,x,y,c,t,dy=58): d.ellipse(Z(x-33,y-33,x+33,y+33),fill=c,outline=CR,width=5*S); ct(d,x*S,y*S,str(n),f(B,42*S,700),CR); ct(d,x*S,(y+dy)*S,t,f(B,40*S,700),DK)
for a in((1,150,270,RD,'Coaster'),(2,400,112,TE,'Sky wheel'),(3,940,112,RD,'Pirate ship'),(4,1110,262,TE,'Drop tower'),(5,300,628,RD,'Bumper cars'),(6,1040,640,TE,'Carousel'),(7,660,190,(190,130,30),'Food'),(8,400,392,(190,130,30),'Fountain')): spot(*a)
d.polygon(Z(620,742,600,700,640,700),fill=RD); d.ellipse(Z(596,664,644,712),fill=RD); d.ellipse(Z(610,678,630,698),fill=CR); ct(d,660*S,690*S,'You are here',f(B,42*S,700),RD,'lm'); d.rectangle(Z(0,0,1240,58),fill=TE); ct(d,620*S,30*S,'PARKWORKS MAP',f(B,38*S,700),CR); d.rectangle(Z(0,0,1239,799),outline=TE,width=10*S)
i.resize((1240,800),3).save(OUT+'map.png')
# four leaflet covers side by side
i,d=new(1000,320,CR)
for k,(c,t,u) in enumerate(((RD,'RIDES','big and small'),(TE,'FOOD','where and what'),((190,130,30),'SHOWS','music at four'),((60,84,130),'GARDEN','the quiet side'))):
    x=k*250; d.rectangle((x+3,0,x+246,320),fill=c); ct(d,x+125,60,t,f(B,56,700),CR); ct(d,x+125,112,u,f(B,28,450),CR); d.ellipse((x+65,150,x+185,270),fill=CR)
    if k==0: d.arc((x+80,165,x+170,255),180,360,fill=c,width=10); d.line((x+84,210,x+84,250),fill=c,width=8); d.line((x+166,210,x+166,250),fill=c,width=8)
    if k==1: d.polygon([(x+92,200),(x+158,200),(x+125,258)],fill=c); d.ellipse((x+95,160,x+155,215),fill=c)
    if k==2: d.line((x+140,168,x+140,235),fill=c,width=9); d.ellipse((x+108,220,x+146,250),fill=c); d.line((x+140,168,x+165,182),fill=c,width=9)
    if k==3: [d.ellipse((x+125+26*math.cos(a)-17,210+26*math.sin(a)-17,x+125+26*math.cos(a)+17,210+26*math.sin(a)+17),fill=c) for a in[q/6*math.tau for q in range(6)]]
i.save(OUT+'leaf.png')
# crew list
i,d=new(600,480,(250,248,240)); d.rectangle((0,0,600,74),fill=TE); ct(d,300,38,'CREW TODAY',f(B,48,700),CR)
for k,(a,b) in enumerate((('Main path','sweep'),('Fountain','skim leaves'),('Carousel','oil and polish'),('Planters','water'),('Lamps','check bulbs'))):
    y=120+k*72; d.line((20,y+36,580,y+36),fill=(190,186,176),width=3); d.rectangle((26,y-18,58,y+14),outline=DK,width=4); ct(d,78,y,a,f('segoepr.ttf',35),DK,'lm'); ct(d,572,y,b,f('segoepr.ttf',29),(90,90,90),'rm')
    if k<3: d.line((30,y-2,41,y+10,64,y-24),fill=(20,120,70),width=7,joint='curve')
i.save(OUT+'crew.png')
# cash screen
i,d=new(560,420,(16,70,84)); d.rectangle((0,0,560,84),fill=(10,46,58)); ct(d,280,42,'WELCOME',f(B,52,700),CR); ct(d,280,150,'Please insert',f(B,50,450),(220,240,240)); ct(d,280,206,'your card',f(B,50,450),(220,240,240)); d.rounded_rectangle((180,258,380,376),12,fill=YE); d.rectangle((180,284,380,308),fill=DK); d.rectangle((200,330,270,350),fill=CR)
i.save(OUT+'cash.png')
