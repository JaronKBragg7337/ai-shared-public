# join the Blender hair preview frames into one strip: python join_prev.py <ID> [prefix]
import sys, os
from PIL import Image
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); ID = sys.argv[1]; pre = sys.argv[2] if len(sys.argv) > 2 else "hair_prev_"
fs = [os.path.join(HERE, "assets", ID, "%s%s.png" % (pre, v)) for v in ("front", "q34", "side", "back")]
ims = [Image.open(f).convert("RGB") for f in fs if os.path.exists(f)]
o = Image.new("RGB", (sum(i.width for i in ims), ims[0].height)); x = 0
for i in ims: o.paste(i, (x, 0)); x += i.width
o.save(os.path.join(HERE, "assets", ID, pre.rstrip("_") + ".png")); print("joined", len(ims))
