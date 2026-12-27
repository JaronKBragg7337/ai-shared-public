import sys,json,math,re;sys.path.insert(0,'build');from geo import *;from table import T,GROUPS
import os;os.chdir('data/raw');O=load('osm.json','osm2.json','osm3.json','around.json');os.chdir('../..')
out=[];bad=[]
def num(s): return float(s) if s.strip() else None
for l in T.strip().split('\n'):
    if not l.strip(): continue
    f=l.split('|')
    if len(f)!=15: bad.append((len(f),l[:90]));continue
    i,n,pl,co,g,src,sh,hn,hw,b,y,wh,who,say,wiki=f
    e=O.get(src);r=rect(e) if e else None
    if not e and re.match(r'^[wrn]\d',src): bad.append(('no outline',src,i));continue
    la,lo=(r['la'],r['lo']) if r else map(float,src.split(','))
    w,d=(map(float,b.split('x')) if b.strip() else (None,None));rot=0
    if r and r['w']>5:
        rot=r['r']
        if w and abs(w-d)>2 and (r['w']<r['d'])!=(w<d): rot=(rot+90)%180   # long side the way the outline says
    out.append(dict(id=i,n=n,p=pl,c=co,g=g,la=round(la,6),lo=round(lo,6),s=sh,h=num(hn),H=num(hw),w=w,d=d,r=round(rot,1),y=num(y),t=wh,by=who,x=say,k=wiki,o=1 if r else 0))
def auto(k,n,p,c,g,sh,w,d,h,y,t,by,x,wk):
    r=rect(O[k]);out.append(dict(id=k,n=n,p=p,c=c,g=g,la=round(r['la'],6),lo=round(r['lo'],6),s=sh,h=h,H=None,w=round(w or r['w'],1),d=round(d or r['d'],1),r=round(r['r'],1),y=y,t=t,by=by,x=x,k=wk,o=1,m=1,pn={'Meroë pyramid':'Meroë','Nuri pyramid':'Nuri','Jebel Barkal pyramid':'Jebel Barkal','Plaine Magnien pyramid':'Mauritius','Han family tomb':'Han tombs','Plaza of the Moon pyramid':'Teotihuacan','Casa Blanca pyramid':'Casa Blanca'}[n]))
used={l.split('|')[5] for l in T.split('\n') if '|' in l}
R={k:rect(e) for k,e in O.items()};c={}
for k,r in sorted(R.items(),key=lambda z:-z[1]['w']):
    if k in used or k[0]!='w': continue
    sq=r['d'] and .8<r['w']/r['d']<1.25 and r['fill']>.9;a=(r['la'],r['lo'])
    def no(s): c[s]=c.get(s,0)+1;return c[s]
    if sq and 16.934<a[0]<16.942 and 33.745<a[1]<33.752 and r['w']>=6: auto(k,'Meroë pyramid','North and South cemeteries, Meroë','Sudan','SD','nubian',0,0,round(r['w']*1.25,1),-100,'300 BC to AD 350','Kings and queens of Kush','One of about 200 pyramids around Meroë. They were pointier than Egypt\'s. In the 1830s a treasure hunter knocked the tops off dozens of them.','Pyramids of Meroë');no('meroe')
    elif sq and 16.934<a[0]<16.94 and 33.753<a[1]<33.76 and r['w']>=6: auto(k,'Meroë pyramid','Meroë','Sudan','SD','nubian',0,0,round(r['w']*1.25,1),-300,'from about 700 BC','People of Kush','One of about 200 pyramids around Meroë.','Pyramids of Meroë');no('meroe')
    elif sq and 18.5630<a[0]<18.5662 and 31.9150<a[1]<31.9175 and r['w']>25: auto(k,'Nuri pyramid','Nuri','Sudan','SD','nubheap',27,27,22,-450,'650 to 300 BC','Kings of Kush','One of a line of kings\' pyramids at Nuri, across the river from the holy mountain Jebel Barkal.','Nuri');no('nuri')
    elif 18.5379<a[0]<18.5386 and 31.8215<a[1]<31.8235 and r['w']>18: auto(k,'Jebel Barkal pyramid','Karima','Sudan','SD','nubian',12 if 0 else 0,0,20,-200,'about 200 BC','Kings and queens of Kush','These are some of the best kept pyramids in Sudan, right beside the holy mountain.','Jebel Barkal');no('barkal')
    elif -20.436<a[0]<-20.431 and 57.63<a[1]<57.652: auto(k,'Plaine Magnien pyramid','Plaine Magnien','Mauritius','OC','platform6',0,0,7,1850,'probably 1800s','Probably sugar cane workers','Stacked lava rocks, most likely from clearing sugar cane fields. Nobody wrote it down, so people still wonder.','');no('mauritius')
    elif 34.374<a[0]<34.379 and 108.68<a[1]<108.69 and r['w']>50: auto(k,'Han family tomb','Xianyang','China','AS','mound',0,0,15,-10,'about 10 BC','The Han royal family','One of the smaller tombs beside the emperors\'.','');no('han')
    elif 19.6970<a[0]<19.7006 and -98.8470<a[1]<-98.8430 and 30<r['w']<46: auto(k,'Plaza of the Moon pyramid','Teotihuacan','Mexico','MX','meso4',0,0,12,250,'about AD 250','The people of Teotihuacan','One of the smaller pyramids around the plaza in front of the Pyramid of the Moon.','Teotihuacan');no('teo')
    elif 13.9880<a[0]<13.9902 and -89.6735<a[1]<-89.6715 and r['w']>30: auto(k,'Casa Blanca pyramid','Chalchuapa','El Salvador','MX','mound',0,0,10,100,'about AD 100','The Maya','One of six pyramids at Casa Blanca. Some are still under the grass.','Casa Blanca, El Salvador');no('casablanca')
print(len(out),'places',c);print('PROBLEMS',bad)
import collections;print(collections.Counter(o['g'] for o in out));print(collections.Counter(o['s'] for o in out))
ids=[o['id'] for o in out];assert len(ids)==len(set(ids)),[k for k,v in collections.Counter(ids).items() if v>1]
from old import OLD,STAR
P=json.load(open('data/raw/p_fam.json',encoding='utf8'));F=[];miss=[]
for l in OLD.strip().split('\n'):
    f=l.split('|');k=f[0];v=P.get(k)
    if len(f)!=7 or not v or v[1] is None: miss.append(l[:60]);continue
    F.append(dict(id='o-'+re.sub('[^a-z0-9]+','-',f[1].lower().encode('ascii','ignore').decode()).strip('-'),n=f[1],c=f[2],g='OLD',b=f[3],y=num(f[4]),t=f[5],x=f[6],la=round(v[1],5),lo=round(v[2],5),k=v[0]))
print('old places',len(F),'missing',miss)
rank={k:i for i,k in enumerate(STAR)};out.sort(key=lambda o:(rank.get(o['id'],999),o.get('m',0)))
for o in out: o['z']=3 if rank.get(o['id'],999)<12 else 2 if o['id'] in rank else 0 if o.get('m') else 1
for o in out:
    for k in [k for k,v in o.items() if v is None or v=='']: del o[k]
GROUPS['OLD']=['Other ancient places','#f7efe0']
assert len({o['id'] for o in F})==len(F)
json.dump(dict(groups=GROUPS,list=out,old=F),open('site/lab/pyramids/data.json','w',encoding='utf8',newline='\n'),ensure_ascii=False,separators=(',',':'));print(os.path.getsize('site/lab/pyramids/data.json'))
print('no star match',[k for k in STAR if k not in {o['id'] for o in out}])
