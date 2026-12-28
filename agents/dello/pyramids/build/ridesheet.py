from PIL import Image; import glob, sys
w=sys.argv[1] if len(sys.argv)>1 else 'p'; f=sorted(glob.glob('shots/ride_%s*.png'%w),key=lambda q:int(q.split('ride_'+w)[1].split('_')[0])); a=[Image.open(x).convert('RGB') for x in f]; z=(292,570) if w=='p' else (550,320); a=[x.resize(z) for x in a]; n=6 if w=='p' else 3; S=Image.new('RGB',((z[0]+4)*n,(z[1]+4)*-(-len(a)//n)))
for i,x in enumerate(a): S.paste(x,(i%n*(z[0]+4),i//n*(z[1]+4)))
S.save('shots/ride_%s.jpg'%w,quality=88); print(len(a),[q.split('_')[-1] for q in f])
