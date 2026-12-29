# Cinder Creek: where everything stands. Plain python. The solids, the loot, the 3D models and the ground picture all read these numbers.
# Inside a building: x along its front (right hand when you look at the front from inside... see below), y from front (-d/2) to back (+d/2), z up, metres. The front looks toward -y.
# Blender world = plan x, -z. A thing's turn t (degrees): 0 = its face looks to -y (the building's front), 90 = to +x, -90 = to -x, 180 = to the back.
import json, math, os, sys
HERE = 'C:/Users/lilli/AI-Shared/agents/dello/trike-battles/art/town'; PLAN = json.load(open(HERE + '/../town_plan.json')); OUTD = os.environ.get('OUTD') or os.path.abspath(HERE + '/../../site/lab/trike-battles/a/town')
R = math.radians; T = .30; FLOOR = .06; WALK = .03   # wall thickness; floor height inside; height of the boardwalks
BP = {b['id']: b for b in PLAN['buildings']}; IDS = [b['id'] for b in PLAN['buildings']]; EASY = ['hardware', 'store', 'diner', 'bank', 'garage', 'clinic']
# fw, fh = width and height of the front that breaks; ce = ceiling (0 = open to the roof); door = (x, width, height); lamps = (x, y, z); loot = (kind, x, y, z over the floor, turn)
S = dict(
 garage=dict(fw=6.8, fh=4.3, ce=5.0, door=(-1.2, 1.1, 2.25), things=[('carlift', 4.5, .4, 0, 3.4, 4.6, 3.6), ('tyrerack', -7.2, 1.2, 90, 5.0, .85, 2.5), ('toolbench', -2.4, 6.25, 0, 5.2, .85, .95), ('toolchest', 1.5, 6.3, 0, 1.2, .65, 1.3), ('drums', 6.7, 5.75, 0, 1.7, 1.5, .9), ('engine', -4.3, -2.2, 25, 1.3, 1.0, 1.15), ('compressor', -7.15, 5.6, 90, 1.7, .8, 1.35), ('desk', -7.1, -5.0, 90, 1.6, .8, .78)],
   loot=[('crate', -4.6, 4.2, 0, 15), ('toolbox', -3.7, 6.2, .95, -5), ('toolbox', 3.0, 5.9, 0, 20), ('crate', 6.9, 3.2, 0, -90), ('cells', 6.8, -5.4, 0, -40)], lamps=[(-3.6, 0, 3.9), (3.0, 4.2, 3.9), (4.8, -3.8, 3.9)]),
 hardware=dict(fw=6.0, fh=4.1, ce=4.3, door=(0, 1.1, 2.3), things=[('counter', 4.1, .8, -90, 7.4, .8, 1.0), ('binwall', 6.42, .8, -90, 9.0, .5, 2.7), ('shelf', -1.9, 1.3, 90, 6.0, .9, 1.75, 'tools'), ('shelf', -4.4, 1.3, 90, 6.0, .9, 1.75, 'paint'), ('wallshelf', -6.45, .8, 90, 10.0, .45, 2.5, 'paint'), ('ladders', -4.6, 7.3, 0, 2.6, .7, 3.2), ('bins', .6, 7.25, 0, 4.4, .85, 1.0), ('spools', 5.3, 7.0, 0, 2.2, .9, 1.4)],
   loot=[('crate', 5.35, 3.6, 0, -90), ('toolbox', 4.1, -1.7, 1.0, -80), ('toolbox', 5.4, -2.0, 0, -90), ('crate', -2.2, 6.5, 0, 8), ('crate', -5.4, -6.1, 0, 60), ('cells', 5.8, -6.6, 0, -30)], lamps=[(1.2, -3.0, 3.3), (1.2, 3.4, 3.3), (-3.2, -5.0, 3.3)]),
 bank=dict(fw=5.8, fh=4.4, ce=5.4, door=(0, 1.3, 2.5), things=[('teller', -2.2, 1.3, 0, 8.8, .8, 2.4), ('vault', 4.55, 4.85, 0, 4.2, 3.6, 3.4), ('desk', -4.6, 4.2, 0, 1.7, .85, .78), ('desk', -1.2, 4.5, 0, 1.7, .85, .78), ('filing', -4.3, 6.35, 0, 3.0, .6, 1.45), ('writestand', -5.0, -2.9, 90, 2.0, .7, 1.15), ('bench', 6.25, -3.3, -90, 2.4, .6, .95), ('planter', 6.1, -5.9, 0, .7, .7, 1.2)],
   loot=[('safe', 4.6, 5.75, 0, 0), ('cells', 5.95, 4.3, 0, -90), ('cells', -4.68, 4.12, .78, 10), ('toolbox', -6.0, 3.0, 0, 70), ('crate', -1.3, 6.2, 0, 4), ('cells', -5.9, -5.9, 0, 40)], lamps=[(-2.6, -2.6, 4.0), (2.6, -2.6, 4.0), (-2.8, 3.6, 3.6), (4.6, 4.6, 2.9)]),
 hotel=dict(fw=6.6, fh=4.2, ce=4.5, door=(0, 1.5, 2.5), things=[('reception', -4.9, 3.7, 0, 4.6, .85, 1.12), ('keyrack', -4.9, 6.5, 0, 3.4, .3, 2.4), ('stairs', 7.65, 3.3, 0, 1.9, 6.2, 4.4), ('sofa', -4.5, -.6, 0, 2.3, .95, .95), ('sofa', -7.7, -3.0, 90, 2.3, .95, .95), ('lowtable', -4.7, -2.9, 0, 1.3, .7, .45), ('palm', -7.9, .1, 0, .8, .8, 2.3), ('piano', 1.9, 6.25, 0, 1.6, .75, 1.35), ('bagcart', 4.7, 5.0, 70, 1.4, .75, 1.8), ('phonebox', 8.05, -4.6, -90, 1.1, 1.1, 2.4)],
   loot=[('crate', -7.3, 5.6, 0, 80), ('toolbox', -3.5, 3.7, 1.12, 8), ('cells', -2.0, 5.9, 0, 0), ('crate', 5.7, -5.7, 0, 175), ('toolbox', 3.6, 6.1, 0, -20), ('crate', -6.8, -5.8, 0, 160)], lamps=[(0, -1.6, 3.4), (-4.9, 3.4, 3.2), (4.4, 2.4, 3.4)]),
 store=dict(fw=6.0, fh=4.0, ce=4.1, door=(0, 1.1, 2.3), things=[('shelf', -1.7, 1.2, 90, 5.6, .95, 1.75, 'food'), ('shelf', -4.2, 1.2, 90, 5.6, .95, 1.75, 'food'), ('wallshelf', -6.45, .6, 90, 10.0, .45, 2.4, 'jars'), ('coldcase', 6.15, 2.6, -90, 4.6, 1.0, 2.0), ('counter', 3.9, -4.2, -90, 3.4, .8, 1.0, 'till'), ('sacks', 4.9, 6.75, 0, 3.0, 1.4, 1.1), ('produce', -.4, 7.1, 0, 4.2, 1.0, 1.0)],
   loot=[('crate', 5.5, -4.6, 0, -90), ('toolbox', 3.9, -5.2, 1.0, -100), ('crate', -4.6, 6.7, 0, 12), ('toolbox', 2.7, 6.9, 0, -14), ('crate', -5.6, -6.3, 0, 45), ('cells', 5.9, -.9, 0, -90)], lamps=[(1.0, -3.4, 3.2), (1.6, 3.2, 3.2), (-3.0, -3.4, 3.2)]),
 power=dict(fw=7.0, fh=4.6, ce=0, door=(-2.2, 1.1, 2.3), things=[('generator', -3.9, 1.5, 90, 5.4, 2.3, 2.7), ('generator', 3.9, 1.5, 90, 5.4, 2.3, 2.7), ('switchboard', 0, 8.3, 0, 10.0, .7, 3.0), ('toolbench', -7.25, -4.8, 90, 3.0, .8, .95), ('spools', 6.4, -7.4, 0, 1.9, 1.3, 1.3), ('boiler', 7.0, 6.9, 0, 1.2, 1.2, 3.4)],
   loot=[('cells', 0, 7.2, 0, 0), ('cells', -6.8, 7.2, 0, 60), ('crate', 7.0, .6, 0, -90), ('toolbox', -7.2, -4.1, .95, 95), ('cells', -7.0, 1.8, 0, 90), ('crate', 3.6, -7.2, 0, 170)], lamps=[(0, -4.4, 5.2), (0, 3.4, 5.2), (-6.3, 5.6, 5.0), (6.3, -2.5, 5.0)]),
 feed=dict(fw=7.0, fh=4.6, ce=0, door=(1.9, 1.1, 2.2), things=[('stalls', -6.2, 2.4, 90, 9.3, 3.0, 1.5), ('hay', 5.7, 6.7, 0, 3.9, 3.8, 2.5), ('hay', 6.7, 1.7, 0, 1.9, 1.5, .9), ('sacks', 6.7, -3.2, -90, 3.2, 1.4, 1.2), ('scale', 5.6, -7.4, 0, .9, .9, 1.4), ('loftpost', -1.9, 3.9, 0, .28, .28, 4.4), ('loftpost', 2.6, 3.9, 0, .28, .28, 4.4), ('ladders', -2.7, 8.2, 0, 1.4, .6, 4.2)],
   loot=[('crate', -6.4, 2.4, 0, 90), ('crate', -6.6, 5.6, 0, 80), ('toolbox', -6.6, -.6, 0, 100), ('crate', .4, 7.8, 0, 5), ('cells', 6.9, 3.4, 0, -90), ('crate', -5.9, -7.2, 0, 150)], lamps=[(0, -3.8, 4.4), (.4, 2.4, 3.9), (-4.4, 6.6, 3.6)]),
 diner=dict(fw=6.0, fh=3.7, ce=3.62, door=(0, 1.1, 2.2), things=[('dinercounter', -.9, 1.25, 0, 10.4, 1.35, 1.05), ('kitchenline', -.9, 4.2, 0, 10.4, .9, 2.2), ('booth', -6.55, -3.75, 0, 2.05, 1.7, 1.15), ('booth', -4.35, -3.75, 0, 2.05, 1.7, 1.15), ('booth', 4.35, -3.75, 0, 2.05, 1.7, 1.15), ('booth', 6.55, -3.75, 0, 2.05, 1.7, 1.15), ('jukebox', 7.3, .6, -90, 1.0, .7, 1.55), ('block', -5.45, -3.75, 0, 4.25, 1.7, 1.15), ('block', 5.45, -3.75, 0, 4.25, 1.7, 1.15)],
   loot=[('crate', 6.6, 3.9, 0, -8), ('toolbox', 2.4, 1.5, 1.05, 10), ('toolbox', -7.1, 3.6, 0, 90), ('cells', 1.7, 3.2, 0, 180), ('crate', -7.0, .4, 0, 90)], lamps=[(-5.4, -2.6, 2.6), (5.4, -2.6, 2.6), (-3.4, 1.2, 2.6), (1.6, 1.2, 2.6)]),
 clinic=dict(fw=5.2, fh=3.9, ce=3.7, door=(0, 1.1, 2.25), things=[('chairs', -5.25, -2.7, 90, 3.2, .65, .9), ('desk', 4.2, -2.5, -90, 1.8, .85, .78), ('curtainbed', -4.5, 3.9, 90, 2.1, 1.0, .95), ('curtainbed', -4.4, 1.0, 90, 2.1, 1.0, .95), ('cabinets', 1.9, 5.35, 0, 6.2, .6, 2.3), ('trolley', 5.2, 1.4, -90, 1.4, .6, .92), ('scale', 5.1, 3.7, -90, .6, .7, 1.6), ('lightbox', 5.62, 1.4, -90, 1.8, .14, 1.0)],
   loot=[('cells', 5.2, 1.0, .92, -90), ('cells', -1.9, 5.0, 0, 0), ('toolbox', -3.2, 5.2, 0, 20), ('cells', 5.2, -4.9, 0, -60), ('crate', 5.15, -.5, 0, -90)], lamps=[(0, -2.4, 2.9), (1.8, 2.6, 2.9), (-4.4, 3.4, 2.9)]),
 cinema=dict(fw=6.6, fh=4.2, ce=6.6, door=(0, 1.5, 2.4), things=[('ticketbooth', -5.7, -7.6, 90, 2.0, 1.9, 2.5), ('candy', 6.9, -7.4, -90, 3.4, .9, 1.15), ('lobbywall', 0, -5.0, 0, 15.4, .26, 6.6), ('seats', -3.75, -2.4, 180, 5.2, .75, .98), ('seats', 3.75, -2.4, 180, 5.2, .75, .98), ('seats', -3.75, -.8, 180, 5.2, .75, .98), ('seats', 3.75, -.8, 180, 5.2, .75, .98), ('seats', -3.75, .8, 180, 5.2, .75, .98), ('seats', 3.75, .8, 180, 5.2, .75, .98), ('seats', -3.75, 2.4, 180, 5.2, .75, .98), ('seats', 3.75, 2.4, 180, 5.2, .75, .98), ('seats', -3.75, 4.0, 180, 5.2, .75, .98), ('seats', 3.75, 4.0, 180, 5.2, .75, .98), ('stage', 0, 8.7, 0, 12.0, 2.0, .8)],
   loot=[('crate', -7.0, 7.0, 0, 90), ('toolbox', 4.9, -5.6, 0, -20), ('crate', 7.0, 7.4, 0, -90), ('toolbox', 3.2, 8.3, .8, 12), ('cells', -7.0, -3.6, 0, 90), ('toolbox', 0, 6.3, 0, 30)], lamps=[(-2.6, -7.4, 3.6), (3.0, -7.4, 3.6), (-7.3, 0, 3.0), (7.3, 0, 3.0), (-7.3, 5.4, 3.0), (7.3, 5.4, 3.0)]),
 press=dict(fw=5.6, fh=4.1, ce=4.3, door=(0, 1.1, 2.3), things=[('printpress', 2.9, 2.2, 90, 4.0, 2.0, 2.5), ('typecases', -5.3, 2.0, 90, 5.4, .75, 1.75), ('rolls', 3.9, 6.05, 0, 3.4, 1.2, 1.6), ('desk', -4.9, -3.6, 90, 1.7, .85, .78), ('desk', 4.8, -3.6, -90, 1.7, .85, .78), ('bigtable', -1.7, 5.0, 0, 2.6, 1.2, .95)],
   loot=[('toolbox', -1.2, 5.0, .95, 10), ('crate', -4.8, 5.9, 0, 85), ('crate', 5.0, .2, 0, -90), ('cells', 4.9, -5.8, 0, -50), ('toolbox', -5.0, -5.7, 0, 60), ('toolbox', 1.4, 6.1, 0, 0)], lamps=[(-2.4, -2.6, 3.3), (2.6, -2.6, 3.3), (-1.0, 2.4, 3.3)]),
 shop=dict(fw=7.0, fh=4.5, ce=0, door=(2.0, 1.1, 2.3), things=[('lathe', -7.6, 3.4, 90, 3.6, 1.2, 1.5), ('lathe', -7.6, -1.6, 90, 3.6, 1.2, 1.5), ('millingm', 7.7, .2, -90, 1.6, 1.5, 2.1), ('drillpress', 7.9, 3.4, -90, .9, 1.0, 2.4), ('steelrack', -3.4, 7.1, 0, 5.4, 1.1, 2.5), ('toolbench', 4.4, 7.2, 0, 4.4, .85, .95), ('gearpallet', .3, 2.8, 20, 1.9, 1.9, .75), ('bigtable', -3.9, 2.4, 90, 3.2, 1.2, .92), ('toolchest', 5.3, -7.2, 180, 1.2, .65, 1.3), ('compressor', 4.0, 4.6, 0, 1.7, .8, 1.35), ('drums', 7.7, -6.6, 0, 1.6, 1.4, .9)],
   loot=[('toolbox', 3.4, 7.15, .95, 6), ('crate', .5, 6.6, 0, 4), ('crate', -7.4, 6.5, 0, 90), ('toolbox', 7.8, 5.4, 0, -90), ('cells', -7.6, -5.6, 0, 60), ('crate', 7.4, -3.2, 0, -90)], lamps=[(-3.6, -2.4, 4.6), (3.6, -2.4, 4.6), (0, 4.2, 4.6)]),
 mill=dict(fw=6.2, fh=4.4, ce=6.0, door=(1.7, 1.1, 2.25), things=[('hopper', 3.7, 3.2, 0, 3.0, 3.0, 4.2), ('beltlift', -1.4, 5.7, 0, 1.3, 1.1, 6.0), ('sacks', -5.8, 1.9, 90, 3.6, 1.4, 1.3), ('sacks', -5.6, -3.4, 90, 2.4, 1.3, .9), ('scale', 5.7, -3.4, -90, 1.2, 1.2, 1.5), ('gearbox', -4.6, 5.9, 0, 1.6, 1.1, 1.5), ('bagtrolley', 5.1, -5.9, 0, 2.3, 1.1, 1.1), ('planks', 5.9, .9, 90, 1.8, 1.0, .7)],
   loot=[('crate', 1.0, 6.0, 0, 0), ('crate', -5.6, 4.4, 0, 70), ('toolbox', 5.9, -1.1, 0, -90), ('crate', -5.6, -5.8, 0, 45), ('cells', -2.9, 5.9, 0, 0), ('crate', 5.8, 5.9, 0, -60)], lamps=[(-1.8, -2.4, 4.4), (2.6, -1.0, 4.4), (-3.6, 3.8, 4.4)]),
 depot=dict(fw=7.0, fh=4.0, ce=4.1, door=(0, 1.4, 2.35), things=[('pew', -4.4, -.2, 90, 3.4, 1.2, 1.1), ('pew', 4.4, -.2, 90, 3.4, 1.2, 1.1), ('ticketwall', -7.6, 1.5, 90, 6.2, .24, 4.1), ('desk', -11.2, 4.15, 0, 2.0, .85, .78), ('filing', -13.3, .4, 90, 2.4, .6, 1.45), ('stove', 0, 3.9, 0, .8, .8, 1.2), ('bagtrolley', 9.6, 2.9, 12, 2.5, 1.2, 1.1), ('trunks', 13.0, 2.6, -90, 3.0, 1.2, 1.6), ('trunks', 11.4, -4.1, 180, 2.6, .95, 1.2), ('counter', 7.3, 2.6, -90, 3.6, .7, 1.05)],
   loot=[('cells', -12.9, 3.6, 0, 60), ('toolbox', -11.4, 4.05, .78, -8), ('crate', 8.7, -4.1, 0, 175), ('cells', 12.9, -.4, 0, -90), ('crate', 2.4, 4.1, 0, 5), ('toolbox', -9.0, -4.0, 0, 170), ('crate', 11.2, 4.1, 0, 0)], lamps=[(0, .4, 3.1), (-5.0, .4, 3.1), (5.0, .4, 3.1), (-10.6, .8, 3.1), (10.6, .4, 3.1)]),
 saw=dict(fw=7.0, fh=4.3, ce=0, door=(-1.9, 1.2, 2.2), things=[('sawbench', 1.5, 3.3, 0, 7.4, 1.6, 1.15), ('logs', -8.1, .6, 90, 6.6, 2.6, 2.0), ('planks', 8.2, -2.8, 90, 4.4, 1.5, 1.5), ('planks', 8.4, 3.4, 90, 4.2, 1.3, 1.0), ('sawengine', -5.0, 6.7, 0, 2.2, 1.3, 1.5)],
   loot=[('crate', 6.7, 6.6, 0, -20), ('toolbox', -8.8, 5.2, 0, 90), ('crate', -7.4, -6.2, 0, 140), ('crate', 1.6, 6.6, 0, 4), ('toolbox', 8.3, -6.4, 0, -90), ('cells', -2.0, 5.6, 0, 0)], lamps=[(-3.4, -2.0, 4.2), (3.4, -2.0, 4.2), (.6, 5.2, 4.2)]),
 water=dict(fw=5.8, fh=4.2, ce=4.7, door=(0, 1.1, 2.3), things=[('pump', -4.7, 1.4, 90, 3.4, 1.6, 1.9), ('pump', -1.2, 1.8, 90, 3.4, 1.6, 1.9), ('roundtank', 4.3, 3.2, 0, 3.4, 3.4, 3.2), ('gaugewall', -2.6, 5.62, 0, 5.4, .16, 2.4), ('toolbench', 6.25, -2.6, -90, 2.8, .8, .95)],
   loot=[('cells', 1.4, 5.0, 0, 0), ('toolbox', 6.2, -2.0, .95, -84), ('cells', -5.9, 4.6, 0, 60), ('crate', -5.6, -4.7, 0, 50), ('cells', 5.8, .4, 0, -90)], lamps=[(-2.8, -2.4, 3.5), (2.8, -2.4, 3.5), (-3.0, 3.8, 3.5)]))
