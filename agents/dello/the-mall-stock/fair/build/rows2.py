# writes fair/stock/fair2.json and ships/stock/ships2.json: only for pieces whose shelf file and picture really exist
import json,os
R='C:/Users/lilli/AI-Shared/agents/dello/the-mall-stock/'; CC=dict(license='CC0 1.0',license_url='https://creativecommons.org/publicdomain/zero/1.0/'); HO='Heartbeat Observatory'
TREE=dict(shop='holiday',maker=HO,**CC,source='Built by our own code for The Tree, finished for The Mall',world='The Tree (Christmas game)',share=True,**{'from':'The Tree','from_url':None})
AR=dict(shop='fair',maker=HO,**CC,source='Built by our own code for The Arena, finished for The Mall',world='The Arena',share=True,big=True,kind='thing',**{'from':'The Arena','from_url':'/lab/arena/'})
RI=dict(shop='fair',maker='Jaron Bragg',**CC,source='Built by our own code for Rift Clash, finished for The Mall',world='Rift Clash',share=True,big=False,kind='toy',**{'from':'Rift Clash','from_url':'/lab/rift-clash/'})
CO=dict(shop='ships',world='The Cosmos',maker=HO,**CC,share=True,**{'from':'The Cosmos','from_url':'/games/the-cosmos/'})
F=[('tree-sled-gate','Sledding hill start gate',TREE,'The gate you ride through at the top of the long way down, in its real size. Two timber posts, a carved sign and a row of small flags.',dict(big=True,kind='building')),
('tree-snowy-log','Fallen log in the snow',TREE,'The old tree that lies across the hidden gap on the sledding hill. This piece is a little over four metres of it; the one on the hill is three times as long.',dict(big=True,kind='plant')),
('tree-snow-ramp','Snow ramp',TREE,'The hidden jump on the sledding hill, a bit smaller than the real one. Two sled tracks run up it and stop where you leave the ground.',dict(big=True,kind='thing')),
('tree-snowy-rocks','Snowy rocks',TREE,'Four of the rocks beside the sledding hill, with snow on top. In the game you steer around them.',dict(big=True,kind='thing')),
('rift-herald','The herald',RI,'A winged beast with ram horns and a gold collar. In Rift Clash it comes to the river before the great worm does.',{}),
('rift-blue-beast','Blue camp beast',RI,'It guards one of the camps in the woods of Rift Clash. River stones grow on its back, with light between them.',{}),
('rift-red-beast','Red camp beast',RI,'The other camp guard from Rift Clash, all thorns and embers.',{}),
('rift-super-minions','Two super minions',RI,'One for each team in Rift Clash. They only march when the other side has lost its crystal.',{}),
('rift-wards','Three wards',RI,'Little watching eyes you plant in the grass in Rift Clash, so your team can see who walks by. One for each team, and a pink one that finds the others.',{}),
('arena-low-wall','Plank wall',AR,'A low wall to duck behind in The Arena, braced from the back. Somebody has already been hit here.',{}),
('arena-ramp','Plank ramp',AR,'The wooden ramp from The Arena. Run up it, look over the top, and run back down.',{}),
('road-white-oak-short','Short white oak, model',dict(shop='motors',world='The Road',maker=HO,**CC,source='The Road trees.glb',share=True,big=False,kind='plant',scale='1:12',**{'from':'The Road','from_url':'/road/harvest/'}),'The third white oak from the woods in The Road, shorter than the other two, with one long low branch. One twelfth of its real size.',{})]
S=[('tv-news-truck-inside','Inside the news truck',dict(CO,world='Heartbeat TV and news',source='heartbeat-tv/pioneer-episode',big=True,kind='vehicle',**{'from':'Heartbeat TV and news','from_url':'/news/'}),'The front of the HBN news truck with one side taken off, in real size. Three screens show the signal, the track of the spacecraft and the sound.',{}),
('cosmos-valhalla-camp','Valhalla Camp, model',dict(CO,source='the-cosmos/src/worlds',big=True,kind='building',scale='1:32'),'The Archive hall on Callisto with its two listening dishes and the radio mast. In the game they stand further apart; the real mast is 26 metres tall.',{}),
('cosmos-crash-cabin','Crash cabin cut open, model',dict(CO,source='the-cosmos/src/opening/art.js',big=True,kind='vehicle',scale='1:16'),'The passenger cabin that comes down on Mars at the start of The Cosmos. One side is cut away so you can see the seats, the torn roof and the spilled luggage.',{})]
def write(rows,job,out,big):
    L=[]
    for id,name,base,what,x in rows:
        have=all(os.path.exists(R+job+q) for q in('/build/meta/%s.json'%id,'/site/mall/assets/shelf/%s.glb'%id,'/site/mall/assets/thumb/%s.webp'%id,'/site/mall/get/%s.glb'%id))
        if not have: print('NOT THERE',id); continue
        assert not any(c in name+what for c in '\u2013\u2014'),id; r=dict(id=id,name=name,what=what); r.update(base); r.update(x); L.append(r); m=json.load(open(R+job+'/build/meta/%s.json'%id)); print(id,m['size'],m['tris'],'tris',m['shelf_kb'],'KB shelf',m['get_kb'],'KB get')
    json.dump(L,open(R+out,'w',encoding='utf8'),indent=1,ensure_ascii=False); print(out,len(L))
write(F,'fair','fair/stock/fair2.json',0); write(S,'ships','ships/stock/ships2.json',0)
