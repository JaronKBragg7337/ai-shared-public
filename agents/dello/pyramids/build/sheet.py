import sys;from PIL import Image
n,w,*f=sys.argv[1:];w=int(w);I=[Image.open('shots/'+x+'.png').convert('RGB') for x in f];I=[i.resize((w,round(i.height*w/i.width))) for i in I];S=Image.new('RGB',(len(I)*(w+4),max(i.height for i in I)));[S.paste(i,(k*(w+4),0)) for k,i in enumerate(I)];S.save('shots/'+n+'.jpg',quality=88);print(S.size)