NOSOLID = {'keyrack', 'lightbox', 'gaugewall', 'booth'}   # 'block' = only a solid, no model
def item_solids(q):
    """what a person bumps into for one thing: boxes in the thing's own frame (x, y, w, d, h, y0) or ('o', x, y, r, h)"""
    k, x, y, t, w, d, h = q[:7]
    if k in NOSOLID: return []
    if k == 'carlift': return [(-1.62, 0, .4, .6, h, 0), (1.62, 0, .4, .6, h, 0), (0, 0, 1.9, d, 3.5, 1.95)]
    if k == 'vault': o0, o1 = -.62, .72; return [(-w / 2 + .2, 0, .4, d, h, 0), (0, d / 2 - .15, w, .3, h, 0), (w / 2 - .1, 0, .2, d, h, 0), ((-w / 2 + o0) / 2, -d / 2 + .2, o0 + w / 2, .4, h, 0), ((w / 2 + o1) / 2, -d / 2 + .2, w / 2 - o1, .4, h, 0), (o0 - .12, -d / 2 - .66, .26, 1.3, 2.3, 0)]
    if k == 'stalls': n = 3; s = w / n; return [(-w / 2 + s * i, 0, .14, d, h, 0) for i in range(n + 1)] + [(-w / 2 + s * i + .45, -d / 2 + .06, .9, .12, h, 0) for i in range(n)] + [(-w / 2 + s * (i + .5) + .1, d / 2 - .26, s - .7, .44, .85, 0) for i in range(n)]
    if k == 'lobbywall': g = 2.3; return [(s * (g + w / 2) / 2, 0, w / 2 - g, d, h, 0) for s in (-1, 1)]
    if k == 'hopper': return [(sx * (w / 2 - .15), sy * (d / 2 - .15), .3, .3, h, 0) for sx in (-1, 1) for sy in (-1, 1)] + [(0, 0, 1.5, 1.5, h, 0)]
    if k in ('roundtank', 'stove', 'palm', 'planter', 'boiler'): return [('o', 0, 0, w / 2, h)]
    if k == 'booth': return [(0, 0, w, d, 1.15, 0)]
    if k == 'dinercounter': return [(0, 0, w, d, h, 0)]
    if k == 'stairs': return [(0, 0, w, d, h, 0)]
    return [(0, 0, w, d, h, 0)]
