# The Defender: the shared motions. Same maths and same reference body as the Mall's (../the-mall/build/moves.py, only read, never written), plus the courtroom's own.
#   python moves.py      ->  ../site/lab/the-defender-3d/a/people/moves.json + moves.bin
import sys,os; sys.dont_write_bytecode=True; HERE=os.path.dirname(os.path.abspath(__file__)).replace('\\','/'); sys.path.insert(0,HERE+'/../../the-mall/build'); DST=HERE+'/../site/lab/the-defender-3d/a/people/'
import moves as m; from moves import *
KEEP='stand stand2 walk carry hold sit sit_eat drink wave point type talk offer guard laugh cheer'.split(); C={k:m.C[k] for k in KEEP}; HM={}
bump=lambda t,a,b,c,d:key(t,(0,0),(a,0),(b,1),(c,1),(d,0),(1,0)) if a>0 else key(t,(0,1),(c,1),(d,0),(1,0))
FEET=dict(ll=ft_(.40,x=.115,yaw=7,kout=.10),lr=ft_(.43,x=.12,yaw=9,kout=.11)); PALM=dict(hand=(-.30,-.20,1),palm=(-.10,-1,-.22),el=(.8,-.6,-.55))
def S(t,**o): k=dict(hip=(.003*s_(t),SEAT+SB,-.06),pp=-5,lean=4+.8*br(t),shrug=.6*br(t),head=(2+.8*s_(t),2.5*s_(t+.1)),roll=.8*s_(t+.3),al=at(g=(.115,.672,.215),**PALM),ar=at(g=(.105,.672,.195),**PALM)); k.update(FEET); k.update(o); return pose(**k)
# ---- sitting
C['sit_still']=(60,8.0,1,'lap','seat',S)
def write(t):
    w=t*9; on=1-bump(t,.62,.68,.84,.90); q=.5+.5*c_(t*1.0); x=lerp(.05,-.045,(t*3)%1) if on>.5 else .0; return S(t,pp=-2,lean=10,head=(17*on+4,3*on-2),al=at(g=(.075,.705,.255),hand=(-.50,-.05,1),palm=(-.15,1,-.25),el=(.85,-.8,-.3)),ar=at(g=(.035+x*.6,.742+.0035*s_(w)*on+.012*(1-on),.275+.006*c_(w*1.3)*on),hand=(-.42,-.42,.9),palm=(-.72,-.62,.1),el=(.95,-.7,-.4)))
C['sit_write']=(72,7.2,1,'lap','seat',write)
C['sit_lean']=(60,7.0,1,'lap','seat',lambda t:S(t,pp=5,lean=20+1.2*br(t),head=(5,2*s_(t)),al=at(g=(.075,.655,.40),hand=(-.62,-.10,.8),palm=(-.55,-.75,-.2),el=(.9,-.35,-.6)),ar=at(g=(.055,.668,.415),hand=(-.62,-.10,.8),palm=(-.55,-.75,-.2),el=(.9,-.35,-.6))))
HM['sit_lean']=dict(flat_l=.25,flat_r=.25)
C['sit_arms']=(60,8.0,1,'body','seat',lambda t:S(t,pp=-8,lean=2+.9*br(t),head=(1,3*s_(t)),al=at(w=(-.075,.868+.004*br(t),.205),hand=(-1,.10,-.20),palm=(-.12,-.25,-1),el=(1,-.62,-.05)),ar=at(w=(-.055,.838+.004*br(t),.262),hand=(-1,.24,-.30),palm=(-.18,-.25,-1),el=(1,-.62,.02))))
HM['sit_arms']=dict(flat_l=.4,flat_r=.4)
def table(t,a=0,b=0,**o): k=dict(pp=2,lean=9+.8*br(t),head=(3,2.5*s_(t)),al=at(w=(.155-.01*a,.788+.07*a,.405+.02*a),hand=(-.62,-.03+.5*a,.8),palm=(-.12-.5*a,-1+.5*a,0),el=(.95,-.42,-.45)),ar=at(w=(.135+.02*b,.790+.08*b,.415+.03*b),hand=(-.66+.35*b,-.03+.5*b,.8),palm=(-.12-.6*b,-1+.7*b,0),el=(.95,-.42,-.45))); k.update(o); return S(t,**k)
C['sit_table']=(60,7.5,1,'abs','seat',table); HM['sit_table']=dict(flat_l=.75,flat_r=.75)
C['sit_table_talk']=(66,6.0,1,'abs','seat',lambda t:table(t,.8*bump(t,.40,.50,.60,.74),bump(t,.05,.16,.34,.48)+.7*bump(t,.70,.78,.88,.97),head=(3+2*s_(t*3),4*s_(t)),roll=2*s_(t+.2))); HM['sit_table_talk']=dict(flat_l=.55,flat_r=.55)
# a vote: left forearm stays on the table, right hand straight up beside the head, held with a little life
def vote(t): return table(t,lean=5+.7*br(t),shrug=1.5+.5*br(t),side=2+.4*s_(t),head=(0,3*s_(t)),roll=1.*s_(t+.3),ar=at(w=(.265+.005*s_(t+.15),1.330+.006*s_(t*2),.130+.004*s_(t)),hand=(-.06+.05*s_(t+.1),1,.06),palm=(-.16+.05*s_(t+.4),0,1),el=(.85,-.9,.30)))
C['sit_hand']=(45,3.0,1,'abs','seat',vote); HM['sit_hand']=dict(flat_l=.75,flat_r=.8); SIDE={'sit_hand':dict(r='body')}          # the raised hand is measured from each person's own shoulders
def stalk(t):
    a=bump(t,.04,.14,.30,.42)+.75*bump(t,.62,.70,.82,.94); b=.8*bump(t,.34,.44,.54,.66); G=lambda q,x:at(g=(.105+x*q,.672+.155*q,.205+.075*q),hand=(-.30+.42*q,-.20+.50*q,1),palm=(-.10-.45*q,-1+1.35*q,-.22+.3*q),el=(.8,-.7,-.5)); return S(t,lean=6+1.6*a,head=(2+2.2*s_(t*3),4*s_(t)),roll=2*s_(t+.25),twist=3*(a-b),al=G(b,.03),ar=G(a,.05))
