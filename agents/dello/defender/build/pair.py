import sys; from PIL import Image
N=sys.argv[1].split(','); T=sys.argv[2].split(','); w=int(sys.argv[3]) if len(sys.argv)>3 else 330; h=int(w*844/390); S=Image.new('RGB',(len(N)*(w+3),len(T)*(h+4)))
for i,n in enumerate(N):
    for j,s in enumerate(T): S.paste(Image.open(f'out/st_{n}_{s}.jpg').resize((w,h),Image.LANCZOS),(i*(w+3),j*(h+4)))
S.save('out/st.jpg',quality=90)
