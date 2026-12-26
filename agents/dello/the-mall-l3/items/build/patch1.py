import math
s=open('b_violin.py').read()
a="def wmesh(parts,name"
new='''def _boxfix():
    """the workshop's block leaves pin holes at its corners when the edges have a middle row: fan the corner out to every edge point"""
    import inspect; q=inspect.getsource(S.box); i=q.index("                for d in((1,0,0),(0,1,0),(0,0,1),(.577,.577,.577))"); j=q.index("    P=np.array(P); N=np.array(N); U=boxuv")
    q=q[:i]+"""                n=np.array((.57735,)*3)*S; P.append(S*(h-b)+n*b); N.append(n); W.append(wear); I=np.eye(3)
                for c in range(3):
                    for k in range(seg+1): t=k/seg*math.pi/2; n=(math.cos(t)*I[c]+math.sin(t)*I[(c+1)%3])*S; P.append(S*(h-b)+n*b); N.append(n); W.append(wear)
                    for k in range(seg): w=o+1+c*(seg+1)+k; x=(w,w+1,o); F.append(x if sx*sy*sz>0 else x[::-1])
"""+q[j:]
    exec(q,S.__dict__); B['box']=S.box
    if hasattr(V,'box'): V.box=S.box
_boxfix()
'''
if '_boxfix' not in s: assert s.count(a)==1; s=s.replace(a,new+a)
i=s.index("def jars(id):"); j=s.index("def gluepot(id):")
s=s[:i]+'''def jars(id):
    """varnish jars on a small tray. You look through the glass at the varnish: up to its level the jar has the varnish's colour, above it thin pale glass"""
    def jar(x,y,r,h,fill,col,lid='brass',brush=False,n=30):
        def f():
            zl=.004+h*.78*fill; t=.0022; ri=r*.80
            S.lathe(col,[(r*.86,0),(r-.0016,.0009),(r,.0036),(r,zl*.5),(r,zl)],None,n,.0004,wear=0); p=S.PARTS[-1]; z=p['P'][:,2]; y_=np.clip(z/zl,0,1); p['C']=np.array([.80,.72,.66])[None]*(1-y_[:,None])+np.array([1.25,1.42,1.6])[None]*y_[:,None]
            S.lathe('honeyline' if col!='dye' else 'glassup',[(r,zl),(r,zl+.0011)],None,n,.0001,wear=0)
            S.lathe('glassup',[(r,zl+.0011),(r,h*.80),(r*.985,h*.835),(r*.93,h*.868),(r*.85,h*.892),(ri,h*.915),(ri,h)]+([(ri-t*.5,h+.0008),(ri-t,h),(ri-t,h*.915),(r*.80,h*.868),(r-t,h*.80),(r-t,zl)] if lid is None else [(0,h)]),None,n,.0004,wear=0)
            if lid is None: S.lathe(col,[(r-t,zl),(r-t-.002,zl-.0006),(0,zl-.0008)],None,n,.0002,wear=0)
            else: S.lathe(lid,[(ri+.0004,h-.009),(ri+.0016,h-.0085),(ri+.0016,h+.0052),(ri+.0004,h+.0066),(ri*.80,h+.0072),(ri*.76,h+.0062),(0,h+.0062)],None,n,.0005)
            if brush: b=at(.002,.002,zl-.004,rx=14,ry=9); S.lathe('oxblood',[(0,.045),(.0036,.046),(.0042,.09),(.0030,.13),(.0042,.175),(.003,.1785),(0,.180)],b,12,.0006); S.lathe('brass',[(0,0),(.0046,0),(.0046,.018),(0,.018)],b@at(0,0,.030),14,.0004); S.lathe('bristle',[(0,0),(.0030,.004),(.0052,.018),(.0044,.032),(0,.033)],b,12,.0005)
        S.group(f,at(x,y,.010))
    J=[(-.098,.018,.034,.110,.86,'amber'),(-.022,.026,.030,.092,.74,'red'),(.046,.022,.026,.078,.84,'honey'),(.105,.020,.029,.100,.66,'dye','iron'),(.010,-.036,.021,.050,.72,'red',None,True),(-.056,-.038,.020,.058,.80,'honey'),(.078,-.036,.019,.054,.86,'amber')]
    def lab(x,y,r,z,w,h):      # paper that follows the glass
        n=9; a=np.linspace(-w/r/2,w/r/2,n); P=[];U=[];F=[]
        for q in a:
            for k in(0,1): P.append((x+math.sin(q)*(r+.0003),y-math.cos(q)*(r+.0003),z+h*k)); U.append((q*r*4,h*k*4))
        for i in range(n-1): k=i*2; F+=[(k,k+2,k+3),(k,k+3,k+1)]
        P=np.array(P); S.add('paper',P,np.column_stack([P[:,0]-x,P[:,1]-y,np.zeros(len(P))])/r,np.array(U),np.array(F),np.zeros(len(P)))
        for q0,z0,L_ in((-.36,.62,.72),(-.36,.36,.50)):      # two lines of ink
            a=np.linspace(q0*w/r,(q0+L_)*w/r,8); S.tube('dark',[(x+math.sin(q)*(r+.00035),y-math.cos(q)*(r+.00035),z+h*z0+math.sin(i*2.1)*h*.030) for i,q in enumerate(a)],.00045,n=4)
    def f():
        S.box('beech',(.300,.150,.010),at(0,0,0),.003,0); [S.box('beech',(.300,.009,.022),at(0,y,0),.003,0) for y in(-.0705,.0705)]; [S.box('beech',(.009,.133,.0215),at(x,0,0),.003,1) for x in(-.1455,.1455)]
        for q in J: jar(*q)
        for (x,y,r,h,*_),(w,k) in zip(J[:4],((.036,.024),(.032,.021),(.027,.018),(.030,.021))): lab(x,y,r,.010+h*.26,w,k)
    done(id,[wmesh(take(f),'jars',weld=4e-6)],size=1024,shelf=1024,q=84,ao=.45,ao_dist=.04,view=(-.6,-1.4,.8),boost={'paper':1.6}); peek(id,'close',(-.1,-.1,.4),2)
'''+s[j:]
if "'glassup':((" not in s:
    i=s.index("'glass':(("); s=s[:i]+"'glassup':((.52,.56,.53),.05,0,0,0),'honeyline':((.80,.52,.20),.08,0,0,0),"+s[i:]