C['sit_talk']=(66,6.6,1,'lap','seat',stalk); HM['sit_talk']=dict(flat_l=.3,flat_r=.3)
def whisper(t): return S(t,pel=(0,0,0),pr=-3,side=-17+1.2*s_(t),lean=8,twist=9,head=(4+1.6*s_(t*3),24),roll=-7,al=at(g=(.15,.672,.225),**PALM),ar=at(w=(-.005,.985+.004*s_(t*2),.215),hand=(-.55,.95,.12),palm=(-.45,0,-.55),el=(.75,-1,.05)))
C['sit_whisper']=(48,4.5,1,'body','seat',whisper); HM['sit_whisper']=dict(flat_r=.7)
def steno(t):
    H=lambda o:max(0,s_(t*5+o))**2*(.35+.65*(s_(t*1.0+o)>-.6)); K_=dict(palm=(0,-1,-.1),el=(.75,-1,-.5)); return S(t,pp=-1,lean=5+.6*br(t),head=(3+3*bump(t,.5,.6,.72,.85),2*s_(t)),al=at(g=(.060,.762+.007*H(0),.395),hand=(-.22,-.16-.10*H(.2),1),**K_),ar=at(g=(.060,.762+.007*H(.4),.395),hand=(-.22,-.16-.10*H(.6),1),**K_),ll=ft_(.36,x=.15,yaw=10,kout=.22),lr=ft_(.38,x=.15,yaw=11,kout=.22))
C['type_steno']=(48,3.2,1,'abs','seat',steno); HM['type_steno']=dict(flat_l=.45,flat_r=.45)
# ---- getting up: the feet stay where they are, so the person ends one step in front of the chair (facts(name).rise says how far)
UPH=P0['pelvis'][1]-.012
def rise(t):
    f=key(t,(0,0),(.34,1),(.62,.75),(1,0)); u=key(t,(0,0),(.26,.02),(.86,1),(1,1)); z=key(t,(0,0),(.30,.42),(.80,1),(1,1)); a=key(t,(0,0),(.35,.15),(.95,1),(1,1)); L_=at(g=(lerp(.115,.235,a),lerp(.672,.83,a)+.04*math.sin(math.pi*a),lerp(.215,.40,a)+.10*math.sin(math.pi*min(1,a*1.4))),hand=(-.30*(1-a),-.20-.9*a,1-.75*a),palm=(-.10-.9*a,-1+a,-.22),el=(.8,-.6,-.55))
    return pose(hip=(0,lerp(SEAT+SB,UPH,u),lerp(-.06,.30,z)),pp=lerp(-5,0,t)+16*f,lean=lerp(4,1,t)+20*f,head=(2+2*f,0),al=L_,ar=L_,**{k:dict(v,ball=lerp(v['ball'],ZH+.115+.30,sm((t-.55)/.4)*0+sm((t-.45)/.5)),lift=0) for k,v in FEET.items()})
