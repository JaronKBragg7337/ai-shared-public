import glob,os
from PIL import Image,ImageDraw
F=sorted(glob.glob('build/shots_tmp/close/*.png')); n=0
for k in range(0,len(F),28):
    S=Image.new('RGB',(7*262,4*280),'#111'); d=ImageDraw.Draw(S)
    for i,f in enumerate(F[k:k+28]): S.paste(Image.open(f).convert('RGB').resize((260,260),Image.LANCZOS),((i%7)*262,(i//7)*280)); d.text(((i%7)*262+4,(i//7)*280+263),os.path.basename(f)[:-4],fill='white')
    S.save('build/shots_tmp/close_sheet%d.jpg'%n,quality=88); n+=1
print(n,len(F))
