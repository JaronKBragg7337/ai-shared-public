# our own letters and numbers as white on black pictures -> exr/rg_sign.png, rg_tower.png, rg_nums.png
import os; from PIL import Image, ImageDraw, ImageFont; from rg_layout import CONT
O = os.path.dirname(os.path.abspath(__file__)) + '/../exr/'; F = 'C:/Windows/Fonts/bahnschrift.ttf'
def font(s, w=700, wd=100): f = ImageFont.truetype(F, s); f.set_variation_by_axes([w, wd]); return f
im = Image.new('L', (2048, 256)); d = ImageDraw.Draw(im); d.text((1024, 128), 'HEARTBEAT ROBOT YARD', font=font(168), fill=255, anchor='mm'); d.rectangle((14, 14, 2033, 241), outline=255, width=8); im.save(O + 'rg_sign.png')
im = Image.new('L', (4096, 512)); d = ImageDraw.Draw(im)
for i in range(2): d.text((1024 + i * 2048, 176), 'HEARTBEAT', font=font(270), fill=255, anchor='mm'); d.text((1024 + i * 2048, 398), 'ROBOT YARD', font=font(150), fill=255, anchor='mm'); d.rectangle((1024 - 640 + i * 2048, 306, 1024 + 640 + i * 2048, 316), fill=255)
im.save(O + 'rg_tower.png'); im = Image.new('L', (2048, 1024)); d = ImageDraw.Draw(im)   # 8 x 8 cells
for i in range(64): d.text(((i % 8 + .5) * 256, (i // 8 + .5) * 128), '%02d' % i, font=font(124), fill=255, anchor='mm')
im.save(O + 'rg_nums.png')