C['rise']=(25,1.6,0,'rise','rise',rise)
# ---- standing
def ftalk(t,am=1.):
    a=am*(bump(t,.03,.12,.28,.38)*.8+bump(t,.56,.63,.76,.87)); b=am*.85*bump(t,.30,.39,.50,.60); G=lambda q,x:at(g=(.165+x*q,1.035+.135*q,.235+.10*q),hand=(-.34+.62*q,.02+.38*q,1),palm=(-.85+.40*q,-.25+1.15*q,.05),el=(.6,-1,-.4)); return pose(**shift(t,.020),lean=1.5+1.8*a,twist=5*(a-b),head=(1.5+2.2*s_(t*3),5*s_(t)),roll=2*s_(t+.25),al=G(b,.05),ar=G(a,.07))
C['stand_talk']=(72,7.2,1,'body','plant',ftalk); HM['stand_talk']=dict(flat_l=.35,flat_r=.35)
C['stand_quiet']=(60,8.0,1,'body','plant',lambda t:pose(**shift(t,.012),lean=.6+.8*br(t),shrug=.5*br(t),head=(1,3*s_(t)),al=at(g=(-.006,.935,.205),hand=(-1,-.50,.32),palm=(-.25,-.1,-1),el=(1,-.6,-.35)),ar=at(g=(-.006,.950,.250),hand=(-1,-.50,.24),palm=(-.2,-.1,-1),el=(1,-.6,-.35))))
def spoint(t): u=key(t,(0,0),(.16,1),(.80,1),(1,0)); return pose(**shift(t,.010),twist=10*u,lean=1.5+2*u,head=(1,-4*u+2*s_(t)),al=ang(3,9,16),ar=at(w=(lerp(.24,.165,u),lerp(1.02,1.385,u)+.006*s_(t*2),lerp(.20,.50,u)),hand=(-.02*u,lerp(-.4,.015,u),1),palm=(-.62-.3*(1-u),-1*u,0),el=(.85,-1,0)))
C['stand_point']=(45,4.0,1,'free','plant',spoint); HM['stand_point']=dict(point_r=1.)
C['oath']=(60,6.0,1,'free','plant',lambda t:pose(**shift(t,.006),lean=.5+.7*br(t),shrug=.4*br(t),head=(-1,1.5*s_(t)),al=ang(4,9,15),ar=at(w=(.292,1.415+.003*br(t),.150),hand=(-.06,1,.02),palm=(-.10,0,1),el=(.75,-1,-.10)))); HM['oath']=dict(flat_r=1.)
if __name__=='__main__':
    recs,clips,hips,n0=[],[],[],0
    for nm,(n,secs,loop,hands,feet,fn) in C.items():
        for i in range(n):
            Q,D=fn(i/n if loop else i/(n-1)); hips.append(Q/HIPY)
            for b in BONES:
                q=mq(D[b]); k=int(np.argmax(np.abs(q))); q=q*(1 if q[k]>0 else -1); r=[int(round((q[j]*.70711+.5)*32767)) for j in range(4) if j!=k]; recs+=[r[0]|((k&1)<<15),r[1]|((k>>1)<<15),r[2]]
        clips.append(dict(name=nm,start=n0,frames=n,seconds=secs,loop=bool(loop),hands=hands,feet=feet,**({'hand':HM[nm]} if nm in HM else {}),**({'side':SIDE[nm]} if nm in SIDE else {}))); n0+=n
    for c in clips:
        if c['name'] in('walk','carry'): c['stride']=dict(walk=1.22,carry=.94)[c['name']]
    h=np.round(np.array(hips)*16384).astype(np.int16); r=np.array(recs,np.uint16); rr=lambda v,k=5:[round(float(x),k) for x in v]
    J=dict(about='Shared motions for the cast of The Defender. moves.bin: all turns (frames x bones x 3 uint16, smallest-three, world turn away from rest), then the hips (frames x 3 int16, /16384 = hip heights). Fitted to each body in js/people.js.',fps=15,frames=n0,bones=BONES,hipHeight=round(HIPY,5),clips=clips,ref=dict(P=[rr(P0[b]) for b in BONES],R=[rr(mq(R0[b])) for b in BONES],**MS),grip={s:dict(point=rr(HD[s]),palm=rr(PN[s])) for s in 'lr'},fit=dict(seat=SEAT,rise=[round(SEAT+SB,4),round(float(UPH),4),-.06,.30]))
    for f,b in(('moves.bin',r.tobytes()+h.tobytes()),('moves.json',json.dumps(J,separators=(',',':')).encode())): open(DST+f+'.new','wb').write(b); os.replace(DST+f+'.new',DST+f)
    print(len(C),'clips',n0,'frames bin',os.path.getsize(DST+'moves.bin')//1024,'KB json',os.path.getsize(DST+'moves.json')//1024,'KB','clash',[round(x,3) for x in(SB,HIPY,ZH,UA,LA,TH,CA)])
