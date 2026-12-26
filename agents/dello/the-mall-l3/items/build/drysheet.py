import sys,glob; from PIL import Image; T=sys.argv[1]+'/'
for id in sys.argv[2:]:
    F=sorted(glob.glob(T+'dry_%s_*.png'%id))[:6]; S=Image.new('RGB',(1950,1300),(30,30,30))
    for i,f in enumerate(F): im=Image.open(f); im.thumbnail((645,645)); S.paste(im,(i%3*650,i//3*650))
    S.save(T+'v_%s.jpg'%id,quality=88)
