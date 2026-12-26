import json,copy
S='C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/wt-render/render/scenes/bottle-sand-phone.json'
d=json.load(open(S)); e0=json.load(open('C:/Users/lilli/Projects/hb-render/scenes/bottle-sand-phone.json'))
for k in d:
    if d[k]!=e0.get(k): print('site copy differs in',k,json.dumps(d[k])[:200],'|',json.dumps(e0.get(k))[:200])
def save(n,sand={},**k):
    e=copy.deepcopy(d); e['fluid']['sand'].update(sand); e['fluid'].update(k); json.dump(e,open(f'out/bottle/{n}.json','w'))
new=dict(absorbRate=28.0,soakSaturation=0.5,deposit=0.07,trail=0.06); sp=dict(minSpeed=0.2,probability=0.1,up=0.9,sideways=0.5,extra=12000); va=dict(iso=0.3,varied=dict(stretchSpeed=0.4,film=0.4))
save('A',new); save('B',new,cohesion=0.004,splash=sp,surface=va); save('C',dict(new,deposit=0.12),cohesion=0.004,surface=va)
save('D',dict(new,infiltrationTau=0.05),cohesion=0.004,splash=sp,surface=va)
save('E',dict(new,infiltrationTau=0.02,repellency=0.0,deposit=0.12),cohesion=0.004,splash=sp,surface=va)
save('F',dict(new,infiltrationTau=0.03,deposit=0.2,absorbRate=36.0),cohesion=0.004,splash=sp,surface=va)