def rot(x, y, t): c, s = math.cos(R(t)), math.sin(R(t)); return c * x - s * y, s * x + c * y
def to_page(b, x, y):
    """building place -> page x, z"""
    p = BP[b]; u, v = rot(x, y, p['a']); return p['x'] + u, p['z'] - v
r3 = lambda v: round(float(v), 3)
def norm(a): a = math.atan2(math.sin(a), math.cos(a)); return r3(a)
def walls(b):
    p, s = BP[b], S[b]; w, d, h = p['w'], p['d'], p['h']; q = s['fw'] / 2; o = []
    o.append((0, d / 2 - T / 2, w, T, h, 0)); o += [(sx * (w / 2 - T / 2), 0, T, d - 2 * T, h, 0) for sx in (-1, 1)]; o += [(sx * (q + w / 2) / 2, -d / 2 + T / 2, w / 2 - q, T, h, 0) for sx in (-1, 1)]
    if h > s['fh'] + .3: o.append((0, -d / 2 + T / 2, s['fw'], T, h, s['fh']))
    return o
# ---------- in the open. Page places (x, z), turn in degrees
FOUNTAIN = (0, 0, 3.0, 2.2)
LAMPS = [(-104, -9), (-87.2, -9), (-62.2, -9), (-40.4, -9), (27, -9), (63.8, -9), (88.4, -9), (104, 9), (-72.8, 9), (-50, 9), (-29.6, 9), (43, 9), (52, 9), (88.2, 9), (-9.2, -30), (9.2, -46), (-9.2, 36), (9.2, 44), (-9.2, 82), (9.2, -62)]
PUMPS = (-73.6, -10.3); TOWER = (36.5, 64); RAILZ = -86; CARS = [(-30, -86, 0, 'closed'), (-14, -86, 0, 'closed'), (58, -88.3, -4, 'open')]; CARL, CARW, CARH = 11.6, 2.9, 3.9
BENCHES = [(-9.6, -13.2, 90), (13.6, -9.6, 180), (-13.4, 9.6, 0), (9.8, 13.4, -90)]   # beside the square
TREES = [(-100, -34, 1.0), (-96, 40, 1.15), (-47, 41, .9), (18.5, -31, 1.0), (100, 34, 1.05), (103, -38, .9), (-50, -58, 1.1), (54, 62, .95), (-13.5, 41, .8), (62, -52, 1.0), (-84, 78, 1.2), (88, 84, 1.1), (-104, -80, 1.0), (97, -88, .95), (10, 108, 1.0), (-28, 112, 1.1), (30, -112, 1.1)]
MASTS = [(-90.5, -11.2), (-40.6, -27.7), (43.3, -27.7), (91.5, 11.2), (43.3, 33.7), (-40.6, 25.7)]   # telegraph poles, wires between them stay over 12 m or off the streets
# things people left standing outside: kind, x, z, turn (degrees, 0 = its front to +z), width, depth, height. They never move
YARD = [('deadcar', -84.4, -33.6, 24, 1.8, 4.5, 1.45), ('deadcar', -76.6, -36.6, -68, 1.8, 4.5, 1.45), ('tyrepile', -77.8, -28.2, 0, 1.5, 1.3, 1.1), ('steelrack', -66.0 - 7.6, -28.0, 180, 2.6, .9, 2.0), ('logs', -39.6, 61.5, 90, 7.0, 2.6, 2.0), ('planks', -39.4, 72.0, 84, 4.4, 1.5, 1.3), ('planks', -36.6, 77.8, 4, 4.4, 1.4, .9), ('logs', -27.5, 81.2, 3, 6.4, 2.1, 1.5),
        ('hay', -91.2, 24.0, 90, 3.8, 1.5, 1.3), ('trough', -89.6, 17.6, 90, 2.4, .8, .62), ('outhouse', -72.0, 36.6, 10, 1.25, 1.3, 2.4), ('outhouse', 21.5, -33.2, -14, 1.25, 1.3, 2.4), ('pew', 20.0, -79.75, 180, 2.6, 1.0, 1.05), ('trunks', 37.0, -79.85, 180, 2.4, .9, 1.2), ('planter', -39.2, -12.35, 0, .8, .8, 1.3), ('planter', -28.8, -12.35, 0, .8, .8, 1.3), ('planter', 30.4, -12.35, 0, .8, .8, 1.3), ('planter', 39.6, -12.35, 0, .8, .8, 1.3),
        ('pipestack', 24.0, 75.2, 4, 5.6, 2.0, 1.3), ('gearpallet', 92.0, 19.2, 20, 1.9, 1.9, .8), ('steelrack', 90.0 + .2, 14.8, -90, 3.0, .9, 2.1), ('engine', 73.2, 31.4, 30, 1.3, 1.0, 1.15), ('drums', 91.0, -20.0, 90, 1.7, 1.5, .9), ('bigspool', 91.6, -24.4, 0, 1.7, 1.1, 1.7), ('bigspool', 91.9, -26.9, 14, 1.7, 1.1, 1.7), ('sacks', -12.6, -56.0, 80, 2.4, 1.3, .9), ('wagon', -52.8, -44.8, 28, 4.2, 1.9, 1.9), ('wagon', 63.5, 50.2, -35, 4.2, 1.9, 1.9), ('trough', 54.2, -30.0, 0, 2.2, .8, .62), ('woodpile', -62.6, 24.0, 180, 2.6, .8, 1.3), ('woodpile', -26.4, -22.0, 90, 2.6, .8, 1.3), ('bench', 53.4, 12.3, 180, 1.9, .6, .9), ('bench', -53.4, 12.3, 180, 1.9, .6, .9), ('phonebox', -29.6, 12.2, 180, 1.05, 1.05, 2.4), ('bigtable', 10.6, 84.6, 20, 2.4, 1.1, .8)]
