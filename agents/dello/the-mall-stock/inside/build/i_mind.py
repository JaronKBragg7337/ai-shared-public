# MindGames: the printers that print printers, their robot, the terminals. Shapes from the page; colours of the lights put back, 300-triangle rounded bars made plain
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from i_common import *; from i_common import _py
CY,AMB='#38dcff','#ffa94a'; LIME,OR='#a8f531','#ff7b42'
def scr(name,lines,w,h,fg='#7df3ff',extra=''): return P(name,(0,0,0),.35,0,.85,img=text(lines,w,h,name+'.png',bg='#04161d',fg=fg,font='consolab.ttf',extra=extra))
def live(o,name,col,hot,scale,stretch=None):
    """a light with something moving in it, not one flat colour"""
    if 'c' not in o.data.color_attributes: o.data.color_attributes.new('c','FLOAT_COLOR','CORNER')
    a=o.data.color_attributes['c']; a.data.foreach_set('color',list((*hx(col),1))*len(o.data.loops)); o.data.color_attributes.active_color=a; M(name,.25,var=.45,vs=scale,var2=(hx(hot),.50,.72,scale*.7),emit=.62,stretch=stretch); return setmat(o,bpy.data.materials[name])
def B3s(o): lo,hi=box(o); return len(o.data.polygons)<=2 and abs(lo[1]+2.77)<.006 and hi[2]<.65 and lo[2]>.2 and hi[0]<4.95
def noglass(obs): return drop(obs,[o for o in obs if alpha_of(o.data.materials[0])<.5])
@thing('mindgames-assembler-robot',(-.75,-1.5,.35),size=1024,shelf=384,tris_max=4800,ao_dist=.12)
def a():
    obs=raw('mg_robot'); glow(obs,[CY,AMB]); return [one(obs)]
def micro(child=True):
    obs=noglass(raw('mg_micro')); glow(obs,[CY,AMB])
    big=lambda o:len(o.data.polygons)>250
    obs=dice(obs,lambda o:big(o) and (o.name.startswith(('v0-1515','v0-hinged','v0-corexy-x-beam','v0-mgn7','v0-6mm'))),.002)
    obs=dice(obs,lambda o:big(o) and o.name.startswith(('part','fabricated')),.004)
    L=[o for o in obs if o.data.materials[0].name.startswith('MeshStandard') and box(o)[1][0]<.1 and abs(box(o)[0][2]-.06)<.02 and box(o)[0][1]<-.33]
    for o in L: lo,hi=box(o); obs.append(quad([(lo[0]+.01,lo[1]-.002,lo[2]+.008),(hi[0]-.01,lo[1]-.002,lo[2]+.008),(hi[0]-.01,lo[1]-.002,hi[2]-.008),(lo[0]+.01,lo[1]-.002,hi[2]-.008)],scr('mic',[('GEN 01',.30,.24,None),('PRINTING: GEN 02',.20,.55,None),('64%',.24,.82,'#ffc27a')],512,192)))
    return obs
@thing('mindgames-micro-fabricator',(-.8,-1.5,.5),size=1024,shelf=384,tris_max=5400,ao_dist=.12)
def a():
    obs=micro(); body=one(obs)
    # what is on the bed: a smaller one of itself, not finished yet
    act(body); bpy.ops.object.duplicate(); c=bpy.context.active_object; c.name='child'; slim(c,900); move([c],sc=.30,z=.2575); clip(c,2,.415); lo,hi=box(c)
    m=P('child',CY,.45,0,.35); setmat(c,m); k=S('lay'); k.m('x'); [k.box((lo[0]+hi[0])/2,(lo[1]+hi[1])/2,.2580,hi[0]-lo[0]+.02,hi[1]-lo[1]+.02,.003)]; l=k.build(); setmat(l,P('raft',AMB,.6)); return [one([body,c,l])]
@thing('mindgames-fabricator',(-.75,-1.5,.35),size=2048,shelf=640,tris_max=10000,ao_dist=.25)
def a():
    obs=noglass(raw('mg_fab')); glow(obs,[CY,AMB,'#dff6ff']); big=lambda o:len(o.data.polygons)>250
    obs=dice(obs,lambda o:big(o) and o.name.startswith(('one5-vertical','one5-frame','one5-y-','one5-moving','one5-x-','one5-chassis')),.004); obs=dice(obs,lambda o:big(o) and o.name.startswith(('world','part','one5-removable','one5-1005','one5-electronics','one5-bed','one5-insp')),.008)
    obs=dice(obs,lambda o:o.name.startswith('one5-layer-guide'),.008)
    obs=drop(obs,[o for o in obs if B3s(o)])
    for i,o in enumerate(sorted(nm(obs,'one5-layer-guide'),key=lambda o:box(o)[0][2])): live(o,'layer%d'%(i%2),('#1fa9d0','#0e6f96')[i%2],'#bdf4ff',12)
    obs.append(quad([(4.12,-2.746,1.955),(5.38,-2.746,1.955),(5.38,-2.746,2.045),(4.12,-2.746,2.045)],P('sgn',(0,0,0),.4,0,.5,img=text([('RECURSIVE FABRICATOR',.62,.5,None)],1260,90,'fabs.png',bg='#0a1216',fg='#eafcff',font='arialbd.ttf',extra="d.rectangle([0,0,8,90],fill=(56,220,255))"))))
    return tofloor([one(obs)])
