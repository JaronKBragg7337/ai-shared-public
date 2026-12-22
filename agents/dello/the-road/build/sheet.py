import json;from PIL import Image,ImageDraw,ImageFont
j=json.load(open('shots_tmp/list.json'));I=[Image.open(f).convert('RGB') for f in j['files']]
if I:
    w,h=I[0].size;c=min(j['cols'],len(I));k=min(1,1900/(w*c));W,H=int(w*k),int(h*k);r=-(-len(I)//c);S=Image.new('RGB',(W*c,H*r));d=ImageDraw.Draw(S);f=ImageFont.truetype('arialbd.ttf',18)
    for i,m in enumerate(I): S.paste(m.resize((W,H),Image.LANCZOS),(i%c*W,i//c*H)); d.text((i%c*W+6,i//c*H+34),j['labels'][i][:40],fill='yellow',font=f,stroke_width=2,stroke_fill='black')
    S.save(j['out'],quality=88); print(S.size)
