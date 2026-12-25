"""Writes scenes/violin-room.json.  python scene.py [name] [key=value ...]   Plain settings only: what today's engine understands. New engine options are added by the 'new' switch, one name at a time."""
import json,sys
ROOT='C:/Users/lilli/Projects/hb-render-dello/'; W='assets/workshop/'; T='assets/textures/'
args=sys.argv[1:]; name=args[0] if args and '=' not in args[0] else 'violin-room'; kv=dict(a.split('=',1) for a in args if '=' in a); new=set(filter(None,kv.get('new','').split(',')))
def m(c,r=.5,tex=None,n=None,ns=1.,s=1.,rt=None,**k):
    d=dict(baseColor=list(c),roughness=r,uvScale=s)
    if tex: d['baseColorTexture']=tex if '/' in tex else W+tex+'.jpg'
    if n: d['normalTexture']=n if '/' in n else W+n+'_n.jpg'; d['normalStrength']=ns
    if rt: d['roughnessTexture']=rt if '/' in rt else W+rt+'.jpg'
    d.update(k); return d
SP=1/.24; varn=dict(clearcoat=1.,clearcoatRoughness=.09)
def fiddle(top,back): return dict(top=m(top,.42,'spruce','spruce',.35,SP,**varn),back=m(back,.40,'maple','maple',.35,SP,**varn),neck=m([c*.95 for c in back],.40,'maple','maple',.3,SP,**varn))
M=dict(
 plan=m((1.,1.,1.),.9,'plan'), gilt=m((.75,.55,.22),.35,metallic=1.), mote=m((.92,.88,.80),.9),
 plaster=m((1.42,1.33,1.18),1.,T+'white_plaster_02_diff_2k.jpg',T+'white_plaster_02_nor_gl_2k.jpg',.9,.45,T+'white_plaster_02_rough_2k.jpg'),
 floor=m((1.15,1.0,.86),1.05,'boards','board',.9,1.,'worn_r'), beam=m((.62,.55,.50),.9,'boards','board',1.2,1.), beech=m((1.05,1.,.95),1.15,'beech','board',.8,1.,'worn_r'), walnut=m((1.15,1.05,1.),.95,'walnut','board',.5,1.,'worn_r',clearcoat=.25,clearcoatRoughness=.3), boards=m((1.3,1.2,1.1),.8,'boards','board',.5,1.),
 paint=m((.150,.215,.185),.62,None,'paint',.5,2.2), sill=m((.70,.66,.57),.55,None,'paint',.45,2.2), frame=m((.72,.69,.61),.5,None,'paint',.45,2.6), dark=m((.012,.010,.009),.9),
 maple=m((1.,.98,.94),.62,'maple','maple',.5,SP), spruce=m((1.02,1.,.95),.62,'spruce','spruce',.5,SP), spruce_end=m((.92,.86,.78),.85,'spruce','spruce',.8,SP), maple_end=m((.86,.80,.72),.85,'maple','maple',.8,SP), shaving=m((1.08,1.,.88),.6,'spruce','spruce',.3,SP),
 ebony=m((.016,.013,.012),.32,rt=None), steel=m((.62,.61,.60),1.,rt='steel_r',s=5.,metallic=1.), brass=m((.80,.56,.24),1.15,rt='steel_r',s=4.,metallic=1.), copper=m((.80,.42,.26),1.1,rt='steel_r',s=4.,metallic=1.), iron=m((.055,.052,.05),.62,None,'paint',.4,6.), string=m((.70,.69,.68),.28,metallic=1.),
 linen=m((.92,.92,.92),.95,'linen','linen',.8,SP,sheen=.25), felt=m((.050,.105,.085),1.,None,'linen',.6,SP*1.4,sheen=.55,sheenTint=.8), leather=m((.150,.058,.026),.55,None,'paint',.5,5.,clearcoat=.3,clearcoatRoughness=.35), paper=m((.80,.73,.58),.9),
 glass=m((1.,1.,1.),.0,ior=1.5,transmission=1.), amber=m((1,1,1),.0,ior=1.42,transmission=1.,absorption=[5,20,62]), red=m((1,1,1),.0,ior=1.42,transmission=1.,absorption=[14,62,72]), honey=m((1,1,1),.0,ior=1.42,transmission=1.,absorption=[3,11,40]), dye=m((1,1,1),.0,ior=1.42,transmission=1.,absorption=[60,34,9]), glue=m((.34,.16,.04),.12), tea=m((.09,.028,.008),.05), mug=m((.66,.63,.55),.18,clearcoat=.6,clearcoatRoughness=.06), clay=m((.48,.21,.12),.92,None,'paint',.6,5.), soil=m((.045,.030,.020),1.), enamel=m((.035,.085,.070),.25,clearcoat=.8,clearcoatRoughness=.08), oxblood=m((.20,.026,.018),.3,clearcoat=.6,clearcoatRoughness=.12), wax=m((.80,.71,.52),.45), bristle=m((.10,.065,.035),.7), cord=m((.05,.045,.04),.8), pencil=m((.72,.42,.05),.4),
 leaf=m((.075,.17,.035),.48), stem=m((.13,.19,.06),.6), tree_leaf=m((.105,.20,.035),.55), bark=m((.11,.085,.065),.95), grass=m((.085,.105,.040),1.), blade=m((.15,.23,.055),.6), hedge_leaf=m((.075,.135,.035),.5),
 bookr=m((.23,.045,.035),.6,None,'linen',.4,8.), bookg=m((.05,.11,.065),.6,None,'linen',.4,8.), bookb=m((.05,.075,.14),.6,None,'linen',.4,8.), bookk=m((.035,.032,.03),.6,None,'linen',.4,8.), bulb=m((1.,.8,.5),.3,emission=[1,.6,.3]))
