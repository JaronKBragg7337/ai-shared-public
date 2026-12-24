from PIL import Image
S=Image.new('RGB',(6*330,2*430))
for i in range(11): im=Image.open('build/shots_tmp/k_c%d.png'%i).convert('RGB'); S.paste(im.crop((0,340,780,1354)).resize((328,428),3),((i%6)*330,i//6*430))
S.save('build/shots_tmp/faces.jpg',quality=92)
