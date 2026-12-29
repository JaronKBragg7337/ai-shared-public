# Who the six are. Shapes for body.py (Blender), colours for paint.py. Nobody is modelled on a real person.
#   gender 1 man 0 woman; age .5 = 25 years, .68 = 48, .85 = 71; race = (african, asian) share of the bone shape; skins = photos mixed; colours are sRGB
def hx(h):
    h=h.lstrip('#'); return tuple((lambda c:c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in(0,2,4))
CF,CM,AF,AM,SF,SM=['%s'%s for s in('caucasian_female','caucasian_male','african_female','african_male','asian_female','asian_male')]
KIND={'mouth/mouth-angles-up':.45,'eyes/l-eye-height2-decr':.12,'eyebrows/eyebrows-trans-up':.30}          # a friendly resting face
CAST=dict(
 # yellow rain jacket, green rubber boots, headband; 22, small, quick
 p0=dict(what='yellow rain jacket, green boots, knitted headband',gender=0,age=.49,muscle=.50,weight=.46,height=.62,tall=1.60,race=(.03,.92),skins=[('young_'+SF,1.)],tone='#d9ab88',eyes='brown',
   face={'cheek/l-cheek-volume-incr':.35,'chin/chin-height-decr':.25,'nose/nose-point-up':.3,'head/head-round':.3,'eyes/l-eye-scale-incr':.35,'mouth/mouth-lowerlip-volume-incr':.2},
   hair='bob01',fringe=.76,haircol='#1d1512',top='male_casualsuit02',shoe='shoes01',gear=['coat','hood','boots','headband'],
   col=dict(top='#c9c2b2',legs='#5d6f86',shoe='#3f5a35',coat='#d99a12',boots='#3f5a35',hood='#b9800f')),
 # the wide hat, grey beard, waistcoat, neckerchief; 64, tall, calm
 p1=dict(what='wide felt hat with a band, waistcoat, neckerchief, grey beard',gender=1,age=.80,muscle=.58,weight=.52,height=.60,tall=1.80,race=(.92,.02),skins=[('old_'+AM,.6),('middleage_'+AM,.4)],tone='#7a4f35',eyes='brown',
   face={'cheek/l-cheek-bones-incr':.4,'nose/nose-width2-incr':.3,'nose/nose-volume-incr':.3,'head/head-rectangular':.3,'mouth/mouth-laugh-lines-in':.4,'mouth/mouth-lowerlip-volume-incr':.2},
   hair='short01',haircol='#8e8a84',grey=.8,top='male_casualsuit01',shoe='shoes01',gear=['hat','vest','kerchief_f','beard'],sleeve=.52,
   col=dict(top='#cfc6b0',legs='#6a5a44',shoe='#5a3a24',vest='#5b3a22',hat='#8a6b45',beard='#a9a49b')),
 # leather apron full of tools, head kerchief, long braid; 50, sturdy
 p2=dict(what='leather apron full of tools, head kerchief, long braid',gender=0,age=.69,muscle=.60,weight=.66,height=.58,tall=1.66,race=(.22,.20),skins=[('middleage_'+CF,.6),('middleage_'+AF,.4)],tone='#a8744f',eyes='brownlight',
   face={'cheek/l-cheek-volume-incr':.5,'chin/chin-width-incr':.25,'nose/nose-hump-incr':.25,'nose/nose-width2-incr':.2,'mouth/mouth-laugh-lines-in':.3,'head/head-square':.2,'mouth/mouth-scale-horiz-incr':.2},
   hair='braid01',fringe=.50,haircol='#3a2a22',grey=.18,top='female_casualsuit01',shoe='shoes01',gear=['apron','tools','headkerchief'],
   col=dict(top='#8f3f2e',legs='#4d5560',shoe='#4a3222',apron='#8a5a33')),
 # big goggles on the forehead, dungarees, fingerless gloves, scout scarf; 24, long and thin
 p3=dict(what='big brass goggles on the forehead, patched dungarees, neckerchief and arm band',gender=1,age=.515,muscle=.46,weight=.36,height=.66,tall=1.85,race=(.25,.18),skins=[('young_'+CM,.6),('young_'+AM,.4)],tone='#a87650',eyes='brown',
   face={'nose/nose-scale-vert-incr':.3,'nose/nose-hump-incr':.25,'head/head-oval':.3,'ears/l-ear-scale-incr':.4,'ears/l-ear-wing-incr':.4,'chin/chin-prominent-incr':.2,'cheek/l-cheek-volume-decr':.2},
   hair='short04',haircol='#17120f',top='male_worksuit01',shoe='shoes02',gear=['goggles','kerchief_b','armband'],gloves=1,
   col=dict(top='#d8cfb8',legs='#6f8093',shoe='#6b4a30')),
 # striped sweater, knitted hat with a bobble, red beard; 41, big and soft
 p4=dict(what='striped sweater, knitted hat with a bobble, big red beard',gender=1,age=.625,muscle=.60,weight=.78,height=.60,tall=1.80,race=(.02,.02),skins=[('middleage_'+CM,.7),('young_'+CM,.3)],tone='#d39c7e',eyes='blue',
   face={'cheek/l-cheek-volume-incr':.55,'nose/nose-volume-incr':.5,'nose/nose-point-width-incr':.4,'head/head-round':.4,'neck/neck-double-incr':.3},
   hair='short02',haircol='#8a3d18',top='male_casualsuit02',shoe='shoes01',gear=['sweater','rollneck','beanie','beard'],bigbeard=1,
   col=dict(top='#e9dfc6',top2='#26425e',legs='#6b553c',shoe='#4b3423',beard='#a5481c')),
 # very long scarf, short jacket, tall boots, big hair; 33, strong
 p5=dict(what='very long scarf, plum jacket, tall leather boots, big hair',gender=0,age=.56,muscle=.66,weight=.48,height=.60,tall=1.74,race=(.92,.03),skins=[('young_'+AF,.75),('middleage_'+AF,.25)],tone='#6d432c',eyes='brown',
   face={'cheek/l-cheek-bones-incr':.5,'mouth/mouth-lowerlip-volume-incr':.35,'mouth/mouth-upperlip-volume-incr':.25,'nose/nose-width2-incr':.2,'head/head-oval':.4,'eyes/l-eye-scale-incr':.2,'chin/chin-width-decr':.2},
   hair='afro01',bighair=1.30,haircol='#1c1411',top='male_casualsuit05',shoe='shoes01',gear=['scarf','boots'],
   col=dict(top='#512b38',shirt='#d9cbb0',legs='#3f4a4a',shoe='#6a3f26',boots='#6a3f26')),
)