for k,v in (('v',fiddle((.80,.335,.055),(.74,.275,.045))),('v2',fiddle((.98,.56,.14),(.95,.50,.13))),('v3',fiddle((.36,.075,.022),(.33,.058,.018)))): M.update({k+'_'+q:x for q,x in v.items()})
for x in kv.get('off','').split(','): M.pop(x,None)
az=float(kv.get('az',-24)); S=dict(hbrender='0.2',name=name,description="A violin maker's workshop in late sun. Everything in it is our own geometry; wood grain from a CC0 scan (Poly Haven) and our own drawn grain.",units='meters',time=0,
 camera=dict(position=[3.35,1.52,-.25],target=[.80,1.04,-3.35],fov=float(kv.get('fov',44)),exposure=float(kv.get('ev',1.6))),
 environment=dict(hdri='assets/hdri/qwantani_late_afternoon_puresky_2k.hdr',rotation=216.1-az,intensity=1.,sampleDirect=False),
 lights=[dict(name='window',type='portal',position=[-.02,.99,-1.30],u=[0,1.49,0],v=[0,0,-2.75],intensity=1),
  dict(name='bulb',type='mesh',object='room',material='bulb',color=[1,.55,.23],intensity=float(kv.get('lamp',2.2))),
  dict(name='window-behind-us',type='rect',position=[1.2,.95,2.9],u=[1.7,0,0],v=[0,1.35,0],color=[.80,.90,1.],intensity=float(kv.get('fill',5.)))],
 materials=dict(none=dict(baseColor=[.5,.5,.5],roughness=1)),objects=[dict(name='room',type='model',src=W+kv.get('glb','room.glb'),materials=M)],render=dict(width=1600,height=900,samples=512,maxBounces=10,clamp=12))
look={}
if 'pick' in new: look['lightPick']=True; S['render'].update(clamp=60,clampIndirect=16)
if 'haze' in new: look['haze']=dict(density=float(kv.get('haze',.035)),forward=float(kv.get('fwd',.25)),beams=float(kv.get('beams',1)),color=[1.,.97,.92],box=[[0,0,-5.],[4.3,2.95,3.]],smooth=.55,passes=6)
if 'metal' in new: look['roughMetal']=True
if 'finish' in new: look['finish']=dict(curve='agx',contrast=float(kv.get('con',1.22)),saturation=float(kv.get('sat',1.18)),glow=.055,falloff=float(kv.get('fall',.30)),grain=.018,shadows=[.95,.99,1.06],lights=[1.03,1.,.95])
if 'thin' in new:
    for k,v in dict(linen=.42,leaf=.40,tree_leaf=.45,shaving=.40,paper=.10,plan=.12,mote=.5,blade=.40,hedge_leaf=.35).items(): M[k]['thin']=v
