import subprocess; from PIL import Image, ImageDraw, ImageFont
S = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(S); f = ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf', 42)
d.rectangle((0, 0, 1080, 110), fill=(16, 20, 31, 255)); d.text((540, 55), "Alien Joe, same line, same sound", font=f, fill=(253, 243, 220), anchor='mm')
for y, t, c in ((134, 'Before', (150, 70, 50)), (1039, 'Now', (23, 120, 100))): w = d.textlength(t, font=f); d.rounded_rectangle((24, y, 64 + w, y + 64), 14, fill=c); d.text((44, y + 32), t, font=f, fill='white', anchor='lm')
S.save('out/label.png'); cr = 'crop=580:486:670:%d,scale=1080:905:flags=lanczos,setsar=1' % 235; fc = ''
for i in range(2): fc += '[%d:v]%s[t%d];[%d:v]%s[b%d];color=c=0x10141f:s=1080x1920:r=24[c%d];[c%d][t%d]overlay=0:110:shortest=1[x%d];[x%d][b%d]overlay=0:1015:shortest=1[v%d];' % (i * 2, cr, i, i * 2 + 1, cr, i, i, i, i, i, i, i, i)
fc += '[v0][1:a][v1][3:a]concat=n=2:v=1:a=1[v][a];[v][4:v]overlay=0:0[o]'
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'out/before_a.mp4', '-i', 'out/now_a.mp4', '-i', 'out/before_b.mp4', '-i', 'out/now_b.mp4', '-i', 'out/label.png', '-filter_complex', fc, '-map', '[o]', '-map', '[a]', '-r', '24', '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', 'joe-mouth-before-and-now.mp4'], check=True)
