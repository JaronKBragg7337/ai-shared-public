# Outlines used both by the picture script (n_art.py) and the model script (n_items.py). Plain Python, metres.
import math
def interp(xs,ys,x):
    if x<=xs[0]: return ys[0]
    if x>=xs[-1]: return ys[-1]
    i=next(k for k in range(len(xs)-1) if xs[k+1]>=x); h=xs[i+1]-xs[i]; t=(x-xs[i])/h; d=lambda k:(ys[min(k+1,len(ys)-1)]-ys[max(k-1,0)])/(xs[min(k+1,len(xs)-1)]-xs[max(k-1,0)]); a,b=d(i)*h,d(i+1)*h
    return (2*t**3-3*t*t+1)*ys[i]+(t**3-2*t*t+t)*a+(-2*t**3+3*t*t)*ys[i+1]+(t**3-t*t)*b
def ss(a,b,x): t=max(0,min(1,(x-a)/(b-a))); return t*t*(3-2*t)
def saddle_xy(t,s):
    """where a point of the seat is, from above. t: 0 nose .. 1 back, s: -1..1 across"""
    w=interp([0,.03,.08,.2,.38,.54,.68,.80,.89,.95,1],[.0140,.0188,.0212,.0228,.0262,.0345,.0490,.0655,.0722,.0705,.0590],t); y=-.131+.262*t+.0135*(1-ss(0,.14,t))*abs(s)**2.2-.026*ss(.62,1,t)*abs(s)**2.2; return s*w,y
def saddle_edge(off=0,nt=60,ns=16):
    """the seat's outline going round; off<0 is inside it"""
    P=[saddle_xy(0,-1+2*i/ns) for i in range(ns)]+[saddle_xy(i/nt,1) for i in range(nt)]+[saddle_xy(1,1-2*i/ns) for i in range(ns)]+[saddle_xy(1-i/nt,-1) for i in range(nt)]; n=len(P)
    if not off: return P
    o=[]
    for i in range(n): a,b=P[i-2],P[(i+2)%n]; dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy); o.append((P[i][0]+dy/L*off,P[i][1]-dx/L*off))
    return o
