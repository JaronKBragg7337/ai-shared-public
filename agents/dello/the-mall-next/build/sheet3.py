import sys; from PIL import Image,ImageDraw
n=sys.argv[2].split(','); c=int(sys.argv[3]) if len(sys.argv)>3 else 3; im=[Image.open('build/shots_tmp/l3_%s.jpg'%q).convert('RGB') for q in n]; w=int(sys.argv[4]) if len(sys.argv)>4 else 660; h=int(im[0].height*w/im[0].width); S=Image.new('RGB',(c*(w+4),((len(n)+c-1)//c)*(h+4)))
for i,q in enumerate(im): q=q.resize((w,h)); ImageDraw.Draw(q).text((6,4),n[i],fill=(255,255,0)); S.paste(q,((i%c)*(w+4),(i//c)*(h+4)))
S.save('build/shots_tmp/'+sys.argv[1]+'.jpg',quality=87)
