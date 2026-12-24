import sys,glob,os,time
from PIL import Image
P=sys.argv[1]; F=[f for f in sorted(glob.glob('out/%s*.png'%P)) if time.time()-os.path.getmtime(f)<float(sys.argv[2] if len(sys.argv)>2 else 600)]; C=int(sys.argv[3]) if len(sys.argv)>3 else 7; w=int(sys.argv[4]) if len(sys.argv)>4 else 292; h=int(w*844/390)
S=Image.new('RGB',((w+4)*min(C,len(F)),(h+4)*((len(F)+C-1)//C)))
for i,f in enumerate(F): S.paste(Image.open(f).convert('RGB').resize((w,h),Image.LANCZOS),((i%C)*(w+4),(i//C)*(h+4)))
S.save('out/sheet.jpg',quality=88); print([os.path.basename(f) for f in F])
