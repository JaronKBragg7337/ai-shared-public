# before / after clip from the frames ab.mjs made:  python ab.py <date> <out.mp4>
import subprocess, sys, os, json, glob; from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D, OUT = sys.argv[1:3]; A = R + '/out/ab/'; parts = json.loads(sys.argv[3]); os.makedirs(A + 'mix', exist_ok=True); [os.remove(f) for f in glob.glob(A + 'mix/*.jpg')]
F = lambda z: ImageFont.truetype(R + '/fonts/' + next(f for f in os.listdir(R + '/fonts') if f.lower().endswith('.ttf')), z) if os.path.isdir(R + '/fonts') and any(f.lower().endswith('.ttf') for f in os.listdir(R + '/fonts')) else ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf', z)
def tag(d, x, y, s, c): f = F(40); w = d.textlength(s, font=f); d.rounded_rectangle((x, y, x + w + 40, y + 62), 14, fill=c); d.text((x + 20, y + 31), s, font=f, fill='white', anchor='lm')
n = 0; seg = []
for i, (a, z, v) in enumerate([p[:3] for p in parts]):
    k = 0; head = ['Same line, same sound', 'Same line, same sound', 'Miles is talking. Who is on screen?'][i]
    while os.path.exists(A + 'now/%d_%04d.jpg' % (i, k)):
        S = Image.new('RGB', (1080, 1920), (20, 52, 56)); d = ImageDraw.Draw(S); d.text((540, 56), head, font=F(44), fill=(253, 243, 220), anchor='mm')
        for j, (q, lab, c) in enumerate((('before', 'Before', (150, 70, 50)), ('now', 'Now', (23, 120, 100)))):
            m = Image.open(A + '%s/%d_%04d.jpg' % (q, i, k))
            if v == 'face': y = 110 + j * 905; S.paste(m, (0, y)); tag(d, 24, y + 24, lab, c)
            else: m = m.resize((532, 599), Image.LANCZOS); S.paste(m, (4 + j * 540, 560)); tag(d, 24 + j * 540, 480, lab, c)
        S.save(A + 'mix/%05d.jpg' % n, quality=93); n += 1; k += 1
    seg.append((a, k / 30))
fc = ''.join('[1:a]atrim=%.4f:%.4f,asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st=%.3f:d=0.05[a%d];' % (a, a + L, L - .05, i) for i, (a, L) in enumerate(seg)) + ''.join('[a%d]' % i for i in range(len(seg))) + 'concat=n=%d:v=0:a=1[a]' % len(seg)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-framerate', '30', '-i', A + 'mix/%05d.jpg', '-i', R + '/site/news/near-and-far/shows/%s/show.m4a' % D, '-filter_complex', fc, '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-crf', '20', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', '-shortest', OUT], check=True); print(n, 'frames', os.path.getsize(OUT) // 1024, 'KB')
