# stock/fixes.json: the rows of the six replaced things, taken from the mall's own lists, with only the words that had to change
import json,glob,os
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(H); W={
'olive-tree':dict(what="A young olive with a thick twisted trunk and narrow leaves, gray-green on top and pale underneath, in a stone pot."),
'road-hand-cart':dict(what="A platform cart with a worn plywood deck, rubber corners and four casters. The two at the front swivel."),
'desk-lamp':dict(what="A jointed arm lamp that bends over your work. It was made to clamp to a table, so we added the base."),
'long-sofa':dict(name="Long sofa, leather and woven fabric",what="A wide old-fashioned sofa with rolled leather arms, patterned woven seats and a row of fringed cushions."),
'claw-machine':{},
'summit-sports-coupe':dict(what="The low red coupe from Last Light. Its wheels are separate pieces, and you can see the seats through the glass.")}
rows={}
for f in glob.glob('C:/Users/lilli/AI-Shared/agents/dello/the-mall/stock/*.json'):
    d=json.load(open(f,encoding='utf8'))
    for x in (d if isinstance(d,list) else d.get('items',[])):
        if isinstance(x,dict) and x.get('id') in W: rows[x['id']]=x
out=[]
for i,w in W.items():
    if not os.path.exists(R+'/site/mall/assets/shelf/%s.glb'%i): continue
    m=json.load(open(H+'/meta/%s.json'%i)); o=json.load(open('C:/Users/lilli/AI-Shared/agents/dello/the-mall/build/meta/%s.json'%i)); out.append({**rows[i],**w}); print(i,'was',o['size'],o['tris'],o['shelf_kb'],o.get('parts'),'now',m['size'],m['tris'],m['shelf_kb'],m.get('parts'))
json.dump(out,open(R+'/stock/fixes.json','w',encoding='utf8'),indent=1,ensure_ascii=False); print(len(out),'in fixes.json')