def props():
    P = []; j = lambda i, s=.05: s * math.sin(i * 12.9898 + 4.1)
    def add(k, x, z, a=0, y=0): P.append(dict(k=k, x=round(x, 2), z=round(z, 2), a=round(a, 3), y=round(y, 2)))
    def many(k, L, ex=.0): [add(k, x, z, i * 1.3 + ex) if k == 'barrel' else add(k, x, z, a) for i, (x, z, *q) in enumerate(L) for a in [q[0] if q else j(i, .2)]]
    # behind the north row
    many('crate', [(-58.6, -30.6), (-57.2, -30.7), (-55.7, -30.5), (-31.4, -28.4), (-29.9, -28.6), (56.4, -30.4), (57.8, -30.6), (62.4, -30.9, .6), (77.4, -32.6)])
    add('crate', -57.9, -30.65, .1, 1.2); add('crate', 57.1, -30.5, -.08, 1.2)
    many('bigcrate', [(-52.0, -31.0, .1), (31.0, -28.8, -.08), (80.8, -33.3, .2), (33.6, -28.9, .1)]); add('bigcrate', 32.3, -28.85, .02, 2.2)
    many('barrel', [(-82.5, -28.0), (-81.8, -28.1), (-82.2, -28.8), (-36.6, -27.9), (-37.35, -28.2), (39.2, -28.0), (39.95, -28.2), (89.2, -31.6), (90.0, -31.2)])
    # behind the south row
    many('crate', [(-59.5, 24.4), (-58.2, 24.6), (-33.6, 26.0), (-32.1, 26.2, .4), (33.0, 34.1), (34.4, 34.3), (55.2, 28.2), (56.5, 28.4)]); add('crate', 33.7, 34.2, .04, 1.2)
    many('bigcrate', [(-54.0, 24.9, .12), (39.6, 34.6, -.1), (83.0, 30.6, .15), (80.4, 30.7, -.05)]); many('barrel', [(-76.6, 32.2), (-75.9, 32.0), (-37.6, 26.0), (-38.5, 26.2), (76.4, 30.2), (75.7, 30.4), (76.1, 31.1), (60.6, 28.0)])
    many('cart', [(-85.0, 32.8, .4), (-39.0, -28.9, 1.2), (28.0, -29.0, -.3), (16.8, -81.3, .2), (33.5, -80.8, -.15), (-14.8, 77.0, 1.7), (-30.6, -54.6, .5)])
    # grain elevator, depot, sawmill, water works
    many('crate', [(-29.6, -60.4, 1.5), (-29.8, -61.8, 1.6), (-29.4, -66.8, 1.4), (13.2, -80.4), (14.6, -80.7), (-34.8, 60.6, 1.6), (-35.0, 62.0, 1.5)]); add('crate', -29.7, -61.1, 1.55, 1.2); many('bigcrate', [(-22.0, -73.0, .1), (-35.8, 68.0, .2), (9.2, -73.4, 1.5)]); many('barrel', [(-24.8, -72.6), (-24.1, -72.8), (30.8, 71.8), (31.4, 71.4), (29.8, 56.4)])
    many('tank', [(-91.0, -23.0, .3), (92.4, 26.0, 1.1), (-29.8, 76.6, .5)]); many('truck', [(-91.2, 5.9, .04), (95.6, -6.0, 3.18), (-6.1, 86.0, 1.62), (96.5, -31.0, 2.3), (-94.0, -34.5, .9)])
    # fences: yards behind the shops, with wide ways through
    for x0, z0, n, a in ((-104, -20, 3, 90), (-104, 20, 3, 90), (104, -17, 3, 90), (-66, -44, 3, 0), (70, 44, 4, 0), (30, 82, 3, 0), (-44, 80, 3, 90), (-46, -74, 4, 90)):
        for i in range(n): c, s = math.cos(R(a)), math.sin(R(a)); add('fence', x0 + c * 3.08 * i + j(i, .06), z0 - s * 3.08 * i, R(a) + j(i * 2, .05))
    for x, z, a in ((62.2, 9.6, 0), (91.8, -9.6, 1.0), (-92, 9.8, -1.2), (11.0, 28, .3), (-11, -48, .8), (11, 74, -.4)): add('pole', x, z, a)
    return P
