import sys; from PIL import Image
J='C:/Users/lilli/AI-Shared/agents/dello/the-mall-outside/work/'
o=sys.argv[1]; F=sys.argv[2:]; I=[Image.open(J+f+'.png').convert('RGB').resize((390,844),1) for f in F]; k=min(7,len(I)); W=Image.new('RGB',(k*394,((len(I)-1)//k+1)*848))
for i,m in enumerate(I): W.paste(m,((i%k)*394,(i//k)*848))
W.save(J+o,quality=88)
