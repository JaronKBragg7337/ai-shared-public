# everything printed that hangs or stands in the shops across Main Street: menus, posters, sheet music, book covers. drawn by us, baked into the window picture later
#   python w_cards.py <out.png> <out.json>
import sys,json,random,math; from PIL import Image,ImageDraw,ImageFont,ImageFilter
S=2048; im=Image.new('RGB',(S,S),(120,110,95)); D=ImageDraw.Draw(im); R=random.Random(4); C={}; F='C:/Windows/Fonts/'; pen=[4,4,0]
def ft(n,s): return ImageFont.truetype(F+{'serif':'georgiab.ttf','slab':'rockb.ttf','sans':'arialbd.ttf','hand':'segoescb.ttf','thin':'georgia.ttf','big':'impact.ttf','it':'georgiai.ttf'}[n],s)
def card(n,w,h,bg):
    if pen[0]+w+4>S: pen[0]=4; pen[1]+=pen[2]+6; pen[2]=0
    x,y=pen[0],pen[1]; assert y+h<S,(n,y,h); pen[0]+=w+6; pen[2]=max(pen[2],h); C[n]=[x/S,1-(y+h)/S,(x+w)/S,1-y/S]; q=Image.new('RGB',(w,h),bg); return q,ImageDraw.Draw(q),lambda:im.paste(q,(x,y))
def mid(d,w,y,t,f,c): d.text((w/2,y),t,font=f,fill=c,anchor='mm')
def chalk(n,w,h,title,rows,tc=(240,214,150)):
    q,d,ok=card(n,w,h,(34,38,36)); [d.line([(R.random()*w,R.random()*h),(R.random()*w,R.random()*h)],fill=(41,45,43),width=9) for _ in range(30)]; f=max(14,int(h*.058)); mid(d,w,h*.12,title,ft('hand',int(h*.115)),tc); d.line([(w*.2,h*.21),(w*.8,h*.21)],fill=(200,200,190),width=2)
    for i,(a,b) in enumerate(rows): y=h*(.30+i*.66/len(rows)); d.text((w*.09,y),a,font=ft('hand',f),fill=(232,230,222),anchor='lm'); d.text((w*.91,y),b,font=ft('hand',f),fill=(240,190,150),anchor='rm')
    d.rectangle([0,0,w-1,h-1],outline=(96,62,34),width=7); ok()
chalk('bakery',420,520,'Baked today',[('Country loaf','6.50'),('Cinnamon roll','3.25'),('Cherry pie','14'),('Croissant','2.75'),('Hot cider','2.50'),('Stollen','12')])
chalk('soup',300,380,'Warm up',[('Tomato soup','5'),('Chili','6.50'),('Cocoa','3')])
q,d,ok=card('menu',900,300,(250,246,234)); d.rectangle([0,0,899,56],fill=(176,24,28)); mid(d,900,28,'DINER   ·   OPEN 6 TO 10   ·   BREAKFAST ALL DAY',ft('big',34),(255,250,238))
for c,(t,L) in enumerate((('EGGS',('Two eggs, toast  5.95','Ham omelet  8.50','Pancakes  6.75')),('GRILL',('Cheeseburger  8.95','Patty melt  9.25','BLT  7.50')),('SWEET',('Apple pie  4.50','Milkshake  5.25','Bottomless coffee  2')))): d.text((30+c*295,78),t,font=ft('big',34),fill=(176,24,28)); [d.text((30+c*295,130+i*48),s,font=ft('sans',22),fill=(40,36,34)) for i,s in enumerate(L)]
ok()
for n,seed in(('music1',1),('music2',2)):
    q,d,ok=card(n,240,310,(248,244,232)); mid(d,240,24,('Winter Song','First Steps')[seed-1],ft('serif',18),(40,36,30)); r=random.Random(seed)
    for s in range(6):
        y=52+s*42; [d.line([(16,y+k*5),(224,y+k*5)],fill=(70,66,60),width=1) for k in range(5)]
        for k in range(11): X=30+k*17.5; Y=y+r.choice(range(-2,24)); d.ellipse([X-4,Y-3,X+4,Y+3],fill=(20,18,16)); d.line([(X+4,Y),(X+4,Y-17)],fill=(20,18,16),width=2)
    ok()
