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
want=sys.argv[1:]; print(json.dumps([q for q in L if not want or any(w in q[0] for w in want)]))
