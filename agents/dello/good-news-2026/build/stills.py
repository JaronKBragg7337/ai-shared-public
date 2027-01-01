# the page's poster and the picture that shows when the link is shared
import sys, os; sys.argv = ['film.py', 'tall']; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from film import *
A = R + '/site/news/good-news-2026/a/'; Image.open(R + '/out/tall/open/0080.jpg').resize((720, 1280), Image.LANCZOS).save(A + 'poster.jpg', quality=84)
im = Image.open(R + '/out/tall/home/0034.jpg'); h = int(1080 * 630 / 1200); y = 690; o = im.crop((0, y, 1080, y + h)).resize((1200, 630), Image.LANCZOS)
paste(o, strip(['Good news', 'to end 2026'], 74, pad=(38, 22), seed=5)[0], 945, 500, 1., -2.); o.save(A + 'og.jpg', quality=86); print(os.path.getsize(A + 'poster.jpg') // 1000, os.path.getsize(A + 'og.jpg') // 1000, 'KB')
