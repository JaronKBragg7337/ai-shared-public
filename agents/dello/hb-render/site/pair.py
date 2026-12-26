"""python pair.py <a> <b> [names]  big side by side"""
import sys; from PIL import Image
D='C:/Users/lilli/AI-Shared/agents/dello/hb-render/site/out/'; a,b=sys.argv[1:3]; N=(sys.argv[3] if len(sys.argv)>3 else 'bedroom,diner,truck,lighthouse,bush').split(',')
S=Image.new('RGB',(1606,453*len(N)))
for i,n in enumerate(N):
    for k,t in enumerate((a,b)): S.paste(Image.open(f'{D}{t}/{n}.png').convert('RGB').resize((800,450)),(k*803,i*453))
S.save(D+f'pair_{b}.jpg',quality=88)
