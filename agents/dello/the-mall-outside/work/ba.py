# before/after sheets at iPhone size (each picture 390x844): before on top, after underneath
import sys; from PIL import Image,ImageDraw,ImageFont
AF=sys.argv[1]; F=lambda s:ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',s); G=10; H=54; LB=34
def sheet(n,title,L):   # L: (time, spot, caption)
    W=len(L)*(390+G)+G; S=Image.new('RGB',(W,H+2*(LB+844)+G*2),(24,22,20)); d=ImageDraw.Draw(S); d.text((G,10),title,font=F(26),fill=(245,236,220))
    for r,(w,fo) in enumerate((('Before','before'),('After',AF))):
        y=H+r*(LB+844+G)
        for i,(t,s,c) in enumerate(L):
            x=G+i*(390+G); p=Image.open(f'work/{fo}/{t}/k_{s}.png').convert('RGB').resize((390,844),Image.LANCZOS); S.paste(p,(x,y+LB)); d.text((x+2,y+5),f'{w}  -  {c}',font=F(17),fill=(255,205,120) if r else (190,190,190))
    S.save(f'outside-before-after-{n}.jpg',quality=88); print(n,S.size)
lot=[('lot_start','where you start, looking at the doors'),('lot_stop','the way out, just past the doors'),('lot_left','to the left'),('lot_end','where the lot ends'),('lot_look','looking back at the mall')]
tr=[('trail_start','where you start, looking at the doors'),('trail_gate','the start of the path'),('trail_path','along the path'),('trail_end','where the walk ends'),('trail_side','to the side'),('trail_back','looking back at the mall')]
for i,t in enumerate(('day','dusk','night')): sheet(1+i,f'The Lot, {t}',[(t,s,c) for s,c in lot]); sheet(4+i,f'The Trail, {t}',[(t,s,c) for s,c in tr])
sheet(7,'Main Street end, day, dusk and night',[('day','main_door','day, out of the doors'),('day','main_left','day, to the left'),('dusk','main_door','dusk, out of the doors'),('dusk','main_right','dusk, to the right'),('night','main_door','night, out of the doors'),('night','main_left','night, to the left')])
sheet(8,'Behind Summit Motors, day, dusk and night',[('day','yard_out','day, out of the back'),('day','yard_far','day, across the yard'),('dusk','yard_out','dusk, out of the back'),('night','yard_out','night, out of the back'),('night','yard_back','night, looking back')])
sheet(9,'Small things',[('day','esc0_foot','moving stairs, handrail end'),('day','esc0_near','the same, closer'),('day','rail_a','wooden handrail upstairs'),('day','rail_b','the same, from inside'),('day','foot_lot','beside the lot doors'),('day','foot_lot2','foot of the outside columns')])