q,d,ok=card('lessons',300,400,(28,52,84)); mid(d,300,60,'PIANO',ft('slab',62),(246,236,214)); mid(d,300,118,'LESSONS',ft('slab',46),(246,236,214)); [d.rectangle([22+i*32,170,52+i*32,300],fill=(246,240,226),outline=(40,40,40)) for i in range(8)]; [d.rectangle([44+i*32,170,62+i*32,248],fill=(18,18,20)) for i in(0,1,3,4,5)]; mid(d,300,336,'All ages. First one free.',ft('it',23),(246,214,140)); mid(d,300,368,'Ask inside',ft('it',20),(230,226,214)); ok()
q,d,ok=card('recital',260,350,(236,222,196)); mid(d,260,50,'Christmas',ft('serif',40),(150,30,30)); mid(d,260,92,'Recital',ft('serif',40),(150,30,30)); d.polygon([(130,120),(75,240),(185,240)],fill=(34,84,54)); d.rectangle([122,240,138,262],fill=(90,60,34)); [d.ellipse([130+x-5,y-5,130+x+5,y+5],fill=c) for x,y,c in((0,140,(230,180,60)),(-14,175,(190,40,40)),(16,190,(230,180,60)),(-26,220,(230,230,220)),(22,226,(190,40,40)))]; mid(d,260,292,'December 23, 7 PM',ft('sans',21),(60,50,40)); mid(d,260,320,'Everyone welcome',ft('it',20),(60,50,40)); ok()
q,d,ok=card('barber',280,400,(244,238,224)); d.rectangle([10,10,269,389],outline=(30,50,90),width=5); mid(d,280,56,'BARBER',ft('slab',46),(30,50,90)); [ (d.text((30,110+i*50),a,font=ft('slab',24),fill=(50,40,36)),d.text((250,110+i*50),b,font=ft('slab',24),fill=(170,30,30),anchor='ra')) for i,(a,b) in enumerate((('Haircut','18'),('Kids','12'),('Beard trim','10'),('Hot shave','20'),('The works','35')))]; ok()
q,d,ok=card('shoes',330,330,(96,30,26)); mid(d,330,70,'SOLES',ft('slab',68),(246,226,180)); mid(d,330,140,'& HEELS',ft('slab',50),(246,226,180)); mid(d,330,214,'while you wait',ft('it',34),(246,226,180)); mid(d,330,280,'Skates sharpened  6',ft('sans',25),(246,226,180)); ok()
for n,t,p,c in(('sale1','SNOW SHOVELS','19.99',(214,38,24)),('sale2','ICE MELT','8.99',(22,84,160)),('sale3','SLEDS','34.99',(214,38,24))): q,d,ok=card(n,300,190,(252,244,120)); d.rectangle([0,0,299,60],fill=c); mid(d,300,30,t,ft('big',38),(255,255,250)); mid(d,300,122,'$'+p,ft('big',92),(20,20,20)); ok()
q,d,ok=card('open',300,130,(24,24,26)); mid(d,300,65,'OPEN',ft('big',104),(255,90,60)); ok()
q,d,ok=card('flowers',260,340,(238,232,216)); mid(d,260,44,'Poinsettias',ft('serif',34),(160,28,36)); mid(d,260,84,'9.50',ft('serif',40),(40,70,44))
for a in range(16): x,y=130+70*math.cos(a/16*math.tau),215+70*math.sin(a/16*math.tau); d.line([(130,215),(x,y)],fill=(196,28,36) if a%2 else (34,96,48),width=26)
[d.ellipse([130+x-5,215+y-5,130+x+6,215+y+6],fill=(236,196,60)) for x,y in((0,0),(-12,4),(10,-9),(-5,-13),(12,8),(2,13),(-14,-6))]; ok()
# book covers: ours, no real titles
T=[('The Long','Winter Road',(24,58,92),(240,226,190)),('A House','of Clocks',(120,34,30),(244,214,140)),('Birds','of Indiana',(222,206,166),(40,70,52)),('Letters','from Mars',(26,28,36),(232,120,50)),('The Baker\'s','Table',(214,160,70),(80,36,20)),('Small','Engines',(60,84,70),(238,230,206)),('Night','Trains',(30,26,54),(230,200,110)),('Apple','County',(168,44,38),(246,238,220)),('Owl','and the Moon',(20,60,74),(240,236,214)),('Paper','Boats',(232,226,210),(36,92,130)),('How Snow','Works',(170,200,222),(24,48,84)),('The Clock','Maker',(86,60,40),(238,212,150))]
for i,(a,b,bg,fg) in enumerate(T):
    q,d,ok=card('book%d'%i,190,270,bg); d.rectangle([9,9,180,260],outline=fg,width=2); f=30 if max(len(a),len(b))<8 else 24 if max(len(a),len(b))<12 else 20; mid(d,190,48,a,ft('serif',f),fg); mid(d,190,84,b,ft('serif',f),fg); k=i%6; cx,cy=95,172
    if k==0: [d.line([(cx-60+j*10,232),(cx-8+j*1.4,130)],fill=fg,width=2) for j in range(13)]; d.ellipse([cx+20,112,cx+46,138],fill=fg)
    if k==1: d.ellipse([cx-46,cy-46,cx+46,cy+46],outline=fg,width=6); d.line([(cx,cy),(cx,cy-32)],fill=fg,width=5); d.line([(cx,cy),(cx+22,cy+10)],fill=fg,width=5)
    if k==2: d.polygon([(cx-50,cy+20),(cx,cy-20),(cx+50,cy-34),(cx+16,cy+24),(cx-14,cy+36)],fill=fg)
    if k==3: d.ellipse([cx-44,cy-40,cx+44,cy+48],fill=fg); d.arc([cx-70,cy-20,cx+70,cy+30],0,360,fill=fg,width=4)
    if k==4: d.polygon([(cx-56,cy+44),(cx-30,cy-10),(cx,cy-46),(cx+30,cy-10),(cx+56,cy+44)],fill=fg)
    if k==5: [d.rectangle([cx-50+j*22,cy-30+(j%3)*12,cx-34+j*22,cy+50],fill=fg) for j in range(5)]
    mid(d,190,246,('M. Ellery','J. Tolliver','R. Okafor','S. Lindqvist','T. Amaya','P. Granger')[i%6],ft('thin',15),fg); ok()
# four small pictures for walls
for n,sky,g1,g2 in(('art1',(150,186,214),(70,104,76),(214,200,150)),('art2',(236,180,120),(92,64,76),(60,44,60)),('art3',(206,214,222),(236,238,242),(120,140,160)),('art4',(190,206,190),(96,120,70),(60,88,58))):
    q,d,ok=card(n,280,210,sky); d.polygon([(0,130),(70,84),(130,120),(200,70),(280,118),(280,210),(0,210)],fill=g2); d.polygon([(0,160),(100,136),(280,168),(280,210),(0,210)],fill=g1); [d.line([(x,176),(x,176-R.uniform(24,52))],fill=(50,44,40),width=3) for x in(40,66,220,244)]; q2=q.filter(ImageFilter.GaussianBlur(1.2)); q.paste(q2); d.rectangle([0,0,279,209],outline=(60,40,24),width=9); ok()
im.save(sys.argv[1]); json.dump(C,open(sys.argv[2],'w')); print('cards',len(C),'lowest',pen[1]+pen[2])
