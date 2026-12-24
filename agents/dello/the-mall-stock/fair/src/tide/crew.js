import * as T from 'three'
import {forge,V,P,C,S} from './forge.js'
const graphite=0x27333d, fibre=0x44545d, tube=0x121c26, ash=0x889699, ivory=0xece4d3, thread=0x768383
export const CREWS=[0xff682f,0x1cb5cd], LIGHT=[0xff9955,0x75efff]
const held=new Map()
export function clearRigs(){held.clear()}
function pattern(mats,crew,detail){
 const key=crew*10+detail
 if(held.has(key))return held.get(key)
 const root=new T.Group(),f=forge(mats,true),{box:b,loft:l,ring:t,oval:o,cyl:c,rod:r,joint:J}=f
 const hi=detail===2, mid=detail>0, n=hi?24:mid?14:8,side=CREWS[crew],lit=LIGHT[crew],suit=crew?0x38535f:0x475058
 const bones=[]
 function joint(parent,x,y,z){
  const id=bones.length;bones.push([parent,x,y,z]);J(id);return id
 }
 // All joint anchors use metres. Mesh vertices are authored in the carrying bone's frame.
 const pelvis=joint(-1,0,.926,0)
 l('cloth',suit,[[-.105,.087,.067],[-.084,.174,.098,0,-.005,.69],[-.051,.187,.12,0,.007,.77],[.003,.185,.124,0,.012,.73],[.05,.153,.101,0,.001,.74],[.11,.117,.085]],n,.005)
 l('cloth',graphite,[[-.042,.179,.13,0,.002,.75],[-.03,.195,.137,0,.001,.76],[.016,.193,.13,0,0,.75],[.031,.176,.123,0,0,.8]],n,.003)
 for(let i of [-1,1]){
  b('cloth',fibre,i*.109,-.006,.112,.107,.069,.067,.011,0,i*.29)
  b('cloth',tube,i*.109,.012,.137,.109,.041,.026,.008,0,i*.29)
  b('shell',ash,i*.109,.003,.151,.015,.026,.004)
  b('cloth',graphite,i*.153,.07,.096,.091,.123,.07,.014,0,i*.56)
 }
 const chest=joint(pelvis,0,.048,0)
 l('cloth',suit,[[-.045,.125,.087],[.005,.141,.09],[.04,.148,.103],[.061,.145,.101],[.082,.145,.105],[.124,.142,.101],[.16,.166,.114],[.226,.168,.113],[.29,.19,.123,0,-.007],[.358,.205,.129,0,-.009],[.402,.201,.117],[.465,.219,.096],[.489,.192,.085],[.517,.105,.075],[.546,.074,.072]],n,.006)
 l('cloth',graphite,[[-.039,.176,.133,0,0,.75],[-.003,.182,.126,0,0,.77],[.032,.17,.129,0,0,.75],[.05,.164,.129,0,0,.73],[.066,.169,.119,0,0,.72],[.105,.165,.126,0,0,.72]],n)
 l('cloth',tube,[[.104,.159,.119],[.132,.172,.125],[.235,.177,.131,0,-.007,.8],[.32,.193,.141,0,0,.82],[.377,.182,.137,0,0,.8],[.422,.128,.124,0,-.007,.7]],n,.002)
 for(const k of [-1,1]){
  b('cloth',fibre,0,.278,k*.122,.262,.313,.073,.026,-k*.014)
  b('shell',graphite,0,.323,k*.165,.205,.184,.022,.01)
  if(mid)for(let i=0;i<4;i++)b('cloth',i===3?fibre:0x354650,0,.19+.043*i,k*.177,.238,.021,.017,.003)
  for(const s of [-1,1]){
   b('cloth',graphite,s*.123,.402,k*.111,.059,.18,.039,.013,-k*.27,0,s*-.151)
   b('shell',tube,s*.125,.397,k*.137,.068,.043,.021,.009,-k*.21)
   if(hi){
    b('alloy',ash,s*.125,.397,k*.15,.048,.016,.008,.002)
    for(const a of [-1,1])r('cloth',thread,[s*.115+a*.021,.316,k*.154],[s*.136+a*.021,.475,k*.114],.0016,5)
   }
  }
 }
 // Service pack, narrow back, ceramic shell with ring gauge, visible from shoulder camera.
 b('cloth',tube,0,.293,.183,.205,.323,.093,.03,-.077)
 b('shell',fibre,0,.315,.225,.165,.245,.056,.02,-.077)
 b('shell',graphite,0,.321,.249,.146,.153,.03,.013,-.077)
 c('shell',tube,0,.328,.27,.064,.02,P/2,0,0,n)
 t('alloy',ash,0,.328,.281,.055,.005,0,0,0,n)
 t('glow',lit,0,.328,.286,.044,.0036,0,0,.1,n,5.39)
 b('glow',lit,0,.328,.284,.012,.028,.004)
 for(let i=0;i<3;i++)b('shell',tube,0,.202+.016*i,.258,.093,.007,.008)
 for(const s of [-1,1]){
  b('shell',s===1?side:ash,s*.084,.299,.244,.019,.228,.025,.007,-.081)
  b('cloth',graphite,s*.115,.21,.201,.049,.136,.069,.012,-.11)
  b('cloth',suit,s*.125,.476,0,.061,.042,.22,.012)
  if(mid){
   b('cloth',graphite,s*.172,.056,.016,.077,.123,.109,.018,0,0,-s*.066)
   b('cloth',fibre,s*.175,.093,.016,.081,.058,.112,.012)
   b('shell',ash,s*.214,.082,.01,.009,.014,.037)
   for(let i=0;i<2;i++){
    const x=s*(.048+i*.089)
    b('cloth',graphite,x,.057,-.122+i*.035,.079,.104,.067,.016,0,s*-.32)
    b('cloth',fibre,x,.085,-.151+i*.035,.08,.049,.023,.008,0,s*-.32)
    b('shell',tube,x,.069,-.169+i*.035,.015,.026,.009,.002)
   }
   r('cloth',tube,[s*.095,.38,.235],[s*.139,.495,.057],.014)
   r('cloth',fibre,[s*.139,.494,.057],[s*.125,.477,-.107],.014)
  }
 }
 b('shell',side,.047,.346,-.193,.084,.038,.008,.003)
 if(hi){
  // Etched serial and the two short beats of the exchange.
  for(const s of [-1,1]){
   for(let j=0;j<7;j++)b('cloth',thread,s*.142,.362+j*.013,-.126,.006,.007,.006)
   b('alloy',ash,s*.073,.446,-.119,.016,.021,.012,.003)
   for(let i=0;i<5;i++)b('shell',tube,s*.113,.193+i*.025,-.173,.021,.009,.009,.002)
   for(let j=0;j<3;j++)b('cloth',thread,s*.079,.028+j*.026,.146,.015,.002,.007)
  }
  for(let k=0;k<6;k++)b('alloy',ivory,.017+k*.0095,.347,-.198,.0025,.01+(k%3)*.006,.002)
  b('shell',graphite,0,.387,-.177,.052,.02,.008,.002)
  b('glow',lit,0,.389,-.182,.031,.004,.002)
 }
 b('glow',lit,-.077,.347,-.194,.048,.011,.006)
 if(hi){
  r('alloy',tube,[-.109,.373,.199],[-.119,.565,.19],.004)
  for(let i=0;i<10;i++)b('cloth',thread,-.102+i*.022,.161,-.163,.012,.003,.008)
  for(let s of [-1,1])for(let j=0;j<4;j++)c('alloy',ash,s*.061,.283+.032*j,.268,.0028,.003,P/2,0,0,6)
 }
 // Soft folds around the neck, low-profile hard-shell helmet with a continuous wraparound visor.
 l('cloth',tube,[[.448,.121,.094],[.467,.132,.09],[.488,.127,.108],[.503,.123,.09],[.518,.107,.103],[.539,.119,.102],[.556,.109,.093],[.582,.072,.078],[.601,.068,.062]],n,.006)
 const head=joint(chest,0,.559,-.021)
 l('cloth',graphite,[[-.039,.065,.074],[.005,.069,.081],[.046,.086,.098,0,-.021],[.108,.096,.109,0,-.016],[.147,.079,.091]],n,.003)
 l('shell',tube,[[.01,.045,.065,0,-.041],[.02,.074,.105,0,-.036,.73],[.048,.09,.118,0,-.027,.77],[.076,.103,.126,0,-.022],[.128,.108,.136,0,-.012],[.16,.105,.131],[.209,.084,.093],[.226,.043,.055],[.23,.002,.002]],n)
 l('glass',0xe19a49,[[.065,.084,.116,0,-.024,.83],[.077,.103,.129,0,-.027,.81],[.118,.111,.137,0,-.023,.85],[.142,.108,.14,0,-.015,.9],[.159,.099,.126,0,-.014]],hi?36:16,0,3.75,P)
 l('shell',ivory,[[.103,.106,.125,0,.008],[.129,.116,.133,0,.005],[.155,.119,.151,0,-.01],[.169,.117,.154,0,-.011],[.192,.109,.134,0,-.004],[.216,.092,.107],[.237,.055,.07],[.244,.026,.032],[.245,.001,.002]],n)
 l('shell',side,[[.151,.118,.152,0,-.012],[.158,.12,.155,0,-.012],[.167,.118,.155,0,-.011]],n)
 b('shell',graphite,0,.118,.129,.154,.069,.033,.014)
 b('glow',lit,0,.118,.15,.094,.012,.007)
 b('shell',tube,0,.181,-.151,.091,.034,.025,.009,.16)
 b('glow',0xffeacc,0,.184,-.165,.056,.008,.004)
 b('shell',graphite,0,.04,-.14,.097,.055,.035,.015,-.224)
 for(let i=-2;i<=2;i++)b('shell',tube,i*.014,.037,-.158,.006,.026,.005,0,-.224)
 for(let s of [-1,1]){
  c('shell',graphite,s*.106,.091,.009,.057,.029,0,0,P/2,n)
  c('shell',side,s*.124,.091,.009,.043,.014,0,0,P/2,n)
  c('alloy',fibre,s*.134,.091,.009,.029,.012,0,0,P/2,n)
  b('glow',lit,s*.141,.09,.01,.004,.01,.029)
  if(mid){
   r('shell',tube,[s*.098,.102,.009],[s*.066,.041,-.132],.011)
   r('shell',graphite,[s*.083,.184,.074],[s*.065,.204,-.081],.006)
   for(let i=0;i<3;i++)b('shell',tube,s*.075,.177,.067-i*.037,.047,.011,.017,.003,0,.13,s*-.68)
  }
 }
 const legs=[],arms=[]
 for(const s of [-1,1]){
  const A=s*.099
  const thigh=joint(pelvis,A,-.022,0)
  l('cloth',suit,[[-.479,.056,.063],[-.447,.071,.078],[-.405,.066,.075],[-.36,.079,.082],[-.339,.071,.078],[-.318,.081,.094],[-.299,.075,.083],[-.242,.09,.099],[-.201,.092,.1],[-.146,.103,.112],[-.128,.094,.096],[-.111,.102,.111],[-.064,.1,.107],[.001,.083,.082],[.03,.059,.05]],n,.008)
  b('cloth',graphite,s*.08,-.229,.009,.067,.172,.152,.021,.09)
  b('cloth',fibre,s*.091,-.193,.012,.048,.064,.134,.014,.09)
  if(hi){
   for(let i=0;i<2;i++)l('cloth',graphite,[[-.294+i*.119,.084,.099],[-.27+i*.119,.094,.105]],n)
   b('cloth',tube,s*.119,-.214,.012,.008,.053,.023,.003)
  }
  const shin=joint(thigh,0,-.427,0)
  l('cloth',suit,[[-.405,.056,.057],[-.35,.061,.062],[-.312,.068,.065],[-.275,.063,.064],[-.25,.071,.067,0,.008],[-.222,.069,.071,0,.011],[-.187,.076,.08,0,.017],[-.128,.078,.077,0,.014],[-.108,.069,.073],[-.083,.075,.071],[-.054,.064,.066],[-.022,.073,.068],[.031,.064,.067],[.05,.041,.052]],n,.005)
  l('cloth',tube,[[-.096,.076,.074],[-.068,.075,.075]],n)
  b('shell',graphite,0,-.012,-.069,.114,.156,.055,.025,.18)
  b('shell',fibre,0,-.01,-.1,.086,.105,.021,.01,.17)
  b('shell',side,0,-.016,-.111,.073,.013,.004,0,.17)
  const foot=joint(shin,0,-.415,0)
  l('cloth',graphite,[[-.062,.068,.137,0,-.06,.7],[-.038,.067,.138,0,-.061,.65],[-.014,.064,.134,0,-.062,.72],[.009,.062,.103,0,-.029],[.045,.061,.078],[.115,.063,.069],[.132,.058,.066]],n,.003)
  l('shell',tube,[[-.086,.064,.13,0,-.06,.63],[-.081,.068,.139,0,-.061,.65],[-.062,.07,.145,0,-.061,.66],[-.052,.069,.139,0,-.06,.68]],n)
  b('shell',tube,0,-.037,-.158,.124,.051,.087,.021)
  b('cloth',tube,0,.049,.061,.075,.108,.016,.005)
  if(mid)for(let j=0;j<5;j++){
   b('cloth',fibre,0,.005+j*.02,Math.min(-.072,-.106+j*.013),.08,.009,.011,0,0,.078*(j%2?1:-1))
   b('shell',fibre,0,-.083,.039-j*.049,.134,.016,.024)
  }
  legs.push({thigh,shin,foot,s})
  const shoulder=joint(chest,s*.219,.43,0)
  l('cloth',suit,[[-.342,.056,.054],[-.309,.059,.059],[-.26,.061,.061],[-.232,.073,.065],[-.207,.068,.064],[-.163,.073,.077],[-.098,.077,.082],[-.055,.082,.083],[-.014,.08,.088],[.027,.068,.077],[.053,.041,.064],[.062,.018,.027]],n,.004)
  l('shell',side,[[-.109,.084,.084,0,0,.88],[-.096,.085,.092],[-.041,.092,.098],[.005,.089,.094],[.042,.071,.075],[.064,.042,.052],[.068,.008,.024]],n,0,3.51,s*P/2)
  b('cloth',graphite,s*.068,-.148,-.004,.034,.089,.106,.012)
  if(mid){
   b('shell',tube,s*.079,-.045,.051,.015,.049,.038,.006,0,-s*.41)
   for(let j=0;j<3;j++)b('shell',ivory,s*.082,-.032-j*.012,.069,.024,.004,.009,.001,0,-s*.41)
   r('cloth',thread,[s*.062,-.087,.05],[s*.043,-.257,.045],.0023,6)
   b('cloth',graphite,s*.052,-.226,.018,.036,.031,.095,.008,0,0,s*-.052)
   r('cloth',thread,[s*.038,-.104,-.059],[s*.024,-.268,-.055],.0019,5)
  }
  if(crew)for(let j=0;j<2;j++)b('shell',ivory,s*.087,-.138-j*.02,0,.004,.012,.054)
  else t('shell',ivory,s*.089,-.15,0,.025,.005,0,P/2,0,18,4.8)
  const elbow=joint(shoulder,0,-.302,0)
  l('cloth',suit,[[-.283,.041,.041],[-.249,.048,.046],[-.219,.052,.051],[-.198,.049,.05],[-.158,.06,.059],[-.129,.064,.061],[-.091,.063,.06],[-.078,.066,.069],[-.039,.058,.056],[.002,.063,.063],[.035,.052,.043]],n,.004)
  b('shell',graphite,0,-.01,.047,.09,.124,.05,.019,.12)
  l('cloth',tube,[[-.268,.054,.054],[-.224,.055,.055]],n)
  b('shell',fibre,s*.045,-.229,-.015,.031,.053,.077,.01)
  b('glow',lit,s*.063,-.23,-.015,.002,.019,.044)
  const wrist=joint(elbow,0,-.262,0)
  l('cloth',graphite,[[-.112,.024,.038],[-.075,.031,.052],[-.046,.03,.051],[-.013,.029,.042],[.021,.036,.041]],12,.001)
  if(mid){
   for(let k=0;k<4;k++){
    const z=-.036+.022*k,y=-.081+.006*Math.abs(k-1)
    const len=[.086,.095,.086,.068][k]
    r('cloth',graphite,[0,y,z],[0,y-len*.53,z],.011,8)
    r('cloth',tube,[0,y-len*.53,z],[-s*.017,y-len*.81,z],.0107,8)
    r('cloth',graphite,[-s*.017,y-len*.81,z],[-s*.037,y-len*.93,z],.0095,8,.68)
    b('shell',fibre,s*.025,y+.007,z,.012,.022,.017,.004)
   }
   r('cloth',graphite,[-s*.009,-.021,-.027],[-s*.049,-.049,-.048],.016)
   r('cloth',tube,[-s*.049,-.049,-.048],[-s*.062,-.084,-.036],.013)
  }else b('cloth',graphite,0,-.114,0,.048,.082,.083,.012)
  arms.push({shoulder,elbow,wrist,s})
  if(s===1){
   // Chorus, a three-finned ceramic resonator suspended over the sleeve.
   J(elbow)
   b('shell',ivory,.065,-.237,-.041,.101,.313,.103,.039,.079)
   b('shell',side,.109,-.246,-.04,.021,.238,.085,.01,.079)
   b('shell',tube,.064,-.221,-.098,.083,.266,.033,.016)
   for(let i=0;i<3;i++){
    b('glass',0x8edcef,.068,-.213-i*.061,-.129,.061,.029,.068,.011,-.32)
    b('glow',0x91fbff,.069,-.219-i*.061,-.154,.063,.009,.021,.003,-.32)
   }
   t('alloy',ash,.067,-.38,-.063,.066,.008,P/2)
   t('glow',0x97f6ff,.067,-.389,-.063,.047,.004,P/2)
  }
 }
 f.finish(root,'crew')
 const bundle={root,bones,pelvis,chest,head,legs,arms}
 held.set(key,bundle);return bundle
}
export function operator(mats,team=0,detail=2){
 const data=pattern(mats,team,detail),{pelvis,chest,head,legs,arms}=data
 const body=new T.Group(),bones=data.bones.map(()=>new T.Bone())
 data.bones.forEach(([parent,x,y,z],i)=>{
  bones[i].position.set(x,y,z);(parent===-1?body:bones[parent]).add(bones[i])
 })
 const skeleton=new T.Skeleton(bones,bones.map(()=>new T.Matrix4()))
 const meshes=[]
 for(const item of data.root.children){
  const m=new T.SkinnedMesh(item.geometry,item.material);m.name=item.name;m.frustumCulled=false;m.castShadow=item.castShadow&&detail>0;m.receiveShadow=item.receiveShadow
  m.bind(skeleton,new T.Matrix4());body.add(m);meshes.push(m)
 }
 let phase=0,weight=0,act=0
 function step(dt,t,vx,vz,yaw,pitch,ready=0,sliding=0,hit=0){
  const speed=Math.hypot(vx,vz),cos=C(yaw),sin=S(yaw)
  const fwd=(sin*vx-cos*vz)/(speed||1),lateral=(cos*vx+sin*vz)/(speed||1)
  weight+=(Math.min(1,speed/4.2)-weight)*Math.min(1,dt*15)
  act+=(ready-act)*Math.min(1,dt*16)
  phase+=dt*speed*P/(1.03+.49*weight)
  body.rotation.y=-yaw
  const pulse=S(phase),breath=S(t*2.46)*.007,damper=sliding*.193
  const y=.918+breath-(.035+.024*C(2*phase))*weight-damper-hit*.047
  bones[pelvis].position.set(-.024*pulse*weight,y,.02*sliding)
  bones[pelvis].rotation.set(0,.113*pulse*weight*fwd,.04*pulse*weight)
  bones[chest].rotation.set(-.085-.158*weight*fwd+.225*sliding+breath,-.219*pulse*weight*fwd+.065*act,.052*pulse*weight-.095*weight*lateral)
  bones[head].rotation.set(.069+.106*weight*fwd+pitch*.78,.09*pulse*weight,-.087*pulse*weight)
  for(const {thigh,shin,foot,s} of legs){
   const a=phase+(s<0?P:0),swing=C(a)*weight,lift=Math.max(0,S(a))*weight
   const dz=.363*swing*fwd+s*sliding*.39,side=-.328*swing*lateral+s*.025
   const dy=y-.022-.086-lift*(.083+.108*weight)-.04*sliding
   const R=Math.min(.841,Math.sqrt(dz*dz+dy*dy+side*side))
   const bend=Math.acos(T.MathUtils.clamp((R*R-.427**2-.415**2)/(2*.427*.415),-1,1))
   const a0=Math.atan2(dz,dy)+bend*.489
   bones[thigh].rotation.set(a0,-s*.055,Math.atan2(side,dy),'ZXY')
   bones[shin].rotation.x=-bend
   bones[foot].rotation.set(bend-a0-.38*lift,0,-Math.atan2(side,dy))
  }
  for(const {shoulder,elbow,wrist,s} of arms){
   const lead=s===1
   const swing=(1-act*.83)*weight*pulse*s*fwd
   bones[shoulder].rotation.set(.037+(lead?.19:.01)-.51*swing+act*(lead?.84:.38)+hit*.16,0,s*(.103+.063*weight))
   bones[elbow].rotation.set(.305+(lead?.48:.14)+weight*.58+act*(lead?.02:.44)+pitch*act*.72,s*(lead?.22:.46)*act,-s*.17)
   bones[wrist].rotation.set(.076,0,s*.152)
  }
 }
 return {body,step,meshes,bones,skeleton,dispose(){skeleton.dispose()}}
}