def tight(b, x, y, t, w, d):
    """a box that stands closer to a wall than a person is wide reaches into that wall, so there is no slit behind it to be stuck in"""
    if abs(t / 90 - round(t / 90)) > .02: return x, y, w, d
    q = round(t / 90) % 2; hx, hy = (d / 2, w / 2) if q else (w / 2, d / 2); X, Y = BP[b]['w'] / 2 - T, BP[b]['d'] / 2 - T; x0, x1, y0, y1 = x - hx, x + hx, y - hy, y + hy; g = .72
    if -.2 < x0 + X < g: x0 = -X - .15
    if -.2 < X - x1 < g: x1 = X + .15
    if -.2 < y0 + Y < g: y0 = -Y - .15
    if -.2 < Y - y1 < g: y1 = Y + .15
    w2, d2 = x1 - x0, y1 - y0; return (x0 + x1) / 2, (y0 + y1) / 2, d2 if q else w2, w2 if q else d2
def tightout(x, z, t, w, d):
    """the same for things standing outside against a wall"""
    if abs(t / 90 - round(t / 90)) > .02: return x, z, w, d
    q = round(t / 90) % 2; hx, hz = (d / 2, w / 2) if q else (w / 2, d / 2); x0, x1, z0, z1 = x - hx, x + hx, z - hz, z + hz; g = .72
    for b in IDS:
        p = BP[b]; W, D = (p['w'], p['d']) if p['a'] in (0, 180) else (p['d'], p['w']); a0, a1, c0, c1 = p['x'] - W / 2, p['x'] + W / 2, p['z'] - D / 2, p['z'] + D / 2
        if x1 > a0 + .1 and x0 < a1 - .1:
            if -.05 < z0 - c1 < g: z0 = c1 - .15
            if -.05 < c0 - z1 < g: z1 = c0 + .15
        if z1 > c0 + .1 and z0 < c1 - .1:
            if -.05 < x0 - a1 < g: x0 = a1 - .15
            if -.05 < a0 - x1 < g: x1 = a0 + .15
    w2, d2 = x1 - x0, z1 - z0; return (x0 + x1) / 2, (z0 + z1) / 2, d2 if q else w2, w2 if q else d2
