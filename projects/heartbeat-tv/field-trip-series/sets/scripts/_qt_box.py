import sys,os; sys.path.insert(0, r"C:\Users\lilli\AI-Shared\projects\heartbeat-tv\field-trip-series\sets\scripts")
import box as B, common as C
st, sv = os.environ["ST"], os.environ["SV"]
C.reset(); s=C.bpy.context.scene; s.render.resolution_x, s.render.resolution_y = 500, 625
B.studio(dark=(sv!="closed")); B.build_box(st, sv)
H=B.STYLES[st]["H"]
if sv=="open": C.camera((0.55,-3.3,1.05),(0,0,0.62),lens=42)
else: C.camera((1.7,-3.5,1.35),(0,0,H*0.48),lens=40)
C.render("test_box_%s_%s"%(st,sv), samples=48)