a="[(0,.636),(.060,.6355),(.105,.633),(.135,.628),(.154,.6205),(.1665,.6105),(.1715,.6000),(.1705,.5915),(.1660,.5862),(.158,.5860)],None,44,.0006"
if a in s:
    pr=[(0,.6365),(.045,.6362),(.085,.6349)]+[(round(.112+.0600*math.cos(math.radians(d)),4),round(.6035+.0295*math.sin(math.radians(d)),4)) for d in(82,72,62,52,42,32,22,12,2,-8)]+[(.1690,.5930),(.1662,.5862),(.1630,.5825)]
    s=s.replace(a,'['+','.join('(%g,%g)'%p for p in pr)+'],None,44,.0002').replace("'*.1709'","'*.1713'").replace("'.5965,rz'","'.5985,rz'")
open('b_violin.py','w').write(s); print('b ok')
c=open('c_studio.py').read(); c=c.replace("dict(n=HPIC+'leat_n.webp',ns=.9)","dict(n=HPIC+'leat_n.webp',ns=.42)")
if 'q+1.4+180' not in c: c=c.replace("pol(3.60+.008,a+.0024,z+.0034,q+1.4)","pol(3.60+.008,a+.0024,z+.0034,q+1.4+180)").replace("T=pol(3.62,-.225,z,8)","T=pol(3.62,-.225,z,188)")
open('c_studio.py','w').write(c); print('c ok')
