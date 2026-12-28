import sys; from PIL import Image
o=sys.argv[1]; w=int(sys.argv[2]); n=int(sys.argv[3]); I=[Image.open(p).convert('RGB') for p in sys.argv[4:]]; I=[i.resize((w,round(i.height*w/i.width)),1) for i in I]; rows=[I[k:k+n] for k in range(0,len(I),n)]; H=[max(i.height for i in r) for r in rows]; S=Image.new('RGB',(w*n,sum(H))); y=0
for r,h in zip(rows,H):
    for k,i in enumerate(r): S.paste(i,(k*w,y))
    y+=h
S.save(o,quality=88)