def solids():
    o = []
    def box(x, z, hw, hd, a, h, y0=0, b=None, n=''):
        q = dict(k='box', x=r3(x), z=r3(z), hw=r3(hw), hd=r3(hd), a=norm(a), h=r3(h))
        if y0: q['y0'] = r3(y0)
        if b: q['b'] = b
        o.append(q); NAMES.append((b or '') + ' ' + n)
    def rnd(x, z, r, h, b=None, n=''):
        q = dict(k='round', x=r3(x), z=r3(z), r=r3(r), h=r3(h))
        if b: q['b'] = b
        o.append(q); NAMES.append((b or '') + ' ' + n)
    NAMES.clear()
    for b in IDS:
        p = BP[b]
        for x, y, w, d, h, y0 in walls(b): X, Z = to_page(b, x, y); box(X, Z, w / 2, d / 2, R(p['a']), h, y0, b, 'wall')
        for q in S[b]['things']:
            for s in item_solids(q):
                if s[0] == 'o': u, v = rot(s[1], s[2], q[3]); X, Z = to_page(b, q[1] + u, q[2] + v); rnd(X, Z, s[3], s[4], b, q[0]); continue
                u, v = rot(s[0], s[1], q[3]); u, v, sw, sd = tight(b, q[1] + u, q[2] + v, q[3], s[2], s[3]) if q[0] not in ('carlift',) else (q[1] + u, q[2] + v, s[2], s[3]); X, Z = to_page(b, u, v); box(X, Z, sw / 2, sd / 2, R(p['a'] + q[3]), s[4] + (FLOOR if s[4] < 3 else 0), s[5], b, q[0])
    x, z, r, h = FOUNTAIN; rnd(x, z, r, h, n='fountain')
    for x, z in LAMPS: rnd(x, z, .16, 5.6, n='lamp post')
    x, z = PUMPS; box(x, z, 1.5, .5, 0, 1.9, n='gas pumps')
    for x, z, t in BENCHES: box(x, z, 1.0, .32, R(t), .9, n='street bench')
    for x, z in MASTS: rnd(x, z, .2, 12, n='telegraph pole')
    x, z = to_page('power', 5.4, 10.3); rnd(x, z, 1.15, 16, n='power house chimney')
    for x, z in ((12.2, -82.2), (-12.2, -89.8)): rnd(x, z, .12, 3.6, n='rail crossing sign')
    for q in YARD:
        for s in item_solids(q):
            if s[0] == 'o': rnd(q[1], q[2], s[3], s[4], n=q[0])
            else: u, v = rot(s[0], s[1], q[3]); X, Z, sw, sd = tightout(q[1] + u, q[2] - v, q[3], s[2], s[3]); box(X, Z, sw / 2, sd / 2, R(q[3]), s[4], n=q[0])
    for x, z, s in TREES: rnd(x, z, .28 * s, 4, n='tree')
    x, z = TOWER; [rnd(x + sx * 2.1, z + sz * 2.1, .26, 11, n='water tower leg') for sx in (-1, 1) for sz in (-1, 1)]; rnd(x, z, .3, 11, n='water tower pipe')
    for x, z, t, k in CARS:
        if k == 'closed': box(x, z, CARL / 2, CARW / 2, R(t), 4.6, n='box car')
        else:
            c, s = math.cos(R(t)), math.sin(R(t)); at = lambda u, v: (x + c * u + s * v, z - s * u + c * v); g = 1.5
            for u, v, hw, hd in ((-CARL / 2 + .07, 0, .07, CARW / 2), (CARL / 2 - .07, 0, .07, CARW / 2)): box(*at(u, v), hw, hd, R(t), CARH, n='open box car')
            for sv in (-1, 1):
                for su in (-1, 1): box(*at(su * (g + CARL / 2) / 2, sv * (CARW / 2 - .06)), (CARL / 2 - g) / 2, .06, R(t), CARH, n='open box car')
    return o
