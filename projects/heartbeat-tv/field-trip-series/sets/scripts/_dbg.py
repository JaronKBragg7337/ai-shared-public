import sys,os; sys.path.insert(0, r"C:\Users\lilli\AI-Shared\projects\heartbeat-tv\field-trip-series\sets\scripts")
import truck as T, common as C
C.reset(); c=T.CFG["A"]; T.mats(c); P,roof,xr,hw=T.stepvan(c)
b=C.bpy.data.objects["Body"]; me=b.data
import collections
cnt=collections.Counter()
for p in me.polygons:
    n=p.normal; cnt[(round(n.x,1),round(n.y,1),round(n.z,1))]+=1
print(sorted(cnt.items(), key=lambda kv:-kv[1])[:20])
print("faces",len(me.polygons),"mats",[m.name for m in me.materials])
for p in me.polygons:
    if abs(p.normal.x-0.91)<0.05 and abs(p.normal.z-0.41)<0.06: print("WS face", p.center, p.area)