@thing('mindgames-portal-terminal',(-.55,-1.5,.35),size=2048,shelf=640,tris_max=9000,ao_dist=.3)
def a():
    obs=noglass(raw('mg_portal')); obs=drop(obs,[o for o in obs if alpha_of(o.data.materials[0])<.5]); glow(obs,[CY,AMB]); big=lambda o:len(o.data.polygons)>250
    obs=dice(obs,lambda o:big(o) and o.name.startswith('part'),.008); live=nm(obs,'live-world')[0]; lo,hi=box(live); obs=drop(obs,[live])
    # the screen shows the next room, whose screen shows the next one
    extra="""
from PIL import ImageFilter
def room(im,box,depth):
    x0,y0,x1,y1=box; W=x1-x0; H=y1-y0; d=ImageDraw.Draw(im); acc=[(83,232,255),(255,79,216),(184,255,66)][depth%3]; dk=tuple(int(c*.07)+6 for c in acc); d.rectangle(box,fill=dk)
    cx,cy=x0+W*.5,y0+H*.44; ix0,iy0,ix1,iy1=x0+W*.27,y0+H*.17,x0+W*.73,y0+H*.68
    d.polygon([(x0,y1),(x1,y1),(ix1,iy1),(ix0,iy1)],fill=tuple(int(c*.16)+8 for c in acc)); d.polygon([(x0,y0),(x1,y0),(ix1,iy0),(ix0,iy0)],fill=tuple(int(c*.05)+4 for c in acc)); d.rectangle([ix0,iy0,ix1,iy1],fill=tuple(int(c*.11)+8 for c in acc))
    g=tuple(int(c*.5) for c in acc); lw=max(1,int(W/420))
    for i in range(11): t=i/10; d.line([(x0+W*t,y1),(ix0+(ix1-ix0)*t,iy1)],fill=g,width=lw)
    for i in range(6): t=(i/5)**1.9; yy=iy1+(y1-iy1)*t; xa=ix0+(x0-ix0)*t; xb=ix1+(x1-ix1)*t; d.line([(xa,yy),(xb,yy)],fill=g,width=lw)
    for q in ((x0,y0,ix0,iy0),(x1,y0,ix1,iy0),(x0,y1,ix0,iy1),(x1,y1,ix1,iy1)): d.line(q,fill=acc,width=lw*2)
    d.rectangle([ix0,iy0,ix1,iy1],outline=acc,width=lw*2)
    for s in (0,1): a=x0+W*(.17 if s==0 else .66); d.rectangle([a,y0+H*.66,a+W*.17,y0+H*.80],fill=tuple(int(c*.25)+10 for c in acc),outline=acc,width=lw)
    d.rectangle([x0+W*.33,y0+H*.72,x0+W*.67,y0+H*.755],fill=tuple(int(c*.3)+20 for c in acc),outline=acc,width=lw)
    n=(x0+W*.335,y0+H*.235,x0+W*.665,y0+H*.595); d.rectangle([n[0]-W*.014,n[1]-W*.014,n[2]+W*.014,n[3]+W*.014],fill=(16,20,24),outline=acc,width=lw*2)
    if depth<6 and W>24: room(im,n,depth+1)
room(im,(0,0,w,h),1)
"""
    f=text([],1536,888,'portal.png',bg='#000000',extra=extra); y=lo[1]-.004; obs.append(quad([(lo[0],y,lo[2]),(hi[0],y,lo[2]),(hi[0],y,hi[2]),(lo[0],y,hi[2])],P('portal',(0,0,0),.3,0,.8,img=f)))
    return tofloor([one(obs)])
@thing('mindgames-reality-key',(-.8,-1.5,.55),size=1024,shelf=512,tris_max=4600,ao_dist=.12)
def a(): obs=raw('mg_key'); glow(obs,[LIME,OR]); [live(o,'orb','#5fbf1c','#e6ff9a',9) for o in obs if T3([o])==180]; return tofloor([one(obs)])
@thing('mindgames-causality-relay',(-.75,-1.5,.4),size=1024,shelf=512,ao_dist=.25)
def a(): obs=raw('mg_relay'); glow(obs,[CY,AMB]); [live(o,'beam','#18a8d8','#d8fbff',16,(1,1,.18)) for o in obs if o.name.startswith('cross') and T3([o])<130 and box(o)[0][2]>1.3]; return tofloor([one(obs)])
if __name__=='__main__': main('mind')
