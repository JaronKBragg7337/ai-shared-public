import * as T from 'three'
import {V,forge,paper,rng,P,C,S} from './forge.js'
import {decks,deckY,level,clamp,mix,pattern} from './public/rules.mjs'
import {CREWS,LIGHT} from './crew.js'
const cement=0xb9b7a8,dry=0x69767c,blue=0x354b54,carbon=0x263640,steel=0xb7c6c8,rust=0xd46332,honey=0xffad41,stripe=0xeae9db,light=0xa5f8ff,amber=0xffbd68
const flat=-P/2
export function plate(m,key,bg,fg,head,sub,wide=false){
 if(m[key])return key
 const t=paper(wide?1024:512,wide?184:512,(c,w,h)=>{
  const r=rng(97)
  c.fillStyle=bg;c.fillRect(0,0,w,h);c.fillStyle=fg
  c.strokeStyle=fg;c.lineWidth=wide?6:4;c.strokeRect(12,12,w-24,h-24)
  c.textAlign='center';c.textBaseline='middle'
  c.font=(wide?'bold 82px':'bold 350px')+' "DIN",Impact,Arial,sans-serif';c.fillText(head,w/2,h*(wide?.425:.457),w*.9)
  c.font='bold '+(wide?30:38)+'px Arial,sans-serif';c.fillText(sub,w/2,h*(wide?.803:.846),w*.92)
  c.globalAlpha=.16;c.fillStyle='#182028'
  for(let i=0;i<14650;i++)c.fillRect(r()*w,r()*h,r()*3,r()*5)
 })
 m[key]=new T.MeshStandardMaterial({map:t,emissiveMap:t,emissive:0x828282,roughness:.84})
 return key
}
function markings(m){
 plate(m,'seventy','#c14e23','#fff4d7','72','T I D E M A R K')
 plate(m,'east','#034d62','#f2eee3','02','C U R R E N T')
 plate(m,'west','#aa4120','#faead3','01','C I N D E R')
 plate(m,'lift','#bb4920','#fff2cf','09    /    L I F T   E X C H A N G E','S A B L E   R E A C H       •       P U M P   H A L L',true)
 plate(m,'return','#153d4b','#ffebc7','F E R R Y    /    7 2','D I V I S I O N    0 9     +     B A Y   S E R V I C E S',true)
 plate(m,'cargo','#173a47','#ffe297','C   /   91','F R E I G H T',true)
 for(let i=0;i<2;i++)plate(m,'lane'+i,'#23434d','#ffe9b1','L I F T    0'+(i+1)+'      ↑','S T A N D   C L E A R',true)
}
function fan(f,x,y,z,r,s){
 const {ring:t,cyl:c,box:b}=f
 c('paint',carbon,x,y,z,r,.23,P/2,0,0,32)
 t('alloy',steel,x,y,z+s*.144,r*.968,r*.044,0,0,0,36)
 t('paint',dry,x,y,z+s*.15,r*.79,r*.018)
 for(let i=0;i<13;i++){
  const a=i*2*P/13
  b('alloy',steel,x+C(a)*r*.51,y+S(a)*r*.51,z+s*.14,r*.614,r*.192,.085,0,.36,a/9,a+.291)
 }
 c('paint',rust,x,y,z+s*.18,.218*r,.13,P/2,0,0,20)
 for(let j=-4;j<=4;j++){
  const w=Math.sqrt(1-(j/5)**2)*r
  b('alloy',dry,x,y+j*.197*r,z+s*.24,w*2,.024,.021)
 }
}
function rail(f,x,z,tx,tz,h=0){
 const {rod:r,cyl:c}=f,n=Math.ceil(Math.hypot(tx-x,tz-z)/2.31)
 for(let i=0;i<=n;i++){
  const X=mix(x,tx,i/n),Z=mix(z,tz,i/n)
  c('paint',dry,X,h+.537,Z,.04,1.052,0,0,0,8)
  c('alloy',steel,X,h+.08,Z,.086,.15,0,0,0,8)
 }
 for(let j of [.16,.63,1.05])r('paint',j>1?honey:dry,[x,h+j,z],[tx,h+j,tz],j>1?.049:.033,8)
}
export function cargo(f,x,z,w,d,h,c){
 const {box:b,rod:r,sheet:q}=f
 b('paint',c,x,h*.5,z,w,h,d,.058)
 for(let s of [-1,1]){
  for(let i=0;i<=Math.floor(w/.233);i++){
   const X=x-w*.465+i*w*.93/Math.floor(w/.233)
   b('paint',c,X,h*.51,z+s*d*.5,.104,h*.89,.065)
  }
  for(let j of [.067,h-.07]){
   b('paint',carbon,x,j,z+s*d*.5,w+.07,.119,.094)
   b('paint',c,x+s*w*.5,j,z,.092,.107,d)
  }
  for(let p of [-1,1]){
   b('paint',blue,x+s*w*.475,h*.5,z+p*d*.48,.131,h,.121)
   r('alloy',steel,[x+s*(w/2+.024),.15,z+p*d*.21],[x+s*(w/2+.024),h-.17,z+p*d*.21],.033,8)
   b('paint',stripe,x+s*w*.37,h*.93,z+p*(d*.5+.052),.361,.056,.028)
  }
  q('cargo',stripe,x+s*.173*w,h*.6,z+s*(d/2+.05),w*.397,w*.085,0,s===1?0:P)
 }
 q('occlusion',carbon,x,.013,z,w*1.81,d*1.76,flat)
}
export function structure(f,piece){
 const {box:b,cyl:c,ring:t,rod:r,sheet:q}=f
 const {kind,x,z,w,d,h}=piece
 if(kind==='gap')return
 if(kind.startsWith('ferry')){landmark(f,piece);return}
 if(kind==='dish'||kind==='liner'){landmark(f,piece);return}
 if(kind==='market'){market(f,piece);return}
 if(kind==='tower'){housing(f,piece);return}
 if(kind==='cold'){cargo(f,x,z,w,d,h,0x97c4d2);return}
 if(kind==='locker'||kind==='supply'||kind==='stack'){
  if(kind==='stack'){
   cargo(f,x,z,w,d,h,x*z<0?blue:rust)
  }else cargo(f,x,z,w,d,h,x*z>0?0x1e7380:0xd36439)
  return
 }
 const s=Math.sign(x)||1,a=Math.sign(z)||1,face=a<0?0:P
 if(kind==='gate'){
  b('concrete',dry,x,h*.5,z,w,h,d)
  b('paint',rust,x,6.13,z-a*.513,w,.46,.117)
  for(let i=-4;i<=4;i++){
   b('concrete',cement,i*4,3.45,z-a*.524,.342,6.89,.232,.042)
   if(i===0)continue
   b('paint',carbon,4*i,2.37,z-a*.544,3.33,4.72,.15)
   for(let k=0;k<14;k++)b('paint',i%2?dry:blue,4*i,.23+k*.32,z-a*.665,2.96,.281,.132,.01,.045)
   for(let j=0;j<3;j++)b('glazing',0x81b6ca,4*i+(j-1)*1.11,7.31,z-a*.54,1.02,1.39,.086)
   b('glow',a===1?amber:light,4*i,4.94,z-a*.768,1.427,.103,.11)
  }
  q('seventy',stripe,0,3.09,z-a*.748,5.24,5.24,0,face)
  rail(f,-18,z-a*.62,18,z-a*.62,8.6)
  return
 }
 if(kind==='arcade'){
  b('concrete',dry,x,1.39,z,1,2.78,d)
  for(let k=-5;k<=5;k++){
   b('concrete',cement,x-s*.428,2.86,k*5,.436,5.72,.53,.054)
   b('glazing',0x648897,x-s*.128,4.22,k*5+2.5,.528,2.85,4.48)
   b('paint',blue,x-s*.467,3.05,k*5,.101,.208,5)
   for(let j=0;j<3;j++)b('paint',carbon,x-s*.442,4.37,k*5+j*1.27,.122,2.45,.095)
   b('glow',amber,x-s*.675,2.41,k*5,.12,.111,.32)
  }
  b('paint',rust,x-s*.35,5.75,0,.92,.368,d)
  for(let i of [-1,1])q(i<0?'west':'east',stripe,x-s*.534,1.41,i*10.45,2.13,2.13,0,-s*P/2)
  return
 }
 q('occlusion',carbon,x,.017,z,w*2.41,d*2.29,flat)
 if(kind==='column'||kind==='pillar'){
  b('concrete',cement,x,h/2,z,w,h,d,.082)
  b('paint',blue,x,h*.456,z+a*(d*.5+.035),w*.897,h*.892,.102,.036)
  b('paint',carbon,x,h*.461,z+a*(d*.5+.095),w*.67,h*.84,.08,.028)
  for(let k=0;k<17;k++){
   const yp=.7+k*.271;if(yp>h-.88)continue
   b(k%4===0?'glow':'paint',k%4===0?stripe:steel,x,yp,z+a*(d*.5+.156),k%4===0?.64:.326,.053,.032)
  }
  for(let v of [-1,1]){
   b('paint',rust,x+v*w*.439,h*.51,z-a*.151,.106,h*.919,d*1.04)
   c('alloy',steel,x+v*(w/2+.031),h/2,z,.077,h,0,0,0,10)
  }
  if(kind==='column'){
   t('paint',honey,x,5.99,z+a*.96,.362,.071)
   b('glow',light,x,6.74,z+a*1.01,1.13,.102,.131)
  }
  b('paint',carbon,x,.367,z,w+.067,.73,d+.097,.04)
  b('paint',honey,x,.716,z,w+.083,.116,d+.109)
  return
 }
 if(kind==='pump'){
  b('concrete',dry,x,h/2,z,w,h,d,.062)
  for(let u of [-1,1]){
   fan(f,x,2.16,z+u*d/2,1.318,u)
   b('paint',rust,x,3.91,z+u*d*.48,w+.026,.36,.41)
   for(let i=-2;i<=2;i++){
    c('alloy',i%2?steel:rust,x+u*w*.5,2.184,i*.625,.174,4.36,0,0,0,12)
    for(let j of [.493,3.62])c('paint',blue,x+u*w*.5,j,i*.625,.193,.145,0,0,0,12)
   }
  }
  b('paint',carbon,x,h,z,w+.26,.167,d+.31)
  rail(f,x-s*1.39,-2.68,x-s*1.39,2.68,h)
  return
 }
 if(kind==='bollard'){
  c('paint',carbon,x,.59,z,.315,h)
  c('paint',honey,x,.86,z,.353,.36)
  c('glow',stripe,x,1.05,z,.344,.078)
  c('alloy',steel,x,1.135,z,.308,.054)
 }else{
  b('paint',blue,x,h/2,z,w,h,d,.041)
  for(let u of [-1,1]){
   b('paint',rust,x,h-.21,z+u*d/2,w,.137,.07)
   for(let i=0;i<8;i++)b('paint',dry,x,.236+i*.126,z+u*d/2,w*.654,.042,.073)
  }
 }
}
function skyline(f,seed=72,extra=0){
 const {box:b,rod:r,cyl:c,ring:t,loft:l}=f,random=rng(seed)
 // Apartments with recessed windows in irregular groups beyond the harbour wall.
 for(let i=0;i<42;i++){
  const a=i*2*P/42,D=59+extra+random()*32,x=Math.round(C(a)*D),z=Math.round(S(a)*D)
  const w=7+random()*8,d=9+random()*8,h=6+Math.floor(random()*6)*3.12
  b('concrete',i%3===0?0xab977f:dry,x,h/2-1,z,w,h+2,d)
  b('paint',blue,x,h,z,w+.412,.48,d+.48)
  b('concrete',cement,x+w*.213,h+1.04,z,w*.34,2.18,d*.28)
  const front=Math.abs(z)>Math.abs(x),s=-Math.sign(front?z:x),u=front?w:d
  for(let j=3;j<h-1;j+=3.12){
   b('glazing',0x6694a6,x+(front?0:(w/2+.08)*s),j,z+(front?(d/2+.08)*s:0),front?w*.91:.11,1.64,front?.11:d*.91)
   if(random()>.76)b('glow',0xf2b581,x+(front?-w*.25:(w/2+.17)*s),j,z+(front?(d/2+.17)*s:d*.18),front?1.37:.083,1.32,front?.083:1.37)
  }
  for(let j=-u*.427;j<u*.472;j+=1.81)b('concrete',dry,x+(front?j:(w/2+.131)*s),h*.5,z+(front?(d/2+.131)*s:j),.22,h,.25)
  if(i%3===0){
   c('alloy',steel,x,h+2.35,z,.099,6.1,0,0,0,8)
   c('glow',0xff6346,x,h+5.39,z,.19,.31,0,0,0,8)
  }
 }
 for(let s of [-1,1]){
  let x=s*17,z=-s*(39+extra)
  for(let u of [-1,1])for(let v of [-1,1]){
   r('paint',rust,[x+u*3.1,0,z+v*3.1],[x+u*.86,14,z+v*.86],.26)
   r('paint',honey,[x+u*.84,15,z+v*.84],[x,24,z],.108)
   r('alloy',steel,[x,24,z],[x+u*14.4,15.69,z+v*.92],.039)
  }
  for(let j of [-1,1])b('paint',rust,x,15+j*.63,z,31,.372,1.97)
  for(let i=-14;i<=14;i++)b('paint',honey,x+i,15,z,.187,1.63,1.7,0,0,0,i%2?.52:-.52)
  b('paint',blue,x+9*s,15,z,2.66,3.03,3.21)
  r('alloy',steel,[x-12*s,15,z],[x-12*s,9.7,z],.042)
  b('paint',rust,x-12*s,9.62,z,.71,.747,.84)
  b('glow',0xff5027,x,24,z,.34,.29,.31)
  x=-s*6;z=-s*(36+extra)
  c('concrete',dry,x,6,z,2.58,12,0,0,0,18,.58)
  for(let k=0;k<24;k++){
   let a=k*P/12
   r('alloy',steel,[x,13.91,z],[x+C(a)*4.33,14.21+S(a)*4.07,z+s*(1.8-S(a)*1.46)],.041)
  }
  t('alloy',steel,x,14.21,z+s*1.8,4.34,.143,-s*.341)
  for(let j=0;j<5;j++)t('paint',dry,x,14.18,z+s*(.16+.327*j),.79*(j+1),.42,-s*.341,32)
  for(let a of [1.12,3.36,5.6])r('alloy',carbon,[x+C(a)*4.26,14.21+S(a)*4.07,z+s*(1.8-S(a)*1.46)],[x,15.19,z+s*4.2],.069)
  c('paint',rust,x,15.22,z+s*4.2,.41,.91,P/2)
 }
}
function foundation(f){
 const {box:b,cyl:c,rod:r,sheet:q}=f
 for(let s of [-1,1]){
  // Freight beam and upper gallery.
  b('concrete',cement,0,7.945,s*7.12,37.9,1.433,1.81,.056)
  b('paint',blue,0,7.24,s*7.12,37.73,.389,2.14,.052)
  b('paint',rust,0,7.968,s*7.89,18.19,1.532,.58,.043)
  q('lift',stripe,0,7.92,s*8.201,8.34,1.47,0,s>0?0:P)
  q('return',stripe,0,7.96,s*6.19,8.08,1.35,0,s<0?0:P)
  rail(f,-18.6,s*7.72,18.6,s*7.72,8.687)
  for(let j=-7;j<=7;j++){
   b('alloy',carbon,j*1.048,7.11,s*8.033,.75,.248,.443)
   b('glow',j%3?stripe:amber,j*1.048,7.093,s*8.261,.613,.096,.04)
  }
  for(let u of [-1,1]){
   const x=u*10.42
   b('paint',carbon,x,6.52,s*7,2.55,1.173,1.68)
   for(let k=0;k<4;k++){
    const X=u*(9.38+k*.62)
    c('paint',k%2?rust:steel,X,5.079,s*6.361,.182,5.48,0,0,0,14)
    for(let j=0;j<3;j++)c('paint',blue,X,3.28+j*1.174,s*6.361,.231,.15,0,0,0,12)
   }
   b('paint',blue,u*10.02,8.21,s*7.12,1.27,.539,2.14)
   b('glow',amber,u*10.02,8.64,s*7.12,.32,.22,.32)
  }
  for(let u of [-1,1]){
   const x=u*14.89
   if(s===1)rail(f,u*12.94,-6.38,u*12.94,6.38)
   if(s===1)rail(f,u*17.04,-6.38,u*17.04,6.38)
   b('paint',blue,x,.004,s*8.01,1.46,.008,2.64)
   for(let k=0;k<7;k++)b('paint',stripe,u*(8.99+k*.516),.008,s*8.213,.171,.017,1.048,0,0,u*s*.42)
   b('paint',honey,u*12.682,.009,s*15.572,.089,.017,17.856)
   for(let j=0;j<5;j++)b('paint',stripe,u*2.46,.011,s*(12.91+j*.961),.271,.016,.617)
  }
  for(let x=-18;x<=18;x+=3.97){
   b('paint',carbon,x,.003,s*16.69,.023,.006,20.3)
  }
  for(let j=0;j<5;j++)b('paint',carbon,0,.003,s*(7.74+4.12*j),37.81,.006,.025)
  for(const x of decks){
   q('lane'+(x>0?1:0),stripe,x,.026,s*11.647,3.247,.711,flat,0,s>0?0:P)
   for(let v of [-1,1]){
    c('paint',carbon,x+v*2.89,.33,s*11.47,.063,.66)
    c('glow',light,x+v*2.89,.642,s*11.47,.083,.135)
   }
  }
  b('paint',blue,0,.012,s*12.59,1.32,.011,.866,.005)
  for(let i=-1;i<=1;i++)b('glow',i===0?amber:light,.323*i,.03,s*12.59,.232,.013,.398)
  for(let i=0;i<2;i++)r('alloy',steel,[s*(8.28+i*.37),7.2,-7],[s*(8.28+i*.37),7.2,7],.092)
 }
}
function ground(f,map){
 const {box:b,sheet:q}=f
 for(let s of [-1,1]){
  b('floor',dry,0,-.438,s*16.7,38,.876,20.6,.071)
  b('floor',dry,s*15.06,-.424,0,4.28,.848,13.02,.032)
  b('concrete',blue,s*10.34,-.436,0,4.331,.832,12.91)
  b('wet',0x63727a,s*5.24,.003,s*15.45,5.784,.006,3.634)
  b('wet',0x62717a,-s*3.114,.003,s*9.773,6.061,.006,5.72)
 }
 q('water',0x81cdee,0,.197,0,39.8,12.77,flat)
 for(let x of [-6,-2,2,6]){
  b('paint',0x36474f,x,-.619,0,.35,1.02,13.08)
 }
}
function makeDeck(mats,i){
 let group=new T.Group(),f=forge(mats),{box:b,sheet:q,cyl:c}=f
 b('paint',blue,0,-.249,0,6.589,.456,12.81,.042)
 b('wet',dry,0,-.034,0,6.52,.068,12.803,.027)
 for(let s of [-1,1]){
  rail(f,s*3.203,-6.34,s*3.203,6.34)
  b('paint',honey,s*2.99,.004,0,.154,.009,12.74)
  for(let k=0;k<12;k++){
   b('paint',k%2?carbon:stripe,s*2.992,.011,-5.78+k*.992,.156,.008,.415,0,0,s*.124)
   b('alloy',blue,s*1.379,.005,-5.996+k*1.041,2.802,.007,.022)
  }
  b('glow',light,0,-.121,s*6.415,5.944,.083,.04)
 }
 f.finish(group,'lift-'+i)
 const ramps=[]
 for(let s of [-1,1]){
  const g=new T.Group(),a=forge(mats)
  a.box('floor',0x7b898e,0,-.101,s*2.3,6.52,.2,4.617,.023)
  for(let j=0;j<13;j++){
   a.box('alloy',dry,0,.005,s*(.21+j*.35),6.347,.014,.064)
   for(let u of [-1,1])a.box('paint',honey,u*3.03,.018,s*(.21+j*.35),.193,.014,.244)
   if(!(j%4))a.box('glow',j%8?amber:light,0,.019,s*(.21+j*.35),2.377,.022,.054)
  }
  a.finish(g,'ramp-'+i+'-'+s);ramps.push({g,s})
 }
 return {group,ramps,update(t){
  const y=deckY(i,t),x=decks[i]
  group.position.set(x,y,0)
  for(let {g,s} of ramps){
   g.position.set(x,y,s*6.4);g.rotation.x=s*Math.atan2(y,4.6);g.scale.z=Math.hypot(4.6,y)/4.6
  }
 }}
}
export function hall(stage,map){
 const {mats,scene}=stage
 markings(mats)
 plate(mats,'market','#8b3423','#fff1b9','F E R R Y    M A R K E T','1 2   /   A R R I V A L S',true)
 const root=new T.Group(),scenery=new T.Group(),distant=new T.Group()
 scene.add(root);root.add(scenery,distant)
 const fixed=forge(mats);foundation(fixed);ground(fixed,map);if(map.mode)boulevard(fixed,map)
 plate(mats,'dish','#1c6374','#f3ebd9','C   /   T R A C K I N G','S A B L E   R E A C H',true)
 plate(mats,'ferry','#ac421b','#fff3bd','A    /    F E R R Y','T E R M I N A L    7 2',true)
 if(map.mode>=2)pierRoads(fixed,map)
 if(map.mode===3){
  const piers=[[-191,119,'Q U A Y'],[0,-216,'B A S I N'],[191,119,'H A R B O U R']]
  for(let i=0;i<3;i++){
   const [x,z,label]=piers[i],s=Math.sign(z)
   plate(mats,'ferry'+i,i===1?'#cb633a':'#155463','#fff3cb',label,'S A B L E   R E A C H    /    0'+(i+1),true)
   yard(fixed,x,z,i,s)
   fixed.sheet('ferry'+i,stripe,x,.031,z-s*3.555,12.2,2.31,flat,0,s===1?0:P)
   fixed.box('wet',0x566878,x,.004,z,87,.009,65)
   for(let j=-8;j<=8;j++){
    fixed.box('paint',blue,x+j*5.113,.012,z,.031,.008,65)
    fixed.box('paint',stripe,x+j*5.113,.018,z-s*10.17,2.3,.012,.15)
    fixed.box('paint',blue,x,.012,z+j*3.811,87,.007,.044)
   }
   for(const sign of [-1,1]){
    fixed.box('paint',honey,x+sign*32.54,.015,z,.13,.013,65)
    fixed.box('paint',honey,x+sign*32.22,.015,z,.086,.013,65)
    for(let k=0;k<5;k++){
     const xx=x+sign*(8+k*6.782)
     const yy=8.91-1.1*S(k*.782)
     fixed.cyl('paint',blue,xx,3.56,z-s*24,.154,7.16)
     fixed.box('glow',light,xx,7.16,z-s*24,.381,.272,.36)
    }
   }
  }
 }
 for(const piece of map.pieces.slice(0,makeCoreLength(map)))structure(fixed,piece)
 const updateOuter=outerCity(map,mats,root,stage)
 fixed.finish(scenery,'hall')
 const back=forge(mats);if(map.mode<2)skyline(back,72,map.mode?36:0);back.finish(distant,'harbour',false)
 const pair=[0,1].map(i=>makeDeck(mats,i))
 for(const v of pair)root.add(v.group,...v.ramps.map(a=>a.g))
 const middle=new T.Group(),k=forge(mats)
 k.box('paint',rust,0,-.091,0,1.457,.18,13.12,.061)
 for(let s of [-1,1])k.box('glow',light,s*.611,.003,0,.056,.018,12.968)
 k.finish(middle,'express');root.add(middle)
 function update(g){
  updateOuter()
  for(const d of pair)d.update(g.time)
  middle.visible=g.openUntil>g.time
 }
 return {root,update,dispose(){scene.remove(root);root.traverse(o=>o.geometry?.dispose())}}
}
export function market(f,a){
 const {x,z,w,d,h}=a,{box:b,cyl:c,sheet:q,rod:r}=f,front=Math.sign(z),color=x*z<0?0x198398:0xbf5124
 b('concrete',blue,x,.201,z,w,.402,d,.042)
 b('paint',color,x,1.048,z,w-.082,1.346,d-.078,.04)
 b('alloy',steel,x,1.697,z,w+.14,.092,d+.151,.027)
 for(let s of [-1,1]){
  for(let t of [-1,1]){
   c('alloy',steel,x+t*(w/2-.14),2.1,z+s*(d/2-.13),.058,3.96,0,0,0,10)
   c('paint',honey,x+t*(w/2-.14),1.81,z+s*(d/2-.13),.089,.19,0,0,0,10)
  }
  b('paint',carbon,x,3.454,z+s*(d/2+.164),w+.6,.158,.202)
  for(let j=0;j<4;j++){
   b('glow',0xffcf81,x+(j-1.5)*w*.22,3.339,z+s*(d/2+.197),w*.143,.039,.064)
   b('paint',blue,x+(j-1.5)*w*.225,1.116,z+s*(d/2-.012),w*.204,.836,.129)
  }
  const K=Math.floor(w/.56)
  for(let j=0;j<K;j++){
   const X=x-w*.55+(j+.5)*w*1.1/K,col=(j%4===0||j%4===1)?color:0xe8d9ad
   b('paint',col,X,3.89,z+s*(d*.25+.125),w*1.1/K+.01,.067,d*.51+.333,0,s*.219)
   b('paint',col,X,3.434,z+s*(d*.5+.327),w*1.1/K+.01,.381,.041,0,s*.116)
  }
  b('paint',carbon,x,2.443,z+s*(d*.5-.217),w*.951,1.353,.132)
  for(let j=0;j<9;j++)b('paint',dry,x,1.87+j*.146,z+s*(d*.5-.111),w*.918,.068,.078)
  q('market',stripe,x,2.463,z+s*(d*.5+.001),w*.717,w*.136,0,s>0?0:P)
  b('paint',blue,x+s*(w*.5-.08),2.38,z,.09,1.472,d-.128)
 }
 c('alloy',steel,x-w*.251,4.79,z,.054,2.361)
 b('paint',honey,x-w*.251+.58,5.52,z,1.168,.754,.033,0,.118)
 q('occlusion',carbon,x,.027,z,w*1.921,d*2.145,flat)
}
function housing(f,a,lite=false){
 const {x,z,w,d,h}=a,{box:b,sheet:q}=f
 b('concrete',a.x*a.z>0?cement:dry,x,h*.5,z,w,h,d,lite?0:.092)
 b('paint',blue,x,h,z,w+.238,.475,d+.28)
 b('concrete',dry,x+w*.22,h+.831,z,w*.238,1.603,d*.624)
 for(let s of [-1,1]){
  b('paint',rust,x,3.881,z+s*d*.5,w,.513,.344)
  b('paint',blue,x+s*w*.5,3.911,z,.32,.511,d)
  for(let i=2;i<h-1;i+=3.032){
   b('glazing',0x758e98,x,i,z+s*d*.501,w*.924,1.792,.169)
   b('glazing',0x587287,x+s*w*.501,i,z,.189,1.794,d*.929)
  }
  for(let k=-w*.38;k<w*.47;k+=2.109)b('paint',dry,x+k,(h-.36)*.5,z+s*(d*.5+.095),.164,h-.37,.17)
  for(let k=-d*.38;k<d*.47;k+=2.431)b('paint',dry,x+s*(w*.5+.099),(h-.36)*.5,z+k,.17,h-.41,.164)
  b('paint',blue,x,2.21,z+s*(d*.5+.108),Math.min(w*.611,3.776),3.54,.318)
  if(!lite)q('return',stripe,x,2.649,z+s*(d*.5+.283),Math.min(w*.581,3.533),.733,0,s===1?0:P)
 }
 if(!lite&&w>5.12&&d>4.81){
  const pigment=[0x996349,0xc99866,0x438392,0x526679][Math.abs(Math.round(x+z))%4]
  for(let s of [-1,1]){
   b('paint',pigment,x-s*w*.36,h*.505,z+s*d*.52,w*.173,h*.98,.58)
   b('paint',pigment,x+s*w*.52,h*.48,z+s*d*.364,.685,h*.96,d*.163)
   b('paint',carbon,x+s*w*.52,3.765,z,.738,.434,d*.815)
   for(let u of [-1,1]){
    b('concrete',dry,x+s*w*.522,1.84,z+u*d*.256,.384,3.66,.366)
    b('glow',amber,x+s*w*.528,2.913,z+u*d*.148,.694,.119,.721)
   }
   b('paint',carbon,x,1.52,z+s*(d*.5+.373),2.438,3.111,.196)
   for(let j=-3;j<=3;j++)b('paint',dry,x,1.52+j*.36,z+s*(d*.5+.496),2.134,.315,.069)
   b('glow',amber,x,3.27,z+s*(d*.5+.437),1.23,.14,.246)
  }
 }
 if(!lite)q('occlusion',blue,x,.026,z,w*1.761,d*1.681,flat)
}
function boulevard(f,map){
 const {box:b,rod:r,sheet:q,cyl:c}=f,{x:W,z:D}=map.spec
 for(let s of [-1,1]){
  b('floor',0x637078,0,-.311,s*(D+27)/2,W*2,.621,D-27)
  b('floor',0x626f76,s*(W+19)*.5,-.311,0,W-19,.621,54)
  for(let v of [W,D]){
   const along=v===W,edge=(along?D:W)+.217
   b('concrete',dry,along?0:edge*s,.481,along?edge*s:0,along?v*2:.442,.963,along?.442:v*2)
   b('paint',honey,along?0:edge*s,1.012,along?edge*s:0,along?v*2:.436,.106,along?.436:v*2)
  }
  for(let u of [-1,1]){
   b('paint',stripe,s*29,.005,0,.127,.01,84)
   b('paint',stripe,s*29.45,.005,0,.046,.01,84)
   b('paint',dry,u*35,.004,s*16.78,30.76,.009,.102)
   for(let k=0;k<7;k++)b('paint',honey,s*(20.2+k*.61),.007,u*16.3,.34,.014,3.241)
   for(let k=-4;k<=4;k++)b('paint',stripe,s*31.033,.009,k*6+.23,.125,.018,2.176)
   const X=s*49,Z=u*5
   r('alloy',steel,[X,0,Z],[X,7,Z],.107)
   r('alloy',steel,[X,7,Z],[X-s*.684,7.39,Z],.081)
   b('paint',blue,X-s*1.103,7.42,Z,1.085,.222,.449)
   b('glow',amber,X-s*1.103,7.296,Z,.892,.034,.315)
  }
  for(let k=0;k<9;k++){
   const x=s*(22+k*3.15),y=5.957-.97*S(k*P/8)
   if(k<8)r('alloy',blue,[x,y,2.48*s],[x+3.15*s,5.957-.97*S((k+1)*P/8),2.48*s],.023,6)
   b('paint',k%3===0?rust:k%3===1?honey:blue,x,y-.455,2.48*s,.657,.921,.042,0,.16,.1*S(k))
   b('glow',amber,x+.622,y-.277,2.48*s,.156,.222,.156)
  }
  for(let x of [22,47.2])c('paint',blue,x*s,3.05,s*2.48,.093,6.1)
  if(map.mode===1){
   b('paint',carbon,s*23.64,.021,s*18.638,5.854,.041,1.694)
   q('market',stripe,s*23.64,.048,s*18.638,5.73,1.45,flat,0,s>0?0:P)
   // Moored passenger ferry at the edge of the quay.
   let X=s*33,Z=s*55
   b('paint',blue,X,.524,Z,31.06,3.15,8.2,.461)
   b('paint',stripe,X,3.271,Z,26.12,2.518,7.652,.266)
   b('paint',rust,X,4.427,Z,26.7,.516,7.788,.154)
   for(let j=-7;j<=7;j++)b('glazing',0x7ba5b1,X+j*1.538,3.39,Z-s*3.85,1.366,.935,.152,.063)
   c('paint',rust,X+5.62,6.1,Z,1.17,3.38,0,0,0,16)
   c('paint',carbon,X+5.62,7.749,Z,1.2,.37,0,0,0,16)
   q('water',0x7dbde4,0,-.53,59*s,210,26,flat)
   q('water',0x7dbde4,83*s,-.53,0,30,116,flat)
  }
 }
}
function landmark(f,a){
 const {x,z,w,d,h,kind}=a,{box:b,cyl:c,sheet:q,rod:r,ring:t}=f
 if(kind==='dish'){
  b('concrete',dry,x,2.12,z,w,4.24,d,.12)
  b('paint',blue,x,4.17,z,w+.37,.324,d+.2)
  for(let s of [-1,1]){
   q('dish',stripe,x,2.67,z+s*(d*.5+.16),6.114,1.37,0,s>0?0:P)
   c('alloy',steel,x+s*1.37,6.76,z,.43,5.27,0,0,0,16)
   rail(f,x-w/2,z+s*d*.466,x+w/2,z+s*d*.466,4.3)
  }
  r('alloy',blue,[x-3.31,8.71,z],[x+3.31,8.71,z],.58)
  for(let j=0;j<9;j++)t('paint',j%2===0?cement:dry,x-.05*j*j,11.5,z,.738*(j+1),.469,.121,-1.031,0,42)
  for(let j=0;j<28;j++){
   const ang=j*P/14
   r('alloy',steel,[x,11.47,z],[x-2.91+3.639*C(ang),11.44+6.659*S(ang),z+5.494*C(ang)],.061)
  }
  r('alloy',carbon,[x-2,11.47,z],[x-6.85,13.44,z+2.719],.24)
  c('paint',rust,x-6.85,13.44,z+2.719,.711,1.68,0,0,1.16)
 }else{
  b('concrete',blue,x,.71,z,w,1.42,d,.05)
  b('paint',rust,x,3.15,z,w,3.63,d,.183)
  b('paint',stripe,x,5.622,z,w+.41,1.899,d+.365,.11)
  for(let s of [-1,1]){
   b('glazing',0x82b7c4,x,5.646,z+s*(d/2+.191),w-.51,1.223,.11)
   for(let j=-4;j<=4;j++)b('paint',blue,x+j*1.47,5.69,z+s*(d/2+.273),.117,1.67,.084)
   b('glazing',0x81b0b8,x+s*(w/2+.196),5.646,z,.138,1.223,d-.386)
   q(kind.startsWith('ferry')?kind:'ferry',stripe,x+s*(w/2+.058),3.41,z,6.62,1.617,0,s*P/2)
   q(kind.startsWith('ferry')?kind:'ferry',stripe,x,3.41,z+s*(d/2+.061),7.81,1.581,0,s>0?0:P)
   rail(f,x-w*.488,z+s*d*.477,x+w*.488,z+s*d*.477,6.62)
   c('paint',blue,x-s*3.719,7.659,z,1.175,2.215)
   c('paint',rust,x-s*3.719,8.539,z,1.185,.189)
   c('glow',amber,x+s*5.48,6.821,z,.19,.31)
  }
  b('paint',blue,x,6.622,z,w+.462,.229,d+.542)
 }
}
function outerCity(map,mats,root,stage){
 let tiles=[]
 const parts=new Map()
 for(const a of map.pieces.slice(makeCoreLength(map))){
  const x=Math.floor(a.x/58),z=Math.floor(a.z/58),k=x+','+z
  if(!parts.has(k))parts.set(k,{x:x*58+29,z:z*58+29,pieces:[]})
  parts.get(k).pieces.push(a)
 }
 for(const tile of parts.values())tiles.push(tile)
 function create(t){
  const chunk=new T.Group(),f=forge(mats)
  for(const a of t.pieces)structure(f,a)
  f.finish(chunk,'ward-'+t.x+'-'+t.z);root.add(chunk);t.mesh=chunk
 }
 return ()=>{
  const at=stage.cam.position
  for(let t of tiles){
   const d=Math.hypot(t.x-at.x,t.z-at.z)
   if(d<148&&!t.mesh)create(t)
   if(t.mesh)t.mesh.visible=d<133
  }
 }
}
function makeCoreLength(map){
 return map.mode>=2?map.coreLength:map.pieces.length
}
function pierRoads(f,map){
 const {box:b,sheet:q,cyl:c}=f
 for(let s of [-1,1]){
  const x=s*92,z=-s*18
  b('wet',0x55696c,x,.003,z,46.44,.007,84.717)
  for(let k=-6;k<=6;k++){
   b('paint',blue,x,.01,z+k*6.261,46.471,.009,.038)
   for(let j=-3;j<4;j++)b('paint',blue,x+j*6.467,.01,z+k*6.261,.023,.01,6.3)
  }
  for(let u of [-1,1]){
   for(let j=-12;j<13;j++)b('paint',stripe,x+u*4.55,.02,z+j*3.189,.172,.011,1.654)
   b('paint',honey,x+u*5.41,.017,z,.087,.013,81.701)
   b('paint',stripe,x+s*19,.016,z+u*5.11,89.68,.011,.097)
   for(let j=-2;j<=2;j++){
    const X=x+u*7.222,Z=z+j*17.742
    b('paint',blue,X,2.707,Z,.174,5.43,.168)
    b('paint',s<0?rust:0x267b94,X+u*.497,4.08,Z,.945,2.49,.097)
    b('glow',amber,X,5.426,Z,.27,.131,.276)
   }
   q(s<0?'ferry':'dish',stripe,x,.03,z+u*8.397,6.67,1.63,flat,0,u>0?0:P)
  }
 }
}
function yard(f,x,z,i,s){
 const {box:b,sheet:q,cyl:c,rod:r}=f
 const color=[0xd86938,0xeeb650,0x1385a1][i]
 // A unique departure board at each pier. Its posts share the stall footprint.
 b('paint',blue,x,6.267,z-s*16.81,38.72,1.06,.826,.053)
 b('paint',color,x,6.785,z-s*16.81,39.23,.183,.963,.039)
 for(let v of [-1,1]){
  const X=x+v*19.17
  b('paint',blue,X,5.083,z-s*16.81,.486,3.044,.603,.026)
  b('paint',color,X,5.119,z-s*16.81,.193,3.18,.733)
  r('alloy',steel,[X,4.031,z-s*16.81],[X-v*2.81,5.929,z-s*16.81],.122,8)
  b('paint',blue,x,6.377,z-s*16.81+v*.461,9.26,2.02,.25,.04)
  q('ferry'+i,stripe,x,6.389,z-s*16.81+v*.601,8.99,1.894,0,v>0?0:P)
  for(let k=0;k<6;k++){
   const px=x+v*(5.9+k*2.07)
   b('paint',carbon,px,5.735,z-s*16.8,1.715,.266,.632)
   b('glow',k%2===0?amber:light,px,5.69,z-s*16.8,1.508,.093,.729)
  }
  // Recesses, drains and chipped lines across the approach.
  for(let offset of [8.18,27.36]){
   const u=x+v*offset
   b('paint',carbon,u,.018,z,.584,.018,19.999)
   for(let k=-32;k<=32;k++){
    b('alloy',steel,u,.031,z+k*.305,.504,.019,.133)
   }
   b('paint',color,u+v*.616,.024,z,.137,.016,19.99)
   q('lane'+(v===1?0:1),stripe,u-v*2.961,.036,z-s*4.413,4.362,.854,flat,0,s>0?0:P)
   for(let k=-4;k<=4;k++)b('paint',stripe,u+v*2.012,.027,z+k*1.849,.122,.019,1.019)
  }
  for(let k=0;k<17;k++){
   b('paint',k%4?stripe:color,x+v*(1.91+k*2.031),.023,z-s*11.443,.74,.02,1.415,0,v*.27)
   b('paint',carbon,x+v*(1.845+k*2.031),.032,z-s*11.501,.034,.006,1.196,0,v*.25)
  }
  for(let k=0;k<4;k++){
   const u=x+v*(6.88+k*6.722),Z=z-s*23.954
   b('paint',carbon,u,7.076,Z,1.89,.272,.427)
   b('glow',light,u,6.941,Z,1.557,.061,.382)
   b('paint',color,u+v*1.619,4.98,Z,1.021,2.126,.066,0,v*.074)
  }
 }
 for(let k=-2;k<=2;k++)q('occlusion',carbon,x+k*7.42,.039,z-s*16.726,10.43,6.531,flat)
}
