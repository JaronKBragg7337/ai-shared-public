import glob,re,sys
from PIL import Image
t=sys.argv[1]; C=int(sys.argv[2]) if len(sys.argv)>2 else 10; w=int(sys.argv[3]) if len(sys.argv)>3 else 236; h=int(w*844/390)
F=sorted([f for f in glob.glob('out/%s[0-9]*.png'%t)],key=lambda f:int(re.findall(t+r'(\d+)',f)[0])); print(len(F))
S=Image.new('RGB',((w+3)*C,(h+3)*((len(F)+C-1)//C)))
for i,f in enumerate(F): S.paste(Image.open(f).convert('RGB').resize((w,h),Image.LANCZOS),((i%C)*(w+3),(i//C)*(h+3)))
S.save('out/%s.jpg'%t,quality=86)