if 'coat' in new:
    for k,c,top,back in (('v',(.60,.235,.085),(1.,.93,.76),(1.,.92,.74)),('v2',(.74,.43,.165),(1.,.96,.82),(1.,.95,.80)),('v3',(.31,.082,.040),(1.,.90,.74),(1.,.88,.70))):
        for q in('top','back','neck'): M[k+'_'+q].update(baseColor=list(top if q=='top' else back),clearcoatTint=list(c),clearcoatRoughness=.07)
if 'wear' in new:
    def w(n,**k): M[n].update(k)
    dk=[.035,.026,.018]
    w('beech',wear=.42,wearColor=[.56,.38,.21],wearRoughness=.42,dirt=.75,dirtColor=dk,vary=.13,patches=.34,dust=.10); w('floor',wear=.35,wearColor=[.33,.22,.13],wearRoughness=.6,dirt=.6,dirtColor=[.03,.024,.018],vary=.20,patches=.40,dust=.16); w('walnut',wear=.34,wearColor=[.27,.155,.08],wearRoughness=.45,dirt=.5,dirtColor=dk,vary=.12,patches=.25,dust=.20); w('beam',vary=.18,patches=.35,dirt=.5,dirtColor=dk); w('boards',vary=.15,patches=.3)
    w('paint',wear=.46,wearColor=[.30,.22,.14],wearRoughness=.75,dirt=.4,dirtColor=[.045,.045,.035],vary=.07,patches=.22,dust=.15); w('frame',wear=.36,wearColor=[.40,.30,.19],wearRoughness=.8,dirt=.7,dirtColor=[.16,.13,.09],vary=.03,patches=.12,dust=.12); w('sill',wear=.45,wearColor=[.36,.26,.16],wearRoughness=.75,dirt=.7,dirtColor=[.14,.11,.08],patches=.18,dust=.35); w('plaster',dirt=.35,dirtColor=[.30,.25,.18],patches=.16)
    w('spruce_end',vary=.22,patches=.2); w('maple_end',vary=.20,patches=.2); w('shaving',vary=.22); w('spruce',vary=.05); w('maple',vary=.05); w('leaf',vary=.2); w('tree_leaf',vary=.3); w('blade',patches=.6); w('hedge_leaf',vary=.4,patches=.4); w('grass',patches=.7)
    w('brass',wear=.25,wearColor=[.95,.74,.40],wearRoughness=.22,dirt=.55,dirtColor=[.09,.055,.02],patches=.45); w('steel',patches=.35,vary=.08); w('iron',wear=.4,wearColor=[.22,.20,.18],wearRoughness=.35,patches=.3,dust=.2); w('copper',patches=.5,dirt=.5,dirtColor=[.10,.05,.03]); w('leather',wear=.55,wearColor=[.30,.14,.065],wearRoughness=.4,vary=.02,patches=.35); w('enamel',dust=.55,patches=.1,wear=.3,wearColor=[.05,.05,.05]); w('clay',patches=.3,dirt=.4,wear=.4,wearColor=[.60,.34,.22],wearRoughness=.95); w('ebony',dust=.05)
    for f in('v','v2','v3'):
        for q in('top','back','neck'): w(f+'_'+q,vary=.05,patches=.38)
    for b in 'rgbk': w('book'+b,wear=.5,wearColor=[.42,.32,.22],wearRoughness=.85,vary=.25,patches=.25,dust=.2)
views=dict(wide=dict(position=[3.35,1.52,-.25],target=[.80,1.04,-3.35],fov=44),bench=dict(position=[1.62,1.42,-1.62],target=[.66,.93,-2.72],fov=33,fstop=4.,focusDistance=1.42),wall=dict(position=[1.75,1.45,-2.9],target=[1.25,1.72,-5.],fov=38),plan=dict(position=[2.5,1.55,-3.3],target=[2.25,1.62,-5.],fov=34),garden=dict(position=[1.5,1.55,-1.6],target=[-1.,1.62,-3.7],fov=48))
S['camera'].update(views[kv.get('view','wide')])
if look: S['look']=look
json.dump(S,open(ROOT+'scenes/'+name+'.json','w'),indent=1); print(name,len(M),'materials')
