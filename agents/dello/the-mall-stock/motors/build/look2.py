import sys; from PIL import Image,ImageDraw
out,*L=sys.argv[1:]; n=len(L)//3; per=2; r=(n+per-1)//per; S=Image.new('RGB',(per*3*280+per*6,r*298),(30,28,26)); D=ImageDraw.Draw(S)
for i,f in enumerate(L):
    k=i//3; x=(k%per)*(3*280+6)+(i%3)*280; y=k//per*298; S.paste(Image.open(f).convert('RGB').resize((280,280)),(x,y))
    if i%3==0: D.text((x+6,y+283),f.split('v_')[-1][:-6],fill=(255,240,220))
S.save(out,quality=88)
