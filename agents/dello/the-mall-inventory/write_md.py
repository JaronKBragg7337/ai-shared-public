import json, collections, os, re, glob, datetime
TOP = [
('tree-santa-sleigh', 'It is Christmas week, it is finished, and it sits outside our site where nobody shopping the mall can see it.'),
('tree-reindeer', 'The mall is short on animals, and this one goes with the sleigh.'),
('tree-toy-train', 'Real workshop toy, 556 triangles, drops straight on the toy shelf.'),
('tree-toy-bear', 'The toy shelf has no bear.'),
('tree-wrapped-presents', 'Twelve papers and shapes; the mall has two.'),
('tree-christmas-tree', 'Our dressed tree with its own ornaments and star.'),
('cosmos-courier', 'A complete spaceship at shelf weight today, and shoppers could walk inside it.'),
('cosmos-lifeboat', 'Small, stubby and full of character; lightest of the nine ships.'),
('cosmos-line-marshal', 'Sharp-looking escort cutter at 6,496 triangles.'),
('cosmos-hauler', 'The working truck of space, under 10,000 triangles.'),
('cosmos-kestrel', 'Descent ship with a passenger cabin inside.'),
('cosmos-meridian', 'The ship people live on in The Cosmos. The one to put in the window once slimmed.'),
('cosmos-survey-rover', 'The most detailed rover of all the ones counted, and at shelf weight.'),
('parkworks-carousel', 'A full amusement park is missing from the mall. Start here: it turns.'),
('parkworks-sky-wheel', 'Turns, lights up, reads from across a hall.'),
('parkworks-food-stands', 'Four stands that could also be used as mall kiosks.'),
('parkworks-fountain', 'A centre-of-the-hall piece at 6,868 triangles.'),
('tv-voyager-probe', 'Voyager with the golden record, made for our own TV episode.'),
('tv-pioneer-probe', 'Pioneer with its plaque; pairs with Voyager.'),
('tv-news-truck', 'HBN LIVE truck, 2,176 triangles, our own channel on the side.'),
('news-alien-joe', 'People meet him every morning on the news. He should be on a shelf.'),
('library-pine-tree', 'Full bark-and-needle pine with a 1,816-triangle light version already made.'),
('library-cabin', 'Whole textured log cabin, CC0, three detail levels.'),
('cafe-espresso-machine', 'The mall sells the latte but not the machine.'),
('cafe-range', 'Starts a kitchen aisle with the fryers, grills and ovens.'),
('cafe-pasta', 'One of eight cafe dishes the food shop does not have.'),
('road-log-loader', 'Finishes the logging set already in the mall; the boom swings.'),
('road-flatbed-truck', 'Same file and quality as the log truck on the shelf now.'),
('turkey-farm-windmill', 'Wheel turns, 680 triangles, completes the farm row.'),
('rustfall-buggy', 'Drivable in its game. Fine to show now; repaint it before adding a download.'),
('rustfall-mech', 'A five-metre walking mech you can climb into. Same repaint rule as the buggy.'),
('robot-mec-01', 'Life-size robot with 25 working joints.'),
('spectral-gt-rs', 'Our most detailed car by far, CC0, every part separate.'),
('kingdom-ox', 'Walks like the cart horse that is already in; finishes the farm pair.'),
('kingdom-king', 'The mall sells his crown but not him.'),
('datacenter-rack', 'Live blinking lights; nothing like it in the mall.'),
('seam-news-tv', 'A television that would play our real news in the store.'),
('seam-mixing-desk', 'Starts a music shop: desk, monitors, turntable, guitar.'),
('world2-animated-signs', 'Moving neon signs, useful for every shop front too.'),
('printer-machine', 'A machine that visibly builds things layer by layer.'),
]
S = 'C:/Users/lilli/Projects/heartbeat-observatory/'
SURF = [
('Kingdom surfaces', S + 'lab/kingdom/assets/tex', 'castle stone, thatch, old planks, dark and rough wood, clay plaster, velvet, linen, hessian, teddy wool, rushes, tapestry, estate and chequer cloths', 'Poly Haven CC0; tapestry, estate, badge and chequer pictures ours', 'yes'),
('Town Square surfaces', S + 'engine/hub/assets/textures', 'asphalt, bark, two bricks, concrete, grass, paving, planks, roof tiles, travertine', 'ambientCG CC0', 'yes'),
('Road surfaces', S + 'road/assets/tex', 'oak and oak leaf, bark, log ends, stacked boards, gravel, mud, rust, precast, parquet', 'made for The Road; same license as its models, CC0', 'yes'),
('Corner Cafe surfaces', S + 'games/corner-cafe/tex', 'asphalt, beige wall, white oak veneer, dark wood (floor tile, granite, marble, brick, herringbone and long tile are already samples in the mall)', 'Poly Haven CC0', 'yes'),
('Last Light surfaces', S + 'games/last-light/assets/tex', 'race asphalt, pit lane, brushed concrete, chain-link, road marks, worn paint, lawns, withered grass, mud', 'Poly Haven CC0 plus ours', 'yes'),
('Turkey Trouble ground', S + 'games/turkey-trouble/assets', 'stubble field, farm gravel, mud, grass, wet ground, autumn sky', 'Poly Haven CC0, blended by us', 'yes'),
('Render studio surfaces', S + 'render/assets/textures', 'dune sand, beach sand, white plaster, dirty carpet, worn wood floor', 'Poly Haven CC0', 'yes'),
('Tidemark and Prism surfaces', S + 'games/tidemark-72/assets', 'metal plate, smooth concrete, cloth, marble', 'Poly Haven CC0', 'yes'),
('World 2 ground and leaves', S + 'world2/assets', 'city grass, leaf card', 'ambientCG CC0, leaf card ours', 'yes'),
('Rustfall picture sheets', S + 'games/rustfall/textures', 'five sheets: metal, building, creature, terrain, industrial', 'industrial sheet: ambientCG CC0; the other four: license not established', 'unknown'),
('ModKit and Surface Lab materials', 'C:/Users/lilli/AI-Shared/projects/accumulation-sort/clones/surface-material-lab', 'material lab swatches, drawn in code', 'MIT, Jaron Bragg', 'yes'),
('Skies', 'C:/Users/lilli/Projects/hb-render/assets/hdri', 'clear day, mid morning and other whole-sky pictures', 'Poly Haven CC0', 'yes'),
]
SPR = [
('Last Light crowd', S + 'games/last-light/assets/props', 'crowd cards, stand cards, people sheet, two tree cards, grass cards', 'ours from MakeHuman (CC0); two shirts carry the MakeHuman logo', 'yes'),
('Last Light track banners', S + 'games/last-light/assets', 'signs.jpg, invented sponsor names, not checked against real brands', 'ours, CC0', 'yes, after a name check'),
('Kingdom hair and brow cards', S + 'lab/kingdom/assets/tex', 'hair and eyebrow strips for the people', 'MakeHuman CC0', 'yes'),
('Cosmos ship pictures', S + 'games/the-cosmos/assets/ships', 'one picture per ship, good as shelf cards or posters', 'ours, CC0', 'yes'),
('Rocket clouds and smoke', S + 'games/rocket', 'soft puffs drawn in code', 'ours, CC0', 'yes'),
('Deephaven pixel art', S + 'games/deephaven', 'whole bunker, people and gear drawn in code as pixels, no picture files', 'ours, CC0', 'yes'),
]
ASK = ['lab/pet', 'lab/seam-room/j', 'lab/hidden', 'live-systems/flies', 'pam-continuum', 'livi-organism', 'fly-school']
def npics(p):
    return sum(1 for r, _, fs in os.walk(p) for f in fs if f.lower().endswith(('.jpg', '.png', '.webp', '.hdr', '.exr'))) if os.path.isdir(p) else None