NAMES = []
def fronts():
    o = []
    for b in IDS:
        p, s = BP[b], S[b]; a = R(p['a']); X, Z = to_page(b, 0, -p['d'] / 2 + T / 2); dx, dw, dh = s['door']; DX, DZ = to_page(b, dx, -p['d'] / 2 + T / 2); HX, HZ = to_page(b, dx - dw / 2, -p['d'] / 2 + T * .42)
        o.append(dict(id=b, x=r3(X), z=r3(Z), hw=r3(s['fw'] / 2), hd=r3(T / 2 + .06), a=norm(a), h=r3(min(s['fh'], p['h'])), door=dict(x=r3(DX), z=r3(DZ), a=norm(a), w=dw, h=dh, hx=r3(HX), hz=r3(HZ), turn=1)))
    return o
def loot():
    o = []
    for b in IDS:
        for k, x, y, z, t in S[b]['loot']: X, Z = to_page(b, x, y); o.append(dict(b=b, x=r3(X), y=r3(FLOOR + z), z=r3(Z), a=norm(R(BP[b]['a'] + t)), k=k))
    return o
def page():
    o = dict(about='metres; page x right, y up, z toward the viewer; turns in radians, 0 faces +z, 90 degrees faces +x. h = height of the top over the ground, y0 = bottom. fronts.door.hx,hz = the hinge of node d_<id>. open_loot = the open box car', size=PLAN['size'], radius=PLAN['radius'], pad=dict(x=0, z=0, size=80),
        solids=solids(), fronts=fronts(), loot=loot(), floors=[dict(b=b, y=FLOOR) for b in IDS], props=props(), lamps=[])
    for b in IDS:
        for x, y, z in S[b]['lamps']: X, Z = to_page(b, x, y); o['lamps'].append(dict(x=r3(X), y=r3(z), z=r3(Z), b=b))
    x, z, t, k = CARS[2]; c, s = math.cos(R(t)), math.sin(R(t)); o['open_loot'] = [dict(x=r3(x + c * u + s * v), y=.12, z=r3(z - s * u + c * v), a=norm(R(t) + e), k=q) for q, u, v, e in (('crate', -4.6, .2, 1.5), ('crate', 4.7, -.3, -1.6), ('toolbox', -2.7, -.8, .2))]; o['open_floor'] = dict(x=x, z=z, hw=CARL / 2, hd=CARW / 2, a=norm(R(t)), y=.12); return o
def save(p): o = page(); s = json.dumps(o); s = s.replace('}, {', '},\n{').replace('], "', '],\n"'); open(p, 'w').write(s); return o
if __name__ == '__main__': os.makedirs(OUTD, exist_ok=True); o = save(OUTD + '/town.json'); print(len(o['solids']), 'solids', len(o['loot']), 'loot', len(o['props']), 'props', len(o['lamps']), 'lamps', os.path.getsize(OUTD + '/town.json') // 1024, 'KB')
