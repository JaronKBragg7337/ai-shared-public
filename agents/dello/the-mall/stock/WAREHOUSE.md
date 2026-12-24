# The Warehouse: bringing in everything we ever made
Jaron's idea for The Mall was "take every asset ever used in those worlds and put them in a shop". 199 things are in. 360 more are listed in `agents/dello/the-mall-inventory/jobs/<your job>.json`. They go into a new warehouse behind one of the mall's CREW ONLY doors: one aisle per job, shown together by world.
Read `HOW.md` in this folder first (the item tool, the list format, what "good" means). This page only adds to it.

## Your folder
Work ONLY in `agents/dello/the-mall-stock/<job>/` (made for you: `build/` holds the tools, `site/mall/` receives the files, `stock/<job>.json` is your list). Never write into `the-mall/`: it goes live from there.
`export MALL_TMP="C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/ware_<job>"`

## Getting the shapes
- A model file: `load(path)` in Blender. Things in `Projects/kingdom/pieces` have named plain materials the game paints itself: `w_kingdom.py` already has `piece()` and `paint()` for exactly that, plus `crisp()` and `candle()`.
- Built in a game's code: `build/grab.mjs` takes it out of the running page as a .glb with colours and pictures. Read its first lines. It can call one builder function (`use('./src/…/mesh.js')`) or take something from the running scene (`find('name')`). Three examples that work:
  - `node build/grab.mjs get /games/corner-cafe/ out.glb "const m=await use('./js/models.js'); return m.foodModel('pasta')"`
  - `node build/grab.mjs get /games/the-cosmos/ out.glb "const s=await use('./src/ship/shipTextures.js'),d=(await use('./src/ships/registry.js')).shipDef('courier'),V=(await use('./src/ships/visuals.js')).visualsFor('courier');const e=V.buildExterior(d.layout,s.makeShipMaterials({}),{tier:'high',remote:true,def:d,decal:null});V.applyNeutralPose(e);return e.root"`
  - `BASE=/games/parkworks/ node build/grab.mjs get blank out.glb "const a=await use('C:/…/parkworks-tycoon/src/world/AssetFactory.ts'),m=await use('C:/…/Materials.ts');const l=new m.MaterialLibrary();await l.ready;return new a.AssetFactory(l).createCarousel()"`
  - In Git Bash run `export MSYS_NO_PATHCONV=1` first, or it breaks the page paths. The site is already served at http://127.0.0.1:8787 (don't start or stop that server).
  - It tells you when a look was drawn by a shader and did not come along. Then put the right surface on in Blender.
- "Too rough, rebuild": build a new one with the shape kit (`rk.py`), true to the original's idea.
- Three.js things face +Z usually, and their up is Y (Blender's import handles the up). Turn them so the FRONT faces -Y in Blender.

## How good
People walk up to these on a phone and hold them. At arm's length nothing should look like plain grey boxes: real surfaces (wood grain, cloth, worn metal, painted steel), soft edges where a real one has them, writing you can read. Many of these are already good; don't redo what is good. Spend your time where it shows most.
Keep the look of the world it comes from. A thing from a cartoon game may stay a cartoon.
**Pace:** batches. Export or load many, make many in one Blender run, look at a contact sheet of the shelf files, fix the bad ones, go on. Aim for two or three minutes a thing on average; a star item may take ten. Do the "ready" ones and the best-40 ones first.

## Weight
Shelf file: small things under 60 KB, furniture under 90 KB, vehicles, rides and buildings under 220 KB. Triangles: small 300 to 3,000, furniture to 5,000, vehicles and buildings to 12,000. `size=1024, shelf=512` for big things, `size=512, shelf=256` for small ones.
**Real size in metres.** If a thing is longer or taller than 14 m, ALSO decide: real size for the back lot outside (`"spot":"lot"`), or a display model about 2 to 3 m long (`"scale":"1:12"` in your list and in the words). Buildings and spaceships are usually nicest as display models; say which you chose.
`parts=True` for things that turn or roll (wheels, carousel, windmill), each piece's origin on its axle, and add `"spin":{"part":"name","axis":"z","rpm":4}` in the list for things that should turn by themselves.
Versions: a thing with several versions becomes one entry per version ONLY when a visitor would want them separately; otherwise pick the best two or three.

## Your list
As in HOW.md, with `"shop":"<your aisle id>"`, `"world":"<the world's name exactly as in the job list>"`, `"from"` and `"from_url"` from the job list, `"share"` true only when the job list says download yes. If download is unknown: make the item, set `share:false` and `"note"` with the reason.
`what` is one or two short, true, plain sentences a visitor would enjoy. Our own code-built things: maker "Heartbeat Observatory", license CC0 1.0, unless the job list says otherwise.
Aisle ids: castle, ships, inside, streets, fair, motors (same as the job names).

## Leave out
Anything about the creature, the pet (they stand in the Seam Room's scene: don't export them), family, court, health, money. Nothing from /worlds-lab/, and never mention that page. The glowing black box from the drone-truck series: skip, its episode isn't out. If something is a real person's face, skip it and say so. Real brands: remove or skip.

## The computer
Six of you share one graphics card and 32 GB: ONE Blender or ONE browser at a time each, close what you open, never stop a program by name. All graphics work must be finished by 2:30 in the morning (the news render needs the card until 8:15). If you are not done by then, stop cleanly and report what is left.
Save often: write your list after every batch, so nothing is lost if you are cut off.

## Report
Short: how many things and versions made, what you skipped and why, which ones are still weak, sizes of the biggest, the path of your contact sheets. No commits, pushes, posts or mail.

## Licences, settled at 8:50 PM
- License files now exist for The Tree, Heartbeat TV, Fable Survival, Rift Clash, Robot Evolution Lab, Origin Works, Air Vehicles, Circuit Sim, President Sim and the Touch episode: our own shapes from these are CC0, `share:true`. (Touch episode: leave its scene paintings out of the download.)
- The Necklace is the owner's book: everything from it is look-only. `share:false`, `"note":"From The Necklace, a story of ours. Look, but no download."`
- Open Building Institute Seed Home: their credit, their license (CC BY-SA), and say it was changed.
- MetaHuman people, Sol's house and cars, Real City: leave out of the item lists.
