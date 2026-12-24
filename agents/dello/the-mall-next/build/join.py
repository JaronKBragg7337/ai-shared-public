# takes the builder's newest building files and everybody's finished things into this copy. python build/join.py
import json,os,shutil,glob
H=os.path.dirname(os.path.abspath(__file__)); N=H+'/../site/mall/'; O=H+'/../../the-mall-outside/site/mall/'; ST=H+'/../../the-mall-stock/'
n=0; XMAS={q['id'] for q in json.load(open(H+'/../stock/christmas.json',encoding='utf8'))}
def cp(a,b):
    global n
    if not os.path.exists(b) or os.path.getmtime(a)>os.path.getmtime(b) or os.path.getsize(a)!=os.path.getsize(b) and '/get/' not in b.replace(os.sep,'/'): os.makedirs(os.path.dirname(b),exist_ok=True); shutil.copy2(a,b); n+=1
import sys
def building():
    for f in glob.glob(O+'assets/core/*'): cp(f,N+'assets/core/'+os.path.basename(f))
    for f in('sealed.webp','wbox.webp','hedge.webp'): cp(O+'assets/tex/'+f,N+'assets/tex/'+f)
    rd=lambda p:open(p,encoding='utf8',newline='').read().replace('\r\n','\n')
    for f_ in('outside.js','yard.js','windows.js'): open(N+'js/'+f_,'w',encoding='utf8',newline='\n').write(rd(O+'js/'+f_))
    w=rd(O+'js/wareplace.js'); a_='[-28.7,112.4],[-29.8,118.7],[1.3,116]]'      # the paths round the fairground as it is laid out in ware.py
    assert w.count(a_)==1 or '[-20.6,88]' in w; w=w.replace(a_,'[-28.7,111.6],[-36,111],[-11.4,115],[-11.4,122],[1.3,116],[1.6,122],[-15,96.6],[-5,96.6],[-15,107.4],[-5,107.4],[-20.6,88],[3.4,106.4]]').replace('[2.6,90.6],[9.3,86.4]','[2.4,91.2],[2.2,86.2]')
    w=w.replace('[1.6,122],','[1.6,122],[-12.4,126.2],') if '[-12.4,126.2]' not in w else w      # behind the sky wheel
    w=w.replace('[3.4,106.4]].map','[3.4,106.4],[-21.5,111.7],[-29.5,118.7],[-29.5,126.9],[-37.3,118.7],[-37.3,111],[-37.3,126.9],[-33.4,118.7],[-33.4,126.9],[1.3,114.6],[1.3,120.5],[1.2,127]].map')      # the strip along the far fence
    w=w.replace("web(Y,'backlot',9.6);p.node.backlot","web(Y,'backlot',9.6);{const F=[[-22,127.8],[-14,127.8],[-6,127.8]].map(q=>put(...q,-.05));let q=Y.at(-9);for(const f of[...F,Y.at(-1),Y.at(-2)]){link(q,f);q=f;}}/* behind the coaster */p.node.backlot")
    open(N+'js/wareplace.js','w',encoding='utf8',newline='\n').write(w)
    s=rd(O+'js/ware.js')
    P=[(" let open=0,to=0,away=0,look=0,seen='',tick=0;"," /* a Triangle doorway can lead in here: it waits until there is something to see */M.notYet=(x,y,z)=>!!W.at(x,y,z)&&!(S&&!S.wait);let kept=null;\n let open=0,to=0,away=0,look=0,seen='',tick=0;"),
     ("  before(dt){","""  // the second drawing, from the far side of a Triangle doorway. q = where that is, null = done
      view(q){if(!q){if(kept){for(const[o,v]of kept)o.visible=v;kept=null;}return;}const at=W.at(q.x,q.y,q.z),K=st.yard,L=[];const put=(o,v)=>{if(o&&o.visible!==v){L.push([o,o.visible]);o.visible=v;}};if(S&&!S.wait){put(S.g,!!at);put(S.b,at==='ware'||at==='back');}put(sh,open<.999||!!at);const mall=!at||at==='pas';if(mall!==(st.parts.hall?.g.visible??mall))for(const n of['hall','roof','low','up'])put(st.parts[n]?.g,mall);if(!at&&hid){put(st.parts.out?.g,true);st.parts.out?.g.traverse(o=>{if(o.isMesh)put(o,true);});if(K){put(K.G.all,true);put(K.G.main,true);}}kept=L;},
      before(dt){"""),
     ("if(at||look>.35||low&&d<4.5)want(M);","const n2=M.alsoNear,far=n2&&W.at(n2[0],n2[1],n2[2]);if(at||look>.35||low&&d<4.5||far)want(M);"),
     ("if(at||low&&y>14&&Math.abs(x)<10)away=0;","if(at||far||low&&y>14&&Math.abs(x)<10)away=0;")]
    for a,b in P:
        if b in s: continue
        assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
    open(N+'js/ware.js','w',encoding='utf8',newline='\n').write(s)
if '--items' not in sys.argv: building()
HOLD=set()      # same list as ware.py: kept off the shelves, so their files stay in the stockroom
LOOKONLY={q['id'] for f in glob.glob(ST+'*/stock/*.json') if not f.endswith('moving.json') for q in json.load(open(f,encoding='utf8')) if not q.get('share')}      # these never get a download file
NO2=open(H+'/NO2').read().split() if os.path.exists(H+'/NO2') else []; WAIT={q['id'] for j in NO2 for f in glob.glob(ST+j+'/stock/*2.json') for q in json.load(open(f,encoding='utf8'))}      # still being made
for f in glob.glob(N+'get/*'):
    if os.path.basename(f).rsplit('.',1)[0] in LOOKONLY: os.makedirs(H+'/kept',exist_ok=True); os.replace(f,H+'/kept/'+os.path.basename(f)); print('  look only, moved to build/kept:',os.path.basename(f))
for d in sorted(os.listdir(ST)):
    if not os.path.isdir(ST+d+'/site'): continue
    for sub in('assets/shelf','assets/thumb','get'):
        for f in glob.glob(ST+d+'/site/mall/'+sub+'/*'):
            if f.endswith('.usdz') and os.path.basename(f)[:-5] not in XMAS: continue
            if sub=='get' and os.path.basename(f).rsplit('.',1)[0] in LOOKONLY: continue
            if os.path.basename(f).rsplit('.',1)[0] in HOLD|WAIT: continue
            # the phone makes these itself (js/room.js)
            cp(f,N+sub+'/'+os.path.basename(f))
    for f in glob.glob(ST+d+'/build/meta/*.json'): cp(f,H+'/meta/'+os.path.basename(f))
print(n,'files taken')
# the rides: files with named parts stand in for the shelf files, and the numbers that move them
import json
_f='../the-mall-stock/fair/'; _r=_f+'site/mall/assets/ride/'
if os.path.exists(_f+'stock/moving.json'):
    os.makedirs('site/mall/assets/ride',exist_ok=True); mv=json.load(open(_f+'stock/moving.json',encoding='utf8'))
    keep={}
    for k,v in mv.items():
        q={'seat':{a:v['seat'][a] for a in('part','at','look')}}
        if isinstance(v.get('path'),dict): q['path']={'points':[[round(c,3) for c in p] for p in v['path']['points']],'up':[[round(c,3) for c in p] for p in v['path']['up']]}
        keep[k]=q
        shutil.copyfile(_r+k+'.glb','site/mall/assets/shelf/'+k+'.glb')
    json.dump(keep,open('site/mall/assets/ride/moving.json','w'),separators=(',',':')); print('rides',len(keep),os.path.getsize('site/mall/assets/ride/moving.json')//1024,'KB')
