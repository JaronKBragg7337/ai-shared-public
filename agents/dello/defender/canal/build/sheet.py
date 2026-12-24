import sys; from PIL import Image,ImageDraw
n=sys.argv[2:]; c=min(4,len(n)); r=(len(n)+c-1)//c; W=Image.new('RGB',(c*390,r*844)); d=ImageDraw.Draw(W)
for i,k in enumerate(n): W.paste(Image.open('../out/'+k+'.png').convert('RGB').resize((390,844),Image.LANCZOS),((i%c)*390,i//c*844)); d.text(((i%c)*390+8,i//c*844+8),k,fill=(255,255,0))
W.save('../out/'+sys.argv[1]+'.png')
