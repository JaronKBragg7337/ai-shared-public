# camera spots for the warehouse, in the passage's own terms -> a list look for wlook.mjs.   python wshots.py name name ...
import sys,json,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'ware')); import w_layout as W
E=1.6
P=dict(mall=(3,8,E,0,25,2.4),corner=(0,18.6,E,0,25,2.5),door=(0,22.6,E,0,40,1.9),pas=(0,26.2,E,.3,40,1.7),wall=(-1.6,30,E,3.2,33.5,1.7),end=(0,36.5,E,0,60,2.2),
 aisle=(0,41,E,0,70,2.0),aisle2=(1.4,52,E,-1.2,75,2.2),castle=(-.4,47,E,9,47,1.5),castle2=(7.7,42.2,E,17,52,1.3),inside=(.6,47.6,E,-12,45,1.4),inside2=(-14.6,52.4,E,-3,41,1.8),ships=(.2,61.6,E,10,62.5,1.8),streets=(0,61.6,E,-10,61.5,1.9),motors=(-.5,75,E,8,78,1.6),fair=(.8,74.6,E,-9,78,1.6),
 back=(.4,66,E,-.3,84,2.6),backdoor=(0,80.5,E,-1.5,100,2.4),home=(-.6,79,E,0,42,3.0),up=(0,58,E,-3,66,8.2),office=(1.0,56,E,0,40,4.6),floor=(1.2,57.6,E,-.6,63,0),rackup=(-9,60.4,E,-15,54.4,2.2),dark=(-20,82.6,E,-6,70,1.5),
 wallL=(3,50,E,-21,58,5.0),wallR=(-9,64,E,18,60,4.6),sill=(0,81.6,E,0,86,.2),castleL=(-6.0,60,E,-20,50,2.0),
 lot=(0,85.4,E,-8,104,2.6),lot2=(0,90.2,E,-14,103,2.2),lot3=(-18,111.4,E,3,86,2.6),lot4=(1.0,110.8,E,-4,84,4.0),lot5=(-28,113.2,E,-6,96,2.2),lotfence=(3.2,125.4,E,20,150,1.2),lotfar=(-37.6,103,E,-2,88,3.4),lotmain=(8.6,94.2,E,16,120,2.2),lotb=(-9,96,E,-8,83.6,3.4),lotpath=(-1.5,99,E,-1.6,92,.3))
out=[]
for n in sys.argv[1:]: x,y,z,a,b,c=P[n]; p,q=W.world(x,y),W.world(a,b); out.append([n,round(p[0],3),round(p[1],3),z,round(q[0],3),round(q[1],3),c])
print(json.dumps(out))
