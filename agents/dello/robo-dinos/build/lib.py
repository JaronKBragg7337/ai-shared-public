# the steady address for games: site/lib/robots/1/ = the driving code by itself (the models and pictures stay in the lab's assets). Run after changing bot, world, fx, person, ground, mech, pad or sound.
import os,shutil,hashlib,re
R='site/lab/robo-dino-look/'; D='site/lib/robots/1/'; os.makedirs(D,exist_ok=True); h=hashlib.sha1()
for r,_,fs in sorted(os.walk(R+'assets')):
    if 'range_fake' in r or r.endswith('nb'): continue
    for f in sorted(fs): h.update(open(os.path.join(r,f),'rb').read())
for f in('js/again.js','js/bot.js','js/world.js','js/fx.js','js/person.js','js/ground.js','drive/js/mech.js','drive/js/pad.js','drive/js/sound.js'):
    s=open(R+f,encoding='utf8').read().replace("'../../js/","'./"); bad=re.findall(r"from '(\.\./[^']+)'",s); assert not bad,bad; open(D+os.path.basename(f),'w',encoding='utf8',newline='\n').write(s)
shutil.copytree(R+'vendor',D+'three_',dirs_exist_ok=True)
open(D+'robots.js','w',encoding='utf8',newline='\n').write('''// Heartbeat Observatory robots, steady address: https://heartbeatobservatory.com/lib/robots/1/robots.js
// Folder 1 only ever gets fixes that can't break a game already using it. Anything bigger goes in a new folder 2. How to use: README.md, example.html
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js'; import { DRACOLoader } from 'three/addons/loaders/DRACOLoader.js';
globalThis.HBV ??= "%s"; const HERE = new URL('.', import.meta.url).href, FILES = new URL('/lab/robo-dino-look/assets/', import.meta.url).href;
import { Mech } from './mech.js'; import { person, Person } from './person.js';
export { Mech } from './mech.js'; export { Pad } from './pad.js'; export { Fx } from './fx.js'; export { Worlds } from './world.js'; export { Contact, Mirror } from './ground.js'; export { Sound } from './sound.js'; export { U, wire, TOUGH } from './bot.js'; export { Person } from './person.js';
/** one loader for everything */
let L = null; export const loader = () => L ??= new GLTFLoader().setDRACOLoader(new DRACOLoader().setDecoderPath(HERE + 'three_/draco/'));
export const WHO = { rex: 'Rex', flyer: 'Flyer', trike: 'Trike', guest: 'Claude chat\\u2019s T. rex' }, WORLDS = FILES + 'worlds/';
/** a robot, ready to drive: await robot('rex', scene). big = the sharp version, for computers */
export const robot = (who, scene, { big = Math.min(innerWidth, innerHeight) > 700 } = {}) => Mech.load(who, { gltf: loader(), scene, base: FILES + 'dinos/', url: FILES + 'tries/chatrex.glb?v=' + HBV, name: WHO[who], big });
/** somebody to climb in: await rider(scene). Also pilot, guide, guest1, guest2, guest3 */
export async function rider(scene, n = 'rider') { const p = new Person(await person(FILES + 'people/', n, loader())); scene.add(p.o); return p; }
'''%h.hexdigest()[:8])
s=open(R+'drive/example.html',encoding='utf8').read()
s=s.replace('"three":"/lab/robo-dino-look/vendor/three/build/three.module.min.js","three/addons/":"/lab/robo-dino-look/vendor/three/jsm/"','"three":"/lib/robots/1/three_/three/build/three.module.min.js","three/addons/":"/lib/robots/1/three_/three/jsm/"')
a=s.index("import * as THREE from 'three';"); b=s.index("const WHO ="); s=s[:a]+"import * as THREE from 'three'; import { robot, loader, Pad, Worlds, Fx, WORLDS } from '/lib/robots/1/robots.js';\n"+s[b:]
s=s.replace(", gltf = new GLTFLoader().setDRACOLoader(new DRACOLoader().setDecoderPath(L + 'vendor/draco/'))","").replace("new Worlds(R, scene, L + 'assets/worlds/')","new Worlds(R, scene, WORLDS)").replace("worlds.load('plain', 2, gltf)","worlds.load('plain', 2, loader())")
s=re.sub(r"const m = await Mech\.load\([^\n]+\n","const m = await robot(WHO, scene);\n",s).replace('How it works: BOTS.md, "Put a robot in any game".','How it works: README.md next to this file.'); assert ' L +' not in s and 'gltf' not in s,s; open(D+'example.html','w',encoding='utf8',newline='\n').write(s)
print('lib ready',sorted(os.listdir(D)))
