# camera spots for looking at the outside, written in the terms of each door or side.  python oshots.py > oshots.json
import math,json,sys
TH=lambda k:-90+72*k
def fr(a):
    c,s=math.cos(math.radians(a-90)),math.sin(math.radians(a-90)); return lambda x,y:(x*c-y*s,x*s+y*c)
corner=lambda k:fr(TH(k)+36); side=lambda k:fr(TH(k)); L=[]
def shot(n,f,a,b,za=1.6,zb=1.5): p,q=f(*a),f(*b); L.append([n,round(p[0],2),round(p[1],2),za,round(q[0],2),round(q[1],2),zb])
A=corner(0); S=side(1); T=corner(4); M=corner(2)
shot('lot_door',A,(0,37.2),(0,60)); shot('lot_in',A,(0,30),(0,60)); shot('lot_stop',A,(0,44),(-6,60)); shot('lot_left',A,(1,44),(-22,52)); shot('lot_right',A,(-1,44),(22,52)); shot('lot_back',A,(-3,44.3),(0,34),1.6,3.2)
shot('yard_out',S,(0,37),(0,60)); shot('yard_far',S,(-4,57),(12,80)); shot('yard_side',S,(11.6,57.8),(-24,54)); shot('yard_back',S,(8,57.5),(-2,34),1.6,2.6)
shot('trail_door',T,(0,37.2),(0,60)); shot('trail_gate',T,(0,43),(1,56)); shot('trail_path',T,(1.2,52),(3.4,66)); shot('trail_back',T,(3,60),(0,38),1.6,2.2); shot('trail_side',T,(1,46),(-14,58)); shot('trail_end',T,(1.5,66),(-2,84))
shot('main_door',M,(0,37.2),(0,60)); shot('main_stop',M,(2,44),(-8,58),1.6,2.4); shot('main_left',M,(4,43.5),(-26,54),1.6,2.2); shot('main_right',M,(-4,43.5),(26,54),1.6,2.2)
shot('lot_start',A,(0,40.7),(0,31)); shot('trail_start',T,(0,40.7),(0,31)); shot('lot_mid',A,(0,60),(12,78)); shot('lot_end',A,(4,77.5),(-8,100),1.6,2.2); shot('lot_heap',A,(-12,76),(-23,72)); shot('lot_look',A,(1,78),(0,36),1.6,3.2); shot('trail_clear',T,(1,69),(2,90)); shot('main_start',M,(0,40.7),(0,31))
shot('hedge_door',M,(5.2,43.2),(8.6,39.2),1.6,.6); shot('hedge_near',M,(6.6,40.4),(8.6,40.6),1.6,.5); shot('hedge_road',A,(6,84.2),(12,87.2),1.6,.5); shot('hedge_lot',A,(3,80),(-8,100),1.6,1.2); shot('hedge_long',A,(20,83.2),(-16,87.4),1.6,.6); shot('pot',M,(3.0,43.6),(5.6,40.6),1.6,1.1); shot('pine',T,(1.2,55.5),(-5,58),1.6,2.2)
shot('ms_door',M,(0,38.6),(0,58),1.6,1.6); shot('ms_gate',M,(0.4,43),(-3,58),1.6,1.5); shot('ms_cross',M,(0,50.5),(3,58.4),1.6,1.7); shot('ms_walkR',M,(4,57.1),(26,57.9),1.67,1.4); shot('ms_walkL',M,(-4,57.1),(-30,57.7),1.67,1.4); shot('ms_endR',M,(24,52),(31,51.4),1.6,1.0); shot('ms_endL',M,(-26,50),(-34,52),1.6,1.1); shot('ms_near',M,(6,46.1),(27,45.4),1.6,1.1); shot('ms_back',M,(-3,57),(1,36),1.67,2.6); shot('ms_up',M,(14,53),(-10,58.4),1.6,2.4)
shot('seam_r',M,(8,57.0),(12,57.4),1.6,.0); shot('seam_l',M,(-8.2,51),(-12,50),1.6,.0); shot('seam_n',M,(8,46.3),(12,46.1),1.6,.0)
[shot('win_'+n,M,(x+d,55.9),(x,58.4),1.6,1.45) for n,x,d in(('barber',-30,.8),('books',-22.5,-.8),('hardware',-14,.8),('bakery',-6.5,0),('piano',3.2,-.6),('diner',10,0),('flowers',18.6,-.6),('shoes',26,-.5))]; shot('win_street',M,(-1,50.5),(-4,58.4),1.6,1.6); shot('win_along',M,(-10.4,57.0),(-4,58.9),1.67,1.4)
want=sys.argv[1:]; print(json.dumps([q for q in L if not want or any(w in q[0] for w in want)]))
