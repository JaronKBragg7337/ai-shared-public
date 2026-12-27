import sys
from PIL import Image
pre,cols,names=sys.argv[1],int(sys.argv[2]),sys.argv[3].split(',')
im=[Image.open(f'shots/{pre}_{n}.png').convert('RGB') for n in names]; w=310; h=round(im[0].height*w/im[0].width); r=-(-len(im)//cols)
S=Image.new('RGB',(cols*(w+2),r*(h+4)))
for i,a in enumerate(im): S.paste(a.resize((w,h)),((i%cols)*(w+2),(i//cols)*(h+4)))
S.save(f'shots/{pre}.jpg',quality=90)