def write(items, here, mall_n):
    by = {i['id']: i for i in items}; assert len(TOP) == 40 == len({t[0] for t in TOP}), len(TOP)
    for t, _ in TOP: assert t in by, t
    for i in items: i['best_40'] = [t[0] for t in TOP].index(i['id']) + 1 if i['id'] in dict(TOP) else None
    Q = collections.Counter(i['quality'] for i in items); lq = collections.Counter(i['license_question'] or 'clear' for i in items); dl = collections.Counter(i['download'] for i in items)
    W = [i for i in items if i['kind'].startswith('world')]; T = [i for i in items if i not in W]
    counted = lambda L: sum(1 for i in L if i['triangles'])
    ver = lambda i: max(int((re.search(r'\((\d+)', i['name']) or [0, 1])[1]), len(i.get('variants', [0])))
    versions = sum(ver(i) for i in T)
    worlds = collections.OrderedDict()
    for i in items: worlds.setdefault(i['world'], []).append(i)
    surf = [dict(name=a, folder=p, pictures=npics(p), what=w, license=l, download=d) for a, p, w, l, d in SURF]; spr = [dict(name=a, folder=p, what=w, license=l, download=d) for a, p, w, l, d in SPR]
    for x in surf + spr: assert os.path.exists(x['folder']), x['folder']
    counts = dict(missing_total=len(items), things_for_a_shelf=len(T), whole_worlds=len(W), quality=dict(Q), ready_things=sum(i['quality'] == 'ready' for i in T), ready_things_measured=sum(i['quality'] == 'ready' and bool(i['triangles']) for i in T), license=dict(lq), download=dict(dl), per_world={k: len(v) for k, v in worlds.items()})
    json.dump(dict(made=datetime.date.today().isoformat(), how='build_missing.py from data/*.txt; numbers read from the files or counted by running the games own builders; nothing was looked at in a 3D viewer', counts=counts, items=items, surfaces=surf, sprite_sheets=spr, left_out_ask=ASK), open(here + '/missing.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    n = lambda x: f'{x:,}' if x else 'not counted'
    o = []; p = o.append
    p('# What the Mall does not have yet\n')
    p(f'Checked {datetime.date.today():%B %d, %Y}. The Mall holds {mall_n} items. **{len(items)} more entries are missing: {len(T)} things that could stand on a shelf and {len(W)} whole worlds** (a town or a landscape counts as one). Near-copies share one entry, so the {len(T)} things hold about {versions} versions. Full details, file paths and license proof for each: `missing.json`.\n')
    p('**How this was judged:** triangles, file sizes and surfaces were read from the files, or counted by running each game\'s own building code without a screen. Nothing was looked at in 3D. So "ready" means the numbers and code say it is finished, not that someone has seen it. Things marked "not counted" were judged from reading the code only. The site copy on this computer was a few commits behind the live one; the only extra model there is a newer pickup truck (road/assets/props/pickup.glb).\n')
    p('- **Ready:** shape and colour are finished; it still has to be turned into a mall file and slimmed.\n- **Needs work:** good shape, but wants surfaces, more detail, or cutting down (anything over about 15,000 triangles).\n- **Too rough:** a few boxes; rebuild it.\n')
    p('| | Things | Worlds | All |\n|---|---|---|---|')
    for q in ('ready', 'needs work', 'too rough, rebuild'): a = sum(i['quality'] == q for i in T); b = sum(i['quality'] == q for i in W); p(f'| {q.capitalize()} | {a} | {b} | {a + b} |')
    p(f'| **Total** | **{len(T)}** | **{len(W)}** | **{len(items)}** |\n')
    p(f'Of the {counts["ready_things"]} ready things, {counts["ready_things_measured"]} were measured and {counts["ready_things"] - counts["ready_things_measured"]} were judged from code only.\n')
    p('## Counts per world\n\n| World or game | Page | Missing | Ready | Needs work | Too rough | License question |\n|---|---|---|---|---|---|---|')
    for k, v in sorted(worlds.items(), key=lambda t: -len(t[1])):
        c = collections.Counter(i['quality'] for i in v); p(f"| {k} | {v[0]['where_live']} | {len(v)} | {c['ready']} | {c['needs work']} | {c['too rough, rebuild']} | {sum(bool(i['license_question']) for i in v) or ''} |")
    p('\n## The 40 best to bring in first\n\n| # | Thing | From | Triangles | State | Why |\n|---|---|---|---|---|---|')
    for k, (t, why) in enumerate(TOP, 1): i = by[t]; p(f"| {k} | {i['name']} (`{t}`) | {i['world']} | {n(i['triangles'])} | {i['quality']} | {why} |")
    p('\n## The rest, by world\n\nTriangles are for the main version when an entry has several.\n')
    for k, v in worlds.items():
        r = [i for i in v if not i['best_40']]
        if not r: continue
        p(f'### {k}\n')
        for i in r:
            bits = [n(i['triangles']) + (' triangles' if i['triangles'] else '')]
            if i['kind'].startswith('world'): bits.insert(0, 'world, not an item')
            if ver(i) > 1: bits.append(f'{ver(i)} versions')
            bits.append(i['quality'])
            if i['download'] != 'yes': bits.append('download ' + i['download'])
            note = re.sub(r'(^|; )not counted(; |$)', lambda m: '; ' if m.group(1) and m.group(2) else '', i['note'])
            p(f"- **{i['name']}** (`{i['id']}`): {', '.join(bits)}." + (f" {note[0].upper() + note[1:]}." if note else ''))
        p('')
    p('## Surfaces and flat picture sheets (short list)\n\n| Set | Folder | Pictures | What is in it | License | Download |\n|---|---|---|---|---|---|')
    for x in surf: p(f"| {x['name']} | `{x['folder'].replace('C:/Users/lilli/', '')}` | {x['pictures'] or 'drawn in code'} | {x['what']} | {x['license']} | {x['download']} |")
    p('\n**Flat picture sheets**\n\n| Set | Folder | What is in it | License | Download |\n|---|---|---|---|---|')
    for x in spr: p(f"| {x['name']} | `{x['folder'].replace('C:/Users/lilli/', '')}` | {x['what']} | {x['license']} | {x['download']} |")
    p('\n## Licenses that block a download\n\nThese can be shown in the Mall with credit. Do not add a download button until the question is answered.\n')
    g = collections.OrderedDict()
    for i in items:
        if i['license_question'] == 'blocks': g.setdefault((i['license'], i['license_evidence']), []).append(i)
    for (l, e), v in g.items(): p(f"- **{', '.join(i['name'] for i in v)}**: {l}. Proof: {e}.")
    p('\n**Paperwork only (ours to give away, but the proof is thin):**\n'); g = collections.OrderedDict()
    for i in items:
        if i['license_question'] == 'paperwork': g.setdefault(i['world'] if i['license'] != 'CC BY-SA 4.0' else i['name'], []).append(i)
    for w, v in g.items(): p(f"- **{w}** ({len(v)}): {v[0]['license_evidence'].split('; site rule')[0]}.")
    p('\nA one-line CC0 LICENSE file in each of those projects would close these.\n')
    p('## Left out, ask\n\nPrivate or paused as far as I could tell, so only the folder names are here:\n')
    for a in ASK: p(f'- `{a}`')
    p('')
    open(here + '/MISSING.md', 'w', encoding='utf8').write('\n'.join(o))
    print(json.dumps(counts, indent=1)); print('versions', versions)
