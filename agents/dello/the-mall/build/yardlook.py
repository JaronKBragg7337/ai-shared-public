# yard spots in local metres (x right, y away from the mall, heading: 90 = away from the mall) as arguments for wlook.mjs
import math,sys
a=math.radians(72);c,s=math.cos(a),math.sin(a);o=[]
for q in sys.argv[1:]:
    n,v=q.split(':');x,y,h,p=map(float,v.split(','));o.append('%s:%.2f,%.2f,%.4f,%.3f'%(n,x*c-y*s,x*s+y*c,math.radians(h+72),p/57.3))
print(' '.join(o))
