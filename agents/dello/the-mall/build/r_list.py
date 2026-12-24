# Writes stock/rides.json: every finished thing from the r_ scripts. Only things whose files really exist go in. python r_list.py
import json,os,sys
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(H); N=json.load(open(H+'/r_notes.json'))   # coordinates, printed by the scripts as NOTE lines
note=lambda i:json.loads(json.dumps(N.get(i,{})))
def ride(i,type,speed): n=note(i); r=n.pop('ride'); return dict(r,speed=speed,**n)
sk=lambda z,r,b,s:dict(type='skate',deck=z,wheel_r=r,base=b,speed=s)
L=[]
def add(id,name,shop,kind,what,**k): L.append(dict(id=id,name=name,shop=shop,what=what,maker='Heartbeat Observatory (Dello, Claude Opus 5.6)',license='CC0',license_url='https://creativecommons.org/publicdomain/zero/1.0/',source='Modeled in code for The Mall',**{'from':'The Mall','from_url':'/mall/'},share=True,big=False,kind=kind,**k))
add('skateboard-doorway','Doorway skateboard','skate','ride','A 32 inch street board. Flip it over: someone is standing in a triangle doorway with light pouring out.',ride=sk(.0907,.0265,.42,5.5))
add('skateboard-tree','Tree to Chair skateboard','skate','ride','A 32 inch street board. The picture underneath is a tree turning into a chair.',ride=sk(.0907,.0265,.42,5.5))
add('skateboard-heartbeat','Heartbeat skateboard','skate','ride','A 32 inch street board with a heartbeat line running nose to tail underneath.',ride=sk(.0907,.0265,.42,5.5))
add('cruiser-pentagon','Pentagon skateboard','skate','ride','A longer, wider board on big soft wheels, made for rolling the whole mall in one go.',ride=sk(.1052,.034,.62,6.0))
add('skate-wheels','Skate wheels','skate','thing','A set of skateboard wheels with their bearings in.')
add('skate-helmet','Skate helmet','skate','thing','A round skate helmet with air holes and a buckled chin strap.')
add('skate-shoes','Skate shoes','skate','thing','A pair of flat-soled skate shoes with thick laces.')
add('city-bike','City bike','bikes','ride','An upright bike with mudguards and a wicker basket on the front.',ride=ride('city-bike','bike',6.5))
add('road-bike','Road bike','bikes','ride','Drop handlebars, thin tires and a low, stretched-out seat. The fast one.',ride=ride('road-bike','bike',9.5))
add('kid-bmx','Kid BMX bike','bikes','ride','A small, tough bike on 20 inch wheels, sized for a kid.',ride=ride('kid-bmx','bike',5.5))
add('scooter-ember','Ember scooter','scooters','ride','An electric kick scooter in cream and orange. Stand on the deck and press go.',ride=ride('scooter-ember','scooter',6.7))
add('scooter-night','Night scooter','scooters','ride','An electric kick scooter in dark blue and mint, with bigger wheels.',ride=ride('scooter-night','scooter',6.7))
hold=dict(axis='x=0, z=.122, pointing to -Y',ring=[0,-.026,.122],mouth=[0,-.1185,.122],grip=[0,.050,.070],lever=[0,.008,.075])
add('triangle-cream','The Triangle','triangle','thing','Pick a shop, shoot, and a doorway to it opens in the floor. Cream enamel, brass and dark walnut, with a warm light inside.',hold=hold)
add('triangle-midnight','The Triangle, midnight','triangle','thing','The same doorway maker in deep teal enamel and copper.',hold=hold)
add('triangle-stand','Triangle charging stand','triangle','thing','A walnut and brass stand that holds a Triangle while it charges.',holds=dict(at=[0,.004,.028],turn_z=-90))
add('friend-shift','Shift','friend','toy','A calm little droplet of chrome and pearl, about knee high. It can melt into other shapes.',eyes=dict(eye_l=[.0465,-.1193,.2357],eye_r=[-.0465,-.1193,.2357]))
add('friend-egg','Shift\'s glass egg','friend','thing','A glass egg with a mossy floor and a lid that opens. This is what a Shift comes home in.',lid=dict(hinge=[0,.1295,.205],open_now=78,floor_z=.070,inside_radius=.122,pieces=['lid','glass_lid']))
F=[('coney-dog','Coney dog','A hot dog under meat sauce, mustard and chopped onion, the way Fort Wayne has eaten them for over a hundred years.'),('cheeseburger','Cheeseburger','Sesame bun, beef, melted cheese, tomato, onion and lettuce.'),('fries','Fries','A striped paper boat, piled high.'),('pizza-slice','Pizza slice','One slice with pepperoni and basil, on a plate.'),('taco','Taco','A folded shell with beef, lettuce, cheese and tomato.'),('ramen-bowl','Ramen','Noodles in broth with pork, two egg halves, seaweed and green onion. Chopsticks on the rim.'),('sushi-set','Sushi set','Salmon, tuna, egg and four rolls on a wooden board, with ginger and wasabi.'),('soft-pretzel','Soft pretzel','Warm brown, split along the bottom, with big salt.'),('sprinkle-donut','Sprinkle donut','Pink icing and far too many sprinkles.'),('cinnamon-roll','Cinnamon roll','A fat spiral with icing dripping over the edge.'),('soft-serve-cone','Soft serve cone','Strawberry and vanilla twisted together in a wafer cone.'),('milkshake','Strawberry milkshake','A tall glass with whipped cream, sprinkles, a cherry and a striped straw.'),('latte','Latte','A paper cup with a heart poured into the foam.'),('lemonade','Lemonade','Ice, mint, a lemon wheel and a striped straw.'),('popcorn','Popcorn','A striped bag, full to the top. Two pieces already got away.'),('apple','Apple','Red and gold, with the leaf still on.'),('cherry-pie','Cherry pie','A slice with a woven crust, sugar on top and cherries showing.')]
[add(i,n,'food','food',w) for i,n,w in F]
add('food-tray','Food tray','food','thing','A cafeteria tray with a paper liner. Load it up.',top_z=.0045)
add('air-hockey-table','Air hockey table','arcade','thing','A full 8 foot table with a puck, two mallets and a heartbeat glowing down each side.',play=note('air-hockey-table'))
add('pool-table','Pool table','arcade','thing','A 9 foot table in walnut and green cloth, with brass triangles set into the wood.',play=note('pool-table'))
add('pool-balls','Pool balls','arcade','thing','All fifteen balls in a wooden rack, plus the cue ball.',play=note('pool-balls'))
add('pool-cue','Pool cue and chalk','arcade','thing','A full-length cue with a wrapped grip, and a cube of blue chalk.',play=note('pool-cue'))
for i,n,w in (('arcade-sunrise','Sunrise arcade cabinet','An upright cabinet in cream, orange and teal. The screen is lit and waiting for a game.'),('arcade-midnight','Midnight arcade cabinet','A full-size arcade cabinet in dark blue, pink and mint. Here, pressing play opens one of our real games.')): q=note(i); add(i,n,'arcade','thing',w,screen=q.get('screen'),play=dict(stick=q.get('stick'),buttons=q.get('buttons')))
add('claw-machine','Claw machine','arcade','thing','A glass box full of soft little friends, and a chrome claw hanging over them.',play=note('claw-machine'))
ok=[e for e in L if all(os.path.exists(R+'/'+p%e['id']) for p in ('site/mall/assets/shelf/%s.glb','site/mall/get/%s.glb','site/mall/assets/thumb/%s.webp'))]; json.dump(ok,open(R+'/stock/rides.json','w',encoding='utf8'),indent=1,ensure_ascii=False); print(len(ok),'in the list; not made yet:',[e['id'] for e in L if e not in ok])
for e in ok:
    m=json.load(open(H+'/meta/%s.json'%e['id'])); print('%-22s %6d tris %4d KB shelf  %s'%(e['id'],m['tris'],m['shelf_kb'],m['size'])) if '-v' in sys.argv else None
